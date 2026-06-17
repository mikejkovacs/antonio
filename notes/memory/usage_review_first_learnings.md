---
name: usage-review-first-learnings
description: "First review of LIVE logged conversations (Jun 4–16, notes/usage_review_2026-06-16.md): real organic usage IS here (≥3 confirmed beta users); newly-diagnosed orientation is the dominant live query shape; answer quality strong; voice primary. Follow-ups SHIPPED 2026-06-17: prompt v0.7.4 (3 fixes) + thread-grouping fix + 5 keepers."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8bfd7afa-0f8b-4dc0-b656-a0c5a1f4dbe0
---

First review of **live logged product conversations** (not interviews) — Jun 4–16, full writeup
[`notes/usage_review_2026-06-16.md`](notes/usage_review_2026-06-16.md). Companion to [[beta-calls-first-learnings]] (those were calls; this is real usage).

**Usage learnings:**
- **Real organic usage IS here — ≥3 confirmed beta users** (owner ground-truth: the Toronto 22yo-on-ODSP TTC parent, "Jeff", and **Leah**/Batten) alongside owner/Gabe self-tests. The strongest answer in the set was a real user (Leah's multi-turn POA thread).
- **Newly-diagnosed orientation is the DOMINANT live query shape** — early "what do I qualify for / where do I start" (13mo, 3yo, 4yo×2). Usage-validates JTBD A1 + "awareness precedes navigation." Implications: **positioning** (lead with that moment) + **answer design** (the DTC+OAP anchor pattern is what nails it).
- **Voice is the primary live input** (most sessions 🎙) — usage evidence for the voice-first bet.
- **Answer quality is strong** across real+test vs `answer_design.md`: orient → one-next-thing → dependency-ordered landscape; proactivity; don't-over-apply (the "Trillium" answer); boundary/handoff discipline (Calgary/Brazil/POA); accurate numbers, no fabrications.

**Follow-up work — SHIPPED 2026-06-17 (prompt v0.7.4 + thread fix + keepers, all pushed to `main`):**
- **3 answer fixes → prompt v0.7.4** (the F7 batch), all diagnosed **prompt, not data**: (1) **Toronto→McMaster
  was a *stale-prompt* bug, not a Toronto data gap** — the Scope/Rule-6 prose still said "Hamilton is the only
  municipality covered / 54 programs" while the app serves 5 local tiers / 94 programs (the served context
  *contradicted itself*), so the model distrusted the good Toronto data and borrowed Hamilton's McMaster. Fixed
  via a coverage refresh + a never-name-an-out-of-locale-provider rule (Toronto autism → Surrey Place / Holland
  Bloorview / Geneva Centre / DSO Toronto). See [[prompt-coverage-sync]]. (2) **Length** → progressive-disclosure
  nudge with a correctness-floor carve-out (RDSP grant/bond thresholds stay inline). (3) **Alpha caveat → REMOVED**
  + a universal golden guard locks it. Full 31-scenario Opus gate: **25/31, zero regressions**; v0.7.4 *fixed* the
  caveat (Tests 14/18) + McMaster (new Test 32); caveat 0 trips across all 31. See [[answer-design-thread]],
  [[prompt-iteration-ceiling]].
- **5 keepers → [`notes/training_references.md`](notes/training_references.md)** (Trillium, settlement asset-reasoning,
  Batten/POA, Toronto Fair Pass, Calgary/Brazil) — fine-tune corpus seed (Phase 2; the Calgary/Brazil one carries
  the banned "honest" tic → scrub before training).
- **Thread grouping (P0) → FIXED** (commit `7f66c3e`): confirmed a real live front-end bug — localStorage persisted
  one `thread_id` across all conversations (the Gabe+Jeff merge). Now one conversation = one thread (mint-per-load
  + "New conversation" action). Forward-looking; old merged threads stay historical. (Still a *conversation* id, not
  a *person* — that's attribution/accounts, F2, below.)
- **Open follow-ups (NOT this batch):** harness calibration (Test 11 federal-follows regex, Test 29 income-why regex,
  Test 2/25 DSO "~2-yr" timing-figure — answers convey it, regex misses); the intermittent VC-4 "honest"-tic in long
  answers (voice item, three-strikes governed).
- **Attribution = do nothing now.** Accounts are the durable fix (roadmap **F2**; also seed Layer 2) — a `?ref=` URL tag could pull *some* attribution forward but identifies the *link*, not the *person* ("we don't know when it's a user clicking"). Not building either today.
- Cost: warmer turned off — see [[warmer-cost-discipline]].

Relates to [[answer-design-thread]], [[beta-calls-first-learnings]], [[shareability-as-design-driver]] (accounts-friction tension), [[positioning-doc]], [[data-integrity-guard]].
