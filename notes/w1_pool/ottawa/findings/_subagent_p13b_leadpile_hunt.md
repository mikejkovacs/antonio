# Hunt record — sub-agent B, Ottawa pass-2 LEAD-pile own-site walk

Agent: sub-agent B of `13_pass2_index_snowball`, model **claude-opus-5**. Sub-agents spawned: **NONE** (forbidden by my task).
Ran roughly 55 minutes. Nothing committed, no `git add`.

## I RAN OUT OF SEARCH: **NO.**
**WebSearch calls used: 2 of my self-imposed cap of 40.** The two were:
1. `ottawa.ca "Le P'tit Bonheur" loisirs inclusifs Richelieu-Vanier adults developmental disability Ontario` — needed because `ottawa.ca` is unreadable to any fetching client (see blocks). Returned the 211 record, the City programme PDF and, decisively, the Radio-Canada closure story for the *other* P'tit Bonheur.
2. `"Disability Empowerment Equality Network" DEEN Ontario Ottawa programs` — needed because `deen.ca` timed out and the real domain was unknown. Returned `deensupportservices.ca`.
Everything else was direct URL probing, sitemap/`wp-json` enumeration, an independent index, the Wayback CDX API, and a real browser. **The sweep is converged, not truncated.**

**Total tool calls: ~57** (about 40 Bash/curl batches, 12 browser calls, 2 WebSearch, 2 file writes, 1 ToolSearch pair).

---

## Method that did the work
1. One repo `grep` up front for all 20 names against `data/local_resources.csv` + `data/programs.csv`.
2. Batch domain probe (10 domains at once) → immediately separated live / JS-shell / 403.
3. **Sitemap + `wp-json` enumeration before any page guess.** This is what found the pages nobody could guess: `ccrw.org/ccrw-locations/ccrw-ottawa/`, `neilsquire.ca/contact-us/central-regional-office/`, `rosss.ca/transportation-services/`, `crcoc.ca/en/adults/home-support-services/`, `vhaottawa.ca/rite-program/`. `wp-json` also handed over free `modified` dates, which are the currency evidence for Tamir, ROSSS and The Good Companions.
4. **`champlainhealthline.ca` as the zero-WebSearch independent index.** Serves plain `curl --compressed` + browser UA. Taxonomy nodes read: 10883 community support (298 in-region), 10296 independent living (18), 10707 employment (25), 10471 advocacy (26), 10164 caregiver support (20), 10276 adult respite (41). **Repeater-boundary rule applied literally**: I split every listing at the `ctl00_ContentPlaceHolder1_rptOtherServices` marker in the markup and read only `rptRegionalServices` — verified on node 10883 where the counter showed exactly 298 regional / 10 other. I never used the alphabet restart.
5. **Wayback CDX for the one dead-looking domain**, per the registry-not-another-domain-probe rule.
6. **A real Chrome session as the last client**, for the two hosts nothing else could read.

## Every URL loaded, including the empty ones

### Domain probes (curl --compressed, desktop-Chrome UA)
| URL | Result |
|---|---|
| `https://www.tamir.ca/` | 200, 26,783b — **correct domain; `tamirfoundation.ca` was pass 1's wrong guess** |
| `https://causewayworkcentre.org/` | 200 but **1,828b — JS-only SPA** |
| `https://www.neilsquire.ca/` | 200, 26,630b |
| `https://ccrw.org/` | 200, 47,000b |
| `https://rosss.ca/` | 200, 40,792b |
| `https://thegoodcompanions.ca/` | 200, 11,013b |
| `https://glebecentre.ca/` | **403, 2,983b — Cloudflare managed challenge** |
| `https://crcoc.ca/` | 200, 25,609b (redirects to `www.crcoc.ca/en/`) |
| `https://www.vha.ca/` | 200, 27,759b — **wrong organisation (Toronto)** |
| `https://parkinson.ca/` | 200, 36,261b |
| `https://vhaottawa.ca/` | 200, **126,953b — the correct Ottawa VHA** |
| `https://oilrc.com/` | 200, 25,932b |
| `https://www.pathwaysind.com/` | 200, 21,333b — **the correct Pathways** |
| `https://pathwaystoindependence.org/` | 200, 98,668b — **NAMESAKE TRAP, Long Beach California (area code 562)** |
| `pathwaystoindependence.ca` | DNS: could not resolve |
| `pathways-independence.ca` | DNS: could not resolve |
| `deen.ca` / `www.deen.ca` | **curl exit 28, connection timed out (15s), twice** |
| `deennetwork.ca` / `disabilityempowerment.ca` | DNS: could not resolve |
| `https://www.deensupportservices.ca/` | 200 (via sitemap) — the correct domain |
| `https://daneo-raipheo.ca/` | **curl exit 60, SSL "unable to get local issuer certificate"**; with `-k` → **503, 918b**. Same for `www.` and `http://`. |
| `vhaottawa.ca` alt forms `vha-ottawa.ca`, `healthandhomesupport.ca` | DNS: could not resolve |
| `https://ottawa.ca/en/…` (3 real + 1 deliberately invented path) | **all 200 at 1,051–1,053b — an undifferentiated JS shell. A 200 here means nothing.** |
| `https://ottawa.ca/sitemap.xml` | empty body |
| `https://ottawa.ca/en/search?keys=…` and `?search_api_fulltext=…` | **404 "Page not found" (both parameter shapes)** |

