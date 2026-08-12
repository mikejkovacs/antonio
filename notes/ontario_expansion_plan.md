# Ontario-wide expansion — execution plan

**Written 2026-08-11.** Canonical execution plan for the arc briefed in `notes/spec_ontario_expansion_prereqs.md`.
**End state:** (1) the cross-area architecture change SHIPPED, (2) **all 47 Ontario service-system areas live in
Layer 1**, (3) the **refresh method DEFINED** in runbook §8 (documented, not executed).
**Session sequence:** **E0 (architecture) → E0b (manifest + collision measurement + wave tooling) → E0c (blind
protocol validation) → W1…W~7 (the waves) → E2 (refresh method; runs after wave 3).**
Each `SESSION` block below is pasted VERBATIM into a fresh session and is self-contained. Sessions close out by
updating this file (their block → DONE record; the wave tracker; anything later blocks must know).

**Canonical references every session grounds in:** `notes/spec_ontario_expansion_prereqs.md` (feasibility + the
architecture change), `landscape_onboarding_runbook.md` (§4 Phases A–H = the method; §4A = gate scope),
`scripts/shard_classify.py` (authoritative classification rules), `notes/retrieval_design.md` §10 (shipped
sharding record), memories `retrieval-sharding-decision` · `golden-suite-variance-floor` ·
`model-and-runtime-config` · `proactivity-is-the-product`.

---

## Locked owner decisions (2026-08-11 — do not re-litigate)

1. **Ordering: population-descending** across the remaining 41 areas (manifest derived in E0b, not recalled).
2. **Wave size: 5–7 to start; may grow to 10–12 only after the first two waves prove out, with owner sign-off.**
3. **Counts-out-of-core ships in Phase 0** (E0 Arm B), before any wave.
4. **Thin-where-real + phone ledger:** rows missing phone-only facts ship thin with the gap tracked in
   `notes/phone_ledger.md`; consolidated call batches on the owner's cadence. `low` confidence still ≠ ship.
5. **Retro-completeness passes on the existing six:** Halton via E0c (free — the blind validation IS its
   adversarial pass); the other five interleave one per wave in usage order **Toronto → Hamilton → Peel → York →
   Simcoe**. Retro pass = critic + convergence + verified-absence grid backfill (~¼ of an onboarding), NOT a
   freshness refresh (that's E2's method).

## Standing constraints (from the briefing §7 — every session inherits these)

- **Paid golden runs need explicit owner approval with a spend estimate.** Never launch one unprompted.
- **One change per gate arm.** Bundled changes are unattributable.
- **The attribution protocol (`golden-suite-variance-floor`):** never attribute a regression from one sample per
  arm — `scripts/diff_golden_arms.py --resample` / `--b-resample`; read the failing item, then the answer;
  program-mention diffs are diagnostic, never a gate. Both arms always `--thinking disabled`, confirmed from the
  **stamped config inside the results files**, never the invocation.
- **The renderer is the only reader of the store.** No hand-edited artifacts. `sh scripts/regenerate_artifacts.sh`
  is the final step after any data edit; commit every generated artifact (root + `web/prompt/`).
- **Six-test quality bar, non-negotiable:** independently verifiable entity · every typed URL live, parent AND
  child · documented catchment · in-population service match · verifiable contact · evidence of current
  operation. `low` confidence = does not ship.
- **Disability-relevance scope:** generic low-income programs with no disability hook are routing knowledge, not rows.
- **Multi-province is OUT OF SCOPE. Do not design for it.**
- **Verify config and coverage by OBSERVATION, never by reading source** — wire bodies, Neon usage rows, rendered
  diffs. Coldness is read from the row (`cw>0, cr=0`), never from deploy freshness.

## Replanning protocol (how this plan absorbs reality without owner-synthesis round trips)

Plans meeting measurement WILL produce corrections — the last arc's replans were almost all ASSUMED→MEASURED
transitions, and this arc schedules its own revision points (E0c go/no-go, the collision decision, W2's
wave-size review). Every session close-out classifies its discoveries:

