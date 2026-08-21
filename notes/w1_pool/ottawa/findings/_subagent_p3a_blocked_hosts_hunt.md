# P3A — Blocked-host crack: hunt record

Agent: `_subagent_p3a_blocked_hosts` (Opus, claude-opus-5). Sub-agents spawned: NONE (forbidden by task).
Started 2026-08-21. File written BEFORE any research.

## Self-imposed truncation (declared up front)
- **WebSearch cap: 25 calls, self-imposed** per task instruction. The ~200-call WebSearch ceiling
  is per AGENT-TREE and shared with the parent. **This self-imposed cap IS a truncation** and is
  recorded here beside the tree ceiling.
- I ran out of search: _(to be filled at end)_

## Per-host disposition
_(none yet)_

## INTERIM 1 (progress save)
- swchc.on.ca: CRACKED. Apex has a cert-name mismatch AND 404s; **`https://www.swchc.on.ca` with browser-header `curl --compressed` returns 200 / 211,607 b, no `-k` needed.** Wix.
- grandirensemble.ca: CRACKED. Redirect loop broken by a **cookie jar (`-c/-b`)** — 200 / 59,314 b at `/landing/`. WordPress; `wp-json` open.
  - wp/v2/types BEFORE pages paid off: pages x-wp-total 44, but custom types `nos_emplacements` (42) and `ressources` (23) held the EarlyON locations and the parent resources.
- globalchildcare.org: NOT a block — the 114-b stub is a JS redirect to `/lander` → `forsale.godaddy.com/forsale/globalchildcare.org`. **Domain is PARKED AND FOR SALE.**
- nrocrc.org: browser-header curl still 403 — body is a Cloudflare `Just a moment...` JS challenge (CSP names challenges.cloudflare.com). Needs a real browser.
- centretownchc.org: CRACKED by browser-header curl (200 / 288,554 b) — Wix.
- Wix program lists (the "See More" JS walls) cracked WITHOUT a browser via `**/sitemap.xml` → `dynamic-programs_p_<guid>_0_5000-sitemap.xml`**: SWCHC 64 program pages, Centretown CHC 48 program pages. **Both orgs were recorded as ABSENCES (pool O250, O251) off a pass that never saw these lists.**

## INTERIM 2
- **nrocrc.org CRACKED — client that worked: `https://r.jina.ai/https://nrocrc.org`.** Browser-header curl still 403s (Cloudflare `Just a moment...` JS interstitial); so does `www.`, `/wp-json/`, `/sitemap_index.xml`. jina reads it clean, INCLUDING `wp-json` (`r.jina.ai/https://nrocrc.org/wp-json/wp/v2/pages?...`). No real browser needed.
  - Site was **RELAUNCHED**: every one of its 26 pages has `modified` between 2026-07-31 and 2026-08-18. Yoast SEO v28.3, custom types `service` / `news` / `story` (`service` is EMPTY — 0 records — so `wp/v2/pages` was in fact complete here, but only because I checked `types` first).
  - **⚠ NAV-ONLY PARTIAL RENDER measured on this host, exactly as briefed.** `/children/`, `/youth/`, `/adult/`, `/seniors-services/` each returned ~7,900–8,000 b — LARGER than the real-content pages `/wrap-around-support/` (1,771 b) and `/partner-programs/` (2,748 b). Size was inversely correlated with content. The article was present but BELOW ~2,600 chars of nav; reading only the head of the response would have recorded four false absences. And `wp/v2/pages?_fields=content` returns **content length 0** for all of them (block-theme templates), so REST was the wrong instrument and the proxy the right one.
- **CORD affiliate list CRACKED — client that worked: `r.jina.ai`.** The 31,584-b/1,148-b-text page yields 16,703 b of markdown through jina, and the member list is present as 66 logo links with usable alt text. Extracted in full. No browser needed.
- **globalchildcare.org: NOT bot-blocking. The domain is PARKED FOR SALE** (`/lander` → `forsale.godaddy.com/forsale/globalchildcare.org`). `www.` is the same 114-b stub.

---

# FINAL HUNT RECORD

## Per-host disposition — all seven

