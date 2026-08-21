# 05_news — hunt record (London / Middlesex). STATUS: IN PROGRESS 2026-08-21

## Tooling established first (before any candidate hunting)

**eSCRIBE POST full-text search — CONFIRMED WORKING, and the GET-vs-POST trap is real here.**
The endpoint is `POST https://<host>.escribemeetings.com/GetSearchData.asmx/GetSearchMeetingData`
with **DataTables 1.9 legacy server-side params** (`sEcho`, `iDisplayStart`, `iDisplayLength`,
`iColumns=1`, `mDataProp_0`, `bSortable_0`, `iSortingCols=0`) PLUS eSCRIBE's own nine:
`searchText`, `filterbyMeetingTypeIds`, `filterbyMeetingTypeNames`, `filterByDate`,
`filterByMeetingDocumentTypes`, `filterByExtensions`, `filterByLanguage`, `includeConflicts`,
`includeComments`. I read the exact contract off the homepage JS rather than guessing it:
`"sAjaxSource": "/GetSearchData.asmx/GetSearchMeetingData" + window.location.search`,
`"sServerMethod": "post"`, and an `fnServerParams` that pushes the nine. Requires
`X-Requested-With: XMLHttpRequest` and a same-origin `Referer`.
Response is `{"iTotalRecords":N,"aaData":[<HTML table string>,…]}` — each row an HTML
`srch-grp-table` carrying committee, meeting date, document title and a
`FileStream.ashx?DocumentId=<n>` link. Helper: `esc.py` / `q.py` in my namespaced scratchpad.

⚠ **A dash matters more than the trap does.** `searchText=psychovocational` returns
**`iTotalRecords: 0`**; `searchText=psycho-vocational` returns **4**. Same corpus, same call,
same second. The zero is well-formed and wrong for exactly the reason the brief warns about,
and here the cause is token spelling, not method. **Every term in this modality was run in both
spellings.**

⚠ **A python `urllib` request to these hosts intermittently returned
`[Errno 8] nodename nor servname provided` while `curl` to the identical URL succeeded** — a DNS
failure mode that reads exactly like a dead host. I rewrote the helper to shell out to `curl`
with 4 retries. **A single failed probe against an escribemeetings host is not evidence.**

## ⭐ THE PORTAL SET — nine of the ten councils in this area run eSCRIBE, and I enumerated it by probing

The task brief named two councils. There are **ten** council bodies in this area (City +
County + eight lower tiers) and I probed `pub-<name>.escribemeetings.com` for every one:

| body | host | homepage |
|---|---|---|
| City of London | `pub-london` | 200, 86,145 b |
| **County of Middlesex** | **`pub-middlesexcounty`** | 200, 41,520 b ← *not* `pub-middlesex`, which does not resolve |
| Strathroy-Caradoc | `pub-strathroy-caradoc` | 200, 62,000 b ← *hyphenated*; `pub-strathroycaradoc` does not resolve |
| Thames Centre | `pub-thamescentre` | 200, 42,151 b |
| Middlesex Centre | `pub-middlesexcentre` | 200, 41,315 b |
| North Middlesex | `pub-northmiddlesex` | 200, 47,524 b |
| Lucan Biddulph | `pub-lucanbiddulph` | 200, 41,214 b |
| Southwest Middlesex | `pub-southwestmiddlesex` | 200, 40,834 b |
| Adelaide-Metcalfe | `pub-adelaidemetcalfe` | 200, 39,934 b |
| **Newbury** | `pub-newbury` — **does not resolve** | — |

⚠ **Two hostname shapes are NOT derivable from the municipality name** and a naive
`pub-<slug>` guess fails on both: the County is `middlesexcounty` and Strathroy-Caradoc keeps
its hyphen. A failure on the guessed name would have read as "this council has no portal."

## ⚠ SUB-AGENTS: I ATTEMPTED TWO, BOTH WERE REFUSED, AND I RAN SOLO

I spawned two Opus sub-agents in one batch (model named explicitly on each, one level deep,
neither permitted to spawn children):
- **`05_news_sub_middlesex`** — the County of Middlesex council + the eight lower-tier councils:
  the s.319 by-law number, grant-recipient lists, 2026 budgets, recreation/tax/snow programmes,
  the Middlesex Accessibility Advisory Committee seam, and the Strathroy/Middlesex papers.
