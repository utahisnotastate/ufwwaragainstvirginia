#!/usr/bin/env python3
"""
generate_petition_scaffold.py - drafts a formula-transparency rulemaking petition for one jurisdiction.

Gates (each one refuses to produce a petition rather than guessing):
  1. Citation gate: the jurisdiction must be "verified" in directory/jurisdictions.json, or you
     must pass --verified-statute after reading the statute yourself.
  2. Interest gate: you must describe your own, real interest with --interest. Batch 3's draft
     hard-coded "affected taxpayer ... open-source developer" for every state. Several states
     (Connecticut, for one) limit petitions to people with a specific, legally protectable
     interest, and a stock claim filed under your name would be inaccurate.
  3. No-route gate: jurisdictions with no public petition right (Kansas) are refused.

Standard library only. Examples:
  python3 scripts/generate_petition_scaffold.py --self-test
  python3 scripts/generate_petition_scaffold.py --jurisdiction minnesota \
      --petitioner "Jane Doe, 12 Main St, Duluth MN" --interest "I claim the Minnesota Working Family Credit" \
      --agency "Minnesota Department of Revenue" --out mn_petition.md
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "directory" / "jurisdictions.json"


class GateError(ValueError):
    """Raised when a petition can't be generated honestly."""


def slug(name: str) -> str:
    return name.lower().replace("(", "").replace(")", "").replace(".", "").replace(" ", "-")


def load_directory(path: Path = DIRECTORY) -> dict:
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        raise GateError(f"Cannot read {path}: {exc}") from exc
    return {slug(r["jurisdiction"]): r for r in doc["jurisdictions"]}


def render_petition(jurisdiction: str, petitioner: str, interest: str, agency: Optional[str],
                    verified_statute: Optional[str] = None, directory: Optional[dict] = None) -> str:
    entries = directory if directory is not None else load_directory()
    entry = entries.get(slug(jurisdiction))
    if entry is None:
        raise GateError(f"Unknown jurisdiction {jurisdiction!r}. Choose from: {', '.join(sorted(entries))}")
    p = entry["petition"]
    if p["status"] == "verified" and p["statute"] and p["statute"].startswith("None"):
        raise GateError(f"{entry['jurisdiction']} has no general public petition right. {p['clock']}.")
    if p["status"] != "verified" and not verified_statute:
        raise GateError(f"{entry['jurisdiction']}'s petition statute is not verified. Read it, then pass --verified-statute.")
    if not interest or len(interest.strip()) < 15:
        raise GateError("Describe your own interest with --interest (for example, which credit you claim or are phased out of).")
    if not petitioner.strip():
        raise GateError("--petitioner is required (name and address).")

    statute = verified_statute or p["statute"]
    clock = p.get("clock") or "Check the cited statute for the agency's response deadline."
    filing = p.get("filing") or "Check the agency's procedural rules for how to file."
    agency_line = agency or "[Agency name]"

    return f"""# Petition for Rulemaking — {entry['jurisdiction']}

**To:** {agency_line}
**From:** {petitioner}
**Authority:** {statute}
**Response deadline:** {clock}
**Filing method:** {filing}

## 1. Petitioner's interest

{interest.strip()}

## 2. Requested rule

1. Within 180 days, the agency publishes a machine-readable specification (for example, JSON), with sample inputs and outputs, for each numeric credit, deduction and benefit phase-out formula it administers, and updates it whenever a formula changes.
2. Each year, the agency publishes the income ranges where those formulas reduce a benefit by more than $0.10 for each additional dollar earned.
3. Statutes and regulations control in any conflict. A person who relies in good faith on a published specification is not penalized for an error in it.

## 3. Cost and scope

The agency already runs these formulas in its forms and systems. The rule changes no tax rate, benefit amount or eligibility rule, and imposes no duty on anyone outside the agency.

[Signature, date]
"""


def self_test() -> None:
    d = load_directory()
    good = render_petition("virginia", "Test Person, 1 Main St", "I claim the Virginia earned income credit each year.", None, directory=d)
    assert "Va. Code 2.2-4007" in good and "[Agency name]" in good
    mn = render_petition("minnesota", "Test Person", "I am phased out of the Working Family Credit.", "MN Revenue", directory=d)
    assert "U.S. mail" in mn
    for args, why in [(("texas", "X", "I am a Texas taxpayer affected.", None), "unverified"),
                      (("kansas", "X", "I am a Kansas taxpayer affected.", None), "no route"),
                      (("virginia", "X", "", None), "no interest"),
                      (("atlantis", "X", "I live in Atlantis for real.", None), "unknown")]:
        try:
            render_petition(*args, directory=d)
        except GateError:
            continue
        raise AssertionError(f"gate failed to block: {why}")
    assert "2.2-4007" not in render_petition("texas", "X", "I am a Texas taxpayer affected.", None,
                                             verified_statute="Tex. Gov't Code 2001.021", directory=d)
    print("VERIFIED | compiler gates: citation, interest, no-route, unknown-jurisdiction")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--jurisdiction")
    ap.add_argument("--petitioner", default="")
    ap.add_argument("--interest", default="")
    ap.add_argument("--agency")
    ap.add_argument("--verified-statute")
    ap.add_argument("--out")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    try:
        if a.self_test:
            self_test()
            return 0
        if not a.jurisdiction:
            ap.error("--jurisdiction is required")
        text = render_petition(a.jurisdiction, a.petitioner, a.interest, a.agency, a.verified_statute)
    except GateError as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 2
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
        print(f"Wrote {a.out}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
