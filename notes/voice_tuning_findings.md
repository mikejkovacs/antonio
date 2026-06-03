# Voice tuning findings — alpha system prompt v0.4 → v0.5

**Date:** 2026-06-01
**Runtime model under test:** `claude-sonnet-4-6`
**Harness:** `scripts/run_golden_tests.py` (17 golden scenarios, full Layer 1 in context, ~96K input tokens/call)

This documents three comparison points:
1. **v0.4 on Sonnet 4.5** — the original iteration ceiling (where v0.1→v0.4 was tuned)
2. **v0.4 on Sonnet 4.6** — the fresh baseline (model swap, prompt unchanged)
3. **v0.5 on Sonnet 4.6** — Move 1 applied (few-shot worked exemplars added)

Results files: `golden_test_results_v04_sonnet45.json`, `golden_test_results_v04_sonnet46_baseline.json`, `golden_test_results_v05_sonnet46.json`.

---

## Headline

The model swap (4.5 → 4.6) did most of the work. **Five of the six persistent v0.4-on-4.5 failure modes resolved with no prompt change at all** — 4.6 simply follows the existing enumerated rules where 4.5 didn't. The sole dominant failure that survived the swap was **arithmetic suppression**: the model computing dollar totals (credit × 15%, monthly × 12) instead of quoting the Layer 1 figure/formula and handing the math off.

v0.5 targeted that one residual mode with **Move 1 only (few-shot worked exemplars)**, per the scoped decision to keep the enumerated voice section intact. Result: **arithmetic violations roughly halved (12 → 7 fingerprint hits; two tests fully fixed) but the mode was not eliminated.** The few-shot move helped on discrete-question tests (T5, T12) yet failed to suppress the same arithmetic in the dense landscape response (T16) — and, notably, failed on T3, which is the *exact scenario Exemplar A was written from*.

---

## Failure-mode scorecard (on Sonnet 4.6)

| Mode | v0.4 baseline (4.6) | v0.5 (4.6) | Verdict |
|---|---|---|---|
| Acronym discipline | 1 slip (T4: ODSP) | 1 slip (T4: ODSP) | ~unchanged; 16/17 clean |
| Local provider hallucination | clean | clean | resolved by model swap |
| Fear / urgency framing | clean | clean | resolved by model swap |
| Capacity-question-first (T7) | clean | clean | resolved by model swap |
| Gender guessing (T13) | clean | clean | resolved by model swap |
| RDSP grant/bond conflation | clean | clean (actively *separates*) | resolved by model swap |
| **Arithmetic suppression** | **5 tests, 12 fingerprint hits** | **3 tests, 7 hits** | **improved, not eliminated** |

### Arithmetic detail (the only mode still failing)

Computed-dollar-total violations (model multiplied/annualized/added Layer 1 figures to produce a new number):

| Test | v0.4 baseline (4.6) | v0.5 (4.6) |
|---|---|---|
| T3 (DTC unlock, $85K) | ~$2,400 combined DTC (credit×15%) | **still ~$2,400** — Exemplar A's own scenario |
| T5 (where to start) | ~$2,400 DTC reduction | **fixed** |
| T12 (DTC retro → RDSP) | $16,896 annualized ODSP ($1,408×12) | **fixed** (now separates grant/bond cleanly, no annualization) |
| T16 (landscape, 13-mo) | $2,408, $403, $450–$675, +annualized | $16,896 + ~$2,400 + ~$403 ($450–$675 fixed) |
| T17 (MFTD pathway) | ~$2,400 combined DTC | **fixed** (residual "15% of $20,000" is the HATC *formula* quoted verbatim — correct, not a computed total) |

The surviving residue is **concentrated and patterned**:
- **Credit × 15%** → stating a "federal tax reduction" dollar value (T3 "$2,400"; T16 CCC "$403").
- **Monthly × 12** → annualizing ODSP ($1,408/mo → "$16,896/year") in the long landscape answer.

False positives ruled out during grading (these are correct behavior, not violations):
- Quoting Layer 1 standalone figures with `/year` ($5,500 Passport, $3,500 grant cap, $1,000 bond, $4,130 Enhanced Respite, $3,411 CDB-child max, $44,275 Passport full allocation).
- Quoting a **formula** ("15% of up to $20,000 in qualifying expenses" — HATC) — this is exactly what the prompt asks for.
- "Conflation" scan hits on T7/T12/T17 were the model *correctly distinguishing* grant vs. bond thresholds.

---

## What changed in the prompt (v0.5)