- **`05_news_sub_city`** — the City of London council: the Housing Division Notices index and
  the "eligibility for special needs housing" criteria, the fate of the March-2025 tax-deferral
  report, the City grant-recipient lists, the 2026 budget and the discretionary maximums, and
  the `/media/<N>/download` document-layer scan.

**Both were refused with `Concurrent subagent limit reached. You can run 20 subagents at once.`**
The limit is on the whole wave's tree, not on my two, so it is not something I could wait out
by retrying — and the brief tells me not to. **I did the whole modality myself.** Everything
below is my own work; there is no sub-agent hand-off to re-check on disk. The full prompts I
would have sent are preserved in this record's structure above, so the two lanes can be
re-spawned as-is if a slot frees up.

## ⚠⚠ A FOURTH eSCRIBE TRAP, MEASURED HERE AND NOT IN THE BRIEF: **THE FULL-TEXT INDEX LAGS THE PORTAL BY ELEVEN MONTHS**

`pub-london`'s POST search returns **3,080 hits for `accessibility`** — a healthy, plausible,
well-formed result set. Sorted newest-first, **the most recent document in it is dated
September 23, 2025.** Nothing later exists in the index for ANY term I tried.

The portal itself is not stale. `POST /MeetingsCalendarView.aspx/GetCalendarMeetings`
with `{"calendarStartDate":"2026-06-01","calendarEndDate":"2026-09-01"}` returns **25 meetings**,
the newest being **Council, Tuesday, August 25, 2026 @ 1:00 PM**. So eleven months of City of
London council business — 2025-09-24 through today — **is published but unsearchable**.

**Why this matters more here than anywhere else:** this is the modality whose whole job is to
see what is NEW, ENDING or JUST CHANGED. A stale index does not fail loudly. It returns a big
confident number, and everything recent is simply absent — which reads as *"nothing has changed
lately"* rather than as *"your instrument cannot see this year."* That is the exact failure
shape the brief warns about for thin search results, wearing a new coat.

⚠ **The County is NOT affected** — `pub-middlesexcounty`'s index carries documents up to
**August 11, 2026**. So this is per-portal, and **each portal's index recency must be
established empirically**, the same way an index's result cap must be. The one-line test:
run a term that must appear in every package and read the newest date returned.

**The way round it** (both zero-WebSearch): `POST /MeetingsCalendarView.aspx/GetCalendarMeetings`
with a date range enumerates meetings with `ID`, `MeetingName`, `StartDate`, `FormattedStart`,
`Description`; and `POST /MeetingsCalendarView.aspx/PastMeetings` with
`{"type":<meetingType>,"pageNumber":<n>}` pages a committee's history and reports `TotalCount`.
From a meeting `ID` the agenda is `Meeting.aspx?Id=<guid>&Tab=agenda` and the documents are the
usual `FileStream.ashx?DocumentId=<n>`. **I used the calendar for the whole 2025-09 → 2026-08
window on the City side and the search index for everything older.**

⚠ Also corrected from Phase A: the County's eSCRIBE corpus **starts in May 2021, not 2022** —
`CM_May11_2021` (DocumentId 86) and `CM_May25_2021` (DocumentId 195) both load.

---

# HUNT RECORD — every query, including the empty ones

## A. eSCRIBE POST full-text search — the primary instrument

Ten portals probed (table above). Queries run, with what came back. ⚠ **The search is OR-matched and
quoting returns 0, so a multi-word query's total is meaningless** — I ran multi-word queries only to
establish that, then drove everything with rare single tokens.

### Method-establishing probes (the ones that taught me the instrument)
| query | host | result | what it told me |
|---|---|---|---|
| `psycho-vocational` | pub-london | **4** | the POST works |
| `psychovocational` | pub-london | **0** | ⚠ hyphenation changes everything |
| `tax deferral` | pub-middlesexcounty | **218** | OR-matched, useless |
| `"tax deferral"` (quoted) | pub-middlesexcounty | **0** | ⚠ quoting BREAKS it |
| `"section 319"` (quoted) | pub-middlesexcounty | **0** | same |
| `"Municipal Act" "section 319"` | pub-middlesexcounty | **0** | same |
| `"tax relief" "disabilities"` | pub-middlesexcounty | **0** | same |
| `zzzznotaword` | pub-middlesexcounty | **0** | control — a true zero looks identical to a quoted zero |
| `section 319` (unquoted) | pub-middlesexcounty | 266 | matching "section" OR "319" |
| `accessibility` | pub-london | **3,080**, newest **2025-09-23** | ⚠ the stale-index discovery |
| `accessibility` | pub-middlesexcounty | 289, newest **2026-08-11** | index recency is per-portal |

