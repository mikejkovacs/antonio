---
name: layer-one-freshness-commitment
description: "Layer 1 is reviewed against authoritative sources at minimum quarterly and on event-driven triggers. This is an ongoing operational requirement, not a one-time data-quality check. **✅ THE METHOD NOW EXISTS: runbook §8, filled 2026-10-01 (v1.17) — prioritization (CORE FIRST, measured), per-field cadence, the event-trigger register, gate consequence, capacity model, and cycle 1 scheduled.** ⚠ And it measured an uncomfortable truth: **exhaustive quarterly agent re-verification of 1,695 rows does NOT scale** (~420 rows/quarter at ~7,600 tokens each), so the commitment is currently met on the overdue tail only — 140 rows (8%) past 90 days as of 2026-10-01. The fix is to split it: a cheap automated universal check that says WHERE to look, plus targeted agent passes. Say which you are doing; do not imply full coverage."
metadata: 
  node_type: memory
  type: project
  originSessionId: 3db95e33-0a77-43ad-a562-667d7f619a6c
---

## ⚠ The operational reality, measured 2026-10-01 (session E2)

**The commitment is right and the arithmetic does not support meeting it exhaustively by hand.** Over
1,695 rows, a strict quarterly cycle is ~420 rows a quarter forever at ~7,600 agent tokens a row —
roughly two W2-sized verification efforts every three months, for data that mostly has not changed.

**State of the data that day:** 1,680 rows dated · **140 (8%) past the quarterly line** · 55 past 120
days · **0 past the 6-month staleness line** · oldest cohort 34 rows tied at 127 days, and it is the
census core (`prog_dtc`, `prog_dso`, `prog_passport_*`, `prog_cdb`, `prog_adp`, `prog_cdcp`…). 15
Ottawa rows carry **no** `last_verified_date` at all and are invisible to an oldest-first sort.

**The resolution, written into runbook §8.5–§8.6 — do not weaken the commitment, split it:**
1. a **cheap automated universal check** that runs often and says *where* to look — bot-block-aware URL
   liveness over all 2,283 URLs, PDF year-stamp drift, a rate-field date watch;
2. **expensive agent re-verification aimed only** where (1), a trigger, or a family's own logged turn
   points.

**And the counter-intuitive prioritization finding: refresh the CORE before any area.** The core's
median `last_verified_date` is **2026-06-15**; every slice's is August or September. The core is
simultaneously the oldest data in the system and the only data every family reads on every turn —
staleness cost is age × exposure. The instinct after an onboarding sprint is to refresh the areas you
just built, which are the freshest thing you have.

**Triggers outrank age.** A three-week-old row whose rate changed last Tuesday is wrong now. Also
measured: **one credible user report outranks a whole quarter of age** — the 2026-07 pass began as a
single forum thread and found real gaps.

---

**The commitment.** Layer 1 (the cobble data — programs, requirements, evidence types, joins) is reviewed against authoritative sources on a recurring cadence:

- **Minimum quarterly review** of every program row against its authoritative URL (Canada.ca for federal; Ontario.ca and program-specific sites for provincial).
- **Event-driven re-verification** on triggers: federal/provincial budget cycles, announced policy changes (e.g., the 2025 CDB-not-clawed-back announcement), program restructurings (e.g., the OAP 2024 reform), legislative changes.

**Why this is non-negotiable.** The product's trustworthiness rests on Layer 1 being correct. The cobble changes — ODSP rates rise annually with inflation; CDB amounts are indexed; eligibility thresholds shift; programs occasionally restructure. A V1 that ships with a static Layer 1 will quietly become wrong within months, and the user will not know — they'll just slowly lose trust in answers that used to be right.

**What this implies for the data model and operations.**

- Each program row should carry a `last_verified_date` and a `verified_against_url` field (URL is mostly captured already via `official_url`).
- The freshness cadence becomes an explicit operational artifact — a checklist or process, not "we'll get to it."
- When Layer 1 is updated, downstream consequences need to flow: derived views regenerate (automatic via build_views.py), any cached derivations are invalidated, the user-facing system surfaces "data updated as of [date]" if asked.
- If a row's `last_verified_date` is past the threshold (e.g., 6 months stale), answers grounded in that row should surface that staleness to the user — not refuse to answer, but be honest.

**How to apply.** When suggesting how V1 grounds answers, validates correctness, or handles citations, treat Layer 1 freshness as a hard requirement. Any architecture that doesn't include a freshness loop fails the reliability-over-polish ([[reliability-over-polish]]) bar. Trustworthy answers require trustworthy data, and trustworthy data requires verification on a cadence.
