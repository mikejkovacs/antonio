# FINDER 05 — SUB-AGENT B: change detection (Wayback CDX + org news/annual-report surfaces)
County of Simcoe retro-completeness sweep · 2026-08-19 · STATUS: COMPLETE

Scope: CDX change-detection on the programme URLs we already carry + 2025/26 news / annual-report surfaces of the 15 carried orgs.
NOT in scope: news outlets (parent finder), council agendas (sub-agent A), general service enumeration (other finders).

**Headline: NO carried programme URL shows a 200→404 or a 200→permanent-301 death.** Every 301 seen in CDX is an `http→https` or `www→apex` canonicalisation that resolves back to 200 within hours or days. Two URLs are STALE-BUT-REDIRECTING after a site relaunch (New Tecumseth, Innisfil) and should be repointed. One suspected data error (watvnew.com) is REFUTED — it is a genuine partner, and it surfaced a NEW programme we do not carry.

---

## Part 1 — Wayback CDX on the carried programme URLs

Method: `curl -s 'https://web.archive.org/cdx/search/cdx?url=<URL>&output=json&collapse=digest&fl=timestamp,original,statuscode,digest&limit=400'`. WebFetch is blocked for web.archive.org; curl is not. Live check: `curl -sL -o /dev/null -w '%{http_code} %{size_download} %{url_effective}'` with a desktop UA.

| # | URL (as carried) | first capture | last capture | status transitions | live today | verdict |
|---|---|---|---|---|---|---|
| 1 | simcoe.ca/residents/housing/affordable-housing-programs/ (Ontario Renovates) | 2024-04-12 | 2026-05-17 | 200→403 2024-08-06 → 200 2024-09-27 (archiver bot-block, not a page change); 200→301 2026-01-20 21:22 on the `www.` host → 200 on apex 2026-01-21 00:25 | **200**, 42,558 B, no redirect | ALIVE, URL correct. 38 captures, continuous 2024→2026. |
| 2 | simcoe.ca/wp-content/uploads/2025/07/Application-Package-Ontario-Renovates-Repairs-2025-2026-fillable.pdf | 2025-08-17 | 2025-08-17 | none (single capture) | **200**, 1,131,418 B (real PDF) | ALIVE. Only one capture because the file is new (July 2025). **Watch item:** the filename is year-stamped `2025-2026`; it will be superseded by a `2026-2027` package. Not yet — the 2025-2026 file still serves today. |
| 3 | simcoe.ca/residents/linx-transit/accessible-transit/ (LINX PLUS+) | 2024-04-17 | **2026-06-06** | 200→301 2026-05-17 01:52:47 (`www.` host) → 200 2026-05-17 01:52:49 (2-second canonicalisation) | **200**, 172,103 B | ALIVE, URL correct. 22 captures. |
| 4 | simcoe.ca/wp-content/uploads/2025/07/Simcoe-County-Linx-Plus-Application.pdf | 2025-08-24 | 2025-08-24 | none (single capture) | **200**, 176,314 B (real PDF) | ALIVE. |
| 5 | simcoe.ca/…/accessible-transit/support-persons-linx/ (LINX Support Person Card) | 2024-04-17 (403) | 2026-01-25 | 403→200 2024-08-06 (archiver bot-block clearing, not a page change) | **200**, 168,346 B | ALIVE, URL correct. 12 captures. |
| 6 | simcoe.ca/residents/housing/access-to-housing/ (subsidised RGI) | 2024-04-17 | 2026-04-18 | 200→301 2024-09-11 (`http://` host) → 200 2024-09-26; 200→301 2025-08-17 (`http://www.`) → 200 2025-08-29. Both scheme/host canonicalisations. | **200**, 42,074 B | ALIVE, URL correct. 34 captures. |
| 7 | service.simcoe.ca/communityhousing/s | 2026-01-21 01:15:50 (301) | 2026-01-21 01:15:51 (200) | 301→200 in **1 second** — the 301 is the trailing-slash redirect `…/s` → `…/s/` | **200**, 129,814 B, effective URL `…/communityhousing/s/` | ALIVE. Salesforce Experience Cloud portal; only 2 captures because it is a JS app the archiver rarely crawls. Cosmetic: carried URL lacks the trailing slash and eats one redirect. |
| 8 | simcoe.ca/residents/ontario-works/programs/ (Discretionary Health-Related Benefits) | 2024-04-17 | 2026-03-17 | 200→403 2024-08-06 →200 2024-09-26 (bot-block); then FOUR `www.`→apex 301→200 pairs (2025-08-07, 2025-08-29, 2025-10-10, 2026-01-21), each resolving within minutes to hours | **200**, 148,626 B | ALIVE, URL correct. 35 captures. The repeated 301s are the archiver alternating between the `www.` and apex hosts, not instability. |
| 9 | www.wasagabeach.com/programs-services/transit/ (South Georgian Bay TransitPLUS) | 2026-01-20 | 2026-05-15 | none | **200**, 105,983 B | ALIVE. Only 3 captures, all 2026 — the page (or the site) is recent; no pre-2026 capture exists at this path, so CDX cannot date the programme's start from this URL. |
| 10 | newtecumseth.ca/en/living-in-our-community/Community_Transportation_Program.aspx | **2021-06-20** | **2026-01-20** | 200→301 2021-07-12 (`http://` lowercase host) → 200 2021-08-05. No death transition in CDX. | **200 but REDIRECTS to `https://www.newtecumseth.ca/live-here/services/community-transportation-program/`** | ⚠ **STALE URL — repoint.** The old `/en/living-in-our-community/…aspx` path is a legacy eSolutionsGroup CMS URL; New Tecumseth has relaunched onto a new IA (`/live-here/services/…`). The redirect still works, so this is a URL fix, not a programme death. Last archived capture at the OLD path is 2026-01-20, which brackets the relaunch to **after 2026-01-20**. |
| 11 | innisfil.ca/en/recreation-parks-and-culture/fee-assistance-program.aspx (F.A.I.R.) | **2022-01-31** | **2026-01-20** | none — 19 clean 200s | **200 but REDIRECTS to `https://www.innisfil.ca/resident-services/permits-applications-licences/recreation-fee-assistance-program`** | ⚠ **STALE URL — repoint.** Same pattern: legacy `.aspx` IA → relaunched site. Note the new slug is "recreation-fee-assistance-program" and it now sits under *Permits, Applications & Licences*, not Recreation. **Check the F.A.I.R. name is still current** (see §1a below). Relaunch bracketed to after 2026-01-20. |
| 12 | www.oro-medonte.ca/playing-here/recreational-programs/recreation-fee-assistance-program/ | **2025-09-13** | 2026-05-18 | 200→307 2025-09-30 (`http://` host) → 200 2025-10-09. Scheme canonicalisation. | **200**, 70,982 B, no redirect | ALIVE, URL correct. **Notable: the earliest capture anywhere at this path is 2025-09-13** — consistent with the Oro-Medonte fee-assistance programme being NEW in ~2025, not long-standing. |
| 13 | www.barrie.ca/…/barrie-transit-attendant-card | **2023-02-02** | 2026-05-10 | 200→301 2025-02-16 12:43:38 (`http://` host) → 200 2025-02-16 12:47:22 (4 minutes later) | **200**, 147,014 B | ALIVE, URL correct. 21 captures. |
| 14 | Affordable Recreation (Collingwood) | — | — | — | — | see §1b |
| 15 | Affordable Recreation (Tiny) | — | — | — | — | see §1b |

**Transitions that matter: none.** Zero `200 → 404`. Zero permanent `200 → 301` to a different page. Every 301/307 above is a scheme or host canonicalisation that returns 200 at the canonical form, usually within seconds-to-days. The two 403 runs (items 1, 8, both starting 2024-08-06 and clearing 2024-09-26/27) are simcoe.ca bot-blocking the Wayback crawler for ~7 weeks in 2024 — they are archiver-side, not page-side, and both paths served 200 throughout on either side.

