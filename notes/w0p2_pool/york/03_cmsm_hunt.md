# York — FINDER 03 (CMSM / regional social services) — HUNT RECORD
Run 2026-08-19. Ran ~55 minutes of wall clock across two sittings (the first was killed by an API session
limit right after the file stubs were written; nothing but the stubs survived, so the sweep below is the
second sitting). **Files were written incrementally throughout, per brief v1.13.**

## 1. ACCESS-METHOD PROBE (done FIRST, as the task required)
- `curl -sSL https://www.york.ca/` → **HTTP 200**. **york.ca does NOT block plain curl.** No Cloudflare
  challenge on HTML. WebFetch was therefore never needed for york.ca and **`r.jina.ai` was never used** —
  recorded because a later finder should not waste calls re-testing this.
- `curl https://www.york.ca/sitemap.xml` → **200**, a Drupal `simple_sitemap` INDEX with two children
  (`?page=1`, `?page=2`), index lastmod `2026-08-19T10:00:11-04:00`.
- Both children downloaded (654KB + 401KB) → **3,292 unique URLs**. **This is a full site enumeration and is
  strictly stronger than the A–Z page** — but see §3, the A–Z page was still worth reading because it is a
  STALE legacy index and therefore names programs under their OLD names.
- ⚠ **The sitemap carries NO per-URL `<lastmod>`** — 0 of 3,292. And **york.ca HTML pages publish no visible
  "Date Modified" stamp** (grepped five key pages for `date modified|last updated|dateModified`: zero hits).
  **Currency evidence on york.ca therefore has to come from (a) content that is itself dated, or (b) the
  HTTP `last-modified` header on `/media/<id>/download` files, which IS present and IS reliable.** That header
  is how the December 2025 dental handbook and the March 2025 social-work brochure were dated. Record this in
  the runbook — it is the difference between "the page exists" and "the program runs".
- Method used throughout: `curl` → strip to `<main>` → convert to text with hrefs preserved (local script), so
  accordion content that is present in the DOM but visually collapsed still comes through. This recovered
  everything except one genuinely JS-only view (§2).

## 2. THE ONE GENUINELY JS-ONLY SURFACE, AND HOW IT WAS BEATEN
`https://www.york.ca/support/childrens-services/early-years-support-services-registry` renders **zero records**
in the HTML — a heading, a filter widget, two empty `views-row` shells. **A fetch-only agent reads this page as
empty and would record "York publishes no early-years service index".** That would be false: it holds **51 records**.

Method (worth adding to the runbook verbatim):
1. `curl` the page, grep the inline `drupalSettings` JSON for `view_name`, `view_display_id`, `view_path`, `view_dom_id`.
   Here: `early_years_support_services_registry` / `block_1` / `/node/58081` / a 64-char dom id.
2. POST those fields to `https://www.york.ca/views/ajax` with header `X-Requested-With: XMLHttpRequest`.
3. ⚠ **The `page` parameter MUST go in the URL QUERY STRING (`/views/ajax?page=3`). Putting it in the POST body
   is silently ignored and every request returns page 0** — which reads as "the index only has 5 entries".
   This is a silent-failure bug of exactly the class the brief warns about. 11 pages × 5 = 51 recovered.
No browser and no login required.

## 3. THE A–Z SWEEP — and why it mattered even though the sitemap was complete
`https://www.york.ca/a-z-services` — **LOADED-OK (526KB) but the list is NOT in the DOM**: it is built at runtime
from inline JS arrays (`abstractArrayA…Z`, populated from `abstractString` / `fileLink` variable assignments).
Extracted 96 entries by regexing those two variables out of the raw HTML.

⚠ **The A–Z is STALE — every internal link is a dead legacy WCM path (`?1dmy&urile=wcm:path:/yr_content/…`).**
That is exactly why it was valuable: **it preserves the OLD program names.** Three things came only from here:
1. ⭐ **"Housing with Supports"** → the `residential_care_subsidy` cell. The live slug is `/support/housing/housing-supports`
   (the legacy `/support/housing/housing-with-supports` → **404**). **No keyword sweep of the sitemap for
   `domicil|residential-care|rest-home|per-diem|hostel` returns anything** — I ran it, zero usable hits.
