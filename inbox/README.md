# Drop-in Inbox (Auto-Ingested)

Drop any new files here — **ZIP archives** (including your full `01_BRAND -> 07_REPORTS + 99_ARCHIVE` export!), **`.docx`**, **`.md`**, **`.txt`**, **`.csv`**, or **`.json`** files.

When you run:
```bash
python scripts/ingest.py
```
(or on every scheduled GitHub Actions run!), the system will automatically:
1. Extract `.zip` files safely (with zip-slip protection).
2. Deduplicate exact SHA-256 copies and resolve `(1)` / `(2)` / `v2` / `final` conflicts (never deleting originals; superseded copies go to `knowledge_base/99_ARCHIVE/`).
3. Extract `.docx` text and tables to Markdown.
4. Classify files into `knowledge_base/01_BRAND` .. `07_REPORTS`.
5. Rebuild `knowledge_base/index.json`, `knowledge_base/INDEX.md`, and `knowledge_base/07_REPORTS/DEDUP_REPORT.md`.
