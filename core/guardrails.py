"""
Strict deterministic guardrails for DRIYAT HOUSE.
Enforced in Python code (never relies solely on LLM prompts).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
UNIT_ECON_PATH = PROJECT_ROOT / "config" / "unit_economics.json"


@dataclass
class FinanceVerdict:
    status: str  # SPEND_ALLOWED | SPEND_BLOCKED_MISSING_DATA | SPEND_BLOCKED_NEGATIVE_MARGIN
    spend_blocked: bool
    selling_price_mad: float
    known_unit_cost_mad: float
    gross_spread_before_ops_mad: float
    net_margin_before_ads_mad: float | None
    net_margin_after_ads_mad: float | None
    max_breakeven_cpa_mad: float | None
    missing_fields: list[str]
    reasons: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_markdown(self) -> str:
        lines = [
            f"### Finance Guard Verdict: `{self.status}`",
            f"- **Ad spend blocked:** `{'YES' if self.spend_blocked else 'NO'}`",
            f"- **Selling price (livraison gratuite):** `{self.selling_price_mad:.2f} DH`",
            f"- **Known product cost (incl. box):** `{self.known_unit_cost_mad:.2f} DH`",
            f"- **Gross spread before ALL ops/shipping/RTO/COD/ads:** `{self.gross_spread_before_ops_mad:.2f} DH` *(NOT net profit!)*",
            f"- **Net margin before ads:** `{f'{self.net_margin_before_ads_mad:.2f} DH' if self.net_margin_before_ads_mad is not None else 'à vérifier'}`",
            f"- **Max break-even CPA (per delivered order):** `{f'{self.max_breakeven_cpa_mad:.2f} DH' if self.max_breakeven_cpa_mad is not None else 'à vérifier'}`",
            f"- **Net margin after target CPA:** `{f'{self.net_margin_after_ads_mad:.2f} DH' if self.net_margin_after_ads_mad is not None else 'à vérifier'}`",
        ]
        if self.missing_fields:
            lines.append("- **Missing inputs (`à vérifier`):** " + ", ".join(f"`{m}`" for m in self.missing_fields))
        for r in self.reasons:
            lines.append(f"- **Reason:** {r}")
        return "\n".join(lines)


def evaluate_unit_economics(path: Path | None = None) -> FinanceVerdict:
    cfg_path = path or UNIT_ECON_PATH
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    facts = cfg["confirmed_facts"]
    to_verify = cfg["inputs_to_verify"]
    rules = cfg.get("guardrails", {})

    selling_price = float(facts["selling_price_mad"])
    sample_cost = float(facts["sample_unit_cost_mad_incl_box"])
    unit_cost = float(to_verify["bulk_unit_cost_mad"]) if to_verify.get("bulk_unit_cost_mad") is not None else sample_cost
    gross_spread = round(selling_price - unit_cost, 2)

    required_fields = [
        "packaging_extra_mad",
        "shipping_fee_delivered_mad",
        "return_fee_rto_mad",
        "cod_fee_mad",
        "youcan_fee_per_order_mad",
        "delivery_rate",
    ]
    missing = [f for f in required_fields if to_verify.get(f) is None]

    reasons: list[str] = []
    if missing and rules.get("block_if_any_required_input_null", True):
        reasons.append(
            "Mandatory COD/shipping/RTO/fee inputs are still `à vérifier`. Paid Meta Ads spend is strictly BLOCKED to protect the 1,400 DH remaining capital."
        )
        return FinanceVerdict(
            status="SPEND_BLOCKED_MISSING_DATA",
            spend_blocked=True,
            selling_price_mad=selling_price,
            known_unit_cost_mad=unit_cost,
            gross_spread_before_ops_mad=gross_spread,
            net_margin_before_ads_mad=None,
            net_margin_after_ads_mad=None,
            max_breakeven_cpa_mad=None,
            missing_fields=missing,
            reasons=reasons,
        )

    delivery_rate = float(to_verify["delivery_rate"])
    if delivery_rate <= 0 or delivery_rate > 1:
        return FinanceVerdict(
            status="SPEND_BLOCKED_MISSING_DATA",
            spend_blocked=True,
            selling_price_mad=selling_price,
            known_unit_cost_mad=unit_cost,
            gross_spread_before_ops_mad=gross_spread,
            net_margin_before_ads_mad=None,
            net_margin_after_ads_mad=None,
            max_breakeven_cpa_mad=None,
            missing_fields=["delivery_rate (must be in (0, 1])"],
            reasons=["Invalid delivery_rate value."],
        )

    packaging = float(to_verify["packaging_extra_mad"])
    ship_fee = float(to_verify["shipping_fee_delivered_mad"])
    rto_fee = float(to_verify["return_fee_rto_mad"])
    cod_fee = float(to_verify["cod_fee_mad"])
    youcan_fee = float(to_verify["youcan_fee_per_order_mad"])

    effective_shipping_rto = ship_fee + ((1.0 - delivery_rate) / delivery_rate) * rto_fee
    net_before_ads = round(
        selling_price - unit_cost - packaging - cod_fee - youcan_fee - effective_shipping_rto,
        2,
    )
    target_cpa = to_verify.get("target_meta_cpa_per_delivered_order_mad")
    net_after_ads = round(net_before_ads - float(target_cpa), 2) if target_cpa is not None else None
    min_before = float(rules.get("min_required_margin_before_ads_mad", 1.0))
    min_after = float(rules.get("min_required_margin_after_ads_mad", 1.0))

    if net_before_ads < min_before:
        reasons.append(f"Net margin before ads ({net_before_ads:.2f} DH) is below minimum ({min_before:.2f} DH).")
        return FinanceVerdict(
            status="SPEND_BLOCKED_NEGATIVE_MARGIN",
            spend_blocked=True,
            selling_price_mad=selling_price,
            known_unit_cost_mad=unit_cost,
            gross_spread_before_ops_mad=gross_spread,
            net_margin_before_ads_mad=net_before_ads,
            net_margin_after_ads_mad=net_after_ads,
            max_breakeven_cpa_mad=max(0.0, net_before_ads),
            missing_fields=[],
            reasons=reasons,
        )

    if net_after_ads is not None and net_after_ads < min_after:
        reasons.append(
            f"Net margin after target CPA ({net_after_ads:.2f} DH) is below minimum ({min_after:.2f} DH)."
        )
        return FinanceVerdict(
            status="SPEND_BLOCKED_NEGATIVE_MARGIN",
            spend_blocked=True,
            selling_price_mad=selling_price,
            known_unit_cost_mad=unit_cost,
            gross_spread_before_ops_mad=gross_spread,
            net_margin_before_ads_mad=net_before_ads,
            net_margin_after_ads_mad=net_after_ads,
            max_breakeven_cpa_mad=net_before_ads,
            missing_fields=[],
            reasons=reasons,
        )

    reasons.append("All mandatory inputs verified and unit economics are positive; owner approval still required to launch Meta Ads.")
    return FinanceVerdict(
        status="SPEND_ALLOWED",
        spend_blocked=False,
        selling_price_mad=selling_price,
        known_unit_cost_mad=unit_cost,
        gross_spread_before_ops_mad=gross_spread,
        net_margin_before_ads_mad=net_before_ads,
        net_margin_after_ads_mad=net_after_ads,
        max_breakeven_cpa_mad=net_before_ads,
        missing_fields=[],
        reasons=reasons,
    )


# === Textual / Claim / Approval Guardrails ===
RISK_PATTERNS = [
    ("MEDICAL_CLAIM", re.compile(r"\b(cures?|gu[eé]rit|treats? endometriosis|traitement m[eé]dical|100%\s*soulagement|guaranteed relief|clinically proven)\b", re.I)),
    ("FAKE_SCARCITY", re.compile(r"\b(only \d+ left|ghir \d+ li bqa\w*|derni[eè]res? pi[eè]ces?|countdown ends tonight|promo kat-?sali lyom)\b", re.I)),
    ("FAKE_REVIEW", re.compile(r"\b(4\.\d/5|5/5 stars|\+\d{3,}\s*clientes? satisfaites?|verified testimonial)\b", re.I)),
    ("INVENTED_PROFIT", re.compile(r"\b(139\s*(dh|mad)\s*(net\s*)?profit|b[eé]n[eé]fice net de 139)\b", re.I)),
    ("LEGACY_BRAND_NAME", re.compile(r"\bdriyat\s+shop\b", re.I)),
    ("AI_TELL", re.compile(r"\b(it'?s not .+?, it'?s |no .+?, no .+?, no |mach ghir .+?, walakin )\b", re.I)),
]

APPROVAL_TRIGGERS = {
    "META_ADS_BUDGET": re.compile(r"\b(launch meta ads|increase budget|scale budget|set daily budget|spend \d+\s*(dh|mad)|budget meta)\b", re.I),
    "YOUCAN_PRICE_PROMO": re.compile(r"\b(change price to|new price:|discount \d+%|promo code|bundle price|b-?\s*promotion)\b", re.I),
    "DRIVE_SHEETS_MUTATION": re.compile(r"\b(delete file|delete row|overwrite sheet|wipe sheet|drop sheet|remove from drive)\b", re.I),
}


def scan_text_guardrails(text: str, allow_legacy_mention: bool = True) -> dict[str, Any]:
    flags: list[dict[str, str]] = []
    for code, rx in RISK_PATTERNS:
        if code == "LEGACY_BRAND_NAME" and allow_legacy_mention:
            # Only flag if not referencing rename/legacy
            for m in rx.finditer(text):
                window = text[max(0, m.start() - 40): min(len(text), m.end() + 40)].lower()
                if any(w in window for w in ["legacy", "old", "superseded", "rename", "earlier", "former", "instead of", "->"]):
                    continue
                flags.append({"code": code, "match": m.group(0)})
        else:
            for m in rx.finditer(text):
                flags.append({"code": code, "match": m.group(0)})

    approvals_needed: list[str] = []
    for gate, rx in APPROVAL_TRIGGERS.items():
        if f"[APPROVAL_REQUIRED: {gate}]" in text or rx.search(text):
            if gate not in approvals_needed:
                approvals_needed.append(gate)

    return {
        "flags": flags,
        "approvals_needed": approvals_needed,
        "passed": len(flags) == 0,
    }