| # | Host | Verdict | Client that WORKED | Clients that FAILED |
|---|---|---|---|---|
| 1 | `nrocrc.org` | **CRACKED** | **`r.jina.ai/https://nrocrc.org…`** — including its `wp-json` | bare curl 403; **browser-header curl 403**; `www.` 403; `/wp-json/` 403; `/sitemap_index.xml` 403. Body = Cloudflare `Just a moment...` JS interstitial |
| 2 | `swchc.on.ca` | **CRACKED** | **browser-header `curl --compressed` on `https://www.swchc.on.ca`** (200 / 211,607 b) | apex `https://swchc.on.ca` = TLS cert **name** mismatch; with `-k` it is a **404**, and `http://` is a 404 too. The apex is a dead vhost, not a blocked one — **`www` was the whole fix; `-k` was never needed** |
| 3 | `grandirensemble.ca` | **CRACKED** | **browser-header curl + a COOKIE JAR (`-c/-b`)** → 200 / 59,314 b at `/landing/` | plain `-L` = 50-redirect loop. `--max-redirs 0` showed why: every hop issues a fresh `PHPSESSID` and `Location: /landing/` — a session cookie the client was not carrying. `/fr/` = HTTP 500 |
| 4 | `globalchildcare.org` | **NOT A BLOCK — WRONG DOMAIN** | n/a | 114-b stub is `window.location.href="/lander"` → `forsale.godaddy.com`. **Parked and for sale.** Wayback CDX: this domain was an unrelated international charity (Sudan/Kenya/Romania/Tanzania pages, 2004); last real capture 2021-12-02, and 2025-07-19 returns statuscode `-`. **The real Ottawa operator is `gccs.ca`** |
| 5 | Centrepointe Child Care / EarlyON | **RESOLVED** | 1 WebSearch → **`centrepointechildcareservices.com`**, then its `wp-json` | direct domain guesses `centrepointechildcare.ca` / `.com` all failed to resolve (`000`). Domain probing was the wrong instrument; the registry/search was right |
| 6 | `centretownchc.org` | **CRACKED** | **browser-header curl** (200 / 288,554 b) + **`/sitemap.xml` → `dynamic-programs_…-sitemap.xml`** for the JS-walled catalogue | the "See More" program lists never render into HTML — but they did not need a browser |
| 7 | `raredisorders.ca/…/affiliate-member-list` | **CRACKED** | **`r.jina.ai`** — 31,584 b / 1,148 b of text becomes 16,703 b of markdown carrying all 66 member logo-links with usable alt text | browser-header curl returns the same text-poor 200 |

**A real browser (Chrome MCP) was NOT needed for any of the seven.** Two proxies (`r.jina.ai`) and three cheap client variations (browser headers, `www` vs apex, a cookie jar) plus two sitemap/REST enumerations did all of it. Recorded because the cheap ladder is worth trying before the expensive rung.

## Techniques worth reusing
1. **Wix's JS-walled list is published in its sitemap.** `/sitemap.xml` is a sitemap INDEX; the dynamic collections appear as `dynamic-<collection>_p_<guid>_0_5000-sitemap.xml`. Recovered 64 SWCHC programs, 48 Centretown programs, 39 GCCS pages with zero browser and zero WebSearch. The `lastmod` on that sitemap is a free currency signal (SWCHC 2026-07-24, Centretown 2026-08-18, GCCS 2026-08-20).
2. **`wp/v2/types` BEFORE `wp/v2/pages` paid off on grandirensemble.ca**, exactly as the measured trap predicted: `x-wp-total: 44` for pages, but custom types `nos_emplacements` (42) and `ressources` (23) held the EarlyON location set and the First Words material. It also earned its keep NEGATIVELY twice — nrocrc's `service` type exists but is empty (0 records), and Centrepointe has no service-bearing custom type — which is what makes those two page-count absences safe to assert.
3. **`r.jina.ai` proxies `wp-json` too.** `r.jina.ai/https://nrocrc.org/wp-json/wp/v2/pages?per_page=100&_fields=…` returns the JSON through a WAF that 403s the shell on the same path.

## ⚠ NAV-ONLY PARTIAL RENDER — measured again, on nrocrc.org
The briefed trap fired on this host and **size was INVERSELY correlated with content**:

| URL | bytes | real content? |
|---|---|---|
| `/children/` | 8,024 | yes, but only after ~2,600 chars of nav |
| `/youth/` | 7,925 | same |
| `/adult/` | 7,894 | same |
| `/seniors-services/` | 7,678 | same |
| `/wrap-around-support/` | **1,771** | **yes, immediately** |
| `/partner-programs/` | **2,748** | **yes, immediately** |

Reading only the head of the four big responses would have produced four false absences on the largest files. Worse, the obvious REST fallback is a trap of its own here: `wp/v2/pages?_fields=content` returns **`content` length 0** for every one of those pages (block-theme templates), so an agent that "verified via the API" would have concluded the pages were empty. **Verified by the presence of the content I came for, and quoted it.**

