# Durham — `05_news` HUNT RECORD

Agent: **Opus** (parent finder for modality `05_news`). Ran 2026-08-21, roughly 1h45m of
wall-clock. Area: Durham Region, Ontario (8 lower-tier municipalities).

**I did NOT run out of search.** WebSearch used by me: **3**. Everything else was direct URL
probing, sitemap enumeration, the eSCRIBE POST endpoint, the WordPress REST API driven from
inside a browser, and `pypdf`. Sub-agent search spend is recorded in its own hunt file.

**Approximate tool-call count (me): ~40.** ~24 `Bash`/`curl`/python invocations (most batching
several URLs), 6 browser calls, 3 WebSearch, ~7 file writes/greps.

---

## Sub-agents — DECLARED

**Sub-agent 1 — `05_news_sub_lowertier`. Model: OPUS, named explicitly on the spawn.**
Asked: sweep the eight lower-tier councils (Ajax, Brock, Clarington, Oshawa, Pickering, Scugog,
Uxbridge, Whitby) via eSCRIBE for accessibility-advisory-committee business, recreation
fee-assistance changes, snow-programme changes and fees, property-tax relief by-laws (including
**Brock's deliberately unpublished seniors-rebate amount** and **Pickering's unpublished
recreation subsidy rate**), community-grant recipient lists, and anything ending/merging/
renaming/launching. Given: my verified host list, my verified POST recipe, the measured index
behaviour (quoted phrases return 0; multi-word is OR-matched and meaningless; no stemming), the
two owner rulings, a **10 web-search cap**, and the de-duplication instruction. Its output files
sit beside this one. **Its result is recorded in its own files on disk and in my final report.**

**Sub-agent 2 — `05_news_sub_press` (local news + the Assisted Transportation thread).
NOT SPAWNED — blocked twice by the harness's concurrent-subagent limit** (the agent tree was
saturated by sibling modality finders). **I ran that leg myself instead**, which is why the
Assisted Transportation question, the DRT news feed and the local-paper sweep are in my own
findings file rather than a sub-agent's. **Declared here so a reader does not go looking for
`05_news_sub_press.md` — it does not exist.**

---

## ⚠ A TOOLING DEFECT I HIT, AND THE NEXT AGENT SHOULD KNOW

**A sibling agent OVERWROTE my helper script inside the shared session scratchpad, mid-sweep.**
I wrote `…/scratchpad/news05/esc.py` (verified working, returned `wheelchair → 31`). Minutes
later the same path contained a *different* agent's version of an eSCRIBE client with a
different function signature, and my calls silently produced **empty output with exit code 0** —
not an error, just nothing. The session scratchpad root is **shared between sibling agents**,
and `news05` was not a distinctive enough name.
**Fix applied:** everything of mine moved to `…/scratchpad/AGENT05NEWS_parent/p05esc.py`,
`p05fetch.py`. **The brief's "namespace every helper file per agent" rule is not paranoia — it
fired in this sweep, and its failure mode is a silent empty result, not a crash.**

---

## Sources and queries — INCLUDING the empty ones

### eSCRIBE (zero WebSearch cost)
**Host discovery — probed 12 candidate slugs, all with `curl --compressed`:**
| host | result |
|---|---|
| `pub-durhamregion` | **200** ✅ (the Region) |
| `pub-whitby` · `pub-oshawa` · `pub-pickering` · `pub-clarington` · `pub-scugog` · `pub-uxbridge` · `pub-townshipofbrock` | **200** ✅ (seven lower-tier) |
| `pub-durham` · `pub-ajax` · `pub-brock` · `pub-durhamregiontransit` | **HTTP 000 — do not resolve** |
⚠ **`pub-ajax` does not exist. Ajax runs some other agenda system** — handed to sub-agent 1.
⚠ Brock's slug is **`townshipofbrock`**, not `brock`. Guessing the obvious slug produces a
false absence for two of the eight.

