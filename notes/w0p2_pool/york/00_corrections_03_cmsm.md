# York — CORRECTIONS to rows Antonio ALREADY carries, from FINDER 03 (CMSM layer)
Sources: this finder's own york.ca sweep + sub-agent B (`york/03_sub_housing.md`) + sub-agent A
(`york/03_sub_ow_benefits.md`). **Nothing under `data/` was edited.** Every correction is quoted from the
responsible body's own page. Ordered by how badly a wrong answer would hurt a family.

---

## 1. ⚠ `prog_york_home_repair_program` — **VERIFY-OR-REMOVE. The row may not describe a live program.**
Sub-agent B's finding, and it is the most serious item here. York's Ontario Renovates is **OPHI capital repair
funding for HOUSING PROVIDERS** ($50K/unit forgivable loan), **not a homeowner program**, and its application
window **closed 4:30 p.m. February 28, 2020**. Method it used: five direct URL probes → all **404**; no sitemap
match; absent from the 2024 Housing Solutions Progress Report; the only homeowner trace is a *planned* 2014 pilot.
It correctly declined to treat york.ca's JS-only site search as evidence of absence.
**Action:** a verifier must establish whether a homeowner-facing York Region Home Repair Program exists today.
If it does not, this row is telling disabled York homeowners to apply for something that ended — the exact
failure mode the Toronto sweep found with Toronto Renovates.

