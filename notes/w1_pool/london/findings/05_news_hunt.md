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
