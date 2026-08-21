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
