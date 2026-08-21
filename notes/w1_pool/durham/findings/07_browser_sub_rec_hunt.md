# 07_browser_sub_rec — hunt record

**Agent:** `07_browser_sub_rec`, FINDER sub-agent on the Durham (Ontario) onboarding sweep.
**Model:** `claude-opus-5`, named explicitly on my spawn.
**Sub-agents spawned: NONE** — forbidden on my spawn, and none were spawned.
**Run:** 2026-08-21. **~46 tool calls.** Roughly one session.

## ⛔ "I ran out of search" — NO. **I used ZERO (0) WebSearch calls.**
Mandatory line, and it is a real number: **not one WebSearch call was made in this run.** Every URL was reached by direct probing, `sitemap.xml`, embedded-model `grep`, the Wayback CDX API, or an `href` read out of a page I already had. **The entire agent-tree WebSearch budget I was allocated is returned unspent.** The sweep was not truncated by search; it converged on its four items.
This is worth recording as a method result, not just an accounting line: **all four "blocked" items were blocked only in the sense that nobody had fetched the right path.**

## ⛔ THE 211 BAN — where it cost me recall, stated rather than absorbed
Owner decision, honoured: **I enumerated no 211 host** (`211ontario.ca`, `durham.211central.ca`, `211central.ca`, eMentalHealth/eSantéMentale) and looked for no endpoint behind their gates.
**Where it cost me, concretely:**
1. **Born This Way Dance's schedule.** The one thing my brief asked for and the one thing I could not get. A community index is precisely where a small volunteer-run programme's **days and times** get transcribed, because the index interviews the operator; the operator's own Wix site has an empty "Upcoming Sessions" block. **The 76%-of-records measurement bites here in its exact form: this programme's operational detail exists only in someone's eligibility/description prose, and the place that prose lived is now off-limits.**
2. **Durham Steelhawks Sledge Hockey and Durham Attack Volleyball.** Both have **no website at all** in the ParaSport registry (Facebook-only / nothing). A body with no website is *definitionally* an index-only body. **These two are the shape of record the ban makes unreachable**, and my "unresolved" on them is weaker than it would have been six months ago. I did **not** substitute a guess.
3. **The non-DDSB/DCDSB price for TR in Summer**, and **Abilities Centre camp fees** — both are the kind of operational field an index normalises into a "Fees" column and that a first-party page leaves inside a registration flow.
**Mitigation actually used:** `centraleasthealthline.ca` **probed and LOADED-OK** (200, 17,635 b) and available as the replacement instrument — **but I did not need to enumerate it**, because all four items closed first-party. It is recorded here as verified-reachable for whoever does need it. **⭐ And I found a replacement the brief did not list: `parasportontario.ca/clubs` (see below) is a province-wide adapted-sport club directory that is fully `curl`-enumerable, free of search cost, and completely unaffected by the ban.**

## ⚠ `durhamregion.com` — not attempted
Known unreachable by this user agent; per my brief I did not spend time on it. **Recall loss inherited, not measured by me.** It would most plausibly have cost me the Oshawa Kicks story (a local-paper item on a programme ending is exactly the artifact that would settle it) and any coverage of the WMBA/DRCB merger.

## Sources and probes — everything, including the empty ones

### SportsEngine (Oshawa Kicks, Pickering FC)
| probe | result |
|---|---|
| `oshawakicks.com/` | **200, 12,260 b** — the JS shell a prior agent saw. Nav-only; text is mission prose. **Correctly read as a shell, wrongly generalised to the site.** |
| `oshawakicks.com/robots.txt` | 200 — Content-Signals preamble, no relevant disallow |
| **`oshawakicks.com/sitemap.xml`** | ⭐ **200 — 204 URLs, complete, unpaginated.** THE key that opened everything |
| `oshawakicks.com/page/show/3105749-available-programs` | 200, 10,315 b — six programmes, no adapted stream |
| `…/8788105-community-programs` | 200, 10,152 b — Walking Soccer, Newcomers, Soccer In Schools, 5K/2K. No adapted stream |
| `…/3105839-outdoor-league` | 200, 12,965 b — 2026 season, birth-year rows 2023→2013/2012 only |
| `…/3952167-funding-assistance` | 200, 11,231 b — Their Opportunity; **no disability hook** |
| `…/3105836-recreational`, `…/7264416-grassroots-programs`, `…/8387047-frequently-asked-questions` | 200 — the only `abilit` hits are the mission line *"all ages and abilities"*. **Inclusion prose, no programme** |
| `…/news_article/show/1363273-…-transition-to-playmetrics` | 200 — dated **07/02/26**, platform migration |
| `…/news_article/show/1353726-2026-outdoor-rec-…` | 200 — dated **01/19/26**, no adapted stream named |
| **`oshawakicks.com/allabilities`** | ⚠⚠ **200, 3,298 b — AND IT IS A SPORTSENGINE SIGN-IN PAGE.** `<title>SportsEngine \| Sign In Step 1</title>`. **The cleanest blocked-200 of the run** |
| `oshawakicks.com/all-abilities` | **404**, 1,910 b |
| `oshawakicks.com/2015-all-abilities-league/` | **404**, 1,947 b live |
| **Wayback CDX** `oshawakicks.com*` (3,910 collapsed rows) | dated the whole story — see below |
| **`pickeringfc.ca/sitemap.xml`** | ⭐ **200 — 301 URLs**, exposing a **ten-page All Abilities section** |
| 12 × `pickeringfc.ca/page/show/*` | **all 200**, 9,761–13,500 b, **all with real article prose** |

