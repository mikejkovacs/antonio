---
name: opus-48-default-model
description: "Project default model is claude-opus-4-8, used the SAME both internally (golden tests) and externally (concierge demos). Supersedes the prior Sonnet 4.6 default. Set in scripts/run_golden_tests.py."
metadata: 
  node_type: memory
  type: project
  originSessionId: d967130a-3f98-4133-b714-01603322c637
---

The Antonio default model is **`claude-opus-4-8`**, used the **same model both internally (golden tests) and externally (concierge demos)** — committed 2026-06-02.

## Where it's set
- `scripts/run_golden_tests.py` line 59: `MODEL = "claude-opus-4-8"` (the only operative model identifier in the project).
- Fallback: if `claude-opus-4-8` fails as an alias at API call time, use the dated version from the Anthropic console.

## Why Opus 4.8 (supersedes the Sonnet 4.6 default)
- **Same model both sides** keeps the refinement feedback loop free of confounds ([[feedback-clean-eval-loop]]) — feedback on data/structure/tone can't be attributed cleanly if internal grading and external demos run different models.
- **Validation-phase reasoning:** the core hypothesis ([[mvp-validation-criteria]]) is "can we codify + reason over the landscape well enough to help." Validating on a weaker model confounds *data quality* with *model quality*; use the best reasoning to get a true read, optimize cost AFTER the concept is proven.
- **Point lock-in-prone work at the ship model now:** voice/prompt tuning and the eventual fine-tune are model-coupled; data work is model-agnostic and transfers free.

## Pricing (verified 2026-06-02)
- Opus 4.8 = **$5 / $25** per M tokens (input/output), standard mode. Identical sticker to Opus 4.7; tokenizer unchanged → no effective-cost penalty.
- Sonnet 4.6 = $3 / $15 → Opus is **~1.67×** ("almost double," not the old 5×).
- Fast Mode Opus = $10 / $50 (2× again → ~3.3× Sonnet) — avoid unless responsiveness demands it.
- Cost levers to pull *before* ever downgrading the model at scale: scoped assembly (~112K→~30K tok per call), prompt caching (90% off cached input), batch (50% off). A model downgrade (e.g. back to Sonnet) is the LAST lever, a deliberate production-scale decision — not part of the refinement loop.

## Testing-comparability note
- Earlier results (v0.1–v0.4 on Sonnet 4.5; v0.4–v0.7 incl. the settled 17/17 on Sonnet 4.6) remain valid *historical* records of past runs — do not rewrite them. Future runs on Opus 4.8 re-baseline; they are not directly comparable to the Sonnet baselines.

Related: [[mvp-definition]], [[feedback-clean-eval-loop]], [[mvp-validation-criteria]], [[prompt-iteration-ceiling]].
