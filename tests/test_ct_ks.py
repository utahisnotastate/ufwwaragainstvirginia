"""Tests for scripts/verify_ct_ks.py. Run from the repository root: pytest -v"""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import verify_ct_ks as ck  # noqa: E402


@pytest.mark.parametrize("result", ck.run_all(), ids=lambda r: r.name)
def test_check_passes(result):
    assert result.passed, result.detail


def test_brf_fills_before_any_dividend():
    # BRF $1,000M short of its cap; $600M of excess must all go to the BRF.
    f = ck.ct_waterfall_year(volatile=5600, threshold=5000, brf=3140, net_gf=23000, cap_pct=0.18, div_share=0.4)
    assert (f.to_brf, f.to_pension, f.to_dividend) == (600, 0, 0)


def test_spillover_split_after_brf_full():
    f = ck.ct_waterfall_year(volatile=6000, threshold=5000, brf=4140, net_gf=23000, cap_pct=0.18, div_share=0.4)
    assert f.to_brf == pytest.approx(0)
    assert f.to_dividend == pytest.approx(400)
    assert f.to_pension == pytest.approx(600)


def test_bad_share_rejected():
    with pytest.raises(ck.SpecError):
        ck.ct_waterfall_year(6000, 5000, 4140, 23000, 0.18, 1.5)


def test_ks_gate_fails_when_business_costs_too_high(tmp_path, monkeypatch):
    params = json.loads((ROOT / "specs/ct_ks_fiscal.params.json").read_text())
    params["kansas"]["external_cost_table_usd"]["businesses"] = [400000] * 5
    (tmp_path / "specs").mkdir()
    (tmp_path / "specs/ct_ks_fiscal.params.json").write_text(json.dumps(params))
    monkeypatch.setattr(ck, "ROOT", tmp_path)
    assert not ck.check_kansas()[0].passed


def test_va_clock_chains_from_register_date():
    filing = json.loads((ROOT / "specs/filing_clocks.json").read_text())["filings"][0]
    from datetime import date
    m = ck.milestone_dates(filing, register_pub=date(2027, 1, 18))
    assert m[0]["due"] == "2026-12-30"
    assert m[1]["due"] == "2027-02-08"
    assert m[2]["due"] == "2027-05-09"
