$ErrorActionPreference = "Stop"
Write-Host "=== DRIYAT HOUSE Multi-Agent Setup (Windows PowerShell, 0 DH) ==="

# 1. Create .env from template if missing
if (-not (Test-Path ".env") -and (Test-Path ".env.example")) {
    Copy-Item ".env.example" ".env"
    Write-Host "[OK] Created .env from .env.example — fill your free-tier keys."
}

# 2. Install lightweight zero-cost Python packages
Write-Host "[INFO] Installing core packages from requirements.txt..."
python -m pip install -r requirements.txt

# 3. Run auto-ingest & indexing
Write-Host "[INFO] Indexing knowledge base & skills..."
python scripts/ingest.py

# 4. Run dry-run smoke test
Write-Host "[INFO] Running dry-run verification..."
python run_driyat.py --task daily_report --dry-run

Write-Host ""
Write-Host "=== NEXT STEPS ==="
Write-Host "1. Review config/plug-ins.json for Antigravity marketplace plugins (Drive, Sheets, Canva, GitHub)."
Write-Host "2. Fill keys in .env (local) & GitHub Secrets (for 0-DH cloud cron automation):"
Write-Host "   - GEMINI_API_KEY (free tier at https://aistudio.google.com/apikey)"
Write-Host "   - GROQ_API_KEY (optional free fallback at https://console.groq.com/keys)"
Write-Host "   - TELEGRAM_BOT_TOKEN & TELEGRAM_CHAT_ID (optional reports & approval alerts)"
Write-Host "3. Drop your remaining 01_BRAND -> 07_REPORTS + 99_ARCHIVE archive into inbox/ and run: python scripts/ingest.py"