### Substantive queries
- **pub-london**: `psycho-vocational` 4 · `psychovocational` 0 · `deferral` 70 · `deferrals` 70 ·
  `indigent` **10** (all 2018) · `sickness` 48 · `ratios` 277 · `Stabilization` 488 · `accessibility` 3,080.
- **pub-middlesexcounty**: `deferral` 40 · `deferrals` 13 · `indigent` **3** · `sickness` **3** ·
  `rebate` 29 · `319` 135 · `disabilities` 80 · `ratios` 36 · `Discretionary` 43 · `dentures` **2** ·
  `eyeglasses` **2** · `psycho-vocational` **1** · `vocational` **3** · `Psychologist` **4** ·
  `autism` **5** · `tykeTALK` **4** · `TVCC` **4** · `ODSP` 15 · `Winser` 137 · `5576` 5 · `5577` 5.
- **pub-strathroy-caradoc**: `TVCC` **0** · `tykeTALK` **0** · `autism` **0** · `speech` 8 ·
  `Snow Angels` 44 · `subsidy` **4** · `Play It Forward` 333 (OR-noise) · `deferral` 21 · `Winser` — n/a.
- **`Winser` across the eight lower tiers**: North Middlesex 5 · Southwest Middlesex 6 ·
  Thames Centre 6 · Lucan Biddulph 13 · Adelaide-Metcalfe 6 · Middlesex Centre 8. **This one query
  found the county-wide homelessness roadshow** — the highest yield-per-call of the whole sweep.
- **`deferral` across the eight**: Middlesex Centre 31 · Strathroy-Caradoc 21 · Thames Centre 22 ·
  North Middlesex 41 · Lucan Biddulph 33 · Southwest Middlesex 18 · Adelaide-Metcalfe 17. All
  OR-noise; none produced a s.319 by-law.
- **`GAINS` across all eight + County**: 57–264 hits each. ⚠ **Entirely worthless — it substring-matches
  "gains", "bargains", "gaining".** Recorded because it looks like a precise acronym query and is not.

### ⚠ TWO FALSE-POSITIVE TRAPS I FELL INTO AND CAUGHT
1. **`5576` and `5577` each returned 5 County packages, and I nearly reported that as corroboration
   of the by-law number.** Extracting the PDFs showed the matches were **cheque numbers** in the
   electronic-payments listings (`155761 Staples Advantage`, `155768 Stryker Canada` — `5576` is a
   substring). **The by-law number has exactly ONE real source: the 2026 Tax Ratios report.**
   A numeric query against a corpus containing accounts-payable listings will always do this.
2. **`114 Albert` on pub-strathroy-caradoc returned 122** — all OR-noise on "Albert" (e.g. a minor
   variance for 584 Albert St). **Zero real hits for the TVCC address.**

## B. The eSCRIBE calendar/agenda APIs — how I saw the eleven months the search index cannot

- `POST /MeetingsCalendarView.aspx/GetCalendarMeetings` with `{"calendarStartDate":…,"calendarEndDate":…}`
  → **116 City of London meetings** enumerated for 2025-09-20 → 2026-09-01, across 13 committees
  (Council 18 · CPSC 16 · ICSC 16 · PEC 15 · SPPC 11 · ESACAC 10 · CACP 10 · **Accessibility CAC 6** ·
  Audit 4 · **Dearness Home Committee of Management 4** · Budget 3 · Governance WG 2 · CRRTF 1).
- I fetched agendas for the **56** meetings of the six committees that could plausibly carry this
  population (CPSC, Accessibility CAC, Budget, Dearness Home, SPPC, ICSC) and keyword-scanned every
  agenda item title. **That is where the tax-policy report, the 2025 OW profile, the RGI update, the
  subsidized-transit review, the grants allocations, the AC pilot and the City/County agency
  agreements all came from — none of them findable by search.**
