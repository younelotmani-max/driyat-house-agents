---
source_file: inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Financial Management Procedures.docx
sha256: dcd09fd9bbae7367ec0e109280e0f97b9af931eaae55f4802b067d6689fc26de
status: superseded_version
superseded_by: inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Financial Management Procedures(1).docx
extracted_at: 2026-12-30T21:27:40.899884+00:00
---

# Financial Management Procedures

Standard Operating Procedures for financial tracking, reporting, and ledger reconciliation for DRIYAT HOUSE.

# 1. Document Control

| Property | Value | Classification |
| --- | --- | --- |
| Brand | DRIYAT HOUSE | VERIFIED |
| Folder Path | 03_FINANCE | VERIFIED |
| Status | Active Draft (December 2026) | VERIFIED |
| Source of Truth | DRIYAT_HOUSE_OS | VERIFIED |

# 2. Financial Source of Truth

The central operating database DRIYAT_HOUSE_OS serves as the sole source of truth for all financial metrics, unit economics, and ledger entries.

- Ledger Exclusivity [VERIFIED]: All actual starting capital, individual transactions, sales volumes, supplier invoices, delivery fees, payment collection costs, and final net profits must be recorded exclusively in DRIYAT_HOUSE_OS. No secondary offline or unlinked ledgers are recognized.

- Product Pricing Standard [VERIFIED]: The fixed product selling price is strictly 189 DH with Free Delivery. The price must never be listed or recorded as 199 DH.

# 3. Daily & Weekly Financial Procedures [RECOMMENDATION]

To ensure operational transparency, data integrity, and cash liquidity, personnel must adhere to the following recurring financial routines:

- Expense and Invoice Ingestion:

- Record every incoming expense, supplier invoice, and payment immediately upon incurrence.

- Upload and organize supporting documentation (receipts, delivery slips, payment confirmations) directly into 03_FINANCE/Expenses or 02_PRODUCTS_SUPPLIERS/Purchase_Invoices.

- Cash on Delivery (COD) Reconciliation:

- Do not mark projected or transit COD collections as realized cash.

- Reconcile delivered COD orders against official carrier settlement sheets prior to recognizing funds as actual realized revenue.

- Cross-check carrier remittance deductions (shipping fees, returned item fees) directly against system records.

- Capital & Asset Separation:

- Maintain strict, non-negotiable separation between personal funds and DRIYAT HOUSE corporate capital.

- All company purchases, operational software subscriptions, inventory acquisitions, and courier payments must originate directly from business-designated accounts.

# 4. Missing Information Required from Owner

The following baseline financial parameters remain unverified and require owner validation before the financial ledger can be formally closed:

| Data Item | Current Status | Action Required |
| --- | --- | --- |
| Actual Verified Starting Capital | UNKNOWN | Update in DRIYAT_HOUSE_OS |
| Bank Account Starting Balances | UNKNOWN | Update in DRIYAT_HOUSE_OS |
| Cash-in-Hand Starting Balances | UNKNOWN | Update in DRIYAT_HOUSE_OS |
| Exact Unit Landed Costs (COGS) | UNKNOWN | Update in DRIYAT_HOUSE_OS |
| Packaging & Fulfillment Costs per Unit | UNKNOWN | Update in DRIYAT_HOUSE_OS |
| Active Carrier Fee & Return Penalty Schedules | UNKNOWN | Update in DRIYAT_HOUSE_OS |
