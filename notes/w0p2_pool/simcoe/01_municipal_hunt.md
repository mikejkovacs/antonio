# Simcoe W0P2 — MODALITY 01 MUNICIPAL — HUNT RECORD

Finder: FINDER 01 (lead), 2026-08-19. Area = County of Simcoe service area, **18 municipal sites** (16 county members + separated cities Barrie and Orillia).
Split: lead agent took **Barrie · Orillia · the county-wide transit picture**; two sub-agents took the 16 member municipalities.

**ran out of search: no**

---

## METHOD — what actually worked, in order of yield

1. **Sitemap enumeration beat everything and cost zero search budget.** `barrie.ca/sitemap.xml` returned 2,457 URLs in one 543 KB fetch; a single offline grep surfaced the inclusion, camp-access, specialized-transit, accessible-parking and property-tax-deferral pages before any search was run. Barrie is Drupal, not WordPress (`/wp-json/wp/v2/pages` → 404).
2. **`simcoe.ca` IS WordPress** (Yoast `sitemap_index.xml` with post/page/projects/rgi_properties children). Its **`/wp-json/wp/v2/search?search=…&per_page=30` endpoint enumerated the whole LINX subtree with no keyword cap and no search budget.** This is finding 10 in the brief, confirmed on this area. Recommend every remaining Simcoe modality use it.
3. **Link extraction from raw HTML found what both sitemaps hid** — see the Orillia structural finding below.
4. **Raw-HTML keyword scanning caught the accordions** that rendered-text extraction drops (finding 2). Two of the day's best finds were inside collapsed blocks.

## THE SINGLE MOST IMPORTANT STRUCTURAL FINDING — Orillia recreation is on a different domain

`orillia.ca` has **no recreation-programs section at all**. Its XML sitemap (183 URLs) and its own HTML `/sitemap/` page agree and both omit it. Recreation lives at **`orilliarec.ca`**, reachable only through a single "Recreation" link. I found it by extracting every `href` from the raw HTML of `https://www.orillia.ca/explore-and-play/` and diffing against the sitemap, which surfaced `href="https://www.orilliarec.ca/"`.

**A fetch-only sweep of orillia.ca would have recorded three false absences** — no recreation fee assistance, no inclusion support, no camp support. All three exist on the other domain. `orilliarec.ca/sitemap.xml` then enumerated 29 URLs including `/accessibility/` and the camps page.

## SOURCES AND QUERIES RUN

### Sitemap / API enumeration (no search budget)
| Source | Result |
|---|---|
| `https://www.barrie.ca/sitemap.xml` | 200, 542,970 bytes, **2,457 URLs** — LOADED-OK, mined offline |
| `https://www.barrie.ca/wp-json/wp/v2/pages?per_page=1` | 404 — Barrie is NOT WordPress (Drupal) |
| `https://www.orillia.ca/sitemap.xml` | 200, **183 URLs** — LOADED-OK but **PARTIAL** (see below) |
| `https://www.orillia.ca/wp-json/wp/v2/pages?per_page=1` | 404 — not WordPress (Govstack platform) |
| `https://www.orillia.ca/sitemap/` (HTML) | 200, 87,581 bytes — matches the XML sitemap; confirms the omission is systematic, not a stale XML file |
| `https://www.simcoe.ca/sitemap.xml` | 200 → 301 to `simcoe.ca/sitemap_index.xml`, 18 child sitemaps — **WordPress confirmed** |
| `https://simcoe.ca/wp-json/wp/v2/search?search=linx` | 200, 30 results — full LINX subtree |
| `…?search=accessible` · `…?search=support%20person` · `…?search=transit` | 200, 30 results each — no cap hit at per_page=30 |
| `https://www.orilliarec.ca/sitemap.xml` | 200, 6,748 bytes, **29 URLs** — LOADED-OK |
| `https://www.orilliarec.ca/sitemap_index.xml` | 404 |
| `https://www.orilliarec.ca/wp-json/wp/v2/pages?per_page=100` | 404 — not WordPress |

