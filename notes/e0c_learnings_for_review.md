# E0c learnings — brief for an independent review before W1

**Written 2026-08-12, end of session E0c.** Self-contained. Every claim tagged **MEASURED**, **ASSUMED** or
**DECIDED**. Written to be read alongside the plan it describes:

- **The plan: `notes/ontario_expansion_plan.md`** — the canonical execution plan for the whole arc. Changed
  this session: E0c → DONE record, a corrected spend section, a new E0d block, and a ready-to-paste W1 block.
- Supporting: `landscape_onboarding_runbook.md` (v1.9 — the method) · `notes/dossiers/halton.md` (the full
  measurement record) · `notes/ontario_wave_manifest.md` (the 47-area partition) ·
  `notes/coverage_grid_dispositions.csv` · `notes/phone_ledger.md`.

**What this review is for:** we are about to commit to onboarding 41 more Ontario service-system areas. One
validation run is complete and one measurement experiment is designed. **Before we proceed, find the gaps.**
Specific questions are in §6.

---

## 1. Context in one paragraph

The product is a navigation layer over Ontario's disability-benefits landscape, serving family caregivers of
a person aged ≤65 with a severe lifelong developmental disability. "Layer 1" is a hand-built relational
dataset of programmes, providers, requirements, evidence types and interactions, rendered into a sharded LLM
context (a shared core plus one slice per service area). Six of Ontario's 47 service-system areas are live.
The sprint is to reach 47. The method for adding an area is `landscape_onboarding_runbook.md` §4.

---

## 2. What E0c found

### 2.1 The headline — MEASURED

