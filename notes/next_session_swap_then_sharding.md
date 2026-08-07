# Handoff — Sonnet swap, then sharding build (3 sessions)

*Execution handoffs for the decided plan in `notes/retrieval_design.md` (canonical; read it first in every session). Order is fixed: **Session 1 = Sonnet swap → Session 2 = sharded renderer (store-only) → Session 3 = seam + gate + ship.** Design is settled — these sessions execute, they do not re-litigate. **Model: Opus 4.8-class is sufficient for all three** (well-specified execution); escalate to a stronger model only if a gate run surfaces a genuine design fork (e.g., the two-arm diff shows recall regressions that classification fixes can't close).*

**Standing rules for all sessions:** faster-operating-model (autonomy; stop points = paid golden run · production push · genuine judgment fork). Grounding rule and proactivity-is-the-product are non-negotiable — no change may narrow what the model can see relative to the design. Memory store is single-source (edit `notes/memory/` + commit same turn). Commit each completed chunk to main; pause before pushing.

---

## SESSION 1 — Sonnet-5 answer-design pass + re-baseline + production swap

*Paste from here.*

You're picking up **Antonio**. Job: make the already-validated `claude-sonnet-5` swap **clean**, then execute it. Capability is proven (memory `sonnet5-solo-golden-eval`: 0 reasoning regressions on the full 44, canaries #3/#7/#28 pass; artifact `golden_test_results_sonnet5.json`); what remains is style-tuning + re-baseline + swap. **Timebox the style work — if it drags past one session, ship the swap with the best prompt you have and log residuals to the roadmap. Sharding (Sessions 2–3) must not queue behind style-tuning.**

Ground yourself: memories `sonnet5-solo-golden-eval`, `answer-design-thread`, `pre-send-check-over-prose`, `prompt-iteration-ceiling` (three-strikes log governs tuning), `opus-48-default-model`, `feedback-clean-eval-loop`, `golden-run-cost-forecasting`. Files: `alpha_system_prompt.md` (live v0.9.1), `notes/answer_design.md`, `scripts/golden_assertions.py`, `golden_test_results_sonnet5.json` (the 9 machine-fails), `scripts/run_golden_tests.py`.

**Steps:**
1. **Assertion fixes (test-side, not golden-gated):** #12 (RDSP retroactivity spell-out regex), #27 (65+ decline routing regex too narrow), #38 ("isn't the final word" vs "end"). Loosen to accept the correct-behavior phrasings Sonnet produced — check each against the actual Sonnet response text before editing.
2. **Sonnet-targeted answer-design pass** on `alpha_system_prompt.md` (bump prompt version; log in the version changelog above the sentinel): (a) conciseness instruction targeting the #37/#30 verbosity overruns (positive statement of desired length, not a "don't"); (b) reinforce inline-link and lead-with-first-action beats (#16/#35); (c) tactful income ask (#29 — the "what's your household income" bluntness; align with the earned-not-asked posture); (d) extend the pre-send mechanical tic scan to catch "to be straight" (#11) per `pre-send-check-over-prose`. Respect `prompt-iteration-ceiling`: shallow rules land; if a rule needs a third rewrite, stop and log it (F8 residual).
3. **Regenerate + verify:** `./regenerate_artifacts.sh` (final step, per `data-integrity-guard`); `git diff` shows the compact artifact changed → **served change → golden-gated**.
4. **Re-baseline run (STOP POINT — paid):** estimate ≈ **$6 at Sonnet intro pricing** (full 44, warm-cached), get go-ahead, then `python3 scripts/run_golden_tests.py --model claude-sonnet-5 --max-tokens 16000` → grade with the two-gate method (machine floor + manual read vs the Opus baseline). **Bar: 0 content regressions; the 6 style fails resolved or explicitly accepted.** This run becomes the new standing baseline → write it to `golden_test_results.json` (clean-eval rule: one source of truth).
5. **Production swap (STOP POINT — push):** grep the repo for `claude-opus-4-8` and classify each hit (caller vs doc/baseline): the web chat route model constant, harness `MODEL` default, any max_tokens/thinking config — production must match the harness config exactly (sonnet-5, max_tokens 16000, adaptive thinking). Fix the harness cost line that hardcodes Opus rates → per-model pricing table. Confirm what goes live, deploy, spot-check one live conversation + Neon log row (model + prompt version stamp).
6. **Close-out:** update memories `opus-48-default-model` (default is now sonnet-5 — rename/rewrite), `sonnet5-solo-golden-eval` (swap SHIPPED), MEMORY.md lines; note in `notes/roadmap.md` any accepted style residuals. Batch the deploy with a `warmer:on` window if beta traffic warrants (memory `warmer-cost-discipline`).

Known constraint to carry: Sonnet 5 does not support mid-conversation `system`-role messages (nothing in production uses them today; relevant to future Layer-2 injection design only — see `retrieval_design.md` §9.3).

---

## SESSION 2 — Sharded renderer + classification validation (store-only; no paid runs, no push)

*Paste from here.*

You're picking up **Antonio**. Job: make the renderer emit the sharded artifacts, with classification enforced — **without changing a served byte** (`alpha_context_compact.txt` must remain byte-identical → store-only, no golden gate this session; verify with `git diff --quiet` on the compact after regen, per memory `store-only-vs-served-gate`).

Read first: `notes/retrieval_design.md` (§4.1 artifacts + classification rules; §2.1 target sizes; §9 Layer-2 invariants). Files: `scripts/build_alpha_context.py`, `scripts/validate_data.py`, `regenerate_artifacts.sh`, the `data/*.csv` sources.

**Steps:**
1. **Classification module** (in `build_alpha_context.py` or a shared helper): `service_area_of(municipality)` from `geography_crosswalk` (upper_tier for two-tier; municipality for single-tier; **Barrie/Orillia → County of Simcoe** — service-area grouping); `classify_program(row)` (local_on → its area; else core); `classify_interaction(row)` (collect `prog_` refs across all columns → all-local-in-one-area = that slice; refs in >1 area = universal → core — today exactly 1 row, `int_aoda_support_person_transit_universal`; no local refs = core); `classify_resource(row)` (provincial_on → core); joins follow their program; crosswalk rows → their area.
2. **Emit modes:** `--mode=core` → `alpha_context_core.txt` (system prompt, decline templates, reworked schema overview, fed/prov programs, requirements, evidence, fed/prov joins, core interactions, fund-spend, diagnoses, provincial resources, **coverage index**); `--mode=slices` → one `alpha_context_slice_<slug>.txt` per area (local programs, resources, area crosswalk rows incl. aliases, local joins, single-area interactions, that area's routing prose). Keep `--mode=compact`/`--mode=full` byte-identical.
3. **Schema-overview rework (core copy only):** the per-area two-tier narratives currently inline in `schema_compact_summary()` move to their slices; the core copy describes the core+slice structure, the parallel-axes geography guidance (province-general), and the coverage index. The compact copy keeps the current text (byte-identical constraint).
4. **Coverage index (derived, drift-proof):** from `_area_groups()` + per-area program/resource counts — every covered area with municipalities + one line each; states plainly that other areas get provincial front-door routing. Lives in core.
5. **Validation:** extend `validate_data.py` — (a) classification totality: every program/resource/interaction/join/crosswalk row classifies to exactly one of {core, exactly-one-area}; a local-touching interaction spanning >1 area FAILS unless carried on an explicit universal-rules allowlist; (b) slice-size report (warn if any slice > 25K tok or core > 200K — early drift signal vs `retrieval_design.md` §2.1). Extend `regenerate_artifacts.sh` + the artifacts-in-sync check to core+slices.
6. **Reconstruction check (one-off script, keep in `scripts/`):** every rendered row of the compact artifact appears in exactly one of core/slices, and vice versa — zero lost, zero duplicated (modulo the schema-overview prose deltas, which the script whitelists). This is the recall-by-construction proof at the artifact level.
7. **Close-out:** commit; expected sizes vs plan (~core 153K, slices 10–15K) noted in the commit message; no memory changes needed beyond a progress line in `retrieval-sharding-decision` if sizes deviate materially.

**Layer-2 invariants to honor in anything you touch (from `retrieval_design.md` §9):** no per-user or per-request byte may ever precede the shared blocks; slice logic must support a slice *set*, not a single slice.

---

## SESSION 3 — Seam + locale matcher + two-arm gate + ship

*Paste from here.*

You're picking up **Antonio**. Job: wire the sharded artifacts into the serving path, prove zero recall loss with the two-arm golden diff, and ship. Read first: `notes/retrieval_design.md` (§4.2–§5, §9 amendments). Prereqs: Session 1 shipped (production + baseline = sonnet-5), Session 2 merged (core/slice artifacts + validation green).

**Steps:**
1. **Seam:** `web/lib/context.ts` → `assembleSystemPrompt(areas: string[])` returning an ordered block list: `[{text: core, cache_control}, ...slices in canonical (file-emit) order, cache_control on the LAST slice block]`; empty `areas` → core only. Chat route maps blocks to system content with cache breakpoints (2 of 4 used). `getPromptVersion()` reads from core. Update the stale `retrieval_design.md` pointer comment in this file.
2. **Locale matcher:** build-time artifact derived from `geography_crosswalk` (JSON: municipality names, former-municipality aliases, area names/aliases like "Peel"/"York Region" → area slug; any token mapping to >1 area is auto-excluded as ambiguous — this catches bare "York" mechanically). Runtime `web/lib/locale.ts`: case-insensitive word-boundary match over **user + assistant** turns; recompute from full history per request (stateless — no conversation-state store needed); matched set = attached slices, sticky by construction since history only grows. Unit-test: Bramalea→Peel, Stayner→Simcoe, Barrie→Simcoe, bare "York"→no attach, "York Region"→York, "Mississauga — part of the Region of Peel" (assistant bridge)→Peel.
3. **Harness:** `run_golden_tests.py --context-mode=full|sharded`. Add an explicit `area` field per scenario in `golden_scenarios.py` (`None` for locale-unknown scenarios); sharded mode assembles core + that scenario's slice via the same production code path (import it or mirror it exactly — drift here invalidates the gate).
4. **New scenarios (5):** (i) locale-unknown → fed/prov answer complete on core-only + asks locale naturally; (ii) locale stated turn 2 → slice attaches, local answer correct; (iii) uncovered area (Ottawa) → honest coverage answer from the index + provincial front door, no invented local specifics; (iv) former-municipality alias in the family context (Bramalea); (v) ambiguous bare "York" → clarifies before naming local programs. Write assertions in `golden_assertions.py`; scenarios doc regenerates via `gen_scenarios_doc.py`.
5. **Two-arm gate (STOP POINT — paid):** estimate ≈ **$12–15 on sonnet-5** (44×2 arms warm + the 5 new scenarios + subset iteration headroom), get go-ahead. Run Arm A (`--context-mode=full`) vs Arm B (`--context-mode=sharded`), same model, diff machine results AND per-scenario program-mention sets (small diff script; commit it). **Ship bar: zero content regressions B vs A; canaries #3/#7/#28 identical on substance; the 5 new scenarios pass.** Iterate on affected subsets, full two-arm as the final gate. If B shows a recall regression that classification fixes can't close → STOP (judgment fork; escalate to the owner with the diff).
6. **Ship (STOP POINT — push):** confirm what goes live (seam + matcher + sharded artifacts; compact stays as the golden Arm-A reference), deploy in a batched window (`warmer:on` if warranted), then verify in production: one conversation without locale then with; check Neon-logged usage — `cache_read_input_tokens` ≈ core(+slice) size on turn 2+, `input_tokens` small. That usage check is the proof the cache cascade works as designed.
7. **Close-out:** memories — `retrieval-sharding-decision` → SHIPPED + measured sizes/costs; `prompt-coverage-sync` note (coverage index is derived → drift-proof; check_coverage_sync scope update); MEMORY.md. Roadmap: log the revisit triggers (§8) and the Layer-2 amendments (§9) as standing constraints. Then the instrumentation track (anon-ID + cost telemetry) is next per `cost-to-serve-efficiency-plan`.
