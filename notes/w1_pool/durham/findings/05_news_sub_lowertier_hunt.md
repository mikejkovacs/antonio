# 05_news sub-agent 1 (lower-tier councils) — HUNT LOG
MODEL: **Opus** (claude-opus-5). Run 2026-08-21. STATUS: IN PROGRESS.
Budget: max 10 web searches (shared ~200-call tree ceiling). eSCRIBE POST = zero search cost.

## Log
- Copied verified POST helper `esc.py` to own scratch dir `.../scratchpad/news05_sub_lowertier/`.
- NOTE: the copied `esc.py` contained ONLY the `search()` function (20 lines) — no `t`/`s`/`p` CLI dispatcher. Wrote the dispatcher myself around the verified `search()` body, unmodified.

## Portal inventory + MEASURED date ranges (method: eSCRIBE POST `GetSearchMeetingData`, token `accessibility`, first page = newest, `iDisplayStart = total-6` = oldest)
| host slug | total hits `accessibility` | NEWEST doc | OLDEST doc |
|---|---|---|---|
| pub-whitby | 1443 | 26 Aug 2026 | 28 Jan 2008 |
| pub-oshawa | 839 | 15 Jul 2026 | 04 Oct 2021 |
| pub-pickering | 231 | (18 Jun 2030 — future/placeholder), real recent = 14 May 2030 also future | **03 Feb 2025** |
| pub-clarington | 1164 | 19 Aug 2026 | 09 Sep 2019 |
| pub-scugog | 582 | 13 Jul 2026 | 29 Jun 2020 |
| pub-uxbridge | 530 | 13 Jul 2026 | 15 Jul 2019 |
| pub-townshipofbrock | 440 | 27 Jul 2026 | 08 Mar 2021 |

**These bound every absence below.** In particular **Pickering's portal only goes back to 03 Feb 2025** — an absence on Pickering is an absence over ~18 months, nothing more. Whitby's goes back to 2008 and is the only genuinely deep one.
Paging: `iDisplayLength` counts DOCUMENTS, not meetings; results are grouped by meeting and sorted by meeting date DESCENDING. `iDisplayStart` past the total returns the oldest page (no error), so start=total-6 is a reliable oldest-probe.

## Token matrix — single-token totals ONLY (multi-word = OR-matched, meaningless)
```
TOKEN               whitby     oshawa  pickering  claringto     scugog   uxbridge  townshipofbrock
accessibility         1443        839        231       1164        582        530        440
windrow                 70         24          6          9          6          0          5
rebate                 312        218         83        354        140         71         64
rebates                107         17          9         40         14         14         37
357                    182        111         40        141         84        181         81
365                    266         52         63        180        109        131         69
319                    225         39         40        152        104        108        118
subsidy                 87         11         16         63         29         18         41
inclusion             1286        264        198        502        422        192        180
disability             213         49         70        117         78         76         62
disabled                44         13         18         34         19         27          7
wheelchair              62         49         10         85         69         34         25
autism                 121         18         24         84         27         26         15
respite                 40          4          0         35          9          6          6
deferral               318         40         46        151         83         99         43
cancellation           216         96         38        140        117        108         54
elderly                 50         10         18         40         29         30         21
seniors                807        135         92        321        272        377        111
low-income              65         18         18         42         17         22         18
lowincome                0          0          0          0          0          0          0
snowbuddy (whitby)       0
```
- `lowincome` = 0 everywhere confirms the index does not strip the hyphen; `low-income` is the tokenisation that works.
- **VERIFIED ABSENCE (grain: whole eSCRIBE corpus 2019→13 Jul 2026):** `windrow` returns **0 on Uxbridge** while returning 5–70 on all six other eSCRIBE portals. Consistent with Uxbridge having no windrow/driveway-entrance snow programme at all. Method = POST full-text, single token, whole corpus.
- **VERIFIED ABSENCE (grain: Pickering corpus Feb 2025 → Jun 2026 ONLY):** `respite` = 0 on Pickering. This is a shallow window and is NOT evidence Pickering has never discussed respite.

## Ajax — agenda system discovery
- `pub-ajax.escribemeetings.com` HTTP **000** (does not resolve) — confirmed.
- `ajax.civicweb.net` HTTP **000**.
- `ajax.legistar.com/Calendar.aspx` HTTP **200 but body = `Invalid parameters!` (136 bytes)** — a 200 that is NOT a page. Classic status-vs-body trap; recorded as NOT an Ajax agenda system.
- `www.ajax.ca/en/town-hall/agendas-and-minutes.aspx` **403 (nginx)**; `r.jina.ai` proxy also returns the upstream 403. Every legacy `/en/*.aspx` path 403s.
- **CAUSE FOUND:** `https://ajax.ca/robots.txt` (200) advertises a **Yoast/WordPress** sitemap. Ajax migrated to WordPress; news item `ajax-launches-new-municipal-website` dated **2026-07-03**. Working entry points, all zero-search-cost:
  - `https://ajax.ca/sitemap_index.xml` LOADED-OK (13 child sitemaps)
  - `https://ajax.ca/page-sitemap.xml` LOADED-OK — 151 pages
  - `https://ajax.ca/az-services-sitemap.xml` LOADED-OK — 64 services
  - `https://ajax.ca/news-notices-sitemap.xml` LOADED-OK — **129 news/notice items with `<lastmod>`** — this is the Ajax news modality substitute for eSCRIBE
  - `https://ajax.ca/wp-json/wp/v2/search?search=<t>&per_page=20` LOADED-OK but **title-match only, not full text** — weak; the sitemaps are better.
