# Hamilton — finder 08 (gap-filler) hunt record

Run 2026-08-19. Not a modality — a fresh budget pointed at a named punch-list.

## MANDATORY LINE
**I did NOT run out of search.** I used **5 WebSearch calls in total** for the whole run. The
~200-call per-agent-tree ceiling was never approached, and no part of this sweep is truncated
for budget. Every item on the punch-list was worked; the ones I could not settle are recorded
as unsettled with the reason, not left silent.

## Sub-agents
**None spawned.** The punch-list was 13 named items, all directly addressable by URL probing,
sitemap enumeration and a local council-attachment index. Fan-out would have burned the shared
search budget without adding recall. Sub-agents declared: **0**.

## Tool-call count
Approximately **70** tool calls: ~58 Bash (curl batches, local HTML/PDF extraction, greps,
git), 5 WebSearch, 2 Read, 4 Write/Edit, 1 ToolSearch, 1 chapter marker. Wall time roughly one
session. No WebFetch calls were needed — UA-spoofed curl cleared everything except the hosts
noted below.

## Method notes that are new or that CORRECT a standing method fact

1. ⚠ **`r.jina.ai` is NOT reliable right now — it returned a Cloudflare challenge itself.**
   `https://r.jina.ai/https://www.rhyc.ca/able-sail` → **403 with a "Just a moment…"
   Cloudflare interstitial**, `cZone: 'r.jina.ai'`. The challenge is on the jina host, not on
   rhyc.ca. The brief's note that jina "clears most 403s" did not hold on this run. **Do not
   treat a jina 403 as evidence about the target site.** I did not attempt to defeat the bot
   check — out of bounds.
2. **Vue/Squarespace-style SPAs can be read without a browser by URL-decoding the component
   props.** rhyc.ca serves its page text as double-URL-encoded JSON inside
   `column_prop="'…'"` attributes in the 1.2 MB HTML. `urllib.parse.unquote` twice, strip
   tags, and the full fee schedule and eligibility prose come out. This recovered a complete
   candidate from a page a plain fetch reported as "contact block only". Worth adding to the
   runbook — it will apply to other club/rec sites.
3. **`hamiltonhealthsciences.ca/page-sitemap.xml` is the reliable route on that host** (542
   page URLs, via the `sitemap.xml` index). Guessing slugs under the McMaster Children's
   Hospital tree fails because programmes are also filed under `/healthcare-providers/`.
   This is how finder 04's 404 was resolved.
4. **`hpl.ca/sitemap.xml` is a two-page index** (`?page=1`, `?page=2`) → 7,129 URLs. Filtering
   it is the way to find HPL's accessibility branch; the site navigation buries it.
5. **Finder 05's `attach_index.tsv` survived on disk** at
   `…/scratchpad/ham/attach_index.tsv` — 7,380 rows, 11 committees, 685 rows dated 2024, 3,832
   dated 2025, 2,863 dated 2026. Grepping it converted two council questions from searching
   into a two-second lookup, exactly as finder 05 promised. **Reuse it; do not rebuild it.**
   Documents pull cleanly by
   `https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=<id>` (UA-spoofed
   curl, `application/pdf`), extracted locally with `pypdf`.
6. **`eopg.labour.gov.on.ca/en/topics/province-wide-rollout/` returns HTTP 200 with a body that
   reads "Nothing here."** Finder 04 recorded this URL as "index-confirmed, NOT fetched". It
   is an empty page. **An index confirmation is not evidence** — this is a clean small example
   of why.
7. **Namesake collapse survives appending "Ontario".** A search for Hamilton Public Library
   sensory-friendly programming *with* "Ontario" appended returned **Hamilton East Public
   Library in the United States** (`hepl.libnet.info`) as the top result. Appending "Ontario"
   reduces but does not eliminate the trap; check the host, not just the words.

## Every source and query, including the empty ones