### Pages loaded in full — BARRIE (all HTTP 200 unless noted)
`/community-recreation-environment/recreation-programs/inclusion-programs-services` (254,650 b) · `…/inclusion-programs-services/inclusion` (303,670 b) · `/services-payments/permits-licences-applications/camp-access-program` (152,230 b) · `…/disabled-parking-authorization` (159,348 b) · `…/property-tax-deferral-application` (145,873 b) · `…/barrie-transit-attendant-card` (147,014 b) · `…/recaccess-program` (157,066 b — **see the transient-404 note**) · `/services-payments/transportation-parking/barrie-transit/specialized-transit` (269,307 b) · `…/barrie-transit/fares-passes` (261,235 b) · `/community-recreation-environment/accessibility-inclusivity` (269,040 b) · `/services-payments/transportation-parking/parking` (273,556 b) · `/services-payments/road-sidewalk-maintenance/winter-maintenance`

### Pages loaded in full — ORILLIA (all HTTP 200)
`orillia.ca`: `/my-government/city-administration/accessibility/` (70,200 b) · `/roads-and-environment/getting-around/transit/accessible-transportation/` (82,101 b) · `…/transit/transit-schedule-and-fares/` (76,310 b) · `/roads-and-environment/roads-and-sidewalks/snow-clearing/` (72,709 b) · `/roads-and-environment/parking/` · `/roads-and-environment/parking/parking-permits/` (67,882 b) · `/living-here/my-property/property-taxes/` (70,918 b) · `/living-here/community/children-and-youth/` (58,166 b) · `/explore-and-play/arenas-pools-and-facilities/` (57,211 b) · `/explore-and-play/`
`orilliarec.ca`: `/accessibility/` (50,152 b) · `/recreation-and-culture/programs-leagues-and-camps/camps/` (73,124 b) · `…/programs-and-activities/` (74,212 b) · `/parks-facilities-and-rentals/orillia-recreation-centre/` (140,058 b) · `/recreation-and-culture/swimming-and-aquatics/swimming-lessons/` (76,300 b)

### Pages loaded in full — COUNTY (simcoe.ca, all HTTP 200)
`/residents/linx-transit/fare-information/` (168,013 b) · `/residents/linx-transit/accessible-transit/` (172,103 b) · `/residents/linx-transit/accessible-transit/support-persons-linx/` (168,346 b)

### WebSearch calls made by the lead agent: **1**
- `City of Orillia Ontario by-law tax relief low-income seniors low-income persons with disabilities deferral section 319` → returned only OTHER municipalities' by-laws (Kawartha Lakes, Guelph, Ottawa, Oakville, Mississauga) plus the provincial application form (Central Forms Repository 013-0257). **Nothing for Orillia.** Did not settle the question → phone ledger.

## BLOCKED / AWKWARD FETCHES AND HOW I GOT ROUND THEM

1. **`barrie.ca/…/recaccess-program` returned a TRANSIENT 404.** The URL is present in `sitemap.xml` AND is linked by `href` from two pages I had already loaded successfully. Per the brief's rule (a 404 is "URL moved" until proven otherwise) I did not record an absence. Retried with full browser headers (`Accept`, `Accept-Language`) → **HTTP 200 with real content**; independently confirmed via `https://r.jina.ai/https://…` → 200, `Title: recACCESS Program`. **The page is live; the first 404 was an edge artifact.** A finder who had stopped at the first fetch would have written "Barrie has no recreation fee assistance programme," which is false. Recording this because it is a reproducible failure mode on barrie.ca, not a one-off.
2. **`orillia.ca/search/?q=…` is JS-rendered** — returns the page chrome and zero results to a fetch. Not usable for enumeration; I used sitemap + link extraction instead.
3. **`orillia.civicweb.net/filepro/documents/` and `/Portal/`** both return HTTP 200 but their document search is JS-driven and yielded no extractable results. This is what blocked the s.319 by-law question → phone ledger.
4. **A `grep -oiE '.{140}disabled.{140}'` against an 70 KB HTML file backtracked catastrophically and had to be killed.** Re-ran the same extraction in Python. Noting it so a later finder does not lose time the same way: use Python for context windows around a match, not variable-width regex in grep.

## VERIFIED ABSENCES ESTABLISHED BY THE LEAD AGENT (method named for each)

