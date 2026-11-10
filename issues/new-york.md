# New York: validation notes

Checked: 2026-11-10 · File: [legislation/new-york.md](../legislation/new-york.md)

## Corrections applied

- **Bill I § 2, table**: new State Administrative Procedure Act "section 308" -> "section 309". SAPA § 308 already exists (streamlined optional adjudicatory proceedings for small businesses); Article 3 currently ends there. Sources: https://www.nysenate.gov/legislation/laws/SAP/308 ; https://www.nysenate.gov/legislation/laws/SAP/A3
- **Bill II § 2 and its cross-reference in § 3, context, memo, table**: new Public Health Law § 2801-a "subdivision 16" -> "subdivision 18". Subdivision 16 (application fees) and subdivision 17 (local health department limited-service clinics) already exist. Source: https://www.nysenate.gov/legislation/laws/PBH/2801-A
- **Bill III § 2 and its cross-reference in § 3, table**: new State Finance Law § 167 "subdivision 5" -> "subdivision 10". Subdivisions 5 through 9 already exist (subdivision 9 concerns surplus computers). Source: https://www.nysenate.gov/legislation/laws/STF/167
- **Bill I § 3, table**: new Education Law § 6507 "subdivision 8" -> "subdivision 7" (the section currently ends at subdivision 6, so 8 would skip a number). Source: https://www.nysenate.gov/legislation/laws/EDN/6507
- **Bill II § 3, table**: new Social Services Law § 367-a "subdivision 15" -> "subdivision 13" (the last subdivision found is 12; see Not verified). Source: https://www.nysenate.gov/legislation/laws/SOS/367-A
- **Bill headers, short titles, fiscal note**: "(Prefiled / Regular Session) 2026-2027", "Act of 2026", "(249th/250th New York State Legislature)" -> "2027-2028 Regular Sessions", "Act of 2027", "(2027-2028 Regular Sessions)". New York legislative terms run for two calendar years beginning in odd years; the 2025-2026 term ends in December 2026.
- **Context bullet 2, executive order recital**: State Finance Law § 167 mislabelled "Disposal of State Surplus Personal Property" and said to make educational transfers "authorized and encouraged" -> correct heading, with § 168 (management of surplus computer equipment) and Education Law § 318 added. Sources: https://www.nysenate.gov/legislation/laws/STF/167 ; https://law.justia.com/codes/new-york/stf/article-11/168/
- **Fiscal note part III; memo; strategy**: local-mandate "Legal Standard" attributed to the Municipal Home Rule Law and said to require "central state funding" -> Legislative Law § 51 (fiscal notes on bills substantially affecting political subdivisions). New York has no general statutory or constitutional funding requirement for local mandates. Source: https://www.nysenate.gov/legislation/laws/LEG/51
- **Memo and strategy**: "certified Division of the Budget-format fiscal impact statements" / "certified Division of the Budget zero-fiscal-impact statement" -> "unofficial draft fiscal analysis" (nothing in the package is certified by DOB).
- **Executive order**: "NO. 2026-XX" -> "NO. ___" (New York orders are numbered consecutively within an administration); signing date of 4 November 2026 -> blank 2027 date; `[NAME]` placeholder added above "Secretary to the Governor".
- **Context bullet 4**: "land use zoning within the Forest Preserve under the Adirondack Park Agency Act" -> "land use regulation within the Adirondack Park" (the Agency's jurisdiction is the Park; the Forest Preserve is the constitutionally protected state land within it).
- **Headings and blocks**: "bill II", "bill III", "section IV:" and the unnumbered Fiscal / Executive Order / Strategy headings normalised to "### Bill II", "### Bill III", "## 4." to "## 7."; stray private-use characters and blank first lines in code blocks removed.
- **Context, memo, table, fiscal note, strategy**: "Inviolability", "minimal legislative friction ... clean passage", "triggers immediate resistance", "engineered to clear both [houses] without procedural resistance", "complies strictly", "Maintains strict compliance", "Secure early ... endorsements", "Mobilize" toned down; "your administration's core governing priorities" made neutral; table no longer says the bill "aligns with" MSSNY and HANYS/GNYHA; "identical accreditation standards" -> "substantially equivalent licensing standards". "Executive Leadership Priority Measure introduced ... by the Senate and Assembly Majority Leaders" and "Consent Calendars" replaced with same-as bills or Governor's program bills and the non-controversial calendar. Strategy bullets re-nested.

## Open issues (suggested pull requests)

### 1. Bill II amends the establishment section, not the construction/equipment approval provisions

- **Severity:** blocking
- **Where:** Bill II, § 2; context bullet 3; memo Pillar 2; executive order item 3
- **Problem:** Public Health Law § 2801-a governs the establishment (incorporation and operator approval) of hospitals by the Public Health and Health Planning Council. Approval of construction and of equipment and service changes by an existing Article 28 facility is governed by § 2802 and the Department's regulations (10 NYCRR Part 710), which is where "certificate of need" review of equipment actually arises. § 2802(1-a) already exempts, with notice only, repair and maintenance "including routine purchases and the acquisition of minor equipment" and one-for-one equipment replacements. An exemption placed in § 2801-a would not reach the review it describes, and the equipment in question probably already falls outside full CON review. County and municipal clinics offering limited services are also already addressed in § 2801-a(17). Sources: https://www.nysenate.gov/legislation/laws/PBH/2801-A ; https://www.nysenate.gov/legislation/laws/PBH/2802
- **Suggested PR:** Move the exemption to § 2802 (for example a new paragraph in subdivision 1-a) and check 10 NYCRR 710.1 to state precisely which review level is being removed; rewrite the context, memo, and executive order item 3 accordingly, and remove "institutional hospital licensing" and "ambulatory surgical center classification", which are not triggered by adding a screening device.

### 2. New York already has a surplus-computers-to-education program

- **Severity:** substantive
- **Where:** Bill III, § 2; executive order item 2; memo Pillar 3
- **Problem:** State Finance Law § 168 and Education Law § 318 already create a computer recycling program: the Commissioner of General Services may dispose of surplus computer equipment for educational use, must send the State Education Department an inventory at least twice a year, and arranges transfer to the Department or directly to institutions conducting educational programs; § 167(9) ties general disposal of computers to § 168. § 167(4) separately requires surplus property to be offered to municipalities before public sale. Bill III adds a new subdivision to § 167 with a different priority order and no reference to §§ 167(4), 167(9) or 168. Sources: https://www.nysenate.gov/legislation/laws/STF/167 ; https://law.justia.com/codes/new-york/stf/article-11/168/
- **Suggested PR:** Redraft Bill III as amendments to § 168 (add enterprise servers, GPU arrays and network equipment to its definitions if needed; add SUNY, CUNY and BOCES priority; add the sanitisation certification) and reconcile it with § 167(4); describe the existing program in the memo and soften executive order item 2 to operate within §§ 167 and 168.

### 3. Licence endorsement already exists, and Title VIII does not cover skilled trades

- **Severity:** substantive
- **Where:** Bill I, § 3; context bullet 5; memo Pillar 1
- **Problem:** Education Law § 6506(6) already authorises the Board of Regents to indorse a licence issued by another state's licensing board, subject to education, experience, examination, character and prior-conduct requirements set in that subdivision and in each profession's article. The draft adds a "notwithstanding any other provision of law" mandate in § 6507 without amending § 6506(6), which would leave two inconsistent endorsement rules, and it has the Department (not the Regents) issuing licences. Title VIII covers the licensed professions (medicine, nursing, engineering, and so on); "skilled trade" and "industrial" occupations are not licensed under it, so the memo's claim about trades is wrong. Sources: https://www.nysenate.gov/legislation/laws/EDN/6506 ; https://www.nysenate.gov/legislation/laws/EDN/6507
- **Suggested PR:** Recast § 3 as an amendment to § 6506(6) adding a 30-day decision deadline after a complete application, delete references to skilled trades (or identify the separate statutes that license them), and correct the context and memo. Note that such a bill would be referred to the Higher Education committees.

### 4. Existing permit-timing law and placement of the shot clock in SAPA Article 3

- **Severity:** substantive
- **Where:** Bill I, § 2; memo Pillar 1; executive order item 1
- **Problem:** New York already has statutory decision deadlines for Department of Environmental Conservation permits under the Uniform Procedures Act (ECL Article 70; § 70-0109 sets completeness and decision periods), which the draft exempts without mentioning. SAPA Article 3 governs adjudicatory proceedings; licensing is addressed in SAPA Article 4 (§ 401), so a permit deadline belongs there. The clause "standard revocation or enforcement proceedings under this chapter" assumes SAPA itself provides revocation authority, which it does not; it only sets procedure. Sources: https://www.nysenate.gov/legislation/laws/ENV/70-0109 ; https://www.nysenate.gov/legislation/laws/SAP/A3 ; https://www.nysenate.gov/legislation/laws/SAP/401
- **Suggested PR:** Move the new section to SAPA Article 4 (as § 402 or as an amendment to § 401), refer to revocation "pursuant to the law under which the permit is issued", and add a sentence to the memo acknowledging ECL Article 70.

### 5. Bill III, § 3: SEQRA exemption

- **Severity:** minor
- **Where:** Bill III, § 3 (State Technology Law § 108)
- **Problem:** Section 108 is unused, but it would follow § 107 (severability), and a SEQRA exemption is normally placed in ECL Article 8 or handled through the Type II list in 6 NYCRR 617.5, which already covers maintenance, repair and replacement in kind within existing structures. The draft also sits awkwardly beside Bill I's statement that SEQRA is untouched. Source: https://www.nysenate.gov/legislation/laws/STT/A1
- **Suggested PR:** Delete § 3 or replace it with a cross-reference to the existing Type II categories.

### 6. Bill form

- **Severity:** minor
- **Where:** All three bills
- **Problem:** New York prints separate Senate and Assembly bills ("S. ____ / A. ____", "2027-2028 Regular Sessions", "IN SENATE" or "IN ASSEMBLY" with a date), not a combined header; the drafts need a sponsor's memorandum in support, and a fiscal note under Legislative Law § 51 if local finances are affected. The combined header and pre-selected committee referrals are illustrative only.
- **Suggested PR:** Split each draft into same-as Senate and Assembly prints in Legislative Bill Drafting Commission style and add sponsor memoranda.

## Verified

- State Finance Law § 167 (transfer and disposal of personal property), including the municipal first-offer rule in subdivision 4 and the computer rule in subdivision 9 - confirmed. Source: https://www.nysenate.gov/legislation/laws/STF/167
- State Finance Law § 168 (management of surplus computer equipment) - confirmed. Source: https://law.justia.com/codes/new-york/stf/article-11/168/
- Public Health Law § 2801-a (establishment; 17 subdivisions) and § 2802 (approval of construction) - confirmed. Sources: https://www.nysenate.gov/legislation/laws/PBH/2801-A ; https://www.nysenate.gov/legislation/laws/PBH/2802
- State Technology Law Article 1 (Office of Information Technology Services; sections 101 to 107, no § 108) - confirmed. Source: https://www.nysenate.gov/legislation/laws/STT/A1
- Education Law §§ 6506 and 6507 (Regents supervision; administration by the Education Department) - confirmed. Sources: https://www.nysenate.gov/legislation/laws/EDN/6506 ; https://www.nysenate.gov/legislation/laws/EDN/6507
- Legislative Law § 51 (fiscal impact notes on bills affecting political subdivisions) - confirmed. Source: https://www.nysenate.gov/legislation/laws/LEG/51
- ECL § 70-0109 (time periods for department action on permit applications) - confirmed. Source: https://www.nysenate.gov/legislation/laws/ENV/70-0109
- Enacting clause "The People of the State of New York, represented in Senate and Assembly, do enact as follows:" and "§ 2." section style - consistent with New York bill form.

## Not verified

- Social Services Law § 367-a: the retrieved text showed subdivisions through 12 and no 13; the section is long and has been amended often, so the next free subdivision number should be rechecked before filing.
- N.Y. Const. art. VII, §§ 2, 8, 9, 11; art. VIII, § 1; art. IV, § 3; the session-convening rule; and the description of Silver v. Pataki - constitutional text and the decision were not retrieved in this pass. Art. VII, § 2 concerns submission of the executive budget; calling it a "balanced budget provision" is an approximation.
- State Finance Law § 22 and "Article 4" as cited in context bullet 1; General Municipal Law § 119-o; Social Services Law § 363 et seq. (Title 11); Executive Law Articles 6-C, 18 and 27; ECL Articles 8, 17, 19 and 27 - not individually opened.
- 10 NYCRR Part 710 review thresholds for clinic equipment; 6 NYCRR 617.5 Type II list.
- "64 campuses" (SUNY) and "25 campuses" (CUNY); Office of General Services unit names; committee names for the 2027-2028 term; association names (Business Council, Partnership for New York City, MSSNY, HANYS, GNYHA, NYSAC, NYCOM).
- Whether each house's rules for 2027 provide a consent or non-controversial calendar in the form described.
