# Guam: UHI Foundations Package

> **Status: unofficial public draft.** This is model legislation and supporting analysis prepared by open-source contributors. It has **not** been reviewed, endorsed, issued, or certified by any official, agency, or legislative office named below, and it is not legal advice. Statutory citations, fiscal claims, and procedural details must be independently verified before filing. Known problems are tracked in [ISSUES.md](../ISSUES.md); corrections are welcome via pull request (see [CONTRIBUTING.md](../CONTRIBUTING.md)).
>
> **Legacy package.** This three-bill draft is from the project's first release and is no longer its plan. The current plan, a state dividend fund starting in Virginia, is in [ROADMAP.md](../ROADMAP.md).

## 1. Legal and Institutional Context

To establish the groundwork for Universal High Income (UHI), municipal computational infrastructure, and administrative acceleration across the United States Territory of Guam (Guåhan) in a fiscally neutral form that I Liheslaturan Guåhan can readily consider, the statutory mechanisms are drafted against the **Guam Code Annotated (GCA)**, the **Organic Act of Guam (64 Stat. 384; 48 U.S.C. § 1421 et seq.**), and the territorial governance structure of the island:

- **Organic Act Appropriations Power, Budget Law & Debt Limitation (48 U.S.C. § 1423j & § 1423a; 5 GCA Chapter 4):** Under Section 20 of the Organic Act of Guam (48 U.S.C. § 1423j), appropriations are made by the Legislature, and the budget process is governed by local law (5 GCA Chapter 4, Program Budgeting and Financial Management). Furthermore, Section 11 of the Organic Act (48 U.S.C. § 1423a) establishes a statutory debt ceiling limiting public indebtedness to 10% of the aggregate tax valuation of the property in Guam. A bill creating recurring General Fund draws can expect an adverse fiscal note from the **Bureau of Budget and Management Research (BBMR)** and the legislative **Office of Finance and Budget (OFB)**. This legislative suite is designed to have a **\$0.00 net General Fund appropriation impact**, imposes zero fees or tax hikes, and requires zero bond borrowing or public debt authorization under Title 5 GCA.
- **Navigating the DPHSS Certificate of Need (CON) Regime (10 GCA Chapter 9 & Chapter 12):** Guam regulates health care facility expansions, specialized clinical offerings, and major medical equipment through the **Department of Public Health and Social Services (DPHSS)** and the **Guam Health Planning and Development Agency (GHPDA)** pursuant to the Certificate of Need law (**10 GCA Chapter 9**). Across Guam's 19 municipal villages—particularly southern villages such as Inalåhan, Humåtak, Malesso, and Talo'fo'fo, as well as northern population centers like Dededo and Yigo—residents face severe geographic and capacity constraints when accessing advanced diagnostic imaging, leading to overcrowded emergency rooms at the Guam Memorial Hospital Authority (GMHA) and inflating off-island medical referral costs funded through the **Medically Indigent Program (MIP)** and **Guam Medicaid (10 GCA Chapter 2)**. This package enacts an explicit statutory safe harbor under **10 GCA § 9105** clarifying that non-invasive, point-of-care cellular, bio-impedance, optical, and metabolic diagnostic screening instrumentation operated in Community Health Centers (Northern Region Community Health Center - NRCHC, Southern Region Community Health Center - SRCHC), FQHCs, and village public health clinics does not constitute an acquisition of major medical equipment or a new health care facility subject to CON review, and directs DPHSS to establish value-based outpatient reimbursement under MIP and Medicaid.
- **Preservation of Guam EPA, CCU/GWA/GPA, Land Management, and Fire Safety Authorities:** Guam’s island ecology, southern watershed basins, northern lens aquifer, and critical public utility systems require strict statutory protections. The administrative permitting shot-clock excludes and preserves the regulatory and enforcement authority of the **Guam Environmental Protection Agency (GEPA)** under **10 GCA Division 2 (Water Pollution, Air Pollution, and Hazardous Waste)**; the **Consolidated Commission on Utilities (CCU)** governing the **Guam Waterworks Authority (GWA)** and **Guam Power Authority (GPA)** pursuant to **12 GCA Chapters 8 and 14**; land zoning and public trust land approvals under the **Department of Land Management (DLM)**, **Guam Land Use Commission (GLUC)**, and the **Chamorro Land Trust Commission (CLTC)** pursuant to **21 GCA**; and commercial building plan examinations and life-safety inspections conducted under the **Guam Fire Department (GFD)** pursuant to **10 GCA Chapter 72**.
- **Mayors' Council of Guam (MCOG) & Village Autonomy Safeguards (5 GCA Chapter 40):** Under Title 5 GCA Chapter 40, the Mayors' Council of Guam represents the 19 municipal villages of Guam. This legislative package is structured as a **voluntary, opt-in framework** for village mayors and vice-mayors, offering village facilities surplus enterprise computing hardware at no transfer cost and imposing no new duties on the Mayors' Council of Guam.
- **Guam Board of Medical Examiners (GBME) & Professional Licensing Reciprocity (10 GCA Chapter 12 & 22 GCA):** The **Guam Board of Medical Examiners (GBME)** oversees physicians under **10 GCA Chapter 12**, while trade and vocational licensing boards operate under the **Department of Revenue and Taxation** and **Department of Labor (22 GCA)**. This statutory suite establishes a binding 30-day credentialing reciprocity pathway for licensed skilled trade, engineering, technical, and healthcare professionals moving to Guam who hold unrestricted licenses in good standing from any U.S. state or territory, which is intended to help address labor and physician shortages across the island.
- **Surplus Educational Compute & GCC / UOG / GDOE / OTech Integration:** Decommissioned enterprise server racks, high-density GPU processing arrays, and networking switches managed by the **General Services Agency (GSA)** under **5 GCA Chapter 5 (Guam Procurement Law)** and the **Office of Technology (OTech)** under **5 GCA Chapter 1, Article 12.1** are redirected directly to **Guam Community College (GCC - 17 GCA Chapter 30)**, the **University of Guam (UOG - 17 GCA Chapter 16)**, the **Guam Department of Education (GDOE)**, and municipal village community centers at zero asset-transfer cost prior to commercial auction or electronic scrap disposal.

