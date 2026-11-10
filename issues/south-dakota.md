# South Dakota: validation notes

Checked: 2026-11-10 · File: [legislation/south-dakota.md](../legislation/south-dakota.md)

## Corrections applied

- **Bills I-III (effective dates), executive order**: July 1, 2026 (already past) -> July 1, 2027, the default effective date for acts of the 2027 regular session; executive order number and year are now blanks. Source: https://sdlegislature.gov/api/Statutes/2-14-16.html
- **Bill III § 1, memo pillar 3, section table (surplus chapter)**: amended "chapter 5-24 (Receipt, Care, and Accounting for State Property)" -> chapter 5-24A (Disposal of State Surplus Property). Chapter 5-24 is "Receipt, Care and Accounting for Public Property" (inventories); disposal by auction, transfer, or scrap is governed by chapter 5-24A. Sources: https://sdlegislature.gov/api/Statutes/5-24.html, https://sdlegislature.gov/api/Statutes/5-24A.html
- **Whole file (agency name)**: "Bureau of Administration (BOA)" and "Bureau of Administration, Property Management Division" -> "Bureau of Human Resources and Administration (BHRA)". The bureaus were merged by Executive Reorganization Order 2024-01, effective April 8, 2024, and § 5-24A-2 now names BHRA as responsible for surplus disposition. Sources: https://sdlegislature.gov/api/Statutes/5-24A-2.html, https://sdlegislature.gov/api/Statutes/1-33-9.1.html
- **Context (CON statement)**: "does not operate a traditional Certificate of Need (CON) regulatory barrier for general acute clinics" -> states plainly that South Dakota has no CON program (repealed 1988) and retains a nursing facility bed moratorium. Source: https://doh.sd.gov/media/ka2n4kpk/2025-nursing-facility-moratorium-report.pdf
- **Context (budget clause)**: attributed budget discipline to Article XI alone and said deficits trigger "automatic rejection by the Legislative Research Council" -> cites Art. XII, § 7 (balanced budget) alongside Art. XI, and describes the LRC as preparing fiscal notes (it does not reject bills). Source: https://sdlegislature.gov/Constitution/Preamble (article and section index)
- **Fiscal analysis**: heading cited "SDCL 6-8B" as a local-mandate authority -> removed. Chapter 6-8B is "Bonds of Local Public Bodies". Source: https://sdlegislature.gov/api/Statutes/6-8B.html
- **Editorial**: "Technical College and Tribal STEM Sovereignty" -> "Technical College and Tribal College STEM Access"; "technical institutes" -> "technical colleges"; "SOUTH DAKOTA Codified Laws" heading case; executive order "I, GOVERNOR OF" -> "I, [NAME], Governor of"; softened "zero friction", "engineered to clear ... without political friction or committee holds", "Prevents ... opposition", and the consent-calendar strategy language.

## Open issues (suggested pull requests)

### 1. Bill I § 2 duplicates the existing licensure-by-endorsement chapter

- **Severity:** substantive
- **Where:** Bill I § 2 (new section in Title 36); memo pillar 1; section table
- **Problem:** SDCL chapter 36-1D (Licensure by Endorsement; SL 2021 ch 169, expanded by SL 2023 ch 133 and SL 2025 ch 150) already requires boards to license applicants holding a substantially equivalent out-of-state credential, "notwithstanding any existing provisions", and applies to "any occupation licensed pursuant to title 36" plus teachers, water operators, and pesticide applicators. The draft adds a second, overlapping "notwithstanding" section with different conditions. Sources: https://sdlegislature.gov/api/Statutes/36-1D-1.html, https://sdlegislature.gov/api/Statutes/36-1D-4.html
- **Suggested PR:** Replace Bill I § 2 with an amendment to § 36-1D-1 adding only what is new (a 30-calendar-day decision deadline after a complete application), and rewrite the memo and table to say the bill adds a deadline to existing law rather than creating reciprocity.

### 2. Bill II § 1 exempts clinics from a licensing requirement that does not apply to them

- **Severity:** substantive
- **Where:** Bill II § 1 (new section in chapter 34-12); context bullet 2; executive order item 3
- **Problem:** With no CON program, the bill's only effect is on facility licensure. Chapter 34-12 licenses the institution types defined in § 34-12-1.1 (hospitals, critical access hospitals, ambulatory surgery centers, nursing facilities, assisted living centers, birth centers, hospices, and similar). FQHCs, rural health clinics, county health offices, and clinical laboratories are not among them, and an "ambulatory surgery center" is defined by surgery under general anesthesia. Acquiring a screening device would not trigger hospital or surgery-center licensing today. Sources: https://sdlegislature.gov/api/Statutes/34-12-1.1.html, https://sdlegislature.gov/api/Statutes/34-12.html
- **Suggested PR:** Drop § 1 (and executive order item 3) or reduce it to a one-sentence clarification, and present Bill II as a Medicaid-coverage bill under chapter 28-6. Retitle the bill accordingly.