**The POST endpoint — I had to rediscover its parameter set, and the discovery method is worth
recording.** `POST /GetSearchData.asmx/GetSearchMeetingData` rejects an incomplete form with
**HTTP 500 and a plain-text body naming the single missing parameter** (`Missing parameter:
filterbyMeetingTypeIds.`). Looping — post, read the named parameter, append it, repeat —
converged in **two iterations**. The full required set:
`searchText · filterbyMeetingTypeIds · filterbyMeetingTypeNames · filterByDate ·
filterByMeetingDocumentTypes · filterByExtensions · filterByLanguage · includeConflicts ·
includeComments · iDisplayStart · iDisplayLength · sEcho`.
⚠ **`filterbyMeetingTypeNames` is NOT in the recipe recorded by `03_cmsm_sub_ow_hunt.md`** —
that recipe 500s today. The 500 is *self-documenting*; treat it as a prompt, not a failure.

**Single-token totals I measured on `pub-durhamregion`** (single-token only — multi-word is
OR-matched and meaningless):
`transportation` 471 · `grant` 411 · `accessibility` 318 · `inclusion` 291 · `abilities` 265 ·
`disability` 168 · `subsidy` 139 · `allocations` 123 · `snow` 86 · `recipients` 66 ·
`caregiver` 60 · `Grandview` 57 · `rebate` 40 · `Sunflower` 34 · `dementia` 32 · `autism` 30 ·
`respite` 28 · `Canopy` 22 · `sensory` 19 · `Alzheimer` 12 · `Precious` 9 · `Epilepsy` 3 ·
`Passport` 3 · `Kinark` 2 · **`windrow` 2**.
**`wheelchair` returned 31, exactly matching `03_cmsm_sub_ow`'s independent measurement** — the
endpoint is stable and my recipe is equivalent to theirs.

**⚠ A LIMIT OF THIS ENDPOINT THAT BOUNDS EVERY ABSENCE DRAWN FROM IT.** Hits are returned at
**document level** — the row for `windrow` is *"Works Committee | March 06, 2024 | Merged Agenda
Package - WC_Mar06_2024.pdf"*. **The search tells you WHICH MEETING PACKAGE contains the term,
not what it says about it.** Reading the substance means fetching a multi-megabyte merged
agenda PDF per hit. I judged that a poor trade against the DRT news feed, which publishes the
same committee's decisions in prose. **So: I did NOT read the Region's agenda packages, and I
assert no absence from the token counts above.** They are a map, not a finding.

**Region meeting types enumerated** (from `<option>` elements on `?Year=2026`): Committee of the
Whole · Community Growth and Economic Development · Council Information Package · Council
Information Package (CIP) · Durham Nuclear Health · Durham Region Transit Commission · Finance
and Administration · Health and Social Services · Planning and Economic Development · Regional
Council · Special Meeting of Committee of the Whole · Special Meeting of DRT Commission ·
Special Meeting of Regional Council · Special Meeting of Works · **Test** · Transit Executive
Committee · Works.
**→ VERIFIED ABSENCE, at the grain of this portal only: there is NO Accessibility Advisory
Committee among the Region's eSCRIBE meeting types.** Grain: the *Region's own eSCRIBE meeting-
type list*, method: enumerating the portal's own filter options. ⚠ **This does NOT mean Durham
has no accessibility committee** — durham.ca's news feed carries *"Apply to join Durham Region's
Accessibility Advisory Committee"* and *"Durham Region announces recipients of the 2026
Accessibility Awards"*. **It means its agendas are not in eSCRIBE, and the next agent should
look elsewhere for them.** I did not find where.

**`03_cmsm_sub_ow` had already enumerated Health and Social Services in full** (30 meetings,
Dec 2022 → Jun 2026, 147 attachments, 180 agenda items). **I deliberately did not repeat it.**

### durham.ca (Umbraco — ships collapsed accordion content in the served HTML)
- `https://www.durham.ca/sitemap.xml` — **200, 2,409 `<loc>` entries**, enumerated to a file and
  grepped. **This is how the Para Sport fund was found** — no site search, no WebSearch.
  ⚠ The Cludo site search on durham.ca is a **JS shell that manufactures false absences**
  (measured previously: six unrelated queries returned byte-identical bodies). **I did not use
  it and no absence here rests on it.**
