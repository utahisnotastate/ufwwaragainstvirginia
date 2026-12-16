# Known issues and suggested pull requests

This file lists problems that affect **every** jurisdiction's draft. Problems specific to one jurisdiction are
in [`issues/`](issues/), indexed at the bottom of this page.

Severity: **blocking** means a bill would be un-fileable, legally ineffective, or misleading as drafted;
**substantive** means it is wrong or weak in a way that changes the argument; **minor** is cosmetic.

Because all 54 drafts descend from one machine-written template, their mistakes are correlated. A wrong
assumption in one file is usually wrong in fifty. Fixing an issue below generally means a pull request per
jurisdiction, or one model-language pull request that others then adapt.

> **Status, 2026-11-22: this is now the legacy package.** The project's plan is in [ROADMAP.md](ROADMAP.md):
> a state dividend fund, Virginia first. The issues below remain accurate as a record of what is wrong with
> the three-bill drafts, but they will not be repaired jurisdiction by jurisdiction. Fix one if you intend to
> reuse that draft; otherwise put effort into the roadmap.

## Package-wide

### P-1. The fiscal analyses assert "\$0.00" without evidence

- **Severity:** blocking (for honest presentation)
- **Where:** every "Fiscal Analysis (Unofficial Draft)" section; repeated in memos and context sections.
- **Problem:** No budget office has scored these bills. The zero is an assertion. Bill II adds a Medicaid
  reimbursement, which is new spending unless offsetting savings actually appear. Bill I gives agencies
  deadlines without staff. Bill III has real costs for data sanitization, inventory, transport, and
  administration. "Net-positive" and "savings within 24 months" claims have no cited basis.
- **Suggested PR:** Replace each point estimate with stated assumptions and a range, cite a comparable
  official fiscal note from that state where one exists, and delete savings claims that have no source.
  Longer term: obtain a real fiscal note through a sponsoring legislator and link it.

### P-2. Constitutional compliance is claimed, not tested

- **Severity:** substantive
- **Where:** "Legal and Institutional Context" sections.
- **Problem:** The context sections conclude that each package satisfies balanced-budget, debt, gift-clause,
  and local-mandate provisions. These are a drafter's opinion. In particular, **single-subject rules** were
  never analyzed: Bill I joins agency permitting with occupational licensing, and Bill II joins facility
  regulation with Medicaid payment. In states that enforce single-subject and clear-title rules strictly, that
  pairing invites challenge.
- **Suggested PR:** Per jurisdiction, cite the single-subject and title provisions and either justify the
  pairing with case law or split Bill I and Bill II into separate bills.

### P-3. Strategy sections predict politics nobody has checked

- **Severity:** substantive
- **Where:** "Legislative Strategy and Committee Roadmap" sections.
- **Problem:** The drafts name associations (hospital associations, medical societies, chambers of commerce,
  municipal leagues) and describe how each will react. **No organization named in this repository has been
  consulted, and none has taken a position.** Committee referrals are educated guesses. Consent-calendar
  placement is a hope.
- **Suggested PR:** As real outreach happens, replace predictions with documented positions and links. Until
  then, phrase every stakeholder line as a question to ask, not an outcome.

### P-4. Officeholders and sessions go stale

- **Severity:** minor (recurring)
- **Where:** bill headings, effective dates, memo addressees.
- **Problem:** The originals named sitting governors and used 2025-2026 session labels. Names have been
  removed and session labels moved to the next regular session where that could be verified on 2026-11-10.
  Elections were held 2026-11-03; committee names, chairs, and session numbering change in January 2027.
- **Suggested PR:** Re-verify session designation, committee names, and effective-date conventions for your
  jurisdiction after its legislature organizes for 2027.

### P-5. Two jurisdictions are missing; one duplicate was dropped

- **Severity:** substantive
- **Problem:** There is no draft for **Connecticut** or **Kansas**. The source material contained two
  different Washington State drafts; the later one was kept.