## 2. ⚠ `prog_york_housing_stability` — the row is scoped too WIDE, and there is a second program we do not carry
`/support/housing/rent-and-utility-assistance` runs **two** programs split by benefit status:
- **Housing Stability Program — OW/ODSP RECIPIENTS ONLY**, with a **two-year lockout** between uses, and its own
  intake line **1-888-256-1112** (NOT Access York's 1-877-464-9675, which the row implies).
- **Homelessness Prevention Program (HPP) — everyone else**, with a published income table (1 person **$47,952**
  → 7+ **$126,870**) and a **broader** benefit list: **first AND last month's rent, mortgage arrears, and
  landlord-tenant mediation**.
**Why it matters:** a disabled adult on **CPP-D only**, or one whose **ODSP application is still pending**, is
*excluded* from the row we carry and belongs in the one we do not. As written, our row sends them to a door that
will refuse them. **Add the recipient gate + the two-year lockout + the correct phone number to the existing row,
and open a new row for HPP.**

## 3. `prog_york_housing_subsidy` — missing the disability-specific asset exemptions and bedroom rule
Add, from York's own materials (sub-agent B):
- Income limit **$80,000** / asset limit **$75,000**;
- ⭐ **RDSP is EXEMPT** from the asset test;
- ⭐ **"Trust fund for a person with disability, up to $100,000" is EXEMPT**;
- a **disability additional-bedroom rule**;
- the gate *"must be able to live independently, with or without supports"* — **with providers supplying no support
  services themselves** (so support has to come from elsewhere: this is the seam where a family is approved for
  housing and then has no care);
- **one-offer-or-cancelled**.
⚠ **And an internal york.ca CONTRADICTION to carry, not resolve:** the public FAQ says *"There are no other
priority categories in York Region"*, while York's own In-Situ FAQ says *"In-situ is a local priority category…
rank higher than most other applicants"* and lists **"Permanent or long-term disability (over 2 years)"** as a
qualifying circumstance, with a bridging benefit paid to the housing provider while waiting. **A disabled York
applicant reading the public FAQ would conclude no disability priority exists. It does.**
⚠ **Second contradiction:** the Rent Assistance sheet says accepting the benefit removes you from the wait list;
the 2020 Council report says households *"may reapply to the wait list after accepting the benefit."* **Carry
both or the answer misleads.**
- **Decision-useful number to add:** COHB waits averaged **2.3 years** vs **9.6 years** for a subsidized unit
  (2023 Progress Report).
- **Missing access route entirely — the accessible-unit doors (three of them):**
  1. **Request for Modified Accessible Unit** (form 22-2077, **physician-completed**), with the gate
     *"the use of a scooter or walker does not necessarily qualify"*;
  2. a **parallel accessible building-selection catalogue** distinct from the non-accessible one — approval changes
     which catalogue you choose from, under a **one-offer-only rule since 2021-01-01**;
  3. HYI's **Request for Internal Transfer + Medical Verification Form**, so a sitting tenant whose condition
     changes **does not restart on the wait list**.
  Forms are in the sitemap: `/resource/request-modified-accessible-unit`,
  `/resource/applicant-accessible-building-selection-form`, `/resource/applicant-non-accessible-building-selection-form`.

## 4. `loc_loft_community_services` — York has THREE LOFT arms, and our row names none of them
Beyond the routing correction the orchestrator already made (York applies via **YSSN Streamlined Access**, not
The Access Point), york.ca names two more York-specific LOFT services:
- ⭐ **LOFT Crosslinks Street Outreach Van** — *"York Region Public Health is a partnering agency working with the
  Loft Crosslinks Street Outreach Van…"*, *"for people who are street involved, homeless and at risk of being
  homeless at various locations throughout York Region"*, staffed with *"mental health workers, harm reduction and
  outreach workers, peer support workers, housing outreach workers"*. **Seven days a week, 2 p.m.–9 p.m., excluding
  STAT holidays. Call 1-866-553-4053 or TEXT 416-274-4972.** Free.
  (`https://www.york.ca/support/street-outreach` — LOADED-OK.)
- **Crosslinks Supported Eviction Prevention** — Region-funded 2026: *"Individualized and group-based
  life-enrichment supports tailored towards addressing challenges for tenants in social housing experiencing
  complex mental health and addiction challenges so that they can live sustainably and independently."*
**Action:** add both as York-scoped services on the LOFT row; the text-message contact is worth carrying on its own.

## 5. `loc_ctn_simcoe_york` (Children's Treatment Network) — four named services we do not carry
From the Region's own pages:
- **Brief Resource Service (BRS)** — *"can identify an initial action plan and help CTN families who are **waiting
  for service coordination**, or are preparing for a transition. BRS may be used to assist children or youth with
  special needs and their families access **funding, camps, respite and other services**."* — the "what do I do
  while I'm on the waitlist" answer.
- **Diagnostic and Medical Consultation Service** — *"diagnostic assessments for children a query of Autism
  Spectrum Disorder and medical follow up and consultation for children with cerebral palsy or complex
  developmental, medical and/or physical needs."*
- **Feeding Assessment and Consultation Service (FACS)** — feeding and swallowing.
- **Audiology** — *"offered at the Children's Treatment Network **Richmond Hill site**."*
- **CTN Therapy Services eligibility, quoted:** *"Children from birth to school entry who have functional
  limitations resulting from neuromotor, neuromuscular, degenerative, or chronic musculoskeletal conditions. In the
  absence of a diagnosis, eligibility is determined following a therapy screen appointment with a therapist."*
  **Exit rule:** *"The child enters school or turns five years and 11 months of age."*
- ⭐ **The prescriber link our row does not make:** CTN/EIS OTs and PTs *"Prescribe equipment (such as walkers and
  standing frames) and specialized positioning devices (such as braces and garments)"* and *"Prescribe seating and
  materials (such as hand splints, wheelchairs and bath seats)"* and *"Recommend changes to the environment (such
  as home, vehicle and classrooms)"*. **This is the route into ADP funding for a preschool child in York.**
- Access numbers to add: **CTN ACCESS 1-866-377-0286**; York intake fax **905-762-2115**.

## 6. `loc_kerrys_place` — a HARD ANNUAL DEADLINE we carry nowhere
York Region's Early Years registry names **Kerry's Place Respite Funding** and states, verbatim:
> *"The Children's Respite Flexible Funding is from the Ministry of Children, Community and Social Services to
> serve as an enhancement for families to access respite services in their community. **Families can only apply for
> these funds once a year (between January and mid-February)** and there is no guarantee of the availability of
> these funds in future years."*
**A family that misses that window waits twelve months.** This belongs on the row.

