# Draft petition for rulemaking: publish the Department of Taxation's formulas

> **Status: unofficial draft, not filed.** Written with AI assistance and not reviewed by a lawyer. Bracketed
> items must be filled in by the person filing. Citations are labelled in [README.md](README.md); anything
> marked "not verified" there must be checked before filing. Do not put a phone number or home address in
> this public repository: fill those in on your own copy.

---

**To:** Agency Regulatory Coordinator, Virginia Department of Taxation
[Current address or email as listed for the Department on the Virginia Regulatory Town Hall]

**From:** [Name], [city], Virginia

**Date:** [Date]

**Authority:** Va. Code § 2.2-4007(A) ("Any person may petition an agency to request the agency to develop a
new regulation or amend an existing regulation"); the Department's legal authority to act is Va. Code
§ 58.1-203 (the Tax Commissioner's power to issue regulations on the interpretation and enforcement of the tax
laws the Department administers).

## 1. Substance and purpose of the request

The petitioner asks the Department to adopt a regulation requiring it to publish, in machine-readable form,
the numeric formulas it already applies when computing tax credits, deductions and phase-outs, together with
worked examples, and to publish a table showing every income range where one additional dollar of income
reduces a credit by more than ten cents.

Purpose: taxpayers, preparers and independent software can then check their own figures against the
Department's, and legislators can see where existing law creates sharp drops in support as income rises.
The request asks only for publication. It does not ask the Department to change any rate, credit or
eligibility rule, which only the General Assembly can do.

Title 23, Agency 10, Chapter 30 of the Virginia Administrative Code is currently reserved. The text below
uses it; the Department may place the provisions wherever it prefers.

## 2. Requested regulation

```text
23VAC10-30-10. Definitions.

"Formula" means any numeric threshold, phase-out schedule, cap, bracket or credit computation that the
Department applies in administering a tax under Title 58.1 of the Code of Virginia.

"Formula specification" means a publicly available, non-proprietary, machine-readable file that states a
formula's parameters and includes worked examples giving the exact result of the formula at stated
incomes and household circumstances.

23VAC10-30-20. Publication.

A. Within 180 days after the effective date of this chapter, the Department shall publish on its website a
formula specification for each formula it applies to individual income tax returns.

B. When the Department changes a worksheet, table or calculator to reflect an amendment to the Code of
Virginia or an inflation adjustment, it shall publish the updated formula specification and a summary of
the change no later than the date the change takes effect.

23VAC10-30-30. Cliff table.

With each publication under 23VAC10-30-20, the Department shall publish a table identifying every income
range in which the combined reduction in credits under the formulas it administers exceeds ten cents for
each additional dollar of income.

23VAC10-30-40. Scope.

A. Nothing in this chapter changes any tax rate, credit, deduction or eligibility rule.

B. In any conflict between a formula specification and the Code of Virginia, the Code of Virginia
controls. [Open question: whether a taxpayer's good-faith reliance on a published specification can be
treated as reasonable cause for any penalty the Department has authority to waive. Not verified.]
```

Scope note: section 20(A) is limited to individual income tax to keep the first request manageable. Benefit
programmes such as SNAP and Medicaid are run by other agencies and would need separate petitions.

## 3. Procedure the petitioner expects

Under Va. Code § 2.2-4007(B) and (C), the Department sends notice of the petition to the Registrar within
14 days of receiving it; the notice is published in the *Virginia Register of Regulations*; public comment
runs for at least 21 days after publication; and the Department grants or denies the request in writing,
with reasons, within 90 days after the comment period closes. The Department's public participation
guidelines are in 23VAC10-11.

## 4. Reference implementation

A worked example of a formula specification and a script that scans one for cliffs are in this folder
([`formula.spec.json`](formula.spec.json), [`cliff_check.py`](cliff_check.py)). The formulas in it are
illustrations of the format, not Virginia's actual credits.

[Signature]
[Name]