2. **"Funding for Non-Profits" → `communityinvestmentfund`** → the Community Investment Fund grant list, which lives
   under `/business/` and which no `/support/`-shaped or disability-shaped crawl reaches.
3. **"Adult Day Programs" · "Short Stay Respite Program" · "Convalescent Care Program"** → all filed under
   `/health/seniors-services/`, all stated as **18+**.
**Conclusion for the runbook: on a Drupal-relaunched municipal site, read the legacy A–Z for NAMES, then re-resolve
each name against the live sitemap. The A–Z's links are worthless; its vocabulary is not.**

## 4. EVERY SOURCE LOADED (all `https://www.york.ca` unless noted)
**HTML, all HTTP 200 / LOADED-OK:** `/` · `/sitemap.xml` · `/sitemap.xml?page=1` · `/sitemap.xml?page=2` ·
`/a-z-services` (JS-array extraction) · `/health/dental` · `/health/dental/dental-care-clinics-children` ·
`/health/dental/information-dental-and-other-health-professionals-and-educators` ·
`/support/childrens-services/children-special-needs` · `/support/childrens-services/early-years-support-services-registry`
(JS-only, beaten via views/ajax) · `/support/financial-assistance/child-care-fee-subsidy` ·
`/health/seniors-services/support-services-seniors-and-housing-residents` · `/support/street-outreach` ·
`/support/housing/housing-supports` · `/business/assistance-non-profits/community-investment-fund` ·
`/business/assistance-non-profits` · `/health/seniors-services/adult-day-programs` ·
`/health/seniors-services/long-term-care-homes` · `https://www.york.ca/views/ajax?page=0…10` (11 POSTs).

**PDFs — all fetched with curl to disk and extracted locally with `pypdf`; every one carries a usable
`last-modified` header and a `content-disposition` filename:**
| URL | filename | last-modified | pages |
|---|---|---|---|
| `/media/83246/download?attachment` | `CHS-SS-SD-York-Region-Dental-Handbook-December-2025.pdf` | **2025-12-03** | 15 |
| `/media/101391/download?attachment` | `CISS-Form_0.pdf` (form 23-2056) | 2023-09-27 | 6 |
| `/media/121771/download?attachment` | `CHS-HS-BRO-Social-Work-Program-for-Housing-York-Inc-Residents.pdf` | **2025-03-03** | — |
| `/media/121776/download?attachment` | `CHS-HS-BRO-Family-Support-Worker.pdf` | 2024-10-18 | — |
| `/media/104416/download?attachment` | `CISS-Brochure-DIGITAL_0.pdf` | **2025-01-08** | — |
| `/media/107191/download?attachment` | `Lodging-Bylaw.pdf` (Bylaw 2014-71) | 2022-07-07 | 21 |
⚠ Three of those report "0 pages" to `pypdf`'s page count but extract text fine — do not read a 0-page report as an
empty PDF.

**Probed and NOT 200:** `/support/housing/housing-with-supports` → **404** (the A–Z's legacy label; the live page is
`/support/housing/housing-supports`).

**Sitemap keyword sweeps run (and their results):**
- `disab|accessib|special-need|domicil|rest-home|residential-care|grant|discretion|dental|respite|autis|mental-health|adult-day|renovat|rent-bank|eviction|cohb|caregiv` → the useful hits were the 7 `/health/dental/*` pages,
  4 dental-clinic facility records, `/support/childrens-services/children-special-needs`, 3 accessible-unit resource
  forms, and 25 Accessibility Advisory Committee agenda pages.
- `domicil` → **0 hits.** `residential-care` → **0 hits.** `rest-home` → **0 hits.** `discretion` → **0 hits.**
  **None of these absences means the thing is absent** — Housing with Supports exists and is filed as `housing-supports`.
  Recorded as a warning: **a sitemap keyword sweep is a weak absence test for a program filed under a euphemism.**

