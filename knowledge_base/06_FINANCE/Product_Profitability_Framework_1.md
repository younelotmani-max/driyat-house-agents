---
source_file: inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Product Profitability Framework(1).docx
sha256: 7c3f42fd3c49d88573b5b86bd1673e4bb994eecb96931268fcd50b8e52ad2582
normalized_stem: product_profitability_framework
folder: 06_FINANCE
status: active
extracted_at: 2026-12-30T21:27:40.899884+00:00
---

# Product Profitability Framework: DRIYAT HOUSE

Standardized economic logic, verified constraints, and margin modeling for product commercialization.

# 1. Operating Rules & Source of Truth

- Central Source of Truth (VERIFIED): DRIYAT_HOUSE_OS serves as the sole authoritative repository for all live operational inputs, realized COGS, delivery provider agreements, confirmed marketing expenditures, and actual historical margin performance.

- Integrity Mandate: Zero fabricated profit figures, zero simulated ROAS figures, and zero hypothetical CPA benchmarks are permitted within this framework. All quantitative fields outside verified anchors remain marked as unverified until synced with DRIYAT_HOUSE_OS.

# 2. Anchor Facts (VERIFIED)

- Product: Ceinture chauffante

- Customer Facing Selling Price: 189 DH

- Shipping Terms: Free delivery included for the customer

- Pricing Restriction: Strictly enforce 189 DH. Do not use 199 DH under any circumstances across listings, creative assets, or economic models.

# 3. Unit Economics Framework

The unit economics model evaluates baseline financial viability per delivered unit. Specific currency allocations for cost line items are designated as unknown pending synchronization with verified data in DRIYAT_HOUSE_OS.

| Economic Layer | Component | Status / Value in Model | Function & Nature |
| --- | --- | --- | --- |
| Topline | Revenue per Delivered Order | 189 DH | Verified customer gross transaction value |
| Direct Costs | Product + Primary Box | UNKNOWN (DRIYAT_HOUSE_OS) | Landed unit manufacturing, procurement, and branded container cost |
|  | Courier / Last-Mile Shipping Fee | UNKNOWN (DRIYAT_HOUSE_OS) | Outbound transit fee per shipment attempt |
|  | Outer Packaging & Inserts | UNKNOWN (DRIYAT_HOUSE_OS) | Mailer bags, protective wrap, flyers, instruction manuals |
|  | Cash on Delivery (COD) Collection Fee | UNKNOWN (DRIYAT_HOUSE_OS) | Financial handling and cash remittance percentage/fee |
| Variable Allowances | Return / Refusal Allowance | UNKNOWN (DRIYAT_HOUSE_OS) | Blended two-way courier cost and packaging loss distributed over successful deliveries |
|  | Confirmation & Support Calls | UNKNOWN (DRIYAT_HOUSE_OS) | Call center/telecom verification cost per processed order |
|  | Marketing Acquisition (CPA / CAC) | UNKNOWN (DRIYAT_HOUSE_OS) | Media spend incurred per successfully delivered unit |

# 4. Key Profitability Formulas

Standard formulas applied across reporting and tracking infrastructure:

## Gross Margin

Measures production efficiency prior to logistical and promotional handling.

$$\text{Gross Margin} = \frac{189\text{ DH} - \text{Product & Packaging Cost}}{189\text{ DH}}$$

## Contribution Margin per Delivered Order

Measures final cash generation per realized delivery after all direct, variable, fulfillment, and promotional overhead.

$$\text{Contribution Margin} = 189\text{ DH} - \text{All Direct Costs} - \text{Return Cost} - \text{Marketing Cost}$$

## Break-Even CPA (Maximum Allowable CPA)

Defines the threshold where ad spend per delivered order yields zero net profit; any customer acquisition cost below this value is accretive to cash flow.

$$\text{Break-even CPA} = 189\text{ DH} - \text{Product & Packaging Cost} - \text{Shipping Fee} - \text{Return Reserve}$$

# 5. Sensitivity Review Checklist (RECOMMENDATION)

Cash-on-Delivery (COD) environments carry significant operational drag from order cancellation and return-to-origin (RTO) cycles. Complete the following review before scaling paid advertising budgets:

- COD Refusal Rate Impact: Model unit profitability across differing return benchmarks to calculate the upward pressure returns exert on the required break-even CPA.

- Courier Remittance & Base Fee Discrepancies: Validate courier pricing structures, including weight surcharges, municipal vs. non-municipal zone tariffs, and return-leg billing rules.

- Delivery Confirmation Rate: Track the percentage of incoming orders that pass pre-dispatch verification, as unconfirmed dispatches directly degrade margin through lost shipping fees.

- Ad Scale Elasticity: Verify actual CPA against break-even thresholds at low daily spends prior to budget increases, ensuring margin is not erased by acquisition costs at higher volume tiers.