Halton (already built to the project's six-test quality bar in June 2026) was **deleted from a history-less
copy of the repo** — mechanically, by classification code, so the answer key is the strip diff and not an
author's memory — and the onboarding method was re-run against it blind by 25 agents with no repo access.

- **Row recovery: 25/25 = 100%** (14 programmes, 5 local resources, 2 interactions, 4 crosswalk rows), plus
  6/6 cross-area catchment extensions and 28/28 former-municipality alias tokens.
- **Coverage grid: 28/28 cells dispositioned.**
- Both go/no-go bars cleared → **GO** recorded.

### 2.2 The three caveats that matter more than the headline

**(a) The fixture measures the floor, not the ceiling — MEASURED.** Counting how many independent modalities
found each item:

| | modalities per item |
|---|---|
| The 25 answer-key rows | **~4 each** |
| The ~40 gap finds beyond the answer key | **~1.1 each** |

The known rows are **saturated** — almost any configuration finds them. So *recovery rate has very little
discriminating power*, and a configuration that scores 100% may still be missing most of what matters. **The
value is in the gap finds, and those were found by exactly one route each.**

**(b) The sweep did not converge — MEASURED.** Three passes, none dry. A frontier-model adversarial critic
then found 20 more holes, 7 genuinely new. Pass 2's angles reached whole categories pass 1 structurally could
not. **The modality table was the deficiency, not the diligence** — three modalities were added to the
runbook as a result (agency snowball; provincial-programme→local-delivery-agent; local news + council
reports).

**(c) Three FALSE ABSENCES were measured.** A competent fetch-only agent wrote that a town had no recreation
subsidy; the programme was inside a collapsed JavaScript accordion. A community index reported no Down
syndrome association (the school boards' committees list one) and no adult dual-diagnosis provider (there is
one, on the *neighbouring region's* health directory). → **a fetch-only "not found" is no longer accepted as
a verified absence.**

**(d) An implication worth stating: ASSUMED→ likely true.** Gap finds averaging ~1.1 modalities each implies
by overlap logic that the true set is materially larger than what 25 agents found. **Halton probably still
has gaps after four passes.** Which in turn implies the five other already-covered areas do too.

### 2.3 The free payoff — MEASURED

~15 programme-class and ~25 provider-class **real gaps in an area we already claimed to cover**, closing both
outstanding symmetry-audit flags for Halton. Examples: the region's only home-accessibility repair grant
(live but with a dead public page — resolved from a council report); a police wandering registry; a 24/7
crisis line; two hospital-based internship programmes for 18–21-year-olds with intellectual disabilities.
**Not shipped — batched into W1.** Three corrections to live rows and three phone-ledger items.

### 2.4 Cost — MEASURED, and this is the structural finding

Read from the session's own transcripts, effective tokens weighted cache-read 0.1× / cache-write 2× /
output 5×:

| | |
|---|---|
| **One area, blind, to convergence-attempted depth** | **71.1M effective tokens** |
| Agents | **25** — 12 launched by the executor, **13 the agents spawned themselves** |
| Tool calls | 2,715, incl. **1,977 web fetches** |
| Split | research agents **74%** · orchestrator **25%** · adversarial critic **1.5%** |
| Mechanism | **~89% of agent cost is input.** ~half of everything is agents *re-reading* pages already fetched. 9% is generation |

**The plan's original spend forecast (~$90–100 for the whole 47-area sprint) counted only paid golden-eval
runs.** At the measured rate, 41 more areas is roughly **30× that**. This is a budget breach under the plan's
own replanning protocol.

Three non-obvious consequences:
1. **The adversarial critic costs 1.5% and produced 7 of the run's new findings.** It is the last thing to
   downgrade, not the first.
2. **Unobserved fan-out was 25% of the run** — finders spawned their own sub-hunts, two of those spawned
   helpers in turn, three levels deep, invisible to the executor.
3. **Cost tracks context size × number of steps, not model capability.** Every fetched page stays in an
   agent's context and is re-read at every subsequent step.

---

## 3. What is being done to test the "go" — session E0d

**Full block: `notes/ontario_expansion_plan.md`, "SESSION E0d".** Summary:

**Question:** can the finder agents (74% of cost) run on a cheaper model without losing discovery?

**Design:** rebuild the same deterministic blind Halton fixture; re-run **the same 12 briefs verbatim**;
finders on **Sonnet 5**; **critic stays on the frontier model**; orchestrator unchanged. One variable.

**The scoring trap, written into the block:** *do not score on the 25 answer-key rows.* They are saturated
and cannot discriminate. **Score on overlap with the ~40 gap finds.**

**Decision rule, fixed in advance:**

| Result | Action |
|---|---|
| <95% of known rows | stop; keep the current model |
| ≥95% known rows but <70% of gap finds | keep current model; pace the cost — **the expected outcome** |
| ≥95% and ≥85% of gap finds | run a **second** cheap sample before acting (one sample cannot separate model from run-to-run variance) |
| 70–85% of gap finds | split by modality — cheap for mechanical sweeps, current model for judgment-heavy ones |

**A confound the block declares openly:** the cheap arm changes the model **and** bounds the agent fan-out at
once. An under-performing result cannot attribute between them; the close-out must name the suspect and
propose the separation (a third arm, current model + bounded fan-out, only if ambiguous).

**What it cannot settle:** whether *either* configuration is sufficient. Nothing can — §2.2(d).

---

## 4. What is proposed going forward

**DECIDED (owner, 2026-08-12): pace the cost, do not cut the depth.** Usage-plan upgrade plus overage off,
sessions stopping at the limit and resuming — converting money into wall-clock. Evidence-based rather than
cautious: **Halton had been through three passes before E0c and still yielded ~40 gaps**, and E0c measured
three false absences produced by thinner method.

**DECIDED: labour disruption does not go into rows.** The run surfaced a four-month strike at a key agency,
five group homes emptied, a province-wide strike still running. Layer 1 records the *persistent* state of the
landscape. The dividing line is **permanence, not severity**: dissolutions/closures/renames are corrected
now; strikes and paused intakes are not row edits; ambiguous-but-dated events become refresh triggers.

**PROPOSED and UNVALIDATED — listed so E0d can test them, NOT for a wave to adopt:**
1. Bound the agent fan-out. *Tempting, but the one thing it demonstrably did was find a community
   foundation's disability endowment nothing else reached.* Only **declaration** (report what you spawned and
   what came back) is in the runbook, because it costs nothing.
2. Orchestrator works from persisted findings files instead of holding every report in context.
3. Report caps.
4. Build the *national/provincial* funder register once rather than per area (~10% — and only that
   genuinely invariant slice; see §5).

**Sequence:** E0c ✅ → **E0d (measure)** → **W1** (Ottawa · Durham · Waterloo · London · Niagara, retro
Toronto — block already written and ready to paste) → W2…W7 → E2 (refresh method, after wave 3).

**Retro passes on the five other already-covered areas** are interleaved one per wave. §2.2(d) suggests these
may be higher value than currently assumed — they are finding real benefits that real families in our launch
regions are currently not told about.

---

## 5. Two errors made and corrected this session — included because they show the failure mode

**(a) I proposed deduplicating the whole charity/funding modality** to a one-off province-wide sweep, citing
~20% saving. **Wrong.** Checking against the run's own output: three of the four funding sub-passes produced
overwhelmingly *local* rows (local chapters, local foundations, local charities) — and the *absences* ("no
Kiwanis in three of the four towns", "no Elks lodge in the region") are area-specific facts a province-wide
pass structurally cannot produce. Only the ~40-entry national funder register is genuinely invariant. Revised
saving: ~10%.

**(b) I bounded the agent fan-out in the runbook and applied it to every future wave** on a cost measurement,
with no evidence a cap loses nothing. Reverted.

**Both errors have the same shape: a plausible efficiency, argued rather than measured, that would have
quietly cost coverage.** A reviewer should assume more of them are present in this brief and in the plan.

---

## 6. What I want this review to check

1. **Is the go/no-go bar itself sound?** It reads "≥95% row recovery AND 100% cells dispositioned." §2.2(a)
   shows recovery is saturated and near-meaningless. **Should the bar be replaced — and with what?** A bar
   that a passing run can satisfy while missing most of the value is a bad bar.
2. **Is E0d worth running at all?** It costs roughly one area's research to decide a question worth perhaps
   $1,500–2,000 across the sprint — but §3 says it cannot certify sufficiency, and §2.2(a) says its metric is
   a proxy. Is there a better experiment, or is the honest move to skip it and pace?
3. **Is 47 areas still the right target** given the corrected cost? The manifest is population-descending;
   the first three waves reach a large share of Ontario's population. Is a narrower target better?
4. **Are the retro passes mis-prioritised?** If already-covered areas each hold ~40 gaps, is expansion to new
   areas the right next move, or should the five launch regions be brought to a genuine bar first?
5. **What is missing from the E0d design** that would make its result untrustworthy, beyond the confound
   already declared?
6. **Where else in the plan is an efficiency asserted rather than measured?** See §5 for the pattern.
7. **Is the "pace, don't cut" decision robust** at 41 areas, or does the arithmetic break somewhere the
   sprint would stall?

---

## 7. Status

All work committed to `main`. Nothing pushed. No paid golden run. No data rows shipped this session. Six
areas live, unchanged. Blind fixture destroyed (throwaway by design; deterministically rebuildable via
`scripts/strip_area_for_blind_validation.py`).
