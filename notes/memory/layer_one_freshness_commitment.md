---
name: layer-one-freshness-commitment
description: "Layer 1 is reviewed against authoritative sources at minimum quarterly and on event-driven triggers (policy announcements, budget cycles). This is an ongoing operational requirement, not a one-time data quality check. Citations stop being trustworthy without it."
metadata: 
  node_type: memory
  type: project
  originSessionId: 3db95e33-0a77-43ad-a562-667d7f619a6c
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
