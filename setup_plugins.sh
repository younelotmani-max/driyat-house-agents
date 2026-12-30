#!/usr/bin/env bash
set -euo pipefail

echo "=== DRIYAT HOUSE Multi-Agent Setup (0 DH Free Tier) ==="

# 1. Create .env from template if missing
if [ ! -f ".env" ] && [ -f ".env.example" ]; then
  cp ".env.example" ".env"
  echo "[OK] Created .env from .env.example — fill your API keys!"
fi

# 2. Install lightweight zero-cost Python packages
if command -v python3 >/dev/null 2>&1; then
  PY=python3
else
  PY=python
fi

echo "[INFO] Installing requirements.txt using $PY..."
"$PY" -m pip install -r requirements.txt

# 3. Auto-ingest & index knowledge base + skills
echo "[INFO] Running knowledge base & skills indexer..."
"$PY" scripts/ingest.py

# 4. Run smoke test
echo "[INFO] Running dry-run verification..."
"$PY" run_driyat.py --task daily_report --dry-run

echo ""
echo "=== NEXT STEPS (Antigravity Plugins & Secrets) ==="
echo "1. Open config/plug-ins.json to see connected/recommended plugins:"
echo "   - Google Drive  (antigravity-plugins-official/plugin/gdrive)"
echo "   - Google Sheets (antigravity-plugins-official/plugin/gsheets)"
echo "   - Canva         (antigravity-plugins-partners/plugin/canva)"
echo "   - GitHub        (antigravity-plugins-official/plugin/github)"
echo "2. Add your free-tier secrets to .env (local) and GitHub Repo Secrets (cron):"
echo "   GEMINI_API_KEY, GROQ_API_KEY (optional fallback), TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID"
echo "3. Drop any extra .zip/.docx/skills into inbox/ or skills/custom_inbox/ and run: $PY scripts/ingest.py"
