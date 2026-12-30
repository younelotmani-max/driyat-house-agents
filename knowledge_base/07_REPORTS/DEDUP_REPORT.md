# DRIYAT HOUSE — Deduplication & Ingestion Report

Generated at: `2026-12-30T21:27:41.349728+00:00`

## Policy
- Original files in `archive_raw/` are **never deleted or modified**.
- Exact SHA-256 duplicates are routed to `archive_raw/duplicates/` and excluded from active indexing.
- Versioned copies (`(1)`, `(2)`, `v2`, `final`) resolve to the highest version; older copies are archived in `knowledge_base/99_ARCHIVE/`.

## Raw Archive Exact Duplicates

- **Duplicate**: `archive_raw/duplicates/instagram-agent__upload2.zip` (SHA-256 `46808b50f76e0fd1`) — identical to `instagram-agent.zip`

## Extracted `.docx` Inventory

| Source | Status | Normalized Stem | KB Target |
| --- | --- | --- | --- |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Advertising Creative Strategy(1).docx` | `exact_duplicate` | `advertising_creative_strategy` | dup of `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/30-Day Content Plan(1).docx` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Hooks & Copywriting Framework(1).docx` | `exact_duplicate` | `hooks_&_copywriting_framework` | dup of `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/30-Day Content Plan(1).docx` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Instagram Content Strategy(1).docx` | `exact_duplicate` | `instagram_content_strategy` | dup of `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/30-Day Content Plan(1).docx` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Reels, Posts and Stories Ideas(1).docx` | `exact_duplicate` | `reels,_posts_and_stories_ideas` | dup of `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/30-Day Content Plan(1).docx` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/30-Day Content Plan(1).docx` | `canonical` | `30_day_content_plan` | `knowledge_base/04_CONTENT/30-Day_Content_Plan_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/30-Day Content Plan.docx` | `superseded_version` | `30_day_content_plan` | `knowledge_base/99_ARCHIVE/SUPERSEDED_30-Day_Content_Plan.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Advertising Creative Strategy.docx` | `canonical` | `advertising_creative_strategy` | `knowledge_base/03_MARKETING/Advertising_Creative_Strategy.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/01_BRAND/Brand Guidelines(1).docx` | `canonical` | `brand_guidelines` | `knowledge_base/01_BRAND/Brand_Guidelines_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/01_BRAND/Brand Guidelines.docx` | `superseded_version` | `brand_guidelines` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Brand_Guidelines.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/01_BRAND/Brand Strategy & Positioning(1).docx` | `canonical` | `brand_strategy_&_positioning` | `knowledge_base/01_BRAND/Brand_Strategy_Positioning_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/01_BRAND/Brand Strategy & Positioning.docx` | `superseded_version` | `brand_strategy_&_positioning` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Brand_Strategy_Positioning.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/01_BRAND/Brand Voice & Tone of Voice(1).docx` | `canonical` | `brand_voice_&_tone_of_voice` | `knowledge_base/01_BRAND/Brand_Voice_Tone_of_Voice_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/01_BRAND/Brand Voice & Tone of Voice.docx` | `superseded_version` | `brand_voice_&_tone_of_voice` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Brand_Voice_Tone_of_Voice.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Budget & Spending Approval Rules(1).docx` | `canonical` | `budget_&_spending_approval_rules` | `knowledge_base/06_FINANCE/Budget_Spending_Approval_Rules_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Budget & Spending Approval Rules.docx` | `superseded_version` | `budget_&_spending_approval_rules` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Budget_Spending_Approval_Rules.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/07_REPORTS/Campaign Results Template.docx` | `canonical` | `campaign_results_template` | `knowledge_base/07_REPORTS/Campaign_Results_Template.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Cash Flow Management(1).docx` | `canonical` | `cash_flow_management` | `knowledge_base/06_FINANCE/Cash_Flow_Management_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Cash Flow Management.docx` | `superseded_version` | `cash_flow_management` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Cash_Flow_Management.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Competitor Analysis(1).docx` | `canonical` | `competitor_analysis` | `knowledge_base/03_MARKETING/Competitor_Analysis_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Competitor Analysis.docx` | `superseded_version` | `competitor_analysis` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Competitor_Analysis.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Complete Marketing Strategy(1).docx` | `canonical` | `complete_marketing_strategy` | `knowledge_base/03_MARKETING/Complete_Marketing_Strategy_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Complete Marketing Strategy.docx` | `superseded_version` | `complete_marketing_strategy` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Complete_Marketing_Strategy.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/06_CUSTOMER_INSIGHTS/Customer Feedback Log Template.docx` | `canonical` | `customer_feedback_log_template` | `knowledge_base/05_OPERATIONS/Customer_Feedback_Log_Template.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/06_CUSTOMER_INSIGHTS/Customer Pain Points & Motivations.docx` | `canonical` | `customer_pain_points_&_motivations` | `knowledge_base/05_OPERATIONS/Customer_Pain_Points_Motivations.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/07_REPORTS/Decisions & Audit Log.docx` | `canonical` | `decisions_&_audit_log` | `knowledge_base/07_REPORTS/Decisions_Audit_Log.md` |
| `archive_raw/uploads/DRIYAT_SHOP_Marketing_Skills_Audit_AI_Allocation.docx` | `canonical` | `driyat_shop_marketing_skills_audit_ai_allocation` | `knowledge_base/03_MARKETING/DRIYAT_SHOP_Marketing_Skills_Audit_AI_Allocation.md` |
| `archive_raw/uploads/DRIYAT_SHOP_PART_1_Market_Strategy_Product_Customer_Research.docx` | `canonical` | `driyat_shop_part_1_market_strategy_product_customer_research` | `knowledge_base/03_MARKETING/DRIYAT_SHOP_PART_1_Market_Strategy_Product_Customer_Research.md` |
| `archive_raw/uploads/DRIYAT_SHOP_PART_2_Brand_Design_Content_Creative_Production.docx` | `canonical` | `driyat_shop_part_2_brand_design_content_creative_production` | `knowledge_base/04_CONTENT/DRIYAT_SHOP_PART_2_Brand_Design_Content_Creative_Production.md` |
| `archive_raw/uploads/DRIYAT_SHOP_PART_3_Acquisition_SEO_Advertising_Measurement.docx` | `canonical` | `driyat_shop_part_3_acquisition_seo_advertising_measurement` | `knowledge_base/03_MARKETING/DRIYAT_SHOP_PART_3_Acquisition_SEO_Advertising_Measurement.md` |
| `archive_raw/uploads/DRIYAT_SHOP_PART_4_Ecommerce_Conversion_Customer_Ops_Retention.docx` | `canonical` | `driyat_shop_part_4_ecommerce_conversion_customer_ops_retention` | `knowledge_base/05_OPERATIONS/DRIYAT_SHOP_PART_4_Ecommerce_Conversion_Customer_Ops_Retention.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Financial Management Procedures(1).docx` | `canonical` | `financial_management_procedures` | `knowledge_base/06_FINANCE/Financial_Management_Procedures_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Financial Management Procedures.docx` | `superseded_version` | `financial_management_procedures` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Financial_Management_Procedures.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/07_REPORTS/Financial Summary Template.docx` | `canonical` | `financial_summary_template` | `knowledge_base/07_REPORTS/Financial_Summary_Template.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Hooks & Copywriting Framework.docx` | `canonical` | `hooks_&_copywriting_framework` | `knowledge_base/03_MARKETING/Hooks_Copywriting_Framework.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Instagram Content Strategy.docx` | `canonical` | `instagram_content_strategy` | `knowledge_base/04_CONTENT/Instagram_Content_Strategy.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/01_BRAND/Logo Brief and Logo Requirements(1).docx` | `canonical` | `logo_brief_and_logo_requirements` | `knowledge_base/01_BRAND/Logo_Brief_and_Logo_Requirements_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/01_BRAND/Logo Brief and Logo Requirements.docx` | `superseded_version` | `logo_brief_and_logo_requirements` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Logo_Brief_and_Logo_Requirements.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Marketing Funnel Strategy(1).docx` | `canonical` | `marketing_funnel_strategy` | `knowledge_base/03_MARKETING/Marketing_Funnel_Strategy_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Marketing Funnel Strategy.docx` | `superseded_version` | `marketing_funnel_strategy` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Marketing_Funnel_Strategy.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Meta Ads Strategy(1).docx` | `canonical` | `meta_ads_strategy` | `knowledge_base/03_MARKETING/Meta_Ads_Strategy_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Meta Ads Strategy.docx` | `superseded_version` | `meta_ads_strategy` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Meta_Ads_Strategy.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Morocco Market Research(1).docx` | `canonical` | `morocco_market_research` | `knowledge_base/03_MARKETING/Morocco_Market_Research_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Morocco Market Research.docx` | `superseded_version` | `morocco_market_research` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Morocco_Market_Research.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/06_CUSTOMER_INSIGHTS/Objections & FAQ Framework.docx` | `canonical` | `objections_&_faq_framework` | `knowledge_base/05_OPERATIONS/Objections_FAQ_Framework.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/02_PRODUCTS_SUPPLIERS/Product Cost & Margin Requirements(1).docx` | `canonical` | `product_cost_&_margin_requirements` | `knowledge_base/02_PRODUCT/Product_Cost_Margin_Requirements_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/02_PRODUCTS_SUPPLIERS/Product Cost & Margin Requirements.docx` | `superseded_version` | `product_cost_&_margin_requirements` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Product_Cost_Margin_Requirements.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/02_PRODUCTS_SUPPLIERS/Product Dossier – Ceinture chauffante(1).docx` | `canonical` | `product_dossier_–_ceinture_chauffante` | `knowledge_base/02_PRODUCT/Product_Dossier_Ceinture_chauffante_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/02_PRODUCTS_SUPPLIERS/Product Dossier – Ceinture chauffante.docx` | `superseded_version` | `product_dossier_–_ceinture_chauffante` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Product_Dossier_Ceinture_chauffante.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Product Profitability Framework(1).docx` | `canonical` | `product_profitability_framework` | `knowledge_base/06_FINANCE/Product_Profitability_Framework_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/03_FINANCE/Product Profitability Framework.docx` | `superseded_version` | `product_profitability_framework` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Product_Profitability_Framework.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/02_PRODUCTS_SUPPLIERS/Product Quality Control Checklist(1).docx` | `canonical` | `product_quality_control_checklist` | `knowledge_base/02_PRODUCT/Product_Quality_Control_Checklist_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/02_PRODUCTS_SUPPLIERS/Product Quality Control Checklist.docx` | `superseded_version` | `product_quality_control_checklist` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Product_Quality_Control_Checklist.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/02_PRODUCTS_SUPPLIERS/Product Research & Validation(1).docx` | `canonical` | `product_research_&_validation` | `knowledge_base/02_PRODUCT/Product_Research_Validation_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/02_PRODUCTS_SUPPLIERS/Product Research & Validation.docx` | `superseded_version` | `product_research_&_validation` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Product_Research_Validation.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/05_MARKETING/Reels, Posts and Stories Ideas.docx` | `canonical` | `reels,_posts_and_stories_ideas` | `knowledge_base/04_CONTENT/Reels_Posts_and_Stories_Ideas.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/02_PRODUCTS_SUPPLIERS/Supplier Research Template(1).docx` | `canonical` | `supplier_research_template` | `knowledge_base/02_PRODUCT/Supplier_Research_Template_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/02_PRODUCTS_SUPPLIERS/Supplier Research Template.docx` | `superseded_version` | `supplier_research_template` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Supplier_Research_Template.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/06_CUSTOMER_INSIGHTS/Target Audience Profiles.docx` | `canonical` | `target_audience_profiles` | `knowledge_base/05_OPERATIONS/Target_Audience_Profiles.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/01_BRAND/Visual Identity Guidelines(1).docx` | `canonical` | `visual_identity_guidelines` | `knowledge_base/01_BRAND/Visual_Identity_Guidelines_1.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/01_BRAND/Visual Identity Guidelines.docx` | `superseded_version` | `visual_identity_guidelines` | `knowledge_base/99_ARCHIVE/SUPERSEDED_Visual_Identity_Guidelines.md` |
| `inbox/_extracted/DRIYAT HOUSE-20261227T233618Z-1-001/DRIYAT HOUSE/07_REPORTS/Weekly Performance Report Template.docx` | `canonical` | `weekly_performance_report_template` | `knowledge_base/07_REPORTS/Weekly_Performance_Report_Template.md` |