**WebSearch: I ran ZERO web searches.** Everything came from direct URL probing, sitemap enumeration and the
views/ajax endpoint. **I did NOT run out of the search budget — I never touched it.** My two sub-agents did use
search; their counts are below. (Stating this explicitly per the brief: a truncated sweep must be distinguishable
from a converged one. **This sweep converged on york.ca and was not truncated by any budget.**)

## 5. VERIFIED ABSENCES AND NON-ABSENCES, WITH METHOD
- ✅ **`residential_care_subsidy` — NOT an absence. PROGRAM FOUND: "Housing with Supports" (formerly domiciliary
  hostels).** Method: legacy A–Z name → 404 on legacy slug → live slug → full eligibility prose + 21 licensed homes +
  the governing Lodging Bylaw 2014-71 PDF. **Corroborated independently by sub-agent B** working from the housing hub's
  raw-HTML accordion. Two independent paths, same program. **The Peel "Housing With Supports" naming lead is what made
  this findable and it should be promoted to a standing cross-area fact.**
- ✅ **`public_health_dental` — NOT an absence, and it is filled by TWO DIFFERENT SHAPES.** See §6 — this is the
  disposition question the orchestrator asked me to settle and I have settled it.
- ⚠ **NOT ESTABLISHED — a fifth dental clinic.** `/health/dental/dental-care-clinics-children` says *"one of our five
  dental clinics"* in prose but lists **four** locations, its own map widget is labelled "4", and the site facility
  directory holds exactly four (`{markham,newmarket,richmond-hill,vaughan}-dental-clinic`). **I could not settle whether
  a fifth (Georgina?) clinic exists.** Method exhausted: page prose, page map widget, sitemap facility enumeration.
  **This needs a phone call — 1-877-464-9675 ext. 74388. Logged to the phone ledger.**
- ⚠ **NOT ESTABLISHED — the Housing with Supports per diem / personal-needs allowance.** No dollar figure anywhere.
  Sub-agent B additionally checked the 21-page bylaw, the 32-page 10-Year Plan, the June 2024 Housing Solutions Progress
  Report, a March 2020 COHB report, a Dec 2025 H&H Committee memo and two eScribe searches — **zero hits.** Genuinely
  unpublished, not missed. **Phone.**
- ⚠ **NOT ESTABLISHED — the Adult Day Programs daily fee.** Page says *"Each program has a daily fee for service.
  Subsidies are available"* with no figure. **Phone: Christina Burns, 1-877-464-9675 ext. 76079.**
- ⚠ **CONTRADICTION, NOT RESOLVED — Family Support Worker catchment.** The web page says *"live in community housing
  across York Region"*; the Region's own intake form (23-2056) says only *"Live in York Region"* plus *"Not receive
  Ontario Works"*. **Two Region sources disagree and the difference decides who can use it. Phone.**
- ⚠ **DISPUTED COUNT — Housing with Supports homes.** I counted **21** distinct `Telephone:` values on the live page,
  programmatically. Sub-agent B reports **24**. Not reconciled; flagged rather than asserted.
- ✅ **`oh_athome_branch` — york.ca DOES state it** (Central Ontario Health atHome, `ontariohealthathome.ca`,
  1-888-470-2222 and 310-2222). But **the Region's own Early Years registry is stale on the same fact** and still names
  the dissolved *"Central Local Health Integration Network (LHIN)"*. Handed to finder 04 with the instruction to cite the
  LTC/Adult-Day pages, not the registry.
- **OUT OF SCOPE, tripped over and recorded in one line each:** York Region Seniors Dental Program (65+ only) ·
  Positive Early Childhood Education (PECE) — educator training, not a family benefit · the Community Investment Fund
  application itself — agency-facing, not a family benefit · Salvation Army Housing and Shelters as listed by the Region —
  no disability hook stated.

## 6. THE DISPOSITION QUESTION THE ORCHESTRATOR ASKED ME TO SETTLE
> *"the handbook establishes a Region-administered dental BENEFIT … it does NOT establish a public-health dental CLINIC.
> Establish separately whether York Region Public Health operates actual dental clinic sites."*

**Settled: York Region operates BOTH, and they serve DIFFERENT AGES through DIFFERENT CHANNELS.**

