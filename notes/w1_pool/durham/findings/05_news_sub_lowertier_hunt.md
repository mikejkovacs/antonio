# 05_news sub-agent 1 (lower-tier councils) — HUNT LOG
MODEL: **Opus** (claude-opus-5). Run 2026-08-21. STATUS: COMPLETE.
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

## Documents actually fetched and read in full (all via `FileStream.ashx?DocumentId=`, all zero WebSearch cost)
| slug | DocId | what | bytes | result |
|---|---|---|---|---|
| townshipofbrock | 21323 | Council agenda pkg 09 Mar 2026 | 2,846,571 | **LOADED-OK**, 59,008 chars |
| townshipofbrock | 20123 / 17564 / 20565 | Council pkgs Nov 2025 / Feb 2025 / Dec 2025 | — | LOADED-OK; **0 hits for `low.income`, `disabled`, `section 319` in all three** |
| townshipofbrock | 21886 | **BAAC minutes 10 Mar 2026** | 80,388 | **LOADED-OK**, 5 pp |
| — | — | `townshipofbrock.ca/media/ewfcgaie/f25-tax-rebates-reductions-and-refunds-policy.pdf` | 191,719 | **LOADED-OK**, 9 pp, 21,547 chars |
| whitby | 43663 | **AAC minutes 02 Jun 2026** | 100,639 | LOADED-OK |
| whitby | 43940 | **AAC minutes 05 May 2026** | 96,686 | LOADED-OK |
| whitby | 42844 | **AAC minutes 07 Apr 2026** | 98,402 | LOADED-OK |
| whitby | 40336 | **Joint AAC/WDIAC minutes 03 Mar 2026** | 36,387 | LOADED-OK |
| whitby | 40436 | Council minutes 09 Mar 2026 | — | LOADED-OK, 47,660 chars |
| whitby | 40426 | **Merged Council agenda pkg 09 Mar 2026 (1,778 pp)** | ~large | **LOADED-OK**, 3,729,259 chars — contains Report CAO-08-26 at pkg p.1258 |
| whitby | 40196 | COW minutes 23 Feb 2026 | 142,414 | LOADED-OK, 21 pp — **0 hits for `Inclusive Futures`** (the report is in the agenda pkg, not the COW minutes) |
| whitby | **40322** | Agenda pkg 09 Mar 2026 | 0 | ⚠ **404** — body is `<!DOC…` HTML, `Content-Length` absent. Stale index entry. |
| whitby | **40435** | Post-meeting minutes 09 Mar 2026 | 1,558 | ⚠ **404** — same failure mode. Use **40436**. |
| pickering | 8204 | **AAC minutes 17 Jun 2026** | 353,019 | LOADED-OK |
| uxbridge | 25380 | **AAC minutes 12 May 2026** | 90,660 | LOADED-OK |
| scugog | 20786 | **SADIE agenda pkg 15 Jan 2026** (embeds approved 20 Nov 2025 minutes) | 165,913 | LOADED-OK |
⚠ **MEASURED DEFECT — stale DocumentIds.** eSCRIBE's search index returns DocumentIds that 404 (2 of 16 here, both Whitby, both from the same meeting). The 404 arrives as an **HTML body**, so anything that checks status-then-parses will mis-read it. **Always verify by body.** Where a meeting lists several IDs, the *Merged* package and the *higher-numbered* minutes ID were the live ones.

## Non-eSCRIBE portals — what worked
- **Ajax = WordPress.** `robots.txt` (200) → `sitemap_index.xml` → `page-sitemap.xml` (151), `az-services-sitemap.xml` (64), `news-notices-sitemap.xml` (129 items with `<lastmod>`). All LOADED-OK. `wp-json/wp/v2/types` LOADED-OK. `wp-json/wp/v2/search` LOADED-OK but **title-match only** — searching `fee assistance` and `agendas` returned **empty**, and those empties are **NOT absences**, they are a weak endpoint. Legacy `www.ajax.ca/en/*.aspx` → **403 nginx**, and `r.jina.ai` relays the same 403 (the proxy does not help against an origin 403).
- **Brock = Umbraco.** `townshipofbrock.ca/robots.txt` (200) → `sitemap.xml` (200, 76,278 B). `/en/sitemap.aspx` → **404 with a 46,173-byte body** (a styled 404 page — another status/size trap).
- **Clarington = Umbraco + Laserfiche.** `clarington.net/sitemap.xml` (200, 188,327 B) LOADED-OK.
- **Oshawa eSCRIBE serves HTML item-level agendas, not FileStream PDFs, for 2025–2026.** A DocumentId-based harvester finds **nothing** for recent Oshawa AAC meetings and would wrongly read that as an empty committee. The working form is `Meeting.aspx?Id=<guid>&Minutes=Minutes&lang=English` **with `curl -L`** — without `-L` you get a 558-byte `Object moved` Cloudflare stub that looks like an empty page. `&Tab=agenda`/`&Tab=minutes` do **not** work; `&Agenda=Agenda&lang=English` and `&Minutes=Minutes&lang=English` do.

