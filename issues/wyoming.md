# Wyoming: validation notes

Checked: 2026-11-10 · File: [legislation/wyoming.md](../legislation/wyoming.md)

All statute checks below were made against the Legislative Service Office's compiled title PDFs at https://wyoleg.gov/statutes/compress/ (titles 9, 16, 28, 33, 35, 42), as posted on the check date.

## Corrections applied

- **Context, memo pillar 3, Bill III, table, executive order**: "W.S. 9-2-1016" -> "W.S. 9-2-3204", and new section "9-2-1016.1" -> "9-2-3204.1". Former 9-2-1016 was renumbered as 9-2-3204 ("General services division") by Laws 2021, ch. 56, § 4; the surplus property section is created in 9-2-3204(c). The memo's "Title 9, Chapter 2, Part 10" (now the State Budget Department article) and "Part 29" were changed to "Article 32" and "Article 29". Source: https://wyoleg.gov/statutes/compress/title09.pdf
- **Bill I, Section 2 and table**: new section "33-1-118" -> "33-1-121". 33-1-118 is occupied ("Health care licensing boards; authority to discipline licensees for sexual misconduct"); 33-1-119 and 33-1-120 also exist and article 1 ends at 33-1-120. Source: https://wyoleg.gov/statutes/compress/title33.pdf
- **Bill II, Section 1, Section 2 cross-reference, context, memo, table**: new section "35-2-913" -> "35-2-915". 35-2-913 ("Exceptions", freestanding emergency centers) and 35-2-914 ("Visitation rights") are occupied. Source: https://wyoleg.gov/statutes/compress/title35.pdf
- **Bill II, Section 2 and table**: new section "42-4-123" -> "42-4-125". 42-4-123 was repealed by Laws 2019, ch. 189, and 42-4-124 ("Clubhouse rehabilitation services") is the last section of the article. Source: https://wyoleg.gov/statutes/compress/title42.pdf
- **Fiscal analysis part III**: citation "W.S. 28-8-105(a)(viii)" and the claim that bills mandating local expenditures require an "LSO local fiscal impact note" -> "W.S. 28-8-105(d)", with the standard restated from the statute: fiscal notes "shall only quantify impact at the state level" but reflect changes in state revenue distributed to local governments by formula. Source: https://wyoleg.gov/statutes/compress/title28.pdf
- **All three bills, heading; fiscal analysis subtitle**: "2026 STATE OF WYOMING LEGISLATURE" -> "2027"; "(68th/69th Wyoming Legislature)" -> "(69th Wyoming Legislature, 2027 General Session)"; effective date "July 1, 2026" -> "July 1, 2027" (Bills I and II). The 2026 budget session has ended; the next session is the 2027 general session.
- **All three bills, sponsor line**: "Sponsored by: Joint Judiciary Interim Committee / Joint Minerals, Business and Economic Development Interim Committee" (and the equivalents on Bills II and III) -> "Sponsored by: [SPONSOR]". No committee has sponsored these drafts.
- **Executive order**: number "2026-XX" -> "[NUMBER]"; signing date blanked; recital "authorized and encouraged under W.S. 9-2-1016" -> "governed by W.S. 9-2-3204" (the statute restricts below-market disposal; see open issue 3).
- **Section-by-section table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent licensing standards", to match the bill text.
- **Tone (context, memo, table, strategy)**: removed "minimal legislative friction and broad conservative-led support", "triggers an immediate adverse fiscal note", "engineered to clear both ... without procedural delays or contested floor debate", "complies strictly", "Preempts energy and industrial friction", "ensuring zero interference", "aligns with the Wyoming Medical Society", "Precludes bureaucratic delays", and the request for "Consent Lists ... without recorded division or contested debate"; restored nested bullets in the strategy section.

## Open issues (suggested pull requests)

### 1. Bill II exempts settings that the facility licensing act does not cover

