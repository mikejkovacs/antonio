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

#### DEPTH — the operational layer, from the Region's own handbook (PDF extracted locally)
**Source:** `https://www.york.ca/media/83246/download?attachment` → HTTP **200**, `content-type: application/pdf`,
`content-disposition: filename=**CHS-SS-SD-York-Region-Dental-Handbook-December-2025.pdf**`,
HTTP header `last-modified: **Wed, 03 Dec 2025 14:02:42 GMT**`, 15 pages, extracted with `pypdf`.
Title page: *"YORK REGION ONTARIO WORKS ADULT DENTAL PROGRAM HANDBOOK — December 2025"*.
**This is the strongest currency evidence on this finder: a December 2025 policy document.**

- **Who is covered, verbatim:** *"The York Region Ontario Works (OW) Adult Dental Program provides dental
  benefits for the following clients: • Ontario Works adult participants (18 and over) • Ontario Disability
  Support Program (ODSP) dependent adults (18 and over) • Eligible non-Social Assistance recipients (Non-SARS)"*
- **The open door repeated in the policy document:** *"Low-income residents not receiving social assistance who
  are ineligible or waiting to be deemed eligible for CDCP may apply for coverage through the York Region
  Ontario Works Adult Dental Program."*
- **DENTURE coverage is WIDER than dental coverage** — it reaches children and spouses:
  *"The York Region Ontario Works Adult Dental Program provides denture treatment for the following clients:
  • OW adults (18 and over) and dependent children • ODSP recipients (including spouse, dependent adults (18
  and over) and dependent children) • Eligible Non-SARS and dependent children"* and
  *"Denture treatment for OW and ODSP dependent children and non-SARS children may not [be] covered by Healthy
  Smiles Ontario (HSO). Requests for dentures for children may be considered through York Region's OW Adult
  Dental Program."* ⚠ **So an ODSP family's CHILD who needs dentures has a York route that HSO does not give
  them.** That is a real, findable-nowhere-else answer.
- **Item-level caps and limits, verbatim:**
  - *"Laboratory fees may be claimed for dentures provided to eligible clients to a maximum allowable fee of
    **$250.00 per new denture** for both in-house and commercial laboratory costs combined."*
  - *"Maximum fee for denture repairs, relines, and rebase is **$150.00**"* · *"Maximum fee for denture polishing is **$30.00**"*
  - *"The replacement of dentures is authorized through this program **once every five years**, if required."*
    *"York Region Ontario Works will not reimburse for dentures replaced within the five-year period without prior approval."*
  - *"Cast partial dentures are not specifically covered by York Region … may only bill at the cost of acrylic partials."*
  - **Exclusions (Appendix 1):** *"Polishing (11107) is not covered"* · *"**Anaesthesia services (General
    Anaesthetics, Deep Sedation or IV Sedation) … are not covered**"* · *"Only four units of scaling are covered"* ·
    plastic resin in permanent molars/premolars paid only at the cost of silver amalgams · posterior endodontic
    treatment approved only for anterior and premolar teeth.
    ⚠ **The anaesthesia exclusion is disability-material** — adults with developmental disability or severe anxiety
    who can only be treated under GA are NOT covered by this program for the anaesthesia. A caregiver needs to know that.
  - *"Reline or repair of a denture which had been provided through the York Region OW Program **does not require
    prior approval**."*
- **Deadline that will burn a family, verbatim:** *"Prior to starting treatment, the dental office must receive the
  client's approval letter from York Region. Please note **treatment must begin within 60 days of the date of the
  approval letter**."*
- **The route for the two disability-relevant classes, verbatim:** *"ODSP Dependent Adults and Non-SARS clients
  require an approval letter to obtain dental services. Clients can request services through their ODSP caseworker
  or call York Region Access York (1-877-464-9675) and an approval letter will be sent to the dental office once
  authorized."* · Non-SARS: *"Non-SARS are required to contact York Region Access York at 1-877-464-9675 to arrange
  for an appointment to determine eligibility prior to receiving denture treatment."*
- **Fee source, verbatim:** *"Dental services are allowed for eligible OW, ODSP adults and Non-SARS according to the
  MCCSS Schedule of Dental Services and Fees and the MCCSS Schedule of Dental Hygienist Services and Fees unless
  listed as one of the services not covered under the York Region Ontario Works program."*
- **Client-facing short URL published in the handbook:** `york.ca/dental`.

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


---

## ⭐ THE BIGGEST GAP THIS FINDER FOUND — York Region EARLY INTERVENTION SERVICES (EIS)
York Region **runs its own children's disability service directly**, with its own staff and six offices.
Antonio carries CTNSY (the treatment network) and YSAN (the autism network) for York — but **not the
Region's own EIS family**, which is the front door for a 0–6 York family worried about development.
All quotes below from `https://www.york.ca/support/childrens-services/children-special-needs` — **LOADED-OK** (curl 200, 299KB).

### York Region Early Intervention Services (EIS) — the umbrella
- **What it is:** the Region's directly-delivered early-intervention service for children with special needs.
- **Who runs it:** The Regional Municipality of York, Community and Health Services — Children's Services. **Regional / CMSM.**
- **Catchment, quoted:** *"York Region Early Intervention Services (EIS) delivers programs that support families who
  have children with special needs in their homes or licensed child care settings."*
- **Cost, quoted:** *"All early intervention services are provided at no cost. Minimal cost for materials may apply."*
- **Six office locations, as published:** Georgina — 24262 Woodbine Avenue, L4P 3E9 · Markham — 9275 Markham Road,
  Unit 15, L6E 1A2 · Newmarket — 17150 Yonge Street, L3Y 8V3 · Richmond Hill — 50 High Tech Road, 4th Floor, L4B 4N7 ·
  Richmond Hill — 13175 Yonge Street, L4E 0G6 · Vaughan — 9060 Jane Street, 2nd floor, L4K 0G5.
- **Service model, quoted:** *"York Region Early Intervention Services programs use a Routines-Based Model of service
  delivery for infants and children in their natural environments (at home and licensed early learning and child care
  settings). This model is considered best practice in the field of early intervention."*
- **How to apply:** **KIDS Line 1-888-703-KIDS (5437)**; professionals refer by ERIK screen + referral form to
  fax **905-762-2115**.
- **Confidence:** HIGH. **New?** YES.

### 1. Infant and Child Development Services (ICDS) — York Region
- **What it is:** in-home developmental support for infants/preschoolers with or at risk of developmental delay.
- **Funding, quoted:** *"It is primarily funded by York Region, and in part by the Ontario Ministry of Children,
  Community and Social Services."* — i.e. **a genuinely municipal/regional program, not a provincial one delivered locally.**
- **Disability hook — eligibility quoted in full:**
  > *"The Infant and Child Development Services program supports families who have children from birth to school entry
  > who live in York Region and have one or more of the following: **An established risk:** A diagnosed developmental
  > disability, disorder or medical condition; **A biological risk:** Events that occurred prior to, during, or soon
  > after a child's birth that may impact a child's development; **Delays in development:** Child demonstrates delays
  > in developmental functioning including signs/red flags for Autism Spectrum Disorder (ASD)"* … *"For children under
  > 12 months, delays in development in one or more areas listed above. For children 12 months and older, delays in
  > development in two or more areas listed above."*