- **LOCAL** — affects only the *details* of later blocks (file names, sizes, flag spellings, calibration
  weights). The executor updates those blocks in THIS file itself, as part of close-out. No escalation.
- **STRUCTURAL** — any of: a later block's PREMISE is refuted · an architecture trigger crossed (core >280K,
  any slice >45K, matcher-collision policy invalidated) · a gate regression sustained through the resample
  protocol · a budget or scope breach. The session writes a **replan brief** (self-contained, measured-vs-
  assumed tagged, like `session1_learnings_for_replan.md`) and commits it. The owner then pastes ONE line into
  a frontier-model (Fable) session: *"read `<brief path>`, update `notes/ontario_expansion_plan.md`"* — the
  planner replans from the brief + repo; the owner never synthesizes.

**Model assignment:** executor sessions run Opus-class. **Frontier capability (Fable) is used where judgment
concentrates, not where labor concentrates:** (a) the per-wave adversarial-critic subagents, (b) the gate
attribution read whenever a regression survives the first resample, (c) structural replans per the above.
Escape hatch: if the owner judges W1's critic/verification quality insufficient from the dossier, W2 runs
Fable end-to-end and the two waves are compared before deciding the remainder.

## Milestones and measurables

| Milestone | Measurable definition of done |
|---|---|
| **M-E0** architecture shipped | Duplication + absolute budgets + counts-out-of-core live; two clean gate arms, zero content regressions each; post-deploy Neon rows show the new core size; runbook §4A + memories updated |
| **M-E0b** pre-wave kit | Verified 47-area manifest with populations + wave partition committed; collision count MEASURED on projected full-Ontario names + owner policy decision recorded; grid/dossier/ledger templates + symmetry-audit + decline-by-area instruments committed; control arm redefined in harness |
| **M-E0c** protocol validated | Blind Halton run scored: **≥95% row recovery AND 100% template cells dispositioned** → GO for W1. Below either bar → protocol fixed, re-validated on Peel before any wave |
| **M-W1…W~7** coverage | Per wave: every area's grid 100% dispositioned (row or verified absence), convergence recorded (2 consecutive dry passes), critic report dispositioned, gate clean under the attribution protocol, core ≤ absolute budget and deepest slice ≤ 50K re-measured, dossiers committed, tracker row filled. Sprint ends at **47/47 areas** |
| **M-E2** refresh defined | Runbook §8 filled: prioritization rule · per-field cadence · fetchability register · gate consequence per refresh type · **capacity model built from measured wave dossier timings** |

**Spend forecast (owner approvals in bold):** E0 ~**$12–15** (two arms + resample headroom) · E0c ~**$2–5**
(narrow Halton gate, or batched into W1) · waves ~**$10 each** (~$70 total at 7 waves) · E2 $0. Grand total
≈ **$90–100** across ~9 approvals. Each wave also batches its one cold core rewrite (~$0.59) into a single deploy.

---

## SESSION E0 — The architecture change ✅ DONE (2026-08-11) — SHIPPED + LIVE

**Milestone M-E0 met.** Both changes shipped as separately-gated arms in one session, one batched deploy
(`3c84a4a` Arm A · `b814ad8` Arm B · `dbd160f` the gate record). Canonical write-up:
`notes/retrieval_design.md` §10.7. Runbook **v1.6** §4A carries the new gate-scope rule.

**Arm A — cross-area local resources duplicate into slices; never promoted to core.** `classify_resource()`
returns a destination SET; `classify_all()` is set-shaped for every table; the module docstring is rewritten as
the authoritative rule statement (with why duplication beats promotion, and why INTERACTIONS deliberately did
not change — a cross-area rule is province-wide and must reach un-onboarded areas). Size warns converted from
corpus ratios to **absolute real tokens**: core warn 280K / fail 300K, slice warn 45K / fail 50K.