### 3. Bill III conflicts with the value-based disposal scheme in chapter 5-24A

- **Severity:** substantive
- **Where:** Bill III § 1
- **Problem:** Chapter 5-24A already defines "authorized entity" (political subdivisions, schools, Indian tribes, nonprofit educational or health institutions) and lets the administrator transfer property to them "with or without charge", with different rules above and below \$100 fair market value (§§ 5-24A-6, 5-24A-7), a special rule for surplus personal computers (§ 5-24A-8), and proceeds rules (§ 5-24A-13). The new section mandates free priority transfer of all enterprise hardware without saying how it interacts with those sections or using the chapter's defined terms. Sources: https://sdlegislature.gov/api/Statutes/5-24A-1.html, https://sdlegislature.gov/api/Statutes/5-24A-7.html, https://sdlegislature.gov/api/Statutes/5-24A-8.html
- **Suggested PR:** Redraft as an amendment that uses "authorized entity" and "administrator", states that it applies notwithstanding §§ 5-24A-6 and 5-24A-7, and addresses forgone sale proceeds under § 5-24A-13 in the fiscal analysis.

### 4. Bill heading format and redundant effective-date sections

- **Severity:** minor
- **Where:** All three bills
- **Problem:** The bills open with "FOR AN ACT ENTITLED, An Act to ..." and use "That chapter X be amended by adding a NEW SECTION to read:". The LRC's current drafting style could not be confirmed here and is believed to differ ("An Act to ..."; "That a NEW SECTION be added to chapter X:"). An explicit July 1 effective date also restates the default in § 2-14-16. Source: https://sdlegislature.gov/api/Statutes/2-14-16.html
- **Suggested PR:** Conform the headings and amending clauses to a bill from the 2026 session, and delete the effective-date sections.

### 5. No committee is named for the health bill in the House

- **Severity:** minor
- **Where:** Strategy section, committee routing
- **Problem:** The House routing lists State Affairs and Commerce and Energy only; Bill II would ordinarily go to a health committee.
- **Suggested PR:** Add the House Health and Human Services Committee after confirming the 2027 committee list.

## Verified

- SDCL chapter 1-26 "Administrative Procedure and Rules"; licensing provisions at §§ 1-26-27 to 1-26-29; no existing deemed-approval section found - confirmed. Source: https://sdlegislature.gov/api/Statutes/1-26.html
- SDCL chapter 34-12 "Regulation of Hospitals and Related Institutions", administered by the Department of Health (§ 34-12-7) - confirmed. Source: https://sdlegislature.gov/api/Statutes/34-12.html
- SDCL chapter 28-6 "Medical Services to the Indigent" (the Medicaid chapter; see § 28-6-1.2) - confirmed. Source: https://sdlegislature.gov/api/Statutes/28-6.html
- SDCL chapter 34-29B "Fire Prevention" establishes the State Fire Marshal (§ 34-29B-3) - confirmed. Source: https://sdlegislature.gov/api/Statutes/34-29B.html
- SDCL chapter 13-39A "South Dakota Board of Technical Education" - confirmed. Source: https://sdlegislature.gov/api/Statutes/13-39A.html
- Art. XII, § 7 is titled "Balanced budget"; Art. XIII concerns public indebtedness - confirmed by the Legislature's constitution index. Source: https://sdlegislature.gov/Constitution/Preamble

## Not verified

- S.D. Const. art. IV, § 3 as the Governor's executive authority, and the "35 to 40 legislative days" session length (art. III, § 6) - the official constitution pages require JavaScript and could not be read.
- Bureau of Information and Telecommunications (BIT) as the current name of the state IT agency - not found in the chapter 1-33 section list that was checked.
- DANR authority under Titles 34A and 45 and water rights under Title 46 - titles not individually fetched.
- Names of the four technical colleges and the two tribal colleges; association names (SDSMA, SDAHO, SDACC, Municipal League); committee names; existence of consent calendars - not checked against primary sources.
- Whether South Dakota has any general statute on unfunded local mandates - none was found, and the fiscal analysis no longer cites one.
- Current LRC bill-drafting format (see open issue 4).
