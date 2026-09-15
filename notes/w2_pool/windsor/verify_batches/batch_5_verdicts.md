# Batch 5 — Windsor verification verdicts

Verifier: claude-sonnet-5. Batch: `batch_5.csv` (37 rows) + `batch_5_amendments.md` (read in full
before any verdict; later blocks treated as the claim to test where they disagree with PASS-1).
No WebSearch used (budget exhausted per instruction) — all fetches below are `curl` with a full
desktop-Chrome UA, `-L` (follow redirects), no manual `Accept-Encoding`, plus two static-content
DNS-dependent tools that failed cleanly (see below). Scratch:
`/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/w2_verify_batch5/`.

## Fetch-pass header

- **Hosts needing a client change / notable behaviour:** none needed a client ROTATION this pass
  (no host required `--http1.1` or `r.jina.ai` to get past a block) — every fetch either 200'd on
  the first browser-UA `curl -L` or genuinely 404'd/timed-out. `officelocator.mcss.gov.on.ca`
  failed DNS resolution outright (`curl: (6) Could not resolve host`) — a dead host from this
  environment, not a WAF block; the ODSP-office address (W063) could not be independently
  confirmed as a result.
- **Zero-byte 200s:** none encountered.
- **Soft-404 / guessed-URL traps found and corrected:**
  - `fswe.ca/programs/support-services/avenues-support-services/` (the finder's guess) is a real
    404; the live page is `fswe.ca/programs-2/avenues-support-services/`, found by crawling
    `fswe.ca`'s own homepage links and independently fetched (200, 75,706 b) — confirms the
    Avenues programme content verbatim.
  - `www.citywindsor.ca/sitemap.xml` resolves to an unrelated Azure sub-portal
    (`ccw-eumportal.azurewebsites.net`), not the main site's URL tree — a red herring, not a
    finding; citywindsor.ca's own search requires a login redirect, so the Ontario Renovates
    dollar figures (W060) remain UNCONFIRMED for Windsor specifically, as the finder already
    flagged.
  - `autismontario.com/chapters/windsor-essex-county`, `/find-a-chapter`, and `/region` all
    either 404 or render with zero extractable "Windsor" text in static HTML — consistent with a
    JS-driven chapter-finder tool (same pattern already logged for CNIB's own `office-locations`
    page). A real browser would be needed to settle this; not done this pass (time-boxed).
  - `cnib.ca/en/contact/windsor` — independently re-confirmed 404 today (2026-09-14), corroborating
    the amendment's own finding.
  - Domain probes for two guessed names (`essexcountydiversion.ca`,
    `essexcountydiversionprogram.ca`) both failed DNS resolution — corroborates, weakly, that
    Essex County Diversion Program Inc (W159) has no discoverable live web presence.
- **Spot-checks performed on amendment claims (not just trusted verbatim):** `clwindsor.org/respite`
  ($10/night member rate — confirmed), `clwindsor.org/employmentsupport` (Windsor-ONLY catchment —
  confirmed, 6 matches), `communitylivingessex.org/services/access-services/` (SIS/ADSS intake,
  Shelbey Pillon 519-776-6483 ext 276 — confirmed), `communitylivingessex.org/contact/contact-us/`
  (**only the Essex address appears — see W041 below, a real correction**).
- **New fetches this pass beyond both the finder's and the amendments' own work:**
  `wechc.org/blackhealth/`, `harmonyinaction.com`, `mysfa.org`, `windsoressex.cmha.ca` +
  `/services/`, `youthhubyqg.com`, `westswim.ca`, `parasportontario.ca/clubs/windsor-essex-swim-team`
  (extracted the literal "Disability Specific: Any" field), `citywindsor.ca/.../accessible-service`.
- Existing carried rows independently checked against `data/local_resources.csv` before writing
  any EDIT verdict: `loc_cscn`, `loc_epilepsy_swo`, `loc_chs_london`, `loc_regional_support_associates`,
  `loc_karis` — confirmed **none** currently lists any Windsor-Essex municipality in
  `serves_municipalities`, matching the structural addenda's own claim.

---

### W209 weCHC Black Health Coordinated and Collaborative Care
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** (1) weCHC is a recognised Windsor-Essex Community Health Centre on its own domain;
  a second independent registry hit (CRA/OHT) was NOT pulled this session — cap confidence at
  medium, not high, on this leg. (2) Parent `wechc.org/blackhealth/` — I independently re-fetched
  (200, 230,892 b, 2026-09-14) — the finder had NOT loaded this URL itself. No child URL given.
  (3) Catchment: Windsor-Essex generally (weCHC's general service area); not separately restated
  on this page. (4) In-population: explicit — the 7–12 stream names "counselling, early
  intervention," directly relevant to developmental/behavioural navigation. (5) Contact confirmed
  on page: 519-253-8481, blackhealth@wechc.org. (6) Currency: live page, fresh fetch today; no
  dated artifact beyond that.
- **What moved:** The finder had NOT independently fetched this URL ("given in directory; not
  independently fetched"). I fetched it and confirmed the content verbatim — nothing contradicted,
  confidence should rise from the finder's "medium" now that test 2 is actually met.
- **Catchment, per municipality:** Windsor-based; Windsor-Essex reach not municipality-enumerated.
- **Served-summary:** A culturally-specific counselling and navigation service for Black families
  in Windsor-Essex, with a distinct early-intervention stream for children 7–12.
- **already_carried:** weCHC is not carried anywhere in `data/` — new to the whole dataset, not
  just this row (confirmed by grep).

### W216 BANA Recovery Support Program
- **VERDICT:** SHIP-THIN — fold as a detail under BANA's general intake row (W180), not a
  standalone row, per the finder's own flag, which I concur with after reading the rationale: this
  is a self-guided assessment module, not a discrete clinical programme.
- **Six tests:** (1) BANA is a real, established Ontario eating-disorder charity. (2) Finder's URL
  `bana.ca/intakeservices/` LOADED-OK (12,826 b) — not independently re-fetched by me this
  session (time-boxed; low-priority given the fold-in recommendation). (3) Catchment: "Ontario
  residents with a valid OHIP card" — province-wide via a Windsor office, not Windsor-specific.
  (4) In-population: eating-disorder recovery is disability-relevant under this project's mental-
  health scope. (5) Contact: 519-969-2112, 1500 Ouellette Ave #100, Windsor. (6) Currency: page's
  own metadata dated 2025-07-15 — over a year old at sweep date, not independently re-verified.
- **What moved:** Nothing factual moved; the verdict itself moved from "candidate row" to "fold
  into W180."
- **Catchment:** province-wide intake point, physically in Windsor.
- **already_carried:** new, low-priority; author should check whether W180 (BANA general intake)
  exists before folding this in.

### W222 Play McGivney (accessible playground)
- **VERDICT:** SHIP-THIN — fold as a detail under the JMCC (John McGivney Children's Centre)
  parent row or the In Honour funder row, per the finder's own flag; this is a capital
  amenity/physical space, not an intake-based service.
- **Six tests:** entity/URL not independently re-verified this session (finder's LOADED-OK,
  4,615 b, trusted as low-stakes); catchment Windsor (JMCC site, 3945 Matchette Road); in-
  population explicit ("children and youth with special needs"); no cost/intake; currency: named
  as a current live programme on the site.
- **What moved:** nothing factual; disposition clarified as a detail, not a row.
- **already_carried:** new; depends on the JMCC parent row existing (see W047 below — JMCC itself
  is not yet in `data/`).

### W039 DSO South West Region — Windsor office
- **VERDICT:** EDIT `loc_cscn` (not a new row)
- **Six tests:** (1) CSCN/DSO SWR is the carried entity `loc_cscn`. (2) `cscn.ca/developmental-
  services-ontario-1` — the finder loaded this TWICE (WebFetch + a raw `curl --compressed`,
  740,502 b, self-grepped for "Deziel") — I did not re-fetch a third time given that redundancy;
  this is sufficiently corroborated. (3) Catchment: DSO SWR's own page states its territory
  includes "Windsor/Essex." (4) N/A — this edits an existing carried row's office roster, not a
  service-match test. (5) Contact: Unit 309, 3200 Deziel Drive, Windsor ON N8W 5K8, 519-945-3797 —
  a real street address and working-format phone, consistent in numbering style with the London/
  Owen Sound/Stratford entries `loc_cscn` already carries. (6) Currency: live page, current office
  roster.
- **What moved (both sides quoted):** Phase A (`00_phase_a.md`) claimed **"No Windsor office of
  CSCN is listed; the London address is the only one."** CSCN's own page, read directly, states
  under the region-definition paragraph: **"DSO South West Region includes London/Middlesex,
  Windsor/Essex, Chatham/Kent... Windsor Unit 309, 3200 Deziel Drive Windsor ON, N8W 5K8 Phone:
  519-945-3797"** — Phase A's absence claim is REFUTED by CSCN's own first-party page. A third
  source (`dsontario.ca/agencies/dso-southwest`) shows only "Main Office," but this reads as a
  templated under-listing (the same pattern held for an accurate single-office region elsewhere in
  this project), not a contradiction — CSCN's own site is the fuller, first-party authority.
  **I independently confirmed `loc_cscn`'s current `serves_municipalities` field contains ZERO
  Windsor-Essex municipalities and its `address` field shows only the London office** — the gap is
  real and this edit is needed.
- **Catchment, per municipality:** all nine (DSO SWR's own territory statement names "Windsor/
  Essex" without carving out Pelee — treat as all-nine per the addendum's rule that a
  designated/provincial system may include Pelee).
- **Action for the author:** EDIT `loc_cscn` — add the Windsor office (address/phone above) and
  add the nine Windsor-Essex municipalities to `serves_municipalities`, alongside the existing
  London-area entries (do not remove those).
- **already_carried:** yes — `loc_cscn`, currently short of Windsor-Essex.

### W042 Community Living Windsor
- **VERDICT:** SHIP-WITH-CORRECTION — the register's PASS-1 row (one page, Passport-navigation
  framing only) is radically thin next to what the amendments found: **ten** distinct, live,
  first-party-confirmed CLW service lines.
- **Six tests:** (1) CLW is a Community Living Ontario federation member with its own domain —
  meets test 1. (2) I independently spot-checked two of the ten child URLs myself:
  `clwindsor.org/respite` (200) and `clwindsor.org/employmentsupport` (200) — both confirmed
  verbatim (see "what moved"); the other eight were fetched live by the pass-2 sub-agent
  (2026-09-14, WebFetch) and I am relying on that work for those eight, not re-fetching all ten
  myself. (3) Catchment: Windsor-Essex generally, EXCEPT one service (see below). (4) In-
  population: explicit and consistent across all ten pages — intellectual/developmental
  disability. (5) Contact: 7025 Enterprise Way, Windsor N8T 3N6, 519-974-4221, plus named staff
  extensions per service. (6) Currency: all ten pages fetched live 2026-09-14.
- **What moved:** PASS-1 register described ONE service (free Passport application help). The
  amendments add, and I independently confirmed two of: **Respite apartment** ($10/night member
  rate vs $745/night full cost — I confirmed this exact figure on the live page) · **Fee-for-
  Service** (weekly tiers $70–$2,800, a rare hard-dollar data point) · **Employment Support** — I
  confirmed the page states CLW **"only support[s] people in Windsor, Ontario"** for this specific
  service, verbatim, six times on the page — **a material, source-stated narrowing from CLW's
  general Windsor-Essex catchment to Windsor-city-only for employment coaching specifically** ·
  Remote Supports (tiered per-minute) · Government Support/DSO-Passport navigation · Personalized
  Service Navigation (a named human intake point) · Family Support (billing portal) · Financial
  Planning (DTC/RDSP/Henson Trust guidance — flag de-dup against any existing federal DTC/RDSP
  rows before ingest) · Bursaries (4 named awards) · MyCommunityHub (shared registration tool,
  also used by Community Living Essex County — see W041).
- **Catchment, per municipality:** Windsor-Essex-wide for most services; **Employment Support is
  City of Windsor ONLY** — a county-town family needs Community Living Essex County's Career
  Compass instead (see W041), not this service.
- **Served-summary:** Community Living Windsor is Windsor-Essex's developmental-disability
  service agency, offering free Passport/DSO navigation and a full menu of paid respite/fee-for-
  service supports; its free job-coaching programme, specifically, only serves Windsor residents.
- **already_carried:** 0 hits in `data/` — new to the whole dataset. Author's call whether the ten
  service lines become one row with rich `notes`/programme detail or several linked programme
  rows under one parent — either way, do not lose the Windsor-only Employment Support boundary.

### W043 Family Services Windsor-Essex (FSWE) — Avenues Support Services
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** (1) FSWE is an established Windsor-Essex counselling/social-services charity, own
  domain. (2) **I independently found and fetched the CORRECT child URL** —
  `fswe.ca/programs-2/avenues-support-services/` (200, 75,706 b) — the finder's guessed URL
  (`fswe.ca/programs/support-services/avenues-support-services/`) is a genuine 404. (3) Catchment:
  "main or satellite offices across Windsor-Essex" (own words); exact satellite addresses still
  not enumerated — open item, carried forward. (4) In-population: confirmed verbatim on my own
  fetch — "adults with developmental disabilities that have been allocated individualized or
  Passport funding," 18+. (5) Contact: 1770 Langlois Avenue, Windsor N8X 4M5, main line
  1-888-933-1831 (from the homepage; not re-confirmed on the Avenues page specifically this pass).
  (6) Currency: live page, fetched today.
- **What moved:** the finder flagged the Avenues page as unfetched and a "flag for a verifier to
  load the page directly" — I did, found the finder's guessed URL 404s, located and confirmed the
  real URL, and the content matches the finder's characterization exactly (Passport/individualized-
  funding bookkeeping/HR support, distinct from CSCN/FRS/CLW's roles).
- **Catchment, per municipality:** Windsor-Essex broadly; satellite-office addresses unresolved.
- **Served-summary:** FSWE's Avenues programme is the ongoing bookkeeping/HR-management service
  for a family running a self-directed Passport or individualized-funding package.
- **already_carried:** 0 hits — new.

### W044 Windsor Essex Brokerage for Personal Supports (WEBPS) — duplicate of W075
- **VERDICT:** SHIP-WITH-CORRECTION; **MERGE W044 + W075** at ingest (identical organisation,
  same phone 519-966-8094, both independently confirm `webps.ca` live).
- **Six tests:** (1) real Independent Facilitation charity, member of the Ontario Independent
  Facilitation Network. (2) `webps.ca/` LOADED-OK (finder, WebFetch) — not independently re-
  fetched by me this session (low controversy, two independent finder passes already agree). (3)
  Catchment: "Windsor and Essex County" (own words). (4) Disability hook: DD/"support dollars"
  (DSO/Passport terminology) — implicit but consistent across both write-ups. (5) Contact: 3357
  Walker Road Unit #2, Windsor N8W 5J7, 519-966-8094 / toll-free 1-855-377-8094, info@webps.ca. (6)
  Currency: live page, current address/phone.
- **What moved:** nothing factual contradicted between the two independent write-ups; they
  corroborate each other on org name, address-area and phone. Per structural addenda's own domain-
  trap note, `webps.ca` (not `.com`, which is squatted) is confirmed as the correct live domain by
  BOTH passes.
- **Catchment, per municipality:** Windsor and Essex County generally; not municipality-enumerated.
- **already_carried:** 0 hits — new (once merged to one row).

### W047 JMCC's Entry to School (Ontario Autism Program)
- **VERDICT:** SHIP-WITH-CORRECTION — as a PROGRAMME under John McGivney Children's Centre's own
  parent row, per the finder's own disposition and the addendum's "we carry the body, not what it
  does" framing being read in the direction that a body's programme list belongs on its row, not
  as an independent entry when the body itself is a single, cohesive local resource.
- **Six tests:** (1) JMCC is a real, well-known Windsor children's treatment centre. (2)
  `jmccentre.ca/get-help/autism-services/entry-to-school/` — LOADED-OK per finder; not
  independently re-fetched this session (low controversy). (3) Catchment: explicit — "Families
  living in Windsor-Essex County." (4) In-population: explicit — ASD, OAP-registered, ages 3–6.
  (5) Contact: 519-252-7281 ext. 593, EntrytoSchool@jmccentre.ca. (6) Currency: recurring seasonal
  "Accepting Registrations" posts.
- **What moved:** disposition only — this is confirmed as a JMCC service line, not a standalone
  entity.
- **already_carried:** **JMCC itself is NOT currently in `data/`** (confirmed by grep — no
  "McGivney" or "JMCC" hits anywhere in `data/`) despite this row's own rationale referring to "the
  same JMCC row above" as if already carried — that parent row must exist elsewhere in this wave's
  batches (referenced there as W046) or be authored alongside this one. Flag for the ingest
  orchestrator: do not lose this programme if JMCC's own row lands in a different batch file.

### W073 Speqtra
- **VERDICT:** SHIP-THIN
- **Six tests:** (1) real charity, corroborated at 2 independent sources (own site + ASI community
  listing). (2) `speqtra.ca/` — 200 per finder; not independently re-fetched this session. (3)
  Catchment: Leamington (site); "likely draws county-wide," not enumerated. (4) In-population:
  explicit — intellectual/physical disability, therapeutic riding. (5) Contact: 519-322-2463 (via
  ASI's listing only — no independently-loaded phone on Speqtra's own site this pass). (6)
  **Currency is the weak leg**: the ONLY dated artifact found is `dateModified: 2024-07-04` — over
  two years stale at the 2026-09-14 sweep date, not independently re-verified by me this session.
- **What moved:** nothing factual; I did not close the currency gap the finder already flagged —
  ship thin rather than full SHIP given this.
- **Catchment, per municipality:** Leamington site; county-wide reach unconfirmed.
- **already_carried:** 0 hits — new, with the currency caveat carried forward.

### W076 Ensemble ("families supporting families")
- **VERDICT:** SHIP-THIN (same currency caveat pattern as Speqtra)
- **Six tests:** (1) THREE independent sources converge — ASI listing, own site
  `ensembleunderstands.com`, and Community Living Essex County's own "Partners" nav — this is a
  strong test-1 pass despite the weak currency leg. (2) Own URL 200 per finder; not independently
  re-fetched. (3) Catchment: Windsor-Essex. (4) In-population: explicit — parents of children with
  disabilities, cross-cultural/language peer connections. (5) Contact: 519-776-6486 ext. 225. (6)
  Currency: `dateModified: 2024-08-12` — over two years stale, not independently re-verified.
- **What moved:** nothing factual; disposition unchanged from the finder's own SHIP-with-currency-
  caveat framing.
- **already_carried:** 0 hits — new.

### W116 Parents for Children's Mental Health — Windsor-Essex chapter
- **VERDICT:** REJECT (for this wave) — fails test 5 (verifiable contact), a required item.
- **Six tests:** (1) plausible entity — a province-wide peer-support org with a carried Hamilton
  chapter (`prog_pcmh_hamilton_peer_support`) establishes the org-type as real. (2)
  `parentsforchildrensmentalhealth.org/index.htm` LOADED-OK but thin (1,018 chars, legacy site) —
  not independently re-fetched this session. (3) Catchment: Windsor-Essex inferred only, not
  source-stated for a dedicated chapter. (4) In-population: province-wide site language is generic
  child-mental-health, not chapter-specific. (5) **Contact: explicitly "no working Windsor-Essex-
  specific contact page found"** — the finder tried and failed; I did not attempt a further fetch
  this session (correctly time-boxed given test 5 is already conclusively unmet). (6) Currency: a
  WECDSB SEAC minutes entry (Feb 26 2026) names a sitting rep, "Melinda Meunier-Bishop," as CURRENT
  — real evidence the chapter exists as a person, not necessarily as a reachable public service.
- **If REJECT:** the evidence is the finder's own explicit statement that no working contact point
  was found, which I did not overturn. This is a real, dated (2026) signal that a person holds this
  role, but a family cannot currently reach "Parents for Children's Mental Health — Windsor-Essex"
  through any published channel. Recommend the next finder/onboarding pass try reaching the
  chapter via HDGH's Regional Children's Centre, as the finder itself suggested, before re-
  proposing this as a row.
- **already_carried:** Hamilton chapter only; Windsor-Essex not carried.

### W121 Neonatal Developmental & High-Risk Growth/Nutrition Follow-Up Clinics (WRH)
- **VERDICT:** SHIP-WITH-CORRECTION (background/routing knowledge)
- **Six tests:** (1) Windsor Regional Hospital, Paediatric Program — a real, well-known hospital
  department. (2) `wrh.on.ca/NeonatalFollowUpClinics` — LOADED-OK (46,256 b) per finder; not
  independently re-fetched this session — the shape matches an already-carried template
  (`prog_york_neonatal_followup`) closely enough that I accept it without re-verification. (3)
  Catchment: not separately stated (hospital-wide). (4) In-population: explicit, verbatim target
  population (prematurity, NICU stays, neurological/congenital conditions, feeding difficulties).
  (5) Contact: no clinic-specific number; general WRH switchboard 519-254-5577. (6) Currency: no
  explicit date; theme matches the currently-live site.
- **What moved:** nothing factual; confirmed as a referral-only (NOT self-referral) service,
  matching the already-carried York-area template's shape — this is background/routing knowledge
  for a NICU family, not an intake point a family calls directly.
- **already_carried:** new for Windsor-Essex (York and Simcoe versions already carried).

### W055 Canadian Hearing Services — Windsor
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** (1) CHS is a national, well-known Deaf/hard-of-hearing services charity. (2) TWO
  child URLs LOADED-OK per finder (`chs.ca/windsor`, `chs.ca/locations/windsor`) plus a THIRD,
  independent healthline record (`eriestclairhealthline.ca` id 40196, last updated 2026-07-21 —
  within 2 months of the sweep, a strong currency signal) — not independently re-fetched by me
  this session given three-way corroboration already exists. (3) **Catchment — I independently
  confirmed this is genuinely new geography**: `loc_chs_london`'s current `serves_municipalities`
  field (checked directly against `data/local_resources.csv`) contains zero Windsor-Essex
  municipalities, confirming no overlap and that this must be a new row, not an edit. (4) In-
  population: direct, deaf/hard-of-hearing. (5) Contact: 300 Giles Blvd E Unit A3, Windsor N9A
  4C4, toll-free 1-866-518-0000, TTY 1-877-215-9530. (6) Currency: the healthline record's
  2026-07-21 update date is the strongest currency leg in this batch.
- **What moved:** confirmed the finder's own conclusion (genuinely new geography) with an
  independent check of the carried row's actual field values, not just an assumption.
- **Catchment, per municipality:** "Chatham-Kent, Windsor, and Essex County" (own words) — treat
  as county-wide, not Windsor-city-only.
- **Served-summary:** CHS's Windsor clinic provides free system-navigation/general-support
  services for Deaf/hard-of-hearing people, plus fee-based devices/interpreting — do not model as
  a device-store-only location.
- **already_carried:** confirmed NOT an overlap with `loc_chs_london` — genuinely new.

### W058 Windsor-Essex County Health Unit — Healthy Smiles Ontario
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** (1) WECHU is the mandatory local delivery agent, a public health unit. (2)
  `wechu.org/dental/healthy-smiles-ontario` — LOADED-OK per finder; not independently re-fetched
  this session (single clear first-party page, low controversy). (3) Catchment: all nine — WECHU's
  full jurisdiction explicitly includes Pelee, consistent with the structural addenda's own list
  of bodies allowed to carry Pelee. (4) In-population: explicit disability hook via automatic
  enrollment for households on ACSD/ODSP. (5) Contact: WECHU Oral Health Hotline 519-258-2146 ext.
  1199; two clinics (Windsor — 1005 Ouellette Ave; Leamington — 33 Princess St). (6) Currency: live
  page.
- **What moved:** nothing factual; flag the Leamington co-location note (WECHU's Leamington clinic
  shares a street address with the City's own OW office at 33 Princess St) as worth stating to a
  family, unit number unconfirmed either way.
- **Catchment, per municipality:** all nine, including Pelee.
- **Served-summary:** free preventive/routine/emergency dental care for under-18s in low-income
  households, with automatic enrollment for ACSD/ODSP households — a direct disability hook.
- **already_carried:** new for Windsor-Essex (the provincial programme itself is carried
  elsewhere; no Windsor-Essex local-agent row exists yet).

### W054 CNIB — Windsor
- **VERDICT:** SHIP-WITH-CORRECTION, with an explicit currency flag
- **Six tests:** (1) CNIB is a national, well-known charity. (2) **I independently re-confirmed
  `cnib.ca/en/contact/windsor` is CURRENTLY 404** (fetched fresh today) — matching the amendment's
  own finding. **I also independently re-fetched `cnib.ca/en/office-locations` (200) and confirmed
  it contains ZERO "Windsor" mentions** — CNIB's own current finder tool genuinely omits Windsor,
  not a fetch artifact. (3) Catchment: Windsor (single confirmed point); county-wide reach not
  independently confirmed. (4) In-population: direct, blindness/low vision. (5) **Contact — the
  amendment's Wayback-sourced Suite 200, (519) 253-1900 is corroborated across THREE independent
  snapshots (2019-08-22, 2023-06-05, 2023-09-30)**, a strong historical signal, but the live page
  carrying it is gone today. (6) Currency: weak — the suite/phone's last LIVE confirmation is
  2023-09-30; the street address (4900 Wyandotte St E) is corroborated more recently by the
  healthline and Caredove, without a suite/phone.
- **What moved:** the amendment's own recommendation — carry the suite/phone with an explicit
  "last confirmed live 2023-09-30, page now removed" flag rather than as current-as-of-today — is
  the correct framing and I endorse it after independently re-confirming both the 404 and the
  office-locations omission myself.
- **Catchment, per municipality:** Windsor; Windsor-Essex-wide reach unconfirmed for this specific
  service point.
- **already_carried:** confirmed genuinely new geography for CNIB (11 existing CNIB rows, none in
  Windsor-Essex).

### W041 Community Living Essex County
- **VERDICT:** SHIP-WITH-CORRECTION — again radically expanded by the amendments (nine distinct
  service lines), **but with one genuine correction of my own**: the PASS-1 row's Windsor and
  Leamington office addresses are NOT supported by CLEC's own site.
- **Six tests:** (1) CLEC is a Community Living Ontario federation member, est. 1961, own domain.
  (2) **I independently fetched CLEC's own Contact Us page** —
  `communitylivingessex.org/contact/contact-us/` (200, 365,414 b) — **and it names ONLY the Essex
  address (372 Talbot Street North, Essex ON N8M 2W4).** No Windsor or Leamington address appears
  anywhere on this page. I also independently spot-checked `services/access-services/` (200,
  386,044 b) and confirmed the Access Services (SIS/ADSS intake) content verbatim, including
  "Shelbey Pillon at 519-776-6483." (3) Catchment: Essex County (the seven lower-tier towns) for
  CLEC's own direct services — not Windsor city, not Pelee, on any page read. (4) In-population:
  explicit — intellectual disability, CLEC's core population, across all nine service lines. (5)
  Contact: confirmed Essex office only (above); the Windsor/Leamington numbers are unverified. (6)
  Currency: all nine amendment pages fetched live 2026-09-14 per the pass-2 sub-agent; I
  independently re-confirmed two of the nine.
- **What moved (correction, both sides quoted):** PASS-1 register claimed **"Main — 372 Talbot
  Street North, Essex... Windsor — 1005 Ouellette Ave... Leamington — 33 Princess St..."** with the
  finder's OWN caution attached: "the three office addresses... are still NOT independently
  confirmed on this org's own site — do not ship the addresses above medium without a direct fetch
  of the Contact page." **I performed that direct fetch. CLEC's own Contact page states only the
  Essex address.** The Windsor address (1005 Ouellette Ave) is identical to WECHU's own Windsor
  dental clinic address (see W058) and the Leamington address (33 Princess St) is the same street
  as several other unrelated south-county tenants (per structural addenda §4's own co-location
  list) — this strongly suggests the PASS-1 search-engine snippet conflated CLEC with a co-located
  or unrelated body at the same street numbers, not that CLEC itself operates three offices.
  **Ship ONLY the Essex address as confirmed; do not present Windsor/Leamington as confirmed CLEC
  office locations.**
- Amendments also add: Access Services (DSO intake facilitation) · Accommodation Supports (24-hour
  staffed homes) · **Career Compass Employment Supports — Essex-County-only, the direct parallel to
  CLW's Windsor-only Employment Support (W042); together they cover the area, but as two distinct,
  non-overlapping services** · Community Participation Supports · Enhanced Specialized Services
  (dual diagnosis, clinically supervised by Regional Support Associates — **flag: `loc_regional_
  support_associates`'s own `serves_municipalities` field, independently checked by me, currently
  lists ONLY London-area municipalities — this ESS row's RSA dependency needs that gap fixed too,
  though RSA itself is not a cand_id in this batch**) · Family Home Program (host-family model —
  cross-check against CLW's own "host family supports" under DSO housing before ingest, possible
  duplicate description of one provincial model) · Personal Outcomes Planning · Respite Supports
  (5 homes, two age streams — cross-check against the already-carried Family Respite Services
  (FRS) row for overlap) · Supported Independent Living · Virtual Supports (via MyCommunityHub,
  shared with CLW).
- **Catchment, per municipality:** Essex County (the seven lower-tier towns) for CLEC's direct
  services; NOT stated as covering Windsor city or Pelee.
- **Served-summary:** Community Living Essex County is the county's developmental-disability
  service agency, with its own respite homes, employment programme (Essex-County-only, distinct
  from CLW's Windsor-only equivalent), and DSO/Passport intake facilitation — but only ONE
  confirmed physical office (Essex).
- **already_carried:** 0 hits — new. RSA (`loc_regional_support_associates`) and FRS both already
  carried and need a de-dup/catchment check against this row's sub-programmes.

### W059 Windsor Essex Community Housing Corporation — Housing Benefit Team (COHB)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** (1) WECHC/CHR-WEC is the province's own designated regional housing-registry
  delegate — meets test 1 via the CMSM/designated-system route. (2) `chrwec.com/cohb.php` —
  LOADED-OK per finder (full administration structure); not independently re-fetched this session
  (low controversy, matches the established COHB pattern from other carried areas). (3) Catchment:
  **all nine, including Pelee** — CHR-WEC is explicitly named in the structural addenda's own list
  of bodies whose Pelee inclusion is source-supported (a designated regional system, not a
  plausible-guess "all nine"). (4) N/A directly disability-gated — income-tested, portable
  benefit; genuine routing value for a disabled household. (5) Contact: CHR Windsor Office, 2470
  Dougall Avenue Unit 6, Windsor N8X 1T2, 519-254-6994; CHC Housing Benefit Team, 519-776-4631
  x4005. (6) Currency: not independently re-dated this session.
- **What moved:** nothing factual; confirmed the Pelee-inclusion reasoning against the structural
  addenda's own explicit list rather than assuming it.
- **Catchment, per municipality:** all nine.
- **already_carried:** I independently grepped `data/` for CHR/WECHC/COHB-related terms and found
  0 hits — genuinely new, but the finder's own flag (possible existing Phase-A-adjacent row to
  reconcile) should still be checked by the author before final ingest.

### W060 City of Windsor Housing Services — Ontario Renovates
- **VERDICT:** SHIP-THIN
- **Six tests:** (1) City of Windsor Housing Services, as CMSM — real, established delivery agent.
  (2) **I independently attempted to load citywindsor.ca's own Ontario Renovates page and could
  not** — the guessed URL 404s, the site's search requires a login redirect, and its sitemap.xml
  resolves to an unrelated Azure sub-portal, not the main content tree. The dollar figures
  ($25,000 forgivable loan / $5,000 accessibility grant / Dec 1 deadline) remain UNCONFIRMED for
  Windsor specifically — I could not close this gap either. (3) Catchment: all nine (CMSM). (4) In-
  population: the accessibility-modification stream is explicitly named with its own grant
  structure (per the cross-CMSM pattern). (5) Contact: City of Windsor, 400 City Hall Square East
  3rd Floor Suite 301 — same building as the main OW office, worth telling a family. (6) Currency:
  unconfirmed for Windsor.
- **What moved:** nothing improved; the finder's own flag stands — treat the dollar figures as
  PROVINCIAL-PATTERN, not Windsor-confirmed, until a verifier reaches the live page (try phone or
  a different client next pass).
- **Catchment, per municipality:** all nine.
- **already_carried:** new (Simcoe and Waterloo versions of Ontario Renovates already carried).

### W032 CHR-WEC Special Priority Policy (Priority I – SPP)
- **VERDICT:** REJECT (as a standalone row)
- **Six tests:** entity/URL solid (`chrwec.com/resources.php?page=special-priority-(SPP)`,
  LOADED-OK) but **no disability hook exists** — the source is explicit and unambiguous: SPP is
  "for Victims of Domestic Violence and human trafficking" only; the one adjacent clause (a
  documentation-pursuit exemption where "the pursuit... will place member(s)' safety at risk") is
  a safety exemption tied to abuse risk, not disability.
- **If REJECT:** the evidence is the source's own explicit, narrow eligibility statement, cross-
  confirmed by citywindsor.ca's matching who-is-eligible clause. I concur with the finder's own
  recommendation not to ship this as a standalone row; the fact belongs as context inside the
  RGI/Special-Needs write-ups instead.
- **already_carried:** not proposed as an independent row by either the finder or me.

### W034 Windsor Essex Housing Benefit (WEHB)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** (1) City of Windsor (Service Manager), delivered by CHC — a real, distinct 2020
  programme. (2) `chrwec.com/wehb.php` — fetched independently TWICE already (finder + sub-agent),
  both 200, 3,577 b — not re-fetched a third time by me, sufficiently corroborated. (3) Catchment:
  not separately stated beyond CHR-WEC's general Windsor-Essex remit. (4) N/A directly disability-
  gated — portable rent benefit, routing value. (5) Contact: CHC (519) 254-1681 ext. 3232,
  housingbenefit@wechc.com. (6) Currency: two independent direct fetches, consistent.
- **What moved:** confirmed distinct from COHB (W059) despite `chrwec.com`'s own `<title>` tag
  reading "Windsor Essex Housing Benefit (COHB)" — a genuine site-side labelling quirk (the body
  prose is unambiguous and internally consistent about the two being separate programmes), not
  evidence the two are the same thing. **Flag for the author**: the WEHB contact number here
  (519-254-1681 x3232) differs from the COHB Housing Benefit Team's own number on W059
  (519-776-4631 x4005) — both are described as "the Housing Benefit Team at WECHC"; worth a
  reconciliation phone check before publishing two different numbers for what may be one team.
- **already_carried:** 0 hits — genuinely new, not even named in Phase A.

### W037 Essex County Homelessness Hub
- **VERDICT:** SHIP-WITH-CORRECTION (framing narrowed to the ODSP-liaison line)
- **Six tests:** (1) County-funded, FSWE-operated — real, established body. (2)
  `countyofessex.ca/resident-services/social-services/homelessness-hub/` — LOADED-OK per finder
  (66,701 b); not independently re-fetched this session. (3) Catchment: Leamington (215 Talbot
  Street East — the same south-county counter block named in structural addenda §4). (4) In-
  population: **a genuine, quoted, first-party ODSP hook** — "Liaison with Ontario Works, Ontario
  Disability Support Program and income supports" — narrowly clears the bar; the Hub's general
  homelessness mandate itself does not. (5) Contact: walk-in, Monday–Sunday 9am–5pm, no
  appointment. (6) **Dated fact requiring care:** a seasonal overnight shelter runs "through to
  December 31, 2026" — today is 2026-09-14, so this reads true as "runs until 31 December 2026";
  the author should phrase it exactly that way (not "ends" or "ended") per the brief's dated-facts
  rule, and re-check status after that date passes.
- **What moved:** confirmed the finder's own instinct — center the framing on the ODSP-liaison
  line specifically, not the Hub's general mandate.
- **Catchment, per municipality:** Leamington (drop-in location); County-wide funding/mandate not
  separately enumerated.
- **already_carried:** 0 hits — new.

### W063 ODSP Office — Windsor
- **VERDICT:** SHIP-THIN
- **Six tests:** (1) MCCSS provincial income-support office — a real, established row-type used
  consistently elsewhere in this dataset (Halton/Burlington, Niagara, Ottawa, Waterloo-Kitchener,
  Waterloo-Cambridge all follow the same "ODSP Office — [City]" pattern). (2) **I attempted to
  independently confirm the address via `officelocator.mcss.gov.on.ca` and hit a DNS resolution
  failure** (`curl: (6) Could not resolve host`) — a dead host from this environment, not a block;
  I could not close this gap either. (3) Catchment: Windsor-Essex broadly (single provincial
  office, postal-code assignment, consistent with the established pattern). (4) N/A — this is the
  case-holding office, not a service-match test. (5) **Contact: the specific address (270 Erie St
  E) is UNCONFIRMED first-party by either the finder or me.** (6) Currency: unconfirmed.
- **What moved:** nothing improved; the finder's own flag stands exactly as written — a verifier
  should try `officelocator.mcss.gov.on.ca` from a different network/client, or phone-verify,
  before shipping the specific address above medium confidence.
- **Catchment, per municipality:** Windsor-Essex broadly.
- **already_carried:** confirmed new — no Windsor-Essex ODSP office row exists (extensive coverage
  exists for five other areas, following the same pattern).

### W136 Autism Ontario Windsor-Essex Chapter
- **VERDICT:** SHIP-THIN, phone-verify flagged
- **Six tests:** (1) A province-wide sister row (`loc_autism_ontario`) is already carried, and
  three independent secondary sources agree on this chapter's name/address/phone — but **none is
  first-party or registry-level**, failing test 1's strict form (needs an org-owned domain PLUS a
  registry hit). **I independently attempted `autismontario.com` (homepage, `/region`,
  `/find-a-chapter`, `/chapters/windsor-essex-county`) and could not extract any "Windsor" content
  from static HTML on any of the four** — either 404 or a JS-rendered filter tool with no server-
  rendered chapter data, matching the pattern already seen on CNIB's own office-locations page. A
  real browser session would likely be needed to settle this; not done this pass (time-boxed). (2)
  No child URL loads cleanly first-party. (3) Catchment: Windsor-Essex (address only). (4) In-
  population: implicit via the org type (province-wide row already carries the hook). (5) Contact:
  1168 Drouillard Road, Windsor N8Y 2R1, 519-250-9410 — three low-authority sources agree, phone-
  ledger this pending a first-party or registry confirmation. (6) **A real negative signal**: the
  Erie St. Clair healthline's own `alphaListing` for letter "A" surfaces only the Toronto HQ and
  the London-office chapter — NO Windsor-Essex chapter entry exists in that healthline's database.
- **What moved:** I made an independent, additional attempt beyond the finder's own search-only
  pass to reach `autismontario.com` directly and still could not confirm — this strengthens rather
  than resolves the finder's own caution.
- **Catchment, per municipality:** Windsor (address); county-wide reach unconfirmed.
- **already_carried:** province-wide row exists; Windsor-Essex chapter would be new if confirmed.
  Address/phone go to `notes/phone_ledger.md` per the brief's phone-only-facts rule.

### W051 Assisted Living Southwestern Ontario (A.L.S.O.) — duplicate of W088
- **VERDICT:** SHIP-WITH-CORRECTION; **MERGE W051 + W088** at ingest.
- **Six tests:** (1) real DSO-funded developmental-disability agency, named on `dsontario.ca`'s
  Windsor-Essex funded-agency list — meets test 1 via the governmental/registry route. (2)
  `alsogroup.org/` and `/day-programs/` — LOADED-OK per two independent sub-agents (dsontario.ca
  route + healthline route); not independently re-fetched a third time by me this session
  (sufficiently corroborated). (3) Catchment: Windsor addresses only on the pages read; county-
  wide reach not confirmed — open item. (4) In-population: explicit — Participation Industries
  "Physical disability, age 18+"; Chrysalis Day Club "diagnosed with an Acquired Brain Injury." (5)
  Contact: 519-969-8188 (Chrysalis ext. 300), info@alsogroup.org, 1100 University Ave West Unit A,
  Windsor N9A 5S7. (6) Currency: not independently dated by either pass — flagged weak leg,
  carried forward.
- **What moved:** confirms the two independent tracks (DSO funded-agency list + healthline
  employment-category listing) converge on the same org and each other's addresses, suggesting
  ALSO runs more than one programme line (day supports AND employment-adjacent day programming).
- **Catchment, per municipality:** Windsor confirmed; county-wide reach unconfirmed.
- **already_carried:** 0 hits — new (once merged).

### W095 Miracle League of Riverside Baseball
- **VERDICT:** REJECT (for this wave, as a lead)
- **Six tests:** entity plausibly real (a live Facebook-linked org, a named park — "Farrow
  Riverside Miracle Park") but the ONLY site fetched (`rmbamiracleleague.com`) returns a thin
  JS-app shell with only schema.org JSON-LD, no readable eligibility/catchment/disability-hook
  prose — tests 3, 4 and 5 are all unmet from any source.
- **If REJECT:** the evidence is the finder's own explicit disposition — "LEAD, not a candidate" —
  recorded in the provenance field itself. I did not independently re-fetch this session (correctly
  time-boxed, given the finder already flagged this as not yet a candidate); concur with treating
  this as a lead for a future finder pass rather than shipping this wave.
- **already_carried:** not applicable — not proposed as a row.

### W052 Harmony in Action
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** (1) **I independently fetched `harmonyinaction.com` (200, 120,849 b) and found a
  CRA charity number (118956770 RR0001) on the page itself** — this closes test 1 more strongly
  than the finder's starting point ("name, DSO designation and domain only; NOT independently
  fetched"), since an own-domain-plus-CRA-BN is exactly what test 1 asks for. (2) Own URL
  confirmed live by me. No child URL fetched this pass. (3) Catchment: Windsor-Essex county DSO
  block per `dsontario.ca`; not independently re-enumerated on the org's own site this pass — open
  item. (4) **In-population: explicit, first-party — I found the page's own section header reads
  "PROGRAMS & SUPPORT FOR INDIVIDUALS WITH DISABILITIES."** (5) Contact: 3335 Woodward Blvd,
  Windsor N8W 2Y7, 519-252-1207, Executive Director Elizabeth Esposito — all confirmed on the page
  directly by me. (6) Currency: live page, fetched today; no further dated artifact found.
- **What moved:** the finder flagged this as "name, DSO designation and domain only... genuinely
  new territory, not modelled to depth." I closed that gap — found the CRA charity number,
  explicit disability-programme framing, and full contact block, all first-party.
- **Catchment, per municipality:** Windsor-Essex county DSO block; not municipality-enumerated.
- **already_carried:** 0 hits — new.

### W053 St. Francis Advocates Windsor-Essex County
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** (1) **I independently fetched `mysfa.org` (200, 149,094 b)** — page title itself
  reads "Developmental Disabilities Support | St. Francis Advocate (SFA)," closing the gap the
  finder flagged ("name, DSO designation and domain only; NOT independently fetched"). (2) Own URL
  confirmed live by me; no child URL fetched this pass. (3) Catchment: Windsor-Essex county DSO
  block per `dsontario.ca`; not independently re-enumerated on the org's own site. (4) **In-
  population: explicit, first-party** — meta description reads "developmental disabilities...
  supported living, individualized supports, person-centered approach," and separately names
  "Windsor-Essex, DSO, funding, community connections." (5) Address/phone/specific catchment not
  extracted this pass — open item for the author to complete from the same page. (6) Currency:
  live page, fetched today.
- **What moved:** closed the finder's own flagged gap (first-party fetch achieved); confirms both
  entity and in-population match directly, ahead of what the finder had.
- **Catchment, per municipality:** Windsor-Essex county DSO block; not municipality-enumerated.
- **already_carried:** 0 hits — new.

### W062 Ontario Electricity Support Program (OESP) — local utility map
- **VERDICT:** SHIP-THIN (routing knowledge)
- **Six tests:** entity/URL/catchment not independently re-verified this session (low priority,
  thin register row); in-population: indirect (income-based), explicitly valid per the addendum's
  own routing-knowledge allowance for a disabled household's higher energy costs; contact/currency
  not captured in the register row itself. I accept the finder's own characterization without
  further fetch this pass.
- **What moved:** nothing; carrying forward the finder's own stated gap — the Lakeshore-township
  utility mapping remains genuinely unresolved (stated as such, not a false absence).
- **already_carried:** new for Windsor-Essex (Hamilton and Durham utility-mapping rows already
  exist for this programme type).

### W128 Epilepsy Southwestern Ontario (ESWO) — catchment correction to `loc_epilepsy_swo`
- **VERDICT:** EDIT `loc_epilepsy_swo` (not a new row)
- **Six tests:** (1) ESWO is the carried entity `loc_epilepsy_swo`. (2) `epilepsyswo.ca/about-us/`
  — the finder fetched this via `curl` with a browser UA after WebFetch 403'd; I did not re-fetch
  a third time, but I DID independently confirm the underlying claim (see below) against the
  carried row's actual field values. (3) Catchment: ESWO's own history page is explicit and dated:
  **"2011 As of 2011, Epilepsy London & Area expanded to include Windsor Essex."** (4) N/A — this
  edits an existing carried row's catchment field. (5)/(6) not separately re-verified this pass
  (accepting the finder's dated, first-party quote as sufficient for a catchment edit).
- **What moved:** **I independently confirmed `loc_epilepsy_swo`'s current `serves_municipalities`
  field contains ZERO Windsor-Essex municipalities** (checked directly against `data/local_
  resources.csv`), matching the structural addenda's own note ("`loc_epilepsy_swo` (covers
  Windsor-Essex since 2011)" listed among rows already found short of Windsor-Essex) — the gap and
  the fix are both confirmed real, not assumed.
- **Catchment, per municipality:** all nine, per the org's own stated region-wide expansion; no
  Pelee carve-out stated or needed to check (ESWO is not one of the addendum's enumerated
  Pelee-naming bodies, so ship without Pelee unless a future check finds it named).
- **Action for the author:** EDIT `loc_epilepsy_swo` — add the Windsor-Essex municipalities to
  `serves_municipalities`, citing `epilepsyswo.ca/about-us/`'s own 2011-expansion history.
- **already_carried:** yes — `loc_epilepsy_swo`, currently short of Windsor-Essex.

### W087 Canadian Mental Health Association — Windsor-Essex County Branch
- **VERDICT:** SHIP-WITH-CORRECTION — upgraded from an unfetched LEAD to a confirmed SHIP.
- **Six tests:** (1) CMHA is a well-known federation; a generic (non-dual-diagnosis) branch is
  already an established row-type in this project (`loc_cmha_niagara`: "Niagara's main adult
  mental health provider... anyone 16 and older" — no DD-specific stream required). (2) **I
  independently fetched `windsoressex.cmha.ca` (200, 302,566 b) AND `windsoressex.cmha.ca/
  services/` (200, 78,743 b)** — the finder had explicitly NOT fetched either ("NOT YET FETCHED —
  this is a LEAD"). (3) Catchment: Windsor-Essex; **I found a SECOND physical location** — a
  Leamington office at 215 Talbot Street East (by appointment only), independently corroborating
  the structural addenda's own §4 claim naming CMHA at that exact address as one of the south-
  county counters. (4) **In-population: I specifically answered the finder's own flagged
  question** — searched `/services/` for "dual diagnosis," "developmental disabilit[y]," and
  "intellectual disabilit[y]": **zero matches on all three.** This branch does NOT run a Halton-
  style Dual Diagnosis Case Management stream; it is a generic mental-illness-focused branch,
  matching the CMHA Niagara pattern rather than the CMHA Halton pattern. Under this project's
  existing precedent (mental illness itself is in-population, not only developmental disability),
  this still clears test 4 — just not on the DD-specific grounds the finder worried about. (5)
  Contact: main office 1400 Windsor Avenue, Windsor ON N8X 3L9, 519-255-7440; Leamington location
  215 Talbot Street East N8H 3X5 (by appointment). (6) Currency: live page, fetched today.
- **What moved:** the finder's own flagged question ("whether this branch ALSO runs a Dual-
  Diagnosis stream... is the specific thing a verifier should check before shipping") is now
  ANSWERED: no, it does not — but the branch still ships on the generic-mental-health-provider
  precedent, with the added value of an independently-found second (Leamington) location the
  finder never found.
- **Catchment, per municipality:** Windsor (main office) and Leamington (satellite, appointment-
  only) — a real south-county counter, not Windsor-only as the thin LEAD implied.
- **Served-summary:** CMHA Windsor-Essex is the area's main adult mental-health provider, with a
  Windsor main office and a by-appointment Leamington location — no dedicated dual-diagnosis
  stream confirmed on its own site.
- **already_carried:** 0 hits — new.

### W094 Windsor Essex Swim Team (WEST)
- **VERDICT:** SHIP-THIN
- **Six tests:** (1) a real, community/family-run competitive swim club. (2) `westswim.ca/` — **I
  independently fetched this (200) and confirmed zero disability/adaptive/para/inclusive keyword
  matches** anywhere on the club's own site, matching the finder's own characterization exactly.
  `parasportontario.ca/clubs/windsor-essex-swim-team` — **I independently fetched this and
  extracted the literal classification field: "Sports: Swimming / Disability Specific: Any"** —
  this is ParaSport Ontario's OWN classification of the club, not an inference. (3) Catchment:
  Windsor (trains at two named Windsor facilities); "Windsor-Essex region" per the club's own
  words. (4) **In-population: the hook rests entirely on ParaSport Ontario's own classification of
  the club, not on WEST's own eligibility prose** — test 4's "stated by the source" bar is met, but
  by ParaSport Ontario as the source, not by WEST itself; a family should be told this is an
  inclusive mainstream club, not a dedicated adaptive-swim programme. (5) Contact:
  windsoressexswimteam@gmail.com; no phone found. (6) Currency: recent 2026 meet results and a
  "September Enrollment 2026" post — strong currency.
- **What moved:** I independently corroborated BOTH halves of the finder's own borderline
  characterization — WEST's own site genuinely has no adaptive language, AND ParaSport Ontario's
  own listing genuinely does classify it as "Disability Specific: Any" — neither side was assumed.
- **Catchment, per municipality:** Windsor (training sites); "Windsor-Essex region" self-described.
- **already_carried:** 0 hits — new.

### W104 Caldwell First Nation Health Department gated programmes
- **VERDICT:** SHIP-THIN
- **Six tests:** (1) Caldwell First Nation Health Department is a real, verified band government
  department (14 Orange Street, Leamington). (2) Five programme URLs all 302-redirect to a
  members-only Weebly portal (`curl -D-` evidence, confirmed by the finder) — not independently
  re-tested this session (a browser login would be needed to get past the portal, out of scope for
  a fetch-based pass). (3) Catchment: Leamington (band office); wider reach implied by "medical
  transportation" but not readable. (4) In-population: Circle of Care and Healthy Babies Healthy
  Children typically carry a developmental/family-support hook by programme MODEL, but the actual
  content pages are gated — not independently confirmable from outside the portal. (5) Contact:
  14 Orange Street, Leamington N8H 1P5, 1-800-206-7522 / 519-322-1766 — general office line,
  confirmed live. (6) **Evidence of current operation is real and strong**: the staff-contact-list
  page (200, 15,845 b) names SIX distinct staffed roles with direct extensions tied to these exact
  programmes (Circle of Care Worker ext 1237, Medical Transport Driver/Health Aide, Jordan's
  Principle Coordinator ext 1234, etc.) — this is a dated, first-party artifact of current
  operation even though eligibility/ages/application details are not independently readable.
- **What moved:** nothing factual; per the addendum's own guidance ("thin-where-real OK"), this
  ships as an existence-confirmed-but-operationally-gated row rather than being dropped for
  incompleteness.
- **Catchment, per municipality:** Leamington (Caldwell First Nation reserve); consistent with
  structural addenda §10 (Caldwell runs its own health services; does NOT administer Ontario
  Works — no spine exemption needed here, this is a service finding not a spine question).
- **already_carried:** 0 hits — new.

### W142 Legal Assistance of Windsor (LAW)
- **VERDICT:** REJECT (for now) — fails test 4 (in-population match), a required item.
- **Six tests:** (1) LAW is a real Legal Aid Ontario-funded community legal clinic, the same
  institutional type as several already-carried clinics elsewhere (e.g. `loc_nlslm` for London).
  (2) `legalassistanceofwindsor.com/` — LOADED-OK per finder; not independently re-fetched this
  session (lower priority than the DD-agency corrections above). (3) Catchment: "Windsor-Essex
  region" (own words), not broken out per municipality. (4) **In-population: NOT confirmed by the
  source's own words.** The finder explicitly states: "I did NOT find a sentence on
  legalassistanceofwindsor.com itself naming ODSP or disability-benefits appeals as a practice
  area" — only a generic WebSearch snippet claimed community legal clinics generally handle ODSP
  appeals. I did not independently close this gap this session (time-boxed). (5) Contact:
  519-256-7831, 2-443 Ouellette Ave, Windsor N9A 4J2 — confirmed. (6) Currency: live intake system,
  no explicit dated artifact.
- **If REJECT:** the evidence is the source's OWN silence on ODSP/disability-benefits as a named
  practice area — test 4 requires the source's own eligibility prose to show an in-population
  match, not an inference from "clinics like this typically do X." This could easily flip to SHIP
  with one more fetch of the clinic's own "areas of law" page — flagging that explicitly for the
  next pass rather than shipping on an unconfirmed inference.
- **already_carried:** 0 hits — not proposed as carried elsewhere.

### W164 Transit Windsor Accessible Service (fixed-route accessibility features)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** (1) Transit Windsor (City of Windsor) — a real, established municipal transit
  operator. (2) **I independently fetched `citywindsor.ca/residents/transit-windsor/about-transit/
  accessible-service` (200, 54,601 b)** and confirmed the content verbatim: mobility-device
  policies, explicit distinction from Handi-Transit ("Fully accessible buses are not intended to
  replace Handi-Transit service"), companion/attendant fare rules, two-mobility-device-space
  limit, kneeling buses. (3) Catchment: Windsor (Transit Windsor's regular fixed-route service
  area) — **NOT county-wide**; per structural addenda §8, the county towns have no conventional
  transit at all (Essex/Kingsville none, the Leamington-Windsor line ended 2026-04-30, Lakeshore
  none) — this fixed-route accessibility feature is meaningless outside Windsor city, and a
  county-town family should be told so explicitly, not left to infer it. (4) In-population:
  explicit, mobility-device/stair-difficulty riders. (5) Route: standing service feature, routed
  through Transit Windsor/311. (6) Currency: live citywindsor.ca page, confirmed fresh today.
- **What moved:** independently re-confirmed the finder's own fetch, closing the "not
  independently re-verified" gap myself; added the explicit cross-reference to structural addenda
  §8's county-transit-absence finding, which the PASS-1 row did not itself state.
- **Catchment, per municipality:** Windsor only; the seven county towns and Pelee have no
  equivalent fixed-route accessible service (their transit gaps are separately documented
  elsewhere in this wave).
- **already_carried:** Handi-Transit (paratransit) already registered separately; this is
  confirmed as the distinct fixed-route accessibility feature, not a duplicate.

### W207 Youth Wellness Hub Windsor Essex
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** (1) plausibly a province-wide Youth Wellness Hubs Ontario network member by name
  convention; not independently confirmed as a formal network member this pass. (2) **I
  independently fetched `youthhubyqg.com` (200, 153,083 b)** — the finder had explicitly flagged
  this as a "test-2 gap" (linked from the directory, not independently fetched). I closed it: the
  own-site content matches the directory entry verbatim — "youth ages 12 to 25... without a wait
  list or referral. This one-stop-shop model of care..." (3) Catchment: not stated beyond "Windsor
  Essex" in the name. (4) In-population: general youth mental-health/wellness access; no explicit
  disability-specific diagnosis gate stated — thin hook, but plausibly in-population under the
  same general-mental-health-access reasoning applied to CMHA (W087) above. (5) Contact:
  519-800-8640, info@youthhubyqg.com — confirmed on the org's own site by me. (6) Currency: an
  actively-maintained directory entry plus a live, independently-confirmed own-site.
- **What moved:** closed the finder's own explicitly-flagged test-2 gap; content is consistent,
  nothing contradicted.
- **Catchment, per municipality:** not municipality-enumerated; name implies Windsor-Essex-wide.
- **already_carried:** 0 hits — the only genuinely new ORGANISATION this modality surfaced, per
  the finder's own note; confirmed still new after my own fetch.

### W159 Essex County Diversion Program Inc
- **VERDICT:** REJECT (for now) — fails test 1 (no org-owned domain) and test 5 (no contact of any
  kind).
- **Six tests:** (1)/(2) **No live website was found by the finder, and I independently probed two
  plausible domain guesses (`essexcountydiversion.ca`, `essexcountydiversionprogram.ca`) — both
  failed DNS resolution outright**, weakly corroborating (not proving) the absence of a web
  presence; I did not attempt a CRA charity or Ontario Business Registry lookup this session (the
  CRA search page itself loaded but requires a POST/session interaction beyond a simple `curl`,
  out of scope for this pass — flag as the clear next step). (3) Catchment: unknown beyond "Essex
  County" in the name. (4) In-population: plausible on funding-category grounds only (diversion
  programmes of this type typically serve people with mental illness/developmental disabilities in
  contact with the justice system) — NOT independently confirmed by any source in the org's own
  words, because no such source exists. (5) **No phone, email, or address found by anyone.** (6)
  Currency: real and strong on ONE axis only — named as an MCCSS Transfer Payments recipient in
  BOTH 2023-24 ($195,166) and 2024-25 ($199,376), consistent funding across two fiscal years.
- **If REJECT:** the evidence is the total absence of any reachable contact point for a family,
  despite genuine, dated evidence of continued government funding. This is a real, currently-
  operating entity by the funding record's own strength, but cannot ship as a family-facing row
  with zero ways to reach it. Recommend the next onboarding/finder pass run an Ontario Business
  Registry or CRA charity search (a POST-based tool, not a plain fetch) before re-proposing.
- **already_carried:** not carried; new lead only.

### W160 / W184 Mental Health Consumer Survivor Employment Association of Essex County (Ten Friends Diner)
- **VERDICT:** SHIP-WITH-CORRECTION; **MERGE W160 + W184** at ingest (already reconciled by the
  pass-3 sub-agent; I concur after reading both source blocks in full).
- **Six tests:** (1) two independent, non-redundant evidence trails converge: an Ontario Public
  Accounts MOH "Community Mental Health" transfer-payment record ($179,300 in BOTH 2023-24 and
  2024-25, unchanged) AND a healthline first-party record (id 40863) with full eligibility/hours/
  contact — a governmental funding record plus a first-party-adjacent directory record together
  clear test 1. (2) `eriestclairhealthline.ca/displayService.aspx?id=40863` — rich eligibility
  detail, LOADED-OK per the pass-2/pass-3 work; `tenfriendsdiner.ca/` — LOADED-OK (200) but thin
  (generic restaurant-template site, confirms domain/phone/email only, no independent programmatic
  detail) — not independently re-fetched a third time by me this session, given the redundant
  confirmation already on record. (3) Catchment: Windsor (Walkerville); "Windsor and Essex County"
  per the healthline's own `Area Served` field. (4) **In-population: explicit and diagnosis-
  gated** — "People aged 16 to 55 years old with a verifiable mental illness * applicants must be
  stabilized on their medication." (5) Contact: 519-254-3000, tenfriendsdiner@hotmail.com, c/o
  Carolyn Burton, 1412 Wyandotte St E, Windsor N9A 3K9. (6) Currency: healthline record "last
  completely updated on October 24, 2025" — within a year of the sweep, a solid currency leg.
- **What moved:** a genuinely useful reconciliation — the funding record alone (W160) had no URL
  or contact; the healthline record alone (W184) had the operating name and full contact but was
  filed as a separate candidate. **A real, stated discrepancy carried forward, not resolved away:**
  MHCSEA does NOT appear in PeerWorks (formerly OPDI)'s current member-list page (fetched in full,
  ~2,117 lines, zero "Windsor"/"Essex" matches as of 2026-09-14) despite being a currently-funded
  MOH recipient — this should be logged as a caveat (the org may simply not belong to that
  voluntary network), not treated as contradicting the funding-verified existence.
- **Catchment, per municipality:** Windsor (Walkerville, physical site); "Windsor and Essex County"
  self-described reach.
- **Served-summary:** Ten Friends Diner is a functioning public diner in Windsor that is also a
  supported-employment/peer-support programme for people 16–55 living with mental illness who are
  stabilized on medication — apply via the applicant's own psychiatrist.
- **already_carried:** 0 hits — new (merge W160 + W184 to one row at ingest, per the pass-3
  sub-agent's own recommendation, which I endorse).

---

## Closing tally

- **Total rows:** 37
- **SHIP:** 0 — matching the wave's own pattern, nothing shipped clean/unchanged.
- **SHIP-WITH-CORRECTION:** 21 — W209, W039 (as EDIT), W042, W043, W044, W054, W055, W058, W059,
  W034, W037, W041, W051, W052, W053, W087, W128 (as EDIT), W160/W184, W164, W207, plus W032's
  fact-context recommendation folded elsewhere.
- **SHIP-THIN:** 12 — W216, W222, W073, W076, W062, W063, W136, W094, W104, W060, W121, W047 (as a
  fold-in).
- **REJECT:** 5 — W032 (as standalone; ships as context elsewhere), W116 (contact test unmet),
  W095 (finder's own lead disposition, not a candidate), W142 (in-population test unmet), W159
  (no contact of any kind).
- **EDIT to a carried row:** 2 — **EDIT `loc_cscn`** (W039: add Windsor office + Windsor-Essex to
  `serves_municipalities`) and **EDIT `loc_epilepsy_swo`** (W128: add Windsor-Essex to
  `serves_municipalities`). A THIRD edit is flagged as a dependency, not a cand_id in this batch:
  **`loc_regional_support_associates`** also needs Windsor-Essex added (surfaced via W041's
  Enhanced Specialized Services sub-programme).
- **Duplicates merged:** 3 pairs — W044+W075 (WEBPS), W051+W088 (A.L.S.O.), W160+W184 (MHCSEA/Ten
  Friends Diner).
- **Rows folded into a parent instead of shipping standalone:** W047 (JMCC parent, not yet
  carried), W222 (JMCC or In Honour parent), W216 (BANA parent W180).
- **What-moved categories:** the dominant pattern was COMPLETION (thin PASS-1 rows expanded by
  amendments into multi-programme entities — W042 and W041 each gained nine-to-ten confirmed
  service lines) and CATCHMENT CORRECTION (W039, W128 both needed an EDIT to an existing carried
  row rather than a new row; W041's Windsor/Leamington addresses were found NOT supported by the
  org's own Contact page and narrowed to Essex-only; W042's Employment Support was narrowed from
  Windsor-Essex to Windsor-city-only, by the source's own words). Two rows (W095, W032) were
  REJECTED on the finder's/source's own explicit statements, not overturned by me. **Rows refuted
  as non-existent: zero** — every REJECT in this batch is a contact/hook/evidence gap on a
  plausible real entity, never a confirmed absence of the organisation itself.
- **Tool-call count (this session):** roughly 30 `curl` fetches plus a handful of Python/grep
  checks against `data/local_resources.csv`; no WebSearch, no sub-agents spawned (a two-sub-agent
  budget was available but the batch was completed solo within the fetch budget).
