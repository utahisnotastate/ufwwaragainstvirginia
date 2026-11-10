# Massachusetts: validation notes

Checked: 2026-11-10 · File: [legislation/massachusetts.md](../legislation/massachusetts.md)

## Corrections applied

- **All three bill headers**: "One Hundred and Ninety-Fourth General Court (2025–2026)" -> "One Hundred and Ninety-Fifth General Court (2027–2028)", the next General Court, convening January 2027.
- **Bill II, SECTION 1; table; strategy**: new section was "Section 51L" inserted after section 51K of chapter 111. Section 51L already exists (stroke pre-hospital care protocols), as do 51M, 51N and 51O -> now "Section 51P" inserted after section 51O. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter111
- **Bill I, SECTION 2; table**: new section was "Section 266" inserted after section 265 of chapter 112. Section 266 already exists (definitions for naturopathy, §§ 266-274) and the chapter currently runs to section 297 -> now "Section 298" inserted after section 297. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112
- **Bill II, Section 51P(b)**: "certificate of need approval under section 25C" -> "determination of need approval under section 25C" (the Massachusetts term; c. 111, § 25C is headed "Determination of need ..."). Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter111
- **Fiscal analysis intro**: "State law (M.G.L. c. 29, § 3A) and Joint Rule 4 require fiscal impact transparency. This certified statement must be attached to prevent referral to a study order." -> now cites c. 3, § 38A with c. 29, § 3A (fiscal notes on favorably reported bills) and drops "certified", the unsupported Joint Rule 4 reference, and the study-order claim. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleI/Chapter3/Section38a
- **Section-by-section table**: rows for Bill I § 3, Bill II § 2 and Bill III § 2 listed a General Laws chapter as the "statutory target" although those sections are uncodified session-law text -> labelled "Uncodified". "Unpaid clinical advisory task force" -> "clinical advisory working group" (the bill says nothing about compensation).
- **Strategy table, floor step**: "Informal Session Consent Calendar ... enacted without formal roll-call division" (no such calendar exists) -> describes informal session accurately: matters proceed only without objection from any member.
- **Context**: removed "ARPA" from the list of available federal funding examples (its obligation deadline has passed).
- **Editorial**: restructured to the standard `## N.` order (filing message moved up to section 2; the three "Why This Bill Faces Zero Negative Votes" blocks became "Rationale"; submission guide and roadmap merged into section 6); softened "unanimous", "zero", "guarantee", "neutralizing opposition", "pre-empt partisan polarization", "Administrative Bill". The original file has no companion executive order, so that section is omitted.

## Open issues (suggested pull requests)

### 1. The Determination of Need exemption addresses a requirement that does not apply to this equipment

- **Severity:** substantive
- **Where:** Bill II, Section 51P(b); Governor's message ("removing Determination of Need (DoN) procedural barriers"); Rationale; table
- **Problem:** Under c. 111, § 25C and 105 CMR 100.000, a DoN is required for substantial capital expenditures, substantial changes in service, and "DoN-Required Equipment". DPH's guideline designates only CT and MRI (and air ambulance as a service) as DoN-required; maintenance or replacement of equipment is exempt. Point-of-care screening devices at a community health center are not DoN-required equipment, so there is no DoN barrier to remove. Source: https://www.mass.gov/doc/equipment-and-services/download ; https://regulations.justia.com/states/massachusetts/105-cmr/title-105-cmr-100-000/section-100-100
- **Suggested PR:** Recast subsection (b) as a clarification ("shall not be deemed DoN-Required Equipment or a substantial change in service") and rewrite the message and Rationale so they do not claim an existing DoN barrier; keep the demonstration initiative and MassHealth provisions as the substance of the bill.

### 2. Reciprocity section covers only chapter 112 boards and ignores existing reciprocity provisions

- **Severity:** substantive
- **Where:** Bill I, SECTION 2 (c. 112, § 298)
- **Problem:** "Any licensing board under this chapter" reaches only professions regulated in chapter 112; many trades and occupations are licensed under other chapters (for example chapters 141-143 and 146) through boards serving in the Division of Occupational Licensure. Chapter 112 also already contains profession-specific reciprocity provisions (for example § 271 for naturopathic doctors and § 293 for midwives licensed in another state), which the "notwithstanding" clause would override without saying so. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112
- **Suggested PR:** Decide the intended scope; if all occupations are intended, place the provision in chapter 13 or the Division of Occupational Licensure's enabling law and add a matching provision for Department of Public Health boards. List the existing reciprocity sections that are superseded or preserved.