- **Ages:** birth to school entry.
- **Services, quoted:** home visits and video visits · parent coaching · routines-based interviews · *"Child development
  screening and assessment"* · *"Development of Family Service Plans"* · *"Neonatal follow-up clinics for children at
  higher risk of developmental delay (doctor's referral required)"* · *"Autism Spectrum Disorder (ASD) monitoring for
  siblings of children who have a diagnosis of ASD"* · play groups · parent workshops · *"Transition to school support"*.
- **Exit rule, quoted:** *"Participation in the program ends when the child's development is no longer a concern, the
  child transitions to school, the family leaves York Region, or at any time parents/caregivers choose."*
- **Cost:** no cost. **How to apply:** KIDS Line 1-888-703-KIDS (5437).
- **Confidence:** HIGH. **New?** YES.

### 2. Inclusion Support Services (ISS) — York Region
- **What it is:** York's special-needs resourcing in licensed child care — the answer to "will the daycare take my
  disabled child?" **This is the York analogue of Toronto's Every Child Belongs, which the Toronto sweep shipped.**
- **Funder, quoted:** *"The program is funded by the Ontario Ministry of Education."*
- **Disability hook, quoted:** *"The Inclusion Support Services program supports early learning and child care programs
  who care for **children with special needs from birth to age 13** in licensed child care, home care and after-school
  programs in York Region."* And: *"The Inclusion Support Services program supports the active and meaningful
  participation of children with special needs in licensed child care programs. In partnership with the early learning
  and child care program, an Inclusion Support Services Early Interventionist will help implement inclusive practices
  so that all children have equal access to programming."*
- **Ages:** birth to 13.
- **Cost:** free (attached to the child care program, not billed to the family).
- **How to apply — and the trap a family needs told, quoted:** *"If your child is attending a licensed child care
  program, please discuss your concerns with your childcare team to determine if a referral to Inclusion Support
  Services is appropriate."* **The referral is made BY THE CHILD CARE PROGRAM, not by the parent** — via the
  Consultation Request Form at `https://www.york.ca/form/online-referral-iss`. Families needing help call the KIDS Line.
- **Currency evidence (dated, on-page):** *"Beginning early 2025, Inclusion Support Services (ISS) is enhancing our
  existing Consultation Request Form! The form will allow online referrals from all licensed early learning and child
  care programs supporting children with special needs, from birth to age 13."*
- **Confidence:** HIGH. **New?** YES.

### 3. Neonatal Follow-up Program — York Region ICDS + three hospitals
- **What it is:** developmental monitoring clinic for NICU graduates and infants at high risk of delay.
- **Who runs it, quoted:** *"The program is offered in partnership with Mackenzie Richmond Hill Hospital, Oak Valley
  Health and Southlake Regional Health Centre."*
- **Disability hook, quoted:** *"infants/children who were cared for in the NICU or are at high risk of developmental
  delays because of complications experienced during birth, will be referred to the neonatal follow up program by the
  hospital team."*
- **Ages:** to 36 months corrected age. Schedule, quoted: *"The first appointment is four-to-six weeks after discharge
  from the hospital. The next appointments are at four, eight, 12, 18, 24, 30 and 36 months corrected age."*
- **Team:** *"a physician (neonatologist or pediatrician), an early interventionist (child development specialist), and
  an occupational therapist or physiotherapist."* Boundary, quoted: *"The clinic is not intended for primary medical care."*
- **Clinic sites + booking phones (as published):** Mackenzie Richmond Hill Hospital, 10 Trench Street, Richmond Hill
  L4C 4Z3 — **905-883-1212 ext. 7576** · Oak Valley Health, 381 Church Street, Markham L3P 7P3 — **905-472-7534** ·
  Southlake Regional Health Centre, 596 Davis Drive, Newmarket L3Y 2P9 — **905-895-4521 ext. 2288**.
- **How to apply:** referral by the hospital NICU team (not self-referral).
- **Confidence:** HIGH. **New?** YES.

### 4. Autism Sibling Monitoring — York Region ICDS
- **What it is:** scheduled developmental monitoring for the younger siblings of autistic children.
- **Disability hook — eligibility quoted:** *"Children who: Are between birth and 36 months of age; Live in York Region;
  **Have a sibling with a suspicion of or diagnosis of Autism**."*
- **Ages:** 0–36 months. Appointments *"at six, 12, 18, 24, 30 and 36 months of age"*, ~1–1.5 hours, in person at a
  designated York Region office.
- **How to apply:** *"Parents may call the KIDS Line at 1-888-703-KIDS (5437) for more information and will be directed
  to an intake worker who will confirm eligibility."* Professional referral by ERIK + referral form, fax 905-762-2115.
- **Why it matters:** this is a *sibling-of* eligibility gate — a shape our data has almost nowhere, and exactly the kind
  of thing a family never learns exists.
- **Confidence:** HIGH. **New?** YES.

### 5. KIDS Line — 1-888-703-KIDS (5437)
- **What it is:** York Region's single intake line for children's developmental services — the front door to ICDS, ISS,
  Autism Sibling Monitoring, CTN Therapy Services and the Preschool Speech and Language Program.
- **Quoted role:** *"Parents may call the KIDS Line at 1-888-703-KIDS (5437) for more information and to be directed to
  an intake worker who will: Explain programs and services; Ask questions about the child's development; Suggest
  resources for the child and family to access; Refer to other services in the community for additional support."*
- **URL:** `https://www.york.ca/support/childrens-services/kids-line` — in sitemap.
- **Suggested kind:** `intake_routing`. **This is the York equivalent of a SmartStart Hub number and we do not carry it.**
- **Confidence:** HIGH. **New?** YES.

### 6. Therapy Services (OT/PT) — two streams, one of which is York-funded
- **Quoted:** *"Therapy services are funded by York Region and by the Children's Treatment Network (CTN). There are two
  streams of services: Early Intervention Services (EIS) Collaborative Consultation; CTN-funded occupational therapy and
  physiotherapy or CTN Therapy Services."*
- **CTN stream eligibility, quoted:** *"Children from birth to school entry who have functional limitations resulting
  from neuromotor, neuromuscular, degenerative, or chronic musculoskeletal conditions. In the absence of a diagnosis,
  eligibility is determined following a therapy screen appointment with a therapist (OT or PT)."*
- **What the OT/PT actually authorise (operationally the valuable bit), quoted:** PT *"Prescribe equipment (such as
  walkers and standing frames) and specialized positioning devices (such as braces and garments)"*; OT *"Prescribe
  seating and materials (such as hand splints, wheelchairs and bath seats)"* and *"Recommend changes to the environment
  (such as home, vehicle and classrooms) to promote accessibility and function"*. **This is the prescriber route into ADP
  funding for a preschool child in York** — a link our CTNSY row does not currently make.
- **Exit rule, quoted:** *"The child enters school or turns five years and 11 months of age."*
- **Access:** KIDS Line 1-888-703-KIDS, or **CTN ACCESS 1-866-377-0286**, or fax referral to 905-762-2115.
- **Disposition:** DEPTH on `loc_ctn_simcoe_york` + a York-Region-funded stream we do not name.

### 7. Social ABCs — delivered by York Region ICDS in all nine municipalities
- **Quoted:** *"York Region Infant and Child Development Services (ICDS) is proud to continue to support the delivery of
  Social ABCs (one of the CMEY programs offered by the OAP). **York Region is now delivering Social ABCs across all nine
  municipalities.**"*
