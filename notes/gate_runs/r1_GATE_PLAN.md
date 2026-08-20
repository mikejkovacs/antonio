# R1 gate — the plan, written BEFORE the run

**Drafted 2026-08-20, session R1, ahead of the owner stop point.** Fixing the arms, the reads and
the decision bars in advance is the point: this gate is being asked to settle an architecture
question as well as grade a batch, and a gate whose bars are set after the numbers arrive settles
nothing.

## What is under test — three changes, deliberately in one treatment

Normally this would violate one-change-per-gate-arm. It does not here, because the three are not
independent and the dependency runs one way:

1. **The declared budget raise** — slice 60K/80K → 90K/120K, served prefix 320K/350K → 360K/400K.
2. **The ~193-row tier-2 shelf**, which only exists because of (1) and cannot ship without it.
3. **Barrie and Orillia flipped to `covered=true`** — measured slice-only (core byte-identical).

(2) is unshippable without (1), so separate arms would each grade against a moving baseline — the
same reasoning that made W0's three-change re-admission arm a ruled-legitimate exception. (3) is a
two-row data addition of the same class as the rest of the batch. **The declaration is the price:
if a regression sustains, attribution starts by asking whether the failing scenario touches a
Barrie/Orillia row, then whether it touches a tier-2 row, and only then whether it is about size.**

## The arms

| arm | build | mode | served prefix | what it answers |
|---|---|---|---|---|
| **A — control** | shipping build `f84b358`, in a worktree | `sharded` | 303,344 (peel, deepest) | the baseline everyone is live on today |
| **B — treatment** | the R1 build | `sharded` | ~354,000 projected (simcoe, deepest) | did the batch regress anything · does +50K of context hurt |
| **C — full** | the R1 build | `full` | ~722,000 (the compact artifact) | does slicing lose recall against having everything — **the R1 block's mandated diff** |

Both A and B `--thinking disabled`, **verified from the config stamped inside each results file, never
from the invocation**. C likewise.

**Why C is worth its cost, and why it is now or never.** C is the ground-truth-recall arm the R1
block requires, and `retrieval_design.md` §11.5 measured that it **stops being runnable during W1** —
compact lands at ~1,060,000 tokens after W1's five areas, past Sonnet's 1M window. So C's result is
not a pass/fail on this batch; it is the standing evidence that the sharded serving path preserves
recall, which every later gate inherits transitively. Bank the arms.

**Why there is no fourth arm.** The R1 block is explicit: full is sufficient alone, and a third arm
diffing against sharded is not to be paid for. A is the control because it is what production serves,
not because it is a recall reference.

## The three diffs, and what each is allowed to conclude

- **B vs A** — the batch regression check. Zero sustained content regressions to ship. Attribution
  protocol strictly: resample before believing any regression; a regression surviving the first
  resample goes to a frontier-model attribution read.
- **C vs B** — the recall check on identical data, isolating assembly. **THE BAR IS PROACTIVITY.**
  Canaries #3 / #7 / #28 hand-read. A slice that costs the model something it would have surfaced
  from the full corpus is a design failure, not a tuning knob.
- **A vs B on SIZE** — B serves ~50K more than A. If B is clean against A, the raise did not hurt at
  this magnitude, and that is the measured answer the 2026-08-17 raise never had.

**Program-mention diffs are diagnostic, never a gate** ([[golden-suite-variance-floor]]) — and doubly
so on C, which serves every area's local rows to every scenario and will surface programs from
areas the family does not live in. That is an artifact of the arm, not a finding.

## Bars fixed in advance

- **Ship bar:** zero sustained content regressions B vs A, and no proactivity loss C vs B.
- **#41's char cap** (`scripts/golden_assertions.py`, scenario 41), at ≥5 samples per arm:
  treatment ≥3/5 over and control ≤1/5 over ⇒ a real length effect from fatter slices, and **the
  remedy is the prompt, not the cap** · both arms breaching similarly ⇒ apply the #37 treatment ·
  neither breaching ⇒ w0p2c was variance.
- **#52** at n≥5 per arm — the watch item R1 inherited. Carry BOTH prior numbers: w0p2b banked
  control 2/6 vs treatment 5/6 (directional-unproven), and it then dissolved on the w0p2c resample.
- **F8 tic rates** — now have a baseline to compare against rather than a vague sense:
  **28/678 = 4.1% pooled across 12 full banked runs**, control 4.5% vs treatment 3.8%. A tic hit at
  this gate is only interesting if it lands well outside that band.
- **If B degrades against A or C**, the budgets come back down and per-query retrieval inside a
  slice is due — with a number behind it. That is the branch `validate_data.py` already names.

## Spend estimate

Grounded in the last comparable gate (w0p2c: $6.87 treatment + $5.91 control, 70×2 sharded arms),
scaled by prefix size, at Sonnet-5 intro pricing.

| | |
|---|---|
| A — control, 70 scenarios @ 303K | ~$6.0 |
| B — treatment, 70 + new scenarios @ ~354K | ~$7.5 |
| C — full, 70 + new scenarios @ ~722K | ~$13.0 |
| attribution resamples + per-scenario samples | ~$3.5 |
| **total** | **≈ $30 (range $25–36)** |

Above the R1 block's `~$12–18`, and the reason is specific rather than an overrun: that figure was
written when the compact artifact was smaller and before the third arm existed. **A fix re-gate is an
expected outcome, not an overrun** (the standing rule since W0) — S1's "overrun" was the gate finding
a real grounding bug.

## Hand reads that are mandatory

- **The v1.14 tense rule** on every scenario surfacing a dated fact — deadlines, fares, funding
  cycles. W0 Part 2 caught a row that was true on September 1 and wrong for the 13 days before it.
- **Canaries #3 / #7 / #28** for proactivity, on C vs B.
- **The largest slice's local-recall scenarios.** A gate clean overall can hide degradation
  concentrated in the fattest slice, and this batch makes one about 80% fatter than anything ever
  gated.
