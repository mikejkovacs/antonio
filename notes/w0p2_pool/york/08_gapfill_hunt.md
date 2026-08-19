# York Region — FINDER 08 (THE GAP-FILLER) — HUNT RECORD
Run 2026-08-19. Not a modality: the named list of work finders 01–07 identified but did not reach,
run on a fresh WebSearch budget.

STATUS: IN PROGRESS — written early per brief v1.13, re-saved as the hunt proceeds.

## 0. ⭐ METHOD UNLOCK — I FOUND eSCRIBE'S TWO UNDOCUMENTED JSON ENDPOINTS. This is the reusable win.

Finder 05 called enumerating York's agenda calendar "the highest-yield remaining step" and estimated it
as expensive. **It is not expensive. The portal has two JSON APIs that answer to plain `curl`.**

**(a) MEETING ENUMERATION — `POST /MeetingsCalendarView.aspx/PastMeetings?Year=<YYYY>`**
```
curl -s -A "<browser UA>" -X POST -H "Content-Type: application/json; charset=utf-8" \
  -d '{"type":"Committee of the Whole - Week 1","pageNumber":1}' \
  "https://yorkpublishing.escribemeetings.com/MeetingsCalendarView.aspx/PastMeetings?Year=2026"
```
Returns JSON `{d:{Meetings:[…],TotalCount:n}}` — meeting GUID, date, location, and every attached
document's `FileStream.ashx?DocumentId=` URL. Paginate with `pageNumber`. The `type` strings are the
committee names, and **the complete committee list is scrapable from the calendar page's `Expanded=`
hrefs** (`curl "https://yorkpublishing.escribemeetings.com/?Year=2026"` → grep `Expanded=`).
York's committees: Regional Council · Committee of the Whole Week 1/Week 2 · **Housing and Homelessness
Committee** · **Human Services Planning Board** · **Accessibility Advisory Committee** · Board of Health ·
Housing York Inc · Housing Affordability Task Force · Audit · Debenture · Governance Task Force ·
Planning Advisory · Agriculture · YRRTC · YTN · Council Subject Indexes.

**(b) FULL-TEXT SEARCH — `GET /GetSearchData.asmx/GetSearchMeetingData`** (DataTables server-side).
Required params, and **two of them are undocumented and return HTTP 500 if omitted**:
`sEcho, iDisplayStart, iDisplayLength, searchText, filterbyMeetingTypeIds, filterbyMeetingTypeNames,
filterByDate, filterByMeetingDocumentTypes, filterByExtensions, filterByLanguage,
includeConflicts, ` **`includeComments`** ← the 500 says `Missing parameter: includeComments`.
Returns `iTotalRecords` + HTML rows carrying `FileStream.ashx?DocumentId=` links.
⚠ **It OR-matches** — `home repair program` returned 1,456 records. Double-quote the phrase.

**(c) AGENDA ITEM TITLES — `GET /Meeting.aspx?Id=<GUID>&Tab=agenda`, and you MUST follow the redirect.**
Without `-L` it returns a 566-byte "Object moved" stub — **a fetch-only agent that does not follow the
302 records this page as empty.** With `-L` it resolves to `…&Agenda=Merged&lang=English` and returns
~250 KB of the full agenda: every section, every report title, every recommendation paragraph, and the
`filestream.ashx?DocumentId=` for each attachment.

**What this cost:** 87 meetings (2024·2025·2026 × 10 committees) enumerated and all 87 agendas
downloaded and text-extracted in **3 scripted calls, ~4 minutes, ZERO WebSearch**. It yields a
**1,186-title index of every report and attachment York Regional Council saw in 2024–2026.**
Local: `<scratchpad>/f08/mtg/*.txt`, index `<scratchpad>/f08/all_titles.txt`.

**→ RUNBOOK: this generalises. eSCRIBE hosts Newmarket, Aurora, King, Georgina, Whitchurch-Stouffville
and many other Ontario councils. The same three endpoints should be tried FIRST on any eSCRIBE area.**

(sections below filled as the hunt proceeds)

---

