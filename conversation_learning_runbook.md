# Conversation learning runbook

**Purpose:** a defined, on-demand process to pull the logged conversations back out of Neon, catalogue them, review them against our success signals, and use them to improve the product — good answers become training references later, bad answers are signal to fix the prompt/data now. This is the loop that turns live usage into product improvement.

**Who runs it:** Claude can run the whole pull/catalogue/export end-to-end on command (e.g. "pull and catalogue the recent conversations"), provided the real Neon `DATABASE_URL` is in `web/.env.local` on the machine. Scoring and curation are collaborative judgment calls — Claude does a first pass, the owner confirms.

**Status:** v1 (2026-06-04). Tooling: `web/scripts/conversations.mjs` (+ `convos:*` npm scripts). Pairs with `notes/mvp_build_plan.md` (Phase 2 fine-tuning) and the Discovery/Activation/Trust criteria.

---

## What gets captured (and what doesn't)

Every chat turn is logged to the Neon `turns` table by `/api/chat` (`web/lib/db.ts`). Per row: `thread_id`, `turn_index`, `created_at`, `user_text`, `assistant_text`, `model`, `prompt_version`, token counts (`input/output/cache_read/cache_write`), `stt_used`.

- **No audio is stored.** Voice input is transcribed to text by Groq; only the resulting text lands in `user_text` (`stt_used = true` flags it).
- **Anonymous by session.** No accounts, no identity — a conversation is a `thread_id`. At small n, who-said-what is reconstructed from memory, not the system.
- Sensitive family/disability detail lives in `user_text`. Treat exports as confidential; don't paste them into untrusted tools.

---

## The working process (run this on demand)

When you want to learn from recent usage, the loop is **Pull → Catalogue → Score → Curate → Stage**. You can tell me ("pull the recent conversations and catalogue them") and I'll run steps 1–2 and bring back a summary; we do 3–5 together.

### 1. Pull
From `web/` (needs the real `DATABASE_URL` in `web/.env.local`):
- `npm run convos:list` — recent sessions, one line each (time, #turns, voice flag, first question).
- `npm run convos:list -- --since 2026-06-04 --limit 100` — scope by date.
- `npm run convos:show -- <thread_id>` — full back-and-forth for one session.
- `npm run convos:export -- --since 2026-06-04 --out batch.jsonl` — one JSON object per thread, for offline review/curation.

Raw SQL (paste into the Neon SQL editor if you prefer):
```sql
-- recent sessions
select thread_id, count(*) turns, min(created_at) started, max(created_at) last,
       bool_or(stt_used) used_voice
from turns group by thread_id order by last desc limit 50;

-- one conversation
select turn_index, user_text, assistant_text, stt_used, created_at
from turns where thread_id = '<thread_id>' order by turn_index;
```

### 2. Catalogue
For each session, capture a one-line index entry: date, #turns, voice?, topic/locale (e.g. "Hamilton, DTC→RDSP→ACSD"), and whether it's a covered or uncovered-locale case. Keep this index in a dated notes file (e.g. `notes/transcript_review_<date>.md`).

### 3. Score against the success signals
Per session, mark the three [mvp-validation-criteria] axes + the failure-mode diagnostic:
- **Discovery** — did they surface ≥1 genuinely-applicable program they didn't know about? (Surfacing something that *doesn't* apply = a failure, not a win.)
- **Activation** — did they leave with a concrete next step + intent? (Follow up later: did they act?)
- **Trust** — tone trust (felt on-their-side) + reliability trust (grounded, citable, no fabricated specifics).
- **Failure mode if any:** learned-but-didn't-trust (reliability gap) / trusted-but-not-actionable (didn't navigate) / surfaced-something-that-didn't-apply (over-claiming). Each points at a different fix — data, tone, or reasoning.

### 4. Sort the answers — good and bad both have a use
We keep every conversation, but they split into two streams, each with a different job:
- **Good answers → training references (later).** Pairs whose voice + correctness we'd want to reinforce. These accumulate toward the Phase-2 fine-tune corpus. (If a good answer has one wrong detail, correct it and keep the corrected version.)
- **Bad answers → diagnostic signal (now).** Wrong, over-applied, or off-voice answers tell us what to fix. Two fix paths: **now** — edit the prompt or the Layer 1 data (i.e. the system-prompt + data that gets cached as the 212K prefix; you improve answers by editing that source, then re-rendering); **later** — shape the tuned model (what to correct, what to exclude). Tag each with its failure mode (reliability / not-actionable / over-claiming) so the fix is obvious.

The point: don't pour un-sorted logs into a fine-tune — that bakes in the mistakes. Good answers are the training asset; bad answers are the improvement to-do list.

### 5. Stage
Collect the keepers (corrected where needed) into the fine-tune dataset, same shape as the golden corpus: input scenario → ideal voiced, disciplined answer. This is **accumulated now, used later** — fine-tuning is Phase 2 in `notes/mvp_build_plan.md`, deferred until the voice is locked. Facts stay retrieved/citable, never trained into weights.

---

## Cadence
- **After each feedback batch** (you send the link to a few people → they use it → pull + review).
- **Ad hoc** whenever you want a read on what people are asking and whether answers land.
- Keep the model constant (opus-4-8) across internal grading and live review so the signal isn't confounded ([feedback-clean-eval-loop]).

## Notes / future
- A deterministic guardrail pass (acronym-expansion, banned phrases, no `int_*` leaks, citations present) can be run over exported transcripts at $0 as a regression net — optional, add if prompt churn warrants.
- When n grows past memory-tracking, revisit per-session attribution (currently anonymous by design).
