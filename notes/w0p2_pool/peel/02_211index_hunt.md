# Peel retro sweep — modality 02: 211 / community information index — HUNT RECORD

STATUS: IN PROGRESS

## BROWSER-NEEDED
(none yet)

---

## STEP 1 — PLATFORM IDENTIFICATION AND CAP (done before enumerating, per brief)

**Peel is served by the same instance as Toronto: `211central.ca`.**
Site banner, verbatim: *"211 Central Serving Toronto and Durham, Peel and York Regions"*.
Operating entity: **Findhelp Information Services**.

It is **NOT** a stock OpenCIOC front end. It is a WordPress site running a plugin called
`dataportal` over Findhelp/CIOC data. `?STerms=` is silently ignored.

| thing | value |
|---|---|
| results (paginated, server-rendered HTML) | `GET /wp-content/plugins/dataportal/ajax-results.php?<query>&lang=en&dpid=0&p=<N>` — **20 records/page** |
| taxonomy children | `POST /wp-content/plugins/dataportal/ajax-topics.php` body `id=<topicid>&dpid=0&lang=en` |
| record | `https://211central.ca/record/<id>/` |
| params | `searchTerms`, `searchLocation`, `latitude`, `longitude`, `sa` (`in`=located near / `area`=**serving** this place), `sd` (radius km, `0`=any), `ss`, `topicPath`, `exct` (1 = exact phrase), `age`, `l` |

### THE CAP — RE-MEASURED FOR PEEL, INDEPENDENTLY. IT IS **500**.
`searchTerms=disability`, Mississauga anchor, `sa=in`, `sd=25` → **exactly 500** ⇒ CAPPED.
Confirms the Toronto measurement (500 = 25 pages × 20) on this instance. Not 145.

### The key methodological improvement over the Toronto run: use `sa=area`, `sd=0`
`sa=area` means "agencies whose **service area** covers this point", and it makes the index print an
explicit **`Serving <place>`** string on every row — i.e. **the catchment, in the source's own words,
for free, on every record**. Measured behaviour of `disability` at the Mississauga anchor:

| mode | sd=5 | sd=10 | sd=15 | sd=25 | sd=50 | sd=0 (any) |
|---|---|---|---|---|---|---|
| `sa=in` (located near) | | | 199 | **500 = CAPPED** | | |
| `sa=area` (serving) | 31 | 64 | 92 | 303 | 385 | **393 — uncapped** |

⇒ **`sa=area&sd=0` is both the semantically correct query for a catchment sweep and the one that
stays under the cap.** All enumeration below uses it.

Because `sa=area&sd=0` returns exactly "everything serving THIS point", Peel needs **three anchors**
(an agency serving only Brampton does not cover Mississauga):
- Mississauga (City Hall) `43.5890, -79.6441`
- Brampton (City Hall) `43.6858, -79.7594`
- Caledon (Caledon East) `43.8663, -79.8697`

**Location must be passed as lat+lng.** `searchLocation` alone silently degrades to province-wide
with an easily-missed `"We could not verify the location you entered"` notice.

---

# === EXTRACT-COMPLETER PASS === (2026-08-19)

Finder 02 was cut off after STEP 1 (platform + cap on `211central.ca`) and never wrote its enumeration
record or its structured extract. This pass wrote `02_211index_extract.md` from finder 02's four raw
files, then finished the modality's unfinished enumeration on a fresh budget. Finder 02's record above
is untouched.

## BROWSER-NEEDED
1. `https://www.facebook.com/` + `https://www.instagram.com/` — search **"Down Syndrome Association of Peel" / DSAP**.
   QUESTION: is there any post from 2025 or 2026? DSAP's website has a 2026 copyright footer and **no dated
   item of any kind**; a grassroots parent group of this type typically migrates to social while the site
   ossifies. This is the one fact that turns record 6 from NEEDS-VERIFICATION into SHIP or into a closure.