- News posts read in full (all **HTTP 200 with real prose bodies**, `curl --compressed`):
  - `…/news/posts/durham-region-officially-launches-funds-to-grow-para-sport-and-recreation-opportunities/` (10 Sep 2024)
  - `…/news/posts/durham-region-announces-first-recipients-of-para-sport-grant/` (4 Dec 2024)
  - `…/news/posts/new-funding-expands-parasport-opportunities-in-durham-region/` (19 Nov 2025)
  - `…/news/posts/wheelchair-basketball-canada-national-championships-deliver-25-500-legacy-boost-for-parasport/` (8 Dec 2025)
  - `…/news/posts/we-want-your-input-use-of-accessible-taxi-survey/` (10 Sep 2024)
  - `…/news/posts/whitby-shelter-to-expand-into-supportive-transitional-housing/` (2 Feb 2026)
- **`whitby-shelter-to-expand-into-supportive-transitional-housing` — READ, then DISCARDED as a
  duplicate.** It is 1635 Dundas Street East Phase 2 ($53M federal+Region, **104 supportive and
  transitional beds**), which `03_cmsm` already carries *including* its own self-correction
  ("104 BEDS, not 70 units"). **My independent read CONFIRMS 104 beds.** Recorded as
  corroboration, not as a find.
- **Accessible-taxi survey (10 Sep 2024) — read, NOT a programme.** Survey closed 31 Oct 2024.
  One durable fact extracted: "Your local **Accessibility Co-ordinators — from the Region and
  the eight area municipalities** — have been working together", i.e. **all eight municipalities
  have an Accessibility Co-ordinator**. Routing knowledge. Contact `accessibility@durham.ca`.
