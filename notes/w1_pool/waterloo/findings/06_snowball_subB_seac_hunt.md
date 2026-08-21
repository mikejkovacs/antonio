# 06_snowball sub-agent B — HUNT RECORD
Status: IN PROGRESS
Date: 2026-08-21

Sub-agent B (Opus) of `06_snowball` · the SCHOOL-BOARD / SEAC leg · Waterloo Region · 2026-08-21.
I spawned no sub-agents (I am at the floor, as instructed).

## Method, in one line
Lead with sitemap and REST enumeration on each board, read every 200 **by its body**, pull the big
PDFs to disk and extract with `pypdf`, and spend WebSearch only where a domain had already failed DNS.

## WebSearch budget
**4 of 25 used.** Every query had "Ontario" appended, per the hard rule.
1. `Carizon Family and Community Services Kitchener Ontario merger new name 2026` → resolved the dead
   `carizon.ca` domain to the **Camino Wellbeing + Mental Health** merger (Carizon + KW Counselling +
   Monica Place). Result was decisive and I then verified Camino first-party.
2. `"Hatts Off" Haddington care and treatment group homes Kitchener Waterloo Ontario` → `hattsoff.com`
   (not the `.ca` in the board's naming) + a Global News investigation. Enough to disposition it as
   out-of-scope without loading the site.
3. `"Pioneer Youth Services" "Pine Grove" Kitchener Waterloo Ontario care and treatment` → identified
   it as a **privately owned** residential treatment centre operating Pine Grove Section School with
   WRDSB. Enough to disposition.
4. `Autism Ontario "Waterloo Region" chapter local contact coordinator Ontario` → pointed at the
   Central West region; I then **verified it first-party** rather than trusting the search result, and
   the first-party check also overturned a warning in our own carried row (see EDIT 4).
**I did NOT run out of search.** I finished with 21 calls unspent. What limited me was time, not budget
— the two things I would spend it on next are a Viamonde member-association roster and a first-party
pass on wrfn.info's standing programmes.

## Every source and query run, including the empty ones

### WRDSB (`wrdsb.ca`) — the 403 confirmed, and cleared exactly as the brief said
- `curl https://www.wrdsb.ca/wp-json/wp/v2/search?...` → **HTTP 401**, 118 bytes, `application/json`.
  Not a 403 and not a 404 — the REST API is **authentication-gated**, so the brief's "wp-json beats
  site search" tactic does **not** work on WRDSB. Recorded because a later pass will try it.
- `https://r.jina.ai/https://www.wrdsb.ca/sitemap.xml` → **LOADED-OK**, sitemap index (post-sitemap
  ×4, page-sitemap, category, post_tag ×3, group-sitemap).
- `https://r.jina.ai/https://www.wrdsb.ca/page-sitemap.xml` → **LOADED-OK**, **480 page URLs**
  enumerated to `wrdsb_pages.txt`. This is what found `/community/partner-seac/` — a SEAC roster page
  that is *not* linked from the special-education SEAC page and would not have been found by guessing.
- `/community/partner-seac/` → LOADED-OK via jina, 5,466 bytes. **Stale roster + descriptions + phones.**
- `/learning/programs/special-education/seac/` → LOADED-OK via jina, 5,361 bytes. **Current roster.**
- `/learning/programs/special-education/seac/agendas-minutes/` → LOADED-OK via jina, 16,430 bytes.
  Full agenda/minute index 2025-26 back to 2024-25 and earlier.
- `/learning/programs/special-education/special-education-plan/` → LOADED-OK via jina, 15,418 bytes.
- `/learning/programs/special-education/childrens-mental-health-resource-guide/` → LOADED-OK via jina,
  15,620 bytes. **Content is one paragraph and one outbound link** — it is not a resource guide, it is a
  pointer to **PCMH's** guide at `pcmh.ca/Waterloo`.
- `/our-schools/health-and-wellness/mental-health-well-being/community-resources/` → LOADED-OK via
  jina, 7,833 bytes. Nine categories including a **Developmental Services** section (which contains
  exactly one entry: Sunbeam).
- **PDF, direct `curl --compressed -L -A Mozilla`, no proxy needed:**
  `https://www.wrdsb.ca/wp-content/uploads/Draft-WRDSB-Special-Education-Plan-2025-2026.pdf` →
  **HTTP 200, 3,697,145 bytes, `application/pdf`**, 163 pages → `pypdf` → 359,110 characters. ⭐ Note
  for reuse: **the WRDSB 403 applies to HTML pages, not to `/wp-content/uploads/` PDFs** — the PDFs
  come down clean to plain curl with a browser UA. That is much cheaper than proxying them.
- **SEAC minutes PDFs, all direct curl, all HTTP 200 `application/pdf`, all extracted with `pypdf`:**
  September 10 2025 (193,508 b, 7 pp), October 8 2025 (178,077 b, 9 pp), November 12 2025 (166,982 b,
  7 pp), December 10 2025 (164,798 b, 5 pp), January 7 2026 (144,125 b, 6 pp), February 11 2026
  (140,534 b, 6 pp). **The "Association Reports" block in each is the single highest-yield artifact in
  this whole modality** — it is a dated, monthly, first-party programme calendar for every member
  association. It is where all four WWDSS bursaries came from.
- ⚠ **Minutes stop at February 11 2026 while agendas run to June 10 2026** — the board publishes March,
  April, May and June 2026 agendas with **no minutes posted**. Not a block; a publication lag. Say so
  rather than implying the committee stopped meeting.

### WCDSB (`wcdsb.ca`) — loads clean to plain curl, and its wp-json IS open
- `https://www.wcdsb.ca/sitemap.xml` → 200, 502 b (index: misc / post / page), `generated-on 'August
  21, 2026 9:12 pm'` — a free, exact currency stamp.
- `https://www.wcdsb.ca/page-sitemap.xml` → **621 page URLs** enumerated.
- `https://www.wcdsb.ca/wp-json/wp/v2/search?search=SEAC&per_page=50` → 200, real JSON. Also
  `search=special+education`. ⭐ **This worked and cost zero WebSearch**, and it is how I found the
  Section 23 page without guessing a path.
- `/programs-and-services/special-education/special-education-advisory-committee-seac/` → **200,
  1,286,232 bytes** (a very heavy page), body extracted and read. **Current roster + the full minutes
  index back to 2015-2016.**
- `/programs-and-services/special-education/section-23-treatment-program-partnerships/` → 200, read.
  **Four partnerships + the family-access rule.**
- `/programs-and-services/special-education/community-resource-link/` → 200, read. Contents:
  **one dead directory** (Access Waterloo Region) and a 2013 booklet. Recorded as an empty result.
- `/programs-and-services/special-education/transition-plan-for-students-at-wcdsb-2017/` → 200, read.
  Named pre-school transition partners **KW Habilitation Services, KidsAbility, Pre-School Autism
  Services** (all already in the pool). ⭐ **The one thing worth keeping from it, verbatim:** "For those
  students with more complex needs who will require community supports upon leaving secondary school,
  the **WCDSB Community and Workplace Officer** is available to assist… **The transition process for
  these students must be started 4-5 years prior to leaving school, in order to coordinate agency
  supports, as extensive wait lists exist for these supports.**" That 4–5-year lead time is an
  operational fact a caregiver needs and I did not see it anywhere else.
  ⚠ **The page is dated 2017 in its own URL slug and is materially stale**: it cites MCYS, the Autism
  Intervention Program, IBI-to-ABA "Connections for Students", and links `children.gov.on.ca` — all
  superseded by the OAP. Do not build a row from its autism content.

### Conseil scolaire Viamonde — the brief's parked-domain trap, confirmed and avoided
- I used **`csviamonde.ca` throughout and never touched `viamonde.ca`.**
- `https://csviamonde.ca/sitemap.xml` → 200, TYPO3 sitemap index (`/sitemap/pages/sitemap.xml`,
  `lastmod 2026-08-20`; plus three news sitemaps, `lastmod 2026-08-21`).
- `https://csviamonde.ca/sitemap/pages/sitemap.xml` → **434 page URLs** enumerated.
- `https://csviamonde.ca/wp-json/wp/v2/search?...` → **404**. ⚠ **Viamonde is TYPO3, not WordPress** —
  a `wp-json` 404 here is a CMS mismatch and is **not evidence of anything**.
- `https://csviamonde.ca/services/enfance-en-difficulte` → 200, 15,095 bytes, read. Scope statement +
  links to a "Guide des parents" and a "**Plan annuel 2026-2027**". **No member-association roster.**
- Its committee calendar page exists at `/gouvernance/calendrier-du-comite-enfance-en-difficulte`.
- **UNFINISHED, and I am recording it as unfinished rather than as an absence:** I did not recover a
  Viamonde CCED/CCÉS **member-association list**. Next step would be the "Plan annuel 2026-2027" PDF
  and the committee calendar page.

### Csc MonAvenir — the `/nos-ecoles/` trap fired exactly as briefed, and wp-json routed around it
- `https://www.cscmonavenir.ca/sitemap.xml` → **404 carrying a 14,761-byte HTML body**. A status-only
  check would have logged this as "sitemap exists". It does not.
- `https://www.cscmonavenir.ca/` → 200, **301s to `https://cscmonavenir.ca/`** (no `www`).
- `https://cscmonavenir.ca/wp-json/wp/v2/search?search=CCED&per_page=30` → 200, real JSON: thirteen
  "Réunion du CCED" posts plus four "Réunion du CCÉS" posts — **the committee was renamed mid-stream**,
  which is why a single-term search under-returns.
- `https://cscmonavenir.ca/wp-json/wp/v2/search?search=enfance+en+difficulté&per_page=30&subtype=page`
  → 200, and this is what returned the real page: `/comite-consultatif-de-leducation-en-specialisee/`
  (note the odd `de-leducation-**en**-specialisee` slug — it is **not** guessable).
- `/comite-consultatif-de-leducation-en-specialisee/` → 200, 25,371 bytes, read. Roster + Règlement
  464/97 composition + the full presentation index 2022-23 → 2025-26.

### Member-association and partner sites probed
| URL | Result |
|---|---|
| `https://epilepsysco.org/contact/` | **301 → `/about/contact-us/`**, 200, 14,745 b, read. ⚠ first attempt returned an empty body without `-L`; the redirect is the reason, not a block |
| `https://epilepsysco.org/about/areas-served/` | 200, read — the catchment sentence |
| `https://epilepsysco.org/wp-json/wp/v2/pages?search=contact` | 200, real JSON with `modified` to **2026-05-26** — free currency, zero search cost |
| `https://ldawc.ca/` | 200, 48,777 b, read |
| `https://counsellingwr.ca/` | 200, 20,982 b, read |
| `https://counsellingwr.ca/autism-mental-health-services/` | 200, 18,429 b, read |
| `https://shalomcounselling.org/` | 200, 75,412 b — **status confirmed only; I did not read its service pages** and have said so in the finding |
| `https://www.caminowellbeing.ca/` | 200 (`caminowellbeing.ca` 301s to `www`), links enumerated from the home page |
| `https://www.caminowellbeing.ca/services/supports-for-fasd` | 200, 11,907 b, read |
| `.../services/mental-health-treatment-services-for-children-youth-and-families-0-17` | 200, 13,273 b, read |
| `https://www.wwdss.ca/` | 200, 9,402 b, links enumerated |
| `https://www.wwdss.ca/programs/passport-funding-preparation-bursary-program` | 200, 6,881 b, read |
| `https://www.wwdss.ca/programs/camp-bursary` | 200, 7,556 b, read |
| `https://www.wwdss.ca/programs/adult-programming-bursary-program` | 200, 5,916 b, read |
| `https://www.autismontario.com/chapters/central-west-region` | **200, 13,551 b, real body** |
| `https://www.autismontario.com/region/central-west` | **404**, 54,993 b "Page not found" |
| `https://www.autismontario.com/region/central-west-region` | **404**, 54,993 b |
| `https://www.autismontario.com/regions` | **404**, 54,994 b |
| `https://www.autismontario.com/search?search_api_fulltext=Kitchener` | 200, 20,549 b, read — 7 results incl. the dated Kitchener event |

### Blocks, dead hosts and traps — each one, and what I did about it
1. **WRDSB 403 to plain curl.** Cleared with `https://r.jina.ai/https://…` exactly as briefed (inner
   scheme kept `https`). **But** its PDFs under `/wp-content/uploads/` come down to plain curl with a
   browser UA — use that for the big documents, it is far cheaper.
2. **WRDSB `wp-json` returns 401, not 403/404.** The REST route is closed on this board. Noted so the
   next pass does not spend time on it.
3. **`cscmonavenir.ca/sitemap.xml` is a 404 with a full HTML body (14,761 b).** The brief's "verify by
   body, never by status" rule fired here. Routed around it via `wp-json`.
4. **`carizon.ca` — no DNS record at all.** `dig +short carizon.ca A` → empty; `dig ... NS` → empty.
   That is a retired domain, materially different from a 403 or a 404, and it is what proved the
   Carizon→Camino merger rather than a guess.
5. **`hattsoff.ca`, `pioneeryouthservices.ca`, `muslimsocialservices.ca`, `www.mssk-w.org`,
   `accesswaterlooregion.ca`, `accesswaterlooregion.com` — all failed DNS resolution.** For Muslim
   Social Services the *correct* domain (`msswr.org`) was published on counsellingwr.ca; for the
   others the board pages carry stale domains.
6. **`www.temenos.ca` returned HTTP 530** (Cloudflare origin unreachable) with an 8,251-byte body.
   Recorded as a block, not as a dead organisation — and I have not asserted anything about Temenos
   beyond what WRDSB's own plan says.
7. **`pcmh.ca` — connection TIMED OUT twice** (25 s, both `/` and `/Waterloo`), returning `000`. This
   is a hang, not a 404 and not a refusal. Consequence worth stating: **WRDSB's Children's Mental
   Health Resource Guide page is a live board page whose entire content is a link to a host that does
   not respond.** And WRDSB's own current SEAC page lists **Parents for Children's Mental Health** under
   "**Previous Member Associations**". Two independent signals that PCMH's Waterloo presence has lapsed
   — but a timeout is not proof, so this is recorded as a **block plus a corroborating signal**, not as
   a verified absence.
8. **`caminowellbeing.ca/sitemap.xml` returns HTTP 200 with a well-formed but COMPLETELY EMPTY
   `<sitemapindex/>`.** A new variant of the measured trap family: not a zero-byte body, not nav
   chrome — a *valid* XML document asserting zero pages. Routed around it by parsing `href`s off the
   rendered home page, which yielded 40+ real service paths.
9. **`wwdss.ca/wp-json/...` returns a 404 HTML page of 22,793 bytes.** The site is **Concrete CMS**, not
   WordPress. Same lesson as Viamonde: a `wp-json` 404 is a CMS mismatch, never a finding.
10. **`autismontario.com` — our own carried warning is inverted.** `/chapters/central-west-region`
    is **live at 200**; `/region/…` and `/regions` are **404**. Both directions verified by body size
    and content, not status. Written up as EDIT 4.
11. **`epilepsysco.org/contact/` returned an empty body without `-L`.** It 301s to
    `/about/contact-us/`. A silent empty result that looks like a block and is not one.

### Verified absences — with GRAIN, METHOD and SOURCE
- **Csc MonAvenir's CCÉS names no Waterloo-Region organisation.** GRAIN: the complete published member
  list (6 named members against a 12-seat Reg. 464/97 composition). METHOD: full page body read.
  SOURCE: `cscmonavenir.ca/comite-consultatif-de-leducation-en-specialisee/`, 2026-08-21. Its three
  community seats are Contact Niagara, Centre francophone du Grand Toronto, and Ontario Health atHome.
- **"Access Waterloo Region" is dead.** GRAIN: the whole service. METHOD: DNS resolution attempted on
  both `.ca` and `.com`; both returned no record. SOURCE: the WCDSB page that still promotes it.
- **WRDSB's "Developmental Services" community-resource category contains exactly ONE organisation.**
  GRAIN: the entire category on the board's curated page. METHOD: full body read. SOURCE:
  `wrdsb.ca/our-schools/health-and-wellness/mental-health-well-being/community-resources/`. The single
  entry is **Sunbeam Community and Developmental Services, 519-893-6200**. A board serving ~64,000
  students routes every developmental-disability question to one phone number — worth stating plainly.
- **No Learning Disabilities Association *for Waterloo Region* exists on either board's roster.** GRAIN:
  both current rosters. METHOD: both read in full. SOURCE: the two SEAC pages. WRDSB's LD seat is held
  by the **Wellington County** association; WCDSB's nearest equivalent is the Toronto-based
  International Dyslexia Association Ontario.
- ⚠ **NOT claimed as an absence:** anything about Viamonde's member associations (I did not finish),
  or about PCMH (host timed out — a block).

### De-duplication actually run
`grep -i` against `data/local_resources.csv` **and** `data/programs.csv` for: Autism Ontario, Carizon,
Camino, Epilepsy, Learning Disabilities, Down Syndrome, Parents for Children, Dyslexia, ADHD, Easter
Seals, Cerebral Palsy, Tourette, Family and Children, VOICE, Visually Impaired, Bright Children,
Lutherwood, Pioneer Youth, Ray of Hope, Hatts Off, Langs, Temenos, Counselling Collaborative,
Interfaith Counselling, Muslim Social, Shalom Counselling, Woolwich Counselling, Big Brothers, Suicide
Prevention, Pine Grove, Adonai, Front Door, Plexus, Encompass, St. Agatha, Polaris, Zero2Six, Grand
River Hospital, CPRI, Child and Parent Resource, CMHA, HERE 24/7, Kind Minds, OK2BME, Sexual Assault
Support, oneROOF, Argus, Starling, John Howard, Rhythm.
Then `grep -il` for the same names across all 20 files in
`notes/w1_pool/waterloo/findings/`, so that everything I report is genuinely additional to
`01_municipal*`, `02_211index`, `03_cmsm*`, `04_provlocal*`, `05_news` and `06_snowball_subA_funders`.
Catchments of every carried hit were opened and read (not just counted) for `loc_epilepsy_sco` and
`loc_autism_ontario` — both turned out to be **edits, not duplicates**, exactly as the brief predicted.

### Sibling de-confliction
Sub-agent A (funders) already touched Lutherwood, Ray of Hope, Langs and Camino; sibling `02_211index`
already has Waterloo Wellington Down Syndrome Society and Porchlight; sibling `01_municipal` has
Woolwich Counselling and Interfaith. I have flagged each of those as "already in the pool" **at the
organisation level** and reported only the school-board-derived layer on top (the ECPP/Section 23
school programs, the four WWDSS bursaries, the CCWR autism stream, Camino's five child programs).

## Approximate tool-call count and runtime
~**42 tool calls** (≈36 Bash, 4 WebSearch, 1 ToolSearch, plus the file writes), single pass, no
sub-agents. Roughly 25 minutes wall-clock. Helper files namespaced under
`…/scratchpad/snowball_subB/` throughout — never bare `/tmp`.
