"""Human-in-the-loop approval queue and append-only audit logger."""
from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MEMORY_DIR = PROJECT_ROOT / "memory"
PENDING_PATH = MEMORY_DIR / "pending_approvals.json"
DECISIONS_LOG = MEMORY_DIR / "decisions_log.jsonl"

VALID_GATES = {"META_ADS_BUDGET", "YOUCAN_PRICE_PROMO", "DRIVE_SHEETS_MUTATION"}


def _load_pending() -> list[dict[str, Any]]:
    if not PENDING_PATH.exists():
        return []
    try:
        return json.loads(PENDING_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []


def queue_approval(
    gate: str,
    summary: str,
    requested_by: str,
    details: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if gate not in VALID_GATES:
        raise ValueError(f"Unknown approval gate: {gate}")
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    items = _load_pending()
    record = {
        "id": f"APR-{uuid.uuid4().hex[:8].upper()}",
        "gate": gate,
        "status": "PENDING_OWNER_APPROVAL",
        "requested_by": requested_by,
        "summary": summary[:400],
        "details": details or {},
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    items.append(record)
    PENDING_PATH.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8")
    append_decision_event(
        {
            "event": "APPROVAL_QUEUED",
            "approval_id": record["id"],
            "gate": gate,
            "requested_by": requested_by,
            "summary": record["summary"],
        }
    )
    return record


def append_decision_event(event: dict[str, Any]) -> None:
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    payload = {"timestamp": datetime.now(timezone.utc).isoformat(), **event}
    with DECISIONS_LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False) + "\n")


def list_pending() -> list[dict[str, Any]]:
    return [x for x in _load_pending() if x.get("status") == "PENDING_OWNER_APPROVAL"]
