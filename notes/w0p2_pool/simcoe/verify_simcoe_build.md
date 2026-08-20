# Simcoe build verification — the six-test pass (W0 Part 2)

**Verified live 2026-08-20.** Every URL status recorded below is today's status, not the sweep's.
Where a fact moved, the move is stated, not smoothed over. **No `data/` edits, no prompt edits, no
script edits were made by this session** — this file is the build spec a later gated session applies.

**Inputs.** `notes/w0p2_pool/simcoe/simcoe_pool.csv` (348 candidates, S001–S348) ·
`notes/dossiers/simcoe.md` (incl. §9h the coordinator's ruling and the enumerated residue, and §4b
the two structural findings) · `notes/w0p2_pool/simcoe/00_corrections.md` ·
the ADJ rulings in `00_orchestrator_adjudications.md` — **ADJ-13** (hospice scope: illness alone is
not a disability hook), **ADJ-15** (Chigamik ships, *with a condition that is actioned in §3 below*),
**ADJ-16** (Matthews House resolves IN; tally corrected at close-out to **1 SHIP · 3 OUT · 1 PHONE**
— Hospice Huronia was never OUT).

**Scope of this pass.**
1. Six-test verification of every proposed SHIP, in four clusters (§1).
2. **The 17-row catchment fix** — a per-row edit spec, both sides quoted, tiered by how settled it is (§2).
3. The Empower Simcoe `supportyourway.ca` stale-route correction (§3).
4. Simcoe's five grid disposition lines (§4).
5. The phone ledger — **PHONE stays PHONE** (§5).

**The bar.** Six tests, each one quoted from the source: **entity · URLs loaded today · catchment at
the right grain · in-population match with quoted eligibility prose · contact · current operation.**
A title is not eligibility. A directory listing is not currency. **Low confidence is not a ship.**

**The rules this wave measured and enforces here.** Quote both sides · timestamp every negative disk
claim · registries ≠ currency · a 200 counts only when verified by body (proxies serve fake-200
Cloudflare interstitials) · **name the grain of every absence** — the `nsmhealthline.ca` Central-side
exclusion is live, so any "county-wide" claim must name its source's grain · strikes never hedge rows
(omit the fact, do not write "may" into a row) · future-dated facts must be phrased true in **both**
windows · low ≠ ship.

---

# §0. Verdict summary

*(Filled as each cluster lands. Cluster files are assembled verbatim into §1.)*

| cluster | scope | n | status |
|---|---|---:|---|
| A | County / CMSM + council layer, SMDHU, meals axis, Indigenous block | 38 | ⏳ running |
| B | Municipal layer — 18 municipalities incl. Barrie and Orillia | 40 | ✅ **32 BUILD-PROGRAM · 4 DEPTH-EDIT · 3 REJECT (duplicates) · 1 ALREADY-SHIPPED · 6 PHONE · 1 OPEN — 14 moved (35%)** |
| C | Providers and agencies | 50 | ✅ **11 BUILD-PROVIDER · 21 BUILD-PROGRAM · 4 DEPTH-EDIT · 5 REJECT · 3 PHONE · 4 OPEN · 2 ALREADY-SHIPPED — 33 moved (66%)** |
| D | Francophone + SEAC + institutions-as-providers + the library axis | 37 | ✅ **28 BUILD-PROGRAM · 5 BUILD-PROVIDER · 3 DEPTH-EDIT · 1 PHONE · 0 REJECT — 36 moves across 22 candidates (59%)** |

---

# §1. Six-test verification, by cluster

⏳ *Cluster sections land here as each verifier reports.*

---

# §2. ⚑ THE 17-ROW CATCHMENT FIX — per-row edit spec

**The defect, restated in one line.** Seventeen served rows write their catchment from *the area being
onboarded* rather than from *the body's own published reach*, and so omit **Barrie and Orillia** — the
service area's two largest cities, and the two that reach the Simcoe slice today
(`areas_in_text("I live in Barrie")` → `['simcoe']`, measured). This is the Karis lesson in reverse
(runbook item 6): there, a body serving eleven areas was scoped to one; here, bodies serving eighteen
municipalities are scoped to sixteen.

**Why it is individual edits and not one sweep: five more rows are genuinely sub-county and a blanket
pass would corrupt all five.** They are listed first, before anything else, so the build cannot sweep
them.

**⚑ AND THE COUNT ITSELF MOVED. 17 suspected → 16 candidate edits.** `prog_simcoe_linx_plus` is
**refuted by its own source**: the County publishes, in its own words, that *"Residents of the City of
Barrie and City of Orillia are considered outside Simcoe County's service area"* for LINX Specialized
Transit. That row's 16-municipality list is **correct** and must not be touched — §2.3. A refuted
suspicion is a result, and it is the sixth row this fix must not sweep.

## 2.0 ⛔ THE FIVE DO-NOT-TOUCH ROWS — these are CORRECT as they stand

| row id | `serves_municipalities` as carried — **do not change** | why it is right |
|---|---|---|
| `loc_class_south_simcoe` | `New Tecumseth\|Bradford West Gwillimbury\|Adjala-Tosorontio\|Essa\|Innisfil` | Community Living Association for **South Simcoe** — a south-Simcoe association, not a county body |
| `loc_clh_dss` | `Midland\|Penetanguishene\|Tiny\|Tay\|Springwater\|Severn\|Oro-Medonte` | CLH Developmental Support Services is the **north Simcoe** association |
| `loc_e3_community` | `Collingwood\|Wasaga Beach\|Clearview` | E3 is the **South Georgian Bay** association |
| `loc_community_reach` | `Midland\|Penetanguishene\|Tiny\|Tay` | North Simcoe accessible transit — a four-municipality operator |
| `prog_sgb_transitplus` | `Wasaga Beach\|Collingwood\|Clearview` | South Georgian Bay TransitPLUS is a three-municipality specialized service |

**Rule for the build session: any edit that adds `Barrie` or `Orillia` to one of these five is a
regression, not a fix.**

## 2.1 TIER 1 — SETTLED. Ship the edit.

### `loc_oh_athome_nsm` — Ontario Health atHome, North Simcoe Muskoka

**What we carry (verbatim):**
> `serves_municipalities` = `Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn` — **13 members, Barrie and Orillia absent.**