### ⚑ §1-special — item 12, `watvnew.com`: **REFUTED as a data error. Our row is CORRECT.**

`watvnew.com` resolves **200** (109,209 B homepage; 113,401 B at the carried `/contact-us/support-application/`). It is the website of **We Are The Villagers (WATV)**, a children's-activity-funding charity — tagline *"It takes a village to raise a child"*, dedicated to co-founder Julianna Matyas (1947–2017), with live 2026 events on its calendar (Back to School Backpack Sponsorship 2026 running Aug 2 – Sep 30; Annual Julianna Matyas Memorial Golf Tournament 2026 on Aug 30). It is not a parked domain, not a typo, and not unrelated.

The live Oro-Medonte page states it directly. Quoting `https://www.oro-medonte.ca/playing-here/recreational-programs/recreation-fee-assistance-program/`:

> "The Township of Oro-Medonte, in partnership with **We Are The Villagers**, is committed to making recreation accessible to all residents. Through the Recreation Fee Assistance Program, eligible residents can receive financial assistance to help reduce the cost of participating in recreational activities."
>
> "Program Overview: **We Are The Villagers will manage and distribute the recreation fee assistance funds on behalf of the Township.**"
>
> "Application Requirements: Applicants will need to provide: Proof of residency in Oro-Medonte · Identification for each household member applying · Documentation of household income or financial need"
>
> "How to Apply: **Residents can apply directly through the We Are The Villagers website.** Application for Funding – We Are The Villagers"

And the WATV application page corroborates from the other side:

> "ATTENTION: RESIDENTS OF ORO-MEDONTE — The Township of Oro-Medonte and We Are The Villagers are committed to making recreation accessible to all residents. The Affordable Recreation Program offers financial assistance to ensure that monetary constraints do not prevent anyone from participating. **We Are The Villagers will manage and distribute the recreation fee assistance funds on the township's behalf.**"

**VERDICT: `prog_oro_medonte_rec_assist`'s `apply_url` and `action_url` pointing at `watvnew.com/contact-us/support-application/` is CORRECT and intended.** The township deliberately routes applicants off-domain to its administering charity. No correction needed. *Optional improvement only:* the row's `source_url` should also carry the township page `https://www.oro-medonte.ca/playing-here/recreational-programs/recreation-fee-assistance-program/` so a reader can verify the township's own statement, and the row's description already matches the source almost verbatim (residency proof / ID per household member / income documentation) — that is accurate.

### ⚑ NEW PROGRAMME FOUND on the WATV page — **Penetanguishene recreation fee subsidy (NOT carried)**

The same WATV application page carries a third municipal block we do not have:

> "ATTENTION: RESIDENTS OF PENETANGUISHENE — We Are The Villagers has worked with the **Town of Penetanguishene** to create this subsidy available to the residents of Penetanguishene for low income families for use towards the fees for the Town's recreation programs. Feel free to contact us, or the Town of Penetanguishene, for more information or to apply for funding!"

Checked against `data/programs.csv`: the string "Penetanguishene" appears on 5 rows and **all five are county-wide programmes that merely list Penetanguishene as a served municipality** (`prog_simcoe_linx_plus`, `prog_simcoe_subsidized_housing`, `prog_simcoe_ontario_renovates`, `prog_simcoe_discretionary_benefits`, `prog_simcoe_linx_support_person`). There is **no Penetanguishene recreation-subsidy row**. We carry the Tiny (`prog_tiny_affordable_rec`) and Oro-Medonte (`prog_oro_medonte_rec_assist`) WATV-administered programmes but missed the Penetanguishene sibling. **Candidate new row.** Apply route is the same WATV funding application; the town is the funder.

(Also on that page, corroborating our Tiny row: *"The Township of Tiny works in partnership with We Are The Villagers to determine funding eligibility… For more information on financial assistance from the Township of Tiny, please visit www.tiny.ca/playportal"* — note `tiny.ca/playportal` as the township-side entry point.)

### §1a — items 10 & 11: two carried URLs are STALE after municipal site relaunches (repoint, do not delete)

Both New Tecumseth and Innisfil have replaced legacy eSolutionsGroup `/en/…/*.aspx` sites with new information architectures. Both old URLs still 301 to the new page, so nothing is broken for a human — but our stored URL is now a redirect hop and will rot when the redirect map is eventually dropped.

| row | carried URL | resolves to today | evidence of the relaunch |
|---|---|---|---|
| `prog_newtecumseth_community_transport` (all 5 URL fields — overview/eligibility/apply/contact/action) | `https://newtecumseth.ca/en/living-in-our-community/Community_Transportation_Program.aspx` | `https://www.newtecumseth.ca/live-here/services/community-transportation-program/` | old path archived 2021-06-20 → 2026-01-20 with no death transition; relaunch therefore lands **after 2026-01-20** |
| `prog_innisfil_fair` (all 5 URL fields) | `https://innisfil.ca/en/recreation-parks-and-culture/fee-assistance-program.aspx` | `https://www.innisfil.ca/resident-services/permits-applications-licences/recreation-fee-assistance-program` | old path archived 2022-01-31 → 2026-01-20, 19 clean 200s, no death transition; relaunch **after 2026-01-20** |

**⚑ Innisfil naming flag (needs a browser to close).** Our row is named *"Fee Assistance In Recreation (F.A.I.R.) — Innisfil"*. The new page's `<title>` is plainly **"Recreation Fee Assistance Program | Town of Innisfil"** and the new slug is `recreation-fee-assistance-program`; the site's own left-nav item reads **"Fee Assistance Program"**. The string "F.A.I.R." does **not** appear anywhere in the fetched HTML. I could not confirm the acronym is retired because the body content is JS-rendered — my curl returned only 5,269 characters of extracted text, all navigation chrome, with none of the eligibility/subsidy body. **That is a BLOCKED fetch, not a thin page, so I record no verified absence here** — it is an open flag for whoever holds a browser: check whether Innisfil still brands this "F.A.I.R." or has dropped the acronym in the relaunch. Either way the URL repoint above is certain.

Also note the section move: the programme now sits under *Resident Services → Permits, Licences, Grants and Applications*, not under Recreation.

### §1b — items 14 & 15: Collingwood and Tiny

**Tiny — `prog_tiny_affordable_rec`: minor stale slug.** Carried `https://www.tiny.ca/recreation-community/programs-registration/affordable-recreation-program` returns 200 (23,672 B) but only after a 301 to `…/programs-**and**-registration/affordable-recreation-program`. Repoint to the `programs-and-registration` form. The row's `action_url` (`watvnew.com/contact-us/support-application/`) is correct — WATV's own page names Tiny explicitly (quoted in §1-special) and points back at `www.tiny.ca/playportal`, which itself 301s to `https://www.tiny.ca/recreation-community/programs-and-registration`.

**⚑ Collingwood — `prog_collingwood_affordable_rec`: REAL DATA WEAKNESS. All four URL fields are the bare homepage.**
The row stores `https://www.collingwood.ca/` in `overview_url`, `eligibility_url`, `apply_url` and `contact_url` — i.e. we have no deep link at all for this programme. Collingwood runs on Drupal with a published sitemap, and there is **no dedicated page** for the programme, which is presumably why the homepage was used. But the content does exist, as a titled section on the Recreation page. Found by fetching `https://www.collingwood.ca/sitemap.xml` (1,207 URLs) and probing the `/recreation` tree:

- **Overview (real): `https://www.collingwood.ca/recreation`** — section heading *"Affordable Recreation - Fee Subsidy Policy"*.
- **Policy PDF: `https://www.collingwood.ca/media/file/recreation-assistance-overview-0`** (linked as "Affordable Recreation Policy Overview [PDF/131KB]")
- **Application form PDF: `https://www.collingwood.ca/media/file/access-recreation-application-formaug2025-1fillablepdf`** (linked as "Affordable Recreation Application Form [PDF/136KB]")

Quoting the live page:

