# Handoff — Sonnet swap, then sharding build (5 sessions)

*Execution handoffs for the decided plan in `notes/retrieval_design.md` (canonical; read it first in every session — **its CORRECTIONS banner first**). Order is fixed: **Session 1 = Sonnet swap ✅ DONE → Session 2 = sharded renderer, store-only ✅ DONE → Session 2A = SDK patch bump + wire guard (v4 refuted) ✅ DONE → Session 3 = seam + gate + ship → Session 3A = teach the onboarding runbook + skills about sharding (docs-only fast-follow).** Design is settled — these sessions execute, they do not re-litigate. **Model: Opus 4.8-class is sufficient** (well-specified execution); escalate only if a gate surfaces a genuine design fork.*

**⚠️ STANDING LESSON FROM SESSION 1 (2026-08-10) — cost two paid runs and two broken production answers:**
**Verify runtime config at the WIRE, not in the source.** Reading the code proved nothing, twice:
(a) omitting `thinking` means OFF on `claude-opus-4-8` but ADAPTIVE on `claude-sonnet-5` — the default
flipped between generations; (b) setting `providerOptions.anthropic.thinking = {type:"disabled"}` is
**silently dropped** by `@ai-sdk/anthropic` v3, which only forwards `thinking` when *enabled* — so the
"explicit" config was a no-op and shipped thinking-ON to real caregivers. Both were invisible in review.
If a config value matters, intercept the outgoing request body (`createAnthropic({ fetch })`) and assert
on it, or confirm it from logged usage (thinking-off shows an output/visible-token ratio ≈1.34;
thinking-on ≈3.3 — both measured 2026-08-10). **Corollary from Session 2A: provider-version drift is a
silent config change on this project** — 3.0.93 fixed the thinking bug *inside* the existing `^3.0.81`
range, so a clean `npm install` alone could change serving behavior with no code diff. `assertWireInvariants`
(`web/lib/anthropic.ts`) + `npm run verify:turns` are the standing guards.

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

**Operate autonomously end-to-end.** This session has NO paid runs, NO production push, and touches no serving code — nothing here can reach a user, so there are no stop points unless you hit a genuine judgment fork; execute the whole thing and report once. **Ground truth is the repo + project memory, not this prompt:** ground yourself first (including the Session-1 close-out commits); wherever current repo/memory state disagrees with an instruction here, the repo wins.

You're picking up **Antonio**. Job: make the renderer emit the sharded artifacts, with classification enforced — **without changing a served byte**. The one hard check this session has is exactly that: after regenerating, `git diff --quiet alpha_context_compact.txt web/prompt/` must pass (store-only → no golden gate, per memory `store-only-vs-served-gate`).

Read first: `notes/retrieval_design.md` — **start with the CORRECTIONS banner** (2026-08-10). Its token counts are chars/4 units that understate real tokens ~54% (MEASURED: served prefix = 358K real tokens, not "232K"), and its dollar figures are at Opus rates (~2.5× too high). **Build to the ratios, not the absolute numbers:** core ≈ 66% of the compact artifact, each slice ≈ 4–6%. Then §4.1 (artifacts + classification rules), §2.1 (section split), §9 (Layer-2 invariants). Files: `scripts/build_alpha_context.py`, `scripts/validate_data.py`, `scripts/regenerate_artifacts.sh`, `data/*.csv`.

**Config note:** live model is `claude-sonnet-5`, thinking OFF (memory `model-and-runtime-config`). This session makes no model calls — and don't "fix" harness defaults in passing.