### Wayback CDX (`curl`, no search budget)
- `oshawakicks.com/allabilities` → **one capture, `20250316091815`, 200.** Fetched with the `id_` (raw) flag: **200, 34,025 b**, full 2025 programme page. **Source of every Oshawa Kicks quote.**
- `oshawakicks.com/2015-all-abilities-league/` → `20160407085314`, `20160817081353`, both 200. **The programme existed in 2015.**
- ⚠ **CDX has NO `page/show/*` capture from 2024 onward** — so Wayback can bound the removal only as *"present 2025-03-16, absent from the live 2026 site."* Said plainly rather than implied more precisely.
- Also surfaced from CDX: `/page/show/3203277-oshawa-kicks-and-special-olympics-ontario` and `/page/show/3203228-frank-sobil-spring-classic-special-olympics` (2017, both 200; **404 live**). **An Oshawa Kicks × Special Olympics Ontario relationship. NOT settled — a lead, not a finding.**

### Wix (Born This Way Dance)
| probe | result |
|---|---|
| `danceinclusionprog.wixsite.com/mysite` | 200, 132,529 b |
| **`grep '"title":"…","pageUriSEO":"…"'` on that body** | ⭐ the whole **label→slug** table. `"title":"Our Classes","pageUriSEO":"book-online"` — **the answer, for free** |
| `/mysite/pages-sitemap.xml` | 200, 7 URLs — **`/book-online` IS in it.** `06_snowball`'s "not in the sitemap" was a slug-vs-label miss, not a missing page |
| **`/mysite/book-online`** | ⭐ **200, 161,556 b** — four classes, prices, tag lines |
| `/mysite/service-page/intermediate-movement` | 200, 163,622 b |
| `/service-page/little-movers`, `/elementary-movers`, `/teen-and-adult-movement` | ⚠ **404 ×3 — slug trap.** Live slugs carry a `-1` suffix. **A guessed slug 404 reads as "class discontinued"** |

### Abilities Centre (`abilitiescentre.org` — ASP.NET)
`/` 200 (redirects to `/home`) · **`/wp-json/` 404 with a 39,397-byte full-chrome body** (status-vs-body trap) · **`/sitemap` (no extension) 200, 53,230 b, ~140 URLs** — one call, replaced a search.
**23 pages fetched, all HTTP 200, all bodies read past the navigation:** `/support-us/membership/membership-assistance-program` (44,031) · `/classes-schedules/membership-assistance-program` (44,304 — **same body, duplicate path**) · `/classes-schedules` (48,678) · `/programs/therapeutic-recreation` (47,863) · the six TR sub-pages (41,087–42,050) · `/programs/sport-rec` (48,781) · `/programs/sport-rec/camps` (53,849) · `/kinball` (41,298) · `/wheelchairbasketball` (41,174) · `/physical-literacy` (42,078) · `/programs/post-rehabilitation-(1)` (45,147) · `/facilities/sensory-room` (41,194) · `/facilities/neurochangers/specialty-therapies` (41,875) · `/facilities/rentals` (42,224) · `/programs/thrive` (41,860) · `/programs/thrive/employabilities-1` (42,901) · `/programs/thrive/connect-2-work-(2)` (41,232) · `/programs/thrive/connect-2-work-(2)/connect-2-work-(1)` (41,412) · `/…/program-partners` (40,999) · `/support-us/membership` (**12,870 b — a stub, the real content is at `/classes-schedules`**) · `/news` (**82,600 b, JS-only, NOT SOLVED**).
⚠ **METHOD NOTE, and it is a measured hazard:** these pages are **~41–48 KB of which ~35 KB is the navigation tree.** A byte-floor or keyword check passes a page whose article you never located, and the nav *names every programme*, so a naive text-grep produces confident quotes that are **menu labels, not content.** I stripped nav mechanically (article = everything between the LAST occurrence of `Become a member` and `1 Jim Flaherty Street`) and every quote in the findings file is from the article.