## 0b. ⭐ THE SECOND METHOD UNLOCK — york.ca IS A DRUPAL SITE AND IT PUBLISHES A COMPLETE SITEMAP

`https://www.york.ca/sitemap.xml` is a sitemap INDEX; the content is in `?page=1` and `?page=2`.
Together: **3,292 URLs, `lastmod 2026-08-19T10:00:11-04:00`** — i.e. regenerated the morning of this run.

**This is the single highest-value artefact for York and every finder before me was probing paths by
hand.** It contains, enumerable in one grep:
- the whole `/support/` tree (Ontario Works · financial assistance · housing · children's services ·
  newcomer · seniors · street outreach) including **92 individual subsidised-housing location pages**
- the whole `/health/` tree including **`/health/seniors-services/adult-day-programs`**, which turned
  out to be an 18+ program with ABI and aphasia streams
- **a `/resource/` namespace with 582 documents** — the Region's real document library, where the
  Funerals/Burials handbook and the Vision Care Fee Schedule live. Each `/resource/<slug>` **302s
  straight to the PDF at `/media/<id>/download`**, so you get the id for free.

**→ RUNBOOK: try `<municipality>.ca/sitemap.xml` FIRST on every area.** Measured this run:
`york.ca` 200 · `markham.ca` 200 · `king.ca` 200 · `townofws.ca` 200 · `eastgwillimbury.ca` 200 ·
`richmondhill.ca` 200 · **`georgina.ca` 404** · **`vaughan.ca` 403**. Six of eight, free, no search.

⚠ **What does NOT work:** york.ca's own search. `/search?keys=…` returns a JS shell (identical
194 KB for every query — the tell is the constant byte size). The real backend is Drupal Views AJAX
(`POST /views/ajax`, `view_name=searchstax_solr`, param named `search` not `keys`, autocomplete at
`/search_api_autocomplete/searchstax_solr`). **I could not get it to return rows** and stopped —
the sitemap is a better enumeration anyway. Recorded so the next agent does not spend the same calls.

## 1. What I did, item by item, and what it cost

| # | Task | Outcome | Cost |
|---|---|---|---|
| 1 | Enumerate the eSCRIBE agenda calendar, CHS 2024→today | ⭐ **DONE — 87 meetings, all 87 agendas extracted, 1,186-title index** | 3 scripted calls, **0 WebSearch** |
| 2 | Grant-recipient lists | ⭐ **DONE by sub-agent A** (+ I pulled the Council report myself and found the delegated-authority clause and the 2026-12-31 cliff) | A: 37 calls / 8 WebSearch. Me: 3 |
| 3 | Non-dental discretionary benefits | ⭐ **DONE** — Breast Pump sourced · funerals/burials (11-page May 2025 handbook, all rates) · vision (full fee schedule) · the mandatory/discretionary appeal rule in York's own words · the rest a method-named absence | ~12 calls, **0 WebSearch** |
| 4 | `prog_york_home_repair_program` | ⭐ **SETTLED as an absence on three enumerations**, no guessed URLs | ~6 calls, **0 WebSearch** |
| 5 | Georgina Island CP funding + CP eligibility prose | ⭐ **DONE** — the council memo FOUND, **$1M** recovered, "no official response as of September 19, 2025", Appendix A's five streams quoted, plus a new program (Bridging Gaps) | ~6 calls, **0 WebSearch** |
| 6 | The five snow/windrow municipalities | ⭐ **DONE — all five named**, plus two confirmed universal and one honest non-answer | ~8 calls, **0 WebSearch** |

**⚠ I DID NOT RUN OUT OF WEBSEARCH BUDGET. I did not use a single WebSearch call myself.**
The entire finder ran on sitemap enumeration, undocumented JSON endpoints and direct URL probing.
Sub-agent A used 8. **Tree total: 8 WebSearch against a ~200 ceiling.** This sweep is converged on the
six named items; it is not truncated by search. What limited it was the **concurrency ceiling** and a
**host sleep**, not budget.

## 2. Every URL I hit, and what it returned