2. `https://iphcc.ca/myhealth/` — the IPHCC "find a provider" map is JS-driven and did not yield to fetch.
   QUESTION: does any Indigenous primary-care provider appear inside Peel Region? This is the one open
   confirmation on absence record 28.
3. `https://www.jakeshouse.ca` — QUESTION: does the Inclusive Housing Program or the 18–30 employment
   stream actually operate in Peel, or only elsewhere in Ontario? Record 8 is the one candidate in finder
   02's batch that never got an own-site pass.

## WEBSEARCH
**I ran out of search: NO.** I did not issue a single WebSearch call in this pass and did not approach the
per-agent-tree ceiling. Every fact below came from direct HTTP against the CIOC instances themselves,
which answer far more precisely than search does. The budget is left intact for the next agent in this tree.

---

## STEP A — PLATFORM: CORRECTED AND EXTENDED

Finder 02's platform work was right about `211central.ca` but it is **not the index that matters most for
Peel**. Peel is served by a **family of four OpenCIOC directories over one shared database**, operated
locally, plus two healthlines. Finder 02 never found them.

| host | directory | operator |
|---|---|---|
| **`peel.cioc.ca`** | **Community Services Directory — THE BROAD INDEX** | Community Information Partners Peel (CIPP), a CDRCP program |
| **`snipeel.ca`** | **Special Needs Services Directory — the disability-specific view** | same |
| `peelchildcare.cioc.ca` | Early Learning and Child Care Directory | same |
| `peel-francais.cioc.ca` | French Language Services Directory | same |
| `peelfamilyconnect.cioc.ca` | Family Directory Peel | same |
| `mississaugahaltonhealthline.ca` / `thehealthline.ca` | healthline (a genuinely different index) | Ontario Health |
| `211central.ca` | 211 Central (Findhelp) — WordPress `dataportal`, NOT CIOC | Findhelp Information Services |

**On the brief's hypothesis:** `peelfamilyconnect.cioc.ca` **is** a family/child subset, exactly as
anticipated — it is CDRCP's "Family Directory Peel". **The broader one is `peel.cioc.ca`.** I confirmed
this from the site's own navigation and from the CIPP record (`CDR0293`), which names all four databases.

### Interface — recovered CHARACTER-FOR-CHARACTER off the search form's HTML source
The form's `action` is **`bresults.asp`**, *not* the `results.asp` the brief expected, and *not*
`tresults.asp`. Reading the raw `<form>`/`<input>`/`<option>` tags rather than asking a model to summarise
the page is what recovered this; a summarising fetch drops it every time.

```
<form id="SearchForm" action="bresults.asp" method="get" name="Search">
  <input name="STerms">                       search terms
  <input type="radio" name="SType" value="A">  A = Keywords (default)
  <input type="radio" name="SType" value="O">  O = Organization Name(s)
  <input type="radio" name="SType" value="S">  S = Subjects
  <select name="CMType">  <option value="L" selected>Located in</option>
                          <option value="S">Serving</option>
  <select name="CMID">    <option value="1266">Brampton (City of)</option>
                          <option value="1265">Caledon (Town of)</option>
                          <option value="1267">Mississauga (City of)</option>
                          <option value="109" >Peel Region</option>
  <select name="PBID">    quick-lists (EarlyON 82, Employment Centres 59, Foodbanks 55, LINC 60,
                          Multicultural groups 63, Newcomer 61, Postpartum Mood Disorder 70,
                          Settlement Services 62)
  <input name="NUM">      record number, e.g. ACT0001
```
Also live: `bresults.asp?SubjID=<n>` (subject node) · `bresults.asp?GHID=<n>` (grouped taxonomy node,
used by `snipeel.ca`) · `browsebysubj.asp?Let=<A-Z>` (the subject index) · `browsebyorg.asp?Let=<A-Z>` ·
record pages at `/record/<NUM>` · `&PrintMd=on` for a print view.
**⚠ `browsebysubj.asp?Let=0-9` returns HTTP 500** — a real server-side bug, not a block. Letters A–Z work.
Each results page also exposes `window.cioc_results_count = N` in source — an exact machine-readable count.

