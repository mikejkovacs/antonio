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
