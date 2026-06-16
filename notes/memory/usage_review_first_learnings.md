---
name: usage-review-first-learnings
description: "First review of LIVE logged conversations (Jun 4–16, notes/usage_review_2026-06-16.md): real organic usage IS here (≥3 confirmed beta users); newly-diagnosed orientation is the dominant live query shape; answer quality strong; voice primary. Queued: 3 answer fixes + 5 keepers + thread-grouping P0."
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

**Queued work (next build chunk — see the handoff `notes/next_session_fixes_and_thread_grouping.md`):**
- **3 answer fixes = the next [[answer-design-thread]] F7 tuning batch (gated):** (1) **Toronto→McMaster routing slip** — diagnose **data-vs-prompt first** (Toronto autism should route to Surrey Place / Holland Bloorview, not Hamilton's McMaster); data fix → validator+regenerate ([[data-integrity-guard]]), prompt fix → golden harness. (2) **Length** on longest answers (progressive disclosure; golden harness). (3) **Alpha caveat → REMOVE entirely** (owner: it should *never* appear; the fix is to find where it's still emitted and kill it, not "make consistent").
- **5 keepers = training references** (Trillium, settlement asset-reasoning, Batten/POA, Toronto Fair Pass, Calgary/Brazil scope handling) — saved for the eventual fine-tune corpus per the conversation-review runbook; **no live change**.

**Forward decisions (logging):**
- **Thread grouping = P0 NECESSITY, next** (correctness bug — single `thread_id`s bundle multiple unrelated personas, breaking per-conversation analysis + Layer 2). Do via **diagnose → do-we → how**. Independent of attribution method; a prerequisite for it. NOT a roadmap item — near-term fix.
- **Attribution = do nothing now.** Accounts are the durable fix (roadmap **F2**; also seed Layer 2) — a `?ref=` URL tag could pull *some* attribution forward but identifies the *link*, not the *person* ("we don't know when it's a user clicking"). Not building either today.
- Cost: warmer turned off — see [[warmer-cost-discipline]].

Relates to [[answer-design-thread]], [[beta-calls-first-learnings]], [[shareability-as-design-driver]] (accounts-friction tension), [[positioning-doc]], [[data-integrity-guard]].
