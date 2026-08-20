# Halton — evidence dossier (BLIND PROTOCOL VALIDATION, session E0c)

**Wave:** E0c (not a wave — the go/no-go validation run) · **Slug:** `halton` ·
**SSM:** Regional Municipality of Halton (CMSM) · **Population:** 596,637 (2021) ·
**Run:** 2026-08-12 · **Researcher:** E0c session, 13 subagents

**This is not an onboarding dossier. It is a MEASUREMENT.** Halton was already built to the six-test bar in
June 2026. E0c deleted it from a throwaway, history-less copy of the repo — mechanically, via
`scripts/strip_area_for_blind_validation.py`, so the answer key is the diff and not an author's memory — and
then ran runbook §4 Phases A–H against the stripped copy as if Halton were new. The point was to find out
whether the method actually finds what exists, **before 41 unknown areas inherit its blind spots.**

---

## 0. The headline

| Class | In the answer key | Recovered | Rate |
|---|---:|---:|---:|
| **Local programs** | 14 | 14 | **100%** |
| **Local resources (Halton-only)** | 5 | 5 | **100%** |
| **Single-area interactions** | 2 | 2 | **100%** |
| **Crosswalk rows** | 4 | 4 | **100%** (geography spine ASSISTED — see §0.1) |
| **TOTAL ROWS** | **25** | **25** | **100%** |
| Cross-area catchment extensions | 6 | 6 | **100%** |
| Former-municipality alias tokens | 28 | 28 | **100%** |
| Joins | 32 | derived from their programs | n/a |

**Coverage grid: 28/28 cells dispositioned** (25 rows, 3 verified absences) —
`notes/coverage_grid_dispositions.csv`.

**Convergence: NOT reached.** Three discovery passes, none dry, and the adversarial critic still found seven
things afterwards. See §3 — this is the most important negative result of the session.

### 0.1 What was ASSISTED, stated plainly so the headline is not flattered

`validate_data.py`'s geography-authority check reads the committed MMAH snapshot, which stays in the blind
copy because the validator cannot run without it. So the blind run was **handed** each municipality's
official name, tier, designation and Service System Manager, and would have been refused had it written them
wrong. **The municipality names, `municipality_type`, `designation` and `service_area` fields are assisted,
not recovered.** Everything else in the crosswalk — the aliases, the DSO region, the home-care boundary, the
CTC, the school boards — was blind, and the aliases were deliberately blanked from the snapshot first.

Two further contaminations, disclosed rather than argued away:
1. **The session prompt itself** told the executor that the symmetry audit flags two Halton cells (no
   home-accessibility repair grant, no adapted recreation) and that the phone ledger holds two
   Burlington/Milton support-person lines. Those three facts were known before the run started.
2. **The stripper prints its own counts** ("programs 14 · local_resources 5 · …"), so the executor knew the
   size of the target, though not its contents. A weak signal, but a real one.
3. Adjacent-area rows legitimately name Halton (ErinoakKids "serves Peel + Halton + Dufferin"; the
   Ontario Health atHome **Mississauga Halton** region name). This is not leakage — it is exactly the
   situation a real wave meets, since Peel and Hamilton were onboarded first.

---

## 1. Geography resolved (Phase A)

| Municipality | Type | Designation | Service area | Former names carried |
|---|---|---|---|---|
| Oakville | lower_tier | Town | Region of Halton | Bronte, Clearview, Falgarwood, Glen Abbey, Kerr Village, Palermo, Sheridan |
| Burlington | lower_tier | **City** | Region of Halton | Aldershot, Alton Village, Brant Hills, Headon Forest, Roseland, Tyandaga |
| Milton | lower_tier | Town | Region of Halton | Beaty, Bronte Meadows, Coates, Dempsey, Harrison, Old Milton, Scott, Willmott |
| Halton Hills | lower_tier | Town | Region of Halton | Acton, Ballinafad, Georgetown, Glen Williams, Limehouse, Norval, Stewarttown |

All 28 alias tokens recovered. The Halton Hills, Milton and Oakville lists came back sourced (town history
pages, amalgamation records, planning-community lists). **Burlington's six came back UNSOURCED** — the agent
listed them and flagged that it could not verify them against a City page. That flag is correct behaviour
and is the one alias set a wave should re-source.

- **Non-coincident geographies:** DSO Central West Region (Sunbeam; Halton office 917 Nipissing Rd, Milton) ·
  **Passport agency is a DIFFERENT body — CWSDS, 53 Bond St Oakville** · CTC ErinoakKids (Halton/Peel/
  Dufferin) · school boards HDSB, HCDSB, CS Viamonde, CSC MonAvenir.
- **⚠ THE HOME-CARE BOUNDARY SPLITS HALTON.** Burlington → Ontario Health atHome **HNHB**;
  Oakville/Milton/Halton Hills → **Mississauga Halton**. Found independently by three separate passes.
