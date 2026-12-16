"""Checks for cliff_check.py. Run with: python -m unittest test_cliff_check -v"""

from __future__ import annotations

import json
import math
import unittest

import cliff_check as cc

SPEC = json.loads((cc.HERE / "formula.spec.json").read_text(encoding="utf-8"))


class BundledSpec(unittest.TestCase):
    def test_every_unit_test_vector_matches_its_formula(self) -> None:
        for f in SPEC["formulas"]:
            with self.subTest(formula=f["formula_id"]):
                self.assertEqual(cc.check_vectors(f), [])

    def test_scan_agrees_with_expected_cliff_flag(self) -> None:
        threshold = SPEC["cliff_disclosure_threshold_per_dollar"]
        for f in SPEC["formulas"]:
            with self.subTest(formula=f["formula_id"]):
                self.assertEqual(bool(cc.find_cliffs(f, threshold)), f["expected_cliff_detected"])

    def test_spec_is_labelled_illustrative(self) -> None:
        self.assertIn("ILLUSTRATIVE", SPEC["status"])


class Scan(unittest.TestCase):
    """The scan checks every dollar, not just the spec's sample points."""

    def test_hard_cutoff_is_found_at_the_right_dollar(self) -> None:
        f = {"type": "piecewise_threshold", "cutoff_income_usd": 30000.0,
             "credit_below_or_equal_usd": 500.0, "credit_above_usd": 0.0}
        cliffs = cc.find_cliffs(f, 0.10)
        self.assertEqual(len(cliffs), 1)
        self.assertEqual((cliffs[0].start, cliffs[0].end), (30000.0, 30001.0))
        self.assertAlmostEqual(cliffs[0].worst_loss_per_dollar, 500.0)

    def test_linear_phaseout_loss_is_the_slope(self) -> None:
        f = {"type": "linear_phaseout", "max_credit_usd": 1200.0,
             "phaseout_start_usd": 20000.0, "phaseout_end_usd": 28000.0}
        cliffs = cc.find_cliffs(f, 0.10)
        self.assertEqual(len(cliffs), 1)
        self.assertEqual((cliffs[0].start, cliffs[0].end), (20000.0, 28000.0))
        self.assertAlmostEqual(cliffs[0].worst_loss_per_dollar, 0.15)

    def test_cosine_peak_slope_matches_the_closed_form(self) -> None:
        f = {"type": "cosine_taper", "max_credit_usd": 1200.0,
             "phaseout_start_usd": 40000.0, "phaseout_end_usd": 80000.0}
        peak = math.pi * 1200.0 / (2 * 40000.0)          # about 0.0471
        self.assertEqual(cc.find_cliffs(f, peak + 1e-4), [])
        self.assertTrue(cc.find_cliffs(f, peak - 1e-4))

    def test_bad_inputs_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            cc.evaluate({"type": "mystery"}, 1.0)
        with self.assertRaises(ValueError):
            cc.find_cliffs(SPEC["formulas"][0], 0.1, step=0)


if __name__ == "__main__":
    unittest.main()
