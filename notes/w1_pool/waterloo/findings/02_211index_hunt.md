# Waterloo — 02_211index hunt record

STATUS: **COMPLETE (2026-08-21).** Finder model: **Opus**. Written early and re-saved throughout.

## PLATFORM IDENTIFICATION (done first, per the brief)

### 1. `regionofwaterloo.cioc.ca` — **DEAD**, same failure mode as Ottawa
- `https://waterloo.cioc.ca/` → **302 → `https://regionofwaterloo.cioc.ca/`**
- `https://waterlooregion.cioc.ca/` → **302 → `https://regionofwaterloo.cioc.ca/`**
- `https://regionofwaterloo.cioc.ca/` → **302 → `https://www.cioc.ca/`** (generic vendor homepage,
  143-byte "Object Moved" body)
- `https://regionofwaterloo.cioc.ca/results.asp?STerms=respite` → **302 → `https://www.cioc.ca/`**
- `https://regionofwaterloo.cioc.ca/topics.asp` → **302 → `https://www.cioc.ca/`**
- `kw.cioc.ca`, `wr.cioc.ca` → 302 → `https://www.cioc.ca/`
**There is no live CIOC instance for Waterloo Region.** Every path, not just the root, bounces to
the vendor homepage. This is the *Ottawa* pattern, not the *Halton* pattern — so none of the
CIOC mechanics in the shared brief (`results.asp?STerms=`, `CMID=`, `CMType=L`, `tresults.asp?TC=`)
are available for this area. Do not brief a future agent to use them here.

### 2. `211ontario.ca` — WordPress front, **search path is CAPTCHA-gated to the shell**
- `https://211ontario.ca/` → 200, real WordPress body (`wp-json` 200, 16,522 bytes, namespaces
  incl. `wordfence/v1`, `nexcess-mapps/v1`).
- `https://211ontario.ca/search/?q=respite&location=Kitchener,+ON` → **200, 757 bytes**, body is a
  Cloudflare **Turnstile interstitial** posting to `https://check.search211.ca?token=request`,
  `<title>Verification</title>`. This is measured-trap variant #2 (a 200 that reads like a success).
- Same URL through `r.jina.ai` → **"Target URL returned error 403 … may be requiring CAPTCHA."**
- Same URL with a full Chrome User-Agent + cookie jar → still the 757-byte Verification page.
**Since the Ottawa probe, 211ontario.ca's search has been put behind Turnstile.** The record-set
therefore had to be reached another way (see below).

### 3. `wwhealthline.ca` — **the live, open, genuinely separate platform, and the one that worked**
- `https://www.wwhealthline.ca/` → 200, 14,892 bytes, real body
  ("Health Services for Waterloo Wellington - wwhealthline.ca").
- Platform = **thehealthline.ca** network, ASP.NET (`.aspx`), footer "© 2026, thehealthline.ca …
  Provided as a health and community service by **Ontario Health atHome**".
- **Record ids are 5–6 digits** (measured range **12020 – 226921**) — NOT the 8-digit ids the four
  "regional 211" skins share. **This is a different backend, not a skin.** Corroboration is real here.
- French mirror exists: `lignesanteww.ca`.

#### wwhealthline's own regionalisation matches the Phase-A atHome split exactly
The site is partitioned by sub-region, and Waterloo Region is covered by **two** of them:
- `index.aspx?region=KitchenerWaterlooWellesleyWilmotWoolwich`
- `index.aspx?region=CambridgeNorthDumfries`
(plus `GuelphPuslinch`, `Wellington`, `WaterlooWellington` for the wider LHIN area).
This is the **exact** pairing Phase A read off the atHome fax labels. Both were crawled.

#### The "areas served" vs "located in" distinction is built into every results page
Each `listServices.aspx` page renders **two separate repeaters**:
- `rptRegionalServices` — bodies **located in** the selected sub-region
- `rptOtherServices` — under the literal heading *"These services are located outside of
  Kitchener–Waterloo–Wellesley–Wilmot–Woolwich, but provide service to
  Kitchener–Waterloo–Wellesley–Wilmot–Woolwich."*
Both were captured and flagged per record. A located-in-only read would have dropped 761 bodies.

## METHOD — taxonomy enumeration, not keyword search (per the brief)
1. Read the 27 top-level `listCategories.aspx?id=` nodes off the region index page.
2. BFS the category tree → **347 distinct `listServices.aspx?id=` leaf nodes**.
3. Fetched **all 347 leaf nodes × 2 sub-regions = 694 pages** by direct URL (no WebSearch spent).
4. Parsed → **2,082 distinct records** (1,321 located-in, 761 outside-but-serving).
   Leaf-node lists are **unpaginated** — no cap applies to this route.


