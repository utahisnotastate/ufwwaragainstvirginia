# Maine: UHI Foundations Package

> **Status: unofficial public draft.** This is model legislation and supporting analysis prepared by open-source contributors. It has **not** been reviewed, endorsed, issued, or certified by any official, agency, or legislative office named below, and it is not legal advice. Statutory citations, fiscal claims, and procedural details must be independently verified before filing. Known problems are tracked in [ISSUES.md](../ISSUES.md); corrections are welcome via pull request (see [CONTRIBUTING.md](../CONTRIBUTING.md)).
>
> **Legacy package.** This three-bill draft is from the project's first release and is no longer its plan. The current plan, a state dividend fund starting in Virginia, is in [ROADMAP.md](../ROADMAP.md).

## 1. Legal and Institutional Context

This package is intended to establish groundwork for Universal High Income (UHI), public computational infrastructure, and faster administrative processing across the State of Maine. The statutory mechanisms are drafted against the **Maine Revised Statutes (M.R.S.)**, the **Constitution of Maine**, and the institutional structure of the Pine Tree State:

- **Constitutional Debt Limit & State Mandate Protections (Me. Const. art. IX, § 14 & § 21):** Article IX, Section 14 of the Maine Constitution limits the creation of state debt without voter referendum, while Section 21 (adopted to curb unfunded state mandates) prohibits the State from requiring local units of government to expand or modify activities necessitating local expenditures unless the State annually funds at least 90% or the Legislature passes a 2/3 Mandate Preamble. Any bill introducing recurring General Fund liabilities or municipal mandates triggers scrutiny from the **Office of Fiscal and Program Review (OFPR)** and the Joint Standing Committee on Appropriations and Financial Affairs. This legislative package is designed to have a **\$0.00 net General Fund appropriation impact** and is intended to impose no mandates on municipalities, School Administrative Units (SAUs), or plantation governments.
- **Navigating the Maine Certificate of Need Act of 2002 (22 M.R.S. c. 103-A):** Maine regulates health care capital expenditures, major medical equipment, and new institutional health services through the **Department of Health and Human Services (DHHS)**, Division of Licensing and Certification, under **22 M.R.S. § 329**. To address likely hospital-network concerns, this package creates an explicit statutory safe harbor under **22 M.R.S. § 329(2-A)(B)** clarifying that non-invasive, point-of-care cellular, bio-impedance, and metabolic diagnostic screening instrumentation operated in Federally Qualified Health Centers (FQHCs), certified rural health centers, tribal health centers, and municipal clinics does not constitute major medical equipment or a new health service requiring a Certificate of Need (CON).
- **Preservation of DEP, LUPC, Agriculture, and Fire Safety Authorities:** Maine’s economic foundation is deeply intertwined with forestry, marine fisheries, clean energy, paper manufacturing, and outdoor heritage. The administrative permitting shot-clock preserves the regulatory authority of the **Department of Environmental Protection (DEP)** under **38 M.R.S.** (including the Natural Resources Protection Act, Site Location of Development Act, and air/water discharge licenses), the **Land Use Planning Commission (LUPC)** under **12 M.R.S. c. 206-A** for unorganized territories, the **Department of Agriculture, Conservation and Forestry (DACF)**, and life-safety building examinations conducted under the **Office of the State Fire Marshal** pursuant to **25 M.R.S. c. 315**.
- **Professional Licensing Reciprocity & OPOR Modernization:** Under **10 M.R.S. § 8003** and **32 M.R.S.**, the **Department of Professional and Financial Regulation (DPFR)**, Office of Professional and Occupational Regulation (OPOR), oversees occupational boards. This package establishes a 30-day expedited reciprocity credential for skilled trades, marine engineering, and healthcare professionals moving to Maine who hold active licenses in good standing from other states, expanding workforce pipelines without reducing board oversight.
- **Surplus Educational Compute & MCCS / UMS Integration:** Decommissioned enterprise servers, GPU processing nodes, and networking equipment managed by the **Department of Administrative and Financial Services (DAFS)**, Bureau of General Services (BGS) Central Services under **5 M.R.S. c. 155-A** and the **Office of Information Technology (MaineIT)** under **5 M.R.S. c. 163** are routed directly to the **Maine Community College System (MCCS - 7 campuses)**, the **University of Maine System (UMS - 7 universities)**, the **Maine Maritime Academy**, and rural Title I school administrative units at zero asset-transfer cost.

