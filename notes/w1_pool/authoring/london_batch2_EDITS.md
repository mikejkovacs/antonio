# London batch 2 — EDITs, held-back rows and flags for the merge

Authoring session, 2026-08-28. Input: `notes/w1_pool/authoring/london_batch2_INPUT.csv`, 83 verified
rows (75 SHIP-WITH-CORRECTION · 6 SHIP-THIN · 2 SHIP · **0 EDIT verdicts**).

Output: `london_batch2_programs.csv` (52 rows) and `london_batch2_local_resources.csv` (40 rows).

**No pool row carried an `EDIT` verdict**, so nothing here folds into a carried row as an edit to an
existing `data/` row. What follows is (a) rows deliberately NOT authored, with the facts preserved so
the decision is auditable, (b) classification flags the merge needs to act on, and (c) spine gaps.

---

## A. Rows deliberately NOT authored

### A1 · L115 — Homeownership Down Payment Assistance Program (City of London) — HELD BACK

**Why held back:** it fails the disability-relevance inclusion rule. The finder's own hook field
reads, verbatim, *"NONE. No disability or accessibility provision published. Include only as routing
knowledge, not as a disability row."* The verifier did not overturn that; it corrected the figures.
Income-based rows ship only with a disability hook, and there is none.

**The facts, preserved so the call can be reversed cheaply if the orchestrator disagrees:**

- ⚠ **THE POOL ROW'S INCOME LIMITS ARE BOTH WRONG.** Row: *"Maximum income limits are $95,000 for a
  single person and $115,000 for a family."* Live page: *"Maximum gross household income limit is
  **$113,700**. Total household income includes the gross income of all household members aged 18 and
  over."* One figure, not two, and neither of the row's numbers is it. (The $95,000 is the *Ontario
  Renovates* limit — the two programmes' figures were crossed.)
- Amount: *"an interest-free forgivable loan over 20 years, covering up to 5% of the home's purchase
  price, to a maximum of $25,000."*
- ⚠ **THE REPAYMENT TERMS TURN IT FROM A GRANT INTO A CONTINGENT DEBT, and this is where it touches
  our population:** *"If the applicant decides to sell the home or if in default, the principal and
  5% capital gains (if applicable) must be repaid"* · *"If a purchaser **ceases to occupy** a home as
  a sole and primary residence within 20 years of the date of purchase, it is **deemed a sale**"* ·
  *"Money put into renovations made to the property cannot be deducted from the capital gains"* · *"On
  the 20th anniversary, the loan is automatically forgiven if no event of default has taken place."*
  **A disabled owner who has to move into supportive housing or long-term care within 20 years
  triggers repayment.** That is an interaction, not an eligibility hook — which is why it does not on
  its own admit the row, but it is the reason to keep the facts here.
- Other gates: applicant must not own or part-own any residential property (including a cottage) **and
  may not be in a spousal relationship with someone who does**; must be a renter *"with a rental
  agreement for a self-contained unit with a property owner who is not a relative"*; must agree not to
  lease the home or any room in it and to occupy it for the loan term; mortgage insurance required;
  purchaser covers legal, closing, registration and inspection costs; the home *"must be modest in
  size, relative to community norms"*; a home inspection at the homeowner's expense for resale homes.
- Dated change already in force: *"NEW! Effective April 5, 2026 - Require 2025 Notice of Assessment
  (NOA) from the Canada Revenue Agency (CRA)."*
- *"Applications will be accepted on a continuous basis until our funding is depleted"*; *"Applicants
  who submit complete applications can expect to receive an eligibility decision within five business
  days."*
- ⚠ **A COUNTY-SPECIFIC FRICTION:** *"Choosing a lawyer outside of London may result in delays in
  processing your cheque. Clients who choose an out-of-town lawyer are also responsible for arranging
  the pickup and delivery of their cheque to their lawyer."* That falls on Middlesex families
  specifically — they are the ones likeliest to use a Strathroy or Parkhill lawyer.
- **Catchment:** City of London YES and all eight Middlesex municipalities YES, administered by the
  City for both, exactly like Ontario Renovates. Area-uniform.