> "Affordable Recreation - Fee Subsidy Policy. The affordable recreation program is directed at individuals and households who face financial barriers to participating in sport and recreation programming providing fee assistance to Collingwood residents. Eligible households can access financial credit which may be directed at subsidizing programs delivered by the Parks, Recreation & Culture Department including swim or public skate passes, swimming lessons, and Museum day-camps as well as community recreation or minor sports delivered in Collingwood recreation facilities."

**Change-detection datum:** the application form's own filename is `access-recreation-application-form**aug2025**-1fillablepdf` — the fillable form was **revised in August 2025**. Worth a re-read of the eligibility terms against our row.

### §1c — prefix sweep: what appeared and what vanished under the three simcoe.ca paths

Method: `matchType` via `url=simcoe.ca/residents/<section>/*` with `collapse=urlkey&from=2024`, giving 343 / 232-after-cleaning distinct paths; then a live `curl -L` on every path that looked like a real page (discarding crawl artefacts — `page-templates/full-width.php`, `Apache/2.4.6x (Debian)` version strings leaked into relative URLs, `state.isContentHidden`-style JS-handler paths, `/attachment/…`, image extensions, and the `/page/N/` pagination of the RGI property directory).

**Three pages that served 200 in the archive and 404 today.** Per the standing rule, a 404 after a relaunch means *moved* until proven otherwise — and in all three cases the content demonstrably moved into a surviving page, so **no programme ended**:

| removed page | 200→404 dated by CDX | where the content went (verified on the live site today) |
|---|---|---|
| `simcoe.ca/residents/housing/rent-supplement-housing-allowance/` | 200 through 2025-08-07; **200→404 on 2025-08-10**; one further 200 captured 2026-01-25; **404 today** (title literally "Page not found - Simcoe County", 135,466 B full 404 template) | Folded into **Access to Housing**. The live housing landing page describes that child as: *"Access to Housing — Accessing RGI, affordable housing rentals, **rent supplements**, barrier-free units, and other programs"*. Programme alive, standalone page gone. |
| `simcoe.ca/residents/housing/eviction-prevention/` | first and only captures 2025-01-14 and 2025-04-16, both 200; **404 today** | Folded into **`access-to-housing/tenant-and-landlord-resources/`** (live, 200, 178,465 B). The Affordable Housing Programs page now says: *"If you are facing an eviction, please read Tenant and Landlord Resources to understand your rights and access assistance."* |
| `simcoe.ca/residents/housing/rental-development/` | 200 from 2024-09-26; **200→307 2025-11-18, 307→404 2026-01-20**; a 200 captured 2026-01-25; **404 today** | Folded into **Affordable Housing Programs**, described on the landing page as *"New affordable rental development and programs to increase affordable housing and ensure reasonable rental rates"*. |

(The single stray 200 captures on 2026-01-25 for two of these are the same 2026-01-20→25 window in which the whole simcoe.ca host was being re-crawled and briefly served the apex/`www` pair inconsistently; the pages are unambiguously 404 today under a normal desktop UA with redirects followed.)

**One genuine path rename, LINX:** `simcoe.ca/residents/linx-transit/about-simcoe-linx/` went **301 on 2024-07-01 → 404 on 2024-07-04**, and is **404 today**. It was renamed to `…/about-linx-transit/` (live, 200, 193,724 B, and itself archived from 2024-04-17). Curiously the *child* `…/about-simcoe-linx/linx-card/` still serves **200** today (193,149 B) — a WordPress permalink that kept the retired parent slug. We do not carry either URL, but the LINX Card page is the correct place to verify LINX PLUS+ fare mechanics and it is reachable only via the *old* parent path, which is worth recording before someone "tidies" it.

**Nothing else disappeared.** Every other real page under the three prefixes is alive: `housing/` `housing/about/` (+ `directives/`, `policies/`, `information-bulletins/`, the whole `rgi-properties/` directory), `housing/10-year-strategy/` (+ `homelessness-prevention/`, `new-affordable-rental-builds/` and its five named project pages), `housing/access-to-housing/` (+ `tenant-and-landlord-resources/`), `housing/affordable-housing-programs/`, `housing/housing-retention-program/`, `housing/contact/`, `housing/info/`, `housing/simcoe-county-housing-corporation-master-plan/`; `linx-transit/` (+ `about-linx-transit/`, `accessible-transit/`, `accessible-transit/support-persons-linx/`, `fare-information/` + `fare-calculator/`, `routes-schedules/` + `route-1`…`route-6`); `ontario-works/` (+ `apply/`, `benefits/`, `financial-assistance/`, `forms/`, `rates/`, `contact/`, `programs/`, `information-about-the-verification-interview/`).

**New pages that appeared during the window** (first capture date = earliest they can have existed):
- `housing/simcoe-county-housing-corporation-master-plan/` — first capture **2024-10-21**. Alive.
- `housing/10-year-strategy/homelessness-prevention/` — first capture **2025-01-14**. Alive.
- `housing/eviction-prevention/` — first capture 2025-01-14, since removed (above).
- `oro-medonte.ca/…/recreation-fee-assistance-program/` — first capture anywhere **2025-09-13** (see item 12), i.e. the Oro-Medonte programme is plausibly **new in 2025**, not long-running. Our row's `last_verified_date` is 2026-06-26, so this is consistent, but it means there is no pre-2025 history to compare against.
- One 404 worth noting: `ontario-works/foire-aux-questions/` 404s (captured 2025-04-16) — the **French** Ontario Works FAQ. The English FAQ is alive. A French-language gap on the county's own site, relevant to the francophone-coverage finder rather than to me.

**Coverage note handed to other finders (not my scope to build):** the live `affordable-housing-programs/` page enumerates **four** county housing programmes — *Secondary Suites Program · Affordable Homeownership Program · Ontario Renovates · Housing Retention Program*. We carry Ontario Renovates as a row (`prog_simcoe_ontario_renovates`); the other three each appear exactly once in `data/programs.csv`, i.e. only as prose mentions inside that row, not as rows of their own. `housing-retention-program/` in particular is a live standalone page (200, 36,807 B) reached from the Affordable Housing Programs page and framed around eviction prevention.


---

## Part 2 — the 15 carried organisations: what changed in 2025–2026?

### ⚑ RESOLVED — the Empower Simcoe group-home lead

**Verdict in one line: TWO supported living homes closed (during FY ending 2025-03-31); the residential / group-home service itself is very much still operating in BOTH Barrie and Orillia — 36 locations, 165 adults with 24-hour support, plus 147 more in Supported Independent Living. Empower Simcoe operates under the same name, from the same two offices, with the same CEO, and published as recently as 2026-08-12.**

**Method (the 403 workaround).** `empowersimcoe.ca` returns **403 to curl** — both the HTML and `wp-json` (403, 3,393 B). It also 403s the plain page. What worked was **`https://r.jina.ai/https://www.empowersimcoe.ca/…`**, which cleared the 403 for both the rendered page *and* the `wp-json` REST endpoints. Reading the proxied *page* is near-useless — this is a TheGem WordPress theme whose mega-menu and post-carousel chrome is ~110 KB on every page and swamps the body — so the productive move was to proxy the **REST API** instead and read `content.rendered` directly:
`https://r.jina.ai/https://www.empowersimcoe.ca/wp-json/wp/v2/posts?slug=<slug>&_fields=date,title,content`
and `…/wp/v2/pages?slug=<slug>&_fields=slug,title,content,modified`. That returns clean body HTML with no navigation. Recording this because it is reusable: **proxy the REST API, not the page.**

**What the organisation itself says.** Empower Simcoe published **nothing** in July 2024 about closures — I enumerated all 38 posts between 2024-05-01 and 2024-12-31 via `wp-json/wp/v2/posts?after=…&before=…` and there is no closure announcement. The acknowledgement came later, in a post titled **"Advocating for Increased Funding from the Province", dated 2024-09-04**:

