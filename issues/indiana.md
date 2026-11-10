# Indiana: validation notes

Checked: 2026-11-10 · File: [legislation/indiana.md](../legislation/indiana.md)

Statute checks used the 2025 Indiana Code as mirrored by Justia, because the General Assembly's own code site is a script-driven application that could not be read in this pass. Sections added in the 2026 session are therefore not reflected; see "Not verified".

## Corrections applied

- **All bill SECTIONs**: "[EFFECTIVE JULY 1, 2026]" (past) -> "[EFFECTIVE JULY 1, 2027]".
- **Context bullet 4, memo, fiscal note part II, strategy**: "IC 2-5-42" cited as a local-mandate fiscal statement requirement -> citation removed and replaced with a plain description of the Legislative Services Agency fiscal impact statement. There is no IC 2-5-42; IC 2-5 skips from chapter 41 (expired) to chapter 42.4 ("Review, Analysis, and Evaluation of Workforce Related Programs"). Source: https://law.justia.com/codes/indiana/title-2/article-5/
- **Context bullet 2**: "IDOH strictly regulates healthcare facility construction, clinical laboratory operations, and specialized health center licensure under IC 16-21-2" -> now says what the chapter covers (IC 16-21-2 is "Licensure of Hospitals") and that Indiana's only certificate of need is for comprehensive care health facilities under IC 16-29-7. Sources: https://law.justia.com/codes/indiana/title-16/article-21/chapter-2/ ; https://law.justia.com/codes/indiana/title-16/article-29/
- **Memo pillar 2**: IC 16-21-2 "(Licensure of Health Facilities)" -> "(Licensure of Hospitals)". Source: https://law.justia.com/codes/indiana/title-16/article-21/chapter-2/
- **Context bullet 1**: "Article X, Section 2 requires strict surplus management" -> describes the section's actual content (surplus revenues applied to the public debt). Source: https://www.in.gov/history/about-indiana-history-and-trivia/explore-indiana-history-by-topic/indiana-documents-leading-to-statehood/constitution-of-1851/article-10-finance/
- **Section-by-section table**: "identical accreditation standards" -> "substantially equivalent licensing standards" (what the bill says); "(Titles 22)" -> "(Title 22)".
- **Strategy**: "Governor's Legislative Floor Leaders" and consent-calendar/"without recorded division" language removed; note added that committee names are those of the 2025-2026 General Assembly; list nesting repaired.
- **Editorial**: executive order number "26-XX" and date "31st day of October, 2026" replaced with blanks; overclaims toned down ("engineered to clear ... without procedural resistance", "triggers immediate resistance", "eliminates", "aligns with the Indiana State Medical Association" as an implied endorsement).

## Open issues (suggested pull requests)

### 1. Bill I § 2 collides with IC 25-1-17-12 and sits in the military-licensure chapter

- **Severity:** blocking
- **Where:** Bill I, SECTION 2; table row 2
- **Problem:** IC 25-1-17 is "Licensure of Individuals With Military Training; Licensure of Military Spouses", and IC 25-1-17-12 already exists ("Appeal of Board Decisions"). A bill "adding" that section cannot be filed as drafted, and a general reciprocity rule does not belong in that chapter. Source: https://law.justia.com/codes/indiana/title-25/article-1/chapter-17/
- **Suggested PR:** Move the provision out of IC 25-1-17 (see issue 2 for where) and fix the table.

### 2. Indiana already has reciprocity statutes that Bill I § 2 overlaps

