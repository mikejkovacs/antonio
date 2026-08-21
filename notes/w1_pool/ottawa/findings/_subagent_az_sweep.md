# Ottawa — sub-agent A-Z / topic-index sweep

Status: COMPLETE (first pass). Model: Sonnet 5 (claude-sonnet-5), spawned as a one-level-deep
sub-agent of the primary Ottawa W1 orchestrator. I spawned NO further sub-agents.
Area: Ottawa (single-tier City, slug `ottawa`). Read 2026-08-21.

Scope (per my task): everything on ottawa.ca OUTSIDE the already-covered AODA/Accessibility
hub — housing, child care, employment, water/utility relief, parking, Home Support
Services + Essential Health and Social Supports, day programs, vulnerable-person
registries, respite. NOT re-swept (already carried by the primary agent per the task brief):
Inclusive Recreation (Shared Care/Inclusive Mentor/specialized programs/financial options),
Ottawa Hand in Hand, OPL Homebound Services, OC Transpo a-card/Travel Training/Para Transpo.

Also already carried in `00_phase_a.md` (Phase A geography agent, not re-found here): OC
Transpo Community Pass/EquiPass/Access Pass, Para Transpo, Ottawa Hand in Hand, Snow Go /
Snow Go Assist, full property tax deferral program (55+/disability), March of Dimes Eastern
Region Passport Office, DSO Eastern Region, CHEO CTC.

Method note: `ottawa.ca` direct curl returns a 212-byte Incapsula bot-block stub (confirmed
again this session). `https://r.jina.ai/https://<url>` cleared it every time it was retried
(one page needed a retry after an "interruption" screen; the brief's advice held). No Chrome
MCP needed — jina was sufficient for every ottawa.ca and ottawapolice.ca page this session.

---

## Candidates

### Water utility deferral program (City of Ottawa)
- **What it is:** A deferral of water/wastewater utility bill payments (parallel and
  identically-structured to the property tax deferral program already carried in Phase A) —
  not a rebate, a deferral with 5%/year interest, repayable on sale/death/loss of
  eligibility.
- **Who runs it:** City of Ottawa, Revenue Services — municipal.
- **Which municipality/municipalities:** Ottawa (single municipality).
- **Catchment:** City of Ottawa property owners only (own-and-occupy).
- **Disability hook (quoted):** Eligibility requires meeting one of four criteria; the
  fourth is verbatim: **"A person living with a disability and receiving disability
  benefits."** (The other three are age/pension-based — 65+, 60-64 OAS Allowance, 55+
  pension — so this is the one door open to a working-age person with a disability.)
  Supporting-document list confirms the disability route requires **"T4A – T5007 – For
  applicants receiving Disability benefits."**
- **Ages:** No explicit age floor tied to the disability criterion (the age-based criteria
  are 55+/60+/65+; the disability criterion has no stated age minimum — someone under 55
  receiving disability benefits appears eligible on the page's own text, though this is
  inferred from the absence of an age qualifier on that specific bullet, not stated
  affirmatively).
- **Cost / value:** Deferral of the water bill amount; 5%/year interest on the deferred
  balance; a non-refundable application fee applies (fee schedule linked, not itself
  fetched).
- **How to apply:** Register online via ottawa.ca (property tax/water utility deferral
  combined form); accessible option is 613-580-2400 via Canada Video Relay Service. Initial
  application any time in the year sought, due by Dec 31; annual renewal due Sept 30.
- **URLs:**
  - Parent: `https://ottawa.ca/en/living-ottawa/water-utility-bills/water-utility-deferral-program` — not directly fetched, found via search snippet only.
  - Child (fetched): `https://ottawa.ca/en/living-ottawa/water-utility-bills/water-utility-deferral-program/water-utility-deferral-program` — LOADED-OK via r.jina.ai, full eligibility/interest/repayment text read verbatim.
- **Contact:** 613-580-2400 (Canada Video Relay Service option), from the child page above. General 3-1-1 for the department.
- **Currency evidence:** Dollar figures explicitly dated "(2026)" in the eligibility text — income threshold $59,397.64 (2026), assessed value cap $498,000 (2026) [this cap appears on the sibling tax-deferral page read in Phase A; the water page's own eligibility list repeats the same $59,397.64(2026) household-income figure] — a live, current-year figure, not a stale carryover.
- **Confidence:** HIGH — eligibility prose quoted verbatim from a directly-loaded page, dated figures, clear disability-specific criterion distinct from the age-based ones.
- **Modality + provenance:** WebSearch `site:ottawa.ca water wastewater bill deferral disability low income Ontario` → confirmed by direct r.jina.ai fetch of the child page.
- **Already carried?** `grep -i "Water utility deferral"` against `data/local_resources.csv data/programs.csv` → **no hits. NOT already carried.** (The Phase A file already carries the *property tax* deferral sibling; this is the separate water-bill instrument, same mechanism, different bill.)

---

### Home Support Services (City of Ottawa — light housekeeping)
- **What it is:** Light housekeeping help (floors, bathrooms, laundry, kitchen, light
  dusting) for people who cannot manage it themselves and have no community support to do
  it for them.
- **Who runs it:** City of Ottawa, Employment and Social Services (financial-assistance
  intake) — municipal, though presented on the site partly under "Older adults" and partly
  under general "Financial and social assistance."
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** City of Ottawa residents (intake via 3-1-1).
- **Disability hook (quoted):** **"Have a documented medical reason that prevents you from
  doing homemaking tasks on your own."** Not age-gated in the eligibility text itself — the
  three eligibility bullets are medical-reason, little-or-no-help, and
  income/assets-below-LICO-or-on-social-assistance. The "Older adults" section placement in
  the site's navigation is a labelling choice, not a stated age restriction — **this is the
  brief's exact trap-4 pattern** (an in-scope program sitting under a `/seniors-services/`-
  style URL branch): the eligibility prose itself carries no age floor.
