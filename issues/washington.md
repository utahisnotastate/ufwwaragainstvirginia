# Washington: validation notes

Checked: 2026-11-10 · File: [legislation/washington.md](../legislation/washington.md)

## Corrections applied

- **All three bills, heading; fiscal analysis subtitle**: "69th Legislature / 2026 Regular Session" -> "70th Legislature / 2027 Regular Session". The 69th Legislature covered 2025-2026; the next regular session is the 105-day session beginning the second Monday of January 2027. Source: https://ballotpedia.org/Washington_Legislature
- **All three bills, effective-date section**: "July 1, 2026" -> "January 1, 2028". A bill without an emergency clause cannot take effect until ninety days after adjournment (Wash. Const. art. II, § 41), which for a 105-day 2027 session falls in late July 2027, so "July 1, 2027" would not work without an emergency clause; see open issue 6. Source: https://lawfilesext.leg.wa.gov/Law/Constitution/Articles/Article%20%202/Article%20%202.41.htm
- **Bill II, Sec. 1 amendatory line**: "RCW 70.38.111 and 2021 c 273 s 2" -> "RCW 70.38.111 and 2025 c 144 s 1" (the most recent session law amending the section). Source: https://app.leg.wa.gov/RCW/default.aspx?cite=70.38.111
- **Bill II, Sec. 1 and Sec. 2 cross-reference; table**: new subsection "(12)" -> "(16)". RCW 70.38.111 already has subsections (1) through (15). Source: https://app.leg.wa.gov/RCW/default.aspx?cite=70.38.111
- **Bill II, Sec. 1**: removed an invented "subsection (1)" ("The department shall not accept for review any letter of intent ...") that is not the text of RCW 70.38.111(1), and replaced it with a bracketed placeholder for the existing subsections (1) through (15). The real subsection (1) begins "The department shall not require a certificate of need for the offering of an inpatient tertiary health service by:". Source: https://app.leg.wa.gov/RCW/default.aspx?cite=70.38.111
- **Bill II, title**: "amending RCW 70.38.105 and 70.38.111" -> "amending RCW 70.38.111". No section of the bill amends RCW 70.38.105.
- **Bill III, Sec. 1 amendatory line**: "RCW 43.19.1919 and 2015 c 225 s 66" -> "RCW 43.19.1919 and 2015 c 79 s 12". Source: https://app.leg.wa.gov/RCW/default.aspx?cite=43.19.1919
- **Bill III, Sec. 1 and Sec. 2; table**: the draft's new text was numbered (1) through (3), which would have overwritten the existing subsections (1) and (2) of RCW 43.19.1919 (the general surplus sale rules and the vessel provisions). Renumbered the new text as (3) through (5), fixed the internal cross-references ("subsection (4)(c)", "RCW 43.19.1919(4)"), and added a bracketed placeholder for existing subsections (1) and (2). Source: https://app.leg.wa.gov/RCW/default.aspx?cite=43.19.1919
- **Context, memo, bills, executive order**: "Consolidated Technology Services (WaTech)" / "consolidated technology services agency" -> "Washington Technology Solutions (WaTech)" / "Washington technology solutions". Chapter 43.105 RCW is now titled "Washington Technology Solutions" (formerly Consolidated Technology Services Agency). Source: https://app.leg.wa.gov/RCW/default.aspx?cite=43.105
- **Section-by-section table**: removed invented codification numbers "RCW 34.05.065", "18.235.095", "74.09.497", and "43.21C.0385". Washington bills add "a new section to chapter X"; the Code Reviser assigns the number after enactment. The table now says "New section in chapter ... RCW".
- **Strategy section**: "Senate State Government & Elections Committee" -> "Senate State Government, Tribal Affairs & Elections Committee". Source: https://leg.wa.gov/about-the-legislature/committees/
- **Context (budget bullet)**: debt limit described as a "statutory percentage" -> a constitutional percentage of general state revenues (the limit is set in Wash. Const. art. VIII, § 1 itself).
- **Executive order**: number "26-XX" -> "[NUMBER]"; signing date blanked; "authorized and encouraged under" -> "authorized under".
- **Section-by-section table, Bill I Sec. 2**: "identical accreditation standards" -> "substantially equivalent licensing standards", to match the bill text.
- **Tone (context, memo, table, strategy)**: removed "minimal legislative friction", "engineered to clear both ... without procedural resistance or contested floor debate", "complies fully", "align with the Washington State Hospital Association", "sovereign tribal communities" (buzzword use), "Precludes bureaucratic delays", and the request for "Consent Calendars ... without recorded division or contested debate"; restored nested bullets in the strategy section.