## Every source and query, including the empty ones
- Direct probes (no WebSearch): `nrocrc.org` (apex/www/wp-json/sitemap_index — all 403), `swchc.on.ca` (apex TLS-fail, apex `-k` 404, http 404, **www 200**), `grandirensemble.ca` (loop, `/landing/` loop, `www` 301, `/fr/` 500, `robots.txt` 200, `sitemap_index.xml` 404, **`wp-json` 200**), `globalchildcare.org` (114-b stub, `/lander` → GoDaddy for-sale, `www` same stub), `centretownchc.org` (200), `raredisorders.ca` (200 text-poor).
- Domain guesses that returned nothing (`000`, no DNS): `globalchildcareservices.ca`, `globalchildcareservices.org`, `globalchildcare.ca`, `www.globalchildcareservices.ca`, `centrepointechildcare.ca`, `centrepointechildcare.com`. **`centrepointe.ca` resolved (200/16,788 b) but is an unrelated site.** Recorded because "the next step after a failed domain probe is a REGISTRY, not another domain probe" — I broke that rule for six probes before obeying it.
- Wayback CDX: `globalchildcare.org` domain-match (40 rows) and apex last-8 captures — dated the disappearance. `nrocrc.org` domain-match (60 rows) — confirmed a live pre-relaunch history and that the 403 is new, not death.
- Enumerations read in full: SWCHC 64 program pages; Centretown CHC 48 program pages (112 pages, ~103 MB fetched — 1 fetch failed, `swchc.on.ca/programs/craving-change`, HTTP/2 INTERNAL_ERROR, not retried, out of scope); GCCS 39 pages; Centrepointe 54 pages; NROCRC 26 pages; grandirensemble 44 pages + 23 `ressources` + 42 `nos_emplacements`; CORD 65 affiliate sites.
- WebSearch calls: **2 only.** (a) `"Global Child Care Services" Ottawa Ontario EarlyON` → `gccs.ca`. (b) `"Centrepointe" child care EarlyON Ottawa Ontario Nepean` → `centrepointechildcareservices.com`. Both queries carried "Ontario" per the rule.
- Empty / negative results worth recording: `gccs.ca/wp-json/wp/v2/types` = 404 and `sitemap_index.xml` = 400 (it is Wix, not WordPress — the wrong instrument, corrected to `/sitemap.xml`); `haecanada.org/contact-us/` = 404 (moved, not dead — address recovered from the 404 page's own footer); `https://wwww.gauchercanada.ca/` = **0 bytes, a four-`w` typo published on CORD's own page**, unresolved; grandirensemble `wp/v2/pages?search=on y va` returned the ON y va page with **empty `content`** (page-builder), so the REST search was not usable for that page's prose.

## Sub-agents
**NONE.** My task forbade spawning any, and I spawned none.

## Budget and truncation
- **Self-imposed cap: 25 WebSearch calls. USED: 2.** The cap is declared as a TRUNCATION alongside the ~200-call per-AGENT-TREE ceiling I share with the parent finder, but it did not bind — direct URL probing, sitemaps and `wp-json` carried the whole pass.
- **"I ran out of search": NO. I did not run out of search.** I used 2 of my 25 and 2 of the tree's ~200.
- Where I *am* truncated, and it is not the search budget:
  1. `www.diabetesottawa.ca/foot-care` (the Champlain Diabetes Chiropody operating partner) was never loaded — outside my seven hosts.
  2. Whether NROCRC is still a **funded** EarlyON operator, or only a venue, is unresolved (absence A4).
  3. Whether the City of Ottawa funds an **inclusion resource consultant** into the GCCS / Centrepointe EarlyON sites is a different grain and outside my scope — absences A1/A2 are operator-surface absences only and must not be read wider.
  4. `https://wwww.gauchercanada.ca/` unresolved (0 bytes, typo'd host on CORD's page).
  5. Of the 112 CHC program pages, I read every body but quoted prose from ~15; the rest were scanned by regex for disability terms. A verifier re-reading the ~20 short "NOBODY" pages (58 KB Wix shells with empty bodies) might find a paused-program note I skipped.

## Effort
Approximately **48 tool calls** (about 40 Bash, 2 WebSearch, 1 Read, 1 ToolSearch, plus commits folded into the Bash count). Roughly 35 minutes wall-clock, dominated by the 112-page CHC fetch and the 65-site CORD probe.
