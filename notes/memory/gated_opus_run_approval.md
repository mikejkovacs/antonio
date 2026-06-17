---
name: gated-opus-run-approval
description: "Never trigger a paid Opus golden run without explicit owner approval + a spend estimate up front; default to affected-subset, full suite only as the final gate."
metadata:
  type: feedback
---

**Never start an Opus golden-test run (or any paid model run) without explicit owner go-ahead** — and when
proposing one, **state the estimated spend up front** so the owner approves the *number*, not just the action.
This is a hard guardrail (owner re-emphasized 2026-06-17: "check with me before the gated run so we don't hit the
API spend limit like last time").

**Why:** a prior session hit the API spend limit on an unbatched run; golden runs are not cheap
([[golden-run-cost-forecasting]] — full suite ≈ $28–30; affected-scenario iteration ≈ $1 each).

**How to apply:**
- Default to **affected-scenarios-only** on the real model first (`run_golden_tests.py --ids ...`, ~$1 each);
  reserve the **full suite** for the final owner-gated regression gate.
- Before any run, post the scenario count + rough dollar estimate and **wait for explicit approval**.
- Batch prompt edits before a run — each prompt change forces a cold cache rewrite ([[warmer-cost-discipline]]).
- Free, no-spend work (harness plumbing, grading existing results, mock-data verification) does **not** need
  approval — only live model calls do.
