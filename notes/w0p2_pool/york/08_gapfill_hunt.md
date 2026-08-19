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