**eSCRIBE (`yorkpublishing.escribemeetings.com`)** — all via `curl` + browser UA; **WebFetch 403s the
whole host**, as finder 05 recorded.
| URL / endpoint | Result |
|---|---|
| `/?Year=2026` and `/meetingscalendarview.aspx?Year=2026&Expanded=<committee>` | 200, ~313 KB — the committee list, but the meetings themselves are JS |
| `POST /MeetingsCalendarView.aspx/GetCalendarMeetings?Year=…` with `{}` | **500** — needs `calendarStartDate`/`calendarEndDate`; I used PastMeetings instead |
| `POST /MeetingsCalendarView.aspx/PastMeetings?Year=…` `{"type":…,"pageNumber":…}` | ✅ **200 JSON** — 87 meetings across 3 years × 10 committees |
| `GET /Meeting.aspx?Id=<GUID>&Tab=agenda` **without `-L`** | ⚠ **566-byte "Object moved" stub** — the silent-failure case |
| `GET /Meeting.aspx?Id=<GUID>&Tab=agenda` **with `-L`** | ✅ 200, ~250 KB full merged agenda |
| `GET /GetSearchData.asmx/GetSearchMeetingData` missing `includeComments` | **500 `Missing parameter: includeComments`** |
| same, complete | ✅ 200 JSON; `"Home Repair Program"` → **1 record** · `"Community Paramedicine"` → 77 · `"Subject Index"` → 115 |
| `filestream.ashx?DocumentId=` **49390** (CIF report) | ✅ 200, 292,032 B, 8 pp |
| **49391** (CIF Framework) | ✅ 200, 169,956 B, 3 pp |
| **48012** (Georgina Island memo) | ✅ 200, 235,663 B, 7 pp |
| Subject Indexes **51287 (C)**, **51290 (H)**, **51289 (G)** | ✅ 200, 49/29/19 pp |
| Subject Indexes **50731 (A)**, **50728 (D)**, **50716 (P)**, **51233 (S)** | ⚠ **returned HTML, not PDF** — the host throttles a rapid burst. Not a block; retry with a delay |

**york.ca** — all `curl` + browser UA, all 200 unless noted.
`sitemap.xml` (index, 548 B) · `sitemap.xml?page=1` (653,778 B) · `?page=2` (400,957 B) · `robots.txt` ·
`/support/ontario-works` · `/support/ontario-works/financial-assistance-and-other-benefits` ·
`/support/ontario-works/appealing-decisions` · `/support/ontario-works/ontario-works-resources` ·
`/support/ontario-works/moving-towards-employment` · `/support/street-outreach` ·
`/health/dental/dental-care-clinics-children` · `/health/paramedic-services` ·
`/health/seniors-services/adult-day-programs` · `/resource/funerals-burials-and-cremations-policy`
→ 302 → `/media/96421/download` (376,916 B PDF) · `/resource/vision-care-fee-schedule-0` → 302 →
`/media/108786/download` (352,659 B PDF) · `/resource/2022-disability-york-region` → 302 →
`/media/122996/download` (334,001 B PDF, downloaded, **not read** — out of budget).
**`/sitemap`** → **404**. **`/search?keys=…`** → 200 but a JS shell for every query (see §0b).

**Municipal sitemaps:** `markham.ca` 200 (117 KB) · `king.ca` 200 (438 KB) · `townofws.ca` 200 (158 KB) ·
`eastgwillimbury.ca` 200 (44 KB) · `richmondhill.ca` 200 (105 KB) · **`georgina.ca` 404** ·
**`vaughan.ca` 403**.
**Municipal pages:** `eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx`
200 · `richmondhill.ca/en/living-here/windrow-clearing-program.aspx` 200 ·
`king.ca/SnowRemoval` 200 · `king.ca/…/news-releases/senior-snow-removal-assistance-program` 200 ·
`markham.ca/neighbourhood-services/roads-sidewalks/winter-road-services` 200 (⚠ the program is in a
**collapsed accordion** — the visible text is only a pointer to it) ·
`townofws.ca/live/roads-parking-and-traffic/winter-roads/snow-plowing/` 200.

## 3. Blocks, and how I got round each

