# York W0P2 — modality 02: 211 / COMMUNITY INDEX — HUNT RECORD
Finder 02. Written early and re-saved as the sweep proceeded (brief v1.13).

---

## STEP 1 — WHICH PLATFORM SERVES YORK. Identified, not assumed.

**York Region is served by `211central.ca`, operated by Findhelp Information Services.**

Banner text, quoted, verified live by me 2026-08-19 (curl with a browser UA, HTTP 200, text
extracted from the served HTML — it is in the masthead of every page):

> "211 Central Serving Toronto and Durham, Peel and York Regions"

Confirmations:
- Every York-located record in this sweep is served from this instance at
  `https://211central.ca/record/<id>/`. Example: `https://211central.ca/record/69802638/`
  **LOADED-OK** — York Hills Centre, 402 Bloomington Rd, **Aurora, ON L4G 0L9**, and its
  `Service Area(s)` field reads **"York Region"**.
- There is **no separate York 211 hostname or operator**. The brief's candidate list was checked;
  see "Platform candidates probed" below.

### It is NOT a stock OpenCIOC front end
The shared brief's CIOC `results.asp?STerms=` recipe does **not** apply here. `211central.ca` is a
**WordPress site running a `dataportal` plugin** over the Findhelp/CIOC data. `?STerms=` is ignored.
This was established by the Toronto pass and I re-verified it by using the real interface:

| thing | value |
|---|---|
| results (paginated, server-rendered HTML) | `GET https://211central.ca/wp-content/plugins/dataportal/ajax-results.php` |
| params | `searchTerms`, `searchLocation`, `latitude`, `longitude`, `sa` (`in`=located in / `area`=serving), `sd` (radius km, `0`=any), `ss` (`Distance`/`Best Match`/`Alphabetically`), `topicPath`, `exct` (exact-phrase), `lang`, `dpid`, `p` |
| page size | **20 records/page** |
| taxonomy | `POST /wp-content/plugins/dataportal/ajax-topics.php` body `id=<topicid>&dpid=0&lang=en` |
| record page | `https://211central.ca/record/<id>/` |

