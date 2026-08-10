# Prompt-iteration ceiling (lesson from v0.1 → v0.4)

**Type:** project

Across four prompt iterations (v0.1 → v0.4) against Sonnet 4.5, we hit a clear ceiling on what prompt-only changes can fix in alpha voice. Shallow rules land; deep changes don't.

## What landed reliably (shallow rules)

- Banned-phrase elimination: "bottom line," "clock is ticking," "but start anyway," "doing a lot of work," "densest" all got eliminated cleanly
- Banned-metaphor elimination: "land," "pivot," "execute," "circle back"
- Specific decline-template invocation when explicitly listed (Category 3 legal decline now invokes Pro Bono Ontario / ARCH correctly)
- Encouraging temporal reframes when explicit examples were given

## What did NOT land despite explicit prompt language

1. **Full acronym discipline** — even with a 25-acronym pre-send checklist at the top of the prompt and explicit failure-mode examples, the model still drops DTC, ODSP, DSO, CDB, CRA, CCB without spelling out at first use. The most-common acronyms are the most-leaked.
2. **Structural patterns** — "lead with capacity question before branching" pattern was given a full worked example; the model continued to jump straight into branches in Test 7.
3. **Specific-dollar arithmetic suppression** — three iterations of "don't compute the dollar answer yourself" + worked example showing the right pattern; the model continued to give specific dollar ranges with hedged language.
4. **Local-information hallucination** — the model surfaces specific phone numbers and organization names (e.g., "Community Living Hamilton at 905-523-0079") that aren't in Layer 1.

## The diagnosis

The pattern is consistent: prompt-only iteration produces shallow wins (specific phrase eliminations) that compound nicely but stops short on deeper changes (structural patterns, full discipline, arithmetic suppression). Adding more rules to the prompt has diminishing returns past ~16 enumerated principles.

## UPDATE 2026-06-01 — model swap + few-shot results (v0.5)

Two things were tested this session. Both findings are important and partly **revise** the diagnosis above.

**1. The Sonnet 4.5 → 4.6 swap resolved 5 of 6 persistent modes with NO prompt change.** Re-baselining v0.4 on 4.6: acronym leakage (down to 1 slip in 17 tests), capacity-question-first (T7), local-provider hallucination, gender guessing, and RDSP grant/bond conflation all came back clean. 4.6 simply follows the existing enumerated rules where 4.5 didn't. **Lesson: much of the "ceiling" above was a 4.5 adherence problem, not a prompt-design problem.** Always re-baseline on the current model before assuming a failure mode is real.

**2. Few-shot (Move 1) only partially fixed the one survivor: arithmetic suppression.** Added two complete worked exemplars after the Voice section (kept the enumerated voice list intact per scoped decision). Arithmetic violations dropped ~42% (12→7 fingerprint hits); T5 and T12 fully fixed. BUT the mode was **not eliminated**: the model still computed dollar totals in the dense landscape answer (T16) AND on T3 — *the exact scenario Exemplar A was written from*. So few-shot does NOT reliably suppress an ingrained arithmetic habit even with a near-identical exemplar present.

**Revised leverage ranking for arithmetic specifically:** the residue is shaped like a shallow-specific rule ("never multiply a credit by 15%", "never annualize a monthly figure ×12", "never add base+supplement"). That is the rule-shape that DOES stick. So the recommended next lever is **a surgical banned-arithmetic-operations rule in the anchoring section — not more few-shot and not prose.** (v0.6, not yet built.) See `notes/voice_tuning_findings.md` for the full scorecard.

## UPDATE 2026-06-02 — v0.7 settled as alpha-stable; three-strikes log adopted

