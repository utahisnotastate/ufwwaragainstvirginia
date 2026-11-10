# Texas: validation notes

Checked: 2026-11-10 · File: [legislation/texas.md](../legislation/texas.md)

## Corrections applied

- **Whole file (session label and dates)**: "89th R.S." / "89th Texas Legislature" with September 1, 2026 effective dates -> 90th Legislature, Regular Session (convening January 2027) and September 1, 2027. The Legislature meets in regular session only in odd-numbered years; the 89th met in 2025. Source: https://capitol.texas.gov/tlodocs/891/fiscalnotes/pdf/SB00009I.pdf (89th session documents dated 2025)
- **Executive order**: "EXECUTIVE ORDER GA 26-XX" -> "EXECUTIVE ORDER NO. __" (the "GA" prefix is a sitting officeholder's initials); signing date "1st day of November, 2026" -> blanks.
- **Context (facility chapters)**: said HHSC regulates "specialized outpatient clinics" under Health & Safety Code "Chapters 241, 243, and 245" -> Chapters 241 and 243 only. Chapter 245 is "Abortion Facilities". Source: https://texas.public.law/statutes/tex._health_and_safety_code_title_4_subtitle_b_chapter_245
- **Context, fiscal analysis, strategy (local mandates)**: said Chapter 320, Government Code, requires an LBB local impact statement -> Chapter 320 ("Unfunded Mandates on Political Subdivisions") defines mandates; LBB fiscal notes, including the local-government section, come from Chapter 314. Sources: https://texas.public.law/statutes/tex._gov't_code_section_320.001, https://www.lbb.texas.gov/Fiscal_Notes/Fiscal%20Note%20Overview.pdf
- **Fiscal analysis (debt cite)**: "Tex. Const. art. III, § 49a" for state debt limits -> "art. III, §§ 49, 49a" (§ 49a is the Comptroller's pay-as-you-go certification; § 49 is the state debt provision).
- **Bill III caption**: "Texas Sovereign Technical Education and Municipal Hardware Redistribution Program" -> "Texas Technical Education and Municipal Hardware Redistribution Program", matching the section heading.
- **Editorial**: removed the named TSTC chancellor; "Clean Air Act" -> "Texas Clean Air Act"; softened "broad conservative-led support", "Texas economic miracle", "engineered to clear ... without ... debate", "strictly isolates", "Preempts ... litigation", "ensuring zero interference", and the floor-strategy language; "Determination" in the fiscal analysis -> "Analysis".

## Open issues (suggested pull requests)

### 1. Bill I § 1 uses an occupied section number and duplicates Chapter 2005

- **Severity:** blocking
- **Where:** Bill I § 1 (new Gov't Code § 2001.059); section table
- **Problem:** Section 2001.059 already exists ("Transcript"); Subchapter C runs 2001.051-2001.062 with no gap at .059. Separately, Chapter 2005 ("Miscellaneous Provisions Relating to State Licenses and Permits") already requires permitting agencies to adopt rules setting periods for acknowledging and deciding applications (§ 2005.003), with good-cause exceptions and a complaint procedure (§§ 2005.004-2005.006). The draft does not mention it. Sources: https://texas.public.law/statutes/tex._gov't_code_title_10_subtitle_a_chapter_2001, https://texas.public.law/statutes/tex._gov't_code_section_2005.003
- **Suggested PR:** Move the deemed-approval rule into Chapter 2005, Subchapter A (for example as new § 2005.008, after confirming the number is free), align its exclusions with § 2005.002, and rewrite the memo and table to say the bill adds a default period and a consequence to existing law.

### 2. Bill I § 2 uses an occupied section number in the wrong chapter

- **Severity:** blocking
- **Where:** Bill I § 2 (new Occ. Code § 51.059); section table
- **Problem:** Section 51.059 already exists ("Meetings"), and Chapter 51 is the Texas Department of Licensing and Regulation's own chapter, not a general provision reaching every licensing authority "governed under this code". Chapter 51 also already has § 51.4041 ("Alternative Qualifications for License"). Source: https://texas.public.law/statutes/tex._occ._code_title_2_chapter_51
- **Suggested PR:** Place the section in a cross-agency chapter of Title 2 (a new chapter, or alongside the military recognition provisions in Chapter 55) with an unoccupied number, and say how it interacts with § 51.4041 and Chapter 55. If the intent is TDLR-only, say so and renumber within Chapter 51.

### 3. Bill III targets a subchapter with no current sections and overlaps § 2175.905

- **Severity:** blocking
- **Where:** Bill III § 1 (new Gov't Code § 2175.129 in "Subchapter C")
- **Problem:** The current chapter has no sections numbered 2175.121-2175.134; disposition of state surplus is now §§ 2175.181-2175.193, under which state agencies get first priority during a 10-business-day posting window (§ 2175.184). More importantly, § 2175.905 ("Disposition of Data Processing Equipment") already requires state agencies and higher-education institutions to transfer surplus data processing equipment, without charge, to a school district or open-enrollment charter school, an assistance organization the district specifies, or the Texas Department of Criminal Justice. Institutions of higher education are also generally excepted from the chapter by § 2175.304. Sources: https://texas.public.law/statutes/tex._gov't_code_title_10_subtitle_d_chapter_2175, https://texas.public.law/statutes/tex._gov't_code_section_2175.905, https://texas.public.law/statutes/tex._gov't_code_section_2175.184
- **Suggested PR:** Redraft Bill III as an amendment to § 2175.905 that adds TSTC, public junior colleges, and the named universities as eligible recipients and sets the priority order (keeping or expressly changing the TDCJ and school-district entitlement), and reconcile it with §§ 2175.184 and 2175.304. Update the context, memo, and table, which currently describe this as new policy.

### 4. Bill II § 1 exempts clinics from licensing that does not apply to them

- **Severity:** substantive
- **Where:** Bill II § 1 (new Health & Safety Code § 243.0041); context bullet 2; executive order item 3
- **Problem:** Texas has no CON program, and Chapter 243 licenses only ambulatory surgical centers; § 243.004 already exempts the office or clinic of a licensed physician, dentist, or podiatrist, and licensed hospitals. Operating a screening device does not make an FQHC or rural health clinic an ambulatory surgical center. The section also purports to waive "clinical laboratory certification", which in Texas is federal CLIA certification that state law cannot waive. Sources: https://texas.public.law/statutes/tex._health_and_safety_code_title_4_subtitle_b_chapter_243, https://texas.public.law/statutes/tex._health_and_safety_code_section_243.004
- **Suggested PR:** Drop § 1 (and executive order item 3), or reduce it to a declaratory sentence without the laboratory clause, and present Bill II as a Medicaid-coverage bill. Retitle the bill and the "Post-CON" context bullet accordingly.

### 5. Medicaid section placement after the 2023-2025 recodification

- **Severity:** minor
- **Where:** Bill II § 2 (new Hum. Res. Code § 32.0285)
- **Problem:** Whether § 32.0285 is unoccupied could not be confirmed, and many Medicaid provisions have been moved from the Human Resources Code to the Government Code in the recent nonsubstantive recodification of health and human services law.
- **Suggested PR:** Confirm against https://statutes.capitol.texas.gov that the number is free and that Subchapter B of Chapter 32 is still the right home; otherwise move the section to the corresponding Government Code chapter.

### 6. Committee routing reflects pre-2025 House committees

- **Severity:** minor
- **Where:** Strategy section
- **Problem:** House committee jurisdiction is set by rules adopted at the start of each Legislature; the names and jurisdictions for the 90th Legislature are not yet known, and licensing bills have not always gone to State Affairs.
- **Suggested PR:** Recheck the routing against the House and Senate rules adopted in January 2027.

## Verified

- Gov't Code Chapter 2001, Subchapter C section list (2001.051-2001.062); § 2001.054 "Licenses" - confirmed. Source: https://texas.public.law/statutes/tex._gov't_code_title_10_subtitle_a_chapter_2001
- Gov't Code Chapter 2175 section list; no existing § 2175.129 - confirmed. Source: https://texas.public.law/statutes/tex._gov't_code_title_10_subtitle_d_chapter_2175
- Health & Safety Code Chapter 243 "Ambulatory Surgical Centers"; § 243.004 "Exemptions from Licensing Requirement"; no existing § 243.0041 - confirmed. Source: https://texas.public.law/statutes/tex._health_and_safety_code_title_4_subtitle_b_chapter_243
- Occ. Code Title 2 "General Provisions Relating to Licensing"; Chapter 51 "Texas Department of Licensing and Regulation" - confirmed. Source: https://texas.public.law/statutes/tex._occ._code_title_2_chapter_51
- Gov't Code Chapter 320 "Unfunded Mandates on Political Subdivisions" - confirmed. Source: https://texas.public.law/statutes/tex._gov't_code_section_320.001

## Not verified

- Tex. Const. art. III, §§ 39, 49, 49a; art. VIII, §§ 22, 24-a; art. IV, § 1 - not fetched (the official statutes site now requires JavaScript); descriptions in the draft match general knowledge only.
- 1985 as the year the Texas CON program ended - not fetched.
- Which agency is "the commission" in Chapter 2175 (the draft says Texas Facilities Commission) and Chapter 2054 as the Department of Information Resources chapter - not fetched.
- TCEQ under the Water Code and Health & Safety Code Chapter 382; Railroad Commission under Natural Resources Code Title 3; State Fire Marshal's Office within the Texas Department of Insurance; Occupations Code Title 3, Subtitle B as the physician subtitle - not individually fetched.
- "11 campuses" of the Texas State Technical College System; association names; calendar names (Local and Uncontested; Local and Consent) - not checked against primary sources.
- Whether Texas has any general out-of-state license recognition statute beyond § 51.4041 and Chapter 55 - not determined.
