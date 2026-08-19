# York — FINDER 03 (CMSM / regional social services) — CANDIDATES
Source surface: york.ca (Regional Municipality of York, the CMSM). Written incrementally.

---

### York Region Ontario Works Adult Dental Program
- **What it is:** The Region's own adult dental plan — dental treatment and dentures for adults, paid by York Region through Accerta, **and it is expressly OPEN to low-income residents who are NOT on social assistance.**
- **Who runs it:** The Regional Municipality of York — Community and Health Services (Public Health Dental Program + Ontario Works). Tier: regional / CMSM. Claims administrator: Accerta (AccertaWorX, group/policy code **YOR**).
- **Catchment:** York Region residents (the Region's OW caseload plus, by the clause below, low-income York residents outside social assistance).
- **Disability hook + the door, quoted (this is the governing sentence and it is an OPEN door, unlike Toronto's):**
  > *"People receiving Ontario Works over the age of 17 are provided with dental coverage for themselves and the members of their families who are over the age of 17."*
  > *"Low income residents not receiving social assistance who are ineligible or waiting to be deemed eligible for CDCP may apply for coverage through the York Region Ontario Works Adult Dental Program."*
  > *"ODSP Dependent Adults and Non-Social Assistance Recipients require an eligibility letter to receive dental services. Please have the client contact York Region Access York at 1-877-464-9675."*
  Disability relevance is explicit in two places: **ODSP dependent adults** are named as an eligible class, and the linked **Dental Special Care Plan** is *"limited to Ontario Disability Support Program (ODSP) and Assistance for Children with Severe Disabilities (ACSD) clients"* with rationale examples *"Medical and/or psychosocial condition"* / *"Prescribed medication or medical treatment impacts their oral health"*.
- **Ages:** 18+ (page says "over the age of 17"). Children 17 and under are on Healthy Smiles Ontario instead.
- **Cost / value:** free to the client; **balance billing is prohibited** — *"Balance billing is not permitted for services covered under York Region's fee schedules."* Coverage is capped by York Region's own fee schedule: *"If a claim is submitted for a procedure code not listed in fee schedules for the York Region OW Adult Dental Program, no payment will be made, regardless of coverage under the CDCP."*
- **Interaction with CDCP (operationally important, and answers the task's CDCP question):**
  > *"If a client has dental benefits under the Canadian Dental Care Plan (CDCP), claims must always be submitted to that plan (the primary payor) first. The York Region OW Adult Dental Program is always the secondary payor to the CDCP."*
  > *"Providers may seek additional reimbursement from the York Region OW Adult Dental Program for the portion of their fees that is not covered by the CDCP, up to the maximum allowable amount listed in York Region's fee schedules."*
  So: **York does NOT hand adults 18–64 off to CDCP and stop. It top-ups CDCP, and it covers people CDCP has not yet accepted.** That is a materially different answer from "apply to CDCP".
- **Dentures:** *"Denture offices must obtain an authorization number from York Region Access York (1-877-464-9675) prior to providing denture treatment for Ontario Works adults."* … *"Ontario Works may also provide assistance for dentures to eligible ODSP clients and non-Social Assistance Recipients."* … *"Requests for replacement of dentures within five years require pre-determination and approval before treatment can be provided"* (form: OW Replacement of Denture Form).
- **How to apply:** the CLIENT route is **Access York, 1-877-464-9675** → eligibility letter issued to the dental office before treatment starts. (The provider route is AccertaWorX portal verification, group code YOR.)
- **URLs:**
  - `https://www.york.ca/health/dental/information-dental-and-other-health-professionals-and-educators` — **LOADED-OK** (curl 200; this is where every quote above comes from)
  - `https://www.york.ca/health/dental` (parent) — **LOADED-OK**
  - `https://www.york.ca/media/83246/download?attachment` — York Region Ontario Works Adult Dental Program Handbook (PDF) — see hunt record for load status
  - `https://www.york.ca/media/83256/download?attachment` — OW Replacement of Denture Form
  - `https://accertaworx.accerta.ca/` — provider portal, not client-facing
- **Contact:** Access York **1-877-464-9675** (client eligibility + denture authorisation); Accerta provider support 1-800-505-7430; Accerta HSO contact centre 416-363-3377 / 1-877-258-2658.
- **Currency evidence:** the page carries a dated operational change — *"Effective October 1, 2024, the dental office is responsible for confirming eligibility for Ontario Works clients by using the Eligibility Verification Portal via AccertaWorX"* — and links the **2025-07-24** HSO fee schedule and the CDCP, i.e. the page has been maintained through the CDCP rollout. york.ca publishes no Date Modified stamp and the sitemap carries no `lastmod` per URL (checked; 0 of 3,292 URLs have one).
- **Confidence:** HIGH — the responsible body's own page, quoted eligibility prose, live client phone number, a dated 2024 process change.
- **Modality + provenance:** york.ca sitemap enumeration → `/health/dental` parent → its "Information for Dental and Other Health Professionals" child. **Found on the PROFESSIONALS page, not on any client-facing page** — this is exactly the Hamilton-pilot pattern (the program is filed where a family would never look).
- **New?** YES. Not in the York inventory. Settles a slice of both `public_health_dental` and `discretionary_health_benefits`.

---

### York Region Public Health Dental Clinics (children 0–17)
- **What it is:** Public Health–run dental clinics providing free first dental visits, screening and preventive treatment to children.
- **Who runs it:** York Region Public Health Dental Program (regional).
- **Catchment:** *"children living in York Region, 17 years of age or under"*.
- **Disability hook:** **NONE STATED** — this is an income/age program, not a disability program. It is in scope only as the child half of the `public_health_dental` cell and as the referral spine into Healthy Smiles Ontario (whose Dental Special Care Plan IS disability-gated — see the row above).
- **Eligibility, quoted:** *"First Dental Visit and routine Dental Screening are available to: Children 17 years of age or younger"*; preventive services additionally require *"They are 17 years of age or younger [and] The cost of dental services is difficult to pay"*.
- **Cost:** *"There is no cost for eligible children."*
- **How to apply:** call **1-877-464-9675 ext. 74388**. *"Parental consent and a medical history are needed. Youth who come to a dental clinic without a parent have to complete a medical history and may be able to consent for themselves."*
- **Locations (as published on the clinics page):** Newmarket Dental Clinic, 17150 Yonge Street, Newmarket L3Y 8V3 · Richmond Hill Dental Clinic, 50 High Tech Road, Richmond Hill L4B 4N7 · Markham Dental Clinic, 4261 Highway 7 East, Unionville L3R 9W6 · Vaughan Dental Clinic, 9060 Jane Street, Vaughan L4K 0G5. **Hours: Mon–Fri 8:30 a.m.–4:30 p.m., by appointment only.**
- ⚠ **INTERNAL CONTRADICTION ON THE PAGE — flagged, not resolved:** the prose says *"call 1-877-464-9675 x74388 to book an appointment in one of our **five** dental clinics"* but the Locations block, the page's own map widget (labelled "4"), and the site's facility directory all list **FOUR**. Georgina/northern York has no listed clinic. A verifier should phone to settle whether a fifth clinic exists (a Georgina/Keswick site would be the obvious candidate) or whether "five" is stale copy.
- **URLs:** `https://www.york.ca/health/dental/dental-care-clinics-children` — **LOADED-OK** · facility pages `https://www.york.ca/yorkregion/facilities/{newmarket,richmond-hill,markham,vaughan}-dental-clinic` — present in sitemap (4 only)
- **Contact:** 1-877-464-9675 ext. 74388.
- **Currency evidence:** page carries a current CDCP banner linking canada.ca's CDCP page; four live facility records in the Region's facility directory.
- **Confidence:** HIGH on the program; **MEDIUM on the clinic COUNT** (the page contradicts itself).
- **Modality + provenance:** sitemap → `/health/dental` parent → child page.
- **New?** YES (not in inventory), but low disability value on its own.

---

### York Region Seniors Dental Program (Ontario Seniors Dental Care Program) — OUT OF SCOPE, recorded for completeness
- 65+ only. Outside the project's 0–65 frame. Recorded so the `public_health_dental` cell is not mistakenly read as covered by it.
- URL: `https://www.york.ca/health/dental/seniors-dental-program` — in sitemap.