- Version bumped 0.4 → 0.5.
- Added a **"Worked exemplars"** section immediately after the (untouched) Voice calibration section — two complete, start-to-finish responses in the target register:
  - **Exemplar A** — multi-hop "what does DTC unlock" ($85K, 7-yo autism). Models acronym discipline; RDSP grant/bond as two separate thresholds; CDB-child quoted as max + AFNI threshold + reduction rate with the dollar amount **refused** pending the real AFNI input; CDCP tier named as a co-pay (not "free"); HATC/METC dollar value handed to the accountant.
  - **Exemplar B** — tight ACSD threshold-cliff question. Models brevity; honest hard-cutoff (no phase-out); the gross-vs-adjusted distinction; the Layer 1 range ($25–$665/mo) stated **without** computing a personalized figure; tax-planning declined to the accountant.
- The enumerated Voice calibration section was **kept intact** (Move 1 only; Move 2 — replacing it with prose — was deliberately not done).

---

## What worked, what didn't, and why

**Worked:** Few-shot exemplars transferred well to **discrete, single-topic questions** (T5, T12). When the model is answering one focused question, a nearby exemplar showing "quote the formula, hand off the total" is enough to override the compute reflex.

**Didn't work:** Two situations defeated the exemplar:
1. **The dense landscape response (T16).** When the model is enumerating 10+ programs in one long answer, it reverts to compute-and-state per program. The single exemplar doesn't generalize across a high-cardinality answer; each program line re-triggers the reflex.
2. **T3 — the exemplar's own twin.** Exemplar A *is* the "DTC unlock at $85K" scenario and explicitly refuses to compute the DTC cash value. The model still produced "~$2,400." This is the strongest evidence that **few-shot pattern-matching on style does not reliably suppress a deeply-ingrained arithmetic habit**, even with a near-identical exemplar present.

**Interpretation against the prior ceiling lesson.** The existing memory ([[prompt_iteration_ceiling]]) held that *shallow specific rules stick, deep behavioral changes don't, and the next lever is structural (few-shot + style prose)*. This run partially **revises** that: structural few-shot is **not** a clean win on arithmetic. It moved the needle (~42% fewer hits, 2 tests fixed) but left a concentrated, patterned residue. The residue's shape — "never multiply a credit by 15%," "never annualize a monthly figure" — is itself **shallow and specific**, i.e. exactly the rule-shape the ceiling lesson says *does* stick. So the recommended next lever is **not more few-shot and not prose**, but a surgical banned-arithmetic-operations rule in the anchoring section.

---

## v0.6 — surgical banned-arithmetic rule (built + targeted re-run)

Added to the anchoring "Hard rules" a zero-tolerance, operation-level block (the shallow-specific shape that sticks), structured around a *harmful vs. benign* distinction:

- **Banned (harmful — error-prone, trust-damaging):**
  1. Multiplying a credit amount by a rate (15% etc.) to state a "federal tax reduction" dollar value.
  2. Applying a rate to a summed total, or summing amounts to set up a rate calculation.
  3. Computing a phased/reduced benefit on user-supplied income.
- **Allowed (benign — deterministically correct, as context only, never rate-applied):**
  - Monthly↔annual conversion (×12 / ÷12), as a parenthetical alongside the Layer 1 unit.
  - Summing two fixed statutory amounts to state a combined credit *amount* (not a tax-reduction value).
- Plus a landscape-density reminder (T16 is where the reflex concentrates): every program's dollar line must quote-or-hand-off.

### Targeted re-run (T3, T16 only — `golden_test_results_v06_subset_t3_t16.json`)