| | Public Health dental **CLINICS** | OW Adult Dental **BENEFIT** |
|---|---|---|
| Shape | Region-staffed clinic sites | Region-funded plan at private practices |
| Ages | **17 and under only** | **18 and over** |
| Sites | 4 published: Newmarket 17150 Yonge · Richmond Hill 50 High Tech Rd · Markham 4261 Hwy 7 E · Vaughan 9060 Jane St. Mon–Fri 8:30–4:30, **by appointment only, no walk-in** | any participating dentist/denturist |
| Staff | *"dentists, registered dental hygienists and certified dental assistants"* | private practitioners billing Accerta |
| Booking | 1-877-464-9675 **ext. 74388** | Access York 1-877-464-9675 → approval letter |
| Adults 18–64? | **NO** | **YES — including non-social-assistance low-income residents** |

**So the `public_health_dental` grid cell ("Public-health dental clinic (adult and/or child)") is filled by the CLINIC
shape for CHILD only. There is no public-health dental clinic for adults in York.** Adults 18–64 are served, but by a
*benefit*, not a clinic — and the two need to be separate rows or a York adult will be told to go to a clinic that will
not see them. **CDCP answer:** York does not defer to CDCP. It is *"always the secondary payor to the CDCP"*, tops up
CDCP on codes York covers, and separately covers *"Low income residents not receiving social assistance who are
**ineligible or waiting to be deemed eligible for CDCP**"*.