**Arm B — the three derived-count sites left core.** Schema-summary counts (only for the four tables a local
change can move), the COVERAGE INDEX per-area tail, the hand-written Scope totals. **The area list stayed.**
`check_coverage_sync.py`'s count check was INVERTED — it now fails if a count reappears.

**MEASURED sizes** (exact `count_tokens`; reproduces the Neon cache-write rows to ~5 tokens):

| | before | after A | **after A+B (LIVE)** |
|---|---:|---:|---:|
| **core** | 235,652 | 231,050 | **230,908** |
| hamilton | 28,041 | 29,193 | **29,193** |
| simcoe | 24,884 | 26,567 | **26,567** |
| toronto | 23,953 | 24,349 | **24,349** |
| york | 20,987 | 23,066 | **23,066** |
| halton | 15,973 | 18,553 | **18,553** |
| peel | 13,436 | 14,864 | **14,864** |

Warm per-area prefix **245,772–260,101** (was 249K–264K). **Core at 77% of the 300K trigger; deepest slice at
58% of 50K.** 10 resources duplicate, 20 renderings. The spec's ASSUMED projection (core shrinks ~10 rows,
slices +1–4K each) held.

**Gate: zero sustained content regressions, both arms.** 3 full 49-scenario sharded runs + 3 resamples,
`--thinking disabled` verified from the config stamped inside each results file. Runs banked in
`notes/gate_runs/`. **Spend $14.12** against a $12.12 + ~$2 estimate (resamples each rewrite their arm's core
from cold, ~$0.58). Gate A: 5 raw → #27/#29 fail the control's own re-run, #10/#16 pass the treatment's own
re-run, #41 fails Arm A 2/2 but passes the shipping build. Gate B: 3 raw → #8 passes its own re-run; #37 and
#38 survived and went to a **Fable attribution read** (per the model-assignment rule above), both adjudicated
NOT-a-regression and independently re-verified.

### What E0b and E0c must know

1. **The gate-scope rule changed — E0b/E0c/waves inherit it.** A local row add/remove to an ALREADY-COVERED
   area is **slice-only → narrow gate** (measured: dummy Hamilton program + dummy Toronto resource each left
   core byte-identical). **Onboarding a NEW area still rewrites core → full gate, and cannot be fixed** — the
   area list must stay in core to answer "do you cover Ottawa?". Three core lines move: the local-tier header
   list, the `geography_crosswalk (…)` municipality enumeration, that area's COVERAGE INDEX line. **So wave
   gates stay full-arm, but E0c's Halton gap-adds are genuinely narrow.**
2. **Extending a shared regional body is now CHEAP** (runbook Phase B inverted). Extend
   `serves_municipalities` on an existing DSO/CTC/Passport/legal-clinic row rather than duplicating the row —
   it now grows only the slices of the areas it serves. Read the validator's **duplication manifest** after
   regenerating and confirm the area set; that manifest is what `check_shard_reconstruction.py` holds the
   artifacts to.
3. **`scripts/measure_context_tokens.py` (new)** is how you get an exact size. `validate_data.py`'s numbers are
   the calibrated offline estimate (+0/+6%, errs high) for the hook and CI. **Every wave tracker row wants core
   tokens + deepest slice**, and per-area row counts now come from `validate_data.py`, not the served prompt.
4. **`context_digest` is now stamped into golden results** — a hash of the exact served bytes per call. E0's
   two arms were both `sharded` and differed by ARTIFACT, and `diff_golden_arms`' context-mode guard cried
   "nothing was compared" on a valid gate while it would sit silent on the real accident (one arm run twice).
   **E0b's control-arm redefinition (`core + areas under test`) should assert on digests, not on mode.**
5. **`test_shard_reconstruction_negatives.py` (new)** runs inside `regenerate_artifacts.sh` (~0.6s). If a wave
   ever needs to touch the reconstruction check, that file is the thing that proves it still bites.
   **Under-duplication is the failure mode this change created** — a body in only some of the areas it serves
   looks exactly like a correct single-area row unless the manifest is consulted.
