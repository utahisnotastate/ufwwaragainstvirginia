# West Virginia: validation notes

Checked: 2026-11-10 · File: [legislation/west-virginia.md](../legislation/west-virginia.md)

## Corrections applied

- **Bill I, title, article heading, section, and table**: new section "§29A-3-15a" -> "§29A-3-21". §29A-3-15a is occupied ("Disapproval of emergency rules ... by the Secretary of State; judicial review"); §29A-3-20 is the highest existing section in Article 3. The invented article heading "RULE MAKING AND PERMITTING REVIEW" was restored to the real heading "RULE MAKING." See open issue 2 on placement. Source: https://code.wvlegislature.gov/29A-3/
- **Bill I, title, section, and table**: new section "§30-1-24" -> "§30-1-28". §30-1-24 is occupied ("Use of criminal records as disqualification from authorization to practice"); the article runs through §30-1-27. Source: https://code.wvlegislature.gov/30-1/
- **Bill II, title, section, and table**: new section "§9-5-32" -> "§9-5-38". §9-5-32 is occupied ("Prior authorization"); the article runs through §9-5-37. Source: https://code.wvlegislature.gov/9-5/
- **Bill III, title, section, and table**: new section "§5A-6-4d" -> "§5A-6-4f". §5A-6-4d ("CIO responsibilities for information technology modernization") and §5A-6-4e are occupied. Source: https://code.wvlegislature.gov/5A-6/
- **All three bills**: effective date "July 1, 2026" -> "July 1, 2027" (next regular session convenes January 2027).
- **Context (local mandate bullet), memo, and fiscal analysis part II**: removed the citation to "W. Va. Code § 11-8-1 et seq." / "Chapter 11" as a local-mandate law, and the accompanying claim that a local fiscal note and state funding are required. Article 8 of Chapter 11 is the property tax levy article; §11-8-1 is a declaration about the Tax Limitation Amendment. Source: https://code.wvlegislature.gov/11-8-1/
- **Context (CON bullet) and memo pillar 2**: the safe harbor was described as "under § 16-2D-11", but the bill creates a new §16-2D-11a; both now say "a new W. Va. Code § 16-2D-11a". Executive order para. 3 now cites the article (§ 16-2D-1 et seq.) rather than § 16-2D-11, which is a list of exemptions that does not cover these devices. Source: https://code.wvlegislature.gov/16-2D/
- **Section-by-section table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent licensing standards", to match the bill text.
- **Executive order**: number "26-XX" -> "[NUMBER]"; signing date blanked.
- **Tone (context, memo, table, fiscal analysis, strategy)**: removed "minimal legislative friction", "triggers an immediate unfavorable fiscal note", "align with the West Virginia Hospital Association", "Preempts energy and industrial friction", "ensuring zero interference", "eliminates application processing backlogs", "Precludes bureaucratic delays", and the request for "Consent Calendars ... without recorded division or contested debate"; restored nested bullets in the strategy section.

## Open issues (suggested pull requests)

### 1. West Virginia enacted universal license recognition in 2025

