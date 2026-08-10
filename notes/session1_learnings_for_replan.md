# Session 1 learnings → input for replanning Sessions 2 / 2A / 3

**Purpose:** hand this to a planning model to rewrite `notes/next_session_swap_then_sharding.md`.
**Date:** 2026-08-10. **Author context:** Session 1 (the Sonnet-5 swap) executed and shipped, with two
production failures along the way. Everything below is measured unless marked *inferred*.

**The headline for a planner:** the original plan's *sequencing* was correct and validated. Its weakness
was that it stated configuration as settled fact and never graded latency. Both failures this session
came from **verifying configuration by reading source instead of observing behaviour**. Rewrite the plan
so verification steps are explicit, observable, and impossible to satisfy by code review.

---

## 1. Current state of truth (verify against the repo; this doc can go stale)

**Live in production, verified on a real turn (not inferred):**

| Setting | Value | Where |
|---|---|---|
| Model | `claude-sonnet-5` | chat route, warm route, `scripts/run_golden_tests.py` |
| Thinking | `disabled` — **set via a wire injection**, see §3.2 | chat route |
| Max output tokens | 16000 | chat route + harness |
| Prompt | v0.9.2 | `alpha_system_prompt.md` |
| Baseline | 2026-08-10 thinking-off run, **38/44** | `golden_test_results.json` |
| Cache warmer | **OFF** (owner decision) | — |

Verification row: `claude-sonnet-5 | voice v0.9.2 / Layer1 v0.13 | in=358164 cr=0 cw=358101 out=1485 4435ch`

**NOT built (design only):** retrieval / sharding. `build_alpha_context.py` has only `full`/`compact`
modes; no core/slice artifacts exist; `assembleSystemPrompt()` still takes no arguments. Sessions 2 and 3
are entirely outstanding.

**Measured numbers a planner should use:**

- Served prefix: **358K REAL tokens** (not the 232K chars/4 figure in older docs — that undercounts ~54%).
- Cost/turn: warm **$0.083**, cold **$0.91**. Full 44-scenario golden run: **$4.76**.
- Sonnet 5 intro pricing ($2/$10) ends **2026-08-31**, then $3/$15 → advantage moves 0.40× → ~0.60×.
- Latency: cold 358K prefill → **first token <10s**. Harness *total generation* median 14.6s, max 26.3s.
- Owner's latency bar: **15–20s acceptable, 20s absolute limit**, measured on **time-to-first-token**.

---

## 2. Clean model comparison (thinking-off on both sides)

|                      | machine | median | max    | >60s | honest-tic | 0-link | cost   |
|----------------------|---------|--------|--------|------|-----------|--------|--------|
| Opus 4.8 (think off) | 32/44   | 19.2s  | 29.1s  | 0    | 7/44      | 9/44   | $11.95 |
| Sonnet 5 (think ON)  | 37/44   | 32.3s  | 105.6s | **5**| 2/44      | 0/44   | $5.62  |
| **Sonnet 5 (off)**   | **38/44**| 14.6s | 26.3s  | 0    | 2/44      | 1/44   | **$4.76** |

Sonnet-off beats Opus on every axis. Zero content regressions. Proactivity + discovery survive without
thinking (CCC canary, documentation ask, three-bucket elicitation all fire) — because the reasoning is
pre-structured in Layer 1, so the model isn't deriving it. The single 0-link answer is a pure decline,
which the link rule explicitly exempts.

---

## 3. The two traps (both invisible to code review — this is the core lesson)

### 3.1 Model defaults flipped between generations
Omitting `thinking` means **OFF** on `claude-opus-4-8` but **ADAPTIVE** on `claude-sonnet-5`. Neither the
harness nor the route passed it, so the swap silently turned thinking on. **Every Opus-vs-Sonnet
comparison before 2026-08-10 was thinking-off vs thinking-on** — the exact confound
`feedback-clean-eval-loop` exists to prevent. It survived two full paid runs.

*Detection signature:* ~70% of output tokens unaccounted for by visible text, while visible length barely
moves. **Output/visible-token ratio ≈1.34 = thinking off; ≈3.3 = thinking on.** Cheap and reliable.

### 3.2 The SDK silently dropped the fix
`providerOptions.anthropic.thinking = {type:"disabled"}` is **discarded by `@ai-sdk/anthropic` v3** — it
only forwards `thinking` when *enabled* (legacy `budget_tokens`-era behaviour). The request went out with
no `thinking` field → adaptive on Sonnet 5. **The "explicit" config was a no-op and shipped thinking-ON to
real caregivers**, truncating two answers at the 60s ceiling.

Verified by intercepting the request body: v3 sends `thinking: undefined`; v4.0.36 sends
`{"type":"disabled"}`. Current fix is a `createAnthropic({ fetch })` wrapper that sets the field on the
wire — version-independent. **v4 upgrade makes the hack removable (Session 2A).**

### 3.3 The 60s cliff and why it hides
`maxDuration = 60` (Vercel Hobby; Pro not available). A breach kills the function mid-stream: the
caregiver sees a **truncated answer** and `onFinish` never fires, so **no Neon row is written**. Failures
are invisible in the very logs used to detect them. **Absence of error rows is not evidence of health.**

---

## 4. Corrections to existing documents

