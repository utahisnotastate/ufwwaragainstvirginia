# Georgia: validation notes

Checked: 2026-11-10 · File: [legislation/georgia.md](../legislation/georgia.md)

## Corrections applied

- **Context bullet 2**: "Senate Bill 189 (2024)" -> "House Bill 1339 (2024)". The 2024 certificate-of-need amendments to § 31-6-47 are credited in the Code's history line to HB 1339, effective July 1, 2024. Source: https://law.justia.com/codes/georgia/title-31/chapter-6/article-3/section-31-6-47/
- **Bill II, Section 1, cross-reference in Section 2, table**: new paragraph "(31)" of § 31-6-47(a) -> "(36)". Subsection (a) already runs through paragraph (35). Same source.
- **Context bullet 2 and Bill II, subparagraph (B)**: clinical laboratory licensure "under Chapter 7" -> "under Chapter 22" of Title 31. Chapter 7 is "Regulation and Construction of Hospitals and Other Health Care Facilities"; Chapter 22 is "Clinical Laboratories". Source: https://law.justia.com/codes/georgia/title-31/
- **Bill I, Section 2 and table**: new Code section "43-1-36" -> "43-1-37". § 43-1-36 already exists ("Limitation on reporting about healthcare professionals"). Source: https://law.justia.com/codes/georgia/title-43/chapter-1/
- **Bill II, Section 2 and table**: new Code section "49-4-152.6" -> "49-4-152.7". § 49-4-152.6 already exists ("Medicaid coverage for mood disorders prescriptions"). Source: https://law.justia.com/codes/georgia/title-49/chapter-4/article-7/
- **Bill III, Section 2 and table**: new Code section "50-25-7.2" -> "50-25-7.14". § 50-25-7.2 already exists ("Adherence to technical standards and specifications established by the authority"); numbers through 7.13 are used or reserved. Source: https://law.justia.com/codes/georgia/title-50/chapter-25/
- **Context bullet 4, memo, fiscal note part II, strategy**: "Georgia State Mandates Act ... prohibits the state from imposing unfunded ... obligations" -> "State and Local Government Partnership Act of 1995", which requires a fiscal note for bills costing local political subdivisions more than \$5 million in aggregate and contains no prohibition. Sources: https://law.justia.com/codes/georgia/title-28/chapter-5/article-3a/section-28-5-47/ and https://law.justia.com/codes/georgia/title-28/chapter-5/article-3a/section-28-5-49/
- **Context bullet 1**: "House and Senate Budget and Fiscal Affairs Offices" -> "Senate Budget and Evaluation Office and the House Budget and Research Office" (the names the draft's own fiscal block uses).
- **All three bills, Section 3**: effective date "July 1, 2026" (past) -> "July 1, 2027".
- **Executive order**: number "10.31.26.01" and date "31st day of October, 2026" -> blank 2027 number and date.
- **Table, Bill I § 1**: removed "water withdrawals" from the list of preserved programs as a separate item (the bill text preserves all EPD permits under Title 12 and does not list it separately); "60-day deemed-approved" -> "60-business-day deemed-conditionally-approved"; "identical accreditation standards" -> "substantially equivalent licensing standards"; "community colleges" -> "technical colleges".
- **Strategy and tone**: removed "engineered to pass ... without procedural resistance or contested floor debate", "Uncontested Consent Calendars ... without recorded division", "aligns with the Medical Association of Georgia" (implied endorsement), "100% voluntary", "avoiding local mandate challenges"; the Governor's Floor Leaders (a real Georgia institution) are kept as a conditional option.

## Open issues (suggested pull requests)

### 1. Georgia already has expedited licensure by endorsement in § 43-1-35

- **Severity:** substantive
- **Where:** Bill I, Section 2 (new § 43-1-37); memo pillar 1; table
- **Problem:** § 43-1-35 ("Expedited license by endorsement for spouses of active or transitioning members of the armed forces; license by endorsement for certain professions") already requires professional licensing boards to license by endorsement on a "substantially similar" test, with a 90-day issuance deadline for the military-spouse pathway and a further endorsement pathway for listed professions (healthcare providers, firefighters, law enforcement officers); § 43-1-34 covers transitioning service members. The draft adds a third, overlapping section "notwithstanding any other provision of law", with a different test and a fingerprint check not required by many practice acts. The full current text of § 43-1-35 could not be read end to end in this pass. Source: https://law.justia.com/codes/georgia/title-43/chapter-1/section-43-1-35/
- **Suggested PR:** Redraft Section 2 as an amendment to § 43-1-35 that widens who qualifies and shortens the deadline from 90 to 30 days, and restate the memo and table accordingly. Fix "this title or Chapter 34 of this title" (redundant).

### 2. Most of the CON exemption is already covered by existing § 31-6-47 paragraphs

- **Severity:** substantive
- **Where:** Bill II, Section 1 (new § 31-6-47(a)(36)); context bullet 2; executive order item 3
- **Problem:** After HB 1339, § 31-6-47(a)(28) exempts acquisition of "diagnostic, therapeutic, or other imaging equipment" by hospitals and by physicians or single group practices without a dollar cap, and paragraph (10) covers equipment replacement by other existing facilities. CON review in Georgia attaches to "new institutional health services" by "health care facilities" as defined in § 31-6-2 and § 31-6-40; the draft does not show that an FQHC, rural health clinic or county board of health buying a point-of-care screening device meets those definitions today. Subparagraph (B) also uses a CON exemption to waive clinical laboratory licensure under a different chapter (Chapter 22), which a CON paragraph cannot do cleanly. Source: https://law.justia.com/codes/georgia/title-31/chapter-6/article-3/section-31-6-47/
- **Suggested PR:** Check §§ 31-6-2 and 31-6-40 and either drop Section 1 or narrow it to a one-sentence clarifying paragraph; move any laboratory-licensure exemption into Chapter 22 of Title 31 (checking the existing exemptions in § 31-22-9 first); conform the punctuation of existing paragraphs (34) and (35) when adding (36). Revise executive order item 3, since guidance cannot create an exemption.

### 3. Shot-clock ignores the APA's existing license section

- **Severity:** minor
- **Where:** Bill I, Section 1 (new § 50-13-19.1)
- **Problem:** § 50-13-18 already governs grant, denial, renewal and revocation of licenses under the Georgia Administrative Procedure Act, and "license" is defined in § 50-13-2. The draft places a licensing-deadline rule between the two judicial-review sections (§§ 50-13-19 and 50-13-20) and defines a new term instead of using the APA's. Source: https://law.justia.com/codes/georgia/title-50/chapter-13/article-1/
- **Suggested PR:** Renumber as § 50-13-18.1, use the § 50-13-2 definition of "license", and say how conditional approval interacts with § 50-13-18.

### 4. Surplus-property program does not engage the existing Article 4 scheme

- **Severity:** minor
- **Where:** Bill III, Section 1 (new § 50-5-147)
- **Problem:** Article 4 already authorizes DOAS to transfer, sell, trade or destroy surplus property (§ 50-5-141), to transfer it to political subdivisions by negotiated sale (§ 50-5-143) and to charitable institutions or public corporations (§ 50-5-144). The draft's "zero asset-transfer cost" priority is not reconciled with the "negotiated sale" conditions in those sections, and the Georgia Technology Authority has no surplus-disposal role in Chapter 25. Source: https://law.justia.com/codes/georgia/title-50/chapter-5/article-4/
- **Suggested PR:** Add "Notwithstanding Code Sections 50-5-143 and 50-5-144" or amend those sections directly; limit GTA's role to setting the sanitization standard.

### 5. Facility retrofit exemption is misplaced and undefined

- **Severity:** minor
- **Where:** Bill III, Section 2 (new § 50-25-7.14)
- **Problem:** Chapter 25 governs the Georgia Technology Authority, which conducts no building or environmental reviews; the draft does not name the reviews waived, and "state environmental ... permitting reviews" conflicts with the package's promise to leave EPD authority untouched. Source: https://law.justia.com/codes/georgia/title-50/chapter-25/
- **Suggested PR:** Name the specific reviews or delete the section.

### 6. Bill format

- **Severity:** minor
- **Where:** All three bills
- **Problem:** Georgia bills as introduced carry a session heading and bill number line ("House Bill ___" / "By: Representatives ..."), and new Code text is underlined. Georgia acts without a stated date take effect July 1 following passage, so Section 3 is harmless but optional. Not checked against the Office of Legislative Counsel drafting manual in this pass.
- **Suggested PR:** Add the standard heading and sponsor lines and confirm Legislative Counsel style for a new numbered paragraph containing its own definitions.

## Verified

- O.C.G.A. Title 50, Chapter 13 is the Georgia Administrative Procedure Act; no § 50-13-19.1 exists, so the number is free - confirmed. Source: https://law.justia.com/codes/georgia/title-50/chapter-13/article-1/
- O.C.G.A. Title 50, Chapter 5, Article 4 (surplus property), §§ 50-5-140 to 50-5-146; § 50-5-147 is free - confirmed. Source: https://law.justia.com/codes/georgia/title-50/chapter-5/article-4/
- O.C.G.A. Title 50, Chapter 25 is the Georgia Technology Authority - confirmed. Source: https://law.justia.com/codes/georgia/title-50/chapter-25/
- O.C.G.A. Title 31, Chapter 6 is "State Health Planning and Development" and § 31-6-47 is the CON exemptions section (subsection (a), paragraphs (1) to (35)) - confirmed. Source: https://law.justia.com/codes/georgia/title-31/chapter-6/article-3/section-31-6-47/
- O.C.G.A. Title 49, Chapter 4, Article 7 is the medical assistance article - confirmed. Source: https://law.justia.com/codes/georgia/title-49/chapter-4/article-7/
- O.C.G.A. § 28-5-49 (local fiscal notes) - exists; description corrected as noted above. Source: https://law.justia.com/codes/georgia/title-28/chapter-5/article-3a/section-28-5-49/
- Georgia's CON law was amended in 2024 - confirmed (HB 1339). Source: https://law.justia.com/codes/georgia/title-31/chapter-6/article-3/section-31-6-47/

## Not verified

- Ga. Const. art. III, § IX, ¶ IV(b) (appropriations not to exceed revenue), art. VII, § IV (state debt), art. V, § II (Governor's powers), and the 40-legislative-day session limit - believed correct; constitutional text not fetched.
- The Governor as ex officio Director of the Budget through OPB - not checked (believed to be O.C.G.A. § 45-12-72).
- Title 12 structure, including the Coastal Marshlands Protection Act as Part 4 of Article 4 of Chapter 5; Title 25 (Safety Fire Commissioner); Title 2 (agriculture); Title 43, Chapter 34 (physicians) - not individually fetched.
- TCSG having 22 colleges; the three USG public HBCUs named; DOAS "Surplus Property Division" as the current unit name - not checked.
- Committee names (Senate Regulated Industries and Utilities, Health and Human Services, Appropriations; House Regulated Industries, Public Health, Appropriations) - believed current for 2025-2026; the 2027-2028 lists are not yet set.
- Executive order numbering convention (MM.DD.YY.NN) and signature block form - not checked against a recent order.
- That §§ 43-1-37, 49-4-152.7 and 50-25-7.14 remain free after the 2026 session - checked against Justia's current compilation only.
