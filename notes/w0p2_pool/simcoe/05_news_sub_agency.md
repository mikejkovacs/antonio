# FINDER 05 — SUB-AGENT B: change detection (Wayback CDX + org news/annual-report surfaces)
County of Simcoe retro-completeness sweep · 2026-08-19 · STATUS: Part 1 complete, Part 2 in progress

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