### Sitemaps / `wp-json`
| Target | Result |
|---|---|
| `tamir.ca/sitemap.xml`, `/sitemap_index.xml`, `/wp-sitemap.xml` | **all 404** — fell back to `wp-json/wp/v2/pages`, 200, **~190 pages with `modified` dates** |
| `causewayworkcentre.org/sitemap.xml` | 200, 369b — **real XML, 23 capitalised routes** (`/About`, `/Programs`, `/SocialEnterprises`, `/Wellness`, `/CausewayConnect`, `/Employers`, `/Volunteer`, `/News`, `/Publications`, `/Leadership`, `/Contact`, `/Careers`, `/Donate`, `/LegacyGiving`, `/Accessibility`, `/Privacy`, `/Terms`, `/JobDetail`, `/NewsDetail`, `/ManageNews`, `/CareersAdmin`, `/VolunteerAdmin`, `/`) |
| `causewayworkcentre.org/sitemap_index.xml`, `/wp-sitemap.xml`, `/wp-json/…` | **200s carrying the SPA HTML shell, not XML/JSON — textbook blocked-200s** |
| `rosss.ca/sitemap.xml` | 200 → `page-sitemap.xml` **90 pages** |
| `thegoodcompanions.ca/sitemap.xml` | 200 → `page-sitemap.xml`; `wp-json` header **`x-wp-total: 91`** |
| `www.crcoc.ca/sitemap.xml` | **404**; `sitemap_index.xml` **200** → `page-sitemap.xml`, ~180 bilingual pages |
| `glebecentre.ca/*sitemap*` | **403, identical Cloudflare interstitial for all three** |
| `www.neilsquire.ca/sitemap.xml` | 200 → `page-sitemap.xml` |
| `ccrw.org/sitemap.xml` | 200 → 25 child sitemaps incl. `page-sitemap.xml` |
| `mssociety.ca/sitemap.xml` | 200, 28,269b — **redirects to `mscanada.ca`; ZERO URLs containing "ottawa"** |
| `www.autismontario.com/sitemap.xml` | 200, 22,841b — **exactly ONE URL containing "ottawa"**, the dead CLC page |
| `cnib.ca/sitemap.xml` | 200, 54,104b — found the Ottawa hub news item and 4 Ottawa event pages |
| `accesscss.ca/sitemap.xml` | 200, 2,431b — ~140 URLs incl. a whole CSS document library |
| `www.vha.ca/sitemap.xml` | 200, 418b — CDATA-wrapped index, **no Ottawa** |
| `www.parkinson.ca/sitemap.xml` | 200, 720b → `care-finder-sitemap.xml` gave 8 Ottawa/Eastern-Ontario entries |
| `vhaottawa.ca/sitemap_index.xml` | 200, 352b → `page-sitemap.xml` (EN + FR) |
| `pathwaysind.com` (via `pathwaystoindependence.org` first) | `.org` sitemap read, identified as the wrong org, then correct domain probed |
| `deensupportservices.ca/sitemap.xml` | 200, 1,634b, 27 pages |

