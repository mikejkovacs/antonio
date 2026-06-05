---
description: Pull, catalogue, and review recent logged conversations from Neon
---

Run the conversation-learning loop. The full working process is documented in `conversation_learning_runbook.md` at the repo root — follow it.

## Steps

1. **Pull** recent logged conversations from Neon. From the `web/` directory:
   - `npm run convos:list` — recent sessions (add `-- --since <ISO-date>` or `-- --limit <N>` if the user specified a range in the arguments below).
   - For each session worth a closer look, `npm run convos:show -- <thread_id>` to read the full back-and-forth.
   - These read the real `DATABASE_URL` from `web/.env.local`. **If it's missing or still the placeholder, stop** and tell the user to populate it (instructions in the runbook), then end.

2. **Catalogue** each conversation in a compact line: date, # turns, voice used?, topic + locale (e.g. "Hamilton — DTC→RDSP→ACSD"), and whether it's a covered or uncovered-locale case.

3. **First-pass score** per conversation on the three success signals + the failure-mode diagnostic (from `notes/`-tracked validation criteria):
   - **Discovery** — surfaced ≥1 *genuinely applicable* program they didn't know about (surfacing something that does NOT apply is a failure, not a win).
   - **Activation** — left with a concrete, doable next step + real intent.
   - **Trust** — tone (felt on-their-side) + reliability (grounded, citable, no fabricated specifics).
   - **Failure mode if any:** learned-but-didn't-trust / trusted-but-not-actionable / surfaced-something-that-didn't-apply.

4. **Summarize + curate.** Present a compact table, then propose which answers look like **training keepers** (good — voice + correctness to reinforce) vs which expose a **prompt/data fix** (bad — what to correct in the system prompt or Layer 1 data now). Curate the split with the user.

## Important
- Raw logs are NOT training data. Sort good answers (→ training references, used later) from bad answers (→ diagnostic signal to fix the prompt / Layer 1 data now, or the tuned model later). Fine-tuning itself is deferred (Phase 2).
- Never print the `DATABASE_URL` value.

## Arguments (optional)
If provided, interpret as a date filter (e.g. "since 2026-06-04") or a specific thread id to focus on: $ARGUMENTS