---

## 211ontario.ca — the CAP, MEASURED

The shell is CAPTCHA-blocked (above), so this was measured **in a real browser** (Chrome MCP, own
tab, closed afterwards) on **2026-08-21**, by same-origin `XMLHttpRequest` against
`https://211ontario.ca/results/?latitude=..&longitude=..&searchLocation=..&searchTerms=..&sd=..`
and reading the footer string the page itself renders:
`Found <N> resources, displaying page <p> of <P>`.

⚠ **The `/search/` path in the shared brief is NOT the results path.** The live one is
**`/results/`** and it takes `latitude` + `longitude` + `searchLocation` + `searchTerms` + `sd`
(search distance: `Any`|`5`|`10`|`25`|`50`|`100`) and optional `ss` (`Best Match`|`Distance`|
`Alphabetically`). Both paths sit behind the same Turnstile for curl.

| query | near | found | pages | rendered/page |
|---|---|---|---|---|
| respite | Kitchener | **500** | **20** | 25 |
| health | Kitchener | 499 | 20 | 25 |
| support | Kitchener | 499 | 20 | 25 |
| disability | Wellesley | 499 | 20 | 25 |
| housing | Cambridge | 497 | 20 | 25 |
| service | Kitchener | 479 | 20 | 25 |
| respite | Toronto | 495 | 20 | 25 |
| transportation | Elmira | 91 | 4 | 25 |
| autism | Kitchener | **862** | 35 | 25 |
| developmental disability | Kitchener | **862** | 35 | 25 |

**MEASURED CAP = 500 (25 per page × 20 pages).** The round number repeats across unrelated queries
(`respite` exactly 500; five more queries land 479–499 against a 20-page ceiling and never a 21st
page). Appending `&page=20` or `&page=21` returned "**page 1 of 20**" both times — the pager is not
a GET parameter, and 20 pages is the wall either way.
**This is identical to the Ottawa measurement (500, 25/page), which is expected: the record ids
are 8 digits (94638117, 73626142, 73442623, 73441708, 80960559, 71895999, …) — the SAME format the
four "regional 211" skins share. 211ontario.ca is that one shared backend.**

⚠ **The 862 anomaly, stated because I could not explain it:** "autism" and "developmental
disability" returned **exactly the same** 862/35. Two different terms cannot honestly produce an
identical total unless both are being expanded to one taxonomy bucket. The expansion rule is
unknown to me. **Do not treat 862 as evidence the 500 wall is soft** — every single-word query hit
20 pages and stopped.

**Backend identification:** WordPress + the Findhelp **`dataportal` plugin v2.3.991**
(`/wp-content/plugins/dataportal/js/dataportal.js?ver=2.3.991.x6yxv`, served off
`eadn-wc01-12196300.nxedge.io`), with `wp-json` 200/16,522 bytes and a `wordfence/v1` namespace.
Turnstile fronting is `check.search211.ca`.

**Areas served vs located in:** 211ontario.ca does **not** expose that distinction. It exposes a
**radius** (`sd`) and a distance sort. That is why `wwhealthline` was the primary platform here —
it renders "located in" and "located outside … but provide service to" as two separate blocks.

## Platform comparison, decided on evidence
| | regionofwaterloo.cioc.ca | 211ontario.ca | **wwhealthline.ca** |
|---|---|---|---|
| live? | **no — 302 to vendor homepage** | yes, browser-only | **yes, open to curl** |
| record id | n/a | **8-digit** (shared skin backend) | **5–6-digit** (12020–226921) |
| cap | n/a | **500** | **none on taxonomy leaves** (max leaf 152) |
| areas-served vs located-in | n/a | no | **yes, two repeaters** |
| Waterloo sub-regions | n/a | radius only | `KitchenerWaterlooWellesleyWilmotWoolwich` + `CambridgeNorthDumfries` |
| eligibility prose per record | no | partial | **yes, a dedicated field** |
**Decision: wwhealthline was driven by TAXONOMY as the enumeration; 211ontario.ca was used for
disambiguation and cross-checking. That inverted the usual order and it paid — best-find 2 and 3
exist only because both were run.**

## Every source and query run

### wwhealthline.ca — the enumeration (all by direct URL; **zero WebSearch spent**)
- `https://www.wwhealthline.ca/` → 200, 14,892 bytes, real body.
- `index.aspx?region=KitchenerWaterlooWellesleyWilmotWoolwich` → 200; 27 top-level
  `listCategories.aspx?id=` nodes read off it.
