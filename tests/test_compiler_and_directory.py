"""Tests for the jurisdiction directory and the petition compiler."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import generate_petition_scaffold as gps  # noqa: E402


def test_compiler_self_test():
    gps.self_test()


def test_directory_is_complete_and_consistent():
    doc = json.loads((ROOT / "directory/jurisdictions.json").read_text())
    rows = doc["jurisdictions"]
    assert len(rows) == 57  # federal + 50 states + DC + 5 territories
    initiative = [r for r in rows if r["initiative"] not in ("None", "n/a", "to_verify")]
    assert len(initiative) == 27  # 26 states + DC (Ballotpedia)
    for r in rows:
        p = r["petition"]
        if p["status"] == "verified":
            assert p["statute"] and p["source"] and p["clock"], r["jurisdiction"]
        else:
            assert p["statute"] is None, f"{r['jurisdiction']}: unverified entry carries a citation"


def test_directory_markdown_in_sync():
    md = (ROOT / "directory/README.md").read_text()
    doc = json.loads((ROOT / "directory/jurisdictions.json").read_text())
    for r in doc["jurisdictions"]:
        if r["petition"]["status"] == "verified":
            assert r["petition"]["statute"] in md, r["jurisdiction"]
