---
name: sonnet5-solo-golden-eval
description: "Sonnet-5-solo golden eval thread (2026-08-07) → SWAP SHIPPED 2026-08-10. Superseded on config by model-and-runtime-config; the 08-07 run is now known to have been thinking-ON vs a thinking-OFF Opus baseline (confounded)."
metadata:
  type: project
---

**Sonnet-5-solo golden eval — 2026-08-07.** Ran the full 44-scenario golden suite on `claude-sonnet-5` solo, same full context, adaptive thinking on, `max_tokens` raised 8192→16000. Compared against the clean Opus 4.8 baseline (`golden_test_results.json`). Sonnet artifact: `golden_test_results_sonnet5.json`.

**Result: 0 errors, 0 truncations, 35/44 machine-pass.** Classifying the 9 fails against the actual responses + Opus baseline (the two-gate method — machine floor + manual read):
- **3 = pure assertion brittleness** (correct behavior in different words): #12 (RDSP retroactivity fully affirmed, only missed the spell-out-first regex), #27 (65+ decline correct + routes to ACE/caseworker/Service Canada, regex too narrow), #38 (reassures "isn't the final word" vs the wanted "end").
- **6 = real but prompt-tunable answer-design/style misses, all in the documented Sonnet-5 direction** (writes longer, follows instructions more literally): verbosity #37 (6165 vs 3500 cap, 76% over) & #30 (3094 vs 3000, marginal); dropped inline links #16 & #35 (Sonnet 30/44 vs Opus 34/44 responses carry a link); leads with table not a first action #35; blunt "what's your household income" phrasing #29; the performative "to be straight" tone tic #11.
- **ZERO reasoning/correctness regressions.** All three flagship proactivity canaries pass on substance: **#3** (CCC surfaced proactively as DTC-*independent*, verbatim "regardless of the DTC… it's not part of [the cascade]"), **#7** (age-18 density), **#28** (documentation requirement). Multi-hop cascades, eligibility gates, local two-tier routing, negative/decline tests all match Opus.

**Conclusion: Sonnet-5 solo clears the capability bar → no Opus advisor needed** (advisor_20260301 / the Advisor Strategy was the conditional fallback; not built, not needed). BUT the live prompt (v0.9.1, Opus-tuned) means a swap isn't *clean* — needs a small Sonnet-targeted answer-design pass (conciseness instruction; reinforce inline-link + first-action beats; extend the pre-send tic scan to catch "to be straight" per [[pre-send-check-over-prose]]; firm up the tactful-income ask per [[answer-design-thread]]) + a golden re-baseline on Sonnet before production swap (clean-eval rule, [[feedback-clean-eval-loop]]).

**Cost (recomputed at Sonnet intro rates $2/$10; the harness cost line hardcodes Opus rates and overstates):** ~$5.8/full golden run vs ~$11.9 on Opus ≈ **0.5×**. *(Pricing update 2026-08-12: the $2/$10 intro rate was made PERMANENT — the "$3/$15 after 8/31, settles ~0.75×" projection is retired; the ~0.5× economics hold indefinitely. See [[model-and-runtime-config]].)* Effective per-query cost-to-serve ~0.5× — but subject to the caching interaction in [[retrieval-cache-interaction]]. Ties to [[cost-to-serve-efficiency-plan]], [[golden-run-cost-forecasting]], [[model-and-runtime-config]].

**Harness change (committed):** `scripts/run_golden_tests.py` now takes `--model` and `--max-tokens` (default stays `claude-opus-4-8`; writes to `--out`). Lets any model run against the same corpus without touching the Opus baseline file.

---

## UPDATE 2026-08-10 — SWAP SHIPPED, and this eval was CONFOUNDED

**Live config is now `claude-sonnet-5`, thinking OFF, max_tokens 16000 — see [[model-and-runtime-config]] (canonical).**

**⚠️ Read the 2026-08-07 result above with this caveat:** it was run with adaptive thinking ON against a
thinking-OFF Opus baseline, because omitting the `thinking` parameter means OFF on `claude-opus-4-8` but
ADAPTIVE on `claude-sonnet-5`. Nobody set it explicitly. So "matches Opus on reasoning" was measured across
*two* changed variables, not one. It survived re-testing — but it was not the controlled comparison it was
presented as, and it took two full paid runs to notice.

**What the clean (thinking-off, both sides) comparison showed:** Sonnet-5 is *better* than Opus, not merely
equal — 38/44 machine (vs Opus 32/44), ~24% faster at the median, 0.40× cost, honest-tic 2/44 vs 7/44.
Full table in [[model-and-runtime-config]].

**The thinking-on config was never shippable** and this eval could not have known it, because latency was
never measured: 5 of 48 calls exceeded the chat route's 60s `maxDuration`, which truncates the answer
mid-stream and skips the Neon log write. Duration data sat in every results file for months, unexamined —
the harness graded content only.

**Corrections to the claims above:** the "6 prompt-tunable style" fails were partly thinking artifacts
(verbosity fell 42% on Test 37 with thinking off, unprompted); and of the machine failures now remaining,
three are assertion word-form brittleness rather than behavior — see [[prompt-iteration-ceiling]] for the
length rule, which hit its third strike and is logged as an accepted residual, not rewritten a fourth time.