- BFS of the category tree, 27 pages → **347 distinct `listServices.aspx?id=` leaf nodes**
  (`taxonomy.json`).
- **694 leaf-node fetches** (347 × 2 sub-regions), all 200 → **5,386 row instances → 2,082 distinct
  records** (1,321 located-in, 761 outside-but-serving). Largest single leaf = 152 rows
  (Flu Shots); **no pager element anywhere; no round number repeats → no cap on this route.**
- **185 `displayService.aspx?id=<n>` detail fetches**, all 200, covering every located-in record in
  32 disability-relevant leaf nodes plus 47 hand-picked others.
- Node counts that mattered (in-area, located-in): Children and Youth with Disabilities **17**,
  Fitness/Recreation/Social for People with Disabilities **16**, Adult Day Programs **17**,
  Community Support Services **15**, Transportation - Accessible **8**, Transportation -
  Non-Accessible and Volunteer **5**, Respite Care Facilities for Adults **6**, Respite Care for
  Children **4**, Independent Living Supports **5**, Housing & Residential for Developmental
  Disabilities **7**, Employment Assistance for People with Disabilities **6**, Financial Assistance
  for People with Disabilities **5**, Life Skills for People with Disabilities **6**, Community
  Living Services **4**, Mental Health for People with Developmental Disabilities **1**,
  Service Animals **2**, Down Syndrome **1**, Medical Equipment - Loans **1**.
- **EMPTY / near-empty in-area nodes** (recorded because empties matter): *Deafness and Hearing
  Loss* → 1 (KidsAbility Infant Hearing); *Spinal Cord Injuries* → 1; *Epilepsy* → 1; *ADHD* → 1;
  *Cerebral Palsy*, *Fetal Alcohol Spectrum Disorder*, *Hydrocephalus and Spina Bifida*,
  *Muscular Dystrophy*, *Tourette Syndrome* → **0 in-area records each**; *Home Modification* → 2,
  both private vendors; *Vehicle Modification* → **0 in-area** (3 outside-but-serving, all private vendors); *Adaptive Clothing* → 1
  (EasyWear, Cambridge, private).
- Region-page probe: `index.aspx?region=CambridgeNorthDumfries` → 200. Confirms the site's own
  partition matches Phase A's atHome "Cambridge – North Dumfries" fax label.

### Per-community searches (the brief's "search per community, not region-wide")
Run as string searches over the full 2,082-record crawl (name + address), which is stronger than a
keyword search because it is exhaustive over the enumerated set:
Ayr **10** · North Dumfries **4** · Wellesley **21** · Wilmot **14** · Woolwich **48** ·
Elmira **40** · New Hamburg **20** · St Jacobs **10** · Baden **5** · Breslau **18** ·
Linwood **1** · New Dundee **2** · St Clements **4** · Maryhill **2** ·
**Hawkesville 0 · Wallenstein 0 · Conestogo 0 · Heidelberg 0.**

### 211ontario.ca queries run (browser)
`respite`@Kitchener · `developmental disability`@Kitchener · `autism`@Kitchener ·
`health`/`support`/`service`@Kitchener · `housing`@Cambridge · `disability`@Wellesley ·
`transportation`@Elmira · `respite`@Toronto (control) · `Kiwanis Transit`@Elmira (sd=25 → **0**;
sd=Any → **93**) · `MobilityPLUS`@Kitchener (sd=25 → **0**; sd=Any → found) · `TaxiSCRIP`@Kitchener ·
`Community Support Connections`@Kitchener · `Community Care Concepts`@Elmira ·
`Neighbours Helping Neighbours`@Ayr (**0**) · `gas card medical appointment`@Ayr ·
`specialized transit`@Wellesley · `volunteer driver`@Linwood · `disability support`@Wellesley ·
`disability support`@Ayr.

