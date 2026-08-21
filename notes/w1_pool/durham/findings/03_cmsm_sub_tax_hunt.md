# Hunt record — Durham REGIONAL property-tax relief + regional water/sewer relief
Finder sub-agent (Opus), 2026-08-21. Status: IN PROGRESS (re-saved as work proceeds).

## Method notes
- Every fetch used `curl --compressed` with a real Chrome User-Agent; every 200 below was verified BY ITS BODY (quoted text read this session), never by status.

## Sources loaded
1. `https://www.durham.ca/regional-government/property-taxes/` — 200, 107,241 bytes, real body. LOADED-OK.
2. `https://www.durham.ca/living-here/my-property/water-billing/` — 200, 158,311 bytes, real body; all collapsed accordion panels present in raw HTML and read. LOADED-OK.
3. `https://www.durham.ca/sitemap.xml` — 200, 66,161 bytes, 2,407 `<loc>` URLs. Enumerated.
4. `https://www.durham.ca/regional-government/by-laws/by-law-listing/` — 200. JS-driven media-manager listing (Umbraco).
5. `https://www.durham.ca/regional-government/by-laws/most-requested-by-laws/` — 200, read in full.
6. `https://www.durham.ca/regional-government/property-taxes/understanding-your-property-tax-bill-resources/` — 200, read in full.
7. `https://www.durham.ca/media/2ivenl4i/2026-006-taxation-for-regional-general-purposes-2026.pdf` — 200, 542,397 bytes, 5 pages, extracted with pypdf. No relief/deferral clause.
8. `https://weblink.clarington.net/weblink/0/edoc/308819/FND-008-20.pdf` — 200, 160,402 bytes, 9 pages, extracted with pypdf. **The decisive document.**
9. `https://pub-durhamregion.escribemeetings.com/` — 200, 41,775 bytes. Durham's council/report repository (eScribe).

## Blocks and workarounds
- **Durham by-law listing is JS-only.** Worked around WITHOUT a browser: read the inline `loadData()` JS out of the page, recovered the endpoint `POST /umbraco/surface/DocumentManager/GetDocumentsByFilters`, the hidden `pagekey=39600` / `contentkey=715fdb09-…` / `settingskey=554f5512-…`, and the `__RequestVerificationToken`. Replayed it with curl. Confirmed live by a control query (`keyword=water` returns real by-laws; `keyword=elderly` returns "No results match your search.") — i.e. the empty results below are real, not a broken call.
- **e-Laws (ontario.ca/laws/statute/01m25) is now a React SPA.** `curl` returns a 19,556-byte shell with no statute text; `https://r.jina.ai/https://www.ontario.ca/laws/statute/01m25` → **403**; `ontario.ca/laws/api/...` → **502**; canlii.org → **403** (bot block). WebFetch also got only the shell. **Statute text NOT read first-party** — see the workaround under Findings (a Durham lower-tier treasurer's report quotes s.319's effect verbatim).
- **eScribe search is OR-matched and date-sorted, not relevance-ranked**, and its corpus starts ~2019. `searchText="reassessment deferral"` (quoted) → **TOTAL 0**; unquoted `reassessment deferral` → 116 hits, all recent CIP packages matching one word. Recovered its endpoint `POST /GetSearchData.asmx/GetSearchMeetingData` (DataTables server-side) from the inline `searchData()` JS. Not useful for locating a pre-2019 by-law.
- **Cludo site search** (`data-cludo-customer-id=10000003`) needs an API key not present in `/scripts/GOV/cludo-search.js`. Not used.

## Queries run against the Durham by-law media-manager API (title + number + description)
| keyword | result |
|---|---|
| `water` | real results (control — proves the endpoint works) |
| `senior` | real results, all "senior Regional staff" delegation by-laws — **no seniors' tax by-law** |
| `assessment` | 1 result: By-law 048-2017 Assessment Review Board Changes |
| `319` | 1 result: an expropriation by-law (number coincidence) |
| `365` | 1 result: a sanitary-sewage budget (dollar-figure coincidence) |
| `deferral` | **No results match your search.** |
| `relief` | **No results match your search.** |
| `elderly` | **No results match your search.** |
| `disability` | **No results match your search.** |
| `low income` | **No results match your search.** |

Category enumerations via the same API: `Taxation` (two category nodes, 39465 and 43520), `Finance` (39452), and the unfiltered listing (493 distinct by-law numbers on one page, numbers spanning 1979–2026). No deferral/relief by-law in any of them.

## Sitemap enumeration
`sitemap.xml` carries **813** `/media-manager/media-pages/bylaw/…` pages. Grepped the full slug set for `tax|relief|defer|elder|low-income|charit|rebate|vacan|assess|senior|disab`. Every tax-ish hit is a rate/ratio/levy/clawback by-law. **No by-law slug matching a low-income seniors / persons-with-disabilities tax deferral.**

## Web searches (all with "Ontario" appended per the brief)
1. `Durham Region Ontario "reassessment deferral program" by-law low-income seniors disabled property tax` — returned the two durham.ca pages we already had, plus Richmond Hill's and the province's PLT deferral (out of area).
2. `"Region of Durham" Ontario by-law "section 319" tax deferral low-income seniors persons with disabilities report` — **hit: Clarington staff report FND-008-20**, which settles the statute question.