The row's own `address` field is **15 Sperling Drive, Suite 100, Barrie**. The row is headquartered in
a city it does not claim to serve.

**What the body itself says.** Ontario Health atHome's own postal-code region lookup — the API behind
`https://ontariohealthathome.ca/find-my-local-office/`, read off the page body in a real browser
because the page is JS-only, then queried directly — returns **North Simcoe Muskoka** for the Barrie
(L4M, L4N) and Orillia (L3V) forward sortation areas. **21 postal codes were tested.**

**Corroborated from a second, independent direction:** a Canadian Red Cross record states its
catchment as *"north of Hwy 89"* — which describes exactly the same set, and is also how a family in
Alliston will recognise which side of the line they are on.

**One noisy data point deliberately NOT written as a correction:** `L9R 1V1` (Alliston) returned
*Central West* while four other L9R codes returned *Central*. One disagreeing LDU against four is a
boundary artefact. **New Tecumseth stays Central.**

**THE EDIT:**
```
loc_oh_athome_nsm.serves_municipalities
  FROM: Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn
  TO:   Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn
  (13 → 15)
```
**Do not add** Bradford West Gwillimbury, New Tecumseth or Adjala-Tosorontio — they are **Central**,
not North Simcoe Muskoka, and that is the Hwy-89 line the row exists to encode.
`last_verified_date` → 2026-08-20.

## 2.2 TIER 2 — the four County-delivered rows

⏳ *Verifier A's catchment probe fills this tier.*

**The tiering rule, stated before the evidence lands so it cannot be bent afterwards:** the County of
Simcoe is the **Service Manager / CMSM** for the whole service area including the two separated
cities — `loc_county_simcoe_social` already carries this in its own `service_system_region` field,
which reads *"County of Simcoe (incl. Barrie & Orillia for social services)"* while its
`serves_municipalities` omits both. **That internal contradiction is on our side of the ledger, not
the County's.** If simcoe.ca publishes no catchment statement at all — the expected outcome — the
edit is specified **on the CMSM-jurisdiction basis**, and the confirming phone call is marked.

## 2.3 TIER 3 — OPEN unless a source settled it today

### The two LINX rows — **PROBE CLOSED 2026-08-20. They are not the same shape, and copying one row's catchment onto the other was the actual error.**

Both carried rows read live today: `simcoe.ca/residents/linx-transit/accessible-transit/`
(200, 171,741 B) · `…/support-persons-linx/` (200, 167,986 B) · the routes index (200) · Route 3 (200).

#### `prog_simcoe_linx_plus` — ⛔ **THE 16-MUNICIPALITY LIST IS CORRECT. DO NOT CHANGE IT.**

The County publishes a service area, and it names both cities, under its own heading
"CROSS-BOUNDARY TRAVEL":
> "**Note: Residents of the City of Barrie and City of Orillia are considered outside Simcoe County's
> service area, and must complete a cross-boundary application to use LINX Specialized Transit
> services.**"

and the scope rule twice over:
> "LINX PLUS+ service currently operates within 1 kilometer of our existing routes"
> "We provide door-to-door service only within 1 kilometre of our LINX Conventional Transit routes."

**The caution was right and this row was never part of the defect.** The reason is exactly the one
hypothesised — the two cities run their own, and the County names them:
> "If you're already registered with a specialized transit service in your home municipality, such as:
> Barrie (BACTS) · Orillia (OWLS) · TTC Wheel-Trans · YRT Mobility Plus · Peel TransHelp — You are
> automatically eligible for equivalent specialized transit services when visiting other regions in
> the Greater Toronto and Hamilton Area (GTHA)."

**→ the count moves: 17 rows suspected, 16 candidate edits. The seventeenth is refuted by its own
source, and that refutation is a result.**

**But "outside the service area" is not "cannot use it", and the difference is a route a Barrie or
Orillia family cannot get anywhere else. DEPTH-EDIT `prog_simcoe_linx_plus`** to add it, verbatim:
> "GTHA specialized transit providers have a mutual agreement to recognize each other's eligibility
> determinations. There is no need to reapply or undergo a separate assessment when travelling
> between service areas."
> "Contact your home transit agency (e.g., BACTS, OWLS). Request that a cross-boundary application be
> submitted to Simcoe County LINX Specialized Transit… Please allow at least one week's notice."

Named transfer hubs, quoted: **Barrie** — *"Royal Victoria Hospital – 201 Georgian Dr. (Main
Entrance)"*, *"Allandale GO Station – 24 Essa Rd."*; **Orillia** — *"West Orillia Sports Complex
(Rotary Place Arena) – 100 University Ave."*, *"Georgian College – 825 Memorial Ave."*, *"Lakehead
University – 500 University Ave."*; **York** — *"Bradford GO Station – 251 Holland St. E"*.
Also uncarried and worth the row: no-show fee **$5.00**, late-cancellation **$3.00**, *"A LINX
Smartcard cannot be used to pay the no show/late cancellation fee"*, *"A maximum of four No Shows
and/or late cancellations in one calendar month… will result in a five-day suspension of service"*,
ride time *"up to 80 minutes"*, ramp capacity **600 lbs**, and the disqualifier *"LINX PLUS+ is not
an attendant care service."*

#### `prog_simcoe_linx_support_person` — **DEPTH-EDIT the catchment. The 16-list UNDERSTATES it.**

**Does the County publish a service area for the card? No.**
**Timestamped negative: no geographic restriction on the LINX Support Person Card is published as of
2026-08-20; method: full-body read of `…/accessible-transit/support-persons-linx/` and of the parent
accessible-transit page.**

What it does say, verbatim:
> "The program allows a customer's support person to travel for free on Simcoe County LINX Transit
> conventional or specialized services."
> "The program is open to anyone who, due to a disability, cannot travel independently on conventional
> or specialized transit service."

