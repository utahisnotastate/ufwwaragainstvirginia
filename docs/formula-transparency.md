# Formula-Transparency Track

This track runs alongside the dividend plan in [ROADMAP.md](../ROADMAP.md). All paths below are relative to the repository root. Contact details in the filed petitions are redacted here; the agencies received the full versions.

Model petitions and bills asking government agencies (and, through the FTC, businesses) to publish the numeric formulas they already use to compute taxes, credits and fees, in a format software can check, plus an annual list of "benefit cliffs" where earning one more dollar costs more than 10 cents in lost benefits.

Everything here is public domain (CC0). Anyone may copy, rename, sponsor or file it without credit.

## What's here

| Path | What it is | Status |
| --- | --- | --- |
| `petitions/virginia/va_tax_petition.md` | Petition to the Virginia Department of Taxation under Va. Code § 2.2-4007 | Filed Dec 16, 2026 |
| `petitions/federal/ftc_petition.md` | Petition to the FTC under 16 C.F.R. § 1.31 on disclosure of tiered-pricing formulas | Filed Dec 16, 2026 |
| `petitions/federal/ftc_supplement.md` | Supplement to the FTC petition: specific rule text, plus a request for timely action and a statement of reasons | Filed Dec 16, 2026 |
| `issues/connecticut.md`, `legislation/connecticut.md` | Guardrail analysis, a § 4-174 petition template, and a model dividend and transparency bill | For a Connecticut resident or legislator |
| `issues/kansas.md`, `legislation/kansas.md` | Appropriation and rule-cost analysis, an agency submission, and a model rebate and transparency bill | For a Kansas legislator or JCARR |
| `specs/ct_ks_fiscal.params.json` | Connecticut and Kansas parameters, each with its source | Re-check before use |
| `specs/filing_clocks.json` | Statutory deadlines for each filing | — |
| `scripts/verify_ct_ks.py` | Checks the CT waterfall, KS cost gate and appropriation cap; prints filing milestone dates | — |
| `covenant/open_dividend_covenant.md` | Voluntary contract template for a no-borrowing, cliff-free dividend trust | Draft only; needs counsel before any real money moves |
| `specs/formula.spec.json` | Sample machine-readable formula format with test cases | Illustrative |
| `specs/bill.spec.json` | Dividend taper and payout parameters | Illustrative |
| `scripts/verify_pack.py` | Checks the specs (see below) | — |
| `proposals/income-tapered-dividend/` | Alternative dividend design (income-tapered; not the Commonwealth Dividend Act), with a JSON Schema that locks its key policies and conformance tests | Model; see its README for the reserve issue |
| `directory/` | 56 jurisdictions plus the FTC: verified petition routes (7 so far) and ballot-initiative availability | Others marked to verify |
| `scripts/generate_petition_scaffold.py` | Drafts a petition for a verified jurisdiction; refuses unverified statutes or a missing statement of interest | — |
| `docs/docket_timeline.md` | Live deadlines and how to add states | — |
| `app/local_civic_verifier.py` | Local-only web app: dividend quotes, pricing-cliff scan, badge signing, deadline tracker | Run `python3 -m app.local_civic_verifier` |
| `STEAL_THIS_BILL.md` | One-page kit for legislators, staff and reporters | — |
| `petitions/FILING_CHECKLIST.md` | What's been filed, and what's left | — |

## Checking the math

```bash
python3 scripts/verify_pack.py   # standard library only
python3 scripts/verify_ct_ks.py
python3 scripts/generate_petition_scaffold.py --self-test
pip install pytest jsonschema -r app/requirements.txt && pytest -q tests proposals/income-tapered-dividend
```

The script checks that:

- each sample formula reproduces its own test cases;
- a $1-step scan finds a cliff exactly where the spec says one exists;
- the dividend taper never rises with income, has no jumps, and never removes more than 5 cents per extra dollar;
- in 2,000 random 10-year scenarios, including a severe downturn, the trust's payout rule never pays money it doesn't have and never needs to borrow.

The trust scenarios are a sanity check on the payout rule. They do not forecast how much money a real trust would raise.

## Local verifier app

```bash
pip install -r app/requirements.txt
python3 -m app.local_civic_verifier          # open http://127.0.0.1:8742
```

It binds only to 127.0.0.1, makes no network calls, and stores everything in `data/` (git-ignored). Badge signing needs a key: run `python3 -m app.local_civic_verifier keygen`, then set `ODC_SIGNING_KEY_PATH` and `ODC_PUBLIC_KEY_PATH`. Never commit the private key; CI fails if a private key file is tracked.

## License scope

The CC0 dedication in `LICENSE-CC0-WAIVER.md` covers the contents of this repository only. It doesn't affect any of the author's other projects.