| Cell | Where | Verdict | Method |
|---|---|---|---|
| `snow_or_yard_assistance` | **Barrie** | NEGATIVE | **Stated by the source, twice**: "The City does not remove driveway snow windrows" / "the City does not provide this service". Loaded the full Winter Maintenance page including FAQ blocks, reached by sitemap enumeration of every snow/winter URL. Corroborated by a **December 2025 memo to Council** costing the option at $12M/yr + $8.5M equipment. No disability or senior exemption. |
| `snow_or_yard_assistance` | **Orillia** | NEGATIVE | **Stated by the source**: "The City does not clear windrows or provide assistance to remove snow pushed onto private property." Full page load. |
| `low_income_transit_fare` | **Barrie** | NEGATIVE | Read the COMPLETE fare/pass/ride-card/special-pass tables. Only categories are age-based + CNIB + GO transfer. No income or ODSP fare. |
| `low_income_transit_fare` | **County LINX** | NEGATIVE | Read the complete Fare Information page; cross-checked via the uncapped WordPress REST search. Only Adult/Child/Student/Senior × 3 zones. |
| `property_tax_relief_disability` | **Orillia** | **UNSETTLED → PHONE** | Not asserted as an absence. Page load + raw-HTML check (the two "disabled" hits are `<!-- disabled -->` nav comments, so not an accordion miss) + JS-blocked site search + JS-blocked CivicWeb + 1 WebSearch. Barrie's equivalent by-law exists, so absence is NOT the safe default. |

## SUB-AGENTS SPAWNED — 2, one level deep, both `model: "opus"`, neither permitted to spawn

- **SUB-NORTH** — Midland, Penetanguishene, Tay, Tiny, Severn, Ramara, Oro-Medonte, Springwater. Briefed to confirm the two carried programmes in its patch (Tiny Affordable Recreation, Oro-Medonte Recreation Fee Assistance) as corrections-checks, hunt waterfront adaptive equipment hard, and settle 5 cells per town. Output → `01_sub_north.md`.
- **SUB-SOUTHWEST** — Bradford West Gwillimbury, Innisfil, New Tecumseth, Adjala-Tosorontio, Essa, Clearview, Collingwood, Wasaga Beach. Briefed to confirm Collingwood Affordable Recreation and Innisfil F.A.I.R., check the beach-parking APP question at Wasaga/Collingwood, and settle the same 5 cells per town. Output → `01_sub_southwest.md`.

Both were given the measured tooling rules verbatim (Ontario-suffixed searches, WP REST first, accordion/`textContent` trap, jina-200-is-a-block, scratchpad-not-/tmp, ~25 WebSearch cap each to protect the shared agent-tree budget, write-early-and-re-save). Returns recorded in the section below once received.

## LEAD-AGENT TOOL-CALL COUNT AND RUNTIME
Approximately **32 tool calls** (1 WebSearch · ~20 Bash batches covering ~45 individual HTTP fetches · 3 file writes/appends · sub-agent launches). Ran roughly 25 minutes of wall clock before handing off to sub-agent returns. Chrome MCP tools were loaded but **not needed** — every page that mattered yielded its accordion content to raw-HTML inspection, which is cheaper; the one case that genuinely needed a browser (JS-driven CivicWeb search) went to the phone ledger instead.

## NOTES FOR THE ORCHESTRATOR
- The Barrie Inclusion Services find **overlaps with an entry another finder already wrote into `notes/phone_ledger.md`** under the simcoe section (the camp one-to-one subsidy question). Independent rediscovery, not a conflict — treat as corroboration.
- **`accessible_parking_municipal` needs TWO rows, not one.** Barrie's exemption covers ANY paid space citywide; Orillia's covers only MARKED accessible spaces. A single "Simcoe" row would be wrong in one of the two cities.
- Barrie and Orillia each carry a **CNIB free-fare** provision with near-identical wording. Worth checking whether the remaining transit-operating towns (Midland/Penetanguishene, Collingwood, BWG, Wasaga, New Tecumseth) share it — that would be a pattern, not three coincidences.
- Flagged per the brief: I saw nothing bearing on the NSM-vs-Central **Ontario Health atHome** split in the municipal modality.
