# Oregon: validation notes

Checked: 2026-11-10 · File: [legislation/oregon.md](../legislation/oregon.md)

## Corrections applied

- **All bill headings, fiscal analysis**: "83rd / 84th OREGON LEGISLATIVE ASSEMBLY--2026/2027 Regular Session" -> "84th OREGON LEGISLATIVE ASSEMBLY--2027 Regular Session" (the 2025 regular session was the 83rd; the 2026 short session is over).
- **Context, fiscal analysis (local mandate cite)**: "ORS 173.029" -> "ORS 173.025". ORS 173.029 covers statements for legislation creating crimes or changing sentencing; ORS 173.025 is "fiscal impact and revenue impact statements for legislation affecting state or local governments". The description of Or. Const. art. XI, § 15 was also softened from "the state cannot mandate" to the section's actual effect (local governments need not comply absent funding, with exceptions). Source: https://www.oregonlegislature.gov/bills_laws/ors/ors173.html
- **Context (CON bullet)**: claim that OHA enforces "strict Certificate of Need rules for specialized health services and inpatient capital expenditures under ORS 442.315 et seq." -> accurate scope: new hospitals and new skilled nursing or intermediate care services or facilities (ORS 442.315) and facilities of new HMOs (ORS 442.325). Reference to a safe harbor "under ORS 442.325 and ORS 441.026" -> "in ORS Chapter 442" (ORS 441.026 is "Licensing of extended stay centers" and no bill touches it). Sources: https://www.oregonlegislature.gov/bills_laws/ors/ors442.html and https://www.oregonlegislature.gov/bills_laws/ors/ors441.html
- **Context, memo, Bill I § 1(3)(e), executive order**: "Office of State Fire Marshal" -> "Department of the State Fire Marshal" (the name used throughout current ORS chapter 476). Source: https://www.oregonlegislature.gov/bills_laws/ors/ors476.html
- **Strategy (House routing)**: "House Committee on Business and Labor" -> "House Committee on Labor and Workplace Standards" (no House Business and Labor committee in the 2025 session list). Source: https://olis.oregonlegislature.gov/liz/2025R1/Committees/list/
- **Strategy**: "Oregon Association of Hospitals and Health Systems (OAHHS)" -> "Hospital Association of Oregon" (renamed). Source: https://oregonhospitals.org/
- **Executive order**: "EXECUTIVE ORDER NO. 26-XX" and "this 2nd day of November, 2026" -> blanks.
- **Structure**: headings repaired to the standard order and numbering ("### bill II", "### bill III", "## SECTION IV: SECTION-by-SECTION ...", unnumbered sections 6 and 7, duplicate "4."); "OREGON Revised Statutes Format" -> "Oregon Revised Statutes Format"; ten stray private-use Unicode characters (conversion residue) removed from headings and code blocks.
- **Context**: statement that any General Fund measure "triggers an immediate adverse fiscal impact statement" -> neutral description of LFO's role; debt-limit parenthetical generalized (exceptions were not individually checked).
- **Tone**: "engineered to clear ... without procedural delays or contested floor debate", "your administration's core governing priorities", "sovereign tribal" used as a modifier, "Preempts land use and environmental litigation", "aligns with the Oregon Medical Association", "sponsored by the Senate and House Majority Floor Leaders", and "Consent Calendars ... without recorded division" replaced with measured wording.

## Open issues (suggested pull requests)

### 1. Bills overwrite three unrelated existing statutes

- **Severity:** blocking
- **Where:** Bill I § 1 ("ORS 183.457 is added"), Bill I § 2 ("ORS 670.380 is amended to read"), Bill II § 1 ("ORS 442.325 is amended to read")
- **Problem:** All three section numbers are occupied by unrelated law. ORS 183.457 governs representation of persons other than agencies in contested cases. ORS 670.380 authorizes reciprocal licensing agreements for building trades. ORS 442.325 requires a certificate of need for health care facilities of new health maintenance organizations and exempts certain HMO activities. As drafted, "is amended to read" would replace the existing text of 670.380 and 442.325 entirely. In addition, Oregon bills do not assign ORS numbers to new law; Legislative Counsel does that after enactment. The relating clauses also list amendments (ORS 183.310, 442.315) that the bodies do not make. Sources: https://www.oregonlegislature.gov/bills_laws/ors/ors183.html, https://www.oregonlegislature.gov/bills_laws/ors/ors670.html, https://www.oregonlegislature.gov/bills_laws/ors/ors442.html
- **Suggested PR:** Redraft each new provision in Oregon form ("SECTION 1. Section 2 of this 2027 Act is added to and made a part of ORS chapter 183." / "SECTION 2. (1) As used in this section ..."), remove the invented ORS numbers from the bills, memo, table and Bill II § 2 cross-reference, and make each relating clause match the sections actually amended.

### 2. The certificate of need exemption has nothing to exempt