## 7. `loc_yssn_passport` / `loc_yssn_crisis` — Children's Case Coordination, with quoted eligibility
*"Children's Case Coordination works together with other agencies to help children, youth and their families in
York Region who have very complex social, emotional, developmental, and/or physical needs requiring a coordinated
service plan. Providing services for children and youth (**between birth and 19 years of age**) and families who
live in York Region and are currently involved with service providers in York Region."*
(Complements the orchestrator's B3 enumeration; this adds the age band and the "already involved with a provider"
precondition, which is a real gate.)

## 8. `loc_ysan` (York Simcoe Autism Network) — two additions
- **Phone: 1-800-283-3377** and it is the CMEY registration route for York, quoted from york.ca: *"If you have
  received an invitation from the OAP to participate in the CMEY program and would like to register, please contact
  YSAN by email … or phone at 1-800-283-3377."*
- **York Region itself is a CMEY delivery agent**, quoted: *"York Region Infant and Child Development Services
  (ICDS) is proud to continue to support the delivery of **Social ABCs**… **York Region is now delivering Social ABCs
  across all nine municipalities.**"* Social ABCs is for *"toddlers between the ages of 12 months and 42 months"*,
  free, *"available for up to six months per child."*

## 9. `prog_york_mobility_on_request` — a use-case link that is missing
York's Adult Day Programs page states, quoted: *"Families are encouraged to drop off and pick up their loved ones
or **arrange transportation with York Region Transit Mobility On-Request**. Our staff can provide you with the
Mobility On-Request application or you can download it at yrt.ca."* — i.e. **the day program hands out the
paratransit application.** Worth carrying as a route into Mobility On-Request.

## 10. `prog_york_homemakers_services` — VERIFIED ACCURATE (no change needed)
Sub-agent B checked it: the row matches the source, and **the source is genuinely thin** — no caps, no hours, no
income test published anywhere. This is *thin-where-real*, not skipped-for-expedience. Recorded so a later pass
does not re-open it.

## 11. Provincial/federal rows — the LOCAL delivery facts York adds (not corrections to the local rows, but to ours)
- **OW discretionary benefits:** York's door is **OPEN**, unlike Toronto's. There is **no** York equivalent of
  Toronto's *"can only be granted to persons in receipt of OW or ODSP"*. Two York gate sentences both admit
  non-recipients — the dental one and the Funerals Handbook (May 2025): *"…as well as for **deceased York Region
  residents who do not have enough money in their estate** to cover funeral expenses and are determined eligible."*
  **Do not generalise Toronto's closed door to other CMSMs.**
- **Mandatory vs discretionary in York**, established from York's own appeals page (*"You cannot appeal an
  eligibility decision for a benefit that is discretionary"*) plus OW Policy Directive 7.1 —
  **MANDATORY/SBT-appealable:** Guide Dog Benefit · medical transportation ≥$15/month · diabetic supplies ·
  surgical supplies and dressings · drug coverage · children's vision and routine eye exams · assistive-device
  contribution. **DISCRETIONARY/not appealable:** adult dental and dentures · adult vision · prosthetics/orthotics ·
  funerals · employment-related expenses · moving costs. **York publishes no local figures for any of the mandatory
  items.**
- **Funeral caps (York):** Basic **$1,770** / Traditional **$4,270** / Burial **$1,300** / Cremation **$620**,
  **$1.20/km over 40 km**, **$100** clergy, **$30** BAO fee. ⚠ **Trap: York pays nothing if a contract is signed
  before approval.**
- **Vision caps (York, MCSS 2014 rates, still the live document):** frame **$42.20**, case **$2.00**, SV CR39
  **$68.50** … PALs 1.67 **$461.00**; **new lenses and frames every 3 years**; children on any prescription change;
  adults need a defined *"significant change"*.
