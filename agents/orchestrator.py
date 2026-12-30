"""
Multi-Agent Debate Orchestrator (Draft -> Critique -> Final, max 3 rounds).
Implements a clean state-graph flow (LangGraph-style state transitions) with:
  - Automatic KB & SKILL.md grounding
  - Deterministic Python Finance Guardrail injection
  - Deterministic Claim / Approval Guardrail scanning
  - Max 3 rounds enforced (1: DRAFT, 2: CRITIQUE, 3: FINAL)
  - Persistent reports, run memory, approval queue, and Telegram notifications
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from agents.team import AGENTS, TASK_PRESETS, AgentSpec
from core.approvals import queue_approval, append_decision_event, list_pending
from core.guardrails import evaluate_unit_economics, scan_text_guardrails, FinanceVerdict
from core.llm_client import FreeTierLLMClient
from core.memory_store import load_agent_skill, load_brand_memory, load_kb_context, record_run_history
from core.telegram_notifier import send_message as send_telegram
from core.gmail_notifier import send_report as send_gmail_report

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RUNS_DIR = PROJECT_ROOT / "knowledge_base" / "07_REPORTS" / "runs"


@dataclass
class DebateState:
    run_id: str
    task_key: str
    title: str
    prompt: str
    max_rounds: int
    lead_agent: str
    critics: list[str]
    provider_used: str = "dry_run"
    finance_verdict: dict[str, Any] = field(default_factory=dict)
    draft_text: str = ""
    critiques: dict[str, str] = field(default_factory=dict)
    final_text: str = ""
    guardrail_report: dict[str, Any] = field(default_factory=dict)
    queued_approvals: list[dict[str, Any]] = field(default_factory=list)
    telegram_result: dict[str, Any] = field(default_factory=dict)
    gmail_result: dict[str, Any] = field(default_factory=dict)
    rounds_executed: int = 0


def _build_system_prompt(spec: AgentSpec, brand_mem: dict[str, Any]) -> str:
    skill_md = load_agent_skill(spec.id)
    return (
        f"You are **{spec.display_name}** for **DRIYAT HOUSE** (Morocco, YouCan, COD).\n"
        f"Role: {spec.role}\n"
        f"Canonical facts: {json.dumps(brand_mem, ensure_ascii=False)}\n\n"
        "NON-NEGOTIABLE GUARDRAILS:\n"
        "1. NEVER invent numbers, specs, delivery times, supplier quotes, reviews, or medical claims.\n"
        "2. Mark ANY unverified detail explicitly as `à vérifier`.\n"
        "3. Never use legacy name `DRIYAT SHOP` as the active brand (only when citing legacy rename history).\n"
        "4. Mandatory approval tags:\n"
        "   - `[APPROVAL_REQUIRED: META_ADS_BUDGET]` for Meta Ads budget changes/launches\n"
        "   - `[APPROVAL_REQUIRED: YOUCAN_PRICE_PROMO]` for YouCan price/promo/bundle changes\n"
        "   - `[APPROVAL_REQUIRED: DRIVE_SHEETS_MUTATION]` for Drive/Sheets deletes/overwrites\n"
        "5. Keep responses crisp, structured, practical, and free of AI filler.\n\n"
        f"--- YOUR SKILL.MD ---\n{skill_md[:3500]}\n"
    )


def _dry_run_draft(state: DebateState, finance: FinanceVerdict, pending: list[dict]) -> str:
    return (
        f"## [ROUND 1 — DRAFT by `{state.lead_agent}`]\n"
        f"**Task:** {state.title}\n\n"
        "### Verified Baseline Facts\n"
        "- **Brand:** `DRIYAT HOUSE` (supersedes legacy `DRIYAT SHOP`)\n"
        "- **Palette:** `#F5EDE4` (80% Warm Ivory) · `#754C50` (15% Dusty Burgundy) · `#D9A9A9` (5% Soft Rose)\n"
        "- **Product Offer:** Ceinture chauffante — **189 DH**, **livraison gratuite** (YouCan, COD Morocco)\n"
        "- **Capital & Samples:** 1,500 DH starting capital · 2 inspection units bought at 50 DH/unit incl. box (100 DH spent) · **1,400 DH** arithmetic remaining\n\n"
        f"{finance.to_markdown()}\n\n"
        "### Open Brand & Product Gaps (`à vérifier`)\n"
        "- Product specs (power type, battery life, heat levels, materials, safety shut-off, warranty): `à vérifier`\n"
        "- Courier fee, RTO/return fee, COD fee, packaging, YouCan fee, confirmation & delivery rates: `à vérifier`\n"
        "- Carousel Slide 1 (`1.png`) contains legacy inner logo card `\"DRIYAT shop\"` -> update to `DRIYAT HOUSE`\n"
        "- Carousel Slide 4 (`4.png`) has blank handle after `\"DM US :\"` -> fill Instagram handle\n"
        f"- Pending owner approvals currently in queue: **{len(pending)}**\n\n"
        "### Action Plan (Dry-Run Preview — add `GEMINI_API_KEY` or `GROQ_API_KEY` for full LLM synthesis)\n"
        "1. Inspect the 2 physical sample units and fill missing specs in `knowledge_base/02_PRODUCT/CEINTURE_CHAUFFANTE_FACTS.md`.\n"
        "2. Get confirmed courier, RTO, COD, and packaging fees and fill `config/unit_economics.json` to unlock the Finance guardrail.\n"
        "3. Fix Carousel Slide 1 & Slide 4 before publishing; film real smartphone clips matching existing reels (`driyat-house-reel-01`, `driyat-house-reel-02`).\n"
    )


def _dry_run_critique(critic_id: str, finance: FinanceVerdict) -> str:
    if critic_id == "finance_margin_guard":
        return (
            f"**Finance Guard Critique (`{finance.status}`):** "
            f"Verified gross spread is `{finance.gross_spread_before_ops_mad:.2f} DH` (NOT net profit!). "
            f"Ad spend blocked = `{'YES' if finance.spend_blocked else 'NO'}`. "
            f"Any Meta Ads launch must remain blocked and tagged `[APPROVAL_REQUIRED: META_ADS_BUDGET]` until missing inputs are verified."
        )
    if critic_id == "customer_care_qa":
        return (
            "**QA Critique:** Confirmed zero invented medical claims, fake reviews, or fake scarcity in draft. "
            "Keep all unconfirmed specs, shipping times, and return policies explicitly marked `à vérifier`."
        )
    if critic_id == "sheets_drive_ops":
        return (
            "**Sheets & Drive Ops Critique:** Raw archive preserved untouched (`archive_raw/`), duplicate `instagram-agent__upload2.zip` isolated. "
            "Remember: any Drive/Sheets delete or overwrite requires `[APPROVAL_REQUIRED: DRIVE_SHEETS_MUTATION]`."
        )
    return (
        f"**Peer Critique (`{critic_id}`):** Align messaging strictly with `#F5EDE4` / `#754C50` / `#D9A9A9`, "
        "organic-first validation, and mobile-first Moroccan COD clarity."
    )


def run_debate(
    task_key: str = "daily_report",
    custom_prompt: str | None = None,
    lead_agent: str | None = None,
    critics: list[str] | None = None,
    max_rounds: int = 3,
    force_dry_run: bool = False,
    send_tg: bool = False,
    send_gmail: bool = False,
) -> DebateState:
    max_rounds = max(1, min(3, int(max_rounds)))  # Strictly capped at 3 rounds
    preset = TASK_PRESETS.get(task_key, {})
    title = preset.get("title", f"Custom Task ({task_key})")
    prompt = custom_prompt or preset.get("prompt", "Summarize DRIYAT HOUSE readiness and next 3 actions.")
    lead_id = lead_agent or preset.get("lead_agent", "customer_care_qa")
    critic_ids = critics if critics is not None else list(preset.get("critics", ["finance_margin_guard", "customer_care_qa"]))

    run_id = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S") + f"_{re.sub(r'[^a-z0-9_]+', '', task_key.lower())[:20]}"
    state = DebateState(
        run_id=run_id,
        task_key=task_key,
        title=title,
        prompt=prompt,
        max_rounds=max_rounds,
        lead_agent=lead_id,
        critics=[c for c in critic_ids if c in AGENTS and c != lead_id],
    )

    brand_mem = load_brand_memory()
    finance = evaluate_unit_economics()
    state.finance_verdict = finance.to_dict()
    pending = list_pending()
    llm = FreeTierLLMClient(force_dry_run=force_dry_run)

    # === ROUND 1: DRAFT ===
    lead_spec = AGENTS[lead_id]
    kb_ctx = load_kb_context(list(lead_spec.kb_folders), query=prompt)
    draft_user = (
        f"TASK: {title}\n\n"
        f"INSTRUCTIONS:\n{prompt}\n\n"
        f"DETERMINISTIC FINANCE GUARD STATUS (BINDING):\n{finance.to_markdown()}\n\n"
        f"KNOWLEDGE BASE EXCERPTS:\n{kb_ctx}\n\n"
        "Write Round 1 (DRAFT). Label facts, hypotheses, and `à vérifier` gaps clearly."
    )
    draft_res = llm.generate(
        system_prompt=_build_system_prompt(lead_spec, brand_mem),
        user_prompt=draft_user,
        dry_run_fallback=_dry_run_draft(state, finance, pending),
    )
    state.draft_text = draft_res.text
    state.provider_used = draft_res.provider
    state.rounds_executed = 1

    # === ROUND 2: CRITIQUE ===
    if max_rounds >= 2 and state.critics:
        draft_scan = scan_text_guardrails(state.draft_text)
        for cid in state.critics:
            cspec = AGENTS[cid]
            ckb = load_kb_context(list(cspec.kb_folders), query=prompt, max_chars=5000)
            crit_user = (
                f"Review this Round 1 DRAFT from `{lead_id}` for task: {title}.\n"
                f"Automated guardrail scan flags: {json.dumps(draft_scan, ensure_ascii=False)}\n"
                f"BINDING FINANCE GUARD:\n{finance.to_markdown()}\n\n"
                f"--- ROUND 1 DRAFT ---\n{state.draft_text[:5000]}\n\n"
                f"--- YOUR KB CONTEXT ---\n{ckb[:2500]}\n\n"
                "Provide concise, sharp peer critique: catch invented numbers, missing `à vérifier`, "
                "brand/palette/voice issues, margin risks, or missing `[APPROVAL_REQUIRED: ...]` tags."
            )
            cres = llm.generate(
                system_prompt=_build_system_prompt(cspec, brand_mem),
                user_prompt=crit_user,
                dry_run_fallback=_dry_run_critique(cid, finance),
            )
            state.critiques[cid] = cres.text
        state.rounds_executed = 2

    # === ROUND 3: FINAL ===
    if max_rounds >= 3:
        critique_bundle = "\n\n".join(
            f"### Critique from {AGENTS[cid].display_name} (`{cid}`)\n{txt}"
            for cid, txt in state.critiques.items()
        )
        final_user = (
            f"Produce the FINAL deliverable for task: {title}.\n"
            "Resolve EVERY valid critique below, enforce the binding Finance Guard verdict, "
            "keep all unknown values strictly `à vérifier`, and end with a short 'Pending Human Approvals' & 'Next 3 Actions' section.\n\n"
            f"--- BINDING FINANCE GUARD ---\n{finance.to_markdown()}\n\n"
            f"--- ROUND 1 DRAFT ---\n{state.draft_text[:5000]}\n\n"
            f"--- ROUND 2 CRITIQUES ---\n{critique_bundle[:4500]}\n"
        )
        dry_final = (
            f"# {title}\n\n"
            f"> Run ID: `{run_id}` | Provider: `dry_run` | Rounds: `{max_rounds}` | Finance Guard: `{finance.status}`\n\n"
            f"{state.draft_text}\n\n"
            "## [ROUND 2 — Peer Critiques Applied]\n"
            + "\n".join(f"- {txt}" for txt in state.critiques.values())
            + "\n\n## [ROUND 3 — FINAL Summary & Gate Check]\n"
            f"- **Paid Meta Ads Gate:** `{'BLOCKED' if finance.spend_blocked else 'ELIGIBLE (needs owner approval)'}`\n"
            "- **Human Approval Required Before:** (a) Meta Ads budget changes, (b) YouCan price/promo changes, (c) Drive/Sheets deletes or overwrites.\n"
            "- **Next 3 Actions:** (1) Verify product specs from the 2 inspected units, (2) Fill courier/COD/RTO fees in `config/unit_economics.json`, (3) Fix Carousel Slide 1/4 before publishing.\n"
        )
        fres = llm.generate(
            system_prompt=_build_system_prompt(lead_spec, brand_mem),
            user_prompt=final_user,
            dry_run_fallback=dry_final,
        )
        state.final_text = fres.text
        state.provider_used = fres.provider
        state.rounds_executed = 3
    else:
        state.final_text = state.draft_text

    # === FINAL DETERMINISTIC GUARDRAIL SCAN ===
    final_scan = scan_text_guardrails(state.final_text)
    state.guardrail_report = final_scan

    for gate in final_scan.get("approvals_needed", []):
        # Avoid spamming queue during dry_run unless explicitly flagged by trigger
        if not llm.force_dry_run:
            rec = queue_approval(
                gate=gate,
                summary=f"Run {run_id} ({title}) references gated action {gate}",
                requested_by=lead_id,
                details={"run_id": run_id, "task_key": task_key},
            )
            state.queued_approvals.append(rec)

    # Save Markdown & JSON artifacts
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    md_path = RUNS_DIR / f"{run_id}.md"
    json_path = RUNS_DIR / f"{run_id}.json"

    report_md = [
        f"# DRIYAT HOUSE — Agent Run `{run_id}`",
        "",
        f"- **Task:** `{task_key}` — {title}",
        f"- **Lead Agent:** `{lead_id}`",
        f"- **Critics:** {', '.join(f'`{c}`' for c in state.critics) or 'none'}",
        f"- **Rounds Executed:** `{state.rounds_executed}/{state.max_rounds}`",
        f"- **LLM Provider:** `{state.provider_used}`",
        f"- **Finance Guard:** `{finance.status}` (spend blocked: `{finance.spend_blocked}`)",
        f"- **QA Guardrail Scan Passed:** `{final_scan['passed']}`",
        "",
    ]
    if final_scan["flags"]:
        report_md.append("### ⚠️ Guardrail Flags Detected in Output")
        for fl in final_scan["flags"]:
            report_md.append(f"- `{fl['code']}`: `{fl['match']}`")
        report_md.append("")
    if state.queued_approvals:
        report_md.append("### 🔒 Queued Human Approvals")
        for qa in state.queued_approvals:
            report_md.append(f"- `{qa['id']}` — `{qa['gate']}` ({qa['summary']})")
        report_md.append("")

    report_md.append("---")
    report_md.append("")
    report_md.append(state.final_text)

    md_path.write_text("\n".join(report_md), encoding="utf-8")
    json_path.write_text(json.dumps(asdict(state), indent=2, ensure_ascii=False), encoding="utf-8")

    # Log to persistent memory
    record_run_history(
        {
            "run_id": run_id,
            "task_key": task_key,
            "lead_agent": lead_id,
            "provider": state.provider_used,
            "rounds": state.rounds_executed,
            "finance_status": finance.status,
            "qa_passed": final_scan["passed"],
            "report_md": md_path.relative_to(PROJECT_ROOT).as_posix(),
        }
    )
    append_decision_event(
        {
            "event": "AGENT_RUN_COMPLETED",
            "run_id": run_id,
            "task_key": task_key,
            "finance_status": finance.status,
            "qa_passed": final_scan["passed"],
        }
    )

    if send_tg:
        tg_header = (
            f"DRIYAT HOUSE — {title}\n"
            f"Run: {run_id} | Rounds: {state.rounds_executed} | Provider: {state.provider_used}\n"
            f"Finance Guard: {finance.status}\n"
            f"QA Flags: {len(final_scan['flags'])}\n"
            f"---\n"
        )
        state.telegram_result = send_telegram(tg_header + state.final_text[:3400])

    if send_gmail:
        subject = f"[DRIYAT HOUSE] {title} ({run_id})"
        email_body = (
            f"DRIYAT HOUSE — Automated Multi-Agent Report\n"
            f"Run ID: {run_id}\n"
            f"Task: {task_key} — {title}\n"
            f"Rounds Executed: {state.rounds_executed}/{state.max_rounds}\n"
            f"LLM Provider: {state.provider_used}\n"
            f"Finance Guard: {finance.status} (spend_blocked={finance.spend_blocked})\n"
            f"QA Passed: {final_scan['passed']} (flags={len(final_scan['flags'])})\n"
            f"Queued Approvals: {len(state.queued_approvals)}\n"
            f"Report File: knowledge_base/07_REPORTS/runs/{run_id}.md\n"
            f"{'=' * 56}\n\n"
            f"{state.final_text}\n"
        )
        state.gmail_result = send_gmail_report(subject=subject, body_text=email_body)

    return state
