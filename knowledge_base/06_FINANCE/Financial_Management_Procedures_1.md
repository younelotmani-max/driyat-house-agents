---
source_file: inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Financial Management Procedures(1).docx
sha256: c44393345362af48e7d6e56cf76c50f5c78bf05688a1bf89ce2797a69bafc293
normalized_stem: financial_management_procedures
folder: 06_FINANCE
status: active
extracted_at: 2026-12-30T21:27:40.899884+00:00
---

# Financial Management Procedures

Standard Operating Procedures for financial control, expense accounting, revenue reconciliation, and budget governance for DRIYAT HOUSE.

# 1. Foundational Policies & Data Integrity

## Single Source of Truth [VERIFIED]

All actual financial data, operational expenses, inventory stock, sales volumes, and net profit computations reside exclusively in the Google Sheets workbook DRIYAT_HOUSE_OS.

- Under no circumstances should team members create shadow accounting documents, manual ledgers, or duplicate financial figures within operational documents.

- Informational documents, briefs, and SOPs may reference policies and targets, but real-time balances and historical ledgers are valid only when extracted directly from DRIYAT_HOUSE_OS.

## Commercial Anchor [VERIFIED]

- Standard Selling Price: 189 DH (Includes Free Delivery across Morocco).

- Strict Pricing Rule: Never reference, list, or invoice at 199 DH. Any historical or external reference to 199 DH is superseded by the 189 DH commercial baseline.

# 2. Core Recording Procedures

To maintain accounting precision in DRIYAT_HOUSE_OS, all incoming and outgoing financial transactions must comply with the recording standards below.

## 2.1 Daily Expense Entry Rules [RECOMMENDATION]

Every operational expense must be entered into the ledger within 24 hours of occurrence. Each record requires:

- Date: Timestamp of transaction (DD/MM/YYYY).

- Expense Category: Correct designation based on standardized accounting buckets.

- Amount: Denominated strictly in Moroccan Dirhams (MAD).

- Receipt Reference: Digital link to scanned receipt, invoice, or payout voucher.

- Owner Approval: Documented verification tag from the business owner.

## 2.2 Expense Categorization Structure [VERIFIED]

Do not aggregate distinct costs into generic categories. All transactions must be allocated to one of the following accounts:

| Category | Definition & Eligible Items | Allocation Notes |
| --- | --- | --- |
| Product Samples | Initial supplier prototypes, test batches, and trial units. | Non-inventory asset/R&D expense. |
| Stock Purchases | Bulk product manufacturing, primary unit replenishment. | Capitalized into inventory value. |
| Packaging | Primary boxes, pouches, protective wraps, and unboxing collateral. | Tracked as direct cost per unit. |
| Delivery & Logistics | Forward shipping, Cash-on-Delivery (COD) fees, and courier handling. | Variable fulfillment expense. |
| Marketing Spend | Paid performance media (Meta, TikTok), influencer gifting, and creative assets. | Operational customer acquisition cost. |

## 2.3 Cash-on-Delivery (COD) Courier Reconciliation [RECOMMENDATION]

Because customer payments are collected upon delivery, courier settlements require continuous verification:

- Cadence: Weekly reconciliation every Monday for the preceding week's settled deliveries.

- Procedure: Cross-reference courier manifest payout reports against the "Delivered" order status ledger in DRIYAT_HOUSE_OS.

- Discrepancy Threshold: Any mismatch between courier remittances and delivered order values must be flagged immediately for courier audit before clearing the payout.

# 3. Governance & Authority Matrix

Financial operations at DRIYAT HOUSE operate under centralized control.

| Action Item | Operational Authority | Owner Authorization Required? [VERIFIED] |
| --- | --- | --- |
| Supplier Payments | Prepares invoice & balance check | Yes — Mandatory prior to fund release |
| Customer Refunds | Validates return condition | Yes — Mandatory prior to transfer |
| Stock Replenishment | Identifies reorder trigger points | Yes — Mandatory purchase order approval |
| Budget Reallocations | Proposes marketing/operational shifts | Yes — Mandatory before budget modification |

No employee, contractor, or partner has the authority to disburse funds, confirm refunds, or execute procurement without explicit written owner approval.

# 4. Monthly Closing Checklist

At the end of each calendar month, the following verification checklist must be executed before closing the financial ledger in DRIYAT_HOUSE_OS:

- Cash & Bank Account Reconciliation [VERIFIED]: Match ending balances on bank account statements and physical cash drawers against recorded cash inflows/outflows.

- Courier Receivables Settlement [VERIFIED]: Confirm all in-transit and delivered COD balances from couriers have either been received or logged as pending accounts receivable.

- Returned Inventory Audit [VERIFIED]: Reconcile returned packages (NPAs / refused parcels) back into stock inventory counts; separate damaged goods from restockable units.

- Ad Platform Invoices Audit [VERIFIED]: If active paid advertising is running, download official VAT invoices from Meta/TikTok Ads Manager and reconcile against recorded marketing credit card charges.

- Working Capital Assessment [ASSUMPTION]: Review available liquidity against upcoming 30-day stock replenishment requirements.

- Unsettled Courier Inquiries [UNKNOWN]: Identify any open dispute tickets regarding damaged parcels or unremitted cash collections awaiting logistics partner resolution.