- **Severity:** substantive
- **Where:** Bill II § 1; memo pillar 2; section table; executive order paragraph 3
- **Problem:** Oregon's CON requirement applies only to "any new hospital or new skilled nursing or intermediate care service or facility" (ORS 442.315(1)) and HMO facilities (ORS 442.325). Chapter 442 has no CON trigger for "major medical equipment", "new institutional health service" or capital expenditures, the terms the draft exempts from. A clinic acquiring a screening device needs no CON today. Source: https://www.oregonlegislature.gov/bills_laws/ors/ors442.html
- **Suggested PR:** Drop the CON section and retitle the bill around the Oregon Health Plan coverage provision, or, if a clarification is still wanted, state it as a one-sentence rule of construction and say plainly in the memo that it restates existing law. Remove executive order paragraph 3 or recast it as general guidance.

### 3. Existing permit-processing statutes are not addressed

- **Severity:** substantive
- **Where:** Bill I § 1; context bullet 4
- **Problem:** ORS 183.700 and 183.702 already regulate how listed agencies (including DEQ, Department of State Lands, Water Resources, Agriculture, Fish and Wildlife, Transportation) evaluate permit applications and document decisions. The draft's exclusions overlap these lists but do not mention them, and the Department of State Lands (removal-fill) and Building Codes Division are not excluded. The Department of the State Fire Marshal is cited for "plan examinations and life-safety building inspections"; whether building plan review sits with that department or with the building codes agency was not confirmed. Source: https://www.oregonlegislature.gov/bills_laws/ors/ors183.html
- **Suggested PR:** Cross-reference ORS 183.700 to 183.702, decide expressly whether permits listed there are in or out of the deemed-approval rule, and cite the building code chapter for plan review.

### 4. Surplus computers already go to school districts free of charge

- **Severity:** substantive
- **Where:** Bill III § 1; executive order paragraph 2
- **Problem:** ORS 279A.280(1)(a)(B) already lets the Oregon Department of Administrative Services transfer surplus computers and related hardware to common, union high school and education service districts with no fee, and (1)(a)(A) lets it transfer surplus property to "donees" with preference, with or without consideration. The draft adds unnumbered subsections with a different, mandatory priority order and does not reconcile them; it also names an internal division ("Enterprise Goods and Services") that the statute does not. Source: https://www.oregonlegislature.gov/bills_laws/ors/ors279A.html
- **Suggested PR:** Amend ORS 279A.280(1)(a)(B) directly to add community colleges and public universities and the sanitization requirement, refer to "the Oregon Department of Administrative Services" only, and set out the full amended section as Oregon form requires.

### 5. Licensing reciprocity: existing law and scope

- **Severity:** substantive
- **Where:** Bill I § 2
- **Problem:** ORS 670.400 already requires professional licensing boards to issue temporary authorizations to military spouses, and ORS 670.380 (which the draft would overwrite) is the existing reciprocity authority for building trades. The draft's reference to "the Health Licensing Office established under ORS 676.568" was not confirmed (ORS 676.560 to 676.625 is the Health Licensing Office series; 676.568 is one section within it). Source: https://www.oregonlegislature.gov/bills_laws/ors/ors670.html
- **Suggested PR:** Draft the reciprocity rule as new law in ORS chapter 670 next to ORS 670.400, keep ORS 670.380 intact, and correct the Health Licensing Office citation.

### 6. Emergency clauses

- **Severity:** minor
- **Where:** Final section of each bill
- **Problem:** All three bills declare an emergency and take effect on passage, which gives agencies no lead time to implement a 60-day deemed-approval rule or a new reimbursement methodology.
- **Suggested PR:** Replace with an operative date (for example January 1, 2028) or rely on the default effective date.

## Verified

- ORS 442.315 (certificate of need) scope and ORS 442.325 content - confirmed. Source: https://www.oregonlegislature.gov/bills_laws/ors/ors442.html
- ORS 279A.280 is "Disposal of surplus property; costs of disposal", administered by the Oregon Department of Administrative Services - confirmed. Source: https://www.oregonlegislature.gov/bills_laws/ors/ors279A.html
- ORS 276A.206 exists ("Oversight of state information and telecommunications technology by State Chief Information Officer") - confirmed. Source: https://www.oregonlegislature.gov/bills_laws/ors/ors276A.html
- ORS 676.560 to 676.625 is the Health Licensing Office series - confirmed. Source: https://www.oregonlegislature.gov/bills_laws/ors/ors676.html
- Senate Committees on "Labor and Business" and "Health Care"; House Committee on "Behavioral Health and Health Care"; Joint Committee on Ways and Means (2025 regular session) - confirmed. Source: https://olis.oregonlegislature.gov/liz/2025R1/Committees/list/

## Not verified

- Or. Const. art. IX, § 2; art. XI, § 7 (\$50,000 debt limit); art. XI, § 15 (Measure 30, 1996); art. V, § 1 - believed correct; constitutional text not fetched.
- Session length limits (160 days odd years, 35 days even years).
- ORS 414.065 as the right section for a coverage/reimbursement mandate; ORS 352.002 (list of public universities); ORS chapters 341, 350, 468/468A/468B, 197, 536/537, 677, 701; ORS 527.610 to 527.770 - not fetched.
- "Enterprise Goods and Services" and "Enterprise Information Services" as current DAS unit names; the count of 17 community colleges.
- The FQHC and tribal health program names listed in the context section; association names other than the Hospital Association of Oregon.
- Whether Oregon executive orders are attested by the Secretary of State; committee names for the 2027 session (not yet organized).
