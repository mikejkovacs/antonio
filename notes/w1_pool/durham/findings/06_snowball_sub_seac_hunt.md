# Durham — modality 06_snowball_sub_seac — HUNT RECORD (in progress)

Agent: Opus (claude-opus-5). Started 2026-08-21. WebSearch cap self-imposed: 20 calls.

## Recall-loss statement (mandatory, per finder brief)
The 211 family is withdrawn as a discovery instrument (owner decision 2026-08-21), removing
discovery-BY-NEED (measured 37%/76% of records in two prior areas). This leg carries none of
that load directly — a SEAC roster is a first-party curated list — but any ABSENCE I assert
about "no other Durham disability association exists for condition X" is weakened accordingly
and is stated only at the grain of the roster I read.

## Sources run
(appended as I go)

## Instrument note — the four boards' platforms (established first, before any search)
- **DDSB (`ddsb.ca`)** and **DCDSB (`dcdsb.ca`)** run the SAME CMS (eSolutionsGroup / Umbraco,
  "govstack"). Neither uses BoardDocs or eSCRIBE. **`sitemap.xml` is live and complete on both**
  (DDSB 745 URLs · DCDSB 3,350 URLs) — so the whole page layer was enumerable at ZERO WebSearch
  cost. `robots.txt` on ddsb.ca allows everything except `/bin/ /config/ /install/ /umbraco/
  /views/ /sandbox/ /members-area/`.
- ⚠ **The guessed `.aspx` paths 404.** `ddsb.ca/en/programs-and-learning/special-education-advisory-committee.aspx`
  → **HTTP 404** (51,236 bytes of real 404 page, not a block). Same for the dcdsb `.aspx` guess.
  The live paths are trailing-slash, no `/en/`, no `.aspx`. **Take paths from the sitemap, never guess.**
- ⚠ **STAGING HOST LEAK, recorded per the brief's "staging hosts are archives, never sources":**
  two links inside live dcdsb.ca pages point at **`https://dcdsb-001-ca.govstack.com/`** (the
  eSolutions build host). Do not store a govstack.com URL in a row.
- `curl --compressed` with a browser UA got real bodies from both hosts on every request. No 403,
  no Cloudflare interstitial, no zero-byte body. No proxy needed for ddsb.ca / dcdsb.ca.

## Sitemap greps run (zero search cost)
`grep -o '<loc>...' | grep -Ei 'seac|special-ed|advisory|transition|autism|resource|mental-health|accessib'`
- DDSB → the SEAC hub, `seac-meeting-calendar`, `inclusive-student-services/autism-resource-services`,
  `inclusive-student-services/life-beyond-high-school-transition-supports`, plus two SEAC news posts
  (`looking-for-seac-association-members`, `seac-membership-update`).
- DCDSB → the SEAC page, the whole `student-services-special-education/*` tree (19 pages incl.
  `special-education-plan`, `project-search`, `durham-catholic-autism-resource-team-dcart`), and
  ⭐ the `pathways-to-student-success/community-resources/` tree — which is the transition-to-adult
  agency appendix in web form, split into two child pages.

## Repo grep results (required before flagging anything new)
| name | local_resources.csv | programs.csv | verdict |
|---|---|---|---|
| Association for Bright Children | 1 (inside `loc_ycdsb_seac` only) | 0 | not an entity row |
| Autism Ontario | 4 | 2 | carried `loc_autism_ontario`, PROVINCIAL, `serves_municipalities` EMPTY |
| Easter Seals | 2 | 6 | carried as programme `prog_easterseals_on_equipment` (provincial) |
| Kerry's Place | 3 | 15 | carried `loc_kerrys_place` — **catchment omits all 8 Durham munis** |
| Autism Home Base | 0 | 0 | **NEW** |
| Nova's Ark | 0 | 0 | **NEW** |
| Sunrise Youth Group | 0 | 0 | NEW (distinct from carried Sunrise DSS? — checked below) |
| Durham Family Court Clinic | 0 | 0 | **NEW** |
| Tropicana Community Services | 0 | 0 | NEW |
| Deafblind / Deaf Blind Community Services | 0 | 0 | NEW for Durham |
| Durham Community Health Centre | 0 | 0 | **NEW** |
| Women's Multicultural Resource and Counselling Centre of Durham | 0 | 0 | **NEW** |
| Sawubona Africentric Circle of Support | 0 | 0 | **NEW** |
| OPVIC / Ontario Parents of Visually Impaired Children | 0 | 0 | NEW (provincial) |
| VOICE for the Hearing Impaired | 0 | 0 | NEW (provincial) |
| Canadian Hearing Services | 4 | 1 | no Durham service point carried |
| Dnaagdawenmag Binnoojiiyag | 1 | 3 | carried, **catchment = Barrie\|Midland\|Tiny\|Ramara** — no Durham |
| Grandview School | 0 | 0 | **NEW** (the Section 23 school authority itself) |
| Project SEARCH | 0 | 3 | carried elsewhere; DCDSB runs a Durham instance |

