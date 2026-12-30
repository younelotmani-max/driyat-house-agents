# DRIYAT HOUSE — 0 DH Multi-Agent E-Commerce System

Système multi-agent 100% gratuit (**0 DH**) dédié à **DRIYAT HOUSE** (YouCan, Maroc COD, produit test : **Ceinture chauffante à 189 DH, livraison gratuite**, palette `#F5EDE4` 80% / `#754C50` 15% / `#D9A9A9` 5%).

## Architecture
- `archive_raw/` — Copies originales intouchées (`uploads/` + `duplicates/` isolés via SHA-256 + `manifest.json`).
- `inbox/` — Déposez ici n'importe quel `.zip` (ex: archive `01_BRAND -> 07_REPORTS + 99_ARCHIVE`), `.docx`, `.md`, `.csv`, `.json` : `python scripts/ingest.py` déduplique, extrait et ré-indexe automatiquement.
- `knowledge_base/` — Base structurée (`01_BRAND` .. `07_REPORTS` + `99_ARCHIVE`) + `index.json` & `INDEX.md`.
- `skills/` — 1 dossier par agent (`SKILL.md` + `rules.yaml`) + les **13 skills** importés de `instagram-agent.zip` + `skills/custom_inbox/` pour ajouter vos nouveaux skills.
- `memory/` — `brand_memory.json`, `decisions_log.jsonl`, `runs_history.jsonl`, `pending_approvals.json`.
- `core/` — Guardrails déterministes (`guardrails.py`), routeur LLM 0 DH Gemini/Groq/Dry-Run (`llm_client.py`), notifications Telegram (`telegram_notifier.py`), approbations humaines (`approvals.py`), pont Drive/Sheets append-only (`drive_sheets_bridge.py`).
- `agents/` — Équipe de **7 agents** + orchestrateur **Draft → Critique → Final (max 3 rounds)**.
- `.github/workflows/driyat_agents.yml` — Automatisation **0 DH** qui tourne même PC éteint (cron quotidien + hebdomadaire + envoi Telegram).

## Les 7 Agents
1. `marketing_growth` — Meta Ads, funnel, angles COD Maroc
2. `instagram_social` — Plan 30 jours, hooks, captions Darija/FR (intègre les 13 skills `instagram-agent`)
3. `design_reels_creative` — Briefs Canva, concepts Reels, palette `#F5EDE4` / `#754C50` / `#D9A9A9`
4. `sheets_drive_ops` — Audit log, déduplication, sync Drive/Sheets (lecture + append uniquement sans validation)
5. `youcan_cro` — Page produit mobile-first, FAQ, objections, bundles
6. `finance_margin_guard` — Unit economics (189 DH, livraison gratuite) + **BLOCAGE HARD** si marge négative ou données `à vérifier`
7. `customer_care_qa` — Réponses Darija/FR, retours, rapport quotidien/hebdo, audit anti-hallucination

## Guardrails stricts (enforcés en code Python)
- **0 chiffre inventé / 0 promesse médicale / 0 faux avis / 0 fausse urgence** (`à vérifier` obligatoire).
- **Human Approval obligatoire** avant :
  - `(a) META_ADS_BUDGET` — changement/lancement budget Meta Ads
  - `(b) YOUCAN_PRICE_PROMO` — changement prix/promo/bundle YouCan
  - `(c) DRIVE_SHEETS_MUTATION` — suppression ou écrasement dans Drive/Sheets

## Utilisation rapide
```powershell
# 1. Ingestion & indexation automatique
python scripts/ingest.py

# 2. Test complet hors-ligne (sans clé API)
python run_driyat.py --task daily_report --dry-run

# 3. Exécution live (avec GEMINI_API_KEY ou GROQ_API_KEY dans .env)
python run_driyat.py --auto-ingest --task weekly_plan --rounds 3 --send-telegram
```

## Tâches prêtes (`--task`)
`daily_report`, `weekly_plan`, `instagram_30day`, `design_briefs`, `product_page`, `finance_audit`, `custom`

## Secrets nécessaires (0 DH Free Tier)
À mettre dans `.env` (local) **et** dans GitHub Repo → Settings → Secrets and variables → Actions :
- `GEMINI_API_KEY` *(recommandé, gratuit)*
- `GROQ_API_KEY` *(optionnel, fallback gratuit)*
- `TELEGRAM_BOT_TOKEN` & `TELEGRAM_CHAT_ID` *(optionnel, rapports & alertes)*
- `GOOGLE_SERVICE_ACCOUNT_JSON`, `GOOGLE_SHEET_ID`, `GOOGLE_DRIVE_FOLDER_ID` *(optionnel, sync Sheets/Drive)*