## ⚠ BLOCKED — Clarington's Accessibility Advisory Committee minutes (unresolved, handed on)
Clarington's AAC exists and meets **quarterly** but publishes to **Laserfiche WebLink**, not eSCRIBE. Exact targets, harvested from `https://www.clarington.net/town-hall/mayor-and-council/advisory-committees-and-boards/accessibility-advisory-committee/` (LOADED-OK, 103,596 B):
- Agendas: `https://weblink.clarington.net/weblink/0/fol/309035/Row1.aspx` — 200 / **1,910 bytes** = *"Cookies are not enabled for this website."*
- Minutes: `https://weblink.clarington.net/WebLink8/Browse.aspx?startid=29509&row=1&dbid=0` — 200 / **1,018 bytes**, same
- With a cookie jar: `https://weblink.clarington.net/WebLink/Browse.aspx?startid=29509&dbid=0` → 200 / 5,899 B but the body is only **"Loading…"** — **JS-rendered**.
- Repo name recovered from the page JSON: `"repoName":"Clarington"`, `"dbidRepoName":"dbid=0&repo=Clarington"`, folder ids **309035** (agendas) and **29509** (minutes).
- Three POST attempts against `DocumentService.aspx/GetFolderListing2`, `Browse.aspx/GetFolderListing2` and `Browse.aspx/GetFolderListing` all failed: the `Browse.aspx` forms return `{"Message":"There was an error processing the request."}` and the `DocumentService.aspx` form returns `Value cannot be null. Parameter name: element` — **the endpoints exist, my parameter shape is wrong.** Time-boxed and abandoned after 4 attempts.
- **→ HANDOFF: this needs Chrome MCP (the extension is installed, "on all sites"), or the correct Laserfiche WebLink 10 payload. Everything needed is above.**
- Useful content DID come off the Clarington AAC page itself, verbatim: "**Personal support workers are welcome to attend meetings to provide support to a person with a disability. However, personal support workers may not participate in discussions independently and do not have voting rights.**" · "The majority of Committee members (at least 50 per cent) shall be persons with disabilities." · "The Committee meets **once per quarter** or at the call of the Chair." · Contact: **Accessibility Coordinator, 905-623-3379 ext. 2131.** · Terms of reference PDF: `https://media-003-ca.cdn.govstack.com/clarington-018-ca/media/gvvfbrud/aac-terms-of-reference-aoda.pdf` (link harvested, **not fetched**).

