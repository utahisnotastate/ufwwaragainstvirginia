# Arizona: validation notes

Checked: 2026-11-10 · File: [legislation/arizona.md](../legislation/arizona.md)

## Corrections applied

- **All three bill headings, memo, fiscal note**: "Fifty-seventh Legislature, Second Regular Session, 2026" -> "Fifty-eighth Legislature, First Regular Session, 2027". The Fifty-seventh Legislature's second regular session adjourned sine die on June 13, 2026; the next regular session is the first of the Fifty-eighth. Source: https://ballotpedia.org/2026_Arizona_legislative_session
- **Bills I and II, Sec. 3 (effective date)**: "from and after July 1, 2026" (already past) -> "from and after December 31, 2027" (a delayed effective date falling after the general effective date of a 2027 regular session). The sponsor may prefer to delete the section and rely on the general effective date.
- **Bill I, Sec. 2, memo and table**: new section "32-4304" -> "32-4305". Section 32-4304 already exists ("Occupational and professional licenses; websites; reporting; definition"). Source: https://www.azleg.gov/arsDetail/?title=32
- **Bill II, Sec. 1**: new paragraph "36-402(A)(11)" -> "36-402(A)(13)" everywhere (bill, cross-reference in new § 36-2930.12, table). Subsection A already has paragraphs 1 through 12. Source: https://www.azleg.gov/ars/36/00402.htm
- **Bill II, Sec. 1**: new subsections "B" and "C" -> "D" and "E"; § 36-402 already has subsections B and C. Section heading "Exemption" -> "Exemptions" and the quoted opening of subsection A conformed to current text. Source: https://www.azleg.gov/ars/36/00402.htm
- **Context and Bill II**: clinical laboratory licensure "Chapter 4.2" -> "Chapter 4.1". Title 36, Chapter 4.1 is "Clinical Laboratories" (§§ 36-451 to 36-479). Source: https://www.azleg.gov/arsDetail/?title=36
- **Context**: ADOA-ASET "under A.R.S. Title 41, Chapter 32" -> "under A.R.S. Title 18, Chapter 1". State IT statutes are in Title 18 (Information Technology), Chapter 1 (Government Information Technology); Title 41 currently has no Chapter 32. Sources: https://www.azleg.gov/arsDetail/?title=18 and https://www.azleg.gov/arsDetail/?title=41
- **Memo, table**: "60-day deemed approved" -> "60-business-day deemed conditionally approved", to match the bill text; "building upon A.R.S. § 41-1072" -> "§§ 41-1072 through 41-1079" (the whole of Article 7.1). Source: https://www.azleg.gov/arsDetail/?title=41
- **Table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent licensing standards" (matches the bill text).
- **Bill II definition**: removed "PHASE-CONJUGATE" from "CELLULAR PHASE-CONJUGATE IMAGING ANALYZERS" (editorial rule: not a real device class).
- **Executive order**: "2026-XX" and "1st day of November, 2026" -> "2027-XX" and a blank 2027 date.
- **Strategy**: removed "Governor's Floor Leaders" (not an Arizona institution), "Executive Leadership Proposal", and promises of passage "without recorded division or contested debate"; committee names restated in current short form with a note to confirm for the new Legislature.
- **Tone throughout**: removed "engineered to clear", "bypass the two-thirds supermajority hurdle", "certified \$0.00", "100% compliance", "Preempts ... litigation", "aligns with the Arizona Medical Association" (implied endorsement), "strictly".

## Open issues (suggested pull requests)

### 1. Bill III, Sec. 2 amends a chapter that does not exist

- **Severity:** blocking
- **Where:** Bill III title and Sec. 2 ("Title 41, chapter 32 ... adding section 41-3509"); memo "Statutory Targets"; table row for § 41-3509
- **Problem:** The current Title 41 index runs from Chapter 31 straight to Chapter 33; there is no Chapter 32. Section numbers 41-3501 to 41-3505 belong to Chapter 33 (Regulation of Nonhealth Professions and Occupations), so "41-3509" would land in an unrelated chapter. Arizona's government IT statutes are in Title 18, Chapter 1. Source: https://www.azleg.gov/arsDetail/?title=41 and https://www.azleg.gov/arsDetail/?title=18
- **Suggested PR:** Move the retrofit exemption either into Title 41, Chapter 23, Article 8 as § 41-2603.02 (next to the new program) or into Title 18, Chapter 1, Article 1 as a new section (e.g. § 18-107), and update the bill title, memo, and table. Also specify which "state administrative and environmental reviews" are waived; as drafted the exemption has no identifiable object. Arizona bills also name the article being amended.

