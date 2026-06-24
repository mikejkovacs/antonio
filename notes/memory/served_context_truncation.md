---
name: served-context-truncation
description: "The compact/served context truncates four prose fields per row; on our richest programs the operational tails are modelled-in-store but truncated out of what the model sees. Found 2026-06-24."
metadata:
  node_type: memory
  type: project
  originSessionId: pending
---

The served prompt is built from the **compact** artifact (`alpha_context_compact.txt`, copied to
`web/prompt/`), which is generated from `data/*.csv` by `scripts/build_alpha_context.py --mode=compact`.
Compact mode applies per-field length caps in `COMPACT_TRUNCATE`: **`program_mechanics` 650**,
`funding_period_rules` 500, `diagnosis_gate_notes` 400, `typical_annual_value_notes` 350 chars
(sentence-aware cut + " […]"). There is also a separate, untruncated **`alpha_context_full.txt`** — a
reference dump, **NOT** what the app serves.

**The trap (found 2026-06-24 via Sally W.'s Passport email):** the caps were set before the operational
layer got rich. On our deepest-modelled programs the field overruns the cap and the **tail is dropped from
the served prompt while still living in the store**. Passport `program_mechanics` = 3,263 chars, so only
the first ~650 (SERVICE OPTIONS + start of PMF) is served; **SUPPORTING DOCUMENTS (receipt rules), ADVANCES
(hardship advance), PRE-APPROVAL, MAA are truncated out** — `grep "SUPPORTING DOCUMENTS"
alpha_context_compact.txt` → 0. The must-serve facts survive **only because** they were given their own
dedicated `program_interactions` rows (payee exclusions, respite removal) — that rescue pattern masked how
much of the AD v1.1 ([[phase3-rowbuild-and-gated-answer-design]]) operational investment never reaches the
model. **"In store" ≠ "served."** This is the served-vs-store distinction of [[store-only-vs-served-gate]],
but a *third* failure mode: a field IS in `COMPACT_FIELDS` (served) yet still silently truncated.

**Practical consequence for answers:** verify against `alpha_context_compact.txt`, not the store, before
claiming Antonio "can answer X today." For Passport: TPR-no-upfront, no-carryover/deadline, and
DSO-(not-DTC)-eligibility ARE served; the **hardship advance** and the **receipt format / invoice-number
rule** are NOT (truncated) — so they need a served path before the model can surface them.

**STATUS — IMPLEMENTED + VALIDATED + SHIPPED 2026-06-24.** Pushed to origin/main; affected-subset golden
run (low-cost approach) done 2026-06-24: 10 scenarios covering the Passport-direct change (39 spend, 40
payee) + the other un-truncated programs (FMHC 15, Enhanced Respite 17, DSO gate 2, RDSP value 12) + the
length-sensitive ones (landscape 16, comparison-table 35, value preview 37, brevity 41). **9 PASS / 1 FAIL,
~$3.78, 0 errors. ZERO content regressions** — the lone fail (Test 12) is content-clean (RDSP + carry-forward
correct) and trips only the pre-existing VC-4 "honest"-framing tic (the F8 target, ~12-17% baseline residual,
unrelated to this change). No verbosity drift (lengths well under the guards). Full 41-suite regression gate
NOT separately run — the affected-subset is the validation per [[gated-opus-run-approval]]. The implementation:
All four
`COMPACT_TRUNCATE` caps raised to safety ceilings above each field's live max (program_mechanics 650→4000,
funding_period_rules 500→1000, diagnosis_gate_notes 400→800, typical_annual_value_notes 350→900); added
`report_compact_truncations()` → stderr warning on regenerate (reports clean now); enriched the Passport
receipt rule (formats + invoice-number-or-'Y'). validate_data ✅, artifacts-in-sync ✅, served compact now
carries SUPPORTING DOCUMENTS + ADVANCES (+~3.8K tokens, ~210K total). **It's a served change → the paid
golden regression gate is owner-gated and DEFERRED to the next cycle** ([[gated-opus-run-approval]]); watch
the length backstops (4500/3500/3200) + Passport scenarios 38/40, and consider a new scenario locking the
now-served advance / receipt-rule behavior. Committed locally; pending push + golden.

**Original fix plan (logged to `notes/roadmap.md` parking lot):** raise/remove the caps — un-truncating all four fields
across all 127 programs ≈ **+15K chars / ~+3.7K tokens** on a ~207K-token prefix (**under 2%**, cached) —
plus a truncation-visibility check so future silent drops become a visible flag. **It's a served change →
golden-gated** ([[gated-opus-run-approval]]); regenerate via `scripts/regenerate_artifacts.sh` and the
CI artifacts-in-sync check enforces the committed `.txt` match. Near-term stopgap; **F1 (RAG) makes caps
obsolete** (retrieval sends full rows). Discovery context:
`notes/user_feedback/2026-06-24_caregiver_SallyW_passport.md`. Relates to [[data-integrity-guard]],
[[golden-run-cost-forecasting]].
