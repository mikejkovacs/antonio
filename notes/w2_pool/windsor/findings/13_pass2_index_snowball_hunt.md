# W2 Windsor pass 2 — 13_pass2_index_snowball: hunt record

Three legs: the orchestrating agent (item 4 — one more snowball level on every named LEAD) plus
two declared sub-agents, both explicitly named **claude-sonnet-5**, neither permitted to spawn
further sub-agents (one level deep):

1. **"Windsor healthline + funder grant indexes"** — items 1 and 3 (the full 26-letter
   eriestclairhealthline.ca sweep; United Way Windsor-Essex, WindsorEssex Community Foundation,
   and Ontario Trillium Foundation grantee-list enumeration).
2. **"Windsor OHT partners + CL child pages"** — items 2 and 5 (the ~40-partner Windsor-Essex
   Ontario Health Team sweep; full per-programme child-page read-through for Community Living
   Windsor and Community Living Essex County).

All three legs read `register_names.txt` (the 145 pass-1 names, generated at the start of this
pass via `python3 -c "import csv; ..."` from `windsor_pool_v2.csv`) before writing anything, and
grepped `data/local_resources.csv` / `data/programs.csv` per candidate. No WebSearch was used by
any leg (session-wide budget exhausted, per the brief).

---

## ⚠ Load-bearing instrument finding: `letter=` silently no-ops, use `filter=`

Discovered by the "healthline + funder grant indexes" sub-agent, Task 1, step 1–2:

1. First attempt: `alphaListing.aspx?region=WindsorEssex&letter=<A-Z>` for all 26 letters via
   plain curl. **All 26 files came back byte-identical** (127,945 bytes, except letter I at
   128,781) — a red flag. Diffing `letter_A.html` vs `letter_B.html` showed only the hidden
   `__VIEWSTATE` blob and the form `action` attribute differed; the visible service-listing
   content was IDENTICAL. Conclusion: the `letter=` query parameter is **silently ignored** by
   this ASP.NET WebForms page on a plain GET — it always renders the page's server-side default
   state, regardless of the querystring value passed.
2. Checked prior pass-1 hunt files (`04_provlocal_hunt.md`, `06_snowball_sub_healthline_hunt.md`,
   `08_axes_a_hunt.md`) for their working method — found they used `filter=<letter>&region=...`,
   not `letter=`. Re-ran all 26 letters with `alphaListing.aspx?filter=<A-Z>&region=WindsorEssex`
   — file sizes now varied correctly per letter (Q and X: 1 service link each; C: 206 service
   links) and `displayService.aspx?id=` counts summed to **1,184 unique records** across all 26
   letters — the real, working method. Pass 1's `06_snowball_sub_healthline.md` had only covered
   12 letters + a keyword subset with the correct `filter=` parameter; this sub-agent's 26-letter
   `filter=` sweep is the first genuinely exhaustive pass over this index.

**Consequence for future modalities:** any prior W1/W2 finding that used `letter=` on this host
and reported a small or suspiciously uniform result set should be treated as suspect and
re-verified with `filter=`. This is a method item, not a content item — flagging it prominently
per the coordinator's explicit instruction.

## Region-split finding (brief item 1)

The healthline exposes exactly **four** `region=` values, confirmed from the page's own
`<a href>` set on every letter page: `WindsorEssex`, `ChathamKent`, `SarniaLambton`, and a
broader `ErieStClair` (all three combined). There is **no** further split of `WindsorEssex` into a
Windsor-city-only or Essex-County-only region value at the query-parameter level — city is only
visible per-record, and (see below) even that per-record city value is unreliable.

## Method caveat: the listing's city column reflects HQ, not delivery location

The healthline sub-agent discovered that `serviceListingCity` reflects the **registrant's
HQ/mailing address city, not necessarily the delivery city** — e.g. "After Stroke Windsor Stroke
Survivor Peer Support Group" is registered under "Toronto" (March of Dimes Canada's HQ) even
though the Windsor chapter meets in Windsor; "Lupus Ontario - Windsor Support Group" has no city
value at all in the listing table. Filtering candidates by the city column ALONE undercounts.
Fix applied: additionally filtered for a Windsor-Essex place name (Windsor, Essex, Kingsville,
Leamington, Tecumseh, LaSalle, Amherstburg, Lakeshore, Belle River, Cottam, Emeryville) appearing
IN THE RECORD'S NAME ITSELF regardless of the city column — this recovered the After Stroke and
Lupus Windsor records, plus one correctly-excluded private clinic (Penny Doncaster Occupational
Therapy - Windsor, a solo-practitioner clinic with no distinct disability programme).

