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
3. `Ontario 2026 province-wide property assessment update MPAC reassessment postponed 2016 values` — confirmed the postponement chain; pointed at MPAC's own notice. Did NOT yield a first-party 2026 statement.
4. `Durham Region Ontario "By-law" deferral "low income seniors" "low income persons with disabilities" Municipal Act 319 regional by-law number 2003` — **EMPTY for the by-law number.** Returned only the two durham.ca pages already held, plus out-of-area namesakes (Richmond Hill, Sudbury, Ottawa water deferral, the provincial PLT deferral).

Search budget used: **4 WebSearch queries** of the ~12 allotted. **I did NOT run out of search.**

## eScribe (Durham's council/report repository) — recovered and queried
Endpoint `POST https://pub-durhamregion.escribemeetings.com/GetSearchData.asmx/GetSearchMeetingData` (DataTables server-side), recovered from the inline `searchData()` JS on the eScribe landing page. Queries run: `"reassessment deferral"` (quoted, **TOTAL 0**), `reassessment deferral` (116, all one-word matches in recent Council Information Packages), `tax relief low-income seniors disabilities` (552), `section 319 Municipal Act` (780), `deferral of tax increases` (574). **All useless** — the engine is OR-matched and date-sorted, not relevance-ranked, and its corpus starts ~2019. Report #2026-F-13 and #2026-COW-29 surfaced but only as one-word matches. Abandoned this route rather than burn calls paging a date-sorted OR list.

## Sources loaded (continued)
10. `https://www.ontario.ca/laws/statute/01m25` — 200 but **shell only** (SPA). See Blocks.
11. `https://mpac.ca/en/News/Generic/NoAssessmentUpdateyear` — 200, 18,655 bytes, read in full. Dated **March 25, 2021**, about the **2022** tax year.
12. `https://www.pickering.ca/property-roads-safety/property-taxes/tax-deferrals-grants-and-rebates/` — 200, 106,585 bytes. **The best single operational source in the whole sweep** — s.319 citation, the "5% or $100 whichever is greater" mechanic, the lien-on-sale rule, and the 2026 local grant amount ($620, due Aug 19).
13. `https://www.oshawa.ca/living-here/property-taxes/tax-rebates-and-reductions/` — 200, 23,558 bytes, read in full.
14. `https://www.whitby.ca/services-and-payments/property-taxes/tax-rebate-and-relief-programs/` — 200, 104,312 bytes.
15. `https://www.whitby.ca/.../low-income-seniors/` — 200, 110,945 bytes. **Carries the dormancy sentence.**
16. `https://www.whitby.ca/.../low-income-homeowner-with-disabilities/` — 200, 109,826 bytes. **Does NOT carry the dormancy sentence** — Whitby contradicts itself between its own two pages.
17. `https://www.scugog.ca/home-property-roads/property-taxes/tax-incentive-and-rebate-programs/` — 200, 17,077 bytes, read in full ($375 grant, Aug 31).
18. `https://www.townshipofbrock.ca/resident-services/property-taxes/tax-rebates-and-reductions/` — 200, 79,852 bytes, read in full (**seniors/GIS only — no disability arm**).
19. `https://www.uxbridge.ca/living-here/property-taxes/tax-rebates` — 200, 20,839 bytes. Body carries **only** the charity rebate.
20. `https://ajax.ca/life-in-ajax/town-services/property-tax-services/` — 200, 195,290 bytes. Raw-HTML grep for `deferral|ODSP|Guaranteed Income Supplement|low.income|disabilit` → **zero hits**.
21. `https://ajax.ca/life-in-ajax/town-services/aging-well-in-ajax/senior-financial-assistance-benefits/` — 200, 145,825 bytes. Same grep → **zero hits**.
22. `https://www.clarington.net/homes-and-property/property-taxes-and-assessments/` — 200, 120,792 bytes. Read, then raw-HTML grepped in full — no low-income/ODSP/deferral terms anywhere in the bytes.
22b. `https://ajax.ca/az-services-sitemap.xml` — 200, 8,579 bytes, enumerated. No residential tax-relief service.
23. `https://www.durham.ca/media-manager/media-pages/bylaw/water-by-law-15/` — 200. By-law **089-2003**, adopted 12/17/2003, office consolidation **January 2026**.
24. `https://www.durham.ca/media/cdqbpy4f/water-and-sewer-system-office-consolidation-by-law-89-2003-january-2026.pdf` — 200, 609,722 bytes, **44 pages / 81,547 chars extracted with pypdf and keyword-scanned in full.**
25. `https://www.durham.ca/media/hwkk2xoi/leakdetectionbrochurerevised.pdf` — 200, 2,047,030 bytes, 2 pages, extracted and read.
26. Sitemaps enumerated for all eight lower tiers: whitby.ca (203,540 B), clarington.net (188,326 B), townshipofbrock.ca (76,278 B), scugog.ca (20,041 B), oshawa.ca (18,010 B), pickering.ca (162,368 B), uxbridge.ca + ajax.ca (both sitemap **indexes** — followed to `/sitemap-xml/pages` and `/page-sitemap.xml` respectively).