⭐ **PRECEDENT ESTABLISHED:** the repo already carries **`loc_ycdsb_seac`** — "YCDSB Special
Education Advisory Committee and its York member associations", `geography_type: school_board`.
So a SEAC roster is an EXISTING modelled row shape in this project, and the Durham analogues
(`loc_ddsb_seac`, `loc_dcdsb_seac`) are the natural output of this leg. The York row's own note
also carries the warning I have to apply here verbatim: *"WRITE IT AS FIVE YORK BODIES PLUS A
POINTER TO THE REGION, NOT AS 'EIGHT DISABILITY ASSOCIATIONS'"* — because several roster members
are provincial advocacy bodies that do not belong in an answer to a local family.
Also `prog_ycdsb_life_after_high_school` ("Life After High School: Transition Planning Symposium")
— a board transition EVENT is already a carried programme shape. DCDSB's Durham analogue is below.

## Full source/query log (every one, including the empty)

**WebSearch calls used: 0 (zero). Self-imposed cap was 20. I did NOT run out of search —
I never needed it.** Every finding below came from direct URL probing, sitemap/`wp-json`
enumeration, PDF extraction and one Wayback CDX call. This is the brief's "lead with direct URL
probing" rule paying off: a board's roster is a first-party page, and searching for it would only
have found the same page more expensively.

### Board page layer
| # | URL / call | Result |
|---|---|---|
| 1 | `ddsb.ca/en/programs-and-learning/special-education-advisory-committee.aspx` | **404** (51,236 b real 404 page). Guessed path — wrong CMS convention |
| 2 | `ddsb.ca/robots.txt` | 200, 198 b, allows all but 7 admin paths |
| 3 | `ddsb.ca/sitemap.xml` | 200, 168,968 b, **745 URLs** |
| 4 | `dcdsb.ca/en/about-our-board/special-education-advisory-committee.aspx` | **404** (37,487 b) |
| 5 | `dcdsb.ca/sitemap.xml` | 200, 763,097 b, **3,350 URLs** |
| 6 | `ddsb.ca/about-ddsb/special-education-advisory-committee/` | ✅ 200, 110,471 b — **full roster + descriptions + reps + emails** |
| 7 | `dcdsb.ca/our-board/our-committees/special-education-advisory-committee/` | ✅ 200, 128,123 b — **roster + 2025-26 dates** |
| 8 | `ddsb.ca/…/inclusive-student-services/life-beyond-high-school-transition-supports/` | ✅ 200, **259,989 b** — the single richest page of this leg |
| 9 | `ddsb.ca/…/inclusive-student-services/autism-resource-services/` | 200, 75,689 b — internal board team (ART), **no community agencies**, no family-facing programme → not a candidate |
| 10 | `dcdsb.ca/…/pathways-to-student-success/community-resources/recreationsocial-programs-and-community-agencies/` | ✅ 200, 110,942 b — 25 named agencies with hrefs |
| 11 | `dcdsb.ca/…/community-resources/health-care-supports/` | ✅ 200, 108,723 b — 17 named agencies with hrefs |
| 12 | `dcdsb.ca/…/student-services-special-education/special-education-plan/` | 200, 227,941 b → 41,370 chars text. **Standard 4 names no agency** (see findings Part 4 §4) |