- **Eligibility, quoted:** *"Children who have a diagnosis of autism, have registered with the OAP and are ages 12 to 48
  months (four years) at the start of intervention may be eligible for the CMEY program. To access CMEY services,
  families must be invited by the Ministry of Children, Community and Social Services to participate."*
  Target group per Social ABCs: *"toddlers between the ages of 12 months and 42 months, who are displaying social and/or
  communication challenges."* Free, *"available for up to six months per child."*
- **CMEY registration route in York, quoted:** *"please contact YSAN by email … or phone at 1-800-283-3377."*
- **Disposition:** DEPTH on the OAP row + on `loc_ysan` (adds YSAN's phone **1-800-283-3377** and names York Region as a
  CMEY delivery agent). **New?** the York-as-deliverer fact is new.

### 8. York Region Preschool Speech and Language Program (YRPSLP)
- **What it is:** the preschool speech-language program for York, referenced repeatedly as a destination of EIS referrals.
- **URL:** `https://www.childdevelopmentprograms.ca/speech-and-language/` — linked from york.ca; **not fetched by this
  finder** (see hunt record). **NEEDS-VERIFICATION** — the host org (childdevelopmentprograms.ca) is not in the inventory
  and needs its own six-test pass.
- **Referral route, quoted from york.ca:** *"If there are speech and language concerns, families are referred to the York
  Region Preschool Speech and Language Program (YRPSLP) to meet with a speech language pathologist (SLP) for an assessment."*

### 9. Positive Early Childhood Education Program (PECE) — OUT OF SCOPE (provider training, not a family benefit)
- Educator training program, *"Early learning and child care programs must already be enrolled with Inclusion Support
  Services to participate."* Recorded so a later sweep does not re-open it.

---

## ⭐ THE HIDDEN INDEX — York Region's EARLY YEARS SUPPORT SERVICES REGISTRY (51 records, JS-only)
- **URL:** `https://www.york.ca/support/childrens-services/early-years-support-services-registry` — **JS-only.**
  The rendered HTML contains the heading and a filter widget and **NO records at all** (2 `views-row` shells, zero
  titles). A fetch-only agent reads this page as empty. **This is the exact failure mode the brief warns about.**
- **How I got it (method, for the runbook):** the page is a Drupal `simple_sitemap`/Views block. Read
  `drupalSettings` out of the raw HTML for `view_name=early_years_support_services_registry`,
  `view_display_id=block_1`, `view_path=/node/58081`, `view_dom_id=…`, then POST those to
  `https://www.york.ca/views/ajax?page=N` with `X-Requested-With: XMLHttpRequest`. **The `page` parameter must be in
  the URL QUERY STRING — putting it in the POST body is silently ignored and every page returns page 0.** 11 pages
  × 5 = **51 records recovered.** No login, no browser needed.
- **What it is:** the Region's own curated index of early-years supports, with themes *Child Care Supports · Child
  Development · Child Mental Health · Family Support and Training · **Funding Supports** · Screening Tools*.
- **Why it matters:** it is a SERVICE MANAGER'S OWN PROGRAM INDEX for children — the brief's "grant-recipient list"
  pattern. It names local agencies and it names funding programs with deadlines.

### Full record list (51)
R.I.S.E. · Red Flags Guide · Mental Health Crisis Supports · Early Referral · Early Years Program Finder · School
Boards · Child Care Consultation · Children's Services · Positive Early Childhood Education · Children's Charity ·
Brief Resource Service · Financial Assistance · York Region on a Budget · Disability Tax Credit · Housing and Shelters ·
Respite Funding · Incontinence Supplies Grant Program · Easter Seals · Special Services at Home · ACSD · Child Care Fee
Subsidy · Learning Disabilities advocacy · EarlyON Child and Family Centre · Breastfeeding Clinics · Nurse-Family
Partnership · Healthy Babies Healthy Children · Transition to Parenting · Bounce Back & Thrive · Watch, Wait, Wonder ·
Positive Parenting Program · Trauma Therapy · Child and Family Counselling/Therapy · Mental Health Services · Dental ·
Behaviour Intervention · Case Coordination · Blind-Low Vision Program · Infant Hearing · Nursing · Autism Ontario ·
Ontario Autism Program · Physical Therapy · Diagnostic and Medical Consultation Service · Feeding Assessment and
Consultation Services · Audiology · Occupational Therapy · Speech-Language Pathologists and Audiologists · Preschool
Speech and Language · Neonatal Follow-up Services · Inclusion Support Services · Infant/Child Development Services

### LOCAL AGENCIES NAMED IN THE REGISTRY THAT ARE **NOT** IN THE YORK INVENTORY
Each is a NEEDS-VERIFICATION lead for finder 06 (agency snowball) — the Region naming them is test 1 (independently
verifiable) but not the whole six-test bar. Quoted service prose attached so the disability hook is on record.

1. **York Hills Centre for Children, Youth and Families** — named as a provider of *"Child Care Consultation"*,
   *"Child and Family Counselling/Therapy"* and *"Mental Health Services"*. **York's lead children's mental health
   agency and we carry nothing for it.** Registry prose: *"Specialized mental health services are available to families
   who have children under seven years old with moderate to severe emotional or behavioural problems…"*
2. **Kinark Child and Family Services** — same three entries. Registry prose as above.
3. **Family Services York Region** — *"Child and Family Counselling/Therapy"*, *"Mental Health Services"*.
4. **Jewish Child and Family Services (JF&CS)** — named under *"Mental Health Crisis Supports"* (a 24/7 crisis line)
   and counselling. URL given by the Region: `http://www.jfandcs.com`.
5. **Cedar Centre — Child, Youth and Family Program** — trauma therapy. Quoted: *"a family-centered, strength-based
   service for children ages three to 18 and their caregivers … Using a variety of modalities such as Trauma
   Focused-CBT, Somatic Experiencing, and EMDR."*
6. **Learning Disabilities Association of York Region (LDAYR)** — quoted: *"Provides leadership in Learning Disabilities
   advocacy, research, education and services and strives to advance the full participation of children, youth and
   adults with Learning Disabilities (LD) in society."* **An LD-specific body for York; we carry none.**
7. ⭐ **Mackenzie Health — Centre for Behaviour Health Science** — the behaviour-intervention service, and its catchment
   and eligibility are quoted by the Region: *"Provides care for individuals living in **York Region or Simcoe County**
   who have a developmental disability with a significant cognitive delay, autism or are living with the effects of an
   **acquired brain injury**. … Behaviour intervention is provided to **children and adults** through a comprehensive
   assessment followed by positive-based teaching and programming. A full range of challenging needs are addressed and
   include general management issues, aggression, self injury, skill promotion, and social problem solving."*
   **This is an ADULT-and-child specialised behaviour service covering the whole 0–65 frame, with an ABI hook —
   the single most valuable agency lead in the registry.**
8. **Tri-Regional Blind or Low Vision Program** — quoted catchment: *"supports children residing in the **York and Durham
   Regions, Peterborough, Northumberland, Haliburton Counties and City of Kawartha Lakes**"*, *"children from birth to
   school entry who are blind or have vision loss."* (An out-of-area host serving York — explicitly in scope per brief.)
9. **Tri-Regional Infant Hearing Program** — same catchment; *"monitoring babies who are at risk for hearing loss,
   audiology services, family support services with social workers and communication development services."*