---

## Sub-agent 1 hunt record: "Windsor healthline + funder grant indexes" (claude-sonnet-5)

### Task 1 method (healthline sweep)
1–2. See the `letter=`/`filter=` finding above.
3. Extracted (name, id, first-letter-file, `serviceListingCity`) for all 1,184 records via a
   Python regex over the raw HTML.
4. Region-split check (see above).
5. Filtered the 1,184 records to disability-plausible names via a ~90-term keyword regex (disab-,
   autism, ABI, blind, deaf, hearing, wheelchair, accessib-, intellectual, developmental, ALS,
   arthritis, stroke, mobility, guide/service dog, therapeutic riding, Special Olympics, hard of
   hearing, chronic pain, fibromyalgia, lupus, Crohn's/colitis, Parkinson's, dementia, FASD,
   Tourette, ostomy, eating disorder, learning disabilities, ADHD, dyslexia, paralysis,
   amyotrophic, cystic fibrosis, hemophilia, sickle cell, diabetes, CMHA, mental health, dual
   diagnosis, assistive, rehabilitation, hospice, palliative, caregiver, Alzheimer's, acquired
   brain, peer/support group, independent living, consumer survivor, psychosocial, etc.) → 180
   keyword hits out of 1,184.
6. Cross-referenced the 180 hits against `register_names.txt` and `data/*.csv` via fuzzy
   substring grep (stripping trailing " - <office location>" and parenthetical qualifiers) →
   ~125 not obviously already-carried.
7. City-column caveat discovered and worked around (see above).
8. Narrowed to a shortlist of ~25 IDs judged most likely to be (a) genuinely local and (b) a real
   programme/org rather than a private commercial clinic; fetched their `displayService.aspx?
   id=<N>` detail pages via curl (26 fetches, all 200 OK, no blocks — this host is fully
   curl-friendly with a plain client, no UA needed).
9. Extracted structured fields (Organization, Phone, Email, Website, Address, Service
   Description, Fees, Application, Eligibility/Target Population, Area Served, "last completely
   updated on <date>") via a Python regex isolating the `ctl00_ContentPlaceHolder1_Panel1`
   content block.
10. Deliberately EXCLUDED a cluster of private, fee-for-service commercial healthcare vendors
    (audiology/hearing-aid retail chains, general physiotherapy clinics — ~25 named entities) —
    documented, not silently dropped; no diagnosis-gated eligibility or distinct "programme"
    beyond ordinary fee-for-service clinical care.
11. Independently verified 8 of the shortlisted local orgs against a second source (own website
    or parent-org site) — all 8 loaded cleanly, no blocks.
12. Fetched and CONFIRMED-NOT-RELEVANT: Access County Community Support Services (id 41341,
    Kingsville) — general youth outreach/housing, no disability eligibility on either source;
    logged as a verified absence, not a LEAD, since it was actively checked and ruled out.
13. Fetched and used as CORRECTIONS: Parkinson's Support Group - Windsor-Essex (id 144875) and -
    Leamington (id 182597); Alzheimer Society of Windsor and Essex County (id 40040, register
    already notes "young-onset dementia only" — the healthline's own listing does not itself
    state that restriction, flagged for a verifier).

### Host/client notes (Task 1)
- `eriestclairhealthline.ca`: fully curl-friendly throughout, plain client, no UA needed, no
  blocks on any of ~60 fetches (26 letter listings + ~34 detail/verify pages).
- `visionlossrehab.ca`: guessed location sub-pages (`/en/find-a-location`,
  `/en/about-us/find-a-location`) both 404'd; the `/en` root is a JS-shell SPA (curled title read
  "404 Error Page | VLRC" even on a 200 response). The plural `/en/locations` path DID return
  real server-rendered HTML with the full location list — a lucky guess, not systematic; VLRC's
  site is mostly JS-rendered, only some routes are server-rendered.
- `crownaccessible.com`: a full Chrome-UA curl was blocked (403, WAF/bot-challenge); an
  `r.jina.ai` proxy hit an explicit CAPTCHA/"Robot Challenge Screen." **A plain curl with NO
  User-Agent header succeeded (200)** — the reverse of the usual "browser UA needed" pattern.
- `tenfriendsdiner.ca`: loaded fine (200) but is a generic, apparently-unfinished restaurant
  WordPress template (£ currency, placeholder reservation system) — confirms the domain/phone/
  email exist but adds no independent corroboration of the healthline's eligibility description.
  Not a block, just thin content.
