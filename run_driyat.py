#!/usr/bin/env python3
"""
DRIYAT HOUSE Multi-Agent System — CLI Entrypoint.

Examples:
  python run_driyat.py --task daily_report
  python run_driyat.py --task instagram_30day --send-telegram
  python run_driyat.py --task daily_report --send-gmail
  python run_driyat.py --task finance_audit --dry-run
  python run_driyat.py --auto-ingest --task weekly_plan
  python run_driyat.py --task custom --prompt "Write 5 Darija hooks for the heated belt" --lead instagram_social
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.env_loader import load_env
from agents.team import AGENTS, TASK_PRESETS
from agents.orchestrator import run_debate
from scripts.ingest import run_ingest


def main() -> int:
    load_env()
    parser = argparse.ArgumentParser(description="DRIYAT HOUSE 0-DH Multi-Agent Runner")
    parser.add_argument(
        "--task",
        default="daily_report",
        help=f"Preset task ({', '.join(sorted(TASK_PRESETS))}) or 'custom'",
    )
    parser.add_argument("--prompt", default=None, help="Custom prompt text (overrides preset)")
    parser.add_argument("--lead", default=None, choices=sorted(AGENTS), help="Override lead agent")
    parser.add_argument("--rounds", type=int, default=3, help="Debate rounds (1-3, max 3)")
    parser.add_argument("--auto-ingest", action="store_true", help="Run inbox dedup & KB/skills indexing first")
    parser.add_argument("--dry-run", action="store_true", help="Run offline deterministic mode without LLM API calls")
    parser.add_argument("--send-telegram", action="store_true", help="Send final report to Telegram if configured")
    parser.add_argument("--send-gmail", action="store_true", help="Send final report via Gmail SMTP SSL (465) if configured")
    parser.add_argument("--ingest-only", action="store_true", help="Only run ingestion/indexing and exit")
    args = parser.parse_args()

    if args.auto_ingest or args.ingest_only:
        ing = run_ingest()
        print("[INGEST]", json.dumps(ing, ensure_ascii=False))
        if args.ingest_only:
            return 0

    state = run_debate(
        task_key=args.task,
        custom_prompt=args.prompt,
        lead_agent=args.lead,
        max_rounds=args.rounds,
        force_dry_run=args.dry_run,
        send_tg=args.send_telegram,
        send_gmail=args.send_gmail,
    )
    print(
        json.dumps(
            {
                "run_id": state.run_id,
                "task": state.task_key,
                "provider": state.provider_used,
                "rounds_executed": state.rounds_executed,
                "finance_status": state.finance_verdict.get("status"),
                "spend_blocked": state.finance_verdict.get("spend_blocked"),
                "qa_passed": state.guardrail_report.get("passed"),
                "qa_flags": state.guardrail_report.get("flags"),
                "report_path": f"knowledge_base/07_REPORTS/runs/{state.run_id}.md",
                "telegram": state.telegram_result,
                "gmail": state.gmail_result,
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