- Same API used on `pub-middlesexcounty`, `pub-strathroy-caradoc` and `pub-adelaidemetcalfe`.

### ⚠ A PARSING TRAP THAT COST ME THREE CALLS AND WOULD READ AS AN ABSENCE
**Two different eSCRIBE skins are in use across this area's portals and their attachment markup has
different attribute ORDER and quoting.**
- `pub-london`: `<a class='Link' … href="filestream.ashx?DocumentId=N" data-toggle='tooltip' … data-original-title='NAME'>`
- `pub-middlesexcounty` / `pub-strathroy-caradoc` / `pub-adelaidemetcalfe`:
  `<a class="Link" data-container="body" data-html="true" data-original-title="NAME" data-toggle="tooltip" href="FileStream.ashx?DocumentId=N">`
A regex written against one returns **zero attachments** against the other — **on a 298 KB page that
loaded fine.** I wrote an order-agnostic extractor (`attachments2` in my `agenda2.py`). **A sibling
agent that wrote the naive regex would have concluded the County publishes no attachments.**

### ⚠ `FileStream.ashx?DocumentId=N` CAN RETURN A 1.5 KB HTML 404 THAT A DOWNLOADER SAVES AS A ".pdf"
`pub-middlesexcounty` DocumentId **16518** — a live search result — returns
*"404 - File or directory not found."* as an HTML body with **HTTP 200-shaped success to curl**.
`file` reports "HTML document text"; `pypdf` throws `invalid pdf header: b'<!DOC'`. Same for
`pub-adelaidemetcalfe` 9525. **Check the magic bytes, not the byte count.** (Two of my downloads hit
this; both had valid alternatives.)

## C. `london.ca` — and a CORRECTION to Phase A's rule

⚠ **Phase A correction 3 says london.ca's 403 is "transient rate-limiting… not UA-gated."
That is superseded by the wave's measurement and by mine.** Every request I made with a browser
User-Agent returned 200 first time — **`/sitemap.xml`, both sitemap pages, `/business-development/…`,
every `/sites/default/files/*.pdf`** — with **no 403 at any point in this session**. I never needed a
retry and never needed r.jina.ai for london.ca. The task brief's measured finding (15 controlled
retries all 403'd with default UA; a browser UA returned 200 immediately) matches my experience.
**Rule to carry: send a browser User-Agent to london.ca and the problem does not exist.**

- `https://london.ca/sitemap.xml` → 200, sitemap **index** with two children, `lastmod` **2026-08-21**.
- `?page=1` + `?page=2` → **3,568 URLs**.
- ⭐ **The Housing Division Notices index is at `/business-development/resources-community-housing-providers`**
  — filed under business-development, not housing. 238,840 b; **97 distinct PDFs** enumerated.
- ⚠ **The Drupal document-layer point still applies but the path is different here.** The task brief
  suggested HEAD-scanning `/media/<N>/download`. **`london.ca` does not use that pattern** — its files
  are at **`/sites/default/files/<YYYY-MM>/<name>.pdf`**, i.e. classic Drupal public files, and they
  are **not in the sitemap** either. The document layer is still invisible to the sitemap; the way in
  was an index PAGE that links them. **I did not run a brute-force file scan** — the HDN index made it
  unnecessary — so a `/sites/default/files/` enumeration remains un-run and is a real residual.
- Direct guesses that **404'd** (each returning a full 198 KB styled 404 page, not a short body):
  `/housing-division-notices` · `/living-london/housing/housing-division-notices` ·
  `/business/planning-development/housing-division-notices` ·
  `/government/council-civic-administration/housing-division-notices`.
  ⚠ **A ~198 KB "404" is a themed error page. Byte count is not a liveness signal on this host.**

## D. `middlesex.ca`

- `sitemap.xml` → 200, **244,679 bytes, 1,567 URLs**. Used it rather than guessing paths (Phase A's
  correction 2 confirmed: menu labels are not URL paths).
- `/departments/treasury/property-tax` → 200, 100,194 b → **6,865 chars of real text**. MPAC explainer
  and a video only. **Verified absence of any s.319 content.** (See the by-law finding.)
- ⚠ **Correction to Phase A:** `/laws/` **does** serve, as `/laws/<number>-<slug>` — e.g.
  `…/laws/07264-provide-rules-and-procedures-meetings-council-and-committees`. It is not an index and
  exposes only **five** by-laws (06874 · 05682 · 07264 · 07193 · 07270). The five-count is confirmed;
  the "all paths 301" characterisation is not.
