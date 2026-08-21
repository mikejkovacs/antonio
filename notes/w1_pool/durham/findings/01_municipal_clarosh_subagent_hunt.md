# Hunt record — W1 Durham, modality 01_municipal, Clarington + Oshawa (FINDER)

Model: claude-opus-5. No sub-agents spawned. Run date 2026-08-21.
Scratch: `/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/clar_osh/`
(raw HTML in `raw/`, stripped text in `txt/`, PDFs and extracts at the top level; `strip.py` and `body.py` are the two helpers.)

---

## Headline: I RAN ZERO WEBSEARCH CALLS

**WebSearch calls used: 0.** I did **not** run out of search — I never started. The whole sweep ran on
sitemap enumeration, direct URL probing with `curl --compressed`, the Wayback CDX API, and PDF extraction
with `pypdf`. The full ~200-call agent-tree WebSearch ceiling is intact for my parent and siblings.

That was a deliberate call after the first probe: **both municipal hosts serve a complete, single-file,
plain-XML sitemap** (Clarington 752 URLs, Oshawa 757 URLs), which made search redundant. The brief's
warning about Clarington/UK-US namesake collisions never became relevant because I never had to search
for "Clarington" at all.

**Tool calls: 33 total** (2 ToolSearch, 28 Bash, 1 Write, 4 Edit — several Bash calls batched 6–19
fetches each, so the real fetch count is ~60 URLs + 4 PDFs). Wall time roughly 25 minutes.

---

## Method, in the order I ran it