- **Suggested PR:** Draft Connecticut and Kansas from scratch against their own codes (see
  [CONTRIBUTING.md](CONTRIBUTING.md)).
- **Status (2026-12-16):** Drafts added in [legislation/connecticut.md](legislation/connecticut.md) and
  [legislation/kansas.md](legislation/kansas.md), with notes in `issues/`. They carry the formula-transparency
  rule and a capped dividend or rebate, not the legacy three-bill package.

## Bill I: permitting timelines and licensing reciprocity

### I-1. "Administrative permit" is defined far too broadly

- **Severity:** blocking
- **Where:** Bill I, definition subsection.
- **Problem:** The definition reaches "any license, permit, certificate, registration, or operational
  authorization" needed to do business. Read literally, a bank charter, insurance license, liquor license,
  child-care license, health-facility license, gaming license, securities registration, or utility certificate
  would be deemed approved after 60 business days of agency silence. The carve-outs list a few agencies
  (environment, mining, building, fire) and miss everything else.
- **Suggested PR:** Invert the structure. Either enumerate the permit types the clock applies to, or add
  categorical exclusions for financial institutions, insurance, securities, health and child-care facilities,
  alcohol, cannabis, gaming, firearms, public utilities, and any program for which the legislature has set a
  different deadline.

### I-2. Deemed approval cannot reach federally delegated programs

- **Severity:** blocking
- **Where:** Bill I, exclusions subsection.
- **Problem:** States run Clean Air Act, Clean Water Act (NPDES), RCRA, Safe Drinking Water Act, surface
  mining, and other programs under federal delegation that requires an affirmative agency decision. The drafts
  exclude named state environmental titles, but delegated programs also sit in health, agriculture, and labor
  agencies. A default approval in a delegated program risks the delegation itself.
- **Suggested PR:** Add a general exclusion: "any permit issued under a program delegated, authorized, or
  approved under federal law, or for which federal law requires an affirmative determination."

### I-3. The clock is easy to stop and the "conditional approval" is undefined

- **Severity:** substantive
- **Where:** Bill I, operative subsection.
- **Problem:** The clock runs from a "completed application", but nothing says who decides completeness or by
  when, and any "formal written notice of application deficiency" stops it. An agency can issue deficiency
  notices indefinitely. On the other side, a permit "deemed conditionally approved, subject to post-issuance
  audit" raises questions the text does not answer: what the conditions are, whether rights vest, how the
  permit is revoked, and who is liable for harm in the interim. The drafts also ignore statutes that require
  public notice, comment, or a hearing before issuance.
- **Suggested PR:** Add a completeness-determination deadline (for example 15 business days, after which the
  application is complete by default), limit deficiency notices to one consolidated round, toll the clock for
  applicant delay and legally required hearings, and specify the legal status and revocation procedure for a
  default approval.

### I-4. Licensing reciprocity overlaps existing recognition laws and compacts

- **Severity:** substantive
- **Where:** Bill I, licensing section.
- **Problem:** More than half the states have enacted some form of universal license recognition since 2019,
  and most belong to interstate compacts (nursing, medicine, psychology, physical therapy, and others). Where
  such law exists, the draft section is duplicative or conflicting. Per-jurisdiction notes flag the specific
  statutes that were found.
- **Suggested PR:** Where a recognition statute exists, convert the section into an amendment of that statute
  (usually just adding the 30-day deadline). Everywhere, add: "This section does not supersede an interstate
  licensure compact to which this state is a party."

### I-5. "Any board" sweeps in professions the legislature may not control this way

- **Severity:** substantive
- **Where:** Bill I, licensing section.
- **Problem:** In most states the judiciary, not the legislature, governs admission to the bar; a statute
  directing "any licensing board" to license by endorsement may be void as applied to attorneys. The section
  also lacks a state-specific examination allowance (contractors, real estate, law-dependent professions), a
  residency or intent-to-practice condition, and a definition of "substantially equivalent".
