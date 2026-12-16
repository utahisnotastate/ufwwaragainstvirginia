# Open Dividend Covenant (ODC-1.0) — Draft Model Agreement

> **Status: draft model, not ready for live use.** This is a voluntary contract template. It binds only the people and businesses that sign it, and it creates no public law. Before any money is collected, a licensed attorney in the chosen state needs to form the trust and review tax, charitable-solicitation, securities and money-transmission questions. Released under CC0 1.0 (see `LICENSE-CC0-WAIVER.md`).

## Article I — Joining

**1.1 Voluntary participation.** A business, cooperative, open-source project or individual ("Contributor") joins by signing this Covenant. Signing creates a contract between that Contributor and the Trustee only. No one who has not signed is bound.

**1.2 Contribution.** Each Contributor chooses a contribution rate between 0.25% and 5.0% of the revenue base it defines in its signature page. It pays that amount to the Open Dividend Trust (the "Trust") at least once a year and publishes a receipt.

**1.3 Leaving.** A Contributor may withdraw on 90 days' written notice. Contributions already owed for the period before withdrawal remain due.

## Article II — Payouts

**2.1 Eligible recipients.** The Trustee pays dividends to individuals who meet the eligibility rules the Trust adopts at formation, including residency and income verification.

**2.2 Dividend formula.** A recipient with annual income *y* receives D(y), using the parameters in `specs/bill.spec.json`:
- D(y) = D_max if y ≤ y_low
- D(y) = ½ · D_max · (1 + cos(π · (y − y_low) / (y_high − y_low))) if y_low < y < y_high
- D(y) = 0 if y ≥ y_high

With the reference parameters (D_max $1,200, y_low $40,000, y_high $80,000), no extra dollar of income reduces the dividend by more than about 4.7 cents, so there is no cliff. `scripts/verify_pack.py` checks this.

**2.3 No borrowing; payout limits.** The Trust may not borrow. Each year it pays out at most 70% of that year's contributions, or 40% when the Trust's assets are below the high-water mark ($80,000 in the reference parameters). It never pays out an amount that would take its assets below the reserve floor ($20,000 in the reference parameters). Investment losses can still reduce assets below the floor. If that happens, payouts stop until assets recover.

## Article III — Transparency and disputes

**3.1 Public records.** The Trustee publishes yearly the contributions received, payouts made, assets held and the parameters in use.

**3.2 Badge.** A Contributor may display the "ODC-1.0 Contributor" badge only while it is current on its contributions.

**3.3 Remedies.** If a Contributor fails to pay a contribution it owes, or displays the badge while not current, the Trustee may recover the unpaid amount plus reasonable documented audit costs. Disputes go to binding arbitration under the Federal Arbitration Act (9 U.S.C. § 1 et seq.), or to small-claims court where the amount qualifies.

**3.4 Public adoption.** A state or local government may adopt the payout formula and limits in Article II as public law. If a public program replaces the Trust's function for a group of recipients, the Trustee may stop payouts to that group.