## STEP B — THE CAP, MEASURED EMPIRICALLY. **THERE IS NO CAP ON THE CIOC INSTANCES.**

The brief warned never to assume 145 or 500 and to look for a round number that repeats across unrelated
queries. I ran that test properly and it came back negative:

| query on `peel.cioc.ca` | records returned |
|---|---|
| `STerms=` (empty), `CMType=S&CMID=109` (serving Peel Region) | **2884** |
| `STerms=and` (stopword → ignored), serving Peel Region | **2884** |
| `STerms=the` (stopword → ignored), serving Peel Region | **2884** |
| empty, `CMType=S&CMID=1267` (serving Mississauga) | **2007** |
| empty, `CMType=S&CMID=1266` (serving Brampton) | **1889** |
| empty, `CMType=S&CMID=1265` (serving Caledon) | **1451** |
| empty, `CMType=L&CMID=109` (**located in** Peel) | **2782** |
| `STerms=services`, serving Peel | 657 |
| `STerms=disability`, serving Peel | 371 |

2884 repeats — but only across three queries that are **the same query** (an empty search and two
stopwords that the engine discards). Every genuinely different query returns a different, non-round
number, and 657 already blows past 500. **2884 is the true size of the Peel-serving directory, not a
truncation.** Results are returned **unpaginated in one response** (~495 KB for 371 records), so there is
no pagination arithmetic to get wrong.

**No query in this pass hit a cap.** Nothing needed splitting by community or by narrower term.

**The lesson to record, because it is the inverse of Halton's:** three `snipeel.ca` nodes return exactly
**48** (Autism/PDD, Developmental Disabilities, Physical Disabilities), which is the classic cap
signature — and it is **not** a cap, because other queries on that same instance return 406/366/324/306.
Splitting the 48-nodes by community gives 41/41/40, 43/41/41, 46/45/46 — all below the node total, i.e.
genuine counts with heavy multi-community tagging. In Halton the repeating number WAS a cap; here it is
real. **Only the empirical test tells them apart. Never read a repeated round number as a cap without
running a query that should exceed it.**

`211central.ca`'s cap of **500** (25 pages × 20) stands as finder 02 measured it, and is a property of that
instance only.

## STEP C — ENUMERATION DRIVEN BY THE TAXONOMY (not by OR-matched keywords)

Per the brief, coverage was driven by taxonomy nodes; exact-phrase keyword search was used only to settle
named questions. I harvested the **full 927-node subject taxonomy** from `browsebysubj.asp?Let=A…Z`, then
queried **80 disability-relevant nodes** with `CMType=S&CMID=109`.

- Union across all 80 nodes: **536 distinct records serving Peel.**
- Union across the 44 *core* disability nodes: **307 distinct records**, of which **273** were not already
  in the Peel inventory or in finder 02's batch.
- Every node returned **fewer** records under the Peel filter than its directory-wide count (e.g.
  Developmental disabilities 69 of 72; Autism 54 of 60; Respite care 56 of 64) — which is the community
  filter working, and further evidence nothing truncates.