- **Suggested PR:** Exclude professions regulated by the judicial branch, allow boards to require a
  jurisprudence examination on state law, and define who determines equivalence and on what record.

## Bill II: rural preventive diagnostics

### II-1. The device definition is not a recognized regulatory category

- **Severity:** blocking
- **Where:** Bill II, definition subsection.
- **Problem:** The source drafts defined the exempt equipment with an invented term ("cellular
  phase-conjugate imaging analyzers"). That phrase has been replaced with neutral wording ("optical imaging
  analyzers"), but the definition is still a list of loosely described technologies rather than a class a
  regulator can apply. "Metabolic diagnostic measurement devices" could describe a glucometer or an unproven
  wellness gadget.
- **Suggested PR:** Define the class by regulatory status and risk instead of by technology: for example,
  devices that are FDA cleared, approved, granted De Novo classification, or 510(k)-exempt for the screening
  use in question, that are non-invasive and emit no ionizing radiation. Have a clinician and a regulatory
  affairs specialist review the wording.

### II-2. "FDA registered" and "CLIA standards" do not mean what the drafts assume

- **Severity:** blocking
- **Where:** Bill II, definition subsection, FDA/CLIA clause.
- **Problem:** The drafts accept devices that are "cleared, approved, **or registered**" by FDA, **or**
  operated under CLIA standards. FDA establishment registration and device listing involve no review of
  safety or effectiveness. CLIA regulates laboratories that test human specimens; it does not authorize a
  device, and it does not apply at all to a device that takes no specimen. As written, an unreviewed device
  could qualify through either door. (The Massachusetts draft uses a laboratory-developed-test variant with
  the same weakness.)
- **Suggested PR:** Require FDA marketing authorization (or exemption from premarket notification) for the
  intended use, **and**, where the device tests a human specimen, a CLIA certificate appropriate to the test
  complexity. Remove "registered" and change "or" to "and".

### II-3. The exemption may be solving a problem that does not exist

- **Severity:** substantive
- **Where:** Bill II, exemption section; context sections.
- **Problem:** Certificate-of-need laws are generally triggered by new facilities, beds, specified high-cost
  services, or capital expenditures above a dollar threshold. Handheld or countertop screening devices in an
  existing clinic normally trigger none of these. In the dozen-plus states with no CON program, the drafts
  were re-aimed at facility licensing with the same uncertainty. No draft identifies a real case in which a
  clinic was blocked.
- **Suggested PR:** For each jurisdiction, cite the specific provision that captures such a device today. If
  there is none, either delete the exemption section or recast it explicitly as a clarification, and move the
  bill's weight to the reimbursement section.

### II-4. A state cannot add Medicaid reimbursement by statute alone

- **Severity:** blocking
- **Where:** Bill II, Medicaid section.
- **Problem:** New Medicaid coverage or payment methodology requires a State Plan Amendment or waiver approved
  by CMS. Federally qualified health centers and rural health clinics are generally paid a per-visit
  prospective rate, so a new billing code for a screening done during a visit may produce no additional
  payment at all. "Must be budget-neutral" is an instruction, not a mechanism. In the territories, federal
  Medicaid funding is capped by statute, so any new benefit competes with existing ones.
- **Suggested PR:** Make the section contingent on CMS approval and on appropriation; direct the agency to
  submit a State Plan Amendment; address how the payment interacts with FQHC/RHC encounter rates; require a
  cost and utilization report to the legislature after two years.

### II-5. No evidence standard for what gets reimbursed

- **Severity:** substantive
- **Where:** Bill II, Medicaid section.
- **Problem:** The drafts assume early screening reduces hospital spending. Screening with tests that lack
  validated accuracy can raise costs through false positives and follow-up work. Nothing ties reimbursement to
  clinical evidence.
- **Suggested PR:** Limit reimbursement to screenings with a U.S. Preventive Services Task Force
  recommendation or an evidence determination by the state Medicaid agency's clinical advisory body.

## Bill III: surplus computing hardware

### III-1. Federally funded and leased equipment cannot simply be redirected

- **Severity:** blocking
- **Where:** Bill III, transfer mandate.
- **Problem:** Equipment bought with federal grant funds is subject to federal disposition rules
  (2 CFR 200.313 and agency-specific terms). Much state data-center equipment is leased, vendor-owned, or
  subject to buy-back contracts. A blanket mandate to transfer "all" retired hardware conflicts with both.
  Several drafts' executive orders also direct agencies to "immediately halt" sales, which may breach existing
  surplus or recycling contracts.
- **Suggested PR:** Limit the program to state-owned equipment "to the extent permitted by federal law, grant
  conditions, and existing contracts", and drop "immediately halt".

### III-2. "Zero cost" ignores what old servers cost to run

- **Severity:** substantive
- **Where:** Bill III and fiscal analyses.
- **Problem:** Retired enterprise servers and GPUs are expensive to power, cool, license, and support, and are
  often retired because they are no longer worth running. A free transfer can be a net cost to a rural school.
  The drafts treat every transfer as a gain.
- **Suggested PR:** Make acceptance voluntary on written request by the recipient, require the transferring
  agency to disclose age, power draw, and support status, and let the surplus agency decline to list equipment
  below a minimum specification.

### III-3. The data-sanitization wording misreads NIST SP 800-88

- **Severity:** substantive
- **Where:** Bill III, sanitization clause.
- **Problem:** Most drafts require "cryptographic sanitization in conformance with NIST Special Publication
  800-88". The publication defines three outcomes (Clear, Purge, Destroy). Cryptographic erase is one Purge
  technique and is valid only where encryption was correctly applied for the life of the media.
- **Suggested PR:** "sanitized at the Purge level or higher in accordance with the current revision of NIST
  Special Publication 800-88, with a certificate of sanitization retained by the transferring agency".

### III-4. The environmental-review exemption is vague and probably unnecessary

- **Severity:** substantive
- **Where:** Bill III, facility retrofit section.
- **Problem:** The drafts exempt server-room retrofits from "supplementary state environmental review".
  Interior electrical work in an existing building rarely triggers environmental review in the first place,
  and the wording could be read to waive more than intended. Building, electrical, and fire codes must still
  apply and the text should say so.
- **Suggested PR:** Delete the section, or narrow it to a named statute and add "Nothing in this section
  exempts any work from applicable building, electrical, or fire codes."

### III-5. Independent institutions and constitutional limits on transfers

- **Severity:** substantive
- **Where:** Bill III, scope and recipient list.
- **Problem:** Public universities, the judiciary, and separately elected constitutional officers often hold
  independent authority over their own property; a central surplus mandate may not bind them. Some recipient
  lists include tribal colleges or other entities that are not arms of the state, which is where gift-clause
  and anti-donation provisions actually bite. E-waste statutes may also apply.
- **Suggested PR:** Per jurisdiction, confirm which entities the surplus agency can bind, make participation
  by independent institutions voluntary, and document the legal basis for each non-state recipient.

### III-6. Emergency and immediate-effect clauses

- **Severity:** substantive
- **Where:** Bill III, final section.
- **Problem:** Many drafts make Bill III effective on passage. Most constitutions require a supermajority and
  a stated emergency for that. Nothing about surplus computers is an emergency.
- **Suggested PR:** Use the jurisdiction's ordinary effective date.

## Companion executive orders

### E-1. The draft orders exceed what an executive order can do

- **Severity:** blocking
- **Where:** every "Companion Executive Order (Draft)".
- **Problem:** An executive order cannot exempt anything from a statute. The orders direct health agencies to
  issue guidance that screening devices are "exempt from" certificate-of-need review; that is lawful only if
  the statute already reads that way (see II-3). They impose "binding" review deadlines that the governor may
  lack authority to make binding on applicants' legal rights. They purport to direct independent boards and
  separately elected officials. In D.C. and the territories the executive's order-making power differs again.
- **Suggested PR:** Recast each order as management direction within the executive's own agencies: review
  current processing times and publish them; report which statutes, if any, capture point-of-care devices;
  inventory retired hardware and offer it to public institutions under existing surplus law.

## Index of per-jurisdiction notes

<!-- INDEX:START -->

Counts as of the 2026-11-10 validation pass. Totals: 622 corrections applied, 335 open issues (49 blocking), 369 items that could not be verified.

| Jurisdiction | Draft | Notes | Corrections applied | Open issues | Blocking | Not verified |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Alabama | [draft](legislation/alabama.md) | [notes](issues/alabama.md) | 9 | 5 | 2 | 6 |
| Alaska | [draft](legislation/alaska.md) | [notes](issues/alaska.md) | 8 | 7 | 0 | 6 |
| American Samoa | [draft](legislation/american-samoa.md) | [notes](issues/american-samoa.md) | 13 | 7 | 1 | 8 |
| Arizona | [draft](legislation/arizona.md) | [notes](issues/arizona.md) | 13 | 7 | 1 | 6 |
| Arkansas | [draft](legislation/arkansas.md) | [notes](issues/arkansas.md) | 18 | 7 | 1 | 8 |
| California | [draft](legislation/california.md) | [notes](issues/california.md) | 8 | 8 | 2 | 5 |
| Colorado | [draft](legislation/colorado.md) | [notes](issues/colorado.md) | 13 | 6 | 0 | 8 |
| Delaware | [draft](legislation/delaware.md) | [notes](issues/delaware.md) | 11 | 7 | 1 | 6 |
| District of Columbia | [draft](legislation/district-of-columbia.md) | [notes](issues/district-of-columbia.md) | 13 | 6 | 1 | 6 |
| Florida | [draft](legislation/florida.md) | [notes](issues/florida.md) | 12 | 7 | 1 | 7 |
| Georgia | [draft](legislation/georgia.md) | [notes](issues/georgia.md) | 12 | 6 | 0 | 7 |
| Guam | [draft](legislation/guam.md) | [notes](issues/guam.md) | 14 | 5 | 1 | 7 |
| Hawaii | [draft](legislation/hawaii.md) | [notes](issues/hawaii.md) | 12 | 7 | 1 | 6 |
| Idaho | [draft](legislation/idaho.md) | [notes](issues/idaho.md) | 12 | 6 | 1 | 7 |
| Illinois | [draft](legislation/illinois.md) | [notes](issues/illinois.md) | 11 | 8 | 0 | 9 |
| Indiana | [draft](legislation/indiana.md) | [notes](issues/indiana.md) | 8 | 7 | 1 | 9 |
| Iowa | [draft](legislation/iowa.md) | [notes](issues/iowa.md) | 13 | 7 | 0 | 10 |
| Kentucky | [draft](legislation/kentucky.md) | [notes](issues/kentucky.md) | 8 | 7 | 2 | 8 |
| Louisiana | [draft](legislation/louisiana.md) | [notes](issues/louisiana.md) | 7 | 6 | 1 | 8 |
| Maine | [draft](legislation/maine.md) | [notes](issues/maine.md) | 12 | 7 | 0 | 6 |
| Maryland | [draft](legislation/maryland.md) | [notes](issues/maryland.md) | 10 | 6 | 2 | 6 |
| Massachusetts | [draft](legislation/massachusetts.md) | [notes](issues/massachusetts.md) | 9 | 6 | 0 | 7 |
| Michigan | [draft](legislation/michigan.md) | [notes](issues/michigan.md) | 10 | 7 | 1 | 7 |
| Minnesota | [draft](legislation/minnesota.md) | [notes](issues/minnesota.md) | 15 | 7 | 1 | 7 |
| Mississippi | [draft](legislation/mississippi.md) | [notes](issues/mississippi.md) | 7 | 6 | 2 | 8 |
| Missouri | [draft](legislation/missouri.md) | [notes](issues/missouri.md) | 7 | 7 | 1 | 6 |
| Montana | [draft](legislation/montana.md) | [notes](issues/montana.md) | 10 | 5 | 1 | 7 |
| Nebraska | [draft](legislation/nebraska.md) | [notes](issues/nebraska.md) | 15 | 7 | 2 | 4 |
| Nevada | [draft](legislation/nevada.md) | [notes](issues/nevada.md) | 16 | 6 | 1 | 6 |
| New Hampshire | [draft](legislation/new-hampshire.md) | [notes](issues/new-hampshire.md) | 13 | 6 | 0 | 6 |
| New Jersey | [draft](legislation/new-jersey.md) | [notes](issues/new-jersey.md) | 15 | 6 | 1 | 6 |
| New Mexico | [draft](legislation/new-mexico.md) | [notes](issues/new-mexico.md) | 17 | 6 | 1 | 6 |
| New York | [draft](legislation/new-york.md) | [notes](issues/new-york.md) | 13 | 6 | 1 | 6 |
| North Carolina | [draft](legislation/north-carolina.md) | [notes](issues/north-carolina.md) | 13 | 6 | 2 | 5 |
| North Dakota | [draft](legislation/north-dakota.md) | [notes](issues/north-dakota.md) | 11 | 4 | 0 | 7 |
| Northern Mariana Islands | [draft](legislation/northern-mariana-islands.md) | [notes](issues/northern-mariana-islands.md) | 12 | 4 | 0 | 7 |
| Ohio | [draft](legislation/ohio.md) | [notes](issues/ohio.md) | 13 | 5 | 0 | 7 |
| Oklahoma | [draft](legislation/oklahoma.md) | [notes](issues/oklahoma.md) | 17 | 6 | 1 | 8 |
| Oregon | [draft](legislation/oregon.md) | [notes](issues/oregon.md) | 10 | 6 | 1 | 6 |
| Pennsylvania | [draft](legislation/pennsylvania.md) | [notes](issues/pennsylvania.md) | 11 | 6 | 2 | 7 |
| Puerto Rico | [draft](legislation/puerto-rico.md) | [notes](issues/puerto-rico.md) | 12 | 5 | 2 | 7 |
| Rhode Island | [draft](legislation/rhode-island.md) | [notes](issues/rhode-island.md) | 14 | 6 | 0 | 6 |
| South Carolina | [draft](legislation/south-carolina.md) | [notes](issues/south-carolina.md) | 9 | 4 | 1 | 6 |
| South Dakota | [draft](legislation/south-dakota.md) | [notes](issues/south-dakota.md) | 7 | 5 | 0 | 6 |
| Tennessee | [draft](legislation/tennessee.md) | [notes](issues/tennessee.md) | 8 | 6 | 1 | 6 |
| Texas | [draft](legislation/texas.md) | [notes](issues/texas.md) | 7 | 6 | 3 | 6 |
| U.S. Virgin Islands | [draft](legislation/u-s-virgin-islands.md) | [notes](issues/u-s-virgin-islands.md) | 14 | 6 | 2 | 7 |
| Utah | [draft](legislation/utah.md) | [notes](issues/utah.md) | 9 | 4 | 0 | 5 |
| Vermont | [draft](legislation/vermont.md) | [notes](issues/vermont.md) | 14 | 7 | 1 | 6 |
| Virginia | [draft](legislation/virginia.md) | [notes](issues/virginia.md) | 15 | 8 | 0 | 9 |
| Washington | [draft](legislation/washington.md) | [notes](issues/washington.md) | 15 | 8 | 1 | 7 |
| West Virginia | [draft](legislation/west-virginia.md) | [notes](issues/west-virginia.md) | 10 | 7 | 0 | 9 |
| Wisconsin | [draft](legislation/wisconsin.md) | [notes](issues/wisconsin.md) | 7 | 6 | 1 | 9 |
| Wyoming | [draft](legislation/wyoming.md) | [notes](issues/wyoming.md) | 10 | 6 | 0 | 8 |

<!-- INDEX:END -->
