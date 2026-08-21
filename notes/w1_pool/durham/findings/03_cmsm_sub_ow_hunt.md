# Hunt record — 03_cmsm_sub_ow (Durham Region: OW/ODSP discretionary + special supports; residential-care/domiciliary-hostel class)

Finder: 03_cmsm_sub_ow (Opus, named by parent). Date 2026-08-21. STATUS: COMPLETE.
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


## Source 4 — the Social Services Business Plan and Budget (the only place the dollars live)

Path in: eSCRIBE single-token search `funeral` (25 docs) and `discretionary` (41 docs) → both hit the
**same** HSSC packages → HEAD each `FileStream.ashx?DocumentId=` before GET (sizes matter: the Finance
and Administration Committee budget packages are **51–61 MB**; the HSSC ones are 4–6 MB) → downloaded
the two small ones and extracted locally with `pypdf`.

| DocumentId | file | bytes | pages | hit pages |
|---|---|---|---|---|
| 3421 | Agenda Package - Health and Social Services Committee_Mar07_2024.pdf | 4,046,774 | 141 | p71 funeral+burial+discretionary; p82 the Summary-by-Program table |
| 1004 | Agenda Package - Health and Social Services Committee_Mar09_2023.pdf | 5,738,345 | 141 | p78 and p88 — same two lines, **2023** budget |
| 1422 | Agenda Package - Health and Social Services Committee_May04_2023.pdf | 4,848,087 | 80 | p59 — Report 2023-SS-5 *Basic Income to Support the Economy* |
| 8122 | Agenda Package - Health and Social Services Committee_Nov06_2025.pdf | 1,386,146 | 37 | the only `diem` hit is **child-care** per diems (Report 2025-SS-6), not a residential per diem — a false lead, closed |
| 4298 | 5.3 Community Supports.pdf (HSSC 3 Oct 2024) | 2,234,578 | 18 | Seniors' Safety Advisor / **Homemakers Program** / Adult Day Programs deck |
| 1959 | 5.2 Adult Protective Services Innovation Partnerships and Housing Stability.pdf | 3,491,540 | 19 | **no** hit on domiciliar/hostel/per diem/residential care/discretionary/funeral/burial |
| 2853 | Item 5.2 Ontario Works Trusteed Youth Program.pdf | 11,314,224 | 12 | same — no hits |

Deliberately **NOT** downloaded: the 50–61 MB Finance and Administration / Special Committee of the
Whole budget packages (DocumentIds 3582, 3539, 1036, 1073, 8535). The Dec 11 2025 package (8535,
50,969,624 bytes) is the 2026 budget and DOES hit `funeral`, `burial`, `discretionary` and `diem` — I
used that hit only as **currency evidence that the budget lines survive into 2026**, not as a source of
figures. Note DocumentIds **8425** and **8503** are returned by the search index but **404** on
FileStream — the index carries ids for documents that are no longer streamable.

⚠ **Caveat carried into the findings file:** the "Summary by Program ($,000's)" table on package p.82 of
DocumentId 3421 has its row LABELS and its numeric COLUMNS in separate PDF text runs, so `pypdf` returns
them as two detached blocks. My row-to-label mapping for the dollar figures is **MEDIUM confidence** and
is flagged as needing a visual re-read. The prose definitions quoted in the findings file are flowing
text and are HIGH.

## Source 5 — Wayback (this is what cracked question B)

- `curl` against the CDX API: `http://web.archive.org/cdx/search/cdx?url=durham.ca*&filter=urlkey:.*hostel.*&collapse=urlkey&fl=timestamp,original,statuscode`
  → **3 rows**, the decisive one:
  `20120730112407 http://www.durham.ca/social.asp?nr=/departments/social/housing/emerg/domiciliary_hostels.htm... 200`
- The companion queries for `domicil`, `residentialcare` and `(funeral|burial)` returned **nothing** —
  and mid-run the Internet Archive started serving its **"Temporarily Offline"** HTML page (a 200 body
  carrying an outage notice, i.e. another blocked-200 variant). **So the `domicil`/`funeral`/`burial`
  CDX results are NOT trustworthy negatives — the service degraded under me. Recorded as INCONCLUSIVE,
  not as absence.** The `hostel` query had already returned before the outage.
- Wayback **replay** still worked: the 2012 page fetched clean (200, 39,235 chars) and is quoted in full
  in the findings file.

## Source 6 — the successor operator's own surface

- `https://www.lakeridgehealth.on.ca/sitemap.xml` → **200, 144,275 bytes**; every `<loc>` is a
  `https://www.lh.ca/...` URL (the org moved domain). Enumerated it for `mental-health`/`housing`.
- `https://www.lakeridgehealth.on.ca/en/ourservices/mental-health.asp` → **404** (legacy `.asp` path;
  post-relaunch, so "URL moved", not "programme ended" — and the sitemap proved it).
- `https://dmhs.ca/` → **200, 155,235 bytes** — the legacy Durham Mental Health Services domain is alive
  and serves the Lakeridge Health DMHS page.