Node counts, Peel-serving (selection): Developmental disabilities 69 · Respite care 56 · Autism 54 ·
Disabilities 45 · Physical disabilities 45 · Crisis intervention 36 · Physiotherapy 34 · Residential care 32 ·
Supportive housing 29 · Assistive devices 29 · Caregiver relief 27 · Dual diagnosis 23 · Behaviour therapy 23 ·
Day programs 22 · Behavioural disorders 21 · Impaired hearing 21 · Speech therapy 21 · Transportation 21 ·
Occupational therapy 20 · Home care 18 · Homemaking 14 · Mobility aids 13 · In-home nursing 13 ·
Psychiatric care 14 · Disability benefits 12 · Legal services 12 · Learning disabilities 11 · Adult day
programs (PDN) 11 · Attendant care 10 · Deafness 10 · Trustees 9 · Speech disorders 9 · Dental services 9 ·
Crisis services (PDN) 8 · Caregiver support 8 · Strokes 6 · Vocational training 6 · Short term stay/Respite
(PDN) 6 · Blindness 5 · Impaired vision 5 · Cerebral palsy 5 · Vocational rehabilitation 5 · Legal aid 5 ·
Behavioural management consultation (PDN) 4 · Caregiver relief (PDN) 4 · Psychiatric crises 4 · Sign language
courses 3 · Day camps 3 · Nursing services (PDN) 3 · Legal clinics 3 · Down syndrome 2 · Multiple sclerosis 2 ·
Wheelchairs 2 · Accessible transportation 2 · Premature infants 2 · Sign language interpretation 2 ·
Psychiatric rehabilitation 2 · Building accessibility 2 · Muscular dystrophy 1 · Epilepsy 1 · Vision aids 1 ·
Legal guardians 1 · Public trustees 1 · Supportive housing (PDN) 1 · Dental Assessment 1 · Dental Cleaning 1.

### `snipeel.ca` GHID nodes worked (the disability-specific view)
`GHID=339` Funding/Assistance Programs **19** · `GHID=89` Respite **24** · `GHID=81` Deaf & Hard of Hearing
**16** · `GHID=84` Dual Diagnosis **17** · `GHID=364` FASD **3** · `GHID=95` Crisis Response/Support **4**.

### ⚠ MEASURED: THE DISABILITY-SPECIFIC DIRECTORY IS **NOT** A SUPERSET OF THE GENERAL ONE
`snipeel.ca`'s `GHID=81` "Deaf & Hard of Hearing" (16 records serving Peel) **does not contain the
Canadian Hearing Society / Canadian Hearing Services Mississauga Regional Office** (`MHL0162`) — which
`peel.cioc.ca`'s own `Deafness` subject node (SubjID 561) *does* carry, with a 23 Oct 2025 update date.
The single most substantial Deaf-serving agency in Peel is missing from the directory built specifically
to list Deaf-serving agencies. **Consequence for method: querying only the special-needs view under-recalls.
Both views must be driven.** This is the same class of failure as the measured Brain-Injury-Society-of-
Toronto miss, and it is the second time in this project a "specialist" surface has proved narrower than
the general one.

## STEP D — EXACT-PHRASE QUERIES (used only to settle named questions)

| exact query, `CMType=S&CMID=109` | result |
|---|---|
| `sedation dentistry` | **0** |
| `special needs dentistry` | **0** |
| `deafblind` | **0** |
| `deaf-blind` | **1** — Bob Rumball Canadian Centre of Excellence for the Deaf (North York) |
| `intervenor` | 2 — both are MCCSS/ODSP head-office records, no local provider |
| `muscular dystrophy` | 1 — Ontario March of Dimes, West Central Regional Office (no MD Canada chapter) |
| `ALS` | 2 — ALS Canada (Toronto, provincial) + a private home-care agency |
| `multiple sclerosis` | 7 — no MS Society chapter; March of Dimes West Central is the local body |
| `spinal cord` | 5 — Spinal Cord Injury Ontario (Toronto, provincial) + 4 private agencies |
| `adult protective service worker` | 1 — Associated Youth Services of Peel |
| `augmentative communication` | 0 |
| `integrated camp` | 2 — incl. Ontario Learning Development Foundation, Peel Summer Camps |
| `dental` | 59 — all LTC homes, retirement homes, private dentists/denturists, plus Healthy Smiles Ontario |

**→ SPECIALIZED / SEDATION DENTISTRY: SETTLED IN THE NEGATIVE.** Two exact-phrase queries return zero,
and the 59-record `dental` keyword set contains no specialized-needs or sedation practice. See absence
record 40 in the extract. **→ DEAFBLIND: SETTLED IN THE NEGATIVE** for a Peel-located service; see record 41.

## STEP E — CATEGORY COVERAGE FROM THE BRIEF'S CHECKLIST