- **Severity:** substantive
- **Where:** Bill II, Section 1 (35-2-915 as renumbered); context bullet on health facility licensure; memo pillar 2; executive order para. 3
- **Problem:** Wyoming has no certificate of need program (the draft says so). Under W.S. 35-2-901(a)(x), "health care facility" means an ambulatory surgical center, assisted living facility, adult day care facility, adult foster care home, alternative eldercare home, birthing center, boarding home, freestanding diagnostic testing center, home health agency, hospice, hospital, freestanding emergency center, intermediate care facility, medical assistance facility, nursing care facility, rehabilitation facility, and renal dialysis center (https://wyoleg.gov/statutes/compress/title35.pdf). Federally qualified health centers, rural health clinics, county public health nursing offices, and tribal clinics are not on the list, so the context section's statement that the Department of Health "strictly regulates ... rural clinics" under this act is not supported, and using a screening device in those settings needs no facility licence today. The only listed category that could plausibly be implicated is "freestanding diagnostic testing center", which the draft does not mention. State law also cannot waive federal Clinical Laboratory Improvement Amendments certification.
- **Suggested PR:** Recast Section 1 as a one-sentence clarification that use of the defined equipment in the named settings does not make them a "freestanding diagnostic testing center" or other health care facility under 35-2-901, delete the "clinical laboratory licensure" language, and correct the context bullet and memo.

### 2. Wyoming already has universal licensure for out-of-state licensees

- **Severity:** substantive
- **Where:** Bill I, Section 2 (33-1-121 as renumbered); memo pillar 1
- **Problem:** W.S. 33-1-120 ("Professional and occupational licensure for qualified individuals licensed in other jurisdictions", 2021 SF 18) already requires Title 33 boards to license an applicant who holds an active licence in good standing from a state with substantially equivalent or more stringent requirements, demonstrates competency, and has no disqualifying conduct; it excludes attorneys and professions with prescriptive drug authority, and 33-1-117 separately provides expedited licences and temporary permits (https://wyoleg.gov/statutes/compress/title33.pdf). The draft restates the same test under a "Notwithstanding any other provision of law" clause, which would sweep in the prescriptive-authority professions that 33-1-120(d) deliberately excludes (physicians, among others) while the memo presents the idea as new. What the draft actually adds is a 30-day deadline.
- **Suggested PR:** Replace Section 2 with an amendment to 33-1-120 adding a 30-calendar-day decision deadline, decide expressly whether to keep the 33-1-120(d) exclusions, and rewrite the memo, table, and context accordingly.

### 3. Zero-cost transfers conflict with the fair-market-value rule for state property

- **Severity:** substantive
- **Where:** Bill III, Section 1 (9-2-3204.1 as renumbered); context bullet on lending of credit; executive order para. 2
- **Problem:** W.S. 9-2-3204(b)(viii) provides that state property "shall [not] be disposed of at less than fair market value", that sales be public, and that proceeds return to the purchasing fund, with one exception: for the first thirty days personal property may be made available through the state surplus property warehouse to entities qualifying under federal surplus property guidelines (https://wyoleg.gov/statutes/compress/title09.pdf). The context section describes "intergovernmental property transfer provisions" in the statute that would allow free transfers; that overstates what the text says, and the executive order cannot direct zero-cost transfers contrary to the statute. Tribal education programs and "Wind River Tribal College" are not state or local public bodies, so the Wyo. Const. art. 16, § 6 analysis for those transfers needs to be made separately.
- **Suggested PR:** Add "Notwithstanding W.S. 9-2-3204(b)(viii)" to the new section (or draft it as an amendment to that paragraph), reword executive order para. 2 to operate within the thirty-day surplus warehouse window, and revise the context bullet.

### 4. Facility retrofit exemption is unbounded

- **Severity:** minor
- **Where:** Bill III, Section 2 (9-2-2908)
- **Problem:** The exemption from "supplementary state administrative and environmental reviews" names no review and could be read to reach Department of Fire Prevention and Electrical Safety plan review and electrical inspection, which Bill I expressly preserves. It also purports to cover "tribal facilities", over which state review jurisdiction is limited in any case.
- **Suggested PR:** Name the reviews intended and add a saving clause for Title 35, chapter 9, or delete the section.

### 5. Permit shot-clock: relationship to the Administrative Procedure Act

- **Severity:** minor
- **Where:** Bill I, Section 1 (16-3-116)
- **Problem:** 16-3-116 is unused (the Act ends at 16-3-115). The existing licence provision, 16-3-113 ("License hearings"), is not referenced, and the draft says "sixty (60) business days" while the memo, table, and executive order say "60-day".
- **Suggested PR:** Cross-reference 16-3-113 and use one time period throughout.

### 6. 2027 is a general session; routing of licensing provisions

- **Severity:** minor
- **Where:** Legislative Strategy and Committee Roadmap
- **Problem:** The roadmap does not mention interim-committee sponsorship deadlines or that non-committee bills need individual sponsors. Committee names were not checked against the Legislature's site in this pass.
- **Suggested PR:** Add one sentence on the 2027 general session calendar once published, and confirm committee names.

## Verified

- W.S. 16-3-101 through 16-3-115 is the Wyoming Administrative Procedure Act and 16-3-116 does not exist - confirmed. Source: https://wyoleg.gov/statutes/compress/title16.pdf
- W.S. 35-2-901 et seq. is the health care facility licensing act - confirmed. Source: https://wyoleg.gov/statutes/compress/title35.pdf
- W.S. 9-2-2901 et seq. is the Department of Enterprise Technology Services article; 9-2-2907 is repealed and 9-2-2908 does not exist - confirmed. Source: https://wyoleg.gov/statutes/compress/title09.pdf
- The Legislative Service Office prepares fiscal notes (W.S. 28-8-105(d)) - confirmed. Source: https://wyoleg.gov/statutes/compress/title28.pdf
- Title 42, chapter 4 is the medical assistance chapter - confirmed. Source: https://wyoleg.gov/statutes/compress/title42.pdf
- Universal licensure statute W.S. 33-1-120 enacted by 2021 SF 18 - confirmed. Source: https://www.wyoleg.gov/2021/Enroll/SF0018.pdf (search result) and https://wyoleg.gov/statutes/compress/title33.pdf

## Not verified

- Wyo. Const. art. 16, §§ 1, 2, and 6, art. 15, § 19, art. 4, §§ 1 and 8 - believed correctly cited; text not opened.
- Title 35, chapter 11 (Environmental Quality Act), Title 30, chapter 5 (oil and gas), Title 41 (water), Title 11 (agriculture), Title 35, chapter 9 (fire protection), and Title 33, chapter 26 (Medical Practice Act) - not individually opened.
- "Healthcare Licensing and Surveys Division" and "Division of Healthcare Financing" as current Department of Health unit names.
- "8 community college districts" and the status and accreditation of "Wind River Tribal College".
- "68th"/"69th" Legislature ordinals; 40-day general and 20-day budget session lengths.
- Senate and House committee names (Minerals, Business & Economic Development; Labor, Health & Social Services; Appropriations).
- The statement that Wyoming repealed certificate of need "in the late 1980s"; W.S. 35-2-906 ("Construction and expansion of facilities") was not read and may contain residual construction controls.
- Governor's office address in the memo.