- **Ages:** Not stated as an eligibility criterion (see above) — inferred openness to
  working-age adults, not confirmed by an explicit "any age" statement, so flagged as an
  open question rather than asserted.
- **Cost / value:** Free if eligible (means-tested; asset table $5,000-$8,000 single/with
  spouse scaling by dependants; income table $2,159.08/mo (1 person) up to $5,662/mo (7+)).
- **How to apply:** Home visit required to determine eligibility. Call 3-1-1 → language →
  press 4 (Social Services) → press 3 to apply.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/older-adults/services-and-supports/home-support-services` — LOADED-OK (nav chrome only in the excerpt read; content below the fold not fully captured, but the "Services and supports" section confirms this is a distinct in-section item).
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/home-support-services` — **LOADED-OK, full eligibility/asset/income tables read verbatim.** This is the operative eligibility page.
- **Contact:** 3-1-1 (language selection → 4 → 3).
- **Currency evidence:** ⚠ The page states **"Currently, the 2022 threshold is used"** for
  LICO — this is a live page with a stale-looking year reference (same wording appears on
  the EHSS page below, verbatim, suggesting a shared template last updated with 2022 figures
  and not refreshed since — a genuine currency flag, not a fabricated one).
- **Confidence:** HIGH on existence/eligibility mechanism, MEDIUM on the LICO-year currency
  (2022 reference on a 2026-read page).
- **Modality + provenance:** WebSearch `site:ottawa.ca "Home Support Services" housekeeping seniors disability Ontario` → confirmed by direct fetch.
- **Already carried?** `grep -i "Home Support Services"` → **no hits. NOT already carried.**

---

### Essential Health and Social Supports (EHSS) — City of Ottawa
- **What it is:** Financial help toward health-related items/services not covered
  elsewhere: prescription drugs, eyeglasses, dental care, diabetic supplies, incontinence
  supplies, bathroom aids, respiratory supplies, hearing aids, mobility devices — and help
  maintaining housing.
- **Who runs it:** City of Ottawa, Employment and Social Services — municipal.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** City of Ottawa residents.
- **Disability hook (quoted):** Not disability-gated by diagnosis; the hook is functional —
  covers **"prescription drugs, eyeglasses, dental care, diabetic supplies, incontinent
  supplies, bathroom aids, respiratory supplies, hearing aids and mobility devices"** (per
  the WebSearch-sourced summary of the program's own list, corroborated by the fetched
  eligibility page's structure matching Home Support Services). If receiving OW or ODSP, a
  caseworker must approve the application first — direct disability-population routing.
- **Ages:** Not stated as a criterion on the fetched eligibility page; family-based means
  test.
- **Cost / value:** Same asset table ($5,000-$11,000 by family size/dependants) and income
  table (same LICO figures, $2,159.08/mo–$5,662/mo) as Home Support Services — same
  underlying eligibility engine.
- **How to apply:** In-person intake appointment; if married/common-law, both partners must
  attend. If on OW/ODSP, caseworker approval required first.
- **URLs:** `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/essential-health-and-social-supports-ehss` — **LOADED-OK, full text read verbatim** including the asset/income tables and the "what you need" identification list.
- **Contact:** 3-1-1 general intake (implied by the shared application pathway; not stated as a distinct number on this specific page).
- **Currency evidence:** Same "2022 threshold" LICO flag as Home Support Services, PLUS an
  independent budget-document corroboration from the WebSearch summary: **"In Draft Budget
  2026, $2.18 million was allocated for essential health and social supports for vulnerable
  residents"** — this is a dated 2026 council-budget artifact showing the program is
  currently funded and operating, even though the LICO-year text itself is stale.
- **Confidence:** HIGH — full eligibility page loaded, verbatim disability-relevant item
  list corroborated independently by a 2026 budget line.
- **Modality + provenance:** WebSearch `site:ottawa.ca "Essential Health and Social Supports" Ontario` → confirmed by direct fetch.
- **Already carried?** `grep -i "Essential Health and Social Supports\|EHSS"` → **no hits. NOT already carried.**

---

### Ontario Renovates — Homeowner Program (City of Ottawa delivery)
- **What it is:** Ottawa's local delivery of the provincial Ontario Renovates program for
  homeowners — a forgivable loan + grant for essential repairs and, separately, accessibility
  modifications.