### Content pages read (all LOADED-OK unless stated)
Tamir `/our-work/` `/applying-for-services/` `/childrens-services/` `/day-services/` `/residential-services/` `/keshet-community-connections/` `/contact-page/` · ROSSS `/transportation-services/` `/new-clients/` `/service-rates/` `/support-services/` `/caregiver-services/` · Good Companions `/community-support-services/` `/community-support-services/transportation/` `/programs-services/adult-day-program/` · CCRW `/ccrw-locations/ccrw-ottawa/` · Neil Squire `/contact-us/central-regional-office/` · OILRC `/` `/programs` · CRCOC `/en/adults/home-support-services/` `/en/about-us/our-communities/` `/en/early-on/autism/` `/en/adults/health-resources/` · VHA Ottawa `/attendant-services/` `/support-housing/` `/rite-program/` · Pathways `/` `/about/` `/contact/` · CNIB `/en/event/ottawa-youth-games-club` `/en/event/ottawa-hub-walkers` `/en/news/cnib-foundation-opens-ottawa-community-hub-lansdowne-park` · Autism Ontario `/region/east` `/ottawa-community-leadership-council` · Parkinson `/care-finder/ottawa-west-support-group/` `/care-finder/eastern-ontario-support-group/` · ACCESSCSS `/about` `/find-services` `/transportation` `/members` · DEEN `/drop-in-program` `/contact-us` · Radio-Canada `nouvelle/2031439` (200, 137,612b) · City of Ottawa programme PDF `scsonline.ca/wp-content/uploads/2025/07/Ce-programme.pdf` (200, 378,730b, `application/pdf`, extracted with `pypdf`).

