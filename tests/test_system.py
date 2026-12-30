#!/usr/bin/env python3
"""Smoke & guardrail verification tests for DRIYAT HOUSE multi-agent system."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.guardrails import evaluate_unit_economics, scan_text_guardrails
from core.gmail_notifier import is_configured as gmail_configured, send_report as gmail_send
from agents.team import AGENTS
from agents.orchestrator import run_debate
from scripts.ingest import run_ingest


class TestDriyatSystem(unittest.TestCase):
    def test_seven_agents_and_skills_exist(self) -> None:
        self.assertEqual(len(AGENTS), 7)
        for aid in AGENTS:
            self.assertTrue((PROJECT_ROOT / "skills" / aid / "SKILL.md").exists(), f"Missing SKILL.md for {aid}")
            self.assertTrue((PROJECT_ROOT / "skills" / aid / "rules.yaml").exists(), f"Missing rules.yaml for {aid}")

    def test_finance_guard_blocks_missing_data(self) -> None:
        verdict = evaluate_unit_economics()
        self.assertTrue(verdict.spend_blocked)
        self.assertEqual(verdict.status, "SPEND_BLOCKED_MISSING_DATA")
        self.assertEqual(verdict.selling_price_mad, 189.0)
        self.assertEqual(verdict.gross_spread_before_ops_mad, 139.0)
        self.assertIsNone(verdict.net_margin_before_ads_mad)

    def test_finance_guard_blocks_negative_margin(self) -> None:
        sample = {
            "confirmed_facts": {
                "selling_price_mad": 189.0,
                "sample_unit_cost_mad_incl_box": 50.0,
            },
            "inputs_to_verify": {
                "bulk_unit_cost_mad": 110.0,
                "packaging_extra_mad": 10.0,
                "shipping_fee_delivered_mad": 40.0,
                "return_fee_rto_mad": 20.0,
                "cod_fee_mad": 10.0,
                "youcan_fee_per_order_mad": 5.0,
                "delivery_rate": 0.5,
                "target_meta_cpa_per_delivered_order_mad": 30.0,
            },
            "guardrails": {
                "min_required_margin_before_ads_mad": 1.0,
                "min_required_margin_after_ads_mad": 1.0,
                "block_if_any_required_input_null": True,
            },
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
            json.dump(sample, tf)
            tmp_path = Path(tf.name)
        try:
            verdict = evaluate_unit_economics(tmp_path)
            self.assertTrue(verdict.spend_blocked)
            self.assertEqual(verdict.status, "SPEND_BLOCKED_NEGATIVE_MARGIN")
            self.assertLess(verdict.net_margin_before_ads_mad or 0, 0)
        finally:
            tmp_path.unlink(missing_ok=True)

    def test_finance_guard_allows_positive_margin(self) -> None:
        sample = {
            "confirmed_facts": {
                "selling_price_mad": 189.0,
                "sample_unit_cost_mad_incl_box": 50.0,
            },
            "inputs_to_verify": {
                "bulk_unit_cost_mad": 50.0,
                "packaging_extra_mad": 5.0,
                "shipping_fee_delivered_mad": 30.0,
                "return_fee_rto_mad": 15.0,
                "cod_fee_mad": 5.0,
                "youcan_fee_per_order_mad": 2.0,
                "delivery_rate": 0.75,
                "target_meta_cpa_per_delivered_order_mad": 40.0,
            },
            "guardrails": {
                "min_required_margin_before_ads_mad": 1.0,
                "min_required_margin_after_ads_mad": 1.0,
                "block_if_any_required_input_null": True,
            },
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
            json.dump(sample, tf)
            tmp_path = Path(tf.name)
        try:
            verdict = evaluate_unit_economics(tmp_path)
            self.assertFalse(verdict.spend_blocked)
            self.assertEqual(verdict.status, "SPEND_ALLOWED")
            self.assertGreater(verdict.net_margin_after_ads_mad or 0, 0)
        finally:
            tmp_path.unlink(missing_ok=True)

    def test_text_guardrails_detect_risks_and_approvals(self) -> None:
        bad = "This belt cures endometriosis! Only 2 left! Rated 4.9/5 stars. Launch Meta Ads and delete file from Drive. DRIYAT SHOP rocks."
        res = scan_text_guardrails(bad)
        self.assertFalse(res["passed"])
        codes = {f["code"] for f in res["flags"]}
        self.assertIn("MEDICAL_CLAIM", codes)
        self.assertIn("FAKE_SCARCITY", codes)
        self.assertIn("FAKE_REVIEW", codes)
        self.assertIn("LEGACY_BRAND_NAME", codes)
        self.assertIn("META_ADS_BUDGET", res["approvals_needed"])
        self.assertIn("DRIVE_SHEETS_MUTATION", res["approvals_needed"])

    def test_ingest_and_registry(self) -> None:
        summary = run_ingest()
        self.assertGreaterEqual(summary["kb_files_indexed"], 15)
        self.assertGreaterEqual(summary["skills_indexed"], 20)  # 7 core + 13 imported ig skills

    def test_dry_run_debate_three_rounds(self) -> None:
        state = run_debate(task_key="daily_report", max_rounds=3, force_dry_run=True, send_tg=False)
        self.assertEqual(state.rounds_executed, 3)
        self.assertEqual(state.finance_verdict["status"], "SPEND_BLOCKED_MISSING_DATA")
        self.assertTrue((PROJECT_ROOT / "knowledge_base" / "07_REPORTS" / "runs" / f"{state.run_id}.md").exists())

    def test_gmail_notifier_graceful_when_unconfigured(self) -> None:
        import os
        saved = {k: os.environ.pop(k, None) for k in ("GMAIL_SENDER", "GMAIL_TO", "GMAIL_APP_PASSWORD")}
        try:
            self.assertFalse(gmail_configured())
            res = gmail_send("Test", "Body")
            self.assertFalse(res["sent"])
            self.assertEqual(res["reason"], "gmail_env_missing")
        finally:
            for k, v in saved.items():
                if v is not None:
                    os.environ[k] = v


if __name__ == "__main__":
    unittest.main(verbosity=2)