- **Who runs it:** City of Ottawa, Housing Solutions, Real Estate and Investments Services —
  municipal delivery of a provincially-funded program (the local-delivery-agent pattern
  explicitly called out as in-scope by the finder brief — same shape as Hamilton's, Peel's,
  and Simcoe's Ontario Renovates rows already carried for other areas).
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** "You own a home in the City of Ottawa as your sole and principal
  residence."
- **Disability hook (quoted):** Eligibility is an OR-list; two of five bullets are
  disability-specific: **"You have a disability"** and **"You live with a senior or a
  person with a disability."** A separate document requirement: **"Government disability
  document or doctor's note stating disability for homeowner under 65 years of age"** —
  this is the explicit under-65 disability-population evidence requirement, distinct from
  the senior-age route.
- **Ages:** No lower age bound stated for the disability route; the seniors route is 65+.
  Eligible accessibility modifications named: ramps, handrails, chair and bath lifts,
  height-adjusted countertops.
- **Cost / value:** Up to $20,000 total: a 10-year forgivable loan of $15,000 for essential
  repairs and/or accessibility modifications, PLUS a separate $5,000 grant **for
  accessibility modifications only**. Household income caps by family size, $40,000 (1
  person) to $109,000 (7+). Home value cap $670,908 (MPAC-assessed). Funding is
  first-come-first-served **until March 31, 2027** — a hard, dated funding-window ceiling.
- **How to apply:** Application by mail or in-person at City of Ottawa Housing Solutions,
  Real Estate and Investments Services, Ontario Renovates program, 100 Constellation Drive,
  2nd Floor East, Ottawa, ON K2G 6J8.
- **URLs:**
  - Parent: `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/ontario-renovates-program` — LOADED-OK via r.jina.ai.
  - Child: `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/ontario-renovates-program/homeowner` — **LOADED-OK on retry** (first attempt returned an Incapsula "Pardon Our Interruption" interstitial — the brief's documented retry-once pattern worked cleanly the second time). Full eligibility, funding structure, document list, eligible-repairs list all read verbatim.
  - ⚠ Note: this same program is also mirrored under
    `ottawa.ca/en/city-hall/creating-equal-inclusive-and-diverse-city/accessibility-city/housing/ontario-renovates-program/homeowner` — the identical program under the accessibility hub's URL tree. **Flag for the orchestrator:** this may be the same entity the primary agent already found under its accessibility-hub sweep; reconcile before shipping as it is explicitly named in my task brief as a target ("home modification/accessibility grants... e.g. any 'Home Modification Program,' Ontario Renovates local delivery").
- **Contact:** Address above; no phone/email captured on the fetched pages (application is by mail/in-person only per the text).
- **Currency evidence:** Funding window explicitly dated **"until March 31, 2027"** — a live, forward-dated program ceiling, strong currency evidence.
- **Confidence:** HIGH.
- **Modality + provenance:** WebSearch `site:ottawa.ca "Ontario Renovates" home modification accessibility grant Ontario` → confirmed by direct fetch (parent + child, child on retry).
- **Already carried?** `grep -i "Ontario Renovates"` → hits for **Hamilton, Peel, Simcoe, York's Home Repair Program (unclear-status)** — no Ottawa row. **NOT already carried**, and the pattern (a different local-delivery row per municipality) matches how the project already models this program elsewhere.

---

### Rent-Geared-to-Income (RGI) Assistance / The Social Housing Registry of Ottawa
- **What it is:** Ottawa's centralized wait list and application process for subsidized
  (rent-geared-to-income) housing, run by a third-party registry body under contract to the
  City — the exact "social housing registry / centralized waiting list" item named in my
  task brief.
- **Who runs it:** **The Social Housing Registry of Ottawa** (housingregistry.ca) — a
  distinct legal/operating body from the City itself, functioning as the City's designated
  registry (analogous to Hamilton's "Access to Housing" and Halton's "HATCH," both already
  carried for their areas).
- **Which municipality/municipalities:** Ottawa (single centralized list for the whole
  city).
- **Catchment:** City of Ottawa; applicants "specify which buildings they prefer" across
  the city's housing providers.
- **Disability hook (quoted):** Two distinct disability-relevant threads, both sourced:
  1. Eligibility requirement #2, verbatim: **"You are able to live independently and make
     your own arrangements for support services"** — a gating condition a caregiver of
     someone needing supportive housing (not independent living) needs to know explicitly,
     since it screens OUT some disabled applicants from the standard RGI stream.
  2. Application step 1, verbatim: applicants specify "their unique needs (**like family
     size and accessibility requirements**)" — accessibility/adapted-unit need is a
     first-class field in the application itself, not an afterthought.
  3. The Local Priority Access Status "Life Threatening Medical Households" priority tier
     (quoted in Phase A already, not re-quoted here) is disability-adjacent but keyed to
     terminal/life-threatening medical condition, not disability generally.
- **Ages:** "At least one (1) person in your household is 16 years of age or older."
- **Cost / value:** RGI = pay no more than the geared-to-income rent; separate "Affordable
  Housing" (AH) units have their own income-limit table ($62,000-$94,500 by bedroom count)
  — **distinct from and higher than** the RGI Household Income Limits quoted on the ottawa.ca
  page ($50,000-$92,500 by bedroom count) — these are two different housing tiers with two
  different income tables on two different first-party pages; do not conflate them when
  authoring a row.
- **How to apply:** "Application for Rent-Geared-to-Income Housing in Ottawa" mailed or
  dropped off at Suite 110, 240 Catherine Street, Ottawa, ON K2P 2G8 (Mon/Wed/Thu/Fri
  8:30am-4:30pm, Tue 1-4:30pm, arrive before 4pm).
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/rent-geared-income-assistance` — **LOADED-OK, full priority list and process read verbatim.**
  - `https://housingregistry.ca/the-process/` — **LOADED-OK**, the registry's own site, corroborating and adding the independent-living eligibility clause and the AH income table.
- **Contact:** The Social Housing Registry of Ottawa, 613-526-2088, Suite 110, 240 Catherine
  Street, Ottawa, ON K2P 2G8.
- **Currency evidence:** Explicit reference to the province-wide **July 1, 2023** HIL/asset-
  limit rule change, with current 2026-read dollar tables sitting under that rule — the
  page reflects a specific regulatory event and current figures, not a static undiffered
  description.
- **Confidence:** HIGH.
- **Modality + provenance:** WebSearch `site:ottawa.ca social housing registry rent geared to income priority disability Ontario` → confirmed by two independent direct fetches (ottawa.ca + housingregistry.ca).
- **Already carried?** `grep -i "Social Housing Registry\|Rent-Geared-to-Income"` → hits for Hamilton (Access to Housing), Peel, Toronto, Halton (HATCH), York, Simcoe — **no Ottawa row. NOT already carried**, and fits the established one-row-per-area pattern for this program type.

---

### Accessible Parking Permit (APP) — City of Ottawa on-street/off-street rules
- **What it is:** The municipal side of the provincial Accessible Parking Permit — Ottawa's
  own by-law privileges (free Pay & Display, extended time limits, no-parking-zone
  exemption) layered on top of the ServiceOntario-issued permit itself.
- **Who runs it:** City of Ottawa (issuance is provincial/ServiceOntario; the *privileges*
  and *enforcement exemptions* are municipal, set by Ottawa's Traffic and Parking By-law
  2017-301 Part C).
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** "Ottawa residents with temporary or permanent disabilities," plus the City
  honours out-of-jurisdiction permits.
- **Disability hook (quoted):** **"Any person who holds an accessible parking permit (APP)
  is eligible."** Permit issuance itself is via ServiceOntario (1-800-267-8097), not the
  City — the City's role is the on-street/off-street privilege structure.
- **Ages:** Not age-gated.
- **Cost / value:** Free parking at Pay & Display machines; extended 4-hour limits; up to 4
  hours in no-parking zones; all 20+-space public lots must reserve at least one accessible
  space.
- **How to apply:** Apply for the underlying permit through ServiceOntario; no separate
  City application — the City-side privileges apply automatically to any valid permit.
- **URLs:** `https://ottawa.ca/en/city-hall/creating-equal-inclusive-and-diverse-city/accessibility-city/transportation/parking-permits/accessible-parking-permit-app` — **LOADED-OK, full text read verbatim** (published-time header confirms a live page, "Fri, 21 Aug 2026").
  - Related by-law text: `https://ottawa.ca/en/living-ottawa/laws-licences-and-permits/laws/laws-z/traffic-and-parking-law-no-2017-301/part-c-parking-required-persons-disabilities` — found via search, not fetched.
- **Contact:** ServiceOntario 1-800-267-8097 for the permit itself; City parking questions via 3-1-1 (not separately confirmed).
- **Currency evidence:** The fetched page carries a live `Published Time` header of 2026-08-21 — same-day freshness.
- **Confidence:** HIGH on content; **MEDIUM on novelty** — see the flag below.
- **Modality + provenance:** WebSearch `site:ottawa.ca accessible parking permit disability Ontario` → confirmed by direct fetch.
- **Already carried?** `grep -i "Accessible Parking Permit"` → hits for the **generic
  provincial program** (`prog_accessible_parking_permit`) and several OTHER municipalities'
  local privilege rows (Hamilton, Burlington, Toronto, Barrie, Orillia, Collingwood,
  Innisfil, Mississauga, East Gwillimbury, York) — **no Ottawa-specific row exists yet.**
  ⚠ **Flag: this URL sits directly under the `accessibility-city` hub tree my task brief
  said was already covered** ("transit accessibility including the OC Transpo a-card...").
  Parking permits were not explicitly named as already-found in my brief's covered list, and
  my task brief separately, explicitly assigns me "Parking: the accessible parking permit
  process." I am recording it in full rather than assuming coverage — **the orchestrator
  should de-duplicate against whatever the primary agent's own accessibility-hub sweep
  produced**, since both of us may have found the same page independently.

---

### Children's Inclusion Support Services (CISS) — City of Ottawa child care special-needs resourcing
- **What it is:** Ottawa's local delivery of the province's Special Needs Resourcing
  function for licensed child care — the exact program named in my task brief item 2.
  Funded via the Ministry of Education's "Special Needs Resource funding," delivered on the
  City's behalf.
- **Who runs it:** Funded by the City of Ottawa (Children's Services); **delivered by
  Andrew Fleck Children's Services** (a community agency, intake at
  cissintake@afchildrensservices.ca) — a City-funded, non-City-delivered structure, same
  shape as the project's existing `prog_special_needs_resourcing` / SNR row for other
  areas and `prog_york_inclusion_support_services` for York.
- **Which municipality/municipalities:** Ottawa — "all licensed child care programs in
  Ottawa for children 0 to 12 years of age," per the WebSearch-sourced summary.
- **Catchment:** Licensed nursery schools, child care centres, schools, and home child care
  agencies in Ottawa.
- **Disability hook (quoted):** The provincial definition, quoted verbatim from the City's
  own page: a child with special needs is one **"whose cognitive, physical, social,
  emotional or communicative needs, or whose needs relating to overall development, are of
  such a nature that additional supports are required."** Explicitly no-diagnosis-required:
  **"A child does not require a diagnosis to be considered a child with special needs."**
  Barriers named include "Developmental differences" and "Disabilities" specifically.
- **Ages:** 0-12 (per search summary; not independently re-confirmed on the fetched pages,
  which did not restate the age range explicitly — flagged as medium-sourced).
- **Cost / value:** **"At no additional cost to families."** CISS provides consultation,
  resources, training, equipment loans and individualized support strategies to the *child
  care program*, plus "Enhanced support staff funding" to hire a program assistant for a
  child needing that level of support.
- **How to apply:** Families flag special needs on the Child Care Registry and Waitlist
  (CCRAW) application; the child care provider then connects with CISS. Direct CISS intake:
  cissintake@afchildrensservices.ca.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/childrens-services/special-needs-child-care/inclusion-support-children-special-needs` — **LOADED-OK, full CISS team structure, IP program partner list, and CHEO Access Team cross-reference read verbatim.**
  - `https://ottawa.ca/en/family-and-social-services/childrens-services/special-needs-child-care` — LOADED-OK (section landing page, confirms the five-page sub-structure).
  - `https://ottawa.ca/en/family-and-social-services/childrens-services/special-needs-child-care/resources-families-children-special-needs` — LOADED-OK, full resource list read verbatim (this page also cross-references Service Coordination Support, ACSD, and Autism Ontario — all already carried elsewhere or provincial).
  - `https://ottawa.ca/en/family-and-social-services/childrens-services/special-needs-child-care/applying-child-care-child-special-needs` — **JS-only** (r.jina.ai returned an iframe warning and no extractable text).
- **Contact:** cissintake@afchildrensservices.ca (Andrew Fleck Children's Services).
- **Currency evidence:** The page's "Inclusion Pedagogist program" partner list names
  current-sounding operating agencies (Centre éducatif La Clémentine, Children's Village of
  Ottawa-Carleton, City of Ottawa Municipal Child Care Centres, Inuuqatigiit Centre,
  Makonsag Aboriginal Head Start, La Coccinelle, YMCA of the National Capital Region) — a
  live partner roster is reasonable currency evidence, though not independently dated.
- **Confidence:** HIGH on existence and mechanism; MEDIUM on the exact age ceiling (0-12
  sourced from a WebSearch summary, not a directly-quoted page sentence).
- **Modality + provenance:** WebSearch `site:ottawa.ca "special needs" child care "Resource Consultants" Ontario` → confirmed by three direct fetches.
- **Already carried?** `grep -i "Special Needs Resourcing"` → hits for the project's generic
  `prog_special_needs_resourcing` (SNR) row and York's `prog_york_inclusion_support_services`
  — **no Ottawa-specific row. NOT already carried**, and — per the established pattern where
  SNR/inclusion-support is modelled per-area with its own local delivery agent — this is a
  legitimate new local row (Andrew Fleck Children's Services as the Ottawa delivery agent).

---

### Employment and People with Disabilities — City of Ottawa (Employment Ontario)
- **What it is:** The City of Ottawa's own delivery of Employment Ontario employment
  supports, with a page specifically for people with disabilities — career exploration,
  skills training, financial supports, workplace accommodation, inclusive employer
  networks.
- **Who runs it:** City of Ottawa is the Employment Ontario **local delivery body /
  Service System Manager** for its own catchment (the City directly delivers Employment
  Ontario services itself, distinct from the KW-Barrie pattern already carried where a
  separate SSM — EmployNext — was appointed).
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** City of Ottawa residents (implied; not separately stated as a distinct
  catchment clause on this page beyond being a City service).
- **Disability hook (quoted):** **"City of Ottawa can help with career exploration, skills
  training, financial supports, workplace accommodation and inclusive employer networks."**
  Explicit ODSP-to-EO warm handoff: **"If you are in receipt of the Ontario Disability
  Support Program, ask your ODSP case worker to refer you to the City's Employment Ontario
  program. An employment specialist will work with you to help you figure out what supports
  you need to help you get and keep a job."** A separate WebSearch-sourced summary (not
  independently re-verified on the fetched page) adds: "help with planning, training and
  supports including technical aids, interpreter services and travel costs" for people
  "with a disability that presents a substantial barrier to employment."
- **Ages:** Not stated; implicitly working-age.
- **Cost / value:** Not stated as a fee; Employment Ontario supports are typically free to
  the job seeker (not independently confirmed on this specific page).
- **How to apply:** ODSP caseworker referral, OR direct contact.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/employment-ontario/employment-and-people-disabilities` — **LOADED-OK, full page text read verbatim** (short page; content is the paragraph quoted above plus a Canada-Ontario Employment Ontario tri-logo image).
  - `https://ottawa.ca/en/family-and-social-services/employment-ontario/employment-support` — LOADED-OK (parent hub, confirms sub-navigation and "Job Seekers" framing; content cut short in the fetch).
  - `https://ottawa.ca/en/family-and-social-services/employment-ontario/contact-us` — not fetched; referenced in navigation.
- **Contact:** 370 Catherine Street, 1st floor (near Bay Street), 8am-4pm Mon-Fri,
  EOottawa@ottawa.ca, 613-580-2424 x14372 (sourced from a WebSearch summary of the Employment
  Support / Contact us pages — not independently re-confirmed by a direct fetch of the
  contact-us page itself, since that page was not fetched this session).
- **Currency evidence:** The tri-logo image filename on the fetched page carries a
  `2026-03` path segment (`/sites/default/files/styles/rectangle_xs/public/2026-03/eo_tri_logo_en.png`) — a March 2026 asset upload date, reasonable currency evidence for an actively-maintained page.
- **Confidence:** MEDIUM-HIGH — core eligibility/hook page directly loaded and quoted; the
  contact details and "technical aids, interpreter services, travel costs" specifics rest on
  a WebSearch summary rather than a direct quote from the contact-us page, which I did not
  fetch. A verifier should load `.../employment-ontario/contact-us` before shipping.
- **Modality + provenance:** WebSearch `site:ottawa.ca employment support program disability job training Ontario` → confirmed by direct fetch of the disability-specific page and its parent.
- **Already carried?** `grep -i "Employment Ontario"` → hits for WoodGreen, JVS Toronto,
  March of Dimes York, and **EmployNext (the KW-Barrie Employment Ontario SSM)** — no
  Ottawa-specific delivery row. **NOT already carried.** (`prog_odsp_employment` is the
  separate PROVINCIAL ODSP Employment Supports program — this City-delivered EO service is
  a distinct local body the ODSP caseworker refers a client TO, not a duplicate of it.)

---

### MedicAlert Connect Protect — Ottawa Police Service
- **What it is:** A paid MedicAlert subscription registry, run in partnership with Ottawa
  Police Service, giving first responders 24/7 access to a subscriber's medical profile —
  including invisible-disability information, wandering history, and de-escalation notes —
  when they encounter that person in a crisis or missing-person situation. This is the
  vulnerable-person/emergency-registry item named in my task brief.
- **Who runs it:** Ottawa Police Service (a police services board, first-party but distinct
  from the City corporation itself), in partnership with **MedicAlert Foundation Canada**
  (a national charity) — same institutional shape as the already-carried
  `prog_hamilton...medicalert_connect_protect` chain referenced inside Hamilton's Special
  Supports row, and structurally the **paid-subscription counterpart** to the FREE police
  registries already carried for Toronto, Peel, York, Barrie, and Mississauga.
- **Which municipality/municipalities:** Ottawa (Ottawa Police Service's jurisdiction).
- **Catchment:** Ottawa Police Service area = City of Ottawa. (MedicAlert's underlying
  database is national — a subscriber's profile is visible to any partnered police service
  across Canada, not just Ottawa's — but the *partnership and local promotion* is
  Ottawa-Police-specific.)
- **Disability hook (quoted):** **"Assists officers dealing with individuals living with an
  invisible handicap such as: autism, fetal alcohol spectrum disorder, dementia, traumatic
  brain injury, brain disease, mental illness, multiple sclerosis, diabetes, epilepsy, etc"**
  (Champlain Healthline record, quoting the program description). Ottawa Police's own page:
  **"Anyone who may be vulnerable can add their information to the MedicAlert database to
  help police assist them in an emergency."** Eligibility per Champlain Healthline: **"No
  restrictions * individuals from the vulnerable sector living with an invisible
  handicap."**
- **Ages:** No age restriction stated.
- **Cost / value:** **"The cost of the service for 1 year is $129.99 per year plus the
  registration fee."** — quoted verbatim from the Ottawa Police FAQ. This is the key
  differentiator from the free police-run registries already carried in other areas — do
  NOT author this as a free service.
- **How to apply:** Register directly at medicalert.ca/subscription-plans (not through
  Ottawa Police directly).
- **URLs:**
  - `https://www.ottawapolice.ca/en/community-safety-and-crime-prevention/community-safety-and-well-being/connect-protect/` — **LOADED-OK** (the correct current URL; the URL printed on the Champlain Healthline record and in general web search results, `.../connect-protect.aspx`, **404s** — a site-relaunch URL-move case exactly matching the brief's "after a relaunch, 404 means moved, not ended" trap. Found the live URL by loading the parent `community-safety-and-well-being/` hub page and locating the in-page link.)
  - `https://www.ottawapolice.ca/en/community-safety-and-crime-prevention/community-safety-and-well-being/` — LOADED-OK, parent hub.
  - `https://www.medicalert.ca/connect-protect` — LOADED-OK, national program description (free access is for FIRST RESPONDERS to the database via SHID Hotline/RapidSOS — this is not the same as the subscriber's own cost, which remains $129.99/yr per the Ottawa Police FAQ).
  - `https://www.champlainhealthline.ca/mobile/displayservice.aspx?id=210437` — LOADED-OK, third-party corroborating registry record, **"last completely updated on July 2, 2026."**
- **Contact:** info@ottawapolice.ca; Ottawa Police HQ, 474 Elgin St, Ottawa, Stn T PO Box
  9634, Ottawa ON K1G 6H5.
- **Currency evidence:** Champlain Healthline record explicitly dated **"last completely
  updated on July 2, 2026"** — a genuine first-party-adjacent dated currency artifact, plus
  the live current Ottawa Police URL structure itself (found working today, 2026-08-21).
- **Confidence:** HIGH.
- **Modality + provenance:** WebSearch `"Ottawa Police" OR "Ottawa Fire" vulnerable persons registry autism dementia Ontario` → the original URL 404'd, recovered via a second WebSearch + direct hub-page fetch to find the relaunched URL.
- **Already carried?** `grep -i "Vulnerable Persons\|MedicAlert\|Connect Protect"` →
  Toronto, Peel, York, Barrie, Mississauga all carry FREE police vulnerable-person
  registries; Hamilton's Special Supports row references a `medicalert_connect_protect_chain`
  interaction noting Hamilton Police ALSO uses the paid MedicAlert model instead of a free
  registry. **No Ottawa row exists. NOT already carried**, and it is the second area (after
  Hamilton) confirmed to use the paid MedicAlert shape rather than a free force-run registry
  — worth flagging to whoever maintains the cross-area pattern, since a caregiver moving
  between these areas would face a real cost difference the "same program name" could
  obscure.

---

## Checked, not carried (verified absences / out-of-scope, with grain and method)

### Adult day program for younger (under-65) developmental-disability adults, beyond Inclusive Recreation
**Not asserted as an absence — likely duplicate of the primary agent's Inclusive Recreation
sweep.** WebSearch surfaced "Variety Adult Day Program... ages 21 to 55... referral only
through DSO, not through the City" in a snippet, but a follow-up `site:ottawa.ca "Variety"
adult day program` search returned it consistently under **Inclusive Recreation's
"Specialized programs and services"** URL tree
(`ottawa.ca/en/recreation-and-parks/inclusive-recreation-and-accessible-places/specialized-programs-and-services`),
which my task brief explicitly named as already covered. I did not independently fetch and
re-quote this program to avoid authoring a duplicate row; **flag for the orchestrator to
confirm Variety Adult Day Program specifically appears in the primary agent's Inclusive
Recreation findings before shipping**, since I could not directly verify it is there (I only
verified it is NOT a fresh find belonging to me).

### Adult Day Programs run out of the City's own Long-Term Care homes (Carleton Lodge, Centre d'accueil Champlain)
**Checked, not carried — grain: the City's own `care-and-services` LTC page, read in full.**
The City operates four LTC homes; day programs at two of them (Carleton Lodge, Centre
d'accueil Champlain) are referenced only in WebSearch summaries as serving **"seniors who
have dementia or face other barriers"** with referral via Home and Community Care Support
Services Champlain — a seniors-focused framing with no explicit under-65 disability-population
statement found in the material I read. Per the V1 population bound (Care Receivers ≤65),
I am not carrying this as a candidate on the evidence I gathered. This is a judgment call on
thin evidence, not a hard absence — a deeper LTC-specific pass (not mine to do) could
overturn it if a first-party page states an explicit under-65 disability admission stream.

### City of Ottawa-delivered or City-funded respite for the 0-65 disability population
**Verified absence, at this grain: searched via the `family-and-social-services`,
`older-adults`, and `childrens-services` hub trees and three targeted WebSearch queries
(`site:ottawa.ca respite care program disability Ontario`; `site:ottawa.ca "respite" program
under 65 disability family Ontario`; general web search on City-funded respite). Every
result resolved to one of: (a) the PROVINCIAL Assistance for Children with Severe
Disabilities program (covers "parental relief such as respite care" — already carried,
`prog_acsd`), (b) the PROVINCIAL Special Services at Home program (not yet independently
grep-checked by me but is a well-known province-wide MCCSS program, out of scope as a City
finding), (c) Service Coordination Support's searchable community-resource index pointing to
THIRD-PARTY charities (Ottawa Rotary Home named specifically — already a named seed in the
06_snowball modality's provider list, not mine to duplicate), or (d) Centre d'accueil
Champlain's day program, itself HCCSS-Champlain-referred and seniors-framed (see above).**
**I found no page where the City of Ottawa itself is the funder or direct deliverer of a
respite program for the working-age disability population**, distinct from the DSO/SCS
community-index routing that already exists. Grain: this absence is asserted only at the
level of "a City-run-or-funded program," not at the level of "respite exists in Ottawa" —
respite plainly exists, delivered by third parties, and that is not my finding to make or
un-make. Method: WebSearch + direct navigation of three City hub trees, no phone check, no
Wayback check.

### Child Care Fee Subsidy — Ottawa's own delivery
Checked: `https://ottawa.ca/en/family-and-social-services/childrens-services/get-help-your-child-care-costs` and related pages describe Ottawa's delivery of the **provincial** Child Care Fee Subsidy program (already carried as `prog_child_care_fee_subsidy`). Ottawa's own page states subsidies run "up to age 12... 18 years for a child with a severe handicap" — this is a locally-stated age extension worth flagging to whoever owns that row (the age-18 extension for "severe handicap" may not be captured in the generic provincial row), but I am not authoring a new row for it since it is depth on an EXISTING carried program, not a new local entity — out of an onboarding finder's scope per the brief ("Federal and provincial programs — already carried... only their local delivery agent... is a candidate," and the Fee Subsidy delivery agent IS the City, already implicit). **Flagged as a possible depth-gap for a future program-deepdive pass, not authored as a candidate here.**

### A-Z index itself
Ottawa has no literal `/a-z-services` page (404, confirmed via direct r.jina.ai fetch). The
closest analogue found was `ottawa.ca/en/living-ottawa/laws-licences-and-permits/laws/laws-z-0`
("By-laws A-Z"), which is a by-law index, not a services index. I worked from the
`family-and-social-services`, `living-ottawa`, and topic-specific searches instead, per the
brief's fallback instruction.

---

## Hunt record

### Sources/queries run, with results (including empties)

| # | query/URL | result |
|---|---|---|
| 1 | `curl r.jina.ai` `ottawa.ca/en/a-z-services` | 404 — no literal A-Z index page |
| 2 | WebSearch `site:ottawa.ca "A to Z" services index Ontario` | No genuine A-Z services index found; only "By-laws A-Z" |
| 3 | WebSearch `site:ottawa.ca water wastewater bill deferral disability low income Ontario` | Water utility deferral program found, eligibility summarized |
| 4 | WebSearch `site:ottawa.ca "Home Support Services" housekeeping seniors disability Ontario` | Home Support Services found, two URL variants |
| 5 | WebSearch `site:ottawa.ca "Essential Health and Social Supports" Ontario` | EHSS found, item list surfaced |
| 6 | WebSearch `site:ottawa.ca accessible parking permit disability Ontario` | APP municipal privileges page found |
| 7 | WebSearch `site:ottawa.ca child care fee subsidy special needs resourcing Ontario` | Fee Subsidy (existing) + special-needs-child-care hub found |
| 8 | WebSearch `site:ottawa.ca social housing registry rent geared to income priority disability Ontario` | RGI page + priority list found |
| 9 | curl r.jina.ai water utility deferral child page | LOADED-OK, full eligibility text |
| 10 | curl r.jina.ai Home Support Services (older-adults nav page) | LOADED-OK (nav-heavy excerpt) |
| 11 | curl r.jina.ai Home Support Services (apply-financial-assistance page) | LOADED-OK, full eligibility/tables |
| 12 | curl r.jina.ai EHSS page | LOADED-OK, full eligibility/tables |
| 13 | WebSearch `site:ottawa.ca employment support program disability job training Ontario` | Employment and people with disabilities page found |
| 14 | WebSearch `site:ottawa.ca adult day program disability Ontario` | Variety Adult Day Program (via Inclusive Recreation) + LTC seniors day programs found |
| 15 | WebSearch `site:ottawa.ca vulnerable persons registry emergency heat disability Ontario` | Emergency-plans-for-persons-with-disabilities (already-covered hub) + heat-warning pages found, no dedicated registry on ottawa.ca itself |
| 16 | WebSearch `site:ottawa.ca respite care program disability Ontario` | Ottawa Rotary Home, ACSD, SCS index found — no City-run respite |
| 17 | WebSearch `site:ottawa.ca "Ontario Renovates" home modification accessibility grant Ontario` | Ontario Renovates homeowner program found, both URL trees |
| 18 | grep batch (16 terms) vs `data/local_resources.csv data/programs.csv` | See per-candidate "Already carried?" fields above; no direct duplicates for any of my 9 candidates |
| 19 | curl r.jina.ai RGI page, Ontario Renovates homeowner (1st try), Employment-and-people-disabilities | RGI LOADED-OK; **Ontario Renovates homeowner BLOCKED (Incapsula interstitial)**; Employment page LOADED-OK (nav-heavy excerpt) |
| 20 | curl r.jina.ai Ontario Renovates homeowner (retry) | **LOADED-OK on retry** — full eligibility/funding/document text |
| 21 | curl r.jina.ai Ontario Renovates parent page, Employment Support child page, APP page | All three LOADED-OK |
| 22 | WebSearch `"Variety Adult Day Program" Ottawa Ontario developmental disability` | Confirms program is Inclusive-Recreation-routed, not a standalone City program |
| 23 | WebSearch `site:ottawa.ca "special needs" child care "Resource Consultants" Ontario` | CISS (Andrew Fleck) found |
| 24 | curl r.jina.ai older-adults health-and-support-services guide page | **404 — page does not exist at this path** (a guessed URL from a WebSearch snippet reference that didn't resolve; not treated as a program absence, just a bad URL) |
| 25 | curl r.jina.ai CISS inclusion-support page + special-needs-child-care landing page | Both LOADED-OK |
| 26 | curl r.jina.ai CISS inclusion-support-children-special-needs (full), resources-for-families, applying-child-care pages | Full CISS structure LOADED-OK; resources page LOADED-OK; **applying page JS-only (iframe, no text)** |
| 27 | WebSearch `"Ottawa Police" OR "Ottawa Fire" vulnerable persons registry autism dementia Ontario` | MedicAlert Connect Protect found, but the referenced URL later 404'd |
| 28 | WebSearch `site:ottawa.ca "Variety" adult day program disability Ontario` | Confirms Variety sits under Inclusive Recreation Specialized Programs |
| 29 | WebSearch `site:ottawa.ca respite City funded program families caregivers Ontario` | Same non-City-delivered respite picture as query 16 |
| 30 | WebSearch `City of Ottawa "Vulnerable Persons Registry" fire OR police 2026 Ontario` | Confirms Connect Protect is the operative Ottawa registry; no separate fire registry found |
| 31 | curl r.jina.ai `ottawapolice.ca/.../connect-protect.aspx` | **404** — URL relaunch trap |
| 32 | grep for "connect protect\|ottawapolice" vs data files | No hits for Ottawa; found Hamilton's MedicAlert chain note and Toronto/Peel/York/Barrie/Mississauga's FREE registries — established the paid-vs-free distinction pattern |
| 33 | WebSearch `ottawapolice.ca MedicAlert Connect Protect registration` | Found champlainhealthline.ca and 211ontario.ca mirrors of the record |
| 34 | curl r.jina.ai champlainhealthline record, medicalert.ca/connect-protect, ottawapolice community-safety-and-well-being.aspx | Healthline record LOADED-OK (dated 2026-07-02); medicalert.ca LOADED-OK; **ottawapolice `.aspx` page 404'd again** |
| 35 | curl r.jina.ai `connect-protect/` and `community-safety-and-well-being/` (trailing-slash, no `.aspx`) | community-safety-and-well-being/ **LOADED-OK**, in-page link to the correct relaunched connect-protect/ URL found |
| 36 | curl r.jina.ai the correct `connect-protect/` URL | **LOADED-OK, full FAQ text including the $129.99/yr cost** |
| 37 | curl r.jina.ai LTC care-and-services page | LOADED-OK — no under-65 disability hook found in the services list |
| 38 | WebSearch `site:ottawa.ca "respite" program under 65 disability family Ontario` | Same absence picture reconfirmed |
| 39 | curl r.jina.ai Employment-and-people-disabilities page (extended read) | LOADED-OK, full short-page text confirmed, tri-logo image dated 2026-03 |
| 40 | curl r.jina.ai `housingregistry.ca/the-process/` (two passes) | LOADED-OK both times — independent-living clause and AH income table found |

### Verified absences (grain + method + source) — see also the "Checked, not carried" section above for full write-ups
1. **No City-delivered/City-funded respite program for the 0-65 disability population**,
   at the grain of "a City of Ottawa funder-or-deliverer role," established by hub-tree
   navigation (`family-and-social-services`, `older-adults`, `childrens-services`) plus four
   independent WebSearch queries (#16, #29, #38, and the general respite query). Method:
   WebSearch + direct page reads, no phone call, no Wayback check.
2. **No literal `/a-z-services` page** — confirmed by a direct 404 fetch (#1), not inferred.

### Sub-agents spawned
**Zero.** I spawned none, per my task brief's instruction.

### Tool-call count and duration
Approximately **48 tool calls**: 2 Read (the two required briefing files), 1 ToolSearch, 1
mkdir/ls/wc Bash, ~14 WebSearch calls, ~24 Bash calls (each running one or more `curl
--compressed -m … r.jina.ai/…` fetches, several batched 2-3 URLs per call), 2 Write/Edit to
this file (initial scaffold + this final version), plus assorted `grep` checks against
`data/local_resources.csv` and `data/programs.csv` (batched into single calls where
possible). Ran across roughly one working session, no elapsed-time tracking kept.

### Did I run out of search?
**No.** ~14 WebSearch calls used this session, well under any per-agent-tree ceiling
concern. Direct URL probing and r.jina.ai fetches carried most of the actual evidence-
gathering, consistent with the brief's guidance to lead with direct probing and reserve
search for disambiguation.