## 2. Transmittal Memorandum (Draft)

```text

MEMORANDUM FOR TRANSMISSION

TO:
  • Office of the Governor
  • Chief of Staff, Office of the Governor (Ricardo J. Bordallo Governor's Complex, Adelup, GU 96910)
  • Legal Counsel & Policy Director, Office of the Governor
  • Director, Bureau of Budget and Management Research (BBMR)
  • Chief Technology Officer, Office of Technology (OTech)
  • Speaker, 39th Guam Legislature (I Liheslaturan Guåhan)

FROM:
  UHI Open Legislation Project (public contributors)

DATE:
  November 3, 2026

SUBJECT:
  STATUTORY TRANSMITTAL: Territory of Guam Administrative Efficiency, Community Health Diagnostic Freedom,
  and Technical Workforce Compute Package (designed for zero fiscal impact and Organic Act compliance)
```

**Håfa Adai, Governor and Senior Executive Advisors:**

Enclosed for the review of the Governor’s Policy Directorate and formal transmittal to I Liheslaturan Guåhan (the 39th Guam Legislature) is a budget-neutral, three-pillar statutory and executive package designed to advance three priorities: cutting bureaucratic red tape for local Guam businesses and reconstruction/infrastructure contractors, expanding point-of-care preventive health capabilities across northern, central, and southern villages, and equipping Guam Community College (GCC), the University of Guam (UOG), and GDOE public schools with enterprise-grade computational infrastructure at zero acquisition cost.

This legislative package is designed to be straightforward for I Liheslaturan Guåhan to consider. It is drafted to require **\$0.00 in new General Fund appropriations**, is intended to comply with Guam's budget law (5 GCA Chapter 4) and the debt limitation of the Organic Act of Guam (48 U.S.C. § 1423a), imposes no unfunded village mandates upon the Mayors' Council of Guam (5 GCA Chapter 40), preserves all environmental and northern aquifer standards enforced by Guam EPA and the CCU, and protects the clinical scope-of-practice standards established by the Guam Board of Medical Examiners under 10 GCA Chapter 12.

### The Three Legislative Pillars

#### 1. The Guam Administrative Modernization and Workforce Licensure Reciprocity Act

