# Vermont: validation notes

Checked: 2026-11-10 · File: [legislation/vermont.md](../legislation/vermont.md)

## Corrections applied

- **Bill I, Sec. 1 and section-by-section table**: new section "3 V.S.A. § 817" -> "3 V.S.A. § 814a". § 817 is occupied (Legislative Committee on Administrative Rules). § 814a is unused and sits directly after § 814 (Licenses); see open issue 2 on whether that is the best placement. Source: https://legislature.vermont.gov/statutes/chapter/03/025
- **Bill II, Sec. 1; Bill II, Sec. 2 cross-reference; table**: new subsection "18 V.S.A. § 9435(i)" -> "§ 9435(m)". Subsections (a) through (l) already exist ((i) is the ground ambulance exclusion). Source: https://legislature.vermont.gov/statutes/section/18/221/09435
- **Bill II, Sec. 2 and table**: new section "33 V.S.A. § 1901m" -> "§ 1901q". § 1901m is occupied (Reimbursement for emergency medical services); lettered sections run through § 1901p. Source: https://legislature.vermont.gov/statutes/chapter/33/019
- **Bill III, Sec. 1 and table**: new section "29 V.S.A. § 1557" -> "§ 1558". § 1557 is occupied (Transfer charges and credits) and is the last section of chapter 59. Source: https://legislature.vermont.gov/statutes/chapter/29/059
- **Bill III, Sec. 1(a)**: program name "Vermont Sovereign Technical Education and Municipal Hardware Redistribution Program" -> "Vermont Technical Education and Municipal Hardware Redistribution Program" (buzzword removed; now matches the section heading).
- **All three bills**: year line "2026" -> "2027"; effective date "July 1, 2026" -> "July 1, 2027" (Bills I and II). The 2026 adjourned session is over; the next regular session is the first year of the 2027-2028 biennium.
- **Context (Act 250 bullet) and executive order para. 4**: "Natural Resources Board" -> "Land Use Review Board". The Board was reconstituted under 2024 Act 181 effective January 1, 2025. Source: https://act250.vermont.gov/node/87 and https://www.vermontpublic.org/local-news/2025-01-02/with-major-changes-to-act-250-underway-a-new-board-takes-the-reins
- **Context (GMCB bullet)**: removed the statement that the GMCB "oversees the All-Payer Accountable Care Organization (ACO) model"; that federal model concluded December 31, 2025. Now refers to the Board's CON, hospital budget, and rate review functions. Source: https://www.cms.gov/priorities/innovation/innovation-models/vermont-all-payer-aco-model/
- **Fiscal analysis, part II heading**: removed the citation "(32 V.S.A. § 6066a)". That section is "Determination of property tax credit" and has nothing to do with local mandates. Source: https://legislature.vermont.gov/statutes/section/32/154/06066a
- **Section-by-section table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent licensing standards", to match the bill text.
- **Executive order**: removed the sitting Governor's name ("I, [NAME]"), replaced order number "03-26" with "[NUMBER]", and blanked the signing date.
- **Executive order lead-in**: "biennial legislative calendar (January-May annually)" -> annual sessions within a two-year biennium.
- **Strategy section**: "Vermont State University (VTSU) Board of Trustees" -> "Vermont State Colleges System Board of Trustees (governing board of VTSU)". Source: https://www.vsc.edu/board-of-trustees/
- **Tone (context, memo, table, strategy)**: removed "engineered to clear both ... without procedural delays or contested floor debate", "Preempts land-use and environmental litigation", "triggers immediate referral to a study committee", and the request for "Consent Calendars ... without recorded division or contested debate"; restored the nested bullet structure in the strategy section.

## Open issues (suggested pull requests)

### 1. Bill I, Sec. 2 amends the wrong chapter, collides with an existing section, and duplicates 3 V.S.A. § 136a

