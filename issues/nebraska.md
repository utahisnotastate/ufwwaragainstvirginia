# Nebraska: validation notes

Checked: 2026-11-10 · File: [legislation/nebraska.md](../legislation/nebraska.md)

## Corrections applied

- **All bill headers, memo, fiscal note**: "One Hundred Ninth Legislature, Second Session" (2026, already adjourned) -> "One Hundred Tenth Legislature, First Session" (convenes the first Wednesday after the first Monday in January 2027). Source: https://nebraskalegislature.gov/laws/articles.php?article=III-10
- **Context, memo, Bill I Sec. 1(3)(a) and (c), table, executive order**: "Department of Environment and Energy (NDEE)" and "Department of Natural Resources (NeDNR)" -> "Department of Water, Energy, and Environment (DWEE)". The two agencies were merged by Laws 2025, LB 317, effective July 1, 2025; the Environmental Protection Act now defines "department" as DWEE. Sources: https://nebraskalegislature.gov/laws/statutes.php?statute=81-1502 ; https://nebraskalegislature.gov/laws/statutes.php?statute=61-201 ; https://nebraskalegislature.gov/bills/view_bill.php?DocumentID=59431
- **Bill II Sec. 2, table**: new section "68-9104" -> "68-9,114". Article 9 of Chapter 68 uses comma numbering after 68-999; 68-9,104 is occupied (critical access hospital rates) and the Medical Assistance Act currently ends at 68-9,113. Sources: https://nebraskalegislature.gov/laws/statutes.php?statute=68-901 ; https://nebraskalegislature.gov/laws/browse-chapters.php?chapter=68
- **Bill III Sec. 1 and 2, table**: new section "81-161.06" -> "81-161.07". 81-161.06 is occupied (State Surplus Property Revolving Fund); 81-161.07 does not exist. Source: https://nebraskalegislature.gov/laws/browse-chapters.php?chapter=81
- **Context, memo (Pillar 3)**: Office of the Chief Information Officer cited to "§ 81-1120.01 et seq." -> "§ 86-519 et seq." Section 81-1120.01 is the legislative purpose of the state communications system; the office itself is created by 86-519. Sources: https://nebraskalegislature.gov/laws/statutes.php?statute=86-519 ; https://nebraskalegislature.gov/laws/statutes.php?statute=81-1120.01
- **Context, fiscal note part II**: "Local Government Mandate Protections (§ 13-518 et seq.) ... Under the Nebraska Budget Act ... requires an explicit local fiscal note" -> described as what the sections are: budget limitations on political subdivisions (§§ 13-518 to 13-522). They are not part of the Nebraska Budget Act (13-501 to 13-514) and contain no local-mandate or fiscal-note rule. Sources: https://nebraskalegislature.gov/laws/statutes.php?statute=13-518 ; https://nebraskalegislature.gov/laws/statutes.php?statute=13-501
- **Memo**: "complies with all constitutional balanced budget mandates under Article XIII, Section 1" -> "complies with the state debt limitation in Article XIII, Section 1" (the section is a \$100,000 debt limit, not a balanced-budget clause). Source: https://nebraskalegislature.gov/laws/articles.php?article=XIII-1
- **Executive order, fourth recital**: said 81-161.04 "authorized and encouraged" disposition "to public educational entities" -> now states what the section provides (offer to other state agencies first; priority to political subdivisions). Source: https://nebraskalegislature.gov/laws/statutes.php?statute=81-161.04
- **Executive order**: "No. 26-XX" and "this 2nd day of November, 2026" -> "No. 27-XX" and a blank 2027 date, so the draft does not read as an order already signed.
- **Bill III title**: "Nebraska Sovereign Technical Education and Municipal Hardware Redistribution Program" -> "Nebraska Technical Education and Municipal Hardware Redistribution Program" (matches the name used in the bill body).
- **Table, LB I Sec. 2**: "identical accreditation standards" -> "substantially equivalent credentialing standards" (matches the bill text).
- **Table, LB II Sec. 1**: removed "aligns with the Nebraska Medical Association (NMA)" (implied an endorsement that does not exist).
- **Memo, table, strategy**: overpromising wording ("engineered to clear the Nebraska Unicameral without ... contested floor debate", "Secure early endorsements", "Mobilize") toned down; "your administration's core governing priorities" made neutral.
- **Strategy, floor action**: "Executive Priority Bill designated by the Speaker or an Executive Committee member ... Consent Calendar ... to clear all three rounds of debate without recorded division or filibuster" -> accurate description of senator/committee/Speaker priority designations and the consent calendar. There is no "Executive Priority Bill" category. Source: https://nebraskalegislature.gov/calendar/agenda.php?day=2025-04-24 (consent calendar agenda notes); rule text itself not retrieved, see Not verified.
- **Strategy**: flattened bullet list re-nested.

## Open issues (suggested pull requests)

### 1. Bill I, Sec. 2 replaces existing § 38-129 instead of adding to the existing reciprocity section