- ⚠ **A THIRD live path prefix Phase A did not record: `/departments/social-services/…`** — e.g.
  `…/social-services/ontario-renovates-program`. Phase A found `/socialservices/ontarioworks` and
  `/departments/human-services/…`; **there are at least three shapes on this host and none is derivable
  from the nav.** Only the sitemap is reliable.
- `middlesex.ca/news/*` — a real first-party newsroom, two items read in full.
- ⚠ **ROT13/obfuscated emails confirmed in the wild:** the 2026 budget release renders its media
  contact as literal **`@email`**. **Council agenda PDFs give the same staff's addresses in plain
  text.** Take County emails from PDFs.

## E. `tvcc.on.ca`

- `sitemap.xml` → 200, 8,538 b, **272 URLs**. Only Strathroy-adjacent entries: the retired news item
  and `strathroy.JPG`.
- `/contact-us`, `/tyketalk/contact-information`, `/maps-and-directions` → **200 to curl but
  NAVIGATION-CHROME ONLY** (7,233 / 7,108 bytes, no body content) — the brief's blocked-200 variant 1.
  **`r.jina.ai` returned the real content for all three.**
- `/search/node?keys=Strathroy` via r.jina.ai → **one substantive result**, the Maps page.
- `/news/temporary-strathroy-office` → **403 with full site chrome** = Drupal **unpublished node**,
  a third 403 flavour distinct from bot-blocking and from a dead host. Recovered via Wayback.
- Wayback CDX `url=tvcc.on.ca*&filter=urlkey:.*strathroy.*` → exactly **2 captures**.

## F. WebSearch — 4 calls, all with "Ontario" appended, and the namesake warning was warranted
1. `London Ontario disability program closing OR ending 2026 "London Free Press" services` → **the
   House of Hope closure** (CBC). ⚠ Also returned `211ontario.ca` — **not followed, per the owner's
   2026-08-21 decision.**
2. `Strathroy Ontario Middlesex County 2026 program disability autism services news` → mostly
   directory records; ⚠ **three of eight results were Middlesex County / Middlesex Borough, NEW
   JERSEY** (findhelp.org, middlesexboro-nj.gov, patch.com/new-jersey). **The namesake warning is not
   theoretical for "Middlesex" — it is the majority failure mode**, and a thin result here would read
   as "nothing is happening in Middlesex."
3. `"Middlesex County" Ontario 2026 council new program seniors disability recreation subsidy announcement`
   → the County newsroom items and the **~$97,000 Middlesex Supports figure**. Again returned two NJ results.
4. `London Ontario 2026 "Thames Valley Children's Centre" OR "Community Living London" waitlist closure funding cut news`
   → **nothing new about TVCC or Community Living London**; re-surfaced House of Hope.

**I did NOT run out of search. 4 of ~200 used by me; my two sub-agents were refused, so the whole
agent-tree spend for this modality is 4.** Essentially all of the yield came from zero-cost direct
probing: the eSCRIBE POST, the eSCRIBE calendar API, three sitemaps and r.jina.ai.

## G. Verified absences, each with grain + method + source

1. **What runs at TVCC Strathroy, 114 Albert St — not published by TVCC.**
   *Grain:* tvcc.on.ca whole-site. *Method:* sitemap (272 URLs) + TVCC's own site search + Wayback
   CDX, three independent legs, all first-party or archival. *Result:* address and phone published;
   **no service list, clinic schedule or programme page.** Now three independent indexes agree.
2. **The County of Middlesex publishes nothing about its s.319 tax relief.**
   *Grain:* middlesex.ca whole-site. *Method:* full sitemap (1,567 URLs) + the Property Tax page read
   in full (6,865 chars) + the `/laws/` set (5 by-laws). *Result:* no s.319 content, no by-law 5576,
   no form. **Yet its own council report names the by-law** — so this is an absence of publication,
   not of programme, and that distinction is the whole finding.
3. **The County has no psycho-vocational assessment programme on its council record.**
   *Grain:* pub-middlesexcounty full-text corpus, May 2021 → Aug 2026. *Method:* eSCRIBE POST,
   both hyphen spellings, plus `vocational` and `Psychologist`. *Result:* **1 hit, and it is the
   CITY's report** received as information. ⚠ **A council-record absence is not an operational
   absence** — a caseworker practice need never reach council. Stated as such.