## 7. SUB-AGENTS (2, one level deep, model NAMED "opus", neither spawned any of its own)
### Sub-agent A — "York OW discretionary + mandatory health benefits" → `york/03_sub_ow_benefits.md`
- **Asked for:** York's own discretionary-benefits schedule with item-level caps; the eligibility GATE sentence
  (open vs Toronto's closed door); and the MANDATORY-vs-DISCRETIONARY split with the method that established it.
- **Came back:** ⭐ **York's door is OPEN, not closed like Toronto's.** No York equivalent of Toronto's *"can only be
  granted to persons in receipt of OW or ODSP"* exists; York publishes no gate sentence at all on its OW pages, and the
  two it does publish both admit non-recipients — the dental one (which I found independently) and the **Funerals
  Handbook, May 2025**: *"…as well as for deceased York Region residents who do not have enough money in their estate to
  cover funeral expenses and are determined eligible for assistance."* Caps recovered: **Vision Care Fee Schedule**
  (frame $42.20, case $2.00, SV CR39 $68.50 … PALs 1.67 $461.00; new lenses+frames every 3 years, children on any
  prescription change, adults need a defined "significant change"); **Funerals** Basic $1,770 / Traditional $4,270 /
  Burial $1,300 / Cremation $620, $1.20/km over 40km, $100 clergy, $30 BAO — with the trap that **York pays nothing if a
  contract is signed before approval**; **Housing Stability Program** OW/ODSP-only, once per two years, **1-888-256-1112**.
  **Mandatory-vs-discretionary established two ways** — York's own appeals page verbatim (*"You cannot appeal an
  eligibility decision for a benefit that is discretionary"*) and OW Policy Directive 7.1. **MANDATORY/appealable:** Guide
  Dog Benefit, medical transportation ≥$15/mo, diabetic supplies, surgical supplies and dressings, drug coverage,
  children's vision + routine eye exams, assistive-device contribution — **and York publishes no local figures for any of
  them.** **DISCRETIONARY/not appealable:** adult dental and dentures, adult vision, prosthetics/orthotics, funerals
  (York labels it *"a discretionary or non-sharable benefit"*), employment-related expenses, moving costs.
  **Absence result:** York publishes **no consolidated discretionary-benefits schedule**, unlike peer CMSMs; established
  by the 3,292-URL sitemap sweep (`discretion` = 0), all nine `/support/ontario-works/` pages loaded AND raw-HTML grepped
  for hidden accordion prose, York's OW Resources library (exactly three documents), on-site Solr search, and three
  eScribe council PDFs extracted. Two cautions it logged: the `?search_api_fulltext=` form is inert and returns "Enter a
  search query" — **never record an absence off it**; and a WebSearch summary surfaced **Toronto's** closed-door sentence
  during a **York** query — a cross-area contamination trap.
- **Tool calls it reported: 42.**

### Sub-agent B — "York housing stack + residential_care_subsidy" → `york/03_sub_housing.md`
- **Asked for:** the `residential_care_subsidy` cell via the Peel "Housing With Supports" lead; Housing York Inc. and the
  accessible-unit route; the RGI waitlist's priority categories; COHB local admin; rent bank / eviction prevention; and
  corrections to the four York housing rows we already carry.
- **Came back:** ⭐ **`residential_care_subsidy` = PROGRAM (Housing with Supports)** — independently confirming my own
  find by a different route, plus **Lodging Bylaw 2014-71**, 650+ licensed beds and ~400 funded residents from the 2014
  10-Year Plan, a Quality of Life program and a Regionally-funded clothing allowance. ⭐ **Homelessness Prevention
  Program — a row we half-carry:** `/rent-and-utility-assistance` runs TWO programs split by benefit status; the Housing
  Stability Program we carry is **OW/ODSP-recipients only**, and HPP serves everyone else with a published income table
  (1 person $47,952 → 7+ $126,870) and a broader benefit list. **A disabled adult on CPP-D only, or whose ODSP is
  pending, is excluded from the row we carry.** ⭐ **The accessible-unit route, three doors:** `Request for Modified
  Accessible Unit` (form 22-2077, physician-completed, *"the use of a scooter or walker does not necessarily qualify"*),
  a parallel **accessible** building-selection catalogue vs the non-accessible one under a one-offer-only rule since
  2021-01-01, and HYI's Request for Internal Transfer + Medical Verification so a sitting tenant whose condition changes
  does not restart on the wait list. ⭐ **In-Situ Priority with a disability trigger — and york.ca contradicts itself:**
  the public FAQ says *"There are no other priority categories in York Region"* while York's own In-Situ FAQ says
  *"In-situ is a local priority category… rank higher than most other applicants"* with *"Permanent or long-term
  disability (over 2 years)"* as a qualifying circumstance plus a bridging benefit. **Decision-useful number:** COHB
  waits averaged **2.3 years vs 9.6 years** for a subsidized unit (2023 Progress Report). **Row-level corrections** are
  in `york/00_corrections_03_cmsm.md`. Its method note for the runbook: **sitemap enumeration could NOT have found
  Housing with Supports** — it was found by reading the housing hub's "Types of Housing Supports" accordion in raw HTML.
- **Tool calls it reported: 39.**

## 8. MY OWN TOOL-CALL COUNT
**~33 tool calls of my own** (3 file reads, 1 ToolSearch, 2 Agent spawns, ~27 Bash/curl/python), **plus 81 reported by
the two sub-agents = ~114 for the agent tree.** Zero WebSearch calls of my own.

## 9. HANDOFFS
- **Finder 04** (`oh_athome_branch`): the routing IS on york.ca — cite `/health/seniors-services/adult-day-programs` and
  `/long-term-care-homes` (Central Ontario Health atHome, 1-888-470-2222, 310-2222). Do NOT cite the Early Years
  registry — it is stale and still names the dissolved LHIN.
- **Finder 06** (agency snowball): 12 agencies from the Early Years registry + 18 from the Community Investment Fund
  roster, each with the Region's own one-line service description quoted. Highest value: **Mackenzie Health — Centre for
  Behaviour Health Science** (children AND adults, developmental disability / autism / ABI, York + Simcoe),
  **York Hills Centre for Children Youth and Families**, **VHA Home Healthcare "Rebound and Reclaim"**, **CHATS
  Hoarding/Tenancy Risk Reduction** (adults with mental illness, despite the seniors name), **Learning Disabilities
  Association of York Region**, **Krasman Centre**.
- **Toronto dossier / W1 / W2:** the "**A–Z legacy index preserves old program names**" method and the
  "**`/views/ajax?page=N` in the query string**" method both generalise to any Drupal municipal site.
- **Phone ledger:** four items appended (see `notes/phone_ledger.md`, area: york).
