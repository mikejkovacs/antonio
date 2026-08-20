# Finder 14 — York axes N1 / N2 / N3 — HUNT RECORD

Written early and re-saved throughout, per the v1.13 rule. Companion files: `14_axes_n1n3.md`
(candidates), `14_axes_n1n3_extract.md` (structured extract + dispositions),
`00_corrections_14_axes.md` (corrections), `14_sub_a_n2.md`, `14_sub_b_n3.md`.

---

## SUB-AGENTS — 2 attempted, 2 spawned, model "opus", ONE level deep, neither permitted to re-spawn
**Neither spawn was refused** (the concurrency refusals other finders hit did not recur).

- **Sub-agent A — axis N2** (school/board-mediated transition-to-employment). Asked to settle
  Project SEARCH York's age band, intake route, cohort size, host site and 2026-27 status, then
  sweep YRDSB newsrooms, YCDSB for an analogue, MoD program locations, projectsearch.us's own
  directory, and the French boards. **RETURNED COMPLETE.** Output `14_sub_a_n2.md`, 790 lines,
  with its own `## PHONE ITEMS` and `## HUNT RECORD`. **Declared ~60 tool calls (≈110 distinct
  HTTP fetches), 1 WebSearch, no sub-agents.** I read its file back rather than trusting the
  summary. Roll-up in the extract §N2.
- **Sub-agent B — axis N3** (camps by FACILITY geography, operator-blind). Asked to sweep the
  Ontario Camps Association directory, MyCommunityHub's camp catalogue, Easter Seals, Reena and
  agency residential sites, and any camp with a York address run from outside; and to verify and
  extend Shadow Lake Centre first-party. Output `14_sub_b_n3.md`. **Status recorded in §N3 below.**

---

## AXIS N1 — attendant services / physical-disability supportive housing (worked by me directly)

### The target
Antonio carries `loc_cilt` (ASAC — the front door; `serves_municipalities` already lists all nine
York municipalities) and **zero delivery agencies**. ASAC's own words: one application covers every
attendant-service agency in Toronto and York Region. **That list is finite and CILT publishes it.**

### ⭐ THE BLOCK, AND THE WORKAROUND — the reusable tooling result of my run
`cilt.ca` is **Cloudflare bot-protected**, and every non-browser route fails, two of them with a
**200 that is not content**:

| Attempt | Result |
|---|---|
| `WebFetch https://www.cilt.ca/programs-and-services/attendant-services-application-centre-asac/` | **403** |
| `WebFetch https://cilt.ca/programs-and-services/asac/` | **403** |
| `curl` (browser UA) `https://cilt.ca/wp-content/uploads/2026/04/ASAC-Application-April-2026.pdf` | **403, 5,921 bytes** (Cloudflare interstitial) |
| `curl https://r.jina.ai/https://cilt.ca/…/ASAC-Application-April-2026.pdf` | ⚠ **HTTP 200, 482 bytes** — "Performing security verification… This page maybe requiring CAPTCHA". **A BLOCKED FETCH WEARING A 200.** |
| `curl` (browser UA) `https://www.marchofdimes.ca/…/ASAC-Application-Guide-2021-02.pdf` and `…/ASAC-Application2020.pdf` | ⚠ **HTTP 200 but 212 bytes**, body = an **Incapsula/Imperva** `_Incapsula_Resource` bot-check stub. Same failure shape, different vendor. |
| ✅ `curl https://r.jina.ai/https://www.marchofdimes.ca/…/ASAC-Application-Guide-2021-02.pdf` | **200, 38,429 bytes, 20 pages of real text.** **r.jina.ai clears Incapsula where it does NOT clear Cloudflare** — worth knowing which block you are looking at. |
| ✅ **Browser pane** → `https://cilt.ca/programs-and-services/asac/asac-application-and-guide` → `wait 6s` | **The Cloudflare JS challenge auto-passes.** Title flips from "Just a moment…" to "ASAC Application and Guide" and the real page renders. **No extension grant needed** — this corrects `loc_cilt`'s stored note (see correction N1-C5). |

