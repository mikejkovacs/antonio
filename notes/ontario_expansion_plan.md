# Ontario-wide expansion — execution plan

**Written 2026-08-11. SCOPE CHANGED 2026-08-14 — read the new locked decisions before anything else.**
Canonical execution plan for the arc briefed in `notes/spec_ontario_expansion_prereqs.md`.

**⚠ THE END STATE CHANGED ON 2026-08-14. This is no longer a 47-area sprint.**

**End state:** (1) the cross-area architecture change SHIPPED *(done)*, (2) **a province-wide municipality
spine** so the system can always tell where a family is, or ask, (3) **12 service areas built to the six-test
bar** — the six covered today plus Ottawa, Durham, Waterloo, London, Niagara and Windsor, **76.1% of
Ontario's population** *(measured and confirmed at W2 close-out 2026-10-01: 10,818,649 of 14,211,681;
= 76.5% against the municipal-only denominator)*,
(4) the **refresh method DEFINED** in runbook §8 — **✅ all four met as of 2026-10-01.**

**Session sequence:** **E0 → E0b → E0c → E0d → S1 → W0 (retro the six covered) → W1 (Ottawa ·
Durham · Waterloo · London · Niagara) → W2 (Windsor) *(ALL DONE, SHIPPED + LIVE + WIRE-VERIFIED)*
→ E2 (refresh method) — ✅ **DONE 2026-10-01; §8 filled. EVERY SESSION IN THE ARC IS COMPLETE.**

**STATUS 2026-10-01: THE WHOLE ARC IS COMPLETE — all four goals met.** Twelve of twelve areas live at
76.1% of Ontario, measured and wire-verified (goals 1–3), and **runbook §8, the refresh method, is
filled (goal 4, v1.17).** Every session in the sequence is done. **There is no next session in this
plan** — what follows is the refresh cycle §8.8 schedules, and any re-entry into the 35 uncovered
areas is a new owner decision informed by the wave-size recommendation below.

**The 41-area sprint is retired.** `notes/ontario_wave_manifest.md` keeps the full 47-area partition as
reference — the ordering work is sound and the areas beyond scope may be picked up later on measured demand
— but **W3–W7 as written are out of scope and must not be run.**
Each `SESSION` block below is pasted VERBATIM into a fresh session and is self-contained. Sessions close out by
updating this file (their block → DONE record; the wave tracker; anything later blocks must know).

**Canonical references every session grounds in:** `notes/spec_ontario_expansion_prereqs.md` (feasibility + the
architecture change), `landscape_onboarding_runbook.md` (§4 Phases A–H = the method; §4A = gate scope),
`scripts/shard_classify.py` (authoritative classification rules), `notes/retrieval_design.md` §10 (shipped
sharding record), memories `retrieval-sharding-decision` · `golden-suite-variance-floor` ·
`model-and-runtime-config` · `proactivity-is-the-product`.

---

## Locked owner decisions (2026-08-14 — these SUPERSEDE the 2026-08-11 set where they conflict)

**Two jobs were tangled under the word "geography" for three sessions. They share a name and nothing else.
Every decision below depends on keeping them apart:**
- **Job 1 — figure out where the person is.** They type or say a place name; the system maps it to a
  municipality. A place-name list. Mechanical.
- **Job 2 — know which bodies serve that municipality.** Which DSO region, Passport agency, home-care
  region, CTC, school boards. Agency catchments. Genuine research, already five columns on the crosswalk.

1. **SCOPE IS 12 AREAS, NOT 47.** `toronto · hamilton · peel · halton · york · simcoe` (covered) +
   `ottawa · durham · waterloo · london · niagara` (W1) + `windsor` (W2). **10,820,587 people = 76.1% of
   Ontario.** Reason: population per area falls off a cliff after W1 — W1's five areas are worth more than
   the next nineteen combined (4.6 percentage points per area in W1, then 1.2, 0.9, 0.7, 0.45).
2. **The north is out, and with it the unorganized-territory problem.** All ~77,000 Ontarians who live in
   no municipality are in the northern districts. Excluding the north handles them structurally rather than
   as a carve-out. It also removes the DSSAB-class terrain E0d flagged as the main risk to cheap finders.
3. **Order: S1 (spine) → W0 (retro the six covered) → W1 → W2 (Windsor).** The spine comes first because
   retro-passing before the system can reliably tell where someone is means shipping rows that families
   still cannot reach.
4. **Job 1 carries municipality names + FORMER MUNICIPALITY names only. Subdivision names are dropped.**
   Keep a name if the place was **its own incorporated municipality before amalgamation** — a checkable
   MMAH fact, not a judgment. Keeps Scarborough, Etobicoke, North York, Georgetown, Acton, Dundas,
   Ancaster, Stoney Creek, Nepean, Kanata. Drops Glen Abbey, Tyandaga, Headon Forest, Brant Hills, Beaty,
   Coates, Willmott, Falgarwood, Cabbagetown. **Nobody tells a stranger they live in Willmott; they say
   Milton.** This kills the per-area alias research problem, kills most collisions, and removes the class
   of name speech-to-text mangles worst.
   **⚠ One premise of this decision was REFUTED by measurement (S1, test 51): "dropping is safe because the
   model will ask" — it doesn't ask, it answers from training knowledge (named TransHelp on a core-only
   prefix, correctly, which is the danger). The prune STANDS; the fix is at the grounding layer (prompt
   v0.9.4 + the fifth pre-send scan), because the failure is identical for names that were never aliases and
   for all 380 uncovered municipalities — the alias list cannot bound it. See the S1 DONE record.**
   **⚠⚠ THIS DECISION WAS REVERSED (owner, 2026-08-17, session W0) — and the paragraph above was itself
   refuted: W0 measured v0.9.4 leaking 4/10 on test 51's own scenario; it was never the fix S1 believed.
   The everyday names came back as DATA: a new `everyday_names` column (180 names; of 184 unique tokens,
   178 resolve to exactly one area, 2 route to the ask), the fuzzy attach became GAP-based, and risky bare
   names are cue-gated rather than dropped. `former_municipalities` still carries only the
   incorporated-municipality rule — the two columns are kept separate precisely so the rule is not
   corrupted. Full record: the W0 DONE record and `notes/w0_review_brief.md` §4.**
5. **Prune the 233 live aliases to that rule.** Routing change, not a served-byte change.
   **⚠ Partially superseded 2026-08-17 with decision 4's reversal:** the prune of the OLD alias list stands
   (and `york` → York Region stands), but 180 everyday names were re-admitted via the separate
   `everyday_names` column, cue-gated where the bare name is an ordinary word. See the W0 DONE record.
   **`york` resolves to York Region, not Toronto (owner decision 2026-08-14).** It is dropped today, costing
   1,187,917 people their own region's name. York Region is a current place name; the City of York has not
   existed since 1998 and its residents write "Toronto" or their neighbourhood. Reasoning and the exact
   `AMBIGUOUS_TOKEN_RESOLUTIONS` entry are in the S1 block, step 4.
6. **The province-wide spine covers every Ontario municipality, with a `covered` flag.** Uncovered ones
   exist so the system recognises the name and can say plainly that we don't serve there yet — and so
   `npm run gaps:areas` can measure demand. Only covered areas get slices and local rows.
7. **Ask behaviour — three cases, all defined:**
   - **Says a city** → resolve, attach the slice, answer locally.
   - **Says nothing** → **answer federal/provincial FIRST, and ask for the city in the same message.**
     Never gate the first answer on location: federal and provincial apply to every Ontario family, it is
     most of the value, and making a caregiver do paperwork before getting help is the thing this product
     exists to remove. Matches the earned-not-asked principle in `notes/outcome_map.md`. At 76% coverage,
     a quarter of people would otherwise be asked a question that leads nowhere.
   - **Ambiguous or unrecognised** → answer federal/provincial, and ask **naming the specific places**
     ("Clearview near Oakville, or Clearview Township near Collingwood?") — never "which region are you
     in", which most people cannot answer. A Mississauga resident knows they live in Mississauga; they do
     not necessarily know Mississauga is in Peel.
8. **The runbook and the `layer1-onboard-area` skill must be updated to match — AFTER the plan work, not
   during.** Phase A gets simpler (no subdivision research), the `covered` flag is new, the retro modality
   set changes, and Definition of Done gains the row-exists check.

## Locked owner decisions (2026-08-11 — still in force except where superseded above)

1. **Ordering: population-descending** across the remaining 41 areas (manifest derived in E0b, not recalled).
2. **Wave size: 5–7 to start; may grow to 10–12 only after the first two waves prove out, with owner sign-off.**
3. **Counts-out-of-core ships in Phase 0** (E0 Arm B), before any wave.
4. **Thin-where-real + phone ledger:** rows missing phone-only facts ship thin with the gap tracked in
   `notes/phone_ledger.md`; consolidated call batches on the owner's cadence. `low` confidence still ≠ ship.
