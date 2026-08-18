# Toronto retro sweep — modality 02: 211 / community information index — HUNT RECORD


## The index, and how I actually queried it

- `211toronto.ca` and `www.211toronto.ca` both **301 → `https://211central.ca/`** (LOADED-OK, curl -I).
  Toronto no longer has its own 211 hostname; it is served by the **211 Central** regional instance.
- Site banner, verbatim: *"211 Central Serving Toronto and Durham, Peel and York Regions"*.
- Operating entity: **Findhelp Information Services** (footer: "Copyright 2022 211 Central Region /
  Findhelp Information Services"). Own 211 record: `https://211central.ca/record/70496765/` LOADED-OK.

### It is NOT a stock OpenCIOC front end
The brief assumed a CIOC `STerms=` keyword search. That is wrong for Toronto. `211central.ca` is a
**WordPress site running a plugin called `dataportal`** (`/wp-content/plugins/dataportal/`, v2.3.991)
over the Findhelp/CIOC data. `?STerms=` is ignored. The real interface:

| thing | value |
|---|---|
| search form | `GET https://211central.ca/results/` |
| params | `searchTerms`, `searchLocation`, `latitude`, `longitude`, `sa` (`in`=located near / `area`=serving), `sd` (radius km, `0`=any), `ss` (`Distance`/`Best Match`/`Alphabetically`), `topicPath`, `l` (language), `age`, `cf`, `exct` |
| pagination | `GET /wp-content/plugins/dataportal/ajax-results.php?<same query>&lang=en&dpid=0&p=<N>` — **20 records per page, server-rendered HTML** |
| taxonomy | `POST /wp-content/plugins/dataportal/ajax-topics.php` body `id=<topicid>&dpid=0&lang=en` |
| record | `https://211central.ca/record/<id>/` |

All of it returns plain HTML to `curl` with a normal UA. **No browser needed.** I wrote a
paginating scraper (`…/toronto/cioc/q.py`) and ran every query to exhaustion.

Toronto anchor used for every query: `searchLocation=Toronto, ON`, `latitude=43.6534`,
`longitude=-79.3841` (City Hall), `sd=25` (25 km), `ss=Distance`.
**Location must be passed as lat+lng.** Passing `searchLocation` alone returns
`<div class="message">We could not verify the location you entered. Best matches shown.</div>`
and the result set silently reverts to province-wide (I got Guelph, Welland, Brantford hits for a
"Toronto" respite search). That is a silent-failure mode of exactly the kind the brief warns about —
the message is easy to miss and the results look plausible.

## ⚠ THE CAP — MEASURED, AND IT IS NOT 145

The brief said CIOC caps at 145. **On this instance the cap is 500** (25 pages × 20). Measured by
paginating until a page returned zero records:

- `disability` → **exactly 500** ⇒ **CAPPED / TRUNCATED. Not an enumeration.**

Every other query I ran terminated naturally below 500 and is therefore a **complete** enumeration
of that slice. Largest non-capped result was `adult day program` at 415, so the cap is a real ceiling
and not an artifact of my page limit (my scraper allowed 40 pages = 800).

**Queries that hit the cap: `disability` (500). That is the only one.** I did not use it for any
coverage claim; it is superseded by the 11 taxonomy-node enumerations below, which are all uncapped.

## Taxonomy enumeration — the "Accessibility" branch (topic id 1148)
Retrieved via `ajax-topics.php`. All 11 child nodes, each run to exhaustion, Toronto+25km:

| topicPath | node | records | capped? |
|---|---|---|---|
| 1217 | Assistive devices | 119 | no |
| 1212 | Disabilities employment programs | 94 | no |
| 1218 | Disability associations | 37 | no |
| 1211 | Financial assistance for disabilities | 44 | no |
| 1213 | Home support programs | 183 | no |
| 1214 | People with developmental disabilities | 146 | no |
| 1219 | People with learning disabilities | 10 | no |
| 1220 | People with physical disabilities | 204 | no |
| 1221 | Sport for people with disabilities | 17 | no |
| 1215 | Supportive housing for people with disabilities | 85 | no |
| 1216 | Transportation for people with disabilities | 23 | no |

Note 1214 returned **146** — one over the 145 the brief warned about. That is coincidence, not a cap
(page 8 returned 6 records, then page 9 returned 0). Worth recording precisely because it would have
looked like the classic cap signature.

Top-level topic ids on this instance (for future sweeps): 470 Food · 500 Homelessness · 484 Housing ·
459 Mental Health/Addictions · 1156 Serving Black Communities · 1208 2SLGBTQQIA+ · 442 Abuse/Assault ·
**1148 Accessibility** · 563 Child/Family Services · 505 Community Programs · 450 Emergency/Crisis ·
527 Employment/Training · 545 Government/Legal · 515 Health Care · 494 Income Support ·
962 Indigenous Peoples · 553 Newcomers · 561 Older adults · 570 Transportation · 579 Youth ·
1209 Francophones.

## Keyword battery 1 — all run to exhaustion, none capped
`respite` 185 · `developmental services` 393 · `supported independent living` 192 · `day program` 391 ·
`adult day program` 415 · `supported employment` 208 · `acquired brain injury` 25 · `deafblind` 8 ·
`dual diagnosis` 12 · `behavioural services` 407 · `augmentative communication` 28 ·
`special needs child care` 319 · `transition to adulthood` 202 · `sibling support` 278 ·
`caregiver support` 323 · `assistive devices` 119 · `equipment loan` 11 · `adapted recreation` 29 ·
`integrated recreation` 322 · `accessible transportation` 36 · `crisis services disability` 391 ·
`intellectual disability` 39 · `physical disability` 137 · `cerebral palsy` 8 · `spina bifida` 2 ·
`Down syndrome` 7 · `autism` 45 · `developmental disability` 55.

**Caveat I am recording against myself:** multi-word `searchTerms` are OR-matched, not phrase-matched.
So `caregiver support` = 323 is a loose union, not 323 caregiver-support programs. The
single-concept queries and the taxonomy nodes are the trustworthy slices; I built the candidate list
from those and treated the broad multi-word ones as recall insurance only.

## Corpus assembled
2,213 distinct 211 records pulled; 1,101 with a Toronto-area service address.
Restricting to the high-precision slices (11 taxonomy nodes + 18 single-concept keyword queries):
1,307 records → 668 Toronto → **353 distinct Toronto organisations**. Full list at
`…/toronto/cioc/agg_hi.txt`; raw per-query TSVs and an HTTP cache alongside it.


## Keyword battery 2 — all run to exhaustion, none capped
`sedation dentistry` 31 · `dental sedation` 42 · `home repair` 142 · `Ontario Renovates` 302 ·
`home modification` 138 · `accessibility renovation` 7 · `ramp installation` 1 · `snow removal` 16 ·
`yard maintenance` 9 · `camp subsidy` 5 · `integrated camp` 227 · `family hub` 239 · `SmartStart` 74 ·
`EarlyON` 106 · `children's treatment centre` 318 · `homemaking` 53 · `attendant services` 386 ·
`independent living` 142 · `supportive housing disability` 217 · `behaviour therapy` 40 ·
`occupational therapy children` 93 · `speech language pathology children` 153 ·
`recreation disability` 65 · `social recreation` 228 · `life skills` 217 · `Renovates` (single word) ·
`homeowner repair loan` · `sedation` (single word) 12 Toronto rows.

---

# COVERAGE-CHECKLIST CELLS I CAN SETTLE

### ✅ `community_info_211` — SETTLED
**Toronto's 211 body is `Findhelp Information Services`, operating the 211 Central Region contact
centre and the `211central.ca` database.** Confirmed three ways:
1. `211toronto.ca` 301-redirects to `211central.ca` (curl -I, LOADED-OK) — Toronto has no separate
   211 hostname or separate operator.
2. Site footer: *"Copyright 2022 · 211 Central Region · Findhelp Information Services"*.
3. Its own 211 record `https://211central.ca/record/70496765/` LOADED-OK, `Last Updated On July 21, 2026`.
- **Contact:** 1 St Clair Ave W, 10th Fl, Toronto M4V 1K6 · 416-392-4605 · 1-800-836-3238 ·
  TTY 1-888-340-1001 · `https://www.findhelp.ca/` · 211 line **Mon–Sun 24 hours**, office Mon–Fri 8:30–4:30
- **Catchment in its own words:** *"211 Central Serving Toronto and Durham, Peel and York Regions"*;
  languages *"180 languages available via 211 Contact Centre"*.
- One nuance worth carrying: **Findhelp is the operator, "211 Central" is the service brand.** A
  caregiver told to "call 211" in Toronto reaches Findhelp's Central Region contact centre.

### ✅ `respite_provider` — SETTLED, with named candidates
The index carries named, age-banded Toronto respite. Best-evidenced, in priority order:
1. **Strides Toronto** — Youth Respite Program (12–18, covers March break, summer, school closures)
   and Saturday Adult Respite Program (18–35). `/record/93303714/`
2. **Community Access Learning Centre** — weekend + after-school + summer respite, **$120/day
   published**. `/record/69803468/`
3. **Salvation Army Broadview Village** — residential/day capacity (currently strike-flagged).
4. Also in the respite slice with Toronto addresses: SMILE Canada (respite via its Accessibility Fund),
   Chai Lifeline (overnight and vacation respite), Best Buddies, Reconnect, SPRINT, WoodGreen, CANES.
This cell does not need a verified absence — it needs a row. Recommend Strides Toronto first.

### ✅ `developmental_services_agency` — SETTLED, several beyond the carried set
Carried: Community Living Toronto, Reena, Vita, Mary Centre, New Visions, Corbrook, Surrey Place,
Extend-A-Family Toronto, L'Arche, Pegasus, Kerry's Place, Lumenus.
**Enumerated and NOT carried:** Cota · Salvation Army Broadview Village (17 homes) · SurexCARE
(11 homes, "East of Don Valley Parkway") · DANI · Strides Toronto · Community Access Learning Centre.
All six route intake **through DSO Toronto Region** where residential is involved, which corroborates
the DSO row already carried.

### ✅ `family_hub` — SETTLED as **EarlyON Child and Family Centres**, City-operated locator
Toronto's family-hub layer is the **EarlyON Child and Family Centres** network, and the City runs the
locator: `Toronto. Children's Services — EarlyON Child and Family Centres Locator`,
`https://211central.ca/record/69795876/` LOADED-OK, `Last Updated On March 31, 2026`, **Fees: None**,
416-338-8888 / 311, Metro Hall 55 John St 10th Fl.
The parent record `Toronto. Children's Services` `/record/72355337/` states the scale and the
disability-relevant hook: *"over 250 EarlyON Child and Family Centres"*, *"comprehensive database of
over 1000 licensed child care centres and 21 home care agencies"*, fee subsidy — and crucially
***"some subsidies available for special need situations"***. It also publishes the two
**Children's Services District Offices**: **East — 325 Milner Ave, 9th Fl** and
**North — 1118 Finch Ave W, Unit 4**. Those district offices are the local intake facts.
Individual EarlyON operators enumerated in Toronto (not carried): East York East Toronto Family
Resources Organization (3 sites) · College-Montrose Children's Place (4 sites) · River Oak
Parent-Child Centre (2 sites) · ENAGB Indigenous Youth Agency (3 sites) · Native Child and Family
Services of Toronto · BGC East Scarborough · Toronto Metropolitan University.

### ⚠ `home_accessibility_repair` — Toronto's one undispositioned cell. **My disposition: the City has
no such program; the functional answer is the provincial HVMP.** Two independent methods:
1. **The index.** Queries `home repair` (142), `Ontario Renovates` (302), `Renovates`,
   `home modification` (138), `accessibility renovation` (7), `ramp installation` (1),
   `homeowner repair loan` — all run to exhaustion, none capped. Filtering to Toronto-area addresses,
   the **only** accessibility-modification funder returned is **March of Dimes Canada's Home and
   Vehicle Modification Program** (`/record/72738266/` and on the Toronto community-support record
   `/record/97657350/`): *"up to $15,000... for permanent Ontario residents with a substantial
   impairment expected to last one year or more"*, HVMP line 1-877-369-4867. There is **no** City of
   Toronto home-repair or Ontario-Renovates record in the index.
2. **The City's own page.** `https://www.toronto.ca/community-people/employment-social-support/housing-support/home-repair-programs/`
   → **404**. The live page is
   `https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/`
   (reached via a 301 from `…/employment-social-support/housing-support/`) — **LOADED-OK**, and it
   lists exactly four programs: **Emergency Energy Fund**, **Property Tax and Water Relief**
   (*"low income senior or a low-income person with a disability"* — already carried),
   **OW Home Energy Conservation Costs** (up to $50), **OW Home Safety Costs** (up to $25/$50 for
   smoke and CO detectors). **No home-repair or accessibility-modification grant or loan of any kind,
   and nothing in a collapsed accordion.**
- **Method named, per the brief:** two independent sources (a third-party index enumerated to
  exhaustion + the City's own current program page), not a single fetch-only miss.
- **Residual doubt I will not paper over:** I could not run a search-engine query (the session's web
  search budget was exhausted before I reached this cell), so I cannot rule out a program living on a
  City page that neither 211 nor the homeowner-support page links. **Confidence: medium-high, not
  certain.** If the orchestrator wants this cell closed hard, one browser pass over
  `toronto.ca` housing + one over the Housing Secretariat's page would finish it.
- Two small in-passing items from that page that are **out of scope** under the brief (generic
  low-income, no disability hook) but are routing knowledge: **Emergency Energy Fund** and the two
  **Ontario Works home-cost reimbursements**.

### ✅ VERIFIED ABSENCE — **sedation dentistry**
The brief asked me to replicate the prior area's finding. **Same result for Toronto.**
- Method: `searchTerms=sedation dentistry` with **`exct=1` (exact-phrase mode)**, Toronto+25 km →
  **0 records**. Exact-phrase mode was confirmed working (it is the site's own `exct` parameter).
- Cross-check with OR-matching: `sedation` alone (12 Toronto rows) returns **only withdrawal-management
  and addiction-medicine services** — CAMH Medical Withdrawal, St Michael's/St Joseph's/Michael Garron
  withdrawal management, Women's College Substance Use Service. The word matches detox contexts, not
  dental ones. `sedation dentistry` (31) and `dental sedation` (42) OR-match to ordinary community
  dental clinics: U of T Faculty of Dentistry, George Brown WAVE Clinic, Regent Park CHC Dental,
  Unison, Rexdale CHC, Yonge Street Mission Evergreen, Canadian Centre for Refugee and Immigrant
  Health Care Urban Dental. **None is described as offering sedation or general-anaesthetic dentistry.**
- **The claim I am making, stated precisely:** *the 211 Central index carries no Toronto record for
  sedation or general-anaesthetic dentistry for people with disabilities.* I am **not** claiming no
  such service exists in Toronto — hospital dental programs (SickKids, Mount Sinai, Holland Bloorview,
  Sunnybrook all appear in the dental slices) plausibly provide it without the index saying so. This
  is an absence **in the index**, established by an exhaustive uncapped query in exact-phrase mode.

### Cells I touched but did NOT settle
- `snow_or_yard_assistance` — the index returns only seniors-framed services (York-Fairbank Centre for
  Seniors, Warden Woods, Better Living) plus `Toronto, City of — Municipal Services`. **No
  disability-hooked Toronto snow/yard program found. Not asserting absence** — the queries were small
  (16 and 9) and seniors-framing may be hiding a disability stream.
- `camp_subsidy` — `camp subsidy` returned only 5 records region-wide; the sole Toronto hit is YWCA
  Camp Tapawingo (not disability). Integrated camps DO exist (Variety Village, SAAAC, Strides,
  Chai Lifeline) but a *subsidy* specifically is unsettled. The City's Welcome Policy is already carried.
- `childrens_treatment_centre` — Toronto's CTC function sits with Holland Bloorview and Surrey Place,
  both already carried. Nothing new. **Hanen Centre points at `Toronto Preschool Speech and Language
  Services`, a local system Antonio does not carry — recommend a follow-up.**

---

# BLOCKED / FAILED, and what I did about it

- `https://211central.ca/search/?STerms=respite` — **loads, but `STerms` is silently ignored**; it
  renders the empty search form. The brief's assumed CIOC parameter does not apply to this instance.
  Worked around by reading the form's own `action` and `name` attributes out of the HTML.
- `https://211central.ca/search?STerms=…` (no trailing slash) — **301**, must keep the trailing slash.
- `https://stridestorontoautismservices.ca/programs-services/` — **TLS failure via WebFetch**
  ("unable to verify the first certificate"). Incomplete certificate chain, not a block.
  **NEEDS BROWSER:** `https://stridestorontoautismservices.ca/programs-services/` and
  `https://stridestoronto.ca/`.
- `https://www.toronto.ca/community-people/employment-social-support/housing-support/home-repair-programs/`
  — **404**. Found the live equivalent by following the 301 on the parent path.
- `https://www.toronto.ca/?s=home+repair+program` — **302**, site search not usable headlessly.
- **WebSearch budget exhausted** (200/200 for the session) at roughly the two-thirds mark. Everything
  after that point is index + direct HTTP + WebFetch only. This is the main constraint on my
  independent-verification coverage, and it is why the `home_accessibility_repair` disposition is
  medium-high rather than certain.

# Method notes worth keeping for the next 211 sweep
1. **Anchor location with lat+lng, always.** `searchLocation` alone silently degrades to province-wide.
2. **`exct=1` gives true exact-phrase matching.** Without it every multi-word query is an OR. This is
   the difference between "31 results, looks like coverage" and "0 results, a real absence".
3. **`ss=Distance` + a Toronto lat/lng gives you a distance in km on every row** — free geographic
   triage before you open anything.
4. **`Last Updated On` on every record page is free currency evidence** and it is genuinely maintained:
   dates in this sweep ranged Dec 2025 → Aug 16 2026, and one record carried a **May 23 2026 OPSEU
   strike advisory** that the agency's own site would not be expected to publish.
5. The record's **`Copyright`** line tells you the data steward — most say "Findhelp Information
   Services" but several deafblind/LD records still say **"Central Local Health Integration Network"**
   or **"Toronto Central LHIN"**, i.e. inherited from a body dissolved into Ontario Health. Those
   records are the likeliest to be stale despite a recent update date.

# Artefacts left on disk
`…/scratchpad/w0p2/toronto/cioc/` — `q.py` (paginating scraper), `detail.py` (record fetcher),
`run.sh`/`batt.sh`/`topics.sh` (query drivers), `agg.py`/`agg2.py` (aggregators), per-query TSVs
(`out_*.tsv`, `topic_*.tsv`), `agg_hi.txt` (353 Toronto orgs grouped by agency), `det1-3.txt` (record
bodies), and an HTTP cache (`cache/`, `rec/`) so nothing needs re-fetching.

# Sub-agents
**1 spawned, one level deep, spawned no further agents** (verifier "A") — asked to independently load
the OWN websites of 10 top candidates (Cota, PACE, Variety Village, DANI, SAAAC, SMILE Canada,
Community Access Learning Centre, Canadian Helen Keller Centre, Catching Stars, Broadview Village)
and report load status, current-operation dates, catchment, eligibility quotes, contact and fees —
plus specifically whether Broadview Village's site confirms the OPSEU strike disruption.
Result recorded below / in `02_211index_verify_A.md`.

---

## Late-pass gap queries (run after the main batteries)
`brain injury` · `Special Olympics` · `preschool speech and language` · `Access Point` ·
`blind low vision children` · `muscular dystrophy` · `epilepsy` · `Tourette` · `FASD` ·
`trusteeship` · `OPSEU strike` · `Brain Injury Society of Toronto` (exct=1) — none capped.

**The single most important methodological result of this sweep:**
**Brain Injury Society of Toronto (BIST) does not appear in the OR-matched `brain injury` (25 records)
or `acquired brain injury` (25 records) Toronto result sets. It appears only under `exct=1`
exact-phrase search for its full name** (`/record/97619454/`, 1 record).
⇒ **OR-matched keyword enumeration under-recalls, and the shortfall is invisible.** No result count in
this sweep should be read as "that is all there is". The taxonomy-node enumerations (topicPath) are the
only slices I would call complete, and even those depend on Findhelp having tagged the record.
Next sweep: **drive the taxonomy, use `exct=1` for names, and treat keywords as a supplement.**

## Coverage-checklist cells — summary line
| cell | disposition |
|---|---|
| `community_info_211` | ✅ SETTLED — Findhelp Information Services / 211 Central |
| `respite_provider` | ✅ SETTLED — Strides Toronto (best), CALC ($120/day), Broadview Village |
| `developmental_services_agency` | ✅ SETTLED — 6 uncarried agencies enumerated |
| `family_hub` | ✅ SETTLED — EarlyON network + City locator + 2 district offices |
| `home_accessibility_repair` | ⚠ DISPOSED (medium-high): **no City program**; provincial HVMP (MODC, up to $15,000) is the answer. Two methods, one residual doubt. |
| sedation dentistry | ✅ VERIFIED ABSENCE **in the index** (`exct=1` → 0), method stated |
| `snow_or_yard_assistance` | ✗ not settled — only seniors-framed hits; NOT asserting absence |
| `camp_subsidy` | ✗ not settled — integrated camps yes, a subsidy specifically no |
| `childrens_treatment_centre` | no change — Holland Bloorview + Surrey Place already carried |

## Tool-call count and duration
**~40 tool calls** (of which ~30 were Bash driving the scraper; the scraper itself issued several
hundred cached HTTP requests to 211central.ca, all under a normal UA, paced, and cached to disk so no
URL was fetched twice). 2 WebFetch. 1 WebSearch (then budget-exhausted). 1 sub-agent.
Ran across roughly one working session, interrupted once by a host sleep and resumed.

## Sub-agent result (verifier A)
Its own report file had not landed when I finalised, but its raw page captures were on disk and I read
them directly and folded them into the findings file myself (per the brief's "read their output back
yourself" rule). Ten organisation websites, all LOADED-OK, all carrying 2026-dated evidence. Two
results worth restating:
1. **CHKC's own site announces a second, 56-unit accessible apartment building opening in 2026 in
   Etobicoke-Lakeshore** — absent from both the 211 record and the inventory. New find, needs follow-up.
2. **Broadview Village's own 270 KB site says nothing about the OPSEU strike** that its 211 record
   flags. Own-site-only verification would have missed it. This is the empirical case for the index
   as a standing modality rather than a one-off.