### 3. Deemed approval is placed in an adjudicatory-procedure slot and creates a new division by definition section

- **Severity:** substantive
- **Where:** Bill I, SECTION 1 (c. 30A, § 11D)
- **Problem:** §§ 10-12 of chapter 30A govern adjudicatory proceedings; § 13 governs licenses. Section 11D as drafted defines "administrative friction" (a term never used again), creates a new Division of Regulatory Modernization inside the Executive Office for Administration and Finance (which belongs in chapter 7 or 7D, not the Administrative Procedure Act), and sets a deemed-approval rule. The "180 days of the effective date of this act" deadline is session-law language inside a codified section. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIII/Chapter30A
- **Suggested PR:** Split into (a) a new section after c. 30A, § 13 for the permit timeline, (b) a chapter 7 section for the division, and (c) an uncodified section for the 180-day deadline; delete the unused definition. Also correct SECTION 3, which tells agencies to "rescind ... statutory mandates" (agencies can rescind regulations, not statutes) and duplicates existing regulatory-review executive orders.

### 4. Surplus hardware provision does not account for the State Surplus Property Office

- **Severity:** substantive
- **Where:** Bill III, SECTION 1 (c. 7D, § 12(c))
- **Problem:** Disposition of state surplus personal property is administered by the Operational Services Division's State Surplus Property Office under chapter 7 and its regulations, not by EOTSS under chapter 7D. The draft puts the registry under "the secretary" (of technology) with no cross-reference, and it reaches "public higher education institution[s]" and "constitutional office[s]", which are outside EOTSS's executive-department authority (c. 7D, § 3). The existing surplus rules were not retrieved in this pass, so any existing priority for municipalities is unconfirmed. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleII/Chapter7D
- **Suggested PR:** Add a cross-reference to the chapter 7 surplus property provisions and the Operational Services Division, state whether existing surplus rules already allow no-cost transfers to municipalities and school districts, and limit or justify the reach to non-executive entities.

### 5. Uncodified appropriations-style direction to the Massachusetts Technology Collaborative

- **Severity:** minor
- **Where:** Bill III, SECTION 2
- **Problem:** The section refers to "the computational infrastructure grants established under this section", but no grants are established anywhere in the bill, and CHIPS and Science Act / IIJA funds are not generally available as state "matching funds" at the Collaborative's discretion.
- **Suggested PR:** Either add a grant program to Section 12 or reword SECTION 2 as authority to apply for and use any available federal funds.

### 6. Missing parts of the standard package

- **Severity:** minor
- **Where:** Whole file
- **Problem:** No companion executive order; bills have no effective-date or emergency-preamble language (acts take effect 90 days after signing absent an emergency preamble).
- **Suggested PR:** Add a draft executive order if one is wanted, and decide whether any bill needs an emergency preamble.

## Verified

- M.G.L. c. 30A has sections 11B and 11C and no section 11D; inserting "after section 11C" is correct - confirmed. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIII/Chapter30A
- M.G.L. c. 7D ends at section 11, so a new section 12 does not collide; EOTSS is established by c. 7D, § 2 - confirmed. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleII/Chapter7D
- M.G.L. c. 111, § 51 (licensing of hospitals and clinics) and § 25C (determination of need) - confirmed. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter111
- M.G.L. c. 3, § 38A requires fiscal notes, prepared under c. 29, § 3A, on bills reported favorably - confirmed. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleI/Chapter3/Section38a
- Enacting clause and "inserting after section ... the following section:—" drafting form - consistent with General Court practice; chapter 112 highest section is 297 on the official index. Source: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112

## Not verified

- M.G.L. c. 29, § 27C as the local mandate law and the Division of Local Mandates standard as summarized - believed correct, text not opened.
- M.G.L. c. 40J as the Massachusetts Technology Collaborative's enabling chapter - believed correct, not opened.
- Joint committee names (State Administration and Regulatory Oversight; Health Care Financing; Advanced Information Technology, the Internet and Cybersecurity) for the 2027-2028 session - committees are set by the joint rules adopted each session.
- State House room numbers (271, 145).
- The \$100,000 threshold in c. 3, § 38A and the current heading of c. 29, § 3A (two mirrors show different headings).
- MassHealth Section 1115 demonstration: current approval period and whether preventive screening of this kind could be added without an amendment.
- Whether any section above 297 has been added to chapter 112 by 2026 session laws not yet reflected in the online index.