### ParaSport Ontario — the registry leg
`parasportontario.ca/sitemap.xml` **404** (5,762 b full-chrome) · `/wp-json/wp/v2/types` **404** (Joomla, not WP) · `/` 200, 99,348 b → path list → **`/clubs` 200, 326,069 b, the ENTIRE directory in one call.** 8 Durham clubs + 8 detail pages fetched (67,224–99,715 b), all 200.

### Own-site legs run against the registry's Durham clubs (the "necessary but not sufficient" rule, applied)
| probe | result |
|---|---|
| `durhamrowing.com/para-rowing` (the registry's own link) | **404** |
| `durhamrowing.com/sitemap.xml` → `pages-sitemap.xml` | 200, `lastmod 2026-05-04`, **11 pages, no para page** → **verified absence** |
| `durhamdragonsathletics.ca` | 200, 190,549 b — **inclusion prose only** → refuted |
| `pickeringrouge.ca` | 200, 23,671 b — **inclusion prose only** → refuted |
| `whitbyminorbaseball.goalline.ca` (registry's link) | ⚠ **200, 23,043 b — redirects to the STACK SPORTS CORPORATE HOMEPAGE.** Blocked-200: right status, big body, wrong site |
| `whitbyminorbaseball.com` | **200 but 114 bytes** — a near-empty body. Another status-vs-body case |
| `whitbybaseball.ca` | 200, 18,208 b — **the live WMBA site**, nav names Challenger |
| `whitbybaseball.ca/challenger-baseball` | ⚠ **HTTP 500** (75 b) |
| same via **`r.jina.ai/https://…`** | ⚠ **also 500** — *"Target URL returned error 500"*. **Two independent clients ⇒ origin error, NOT bot-blocking.** The brief's distinction, applied |
| `whitbybaseball.ca/pages-sitemap.xml` | **500** |
| `whitbybaseball.ca/sitemap.xml` | **200, 125,334 b** |
| **`whitbybaseball.ca/content/challenger-baseball`** | ⭐ **200, 16,245 b** — the real path, recovered from the nav `href` (`/content/` prefix). **Durham Region Challenger Baseball, first-party** |
| `centraleasthealthline.ca` | 200, 17,635 b — **probed and reachable; not enumerated (not needed)** |

## Verified absences — grain, method, source
1. **Oshawa Kicks Soccer Club does not offer an All Abilities / adapted programme in its 2026 season.**
   **Grain:** that one club's own published programme set, today. **Method:** complete `sitemap.xml` enumeration (204 URLs, no adapted slug) + first-party read of `/available-programs`, `/outdoor-league` (birth-year rows only) and `/community-programs` + the club's own dated 2026 registration announcement. **Three legs, all first-party.**
   ⚠ **NOT a phone confirmation, and I say so.** ⚠ **AND IT IS AN ABSENCE AGAINST A LIVE 200** — `/allabilities` still returns 200 (a SportsEngine login). ⚠ **AND two third parties (Grandview Kids, ParaSport Ontario) still assert the programme** — both stale, and the ParaSport blurb is verbatim the club's own mission line, i.e. self-submitted. ⚠ **AND a PlayMetrics migration is in flight (announced 07/02/26)**, so per the brief's relaunch rule a future 404 here will mean "moved", not "ended". **This is a strong absence that a single phone call should still close.**
2. **Durham Rowing Club publishes no para-rowing programme.** **Grain:** that club's complete Wix `pages-sitemap.xml` (11 pages, `lastmod 2026-05-04`). **Method:** sitemap enumeration + direct fetch of the registry's own link. **This REFUTES the ParaSport Ontario registry**, whose `durhamrowing.com/para-rowing` link 404s.
3. **Durham Dragons Athletics and Pickering Rouge Canoe Club publish no adapted/disability-specific programme.** **Grain:** each club's own site. Both carry *inclusion prose* only. **Same shape as `06_snowball`'s Wake Robin Farm / Whitby Yacht Club refutations — three agents have now measured that the "adapted sport" lists in this region carry mainstream clubs whose own sites do not support the listing.** ⚠ **Para-canoe is a Paralympic discipline; Pickering Rouge deserves a call before being written off.**
4. **Born This Way Dance publishes NO class schedule** — no day, no time, no next-session date, no year. **Grain:** the site's complete 7-page sitemap plus the Bookings page and all four service pages. **Method:** full enumeration + read. **This is an absence of DATA, not a failed render** — the distinction my brief asked me to classify, and it is the honest answer to "get the schedule".
5. **Abilities Centre publishes no non-DDSB/DCDSB price for TR in Summer**, and **no assisted (MAP) membership rate.** **Grain:** the TR page's own fee table and the MAP + `/classes-schedules` pages. Both are named gaps, not inferences.
6. **Abilities Centre's `/facilities/rentals` names no third-party programme partner.** **Grain:** that page. **Method:** first-party read. Relevant because the rentals page is exactly where the Lacrossing Barriers correction came from on a sister page — here it yields nothing, so the venue leg is genuinely empty rather than unswept.

## Blockers, and how each was cleared (or not)
| blocker | outcome |
|---|---|
| SportsEngine "JS shell" (2 sites) | ⭐ **CLEARED — `sitemap.xml` + `page/show`, no browser.** Prior finding refuted |
| Wix "Our Classes" tab | ⭐ **CLEARED — menu label ≠ slug; `pageUriSEO` grep on the home page** |
| Wix service-page slugs | ⭐ **CLEARED — take hrefs from the listing; guessed slugs 404** |
| `abilitiescentre.org` not WordPress | ⭐ **CLEARED — `/sitemap` with no extension** |
| Abilities Centre nav-vs-article | ⭐ **CLEARED — mechanical nav strip; every quote from the article** |
| PFC staff e-mails JS-obfuscated | ⭐ **CLEARED — rendered text says *"Sorry, you need Javascript on to email me"* but the `mailto:` hrefs survive in the raw HTML.** Recovered `allabilities@pickeringfc.ca` |
| `parasportontario.ca` 404s on sitemap + wp-json | ⭐ **CLEARED — `/clubs` renders the whole directory** |
| `whitbybaseball.ca/challenger-baseball` 500 | ⭐ **CLEARED — real path is `/content/challenger-baseball`**; 500 confirmed as origin (jina reproduced it) |
| `whitbyminorbaseball.goalline.ca` → Stack Sports | ⭐ **CLEARED — found the live successor at `whitbybaseball.ca`** |
| **`abilitiescentre.org/news`** | ⛔ **NOT SOLVED.** 200, 82,600 b, body = *"News / Category / All news / Load More"*. **JS-only, no REST route found.** Cost me nothing (currency came from dated fee tables) but it is the one surface still closed |
| **Born This Way class schedule** | ⛔ **NOT SOLVED — because it does not exist as published data.** Classified as an absence, not a blocker |
| `hoofersperformingarts` (Born This Way's HOST) | ⛔ **NOT WALKED.** Flagged in the findings as the most likely place the schedule lives |

## Instruments that should join the standing list
1. ⭐ **SportsEngine `sitemap.xml` + `/page/show/<id>-<slug>`.** Every SportsEngine/Ngin club site. Complete, unpaginated, server-rendered, `Page Updated on:` dates for free, zero search cost. **SportsEngine is the dominant youth-sport CMS in Ontario — this generalises to every future area.**
2. ⭐ **`parasportontario.ca/clubs`** — province-wide adapted-sport club directory, fully `curl`-enumerable, per-club "Disability Specific" tags, detail pages with own-site links and named contacts. **Unaffected by the 211 ban.** ⚠ **Registry rules apply: STRONG for existence, WEAK for currency — 3 of its 8 Durham records were stale or dead when checked.**
3. ⭐ **Wix label→slug recovery:** `curl` the root and `grep -oE '"title":"[^"]*","pageUriSEO":"[^"]*"'`. Turns "the tab won't render" into a one-call lookup, and exposes pages whose menu label differs from their slug.
4. ⭐ **JS-obfuscated e-mail directories:** the *rendered* text says "you need Javascript"; the `mailto:` hrefs are usually still in the raw HTML. `grep -ohE 'mailto:[^"]+'`.

## New blocked-200 variants measured in THIS run — four, and one is new to the wave
The brief listed four measured variants; here are the ones I hit, so the count keeps rising:
1. ⭐⭐ **NEW — the PLATFORM SIGN-IN page.** `oshawakicks.com/allabilities` → 200, 3,298 b, a SportsEngine login form. **Not a block page, not a 404, not an interstitial — a legitimate page of a different application.** It clears a byte floor, clears a block-string check, and makes a dead programme look live.
2. **The WRONG-SITE redirect.** `whitbyminorbaseball.goalline.ca` → 200, 23,043 b of **Stack Sports corporate marketing**. Big body, real content, wrong organisation entirely — the hardest kind to catch automatically because every heuristic passes.
3. **The full-chrome 404.** `abilitiescentre.org/wp-json/` → 404 with **39,397 b**; `parasportontario.ca/sitemap.xml` → 404 with **5,762 b**. (Matches `06_snowball`'s Autism Ontario 54,995-byte 404.)
4. **The near-empty 200.** `whitbyminorbaseball.com` → **200 with 114 bytes.**
5. **The nav-only partial render, at scale.** `abilitiescentre.org/news` → **200, 82,600 b, zero articles**; and every Abilities Centre page is ~75–85% navigation. **The nav names every programme, so a text-grep for a programme name succeeds on a page that does not contain it.**
**The through-line: on this run, HTTP status predicted content correctly in roughly half the interesting cases. Verify by the presence of the thing you came for.**

## Corrections to prior findings files (both sides quoted, per the rule)
1. **`06_snowball_hunt.md`:** *"Oshawa Kicks / Pickering FC — SportsEngine JS shells. **NOT SOLVED by fetch.**… Needs a browser."* → **Refuted.** Both solved by `curl` + `sitemap.xml`; no browser used anywhere in this run.
2. **`06_snowball_hunt.md`:** *"Born This Way **'Our Classes' tab** — **NOT SOLVED** — **not in the sitemap**, did not render to a fetch."* → **Half refuted:** it **is** in the sitemap, as `/book-online`; the miss was label-vs-slug. **The schedule is still not obtained — because it is not published.**
3. **`06_snowball.md` on Born This Way price:** *"Our classes are **$10.00 per half hour class and $13.00 per 45 minute class**"* (FAQ) vs. the booking page's **flat $80 per class-level**. ⚠ **NOT RESOLVED FROM ONE SIDE. Both quoted in the findings file; ship neither as "the price."**
4. **`06_snowball.md` on Born This Way ages:** *"we have **three levels** of classes"* (FAQ) → the live booking page lists **FOUR**, and the fourth is **"Teen and Adult Movement."** The FAQ is stale and **the programme is not children-only.**
5. **`06_snowball.md` on Born This Way's address:** recorded 66 Russett Ave. as the programme's address → it is **Hoofers Performing Arts**, a third-party host studio. **A host the sweep had not identified.**
6. **`06_snowball.md` on Thrive:** *"'All abilities' is inclusion prose — eligibility not read to the bottom; treat as a strong lead."* → **The eligibility IS published, one page deeper: *"all participants must be registered with Developmental Services Ontario."*** The tightest gate in the Abilities Centre catalogue, and the lead is now closed.
7. **`06_snowball.md` on Oshawa Kicks:** *"this stays a LEAD — but note two independent third parties assert an all-abilities stream, which is stronger than either alone."* → **Both third parties are stale.** Two independent sources agreeing is **not** currency evidence when both are self-submitted or curated registry records. **The 404 was the true signal.**
8. **`06_snowball.md`'s Abilities Centre block** is confirmed on every point I re-checked (TR in Summer's four blocks, the MAP proof list, wheelchair basketball, Lacrossing Barriers) — **and extended with: Wheelchair Rugby, Sportsmania, Summer Camp + its 1:1 policy, Thrive's DSO gate, Community Connections ($1,600), the full post-rehab condition list, the membership fee table, and the Sensory Room access rule.** ⚠ It gave the Sport & Rec programmes without prices; **the Fall 2026 fee table is now on file.**

## Leads named and NOT walked (so nobody re-derives them)
- **`hoofersperformingarts`** — Born This Way's host studio. **Most likely publisher of the missing schedule.**
- **Durham Steelhawks Sledge Hockey** (Facebook-only) and **Durham Attack Volleyball** (no site in the registry) — both **need the phone or an index**, i.e. both are where the 211 ban bites.
- **Oshawa Kicks × Special Olympics Ontario** — two 2017 pages, both 404 live. Whether SOO soccer still runs in Oshawa is **unsettled**.
- **Sport Durham / Their Opportunity first-party pages** for the **Parasport Games Legacy Fund Grant** — I have it only second-party (from PFC) and its host page is dated 2024-06-26. **Must be closed before that fund ships.**
- **"My MS Family"** — an Abilities Centre Program Partner, an unusual name, unswept.
- **`abilitiescentre.org/news`** — needs a browser or the endpoint.
- **Abilities Centre camp fees** — behind per-week registration links.
- ⚠ **`parasportontario.ca/clubs` was enumerated for DURHAM ONLY.** The directory is province-wide and I read ~460 club rows to pull 8. **Every other area in this expansion has clubs in it that nobody has looked at.** Recommend to the pool as a cross-area instrument, not a Durham one.