**Steps:**
1. **Classification module** (in `build_alpha_context.py` or a shared helper): `service_area_of(municipality)` from `geography_crosswalk` (upper_tier for two-tier; municipality for single-tier; **Barrie/Orillia → County of Simcoe** — service-area grouping); `classify_program(row)` (local_on → its area; else core); `classify_interaction(row)` (collect `prog_` refs across all columns → all-local-in-one-area = that slice; local refs in >1 area = universal → core; no local refs = core); `classify_resource(row)` (provincial_on → core); joins follow their program; crosswalk rows → their area. (MEASURED 2026-08-07: exactly one multi-area interaction exists, `int_aoda_support_person_transit_universal` — your validator re-derives this; don't hardcode it.)
2. **Emit modes:** `--mode=core` → `alpha_context_core.txt` (system prompt, decline templates, reworked schema overview, fed/prov programs, requirements, evidence, fed/prov joins, core interactions, fund-spend, diagnoses, provincial resources, **coverage index**); `--mode=slices` → one `alpha_context_slice_<slug>.txt` per area (local programs, resources, area crosswalk rows incl. aliases, local joins, single-area interactions, that area's routing prose). `--mode=compact`/`--mode=full` stay byte-identical.
3. **Schema-overview rework (core copy only):** the per-area two-tier narratives inline in `schema_compact_summary()` move to their slices; the core copy describes the core+slice structure, the province-general geography guidance, and the coverage index. The compact copy keeps its current text (byte-identical constraint).
4. **Coverage index (derived, drift-proof):** from `_area_groups()` + per-area program/resource counts — every covered area with municipalities + one line each; states plainly that other areas get provincial front-door routing. Lives in core.
5. **Validation:** extend `validate_data.py` — (a) classification totality: every program/resource/interaction/join/crosswalk row classifies to exactly one of {core, exactly-one-area}; a local-touching interaction spanning >1 area FAILS unless on an explicit universal-rules allowlist; (b) size report **in ratios**: core and each slice as % of the compact artifact (chars is fine — same units both sides); warn if core > 70% or any slice > 8% (drift signal vs the §2.1 split). Extend `scripts/regenerate_artifacts.sh` + the CI artifacts-in-sync check to core+slices — **the script now also writes `web/prompt/prompt_version.txt`** (the Neon version-stamp sidecar, CI-guarded); keep it when you extend the list.
6. **Reconstruction check (one-off script, keep in `scripts/`):** every rendered row of the compact artifact appears in exactly one of core/slices, and vice versa — zero lost, zero duplicated (modulo the schema-overview prose deltas, which the script whitelists). This is the recall-by-construction proof at the artifact level, and it is this session's *observable* verification — the sharded artifacts are proven equivalent to the served one by diffing rendered content, not by reading the classification code.
7. **Assertion calibration (free, no API spend) — pay down the debt Session 1 deliberately left.** #28's regex accepts only "do you have" (the answer said "does he have"); #6 "already covers" vs "already covered"; #2 fails only because markdown bold breaks `at 16`. Recalibrate against the BANKED baseline (`golden_test_results.json`, the 2026-08-10 thinking-off run) and re-grade for free — **never against a run you are currently gating**, which turns a floor into a rubber stamp. Target: the machine floor stops understating quality (~7%) before Session 3 uses it as the ruler.
8. **Close-out:** commit, with measured core/slice ratios in the commit message; add a progress line to memory `retrieval-sharding-decision` only if ratios deviate materially from the §2.1 split. **Then edit the SESSION 2A and SESSION 3 blocks in this file** with anything this session changed that they should know (module/file names, flag spellings, ratio deviations) and commit — each later session pastes its block verbatim.

**Layer-2 invariants to honor in anything you touch (from `retrieval_design.md` §9):** no per-user or per-request byte may ever precede the shared blocks; slice logic must support a slice *set*, not a single slice.

---

## SESSION 2 — ✅ DONE (store-only, 2026-08-10). Commits `822da74`, `218dd68`

*Kept as a record; do not re-run.* Compact artifact regenerates **byte-identical** — `git diff --quiet alpha_context_compact.txt web/prompt/` passes. No paid runs, nothing pushed.

**Shipped to the repo (nothing serves it yet):**
- `scripts/shard_classify.py` — the classification layer. `service_area_of()`, `classify_program/resource/interaction/join/crosswalk`, `area_groups()` (moved here from `build_alpha_context.py`, now carrying `slug` + `separated`), `area_slugs()` = canonical slice order `[hamilton, toronto, peel, halton, york, simcoe]`. Slice slugs are the area key everywhere — filenames, validator, and (Session 3) the locale matcher.
- `build_alpha_context.py --mode=core` → `alpha_context_core.txt` (stdout); `--mode=slices --outdir .` → `alpha_context_slice_<slug>.txt` (writes files, does NOT print). `--mode=compact` / `--mode=full` unchanged.
- `scripts/check_shard_reconstruction.py` — the observable proof. Also runs inside `regenerate_artifacts.sh`.
- Artifacts committed at repo root **and** copied to `web/prompt/` (`alpha_context_core.txt`, `alpha_context_slice_*.txt`) — already where the seam will read them.

**MEASURED ratios (chars; compact = 932,013 chars — note `wc -c` shows 934,378 *bytes*, UTF-8):**
core **67.2%**; slices hamilton 7.6% · toronto 6.5% · simcoe 6.5% · york 5.7% · halton 4.4% · peel 3.7%.
**Deviation worth carrying: §2.1 predicted 4–6% per slice; the two deepest local areas exceed it.** Per-area served prefix = **0.71–0.75×** today's, not a flat 0.71×. Nothing tripped the warn thresholds (core >70%, slice >8%).

**Two judgment calls, both recall-conservative (bigger core, never a smaller slice) and both printed by `validate_data.py` every run:**
1. A local resource whose catchment spans >1 covered service area renders into **core** (10 rows today: DSO Central East, ErinoakKids, Kerry's Place, OH atHome HNHB, …). The alternative — duplicating into each slice — breaks the zero-duplication invariant.
2. `int_go_support_person_via_credential` is promoted to core via `shard_classify.INTERACTION_CORE_OVERRIDES`. It is a province-wide GO/Metrolinx credential-reuse rule that touches exactly one local program only because the TTC card is named as an example; filing it in the Toronto slice would hide a province-wide multi-hop from everyone else.

**Enforcement now standing:** `validate_data.py` fails the build if any row classifies to neither core nor exactly one area, or if a local-touching interaction spans >1 area without being on `shard_classify.UNIVERSAL_INTERACTION_ALLOWLIST` (today: `int_aoda_support_person_transit_universal`, derived — not hardcoded). It also prints the ratio report. CI's artifacts-in-sync covers core+slices+`web/prompt/`, plus a new **untracked-artifact** check (a new area's slice can't go missing while everything else stays green).

**Assertion calibration done:** banked baseline `golden_test_results.json` now grades **41/44**, not 38/44 — #2/#6/#28 were regex word-form artifacts. Remaining 3 (#1, #33, #37) are the logged F8 residuals, real behavior. Each widened item was probed against a hand-written answer that does NOT do the behavior and still fails; that probe caught a bad first cut (#2 accepting "onset before age 18", DSO's diagnostic criterion). **Session 3 gates against this ruler.**

**One thing Session 3 should know about the reconstruction check:** set equality alone was NOT sufficient — a negative test showed a Hamilton program moved into the Peel slice keeps every total perfect while hiding it from Hamilton families. The script therefore re-derives each row's placement from its own rendered fields. Negative-tested against mis-filed program, mis-filed geography row, dropped row, duplicated block; all four fail it.

---

## SESSION 2A — ✅ DONE (shipped 2026-08-10). Commits `b175442`, `d858f3d`

**Shipped a patch bump, not the planned v4 major.** The session's two premises were both falsified by reading the published provider sources before installing anything:

| Premise | Reality |
|---|---|
| "v3 cannot send `thinking: {type:"disabled"}`" | True of **3.0.81**. Fixed upstream in **3.0.93**; we shipped **3.0.107**. |
| "Session 3's two `cache_control` breakpoints need the v4 code path" | The multi-block system conversion is **byte-identical** in 3.0.107 and 4.0.36. |
| "v4 is small and standalone; `ai` probably stays at v6" | v4 is `specificationVersion: "v4"` on `@ai-sdk/provider` 4.x. `ai` v6 cannot consume it → would force `ai` 6→7 **and** `@ai-sdk/groq` 3→4. Three majors. **Not done, not scheduled.** |

**Landed:** `@ai-sdk/anthropic` 3.0.81→3.0.107 · `thinking` set through `providerOptions` (hack retired) · fetch wrapper converted from mutating to `assertWireInvariants` in the new **`web/lib/anthropic.ts`** · chat + warm consolidated onto that one module (warm previously forked the model id AND silently ran adaptive thinking, since its `providerOptions.thinking` was being dropped) · `npm run verify:turns` reads the thinking-off signature back out of Neon.

**Verified by observation, never by reading source.** Wire body captured on three local runs (3.0.81+hack / 3.0.107+hack / 3.0.107+no hack) — identical throughout, `thinking` merely relocating from our hand to the provider's. Live behavior from a Vercel preview deploy: `cr=358101` on turn 2 exactly matching turn 1's `cw`, ratios 1.39/1.40, both Neon rows written.

**A lesson worth carrying:** 3.0.93 was inside the existing `^3.0.81` range, so from the day it published, any clean `npm install` would have silently changed serving behavior with no code change and no review. The lockfile was the only thing pinning the bug. `assertWireInvariants` is what now catches that class.

<details><summary>Original Session 2A brief (superseded — kept for the record)</summary>

**Operate autonomously end-to-end.** ONE stop point: the production push (confirm what goes live before deploying). Local verification turns call the real API at trivial cost (~$1–2 including one cold cache write — MEASURED: warm turn $0.083, cold $0.91) — that is below the paid-run threshold; note the spend, don't stop for it. **Ground truth is the repo + project memory, not this prompt:** ground yourself first (Session 1 close-out commits, memory `model-and-runtime-config`, the comment block at the top of `web/app/api/chat/route.ts` — it documents the exact failure this session retires); wherever current repo state disagrees with this prompt, the repo wins.

You're picking up **Antonio**. Job: upgrade `@ai-sdk/anthropic` from `^3.0.81` to v4 and retire the `createAnthropic({ fetch })` wire-injection hack that currently forces `thinking: {"type":"disabled"}` onto every request — because v3 **silently drops** a disabled `thinking` from `providerOptions` (that silent drop shipped thinking-ON to real caregivers on 2026-08-10). This sits deliberately between Sessions 2 and 3: Session 2 never touches the serving path, and Session 3 needs multi-block system content with **two** `cache_control` breakpoints — exactly the provider code path a major bump changes. Doing the upgrade inside Session 3 would confound "sharding is wrong" with "the upgrade broke caching."

**Why this session exists at all (the lesson it must not repeat):** both Session-1 failures passed code review. Nothing in this session counts as verified until it has been **observed** — in the outgoing request body or in logged usage. "The code sets X" is not a claim this session is allowed to make.

**Steps:**
1. **Ground + baseline observation.** Confirm current versions (`web/package.json`: `@ai-sdk/anthropic` `^3.0.81`, `ai` `^6.0.196`). Before changing anything, run one local turn (`npm run dev`, real key) and capture the outgoing request body via the existing fetch wrapper (add a temporary `console.log` of the parsed body): record `thinking`, the system block's `cache_control` (`ephemeral`, `ttl: "1h"`), and the model. This is the pre-upgrade baseline you'll diff against.
2. **Upgrade `@ai-sdk/anthropic` to latest v4.** Leave `ai` at v6 unless peer-dependency resolution forces a bump (ASSUMED compatible — verify at install; if `ai` must move too, that widens the blast radius: say so in the close-out). **Keep the wire-injection hack in place for this step** — it writes the identical value on either version (the route comment says so by design), so the upgrade lands isolated from the hack's removal.
3. **Observe post-upgrade, hack still in place:** same local turn, same body capture. Assert: `thinking` = `{"type":"disabled"}`, `cache_control` still present and unchanged, streaming completes, `onFinish` fires, the Neon row is written. Any diff vs step 1's baseline beyond SDK-version headers → investigate before proceeding.
4. **Remove the wire mutation; set `thinking` natively.** Configure disabled thinking through v4's supported path (ASSUMED from the 2026-08-10 bench test that v4.0.36 forwards `{"type":"disabled"}` from `providerOptions` — that test was not in this app; re-verify here). Convert the fetch wrapper from *mutating* to **observe/assert-only** (dev-only log or assertion) rather than deleting it — it is now the cheapest wire-verification instrument the repo owns; keep it.
5. **Observe post-removal (the step this session exists for):** the outgoing body must still carry `{"type":"disabled"}` — now put there by the provider, not the hack. Also confirm the thinking-off usage signature on the logged turn: output/visible-token ratio ≈ 1.34, not ≈ 3.3 (both MEASURED 2026-08-10).
6. **Consolidate the provider instance.** `web/app/api/warm/route.ts` imports a *separate plain* `anthropic` from the SDK — no thinking field, config forked from the chat route. That divergence is benign for the shared cache entry today but is exactly the Session-1 failure class waiting to recur. Move both routes (chat + warm) onto one shared provider module so runtime config cannot fork. (Warmer is OFF by owner decision — consolidating does not turn it on.)
7. **Push (STOP POINT — confirm what goes live).** Post-deploy, observe in production: two live turns in one conversation; the turn-2 Neon row must show `cache_read` ≈ 358K (MEASURED full-prefix size) and the ≈1.34 output/visible ratio; answer completes well under the 60s ceiling. **Absence of a Neon row is the failure signature, not health** — a `maxDuration` breach kills the log write.
8. **Close-out:** update the route comment block (hack retired, date, how verified); update memory `model-and-runtime-config` (thinking now set natively via v4; wire-verified date; provider instance shared). **Edit the SESSION 3 block in this file** with anything changed (provider module path, v4 config spelling, anything peer-bumped) and commit.

**Note from Session 2 (nothing for you to do — just don't be surprised):** `web/prompt/` now also contains `alpha_context_core.txt` and six `alpha_context_slice_*.txt` files. **Nothing reads them yet** — `web/lib/context.ts` still loads only `alpha_context_compact.txt`, so the serving path and the request body you are observing are unchanged. Leave them alone; Session 3 wires them.

**Attribution baseline you inherit:** Session 2 shipped store-only and deployed CI-green (deployment `426c5f0`) with the served prefix byte-identical — zero behavior change, no cache rewrite. That means the production you observe in step 1 is a known-good baseline, and **any regression you see after your upgrade attributes to the SDK bump alone.** Don't squander that: if step 3 or 5 shows an anomaly, it is yours, not latent drift from Session 2.

**Rollback:** `git revert` of the upgrade commit restores v3 + the hack, which is version-independent and known-good. **Out of scope:** any thinking/effort experimentation — `effort: low` with thinking ON becomes *testable* after this upgrade, but it is Session 3's contingency rung, not a change to make here.

</details>

---

## SESSION 3 — Seam + locale matcher + two-arm gate + ship

*Paste from here.*

**Operate autonomously end-to-end.** THREE stop points: (1) the paid two-arm gate run (spend estimate + go-ahead first), (2) the production push (confirm what goes live), (3) the named escalation in step 6 (a recall or proactivity regression that classification fixes can't close). **Ground truth is the repo + project memory, not this prompt:** ground yourself first (Session 1/2/2A close-out commits; memory `model-and-runtime-config`; the CORRECTIONS banner atop `notes/retrieval_design.md`); wherever current repo state disagrees with this prompt, the repo wins.

You're picking up **Antonio**. Job: wire the sharded artifacts into the serving path, prove zero recall loss with the two-arm golden diff, and ship. Prereqs: Session 2 merged (core/slice artifacts + validation green) and Session 2A shipped (thinking set natively, wire-verified). Read `notes/retrieval_design.md` §4.2–§5 and §9.

**⚠ Correction from Session 2A — the SDK did NOT go to v4.** The v4 bump was planned on the belief that v3 could not send a disabled `thinking` and that v4 was needed for multi-block system caching. Both were checked against the published sources and both are false:
- `@ai-sdk/anthropic` **3.0.93** already carries the identical fix (`sendThinking = isThinking || type === "disabled"`). We are on **3.0.107**.
- The multi-block system / per-block `cache_control` conversion is **byte-identical code** in 3.0.107 and 4.0.36. **Your two breakpoints do not need v4.**
- v4 declares `specificationVersion: "v4"` and depends on `@ai-sdk/provider` 4.x, which `ai` v6 cannot consume — it would force `ai` 6→7 **and** `@ai-sdk/groq` 3→4 (the STT path). Three majors. Deliberately not done; not scheduled.

So: `@ai-sdk/anthropic ^3.0.107`, `ai ^6.0.196`, `@ai-sdk/groq ^3.0.39`. **Nothing was peer-bumped.**

**Framing to hold (from the corrected economics):** sharding is justified on **cost and total-generation headroom against the 60s ceiling, and cold-write amortization** — NOT on felt latency. MEASURED 2026-08-10: a cold 358K prefill delivered its first token in <10s in production; prefill is not what users feel. Do not sell or evaluate this change on TTFT.

**What Session 2 left you (all committed, store-only, nothing served yet):**
- Artifacts exist at repo root **and** in `web/prompt/`: `alpha_context_core.txt`, `alpha_context_slice_<slug>.txt` for slugs `hamilton, toronto, peel, halton, york, simcoe`. **Canonical slice order = `shard_classify.area_slugs()`** (that exact list) — the seam must concatenate in this order or cache entries fragment.
- `scripts/shard_classify.py` is the single source of area logic. **Session 3's locale matcher must derive from it, not re-implement it** — `area_groups()` gives `slug` / `short` / `full` / `municipalities` / `separated` (Barrie+Orillia under Simcoe), and `municipality_area_map()` is already the municipality→slug table your build-time matcher artifact wants. Note `former_municipalities` aliases live in the crosswalk CSV, not in that map — you still have to fold them in.
- Regenerate with `sh scripts/regenerate_artifacts.sh` (it emits core+slices and runs `check_shard_reconstruction.py`). Flags are `--mode=core` (stdout) and `--mode=slices --outdir .` (writes files).
- **`web/scripts/sync-prompt.mjs` still copies ONLY `alpha_context_compact.txt`, and it runs on every `npm run build` — i.e. on every Vercel deploy.** Session 2 deliberately left it alone (it is serving-path build tooling). The core+slice copies in `web/prompt/` are maintained by `regenerate_artifacts.sh` and guarded by CI artifacts-in-sync, so they cannot go stale in the repo — but once the seam reads them, extend `sync-prompt.mjs` to cover them too, or a deploy could ship a fresh compact beside stale slices.
- **MEASURED ratios: core 67.2% of the compact artifact; slices 3.7–7.6% (hamilton 7.6% is the biggest).** So quote the per-area prefix as **0.71–0.75×**, not the design doc's flat 0.71×. Cost estimates in step 6 stand.
- **Two rows classify by documented override, not by the mechanical rule** — `validate_data.py` prints both every run: 10 multi-area local resources render into core, and `int_go_support_person_via_credential` is promoted to core. If the two-arm diff shows a local answer missing something, check that list before suspecting the seam.
- **The golden ruler moved: the banked baseline now grades 41/44, not 38/44** (#2/#6/#28 were regex artifacts, recalibrated against the banked run). Arm A must be compared against 41/44; treating 38 as the bar would hide three regressions.

**Steps:**
1. **Seam:** `web/lib/context.ts` → `assembleSystemPrompt(areas: string[])` returning an ordered block list: `[{text: core, cacheControl}, ...slices in canonical (file-emit) order, cacheControl on the LAST slice block]`; empty `areas` → core only. Chat route maps blocks to system content with two breakpoints (2 of 4 used). **The `cacheControl` value itself now lives in `web/lib/anthropic.ts` as `PREFIX_CACHE_CONTROL`** (Session 2A) — reuse it for both marked blocks rather than re-spelling the literal, and note `/api/warm` imports the same constant, so if the warmer is ever switched on it must assemble the *same* block list or it writes a different cache entry than real turns read. **Keep the existing `ttl: "1h"` on both marked blocks — TTL is not a variable in this change.** `getPromptVersion()`/the sidecar keep working — but note it currently regexes `schema v([0-9.]+)` out of the loaded artifact, so point it at the **core** block (the schema line lives there). Update the stale `retrieval_design.md` pointer comment in this file. **Decide what to do with `web/prompt/alpha_context_compact.txt`:** it stays as the golden Arm-A reference at repo root, but shipping all three sets to Vercel is ~1.9MB of dead weight — dropping the compact copy from `web/prompt/` is the obvious cleanup once the seam is live (it is not a served-byte change; the CI artifacts-in-sync list needs the same edit).
2. **Locale matcher:** build-time artifact derived from `geography_crosswalk` **via `shard_classify`** (JSON: municipality names, former-municipality aliases, area names/aliases → area slug; any token mapping to >1 area is auto-excluded as ambiguous — this catches bare "York" mechanically, don't hand-list it). Runtime `web/lib/locale.ts`: case-insensitive word-boundary match over **user + assistant** turns; recompute from full history per request (stateless); matched set = attached slices, sticky by construction since history only grows. Unit-test: Bramalea→Peel, Stayner→Simcoe, Barrie→Simcoe, bare "York"→no attach, "York Region"→York, "Mississauga — part of the Region of Peel" (assistant bridge)→Peel.
3. **Wire-check BEFORE the paid gate (observable; costs ~one warm turn).** Multi-block system + per-block `cacheControl` is a **new provider code path** — Session 2A verified single-block only. The instrument is `assertWireInvariants` in **`web/lib/anthropic.ts`**: it already logs the full observation off-production (`VERCEL_ENV !== "production"`) and errors on a violation, and it checks `system.some(b => b.cache_control)` — deliberately loose, so it will NOT fail on multi-block, and equally will NOT notice a *missing second* breakpoint. **Tighten it to expect two breakpoints as part of this step, then read the log.** Assert in the outgoing body: system rendered as multiple blocks, `cache_control` present on the core block AND the last slice block, `thinking: {"type":"disabled"}` intact.
   **Note there is no working `ANTHROPIC_API_KEY` in `web/.env.local` (it is `placeholder`).** That does not block the wire check — the observer runs before the fetch, so the body is fully observable at $0 with the request 401ing afterwards. It DOES block any local check of the response (streaming, `onFinish`, usage). Session 2A got those from a Vercel **preview** deploy, which carries the real env; preview URLs sit behind Vercel SSO, so drive them from a real browser, not curl. Do the equivalent once for the harness's sharded arm (Python SDK request). **Do not start a $9.50 gate run until the request shape has been observed** — a malformed request would grade the wrong thing invisibly, which is how Session 1 burned two runs.
4. **Harness:** `run_golden_tests.py --context-mode=full|sharded`. Add an explicit `area` field per scenario in `golden_scenarios.py` (`None` for locale-unknown); the sharded arm assembles core + that scenario's slice via the same logic production uses (import or mirror exactly — drift here invalidates the gate). **Both arms run `--thinking disabled`** — and the check is the stamped `model`/`thinking`/`max_tokens` config **inside each results file**, not the shell invocation you typed.
5. **New scenarios (5):** (i) locale-unknown → fed/prov answer complete on core-only + asks locale naturally; (ii) locale stated turn 2 → slice attaches, local answer correct; (iii) uncovered area (Ottawa) → honest coverage answer from the index + provincial front door, no invented local specifics; (iv) former-municipality alias in the family context (Bramalea); (v) ambiguous bare "York" → clarifies before naming local programs. Assertions in `golden_assertions.py` (calibrated per Session 2's cleaned ruler); scenarios doc regenerates via `gen_scenarios_doc.py`.
6. **Two-arm gate (STOP POINT — paid).** Estimate ≈ **$9.50** (MEASURED: one full 44-scenario thinking-off run = $4.76; two arms + subset-iteration headroom; ×1.5 if after 2026-08-31 when intro pricing ends). Get go-ahead. Run Arm A (`--context-mode=full`) vs Arm B (`sharded`), same model, and grade THREE things:
   - **Content:** diff machine results AND per-scenario program-mention sets (small diff script; commit it). Bar: zero content regressions B vs A; the 5 new scenarios pass.
   - **Proactivity, by hand:** re-read canaries #3/#7/#28 in both arms — the machine count cannot grade proactivity. Session 1's evidence that proactivity survives thinking-off rests on the reasoning being pre-structured in Layer 1; **sharding removes ~30% of that from any request, so this is exactly where it could break** (ASSUMED safe by the §4.4 construction argument — this hand-read is what converts it to measured). If it degrades: the next rung is `effort: low` with thinking ON — NOT `effort: high`, which breached the 60s ceiling on 5/48 calls (MEASURED). **Caveat on that rung (ASSUMED, not verified): whether `@ai-sdk/anthropic` 3.0.107 forwards `effort` was never tested — the old "effort needs v4" claim was tied to the refuted v4 plan.** The *gate* can test effort:low through the Python harness regardless (no AI SDK involved); but before shipping it in production, verify at the wire with `assertWireInvariants` that `output_config.effort` actually goes out — and if v3 drops it, the retired wire-injection pattern (`web/lib/anthropic.ts` history, commit `b175442`'s predecessor) is the known-good stopgap.
   - **Latency:** per arm, median / p90 / max total-generation + any call >60s. Harness `duration` is TOTAL generation (non-streaming) — it answers "does this breach the ceiling," not "what does a user feel"; never quote it as TTFT.
   Iterate on affected subsets; full two-arm as the final gate. If B shows a recall/proactivity regression classification fixes can't close → STOP (judgment fork; escalate to the owner with the diff).
7. **Ship (STOP POINT — push).** Confirm what goes live (seam + matcher + sharded artifacts; compact stays as the golden Arm-A reference). Post-deploy, observe the cascade in production — this is the proof, and it deliberately exercises **cold + long, the combination Session 1 never tested and that broke**: (a) fresh conversation, no locale, long multi-part federal/provincial question on a COLD prefix → completes under 60s AND writes its Neon row (absence of the row is the failure signature); (b) state a locale on turn 2 → answer uses local programs; (c) read the Neon usage rows: the first sliced turn shows `cache_read` ≈ core size with `cache_write` ≈ slice size, and turn 3+ shows `cache_read` ≈ core+slice with small `input_tokens`. Those usage numbers are the observable evidence the two-breakpoint cascade works; nothing in the source can substitute for them. (`npm run verify:turns` reads exactly these signatures back out of Neon — use it rather than eyeballing rows.)
   **"First turn after deploy" is NOT evidence of cold (MEASURED, Session 2A): the cache entry is keyed on prefix bytes + model + API key, shared across deployments** — a preview deploy wrote the prefix and production read it 14 minutes later. Your own step-3 wire-check on a preview will pre-warm the exact core/slice entries production then reads. So verify coldness from the Neon row itself (`cache_write` ≈ core size, `cache_read` ≈ 0); if the row shows a read instead, the entry was pre-warmed — wait out the 1h TTL or accept-and-note, but never report the probe as cold on deploy-freshness alone.
   **Before you conclude a content diff is a sharding bug:** the ONE thing sharding actually changes is which local rows a request can see. `check_shard_reconstruction.py` already proves no row is lost, duplicated, or filed outside the area its own fields put it in — so a B-vs-A content delta is far more likely to be (a) the scenario's `area` set wrong, (b) the matcher not attaching, or (c) an override row (see the two above). Re-run the reconstruction check first; it costs nothing.
8. **Close-out:** memories — `retrieval-sharding-decision` → SHIPPED + measured ratios/costs/latency; `model-and-runtime-config` (context assembly now sharded); `prompt-coverage-sync` note (coverage index is derived → drift-proof; `check_coverage_sync.py` scope). MEMORY.md. Roadmap: log the §8 revisit triggers and §9 Layer-2 amendments as standing constraints. **Answer the one question SESSION 3A is waiting on: does the golden gate NARROW for a slice-only change?** (Onboarding a new area no longer touches core, so existing users' cached prefix and answers are untouched — which would shrink an onboarding's gate from the full suite to that area's scenarios. Record the verdict either way; 3A writes it into the runbook.) Then **SESSION 3A** (docs-only, no gate), and after that the instrumentation track (anon-ID + cost telemetry) per `cost-to-serve-efficiency-plan`.

---

## SESSION 3A — Teach the onboarding runbook + skills about sharding (docs-only fast-follow)

*Paste from here.* **Prereq: Session 3 shipped ✅ (live 2026-08-11).** Deliberately sequenced after it so this gets written ONCE, with the gate-scope questions answered by measurement rather than hope.

**Operate autonomously end-to-end.** No stop points: docs, skills, and memory only — no data rows, no served bytes, no model calls, no push required beyond the usual commit. **Ground truth is the repo, not this prompt** — before writing a word, read: `scripts/shard_classify.py` (its docstring is the authoritative classification rules), `scripts/validate_data.py::check_shard_classification`, `scripts/build_locale_matcher.py` (run it; it prints the two exclusion lists), `notes/retrieval_design.md` **§10** (Session 3's shipped record — §10.5–§10.6 are the gate-scope verdicts), and memories `retrieval-sharding-decision` (the SHIPPED section) + `golden-suite-variance-floor`.

**Why this exists.** `landscape_onboarding_runbook.md` (§4, the invariant method) and the `layer1-onboard-area` / `layer1-refresh` / `layer1-census` skills were written before sharding. They are the documents a future session follows to add or update Layer 1 — and the classification rules are now enforced by the pre-commit hook and CI, so following the runbook as written can produce rows REJECTED at commit time with an error the runbook never mentions; worse, an onboarding done "by the book" can now have second-order effects the book doesn't know exist (a new area silently degrading an existing area's locale routing). Nothing is broken in production; the map no longer matches the terrain.

**THE GOVERNING RULE this session writes down everywhere (measured 2026-08-11, `retrieval_design.md` §10.5–§10.6) — gate scope is decided by ROW COUNT and JURISDICTION, not by workflow name:**
- **Field edit on an existing local row** (URL, prose, `last_verified_date`): core stays **byte-identical**, only that area's slice changes → gate **narrows structurally** to that area's scenarios. This is a guarantee, verified by diffing the regenerated core.
- **Add or remove a local row:** core changes in exactly two derived lines (`programs (N rows)` + that area's COVERAGE INDEX count) → **core rewrite for every user → full gate.** Onboarding a new area is this case (four core enumerations change) — **the gate does NOT narrow for onboarding; Session 2's hoped-for premise was wrong.** What sharding DID buy: slices are provably disjoint, so an onboarding cannot alter another area's local data — that supports gating an onboarding on a **representative subset + the new area's scenarios** as a documented *judgement about risk*, never as a structural guarantee. Record it as exactly that.
- **Any federal or provincial row, any change at all** (edit, add, remove — census additions, deep-dive depth passes): core by definition → **full gate.** Sharding changed nothing on this axis.
- **A reclassifying edit** (`serves_municipalities` or `jurisdiction` changes): the row MOVES between artifacts (core ↔ slice, slice ↔ slice) — a served-content change in two artifacts, full gate; a "routine refresh" that touches these fields must not skip it.
- **Cheap verification for any of the above:** regenerate, then `git diff` the core artifact — byte-identical core = the narrow gate applies. The rule is checkable in seconds; write that check into the docs.

**HARD ITEMS — these block a commit or silently mis-route a family:**
1. **Phase A (geography) — separated cities are a HAND-MAINTAINED map.** `shard_classify.SEPARATED_CITY_SERVICE_AREA` holds Barrie + Orillia → County of Simcoe. Any new county/region with separated cities (Brantford/Brant, Peterborough, Smiths Falls/Lanark, …) needs an entry, or those municipalities resolve to NO service area. A crosswalk row must carry `municipality_type` and `upper_tier` correctly — `service_area_of()` returns None otherwise and the build fails.
2. **Phase C/E — ONE service area per local row.** A `local_on` program's `serves_municipalities` must resolve to exactly one covered service area. A genuinely bi-regional program is two rows, or a provincial row plus local administrator resources. Show the actual error text so it's searchable.
3. **Phase D (depth modeling) — a cross-area interaction FAILS the build.** An interaction referencing local programs in >1 service area must go on `shard_classify.UNIVERSAL_INTERACTION_ALLOWLIST` (almost always a genuinely province-wide rule, like the AODA support-person entitlement) or be re-modelled. Deliberate friction: a cross-area edge is exactly what would leak recall between slices. Also document `INTERACTION_CORE_OVERRIDES` (province-wide in substance, mechanically single-area — 1 today).
4. **NEW — Phase A/B: a new area can silently BREAK an existing area's locale routing.** Municipality and former-municipality names enter the matcher automatically, and **any token resolving to >1 area is dropped as ambiguous — symmetrically**, so the *existing* area loses the token too (live examples: `york`, `sheridan`, `clearview`; plus 43 risky bare forms excluded by hand). `build_locale_matcher.py` prints both exclusion lists on every run: **the runbook must add a step — after regenerating, READ the exclusion-list diff and confirm every newly-dropped token is acceptable** (compound forms like "King City" still route; a dropped token means that area's families need another name to land their slice). This is the one second-order effect that degrades an area nobody touched.
5. **Phase F (rebuild) — one command, several artifacts, all must be committed.** `sh scripts/regenerate_artifacts.sh` emits the new `alpha_context_slice_<slug>.txt` (root + `web/prompt/`), rebuilds `locale_matcher.json`, and runs `check_shard_reconstruction.py` + `check_locale_parity.py`. CI's untracked-artifact check catches a missing slice, and CI compiles the real runtime matcher. Name all of this in Phase F.
6. **Golden scenarios for a new area carry an `area` field** (`golden_scenarios.py`): a slug pins the correct slice (the default — the gate tests the slice, not the matcher); `None` = core-only; `"auto"` runs the production matcher. New locale spellings/aliases also become fixtures in `scripts/locale_fixtures.json`, which `check_locale_parity.py` runs against BOTH matcher implementations.

**ADVISORY ITEMS:**
7. **Phase A / Appendix A "compact-survival caveat" is partly obsolete.** The locale bridge ("the Region of Peel, which Mississauga is part of") is DERIVED per slice by `build_alpha_context._area_lead_in()` — free for a new area. Still hand-written: the richer per-area routing narrative (area-slug-tagged fragment in `_schema_fragments()`). Decide and document whether authoring one is required or optional for a new area.
8. **Phase B ("extend `serves_municipalities`, don't duplicate") still correct — state the consequence:** a local resource whose catchment spans >1 covered area renders into CORE (10 today) — recall-safe and intended, but it grows the block every user reads, so it is a conscious decision, not a default.
9. **§7 new-province stub:** `service_area_of()` and `AREA_PREFIXES` are Ontario-specific (CMSM / upper-tier structure); a second province needs that generalised first.
10. **Census batching (`layer1-census` skill):** census additions are fed/prov or local row adds → core rewrite → full gate + one ~$0.59 cold rewrite for every user per deploy. **Batch them** — one gate, one prefix-changing deploy — compounding the existing `warmer-cost-discipline` rule.

**WHERE THE RULES LIVE (write once, point everywhere):**
- The governing gate-scope rule goes in ONE place — a new runbook section (and mirrored into memory `store-only-vs-served-gate`, which currently predates sharding). The four skills (`layer1-onboard-area`, `layer1-refresh`, `layer1-census`, `layer1-program-deepdive`) each get a one-line pointer to it — deepdive included, since a depth pass on a fed/prov program is a core change and on a local program may be slice-only.
- **Attribution protocol for ANY skill that runs or reads a golden gate:** point at memory `golden-suite-variance-floor` and `diff_golden_arms.py --resample` / `--b-resample`. The suite churns more against its own re-run than between arms; never attribute a regression from one sample per arm; read the failing item, then the answer. This is the one item here that isn't sharding-specific and matters most broadly.
- Note in the runbook that the coverage index is DERIVED — nobody hand-writes area prose for it (`check_coverage_sync.py` guards the class).

**ONE DECISION TO LOG, NOT MAKE:** should the per-area *counts* come out of the COVERAGE INDEX? They are the only reason a local row add rewrites core (the area *list* must stay — "do you cover Ottawa?"). Removing them would make local row adds slice-only — a structural narrowing of every future onboarding/census gate. It is a served-bytes change needing its own one-time gate. **Log it to `notes/roadmap.md` as a candidate with this rationale; do not implement it in a docs-only session.**

**Definition of done:** a reader following §4 end-to-end for a hypothetical new area hits no unexplained validator failure AND is told when to read the matcher exclusion lists; every gate-scope rule above appears exactly once (runbook = the rules; skills = pointers; `shard_classify.py` docstring = the authoritative classification source); `store-only-vs-served-gate` memory reflects the row-count rule; the coverage-index-counts candidate is on the roadmap. Close out by updating memory `landscape-onboarding-runbook-plan` (the OPEN DEBT it flags is this session) and MEMORY.md.