- Sitemap grep also surfaced, **NOT pursued** (out of scope / other modalities' ground):
  measles investigations, battery recycling, phragmites, Vision Zero, economic development,
  DEI strategy, Together Against Hate, homelessness winter-warming, street outreach.

### Durham Region Transit
- `https://www.durhamregiontransit.com/sitemap.xml` — **200, 193 URLs**, of which **131 are
  `/news/posts/`**. ⭐ **This feed is the single most productive source in my modality** and it
  cost zero search budget. DRT publishes a prose summary of **every** Transit Executive
  Committee meeting ("Highlights from the … Transit Executive Committee meeting"), 2021→2026 —
  which is the committee layer, already digested.
- Posts read in full (all **200, real bodies**): the Jan-2026 Pickering City Centre permanent
  closure · the May-2026 TEC highlights (Accessibility Plan 2026–2030, Bill 98 Schedule 4, PICs,
  Safe Driver Awards) · the Apr-2022 ACCESS-Pass-to-PRESTO post · the Feb-2023 TEC post (TAP made
  permanent, Abilities Centre Pathways) · the May-2021 Inclusive Community Grant post.
- **Labour items found and EXCLUDED per the owner ruling** (permanence, not severity):
  `tentative-agreement-reached-with-durham-region-transit-and-unifor`,
  `customers-are-advised-of-possible-disruption-to-transit-services`,
  `drt-to-resume-regular-scheduled-service-on-saturday-august-26`.
- **Not pursued** (transient, and correctly so for a persistent-state Layer 1): ~20 detour and
  stop-closure notices, fare-increase notices already carried by Phase A (rates effective
  1 Jul 2026), electric-bus and BRT construction items.

### Community Care Durham — the blocked host, and how I got round it
- `curl --compressed` on `www.communitycaredurham.on.ca` root, `/sitemap.xml` and
  `/wp-sitemap.xml`, with and without `www`: **HTTP 403 on every one** (~2,115-byte bodies).
- **`https://r.jina.ai/https://www.communitycaredurham.on.ca/` also returned 403.**
  Per the brief, two independent proxies failing at the origin ⇒ **the host blocks datacentre
  egress**; this is bot-blocking, **not** a dead site.
- **Wayback CDX** (`web.archive.org/cdx/search/cdx?url=communitycaredurham.on.ca…`) — the root
  is captured through 2025 (200s). My `filter=original:.*[Tt]ransport.*` query returned
  **nothing**, which I read as *my filter syntax failing*, **not** as evidence the transportation
  pages were never archived. Recorded as an empty result, not an absence.
- ✅ **SOLVED WITH A REAL BROWSER.** `/services/transportation/` loaded fully. Then **one JS
  expression over the DOM** (`[...document.querySelectorAll('a')].map(a=>a.href)`) produced the
  two fact-sheet PDF paths — **and those `wp-content/uploads/…` paths then served happily to
  plain `curl` (HTTP 200, real PDFs, `file`-verified, extracted with `pypdf`).**
  ⭐ **GENERALISABLE FINDING: this WAF filters PAGE ROUTES, not the uploads directory.** Get the
  href from a browser, fetch the file from the shell. Cheap, and it beat both proxies.
- ⭐ **WordPress REST worked from inside the browser and NOT from the shell** — exactly the
  "a WAF that 403s the shell filters on client fingerprint, not path" prediction.
  `/wp-json/wp/v2/pages?per_page=100` → 200, **2 pages of results**.
  `/wp-json/wp/v2/media?media_type=application` → **15 pages, 1,417 PDFs**, of which **39 are
  fact sheets**. This is a whole document layer that the site's navigation does not expose.
- ⚠ **`ccdurham.flywheelsites.com` appears in the live site's own DOM** — a Flywheel **staging
  host leaking into production links**. Per the brief, staging hosts are archives, never
  sources. **Do not store a `flywheelsites.com` URL.**

### Local newspapers — the outlet map, measured
- ⛔ **`durhamregion.com` (Metroland — Oshawa/Whitby/Clarington This Week, Ajax-Pickering News
  Advertiser, Uxbridge Times-Journal, Port Perry Star) IS NOT REACHABLE BY THIS AGENT.**
  WebSearch with `allowed_domains:["durhamregion.com"]` returned a hard API error: *"The
  following domains are not accessible to our user agent."* **This is the single largest recall
  loss in my sweep and I am stating it rather than absorbing it** — durhamregion.com is the
  dominant local-news outlet for all eight municipalities, and **every absence I might have
  drawn from "no news found" is weakened accordingly.** A browser could reach it; I did not
  spend the budget.
- **Live and usable** (probed directly): **`thecosmos.ca`** — The Uxbridge Cosmos, **200**,
  weekly (Thursdays), "10,000 copies delivered to almost every residence and business by Canada
  Post"; **`sitemap.xml` 200, 1,175 URLs** — enumerated and grepped, which produced the School
  Bus Café find at zero further cost. **`thestandardnewspaper.ca`** — 200 (its `/sitemap.xml`
  301s; not followed). **`focusonscugog.com`** — 200 (`/sitemap.xml` **404**).
- **Guessed domains that do not resolve: `scugogstandard.ca`, `thebrockcitizen.ca`,
  `beavertonexpress.ca` (HTTP 000).** ⚠ **These are absences of the GUESSED DOMAIN, not of the
  paper.** Do not record the Brock Citizen or Beaverton Express as defunct on this evidence.

### WebSearch — all 3, with what they returned
1. `durhamregion.com … Durham Region Ontario` with `allowed_domains` → **hard API error**, see
   above. (Counted; returned nothing.)
2. `Durham Region Ontario 2026 disability services program closed or launched Oshawa Whitby
   Ajax announcement` → **no 2026 launch/closure surfaced.** Returned mostly ODSP office
   records. ⚠ **Thin, and I am NOT reading it as "nothing changed"** — this is exactly the
   failure mode my task warned about, and with durhamregion.com unreachable the query had no
   good corpus to hit. Its one useful by-product was surfacing `informdurham.com`.
3. `"Uxbridge Cosmos" OR "Port Perry Star" OR "Uxbridge Times-Journal" Ontario newspaper closed
   ceased publishing` → established **the Uxbridge Cosmos is still publishing**; did not settle
   the Times-Journal or a "Port Perry Star".
**"Ontario" was appended to every search.** No search was run on a bare municipality name.

### `informdurham.com` — followed, and it turned out to be ALREADY CARRIED
`https://www.informdurham.com/` — **200, real body.** It serves a transition notice: *"United
Way Durham Region announces transition from Information Durham to durham.211central.ca."*
Information Durham is *"A Program of United Way Durham Region"*, **345 Simcoe St S, Oshawa, ON
L1H 4J2**, 905-434-4636 / 905-436-7377 / toll-free 1-866-463-6910,
`informationdurham@unitedwaydr.com`. Also names `volunteerdurham.net`.
**De-duplicated OUT:** `grep -il` shows United Way Durham / Information Durham / volunteerdurham
are all already in `02_211index_hunt.md`, `02_211index.md` and `04_provlocal_sub1.md`, and
`02_211index.md` §F3 records that it **already settled Phase A's open question #13** on Durham's
211 operator. **Reported as corroboration only, not as a candidate.** It does independently
explain the decommissioned `durham.cioc.ca` shell that `02_211index` measured.
⚠ **I read only `informdurham.com`'s own announcement page. I did NOT enumerate
`durham.211central.ca` or any other 211-family host** — the owner's 2026-08-21 decision stands.

---

## De-duplication method
Before writing anything I enumerated **every `### ` heading across all 24 pre-existing files** in
`findings/` (one `grep -h '^### ' *.md | sort -u`), then grepped per candidate name with
`grep -il '<name>' *.md`, and grepped the repo with
`grep -i '<org>' data/local_resources.csv data/programs.csv`.
Results that changed what I wrote:
- **Durham Community Foundation / Para Sport fund** — **0 hits in `data/`**, and no hits in the
  24 pre-existing findings files. **BUT a concurrently-running sibling (`06_snowball`) reached
  the same fund from the opposite direction while I was working**, walking back from Precious
  Minds' own "Durham Community Foundation-Para Recreation Grant" credit. **Declared, not hidden.**
  My contribution is the layer they did not have: **the Region's four dated news releases, BOTH
  full recipient lists (2024 and 2025), the $3,000 per-organisation cap, the "close to $23,000
  granted" exhaustion figure, and the $25,500 Wheelchair Basketball Canada top-up.**
- **"Pickering City Centre", "Inclusive Community Grant", "Bill 98", "Fare Alignment and
  Seamless Transit Act"** — **zero hits across all pre-existing findings files. Genuinely new.**
- **"Pathways"** — hits in `02_211index.md` and `04_provlocal.md` **for other bodies**, so I
  flagged a **name collision** rather than claiming it as new.
- **`grep -i 'Community Care Durham' data/…` → 0 hits**; the organisation is already reported by
  `02_211index.md` (14 records), so I reported only the **operational layer**, which is new.
- **1635 Dundas Phase 2** — already carried with a self-correction; I recorded my read as
  corroboration and claimed nothing.

## Timestamping negative repo claims
`git log --oneline -1 -- data/local_resources.csv` → `268670f` (a Simcoe home-care commit).
Every "0 hits in `data/`" above is as of that commit, checked on **2026-08-21**.

---

## VERIFIED ABSENCES (each with grain, method and source)
1. **No Accessibility Advisory Committee among the Region's eSCRIBE meeting types.**
   Grain: `pub-durhamregion.escribemeetings.com` only. Method: enumerated the portal's own
   `<option>` filter list on `?Year=2026`. ⚠ **Not an absence of the committee** — durham.ca
   news proves it exists. An absence of its agendas *in that portal*.
2. **`pub-ajax` and `pub-brock` eSCRIBE portals do not exist.** Grain: the `pub-<slug>`
   host pattern. Method: direct HTTPS probe, HTTP 000. ⚠ Brock **is** on eSCRIBE under
   `pub-townshipofbrock`; Ajax's agenda system was not identified by me.
3. **`scugogstandard.ca`, `thebrockcitizen.ca`, `beavertonexpress.ca` do not resolve.**
   Grain: **those exact guessed domains**, nothing more. Method: HTTPS probe, HTTP 000.

## NOT verified absences — stated so nobody promotes them
- "No 2026 Durham disability-programme launch or closure in the news" — **NOT ASSERTED.** One
  thin general search, with the dominant local outlet unreachable.
- The Legacy Fund's recipients — the Region has published no list; **that is unpublished, not
  absent.**
- CCD Assisted Transportation intake capacity — see the findings file; the programme is live,
  but **whether a waitlist sits behind the eligibility assessment is unsettled.**

## WHAT I COULD NOT SETTLE
1. **Where Durham's Accessibility Advisory Committee publishes its agendas and minutes.**
2. **Whether a capacity waitlist still sits behind CCD's Assisted Transportation intake** — the
   programme is demonstrably live; no artifact states the queue. One phone call to
   1-888-255-6680 would close it.
3. **The "Pathways" name collision** at Abilities Centre — needs a first-party read of
   `abilitiescentre.com`, which I did not reach.
4. **durhamregion.com's entire corpus** — unreachable by this agent's user agent.
5. **The nine Inclusive Community Grant transit kiosk locations** — not named in the release.
6. **Whether the Oshawa Centre Guest Services TAP counter is affected by the same mall trend**
   that closed Pickering's — flagged as a refresh trigger, asserted as nothing.

---

## ADDENDUM — sources read after the first save of this file

### durham.ca news posts (all `curl --compressed`, all **HTTP 200 with real prose bodies**)
- `…/news/posts/durham-region-announces-recipients-of-the-2026-accessibility-awards/` — **13 Aug
  2026**, the freshest artifact in the sweep. ⭐ Produced the eight-name per-municipality index.
  **It also settles the framing of my eSCRIBE absence**: the Region's Accessibility Advisory
  Committee is active — its agendas simply are not in eSCRIBE.
- `…/news/posts/region-of-durham-provides-funding-to-non-profit-organizations-that-prevent-or-reduce-poverty/` — 10 Jul 2024. Thriving Communities Fund, ~$500,000, 12 named recipients.
- `…/news/posts/building-a-stronger-durham-thriving-communities-fund-now-open-to-non-profits/` —
  19 Feb 2026. Max **$50,000** per application; **2026 round closed 26 March 2026 at noon**;
  Sustainable Food Security Fund **launched 4 May 2026**. Landing page `durham.ca/CSIP`
  (**named in the release; NOT loaded by me**).
- `…/news/posts/barriers-to-accessing-services-for-people-with-disabilities/` — **read and
  discarded.** A **CityStudio Durham** student project write-up from **15 September 2020**
  (Fall 2020). It poses the questions and says the work "resulted in numerous suggestions" but
  **publishes no findings, no service names and no link to a report.** ⚠ Recorded so the next
  agent does not spend a call on a promising-looking title. **Not currency evidence for
  anything.**

### Community Care Durham, via WordPress REST driven from inside a browser
- `/wp-json/wp/v2/posts?per_page=40&orderby=date` → **200.** Live post feed **through 4 August
  2026**. **No closure, merger, dissolution or rename anywhere in it.** Notable dated items:
  21 May 2026 "Community Care Durham Updates Accessibility Plan (2026–2029)"; 29 May 2026
  "Iain's Art Centre Opens"; 18 Jun 2026 "ADP provides a lifeline for daughter and mother";
  3 Jun 2026 "…CCD's Day Program"; 4 Aug 2026 fundraising walk.
- ⚠ **TRAP HIT — `wp-json` returned RAW SHORTCODES.** Fetching the Iain's Art Centre post via
  `/wp-json/wp/v2/posts?search=…&_fields=content` returned a `content.rendered` full of
  `[vc_row type='in_container' …]` Visual Composer shortcodes with **no article text**. This is
  the brief's fourth blocked-200 variant, met exactly. **Fix: navigate to the page and read the
  rendered DOM.** ⚠ **And a second-order trap:** the first `get_page_text` after navigating
  returned the **PREVIOUSLY loaded page's** text with the old title and URL — a stale read that
  looked like a successful one. **A second call returned the correct page.** Do not trust the
  first extraction immediately after a navigation.
- `/services/` read in a browser (**LOADED-OK**) — CCD's full service menu, transcribed in the
  findings file.
- ⚠ **A sibling agent's navigation stole my browser tab mid-task** (I had reused an existing tab
  rather than creating my own; it was carrying another area's work and got navigated to
  `wrfn.info` under me, killing a JS evaluation with *"Inspected target navigated or closed"*).
  **Create your own tab with `tabs_create_mcp` — do not reuse a tab you did not open.** Mine was
  closed at the end; the three tabs belonging to other agents were left alone.

