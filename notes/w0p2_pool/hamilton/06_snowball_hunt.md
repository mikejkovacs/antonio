# FINDER 06 — AGENCY SNOWBALL — Hamilton — HUNT RECORD
(written early and re-saved as I go, per brief v1.13)

## Method note
Modality = **agency snowball**: walk carried anchors' partner / member / referral / resource
lists, then repeat ONE LEVEL DEEPER on anything new. Plus the explicitly assigned
**fee-for-service developmental-services agency layer**, which had ZERO coverage across the
five prior finders (verified by grep: `MyCommunityHub` 0 hits, `Autism Ontario` 0 hits,
`Easter Seals` 0 hits, `independent facilitation` 0 hits in `0*.md`).

---

## LEVEL 0 → LEVEL 1: the two school boards' SEAC member rosters
A SEAC roster is literally a legislated list of local disability associations.

### HWCDSB (Catholic board) — SEAC
- `https://www.hwcdsb.ca/our_board/committees_consultation/special_education_advisory_committee`
  **LOADED-OK (200, curl + UA)**. Carries a heading **"2026 SEAC Membership"** and a
  **2026-27 meeting schedule (Sept 10 2026 → June 10 2027)** — dated currency evidence.
- Member associations named: **Autism Ontario** (Adam S.) · **Community Living Hamilton**
  (Sylvia D'Intino) · **Down Syndrome Association of Hamilton** (Veronica Hannon + Monica Fox,
  alternate) · **Easter Seals Ontario** (Agnes Bajgier).
- NEW to the whole sweep: **Autism Ontario (Hamilton chapter)**, **Easter Seals Ontario
  (Hamilton district)**. DSAH was already found by finder 02; CLH is carried.
- ⚠ The old path I tried first, `/programs-services/special-education/seac/`, **404**.

### HWDSB (public board) — SEAC + a SITE-RELAUNCH finding
- `https://www.hwdsb.on.ca/` **200**. Response headers now show `x-drupal-cache` /
  `x-drupal-dynamic-cache` → **HWDSB has migrated off WordPress onto Drupal.**
  **Every `/wp-content/uploads/…` URL is now 404**, including the SEAC agenda PDF and the
  Special Education Plan PDF that Google/Bing still index
  (`.../wp-content/uploads/meetings/SEAC-Agenda-1777383537.pdf` → **404**, body is an HTML
  error page; `.../wp-content/uploads/2024/06/24-25-HWDSB-Spec-Ed-Plan.pdf` → **404**,
  70,942 bytes of HTML, `file` says "HTML document text").
  Per the relaunch rule this is "URL moved", not "document withdrawn".
