# Hunt record — 03_cmsm_sub_ow (Durham Region: OW/ODSP discretionary + special supports; residential-care/domiciliary-hostel class)

Finder: 03_cmsm_sub_ow (Opus, named by parent). Date 2026-08-21. STATUS: IN PROGRESS.
Sub-agents spawned: **NONE** (my task forbids it).

## Tooling / method

- Every fetch: `curl -s -L --compressed -A '<Chrome 126 UA>'`. Every 200 read by body, not status.
- durham.ca is Umbraco; collapsed accordion panels ARE in the raw HTML — I extracted `id="site-content"`
  and stripped tags rather than trusting rendered text.
- WebSearch used sparingly (budget shared across agent tree). Running count recorded at the bottom.

## Source 1 — durham.ca sitemap enumeration (no search budget)

`https://www.durham.ca/sitemap.xml` → **200, 66,161 bytes, 2,407 <loc> URLs.**

Keyword sweep over the 2,407 URLs (case-insensitive):
- `domicil` → **0 URLs**
- `hostel` → **0 URLs**
- `rest-home` / `residential-care` → **0 URLs**
- `funeral` / `burial` / `bereav` → **0 URLs**
- `discretionary` / `special-support` → **0 URLs**
- `eyeglass` / `prosthe` / `orthotic` → **0 URLs**
- `dental` → 7 URLs, ALL under `/health-and-wellness/dental-and-oral-health/` (public-health oral
  health, not the OW discretionary benefit)
- Social-assistance URL set = 7 content pages (listed below) + 4 news posts about the Oshawa OW office.

So: **durham.ca has no public page at all for discretionary benefits amounts, funerals/burials, or a
residential-care/domiciliary-hostel per diem.** (Grain: the Umbraco sitemap, which covers content pages
+ 813 by-law pages + news posts. It does NOT enumerate `/media/...` PDFs, so this is not yet a settled
absence — see the council-report leg below.)

## Source 2 — the Ontario Works pages themselves (all LOADED-OK, bodies read)

| URL | status | bytes |
|---|---|---|
| `https://www.durham.ca/living-here/ontario-works-social-assistance/` | 200 | 34,854 |
| `.../additional-benefits/` | 200 | 24,967 |
| `.../supports-in-the-community/` | 200 | 24,205 |
| `.../income-and-employment-supports-division-programming/` | 200 | 25,044 |
| `https://www.durham.ca/living-here/housing-and-homelessness/homelessness-supports/homelessness-support-services/` | 200 | 24,945 |
| `https://www.durham.ca/living-here/housing-and-homelessness/housing-supports/` | 200 | 27,218 |
| `https://www.durham.ca/health-and-wellness/deceased-management/` | 200 | 18,410 |

**CORRECTION to my task brief.** The parent's task says the Additional Benefits page "names eight
categories" including "Funeral and burial". It does not. The eight accordion panels, read out of the
raw HTML, are: **Dental · Prescription medication · Vision · Diabetic supplies, surgical supplies or
dressings · Education · Recreation subsidy programs · Travel and transportation for medical purposes ·
Extended health benefits.** There is **no funeral/burial accordion** and no moving-costs, prosthetics,
ADP-co-payment, or hearing-aid panel. Verbatim from the page body:
> "Depending on your situation, you may be eligible for more benefits through Ontario Works.
>  **To receive additional benefits, you must already be an Ontario Works client.**"
That sentence is the single most load-bearing eligibility fact on the page (see findings file).

`/health-and-wellness/deceased-management/` is **NOT** a funeral-cost page — it is Health Department
regulatory content (disinterment notification under the Funeral, Burial and Cremation Services Act;
management of corpses with 7 named communicable diseases). Not a benefit. Recorded so nobody re-walks it.

## Source 3 — the council-report layer (the real yield)

`https://apps.durham.ca/MinutesAgendaSearch` → **502** on the bare path; with a trailing slash it 200s
but the BODY is the legacy "Page Not Found - Region of Durham" template. Classic blocked-200 variant —
recorded as dead, not as a search surface.

