# Design notes: proposals reviewed, December 2026

A set of proposed upgrades to this folder was reviewed on 2026-12-07. This file records what was adopted,
what was not, and why, so that the same ideas are not re-argued from scratch. The test applied to each was
the project's own: does it make the bill more correct, more honest, or more likely to survive review by a
practising drafter?

## Adopted

| Proposal | What was done |
| --- | --- |
| Every rule in the rule check should be an executable assertion | [`test_fiscal_model.py`](test_fiscal_model.py): 17 tests, each tied to a section of the bill. The accounting tests recompute the fund balance from deposits, earnings and payouts independently, so they can actually fail |
| Check that money in equals money out | Same test file. The model now records every flow so the check is not circular |
| Test how the payout behaves under shocks | A stress test in the model: revenue falls 30%, the tax expires, markets fall 30% |
| Model the tax without its \$600 million cap | A sensitivity table using round hypothetical collections. No estimate of uncapped collections is asserted, because no official one was found |
| Give per-household figures | Added, using the Census household count and average household size |
| Account for the 2027 session proposals on the same revenue | The bill-credit proposal announced December 1, 2026 is compared side by side in [fiscal-model.md](fiscal-model.md) and added to the roadmap |
| Record the state's return on the sales tax exemption | Added to the inputs as a reported figure (22 cents per dollar), pending a reading of the JLARC document |

## Not adopted

| Proposal | Why not |
| --- | --- |
| A statutory "Title II" writing a payout-smoothing formula, a statistical floor, an alarm threshold and an error-correcting ledger into the bill as equations | A statute a court, a treasurer and a legislator cannot read will not be enacted or administered. The bill already smooths its draw by averaging five years of fund value, which is the same idea in plain words and is how Alaska does it. Nothing was lost by leaving the equations out |
| Replace the payout rule with a damped update that converges to paying out all revenue each year | It contradicts the purpose of the bill. With steady revenue that rule distributes everything and accumulates nothing beyond a 10% reserve, so no permanent fund is built |
| A guaranteed payout floor computed from forecast residuals | The guarantee holds only if past and future errors are exchangeable, which revenue series are not, and there is no history to compute it from: the tax was first collected in September 2026. The proposed code demonstrated the method on invented data. A floor that cannot be honoured is worse than none; § 2.2-2384(D) instead says plainly what happens when money is short |
| Robust trend-fitting and a sequential shortfall alarm on quarterly collections | Sound techniques with nothing to run on yet. Worth revisiting once the State Corporation Commission has published two or more years of monthly collections |
| A 22-node public ledger that splits each monthly total into coded shares | Error-correcting codes repair accidental corruption; they do not establish who published a figure or that it is true. One monthly total does not need sharding. The bill already requires machine-readable publication (§ 2.2-2381) and an annual audit by the Auditor of Public Accounts (§ 2.2-2390). If tamper-evidence is wanted later, publishing a signed hash of each report is the standard tool |
| A script appending a standard "verified invariants" block to all 54 legislation files | Those files are the legacy three-bill drafts and contain no dividend, so the block would describe something that is not there, and "verified" would be untrue. It would also undo the first release's removal of invented terminology |
| Auto-generate drafts for Connecticut and Kansas from a template | A one-paragraph stub is not a draft. The roadmap's position is that each state needs its own funding analysis before any text is written |
| Map Virginia's fiscal structure onto every other state automatically | Whether a state can fund a dividend depends on what revenue it has and what its constitution allows. That is research per state, not a computation |
| Pay per household through a utility-bill credit instead of per person | It is a different policy, and a legitimate one: see the comparison in [fiscal-model.md](fiscal-model.md). This draft stays per person because a bill credit misses people with no account in their name and because equal individual shares are the simplest design to defend |
| Remove the cap, repeal the sunset, and condition the sales tax exemption on a minimum return, all inside this bill | Each is a separate tax-policy fight with its own opponents. Loading them onto the dividend bill gives every one of those opponents a reason to kill it. They belong in the roadmap as later rungs. The specific figure offered for uncapped collections had no source |
| A local web dashboard, and a paid software product built from the model | Out of scope for a public-domain policy repository at this stage. The model is 200 lines and prints its own tables |
| Framing drawn from fiction | Excluded from this repository since its first release |

## A correction this review produced

Checking the proposals against the model showed something the earlier draft of the fiscal analysis did not
say: for about twenty years, building a fund pays residents **less** than simply passing the tax through.
That is now stated at the top of [fiscal-model.md](fiscal-model.md). The case for the fund is permanence, and
the case has to be made on those terms.
