# FINDER 03 — CMSM MODALITY (simcoe.ca) — HUNT RECORD
County of Simcoe · W0 Part 2 · 2026-08-19

**ran out of search: no**

WebSearch calls used: **2** of the shared agent-tree budget. Nearly the entire sweep was done with direct `curl` + the WordPress REST API, which cost zero search budget. This is the headline efficiency result of the modality.

---

## SUB-AGENTS — DECLARED: **ZERO, AND NOT BY CHOICE**
I wrote and dispatched two `model: "opus"` sub-agents per the brief's suggested split:
- **SUB-AGENT A (HOUSING CLUSTER)** — housing stability fund, residential care subsidy, COHB, RGI registry + special priority, Ontario Renovates verification, other housing programmes, plus the 85-page `rgi_properties` custom post type. Output was to go to `03_sub_housing.md`.
- **SUB-AGENT B (COUNCIL STAFF REPORTS + PROPERTY-TAX BY-LAWS)** — Municipal Act s.319 by-laws for the County, Barrie, Orillia and the 16 member municipalities; council/committee staff reports for housing, OW, child care and transit; the SCIF recipient list; the domiciliary care per diem. Output was to go to `03_sub_council.md`.

**Both were refused: "Concurrent subagent limit reached. You can run 20 subagents at once."** The sibling finders across the Simcoe/Hamilton/Peel/York sweep had saturated the pool. I did not retry (the error says not to). **I worked all three lanes myself**, which is the main reason the council-agenda lane is thin — see UNWORKED below.

---

## ACCESS PROBE (done first, as instructed)
| Probe | Result |
|---|---|
| `https://www.simcoe.ca/` | **301 → `https://simcoe.ca/`**; without `-L` you get 0 bytes |
| `curl -sL --compressed -A "<Chrome UA>"` on simcoe.ca | **200, full HTML, 135–210 KB/page.** No proxy, no browser needed |
| `robots.txt` | **BOT-CHALLENGED** — Imperva/Incapsula "One moment, please…" JS-reload interstitial |
| `sitemap.xml` | **200, NOT challenged.** Yoast sitemap index |
| WordPress REST API `/wp-json/wp/v2/pages`, `/posts` | **200, works, searches full body text** |
| `https://www.simcoe.ca/Social-Housing`, `/OntarioWorks`, `/Pages/default.aspx` | **404** — pre-relaunch SharePoint URLs |
| r.jina.ai | **never needed** |
| Chrome MCP | **never needed** |

**Platform: WordPress.** Sitemap index → `page-sitemap.xml` **466 pages** · `post-sitemap.xml` **667 posts** · `projects-sitemap.xml` 29 · **`rgi_properties-sitemap.xml` 85** · `simcoe_archives`, `ajde_events`, `subscriber`, `category`.

**Site relaunch:** simcoe.ca moved from SharePoint to WordPress. Per the brief's rule I treated every old-URL 404 as "moved", never "ended". **Checked our carried URLs against `data/`: all already use the new WordPress paths. No stale-URL correction needed** — `grep -o 'https\?://[^",; ]*simcoe\.ca[^",; ]*' data/*.csv` returned 18 URLs, all `/residents/...` shaped.

---

## METHOD FINDINGS WORTH ADDING TO THE RUNBOOK

**1. `curl --compressed` is mandatory, and omitting it is a silent-failure bug.**
`https://simcoe.ca/residents/housing/affordable-housing-programs/` returned **raw gzip** without it — my extractor printed pages of mojibake that read exactly like a corrupted or blocked fetch. Adding `--compressed` turned the same URL into 12,019 characters of clean text containing the Ontario Renovates $15,000 cap and its intake status. **This is a new sibling to method finding 1** (a proxy 200 with nav-only content is a blocked fetch): here, a 200 with *binary garbage* is an *undecoded* fetch, not a broken page. An agent that concluded "blocked, move on" would have lost the entire Ontario Renovates verification.

