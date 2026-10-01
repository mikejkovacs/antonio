# W2 — measured method findings, for ONE versioned runbook edit at close-out

Same pattern as `notes/w1_runbook_items.md`: findings accumulated during the wave and land as a
single runbook version bump (v1.16) at close-out. **Every item names what was MEASURED.**

W2 onboarded one area (Windsor/Essex/Pelee) rather than five, so this file is short — but three of
its items are *instrument* findings that would have cost any future wave a day each.

---

## 1. ⚠ The WebSearch call ceiling is SESSION-WIDE, not per-agent

**Measured 2026-09-14.** Nine finder agents launched in parallel shared **one 200-call budget** and
exhausted it in ~15 minutes. Every subsequent agent — passes 2 and 3, the Fable critic, all six
verifier batches — ran **search-free**.

**⚠ W0 MEASURED THE OPPOSITE and that record stands too.** `notes/dossiers/toronto.md` §7 concluded
the ceiling is **per agent-tree, not session-wide** — four finders reported exhaustion, then the
orchestrator searched successfully and a freshly-launched agent had a full budget. Halton recorded a
third shape (six of thirteen agents capped). Resolving it needs a deliberate experiment no wave should
spend its budget on, so runbook §8.10 keeps the conflict visible and adopts the conservative rule.

**What it means for the method:** a wave cannot plan "n agents × their own searches". Either
(a) stagger search-using agents and give each an explicit call allowance, or (b) do what W2 did by
accident and found works: **run pass 1 with search, then run everything after it on fetch, sitemap
and index snowball only.** W2 still converged on organisations (148 → 44 → 4). Search is for
*finding the index*; the index is then enumerated without it.

**Corollary:** budget the ceiling as a shared resource in the brief, the way the concurrency cap
already is.

## 2. The healthline `alphaListing` parameter is `filter=`, not `letter=`

**Measured 2026-09-14** on `eriestclairhealthline.ca` (region `WindsorEssex`). v1.15 documented
`alphaListing.aspx` as an uncapped full enumeration but recorded the wrong parameter name; `letter=`
returns a page that looks like a valid empty result. One-line fix to the table in §5.

## 3. ⚠ Point a critic at the LOOP, not only at the rows — it found more

**Measured 2026-09-14.** The Fable critic met the ≤2-shippable-finds bar on organisation count (its
two finds, ACS and SECC, came from a frame no finder had run, which then *closed*: exactly four
county community-support agencies). Its larger find was procedural: **pass-2 and pass-3 corrections
had never reached the register.** The extractor suppressed every `CORRECTION to Wnnn` block as a
duplicate of the row it corrected, so **verifiers had been reading pre-correction text** — 177
blocks across 72 rows.

**Add to the critic brief:** one explicit task to audit the pipeline itself — does every artefact a
pass produced actually reach the consumer that needs it? Count blocks in, count blocks out, and say
the numbers. This is the fourteenth instance of `ingest-shape-blindness`, and it was found by
instrumenting the loop, not the data.

## 4. ⚠ Onboarding an area INVALIDATES every probe that used it as uncovered

**Measured 2026-09-15 at the gate.** Golden scenario 23 still read *"The family lives in London,
Ontario (not a covered local area)"* — London shipped in W1 three weeks earlier. The scenario had
been passing both arms for weeks while testing nothing: a London family gets the London slice in
production, so the "honest about the gap" behaviour it guards was never being exercised.

**Add to Phase F (scenarios + fixtures):** after onboarding area X, grep the scenario file, the
assertion file AND `locale_fixtures.json` for X's name and every municipality in it, and retarget
anything that used X as the *unserved* case. W2 retargeted 23 to Greater Sudbury and swapped
Petrolia in for Amherstburg as the unserved fixture probe. **A stale negative probe is worse than a
missing one — it reports green.**

## 5. The wire check is a CONTENT check, not just a size assertion

**Measured 2026-10-01.** The post-deploy Kingsville turn matched its predicted prefix to 7 tokens —
and comparing the *answer* against the rows it had used caught a data defect the size check could
never see: the CLEC row's served summary had the form name transposed ("Application for
Developmental **Supports and Services**"), where the official name is "Application for Developmental
**Services and Supports** (ADSS)". The model silently emitted the correct name, so the error was
invisible from the answer alone and invisible from the token count.

**Add to the ship step:** after the wire check's size assertion passes, diff every specific in the
answer (figures, phone numbers, programme and form names) against the served rows it drew on.
Anything the answer states *better* than the row is a data defect in the row.

## 6. `regenerate_artifacts.sh` must cover EVERY generated file, including the docs

**Measured 2026-10-01.** `golden_test_scenarios.md` is generated from `golden_scenarios.py` and
guarded by its own CI job, but was **not** in `regenerate_artifacts.sh`. Editing scenario 23 drifted
it and pushed a red build; the same job had been red on five earlier pushes (one in August, three on
2026-09-14) with the same cause, each cleared by accident when a later commit happened to touch the
file. Fixed: the generator is now a step in the script.