- Source: `london.ca/…/housing-and-homelessness/home-ownership-assistance-program`, "Last modified
  July 22, 2026". Contact `housingprograms@london.ca`, 519-661-2489 x 7831; drop-off at City Hall,
  300 Dufferin Avenue, Path2Approval counter, 2nd floor, Mon–Fri 8:30–16:30 (*"Path2Approval counter
  staff at City Hall are only accepting completed application packages and are unable to assist with
  program inquiries"*); or post to City of London, PO Box 5035, London ON N6A 4L9.

### A2 · L124 — London CARES "House of Hope" — a CLOSURE, not a service row

**Why not authored:** the verifier's instruction is explicit — *"the row's value to Layer 1 is as a
closure/transition fact, not as a service a family can be referred into. Do not carry it as an
available supportive-housing option."* `local_resources` has no "closing" state and every row in it
reads as a referral option, so authoring it would invite exactly the referral the verifier forbids.

**⚠ AND THE ORIGINAL CLOSURE DATE IS SUPERSEDED — a row built from the May source would tell a family
in August that a still-open programme is shutting in November.** Both sides, first-party:

- London Cares, **2026-05-25**: *"Very sadly, House of Hope will close at the end of **November
  2026** following unsuccessful efforts to secure ongoing funding. This closure affects 45 residents
  and 24 staff."*
- London Cares, **2026-07-09** (superseding): *"We have an update to share about House of Hope and a
  funding extension that will keep it open during the winter months. Our much-valued service will
  continue our lease through the end of **March 2027**, with operations until **January**. The funding
  extension, made possible through commitments from the Health and Homelessness Fund for Change and
  the City of London, provides valuable time for London Cares and its partners to complete
  individualized transition planning for every resident."*

⚠ **BOTH PAGES ARE STILL LIVE ON LONDON CARES' OWN SITE** and the May page still says November. A
freshness pass that loaded only the May page would re-confirm a superseded fact — this is the
"a carried agency's own live page can itself be the stale source" warning, measured live.

**The phrasing that survives both windows, if it is ever wanted:** *"House of Hope, London Cares'
45-unit highly supportive housing programme at 362 Dundas St, is closing. Provincial funding was
declined in May 2026 and the original closing date was the end of November 2026. In July 2026 a
funding extension from the Health and Homelessness Fund for Change and the City of London extended
operations to January 2027, with the lease held to the end of March 2027, to allow individualised
transition planning for every resident. London Cares states that homes have not yet been identified
for all residents."* ⚠ Do **not** write "open through March 2027" — the lease runs to March, the
operations to January, and secondary coverage blurs the two.

Their own honest sentence: *"Every resident at House of Hope has unique health, mental health,
addiction and housing needs. **We do not yet have homes identified for all residents.** Moving people
successfully into permanent housing requires careful planning… There is no one-size-fits-all
solution."* Funding provenance, first-party: *"the Health and Homelessness Fund for Change, which is
held at London Community Foundation on behalf of the anonymous donor family"*, with original build
funding from London Health Sciences Centre, the City of London and resident contributions. City of
London only; not a Middlesex row.

### A3 · L143 (part) — Elgin-Oxford Legal Clinic (EOLC) — NOT authored for this area

The pool row merged EOLC's St. Thomas address and phone with NLSLM's, presenting them as one service
and putting **EOLC's number first**. ⚠ **EOLC SERVES ELGIN AND OXFORD. NLSLM SERVES LONDON AND
MIDDLESEX.** Shipping the merged row would make the first number a London caregiver dials a clinic
that will decline them on residence — the addendum's failure mode arriving from an unexpected
direction, not city-vs-county but a neighbouring service area smuggled in by an extraction defect.

The NLSLM half is authored in full as `loc_nlslm`. EOLC is dropped from this area's Layer 1. If a
future Elgin/Oxford wave wants it: 98 Centre Street, St. Thomas N5R 2Z7; 519-633-2638; toll-free
1-866-611-2311; fax 519-633-7624; `www.eolc.ca`; St. Thomas office Mon–Fri 8:30–16:30.

⚠ **AND TWO OF EOLC'S NAV ITEMS ARE DEAD PROGRAMMES THAT STILL LOOK LIVE** — recorded so a future
pass does not re-ingest them: the top-level **"YWF Project — Your Way Forward"** entry (its own body
text says *"This program is now done"*, the nav does not) and the **"SHIW Project"** (Sexual
Harassment in the Workplace). Do not carry either as available.

⚠ One EOLC-sourced structural observation IS carried onto `loc_nlslm` because it is almost certainly
mirrored: EOLC splits its own list into *"We can help you with"* (Affidavits, CPP, Employment,
Housing, Indigenous Justice Issues, ODSP, OW) and *"We can give you legal information on"* (Abuse and
Family Violence, Criminal, Debt, French Language Rights, **Health and Disability**, Human Rights,
Immigration, Victims of Crime, Refugee, Tribunals and Courts, **Wills and Powers of Attorney**).
**"Health and Disability" and "Wills and Powers of Attorney" are information-only** — a correction to
the natural reading of any legal-clinic row.

### A4 · Employment Solutions (London) — named, not authored

Named on the City of London's own LRES service-provider page as a disability-keyed employment
provider: *"The team at Employment Solutions help individuals with disabilities find work, and help
employers create opportunities. The team offers case management, job search programs, candidate
development and coaching, and market research analysis… to promote client independence and community
acceptance through proactive planning, job placement techniques, and education."*

**Not authored** because no verified standalone contact (phone/address/own URL) was captured for it in
this batch, and the six-test quality bar requires verifiable contact. It is named inside `loc_lres`'s
notes so the fact is not lost. **One page closes this** — a follow-up should pull Employment
Solutions' own site and author it alongside `loc_leads_employment_services`.

---

## B. Classification flags the merge must act on

### B1 · `prog_cfmws_child_youth_disability_reimbursement` LANDS IN THE SHARED CORE, not the London slice

Authored as `jurisdiction = federal` with an **empty `serves_municipalities`**, which is correct in
substance — the gate is CAF service, not geography, and it is uniformly true for a City of London
family and for a family in all eight Middlesex municipalities. But per `scripts/shard_classify.py`,
`federal` programs classify to **core**, so this row is read by every user in every area, not only by
London's slice.

It was found on a London-area pass. **The orchestrator should decide whether to accept it into core**
(it is a real, dollar-valued, deadline-bearing national programme with a school-aged-disabled-child
gate, and it is the kind of row a family would never find) **or hold it for a federal-tier pass.** It
is the only row in this batch with that property.

### B2 · Two provincial schools authored as `local_on`, deliberately

`loc_robarts_school_deaf` and `loc_amethyst_demonstration_school` are Ministry of Education
Provincial/Demonstration Schools. They are authored as `jurisdiction = local_on` with
`serves_municipalities` = the nine, **not** `provincial_on`, for two reasons: their published
catchment is regional, not provincial (*"All boards in the western Ontario Region…"*), and
`provincial_on` local resources classify to core, which would put two London-sited schools into every
user's prefix. Filing them in the London slice is both more accurate and cheaper. **When a
neighbouring western-Ontario area is onboarded, extend their `serves_municipalities` rather than
authoring duplicates.**

### B3 · `loc_middlesex_human_services` deliberately carries an EMPTY `service_system_role`

The County of Middlesex is **not** the CMSM — `data/geography_crosswalk.csv` names the City of London
as CMSM for all nine municipalities. Tagging the County row `service_system_role = cmsm` would fire
the validator's cross-surface X2 check (London would resolve to a different cmsm-tagged body than the
eight), and it would assert something false. The County **delivers** Ontario Works, child-care fee
subsidy and discretionary benefits for the eight; London **holds the designation**. Those are
different facts and the row says so in prose instead.