**2. The WordPress REST API is a genuine enumeration instrument, not just a search shortcut.**
`/wp-json/wp/v2/pages?search=X` and `/posts?search=X` match **full body text across all 466 pages and 667 posts**, cost no WebSearch budget, and return JSON. This is what let me convert "I couldn't find homemaking" into a defensible absence (record 33): zero hits for `homemaking` across both endpoints, corroborated by the County's own division enumeration. **Confirms method finding 10 and extends it — the REST API is the verified-absence tool for a WordPress municipal site.**

**3. The A-Z index is NOT a subset of the sitemap — sweep both.**
`/a-z-services/` links **`/residents/housing/rent-supplement-housing-allowance/`**, which does **not appear in `page-sitemap.xml` at all**. (That URL then 404s — a broken link in the County's own A-Z index, logged as a correction.) The A-Z also surfaced `/childcare/`, `/simcoe-county-coordinated-access/` and `/residents/community-services/emergency-shelter-services/` faster than filtering 466 sitemap URLs. **This is method finding 4 ("the specialist directory is not a superset of the general one") reappearing as sitemap-vs-A-Z.** The brief's instruction to sweep the full A-Z rather than only disability-framed pages was correct and paid for itself.

**4. Tabbed panels rendered server-side are fully present in raw HTML.**
The Access to Housing page's six tabs (RGI / Affordable / Rent Supplement / COHB / Barrier Free / Other) all sit in the raw HTML — the curl-raw approach reads them with no clicking. This is the accordion trap (method finding 2) handled by never rendering in the first place. **Reading raw HTML server-side is strictly stronger than reading `innerText` in a browser** for this class of site.

**5. Seniors-labelled URLs hide in-scope 18+ disability programmes — confirmed again.**
The brief predicted this from Toronto. `/residents/seniors/adult-day-programs/` carries an explicitly **"18 years of age or older"**, cognitive-and-physical-disability day programme with a published $26.50+HST daily rate. A disability-keyword sweep would never have opened that URL.

---

## EVERY URL LOADED

### simcoe.ca — LOADED-OK
- `/` · `/sitemap.xml` · `/page-sitemap.xml` · `/post-sitemap.xml` · `/rgi_properties-sitemap.xml` · `/projects-sitemap.xml`
- `/a-z-services/`
- `/residents/ontario-works/benefits/` · `/programs/` · `/financial-assistance/` · `/rates/` · `/contact/`
- `/residents/housing/housing-retention-program/` · `/access-to-housing/` · `/affordable-housing-programs/`
- `/residents/social-services/about/` · `/ltp/`
- `/residents/children-services/` · `/early-intervention/` · `/early-intervention/services/` · `/early-intervention/contacts/`
- `/childcare/`
- `/residents/seniors/` · `/residents/seniors/adult-day-programs/` · `/residents/seniors/age-friendly-communities/building-an-age-friendly-community/community-resources/`
- `/residents/paramedic-services/community-paramedicine/`
- `/social-and-community-investment-fund-scif/`
- `/government/commonly-requested-bylaws/`
- `/residents/community-services/emergency-shelter-services/`
- `/simcoe-county-coordinated-access/`

### simcoe.ca — 404
- `https://www.simcoe.ca/Social-Housing` · `https://www.simcoe.ca/OntarioWorks` · `https://www.simcoe.ca/Pages/default.aspx` — pre-relaunch SharePoint shapes, expected
- **`/residents/housing/rent-supplement-housing-allowance/` — 404 but LINKED FROM THE LIVE A-Z INDEX** under both "Housing Allowance" and "Rent Supplements". A broken link in the County's own index. Live rent-supplement content is on `/residents/housing/access-to-housing/` instead. **This is the one place where "Housing Allowance" appears as a distinct named programme on simcoe.ca, and its page is gone — so I could not establish whether a Housing Allowance programme distinct from Rent Supplement still runs.** Logged to corrections; not claimed as an absence.

### barrie.ca — LOADED-OK
- `/sitemap.xml` (2,457 URLs, complete-looking)
- `/services-payments/permits-licences-applications/property-tax-deferral-application` ← **the s.319 find**
- `/services-payments/permits-licences-applications/low-income-household-waterwastewater-relief-application`
- `/services-payments/permits-licences-applications/disabled-parking-authorization`
- Barrie is **Drupal**, not WordPress — `/wp-json/...` returns the HTML shell, not JSON. No REST enumeration available.
- 404: `/city-hall/taxes-assessment` (my guess; the real path is `/services-payments/property-taxes`)

### orillia.ca — LOADED-OK / JS-only
- `/sitemap.xml` — 200 but only **183 URLs**, plainly partial
- `/living-here/my-property/property-taxes/` — LOADED-OK, no deferral programme mentioned
- `/living-here/community/older-adults/` — LOADED-OK (yielded the OWLS specialized-transit find)
- `/search/?q=tax%20deferral` — **JS-only**, returns an empty results shell
- 404: `/en/city-services/property-taxes.aspx`, `/en/city-services/Tax-Rebates-and-Reductions.aspx` — pre-relaunch `.aspx` shapes
- Custom platform, not WordPress — no REST enumeration.

### Third-party
- `https://simcoecounty.cioc.ca/record/MID0210` — **200 but RESTRICTED RECORD**; carries the migration notice to `cc.search211.ca`
- `https://211ontario.ca/service/71102262/...` — **JS-only**; curl yields 12 characters of text. WebFetch also returned no content.

---

## BLOCKS AND WORKAROUNDS
| Block | Workaround |
|---|---|
| simcoe.ca `robots.txt` bot-challenged | Went straight to `sitemap.xml`, which is not challenged |
| `www.simcoe.ca` 301 with empty body | `curl -L` |
| Gzip returned as binary garbage | `curl --compressed` — see method finding 1 |
| Barrie/Orillia have no WP REST API | Sitemap grep for tax/rebate/defer/disab keywords; found Barrie's deferral page that way |
| orillia.ca site search is JS-rendered | **Not worked around.** Logged as UNRESOLVED, not as an absence (record 35) |
| 211ontario.ca and 211 CIOC records JS-only / restricted | **Not worked around.** Flagged to FINDER 02 (record 34) |
| Sub-agent pool saturated | Worked all three lanes solo; council-agenda lane left mostly unworked |

---

## VERIFIED ABSENCES — WITH METHOD

**1. `homemaking_support` is not a County of Simcoe CMSM programme. HIGH confidence.**
Method, three independent legs: (a) WordPress REST API `search=homemaking` returned **0 results on both `/pages` and `/posts`** — and the API matches full body text across all 466 pages and 667 posts, so this is a body-text sweep of the entire site, not a title check; (b) the County's Social & Community Services division page **enumerates its departments exhaustively** — "Social Housing · Children's Services · Homelessness Services · Ontario Works · Local Immigration Partnership" — and homemaking is not among them; (c) the only homemaking-like content anywhere on the site is the volunteer "Home For Life" entry on an undated age-friendly link list. Homemaking in Simcoe routes through Ontario Health atHome, a provincial delivery agent. **Disposition the cell as "not a municipal programme here" rather than leaving it open.**

**2. Barrie's "Disabled Parking Authorization" is not a resident accessible-parking permit. HIGH confidence.**
Method: loaded the page and read the form body, which is signed by a property owner/business ("I, the undersigned, owner/authorized agent of the property known as (Business name)") consenting to by-law enforcement entry. Corroborated by the County's own resources page linking "Accessible Parking Application – **Service Ontario**" for individuals. Recorded so a later keyword sweep does not file it as an `accessible_parking_municipal` row.

**3. No SCIF recipient list is published on the SCIF page. MEDIUM confidence.**
Method: loaded the full 2026 SCIF page. It documents streams, dollar bands and priority areas but states that "Funding recommendations for both streams are reviewed using the established evaluation framework and **presented to County Council for approval**" — i.e. the recipient list lives in council reports, which I could not reach (see UNWORKED). The brief's hope that the funded-agency list would act as a programme index is **not refuted, just unreached.**

## NOT ABSENCES — EXPLICITLY LOGGED AS UNRESOLVED
- **City of Orillia s.319 property tax relief** (record 35). My evidence is fetch-only, and three things undermine it: JS-only site search, a 183-URL partial sitemap, and 404ing pre-relaunch `.aspx` URLs. s.319 is a statutory obligation on single-tier municipalities, so a programme probably exists. Needs a browser or a call to 705-325-1311.
- **County of Simcoe s.319 by-law** (record 36). Not in the by-law index — but that index is self-described as "**commonly requested**" by-laws only, so absence there proves nothing. REST API returned 0 for "deferral"/"tax relief" across pages and posts. Next step is the Clerk's Department, 705-726-9300 ext. 1246.
- **Housing Allowance as a programme distinct from Rent Supplement** — its only named page 404s.
- **CT Link current operation** — `ctlink.ca` not loaded.
- **Domiciliary Care per diem** — not published on any public County page.

---

## STANDING FACTS — CHECKED, NOT RE-DERIVED
- **OW rates frozen / 2018-dated directives are current until shown otherwise.** Simcoe's published rates (single $733/mo, asset limit $10,000, Advanced Age Allowance $44/mo) are consistent with the frozen-rate regime. **Recorded as CONFIRMATION, not correction.** I did not repeat the Toronto finder's error of calling dated material "almost certainly superseded".
- Funding aggregators, service clubs, fraternal orders and hospital foundations: **not swept.**
- Provincial/federal programmes: only local delivery agents recorded (ADP via OW Extended Health Benefits; COHB local allocation; LEAP as an HRF prerequisite).
- Checked `data/local_resources.csv` and `data/programs.csv` before claiming any body was new (method finding 6).

---

## UNWORKED — HANDING ON HONESTLY
These were in my brief and I did not reach them. The sub-agent refusal is the direct cause of the first two.
1. **Council and committee staff reports (Human Services Committee / Committee of the Whole, 2024–2026).** Entirely unworked. This is where the OW discretionary **item-level dollar caps**, the **domiciliary care per diem**, the **HPP allocation**, and the **SCIF recipient list** actually live. The single largest remaining hole in this modality. Note the eScribe `DocumentId`/`data-original-title` technique (method finding 7) was never applied — I did not even establish which agenda platform the County uses.
2. **The 16 member municipalities' property-tax relief by-laws.** Only Barrie was worked (successfully); Orillia is unresolved; the 16 members were not attempted.
3. **The 85 `rgi_properties` pages.** Enumerated the sitemap, did not load any. Worth a pass specifically to see whether individual property pages flag barrier-free units — that would answer "which buildings have modified units", which nothing else can.
4. **The Central-vs-NSM Ontario Health atHome split by municipality.** The brief flagged this as a high-value structural fact. **I did not find it stated anywhere on simcoe.ca.** The County's own pages reference only NSM (Adult Day Program referrals via Ontario Health atHome 310-2222; the stale NSM LHIN entry on the Early Intervention table). The municipality-by-municipality split is not published on the CMSM site.
5. `/residents/housing/about/directives/`, `/policies/`, `/information-bulletins/` — the CMSM's own rule documents. In the sitemap, **not loaded**. These were Sub-Agent A's highest-value target and are very likely to carry the RGI special-priority rules and dollar figures.
6. `/homelessnesssystem/`, `/residents/community-services/reaching-home/`, `/winterwarming/`, `/residents/community-services/homelessness-system/.../community-access-points/`.
7. Long-term care pages read only via the seniors hub; `/ltc/admissions/` not loaded.
8. `service.simcoe.ca/communityhousing/s` (carried in `data/`) not probed this run.

---

## TOOL CALLS AND RUNTIME
- **Tool calls: 29** (24 Bash, 2 WebSearch, 1 WebFetch, 1 ToolSearch, 3 Write/file-writes; 2 Agent calls refused).
- **Distinct URLs fetched: 41.**
- **WebSearch spend: 2 calls.** The REST API and sitemap-driven approach kept nearly the whole sweep off the shared search budget.
- Sub-agents: **0 (both refused by the concurrency limiter).**
- Scratchpad used: `/private/tmp/claude-501/.../scratchpad/f03/` — a dedicated subdirectory, per method finding 9 (the shared scratchpad already contained sibling finders' `sm_*.xml` files, which would have collided with my sitemap filenames had I not namespaced).