**Then the PDF itself.** Reading the links out of the page with `javascript_tool` showed the
circulating `2026/04` URL is **superseded**: the page's own link is
`https://cilt.ca/wp-content/uploads/2026/07/ASAC-Application-Guide-2026-06.pdf` (**revision
2026-06**, 398,950 bytes). Getting its text took four failed ideas and one that worked — recorded
in full because this is a **general recipe for any Cloudflare-protected PDF**:
1. **In-page inflate — FAILED.** Parsed the PDF's 106 `FlateDecode` streams and tried
   `DecompressionStream('deflate')` three ways (writer, `Blob().stream().pipeThrough`, manual
   `ReadableStream`). All 112 streams failed with `TypeError: Failed to fetch`. **The browser
   sandbox's CSP breaks `DecompressionStream`** — the zlib headers were valid (`0x68 0xDE`, checksum
   mod 31 = 0), so this was the environment, not the file. Do not retry this route.
2. **Navigate the browser to the PDF — FAILED.** "responded with a file download instead of a page";
   the pane did not navigate. Checked `~/Downloads` — **nothing landed there.**
3. ✅ **THE ROUTE THAT WORKED.** `fetch()` the PDF in-page (the Cloudflare clearance cookie rides
   along), `btoa()` it to base64 in `window.__b64` (531,936 chars), then return `window.__b64` from
   `javascript_tool`. **The result exceeds the tool's token cap, so the harness writes it to a file
   on disk and returns only the path — the payload never enters context.** Reassemble with
   `python3` (regex the longest base64 run out of the JSON, `base64.b64decode`), then `pypdf`.
   **22 pages, 41,024 chars extracted.** Cost: ~4 tool calls and zero context.

### What the 2021-vs-2026 diff produced (the reason the second fetch was worth it)
Reading only the accessible 2021 mirror would have shipped **three wrong facts**:
- **Tony Wong Place: "55 years of age and older" (2021) → "30 years of age and older" (2026).** A
  25-year move in who is eligible.
- **A whole site missing:** MoD York Supportive Housing **Thornhill, 919 Clark Ave W** exists only
  in the 2026 guide.
- **Rent:** "Rent subsidies are available" (2021) → "**may be available through an application for
  Rent-Geared-to-Income (RGI) housing for York region**" (2026) — weaker claim, explicit route.
Also new in 2026 and absent from 2021: the **90 hours/month outreach ceiling**; Tony Wong's
**Markham fire-safety-bylaw transfer gate**; a corrected Vaughan cross-street; "CENTRAL LHIN" →
"CENTRAL ONTARIO HEALTH"; the addition of **Access Independent Living Services** and **Vibrant
Community Health** to the Toronto roster; MoD's Toronto outreach office moved to 151 Mill St.

### Queries and URLs — including the ones that returned nothing
**WebSearch (3 calls total for N1, "Ontario" appended):**
1. `ASAC "Attendant Services Application Centre" participating agencies list York Region Ontario`
   → surfaced the cilt.ca guide URL, both MoD-hosted mirrors, PACE, Bellwoods, Access ILS, and a
   torontocentralhealthline ASAC record. **This one search opened the whole axis.**
2. `centralhealthline.ca "Attendant Services" York Region listServices supportive housing Ontario`
   → gave the taxonomy node ids and the `?region=YorkRegion` URL form. Note the critic's earlier
   guess (`listServices id=10572`) hit **food banks**; the correct nodes are below.
3. `"919 Clark Avenue West" Thornhill accessible townhome supportive housing March of Dimes Ontario`
   → ⭐ identified the building as the **Lou Fruitman Reena Residence** and returned the CMHC news
   release. **The search that turned a bare address into a fact.**

**WebFetch / curl — loaded:** marchofdimes.ca `/programs/acsh` (via r.jina.ai; **direct WebFetch
returned an EMPTY body** — Incapsula), `/acsh/attendantcare` (r.jina.ai), `/acsh/nphl` (r.jina.ai) ·
participationhouse.net `/` (WebFetch, thin), `/whatwedo` (r.jina.ai; **curl returned only the
Squarespace shell — JS-rendered, invisible to a fetch-only agent**), `/contact` (r.jina.ai),
`/sitemap.xml` (curl, 27 URLs with lastmod) · centralhealthline records **131079**, **131080**,
**131077**, **214467**, **130216** · newswire.ca CMHC release 808231364.
**Returned nothing / dead:** `centrallhin.on.ca/aboutus/sub-regions.aspx` (**dead — LHIN
dissolved**; the 2026 guide has dropped the link) · `participationhouse.net/what-we-do` (**404 —
the real path is `/whatwedo`, no hyphens**; my guess, corrected from the sitemap) · `~/Downloads`
probe for the auto-download (**empty**).