## Open issues (suggested pull requests)

### 1. Amendatory sections do not set out the existing statute

- **Severity:** blocking
- **Where:** Bill II, Sec. 1 (RCW 70.38.111); Bill III, Sec. 1 (RCW 43.19.1919)
- **Problem:** A Washington section "amended to read as follows" must reproduce the whole existing section, with additions underlined and deletions struck. RCW 70.38.111 has fifteen long subsections and RCW 43.19.1919 has two (https://app.leg.wa.gov/RCW/default.aspx?cite=70.38.111 , https://app.leg.wa.gov/RCW/default.aspx?cite=43.19.1919). The draft now carries bracketed placeholders where that text must go; as it stands neither bill is fileable.
- **Suggested PR:** Either paste the current text of both sections in full ahead of the new subsections, or (simpler and safer) convert both to "NEW SECTION. A new section is added to chapter 70.38 RCW" and "... to chapter 43.19 RCW", and change the bill titles and cross-references to match.

### 2. Washington's certificate of need law does not reach the devices or clinics in Bill II

- **Severity:** substantive
- **Where:** Bill II, Sec. 1; context bullet on CON; memo pillar 2; executive order para. 3
- **Problem:** RCW 70.38.105(4) requires a certificate only for: a new health care facility; sale, purchase, or lease of a hospital; specified nursing home capital expenditures; bed capacity changes; new tertiary health services; and added dialysis stations (https://app.leg.wa.gov/RCW/default.aspx?cite=70.38.105). There is no general trigger for medical equipment purchases or for capital expenditures by clinics, and the context section's reference to "capital expenditures" being regulated is accurate only for nursing homes. A point-of-care screening device in a federally qualified health center, rural health clinic, tribal clinic, or local health jurisdiction would not need a certificate today. The phrase "new institutional health service" in the context bullet is not a term found in the fetched text of RCW 70.38.105.
- **Suggested PR:** Delete Sec. 1 and rewrite the context and memo to say CON is not a barrier, or recast Sec. 1 as an express clarification "for the avoidance of doubt". Whether federally qualified health centers or rural health clinics fall within the definition of "health care facility" in RCW 70.38.025 should be checked and cited in either case.

### 3. Bill I, Sec. 2 is in a chapter that does not cover health professions, and overlaps RCW 18.130.077

- **Severity:** substantive
- **Where:** Bill I, Sec. 2 (new section in chapter 18.235 RCW); memo pillar 1; table row "Bill I: Sec. 2"
- **Problem:** Chapter 18.235 RCW applies only to the business professions listed in RCW 18.235.020 (Department of Licensing programs and six boards) and "does not apply to any business or profession not licensed under the chapters specified in this section" (https://app.leg.wa.gov/RCW/default.aspx?cite=18.235.020). Health professions are under chapter 18.130 RCW, so the draft's reference to the Washington Medical Commission and the table's reference to the Department of Health do not fit. For health professions, RCW 18.130.077 already requires disciplining authorities to waive education, training, experience, and examination requirements for applicants credentialed for at least two years in a state with substantially equivalent standards (https://app.leg.wa.gov/RCW/default.aspx?cite=18.130.077). Skilled construction trades (electricians, plumbers) are licensed by the Department of Labor and Industries under other titles and are not reached by either chapter.
- **Suggested PR:** Split Sec. 2 into (a) a new section in chapter 18.235 RCW for Department of Licensing professions and (b) an amendment to RCW 18.130.077 adding a 30-day decision deadline for health professions; decide expressly whether Labor and Industries trades are in scope. Update the memo and table accordingly.

### 4. Existing surplus law already offers excess property to state agencies and educational institutions first

- **Severity:** minor
- **Where:** Bill III, Sec. 1; context bullets on Article VIII and on surplus compute
- **Problem:** RCW 43.19.1919(1)(c) already requires excess property to be offered first to other state agencies, "including educational institutions", and (1)(d) carves out federally funded property; sale proceeds return to the fund that bought the property (https://app.leg.wa.gov/RCW/default.aspx?cite=43.19.1919). The draft adds a zero-cost rule and extends priority to school districts, tribal colleges, and local governments, but does not address the proceeds rule or the fair-market-value rule implied by (1)(e) (only assets under \$500 may move between agencies without charge). Northwest Indian College is a tribally chartered institution, not a state or local public body, so reliance on chapter 39.33 RCW and the Article VIII analysis for that transfer needs its own explanation.
- **Suggested PR:** Add language reconciling the new subsections with (1) and (1)(e), and add a sentence to the context section on the legal basis for transfers to tribal institutions.

### 5. Existing permit-timeline statutes are not acknowledged

- **Severity:** minor
- **Where:** Bill I, Sec. 1; context section
- **Problem:** Washington already has statutory permit timelines for local project permits (chapter 36.70B RCW, amended in 2023) and state permit-timeliness reporting through the Office for Regulatory Innovation and Assistance. These were not opened in this pass, but the draft presents the shot-clock as if no timeline law exists. The bill also says "sixty business days" while the memo, table, and executive order say "60-day".
- **Suggested PR:** Add a short paragraph to the context section describing existing timeline law and how the new section differs; use one time period throughout.

### 6. Effective date

- **Severity:** minor
- **Where:** Sec. 3 or Sec. 4 of each bill
- **Problem:** The date was moved to January 1, 2028 because a July 1, 2027 date would precede the ninety-day referendum period unless the bill carried an emergency clause (https://lawfilesext.leg.wa.gov/Law/Constitution/Articles/Article%20%202/Article%20%202.41.htm). Contributors may prefer the default (ninety days after adjournment).
- **Suggested PR:** Either delete the effective-date sections and the words "and providing an effective date" from the titles, or keep January 1, 2028.

### 7. Committee routing for licensing

- **Severity:** minor
- **Where:** Legislative Strategy and Committee Roadmap
- **Problem:** Professional licensing bills are commonly heard in House Consumer Protection & Business and Senate Labor & Commerce (both exist: https://leg.wa.gov/about-the-legislature/committees/), not only the state government committees.
- **Suggested PR:** Add those two committees as possible referrals for Bill I, Sec. 2.

### 8. Executive order para. 3

- **Severity:** minor
- **Where:** Companion Executive Order, para. 3
- **Problem:** The Governor cannot create a CON exemption by guidance; because the law does not reach these devices (open issue 2), any guidance would only restate existing law.
- **Suggested PR:** Reword to ask the Department of Health to publish an interpretive statement confirming the current scope of RCW 70.38.105.

## Verified

- RCW 70.38.105 (when a certificate of need is required) and RCW 70.38.111 ("Certificates of need - Exemptions") - confirmed. Sources: https://app.leg.wa.gov/RCW/default.aspx?cite=70.38.105 , https://app.leg.wa.gov/RCW/default.aspx?cite=70.38.111
- RCW 43.19.1919 is the Department of Enterprise Services surplus personal property section - confirmed. Source: https://app.leg.wa.gov/RCW/default.aspx?cite=43.19.1919
- Chapter 43.105 RCW is the WaTech chapter - confirmed (under its current name). Source: https://app.leg.wa.gov/RCW/default.aspx?cite=43.105
- Chapter 18.235 RCW is the Uniform Regulation of Business and Professions Act - confirmed (scope limited as in open issue 3). Source: https://app.leg.wa.gov/RCW/default.aspx?cite=18.235.020
- House State Government & Tribal Relations, House Health Care & Wellness, House Appropriations, Senate Health & Long-Term Care, and Senate Ways & Means committees exist - confirmed for 2025-2026. Source: https://leg.wa.gov/about-the-legislature/committees/
- Regular sessions are 105 days in odd-numbered years and 60 days in even-numbered years - confirmed via secondary source. Source: https://ballotpedia.org/Washington_Legislature
- Ninety-day rule for laws subject to referendum (Wash. Const. art. II, § 41) - confirmed. Source: https://lawfilesext.leg.wa.gov/Law/Constitution/Articles/Article%20%202/Article%20%202.41.htm

## Not verified

- Wash. Const. art. VIII, §§ 1, 5, and 7 and art. III, § 5 - believed correctly described (as corrected) but the constitutional text was not opened.
- RCW 43.88.055 (four-year balanced budget), chapter 43.132 RCW and RCW 43.132.020 (local government fiscal notes), chapter 39.33 RCW and RCW 39.33.010, chapter 74.09 RCW, chapters 19.27, 43.44, 43.21C, 76.09, 77.55, and 90.58 RCW, and chapter 18.71 RCW - believed correct, not individually opened.
- "34 colleges across 30 districts" for the State Board for Community and Technical Colleges - not opened.
- Whether any current statute or Department of Enterprise Services program already directs surplus state computers to schools - RCW 43.19.1919 itself does not; RCW 28A.335.180 concerns school districts' own surplus.
- The fiscal analysis attributes fiscal notes to "OFM / LEAP Committee"; OFM coordinates fiscal notes, but LEAP's role was not checked.
- Committee names and jurisdictions for the 2027 session.
- The Governor's office address in the memo.