`loc_tvcc` IS tagged (`service_system_role = ctc_name`, all nine), which matches the crosswalk's
`ctc_name` column for every one of the nine and closes an X3 asymmetry.

### B4 · No `dso_region`- or `oh_athome_region`-tagged body is authored in this batch

The crosswalk names **DSO South West Region (operated by CSCN)** for all nine and **Ontario Health
atHome South West** for eight of nine (**Newbury is Erie St. Clair**). Neither body is in this batch —
CSCN was a different pool row. Expect the validator's **X3 work-queue / asymmetry warning** to name
the nine London-area municipalities for `dso_region` and `oh_athome_region` after this merge. That is
a work-queue item, not a defect in these rows.

⚠ **Every row that touches home care in this batch is written to route Newbury to the province's
postal-code lookup rather than asserting a home-care region.** Do not "fix" that by asserting South
West for Newbury.

---

## C. Spine gaps — `data/geography_crosswalk.csv` needs rows the wave cannot author here

### C1 · Three First Nations have no crosswalk row and this batch had to work around it

Verified: the crosswalk carries **no row for Chippewas of the Thames First Nation, Oneida Nation of
the Thames, or Munsee-Delaware Nation**. The only First-Nation-shaped name among its 414 rows is
"Thames Centre", which is a township. **Chippewas of the Thames and Oneida both run their own Ontario
Works offices**, and Oneida runs a **parallel home-care system** that the crosswalk's
`oh_athome_region` column does not describe.