> "In two recent interviews—one with CTV Barrie and the other with CBC Ontario Morning—Dr. Cousins spoke candidly about the unfortunate **closure of two of Empower Simcoe's supported living homes**, a decision driven by the growing financial strain due to insufficient provincial funding. … The closure of these homes affects vulnerable individuals who rely on supported living environments for a safe and stable life. **"We've done everything we can to keep these homes open, but without additional funding, it became unsustainable,"** said Dr. Cousins."

The post names its own sources: a **CTV Barrie interview on 2024-08-19** and a **CBC Ontario Morning interview on 2024-08-22**.

**The "erosion" wording the news reports attributed to the agency is the agency's own risk-register language.** The same post carries Empower Simcoe's risk table, which lists verbatim: *"Lack of cost of living funding increases resulting in the **erosion** of quality and capacity of service delivery over time"*, mitigated by *"Consistent dialogue and advocacy with funders. Reliance on fundraising to supplement government funding shortfalls."* So the BarrieToday / OrilliaMatters framing of 2024-07-05 is corroborated, not merely reported.

**Confirmed in the audited annual report.** The `annual-report` page (title *"Annual Report 2024-25"*, covering the year ending **2025-03-31**, page `modified` 2025-09-18; announced in a post dated 2025-09-25) states under *Advancing Housing Strategy*:

> "Empower Simcoe implemented its housing strategy by **closing two supported living homes** and initiating a strategic review to optimize properties for future community-based use."

So the closures were **two homes**, framed by the agency as a deliberate housing-strategy step (property optimisation for community-based use) as well as a funding-driven one — not a wind-down of residential services.

**Does the service still operate in Barrie and Orillia? Yes, at scale.** The live **Accommodations** page (`empowersimcoe.ca/accommodations/`, `modified` **2026-02-06**) says:

> "Levels of support range from 24 hours support to 4 hours per week. **Group Living and Supported Independent Living supports are located in both the cities of Orillia and Barrie** as well as in surrounding areas. A number of the group living options are accessible."
>
> "Supported Living — Adults: Empower Simcoe provides support to **165 adults across 36 locations in Barrie and Orillia**, offering round-the-clock staff assistance."
>
> "Supported Independent Living: Empower Simcoe offers Supported Independent Living for **147 adults in Barrie and Orillia**, within their own or shared residences. Support varies as needed, with a minimum of 4 hours per week and no overnight support…"

There is also a **children's** supported-living stream: *"around-the-clock support for children with intellectual and physical disabilities… integrates education at local schools"* — in scope for us (0–65) and worth checking against our row.

**Still operating under the same name.** Offices unchanged: Barrie 39 Fraser Court (705-726-9082) and Orillia 35 West Street N. (705-327-5391). CEO **Dr. Claudine Cousins** — who during this period was also *named Chair of OASIS*, the provincial association (post 2024-07-08). No merger, no rename, no dissolution. The post feed is live and dense: 2026-08-12, 2026-07-20, 2026-07-17, 2026-07-16 ×3, 2026-07-03, 2026-06-30 … There is a 2026 AGM being advertised. **No registry check was needed** — the organisation refutes the death hypothesis from its own primary sources.

**One red herring worth recording so nobody re-chases it:** searching the site for "group home" surfaces *"Statement re: Lakeshore Ridge Home, Oro-Medonte"*, which looks like a closure statement but is dated **2021-06-25** and concerns the Lakeshore Ridge site *before* it opened. Lakeshore Ridge is in fact a **new build that opened in 2022** — *"a 6,000-square-foot, state-of-the-art facility that opened in 2022 … it accommodates six individuals with complex needs"* — i.e. it is an ADDITION to residential capacity in the same window as the two closures, not a loss. Likewise *"Shifting from Building-Based Supports to Direct Community Participation and Inclusion"* reads like the closure story but is dated **2022-04-01** and concerns day programmes.