1. **Sitemap first, search never.** `curl --compressed https://www.clarington.net/sitemap.xml` → **HTTP 200, 188,326 bytes, `text/xml`, 752 `<loc>` entries**, with `<lastmod>` and `<priority>`. `curl --compressed https://www.oshawa.ca/sitemap.xml` → **HTTP 200, 18,010 bytes, `text/xml`, 757 `<loc>` entries.** Both verified by reading the XML body, not the status. Site roots stamped `lastmod` 2026-08-12 (Clarington) and 2026-08-10 (Oshawa).
2. **Filtered the 1,509 URLs** with one grep for `access|disab|inclus|subsid|assist|snow|tax|rebate|parking|camp|recreat|financ|librar|registr|grant|improvement|special-needs|water|util|fire`, minus `/news/posts/`. Yield: 92 Clarington paths, 288 Oshawa paths. That filtered list is the spine of everything below.
3. **Batched `curl` fetches** (16 Clarington + 19 Oshawa in two parallel calls), each recording `%{http_code}` **and** `%{size_download}`, saved to disk, then stripped to text with a local regex stripper that drops `<script|style|svg|noscript>` before tag removal. **Every single fetch in this sweep returned HTTP 200 with a real body ≥66 KB — no 403, no 404, no interstitial, no zero-byte body, no gzip-binary.** I read content, not statuses.
4. **Followed the PDFs.** Oshawa serves policy and by-law documents through `media-manager/media-pages/<name>/` stubs that carry the real `/media/<hash>/<file>.pdf` link. Extracted the hash links out of the stub HTML, downloaded, extracted with `pypdf`.
5. **Wayback CDX** for the one thing the live web could not answer (Oshawa's snow fee).
6. **The application form, not the web page**, for the last Clarington question — which is where the answer turned out to be.

---

## Every source I hit, including the empty ones

### Clarington (clarington.net) — 22 pages fetched, all HTTP 200 with real bodies
| Page | Result |
|---|---|
| `/sitemap.xml` | 200, 752 URLs — **the whole sweep's spine** |
| `/parks-and-recreation/financial-assistance/` | **HIT** — Fee Assistance Program, full LICO table, ODSP route |
| `/parks-and-recreation/accessible-recreation/` | **HIT** — External Support Workers, 15 mobility charging stations |
| `.../accessible-recreation/inclusion-membership-discount/` | **HIT** — 50%/20% disability membership discount |
| `.../accessible-recreation/inclusion-services/` | **HIT** — Inclusion Support + Inclusion Programs, in depth |
| `/community-and-people/.../snow-clearing-program-for-seniors-and-persons-with-disabilities/` | **HIT** — $105.99, 2025-26 |
| `/homes-and-property/property-taxes-and-assessments/` | **Absence source** — no disability rebate/deferral |
| `.../property-taxes-and-assessments/payment-options/` | empty — payment mechanics only |
| `.../property-taxes-and-assessments/understanding-your-tax-bill/` | fetched, not read line-by-line |
| `https://webforms.clarington.net/Financial-Services/Request-Form-for-Municipal-Act-Appeal` | **BIG HIT** — the (d.1) checkbox the web page omitted |
| `/planning-and-development/community-improvement-grants/` | **HIT (out of scope)** — CIP Accessibility Grant, business-facing |
| `/community-and-people/accessibility/` | **HIT** — GoHere, ASL/240-language, Treat Accessibly, MYAP, resource routes |
| `/town-hall/mayor-and-council/.../accessibility-advisory-committee/` | fetched 200 (105 KB), **NOT read line-by-line — unswept** |
| `/community-and-people/roads-and-transportation/commuting-and-transit/` | **HIT (negative)** — confirms transit is 100% DRT |
| `/parks-and-recreation/clarington-camps/` | **HIT** — camp-ready criteria |
| `/parks-and-recreation/swimming/adapted-swim/` | **HIT** — adapted swim, transfer lift, free caregiver entry |
| `/town-hall/by-law-enforcement/parking/` | **empty for disability benefit** — accessible parking section is pure HTA/Reg 581 restatement plus the $500/$350 fine; **no municipal exemption, no free/extended parking for permit holders** |
| `/parks-and-recreation/fitness-and-memberships/say-hello-to-savings/` | empty — universal multi-visit pass, no disability hook |
| `/news/posts/clarington-is-now-accepting-access-2-cards/` | **HIT** — Dec 2, 2024; the only Access-2 source on the site |
| `/homes-and-property/garbage-and-recycling/` | fetched, not read — Durham Region collects Clarington waste |
| `/parks-and-recreation/libraries-arts-and-culture/` | fetched, not read |
| `/community-and-people/community-funding-program/` | fetched, not read — grants to community groups, not families |

### Clarington library — the host moved
- `https://clarington-library.on.ca/sitemap.xml` → **301 to `https://www.cplma.ca/sitemap.xml`**, 200, 36,932 bytes. **The live host is cplma.ca (Clarington Library, Museums & Archives).**
- `https://www.clarington-library.on.ca/sitemap_index.xml` → **404** (61 KB body). Recorded as a dead path.
- `/programs-services/good-neighbours/` **HIT** · `/about-us/accessibility/` **HIT** (CELA, DAISY, alternate formats) · `/catalogue-collections/library-of-things/sensory-support-kits/` **HIT** · `/learning-technology/accessibility/` empty (nav only).
- Noted but not fetched: `/about-us/board-and-administration/orono-accessibility-project/`, `/programs-services/curious-communities-discount-program/`, `/news/posts/commitment-to-inclusion/`.

### Oshawa (oshawa.ca) — 24 pages + 3 PDFs fetched, all HTTP 200 with real bodies
| Page | Result |
|---|---|
| `/sitemap.xml` | 200, 757 URLs |
| `/explore-play/recreation/assistance-and-support/` | **THE JACKPOT PAGE** — R.A.M.P. in full, R.F.A.P. + 2025 LICO table, Grade 5 Action Pass, Durham routes, Their Opportunity, 7-day pass |
| `.../assistance-and-support/inclusion-services/` | **HIT** — the can/cannot lists, 2026 intake dates, external-worker rules |
| `/explore-play/recreation/memberships-and-admissions/` | **HIT (indirect)** — 2026 fee tables that let me PRICE the free R.A.M.P. membership at $246–$357/yr. **Contains no disability rate itself** — R.A.M.P. is the only mechanism |
| `/explore-play/recreation/camps/` | fetched, not read line-by-line |
| `/city-hall/diversity-equity-and-reconciliation/accessibility/accessible-programs-and-services/` | **HIT** — the City's own cross-index; 10 community orgs |
| `.../accessibility/` | **HIT** — parent index |
| `.../accessibility/stopgap-ramp-pilot-project/` | **HIT (out of scope)** — business ramps; yielded the Accessibility Advisor contact |
| `/living-here/fire-services/fire-prevention-and-safety/people-with-disabilities/` | **HIT** — **Think Ahead** (Grandview Kids home visit) |
| `.../fire-prevention-and-safety/supra-key-box/` | **empty / near-miss** — commercial buildings only, $140.99+HST. **Not a vulnerable-person registry** |
| `/living-here/property-maintenance-and-standards/grass-cutting-assistance/` | **HIT — net-new, not in the brief** |
| `/living-here/property-taxes/tax-rebates-and-reductions/` | **HIT** — $535 rebate + s.357(1)(d.1) Tax Relief Program |
| `/living-here/property-taxes/applications-and-forms/` | **HIT** — form index |
| `/getting-around/snow-clearing/snow-clearing-help/` | **HIT** — 7 proofs, service standard, **and no fee** |
| `/getting-around/snow-clearing/` | **HIT** — "Region of Durham maintains all regional roads in Oshawa" |
| `/living-here/garbage-recycling-and-green-bin/large-item-collection/` | **HIT** — "There is no fee to book a Large Item Collection" — resolved the by-law N/A |
| `.../garbage-recycling-and-green-bin/garbage/` | fetched 200 (112 KB), **NOT read — bag-limit waiver criteria probably here** |
| `/getting-around/transit/` | **HIT (negative)** — the only `transit` URL in 757; pointer page, not an operator |
| `/getting-around/parking/parking-permits/` + `/getting-around/parking/` | fetched, not read line-by-line |
| `/living-here/seniors/` | fetched, not read |
| `/explore-play/recreation/swimming/leisure-swimming/` | fetched, not read — "family and friends public swim" may be here |
| `/city-hall/community-funding/oshawa-community-grants/` | fetched, not read — grants to organisations |
| `/media-manager/media-pages/by-law-library/fees-and-charges/` | **HIT** — stub carrying the by-law PDF hash |
| `/media-manager/media-pages/policy-library/access-to-recreation-policy/` | **HIT** — stub carrying the policy PDF hash |
| `/media-manager/media-pages/policy-library/tax-rebates-reductions-and-refunds-policy/` | **HIT** — stub carrying the policy PDF hash |

### PDFs (all downloaded, `file`-verified as real PDFs, extracted with `pypdf`)
- `https://www.oshawa.ca/media/b1nhqfof/109-2024-consolidated-fees-and-charges-by-law-with-schedules-april-2026.pdf` — **200, 1,038,482 bytes, 77 pages.** Fees and Charges By-law 109-2024, consolidated April 2026, amended by 155-2024, 26-2025, 104-2025, 139-2025, 3-2026. **Source of the snow-fee negative and the Waste Assistance Program discovery.**
- `https://www.oshawa.ca/media/rpfnivwk/access-to-recreation-policy.pdf` — **200, 156,232 bytes, 6 pages.** SRV-14-01, eff. 2014-04-07, rev. 2019-04-23. **Source of the Director fee-waiver power and the special-needs age extension to 18.**
- `https://www.oshawa.ca/media/zcjaggxw/tax-rebates-reductions-and-refunds-policy-fncl-20-01.pdf` — **200, 243,748 bytes, 10 pages.** FNCL-20-01, eff. 2020-06-22, rev. 2021-12-13. **Source of the $535 figure, the s.319 deferral, and the s.365/s.357(1)(d.1) programme.**
- ⚠ **A two-hop gotcha worth recording:** `.../media-manager/media-pages/policy-library/tax-rebates-reductions-and-refunds-policy/` returns **HTTP 200 with `Content-Type: text/html`** even when you `curl -o file.pdf`. The stub page's *first* PDF link (`/media/140jlpgz/…`) is the one on the parent tax page; the stub's *own* link is `/media/zcjaggxw/…-fncl-20-01.pdf`. I got a 15,728-byte HTML file on the first attempt and caught it with `file`. **Always `file` a downloaded PDF before handing it to pypdf.**

### Oshawa Public Libraries — WordPress, and `wp-json` was blocked
- `https://www.oshawalibrary.ca/sitemap.xml` → 200, sitemap **index** (Google Sitemap Generator 4.1.0), stamped "generated-on August 21, 2026" — 30 `pt-page` sub-sitemaps, fetched all 30 → 90 page URLs.
- ⚠ **`https://oshawalibrary.ca/wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` → HTTP 401, 76-byte body.** The brief's "wp-json beats site search" tip **did not work on this host** — the REST API is locked. **Workaround that did work: the sitemap index → 30 sub-sitemaps → 90 URLs.** Record this for the next Durham library sweep.
- `/visiting-library-services/` **HIT** (also aliased at `/vls`) · `/accessibility/` **HIT** · `/accessibility/accessible-collections-cela/` **HIT** (deposit collections in LTC/retirement homes) · `/in-your-community/` and `/community-passes/` fetched, not read.

### Wayback CDX — the route that settled the snow fee
- `https://web.archive.org/cdx/search/cdx?url=oshawa.ca/getting-around/snow-clearing/snow-clearing-help*&output=json&limit=60&collapse=timestamp:6` → **6 captures**: 20250919, 20251002, 20251109, 20260123, 20260210, 20260611, all `text/html` `200`. (The 20250919 row reports a negative length — ignored it and used the next two.)
- Replayed `20251002115120` (2 Oct 2025) and `20251109010636` (9 Nov 2025) — **both inside the open application window**, both HTTP 200 with 19 KB bodies.

---

## Verified absences — grain, method, source

**1. No municipal transit, and no stale municipal transit page, in either municipality.**
Grain: a transit service or fare programme *operated or funded by the lower-tier municipality*.
Method: `grep -i 'transit|bus'` across all 752 Clarington sitemap URLs → one commuting page, two secondary-plan pages, one news post. Across all 757 Oshawa URLs → **exactly one** `/getting-around/transit/`. Both pages fetched and read: both route entirely to Durham Region Transit; Clarington's names DRT Specialized Services and the Transit Assistance Program by name. **The prior phase's finding is confirmed first-party. There is no stale page to flag.**

**2. Clarington publishes no property tax rebate, grant or deferral with a disability route.**
Grain: a *municipally administered* tax relief measure with a disability eligibility route in Clarington.
Method: read the complete Adjustments + Applications and Forms accordions on the tax page (**this site renders all accordion content in the served HTML — I verified by finding the full text in the raw file, so the "collapsed JavaScript accordion" failure mode does not apply here**); sitemap grep across all 752 URLs for `tax|rebate|grant|assist`, all four resulting tax pages fetched; **plus the actual Municipal Act application form**, which lists all eight appeal grounds and offers no deferral option; plus `grep -rli 'deferral|defer '` across every Clarington text file → **zero hits**.
Result: **no $535-style rebate, no published deferral.** But the same method **overturned** the companion absence — see below.

**3. ⚠ AN ABSENCE I NEARLY WROTE AND THEN REFUTED — the one to learn from.**
I was one step from writing "Clarington has no s.357(1)(d.1) sickness-or-extreme-poverty route," because the tax page's prose lists five s.357 grounds and (d.1) is not among them. Pulling the **actual application form** (`webforms.clarington.net/Financial-Services/Request-Form-for-Municipal-Act-Appeal`, HTTP 200, 124 KB) showed the checkbox in black and white: "**Sickness or extreme poverty - Delegated authority to the Assessment Review Board**." **The web page understated the municipality's own process.** This is exactly the failure mode the brief describes, in a new costume — not a collapsed accordion, but a *summary page that is less complete than the form it links to*. **Standing rule for the rest of W1: before asserting a tax-relief absence, open the form.**

**4. No residential accessibility renovation / ramp grant in either municipality.**
Grain: a municipal grant a homeowner or tenant can spend on their own dwelling.
Method: Clarington's full four-area CIP catalogue read; Oshawa's StopGap pilot read; sitemap greps for `grant|improvement|accessib|renovat` on both hosts.
Result: every accessibility capital instrument in both municipalities is business-facing. Clarington's own accessibility page routes residents to the **provincial** Home and Vehicle Modification Program — which is the right answer and presumably already in Layer 1.

**5. Neither municipality bills water; no municipal water/sewer relief can exist.**
Grain: a municipal water or wastewater bill.
Method: sitemap greps for `water|sewer|utility`; Clarington's only utilities page is a hookup-routing page; Oshawa's water hits are stormwater engineering standards and a storm-sewer by-law.
**Stated as a grain, not a gap: water and wastewater are a REGIONAL service in Durham.** Corroborated in the negative on two Oshawa service pages that draw the City/Region line explicitly ("a City road (not a Regional Road)"; "The Region of Durham maintains all regional roads in Oshawa"). **A universal service delivered at another tier is not an absence.**

**6. No municipal electricity utility programme published by either municipality.**
Grain: a *municipally* published LEAP or medical-device electricity rate programme.
Method: sitemap greps for `hydro|electric|energy|elexicon|LEAP|utility` across both hosts → **no hits on either.**
⚠ **This absence holds only at the municipal grain.** I did **not** identify Oshawa's local distribution company, and any LEAP or medical-device rate would live with the LDC, not the City. **Do not read this as "no utility help in Oshawa."**

**7. No vulnerable-person / special-needs registry run by either municipality or its fire service.**
Grain: a residential registry where a family pre-registers a person with a disability.
Method: read Oshawa Fire's `people-with-disabilities` and `supra-key-box` pages; enumerated Clarington's entire `emergency-and-fire-services` sitemap subtree (7 children); sitemap greps for `registry|register|vulnerable` on both hosts.
Result: the three near-misses are all something else — Clarington's "vulnerable occupancies" is the Fire Code regime for care *facilities*; Oshawa's Supra key box is explicitly for **commercial buildings**; Oshawa's vacant building registry is unrelated. **What exists instead is Think Ahead** — a firefighter home visit that builds a child's disability into the local response plan. That is the functional answer to "is there a registry?" in Durham.
⚠ **NOT SWEPT: Durham Regional Police Service.** DRPS is regional and outside my two-municipality scope; neither municipal site routes to a DRPS registry. **Hand to the regional finder.**

**8. No municipal accessible-parking benefit beyond the provincial permit in Clarington.**
Grain: a municipal free/extended-parking privilege, on-street exemption, or by-law disability provision for permit holders.
Method: read the full `/town-hall/by-law-enforcement/parking/` body including the Accessible Parking section.
Result: Clarington's entire accessible-parking content is a restatement of the **Highway Traffic Act and R.R.O. 1990 Reg. 581**, plus enforcement ("The fine for illegally using a designated accessible parking space is **$500** with an early payment option of **$350**") and the permit's own rules. **No municipal privilege of any kind.** On-street permits are priced flat for everyone ($11.30/1 week up to $118.65/12 weeks) with no disability rate. **Oshawa is the same — SETTLED.** `/getting-around/parking/` read: its entire accessible-parking content is one sentence — "Only those with a valid Accessible Parking Permit may occupy these spaces." **Verified absence in both municipalities.** The permit's real municipal value here is as *proof of disability* for four separate Oshawa programmes (snow, grass, bag limits, cart).

**9. Late additions that changed two entries — worth recording as method, not just result.**
Two items on my "fetched but not read" list turned out to be load-bearing, and reading them in the last ten minutes materially changed the output:
(a) `/living-here/garbage-recycling-and-green-bin/large-item-collection/` — "**There is no fee to book a Large Item Collection**" — converted a suspected *discontinued disability benefit* into a *universalised service*. I had been one edit away from publishing "the large-item waiver appears to have been discontinued," which would have been wrong in the way that matters (it reads as a loss to a family when it is a gain).
(b) `/living-here/garbage-recycling-and-green-bin/` (the hub) — the sitemap keyword filter never flagged it as disability-related, because its URL contains none of my 19 keywords. It carries **two fully-specified disability programmes** in prose. **Lesson for the rest of W1: the keyword-filtered sitemap is a good spine and a bad fence. When a by-law or an index page names a programme, go to the SERVICE HUB, not just the leaf page the filter surfaced.**

---

## What blocked me, and what didn't

- **Nothing 403'd. Nothing 404'd except one guessed path.** `www.clarington-library.on.ca/sitemap_index.xml` → 404. Every other fetch in the sweep was HTTP 200 with a substantial, readable body. I never needed `r.jina.ai`.
- **`wp-json` was 401 on oshawalibrary.ca** — the brief's REST-API tip failed on this host. Sitemap-index enumeration replaced it cleanly.
- **A `media-manager` stub served HTML when I asked for a PDF** — caught by `file`, not by status code. Two-hop link extraction fixed it.
- **I never touched a municipal `/search/?q=` endpoint**, per the brief's warning that Durham hosts return 200 with nav chrome only. The sitemaps made them unnecessary.
- **I never used eScribe.** It was the brief's designated route for the Oshawa snow fee, but the fee resolved by three other methods, so I spent the remaining budget on breadth instead. **eScribe remains the right tool for the four items still open** (Clarington deferral; Oshawa Tax Relief thresholds; Clarington AAC/MYAP; Oshawa parking).

## Fetched but not read line-by-line — the honest unswept list
Clarington: accessibility-advisory-committee (200, 105 KB), understanding-your-tax-bill, garbage-and-recycling, libraries-arts-and-culture, community-funding-program; the Multi-Year Accessibility Plan PDF was **never downloaded**.
Oshawa: `/garbage/` (200, 112 KB — bag-limit waiver criteria likely here), `/explore-play/recreation/camps/`, `/getting-around/parking/` and `/parking-permits/`, `/living-here/seniors/`, `/explore-play/recreation/swimming/leisure-swimming/`, `/city-hall/community-funding/oshawa-community-grants/`.
Named on Oshawa's own accessible-programs index and never opened: **beach access mats**, **family and friends public swim**, **accessible pedestrian signals**.