- **The same seam appears again in the OHT layer** — Burlington OHT vs Connected Care Halton OHT
  ("Oakville, Milton and Halton Hills") — **and a third time in French-language health**, where the Centre de
  santé communautaire Hamilton/Niagara lists Burlington in its catchment and not the rest of Halton.
  *Burlington is on the Hamilton side of every health boundary and the Halton side of every social-services
  boundary.* An inventory built by sweeping "Halton" sources is systematically thin for Burlington.
- **Matcher exclusion-list diff: no new drops.** Halton adds no token that collides with an existing area.

---

## 2. Sources swept (the modality register) — and what each was worth

| # | Modality | Fetchability | Rows nobody else found |
|---|---|---|---|
| 1 | CMSM programme pages (halton.ca) | **Chrome BLOCKED** for halton.ca; WebFetch fine. **Site search is JS-only — `halton.ca/sitemap` (~400 flat URLs) is the productive index.** | Housing with Related Supports · Healthcare Bag Tags · Assisted Wheeled Cart · Meals on Wheels ("seniors **and adults with disabilities**") |
| 2 | Municipal sites ×4 | Chrome refuses burlington.ca but **allows haltonhills.ca** — the one site that needed it | Burlington's $575 ODSP-gated tax reduction · all four windrow programmes · the adapted-recreation set |
| 3 | 211 / community index (halton.cioc.ca) | `tresults.asp?TC=<code>` returns full unpaginated lists. **Keyword search is `results.asp?STerms=`** | Camelot, Jigsaw, Adults in Motion · Bob Rumball Milton · the three ODSP-ES providers |
| 4 | Funding aggregators | **Holland Bloorview's 2026 Funding Guide is the single richest aggregator** (79 entries) | KidSport Halton · Jumpstart Halton Hills chapter · St Vincent de Paul (13 conferences) · the OCF "Our Own Home Fund" |
| 5 | CTC / hospital / **school-board guides** | Every PDF needed `r.jina.ai` | **HCDSB Family Transition Guide** (five post-21 destinations with named agencies) · Halton FASD · **Halton Down Syndrome Association** · E.C. Drury + Trillium |
| 6 | Legal clinic | officelocator.mcss TLS-broken; 211ontario bot-walled | HCLS outreach clinics · Goodwill ODSP-ES · Oak Park year-round tax clinic |
| 7 | Geography | haltonhills.ca rebuilt, every old `.aspx` 404s | the home-care split · the shared specialized-transit intake office |
| 8 | **Agency snowball** (pass 2) | `r.jina.ai` cleared clburlington.ca and oakcl.org | **the highest-yield modality of the sweep** — Halton FASD Collaborative · TAY Coordinating Committee · HAND housing group · ROCK's true merged shape |
| 9 | **Local news + council reports** (pass 2) | **WebSearch REFUSES insidehalton.com.** `edmweb.halton.ca` is the best agenda system | **resolved HARP** · the CWSDS crisis · United Way dissolution · E-Z Taxi closure · **Project Lifesaver** · the HRCIF grant list as a programme index |
| 10 | **Provincial programme → local delivery agent** (pass 2) | ontario.ca 403s a plain fetcher; `r.jina.ai` clears it | **ROCK as CSP + CYMH lead agency** · **ErinoakKids as lead for three provincial programmes** · the ODSP-ES provider list from open data · ADP authorizers |
| 11 | Un-opened doors (pass 3) | see §5 | Storrie Velikonja (private FASD dx) · Care Connections hub · Silver Creek Place |

---

## 3. Convergence — the dry-pass record. **THE PROTOCOL DID NOT CONVERGE.**

| Pass | Modalities | New candidates | Verdict |
|---|---|---:|---|
| 1 | 7 (CMSM · municipal ×4 · 211 · funding · CTC/school · legal · geography) + 3 sub-passes | ~180 | not dry |
| 2 | 3 deliberately different angles (snowball · news/council · provincial→local) | **~90, including whole categories** | **not dry — and pass 2 found things pass 1 structurally could not** |
| 3 | targeted at the doors that stayed shut | ~14 new rows, mostly resolutions | bending, still not dry |
| **B2 critic** | fresh agent, frontier model, no access to the above | **20 holes, 7 genuinely new** | **not dry** |

**A flat curve from pass 1 would have been a finding about the sweep. This is the opposite finding, and it is
worse for the protocol: the curve never flattened.** Pass 2's three angles were not "more of pass 1" — the
provincial→local-delivery angle produced an entire layer (who runs each provincial programme in Halton) that
seven pass-1 modalities had not touched, and the snowball angle produced the richest artefacts of the whole
run. **The runbook's modality table was incomplete, and the stopping rule would have stopped too early had
pass 1 happened to come back thin.**

---

## 4. Row recovery, by row (the score)

### Programs — 14/14