## 2. Transmittal Memorandum (Draft)

```text
MEMORANDUM FOR TRANSMISSION

TO:
  • Office of the Governor
  • Chief of Staff, Office of the Governor (1 State House Station, Augusta, ME 04333)
  • Legal Counsel to the Governor & Director of Policy
  • Legislative Affairs Directorate, Office of the Governor

FROM:
  UHI Open Legislation Project (public contributors)

DATE:
  November 1, 2026

SUBJECT:
  STATUTORY TRANSMITTAL: State of Maine Administrative Efficiency, Rural Health Diagnostic Freedom,
  and Higher Education Compute Modernization Package (zero-fiscal-impact / Article IX Compliant)
```

**Dear Governor and Senior Executive Advisors:**

Enclosed for the review of the Governor’s Policy Team and possible introduction in the 133rd Maine Legislature is a three-pillar statutory and executive package, drafted to be budget-neutral, with three aims: reducing administrative delay for Maine small businesses and expanding clean-tech/maritime trades, expanding point-of-care preventive health capabilities across rural and coastal communities, and equipping the Maine Community College System (MCCS) and University of Maine System (UMS) with enterprise-grade computational infrastructure at zero acquisition cost.

This legislative package is designed to be suitable for bipartisan consideration in both the Maine Senate and House of Representatives. It is drafted to require **\$0.00 in new State General Fund appropriations**, to create no unfunded municipal mandates under Article IX, Section 21 of the Maine Constitution, to preserve the natural resource and coastal standards enforced by the Department of Environmental Protection (DEP) and Land Use Planning Commission (LUPC), and to leave intact the clinical scope-of-practice standards established by the Board of Licensure in Medicine.

### The Three Legislative Pillars

#### 1. The Maine Administrative Procedure Modernization and Occupational Reciprocity Act

- **Statutory Targets:** 5 M.R.S. c. 375 (Maine Administrative Procedure Act) and 10 M.R.S. § 8003 (Department of Professional and Financial Regulation).
- **Mechanism:** Enforces a binding 60-day "deemed approved" administrative review standard for commercial, trade, and operational permits that face executive agency backlogs. Establishes an expedited 30-day credentialing reciprocity standard for licensed skilled trade, industrial, and healthcare professionals moving into Maine who hold unrestricted licenses in good standing from other states.
- **Statutory Safeguards:** Explicitly exempts DEP environmental protection permits (38 M.R.S.), LUPC land use determinations in unorganized territories (12 M.R.S.), water classification certifications, and State Fire Marshal life-safety structural building inspections under 25 M.R.S.

#### 2. The Rural Health Preventive Diagnostics and CON Modernization Act

- **Statutory Targets:** 22 M.R.S. c. 103-A (Maine Certificate of Need Act of 2002) and 22 M.R.S. c. 855 (MaineCare).
- **Mechanism:** Enacts an explicit statutory exemption under 22 M.R.S. § 329(2-A)(B) clarifying that non-invasive, point-of-care cellular, optical, and metabolic diagnostic screening instrumentation operated in Federally Qualified Health Centers (FQHCs), certified rural health centers, and tribal health clinics does not require a Certificate of Need (CON) from DHHS. Directs the Office of MaineCare Services to integrate preventive screenings into value-based outpatient reimbursement models to curb long-term state expenditures on end-stage chronic cardiovascular, renal, and metabolic disease.

#### 3. The Maine Educational Compute and Surplus Hardware Redistribution Act

- **Statutory Targets:** 5 M.R.S. c. 155-A (Central Fleet Management and Central Services) and 5 M.R.S. c. 163 (Office of Information Technology).
- **Mechanism:** Mandates that the Department of Administrative and Financial Services (DAFS) Bureau of General Services and MaineIT sanitize and divert decommissioned, functional state enterprise-class server racks, GPU clusters, and high-throughput networking switches to MCCS campuses, UMS engineering departments, Maine Maritime Academy, and rural school administrative units at zero asset-transfer cost prior to public auction or electronic scrap disposal.

