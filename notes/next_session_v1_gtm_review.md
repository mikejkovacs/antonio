# NEXT SESSION — V1 "where are we / go-to-market" review (synthesis, not build)

**Mission:** Take stock of where Antonio is, then work toward a **go-to-market (GTM) plan for V1**. V1 = the
**Layer 1** tool we already have live (a caregiver describes their situation; Antonio reasons over the Ontario
federal+provincial disability landscape and helps them understand what they may qualify for and what to do).
There is **no account creation, auth, or persistent profile yet** — and that's fine for V1. The goal of V1 is
to **get real caregivers using the current tool and to LEARN from that usage** (what they ask, how often,
where it helps, where it falls short) **before we build Layer 2**.

This is a **strategy / synthesis session**, not a build session. Default to reading, thinking, and writing a
plan. Do **not** change Layer 1 data, the served prompt, or app code unless the owner explicitly asks —
and if any data/prompt change comes up, remember it would be **golden-gated** (see [[store-only-vs-served-gate]],
[[gated-opus-run-approval]]).

---

## STEP 1 — Orient (read before proposing anything)

Read the auto-memory index first (`notes/memory/MEMORY.md`), then these, which are the substance of the review:

1. **Roadmap** — `notes/roadmap.md` (memory: [[future-roadmap-doc]]). The single post-MVP milestone list
   (F1–F20 + parking lot). Note especially F2 (accounts/attribution), F1 (RAG), F5 (external data-source
   discovery), F6 (Layer 2 state), F15 (help-maturity ladder), F18 (JTBD UI affordances, partly shipped).
2. **Positioning** — `notes/positioning.md` (memory: [[positioning-doc]]). Living messaging, anchored by
   "speak to one person." This is the precursor to a formal GTM — extend it, don't restart it.
3. **Jobs-to-be-done + answer design** — `notes/answer_design.md` (memory: [[answer-design-thread]]) and the
   landscape framing `notes/landscape_framing.md` (memory: [[landscape-coverage-lens]]).
4. **Beta themes + per-call notes** — `notes/user_feedback/_themes.md` (rollup) and the individual call docs
   in `notes/user_feedback/` (memory: [[beta-calls-first-learnings]]). Dominant pattern so far:
   **"awareness precedes navigation."**
5. **Live usage review** — `notes/usage_review_2026-06-16.md` (memory: [[usage-review-first-learnings]]).
   First look at real logged conversations (≥3 confirmed organic users; newly-diagnosed orientation =
   dominant live query shape; voice primary).

Supporting context worth skimming: [[mvp-validation-criteria]] (Discovery / Activation / Trust — the three
signals V1 is meant to test), [[mvp-definition]], [[antonio-wedge-and-longterm-roadmap]],
[[benefit-gap-individual-framing]] (the "why now" numbers), [[shareability-as-design-driver]],
[[voice-input-mvp-priority]], and scope guardrails [[v1-ontario-only-scope]] + [[v1-population-bounds]]
(Ontario-only, care-receiver age ≤ 65).

**Then pull FRESH usage data.** The `notes/usage_review_2026-06-16.md` is ~10 days stale. Run the
**`conversation-review`** skill to pull and catalogue recent logged conversations from Neon, so the review is
grounded in what people are *actually* asking right now — not just the last snapshot.

---

## STEP 2 — Synthesize "where we are"

Produce a tight current-state read that answers:
- **What works** — what is Layer 1 demonstrably good at (from betas + logs)? Where does it create the
  "awareness" moment that betas keep surfacing?
- **What's missing / weak** — coverage gaps, answer-quality gaps, surface/UX gaps, trust gaps. Tie each to
  evidence (a call, a logged conversation, a roadmap item).
- **Who is actually showing up** — the live user shapes (e.g. newly-diagnosed orientation, voice-first) vs.
  who we *thought* we were serving. Reconcile against [[mvp-validation-criteria]].

---

## STEP 3 — Define the learning agenda for V1

The whole point of V1 is to learn before Layer 2. Spell out:
- **What we need to learn** before committing to Layer 2 — frame as explicit questions/hypotheses
  (Discovery: do people find it? Activation: do they actually use it / come back? Trust: do they believe and
  act on it?). Connect to the existing Discovery/Activation/Trust framing.
- **How we'll measure it WITHOUT accounts.** Key constraint: no auth/profile, so learning leans on the
  **Neon conversation logs** + the `conversation-review` skill, plus any lightweight, privacy-respecting
  signal (e.g. shareability/forwarding as a Discovery+Trust signal — [[shareability-as-design-driver]];
  email-share events). Be explicit about what we **can** see vs. **can't** see today, and what minimal
  instrumentation (if any) would unlock the most learning for the least build — but treat new instrumentation
  as a proposal for owner decision, not a given (attribution/accounts is roadmap **F2**, deliberately
  deferred).

---

## STEP 4 — Draft the V1 GTM plan

Working toward (don't over-build on the first pass — propose, get owner reaction, iterate):
- **Who** — the specific first audience to put this in front of (the wedge; reconcile with
  [[antonio-wedge-and-longterm-roadmap]] and the beta segments: caregivers vs. adjacents vs. professionals).
- **Message** — extend `notes/positioning.md` into outward-facing GTM language ("speak to one person").
- **Channels** — how those people actually find a forwardable hosted link (Layer-1 is a shareable URL today;
  no app install). Lean into shareability.
- **The loop** — get them using it → capture usage → review → improve Layer 1 / answers → repeat. Define the
  cadence and the success/kill signals that tell us we're ready (or not) to start Layer 2.

---

## DELIVERABLES

1. A **current-state synthesis** (Step 2) — written to `notes/` (suggest `notes/v1_state_of_play.md`).
2. A **V1 learning agenda** (Step 3) and a **first-draft V1 GTM plan** (Step 4). These can live together
   (suggest `notes/gtm_v1.md`) or extend `notes/positioning.md` — owner's call; ask if unsure.
3. Memory updates capturing any durable decisions/new facts (commit `notes/memory/` in the same commit).

## WORKING NOTES
- **Commit by default** on meaningful chunks ([[commit-by-default-on-meaningful-work]]); **pause before push**,
  owner approves each push.
- Tone for any user-facing copy: caregiver-warm ([[caregiver-warm-nurse-tone]]) + the do-not-use list
  ([[tone-language-habits]]); plain words ([[landscape-not-cobble]]).
- This session is analysis/planning — **no paid Opus golden run** unless a served-prompt/Layer-1 change is
  explicitly decided and the owner approves a spend estimate ([[gated-opus-run-approval]],
  [[golden-run-cost-forecasting]]).
- Keep the cache **warmer OFF** unless a URL-push window is planned ([[warmer-cost-discipline]]).