### 2. Arizona already has universal license recognition (A.R.S. § 32-4302)

- **Severity:** substantive
- **Where:** Bill I, Sec. 2 (new § 32-4305); memo pillar 1; table
- **Problem:** A.R.S. § 32-4302 already requires boards to license out-of-state licensees who establish Arizona residence (and military spouses) on nine listed conditions, without a "substantially equivalent" test for residents. The draft section (a) duplicates it, (b) reintroduces a "substantially equivalent licensing standards" test that current law deliberately dropped for universal recognition, (c) overrides it with "notwithstanding any other law", and (d) omits the existing carve-outs in § 32-4302(E). The only new element is the 30-day deadline; § 32-4302 itself sets no deadline. Source: https://www.azleg.gov/ars/32/04302.htm
- **Suggested PR:** Replace Sec. 2 with an amendment to § 32-4302 adding a 30-day decision deadline after a complete application, and rewrite the memo and table to say the bill adds a deadline to existing universal recognition rather than creating reciprocity. Also fix the redundant phrase "this title or chapter 13 or 17 of this title".

### 3. Shot-clock overlaps the existing licensing time frame article

- **Severity:** substantive
- **Where:** Bill I, Sec. 1 (new § 41-1078.01); executive order item 1
- **Problem:** Title 41, Chapter 6, Article 7.1 already requires every agency to set administrative-completeness, substantive-review, and overall time frames by rule (§ 41-1073) and penalises a miss with a fee refund and a 2.5%-per-month penalty (§ 41-1077); it does not deem a license approved. The draft adds a flat 60-business-day clock without saying how it interacts with agency-specific time frames longer than 60 business days, with the § 41-1072 definitions ("license" already covers permits), or with the existing refund remedy. Sources: https://www.azleg.gov/arsDetail/?title=41 and https://www.azleg.gov/ars/41/01077.htm
- **Suggested PR:** Redraft as an amendment to § 41-1077 (adding conditional approval as a further consequence of missing the overall time frame set under § 41-1073), reuse the Article 7.1 definitions instead of the new "administrative permit" term, and describe the existing regime accurately in the memo.

### 4. Emergency clause requires the two-thirds vote the package says it avoids

- **Severity:** substantive
- **Where:** Bill III, Sec. 3; Context bullet on Proposition 108; fiscal note
- **Problem:** An emergency measure needs the affirmative vote of two-thirds of the members elected to each house (Ariz. Const. art. IV, pt. 1, § 1(3)). The package elsewhere stresses that no supermajority is needed. Bill III's clause also does not follow the Legislative Council's standard emergency wording. Source: https://ballotpedia.org/Article_4,_Arizona_Constitution
- **Suggested PR:** Delete the emergency clause from Bill III (general effective date) or acknowledge the two-thirds requirement in the memo and strategy sections and use the standard emergency-clause form.

### 5. The § 36-402 exemption may not do anything

- **Severity:** substantive
- **Where:** Bill II, Sec. 1; Context bullet 3; executive order item 3
- **Problem:** Arizona has no certificate-of-need program, and Chapter 4 licenses health care institutions, not individual pieces of equipment. § 36-402(A)(3) already exempts private offices and clinics of Title 32 licensees, and the sites named in the bill (FQHCs, rural health clinics, county clinics) that are licensed are licensed as institutions regardless of which screening devices they use. The draft does not identify any current ADHS requirement that adding a non-invasive screening device triggers. New subsection D also purports to waive clinical laboratory licensure under Chapter 4.1 from inside Chapter 4. Source: https://www.azleg.gov/ars/36/00402.htm
- **Suggested PR:** Identify the specific ADHS rule or licensure trigger the bill is meant to remove (or drop Sec. 1 and keep only the AHCCCS section); if a laboratory exemption is intended, amend Chapter 4.1 directly. Revise executive order item 3, since guidance cannot create a statutory exemption.

### 6. Existing surplus-property statutes are not cross-referenced