- **Severity:** substantive
- **Where:** Bill I, SECTION 2; context; memo pillar 1
- **Problem:** IC 25-1-21 ("Reciprocity for Health Care Professionals", P.L.149-2022) already provides that, "notwithstanding any other law", a board "shall issue a license or certificate" to an applicant who holds a current license from another state with substantially equivalent requirements, with a criminal history check (IC 25-1-21-6) and a rule that the board meet within 31 days once an application is ready (IC 25-1-21-9). IC 25-1-17 separately covers military members, spouses, and dependents, with expedited issuance (IC 25-1-17-11). For health professions the draft is largely duplicative; what would be new is coverage of non-health trades and the hard 30-day issuance deadline. Sources: https://law.justia.com/codes/indiana/title-25/article-1/chapter-21/ ; https://law.justia.com/codes/indiana/title-25/article-1/chapter-21/section-25-1-21-5/ ; https://law.justia.com/codes/indiana/title-25/article-1/chapter-21/section-25-1-21-9/
- **Suggested PR:** Redraft SECTION 2 as either (a) amendments to IC 25-1-21 extending it beyond health professions and tightening the deadline, or (b) a new chapter in IC 25-1 for non-health occupations that cross-refers to IC 25-1-21. Rewrite the context section and memo so they acknowledge the 2022 law. Note the professions IC 25-1-21-1 deliberately excludes and the physician carve-out in IC 25-1-21-11.

### 3. Bill III duplicates existing surplus-computer provisions and is in the wrong chapter

- **Severity:** substantive
- **Where:** Bill III, SECTION 1 (new IC 4-13-1-30); context bullet 5; memo pillar 3; executive order paragraph 2
- **Problem:** State surplus personal property is governed by IC 5-22-21 ("Disposition of State Surplus Personal Property"), not IC 4-13-1 or IC 4-13-2 (IC 4-13-2 is the Financial Reorganization Act). That chapter already contains IC 5-22-21-7.5 ("Surplus Computer Hardware; Offer to Educational Entities") and IC 5-22-21-7.6, under which the department "may donate the surplus computer hardware to an educational entity or a school corporation ... or nonpublic schools" if it is not sold. The draft does not mention either section and its cross-reference "surplus disposal under IC 4-13-2" points to the wrong law. Sources: https://law.justia.com/codes/indiana/title-5/article-22/chapter-21/ ; https://law.justia.com/codes/indiana/title-5/article-22/chapter-21/section-5-22-21-7-6/ ; https://law.justia.com/codes/indiana/title-4/article-13/chapter-2/
- **Suggested PR:** Recast Bill III as amendments to IC 5-22-21-7.5 and 7.6 (make the offer mandatory for enterprise hardware, add the priority order and sanitization certificate, make donation the default instead of sale-first), and correct every "IC 4-13-1" / "IC 4-13-2" reference in the file. Reconcile the executive order's "halt ... sale" directive with the sale-first sequence in current law.

### 4. Bill II § 1 exempts clinics from licensing that does not apply to them

- **Severity:** substantive
- **Where:** Bill II, SECTION 1 (new IC 16-21-2-2.8); context bullet 2; executive order paragraph 3
- **Problem:** IC 16-21-2 is the hospital licensure chapter (its sections cover hospitals and related entities such as birthing centers). FQHCs, rural health clinics, and county health departments are not licensed under it, and Indiana's only certificate of need (IC 16-29-7) is for comprehensive care (nursing) facilities. The draft also refers to "specialized clinical laboratory facility licensure under IC 16-41", but IC 16-41 is the communicable-disease and public-health-measures article and no clinical-laboratory licensing chapter was identified. The exemption therefore appears to have nothing to act on. Sources: https://law.justia.com/codes/indiana/title-16/article-21/chapter-2/ ; https://law.justia.com/codes/indiana/title-16/article-29/
- **Suggested PR:** Either drop SECTION 1 and keep Bill II as a Medicaid reimbursement bill (removing the IC 16-21-2-2.8 cross-reference in SECTION 2), or identify the specific statute or rule in 410 IAC that actually restricts this equipment and amend that. Remove or correct the IC 16-41 reference. Rewrite executive order paragraph 3 accordingly.

### 5. Bill I § 1 is placed in the adjudication chapter of AOPA

- **Severity:** minor
- **Where:** Bill I, SECTION 1 (new IC 4-21.5-3-3.5)
- **Problem:** IC 4-21.5-3 is "Adjudicative Proceedings"; sections 3 to 5 deal with notice of orders. A deemed-approval deadline for applications is not an adjudication rule, and "standard revocation proceedings under this article" should refer to the law governing the permit. Source: https://law.justia.com/codes/indiana/title-4/article-21-5/chapter-3/
- **Suggested PR:** Ask counsel for the right home (a new chapter in IC 4-21.5 or IC 4-22), define "completed application", and fix the revocation cross-reference.

