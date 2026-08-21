# p13a — hunt record

Sub-agent A of `13_pass2_index_snowball`. Model **claude-opus-5** (named explicitly on spawn).
Job: put an independent second witness on 17 of the 34 single-modality Ottawa SHIP proposals.
Sub-agents spawned: **none** (I was forbidden to spawn any, and did not).

## I ran out of search: **NO.**
**WebSearch calls used: 4 of my 40 cap** (the shared agent-tree ceiling is ~200; I spent 2% of it).
Every one of the four was for disambiguation after direct probing had already failed, exactly as the
brief prescribes. The four queries, each with "Ontario" appended per the rule:
1. `Odawa Native Friendship Centre "Life Long Care" Ottawa Ontario` → gave me the OFIFC per-centre URL
   and the 211 record id after OFIFC's own map page proved client-rendered.
2. `"Miracle League" Ottawa Ontario baseball 2026 registration Navan` → **the single highest-value
   search of the run**: revealed the org had moved from `.ca` to `.com` and surfaced the 211 record.
3. `"Horizons Behaviour" Ottawa Ontario summer camp ABA 211 listing` → surfaced SCS's dated camps list.
4. `CHEO "Play and Learn" EarlyON Ottawa Ontario playgroup child development concerns` → surfaced the
   Macaroni Kid Mothercraft listing URL that pass 1 had recorded as 403.

**Total tool calls: ~46** (≈33 Bash, 4 WebSearch, 1 ToolSearch, 1 Read, plus file writes/edits). Most
Bash calls batched 3–15 `curl` fetches each, so the number of URLs loaded is far higher than the call
count. Wall time: roughly one hour.

## Everything I loaded, and what it returned — including the empty ones

### champlainhealthline.ca — the workhorse (plain `curl --compressed` + browser UA; no proxy, no browser)
Confirmed the brief's description exactly. **Every listing and record below returned a real body.**

Taxonomy node listings (`listServices.aspx?id=`), all HTTP 200:
| node | bytes | records parsed | in-region (`rptRegionalServices`) / other (`rptOtherServices`) |
|---|---|---|---|
| 10883 community support | 34,196 | 60 | 58 / 2 |
| 10296 independent living | 21,888 | 18 | — |
| 402596 assisted living physical | 21,128 | 14 | — |
| 10428 fitness/rec/social | 34,825 | 59 | 58 / 1 |
| 10164 caregiver support | 25,579 | 25 | — |
| 10136 children and youth | 37,343 | 64 | 62 / 2 |
| 10121 Ontario Health atHome | 17,799 | 5 | — |
| 10471 advocacy | 28,477 | 41 | 40 / 1 |
| 10448 financial assistance | 30,231 | 43 | 38 / 5 |
| 10707 employment | 25,917 | 29 | 26 / 3 |
| 10882 community living | 19,452 | 10 | — |
| 10728 learning disabilities | 19,811 | 9 | — |
| 10120 life skills | 27,525 | 38 | — |
| 10276 adult respite facilities | 29,849 | 43 | — |
| 10929 children's respite | 23,046 | 20 | — |
| 10295 housing + residential DD | 27,749 | 38 | — |
| 10107 meal delivery | 24,660 | 27 | 26 / 1 |
| 10901 frozen meals | 21,180 | 14 | 13 / 1 |

**I honoured the repeater rule literally.** My parser (`hl.py`) reads the repeater id
`ctl00_ContentPlaceHolder1_rptRegionalServices_*` vs `…_rptOtherServices_*` **off the markup** and never
off the alphabet. It matters: node 10883's `rptOtherServices` run holds "Elizz by SE Health - Eastern
Counties" and "Senior Support Services-LLG", both of which restart the alphabet and would have been
mis-read as in-region; node 10448 has **five** such records including three ODSP offices for other
areas (Smiths Falls, and two province-level MCCSS records).

