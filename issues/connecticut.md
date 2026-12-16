# Connecticut — Fiscal Guardrails and Where a Dividend Fits

Checked: 2026-12-16 · File: [legislation/connecticut.md](../legislation/connecticut.md)

## 1. The guardrails (verify current figures before use)

| Guardrail | What it does | Source |
| --- | --- | --- |
| Revenue cap | General Fund and Special Transportation Fund appropriations may not exceed 98.75% of estimated revenue, unless the governor declares an emergency or other limited exceptions apply | CGS § 2-33c |
| Volatility cap | Estimated and final personal income tax payments and pass-through entity tax above an indexed threshold go to the Budget Reserve Fund (BRF) | CGS § 4-30a(a) |
| BRF limit | The BRF holds up to 18% of net General Fund appropriations. Excess goes to State Employees' (SERS) and Teachers' (TRS) pension liabilities | OLR 2025-R-0142; OFA projections |
| Spending cap | Limits annual growth in appropriations | Constitution and statute |
| Bond covenant ("bond lock") | Bonds carry a pledge not to change the guardrails except in limited circumstances. The pledge runs through FY 2033 unless the General Assembly resolves by June 30, 2028 to end it after FY 2028 | P.A. 23-1 § 14 |

**The volatility threshold changes often.** It was $4,728.6 million in the adopted FY 2026 budget, and 2026 legislation (P.A. 26-68) revised it again. The verifier reads it from `specs/ct_ks_fiscal.params.json`, so update that file rather than the code.

## 2. The problem a dividend runs into

Under current law, money above the BRF's 18% limit is already assigned to pension liabilities. Unappropriated surplus also has a statutory destination, partly the new Early Childhood Education Endowment. **There is no unassigned "post-waterfall residual."** Any dividend funded from volatility spillover takes money that would otherwise pay down pensions. Bond counsel and fiscal conservatives will read that as changing a guardrail, which the bond covenant protects until at least FY 2028.

Batch 2 described the dividend as "strictly downstream" of the guardrails with zero breach risk. That isn't accurate. The model bill in [legislation/connecticut.md](../legislation/connecticut.md) therefore offers two funding options:

- **Option A (safe now):** the dividend is paid only from a specific annual appropriation, inside the spending and revenue caps. This doesn't touch the guardrails, but it competes with other spending every year.
- **Option B (after the covenant window, or with OLR and bond-counsel sign-off):** 40% of spillover above the BRF's 18% limit goes to the dividend and 60% to pensions. `scripts/verify_ct_ks.py` checks that this split never pays a dividend while the BRF is below 18% and that money is conserved.

## 3. Formula transparency (no fiscal conflict)

The transparency provisions (published formula files and a yearly cliff table) cost little and don't interact with the guardrails. They are the realistic first ask, either through a § 4-174 petition from a Connecticut resident or as a standalone bill.

## 4. Likely positions (judgment, not data)

- **Guardrail supporters (business groups, most Republicans, the Treasurer):** will oppose Option B before 2028. Option A and the transparency sections are the ones that can win them over.
- **Cost-of-living and progressive members:** have pushed back on the bond lock and want household relief. They are the natural sponsors of Option B after the covenant window.