### PDFs (all `file`-verified as real PDFs, all extracted with `pypdf`)
| URL | Bytes | Yield |
|---|---|---|
| `www.ddsb.ca/media/1smjzx35/iss-se-plan-2026-2027-final-as-of-july-9-2026.pdf` | **68,381,380** | DDSB Special Education Plan **2026-2027, "final as of July 9, 2026"** — downloaded and verified; **NOT text-mined this run** (68 MB). ⚠ **Left on the table: this is the freshest board artefact in Durham and its Standard 4 appendix is unread.** |
| `…/4bhfr4le/lbh-2024-25-community-guide.pdf` | 1,092,056 | ⭐ **13 pages, the Life Beyond High School EVENT GUIDE 2024** — a board-curated Durham directory **organised BY MUNICIPALITY** with phones, emails and service ticks. ~15 bodies new to `data/` |
| `…/snng250o/2025-life-beyond-high-school-transition-planning.pdf` | 9,981,548 | downloaded, verified real; not mined |
| `…/eadaaijz/impact-report-autism-home-base.pdf` | 2,795,421 | downloaded, verified real; used as currency evidence only |
| `csviamonde.ca/fileadmin/…/3.3_-_2026-04-07-pv-rencontre_no_8_-_VF.pdf` | 170,394 | ⭐ 7 pages — **the Viamonde CCÉS roster, recoverable nowhere else** |

### French-language boards
| # | Call | Result |
|---|---|---|
| 13 | `csviamonde.ca/robots.txt` | 200 — TYPO3; sitemap allowed |
| 14 | `csviamonde.ca/wp-json/wp/v2/pages` | **404 (TYPO3, not WordPress)** — recorded because the 404 body is a well-formed French error page that could be misread |
| 15 | `cscmonavenir.ca/robots.txt` | 200, `Disallow:` (nothing blocked) |
| 16 | `cscmonavenir.ca/wp-json/wp/v2/pages?per_page=1` | ✅ **200, real JSON — WordPress with an OPEN REST API** |
| 17 | `cscmonavenir.ca/wp-json/wp/v2/search?search=…` ×5 (`consultatif`, `enfance en difficult`, `CCED`, `transition`, `ressources communautaires`) | 25/25/25/25/15 hits. **Zero WebSearch cost.** Located the CCÉS page and the two Project SEARCH news items |
| 18 | `cscmonavenir.ca/wp-json/wp/v2/pages?slug=comite-consultatif-de-leducation-en-specialisee` | ✅ 200 — roster + **`modified: 2026-08-12`** |
| 19 | `csviamonde.ca/sitemap.xml` → `/sitemap/pages/sitemap.xml` | 200 (sitemap index → **434 URLs**) |
| 20 | `csviamonde.ca/services/enfance-en-difficulte` | 200, 15,205 b — **no member names** |
| 21 | `csviamonde.ca/services/le-coin-dapprentissage/ressources-pour-les-eleves-a-besoins-particuliers` | 200, 23,322 b — **EMPTY for our purposes**: it is a list of literacy/numeracy *learning apps* (Boukili, Lalilo, Abracadabra…), zero Ontario service organisations. Recorded so nobody re-fetches it |
| 22 | `csviamonde.ca/gouvernance/calendrier-du-comite-enfance-en-difficulte` | 200, 16,849 b — calendar + PDF links, **no roster** |

### Candidate own-sites (all probed directly; no search)
`autismhomebase.com` 200/38,353 · `sarahsplace.ca` 200/394,864 (Wix, **JS-only** on the program
page; `r.jina.ai` cleared it) · `tristansplace.ca` 200/20,549 · `karis.org` 200/31,827 ·
`novasark.ca` 200/17,373 + `/programs/` 200/13,828 · `myplacedp.ca` 200/15,518 · `gcdn.ca`
200/63,315 · **`www.dfcc.org` 200 → redirects to `nscommunity.ca`** · `durhamchc.ca` 200/33,095 ·
`sawubonaacs.org` 200/236,616 (Wix; read via `r.jina.ai`) · `mellysworkplace.ca` 200/85,959
(Shopify) · **`inclusivehoops.com` 404/918** · `progressivelifecentre.ca` 200/53,634 ·
`phoenixhomecare.co` 200/29,463 · `kerrysplace.org/contact-us/` ✅ 200/29,199 (**the catchment
edit**) · `binnoojiiyag.ca/about/communities/` ✅ 200/16,341 (**the Scugog edit**).