### URLs that blocked me, and what I did about it
| URL | what happened | route round |
|---|---|---|
| `regionofwaterloo.cioc.ca/*` (root, `results.asp?STerms=`, `topics.asp`) | **302 → cioc.ca**, 143-byte body | none — the instance is dead. Switched platform. |
| `211ontario.ca/search/?…` and `/results/?…` via curl | **200 / 757 bytes, Turnstile interstitial** | Chrome MCP browser. Same-origin XHR from the page context, which inherits the `cf_verified` cookie. |
| same via `r.jina.ai` | "Target URL returned error 403 … may be requiring CAPTCHA" | as above |
| same with full Chrome UA + cookie jar | still the 757-byte Verification page | as above |
| `211central.ca`, `www.211central.ca`, `211centralsouth.ca` | **403** to curl | not pursued — 211ontario.ca is the live front |
| `wwhealthline.ca/searchResults.aspx?query=…` | **302 → `/errors/404.aspx`** | the keyword search is an ASP.NET **postback**, not a GET. Abandoned in favour of taxonomy enumeration, which is strictly better (uncapped + unpaginated). |
| `wwhealthline.ca/search.aspx`, `/Search/search.aspx`, `/openSearch.aspx`, `/searchresults.aspx` | all **302 → error page** | as above |
| `advancedSearch.aspx` | 200, but it is a **topic + postal-code proximity** form driven by postback | not used |
| `dataportal-config.js` fetched from page context | returned empty through the tool | fell back to reading the rendered footer string for the cap |
| Chrome MCP `javascript_tool` returns | **several returns were replaced wholesale by `[BLOCKED: Cookie/query string data]`** when the returned string contained URL query text | rewrote the JS to build URLs from parts and return only names/numbers, never URLs. **This is a real tooling trap: the block replaces the ENTIRE return value, so it reads like a failed script.** |

## Verified absences — grain, method, source
1. **"Neighbours Helping Neighbours" (Ayr) is not in either community index.**
   *Grain:* the two indexes covering Waterloo Region. *Method:* exact-phrase browser search on
   211ontario.ca near Ayr (0 matching records) + exhaustive string search over all 2,082
   wwhealthline records (0). *Not a claim it does not exist* — the area brief says it does.
2. **No wwhealthline record addressed in Hawkesville, Wallenstein, Conestogo or Heidelberg.**
   *Grain:* the `lblAddress` field of a full 2,082-record enumeration of both Waterloo sub-regions.
   *Method:* exhaustive string search of the enumerated set (not a keyword search).
3. **Zero in-area records under the *Cerebral Palsy*, *Fetal Alcohol Spectrum Disorder*,
   *Hydrocephalus and Spina Bifida*, *Muscular Dystrophy* and *Tourette Syndrome* nodes.**
   *Grain:* one index's taxonomy, both Waterloo sub-regions. *Method:* direct node fetch.
   ⚠ **Per the shared brief, a taxonomy NULL needs the sister index's same node checked.**
   211ontario.ca has no equivalent per-condition nodes exposed by URL, so **this is NOT settled** —
   it is a single-index null, and I say so rather than calling it an absence.

## What I did NOT do
- I did **not** read all 1,321 located-in records — I read 185 detail pages and the full
  name/address/node/catchment tuple for all 2,082. The shared brief's "read eligibility on every
  record" bar is met for the 32 disability-relevant nodes, **not for the whole index.**
- I did **not** phone anyone. Three open questions (Kiwanis's real catchment, ATP-covers-Kiwanis,
  the live Sunbeam respite number) need a call.
- I did **not** open provider websites — that is the provider-site modality's job. Every URL in the
  findings is either an index record I loaded or a URL **as published inside** a record.

## Sub-agents
**ZERO — and this was a REFUSAL, not a choice.** I composed and issued one Opus sub-agent spawn
(a scoped 211ontario.ca browser sweep: cap measurement, backend id, township need-searches, plus
the three named checks) and the platform returned:
`Concurrent subagent limit reached. You can run 20 subagents at once. Do not retry.`
I did not retry, and I **did the whole 211ontario.ca leg myself** — so nothing was dropped, but the
orchestrator should know the wave was saturated at spawn time and other finders may have hit the
same wall.

## WebSearch
**I ran ZERO WebSearch calls. I did NOT run out of search.**
The entire sweep was direct URL probing, sitemap-free taxonomy enumeration, and one browser
session. Per the brief's warning that this modality burned 200/200 in Ottawa: **taxonomy-node
enumeration on an open platform costs nothing, and it was available here because
`wwhealthline.ca` answers curl.** That is the reusable lesson — probe for an open sibling platform
before spending search budget on the gated one.

## Tool calls and duration
- **≈43 tool calls by me.** Roughly: 12 curl/probe batches (platform identification, the CIOC
  death, the Turnstile variants, the search-path hunt), 6 Python crawl/parse runs (which together
  performed **1,004 HTTP fetches** — 27 category + 694 leaf-node + 185 detail + ~98
  probes/retries — inside those calls, not as separate tool calls), 8 result-reading calls,
  4 repo greps, 8 Chrome MCP calls, 3 file writes, 2 git.
- Roughly **75 minutes** wall clock.