- `lupusontario.org`: homepage alone did not mention Windsor; the `/support/` sub-page did, via
  an `event-category-windsor` CSS class — required guessing the right sub-page.
- `ostomycanada.ca`: large page (1.48MB) but loaded fully via curl; found the Windsor chapter's
  own event-calendar entry with a live September 27, 2026 meeting date.
- `alswindsor.ca`: tiny (4.7KB) legacy jQuery site but loaded fine, confirmed the "since 1983,
  Windsor-Essex and Chatham-Kent" framing.

### Task 2 method (funder grantee lists)
- **United Way Windsor-Essex:** domain discovery — `weareunited.com`, `unitedwayweck.ca`,
  `unitedwaywindsoressex.com` all resolve and all 301-redirect to `weareunited.com`. `/about/
  reports/` lists every annual Impact Report and Financial Statement PDF back to 2017 — no
  separate "funded agencies" page. Downloaded and fully read (pypdf) the newest Impact Report
  (18.5MB, 8 pages) and Financial Statements (347KB, 24 pages, itemized Schedules 1–3 with named
  recipients — the genuine funded-agency roster, in a financial-statement PDF, not a page). No
  disability-specific line items in either. No blocks.
- **WindsorEssex Community Foundation:** `wecf.ca` resolves; `windsoressexcf.ca` and
  `communityfoundationwindsoressex.com` both fail DNS resolution entirely (genuinely nonexistent,
  not redirects). No standing grantee-roster page exists — grantee names appear in dated news/
  impact-story posts instead. Fetched `/impact-stories/` and drilled into two guessed post slugs
  (`2025-annual-meeting-grant-awards-ceremony`, `inspiration-100-invests-125000-in-ten-local-
  charities` — both 200) and one that 404'd (`community-services-recovery-fund-culmination-of-51-
  projects` — real URL not located, logged as a LEAD/truncation). No blocks.
- **Ontario Trillium Foundation:** three guessed slugs 404'd (`/en/our-grants/grants-database`,
  `/what-we-fund/grants-database`, `/grants-database`); found the real path
  (`/our-grants/grants-awarded`) via the homepage's own nav. The page is a Drupal
  `views-exposed-form`; read its raw HTML for the form's own `<select name="...">` fields and
  `<option value="...">` lists (six filter dimensions — `population_served` the key one, with 7
  disability-relevant controlled-vocabulary values). Constructed GET querystrings by hand
  (URL-encoded via `urllib.parse.quote`) rather than POSTing — worked cleanly, server-rendered
  results, `&page=N` pagination also GET-addressable. Sanity-checked the geography filter alone
  first (6 results). `population_served=People with Disabilities` (exact match) → zero results;
  the site's controlled vocabulary actually uses "People living with disabilities" (different
  wording) for this era — confirmed by re-running with that exact alternate value. Paginated
  `page=0` through `page=6` (page 7–8 empty, confirming exhaustion at ~38 records across 11
  fiscal years). Manually excluded 7 records whose organisation was in Chatham-Kent or
  Sarnia-Lambton, not Windsor-Essex (the region groups all three). Also ran "Families with
  members living with disabilities or special needs" and "People living with mental health
  challenges/addiction" (page 0 only, both zero results — verified absences for those exact tag
  values). Did NOT run three further disability-adjacent `population_served` values (age-banded
  ones) — time-boxed, logged as an incomplete leg, not a silent absence. CSV export link 404'd
  without the filter querystring reproduced — not chased further, the paginated HTML reads
  sufficed. No blocks.
- **data.ontario.ca CKAN:** API works cleanly via curl, no auth, JSON responses. Searched "OTF
  grants" (0 results), "Trillium Foundation grant recipients" (2 unrelated results), "Ontario
  Trillium Foundation funding" (7 unrelated results), "Public Accounts Detailed Schedule of
  Payments" (found the real dataset, confirmed it exists, left for the `12_pass2_angles` agent's
  explicit item 4 rather than chased here), "transfer payment recipients" (73 unrelated results).
  **Conclusion: no dedicated "Ontario Trillium Foundation grants" open CKAN dataset exists** —
  OTF's own site database was the correct and sufficient source.

### Overlap note flagged by this sub-agent (addressed in the main findings file)
Running `python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool
--dry-run` from the repo root during this sub-agent's own pass showed the extractor already
recognises "Mental Health Consumer/Survivor Employment Association of Essex (MHCSE..." as an
unmerged candidate block (W159) from one of the sibling `11_pass2_gapfill.md` /
`11b_gapfill_browser.md` / `12_pass2_angles.md` pool files — the SAME real-world entity this
sub-agent independently found via the healthline sweep, with different supporting detail (full
eligibility criteria, hours, address). Reconciliation note added to that candidate's write-up in
the main findings file for whoever merges the pool files at ingest time.

### Tool-call summary (sub-agent 1)
curl: ~130 calls (26 letter listings × 2 passes [`letter=` mistake + `filter=` correct] = 52,
~34 detail-page fetches, ~20 verification fetches of org/funder/OTF pages, ~15 OTF paginated
database queries, ~5 CKAN API queries, ~6 domain-discovery probes). python3 (local, no network):
~15 inline scripts for HTML extraction/regex/dedup. No WebFetch needed (curl sufficed throughout
except the VLRC `/en` root SPA shell, worked around via a server-rendered sibling route). No
WebSearch. No further sub-agents spawned.

---

## Sub-agent 2 hunt record: "Windsor OHT partners + CL child pages" (claude-sonnet-5)

Summarized from its own report (full detail in
`scratchpad/w2_13_pass2_index_snowball/sub_oht_clchildpages_hunt.md`, not reproduced verbatim
here for length): found the Windsor-Essex Ontario Health Team's own partner list and read each
of the ~40 partner organisations' own sites for a disability-specific programme (documented
exclusions for generic hospital/health-service partners with no distinct disability programme).
For Community Living Windsor and Community Living Essex County, opened every child/programme
page in each org's nav (11 for CLW, 10 for CLEC) and read eligibility/fees/catchment per line —
pass 1 had only enumerated the nav/URL list, not the page content.

**Host/client notes:** `bana.ca` — HTTP 403 on both plain curl and curl with a Chrome
User-Agent; WebFetch succeeded on the first try. Community Living Windsor's 14 child pages
(Wix-built) returned HTTP 200 via curl but only JS-shell nav content — not a block, just
JS-rendering; WebFetch recovered full content on all 14. No other hosts blocked.

**Tool-call count:** ~45 curl calls + ~26 WebFetch calls (~71 total), no WebSearch.

**Verified absences:** none fully confirmed dead. Closest case: St. Clair College's
accessibility/disability-services page could not be located under 6 plausible URL guesses (all
404) — logged as a capped search-miss, not a true absence, since WebSearch was off-limits.

---

## Orchestrating agent's own hunt record (item 4 — one more snowball level on every LEAD)

1. Fetched `upaboutdown.org/resources/community-partners/` directly (plain curl, 200, 362KB) and
   parsed every outbound `<a href>` with a Python regex to recover the FULL, exact partner list
   with URLs — the authoritative source for "Up About Down's ~10 unexplored partners" named in
   the brief; earlier findings files had only summarized some of them by name.
2. For each partner/lead not already carried: fetched the org's own site with plain curl first
   (`-L --max-time 20-30`); Wix/JS-heavy sites still returned readable text in most cases
   (Industry Dance Co., Sunshine Dance) because the relevant copy was present in the initial HTML
   payload.
3. For Community Living Essex County's three JS-rendered partner sub-pages (APEX, Essex County
   Heroes Athletic Club, New Day) — named as an explicit unresolved rotation gap in
   `06_snowball_hunt.md` — tried the WordPress REST API directly:
   `https://www.communitylivingessex.org/wp-json/wp/v2/pages?slug=<slug>`. Worked cleanly for
   all three (200, JSON with `content.rendered`), avoiding a browser tab. Returned content is
   Visual Composer shortcode markup; stripped with a regex (`\[/?[a-zA-Z_]+[^\]]*\]`) plus an
   HTML-tag strip and `html.unescape`, recovering clean readable text.