The complete statutory bills, section-by-section analysis, unofficial draft fiscal analysis, and draft companion Executive Order follow below.

## 3. Draft Bills (Maine Revised Statutes Format)

### Bill I: Administrative Modernization and Occupational Reciprocity

```text
STATE OF MAINE

IN THE YEAR OF OUR LORD
TWO THOUSAND TWENTY-SEVEN

An Act To Modernize Administrative Permitting Procedures and Establish
Expedited Occupational Licensing Reciprocity for Qualified Practitioners

Be it enacted by the People of the State of Maine as follows:

Sec. 1. 5 MRSA §10006 is enacted to read:

§10006. Expedited agency review of administrative permits; conditional approval

1. Definition. As used in this section, "administrative permit" means any license,
permit, certificate or operational authorization issued by a department or agency
of the Executive Branch necessary to engage in lawful commercial business, trade
operations or municipal facility construction within the State.

2. Review period and conditional approval. Except as provided in subsection 3,
if a state licensing or permitting agency fails to issue a final written determination,
conditional approval or formal written notice of application deficiency within 60
business days following receipt of a completed application for an administrative
permit, the permit is deemed conditionally approved by operation of law, subject to
subsequent post-issuance safety verification, regulatory compliance audit and
standard revocation proceedings under this chapter.

3. Exclusions. The provisions of subsection 2 do not apply to:
    A. Permits, licenses, approvals or certifications issued by the Department of
       Environmental Protection pursuant to Title 38;
    B. Land use permits or guidance determinations issued by the Maine Land Use Planning
       Commission pursuant to Title 12, chapter 206-A;
    C. Water quality certifications, waste discharge licenses or hazardous waste approvals; or
    D. Plan reviews and life-safety building inspections conducted by the Office of the
       State Fire Marshal pursuant to Title 25, chapter 315.

Sec. 2. 10 MRSA §8003, sub-§5-A, ¶H is enacted to read:

H. Notwithstanding any provision of law to the contrary, an occupational, trade or
professional board or commission within the department or affiliated with the Office
of Professional and Occupational Regulation shall issue an expedited license by endorsement
within 30 calendar days after receipt of a complete application, fee and background check
to any applicant who:
    (1) Holds an active, unrestricted license in good standing issued by another state,
        district or territory of the United States with substantially equivalent licensing
        standards;
    (2) Successfully satisfies statutory state and federal criminal history record check
        requirements through the Department of Public Safety, State Bureau of Identification; and
    (3) Has no pending disciplinary investigations, unresolved formal complaints or
        unsatisfied adverse administrative orders against the credential in any jurisdiction.
Nothing in this paragraph may be construed to alter or expand the statutory scope of practice
for any profession governed under this Title or Title 32.

Sec. 3. Effective date. This Act takes effect 90 days after adjournment of the legislature.
```

### Bill II: Rural Health Preventive Diagnostics and CON Exemption