6. **Two assertion residuals logged to the roadmap, deliberately NOT fixed at the gate** (loosening an
   assertion against the run it grades launders the failure): #38's "reassures a denial isn't the end" regex
   under-matched for the **third time in five days** and should stop being a regex; #37 now straddles the 3500
   cap (3222 · 3432 · 3453 · 3543 · 3711) — re-read at ≥5 samples per arm at the next gate, don't decide it on
   two. **Pay both down against a run that is not a gate** — E0b is a no-paid-run session and is the natural
   place.

---

## SESSION E0b — Wave manifest + collision measurement + wave tooling (no paid runs, no serving change)

*Paste from here.*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** No paid golden runs, no serving-path change. ONE stop point: the
locale-collision **policy decision** (a genuine owner judgment call — bring the measurement, a recommendation,
and wait). **Ground truth is the repo, not this prompt**; ground in `notes/spec_ontario_expansion_prereqs.md`
§3–§5, `notes/region_structure_audit.md` §6, `scripts/build_locale_matcher.py`, `scripts/shard_classify.py`.

You're picking up **Antonio**. Job: build everything the waves consume, so wave sessions execute instead of
inventing. Five deliverables:

1. **The wave manifest — `notes/ontario_wave_manifest.md` (committed).** Derive the official 47 (37 CMSM + 10
   DSSAB) from the MCCSS list the audit cites — fetch the live source (Chrome MCP for gov hosts that block
   fetches); do NOT recall the list from memory. Join StatCan 2021 census populations. Subtract the 6 covered.
   Order the remaining 41 **population-descending** and partition into waves: **W1 = 5 areas, W2 = 6, then 7s**
   (re-partition to 10–12 per wave only if the owner later approves after W1–W2). Assign each wave its retro
   area in order **Toronto, Hamilton, Peel, York, Simcoe** (W1–W5; W6+ have none). Every area row carries:
   official name · slug · CMSM/DSSAB type · constituent municipalities · separated cities (flag for
   `SEPARATED_CITY_SERVICE_AREA`) · population · wave. Cite sources with dates on every column. **This file is
   the sprint's single source of ordering** — the wave tracker table lives at its foot.
2. **Collision measurement (risk #2 — currently UNMEASURED).** Build a projected full-Ontario name table (all
   ~444 municipalities + former municipalities where obtainable) as a SIDE artifact (`notes/` or `scripts/`
   fixture — **never rows in `data/`**, which would change served bytes). Run the matcher build against
   projected coverage; report every token that becomes ambiguous, which covered areas lose it, and the
   population affected. Then present the policy fork to the owner: keep **drop-on-ambiguity** vs implement
   **ask-on-ambiguity** ("Clearview — the Simcoe township, or the Oakville neighbourhood?"). Recommendation
   default: if collisions touch <5% of projected population's primary tokens, keep drop (a miss is harmless, a
   false attach is not); above that, ask-on-ambiguity earns its build cost. STOP and get the decision.
3. **Wave tooling, committed:** (a) the **coverage-grid template** derived from the six built areas — expected
   program-type × cell, every cell to be dispositioned `row | verified-absence(source, date)`; (b) the
   **evidence-dossier template** (sources swept w/ dates · candidates dispositioned · convergence record ·
   critic report · phone-ledger refs); (c) `notes/phone_ledger.md` (columns: area · row · missing fact · number
   to call · status); (d) a **symmetry-audit script** (flags any grid cell filled in ≥k comparable areas but
   undispositioned in a new one); (e) **decline-by-area instrumentation** — a committed query/script over Neon
   turn logs surfacing local-question declines per area (the standing post-launch gap detector).
4. **Control-arm redefinition in the harness:** `--context-mode` gains the wave form — control arm = **core +
   the areas under test** (not the whole corpus). Assert the harness stamps the arm's area set into results.