Individual records (`displayService.aspx?id=`), all HTTP 200 with real bodies:
`208805` PCIL (17,862) · `209299` Carleton/Algonquin Attendant Services (17,953) · `210702` Aphasia
Centre (20,934) · `211657` SCIO Champlain (20,549) · `210211` SEOCHC CSS (17,951) · `211669` SEOCHC
LunchAbility (17,164) · `208774` Ottawa West Community Support (19,944) · `211375` WOCRC agency
(19,028) · `209318` WOCRC Kanata CSS (17,708) · `209276` **WOCRC Transportation** (16,832) · `209322`
WOCRC Meals on Wheels (16,596) · `211660` Special Olympics Greater Ottawa (17,027) · `211247` CHEO
(18,547) · `211244` CHEO Development and Rehabilitation (18,833) · `212545` MCCSS Eastern Regional
Office (18,193) · `212548` MCCSS Ottawa ACSD/SSAH (18,367) · `212537` MCCSS Ottawa ODSP Income Support
(19,181) · `209217` Meals on Wheels - Ottawa (17,270).

**Technique worth passing on:** the transportation record `209276` and the meals record `209322` are
**not reachable from any taxonomy node I pulled** — I got them by parsing the `displayService` links out
of the *parent* record's "Services and Programs" block. Healthline records form a parent→child tree and
the children carry the eligibility and fee prose. Walking the tree beats walking the taxonomy.

- **Empty/negative healthline result:** `searchResults.aspx?q=…` → **HTTP 302** into
  `/errors/404.aspx` (177 bytes). There is no GET search endpoint; the site's search is an ASP.NET
  postback (`javascript:__doPostBack('ctl00$ctlPageHeader$btnBasicSearch','')`). Taxonomy + parent→child
  traversal is the only curl-friendly route.