| Answer-key row | Recovered as | First found by |
|---|---|---|
| `prog_halton_split` | SPLIT — Subsidized Passes for Low Income Transit | CMSM · geography · municipal · news |
| `prog_halton_hatch_housing` | HATCH — Halton Access to Community Housing | CMSM · provincial→local |
| `prog_oakville_care_a_van` | care-A-van (free since 2025-05-01) | municipal · geography · 211 · news |
| `prog_burlington_specialized_transit` | Burlington Specialized Transit (Handi-Van) | municipal · geography · 211 · news |
| `prog_milton_access_plus` | Milton access+ | municipal · geography · 211 · pass 3 |
| `prog_halton_hills_activan` | ActiVan | municipal · geography · 211 · news |
| `prog_oakville_recreation_connection` | Recreation Connection — $400/person/yr | municipal · funding · news · critic |
| `prog_burlington_rec_fee_assistance` | Burlington Recreation Fee Assistance | municipal · funding · news |
| `prog_milton_financial_assistance` | Milton Financial Assistance — ≤$300/person/yr | municipal · funding · news |
| `prog_halton_hills_rec_assistance` | Halton Hills Recreation Financial Assistance | **municipal only, via Chrome** — see §4.1 |
| `prog_halton_lifa` | Halton Low-Income Financial Assistance | CMSM · pass 3 |
| `prog_halton_housing_stability_fund` | Halton Housing Stability Fund | CMSM · provincial→local |
| `prog_halton_property_tax_increase_deferral_pwd` | Halton Tax Increase Deferral (PWD) | municipal → critic → news (By-law 21-26) |
| `prog_oakville_support_person` | Oakville Transit Support Person ID Card | municipal |

### Local resources — 5/5
`loc_cl_burlington` · `loc_cl_oakville` · `loc_cl_north_halton` · `loc_halton_legal` ·
`loc_halton_social_services` — all found, several times each.

### Interactions — 2/2
`int_halton_odsp_ow_split` (OW/ODSP is an explicit auto-qualifying category for SPLIT) and
`int_halton_odsp_ow_rec_referral` (OW/ODSP/child-care-subsidy recipients auto-eligible via the Halton Region
referral). **Both recovered — and the second was recovered MORE precisely than the live row states it:** the
blind run established that the referral is a *"Recreational Referral Form"* obtained from an OW / Child Care
Subsidy / Healthy Babies worker, that summer requests close **April 1**, and that **taking it makes a family
ineligible for Milton's municipal programme.**

### Cross-area catchment extensions — 6/6
Every one of `loc_oh_athome_hnhb`, `loc_woodview`, `loc_mch_autism_program` (→ Hamilton) and `loc_dsocwr`,
`loc_cwsds_passport`, `loc_erinoakkids` (→ Peel) was identified as serving Halton *and* an adjacent covered
area. **The blind run did not author a duplicate of any of them** — it named them as shared regional bodies,
which is the Phase B §2.11 behaviour the protocol asks for.

### 4.1 The one row that nearly went missing — and the false absence it produced

**Halton Hills' recreation fee assistance was recoverable by exactly one route.** Its canonical page is dead,
the Town's own camps page links to a 404, its site search returns an empty shell, and the surviving text
lives inside a **collapsed JavaScript accordion** on `/community-support`. Only the municipal-sites agent got
it, and only by driving Chrome and clicking the accordion open.

**The funding-aggregator agent, working fetch-only, concluded in writing: "The Town of Halton Hills has no
recreation fee-assistance programme of its own."** That is a measured false absence produced by a real
modality on a real page, and it is the single most useful thing this validation produced. Root cause:
**fetch-only modalities cannot see JS-gated content and will report it as absent.**

A second, opposite false absence: the 211 index concluded there is **no Down syndrome association for
Halton**; the school-board pass found the **Halton Down Syndrome Association** sitting on the SEAC of both
boards. The community index did not know; the school system did.

**A third, and the most consequential:** the 211 pass concluded there is **no adult dual-diagnosis provider
for Halton**. The critic found **St. Joseph's Healthcare Hamilton's Developmental Dual Diagnosis Program**,
whose stated catchment names Halton — invisible because it lives on the *Hamilton* healthline.

---

## 5. Fetchability register (the asset E2 inherits)

**Two techniques were worth more than any single row:**

1. **`r.jina.ai` — and the scheme matters.** `https://r.jina.ai/https://host/...` returns 200;
   `https://r.jina.ai/http://...` returns **422 every time**. This one detail cracked `oakcl.org` and
   `ldahalton.ca` after both had 403'd across three earlier passes. It also unlocked **every PDF in the
   sweep** — direct PDF fetches return unparsed binary in this environment.
2. **Recovering a CIOC directory's search parameter.** Fetch `<host>/pages/search-widgets` with the prompt
   *"reproduce every embeddable HTML snippet character for character, including form action URLs and input
   name attributes."* That exposed `results.asp?STerms=…`, the `CMID` community codes and `CMType=L`.
   **The same page fetched with a summarising prompt, or through r.jina.ai, loses the form attributes.**

