# County of Simcoe — evidence dossier (W0 Part 2 retro sweep, 2026-08-19)

**Status: SWEPT · THREE ADVERSARIAL CRITIC PASSES · ✅ ACCEPTED FOR BUILD WITH DECLARED RESIDUE** (coordinator's ruling, 2026-08-19 — verbatim at §9h). No rows built, no `data/` edits, no golden gate: this is a research + critic deliverable and the build is a separate, gated session.
No rows built, no `data/` edits, no golden gate. This is a research + critic deliverable.

Pool: `notes/w0p2_pool/simcoe/` (~1.4 MB, uncurated, with hunt records).
Consolidated register: `notes/w0p2_pool/simcoe/simcoe_pool.csv` — **308 candidates (S001–S308)**,
re-derivable at any time via `build_simcoe_register.py`. Grown append-only: S277+ are the
francophone gap-filler and the critic's own findings, folded in with **zero ids lost** and only two
deliberate in-place corrections (S017's title, S267's disposition).

---

## 0. The headline

| | |
|---|---|
| Modalities run | **8 measured + francophone gap-filler + library axis + 3 adversarial critics = 12 files** |
| Agents | 10 finders + 15 declared sub-agents (4 more **refused** by a concurrency limiter, 1 **killed** mid-run) + **3 Fable critics** = **28** |
| Tool calls (self-reported, comparable to E0c/E0d) | **~1,430** across 28 agents (see §7 — a BOUND, not an efficiency) · **~53% of E0c's 2,715** · circuit breaker (~2,400) **not tripped** |
| Candidates surfaced | **348** (S001–S348), consolidated and committed; grown append-only across four loops with **0 ids lost, 0 name drift** |
| Dispositions | **158 SHIP · 71 NEEDS-VERIFICATION · 48 DEPTH · 41 ABSENCE · 20 OUT-OF-SCOPE · 6 ALREADY-SHIPPED · 4 PHONE** |
| Verification queue | **82 of 308 raw (27%)** vs Toronto's 508 of 731 (**70%**) — but the raw metric over-counts (**ADJ-14**). By kind: resource 22 · provider 18 · **absence 17 (no prose by definition)** · program 14 · correction 11. **The ACTIONABLE queue is 6 records, and only 2 are real gaps** (S095 Temporary Care Assistance, S277 CHIGAMIK); two more need catchment rather than eligibility, and two are income-only recreation subsidies that ADJ-06 rules ship *because* they have no disability gate. |
| Coverage cells **settled with evidence** | **all five that were open** — see §4a. ⚠ Their dispositions are **not yet written**, so `audit_coverage_symmetry.py` still reports all five as UNDISPOSITIONED. That is correct: writing a disposition is a build action, and this sweep is research + critic. §4a is the handoff. |
| Row corrections proposed | see §2 — including **17 rows that under-claim their catchment** |
| Critic verdicts | **5 → 3 → 3 finds** against a ≤2 bar. Never met on the letter; **closed on the measured trend** — whole-axis holes → residue finds → institution-tail finds + artefact drift. **§9h** |

**Simcoe carried 27 local rows (12 programs + 15 organisations) against Halton's 83 at the bar.**
The gap is real and large. But as in Toronto, the most valuable output is not the new rows — it is
what is **wrong** in the rows we already ship, and one structural defect in how the area is modelled
at all.

---

## 1. ⏰ The findings with dates on them

**1. Barrie's disability property-tax deferral closes 2026-08-31 — twelve days after the sweep — and
it must be re-applied for EVERY YEAR.** Quoted: *"available to any property owner aged 65 or older
and/or **any individual who is currently receiving benefits under the Ontario Disability Support
Program**"*, and *"A new application must be completed each year by August 31."* No age floor on the
ODSP route. Found independently by the orchestrator (browser, off the sitemap) and by finder 03
(from the property-tax silo), with identical transcription — finder 03 adds the page's own stamp,
*Updated: February 12, 2026*. This is the same class as Toronto's Fair Pass being 13 days from
making our row wrong.

**2. Orillia's transit fares are a time-limited reduction.** *"Through the affordable transit
initiative, reduced fares are currently in place **until March 31, 2027**."* A universal reduction,
**not** income-tested — so it does not fill `low_income_transit_fare`, and must never be presented
as though it does. A fare figure with a published end date should not ship without one.

**3. Empower Simcoe's Respitality is CLOSED for this cycle.** *"Applications are now closed for
2026."* Ship it with the closed status and a refresh trigger, exactly as Toronto's air conditioner
was handled.

**4. Ontario Renovates is ALIVE here — the Toronto-analogue question, answered.** Toronto's
equivalent was discontinued c. March 2024 and kept a live-looking page for two years. Simcoe's is
funded: **$250,000 for 2026-04-01 → 2027-03-31**, approved by County Council 2026-06-23, with the
Province confirming COCHI/OPHI by letter dated 2026-05-25. Two caveats logged: the budget descriptor
does not name accessibility, and 2026-27 is the **penultimate year of a nine-year cycle** → re-verify
trigger mid-2027.

---

## 2. ⚑ The structural finding: Barrie and Orillia are modelled as an afterthought

**This is the most consequential thing the sweep produced, and it is about our own data.**

### 2a. Matching works. The prose under-claims.
Measured, not assumed: `areas_in_text("I live in Barrie")` → `['simcoe']`, and
`build_locale_matcher.py` says in its own words that the separated cities *"reach the data only
through `shard_classify.SEPARATED_CITY_SERVICE_AREA` and group into the Simcoe slice."* **A Barrie
caregiver does reach the Simcoe slice today.**

### 2b. But their crosswalk rows are empty, and nothing notices
`data/geography_crosswalk.csv` carries Barrie and Orillia as **spine rows from session S1**:
`service_area`, `cmsm`, `dso_region`, `oh_athome_region`, `ctc_name`, `school_boards`,
`everyday_names` **all blank**, `covered` = **false**. The served artefact renders
`# geography_crosswalk (16 rows)` for an **18-municipality service area**.

**The routing bypasses the crosswalk — which is exactly why the blank rows went unnoticed. Nothing
routes through them, so nothing breaks when they are empty.** The defect is what the family then
*reads*: no DSO, Passport, CTC, home-care or school-board routing record for the area's two largest
cities.

### 2c. And 17 served rows under-claim their catchment
Measured against `data/`: **16 rows carry the complete 16-member list and omit both separated
cities** (`loc_karis` · `loc_dso_central_east` · `loc_ctn_simcoe_york` · `loc_ysan` ·
`loc_catulpa_passport` · `loc_empower_simcoe` · `loc_simcoe_legal_clinic` ·
`loc_county_simcoe_social` · `loc_cnsc_central_east` · `loc_kinark_central_east` ·
`loc_rvh_childrens` · `prog_simcoe_linx_plus` · `prog_simcoe_subsidized_housing` ·
`prog_simcoe_ontario_renovates` · `prog_simcoe_discretionary_benefits` ·
`prog_simcoe_linx_support_person`), **plus `loc_oh_athome_nsm`** = **17**.

**⚠ And five more rows must NOT be touched** — `loc_class_south_simcoe` · `loc_clh_dss` ·
`loc_e3_community` · `loc_community_reach` · `prog_sgb_transitplus` are genuinely sub-county, and a
blanket pass would corrupt all five. **17 individually-sourced edits, not one sweep.** Finder 05
independently reached the same caution about the two LINX rows, and it is live: Barrie and Orillia
both run their **own** specialized transit, so LINX PLUS+ may deliberately not serve door-to-door
inside them.

**This is the Karis lesson in reverse** (runbook item 6: area-by-area onboarding creates catchment
errors on carried rows — Karis was scoped Hamilton-only while serving eleven areas). Same cause — a
catchment written from the area being onboarded rather than from the body's own published reach.
**~18% of one provider sample there; 17 of ~22 Simcoe-scoped rows here.**

### 2d. Gate consequence, flagged rather than decided
`covered` flips drive derived area enumerations that render into **CORE**, so filling the two spine
rows rewrites every user's prefix → **FULL gate**, plus a coverage-count change that
`check_coverage_sync.py` will enforce. **Whether `covered=true` is the right encoding at all is an
owner call**; that the regional-body columns are blank is unambiguously wrong either way.

---

## 3. What verification changed — in both directions

### 3a. Confirmed, not corrected (recorded because a confirmation is a result)
- **The OH atHome 13/3 split**, re-verified against Ontario Health atHome's **own postal-code lookup
  API** (`hccss-prod-func.azurewebsites.net/api/FindMyRegion`, read off a JS-only page in a browser;
  a bare FSA returns empty — send the full 6-character code). 21 postal codes tested.
- **Independently corroborated from a second direction:** a Red Cross record states its catchment as
  *"north of Hwy 89"* — which describes exactly the same set. Two methods, two sources, one line. And
  "north of Highway 89" is how a family in Alliston will actually recognise which side they are on.
- **One noisy data point deliberately NOT written as a correction:** `L9R 1V1` (Alliston) returned
  *Central West* while four other L9R codes returned *Central*. One disagreeing LDU against four is a
  boundary artefact. New Tecumseth stays **Central**.

### 3b. Corrections to carried rows
- **`loc_oh_athome_nsm` omits Barrie and Orillia** — both verified North Simcoe Muskoka by the body's
  own API (L4M, L4N, L3V). `serves_municipalities` 13 → 15.
- **⚑ `supportyourway.ca` is dead and Empower Simcoe is pointing families at it.** `https://` fails
  the TLS handshake; `http://` returns 200 and redirects to respiteservices.com's closure notice
  (*"effective April 1, 2025, this site no longer operational"*). **Catulpa is right; Empower
  Simcoe's page is stale.** A build correction target, not a phone question.
  **The pattern, now measured in two areas and worth a runbook line: a carried agency's own live page
  can be the stale source.** We check *our* URLs for rot; we do not check whether a live partner page
  routes families somewhere dead. Both instances (this and Surrey Place in Toronto) were caught only
  because a verifier followed the link rather than confirming the page loaded. **A 200 on a partner's
  page is not evidence the route behind it works.**
- Finder 05 applied the diff rule and **4 of its 9 proposed corrections were REFUTED** by the rows as
  they already stand — consistent with Hamilton's 5-of-15 and Toronto's five. The diff rule is
  earning its keep; it is now a binding header on `00_corrections.md`.

### 3c. Adjudications — where finders conflicted (`00_orchestrator_adjudications.md`, 12 entries)
- **ADJ-01 `homemaking_support`: finder 02 said FILLED, finder 03 said VERIFIED ABSENCE. Both were
  right.** ILS Simcoe runs it (*"be an adult with a physical disability or 55 years of age or
  older"*, *"Subsidized rate based on income"*) — but only in **"the Barrie and Area region"**. The
  County does not deliver it at all. **The grid's `cmsm` tier for that cell was the thing that was
  wrong**, imported from Toronto where it IS a City programme. → §5.
- **ADJ-06 income-only recreation fee assistance SHIPS** — settled from our own rows, not judgement:
  four carried Simcoe rows state the reasoning verbatim (*"Disability relevance = recreation-
  affordability lever"*), and Toronto's Welcome Policy is the same shape. Finder 01 raised it
  correctly and self-reversed. **What needs fixing is the brief, not the data** → §8.
- **ADJ-10 Breaking Down Barriers ships — but as a Direct Funding SUPPORT body, not a "delivery
  agent".** Its own quote says *"BDB supports the Direct Funding Program… We work with individuals
  through the qualifying process"*, while `prog_direct_funding` is administered by CILT with a
  **province-wide** waitlist. The finder's rationale drifted one notch stronger than its own
  evidence. **Read the quote, not the rationale** — the identical pattern Toronto's critic caught.
- **ADJ-07 `accessible_parking_municipal` cannot be one row**: Barrie any paid space · Collingwood
  free · Innisfil free · Orillia marked spaces only · Oro-Medonte and Bradford West Gwillimbury **no
  exemption**. A family gets ticketed on the difference.
- **ADJ-08 three conflicts left OPEN rather than resolved either way**: South Georgian Bay
  TransitPLUS companion fares (Collingwood says free, Wasaga Beach says paid) · "Snow Angels" is two
  unrelated things, one a service and one a recognition scheme · Orillia's s.319 by-law unlocated.

---

## 4a. The five open grid cells — evidence gathered, dispositions ready to write

**Nothing here has been written to `data/` or to `notes/coverage_grid_dispositions.csv`**, so the
symmetry audit still reports all five as UNDISPOSITIONED. This table is the handoff: each cell, what
settles it, and where the evidence sits.

| cell | how it settles | evidence |
|---|---|---|
| `housing_stability_fund` | **ROW** — County of Simcoe **Housing Retention Fund**: $1,500 singles / $3,500 families per 24 months, with an explicit **ODSP-only** first-month's-rent stream | `03_cmsm_extract.md` |
| `property_tax_relief_disability` | **ROW(S)** — Barrie's deferral (ODSP route, no age floor, annual **Aug 31** deadline) is evidence-complete. **The area needs up to three instruments**: the County (upper tier, 16 members), Barrie and Orillia (single tiers). Finder 01 resolved the County structure; **Orillia's is unlocated** | `00_orchestrator_browser.md` §1 · `03_cmsm_extract.md` · ADJ-04/ADJ-08 |
| `low_income_transit_fare` | ⚑ **REWRITTEN BY THE CRITIC — the enumeration holds, the area-wide conclusion does not.** **ROW-CANDIDATE (Innisfil)**: the **Fair Transit Program** is an income-tested fare product — 50% off all rides, exemption from the 30-ride monthly cap, two free food-bank return trips a month (**S267**, NEEDS-VERIFICATION: eligibility lives only inside the application PDF). **Plus VERIFIED ABSENCE on the other two**: Barrie and County LINX, off complete published fare tables, independently re-read and confirmed by the critic. **Orillia's "affordable transit initiative" is a universal reduction, not income-tested.** **Still unswept: BWG · Mid-Pen · Colltrans · Wasaga.** | `00_orchestrator_browser.md` §2, §6, §13 · `10_critic.md` §4-A · S267 |
| `adapted_inclusive_recreation` | **ROW** — City of Barrie Inclusion Programs & Services, with quoted eligibility and the full operational layer | `00_orchestrator_browser.md` §3 |
| `homemaking_support` | **ROW + QUALIFIER** — ILS Simcoe's Homemaking Program fills it, but **only for "the Barrie and Area region"**; elsewhere the route is OH atHome. **Not an absence**, despite finder 03's correct finding that the County does not deliver it | `02_211index_extract.md` · ADJ-01 |

**⚠ The one that must not be quietly dropped is `low_income_transit_fare`.** An absence takes work to
write and produces no row, so it is the disposition most likely to be skipped — and it is the one
where skipping it lets the model invent a programme (§4.1).

---

## 4. Verified absences (each a grid disposition, with the method named)

1. **`low_income_transit_fare` — ⚑ THE CRITIC REFUTED THIS, AND THE REFUTATION IS THE MOST USEFUL
   THING IT FOUND.** Three complete published fare tables were read end to end — **Barrie Transit**
   (11,120 chars, browser), **Orillia Transit/OWLS** (5,060 chars), **County LINX** (WP REST full
   body) — and the critic independently re-read all three and **confirmed the enumeration is
   accurate**. But the conclusion drawn from it was stated at the wrong grain: **the service area
   runs at least seven separately-governed transit systems, not three**, and the **Innisfil Fair
   Transit Program** is an income-tested fare product sitting inside it.
   **Worse, this sweep had already found it.** S267 captured Fair Transit and then **lost it to a
   name collision** — filed `already_carried: yes` against `prog_innisfil_fair`, which is *Fee
   Assistance In Recreation*, a recreation subsidy. Two departments, two programmes, one similar
   name. **Corrected: S267 is now a NEW CANDIDATE, NEEDS-VERIFICATION** (its eligibility test is
   published only inside the application PDF, so tests 3 and 4 are unmet).
   **The cell now reads: FILLED in Innisfil (NV) · ABSENT on Barrie, Orillia and County LINX
   (method: complete published fare tables) · UNSWEPT on BWG, Mid-Pen, Colltrans and Wasaga.**
   **⚠ The original warning still stands for the systems where the absence holds** — this cell is
   filled in 5 of our 6 areas, so a model reasoning by analogy from Toronto's Fair Pass will invent
   one. The honest route on those systems is the CNIB exemption, the support-person passes,
   specialized transit, and the County's discretionary health benefits for medical transportation.
   **Title hygiene, also the critic's:** S017 read *"no low-income **or disability** fare"* on LINX —
   which contradicts `prog_simcoe_linx_support_person`, a row we already ship. Corrected to
   "no INCOME-TESTED fare".
2. **Epilepsy — no agency covers Simcoe.** The York branch's own catchment page lists nine York
   municipalities and no Simcoe one; the Barrie office has closed. Corroborated twice.
   **⚠ Flagged to the critic for adversarial test, NOT accepted** — Halton's equivalent absence was
   FALSE, and a SEAC membership list refuted it.
3. **`homemaking_support` is not a CMSM function in Simcoe** — method named and good: the simcoe.ca
   WordPress REST API, which indexes full page *body* text, returned zero hits across all 466 pages
   and 667 posts, and the County's own division page enumerates its five departments exhaustively.
   **Re-labelled, not overturned** (§3c).
4. Plus 26 further ABSENCE records across the modalities, each with its method in the extracts.

---

## 4b. ⚑ TWO STRUCTURAL FINDINGS THAT CHANGE HOW EVERY SIMCOE ROW MUST BE WRITTEN

Both from critic #2 (§3 items 1 and 5). Neither is a row; each one re-scopes work already done.

### 4b-i. "Simcoe County" absences built on North-Simcoe-Muskoka-only directories silently exclude the Central-side third

Finder 08's MS-services absence names its method explicitly: *"nsmhealthline.ca … enumerates every
MS service for **North Simcoe Muskoka**."* That is a complete enumeration — **of NSM, not of Simcoe
County.** Bradford West Gwillimbury, New Tecumseth and Adjala-Tosorontio sit in the **Central**
health region (the Hwy-89 line, ORCH-02/05), and their services live on `centralhealthline.ca` —
which ADJ-05 named as unswept and which nobody has walked beyond one tree.

**Every absence whose method is "nsmhealthline enumerated" must therefore either (a) be re-scoped to
the 13 + 2 NSM municipalities, or (b) gain a `centralhealthline` leg for the three southern ones.**

**This is the §13 transit error one layer up** — an area-wide claim settled at a sub-area grain, in a
service area that splits. Twice now the same mistake shape has produced a true enumeration attached
to a false conclusion. **The general rule this sweep should export: in an area with an internal
boundary, name the grain of every absence before writing it.**

### 4b-ii. "South Simcoe" is a de facto YORK-attached service sub-region — six measurements, one mechanism

The pool records this six separate times and joins it up **nowhere**:

| measurement | source |
|---|---|
| OH atHome routes BWG / New Tecumseth / Adjala-Tosorontio to **Central** | ORCH-01/02 |
| Red Cross meals gate on *"north of Hwy 89"* | C02-3 |
| **CHATS serves "York Region and South Simcoe"**, from Aurora | S074 |
| CMHA's national roster names a separate **"York Region and South Simcoe Branch"**, while CMHA Simcoe County's own ACT team covers only *"Barrie, Collingwood, Orillia, Midland and Penetang"* | S206 |
| CONTACT Community Services runs the *"Alliston, Bradford, and South Simcoe"* housing resource centre | S090 |
| Child respite splits Catulpa / Empower along a metes-and-bounds line | critic #1 §3-2 |

**One mechanism: for the southern quarter of the county the correct answer routinely lives in a
YORK-based or Central-region body — and a "Simcoe County" row scoped county-wide will misroute those
families north.**

**This needs stating ONCE in the slice as a routing fact**, the way the Hwy-89 home-care line already
is, rather than being re-derived row by row. It is the Halton lesson in its strongest form yet: the
flagship agencies of an area are not always the area's own agencies.

---

## 4c. The library axis — and the clearest "we can answer better than any source" case in the sweep

Swept in one pass after critic #2 named it (precedented in carried data by `prog_halton_library_sensory_kits`,
so the scope question was already settled). **28 records, 19 SHIP, all 18 municipalities settled.**
15 library systems serve the area: **12 published a named disability service**, 2 published accessible
formats only (Penetanguishene, Tay), **1 published nothing** (Springwater — established by
enumerating all 41 pages of its site, not by failing to find it), and **3 municipalities run no
library at all**.

Cross-cutting: **6 home-delivery services, none age-gated** · 4 sensory offers · **11 CELA routes,
1 NNELS** (Collingwood only) · 3 dyslexia/decodable collections · 2 First Nations named in
membership rules (Chippewas of Rama at Orillia, Christian Island/Beausoleil at Midland).

**Two finds worth naming:**
- **Midland's KultureCity sensory-inclusive certification** — sensory bags at both desks, annually
  trained staff, an app-published sensory map and a **Social Story** families can read before
  visiting. **A venue certification, not a borrowable kit; nothing of this class exists anywhere in
  Antonio's data.**
- **Barrie's Visiting Library Service is, in part, a service FOR THE CAREGIVER** — one of its six
  eligibility conditions is *"They are the primary caregiver of a disabled or a critically ill
  individual"*, with a dedicated `vls@barrielibrary.ca`. Almost everything in Layer 1 addresses the
  care receiver; this addresses the person we are actually talking to, and it is the second such
  find in this area after Empower Simcoe's Respitality.

### ⚑ The Tiny Township case — the sharpest illustration of the product thesis this sweep produced

**Tiny Township runs no library.** It reimburses **one** membership per household at **Midland,
Springwater, Penetanguishene or Wasaga Beach**. A family is asked to choose, once.

**The four are not equivalent, and the difference is enormous for a disabled child:**

| choice | what the family gets |
|---|---|
| **Midland** | KultureCity sensory bags · Books on Wheels · C-Pen readers · DAISY · Cognitive Care Kits · CELA |
| **Wasaga Beach** | Books on Wheels · CELA · decodable dyslexia collection |
| **Penetanguishene** | accessible formats only |
| **Springwater** | **nothing** |

**Nothing on the Township's page tells them this.** Neither does any of the four libraries' pages —
each one only describes itself. **The comparison does not exist anywhere in the world; it exists
only if someone reasons across all four.**

That is precisely the capability the project is for, stated by the landscape rather than by us — the
same shape as Toronto's benefits picker showing a caregiver a third of the benefits that applied to
them, but one step further: **here no source is even wrong. Every page is accurate, and the family
still cannot see the answer.**

*(Oro-Medonte gets free membership at Barrie, Orillia AND Midland — confirmed three times
seller-side. Adjala-Tosorontio gets eight branches across New Tecumseth, Clearview and Essa.)*

---

## 5. The best structural fact the sweep produced

**A coverage-grid cell carries a TIER, and the tier is a hypothesis about how the landscape is
organised — not a description of what you will find.**

`audit_coverage_symmetry.py` flags a cell by comparing across areas: *"filled in 4/6 areas · cmsm"*.
That comparison is exactly right as a prompt to go look, and exactly wrong as an expected answer. An
area can legitimately answer a cell **at a different tier, or not at all** — and a finder briefed
"this is a cmsm cell" will hunt the CMSM and stop. Simcoe's `homemaking_support` is delivered by a
community agency scoped to one municipality; Toronto's is a City programme. Both are true.

**This is the Toronto tag lesson one layer up.** Toronto's was: never use a municipality's own
disability tag as a scope filter, because the City's own tool showed a caregiver a third of the
benefits that applied to them. Here the label is **ours**. The instruction that survives both:
**read the landscape, not the label — including when the label is our own.**

---

## 6. The candidate layers found, not yet built

Not rows yet. Listed so a build session starts from evidence rather than a search.

- **Empower Simcoe — Children's Family Relief Program**, and its gate is the finding: *"Child has
  been diagnosed with: **Intellectual Disability as indicated on a Psychological Assessment /
  Psycho-Educational Assessment** · Global Developmental Delay (for children 0–5 years)"*, with the
  assessment uploaded. **Narrower than "disability"** — autism without an ID, physical disability and
  ABI are all unnamed. **The psych assessment IS the gate**, which is the clearest live instance yet
  of assessment paperwork as the choke point in this landscape. Adults route to DSO Central East
  instead. Annual re-certification required.
- **Empower Simcoe — Respitality**: free hotel/resort stays, dinners and memberships donated by the
  hospitality industry, **for the CAREGIVER**, allocated by **lottery**. Almost everything in Layer 1
  addresses the care receiver; this addresses the person we are actually talking to.
- **City of Barrie — Inclusion Programs & Services**: an Inclusion Choice Model (adapted / integrated
  / one-to-one), and the cost asymmetry a model would get backwards — **one-to-one support costs
  extra; the support PERSON is free**. Plus a two-week lead time, a Participant Information Package
  renewed every two years, and the City's power to require a family-funded external support worker
  or refuse entry. A **summer camp one-to-one support subsidy** is named once with no amount → phone.
- **Orillia Wheelchair Limousine Service (OWLS)** — a whole specialized-transit system, uncarried, in
  the area's second city. *"Support Persons apply to both conventional and specialized… Neither
  service can charge fares to support persons"* — but **companions pay**.
- **County of Simcoe Housing Retention Fund** (`housing_stability_fund`) · **Domiciliary Care**
  (`residential_care_subsidy`) · **Adult Day Program** · an **Extended Health Benefits ↔ ADP
  consumer-contribution interaction** that we do not model.
- **Independent Living Services Simcoe County** — a whole uncarried provider running the homemaking,
  assisted-living and personal-support stack.
- **Breaking Down Barriers** (Collingwood ILRC) — the independent-living hub for South Georgian Bay.
- **Simcoe's LINX Support Person Pass authorizer list** — unusually broad (a DS service coordinator
  or an OT qualifies, not just a physician), which is exactly the kind of fact that changes whether
  someone applies. Plus the warning that the County *"will not reimburse any fees charged by a health
  care professional."*
- **`smartstart_or_child_access` = CTNSY**; **`public_health_dental` = SMDHU** (Barrie + Gravenhurst).

---

## 7. Timings and cost

| | |
|---|---|
| Tool calls, self-reported across all agents | **~1,430** |
| Against E0c's full-area baseline (2,715) | **~53%** |
| Against the Toronto retro (~800) | **~1.8×** — for a far more complex area, and three critic passes instead of one |
| Circuit breaker (~2,400) | **not tripped** (~970 of headroom unspent at the ruling) |
| Wall clock, sweep start → ruling | **~6 hours**, across a monthly-limit reset and a host wall |
| Agents | 28 (10 finders · 15 sub-agents · 3 critics) |

Per agent tree: 01 municipal ~112 · 02 index ~29 · 03 CMSM 29 · 04 provlocal ~130 · 05 news ~130
(sub-agent counts not self-reported; estimated) · 06 snowball ~139 · 07 blindspots ~85 ·
08 SEAC 39 · orchestrator ~75. Critic and francophone gap-filler additional.

**⚠ Read the number with TWO caveats, and the second is new.**
1. As in Toronto, cheap partly means bounded. **But not by search this time — every finder reported
   "ran out of search: NO", and whole-tree WebSearch spend was remarkably low** (finder 06 made
   **zero** itself; finder 07's tree spent 7 of ~200; finder 02 spent 0). The sitemap / WordPress-REST
   / registry-first discipline worked: **enumeration replaced search almost entirely.**
2. **A session-wide concurrency limiter refused 4 of 4 sub-agent requests across two finders and a
   host wall killed a fifth mid-run.** So Simcoe was swept **under a delegation cap the earlier areas
   did not have**. Named-as-unswept because of it: `centralhealthline.ca` (a real second surface — the
   county spans two health regions), the South Georgian Bay OHT directory, and initially the entire
   council staff-report lane (later recovered by launching finder 05 into it).
   **"Unswept because I could not spawn" is a different fact from "swept and empty", and the hunt
   records say which.** Do not compare this figure to E0c's 2,715 without this line attached.

---

## 8. Method findings produced by this sweep (runbook items 12–16, filed)

12. **A WAF that 403s the shell is beaten by the site's own `wp-json` called SAME-ORIGIN from inside
    a browser.** `empowersimcoe.ca` 403s curl on `/`, `www.` and `/wp-json/` alike; `await
    fetch('/wp-json/wp/v2/pages?search=…')` in the page returns the full index, page bodies and
    `modified` dates. The filter is on client fingerprint, not path. **Order: curl `wp-json` →
    browser same-origin `wp-json` → browser DOM `textContent`.**
13. **`curl --compressed` is mandatory on some hosts** — simcoe.ca returns raw gzip without it, and
    the binary reads exactly like a blocked fetch.
14. **A site's A–Z index is not a subset of its sitemap**, and sitemap size must be probed before it
    is trusted: Barrie's Drupal sitemap holds **2,457** URLs, Orillia's returns 200/43 KB and holds
    **183** — a navigation index, not a site map.
15. **A grid cell's tier is a hypothesis, not an answer** (§5).
16. **Sub-agent spawning can be refused by a session-wide limiter shared across parallel
    orchestrators** — make the refusal a mandatory hunt-record line, and treat the resulting
    tool-call count as bounded rather than efficient.

**Plus two findings for the finder brief rather than the runbook:**
- **The inclusion rule needs municipal recreation fee assistance named as an in-scope class** (ADJ-06)
  — a competent finder spent budget re-deriving it and nearly dropped a valid candidate.
- **A false-absence trap that generalises: recreation can live on a SEPARATE DOMAIN.** Orillia's is
  `orilliarec.ca`, absent from both of orillia.ca's sitemaps; a fetch-only municipal sweep would have
  written three false absences. And **in small municipalities the `/accessibility/` page is an AODA
  compliance artefact and the programmes are in the recreation tree** — the opposite of Toronto,
  where the AODA index was the most productive page. Both are true: check the AODA index first
  because it is cheap, then never stop there.

**And a cross-area result about the method itself.** Three of the six covered areas exported an axis
into this sweep — Toronto's four blind spots, Hamilton's epilepsy and meals, York's SEAC membership
lists. **The critic step is functioning as a shared, accumulating checklist across areas, not just as
a per-area gate.** That is the strongest argument yet for running it on every area rather than
treating it as optional.

---

## 9. The critic's verdict — **NOT CONVERGED**, and it was right

`notes/w0p2_pool/simcoe/10_critic.md`. Fresh Fable agent, two declared opus sub-agents (both
accepted — the concurrency limiter did not fire on that tree). **It deduped its sub-agents' finds
against the register before counting and discarded three as re-discoveries of pooled records** —
which is the discipline that makes the number believable.

### 9a. Five evidence-complete new finds, against a bar of two

1. **Special Olympics South Simcoe** — *"have an intellectual disability"*, ages 8+, 2026 softball
   season dated and located. Catchment includes **CFB Borden**, a military-family population nothing
   else in Layer 1 reaches.
2. **Special Olympics Orillia** — *"ages 8 to 65 + years"*, 12 sports, 187 registered athletes.
3. **Barrie Police Vulnerable Person Registry** — *"a medical, mental health or physical
   condition"*, examples naming autism and ABI. **Annual re-registration required.**
4. **Project Lifesaver Simcoe** — eligibility explicitly reaching *"Autism Spectrum Disorder,
   acquired Brain Injuries"*, **$500 one-time**, run by the Alzheimer Society but not dementia-only.
5. **CMHA Simcoe County — Court Support & Diversion / Release from Custody** — *"intellectual
   disability, acquired brain injury, FASD"*, page **modified 2026-08-12, seven days before the
   sweep**. The pool held only the name, as a bare lead off a COVID-era partner list.

**Three of the five sit on axes NO finder was assigned** — adapted sport, emergency registries,
justice. That is the finding about the sweep: it was thorough on the axes it was given.

### 9b. What the critic REFUTED in our own work
- **The `low_income_transit_fare` area-wide absence** — enumeration confirmed, conclusion refuted by
  the sweep's own S267 (§4.1). **The best single catch of the run**, because we had already found the
  contradicting evidence and filed it under a name collision.
- **S017's title** claimed no *"disability"* fare on LINX while we ship `prog_simcoe_linx_support_person`.
- **ADJ-06's illustrative reasoning, though not its conclusion.** I argued Barrie made fee assistance
  and the disability question "the same question". Barrie's own instrument **severs** them:
  recACCESS lists *"1:1 Inclusion Support Services"* among **ineligible** uses, and the Camp Access
  Program is closed for 2026. **The precedent stands; my rationale for it was wrong**, and the Barrie
  rows must say the subsidy cannot buy the 1:1 support.
- **The Family Relief row would have shipped county-wide and been wrong.** Child respite is
  **bisected** between Catulpa (Orillia/Midland/Collingwood/Alliston) and Empower Simcoe
  (Barrie/Innisfil/Bradford/Angus) along a metes-and-bounds line. Three pool records hold the pieces;
  none stated it. My `00_orchestrator_browser.md` §10 gave no catchment at all.

### 9c. What it CONFIRMED under adversarial test
- **The epilepsy absence HOLDS** — registry-dated via CanadaHelps, DNS gone, the agency's own
  farewell text recovered. **Tested, not accepted** — which mattered, because Halton's equivalent
  absence was false. Two corrections attached (§9d).
- **The FindMyRegion API result** — independently re-queried; the 13/3 split and Barrie/Orillia-in-NSM
  stand. The critic recommends recording the endpoint as a durable verification method.
- **The homemaking absence, both legs** — plus a new tool fact: **`simcoe.ca/wp-json/wp/v2/search`
  returns identical results for any query.** Never use it as absence evidence. The method S114
  actually used (enumerating `/pages` and `/posts` body text) is different and sound.
- **The bare Barrie/Orillia crosswalk spine rows** — re-read from `data/` exactly as described.

### 9d. Actioned in this loop
- **S267 re-dispositioned** from `DEPTH / already_carried: yes` to **NEW CANDIDATE,
  NEEDS-VERIFICATION**, with the name collision written out.
- **S017 title corrected.**
- **The five finds + 12 axis dispositions folded in as S277–S308**, append-only.
- **ADJ-13 — the hospice/palliative scope ruling** (§3c): illness alone is not a disability hook.
  Applied per programme: Mariposa House OUT (prognosis-only gate), **Matthews House flagged to the
  owner** (its ADL-assistance clause is a stated functional-impairment requirement), three
  NEEDS-VERIFICATION pending their own prose. **0 ship.** Precedent check: Layer 1 already carries
  exactly one hospice — `loc_darling_home_for_kids`, a **children's** hospice — so we have been
  applying this rule implicitly all along.
- **Epilepsy fallback repointed** to Epilepsy Ontario provincial (905-738-9431 / 1-888-984-2324),
  **not** the York branch, which serves only York Region.
- **`epilepsyontario.org/local-agencies/` recorded as a refresh trap** — it still lists "Simcoe
  County" behind a 404ing link, and would cause a future freshness pass to re-create the agency we
  have just established is gone. Same class as the supportyourway.ca finding: **a live third-party
  page can be the stale source.**
- **The OPP-area registry hole written as an explicit absence** — Barrie PS and South Simcoe PS run
  registries; the four OPP detachment areas run none, and County Community Paramedicine gates on
  CHF/COPD/diabetes with no disability hook. **A family in Orillia gets the $500 device or nothing.**
- **DTC/RDSP recorded as a verified-by-hunt absence** — empty in the pool *and* empty in the world.
  CVITP clinics in Midland and Orillia **exclude DTC form completion**. ⚑ This is the
  psychoeducational-assessment wedge showing up as a live landscape hole: the paperwork that unlocks
  the DTC and the RDSP has **no local helper**.
- **Sexuality and relationships**: the one youth programme pooled (NEEDS-VERIFICATION), and the
  **adult absence written with its method named** — the stigmatised-class rule was applied, so the
  hunt went to agency sites directly rather than through the index, and still found nothing.

### 9e. Critic #2 — **NOT CONVERGED, by ONE, and the finds are small-bore**

`11_critic2.md`. Fresh agent, two declared opus sub-agents (both accepted). **Three counted finds
against the ≤2 bar**: Challenger Baseball Barrie (free, ages 5–18, dated 2026 season) · Georgian
College **CICE** Barrie campus (⏰ the Orillia campus **closes summer 2026** — record Barrie-only) ·
**Wasaga Beach CNIB-free fare**. Three further marginals named and deliberately **not** counted
(Innisfil Snowdogs · JHS Mental Health & Wellness · Matthews House Memory Care, which then resolved
an open flag) — that restraint is what makes the count believable.

**No previously-named axis is still empty.** One genuinely new axis — **post-secondary transition
(CICE)**, which no prior area's critic has exported — and one precedented-but-unswept axis,
**public-library disability services**, already shipped elsewhere in Layer 1 (`prog_halton_library_sensory_kits`).
Swept this loop.

**What it audited in our work:** ADJ-12's 17/5 row counts **CONFIRMED** by independent re-measurement
from `data/` · ADJ-13 **CONFIRMED and settled** · the epilepsy citation C02-4 **settled at its cited
source** · S267's re-disposition **CONFIRMED but two of its three cost facts REFUTED as stale** ·
S277 Chigamik **REFUTED as an under-argued finder scope call** → ruled at ADJ-15.

**The Wasaga find is the one worth remembering: an EXTRACTION miss, not a search miss.** Finder 01
had already loaded that exact fare table for a different question. **A hunt record proving a URL was
loaded is not evidence its contents were harvested** → runbook item 17.

### 9f. Applied in the second loop
- **S267 upgraded NV → SHIP**, eligibility now read at source: *"households below the 'Low Income
  Cut-Off' … **or currently receiving Ontario Works or Ontario Disability Support Program
  payments**"* — an **ODSP categorical door**, stronger in-scope footing than the four ADJ-06
  recreation rows. Two stale cost facts struck (**no "50%" on any live source**; the 30-ride cap
  **died 2026-07-01**, now 50 subsidized trips). **New bundling fact:** one application also
  auto-approves the recreation subsidy — *the two name-collided programmes are administratively
  coupled.*
- **All eight transit systems now swept.** Income-tested fare exists in **Innisfil only**.
- **`00_orchestrator_browser.md` §13 now carries its own refutation at the top** — the register and
  the narrative file had been contradicting each other, and the narrative file is the more quotable
  one.
- **ADJ-15** — Chigamik **KEEP as SHIP**, hook stated as FLSA-designated French Language System
  Navigation: *navigation is the service; the disability hook is the population navigated for* — the
  same class as the 211 bodies we already carry. **Condition: the regulation paragraph must be quoted
  in the record so a build session can re-judge.**
- **ADJ-16** — **Matthews House resolves IN**, not on the palliative clause I flagged but on its
  **Memory Care & Dementia Day Program**: *"open to those with Parkinson's Disease, Stroke, etc."* +
  IADL/ADL assistance, $30/day, no age gate. **Hospice axis final: 1 SHIP, 4 OUT, 0 unresolved.**
- **CMHA triple-merge directive** (S206 · S287 · S297 = one entity) with **all three modality tokens
  kept** — independent rediscovery is a confidence signal and dedup is where it normally dies.
- **Register: 315 candidates (S001–S315)**, appended clean — **0 ids lost, 0 name drift.**

### 9g. Critic #3 — the deciding read: **NOT CONVERGED by one, for the second loop running**

`13_critic3.md`. Two declared opus sub-agents. **Three counted finds** — COPE Service Dogs (Barrie)
· SCDSB ASD After-School / Inclusive Recreation (incl. **SIBSHOPs**) · Borden Family Resource Centre
(CFB Borden). **Three of its sub-agent's five headline finds were re-discoveries of pooled records
and were discarded before counting — and that re-discovery rate is itself convergence evidence.**

**But the finds stopped being the story.** Critic #3's own diagnosis: *"The third loop's
characteristic failure is **ARTEFACT-LAYER DRIFT, not missed entities**"* — an adjudication that
closed an axis its own cited evidence left open (ADJ-16), a ratified condition never actioned
(ADJ-15/S277), a merge directive with swapped ids (S313), and finder-dispositioned routing notes
silently promoted to SHIP (S341–S343). **We had started making errors in the bookkeeping faster than
in the landscape.**

---

## 9h. ⚖️ THE COORDINATOR'S RULING — recorded verbatim

> **Simcoe's sweep is ACCEPTED FOR BUILD with declared residue. The ≤2 bar was NOT met on the letter
> (three loops, each breaching by one); it is closed on the measured trend** — loop 1 found
> whole-axis holes, loop 2 residue-grade finds, loop 3 institution-tail finds plus artefact drift,
> which is a converging series, and critic #3's own diagnosis is that the axis checklist has hit its
> ceiling. Continuing would spend the breaker on bookkeeping.

**The convergence curve, which is what the ruling rests on:**

| loop | what the critic found | grade |
|---|---|---|
| 1 | whole **axes** nobody had assigned — adapted sport, registries, justice | structural |
| 2 | **residue-grade** entities + a refuted absence | marginal |
| 3 | **institution-tail** entities (a base, a school board, a charity) + artefact drift | bookkeeping |

**Three critics, 5 → 3 → 3 finds, each breaching by one, with the character of the finds degrading
at every step.** That is a converging series read honestly rather than a bar met.

### What was applied at close-out (file work only, no web)
- **3 finds + 2 absences folded as S344–S348.** Register final: **348 candidates**, appended clean
  across four loops — **0 ids lost, 0 name drift.**
- **Five register edits**, all no-web: the **O. Reg. 398/93 ¶35.0.2** paragraph pasted verbatim into
  **S277** (closing ADJ-15's own condition, which had been ratified and then never actioned — *the
  condition had no owner*) · **S313's swapped ids corrected** (S287 is the francophone-navigator NV,
  S297 is the justice SHIP) · **Hospice Huronia restored as a PHONE item — it was never OUT**, and
  ADJ-16's tally corrected to **1 SHIP · 3 OUT · 1 PHONE** · **S341–S343 re-classed from SHIP to
  routing knowledge** (a reciprocal-membership arrangement is how a family *reaches* a service, not
  a service; the facts stay, the rows go) with **Severn/Coldwater added as Oro-Medonte's fourth
  library** and the home-delivery claim **stripped pending the calls** · contacts filled from pages
  already found (Innisfil 705-431-7410 · Wasaga 705-429-5481 x2260), two mis-premised ledger items
  retired.
- **Four ranked phone calls** in `notes/phone_ledger.md`, the library-delivery question flagged top.

### 9i. THE DECLARED RESIDUE — what Simcoe knowingly ships without

**Ranked by what it costs a family.**
1. **Does Barrie PL's Visiting Library Service actually reach Oro-Medonte addresses?** The site
   self-contradicts. A homebound family in a no-library township could be promised a delivery that
   never comes — and this sits directly under the Tiny Township choice (§4c) where we are otherwise
   telling a family which library to pick. **Phone call 1.**
2. **Hospice Huronia's admission criteria** — an under-65 palliative family in Penetanguishene
   otherwise gets an answer built on a document nobody read. **Phone call 2.**
3. **SCDSB's coordinator email and live registration URL** — we can name a free board-run programme
   but not yet say how to apply. **Phone call 3.**
4. **⚑ The GRAIN PROBLEM, unactioned after three loops:** every "county-wide" absence built on
   `nsmhealthline.ca` still silently excludes the Central-side third (Bradford West Gwillimbury,
   New Tecumseth, Adjala-Tosorontio). **This is the largest single piece of residue** and it is
   systematic rather than per-row — see §4b-i.
5. Currency calls on marginals: Elmvale Bears · BMHA Special Needs · Innisfil Snowdogs · Tetra
   chapter · JHS S&M · Fair Transit's discount size (unpublished) · CanTRA · CP/SB&H/Tourette/MD
   chapter directories.
6. **S201's undispositioned tail** — Blooming Acres · Catholic Family Services of Simcoe County ·
   Alliance Youth Services · YMCA of Simcoe/Muskoka · Information Barrie/Orillia · **S208 Camphill
   Communities Ontario** (a real DS residential community in Angus, one verification from a row).
7. **The French boards as PROVIDERS** (SMCDSB · Viamonde · MonAvenir) — the francophone equivalent of
   the SCDSB find, one page each, unswept.
8. **`loc_ysan` refresh flag** — a carried row fronting a site with no published contact and © 2022.
9. **Midland PL now Cloudflare-blocks all fetch tooling** — a freshness-pass trap; verify in a real
   browser or by phone, never mark dead.

### 9j. TWO STANDING AXES EXPORTED TO W1/W2

Simcoe's contribution to the accumulating cross-area checklist:

1. **SERVICE-DOG ORGANISATIONS.** On no prior list. Simcoe has exactly one (COPE, mobility-only) and
   **its exclusion list is the finding** — no autism-assistance, guide, hearing, seizure-alert or
   psychiatric dog body in the county. Every area needs this asked and answered both ways.
2. **MILITARY-FAMILY / MFRC SERVICES.** Structurally invisible to every prior area **because none had
   a base**. **Trenton, Petawawa, Kingston and Meaford are all in or adjacent to W1/W2 areas.** The
   reason it matters is specific and not obvious: **a posted military family's provincial waitlist
   positions do not travel**, and the MFRC is the body built to catch that.

**And the method finding underneath both — the reason they were missed:**

> **INSTITUTIONS ARE PROVIDER SURFACES, NOT JUST DIRECTORY ENTRIES.** A military base, a school
> board, a college and a home-grown local charity each *run services* for our population, and none
> of them appears in a community index as a service provider. Three of this sweep's last five finds
> came from that class — SCDSB (a board we had swept only for SEAC *governance*), Georgian College
> CICE (a college we held only as an employment-delivery site and a transit pass), and CFB Borden (a
> base two pooled records already pointed at without following). **Sweep the area's institutions as
> providers, explicitly, alongside the directories.**

---

## 10. What is NOT done

- **No rows built, no `data/` edits, no golden gate.** Research + critic only, by scope.
- **72 of 276 candidates carry no quoted eligibility prose** — that is the verification queue, and it
  is why the pool is not shippable as-is. (Materially better than Toronto's 70%, but not zero.)
- **The francophone axis was under-swept and a gap-filler is running.** Finder 07 said so itself: it
  ran only one French-syntax query and never obtained the FLSA designated-provider list for
  Penetanguishene, after its francophone sub-agent was killed mid-run. **That honesty is why the hole
  is named and fillable rather than invisible.**
- **Three source conflicts deliberately left open** (ADJ-08) rather than resolved by picking a side.
- **`centralhealthline.ca` and the South Georgian Bay OHT directory remain unswept** — named, not
  silently skipped.
- **Orillia's and the County's s.319 property-tax by-laws are unlocated.** Not an absence: the
  Municipal Act obliges both. The answer to a family must be *"the County/City runs one, ask for it"*,
  never *"there is none"*. → phone ledger.
