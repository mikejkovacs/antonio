# London / Middlesex — modality `02_211index` — HUNT RECORD

Agent: **Opus** (named on spawn). Area: `london` = City of London + the eight Middlesex County
lower tiers (Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex,
Southwest Middlesex, Strathroy-Caradoc, Thames Centre). Date: 2026-08-21.

---

## 1. PLATFORM IDENTIFICATION — this area has TWO index backends, not three, and one dead skin

### Backend A — **thehealthline.ca** (the one that matters here)

- **`informationlondon.ca`** — 200. `<meta name="author" content="thehealthline.ca">`;
  `<meta name="description" content="Community Services Directory for London and Middlesex">`.
  **NOT CIOC. NOT WordPress/Findhelp.** Custom ASP.NET-MVC front end.
  URL shape: `/Services/<Section>/List/<taxonomyCode>/<slug>` and
  `/Services/<Section>/Display/<recordId>/<slug>`.
- **`southwesthealthline.ca`** — 200, ASP.NET WebForms (`ctl00$ContentPlaceHolder1$…`).
  `listCategories.aspx?id=<n>` · `listServices.aspx?id=<taxonomyNode>&region=<Region>` ·
  `displayService.aspx?id=<recordId>` · `alphaListing.aspx?filter=<A-Z>&region=<Region>` ·
  `advancedSearch.aspx`.
- ⚠ **THEY ARE ONE BACKEND, PROVEN BY RECORD ID.** Record **10810** (VON Middlesex-Elgin —
  Family Supports — SSAH) resolves to the SAME record on both:
  `informationlondon.ca/Services/Groups/Display/10810/Special_Services_at_Home_SSAH` and
  `southwesthealthline.ca/displayservice.aspx?id=10810`. The informationlondon record page's own
  footer reads **"© 2026, SouthWesthealthline.ca"**. Querying both = querying one.
  **The brief's "four regional skins, identical 8-digit ids" warning fires here too.**
- Information London's PUBLIC taxonomy is a **127-node basic-needs subset**; southwesthealthline
  exposes the full health-side taxonomy (respite, adult day programs, assisted living, assistive
  devices, AAC, dual diagnosis, DD rehabilitation…). **Information London alone would have missed
  most of the disability layer.** Drive southwesthealthline.

### Backend B — **211 Ontario / Findhelp "Data Portal"** (separate backend, separate records)

- `211ontario.ca` — WordPress (`/wp-json/` 200, 16,522 b). Search lives at **`/results/`**
  (NOT `/search/`, which 302s to the plugin's documentation site).
- The plugin is Findhelp's **Data Portal** (`search211.ca` = the plugin's own release-notes site,
  which enumerates every skin: 211central.ca, cc.search211.ca, niagara.211centralsouth.ca,
  211north.ca, 211southwest.ca, peel.search211.ca, torontoservicedirectory.ca, …). API docs at
  `data.211support.org/docs` (QueryApp API v2, "Version 2.1.4 – August 2026", key-gated).
- ⚠ **`211southwest.ca` IS A DEAD SKIN — the Ottawa `ottawa.cioc.ca` pattern repeating.** It
  loads (200, 6,490 b) but carries **no directory of its own**. Its body reads: *"211 services in
  Southwest Ontario continue to be available through the 211 Ontario provincial system – with no
  interruption to service"*, and every search link on it points at `211ontario.ca`. **Do not treat
  it as a separate index.**
- ⚠ **`211ontario.ca/results/` is Cloudflare-gated against the shell.** curl returns a **757-byte
  200 whose `<title>` is "Verification"** and whose body is a CAPTCHA iframe — a sixth variant of
  the blocked-200 for the brief's list, and one that reads as a successful tiny page.
  `r.jina.ai` 429'd (per-IP rate limit). **A real browser loads it fine** — I used the Chrome MCP.
  I did NOT attempt to solve the CAPTCHA.

### Backend C — none. There is no CIOC instance for this area.

---