4. **The 2026 City of London Community Grants capital list contains no in-scope candidate.**
   *Grain:* the complete Appendix A allocation table. *Method:* full PDF extraction, six recipients,
   rubric applied to each. Two are Legion branches (out by the brief's explicit rule).
5. **No autism/deaf/blind/ODSP-keyed organisation appears anywhere in the 83-page Community Grants
   Impact Report.** *Grain:* the whole document. *Method:* full text extraction (`grants_impact.txt`)
   then term frequency: `autism` **0** · `deaf` **0** · `blind` **0** · `ODSP` **0** ·
   `Down syndrome` **0** · `brain injury` **0**.

⚠ **THE RECALL LOSS I AM NOT ABSORBING.** The 211 family is retired as a discovery instrument. For
*this* modality that costs less than for others — council agendas and newsrooms are not indexed by
need — **but it bites on absence #1**: the previous route to "what runs at 114 Albert St" would have
been a directory record keyed to that address, and the healthline family does not index municipal
office locations the same way. **Absence #1 is weaker than it would have been a month ago, and I am
saying so rather than pretending the three legs I ran are equivalent.**

## H. What I could NOT settle
1. **The Strathroy-Caradoc "Can I Play Too?" per-family rate** (50% web page vs 75% / $500 / $1,000
   on its own Jan-2020 form). The 2026-27 County agreement carries no percentage — only the $10,000
   pool. **Phase A's recommendation stands: ship the phone number.** The **Middlesex Supports
   2026-2027 report** and the County's unpublished **Program Guidelines** are where the rate lives.
2. **Whether Middlesex OW clients can be referred for a psycho-vocational assessment.** The report
   scopes its data to the whole CMSM area including Middlesex; the delivery language is all City
   Life Stabilization; the County's record is silent. **One call to 519-434-7321 closes it.**
3. **By-law 5576's actual TEXT** — so whether Middlesex Centre's published terms (≤$150,000 + GIS or
   ODSP) are the County's terms or Middlesex Centre's own. Needs the County Clerk.
4. **The County's Housing Stability Action Plan 2026-2031**, due "by May 2026" per the December 2025
   deck. **It should exist today and I did not find it.** Highest-value single follow-up.
5. **Per-item discretionary-benefit maximums, City or County.** Still genuinely unpublished. I got
   one item priced by realised average (AC units, 258 for $93,000 in 2025). The City's *"Financial &
   Business Supports DB Monitoring Report"* is named as a footnote source in the OW profiles and is
   **not** a public document.
6. **A `/sites/default/files/` brute-force enumeration of london.ca** — not run, because the HDN index
   made it unnecessary for my target. A real residual for whoever wants the rest of the document layer.
7. **The Middlesex Supports 2026-2027 report itself** (linked from the County highlights page) and
   the **2027 Tax Policy Analysis report** — identified, not pulled.

## I. Sub-agents

**Two attempted, both REFUSED (`Concurrent subagent limit reached… 20 subagents at once`), zero tool
calls returned, nothing written to disk under either intended path.** Full prompts and lanes recorded
at the top of this file. **Everything in `05_news.md` is my own work.** Nothing to re-check on disk.

## J. Tool calls and duration

**≈115 tool calls by me; 0 by sub-agents (both refused). ~4 WebSearch calls in the whole agent tree.**
Roughly: 2 file reads of the briefs + 6 findings/repo greps · ~45 Bash calls driving the eSCRIBE POST,
the calendar API, curl and pypdf · ~30 PDF downloads (~250 MB, largest 58 MB) · 4 WebSearch · 1
WebFetch (403) · ~12 file writes/commits. Ran roughly 1 hour 15 minutes wall-clock.
Helper scripts, all namespaced to my own scratchpad (never bare `/tmp`):
`esc.py` · `q.py` · `cal.py` · `agenda.py` · `agenda2.py` · `pdfgrep.py` · `pdftxt.py` · `dl.sh`.

**Commits: five, all by NAMED FILE path** (`notes/w1_pool/london/findings/05_news.md` and
`…/05_news_hunt.md`). **No `git add -A` at any point.**