## Verified absences — each with grain, method and source
1. **No low-income seniors / persons-with-disabilities tax deferral or relief BY-LAW in Durham Region's published by-law corpus.**
   - *Grain:* Durham's own published by-law library — 813 by-law pages enumerated from `sitemap.xml`, plus the library's search API over title + number + description.
   - *Method:* sitemap slug enumeration + 15 API keyword queries + 3 category enumerations, with a live control query proving the endpoint works.
   - *Caveat, stated plainly:* this is an absence **on the Region's website**, NOT an absence of the by-law. A s.319 programme requires one. Durham's digitised library skews 2014-2026; this by-law almost certainly predates it. **Do not record "no by-law exists."**
2. **No low-income, seniors' or disability concession, and no leak-forgiveness credit, in Durham's Water By-law 089-2003.**
   - *Grain:* the full consolidated by-law text as of January 2026 — the governing instrument for regional water rates and charges.
   - *Method:* full-text extraction of all 44 pages with pypdf, then keyword scan. Zero hits for `relief`, `senior`, `disab`, `low income`, `low-income`, `hardship`, `forgive`, `payment arrangement`.
   - *Counter-evidence found:* s.26(3) charges the customer for leaked water rather than forgiving it.
   - *Universal-service test (per the brief):* this is a **universal service, not an absence** — payment arrangements are open to every customer. The finding is "no programme keyed to disability", not "no help available".
3. **No disability arm in the Township of Brock's low-income property tax grant.**
   - *Grain:* Brock's own "Tax Rebates and Reductions" page, read in full.
   - *Method:* browser-equivalent curl, full body read; the page offers a "Low-Income Seniors Rebate" gated on GIS and age 65 only. No ODSP pathway anywhere on it.
4. **No low-income / disability property-tax grant on Uxbridge's or Ajax's tax pages.**
   - *Grain:* Uxbridge's "Tax Rebates" page (charity rebate only) and Ajax's "Property Tax Services" page + its "Senior Financial Assistance & Benefits" page.
   - *Method:* raw-HTML keyword grep (not just rendered text) for `deferral|ODSP|Guaranteed Income Supplement|low.income|disabilit` → zero hits on all three.
   - *Ajax caveat CLOSED:* swept `https://ajax.ca/az-services-sitemap.xml` (200, 8,579 bytes) afterwards — the only tax-related A-Z entry is `/az-services/business-licences-permits-taxes/`, nothing for residential relief. Ajax absence now HIGH confidence at the grain of its own site.
5. **No low-income / disability property-tax grant or deferral mention on Clarington's tax page.**
   - *Grain:* `clarington.net/homes-and-property/property-taxes-and-assessments/`, the page that hosts Clarington's `#Adjustments` section.
   - *Method:* raw-HTML grep of the entire 120,792-byte body (not just the rendered text, so collapsed/anchored panels are covered) for `ODSP|Guaranteed Income Supplement|low.income|deferral|disabilit` → **zero hits**. My earlier note that the `#Adjustments` anchor "did not resolve to text" is superseded: the terms are absent from the raw bytes, so the panel does not contain them.
   - *Caveat:* Clarington may hold the programme on a child page or a PDF form not linked from this page. MEDIUM confidence.

## Repo checks
`data/programs.csv` (508 rows) and `data/local_resources.csv` (244 rows) enumerated field-by-field with the csv module (line-grep over-counts because CSV rows span lines). No Durham property-tax or water-relief row. Sibling rows that exist and should be used as templates: `prog_york_property_tax_deferral_pwd` (closest — an upper-tier regional deferral, lower-tier administered), `prog_hamilton_property_tax_deferral`, `prog_toronto_property_tax_relief`, `prog_barrie_property_tax_deferral`, `prog_eg_water_wastewater_deferral`, and the Housing Stability family (`prog_york_housing_stability`, `prog_peel_housing_stability`, `prog_halton_housing_stability_fund`).
Timestamp guard: `git log --oneline -1 -- data/programs.csv data/local_resources.csv` → `268670f`.

## Sub-agents
**None.** My task forbade spawning any, and I spawned none.

## Effort
Approximately **47 tool calls** (about 35 Bash, 1 WebFetch, 4 WebSearch, plus file reads/writes). Single continuous run.

## "I ran out of search"
**NO — I did not run out of search.** 4 of ~12 WebSearch queries used. The by-law number is unsettled because it is not published, not because the sweep was truncated.
