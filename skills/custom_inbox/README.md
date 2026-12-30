# Custom Skills Drop-in Folder

Add any new skill folder here containing a `SKILL.md` file (and optional `rules.yaml`), for example:
```
skills/custom_inbox/
  tiktok-morocco/
    SKILL.md
    rules.yaml
```
Then run `python scripts/ingest.py` (or wait for the next GitHub Actions run).
It will be automatically registered in `skills/registry.json` and made discoverable to the multi-agent system!
