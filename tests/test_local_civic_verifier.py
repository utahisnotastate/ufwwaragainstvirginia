"""End-to-end tests for app/local_civic_verifier.py. Isolated temp database; no network."""

import json
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

lcv = pytest.importorskip("app.local_civic_verifier")
pytest.importorskip("fastapi")
pytest.importorskip("cryptography")


@pytest.fixture()
def env(tmp_path, monkeypatch):
    monkeypatch.setenv("CIVIC_VERIFIER_DB", str(tmp_path / "t.sqlite3"))
    monkeypatch.setenv("CIVIC_ALLOWED_HOSTS", "testserver,127.0.0.1,localhost")
    priv, pub = tmp_path / "k.pem", tmp_path / "k.pub.pem"
    lcv.generate_keypair(priv, pub)
    monkeypatch.setenv("ODC_SIGNING_KEY_PATH", str(priv))
    monkeypatch.setenv("ODC_PUBLIC_KEY_PATH", str(pub))
    lcv.init_db()
    return tmp_path


@pytest.fixture()
def client(env):
    from fastapi.testclient import TestClient
    with TestClient(lcv.build_app()) as c:
        yield c


# ---- dividend

def test_dividend_matches_spec_vectors():
    cfg, _ = lcv.load_bill_spec()
    spec = json.loads((ROOT / "proposals/income-tapered-dividend/bill.spec.json").read_text())
    for v in spec["benefit_test_vectors"]:
        assert lcv.evaluate_dividend(v["agi_usd"], cfg)["dividend_usd"] == pytest.approx(v["expected_dividend_usd"], abs=0.005)
    mid = lcv.evaluate_dividend(170_000, cfg)
    assert mid["marginal_phaseout_per_dollar"] == pytest.approx(0.015708, abs=1e-6) and mid["within_cap"]


def test_dividend_rejects_bad_input():
    cfg, _ = lcv.load_bill_spec()
    for bad in (-1, float("nan"), float("inf")):
        with pytest.raises(ValueError):
            lcv.evaluate_dividend(bad, cfg)


def test_missing_spec_is_an_error_not_a_fallback(tmp_path):
    with pytest.raises(RuntimeError):
        lcv.load_bill_spec(tmp_path / "missing.json")


# ---- pricing scan

def test_linear_price_is_not_a_cliff():
    res = lcv.scan_pricing_tiers("Linear", [{"usage_units": 100, "total_cost_usd": 100}, {"usage_units": 200, "total_cost_usd": 200}])
    assert res["cliff_free_under_proposed_standard"] and res["cliff_count"] == 0


def test_step_jump_is_a_cliff():
    res = lcv.scan_pricing_tiers("Step", [{"usage_units": 100, "total_cost_usd": 50}, {"usage_units": 101, "total_cost_usd": 75}])
    assert res["cliff_count"] == 1 and res["cliffs"][0]["excess_usd"] == 24.5 and res["cliffs"][0]["excess_pct"] == 49.0


def test_small_increase_within_threshold():
    res = lcv.scan_pricing_tiers("Smooth", [{"usage_units": 100, "total_cost_usd": 100}, {"usage_units": 110, "total_cost_usd": 108}])
    assert res["cliff_count"] == 0


def test_scan_rejects_duplicates_and_short_tables():
    with pytest.raises(ValueError):
        lcv.scan_pricing_tiers("X", [{"usage_units": 1, "total_cost_usd": 1}])
    with pytest.raises(ValueError):
        lcv.scan_pricing_tiers("X", [{"usage_units": 1, "total_cost_usd": 1}, {"usage_units": 1, "total_cost_usd": 2}])


def test_scan_hash_ignores_input_order():
    a = [{"usage_units": 1, "total_cost_usd": 1}, {"usage_units": 2, "total_cost_usd": 2}]
    assert lcv.scan_pricing_tiers("X", a)["input_sha256"] == lcv.scan_pricing_tiers("X", a[::-1])["input_sha256"]


# ---- badges

def test_badge_roundtrip_and_tamper_rejection(env):
    badge = lcv.issue_badge("Example Co-op", "US-VA", 1.25, "0" * 64)
    assert badge["payload"]["covenant_status"].startswith("draft")
    assert lcv.verify_badge(badge["payload"], badge["signature_hex"])["signature_valid"]
    tampered = {**badge["payload"], "contribution_rate_pct": 0.25}
    assert not lcv.verify_badge(tampered, badge["signature_hex"])["signature_valid"]