- **Statutory Targets:** 5 GCA Chapter 9 (Administrative Adjudication Law) and 10 GCA Chapter 12 (Medical Practices) / 22 GCA (Business and Professions).
- **Mechanism:** Enforces a binding 60-day "deemed approved" administrative review standard for commercial, industrial, and operational permits that face executive agency processing backlogs. Establishes an expedited 30-day credentialing reciprocity standard for licensed skilled trade, industrial, engineering, and healthcare professionals moving into Guam who hold unrestricted licenses in good standing from other U.S. jurisdictions.
- **Statutory Safeguards:** Explicitly exempts Guam Environmental Protection Agency (GEPA) environmental permits (10 GCA Division 2), Consolidated Commission on Utilities (CCU/GWA/GPA) authorizations under 12 GCA, Chamorro Land Trust and GLUC land zoning approvals under 21 GCA, and Guam Fire Department life-safety structural inspections under 10 GCA Chapter 72.

#### 2. The Community and Village Health Preventive Diagnostics and CON Modernization Act

- **Statutory Targets:** 10 GCA Chapter 9 (Health Planning and Resources Development / Certificate of Need) and 10 GCA Chapter 2 (Division of Public Welfare / Medicaid and Medically Indigent Program).
- **Mechanism:** Enacts an explicit statutory exemption under 10 GCA § 9105 clarifying that non-invasive, point-of-care cellular, optical, and metabolic diagnostic screening instrumentation operated in Community Health Centers (NRCHC, SRCHC), certified community clinics, and village health units does not require a Certificate of Need (CON) from DPHSS or GHPDA. Directs DPHSS to integrate preventive screenings into existing Medicaid and MIP value-based outpatient reimbursement models to curb long-term territorial expenditures on end-stage chronic cardiovascular, renal, and diabetic disease while reducing costly off-island emergency medical evacuations.

#### 3. The Guam Technical Education Compute and Hardware Redistribution Act

- **Statutory Targets:** 5 GCA Chapter 5, Article 8 (Guam Procurement Law - Supply Management) and 5 GCA Chapter 1, Article 12.1 (Office of Technology - OTech).
- **Mechanism:** Mandates that the General Services Agency (GSA) and the Office of Technology (OTech) sanitize and divert decommissioned, functional GovGuam enterprise-class server racks, GPU processing arrays, and high-throughput networking switches to Guam Community College (GCC), the University of Guam (UOG), public schools, and village community centers at zero asset-transfer cost prior to public auction or electronic waste disposal.

The complete statutory bills, section-by-section legal memoranda, draft BBMR/OFB-format fiscal impact evaluations, and companion Executive Order follow below.

## 3. Draft Bills (I Liheslaturan Guåhan Format)

### Bill I: Administrative Modernization and Workforce Reciprocity

