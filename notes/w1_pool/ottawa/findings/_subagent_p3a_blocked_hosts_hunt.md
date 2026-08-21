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