- **`notes/retrieval_design.md`** — token counts are chars/4 and understate ~54% (core ≈236K real, not
  165K); all dollar figures are at Opus rates (~2.5× too high). A CORRECTIONS banner is in the file.
- **Retrieval's justification has shifted.** Cold prefill is *fast* (<10s to first token), so retrieval is
  **not** the fix for felt latency. Its remaining value: cost, total-generation headroom against the 60s
  ceiling, and cold-write amortization (core becomes one entry shared by all users). Plan accordingly —
  do not justify it on TTFT.
- **Harness `duration` is TOTAL generation (non-streaming).** Production streams. Do not quote harness
  durations as user-facing latency; they answer "does this breach 60s", not "how long did the user wait".
- **The 2026-08-07 "0 reasoning regressions" result was confounded** (see §3.1). It survived retesting,
  but was not the controlled comparison it was presented as.

---

## 5. Process learnings a rewritten plan should encode

1. **Verification steps must be observable, not readable.** Every config assertion in a plan should name
   *how it will be observed* — intercept the wire, or confirm from logged usage. "Set X" is not a
   verification step. Both failures passed code review.
2. **Latency is a first-class gate criterion**, not a footnote. Any run that grades content must also
   report median / p90 / max and any call over the ceiling — and distinguish TTFT from total.
3. **The eval harness must record its own configuration.** It now stamps `model`/`thinking`/`max_tokens`
   into every result record, so a results file is self-describing. Extend this habit to any new dimension.
4. **Never calibrate assertions against the run they are grading** — that turns a floor into a rubber
   stamp. Calibrate against a banked baseline.
5. **Untested combinations are where failures live.** The whole 44-scenario suite contained exactly ONE
   cold-cache call, on a short answer — so cold+long was never tested, and that is precisely what broke.
   A plan should enumerate the *combinations* it covers, not just the scenarios.
6. **An inherited assumption in a handoff is not evidence.** The phrase "adaptive thinking" entered the
   plan unverified and was carried forward twice. Plans should mark which claims are measured and which
   are assumed.

---

## 6. Open debts (feed into the sessions below)

| Debt | Size | Notes |
|---|---|---|
| Assertion brittleness | free, test-side | #2, #6, #28 fail on regex word-forms while answers are correct ("does he have" vs "do you have"; markdown bold breaks `at 16`). Machine floor understates quality ~7%. |
| `@ai-sdk/anthropic` v3 → v4 | small, needs verification | Removes the wire-injection hack; prerequisite for using `effort`. |
| F8: answer length | accepted residual | #37 = 4182 chars vs a 3500 cap. **Third** failed prompt attempt → stop rewriting prose (`prompt-iteration-ceiling`). Thinking-off already cut it 42% unprompted. |
| F8: honest-tic | accepted residual | 2/44 (Opus 7/44). Machine guard under-detects — missed "the honest gap" (#23). |
| VC-2 out-of-province | accepted residual | #11 names BC's PWD designation to route. Unfixable with Ontario-only data; Opus does the same. |

---

## 7. The three sessions, with what changed

### Session 2 — sharded renderer (store-only, no paid runs, no push)
Unchanged in shape. Additions:
- **Build to the *ratios*, not the absolute token targets** in `retrieval_design.md` (§4 above).
- **Add the free assertion calibration** (§6) — against the banked baseline, never a gating run. Gets the
  ruler clean before Session 3's expensive gate.
- `scripts/regenerate_artifacts.sh` now also writes `web/prompt/prompt_version.txt` (the Neon version
  stamp source) and the CI in-sync check covers it — don't drop it when extending to core+slices.
- Justify sharding on **cost + total-generation headroom**, not TTFT.

### Session 2A — AI SDK v3 → v4 upgrade (NEW; small, standalone)
Sits between 2 and 3 deliberately. Session 2 never touches the serving path, so the SDK is irrelevant
there. Session 3 *does* — the sharded design needs two `cache_control` breakpoints, exactly the provider
code path a major bump changes. Doing both at once would confound "sharding is wrong" with "the upgrade
broke caching."
- Upgrade `@ai-sdk/anthropic` (3.0.81 → 4.x) and `ai` as needed.
- Remove the `createAnthropic({ fetch })` wire injection once v4 sends `thinking` natively.
- **Verify at the wire** (request body carries `{"type":"disabled"}`), plus 2 live turns, plus
  `cache_read` present in Neon on turn 2+ (proves caching still works through the new provider).
- Optional follow-on this unlocks: `effort: low` with thinking ON as the untested middle rung.

### Session 3 — seam + locale matcher + two-arm gate + ship
Unchanged in shape. Additions:
- **Both arms MUST run `--thinking disabled`**; confirm from the stamped config in the results file, not
  the invocation.
- **Grade latency alongside content**, TTFT vs total distinguished.
- **Re-read the proactivity canaries by hand.** Proactivity is human-graded by design; the machine count
  cannot answer it. Session 1's evidence that proactivity survives thinking-off rests on the reasoning
  being pre-structured in Layer 1 — sharding removes ~30% of that from any request, so this is exactly
  where it could break. If it degrades, `effort: low` (thinking ON) is the next rung, **not** `effort:
  high`, which breaches the 60s ceiling.
- Corrected gate estimate: **~$9.50** (a full thinking-off run measures $4.76; two arms + subset
  iteration), not the $12–15 quoted pre-swap.