## Verified absences — each with grain, method and source
1. **Uxbridge has no windrow/driveway-entrance snow programme.** GRAIN: whole `pub-uxbridge` eSCRIBE corpus, 15 Jul 2019 → 13 Jul 2026. METHOD: single-token POST full-text, token `windrow` → **0**, against 5–70 hits on every one of the six other eSCRIBE portals. SOURCE: `GetSearchData.asmx/GetSearchMeetingData`. ⚠ This is a *portal* absence; Uxbridge could run one and never have discussed it at council, though that is unlikely over seven years.
2. **Clarington publishes no accessibility, diversity or inclusion advisory-committee meetings to eSCRIBE.** GRAIN: whole `pub-clarington` corpus, 09 Sep 2019 → 19 Aug 2026. METHOD: full `<option>` meeting-type harvest from the portal homepage, repeated for Year=2024/2025/2026 (identical — the list is global). SOURCE: portal homepage HTML. ⚠ **This is NOT an absence of the committee** — Clarington's AAC demonstrably exists (see above); it is an absence *from this portal*. Recorded precisely because reading it the other way would be a serious false absence.
3. **Brock's governing tax-rebate policy contains no disability stream.** GRAIN: the complete 9-page Policy F25. METHOD: regex `disab` over the full extracted text → **0 hits**. SOURCE: `f25-tax-rebates-reductions-and-refunds-policy.pdf`. ⚠ **Already independently established by `01_municipal_rural_subagent.md` — this is a second, concordant measurement, not a new finding.**
4. **Pickering: `respite` returns 0.** GRAIN: **only Feb 2025 → Jun 2026** — Pickering's portal is by far the shallowest. **This is an 18-month window and is close to worthless as an absence.** Recorded so nobody re-derives it and over-reads it.
5. **`snowbuddy` returns 0 on Whitby.** Single token, whole 2008→2026 corpus. Weak evidence only — the programme may simply be called something else in minutes.
6. **Whitby had not adopted the Hidden Disabilities Sunflower Program as at 5 May 2026.** GRAIN: the Whitby AAC meeting that formally reviewed it. METHOD: full read of the approved minutes. SOURCE: DocId 43940. **This one is a strong, positively-evidenced negative** — the minutes say Whitby was *reviewing* it, not running it.

## Empty and low-value queries — recorded so they are not re-run
- `lowincome` → 0 on all seven portals (the index does not strip the hyphen; `low-income` is the working form). Not an absence of anything.
- `wp-json/wp/v2/search?search=fee%20assistance` and `…=agendas` on ajax.ca → **empty**. Endpoint is title-match-only. **Not absences.**
- `ajax.civicweb.net` HTTP 000 · `pub-ajax.escribemeetings.com` HTTP 000 · `calendar.ajax.ca` HTTP 000 · `brock.ca` HTTP 000 (only `townshipofbrock.ca` resolves — note Policy F25's page-1 header gives `clerks@brock.ca`, which does **not** resolve as a website; the email may still be valid, the domain is not a web host we can read).
- `ajax.legistar.com/Calendar.aspx` → **200 with the body `Invalid parameters!`**. Logged as the run's cleanest status-vs-body trap.
- Oshawa AAC 2026: read in full (16 Jun 2026 agenda + minutes) and **it is a site-plan review body** — items were `OAAC-26-09 Site Plan Application at 820 Conlin Road East`, Harmony Creek Trail resurfacing, Nipigon Park redevelopment, and an Accessible Election Plan presentation. **Zero programme, fee or benefit content.** Oshawa's AAC is a low-yield source for Layer 1 rows and I stopped after one meeting.

## Targets from the brief I did NOT close
- **2026 amending tax-relief by-laws** for Whitby (#7856-22 successor), Oshawa ($535, FNCL-20-01/FIN-17-94), Pickering ($620, FIN 1701) and Scugog ($375). I established the token counts (`357`, `365`, `319`, `rebate` all high on every portal) but ran out of budget before pulling the 2026 by-laws. **The route is proven and cheap: `python3 parse.py <slug> rebate 0 40` then fetch the 2026 Council merged package and regex the amount.** Brock's is closed (indexed, unpublished by design).
- **Municipal community-grant recipient lists.** Scugog has both a "Community Grants Committee" and a "Scugog Community Grants Committee" meeting type on eSCRIBE — **an untouched, high-yield programme index.** Not opened.
- **Clarington's AAC minutes** — blocked, handed on above.
- **Recreation fee-assistance CHANGES** — I found no report changing any of the eight amounts in the meetings I read. That is **not** an absence; I sampled accessibility committees, not recreation/finance committees.

## Budget and effort
- **WebSearch calls used: 0 (ZERO).** I did not run a single web search. Everything came from the eSCRIBE POST, `robots.txt`/sitemaps, `wp-json`, direct URL probing and PDF extraction. **I did not run out of search — I never needed it.** The full ~10-search allowance is returned to the tree.
- **Tool calls: ~52.** Wall clock: roughly 50 minutes.
- **Wasted effort worth naming:** ~8 calls deep-reading Brock's Policy F25 before grepping the pool, which already carried all of it. **Grep the pool BEFORE the deep read, not after.**