- **Severity:** substantive
- **Where:** Bill I, §30-1-28 (as renumbered); memo pillar 1; table row "Bill I: § 2"
- **Problem:** §30-1-27, the "Universal Professional and Occupational Licensing Act of 2025" (2025 SB 458), already requires every Chapter 30 board to license, without examination, a new resident or relocating military spouse who holds a license in good standing in another state at the same practice level, subject to discipline, criminal-history, and fee conditions, with exclusions for the practice of law and federally overseen boards (https://code.wvlegislature.gov/30-1-27/). It has no "substantially equivalent standards" test and no issuance deadline. The draft's new section, with its "Notwithstanding any other provision of this code" clause and a substantial-equivalence test, would partly duplicate and partly cut back §30-1-27. The memo presents reciprocity as new.
- **Suggested PR:** Replace the new section with an amendment to §30-1-27 adding a 30-calendar-day decision deadline after a complete application, and rewrite the memo, table, and context to describe the change as a deadline added to the 2025 Act.

### 2. The permit shot-clock is placed in the rule-making article

- **Severity:** substantive
- **Where:** Bill I, §29A-3-21 (as renumbered)
- **Problem:** Article 3 of Chapter 29A governs rule making only (https://code.wvlegislature.gov/29A-3/). A deemed-approval rule for permit applications is not a rule-making provision; contested cases are in Article 5. Chapter 29A also does not apply uniformly to every agency. The bill says "sixty business days" while the memo, table, and executive order say "60-day".
- **Suggested PR:** Move the section to a new article of Chapter 29A (for example a new Article 8, "Permit Review Timelines") or to Chapter 5F, confirm the numbering with the code site, and use one time period throughout.

### 3. Existing CON exemptions already cover much of Bill II

- **Severity:** substantive
- **Where:** Bill II, §16-2D-11a; context bullet on CON; executive order para. 3
- **Problem:** West Virginia's CON program is active and does list "the acquisition of major medical equipment" and capital expenditures above the expenditure minimum as reviewable (https://code.wvlegislature.gov/16-2D-8/). But §16-2D-10 already exempts laboratory services and diagnostic imaging offered by private practices or ambulatory health care facilities "regardless of the cost" (https://code.wvlegislature.gov/16-2D-10/), and §16-2D-11(25) exempts the creation or expansion of a community-based nonprofit primary care organization with a community board and Health Resources and Services Administration approval, which describes a federally qualified health center (https://code.wvlegislature.gov/16-2D-11/). Low-cost screening devices would also fall far below the "major medical equipment" definition in §16-2D-2 (not opened; dollar threshold not confirmed). The phrase "new institutional health service" used in the draft is not the term used in §16-2D-8 ("proposed health services").
- **Suggested PR:** Recast §16-2D-11a as a clarifying amendment to §16-2D-10 (adding a subdivision), conform the wording to the defined terms in §16-2D-2 and §16-2D-8, and describe it in the memo as a clarification rather than a new exemption.

### 4. Reference to tribal clinical facilities

- **Severity:** minor
- **Where:** Bill II, §16-2D-11a(a)(3)
- **Problem:** The definition includes "a clinical facility operated by a recognized Indian tribe". West Virginia has no federally recognized tribes, and the item does not appear in the memo, table, or executive order. It appears to have been carried over from another state's draft. (Stated from general knowledge; not confirmed against the Bureau of Indian Affairs list in this pass.)
- **Suggested PR:** Delete the phrase or confirm that it is intended.

### 5. Stray reference to "chapter thirty-one"

- **Severity:** minor
- **Where:** Bill I, §30-1-28(b)
- **Problem:** The scope-of-practice saving clause refers to professions "governed under this chapter or chapter thirty-one of this code". Chapter 31 is the corporations chapter, not a licensing chapter. (Chapter title stated from general knowledge.)
- **Suggested PR:** Delete "or chapter thirty-one of this code".

### 6. Surplus transfers are sales under current law

- **Severity:** minor
- **Where:** Bill III, §5A-3-45a; executive order para. 2
- **Problem:** §5A-3-45 already lets the State Agency for Surplus Property transfer commodities between departments and sell them to county commissions, county boards of education, municipalities, and other eligible organizations at a price set with regard to market prices, with proceeds returned to the purchasing fund and handling fees under §5A-3-46 (https://code.wvlegislature.gov/5A-3-45/). The new section's "zero asset-transfer cost" rule departs from that scheme without saying so, and the executive order cannot by itself convert sales into free transfers.
- **Suggested PR:** Add "Notwithstanding §5A-3-45 and §5A-3-46 of this code" to the new section and soften executive order para. 2 to "to the extent permitted by §5A-3-45".

### 7. Facility retrofit exemption is unbounded

- **Severity:** minor
- **Where:** Bill III, §5A-6-4f (as renumbered)
- **Problem:** The section exempts retrofits from "supplementary state administrative and environmental reviews" without naming any review, and sits in the Office of Technology article. As written it could be read to reach State Fire Marshal or building reviews that Bill I takes care to preserve.
- **Suggested PR:** Name the specific reviews intended, add a saving clause for fire and life-safety review, or delete the section.

## Verified

- Article 2D of Chapter 16 (§16-2D-1 et seq.) is the Certificate of Need article and remains in force; §16-2D-11a does not exist - confirmed. Source: https://code.wvlegislature.gov/16-2D/
- Health Care Authority functions sit with the Department of Health - confirmed. Source: https://code.wvlegislature.gov/16-29B-2/
- §5A-3-45 governs disposition of surplus state property by the State Agency for Surplus Property; §5A-3-45a does not exist - confirmed. Sources: https://code.wvlegislature.gov/5A-3/ , https://code.wvlegislature.gov/5A-3-45/
- Article 6 of Chapter 5A (§5A-6-1 et seq.) is the Office of Technology article - confirmed. Source: https://code.wvlegislature.gov/5A-6/
- Article 5 of Chapter 9 is "Miscellaneous Provisions" and contains Bureau for Medical Services/Medicaid sections - confirmed. Source: https://code.wvlegislature.gov/9-5/
- Article 1 of Chapter 30 contains the general provisions for licensing boards - confirmed. Source: https://code.wvlegislature.gov/30-1/
- Article 3 of Chapter 29 is the Fire Prevention and Control Act and covers the State Fire Commission and State Fire Marshal - confirmed. Source: https://code.wvlegislature.gov/29-3/
- House committees on Government Organization, Health and Human Resources, and Finance exist - confirmed for 2025-2026. Source: https://www.wvlegislature.gov/committees/house/main.cfm
- Regular sessions begin the second Wednesday of January and run 60 days - confirmed via secondary source. Source: https://en.wikipedia.org/wiki/West_Virginia_Legislature

## Not verified

- W. Va. Const. art. VI, § 51 (Modern Budget Amendment), art. VII, and art. X - believed correctly cited; text not opened.
- Senate committee names (Government Organization, Health and Human Resources, Finance) - not opened; believed correct.
- Chapters 22, 22A, and 19 as the environmental protection, miners' health and safety, and agriculture chapters - not opened.
- "9 regional institutions" in the Community and Technical College System and the designation of West Virginia State University as an HBCU - not opened.
- Who prepares fiscal notes (the draft names the "Legislative Services Division / Budget Division") - not checked.
- "Under West Virginia law, any bill mandating local expenditures ... requires explicit state funding or authorization" (fiscal analysis, part II) - no such provision was found; the wrong citation was removed but the sentence was left.
- Final outcome of the 2026 CON repeal and exemption bills (HB 4917, HB 5096): the code site still shows Article 2D in force, but 2026 amendments to individual sections were not traced.
- Whether the Health Care Authority still operates under that name within the Department of Health.
- The default effective date rule (ninety days from passage) and whether the "(c) This section shall take effect" drafting form is acceptable to Legislative Services.
