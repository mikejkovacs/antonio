---
name: golden-suite-variance-floor
description: "MEASURED: the golden suite churns as much against its own re-run as between two different systems — so a single-sample diff cannot attribute a regression. Re-sample before believing one."
metadata:
  node_type: memory
  type: feedback
---

**Measured 2026-08-11 during the sharding gate.** Arm A (full context) re-sampled against ITSELF, same
context, same model, same thinking mode, four days apart, over the 8 scenarios all runs covered:

    A(banked) vs A(today)     12 mentions lost, 18 gained, 6/8 scenarios dropped something
    A(banked) vs B(sharded)   11 mentions lost, 16 gained, 5/8 scenarios dropped something

**A churns MORE against itself than against the system under test.** The same held for the machine grade:
the A re-sample "regressed" 3 of those 8 scenarios — a higher rate than the sharded arm managed across all
49. A raw two-arm diff showed 7 regressions and 29 scenarios dropping a program mention; after attribution,
exactly one was real.

**Why:** which of several valid programs or local organisations an answer names is a sampling choice, and
most assertions are narrow regexes calibrated to one banked run's exact phrasings. Both vary run to run.

**How to apply.**
1. **Never attribute a regression from one sample per arm.** Re-run the disputed scenarios in the control
   arm; anything the re-sample also fails was never about the change. `scripts/diff_golden_arms.py` takes
   `--resample` (control re-run) and `--b-resample` (treatment re-run — a "regression" the treatment's own
   re-run passes was never stable) and reports what survives.
2. **Read the failing ITEM, not the pass/fail.** Two scenarios failing twice looks like a pattern; the
   enumeration showed one failing on three *different* items and the other on the same one three times. Only
   the second is a finding. This is what separated a real result from noise, and nothing else did.
3. **Then read the ANSWER, not the item.** Of the failures that survived attribution, most were the pattern
   missing a word form the answer plainly used — "Nobody can predict exactly when a specific child gets
   called" not matching a list containing "no one can"; `\bsoon\b` firing inside *"'further along' isn't the
   same as 'soon'"*, the sentence refusing the very thing the guard exists to catch.
4. **Program-mention diffs are a diagnostic, never a gate.** Any threshold strict enough to catch a real
   recall loss also fails a run against its own re-run.
5. **This applies to your own ad-hoc checks too.** A hand-written reader built mid-analysis to "read past"
   the brittle assertions was itself wrong the same way — it required "can't/cannot/no one can" within 60
   chars of "predict" and scored two clean declines as misses. A narrow pattern standing in for a judgement
   is the failure mode, at every level.

**Why it matters:** this governs how every future gate is read, not just the sharding one. The rule that a
gate must be attributable ([[feedback-clean-eval-loop]]) needs this corollary — holding the model constant
is not enough when the sampler alone produces a regression-shaped signal. Related:
[[prompt-iteration-ceiling]], [[answer-design-thread]], [[gated-opus-run-approval]],
[[retrieval-sharding-decision]].
