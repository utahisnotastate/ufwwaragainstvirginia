"""Executable checks for the Commonwealth Dividend Act working draft.

Run with:  python -m unittest test_fiscal_model -v

Each test states a rule from the bill (bill.md) or from rule-check.md and fails if the model
breaks it. The accounting checks recompute totals independently of the model's own bookkeeping,
so they are not true by construction.
"""

from __future__ import annotations

import math
import unittest

import fiscal_model as fm

RETURNS = (-0.20, 0.0, 0.03, 0.05, 0.07, 0.15)
REVENUE_PATHS = {
    "flat": [600e6] * 20,
    "zero": [0.0] * 20,
    "growing": [600e6 * 1.05 ** n for n in range(20)],
    "falls_30pct": [600e6 if n < 6 else 420e6 for n in range(20)],
    "expires": [600e6 if n < 2 else 0.0 for n in range(20)],
    "lumpy": [0.0, 1.5e9, 0.0, 0.0, 2.0e9, 1e8] + [600e6] * 14,
}


class Accounting(unittest.TestCase):
    """Sections 2.2-2383 and 2.2-2382(B): money in equals money out plus what is left; no borrowing."""

    def test_fund_balance_reconciles_from_first_principles(self) -> None:
        for name, path in REVENUE_PATHS.items():
            for r in RETURNS:
                with self.subTest(path=name, rate=r):
                    run = fm.project(path, r)
                    deposits = math.fsum(path)
                    earnings = math.fsum(y.earnings for y in run)
                    paid_out = math.fsum(y.distributable for y in run)
                    expected = deposits + earnings - paid_out
                    self.assertTrue(math.isclose(run[-1].closing_value, expected, rel_tol=1e-9, abs_tol=1e-3))

    def test_each_year_closes_on_the_next_years_opening(self) -> None:
        run = fm.project(REVENUE_PATHS["lumpy"], 0.05)
        for prev, cur in zip(run, run[1:]):
            self.assertEqual(prev.closing_value, cur.opening_value)

    def test_fund_never_goes_negative_and_payout_never_exceeds_fund(self) -> None:
        for name, path in REVENUE_PATHS.items():
            for r in RETURNS:
                with self.subTest(path=name, rate=r):
                    for y in fm.project(path, r):
                        self.assertGreaterEqual(y.closing_value, -1e-6)
                        self.assertLessEqual(y.distributable, y.opening_value + 1e-6)
                        self.assertGreaterEqual(y.distributable, 0.0)


class DistributableAmount(unittest.TestCase):
    """Section 2.2-2384."""

    def test_nothing_is_paid_before_the_fund_has_a_completed_year(self) -> None:
        self.assertEqual(fm.distributable_amount([], 600e6), 0.0)
        self.assertEqual(fm.project(600e6, 0.05)[0].distributable, 0.0)

    def test_formula_matches_the_statute_by_hand(self) -> None:
        # One completed year closing at $1,000 and $400 of revenue: 5% of 1,000 plus 50% of 400.
        self.assertAlmostEqual(fm.distributable_amount([1000.0], 400.0), 50.0 + 200.0)

    def test_young_fund_averages_every_completed_year(self) -> None:
        self.assertAlmostEqual(fm.distributable_amount([100.0, 200.0, 300.0], 0.0), 0.05 * 200.0)

    def test_mature_fund_uses_first_five_of_last_six_years(self) -> None:
        values = [10.0, 100.0, 200.0, 300.0, 400.0, 500.0, 9_999.0]  # oldest and newest must be ignored
        self.assertAlmostEqual(fm.distributable_amount(values, 0.0), 0.05 * (100 + 200 + 300 + 400 + 500) / 5)

    def test_more_revenue_never_means_a_smaller_dividend(self) -> None:
        low, high = fm.project(600e6, 0.05), fm.project(900e6, 0.05)
        for a, b in zip(low, high):
            self.assertLessEqual(a.per_recipient, b.per_recipient + 1e-9)

    def test_no_revenue_means_no_dividend_ever(self) -> None:
        self.assertTrue(all(y.distributable == 0.0 for y in fm.project(0.0, 0.05)))


class EqualDividends(unittest.TestCase):
    """Sections 2.2-2385(C), 2.2-2386(B) and 2.2-2387(C)."""

    def test_dividends_plus_reserve_equal_the_payout(self) -> None:
        for y in fm.project(REVENUE_PATHS["lumpy"], 0.05):
            self.assertAlmostEqual(y.dividends_total + y.reserve, y.distributable, places=4)

    def test_reserve_never_exceeds_three_percent(self) -> None:
        for y in fm.project(600e6, 0.05):
            self.assertLessEqual(y.reserve, 0.03 * y.distributable + 1e-6)

    def test_every_recipient_gets_the_same_amount(self) -> None:
        recipients = fm.POPULATION * fm.TAKE_UP
        for y in fm.project(600e6, 0.05):
            self.assertAlmostEqual(y.per_recipient * recipients, y.dividends_total, places=2)

    def test_per_person_amount_does_not_depend_on_anything_but_the_total_and_the_count(self) -> None:
        a = fm.project(600e6, 0.05, take_up=0.5)[5]
        b = fm.project(600e6, 0.05, take_up=1.0)[5]
        self.assertAlmostEqual(a.per_recipient, 2 * b.per_recipient, places=6)


class Stability(unittest.TestCase):
    """What rule-check.md says about shocks. These document behaviour; they are not legal rules."""

    def test_dividend_survives_the_tax_expiring_but_falls_sharply(self) -> None:
        path = [600e6] * 6 + [0.0] * 14
        run = fm.project(path, 0.05)
        before, after = run[6].per_recipient, run[7].per_recipient
        self.assertGreater(after, 0.0)
        self.assertLess(after, 0.5 * before)   # the pass-through half disappears

    def test_five_year_averaging_damps_a_market_fall(self) -> None:
        # A 30% fall in fund value in one year moves the percent-of-market-value draw by far less than 30%.
        steady = [1_000.0] * 6
        shocked = [1_000.0] * 5 + [700.0]
        base = fm.distributable_amount(steady, 0.0)
        next_year = fm.distributable_amount(shocked + [700.0], 0.0)
        self.assertEqual(fm.distributable_amount(shocked, 0.0), base)          # newest year is not yet counted
        self.assertGreater(next_year, 0.9 * base)                               # one of five years moved


class Inputs(unittest.TestCase):
    def test_bad_inputs_are_rejected(self) -> None:
        for kwargs in ({"annual_revenue": -1.0, "rate_of_return": 0.05},
                       {"annual_revenue": 1.0, "rate_of_return": 1.5},
                       {"annual_revenue": [1.0, 2.0], "rate_of_return": 0.05},
                       {"annual_revenue": 1.0, "rate_of_return": 0.05, "take_up": 0.0},
                       {"annual_revenue": 1.0, "rate_of_return": 0.05, "pass_through": 1.2}):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    fm.project(**kwargs)

    def test_published_headline_numbers_still_hold(self) -> None:
        run = fm.project(fm.TAX_CAP, 0.05)
        self.assertEqual(round(run[1].per_recipient), 43)
        self.assertEqual(round(run[19].per_recipient), 75)


if __name__ == "__main__":
    unittest.main()