Three rows in this batch — `loc_cottfn_ontario_works`, `loc_oneida_social_services`,
`loc_oneida_home_community_care` — therefore carry **`serves_municipalities = "Strathroy-Caradoc"` as
a RETRIEVAL KEY ONLY**, because `scripts/shard_classify.py` rejects a `local_on` row whose catchment
reaches no covered service area. Each row states, prominently, that this is **not** a claim that the
community is part of Strathroy-Caradoc or of Middlesex, and that services flow **by membership, not
by municipality**. (Oneida's own offices are physically in **Southwold, Elgin County**, outside this
area's nine entirely.)

**This is a spine request, not a data defect in these rows.** Until the crosswalk carries the three
Nations, London cannot ship an honest Ontario Works answer for their residents, and the axis
checklist's own named trap stands: *a First Nation may administer its own social assistance, so
"social assistance here is delivered by the region" is simply wrong for its residents.*

### C2 · "Muncey" is absent from `Strathroy-Caradoc`'s `everyday_names`

The Chippewas of the Thames reserve is at **Muncey**. The London structural addendum states that
Phase A flagged Muncey inside Strathroy-Caradoc's `everyday_names`; **it is not there now** — the row
carries `Strathroy|Mount Brydges|Melbourne|Campbellvale|Delaware West|Cairngorm`. So a Muncey address
currently resolves to nothing. ⚠ **Adding it would make the mis-routing WORSE, not better, unless the
First Nation rows land first** — the addendum's own warning is *"Do not resolve a Chippewas of the
Thames address to Strathroy-Caradoc for social-assistance routing."* Flagged for the spine owner to
sequence, not fixed here.

---

## D. Authorable, verified, and NOT in this batch — for the orchestrator's queue

### D1 · ⭐ The County of Middlesex child-care fee subsidy — the missing half of a two-body answer

The London addendum's 2026-08-22 update says the County subsidy **has been found** with verbatim
eligibility, a live application form and a working calculator, and that it differs from London's in a
way that matters: **the County does not name OW or ODSP as a qualifying category, where London does.**
It is not in this batch, and neither is London's.

Independent confirmation from this batch, from the County's own live navigation (recorded on
`loc_mcsn`): Human Services → Children's Services lists *"Child Care Service Plan · Middlesex and
London Child Care Waitlist (OneHSN) · Child Care Centres · **Childcare Fee Subsidy Program** ·
Canada-Wide Early Years and Child Care Program · Fanshawe College Bursary – Early Childhood Education
Program."* Authorable from
`middlesex.ca/departments/human-services/children-s-services`. A Middlesex family's subsidy contact
is **519-434-7321 ext. 2289** (carried on `loc_la_ribambelle`).

`loc_london_middlesex_childcare_waitlist` ships the **shared list** and states the **two doors**
explicitly, so the row is not wrong without them — but the pair of subsidy rows is the completion.

### D2 · The City of London's discretionary benefits desk and its HPP allocation