10. **Jennifer Ashley Children's Charity (JACC)** — a **diagnosis-gated family fund**, quoted: *"has helped almost
    14,000 seriously ill children and their families with funding for hospital and household costs, specialized care,
    medical treatments and therapies. They only provide funding for children who have one or more of the following
    diagnosis: Physical disability; Severe medical issue that cannot be controlled by medication and disrupts the life
    of the child and family; Mental health disorders."* ⚠ Check against `notes/provincial_funder_register.md` before
    treating as new — but the Region naming it is a strong signal.
11. **Counselling Services for York Region** — named as a counselling provider; no prose beyond the shared entry.
12. **Salvation Army Housing and Shelters** — quoted: *"help men, women, families and children experiencing or at risk
    of homelessness; they are especially concerned with supporting those experiencing long-term homelessness and facing
    housing exclusion."* NO disability hook stated → likely OUT-OF-SCOPE as a row; recorded for routing.

### PROGRAM-LEVEL finds inside the registry
- ⭐ **Children's Respite Flexible Funding (delivered in York by Kerry's Place)** — DEPTH on `loc_kerrys_place`, and it
  carries **a hard annual deadline we do not carry anywhere**. Quoted: *"The Children's Respite Flexible Funding is from
  the Ministry of Children, Community and Social Services to serve as an enhancement for families to access respite
  services in their community. **Families can only apply for these funds once a year (between January and mid-February)**
  and there is no guarantee of the availability of these funds in future years."* A caregiver who misses that window
  waits twelve months. **SHIP as depth.**
- **Children's Treatment Network Brief Resource Service (BRS)** — DEPTH on `loc_ctn_simcoe_york`. Quoted: *"can identify
  an initial action plan and help CTN families who are **waiting for service coordination**, or are preparing for a
  transition. BRS may be used to assist children or youth with special needs and their families access **funding, camps,
  respite and other services**."* This is the "what do I do while I'm on the CTN waitlist" answer.
- **YSSN Children's Case Coordination** — DEPTH on the YSSN rows; quoted eligibility: *"Providing services for children
  and youth (**between birth and 19 years of age**) and families who live in York Region and are currently involved with
  service providers in York Region. The child or youth has complex social, emotional, developmental and/or physical
  service needs."*
- **CTN specialist clinics named:** *Diagnostic and Medical Consultation Service* — *"diagnostic assessments for children
  a query of Autism Spectrum Disorder and medical follow up and consultation for children with cerebral palsy or complex
  developmental, medical and/or physical needs"*; *Feeding Assessment and Consultation Service (FACS)*; **Audiology —
  *"offered at the Children's Treatment Network Richmond Hill site"***. DEPTH on `loc_ctn_simcoe_york`.
- **R.I.S.E. (Resources for Inclusion Support in Early Learning Settings)** — the wrapper around Inclusion Support
  Services. Quoted: *"a series of wraparound supports available to early learning and child care programs to support the
  inclusion of all children with varying abilities"*, including *"funding for classroom assistants"*. Provider-facing,
  but the funded-classroom-assistant line is what makes a placement possible for a disabled child. Parent page:
  `https://www.york.ca/support/childrens-services/funding-child-care-operators`.

### ⚠ STALENESS FOUND IN THE REGION'S OWN REGISTRY — a correction candidate for york.ca, and a caveat for us
The **"Nursing"** record still reads: *"The **Central Local Health Integration Network (LHIN)** provides nursing services
to children with complex health conditions and disabilities… **LHIN care coordinators**…"* and the **"Physical Therapy"**
record still lists *"LHIN Home and Community Care"* as a provider. **Ontario's LHINs were dissolved and home care moved
to Ontario Health atHome.** So: (a) treat the registry's currency as MIXED — it is maintained unevenly; (b) this is
direct evidence bearing on the `oh_athome_branch` cell — **york.ca does NOT state the Ontario Health atHome routing; it
still names the dissolved LHIN.** Handing that to finder 04, which owns the cell.

---

### York Region Child Care Fee Subsidy — HAS A SPECIAL-NEEDS STREAM (we carry no York child care subsidy row at all)
- **What it is:** the Region's licensed-child-care fee subsidy for children under 13.
- **Who runs it:** York Region Children's Services (regional / CMSM). First-come-first-served, waitlisted.
- **Catchment:** *"Live in York Region"*.
- **⭐ Disability hook — the need test, quoted:** *"Parents/caregivers must have a need during child care hours due to:
  Being employed; Attending an educational or training program; **Having an exceptional circumstance (in child or parent)
  such as a physical or social/emotional need that requires the child to be in child care**."*
  **This is the disability door: a non-working parent qualifies on the CHILD's or the PARENT's disability.** It is
  corroborated by the Region's own form, published on the same page: **"Form CCS 6: Verification for Need for Child Care
  – Special Needs, Significant Risk or Exceptional Circumstances"** (`/media/100431/download`).
- **Priority, quoted:** *"Priority is given to: Families who meet priority consideration criteria such as **when the
  health and well-being of a child is at risk**"*.
- **Ages:** under 13. School-age stream *"ages 3.8 to 12"* for before/after school.
- **Cost / value, as published (income limits table):** 2 persons $43,000 · 3 $53,000 · 4 $61,000 · 5 $68,000 ·
  6 $74,500 · 7 $80,500. Daily parent fee under the provincial income test: net family income $20,000 → **$0.00/day**;
  $30,000 → $4.00; $40,000 → $8.00; $50,000 → $19.00; $60,000 → $31.00; $70,000 → $42.00.
- **Appeal right, quoted (mandatory to carry — it has a clock):** *"You have the right to appeal decisions related to
  Child Care Fee Subsidy. Submit the review appeal request form **within 15 business days** of receiving the decision."*
  (Form CCS 24, `/media/73621/download`.)
- **Document deadline, quoted:** *"upload your most recent Notice of Assessment or Canada Child Benefit Notice to the
  portal **within 60 days** or the application will be declined."*
- **How to apply:** Children's Services Portal `https://www.missioninc.com/cso/york/en-ca/`; or **KIDS Line
  1-888-703-KIDS (5437)**; OW recipients go through their caseworker or **Access York 1-877-464-9675**.
  Eligibility meeting takes 1–1.5 hours; *"A translator is available if needed."*
- **Waitlist reality, quoted:** *"Wait times for Child Care Fee Subsidy vary and are based on the date the application was
  received, next available appointment for eligibility meeting, priority status and funding availability."*
- **URL:** `https://www.york.ca/support/financial-assistance/child-care-fee-subsidy` — **LOADED-OK**.
- **Contact:** Access York 1-877-464-9675, TTY 711, Mon–Fri 8:30–4:30; KIDS Line 1-888-703-KIDS.
- **Currency evidence:** live calculator + live portal, a published current income-limit table and fee table, current
  numbered form set (CCS 6/15B/17/18/21/24).
- **Confidence:** HIGH. **New?** YES — no York child-care-subsidy row exists.

---

## York Region COMMUNITY PARTNERSHIPS AND SUPPORT SERVICES — three social-work programs in community housing
Found by sweeping `/health/seniors-services/` — **a path a disability-shaped crawl skips entirely**, and two of the
three programs have NO age gate. Exactly the Hamilton-pilot silo pattern.

- **Parent page:** `https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents` — **LOADED-OK**
- **The authoritative eligibility table is in the INTAKE FORM PDF, not on the web page:**
  `https://www.york.ca/media/101391/download?attachment` → HTTP 200, `filename=CISS-Form_0.pdf`,
  `last-modified: Wed, 27 Sep 2023`, 6 pages, form number **23-2056**, extracted with `pypdf`.
