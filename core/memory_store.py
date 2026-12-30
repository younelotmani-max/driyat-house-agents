"""Knowledge Base, Skills, and Persistent Memory Loader."""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
KB_DIR = PROJECT_ROOT / "knowledge_base"
SKILLS_DIR = PROJECT_ROOT / "skills"
MEMORY_DIR = PROJECT_ROOT / "memory"


def load_brand_memory() -> dict[str, Any]:
    p = MEMORY_DIR / "brand_memory.json"
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def load_agent_skill(agent_id: str) -> str:
    p = SKILLS_DIR / agent_id / "SKILL.md"
    if not p.exists():
        return ""
    return p.read_text(encoding="utf-8", errors="replace")


def load_kb_context(folders: list[str], query: str = "", max_chars: int = 10000) -> str:
    """Gather concise, relevant excerpts from the requested KB folders."""
    chunks: list[str] = []
    used = 0
    q_words = set(re.findall(r"[a-zA-Z0-9\u0600-\u06FF]{4,}", query.lower()))

    candidates: list[tuple[int, Path]] = []
    for folder in folders:
        fdir = KB_DIR / folder
        if not fdir.exists():
            continue
        for p in sorted(fdir.rglob("*.md")):
            score = 0
            low = p.name.lower()
            if any(k in low for k in ["brand_bible", "facts", "unit_economics", "decisions_audit", "missing_inputs", "voice"]):
                score += 10
            if q_words:
                txt_low = p.read_text(encoding="utf-8", errors="replace")[:2000].lower()
                score += sum(1 for w in q_words if w in txt_low)
            candidates.append((score, p))

    candidates.sort(key=lambda x: (-x[0], x[1].as_posix()))

    for _, p in candidates:
        if used >= max_chars:
            break
        txt = p.read_text(encoding="utf-8", errors="replace").strip()
        # Keep excerpt bounded
        rel = p.relative_to(PROJECT_ROOT).as_posix()
        room = max_chars - used
        snippet = txt[: min(2600, room)]
        block = f"\n--- SOURCE: {rel} ---\n{snippet}\n"
        chunks.append(block)
        used += len(block)

    return "\n".join(chunks)


def record_run_history(entry: dict[str, Any]) -> None:
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    hist = MEMORY_DIR / "runs_history.jsonl"
    payload = {"timestamp": datetime.now(timezone.utc).isoformat(), **entry}
    with hist.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False) + "\n")