`https://calendar.durham.ca/` is a *community events* calendar (431KB), not the agenda portal.
`https://calendar.durham.ca/meetings` (200, 210KB) exposes the real portal:
**`https://pub-durhamregion.escribemeetings.com`** (eSCRIBE).

### The eSCRIBE full-text search endpoint (no WebSearch cost)

Read out of the portal's own `searchData()` JS: DataTables server-side source
`POST /GetSearchData.asmx/GetSearchMeetingData`, form-encoded, with `searchText` plus
`filterbyMeetingTypeIds / filterByDate / filterByMeetingDocumentTypes / filterByExtensions /
filterByLanguage / includeConflicts / includeComments`. Driven directly with curl. Helper:
`esearch.py` in my scratchpad.

**Index behaviour, established empirically (this matters for every absence below):**
- **Quoted phrases return 0** — `"discretionary benefits"` → TOTAL=0, `"domiciliary hostel"` → TOTAL=0.
  Quotes are not supported; they are treated as literal characters. NOT an absence.
- **Multi-word queries are OR-matched and date-sorted, not relevance-ranked** — `personal needs
  allowance` → 933, `rest home` → 961, `boarding home` → 956, i.e. essentially the whole corpus.
  Multi-word totals are meaningless. **Only single-token totals are evidence.**
- **No stemming** — `denture` → 9 but `dentures` → 0. Singular and plural must both be probed.
- **Corpus date range**: paging `residential care` to the tail returns Dec 2022 meetings as the oldest
  dense stratum, plus a few stragglers back to **May 2021**. So the eSCRIBE grain is
  **~2021 (sparse) / Dec 2022 (dense) → 21 Aug 2026.**

### Single-token totals (each one a separate POST; all verified against the corpus above)

| token | hits | token | hits |
|---|---|---|---|
| `domiciliary` | **0** | `hostel` | **0** |
| `hostels` | **0** | `orthotic` / `orthotics` | **0** / **0** |
| `prosthetic` / `prosthetics` | **0** / **0** | `dentures` | **0** |
| `per-diem` | 0 (hyphen tokenised) | `denture` | 9 |
| `eyeglasses` | 2 | `optical` | 5 |
| `discretionary` | 41 | `caseworker` | 11 |
| `diem` | 15 | `wheelchair` | 31 |
| `funeral` | 25 | `burial` | 30 |
| `interment` | 5 | `cremation` | 5 |
| `ODSP` | 48 | `subsidy` | 139 |

### Health and Social Services Committee — full agenda-item enumeration

Drove the portal's own `POST /MeetingsCalendarView.aspx/PastMeetings?Year=YYYY` JSON API
(`{"type":"Health and Social Services Committee","pageNumber":n}`) for 2021–2026 → **30 meetings**,
Dec 2022 → Jun 2026. Fetched all 30 HTML agendas (`/Meeting.aspx?Id=<guid>&Agenda=Agenda&lang=English`,
3.8 MB total) and extracted **147 attachment records** and **180 distinct agenda-item descriptions**.

**No agenda item in that 30-meeting run is titled "Discretionary Benefits", "Funeral and Burial",
"Residential Care", "Domiciliary Hostel" or "Housing With Supports".** Full item list kept at
`hssc_items.txt` in my scratchpad. Leads pulled out of it are listed in the findings file.

## Blocks and how I got round them

- `apps.durham.ca/MinutesAgendaSearch` 502 / blocked-200 legacy 404 body → replaced by the eSCRIBE
  `GetSearchData.asmx` endpoint read out of the portal's own JS. Fully worked round.
- eSCRIBE `SearchResult.aspx`, `Search.aspx`, `Documents.aspx`, `/api/Search` → all real 404s
  (ASP.NET "The resource cannot be found"). The `.asmx` endpoint is the only search surface.
- Some `FileStream.ashx?DocumentId=` ids returned by search 404 (e.g. 8425, 8503) while siblings 200 —
  the search index carries ids for documents that are no longer streamable. Always HEAD before GET.

## Tool-call count so far: ~30. Search budget used so far: 0 WebSearch calls.