### thecosmos.ca (The Uxbridge Cosmos)
- `/sitemap.xml` → **200, 1,175 URLs**, enumerated and grepped for
  `disab|accessib|autis|respite|senior|caregiv|inclusi|special-need|wheelchair|dementia|
  mental-health|precious|windreach|community-care`. **14 hits**, most about the seniors' centre.
- The one on-modality hit read in full: `…/articles-this-week/school-bus-caf-drives-to-support-special-needs-adults-in-uxbridge` (**200, 3,362 chars**). ⚠ **Its byline carries no year and
  the internal date arithmetic points to 2024, not 2026** — recorded as a LOW-confidence lead
  with the reasoning shown, not as a live programme.
- Also present but not pursued: `…/community-care-durham-seeks-volunteers-for-community-food-box-program` (a volunteer call, not a benefit).

### Additional de-duplication greps run
`Progressive Life Centre` · `Autism Home Base` · `Beyond 18` · `Snooze Room` · `Port Cheese` ·
`Lucy Maud Montgomery Society` · `Durham KidsKare` · `Thriving Communities` · `CSIP` ·
`Blue Door` · `Feed the Need` · `Bowmanville Older Adults` · `Girls Inc` ·
`Durham Workforce Authority` · `Redemption House` · `AIDS Committee of Durham` ·
`United Way Durham` · `Information Durham` · `volunteerdurham` · `Pathways` · `Access Pass` ·
`Guest Services` · `Pickering City Centre` · `Inclusive Community Grant` · `Sport Durham` ·
`Golf Canada` · `J. Clarke Richardson` · `Fitness Zone` · `Lacrossing` · `Pickleplex`.
⚠ **`Progressive Life Centre` returned 1 hit in `data/local_resources.csv`** — flagged in the
findings as a possible duplicate-provider risk, **not** asserted as one. I did not open the row.