- **DE-DUP:** the new Ajax URL structure is ALREADY carried — `01_municipal.md` and `01_municipal_hunt.md` already cite `ajax.ca/explore/parks-recreation/sports-recreation/recreation-financial-assistance/` etc. Not reported as new.

## ⚠ DE-DUP RETRACTION — my first two candidates were already on file
Brock's **Policy F25** (the indexed-annually sentence, the zero-`disab*` measurement, the s.357(1)(d.1) ARB-tribunal detail, the s.319 deferral being Durham's programme) is **ALREADY FULLY CARRIED** in `01_municipal_rural_subagent.md` lines 132–166 and its hunt log. Likewise **Pickering's recreation subsidy rate** is already resolved in `01_municipal.md` line 402+ ("This closes open question #5 from Phase A … Pickering publishes a rate after all — it is just not on the Financial Assistance page"). Both retracted from my candidate list; only the **dated approval line** survives as new (`grep -rn 'C-2025-434|November 24, 2025|Date Approved'` over all findings → **no hits outside my own file**).
Method note: I should have grepped BEFORE the deep read. Cost ≈ 8 tool calls.

## NEW TECHNIQUE (worth carrying forward) — eSCRIBE meeting-type filtering
The homepage of every eSCRIBE portal carries `<option value="<n>*<site-guid>" data-id="mt-<n>-...">Committee Name</option>`. Passing that exact `value` string as **`filterbyMeetingTypeIds`** in the search POST scopes the full-text search to one committee. Combined with a token every agenda contains (`accessibility`), this **enumerates a committee's entire meeting history, newest first, with FileStream DocumentIds** — no calendar scraping, no WebSearch. Verified on all 7 portals.

### Harvested accessibility-committee meeting types
| municipality | committee (exact eSCRIBE name) | meeting-type id | docs | most recent meeting |
|---|---|---|---|---|
| Whitby | Accessibility Advisory Committee | `20*e5969812-…` | 302 | **02 Jun 2026** |
| Whitby | Joint Accessibility Advisory and Diversity and Inclusion Advisory Committees | `27*e5969812-…` | 51 | **03 Mar 2026** |
| Whitby | Whitby Diversity and Inclusion Advisory Committee | `25*e5969812-…` | 79 | 07 May 2026 |
| Oshawa | Oshawa Accessibility Advisory Committee | `27*37e60e11-…` | 291 | **16 Jun 2026** |
| Oshawa | Oshawa Accessibility Advisory Committee-**Cancellation Notice** (a separate meeting type!) | `78*37e60e11-…` | — | — |
| Pickering | Accessibility Advisory Committee | `21*32122052-…` | 85 | **17 Jun 2026** |
| Uxbridge | Accessibility Advisory Committee | `25*32bce96b-…` | 134 | **12 May 2026** |
| Brock | Brock Accessibility Advisory Committee | `14*73e93ebe-…` | 92 | **10 Mar 2026** |
| Scugog | **Scugog Accessibility, Diversity, Inclusion, Equity Advisory Committee (SADIE)** | `20*225f9d2e-…` | 95 | **15 Jan 2026** |
| Scugog | Scugog Accessibility Advisory Committee (legacy type) | `18*225f9d2e-…` | **0** | — |
| **Clarington** | **NONE — no accessibility committee meeting type exists on `pub-clarington` at all** | — | — | — |

**FINDINGS FROM THE ENUMERATION ITSELF (structural, before reading a single minute):**
1. **Clarington's AODA-mandated accessibility committee does NOT publish to eSCRIBE.** Clarington's complete meeting-type list is: Clarington Public Library (3 types), ECCIP, General Government Committee, Internet or Telephone Voting Demonstration, Joint Committees, Meeting Cancelled, Planning and Development Committee, Regular Council, Special Council, Special General Government, Special Planning and Development. **No accessibility, no diversity, no advisory-committee types at all.** Grain: whole `pub-clarington` corpus Sep 2019 → 19 Aug 2026. Method: option-tag harvest from the portal homepage, cross-checked against the year dropdown for 2024/2025/2026 (identical list all three years — the list is global, not per-year). Clarington's AAC minutes are somewhere else and I did not locate them.
2. **Scugog's committee is not an "Accessibility Advisory Committee" — it is SADIE**, "Scugog Accessibility, Diversity, Inclusion, Equity Advisory Committee", file-prefix `SADIE_`. The legacy plain-"Accessibility Advisory Committee" meeting type **still exists in the dropdown but holds ZERO documents** — a stale entry, not a live committee. Scugog's oldest SADIE document is **18 Apr 2023**, so the rename predates this portal's usable window and I cannot date it.
3. **Scugog SADIE has not met (or not published) since 15 January 2026**, on a portal that is current to 13 July 2026 — a ~6-month publication gap. Recorded as an observation, NOT as a dissolution; I have no evidence of permanence.
4. **Oshawa maintains a distinct "…-Cancellation Notice" meeting type** for its AAC — cancellations are filed as their own meeting objects, so a naive count of "AAC meetings" on Oshawa over-counts.
5. **Whitby runs THREE bodies**: a standalone AAC (monthly), a standalone Diversity & Inclusion Advisory Committee, and a **twice-yearly joint meeting** of the two (March + October each year since 2023). Not a merger — a standing joint sitting.
