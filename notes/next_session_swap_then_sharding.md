# Handoff — Sonnet swap, then sharding build (3 sessions)

*Execution handoffs for the decided plan in `notes/retrieval_design.md` (canonical; read it first in every session). Order is fixed: **Session 1 = Sonnet swap → Session 2 = sharded renderer (store-only) → Session 3 = seam + gate + ship.** Design is settled — these sessions execute, they do not re-litigate. **Model: Opus 4.8-class is sufficient for all three** (well-specified execution); escalate to a stronger model only if a gate run surfaces a genuine design fork (e.g., the two-arm diff shows recall regressions that classification fixes can't close).*

**⚠️ STANDING LESSON FROM SESSION 1 (2026-08-10) — cost two paid runs and two broken production answers:**
**Verify runtime config at the WIRE, not in the source.** Reading the code proved nothing, twice:
(a) omitting `thinking` means OFF on `claude-opus-4-8` but ADAPTIVE on `claude-sonnet-5` — the default
flipped between generations; (b) setting `providerOptions.anthropic.thinking = {type:"disabled"}` is
**silently dropped** by `@ai-sdk/anthropic` v3, which only forwards `thinking` when *enabled* — so the
"explicit" config was a no-op and shipped thinking-ON to real caregivers. Both were invisible in review.
If a config value matters, intercept the outgoing request body (`createAnthropic({ fetch })`) and assert
on it, or confirm it from logged usage (thinking-off shows an output/visible-token ratio ≈1.34;
thinking-on ≈3.3).

**Standing rules for all sessions:** faster-operating-model (autonomy; stop points = paid golden run · production push · genuine judgment fork). Grounding rule and proactivity-is-the-product are non-negotiable — no change may narrow what the model can see relative to the design. Memory store is single-source (edit `notes/memory/` + commit same turn). Commit each completed chunk to main; pause before pushing.

---

## SESSION 1 — Sonnet-5 swap ✅ DONE (shipped 2026-08-10)

*Kept as a record; do not re-run. Commits `8c9a9d9`, `512d794`, `a359b91`, plus the close-out.*

**Shipped:** `claude-sonnet-5`, **thinking OFF (explicit)**, `max_tokens` 16000 — identical in production
and the harness. Canonical record: memory `model-and-runtime-config`. Prompt **v0.9.2**. Baseline =
`golden_test_results.json` (2026-08-10 thinking-off run, 38/44).

**Result (clean comparison, thinking-off both sides):** Sonnet-5 *beats* Opus — 38/44 vs 32/44 machine,
median 14.6s vs 19.2s, 0.40× cost, honest-tic 2/44 vs 7/44, zero content regressions, proactivity +
discovery canaries intact.

**Three things the next sessions must inherit:**
1. **The thinking-default trap.** Omitting `thinking` = OFF on `claude-opus-4-8` but ADAPTIVE on
   `claude-sonnet-5`. It silently confounded two full runs. **Always set it explicitly.** The harness now
   has `--thinking` and stamps `model`/`thinking`/`max_tokens` into every result record.
2. **Latency is now a real constraint, not a footnote.** The chat route's `maxDuration = 60` (Vercel
   Hobby) truncates the stream AND skips the Neon log write when breached. Thinking-high breached it on
   5 of 48 calls. Any config change must be latency-checked, not just content-graded.
3. **Assertion-brittleness debt.** Of the 6 remaining machine failures, **#2, #6, #28 are regex
   word-form artifacts, not behavior** (e.g. "does he have" vs the regex's "do you have"; Opus fails #2
   only because markdown bold breaks `at 16`). These were deliberately NOT calibrated against the run
   that was grading them. Pay this down against a run that isn't the gate.