```text
STATE OF MAINE

IN THE YEAR OF OUR LORD
TWO THOUSAND TWENTY-SEVEN

An Act To Exempt Point-of-care Noninvasive Health Diagnostic Screening
Equipment from Certificate of Need Review and To Provide MaineCare Reimbursement

Be it enacted by the People of the State of Maine as follows:

Sec. 1. 22 MRSA §329, sub-§2-A, ¶B, as amended by PL 2011, c. 424, Pt. A, §3, is further
amended to read:

B. The following acquisitions of major medical equipment do not require a certificate of need:
    (1) Major medical equipment being replaced by the owner;
    (2) The use of major medical equipment on a temporary basis in the case of a natural
        disaster, major accident or major medical equipment failure; and
    (3) Point-of-care noninvasive diagnostic screening equipment deployed by a federally
        qualified health center, a certified rural health clinic, a tribal health clinic or
        a municipal health department. For purposes of this subparagraph, "point-of-care
        noninvasive diagnostic screening equipment" means bioimpedance sensors, optical imaging
        analyzers and metabolic diagnostic measurement devices cleared or registered by the United States Food and Drug Administration or operated in
        accordance with Clinical Laboratory Improvement Amendments (CLIA) standards that perform
        screening without ionizing radiation, surgical tissue incision or invasive physical penetration.

Sec. 2. 22 MRSA §3174-QQQ is enacted to read:

§3174-QQQ. MaineCare reimbursement for preventive cellular and metabolic screening

1. Reimbursement standards. The department shall establish value-based reimbursement
standards under the MaineCare program for noninvasive metabolic and cellular function
clinical screenings conducted pursuant to section 329, subsection 2-A, paragraph B,
subparagraph (3).

2. Budget neutrality. The reimbursement methodology established under this section must be
budget-neutral and designed to reduce aggregate state MaineCare expenditures by identifying
early-stage chronic metabolic, cardiovascular and renal degradation, thereby mitigating
avoidable emergency department visits, rural medical air transport costs and acute inpatient
hospital admissions.

3. Scope of practice preserved. Nothing in this section may be construed to alter or expand
the statutory scope of practice of any healthcare professional licensed under Title 32.

Sec. 3. Effective date. This Act takes effect 90 days after adjournment of the legislature.
```

### Bill III: Technical Education Compute and Hardware Redistribution

```text
STATE OF MAINE

IN THE YEAR OF OUR LORD
TWO THOUSAND TWENTY-SEVEN

An Act To Establish the Maine Technical Education and Municipal
Hardware Redistribution Program and To Provide for the Transfer of Surplus
State Computing Equipment

Be it enacted by the People of the State of Maine as follows:

Sec. 1. 5 MRSA §1829-A is enacted to read:

§1829-A. Maine Technical Education and Municipal Hardware Redistribution Program

1. Program established. The Department of Administrative and Financial Services, Bureau of
General Services, Central Services, in coordination with the Office of Information Technology,
shall establish and administer the Maine Technical Education and Municipal Hardware
Redistribution Program.

2. Hardware eligibility and sanitization. Whenever an executive branch department, agency,
constitutional office or public higher education institution retires operational, functional
enterprise-grade computing architecture—including server racks, GPU processing arrays,
high-density storage arrays and network switches—the agency shall:
    A. Certify that all digital storage media has undergone cryptographic sanitization in
       conformance with National Institute of Standards and Technology (NIST) Special
       Publication 800-88 guidelines;
    B. Inventory the operational hardware on an intra-state hardware redeployment registry; and
    C. Make all listed assets available for priority acquisition at zero asset-transfer cost
       prior to any public auction, third-party liquidation or scrap disposal under this chapter.

3. Allocation priority. Priority allocation under subsection 2, paragraph C must be awarded in
the following order:
    A. Campuses within the Maine Community College System for technical workforce training,
       computer science and industrial robotics laboratories;
    B. Constituent campuses within the University of Maine System and Maine Maritime Academy;
    C. School administrative units serving high concentrations of rural or Title I public schools; and
    D. Municipalities and plantation governments seeking computational resources for local water
       infrastructure automation, utility grid monitoring and emergency management operations.

4. Facility retrofit exemption. The internal physical installation, electrical connection or
facility retrofitting of existing public educational buildings and municipal structures to house
computing hardware acquired pursuant to this section is exempt from supplementary state administrative
and environmental reviews under Title 38.

Sec. 2. Effective date. This Act takes effect 90 days after adjournment of the legislature.
```

## 4. Section-by-Section Legal and Policy Analysis