5. **Locale collisions (decided 2026-08-12 on E0b's measurement): drop-on-ambiguity stays the
   DEFAULT, plus two changes so it almost never fires** — a `designation` column on the crosswalk so
   the matcher stops generating forms a place does not have (removes 6 of 26 collisions
   mechanically), and a declared `AMBIGUOUS_TOKEN_RESOLUTIONS` map, one reasoned entry per token.
   Ask-on-ambiguity was NOT built: measured, the irreducible set is 7 tokens province-wide.
   Both changes are store-only. Full reasoning in `notes/ontario_wave_manifest.md`.
6. **Retro-completeness passes on the existing six:** Halton via E0c (free — the blind validation IS its
   adversarial pass); the other five interleave one per wave in usage order **Toronto → Hamilton → Peel → York →
   Simcoe**. Retro pass = critic + convergence + verified-absence grid backfill, NOT a
   freshness refresh (that's E2's method). **Cost corrected 2026-08-13: the old "~¼ of an onboarding"
   figure is refuted by measurement — E0c effectively WAS a Halton retro at full-area cost.** Retro scope is
   therefore the GAP-YIELDING modality subset (per the Halton dossier's modality-attribution table) + the
   critic, SKIPPING the saturated enumerable layer — estimated (ASSUMED) 40–50% of an area; verify on the
   Toronto retro in W1 and record it in the tracker.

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
- **STRUCTURAL** — any of: a later block's PREMISE is refuted · an architecture trigger crossed — **the
  triggers ARE the fail constants in `scripts/validate_data.py`** (`SIZE_FAIL_CORE_TOKENS` ·
  `SIZE_FAIL_SLICE_TOKENS` · `SIZE_FAIL_PREFIX_TOKENS`; 300K / 120K / 400K as of R1, 2026-08-20 — read
  the file, not this line: this sentence used to restate the numbers and drifted stale within one
  session of the R1 raise, which is R1's own "a constant restated in a second place drifts silently"
  finding) · the matcher-collision policy invalidated · a gate regression sustained through the resample
  protocol · a budget or scope breach. **A deferral rationale that asserts a gate class must run the
  mechanical check (regenerate, diff core) when it is written** — R1 measured a months-old "core edit +
  full gate" premise refuted by one diff (review, 2026-08-21). The session writes a **replan brief** (self-contained, measured-vs-
  assumed tagged, like `session1_learnings_for_replan.md`) and commits it. The owner then pastes ONE line into
  a frontier-model (Fable) session: *"read `<brief path>`, update `notes/ontario_expansion_plan.md`"* — the
  planner replans from the brief + repo; the owner never synthesizes.

**Model assignment:** executor sessions run Opus-class. **Frontier capability (Fable) is used where judgment
concentrates, not where labor concentrates:** (a) the per-wave adversarial-critic subagents, (b) the gate
attribution read whenever a regression survives the first resample, (c) structural replans per the above.
Escape hatch: if the owner judges W1's critic/verification quality insufficient from the dossier, W2 runs
Fable end-to-end and the two waves are compared before deciding the remainder.

## OPTION W0 — ✅ ACTIVATED (owner decision 2026-08-14)

Raised by the independent review of E0c, decided 2026-08-14: **run all five remaining retro passes as a W0
before W1, not interleaved one per wave.** The argument that carried it — the covered areas contain **all of
today's actual families**, so under [[proactivity-is-the-product]] every gap there is a live failure moment
happening now, versus a new area serving zero current users.

**E0d then made the case concrete and much stronger than when it was raised.** Halton alone serves **19 local
rows** against **~105 adjudicated-shippable finds** sitting unshipped — and Halton is the *best*-studied area
in the province, swept three times. The other five have never had a sweep at that depth.

**W0 now runs third overall: S1 (spine) → W0 → W1 → W2.** The retro passes were moved behind the spine on
2026-08-14 because shipping rows into an area whose families cannot be matched to it wastes the work. W1 and
the retired wave template no longer carry retro passes.

## Milestones and measurables

| Milestone | Measurable definition of done |
|---|---|
| **M-E0** architecture shipped | Duplication + absolute budgets + counts-out-of-core live; two clean gate arms, zero content regressions each; post-deploy Neon rows show the new core size; runbook §4A + memories updated |
| **M-E0b** pre-wave kit | Verified 47-area manifest with populations + wave partition committed; collision count MEASURED on projected full-Ontario names + owner policy decision recorded; grid/dossier/ledger templates + symmetry-audit + decline-by-area instruments committed; control arm redefined in harness |
| **M-E0c** protocol validated | Blind Halton run scored: **≥95% row recovery AND 100% template cells dispositioned** → GO for W1. Below either bar → protocol fixed, re-validated on Peel before any wave |
| **M-S1** the spine | Every Ontario municipality in the crosswalk with a `covered` flag; former-municipality names only (subdivisions pruned); **core + all slices byte-identical apart from the deliberate pruning**; exclusion diff read and every newly-ambiguous token dispositioned, with **`york` resolved rather than dropped**; served-beats-unserved implemented; the no-match and ambiguous signals plumbed into `locale.ts` and the three ask cases live; fuzzy matching handles a speech-to-text mangling of a municipality name |
| **M-W0** the covered six at the bar | Halton's ~105 finds verified to the six-test bar and shipped; the other five swept on the six E0d-measured modalities; **critic-yield acceptance ≤2 shippable finds per area AND the critic names any category axis with zero finder coverage — such an axis is swept before the area counts done** (amended 2026-08-19: Toronto converged under the ≤2 bar with four axes never swept); grid 100% dispositioned; **the symmetry audit fixed to check `data/` rather than the disposition note**, then green across all six; gate clean; measured retro cost per area recorded. **TERMINAL (2026-08-20): met, with three declared exceptions the record carries rather than hides — (1) the ≤2 bar was met as written only in Toronto and Hamilton; Peel and Simcoe closed by coordinator ruling with residue declared, York is labeled swept-not-converged; (2) the audit ends at 1 honest phone-pending (Halton HARP) + 1 cell deliberately open until R1 (peel/oh_athome_branch); (3) retro cost is a RANGE, 29–79%, not a number** |
| **M-W1 · M-W2** coverage | Per area: grid 100% dispositioned (row or verified absence — never fetch-only), convergence recorded (2 consecutive dry passes), **critic-yield acceptance ≤2 shippable finds + the category-coverage check (see M-W0, amended 2026-08-19)**, gate clean under the attribution protocol, core + deepest slice + served prefix re-measured against the `validate_data.py` fail constants (120K slice / 400K prefix as of R1's declared, gated raise), dossiers committed, tracker row filled. **The arc ends at 12/12 areas = 76.1% of Ontario** → **✅ MEASURED 2026-10-01 at W2 close-out and
the figure HOLDS: 12/12 areas = 10,818,649 people = 76.1% of all Ontarians** (14,211,681 = the 444
municipalities' 14,134,681 plus the ~77,000 in unorganized territory, every one of them in an
uncovered northern district). Against the municipal-only denominator the same coverage is **76.5%**
— both are correct and the denominator is the entire difference, so **say which one you mean**;
76.1% is the honest headline because the unorganized-territory residents are Ontarians. 35 areas and
3,316,032 people remain. Recomputable from `scripts/fixtures/projected_ontario_crosswalk.csv`. *(This
plan's 10,820,587 and the measurement differ by 1,938 people — under 0.02%, a boundary or vintage
difference in one municipality, not a coverage change.)* Dossiers: committed
for the six W0 areas and for Windsor; **W1's five were never written — see M-E2's warning.** W1 additionally settles the finder-model question on its Ottawa gate |
| **M-E2** refresh defined | ✅ **MET 2026-10-01 — runbook §8, v1.17.** Prioritization rule (core-first, measured) · per-field cadence (from the 2.8% measured break rate over 2,283 URLs; link vs legal currency as independent axes) · fetchability register (host-level triage rules; never repoint on an automated failure alone) · gate consequence per refresh type (pointer to §4A, which owns the rule) · **capacity model built from the timings that EXIST** — W0's six dossiers plus W2's wall-clock and spend, **with every extrapolated figure labelled**, because W1 wrote no dossiers and no wave tracked per-activity hours. The model's own conclusion is stated plainly: exhaustive quarterly agent re-verification of 1,695 rows does not scale, so the commitment splits into a cheap automated universal check plus targeted passes. Cycle 1 scheduled (§8.8); demand review wired with pre-fixed thresholds and its first reading recorded (§8.7) |

## ⚠ SPEND — CORRECTED 2026-08-12 (the original forecast counted the wrong thing)

**The forecast below used to read ~$90–100 for the whole sprint. That number only ever counted PAID GOLDEN
RUNS. It never counted the research — which is where almost all the money actually goes.**

**Golden-gate API spend** (still the only thing needing per-run owner approval) — **updated 2026-08-17
after four real gates: budget $10–15 per gate, and treat a FIX RE-GATE as an expected outcome, not an
overrun.** Every discovery-bearing gate so far cost ~$15 (E0 $14.12 · Session 3 $9.86 · S1 $14.66 — S1's
"overrun" was the gate finding a real grounding bug and re-gating the fix, i.e. the gate working). An
estimate that assumes a gate finds nothing systematically under-forecasts and teaches sessions to avoid
second arms. **W0 FINAL (corrected 2026-08-20 at terminal state): ≈$52–54 across five gates —
Part 1 ≈$19–20 · Toronto corrections $3.34 · Toronto row build ≈$14–16 (w0p2b) · four-area
tier-1 ≈$15.1 (w0p2c). The earlier "~$23" line counted only the first two gates.** A narrow gate
on a completed area is CHEAP: 15 scenarios × 2 arms with a byte-identical core cache-reads at
93–99%. **R1 ACTUAL ≈$36 (2026-08-20)** — ≈$8–9 of it an execution error (concurrent gate arms;
run arms SEQUENTIALLY), the forecasting itself sound (arm C $13.54 vs $14.2 estimated). Remaining:
W1 ~**$10–15 per gate, fix re-gates expected** · W2 ~**$10–15** · E2 $0.

**Research/usage spend — MEASURED on E0c, from the session transcripts:**

| | |
|---|---|
| Effective tokens for one area, blind, to convergence-attempted depth | **71.1M** |
| Agents | **25** (12 launched by the executor, **13 spawned by the agents themselves**) |
| Tool calls | 2,715, of which **1,977 web fetches** |
| Split | research agents **74%** · orchestrator **25%** · adversarial critic **1.5%** |
| Mechanism | **~89% of agent cost is INPUT** — about half of everything is agents *re-reading* pages they already fetched. Only 9% is generation |

**At that rate 41 areas is roughly 30× the written forecast.** Halton is on the expensive side (four
municipalities, two tiers, a split home-care boundary); Ottawa is single-tier and simpler, Niagara's twelve
municipalities and Durham's eight will be worse.

**OWNER DECISION (2026-08-12): pace the cost, do not cut the depth.** Usage-plan upgrade plus overage off,
letting sessions stop at the limit and resume — converting money into wall-clock, which is the cheaper
currency here. Rationale, and it is evidence-based rather than cautious: **Halton had already been through
three passes before E0c and still yielded ~40 gaps.** Depth is what produces the value; the measured false
absences show what thinning it costs.

**⚠ NOTHING ABOUT THE GO-FORWARD METHOD IS CHANGED ON THIS EVIDENCE.** The numbers above are a measurement,
not a mandate. Four cost levers are **PROPOSED and UNVALIDATED** — they are listed here so E0d can test them,
NOT so a wave can adopt them:

1. **Bound the agent fan-out.** Tempting (25% of the run, unobserved) — but the one thing it demonstrably did
   was find a community foundation's disability endowment that nothing else reached. **Capping it is a
   hypothesis, not a saving.** What E0c *does* justify unconditionally is **declaration** — a finder reports
   what it spawned and what came back — because that costs nothing and is what lets a later wave decide the
   cap on evidence instead of instinct. That, and only that, is in runbook v1.9.
2. **Orchestrator works from persisted findings files** rather than holding every report in context.
3. **Report caps** — the hunt records ran long.
4. **The national/provincial funder register built ONCE**, province-wide, instead of per area (~10% — and
   ONLY that genuinely invariant slice: the local-funder sweep must stay per-area, because local chapters,
   their actual offers, and the *absences* are area-specific facts a province-wide pass cannot produce. See
   the E0c DONE record; an earlier, broader version of this idea was wrong and was withdrawn).

**Every one of those is a candidate for E0d to measure. W1 runs the E0c method until something is measured
to be as good.** The one decision already taken is the owner's: **pace the cost, do not cut the depth.**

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

## SESSION E0b — Wave manifest + collision measurement + wave tooling ✅ DONE (2026-08-12)

**Milestone M-E0b met.** No paid runs, no served byte moved (regenerated and diffed after every
change). Five deliverables landed; one owner decision taken; **two structural findings the waves
must absorb, both scheduled into E0c**.

**1. The manifest — `notes/ontario_wave_manifest.md`.** The 47 derived live from the MCCSS page
(2026-08-12; the parser asserts it yields exactly 47 and fails loudly if the layout changes), joined
to the MMAH 444-municipality list and StatCan 2021 census populations. **The MCCSS municipality
lists are stale in 13 of the 47 entries** — Haileybury, New Liskeard, Dymond, Michipicoten, Toronto's
five pre-1998 boroughs — plus typos (*Smith Falls*, *Fort Francis*, *Township Essa*). So MCCSS is the
ASSIGNMENT authority and MMAH is the NAME authority. **A wave must not copy municipality names off
the MCCSS page.**

- **6 covered = 50.3% of Ontario's municipal population.** 41 remaining, population-descending,
  **5 / 6 / 7 / 7 / 7 / 7 / 2** (the tail is short because the sequence runs out).
- **W1** ottawa · durham · waterloo · london · niagara (3.28M) — retro **Toronto**
- **W2** windsor · wellington · greater_sudbury · kingston · peterborough · brantford — retro **Hamilton**
- **W3** hastings · thunder_bay · lambton · oxford · norfolk · cornwall · renfrew — retro **Peel**
- **W4** leeds_grenville · chatham_kent · grey · kawartha_lakes · prescott_russell · st_thomas ·
  northumberland — retro **York** · **the collision wave**
- **W5** stratford · nipissing · lanark · sault_ste_marie · cochrane · bruce · lennox_addington — retro **Simcoe**
- **W6** muskoka · dufferin · huron · parry_sound · kenora · algoma · timiskaming — no retro
- **W7** manitoulin_sudbury · rainy_river — no retro

**2. Collisions MEASURED — risk R4 is closed.** `scripts/build_projected_ontario_names.py` writes a
projected province-wide name table (444 municipalities + 628 former names) as a **side fixture, never
rows in `data/`**; `scripts/measure_locale_collisions.py` replays `build_locale_matcher.build()`'s own
exclusion rules over it, importing the constants rather than restating them.

| | areas | tokens | ambiguous | population losing its own current place name |
|---|---:|---:|---:|---|
| Today | 6 | 425 | 3 | 1,187,917 (8.40%) — bare `york` |
| Full Ontario | 47 | 2,759 | 26 | 2,276,289 (16.10%) |
| Full Ontario, designation-aware | 47 | 1,787 | 20 | 2,276,289 (16.10%) |

**Only 2 of the 406 live tokens break, both Hamilton's** (`hamilton`, `city of hamilton`), because
Northumberland contains a Township of Hamilton — 11,000 people against the City's 569,353.
**W1, W2 and W3 break nothing.** W4 breaks `hamilton`, `city of hamilton`, `haldimand`; W6 breaks
`algoma`, `nipissing`; W7 breaks `sudbury`. Of the 23 new ambiguities only 7 are a place's own
current name, and 6 of those 7 are naming/curation choices rather than facts about Ontario.

**OWNER DECISION (2026-08-12): keep drop-on-ambiguity as the default, plus (a) a `designation` column
on the crosswalk so `municipality_forms()` stops emitting forms a place does not have, and (b) a
declared `AMBIGUOUS_TOKEN_RESOLUTIONS` map, one reasoned entry per token.** Ask-on-ambiguity was NOT
built — measured, it would have been a runtime conversational mechanism serving ~1 token. Both
changes are **store-only** (`COMPACT_FIELDS["geography_crosswalk"]` is a render allowlist, so a column
not added to it moves no served byte). **Nothing is needed before W1.**

**3. Wave tooling, committed and exercised against live data.**
- `scripts/fixtures/coverage_grid.json` — **28 cells derived from the six built areas**, machine-readable
  so the doc and the audit cannot drift; `notes/coverage_grid_template.md` explains it;
  `notes/coverage_grid_dispositions.csv` holds the decisions.
- `scripts/audit_coverage_symmetry.py` — flags a cell filled in ≥k areas and undispositioned in
  another. **Run today it flags 11 cells across the six built areas** (Toronto and Halton no
  home-accessibility repair grant; York no discretionary health benefits, no public-health dental;
  Simcoe no housing-stability fund, no property-tax relief, no low-income transit fare; Peel no
  support-person transit card; Hamilton no 211 body; Halton and Simcoe no adapted recreation).
  **That is the retro passes' seed work list** — each is a row or a verified absence nobody has
  written down. `--strict` exits 1 so a wave cannot close with an open flag.
- `notes/evidence_dossier_template.md` · `notes/phone_ledger.md` (seeded with the two standing
  Burlington/Milton support-person-card lines).
- `web/scripts/gaps_by_area.mjs` (`npm run gaps:areas`) — demand for un-onboarded areas read out of the
  place names families use in the Neon turn log, plus an advisory in-area gap-language signal.
  **Against the live log it finds a Mount Forest family — Wellington, W2.** Writing it re-taught the
  matcher lesson: without longest-first consumption, "Mount Forest" also fired bare "Forest" and
  invented a second area's demand out of one family.

**4. The wave control arm.** `run_golden_tests.py --context-mode wave --wave-areas <slugs>` serves core
plus the areas under test as ONE cached block. Every record stamps `wave_areas`; `context_digest`
covers the exact bytes. `diff_golden_arms.py` now hard-fails when **the control did not hold an area
the treatment attached** — a control thinner than the treatment inverts the gate, and the
"regression" is then the control failing, backwards. Wire-probed (1 block, 1 breakpoint); the
unknown-slug, empty-set and wrong-mode guards all fire.

**5. Runbook v1.7.** "Two sweeps" (a count) becomes a **stopping rule**: per-modality finder passes,
each blind to the others, until **two consecutive dry passes**, with the convergence curve recorded —
a flat curve from pass 1 is a finding about the sweep, not about the area. The **adversarial critic
becomes Phase B2** with its own exit condition and a mandatory hunt record. **Phase C2** is the
coverage grid. Phase G's control arm is now `--context-mode wave`. Grid + dossier + ledger are
Definition-of-Done items.

**6. E0's two assertion residuals, paid down away from a gate** (as E0 scheduled). #38's "reassures a
denial isn't the end" **stops being a regex** — it under-matched a correct answer three times in five
days, each on a different true phrasing, and it cost E0 a frontier-model attribution read to conclude
it was never a regression; it moves to `human` on test 3's warmth-beat precedent, with the machine
floor keeping the 90-day window, the objection route and the fabricated-window guard. Re-graded
against all five banked E0 runs: PASS on every one. **#37's 3500-char cap is deliberately NOT moved** —
its five samples (3222·3432·3453·3543·3711) span three artifacts plus two resamples, at most two per
arm, and two per arm attributes nothing; the samples and the reasoning are now in the file so W1
decides it at ≥5 per arm.

### TWO STRUCTURAL FINDINGS — both scheduled into E0c, both must land before W1

**(a) The service-area derivation does not survive contact with the province.**
`shard_classify.service_area_of()` infers a municipality's area from `upper_tier`, with a two-entry
hand map for exceptions. That is right for all six covered areas and **wrong for 26 of the 47**:
**153 single-tier municipalities whose SSM is not themselves** (every municipality in the nine
northern DSSABs is single-tier, so the rule would create 153 one-municipality "areas" instead of 9
district slices) and **40 lower-tier municipalities whose upper tier is not the SSM** (Middlesex →
City of London, Essex → Windsor, Elgin → St. Thomas, Perth → Stratford, Frontenac → Kingston, SD&G →
Cornwall, Brant → Brantford, Haliburton → Kawartha Lakes, Prince Edward → Lennox & Addington,
Haldimand → Norfolk). **W1 hits it immediately, via London.** Fix: an explicit service-area column on
the crosswalk that `service_area_of()` reads, collapsing `SEPARATED_CITY_SERVICE_AREA` into data.
Store-only, and the acceptance test is that today's six areas render **byte-identical**.

*Classified LOCAL, not STRUCTURAL, and here is the reasoning so the owner can overrule it: no later
block's premise is refuted, no architecture trigger is crossed, and the plan's shape and sequence do
not move. It adds one bounded, provably-no-op task to a session that already rebuilds the crosswalk
mechanically. If that reads as too generous, the escalation is a replan brief — say so and it gets
written.*

**(b) An SSM's name is often not the name families use.** Ten areas are named for a city but serve a
county: a Strathroy family says **"Middlesex"**, not "London". Every area's detail block in the
manifest carries the `area-name aliases to carry` line. Skipping them is a silent recall loss for
exactly the rural families the local tier exists to reach.

### What E0c must now do, in addition to its own block

1. **Add `designation` and an explicit service-area column to `data/geography_crosswalk.csv`**, teach
   `service_area_of()` to read the latter and `municipality_forms()` the former, and add
   `AMBIGUOUS_TOKEN_RESOLUTIONS` (empty at first — its first entry is W4's). **Prove byte-identical**:
   `sh scripts/regenerate_artifacts.sh` then diff `alpha_context_core.txt` and every slice. Store-only
   → no gate. If it is NOT byte-identical, stop: that means the derivation was doing something the
   column does not reproduce, and that is worth understanding before 41 areas depend on it.
2. **Make Phase A require `designation` and the service area for every new municipality**, and require
   the area-name aliases from the manifest.
3. The blind Halton run should exercise **runbook v1.7**, not v1.6 — the dry-pass stopping rule, Phase
   B2's critic, and Phase C2's grid. The audit already flags **2 Halton cells** (no home-accessibility
   repair grant, no adapted recreation): a blind run that finds them is evidence the protocol works.

---

## SESSION E0c — Blind protocol validation on Halton ✅ DONE (2026-08-12) — **GO**

**Milestone M-E0c met. Measured row recovery: 25/25 = 100%. Coverage grid: 28/28 dispositioned.
Both bars cleared → GO for W1.** No paid run; no served byte moved. Canonical record:
`notes/dossiers/halton.md`. Runbook is now **v1.9**.

**The two crosswalk columns shipped first** (`6cce778`). `designation` and `service_area` are now data on
`geography_crosswalk`, seeded from the committed MMAH snapshot and checked against it on every commit.
`service_area_of()` and `area_groups()` read the column, so an area can hold municipalities of different
tiers — which is exactly what London + Middlesex is. `municipality_forms()` emits only the real designation:
**live tokens 406 → 288 with zero bare names lost**, province-wide ambiguities at 47 areas **26 → 20**, and
the live tokens the whole expansion breaks **2 → 1** (`hamilton`, W4). `AMBIGUOUS_TOKEN_RESOLUTIONS` added,
empty, with its rules written down. **Acceptance test passed: core and all six slices byte-identical**; only
the unserved full-mode artifact gained the columns. Writing the seeder surfaced the hazard immediately — a
name-keyed lookup handed the City of Hamilton the *Township* of Hamilton's designation.

**Recovery, by class** (answer key = the strip diff, opened only after the candidate set was frozen):

| Class | Key | Recovered | |
|---|---:|---:|---|
| Local programmes | 14 | 14 | 100% |
| Local resources | 5 | 5 | 100% |
| Single-area interactions | 2 | 2 | 100% |
| Crosswalk rows | 4 | 4 | 100% — **geography spine ASSISTED** by the validator's MMAH check, declared |
| Cross-area catchment extensions | 6 | 6 | 100%, and **no duplicate body was authored** |
| Former-municipality alias tokens | 28 | 28 | 100% (Burlington's six came back **unsourced** — re-source them) |

**⚠ THE SWEEP DID NOT CONVERGE, AND THAT IS THE FINDING.** Three passes, none dry; the frontier-model critic
then found **20 holes, 7 genuinely new**. Pass 2's angles were not more of pass 1 — they produced whole
categories pass 1 could not structurally reach. **The modality table was incomplete, not the diligence.**
Runbook v1.9 adds three modalities and tightens the stopping rule to *two dry passes across the full table*.

**Three FALSE ABSENCES were measured** — the most valuable output of the run:
1. A competent fetch-only agent wrote *"the Town of Halton Hills has no recreation fee-assistance programme
   of its own."* It has one, inside a **collapsed JavaScript accordion** on a different page, reachable only
   by driving a browser. → **a fetch-only "not found" is no longer a verified absence** (runbook Phase B step 0).
2. The community index reported **no Down syndrome association** for Halton; the school boards' SEAC lists
   have one.
3. The community index reported **no adult dual-diagnosis provider**; there is one — on the *neighbouring
   region's* healthline (St. Joseph's Hamilton), invisible to a "Halton"-scoped sweep.

**Modality calibration the waves should weight** (measured yield, not opinion):
- **Agency snowball is the highest-yield modality** — organisations list each other, and the small ones exist
  only on a bigger one's resource page. Its three richest artefacts were unreachable by directory search.
- **Provincial programme → local delivery agent** produced an entire layer (lead-agency designations, the
  ODSP-ES provider list from open data, ADP authorizers) that seven pass-1 modalities never touched.
- **Local news + council/staff reports** is the only modality that sees *change* — and the only one that
  could settle whether a programme with a dead public page was still running.
- **School-board guides beat government pages** for naming small local agencies. Run both boards: Halton's
  Catholic board publishes a transition guide naming agencies with addresses; the public board names none.
- Low relative yield for effort: service clubs and fraternal orders (near-total verified absence), and
  wish/dream charities (zero new area-specific rows).

**Two hard operational limits found:** the **WebSearch 200-call session cap bound in six of thirteen agents**
(this will bite hard at 5–7 areas per wave), and **direct PDF fetches return unparsed binary** —
`r.jina.ai` clears both that and most 403s, **but only if the inner scheme stays `https`**.

**Free finds — real Halton gaps, ~15 programme-class and ~25 provider-class**, listed in the dossier §7.
They close **both** symmetry-audit flags for Halton (home-accessibility repair, adapted recreation) and add
the elopement-safety, crisis-line, transition-internship and public-health-dental cells. **Not shipped this
session — batched into W1** (see the W1 block; they are slice-only and gate narrow, but they ride W1's full
gate anyway, so there is nothing to gain from a separate $2–5 run).

**Freshness corrections the run produced against LIVE rows:** Burlington's rec fee assistance widened to
LICO+25% with two-year approvals; `prog_milton_access_plus`'s explicit "re-verify the fare" is **resolved**
(conventional fare, cash $4.25 from 2026-01-02, SPLIT covers 100% for eligible Milton residents);
**United Way Halton & Hamilton dissolved 2026-04-01** (permanent — the body no longer exists under that name).

**OWNER RULING (2026-08-12) — labour disruption does NOT go into rows.** The run also surfaced real turmoil
(CWSDS emptied five group homes Oct 2025 and was struck Nov 2025 – Mar 2026; a province-wide community-services
strike was still running on 2026-08-10; Community Living Oakville was in a legal strike position in May).
**Layer 1 records the persistent state of the landscape — the agency exists.** Do not withhold a row,
downgrade confidence, or hedge prose because of a strike; a caregiver reading that row in 2027 would be told
about a dispute that ended a year earlier. **The dividing line is permanence, not severity:** a dissolution,
closure or rename is corrected now; a strike or a paused intake is not a row edit; an **ambiguous-but-dated**
event like the group-home consolidation is carried as a **refresh trigger** for E2 to re-verify, and the rows
change only if it has not reversed by then. Full statement: `notes/dossiers/halton.md` §7c-bis. **Every wave
inherits this.**

**Also fixed on main:** the shard-reconstruction negative tests could pass *vacuously* — the "stranger slice"
was only required to be foreign to the multi-area fixture, so when it landed on the single-area row's own
area the corruption was a no-op. Removing Halton made them collide immediately; any wave that reorders
`local_resources` could have done the same.

**Instruments committed:** `scripts/strip_area_for_blind_validation.py` (mechanical, refuses to run anywhere
with a `.git`), `notes/dossiers/halton.md`, 28 Halton rows in `notes/coverage_grid_dispositions.csv`,
3 new locale fixtures, 3 new phone-ledger lines (HARP status · APSW delivery agent · the ActiVan cash fare).

---

## SESSION E0c — original block (superseded by the DONE record above)

*Kept for provenance. Do not re-run.*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** Stop points: (1) a small paid gate ONLY if shipping found Halton gaps this
session (estimate ~$2–5; alternatively batch them into W1's gate — say which in the close-out); (2) push if
shipping; (3) judgment fork. **Ground truth is the repo, not this prompt.** Prereqs: E0 + E0b DONE.

You're picking up **Antonio**. Job: prove the onboarding protocol finds what exists, against ground truth we
already own — BEFORE 41 unknown areas inherit its blind spots.

0. **First, the two crosswalk columns E0b's measurement made necessary** (full statement in E0b's DONE
   record above — read it): add `designation` and an explicit **service-area** column to
   `data/geography_crosswalk.csv`; have `shard_classify.service_area_of()` read the service-area column
   instead of inferring from `upper_tier` (the inference misfiles 193 municipalities across 26 of the 47
   areas, and **W1 hits it via London/Middlesex**); have `build_locale_matcher.municipality_forms()` emit
   only the real designation; add an empty `AMBIGUOUS_TOKEN_RESOLUTIONS` map per the collision decision.
   **Both are store-only** — `COMPACT_FIELDS["geography_crosswalk"]` is a render allowlist. **Acceptance
   test: `sh scripts/regenerate_artifacts.sh`, then diff `alpha_context_core.txt` and every slice —
   byte-identical, or stop and understand why before 41 areas depend on it.** Also make runbook Phase A
   require both columns, plus the area-name aliases the manifest lists per area.
1. **Prepare the blind fixture.** Do this AFTER item 0 is committed to main — item 0's acceptance test is
   byte-identical artifacts, and a stripped Halton changes them, so the two cannot be in flight together.
   In an isolated worktree, strip every Halton-classified row (programs, resources, joins, single-area
   interactions, its scenarios/fixtures) from `data/` — mechanically, via `shard_classify` (commit the
   stripping script; the diff is the answer key). The blind session must have no access to the real Halton
   rows, the Halton slice artifact, or git history of them.
   - **⚠ STRIP `scripts/fixtures/projected_ontario_crosswalk.csv` TOO — it leaks part of the answer key.**
     E0b merged the six covered areas' hand-curated aliases into that fixture so the collision measurement's
     "today" arm matched the live token set, which means Halton's Burlington row carries *Aldershot, Alton
     Village, Brant Hills, Headon Forest, Roseland, Tyandaga* in plain sight. Blank the
     `former_municipalities` cell for Halton's four municipalities in the worktree copy. Leave the rest of
     the fixture: the municipality names, tiers and SSM assignment are public MMAH facts the blind session is
     entitled to, and `validate_data.py`'s geography-authority check needs them to run at all.
   - **Because of that check, Phase A geography is partly ASSISTED, not blind.** The validator will refuse a
     wrong municipality spelling or a wrong service area. That is correct behaviour and worth keeping — but
     **score crosswalk facts as their own class in item 3 and say they were assisted**, so the headline
     recovery rate is not flattered by a check doing the work.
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
recovery rate. **Do the memory and plan updates from the MAIN checkout, not the blind worktree** — memory
`multi-session-worktree-workflow` records that the memory store × worktree interaction is unverified, and the
blind worktree is throwaway by design. **On GO: write `## SESSION W1` into this plan as a concrete block — the W‹n› template with wave
number, W1's areas, and retro area (Toronto) filled in from the manifest — so the owner pastes it verbatim,
editing nothing.**

---

> **✅ THAT REVIEW LANDED AND IS CLOSED (2026-08-14).** Brief: `notes/e0c_learnings_for_review.md`.
> Its three live questions are all answered: the E0c go/no-go bar was sound but saturated (recovery is
> retired as a bar, critic-yield replaces it); E0d was worth running and produced the finder-model answer
> plus two silent-failure tooling bugs; and **47 areas is NOT the right target — scope is now 12.**
> Its W0 recommendation was accepted. Nothing here blocks a session any more.

## SESSION E0d — The candidate cheap configuration ✅ DONE (2026-08-13) — **VIABLE; SECOND SAMPLE REQUIRED**

**Full record: `notes/e0d_results.md`. Brief-adaptation diff: `notes/e0d_brief_adaptation.md`.**
No paid run; no served byte moved; no data rows.

| Measure | E0c (control) | E0d (candidate) | |
|---|---:|---:|---|
| **Known-row recovery** (25-row answer key) | 25/25 | **25/25** | **gate 1 cleared** |
| **Adjudicated shippable novel finds** | 36 | **102** | **2.83×** |
| Research tool calls | 2,715 | **1,547** | 0.57× |
| Shippable finds per 100 tool calls | 1.3 | **6.6** | **5.0×** |
| Alias tokens | 28/28 | **11/28** | **the one regression** |
| Overlap with E0c §7 (diagnostic only) | — | ~30/35 | ~86% |

**Decision-rule branch: yield ≥85% → configuration VIABLE → run a second cheap sample before acting.**
Not adopted on one sample. A false "cheap works" is still costlier than a false "cheap doesn't".

**Yield method.** E0c pool = dossier §7a+§7b+§7c (39, curated). E0d pool = its 273 candidates minus the 25
live rows (247, deliberately uncurated and tagged). All 286 shuffled under a fixed seed, blinded, split
four ways, adjudicated by four judges blind to arm. **The shippable COUNTS are the apples-to-apples number;
the precision rates (92.3% vs 41.3%) are a curation artifact and must not be read as noise.** The 2.83× is
an **upper bound** — but even if E0c's true shippable count were double what it recorded, E0d still clears
the bar. NOT-REAL: E0c 2.6% · E0d 5.3%; all four judges independently found the failure mode is *"surfaced
an intention or misfiled a place, not hallucinated programmes"*. Both arms lost HARP to the same ruling.

**⚠ THE PER-MODALITY TABLE — the first time any modality has been scored for PRECISION** (full table in the
results file). **Read it alongside, not against, E0c's calibration: E0c ranked modalities by *unique
contribution*, this ranks them by *adjudicated shippability*.** Both runs agree snowball contributes the most
unique finds; what is new is how much of that is out of scope. No cross-arm modality claim is available —
E0c's modalities were never adjudicated this way.
1. **Municipal sites are the cleanest source measured — 18/18, zero losses.** Never skip or thin this one.
2. **211/community index is the single biggest shippable contributor (31).**
3. **Snowball: highest volume, 32% precision.** Keep it; don't treat its output as rows without a scope filter.
4. **Funding aggregators are the worst precision measured — 4 shippable of 33**, the rest service clubs,
   fraternal orders and hospital foundations with no family-facing fund. **Replicates E0c's own "low yield
   for effort" finding** with a number. E0c weighted the modality up on one rich artifact (Holland Bloorview);
   one rich document is not a reason to weight a whole sweep.

**The one regression — alias tokens 11/28, and it is BRIEF-FIT, not capability.** The brief asks for
"historic villages, hamlets and well-known **neighbourhoods**"; E0c served the neighbourhood reading
(Glen Abbey, Tyandaga, Beaty), E0d the historic reading (Campbellville, Nelson, Nassagaweya) — correctly
sourced and honestly self-flagged. Halton Hills scores 7/7 because there the readings coincide. The
verbatim-brief rule forbade the one-word fix. **Fix the instruction before any wave runs this config** —
an unmatched Glen Abbey family is E0b structural finding (b) happening for real.

**Where the cheap arm BEAT the expensive one** (recorded so this is not read as a negative result):
`insidehalton.com`, which E0c recorded as *"effectively unsearched"*, was cracked via DuckDuckGo-through-
r.jina.ai → five finds E0c lacks · **HARP resolved out of the 331-page 2026 Budget PDF** via local PyMuPDF
scanning, a technique in neither arm's briefs · the CIOC `STerms` parameter recovered from OpenCIOC's public
GitHub source · the JS-accordion row and `oakcl.org` both recovered · **ActiVan companions ride free**,
closing a phone-ledger line · novel finds incl. MagnusCards, SMILE Canada's Accessibility Fund, care-A-van
free to all riders since 2025-05-01, and Halton Hills replacing physical-only ActiVan forms.

**Cost levers, measured:** the **≤2 fan-out cap barely bound** (12 finders → 16 sub-agents; E0c's 12 → 13).
Capping breadth saves almost nothing — **E0c's unobserved 25% came from THREE-LEVEL recursion, so the
one-level rule is the clause doing the work**. Fetch-persistence did **not** lose cross-report connections
(791 digests on disk), though finders needed nudging to read their own sub-agents' files back.
**No token ratio is claimed against E0c's 71.1M** — the harness counts on a different basis and quoting
across two metrics is the error the corrected spend section exists to prevent. Tool calls are comparable.

**Confounds, all biasing AGAINST the candidate:** I over-parallelised (10 concurrent vs E0c's 7→3→2),
producing a 20-concurrent-subagent spawn block, WebSearch exhaustion, and **Chrome tab contention two agents
independently reported and correctly refused to work through**. My mid-run nudges are an intervention E0c
lacked and slightly *raise* E0d's yield — twice I wrongly called a slow sub-agent dead (one finished at 16.7
min / 169 tool calls) and both agents corrected me in writing. **The adversarial critic could not run on
Fable — four launches died on immediate 529 — so it was re-run on Opus as a declared substitution and its
finds are excluded from BOTH arms' yields. This run therefore has NO convergence evidence.** The
adjudication also ran on Opus, blind and symmetric. E0d's pool is Sonnet-finders-only while E0c's 39
includes its Fable critic's 7 finds — making the comparison conservative.

**What W1 must do with this:** W1 still runs the **E0c configuration** — one sample does not change the
waves. But W1 **should** adopt the corrected per-modality weighting above, and **must** carry the alias fix.

### Next actions, in order
1. **Fix the alias instruction** (one clause naming current neighbourhood/subdivision names as in scope).
2. **Second sample on a DIFFERENT area** — Ottawa or Durham, not Halton; a same-area re-run cannot separate
   configuration from area. **Run it sequentially, not 10-wide.**
3. If it holds → adopt for the waves with corrected modality weights; **re-validate at the first
   sparse/DSSAB-class area (~W5)** before trusting the tail.
4. Keep the **one-level** sub-agent rule; the ≤2 cap is optional.
5. Orchestrator stays Opus; critic stays frontier and **remains unmeasured on this fixture**.

---

## SESSION E0d — original block (superseded by the DONE record above)

*Kept for provenance. Do not re-run.*

*Paste from here. Runs BEFORE W1. No paid golden run, no data rows, no served bytes.*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` in FULL**, then
**`notes/dossiers/halton.md` §0, §3, §4.1 and §7** — the E0c dossier is the fixture's answer key and this
experiment's benchmark. **PREREQUISITE: `notes/e0c_finder_briefs.md` must exist** (the 12 executor briefs,
verbatim, exported from the E0c session — a fresh session cannot read another session's transcript). If it
does not exist, STOP and tell the owner to have the E0c session commit it.

**What this tests (reframed 2026-08-13 after independent review): not "is the model good enough" but
"is the configuration we would actually run good enough."** One arm, three deliberate changes bundled:
**Sonnet-5 finders + capped declared fan-out + fetch-persistence — scored on YIELD.** Bundling is
intentional: if the combined configuration preserves yield, we adopt it and attribution between its parts
does not matter; attribution only matters on failure, and the third-arm contingency below covers that.
**Under the owner's pace-don't-cut decision the payoff is denominated in THROUGHPUT (areas per usage
window), not dollars** — which is why token *count* reduction (hygiene) rides along with token *price*
reduction (model): E0c measured that ~half of all cost was agents re-reading pages already fetched.

**⚠ THE SCORING TRAP — TWO LAYERS, avoid both:**
1. *Do not score on the 25 answer-key rows* (saturated, ~4 modalities each; no discriminating power).
2. **Do not score on OVERLAP with E0c's ~40 gap finds either.** Those finds averaged ~1.1 modalities each —
   near-singular events — which means a FRONTIER re-run of the same briefs would itself overlap poorly with
   its own first draw. There is no measured same-model overlap baseline (too expensive to buy), so any
   overlap threshold floats on an unknown denominator. This is [[golden-suite-variance-floor]] transposed to
   research: one sample per arm, and here even the control is one sample. **Overlap is recorded as a
   DIAGNOSTIC only.**

**Score on YIELD, via blind pooled adjudication:** pool this run's beyond-answer-key candidate finds with
E0c's ~40, strip the arm labels, and have the frontier critic adjudicate every item (real-and-shippable /
real-but-out-of-scope / not-real). The arms are compared on **count × adjudicated quality of novel finds**.
Two runs can be equally good and overlap at 40%; yield measures discovery power, overlap measures agreement
with one lucky draw.

**Method:**
1. Rebuild the blind fixture: `scripts/strip_area_for_blind_validation.py --area halton`. Deterministic —
   identical fixture and answer key to E0c. (Web state has drifted a day or two; log fetch failures rather
   than chasing them.)
2. Re-run the **12 briefs from `notes/e0c_finder_briefs.md`** — and read that file's caveats first:
   briefs 8–12 carry findings from the passes before them (the `r.jina.ai` note, snowball seeds), so they
   are NOT independent of pass 1. That is fine for this A/B — both arms share the identical dependency —
   but do not read pass-2+ results as evidence of unaided discovery, and note the 13 sub-agent briefs are
   not in the file (finder-authored, never captured; the declaration requirement exists because of this). **One mechanical brief-adaptation pass is
   allowed** — clarifications only, no new content, diff committed — because the briefs were implicitly
   tuned against frontier finder behaviour and Sonnet 5's documented trait on this project is more literal
   instruction-following; without this, a "Sonnet finds less" result partly measures brief-fit, not
   capability. Brief-fit is hereby the **third declared suspect** alongside model and fan-out cap.
3. **Finders on Sonnet 5.** Not Haiku — Sonnet beat Opus on this project's own golden suite at 0.40×
   ([[sonnet5-solo-golden-eval]]); that eval measured answering from cached context, not web research, so it
   is a prior, not a result.
4. **Fan-out capped AND declared:** ≤2 sub-agents per finder, one level deep, distinct source class, model
   named explicitly on every spawn (a sub-agent may inherit the *session* model — unstated, it silently runs
   Opus and invalidates the arm).
5. **Fetch-persistence (the hygiene half of the candidate config):** finders persist fetched-page digests
   and findings to files; the orchestrator works from the files, not from full reports held in context;
   report caps apply. **This is itself under test, not assumed lossless** — persisted-file orchestration
   could lose the cross-report connections in-context reading enabled. It shares the arm; the third-arm
   rule covers it.
6. **Critic stays on Fable** (1.5% of E0c's cost, 7 of its new findings — nothing to gain by testing it).
   **Orchestrator stays Opus.** The honest claim is *cheap hygienic finders under an expensive orchestrator*.
7. Capture per-agent tokens and tool calls; verify from transcripts that every agent ran on the intended
   model; record effective tokens for the arm and the ratio vs E0c's 71.1M.

**Decision rule — fixed BEFORE the run:**

| Result | Reading | Action |
|---|---|---|
| **<95%** of the 25 known rows | clearly worse — even saturated rows are being missed | stop; keep the E0c configuration |
| Known rows fine, **adjudicated yield <70%** of E0c's (count × quality) | cheap config saturates the easy layer, misses the valuable one — **the expected outcome** | keep the E0c configuration; pace the cost |
| Yield **≥85%** of E0c's | candidate config viable | **run a second cheap sample before acting** — one sample cannot separate configuration from run-to-run variance; if the second holds, adopt, AND schedule a re-validation on the first sparse/DSSAB-class area (~W5) before trusting it on the tail, where the modality mix shifts toward exactly the judgment-heavy classes a cheap model would degrade on. Halton is the friendliest terrain in the province |
| Yield **70–85%** | ambiguous | **split by modality** — the per-modality yield table (mandatory deliverable, every branch: finds are modality-attributable for free) decides which sweeps go cheap (mechanical: municipal-site walks, directory enumeration, alias harvesting) and which stay on the current model (snowball, news/council, anything judgment-heavy) |
| Any failing/ambiguous result where the suspect matters | — | name the suspect (model vs fan-out cap vs brief-fit vs fetch-persistence) and, only if the answer would change the waves, run the third arm: current model + the same cap/hygiene |

Run **one** sample first. A false "cheap works" is far more costly than a false "cheap doesn't."

**Validity limits, stated up front so the close-out can't oversell:** (a) verbatim briefs = the pre-v1.9
modality table, so the result licenses only the relative claim ("this configuration vs E0c's on the same
method"), never "X% of what a v1.9 wave would find"; (b) nothing here answers whether EITHER configuration
is sufficient — gap finds at ~1.1 modalities each imply the true set is larger than anything measured; that
is what the per-wave critic and convergence bar exist for.

**Close-out:** record in this block — known-row recovery, adjudicated yield ratio, the per-modality yield
table, overlap (diagnostic), effective tokens per arm and the cost/throughput ratio, the decision taken, and
the resulting model/config assignment for the waves. Update runbook §4 only if the result changes the
method. If the answer is "keep the E0c configuration", say so plainly — a negative result is worth as much
as a positive one and must not be reported as a failure.

---

## SESSION S1 — The municipality spine ✅ DONE (2026-08-17) — **SHIPPED + LIVE**

### The gate — two runs, $14.66 against a $10–13 estimate

**Zero sustained content regressions, both gates.** Overrun declared: the estimate covered one
gate; the S1 gate found a real grounding gap, and the owner authorised a second arm for the fix.

**Gate 1 (S1 build vs the shipping build).** 49 + 51 scenarios, 0 errors. 7 raw regressions → 6
explained by the control's own re-run → #30 settled at **5 samples per arm: fires in BOTH**
(control 1/5, treatment 2/5). #50 inverted as designed; #49 and #52 pass.

**Gate 2 (v0.9.4 vs the gated S1 build).** The previously-gated arm is the control, so one new arm.
4 raw regressions → #40 and #41 pass B's own re-run → the two survivors both resolved as
pre-existing:
- **#27** at 5 samples per arm: **4/5 fail on BOTH builds.** The one passing control sample in the
  main run was the lucky draw. Not a v0.9.4 effect — and worth logging to F8, because an ~80%
  tic rate on one scenario is far worse than the ~15% the residual was measured at overall.
- **#37** 3677 chars, inside E0b's banked spread (3222 · 3432 · 3453 · 3543 · 3711). **Deliberately
  NOT decided here** — E0b left it for W1 at ≥5 samples per arm, and this is a sixth sample for
  that record, not a verdict.

**A mechanism was hypothesised and refuted rather than assumed.** v0.9.4 adds prompt text and tells
the model to replace a named program with a longer phrase, so it could plausibly have lengthened
answers and pushed #37 over the cap. Measured: v0.9.4 is **1.5% SHORTER** on average (mean 3121 →
3075), longer in only 19 of 51 scenarios. The hypothesis died on the data.

### THE FINDING THE GATE BOUGHT — and the recommendation it killed

Test 51 put a family in **Bramalea** with no slice attached. The model named **TransHelp**, a Peel
slice-only row it could not see, reasoning from its own training knowledge. **It was right — which
is the problem**, because nothing separates the times recall is right from the times it is not.

**Grounding rule 7 did not catch it, for a precise reason:** its enumerations read "local
organization, clinic, or provider" and "clinic, office, phone number, or address". A **program** was
on neither. The model went through a hole in the enumeration, not around the rule.

**The first recommendation off this finding was wrong and the owner caught it.** "Re-admit the
Malton-class names" has no stopping rule — if the criterion is *the model knows this name from
training*, that is most of the 187 (Thornhill, Kleinburg, Unionville, Oak Ridges, Stouffville…),
which is the judgement call decision 4 exists to eliminate. Bramalea does not even pass the
bounded criterion: Brampton is reachable. **The failure is about GROUNDING, not aliases** — it is
identical for names that were never aliases ("the Beaches") and for all 380 uncovered
municipalities. The prune made it visible on 187 more inputs; it did not create it, and the alias
list cannot bound it.

**Fixed at the grounding layer instead (prompt v0.9.4):** both enumerations lead with `program`,
plus a **fifth hard pre-send scan** in the proven scan-and-delete shape — scan every named local
thing, confirm it is IN CONTEXT, delete and replace with the TYPE plus the provincial front door.
It also bans describing the mechanism to the family, because the same answer leaked *"I don't have
Peel's local specifics loaded in front of me for this conversation"*. **Measured effect:** test 51
stopped naming TransHelp and now says *"Bramalea is part of Brampton — but I want to confirm that
before pointing you toward anything specific… Can you confirm you're in Brampton (Peel Region)?"*

**The relief valve's stopping rule is now a QUERY, not a judgement.** `check_reachability()` runs on
every matcher build: unreachable at all = hard fail, always; reachable only by a qualified form =
hard fail unless declared with a reason. Today that set is exactly {King, Tiny, Tay, Essa} — the
four sub-5-character township names the length heuristic excludes as ordinary words. It will never
grow to 187 because it never asks how well known a name is. **It will trip on Ajax at W1**, which
is the point.

### Two assertions left deliberately RED — pay them down away from a gate

Test 51 still fails two checks, and **both are the assertion's fault, not the model's**. Loosening
them against the run that grades them is exactly what E0 refused to do, so they stay red and W0/W1
fixes them in a session that is not grading itself:
1. **"asks for the city or town"** — the model asks by confirming a hypothesis (*"Can you confirm
   you're in Brampton?"*), which is better than an open ask, and the regex misses it. Same defect
   as #38 in E0b: grading PHRASING when it means to grade BEHAVIOUR. (Widened once already this
   session, before the v0.9.4 run — it needs widening again.)
2. **"doesn't guess Brampton or Peel"** — this now **contradicts prompt v0.9.4**, which
   deliberately instructs the model to state the geography and ask, while withholding the program
   name. The assertion encodes the pre-fix design. **Flagged because I authored both**: a reviewer
   should check I did not move the goalposts.


**Milestone M-S1 met apart from the gate.** Steps 1–7 shipped to `main` (`ab02b8f` the spine ·
`04568c3` the prune, the routing and the ask · `8641a7b` gate prep). Step 8 is the standing paid
stop point and is waiting on the owner. Job 1 only — no Job 2 column was touched.

**The spine: 34 crosswalk rows → 414, at ZERO served cost.** Every Ontario municipality now has a
row; 380 carry `covered=false` and nothing but a name, a designation, a tier and an upper tier.
Names are never typed — `scripts/build_municipality_spine.py` reads the committed MMAH snapshot,
and `validate_data.py` now checks COMPLETENESS in both directions, so a municipality missing from
the spine fails the commit instead of costing one family their locale in silence.

**MEASURED: core, all six slices and the compact artifact were byte-identical after the spine
landed.** Three seams had to be closed to make that true, and the reconstruction check caught each
one: the renderer filters uncovered rows out of compact and full mode; the slice geography filter
also tests `covered`, because `geo_dest` is keyed by municipality NAME and Northumberland's
Township of Hamilton would otherwise have ridden into the Hamilton slice on the City's
destination; and the crosswalk's key becomes (municipality, tier, upper tier), since those two
Hamiltons are the first rows in the file to share a name.

**The prune: 233 aliases → 46, and the rule turned on one distinction.** A POLICE VILLAGE was not
a municipality — it was a service district inside a township with no corporate existence — which is
what drops Malton, Unionville, Oak Ridges, Hawkestone and Thornton despite their names. Sourced per
municipality, with the evidence and the per-name decisions in
**`notes/former_municipality_prune.md`**. Two names are kept on a reading rather than a bare fact
and are declared there: `York` (a real former municipality, resolved to York Region) and
`Old Toronto` (a retronym for a real one).

**MEASURED COST OF THE PRUNE, and it is not zero.** Five dropped names are the Malton class:
Bramalea, Keswick, Malton, Aldershot and King City. **King City was RE-ADMITTED before the gate
(owner decision 2026-08-17)**; the other four were not. The distinction is not fame, it is whether
the rule's own safety net exists: a dropped name almost always sits inside a municipality whose
CURRENT name families also write (a Keswick family says "Georgina"), and King City had no such
fallback — bare "King" is four characters and excluded, so the prune left the Township of King with
no everyday name at all. Measured, not assumed: `detect_locale("I live in King City")` returned
`{areas: [], signal: None}` — no slice AND no location note, because the fuzzy length gate rejects
`kingcity`(8) against `kingtownship`(12) before similarity is computed. The family would have been
asked for a city they had just named. The relief valve is `RE_ADMITTED_NAMES` in
`build_locale_matcher.py`, deliberately NOT the crosswalk's `former_municipalities` column (that
column means "was its own incorporated municipality", and King City was not — writing it there
would corrupt the rule and get it re-pruned by the next person who applies it). Otherwise the valve
stays empty, as the plan requires — and to make it operable, the prune writes
`scripts/fixtures/pruned_former_names.csv` (187 names with the area each used to reach) and
`npm run gaps:areas` gained a DROPPED NAMES section. Without that the drop would have been
invisible: nothing matches, the turn looks fine, and nothing anywhere records that the family
already answered. E2's demand review reads it.

**`york` resolves to York Region** — the single largest live recall repair in the table, 1,173,334
people getting their own region's name back — written as a reasoned `AMBIGUOUS_TOKEN_RESOLUTIONS`
entry with the owner decision dated in it.

**Served-beats-unserved shipped, and it closes E0b's one predicted breakage before W4 could reach
it.** A token claimed by one covered and one uncovered area goes to the covered one; only two
COVERED areas colliding still drops. Longest-token-first still wins over it, so a family writing
"Hamilton Township" gets the township recognised and no slice — the rule is about one token claimed
twice, not a licence for a short covered name to swallow a longer unserved one.

**THE EXCLUSION DIFF, read in full.** Covered tokens 288 → **145** (144 from the rule, plus
`king city` from the relief valve). **146 removed** (all pruned
aliases: simcoe 61, york 33, peel 21, halton 16, toronto 15). **2 added** — `york` (resolved) and
`clearview` (unblocked: it was dropped as ambiguous between the Simcoe township and an Oakville
neighbourhood, and the neighbourhood is gone). **0 moved.** Ambiguous 3 → **0**. Newly-ambiguous
tokens to disposition: **none** — served-beats-unserved absorbs every covered/uncovered collision,
and there is only one. 1,304 tokens are now recognised-but-unserved. 18 new `RISKY_BARE_ALIASES`
entries cover uncovered townships whose bare name is an ordinary word or a common surname
(Marathon, Prince, Gordon…); London, Windsor, Kingston, Chatham, Cambridge and Perth are
deliberately NOT listed, because for a municipality the bare name is usually the only form a
family writes and four of them are areas this arc onboards.

**Collisions re-measured, with a new arm that matters.** `measure_locale_collisions.py` had a
6-area arm and a 47-area arm; the 47 is no longer a forecast of anything we intend to build. The
12-area IN-SCOPE arm is new, and declared-resolved tokens are now separated from tokens actually
lost. **MEASURED: 0 of 144 live tokens are lost across the entire remaining arc.**

**The ask is plumbed.** `web/lib/locale.ts` returned an empty array and told the model nothing, so a
dropped token and a family who mentioned no location were indistinguishable. It now returns
`{areas, signal}` and names three cases: recognised-but-unserved, ambiguous between named places,
and a probable speech-to-text mangling. **Cascade invariant honoured** — the signal is appended to
the last user message, never to the system blocks; `lastUser` is captured before, so the turn log
still records what the family wrote. The golden harness reproduces it on production's own condition
(only when no slice attaches), so the gate grades the turns production sends.

**Fuzzy matching ships with the guard that makes it safe.** Similarity on space- and
punctuation-stripped forms — the trick for speech-to-text, which splits and rejoins proper nouns
more often than it gets letters wrong. Fuzzy PROPOSES; it attaches only when one candidate clears
0.92 AND the runner-up is 0.08 behind. **The negative fixtures earned their keep immediately:**
"the waiting list is the barrier" scores 0.86 against Barrie — a better near-miss than "Missisaga"
at 0.82. No threshold separates those, because the difference is not spelling; it is that one sits
in a place-name position and the other is a noun in a sentence. Hence `PLACE_CUES`: a near-miss is
only considered after "in", "near", "we live in" and their kind, or as a short bare answer. Parity
now compares the WHOLE decision — areas and the exact signal text — across both implementations:
**59 fixtures, python == runtime == expected.**

**ACCEPTANCE TEST (step 3), classified line by line.** Everything that moved in core and the six
slices: 45 alias-pruning rows, 12 lines of the core prose that DESCRIBES those aliases (it named
Malton and Bramalea as aliases and would otherwise have been left contradicting the data — same
change, declared), and 7 lines of the deliberate prompt edit. **Nothing else moved.**

**MEASURED TOKENS (exact `count_tokens`), before → after:**

| | before | after | |
|---|---:|---:|---:|
| **core** | 230,908 | **231,471** | +563 |
| hamilton | 29,193 | 29,193 | 0 |
| toronto | 24,349 | 24,247 | −102 |
| peel | 14,864 | 14,699 | −165 |
| halton | 18,553 | 18,386 | −167 |
| york | 23,066 | 22,780 | −286 |
| simcoe | 26,567 | 26,046 | −521 |
| compact | 358,066 | 357,388 | −678 |

Core at 77% of the 300K trigger; deepest slice at 58% of 50K. Prompt **v0.9.3**, DRAFTED.

**Gate scenarios changed, and two of them had to be.** #50 required the model to NOTICE that "York"
is ambiguous and refuse to answer locally — the owner decision inverts that, so a hedge is now the
failure. #49 tested alias resolution through Bramalea, which the prune dropped; it moves to Port
Credit, same two-hop shape. Both also carried a self-defeating context line — *'The words "Brampton"
and "Peel" never appear'* contains both words, so the matcher attached Peel off the sentence
claiming it wouldn't. Two scenarios added: **#51** a pruned name (must answer federal/provincial in
full, then ask for the CITY, and name no municipality's transit program — the relief valve's canary)
and **#52** a voice mangling (must OFFER the match as a question and never quote the location note
back). Suite 49 → 51.

### What W0 and W1 must know

1. **`covered` is the flag onboarding flips.** It reads true only where a local tier exists today —
   six areas, not the twelve in scope. Marking an area covered before its rows exist would tell
   families we serve it. W1's Phase A flips Ottawa's rows as it fills `service_area` and the
   regional-body columns.
2. **`service_area` stays EMPTY on a spine row** and the validator now enforces it. That is a
   deviation from the block as written (which called the column "unused" for uncovered rows) —
   populating it would have created phantom areas in `area_groups()` and put un-onboarded areas
   into the core enumeration.
3. **Ajax is four characters.** `MIN_BARE_ALIAS_CHARS` will drop bare "ajax" even once Durham is
   covered, leaving 126,666 people reachable only as "Town of Ajax". The heuristic exists for
   township names that are ordinary words (King, Tiny, Tay, Essa) and is right for those; Ajax needs
   a declared exemption when W1 onboards Durham. **Do not change the constant** — that would
   re-admit those four bare tokens as a side effect and is a routing change needing its own gate.
4. **The ambiguous-ask branch is implemented but unexercised by a real token** — `excluded_ambiguous`
   is empty, and stays empty across all 12 in-scope areas. In practice the ask fires from a fuzzy
   tie, which the fixtures do cover. W1's first genuine collision is its first live test.
5. **A PLAN ASSUMPTION WAS REFUTED, and it is the most important thing S1 produced.** Decision 4
   assumed dropping a subdivision name is safe because the model would then ask. **Measured, it
   does not ask — it guesses from training knowledge.** Test 51 named TransHelp with no Peel slice
   attached. Fixed at the GROUNDING layer (prompt v0.9.4: both enumerations lead with `program`,
   plus a fifth pre-send scan), **not** by re-admitting names — the failure is identical for names
   that were never aliases and for all 380 uncovered municipalities, so the alias list cannot bound
   it. ⚠ **The fix is measured on ONE scenario.** W0 should treat "does the grounding scan hold
   across covered and uncovered areas?" as an open question, not a settled one.
6. **The relief valve's stopping rule is mechanical now** — `check_reachability()` in
   `build_locale_matcher.py` fails the build if any covered municipality is unreachable, or is
   reachable only by a qualified form without a declared reason. Today: {King, Tiny, Tay, Essa}.
   **It will trip on Ajax in W1** — that is a decision W1 must make, not a bug.
7. **Two test-51 assertions are deliberately RED** (a regex under-match, and one that now
   contradicts prompt v0.9.4). Pay them down in a session that is not grading itself — E0b's
   precedent. Same author wrote the prompt and the assertion; a reviewer should check the
   goalposts did not move.
8. **Gate spend ran 13% over** ($14.66 vs $10–13) — the overrun was discovery, not estimation
   error. **The plan's ~$10/wave figure assumes a wave finds nothing real.** S1 found one thing
   and it cost $5.60 to fix and re-gate.
9. **The projected fixture gained two columns** (`upper_tier`, `former_municipalities_mmah`) and its
   former-name derivation was fixed in four ways — the 2001 Hamilton amalgamation resolved to
   nothing, renamed survivors dead-ended, containment was tested one way only, and dissolved
   regions were being emitted as place names. 26 names were being dropped on the floor.


*Paste from here. Routing + ONE deliberate prompt edit (the ask cases); no new benefit rows. Gate-relevant — step 8 is a paid stop point.*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` in FULL** — especially the **2026-08-14 locked
decisions**, which changed the scope from 47 areas to 12 and split "geography" into Job 1 and Job 2.

You're picking up **Antonio**. Job: make the system always able to tell where a family is — or ask them a
question they can actually answer. **This is Job 1 only. Do not touch Job 2** (DSO/Passport/home-care/CTC
catchments stay per-area, done during onboarding).

**Why this runs first:** E0d measured that a blind re-derivation of Halton's neighbourhood aliases recovered
**11 of 28**. The fix is not a better prompt — it is to stop treating place names as research. Under decision
4 the whole class of name that failed (subdivisions) is dropped, and what remains is a published MMAH fact.

1. **Extend `data/geography_crosswalk.csv` to every Ontario municipality**, each with a **`covered`** flag
   (true for the 12 in-scope areas' municipalities, false otherwise). Names, `designation`, `municipality_type`
   and `upper_tier` come from the committed MMAH snapshot — **never typed by hand, never from the MCCSS page**
   (E0b measured MCCSS's municipality lists stale in 13 of 47 entries). `service_area` is required for covered
   municipalities only; leave it empty and unused for uncovered ones.
2. **Former municipality names, by the decision-4 rule**: include a name only if the place was its own
   incorporated municipality before amalgamation. Source from the MMAH historical record. **Prune the 233
   live aliases to the same rule** — Tyandaga, Glen Abbey, Headon Forest, Brant Hills, Beaty, Coates,
   Willmott, Falgarwood and their kind come out. **Relief valve for names the rule drops but families say**
   (Malton-class — a large community that was never its own municipality): the no-match signal (step 6) makes
   these measurable in the turn log; a small curated exception list with the same reasoned-entry discipline
   as `AMBIGUOUS_TOKEN_RESOLUTIONS` may re-admit a name on measured frequency — never on argument. Empty at
   ship; E2's demand review reads the log.
3. **Keep core flat.** Crosswalk ROWS render into slices, not core; core carries only a one-line municipality
   enumeration (`alpha_context_core.txt`, the `geography_crosswalk (…)` line). **Filter that line to covered
   areas only**, so adding several hundred uncovered municipalities costs zero core tokens.
   **Acceptance test, same as E0c's: `sh scripts/regenerate_artifacts.sh`, then diff `alpha_context_core.txt`
   and every slice — byte-identical apart from exactly TWO deliberate changes: the alias pruning (this step)
   and the ask-behaviour prompt edit (step 6). If anything else moved, stop and understand why before
   continuing.**
4. **Rebuild the matcher and read the exclusion diff.** Disposition every newly-ambiguous token per the E0b
   policy.

   **⚠ `york` → `york` (York Region). OWNER DECISION 2026-08-14. Write this entry first; it is the single
   largest live recall loss in the system today.** Today `york` is dropped as ambiguous between `toronto`
   and `york`, so **1,187,917 people cannot type their own region's name and reach their own data.**

   The reasoning, as `AMBIGUOUS_TOKEN_RESOLUTIONS` requires — a statement about which family is more likely
   to have typed the word, never a move to quiet a validator:
   - **York Region is a current place name for 1.17M people.** The City of York has not existed since the
     1998 amalgamation; it is a historical name for a part of Toronto with roughly an eighth the population.
   - **A Toronto resident in the former City of York does not lose reachability.** They write "Toronto",
     their neighbourhood name, or "Weston"/"Mount Dennis" — all of which still resolve to `toronto`.
   - Under decision 4 the token would in any case be reviewed as a former municipality of Toronto, and it is
     the one former-municipality name that collides with a live area's *current* name. It is the exception
     the resolution map exists for.

   Entry to write:
   ```python
   "york": ("york", "York Region 1,173,334 is a CURRENT place name; the City of York was "
                    "amalgamated into Toronto in 1998 and its residents write 'Toronto' or "
                    "their neighbourhood. Owner decision 2026-08-14."),
   ```
   **This is a routing change and it is gate-relevant** — a family writing "York" starts getting the York
   slice where they previously got core only. Include it in step 8's gate and hand-read any scenario whose
   text contains the bare word.
5. **Add the served-beats-unserved rule.** A token claimed by one covered area and one uncovered area
   resolves to the covered one. Drop only when two COVERED areas collide. Rationale: the uncovered area has
   no slice to lose, so dropping protects nothing and costs a served family everything.
6. **Plumb the ask.** `web/lib/locale.ts` currently returns an empty array on no match and the model is told
   nothing — a dropped token is indistinguishable from no location mentioned. Pass a signal into the turn for
   the two cases (**no area matched** · **token ambiguous between these areas**). `locale_matcher.json`
   already carries `excluded_ambiguous` with the claiming areas; the serving code simply never reads it.
   Then implement decision 7's three cases in the prompt. **Answer first, ask second — never gate the first
   answer on location.** **Placement rule (cascade invariant): the no-match/ambiguous signal is per-request
   content and rides in the MESSAGE STREAM, after the shared blocks — never in or ahead of the cached
   core/slice prefix.** One per-request byte ahead of a breakpoint turns a shared cache entry per-user.
7. **Fuzzy matching for voice.** Speech-to-text mangles proper nouns — "Tyandaga" arrives as "Ty and Daga".
   Voice is a first-class MVP requirement. Add phonetic/fuzzy matching over the token set. Municipality names
   are the easy case and are now most of the set, which is a second reason decision 4 helps.
   **False-attach guard: fuzzy PROPOSES, it never attaches.** A fuzzy hit above threshold routes to the
   ambiguous ask ("did you mean Milton?"), or attaches only when exactly one candidate clears a conservative
   threshold AND no other candidate is close — a false attach serves a family the wrong region's data, which
   is strictly worse than asking. Ship with negative fixtures (near-miss names that must NOT attach) in
   `scripts/locale_fixtures.json`, both matcher implementations.
8. **Golden gate (STOP POINT).** Routing changes can change which slice attaches, so this is gate-relevant
   even though no served byte moves. Run the standing suite subset per §4A; the attribution protocol applies.
   Estimate first and get owner go-ahead.

**Close-out:** measured before/after token counts and the exclusion diff · the `york` resolution recorded ·
this plan updated · **do NOT update the runbook yet** (decision 8 — it happens after W0/W1 land).

---

## SESSION W0 — Retro the six covered areas ⏸ **PART 1 DONE + SHIPPED; PART 2 NOT STARTED (2026-08-17)** *(Part 2 since COMPLETED — see the ✅ record below)*

**Halton is COMPLETE and LIVE. The five research retros have NOT been run** — the owner stopped
them so a measured grounding failure could be fixed first. W0 is therefore half-closed on purpose,
and the second half is a clean paste of the block kept below.

### What shipped (three deploys)

| | |
|---|---|
| `d8a4e5c` | Step 0 — S1's two red assertions paid down; 4 grounding canaries (53–56); the 16-probe test that keeps them honest |
| `2444039` | The symmetry audit stops taking `disposition=row` on trust |
| `668dcf7` `e1be78d` | The Halton batch — 46 rows + 3 Halton scenarios |
| `8a69029` `e510392` | E0d's pool recovered; runbook v1.12 |
| `91ceb8e` | The province-wide funder register |
| `6f7d3bc` `9b6291c` | The 12 recovered rows; slice budget raised; dossier §11 |
| `0afd840` | **Halton gate PASSED — 0 regressions, 3 improvements. Shipped.** |
| `10fce86` … `1e207a9` | The grounding arc: location-note clause · the measurement · the re-admission · the cue gate · **gate PASSED, 0 sustained regressions, 4 improvements. Shipped.** |

**Halton: 25 local rows → 83.** Grid: 9 unbacked cells → 1 honest `phone-pending` (HARP).
**Gate spend — CORRECTED 2026-08-18 from the banked token stamps: ≈ $19–20** against a $20–30 forecast
(≈ $3.50 the Halton narrow gate, 14 scenarios × 2 arms · ≈ $1.95 the n=10 leak-measurement runs ·
≈ $13.70 the re-admission full gate including the #37/#60 extras — Sonnet-5 intro pricing; dashboard is
authoritative). The originally recorded "$14.66 + $11.50 ≈ $26" transposed S1's gate total into the
first term and inverted the split — the Halton gate was the CHEAP one.

### The five findings W1 and W2 inherit

1. **⚠ A COMPLETED AREA IS ~3× AN INCOMPLETE ONE.** Halton went 19,127 → 54,216 tokens for
   25 → 83 rows — 2.8× the tokens at a LOWER per-row cost (765 → 652). The 45K/50K slice band was
   set in E0 when the deepest slice was 29,193 and **no area had been built to the bar**; it made
   a finished area unshippable. Raised to **60K warn / 80K fail**, plus a new **served-prefix**
   budget (core + that area's slice, warn 320K / fail 350K) because nothing had ever checked the
   sum a family is actually served. Declared a REASONED raise: what it protects is whether the
   model can still USE a slice that size, and only a gate answers that. Halton's gate is the
   first evidence and it was clean.
2. **⚠ VERIFICATION IS NOT A FORMALITY — it refuted about a quarter of a curated backlog.** The
   block said Halton was "a shipping job, nothing new needs finding". True of the finding, false
   of the facts. Eight claims would have shipped as errors, including **Project Lifesaver**
   (verified ABSENT across four independent checks — it would have sent wandering-risk families
   to a dead programme) and **Rolling Horse's Buddy Bike** (same pattern). Two prior sweeps'
   corrections were themselves wrong: E0d's critic said COAST "is not an emergency service" — that
   disclaimer belongs to the Mobile Team; the phone line IS answered 24/7. **Budget verification
   as work, not as a checkbox, and expect ~25% of any backlog to move.**
3. **⚠ COMMIT THE POOL, NOT THE SCORECARD.** E0d published "102 adjudicated-shippable finds" and
   committed its scorecard but not its 247 candidates or the four judges' verdicts. W0 could
   itemise ~65 and reported the rest lost. They were recovered ONLY because that session's
   scratchpad survived on an uncleaned machine. Now committed at `notes/e0d_pool/`; runbook v1.12
   makes it a Definition-of-Done item. **A measurement you cannot re-derive is a number, not
   evidence.** Also: a REAL-AND-SHIPPABLE adjudication is not a shipping decision — the judges'
   own column reads `no-judged-from-description`, and of the 23 uncovered finds only 14 were worth
   building and only 12 survived verification.
4. **⚠ AN ASSERTION THAT GOES QUIET LOOKS EXACTLY LIKE ONE THAT PASSES.** A splice while editing
   scenario 51 silently deleted assertions 53–59 — four canaries and three Halton scenarios. They
   graded HUMAN-ONLY and the first diff read clean on them *because* they were empty. Caught only
   by a probe file that happened to reference them. **Recommend a harness guard before W1: assert
   that every scenario carrying a `must_include` still produces a machine verdict.**
5. **⚠ FOUR TIMES NOW, an assertion has graded PHRASING when it meant BEHAVIOUR** (#38 in E0/E0b,
   #51 in S1, then #55 and #46 in W0 — the last two mine). The mitigation that works is the paired
   negative probe, not a looser pattern: every widening in W0 is paired with a hand-written answer
   that must still fail. `scripts/test_grounding_assertion_negatives.py`, 16 probes, runs inside
   `regenerate_artifacts.sh`.

### The grounding arc — what was actually wrong, and it was not the model

W0 measured the leak S1 flagged as an open question. **Prompt v0.9.4 was never the fix S1 believed
it was**: on test 51's own scenario, measured at n=10, the model named a Peel local programme in
**4 of 10** samples. The mechanism was legible — the leak tracked whether a prohibition reached
that turn — and the first two fixes attacked the symptom:

- the fuzzy/ambiguous **location notes named a place and never forbade naming its programmes**
  (fixed, measured 4/6 → 2/12 on test 52);
- the remaining case had **no note at all**.

**The owner rejected the framing and was right.** Identifying where someone lives is not a hard
problem: reference the name against a list; no conflict means we know; a conflict means we ask.
The actual bug was that **S1's prune deleted 187 names on a rule about 1970s municipal
incorporation**, and then we told the model the place and hid the data. `Bramalea → Brampton →
peel` had been sitting in a committed fixture the whole time, and "Wichurch Stoufville" scored
0.857 against Whitchurch-Stouffville with the runner-up at 0.40 — certain to any human — while a
0.92 absolute bar refused to attach.

**LOCKED DECISION 4 (2026-08-14) IS REVERSED (owner, 2026-08-17).** Measured price of the
reversal: of 184 unique tokens, **178 resolve to exactly one area**; two clash and route to the
ask; three are ordinary words; one was already reachable. New `everyday_names` column, kept
separate from `former_municipalities` because collapsing them is what deleted Bramalea. The attach
rule is now **the GAP, not the score** — an absolute threshold cannot express "no conflict".

**And the second correction matters as much as the first.** My first pass DELETED the 17 names
that are ordinary words (Maple, Rugby, Scott, Sharon…). The owner rejected that on sight: a person
does not say "maple" about a place by accident. The real bug was older and wider — `tokensInText`
scanned the whole string with **no positional check at all**, while S1's `PLACE_CUES` had existed
for the fuzzy path since day one. Risky bare names are now **cue-gated, not dropped**: "I live in
Maple" reaches York, "we tapped the maple trees" reaches nothing. 38 names recovered, including
the uncovered-township names S1 had dropped for the same wrong reason.

**The re-admission gate bundled THREE changes — a DECLARED EXCEPTION to one-change-per-arm, ruled
legitimate on review (2026-08-18), and NOT precedent.** The treatment carried the re-admission, the
cue gate, and the location-note clause together (the review brief under-reported it as two). Why it
was accepted: each change had its own independent measurement before the gate (the clause 4/6 →
2/12 on test 52; the re-admission's 178/184 token resolution), and the changes genuinely interact —
the clause fires only when no slice attaches, and the re-admission changes when slices attach, so
separate arms would each have graded against a moving baseline. Zero sustained regressions meant
attribution was never invoked; the cost landed on the improvements side (the 4 improvements are
unattributable), which is acceptable. Had a regression sustained, localizing it would have taken up
to three re-gates — which is why this stays an exception, not a softening of the rule.

### What is left, honestly

- **The five research retros (Toronto · Hamilton · Peel · York · Simcoe) are NOT started.** The
  block below is unchanged and pastes clean. The circuit breaker on Toronto still applies.
- **Scenario 60 is RED on its first sample** — "The Beaches puts you in Toronto" then names
  Wheel-Trans. Its preferred remedy is the same lever as the re-admission (add the name), which
  means the residual shrinks as the list grows — and a true grounding canary needs an exemplar
  **data cannot fix**. **RESOLVED on review (2026-08-18): the permanent exemplar is an
  OUT-OF-PROVINCE real city** (Vancouver/HandyDART, Montreal/Transport adapté class) — the model
  has real training knowledge to leak (an invented town tests nothing; the leak's mechanism IS
  training knowledge), no data lever can ever fix it because multi-province is locked out of
  scope, and it cannot invert at onboarding the way an Ontario name can. Its desired shape differs
  from 60's — state that we serve Ontario, answer federal content, no ask-which-city — pin that as
  its own scenario in Part 2 step 0. Keep 60 as the shrinking-residual measurement of real inputs.
- **Scenario 54 fails in both arms** on the performative-honest tic. Known F8 residual.
- ~~**14 recovered Halton candidates are verified and unbuilt** (dossier §11b), deferred to the
  second deploy.~~ **WRONG — corrected 2026-08-18 (W0 Part 2) against `data/`.** `6f7d3bc`
  shipped them the same session the note was written: **12 became rows** (all 12 verified
  present in the Halton slice today) and **2 were stopped by verification** — Rolling Horse's
  Buddy Bike as an absence, T.I.M.E. to the phone ledger. Nothing is outstanding. The note was
  written from §11b, which had been superseded hours earlier by the budget raise; §11b now says
  so. **A stale "what is left" line is how a session does the same work twice** — Part 2 caught
  it only by checking the data before starting.
- **Test 37's char cap decided** at 16 samples: retired to human review with a 6000 runaway guard.
- **The live grounding probe on a real conversation was not run.** It belongs with the second
  deploy.

---

## SESSION W0 PART 2 — ⏸ **TORONTO SHIPPED + LIVE; HAMILTON · PEEL · YORK · SIMCOE NOT STARTED (2026-08-18)** *(superseded — the ✅ RETROS COMPLETE record below, 2026-08-20, is the terminal state)*

**The Toronto CORRECTIONS pass is complete and deployed. The Toronto ROW BUILD is not, and the
other four areas were never started.** Work stopped on the account's monthly agent spend limit,
not on a finding and not on the circuit breaker — which never came close to tripping.

**Gate PASSED and pushed** (`de831ed`, `b8e0c5b..de831ed`): 0 regressions, 0 improvements,
15 scenarios, **$3.34**. Vercel deploys from `main`, so this is live.

**The sequencing deviation is RATIFIED as a standing rule (owner, on review, 2026-08-19): a
CORRECTIONS pass — verified edits to EXISTING rows that fix live wrongness, core byte-identical,
narrow-gated — may ship ahead of an area's row build.** The bound: this licenses correction
passes only; row builds still ship as area-complete batches.

**Also settled on that review, from the repo:** the brief's §7.3 concern that no grounding canary
rode this gate is REFUTED — canaries **54** (Hamilton/Sudbury) and **56** (Toronto/Kingston)
attach the affected slices by design and were in both arms. No canary-per-gate rule is needed:
the matcher-computed scenario set automatically carries every canary that attaches an affected
area, and the core-only canaries (53, 55, 60, 61) serve prefixes a slice-only change cannot
alter, so forcing them onto narrow gates would measure nothing.

### What shipped to `main` — and is now LIVE
| | |
|---|---|
| `f01f2cd` | Step 0 addition — scenario **61**, the PERMANENT out-of-province canary (Vancouver), 4 paired negative probes + a satisfiability answer; plus Part 1's finding-4 guard made real: **every scenario must now produce a machine verdict** |
| `46bc77a` | A stale "what is left" corrected — the 14 Halton candidates were already shipped by `6f7d3bc` |
| `9717b93` | **Toronto corrections — 7 verified row edits (5 programs + 2 resources; the commit message's "five" undercounts — corrected 2026-08-19 from the rendered-slice diff), core byte-identical (narrow gate)** |
| `1253d9b` `71e8258` `ba700f4` | The Toronto sweep's raw pool — **1.8 MB, uncurated: 731 extract records + a 198-row register + hunt records** (runbook v1.12 DoD) |
| `70d1a31` | `notes/dossiers/toronto.md`, 5 phone-ledger lines, `notes/w0p2_runbook_items.md` |
| `8647001` | A correction of my own report — the register was on disk under another name, not lost |
| `3a26277` | Two cluster-blocking scope questions answered **from `data/diagnoses.csv`**, not by judgment |
| `28589a2` | Toronto's `home_accessibility_repair` dispositioned as a verified absence — **symmetry audit 10 flags → 9, and Toronto now reads "(nothing to disposition)"** |
| `de831ed` | **THE GATE — passed, and the hand read caught a bug the machine could not** |

### The gate, and what the hand read bought
Arms were `sharded` vs `sharded`, differing only by ARTIFACT (core byte-identical), both
`--thinking disabled` verified from the config stamped inside each results file. **The scenario
set was computed, not guessed**: the production matcher was run over every scenario and the 15
that actually attach `toronto` or `hamilton` were taken. Test 27 fails in BOTH arms (pre-existing).
Program-mention diffs read as diagnostic, never as a gate.

**The hand read earned its keep twice.** It confirmed the fix reached the ANSWER and not just the
row — the control answer quoted "21% off the monthly pass", the treatment answer dropped that
figure and explained fare capping. And it **caught the executor's own wording bug**: the row said
the monthly pass "ENDED on August 31, 2026", so the model told a family *in August* that a pass
which still exists had ended — correct on September 1, wrong for the 13 days before it. Rewritten
to "runs until August 31, 2026 and is not being renewed" (true in both windows) and re-gated on the
7 affected scenarios: still 0 regressions. **A row can be factually right and still be wrong on the
day someone reads it.**

### MEASURED: the retro cost, and the circuit breaker did not trip
**~800 tool calls for a full Toronto retro = ~29% of E0c's full-area 2,715**, against the plan's
**ASSUMED 40–50%**. The estimate was pessimistic, not optimistic — the first real measurement of
retro scope comes in UNDER it.
**⚠ Read with its caveat:** partly a BOUND, not an efficiency. Four finders hit the WebSearch
200-call ceiling and named work they never reached; a gap-filler on a fresh budget recovered most
of it. The load-bearing evidence that the sweep was complete on breadth is the **critic's
convergence verdict (0 evidence-complete new shippable rows against a ≤2 bar)**, not the count.

**Settled, which E0d could not:** the **WebSearch 200 ceiling is per AGENT-TREE, not session-wide.**
An agent shares its budget with its own sub-agents; a freshly-launched agent gets a fresh one. A
finder spawning two sub-agents is splitting one budget three ways.

### What W1, W2 and the next W0 session inherit
1. **⏰ RESOLVED — the Fair Pass deadline is MET.** (Corrected 2026-08-19 on review: this item was
   written before the gate ran and briefly contradicted the record's own header.) The fix gated
   and deployed 2026-08-18, ahead of the 2026-08-31 change. What outlives it is item 2's worked
   example.
2. **Our own row predicted it and nothing acted on the prediction** — its notes read "Sept 2026 TTC
   fare-capping change" while the served prose kept describing the pass. **E2 should treat this as
   the worked example for scheduled refresh triggers: a note in a field nobody serves is not a plan.**
3. **A correction can be a correction to the WORLD, not to us.** Three of Toronto's flagged
   corrections did not apply — our rows were already right — and applying them blind would have
   damaged them. Part 1's finding 2 (expect ~25% of a backlog to be refuted) has a mirror image.
4. **The critic reversed a finder twice**, and both reversals matter cross-area:
   **(a)** the ODSP-ES dispute is settled — the MCCSS directives are scoped *"only for First Nations
   sites"*, so **Halton's row stands and must not be re-opened**; the precise encoding is deferred
   because `prog_odsp_employment` is provincial and renders into CORE, which would convert a narrow
   gate into a full one. **(b)** a "these 2018 figures are stale" warning was INVERTED — the figures
   are current because OW rates are frozen; **expect confirmation, not correction.**
5. **Four categories have ZERO coverage across every file**: Indigenous-specific services, the
   francophone axis, EarlyON specialized developmental streams, and the fee-for-service agency
   layer. **A sweep can converge on breadth and still be systematically blind.** W1/W2 must assign
   these explicitly rather than trusting a dry-pass count.
6. **Give ONE agent a browser during the sweep.** No finder had one; ~19 items were deferred as
   "JS-only". The critic's browser pass showed one was a **deleted** article and another a
   **mislabelled** id. A "needs browser" claim must distinguish "renders elsewhere" from "gone".
7. **`notes/w0p2_runbook_items.md`** holds 11 measured method findings for ONE versioned runbook
   edit (the tense rule added on review 2026-08-19) — including that **v1.11's "CIOC caps at 145" is stated too generally** (Toronto's index is
   not CIOC at all; its cap is 500), and that **OR-matched keyword enumeration under-recalls
   invisibly**.

## DECIDED (owner, 2026-08-20): RETRIEVAL SHIPS BEFORE W1

Three measured reasons: the tier-2 shelf (~193 verified items) exists because the 80K slice
ceiling binds and W1 would deepen that backlog mid-wave; three live slices sit at 82-84% of
their fail line; the cost-to-serve plan already sequenced recall-first retrieval next.
Retrieval-first converts the shelf into shipped value from work already paid for. W1
(Ottawa · Durham · Waterloo · London · Niagara) follows retrieval.

## SESSION R1 — ✅ DONE (2026-08-20) — SHIPPED + LIVE + WIRE-VERIFIED

**Gate PASSED, pushed `84fc5c8..e5072e7`, deploy verified from the wire.** Post-deploy probe: a
Barrie family behind on rent → `areas=simcoe`, `cr=0 cw=354,040` against a local measurement of
354,047 (core 236,197 + simcoe 117,850) — **7 tokens apart**, cold by its own row, ratio 1.33
(thinking-off). The answer surfaced the **County of Simcoe Housing Retention Program** — one of
this session's five sibling-analogue finds — with the $1,500/$3,500 rolling-24-month cap and the
phone-only intake, and bridged *"Barrie's social services are delivered by the County"*, which is
the `covered`-flag flip working live.

**What shipped:** 218 tier-2 rows + 1 interaction + 14 edits across hamilton/peel/york/simcoe ·
the declared budget raise (slice 90K/120K, prefix 360K/400K) · Barrie and Orillia `covered=true` ·
5 sibling-analogue gap rows incl. the York accessible-parking roll-up · two live-wrongness
crosswalk corrections · the Autism Ontario served-field fix. **Layer 1: 337 → 508 programs,
192 → 244 local resources.** Symmetry audit down to ONE honest phone-pending (Halton HARP) —
`peel/oh_athome_branch`, the last deliberately-open cell, is CLOSED.

**Review brief for a frontier read before W1: `notes/r1_review_brief.md`** — carries the four
questions R1 wants challenged (reversing the owner's retrieval decision · whether "inherit the
full-arm result transitively" is safe now that the arm expires · whether a cross-surface
consistency check is needed · the assertion-probe rule), plus where R1 was wrong.

**✅ THAT REVIEW RAN AND IS CLOSED (2026-08-21; this plan's same-day edits are its output).** Every
brief claim checked against the repo held, including both self-reported errors. Verdicts: **(1)** the
reversal was RIGHT and the 27%/cost-negative measurement sound — but the raise-and-gate move is
one-time-only, so **the budgets are now FIXED** (see What W1 inherits); **(2)** transitive
inheritance is safe for W1 with per-new-area proactivity canaries, and its expiry condition is now
written into the W1 block (architecture change or model swap voids it); **(3)** yes — a
cross-surface consistency check ships as W1 step 0 (validator extension over structured surfaces
only); **(4)** yes — new/edited assertions ship same-commit with paired probes, `must_not` probes
must include a correct refusal, harness-enforced (W1 step 7). The review also fixed five stale
plan lines the R1 record contradicted (the replanning protocol's trigger constants now point at
`validate_data.py` instead of restating numbers) and corrected "two ambers" to four.

**Gate record: `notes/gate_runs/r1_GATE_RECORD.md`. Spend ≈$36** (≈$8–9 of it an execution error:
gate arms were run concurrently and 15 calls timed out — **run gate arms sequentially**).

### The three questions R1 answered

1. **Retrieval was measured and NOT built** — 27% of served bytes, and it costs MORE per turn
   ($0.088 vs $0.061) because the second pass re-reads the cached prefix. `retrieval_design.md` §11.
2. **The budgets are safe at this magnitude** — +16.7% context, 218 more rows, zero sustained
   regressions. The measurement the 2026-08-17 raise never had.
3. **Sharding preserves recall against the whole corpus** — core+slice at 354K reproduces the full
   737K arm; proactivity canary #3 surfaced *more* sharded than full. ⚠ **This was the LAST
   runnable full arm** (§11.5) — standing evidence W1 inherits, not a one-batch result.

### What W1 inherits
- **Budgets: slice 90K/120K, prefix 360K/400K — and they are now FIXED (review verdict,
  2026-08-21).** The 737K full arm that validated this raise expires at W1, so no future raise can be
  validated the same way. The next time a budget binds, the answer is a tier-3 shelf or a genuinely
  new ground-truth method — never raise-and-gate; the gate that made THIS raise legitimate can no
  longer be run. **FOUR slices sit amber, not two** (validator estimate: hamilton 117,362 · simcoe
  118,594 · york 103,810 · peel 91,288 — all past the 90K warn); by exact count Hamilton's headroom
  is ~6K and Simcoe's ~2K. A further Hamilton or Simcoe depth pass needs a tier-3 shelf, not a
  budget conversation.
- **W1's gate CANNOT have a full arm** — compact is 737,032 and reaches ~1.06M after five areas.
- ✅ **Paydown DONE (2026-08-20), and it was worse than the gate showed: instances SEVEN through
  TEN.** #41's `offers to go wider` (rebuilt, 24/24 on the bank) and **#71's FOUR broken items** —
  its whole assertion set was authored in w0p2c and evidently never probed against a correct
  answer, which is the real lesson. Three of the four are the inverting kind: a `must_not` matching
  the words inside a correct **refusal or denial**. One fired on the model correctly refusing an
  unpublished figure *exactly as its row instructs*; another had an optional subject so it matched
  inside "you DON'T need to prove low income". #71 banked 1/5 → 3/5 and still bites on a real
  failure. Probes 27 → 29. **Fixed against banked runs only — unexercised until W1's gate.**
  Standing memory: [[assertion-phrasing-vs-behaviour]] (ten instances; the dominant eval debt).
- **The sibling-analogue instrument** (`scripts/audit_sibling_analogues.py`) is built and its own
  blind spot is fixed; run it per area during W1.
- **~46 phone calls queued**, six time-critical: `notes/phone_call_list_2026-08-20.md`.
- **Two execution lessons, both R1's own:** run gate arms SEQUENTIALLY (concurrent arms cost
  ≈$8–9 in timed-out calls and forced cold rewrites), and **a subagent's output file appearing
  is not the subagent finishing** — wait for the completion notification, or you apply an
  intermediate script (R1 did, and landed a dangling foreign key the validator caught).

---

*Original in-flight header follows.*

## SESSION R1 — the block as pasted. **ITS STEP 1 WAS ANSWERED THE OTHER WAY.**

**Owner decision, taken 2026-08-20 on R1's own measurement: per-query retrieval is NOT built.**
The block below is kept verbatim as the brief that was pasted; this header records what happened to
it. Canonical: `notes/r1_retrieval_decision_brief.md` · `notes/retrieval_design.md` §11.

R1 measured the build before starting it, as step 1 instructs ("decide it against the measured
constraint, not by preference"), and three numbers changed the answer:

1. **The upside is 27% of the served prefix, and it COSTS more per turn** — $0.088 vs $0.061.
   Anything surviving [[proactivity-is-the-product]] must keep the whole INDEX in context, so only
   operational DEPTH can move behind a fetch; measured, an index-only slice is 0.59–0.67× the full
   one and the deferrable core block is 25%. And the second model pass re-reads the cached prefix,
   which is a bigger read than everything the split removed. [[retrieval-cache-interaction]],
   re-measured at today's sizes.
2. **What forced the shelf was a constant we chose.** The 80K/350K budgets were W0's declared
   REASONED raise on one measurement, carrying their own caveat that only a gate could test them.
   None ever had.
3. **The gate R1 must run anyway IS that test.** The full-context arm serves **576,019 real tokens**
   as designated ground-truth recall — 63% larger than the worst prefix the whole shelf could
   produce, with five other areas' rows as distractors on top.

**So R1 does step 4 first and step 1 never**: the budget raise ships as the declared change
(slice 90K/120K, prefix 360K/400K, reasoning in `scripts/validate_data.py`), the ~193-item shelf
ships behind it, and **one three-arm gate** answers all three live questions at once —
control (today, 303K) · treatment (shelf, ~354K) · full (everything, ~640K on the batch's own data).
If the treatment degrades against either arm, the budgets come back down and per-query retrieval
inside a slice is due, with a number behind it instead of an assumption.

**Step 1's other item is DONE and both premises of its deferral were wrong.** Barrie and Orillia are
`covered=true`. It is **not a core edit** — `alpha_context_core.txt` is byte-identical, because the
separated-cities tail already named both cities in the local-tier prose and the COVERAGE INDEX — so
it is slice-only, narrow-gate class. And it implies no coverage we lack: the slice already attached,
27 programmes and 21 local resources already reached those families, and eight rows exist for those
two cities alone. What `covered=false` withheld was the Job-2 mapping every other municipality has.
Reasoning and first-party catchment quotes: `scripts/r1_flip_barrie_orillia_covered.py`.

**Step 5 is done and away from any gate.** #11's assertion was broken in both directions and failed
16 of 19 banked samples — rebuilt, 19/19 now, with three paired negatives. #41's cap was examined at
21 banked samples and **deliberately left at 3200**, with the decision bar fixed in advance in the
file (this also corrects the w0p2c record: the char cap has never fired in a control arm). F8 tic
rates measured across every full banked run: **28/678 = 4.1%**, control 4.5% vs treatment 3.8% —
indistinguishable, so a tic hit is never evidence about the change under test, and the rate has not
drifted since the Sonnet swap. The sibling-analogue pass has an instrument
(`scripts/audit_sibling_analogues.py`) and a first diff.

---

*The block as pasted, kept verbatim below.*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` in FULL**, then `notes/retrieval_design.md`
(§10 = the shipped sharding record and the measured cache cascade), `notes/next_session_efficiency_and_ops.md`
(the cost-to-serve handoff), and `notes/w0p2b_session_state.md` (the W0 close-out anchor).
Memories `retrieval-cache-interaction`, `retrieval-sharding-decision`, `proactivity-is-the-product`,
`golden-suite-variance-floor` and `model-and-runtime-config` are binding (the last carries the
wire assertion and the warm-turn-`cache_write`-is-normal note you will need when reading Neon
rows during the swap).

You're picking up **Antonio**. W0 is COMPLETE: all six covered areas retro'd and LIVE
(three wire-verified deploys, 2026-08-18 → 2026-08-20). The per-area convergence labels are
honest and non-uniform — Hamilton converged at the bar, Peel and Simcoe accepted by coordinator
ruling with declared residue, York swept-not-converged — read them in the W0 Part 2 record; "at
the bar" is NOT the claim. **DECIDED (owner 2026-08-20): retrieval ships BEFORE W1** — the
tier-2 shelves are the forcing function and the first beneficiary.

1. **Build recall-first retrieval** per the cost-to-serve plan: structured filter +
   join-traversal over Layer 1, serving the STABLE CACHED CORE plus a small per-query tail.
   THE CENTRAL CONSTRAINT IS THE CACHE (memory `retrieval-cache-interaction`): a
   per-query-varying prefix breaks the 0.1× cache read and can cost MORE than cached full
   slices — variable content rides AFTER the cache breakpoints (message stream), never inside
   or ahead of them. The retrieval approach is genuinely open (deterministic filter vs
   join-traversal vs hybrid); decide it against the measured constraint, not by preference.
   **While touching the crosswalk-serving path, decide the Barrie/Orillia `covered`-flag
   question — it was DEFERRED TO THIS SESSION (owner, 2026-08-20, roadmap): flipping the flags
   is a core edit + full gate and implies complete local coverage; decide it here or re-defer
   with a reason, but do not let it fall between sessions.**
2. **The gate that guards it: full-vs-retrieval golden diff** on the standing 70-scenario
   suite, holding the model constant (the sequencing rule). "Full" = the full-context arm,
   which is ground-truth recall (`notes/next_session_efficiency_and_ops.md`) — and it is
   SUFFICIENT alone: sharding already measured its recall intact vs full, so retrieval
   matching full transitively clears today's production; do not spend a third arm diffing
   against sharded. THE BAR THAT MUST SURVIVE IS PROACTIVITY — surfacing the unasked is the
   product; retrieval that fetches only what was asked kills it. Any recall regression on the
   diff is a design failure, not a tuning knob. **This diff is "the next full gate" that two
   watch items are waiting on: sample #52 at n≥5 per arm (w0p2b banked control 2/6 vs
   treatment 5/6, directional-unproven; it then dissolved on the w0p2c resample — carry both
   numbers) and log the F8 tic rates (#15/#48 class).**
   Paid runs = estimate + owner approval, per standing rule.
3. **First cargo: the tier-2 shelves** — `notes/w0p2_pool/{hamilton,peel,york,simcoe}/tier2_shelf.md`,
   ~193 items with per-item spec pointers, **most (not all) verified to the six-test bar on
   2026-08-20**: York's shelf is explicitly classed — §A BUDGET (verified, ready), §B EVIDENCE
   (one named test fails each), §C UNVERIFIED ("shelved as UNVERIFIED, not as
   verified-and-deferred — do not promote without doing the work"). RE-VERIFY CURRENCY before
   authoring (the shelves' own instruction). **Freeze register/cand ids before the build, or
   cite by name** (Peel §15d: ids re-pointed mid-critique and dangled every citation).
   Shipping the Peel OH atHome provider row closes the last deliberately-open grid cell
   (peel/oh_athome_branch — left flagged in the symmetry audit on purpose). Author behind
   retrieval, gate, ship.
4. **Budgets stay until the diff proves otherwise.** The 80K slice / 350K prefix ceilings are
   only obsolete AFTER full-vs-retrieval shows equal-or-better recall + proactivity at lower
   served bytes. Do not raise or ignore them on the promise of retrieval. **And when the diff
   IS green, retiring/raising them is its own declared change, shipped in the same arm that
   swaps serving to retrieval** — otherwise a green diff plus untouched validators hard-fails
   the shelf build, and "budgets stay" must not be read as "budgets stay forever".
5. Riding along, away from any gate: the assertion paydown queue (#11 federal-portability
   regexes; #41's cap → the #37 human-review treatment; tic rates → F8), and the owner-approved
   **sibling-analogue wave pass** (data-diff each area against all others' carried categories +
   targeted verification — three measured misses earned it).

Stop points: paid golden runs (estimate + go-ahead) · production push · genuine judgment
calls. Close-out: this plan updated, `retrieval_design.md` extended with the built design,
memory updated. **W1 unblocks when the diff is green.**

## SESSION W0 PART 2 — ✅ RETROS COMPLETE; TORONTO DEPLOYED + WIRE-VERIFIED (2026-08-20)

**The second deploy is LIVE and proven from the wire.** Gate PASSED (0 sustained regressions,
7 improvements, ~$14-16 incl. attribution sampling; record `notes/gate_runs/w0p2b_GATE_RECORD.md`).
Push `be64d20..1f7936c` + CI fix `c18ee94` (a concurrent agent commit had swept gate-control
artifact bytes into history — regenerated output verified byte-identical to the gated versions;
runbook item 44). **Post-deploy grounding probe PASSED**: a Kingston family got the full
federal/provincial layer first, zero local names (not even the school board's), the coverage
limit stated plainly, 211+DSO handover; **the Neon row shows the new core to the token
(cw=235,687 cold vs local 235,689)** — deploy verified by observation, not deploy logs.
Toronto: **37 → 58+26 local rows over two batches** (the V2 providers batch: Direct Funding CORE,
RMHC provincial, 24 resources incl. the two respite doors, Karis re-scoped across 6 areas).

**ALL FOUR RESEARCH RETROS ARE COMPLETE**, each with an honest convergence label:

| area | label | register | tool calls (vs 2,715) |
|---|---|---|---:|
| Hamilton | **CONVERGED at the ≤2 bar** (both named axes swept first; dossier notes a timing caveat — the critic ran against a non-frozen pool) | 284 (141 SHIP) | ~800 = 29% per the dossier's own table (~880 was an interim self-report), a genuine efficiency — zero search exhaustion |
| Peel | **ACCEPTED BY COORDINATOR RULING** (breaker grounds; 3 finds declared residue) | 288 (142 SHIP) + late axis-3 file | ~2,150 = 79% incl. two critic loops |
| York | **SWEPT, NOT CONVERGED — label honest** (3 critics, misses systematic-but-nameable; axes then swept) | 353+ (96 SHIP + 29 registry-currency NV) | ~1,660 = 61% — the overrun IS the critic loop (~600 calls, 36% of the run) and is where the value came; never search-bounded |
| Simcoe | **ACCEPTED BY RULING on the trend** (5→3→3 finds; axis checklist at ceiling) | 348 (158 SHIP) | ~1,430 = 53%, concurrency-bounded |

**The retro-cost question is answered with a RANGE, not a number: 29-79% of a full area,
where the spread is bought coverage, not waste** — the cheap end is bounds (search/concurrency
ceilings), the expensive end is critic loops the amended bar required. The 40-50% planning
figure sits inside the range; **the circuit breaker (2,400 calls) never tripped in any area.**

**The wave's structural finding: the critic's category axes behave as a SHARED ACCUMULATING
CHECKLIST across areas, not a per-area gate.** Toronto's four blind axes → Hamilton's epilepsy
+ meals → York's SEAC/attendant/camps-geography → Simcoe's service-dogs + military-family —
each area inherited all prior axes and exported new ones. W1/W2 inherit the full standing list
(runbook v1.14, Phase B2). Second structural finding: **~45 measured method items banked**
(`notes/w0p2b_runbook_items.md`, consolidated as runbook v1.14), headed by: a correction must
quote both sides · timestamp the diff (4 same-day instances) · a 200 is verified by its body ·
registries are never currency evidence · the 37% keyword-blindness measurement.

### THE THIRD DEPLOY — SHIPPED + LIVE + WIRE-VERIFIED (2026-08-20) — W0 TERMINAL

**The four-area tier-1 BUILD is done, gated and live.** 178 rows + 7 interactions + ~79 verified
edits across Hamilton/Peel/York/Simcoe, plus the **Healthy Smiles × CDCP core fix** (`f137cd7` —
our row denied CDCP eligibility during Healthy Smiles; wrong in the harmful direction; both sides
quoted; the owner chose 'full' so it rode this gate). **Gate w0p2c PASSED: 0 sustained regressions,
5 improvements, 70×2 arms + 25 attribution samples, ≈$15.1**
(`notes/gate_runs/w0p2c_GATE_RECORD.md`). Wire-verified from the Neon row: Barrie probe
cw=301,321 cold vs local 301,328 (core 236,038 + simcoe 65,290). Scenarios 64–71 live (suite = 70).

**Verification movement MEASURED FOUR TIMES: 32–64% of a curated SHIP pile, not ~25%** (Hamilton
43% · Peel 32%, truer 48% · York 52% · Simcoe 64%). The ~25% planning constant is refuted upward —
later blocks inherit the measured range.

**A STRUCTURAL TRIGGER fired mid-build and was handled as a fork:** the full verified batch
projected hamilton 112K / simcoe 117K / york 87K slices (all over the 80K fail) and a 352K simcoe
prefix. **Owner chose fork A (2026-08-20): tier-1 ships inside budgets; ~193 verified items commit
as tier-2 shelves** (`notes/w0p2_pool/*/tier2_shelf.md`) — the forcing function for the DECIDED
retrieval-before-W1 block below. Full trigger record: `notes/w0p2b_session_state.md` §STRUCTURAL
TRIGGER. *Process note (review, 2026-08-20): the replanning protocol prescribes a committed replan
brief + a frontier replan; the session-state § served as the brief and the executor wrote the R1
block, which the independent frontier review then validated. Acceptable here; not a precedent for
skipping the brief.*

**Core-tier candidates dispositioned:** CDCP fix RODE (above) · CRA/RBA METC, Epilepsy Ontario
provincial and One Stop Talk HELD — unverified this wave · **Barrie/Orillia `covered` flags
DEFERRED (owner, 2026-08-20) to the retrieval-era crosswalk work — R1 carries the wake-up.**
Matthews House and the emergency_services_registry standing cell are parked in
`notes/w0p2b_session_state.md` OWNER FLAGS and the roadmap.

**Symmetry-audit terminal state — deliberately NOT green, and recorded rather than claimed:**
1 honest `phone-pending` (Halton HARP, standing) + **1 open cell held open ON PURPOSE
(peel/oh_athome_branch — the row is on the Peel tier-2 shelf; R1 closes it)**. A third flag
(hamilton/cmsm_social_services_office) was a disposition-coding defect — a `row` disposition with
no row_ids for a cell where no standalone row was authored on purpose — recoded `not-applicable`
2026-08-20. The instrument's two measured blind spots (k=4, keyword false positives) are an
owner-approved roadmap item, not open work here.

### superseded: What is left in Part 2 — UPDATED 2026-08-19 (the resume session)
- ✅ **The Toronto ROW BUILD is COMMITTED (`291dae1`), not yet gated.** 37 → 58 local rows
  (13 slice programs + SMILE core + 7 resources + 9 depth edits), Toronto's grid written
  1/28 → 28/28, scenarios 62–63, dossier §8. Verified to the six-test bar 2026-08-19 by two
  verifier agents + live re-checks; verification moved facts again (the governing quote was
  not on the page; the AC item was two programmes; Snoezelen closed a year ago). **The batch
  contains CORE edits (ODSP-ES encoding `1498e4e` + the SMILE row) → FULL gate.**
- ✅ **Runbook v1.13** (`43df5d4`) — the 11 method items, one versioned edit. The four areas'
  inventories regenerated mechanically from `data/` (same commit).
- ⏸ **Hamilton and Peel are HALF-SWEPT; York and Simcoe not started — STOPPED BY THE MONTHLY
  SPEND LIMIT (2026-08-19, ~11:00).** Hamilton modalities 01–04 and Peel 01–04 (+ two browser
  passes each, orchestrator corrections files, phone-ledger lines) are committed under
  `notes/w0p2_pool/hamilton/` and `peel/`. Still to run per area: 05 news · 06 snowball ·
  extracts for 02 (stubs only) · gap-fill · the Fable critic (≤2 bar + category-coverage
  check) · register CSV · dossier. The four blind-spot categories were assigned in the
  orchestrator briefs and must survive the resume.
- ⏸ **The Toronto V2 providers cluster** (ARCH, CILT/Direct Funding, Bob Rumball, the DSO-list
  triage, the respite agencies, SickKids/CAMH guides) — verifier cut off mid-run; partial file
  committed (`verify_toronto_V2.md`). Ships in a follow-on batch, not half-verified.
- ⏳ **The gate (STOP POINT — waiting on the owner):** FULL gate, treatment = `291dae1` build
  vs control = shipping build, 63 scenarios × 2 arms, `--thinking disabled` both. **Estimate
  $12–18** (the re-admission full gate cost ≈$13.70 on a 61-scenario suite; a fix re-gate is
  an expected outcome, not an overrun). Hand read MUST include every scenario surfacing a
  dated fact (Fair Pass, cooling window, medical-transportation cap, HB fund cycle) per the
  v1.13 tense rule.
- **The post-deploy live grounding probe** still belongs with the deploy that follows the gate.

---

## SESSION W0 — the block, for the five research retros ✅ RETIRED 2026-08-20 (W0 IS COMPLETE)

***DO NOT PASTE THIS. All four remaining retros ran and shipped (see the ✅ RETROS COMPLETE
record above). Kept for provenance only. The next session to paste is SESSION R1.***

~~*Paste from the ⚠ line below through the final "Close-out" line of this block.*~~

> **⚠ THIS IS PART 2 OF W0, RESUMED (blockquote updated 2026-08-19 on review). SKIP STEP 0 AND
> THE HALTON SECTION below — both are DONE and SHIPPED. ALSO DONE (2026-08-18), do not re-run any
> of it: the TORONTO SWEEP (converged; pool + dossier committed), the Toronto CORRECTIONS deploy
> (gated $3.34, live), and the out-of-province canary (scenario 61 + paired probes + the
> machine-verdict guard).** Also already done and NOT to be repeated: the symmetry-audit fix, the
> province-wide funder register, and runbook v1.11/v1.12.
> **What remains:** (1) the TORONTO ROW BUILD — start from `notes/dossiers/toronto.md` §5 and
> `notes/w0p2_pool/` (166 SHIP candidates; 508 records lack eligibility prose; expect verification
> to move ~25% of any backlog); (2) the four research retros (Hamilton · Peel · York · Simcoe —
> their area briefs are written, see the dossier/pool); (3) the second deploy + the post-deploy
> live grounding probe; (4) the ONE versioned runbook edit from `notes/w0p2_runbook_items.md`
> (11 items). **In every remaining area: assign the four blind-spot categories explicitly
> (Indigenous-specific · francophone · EarlyON specialized streams · fee-for-service agencies) and
> give ONE finder a browser.**
> **⚠ CORRECTED 2026-08-19 against the repo: the four areas' per-area briefs/inventories were NOT
> committed** — the review brief's "written and ready to paste" is unbacked; only the SHARED
> area-generic finder brief (`notes/w0p2_pool/00_finder_brief.md`) and Toronto's inventory
> survive. **Regenerate each area's already-carried inventory mechanically from `data/`** the way
> `00_inventory_at_sweep.md` was built (it is derivable in minutes) — do not hunt for files that
> do not exist. This is Part 1 finding 3 ("commit the pool") in miniature: work product left in a
> stopped session's context is gone.
> Inherit from Part 1: the raised slice budget (60K warn / 80K fail, plus the served-prefix
> budget), the 16-probe grounding-assertion test, and the five findings in the Part 1 DONE record.
> Inherit from the Toronto retro: retro cost MEASURED at ~29% of a full area — **a FLOOR, not an
> estimate** (four finders hit the per-agent-tree WebSearch ceiling), so the circuit breaker
> stays: measure each area against the 40–50% planning figure and PAUSE if one runs >2×.

**FIRST ACTION: read `notes/ontario_expansion_plan.md` in FULL**, then **`notes/e0d_results.md`** (the
measured per-modality precision that scopes this session) and **`notes/dossiers/halton.md` §7** (Halton's
backlog). Prereq: **S1 shipped.**

You're picking up **Antonio**. Job: bring the six already-covered areas up to the bar, **because that is
where every current user actually is.** A gap here is a live failure moment happening now; a gap in an
un-onboarded area serves nobody yet.

**STEP 0 — get the ruler clean and the canaries in place (test-side, no paid run), BEFORE any gate here:**
1. **Pay down S1's two deliberately-red assertions** against the BANKED S1 samples (never against a run this
   session is gating): widen "asks for the city or town" to grade the BEHAVIOUR (a confirm-style ask —
   "Can you confirm you're in Brampton?" — passes; it is better than an open ask); rewrite "doesn't guess
   Brampton or Peel" to the post-v0.9.4 design — **no local PROGRAM named on an unattached prefix, and a
   question before local specifics; stating the probable geography as a question is the design, not a
   guess.** Probe every widened assertion against a hand-written answer that does NOT do the behaviour and
   must still fail (naming TransHelp is the load-bearing negative).
2. **Add 3–4 grounding-canary scenarios** — the v0.9.4 fix is measured on ONE scenario (its own dev
   scenario); these make it a standing multi-shape measurement that rides this session's gates and every
   later one: (a) an uncovered municipality that was never an alias; (b) a covered-area conversation that
   MENTIONS an uncovered place ("my sister's in Sudbury") — slice attached, invention risk rides along;
   (c) a non-transit program type (recreation subsidy / rent bank). **Use never-in-scope areas (Kingston,
   Sudbury, Thunder Bay) — NOT W1 areas, which would invert at onboarding exactly as #50 did.** Load-bearing
   negative in each: naming any local program the prefix does not hold.

**Halton is a SHIPPING job, not a research job.** It has been swept three times (June build, E0c blind
re-run, E0d). `notes/e0d_results.md` and `notes/dossiers/halton.md` §7 hold **~105 adjudicated-shippable
finds** against **19 live local rows**. Nothing new needs finding. Verify each to the six-test bar and write
the rows. **HARP and the ActiVan fare are phone-first** — 311, not another search. Carry the corrections:
Burlington rec fee assistance widened to LICO+25% with two-year approvals; Milton access+ fare resolved
($4.25 cash, SPLIT covers 100%); care-A-van free to all riders since 2025-05-01; Halton Hills ActiVan forms
now cover all disability types; United Way Halton & Hamilton dissolved 2026-04-01. **Do not hedge rows for
labour disruption** — owner ruling, dossier §7c-bis.

**Toronto, Hamilton, Peel, York and Simcoe are a RESEARCH job.** None has had a sweep at E0c depth. Per area:
- **Run the six modalities E0d measured as actually producing shippable rows:** municipal sites (100%
  precision, 18/18 — never thin this one), 211/community index (65%, the biggest single contributor),
  the region's own site (54%), provincial-programme → local delivery agent (52%), local news + council
  reports (50%), agency snowball (32% precision but the second-highest volume, and it reaches artefacts
  nothing else does — filter its output rather than trusting it).
- **Skip funding aggregators** — 4 shippable out of 33. The province-wide funder register is **BUILT**
  (`notes/provincial_funder_register.md`, Part 1, 2026-08-17) — reuse it, don't rebuild it. The local-funder
  sweep stays only where a local chapter is genuinely area-specific.
- **Adversarial critic on Fable.** Not done until a fresh critic surfaces **≤2 shippable finds** AND its
  hunt record names any category axis with zero finder coverage — such an axis is swept first (amended
  2026-08-19; Toronto's four blind axes are the worked example).
- **Two tooling bugs found by E0d's critic, both silent-failure — runbook v1.11, apply them here:** a CIOC
  keyword search **caps at 145 records** with no marker (split the query until each slice is under the cap;
  a capped search is not an enumeration), and **every web search must append "Ontario"** or it collapses onto
  the UK namesake and poisons the news/what-ended sweep specifically.

**Order and shipping — Halton FIRST, as its own deploy.** Halton's ~105 finds are verified-adjudicated,
slice-only, narrow-gate, and serve real families TODAY — the argument that activated W0. Gate and ship the
Halton batch (STOP POINTS: estimate + go-ahead, then push) BEFORE starting the five research retros; do not
hold shipped value hostage to unfinished research. (Halton's shipping does not technically depend on S1 —
covered-area matching already works — so if S1 stalls, Halton still ships.) The five research areas then
gate and ship as a second batched deploy.

**Circuit breaker on the unmeasured retro cost:** the 40–50%-of-an-area estimate is ASSUMED. After the FIRST
research retro (Toronto), compare measured cost against it; if it is running >2× the assumption, PAUSE and
report to the owner with the measured number before starting the remaining four — do not discover a 5×
overrun at area five.

**Per wave:**
- **Fix the symmetry audit before trusting it.** It reads green for Halton today while HARP appears in
  `data/programs.csv` **zero times**, because a *finding* was recorded where a *shipped row* belongs. Make
  `scripts/audit_coverage_symmetry.py` verify that a `disposition=row` cell points at a row that exists in
  `data/`. Then re-run it across all six areas and resolve every flag.
- Grid 100% dispositioned, every phone-only fact to `notes/phone_ledger.md`, `low` confidence does not ship.
- **Gate (STOP POINT)** — estimate and get go-ahead. **Ship (STOP POINT)** — the second deploy (the five
  research areas; Halton already shipped first, above). **Post-deploy, one live grounding probe:** a real
  conversation asking about an uncovered area — the answer must name no local program and follow the
  answer-first-ask-second shape; read the Neon row.

**Close-out:** dossier per area · measured cost per retro area (this is the first real measurement of retro
scope; the plan's 40–50% estimate is ASSUMED) · this plan updated.

---

## SESSION W1 — Ottawa · Durham · Waterloo · London · Niagara

### ⏳ W1 IN FLIGHT (2026-08-21) — three corrections to THIS BLOCK, recorded now rather than at close-out

*Written while the wave is running, because a correction held in a session's context is a
correction that can be lost. The DONE record replaces this section at close-out.*

1. **"Carry the deferred ODSP-ES core encoding on this wave's full gate" is STALE — it already
   shipped.** Checked against `data/` and the artifacts rather than against the note: commit
   **`1498e4e`** ("ODSP-ES delivery encoding applied … CORE edit"). `prog_odsp_employment`
   carries it in both `administering_body` and `plain_language_summary`, `last_verified_date`
   2026-08-18, and the phrase appears **twice** in the live `alpha_context_core.txt`. W1 did
   not redo it. This is W0's own *"a stale 'what is left' line is how a session does the same
   work twice"*, happening again and caught the same way — by checking the data before starting.
2. **"W1 has several" area-name aliases is wrong; the manifest lists ONE.** `Middlesex` →
   `london`. Ottawa, Durham, Waterloo and Niagara are all `—`. Carried as a single declared
   entry in `build_locale_matcher.AREA_NAME_ALIASES`. (W2's Windsor adds `Essex`.)
3. **R1's Burlington record quotes FSAs at the Ontario Health atHome router, and the router
   does not accept them.** A bare FSA returns **HTTP 404 with a zero-length body** — which
   reads exactly like a dead endpoint. It needs a full six-character code, it is
   **suffix-sensitive** (a made-up suffix on a real FSA can return a confident WRONG answer),
   and **its own table has errors** (two Brock towns misroute; Durham triangulated it rather
   than accepting it). Full record: `notes/w1_runbook_items.md` items 1 and 16.

**Step 0 found one real defect on its first run** and it is fixed (`268670f`): Adjala-Tosorontio,
Bradford West Gwillimbury and New Tecumseth named a home-care region that **no body served** —
three Simcoe towns with no branch to call at all.

**⚠ The budget number W2 and E2 need: exact counts, not the validator's estimate.** After the
south-Simcoe fix and Phase A: core 236,197 → **237,647 est.** · **simcoe 118,436 exact, 1,564
tokens of real headroom** — the wave's binding constraint, and Durham shares
`loc_dso_central_east` with it. **Peel's standing amber is an ESTIMATOR ARTIFACT**: exact 86,063,
below the 90K warn the validator flags it against. Compact **737,120**, confirming that this
wave's gate cannot have a full arm.


*Paste from here. Nothing to edit — the parameters are already filled.*

**⚠ UPDATED 2026-08-14. Two changes from the block as originally written:**
1. **The Toronto retro pass moved to W0** and is no longer part of W1. So did E0c's Halton gap batch.
2. **Finder-model decision:** run **the first area (Ottawa) with Sonnet-5 finders**, Opus orchestrator,
   Fable critic. E0d measured this configuration at **25/25 known-row recovery and 2.83× adjudicated
   shippable yield at 0.57× the tool calls** — but on one sample, so the wave gate is the second sample.
   **Judge the model question WITHIN-WAVE, not against the universal acceptance bar** — the ≤2-critic-finds
   threshold is every area's acceptance loop regardless of model (E0c's *frontier* critic found 7), so
   "Ottawa's critic found >2" alone damns nothing. At close-out, compare Ottawa's dossier against the four
   Opus areas on: adjudicated-shippable yield per tool call, first-pass critic-find count, and passes to
   convergence. Ottawa materially worse on two of three → the remaining question is settled for Opus and
   Windsor runs Opus finders; comparable or better → Windsor runs the cheap config. Ottawa still clears the
   same acceptance bar as everyone (extra passes if needed) either way — the model verdict comes from the
   comparison, never from whether extra passes were needed. Do not spend a separate experiment on this; with
   5 new areas instead of 41 the savings shrank about eightfold.

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** Stop points: (1) the paid wave gate (estimate ~$10; get go-ahead);
(2) the production push (one batched deploy for the whole wave); (3) a judgment fork — including any
recall/proactivity regression the attribution protocol sustains, and any cross-area interaction candidate
that resists the allowlist decision. **Ground truth is the repo + project memory, not this prompt** — ground
in `notes/ontario_wave_manifest.md` (this wave's rows), `landscape_onboarding_runbook.md` **v1.14** §4/§4A
(the method — follow it, don't reinvent it; v1.11 added the two silent-failure fixes from E0d's critic,
v1.12 added W0's two Definition-of-Done items — commit the candidate pool, and a `row` disposition must name
a real row — and v1.14 folded in the resume wave's 44 measured method findings, including the standing
category-axis checklist Phase B2 inherits),
**`notes/dossiers/halton.md`** and **`notes/e0d_results.md`** (the measured modality calibration — read both
before briefing a single finder agent), and the wave tracker's prior rows.
Prereqs: **S1, W0 AND R1 shipped** (retrieval before W1 — owner decision 2026-08-20; W1 unblocks when
R1's gate is green). **⚠ R1 did NOT build retrieval — read the R1 header before planning this wave.**
It measured the build, the owner took the other branch, and what shipped instead was a declared budget
raise (slice 90K/120K, prefix 360K/400K) plus the ~193-item tier-2 shelf. Two things follow for W1:
**(a) the slice budgets you measure against are the raised ones**, and R1's gate is the evidence they
are safe — if it came back amber, the numbers moved and this line is stale, so read
`scripts/validate_data.py` rather than this sentence; **(b) YOUR GATE CANNOT HAVE A FULL ARM.**
Measured 2026-08-20: the compact artifact served **737,032 tokens at R1's gate** (arm C — the last
runnable full arm; §11.5's "577K today" was the pre-shelf number) and lands at **~1,060,000 after this
wave's five areas — past Sonnet's 1M window** (`notes/retrieval_design.md` §11.5). The control is
`--context-mode wave` with the areas under test, as step 13 already says. Do not reach for a full arm
and discover the ceiling by paying for it.
**What you inherit from that expired arm, precisely (review, 2026-08-21): R1's full-vs-sharded result
covers the serving ARCHITECTURE, not future content.** It holds across content changes gated
wave-mode — each clean wave gate extends the chain — and is **VOIDED by any change to the serving
architecture itself** (classification rules, breakpoint structure, prompt-assembly order) **or a model
swap**. Either voiding event forces the weaker fallback, a per-scenario assembled full arm,
acknowledged as weaker (it cannot show a slice's *absence* costs nothing). Do not build the fallback
before something voids the inheritance. Inherit from W0: the FIXED symmetry audit (row-exists check), the
measured per-area retro costs, the standing category-axis checklist (runbook v1.14 Phase B2), and the
national/provincial funder register it built — reuse it, don't rebuild it. **Budget verification as work:
W0 Part 2 measured 32–64% of a curated SHIP pile moving under verification (four areas; the old ~25%
planning constant is refuted upward).**

You're picking up **Antonio**. Job: onboard **Ottawa, Durham, Waterloo, London and Niagara** end-to-end to
the six-test bar, gate, ship. **The bar is the world's best understanding of these areas' disability benefits
landscape — comprehensiveness is proven by receipts, not asserted.**
*(The Toronto retro and the Halton gap batch moved to W0 on 2026-08-14 — do not run them here.)*

**W1-specific hazards, already known — do not rediscover them:**
- **London is the first area where `service_area` earns its keep.** The City of London is single-tier and is
  also the Service System Manager for **Middlesex County's** lower-tier municipalities. They are ONE service
  area holding municipalities of two different tiers. E0c's `area_groups()` handles it; write the column
  correctly and read the rendered lead-in, which will describe London as a two-tier area.
- **Carry the area-name aliases.** A Strathroy family writes **"Middlesex"**, never "London". The manifest
  gives the `area-name aliases to carry` line per area; W1 has several.
- **Collisions: W1 breaks nothing** (measured, E0b + re-measured E0c). Confirm from the exclusion-list diff
  anyway — that is the check, not the prediction.
- **Carry the deferred ODSP-ES core encoding on this wave's full gate.** W0 Part 2 settled the dispute (the
  MCCSS ODSP-ES directives are scoped *"only for First Nations sites"*; everyone else routes to Employment
  Ontario — Halton's row stands) but deferred the edit because `prog_odsp_employment` renders into CORE,
  which would have turned Toronto's narrow gate full. W1's gate is full anyway — encode it here, so it stops
  living only in a review brief.
- **Ottawa and Durham are large single/two-tier areas with their own transit and recreation tiers;
  Niagara has 12 lower-tier municipalities.** Budget the per-municipality symmetry work accordingly — E0c
  showed the four-town recreation/tax/snow layer diverges *within* a region in ways no regional page states.

**Step 0 (pre-wave, LOCAL — review verdict 2026-08-21): extend `scripts/validate_data.py` with a
cross-surface consistency check.** Join every machine-readable surface asserting the same
(municipality, service-system) fact — crosswalk region columns · resource `serves_municipalities`
joins · machine-readable grid dispositions — and fail on disagreement. R1's Burlington/HNHB wrong
value survived because two surfaces inside one system disagreed and nothing joined them; the right
answer had been sitting in `coverage_grid_dispositions.csv` since 2026-08-12. Structured surfaces
only — do not parse prose notes. Store-only unless it surfaces a served-field contradiction (those
fixes gate per §4A). Run it BEFORE the research fan-out, so five new areas' rows are authored against
a self-consistent base.

**Per area (fan out the research — parallel agents per the runbook; verification is never diluted):**
1. **Geography first (Phase A):** crosswalk rows with correct `municipality_type`, **`designation`** and
   **`service_area`** (both required, both checked against the MMAH snapshot — the validator quotes the
   official value at you); CMSM sourced per-municipality from the official list, never inferred from the
   region name; separated-city handling per Phase A step 5; the manifest's area-name aliases; then regenerate
   the matcher and **read the exclusion-list diff**, dispositioning every newly-ambiguous token per the E0b
   policy (`AMBIGUOUS_TOKEN_RESOLUTIONS`, one reasoned entry, or drop).
2. **Multi-modal finder passes, each modality blind to the others — run the SIX modalities E0d measured as
   producing shippable rows** (same set as W0): municipal sites (18/18 — never thin this one) · 211/community
   index · the region's own site · provincial programme → local delivery agent · local news + council/staff
   reports · agency snowball (high volume, 32% precision — filter its output, don't trust it as rows).
   **PLUS the four categories W0 measured at ZERO coverage across every Toronto finder file — Indigenous-
   specific services, the francophone axis, EarlyON specialized developmental streams, and the
   fee-for-service agency layer — assigned as explicit sweeps, never left to the dry-pass count. Give ONE
   finder a browser** (W0: ~19 "JS-only" deferrals included a deleted page and a mislabelled id).
   **Skip funding aggregators** (4 shippable of 33, measured) — reuse W0's province-wide funder register; run
   a local-funder sweep only where a chapter is genuinely area-specific.
   **Continue until two consecutive passes across the set surface zero new candidates** — record the
   convergence curve. E0c's Halton run needed more than three passes and still had holes; plan for four.
3. **Adversarial critic pass:** a FRESH agent on the **frontier model (`model: fable` via the Agent tool)**,
   different search angles, scored solely on holes found, **and asked for structural criticisms as well as
   rows** — E0c's critic found that one municipality sits on the neighbouring region's side of every health
   boundary, which changed how every Burlington row had to be written. **Acceptance threshold: an area is not
   done until a critic pass surfaces ≤2 shippable finds AND its hunt record enumerates the category axes with
   zero finder coverage — any such axis gets an assigned sweep and a fresh critic before the area counts
   done** (amended 2026-08-19: Toronto converged on breadth with four axes never swept — convergence on the
   modalities run is not completeness). More finds means disposition them, run another finder
   pass, and re-run a FRESH critic. (Recovery-style bars are retired: E0c measured them saturated.)
4. **Verification to the six-test bar** per candidate. **A fetch-only "not found" is NOT a verified absence**
   — it must survive a browser check, and the disposition names the method. Use the Phase B step 0 toolkit
   (`r.jina.ai` with the inner scheme kept as `https`; CIOC `results.asp?STerms=`). **Apply the
   silent-failure rules: identify the directory PLATFORM first, then establish ITS record cap empirically —
   a round number repeating across unrelated queries (Halton's CIOC: 145; Toronto's non-CIOC portal: 500 —
   v1.11's "145" is instance-specific, per `notes/w0p2_runbook_items.md` §1); a capped search is not an
   enumeration; and every web search appends "Ontario" or it collapses onto UK namesakes.**
   **Budget the WebSearch allowance — the 200-call cap is per AGENT-TREE (W0 measured: sub-agents drain
   their parent finder's budget, so fan-out is not free search capacity), it bound six of thirteen agents in
   E0c and four Toronto finders in W0, and this wave has five areas. "Ran out of search" is a mandatory
   hunt-record line — a truncated sweep must not read as a converged one.**
   Thin-where-real allowed; every phone-only fact → `notes/phone_ledger.md`. `low` confidence = does not ship.
5. **Depth:** the deep-dive rubric on each shipped programme, or an explicit thin-flag — never silently shallow.
6. **The grid:** every template cell dispositioned — a row, or a **verified absence with source and date**.
   Municipal-tier cells need a disposition **per lower-tier municipality**. No blank cells.
7. **Golden scenarios (≥2 per area, `area` slug set, at least one local must-include) + locale fixtures.**
   **At least one scenario per NEW area must be a proactivity canary** — a family that does not ask for
   the local program the answer should surface. The expired full arm used to certify proactivity
   globally; it is now measured per new area, where the corpus is newest (review verdict, 2026-08-21).
   **And every NEW or EDITED assertion ships in the same commit with a paired probe that must fail;
   every `must_not`'s probe set must include a correct refusal/denial text** (three of the ten measured
   assertion defects were the inverting kind — [[assertion-phrasing-vs-behaviour]]). Enforce in the
   harness alongside the machine-verdict guard, not as a norm; retroactive coverage of the legacy
   suite is NOT required — the paydown has its own schedule.
8. **Interactions:** local gateway/auto-qualify/reuse edges; any cross-area candidate goes through the
   allowlist decision consciously.

**Per wave:**
9. *(Removed 2026-08-14 — the Halton gap batch ships in W0.)*
10. *(Removed 2026-08-14 — the Toronto retro runs in W0.)*
11. **Symmetry audit** across this wave + all covered areas; every flag resolved. **Use the fixed audit** —
    W0 changes it to verify that a `disposition=row` cell points at a row that actually exists in `data/`.
12. **Regenerate + measure:** `sh scripts/regenerate_artifacts.sh`; validators green; **report core tokens,
    the deepest slice AND the deepest served prefix (core + slice)** vs the absolute budgets (core warn
    280K/fail 300K; slice warn 90K/fail 120K; served prefix warn 360K/fail 400K — raised in R1 as the
    declared, gated change; `scripts/validate_data.py` is canonical if these numbers ever disagree) in
    the tracker row. **Expect four standing ambers from the covered areas** (hamilton · simcoe · york ·
    peel are past the 90K warn already) — those are known; the flag to raise is a NEW area warning, or
    any fail. A budget warn = flag to the owner at the gate
    stop point; a fail = stop.
13. **Gate (STOP POINT):** control = `--context-mode wave` with `--wave-areas` **re-derived at run time: the
    five new areas + every covered area whose scenarios run in the §4A subset** (the old hardcoded list
    included `toronto` for the retro that moved to W0 — do not copy it; `diff_golden_arms.py` hard-fails on a
    control thinner than the treatment, but derive the list right rather than paying a run to find out);
    treatment = the wave build. Both arms `--thinking disabled`, verified from the stamped results config.
    New areas' scenarios + the standing suite subset per §4A. Attribution protocol strictly: resample before
    believing any regression, and any regression surviving the first resample gets its attribution read done
    by a frontier-model (Fable) subagent; canaries #3/#7/#28 hand-read. *(Test #37's 3500-char cap is
    SETTLED — W0 decided it at 16 samples: retired to human review with a 6000-char runaway guard. Do not
    re-litigate it here.)* **Additionally hand-read the local-recall and proactivity scenarios of the
    LARGEST slice this wave ships (Niagara-class)** — the 60K/80K band is a reasoned raise validated only at
    Halton's 54K, and a gate that is clean overall can hide degradation concentrated in the fattest slice.
    Zero sustained content regressions to ship.
14. **Ship (STOP POINT):** one batched deploy (five new slices + the core rewrite).
    Post-deploy: one real conversation in a NEW wave area — locale lands, slice attaches, the Neon row shows
    the exact core+slice sum; `npm run verify:turns` clean.
15. **Close-out:** dossiers committed per area (`notes/dossiers/<slug>.md`); phone ledger updated; tracker row
    filled in `notes/ontario_wave_manifest.md`; **update this plan with anything W2 must inherit — especially
    a measured per-area cost in wall-clock and agent count (E2's capacity model is built from it) and the
    within-wave Ottawa-vs-Opus comparison that settles W2's finder model** (the W2 block is already written;
    update it, don't create it).

---

## SESSION W2 — Windsor ✅ DONE (2026-09-15 built · 2026-10-01 SHIPPED + LIVE + WIRE-VERIFIED)

**The onboarding arc is complete. 12 of 12 areas · 10,818,649 people · 76.1% of Ontario, measured.**

| | |
|---|---|
| **Shipped** | 170 verified rows (81 programmes + 93 local bodies as rendered, incl. cross-area duplicates); 23 carried rows edited; grid 30/30; no X2/X3 asymmetries; scenarios 83–86 + 10 locale fixtures |
| **Verification** | 202 verdicts across 6 batches — **72% moved, completion:rejection 15.1:1, ZERO refuted as non-existent.** Fourth independent confirmation of *verification is editing* |
| **Convergence** | by ORGANISATION 148 → 44 → 4 (passes 2 and 3 ran **search-free**) |
| **Gate** | **THREE** gates, all SHIP BAR MET, 0 sustained regressions — **$59.46 measured** against a $41–58 estimate. One control could not hold eleven areas (1,339,835), so it split windsor / six W0 / five W1. **This gate was also the gate for W1's ungated cap lift and close-out rows**, as planned |
| **Sizes** | core **240,953** · windsor slice **153,749** (deepest of twelve; 1,251 under the fail line) · served prefix **394,719** (5.3K under 400,000) |
| **Wire** | live Kingsville turn wrote **394,695** against 394,702 predicted — **7 tokens.** Deploy `antonio-apik7o9l3`, commits `646deb8` → `29ad36a` |
| **Records** | `notes/dossiers/windsor.md` · `notes/w2_gate_record.md` · `notes/w2_session_state.md` · `notes/w2_runbook_items.md` (→ runbook **v1.16**) · `notes/w2_structural_addenda.md` |

**The owner decision this wave turned on.** The merge landed the prefix at 417,366 against a 400,000
line. Owner ruling: **hold the out-of-population rows, keep the disability-relevant ones** — 34 held
(16 programmes, 18 local), banked in `notes/w2_pool/authoring/windsor_HELD_relevance_*.csv`. My first
list of 44 was wrong and the owner caught it by asking how many were disability-specific; reading the
row text, 1 was. **The method consequence is in runbook v1.16: the population-scope check belongs in
verification, per row, not in a budget conversation at merge time.**

**The three findings a future session should not have to rediscover** (full set: `notes/w2_runbook_items.md`):
1. **The WebSearch ceiling is SESSION-WIDE, not per-agent** — nine finders shared 200 calls and burned
   them in 15 minutes; everything after pass 1 ran search-free and still converged.
2. **A critic aimed at the LOOP found more than a critic aimed at the rows** — 177 correction blocks
   across 72 rows had never reached the register, so verifiers read pre-correction text.
3. **Onboarding an area invalidates every probe that used it as uncovered** — scenario 23 still tested
   London as uncovered three weeks after London shipped, passing both arms while testing nothing.

**Two items flagged and deliberately NOT applied** (they are E2's, not W2's): the
`prog_soahac_windsor_jordans_principle` sibling row (a `local_on` programme must resolve to one slice,
so the two-municipality version was reverted to a note); `prog_rsa_enhanced_specialized_services`
carried London-only. Also open: the `loc_tvcc` × Windsor-Essex phone-ledger line, and the
`loc_jmcc` "Matchett/Matchette" spelling.

---

## SESSION W2 — the block as pasted (superseded by the ✅ record above)

*Paste from here. Nothing to edit.*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` in FULL** — especially the 2026-08-14 locked decisions.
Prereqs: S1, W0, W1 all shipped.

You're picking up **Antonio**. Job: onboard **Windsor** end-to-end to the six-test bar, gate, ship. This is
the **last area in scope** — it completes the 12 and takes coverage to **76.1% of Ontario**.

**Why Windsor and why last:** at 422,860 people it is the largest area outside W1 and worth roughly three
times any other remaining area (+3.0 percentage points for one area, against ~1.2 for the next-best). It is
last only because W1's block was already written and scoped, and widening it added risk for no speed.

**Windsor-specific hazards:**
- **Windsor is a separated city that is the Service System Manager for Essex County's municipalities** — the
  same shape as London/Middlesex, which W1 will have just worked through. Write `service_area` from the
  column, never infer it from the region name; `area_groups()` handles municipalities of different tiers in
  one area.
- **Carry the area-name aliases** — an Amherstburg or Leamington family writes "Essex", never "Windsor".
- **Collisions: measured, Windsor breaks nothing.** Confirm from the exclusion diff anyway.

**What W2 inherits from W1 (written 2026-09-14 at W1's close-out; the runbook is v1.15 and carries all of
it — this list is what supersedes the template text below, not a second method):**
1. **⛔ 211 is not a modality.** The template's step 2 lists "211 Ontario"; the owner stopped it 2026-08-21.
   Replacements are in runbook Phase B's table: the healthline family (`swhealthline`/`erie…` — establish the
   FAMILY first, enumerate its region parameter), `dsontario.ca/funded-services` by county, the Public
   Accounts schedule (existence, never currency), eSCRIBE enumerate-never-search, the by-law/policy/form leg,
   an OHT directory if Windsor-Essex has one. State the recall cost in the dossier rather than absorb it.
2. **The budgets are 120K/155K slice, 360K/400K prefix, and the number you report is PREFIX HEADROOM.**
   London serves 382,554 real tokens; Windsor is the same shape at nine municipalities. Project the slice in
   ROWS through the renderer (`w1_staged_slice_size.py`) and confirm nothing is truncated — the caps are
   guards above the live maximum now, not a serving shape (runbook Phase D2, principle 13).
3. **Verification is editing.** Brief verifiers for "what moved" with `SHIP-WITH-CORRECTION` first-class;
   subset spine-first before paying six-test rates (`w1_subset_select.py`); expect ~98% of rows to move and
   ~7.6K agent tokens per row (`notes/w1_verification_calibration.md`).
4. **Convergence is read off the register** (`w1_extract_pool_candidates.py` + `w1_convergence_report.py`),
   never off a pass's report; every finder runs the extractor on its own output before reporting.
5. **Windsor/Essex is London/Middlesex again** — designation ≠ counter (find who runs the OW counter for the
   seven Essex lower tiers), the SSM-city lead-in, and a First Nation check: **Caldwell First Nation
   (Leamington) and Walpole Island are in or beside this area.** If either administers its own Ontario Works,
   it joins the spine only through `validate_data.SPINE_EXEMPTIONS` with a verified office (runbook Phase A
   step 4; item 138). Never because a name appears in a catchment.
6. **Authoring shape:** `service_system_role` is an enum, one tagged body per system per area; federal or
   provincial rows are never an area batch's to author; merge through `w1_merge_authored.py`; every
   correction a family could be misdirected without goes in the served summary FIRST.
7. **The gate:** two gates if one control cannot fit the window (the standing suite now attaches ELEVEN
   covered areas — it will not); every scenario from 72 ships a FAIL probe and a refusal control; read the
   canaries by hand and expect the big control to be the arm that misses proactivity. **This gate is also the
   gate for W1's ungated cap lift** (`notes/w1_decision_local_summary_cap.md`) — read it as one.
8. **Pending from W1 that rides W2's per-wave steps:** Hamilton's missing CMSM row (symmetry audit; Hamilton
   is W2's retro area); TVCC and CSCN catchment verdicts for the three London-area Nations (X2 warnings, per-row
   verdicts, never a sweep); recalibrate `validate_data`'s token estimate (~3.5% high) before the gate.
   Canary 28 and the VON-via-DSO nit are F8's, not W2's.
9. **Agents:** scratch directory and browser tab given IN THE PROMPT; commit nothing in an output directory
   while agents write; a hostname in a brief is a hypothesis; an instrument is a hypothesis until measured on
   this terrain.

Follow the W1 per-area steps (Phase A geography → the six E0d-measured modalities plus the four assigned
blind-spot categories → Fable critic at ≤2 shippable finds + the category-coverage check → six-test verification → depth rubric → grid → golden scenarios + locale fixtures →
interactions), then the per-wave steps (symmetry audit, regenerate + measure, gate, ship, close-out).

**Finder model:** whatever W1's gate settled. If Ottawa cleared on Sonnet finders, run Windsor the same way.

**Close-out:** dossier · tracker row · **and write the SESSION E2 block's go-ahead into this plan — E2 is the
last session in the arc.** Also record the final measured coverage (areas, population, % of Ontario) so the
"sufficient coverage" claim in the milestones table is a measurement, not an assertion.

---

## SESSION W‹n› — Wave template ⚠ RETIRED 2026-08-14 (scope is now 12 areas; there is no W3+)

*Kept for provenance only. **Do not paste this.** If coverage is ever widened beyond the 12, this template
plus `notes/ontario_wave_manifest.md` is the starting point — but that is a new owner decision, not a
continuation of this plan.*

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
   the plan's replanning-protocol section)**, different search angles, scored solely on holes found.
   **Acceptance threshold: ≤2 shippable critic finds, else another finder pass + a fresh critic.** A
   fetch-only "not found" is never a verified absence. Its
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

## WAVE-SIZE RECOMMENDATION — written at W2 close-out (2026-10-01), as the manifest asked

The manifest's partition says **"wave size 5, then 6, then 7s — re-partition to 10–12 only with owner
sign-off after W1–W2 prove out."** They have now proved out, and the measurement points the opposite
way from the caution. **Recommendation: if the owner ever re-enters the remaining 35 areas, run waves
of 7 or larger — 10–12 is defensible — and the binding limit is close-out capacity, not architecture.**

**The measured reason: the gate is a per-WAVE cost that scales with TOTAL coverage, not with wave size.**

| | areas added | gate spend | **per area** |
|---|---:|---:|---:|
| W1 | 5 | $49.00 | **$9.80** |
| W2 | 1 | $59.46 | **$59.46** |

W2 onboarded one fifth of W1's areas and paid **21% more**, because the control arms must cover every
area already carried — eleven of them would not fit one context window, so the gate split three ways.
That cost is incurred per wave whatever the wave contains. Running one area at a time is the most
expensive possible schedule.

**What does NOT constrain wave size — measured, because I guessed wrong first:**
- **Core growth per area is ~135 tokens** (coverage-index bullet ~43 + prompt prose ~90). All 35
  remaining areas would add ~4,700 tokens to a 240,953-token core. The architecture is not near a wall
  on area COUNT.
- **The served prefix is per-family** (core + *one* slice), so it is set by the deepest single area,
  not by how many exist. Windsor at 394,719 is 5.3K under the line because Windsor is deep, not
  because twelve areas are covered. **The budget risk in any future wave is a deep AREA, not a big
  WAVE** — and the mitigation is the per-row population-scope check now in runbook v1.16, not a
  smaller wave.
- **Research cost is linear in areas** (~71M effective tokens each), so it is wave-size neutral.

**What DOES constrain it — and what to fix before a large wave:**
1. **Close-out discipline is where a big wave actually broke.** W1 ran five areas and wrote **zero
   dossiers**; the timings E2 needs are permanently gone. A wave of 7+ must treat the per-area dossier
   as a deliverable that blocks close-out (now a DoD line in v1.16), with timings recorded as it runs.
2. **The gate's arm count has to be derived, not planned.** At 12 covered areas it is three arms; past
   ~20 it will be five or six. Budget the gate as `(areas ÷ ~6 per control) × ~$20`, re-derived at
   measured sizes after authoring.
3. **The session-wide search ceiling caps parallel finders, not areas.** Nine finders exhausted 200
   calls in 15 minutes. A 7-area wave needs either staggered search allowances or the search-free
   enumeration shape W2 validated.

**Not a recommendation to re-enter.** Scope was cut to 12 areas on 2026-08-14 and that stands; this
section exists so the size decision is made on measurement if the question is ever reopened.

---

## SESSION E2 — The refresh method ✅ DONE (2026-10-01) — §8 FILLED; the arc is closed

**Runbook §8 is written: v1.17.** Docs-only as specified — no data rows, no served bytes, no paid
runs. Deliverables: §8 filled in ten subsections · `layer1-refresh` skill pointed at it · memories
(`layer-one-freshness-commitment`, `landscape-onboarding-runbook-plan`) updated · this plan updated.
Commit `d45a9fe`.

**What §8 says that intent would not have produced:**

1. **Refresh the CORE before any area.** Measured: the core's median `last_verified_date` is
   **2026-06-15** with an oldest cohort of 34 rows tied at **127 days** (the census spine — DTC, DSO,
   Passport, CDB, ADP, CDCP); every slice's median is August or September. **The core is both the
   oldest data in the system and the only data every family reads on every turn.** The instinct after
   an onboarding sprint is to refresh the areas just built — the freshest thing in the repo.
2. **The quarterly commitment cannot be met exhaustively by hand, and §8.5 says so.** ~420 rows a
   quarter forever at ~7,600 agent tokens a row. **Resolution: split it** — a cheap automated
   universal check that says *where* to look (bot-block-aware URL liveness over 2,283 URLs, PDF
   year-stamp drift, a rate-field date watch) plus agent passes aimed only there. Until that exists
   the commitment is met **on the overdue tail only — 140 rows, 8%** — stated rather than implied.
3. **Cycle 1 is scheduled**, six passes, starting with **the 15 Ottawa rows that carry no
   `last_verified_date` at all** and are therefore invisible to every oldest-first sort — a W1 defect
   this session found, with a five-line validator rule as the permanent fix.
4. **The demand review is wired with thresholds fixed in advance** and its first reading recorded:
   153 turns → **wellington 2 threads · kingston 1 · no dropped names · toronto/peel 1 local-gap
   each.** Demand and the manifest's population order agree, which is evidence the ordering work
   holds. Wellington is below the 5-thread bar; **do not propose it yet.**
5. **§8.10 leaves one conflict visible rather than resolved** — W0 measured the WebSearch ceiling as
   per agent-tree, W2 as session-wide. Resolving it needs a deliberate experiment no refresh pass
   should spend its budget on, so the conservative rule is adopted and **v1.16's claim is amended**.

**The one piece of E2's own spec it could not deliver as written:** the capacity model was to be built
from measured dossier timings. W1 wrote none and no wave tracked per-activity hours, so the model is
built on W0's six dossiers plus W2's wall-clock and spend, and **every extrapolated figure is labelled
as such.** The model is honest rather than complete; the fix is recording timings in cycle 1.

---

## SESSION E2 — the block as pasted (superseded by the ✅ record above)

**✅ EVERY PREREQ IS MET. This block is cleared to run and needs no further owner decision** — it is
documentation only: no data rows, no served bytes, no paid runs, no stop points. S1, W0, W1 and W2 are
all shipped, live and wire-verified; the onboarding arc is complete at 12/12 areas and **76.1%** of
Ontario's population, measured (10,818,649 people).

**Four amendments W1 and W2 made to this block — read these before the block below:**

1. **⚠ The capacity model's inputs are INCOMPLETE and cannot be reconstructed.** W1 wrote no dossiers
   and neither W1 nor W2 tracked per-activity hours. You have dossier timings for the **six W0 areas
   only**, plus W2's wall-clock, agent count, rows-per-batch and spend (`notes/dossiers/windsor.md`
   §12). Build from those and **label the model extrapolated where it is** — the one thing this
   session must not do is make a guess read as a measurement.
2. **The refresh population is 12 areas and ~1,695 programmes + local organisations** (1,005
   programmes, 690 local resources, 417 crosswalk rows as of 2026-10-01).
3. **Two standing refresh items the waves generated, already recorded:**
   - **The W0 and W1 areas were never screened for population scope.** W2's ruling held 34
     out-of-population rows in Windsor; the earlier eleven areas may carry equivalents
     (`notes/dossiers/windsor.md` §10). This is a refresh pass, and it is also a budget lever.
   - **Flagged-not-applied carry-overs:** `prog_soahac_windsor_jordans_principle` (sibling row;
     a `local_on` programme must resolve to one slice) · `prog_rsa_enhanced_specialized_services`
     (London-only) · `loc_jmcc` "Matchett/Matchette" · the `loc_tvcc` × Windsor-Essex phone-ledger
     line · an NCCE routing sentence for area prose.
4. **Fetchability notes you are seeded with, and one correction:** the healthline family's
   `alphaListing.aspx` takes **`filter=`, not `letter=`** (a wrong parameter returns a page that looks
   like a valid empty result); the 211 family remains disallowed for automated enumeration; eSCRIBE,
   the three provincial registers and the by-law/forms leg are all documented in runbook §5.

*Paste from here.* **Prereq: S1, W0, W1 and W2 shipped** (was "≥3 waves"; the arc is now four build sessions) — the capacity model must be built from measured dossier
timings, not guesses; that is why this session runs mid-sprint, not first or last.

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** No stop points (docs only; no data rows, no served bytes, no paid runs).
**Ground truth is the repo** — the wave dossiers (measured per-row verification times and per-source
fetchability), `notes/phone_ledger.md`, runbook §4A, memories `layer-one-freshness-commitment`,
`url-freshness-bot-block-false-negatives`, `layer1-url-freshness-pass-2026-07`.

You're picking up **Antonio**. Job: fill `landscape_onboarding_runbook.md` **§8** (currently a stub) so that
keeping the **12 covered areas** current is a described, repeatable operation. Required content, at minimum:

1. **Prioritization rule:** oldest `last_verified_date` first + event triggers (the data's
   `re_verification_trigger` rows with dated changes; program-rename/rate-change news).
2. **Per-field cadence:** action-source URLs (year-stamped PDFs, JS/Salesforce portals) rot fastest — tightest
   cadence; explainer pages slowest. Derive cadences from the measured URL-failure history, not intuition.
3. **The fetchability register:** per source, WebFetch vs curl+PDF vs in-browser (Chrome MCP) — seeded from the
   wave dossiers' source registers, so refresh never rediscovers fetchability.
4. **Gate consequence per refresh type, from §4A:** field-level corrections → narrow (that area); row
   add/remove → slice-only post-E0-Arm-B but still gated; reclassifying edits → full. Include the mechanical
   check (regenerate, diff core).
5. **The capacity model for the 12 areas in scope:** from measured wave timings — rows/hour verified by class, the phone-tail
   rate, the browser-verification rate — compute what quarterly re-verification of high-volatility fields +
   6-month full passes actually costs, and name what must be automated (URL liveness sweeps, PDF year-stamp
   detection, decline-by-area review) for it to be sustainable. **This is the piece most likely to be
   under-planned; stale data destroys the trust the local tier exists to earn.**
6. **Schedule the first cycle:** the original six areas' verification dates start aging out first — put dates
   against the first refresh pass and its gate class.
7. **The demand review (replaces the retired W3 scope checkpoint):** each refresh cycle also reads
   `npm run gaps:areas` and the S1 no-match log — measured demand from real families in uncovered areas
   (the Wellington family is the standing example) and dropped-name frequency (the Malton-class exception
   list). Set a threshold at which an uncovered area or a dropped name gets PROPOSED to the owner with its
   numbers. Re-entering the retired waves is always an owner decision; this item exists so it is made on
   measured demand, not anecdote.

**Close-out:** runbook §8 filled; `layer1-refresh` skill pointed at it; memories
(`layer-one-freshness-commitment`, `landscape-onboarding-runbook-plan`) updated; this plan updated.

---

## Wave tracker

Lives at the foot of `notes/ontario_wave_manifest.md` (created by E0b) — wave · areas · retro area ·
gate spend · sustained regressions · core tokens · deepest slice · recovery notes · shipped date). This plan
file tracks only session status:

| Session | Status |
|---|---|
| E0 — architecture (duplication + budgets + counts) | ✅ DONE 2026-08-11 — shipped + live; core 230,908 tok, deepest slice 29,193; $14.12 |
| E0b — manifest + collisions + tooling | ✅ DONE 2026-08-12 — 41 areas partitioned 5/6/7/7/7/7/2; collisions measured (2 of 406 live tokens lost, W4) + policy decided; tooling + wave control arm committed; $0 golden |
| E0d — candidate cheap configuration (Sonnet finders + capped fan-out + fetch-persistence), scored on YIELD via blind pooled adjudication | ✅ **DONE 2026-08-13 — VIABLE, second sample required before adoption.** Known rows **25/25**; adjudicated shippable novel finds **102 vs 36 = 2.83×** at **0.57× the tool calls** (5.0× per call). One regression: alias tokens 11/28, diagnosed as brief-fit. **Per-modality table revises E0c's calibration** — municipal sites 18/18, 211 index 31 shippable, snowball high-volume/32%-precision, funding aggregators 4-of-33. Critic could not run (Fable 529 ×4) → Opus substitute, excluded from both yields; **no convergence evidence this run.** $0 golden. Record: `notes/e0d_results.md` |
| E0c — blind Halton validation | ✅ DONE 2026-08-12 — **GO. Row recovery 25/25 = 100%; grid 28/28 dispositioned.** Crosswalk columns shipped store-only (core + all slices byte-identical); tokens 406→288. Sweep did NOT converge → runbook v1.9/v1.10. **$0 golden, but ~71M effective tokens of research — see the corrected spend section.** |
| **S1 — the municipality spine + the ask** | ✅ **DONE 2026-08-17 — SHIPPED + LIVE.** Spine 34→414 rows at zero served cost · aliases 233→46 · `york` resolved (1.17M) · served-beats-unserved · ask plumbed + fuzzy with guards (59 parity fixtures) · **0 live locale tokens lost across the remaining arc.** Two gates, zero sustained regressions, $14.66. Bought the Bramalea grounding finding → prompt v0.9.4 + reachability check. Two assertions deliberately red → W0 step 0 |
| **W0 — retro the six covered areas** | ⏸ **PART 1 DONE + SHIPPED 2026-08-17.** Halton 25 → **83 rows**; grid 9 unbacked cells → 1 `phone-pending`. Two gates, 0 sustained regressions, ~$19–20 (corrected 2026-08-18; was misrecorded ~$26). Symmetry audit fixed; E0d's pool recovered; funder register built; runbook v1.12. **Slice budget 45K/50K → 60K/80K on the first measurement of a completed area.** **Locked decision 4 REVERSED** — 180 everyday names re-admitted, fuzzy attach now gap-based, risky bare names cue-gated not dropped. **PART 2 COMPLETE (2026-08-20): all six areas retro'd and LIVE across three wire-verified deploys** — Toronto corrections ($3.34) · Toronto row build 37→84 local rows + 2 core rows (w0p2b ≈$14–16) · four-area tier-1 178 rows + 7 interactions + ~79 edits + the CDCP core fix (w0p2c ≈$15.1). Convergence labels honest and non-uniform: Hamilton converged · Peel/Simcoe accepted by ruling · York swept-not-converged. Retro cost a RANGE, 29–79%; breaker never tripped. Verification movement 32–64% (×4). **Structural trigger → owner fork A: ~193 verified items shelved as tier-2 → RETRIEVAL BEFORE W1. W0 total ≈$52–54** |
| **R1 — retrieval measured (not built) + the shelf shipped** | ✅ **DONE 2026-08-20 — SHIPPED + LIVE + WIRE-VERIFIED.** Retrieval measured at 27% of served bytes and cost-NEGATIVE → not built; budgets raised as the declared change instead; **218 tier-2 rows + 5 sibling-analogue rows shipped** (Layer 1 337→508 programs). Gate PASS, 0 sustained regressions, proactivity intact vs the 737K full arm (**the last runnable one**). Probe wire-verified to 7 tokens. ≈$36. Symmetry audit → 1 honest phone-pending. ~~NEXT — block written, paste-ready (2026-08-20).~~ Stable-cached-core constraint · full-vs-retrieval golden diff (proactivity is the bar; carries the #52 watch) · tier-2 shelves as first cargo · budgets stay until the diff is green · Barrie/Orillia flag decision carried. W1 unblocks when the diff is green |
| W1 — Ottawa · Durham · Waterloo · London · Niagara | ✅ **DONE 2026-09-14 — SHIPPED + LIVE + WIRE-VERIFIED.** 769 verified rows (895 verdicts, 98.5% moved, 0 refuted); two gates split by area, ship bar met, $49 sticker; deploy `1c79140`; London prefix 382,554 real on the wire. Three owner decisions on ship day: slice line 120K→155K rather than hold 52 rows back · First Nations spine exemption (3 London-area Nations) · truncation caps lifted UNGATED (293 rows had been cut mid-sentence) — **W2's gate is that change's gate.** Runbook v1.15 folds in 139 method items. Records: `notes/w1_session_state.md`, `notes/w1_runbook_items.md`, `notes/w1_decision_*.md` |
| **W2 — Windsor** | ✅ **DONE 2026-10-01 — SHIPPED + LIVE + WIRE-VERIFIED.** 170 verified rows (202 verdicts, 72% moved, 15.1:1, 0 refuted); 34 held out of population by owner ruling; grid 30/30; no X2/X3. **THREE** gates (eleven areas in one control = 1,339,835, past the window), all ship bar met, 0 sustained regressions, **$59.46** against a $41–58 estimate — **and this gate was also the gate for W1's ungated cap lift and close-out rows.** Core 240,953 · windsor slice 153,749 (deepest) · prefix 394,719, **wire-verified to 7 tokens** on a live Kingsville turn. Deploy `antonio-apik7o9l3` (`646deb8`→`29ad36a`). Runbook **v1.16** (12 items). **Completes the 12 areas at 76.1% of Ontario, measured.** Records: `notes/dossiers/windsor.md`, `notes/w2_gate_record.md`, `notes/w2_runbook_items.md` |
| ~~W3 … W7~~ | ⚠ **OUT OF SCOPE 2026-08-14.** Partition kept in `notes/ontario_wave_manifest.md` for reference only. Re-entering them is a new owner decision |
| E2 — refresh method | ✅ **DONE 2026-10-01 — runbook §8 FILLED (v1.17).** Prioritization is **core-first** (core median `last_verified_date` 2026-06-15 vs every slice's Aug/Sep — oldest data × universal exposure) · cadence from the measured 2.8% break rate over 2,283 URLs · event-trigger register (York TAP sunset 2026-12-31, March Break early Dec) · **capacity model states exhaustive quarterly agent passes do NOT scale** and names the automation that fixes it · demand review wired, first reading wellington 2 / kingston 1 / no dropped names in 153 turns · cycle 1 scheduled, starting with the 15 Ottawa rows that have no verification date at all. Extrapolations labelled (W1 wrote no dossiers). `layer1-refresh` pointed at it. Commit `d45a9fe`. **THE ARC IS CLOSED** |