```text

I MINA'TRENTAI NUEBI NA LIHESLATURAN GUÅHAN
2027 (FIRST) Regular Session

Bill No. ____-39 (COR)

Introduced by: ____________________

AN ACT TO ADD A NEW SECTION 9243 TO ARTICLE 2 OF CHAPTER 9 OF TITLE 5, GUAM CODE ANNOTATED,
RELATIVE TO ESTABLISHING MANDATORY TIMEFRAMES FOR AGENCY ACTION ON ADMINISTRATIVE
AND COMMERCIAL PERMITS, PROVIDING FOR CONDITIONAL APPROVAL UNDER SPECIFIED
CIRCUMSTANCES, AND PROVIDING STATUTORY EXEMPTIONS; AND TO ADD A NEW SECTION 12117
TO CHAPTER 12 OF TITLE 10, GUAM CODE ANNOTATED, RELATIVE TO EXPEDITED OCCUPATIONAL
AND PROFESSIONAL LICENSING RECIPROCITY FOR QUALIFIED OUT-OF-TERRITORY PRACTITIONERS
IN GOOD STANDING.

BE IT ENACTED BY THE PEOPLE OF GUAM:

Section 1. Short Title.
This Act shall be known and may be cited as the "Guam Administrative Modernization
and Workforce Licensure Reciprocity Act of 2027."

Section 2. A new Section 9243 is hereby added to Article 2 of Chapter 9 of Title 5, Guam Code
Annotated, to read as follows:

    "§ 9243. Timely Agency Review of Administrative Permits; Conditional Approval; Exclusions.
    (a) As used in this Section, 'administrative permit' means any license, permit,
certificate, registration, or operational authorization issued by an agency, department,
autonomous agency, or instrumentality of the Executive Branch of the Government of Guam
necessary to engage in lawful commercial business, deploy commercial infrastructure, or
construct municipal facilities within Guam.
    (b) Except as provided in Subsection (c) of this Section, if an agency fails to issue
a final written determination, conditional approval, or formal written notice of application
deficiency within sixty (60) business days following receipt of a completed application for
an administrative permit, the permit shall be deemed conditionally approved by operation
of law, subject to subsequent post-issuance safety audit, regulatory compliance verification,
and standard enforcement proceedings under this Chapter.
    (c) The provisions of Subsection (b) of this Section shall not apply to:
        (1) Permits, certifications, or orders issued by the Guam Environmental Protection
            Agency (GEPA) pursuant to Division 2 of Title 10, Guam Code Annotated, including
            water quality, air pollution control, and hazardous waste management authorizations;
        (2) Authorizations, connections, or utility capacity approvals governed by the
            Consolidated Commission on Utilities (CCU), the Guam Waterworks Authority (GWA),
            or the Guam Power Authority (GPA) pursuant to Title 12, Guam Code Annotated;
        (3) Actions, leases, or approvals governed by the Chamorro Land Trust Commission (CLTC),
            the Department of Land Management, or the Guam Land Use Commission (GLUC) pursuant
            to Title 21, Guam Code Annotated;
        (4) Public drinking water well construction or Northern Lens Aquifer protection permits; or
        (5) Building plan examinations and life-safety building inspections conducted under
            the authority of the Guam Fire Department (GFD) pursuant to Chapter 72 of Title 10,
            Guam Code Annotated."

Section 3. A new Section 12117 is hereby added to Chapter 12 of Title 10, Guam Code
Annotated, to read as follows:

    "§ 12117. Expedited Professional and Occupational Licensure Reciprocity.
    (a) Notwithstanding any other provision of law, an occupational, trade, or professional
licensing board or commission under this Chapter or within the Government of Guam shall issue
an expedited license or certification by endorsement within thirty (30) calendar days after
receipt of a complete application, verification fee, and criminal history background check
to any applicant who:
        (1) Holds an active, unrestricted license in good standing issued by another state,
            district, or territory of the United States with substantially equivalent licensing standards;
        (2) Successfully satisfies statutory state, territorial, and federal fingerprint-based
            criminal history record check requirements through the Guam Police Department and the FBI; and
        (3) Has no pending disciplinary investigations, unresolved formal complaints, or
            unsatisfied adverse administrative orders against the credential in any jurisdiction.
    (b) Nothing in this Section shall be construed to alter or expand the statutory scope of
practice for any profession governed under this Chapter, nor to modify the supervisory
authority of the Guam Board of Medical Examiners pursuant to Article 2 of this Chapter."

Section 4. Effective Date.
This Act shall take effect on October 1, 2027.
```

### Bill II: Community Health Preventive Diagnostics and DPHSS CON Exemption