`prog_middlesex_discretionary_benefits` and `prog_middlesex_hpp` are **County-only** and the County
excludes City residents in its own words. The City's counterparts are named in those rows
(**519-661-5910** for the City's discretionary benefits desk) but are not authored. Until they are, a
London family reading the County row is correctly told "not you, and here is your number" — but there
is no City row to land on. **This is the highest-value remaining pair on the social-assistance axis.**

### D3 · Not authored, named on carried rows, worth a later pass

- **CSCN** — DSO South West Region and the Passport agency for this region; named on
  `prog_von_me_passport_fund_mgmt`, `loc_deafblind_ontario_london` and `loc_vanier_childrens_mental_wellness`.
- **Salvation Army London Village** — a third Passport fund-manager, with an **unpublished** fee,
  against Alice Saddy's 10% and VON's 8%.
- **Middlesex Community Navigator** (34B Frank St, Strathroy, 519-930-1012) — in practice the front
  door to `prog_middlesex_hpp`.
- **Middlesex Supports Program** — County-funded, delivered by lower-tier municipalities; the
  mechanism behind `prog_strathroy_caradoc_can_i_play_too`, and Lucan Biddulph is **not** a listed
  provider (a per-municipality inequality named on `prog_lucan_biddulph_summer_camp`).
- **Merrymount** (All Kids Belong resource consultants — the only lead on who does developmental
  screening for `prog_london_family_centres`), **Humana Community Services**, **St. Leonard's
  Community Services**, **Boys and Girls Club of London**, **LHSC Child and Adolescent Mental Health**
  — the other six CYMH agencies on Vanier's own lead-agency register.
- **One Stop Talk** (free virtual counselling, ages 0–17, Mon–Fri 12:00–20:00 and Sat 12:00–16:00,
  Francophone therapists and 200+ languages including ASL) and **PAIR** (parent-infant, under 3) —
  both named inside `prog_vanier_talk_in`; OST is province-wide and would be a core row.
- **MPAC's "Exemption for Seniors and Persons with a Disability"** (an *Assessment Act* exemption for
  the value of accessibility improvements, 1-866-296-6722) — a **different legal instrument** from
  s.319 relief, named on `prog_middlesex_property_tax_assistance`. Genuinely disability-keyed and
  worth its own row.

---

## E. Checked-and-no-edit-needed

- **Autism Ontario's stale London address.** TVDSB's 2021 handbook carries *"Autism Ontario, 1340
  Dundas Street East, London N5W 3B6, (519) 433-3390"*; LDCSB's current page carries *"Autism Ontario
  - Western Region"* with no address. The London chapter no longer exists as a chapter and the Dundas
  Street address must not be published. **`grep -c "1340 Dundas"` over `data/programs.csv` and
  `data/local_resources.csv` returns 0 : 0** — no carried row needs editing. Recorded on
  `loc_amethyst_demonstration_school` so a future pass does not re-introduce it.
- **`prog_von_hamilton_overnight_respite`** sits on the *same national `overview_url`* as the new
  `prog_von_me_overnight_respite`. No edit is needed to the Hamilton row — but its Red-Book-sourced
  detail (*"Overnight stay is available for 24 hours starting at 4pm, seven days per week"*) is
  **Hamilton's** and must never be copied onto the Middlesex-Elgin sibling. Both rows say so.
- **`loc_neighbourhood_legal_toronto`** — near-identical name, different corporation, different city.
  LAO's register lists both separately. No edit; `loc_nlslm` carries the do-not-merge warning.
- **`loc_epilepsy_sco`** (Epilepsy South Central Ontario) — a *different* regional epilepsy agency
  from the new `loc_epilepsy_swo` (Epilepsy Southwestern Ontario). Do not merge and do not extend
  either catchment to cover the other's. No edit.
- **`prog_ssah`** — the new `prog_von_me_ssah_coordination` points at the provincial programme rather
  than restating it, following the carried `prog_erinoak_ssah_fund_management` /
  `prog_clh_passport_ssah_fund_mgmt` pattern. `prog_ssah` itself needs no change.
- **`prog_apsw`** — the local delivery fact attaches through
  `loc_family_service_thames_valley.administers_programs`, which is the Kind-2 pattern. No edit to
  `prog_apsw`.

---

## F. Phone-ledger items generated by this batch

Each is a question a single call closes, and each is named on its row.