- **Single intake for all three, quoted:** *"Once completed, please email this form to **CISS.Intake@york.ca** or fax it
  to **905-830-5023**. Please contact the Intake Representative at **1-877-464-9675 ext. 73433**."*
- **Referral sources accepted, quoted:** *"Self · Family Member · **Caregiver** · Housing York Inc. · Housing Access Unit ·
  Rent Supplement Program · Agency/Other"* — **a caregiver can refer directly.** That is worth carrying on its own.

### 1. Housing Support Services (HSS) — Social Worker for Housing York Inc. residents — **NO AGE GATE**
- **Eligibility, quoted verbatim from the intake form:** *"Households must: **Reside in a Housing York Inc. building**;
  Consent to service and participate in service plans."* — **no age limit, no income test.**
- **Disability hook, quoted:** *"Provides households with Social Worker supports that offer psycho-social assessments,
  case management, supportive counselling, referrals, and advocacy when managing situations, such as: **Mental health
  concerns**; Complex family dynamics; Tenant conflict; System navigation; Eviction prevention; **Hoarding, clutter,
  housekeeping**."* The brochure adds: *"Advocating for client needs, including for **physical and mental health
  supports**"* and *"Managing hoarding and clutter"*, *"Preventing eviction"*.
- ⚠ **Scope boundary the Region states itself, quoted:** *"**People with severe primary mental health diagnosis may be
  better served by a mental health case manager or healthcare provider.**"* — i.e. serious mental illness routes to YSSN
  Streamlined Access instead. Carry the boundary, it stops a wrong referral.
- **Crisis boundary, quoted:** *"Anyone experiencing a mental health crisis should call 1-855-310-COPE (2673)."*
- **Brochure:** `https://www.york.ca/media/121771/download?attachment` → HTTP 200,
  `filename=CHS-HS-BRO-Social-Work-Program-for-Housing-York-Inc-Residents.pdf`, **last-modified 2025-03-03**, doc code 24-HS4-243.
- **Confidence:** HIGH. **New?** YES.

### 2. Community Housing Family Support Worker (FSW) — **NO AGE GATE, and an unusual EXCLUSION**
- **Eligibility, quoted verbatim from the intake form:** *"Households must: Live in York Region; **Not receive Ontario
  Works**; Have financial or program navigation concerns; Consent to service."*
- ⚠ **The web page and the form DISAGREE on catchment.** Web page: *"individuals and families who live in **community
  housing** across York Region."* Intake form: *"**Live in York Region**"* with no housing condition. **Flag for
  verification by phone — the difference decides whether a private-market York family with a disabled member can use it.**
- **Disability hook:** **NO EXPLICIT DISABILITY PROSE** → flagged NO-ELIGIBILITY-PROSE. The hook is functional, not
  stated: it is benefits navigation, quoted — *"Applying for tax credits, filing taxes and applying for income supports,
  such as Canada Pension Plan (CPP), Old Age Security (OAS) and Guaranteed Income Supplement (GIS)"*, *"income benefits
  system navigation"*, *"Keeping individuals and families in their homes and eviction prevention"*, *"Advocating to lower
  household expenses, such as phone, cable or utilities"*. **Note the listed income supports are CPP/OAS/GIS — ODSP and
  the DTC are NOT named**, which is itself a gap worth knowing about a benefits-navigation service.
- **Brochure:** `https://www.york.ca/media/121776/download?attachment` → HTTP 200,
  `filename=CHS-HS-BRO-Family-Support-Worker.pdf`, **last-modified 2024-10-18**.
- **Confidence:** MEDIUM (real and current, but the catchment contradiction is unresolved and there is no disability prose).
- **New?** YES.

### 3. Client Intervention and Support Services (CISS) — 60+, so only the 60–65 sliver is in our frame
- **Eligibility, quoted verbatim from the intake form:** *"Households must: Live in York Region; **Not live in long-term
  care**; **Be 60 years of age or over**; Consent to service."*
- **Purpose, quoted:** *"can help older adults **delay or avoid placement in long-term care** by providing in-home
  assessments, case management, counselling, referrals, psychoeducation, and support advocating for a client's needs."*
- **Its functional assessment is a disability assessment in all but name** (form §6): ADLs *"Bathing / Dressing / Eating /
  Toileting / Foot Care / Mobility … If yes, list the aids used"*; IADLs incl. *"Managing Money/Finances"*,
  *"Medication Management"*; conditions incl. *"Memory Problems · Parkinson's · Stroke · Mental Health"*; and
  *"8. Does the client have any of the following impairments?: Visual · Hearing · Speech"*; plus a psychiatrist field.
- **Brochure:** `https://www.york.ca/media/104416/download?attachment` → HTTP 200, `filename=CISS-Brochure-DIGITAL_0.pdf`,
  **last-modified 2025-01-08**. Areas of assistance include *"Support for family members/caregivers"*.
- **Disposition:** partially in scope (60–65 only). SHIP with the age gate carried explicitly, or record as a boundary.

---

### LOFT Crosslinks Street Outreach Van — York Region
- **What it is:** a mobile mental-health / harm-reduction / housing outreach van covering York Region, 7 days a week.
- **Who runs it, quoted:** *"York Region Public Health is a partnering agency working with the **Loft Crosslinks Street
  Outreach Van** that provides various mobile and harm reduction services to eligible clients at no charge."*
  Tier: charity (LOFT Community Services) in partnership with the Region.
- **Catchment, quoted:** *"for people who are street involved, homeless and at risk of being homeless at **various
  locations throughout York Region**."*
- **Disability hook, quoted:** services include *"**Mental health and addiction resources**"* and *"**Crisis support,
  intervention and prevention**"*; staffing includes *"**mental health workers** … **peer support workers**, housing
  outreach workers"*.
- **Cost, quoted:** *"Services and supplies are provided at no cost to eligible clients."*
- **Hours, quoted:** *"Seven days a week from 2 p.m. to 9 p.m. excluding STAT holidays."*
- **How to reach it, quoted:** *"To schedule a meeting place and time with the Street Outreach Van, call **1-866-553-4053**
  or **text 416-274-4972**."* — a text-first outreach service; that matters for someone who will not phone.
- **URL:** `https://www.york.ca/support/street-outreach` — **LOADED-OK**.
- **Confidence:** HIGH.
- **Disposition:** SHIP as a York service + **DEPTH on `loc_loft_community_services`** — the row currently has no York
  street-outreach arm and no York-facing phone/text.
- **New?** YES.

---

## ⭐⭐ `residential_care_subsidy` — **SETTLED AS A PROGRAM.** York Region HOUSING WITH SUPPORTS (formerly domiciliary hostels)
**The Peel naming lead was exactly right, and it is why this was found.** The cell name never appears on york.ca;
the sitemap has zero hits for `domicil`, `residential-care` or `rest-home`. The program is filed as **"Housing with
Supports"** at `/support/housing/housing-supports` — a slug that reads like generic housing-help boilerplate.
**Provenance chain, worth recording as method:** the legacy A–Z index (`/a-z-services`) still carries the old label
*"Housing with Supports"* pointing at the dead WCM path `/support/housing/housingwithsupports/housingwithsupports`;
probing `/support/housing/housing-with-supports` → **404**, `/support/housing/housing-supports` → **200**.

- **What it is, quoted:** *"**Housing with supports (formerly domiciliary hostels)** offers housing and daily meals for
  people who need supervision of their daily living activities. **These are permanent homes for most people who stay
  there.**"*