```text

I MINA'TRENTAI NUEBI NA LIHESLATURAN GUÅHAN
2027 (FIRST) Regular Session

Bill No. ____-39 (COR)

Introduced by: ____________________

AN ACT TO AMEND SECTION 9105 OF CHAPTER 9, TITLE 10, GUAM CODE ANNOTATED,
RELATIVE TO EXEMPTING POINT-OF-CARE NON-INVASIVE CELLULAR AND METABOLIC DIAGNOSTIC
SCREENING INSTRUMENTATION DEPLOYED IN COMMUNITY HEALTH CENTERS AND VILLAGE CLINICS
FROM CERTIFICATE OF NEED REQUIREMENTS; AND TO ADD A NEW SECTION 2921 TO CHAPTER 2
OF TITLE 10, GUAM CODE ANNOTATED, TO AUTHORIZE VALUE-BASED MEDICAID AND MEDICALLY
INDIGENT PROGRAM REIMBURSEMENT FOR PREVENTIVE HEALTH SCREENINGS.

BE IT ENACTED BY THE PEOPLE OF GUAM:

Section 1. Short Title.
This Act shall be known and may be cited as the "Community and Village Health
Preventive Diagnostics and Certificate of Need Modernization Act of 2027."

Section 2. Section 9105 of Chapter 9, Title 10, Guam Code Annotated, is hereby amended
by adding a new Subsection (e) to read as follows:

    "(e) (1) Point-of-care non-invasive diagnostic screening equipment deployed in a community
health center (including the Northern Region Community Health Center and Southern Region
Community Health Center), a federally qualified health center, a village public health clinic
operated by the Department of Public Health and Social Services, or a clinic operated by the
Government of Guam shall be exempt from the Certificate of Need requirements of this Chapter.
    (2) For the purposes of this Subsection, 'point-of-care non-invasive diagnostic screening
equipment' means bioimpedance sensors, optical imaging analyzers,
and metabolic diagnostic measurement devices that:
        (A) Are cleared, approved, or registered by the United States Food and Drug
            Administration or operated in accordance with certified Clinical Laboratory
            Improvement Amendments (CLIA) standards;
        (B) Perform diagnostic screening without ionizing radiation, surgical tissue
            incision, or invasive physical penetration; and
        (C) Are operated under the clinical supervision of a licensed physician or healthcare
            practitioner acting within their statutory scope of practice under Chapter 12 of this Title.
    (3) Deployment of equipment exempted pursuant to this Subsection shall not require separate
health care facility licensing under Chapter 10 of this Title or ambulatory surgical facility classification.
    (4) Nothing in this Subsection shall be construed to alter or expand the statutory scope of
practice of any healthcare professional licensed under Chapter 12 of this Title."

Section 3. A new Section 2921 is hereby added to Chapter 2 of Title 10, Guam Code
Annotated, to read as follows:

    "§ 2921. Medicaid and Medically Indigent Program (MIP) Value-Based Preventive Screening Reimbursement.
    (a) The Department of Public Health and Social Services, Division of Public Welfare, shall
establish value-based reimbursement standards under the Guam Medicaid program and the Medically
Indigent Program (MIP) for non-invasive metabolic and cellular function clinical screenings
conducted pursuant to § 9105(e) of Title 10, Guam Code Annotated.
    (b) The reimbursement methodology established under this Section must be budget-neutral and
designed to reduce aggregate Government of Guam medical assistance expenditures by identifying
early-stage chronic metabolic, cardiovascular, and renal degradation, thereby mitigating avoidable
emergency department admissions at the Guam Memorial Hospital Authority (GMHA) and reducing
high-cost off-island medical referral transportations."

Section 4. Effective Date.
This Act shall take effect on October 1, 2027.
```

### Bill III: Technical Education Compute and Hardware Redistribution