### Local index (no network)
- `grep '^### ' notes/w0p2_pool/hamilton/0{1..6}_*_extract.md` — indexed the existing pool
  (~230 records) so as not to re-find. This is how I confirmed **Graceful Abilities Day
  Program appears nowhere in the pool**, and how I found that finder 04 had already closed the
  ICDP question in record #25 (I re-verified it independently anyway).
- Read `04_provlocal_extract.md` records 10, 14, 15, 16, 21, 25 in full.
- `cef2026_appA.txt` (finder 05's extraction, 3,276 lines) — mined as a name index.
- `attach_index.tsv` (finder 05) — grepped for `myride`, `taxi`, `licens`, `schedule 25`,
  `vehicle for hire`, `transportation network`, `fedcap`, `employment`.

### Sitemaps enumerated
| Sitemap | Result |
|---|---|
| `hamiltonhealthsciences.ca/sitemap.xml` → `page-sitemap.xml` | 200 · 542 page URLs |
| `hamiltonhealthsciences.ca/location-sitemap.xml` | 200 |
| `hpl.ca/sitemap.xml` → `?page=1`, `?page=2` | 200 · 7,129 URLs |
| `ay.on.ca/sitemap.xml` → `wp-sitemap-posts-page-1.xml` | 200 |
| `swamcanada.ca/sitemap.xml` | 200 · 19 URLs |
| `hbia.ca/sitemap.xml` | **404** — nav hrefs used instead |
| `fedcapcanada.org/sitemap.xml` | **404** |

### Pages loaded (all UA-spoofed curl unless noted)
**HHS / McMaster Children's Hospital** — `…/healthcare-providers/information-about-pediatrics/specialized-developmental-behaviour-services/` **200 (stub)** · `…/mental-health/outpatient-clinic/` 200 · `…/mental-health/assessment-unit/` 200 · `…/mental-health/inpatient-unit/` 200 · `…/mental-health/hamilton-psychiatry-consultation/` 200 · `…/mental-health/day-treatment/` 200 · `…/developmental-pediatrics-and-rehabilitation/` 200 · `…/our-locations/ron-joyce-childrens-health-centre/` 200 · `…/our-locations/hamilton-general-hospital/` 200 · `…/about-us/our-locations/ron-joyce-childrens-health-centre/` **404 (wrong path — the live path is under `/our-organization/`)** · `hamiltonhealthsciences.ca/contact-us/` **404**

**OAICD** — `oaicd.ca/` 200 · `oaicd.ca/memberdirectory` **200, loaded directly, no proxy** · `oaicd.ca/find-a-program/` **404**

**HPL** — `hpl.ca/access` 200 · `/articles/accessibility-tools` 200 · `/articles/accessible-collections` 200 · `/articles/cela-centre-equitable-library-access` 200 · `hpl.ca/events?keys=sensory|autism|accessible|adapted` — **200 each but identical 32,414-byte JS shell; not enumerable by fetch**

**Alternatives for Youth** — `ay.on.ca/` 200
**Good Shepherd** — `goodshepherdcentres.ca/services/youth-services-mental-health-program/` 200
**CSCHN** — `cschn.ca/` 200 · `/apercu-des-services/` 200 · `/clinique-medicale/services-dergotherapie/` 200 · `/sante-mentale-enfance-et-jeunesse/` 200
**HBIA** — `hbia.ca/` 200 · `/programs/support-programs` 200 · `/programs/peer-support-programs` 200 · `/programs/participant-referral-form` 200 · `hbia.ca/contact` **404** · `hbia.ca/contact/` **404** · `hbia.ca/support-programs/` **404**
**Banyan** — `/what-we-do/helping-adults/developmental-services/` 200 · `/contact-us/` 200
**ontario.ca** — `/page/policy-guidelines-adult-protective-service-worker-program` 200, read end to end · `/page/employment-ontario-transformation` **404**
**Fedcap** — `fedcapcanada.org/` 200 · `/find-a-service-provider` 200 · `/jobseekers` 200 · `/our-team` 200 · `/news/fedcap-canada-expands-employment-services-in-niagara-falls` 200 (dated 2023-04-20) · `/news` **404** · `eopg.labour.gov.on.ca/en/topics/province-wide-rollout/` **200 but empty** · `eopg.labour.gov.on.ca/program-taxonomy/integrated-employment-services/` 200 (no SSM roster) · `greatplacetowork.ca/en/certified-company/z4870188000068860076` 200
**RHYC** — `rhyc.ca/able-sail` 200 (JS-only; decoded) · `r.jina.ai/https://www.rhyc.ca/able-sail` **403 Cloudflare**
**S.W.A.M.** — `hamilton.on.swamcanada.ca/` 200 · `/frequently-asked-questions/` 200 (same content) · `/register/` 200 (same content) · `/about-us/` 200 (same content) · `swamcanada.ca/our-lessons` 200 · `/swam-hamilton` 200 · `/faq` **404**
**CNIB** — `/en/programs-and-services/live/cnib-mobile-hub` 200 · `/en/news/cnib-foundation-transitions-its-hamilton-programs-hybrid-community-resource-access-and-virtual` 200 · `/en/cnib-mobile-hub-tour-schedule?region=on` **403** · `/en/event/cnib-mobile-hub-hamilton-ontario` **403** · `/en/programs-and-services/ontario?region=on` **404**
**Grace Anglican** — `graceanglicanwaterdown.org/graceful-abilities-day-program` 200 · `niagaraanglican.news/building-belonging-through-graceful-abilities-day-program/` 200
**eScribe** — DocumentIds 499726, 478152, 478153, 478154, 495060 — **all 200, `application/pdf`**
**hnhbhealthline.ca** — `/` 200 · `/libraryContent.aspx?catid=10572` 200 · `/searchResults.aspx?…` **404** · `/search.aspx?…` **404** — **its search is an ASP.NET `__doPostBack`; a fetch client cannot drive it**
**211ontario.ca** — `/search/?q=…` and `/service/…` both return a **1,760-byte SPA shell**; not usable by fetch

### WebSearch queries (5 total — all with "Ontario" appended)
1. `"S.W.A.M." Hamilton Ontario swimming lessons children disabilities registration fee` → found the chapter site and the national lessons page. Also surfaced a payment-plan claim and a toll-free number that **appear on no page I loaded — not carried.**
2. `CNIB Hamilton Ontario "Mobile Hub" community hub services` → found the Mobile Hub programme page **and** the 2020 Hamilton-office transition news, which was the more valuable result.
3. `"Graceful Abilities" day program Grace Anglican Church Hamilton Ontario adults developmental disabilities` → confirmed the CEF grantee line was a real, running programme.
4. `Fedcap Canada Service System Manager Hamilton Niagara employment services 2026 Ontario` → surfaced the Great Place To Work profile carrying the 2025-dated catchment statement.
5. `"Adult Protective Service" OR "APSW" Hamilton Ontario … DSO referral` (domain-restricted to hnhbhealthline / 211ontario / dsontario / communitylivinghamilton / bethesdaservices / karis / rygiel) → **no APSW agency roster found**; only DSO-as-front-door material.
6. `Hamilton Public Library sensory friendly OR autism friendly program 2026 Ontario library` → **returned a US library** (Hamilton East Public Library). Recorded as a failed search, not as a result.

## Blocks encountered and what I did about them
| Block | Where | Outcome |
|---|---|---|
| Cloudflare human-check | `r.jina.ai` (the proxy itself) | **Not defeated — out of bounds.** Worked around by decoding the target page's own component props locally. |
| 403 | `cnib.ca` tour-schedule and event pages | Not defeated. Got the programme facts from the sibling programme page, which loaded. The specific Hamilton visit date remains **UNVERIFIED**. |
| JS-only calendar | `hpl.ca/events` | Not resolvable by fetch. Flagged for a browser pass. |
| ASP.NET postback search | `hnhbhealthline.ca` | Not resolvable by fetch. Limited the APSW enumeration — recorded as such. |
| SPA shell | `211ontario.ca` | Not resolvable by fetch. |
| Sucuri WAF | `redbook.hpl.ca` | **Not attempted** — the task declares it out of bounds. |
| Blocked both routes | `thespec.com` | **Not attempted** — the orchestrator is handling it separately. |

## Verified absences, with method
1. **No "Community Education Service" page exists on hamiltonhealthsciences.ca.** METHOD: full
   enumeration of `page-sitemap.xml` (542 URLs); every `mental-health/*` URL listed and
   fetched. The MCH mental-health parent names six sub-programmes; **five have pages.** This
   is a sitemap-wide enumeration, not a failed fetch.
2. **No Schedule 25 / accessible-taxi report has come before a Hamilton committee in 2024,
   2025 or 2026.** METHOD: grep of all 7,380 rows of the 2024–2026 attachment index across all
   eleven indexed committees for `taxi`, `licens`, `vehicle for hire`, `transportation
   network`, `schedule 25`. The only hits are **three ACPD items from one meeting, December 9,
   2025**. Confirms finder 05's "overdue".
3. **The 2026 CEF SAL-E Accessibility stream contains no agency the pool lacks.** METHOD:
   read all four grantees in the extracted appendix; all four already recorded by finder 05.
4. **The 2026 CEF SAL-D "Sport Development/Inclusion" stream is not a disability stream.**
   METHOD: read all 40 grantee lines; exactly one (Saltfleet Stoney Creek "Special Needs & All
   Abilities") is disability, and it is already in the pool.

## NOT verified absences — do not read these as absences
- **HPL sensory / autism-friendly programming.** No standing page in a 7,129-URL sitemap, but
  the event calendar is JS-driven and could not be enumerated, and the one search attempt
  collapsed onto a US namesake. **Needs a browser pass on `hpl.ca/events`.**
- **Other APSW agencies in Hamilton.** MCCSS publishes no roster and the regional index's
  search is postback-driven. The absence of a published list is not the absence of other
  providers. **A call to DSOHNR settles it.**
- **The CNIB Mobile Hub's Hamilton visit date.** Reported in a search snippet; the CNIB event
  page 403'd. Unverified.

## Items handed forward
- **NEEDS-BROWSER:** `hpl.ca/events` (sensory/autism-friendly programming) · `cnib.ca` tour
  schedule (Hamilton date) · `hnhbhealthline.ca` search (APSW roster, and generally — this
  index is a recurring dead end for fetch-only agents and a browser pass would unlock it for
  several finders at once).
- **NEEDS-PHONE:** HHS Specialized Developmental Behaviour Services, 905-521-2100 ext. 77297
  (the page publishes no eligibility, ages, catchment or cost, and says "More information
  coming soon" under every heading) · S.W.A.M. Hamilton fee, hamilton@swamcanada.ca ·
  DSOHNR 1-877-376-4674 for APSW exclusivity.
- **RE-CHECK on a carried row:** Vision Loss Rehabilitation Canada (Hamilton) — CNIB's news
  page says the office moved to 565 Sanitorium Road effective January 2021 and is "open by
  appointment only". 2021-dated; verify against visionlossrehab.ca.
- **CORRECTION available on a pool record:** finder 04's Fedcap record #10 — catchment is
  Hamilton, Niagara **and Halton**, 45 providers, 2025-dated; upgrade NEEDS-VERIFICATION → SHIP.
- **CORRECTION available on a pool record:** finder 04's APSW record #21 — strip "one agency /
  sole"; add the programme address (The Manor, 500 Mohawk Road West, 289.246.9064).