The card covers LINX **conventional**, and conventional LINX plainly serves both cities — the County's
own route index names them as endpoints (*"Route 1 – Penetanguishene/Midland to Barrie · Route 2 –
Wasaga Beach to Barrie · Route 3 – Orillia to Barrie · Route 6 – Midland to Orillia"*), and Route 3's
live fare table treats them as **fare zones**: *"Zone1 | Barrie"*, *"Zone2 | Orillia"*, with stops
*"RVH, Barrie – 106"* and *"Memorial Avenue at OPP, Orillia – 380"*.

**THE EDIT:** carry the eligibility sentence as published, record that **the County publishes no
service-area limit for the card**, and do not confine the card's benefit to the 16 members.
Contact also moves: **1-866-893-9300 ext. 1210** · fax 705-726-9832 · transit@simcoe.ca (the row's
`notes` currently say "call 705-735-6901", and a sibling row says ext. 1353).

**⚑ OPEN, and it stays open.** The card's eligibility sentence states a **functional** test and **no
residency test** — but the County elsewhere calls Barrie and Orillia residents "outside Simcoe
County's service area" for the specialized service. **Whether a Barrie or Orillia resident may HOLD a
card, as opposed to benefiting from one on a LINX route, is not published as of 2026-08-20; method:
full-body reads of all four pages above.** Do not resolve it by inference. → phone ledger.

### The ten regional bodies — **PROBE CLOSED 2026-08-20. 10 of 10 SETTLED-ADD. 0 OPEN.**

They were briefed to stay OPEN unless a source settled them today. **Every one was settled by its own
published words**, so they move out of Tier 3 and into the shippable set. All ten sources read live
2026-08-20; each row currently carries some subset of the 16 lower-tier members with Barrie and
Orillia absent.

| body | row id | the body's own published words today | Barrie | Orillia | verdict |
|---|---|---|:--:|:--:|---|
| Karis Disability Services | `loc_karis` | Central District: *"Toronto, **Simcoe** & York"*. North District: *"Algoma & Sudbury, Nipissing, Almaguin, Muskoka, **& Orillia**"* | ✅ inclusive | ✅ **named** | **SETTLED-ADD** |
| DSO Central East | `loc_dso_central_east` | *"**We serve** Port Severn · York · Kawartha Lakes · **Simcoe** · Peterborough · Northumberland · Haliburton · Durham"* | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** |
| Children's Treatment Network | `loc_ctn_simcoe_york` | *"**Barrie Site – The Common Roof, 165 Ferris Lane, Barrie**"* and *"**Orillia Site – The Common Roof, 169 Front Street South, Orillia**"* | ✅ **site** | ✅ **site** | **SETTLED-ADD** |
| York Simcoe Autism Network | `loc_ysan` | *"Services through YSAN are available to families in **York Region and Simcoe County** who have a child with a diagnosis of Autism Spectrum Disorder (ASD) and are registered in the Ontario Autism Program"* | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** |
| Catulpa (Passport agency) | `loc_catulpa_passport` | *"available to **Simcoe County adults (18 years of age and older)**…"*; APSW: *"**Offices are located in Midland, Collingwood, Orillia, Barrie, and Alliston/Bradford**"* | ✅ **office** | ✅ **office** | **SETTLED-ADD** |
| Empower Simcoe | `loc_empower_simcoe` | *"Empower Simcoe has 2 day service sites, **40 Fraser Court in Barrie** and **35 West Street in Orillia**"* | ✅ **named ×2** | ✅ **day site** | **SETTLED-ADD** |
| Community Legal Clinic | `loc_simcoe_legal_clinic` | *"**Main Office: 71 Colborne St. E., Orillia**"* · *"**BARRIE – Every Monday → Drop-in from 2pm to 4 pm, 80 Bradford Street, Suite WW18**"* | ✅ **drop-in** | ✅ **HQ** | **SETTLED-ADD** |
| Networks of Specialized Care CE | `loc_cnsc_central_east` | *"**Central East Region covers the districts of Durham, Haliburton, Kawartha and Pine Ridge, Northumberland, Peterborough, Simcoe and York.**"* | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** |
| Kinark | `loc_kinark_central_east` | *"Kinark's Crisis Services across **Durham, Northumberland and Simcoe County**"*; *"**Simcoe County Child and Youth Crisis Services at 1-844-417-1945**"* | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** |
| RVH Children's Development Services | `loc_rvh_childrens` | RVH **is in Barrie**; satellites include *"**Orillia — The Orillia Common Roof, 169 Front St. S.**"* | ✅ own city | ✅ **satellite** | **SETTLED-ADD** |

**The grain question, answered rather than assumed.** As a *municipal corporation* the County of Simcoe
excludes Barrie and Orillia, so "the County of Simcoe" read strictly would **not** settle them.
**None of these ten uses that strict formulation about its own service area** — nine say "Simcoe" or
"Simcoe County" in the ordinary census-division sense with no separated-city carve-out, and the tenth
(the legal clinic) says *"the counties of Simcoe and Haliburton"* while operating **out of Orillia**,
which settles it by conduct. The one place the strict corporate phrase does appear is YSAN's provider
blurb for Catulpa — immediately followed by Catulpa's office list naming Barrie and Orillia.

**⚠ Three caveats that must travel with the edits, or widening the rows creates a new error:**
1. **Karis — Orillia is served by the NORTH district**, a different office and phone (North Bay,
   705-789-1725, ndo@karis.org) from the Central district that covers the rest of Simcoe. An Orillia
   family routed to the Central number is routed wrong. Widen the catchment **and** carry the split.
2. **Empower Simcoe — widening the ORG row must not imply county-wide access to its PROGRAMS.**
   Family Support is *"Barrie, Bradford, Innisfil, Angus, and Base Borden"* only; Family Relief is a
   metes-and-bounds box. The org serves the county; several of its programmes do not.
3. **Catulpa — scope the PASSPORT row county-wide, not the respite rows.** Catulpa's respite and
   Family Resource service areas are narrower and name Orillia but **not** Barrie.

**And one row is NARROWER than the world, the opposite error:** **CTN's own catchment is wider than we
carry** — *"York Region and Simcoe County, as well as Central and West Toronto, Dufferin, Halton,
Peel, Waterloo and Wellington"*. Flagged, not silently widened: that is a cross-area change and it
belongs to whichever session owns those areas.

---

# §3. The Empower Simcoe `supportyourway.ca` stale-route correction — build-ready

**Rows affected:** `loc_empower_simcoe`, and the new S230 Family Relief row.
**Class:** *a live partner page routing families to a dead destination.* This is the second measured
instance in two areas (Surrey Place in Toronto was the first), and it is the pattern worth naming:
**we check OUR URLs for rot; we do not check whether a live partner page routes families somewhere
dead. A 200 on a partner's page is not evidence the route behind it works.** Both instances were
caught only because a verifier *followed the link* rather than confirming the page loaded.

### (a) The routing sentences on Empower Simcoe's own live page

Source: `https://www.empowersimcoe.ca/family-services/`, read in a driven Chrome tab **2026-08-20**
(curl gets a Cloudflare 403, not a page — a fetch failure here is a block, not a death). Two
occurrences, both verbatim:

> "The program's three main components—Family Relief funding, **supportyourway.ca**, and Residential
> Respite—strive to create greater opportunities for all family members to live actively and
> participate in community activities while giving parents and guardians time for themselves."

> "How to Access Services: … **Respite Information and Options: Visit supportyourway.ca to connect
> with a screened respite provider (Community Helper for Active Participation).**"

The second is the operative one: it is an instruction in a numbered how-to-access list, sitting
directly beside three live routes.

### (b) The destination, measured **2026-08-20T12:57:33Z**

```
https://supportyourway.ca
  → LibreSSL/3.3.6: error:1404B438:SSL routines:ST_CONNECT:tlsv1 alert internal error
  → curl: (35)   [TLS handshake fails; host resolves to 74.208.236.157 / 2607:f1c0:100f:f000::200]

http://supportyourway.ca
  → HTTP/1.1 302 Found   Location: https://www.respiteservices.com/
  → HTTP/2   301         location: https://www.respiteservices.com/index.html
  → HTTP/2   200         last-modified: Wed, 25 Jun 2025 14:14:31 GMT
```

**A family that types the address as published gets a TLS error page** — every modern browser tries
https first. A family that reaches it over plain http lands on a closure notice.

### (c) What the destination says, verbatim, today

> "Thank you for your involvement with RespiteServices.com / SupportYourWay.ca … Unfortunately,
> effective April 1, 2025, this site no longer operational. The Geneva Centre in Toronto, which has
> hosted the site since its launch, has made the difficult decision to end their role as owner and
> host of this site. Please contact your local host agency for further information regarding supports
> in your community."

### (d) The correct current route — and a correction to the sweep's own version

The sweep's premise was *"Catulpa is the correct current route."* **That is half right.** The dead
site's own successor list names **two** Simcoe host agencies:

> "Community **Simcoe** — Host Agency **Empower Simcoe · Catulpa Community Support Services** —
> Contact: **Empower Simcoe - Family Relief Program `familyreliefadmin@empowersimcoe.ca`** ·
> **Catulpa Community Support Services `catulparespite@catulpa.on.ca`**"

Catulpa's own words (`/programs/childrens-respite-services`, republished **Wed Aug 19 2026 20:18:19
GMT** — one day before verification):