| Host / class | Behaviour |
|---|---|
| halton.ca | **Chrome refuses the domain**; WebFetch fine. Site search JS-only → use `/sitemap` |
| haltonhills.ca | Rebuilt: every old `.aspx` 404s. **Chrome ALLOWS it** (and it is the one site that needs a browser). PDFs 404 on the public host but work via the CMS origin `haltonhills.ic12.esolg.ca` |
| burlington.ca | **Chrome refuses**; WebFetch fine |
| oakcl.org · clburlington.ca · acclaimhealth.ca · oasisonline.ca | 403 to a plain fetcher; `r.jina.ai` clears all except… |
| ldahalton.ca `/information-and-resources/` | 403 three ways — and the site is frozen at **2016**. **Retire it; the org is now the Centre for Diverse Learners** |
| haltonfasd.ca | **ECONNREFUSED at the IP from datacentre egress; two independent CORS proxies also failed at the origin.** The host blocks datacentre IPs — it is not down. Content recovered only via halton.cioc.ca + hnhbhealthline |
| ontario.ca · canada.ca · all PDFs | 403 / binary to a plain fetcher; `r.jina.ai` clears |
| 211ontario.ca / 211central.ca | Bot wall ("Verification") + CAPTCHA. Only pre-indexed record URLs readable |
| one.halton.ca (the 311 intake portal) | **TLS failure** |
| officelocator.mcss.gov.on.ca · apsao.org · attorneygeneral.jus.gov.on.ca | **Expired / unverifiable certificates** |
| web.archive.org | Not fetchable by this toolchain (`archive.org/wayback/available` API is) |
| **insidehalton.com** | **WebSearch refuses the domain outright.** The Oakville Beaver / Burlington Post / Milton Canadian Champion are effectively **unsearched, not searched-and-empty** |
| eSCRIBE (Oakville, Halton Hills) | JS-gated; `pub-burlington.escribemeetings.com` is DNS-dead. **No AAC minutes reached for any of the five councils** |
| `edmweb.halton.ca` (OnBase) | The best agenda system — DDG-indexed |
| WebSearch | **200-call session cap hit by six separate agents.** DuckDuckGo HTML fallback CAPTCHAs after ~4 queries |

### Dead or hijacked domains still published on live Halton pages
- **`haltonsupportservices.ca` → a payday-loan affiliate site.** Still published by the Halton Down Syndrome
  Association as the link for Halton Support Services. Live URL is `cwsds.ca/our-services/halton-support-services/`.
- **`radiuscys.ca` → an online-casino affiliate site.** Still the URL in Community Living Burlington's directory.
- **`respiteservices.com/Halton` — non-operational since 2025-04-01**, still linked as live from CLB's
  Community Resources page.
- `nelsonyouthcentres.com` → ROCK (merged 2022) · `communitylivingoakville.org` → `oakcl.org` ·
  `christianhorizons.org` → Karis · `ldahalton.ca` → Centre for Diverse Learners.

---

## 6. Adversarial critic (Phase B2)

Fresh agent, frontier model, no sight of the finder passes. **20 holes; 7 genuinely new after ten prior
passes.** Full record: `notes/dossiers/halton_critic_report.md` (this file, §7).

Its structural criticisms are more valuable than its rows and are reproduced in §7. One line belongs in the
runbook verbatim: *"An inventory that is silent where the landscape is empty cannot be distinguished from one
that didn't look."*

---

## 7. Genuine finds the real data lacks — the free adversarial payoff

These are **real Halton gaps**, found because the area was re-swept from scratch with a better method than
the one that built it in June 2026.

### 7a. Programme-class gaps (candidates for slice-only adds)
1. **HARP — Halton Accessibility Repair Program.** Grant ≤$5,000 + forgivable loan ≤$10,000 (forgiven
   10%/yr over 10 years) for ramps, stair lifts, bathroom modifications. Income ≤$98,500, property value
   ≤$913,615. **The symmetry audit's `home_accessibility_repair` flag for Halton — closed.** Live but
   unadvertised: the public page 404s and a contractor's 2018 page says it ended, but the Region's own 2025
   Accessibility Plan update (dated 2026-06-02) records it delivering and the 2025-09-19 OPHI release
   allocates $70K to homeowner repairs. **PHONE 311 before shipping.**
2. **Adapted / inclusive recreation in all four municipalities** — the symmetry audit's second Halton flag,
   also closed, and it is a rich cell: Oakville's Aquadapt and free-PSW-admission rule, Burlington's Rec
   Connections at 1:4 (with an explicit "1:1 is not available"), Milton's ICAN free town-paid inclusion
   workers and KidsCAN CAMP, Halton Hills' Rec Partners and Friday Activity Night (20+).
3. **Burlington's $575 Low-Income Property Tax Reduction**, gated on ODSP income support — with DTC and
   CPP-D explicitly *not* qualifying. Distinct from, and stackable with, the regional deferral we carry.
4. **Windrow / snow clearing, all four** — Oakville priority registration, Burlington's 50% cut (approved
   2026-06-25), Milton's $69, Halton Hills routing to Links2Care. The `snow_or_yard_assistance` cell.