5. **Runbook §4 deltas the validation will exercise:** fold the dry-pass stopping rule (finder passes per
   modality until 2 consecutive passes surface zero new candidates), the adversarial-critic step (fresh agent,
   scored on holes found), and the grid/dossier deliverables into the phase structure — so E0c validates the
   *updated* method, not the old one.

**Close-out:** commit everything; update this plan (block → DONE; record the collision decision and the manifest
top-line: 41 areas, wave partition) and memory `ontario-expansion-prereqs`.

---

## SESSION E0c — Blind protocol validation on Halton (go/no-go for the waves)

*Paste from here.*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** Stop points: (1) a small paid gate ONLY if shipping found Halton gaps this
session (estimate ~$2–5; alternatively batch them into W1's gate — say which in the close-out); (2) push if
shipping; (3) judgment fork. **Ground truth is the repo, not this prompt.** Prereqs: E0 + E0b DONE.

You're picking up **Antonio**. Job: prove the onboarding protocol finds what exists, against ground truth we
already own — BEFORE 41 unknown areas inherit its blind spots.

1. **Prepare the blind fixture.** In an isolated worktree, strip every Halton-classified row (programs,
   resources, joins, single-area interactions, its scenarios/fixtures) from `data/` — mechanically, via
   `shard_classify` (commit the stripping script; the diff is the answer key). The blind session must have no
   access to the real Halton rows, the Halton slice artifact, or git history of them.
2. **Run the full updated runbook §4 (Phases A–H incl. dry-pass rule + critic) for "Halton" as if new**, with
   the wave-grade fan-out: multi-modal finder agents (CMSM program list · 211 · funding aggregators · CTC and
   hospital family-resource guides · regional legal clinics · municipal sites), convergence to two dry passes,
   then the adversarial critic. Chrome MCP for robot-blocked hosts. Produce the candidate set, the dispositioned
   grid, and the dossier — the full wave deliverable, blind.
3. **Score it against the answer key.** Report: row recovery % overall and by class (programs / resources /
   interactions / crosswalk facts); template cells dispositioned %; which modality found each recovered row
   (this calibrates which sources are load-bearing); every miss with a root cause (source not swept? swept but
   not surfaced? surfaced but wrongly rejected?); and any **genuine finds the real data lacks** (the free
   adversarial-pass payoff — these are real Halton gaps).
4. **Go/no-go: ≥95% row recovery AND 100% template cells dispositioned → GO for W1.** Below either bar: fix the
   protocol (not the output) in runbook §4, then re-validate blind on **Peel** before any wave. Record the
   measured recovery rate in this plan and the runbook — it is the sprint's quality constant.
5. **Ship Halton's found gaps** as slice-only adds (post-E0 they gate narrow) — this session or batched into W1;
   log phone-only facts to the ledger; add any new Halton fixtures.

**Close-out:** update this plan (block → DONE; recovery rate; GO/NO-GO; modality calibration notes the waves
should weight), runbook §4 fixes committed, memory `layer1-comprehensiveness-model` updated with the measured
recovery rate. **On GO: write `## SESSION W1` into this plan as a concrete block — the W‹n› template with wave
number, W1's areas, and retro area (Toronto) filled in from the manifest — so the owner pastes it verbatim,
editing nothing.**

---

## SESSION W‹n› — Wave template (paste once per wave; fill the ‹parameters› from the manifest)

*Paste from here, after filling: wave number ‹n›, this wave's areas from `notes/ontario_wave_manifest.md`, and
its retro area (W1 Toronto · W2 Hamilton · W3 Peel · W4 York · W5 Simcoe · W6+ none).*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** Stop points: (1) the paid wave gate (estimate ~$10; get go-ahead);
(2) the production push (one batched deploy for the whole wave); (3) a judgment fork — including any
recall/proactivity regression the attribution protocol sustains, and any cross-area interaction candidate that
resists the allowlist decision. **Ground truth is the repo + project memory, not this prompt** — ground in
`notes/ontario_wave_manifest.md` (this wave's rows), `landscape_onboarding_runbook.md` §4/§4A (the method —
follow it, don't reinvent it), the E0c recovery report (modality weights), and the wave tracker's prior rows.
Prereqs: E0, E0b, E0c GO, and all prior waves DONE.

You're picking up **Antonio**. Job: onboard this wave's areas end-to-end to the six-test bar, run the retro
pass on ‹retro area›, gate, ship. **The bar is the world's best understanding of these areas' disability
benefits landscape — comprehensiveness is proven by receipts, not asserted.**

**Per area (fan out the research — parallel agents/Workflow per the runbook; verification is never diluted):**
1. **Geography first (Phase A):** crosswalk rows with correct `municipality_type`/`upper_tier`; CMSM sourced
   per-municipality from the official list (never inferred from the region name); separated-cities map entry if
   the manifest flags one; then regenerate the matcher and **read the exclusion-list diff** — every
   newly-ambiguous token reviewed and dispositioned per the E0b policy decision.
2. **Multi-modal finder passes** (each modality blind to the others): CMSM/DSSAB program pages · 211 Ontario ·
   funding aggregators · CTC/hospital family-resource guides · regional legal clinic · municipal sites ·
   anything E0c's calibration weighted up. **Continue until two consecutive passes surface zero new candidates**
   — record the convergence curve in the dossier.
3. **Adversarial critic pass:** a FRESH agent on the **frontier model (`model: fable` via the Agent tool — per
   the plan's replanning-protocol section)**, different search angles, scored solely on holes found. Its
   findings are dispositioned like any candidate. An empty critic report after a genuine hunt is itself
   evidence; a lazy one is not — the critic must document where it hunted.
4. **Verification to the six-test bar** per candidate: two independent sources, parent+child URLs live (Chrome
   MCP for robot-blocked hosts), catchment documented, in-population match, verifiable contact, current
   operation. Thin-where-real allowed; every phone-only fact → `notes/phone_ledger.md`. `low` confidence = row
   does not ship. Disability-relevance rule applies.
5. **Depth:** the deep-dive rubric on each shipped program (fund mechanics, payee rules, deadlines, appeals) or
   an explicit thin-flag — never silently shallow.
6. **The grid:** every template cell dispositioned — a row, or a **verified absence with source and date**
   ("no municipal recreation subsidy; routes to Jumpstart per ‹source›"). No blank cells.
7. **Golden scenarios (≥2 per area, `area` slug set, at least one local must-include) + locale fixtures** into
   `scripts/locale_fixtures.json`.
8. **Interactions:** model local gateway/auto-qualify/reuse edges (the ODSP-auto-qualifies-transit class);
   any cross-area candidate goes through the allowlist decision consciously.

**Per wave:**
9. **Retro pass on ‹retro area›** (W1–W5): critic + convergence top-up + verified-absence grid backfill against
   the existing rows. Found gaps ship as slice-only adds in this wave's deploy (narrow-gate class, but they ride
   the wave's full gate anyway). NOT a freshness refresh.
10. **Symmetry audit** across this wave + all covered areas; every flag resolved (row, verified absence, or
    explained structural difference).
11. **Regenerate + measure:** `sh scripts/regenerate_artifacts.sh`; validators green; **report core tokens and
    the deepest slice vs the absolute budgets** (core warn 280K/fail 300K; slice warn 45K/fail 50K) in the
    tracker row. A budget warn = flag to owner at the gate stop point; a fail = stop.
12. **Gate (STOP POINT):** control = core + this wave's areas + the retro area (E0b's redefinition); treatment =
    the wave build. Both arms `--thinking disabled`, verified from stamped results config. New areas' scenarios
    + the standing suite subset per §4A. Attribution protocol strictly: resample before believing any
    regression — and any regression that SURVIVES the first resample gets its attribution read done by a
    frontier-model (Fable) subagent before it is either accepted or escalated; canaries #3/#7/#28 hand-read. Zero sustained content regressions to ship.
13. **Ship (STOP POINT):** one batched deploy (slices + core rewrite together). Post-deploy observation: one
    real conversation in a NEW wave area — locale lands, slice attaches, Neon row shows the exact core+slice
    sum; `npm run verify:turns` clean.
14. **Close-out:** dossiers committed per area; phone ledger updated; tracker row in
    `notes/ontario_wave_manifest.md` filled (areas · gate spend · core size · deepest slice · recovery/critic
    notes · date); memories touched only if something structural changed; update THIS plan file with anything
    the next wave must inherit. **Finally, write the NEXT
    wave's block into this plan** — the W‹n› template with that wave's number, areas, and retro area filled from
    the manifest (after wave 3, the next block is E2, already written) — so the owner always pastes a ready
    block, never edits a template. **After W2:** include a one-paragraph wave-size recommendation (stay 5–7 vs
    go 10–12) for the owner — with the evidence.

---

## SESSION E2 — The refresh method, DEFINED (docs-only; run after wave 3)

*Paste from here.* **Prereq: ≥3 waves shipped** — the capacity model must be built from measured dossier
timings, not guesses; that is why this session runs mid-sprint, not first or last.

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** No stop points (docs only; no data rows, no served bytes, no paid runs).
**Ground truth is the repo** — the wave dossiers (measured per-row verification times and per-source
fetchability), `notes/phone_ledger.md`, runbook §4A, memories `layer-one-freshness-commitment`,
`url-freshness-bot-block-false-negatives`, `layer1-url-freshness-pass-2026-07`.

You're picking up **Antonio**. Job: fill `landscape_onboarding_runbook.md` **§8** (currently a stub) so that
keeping 47 areas current is a described, repeatable operation. Required content, at minimum:

1. **Prioritization rule:** oldest `last_verified_date` first + event triggers (the data's
   `re_verification_trigger` rows with dated changes; program-rename/rate-change news).
2. **Per-field cadence:** action-source URLs (year-stamped PDFs, JS/Salesforce portals) rot fastest — tightest
   cadence; explainer pages slowest. Derive cadences from the measured URL-failure history, not intuition.
3. **The fetchability register:** per source, WebFetch vs curl+PDF vs in-browser (Chrome MCP) — seeded from the
   wave dossiers' source registers, so refresh never rediscovers fetchability.
4. **Gate consequence per refresh type, from §4A:** field-level corrections → narrow (that area); row
   add/remove → slice-only post-E0-Arm-B but still gated; reclassifying edits → full. Include the mechanical
   check (regenerate, diff core).
5. **The capacity model for 47 areas:** from measured wave timings — rows/hour verified by class, the phone-tail
   rate, the browser-verification rate — compute what quarterly re-verification of high-volatility fields +
   6-month full passes actually costs, and name what must be automated (URL liveness sweeps, PDF year-stamp
   detection, decline-by-area review) for it to be sustainable. **This is the piece most likely to be
   under-planned; stale data destroys the trust the local tier exists to earn.**
6. **Schedule the first cycle:** the original six areas' verification dates start aging out first — put dates
   against the first refresh pass and its gate class.

**Close-out:** runbook §8 filled; `layer1-refresh` skill pointed at it; memories
(`layer-one-freshness-commitment`, `landscape-onboarding-runbook-plan`) updated; this plan updated.

---

## Wave tracker

Maintained at the foot of `notes/ontario_wave_manifest.md` once E0b creates it (wave · areas · retro area ·
gate spend · sustained regressions · core tokens · deepest slice · recovery notes · shipped date). This plan
file tracks only session status:

| Session | Status |
|---|---|
| E0 — architecture (duplication + budgets + counts) | ✅ DONE 2026-08-11 — shipped + live; core 230,908 tok, deepest slice 29,193; $14.12 |
| E0b — manifest + collisions + tooling | PENDING |
| E0c — blind Halton validation | PENDING |
| W1 … W~7 — the waves | PENDING (partition set by E0b) |
| E2 — refresh method (after wave 3) | PENDING |