| category | reached? | what it yielded |
|---|---|---|
| developmental-services agencies | YES | Karis Disability Services Peel · Community Living/BCCL/CWSDS (carried) · Options Mississauga · Opportunities Mississauga for 21 Plus |
| adult day programs | YES | Luso Canadian Charitable Society ($85/day) · Rosa's Centre ($80–100/day) · Indus Community Services (2 sites) · SNAPSO · Next Step to Active Living |
| supported independent living | YES | Karis · Mary Centre Peel Region Office SIL (`CWL1198`) · Mind Forward · Nucleus Independent Living |
| **respite providers AND respite REGISTRIES** | **YES — the registry exists** | **Peel Respite Services (`CDR0095`) — a Peel-wide, free respite registry/coordination service.** Plus Recreational Respite · Kerry's Place · GOALS · Rosa's Centre · Karis |
| behavioural services | YES | **Trillium Health Partners, Peel Behavioural Services** (`CDR0049`, free, ages 2+, ABA) · Kids Pathways Peel · Imagine Consultations |
| dual diagnosis | YES | GHID=84 (17) · EveryMind Peel Wraparound (2–18, DD + MH) · CWSDS (carried) |
| children's mental health | YES | **EveryMind Mental Health Services** — Peel's lead child/youth MH centre, free, to age 25 · WhereToStart.ca centralised intake |
| autism services | YES | Kerry's Place · Autism Ontario Peel Chapter · Autism Ontario Summer Support Worker Reimbursement Fund ($600) · Kids Pathways Peel · YIG · Shining Stars · Hope Autism |
| infant development | YES | **Infant and Child Development Services Peel** (`CDR0063`, 0–6, free) · Breaking the Cycle (FASD/prenatal substance exposure) |
| speech / OT / PT | YES | nodes 2016/2404/2015/1492/1491/1623 enumerated; overwhelmingly private clinics → out |
| ABI | YES | **Brain Injury Association of Peel & Halton** (`MHL0015`) — NEW, second ABI body · Mind Forward · Halton-Peel Community Aphasia Programs |
| deaf / hard of hearing | YES | Canadian Hearing Services Mississauga · Silent Voice Canada · Bob Rumball · E C Drury School · City of Mississauga Sign Language Interpreters. **13 of 16 GHID=81 records are private hearing-aid retailers → out** |
| blind / low vision | YES | **CNIB Halton/Peel Office** (`MHL0138`) — the only one |
| deafblind | YES | **VERIFIED ABSENCE** — see Step D |
| spinal cord | YES | no local body; Spinal Cord Injury Ontario is provincial |
| MS / ALS / muscular dystrophy chapters | YES | **VERIFIED ABSENCE of local chapters**; March of Dimes West Central Regional Office is the de facto local body |
| adult MH supportive housing | YES | CMHA Peel Dufferin (Recovery West, McEvenue Home Works, Supported Housing) · SHIP · Trillium Health Partners MH Services |
| **ACT teams** | YES | **Mississauga ACT Team** (`CMH0021`, THP) and **CMHA Peel Dufferin ACTT** — both new |
| crisis | YES | **SHIP Short Stay Crisis Support Program** (`CMH0034`, 8 beds × 2 sites) · CMHA 24/7 Crisis 905-278-9036 · EveryMind 24/7 · Peel Crisis Capacity Network (carried) |
| disability employment supports | PARTIAL | nodes 2239/2241/2242 enumerated → CNIB, March of Dimes, CMHA Vocational Support, YMCA. **CCS Caledon confirmed NOT disability-specific.** No dedicated Peel disability-employment agency surfaced |
| attendant care / homemaking / assisted living / supportive housing | YES | node sweep done; most hits are private home-care agencies and seniors residences → out. Real ones: Peel Cheshire ×2 · AbleLiving · Nucleus · VON Supports for Daily Living · March of Dimes Brampton Outreach |
| accessible / adapted recreation, integrated camps | YES | Cruisers Sports · Special Olympics Ontario (Brampton + Mississauga) · ParaSport Ontario · Ontario Track 3 · Freedom Reins therapeutic riding · Caledon Equestrian School · Ontario Learning Development Foundation Peel Summer Camps |
| legal / advocacy / guardianship / trustee | YES | nodes 2186/1745/1259/1257/1265/1256 enumerated. **The `Trustees` node is a false friend — it is school-board trustees.** Real: Office of the Public Guardian and Trustee (`CDR0181`) · the two legal clinics (carried) |
| family hubs / caregiver support / parent-to-parent | YES | **SNIP** · Peel Respite Services · DSAP · Opportunities Mississauga for 21 Plus · PAHA · BIAPH peer mentoring · Reconnect FAME Family and Caregiver Support · SMILE Canada |
| **specialized + sedation dentistry** | YES | **VERIFIED ABSENCE — settled by exact phrase, both directions** |