- `https://www.lh.ca/our-services/mental-health-and-addictions/supportive-housing-programs/` → **200,
  54,791 bytes** but the two accordion tiles ("Addictions Supportive Housing Programs", "Residential
  Programs") have **EMPTY bodies** in the served HTML — they are image tiles linking onward. **A
  fetch-only reader stops here and reports nothing.** Reading the raw HTML showed the tiles point at
  `.../durham-mental-health-services/#ResidentialPrograms` — and at a **staging host**
  `lh-016-ca.govstack.com`. Followed the anchor on the LIVE host instead.
- `https://www.lh.ca/our-services/mental-health-and-addictions/durham-mental-health-services/` →
  **200, 155,235 bytes**, and this is where the whole Residential Programs section lives. **This was the
  single highest-yield fetch of the run.**

## Source 7 — 211

- `https://211ontario.ca/search/?q=domiciliary%20hostel` → **200 but 757 bytes of Cloudflare
  "Verification" shell.** `https://r.jina.ai/https://211ontario.ca/search/?q=domiciliary+hostel` →
  **403**, Cloudflare "Just a moment…". **211ontario.ca is unreadable from this environment. Recorded
  as host-blocks-datacentre-egress, NOT as absence.**
- `https://211central.ca/durham-region/` → **200, 17,436 bytes** — readable. Its search is a plain GET:
  `https://211central.ca/durham-region-search-results/?searchLocation=Oshawa&latitude=..&longitude=..&searchTerms=<t>&topicPath=&l=&sd=100&ss=Relevance`.
  Results render server-side inside `id="resultsList"` as `div.record-list-row[data-id]`.
  **⚠ CAP: it returned exactly 20 records for every one of `domiciliary`, `residential care`,
  `room and board`, `rest home` — a round number repeating across unrelated queries, i.e. the
  documented instance cap. It is also visibly OR/fuzzy-matched (`domiciliary` returned home-care
  agencies). A capped, fuzzy query is not an enumeration, so I recorded NO absence from it** and
  handed the cell to 02_211index.
- `https://211central.ca/durham-region-agency-detail-page/?id=91355822&uidps=WHT6064` → 200 but the
  record body is not in that path's HTML. **`https://211central.ca/record/91355822/` → 200, 14,387
  bytes, full record server-side.** That path form is the one to use.

## WebSearch queries run — 4 total, every one with "Ontario" or a disambiguating proper noun

1. `Durham Region Ontario "domiciliary hostel" OR "residential care facility" subsidy per diem social services`
   → **the breakthrough.** Surfaced the Frontenac Youth Services page (2014) naming the programme and
   the 905-666-0831 number, which gave me the CDX target.
2. `Durham Region Ontario social services funeral and burial assistance maximum amount funeral home apply`
   → surfaced three funeral-director pages; **no Durham rate on any of them.**
3. `Lakeridge Health "Durham Mental Health Services" supportive housing residential program Ontario room and board subsidy`
   → surfaced the 211 Central record and confirmed the successor.
4. `"Region of Durham" Ontario Works assisted funeral policy maximum rates funeral directors Ontario 2025`
   → **empty for Durham.** Returned York Region's published policy and St. Thomas–Elgin's, which is
   itself informative: **peer regions publish a funerals policy document and Durham does not.**

## Third-party pages fetched (all LOADED-OK, all read by body)

| URL | status | bytes | what it gave |
|---|---|---|---|
| `https://frontenacyouthservices.org/durham-region-housing-options/` | 200 | 28,208 | the 2014 lead; **contains a misreading of the Region — see the correction in the findings file** |
| `https://www.sensiblechoice.ca/social-services` | 200 | 41,242 | Durham funeral process + 905-666-6240; no rate |
| `https://www.basicfunerals.ca/social-services` | 200 | 71,577 | the Proof-of-Death-certificate withholding rule; generic |
| `https://cremationcare.ca/119/Government-Benefits.html` | 200 | 10,922 | CPP death benefit only; **no Durham content** — dead end |
| `https://ecofuneral.ca/82/Municipal-Funding.html` | 200 | 11,325 | Durham "Central Intake 905.428.8982 / 1.877.678.6333, Mon–Fri 8–4"; **no rate** |

## VERIFIED ABSENCES — each with grain, method and source

1. **No public durham.ca page publishes any dollar amount or eligibility threshold for any OW
   discretionary benefit.** *Grain:* the live durham.ca content tree. *Method:* full sitemap
   enumeration (2,407 URLs) + raw-HTML accordion extraction of all eight Additional Benefits panels.
   *Source:* `durham.ca/sitemap.xml` + `/living-here/ontario-works-social-assistance/additional-benefits/`.
2. **No durham.ca page exists for domiciliary hostels / residential care / rest homes / housing with
   supports.** *Grain:* same. *Method:* keyword scan of all 2,407 sitemap URLs for
   `domicil|hostel|rest-home|residential-care|lodging|boarding`. All zero.
3. **The words `domiciliary`, `hostel` and `hostels` appear in ZERO Durham Region council or committee
   documents.** *Grain:* the eSCRIBE full-text corpus, ~2021 sparse / Dec 2022 dense → 21 Aug 2026.
   *Method:* single-token POSTs to `GetSearchData.asmx/GetSearchMeetingData`, after establishing
   empirically that the index rejects quoted phrases, OR-matches multi-word queries, and does not stem.
   *Source:* `pub-durhamregion.escribemeetings.com`.
4. **`prosthetic`, `prosthetics`, `orthotic`, `orthotics` and `dentures` appear in ZERO documents in the
   same corpus** (`denture` singular = 9, all Council Information Package items). *Same grain/method.*
   **This is an absence of the WORD in council business, NOT evidence the benefit is unavailable** —
   s.59 discretionary benefits are administered case-by-case and never appear in council minutes.
5. **No agenda item in 30 Health and Social Services Committee meetings (Dec 2022 → Jun 2026) is titled
   for a discretionary-benefits policy, a funeral/burial rate schedule, or a residential-care per
   diem.** *Grain:* that committee, that window. *Method:* full enumeration via the portal's
   `PastMeetings` JSON API + all 30 HTML agendas parsed for attachments (147) and item descriptions
   (180). *Caveat:* Social Services reports also go to Committee of the Whole and Finance and
   Administration Committee, which I did **not** enumerate item-by-item — so this absence is at the
   HSSC grain only.
6. **No published Durham funeral/burial maximum exists on any surface I reached** — durham.ca, the 2023
   and 2024 budget books, four funeral-industry pages, and four WebSearch queries. *Method:* all of the
   above. **Peer regions (York, St. Thomas–Elgin) publish theirs; Durham does not.**

## Things I could NOT settle — named, not glossed

1. **Whether an ODSP recipient can obtain discretionary benefits from Durham, and how.** durham.ca says
   OW clients only; the budget book defines the funeral line as excluding OW *and* ODSP recipients.
   Contradictory framing vs. my task brief. **Needs a phone call.**
2. **Whether the Region of Durham still funds any residential-care/domiciliary-hostel per diem**, or
   whether that money moved into the Homelessness Prevention Program / Regional Investment in
   Homelessness Supports lines, or out to Ontario Health with the DMHS→Lakeridge Health merger.
3. **Any per-diem rate or comfort/personal-needs allowance.** Not published anywhere. The nearest
   published statement is 211's "rents aligned with social housing rates".
4. **The Durham funeral maximum**, and which of three published intake numbers is correct.
5. **The Homemakers Program's eligibility and funding** — the HSSC deck slide (DocumentId 4298) is
   headings-only ("Background / Goals / Eligibility / Assessment / Funding") with no text layer beneath,
   and durham.ca has no Homemakers page in the sitemap.

## Sub-agents spawned

**NONE.** My task explicitly forbade it and I did not spawn any.

## "I ran out of search"

**No — I did not run out of search.** I used **4 WebSearch calls** of the ~12 my task allowed, and the
sweep converged on its own: the decisive evidence came from sitemap enumeration, the eSCRIBE
`.asmx` endpoint, Wayback CDX+replay, and the operator's own sitemap — none of which cost search budget.
The remaining unknowns (above) are not search-solvable; they need a phone call to Durham Social
Services and to 905-666-0831.

## Effort

**~55 tool calls**, of which 4 WebSearch and ~50 curl/python via Bash. Roughly 75 minutes.
Scratchpad (helpers `esearch.py`, `tot.py`, `mtgs.py`; artefacts `hssc_items.txt`,
`hssc_attachments.txt`, extracted PDF text) at
`/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/dur_ow/`.

## Reusable technique worth promoting to the runbook

**Durham Region's council corpus is fully searchable without a browser and without WebSearch budget:**
```
POST https://pub-durhamregion.escribemeetings.com/GetSearchData.asmx/GetSearchMeetingData
Content-Type: application/x-www-form-urlencoded; X-Requested-With: XMLHttpRequest
sEcho=1&iColumns=1&iDisplayStart=0&iDisplayLength=40&mDataProp_0=&searchText=<TOKEN>
 &filterbyMeetingTypeIds=&filterbyMeetingTypeNames=&filterByDate=
 &filterByMeetingDocumentTypes=&filterByExtensions=&filterByLanguage=
 &includeConflicts=false&includeComments=false
```
plus `POST /MeetingsCalendarView.aspx/PastMeetings?Year=YYYY` with
`{"type":"<Committee Name>","pageNumber":n}` to enumerate meetings, and
`/Meeting.aspx?Id=<guid>&Agenda=Agenda&lang=English` for a server-side agenda whose attachments carry
their real report titles in `data-original-title`. **Any Ontario municipality on eSCRIBE
(`pub-<name>.escribemeetings.com`) has the identical endpoints.** Rules learned the hard way:
**single tokens only** (quotes → 0, multi-word → OR-matched garbage), **no stemming** (probe singular
AND plural), **HEAD before GET** (packages run to 61 MB and some indexed ids 404).
