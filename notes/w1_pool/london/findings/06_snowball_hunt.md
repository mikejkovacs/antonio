# London / Middlesex — modality 06 SNOWBALL — hunt record

STATUS: IN PROGRESS (2026-08-21). Written early per the brief.
Model: **Opus** (claude-opus-5).

## Dedup baseline (run before any fetching)
Extracted every `##`/`###`/`####` heading from all 14 existing files in
`notes/w1_pool/london/findings/` (~37KB of headings) plus `00_phase_a.md` read in full.
That set is my already-reported baseline.

## Method actually used

The modality's premise is that **organisations list each other**, so the unit of work is a
**list page on a bigger agency's site**, not a search. Order of operations:

1. **Baseline** — heading-extract all 14 prior findings files + read `00_phase_a.md` in full, so
   that everything below is genuinely new or an explicit deepening/correction of something named.
2. **The register the brief said had not been pulled** — `public-accounts-detailed-schedule-of-payments`, enumerated (not grepped) to generate a provider set.
3. **Sitemap-first on every agency**, then hunt inside the sitemap for the words `resource`,
   `links`, `partners`, `locations`, `additional`, `directory`.
4. **Chase every listed name to its own first-party site** and apply the six-test bar.
5. **Registry, not a second domain probe**, whenever a domain failed (Wayback CDX; the successor
   organisation's own chapter enumeration).

## Sources run, INCLUDING the empty ones

### data.ontario.ca CKAN
- `api/3/action/package_search?q=public+accounts+detailed+schedule+of+payments&rows=10` — **200**, 9 packages. Correct package is `public-accounts-detailed-schedule-of-payments`; ⚠ the sibling `transfer-payment-programs-tracking-tool` exists but is not the payments file (consistent with the brief's warning about datasets named "transfer payment").
- `…/tbs-public-accounts-detailed-schedules-payments-2023-24-en.csv` — **200, 1,831,590 bytes, 14,735 rows.** Most recent English resource in the package. **Enumerated in full** for MCCSS (1,225 transfer-payment rows) + Ministry for Seniors and Accessibility (34) = 1,259 recipient names read end to end.
- ⚠ **No location column exists in this file.** Recorded because it is the reason a place-name grep under-recalls here: five agencies serving this area carry no place name at all.

### TVCC (`tvcc.on.ca`) — the main snowball surface
- `sitemap.xml` — **200, 8,538 b**, ~272 URLs. `wp-sitemap.xml` — **404** (not WordPress; Drupal).
- `/maps-and-directions` — **200, 34,695 b.** Ten sites incl. **Strathroy 114 Albert St N7G 1V5** and a **second London site (745 Fanshawe Park Rd W, Unit 4)** the sweep did not have.
- `/fax-numbers` — **200, 29,255 b.** Eleven department fax lines, **all for Base Line Road only** — the negative that helps bound the Strathroy question.
- `/resource/community-recreation-links` — **200, 36,569 b.** ⭐ Nine adapted-recreation organisations.
- `/resource/therapeutic-recreation-community-connections` — **200, 39,274 b.** "over 30 different programs" at the open houses vs nine published.
- `/resource/brain-injury-links` — **200, 33,443 b.** One Ontario-local body (BIAL&R) among mostly US/national links.
- `/resource/funding-families` — **200, 40,551 b.** Funder set + three first-party PDFs.
- `/program/dental-funding` — **200, 32,046 b.** County-level catchment naming Middlesex.

### CSCN (`cscn.ca`)
- `sitemap.xml` — **200, 231 b** (an index). `sitemap_index.xml` — **400**. Children: `pages-sitemap.xml` — **200**, 34 pages; `member-profiles_p_first-chunk-sitemap.xml` — **200 but EMPTY of `<loc>`** (a seventh empty-200 variant: a well-formed sitemap child with zero entries).
- `/resources` — **200, 719,601 b.** ⭐ The by-county agency index with own-domains.
- `/residential-placement-advisory-committee` — **200, 683,067 b.** Statutory detail + a stale statute name.

### Agency own-sites walked
- `huttonhouse.com/sitemap.xml` **200, 11,362 b** (38 URLs) · `/programs` **200** · `/additional-services` **200** (⭐ Passport administration) · `/locations` **200** · `/about` **200** (no catchment) · `/respite` **200**.
- `alicesaddy.com/sitemap.xml` **200, 576 b** (16 URLs) · `/ourservices` **200, 200,404 b** (⚠ another agent recorded 44,494 b for the same URL — noted, not resolved).
- `braininjurylondon.on.ca` — `/` **200, 979,453 b** · `/about-us` **200** · `/contact-us` **200** · `/support-groups` **200** · `/community-services` **200** · `/services-directory` **200**.
- `sari.ca` — `/` **200, 72,490 b** · `/adaptive-riding/` **200, 74,105 b** · `/contact-us/` **200, 47,814 b**.
- `londontrack3.ca/` **200, 61,146 b** · `londonblizzard.com/` **200, 1,426,799 b**.
- `swamcanada.ca/` **200, 510,362 b** · `/all-chapters` **200, 529,172 b** · `/sitemap.xml` **200, 9,820 b** · `/chapters` **404** · `/find-a-chapter` **404** · `/locations` **404** (⚠ its 404 body is 27,521 b — a big soft-404, easy to misread as content).
- `wrrcsa.org/` **200, 9,547 b** · `/about-us/` **200, 32,716 b**.
- Domain corrections verified live: `larchelondon.ca` **200, 321,589 b** · `forwardhouseoflondon.com` **200, 19,269 b** · `phsscommunity.com` **200, 353,482 b** · `middlesexcl.on.ca` **200, 7,838 b**.
- `dalebis.com`, `familyservicethamesvalley.com`, `phsupportservices.org` — **000 on all sitemap probes**; all three were *guessed* domains and CSCN's index later gave the real ones (`daleservices.on.ca`, `fstv.ca`, `phsscommunity.com`). **Lesson worth carrying: guessing an agency domain cost six calls; the Passport agency's resource page had all of them.**

### Blocked / dead / misleading
- `craigwood.on.ca` and `craigwood.ca` — **HTTP 200, 1,920 bytes, cPanel "Default Web Site Page."** ⚠ **New blocked-200 variant for the shared trap list: a hosting default page on a dissolved organisation's domain.**
- `makingwaveslondon.org` — **DNS does not resolve**; **Wayback CDX: zero captures**.
- `londoncannonballs.ca` — **DNS does not resolve**; Wayback CDX shows captures to **2025-08-02**, all **301**, and the archived redirect target is **`masteringonlineprofits.ca`** — an unrelated commercial site now holding the domain.
- `lwba.ca` — **connection reset** to two clients; `r.jina.ai` **422** on this host (a second host where the proxy fails). Wayback CDX: last **200** 2023-03-30; **500** on 2024-01-23, 2025-07-31, 2025-08-15.
- `soolondon.com` — **200 but JS-only**: `/`, `/become-an-athlete` and `/contact-us` render as their heading and nothing else. Platform is `assets.mywebsitebuilder.com` (asset version string `v=g-202606041306322559` — a June-2026 build, so the site is maintained). **No JSON/REST endpoint found in the delivered HTML.** Needs a browser; handed on.
- `forwardhouse.ca` — **200, 22,381 b, WRONG ORGANISATION** (Winnipeg; Treaty 1 land acknowledgement; 204 crisis numbers). **Independent confirmation of a trap `04_provlocal_sub_mccss` had already recorded.**
- `alsogroup.ca`, `assistedlivingsouthwesternontario.ca`, `alsontario.ca`, `also.on.ca` — **all 000/DNS.** Four guesses, all wrong; stopped and handed on per the "registry, not another domain probe" rule.
- `southwesthealthline.ca/searchResults.aspx?q=…` — **404.** That is not the platform's search path; `/libraryContent.aspx?id=1` returns **200, 50,822 b** and shows the real region-scoped structure (`?region=London` for "London and Middlesex"). I did not pursue it further — `02_211index` already enumerated this backend properly and re-running it would duplicate, not add.

### WebSearch — 3 calls total, all with "Ontario" appended where a namesake risk existed
1. `Craigwood Youth Services Ailsa Craig Ontario children's mental health` → surfaced the **closure**, which was the single most valuable thing search did all run.
2. `"Making Waves" London Ontario swimming program children with disabilities` → the **rename chain** to SwimAbility/SWAM.
3. `SwimAbility London Ontario chapter registration website` → confirmed the current national body is **SWAM Canada**, which then enumerated its own chapters first-party.
**I did NOT run out of search.** Three of a ~200 tree budget on my own leg; sub-agent usage is declared in their files.

## Verified absences — each with grain, method and source

1. **There is no SWAM/SwimAbility/Making Waves chapter in London.** *Grain:* the national body's own complete chapter enumeration. *Method:* first-party page (`swamcanada.ca/all-chapters`) + `sitemap.xml` corroboration + dead domain + zero Wayback captures. *Source:* SWAM Canada. Eight chapters, none in London; Western is not among its nine named university partners.
2. **Hutton House has no site in Middlesex County.** *Grain:* the agency's own complete `/locations` list. *Method:* first-party page read in full. All six sites are in the City of London.
3. **TVCC publishes no program list for its Strathroy site.** *Grain:* tvcc.on.ca as a whole. *Method:* full `sitemap.xml` enumeration (~272 URLs) plus targeted read of the two pages that would carry it (`/maps-and-directions`, `/fax-numbers`). ⚠ Stated as *not published on its own site*, which combined with the two independent indexes the earlier passes checked makes three surfaces — **but a fetch-only absence is still not a verified absence, and the answer is almost certainly obtainable by phoning 519.245.0999.**
4. **Hutton House publishes no geographic catchment.** *Grain:* `/about` read in full. *Method:* first-party. Recorded as *unstated*, NOT as "London only".

## Corrections made in this modality (each quotes both sides, per the brief)
- **Alice Saddy catchment** — prior file: *"Catchment not published."* Source: *"long-term care facilities in **London and Middlesex County**"* and *"throughout **London**"*. The real shape is **per-programme**.
- **Alice Saddy's own stale partner name** — source says *"London/Middlesex Housing Authority"*; the body is **London & Middlesex Community Housing (LMCH)**.
- **CSCN's own stale statute name** — its RPAC page says *"Child and Family Services Act"* in the overview and *"Child, Youth and Family Services Act"* two paragraphs later.
- **TVCC's own recreation list** — three of nine links dead, one now pointing at an unrelated commercial site.

## Not settled — named gaps, not unfinished work
1. **Who absorbed Craigwood's community counselling and Talk-In clinics** after the December 2024 closure (Vanier is the obvious candidate; untested).
2. **What actually runs at TVCC Strathroy** — still the area's highest-value open item; now bounded to "not on any web surface", so the next step is the phone, not another fetch.
3. **Hutton House's and Alice Saddy's Passport administration FEES** — VON's 8% is published; neither of these two publishes one. **The absence of a published fee is not a published zero.**
4. **London Cannon Balls Boccia Club's actual status** — web presence definitively gone; the club may run on Facebook. Not recorded as dissolved.
5. **London Wheelchair Basketball Association's actual status** — server 500 for ~2 years.
6. **Assisted Living Southwestern Ontario** — MCCSS-funded 2023-24, domain not found.
7. **"St Leonard's Society of London" vs "St. Leonard's Community Services" (slcs.ca, Brantford)** — possible name collision; must not be merged blind.
8. **Special Olympics London** — JS-only; needs a browser pass.
9. **Women's Rural Resource Centre (Strathroy)** — county-grain catchment confirmed, disability hook not found on the pages read.

## SUB-AGENTS — TWO, both declared, both **Opus (claude-opus-5) named explicitly on the spawn**, both ONE level deep, neither permitted to spawn children

### Sub-agent 1 of 2 — `06_snowball_sub_dd.md` (Opus). **COMPLETE.**
**What I asked:** read the finder brief in full and heading-skim the prior findings; then (1) close
the area's structural open question — **who covers Adelaide-Metcalfe, Thames Centre and Middlesex
Centre**, given four disjoint sub-county DD agencies and a Community Living London whose catchment
is "London"; and (2) walk each of those agencies' own sites *as snowball surfaces* — resource,
links, partner, newsletter, annual-report and board pages — chasing every organisation named on
them to its own site against the six-test bar. Explicit constraints passed through: append
"Ontario" to every search; the 211 family is banned as a discovery instrument; a 200 is verified
by its body; `middlesex.ca` serves 200-with-"Page not found"; `london.ca` is UA-gated; repo-grep
before flagging; **write the file early and re-save**; declare its budget.

**What came back:** ~66 tool calls, **exactly 1 WebSearch**, 0 sub-agents, 66 KB / 747 lines written
in its 4th tool call and re-saved five times. **10 high-confidence candidates, 2 medium-high,
2 low/context, 14 tabled leads.**

Its answer to Deliverable 1, which I am carrying forward as this modality's answer:
- ⭐ **The question is malformed, and that is itself the finding.** Adult developmental services in
  Ontario are **not allocated by municipality** — DSO South West's own area list is **county-grain**
  ("London", "Middlesex"; no lower-tier municipality appears anywhere in it), and placement is by
  **vacancy matching**. First-party proof from an agency inside the pool (Community Living South
  Huron's DSO page): *"When an agency declares it has a vacancy… The DSO will then give the agency a
  description of a person… **The name may or may not be a 'local' candidate.**"*
- ⭐ **Middlesex Centre is COVERED, and it closed outright** — Crest Support Services, first-party:
  *"Supports are provided in the communities of **Ilderton**, Ailsa Craig, Granton, and Lucan."*
  Ilderton is Middlesex Centre's seat.
- ⚠ **Adelaide-Metcalfe and Thames Centre are named by no agency AND excluded by none.** All four
  agencies' catchment prose is **descriptive of where their houses are, not exclusionary**; not one
  site contains an exclusion clause. **Writing "uncovered" would be precisely the brief's
  absence-vs-universal-service failure.** Thames Centre additionally has a **Community Employment
  Choices office in Dorchester** and the VON Dorchester office.
  *Grain of that absence:* the complete own-site page sets of all four agencies (23+16+9+25 = 73
  pages, sitemap-enumerated and read in full), plus CLL's 140-URL sitemap, plus two annual-report PDFs.
- ⚠ **Community Living London's catchment is a published NULL** — neither "London only" nor
  "London-Middlesex"; no boundary anywhere across 140 URLs. Strongest sentence available is
  *"one of **London's** biggest and oldest non-profit organizations."* **Do not record "London only."**
  ⚠ And `communitylivinglondon.ca` is a **114-byte parked lander** (another blocked-200); the live
  host is **`www.cll.on.ca`** — which matches the domain CSCN's resource page publishes.
- ⚠ **It corrected the seed I gave it:** Community Living South Huron's own site **never says North
  Middlesex**. That is a *directory* claim (southwesthealthline record 12766, updated 2026-06-24) and
  must be recorded at directory grain. **My brief to it carried that seed as fact; it did not.**

Its three best finds, all of which I have read in its file and none of which duplicate mine:
1. ⭐ **Quad County's catchment IS published — in its annual-report PDF, not on its website:** *"We
   are at the heart of **4 counties**"* plus a map printing **Newbury, Wardsville, Glencoe, Appin,
   Melbourne, Strathburn, Middlemiss, Strathroy, Mount Brydges**. This **refutes** the prior file's
   "genuinely not published — a phone question."
2. ⭐ **Quad County's day programs have ENDED** — *"the sale of our day program buildings in
   Wardsville"* (2023-24) and *"**Since our day programs closed during COVID**"* (2025-26). **The
   website does not say so; `/supports-and-services/` simply omits it**, which reads as an oversight
   rather than a closure. Same class as Craigwood, found a different way.
3. ⭐ **Community Employment Choices has FIVE locations, not three, and is owned by a DS agency.**
   Both sides quoted: we carry *"Parkhill Library, Strathroy and the Glencoe Library"*; CEC's own site
   and both Quad annual reports say **"Strathroy • Parkhill • Lucan • Glencoe • **Dorchester**."** —
   and **Dorchester is Thames Centre**, one of the three municipalities in question. Plus the
   unrecorded ownership: *"Since 1999, **Quad County Support Services has operated Community
   Employment Choices**, a separate program that shares the same Board of Directors and Executive
   Director."*

Other candidates it filed: Parkwood Fitness Centre (adaptive fitness, St. Joseph's, four programs,
one free) · Fanshawe College CIT2 (Community Integration through Co-operative Education) ·
Challenger Baseball London (2026 season, priced) · HOPE (Helping Other Parents Excel, Vanier) ·
Southwest Collaborative Communities (five-agency collaborative, members named) · Dale Brain Injury
Services' six-page community-resources directory **with prices** · Community Living London's Family
Support **newsletter** series, which it calls the single richest snowball surface in the area ·
Crest's 55th annual report · ⚠ Middlesex Community Living's "Purchase Services and Programs" page is
**dead**.

**Blocks it propagated upward, which belong on the shared trap list:**
- ⚠⚠ **`r.jina.ai` is now itself Cloudflare-gated** — HTTP **403** with a managed-challenge page
  (`cZone: 'r.jina.ai'`). The brief presents this proxy as the general 403 workaround; **it is no
  longer reliable.** I hit an independent failure on the same tool (**422 on `lwba.ca`**), so that is
  **two different failure modes on `r.jina.ai` in one modality**.
- ⚠ **A WordPress `page-sitemap.xml` is the PAGE set, not the SITE** — Quad County's real content
  lives under `/updates/`, absent from its sitemap. (Generalises the brief's Drupal-document-layer rule.)
- Three more `[email protected]` obfuscation placeholders, plus a Drupal `@email` token at SJHC.

**Its own open items:** MCL's 2022–2026 annual reports (JS-injected links, absent from `wp-json`
media — needs a browser) · `indwell.ca` and Participation House London (probed, not walked) ·
PHSS's "You at Home" · Kids Country Club (`kidscountryclub.ca` dead) · CLL's four YouTube resource
videos. **It did not run out of search.**

## ⭐ A NEW INSTRUMENT THIS MODALITY FOUND — recommend adding it to the shared tooling list

**`parasportontario.ca` — a filterable, uncapped provincial registry of adapted-sport clubs and
accessible venues.** It is not in the finder brief, it costs **zero WebSearch budget**, and it is
squarely on-population.
- `/clubs` — **200, 326,527 bytes, 225 unique club slugs on ONE page, no pager.** Each record carries
  sport, ⭐ **"Disability Specific"** (e.g. *"Any , CP"*, *"Any , Blind"*), **"Options"**
  (Recreational / Competitive), a description and an outbound link.
- `/venues` — accessible community centres and facilities. `/sports` — sport-by-sport.
- `/services/adaptive-equipment` and `/our-services/equipment-rentals` — *"Adaptive equipment for
  rent. Daily, weekly or monthly basis."* · `/play-to-podium-fund` — **grants** ·
  `/resource-centre/funding` · `/our-services/try-it-sessions` · `/get-involved/join` —
  *"**Membership is free**"*.
- ⚠ **Its record pages are a soft blocked-200**: a text extract of the first ~2,000 characters returns
  **navigation only**; the club content sits far down the DOM. Extract by searching the raw HTML for
  the record marker (`Disability Specific`), not by reading from the top.
- ⚠ **It is not a complete map of the class** — SARI Therapeutic Riding (Arva) is absent while five
  other therapeutic-riding bodies are present. Seed set, not enumeration of the field.

## Tool-call count and duration (my own leg only)
**≈ 55 tool calls** on my leg: 2 file reads, ~8 dedup/greps against the findings tree and `data/`,
~30 fetch/probe calls (curl + a namespaced Python fetch-and-strip helper), 3 WebSearch, 2 Wayback
CDX calls, ~9 file writes/appends, 1 commit, 2 sub-agent spawns. Roughly **45 minutes wall clock**,
overlapping the two sub-agents.
**Helper files namespaced per the brief**, never bare `/tmp`:
`…/scratchpad/snowball/` (`pa2324.csv`, `mccss_tp.txt`, `fetch.py`, `clubs.html`, per-host `*.html`).
**Agent-tree WebSearch total: 3 (mine) + 1 (DD sub-agent) + the SEAC sub-agent's declared count** —
far under the ~200 ceiling.

## ⚠ "I ran out of search" — **NO.** Neither I nor sub-agent 1 came close. The modality was carried
almost entirely by sitemap enumeration, direct URL probing, one open-data CSV read end to end, and
two Wayback CDX calls. Search was used three times, only to (a) identify a closure, (b) resolve a
rename chain, (c) confirm a successor body — all three disambiguation, exactly as the brief advises.

### Sub-agent 2 of 2 — `06_snowball_sub_seac.md` (Opus). **COMPLETE.**
**What I asked:** read the finder brief in full; heading-skim the prior findings; then establish the
**SEAC member-association roster for all four school boards** (TVDSB · LDCSB · Viamonde · **Csc
Providence**, explicitly not MonAvenir), on the premise that a SEAC roster **is a directory of small
local disability associations that appear nowhere else**; then chase every named association to its
own first-party site against the six-test bar; then pull each board's **transition guide / special
education plan** appendices as a second snowball surface; and, if budget remained, Merrymount / All
Kids Belong and Family Service Thames Valley partner pages. Constraints passed through: "Ontario" on
every search; 211 family banned; verify a 200 by its body; the eSCRIBE `GetSearchData.asmx` tip
**including its hidden-POST trap**; institutions are provider surfaces but **the test is whether a
family in the community can access it**; repo-grep before flagging; **write early and re-save**.

**What came back:** ≈78 tool calls, **0 WebSearch calls — it returned its entire share unspent**,
0 sub-agents, 105 KB written and re-saved. **4 high-confidence, 10 medium(-high), 9 low/leads, and
5 explicit REJECTS recorded so they are not re-chased.** All four rosters established.

Its three best finds:
1. ⭐⭐⭐ **London Down Syndrome Association (`ldsa.ca`) runs a therapy BURSARY** — *10 per year, $500
   max, applications June 1 – Aug 31, board decides in September, applicants notified in October, no
   age restriction, covers speech / OT / PT / behavioural therapy.* Catchment Elgin, Huron,
   **Middlesex**, Oxford, Perth + London. **A dated, deadline-bearing, dollar-valued local fund that
   exists on no other surface**, and the repo already carries three other Down Syndrome associations
   — London was the gap.
2. ⭐⭐⭐ **Amethyst School and Robarts School for the Deaf share ONE London campus at 1515 Cheapside
   St** (519-453-4408 / 519-453-4400) — Ontario's demonstration school for severe learning
   disabilities and its western school for the deaf. Free; **board-provided transport**; residential
   five days a week where commuting is unreasonable; **admission via the board, not the parent**;
   LDCSB reports **9 students in 2026-27**. ⚠ **This project carries no Provincial or Demonstration
   School anywhere in Ontario (0 grep hits) — that is a landscape-level gap, not a London one.**
3. ⭐⭐ **LDCSB's "Transitioning out of High School" page** — a curated, live-linked transition
   directory for London/Middlesex/Oxford/Elgin carrying the **age ladder verbatim (16 DSO · 17.5
   ODSP · 18 Passport · 18 Canada Disability Benefit)**, day-program/recreation/employment lists
   split by area, and an apply-for-these checklist (SSAH, ACSD, access 2, DTC, RDSP, Henson trust,
   OSAP disability bursary). It yielded four bodies absent from all prior findings files — best of
   which is ⭐ **Diversified Dynamic Care in Arva, an adult day program physically inside Middlesex
   Centre.** (Note for the verifier: **Arva now has two disability-specific services** — this and
   SARI Therapeutic Riding, which I found independently on a completely different surface.)

**The four rosters, as it established them:**
- **TVDSB — established twice** (2021 SEAC handbook *and* the live 2026/2027 Special Education Plan pp.117–119). Local associations: ABC · **Autism Ontario London** · Easter Seals · Inclusion Action Ontario · **LDA London** · **London Down Syndrome Association** · VOICE · Ontario Parents for Visually Impaired Children. Additional members: CAS · Children's Hospital LHSC · **CSCN** · **FASD ELMO** · **London Autism and Disabilities Group** · Vanier.
- **LDCSB — established and current** (ten dated 2026-27 meetings): ABC · **Autism Ontario Western Region** · Easter Seals London · **LDA London** · **TVCC**.
- **Viamonde — established, and thin here**: four of five member organisations are out of area; its single contribution is **Epilepsy Southwestern Ontario sitting on a third board's committee**.
- ⚠ **Csc Providence — established, and it is NOT an association roster.** Its own plan states members are parents of identified students *"non nécessairement affiliés à un organisme ou association"*. **The snowball structurally does not fire there — that is a finding, not a failure**, and it means the French-Catholic board cannot be used as a directory the way the English boards can.

**Corrections it made to MY OWN task brief — I had passed it two wrong facts and it caught both:**
- ⚠ **LDCSB is NOT JS-rendered** (200, 32,838 b, full mega-menu in markup). The earlier "JS-rendered" verdict came from `robots.txt` 404 + `sitemap.xml` 404 + `/sitemap` 403; the 404 body leaks the CMS (`…edlio`). **I propagated that claim from Phase A and it was wrong.**
- ⚠ **Viamonde is NOT JS-only either** (`Allow: /`, working sitemap index, every committee pack a linked PDF).
- ⚠ **No board here uses eSCRIBE or BoardDocs**, so the brief's `GetSearchData.asmx` / hidden-POST tip — which I passed on with emphasis — **was inapplicable**; all agendas are direct PDFs.
- ⚠ **`familyservicethamesvalley.com` does not resolve; the live domain is `fstv.ca`.** *(I hit the same dead domain independently and recovered the right one from CSCN's resource page. Note one apparent tension worth a verifier's eye: it reports FSTV has no community-partner page after a full 25-of-25 `wp-json` enumeration, while I found `/about-us/crisis-resources/` in the page sitemap. Those are probably the same fact under different labels — a crisis-resource list is not a partner page — but I am flagging rather than merging.)*

**New trap-list entries it contributed:** ⚠ **`tvseac.ca` is a mail-only domain** — no A record, MX
pointing at Outlook — so `chair@tvseac.ca` is live while the website is not; ⚠ **a `wp-json` bulk
fetch returning HTTP 000 is a SIZE failure, not a WAF block**; **All Kids Belong has no independent
domain**; and two agencies' own nav items 404 (`ldsa.ca/pages/bursaries`, `allandevery.ca/education-fund`).

**Its top open items:** ⚠ **TVDSB and LDCSB contradict each other on whether Robarts is day or
residential** — which is the entire answer for a rural Middlesex family · Youth Centre for Change
liveness (broken Wix connect; recorded unsettled, **not** defunct) · ESWO's summer camp pages (in
nav, absent from the wp-json inventory) · **Autism Ontario London vs Western Region** — three board
documents, three renderings, two postal codes.

## Cross-leg observations (mine, made after reading both sub-agent files)
- ⭐ **Arva (Middlesex Centre) now has TWO disability-specific services found on two unrelated
  surfaces** — SARI Therapeutic Riding (my leg, off TVCC's recreation page) and Diversified Dynamic
  Care (sub-agent 2, off a Catholic board's transition page). Neither appears in any register.
- ⚠ **Three "quietly ended" findings in one modality, each found a different way:** Craigwood
  (news + dead domain, mine) · Quad County's day programs (annual-report PDF, sub-agent 1) ·
  Making Waves/SwimAbility's London chapter (successor's own enumeration, mine). **All three still
  have live-looking traces.** This is the modality's signature failure mode and it is common here.
- ⚠ **`r.jina.ai` failed twice in this tree, two different ways** — Cloudflare **403** with a managed
  challenge (sub-agent 1) and **422** on `lwba.ca` (mine). **The brief presents it as the general
  403 workaround; it should no longer be relied on as one.**
- ⭐ **Passport now has FIVE bodies and a SIXTH partial**: CSCN (agency) · VON (8%) · Hutton House ·
  Alice Saddy · FSTV — and sub-agent 2 separately logged **FSTV Passport coordination** as a lead
  from the school-board side, reaching the same body from a different direction.

## Final tree budget
**Me ≈55 tool calls / 3 WebSearch · sub-agent 1 ≈66 calls / 1 WebSearch · sub-agent 2 ≈78 calls /
0 WebSearch = ≈199 tool calls and 4 WebSearch calls for the whole tree.**
**NOBODY RAN OUT OF SEARCH. The tree used 4 of ~200.** Two sub-agents — the brief's cap — both
**Opus (claude-opus-5) named explicitly on the spawn**, both one level deep, neither spawned children.