**Accepted residuals (logged, not chased):** #37 length overrun (4182 > 3500 cap — third strike on the
length rule per `prompt-iteration-ceiling`, F8); honest-tic 2/44 (F8); the out-of-province VC-2 residual
(#11 names BC's PWD designation to route — Opus does the same).

**Also fixed in passing:** production had NO explicit `maxOutputTokens` (served the SDK default while the
harness graded 16000); `getPromptVersion()` was stamping every Neon row `voice v0.1 / Layer1 v?` by
regexing the decline-map's version — now a sidecar written by `regenerate_artifacts.sh` and CI-guarded;
the harness cost line hardcoded Opus rates and overstated Sonnet runs ~2×.

---

## SESSION 2 — Sharded renderer + classification validation (store-only; no paid runs, no push)

*Paste from here.*

**Operate autonomously end-to-end.** This session has NO paid runs and NO production push — there are no stop points unless you hit a genuine judgment fork; execute the whole thing and report once. **Ground truth is the repo + project memory, not this prompt:** ground yourself first (including the Session-1 close-out commits); wherever current repo/memory state disagrees with an instruction here, the repo wins.

You're picking up **Antonio**. Job: make the renderer emit the sharded artifacts, with classification enforced — **without changing a served byte** (`alpha_context_compact.txt` must remain byte-identical → store-only, no golden gate this session; verify with `git diff --quiet` on the compact after regen, per memory `store-only-vs-served-gate`).

Read first: `notes/retrieval_design.md` — **start with the CORRECTIONS banner at the top** (2026-08-10): its token counts are chars/4 and understate reality ~54% (real served prefix is **358K**, so core ≈ 236K real / per-area ≈ 254K real, not 165K), and every dollar figure is at Opus rates. Build to the *ratios*, not the absolute numbers, and re-derive the size warnings in real tokens. Then §4.1 artifacts + classification rules; §2.1 target sizes; §9 Layer-2 invariants. Files: `scripts/build_alpha_context.py`, `scripts/validate_data.py`, `scripts/regenerate_artifacts.sh`, the `data/*.csv` sources.

**Config note:** live model is `claude-sonnet-5`, thinking OFF (memory `model-and-runtime-config`). This session runs no model calls, so it doesn't matter here — but don't "fix" the harness defaults.

**Steps:**
1. **Classification module** (in `build_alpha_context.py` or a shared helper): `service_area_of(municipality)` from `geography_crosswalk` (upper_tier for two-tier; municipality for single-tier; **Barrie/Orillia → County of Simcoe** — service-area grouping); `classify_program(row)` (local_on → its area; else core); `classify_interaction(row)` (collect `prog_` refs across all columns → all-local-in-one-area = that slice; refs in >1 area = universal → core — today exactly 1 row, `int_aoda_support_person_transit_universal`; no local refs = core); `classify_resource(row)` (provincial_on → core); joins follow their program; crosswalk rows → their area.
2. **Emit modes:** `--mode=core` → `alpha_context_core.txt` (system prompt, decline templates, reworked schema overview, fed/prov programs, requirements, evidence, fed/prov joins, core interactions, fund-spend, diagnoses, provincial resources, **coverage index**); `--mode=slices` → one `alpha_context_slice_<slug>.txt` per area (local programs, resources, area crosswalk rows incl. aliases, local joins, single-area interactions, that area's routing prose). Keep `--mode=compact`/`--mode=full` byte-identical.
3. **Schema-overview rework (core copy only):** the per-area two-tier narratives currently inline in `schema_compact_summary()` move to their slices; the core copy describes the core+slice structure, the parallel-axes geography guidance (province-general), and the coverage index. The compact copy keeps the current text (byte-identical constraint).
4. **Coverage index (derived, drift-proof):** from `_area_groups()` + per-area program/resource counts — every covered area with municipalities + one line each; states plainly that other areas get provincial front-door routing. Lives in core.
5. **Validation:** extend `validate_data.py` — (a) classification totality: every program/resource/interaction/join/crosswalk row classifies to exactly one of {core, exactly-one-area}; a local-touching interaction spanning >1 area FAILS unless carried on an explicit universal-rules allowlist; (b) slice-size report (warn if any slice > 25K tok or core > 200K — early drift signal vs `retrieval_design.md` §2.1). Extend `scripts/regenerate_artifacts.sh` + the CI artifacts-in-sync check to core+slices. **Note the script moved/gained a step:** it now also writes `web/prompt/prompt_version.txt` (the prompt-version sidecar the Neon log stamps from), and the CI check covers that file — don't drop it when you extend the list.
6. **Reconstruction check (one-off script, keep in `scripts/`):** every rendered row of the compact artifact appears in exactly one of core/slices, and vice versa — zero lost, zero duplicated (modulo the schema-overview prose deltas, which the script whitelists). This is the recall-by-construction proof at the artifact level.
7. **Assertion calibration (free, no API spend) — pay down the debt Session 1 deliberately left.**
   Golden assertions fail on regex word-forms while the answers are correct: #28 asks "**does he** have
   anything written…" against a pattern accepting only "do you have"; #6 says "already **covers**" vs
   "already covered"; #2 conveys the timing as "start this week, at 17" and Opus fails the same item only
   because markdown bold breaks `at 16`. Recalibrate against the BANKED baseline
   (`golden_test_results.json`) and re-grade for free — **never against a run you are currently gating**,
   which turns a floor into a rubber stamp. Target: the machine floor should stop understating quality by
   ~7% before Session 3's two-arm gate uses it as the ruler.
8. **Close-out:** commit; expected sizes vs plan (~core 153K, slices 10–15K) noted in the commit message; no memory changes needed beyond a progress line in `retrieval-sharding-decision` if sizes deviate materially. **Then edit the SESSION 3 block in this file** with anything this session changed that it should know (module/file names, flag spellings, size deviations) and commit — Session 3 pastes its block verbatim.

**Layer-2 invariants to honor in anything you touch (from `retrieval_design.md` §9):** no per-user or per-request byte may ever precede the shared blocks; slice logic must support a slice *set*, not a single slice.

---

## SESSION 3 — Seam + locale matcher + two-arm gate + ship

*Paste from here.*

**Operate autonomously end-to-end.** Execute without checking in; the ONLY stop points are (1) the paid two-arm gate run (spend estimate + go-ahead first), (2) the production push (confirm what goes live), (3) the named escalation in step 5 (a recall regression classification fixes can't close).

**⚠️ TWO THINGS SESSION 1 LEARNED THE HARD WAY — carry them:**
- **Both arms MUST run `--thinking disabled`** (the shipped config). Omitting `thinking` means different things on different models and silently confounded two full runs in Session 1. The harness stamps the config into every record — check it in the results file, don't trust the invocation.
- **Grade latency, not just content.** The chat route's `maxDuration = 60` truncates mid-stream and skips the Neon log write when breached. Sharding *should* cut prefill time, but verify it: report median/p90/max and any call >60s alongside the machine grade. **Distinguish TTFT from total generation** — the harness is non-streaming, so its `duration` is TOTAL time; production streams, and what a caregiver experiences is time-to-first-token. Measured 2026-08-10 in production: a COLD 358K-token prefill delivered its first token in <10s, so prefill is NOT the bottleneck people feel. The 60s ceiling is about total generation.
- **PREREQUISITE — do the `@ai-sdk/anthropic` v3 → v4 upgrade BEFORE this session, as its own change.** v3 silently drops `thinking:{type:"disabled"}` (the route currently sets it via a `createAnthropic({ fetch })` wire injection; v4 sends it natively and the hack becomes removable). The sharded design needs TWO `cache_control` breakpoints — exactly the provider code path a major bump changes — so upgrading *during* this session would confound "sharding is wrong" with "the upgrade broke caching". Verify the upgrade with a couple of live turns + a wire check + `cache_read` in Neon, then start here. **Ground truth is the repo + project memory, not this prompt:** ground yourself first (including Session 1–2 close-out commits); wherever current repo/memory state disagrees with an instruction here, the repo wins.

You're picking up **Antonio**. Job: wire the sharded artifacts into the serving path, prove zero recall loss with the two-arm golden diff, and ship. Read first: `notes/retrieval_design.md` (§4.2–§5, §9 amendments). Prereqs: Session 1 shipped (production + baseline = sonnet-5), Session 2 merged (core/slice artifacts + validation green).

**Steps:**
1. **Seam:** `web/lib/context.ts` → `assembleSystemPrompt(areas: string[])` returning an ordered block list: `[{text: core, cache_control}, ...slices in canonical (file-emit) order, cache_control on the LAST slice block]`; empty `areas` → core only. Chat route maps blocks to system content with cache breakpoints (2 of 4 used). `getPromptVersion()` reads from core. Update the stale `retrieval_design.md` pointer comment in this file.
2. **Locale matcher:** build-time artifact derived from `geography_crosswalk` (JSON: municipality names, former-municipality aliases, area names/aliases like "Peel"/"York Region" → area slug; any token mapping to >1 area is auto-excluded as ambiguous — this catches bare "York" mechanically). Runtime `web/lib/locale.ts`: case-insensitive word-boundary match over **user + assistant** turns; recompute from full history per request (stateless — no conversation-state store needed); matched set = attached slices, sticky by construction since history only grows. Unit-test: Bramalea→Peel, Stayner→Simcoe, Barrie→Simcoe, bare "York"→no attach, "York Region"→York, "Mississauga — part of the Region of Peel" (assistant bridge)→Peel.
3. **Harness:** `run_golden_tests.py --context-mode=full|sharded`. Add an explicit `area` field per scenario in `golden_scenarios.py` (`None` for locale-unknown scenarios); sharded mode assembles core + that scenario's slice via the same production code path (import it or mirror it exactly — drift here invalidates the gate).
4. **New scenarios (5):** (i) locale-unknown → fed/prov answer complete on core-only + asks locale naturally; (ii) locale stated turn 2 → slice attaches, local answer correct; (iii) uncovered area (Ottawa) → honest coverage answer from the index + provincial front door, no invented local specifics; (iv) former-municipality alias in the family context (Bramalea); (v) ambiguous bare "York" → clarifies before naming local programs. Write assertions in `golden_assertions.py`; scenarios doc regenerates via `gen_scenarios_doc.py`.
5. **Two-arm gate (STOP POINT — paid):** estimate ≈ **$9.50 on sonnet-5** (measured: a full 44 thinking-off run is **$4.76**; two arms ≈ $9.5 + subset iteration). Was quoted $12–15 pre-swap (44×2 arms warm + the 5 new scenarios + subset iteration headroom), get go-ahead. Run Arm A (`--context-mode=full`) vs Arm B (`--context-mode=sharded`), same model, diff machine results AND per-scenario program-mention sets (small diff script; commit it). **Ship bar: zero content regressions B vs A; canaries #3/#7/#28 identical on substance; the 5 new scenarios pass.**
**Additionally: re-read the proactivity canaries by hand.** Proactivity is human-graded by design — the machine count cannot answer it. Session 1's evidence that proactivity survives thinking-off rests on the reasoning being pre-structured in Layer 1; sharding removes ~30% of that from any request, so this is exactly where it could break. If it degrades under sharding, `effort: low` with thinking ON is the next rung to try — NOT `effort: high` (which breaches the 60s ceiling). Iterate on affected subsets, full two-arm as the final gate. If B shows a recall regression that classification fixes can't close → STOP (judgment fork; escalate to the owner with the diff).
6. **Ship (STOP POINT — push):** confirm what goes live (seam + matcher + sharded artifacts; compact stays as the golden Arm-A reference), deploy in a batched window (`warmer:on` if warranted), then verify in production: one conversation without locale then with; check Neon-logged usage — `cache_read_input_tokens` ≈ core(+slice) size on turn 2+, `input_tokens` small. That usage check is the proof the cache cascade works as designed.
7. **Close-out:** memories — `retrieval-sharding-decision` → SHIPPED + measured sizes/costs; `prompt-coverage-sync` note (coverage index is derived → drift-proof; check_coverage_sync scope update); MEMORY.md. Roadmap: log the revisit triggers (§8) and the Layer-2 amendments (§9) as standing constraints. Then the instrumentation track (anon-ID + cost telemetry) is next per `cost-to-serve-efficiency-plan`.