| Block | Resolution |
|---|---|
| WebFetch 403s the entire eSCRIBE host | ✅ `curl` + browser UA throughout — never used WebFetch on it |
| `Meeting.aspx` returns a 566-byte "Object moved" stub | ✅ **follow the 302** (`curl -L`). ⚠ **This is a silent-failure bug** — a fetch-only agent records the page as empty |
| eSCRIBE search 500s | ✅ the error names the missing parameter: `includeComments` |
| eSCRIBE search OR-matches (`home repair program` → 1,456 hits) | ✅ **double-quote the phrase** → 1 hit. ⚠ Treat an unquoted eSCRIBE search as noise, never as an enumeration |
| Four Subject-Index PDFs came back as HTML | ⚠ **NOT RESOLVED** — burst throttling. C, G and H were enough for my questions; A/D/P/S remain unread and would repay a retry with a delay |
| york.ca `/search` is a JS shell | ⚠ **NOT RESOLVED** — I could not make the Views-AJAX backend return rows. **Routed around it via the sitemap**, which is a better enumeration |
| `georgina.ca/sitemap.xml` 404 · `vaughan.ca/sitemap.xml` 403 | ⚠ **NOT RESOLVED.** Vaughan is carried on finder 05's sub-agent's evidence; **Georgina is recorded as NOT SETTLED, not as an absence** |
| Markham's program is in a collapsed accordion | ✅ my extractor takes the whole `<main>` text, not `innerText`, so the accordion body came through. A `main`-innerText grab returns only the pointer sentence |
| `/resource/<slug>` returns raw PDF bytes to a text extractor | ✅ save to disk and read with `pypdf`; the effective URL after `-L` gives the durable `/media/<id>/download` |

## 4. VERIFIED ABSENCES — each with the METHOD named

1. **York Region runs no Home Repair / home-accessibility / home-renovation program.**
   METHOD: three complete Region-published indexes — (a) the Region's own `sitemap.xml`,
   `lastmod 2026-08-19T10:00:11-04:00`, **all 3,292 URLs dumped and grepped**; (b) the **582-document
   `/resource/` library** enumerated from it; (c) **York Regional Council's own "H" Subject Index for
   the whole term, "Nov. 17, 2022 to Jun. 25, 2026"** (DocumentId 51290, 29 pp). Plus a keyword pass
   over the **1,186 report titles** I enumerated from all 87 agendas 2024–2026, and an eSCRIBE
   exact-phrase search returning **one** document (COW package 2023-04-13) and nothing after.
   ⚠ **NOT established: a termination date, or any Region statement that it ended.** → PHONE.
2. **York Region publishes no page or document for hearing aids, prosthetics/orthotics, the ADP
   consumer share, medical transportation, a guide-dog benefit, or employment-related expenses.**
   METHOD: the OW benefits page names exactly four benefits; the OW document library is exactly three
   documents; the full sitemap and the 582-item `/resource/` index contain nothing else in the class.
   ⚠ **This is an absence of PUBLICATION, not of entitlement.** Do not tell a family York does not fund
   them. → PHONE.
3. **York Region publishes no public Community Paramedicine page at all.** METHOD: the full sitemap —
   `/health/paramedic-services/` has exactly five children and **no york.ca URL anywhere contains
   "community paramedic"**. The only public description is Appendix A of a council memo. → PHONE.
4. **No published outcome for the $1M Georgina Island proposal exists in the Council record.**
   METHOD: Council's **"C" Subject Index for Nov. 17 2022 – Jun. 25 2026** carries exactly one entry —
   *"community paramedicine … and Chippewas of Georgina Island First Nation, Memo 2025 Oct: H.1.1"* —
   and no later item; corroborated by the memo's own *"As of September 19, 2025, there has been no
   official response"*. **Phrase it as "no decision published through the Council record to June 2026",
   not as "pending".**
5. **No program in Antonio's York set was dissolved, closed, renamed or permanently defunded
   2024–2026.** METHOD: the enumerated 1,186-title index, not a sample. This upgrades finder 05's §4
   item 4 from a search-based negative to an enumeration-based one.
