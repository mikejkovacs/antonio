---
name: question-design-architecture
description: "How question-priority / 'what to ask the user' graduates from today's prompt-baked prose to the long-term architecture: data (RAG) + skill (fine-tune) + state (Layer 2), composed in a decision loop."
metadata:
  node_type: memory
  type: project
---

**The model (owner-discussed 2026-06-24).** "Knowing what to ask the user, and when" is the second half of
Antonio's thesis — (1) understand the landscape better than anyone (Layer 1), (2) work with the user to learn every
important nuance, which requires knowing what questions to ask to fill in their knowledge map. Today this is all
**fused into the prompt** (prose) + the model's in-context reasoning. The long-term architecture's job is to give
each piece its own home so each is maintained/scaled/kept-current independently — the project's standing
**"separate data from behavior"** thesis (behind F1/F3/F8) applied to question design.

**Three things are fused today, and they split into three layers:**
1. **DATA — *what* to ask + how much each unlocks → computed, surfaced by retrieval (RAG / F1).** The priority is
   *derived from the Layer 1 join graph* (gate-count + cascade/bypass boost); `question_priority_ranking.md` already
   anticipates graduating from hand-built prose to a **generated artifact** re-derived whenever Layer 1 changes
   (same principle as the F19 estimator + banned-arithmetic: computation in code, model acts on the result). In a
   RAG world, retrieval pulls the landscape slice relevant to the user's situation, and computed priority scores
   say which *unresolved gating facts* among it are worth asking. Fixes today's staleness (prompt prose is a
   hand-synced snapshot — derived vs 94 programs, now 127).
2. **SKILL — *when/how* to ask → weights (fine-tuning / F8), prompt as backstop.** The discovery judgment
   (ask/answer/surface, re-decide each turn, the three-bucket tactful elicitation, don't-presume) is behavior;
   stable behavior moves into weights. The golden scenarios (Discovery, Test 42, etc.) become the fine-tune
   train/eval set; the prompt keeps the policy as an override.
3. **STATE — *what we know / still need about THIS user* → Layer 2 DB (F6).** The genuinely new mechanism: a
   persistent profile + the schema's drafted **`question_map_progress`** table (`question_id, state, answer,
   asked_at, answered_at`), shared across threads. Definitions stay in the **question map artifact**
   (`question_map.md`); the DB tracks per-user state against it.

**The decision loop that replaces "it's in the prompt":**
> **open gap** (State — what we still don't know) **× priority weight** (Data — computed from current Layer 1)
> **× relevance to the current query** (retrieval) → the model (Skill) picks: ask the top one, answer, or surface →
> update the progress state with whatever it learned.
Over many sessions the gap shrinks and the map fills in — "proactively ask the things we need to learn to complete
their map," made real by persistence.

**What each current file graduates into:** `question_map.md` → structured **question definitions** (id, text,
what-it-gates, priority) the progress table tracks against; `question_priority_ranking.md` → a **generated
scoring step** feeding the loop; the Discovery prompt section → a shrunken **policy backstop** (reliability in
weights).

**Status / caveat.** This is the *designed direction*, sequenced **F1 (RAG) → F6 (Layer 2) → F8 (fine-tune)** but
**not wired** — exact mechanism pinned per-item when pulled forward; the roadmap treats ordering as a hypothesis.
What's solid: the artifacts (map, ranking, progress schema) are already shaped to graduate cleanly rather than
need a rebuild — the payoff of writing them down now. Pairs with [[answer-design-thread]], [[future-roadmap-doc]]
(F1/F6/F8/F17), [[prompt-iteration-ceiling]], [[pre-send-check-over-prose]].