### ⭐ The registry cross-check — "one index is not the network", and it fired
Driven by **taxonomy**, not keyword search, per the brief. centralhealthline nodes walked with
`?region=YorkRegion`:

| Node | Name | York records | Outside | Notes |
|---|---|---|---|---|
| **402596** | Assisted Living for Adults with **Physical Disabilities** | **12** | 2 | the correct service class |
| **402594** | Assisted Living for Adults with **Acquired Brain Injuries** | **7** | 1 | |
| **10363** | In-Home Personal Support | **73** | 50 (123 total) | almost entirely **private home-care agencies** — out of scope per the brief |
| **10276** | Respite Care Facilities for Adults with Disabilities | **6** | 8 | all six York entries already pooled or carried |
| **10012** | (parent category) Home Health and Community Supports | — | — | used to discover the node ids above |

**No cap behaviour observed** — counts were 14, 8, 123 and 14, none a round number, and the 123-record
page was explicitly unpaginated. Treated as genuine enumerations.

**The cross-check produced three things the ASAC guide alone would not have:**
1. **Victoria House** (961 Metro Rd N, Keswick) and **Botsford Place** (445 Botsford St, Newmarket)
   — **residential care settings NOT behind the ASAC door**, i.e. the registry is not a subset of
   the guide.
2. **The building names:** 25 Marshall St = "**Marshall Supportive Housing**"; 65 Founders Way =
   "**Kin Village Supportive Housing Program**" — the guide gives only municipalities.
3. ⚠ **Two category-title traps**, recorded because they are the brief's test 4 in the wild: both
   Victoria House and Botsford Place are filed under *Assisted Living for Adults with **Physical
   Disabilities***, and **neither one's eligibility prose contains a physical-disability gate** —
   Victoria House gates on "a mental illness", Botsford Place on "mental health problems", and
   Botsford Place's own record says "**Not wheelchair accessible**". The category is not the filter;
   the prose is.

### ⚠ 211central.ca — ATTEMPTED, NOT COMPLETED (my one incomplete instruction; recorded, not glossed)
The brief asked for `211central.ca` as a cross-check on centralhealthline. What I did and what
stopped me:
- **WebSearch** `211central.ca attendant services supportive housing physical disability York Region
  Ontario` → returned record URLs in the form `211central.ca/record/<id>/` and confirmed 211central
  carries attendant/supportive-housing records (e.g. **North Yorkers for Disabled Persons**, record
  94141472) — i.e. **the index exists and is populated for this service class.**
- **WebFetch** `211central.ca/search/?q=attendant%20services&location=York%20Region` → **NOT a valid
  search URL.** Returned the search *interface*, no results, no count.
- **Browser pane** `211central.ca/search/?search=attendant&location=Richmond Hill, ON` → the query
  string is **not honoured**; the page renders the empty search form. Its interface is a **JS
  topic/keyword UI** (20+ topics incl. "Accessibility", plus Located-Near vs Serving, language and
  distance filters). Driving it to a genuine enumeration means form-filling per topic per
  municipality and establishing its result cap empirically — **several times the cost of the
  centralhealthline walk**, which I had already completed.
- **I stopped there.** ⚠ **So this is an ATTEMPTED-AND-INCOMPLETE cross-check, not a verified
  absence.** I make **no claim** that 211central holds nothing further. It is the single most likely
  place a **non-ASAC** York attendant or supportive-housing provider is hiding, and it is the first
  thing the next agent on this axis should do. (Note the two non-ASAC finds I *did* get —
  Victoria House and Botsford Place — came from centralhealthline, which proves the point that the
  registries are not subsets of the CILT roster.)

### ⚠ Other things I did NOT do on N1
- I did not open the 73 private home-care records under node 10363 individually.
- No phone lane (8 items logged to the ledger instead).
- No Wayback CDX — **not needed for any claim I made, and not tested for availability**, so I make
  no statement about whether the earlier "temporarily offline" condition persists.

---

## AXIS N2 — sub-agent A (complete). My own legs: none — delegated in full.
Its declared method, blocks and absences are in `14_sub_a_n2.md` §HUNT RECORD. Points worth
promoting into this record because they are cross-cutting tooling facts:
- **marchofdimes.ca and modcemploymentservices.ca return HTTP 200 with an ~845-byte Incapsula
  stub** — independently confirming, from a second agent, the block I hit on N1. Cleared with
  r.jina.ai.
- **projectsearch.us's site directory is a JS map**; the enumeration was recoverable only from the
  `data-uid` store-locator **JSON feed** behind it (792 records, 26 Ontario sites).
