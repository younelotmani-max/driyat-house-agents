"""Telegram Bot report & approval alert sender (0 DH, graceful no-op if unconfigured)."""
from __future__ import annotations

import os
import requests

MAX_TG_LEN = 3900


def is_configured() -> bool:
    return bool(os.getenv("TELEGRAM_BOT_TOKEN", "").strip() and os.getenv("TELEGRAM_CHAT_ID", "").strip())


def _chunk_text(text: str, limit: int = MAX_TG_LEN) -> list[str]:
    if len(text) <= limit:
        return [text]
    chunks: list[str] = []
    cur = ""
    for line in text.splitlines(keepends=True):
        if len(cur) + len(line) > limit:
            if cur:
                chunks.append(cur)
            cur = line[:limit]
        else:
            cur += line
    if cur:
        chunks.append(cur)
    return chunks


def send_message(text: str) -> dict:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        return {"sent": False, "reason": "telegram_env_missing"}

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    sent_count = 0
    for chunk in _chunk_text(text):
        try:
            r = requests.post(
                url,
                json={
                    "chat_id": chat_id,
                    "text": chunk,
                    "disable_web_page_preview": True,
                },
                timeout=20,
            )
            if r.status_code == 200:
                sent_count += 1
            else:
                return {"sent": False, "status_code": r.status_code, "error": r.text[:250]}
        except Exception as exc:
            return {"sent": False, "error": str(exc)}
    return {"sent": True, "chunks": sent_count}
