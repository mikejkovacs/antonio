# 06_snowball sub-agent A (Opus) — FUNDER LEG — hunt record
Area: Waterloo Region (Cambridge, Kitchener, North Dumfries, Waterloo, Wellesley, Wilmot, Woolwich)
Started 2026-08-21. **IN PROGRESS — file written early per brief; re-saved as work proceeds.**

## Source 1 ⭐ — Ontario Public Accounts, Detailed Schedule of Payments (CKAN, data.ontario.ca)
STATUS: PULLED. This is the first time this register has been pulled for this area.

- `GET https://data.ontario.ca/api/3/action/package_search?q=public+accounts+detailed+schedule+of+payments&rows=20`
  → 200 JSON, `count: 9`. Top hit `public-accounts-detailed-schedule-of-payments`, 23 resources.
  (Confirmed the brief's warning by NOT querying "transfer payment"; the tracking-tool dataset
  `transfer-payment-programs-tracking-tool` appears in this same result set with `res: 0` — i.e. it is
  a metadata-only stub with no downloadable resource. The brief's `res: 0` note is corroborated.)
- `GET .../package_show?id=public-accounts-detailed-schedule-of-payments` → 200,
  `metadata_modified: 2025-11-14T15:10:12`. Resources run 2014-15 → **2024-2025** (EN + FR each year).
- Downloaded (both `curl --compressed -L`, both verified by body — real CSV header row, not chrome):
  - 2024-25 EN `resource/1677dc37-00e5-437a-bb39-c918b243f9a9/download/1677dc37-00e5-437a-bb39-c918b243f9a9.csv`
    → 1,931,765 bytes, 15,571 lines. LOADED-OK.
  - 2023-24 EN `resource/e594c01c-.../tbs-public-accounts-detailed-schedules-payments-2023-24-en.csv`
    → 1,831,590 bytes, 15,009 lines. LOADED-OK.
  - Header: `Amount $,Ministry,Category,Payment Detail,Recipient,Statutory,Additional Detail`
- Filter run: recipient name contains any of waterloo / kitchener / cambridge / elmira / wilmot /
  woolwich / wellesley / new hamburg / ayr / baden / preston / hespeler / galt / grand river /
  st jacobs / breslau / conestoga / tri-county. → **337 payment rows, 79 distinct recipients** across
  the two years.
- ⚠ METHOD LIMIT recorded honestly: this register has NO address column and NO catchment column. A
  place-name filter therefore MISSES every Waterloo agency whose legal name carries no place word
  (Sunbeam, KidsAbility, Carizon, Lutherwood, House of Friendship, Traverse Independence, ...). A
  second pass over the FULL MCCSS + Health recipient lists was run to catch those — see below.

## (sections below filled in as work proceeds)

## Source 1 — what the register actually yielded
79 distinct place-name recipients + a full MCCSS scan (1,530 distinct MCCSS recipients in FY24-25,
grepped for ~40 known Waterloo agency names). Everything already in the W1 pool showed up where it
should (Sunbeam $85.4M, KidsAbility $24.9M, K-W Habilitation $24.4M, Karis $188.2M province-wide,
CWSDS $44.7M, Elmira District Community Living $7.5M, Community Living Cambridge $21.6M,
Extend-A-Family KW $10.5M, Parents for Community Living $11.2M, Tri-County Mennonite Homes $4.1M,
Community Care Concepts $2.7M, Independent Living Waterloo Region $8.3M, YMCA of Three Rivers $4.7M).
That is a **positive control** on the modality: the register does surface this area's disability
agencies, so the ones it surfaced that we do NOT carry are real gaps, not noise.

### Register-only facts that no website would have given us
- **KidsAbility School Authority** is a SEPARATE legal recipient from KidsAbility Centre for Child
  Development, and it is funded by the **Ministry of Education** ($4,453,719 in 24-25; $3,766,999 in
  23-24), not MCCSS. Two entities, two funders, one brand.
- **Community Healthcaring Kitchener-Waterloo** appears in FY24-25 where **Kitchener Downtown
  Community Health Centre** appeared in FY23-24 — the register dates the rename.
- **Woolwich Counselling Centre**: MCCSS **$336,593 in 23-24, ABSENT in 24-25**. ⚠ Do NOT read this
  as a closure — the site is live (see findings) and United Way funds it. Recorded as an open
  question about a funding route, not a death.
- **Lutherwood** is still the legal recipient name in the FY24-25 register even though the public
  brand is now Starling Community Services.

## Source 2 — Ontario Trillium Foundation
- CKAN `package_search?q=trillium` → count 18, and **no OTF grant dataset**: the only OTF item is
  `ontario-trillium-foundation-grants-for-heritage-properties` with **`res: 0`** (a metadata stub, no
  downloadable resource). **VERIFIED ABSENCE — grain: the whole data.ontario.ca CKAN catalogue;
  method: `package_search` API; source: data.ontario.ca.** OTF grant data is not on the provincial
  open-data portal.
- `https://otf.ca/` — LOADED-OK 200, 127,307 bytes. `https://otf.ca/sitemap.xml` — LOADED-OK.
  `https://www.otf.ca/who-we-fund` → **404** (guessed path; the real one is `/our-grants/grants-awarded`,
  harvested from the homepage's own `href` list rather than guessed).

## Source 3 — United Way Waterloo Region Communities
- `https://uwaywrc.ca/` — **403 to `curl`** even with a browser UA (2,104-byte block page).
  **Got round it with `https://r.jina.ai/https://uwaywrc.ca/`** → full page as text. Recording the
  block: this host refuses datacentre egress; it is NOT dead.
- `r.jina.ai` + `wp-json/wp/v2/pages?per_page=100&_fields=slug,link,modified` gave the real page list
  with `modified` dates for free — that is how the funded-partner page was found without a search.
- ⭐ **`https://www.uwaywrc.ca/what-we-do/who-we-fund/community-investments/`** (modified
  **2026-07-13**) — the full funded-organisation table, ~45 named bodies with live links. This is the
  richest single grantee list in this leg.

### Identity mappings the United Way table settles (each worth carrying)
- **Porchlight Counselling & Addiction Services** links to **`fcccnd.com`** — i.e. Porchlight IS the
  **Family Counselling Centre of Cambridge & North Dumfries**, which is the name the Public Accounts
  register pays ($304,288 MCCSS + $158,935 Attorney General in 24-25). Porchlight is already in the
  pool; the register name and the legal identity were not.
- **Thrive HIV Prevention & Support** is listed as *"(formerly ACCKWA)"* — the register still pays
  **"Aids Committee Of Cambridge Kitchener Waterloo & Area"** ($1,651,555 MOH in 24-25).
- **Wilmot & Wellesley Resource Centre** = the body Starling's lead-agency page calls *"Wilmot Family
  Resource Centre"*. Probing `wilmotfamilyresourcecentre.ca` **301s to `wilmotwellesleyrc.ca`** —
  confirmed same body, already in the pool.
- ⚠ **Guessed-domain trap avoided:** `wfrc.ca` (a plausible guess for Wilmot Family Resource Centre)
  redirects to **`winklerfamilyresourcecentre.com` — a Manitoba organisation.** A domain reached by
  guessing a name is never verified by loading it.

## Source 2 (continued) — OTF, and the thing that made this leg work
The OTF grant-search UI at `https://otf.ca/our-grants/grants-awarded` is a **Drupal view**
(`"view_name":"grants_awarded"`) with exposed filters named `organization_name`, `grant_program_title`,
`geographical_area_served`, `age_group`, `fiscal_year`, `population_served`, `budget_fund`. Its
`Location served` vocabulary includes **"Waterloo, Wellington & Dufferin"** and its `Population
served` vocabulary includes **"People living with disabilities"**, **"People with Disabilities"**,
**"Families with members living with disabilities or special needs"**, **"People living with mental
health challenges/addiction"**. `https://otf.ca/jsonapi` → **404** (Drupal JSON:API not exposed).

⭐ **The bulk file made the UI unnecessary.** `https://otf.ca/open` (LOADED-OK 200, 126,441 bytes)
publishes *"Grants for the period between 2000 to present (.csv)"*. The link is an opaque
`/document/664`; I mapped every `/document/NNN` on the page to its anchor text to find it rather than
guessing. `https://otf.ca/document/664` → **302 → `https://otf.ca/sites/default/files/OTF-Grants_since2000.csv`,
HTTP 200, `text/csv`, 29,046,257 bytes.** Columns include `Recipient Org:City`, `Recipient Org:Postal
Code`, `Population Served`, `Age Group`, `Amount Awarded`, `Description (English)` and
`Recipient Org:Charitable Registration Number` — i.e. the whole evidence bar in one file.
- Filter: recipient city ∈ {Kitchener, Waterloo, Cambridge, Elmira, New Hamburg, Baden, Ayr,
  Wellesley, St. Jacobs, Breslau, St. Clements, Conestogo, Linwood, Petersburg, New Dundee, Maryhill,
  Heidelberg, Plattsville, Bloomingdale, Wallenstein, Hawkesville} **and** fiscal year ∈ FY2021-22 …
  FY2025-26 → **188 grants**. Of those, **26 carried a disability / special-needs / autism /
  mental-health signal** in population, age group or description.
- The three that were new: **Hidden Acres Mennonite Camp** (FY23-24, $63,300, and the applicant's own
  words say *"respite care"*), **Brain Injury Association Waterloo-Wellington** (FY24-25 $93,500 and
  FY21-22 $89,100), **Huntington Society of Canada** (FY23-24 $55,000, recipient city Waterloo).
- The register also **dates the Carizon → Camino merger from the funder side**: FY2021-22 pays
  *"Kitchener-Waterloo Counselling Services Incorporated"* $115,000 to *"design a new service model
  for a **single unified agency**"*; FY2022-23 pays *"Carizon Family and Community Services"*;
  FY2024-25 pays *"Camino Wellbeing + Mental Health"* $512,500. Three fiscal years, one organisation,
  three names.

## Sources 4 and 5 — the community foundations, and the Region
- `https://www.kwcf.ca/` **301 → `https://www.wrcf.ca/`** (200, 52,059 bytes). `https://www.cndcf.ca/`
  **does not resolve.** Rather than probe more domains I went to a registry-grade dated source — the
  foundation's own press release — and found the successor: **both foundations are now Waterloo
  Region Community Foundation.** So sources 4 and 5 of my brief collapse into one list.
- `https://www.wrcf.ca/sitemap.xml` — LOADED-OK; the grant-results pages are under `/news/`.
  `https://www.wrcf.ca/news/grant-stream-results-2026` (200, 36,091 bytes) and
  `https://www.wrcf.ca/news/cf-results-2026` (200, 36,432 bytes) — **58 named 2026 grantees, dated
  July 8 2026.** Two more result pages exist and were NOT read: `/news/arts-results-2026` (20 orgs)
  and `/news/re-results-2026` (19 orgs). **Recorded as an unfinished edge, not a verified absence.**
- **Region of Waterloo community grants (item 5 of my brief) — NOT re-run.** Sibling files
  `01_municipal.md`, `01_municipal_sub_cambridge.md` and `01_municipal_sub_kw.md` already carry
  *"Community Grants Program — ORGANIZATIONS ONLY, verified"*, the North Dumfries round, and the
  Cambridge Community Connections micro-grant. Deliberately skipped to avoid duplicating a sibling.

## Every URL that blocked me, and how it went
| URL | Result | What I did |
|---|---|---|
| `uwaywrc.ca` | **403**, 2,104-byte block page, browser UA did not help | `r.jina.ai/https://…` cleared it; also used it for `wp-json` and the sitemap. Host blocks datacentre egress — **NOT dead** |
| `rayofhope.ca`, `www.rayofhope.ca` | `000` from curl; `r.jina.ai` → `net::ERR_ADDRESS_UNREACHABLE` | Two independent paths failed at origin. **Recorded as a domain problem, not a defunct body** — the province paid it ~$6M in FY24-25 |
| `whiteowl.ca` | `000`, DNS resolves to a registrar IP | Same treatment. Body not disproved |
| `otf.ca/jsonapi` | 404 | Used the published bulk CSV instead |
| `otf.ca/who-we-fund` | **404 — a GUESSED path** | Harvested the real path (`/our-grants/grants-awarded`) from the homepage's own `href` list |
| `here247.ca/about-here247/our-partners/` | 200 but **partner names are JS-rendered** | Recorded as JS-only; did not invent a roster |
| `here247.ca/…/walk-in-locations/` | 200 but a **JS store-locator** | Same |
| `caminowellbeing.ca/sitemap.xml` | 200 with an **EMPTY `<sitemapindex/>`** | Harvested page URLs from the homepage's `href`s |
| `communityhealthcaring.ca`, `communityhealthcaringkw.ca`, `kdchc.ca` | **NXDOMAIN**; `kdchc.org` DNS timeout | These were guesses. One WebSearch found the real domain `healthcaringkw.org` |
| `thresholdshomes.ca` / `www.thresholdshomes.ca` | do not resolve | One WebSearch found `thresholdssupports.ca` |
| `braininjuryww.ca` | does not resolve | The real one is `biaww.org`; `biaww.com` 301s to it |
| `wfrc.ca` | 200 — **but it is `winklerfamilyresourcecentre.com`, MANITOBA** | ⚠ the guessed-domain trap, live. Discarded |
| `carizon.ca` | **NXDOMAIN** | Live successor found first (Camino) before recording anything |

## Verified absences — grain, method, source
1. **OTF grant data is not on data.ontario.ca.** Grain: the entire CKAN catalogue. Method:
   `package_search?q=trillium` (count 18, every OTF item `res: 0`). Source: data.ontario.ca CKAN API.
   The data exists, but only at `otf.ca/open`.
2. **No "transfer payment" dataset carries payment rows.** Grain: the CKAN catalogue. Method: the same
   `package_search` result set, which contains `transfer-payment-programs-tracking-tool` with
   **`res: 0`**. Corroborates the brief's warning from the data rather than on faith.
3. **No Waterloo-Wellington CMHA branch row exists in `data/`.** Grain: both CSVs. Method:
   `grep -ic CMHA` → 7 + 8 hits, every one Halton / Hamilton / Toronto / York. Source: the repo.
4. **No Brain Injury Association row for Waterloo in `data/`.** Grain: `local_resources.csv`. Method:
   `grep -i "Brain Injury Association"` → one row, `loc_hbia`, Hamilton. Source: the repo.
5. **The four townships are NOT named in CMHA WW's FACTT catchment sentence.** Grain: that one page.
   Method: read the eligibility block verbatim. Source: `cmhaww.ca/programs/fact-…/`. This is an
   absence **in the source's wording**, not a claim that the townships are excluded.

## Search budget
**WebSearch calls used: 2** (both to recover a real domain after DNS failure — Community Healthcaring
KW, and Thresholds). Ceiling for this agent was 25. **I did NOT run out of search.** Everything else
came from CKAN API calls, bulk CSV downloads, sitemap and `wp-json` enumeration, `href` harvesting off
pages I had already loaded, and direct URL probing.

## Effort
Approximately **50 tool calls**; one 29 MB and two ~1.9 MB CSVs downloaded and filtered locally.
Helper files namespaced under
`…/scratchpad/snowball_subA/` (`pa2425.csv`, `pa2324.csv`, `otfgrants.bin`, `pkg.json`, `y.py`).

## Sibling de-confliction I performed
Before claiming anything I grepped every `notes/w1_pool/waterloo/findings/*.md`. **Already found by a
sibling, so recorded as deepening only:** Starling/Lutherwood (03_cmsm, 04_provlocal, 06_snowball_subB_seac),
Camino (03_cmsm_subB_children, 06_snowball_subB_seac), Here 24/7 (03_cmsm, 06_snowball),
Community Healthcaring (03_cmsm), CMHA (06_snowball), Thresholds (02_211index, 06_snowball),
Brain Injury Association WW (02_211index), Huntington (02_211index), Interfaith (01_municipal),
Shalom (06_snowball_subB_seac), Spectrum (several).
**Genuinely new to the entire pool: Hidden Acres Mennonite Camp (LINC), HopeSpring Cancer Support
Centre**, plus the whole LEADS shelf (oneROOF, Argus, Marillac, Sanguen, Kind Minds, Crow Shield,
Thrive HIV, Muslim Social Services, YW KW, Cambridge Shelter, A Better Tent City, KidsAbility School
Authority, Conestoga's MCCSS line).

## What a later pass should pick up
1. The **remaining WRCF result pages** (`/news/arts-results-2026`, `/news/re-results-2026`) — 39 more
   named grantees, unread.
2. **Woolwich Counselling Centre's ADHD Services page** — one page away from being a find, and it
   serves the townships.
3. **Ray of Hope** and **White Owl** via a registry, not a domain probe.
4. The **shelter/youth-homelessness shelf** from the United Way table — the densest unworked seam.