- **Who runs it:** The Regional Municipality of York — Community and Health Services / Social Services. Regional / CMSM.
  The Region **licenses** the homes: Lodging Bylaw, and it pays the per-diem-equivalent subsidy to the home.
- **What the money covers, quoted:** *"York Region may be able to offer financial help to pay for housing at a home.
  This funding is for people who cannot pay the full cost on their own. Assistance covers: **The cost to stay at the
  home**; **A monthly allowance to cover personal needs expenses**; **The cost of special services offered at the home**."*
- ⭐ **Disability hook — the eligibility test, quoted VERBATIM AND IN FULL:**
  > *"To qualify for assistance, individuals must: **Be at least 18 years of age**; **Require supervision in activities
  > of daily living**; **Not be eligible for long-term care**, and **Require financial help***. They also must either:
  > **Be the recipient of mental health services or have a mental health diagnosis**; **Have a physical and/or
  > developmental disability verified by a medical doctor, hospital or referral source**, or **Be a frail, elderly
  > person**."* (*"*This will be assessed by York Region staff."*)

  **This is a squarely in-scope 18–65 disability program**: two of the three qualifying limbs are a mental health
  diagnosis and a physical/developmental disability, with a doctor/hospital/referral-source verification route. The
  "frail elderly" limb is the 65+ one; the other two are not age-capped upward.
- **Ages:** 18+. No upper limit stated.
- **Cost / value:** subsidy amount not published; assessed by York Region staff. **No dollar figures on the page** —
  a verifier should phone Access York for the current per diem and personal-needs allowance.
- **How to apply — and it is an UNUSUAL route worth carrying, quoted:** *"**Contact the home you are interested in and
  make an appointment to visit.** The staff will help you decide if the home will meet your needs. They can also help
  you find out if financial help may be available. When you choose a home, **the home staff will contact York Region**
  and set up an appointment for you. You will meet with York Region staff to talk about your finances and find out if
  you qualify for help."* — **the family approaches the HOME first, not the Region.** Anyone who calls the Region first
  is starting in the wrong place.
- **Oversight, quoted:** *"All homes undergo inspections conducted by authorized regulatory bodies to ensure compliance
  with applicable standards and safety requirements."* … *"All homes are supervised 24 hours a day, seven days a week."*
- **URLs:**
  - `https://www.york.ca/support/housing/housing-supports` — **LOADED-OK** (curl 200, 224KB)
  - `https://www.york.ca/fr/support/housing/logements-avec-services-de-soutien` — French version, linked
  - `https://www.york.ca/support/housing/housing-with-supports` — **404** (the A–Z's legacy label)
  - `https://www.york.ca/media/107191/download?attachment` — **Lodging Bylaw**, HTTP 200, `filename=Lodging-Bylaw.pdf`,
    `last-modified: 2022-07-07`, 21 pages, extracted with pypdf: **"THE REGIONAL MUNICIPALITY OF YORK · BILL NO. 74 ·
    BYLAW NO. 2014-71 · A bylaw to provide for the issuance of licences for lodging houses"**, administered by
    *"the **General Manager of Social Services** of The Regional Municipality of York"* and the *"Commissioner of
    Community and Health Services"*. **This is the legal instrument behind the program — the by-law-language route the
    Peel sweep used, confirmed for York.**
- ⭐ **THE HOME LIST IS ITSELF A PROVIDER INDEX — 22 licensed homes with addresses and phone numbers**, and three of
  them state a MENTAL-HEALTH-specific mandate in the Region's own words:
  - **Halsey Lodge**, 875 Lake Drive East, Jackson's Point L0E 1L0 — 905-722-8001 — *"a home for residents with mental
    health illnesses who cannot function independently. **It also provides short-term respite care.**"* ⭐ **A respite
    bed for an adult with mental illness — a `respite_provider` fact for adults, which our York data does not have.**
  - **Heritage Lodge York Region**, 508 College Street, Newmarket L3Y 6M5 — 905-853-1587 — *"a home for residents with
    mental health illnesses who cannot function independently."*
  - **Hillcrest Residential Home**, 208 Prospect Street, Newmarket L3Y 3T3 — 905-895-3231 — same wording.
  - **Sunnybrook Residential Care Home**, 825 Lake Drive East, Jackson's Point L0E 1L0 — 905-722-3184 — *"offers many
    social and **job-related activities** in-house and in the community."*
  - Two homes are flagged **fully accessible**: **Cobblestone Lodge** (15029 Yonge St, Aurora L4G 1M3, 905-841-9390) and
    **Parkview Manor** (683 Gorham St, Newmarket L3Y 1L5, 905-895-9064).
  - Gender-restricted homes (material to a placement decision): **Queenview Residential Home** (2729 Doane Rd,
    Queensville L0G 1R0, 905-478-4817) *"all-female"*; **Brigitta's Residential Home** (128 Arden Ave, Newmarket L3Y 1Z4,
    905-895-5890) *"all-female"*; **Botsford Place** (445 Botsford St, Newmarket L3Y 1T1, 905-895-3983) *"all-male"*;
    **Pipe and Slipper Home** (2926 Old Homestead Rd, Keswick L4P 3E9, 905-476-3601) *"family-operated home for males"*.
  - Full roster by municipality — **Aurora:** Cobblestone Lodge. **East Gwillimbury:** Cedar Lane Residential Home
    (19704 Holland Landing Rd, L9N 1M8, 905-836-4272) · Country Living Retirement Home (5091 Mount Albert Rd, Mount
    Albert L0G 1M0, 905-473-2731) · MacDonald House Seniors Inc. (688 Mt. Albert Rd, Holland Landing L9N 1P1,
    905-715-7785) · The Newmarket Residence (3248 Davis Dr, L0G 1V0, 905-895-9353 — *"Short or long-term placements are
    available"*) · Queenview · Valley View Rest Home (1345 Ravenshoe Rd, Queensville L0G 1R0, 905-478-2221) · Westwood
    Manor (9 School St, Holland Landing L9N 1K9, 905-836-9199). **Georgina:** Fairpark Manor (85 Fairpark Lane, Sutton
    West L0E 1R0, 905-722-8899) · Halsey Lodge · Hilltop Manor Retirement Residence (233 Glenwoods Ave, Keswick L4P 2W7,
    905-476-4712) · Pipe and Slipper Home · Sunnybrook Residential Care Home · Victoria House (961 Metro Rd N, Keswick
    L4P 3E9, 905-989-1016). **Newmarket:** Botsford Place · Brigitta's · Brookside Lodge (542 Wellington St, L3Y 3T4,
    905-853-7342) · Heritage Lodge · Hillcrest · Parkview Manor · Prospect House (137 Prospect St, L3Y 3T3, 905-868-8057).
  - ⚠ **Geographic reality worth stating to a family: there are NO homes in Vaughan, Markham, Richmond Hill, King or
    Whitchurch-Stouffville.** Every one of them is in the northern half of the Region (Aurora, East Gwillimbury,
    Georgina, Newmarket). A Markham family will be placed an hour from home.
- **Currency evidence:** live page with 21 homes carrying current phone numbers; the governing Lodging Bylaw file was
  re-served 2022-07-07; the "formerly domiciliary hostels" wording matches the province's post-2013 CHPI terminology.
- **Confidence:** HIGH.
- **Modality + provenance:** the STALE legacy A–Z index gave the program's real name → 404 on the legacy slug → the live
  slug. **Precisely the "A–Z sweep finds what the disability crawl misses" pattern the task predicted.**