def test_badge_from_other_key_rejected(env, tmp_path):
    badge = lcv.issue_badge("Example", "US-VA", 1.0, "0" * 64)
    lcv.generate_keypair(tmp_path / "other.pem", tmp_path / "other.pub.pem")
    res = lcv.verify_badge(badge["payload"], badge["signature_hex"], (tmp_path / "other.pub.pem").read_text())
    assert not res["signature_valid"]


def test_no_signing_without_a_key(monkeypatch):
    monkeypatch.delenv("ODC_SIGNING_KEY_PATH", raising=False)
    with pytest.raises(RuntimeError):
        lcv.issue_badge("X Co", "US-VA", 1.0, "0" * 64)


def test_rate_bounds_enforced(env):
    for bad in (0.1, 5.1):
        with pytest.raises(ValueError):
            lcv.issue_badge("X Co", "US-VA", bad, "0" * 64)


def test_keygen_refuses_overwrite(env):
    with pytest.raises(FileExistsError):
        lcv.generate_keypair(env / "k.pem", env / "k2.pub.pem")


# ---- dockets

def test_va_deadline_chains_from_comment_close(env):
    lcv.record_anchor("va_tax_2_2_4007", "register_publication", date(2027, 1, 18))
    va = next(d for d in lcv.docket_view(today=date(2026, 12, 20)) if d["id"] == "va_tax_2_2_4007")
    due = [m["due"] for m in va["milestones"]]
    assert due == ["2026-12-30", "2027-02-08", "2027-05-09"]
    assert va["milestones"][0]["days_remaining"] == 10


def test_va_decision_waits_until_register_date_known(env):
    va = next(d for d in lcv.docket_view(today=date(2026, 12, 20)) if d["id"] == "va_tax_2_2_4007")
    assert va["milestones"][1]["due"] is None and va["milestones"][1]["waiting_on"] == "register_publication"


def test_bad_anchor_rejected(env):
    with pytest.raises(ValueError):
        lcv.record_anchor("va_tax_2_2_4007", "filed", date(2027, 1, 1))
    with pytest.raises(KeyError):
        lcv.record_anchor("nope", "register_publication", date(2027, 1, 1))


# ---- HTTP

def test_http_end_to_end(client):
    assert client.get("/health").json()["network_calls"] is False
    assert client.post("/api/v1/dividend/quote", json={"agi_usd": 170000}).json()["dividend_usd"] == 700.0
    r = client.post("/api/v1/pricing/scan", json={"seller_name": "Step Co", "tiers": [
        {"usage_units": 100, "total_cost_usd": 50}, {"usage_units": 101, "total_cost_usd": 75}]})
    assert r.status_code == 200 and r.json()["audit_id"] == 1 and r.json()["cliff_count"] == 1
    b = client.post("/api/v1/badges/issue", json={"signatory_name": "Example Co", "contribution_rate_pct": 2.0}).json()
    v = client.post("/api/v1/badges/verify", json={"payload": b["payload"], "signature_hex": b["signature_hex"]}).json()
    assert v["signature_valid"] and v["covenant_operational"] is False
    assert client.post("/api/v1/dockets/va_tax_2_2_4007/anchors", json={"anchor": "register_publication", "anchor_date": "2027-01-18"}).status_code == 200
    assert client.get("/api/v1/dockets").json()["count"] == 3
    assert "Local Civic Verifier" in client.get("/").text


def test_http_validation(client):
    assert client.post("/api/v1/dividend/quote", json={"agi_usd": -5}).status_code == 422
    assert client.post("/api/v1/pricing/scan", json={"seller_name": "X Co", "tiers": [{"usage_units": 1, "total_cost_usd": 1}]}).status_code == 422
    assert client.post("/api/v1/badges/issue", json={"signatory_name": "X Co", "contribution_rate_pct": 9}).status_code == 422
    assert client.post("/api/v1/dockets/nope/anchors", json={"anchor": "x", "anchor_date": "2027-01-01"}).status_code == 404


def test_foreign_host_header_rejected(env, monkeypatch):
    from fastapi.testclient import TestClient
    monkeypatch.delenv("CIVIC_ALLOWED_HOSTS")
    with TestClient(lcv.build_app(), base_url="http://evil.example") as c:
        assert c.get("/health").status_code == 400