| Call | Question |
|---|---|
| 519-661-2489 x 7831 (City Housing) | *(if A1 is reversed)* nothing — Ontario Renovates is settled |
| Dearness / Ontario Health atHome 519-473-2222 | Dearness Adult Day: what is the **lower age bound**? No age is published anywhere. And can a Middlesex resident be referred? |
| VON 519-245-3170 | Confirm the **$6.30 / $0.60 per km / $15.00 per hour** fee schedule — the only source is a County-hosted letter filed under `/2024-05/`. Which communities have the **wheelchair-accessible van**? |
| VON Family Supports 519-657-4570 ext. 22336 / 22353 | Confirm the **8%** Passport administrative fee (as published Oct 2025). |
| Four Counties dispatch 519-358-8129 **and** West Elgin 519-693-8604 | Is the fare **$7 one way** or **$8/$16**? Two sources disagree. |
| Strathroy-Caradoc 519-245-1105 | Does the **"cannot provide one-to-one care"** prerequisite govern the **summer** camps, or only PA-day/March-break? And what is the operative **Can I Play, Too?** rate — 50% (page) or 75% with $500/$1,000 caps (2020 form)? |
| Lucan Biddulph 519-227-4491 | Is any **accommodation or one-to-one support** available at the summer camp? Nothing is published either way. |
| County Clerk / Legislative Services 519-434-7321 | Obtain **By-law 5576**. It settles the $150,000 threshold, whether the terms bind all eight, and **whether s.319 relief here is a deferral (a debt) or a grant.** ⚠ The single most consequential open question in this batch. |
| Middlesex Benefits Team 519-434-7321 ext. 2 → ext. 4 | What does Discretionary Benefits actually **cover**? The item list is genuinely unpublished. And what is the **prescribed maximum** for burial assistance? |
| St. Joseph's Hospice 519-931-3474 | May a **Middlesex resident** enrol in Community & Supportive Care? The residence takes Middlesex; the community programmes publish a London-residency line. |
| LDSA info@ldsa.ca / 1-888-376-7008 | Is a **City of London** family eligible for the therapy bursary? The eligibility clause lists five *counties*; the mission names London. |
| Diversified Dynamic Care (519) 643-0001 | Does the Adult Day Program accept adults **under 65** with a developmental disability, and can **Passport funding** be used? |
| N'Amerind 519-672-0131 ext. 139 | Does Life Long Care serve a **non-senior** Indigenous adult with a disability — the programme description and the service-user description disagree. Is the catchment **London only**? |
| Dale Brain Injury 519-668-0023 ext. 1126 | Is **self-referral** accepted? The record says Ontario Health atHome and hospitals only. And does the service reach **Middlesex**? |
| La ribambelle 1-519-472-2334 | The **nine centre addresses** — they are JS-rendered and not in the static HTML. |
| Special Olympics London 519-455-3323 | **Fees and age ranges** for the London club, and which Community serves a Middlesex municipality. |
| London Track 3 226-289-2943 | Confirm the **registration date and fee** for the coming season — the site's two pages disagree in tense. |
| Quad County 519-693-4812 | Is **Newbury** served? The record names Southwest Middlesex; Newbury is a separate village municipality. |

---

## G. Sources this batch will not quote verbatim

- **`nlslm.com/odsp/`** — carries injected SEO spam (replica-goods / vape / jersey link spam) *inside*
  the legal content, between the "Increase in asset limits" and "Increased limit on gifts" sections.
  The WordPress install has been compromised. Same failure class as `hivaidsconnection.ca` in this
  area. Strip before any extraction; prefer LAO's record for facts about the clinic.
- **The County's Community Supports directory** — valuable for its per-entry catchment field, and
  measurably stale on dated facts (it declares a live Ontario Renovates intake closed, and lists
  2022/2023 tax-year documents in August 2026). Never quote a dated fact from it without checking the
  dedicated page behind it.
- **`sjhospicelondon.com/hospice-programs`** — renders a live-looking events list under a "September
  Calendar" heading whose entries are all from **2022**, complete with working "add to calendar"
  buttons. Ship the programme names and the phone line, never the dates.
- **Copyright-year footers on `epilepsyswo.ca` (© 2024), `allandevery.ca` (© 2023),
  `ddchealthservices.com` (© 2023) and `tvcc.on.ca` (no year at all — script-injected)** — a
  copyright footer is not a currency signal in either direction.

---

## H. ⚠ CROSS-BATCH COLLISIONS WITH `london_batch1_*` — THE MERGE MUST RECONCILE THESE

A sibling agent authored `london_batch1_programs.csv` (38 rows) and
`london_batch1_local_resources.csv` (48 rows) from the same area pool. **Snapshot taken 2026-08-28;
that agent may still be writing, so re-run the comparison before merging.** Both batches found many
of the same bodies, and in most cases both independently chose the same id — which is convergence,
not corruption, but it means **the merge cannot simply concatenate the two files.**

Reconcile as ONE row per body: union `serves_municipalities`, union `administers_programs`, and keep
BOTH sides' notes (they carry different, non-overlapping operational facts).

### H1 · Identical ids in both batches — 8 resources and 1 program