5. **Halton Hills Taxi Scrip** — $20 face value for $12, ActiVan members only. **Now degraded: E-Z Taxi,
   which handled ~60% of scrip trips, closed 2026-06-30.**
6. **Milton Transit's 100% SPLIT top-up** since January 2025 — Milton matches the regional subsidy so
   eligible low-income riders pay nothing. A four-way divergence we currently render as one regional rule.
7. **Public-health dental (Halton delivery)** — Healthy Smiles Ontario with **automatic enrolment via ODSP
   and ACSD**, OW Adults dental 18–64 (call 311 *before* the appointment). Note the trap: the OW adult stream
   does **not** cover ODSP recipients, whose dental runs through Accerta at any participating dentist.
8. **Housing with Related Supports** — 24-hour residential care explicitly naming people with developmental
   disabilities (Bethany Residence Burlington, Millhouse Resthome Acton).
9. **Healthcare Bag Tags** (40 free/yr for incontinence and medical waste) and the **Assisted Wheeled Cart
   Collection Service** — small, municipal, disability-specific, and exactly the class of row that proves an
   inventory went past the brochures.
10. **Project Lifesaver Halton** (police radio-tracking bracelet, $400 + $60/yr, **subsidies via Halton
    Region**) and the **HRPS Vulnerable Person Registry** — the wandering/elopement layer, entirely absent.
11. **Project SEARCH Halton, TWO sites** — Oakville Trafalgar Memorial (HDSB + CL Oakville) and Milton
    District (HCDSB + CLNH): a full internship year for students **18–21 with an intellectual disability**.
    Squarely the transition JTBD.
12. **CLNH Emergency Respite Home** — emergency housing for adults with developmental disabilities,
    HRCIF-funded $264,117 in 2025.
13. **COAST Halton 24/7 crisis line (1-877-825-9011)** for 16+, and **ROCK's 24/7 line (905-878-9785)** for
    under-18s. *The actual 2am answer, with the honest caveat that COAST is a mental-health team whose fit
    for non-verbal crisis is undocumented.*
14. **Ontario Works funeral and burial assistance** via Halton Region — with the operational fact that saves
    a family: **arrange it before signing a funeral contract.**
15. **Burlington's free municipal parking** for accessible-permit holders — the only municipal parking
    benefit in Halton (Oakville explicitly states holders must still pay).

### 7b. Provider-class gaps
**ROCK** is entirely absent and is Halton's designated **Child & Youth Mental Health Lead Agency** *and*
**Lead Coordinating Agency for Coordinated Service Planning**, with seven sites, a 24/7 crisis line, the OAP
Urgent Response Service and the FASD clinic. **CWSDS** is carried only as the Passport agency — its
dual-diagnosis service, 4-bed STATE unit, 11 supportive-living homes, Justice Coordinators and 10-bed respite
house are unmodelled. Also missing: **ErinoakKids' SmartStart Hub and Family Support Fund**
(≤$3,000 equipment) · **Halton FASD Collaborative** (31 agencies, diagnostic clinic 2–25) · **Karis
Disability Services** · **Bob Rumball Milton** · three adult day programmes (**Adults in Motion, Camelot,
Jigsaw**) · **Links2Care** and its ten-agency **Care Connections** hub · **Acclaim Health** · **Central
Registry** · **The Darling Home for Kids** · the four **ODSP Employment Supports** providers · **Halton Down
Syndrome Association** · **Centre for Diverse Learners** · **St. Joseph's Hamilton Developmental Dual
Diagnosis Program** · four **Special Olympics** communities · **KidSport Halton** · **Oak Park Neighbourhood
Centre** · the **ODSP Burlington office** — the only one for all four municipalities.

### 7c. Corrections to rows we already ship
- `prog_burlington_rec_fee_assistance` — the live row misses that eligibility widened to **LICO + 25%** and
  that approvals now last **two years** (enhanced 2025, publicised March 2026).
- `prog_milton_access_plus` — the live row says *"Fare not published on the program page — re-verify."*
  **Resolved:** the fare is the conventional Milton Transit fare, **cash $4.25 effective 2026-01-02**, and
  **SPLIT covers 100% for eligible Milton residents since 2025.**
- Any row citing **United Way Halton & Hamilton** is stale — it dissolved into United Way Golden Horseshoe
  on 2026-04-01. This is a **permanent** change: the body no longer exists under that name.

### 7c-bis. Labour disruption and service turmoil — DO NOT bake this into rows (owner ruling, 2026-08-12)

The run surfaced real operational turmoil at Halton agencies: CWSDS emptied five group homes in October 2025
with no announced return date as of March 2026, and was struck 2025-11-19 → 2026-03-18 (a resident died,
another was assaulted); a broader Ontario community-services strike was still running on 2026-08-10; and
Community Living Oakville was in a legal strike position on 2026-05-23.