4. For WEEG (`weeg.ca`), re-ran the full client-rotation ladder from scratch as due diligence,
   even though pass 1 had already exhausted 4 methods: plain curl, curl with a Chrome
   User-Agent, `--http1.1`, and plain `http://` against both `weeg.ca/about` and `weeg.ca/` —
   all five direct-curl variants timed out (20s). Then WebFetch (`ECONNREFUSED`), then
   `r.jina.ai` (15s `TimeoutError`), then a real browser tab via
   `mcp__Claude_Browser__navigate` (`navigation to https://weeg.ca was denied or failed`).
   **Eight total method attempts across two passes, zero successes.**
5. Tried plausible domain-name guesses (no WebSearch) for leads with no known first-party URL:
   `reachfortheskye.ca/.org`, `abaderespiteservices.ca`, `abode-respite.ca`,
   `pozitivepathways.com/.ca`, `tenfriendsdiner.ca/.com`, `mhcsea.ca`,
   `mentalhealthconnections.ca`, `bana.ca`, `erieshoreshealthcare.ca`,
   `chs.ca/location/windsor`, `visionlossrehab.ca`. Of these, `pozitivepathways.com`,
   `tenfriendsdiner.ca`, `mentalhealthconnections.ca`, `bana.ca`, `erieshoreshealthcare.ca`, and
   `visionlossrehab.ca` resolved; `reachfortheskye.*`, `abode*respite*`, and `mhcsea.ca` did not.
