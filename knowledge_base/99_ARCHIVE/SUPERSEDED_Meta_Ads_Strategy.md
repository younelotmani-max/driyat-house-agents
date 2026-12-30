---
source_file: inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Meta Ads Strategy.docx
sha256: c6fea2475e8f2b9caac1ebb42db1956cf7c56572fae1be7120b67af61031cf14
status: superseded_version
superseded_by: inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Meta Ads Strategy(1).docx
extracted_at: 2026-12-30T21:27:40.899884+00:00
---

# Meta Ads Strategy: DRIYAT HOUSE

DRIYAT HOUSE Paid Social Architecture & Testing Framework

# 1. Pre-Launch Readiness Gate [VERIFIED]

The deployment pipeline is governed by a strict operational gate. All paid campaigns must remain inactive until prerequisite cost data and managerial sign-offs are secured.

- Deployment Status: NOT LAUNCHED / DRAFT ONLY [VERIFIED]

- Spend Policy: Strictly zero media spend is permitted prior to meeting unlock conditions [VERIFIED].

- Unlock Conditions:

- Mandatory written owner approval [VERIFIED].

- Verified unit economics and baseline costs populated directly in DRIYAT_HOUSE_OS [VERIFIED].

| Operational Check | Required Status | Current State | Classification |
| --- | --- | --- | --- |
| Campaign Draft Build | Complete in Meta Ads Manager | In Progress | [VERIFIED] |
| Unit Economics Ingestion | Confirmed in DRIYAT_HOUSE_OS | Pending | [VERIFIED] |
| Spend Authorization | Explicit Owner Sign-Off | Not Granted | [VERIFIED] |
| Media Budget Allocation | Total Ad Spend = 0 DH | Enforced | [VERIFIED] |

# 2. Recommended Testing Structure [RECOMMENDATION]

Once the Pre-Launch Readiness Gate is cleared, deployment follows a lean testing framework designed to let creative assets isolate high-intent buyer personas.

## Campaign Setup & Targeting

- Campaign Objectives [RECOMMENDATION]:

- Option A (Immediate): Messages (WhatsApp Business and Instagram Direct) to validate direct engagement, address custom sizing/inquiries, and close orders manually.

- Option B (Post-Verification): Sales (Conversion API / Pixel purchases) to be deployed once the dedicated landing page and checkout funnel are operational and verified.

- Audience Scope [RECOMMENDATION]:

- Geographic Market: Morocco [RECOMMENDATION]

- Demographic Filter: Women [RECOMMENDATION]

- Targeting Methodology: Broad targeting without micro-interest layering, relying on targeted ad creative to self-select qualified prospects [RECOMMENDATION].

## Creative Testing Matrix

Ad sets will isolate three distinct angles to evaluate resonance, retention, and return. Pricing communication must strictly reflect 189 DH with complimentary shipping.

| Angle Identifier | Primary Focus | Messaging & Hook | Offer Presentation | Classification |
| --- | --- | --- | --- | --- |
| Angle 1: Comfort Routine | Sensory & Fabric | Daily luxury, breathable comfort, and home relaxation rituals. | Standard product positioning | [RECOMMENDATION] |
| Angle 2: Direct Value | Transparency & Pricing | Upfront, friction-free value with zero hidden checkout fees. | 189 DH + Free Delivery | [RECOMMENDATION] |
| Angle 3: Calm Lifestyle | Aesthetic Demonstration | Minimalist, unboxing, soft texture showcases, and styling. | Lifestyle-led positioning | [RECOMMENDATION] |

# 3. Financial Guardrails [RECOMMENDATION]

Capital preservation governs testing. No scaling or extended optimization phases may take place without definitive cost variables.

## Break-Even CPA Matrix

Calculations for Break-Even Cost Per Acquisition (CPA) cannot be executed at this stage due to unconfirmed operational metrics.

| Cost Variable | Source Tracking | Status | Classification |
| --- | --- | --- | --- |
| Product Unit Cost (COGS) | DRIYAT_HOUSE_OS | Unconfirmed | [UNKNOWN] |
| Packaging & Fulfillment | DRIYAT_HOUSE_OS | Unconfirmed | [UNKNOWN] |
| Last-Mile Carrier Delivery Fee | Carrier Agreements / DRIYAT_HOUSE_OS | Unconfirmed | [UNKNOWN] |
| Expected Return Rate (%) | Historic Shipping Data / DRIYAT_HOUSE_OS | Unconfirmed | [UNKNOWN] |
| Target Break-Even CPA | Derived Formula | Calculation Blocked | [UNKNOWN] |

## Operational Guardrails & Stop-Loss Policy

- Stop-Loss Enforcement [RECOMMENDATION]: Any active ad set must be paused immediately if the realized 7-day trailing CPA exceeds the verified break-even threshold calculated in DRIYAT_HOUSE_OS.

- Budget Ceilings [RECOMMENDATION]: Daily ad set testing budgets must remain capped until positive unit margins are proven over a minimum sample size of verified deliveries.

- Price Uniformity [VERIFIED]: Any external or ad-facing offer referencing promotional pricing must strictly utilize the 189 DH structure. Under no circumstances should 199 DH be referenced.
