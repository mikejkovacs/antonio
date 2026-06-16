# Next session — 3 answer fixes + thread-grouping

*Copy this entire document as your first message in a fresh session. Memory auto-loads on top of it.*

## What this is
A scoped pickup from the 2026-06-16 usage review ([`notes/usage_review_2026-06-16.md`](notes/usage_review_2026-06-16.md);
memory [[usage-review-first-learnings]]). That review read the live logged conversations (Jun 4–16),
confirmed ≥3 real beta users, judged answer quality strong, and surfaced **3 fixes** + **5 keepers**.
Everything from that session is committed and pushed to `main`. This session does the work below.
**Do the diagnosis steps before editing — some of these route through gated pipelines, not ad-hoc edits.**

## Work, in order

### 1. Three answer fixes (= the next F7 answer-design tuning batch)
**Each must be diagnosed as data-vs-prompt first, then routed correctly.** Prompt changes touch the
**frozen v0.7 prompt** (`alpha_system_prompt.md`) → they go through the **golden harness**
(`scripts/run_golden_tests.py` + `scripts/grade_golden_tests.py`), iterating on affected scenarios on
the real model (~$1 each) with the **full ~$28 Opus run owner-gated**. Data changes go through
`scripts/validate_data.py` (pre-commit hook + CI) + `scripts/regenerate_artifacts.sh` ([[data-integrity-guard]]).

a. **Toronto → McMaster routing slip.** In a Toronto session the model reached for Hamilton's "McMaster"
   autism program; for Toronto, autism/dev front doors are **Surrey Place / Holland Bloorview**.
   **Diagnose first:** is this a Layer 1 *data/grounding* gap (Toronto autism routing under-specified, so
   the model borrowed Hamilton's McMaster) or a *prompt* over-generalization (naming a provider outside
   the user's locale)? → data fix routes through validate+regenerate; prompt fix joins the golden batch.

b. **Length on the longest answers.** The 13-month-old and settlement answers ran long. Tune toward
   progressive disclosure (orient → one next thing → the rest expandable) per
   [`notes/answer_design.md`](notes/answer_design.md) "Length, order & structure." Prompt tuning → golden
   harness (watch the `max_chars` guards).

c. **Alpha caveat → REMOVE entirely.** *(Owner clarified: it should NEVER appear.)* It showed up in the
   06-04 answer ("I'm an alpha… verify any figure") but not others. The fix is NOT "make consistent" —
   it's **find where it's still emitted and kill it.** Check `alpha_system_prompt.md` / decline-language /
   any harness guard; confirm v0.7 doesn't instruct it. Likely a prompt fix → golden re-validation.

### 2. Curate the 5 keepers as training references (no live change)
Per the conversation-review runbook, good answers → **training references saved for the eventual
fine-tune corpus** (Phase 2; not used now). Capture these five (with their thread IDs / text) in a
training-references note: **Trillium "don't apply"**, **the settlement asset-reasoning answer**, **Leah's
Batten/POA progression**, **Toronto Fair Pass**, **Calgary/Brazil out-of-scope handling**. No prompt/data
change — just curate.

### 3. Thread grouping (P0 — correctness necessity)
Single `thread_id`s currently bundle multiple unrelated personas (one thread held both "Gabe" and
"Jeff"), which breaks per-conversation analysis and the future Layer 2 profile. Independent of attribution
method; a prerequisite for it. Three steps:
- **(0/1) Diagnose** *(read-only, do first)*: look at how the front-end (`web/`) generates/reuses
  `thread_id` across conversations. Confirm whether it's a real live bug (front-end reusing one id) or an
  artifact of the review tool (`web/scripts/conversations.mjs`) / the golden-test harness reusing a thread.
  This answers "do we" (if real → yes, it's a necessity).
- **(2) How**: if real, the front-end should mint a fresh `thread_id` whenever a new conversation starts
  (define what "new conversation" means — new-chat action / fresh load).

## Out of scope (decided 2026-06-16)
- **Attribution** (`?ref=` URL tag OR accounts) — NOT today. Accounts are the durable fix (roadmap **F2**,
  with the `?ref=` pull-forward note); decide method alongside Layer 2 timing.
- **Cache warmer** — left OFF (net-negative at current volume; [[warmer-cost-discipline]]). cron at 50 min.

## Discipline reminders
- No ad-hoc edits to the frozen v0.7 prompt — prompt changes go through the golden harness, full Opus run
  owner-gated. Data edits → validate_data.py + regenerate_artifacts.sh (the pre-commit hook + CI enforce).
- Commit by default per meaningful chunk; the owner has been having me push — confirm/push as we go.
- Key refs: [[answer-design-thread]] (F7), `notes/answer_design.md`, `alpha_system_prompt.md`,
  `scripts/run_golden_tests.py` / `grade_golden_tests.py`, [[usage-review-first-learnings]].