| id | batch 1 carries | batch 2 (this file) carries |
|---|---|---|
| `loc_tvcc` | ATS, Blind-Low Vision, tykeTALK, School Therapy, Entry to School, Dental Funding, `prog_infant_hearing`, Preschool Speech and Language | SmartStart Hub, `prog_southwest_infant_hearing`, C-MEY, Talk With Me; `service_system_role = ctc_name`; the three measured tvcc.on.ca traps |
| `loc_cpri` | body row, no `administers_programs` | body row + `prog_cpri_ddbac` and `prog_cpri_ias`; the two-front-doors finding (outpatient → `cpri.intake@ontario.ca`; **live-in → Tandem 519-433-0334**) |
| `loc_epilepsy_swo` | "Epilepsy Southwestern Ontario (ESWO)" | "…(formerly Epilepsy Support Centre)"; the full programme set; ⚠ the deliberate omission of the stale 690 Hale Street address and of the board-sourced ED name |
| `loc_hutton_house` | → `prog_london_daybreak_hutton_house` | → `prog_hutton_house_day_break` — **see H2, these are the same programme under two ids** |
| `loc_regional_support_associates` | → `prog_rsa_enhanced_specialized_services` | → `prog_rsa_ddjcm` and `prog_rsa_ecr`; the DDJCM direct-referral exception; the two "RSA cannot…" exclusions |
| `loc_middlesex_human_services` | → `prog_ow`, `prog_middlesex_child_care_fee_subsidy`, `prog_middlesex_burial_assistance` | → `prog_middlesex_discretionary_benefits`, `prog_middlesex_burial_assistance`, `prog_middlesex_reusable_hygiene`, `prog_middlesex_hpp`; the five-way verified absence of a County adult day programme; the Community Supports directory's measured staleness; ⚠ the reasoning for the EMPTY `service_system_role` (§B3) |
| `loc_family_service_thames_valley` | serves **London only**; framed as the Passport arm | serves **all nine**; framed as the APSW arm, `administers_programs = prog_apsw` |
| `loc_lifespin` | `community_hub`, serves **all nine** | `advocacy_legal`, serves **London only**, → the Community Advocate and Food Box programmes |
| `prog_middlesex_burial_assistance` | "Burial Assistance (Discretionary Benefits) — County of Middlesex" | ⚠ **carries the timing rule that decides the benefit: burial assistance cannot be reimbursed once a funeral contract is signed.** Whichever row survives, that sentence must survive with it. |

**Two of these are genuine disagreements, not just different emphasis, and need a decision rather
than a union:**

- **`loc_family_service_thames_valley` catchment.** Batch 1 says London; batch 2 says all nine. Both
  are right about different ARMS — the APSW programme's own index record and the agency's page say
  "Elgin and Middlesex" / London, while the Passport arm is described more narrowly. **Resolve as the
  union at body level with the per-arm split stated in prose**, which is the rule this area's
  addendum sets.