- **Severity:** blocking
- **Where:** Bill I, Sec. 2; table row "LB I: Sec. 2"
- **Problem:** Section 38-129 is the general qualification section of the Uniform Credentialing Act (good character, age 19, citizenship / lawful presence). "Section 38-129 ... is amended to read" followed by wholly new text would delete those requirements. Nebraska also already has a reciprocity pathway at § 38-129.02 (Laws 2021, LB 390; amended 2023), limited to listed professions and with a one-year-credential and Nebraska-residency requirement, plus a military-spouse temporary credential at § 38-129.01. Sources: https://nebraskalegislature.gov/laws/statutes.php?statute=38-129 ; https://nebraskalegislature.gov/laws/statutes.php?statute=38-129.02
- **Suggested PR:** Leave 38-129 alone. Redraft Sec. 2 as an amendment to 38-129.02 (shown with Nebraska's strike-through/underscore conventions) that adds the 30-day issuance deadline and, if intended, widens subsection (7) to more professions; or enact a new section (38-129.03 is unused) and add it to the act range.

### 2. Universal recognition already exists for non-UCA occupations

- **Severity:** substantive
- **Where:** Bill I, Sec. 2; memo Pillar 1 ("skilled trade, industrial, agricultural technology")
- **Problem:** The Occupational Board Reform Act already requires occupational boards to issue a license to an applicant credentialed in another state for at least one year (§ 84-950, with exclusions in § 84-946.01). The Uniform Credentialing Act (Chapter 38) covers health professions, so the memo's claim that Sec. 2 reaches skilled trades is wrong, and for the trades the reform the memo describes is already law. Source: https://nebraskalegislature.gov/laws/statutes.php?statute=84-950
- **Suggested PR:** Rewrite Pillar 1 and the context to acknowledge §§ 84-950 and 38-129.02, and narrow Bill I to what is new (a processing deadline), amending 84-950 for non-health occupations if a deadline is wanted there.

### 3. Bill titles recite amendments the bills do not make, and new sections are not tied into their acts

- **Severity:** blocking
- **Where:** Titles and bodies of Bills I, II, III
- **Problem:** Bill I's title says "to amend section 84-901" but no section amends it, and Sec. 1 is an unnumbered new section that the table calls "84-901.05" (free today) while using "Administrative Procedure Act" terms without adding the section to the act. Bill II's title says "to amend section 71-401" and "to amend the Medical Assistance Act", but 71-401 (act range 71-401 to 71-479) and 68-901 (range 68-901 to 68-9,113) are not actually amended to include the new sections. Bill III's title says "to amend section 81-161.04" but does not. Nebraska bills also need a repealer for the original of each amended section, and new sections are normally left unnumbered for the Revisor of Statutes. Sources: https://nebraskalegislature.gov/laws/statutes.php?statute=71-401 ; https://nebraskalegislature.gov/laws/statutes.php?statute=68-901
- **Suggested PR:** Conform each title to the body; add amendatory sections for 71-401 and 68-901 (and 84-920 if the shot-clock is to sit in the APA); add "Original sections ... are repealed" clauses; either drop the pre-assigned section numbers or mark them as suggestions.

### 4. Bill II's facility-licensure exemption appears unnecessary under current definitions

- **Severity:** substantive
- **Where:** Bill II, Sec. 1; context bullet 2; executive order item 3
- **Problem:** The Health Care Facility Licensure Act licenses facilities, not equipment. A practitioner's office is a "health care practitioner facility" (§ 71-414) and is excluded from the "health clinic" definition, and § 71-416(2)(b) already excludes "a facility which provides only routine health screenings, health education, or immunizations". Nothing found in the act requires "separate" facility licensure, a state clinical-laboratory license, or ambulatory surgical center classification because a clinic adds a non-invasive screening device. Sources: https://nebraskalegislature.gov/laws/statutes.php?statute=71-416 ; https://nebraskalegislature.gov/laws/statutes.php?statute=71-414
- **Suggested PR:** Either identify the specific licensure requirement the exemption is meant to remove, or reframe Sec. 1 as a clarification and say so in the memo. Also note the context heading "Post-CON": Nebraska's CON act (71-5801 to 71-5870) still exists but reaches only long-term care and rehabilitation beds, so no CON exemption is needed.

### 5. Executive order item 2 and Bill III conflict with § 81-161.04 as it stands

- **Severity:** substantive
- **Where:** Executive order item 2; Bill III, Sec. 1
- **Problem:** § 81-161.04 requires the materiel division to appraise surplus property, offer it to state agencies at the appraised price, charge an administrative fee, and credit proceeds to specified funds. An executive order cannot direct transfers "at zero transfer cost" contrary to that statute, and Bill III adds a zero-cost priority without amending 81-161.04's price, fee, and proceeds rules. Source: https://nebraskalegislature.gov/laws/statutes.php?statute=81-161.04
- **Suggested PR:** Limit executive order item 2 to holding functional equipment and offering it to eligible institutions under existing law; in Bill III, amend 81-161.04 directly (exception to appraised price, fee, and proceeds crediting) rather than adding a free-standing section.

### 6. Bill III, Sec. 2 is placed in the state communications-system sections and is very broad

- **Severity:** minor
- **Where:** Bill III, Sec. 2 ("81-1120.45")
- **Problem:** Sections 81-1120.01 to 81-1120.40 concern the division of communications; the highest existing number is 81-1120.40 (transferred), so 81-1120.45 is free but unrelated in subject. The exemption from "supplementary state administrative and environmental permitting reviews" has no listed carve-out for State Fire Marshal plan review or electrical inspection, unlike Bill I. Source: https://nebraskalegislature.gov/laws/statutes.php?statute=81-1120.02
- **Suggested PR:** Move the provision next to the new surplus section and add the same life-safety carve-outs used in Bill I.

### 7. Committee reference for LB III and stated effective dates

- **Severity:** minor
- **Where:** Strategy; Bills I and II Sec. 3; Bill III Sec. 3
- **Problem:** Appropriations handles appropriation bills; a surplus-property bill would more plausibly be referenced to Government, Military and Veterans Affairs (the Reference Committee decides). Bills I and II restate the constitutional default (three calendar months after adjournment), which Nebraska bills normally omit; Bill III's emergency clause needs 33 of 49 votes. Source: https://nebraskalegislature.gov/laws/articles.php?article=III-27
- **Suggested PR:** Change the suggested reference for LB III, delete the redundant effective-date sections, and note the two-thirds requirement next to the emergency clause.

## Verified

- Neb. Const. art. XIII, § 1 (\$100,000 debt limit; invasion/insurrection/war exception) - confirmed. Source: https://nebraskalegislature.gov/laws/articles.php?article=XIII-1
- Neb. Const. art. IV, § 6 (supreme executive power in the Governor) - confirmed. Source: https://nebraskalegislature.gov/laws/articles.php?article=IV-6
- Neb. Const. art. III, § 10 (annual sessions; 90 legislative days odd years, 60 even years) and art. III, § 27 (three-calendar-month default; two-thirds for emergency clause) - confirmed. Sources: https://nebraskalegislature.gov/laws/articles.php?article=III-10 ; https://nebraskalegislature.gov/laws/articles.php?article=III-27
- § 84-612 (Cash Reserve Fund) - confirmed. Source: https://nebraskalegislature.gov/laws/browse-chapters.php?chapter=84
- Health Care Facility Licensure Act, §§ 71-401 to 71-479; 71-414.01 unused - confirmed. Source: https://nebraskalegislature.gov/laws/statutes.php?statute=71-401
- Nebraska Health Care Certificate of Need Act (71-5801 to 71-5870) limited to long-term care and rehabilitation beds - confirmed. Source: https://nebraskalegislature.gov/laws/statutes.php?statute=71-5829.03
- Medical Assistance Act begins at § 68-901 - confirmed. Source: https://nebraskalegislature.gov/laws/statutes.php?statute=68-901
- Environmental Protection Act begins at § 81-1501; Livestock Waste Management Act is §§ 54-2416 to 54-2438; State Fire Marshal in Chapter 81, article 5 - confirmed. Sources: https://nebraskalegislature.gov/laws/statutes.php?statute=81-1501 ; https://nebraskalegislature.gov/laws/statutes.php?statute=54-2416 ; https://nebraskalegislature.gov/laws/statutes.php?statute=81-502
- § 81-161.04 (materiel division surplus property) - confirmed. Source: https://nebraskalegislature.gov/laws/statutes.php?statute=81-161.04
- Administrative Procedure Act at 84-901 et seq.; 84-901.05 unused - confirmed. Source: https://nebraskalegislature.gov/laws/browse-chapters.php?chapter=84
- Community colleges in Chapter 85, article 15; Medicine and Surgery Practice Act is Chapter 38, article 20 - confirmed. Sources: https://nebraskalegislature.gov/laws/statutes.php?statute=85-1501 ; https://nebraskalegislature.gov/laws/statutes.php?statute=38-2001
- Enacting clause "Be it enacted by the people of the State of Nebraska," and standard emergency-clause wording - consistent with Nebraska bill form.

## Not verified

- Legislative rule numbers for fiscal notes, priority-bill limits, and the consent calendar (commonly cited as Rule 5) - the rule text was not retrieved from the Legislature's site; the strategy section now describes them without rule numbers.
- "Heritage Health" as the current brand of Nebraska Medicaid managed care, and the six community college area names - consistent with general knowledge but not checked against DHHS or college sites in this pass.
- Tribal health facility names (Winnebago Comprehensive Healthcare System; Omaha and Ponca tribal health centers), NICC and Little Priest Tribal College status, and association names (NACO, League of Nebraska Municipalities, NCCA, NMA, NHA) - not individually checked.
- Whether Nebraska has any state clinical-laboratory licensure that Bill II's "specialized clinical laboratory licensure" could refer to - none found in Chapter 71, article 4, but a full search was not done.