- **New?** YES. **This settles the `residential_care_subsidy` cell as a PROGRAM, not an absence.**

---

## ⭐ THE SERVICE MANAGER'S GRANT LIST — York Region COMMUNITY INVESTMENT FUND (2026 funded projects)
- **URL:** `https://www.york.ca/business/assistance-non-profits/community-investment-fund` — **LOADED-OK** (curl 200, 257KB).
  Parent `https://www.york.ca/business/assistance-non-profits` — **LOADED-OK**.
  Found via the legacy A–Z entry *"Funding for Non-Profits → communityinvestmentfund"*. **Filed under `/business/`, which
  is why a disability-shaped or `/support/`-shaped crawl never reaches it.**
- **What it is, quoted:** *"The Community Investment Fund invests in local initiatives delivered by not-for-profit
  community agencies and other partners. These initiatives target gaps in the delivery of human services, complement or
  enhance Regional programs and deliver on policy priorities set by Regional Council."*
- **Currency evidence — dated and live:** an open call, quoted: *"York Region's Community Investment Fund is now accepting
  applications for Housing Stability projects… Stream One: Supports homelessness prevention and tenancy stabilization;
  Stream Two: Funds coordinated, targeted supports for people experiencing or at risk of homelessness **with complex
  needs**."* **"Deadline to Apply: Tuesday, September 1, 2026 at 4:30 pm"** and an info session *"Friday, August 14,
  2026, from 10:30 a.m. to 11:30 a.m."* — i.e. this page is current to **this month**. (Agency-facing, not family-facing;
  recorded as currency evidence and as a sector signal, not as a family benefit.)
- **Why it is a find:** the "2026 Funded Projects" roster is **the Region's own map of who actually delivers mental-health,
  disability and housing-stability service in York**, with a one-line description of each funded service and a live URL.
  This is the brief's "a service manager's grant list is itself a program index" pattern, and it produced more York
  agencies than any other single page on the site.

### Funded projects with an explicit DISABILITY / SERIOUS-MENTAL-ILLNESS hook (quoted) — agencies NOT in the York inventory
1. ⭐ **VHA Home Healthcare — "Rebound and Reclaim"** — *"Comprehensive cleaning services and ongoing support to
   **individuals with serious mental illness and/or physical disabilities, at-risk of eviction**."* `https://www.vha.ca/`
   — **the single most explicitly disability-gated grant on the list**, and a service category (hoarding/heavy-clean
   eviction prevention for disabled tenants) we carry nowhere.
2. ⭐ **CHATS (Community and Home Assistance to Seniors) — "Hoarding/Tenancy Risk Reduction Services"** — *"Support to
   **low-income adults living with mental illness, specifically hoarding disorder**, to achieve sustainable and positive
   behaviour change that reduces risk of housing loss."* `https://chats.on.ca/` — note the program is **adults**, not
   seniors, despite the agency's name. **Do not filter CHATS out as seniors-only on the strength of its name.**
3. ⭐ **LOFT Community Services — "Crosslinks Supported Eviction Prevention"** — *"Individualized and group-based
   life-enrichment supports tailored towards addressing challenges for **tenants in social housing experiencing complex
   mental health and addiction challenges** so that they can live sustainably and independently in their communities."*
   **DEPTH on `loc_loft_community_services`** — a third York-specific LOFT arm (with the Street Outreach Van above).
4. **Lance Krasman Memorial Centre for Community Mental Health (Krasman Centre)** — *"Peer Support Pathways to
   Well-being — Peer-based recovery education group services that will provide access to immediate support and mental
   health resources"* and *"Miijim Taaswin (Food Cupboard) — Enhancing food distribution and access in northern Georgina
   and Georgina Island First Nation."* `https://krasmancentre.com`. **Corroborates the orchestrator's Streamlined-Access
   partner lead from a second independent Region source, and adds its legal name and two current funded services.**
5. **Midaynta Community Services — "Mental Wellness for Housing Stability"** — *"Clinically trained Mental Well-Being
   Support Worker and a structured **Intensive Case Management** model to serve high-risk clients experiencing **mental
   health crises alongside housing instability** in York Region."* `https://midaynta.com/`
6. **Hong Fook Mental Health Association — "Asian Youth Mental Health Clinic Counselling"** — *"Counselling,
   psychoeducational groups, and community outreach to immigrant youth of Asian ethnicity **aged 12 to 29**, and their
   families."* `https://hongfook.ca/` — a named age band squarely inside our frame.
7. **Canadian Centre for Men and Families — "Men's Mental Health and Stabilization Initiative"** — *"Specialized
   **psychotherapy, case management**, and related supports for vulnerable adult men."* `https://www.menandfamilies.org`
8. **John Howard Society of York Region** — *"New Paths — Trauma-informed supports for justice-involved individuals…
   fostering healing, reunification, and **positive mental health** for all family members"* + *"Service Navigator
   Pilot"*. `https://johnhoward.on.ca/yorkregion/`
9. **360kids** — *"Black Mental Health & Wellness Counsellor"*, *"Landlord Engagement Specialist"*, *"Youth Mobile
   Pop-Up Project — Mobile, community-based crisis intervention and prevention through outreach supports for youth at
   risk of homelessness or criminal involvement, including food security, **mental health and addiction support**, life-
   skills and pre-employment programming."* `https://www.360kids.ca/` — York's principal youth-homelessness agency.
10. **CAYR Community Connections** — *"Thrive Together: 2SLGBTQIA+ Youth Wellness Initiative … through **mental health
    promotion, early intervention**, and life skills development."* `https://cayrcc.org/`
11. **Chippewas of Georgina Island — "Circle of Care Team"** — *"Culturally grounded mobile wellness team that provides
    **wraparound mental health and addictions support**, including aftercare, for both on- and off-Georgina Island
    Reserve Indigenous residents **across York Region**."* `https://georginaisland.com/` — **an Indigenous-specific
    mental-health service with a Region-wide catchment; York has zero Indigenous-service coverage in the inventory.**
12. **Blue Door Support Services** — *"Housing For All"*, Affordable Housing Land Trust. `https://bluedoor.ca/`
13. **The Housing Help Centre (York)** — *"Eviction Prevention Through Information Dissemination, Mediation, Settlement
    and Re-Housing"*. `https://www.shhc.ca/housing-help-york`
14. **Inn from the Cold Inc. — "Housing Retention Program"** — case management against repeat homelessness.
    `https://www.innfromthecold.ca/`
15. **Family Services York Region** — *"Community Cares South Central Richmond Hill"* + *"Outreach"*. `https://fsyr.ca`
    (Second independent Region source for this agency — it also appears in the Early Years registry above.)
16. **Canadian Centre for Housing Rights** — *"Housing Access, Stabilization, and Eviction Prevention — Legal
    information, advice, system navigation, and referrals to pro bono legal assistance for renters facing eviction and
    housing insecurity in York Region."* `https://housingrightscanada.com`
17. **Victim Services of York Region** · **Women's Support Network of York Region** (*"Crisis online chat and texting
    service"*) · **Yellow Brick House** · **York Region Centre for Community Safety** · **Jewish Family and Child
    Service of Greater Toronto** (*"Housing Program Worker"*) — GBV/victim-services cluster; disability hook not stated,
    recorded as routing knowledge.
