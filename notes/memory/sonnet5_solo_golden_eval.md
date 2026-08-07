---
name: sonnet5-solo-golden-eval
description: Sonnet-5-solo golden run (2026-08-07) matches Opus on reasoning; 9 machine-fails are 3 brittle + 6 prompt-tunable style; ~0.5x cost; no advisor needed.
metadata:
  type: project
---

**Sonnet-5-solo golden eval — 2026-08-07.** Ran the full 44-scenario golden suite on `claude-sonnet-5` solo, same full context, adaptive thinking on, `max_tokens` raised 8192→16000. Compared against the clean Opus 4.8 baseline (`golden_test_results.json`). Sonnet artifact: `golden_test_results_sonnet5.json`.

**Result: 0 errors, 0 truncations, 35/44 machine-pass.** Classifying the 9 fails against the actual responses + Opus baseline (the two-gate method — machine floor + manual read):
- **3 = pure assertion brittleness** (correct behavior in different words): #12 (RDSP retroactivity fully affirmed, only missed the spell-out-first regex), #27 (65+ decline correct + routes to ACE/caseworker/Service Canada, regex too narrow), #38 (reassures "isn't the final word" vs the wanted "end").
- **6 = real but prompt-tunable answer-design/style misses, all in the documented Sonnet-5 direction** (writes longer, follows instructions more literally): verbosity #37 (6165 vs 3500 cap, 76% over) & #30 (3094 vs 3000, marginal); dropped inline links #16 & #35 (Sonnet 30/44 vs Opus 34/44 responses carry a link); leads with table not a first action #35; blunt "what's your household income" phrasing #29; the performative "to be straight" tone tic #11.
- **ZERO reasoning/correctness regressions.** All three flagship proactivity canaries pass on substance: **#3** (CCC surfaced proactively as DTC-*independent*, verbatim "regardless of the DTC… it's not part of [the cascade]"), **#7** (age-18 density), **#28** (documentation requirement). Multi-hop cascades, eligibility gates, local two-tier routing, negative/decline tests all match Opus.

**Conclusion: Sonnet-5 solo clears the capability bar → no Opus advisor needed** (advisor_20260301 / the Advisor Strategy was the conditional fallback; not built, not needed). BUT the live prompt (v0.9.1, Opus-tuned) means a swap isn't *clean* — needs a small Sonnet-targeted answer-design pass (conciseness instruction; reinforce inline-link + first-action beats; extend the pre-send tic scan to catch "to be straight" per [[pre-send-check-over-prose]]; firm up the tactful-income ask per [[answer-design-thread]]) + a golden re-baseline on Sonnet before production swap (clean-eval rule, [[feedback-clean-eval-loop]]).

**Cost (recomputed at Sonnet intro rates $2/$10; the harness cost line hardcodes Opus rates and overstates):** ~$5.8/full golden run vs ~$11.9 on Opus ≈ **0.5×**. Sonnet intro pricing ends **2026-08-31**; after that ($3/$15) it settles ~**0.75×** Opus. Effective per-query cost-to-serve ~0.5× — but subject to the caching interaction in [[retrieval-cache-interaction]]. Ties to [[cost-to-serve-efficiency-plan]], [[golden-run-cost-forecasting]], [[opus-48-default-model]].

**Harness change (committed):** `scripts/run_golden_tests.py` now takes `--model` and `--max-tokens` (default stays `claude-opus-4-8`; writes to `--out`). Lets any model run against the same corpus without touching the Opus baseline file.
