# Connecticut — Petition Template and Model Bill

> **Status: unofficial public draft.** Model legislation prepared by open-source contributors. It has **not** been reviewed, endorsed or certified by any official, agency or legislative office, and it is not legal advice. Verify every citation before filing. Corrections are welcome by pull request (see [CONTRIBUTING.md](../CONTRIBUTING.md)).
>
> **Different from the legacy package.** The other jurisdictions' files hold the first release's three-bill package. Connecticut and Kansas had none (ISSUES.md P-5); these drafts instead carry the formula-transparency rule and a capped dividend or rebate. See [docs/formula-transparency.md](../docs/formula-transparency.md).

**Who should file Part A:** Connecticut courts read CGS § 4-174 as limited to petitioners with a specific, legally protectable interest. A Connecticut taxpayer or benefits recipient should file it, not an out-of-state contributor.

License: CC0 1.0. Model text, not legal advice.

## Part A — Petition for regulation under CGS § 4-174 (for a Connecticut resident)

**To:** Commissioner, Department of Revenue Services (or Department of Social Services)
**From:** [Name], [Connecticut address], [email], [phone]
**Interest:** I am a Connecticut taxpayer who [claims / is eligible for / is phased out of] [name the credit or benefit]. How the Department computes that amount directly affects what I owe or receive.

Under CGS § 4-174, I petition the Department to adopt regulations requiring it to:

1. within 180 days, publish a machine-readable specification (for example, JSON) with sample inputs and outputs for each numeric credit, deduction or benefit phase-out formula it administers, and update it whenever the formula changes;
2. publish each year a table of the income ranges where those formulas reduce a benefit by more than $0.10 for each additional dollar earned;
3. provide that the statutes control in any conflict, and that a taxpayer who relies in good faith on a published specification is not penalized for an error in it.

The Department's authority to adopt regulations for the taxes it administers supports this request. Under § 4-174, the Department must either deny this petition in writing with reasons, or begin rulemaking, within 30 days.

[Signature, date]

---

## Part B — Model bill: Connecticut Formula Transparency and Citizen Dividend Act

**Section 1. Guardrails preserved.**
Nothing in this act amends or impairs the spending cap, the revenue cap (CGS § 2-33c), the volatility cap (CGS § 4-30a), the Budget Reserve Fund limit, required pension transfers, or the state's bond covenants. If any provision of this act conflicts with a bond covenant, the covenant controls and the provision does not take effect while the covenant applies.

**Section 2. Formula transparency.**
(a) Within 180 days after this act takes effect, the Department of Revenue Services and the Department of Social Services shall publish a machine-readable specification, with sample inputs and outputs, for each numeric credit, deduction and benefit-eligibility formula they administer. They shall update each specification no later than the date the changed formula takes effect.
(b) Each year, each department shall publish a table of the income ranges where its formulas reduce a benefit by more than $0.10 for each additional dollar of income.
(c) The statutes control in any conflict. A taxpayer who relies in good faith on a published specification shall not be penalized for an error in that specification.

**Section 3. Citizen Dividend Account; funding.**
(a) There is established a separate, non-lapsing Citizen Dividend Account.
(b) **Option A.** The account may receive only amounts specifically appropriated to it by the General Assembly, and those appropriations count toward the spending and revenue caps.
(c) **Option B (effective only after the bond covenant in P.A. 23-1 § 14 no longer applies).** In any fiscal year in which the Budget Reserve Fund has reached its 18% limit, 40% of the volatility-cap amount remaining after that limit is reached shall be transferred to the account, and 60% shall be applied to SERS and TRS unfunded liabilities.
(d) No bonds, borrowing or deficit appropriation may fund the account. If the account has no money in a year, no dividend is paid, and the state owes nothing for that year.

**Section 4. Dividend formula.**
(a) Eligible residents receive D(y), where y is household income. D(y) equals the maximum dividend up to the phase-out start, falls along a cosine curve to zero at the phase-out end, and never falls by more than $0.05 for any additional dollar of income.
(b) The Department of Revenue Services shall publish the formula's parameters and sample inputs and outputs at least 60 days before each payment cycle. It may not change the parameters set by this act.
(c) Total payments in a year may not exceed the account balance.

**Section 5. Review.**
The Auditors of Public Accounts shall report every four years on the program's administrative cost and improper payments. If administrative cost exceeds 2.5% of payments for two consecutive years, the program expires unless the General Assembly reauthorizes it.

**Section 6. Severability.**
Sections 1 and 3(d) are not severable from Sections 3 and 4.