```text

I MINA'TRENTAI NUEBI NA LIHESLATURAN GUÅHAN
2027 (FIRST) Regular Session

Bill No. ____-39 (COR)

Introduced by: ____________________

AN ACT TO ADD A NEW SECTION 5405 TO ARTICLE 8 OF CHAPTER 5 OF TITLE 5, GUAM CODE ANNOTATED,
RELATIVE TO ESTABLISHING THE GUAM TECHNICAL EDUCATION AND MUNICIPAL
HARDWARE REDISTRIBUTION PROGRAM WITHIN THE GENERAL SERVICES AGENCY; PROVIDING
FOR THE PRIORITY TRANSFER OF DECOMMISSIONED ENTERPRISE COMPUTING ASSETS TO GUAM
COMMUNITY COLLEGE, THE UNIVERSITY OF GUAM, AND VILLAGE CENTERS AT ZERO COST; AND
TO ADD A NEW SECTION 12.115 TO ARTICLE 12.1 OF CHAPTER 1 OF TITLE 5, GUAM CODE ANNOTATED, TO
PROVIDE A FACILITY RETROFIT EXEMPTION.

BE IT ENACTED BY THE PEOPLE OF GUAM:

Section 1. Short Title.
This Act shall be known and may be cited as the "Guam Technical Education
Compute and Hardware Redistribution Act of 2027."

Section 2. A new Section 5405 is hereby added to Article 8 of Chapter 5 of Title 5, Guam Code
Annotated, to read as follows:

    "§ 5405. Guam Technical Education and Municipal Hardware Redistribution Program.
    (a) The General Services Agency (GSA), in coordination with the Office of Technology (OTech)
established pursuant to Article 12.1 of Chapter 1 of this Title, shall establish and administer the Guam
Technical Education and Municipal Hardware Redistribution Program.
    (b) Whenever an agency, department, autonomous agency, instrumentality, or public post-secondary
educational institution of the Government of Guam retires operational, functional enterprise-grade
computing architecture—including server racks, GPU processing arrays, high-density storage arrays,
and network switches—the agency shall:
        (1) Certify that all digital storage media has undergone cryptographic sanitization in
            conformance with National Institute of Standards and Technology (NIST) Special
            Publication 800-88 guidelines;
        (2) Inventory the operational hardware on an intra-government hardware redeployment registry; and
        (3) Make all listed assets available for priority inter-governmental acquisition at zero
            asset-transfer cost prior to any public auction, commercial liquidation, or surplus
            scrap disposal under this Chapter.
    (c) Priority allocation under Paragraph (3) of Subsection (b) of this Section shall be awarded
in the following order:
        (1) Guam Community College (GCC) established pursuant to Chapter 30 of Title 17, Guam Code
            Annotated, for technical workforce training, cybersecurity, telecommunications, and
            robotics laboratories;
        (2) The University of Guam (UOG) established pursuant to Chapter 16 of Title 17, Guam Code
            Annotated, for advanced scientific, oceanographic, and computational research;
        (3) Public schools under the Guam Department of Education (GDOE) serving high concentrations
            of Title I public school students; and
        (4) The Mayors' Council of Guam (MCOG) and village municipal planning councils seeking
            computational resources for village water infrastructure automation, community microgrid
            monitoring, and civil defense emergency operations."

Section 3. A new Section 12.115 is hereby added to Article 12.1 of Chapter 1 of Title 5, Guam Code
Annotated, to read as follows:

    "§ 12.115. Facility Retrofit Exemption for Public Compute Deployment.
    The internal physical installation, electrical hookup, or facility retrofitting of existing
public educational buildings, university facilities, GDOE schools, and village community centers
to house computing hardware acquired pursuant to § 5405 of Chapter 5 of this Title is exempt
from supplementary territorial administrative and environmental reviews under Division 2 of
Title 10, Guam Code Annotated."

Section 4. Effective Date.
This Act shall take effect immediately upon enactment.
```

## 4. Section-by-Section Legal and Policy Analysis

| Proposal & Section | GCA Target | Operational Impact in Guam | Guardrails & Protections |
| --- | --- | --- | --- |
| Bill I: Sec. 2 | 5 GCA § 9243 (new) | Establishes a 60-day deemed-approved administrative review shot-clock for commercial, industrial, and infrastructure operational permits across GovGuam agencies. | Explicitly isolates and preserves GEPA environmental reviews (10 GCA Div. 2), CCU/GWA/GPA utility infrastructure (12 GCA), Chamorro Land Trust and GLUC land approvals (21 GCA), and GFD life-safety checks (10 GCA Ch. 72). |
| Bill I: Sec. 3 | 10 GCA § 12117 (new) | Mandates 30-day professional licensing reciprocity under GBME and GovGuam licensing boards for qualified out-of-territory trade, technical, and healthcare workers moving to Guam. | Requires verified good standing, GPD/FBI fingerprint-based criminal history clearance, and substantially equivalent licensing standards; leaves licensing board disciplinary powers and medical practice standards intact under 10 GCA Chapter 12. |
| Bill II: Sec. 2 | 10 GCA § 9105(e) | Statutorily exempts point-of-care, non-invasive cellular and metabolic diagnostic screening in Community Health Centers (NRCHC/SRCHC), FQHCs, and village clinics from CON review. | Restricted strictly to non-invasive devices (no incisions, no ionizing radiation); maintains physician supervisory protocols. |
| Bill II: Sec. 3 | 10 GCA § 2921 (new) | Directs DPHSS to reimburse preventive cellular/metabolic screenings under value-based Medicaid and Medically Indigent Program (MIP) outpatient models. | Intended to be budget-neutral by reducing avoidable emergency room use, acute inpatient hospitalizations at GMHA, and off-island medical referrals. |
| Bill III: Sec. 2 | 5 GCA § 5405 (new) | Directs GSA and OTech to route decommissioned enterprise servers to GCC, UOG, GDOE schools, and village centers before scrap liquidation. | Should reduce hardware costs for vocational and STEM pipelines; relies on inter-agency property transfer rather than new appropriations; should reduce GovGuam surplus storage and e-waste disposal fees; requires NIST 800-88 media sanitization. |
| Bill III: Sec. 3 | 5 GCA § 12.115 (new) | Statutorily exempts internal building and server-closet retrofits for educational compute installations from supplementary environmental reviews. | Is intended to avoid delays for school complexes, community college campuses, and village centers installing surplus server racks. |