v0.7 (affective-voice pass on top of v0.6's arithmetic discipline) was run full 17/17 on Sonnet 4.6 and **settled as the alpha-stable prompt**. Confirmed wins: arithmetic suppression held across the set (T3 — the old exemplar-twin failure — now clean), `int_*` rule-ID leaks went to **0/17** after the scrub, and the affective changes (acknowledge-before-solve, decision ownership, neutral language) landed on every applicable test.

**Process decision worth remembering:** rather than patch the prompt for every 1-in-17 slip, the product owner adopted a **three-strikes rule** logged in `notes/voice_calibration_log.md` — a polish-tier issue is only fixed once observed 3× (trust-damaging issues still fixed immediately). This operationalizes the ceiling lesson: a single shallow-rule slip is the expected residual rate, not a defect to chase. Three issues are currently logged at strike 1–2 (banned-idiom-in-headers, local-info hallucination in out-of-scope declines, borderline rate-computed program cap). Check that log before re-tuning voice.

## UPDATE 2026-06-03 — v0.2 golden suite (26 tests), first full run on opus-4-8: 26/26, 0 local fabrications

v0.7 was settled on Sonnet 4.6; this was the **first full-scale run of the settled prompt on the production model `claude-opus-4-8`**, against an expanded 26-test suite (the original 17 + Hamilton local depth 18–19 + the full-local-set tests 20–26). **Result: 26/26 pass.** Voice was untouched (only DATA changed: local tier grew to Hamilton+Peel+Toronto+Halton). Regression clean; new two-tier/routing/grounding capabilities all confirmed.

**Big confirmation of the "data fix beats voice tuning" thesis:** the original ceiling-list failure mode #4 (local-info hallucination) and VC-2 are now essentially **closed in-scope** — across ~15 Hamilton providers (T26), both Scarborough legal clinics with catchment (T21), and every fare/threshold/contact, **zero fabrications**; all verified grounded in Layer 1. What enumerated prompt rules alone couldn't fully suppress, the **local-tier grounding data + Hard rule 6** did. The only VC-2 residual now lives in the out-of-province path (T11 named "Disability Alliance BC" — correct org, no fabricated number this run; polish-tier, can't be data-fixed since out-of-scope for Ontario-only data). VC-1 ("make or break") and VC-3 (HATC rate×cap) did **not** recur. See `notes/golden_grading_v0.2_2026-06-03.md`.

## The structural move NOT YET tried

**Style-guide prose, not a rules list (Move 2).** Replace the ~1200-token enumerated "Voice calibration" section with ~700 words of prose. Deliberately NOT done this session (user chose Move 1 only). Untested whether it would help; lower priority now that most modes are clean on 4.6.

## Why this matters for future sessions

If a future session is trying to fix a persistent failure mode: (a) re-baseline on the current model FIRST — the swap to 4.6 erased most of the old ceiling; (b) for arithmetic specifically, a surgical operation-level ban is the indicated lever, not another exemplar.

## UPDATE 2026-06-17 — v0.7.4 (F7 batch from the usage review): 25/31, zero regressions

Three prompt fixes shipped (the 2026-06-16 [[usage-review-first-learnings]] batch), full 31-scenario Opus
gate **25 PASS / 6 FAIL, zero regressions** — and a clean demonstration of the "data/grounding beats prose"
thesis again: the **Toronto→McMaster** slip was NOT a deep behavior the prompt couldn't reach — it was a
**stale-prompt-prose** bug (the prose claimed Hamilton-only coverage while the served data had 5 tiers; the
model rationally distrusted the Toronto data). Fixing the prose + a one-line never-name-out-of-locale rule
closed it (new Test 32 PASS). The **alpha-caveat removal** is a textbook shallow-rule win — deleting the
emitting instruction + a universal guard took the caveat to **0/31** (and *fixed* baseline Tests 14/18 that
had been failing on it). **Residual confirmation:** the 6 failures are the *expected* shallow-residual rate —
the VC-4 "honest"-framing tic still slips intermittently in long answers (Tests 10/23; three-strikes governed,
not chased), the DSO "~2-year" timing figure gets phrased-not-printed (2/25), plus two assertion-calibration
misses (11, 29) where a correct answer fails the regex. None are regressions; all pre-existing. Evidence:
`golden_test_results_v074_full31_2026-06-17.json`. **Follow-up same day (commit `fb2febe`):** harness
calibration recognized 4 of the 6 (2, 11, 25, 29) as correct-but-mis-graded → suite **29/31**; the lone real
residual is the honest-tic (10, 23), deferred — the canonical "shallow slip you don't chase" under three-strikes.

## Related

- Sonnet 4.6 switch resolved most of these issues without prompt changes (4.6 had better structured-prompt adherence than 4.5). **NOTE: this is now historical — the project default is `claude-opus-4-8` (see [[model-and-runtime-config]]), used the same model both internally and externally. Future re-baselining is against Opus 4.8; the Sonnet-era findings above remain valid historical records of past runs but are not directly comparable to Opus 4.8 runs.**
- Voice-tuning session prompt: `session_handoff_voice_tuning.md` at project root.