18. **Association des Francophones de la Région de York — "Connexion Bien-Être Francophone"** — *"Mental well-being
    program created by and for Francophones in York Region."* `https://www.afry.ca/` — the French-language mental-health
    route for York.
- **Also named (no disability hook — routing knowledge only, do NOT sweep):** Agincourt Community Services Association ·
  Black Youth Write · Centre for New Immigrant Well-Being · Community Family Services of Ontario · Dnaagdawenmag
  Binnoojiiyag CFS · ENAGB Youth Agency · Human Endeavour · NACCA · Parents of Black Children · Play Forever · Routes
  Connecting Communities · Tribe Canada · Women's Centre of York Region · York Region Food Network · York Region Elite
  Basketball · ACSDC · Anishnabeg Outreach · East Gwillimbury Public Library · Georgina Community Food Pantry · HF Care ·
  JIAS · MACCA · Odeiwin Foundation · Community Legal Clinic of York Region (already carried).
- **Confidence:** HIGH that each agency is currently Region-funded (they are on the Region's own 2026 roster with a live
  URL). **NEEDS-VERIFICATION** on each as a shippable row — the grant description is not the agency's own eligibility
  prose, and the brief's six tests are not met by a funder mention alone. **Handing the whole block to finder 06.**

---

## The `/health/seniors-services/` silo — THREE 18+ programs a seniors-labelled path hides
**All three are explicitly `18 years and older`, and all three are filed under a URL path a disability crawl skips.**
Source: `https://www.york.ca/health/seniors-services/adult-day-programs` and
`https://www.york.ca/health/seniors-services/long-term-care-homes` — both **LOADED-OK**.

### York Region Adult Day Programs — **18+**, caregiver respite, and we carry nothing like it for York
- **What it is, quoted:** *"Adult Day Programs provide stimulating activities for eligible individuals **18 years or
  older** referred by Ontario Health atHome, and offer **caregivers support and respite**."*
- **Who runs it:** The Regional Municipality of York (regional). Referral gate: Ontario Health atHome.
- **Disability hook — the Region's own stream descriptions, quoted:**
  - *"For adults over the age of 18 with (including Alzheimer's disease) and other **cognitive impairments**."* [sic — the
    diagnosis word is missing on the live page; transcribed as published]
  - *"For adults over the age of 18 who live with **enhanced cognitive impairments and physical disabilities**, socially
    isolated, or diagnosed with another age-related illnesses…"*
  - *"For adults over the age of 18 who are frail, socially isolated, or diagnosed with dementia (including Alzheimer's
    disease), **an acquired brain injury or aphasia** or other age-related illnesses…"*
  **ABI and aphasia are named explicitly — this reaches well below 65.**
- **Exclusions, quoted (carry these; they are why a placement gets refused):** *"Individuals are not eligible if they
  require the following: **Management of severe disinhibited behaviours or disruptive agitation**; Management of any
  behaviours that are threatening to other clients or staff, or place the client or any other person at risk."*
- **Cost, quoted:** *"Each program has a **daily fee for service**. **Subsidies are available for qualified participants
  upon intake to the program.** Please contact Christina Burns at … 1-877-464-9675 ext. 76079."* (No fee figure published.)
- **Transport, quoted:** *"Families are encouraged to drop off and pick up their loved ones or **arrange transportation
  with York Region Transit Mobility On-Request**. Our staff can provide you with the Mobility On-Request application."*
  — **a direct link to `prog_york_mobility_on_request`, which our row does not currently make.**
- **Waitlist, quoted:** *"Participants on a waitlist to join the Adult Day Programs will be offered the opportunity to
  join **virtual programs** to socialize and engage with other clients."*
- **How to apply, quoted:** *"To be referred to our Adult Day Programs, contact **Ontario Health atHome Support Services
  at 1-888-470-2222**."*
- **Contact:** Christina Burns, **1-877-464-9675 ext. 76079**, Mon–Fri 8:30–4:30.
- **Confidence:** HIGH. **New?** YES. Fills a `respite_provider` / adult day-program gap for York.

### York Region Short Stay Respite Program — **respite BEDS for adults with disabilities**
- **Quoted in full:** *"Short stay beds are available for **seniors and adults with disabilities** to use while their
  regular caregivers are on vacation or need a rest. The Short Stay/Respite program offers family members relief from
  the physical, mental and emotional demands of caring for their loved ones."*
- **Planning warning, quoted:** *"Please note that if you wish to use these services **during the peak holiday season you
  are encouraged to book well in advance**."*
- **Route, quoted:** *"For adults who require complex or secured care, contact **Central Ontario Health atHome** to
  request a Short Stay/Respite bed in a long-term care home. Telephone: **1-888-470-2222**."* Link given:
  `https://ontariohealthathome.ca/long-term-care/short-stay/`.
- **Where:** York Region's own two homes — **Newmarket Health Centre** and **Maple Health Centre**, tel **1-866-967-5582**.
- **Why it matters:** this is **bed-based respite for a disabled adult**, a category York families otherwise have only
  through YSSN/Passport. **New?** YES.

### Convalescent Care Program
- **Quoted:** *"People who are leaving the hospital after an accident or illness but are not ready to return home can
  recover in a convalescent care bed. Convalescent care beds are available at **Newmarket Health Centre and Maple Health
  Centre**. All the services that are available to long-term care residents are available to clients staying in the
  convalescent care beds."*
- **Eligibility + cap, quoted:** *"This service is available to York Region residents while they recover from an accident
  or illness. **Residents are entitled to a maximum of 90 days of convalescent care.**"*
- **Cost, quoted:** *"This service is provided at **no cost**. Costs such as a telephone are extra."*
- **Route:** Ontario Health atHome, **310-2222 (no area code required)**.
- **New?** YES. A time-boxed post-hospital bed that a family in a discharge crisis needs to know exists.

### York Region's own LONG-TERM CARE HOMES — stated as **18+**, not seniors-only
- **Quoted:** *"York Region's two long-term care homes provide nursing and personal care services for **eligible adults
  18 years and older** who are no longer able to live in their own homes. Both homes specialize in meeting the needs of
  residents who require **complex care and those with cognitive impairments**."*
- **Subsidy, quoted:** *"The Government of Ontario determines rates for all long-term facilities. **The co-payment for a
  standard room can be subsidized depending on a person's income.** We will work with you to determine if you are
  eligible for a reduction."*
- Homes: Newmarket Health Centre · Maple Health Centre — **1-866-967-5582**. Substitute Decision Maker information
  package published at `/media/102101/download?attachment`.
- **Disposition:** in scope only at its edge (18+ LTC placement is real but rare under 65). Recorded, low priority.

### ✅ `oh_athome_branch` — york.ca DOES state the routing (handing to finder 04, which owns the cell)
york.ca names the branch and its numbers in the Region's own words: *"**(Central) Ontario Health atHome Support
Services**"* linking `https://ontariohealthathome.ca/long-term-care/`, with **1-888-470-2222** for adult day programs and
short-stay respite, and **310-2222 (no area code required)** for LTC and convalescent care. ⚠ **But the Region's own
Early Years registry is STALE on the same fact** — it still says *"The **Central Local Health Integration Network
(LHIN)** provides nursing services to children with complex health conditions and disabilities"* and lists *"LHIN Home
and Community Care"* as a provider. **So york.ca is internally inconsistent on this cell: current on the adult/LTC
pages, dissolved-LHIN-era on the children's registry.** Finder 04 should cite the LTC/ADP pages, not the registry.