> "As of April 1st, 2025, this site will no longer be operational… If you are currently using this
> service through Catulpa, please reach out directly to the appropriate contact listed below …
> **Children's Services** Whitney Moore … `wmoore@catulpa.on.ca` | (705) 733-3227 Ext. 2335 ·
> **Adult Services** Angie Bridekirk … `abridekirk@catulpa.on.ca` | (705) 733-3227 Ext. 2235"

⚠ **The two closure notices are differently worded** — Catulpa paraphrases (*"conclude its role in
maintaining this service"*) where respiteservices.com says *"end their role as owner and host"*.
**Quote whichever you cite to its own source; do not blend them.**

### (e) Build spec

1. **Do not store `supportyourway.ca` as a URL on any row.** If it is stored anywhere, remove it.
2. On `loc_empower_simcoe` and the S230 Family Relief row, record the fact plainly: *Empower Simcoe's
   Family Services page still tells families to "Visit supportyourway.ca"; that site stopped operating
   1 April 2025 and now redirects to a closure notice. Verified 2026-08-20.*
3. **Give BOTH live routes**, because the closure notice itself names both — Empower Simcoe Family
   Relief `familyreliefadmin@empowersimcoe.ca` / 705-726-9082 ext. 2259; Catulpa
   `catulparespite@catulpa.on.ca`, children's ext. 2335, adults ext. 2235.
4. **Do not claim a province-wide replacement exists.** Catulpa's published position is that one is
   being *sought*, not that one is in place.
5. Honest phrasing: *"The respite-provider matching website Empower Simcoe's page points you to has
   been shut down since April 2025. Two Simcoe agencies took over that function — Empower Simcoe and
   Catulpa — and both publish a direct human contact. Call or email one of them rather than the
   website."*

### (f) And the split behind it, both sides verbatim — because a family must know which agency is theirs

**Empower Simcoe — Family Relief Program:**
> "**Geographic Area: The area bounded by Elmvale with Horseshoe Valley Road to the north, 9th line of
> Oro to the east, Simcoe County boundary to the south, Highway 27 up to Thornton and Base Borden
> from Highway 27 to 90 on the west.**"

**Catulpa — Children's Respite Services:**
> "available to **families residing in Orillia, Midland, Collingwood, Alliston, and surrounding
> areas** who have a school-age child (up to 18 years of age) with a confirmed diagnosis of a
> developmental disability (IQ below 70)."

They are complementary, not overlapping, and **neither covers the whole county.** Empower holds a
metes-and-bounds box centred on Barrie–Innisfil–Base Borden; Catulpa holds the four outlying towns.
**Do not paraphrase Empower's boundary into a municipality list — it does not map cleanly onto one.**

---

# §3b. ⚑ THE CHIGAMIK SPEC — ADJ-15's condition, ACTIONED

**The condition, and why it is here.** ADJ-15 ruled S277 ships, *"with a condition attached to the
ruling, and it is not optional: the regulation paragraph must be quoted in the record's rationale so
a build session can re-judge it."* That condition was ratified at close-out and had **no owner** —
the close-out's own diagnosis of why it nearly went unactioned. It is discharged here, and
**re-confirmed against the live consolidated regulation on 2026-08-20.**

### The regulation, confirmed live today

Source: **O. Reg. 398/93, DESIGNATION OF PUBLIC SERVICE AGENCIES**, made under the *French Language
Services Act*, `https://www.ontario.ca/laws/regulation/930398`.

**Method, stated because it is exactly the trap this wave keeps measuring:** a direct curl with a
browser UA returns **HTTP 200 — and a JavaScript shell**, 1,681 characters reading *"e-Laws needs
JavaScript to function properly"*, with **no Schedule content at all**. That is a 200 that is not a
read. The working route was `r.jina.ai`, which returned the full 64,914-byte consolidated Schedule;
"Chigamik" appears exactly once, and ¶35, ¶35.0.1, ¶35.1 and ¶36 were read around it to confirm the
paragraph sits in situ. **Verified by body, not by status code.**

**¶35.0.2, verbatim:**
> **35.0.2** Centre de santé communautaire Chigamik Community Health Centre in respect of the
> following programs carried out on behalf of the Ministry of Health:
>
> i. Primary Care Services.
>
> ii. Community Outreach, **French Language System Navigation**, Mental Health and Addictions
> Counselling, Physiotherapy and Nutrition Services.
>
> iii. Administration and Management.

**Currency of the consolidation:** the amending-instrument citations inside the consolidated text run
to **O. Reg. 181/25 and O. Reg. 332/25** — amended through 2025. (The e-Laws currency banner renders
client-side and does not survive the jina route; the 2025 citations *inside the text* are the evidence
that can be stood behind, and that distinction is the honest one.)

**The scope note a later re-judge needs — the whole point of the condition.** The designation is
**programme-scoped, not organisation-scoped**, and **French Language System Navigation is designated
in its own right**. So the row's hook is statutory rather than inferred: navigation is the designated
service, the disability hook is the population navigated *for*, on the same footing as the 211 bodies
we already carry. **A session that wants to narrow the scope call can do it against the paragraph
above without re-fetching anything.** That is what the condition was for.

### The catchment rule that carries the row — in Chigamik's own French

`chigamik.ca/fr/a-notre-sujet/devenez-client`, loaded 2026-08-20:
> Habiter dans la zone de service qui comprend Midland, Penetanguishene, le canton de Tiny ou le
> canton de Tay.
> **Si vous préférez recevoir les services en français ou que vous en avez besoin, vous devez habiter
> dans la zone de service ou dans la plus vaste région de Simcoe Muskoka.**

And a third line **not in the register**, applying the same widening to Indigenous residents:
> Si vous vous identifiez en tant que personne des Premières nations, Métis, Inuit, ou autochtone
> urbain, vous devez habiter dans la zone de service ou dans la plus vaste région de Simcoe Muskoka.

**Grain, stated:** the anglophone catchment is four north-Simcoe municipalities; the francophone **and
Indigenous** catchment is the whole of Simcoe Muskoka. **A Barrie or Orillia francophone family IS in
catchment.** Carry it as a routing fact — it is the single thing a caregiver cannot get anywhere else,
and it is invisible on every finder and directory.

⚠ **A boundary the build must not blur.** The quoted criteria are headed *"soins de santé primaires"*.
The widening is stated **inside the primary-care eligibility block**. The community programmes are
separately and unconditionally open (*"Nul besoin d'être client inscrit de Chigamik pour participer
aux programmes gratuits — tous sont les bienvenus!"*) and the navigation service states its own
geography. **Do not paste the Simcoe-Muskoka widening onto every Chigamik service without saying
which one it governs.**

### Both sides quoted — the agency's list is not the regulation's list

| O. Reg. 398/93 ¶35.0.2 | Chigamik's own accreditations page |
|---|---|
| Primary Care · Community Outreach · **French Language System Navigation** · Mental Health and Addictions Counselling · Physiotherapy · Nutrition Services · Administration and Management | Soins de santé primaires · Services de diététiste · **Programmes d'éducation sur le diabète** · Services de santé mentale · Physiothérapie · **Navigation des services de santé en français** · **Programmes de promotion de la santé** |

The agency adds diabetes education and health promotion and drops Community Outreach and
Administration. **The regulation governs.** Carry the regulation's list and note the agency's wording
is looser. (That page's WP `modified` is **2023-03-25** — not fresh; currency for the organisation
comes from elsewhere on the same site: `carrefour-sante-communautaire-2` modified **2026-08-18**,
board page 2026-08-12, four more pages inside the last month. **The FLSA designation is a statutory
fact and does not depend on page freshness.**)

**Contact:** 287, promenade Bayshore, Midland ON L4R 0H1 · **705-527-4154** · fax 705-526-2870 ·
Mon 8h30–16h, Tue–Thu 8h30–19h30, Fri 8h30–16h, closed 12h–13h daily.

**⚠ The NAME DRIFT resolved, and the rule that comes out of it.** The register flagged two different
personal names for the French-language navigator. The agency-hosted referral form names **Céleste
Lalonde** and gives **ext. 258 — not the ext. 7258 the register carried**. The web page names no
person. **Ship the ROLE and the extension from the form; do not publish a person's name that the
agency's own live page does not carry.**
*(Incidental find worth a line in the row: the French page's "(FR)" form link serves an
English-only PDF.)*

---

# §4. Simcoe's grid disposition lines — drafted, for `notes/coverage_grid_dispositions.csv`

`audit_coverage_symmetry.py` reports **exactly five UNDISPOSITIONED cells for simcoe** today
(run 2026-08-20):

```
  simcoe
    ** UNDISPOSITIONED housing_stability_fund         filled in 5/6 areas · cmsm
    ** UNDISPOSITIONED property_tax_relief_disability filled in 5/6 areas · cmsm
    ** UNDISPOSITIONED low_income_transit_fare        filled in 5/6 areas · either
    ** UNDISPOSITIONED adapted_inclusive_recreation   filled in 5/6 areas · municipal
    ** UNDISPOSITIONED homemaking_support             filled in 4/6 areas · cmsm
```

That is the same five the dossier's §4a handoff table holds, and the count is correct rather than a
defect: **writing a disposition is a build action, and the sweep was research + critic.** This section
is the build action, specified.

**⚠ Two of the five answer at a DIFFERENT TIER than the grid predicts, and the grid's tier is a
hypothesis about how the landscape is organised, not a description of what is there** (dossier §5).
`homemaking_support` is flagged `cmsm`; in Simcoe it is delivered by a community agency scoped to one
municipality, and the County does not deliver it at all. `property_tax_relief_disability` is flagged
`cmsm`; Simcoe needs **up to three instruments** because two of its eighteen municipalities are
separated cities with their own tax base. Neither is a miss. **Read the landscape, not the label —
including when the label is ours.**

**Valid dispositions are `row` · `verified-absence` · `not-applicable` · `phone-pending`.** A `row`
disposition must name row ids that resolve, or the audit rejects it — so every line below is
conditional on its rows actually being built in the same session.

## The five lines, CSV-ready

*(⏳ PROVISIONAL where a verifier's live check is still outstanding; each line says which.)*

### 1. `housing_stability_fund` → **row**
⏳ *pending Verifier A's live check of the County's Housing Retention Fund page.*

### 2. `property_tax_relief_disability` → **row**
⏳ *pending Verifiers A (County instrument / By-law 7071-24) and B (Barrie's deferral).*
**The shape is already settled and does not depend on the checks:** the area needs up to three
instruments — the County (upper tier, 16 members), **Barrie** and **Orillia** (single tiers) — and
**Orillia's s.319 by-law is UNLOCATED.** That is not an absence: the *Municipal Act* obliges it. The
answer to an Orillia family must be *"the City runs one, ask for it"*, **never** *"there is none"*.

### 3. `low_income_transit_fare` → **row** — the Innisfil row, with the absences named at their grain
**This is the disposition most likely to be quietly dropped** (an absence takes work and produces no
row) **and it is the one where dropping it lets the model invent a programme.** The cell is filled in
5 of our 6 areas, so a model reasoning by analogy from Toronto's Fair Pass will manufacture a Simcoe
equivalent unless the absences are written down.

```csv
simcoe,low_income_transit_fare,row,prog_innisfil_fair_transit,https://online.innisfil.ca/Transit,2026-08-20,"FILLED IN ONE MUNICIPALITY ONLY. Innisfil's Fair Transit Program is the area's only income-tested fare product, and its eligibility was read at source on 2026-08-20 (online.innisfil.ca/Transit is server-rendered HTML, 16688 B, not a JS wall and not a PDF): 'Only Innisfil residents in households below the Low Income Cut-Off established by Statistics Canada or currently receiving Ontario Works or Ontario Disability Support Program payments will be eligible.' ODSP receipt is a CATEGORICAL route parallel to the income test, which puts this row on firmer in-scope footing than the four income-only recreation rows. Full after-tax LICO table published on the form (family of 1 $21,637 through 7+ $56,746). Confirmed live: two free return trips to the Innisfil Food Bank each month; the monthly cap moved from 30 to 50 subsidized trips and the Town covers up to $10 of a trip fare, under a distance-based pricing structure introduced 2026-07-01. THE DISCOUNT SIZE IS NOT PUBLISHED as of 2026-08-20 (method: full-body reads of the Town transit page and of the complete application) - the 2019-era '50 percent' figure appears on neither live source; the row ships with the discount unquantified and the amount goes to the phone ledger. Omit rather than hedge. VERIFIED ABSENCE of an income-tested fare on SIX other systems, method = complete published fare table read in the live page body on 2026-08-20: Barrie Transit, Orillia Transit/OWLS, County LINX (per-route zone matrix; there is no standalone LINX fares page - that URL is a genuine 404), Mid-Pen Transit, Colltrans, Wasaga Beach Transit. GRAIN: the service area runs SEVEN separately-governed transit systems, not three - the sweep's area-wide absence was an accurate enumeration attached to a false conclusion, and the four previously-unswept systems are now swept and absent rather than unknown. Orillia's affordable transit initiative reduced fares are a UNIVERSAL reduction with a published end date, NOT income-tested; it does not fill this cell and must never be presented as though it does. DO NOT read the absence as 'no disability fare': all seven systems publish a disability provision - CNIB free fare on Barrie, Orillia and Wasaga Beach, and support-person free travel on all seven (Wasaga Beach's is the eighth such provision and was in no candidate record). NAME COLLISION, the reason this find was lost once already: prog_innisfil_fair is Fee Assistance In Recreation, a different department's recreation subsidy - the two rows must carry disambiguating names. AND THE COLLISION HIDES A REAL LINK: 'If eligible for the Fair Transit program, you will also be automatically approved for the Town's Fee Assistance in Recreation program' - one tick-box, no second application, so a program_interaction must record the auto-approval or we send that family to file a form they do not need."
```

### 4. `adapted_inclusive_recreation` → **row**
```csv
simcoe,adapted_inclusive_recreation,row,prog_barrie_inclusion_services,https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services,2026-08-20,"City of Barrie Inclusion Programs & Services, verified live 2026-08-20 with the eligibility prose found in the page body. Quoted gate: 'The City is dedicated to providing meaningful recreation opportunities for participants experiencing disability through both adapted and integrated program options', plus a published support-need test ('Need or currently have additional support in a school setting; Have a safety plan in place at their school setting; Engage in behaviours often that could affect their safety or the safety of others; Need extra support at home for personal care such as feeding or toileting; Are currently using services from a disability or mental health agency'). Ages 4-21 for camps with adult camp programming in summer. TWO THINGS THE ROW MUST CARRY OR IT MISLEADS: the one-to-one support is NOT free ('There is an additional cost and separate registration required for inclusion one-to-one support staff') and it is NOT guaranteed ('it is not guaranteed that Inclusion One-to-One Support Staff will be available for the date(s) and time(s) requested'). The Summer camp one-to-one support subsidy is named but unpriced - phone ledger, not a guess. GRAIN: this cell is filled MUNICIPALLY, not county-wide; Barrie is one of at least eight municipalities in the service area publishing an inclusion or support-person recreation provision and the others are separate rows."
```

### 5. `homemaking_support` → **row + qualifier**
```csv
simcoe,homemaking_support,row,prog_ils_simcoe_homemaking,https://ilssimcoe.ca/programs/homemaking-services/,2026-08-20,"Independent Living Services Simcoe County's Homemaking Program, verified on ILS's own page 2026-08-20 (wp-json modified 2025-07-09). THE QUALIFIER IS THE CONTENT OF THIS LINE and the cell is NOT filled county-wide: 'This program is available in Barrie & area only at this time.' Eligibility verbatim: 'Be an adult with a physical disability or a senior 55 years or older; Be able to direct your own care; Have a safe home environment; Live within the Barrie and Area region; Be able to provide the cleaning equipment and products required.' Exclusion the sweep missed, also verbatim: 'Homemaking services are not available to individuals already receiving government-funded support services that include a homemaking service.' Dose: 'a minimum one-hour visit up to a maximum of four hours per month', Mon-Fri 8-5. Cost from ILS's own words rather than the 211 record: 'The ILS homemaking service is a fee-for-service program that is subsidized by Ontario Health with a subsidized rate based on your income.' GRAIN, and it runs the OPPOSITE way to the rest of this area's catchment work: Barrie is a SEPARATED CITY, so this programme does NOT serve the County's 16 member municipalities - a Midland or Alliston family must not be routed to it, and everywhere outside Barrie and area the honest route is Ontario Health atHome. THE COUNTY DOES NOT DELIVER HOMEMAKING AT ALL, method named: the simcoe.ca WordPress REST API, which indexes full page BODY text, returned zero hits across all 466 pages and 667 posts, and the County's own division page enumerates its five departments exhaustively. TIER CORRECTION: the grid flags this cell 'cmsm'; in Simcoe it is answered by a community agency scoped to one municipality. Finder 02 said FILLED and finder 03 said VERIFIED ABSENCE and both were right - what was wrong was the tier (ADJ-01)."
```
**Not an absence** — but the qualifier is the whole content of
the line: ILS Simcoe's Homemaking Program serves *"the Barrie and Area region"* only, and **the County
does not deliver homemaking at all** (method: the simcoe.ca WordPress REST API, which indexes full
page *body* text, returned zero hits across all 466 pages and 667 posts, and the County's own division
page enumerates its five departments exhaustively). Everywhere outside Barrie and area the honest
route is **Ontario Health atHome**. Finder 02 said FILLED and finder 03 said VERIFIED ABSENCE, and
**both were right** — what was wrong was the grid's `cmsm` tier for the cell (ADJ-01).

---

# §5. PHONE ledger — PHONE stays PHONE

**Ranked as the close-out ranked them (dossier §9h / §9i), by what it costs a family. None of these is
a row-hedge: where a fact is unresolved the row omits it.**

1. **[TOP] Barrie Public Library — Visiting Library Service: does delivery reach ORO-MEDONTE
   addresses?** `vls@barrielibrary.ca` / Barrie PL main line. **The site self-contradicts.** Bundle
   two standing questions into the same call round: the Wasaga Beach / Tiny "Books on Wheels"
   delivery area, and Midland's BoW delivery area (its page is silent).
   *Cost if wrong: a homebound family in a no-library township is promised a delivery that never
   comes — and it sits directly on the Tiny Township reimbursed-membership choice (dossier §4c),
   where we are otherwise telling a family which library to pick.*
   **Blocks the home-delivery claim on S342 (Oro-Medonte), which stays STRIPPED pending this call.**
2. **Hospice Huronia — admission criteria. 705-549-1034.** The question ADJ-16's "4 OUT" tally
   silently absorbed: its criteria were never read (the only source was an unread referral PDF).
   **Corrected: it is a PHONE item, not an OUT.** Ask whether admission names disability, medical
   fragility or a disability-shaped population (ADJ-13's test), or prognosis alone.
   *Cost if wrong: an under-65 palliative family in Penetanguishene gets an answer built on a
   document nobody read.*
3. **SCDSB — ASD After-School Social Skills: the coordinator email + the live registration URL.**
   Crystal Gronc, ASD After School Social Skills Program Coordinator. The email is printed on the
   page but Cloudflare-masks to every fetcher; the board's own registration landing URL 404s.
   *Cost if wrong: we name a free board-run programme and cannot tell a family how to apply.*
   **Unblocks S345's route.**
4. **Borden Family Resource Centre — Special Needs & Inclusion Support depth. 705-424-1200 x3994.**
   What do "information, support and referrals" actually reach, and **do they hold waitlist-portability
   knowledge for posted families?** A posted military family's provincial waitlist positions do not
   travel — that is the whole reason this body matters to us.

**RETIRED (mis-premised, do not call):** the two library-contact items superseded by contacts found on
the pages themselves — Innisfil Home Library **705-431-7410**, Wasaga Beach **705-429-5481 x2260**.

## Cluster B additions (municipal), 2026-08-20 — each rides on a SHIP and blocks nothing

| # | Who | Number | Exact question |
|---|---|---|---|
| B1 | Barrie Inclusion Services (S001) | **705-739-4220 ext. 4773** | "What does Inclusion One-to-One Support cost per program, and what does the Summer camp one-to-one support subsidy cover — a percentage, a flat amount, or a full waiver — and is there an application separate from the Inclusion Participation Form?" |
| B2 | Orillia Recreation / camps (S010) | **705-325-4386** | "Is there any fee to a family for the Day Camp Buddy Program on top of the day-camp registration fee, or is the Buddy provided at no additional charge?" |
| B3 | Penetanguishene Recreation (S030) | **705-549-7453 ext. 231** | "Two published contacts for Access to Affordable Recreation disagree — the web page lists one mailbox and the application PDF another, both at ext. 231. Which is current? And what subsidy rate or annual cap applies — the policy page publishes none." |
| B4 | Town of Wasaga Beach (S045) | **705-429-3844** | "How does a visitor borrow one of the Town's four Mobi-chairs — where are they kept, is there a booking or sign-out process, and which of Beach Areas 2, 4 and 5 has one available?" |
| B5 | Town of Innisfil Customer Service (S267) | **705-436-3710** | "What is the size of the Fair Transit discount under the distance-based pricing that started 2026-07-01 — a percentage off the flat fee, a reduced flat fee, or a larger Town subsidy than the standard $10 per trip?" |
| B6 | BWG Inclusion Coordinator (S034) | **905-775-7529 ext. 8307** | "What is the additional fee for one-to-one Inclusion support, on top of the general camp registration fee, for the one week per child that is available?" |
| B7 | County of Simcoe LINX | **1-866-893-9300 ext. 1210** | "May a City of Barrie or City of Orillia resident **hold** a LINX Support Person Card, or is the card only issued to residents of the sixteen member municipalities? The eligibility sentence states a functional test and no residency test, but Barrie and Orillia residents are called 'outside the service area' for LINX Specialized Transit." |

## Cluster C additions (providers), 2026-08-20

| # | Who | Number | Exact question |
|---|---|---|---|
| C1 | **Alliston Lions Club** — Health & Welfare Committee | **705-435-4012, press 2** | "Does the Health and Welfare Committee still lend wheelchairs, walkers and bathroom equipment? What deposit do you take, and how do I book an appointment?" *(the loan service is absent from the homepage; the site's newest dated item is May 2025 — no dated currency evidence)* |
| C2 | **Deaf Access Simcoe Muskoka** | **705-728-3577** (TTY 705-728-3599) | "Your website shows two Barrie addresses — 11 Victoria Street Suite 214 and 20 Anne St. South Unit 9. Which one do people come to?" *(both live today in the EN and FR footers, identical phones — omit the street until settled)* |
| C3 | **Brain Injury Services Muskoka Simcoe** | **705-734-2178** | "Your contact page says 121 Wellington Street West and your FAQ says 21 Essa Rd. Which is the main office?" *(conflict confirmed live on two pages today)* |
| C4 | **Empower Simcoe** — Respite Coordinator | **705-726-9082 ext. 2259** | "What is the current daily rate for Residential Respite and what area does it cover? And is your Orillia day site at 35 West Street or 4 King Street — your website says both, two paragraphs apart." |
| C5 | **Empower Simcoe** — Purchased Services | **705-726-9082** / feeforservice@empowersimcoe.ca | "What does each Purchased Services programme cost now, and can I pay with Passport or Special Services at Home? Your site lists the programmes but no longer shows prices." *(the register's five prices are gone from the live page — they were third-party sourced)* |
| C6 | **Orillia Soldiers' Memorial Hospital** — Children's Therapy | **705-325-2201 ext. 6753** (alt. **705-558-2260**) | "The County lists two numbers for Children's Therapy Services. Which do families call, and do all intakes still go through CTN on 1-866-377-0286?" |
| C7 | **Borden Family Resource Centre** | **705-424-1200 ext. 3994** | "Can a veteran's family or a reservist's family use Special Needs & Inclusion Support? And when a family is posted in, does the Centre help with the fact that provincial waitlist positions don't transfer — do you hold that knowledge or refer it out?" *(this is close-out phone call #4, now with the eligibility half attached: veterans are NOT named in the published eligibility)* |
| C8 | **Kerry's Place Autism Services** | **1-833-775-3779** | "Do you have a Simcoe office, and where? And is the local number 905-713-6808 or 705-713-6808 — the County lists one and your site lists the other." |
| C9 | **Independent Living Services Simcoe County** | **705-737-3263** (TTY 705-737-3242) | "Is 705-817-8300 still the intake line? Is there a fee for Personal Support Services? And is Assisted Living a separate program from Personal Support, or one assessment?" |
| C10 | **CADS Snow Valley** — Ian Duff | snowvalley@cadsontario.ca | "Are the Simcoe programmes running for the 2026/27 season, what does a student pay, and how long is the wait?" |

## Cluster D additions (francophone · SEAC · institutions · library), 2026-08-20

| # | Who | Number | Exact question |
|---|---|---|---|
| D1 | **LDAYS — assessment pricing** ⭐ | **905-884-7933 ext. 8** (Madison) / madison.alexandra@ldays.org | "What does a psychoeducational assessment through your Psychology Matters partnership cost, all-in, for a child and for an adult; what does the ASD assessment in the Barrie office cost on top; how long is the current wait; and is any payment plan available given that you state there are no subsidies?" |
| D2 | **Project Lifesaver — ongoing cost, two live sources disagree** | **705-722-1066 ext. 234** (Alzheimer Society) — cross-check Barrie Police **705-725-7025** | "After the first $500 year, is there any further charge? Your page says '$500 with no additional fees at this time' and Barrie Police's page says '$120 annually or $10 per month' — which is correct today?" |
| D3 | **SCDSB — the application route** | **705-728-7570**, ask for **Crystal Gronc** | "scdsb.on.ca/inclusiverecreationprograms 404s and Special Education doesn't link to it — what is the working URL or address for the application form, what is the coordinator's email, and when does Fall 2026 registration open?" *(= close-out phone call #3)* |
| D4 | **LDAYS — 2026 bursary cycle** | **905-884-7933** / info@ldays.org | "Your resources page says applications for 2026 closed August 7 at 3 pm — has the 2026 cycle been awarded, and when does the next open? Are the amounts still $1,000 across the three streams?" |
| D5 | **Down Syndrome Association of Simcoe County** | **705-817-1019** / info@dsasc.ca | "Both bursaries read 'Applications now closed' — is the 2026-27 cycle opening September 1 with an early-October deadline as before? And confirm the $25 membership-fee waiver process for a family for whom the fee is a barrier." |
| D6 | **Chigamik — navigator identity and route** | **705-527-4154 ext. 258** | "Is Céleste Lalonde still the French Language System Navigator, is ext. 258 still correct, and is there a French version of the referral form? The link on your French page labelled '(FR)' serves the English PDF." |
| D7 | **Special Olympics Orillia — currency** | orillia.registrar@specialolympicsontario.ca | "Which of your 12 sports are running in the 2026-27 season, on what days, and what does an athlete pay? Your site's most recent dated content is from 2020." |
| D8 | **Special Olympics South Simcoe — cost + age floor** | **1-888-333-5515 ext. 276** | "What does an athlete pay per season, and is there a minimum age to register?" |
| D9 | **DSASC — Young Adults Day Program intake** | **705-817-1019** | "Fall 2026 registration was published as closing August 21 at 4 pm — is there a waiting list, and when does the winter session open?" |
| D10 | **York-Simcoe Brain Injury Services — which form for which address** | **705-728-9143** / 1-800-362-7793 | "For a family in [municipality], is the referral the Mackenzie Health form or the North Simcoe Muskoka ABI Collaborative form? Where exactly is the South Simcoe / North Simcoe line drawn?" |
| D11 | **CMHA Simcoe County — Dual Diagnosis Case Management** | **705-726-5033** | "What are the eligibility criteria, catchment and referral route, and is it self-referral like the court streams?" |

⏳ *Further cluster additions append here.*

---

*Written by the build-verification orchestrator, 2026-08-20. No data files edited.*