- **Antonio's carried URL is SAFE**: `data/local_resources.csv` `loc_hwdsb_specialed` stores
  `https://www.hwdsb.on.ca/special-education` — I loaded it: **200 LOADED-OK**. No correction
  needed. (Confirmed the July-2026 repoint noted in that row's notes still holds.)
- Sitemap `https://www.hwdsb.on.ca/sitemap.xml` **LOADED-OK** (Drupal simple_sitemap). Relevant
  live nodes: `/special-education`, `/specialized-programs`, `/mental-health-and-well-being`,
  `/accessibility-1`, `/events/special-education-advisory-committee{,-0,-1}`.
- HWDSB SEAC membership recovered from the indexed (now-404) agenda/minutes via search-result
  snippets only — **treated as LOW confidence and not shipped as a find**; the associations
  it named that are new to the sweep are: **Autism Ontario – Central West Chapter**,
  **FASD Parent & Caregiver Support Group**, **VOICE for Hearing Impaired Children**,
  **Association for Bright Children of Ontario**. Only the ones I could independently verify
  on a live page were written up.

---

## LEVEL 1: the assigned fee-for-service DS axis — MyCommunityHub
**This is the strongest methodological result of my run: a FULL ENUMERATION, not a capped search.**

Route: `https://mycommunityhub.ca/` **LOADED-OK** → its homepage carries a
**collapsed accordion `#accordion-item-view-all-service-providers`** ("View all Service
providers") whose body is in the static HTML — a partial marketing list of 18 agencies with
**no Hamilton agency in it** (closest: Community Living Burlington). That list is NOT the
catalogue, so I went to the app.

App = `https://v2.mycommunityhub.ca/` — an Angular SPA (`main-SH5R2V4F.js`), so fetch-only is
blind. `https://v2.mycommunityhub.ca/assets/config/config.js` **LOADED-OK** and leaks
`window.apiUrl = 'https://api.v2.mycommunityhub.ca/api/'`. Ten guessed endpoint paths all
**404**. **So I drove a browser** (Chrome MCP, tab 1011710381), reloaded with network capture
on, and read the real endpoints off the wire:

| endpoint | status |
|---|---|
| `GET /api/agencies-for-list?pageSize=1000&isLive=true` | 200 |
| `GET /api/locations?PageSize=10000` | 200 |
| `GET /api/programs?…&pageSize=1000&pageNumber=N` | 200 |
| `GET /api/cities`, `/api/counties`, `/api/program-category`, `/api/page-settings` | 200 |

Then curled them directly:

- **Agencies: `totalCount` 38, `pageSize` 1000 → NOT capped, this is the whole roster.**
  Exactly **ONE** agency has `cityName: "Hamilton"` — **Rygiel Supports for Community Living**
  (`agencyId` 46272). No other Hamilton DS agency is on the platform.
- **Programs: `totalCount` 1,135**, pulled in full over 2 pages (1000 + 135).
  **Rygiel has 0 (zero) live programs.** Filtered calls
  `…&agencyIds=46272` and `…&cityIds=99` (Hamilton's cityId) both return `totalCount: 0`.
- The only programs whose location string contains "Hamilton" are **4 Community Living
  Cambridge theatre outings** — and their address resolves to *46 Grand Ave S, **Cambridge***
  (the venue is named "Hamilton Family Theatre" but sits in Cambridge). So **zero** MCH
  programs are actually deliverable in Hamilton.
- Useful by-product: `/api/locations` exposes **two Rygiel-operated Hamilton venues** not in
  Antonio — *Tracie's Place Restaurant & Karaoke*, 592 Upper James St (contact
  `pgray@rygiel.ca`) and *Blossom Club Gym*, 220 Cranbrook Dr.

**VERIFIED ABSENCE (method: full API enumeration + browser network capture, not a keyword
search): MyCommunityHub is not a usable purchasing channel for a Hamilton family today.**
Rygiel is registered on it but lists nothing. Recorded as an ABSENCE + a Rygiel DEPTH item.

---

## LEVEL 1: Passport / Contact Hamilton multisite structure (by-product)
`https://passporthn.ca/` **LOADED-OK**. Its asset paths are
`/app/themes/**contact-hamilton**/…` and `/app/uploads/**sites/3**/…` → **passporthn.ca,
contacthamilton.ca and dsohnr.ca are three brands on ONE WordPress multisite run by Contact
Hamilton.** Footer cross-links `//contacthamilton.ca`, `//dsohnr.ca`, `//passporthn.ca` all
present. Useful for Antonio's routing model; not itself a new row.

---

(hunt record continues below as the run proceeds)

## LEVEL 1 → 2 → 3: the Extend-A-Family chain
`https://www.hamiltonextendafamily.com/communitylinks` **LOADED-OK (200)** — a carried anchor's
external-resource page. Every outbound href pulled. What it listed, and what was NEW:

| link on EAF's page | status | new? |
|---|---|---|
| `https://www.schooladvocacy.ca/links.html` (School Advocacy Hamilton) | site **DOWN** (see below) | **NEW** |
| `https://specialneedsresourcecentre.wordpress.com/` | **410 GONE** | **NEW (dead)** |
| `https://www.autismontario.com/programs-services/under-18/service-navigation` | live | **NEW** |
| `https://ldahalton.ca/programs-services/reading-rocks/` (Reading Rocks) | see below | **NEW but OUT** |
| `http://www.planningnetwork.ca/en-ca` | not opened | provincial, out |
| `https://www.hamiltoncas.com/` | **301 → hamiltoncfs.ca** | rename fact |
| `https://www.respiteservices.com/Hamilton/index.aspx?CategoryID=552` | dead platform | corroborates finder 02 |
| `https://www.hwdsb.on.ca/secondary/supports/special-ed/` | **404** (EAF publishing a dead board URL) | correction to THEIR page |
| Contact Hamilton, DSO, DARTS, Lynwood, RJCHC, City adapted programs, Autism Canada, MCCSS | carried / provincial | — |

**LDA Halton — checked and RULED OUT for Hamilton.** `https://ldahalton.ca/` **LOADED-OK (200)**.
Its own words scope it to Halton, not Hamilton: "providing information, support and programs to
the **Halton Region** for more than 45 years… we are **the only Halton association** that
responds to the exclusive needs of those with [LDs]… delivering services to families, children,
youth and adults with [LDs] **within Halton**." Also stale: its "Upcoming Events" block still
advertises a workshop for "Wednesday, October 19th" with no year. **Catchment stated by the
source excludes Hamilton — not a candidate.** (Hamilton's LD equivalent is the Centre for
Diverse Learners, already found by finder 02.)

**School Advocacy Hamilton — a bot-block false-positive that a browser resolved.**
`curl` → **503**. `https://r.jina.ai/https://www.schooladvocacy.ca/` → **403** with a Cloudflare
"Just a moment…" interstitial. Both of those normally mean "bot-blocked, site is fine."
**Driving a real browser (Chrome MCP) rendered the page body as literally `apache2 is down`** —
a genuine server failure. Wayback CDX: last **200** at **2025-07-31**, **302** from
**2025-08-03**. Recorded as PHONE, not as "ended".

**Special Needs Resource Centre — HTTP 410, which is a positive statement of deletion.**
WordPress.com serves **410 Gone** (not 404) for a *deleted* blog. Wayback CDX captures stop at
**2024-04-09**. Method named; recorded as an absence.

---

## LEVEL 1 → 2 → 3 → 4: the Contact Hamilton → FASD chain (the richest chain of this run)
1. Carried anchor **Contact Hamilton**. `https://contacthamilton.ca/` **LOADED-OK**; its sitemap
   `wp-sitemap.xml` **404** (relaunched multisite), so I enumerated from the nav instead.
2. `https://contacthamilton.ca/our-services/` **LOADED-OK** — splits the carried org into THREE
   named services with different age rules, and names + links the **Hamilton FASD Collaborative**.
3. `https://www.fasdhamilton.ca/` **LOADED-OK**, and four child pages all **LOADED-OK**:
   `/our-membership`, `/fasd-support-group`, `/resource-team`, `/hamilton-referal-forms`.
4. `/our-membership` is an agency roster — 13 agencies. Cross-checked every one against the
   inventory and the five prior finders:
   - **NEW: Beth Tikvah** → resolved to **Beth Tikvah Foundation of Hamilton** (a full find).
   - **NEW: Hamilton Child and Family Supports** → the renamed CAS of Hamilton (out of scope as
     a row, but it dates the roster as maintained).
   - John Howard Society, Catholic Children's Aid Society — out of scope (no disability hook).
   - Choices → already finder 02 #5. Bethesda, Contact Hamilton, HRIC, both boards, Lynwood,
     Rygiel, Lawson Ministries — all carried.
5. `/hamilton-referal-forms` yielded the **De dwa da dehs nye>s × McMaster FASD Diagnostic and
   Assessment Service** with verbatim dated eligibility ("Eligibility criteria August 2021:
   -Self-identifies as indigenous -Age 0-18") and BOTH a professional and a **Community/Self**
   referral form.

---

## LEVEL 1 → 2: DSO Hamilton-Niagara → the Hamilton Housing Resource Guide
- `https://dsohnr.ca/` **LOADED-OK**. `https://dsohnr.ca/resources/` — the URL search engines
  surface — is **404**; the site was relaunched onto the Contact Hamilton multisite, so this is
  "moved", not "withdrawn". Enumerated from the live nav instead.
- `https://dsohnr.ca/housing-resources/` **LOADED-OK** → yielded the **Housing Navigator**
  (`housing@dsohnr.ca`, 1-877-376-4674 **x255**) and the **Service Navigation team**
  (`servicenavigation@dsohnr.ca`, **x212**) — two different extensions on one number.
- `.../Housing-Resource-Guide-Hamilton-April-2023.pdf` **LOADED-OK, 1.6 MB, 58 pages**, extracted
  locally with `pypdf`. Yielded, as NEW names: **ACTT 1 / ACTT 2** with phone numbers,
  **YWCA Hamilton's The Opportunities Program** with verbatim eligibility, **Compass Community
  Health**, **Goodwill TEAM**, **Worktopia**, and the private vendors **Bartimaeus / Home Care
  Hub / Invisible Care / WM+A** (out of scope, but logged so nobody re-decides them).
- Sibling guides also on the site: Niagara, Brant, Haldimand-Norfolk, Provincial, Financial
  Resources, Technology Resources — **not Hamilton, not opened.**
- `https://hnhousing.org/` (linked from that page) → 301 → `https://www.hnhss.ca/` **LOADED-OK**:
  **Haldimand & Norfolk**, not Hamilton. Ruled out.
- dsohnr.ca's own footer still links `.../wp-content/uploads/2024/10/Statement-of-RightsFR.pdf`
  on the pre-relaunch path — a live broken link on their side.

---

## LEVEL 1: Community Living Hamilton's own service tree — where the assigned axis actually lives
`https://communitylivinghamilton.com/` **LOADED-OK** (note `www.` 301s to bare domain). All
outbound hrefs enumerated; the `/services-supports/` tree contains an entire **fee-for-service**
branch that no prior finder opened (grep: 0 hits for "fee-for-service", "Templemead", "Charlton
site" across all five). Pages loaded, all **200**:
`/services-supports/fee-for-service-programming/` ·
`/services-supports/fee-for-service-programming/in-the-know-on-the-go/` ·
`/services-supports/fee-for-service-programming/dragonfly-summer-adventures/` ·
`/services-supports/for-adults/passport-ssah-fund-management/` ·
`/services-supports/for-adults/overnight-childrens-respite-charlton/` ·
`/services-supports/for-children-youth/childrens-day-respite/` ·
`/services-supports/for-children-youth/child-care-supports/` ·
`/services-supports/for-employment/employment-services/`.
**404 from a search-engine suggestion:** `https://communitylivinghamilton.com/respite/`.
⚠ Slug/content mismatch on their site: `/for-adults/overnight-childrens-respite-charlton/`
renders as **"Adult Respite"**. Do not infer content from that slug.
Not opened, worth a later pass: the **2025-26 Annual Report**
(`/wp-content/uploads/2026/07/Annual-Report-2025-26_FINAL_FINAL_WEB_Spreads.pdf`), the
**2026-2029 Strategic Plan** PDF, `/about-us/resources/` (newsletter + podcast),
`/services-supports/for-adults/community-participation/`, `/supported-group-living/`,
`/supported-independent-living/`, and `https://dropnshop.ca/` (**200**, an apparent CLH-linked
social enterprise — unexamined).

**This chain also CLOSED an open lead belonging to another finder:** finder 04's record #27 said
"Community Living Hamilton surfaced as a possible SNR contract holder via a job posting — that is
a LEAD, not a find." CLH's own current page states it outright: "Community Living Hamilton is
proud to have been selected as the provider of **Special Needs Resourcing in the City of
Hamilton**." Lead → find.

---

## The `respite_provider` cell — how I settled it
- `https://www.respiteservices.com/index.html` **LOADED-OK**: the closure notice names **both**
  brands — "RespiteServices.com / **SupportYourWay.ca**" — and states "effective April 1, 2025,
  this site no longer operational," with Geneva Centre ending its host role. It now publishes a
  **host-agency contact list**; **Hamilton → Rygiel Supports for Community Living → Jennifer
  Steffler, jsteffler@rygiel.ca**. This independently corroborates finder 02 #16 (convergence
  across two modalities is itself the result).
- **NEW: `supportyourway.ca` is unreachable by every client I have.** It still ranks in search
  with the title "Welcome to respiteservices.com Hamilton", so it will get picked up again unless
  recorded. Evidence:
  `curl` (LibreSSL 3.3.6) → `tlsv1 alert internal error`, exit 000 · `curl --tlsv1.2 --tls-max 1.2`
  → 000 · `curl -4` → 000 · Python `ssl` → `TLSV1_ALERT_INTERNAL_ERROR` · `r.jina.ai` → 403
  Cloudflare · **Chrome MCP → "Frame with ID 0 is showing error page"** · plain `http://` → **302**
  (host up, TLS broken). Four clients incl. a real browser. **Genuine server failure, not a
  bot-block.** Never store a supportyourway.ca URL.
- Live route today = Rygiel (host/matching) + the two funded doors and the purchasable option
  under Community Living Hamilton + finder 02's VON and Mishka streams.

---

## Blocks encountered and how they went
| host | block | resolution |
|---|---|---|
| `v2.mycommunityhub.ca` | Angular SPA, fetch-blind; 10 guessed API paths 404 | **drove a browser, read the endpoints off the network log**, then curled them |
| `schooladvocacy.ca` | curl 503, jina 403 Cloudflare | **browser** — real body is "apache2 is down" |
| `supportyourway.ca` | TLS handshake failure | 4 clients incl. browser + `http://` 302 → genuine server fault |
| `hwdsb.on.ca` `/wp-content/**` | 404 after Drupal migration | sitemap.xml; carried URL re-verified LOADED-OK |
| `dsohnr.ca/resources/` | 404 after multisite relaunch | enumerated the live nav |
| `web.archive.org` (page view) | anti-bot "Please wait while your request is being verified" | used the **CDX API** by curl instead — it is not challenged |
| `web.archive.org/cdx` (late run) | "Internet Archive: Temporarily Offline" | CDX queries run earlier in the session had already returned |
| `accessoap.ca` | `/service-provider-directory` and `/find-a-provider` both 200 but land on `/page-not-found`; `sitemap.xml` returns the HTML shell | delegated to sub-agent |

## Verified absences asserted, with method
1. **MyCommunityHub has nothing purchasable in Hamilton.** Method: browser network capture to
   discover the API, then **full enumeration** — agencies `totalCount 38` at pageSize 1000,
   programs `totalCount 1135` pulled over two pages, plus filtered queries returning 0. Not a
   keyword search, not capped.
2. **`supportyourway.ca` is unreachable.** Method: four independent TLS clients including a real
   browser, plus a plain-HTTP 302 proving the host is up.
3. **Special Needs Resource Centre is gone.** Method: WordPress.com **HTTP 410** (deletion, not
   absence) + Wayback CDX ending 2024-04-09.
4. **LDA Halton does not serve Hamilton.** Method: catchment stated by the source in its own
   words ("within Halton", "the only Halton association").
5. **No Autism Ontario `/chapters/hamilton` URL exists.** Method: 404 on the chapter path while
   the org is live — the chapter URL scheme is retired, not the chapter.

## Sub-agents declared
**One** sub-agent spawned (of the 2 permitted), model **opus**, one level deep, no further
spawning permitted to it.
- **Asked for:** two narrow axes I could not fit — (A) independent facilitation / person-directed
  planning / microboard organisations serving Hamilton (OIFN, PLAN affiliates, Partners for
  Planning, Microboards Ontario, Families for a Secure Future), and (B) whether AccessOAP
  publishes a public provider directory at all, plus non-profit OAP-usable providers serving
  Hamilton. Told it the accessoap.ca dead-ends I had already hit, capped its WebSearch at 25, and
  bound it to the same evidence bar and the "Ontario" search suffix.
- **Output file:** `06_sub_facilitation_oap.md`.
- **Returned:** see the closing note in this file / the orchestrator summary.

## Tool-call count
Approximately **65** tool calls by me (bash/curl/pypdf/python dominant; 6 WebSearch; 8 Chrome MCP;
plus file writes), over roughly one working session. **I did NOT run out of WebSearch** — I used
about 6 of the shared per-agent-tree budget directly and capped the sub-agent at 25, deliberately
leading with direct URL probing, sitemap enumeration, API enumeration and PDF extraction instead.

---

## Anchors walked that produced NO new disability-specific candidate (recorded so they are not re-walked)
- **Youth Serving Agencies Network of Greater Hamilton (YSAN)** — `https://www.ysan.ca/`
  **LOADED-OK**. Scope stated in its own words: "build agencies' capacity to support the positive
  development of, healthy, helpful, and hopeful **youth aged 12-29 in Hamilton, Ontario**",
  since 1998. **No disability hook anywhere on the site** — it is a sector capacity network, not
  a service. Its `/member-network` page, linked from its own nav and from its Youth Services
  page, is **404** — so the member roster (the only part with snowball value) is not published.
  `/youth-services` **LOADED-OK** and lists: Healthy Youth Network, HamOnt Youth, Red Book by
  HPL *(finder 02 has it)*, **Xperience Annex** *(finder 03 #25 has it)*, "Youth Services Guide
  by Public Health Hamilton" (EN + FR PDFs), 211, and two index leads worth someone's time but
  **not disability-specific**: the **Greater Hamilton Health Network "Find Services" tool** and
  an **Addictions Service Mapping in the GHHN (2025)** covering "32 addictions programs across
  12 health service providers". Not written up as candidates.
- **BGC Hamilton-Halton** — `https://www.bgchh.com/` **200**, not walked further; no
  disability-specific stream surfaced from any anchor. `https://bgchamiltonhalton.ca/` is
  **DEAD (curl 000)** — do not store it.
- **Passport HN** (`https://passporthn.ca/`) — every page enumerated from the nav; it publishes
  **no provider or purchasable-service list**, only programme explainer pages
  (`/what-is-passport-funding/`, `/i-applied-now-what/`, `/managing-my-funding/`,
  `/publications/`). Relevant to the assigned axis as a *negative*: the Passport agency itself
  does not tell a Hamilton family who they can spend the money with. That is why the
  Community Living Hamilton catalogue matters.
- **Indwell** — walked and productive; see the candidate block. Its `/find-a-home/`, `/apply/`
  and `/our-homes/` are all **404**, so the intake route remains open.

## Not walked, and worth a later pass
Community Living Hamilton's **2025-26 Annual Report** and **2026-2029 Strategic Plan** PDFs (both
uploaded 2026/07) · `dropnshop.ca` (**200**, an apparent CLH-linked social enterprise) ·
CLH `/services-supports/for-adults/community-participation/`, `/supported-group-living/`,
`/supported-independent-living/` · Beth Tikvah's `/services/accessing-services/` and
`/personal-centered-planning/` · the **Greater Hamilton Health Network Find Services tool** ·
Hamilton Public Health's **Youth Services Guide** PDFs · the six sibling DSOHNR resource guides.
