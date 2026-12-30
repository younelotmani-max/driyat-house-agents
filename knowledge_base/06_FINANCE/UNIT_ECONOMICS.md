# DRIYAT HOUSE — Unit Economics & Margin Guardrails

> **CRITICAL:** Paid Meta Ads spending is **BLOCKED by code guardrail** until all `à vérifier` cost & delivery rate inputs are confirmed by the owner and net contribution margin per delivered order is strictly **positive (> 0 DH)**.

## Known Inputs (Verified)
- **Selling Price (TTC):** `189.00 DH` *(Source: Owner brief, 2026-12-30)*
- **Shipping Charged to Customer:** `0.00 DH` *(Livraison gratuite — cost absorbed by DRIYAT HOUSE)*
- **Known Sample Unit Cost (incl. box):** `50.00 DH` *(Source: PART 1–4 `.docx` — confirm if bulk supplier price differs!)*
- **Starting Capital:** `1,500.00 DH`
- **Spent on 2 Inspection Samples:** `100.00 DH`
- **Arithmetic Remaining Capital:** `1,400.00 DH`

## Missing Mandatory Inputs (`à vérifier` — DO NOT ESTIMATE)
- `shipping_fee_mad`: Courier delivery fee per delivered order — **`à vérifier`**
- `return_fee_mad`: Courier fee for refused / returned (RTO) parcels — **`à vérifier`**
- `cod_fee_mad`: Cash-on-Delivery collection fee (fixed or %) — **`à vérifier`**
- `packaging_extra_mad`: Outer mailer / flyer / thank-you card (if not in 50 DH box) — **`à vérifier`**
- `youcan_platform_fees_mad`: Subscription / transaction fee allocation — **`à vérifier`**
- `confirmation_rate`: % of YouCan orders confirmed by phone/WhatsApp — **`à vérifier`**
- `delivery_rate`: % of confirmed parcels successfully delivered — **`à vérifier`**
- `meta_ads_cpa_mad`: Actual cost per **delivered** order (never divide full-period spend by partial-period deliveries!) — **`à vérifier`**

## Exact Formula (Used by `finance_margin_guard`)
```
gross_margin_before_ops = 189.00 - 50.00 = 139.00 DH  (NOT net profit!)

effective_shipping_and_rto = shipping_fee_mad + ((1 - delivery_rate) / delivery_rate) * return_fee_mad
net_margin_before_ads = 189.00 - unit_cost_mad - packaging_extra_mad - cod_fee_mad - youcan_platform_fees_mad - effective_shipping_and_rto
net_margin_after_ads = net_margin_before_ads - cost_per_delivered_order
```

## Current Guardrail Verdict
- **Status:** `SPEND_BLOCKED_MISSING_DATA`
- **Reason:** Selling price (`189 DH`) and sample product cost (`50 DH`) leave `139 DH` gross spread before ALL shipping, RTO, COD, packaging, platform, and ad costs. Because courier, COD, return rate, and packaging costs are `à vérifier`, recommending paid Meta Ads budget would risk wiping out the `1,400 DH` remaining capital.
- **Unlock Condition:** Owner fills verified values in `config/unit_economics.json` and approves Meta Ads gate.