### 6. Emergency clauses and missing session information

- **Severity:** minor
- **Where:** All three bills, final SECTION
- **Problem:** Each bill sets a July 1 effective date and also says "An emergency is declared for this act." In Indiana practice an emergency clause is used when a provision takes effect before July 1 (for example "[EFFECTIVE UPON PASSAGE]"); with a July 1 date it is surplus. The bills also carry no heading, so nothing identifies the 2027 session.
- **Suggested PR:** Delete the emergency SECTIONs or change the effective dates to "UPON PASSAGE" where immediacy is wanted, and confirm the convention against the Legislative Services Agency drafting manual.

### 7. New Medicaid section number skips ahead

- **Severity:** minor
- **Where:** Bill II, SECTION 2 (new IC 12-15-5-26)
- **Problem:** In the 2025 code IC 12-15-5 ends at section 21.5 ("Biomarker Testing"); 26 is free but not the next number. Source: https://law.justia.com/codes/indiana/title-12/article-15/chapter-5/
- **Suggested PR:** Renumber to the next free section after checking the 2026 session laws.

## Verified

- Ind. Const. art. X, § 2 (surplus applied to public debt) and § 5 (no state debt except for casual deficits, interest, invasion or insurrection), original text - confirmed. Source: https://www.in.gov/history/about-indiana-history-and-trivia/explore-indiana-history-by-topic/indiana-documents-leading-to-statehood/constitution-of-1851/article-10-finance/
- IC 4-21.5 is the Administrative Orders and Procedures article; IC 4-21.5-3-3.5 is unoccupied in the 2025 code - confirmed. Source: https://law.justia.com/codes/indiana/title-4/article-21-5/chapter-3/
- IC 16-21-2-2.8 is unoccupied in the 2025 code (2.3, 2.5, and repealed 2.6 exist) - confirmed. Source: https://law.justia.com/codes/indiana/title-16/article-21/chapter-2/
- IC 4-13-1 is "Department of Administration" and ends at section 29 in the 2025 code, so 30 is unoccupied - confirmed. Source: https://law.justia.com/codes/indiana/title-4/article-13/chapter-1/
- IC 12-15 is the Medicaid article; chapter 5 is "Services Provided" - confirmed. Source: https://law.justia.com/codes/indiana/title-12/article-15/chapter-5/

## Not verified

- Whether the 2026 session added sections at any of the new numbers used (IC 4-21.5-3-3.5, 16-21-2-2.8, 12-15-5-26, 4-13-1-30) - only the 2025 code was available.
- The balanced-budget language now in Ind. Const. art. X, § 5 (added by the 2018 amendment), which the corrected context bullet mentions - the page opened shows only the original 1851 text.
- Ind. Const. art. V, § 1 (executive power) - not opened.
- The designation of the 2027 session (understood to be the First Regular Session of the 125th General Assembly) - not confirmed on iga.in.gov; the bills carry no session heading.
- Committee names (Senate Commerce and Technology, Senate Health and Provider Services, Senate Appropriations; House Commerce, Small Business and Economic Development, House Public Health, House Ways and Means) - not checked.
- IC 4-13.1 (Office of Technology), IC 13 (IDEM), IC 15 (agriculture), IC 22-12 through 22-15 (fire and building safety), IC 25-22.5 (physicians) - consistent with general knowledge, not opened.
- Which statute, if any, requires the Legislative Services Agency fiscal impact statement - the incorrect cite was removed rather than replaced.
- Institutional facts: "over 40" Ivy Tech locations; "State Surplus Division" as the name of the IDOA unit; Association of Indiana Counties and Accelerate Indiana Municipalities names.
- Executive order numbering format ("YY-NN") and attestation by the Secretary of State - not checked against a published order.
