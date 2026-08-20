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
3. **Barrie and Orillia flipped to `covered=true`** — measured slice-only on its own (core was
   byte-identical when it landed alone).

⚠ **CORRECTED after the batch landed: the treatment is NOT core-byte-identical.** Core moves
236,038 → 236,197 (+159 tokens) on three lines, and they are worth naming because a core edit
invalidates every user's cached prefix: two `last_verified_date` bumps on core-rendering rows
(`prog_special_needs_resourcing`, `loc_autism_ontario`), plus the Autism Ontario
`service_system_region` rewrite — a served field, which is the whole reason that fix exists. So
this is a full gate on its own merits, not only because arm C is in it.

(2) is unshippable without (1), so separate arms would each grade against a moving baseline — the
same reasoning that made W0's three-change re-admission arm a ruled-legitimate exception. (3) is a
two-row data addition of the same class as the rest of the batch. **The declaration is the price:
if a regression sustains, attribution starts by asking whether the failing scenario touches a
Barrie/Orillia row, then whether it touches a tier-2 row, and only then whether it is about size.**

## The arms

| arm | build | mode | served prefix | what it answers |
|---|---|---|---|---|
| **A — control** | shipping build `f84b358`, in a worktree (already created) | `sharded` | **303,344** (peel, deepest) | the baseline everyone is live on today |
| **B — treatment** | the R1 build | `sharded` | **351,521** (simcoe, deepest) | did the batch regress anything · does +48K of context hurt |
| **C — full** | the R1 build | `full` | **730,012** (the compact artifact) | does slicing lose recall against having everything — **the R1 block's mandated diff** |

All three numbers are MEASURED with `count_tokens` after the batch landed, not projected.
Treatment's deepest served prefix is **+15.9%** on the control's. 43 of the 70 scenarios attach at
least one slice; the other 27 run core-only in A and B, and serve the whole corpus in C.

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

Recomputed after the batch landed, from the measured prefixes above and ~78 API calls per arm
(70 scenarios, 8 extra turns), at Sonnet-5 intro pricing (in $2/M · cache read $0.20/M · cache
write $2.50/M · out $10/M):

| | |
|---|---|
| A — control @ 303K (core write $0.59 + 6 slice writes $0.89 + reads $4.09 + out $1.17) | **~$6.7** |
| B — treatment @ 351K (core write $0.59 + 6 slice writes $1.28 + reads $4.28 + out $1.17) | **~$7.3** |
| C — full @ 730K (cold write $1.83 + 77 reads $11.24 + out $1.17) | **~$14.2** |
| attribution resamples + per-scenario samples (~25) | **~$2.8** |
| **base total** | **≈ $31** |
| **range, including one fix re-gate** | **$28 – $38** |

**Arm C is half the gate.** It could be trimmed to the 43 slice-attaching scenarios plus the
proactivity canaries #3/#7/#28 and the grounding canaries — about 50 calls, ~$9, saving ~$5.
**Recommend paying for the full 70 anyway**, because §11.5 measured that this arm cannot be run
again after W1 (compact reaches ~1.06M tokens, past the window), so its value is as standing
evidence for every later gate rather than as this batch's pass/fail. A partial ground truth is a
weaker thing to inherit.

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