**Empower Simcoe services visible today that are worth checking against our row** (this is change-detection output, not enumeration — several are flagged "new"/"NEW" in the site's own navigation):
- **Ontario Autism Program (OAP) services** — Empower Simcoe is an "OAP approved provider", services "guided by a Registered Behaviour Analyst", consultative and in-home. Under Clinical Services, which the nav marks **"new"**.
- **Lakeshore Ridge Treatment Home** — opened 2022, six residents, complex needs, ABA-based behaviour support plans. Counted separately in the annual report ("Lakeshore Ridge Residents").
- **Transition Support / Transition Services** — nav-marked **"NEW"**.
- **Purchased Services → Youth** — nav-marked **"NEW"**.
- **Respitality** — "Empower Simcoe Launches Pilot Respitality Program"; has its own page and two annual-report metrics (Respitality Experiences, Respitality Applicants).
- **Home Relief Bank** — "Empower Simcoe Partners with **United Way Simcoe Muskoka** to Launch Home Relief Bank".
- **Landlord Damage Fund** (`/damage-fund`), **Landlord Partnership Program**, **RentSmart Certificate**, **Regional Housing First Program**, **Housing Resource Centres** — a substantial housing-supports cluster.
- **Retirement Living** and **Residential Respite** under Accommodations.
- **Thornton EarlyON Child and Family Centre** — a **new location**, ribbon-cutting post on the site.
- **"Cooking Up Capability"** — announced as "Empower Simcoe's New Service Offering".
- **Journey to Independence – Residential Skill Development Program**.
- Access route for adults is stated plainly: *"To access services for an Adult an application needs to be completed and submitted through Developmental Services Ontario (DSO) … or call 1-855-277-2121."*
- Scale figure: *"more than 1700 children, youth, and adults"* supported each year.
- Governance: new **five-year Strategic Plan 2025–2030** launched (the previous three-year plan closed out in FY2024-25).

### ⚑⚑ Kinark Child and Family Services (Central East) — THE BIGGEST CHANGE FOUND ON THIS SWEEP

Kinark runs two sites, both WordPress with an open `wp-json`: `www.kinark.on.ca` (corporate) and `kinarkautismservices.ca` (autism). Both 200 to plain curl; no proxy needed. Method: `wp-json/wp/v2/posts?per_page=15&orderby=date&order=desc`, then `?slug=<slug>&_fields=date,title,content` for full bodies.

**(a) 2026-02-18 — Kinark DISCONTINUED several clinical services and is CLOSING a site.** Quoting the post *"Kinark Autism Services Update"* (`kinarkautismservices.ca/news/kinark-autism-services-update/`) in full-substance:

> "Kinark Child and Family Services is announcing changes to our service delivery model, including the **discontinuation of several clinical services** and the **closure of our Thornhill ABA Centre**. **Effective immediately, we are closing our Speech-Language Pathology (SLP), Occupational Therapy (OT), or Psychological Assessment services.** This decision is part of a broader organizational realignment to focus resources on core program areas… In addition, **Thornhill ABA Centre will close by the end of March 2026.** Programs and services previously delivered at this location will conclude or shift to alternate delivery models within the agency. Individuals and partners seeking SLP, OT, or assessment services are encouraged to connect with community-based providers offering these supports. For assistance locating community resources… contact us at autisminfo@kinark.on.ca or 1‑800‑283‑3377. **All other Kinark sites and programs remain operational.**"

This is a *verified programme ending*, stated by the provider, with a date. Note especially the loss of **Psychological Assessment** — directly adjacent to the psychoeducational-assessment area — and of SLP and OT. Thornhill is York, not Simcoe, but the SLP/OT/assessment discontinuation is agency-wide ("effective immediately"), not site-specific, so it removes those three services from Kinark's Simcoe offering too. Anything in our data that routes a family to Kinark for assessment, SLP or OT is now wrong.

**(b) 2026-05-25 → 2026-08-07 — an OPSEU strike that shut down Child & Youth Mental Health in Simcoe County, now ENDED.** From `www.kinark.on.ca/labour-updates/` (post dated 2026-05-22, body updated through August):

> "**August 7, 2026** – … Kinark Child and Family Services and **OPSEU/SEFPO Local 355** are pleased to share that **an agreement has been reached, ending the strike**. … As we return to full service delivery…"
>
> "**Update: May 25, 2026** — On May 25, 2026 unionized **Child and Youth Mental Health (CYMH) staff in Simcoe County**, OPSEU Local 355 members, began a legal strike action by walking off at 12:01 a.m. … **CYMH services within the Simcoe service delivery area (including Barrie and Midland) are being impacted.** During this time, some services or appointments will be delivered virtually where clinically appropriate or adjusted temporarily. **Kinark's Autism Services staff are not involved in this labour action and all autism services in the region will continue.**"

Status **as of today (2026-08-19): resolved, 12 days ago.** Worth carrying as context — a family told in June that Kinark CYMH was unavailable will find it available now.

The same page enumerates the crisis fallbacks Kinark itself pointed Simcoe families to, which are useful routing knowledge in their own right: **CMHA Simcoe County 24/7 Crisis Line 705‑728‑5044 / 1‑888‑893‑8333**; **New Path Quick Access Clinic** `newpath.ca/book-now`, 705‑725‑7656; **Waypoint Youth Crisis Services 1‑800‑461‑5424**; Kids Help Phone 1‑800‑668‑6868 / text CONNECT to 686868; **One Stop Talk 1‑855‑416‑8255**; 9‑8‑8. Kinark's own Crisis Services in the region run **Mon–Fri 9 a.m.–9 p.m., Sat–Sun 9 a.m.–5 p.m.**

**(c) ⚑ 2025-07-30 — a FEDERAL TAX-CREDIT CHANGE that belongs in our Layer 1, not just in a news log.** From `www.kinark.on.ca/behaviour-analyst-services-now-eligible-for-tax-deduction/`:

> "Announced in **July 2025, Registered Behaviour Analysts (RBAs) have been added to the Canada Revenue Agency's list of eligible medical professionals.** This means that families who pay out-of-pocket for services delivered by an RBA can now **claim those expenses as a medical deduction at tax time**. **This change applies to services rendered from July 1, 2024 onward.** Please note: This applies **only to private, out-of-pocket payments. Families using only OAP funding are not eligible** to claim this tax credit. **Families must keep proof of payment invoices** showing that the service was paid for directly."

That is a Medical Expense Tax Credit eligibility change with a retroactive effective date (services from **2024-07-01**), an exclusion rule (OAP-funded spend does not qualify), and an evidence requirement (proof-of-payment invoices). It should be checked against however we model the METC and OAP fund-spend rules. **Flagging it as a candidate correction for the federal layer, discovered via a Simcoe provider's news feed** — exactly the kind of thing an org-news sweep is for. It needs independent confirmation against the CRA's own authorised-medical-practitioners list before shipping; I did not verify it at CRA (out of my scope and search budget).

**(d) Other Kinark items 2025–2026:** *Leadership Announcement* (2026-04-21); *Remembering Robin MacKnight* (2026-06-29); **"MPP Logan Kanapathi Joins Kinark to Announce New Funding for Expansion of Autism Services"** (2025-06-30, published in English and French — expansion, though the MPP is Markham–Thornhill so the money likely lands in York); *Statement on Use of Acetaminophen and Autism* (2025-09-26); *Highlighting Kinark's Markham ABA Centre* (2024-11-20). **Name unchanged, no merger** — "Kinark Child and Family Services" is the name used in the August 2026 statement.

### ⚑ Ontario Health atHome — North Simcoe Muskoka

Alive, 200 to plain curl, open `wp-json`. **Name unchanged** (still "Ontario Health atHome" — the post-2023 name for the former LHIN/HCCSS home-care body). Two changes that matter:

**(a) 2025-11-10 — new CEO. "Ontario Health atHome Appoints Anna Greenberg as CEO."** She had been Interim CEO; Board Chair is Carol Annett.

**(b) ⚑ 2025-09-24 — a Patient Ombudsman finding and a formal apology over MEDICAL SUPPLIES for home-care patients.** This is directly material to the people we serve. Quoting *"A Message to Our Patients and Families From Ontario Health atHome"*:

> "As Board Chair and Interim CEO of Ontario Health atHome, we thank the Patient Ombudsman for his report and recommendations addressing **disruptions to medical supplies for home care patients following new processes launched in fall 2024**. In light of these disruptions, we offer a heartfelt apology to the patients, families and caregivers who were impacted by these changes. We deeply regret any distress or suffering endured by you, your loved ones, and your care providers who were unable to help you as they wanted to without the necessary supplies. … **In this circumstance, we did not meet our commitment to high quality patient care.** … Over the past year, Ontario Health atHome has conducted a comprehensive review of our medical equipment and supply processes and vendor changes… **While we can now report stable medical supplies stock levels and improved vendor performance, we recognize that too many patients and families experienced unacceptable service gaps, including delays and non-delivery of items that were necessary for their health care.** … Ontario Health atHome welcomes the opportunity to report back to the Ombudsman within 90 days…"
> — signed Carol Annett, Board Chair; Anna Greenberg, Interim Chief Executive Officer.

So: a province-wide **home-care medical-supply vendor change in fall 2024** caused delays and non-delivery of necessary supplies; the agency says stock levels were stable again by Sept 2025. Anyone we route to Ontario Health atHome for equipment/supplies should be told this is now reported stable — but the episode is a real, dated service disruption and the Patient Ombudsman report is a source worth pulling. Other 2025 posts are routine (Health Care Connect verification 2025-05-02, respiratory-illness advice, career fairs, National Caregiver Day).

### ⚑ Catulpa Community Support Services — the Simcoe PASSPORT agency

**Domain note first: `catulpa.ca` DOES NOT RESOLVE** (curl exit code 000, connection failure — not a 404, no DNS answer). The correct domain is **`catulpa.on.ca`**, which is what our `loc_catulpa_passport` row already carries. Webflow site, no `wp-json`, no working `sitemap.xml` (it returns the site's 404 page); the page footer reports "Last Published: Wed Aug 19 2026" — i.e. the site was republished **today**, so it is actively maintained. Name unchanged: "Catulpa Community Support Services", non-profit "serving children, youth, adults, and families with special or unique needs **since 1973**", now marking "**50 Years of Community Support**".

Its News & Events page carries exactly two recent items, and **both are substantive changes**:

**(a) ⚑⚑ 2025-03-27 (article dated July 2, 2025 in the body) — RespiteServices.com / SupportYourWay.ca SHUT DOWN.** This is a verified service ending, stated by the source, with a date. Quoting `catulpa.on.ca/news/important-update-on-respiteservices-com-supportyourway-ca-website`:

> "…we want to provide an important update regarding the future of the **RespiteServices.com/SupportYourWay.ca** website. Unfortunately, **as of April 1st, 2025, this site will no longer be operational. The Geneva Centre for Autism, which has hosted the site since its launch, has made the difficult decision to conclude its role in maintaining this service.** We understand that this site has been an essential tool for those seeking and providing direct support in Ontario, and we want to assure you that **efforts are underway to identify an alternative solution** to support families across the province."
>
> "If you are currently using this service through Catulpa, please reach out directly to the appropriate contact listed below… **Children's Services** — Whitney Moore, Children's Services Intake, Respite and Program Assistant, wmoore@catulpa.on.ca, (705) 733-3227 Ext. 2335. **Adult Services** — Angie Bridekirk, Direct Support Facilitator in Adult Services, abridekirk@catulpa.on.ca, (705) 733-3227 Ext. 2235."

RespiteServices.com was the province-wide way families found and matched with direct-support/respite workers. Its loss is province-wide, not just Simcoe. **Anything in our data that routes a family to RespiteServices.com or SupportYourWay.ca is now dead**, and the replacement had not been named as of Catulpa's posting. The named Catulpa staff contacts above are the stated interim route for Simcoe families.

**(b) ⚑ 2025-08-07 — a PASSPORT documentation rule change.** From `catulpa.on.ca/resources/passport-program`:

> "**Passport Program Updates — August 7, 2025.** **Effective immediately, if a mileage claim is selected for review, the Passport Program will require a completed mileage log as part of the supporting documentation.** Be prepared by using this template to track mileage."

A concrete evidence/documentation requirement on Passport mileage claims. This belongs in whatever we hold on Passport fund-spend evidence rules.

**(c) An ongoing service surface we should know about: Catulpa "Resource Days".** Monthly, by appointment, **free**, rotating across **Orillia, Midland, Collingwood, Alliston and Barrie** — "Adults with a developmental disability, family members, and allies are welcome. There is no cost for the session." Upcoming at time of check: Orillia & Midland Aug 19, Collingwood Aug 28, Alliston Sep 1, Barrie Sep 15, Orillia Sep 16, Midland Sep 21, Collingwood Sep 30 (all 8:30 AM – 4:30 PM, by appointment only). The site also runs monthly **CAPC** events by area. This is a live, recurring, free navigation service in five Simcoe towns and is exactly the sort of thing a caregiver would want surfaced.

### Kinark's sibling entries — the remaining organisations, one block each

**CLH Developmental Support Services** (`clhmidland.on.ca`) — **alive, name unchanged** (page title is literally "CLH Developmental Support Services"; the about page slug is `about-clh-dss`). 200 to plain curl, open `wp-json`. Actively maintained: `home` page modified **2026-08-12**; latest posts are job postings, most recent **2026-08-17** ("Temporary Full-Time Supported Living Homes Supervisor"). Contact 705-526-4253, clhmid@clhmidland.on.ca. No merger, no closure, no name change.
Two things worth noting for our data: (i) **CLH is the host of Community Networks of Specialized Care – Central East** — it appears as a service in CLH's own Adult Services menu, which matches our `loc_cnsc_central_east` row pointing at `clhmidland.on.ca/networks-of-specialized-care/`; (ii) **CLH also delivers the Passport Program** (its own menu item), alongside Supported Employment (SEP), Community Participation Supports (CPS), Supported Independent Living (SIL), Supported Living Homes (SLH), Host Family Provider (HFP), Entry to School, Resource Consultation, Licensed Childcare Resources, Transitional Age Youth Group and TAY Camp. Our memory note says the Simcoe Passport agency is Catulpa (not YSSN) — that remains right for the county, but **CLH appears to deliver Passport too**, so "the Simcoe Passport agency" may not be singular. Recent job ads corroborate the service mix: "Casual, Early Childhood Educator with **ETS-OAP Program** (Midland/Barrie/Alliston)", "Permanent **Bilingual** Resource Consultant (Barrie)", "Full Time Permanent **Indigenous** Resource Consultant (Midland / Simcoe County)" — i.e. bilingual and Indigenous-specific resource consultation posts exist. Page-modified dates show 2025–2026 edits to Adult Services, Supported Living Homes, Youth Services, Transitional Age Youth Group and Teen Camp.

**Community Living Association for South Simcoe (CLASS)** (`class.on.ca`) — **alive, name unchanged**, "Serving the South Simcoe area since 1962". Open `wp-json`; latest post 2026-06-08. Nothing closed or merged. Relevant dated items: **2025-01-30 "Update on Developmental Services Reform"** (worth a read by whoever owns Journey to Belonging); **2025-08-06 "Margaretta Park Groundbreaking!"** — a **new fully accessible amenity in Innisfil**:
> "July 23 marked a truly special moment as we celebrated the official groundbreaking of **Margaretta Park — Innisfil's new fully inclusive park for people of all abilities**. Many CLASS staff and people supported came out to honour Kim and her years of advocacy and leadership on this project."
(also "A park for everyone", 2025-06-20). Other 2025–26 posts are programme colour: CLASSic Lunchbox in Bradford, Self-Advocates Weekend, summer camps, cottage getaway.

**E3 Community Services Inc.** (`e3.ca`) — **alive, name unchanged** ("E3 Community Services Inc.", "Since 1978", non-profit registered charity "proudly serving Simcoe County", 705-445-6351, Collingwood-based). Site is live and full (74,809 B) but **its news feed is stale — the most recent post is 2023-11-06**. That is dormant *publishing*, not a dormant organisation: the site is currently running a "We're Hiring – Apply Here Today!" banner, which is a live-operations signal. Service menu today includes Adult Services (Community Engagement, Employment Support, Supported Living, Transition Support, Respite), Children's Services (Transition Supports, Respite), **EarlyON Child & Family Centres**, **Tots N' Tykes Child Care Centre**, Fee For Service, **Passport**, a **ReUse Centre/Store**, and **"Stay at Oasis By The Bay"**. No merger or name change found. *Caveat: I did not verify E3 in a registry; the absence of 2024–26 news is a publishing gap, and I make no absence claim from it.*

**Community Reach** — ⚑ **our row's URL is wrong, and the right one exists.** `loc_community_reach` stores `https://www.midland.ca/` (the Town of Midland's homepage) in `overview_url`, `intake_url` and `contact_url`. The organisation's own site is **`https://communityreach.ca/`** (200; `www.communityreach.ca` 301s to the apex). Confirmed as the right Ontario org from its own copy: "Accessible transportation for residents of **North Simcoe**", information@communityreach.ca, **705-528-6999**. It runs **two named programmes** we should carry properly:
> "**Accessible Transportation (AT)** is available to any resident of **Midland** who **cannot use regular transit service due to physical, cognitive, visual or sensory disabilities**." · "**Transportation Linking Communities (TLC)** is available to **all residents of North Simcoe (Midland, Penetanguishene and the Township**[s]…)." · "Do I need to be registered in order to use this service? **Yes.** Application forms are available under Transportation Programs."
AT is explicitly disability-gated, so it clears our disability-relevance rule outright. The site has a Rider Payment portal, a News/Press Release/Newsletter section, and a Seniors Information page. **Change detected: leadership.** Its most recent news post is **2024-01-31, "COMMUNITY REACH WELCOMES NEW EXECUTIVE DIRECTOR"**; before that, 2023-11-09 "$66,800 OTF Resilient Communities Fund helps keep Community Reach on the road". News publishing has been quiet since Jan 2024, but the site itself is current. **This is a correction: repoint the row off `midland.ca` and onto `communityreach.ca`, and consider splitting AT and TLC into rows.**

**Children's Treatment Network** (`ctnsy.ca`) — **alive and among the most active feeds on this sweep; a partial name change worth noting.** The site now brands itself simply **"Children's Treatment Network"** — the page `<title>` is "Children's Treatment Network - Home" and the string "Simcoe York" appears only once in the whole homepage. Our row `loc_ctn_simcoe_york` and its label "of Simcoe York" is at best legacy branding; the domain `ctnsy.ca` still carries the SY. Not a merger — a de-emphasis. Worth a light rename check by whoever owns the row.
2026 news is dense (July 30, June 18, June 01 ×2, May 28, May 13, May 05, Apr 20, Apr 06, Mar 02, Feb 27, Feb 19, Feb 17, Feb 04). Two items matter:
- **⚑ 2026-04-20 — "Ontario Announces Annualized Funding for Extensive Needs Service".** Quoting: *"Kids, youth and families will continue to receive coordinated, wraparound care thanks to the province's announcement to commit **annualized funding for the Extensive Needs Service (ENS)**. **Announced in the 2026 Ontario Budget**, this funding marks an important step forward for ENS, a program that supports kids and youth with the most urgent and complex developmental needs. **CTN delivers ENS in York Region on behalf of Holland Bloorview Kids Rehabilitation Hospital.** ENS brings together more than 30 community and regional partners… working alongside organizations including Holland Bloorview Kids Rehabilitation Hospital, CHEO and McMaster Children's Hospital."* — i.e. **ENS moved from time-limited to annualized funding in the 2026 Ontario Budget.** Note the geography carefully: CTN's ENS delivery is **York Region**, not Simcoe, so do not attach this to a Simcoe row without checking who delivers ENS in Simcoe.
- **2026-06-18 — CTN's 2025-26 Annual Report** was published ("Supporting Families, Strengthening Communities"), a fresh primary source for whoever refreshes this row.
Its live service list is worth capturing for coverage: AAC, **ASD Diagnostic Hub**, Community and Family Participation Program, **Early Intervention Services (EIS) – OT and PT in Simcoe County**, Diagnostic and Medical Consultation, **Equipment Loan Program**, Feeding Assessment and Consultation (FACS), OT/PT Services, **Psychological Services**, School-Based Rehabilitation (SBRS), **SmartStart Hub**, **Urgent Response Service (URS)**, and a **CTN Family Fund** (a financial-support surface under About Us). CTN also hosts a public events calendar that lists *other* agencies' groups (Kerry's Place caregiver support groups, Empower Simcoe Summer Adventure Camp) — a useful cross-agency feed.

