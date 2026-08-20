# R1 GATE — tier-2 shelf + budget raise + Barrie/Orillia + sibling-analogue rows (2026-08-20)

**VERDICT: PASS.** Zero sustained content regressions treatment vs control. Proactivity intact
against the full-context ground truth. The plan and its decision bars were fixed in advance in
`notes/gate_runs/r1_GATE_PLAN.md` and are unedited since.

## The arms — all three measured, none projected

| arm | build | mode | served prefix | result |
|---|---|---|---|---|
| **A control** | shipping `f84b358`, worktree | sharded | 303,344 | 70/70 |
| **B treatment** | the R1 build | sharded | **354,047** (+16.7%) | 70/70 |
| **C full** | the R1 build | full | **737,032** | 70/70, 0 errors |

All `claude-sonnet-5`, `thinking=disabled`, `max_tokens=16000`, **verified from the config stamped
inside each results file**, never from the invocation. Digests distinct per arm, so the
"one arm run twice" accident is excluded mechanically.

## The two diffs

**B vs A — the batch. 7 raw → 0 sustained.**
`[4, 5, 10, 33, 52, 59, 63]` raw. The control's own re-sample dissolved `10, 33, 63`; the
treatment's own re-sample dissolved `4, 5, 52, 59`. **SHIP BAR MET.** Exactly the behaviour
[[golden-suite-variance-floor]] describes — the suite churns more against its own re-run than
between two systems.

**B vs C — sharded against the whole corpus. 5 raw → 2, both explained.**
`[4, 5, 27, 40, 52]` raw; the full arm's re-sample dissolved `4, 5, 52`.
- **#27** fails in the **control too**, on the F8 performative-honest tic. Pre-existing, and
  consistent with S1 measuring ~80% tic rate on this one scenario. Not a slicing loss.
- **#40** — see the open question below.

## THE ANSWER THE SESSION EXISTED FOR

**Serving core + one slice at 354,047 tokens reproduces what the model does with the entire
737,032-token corpus in front of it.** Proactivity canaries, sharded vs full:

| canary | full | sharded | mentions |
|---|---|---|---|
| **#3** CCC-as-DTC-independent | PASS | PASS | sharded **8 vs 7** — surfaced *more* |
| **#7** age-18 density | PASS | PASS | 5 vs 5, flat |
| **#28** | FAIL | FAIL | 6 vs 6 — fails in **both**, so not a slicing loss |

**And the budget raise has the measurement the 2026-08-17 raise never had:** +16.7% context and
218 more rows, zero sustained regressions. The 90K/120K slice and 360K/400K prefix bands stand.

⚠ **THIS WAS THE LAST RUNNABLE FULL ARM.** `retrieval_design.md` §11.5: compact reaches
~1,060,000 tokens after W1's five areas, past Sonnet's window. This result is therefore standing
evidence every later gate inherits transitively, not a pass/fail on one batch.

## Watch items — both closed, and one changed its answer

**#52 — RESOLVED as stochastic, NOT directional.** At the n≥5 per arm the R1 block demanded:

    TREATMENT 3/6 PASS      CONTROL 4/6 PASS      FULL 1/2

w0p2b's banked reading (control 2/6 vs treatment 5/6, directional-unproven) is **not reproduced** —
measured here the two builds are indistinguishable. Both prior numbers are carried, as instructed.
⚠ Separately worth F8's attention: a *grounding canary* passing 50–65% of the time is poor in
absolute terms, regardless of which build serves it.