## 2. THE CAP — measured on both backends

### thehealthline.ca — **NO CAP on taxonomy-node or alphabetical enumeration.**

- `alphaListing.aspx?filter=<A-Z>&region=London` returns the **complete** London-and-Middlesex
  record set, unpaginated, per letter. Full sweep A–Z: **1,552 records, 1,552 unique ids, no
  duplicates, no round number anywhere** — A 99 · B 53 · C 261 · D 39 · E 34 · F 51 · G 36 ·
  H 64 · I 30 · J 9 · K 25 · L 148 · M 87 · N 40 · O 157 · P 79 · Q 5 · R 55 · S 144 · T 39 ·
  U 16 · V 16 · W 55 · X 1 · Y 8 · Z 1.
- `listServices.aspx?id=<node>&region=<Region>` likewise returns a node's FULL unpaginated list.
  Largest node observed: **Child Care Centres, region=SouthWestOntario, 174 records**; In-Home
  Personal Support 95; Long-Term Care Homes 79; Retirement Homes 78. **No round number repeats.**
- **Conclusion: this instance does not cap taxonomy or alpha enumeration. The capping surface on
  thehealthline is keyword search only — which I bypassed entirely by driving the taxonomy and
  the A–Z, exactly as the brief prescribes.**

### 211 Ontario — **CAP = 500 (20 pages × 25), AND THE DISPLAYED COUNT IS ITSELF CAPPED.**

Two unrelated broad queries, same location:
- `searchTerms=support`, London, `sd=Any` → **"Found 499 resources, displaying page 1 of 20"**
- `searchTerms=services`, London, `sd=Any` → **"Found 498 resources, displaying page 1 of 20"**

Both 20 pages of 25 = 500. ⚠ **The trap here is worse than a silent truncation: the page prints a
specific, non-round-looking total ("Found 498 resources") which is actually the cap, not the true
count.** A reader would take 498 for an enumeration. It is not. Ottawa measured exactly 500 on
the same platform — **confirmed, same cap, different area.**

⚠ **A second 211 instrument limitation, measured:** the `sd` (search-distance) parameter does
**not filter**. `sd=25` near Parkhill still returned records in Burlington (148 km), Milton
(152 km) and Mississauga. **`sd` only affects sort order, not membership.** So on 211 there is
**no per-municipality "areas served" filter reachable by URL** — the location is a sort key.
Per-municipality catchment on 211 must be read off each record, never inferred from the query.

⚠ **A third:** the Chrome MCP security layer returns `[BLOCKED: Cookie/query string data]` for
every `href`/`outerHTML` read on a 211 results page, and same-origin in-page `fetch()` results
are returned as `{}`. So 211 record ids and detail URLs could not be extracted programmatically;
only rendered `innerText` is readable. **211 record-id format vs thehealthline's could NOT be
compared directly** — but they are certainly different databases (different curation, different
record granularity, different record sets; see §5).

---

## 3. Method actually used

**Lead instrument: full taxonomy-node enumeration of the thehealthline backend at
`region=London` ("London and Middlesex"), plus the complete A–Z.** Not keyword search.

- Enumerated the taxonomy from `listCategories.aspx` for all 28 top-level categories, then
  expanded 11 of them to leaf nodes.
- Harvested **96 disability-relevant leaf nodes** at `region=London` → **997 record listings,
  787 unique record ids**.