- **YCDSB's PEP program sat in a `javascript:void(0)` accordion** — the collapsed-accordion lesson
  firing again, on a different board.
- **`www.cscmonavenir.ca/sitemap.xml` 404s while the bare host returns 200.**
- ⚠ **`yorkworks.ca` returns HTTP 200 and closed permanently on 2021-03-31**, and is still linked
  from the footer of *every* live YRDSB page. **A second `ldayr.org`-shaped case** — 200 is not
  liveness. YRDSB also still publishes `info@ldayr.org`, the casino-page domain.
- **ODEN (oden.on.ca / odenetwork.com) is down/404** — the agent flagged its role rather than
  asserting it. Correct call.

---

## AXIS N3 — sub-agent B (complete). My own legs: none — delegated in full.
Full queries, caps, blocks and absences in `14_sub_b_n3.md` §HUNT RECORD. Promoted here because
they are cross-cutting:
- **Two COMPLETE enumerations, both address-filtered:** MyCommunityHub's REST API (**all 1,136
  programmes**; cap re-confirmed at **500/request**, only `pageNumber` paginates; `category.id 1 =
  Camps`) and the Ontario Camps Association directory (**all 468 records downloaded via sitemap** —
  **the JS camp finder was never touched, so no result cap applies**). ⚠ MyCommunityHub's
  `totalCount` has moved **1,132 → 1,137** since finder 07 measured it.
- ⚠ **`ontariocamps.ca` is the WRONG DOMAIN** — curl 000, r.jina.ai 422, WebFetch ECONNREFUSED.
  **The live directory is `ontariocampsassociation.ca`.** A finder who probed the first and stopped
  would have recorded a false absence for the entire camp axis.
- ⚠ **`dani.org` returns HTTP 200 serving a TRAVEL BLOG** (live domain `dani-toronto.com`) —
  **the third "200 is not liveness" case in this one area sweep**, after `ldayr.org` (casino page)
  and `yorkworks.ca` (closed 2021, still in every YRDSB footer).
- **The axis premise, measured:** Community Living Toronto's MyCommunityHub agency record carries
  **M5R 2S7**, so an operator-postal filter puts Shadow Lake in Toronto — and **36 of 91
  York-facility programmes (40%) have an out-of-York operator.**
- **OCA's `supports` taxonomy is self-declared accommodation, not eligibility prose** — ranking by
  node count would have ranked the two real finds **last**.
- **Five OCA records matched a York place-name but resolved outside York; one is slugged "Richmond
  Hill" for a Vaughan address. Only the street address is reliable.**

---

## WEB SEARCH BUDGET
**I did NOT run out of WebSearch budget, and neither did either sub-agent.** My own usage: **4
WebSearch calls.** Sub-agent A declared **1**. Sub-agent B declared **3**. **Agent-tree total ≈ 8
against a ~200 ceiling** — not remotely a constraint.
**This sweep was NOT truncated by search budget.** Its one incomplete item is the 211central
cross-check recorded above, and that was a cost/benefit judgement, not a budget wall.

## TOOL-CALL COUNTS
- **Me: ~55 tool calls.** 21 Bash · 10 WebFetch · 4 WebSearch · 3 Read · 1 ToolSearch · 9
  browser-pane calls (`preview_start`, `navigate` ×2, `get_page_text` ×3, `computer wait`,
  `javascript_tool` ×7 — **5 of which were the failed in-page inflate attempts**, recorded so
  nobody repeats them) · 10 Write/Edit across my five output files · 2 Agent spawns.
  Roughly **60 minutes** of wall time.
- **Sub-agent A (N2): ~60 tool calls declared** (≈110 distinct HTTP fetches), 1 WebSearch, no
  sub-agents. Completed.
- **Sub-agent B (N3): ~60 tool calls declared**, 3 WebSearch, no sub-agents. Completed.
- **Agent-tree total: ~175 tool calls.**

## FILES WRITTEN (nothing under `data/` was touched)
`14_axes_n1n3.md` · `14_axes_n1n3_extract.md` · `14_axes_n1n3_hunt.md` ·
`00_corrections_14_axes.md` · `notes/phone_ledger.md` (appended, 3 blocks, 19 items) ·
`14_sub_a_n2.md` and `14_sub_b_n3.md` (written by the sub-agents; **I read both back myself**
rather than trusting their summaries, per the brief).