### Blocks encountered, and how I got round each (the block is a property of the CLIENT)
| host / URL | default curl + browser UA | worked round by | outcome |
|---|---|---|---|
| `ottawa.ca/en/family-and-social-services/children-and-teenagers/earlyon-child-and-family-centres` | **200 / 1,055 bytes — an Incapsula/Distil interstitial** (`_Incapsula_Resource`, `NOINDEX,NOFOLLOW`, iframe) | tried `r.jina.ai` → **403, Cloudflare "Just a moment…" challenge (3,475 bytes)** | **NOT resolved.** Recorded as a client-side block on ottawa.ca at this URL depth; I did not need it (O283's second witness came from Macaroni Kid). A browser would be the next step. |
| `legalaid.on.ca/legal-clinics/?fwp_office_type=integrated-legal-services-office` | 200 / 9,405 bytes but **zero occurrences of "Ottawa", "Slater" or "Integrated"** — FacetWP renders client-side | `wp-sitemap.xml` → **404**; then **`wp-json/wp/v2/search`** (200/606 B) → page id → **`wp-json/wp/v2/pages/11499340`** (200/2,524 B) | ✅ **RESOLVED.** Full first-party content plus a free `modified` date. The brief's wp-json rule paid for itself here. |
| `ottawacapitalregion.macaronikid.com/events/…` — recorded by pass 1 as **403 to WebFetch** | **200 / 5,820 bytes, real body, first try** | nothing needed — `curl -sL --compressed` with a browser UA | ✅ **RESOLVED.** Live proof that the 403 was the client's, not the host's. |
| `miracleleagueofottawa.ca` | **200 / 24,088 bytes — but redirected off-site to `thehomeshare.com`** | Wayback CDX + WebSearch | ✅ resolved: domain lapsed; org moved to `.com`. |
| `miracleleagueofottawa.com` | **200 / 414 bytes** — JS SPA shell, redirects to `#/programs` | not pursued (the 211 record sufficed) | partially resolved; treated as **not read**. |
| `ottawaaboriginalcoalition.ca` + its Odawa member page | 200 / 319,246 and 204,909 bytes — **Wix client-rendered; text extraction yields 166 chars**; content lives in `pageJsonFileName` blobs on parastorage | abandoned in favour of OFIFC + 211 | worked round by choosing a different source. |
| `ofifc.org/friendship-centres/` | 200 / 168,033 bytes but **no centre names in the text** (JS map) | per-centre URL `ofifc.org/friendship-centre/odawa-native-friendship-centre-ottawa/` → **200 / 184,065 bytes, real body** | ✅ RESOLVED. |
| `211ontario.ca/service/68975034/` | **200 / 757 bytes** — JS shell, no content | not needed | recorded as a blocked-200; **the register cites this URL for O075 and it cannot be read by curl.** |
| `211central.ca/search?q=…` | 200 / 15,133 bytes, JS-driven; the one `record/` link in the markup is an unrelated Toronto record | used direct record URLs instead | worked round. |
| `sciontario.org/contact-us/` | 200 / 91,079 bytes but addresses are in a JS accordion — **rendered text lists region names only** | **`page-sitemap.xml`** → `contact-us/regions/` → **200 / 87,303 bytes with every office address** | ✅ RESOLVED by sitemap enumeration, no search spent. |
| `ontario.ca/page/social-services-office-locations` | **404** (27,512-byte ontario.ca 404 template — a body that reads like a page) | no alternative first-party found; ontario.ca routes office lookup through a JS finder | **NOT resolved.** O162's address stays index-corroborated, not first-party. Stated in the O162 block. |
| `cheo.on.ca/sitemap.xml` | **404** | direct `.aspx` paths | partially — `…/early-years.aspx` and `…/infant-child-development-program.aspx` both **404 into `/Common/PageNotFound.aspx`**; the Access Team page loaded fine at 43,567 bytes. |
| `scsonline.ca/2024/03/05/horizons-behaviour-consulting/` | **404** (17,384-byte themed 404 page) | the 2026 camps list at a different path | ✅ resolved. |

### Other URLs loaded (all `curl -sL --compressed`, browser UA)
- `https://www.pcilcpva.org/` → 200 / **1,316 B** (frameset splash, image map only — a near-empty body
  that would pass a status check). `https://www.pcilcpva.org/English/index.php` → 200 / 2,661 B, real prose.
- `https://carleton.ca/attendant-services-program/` → 200 / 27,315 B ·
  `…/apply-to-the-program/` → 200 / 28,919 B.
- `https://www.aphasiaottawa.org/` → 200 / 21,582 B (final `https://aphasiaottawa.org/`).
- `https://sciontario.org/referral` → 200 / 83,647 B, **redirects to**
  `https://www.sciontario.org/services/new-client-referral/` · `…/contact-us/regions/` → 200 / 87,303 B ·
  `wp-sitemap.xml` → 200 / 399 B · `page-sitemap.xml` → 200 / 22,394 B.
- `https://mealsonwheels-ottawa.org/` → 200 / 26,512 B · `/meal-program/` → 200 / 23,614 B.
- `https://www.cheo.on.ca/en/clinics-services-programs/access-team.aspx` → 200 / 43,567 B.
- `https://www.ontario.ca/page/special-services-home` → 200 / 38,463 B (footer *"Updated: April 01,
  2026 / Published: April 19, 2021"*).
- `https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services` →
  200 / 30,189 B.
- `https://odawa.ca/programs/xxxlife-long-care2/` → 200 / 33,645 B (pass 1's own source, re-loaded).
- `https://horizonsbehaviourconsulting.com/` → 200 / 34,281–34,354 B · `sitemap_index.xml` → 200 / 329 B
  (page-sitemap lastmod **2026-08-13**) · `/group/` → 200 / **26,136 B — the camp page pass 1 never reached**.
- `https://scsonline.ca/2026/02/27/summer-camps-list-2026/` → 200 / 23,888 B.
- `https://211north.ca/record/68973970/` (Odawa) → 200 / 10,412 B ·
  `https://211north.ca/record/92492119/` (Miracle League) → 200 / 9,189 B ·
  `https://211central.ca/record/68972585/` (ODSP, pass 1's source, re-loaded) → 200 / 14,560 B ·
  `https://211central.ca/record/93109983/` → 200 / 13,070 B (**an unrelated Toronto record** — evidence
  the 211central search page is JS, not that the query matched).
- `https://www.legalaid.on.ca/more/corporate/contact-legal-aid-ontario/` → 200 / 14,871 B.
- Wayback CDX API, 3 queries against `miracleleagueofottawa.ca` (homepage-only, domain-wide, and
  2023-onward) and 1 against `pcilcpva.org`. All returned data.

## Verified absences — grain and method named
1. **Horizons Behaviour Consulting has no champlainhealthline record.** *Grain:* the Champlain
   healthline taxonomy **only**. *Method:* enumerated the full `rptRegionalServices` **and**
   `rptOtherServices` runs of 18 taxonomy nodes (listed above) and grepped every parsed record name for
   `horizons` — zero hits. *Not asserted:* that Horizons is absent from 211, from AccessOAP's provider
   list, or from any municipal index. This is a taxonomy-level absence, not a landscape-level one.
2. **"Champlain" does not appear on Spinal Cord Injury Ontario's own regions page.** *Grain:* the single
   page `sciontario.org/contact-us/regions/`. *Method:* string count on the fetched body — `Bronson` = 1,
   `Ottawa` = 2, `Champlain` = 0. This supports renaming the O210 row, and nothing wider.
3. **The register's quoted DSO sentence is not on `ontario.ca/page/special-services-home`.** *Grain:*
   that one page, as served 2026-08-21. *Method:* full rendered-text extraction, then string counts —
   `not administered` = 0, `processed` = 1 (and that one is about invoice payment). See O154 §2.
4. **The register's quoted self-referral sentence is not on CHEO's Access Team page.** *Grain:* that one
   page, as served 2026-08-21, full body read across the nav catalogue. See O172 §2.
5. **Not asserted as absences:** anything behind `ottawa.ca` (Incapsula-blocked at that URL depth for
   both clients I tried), anything behind the Wix/OAC surface, and anything on `211ontario.ca`
   (757-byte JS shell). Per the brief, a fetch-only "not found" on a host that blocked me is not an
   absence, and I have recorded these as **blocks**, not as findings.

## Repo checks run (with the timestamp guard)
`grep -ic` against `data/local_resources.csv`, `data/programs.csv` **and** the frozen register
`notes/w1_pool/ottawa/ottawa_pool.csv` for: Groupe Action (0/0), Olde Forge (0/2), Rural Ottawa South
(0/2), Eastern Ottawa Resource (0/5), Portia Learning (0/0), 1Call1Click (0/1), **SmartStart (14/0)**,
Service Coordination Support (0/2), Meal Prep Ottawa (0/0), Montfort Renaissance (0/2), Good Companions
(0/6). The SmartStart hits were then read individually to check **catchment, not just presence** —
they resolve to `prog_erinoak_smartstart_hub` (Peel) and `prog_hamilton_smartstart_hub` (Hamilton) plus
CTC/DSO rows for Toronto, Simcoe-York and Halton. **Neither carried hub covers Ottawa**, so the O172
finding is a gap, not a duplicate.

## Housekeeping
- Nothing committed. No `git add`. No files written outside
  `notes/w1_pool/ottawa/findings/_subagent_p13a_corroborate*.md`.
- All helper files namespaced per agent under the session scratchpad at `…/scratchpad/p13a/`
  (`hl.py`, `fields.py`, `txt.py`, `plain.py`, and ~50 fetched artifacts). Nothing written to bare `/tmp`.
- Both output files were written **before** the bulk of the work and re-saved as it proceeded.

## ⚠ Observation for the orchestrator — a sibling agent swept my file into a commit
I did **not** commit and did **not** `git add` anything. Nonetheless, at **2026-08-21 14:32:02 -0400**,
commit **`028e025` "W1 method items 46-48, and nine phone-ledger lines for the new areas"** contains
`notes/w1_pool/ottawa/findings/_subagent_p13a_corroborate.md` — my findings file, at its final 88,346
bytes. `git diff HEAD` on that path is empty, i.e. HEAD holds my content. My hunt file was written after
that moment and remains uncommitted (` M`).

This is the exact hazard the finder brief names: *"Commit NAMED PATHS, never `git add -A`. An unrelated
agent's `-A` once swept gate-arm artifacts into a commit."* The content that landed is correct and no
harm was done here, but a concurrently-written file was committed mid-write by an agent that had no idea
what state it was in — if the sweep had happened twenty minutes earlier it would have committed a
half-finished findings file under a commit message about phone-ledger lines. Worth raising with whoever
owns that commit.
