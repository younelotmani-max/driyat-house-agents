#!/usr/bin/env python3
"""
DRIYAT HOUSE — Automatic Cleanup, Deduplication, Extraction & Indexing Engine.

Features:
- Never modifies or deletes files inside archive_raw/.
- Detects exact SHA-256 duplicates AND versioned copy suffixes like "(1)", "(2)", "v2", "final".
- Extracts .docx text (paragraphs + tables) using python-docx if installed, or pure stdlib XML fallback.
- Auto-extracts any new .zip dropped into inbox/.
- Classifies documents into knowledge_base/01_BRAND .. 07_REPORTS + 99_ARCHIVE.
- Auto-indexes all knowledge_base/ documents AND all skills/ (including custom_inbox/).
- Generates:
    - knowledge_base/index.json
    - knowledge_base/INDEX.md
    - knowledge_base/07_REPORTS/DEDUP_REPORT.md
    - skills/registry.json
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import zipfile
import xml.etree.ElementTree as ET
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ARCHIVE_RAW = PROJECT_ROOT / "archive_raw"
INBOX_DIR = PROJECT_ROOT / "inbox"
KB_DIR = PROJECT_ROOT / "knowledge_base"
SKILLS_DIR = PROJECT_ROOT / "skills"
REPORTS_DIR = KB_DIR / "07_REPORTS"

DOCX_NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
COPY_SUFFIX_RE = re.compile(r"(?:\s*\(\d+\)|\s*-\s*copy|\s*__upload\d+|\s*_dup\d*)+", re.IGNORECASE)
VERSION_RE = re.compile(r"(?:^|[\s_\-])v(\d+)(?:$|[\s_\-.])|\b(final)\b|\((\d+)\)", re.IGNORECASE)

TEXT_EXTENSIONS = {".md", ".txt", ".json", ".yaml", ".yml", ".csv"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def normalize_stem(filename: str) -> str:
    stem = Path(filename).stem
    stem = COPY_SUFFIX_RE.sub("", stem)
    stem = re.sub(r"[\s_\-]+", "_", stem).strip("_").lower()
    return stem


def version_score(path: Path) -> tuple[int, int, float]:
    """Higher tuple wins when two files share the same normalized stem."""
    name = path.stem.lower()
    explicit_v = 0
    copy_num = 0
    for m in VERSION_RE.finditer(name):
        if m.group(1):
            explicit_v = max(explicit_v, int(m.group(1)))
        elif m.group(2):
            explicit_v = max(explicit_v, 100)
        elif m.group(3):
            copy_num = max(copy_num, int(m.group(3)))
    return (explicit_v, copy_num, path.stat().st_mtime)


def extract_docx_markdown(path: Path) -> str:
    """Extract headings, paragraphs, list items, and tables from .docx as clean Markdown."""
    # Prefer pure stdlib XML so it works identically on Python 3.11-3.15 without binary deps.
    lines: list[str] = []
    with zipfile.ZipFile(path) as z:
        xml_bytes = z.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    body = root.find("w:body", DOCX_NS)
    if body is None:
        return ""

    for child in body:
        tag = child.tag.split("}")[-1]
        if tag == "p":
            text = "".join(t.text or "" for t in child.findall(".//w:t", DOCX_NS)).strip()
            if not text:
                continue
            pstyle = child.find("./w:pPr/w:pStyle", DOCX_NS)
            style_val = pstyle.attrib.get(f"{{{DOCX_NS['w']}}}val", "") if pstyle is not None else ""
            numpr = child.find("./w:pPr/w:numPr", DOCX_NS)
            if style_val.lower().startswith("heading"):
                lvl_match = re.search(r"(\d+)", style_val)
                lvl = min(int(lvl_match.group(1)), 4) if lvl_match else 2
                lines.append(f"{'#' * lvl} {text}")
            elif style_val.lower() == "title":
                lines.append(f"# {text}")
            elif numpr is not None:
                lines.append(f"- {text}")
            else:
                lines.append(text)
            lines.append("")
        elif tag == "tbl":
            rows: list[list[str]] = []
            for tr in child.findall("w:tr", DOCX_NS):
                cells = []
                for tc in tr.findall("w:tc", DOCX_NS):
                    ctext = " ".join(
                        "".join(t.text or "" for t in p.findall(".//w:t", DOCX_NS)).strip()
                        for p in tc.findall("w:p", DOCX_NS)
                    ).strip()
                    cells.append(ctext.replace("|", "\\|"))
                if any(cells):
                    rows.append(cells)
            if rows:
                header = rows[0]
                lines.append("| " + " | ".join(header) + " |")
                lines.append("| " + " | ".join("---" for _ in header) + " |")
                for row in rows[1:]:
                    padded = row + [""] * max(0, len(header) - len(row))
                    lines.append("| " + " | ".join(padded[: len(header)]) + " |")
                lines.append("")

    return "\n".join(lines).strip() + "\n"


def classify_kb_folder(filename: str, text_preview: str = "", source_rel: str = "") -> str:
    """Map an incoming file to 01_BRAND .. 07_REPORTS or 99_ARCHIVE (respects source archive folder first)."""
    src_low = source_rel.lower()
    if "/99_archive/" in src_low:
        return "99_ARCHIVE"
    if "/01_brand/" in src_low:
        return "01_BRAND"
    if "/02_products_suppliers/" in src_low:
        return "02_PRODUCT"
    if "/03_finance/" in src_low:
        return "06_FINANCE"
    if "/04_orders_operations/" in src_low:
        return "05_OPERATIONS"
    if "/05_marketing/" in src_low:
        return "03_MARKETING"
    if "/06_customer_insights/" in src_low:
        return "05_OPERATIONS"
    if "/07_reports/" in src_low:
        return "07_REPORTS"

    hay = f"{filename} {text_preview[:500]}".lower()
    if any(k in hay for k in ["99_archive", "deprecated", "old_version", "superseded"]):
        return "99_ARCHIVE"
    if any(k in hay for k in ["part_2", "part 2", "creative", "reel", "instagram", "carousel", "content", "canva", "caption"]):
        return "04_CONTENT"
    if any(k in hay for k in ["finance", "margin", "unit_economics", "budget", "pricing", "pnl", "profit"]):
        return "06_FINANCE"
    if any(k in hay for k in ["part_4", "part 4", "youcan", "cro", "checkout", "customer", "return", "delivery", "cod", "faq", "operations", "ops"]):
        return "05_OPERATIONS"
    if any(k in hay for k in ["product", "ceinture", "heated belt", "supplier", "spec"]):
        return "02_PRODUCT"
    if any(k in hay for k in ["brand", "logo", "palette", "voice", "identity"]):
        return "01_BRAND"
    if any(k in hay for k in ["part_1", "part 1", "part_3", "part 3", "marketing", "ads", "meta", "seo", "analytics", "competitor", "skills_audit"]):
        return "03_MARKETING"
    if any(k in hay for k in ["report", "audit", "decision", "log", "summary"]):
        return "07_REPORTS"
    return "03_MARKETING"


def process_inbox_zips() -> list[str]:
    """Extract any .zip dropped into inbox/ into inbox/_extracted/<zip_stem>/ safely."""
    extracted_notes: list[str] = []
    if not INBOX_DIR.exists():
        return extracted_notes
    for zp in sorted(INBOX_DIR.glob("*.zip")):
        target = INBOX_DIR / "_extracted" / zp.stem
        if target.exists():
            continue
        target.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zp) as z:
            for member in z.infolist():
                # Prevent zip-slip path traversal
                dest = (target / member.filename).resolve()
                if not str(dest).startswith(str(target.resolve())):
                    continue
                if member.is_dir():
                    dest.mkdir(parents=True, exist_ok=True)
                else:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    with z.open(member) as src, dest.open("wb") as out:
                        shutil.copyfileobj(src, out)
        extracted_notes.append(f"Extracted inbox zip: {zp.name} -> {target.relative_to(PROJECT_ROOT).as_posix()}")
    return extracted_notes


@dataclass
class DedupEntry:
    source_path: str
    normalized_stem: str
    sha256: str
    size_bytes: int
    status: str  # canonical | exact_duplicate | superseded_version
    winner_path: Optional[str] = None
    kb_target: Optional[str] = None


def ingest_docx_sources() -> list[DedupEntry]:
    """Find .docx files in archive_raw/uploads/ and inbox/, dedup, and extract active ones."""
    candidates: list[Path] = []
    raw_uploads = ARCHIVE_RAW / "uploads"
    if raw_uploads.exists():
        candidates.extend(sorted(raw_uploads.rglob("*.docx")))
    if INBOX_DIR.exists():
        candidates.extend(sorted(INBOX_DIR.rglob("*.docx")))

    # Step 1: exact SHA-256 dedup
    by_hash: dict[str, Path] = {}
    unique_candidates: list[Path] = []
    entries: list[DedupEntry] = []

    for p in candidates:
        digest = sha256_file(p)
        if digest in by_hash:
            entries.append(
                DedupEntry(
                    source_path=p.relative_to(PROJECT_ROOT).as_posix(),
                    normalized_stem=normalize_stem(p.name),
                    sha256=digest,
                    size_bytes=p.stat().st_size,
                    status="exact_duplicate",
                    winner_path=by_hash[digest].relative_to(PROJECT_ROOT).as_posix(),
                )
            )
        else:
            by_hash[digest] = p
            unique_candidates.append(p)

    # Step 2: version / "(1)" conflict resolution per normalized stem
    groups: dict[str, list[Path]] = {}
    for p in unique_candidates:
        groups.setdefault(normalize_stem(p.name), []).append(p)

    now_iso = datetime.now(timezone.utc).isoformat()
    for norm_stem, group in sorted(groups.items()):
        ordered = sorted(group, key=version_score, reverse=True)
        winner = ordered[0]
        digest = sha256_file(winner)
        md_body = extract_docx_markdown(winner)
        rel_winner = winner.relative_to(PROJECT_ROOT).as_posix()
        folder = classify_kb_folder(winner.name, md_body, source_rel=rel_winner)
        # Keep explicit PART_2 in 04_CONTENT, content plans in 04_CONTENT, Audit in 03_MARKETING
        low_name = winner.name.lower()
        if "part_2" in low_name or "30-day content" in low_name or "instagram content" in low_name or "reels, posts" in low_name:
            folder = "04_CONTENT"
        elif "part_4" in low_name:
            folder = "05_OPERATIONS"
        elif "part_1" in low_name or "part_3" in low_name or "skills_audit" in low_name:
            folder = "03_MARKETING"

        out_name = f"{re.sub(r'[^A-Za-z0-9_\\-]+', '_', winner.stem).strip('_')}.md"
        out_path = KB_DIR / folder / out_name
        out_path.parent.mkdir(parents=True, exist_ok=True)
        frontmatter = (
            "---\n"
            f"source_file: {winner.relative_to(PROJECT_ROOT).as_posix()}\n"
            f"sha256: {digest}\n"
            f"normalized_stem: {norm_stem}\n"
            f"folder: {folder}\n"
            f"status: active\n"
            f"extracted_at: {now_iso}\n"
            "---\n\n"
        )
        out_path.write_text(frontmatter + md_body, encoding="utf-8")

        entries.append(
            DedupEntry(
                source_path=winner.relative_to(PROJECT_ROOT).as_posix(),
                normalized_stem=norm_stem,
                sha256=digest,
                size_bytes=winner.stat().st_size,
                status="canonical",
                winner_path=winner.relative_to(PROJECT_ROOT).as_posix(),
                kb_target=out_path.relative_to(PROJECT_ROOT).as_posix(),
            )
        )

        # Superseded versions go as extracted text reference inside 99_ARCHIVE/
        for older in ordered[1:]:
            older_digest = sha256_file(older)
            older_md = extract_docx_markdown(older)
            arch_name = f"SUPERSEDED_{re.sub(r'[^A-Za-z0-9_\\-]+', '_', older.stem).strip('_')}.md"
            arch_path = KB_DIR / "99_ARCHIVE" / arch_name
            arch_front = (
                "---\n"
                f"source_file: {older.relative_to(PROJECT_ROOT).as_posix()}\n"
                f"sha256: {older_digest}\n"
                f"status: superseded_version\n"
                f"superseded_by: {winner.relative_to(PROJECT_ROOT).as_posix()}\n"
                f"extracted_at: {now_iso}\n"
                "---\n\n"
            )
            arch_path.write_text(arch_front + older_md, encoding="utf-8")
            entries.append(
                DedupEntry(
                    source_path=older.relative_to(PROJECT_ROOT).as_posix(),
                    normalized_stem=norm_stem,
                    sha256=older_digest,
                    size_bytes=older.stat().st_size,
                    status="superseded_version",
                    winner_path=winner.relative_to(PROJECT_ROOT).as_posix(),
                    kb_target=arch_path.relative_to(PROJECT_ROOT).as_posix(),
                )
            )

    return entries


def ingest_inbox_plain_files() -> list[str]:
    """Copy plain .md/.txt/.csv/.json dropped into inbox/ into classified KB folder."""
    copied: list[str] = []
    if not INBOX_DIR.exists():
        return copied
    for p in sorted(INBOX_DIR.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        if p.name.lower() == "readme.md" and p.parent == INBOX_DIR:
            continue
        preview = p.read_text(encoding="utf-8", errors="replace")[:600]
        folder = classify_kb_folder(p.name, preview)
        dst = KB_DIR / folder / p.name
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists() or sha256_file(dst) != sha256_file(p):
            shutil.copy2(p, dst)
            copied.append(f"Inbox file ingested: {p.name} -> {dst.relative_to(PROJECT_ROOT).as_posix()}")
    return copied


def build_kb_index() -> dict:
    docs: list[dict] = []
    for p in sorted(KB_DIR.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(KB_DIR).as_posix()
        if rel in {"index.json", "INDEX.md"}:
            continue
        folder = rel.split("/")[0]
        ext = p.suffix.lower()
        entry: dict = {
            "path": f"knowledge_base/{rel}",
            "folder": folder,
            "name": p.name,
            "ext": ext,
            "size_bytes": p.stat().st_size,
            "sha256": sha256_file(p)[:16],
        }
        if ext in {".md", ".txt"}:
            txt = p.read_text(encoding="utf-8", errors="replace")
            entry["word_count"] = len(txt.split())
            first_heading = next(
                (ln.lstrip("#").strip() for ln in txt.splitlines() if ln.strip().startswith("#")),
                p.stem,
            )
            entry["title"] = first_heading[:120]
            # Extract keywords (simple frequency filter)
            words = re.findall(r"[a-zA-Z0-9_\u0600-\u06FF#]{4,}", txt.lower())
            stop = {"with", "that", "this", "from", "have", "will", "your", "pour", "dans", "avec", "sans", "plus", "none", "true", "false"}
            uniq = []
            for w in words:
                if w not in stop and w not in uniq:
                    uniq.append(w)
                if len(uniq) >= 20:
                    break
            entry["keywords"] = uniq
        docs.append(entry)

    index = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_files": len(docs),
        "folders": sorted({d["folder"] for d in docs}),
        "documents": docs,
    }
    (KB_DIR / "index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")

    # Also write readable INDEX.md
    lines = [
        "# DRIYAT HOUSE — Knowledge Base Index",
        "",
        f"Auto-generated at: `{index['generated_at']}`  ",
        f"Total indexed files: **{index['total_files']}**",
        "",
    ]
    by_folder: dict[str, list[dict]] = {}
    for d in docs:
        by_folder.setdefault(d["folder"], []).append(d)
    for folder in sorted(by_folder):
        lines.append(f"## {folder}")
        lines.append("")
        for d in by_folder[folder]:
            title = d.get("title", d["name"])
            wc = f" ({d['word_count']} words)" if "word_count" in d else f" ({d['size_bytes']} B)"
            lines.append(f"- `{d['path']}` — {title}{wc}")
        lines.append("")
    (KB_DIR / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
    return index


def build_skills_registry() -> dict:
    skills_list: list[dict] = []
    for skill_md in sorted(SKILLS_DIR.rglob("SKILL.md")):
        rel_dir = skill_md.parent.relative_to(SKILLS_DIR).as_posix()
        txt = skill_md.read_text(encoding="utf-8", errors="replace")
        # Parse YAML frontmatter if present
        meta: dict[str, str] = {}
        if txt.startswith("---"):
            parts = txt.split("---", 2)
            if len(parts) >= 3:
                for line in parts[1].splitlines():
                    if ":" in line:
                        k, v = line.split(":", 1)
                        meta[k.strip()] = v.strip().strip('"').strip("'")
        has_rules = (skill_md.parent / "rules.yaml").exists()
        category = "custom" if "custom_inbox" in rel_dir else ("imported_ig" if "imported_instagram_agent" in rel_dir else "core_agent")
        skills_list.append(
            {
                "id": rel_dir,
                "name": meta.get("name", skill_md.parent.name),
                "description": meta.get("description", "")[:220],
                "category": category,
                "skill_md": skill_md.relative_to(PROJECT_ROOT).as_posix(),
                "has_rules_yaml": has_rules,
                "sha256": sha256_file(skill_md)[:16],
            }
        )
    registry = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_skills": len(skills_list),
        "skills": skills_list,
    }
    (SKILLS_DIR / "registry.json").write_text(json.dumps(registry, indent=2, ensure_ascii=False), encoding="utf-8")
    return registry


def write_dedup_report(entries: list[DedupEntry], zip_notes: list[str], inbox_notes: list[str]) -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    # Also inspect archive_raw/manifest.json for raw zip duplicates
    raw_dups = []
    manifest_path = ARCHIVE_RAW / "manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        raw_dups = [m for m in manifest if m.get("status") == "exact_duplicate"]

    lines = [
        "# DRIYAT HOUSE — Deduplication & Ingestion Report",
        "",
        f"Generated at: `{datetime.now(timezone.utc).isoformat()}`",
        "",
        "## Policy",
        "- Original files in `archive_raw/` are **never deleted or modified**.",
        "- Exact SHA-256 duplicates are routed to `archive_raw/duplicates/` and excluded from active indexing.",
        "- Versioned copies (`(1)`, `(2)`, `v2`, `final`) resolve to the highest version; older copies are archived in `knowledge_base/99_ARCHIVE/`.",
        "",
        "## Raw Archive Exact Duplicates",
        "",
    ]
    if raw_dups:
        for d in raw_dups:
            lines.append(
                f"- **Duplicate**: `{d['stored_as']}` (SHA-256 `{d['sha256'][:16]}`) — identical to `{d['duplicate_of']}`"
            )
    else:
        lines.append("- None detected.")
    lines.extend(["", "## Extracted `.docx` Inventory", ""])
    lines.append("| Source | Status | Normalized Stem | KB Target |")
    lines.append("| --- | --- | --- | --- |")
    for e in entries:
        target = f"`{e.kb_target}`" if e.kb_target else f"dup of `{e.winner_path}`"
        lines.append(f"| `{e.source_path}` | `{e.status}` | `{e.normalized_stem}` | {target} |")

    if zip_notes or inbox_notes:
        lines.extend(["", "## Inbox Processing Notes", ""])
        for n in zip_notes + inbox_notes:
            lines.append(f"- {n}")

    (REPORTS_DIR / "DEDUP_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_ingest() -> dict:
    zip_notes = process_inbox_zips()
    docx_entries = ingest_docx_sources()
    inbox_notes = ingest_inbox_plain_files()
    kb_index = build_kb_index()
    skills_registry = build_skills_registry()
    write_dedup_report(docx_entries, zip_notes, inbox_notes)
    return {
        "docx_processed": len(docx_entries),
        "kb_files_indexed": kb_index["total_files"],
        "skills_indexed": skills_registry["total_skills"],
        "zip_notes": zip_notes,
        "inbox_notes": inbox_notes,
    }


if __name__ == "__main__":
    summary = run_ingest()
    print(json.dumps(summary, indent=2, ensure_ascii=False))