- **Severity:** minor
- **Where:** Bill III, Sec. 1 (new § 41-2603.01)
- **Problem:** §§ 41-2603 and 41-2604 already let the department distribute surplus materials to state governmental units, political subdivisions and eligible nonprofit institutions under director's rules; § 41-2607 allocates sale proceeds. The draft names offices ("State Procurement Office and Surplus Property Management Office", "Arizona Strategic Enterprise Technology Office") that the statutes do not use; Article 8 speaks of "the department" and "the director". Tribal colleges are not political subdivisions and are not parties covered by the cited § 11-952 unless they qualify as public agencies under § 11-951. Sources: https://www.azleg.gov/ars/41/02603.htm and https://www.azleg.gov/ars/41/02604.htm
- **Suggested PR:** Use "the department" / "the director", tie recipient eligibility to § 41-2604, and state the legal basis for transfers to tribal colleges.

### 7. New AHCCCS section number skips the sequence

- **Severity:** minor
- **Where:** Bill II, Sec. 2 (§ 36-2930.12)
- **Problem:** Existing sections end at § 36-2930.06; the draft jumps to .12. Not a collision, but not how Legislative Council would number it. Source: https://www.azleg.gov/arsDetail/?title=36
- **Suggested PR:** Renumber to § 36-2930.07 (and the cross-references in the memo and table).

## Verified

- Ariz. Const. art. IX, § 22 (two-thirds vote to increase state revenues; Proposition 108) - confirmed. Source: https://www.azleg.gov/const/9/22.htm
- Ariz. Const. art. IX, § 17 (Economic Estimates Commission; appropriation limitation) - confirmed. Source: https://www.azleg.gov/const/9/17.htm
- Ariz. Const. art. IX, § 7 (gift or loan of credit; subsidies) and § 5 (state debt limit) - confirmed. Sources: https://www.azleg.gov/const/9/7.htm and https://www.azleg.gov/const/9/5.htm
- Ariz. Const. art. V, § 4 (Governor's powers and duties) - confirmed. Source: https://www.azleg.gov/const/5/4.htm
- A.R.S. § 11-952 (intergovernmental agreements and contracts) - confirmed. Source: https://www.azleg.gov/ars/11/00952.htm
- Title 41, Chapter 6, Article 7.1 "Licensing Time Frames" is §§ 41-1072 to 41-1079; no § 41-1078 or § 41-1078.01 is listed, so the new number is free - confirmed. Source: https://www.azleg.gov/arsDetail/?title=41
- Title 32, Chapter 43 "Board Licensure, Certification and Registration" contains §§ 32-4301 to 32-4304; § 32-4305 is free - confirmed. Source: https://www.azleg.gov/arsDetail/?title=32
- Title 41, Chapter 23 (Arizona Procurement Code), Article 8 "Materials Management", §§ 41-2601 to 41-2607; § 41-2603.01 is free - confirmed. Source: https://www.azleg.gov/arsDetail/?title=41
- Title 36, Chapter 4 "Health Care Institutions"; Chapter 29 "Arizona Health Care Cost Containment System Administration", Article 1 ending at § 36-2930.06 - confirmed. Source: https://www.azleg.gov/arsDetail/?title=36
- Title 37, Chapter 9 "Arizona Department of Forestry and Fire Management", Article 4 "Office of the State Fire Marshal" (§ 37-1381) - confirmed. Source: https://www.azleg.gov/arsDetail/?title=37
- Arizona has no hospital certificate-of-need program: Title 36, Chapter 4 contains no CON article in the current index - consistent with the draft's statement. Source: https://www.azleg.gov/arsDetail/?title=36

## Not verified

- Standing committee names for the Fifty-eighth Legislature (Senate Government, Health and Human Services, Appropriations; House Government, Health & Human Services, Appropriations) - committees are set when the new Legislature organizes in January 2027; the official 57th-Legislature lists could not be retrieved.
- The "100-day" session target in legislative rules, and the exact convening date in January 2027 - not checked against the chamber rules.
- Title 45 (ADWR), Title 49 (ADEQ), Title 27 (State Mine Inspector) and Title 15, Chapter 12 (community colleges) - title-level references believed correct but not individually fetched.
- Year Arizona repealed certificate of need ("decades ago") - not checked against a primary source.
- Institutional names: Arizona Community College Coordinating Council (AC4), ADOA "Surplus Property Management Office", accreditation status of Diné College and Tohono O'odham Community College, and the count/list of community college districts - not checked.
- Whether both chambers currently maintain a consent calendar - not checked against chamber rules.
