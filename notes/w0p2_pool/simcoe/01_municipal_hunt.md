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

---

## SUB-AGENT RETURNS (both completed; both files read back by the lead, per the brief)

### SUB-NORTH — `01_sub_north.md`, 383 lines, `ran out of search: no`
- **Reported:** ~40 tool calls · **6 WebSearch of ~25 allowed** · 5,358 sitemap URLs enumerated at zero search cost.
- **Counts:** HIGH 5 · MEDIUM 3 · LOW 3 · 3 reported-but-failing-the-scope-bar · 2 corrections to carried rows.
- **Best finds:** Midland s.319 property tax relief (ODSP-any-age hook, extracted from a live 3-page PDF with pypdf) · Tay Accessibility and Functional Needs Registry · Snow Angels Canada.
- **Two operational flags worth carrying to the next area:**
  1. **No WordPress anywhere in North Simcoe** — all 8 domains 404'd on `/wp-json`. Brief finding 10 is not universally available; sitemaps carried the load instead.
  2. **The shared scratchpad ROOT is not safe for concurrent agents.** SUB-NORTH's fetch script was overwritten mid-run by another process and it moved to a private subdirectory. This extends brief finding 9 — it is not enough to avoid `/tmp`; **sibling agents must each use a private subdirectory** of the session scratchpad. I hit a milder version of the same thing (a helper script in the scratchpad root).
- **Disconfirmation reported rather than padded:** the brief's prior that waterfront adaptive equipment "exists in this county" **did not hold for the eight North towns** — one partially-verified Mobi-mat at Balm Beach (Tiny) across every beach page, every sitemap and two dedicated searches. SUB-NORTH reported the null. (It DOES hold for Wasaga Beach — see SUB-SOUTHWEST.)

### SUB-SOUTHWEST — `01_sub_southwest.md`, 387 lines, `ran out of search: no`
- **Reported:** ~40 tool calls · **0 WebSearch calls** — the entire 8-town sweep ran on sitemaps, an HTML site index, and WordPress REST.
- **Counts:** 16 candidate blocks — HIGH 11 · MEDIUM 4 · 3 corrections.
- **Best finds:** Breaking Down Barriers (Collingwood ILRC, charity #11881 7246 RR 0001, and the **Direct Funding delivery agent for Simcoe/Grey/Bruce**) · BWG's entire disability layer · Wasaga Beach Mobi-Chairs.
- **Method note that unlocked a whole town:** townofbwg.com has **no sitemap.xml and no WordPress REST** (both 404). Recovered via the **HTML site index at `/sitemap`** → 365 paths extracted → path grep. **Add this to the runbook: when both sitemap.xml and /wp-json 404, try `/sitemap` as an HTML page before concluding a site is unenumerable.**
- **Structural finding, independently reproduced three times:** every town's own `/accessibility/` page except Wasaga Beach's was **pure AODA policy**; the actual programs sat under `/recreation/`. Innisfil's A.I.R. and New Tecumseth's Inclusion Services are both absent from their towns' accessibility index pages. **This corroborates the lead's Orillia finding and the brief's Toronto warning: the accessibility-titled page is where the policy lives, not the programs.**

## HOW THE TWO SUB-AGENT RETURNS CHANGED THE LEAD'S OWN CONCLUSIONS

1. **The income-only recreation subsidy precedent.** SUB-NORTH escalated it rather than deciding it (correctly). I adjudicated it against `data/programs.csv`: all four carried Simcoe rec fee-assistance rows are equally income-only and each is justified as "Disability hook via recreation/camp affordability". **I therefore reversed my own OUT-OF-SCOPE call on Orillia's program.** Full reasoning in the extract's "ORCHESTRATOR DECISION ITEM".
2. **"Snow Angels" is two unrelated things.** SUB-NORTH found townships promoting **Snow Angels Canada** (a national platform where a resident CAN request help). SUB-SOUTHWEST found **BWG's "Snow Angels"**, a recognition scheme with **no way to request help**, which explicitly disclaims the national one. Either alone would have produced a wrong row. Recorded as extract record 50.
3. **`accessible_parking_municipal` cannot be generalised.** Six municipalities gave five different answers — Barrie free in ANY paid space · Collingwood free in ALL municipal paid lots · Innisfil free · Orillia free ONLY in marked accessible spaces · Oro-Medonte no exemption from the resident permit · BWG no exemption at all. **Any single "Simcoe accessible parking" row would be wrong in at least two municipalities.**
4. **The s.319 property-tax picture resolved structurally.** SUB-NORTH's Midland find + my Barrie find fit together: the 16 member municipalities are covered by an upper-tier County by-law with lower-tier intake (the shape Antonio already uses for Peel, Halton and York), while **Barrie and Orillia are separated cities that need their own by-laws**. Barrie has one. **This makes Orillia's unfound by-law LESS likely to be a true absence, not more** — which is why it stays on the phone ledger rather than being written up as a verified absence.
5. **The diff rule cost me two claims.** Diffing against `data/` before writing refuted most of my LINX PLUS+ "depth additions" (our row already carried the 1 km corridor, the Mon–Fri span and the booking line — and names which townships fall outside the corridor, which the County's own page does not) and most of SUB-NORTH's Tiny enrichment. Both are recorded as refutations in `00_corrections.md` rather than quietly dropped.

## FILES WRITTEN BY THIS FINDER
- `notes/w0p2_pool/simcoe/01_municipal.md` — findings, PART A block shape
- `notes/w0p2_pool/simcoe/01_municipal_hunt.md` — this file
- `notes/w0p2_pool/simcoe/01_municipal_extract.md` — 51 structured records + 2 decision items
- `notes/w0p2_pool/simcoe/00_corrections.md` — appended 8 entries (01-M-A … 01-M-H), each diffed against a named row id
- `notes/phone_ledger.md` — appended 2 `area: simcoe` items (Orillia s.319 by-law; Orillia Buddy Program fee)
- `notes/w0p2_pool/simcoe/01_sub_north.md` and `01_sub_southwest.md` — written by the sub-agents, read back by the lead

## TOTALS FOR THE MODALITY
- **WebSearch calls: 7 total across the whole agent tree** (lead 1 · SUB-NORTH 6 · SUB-SOUTHWEST 0) against a ~200 shared ceiling. Sitemap/REST/HTML-index enumeration did essentially all the work.
- **Tool calls: ~112** (lead ~32 · SUB-NORTH ~40 · SUB-SOUTHWEST ~40).
- **ran out of search: no** — for the lead and for both sub-agents.