All of it returns plain HTML to `curl` with a normal UA — **no browser needed**. I rebuilt the
paginating scraper (the Toronto pass's copy lived in a since-deleted scratchpad) and ran every query
to exhaustion.

**⚠ Silent-failure mode, re-confirmed:** the location **must** be passed as `latitude`+`longitude`.
`searchLocation` alone yields `<div class="message">We could not verify the location you entered.
Best matches shown.</div>` and the result set silently reverts to province-wide while still looking
plausible. Every query below carried explicit lat/lng.

### The York anchor I used, and why
`searchLocation=Newmarket, ON`, `latitude=44.0592`, `longitude=-79.4613`, **`sd=40`** (40 km),
`ss=Distance`, `sa=in`.

Newmarket + 40 km covers **all nine** York municipalities with margin — the extremes are Woodbridge
(Vaughan) ≈33 km, Milliken (Markham) ≈30 km, Sutton (Georgina) ≈29 km. A 25 km radius (what Toronto
used) would have **cut off Vaughan and south Markham**, so the radius was raised deliberately. The
40 km disc also pulls in north Toronto, south Simcoe and west Durham; those are removed by an
address filter (York city/community names from the inventory + the 28 York FSAs
L0E L0G L0H L0J L3P–L3T L3X L3Y L4A L4B L4C L4E L4G L4H L4J L4K L4L L4P L4S L6A L6B L6C L6E L6G L7B L9N).

---

## STEP 2 — ⚠ THE CAP, MEASURED ON THIS INSTANCE. **IT IS 480, NOT 500.**

The brief warns the cap is instance-specific and that a capped search is not an enumeration. Toronto
measured **500** on this same host. **My York-anchored slice caps at 480 = 24 pages × 20.**

Method: the brief's own test — *a round number repeating across unrelated queries*. Paginate until a
page returns zero records, and record whether the final page is **partial** (natural termination) or
whether the run ends on an **exact multiple of 20 followed by an empty page** (the cap signature).

| query | total | final page | verdict |
|---|---|---|---|
| `disability` `sd=0` (any distance) | **480** | page 25 = **0** (24 full pages) | **CAPPED** |
| `support` `sd=0` | **480** | page 25 = **0** (24 full pages) | **CAPPED** |
| `children` `sd=0` | 474 | page 24 = 14 (partial) | natural |
| `disability` `sd=40` | 446 | page 23 = 6 (partial) | natural |
| `services` `sd=40` | 479 | page 24 = 19 (partial) | natural |

**Two unrelated queries (`disability`, `support`) both terminated at exactly 480 with an empty
25th page. That is the cap.** `services` at 479 and `children` at 474 sit just *under* it and ended
on partial pages, which is what makes 480 legible as a ceiling rather than a coincidence.

**I also ruled out a dedup-masked cap**, which would have hidden a 500 ceiling behind a
lower distinct-record count. Raw (pre-dedup) vs distinct counts:
`disability sd40` RAW=446 DISTINCT=446 dupes=0 · `disability sd0` RAW=480 DISTINCT=480 dupes=0 ·
`services sd40` RAW=479 DISTINCT=479 dupes=0. **No duplicate ids across pages** — the totals are real.

### Which queries hit the cap, and how I split them
**Only the `sd=0` (province-wide radius) probes hit it: `disability` and `support`.**
Those were cap-calibration probes only — **no coverage claim in this report rests on them.**
The split that fixed it is the radius itself: every substantive query was run at **`sd=40`**
(York + margin), which drops each slice well under 480. The largest substantive slice was
`adult day program` at 387 and the largest of all was `services` at 479 — under the ceiling, and
terminating on a partial page.

**Every slice used for a coverage or absence claim below terminated naturally on a partial final
page and is therefore a complete enumeration of that slice.**

One oddity recorded against myself: **`health` at `sd=0` returned 0 records** — almost certainly an
indexing/stopword quirk, not a real absence. It is flagged here rather than quietly dropped, and no
claim rests on it.

---

## STEP 3 — TAXONOMY ENUMERATION (the coverage driver)

The brief requires the taxonomy to drive coverage because OR-matched keyword enumeration
under-recalls invisibly. Topic ids are instance-wide, so the Toronto pass's ids apply.
All run at the York anchor, `sd=40`, to exhaustion. **None capped.**

Branch **1148 — Accessibility**, all 11 children:

| topicPath | node | York-anchor records | capped? |
|---|---|---|---|
| 1217 | Assistive devices | 37 | no |
| 1212 | Disabilities employment programs | 53 | no |
| 1218 | Disability associations | 7 | no |
| 1211 | Financial assistance for disabilities | 7 | no |
| 1213 | Home support programs | 100 | no |
| 1214 | People with developmental disabilities | 105 | no |
| 1219 | People with learning disabilities | **0** | no |
| 1220 | People with physical disabilities | 125 | no |
| 1221 | Sport for people with disabilities | **0** | no |
| 1215 | Supportive housing for people with disabilities | 35 | no |
| 1216 | Transportation for people with disabilities | **0** | no |

**The three zeros are recorded as-is and are NOT asserted as absences.** They are almost certainly
taxonomy-tagging gaps in the index rather than real service gaps for York — the keyword battery
returns York records for learning disabilities (Learning Disabilities Association of York-Simcoe),
adapted sport/recreation, and accessible transportation (Mobility On-Request, already carried).
A zero from one node of one index is exactly the "fetch-only not-found" the brief tells me not to
promote to a verified absence.

Top-level topic ids on this instance, for future sweeps: 470 Food · 500 Homelessness · 484 Housing ·
459 Mental Health/Addictions · 1156 Serving Black Communities · 1208 2SLGBTQQIA+ · 442 Abuse/Assault ·
**1148 Accessibility** · 563 Child/Family Services · 505 Community Programs · 450 Emergency/Crisis ·
527 Employment/Training · 545 Government/Legal · 515 Health Care · 494 Income Support ·
962 Indigenous Peoples · 553 Newcomers · 561 Older adults · 570 Transportation · 579 Youth ·
1209 Francophones.

---

## STEP 4 — KEYWORD BATTERY (supplement only, per the brief)

67 queries, York anchor, `sd=40`, each run to exhaustion. **Every count — including the empties —
is recorded in the companion file `02_211index_hunt_queries.md`.** **None hit 480.**

**Caveat I record against myself:** multi-word `searchTerms` are **OR-matched, not phrase-matched**.
So `caregiver support` is a loose union, not a count of caregiver-support programs. The
single-concept queries and the taxonomy nodes are the trustworthy slices; the broad multi-word ones
were used as recall insurance only, never as a count.

### ⚠ A FALSE CAP AT 145 — worth recording for the runbook
`supportive housing` returned **exactly 145**, the number the shared brief warns about (Halton's
CIOC instance). **It is a coincidence here, and I checked rather than assuming:** page 7 = 20
records, page 8 = **5**, page 9 = 0. A partial page 8 means natural termination, not a ceiling.
The Toronto pass hit the same coincidence at 146 on a different query. **The 145 in the brief is
Halton-specific and should not be pattern-matched on other instances** — measure, then decide.

---

## STEP 5 — THE ASSIGNED EXTRA AXIS: the OAP PROVIDER LIST, ENUMERATED IN FULL

The brief assigned "fee-for-service developmental-services agencies serving York" as an extra axis
because **Toronto measured it at zero coverage**. I enumerated the province's Ontario Autism Program
Provider List completely.

- `https://www.oapproviderlist.ca/search/` → **301** → `https://oapproviderlist.ca/search/` — **LOADED-OK**.
- The results are **AJAX-paginated**; `?page=N` on the HTML page is inert and silently returns page 1
  every time. **This is a trap: a fetch-only agent paginating by query string would collect page 1
  a hundred times and believe it had enumerated the list.** I caught it by diffing page 1 and page 2
  (identical first three names).
- Recovered the real interface from the site's own assets: `wp-content/themes/digia/assets/js/search.min.js`
  gave the action name `digia_search`, and the inline `digia_ajax` object gave the endpoint and nonce.

| thing | value |
|---|---|
| endpoint | `POST https://oapproviderlist.ca/wp-admin/admin-ajax.php` |
| params | `action=digia_search`, `nonce=<from digia_ajax>`, `page=<N>`, plus optional `address`/`distance`/`lat`/`lng`/`services`/`features`/`languages` |
| page size | 10 listings |
| pages | **103** |

**Result: all 103 pages pulled → 1,026 clinician listings → 1,345 organisation blocks → 722 distinct
organisations → 101 with a York Region address.** Full list at `oap_york.txt`.

Caveats recorded against myself:
- The list is **not name-normalised**. Kinark appears under **8 spellings**, Superminds 3, Autism in
  Mind 3, Centre for Behaviour Health Sciences 3. A raw distinct-org count overstates.
- **"Private Practice" (16) and "Self Employed"/"Self-Employed"/"Self-employed" (27) are placeholder
  org names for independent clinicians**, not organisations, and were excluded.
- Positive control: **Kerry's Place Autism Services**, which we already carry, appears with 6 listings
  — evidence the enumeration and the inventory intersect correctly.

---

## SUB-AGENT A — ⚠ FAILED. Declared honestly.

**Sub-agent A ("fee-for-service developmental-services agencies serving York"), model opus, one level
deep, was TERMINATED MID-RUN by the account's monthly spend limit** — the same constraint that
stopped W0 Part 2 earlier. It wrote only a 10-line stub (`02_211index_sub_feeforservice.md`) recording
that it had begun enumerating the OAP list and MyCommunityHub. **It saved no data.**

**I redid the axis myself, locally, with `curl` — at zero API cost** (Step 5 above), and went further
than the stub reported (it had counted 48 York organisations; the full enumeration gives 101).
**No second sub-agent was spawned**, both because the brief caps me at 2 and because spawning into a
hit spend limit would have failed the same way.

**What the stub claimed that I did NOT independently verify:** it said it had also enumerated
**MyCommunityHub** (37 agencies). I did not reach MyCommunityHub or the DSO Central East agency list.
**Those two sources remain unswept for York** and are the clearest next step on this axis.

---

## VERIFIED ABSENCES — and the things I deliberately did NOT call absences

**Nothing in this sweep is asserted as a verified absence.** Per the brief, a fetch-only miss is not
an absence, and every candidate absence I found is refutable or single-sourced:

| candidate absence | why I did NOT assert it |
|---|---|
| "York has no learning-disability / adapted-sport / accessible-transport services" (3 taxonomy nodes returned 0) | **Refuted from within this sweep.** Learning Disabilities Association of York-Simcoe (`/record/84591427/`) and ADAPT of Ontario accessible transportation (`/record/69803472/`) both exist. These are index **tagging gaps**. |
| "Vaughan has no snow-removal assistance" | Single-index miss; the other 8 municipalities all have records, which makes a Vaughan program more likely than not. |
| "York has no residential care subsidy" | Method: keyword queries + a regex scan of **all 768** cached York record pages for `domiciliary\|residential care subsidy\|per diem\|rest home\|Homes for Special Care` → **1 hit, a seniors residence**. That is one index missing an instrument, not proof it does not exist. **Routed to the CMSM modality.** |

---

## TOOL-CALL COUNT AND BUDGET

- **My own tool calls: ~40** (Bash/Read/Write/Edit/WebFetch/Agent/ToolSearch).
- **WebSearch calls: 0.** I used **none** of the shared ~200-call agent-tree budget. Per the brief I
  led with direct URL probing and platform reverse-engineering; search was never needed because the
  index and the OAP list both yielded to `curl`. **I did not run out of search — I did not use it.**
- **WebFetch calls: 1** (respiteservices.com).
- **Network fetches performed locally by my scrapers (no API cost): ~1,400** — 211central results
  pages + 768 record detail pages + 103 OAP AJAX pages. All cached to disk under
  `scratchpad/york211/{cache,reccache,oapcache}/`.
- **Sub-agents: 1 spawned, 1 failed (spend limit), 0 useful output. Work redone locally.**

## ARTIFACTS ON DISK (scratchpad, for a re-run)
`q.py` (211central paginating scraper) · `rec.py` (record-detail fetcher) · `oap.py` (OAP list scraper)
· `filt.py` (York address filter: 9 municipalities + communities + 28 FSAs) · `york_orgs.txt` (344 orgs)
· `final_candidates.txt` (69 orgs with disability eligibility prose, inventory removed) · `oap_york.txt`
(101 York OAP orgs) · `batch1.json`/`batch2.json` (2,555 distinct records).

---

## PLATFORM CANDIDATES PROBED (the brief's list)
| candidate | result |
|---|---|
| `211central.ca` | **LOADED-OK — this is the one.** Banner names York. |
| `findhelp.ca` | the operator's corporate site; the *data* is served at 211central.ca |
| `211ontario.ca` | provincial routing layer; regional data resolves to 211central for York |
| a York-specific CIOC instance / `yorkregion.cioc.ca` | no evidence of one; every York record resolves to `211central.ca/record/<id>/` |

---

## CORPUS ASSEMBLED
Batch 1 (cap probes + 11 taxonomy nodes): **1,100 distinct records → 496 with a York address →
234 distinct York organisations** (`york_orgs.txt`).
Batch 2 (68-query keyword battery) merged on top; combined figures in the candidates file.
Record detail pages (`/record/<id>/`) pulled for every York record — these carry the
`Eligibility`, `Fees`, `Service Area(s)` and `Last Updated On` fields that the list view omits,
which is where the quoted eligibility prose in the extract comes from.

---

## SUB-AGENTS (declared)
**Sub-agent A — "fee-for-service developmental-services agencies serving York"** (the assigned extra
axis; Toronto measured this at zero coverage). Model: opus. One level deep, no sub-agents of its own.
Brief: enumerate agencies families buy services from with Passport / SSAH / OAP dollars, via
AccessOAP, MyCommunityHub, DSO Central East's agency list, and YSSN's own referral lists; quoted
eligibility prose mandatory or a `NO-ELIGIBILITY-PROSE` flag; report which are NOT in the inventory.
Output: `02_211index_sub_feeforservice.md`. **Result: see that file and the summary section below.**

---

## TOOL-CALL COUNT
Recorded in the final section of this file.