**Guessed paths that 404'd** (recorded because each one is the brief's "take paths from the
sitemap, never guess" rule in action): `autismhomebase.com/become-a-member/`, `karis.org/locations/`,
`sarahsplace.ca/about`, `durhamchc.ca/programs-services/`, `sawubonaacs.org/about`,
`gcdn.ca/about-us`. **Every one was then recovered from the site's own sitemap** — except
`karis.org`, whose `sitemap.xml` AND `wp-sitemap.xml` both 404: **karis.org has no discoverable
sitemap and its Durham location page was not found. Recorded as an unresolved block.**

### Sitemap/REST enumeration on candidate sites (zero search cost, per the brief)
- `autismhomebase.com/wp-sitemap.xml` 200 → `wp-sitemap-posts-page-1.xml` → **56 pages** incl. the
  membership, hub, studio, LEAP-workshop and Zen-Den pages that guessing missed.
- `durhamchc.ca/sitemap.xml` 200 → **`service-sitemap.xml` → all 21 service leaves enumerated**,
  which is what makes the "no disability stream" absence a real enumeration rather than a keyword
  miss.
- `sarahsplace.ca/sitemap.xml` → `pages-sitemap.xml` → 15 pages.
- `gcdn.ca/sitemap.xml` → an events-led sitemap (its best currency evidence).
- `mellysworkplace.ca/sitemap.xml` → Shopify children (products/pages/collections/blogs).
- `sawubonaacs.org/sitemap.xml` → Wix `dynamic-*` children (staff, board-of-directors, gallery,
  meetings-and-events).

### Wayback CDX
- `cdx/search/cdx?url=inclusivehoops.com&matchType=domain` → **exactly one row**:
  `http://inclusivehoops.com/feed/ 20260301213636 200`.
- ⚠ A **control** CDX query (`url=novasark.ca`) **TIMED OUT after 40 s with 0 bytes**, and an
  earlier CDX call returned empty. **So the archive was answering unreliably during this run and
  a single empty CDX result here must not be read as "never archived."** Noted because the brief
  warns specifically about 0-results that read like findings.

### Blocks encountered, and how they went
- **No 403, no Cloudflare interstitial, no zero-byte body, no gzip-binary anywhere in this leg.**
  `curl --compressed` + a desktop UA got a real body from every host that answered.
- Two **JS-only Wix** pages (`sarahsplace.ca/day-program-learning-centre`, `sawubonaacs.org/`)
  returned CSS instead of content; `sarahsplace.ca` additionally threw
  `curl: (92) HTTP/2 stream 1 was not closed cleanly: INTERNAL_ERROR`. **`https://r.jina.ai/https://…`
  cleared both on the first try.**
- ⚠ **Staging-host leak recorded** (brief: *staging hosts are archives, never sources*): live
  dcdsb.ca pages link to **`https://dcdsb-001-ca.govstack.com/…`**. Board media is served from
  **`media-003-ca.cdn.govstack.com`**, which IS the real CDN (files verified), but the same media
  is reachable on the board's own `www.ddsb.ca/media/…` path — **prefer the board path in any row.**

### Sub-agents
**None.** My task forbade it (*"You may NOT spawn any sub-agents of your own"*) and I spawned none.

### Instruments my task suggested that turned out NOT to apply
- **BoardDocs** — neither English board uses it.
- **eSCRIBE `GetSearchData.asmx` POST** — **not applicable and not attempted**: neither DDSB nor
  DCDSB runs an eSCRIBE portal (`pub-*.escribemeetings.com`), both being eSolutions/Umbraco with
  complete public sitemaps. The eSCRIBE GET-vs-POST `iTotalRecords:0` trap therefore never arose
  here. Recording this explicitly so the negative is not mistaken for an untried instrument.

### "I ran out of search"
**NO. I did not run out of search — I used zero of my 20 WebSearch calls.** The sweep converged
on first-party board surfaces. The one thing I would spend budget on next is bounded and named:
the **68 MB DDSB Special Education Plan 2026-2027** (downloaded, unmined) and the **Karis Durham
location page** (no sitemap, not found).

### Tool-call count and duration
**≈48 tool calls** (≈45 Bash, 1 Read, 2 file writes), **0 WebSearch**, **0 sub-agents**.
Roughly one session's continuous run. Output files were written before any candidate work began
and re-saved four times, per the brief's unconditional early-write rule.