- **`loc_lifespin` catchment.** Batch 1 says all nine; batch 2 says London only. Batch 2's position is
  that the source says London three times ("led programming in London for over 25 years", "the
  low-income community of London") and publishes **no exclusion clause** — so the row reads "London is
  what the source claims", never "a Strathroy family is refused". ⚠ And one arm is structurally
  city-only regardless: help applying for **City** discretionary benefits cannot help a Middlesex
  resident, because the County's own page excludes City residents and vice versa. The Community Food
  Box is city-only in a harder sense (eligibility says "Londoners"; delivery runs on postal-code
  routes). **Recommend batch 2's narrower catchment with the no-exclusion caveat**, but this is a
  judgement call for the merge.

### H2 · Same thing, DIFFERENT ids — the id check will NOT catch these

| batch 1 id | batch 2 id | disposition |
|---|---|---|
| `prog_london_daybreak_hutton_house` | `prog_hutton_house_day_break` | **Same programme. Keep ONE.** Batch 2's row carries the corrections that make it usable: it is FUNDED not free (up to 20 hours a week through Ontario Health atHome after an assessment, 519-473-2222), there is a **wait list**, the family covers lunch and transport, the first-party eligibility requires a **physical** component and "are not attending high school", and the programme runs at **140 Ann Street** while the organisation is at 654 Wonderland Road North. |
| `prog_von_middlesex_elgin_transportation` | `prog_von_me_transportation` | **Same programme. Keep ONE.** Batch 2's row carries the anaesthetic rule, the five-hour four-way-billing rule, the 48-hour booking and 24-hour cancellation rules, the "staff are instructed never to lift or move a client" limit, monthly invoicing, and ⚠ **"Most vehicles non-accessible *** wheelchair acessible van available in some communities"** — the fact that stops a power-chair user being sent to a service that cannot take them. |
| `prog_von_passport_supports` | `prog_von_me_passport_fund_mgmt` | **Same service. Keep ONE.** Batch 2's row carries the **8% administrative fee** (published in the service record, nowhere on the Passport agency's pages) and the live-as-of-Oct-2025 intake line 519-657-4570 ext. 22336 / 22353. |
| `prog_von_host_family_respite` | `prog_von_me_familyhome` | ⚠ **PROBABLY NOT the same and easily collapsed by mistake.** Familyhome is a **permanent** shared-living placement with a gradual transition; a host-family *respite* programme is short-stay. Check both sources before merging — and if they are one service, keep the note that the criminal record check and interview are the **HOST family's**, not the client's. |
| `prog_rsa_enhanced_specialized_services` | `prog_rsa_ecr` | ⚠ **Check whether ESS and ECR are the same service under two names.** If they are distinct, keep both; RSA's own page names ECR, Complex Support Coordination, Health Care Facilitation and DDJCM as separate case-management services. |
| `prog_london_ltc_fares_concessions` | `prog_london_income_transit_pass` | Batch 1's row covers LTC fares and concessions **including** the Income-Related Transit Pass; batch 2's is a dedicated row for the pass with the LICO test, the three document classes (⚠ **photo ID for EVERY household member**), and the purchase-locations list, which is a **different list from the drop-box list**. Keep the dedicated row; de-duplicate the overlap out of the fares row. |
| `prog_middlesex_library_bus_pass` | *(folded into `prog_middlesex_county_connect` notes)* | Batch 1 gives the library bus-pass loan its own row. Fine — keep it, and drop the duplicate paragraph from `prog_middlesex_county_connect`'s notes at merge time, or leave it as cross-reference. |
| `prog_infant_hearing` *(carried, provincial)* | `prog_southwest_infant_hearing` *(new, local lead-agency instance)* | ⚠ Batch 1 points `loc_tvcc` at the **carried provincial** row; batch 2 authored a **local delivery instance**, following the carried `prog_central_south_infant_hearing` (ASCY/Hamilton) precedent. **Both patterns exist in `data/` today.** Decide one and apply it to both batches. |

### H3 · Same programme NAME, different municipalities — do NOT collapse these

`prog_southwest_middlesex_can_i_play_too` (batch 1) and `prog_strathroy_caradoc_can_i_play_too`
(batch 2) are **two different municipal programmes with the same name** — different money, different
form, different office, different residency test. The verifier called this out explicitly. ⚠ **THE
STRUCTURAL PATTERN IS THE FINDING: each Middlesex lower tier runs its own County-assisted recreation
subsidy and they are NOT interchangeable** — and Lucan Biddulph publishes none at all. Keep both rows
and keep the contrast.

The same caution applies to the support-person fee waivers: batch 1 has
`prog_lucan_biddulph_support_person_waiver`, batch 2 has
`prog_middlesex_centre_support_person_waiver` and `prog_north_middlesex_support_person_waiver`.
**Three municipalities, three separate council-approved policies.** A waiver at Parkhill arena says
nothing about Strathroy arena. Do not generalise any of them to "Middlesex" — the only County-wide
concession safe to state everywhere is Middlesex County Connect's free support-person fare.

### H4 · Queue items in §D that batch 1 has already closed

Batch 1 carries `prog_london_child_care_fee_subsidy` **and** `prog_middlesex_child_care_fee_subsidy`
(closing §D1, the two-body child-care answer), `prog_middlesex_supports_program`,
`prog_mpac_disability_property_tax_exemption`, `prog_london_salvation_army_village_respite` (the
third Passport fund-manager), and `prog_london_all_kids_belong` (Merrymount — the lead on who
actually does developmental screening for `prog_london_family_centres`). **Strike those from §D
before queuing them.** §D2 — the City of London's own discretionary benefits desk and its HPP
allocation — appears to remain open in both batches and is the highest-value pair still missing.