## 5. Fiscal Analysis (Unofficial Draft)

```text
[UNOFFICIAL DRAFT ANALYSIS PREPARED BY PROJECT CONTRIBUTORS - NOT ISSUED, REVIEWED,
 OR CERTIFIED BY THE OFFICE(S) NAMED BELOW]


BUREAU OF BUDGET AND MANAGEMENT RESEARCH (BBMR) / OFFICE OF FINANCE AND BUDGET (OFB)
I LIHESLATURAN GUÅHAN, HAGÅTÑA, GUAM

FISCAL IMPACT STATEMENT & ORGANIC ACT (48 U.S.C. § 1421 ET SEQ.) COMPLIANCE EVALUATION
(39th Guam Legislature)

I. TERRITORIAL FISCAL SUMMARY
  • General Fund Net Fiscal Impact: $0.00 (Net-Neutral).
      - Administrative 60-day permitting timelines reduce agency application processing
        backlog overhead within existing departmental operating budgets under BBMR guidelines.
      - Community preventive diagnostic screening reduces downstream acute inpatient hospital
        claims at the Guam Memorial Hospital Authority (GMHA) and reduces off-island medical
        referral costs funded through DPHSS (MIP and Medicaid), protecting General Fund reserves.
      - Is intended to comply with Guam's budget law (5 GCA Chapter 4); appropriations remain
        with the Legislature under Section 20 of the Organic Act of Guam (48 U.S.C. § 1423j).
  • Higher Education & Public Vocational Relief: Net-Positive.
      - Guam Community College (GCC), the University of Guam (UOG), and GDOE public schools
        receive operational enterprise computing hardware at zero acquisition cost, offsetting
        capital technology appropriation requests.
      - GovGuam server sanitization and internal redeployment eliminates third-party electronic
        waste processing fees and warehouse storage charges under the General Services Agency (GSA).
  • Territorial Debt & Organic Act Borrowing Constraints (48 U.S.C. § 1423a):
      - Incurs zero territorial debt, authorizes no general obligation or revenue bonds, and incurs
        no debt service obligations under the statutory 10% debt limitation.

II. MUNICIPAL MANDATE DETERMINATION (5 GCA CHAPTER 40)
  • Context: Title 5 GCA Chapter 40 governs the mayors and the Mayors' Council of Guam, whose
    operations are funded by appropriation; new duties for mayors would need matching funding.
  • Determination: This legislation imposes NO mandatory operational duties, reporting
    quotas, or expenditures upon any mayor, vice-mayor, or the Mayors' Council of Guam (MCOG).
    Participation in surplus hardware allocations and village clinical diagnostic screenings is
    strictly voluntary, opt-in, and provided at zero asset-transfer cost.
```

## 6. Companion Executive Order (Draft)

Because legislation enacted by I Liheslaturan Guåhan requires executive execution, the Governor could issue executive branch directives under the executive authority conferred by the Organic Act of Guam (48 U.S.C. § 1422):

