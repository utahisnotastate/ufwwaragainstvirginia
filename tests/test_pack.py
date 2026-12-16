"""pytest suite. Run from the repository root: pytest -v"""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import verify_pack as vp  # noqa: E402


@pytest.mark.parametrize("result", vp.run_all(), ids=lambda r: r.name)
def test_check_passes(result):
    assert result.passed, result.detail


def test_cliff_scan_catches_a_known_cliff():
    f = vp.build_formula({"formula_id": "t", "type": "piecewise_threshold", "cutoff_income_usd": 100,
                          "credit_below_or_equal_usd": 50, "credit_above_usd": 0})
    hits = vp.scan_cliffs(f, 200, 0.10)
    assert hits == [{"from_usd": 100, "to_usd": 101, "loss_usd": 50.0}]


def test_cliff_scan_ignores_smooth_taper():
    f = vp.cosine_taper(1200, 40_000, 80_000)
    assert vp.scan_cliffs(f, 90_000, 0.10) == []


def test_steep_taper_breaks_slope_cap(tmp_path, monkeypatch):
    spec = json.loads((ROOT / "specs/bill.spec.json").read_text())
    spec["disbursement_formula"]["parameters"]["y_high_usd"] = 41_000  # far too steep
    (tmp_path / "specs").mkdir()
    (tmp_path / "specs/bill.spec.json").write_text(json.dumps(spec))
    monkeypatch.setattr(vp, "ROOT", tmp_path)
    assert not vp.check_dividend_taper()[0].passed


def test_unknown_formula_type_rejected():
    with pytest.raises(vp.SpecError):
        vp.build_formula({"formula_id": "x", "type": "mystery"})