6. **Richmond Hill's and Whitchurch-Stouffville's windrow clearing is UNIVERSAL, not disability-gated.**
   METHOD: each municipality's own program page, loaded. Richmond Hill: *"50,000+ local, residential
   driveways"*, the only resident action is opting **out** (deadline Nov 15, and you cannot opt back in).
7. **⚠ NOT AN ABSENCE — NOT SETTLED: Georgina's snow assistance.** `georgina.ca/sitemap.xml` 404s and I
   did not drive the site in a browser. **Record nothing either way.**

**Wayback / CDX:** I did not use it. Nothing here rests on an archive date. (Finder 05's CDX result on
`york.ca/homerepair` is cited as its evidence, not re-run by me. The Internet Archive was reported
"temporarily offline" earlier in this session and I did not re-test it.)

## 5. Sub-agents — DECLARED

**Sub-agent A — "York Region grant-recipient lists" (model: opus, one level deep, spawned no children). RAN.**
- **Asked for:** the Region's community investment / community grants / homelessness and housing grant
  allocations; every disability-serving recipient with what it was funded to do, for how much, for what
  period; plus Special Needs Resourcing and transfer-payment agency lists.
- **Returned:** 8 recipient lists across 2023/2024/2025, ~40 disability-serving agencies, three verified
  absences with methods named, and the `ldayr.org` hijack flag. **37 tool calls, 8 WebSearch, ceiling
  not hit.** ⚠ It was killed by the host sleep partway through — its file stops after the 2024 table
  and its sections 3+ (2023 detail, HPP/COCHI/OPHI, agency contacts, full hunt record) were never
  written.
- **File read back off disk by me** (191 lines): `notes/w0p2_pool/york/08_sub_a_grants.md`. ✅
- ⚠ **One of its method claims is wrong and I refuted it:** it states *"eSCRIBE has no public search
  endpoint"*. It has two (§0). Its Council-record coverage is therefore a sample, not an enumeration.

**Sub-agent B — "York discretionary benefits + windrow" — ⛔ REFUSED, NEVER RAN.**
Spawn refused with *"Concurrent subagent limit reached. You can run 20 subagents at once. Do not
retry."* Per the standing instruction I **did not retry and did not drop the scope — I executed both
of B's tasks myself** (ITEM 3 and ITEM 6 above, which produced the funerals handbook, the vision fee
schedule, the appeal rule, the Breast Pump source and all five snow municipalities).
**So: 1 of 2 permitted sub-agents ran; the second's work was done in-house.**
This is the sixth refused spawn in this sweep — **the concurrency ceiling, not the search ceiling, has
been the binding constraint all run.**

## 6. Interruption

A host sleep at ~16:09 killed this session's agents. **My output files did not exist at that moment**
— I was mid-enumeration and had written only the hunt record's §0. A peer session flagged it, I wrote
all three files immediately from context, and re-saved after every subsequent step. **Nothing was
lost**, but only because §0 had already been written and the scratchpad artefacts were on disk.
**Re-confirming brief v1.13's write-early rule: it is the difference between a survivor and a loss.**

## 7. Tool-call count and duration

**My own: ~62 tool calls** — ~40 Bash (curl/python/pypdf/grep), 5 Read, 6 file writes/appends,
1 ToolSearch, 2 Agent spawns (1 succeeded, 1 refused), **0 WebSearch**, **0 WebFetch**.
Sub-agent A: 37 (8 WebSearch). **Tree total ≈ 99 tool calls, 8 WebSearch.**
Wall clock ≈ 55 minutes including the host-sleep interruption.

**Local artefacts** (scratchpad `…/157f8832-…/scratchpad/f08/`):
`mtg/` — 87 extracted agendas · `all_titles.txt` — the 1,186-title index · `meetings.pkl` — the meeting
enumeration · `york_urls.txt` — all 3,292 york.ca URLs · `es.py`, `mtglinks.py`, `getp.py` — the
reusable eSCRIBE/Drupal harnesses · `d49390/49391`, `gi48012`, `si_C/G/H` — extracted PDFs ·
`funerals-burials-and-cremations-policy.txt`, `vision-care-fee-schedule-0.txt`.
None committed — the URLs plus the quoted extracts are the durable record.
