# Ottawa — modality 06_snowball — findings

Status: COMPLETE for this pass (main agent + 2 declared sub-agents, both returned). Several
individual blocks are explicitly flagged as LEADs pending a Phase B direct-load — see the hunt
record's "what a Phase B pass should do first" list.

Modality: agency snowball — organisations list each other; walk partner/referral/community-
resource pages, funder grantee lists, newsletters, annual reports, one level deeper on anything
new. Measured precision on this modality: 32% — every block below is graded against the six-test
bar; anything short of it is explicitly labelled a **LEAD**, not a candidate.

Method actually used: walked CHEO's own "Partners" and "Community supports" pages (both rich,
first-party curated indexes — the exact artefact type this modality exists to reach), the Ottawa
Disability Coalition's members page, and DANEO's partners page (blocked, see hunt record); then
verified each named organisation on its own site/an independent registry (Champlain Healthline /
Southeast Healthline, dated records) for the six-test bar. Two sub-agents extended the walk into
the four school boards' SEAC rosters and into the francophone hub + CHRC/Snow-Go network — see
their sections below.

**Total yield this pass: 1 edit to an existing carried row (Karis's East District), ~19 new
candidates clearing or largely clearing the six-test bar, and ~20 further named organisations
explicitly held at LEAD status pending one more direct source load.** Two independent walks
(a school-board SEAC page and a francophone-hub search) converged on the same organisation
(CFFO) — a genuine corroboration signal for that find.

---

## EDIT to an existing carried row (not a new candidate — more valuable than one)

### Karis Disability Services (formerly Christian Horizons) — East District Office
- **What it is:** the East District office of `loc_karis`, an agency already carried in
  `data/local_resources.csv`. The row's catchment note (written 2026-08-20, before Ottawa was
  onboarded) already states Karis's East District covers "Ottawa & Kingston" per Karis's own
  `/find-services/community` page, but the row's `serves_municipalities` column deliberately
  does not yet list Ottawa — it says explicitly "must be extended as Durham, Peterborough,
  Ottawa, Niagara and Waterloo are onboarded."
- **Who runs it:** Karis Disability Services (charity, formerly Christian Horizons; provincial
  agency organised into six geographic districts).