- **Severity:** blocking
- **Where:** Bill I, Sec. 2 ("26 V.S.A. § 14 is added"); memo pillar 1 ("26 V.S.A. Chapter 1 (General Provisions: Professions and Occupations)"); table row "Bill I: § 2"
- **Problem:** 26 V.S.A. chapter 1 is "Accountants", not a general-provisions chapter, and § 14 already exists ("Prohibitions") (https://legislature.vermont.gov/statutes/chapter/26/001). The general law for Office of Professional Regulation professions is 3 V.S.A. chapter 5, subchapter 3 (§ 121 et seq.). That subchapter already contains § 136a, "Uniform process for endorsement from other states" (2019 Adj. Sess. Act 152, eff. April 1, 2021), which requires every OPR profession to offer endorsement to applicants with up to three years of practice in good standing elsewhere, regardless of whether the other state's standards are substantially equivalent (https://legislature.vermont.gov/statutes/section/03/005/00136a). The draft's "substantially equivalent" test is arguably stricter than current law. What the draft would genuinely add is a 30-day decision deadline and coverage of the Board of Medical Practice, which is in the Department of Health and outside § 136a.
- **Suggested PR:** Redraft Sec. 2 as an amendment to 3 V.S.A. § 136a adding a 30-day issuance deadline (and, if intended, a parallel provision in 26 V.S.A. chapter 23 for the Board of Medical Practice). Drop the "substantially equivalent" test or reconcile it with § 136a. Update the memo, table, and context bullet to describe the proposal as a deadline added to an existing endorsement process.

### 2. Placement of the permit shot-clock in the Administrative Procedure Act

- **Severity:** substantive
- **Where:** Bill I, Sec. 1 (3 V.S.A. § 814a as renumbered)
- **Problem:** The original number (§ 817) was occupied, and the adjacent free numbers fall either in the contested-case subchapter (§§ 809-816) or the rulemaking subchapter (§ 817 onward; §§ 821-830 are reserved) (https://legislature.vermont.gov/statutes/chapter/03/025). § 814a was chosen because § 814 governs licenses, but a government-wide deemed-approval rule may fit better as a new subchapter. The bill also says "60 business days" while the memo, table, and executive order say "60-day"; these are different periods (about 84 calendar days versus 60).
- **Suggested PR:** Ask a drafter to confirm placement (for example a new subchapter 4 of chapter 25) and pick one time period, then make the memo, table, and executive order match the bill.

### 3. The CON exemption is very likely unnecessary after the 2025 threshold increases

- **Severity:** substantive
- **Where:** Bill II, Sec. 1; context bullet on the GMCB; memo pillar 2
- **Problem:** Under 18 V.S.A. § 9434 as amended by 2025 Act 15 (eff. May 13, 2025), a certificate of need is required for a single piece of diagnostic or therapeutic equipment only if its cost exceeds \$5,000,000, for capital expenditures above \$10,000,000, and for new services with annual operating expense above \$3,000,000 (https://legislature.vermont.gov/statutes/section/18/221/09434). § 9435(a) separately excludes practitioner offices providing usual outpatient services (https://legislature.vermont.gov/statutes/section/18/221/09435). Point-of-care screening devices are far below these thresholds, so the premise that such devices currently risk CON review is not supported.
- **Suggested PR:** Either delete Bill II, Sec. 1 and rewrite the context/memo to say no CON barrier exists, or recast it expressly as a clarifying provision and say so in the memo and table. Keep the § 9435(m) lettering if the provision stays.

### 4. Executive order para. 3 directs guidance on a matter within the Green Mountain Care Board's jurisdiction

- **Severity:** substantive
- **Where:** Companion Executive Order, para. 3
- **Problem:** CON jurisdiction and exclusions are administered by the Green Mountain Care Board, an independent board, under 18 V.S.A. §§ 9434-9435; the Department of Health and DVHA do not decide what is exempt from CON. Guidance from those departments would not bind the Board.
- **Suggested PR:** Reword para. 3 to request that the Board consider issuing a jurisdictional bulletin or non-jurisdictional determination, rather than directing departments to declare an exemption.

### 5. Existing surplus-property transfer authority should be acknowledged

- **Severity:** minor
- **Where:** Bill III, Sec. 1; context bullet on surplus compute
- **Problem:** 29 V.S.A. § 1556(a)(1) already lets the Commissioner of Buildings and General Services transfer State surplus property to a municipality, school, or nonprofit with a justifiable need, with an optional administrative fee (https://legislature.vermont.gov/statutes/section/29/059/01556). The draft adds a mandatory priority order and zero-cost rule on top of that, but does not say how it interacts with § 1556 or with the transfer charges in § 1557.
- **Suggested PR:** Add a sentence to the new § 1558 stating that it applies notwithstanding §§ 1556-1557 as to charges, and mention the existing authority in the context section.

### 6. Committee routing for the licensing provisions

- **Severity:** minor
- **Where:** Legislative Strategy and Committee Roadmap
- **Problem:** The listed committees exist, but Office of Professional Regulation and Administrative Procedure Act bills are normally within the jurisdiction of the House Committee on Government Operations and Military Affairs and the Senate Committee on Government Operations (committee list: https://legislature.vermont.gov/committee/list/2026/). The Act 250 exemption in Bill III would also draw interest from House Environment and Senate Natural Resources and Energy.
- **Suggested PR:** Add the Government Operations committees (and the natural resources committees for Bill III) to the routing notes.

### 7. Wetland citation in the shot-clock exclusions

- **Severity:** minor
- **Where:** Bill I, Sec. 1, subsection (c)(2)
- **Problem:** The exclusion names "wetland determinations" but cites only 10 V.S.A. chapters 47, 64, and 159 (water pollution control, potable water and wastewater, waste management). Wetlands are regulated under 10 V.S.A. chapter 37. Not checked against the chapter text in this pass.
- **Suggested PR:** Confirm and add "chapter 37" to the list.

## Verified

- 32 V.S.A. § 1001 creates the Capital Debt Affordability Advisory Committee - confirmed. Source: https://legislature.vermont.gov/statutes/section/32/013/01001
- 18 V.S.A. chapter 221, §§ 9434 (CON general rules) and 9435 (Exclusions), administered by the Green Mountain Care Board - confirmed. Sources: https://legislature.vermont.gov/statutes/section/18/221/09434 , https://legislature.vermont.gov/statutes/section/18/221/09435
- 3 V.S.A. § 122 establishes the Office of Professional Regulation within the Office of the Secretary of State - confirmed. Source: https://legislature.vermont.gov/statutes/section/03/005/00122
- 3 V.S.A. chapter 25 is the Administrative Procedure Act - confirmed. Source: https://legislature.vermont.gov/statutes/chapter/03/025
- 3 V.S.A. chapter 56 is "Agency of Digital Services" - confirmed. Source: https://legislature.vermont.gov/statutes/chapter/03/056
- 29 V.S.A. chapter 59 is "Surplus Property"; § 1556 is "State surplus property" - confirmed. Source: https://legislature.vermont.gov/statutes/chapter/29/059
- 20 V.S.A. chapter 173 covers the Division of Fire Safety (subchapter 2) - confirmed. Source: https://legislature.vermont.gov/statutes/chapter/20/173
- 33 V.S.A. chapter 19 is "Medical Assistance" - confirmed. Source: https://legislature.vermont.gov/statutes/chapter/33/019
- Committee names (Senate Economic Development, Housing and General Affairs; Senate Health and Welfare; House Commerce and Economic Development; House Health Care; both Appropriations committees) - confirmed for the 2025-2026 biennium. Source: https://legislature.vermont.gov/committee/list/2026/

## Not verified

- Vt. Const. ch. II, § 27 (appropriations) and ch. II, § 20 (Governor's executive power) - believed correct but the constitutional text was not opened in this pass.
- 26 V.S.A. chapter 23 as the Board of Medical Practice chapter, and 10 V.S.A. chapters 47, 64, 151, and 159 - not individually opened.
- "Under Vermont legislative drafting standards, any bill mandating local expenditures ... requires state funding or explicit local authorization" (fiscal analysis, part II) - no Vermont statute or rule imposing this requirement was found; the incorrect citation was removed but the sentence was left.
- Committee names and jurisdictions for the 2027-2028 biennium - committees are reconstituted in January 2027.
- Whether any existing State-level statute already sets general permit decision deadlines (beyond program-specific ones) - not researched.
- Addresses and office titles in the transmittal memo.