**None of this belongs in a row.** Layer 1 records the **persistent state of the landscape** — the agency
exists, delivers this service, at this address, on this phone. A strike is a temporary impact on an
organisation that still exists, and writing "capacity may be impaired" into a row means a caregiver reading
it in 2027 is told about a dispute that ended a year earlier. **Do not withhold a row, downgrade its
confidence, or hedge its prose because of a labour disruption.**

**The dividing line is permanence, not severity:**
- **Permanent → correct the data now.** United Way Halton & Hamilton dissolved (2026-04-01) · E-Z Taxi
  *(Precision correction 2026-08-19, W0 Part 2 Hamilton sweep: "dissolved" was the wrong verb — UWHH MERGED into United Way Golden Horseshoe; the local presence survives under the UWGH umbrella, same office/phones/CEO, catchment explicitly including Hamilton and Halton. The operative rule stands — do not cite the old corporate name as a standalone body — but the successor is live and referrable.)*
  *(Second precision pass 2026-08-20, Hamilton build verification batch D: the 08-19 note's own 'survives at uwhh.ca' claim was WRONG — uwhh.ca is legacy infrastructure (separate host, © 2024, no merger notice). Repoint every reference to **uwgh.ca**, which now states the merger first-party and runs the inaugural 2026-2027 campaign. hipinfo.ca — the original corroborating leg — timed out HTTP 000 on 2026-08-20; the merger no longer depends on it.)*
  closed (2026-06-30) · respiteservices.com ceased operating (2025-04-01) · Christian Horizons renamed to
  Karis · Nelson Youth Centres merged into ROCK · Learning Disabilities Association of Halton is now the
  Centre for Diverse Learners.
- **Temporary → not a row edit.** Strikes, staffing shortages, a paused intake, a waitlist that closed
  this quarter.
- **Ambiguous-but-dated → a refresh trigger, not a row edit.** The CWSDS group-home consolidation is the
  live example: it may prove permanent or may reverse. It is carried here, with its date, so **E2's refresh
  method picks it up on the next pass and re-verifies** — which is the mechanism the freshness commitment
  already exists for. If the homes have not reopened by then, *that* is when the rows change.

**Why this matters beyond Halton:** at 47 areas, a run that hedges every row touched by a current dispute
produces a landscape that reads as uncertain everywhere and is stale within months. The refresh path is the
right instrument for time-varying facts; the onboarding path is for what is durably true.

### 7d. Verified whole-community absences (each a grid disposition, not a blank)
No equipment loan cupboard anywhere in Halton (reached independently by two modalities; twelve commercial
retailers, zero charitable lending) · **no French-language developmental-service provider, and Halton is not
a designated area under the French Language Services Act** · no Indigenous health access centre or friendship
centre (the nearest catchments name Hamilton/Brantford/Niagara and exclude Halton) · no in-region sedation
dentistry for adults with a developmental disability (Mount Sinai Toronto referral only) · no Halton-local
aging-caregiver future-planning programme · no Halton trusteeship or Henson-trust service — **and the
region's own directory returns zero results for "trusteeship", "Henson", "conductive education" and
"elopement"** · **Easter Seals Ontario and March of Dimes both require a *physical* disability**, so the two
most-cited equipment charities in Canada refuse this population outright · an **18+ cliff** across every
charitable respite and equipment subsidy reaching Halton.

---

## 8. Phone ledger

The blind run **independently rediscovered the two standing ledger lines** — Burlington and Milton publish no
support-person fare rule on conventional transit though AODA IASR s.68 requires one. Three new lines:

| Row | Missing fact | Why phone-only |
|---|---|---|
| HARP | Is it accepting applications in 2026-27, and on what terms? | Public page 404s; the only evidence is a council report and an OPHI allocation |
| APSW | Which agency, if any, delivers Adult Protective Service Worker in Halton? | **Genuine negative after ~30 searches across two agents.** No Ontario page lists APSW agencies; 211 returns APSW records for five other regions and none for Halton; APSAO has no Halton chapter. Ask DSO Central West, 1-888-941-1121 |
| ActiVan | The cash fare | $4.00 appears in a snippet; no live page states it and the directory record **deliberately declines** to |

---

## 9. Timings — the input to E2's capacity model

| Activity | Wall-clock | Agents | Notes |
|---|---|---|---|
| Phase A geography | ~11 min | 1 | ran in parallel with the rest of pass 1 |
| Pass 1 (7 modalities + 3 sub-passes) | ~18 min | 10 | fully parallel |
| Pass 2 (3 angles) | ~22 min | 3 | fully parallel |
| Pass 3 + critic | ~22 min | 2 | fully parallel |
| **Total discovery** | **~75 min wall-clock** | **13** | ~1.7M subagent tokens, ~1,240 tool calls |
| Synthesis, grid, scoring, dossier | ~35 min | 1 (executor) | |

**Discovery is embarrassingly parallel and cheap in wall-clock; verification and synthesis are not.** The
binding constraint was not finding things — it was the executor reading 13 long reports and reconciling their
contradictions. **That is the number E2's capacity model should be built on**, not the discovery time.

**Hard limit discovered: the WebSearch 200-call session cap was hit by six of the thirteen agents.** At wave
scale (5–7 areas at once) this will bind hard. Agents that hit it fell back to `lite.duckduckgo.com` and
direct URL probing, which worked but cost depth.

---

## 10. Sizes

Unchanged — this run shipped no rows. Core 231,534 tokens; Halton slice 19,251; deepest slice hamilton 29,882.

### 11b. The 23 E0d candidates W0 did NOT ship — the remaining Halton backlog

Recovered 2026-08-17 from `notes/e0d_pool/` (see its README for how, and why the pool nearly
went missing). Of E0d's 102 adjudicated-shippable candidates, ~79 are covered by the 46 rows
W0 shipped. These 23 are not. **Fourteen are worth building; nine are not, and saying which is
which is the point of this list** — an unfiltered backlog is how Project Lifesaver survived
three sweeps.

| id | candidate | W0 disposition |
|---|---|---|
| X010 | Community Participation Supports (CPS) — Day-program-style community engagement supports | SHIP |
| X041 | Rolling Horse Community Cycle Shop ("Buddy Bike" program) — Tandem bikes for riders with autism, Down syndrome | SHIP |
| X043 | Host Family / LifeShare — Provincial LifeShare program, home-sharing for adults with developmental disabilitie | SHIP |
| X057 | Inclusion Support Program — Summer Camps (Halton Hills) — 1:1 camp support person, $100 initial payment | SHIP |
| X087 | One Stop Talk — Same-day walk-in/call-in youth counselling, delivered by ROCK & Woodview | SHIP |
| X110 | CNIB Free Transit Fare — Milton Transit — CNIB-card holders ride free | SHIP |
| X120 | The Lunchbox Café (CLNH social enterprise) — Café/catering social enterprise run by CLNH | SHIP |
| X125 | T.I.M.E. Program (Together In Movement and Exercise, Halton Hills) — Physiotherapist-designed balance/mobility | SHIP |
| X174 | Super Ability Crew — Grassroots group of youth/adults w/ intellectual/developmental disabilities; Sports+Art c | SHIP |
| X177 | Adapted Programs (Milton) — Smaller-group/higher-ratio recreation stream for people with disabilities | SHIP |
| X182 | CHAMPS Multi-Sport (Halton Hills) — Group multi-sport program for adults with exceptionalities | SHIP |
| X229 | Monarch House — Speech/language/communication clinic (autism-focused chain) | SHIP |
| X244 | Project Autism Canada — Autism advocacy org; runs Super Ability Crew (#226) and HYDAC (#227) | SHIP |
| X273 | OAP — Caregiver-Mediated Early Years Program (CMEYP) — No single confirmed regional lead; delivered locally by | SHIP |
| X007 | SMILE Canada — Accessibility Fund — Therapies, adaptive equipment, respite for ages ≤30, household income ≤$70 | PHONE — SMILE Canada's Halton catchment could not be confirmed; already on the ledger |
| X019 | Autism Job Club — Autism-specific employment support resource | THIN — catchment unverified even by the judge |
| X060 | Kerry's Place Autism Services — Autism residential & support services | DEFERRED — Kerry's Place already has a row for toronto+york; adding Halton is a reclassifying edit (full gate, §4A) |
| X080 | O'Connor MacLeod Hanna LLP — Alexander J. Parr — Henson trusts, RDSP planning, POA, trust deed drafting | OUT OF SCOPE — a private law firm is routing knowledge, not a row |
| X090 | Mobility Aids & Assistive Equipment (Halton) directory listing — Curated list of ~10 commercial mobility-equip | OUT OF SCOPE — a directory of ~10 commercial retailers; E0c already recorded 'no charitable lending cupboard in Halton' as a verified absence |
| X123 | Halton Respite Services (respiteservices.com/Halton) — Online respite-worker registry/booking, operated via CW | DEFUNCT — respiteservices.com ceased 2025-04-01; the judge could not know |
| X130 | Adults in Motion (Oakville location) — Adult day program: work-skills, community volunteerism | ALREADY SHIPPED — the name-matcher missed it (our row is 'Adults in Motion — Oakville') |
| X136 | HAND — Housing Alternatives New Directions — Facebook group for families pursuing alternative/independent hous | OUT OF SCOPE — a Facebook group |
| X278 | Canadian Red Cross volunteer driving pool — Volunteer driver program | UNCONFIRMED — the judge could not confirm Red Cross still runs it in Halton |

**⚠ SUPERSEDED THE SAME DAY — the fourteen are RESOLVED, not deferred.** This paragraph was
written before the budget was raised, and it said the items would wait for W0's second deploy
because Halton's slice was at 46,660 against a 50,000 hard fail. The band was then raised to
60K/80K on the first measurement of a completed area, and `6f7d3bc` shipped the batch the same
session: **12 of the 14 became rows; the other 2 were stopped by verification** — Rolling Horse's
Buddy Bike as an ABSENCE (see §11a) and T.I.M.E. to the phone ledger on two counts (it is for
balance/mobility conditions, not developmental disability, and it is missing from the Town's live
catalogue). W0 Part 2 re-checked `data/` directly: all 12 are present in the Halton slice.
**The Part 1 DONE record's "14 recovered Halton candidates are verified and unbuilt" line is
therefore stale, and Part 2 corrects it in the plan.** Recorded rather than quietly fixed because
a stale "what is left" note is how a session does the same work twice. Highest value among them: LifeShare/Host Family home-sharing at CL
Burlington, Milton's Adapted Programs (a separate 1:3-to-1:1 disability stream, distinct from the
ICAN inclusion supports W0 shipped), the Halton Hills camp inclusion support, CNIB free fare on
Milton Transit, and One Stop Talk's same-day youth counselling.

## 11. W0 — the shipping pass (2026-08-17)

Halton's local tier: **25 rows -> 83**. Slice 19,127 -> 54,091 real tokens. Core byte-identical
throughout, so the whole batch ships slice-only on a narrow gate.

### 11a. What verification changed — the finding that matters more than the rows

The W0 block called Halton "a shipping job, not a research job — nothing new needs finding."
That is true of the FINDING and false of the FACTS. Roughly a quarter of the backlog's claims
were wrong, and **two of them would have sent families to programmes that no longer exist**:

| Claim, as the backlog carried it | What verification found |
|---|---|
| Project Lifesaver Halton, $400 + $60/yr, subsidies via the Region | **ABSENT.** Four independent checks converge: the halton.ca URL dissolves into its parent, the HRPS URL 404s, the fully-enumerated HRPS services menu omits it, and the community-index record carries the directory's own retirement disclaimer. The live answer is the Vulnerable Person Registry |
| Rolling Horse "Buddy Bike" free tandem loan | **ABSENT.** Nothing on the shop's own site, its FAQ, or a directory record updated March 2026; the only support was a dead link on a non-canonical domain |
| COAST "is explicitly not an emergency service" (E0d's critic, correcting E0c) | **Half right, and the half matters.** That disclaimer belongs to the Mobile Team. The phone line IS answered 24/7 by a live crisis worker. E0c and E0d were each half right and neither row was safe |
| care-A-van "free to all riders since 2025-05-01" | **Refuted.** The existing row ("free for registered adult users with PRESTO") was already correct; "all" meant all registered customers |
| Halton Region's recreation stream is "children 0-18 only" | **Refuted.** Recreation Connection admits childless adults and ODSP recipients |
| Burlington's "Rec Connections", 1:4, "1:1 explicitly not available" | **The name does not exist.** The programme is "Accessible Recreation"; "Recreation Connection" is the REGION's fee-assistance stream. No source says 1:1 is unavailable — they are silent, which is a different claim |
| "Rec Partners" (Halton Hills) | **Does not exist** in any Halton Hills source |
| The four ODSP Employment Supports providers | **Retired model.** Employment Services Transformation replaced it; Fedcap Canada is sole SSM |
| St. Joseph's Developmental Dual Diagnosis serves "Halton" | **City of Burlington only.** The wrong label sends three municipalities to a service that will not take them |
| KidSport Halton | **No disability hook** (LICO+30%). Routing knowledge, not a row |
| Friday Activity Night "20+" | **20-35, 1:10 ratio, sited in Acton** |
| LIFA hospital bed cap "$3,600" | **$3,000 standard; $3,600 is the BARIATRIC tier** |
| OW funeral and burial assistance | **A LIFA benefit, not OW-recipient-only** |
| CLNH "Emergency Respite Home", HRCIF $264,117 | Operating name is **SafeBed**; catchment is **Halton Hills + Milton only**; the dollar figure could not be confirmed and is not carried |
| CHAMPS "ages 20-35" | Traced to a search synthesis, never a Town page. **Not carried** |
| Milton "Adapted Programs" = ICAN under another name | **Genuinely separate.** Milton's own page: "ICAN Support is not required for adapted programs." Both ship |

**The lesson for W1 and W2, stated plainly: an adjudicated backlog is a list of LEADS, not rows.**
E0d's judges ruled mostly from each candidate's own description — their own last column reads
`no-judged-from-description`. The refutation rate above was measured against the BETTER-curated
half of the pool (E0c's, at 92.3% adjudicated precision). Budget verification time accordingly;
it is not a formality and it is where the defunct programmes get caught.

### 11c. Deferred, declared, not forgotten

- **Karis Disability Services' Halton catchment** and **Darling Home for Kids' province-wide
  reach** — both are `serves_municipalities` edits, which is a RECLASSIFYING edit and a full gate
  under §4A. This batch stayed slice-only deliberately.
- **One Stop Talk should be promoted to CORE.** It is genuinely province-wide (free, same-day,
  0-17, no referral) and is scoped to Halton here only to keep this batch narrow. Every area's
  families should see it. Jurisdiction change = full gate.
- **The Centre for Diverse Learners serves Hamilton too**; only the Halton half is carried.