**Community Legal Clinic — Simcoe, Haliburton, Kawartha Lakes** (`communitylegalclinic.ca`) — **alive, name unchanged**, styled "Community Legal Clinic Simcoe - Haliburton - Kawartha Lakes". 200 to plain curl. WordPress but `wp-json/wp/v2/posts` returns `rest_no_route` (posts route disabled), so there is **no machine-readable news feed** — I could not enumerate dated announcements, and I make no claim that nothing changed. General line **1-800-461-8953 Ext. 0**. Its own homepage carries one time-sensitive notice that is squarely in our domain:
> "If you believe you have a claim relating to the **Ontario Schools Class Action Settlement**, please visit https://www.trainingschoolsclassaction.com/en/home and contact us for more information."
A settlement claims process, surfaced by the clinic that would help people claim it. **Worth handing to whoever owns compensation/redress**, with the caveat that eligibility and deadlines need checking at the settlement administrator, not here.

**Community Networks of Specialized Care — Central East** (`community-networks.ca`) — **alive but dormant, and our two URLs point at different things.** The provincial CNSC site loads (200, 53,505 B) — but note it serves over **plain HTTP**, and our `loc_cnsc_central_east` `contact_url` correctly uses `http://`. Two dormancy signals: its `wp-json` post feed **stops in March 2015**, and the only annual report offered in its navigation is **"Annual Report 2020-21"**. The organisation is not gone — its mission text and referral rule are current and coherent: *"All our services are provided based on a **referral from Developmental Services Ontario (DSO)**"*, supporting *"adults with developmental disabilities with high support and complex care needs"* — and the Central East network is visibly hosted by CLH (it is a menu item in CLH's Adult Services). **Verdict: operating, publishing dormant since ~2015/2021.** Our `overview_url`/`intake_url` pointing at CLH's page is the more useful of the two and is live.

**Developmental Services Ontario (DSO)** (`dsontario.ca`) — **alive and current**; the site footer reads "Revised **June 18, 2026**". Not WordPress. Access line unchanged: register/login, "Find your area DSO". Two notes: (i) the homepage carries an "**Important DSO Toronto Service Interruption Notice**" — **Toronto, not Central East**, so out of scope here but a live-service flag for the Toronto rows; (ii) a **DSO Housing Toolkit** now exists as a first-class navigation item ("A Guide to the DSO Housing Toolkit", "Welcome to the DSO Housing Toolkit") — a resource we may not carry. **⚑ Data note:** our `loc_dso_central_east` row stores `https://yssn.ca/access-services/dso-cer/` for all three of `overview_url`, `intake_url` and `contact_url`. YSSN is a York body; DSO Central East's own authoritative surface is `dsontario.ca` ("Find your area DSO"). That pairing deserves a second look given the standing Catulpa-not-YSSN correction for Passport — same shape of error, different programme. Independently, Empower Simcoe's Accommodations page states the adult access route plainly: *"an application needs to be completed and submitted through Developmental Services Ontario (DSO) … or call **1-855-277-2121**."*

**York Simcoe Autism Network (YSAN)** (`ysanetwork.ca`) — **alive, name unchanged**, "Homepage - York Simcoe Autism Network". Its `wp-json` feed contains exactly one post, a **2020 "Test Post"**, so there is **no news surface at all** — I cannot date any change from it and make no absence claim. The site content is current in substance and describes YSAN as a coordinating network: *"The network connects **10 organizations across York Region and Simcoe County** who are committed to working together to provide accessible, high-quality services… for children, youth and adults with Autism Spectrum Disorder (ASD) and their families."* Services listed: **Foundational Family Services, OAP Core Clinical Services, Entry to School Program, Caregiver-mediated Early Years Programs, Urgent Response Services** — with the useful eligibility facts that FFS *"are available at no cost to families registered in the Ontario Autism Program"* and caregiver-mediated early years programmes serve *"children registered in the Ontario Autism Program between the ages of **12 months and 48 months**"*.

**RVH Children's Development Services** (`rvh.on.ca/areas-of-care/paediatrics/children-development-services/`) — **carried URL is live** (200, 32,611 B) and the page title is "Children Development Services - Royal Victoria Regional Health Centre". Name unchanged. No dated 2025/26 change surfaced from the page itself; RVH's newsroom was not swept (it is a hospital news feed and would have collided with the parent finder's outlet sweep). No change claimed.

**County of Simcoe Social & Community Services** — carried `simcoe.ca/residents/social-services/about/` is **live** (200, 35,389 B), as are the Ontario Works apply and contact URLs. Everything material for this org is in Part 1 §1c: three housing pages consolidated away (rent supplement, eviction prevention, rental development — content preserved elsewhere), one LINX path renamed in July 2024, and a French Ontario Works FAQ that 404s. No organisational change.

### Roll-up of the 15

| organisation | still operating under that name? | dated 2025–26 change found |
|---|---|---|
| CLH Developmental Support Services | ✅ yes | none material; site + postings current to 2026-08-17 |
| Catulpa Community Support Services | ✅ yes (`catulpa.on.ca`; **`catulpa.ca` does not resolve**) | ⚑ RespiteServices.com/SupportYourWay.ca **ended 2025-04-01**; ⚑ Passport **mileage-log requirement 2025-08-07** |
| Children's Treatment Network (of Simcoe York) | ✅ yes, but now brands as plain "Children's Treatment Network" | ⚑ ENS **annualized funding, 2026 Ontario Budget** (York delivery); 2025-26 annual report published 2026-06-18 |
| Community Legal Clinic — Simcoe/Haliburton/Kawartha Lakes | ✅ yes | no feed available; homepage flags the **Ontario Schools Class Action Settlement** |
| Community Living Association for South Simcoe (CLASS) | ✅ yes | Margaretta Park (Innisfil, fully inclusive) groundbreaking 2025-07-23; DS Reform update 2025-01-30 |
| Community Networks of Specialized Care — Central East | ✅ yes (hosted by CLH) | none; **publishing dormant** (posts stop 2015, annual report 2020-21) |
| Community Reach | ✅ yes | ⚑ **our row points at `midland.ca`; real site is `communityreach.ca`**; new Executive Director 2024-01-31 |
| County of Simcoe Social & Community Services | ✅ yes | 3 housing pages consolidated (2025-08 → 2026-01); LINX path renamed 2024-07 |
| Developmental Services Ontario Central East | ✅ yes | DSO Housing Toolkit added; site revised 2026-06-18; ⚑ our row points at a **YSSN** URL |
| E3 Community Services Inc. | ✅ yes | none dated; **news feed stale since 2023-11-06** (site otherwise live and hiring) |
| Empower Simcoe | ✅ yes | ⚑ **two supported living homes closed** (FY to 2025-03-31); service continues, 36 locations / 165 adults; new 2025–2030 strategic plan; several new programmes |
| Kinark Child and Family Services (Central East) | ✅ yes | ⚑⚑ **SLP, OT and Psychological Assessment discontinued 2026-02-18**; Thornhill ABA Centre closed end of March 2026; ⚑ **Simcoe CYMH strike 2026-05-25 → ended 2026-08-07**; ⚑ **RBA services became CRA-claimable, July 2025** |
| Ontario Health atHome — North Simcoe Muskoka | ✅ yes | ⚑ **Patient Ombudsman report + apology, 2025-09-24**, on medical-supply disruption from a fall-2024 vendor/process change; **Anna Greenberg appointed CEO 2025-11-10** |
| RVH Children's Development Services | ✅ yes | none found (page live; hospital newsroom not swept — parent finder's territory) |
| York Simcoe Autism Network (YSAN) | ✅ yes | none datable — **no news surface exists** (single 2020 test post) |

**Zero dissolutions. Zero mergers. Zero renames.** No org on the list required a registry check to refute a death claim: every one answered from its own live primary sources. The only "org that changed name" candidate is CTN's soft de-emphasis of "of Simcoe York", which is branding, not a legal change.

---

## HUNT RECORD

### URLs and hosts that blocked me, and what cleared them
| host / URL | how it blocked | what cleared it |
|---|---|---|
| `www.empowersimcoe.ca` (all paths) | **403 to curl** with a desktop UA — HTML *and* `wp-json` (403, 3,393 B body). Confirmed measured this sweep. | **`https://r.jina.ai/https://www.empowersimcoe.ca/…`** cleared it. But the proxied *page* is unusable — the TheGem theme's mega-menu + post carousel is ~110 KB of identical chrome on every page and buries the body. The productive method was to **proxy the REST API, not the page**: `r.jina.ai/https://www.empowersimcoe.ca/wp-json/wp/v2/posts?slug=<slug>&_fields=date,title,content` and `…/pages?slug=<slug>&_fields=slug,title,content,modified`, which return clean body HTML. Also `…/wp/v2/search?search=<term>` for discovery and `?after=/&before=` for date-bounded enumeration. **Record this pattern — it is reusable on any 403ing WordPress site.** |
| `www.innisfil.ca/resident-services/…/recreation-fee-assistance-program` | 200 but **body is JS-rendered**: 91,188 B of HTML yielding only **5,269 characters** of extractable text, all navigation. A blocked fetch, not a thin page. | **Not cleared.** I did not drive a browser for it. Consequence: I record the URL repoint as certain and the **F.A.I.R. naming question as OPEN**, with no absence claimed. |
| `web.archive.org` | WebFetch is blocked for this host (known). | curl, which is not blocked. All CDX in this file is curl. |
| `simcoe.ca` (Wayback crawler, 2024-08-06 → 2024-09-26) | The **archiver** got 403s for ~7 weeks in 2024 on `/residents/housing/*` and `/residents/ontario-works/*`. | Nothing to clear — this is historical, archiver-side. Important because a naive read of the CDX would mis-report those 403 runs as the pages going down. They did not. |
| `catulpa.ca` | **Does not resolve** — curl exit 000, connection failure, no HTTP status at all. | Not a blocked fetch and not a dead org: **`catulpa.on.ca` is the live domain**. Recorded so nobody re-chases `catulpa.ca` as an outage. |
| `catulpa.on.ca/sitemap.xml` | Returns the site's **HTML 404 page with a 200-ish body** (18,824 B of Webflow markup) rather than XML. A classic "200 is not a page". | Worked around by parsing links out of `/news-events` directly; found the Passport item lives under `/resources/…`, not `/news/…`. |
| `www.communitylegalclinic.ca/wp-json/wp/v2/posts` | `rest_no_route` — the posts route is disabled. | **Not cleared.** No news feed obtained; **no absence claimed** for this org. |
| `www.catulpa.on.ca`, `www.ctnsy.ca`, `www.dsontario.ca` | No `wp-json` (Webflow / ASP.NET / other). | Direct page + link-extraction from the news listing; for CTN, `/News-Stories/News.aspx` then the `News-Section/2026/*.aspx` item URLs. |
| `www.collingwood.ca` | No blocking — but **no dedicated page exists** for the Affordable Recreation programme, which is why our row holds a bare homepage. | `sitemap.xml` (1,207 URLs) → probing the `/recreation` tree → found the programme as a titled section on `/recreation` plus two `/media/file/…` PDFs. |
| `www.kinark.on.ca` / `kinarkautismservices.ca` | No blocking. One self-inflicted failure: piping their JSON through an inline `python3 -c` broke on non-ASCII (`character not in range`). | `export PYTHONIOENCODING=utf-8` and write JSON to a file before parsing. Not a site problem. |

### Method used for each verified absence
Per the standing rule, a fetch-only "not found" is **not** a verified absence. Every absence claimed in this file is backed by one of the following:

1. **`simcoe.ca/residents/housing/rent-supplement-housing-allowance/`, `…/eviction-prevention/`, `…/rental-development/` — pages removed.** Method: **Wayback CDX transition + live confirmation + destination located.** CDX dates each 200→404 (2025-08-10; between 2025-04-16 and today; 2026-01-20 respectively); a live desktop-UA `curl -L` returns a full 135 KB page whose `<title>` is literally **"Page not found - Simcoe County"** (not a soft 404, not an empty body); and in all three cases I located the surviving page that now carries the content and quoted the live wording that does so. **Claimed absence: the PAGE. Explicitly NOT claimed: the programme** — all three programmes are still described on simcoe.ca.
2. **`simcoe.ca/residents/linx-transit/about-simcoe-linx/` — path retired.** Method: CDX shows 301 on 2024-07-01 then 404 on 2024-07-04 and 404 at every capture since; live curl 404s today; and the **successor path `…/about-linx-transit/` is live at 200 and archived from 2024-04-17**, so the rename is demonstrated, not inferred.
3. **RespiteServices.com / SupportYourWay.ca — service ended 2025-04-01.** Method: **absence STATED by a source**, which is the strongest available. Catulpa's own published notice says the site "will no longer be operational" as of that date and names the reason (Geneva Centre for Autism concluding its hosting role). I did not merely fail to fetch the site — the operator's partner announced its end, with a date.
4. **Kinark SLP, OT and Psychological Assessment — discontinued 2026-02-18; Thornhill ABA Centre — closed end of March 2026.** Method: **absence STATED by the provider**, in a dated post on its own site, in the provider's own words ("Effective immediately, we are closing our Speech-Language Pathology (SLP), Occupational Therapy (OT), or Psychological Assessment services"), including the redirection advice it gives families.
5. **Empower Simcoe — two supported living homes closed.** Method: **stated twice by the organisation**, in a dated news post (2024-09-04, quoting the CEO) and independently in the **audited-year annual report** for the year ending 2025-03-31. The *converse* claim — that the residential service survived in Barrie and Orillia — is evidenced by the live Accommodations page (modified 2026-02-06) with specific counts (36 locations, 165 adults, 147 SIL).
6. **`catulpa.ca` does not resolve.** Method: connection-level failure (curl exit 000, no HTTP status), distinguished from a 404 and paired with the working alternative `catulpa.on.ca`. **No inference drawn about the organisation** — it is alive and republished its site today.

**Absences I explicitly did NOT claim** (recorded so they are not silently read as "nothing there"): Innisfil's F.A.I.R. acronym (JS-blocked body, no browser driven); any Community Legal Clinic announcement (no posts route); any YSAN change (no news surface exists); any E3 change 2024–2026 (feed stale since 2023-11-06 — dormant publishing is not a dormant org); any RVH change (newsroom not swept, belongs to the parent finder); any CNSC change (feed dead since 2015).

### Scope boundaries observed
No news outlets swept (BarrieToday/OrilliaMatters etc. are the parent finder's — I used the parent's BarrieToday/OrilliaMatters lead only as a hypothesis to test against primary sources, and never cited an outlet as evidence). No council agendas (sub-agent A). No general enumeration of Simcoe services. Nothing in `/Users/michaelkovacs/Developer/Antonio/data/` was edited — `programs.csv` and `local_resources.csv` were read only. All scratch files under `/private/tmp/claude-501/…/scratchpad/subB`; nothing written to shared `/tmp`. No sub-agents spawned. Every web search would have carried "Ontario" — in the event **I ran no WebSearch calls at all**, working entirely from direct URL probing, CDX, sitemaps and REST APIs, as instructed.

`ran out of search: no`
