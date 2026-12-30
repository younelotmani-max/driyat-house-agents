# DRIYAT HOUSE — Missing Inputs & Owner Checklist (`à vérifier`)

This file lists every missing archive, product spec, operational input, and secret needed to unlock full automated execution without guessing.

## 1. Missing Source Archive
- [ ] Upload the full `DRIYAT HOUSE` archive (`01_BRAND -> 07_REPORTS + 99_ARCHIVE` with additional `.docx` files & `(1)` copies) into `inbox/`, then run `python scripts/ingest.py` (it will automatically deduplicate, preserve originals, extract `.docx` text, and re-index everything!).

## 2. Finance & Unit Economics (Unlocks Paid Ads Guardrail)
- [ ] Bulk supplier unit cost (confirm if still `50 DH` or lower/higher at MOQ)
- [ ] Courier company name & shipping fee per delivered parcel (MAD)
- [ ] Return / refused parcel (RTO) fee (MAD)
- [ ] COD collection fee (MAD or %)
- [ ] Extra packaging cost outside the 50 DH box (MAD)
- [ ] YouCan plan / transaction fee per order (MAD)
- [ ] Expected or actual confirmation rate & delivery rate (%) — leave `null` until real data exists!

## 3. Product Specs (Required before publishing YouCan product page & ads)
- [ ] Power type (USB plug-in vs rechargeable battery) + battery life if rechargeable
- [ ] Number of heat modes & actual temperatures (°C)
- [ ] Vibration/massage feature (yes/no)
- [ ] Materials, dimensions, adjustable waist range
- [ ] Safety warnings / auto shut-off / certifications
- [ ] Exact items inside the box
- [ ] Official delivery timeframe (cities) + return/warranty policy

## 4. Brand Assets & Social
- [ ] Exact Instagram handle (to fill Carousel Slide 4 `"DM US :"`)
- [ ] Update inner `"DRIYAT shop"` card inside Carousel Slide 1 (`1.png`) to `DRIYAT HOUSE`
- [ ] Real smartphone photos/clips of the 2 inspected sample units