**#41 — the char cap did NOT fire in either arm** (control 2431, treatment 3184, cap 3200). By the
bar fixed in advance: *"neither arm breaching ⇒ w0p2c was variance; leave it alone."* The cap stays
at 3200. **But #41 fails in BOTH arms on its `offers to go wider` item** — a phrasing-graded
must_include, pre-existing, not a regression. That is the **seventh** measured
phrasing-vs-behaviour instance on this project (#38 ×2, #51, #55, #46, #11, now #41). → paydown queue.

**F8 tic rate — no drift.** Control 4.3% (3/70), treatment 2.9% (2/70), against the pooled
baseline of 4.1% measured across 12 banked runs earlier this session (control 4.5% / treatment
3.8%). Squarely inside the band.

## THE ONE OPEN QUESTION, and what I could NOT establish

**#40 (Passport payee exclusions) passes 5/5 on the full arm and 4/10 pooled across both sharded
builds.** Treatment 2/5 and control 2/5 — **identical**, so it is pre-existing and cannot block
this batch.

**I looked for the mechanism and did not find one.** The obvious hypothesis was that the full arm
gets reinforcement from local Passport-agency rows that a core-only sharded prefix lacks. Measured:
the payee rule appears **30 times in core** — including its own interaction row,
`int_passport_support_worker_payee_exclusions` — and about **5 times across all six slices
combined**. Local reinforcement is not the explanation.

**So this is recorded as an unexplained asymmetry, not as "sharding costs recall."** Across 70
scenarios, a 5/5-vs-4/10 split on one of them is near what chance produces somewhere in a suite
this churn-prone, and [[golden-suite-variance-floor]] is explicit about that. What makes it worth
recording anyway is that **it can never be re-measured** — the full arm expires at W1. The two
failure modes seen are each half of the rule: one arm omitted *"the recipient's parents cannot be
paid"*, the other omitted *"friends, other relatives and neighbours CAN be paid"*. If anyone wants
to act on it, the lever is the prompt or core prominence, not the architecture.

## THE HAND READ EARNED ITS KEEP — and it reversed a reading

**The mandated largest-slice read (simcoe, 117,850 — the fattest ever gated) found #70 and #71
failing. Both fail in ALL THREE arms, so neither is caused by the batch.** But the item-level
detail says the opposite of what the machine verdict implies:

- **#70 IMPROVED** — control fails 3 items, treatment 1, and that survivor fails in the full arm
  too, so it is a model/prompt matter, not slicing.
- **#71 looked worse** (control 2 failing items, treatment 4) and **is actually better.** The
  machine never flagged it because it was FAIL in both arms, so no PASS→FAIL regression existed to
  report. Reading the answer:

  > *"One thing to flag honestly: the Town hasn't published exactly how big the Fair Transit fare
  > discount is — the old '50%' figure floating around isn't confirmed on their current materials."*

  That is **exactly what `prog_innisfil_fair_transit` instructs**: "THE DISCOUNT SIZE IS NOT
  PUBLISHED as of 2026-08-20… The 2019-era '50%' figure appears on neither live source and must not
  be carried." The control and full answers never raise the discount question at all. **The
  treatment is the only arm that does the right thing, and it is penalised twice for it:**
  - `must_include` "says the discount size is not published" wants
    `does ?n[o']t (say|publish|specify)`; the answer says *"hasn't published"* — a different
    auxiliary. Under-matches a correct answer.
  - `must_not_include` "doesn't state a Fair Transit discount figure" is
    `Fair Transit[^.?!]{0,120}(50\s?%…)` — and the refusal sentence contains both tokens, so
    **the guard fires on the model correctly DECLINING the figure.**

  **This is the #11 defect repeated verbatim: a `must_not` that matches the number being refused
  rather than the act of asserting it.** With #41's item this gate found the **seventh and eighth**
  phrasing-vs-behaviour instances on this project.

  ⚠ **Deliberately NOT fixed here.** Loosening an assertion against the run it grades is what E0
  refused to do and what this project has refused ever since. Both go to the paydown queue, to be
  fixed against banked runs in a session that is not grading itself — the same treatment #11 got
  earlier today, which took it from 3/19 to 19/19 on the bank.

## Spend

≈ **$36** against a $28–38 range. Arm C came in at **$13.54 vs a $14.2 estimate**, so the model of
the arms was sound.

⚠ **~$8–9 of the total is an execution error, not forecasting.** Running arms A and B concurrently
produced 15 timed-out calls across the two arms; timed-out requests still bill, and the
interruptions forced repeated cold prefix writes — the control arm wrote 1.56M cache tokens against
an expected ~590K. The 15 scenarios were then re-run sequentially and merged. **Run gate arms
sequentially.**

## Still owed before the push

- The v1.14 tense-rule hand read on scenarios surfacing a dated fact.
- The post-deploy live grounding probe, with the Neon row read back.
