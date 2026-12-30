"""
0 DH Free-Tier LLM Router:
  1. Google Gemini API (GEMINI_API_KEY)
  2. Groq API fallback (GROQ_API_KEY)
  3. Deterministic dry-run mode (no API keys required)
Uses pure `requests` REST calls so it works cleanly on Python 3.11-3.15 without SDK bloat.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Optional

import requests


@dataclass
class LLMResult:
    text: str
    provider: str
    model: str
    is_dry_run: bool = False


class FreeTierLLMClient:
    def __init__(self, force_dry_run: bool = False) -> None:
        self.force_dry_run = force_dry_run
        self.gemini_key = os.getenv("GEMINI_API_KEY", "").strip()
        self.gemini_model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite"
        self.groq_key = os.getenv("GROQ_API_KEY", "").strip()
        self.groq_model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile").strip() or "llama-3.3-70b-versatile"

    def available_providers(self) -> list[str]:
        if self.force_dry_run:
            return []
        provs: list[str] = []
        if self.gemini_key:
            provs.append("gemini")
        if self.groq_key:
            provs.append("groq")
        return provs

    def generate(self, system_prompt: str, user_prompt: str, dry_run_fallback: str = "", timeout: int = 60) -> LLMResult:
        if self.force_dry_run or (not self.gemini_key and not self.groq_key):
            return LLMResult(
                text=dry_run_fallback,
                provider="dry_run",
                model="deterministic-local",
                is_dry_run=True,
            )

        errors: list[str] = []

        if self.gemini_key:
            res = self._call_gemini(system_prompt, user_prompt, timeout=timeout)
            if res is not None:
                return res
            errors.append("gemini_failed")

        if self.groq_key:
            res = self._call_groq(system_prompt, user_prompt, timeout=timeout)
            if res is not None:
                return res
            errors.append("groq_failed")

        return LLMResult(
            text=dry_run_fallback or f"[LLM UNAVAILABLE: {', '.join(errors)}]",
            provider="dry_run_fallback",
            model="deterministic-local",
            is_dry_run=True,
        )

    def _call_gemini(self, system_prompt: str, user_prompt: str, timeout: int) -> Optional[LLMResult]:
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self.gemini_model}:generateContent?key={self.gemini_key}"
        )
        payload = {
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
            "generationConfig": {"temperature": 0.4, "maxOutputTokens": 2048},
        }
        try:
            r = requests.post(url, json=payload, timeout=timeout)
            if r.status_code != 200:
                print(f"[WARN] Gemini HTTP {r.status_code}: {r.text[:220]}")
                return None
            data = r.json()
            candidates = data.get("candidates") or []
            if not candidates:
                return None
            parts = candidates[0].get("content", {}).get("parts") or []
            text = "".join(p.get("text", "") for p in parts).strip()
            if not text:
                return None
            return LLMResult(text=text, provider="gemini", model=self.gemini_model, is_dry_run=False)
        except Exception as exc:
            print(f"[WARN] Gemini call error: {exc}")
            return None

    def _call_groq(self, system_prompt: str, user_prompt: str, timeout: int) -> Optional[LLMResult]:
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.groq_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.groq_model,
            "temperature": 0.4,
            "max_tokens": 2048,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        try:
            r = requests.post(url, headers=headers, json=payload, timeout=timeout)
            if r.status_code != 200:
                print(f"[WARN] Groq HTTP {r.status_code}: {r.text[:220]}")
                return None
            data = r.json()
            choices = data.get("choices") or []
            if not choices:
                return None
            text = choices[0].get("message", {}).get("content", "").strip()
            if not text:
                return None
            return LLMResult(text=text, provider="groq", model=self.groq_model, is_dry_run=False)
        except Exception as exc:
            print(f"[WARN] Groq call error: {exc}")
            return None
