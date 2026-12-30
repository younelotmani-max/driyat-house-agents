---
source_file: inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Product Profitability Framework.docx
sha256: f6e8d03a98f8c8a10e0d3e24ed8440438d89e73c79c1f98f814fd746b4e16cc4
status: superseded_version
superseded_by: inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Product Profitability Framework(1).docx
extracted_at: 2026-12-30T21:27:40.899884+00:00
---

# DRIYAT HOUSE — Product Profitability Framework

Core unit economics baseline, cost structure, and decision framework for evaluating product viability.

# 1. Revenue Baseline [VERIFIED]

The core pricing structure for this unit is locked under the following parameters:

- Product: Ceinture chauffante

- Fixed Selling Price: 189 DH

- Customer Delivery Fee: 0 DH (Free Delivery)

- Gross Revenue per Delivered Order: 189 DH

# 2. Profitability Structure Table

All direct product and fulfillment costs remain unconfirmed until actual supplier, logistics, and advertising partner invoices are established. Projections must not be fabricated.

| Cost Component | Unit Value (DH) | Status | Notes |
| --- | --- | --- | --- |
| Gross Revenue per Delivered Order | 189 DH | VERIFIED | Fixed customer billing price |
| Product Cost (COGS) | UNKNOWN | UNKNOWN | Supplier procurement unit cost |
| Packaging & Branding | UNKNOWN | UNKNOWN | Boxes, inserts, and direct packaging materials |
| Carrier Delivery Fee (outbound) | UNKNOWN | UNKNOWN | Last-mile courier fee on successful deliveries |
| COD Refusal / Return Fee Provision | UNKNOWN | UNKNOWN | Net cost of uncollected or returned shipments allocated per delivered unit |
| Payment / COD Collection Fee | UNKNOWN | UNKNOWN | Courier cash handling or remittance fee |
| Ad Spend per Delivered Order (CPA) | UNKNOWN | UNKNOWN | Blended customer acquisition cost per confirmed delivery |
| Contribution Margin & Net Profit | UNKNOWN | UNKNOWN | Calculate only in DRIYAT_HOUSE_OS once inputs are verified |

# 3. Break-Even & Decision Rules [RECOMMENDATION]

## Target Threshold Formulation

The maximum allowable customer acquisition cost to prevent unprofitable order fulfillment is governed strictly by the following relationship:

Break-Even CPA = 189 DH - (COGS + Packaging + Outbound Delivery + Return Provision + Collection Fee)

## Advertising Governance Guidelines

- Cease Scaling Threshold: Never scale ad spend when the actual realized CPA approaches or exceeds the calculated Break-Even CPA.

- Input Validation Requirement: Do not compute target margins or allocate scaling budgets until all UNKNOWN line items in the profitability structure table are confirmed with verified partner figures in DRIYAT_HOUSE_OS.