6. `grep -i "<name>" data/local_resources.csv data/programs.csv` run for every candidate before
   writing it up.
7. Read back both sub-agents' full output files (not just their final reports) and reconciled
   overlapping finds (BANA, Mental Health Connections, Vision Loss Rehabilitation Canada -
   Windsor, Pozitive Pathways, Ten Friends Diner) into single merged entries in the main
   findings file, rather than allowing duplicate headings — the ingest tool reads the heading as
   the candidate name, so a duplicate would create a conflicting row.
8. Re-checked, against the actual pass-1 register CSV's stored field content (not just the name
   list), whether apparent "new" finds from sub-agent 1 (Windsor-Essex County ALS Society,
   Parkinson Society Southwestern Ontario's Windsor chapter, Alzheimer Society of Windsor &
   Essex County, March of Dimes Canada's After Stroke programme) were genuinely new or
   re-confirmations of existing pass-1 candidates. Found: all four are ALREADY pass-1 candidates
   with near-identical catchment quotes independently arrived at — reclassified from "new
   candidate" to "correction/enrichment under the pass-1 name" per the brief's explicit format
   rule, and flagged the discrepancy against the coordinator's handoff description (which had
   characterized the ALS Society find as "new").

### Verified absences (orchestrating agent's own work)
- **HDGH Dual Diagnosis Outreach Service page** — confirmed as of 2026-09-14: `curl -L` returns
  HTTP 200 but the effective final URL (`curl -o /dev/null -w "%{url_effective}"`) is
  `https://www.hdgh.org/` — a silent redirect to the homepage. "Dual diagnosis" does not appear
  anywhere in the homepage body. `https://www.hdgh.org/sitemap.xml` returns 404. Not resolved to
  a working URL this pass.
- **Windsor Essex Employment Group (WEEG)** — re-confirmed genuinely unreachable by eight
  independent method-attempts across two passes (see step 4 above).

### Caps / truncations / could not settle (orchestrating agent's own work)
- **Chasing Hazel Foundation** and **Sharing A Purpose** — both real, both disability-explicit,
  but neither org's physical Windsor-Essex address was found in the pages fetched. Catchment is
  inferred solely from Up About Down listing them as "community partners." Shipped as candidates
  at medium confidence with the caveat stated.
- **iCan Shine** — the camp-locator tool is JS/map-based, not present in the curl-fetched raw
  HTML. Not forced further given the volume of other leads to chase.
- **Windsor District Ostomy Support Group** — genuinely not pursued by the orchestrating agent
  directly (found independently by sub-agent 1's healthline sweep instead — see main file).
- **Erie Shores HealthCare** and **Canadian Hearing Services (Windsor)** — both real, live sites,
  but a full disability-programme read-through was judged out of this modality's scope (hospital
  surfaces belong to `12_pass2_angles` item 5; CHS's Windsor office is a JS-rendered
  locations-page gap needing a browser fetch, not chased further to avoid duplicating effort).

### "I ran out of search"
No leg of this three-way sweep used WebSearch (consistent with the standing ban across the whole
session). Every lead was reached via a direct URL either already named in a findings file,
guessed from the org name, discovered via a site's own form/nav/sitemap, or (for the OTF
database) constructed from the site's own filter-form field names.

## Tool-call tally (orchestrating agent, item-4 portion only)

Approximately 55 Bash/curl invocations, 1 WebFetch call, 1 real-browser `navigate` call, 0
WebSearch calls, plus the read-back and reconciliation of both sub-agents' full output (not
their summaries alone). Sub-agent tallies are reported separately above.

## Extractor dry-run

`python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool
--dry-run` was run after assembling this merged file; see the orchestrator report (sent
separately) for its output. The one pre-existing cross-modality duplicate it flags (MHCSEA / Ten
Friends Diner, against `11_pass2_gapfill.md`/`12_pass2_angles.md`) is noted in this file's and
the main findings file's text for whoever performs the pool-to-data merge; it was not resolved
here since that merge happens outside this modality's scope.
