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

68 queries, York anchor, `sd=40`, each run to exhaustion. Counts recorded in
`02_211index_hunt_queries.md` (companion file). **None hit 480.**

**Caveat I record against myself:** multi-word `searchTerms` are **OR-matched, not phrase-matched**.
So `caregiver support` is a loose union, not a count of caregiver-support programs. The
single-concept queries and the taxonomy nodes are the trustworthy slices; the broad multi-word ones
were used as recall insurance only, never as a count.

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