| Proposal & Section | M.R.S. Target | Operational Impact in Maine | Guardrails & Protections |
| --- | --- | --- | --- |
| Bill I: § 1 | 5 MRS §10006 | Establishes a 60-day deemed-approved administrative shot-clock on commercial, industrial, and operational permits across executive agencies. | Explicitly isolates and preserves DEP environmental permitting (38 M.R.S.), LUPC land-use jurisdiction in unorganized territories (12 M.R.S.), and State Fire Marshal life-safety checks (25 M.R.S.). |
| Bill I: § 2 | 10 MRS §8003(5-A)(H) | Mandates 30-day professional licensing reciprocity under DPFR/OPOR for qualified out-of-state trade, technical, and healthcare workers moving to Maine. | Requires verified good standing, SBI/FBI criminal history record clearance, and substantially equivalent licensing standards; leaves licensing board disciplinary and investigatory powers intact. |
| Bill II: § 1 | 22 MRS §329(2-A)(B) | Statutorily exempts point-of-care, non-invasive cellular and metabolic diagnostic screening in FQHCs, rural clinics, and tribal health centers from Certificate of Need (CON) review. | Restricted strictly to non-invasive devices (no incisions, no ionizing radiation); leaves professional scope-of-practice law unchanged. |
| Bill II: § 2 | 22 MRS §3174-QQQ | Directs Office of MaineCare Services to reimburse preventive cellular/metabolic screenings under value-based outpatient payment models. | Required to be budget-neutral; intended to reduce avoidable emergency department visits and acute inpatient hospital admissions. |
| Bill III: § 1 | 5 MRS §1829-A | Directs BGS Central Services and MaineIT to route decommissioned enterprise servers to MCCS campuses, UMS institutions, and rural SAUs before scrap liquidation. | Should reduce hardware costs for technical college workforce programs and state surplus storage and e-waste disposal fees; requires NIST 800-88 sanitization. |

## 5. Fiscal Analysis (Unofficial Draft)

```text
[UNOFFICIAL DRAFT ANALYSIS PREPARED BY PROJECT CONTRIBUTORS - NOT ISSUED, REVIEWED,
 OR CERTIFIED BY THE OFFICE(S) NAMED BELOW]

STATE OF MAINE - 133RD MAINE LEGISLATURE
OFFICE OF FISCAL AND PROGRAM REVIEW (OFPR)
STATE HOUSE, AUGUSTA, MAINE

FISCAL NOTE & STATE MANDATE ASSESSMENT

I. STATE FISCAL IMPACT SUMMARY
  • General Fund Impact: $0.00 (Net-Neutral).
      - Administrative 60-day permitting timelines reduce agency processing backlog overhead
        within existing departmental operating allocations under DAFS guidelines.
      - Rural preventive diagnostic screening reduces downstream acute inpatient hospital
        claims funded through the Office of MaineCare Services, protecting General Fund balances.
  • Higher Education & Community College Relief: Net-Positive.
      - Institutions within the Maine Community College System (MCCS), UMS campuses, and
        rural SAUs receive operational enterprise computing hardware at zero acquisition cost,
        offsetting capital equipment requests.
      - State server sanitization and internal redeployment eliminates third-party electronic
        waste processing fees and warehouse storage charges under the Bureau of General Services.
  • State Debt & Constitutional Borrowing Constraints (Me. Const. art. IX, § 14):
      - Incurs zero state debt, authorizes no general obligation or revenue bonds, and incurs
        no debt service obligations under constitutional debt limitations.

II. STATE MANDATE DETERMINATION (MAINE CONST. ART. IX, § 21)
  • Constitutional Standard: Under Article IX, Section 21 of the Maine Constitution, the
    State may not require a local unit of government to expand or modify its activities so as
    to necessitate additional expenditures from local revenues unless the State funds 90% of
    the expenditure or a 2/3 Mandate Preamble is enacted.
  • Determination: This legislation imposes NO mandatory operational duties, reporting
    quotas, or expenditures upon any municipality, county, or school administrative unit (SAU).
    Participation in surplus hardware allocations and rural clinical diagnostic screenings is
    strictly voluntary, opt-in, and provided at zero asset-transfer cost.
```

## 6. Companion Executive Order (Draft)

Because the Maine Legislature operates under statutory session limits (First Regular Session adjourning in June, Second Regular Session adjourning in April), the Governor could issue executive branch directives in the interim under constitutional executive authority (Me. Const. art. V, Pt. 1):