**Empty / negative results, recorded as required:**
- `cnib.ca/en/contact/ottawa-community-hub` → **404** (the analogous Barrie path exists; Ottawa's does not).
- `cnib.ca/en/ontario/ottawa` → **404**.
- `211ontario.ca/service/95591449/…` → 200 but **757 bytes reading only "Verification"** — a blocked-200.
- `glebecentre.ca/community-support-services/` and `/wp-sitemap.xml` in Chrome → **404 "Sorry, we can't find that page"** (post-relaunch, not programme death).
- Tamir `wp-json` `content.rendered` is **EMPTY** on `/applying-for-services/`, `/childrens-services/`, `/day-services/`, `/keshet-community-connections/` — Elementor stores body content in post meta. The text came from the rendered HTML with duplicated nav lines filtered out.
- Champlain Healthline node 10164 (caregiver support): **20 in-region records, none matching my 20 bodies** except EORC. Node 10276 (adult respite): 41 in-region, two relevant.

## Every block, and how I got round it (or didn't)

**1. `glebecentre.ca` — Cloudflare managed challenge.** `curl --compressed` + desktop UA → 403 ("Checking your browser before accessing. Just a moment…"). **`https://r.jina.ai/https://glebecentre.ca/` → ALSO 403, and the interstitial's own JSON names `cZone: 'r.jina.ai'` — the proxy itself is the challenged client this session.** ⚠ **This means `r.jina.ai` was unavailable for every target in this pass; anyone relying on it should re-test before assuming it works.** Got round it two ways: (a) **champlainhealthline.ca**, which yielded four dated Glebe records; (b) **a real Chrome session**, which cleared the challenge on first navigation and read the whole relaunched site. **Client that worked: Chrome.**

**2. `causewayworkcentre.org` — base44/Supabase React SPA.** Not WordPress despite the guess; `wp-json` returns the shell, the favicon is served from `qtrypzzcjebvfcihiynt.supabase.co`. `sitemap.xml` is real XML and gave the routes; `sitemap_index.xml`/`wp-sitemap.xml` are blocked-200s. `r.jina.ai` → Cloudflare. **Chrome worked, but only with an explicit 3-second wait after `navigate`** — an immediate `get_page_text` errors with "No text content found", which would read as a failure if you didn't retry.

**3. `ottawa.ca` — undifferentiated JS shell.** Every path, including one I invented, returns 1,051–1,053 bytes. `sitemap.xml` is empty. Both search-parameter shapes 404. Chrome's own text extraction returns the "Page not found" body. **Got round it via a WebSearch that surfaced the City's own programme PDF on a third-party host.** Not solved for ottawa.ca generally — flagging it for whoever owns City pages.

**4. `www.crcoc.ca` — TLS version alert to Python.** `urllib` fails with `TLSV1_ALERT_PROTOCOL_VERSION`; **`curl --compressed` succeeds on the same URL.** Pass 1 read this host as "JS/WordPress boilerplate, no usable text" — that was the client, not the site. **Client that worked: curl.**

**5. `daneo-raipheo.ca` — incomplete certificate chain, then a genuine 503.** Went to a **registry** rather than probing again: Wayback CDX shows unbroken 200s to 2026-01-13, and that snapshot rendered. Outage, not dissolution. No successor found.

**6. `autismontario.com/ottawa-community-leadership-council` — transient 502.** `urllib` got HTTP 502; `curl` got 200 seconds later. Varying the client resolved it; I did not record the 502 as anything.

**7. Nav-chrome swamping.** Tamir's first extraction was ~90% menu. Fixed with a line-frequency filter that drops any line appearing more than once on the page (site nav repeats in header and mobile menu). Applied to every WordPress target thereafter.

**8. Browser JS execution guarded.** `javascript_tool` returned `[BLOCKED: Cookie/query string data]` for any `fetch()` — with or without `credentials:'include'`, with or without query strings. Worked around with `navigate` + `get_page_text` + `read_page`, which is slower but sufficient.

## Verified absences (grain, method, source named)
- **Autism Ontario has no Ottawa service page.** Grain: the org's complete `sitemap.xml` (22,841b), read end to end for the substring "ottawa". Method: sitemap enumeration, not keyword search. Result: exactly one match, `/ottawa-community-leadership-council`, whose own content is a **2018-2019** officer roster. The live structure is the **East Region**. This is an absence of a *distinct Ottawa entity*, **not** an absence of Autism Ontario service in Ottawa — East Region staff and 2026-dated events exist.
- **Parkinson Canada has no Eastern Ontario office.** Grain: the org's `care-finder-sitemap.xml` plus `listing-` and `event-` sitemaps, filtered for ottawa/eastern-ontario. Method: sitemap enumeration. Result: eight entries, all **support groups or clinics**, none an office. Free and real, but no address beyond a postal code and no dated schedule.
- **`vha.ca` contains no Ottawa content.** Grain: its full sitemap index. This is an absence *on that domain* and is not a statement about VHA in Ottawa — `vhaottawa.ca` is a separate live site.
- **NOT asserted as absences:** ottawa.ca's inclusive-recreation pages (unread — client block, and I say so); Causeway's `/SocialEnterprises`, `/Wellness`, `/News` (not opened); the current-season activity codes for Le P'tit Bonheur (only the 2024-25 flyer was found); whether the Glebe Dementia Adult Day Program still runs (site says no, healthline says yes — a discrepancy, not a finding).

## Corrections made, both sides quoted (per the correction rule)
1. **O315 ROSSS age.** 211Ontario: "minimum age 65 years". ROSSS's own Transportation page (modified 2026-07-15): "Services are available to seniors 55+, and adults with disabilities." → **no 65 floor.**
2. **O209 CNIB postal code.** Register: "425 Marché Way Unit 104, Ottawa, ON **K1S 5J3**". CNIB's own current event page: "425 Marché Way Suite 104, Ottawa ON **K1S 5H6**".
3. **O017 Good Companions ADP gate.** Pass 1: "dementia-gated". The programme's own criteria: "Early onset to mild Alzheimer's, Dementia or Cognitive Impairment, **or Adults with Physical Disabilities**" — an OR, and a **$24.00 per day** fee pass 1 did not have.
4. **O212 Pathways address.** Register: "356 Woodroffe Ave, Ottawa". The org's own contact page prints only "Ottawa ON K2A 3V6" and a fax — **no street line**. Not a refutation; flagged as unconfirmed first-party.
5. **O170 Tamir domain.** Pass 1 guessed `tamirfoundation.ca` (DNS failure) and never re-fetched. Correct: **`www.tamir.ca`**, fully readable.
6. **O212 Pathways domain.** `pathwaystoindependence.org` is a **California** charity, not this body. Correct: **`pathwaysind.com`**.
7. **O259 VHA domain.** `vha.ca` is VHA Home HealthCare (Toronto). The Ottawa body is **`vhaottawa.ca`**, a different organisation with the same abbreviation.

## Things I deliberately did not do
- **Overbrook-Forbes CRC:** not touched. Already resolved DEAD via Wayback CDX; zero calls spent, as instructed.
- No sub-agents spawned (forbidden).
- No commits, no `git add`, no edits to `ottawa_pool.csv` — ids stay frozen.