```text
[DRAFT FOR CONSIDERATION - NOT AN ISSUED EXECUTIVE ORDER]


ISLAND OF GUAM
OFFICE OF THE GOVERNOR
HAGÅTÑA, GUAM 96910

EXECUTIVE ORDER NO. 2027-XX

RELATIVE TO ESTABLISHING ADMINISTRATIVE EFFICIENCY, EXPEDITING COMMUNITY HEALTH
DIAGNOSTIC ACCESS IN THE VILLAGES, AND IMPLEMENTING COMPUTATIONAL
ASSET REDISTRIBUTION FOR WORKFORCE DEVELOPMENT

WHEREAS, the economic recovery, typhoon resilience, infrastructure modernization, and individual
prosperity of the people of Guam depend upon the continuous elimination of bureaucratic delay,
unnecessary red tape, and regulatory stagnation; and

WHEREAS, northern, central, and southern villages across Guam face significant geographic and
clinical barriers to advanced diagnostic care, increasing the burden on emergency medical transportation
to the Guam Memorial Hospital Authority (GMHA) and inflating off-island medical referral costs under
the Medically Indigent Program (MIP) and Medicaid; and

WHEREAS, retired Government of Guam enterprise computing infrastructure retains substantial value
for workforce training across Guam Community College (GCC), the University of Guam (UOG), and
GDOE public schools; and

WHEREAS, inter-agency disposition of surplus territorial property to public educational entities
is authorized and encouraged under Chapter 5 of Title 5, Guam Code Annotated:

NOW, THEREFORE, I, [NAME], Governor of Guam, by virtue of the authority
vested in me by the Organic Act of Guam and the laws of Guam, do hereby order and direct as follows:

1. Every department, agency, autonomous agency, board, and commission within the Executive Branch
   that issues commercial, occupational, or operational permits shall conduct an internal operational
   review within 60 days to adopt binding 60-day processing benchmarks for completed applications,
   consistent with Chapter 9 of Title 5, Guam Code Annotated.
2. The General Services Agency (GSA), in coordination with the Office of Technology (OTech), shall
   immediately halt the commercial scrap sale and third-party liquidation of all functional decommissioned
   enterprise server nodes, GPU processors, and networking switches. GSA shall establish an intra-government
   clearinghouse to transfer sanitized hardware directly to Guam Community College (GCC), the University
   of Guam (UOG), GDOE public schools, and the Mayors' Council of Guam at zero transfer cost.
3. The Department of Public Health and Social Services (DPHSS), in consultation with the Guam Health
   Planning and Development Agency (GHPDA), shall issue administrative guidance clarifying that point-of-care,
   non-invasive cellular and metabolic diagnostic screening instrumentation deployed by community health
   centers (NRCHC/SRCHC), village clinics, and public health centers constitutes routine outpatient
   preventive care exempt from Certificate of Need requirements under Chapter 9 of Title 10, Guam Code Annotated.
4. Nothing in this Order shall be construed to alter, impair, or diminish the regulatory and enforcement
   authorities of the Guam Environmental Protection Agency (GEPA), the Consolidated Commission on Utilities
   (CCU/GWA/GPA), the Department of Land Management, the Chamorro Land Trust Commission, or the Guam Fire Department.

SIGNED AND PROMULGATED at Hagåtña, Guam, this ____ day of __________, 2027.

______________________________________
[NAME]
I Maga'hågan / I Maga'låhen Guåhan
Governor of Guam

ATTESTED:

______________________________________
[NAME]
Lieutenant Governor of Guam
```

## 7. Legislative Strategy and Committee Roadmap

- **Committee routing (the 39th Guam Legislature will adopt its own committee structure in January 2027; names below are descriptive only):**
  - In Guam's 15-member unicameral Legislature (I Liheslaturan Guåhan), bills are referred by the Committee on Rules to standing committees.
  - **Committee with jurisdiction over general government operations and procurement:** Bill I (administrative permitting shot-clock and licensing reciprocity) and Bill III (GSA/OTech surplus hardware redistribution).
  - **Committee with jurisdiction over health:** Bill II (certificate of need exemption, community health center provisions, and Medicaid/MIP reimbursement).
- **Institutional stakeholders to brief:**
  - **Guam Chamber of Commerce & Guam Contractors Association:** Seek support for the 60-day commercial permitting shot-clock and the 30-day licensing reciprocity standard.
  - **Guam Medical Association (GMA) & Guam Board of Medical Examiners (GBME):** Explain that Section 3 of Bill I leaves professional scope-of-practice statutes under 10 GCA Chapter 12 unchanged and preserves physician supervision.
  - **Guam Memorial Hospital Authority (GMHA) & Guam Regional Medical City (GRMC):** Explain that the non-invasive screening carve-out is limited to outpatient clinics and authorizes no inpatient beds or surgical suites.
  - **Mayors' Council of Guam (MCOG):** Brief village mayors across all 19 municipalities on point-of-care diagnostic access and surplus compute allocations for village community centers.
  - **Guam Community College (GCC) Board of Trustees & University of Guam (UOG) Board of Regents:** Ask GCC and UOG leadership whether they would support the enterprise compute transfer pipeline for local IT, engineering, and cybersecurity curricula.
- **Floor action:**
  - Propose the package for introduction at the request of the Governor, accompanied by the unofficial draft fiscal analysis above. Each bill requires a public hearing and a fiscal note before floor consideration.
