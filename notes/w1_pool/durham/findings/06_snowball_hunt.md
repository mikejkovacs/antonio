# Durham — modality 06_snowball — HUNT RECORD

Agent: **Opus (claude-opus-5)**. Ran 2026-08-21, roughly two hours wall-clock.
Findings file: `notes/w1_pool/durham/findings/06_snowball.md` (written before candidate work began, re-saved and committed four times).

## Recall-loss statement (mandatory)
The 211 family is withdrawn as a discovery instrument (owner decision 2026-08-21). For this modality that removes **discovery BY NEED** — reaching bodies whose disability hook sits only in eligibility prose, measured at 37% of records in one area and 76% in another. Snowball, `centraleasthealthline.ca` and provider own-sites carry that recall here.
**Where it actually bit, named rather than absorbed:**
- The **Durham Community Health Centre absence** (Batch 4) rests on a service index, which is the wrong grain to catch an eligibility-prose hook. Explicitly weakened in the block.
- **Oshawa Kicks**, **Durham Steelhawks**, **Durham Rowing Club** and **Durham Attack** would previously have been cross-checked against an index record carrying eligibility text. They are now LEADS rather than resolved either way.
- I did **not** touch `211ontario.ca`, `211central.ca`, `durham.211central.ca`, `211north.ca`, `cneo-nceo.ca`, `niagara.211centralsouth.ca`, eMentalHealth or eSantéMentale, and did not look for an unprotected endpoint behind their gates. Two 211 URLs appear in my notes **only** as quoted content of first-party pages (Epilepsy Durham's own routing text; a WebSearch result listing) — never fetched.

## Method
The agency snowball, run in four hops:
1. **North-Durham corner** → Precious Minds' own site → its **funder acknowledgements** → the funder's **grantee list**.
2. **Funder grantee list** (Durham Community Foundation Para Sport fund) → each named grantee's own site.
3. **Provincial sport registry** (ParaSport Ontario `/clubs`, fully enumerated) → each Durham club's own site.
4. **The CTC's curated resource page** (Grandview Kids `/resources/community/`) → every outbound link extracted with anchor text → each new body's own site.
Plus two Opus sub-agents on the two legs the task flagged as unworked.

## Sources and queries, including the empty ones

### WebSearch (2 calls total, both with "Ontario" appended per the brief)
| # | query | result |
|---|---|---|
| 1 | `"Precious Minds" Uxbridge Ontario support services developmental disability` | Gave the real domain **`preciousminds.com`** and the Uxbridge address. Necessary — four `.ca`/`.org` guesses had all failed DNS. |
| 2 | `"Abilities Centre" Whitby Ontario Eagles wheelchair basketball program register` (domain-restricted to abilitiescentre.org) | Gave `/programs/sport-rec/wheelchairbasketball`; the site has **no XML sitemap**. Also revealed `/programs/sport-rec` and `/programs/asad`, from which I found the HTML `/sitemap`. |

### Direct fetches — every one recorded
**Durham Down Syndrome Association (`ddsa.ca`, Wix)** — root 200 (167,208 b) · `/sitemap.xml` 200 → `/pages-sitemap.xml` 200, **23 URLs, all fetched 200**. `/resources/service-and-supports` **404 (809 b)**. `/about`, `/programs-events`, `/get-involved/izzy-salangsang-sibilng-scholarship` all 200 with real bodies. Every `/copy-of-*` resource page 200 and **"COMING SOON"**.
**Precious Minds (`preciousminds.com`, Wix)** — DNS failures on my guesses `preciousminds.ca`, `preciousminds.org`, `preciousmindssupport.ca`, `www.preciousmindsss.ca`, `pmss.ca` (recorded as guesses, not absences). `wp-json` **404** (wrong CMS). `sitemap.xml` 200 → `pages-sitemap.xml`; root link-set gave 21 paths; **10 fetched, all 200** (`programs`, `sfl-adult-day-program`, `saturday-breakaway`, `summer-camps`, `hygge-adventures`, `fitnessclub`, `fitness-zone-swim`, `zoom-cafe`, `about-us`, `contact`).
**Durham Community Foundation** — root 200 · `wp-json/wp/v2/pages?per_page=100` **200, 72 pages with modified dates** · `/parasport/` 200 (90,511 b) · `/parasport-application/` 200 (479,615 b) · `/scholarships/` 200.
**ParaSport Ontario (`parasportontario.ca`, Joomla)** — **every path returns HTTP 406 with a complete body**; `wp-json` 404 (wrong CMS). `/clubs` **406, 326,527 b**, from which **231 club URLs** were regex-extracted = a full enumeration. Fetched 9 Durham-candidate club records (all 406-with-body) plus `/partners/region-of-durham`, `/play-to-podium-fund`, `/services/adaptive-equipment`, `/our-services/equipment-rentals`, `/our-services/try-it-sessions`, `/venues` — all 406-with-body, all readable.
**Whitby Minor Baseball (`whitbybaseball.ca`, RAMP)** — root 200 · `/content/challenger-baseball` 200 · `/content/financial-assistance` 200.
**Lacrossing Barriers** — `.com` DNS failure · `.ca` **200 but a Squarespace "Coming Soon" parking page (1,104 b)** · `.org` 200 (25,509 b) · `/on`, `/what-we-offer`, `/camps`, `/faqs` all 200.
**Grandview Kids** — `wp-json/wp/v2/pages?per_page=100` **200, 100 pages + modified dates** · `/resources/community/` 200 (470,932 b) · `/resources/free-to-read/`, `/gather/`, `/services-programs/therapeutic-recreation/` all 200 · **`/inclusive-recreation/` 200 (400,721 b) but PASSWORD-PROTECTED**.
**Abilities Centre (`abilitiescentre.org`, ASP.NET)** — `wp-json` **404 with a 37,709-byte body** · **`/sitemap.xml` 404 with a 37,550-byte body** · **`/sitemap` (HTML) 200, 140 URLs** · 10 programme pages fetched, all 200.
**Epilepsy Durham (`epilepsydurham.com`, WP)** — `wp-json` **200, 82 pages + modified dates** · 8 programme pages fetched, all 200.
**Autism Ontario** — `/chapters/durham-region` **404 (54,995 b, full chrome)** · `/regions` **404** · `/find-region` 200 · `/region/central-east` 200 · `/region/east` 200 · `/region/toronto` 200 · **`/region/central` 404**.
**Durham CHC** — root 200 · `/sitemap.xml` 200 → `/service-sitemap.xml` **200, 21 service URLs (complete)** · `wp-json` 200 (1,093 b).
**Others:** `durhamrowing.com` 200 (my `.ca` guess had DNS-failed) · `wyc.ca` 200 · `wakerobin.ca` 200 · `danceinclusionprog.wixsite.com` 200 + `/pages-sitemap.xml` 200 (7 URLs) · **`challengeleague.ca` DNS FAILURE** · `oshawakicks.com` root 200 but the Grandview-linked page id **404 (1,934 b)** · `communitycaredurham.on.ca/wp-json` **403** (not pursued; org already covered) · `cdcd.on.ca`, `ldadr.org`, `biadr.ca` wp-json all **DNS/connection failure — my guessed domains, not evidence of anything** · `dsontario.ca/funded-services` 200.

## Blocks hit, and how I got round them (or didn't)
| block | route round it |
|---|---|
| ParaSport Ontario **406 on every path** | The body is complete. Read it. `wp-json` 404 because it is **Joomla**, not WordPress — identify the CMS before guessing an endpoint. |
| Abilities Centre **no `/sitemap.xml`** (404 with full body) | The **HTML `/sitemap` page** exists and lists 140 URLs. One call replaced a search. |
| Grandview `/inclusive-recreation/` **password-protected 200** | **NOT SOLVED.** A WP password gate cannot be fetched round. Needs a phone ask. **New blocked-200 variant — a 400 KB body that is a login form.** |
| Precious Minds / DDSA / Born This Way — **Wix, no wp-json** | `sitemap.xml` → `pages-sitemap.xml` works on every Wix site tried. |
| Born This Way **"Our Classes" tab** | **NOT SOLVED** — not in the sitemap, did not render to a fetch. Schedule and levels unread. |
| Oshawa Kicks / Pickering FC — **SportsEngine JS shells** | **NOT SOLVED by fetch.** Root markup exposes only opaque `layout_container` ids. Needs a browser. |
| Epilepsy Durham **"© 2021" footer** | Not a block but a false staleness signal — `wp-json` `modified` dates (2026-07-29 newest) refuted it for free. |
| `communitycaredurham.on.ca/wp-json` **403** | Not pursued — the org is already covered by two earlier modalities. |

## Verified absences — grain, method, source
1. **DDSA publishes no community-agency resource list.** Grain: DDSA's own site, all 23 pages. Method: `pages-sitemap.xml` enumeration + first-party read of every page. **This REFUTES an open lead in `04_provlocal.md` §H5**, which recommended a browser pass for a page that returns 404.
2. **Lacrossing Barriers' OWN Ontario page names no Durham programme** (only Oakville and Peterborough). Grain: that one organisation's own site, today. Method: first-party enumeration of its 12 internal paths + full read of `/on`, `/what-we-offer`, `/camps`. ⚠ **AND I THEN REFUTED MY OWN ABSENCE** from a second source — Abilities Centre publishes *"Lacrossing Barriers at Abilities Centre"* with a **December 15, 2025** registration date. The absence was true at its grain and **false about the world**. Left visible as the worked example.
3. **Wake Robin Farm publishes no adapted/therapeutic riding programme.** Grain: its own site. Currency strong (2027 show team, dated Oct 2026 events). Refutes its placement on Grandview's adapted-recreation list.
4. **Whitby Yacht Club publishes no Able Sail / adapted sailing programme.** Grain: its own site; the only accessibility mention is a banquet hall. Same refutation.
5. **Durham Community Health Centre publishes no disability-specific programme.** Grain: its own complete 21-item `service-sitemap.xml`. ⚠ **Universal-service caveat and 211-recall caveat both attached in the block** — this is "nothing keyed to disability", not "no help".
6. **Durham Community Foundation's scholarships carry no disability criterion.** Grain: that funder's own published list, 2026 cycle.
7. **`epilepsydurham.com/education/other-resources/` contains no external agency list** despite its name — it renders the site's own sitemap. Zero outbound organisation links.
8. **`challengeleague.ca` does not resolve** (DNS). Recorded as a domain fact, not as a dissolution — per the brief the next step would be a registry, which I did not run.

**NOT asserted as absences (open, not empty):** which Autism Ontario region Durham sits in · whether Oshawa Kicks' All Abilities League still runs · whether Durham Steelhawks and Durham Rowing run adaptive programmes today · Born This Way's 2026 status · Abilities Centre's Thrive eligibility · ParaSport Ontario's Equipment Rentals and Play to Podium Fund eligibility · Community Care Durham's partner list (403, not pursued).

## Sub-agents — TWO, one level deep, model named explicitly on each spawn
### Sub-agent A — `06_snowball_sub_seac` · **Opus (claude-opus-5)**, named on the spawn
**Asked for:** the SEAC member-association rosters of DDSB, DCDSB, Viamonde and MonAvenir; each board's Special Education Plan community-agency appendix; each board's transition-to-adulthood guide; Grandview School as a school authority. Given the finder brief, the de-dupe heading list, a 20-call WebSearch cap, and unconditional write-early instructions.
**Returned:** 4 high · 7 medium/medium-high · 5 low-medium · 18 leads. **≈48 tool calls, 0 of 20 WebSearch used, did not run out.**
Best: the **DDSB "Life Beyond High School" Event Guide 2024 PDF** (a board-curated Durham agency directory organised **by municipality**, ~15 bodies scoring 0 against `data/`); **Sawubona Africentric Circle of Support** (formerly the Black Parents of Children and Adults with a Disability Support Group, holds a DDSB SEAC seat under a by-law requiring the association to *"operate locally within Durham Region"* and be *"no fee for services"*); **Autism Home Base** (Bowmanville, 18+, ~$100/yr per family) **with the exclusion that makes it not-respite** — *"All members who require communication, behavioural or navigational support must be accompanied by a family caregiver/guardian… paid caregivers may attend no more than 10% of sessions."*
**EDITs it returned:** `loc_kerrys_place` (we carry 31 municipalities, none in Durham; its own page says *"East Region Covers Durham (Pickering to Newtonville)"*, 905-579-2720 — ⚠ a lakeshore corridor that **excludes Brock, Scugog, Uxbridge**) · `loc_dnaagdawenmag_binnoojiiyag` (we carry `Barrie|Midland|Tiny|Ramara`; its own community list includes **Scugog Island**) · `loc_autism_ontario` (`serves_municipalities` empty; a Durham chapter door exists — **905-432-5092 / durham@autismontario.com**). Plus: `dfcc.org` now redirects to `nscommunity.ca` (Durham Family Court Clinic → Northstar), and DDSB publishes two different LDADR phone numbers on two live pages.
⚠ Its Durham chapter phone/email **partially settles my own open Autism Ontario question** — a Durham chapter door exists even though the region page names no counties. Neither of us resolved which of the seven regions Durham belongs to.

### Sub-agent B — `06_snowball_sub_inst` · **Opus (claude-opus-5)**, named on the spawn
**Asked for:** the `public-accounts-detailed-schedule-of-payments` Durham leg (flagged UNWORKED by the CMSM agent), and institutions-as-provider-surfaces (Ontario Tech, Durham College, Ontario Shores' community clinics, Lakeridge Health's community-accessible outpatient programmes, Trent Durham). Same brief, same cap, same write-early instruction.
**Returned:** 9 candidates clearing the bar (6 high, 3 medium-high), **22 Public Accounts recipients new to the sweep**, ~35 enumerated Lakeridge programmes filed as leads. **≈60 tool calls, 6 of 20 WebSearch used, did not run out.**
Best: **Lakeridge Health FASD Diagnostic Clinic** (Oshawa) with a published catchment and the gating exclusion *"Clear confirmation of prenatal alcohol exposure"* — which locks out adoptive/kinship/CAS families while the FASD worker it refers to has no such requirement; **Ontario Shores Dual Diagnosis Service + Outreach** (the sweep carries Ontario Shores only as an org; its 48-programme `/services/` node was uncovered) with an internal contradiction flagged rather than resolved (same service line publishes both "18+" and "18-65"); **Durham Amaze EPI** (14–35, self-referral, *"no exclusions based on prior psychiatric treatment, substance use, autism, or developmental disability"*).
**EDITs: none** — and it correctly refused two that looked like edits (`loc_von_hamilton` and the Toronto/Markham Participation House rows are **different corporations** from VON Durham Region Community Corporation and Participation House Project (Durham Region) Inc.; both are new rows, not edits).
**It corrected itself in public:** it had flagged New Leaf ($14.8M MCCSS) as a place-name-free Durham find; the first-party check refuted it (York Region/South Simcoe). Left struck in its table as the worked example of the instrument's failure mode — **Public Accounts has no address column, so a place-name-free recipient is a hypothesis, not a find.**
**Three instrument findings it wants propagated to the shared brief:** `robots.txt` disclosed that **Lakeridge Health has relaunched onto `lh.ca`** (every `lakeridgehealth.on.ca` deep link in this sweep needs repointing) · `durhamcollege.ca` serves a **fifth blocked-200 variant** — 200s of pure nav chrome from a client-side page builder, defeated by `wp-json` · **Ontario Tech's JS-only search resolves to a third-party Google CSE that blocks automation**, a case where finding the endpoint does **not** open the surface, so that site is recorded as closed rather than swept.

## Instrument findings from MY OWN leg, for the shared brief
1. **A WordPress PASSWORD GATE is a new blocked-200 variant** — Grandview's `/inclusive-recreation/` returns 200 with a **400,721-byte** body that is a login form. Size and status both read as success.
2. **A PARKED DOMAIN is another** — `lacrossingbarriers.ca` returns 200 with a Squarespace *"Coming Soon"* page. The live org was on `.org`.
3. **A 406-ON-EVERY-PATH SITE IS STILL FULLY READABLE.** ParaSport Ontario's `/clubs` gave a 231-club enumeration from a single 406 response. Identify the CMS (Joomla here) before guessing `wp-json`.
4. **When `/sitemap.xml` 404s, try `/sitemap`.** Abilities Centre's HTML sitemap page listed 140 URLs and replaced a whole search budget.
5. **`wp-json`'s `modified` field refutes a stale copyright line for free** — Epilepsy Durham's footer says © 2021; its newest page modified 2026-07-29.
6. **A SAME-PROVINCE namesake trap:** ParaSport Ontario's *"Brock Niagara Penguins"* is **Brock University, St. Catharines**, not Brock Township, Durham. A place-name scan of that registry ships it.
7. **A curated resource page can be a decade deep in sediment.** Grandview's `/resources/community/` carries a live sentence reading *"as of December 2012"* and links to `children.gov.on.ca`, `easterseals.org/financial-statements-2009/`, Kijiji and Home Depot. **Every item on such a page needs its own first-party leg** — two of the four I checked (Wake Robin, Whitby Yacht Club) were refuted outright.

## Precision, honestly reported
The task warned this modality measures **32% precision**. Consistent with that: of roughly 30 bodies/programmes I surfaced, I am putting forward **~11 as candidates** and explicitly labelling the rest **LEADS**, including four I refuted against their own sites. I filtered before writing rather than after.

## I did NOT run out of search
**2 WebSearch calls of my own** + 0 (sub-agent A) + 6 (sub-agent B) = **8 of the ~200 per-agent-tree ceiling.** The leg was solved almost entirely with `wp-json`, sitemaps, HTML sitemaps and REST/link enumeration. **This sweep is converged on the surfaces it walked, and truncated only where a JS shell or a password gate stopped it** — those four are named above and each needs a browser, not more budget.

## Tool-call count
**Mine: ≈55.** Sub-agent A: ≈48. Sub-agent B: ≈60. **Tree total ≈163.**
