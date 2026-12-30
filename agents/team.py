"""Registry of the 7 DRIYAT HOUSE AI Agents and built-in workflow task presets."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AgentSpec:
    id: str
    display_name: str
    role: str
    kb_folders: tuple[str, ...]
    approval_gates: tuple[str, ...] = ()
    veto_power: bool = False


AGENTS: dict[str, AgentSpec] = {
    "marketing_growth": AgentSpec(
        id="marketing_growth",
        display_name="Marketing & Growth Agent",
        role="Meta Ads, COD funnel architecture, and Morocco acquisition angles",
        kb_folders=("01_BRAND", "02_PRODUCT", "03_MARKETING", "06_FINANCE"),
        approval_gates=("META_ADS_BUDGET",),
    ),
    "instagram_social": AgentSpec(
        id="instagram_social",
        display_name="Instagram & Social Agent",
        role="30-day Instagram plan, scroll-stopping hooks, Darija/FR captions, DMs/Stories",
        kb_folders=("01_BRAND", "02_PRODUCT", "04_CONTENT"),
    ),
    "design_reels_creative": AgentSpec(
        id="design_reels_creative",
        display_name="Design, Reels & Creative Agent",
        role="Canva briefs, smartphone Reel storyboards, strict palette (#F5EDE4 / #754C50 / #D9A9A9)",
        kb_folders=("01_BRAND", "02_PRODUCT", "04_CONTENT"),
    ),
    "sheets_drive_ops": AgentSpec(
        id="sheets_drive_ops",
        display_name="Sheets & Drive Ops Agent",
        role="Audit log, deduplication, file taxonomy, safe Drive/Sheets sync planning",
        kb_folders=("07_REPORTS", "99_ARCHIVE"),
        approval_gates=("DRIVE_SHEETS_MUTATION",),
    ),
    "youcan_cro": AgentSpec(
        id="youcan_cro",
        display_name="YouCan & CRO Agent",
        role="Mobile-first YouCan product page, FAQ placeholders, COD objections, draft bundles",
        kb_folders=("01_BRAND", "02_PRODUCT", "05_OPERATIONS", "06_FINANCE"),
        approval_gates=("YOUCAN_PRICE_PROMO",),
    ),
    "finance_margin_guard": AgentSpec(
        id="finance_margin_guard",
        display_name="Finance & Margin Guard Agent",
        role="Strict unit economics (189 DH, free shipping), RTO scaling, hard ad-spend blocker",
        kb_folders=("02_PRODUCT", "06_FINANCE", "07_REPORTS"),
        approval_gates=("META_ADS_BUDGET", "YOUCAN_PRICE_PROMO"),
        veto_power=True,
    ),
    "customer_care_qa": AgentSpec(
        id="customer_care_qa",
        display_name="Customer Care & QA Agent",
        role="Darija/FR customer replies, return/defect scripts, daily/weekly report, claim QA",
        kb_folders=("01_BRAND", "02_PRODUCT", "05_OPERATIONS", "07_REPORTS"),
        veto_power=True,
    ),
}

TASK_PRESETS: dict[str, dict] = {
    "daily_report": {
        "title": "Daily Status, Finance Guard & QA Report",
        "lead_agent": "customer_care_qa",
        "critics": ["finance_margin_guard", "sheets_drive_ops"],
        "prompt": (
            "Produce today's concise DRIYAT HOUSE daily executive report: "
            "(1) Confirmed facts vs `à vérifier` blockers, "
            "(2) Finance & Margin Guard status on Ceinture chauffante (189 DH, livraison gratuite), "
            "(3) Pending human approvals & open brand QA flags (Carousel Slide 1/4), "
            "(4) Top 3 concrete next actions for Younes today."
        ),
    },
    "weekly_plan": {
        "title": "Weekly 7-Agent Growth, Content & Ops Plan",
        "lead_agent": "marketing_growth",
        "critics": ["finance_margin_guard", "customer_care_qa", "youcan_cro"],
        "prompt": (
            "Create a practical 7-day organic-first execution plan for DRIYAT HOUSE "
            "(Ceinture chauffante, 189 DH, livraison gratuite, YouCan COD). "
            "Include Instagram content priorities, Canva/Reel smartphone tasks, YouCan prelaunch checklist, "
            "Sheets tracker updates, and paid-ad readiness gate conditions."
        ),
    },
    "instagram_30day": {
        "title": "30-Day Instagram Content Plan (Darija / FR)",
        "lead_agent": "instagram_social",
        "critics": ["design_reels_creative", "customer_care_qa"],
        "prompt": (
            "Build a 30-day organic Instagram plan for DRIYAT HOUSE using warm, authentic Moroccan Darija & French. "
            "Include pillars, hooks, post formats (Reels/Carousels/Stories), caption outlines, and soft CTAs. "
            "Never invent product specs, medical claims, reviews, or urgency; mark unknown details `à vérifier`."
        ),
    },
    "design_briefs": {
        "title": "Canva Briefs & Reel Concepts (#F5EDE4 / #754C50 / #D9A9A9)",
        "lead_agent": "design_reels_creative",
        "critics": ["instagram_social", "customer_care_qa"],
        "prompt": (
            "Create 3 reusable Canva design briefs and 3 smartphone-shot Reel storyboards for DRIYAT HOUSE "
            "using the locked palette: Warm Ivory #F5EDE4 (80%), Dusty Burgundy #754C50 (15%), Soft Rose #D9A9A9 (5%). "
            "Also include the fix brief for Carousel Slide 1 ('DRIYAT shop' -> 'DRIYAT HOUSE') and Slide 4 blank handle."
        ),
    },
    "product_page": {
        "title": "YouCan Product Page, FAQ & COD Objections",
        "lead_agent": "youcan_cro",
        "critics": ["finance_margin_guard", "customer_care_qa"],
        "prompt": (
            "Draft the mobile-first YouCan product page blueprint for Ceinture chauffante (189 DH, livraison gratuite, COD Morocco): "
            "hero copy, trust row, benefits using ONLY safe non-medical framing, `à vérifier` specs table, "
            "FAQ placeholders, objection handling, and draft 2-pack idea flagged for Finance & owner approval."
        ),
    },
    "finance_audit": {
        "title": "Finance & Margin Guard Audit (189 DH + Free Shipping)",
        "lead_agent": "finance_margin_guard",
        "critics": ["marketing_growth", "youcan_cro"],
        "prompt": (
            "Audit DRIYAT HOUSE's unit economics for Ceinture chauffante (189 DH, livraison gratuite, 50 DH sample cost incl. box). "
            "List every missing `à vérifier` cost, show exact break-even formula including Moroccan COD RTO scaling, "
            "and clearly state whether paid Meta Ads spend is ALLOWED or BLOCKED."
        ),
    },
}