## STEP F — `community_info_211`: SETTLED

**Recommendation: EXTEND `loc_findhelp_211_central`'s `serves_municipalities`. Do NOT author a duplicate.**
Confirmed from the Peel directory's own record for it, `CDR0286`, **Last Full Update 09 Apr 2026**:
- Exact name: **Findhelp Information Services, 211 Central Ontario** (Alternate Name: "211 Toronto")
- Areas Served, verbatim: *"Durham Region ; **Peel Region - Some services provided for residents of Peel** ; Toronto (City of) ; York Region"*
- *"In partnership with United Way Greater Toronto, Information Durham (United Way Durham Region), **Peel Region** and York Region"*
- 2-1-1, **Mon–Sun 24 hours**; office Mon–Fri 8:30–4:30 · 416-397-4636 · toll free 1-877-330-3213 · **TTY 1-888-340-1001** · info@211Central.ca · 1 St Clair Ave W, Ste 1000, Toronto · ED Sue Wilkinson · Service Level "(70) Community Information"
- **⚠ Carry the caveat verbatim.** The source itself qualifies Peel with *"Some services provided for residents of Peel"* — it does not claim full Peel service. Extending the catchment without that qualifier would overstate the source.

**But 211 is not the whole answer for Peel, and the honest answer is more useful.** A second body holds the
same "(70) Community Information" classification and is *local* and *disability-specific*:
- **Community Information Partners Peel (CIPP)** (`CDR0293`, **Last Full Update 27 Jul 2026**) — a program
  of **Child Development Resource Connection Peel (CDRCP)**. Free. 905-890-9432 · **TTY 905-890-8089** ·
  info@cdrcp.com. Maintains the four directories named above.
- **Special Needs Information Peel (SNIP)** (`CDR0003`, **Last Full Update 11 Mar 2026**) — free telephone
  information service, Mon–Fri 9–5, 905-890-9432 (voice and TTY), infopeel.ca, 75 Watline Ave Ste 103,
  Mississauga. Description verbatim: *"a free information service in Peel Region with information on
  services related to Autism, Dual Diagnosis, Mental Health, Respite, Child Protection, Behavior Management,
  Infant Development and Special Needs for children, youth and adults."*

**So: a Peel family has a four-directory landscape, and the disability-specific information service is not
211 — it is SNIP.** Recommend shipping SNIP/CIPP as a Peel community-information row alongside the extended
211 Central row. See extract records 43 and 44.

## What this pass did NOT reach
- `peelchildcare.cioc.ca` and `peel-francais.cioc.ca` were identified but **not enumerated**. The French
  directory (159 serving Peel) is the live gap on verifier B's francophone axis.
- `mississaugahaltonhealthline.ca` was confirmed alive (HTTP 200) and used only for the two listings
  verifier B already had. **It was not swept.** In the Halton run this index held a provider the community
  index reported absent, so it deserves its own pass.
- The **273** unaccounted core-node records were triaged by name and subject; **~40** were fetched to record
  level for eligibility prose. The remaining tail is mostly private clinics, hearing-aid retailers,
  retirement residences and LTC homes — out by the standing rule — but it was **not** individually read.
- `211central.ca` itself was not re-swept; finder 02's `sa=area&sd=0` three-anchor method there stands.