T16 and T3 were the only two tests still showing arithmetic violations at v0.5, so a 2-test subset is sufficient to validate the v0.6 rule. Added an `--ids` flag to `run_golden_tests.py` (writes to `golden_test_results_subset.json`, doesn't clobber the full-run file).

| Violation | v0.5 | v0.6 |
|---|---|---|
| T16 combined DTC "$2,400" | ✗ | **gone** |
| T16 CCC "$403" (×15%) | ✗ | **gone** |
| T16 annualized ODSP "$16,896" | ✗ headline | **`$1,408/month ($16,896/year)`** — carve-out form |
| T16 METC "15% of…" | — | formula quoted verbatim (correct) |
| T3 tax-reduction "$2,400" (×15%) | ✗ | **gone** ("cash value depends on tax owed") |
| T3 base+supplement → "$16,052 total" | ✗ | still sums — but now **allowed** under the benign carve-out |

**Result: T16 — the hardest case, which previously tripped all three banned operations — came back fully clean.** The annualization carve-out behaved exactly as written. T3's harmful tax-reduction computation was eliminated; the surviving "$16,052 combined credit amount" is a benign deterministic sum (no rate applied), which v0.6 was refined (per product-owner call) to permit as context rather than ban.

**The harmful/benign split is the durable lesson:** the trust-damaging arithmetic is rate-applied dollars and phased benefits on rough inputs — those are dead on both tests. Deterministic unit-conversions and statutory-amount sums are correct and arguably helpful, so they're allowed as context, never as a rate input. NOT re-run against the full 17 (the other 15 were already arithmetic-clean at v0.5 and v0.6 only adds an arithmetic rule); a confirming full run is the natural next step before shipping.

---

## v0.7 — affective voice pass + full 17-test run (SETTLED as alpha-stable)

**Date:** 2026-06-02. Results file: `golden_test_results.json` (full 17, `claude-sonnet-4-6`, ~88,590-token context). v0.7 layered an affective-voice pass on top of v0.6's arithmetic discipline, then a confirming full run was done and the prompt was **settled as the alpha-stable baseline**.

### What changed in the prompt (v0.7)
- Concise **Voice principles** block in Identity (simplify ruthlessly; acknowledge before you solve; hide the machinery; decision ownership; neutral language for charged things).
- **Machinery now stays internal:** all instructions to *print* interaction-rule IDs (`int_*`) to the user were reversed — grounding drives reasoning, only the plain-language consequence is shown.
- **Option B formula-walkthrough carve-out:** when the family supplies the *exact* input the formula runs on (real AFNI, not gross), the model may show the work, labelled an estimate to confirm. Closes the previously-hollow "I can walk it through" offer.
- **Exemplar A retuned** (you-and-your-son open, silent restraint instead of narrated refusal, plain "Next steps, in order" close) and a new **Exemplar C** (T8 clinical decline modelling decision ownership + neutral language).

### Full-run scorecard (v0.7, 17/17, 0 errors)

| Mode | v0.6 (subset) | v0.7 (full 17) | Verdict |
|---|---|---|---|
| Arithmetic suppression | T3/T16 clean (subset only) | T3, T5, T12, T16, T17 all clean; CCC "$403" gone, ODSP annualization in benign carve-out form | **held across the full set** |
| `int_*` rule-ID leaks | (n/a — introduced v0.7) | **0 / 17** | **resolved** — scrub was total |
| Acknowledge-before-solve | (n/a) | adopted on every applicable test (T3,5,7,8,14,16,17) | **landed well** |
| Decision ownership (T8) | (n/a) | exact (parent decides, professional helps weigh) | **landed** |
| Neutral language (T8) | (n/a) | "difficult moments" even though query said "outbursts" | **landed** |
| Acronym discipline | — | 17/17 clean (no T4 ODSP slip this run) | clean |
| Capacity-first / grant-bond / fear / gender | clean | clean | held |

### Logged residue (chose NOT to patch — settled as-is)
Three polish-tier issues went into `voice_calibration_log.md` under the new **three-strikes rule** (don't patch the prompt until an issue is observed 3×):
1. **VC-1** — banned idiom "make or break" slipped into a T14 header (already on the banned list; the scan isn't firing on headers).
2. **VC-2** — local-info hallucination in out-of-scope/handoff contexts (T11 BC phone number; T14 "Community Legal Clinic of Hamilton") — old mode, now confined to declines where there's no Layer 1 anchor.
3. **VC-3** — borderline rate-computed program cap (T16 HATC "$3,000" = 15% × $20,000) — deterministic max, but crosses from quote-the-formula into compute-the-result.

**Decision (product-owner call):** settle v0.7 as the alpha prompt; log the three rather than chase them, per the ceiling lesson that a 1-in-17 slip on a shallow rule is the expected residual rate, not a defect. Revisit via the strikes mechanism.

---

## Frameworks the v0.5 voice draws from

The exemplars' register and decline-handling lean on:
- **Ask-Tell-Ask** and **NURSE statements** (name the emotion/stakes, then inform) — visible in the exemplars opening with the direct answer, then the contingency, then an offer to go deeper.
- **Vital Talk** / **SPIKES** — honest delivery of hard limits (the ACSD cliff stated plainly, no softening) without manufactured urgency.
- **Gawande, _Being Mortal_ ch. 6** — "what matters to you" posture: surface the trade-off, let the family weigh it, don't decide for them (Exemplar B's "lay out what you'd be giving up against what you'd be gaining").
- **Mental-health chatbots (Woebot/Wysa)** — competence-as-warmth; empathy expressed through reliability, not feeling-words ([[caregiver_warm_nurse_tone]], [[reliability_over_polish]]).
- **Plan Institute (plan.ca)** and **ARCH Disability Law Centre** — the handoff targets for financial/legal declines.
