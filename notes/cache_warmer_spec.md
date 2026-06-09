# Antonio — Cache Warmer: requirements spec

**Date:** 2026-06-09
**Status:** Requirements only — NOT built yet. Captures what to build and the owner's control requirements before any code. Cost rationale lives in `notes/cost_of_delivery.md`.

---

## Purpose

Hold the shared 212K system-prefix cache **warm** during beta testing windows so that:
1. The **first** response of a session is snappy (no multi-second cold-write wait while 212K tokens prefill) — the main reason, for beta trust.
2. Scattered testers don't each trigger a ~$2.15 cold write.

A keep-alive "ping" refreshes the 1-hour TTL. One ping covers **all** users (the prefix is shared).

---

## Mechanism

- A **`max_tokens: 0` prefill** call to Opus 4.8 with the **byte-identical 212K system prefix + `cache_control`**. This writes/refreshes the cache and bills **zero output tokens** (~$0.11 when warm, ~$2.12 when cold). NOT a dummy chat question (that would also pay for a generation).
- Cannot reuse `web/app/api/chat/route.ts` — `max_tokens: 0` is incompatible with streaming/thinking. Needs a separate minimal route that sends the same prefix from `web/lib/context.ts` `assembleSystemPrompt()` so the cache key matches. (Toggling thinking off is fine — the 212K prefix lives in the "system" cache tier, which survives thinking on/off.)

---

## Requirements

### R1 — Controllable on/off state (MUST)
- A single persisted **enabled** flag: `on` | `off`.
- The owner can **set** it and **read** it at any time.
- Default: **off**.

### R2 — Two control channels (MUST)
- **Command:** the owner says "turn it on/off" (Claude runs it) **and/or** runs a small script (e.g. `npm run warmer:on` / `warmer:off`).
- **Status:** the owner can see current state at any time (e.g. `npm run warmer:status`, or just ask).

### R3 — Scheduling: calendar-style on/off (PHASE 2 — NOT in V1)
- **Deferred — not part of the first version.** V1 ships manual on/off only (R1 + R2).
- When built: a **recurring daily window of 08:00–22:00 America/Toronto**, and/or explicit one-off **on at date+time / off at date+time** transitions.
- Effective state is computed from the schedule, with a **manual override** that wins.
- **Must NOT run unconditionally every day** — explicit control is the point.

### R4 — Cost safety (MUST)
- When state is **off**, the warmer is **$0** — the endpoint no-ops before any model call.
- The warm endpoint is **protected by a secret token** so randoms can't trigger paid calls.

### R5 — Observability (SHOULD)
- Log each ping (timestamp, effective state, action taken, cache hit vs write) so we can verify it's working and what it costs. Reuse Neon.

---

## Proposed design (for approval — not built)

- **State store:** a one-row Neon table `warmer_state` (`enabled bool`, `mode` = `manual`|`scheduled`, optional `window`/`on_until` fields, `updated_at`, `note`). Settable/queryable without a redeploy.
- **Endpoint:** `GET /api/warm?token=…` — reads `warmer_state`, computes effective on/off (manual override → schedule → timezone), and if **on** runs the `max_tokens:0` prefill; logs the result. If **off**, returns immediately, $0.
- **Control:** npm scripts `warmer:status` / `warmer:on` / `warmer:off` (+ `warmer:schedule …` in phase 2), runnable by the owner or by Claude on command. (A tiny admin page is possible later but not required.)
- **Scheduler:** a **free external pinger** (cron-job.org / UptimeRobot) hits `/api/warm` every ~50 min (safely under the 60-min TTL). It can run 24/7 or work-hours — the **endpoint's state flag is what actually gates spend**, so the external cadence just needs to be frequent enough. (Vercel's own cron on Hobby is frequency-limited and can't do every-50-min.)

---

## Decisions (locked 2026-06-09)

1. **Control surface:** **npm scripts** (`warmer:status` / `warmer:on` / `warmer:off`) as the canonical, standalone control, **+ Claude can run them on command**. Both operate the same Neon flag. (No admin page in V1.)
2. **V1 scope:** **manual on/off only (R1 + R2)**. Scheduling (R3) is deferred to a later version.
3. **Window + cadence (phase 2 only):** when scheduled, **08:00–22:00**; external pinger every ~50 min (gated by the state flag).
4. **Timezone:** **America/Toronto**.
5. **Default state:** **off** — nothing spends until explicitly turned on.

## V1 build scope (when approved)

- Neon `warmer_state` (single-row: `enabled` bool, `updated_at`, `note`), default `enabled=false`.
- `GET /api/warm?token=…` — reads `enabled`; if true, runs the `max_tokens:0` prefill with the shared 212K system prefix and logs the result; if false, no-ops ($0).
- npm scripts `warmer:status` / `warmer:on` / `warmer:off` (thin CLIs over the Neon flag), runnable by the owner or by Claude.
- External pinger (cron-job.org) hitting `/api/warm` every ~50 min, 24/7 — the **flag** gates spend, so cadence just needs to stay under the 60-min TTL.
- Default off; turn on before a testing window, off after. Scheduling (R3) layers on later without changing this core.

---

## Cost (reference)

~$0.11 per warm ping; ~$3.80/day to cover 8am–10pm (1 morning write + ~16 reads). Off = $0. Full model in `notes/cost_of_delivery.md`.
