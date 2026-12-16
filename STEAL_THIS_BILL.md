# Steal This Bill — Kit for Legislators, Staff and Reporters

Everything here is public domain (CC0). Put your name on it, give the text to your drafting office, and attach the output of the check scripts.

## In one sentence

**Transparency bill:** Agencies already calculate tax credits and benefits with formulas. This bill makes them publish those formulas so anyone can check the math, and flag the points where earning one more dollar costs a family more than 10 cents in benefits.

**Dividend or rebate bill (CT and KS versions):** A capped citizen dividend paid only from money already set aside for it, with no borrowing, and a phase-out that never takes away more than 5 cents of benefit per extra dollar earned.

## Built-in protections

- **No borrowing.** Payments can't exceed the money in the fund. If the fund is empty, payments stop, and the state owes nothing.
- **No cliffs.** The phase-out is a smooth curve. An extra dollar of income never costs more than 5 cents of dividend.
- **Legislature keeps control.** Kansas: payments only under a specific, capped appropriation. Connecticut: guardrails and bond covenants explicitly take priority.
- **Automatic review.** If administrative cost exceeds 2.5% of payments for two years in a row, the program expires unless reauthorized.

## Check it yourself

```bash
python3 scripts/verify_pack.py    # formula specs, taper, trust payout rule
python3 scripts/verify_ct_ks.py   # CT waterfall, KS cost gate and appropriation cap, filing clocks
```

These scripts check that the rules behave as written. They don't forecast revenue.

## Likely questions and short answers

| Question | Short answer |
| --- | --- |
| "How do we pay for it in a recession?" | Payments come only from the fund's balance and can't exceed it. No borrowing is allowed. In a bad year the payment shrinks or stops. |
| "Won't people lose benefits when they get a raise?" | The phase-out is a smooth curve. An extra dollar earned never costs more than 5 cents. |
| "Does this break Connecticut's fiscal guardrails?" | The transparency sections and Option A don't touch them. Option B redirects part of the money that now goes to pensions, so it is written to take effect only after the bond covenant period, or with sign-off from bond counsel. |
| "Who wrote this?" | A private citizen. The text is short, the math is public, and the scripts run on any laptop. Judge it on what it says. |