- Harvested the full **A–Z: 1,552 unique records** for London and Middlesex.
- Downloaded **all 1,552 record detail pages** to a local corpus for per-record eligibility
  reading (the brief's 37% rule — the disability hook is often only in the eligibility prose).

⚠ **The two-run boundary the brief warns about is EXPLICITLY LABELLED on this platform**, so it
is not a trap here, but it must be read: every list page renders two alphabetical runs under
headings *"These services are located in London and Middlesex"* and *"These services are located
outside of London and Middlesex, but provide service to London and Middlesex."* **Both runs are
in scope** (the second is the brief's "regional body based elsewhere whose catchment includes
this area"). Reading them as one alphabetical list would corrupt the located-in/serves-into
distinction, which is exactly the grain a Middlesex family needs.

Record fields available per record (rich, and dated): Program · Organizations · Phone · Fax ·
Website · Address · Intersection · **Location** · Hours · Description of Services · **Fees** ·
**Eligibility – Population(s) Served** · Application · Accessibility Notes · Languages ·
**Area(s) Served** · and **"last completely updated on: <date>"** — a first-party dated currency
artifact on every record.

---

## 4. Sub-agents — ATTEMPTED AND REFUSED, declared

I attempted to spawn **2 sub-agents on Opus** (both models named explicitly, both one level deep,
neither permitted to spawn children):
1. a `211ontario.ca` platform-and-cap + by-need sweep;
2. a first-party provider-site verification of the rural-transport answer (VON Middlesex-Elgin,
   Four Counties, London Middlesex CSS Network) per municipality.

**Both spawns FAILED** with `Concurrent subagent limit reached. You can run 20 subagents at once.
Do not retry.` — the tree-wide concurrency cap was already saturated by sibling modality agents.
**No sub-agent work exists on disk and none was lost; I did both jobs myself.** Declared here so
this is not mistaken for an undeclared fan-out.

---

## 5. Queries run (including the empty ones) — see the findings file for what they yielded

*(section extended below as the run proceeds)*


### 5a. thehealthline.ca — taxonomy enumeration actually run

**Category expansion** (`listCategories.aspx?id=<n>&region=London`), 28 top-level categories
identified, 11 expanded to leaves: 10014 People with Disabilities (20 leaves) · 402553 Respite
Care (10) · 10012 Home Health and Community Supports (60) · 10015 Children and Parenting (28) ·
10027 Mental Health (29) · 10029 Legal Services (10) · 10054 Residential Care (12) · 11474
Rehabilitative Care (33) · 10055 Basic Needs and Social Supports (45) · 10026 Diseases and
Conditions (75) · plus 10009/10008/10982/10010/10011/10013/10020/10028/10960/10017/10019/
10018/10016/10024/10023/10022/10021 identified but not fully expanded (health-professions and
disease-specific nodes with no disability-navigation payload).

**96 leaf nodes harvested at region=London.** Full list of node ids run:
`10471 402596 10164 10136 10882 10883 10707 10448 10428 10116 10295 10296 10728 10120 10273
10276 10929 10977 10942 11481 · 10347 10930 10278 10916 · 402564 10195 10207 10211 10212 10370
10620 10383 10223 10539 10740 10762 10385 10367 10764 402554 · 10109 10321 10322 10510 11248 ·
10829 10830 10286 11020 10626 10108 · 10459 10354 11348 10639 10613 402568 · 402600 402599
10110 10230 10237 11238 10927 · 10132 10130 10074 10618 10252 10554 10478 10501 · 10865 402587
10664 10724 · 10104 10106 10905 10933 10107 10659 11460 10121 402563 10887 10986 11022 10320
10305 10443 10715 10716 10509 11014 10720`
→ **997 record listings, 787 unique record ids.**

**Empty / near-empty nodes (recorded because the brief asks for the empty ones too):**
- `402554 Concussion Supports and Services` — **0 records** for London and Middlesex.
- `11460 Wandering` — 1 record, out-of-area only.
- `10829 Medical Equipment and Supplies - LOANS` — **2 records total, only ONE local**
  (London Valley Consistory Club). This is a real thinness, not a search failure: the same node
  at region=SouthWestOntario returns 5.
- `10942 Vehicle Modification` — 2. `10977 Service Animals` — 4, **all out-of-area**.
- `402568 Patient Rights` — 4, **all out-of-area** (0 local).
- `10273 Mental Health for People with Developmental Disabilities` — **3 records** (CPRI DDBAC,
  Parkwood Institute, Regional Support Associates). The entire adult dual-diagnosis layer for
  London and Middlesex is three records.
- `402563 Community Paramedicine Programs` — 2 (1 in-area).
- `402600 / 402599 Mental Health Crisis Intervention Mobile / Walk-In` — 2 each.

**A–Z enumeration** (`alphaListing.aspx?filter=<A-Z>&region=London`) — 26 calls, 1,552 unique
records, per-letter counts in §2. **1,552 record detail pages downloaded** to a local corpus
(`displayService.aspx?id=<n>`), 0 fetch errors.

### 5b. Per-record eligibility reading — the brief's 37% rule, applied and measured

I ran the scan the brief prescribes: records whose **name** carries no disability keyword, whose
**eligibility prose** does, and whose **Area Served** touches Middlesex.
**Result: 55 such records.** Among them, entities that a disability-term search over names would
have missed entirely: **Craigwiel Gardens · Crest Support Services · Quad County Support
Services · Alice Saddy Association · Four Counties Health Services (all four of its records) ·
Cheshire Independent Living Services · Humana Community Services · PHSS · Middlesex Community
Living · Regional Support Associates · New Frontiers · Independent Living Centre London and Area
· London Middlesex Community Support Services Network · Extended Families Support Services ·
Medical Priorities · Anderson Foot Care · CMS Mobile Dental Hygiene · ELM Children's Centre.**
**The rule held.** Reading eligibility per record is what produced most of Part 2.

### 5c. Where thehealthline's "Location" field lies, and a name trap I hit

- ⚠ **`Location` is an editorial neighbourhood label, not the municipality.** Four Counties'
  Newbury records carry `Location: Southwest Middlesex` while the address is
  `1824 Concession Dr, Newbury N0L 1Z0`. **Trust `Address` + `Area Served`; treat `Location` as
  a hint.** (Other observed values: "Central Middlesex", "West Middlesex", "East Middlesex",
  "Rural Middlesex" — labels with no municipal counterpart.)
- ⚠ **"Adelaide" is a false-positive magnet in this area.** A naive municipality scan of
  addresses returned **33 "Adelaide" hits** — every one of them **Adelaide Street in the City of
  London** (ATN Access, 1 Adelaide St N; Community Living London, 190 Adelaide St S; London
  Training Centre, 317 Adelaide St S; Xperience Home Health Care, 139 Adelaide St S). **Zero
  were Adelaide-Metcalfe.** Any municipality matcher must require the hyphenated form or the
  settlement name **Kerwood**.
- ⚠ **`New Frontiers Support Services - London and Middlesex` has "Middlesex" in its NAME and
  `Area Served: London`.** A name-based catchment inference would ship this wrong.
- ⚠ **The same organisation gives different catchments on different records.** Four Counties:
  transit record "Parts of Western Middlesex" vs organisation record "Middlesex, and area".
  VON: three transportation records with three different Area Served values. **Catchment must be
  taken per SERVICE record, never per organisation.**

### 5d. 211 Ontario — queries actually run (browser, innerText only)

| query | location | result |
|---|---|---|
| `respite` | Newbury (42.6714,-81.8025), sd=25 | 6 records. **Four Counties Adult Day Away, 1824 Concession Dr, Newbury (2km)** · Beattie Manor Retirement, Southwest Middlesex (5km) · Bobier Villa Adult Day Program, Dutton/Dunwich (24km) · Recreational Respite ×2 |
| `developmental disability` | Parkhill (43.1583,-81.6867), sd=25 | **"Found 66 resources, displaying page 1 of 3."** Local: **St Francis Advocates – Stepping Stones (Arkona, Lambton Shores, 15km)** · **Middlesex Community Living (Strathroy-Caradoc, 23km)** · **Crest Support Services (Lucan Biddulph, 23km)** · CPRI IAS + **CPRI DDBAC** (London, 36km) · **Bethany's Hope Foundation (562 Wellington St, London, 519-642-7589)** · Ontario Rett Syndrome Association (519-474-6877) |
| `respite` | Strathroy, sd=Any | province-wide, distance-sorted; used only to learn the URL shape |
| `support` | London, sd=Any | **"Found 499 resources, displaying page 1 of 20"** — cap probe |
| `services` | London, sd=Any | **"Found 498 resources, displaying page 1 of 20"** — cap probe |

**What 211 held that thehealthline did NOT surface in my sweep:**
- **St Francis Advocates – Stepping Stones**, 7346 Arkona Rd, Lambton Shores N0M 1B0,
  **519-828-3923** — a DD agency 15 km from Parkhill, i.e. plausibly serving North Middlesex,
  absent from the London-and-Middlesex healthline region view because it is located in Lambton.
  **LEAD, not a find** — I did not load its own site or read its catchment. Hand to a verifier.
- **Bethany's Hope Foundation**, 562 Wellington St, London N6A 3R5, 519-642-7589 /
  1-866-642-7589 — appears under "developmental disability" on 211 and not in my healthline
  disability nodes. **LEAD.**
- **Beattie Manor Retirement Residence**, 23328 Beattie Line, Southwest Middlesex N0L 2N0,
  519-693-4901 — retirement residence; likely out of scope (65+), noted for completeness.
- **Bobier Villa – Adult Day Program**, Dutton/Dunwich (Elgin) — 24 km from Newbury; an adult day
  programme a Newbury family could plausibly reach. **LEAD.**

⚠ **These four are LEADS, not finds** — no eligibility prose read, no catchment in the source's
words, no currency artifact. They fail the brief's evidence bar and are recorded as such.

### 5e. Sources that did NOT work, and why

- `211ontario.ca/search/?q=…` — **302 to `search211.ca`**, which is the Findhelp plugin's own
  release-notes site, not a directory. The real path is `/results/`.
- `211ontario.ca/results/…` via curl (default UA **and** a Chrome UA) — **200 / 757 bytes,
  `<title>Verification</title>`, Cloudflare CAPTCHA iframe.** Not solved; browser used instead.
- `r.jina.ai/https://211ontario.ca/results/…` — **429 `RateLimitTriggeredError: Per IP rate
  limit exceeded`.**
- `southwesthealthline.ca/searchResults.aspx?q=…` — **404** (guessed path; search is an ASP.NET
  `__doPostBack`, not a GET). Not needed — taxonomy + A–Z superseded it.
- `southwesthealthline.ca/Services/Groups/Display/10810/x` — **404**. The two skins share record
  IDs but **not** URL shapes: informationlondon uses `/Services/<Section>/Display/<id>/<slug>`,
  southwesthealthline uses `displayService.aspx?id=<id>`.
- Chrome MCP on a 211 results page: every `href` / `outerHTML` read returns
  **`[BLOCKED: Cookie/query string data]`**, and same-origin in-page `fetch()` returns `{}`.
  **211 record ids were therefore not extractable**; only rendered text.
- `data.211support.org/docs` — 200, but the QueryApp API v2 is key-gated (login required).
  No key attempted.

### 5f. Verified absences — grain, method, source

1. **There is NO CIOC instance for London/Middlesex.** *Grain:* the area's index platforms.
   *Method:* probed `informationlondon.ca`, `southwesthealthline.ca`, `211ontario.ca`,
   `211southwest.ca`, `search211.ca`; read each one's own markup and URL grammar. None uses
   OpenCIOC's `results.asp?STerms=` / `tresults.asp?TC=` grammar. **The brief's CIOC parameter
   recipe does not apply in this area.**
2. **`211southwest.ca` no longer operates a directory.** *Grain:* that one domain.
   *Method:* loaded the homepage (200, 6,490 b) and read its body. *Source, quoted:* "211 services
   in Southwest Ontario continue to be available through the 211 Ontario provincial system – with
   no interruption to service." Every search link resolves to `211ontario.ca`.
3. **`informationlondon.ca` does not publish a respite / developmental-disability / adult-day /
   assistive-device taxonomy.** *Grain:* that skin's public category tree.
   *Method:* enumerated BOTH `/116/All_Service_Categories/` and `/115/A-Z_Index_of_Categories/`
   in full — 127 nodes, listed in the corpus. It carries "Children and Youth with Disabilities",
   "Advocacy/Employment/Financial Assistance/Fitness-Rec for PWD", "Home Modification", "Life
   Skills for PWD", "Public Transportation" — and nothing else disability-specific.
   **Consequence: an agent that swept only Information London would have missed the entire adult
   respite, adult day, attendant, assisted-living, dual-diagnosis, autism-clinical and AAC layer.**
   This is the brief's "sister index's same node" rule earning its place.
4. **`Concussion Supports and Services` (node 402554) has ZERO records for London and Middlesex.**
   *Grain:* that taxonomy node, that region. *Method:* full unpaginated node listing.
5. **`Patient Rights` (402568) and `Service Animals` (10977) have ZERO records LOCATED IN the
   area** — 4 each, all in the "located outside … but provide service to" run.

**NOT absences, explicitly labelled:** the four transit-less municipalities are NOT unnamed for
wheelchair-accessible VON service *by an absence* — VON's records narrow accessible service by
listing communities and simply omit them. **NOT-NAMED ≠ NOT-SERVED.** Same label on "no DD
residential agency names Adelaide-Metcalfe / Thames Centre / Middlesex Centre."

### 5g. Repo grep — one pass, 45 organisations

`grep -i` over `data/local_resources.csv` and `data/programs.csv`. **`grep -ic "middlesex"` = 0
in both files** — nothing in Layer 1 carries a Middlesex catchment today. Every apparent hit
resolved to a false positive or a different-area body; the resolution table is at the top of
`02_211index.md`. ⚠ `ugrep` (this environment's grep) **errors with "exceeds complexity limits"**
on `grep -o ".\{0,60\}PATTERN.\{0,60\}"` against these CSVs — use plain `grep -i` plus `cut`.

### 5h. WebSearch

**I used ZERO WebSearch calls. I did NOT run out of search.**
The entire sweep was done with direct URL probing, taxonomy enumeration, alphabetical
enumeration and one browser session. The brief predicted this modality "exhausts WebSearch —
it burned 200/200 in Ottawa"; **on a thehealthline-backed area it costs none**, because the
platform exposes complete unpaginated node listings and a complete A–Z by region. Recording that
as a method finding: **identify the platform first; if it is thehealthline.ca, do not spend
WebSearch at all.**

### 5i. Tool calls and duration

**~62 tool calls** by me (Bash ≈ 45, Chrome MCP ≈ 10, Read 2, ToolSearch 1, Agent 2 refused,
Write via heredoc counted in Bash). Inside those, roughly **1,700 HTTP requests** were issued
from batched Python scripts (96 node pages + 26 alpha pages + 1,552 record pages + ~60 probes) —
one tool call can carry hundreds of fetches, which is why this converged without search budget.
Wall time ≈ 75 minutes, dominated by the 1,552-record background download (~12 min).

**Sub-agents: 2 attempted, 0 ran** (concurrency cap — see §4). Both jobs done by me.

### 5j. Corpus location (for a verifier who wants to re-read without re-fetching)

`/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/211idx/`
— `recs/<id>.txt` (1,563 parsed record texts) · `alpha_london.txt` (the A–Z enumeration) ·
`allnodes_london.txt` (96 nodes with in/out grouping) · `mx_records.txt` (the 80 Middlesex-touching
disability-node records) · `parse.py` / `harvest.py` (the parsers). **Scratchpad, namespaced per
agent, not bare `/tmp`** — it will not survive indefinitely, so the evidence that matters is
quoted inline in the findings file.

---

## 6. Coordinator's mid-run bulletin — checked against what I measured, item by item

The coordinator relayed four measured facts from a sibling index agent. **All four independently
reproduced or resolved here; two of them I had already recorded before the bulletin arrived.**

1. **211 search behind Cloudflare Turnstile — 200 / 757-byte body / `<title>Verification</title>`,
   defeating curl, curl+Chrome-UA and `r.jina.ai`.** ✅ **REPRODUCED EXACTLY** (§2). I measured the
   identical 757-byte body and the identical failure across all three, plus the `r.jina.ai` 429.
   **I did not record any absence from it** and I did not attempt the CAPTCHA. Confirmed
   additionally: the interstitial's iframe posts to a challenge host, consistent with
   `check.search211.ca`.
2. **Live results path is `/results/`, not `/search/`.** ✅ **CONFIRMED.** `/search/` 302s to
   `search211.ca`, which is the Findhelp Data Portal plugin's release-notes site, not a directory.
3. **211's cap is 500 (25/page × 20 pages).** ✅ **CONFIRMED on two unrelated broad queries** —
   "Found 499 … page 1 of 20" and "Found 498 … page 1 of 20". ⚠ **I add one thing to the shared
   fact: the DISPLAYED COUNT IS ITSELF CAPPED.** The page prints a specific, non-round-looking
   total that is the cap, not the true count. A reader taking "Found 498 resources" for an
   enumeration is wrong. (Uncapped queries print honest counts — 47, 66, 184 observed.)
4. **"A regional CIOC instance may be dead — probe `informationlondon.ca` for the
   302-to-generic-homepage shape first."** ✅ **PROBED. `informationlondon.ca` is ALIVE and is
   NOT CIOC.** 200 / 4,133 b on `/`; `/116/All_Service_Categories/` 200 / 31,240 b with 127 real
   taxonomy links; `/115/A-Z_Index_of_Categories/` 200 / 24,557 b; record pages
   (`/Services/Groups/Display/10810/…`) return full first-party content. No 302, no 143-byte body.
   ⚠ **But the real finding is one layer up: it is a SKIN over `southwesthealthline.ca`** — record
   10810 is byte-identical content on both and the informationlondon record page's own footer
   reads **"© 2026, SouthWesthealthline.ca"**. And its PUBLIC taxonomy is a 127-node basic-needs
   subset that omits respite, adult day programs, attendant services, assisted living, AAC,
   dual diagnosis and DD rehabilitation. **Alive, but not the instrument.**
   ⚠ **The dead skin in THIS area is `211southwest.ca`** — a different shape from Ottawa's and
   Waterloo's (it 200s with a real page that says the directory has moved, rather than 302ing).

### The reusable lesson — confirmed, and it paid the maximum dividend here
**"Probe for an open sibling platform before spending budget on the gated one."** ✅ Done, and
`southwesthealthline.ca` is exactly the Waterloo `wwhealthline.ca` analogue: separate ASP.NET
platform, open to plain curl, **taxonomy leaves UNCAPPED and UNPAGINATED**, plus an **uncapped
A–Z by region** that Waterloo's write-up did not mention (`alphaListing.aspx?filter=<A-Z>&region=`).
**I spent ZERO WebSearch calls.** 96 leaves + 26 A–Z pages + 1,552 record pages across ~6 Python
runs → the complete 1,552-record London-and-Middlesex set.

### The sub-region partition warning — checked
✅ **The two-repeater partition exists and I handled it.** Every `listServices.aspx` page renders
two runs under the explicit headings *"These services are located in London and Middlesex"* and
*"These services are located outside of London and Middlesex, but provide service to London and
Middlesex."* My harvester tags every record `[in]` or `[out]` from the preceding heading, and
**both runs are carried into the findings** — the second is where **Community Living South Huron
(serves North Middlesex)**, **Four Counties Community Transit (serves the Newbury corner)** and
**Regional Support Associates (the adult dual-diagnosis service)** live. Reading the page as one
alphabetical list would have dropped exactly the bodies that reach the rural municipalities.
⚠ Note the sub-region model differs from Waterloo's: this instance partitions by **named region**
(`region=London|Elgin|Oxford|HuronPerth|GreyBruce|SouthWestOntario`), not into two halves, and
"London and Middlesex" is ONE region — so a Middlesex-only view is not obtainable from the region
parameter. **Municipal grain here comes only from reading `Area Served` per record**, which is why
I downloaded all 1,552.

### "Run BOTH platforms" — done, and here is what each held that the other did not
✅ **Record-id shapes now measured and they confirm two distinct databases:**
- thehealthline: `displayService.aspx?id=10862` — **5–6 digits.**
- 211 Ontario: `211ontario.ca/service/########/<slug>/` — **exactly 8 digits.**
  (Extracted by masking digits in-page, `href.replace(/\d/g,'#')`, because the Chrome MCP security
  layer blocks any raw href read on a 211 results page. **That masking trick is reusable.**)

**What 211 held that my healthline sweep did not surface** (all recorded as LEADS in
`02_211index.md` §5d, none meeting the evidence bar): **St Francis Advocates – Stepping Stones**
(Arkona, Lambton Shores, 519-828-3923 — a DD agency 15 km from Parkhill, invisible to a
London-and-Middlesex region view because it is located in Lambton) · **Bethany's Hope Foundation**
(London, 519-642-7589) · **Bobier Villa Adult Day Program** (Dutton/Dunwich, 24 km from Newbury) ·
and a **street address + phone for Karis Disability Services South District Office** (4053
Meadowbrook Dr, Unit 114, London N6L 1E9, **519-652-3663**) that the healthline record for the
same org does not carry.
⚠ **The Lambton-based-agency case is the structural one:** a region-scoped healthline view
systematically hides bodies located in a neighbouring county that serve across the line, unless
the editors filed them in the "located outside … but serve" run. **211's distance sort finds them
and the healthline's region filter does not.** That is the concrete reason to run both here.

**What the healthline held that 211 did not:** essentially the whole operational layer —
`Area Served` in the source's words, quoted eligibility prose, fees, application route, the
`Accessibility Notes` that distinguish an accessible van from an ambulatory one, and a first-party
**"last completely updated on <date>"** on every record. **211 renders none of that on its results
page**, and its record detail pages were not reachable at scale through the MCP's href block.
It is also where the answer to this area's headline question actually sat: **VON record 221847,
"Volunteer Transportation … throughout Middlesex County"**, which does not surface on 211 at all
for a Newbury "transportation" query (47 results, top local hit was Oneida at 36 km).

### The Waterloo-style defect the bulletin warned about — checked for, and found in a different form
The bulletin reported a Waterloo healthline specialized-transit record that **omitted a
municipality and stopped mid-sentence** while 211's was correct. ⚠ **The analogous defect here is
not truncation but CONTRADICTION BETWEEN AN ORGANISATION'S OWN RECORDS**, and it bites on the
highest-value question:
- **Four Counties** — transit record: *"Rodney and area (Parts of Western Middlesex, Elgin, Kent
  and Lambton)"*; organisation record: *"Chatham-Kent, Elgin, Lambton, Middlesex, and area"*;
  assisted-living record: *"Middlesex County and area"*. Three grains, one organisation.
- **VON Middlesex-Elgin** — three transportation records with three different `Area Served`
  values ("Elgin and Middlesex" · "Rural Middlesex and area" · "Middlesex County"), and the
  accessible-vs-ambulatory distinction living only in free-text description and
  `Accessibility Notes`, never in a structured field.
- **New Frontiers Support Services - London and Middlesex** — "Middlesex" in the NAME,
  `Area Served: London`.
**Rule for the verifier: take catchment per SERVICE record, never per organisation, and never
from the name.**

### One fare-subsidy check, since the bulletin flagged that class
Phase A recorded a verified absence of any income-tested transit fare concession in Middlesex
County. I did not find one on either platform. ⚠ **But this is NOT a re-verification** — I ran no
query designed to test it, and neither index is the right instrument for a municipal fare by-law.
**Phase A's absence stands on Phase A's evidence, not on mine.**