```text
[DRAFT FOR CONSIDERATION - NOT AN ISSUED EXECUTIVE ORDER]

STATE OF MAINE
OFFICE OF THE GOVERNOR
EXECUTIVE ORDER NO. [NUMBER]

DIRECTIVE ON ADMINISTRATIVE EFFICIENCY, EXPEDITED RURAL HEALTH DIAGNOSTIC ACCESS,
AND TECHNICAL WORKFORCE COMPUTATIONAL ASSET REDISTRIBUTION

WHEREAS, the economic freedom, business viability and individual prosperity of the citizens of Maine
depend upon the continuous elimination of bureaucratic delay, unnecessary red tape and regulatory stagnation; and

WHEREAS, rural and coastal communities face significant geographic distances to advanced diagnostic
care, increasing the burden on emergency medical transportation and long-term state MaineCare expenditures; and

WHEREAS, retired State of Maine enterprise computing infrastructure retains substantial value for
workforce training across the Maine Community College System and rural public school administrative units:

NOW, THEREFORE, I, [NAME], Governor of the State of Maine, by virtue of the authority vested
in me by the Constitution and laws of the State of Maine, do hereby order and direct as follows:

1. Every department and agency within the Executive Branch that issues commercial, occupational or
   operational permits shall conduct an internal operational review within 60 days to adopt binding
   60-day processing benchmarks for completed applications.
2. The Department of Administrative and Financial Services (DAFS), Bureau of General Services, in
   coordination with the Office of Information Technology (MaineIT), shall immediately halt the public scrap
   sale and third-party liquidation of all functional decommissioned enterprise server nodes, GPU processors
   and networking switches. DAFS shall establish an intra-state clearinghouse to transfer sanitized hardware
   directly to Maine Community College System (MCCS) campuses, University of Maine System programs and
   rural school administrative units at zero transfer cost.
3. The Department of Health and Human Services (DHHS), in consultation with the Office of MaineCare
   Services, shall issue administrative guidance clarifying that point-of-care, noninvasive cellular and
   metabolic diagnostic screening instrumentation deployed by certified rural health clinics, tribal
   health centers and federally qualified health centers constitutes routine outpatient preventive care
   exempt from Certificate of Need requirements under 22 M.R.S. § 329.
4. Nothing in this Order may be construed to alter, impair or diminish the regulatory and enforcement
   authorities of the Department of Environmental Protection, the Land Use Planning Commission, the
   Department of Agriculture, Conservation and Forestry, or the Office of the State Fire Marshal.

GIVEN under my hand and the Great Seal of the State of Maine, at Augusta, this ____ day
of ____________, 20__.

______________________________________
[NAME]
Governor of Maine

ATTEST:

______________________________________
[NAME]
Secretary of State
```

## 7. Legislative Strategy and Committee Roadmap

- **Likely Committee Referrals (committee structure for the 133rd Legislature is set when Joint Rules are adopted):**
  - **Joint Standing Committee on Housing and Economic Development (HED):** Bill I (administrative shot-clock and licensing reciprocity).
  - **Joint Standing Committee on Health and Human Services (HHS):** Bill II (rural health diagnostic provisions and CON modernization).
  - **Joint Standing Committee on State and Local Government (SLG):** Bill III (compute property transfer and surplus hardware redeployment).
  - **Joint Standing Committee on Appropriations and Financial Affairs (AFA):** Fiscal review, if required.
- **Institutional Stakeholders to Brief Early:**
  - **Maine State Chamber of Commerce:** Seek early support, highlighting the 60-day commercial permitting shot-clock and 30-day out-of-state licensing reciprocity.
  - **Maine Medical Association:** Explain that Section 2 of Bill II preserves professional scope-of-practice statutes under Title 32.
  - **Maine Hospital Association (MHA):** Explain that the non-invasive screening carve-out is limited to outpatient clinics and creates no competing inpatient beds or ambulatory surgery centers.
  - **Maine Municipal Association:** Discuss Article IX, Section 21 and the zero-cost surplus hardware transfers.
  - **Maine Community College System (MCCS) Board of Trustees:** Ask MCCS leadership and campus presidents whether they would support the enterprise compute transfer program.
- **Floor Action Strategy:**
  - Seek a Governor's bill or sponsorship by legislative leadership, accompanied by this unofficial fiscal analysis pending the official OFPR fiscal note. If the committee report is unanimous, the bills may be eligible for the House **Consent Calendar**.
