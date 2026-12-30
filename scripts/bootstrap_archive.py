#!/usr/bin/env python3
"""
Preserve untouched uploaded files in archive_raw/, separate SHA-256 duplicates,
and extract ready-made assets (instagram-agent skills & carousel PNGs).
Never modifies or deletes source files.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import zipfile
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
UPLOAD_SRC = Path(
    r"C:\Users\__uness\.gemini\antigravity\brain\f1300171-7bb9-47a9-bb97-ffa68085a323\.user_uploaded"
)
SCRATCH_ROOT = Path(r"C:\Users\__uness\.gemini\antigravity\scratch")

FRIENDLY_NAMES = {
    "media_1798663348143_502cba20.zip": "instagram-agent.zip",
    "media_1798663364701_9f6ad6d8.zip": "Publication_Instagram_-_DRIYAT_SHOP__Elevate_Your_Lifestyle_(1).zip",
    "media_1798663377566_864a5bc2.zip": "instagram-agent__upload2.zip",
    "media_1798663388374_54872d82.docx": "DRIYAT_SHOP_PART_1_Market_Strategy_Product_Customer_Research.docx",
    "media_1798663396585_a04337ec.docx": "DRIYAT_SHOP_PART_2_Brand_Design_Content_Creative_Production.docx",
    "media_1798663406672_ad2da6e9.docx": "DRIYAT_SHOP_Marketing_Skills_Audit_AI_Allocation.docx",
    "media_1798663420726_2802e4a8.docx": "DRIYAT_SHOP_PART_3_Acquisition_SEO_Advertising_Measurement.docx",
    "media_1798663435634_2dff462f.docx": "DRIYAT_SHOP_PART_4_Ecommerce_Conversion_Customer_Ops_Retention.docx",
    "media_1798663448783_d0578367.jpg": "DRIYAT_HOUSE_Logo.jpg",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_dirs() -> None:
    dirs = [
        "archive_raw/uploads",
        "archive_raw/duplicates",
        "inbox",
        "knowledge_base/01_BRAND/assets/carousel_01",
        "knowledge_base/02_PRODUCT",
        "knowledge_base/03_MARKETING",
        "knowledge_base/04_CONTENT",
        "knowledge_base/05_OPERATIONS",
        "knowledge_base/06_FINANCE",
        "knowledge_base/07_REPORTS/runs",
        "knowledge_base/99_ARCHIVE",
        "skills/instagram_social/imported_instagram_agent",
        "skills/custom_inbox",
        "memory",
        "config",
        "core",
        "agents",
        "scripts",
        "tests",
        ".github/workflows",
    ]
    for d in dirs:
        (PROJECT_ROOT / d).mkdir(parents=True, exist_ok=True)


def preserve_uploads() -> list[dict]:
    raw_dir = PROJECT_ROOT / "archive_raw" / "uploads"
    dup_dir = PROJECT_ROOT / "archive_raw" / "duplicates"
    seen: dict[str, str] = {}
    manifest: list[dict] = []

    if not UPLOAD_SRC.exists():
        print(f"[WARN] Upload source not found: {UPLOAD_SRC}")
        return manifest

    for sp in sorted(UPLOAD_SRC.iterdir()):
        if not sp.is_file():
            continue
        digest = sha256_file(sp)
        target_name = FRIENDLY_NAMES.get(sp.name, sp.name)
        if digest in seen:
            dst = dup_dir / target_name
            status = "exact_duplicate"
            dup_of = seen[digest]
        else:
            seen[digest] = target_name
            dst = raw_dir / target_name
            status = "canonical_raw"
            dup_of = None
        shutil.copy2(sp, dst)
        manifest.append(
            {
                "original_upload": sp.name,
                "stored_as": dst.relative_to(PROJECT_ROOT).as_posix(),
                "size_bytes": sp.stat().st_size,
                "sha256": digest,
                "status": status,
                "duplicate_of": dup_of,
                "ingested_at": datetime.now(timezone.utc).isoformat(),
            }
        )

    out = PROJECT_ROOT / "archive_raw" / "manifest.json"
    out.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    return manifest


def extract_assets() -> None:
    raw_dir = PROJECT_ROOT / "archive_raw" / "uploads"

    # 1. Logo
    logo = raw_dir / "DRIYAT_HOUSE_Logo.jpg"
    if logo.exists():
        shutil.copy2(logo, PROJECT_ROOT / "knowledge_base/01_BRAND/assets/DRIYAT_HOUSE_Logo.jpg")

    # 2. Instagram carousel PNGs
    carousel_zip = raw_dir / "Publication_Instagram_-_DRIYAT_SHOP__Elevate_Your_Lifestyle_(1).zip"
    if carousel_zip.exists():
        dst_dir = PROJECT_ROOT / "knowledge_base/01_BRAND/assets/carousel_01"
        with zipfile.ZipFile(carousel_zip) as z:
            z.extractall(dst_dir)

    # 3. instagram-agent.zip (13 ready-made skills + Python tools)
    ig_zip = raw_dir / "instagram-agent.zip"
    if ig_zip.exists():
        dst_dir = PROJECT_ROOT / "skills/instagram_social/imported_instagram_agent"
        with zipfile.ZipFile(ig_zip) as z:
            z.extractall(dst_dir)

    # 4. Reference existing HyperFrames reels (read-only inventory, do not duplicate large MP4s)
    reel_refs = []
    for reel_name in ["driyat-house-reel-01", "driyat-house-reel-02"]:
        rp = SCRATCH_ROOT / reel_name
        if rp.exists():
            mp4s = [p.name for p in sorted(rp.glob("*.mp4"))]
            reel_refs.append(
                {
                    "project": reel_name,
                    "path": str(rp),
                    "videos": mp4s,
                }
            )
    ref_path = PROJECT_ROOT / "knowledge_base/04_CONTENT/EXISTING_REELS_INVENTORY.json"
    ref_path.write_text(json.dumps(reel_refs, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    ensure_dirs()
    manifest = preserve_uploads()
    extract_assets()
    print(f"Bootstrapped {len(manifest)} uploaded files into archive_raw/.")
    for m in manifest:
        tag = "DUP" if m["status"] == "exact_duplicate" else "OK "
        print(f"  [{tag}] {m['stored_as']} ({m['size_bytes']} B) sha256:{m['sha256'][:12]}")


if __name__ == "__main__":
    main()