**The principle, sharpened:** "run the regenerate script as the closing step" only works if the
script is complete. **When you add a generated artefact with a CI freshness check, add it to the
regenerate script in the same commit** — the check and the regeneration are one change.

## 7. A gate can need THREE arms, and the control is the constraint

**Measured 2026-09-15.** With eleven covered areas the wave-mode control could not fit the context
window (1,339,835 tokens). v1.15's split-by-area rule held, but the split had to be **three** ways,
derived from measured sizes: Windsor alone (core + slice), the six W0 areas (control 733,602), the
five W1 areas (control 846,721). §4A's rule should say the number of gates is derived, not 1 or 2.

**Also measured:** the big control arm is the one that misses proactivity — scenario 73's guide-dog
canary was raised by the sharded arm in both samples and missed by the wave control on re-sample.
v1.15 predicted this; it is now measured twice.

## 8. Seven assertions fired on CORRECT answers in one gate

**Measured 2026-09-15** — the eleventh instance of the phrasing-vs-behaviour defect, and the largest
single batch of it: scenarios 14, 39, 45, 56, 57, 67 plus 73. The two worst shapes, both new:

- **A `must_not` matched the model's own REFUSAL.** Scenario 56 forbids naming a Kingston housing
  agency; the answer said *"I can't name a specific Kingston rent bank"* and failed on the words
  inside its own refusal. (Second time this exact shape has been measured; first was scenario 71.)
- **A lookahead written to exclude the wrong answer excluded the right one.** Scenario 73 required
  "mandatory"; the guard `(?![^.?!]{0,60}\b(?:not|discretionary)\b)` was meant to reject "not
  mandatory" and instead rejected **"it's a mandatory benefit, not discretionary"** — the exactly
  correct sentence.

**The mitigation is unchanged and it worked:** every loosened pattern got a hand-written negative
probe in the same commit (69 probes behave). **Budget gate time for this** — it is not a surprise
any more, it is a step: expect to spend the first hour of a gate read fixing assertions, and treat a
gate with zero assertion fixes as evidence the read was shallow.

## 9. Two-valued crosswalk fields need a SERVED rule, not just a value

**Measured 2026-09-15.** `geography_crosswalk` carries `oh_athome_region: Waterloo Wellington|South
West` for Wilmot — a genuine boundary straddle. Nothing in the served prose said what a `|` means,
so **both** gate arms confidently pinned one branch, and scenario 76 failed in both. W1's two
samples had happened to say "postal code" and nobody noticed the rule was missing.

**Fix landed in the crosswalk lead-in:** a `|` split means the municipality straddles, so give the
single routing number and never assert a branch. **The general rule: when a field can hold multiple
values, the served text must state how to READ that, not merely carry the values.** A multi-value
field with no reading rule is a confident wrong answer waiting for the right town.

## 10. Hold the out-of-population rows BEFORE the budget forces it

**Measured 2026-09-15.** The merge landed the prefix at 417,366 — over the 400,000 line — and the
fix was an owner ruling to hold 34 out-of-population rows. **But my first list of 44 was wrong**, and
the owner caught it by asking the right question: *"of the 44, how many meet the in-scope requirement
of disability specific?"* Reading the row text: 1 disability-specific, ~5 relevant, 29 with no
disability wording at all.

**Add the population-scope check to VERIFICATION, not to the budget conversation.** A verifier can
answer "is this row in population?" per row, cheaply, while reading it anyway. Doing it at merge time
turns a scope question into a budget emergency and makes the operator guess from names instead of
text. (The W0 and W1 areas were never screened this way and may carry similar rows — an E2 refresh
item, recorded in `notes/dossiers/windsor.md` §10.)

## 11. Hygiene: a subagent's shell loop can outlive the subagent

**Measured 2026-09-15.** A verifier batch's bulk-fetch loop (`while read … done < urls_clean.txt`)
was still running **12 hours** after its agent had reported and the fetches had completed — the owner
spotted it, not me. **Add to the agent-hygiene list:** when an agent finishes, check for orphaned
shell processes it started; a loop with no consumer left is invisible and free-running.

## 12. Dossiers were not written in W1, and the timings are gone

**Noted 2026-10-01, honestly.** W1 onboarded five areas and wrote **no dossiers**; neither W1 nor W2
tracked per-activity hours. E2's capacity model was specified to be built from measured dossier
timings and now has them for the six W0 areas only.

**Not retro-inventable** — W2's dossier (`notes/dossiers/windsor.md` §12) states what is measured
(wall clock, agent count, rows/batch, spend) and marks the rest as absent rather than estimating it.
**Method consequence: the dossier is a per-area deliverable in the DoD, and the close-out checklist
must fail without it.** Timings have to be recorded as the wave runs; there is no way back.
