# Illinois: validation notes

Checked: 2026-11-10 · File: [legislation/illinois.md](../legislation/illinois.md)

## Corrections applied

- **All three bill headers, memo, fiscal note**: "104TH GENERAL ASSEMBLY ... 2025 and 2026" -> "105TH GENERAL ASSEMBLY ... 2027 and 2028" (the 104th General Assembly's term ends in January 2027; bills introduced then belong to the 105th).
- **All bills and synopses, effective date**: "July 1, 2026" (past) -> "July 1, 2027".
- **Bill I, Section 5 (synopsis, text, table)**: new "5 ILCS 100/10-75" -> "5 ILCS 100/10-80". Section 10-75 already exists ("Service by email"); 10-80 is unoccupied. Source: https://www.ilga.gov/Documents/legislation/ilcs/documents/000501000K10-75.htm
- **Bill I, Section 10 (synopsis, text, table)**: new "20 ILCS 2105/2105-45" -> "20 ILCS 2105/2105-410". Section 2105-45 already exists ("Licenses and certificates for display"). The Law's sections currently run to 2105-405; 2105-410 returned no existing section. Sources: https://www.ilga.gov/Documents/legislation/ilcs/documents/002021050K2105-45.htm ; https://www.ilga.gov/Documents/legislation/ilcs/documents/002021050K2105-405.htm
- **Bill III, Section 5 (synopsis, text, cross-reference, table)**: new "30 ILCS 605/7.8" -> "30 ILCS 605/7.10". Sections 7.8 ("Public university surplus real estate") and 7.9 ("Surplus real property assessment; report") already exist. Sources: https://www.ilga.gov/Documents/legislation/ilcs/documents/003006050K7.8.htm ; https://www.ilga.gov/Documents/legislation/ilcs/documents/003006050K7.9.htm
- **Bill III, Section 10 (synopsis, text, table)**: new "20 ILCS 1370/1-45" -> "20 ILCS 1370/1-85". Section 1-45 already exists ("Grants for distance learning services"); the Act's last section is 1-80. Sources: https://www.ilga.gov/Documents/legislation/ilcs/documents/002013700K1-45.htm ; https://www.ilga.gov/Documents/legislation/ilcs/documents/002013700K1-80.htm
- **Memo**: "Medical Disciplinary Board" -> "Illinois State Medical Board" (the Medical Practice Act's former Section 7 board was repealed effective 1-1-23; Section 7.1 creates the Illinois State Medical Board). Sources: https://www.ilga.gov/Documents/legislation/ilcs/documents/022500600K7.1.htm ; https://www.ilga.gov/Documents/legislation/ilcs/documents/022500600K7.htm
- **Context bullet 3**: Department of Agriculture "under 510 ILCS" -> "under 505 ILCS (agriculture) and 510 ILCS (animals)" (Chapter 510 is the Animals chapter only).
- **Section-by-section table, Bill I**: "identical accreditation standards" -> "substantially equivalent licensing standards" (what the bill text says).
- **Strategy**: committee routing now says bills are assigned by the Senate Committee on Assignments and House Rules Committee and that committee names are those of the 104th General Assembly; "Governor's Legislative Floor Leaders" removed; list nesting repaired.
- **Editorial**: executive order number "2026-XX" and the "Issued/Filed November 1, 2026" lines replaced with blanks; overclaims toned down ("engineered to clear ... without ... contested floor debate", "avoiding municipal and county opposition", "eliminates", "aligns with the Illinois State Medical Society" as an implied endorsement, "without recorded division").

## Open issues (suggested pull requests)

### 1. The CON exemption covers equipment and sites the Health Facilities Planning Act does not reach

- **Severity:** substantive
- **Where:** Bill II, Section 5 (new 20 ILCS 3960/5.5); context bullet 2; memo pillar 2; executive order paragraph 3
- **Problem:** Under 20 ILCS 3960/3, "health care facilities" are listed categories (ambulatory surgical treatment centers, licensed hospitals, long-term care facilities, and similar), plus a room "housing major medical equipment ... whose project cost is in excess of the capital expenditure minimum". "Major medical equipment" is equipment that "costs in excess of the capital expenditure minimum", a multi-million-dollar, inflation-adjusted threshold (the definition recites \$3,000,000 for applicants other than hospitals and long-term care facilities). FQHCs, rural health clinics, and local health departments are not listed facility types, and point-of-care screening devices are nowhere near the threshold. No permit is required today, so the exemption changes nothing and the "CON barrier" framing in the context section is wrong. Source: https://www.ilga.gov/Documents/legislation/ilcs/documents/002039600K3.htm
- **Suggested PR:** Either drop Section 5 and keep Bill II as a Public Aid Code reimbursement bill (removing the cross-reference in new Section 5-5.32), or recast Section 5.5 as an express "for the avoidance of doubt" clarification and say so in the context section, memo, and executive order.

### 2. The Health Facilities Planning Act has pending amendments and a sunset

- **Severity:** minor
- **Where:** Bill II, Section 5
- **Problem:** Sections 3 and 5 of the Act are currently published in two versions ("before" and "after amendment by P.A. 104-557"), and the Act's sections are "scheduled to be repealed on December 31, 2029". A new Section 5.5 would be repealed with the rest of the Act unless the sunset is extended. Source: https://www.ilga.gov/Documents/legislation/ilcs/documents/002039600K5.htm
- **Suggested PR:** Draft against the post-P.A. 104-557 text and add "(Section scheduled to be repealed on December 31, 2029)" to the new section heading, as LRB would.

### 3. Bill I's shot-clock is placed in the contested-case article of the APA

- **Severity:** substantive
- **Where:** Bill I, Section 5 (new 5 ILCS 100/10-80)
- **Problem:** Article 10 of the Illinois Administrative Procedure Act governs administrative hearings (notice, evidence, service, licenses in contested cases under Section 10-65). A general deemed-approval deadline for permit applications is not a hearing procedure, and "standard revocation proceedings under this Act" has no referent because the APA does not itself authorize revocation of any agency's permits. Source: https://www.ilga.gov/Documents/legislation/ilcs/documents/000501000K10-65.htm
- **Suggested PR:** Have counsel choose the home for this section (a new APA article, or the Civil Administrative Code) and replace "revocation proceedings under this Act" with "under the law governing the permit". Define "completed application" and say which agencies are covered (the APA's definition of "agency" includes boards and constitutional officers' agencies that the Governor does not control).

### 4. Bill I's licensing section overrides every licensing Act with one sentence

- **Severity:** substantive
- **Where:** Bill I, Section 10 (new 20 ILCS 2105/2105-410)
- **Problem:** Illinois professions are licensed under separate Acts in Chapter 225, most of which have their own endorsement sections with profession-specific requirements. "Notwithstanding any other provision of law" in the Department of Professional Regulation Law would silently override all of them, and requires a fingerprint check for professions whose Acts do not currently authorize one. Whether Illinois already has a general expedited-endorsement provision elsewhere in the Law was not established in this pass (see Not verified).
- **Suggested PR:** Limit the new section to a processing deadline for endorsement applications "that meet the requirements of the applicable licensing Act", or list the Acts being amended; drop the blanket fingerprint requirement or tie it to Acts that already require one.

### 5. Fiscal analysis is attributed to the wrong office

- **Severity:** minor
- **Where:** Section 5 fiscal block; memo ("CGFA-format fiscal notes", now reworded); context bullet 1
- **Problem:** Under the Fiscal Note Act, a fiscal note is "prepared by such board, commission, department, agency, or other entity" that would receive or spend the money, at the sponsor's request. The Commission on Government Forecasting and Accountability does not issue general fiscal notes. Source: https://www.ilga.gov/Documents/legislation/ilcs/documents/002500500K2.htm
- **Suggested PR:** Retitle the block as an unofficial analysis with no agency letterhead, or model it on an agency fiscal note (HFS for Bill II, CMS/DoIT for Bill III) and a separate State Mandates Act note.

### 6. Executive order paragraph 3 and the Governor's reach over the Review Board

- **Severity:** minor
- **Where:** Companion Executive Order, paragraph 3
- **Problem:** The order asks IDPH and HFS to issue guidance that the equipment is "exempt from Certificate of Need requirements". Permits and exemptions under the Act are granted by the State Board, which "shall not delegate" that authority (20 ILCS 3960/5). Agencies can state that no permit is required under the existing definitions (issue 1), but cannot create an exemption. Source: https://www.ilga.gov/Documents/legislation/ilcs/documents/002039600K5.htm
- **Suggested PR:** Reword paragraph 3 to request that HFSRB publish an advisory statement on how the Section 3 definitions apply to this equipment.

### 7. Bill III, Section 10 waives unspecified reviews and sits in the wrong Act

- **Severity:** minor
- **Where:** Bill III, Section 10 (new 20 ILCS 1370/1-85)
- **Problem:** "Supplementary state administrative and environmental permitting reviews" names no statute, and a building-retrofit exemption for schools and municipal buildings does not belong in the Department of Innovation and Technology Act. Read broadly it conflicts with Bill I's preservation of State Fire Marshal review.
- **Suggested PR:** Name the reviews waived or delete the section; add an express saving clause for building, electrical, and fire codes.

### 8. "Health clinic operated by a recognized Indian tribe"

- **Severity:** minor
- **Where:** Bill II, new Section 5.5(a)(3)
- **Problem:** This clause was carried over from other states' drafts; the rest of the Illinois package (context, memo, table, order) never mentions tribal clinics.
- **Suggested PR:** Confirm whether any such clinic exists in Illinois; if not, delete the clause, otherwise mention it consistently.

## Verified

- Ill. Const. art. VIII, § 2 ("State Finance") and art. IX, § 9 ("State Debt") - confirmed. Sources: https://www.ilga.gov/commission/lrb/con8.htm ; https://www.ilga.gov/commission/lrb/con9.htm
- 20 ILCS 3960/5 requires a permit or exemption from the State Board to construct, modify, or establish a health care facility or acquire major medical equipment - confirmed. Source: https://www.ilga.gov/Documents/legislation/ilcs/documents/002039600K5.htm
- New numbers 20 ILCS 3960/5.5 and 305 ILCS 5/5-5.32 are unoccupied (5.4 exists; 5.5, 5.6, 5-5.30 to 5-5.33 return no section) - confirmed. Source: https://www.ilga.gov/Documents/legislation/ilcs/documents/002039600K5.4.htm
- State Mandates Act, 30 ILCS 805/6, provides for State reimbursement of local costs arising from certain mandates - confirmed. Source: https://www.ilga.gov/Documents/legislation/ilcs/documents/003008050K6.htm
- Medical Practice Act of 1987 is 225 ILCS 60/ - confirmed. Source: https://www.ilga.gov/Documents/legislation/ilcs/documents/022500600K7.1.htm
- 20 ILCS 1370/ is the Department of Innovation and Technology Act and 30 ILCS 605/ the State Property Control Act - confirmed by the sections opened above.

## Not verified

- Ill. Const. art. V, § 8 (Governor's supreme executive power) - not opened.
- Whether the Department of Professional Regulation Law or the Civil Administrative Code already contains a general endorsement or expedited-licensure provision that Bill I would duplicate - only Sections 2105-45, 2105-170, 2105-400, and 2105-405 were opened.
- Whether the State Property Control Act already gives schools, community colleges, or local governments a priority or donation channel for surplus computer equipment - Sections 7.7 to 7.9 were opened; the general transfer sections were not.
- That no section numbered above 2105-410 exists in the Department of Professional Regulation Law (2105-410 and 2105-420 returned nothing); LRB will assign the final number.
- Committee names (Senate Executive, Senate Public Health, Senate Appropriations, House State Government Administration, House Health Care Licenses) - not checked against ilga.gov; they will be reset for the 105th General Assembly in any case.
- "48 community colleges across 39 districts" - the ICCB page tried returned an error.
- 415 ILCS 5/ (Environmental Protection Act), 425 ILCS 25/ (Fire Investigation Act), 110 ILCS 805/ (Public Community College Act) titles - consistent with general knowledge, not opened.
- Existence and current names of the United Counties Council of Illinois, Illinois Health and Hospital Association, and Chicagoland Chamber of Commerce - not checked.
- Executive order numbering and the "Issued by the Governor / Filed by the Secretary of State" footer form - not checked against a published order.