- **Which municipality/municipalities:** Ottawa (East District also covers Kingston, outside
  this area's scope).
- **Catchment:** East District = "Ottawa & Kingston" (Karis's own site, per the existing row's
  notes, corroborated independently below).
- **Disability hook:** "Adults with developmental disabilities 18 years and older" (Southeast
  Healthline record for the East District Office, quoted verbatim), plus limited children's
  respite ages 8–18 per the same record.
- **Ages:** 18+ primary; children's respite 8–18 (limited).
- **Cost / value:** not stated on the healthline record; MCCSS/DSO-routed per the existing
  Karis row's general fee pattern (Passport-funded, or "call for more information").
- **How to apply:** contact the East District Office directly; funded supports routed through
  DSO per the parent row.
- **URLs:** `https://www.southeasthealthline.ca/displayService.aspx?id=211292` — LOADED-OK
  (200), last updated per the record 2026-04-28. `https://karis.org/contact-us` — 404 on direct
  fetch (site is JS-rendered per the existing row's notes; not re-probed further, this pass
  relied on the healthline record + search-indexed address instead).
- **Contact:** phone **613-225-5900**, email **edo@karis.org**, address **1950 Merivale Rd,
  Unit 3, Ottawa, ON K2G 5T5**. (Source: Southeast Healthline record above.)
- **Currency evidence:** Southeast Healthline record dated last-updated 2026-04-28 — five months
  before this pass.
- **Confidence:** high — first-party-derived contact info from a dated third-party clinical
  registry, consistent with the existing row's own citation of Karis's East District language.
- **Modality + provenance:** this is not from a partner-list walk — it surfaces because the
  brief instructs checking `grep` before any snowball walk, and the existing Karis row already
  flagged its own East District as Ottawa-relevant. Verified via WebSearch + Southeast
  Healthline.
- **Already carried?** YES — `loc_karis` in `data/local_resources.csv`. **This is an EDIT, not
  a new row:** add Ottawa to `serves_municipalities`, and add the East District contact block
  (613-225-5900, edo@karis.org, 1950 Merivale Rd Unit 3, Ottawa K2G 5T5) to the row's notes,
  alongside the existing Toronto/Central and North District contact blocks.

---

## Candidates (six-test bar cleared)

### Ottawa-Carleton Association for Persons with Developmental Disabilities (OCAPDD)
- **What it is:** a long-standing (founded 1950) community agency providing residential,
  employment, day-program and supported-living services for people with developmental
  disabilities. Currently operating under the public-facing brand "Open Hands" per its own
  site, while the legal/charitable name remains OCAPDD.
- **Who runs it:** OCAPDD itself, charity, local tier.
- **Which municipality/municipalities:** Ottawa (also operates residences/a day program in
  Cornwall, outside this area).
- **Catchment:** "Ottawa-Carleton region," quoted from its own materials; eligibility text
  gives "priority... to those persons who are currently or were originally residents of
  Ottawa-Carleton."
- **Disability hook:** eligibility requires "a developmental disability," quoted from its own
  eligibility statement; about one-third of those supported have an additional physical
  disability.
- **Ages:** "children and adults" per its own mission statement — spans the 0–65 window,
  though most named services (residential, employment, SIL) read as adult-focused.
- **Cost / value:** fee-for-service Passport programs mentioned; residential/day services are
  DSO/MCCSS-routed. Not itemised on the page fetched.
- **How to apply:** not detailed on the fetched page; routed through DSO per the general
  developmental-services pattern (DSO Eastern Region is already the identified regional door).
- **URLs:** `https://www.ocapdd.on.ca/` — LOADED-OK (200, ~20.7 KB). `https://www.ocapdd.on.ca/contact-us/`
  and `/contact/` — both 404'd; contact info below sourced from independent listings instead
  (address/phone corroborated across multiple third-party charity registries, not first-party
  confirmed for phone/email — flagged below).
- **Contact:** address **229 Colonnade Rd. S, Ottawa, ON K2E 7K3**, phone **613-569-8993**
  (source: aggregate business listing, NOT first-party-confirmed — Phase B should re-verify
  this number against ocapdd.on.ca directly, since the site's contact page 404'd for me).
- **Currency evidence:** its own site references recent CTV/CBC/Radio-Canada coverage (2025) of
  funding pressures — an active, currently-discussed organisation.
- **Confidence:** medium-high — organisation and services are solidly evidenced; the specific
  phone/address is third-party-sourced because the first-party contact page 404'd.
- **Modality + provenance:** found via direct search while walking the "large Ottawa disability
  agency hubs" seed list in the task brief; not reached through a partner-list link, so
  strictly this is seed verification rather than snowball discovery, but it was not previously
  confirmed to exist/be current.
- **Already carried?** `grep -i "OCAPDD"` and `grep -i "Ottawa-Carleton Association"` against
  both data files — no hits. New.

### ABLE2 (formerly Citizen Advocacy Ottawa)
- **What it is:** a charity matching volunteer advocates one-to-one with people with
  disabilities, plus a legal referral service, a Fetal Alcohol Resource Program, housing/adult
  protective services support, and a funding brokerage.
- **Who runs it:** ABLE2 itself (renamed from Citizen Advocacy Ottawa; the task brief's seed
  list names the pre-rename organisation).
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** its own site states it operates in Ottawa, citing "more than 160,000 people
  living with disabilities" (13.2% of the population) in the city.
- **Disability hook:** explicit mission language — "empower individuals with disabilities to
  lead fulfilling lives," serving "children, youth, and adults" across the disability spectrum
  including intellectual/developmental disability, physical disability, mental illness, and
  FASD (the Fetal Alcohol Resource Program).
- **Ages:** children through adults — spans the full 0–65 window.
- **Cost / value:** not itemised; advocacy/matching/referral services, not a direct cash
  benefit.
- **How to apply:** contact via phone/email (below); no online self-serve application surfaced.
- **URLs:** `https://www.able2.org/about-us/` — LOADED-OK (200).
- **Contact:** phone **613-761-9522**, toll-free **1-866-222-2138**, email **info@able2.org**,
  address **1554 Carling Ave., PO Box M015, Ottawa, ON K1Z 7M4**. Charity registration
  **13036 2817 RR0001**.
- **Currency evidence:** active site with recent programme descriptions; charity registration
  number gives an independent existence check (not separately verified against the CRA charity
  list this pass — flagged for Phase B if wanted).
- **Confidence:** high.
- **Modality + provenance:** found on the Ottawa Disability Coalition's members page
  (`ottawadisability.com/members`) — a genuine snowball hit, listed there as "ABLE2." Also
  independently named in DANEO's partner ecosystem (per WebSearch summary; the DANEO page
  itself 503'd on direct fetch, see hunt record) and on CHEO's own community-supports page
  under its pre-rename name "Citizen Advocacy Ottawa," with the note "Fetal alcohol spectrum
  disorder" support — three independent hub pages converge on this one organisation, a strong
  signal.
- **Already carried?** `grep -i "citizen advocacy"` and `grep -i "able2"` — no hits. New.

### LiveWorkPlay
- **What it is:** a charity delivering direct community-inclusion, employment, housing and
  social/recreational supports to people with intellectual disabilities, autistic people, and
  people with a dual diagnosis.
- **Who runs it:** LiveWorkPlay itself, charity, local tier.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** "direct supports and services in the Ottawa area," quoted from its own site.
- **Disability hook:** explicit — serves "people with intellectual disabilities, autistic
  persons, and individuals with a dual diagnosis."
- **Ages:** not explicitly bounded on the fetched page; employment supports are shaped by ODSP
  parameters, implying an adult (18+) skew, though the organisation's community programming
  does not state an age floor.
- **Cost / value:** primary funding from MCCSS; not a direct cash benefit to families.
- **How to apply:** employment intake — Neil Abraham, Employment Support Intake Coordinator,
  intake@liveworkplay.ca, 613-705-5277 (from search result, not independently re-confirmed on
  site this pass).
- **URLs:** `https://liveworkplay.ca/about/` — LOADED-OK (200).
- **Contact:** intake@liveworkplay.ca, 613-705-5277 (employment stream).
- **Currency evidence:** registered charity #896222775RR0001; active annual "Make A Buzz
  Ottawa" event and current social-media links referenced on the page.
- **Confidence:** high.
- **Modality + provenance:** named directly in the task brief's seed list; own-site verification
  performed here (not previously confirmed).
- **Already carried?** `grep -i "liveworkplay"` — no hits. New.

### Total Communication Environment (TCE)
- **What it is:** a non-profit providing residential (community homes, homeshare),
  long-term-care outreach, and community/day programming for adults with multiple
  disabilities and complex communication needs.
- **Who runs it:** TCE itself, charity, local tier. Incorporated 1979.
- **Which municipality/municipalities:** Ottawa (Nepean specifically for its main office).
- **Catchment:** Ottawa / National Capital Region, per its own site.
- **Disability hook:** explicit — "adults with multiple disabilities and special communication
  needs."
- **Ages:** adults (18+); no explicit upper bound stated, "lifetime residential support."
- **Cost / value:** not itemised on the fetched page; residential/day services typically
  DSO/MCCSS-routed for this service type.
- **How to apply:** not detailed on the fetched page.
- **URLs:** `https://tceottawa.org/` — LOADED-OK (200).
- **Contact:** phone **613-228-0999**, email **tceadmin@tceottawa.org**, address
  **B-229 Colonnade Rd., Nepean, ON K2E 7K3**.
- **Currency evidence:** the site references a recent legacy-donor event, current music
  sessions, and Capital Fair participation — active in 2025/2026.
- **Confidence:** high.
- **Modality + provenance:** named directly in the task brief's seed list; own-site
  verification performed here.
- **Already carried?** `grep -i "total communication environment"` — no hits. New.
- **Note:** TCE shares an address (229 Colonnade Rd) with OCAPDD above — worth flagging for a
  verifier as a possible co-location / shared-services relationship, not independently
  confirmed this pass.

### Vista Centre Brain Injury Services
- **What it is:** a non-profit providing assisted-living (24/7 staffed residences), personal
  support/independence training, and day services for adults with acquired brain injury.
- **Who runs it:** Vista Centre itself, charity, local tier. Founded 1985.
- **Which municipality/municipalities:** Ottawa (a second residence is in Plantagenet, outside
  Ottawa, and a day-services site in Cornwall — both outside this area's scope).
- **Catchment:** Ottawa-based non-profit; multiple Ottawa addresses (see below).
- **Disability hook:** explicit — serves adults "living with the effects of an acquired brain
  injury."
- **Ages:** adults 18+ per its own general description ("adults 18 years or older" — from a
  WebSearch summary of its founding purpose, not independently re-quoted from a currently-live
  eligibility statement this pass).
- **Cost / value:** not itemised on the fetched pages.
- **How to apply:** via the listed phone numbers / contact form; no online self-serve
  application surfaced.
- **URLs:** `https://vistacentre.ca/` — LOADED-OK (200). `https://vistacentre.ca/contact/` —
  LOADED-OK (200), full address/phone list extracted.
- **Contact:** Assisted Living Services (Ottawa) — 31 Van Lang Private, Suite 107, Ottawa, ON
  K1Z 1A4, 613-729-9379. Day Services / Personal Support (Ottawa) — 885 Meadowlands Drive,
  Suite 300, Ottawa, ON K2C 3N2, 613-234-4747.
- **Currency evidence:** recent advocacy activity referenced (support for federal Bill C-277,
  National Strategy for Brain Injury) and ongoing sponsorship of Brain Injury Awareness Day.
- **Confidence:** high.
- **Modality + provenance:** found on the Ottawa Disability Coalition members page as "Vista
  Centre Brain Injury Services," a genuine snowball hit; also directly named in the task
  brief's seed list.
- **Already carried?** `grep -i "vista centre"` — no hits. New.

### Tamir Foundation
- **What it is:** a Jewish social-service agency (embracing Jewish culture and values, but
  explicitly serving "the Jewish community and the community at large") providing residential,
  day, outreach, recreation, spiritual-care and family-education services for people with
  developmental disabilities and autism.
- **Who runs it:** Tamir Foundation Inc. itself, charity, local tier.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** "primarily in Ottawa, Ontario, serving the Ottawa-Carleton region."
- **Disability hook:** explicit — "people with developmental disabilities and autism."
- **Ages:** not explicitly age-bounded in the sources gathered this pass; services described
  (long/short-term residential, day programs) read as adult-skewed, with family-education
  programming reaching a wider family age range.
- **Cost / value:** not itemised.
- **How to apply:** phone/email below.
- **URLs:** `https://www.tamir.ca/` — **NOT independently loaded this pass** — my first attempt
  used a wrong guessed domain (`tamirfoundation.ca`, DNS failure); the correct domain
  (`tamir.ca`) was identified via WebSearch but not re-fetched before time ran out on this
  block. **Flagged: confirm tamir.ca loads before shipping.**
- **Contact:** phone **613-725-3519**, email **admin@tamir.ca**, address **11 Nadolny Sachs
  Pvt, Ottawa, ON K2A 1R9** (address per WebSearch aggregation, not first-party re-confirmed
  this pass).
- **Currency evidence:** an Annual Report PDF for 2021–22 was found at
  `tamir.ca/wp-content/uploads/2022/06/Annual-Report-2021-22.pdf`, implying the site was live
  and updated at least through mid-2022; NOT independently confirmed current for 2026.
- **Confidence:** medium — organisation's existence and mission are well corroborated across
  multiple independent sources (charity registries, Jewish Federation of Ottawa directory,
  eMentalHealth), but I did not personally load tamir.ca this pass, so the six-test URL bar is
  not fully met. Treat as a strong LEAD pending a direct site load.
- **Modality + provenance:** named directly in the task brief's seed list.
- **Already carried?** `grep -i "tamir"` — no hits. New (pending the site load above).

### Ottawa Rotary Home — Children's Respite Program
- **What it is:** overnight and planned-relief respite for children with a primary physical
  disability (often with co-occurring developmental disability), from a 2-day weekend up to
  two weeks.
- **Who runs it:** The Ottawa Rotary Home, charity, local tier; ~90% Ministry-funded.
- **Which municipality/municipalities:** Ottawa (facility address); catchment is regional (see
  below).
- **Catchment:** "children must reside in the Eastern region of Ontario and live at home with
  their parents," quoted/paraphrased from its own site.
- **Disability hook:** explicit — "children from birth to the age of 21 who have a primary
  diagnosis of a physical disability... neuromuscular or musculoskeletal disability that
  restricts their mobility, are medically complex, or have special needs." Cannot accept
  children with aggressive behaviours, stated as a safety constraint.
- **Ages:** birth to 21st birthday.
- **Cost / value:** **$10.00/day** family contribution (2025 figure quoted on-site), ~90%
  Ministry-funded.
- **How to apply:** contact Julia Gordon, Acting Director of Client Services,
  juliag@rotaryhome.on.ca, 613-236-3200.
- **URLs:** `https://rotaryhome.ca/respite-overview/childrens-respite/` — LOADED-OK (200).
- **Contact:** phone **613-236-3200**, general email **info@rotaryhome.ca**, address
  **823 Rotary Way, Ottawa, ON K1T 3W6**.
- **Currency evidence:** page references "Respite Stays in 2023" and "twenty-four children
  actively participating" in the current Regular Planned Relief program — recent, dated
  operational detail.
- **Confidence:** high — every one of the six tests is independently cleared on a first-party
  page.
- **Modality + provenance:** named directly in the task brief's seed list.
- **Already carried?** `grep -i "rotary home"` — no hits. New.

### Children at Risk, Ottawa
- **What it is:** a charity (operating since 1979) providing programming for children with
  Autism Spectrum Disorder/pervasive developmental disorders and their families — Saturday
  respite sessions, March-break and summer day respite camps, information seminars and
  educational workshops.
- **Who runs it:** Children at Risk (Ottawa) itself, charity, local tier.
- **Which municipality/municipalities:** City of Ottawa (per the Champlain Healthline record's
  catchment field).
- **Catchment:** "Ottawa (City of)," per the Champlain Healthline record.
- **Disability hook:** explicit — "children diagnosed with an Autism Spectrum Disorder," plus
  family members/support workers/professionals as secondary participants.
- **Ages:** children (upper bound not stated in the record; presumed school-age based on
  camp/respite framing — Phase B should confirm the exact ceiling).
- **Cost / value:** "set fees apply; call for details," with an expectation that parents
  participate in fundraising.
- **How to apply:** phone 613-741-8255 or email car@childrenatrisk.ca.
- **URLs:** `https://www.champlainhealthline.ca/displayService.aspx?id=210302` — LOADED-OK
  (200). The org's own site `www.childrenatrisk.ca` is named on the record but was **not
  independently loaded** this pass — flagged for Phase B.
- **Contact:** phone **613-741-8255**, email **car@childrenatrisk.ca**, address
  **1590 Liverpool Court, Unit 8, Ottawa, ON K1B 4L2**.
- **Currency evidence:** the Champlain Healthline record itself carries a **last-updated date
  of 2026-10-29** — wait, this reads as a date after "today" (2026-08-21); if genuine, that is
  either a data-entry artefact on the healthline's part or a scheduled future update — **flag
  as-is, do not treat as proof of currency without a second check** (a healthline record
  updated in the future is not a valid currency signal; recommend Phase B re-pull the record
  and check the org's own Facebook/site for a genuinely dated post instead).
- **Confidence:** medium-high on existence/eligibility/contact (independently corroborated by
  a dated clinical registry, a CRA charity number reference found via WebSearch, and an active
  Facebook/X presence), medium on currency specifically because of the date anomaly above.
- **Modality + provenance:** named directly in the task brief's seed list ("Children at Risk").
- **Already carried?** `grep -i "children at risk"` — no hits. New.

### Ottawa Independent Living Resource Centre (OILRC)
- **What it is:** an independent-living centre supporting "individual empowerment of all
  persons with any disability" — information/referral, peer support with empowerment-skills
  development, and administration of Ontario's **Direct Funding Program** (the province's
  self-directed attendant-services funding for adults with a physical disability) for the
  Ottawa area.
- **Who runs it:** OILRC itself, charity, local tier.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** "the Ottawa area," per its own mission statement (via WebSearch summary of
  its own site).
- **Disability hook:** explicit and broad — "all persons with any disability," with the Direct
  Funding stream specifically enabling "adults with physical disabilities to become employers
  of their own attendants."
- **Ages:** adults (Direct Funding is an adult physical-disability program); the broader
  info/referral/peer-support offer is not explicitly age-bounded.
- **Cost / value:** not itemised (info/referral + a funding-administration role, not itself a
  cash grant to the family beyond the Direct Funding amounts, which are a provincial program
  already likely carried — Phase B should check whether Direct Funding itself is in the
  programs table, distinct from this local administering body).
- **How to apply:** phone 613-236-2558.
- **URLs:** the org's own site was **not directly loaded this pass** — information comes from
  a WebSearch synthesis citing dfontario.ca (the provincial Direct Funding program's own
  contact page for Ottawa) and 211/healthline listings. **Flagged: load OILRC's own site
  before shipping — this block is short of the full six-test bar.**
- **Contact:** phone **613-236-2558**, address **1400 St Laurent Blvd, Ottawa, ON K1K 4H4**.
- **Currency evidence:** not independently confirmed this pass.
- **Confidence:** medium — treat as a LEAD pending a direct site load and a dated currency
  signal.
- **Modality + provenance:** found via search while checking Ottawa's independent-living /
  disability-employment landscape after the Ottawa Disability Coalition list surfaced several
  adjacent organisations; not a direct partner-page hit.
- **Already carried?** `grep -i "independent living resource"` returned one unrelated hit
  (`loc_breaking_down_barriers`, a different centre serving Simcoe/Grey/Bruce) — no match for
  OILRC itself. New (pending fuller verification).

### Neil Squire Society — Ottawa office
- **What it is:** the Ottawa branch of a national charity delivering assistive-technology
  assessments and employment services (career development, job search support, ergonomic/AT
  solutions) for people with disabilities. Has delivered employment services in Ottawa "for
  about 25 years."
- **Who runs it:** Neil Squire Society, national charity with a local Ottawa office — a
  national-body-with-local-delivery pattern, explicitly in scope per the brief ("a regional
  body based elsewhere whose catchment includes this area is IN scope").
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** "Ottawa and Eastern Ontario," per the office's own listing.
- **Disability hook:** explicit — "people with physical, mental health, vision loss, hearing
  loss, intellectual disabilities and learning disabilities."
- **Ages:** working-age adults (employment-services focus); not explicitly stated as an age
  band.
- **Cost / value:** employment-support services, not a cash benefit.
- **How to apply:** not detailed in sources gathered; presumably via the office contact below.
- **URLs:** sourced via WebSearch/211 aggregation; the org's own `neilsquire.ca` site was
  **not directly loaded** this pass for the Ottawa-specific page. **Flagged for Phase B.**
- **Contact:** Rideau Community Hub, **815 St-Laurent Blvd, Room 218, Ottawa, ON K1K 3A7**.
- **Currency evidence:** not independently confirmed this pass (the "~25 years in Ottawa"
  claim is descriptive, not dated).
- **Confidence:** medium — treat as a LEAD pending a direct site load.
- **Modality + provenance:** found via search while following the Ottawa Disability
  Coalition's members page, which separately named a related member (CCRW, below) at the same
  building type of listing.
- **Already carried?** `grep -i "neil squire"` — no hits. New (pending fuller verification).

### Canadian Council on Rehabilitation and Work (CCRW) — Ottawa office
- **What it is:** the Ottawa office of a national charity whose sole mission is employment for
  people with disabilities — personalized employment planning, coaching, disclosure/
  accommodation guidance, employer incentives, accommodation assessments.
- **Who runs it:** CCRW, national charity, local Ottawa office (in scope per the brief's
  regional-body rule).
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** not explicitly stated for the Ottawa office specifically in sources gathered
  (CCRW operates 11 offices nationally); presumed Ottawa/Eastern Ontario.
- **Disability hook:** explicit — sole mission is "meaningful and equitable employment of
  persons with disabilities."
- **Ages:** working-age adults.
- **Cost / value:** employment-support services, not a cash benefit.
- **How to apply:** ottawa@ccrw.org.
- **URLs:** ccrw.org was **not directly loaded** this pass for the Ottawa-specific catchment
  page. **Flagged for Phase B.**
- **Contact:** **130 Albert St, Suite 1103, Ottawa, ON K1P 5G4**, ottawa@ccrw.org.
- **Currency evidence:** not independently confirmed this pass.
- **Confidence:** medium — treat as a LEAD pending a direct site load and dated currency
  signal.
- **Modality + provenance:** found on the Ottawa Disability Coalition's members page (as
  "CCRW/CCRT") — a genuine snowball hit.
- **Already carried?** `grep -i "ccrw"` returned one unrelated hit (a Caledon recreation
  program whose short name happens to also be "CCRW" — coincidence, not this org). No real
  match. New (pending fuller verification).

### Vision Loss Rehabilitation Ontario (VLRO) — Ottawa office
- **What it is:** the clinical vision-loss-rehabilitation arm operating alongside CNIB
  (distinct legal entity from CNIB's community/advocacy programming, per the pattern already
  documented in the project's existing `loc_vlro_halton_peel` row) — orientation and mobility
  training, independent-living skills, low-vision assessment.
- **Who runs it:** Vision Loss Rehabilitation Ontario (VLRO).
- **Which municipality/municipalities:** office located in Ottawa.
- **Catchment — ⚠ genuinely uncertain, do not ship without resolving:** the Champlain
  Healthline record for this office states eligibility as "Residents of Eastern Ontario of all
  ages living with vision loss," but its **Service Area field lists "Frontenac, Hastings,
  Lanark, Leeds and Grenville, Renfrew, and Stormont, Dundas and Glengarry counties" — and does
  NOT name Ottawa itself.** I could not resolve this discrepancy: an attempt to load VLRO's own
  CNIB-hosted Ottawa contact page 403'd directly and via the `r.jina.ai` proxy (see hunt
  record). It is plausible the office serves Ottawa too and the healthline's service-area list
  is simply incomplete (healthline registry data is WEAK for exactly this kind of granular
  accuracy per the finder brief), or it is plausible Ottawa proper is served by a *different*
  VLRO/CNIB touchpoint (the CNIB Ottawa Hub, listed separately below) while this specific
  office handles the surrounding counties. **This is a lead requiring Phase B resolution, not
  a clean candidate**, despite good contact-info evidence.
- **Disability hook:** explicit — vision loss / blindness, all ages, plus Deaf-blind adults.
- **Ages:** "all ages."
- **Cost / value:** "None for OHIP funded rehabilitation services... for all eligible clients";
  private fees apply for worksite/school-based/regional-assessment-centre services.
- **How to apply:** phone below.
- **URLs:** `https://www.champlainhealthline.ca/displayService.aspx?id=211414` — LOADED-OK
  (200), last updated 2026-01-29 (recent). `https://cnib.ca/en/contact/vision-loss-
  rehabilitation-ontario-ottawa` — **403 direct, and 403 via `r.jina.ai` proxy too** (the proxy
  redirected to a `cnib.ca/en/system/403` page) — genuinely blocked, not just a proxy quirk.
- **Contact:** phone **613-563-4021**, toll-free **1-844-887-8572**, TTY 613-567-2937, email
  **info@vlrehab.ca**, address **Kilborn Medical Centre, 1385 Bank St, Suite 315, Ottawa, ON
  K1H 8N4**.
- **Currency evidence:** healthline record last-updated 2026-01-29 — seven months before this
  pass, reasonably current.
- **Confidence:** medium — strong on contact/cost/eligibility, genuinely unresolved on whether
  Ottawa itself is in this specific office's service area. Ship only with the caveat above, or
  hold for Phase B.
- **Modality + provenance:** found by walking the Ottawa Disability Coalition's CNIB/VLRO
  listing one level deeper into the Champlain Healthline.
- **Already carried?** `grep -i "vision loss rehab"` matched `loc_vlro_halton_peel` (a
  different regional office, already carried) — confirms the project's existing pattern is
  ONE ROW PER VLRO REGIONAL OFFICE, so an Ottawa-specific row (once the catchment question is
  resolved) would be additive, not a duplicate.

### CNIB Ottawa Hub
- **What it is:** CNIB's Eastern Ontario regional community hub (distinct from the VLRO
  clinical office above, per CNIB's national CNIB/VLRO split) — described as offering "a mix
  of rehabilitation and recreational programs for people who are living with vision loss or
  other disabilities."
- **Who runs it:** CNIB (Canadian National Institute for the Blind).
- **Which municipality/municipalities:** Ottawa (Lansdowne Park).
- **Catchment:** "serves residents of Eastern Ontario of all ages who are blind and
  partially-sighted," per the WebSearch synthesis of the office listing.
- **Disability hook:** explicit — blindness/vision loss.
- **Ages:** "all ages."
- **Cost / value:** CNIB Foundation programs/services described elsewhere as free to eligible
  residents; not independently re-confirmed for this specific hub.
- **How to apply:** by appointment.
- **URLs:** **not independently loaded this pass** — `cnib.ca` blocked (see VLRO entry above);
  information is WebSearch/211-aggregation only. **This is a LEAD, not a cleared candidate —
  the URL test is not met.**
- **Contact:** address **Lansdowne Park, 425 Marché Way, Unit 104, Ottawa, ON K1S 5J3**.
- **Currency evidence:** none gathered this pass.
- **Confidence:** low-medium — existence is well corroborated by independent listings (211
  Ontario, Champlain/Southeast Healthline, Connecting Ottawa) but no first-party page was
  successfully loaded.
- **Modality + provenance:** found alongside the VLRO Ottawa search.
- **Already carried?** `grep -i "cnib"` — no hits for an Ottawa-specific row (the project's
  only vision-related rows are `loc_cela`, `loc_vlro_halton_peel`, and a coincidental
  Barrie-library mention). New (pending fuller verification).

### Spinal Cord Injury Ontario — Champlain Area Office (Ottawa)
- **What it is:** the Champlain-region area office of Spinal Cord Injury Ontario — service
  navigation, peer support, and employment services for people with a spinal cord injury or
  other physical disability affecting mobility.
- **Who runs it:** Spinal Cord Injury Ontario (provincial charity; HQ Toronto), local area
  office.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** "Eastern Ontario (specifically serves the Champlain region)," per the
  Champlain Healthline record.
- **Disability hook:** explicit — "persons 16 years and older who have a physical disability
  that affects their mobility and their families," quoted from the record. (Matches the
  pattern of the project's existing SCIO rows — e.g. `loc_sciontario_hamilton`'s eligibility
  language "you do not necessarily need a spinal cord injury.")
- **Ages:** 16+.
- **Cost / value:** free (consistent with the project's existing SCIO rows).
- **How to apply:** phone/email below.
- **URLs:** `https://www.champlainhealthline.ca/displayService.aspx?id=211657` — LOADED-OK
  (200), last updated 2026-02-09.
- **Contact:** address **The Bronson Centre, 211 Bronson Ave, Unit 241, Ottawa, ON K1R 6H5**,
  phone **1-877-422-1112**, email **info@sciontario.org**.
- **Currency evidence:** healthline record last-updated 2026-02-09 — six months before this
  pass, reasonably current.
- **Confidence:** high — the org already has two carried rows for other regions
  (`loc_sciontario_hamilton`, `loc_sciontario_barrie`) establishing the exact one-row-per-area
  pattern this candidate would extend; contact/eligibility both independently sourced from a
  dated first-party-adjacent registry.
- **Modality + provenance:** found by extending the "large Ottawa disability agency hubs"
  search after noticing the project's existing SCIO pattern during the pre-flight grep.
- **Already carried?** `grep -i "spinal cord injury ontario"` matched the Hamilton and Barrie
  rows only — no Ottawa/Champlain row exists. New, additive to the existing pattern.

---

## Weaker leads — explicitly flagged, not cleared to candidate status

### Multiple Sclerosis Society of Canada — Ottawa Chapter
Address **300-885 Meadowlands Dr., Ottawa, ON K2C 3N2** (contact Jen Horvath,
jennifer.horvath@mssociety.ca). MS is a disability with a real family-navigation need; the
chapter runs local programs (a "Friendly Visiting Program" was named) plus a national
MS Navigators line. **Not independently site-loaded this pass** — mssociety.ca/chapter/ottawa-
chapter was named but not fetched. Found on the Ottawa Disability Coalition members page.
`grep -i "multiple sclerosis"` hit one unrelated program row only. LEAD — load the chapter page
directly and quote its own eligibility/catchment language before shipping.

### Causeway Work Centre
Employment programs for "individuals living with a disability or other barrier impacting
employment" (per an initial WebSearch synthesis of the org's own site); social enterprises,
Community Supports, Wellness, and an Employment Resource Centre. Address **22 O'Meara St,
Ottawa, ON K1Y 4N6**, phone 613-725-3494, intake@causewayworkcentre.org. **Repeated WebFetch
attempts against causewayworkcentre.org's About, Employment Programs, and Find Work pages all
returned only navigation chrome with no extractable eligibility text** — a possible JS-rendered
site (the same trap-5 shape the finder brief warns about: a 200 that is not evidence of a
readable body). Named directly in the task brief's seed list. `grep -i "causeway"` — no hits.
LEAD — needs a browser-rendered load, not a plain WebFetch, before the disability-hook test can
be independently cleared (the brief's "barrier impacting employment" phrasing could describe
disability specifically or a broader low-income/precarity population — this is exactly the
title-trap the brief warns about, and I could not read the actual eligibility prose to resolve
it).

### Pathways to Independence — Ottawa office
"Assisted community living services... for people with an acquired brain injury (ABI) or a
developmental disability" — day programs, SIL, employment supports, respite. Address
**356 Woodroffe Ave, Ottawa** (matches the Ottawa Disability Coalition listing exactly, a good
corroboration). **Not independently site-loaded this pass** (pathwaysind.com named but not
fetched). `grep -i "pathways to independence"` — no hits. LEAD — strong on paper, needs a direct
site load for contact/currency before shipping.

### Autism Ontario — Ottawa Community Leadership Council (chapter level)
The province-wide `loc_autism_ontario` row is already carried. Autism Ontario also runs local
Chapter Leadership Councils; the Ottawa CLC's own page returned only a **stale 2018–2019
leadership roster** with no current contact info, no stated catchment, and no currently-running
local programme named. This **fails the currency test outright** — a page that exists is not
evidence a chapter runs. LEAD ONLY, and a weak one; do not ship without a materially fresher
source (a current chapter newsletter, a dated 2025/2026 event listing, or a phone call).

### Disability Empowerment Equality Network (DEEN)
Found on the Ottawa Disability Coalition members page with "Main office in Mississauga with
Ottawa contact; Program Manager Faiza Hashmi." This reads as a province-wide/Peel-based
organisation with an Ottawa liaison contact rather than a genuine local Ottawa delivery body.
**Per the brief's scope rule, only the local delivery agent is a candidate** — an out-of-area
head office with a named Ottawa contact person is thin evidence of actual local service
delivery. LEAD — needs its own confirmation of what, if anything, DEEN actually delivers IN
Ottawa versus merely having an Ottawa point of contact. `grep -i "DEEN"` — no relevant hits
(false-positive matches only).

## Explicitly out of scope — tripped over, noted per the brief, not pursued further

- **CHEO Foundation** — hospital fundraising foundation, no family-facing disability fund
  distinct from CHEO's own clinical programs. Per the brief's rule on hospital foundations.
- **Ronald McDonald House Ottawa / Rotel Ottawa** — family accommodation near CHEO for medical
  treatment generally, not disability-specific.
- **Camp Jumoke / Camp Ooch / Camp Quality / Camp Wanikita / Camp Trillium / Candlelighters /
  Children's Wish / Make-A-Wish** (all named on CHEO's community-supports page) — serious
  illness / cancer / genetic-blood-disorder camps and wish-granting, not disability-specific
  per the project's population definition.
- **Guillain-Barré Syndrome/CIDP Foundation of Canada** and **Huntington Society of Canada** —
  both named on the Ottawa Disability Coalition list but are Whitby- and Waterloo-headquartered
  national bodies with no independently confirmed local Ottawa office found this pass; the
  brief requires a local delivery agent, not merely provincial reach into the area. Not pursued
  further — would need a specifically-named Ottawa chapter/contact to qualify, which I did not
  find.
- **Council on Aging Ottawa** (Ottawa Disability Coalition member) — seniors-focused,
  explicitly out of scope (65+).
- Numerous CHEO partner-page entries with no disability hook: Children's Aid Society of Ottawa,
  Youth Services Bureau, Jewish Family Services, various immigrant-settlement and mental-health
  bodies (Rideauwood, The Royal, Dave Smith Youth Treatment Centre, Serenity Renewal), and
  general community health centres named only for general primary care — not swept as
  candidates; the disability-specific organisations reachable from the same page are captured
  above.

---

## Sub-agent 1 findings — SEAC rosters (OCDSB / OCSB / CEPEO / CECCE)

Sub-agent 1 (claude-sonnet-5, one level deep, ~50 tool calls, ~417s) walked all four boards'
Special Education Advisory Committee rosters — reaching primary-source documents for three of
the four (OCDSB's own governance policy PDF, CEPEO's dated CCES meeting minutes PDF, CECCE's
own education-spécialisée page), and corroborated WebSearch snippets for the fourth (OCSB, whose
roster page would not render). This is exactly the modality's promise: several of these
organisations do not surface on English-language directory search at all. Full detail below;
see the hunt record for the complete URL log.

### Down Syndrome Association – National Capital Region (DSANCR)
- **What it is:** registered charity (896568417RR0001) for people with Down syndrome and
  families — annual GO21 Walk, AGM, events.
- **Who runs it:** DSANCR itself, local charity.
- **Which municipality/municipalities:** Ottawa (National Capital Region, i.e. incl. Gatineau
  QC on the francophone/binational side, but centred on Ottawa).
- **Catchment:** National Capital Region, self-described.
- **Disability hook:** "Be the first point of contact for information and support for the Down
  syndrome community," quoted from its own materials.
- **Ages:** not age-bounded — family organisation spanning children through adults.
- **Cost / value:** not a cash benefit; membership/event organisation.
- **How to apply:** contact info below.
- **URLs:** `https://dsancr.com/` — LOADED-OK per sub-agent (200), Sept 2026 events listed live.
- **Contact:** info@dsancr.com, 613-737-0658, PO Box 8025 Stn T, Ottawa ON K1G 3H6.
- **Currency evidence:** live Sept 2026 event listings.
- **Confidence:** high — named on FOUR independent SEAC/CCES rosters (OCDSB Policy P.019.GOV
  §4.2(b); OCSB, rep Laura Haller; CEPEO CCES minutes, rep S. Timezouert as "Association du
  Syndrome de Down"; CECCE's page, rep G. Doucet) — an unusually strong convergence.
- **Modality + provenance:** SEAC snowball, all four boards independently.
- **Already carried?** `grep -i "down syndrome"` — no Ottawa/DSANCR hit (only an unrelated
  Hamilton program, `prog_dsah_club_gain`, referencing a different Down Syndrome Association).
  New.

### Learning Disabilities Association of Ottawa-Carleton (LDAO-C)
- **What it is:** Ottawa-Carleton chapter promoting awareness/respect for people with learning
  disabilities and ADHD; runs Sunshine Day Camp, a Social Skills Program, parent/teacher
  workshops.
- **Who runs it:** LDAO-C itself.
- **Which municipality/municipalities:** Ottawa-Carleton specifically, per its own name and
  description.
- **Catchment:** Ottawa-Carleton.
- **Disability hook:** explicit — learning disabilities and ADHD.
- **Ages:** spans children (camp/social-skills programming) through adult/parent-facing
  workshops.
- **Cost / value:** not itemised by the sub-agent's pass.
- **How to apply:** contact info below.
- **URLs:** `https://www.ldaottawa.com/who-we-are/` — LOADED-OK (200), 2025–2026 dated content.
- **Contact:** 450-1547 Merivale Road, Ottawa (Emerald Plaza Tower), 613-621-3043,
  info@ldaottawa.com.
- **Currency evidence:** 2025–2026 dated content live on site.
- **Confidence:** high — named on OCDSB's policy PDF (§4.2(c)) AND independently on CEPEO's
  dated CCES minutes under its French name ("Association des troubles d'apprentissage
  d'Ottawa-Carleton," rep M. Guilbeault) — two boards, same org, cross-language confirmation.
- **Modality + provenance:** SEAC snowball, OCDSB + CEPEO.
- **Already carried?** `grep -i "learning disabilities association"` and `"LDAO"` — no hits.
  New.

### Société franco-ontarienne de l'autisme (SFOA)
- **What it is:** French-language autism-family charity — summer camps, respite, speech/
  animal/music therapy, weekend programs for autistic children and adolescents.
- **Who runs it:** SFOA itself, headquartered in Ottawa.
- **Which municipality/municipalities:** Ottawa (head office), serving Franco-Ontarian
  families more broadly.
- **Catchment:** explicit Ottawa address; serves Franco-Ontarian families.
- **Disability hook:** explicit — autism.
- **Ages:** "children and adolescents," per program description.
- **Cost / value:** not itemised.
- **How to apply:** contact info below.
- **URLs:** `parlonsautisme.ca` — named, not independently re-loaded by the sub-agent in the
  final report (flagged here for a Phase B direct load).
- **Contact:** 4338 Innes Rd Unit 101, Ottawa K4A 3W3, sfoa@parlonsautisme.ca, 613-805-8587.
- **Currency evidence:** not separately dated in the sub-agent's report — flagged for Phase B.
- **Confidence:** high on existence/eligibility (two independent, dated French-board SEAC
  sources — CEPEO CCES minutes rep R. Goldfinger; CECCE's page rep L. Côté), medium on the
  currency test specifically since the org's own site wasn't independently confirmed loaded.
- **Modality + provenance:** SEAC snowball — this is exactly the francophone-axis find the
  task brief anticipated ("a francophone agency network... systematically under-reached by
  English-language snowballing").
- **Already carried?** `grep -i "SFOA"` and `"franco-ontarienne de l'autisme"` — no hits. New.

### Association francophone de parents d'enfants dyslexiques ou ayant tout autre trouble d'apprentissage (AFPED+)
- **What it is:** the only Franco-Ontarian association directly supporting francophone parents
  of children with dyslexia/dysgraphia/ADD/ADHD/learning disabilities; 26+ years operating.
- **Who runs it:** AFPED+ itself.
- **Which municipality/municipalities:** province-wide Franco-Ontarian reach, Ottawa-area
  contact number (613).
- **Catchment:** Franco-Ontarian families across Ontario — note this is WIDER than Ottawa
  alone, similar to the FASD/OPVIC provincial-catchment caveat elsewhere in this file, though
  its operational base and SEAC presence are both in Ottawa.
- **Disability hook:** explicit — dyslexia, dysgraphia, ADD/ADHD, learning disabilities.
- **Ages:** children (parent-support framing).
- **Cost / value:** not itemised.
- **How to apply:** contact info below.
- **URLs:** `https://afped.ca/` — LOADED-OK per sub-agent (200).
- **Contact:** info@afped.ca, 613-761-8850.
- **Currency evidence:** named in the CEPEO CCES minutes (rep L. Carter) with an announced
  **April 28, 2026 workshop** — a genuinely dated, forward-looking operational signal, strong
  currency evidence.
- **Confidence:** high.
- **Modality + provenance:** SEAC snowball, CEPEO + CECCE (same rep, L. Carter, both boards).
- **Already carried?** `grep -i "AFPED"` and `"parents d'enfants dyslexiques"` — no hits. New.

### RESO (Regroupement des parents et amis des enfants sourds et malentendants franco-ontariens)
- **What it is:** support/education organisation for parents/friends of deaf/hard-of-hearing
  Franco-Ontarian children; runs LSQ (Quebec Sign Language) courses for families and
  professionals.
- **Who runs it:** RESO itself, based in Ottawa.
- **Which municipality/municipalities:** Ottawa — offices at the Consortium Centre
  Jules-Léger, 281 Lanark St.
- **Catchment:** Franco-Ontarian families, Ottawa-based.
- **Disability hook:** explicit — deaf/hard-of-hearing children.
- **Ages:** children (family-support framing).
- **Cost / value:** not itemised.
- **How to apply:** contact info below.
- **URLs:** `https://resosurdite.com/qui-nous-sommes.html` — LOADED-OK (200).
- **Contact:** 613-722-3336, Consortium Centre Jules-Léger, 281 Lanark St, Ottawa.
- **Currency evidence:** most recent annual report cited as 2024–2025.
- **Confidence:** high — named on both CEPEO's CCES minutes (rep C. Jacques Lafrance) and
  CECCE's page (rep D. Hammoud), Ottawa address confirmed.
- **Modality + provenance:** SEAC snowball, CEPEO + CECCE.
- **Already carried?** `grep -i "RESO"` and the full name — no hits (RESO alone is too short
  to grep reliably; the sub-agent checked the full name). New.

### Community Integration through Cooperative Education (ICEC/CICE) — Collège La Cité, Ottawa
- **What it is:** a two-year college program at Collège La Cité (801 Aviation Parkway, Ottawa)
  for young people with developmental disabilities, autism, or significant learning
  challenges, preparing them for work/community life; students work alongside the college's
  disability-support-worker training (IPH) program cohort.
- **Who runs it:** Collège La Cité (a public college — an institutional provider surface per
  the brief's warning that "a college... run services" and appears in no index as a provider).
- **Which municipality/municipalities:** Ottawa (specific campus).
- **Catchment:** Ottawa/La Cité's enrolment area.
- **Disability hook:** explicit — developmental disabilities, autism, significant learning
  challenges.
- **Ages:** post-secondary transition-age (18+ / graduating high-school-age).
- **Cost / value:** not itemised by the sub-agent's pass — likely tuition/OSAP-adjacent; flag
  for Phase B.
- **How to apply:** via La Cité admissions, presumably; not detailed this pass.
- **URLs:** not independently loaded this pass; found via CEPEO's CCES minutes and CECCE's
  transition-resource page. **Flagged for a direct La Cité program-page load before shipping.**
- **Contact:** not gathered this pass.
- **Currency evidence:** a currently-seated CCES rep (J. Richer, absent that specific meeting
  but on the standing roll) — moderate currency evidence.
- **Confidence:** high on existence (the project already carries the equivalent ENGLISH-board
  program type for Barrie, `prog_georgian_college_cice`, confirming this program TYPE is
  already in-model — this is the same shape, missing only the Ottawa/francophone-college
  instance), medium on operational specifics pending a direct load.
- **Modality + provenance:** SEAC snowball, CEPEO + CECCE (as a named transition resource).
- **Already carried?** `grep -i "La Cité"`, `"ICEC"`, `"community integration through
  cooperative"` — no hits for an Ottawa row (the Barrie/Georgian College equivalent is a
  different program). New — and a genuine institutional-provider find of exactly the kind the
  brief flags as under-indexed.

### Coalition des familles francophones d'Ottawa (CFFO)
- **What it is:** francophone family coalition for people with intellectual/developmental
  disabilities, founded 2007; community-based inclusive-solutions projects.
- **Who runs it:** CFFO itself.
- **Which municipality/municipalities:** Ottawa Francophone/Francophile residents
  specifically, per its own description.
- **Catchment:** Ottawa.
- **Disability hook:** explicit — intellectual/developmental disabilities.
- **Ages:** not age-bounded in the sub-agent's pass — family coalition, presumed all ages.
- **Cost / value:** not itemised.
- **How to apply:** not detailed this pass.
- **URLs:** `cffo-ottawa.org` — a recent grant-news post was found (not independently timestamped
  in the report). Flagged for a direct load before shipping.
- **Contact:** 1449 York Mills Dr, Ottawa K4A 2N7; registered charity 84088 5438 RR 0001.
- **Currency evidence:** a recent grant-news post referenced, not independently dated in the
  handoff — flagged for Phase B.
- **Confidence:** medium-high — charity number and address are concrete, but the sub-agent's
  own site load was not fully documented (URL load status not given for cffo-ottawa.org
  itself).
- **Modality + provenance:** SEAC snowball — named as a transition resource on CECCE's page.
- **Already carried?** `grep -i "coalition des familles francophones"` — no hits. New.

### VOICE for Hearing Impaired Children (VOICE for Deaf and Hard of Hearing Children) — Ottawa Chapter
- **What it is:** parent/professional organisation for children who are deaf/hard of hearing —
  parent support, public education, advocacy, and auditory-verbal therapy.
- **Who runs it:** VOICE, a provincial charity headquartered in Oakville, ON, with a named
  Ottawa Chapter — in scope per the brief's "regional body based elsewhere whose catchment
  includes this area" rule.
- **Which municipality/municipalities:** Ottawa (confirmed as its own listed chapter/area
  served).
- **Catchment:** the Champlain Healthline record states area served explicitly as "Ottawa
  (City of)."
- **Disability hook:** explicit — children who are deaf/hard of hearing.
- **Ages:** children.
- **Cost / value:** not itemised.
- **How to apply:** HQ contact (no distinct Ottawa phone found).
- **URLs:** `champlainhealthline.ca/displayservice.aspx?id=211409` — LOADED-OK (200), last
  updated 2025-10-09.
- **Contact:** 416-880-7162, admin@voicefordeafkids.com (HQ number; **no Ottawa-specific
  contact surfaced** — a genuine phone-verification gap, flagged for Phase B rather than
  invented).
- **Currency evidence:** healthline record dated 2025-10-09, about 10 months before this pass.
- **Confidence:** medium-high — org and Ottawa-specific catchment both independently confirmed
  on a dated registry, but the contact-info test is only partially met (HQ number only).
- **Modality + provenance:** SEAC snowball, OCDSB Policy P.019.GOV §4.2(g).
- **Already carried?** `grep -i "VOICE for.*hearing\|VOICE for.*deaf"` — no hits. New.

### Weaker leads from the SEAC sweep — flagged, not cleared

- **FASD ONE (Fetal Alcohol Spectrum Disorder Ontario Network of Expertise)** — real, current
  (OCDSB §4.2(d)), but its own catchment is **province-wide**, not Ottawa-specific — likely
  routing-knowledge rather than a new local row, same shape as other provincial bodies in this
  file. `grep -i "FASD"` — no matching standalone-org row. LEAD.
- **Ontario Parents of Visually Impaired Children (OPVIC, formerly VIEWS)** — real, current
  (OCDSB §4.2(i)), province-wide catchment by its own description. `grep` — no hits. LEAD.
- **Inclusion Action in Ontario (IAO)** — OCDSB SEAC member (§4.2(f)); per the project's own
  prior finding on the York-region SEAC (`loc_ycdsb_seac`'s notes), this organisation's HQ is
  in Norfolk County — an out-of-region headquarters. The sub-agent did not re-verify this
  independently this session (name-matched to the prior finding only). `grep -i "inclusion
  action"` — no hits beyond the YCDSB SEAC row itself. **Likely OUT on catchment grounds, not
  re-confirmed — flagged for a fresh check rather than assumed.**
- **ABLE2 (formerly Citizen Advocacy Ottawa)** — independently corroborated by this sub-agent
  (named as a transition resource on CECCE's page) — see the full block already written above
  under Candidates; this is convergent evidence, not a new find.
- **Le P'tit Bonheur (Loisirs inclusifs)** — a City of Ottawa Inclusive Recreation day program
  for adults with developmental/cognitive disabilities at the Richelieu-Vanier Community
  Centre. **This is a municipal PROGRAM, not an independent organisation** (contact is
  loisirsinclusifs@ottawa.ca) — flag for the verifier to route as a City-of-Ottawa recreation
  program row rather than a local_resources org row. `grep` — no hits. Confidence high on
  existence, needs the right table.

### Rejected on the record (so they are not re-found and mis-shipped)
- **Association for Bright Children (ABC), Ottawa Region Chapter** — SEAC member at both
  OCDSB and OCSB, but per the project's own prior York-region finding this is a **giftedness**
  body, not disability. REJECT.
- **Easter Seals Ontario / "Association Timbre de Pâques Ontario"** — named on OCDSB's and
  CECCE's rosters, but **already carried** as the provincial program `prog_easterseals_on_
  equipment` (confirmed by my own grep this pass). Not a new find — the SEAC seat merely
  corroborates it is a real, recognised body locally.
- **Autism Ontario — Ottawa Chapter** — already discussed above as a weak lead (stale
  2018–2019 leadership page); the sub-agent independently confirms no distinct Ottawa-chapter
  phone/address surfaced beyond the existing provincial `loc_autism_ontario` row. Convergent
  weak evidence, still a LEAD only.

### Board-by-board method notes
- **OCDSB** — resolved via its own governance policy PDF, Policy P.019.GOV "Special Education
  Advisory Committee" (rev. 25 April 2023), reached by `curl` after WebFetch 403'd the same
  URL — a genuine trap-5 case where the raw fetcher succeeded and the AI-mediated one didn't.
- **CEPEO** — resolved via a dated primary-source PDF, the 7 April 2026 CCES minutes, reached
  through a Google Drive redirect and parsed with the Read tool (WebFetch could not parse the
  binary) — the single richest, most current source of the whole sweep.
- **CECCE** — the canonical search-indexed SEAC URL 404'd; substituted
  `ecolecatholique.ca/education-specialisee`, which combined the roster AND named transition
  resources (ABLE2, CFFO, Le P'tit Bonheur) on one page — the Catholic-board transition-guide
  pattern the task brief specifically flagged, confirmed again here.
- **OCSB — genuine gap, not a skipped check.** No fetchable roster page or transition guide was
  found despite four separate search attempts; the sub-agent explicitly reports "I ran out of
  useful search results" for a complete, primary-sourced OCSB roster. Only DSANCR, Autism
  Ontario, and ABC were corroborated via repeated WebSearch snippets (not a primary document).
  **This is an incomplete board — Phase B should try OCSB's board-meeting eSCRIBE portal
  directly (which 000'd/403'd for both curl and WebFetch this pass) or phone the board office.**

## Sub-agent 2 findings — francophone hub + CHRC network + Snow Go agencies' other programs

Sub-agent 2 (claude-sonnet-5, one level deep, ~39 tool calls, ~454s) covered two workstreams:
the francophone hub, and the CHRC network / Snow Go agencies' own programs beyond snow
clearing. **Note the convergence**: this sub-agent independently found **Coalition des
familles francophones d'Ottawa (CFFO)** — the same organisation Sub-agent 1 found via CECCE's
transition-resource page. Two independent modality walks (a schoolboard SEAC page and a
francophone-hub search) landing on the same org is a strong corroboration signal; the CFFO
block above already carries the merged detail (address, charity number, mission quote from
this sub-agent: "Regrouper, informer et représenter les familles francophones d'Ottawa de
personnes avec déficience intellectuelle ou handicap de développement," plus programs —
cooking classes, Saturday outings, "Karumba" dance sessions via MIFO registration, and a
housing-transition project "Passage vers mon propre toit").

### Montfort Renaissance – Centre de services Guigues (the Snow Go seed, other programs)
- **What it is:** beyond Snow Go, runs a day/social-recreational program delivered in French
  for "Ottawa region seniors and adults living with a disability" (per third-party
  aggregators — 211 Ontario, lignesantechamplain.ca, coaottawa.ca; **the org's own page was
  fetched but returned only thin navigation content**, so this eligibility phrase is NOT yet
  independently quoted from a first-party source).
- **Who runs it:** Montfort Renaissance.
- **Which municipality/municipalities:** Ottawa (francophone city-wide, consistent with its
  Snow Go role already documented in Phase A).
- **Catchment:** Ottawa region, francophone.
- **Disability hook:** "adults living with a disability" per third-party sources only — not
  yet first-party-confirmed.
- **Ages:** adults + seniors (bundled, not disability-specific age floor stated).
- **URLs:** `montfortrenaissance.ca/en/programs-and-services/services-for-seniors/centre-de-
  service-guigues/` — LOADED-OK (200) but thin content. `montfortrenaissance.ca/en/partners-
  and-resources/` — LOADED-OK (200); partner list is hospitals/mental-health/addictions/
  seniors orgs, no new disability-specific leads.
- **Contact:** 613-241-1266.
- **Currency evidence:** not established this pass.
- **Confidence:** medium — real program, eligibility language not yet first-party-confirmed.
  **LEAD pending a direct re-read of the Guigues page for the exact eligibility quote.**
- **Already carried?** `grep -i "montfort"` — no hits. New (pending).

### CHRC / Snow Go "seniors + adults with a physical disability" bundle — a recurring pattern, not six one-offs
The sub-agent's most important structural finding: **six different community agencies run a
near-identical bundle** (Meals on Wheels, transportation, respite, telephone assurance, home
maintenance/snow clearing) gated on "seniors OR adults with a physical disability" — i.e. a
genuine disability-eligibility path exists alongside the seniors one, distinct at the
eligibility-sentence level even where the marketing bundles them together. Per the brief's
37%-measurement warning (real disability hooks live in eligibility prose the org's own
name/branding doesn't surface), **these are in-scope on the adults-with-a-disability arm**,
with the important caveat that any DEMENTIA-SPECIFIC sub-program within the same bundle (see
WOCRC and Glebe Centre below) is a different, cognitively-gated stream and should NOT be
folded into a general physical-disability program.

1. **South-East Ottawa CHC (SEOCHC) — Community Support Services bundle (incl. LunchAbility)**
   - **Disability hook, quoted first-party from seochc.on.ca:** "Seniors aged 60+ or **adults
     aged 18+ with a physical disability** who are living at home."
   - **What it is:** housekeeping, home maintenance, respite care, caregiver support,
     LunchAbility (recreational/social outings specifically for adults with a physical
     disability), medical transportation, grocery support, friendly visiting & handy helpers.
   - **Catchment:** South-East Ottawa.
   - **Apply:** via Access CSS, **1-844-726-5115 / 613-737-5115**, office@seochc.on.ca.
   - **Contact/address:** 1355 Bank St Suite 600, Ottawa.
   - **URL:** `seochc.on.ca/programs-and-services/community-services/community-support-
     services/` — LOADED-OK (200), full text retrieved, quote independently confirmed.
   - **Confidence:** high — every one of the six tests is cleared on a first-party page.
   - **Already carried?** `grep -i "south-east ottawa\|SEOCHC"` — no hits. New. **This is also
     one of Ottawa's nine Snow Go agencies from Phase A** — confirms the brief's framing that
     each Snow Go agency "almost certainly runs other programmes."

2. **Western Ottawa Community Resource Centre (WOCRC) — physical-disability bundle**
   - **Disability hook, quoted first-party from wocrc.ca:** Meals on Wheels "whether you're a
     senior or an adult living with a physical disability"; Transportation "for seniors and
     adults living with physical disabilities"; Telephone Assurance "especially for seniors
     and adults living with physical disabilities"; Snow Go Assist "low-income seniors and
     adults with physical disabilities"; West Carleton Community Support Services "Older
     adults (55+) and adults with disabilities" (specific postal codes).
   - **⚠ Distinct, EXCLUDE-flagged sub-program:** WOCRC's Adult Day Program itself is
     dementia-gated ("confirmed diagnosis of dementia," referred via Ontario Health atHome) —
     a cognitive/complex-care stream, not the general disability-eligibility bundle above.
     Flag as borderline/likely out of core scope, separate from the rest of the bundle.
   - **Catchment:** Kanata, West Carleton, Nepean/Barrhaven (western Ottawa) — matches its
     Phase A Snow Go zone.
   - **URLs:** `wocrc.ca/programs-and-services/` — LOADED-OK (200). `wocrc.ca/program/adult-
     day-program/` — LOADED-OK (200). `wocrc.ca/fr/partenaires-communautaires/` — 404 (stale
     search-indexed URL, no working replacement found).
   - **Confidence:** high on the bundle, medium on exact eligibility floors per sub-service.
   - **Already carried?** `grep -i "WOCRC\|western ottawa"` — no hits. New.

3. **Rural Ottawa South Support Services (ROSSS)**
   - **Disability hook (from a WebSearch summary of rosss.ca, NOT yet first-party re-quoted):**
     "individuals must be 55 years of age or older **or have a government recognition of a
     disability**."
   - **What it is:** Meals on Wheels, transportation, home/personal support, social programs,
     caregiver support — same bundle shape.
   - **Catchment:** rural Ottawa South (Manotick area) — matches its Phase A Snow Go zone.
   - **Contact:** 613-692-4697, info@rosss.ca, 1096 Bridge St, Manotick.
   - **URLs:** `rosss.ca` — **NOT independently fetched this pass**, WebSearch summary only.
     **Flagged for a direct load before shipping.**
   - **Confidence:** medium-high — strong hook language, source not yet first-party-confirmed.
   - **Already carried?** `grep -i "ROSSS\|rural ottawa south"` — no hits. New (pending).

4. **The Good Companions — Adult Day Program**
   - **Disability hook (WebSearch summary, not yet first-party-quoted):** "adults 55 years and
     up and **adults with physical disabilities**, or people with early to mid-stage dementia
     or Alzheimer's disease" — capacity 15/day, M–F 9:30am–2:30pm.
   - **Contact:** Penny Bodnoff, pbodnoff@thegoodcompanions.ca, 613-236-0428 ext 2200; 670
     Albert St, Ottawa.
   - **URLs:** `thegoodcompanions.ca/programs-services/adult-day-program/` — **NOT
     independently fetched this pass**. **Flagged for a direct load before shipping.**
   - **Confidence:** medium-high. This program also mixes a dementia-gated stream into the
     same listing — same caveat as WOCRC.
   - **Already carried?** `grep -i "good companions"` — no hits. New (pending).

5. **Eastern Ottawa Resource Centre (EORC) — Seniors and Adults with Physical Disabilities Support Services**
   - **Disability hook:** "older adults and adults with a physical disability" — though one of
     two EORC pages gave an inconsistent framing ("Adults 55+ and caregivers"), unresolved.
   - **Catchment:** Ottawa's east end (Gloucester/Orléans) — matches its Phase A Snow Go zone.
   - **Contact:** 613-741-6025 ext 300, css@eorc-creo.ca.
   - **URLs:** `eorc-creo.ca/portfolio-items/services-for-seniors-adults-with-a-physical-
     disability/` — LOADED-OK (200). `eorc-creo.ca/programs/seniors-and-adults-with-physical-
     disabilities-support-services/` — LOADED-OK (200), but **the two pages disagree on the
     exact eligibility framing** — needs reconciling before shipping.
   - **Confidence:** medium.
   - **Already carried?** `grep -i "EORC\|eastern ottawa resource"` — no hits. New (pending
     the eligibility-language reconciliation).

6. **Ottawa West Community Support (OWCS) — Adult Day Program + bundle**
   - **Hook:** site tagline "seniors and disabled adults in our community"; bundle includes
     Adult Day Program, Personal Support & Respite, Foot Care, Homemaking, Home Maintenance,
     Luncheon Program, Transportation, Assisted Living, Friendly Visiting, Telephone
     Assurance.
   - **Catchment:** West End Ottawa — matches its Phase A Snow Go zone.
   - **Contact:** 613-728-6016, info@owcs.ca, 1137 Wellington St W.
   - **URLs:** `owcs.ca/` — LOADED-OK (200), program list only, no eligibility detail.
     `owcs.ca/services/adult-day-program` — **504 gateway timeout, twice** (WebFetch + curl).
     **Flagged: needs a browser-rendered retry (Chrome MCP) before the exact eligibility text
     can be confirmed.**
   - **Confidence:** medium — org and program existence confirmed, exact disability-only
     eligibility text not yet confirmed.
   - **Already carried?** `grep -i "OWCS\|ottawa west community"` — no hits. New (pending).

7. **The Glebe Centre — Community Support Services + Dementia Adult Day Program**
   - **Hook:** Community Support Services staff "arrange... services... for older adults and
     adults with disabilities" (housekeeping, respite, meals, companionship, snow removal).
     The Dementia Adult Day Program itself is dementia-gated (early-mid stage) — same
     borderline exclusion note as WOCRC.
   - **Referral:** Ontario Health at Home – Champlain, 613-741-5525.
   - **URLs:** `glebecentre.ca` — **NOT independently fetched this pass**, WebSearch summary
     only. **Flagged for a direct load before shipping.**
   - **Confidence:** medium.
   - **Already carried?** `grep -i "glebe centre"` — no hits. New (pending).

### CHRCs checked with no disability-specific program found (verified per-org, not a blanket absence)
Carlington CHC (has an Assertive Community Treatment Team, but that is a severe-mental-illness
stream, not general disability), Pinecrest-Queensway CHC (an ODEN — Ontario Disability
Employment Network — member organisation, but no dedicated on-site disability program
surfaced), Somerset West CHC, Centretown CHC — all fetched directly (200), programming reviewed
is early-years/harm-reduction/2SLGBTQIA+/diabetes/seniors-social, no distinct disability-hooked
program found on any of the four. **Grain: each org's own listed program pages as of this
pass** — not a claim that no disability program exists anywhere in these centres' full service
catalogue.

### Blocked / unresolved (genuinely incomplete, not a verified absence)
- **Sandy Hill CHC** — homepage 200 but only 2,154 bytes (JS-shell), `/community-supports`
  404s. Not resolved.
- **Orléans-Cumberland CRC** — `crcoc.ca/en/programs-services/` 404s; `crcoc.ca/en/` loads
  (200, 25KB) but is JS/WordPress boilerplate, no usable text extracted. Not resolved.
- **Rideau-Rockcliffe CRC** — fetched directly (200), programming is crisis
  intervention/tax-clinic/kids-youth/food-security/seniors-social — no disability program
  found, but note below.
- **Overbrook-Forbes CRC ("OFCRC")** — **`ofcrc.org` does not resolve at all (DNS failure)**.
  No independent current website found (only stale directory listings). Rideau-Rockcliffe
  CRC's own page does not mention an Overbrook-Forbes merger, though third-party listings
  describe RRCRC as now serving the Overbrook/Forbes/Carson's/Lindenlea catchment. **Genuine
  gap, not resolved this pass — flag to the owner rather than treating as settled either way**
  (neither "OFCRC still exists" nor "OFCRC merged into RRCRC" is independently confirmed).
- The sub-agent explicitly notes it did **not** try `r.jina.ai` as a fallback on these blocks,
  citing time triage (most were DNS failures or JS-shells where a proxy likely wouldn't help) —
  flagged as "incomplete, not exhausted," per its own honest accounting.

### Bonus find — Vanier Community Service Centre (CSC Vanier), legal-services angle
Offers French-language legal services covering **ODSP, Ontario Works, and CPP-Disability
appeals** for low-income francophones — a disability-adjacent legal-aid hook distinct from a
direct program/fund. `cscvanier.com/en/legal-services/` 404'd on direct fetch; description is
from a WebSearch summary only. Contact 613-744-2892, 290 Dupuis St. **LEAD — needs a direct
browse before shipping.** `grep -i "vanier"` — no hits.

### Out of scope, tripped over (per the brief's one-line rule)
- **ACFO Ottawa** (Association des communautés francophones d'Ottawa) — general
  Franco-Ottawa advocacy/cultural body; flagship project is bilingualism funding for
  organisations, not a disability service. No disability program found despite a direct
  search — a genuine, if narrow-grain, absence (grain: ACFO's own current project list).
- **CECCE's "Accompagnement/Accueil et accompagnement" pages** — newcomer/settlement
  integration (ALF, PANA programs), not disability. Its "Éducation spécialisée" page is
  in-school special-education service delivery, not a community-facing local resource, and is
  separately covered by Sub-agent 1's SEAC/transition-resource work above.
- **MIFO (Mouvement d'implication francophone d'Orléans)** — general francophone arts/culture
  centre; has a standard AODA accessibility policy but no disability-specific program.

### Sub-agent 2's own structural observation
"Six programs... share a nearly identical shape: a City-funded/CHRC-delivered 'seniors +
adults with a [physical] disability' community-support bundle... likely worth modelling as one
recurring program pattern across catchments rather than six one-offs." Passed through
unedited — a genuine cross-cutting design question for whoever ships this data, beyond this
finder's scope to resolve.