### Final WebSearch tally
**3 searches, all with "Ontario" appended. I did NOT run out of search.**
The binding recall loss is not the budget — it is that **`durhamregion.com` is unreachable by
this agent's user agent**, which removes the dominant local-news corpus for all eight
municipalities from a modality whose entire job is dated local news. **Stated, not absorbed.**

### grandviewkids.ca (WordPress REST, zero WebSearch cost)
- `https://grandviewkids.ca/wp-json/wp/v2/posts?per_page=25&orderby=date&order=desc` — **200**,
  25 posts, feed live **through 31 July 2026**. **This is how the GAP Clinic was found.**
- `…/wp-json/wp/v2/posts?search=anesthesia&_fields=…,content` — **200 with REAL prose in
  `content.rendered`** (unlike Community Care Durham's, which returned Visual Composer
  shortcodes — **the same endpoint behaves differently per site's page builder; test, don't
  assume**).
- ⚠ **A DATE TRAP, met and avoided.** The 11 April 2025 announcement post
  (`…/grandview-kids-and-lakeridge-health-announce-groundbreaking-new-service-for-children-and-youth/`)
  has been **edited in place** and now opens "The Grandview Anesthesia Procedure (GAP) Clinic is
  now OPEN!" — while its post date still reads **2025-04-11**. Reading the date off that post
  would have dated the opening **thirteen months early**. The correct opening date, **6 May
  2026**, comes from the launch post's own words ("Starting on May 6"). **A WordPress post date
  is the date of first publication, not of the content you are reading.**
- **Not pursued:** the 15 June 2026 "Herman Kassinger Foundation Establishes $100,000 Endowment
  Fund at Grandview Kids" post — flagged in the findings file as a one-call follow-up, body not
  read. Also ~20 client-story and "Dates of Significance" posts (awareness-month content, no
  programme facts).

### Final source tally for this modality (mine, excluding the sub-agent's)
**8 first-party hosts** reached: `durham.ca` · `durhamregiontransit.com` ·
`pub-durhamregion.escribemeetings.com` (+ 7 lower-tier eSCRIBE hosts probed) ·
`communitycaredurham.on.ca` · `grandviewkids.ca` · `thecosmos.ca` · `informdurham.com` ·
`web.archive.org`. **Three sitemaps enumerated** (2,409 + 193 + 1,175 URLs = **3,777 URLs**),
**two WordPress REST APIs driven**, **one ASP.NET web-service POST reverse-engineered from its
own 500 errors**, **two PDFs extracted with `pypdf`**, **3 WebSearches**.
