# Can the current architecture serve every resident of Ontario? — the verdict, the risks, the thresholds

**Status:** SPEC + feasibility verdict. Written 2026-08-11 (Session 3A). Not scheduled.
**Design target (owner, 2026-08-11):** every resident of Ontario. Federal + provincial-Ontario programs apply
to **every** user and stay in the shared core; local content is sliced per service area. **Multi-province is a
future plan and is explicitly NOT designed here** (see §6).
**Read before** a sprint that expands the local tier beyond one-off areas.

---

## VERDICT

**Yes — full Ontario coverage is achievable on the current architecture, and per-turn cost stays flat while we
do it. But one classification rule has to change first, and it is not the one we were worried about.**

- **The rule that must change:** a local resource serving more than one *covered* service area is currently
  **promoted into core** — read by every user in the province. That rule was written when 6 areas were covered
  and almost nothing spanned them. At 47 areas it inverts: **every regional body in Ontario spans several
  covered areas by construction**, so the province's entire regional infrastructure migrates into the block
  everyone reads. Projected core: **278K–334K tokens against a ~300K design trigger.** That is the sprint
  walking into the architecture reopen sharding was chosen to avoid.
- **The fix, and it is the cheap one:** render a cross-area resource into **each** covered area's slice
  (duplicated) instead of promoting it to core. Then **core does not grow with geography at all** — it stays
  ~241K tokens, and the only thing that grows it is federal/provincial depth, which is exactly what the design
  intended. Slices absorb the duplication where it belongs: the family reading it is a family the body serves.
- **What that buys, in numbers:** core **~241K** (vs a ~300K trigger, ~20% headroom retained); deepest slice
  **~32K** (vs a ~50K/area trigger, 64% used); **per-turn warm prefix ~261K tokens — statistically identical
  to today's 249K–264K.** Cost per answer does not rise as Ontario coverage goes from 13% of SSMs to 100%.
  That is the sharding thesis holding up under its design load.

**The binding constraint on Ontario coverage is not the architecture. It is data labour** — 41 more areas of
contact verification, the constraint every onboarding record from Hamilton onward names as the long pole.

---

## 1. The target, sized

**47 Service System Managers** cover Ontario — 37 CMSMs + 10 DSSABs (`notes/region_structure_audit.md` §6,
sourced from the MCCSS list; audited 2026-06-11). That is the number of area slices at full coverage. **We
have 6.**

The other region systems are what generate the cross-area problem, and they are all far coarser than the SSM
partition — each one spans several SSMs by construction:

| Region system | Units | SSMs per unit |
|---|---:|---:|
| DSO regions (adult-DD front door) | 9 | ~5.2 |
| Ontario Health atHome branches (home care) | 14 | ~3.4 |
| Children's Treatment Centres | 21 | ~2.2 |
| Passport agencies | ~9 | ~5.2 |

**~53 infrastructure rows that are multi-SSM by definition**, before counting regional legal clinics
(Ontario has ~72 community legal clinics) and regional service providers.

**Projected Layer 1 at 47 areas** (linear from today's 6 areas: 81 local programs, 87 local `local_on`
resources): **~634 local programs · ~682 local resources.** Federal/provincial is fixed at 70 programs.

---

## 2. The numbers behind the verdict

**Measured** (`retrieval_design.md` §10.2, and today's validator run):

- core **235,650 tokens** = 67.2% of the whole rendered Layer 1
- slices **13,431 peel · 15,968 halton · 23,948 toronto · 24,879 simcoe · 28,036 hamilton**
- **10** local resources currently span >1 covered area and render into core
- real per-row cost, derived from §2.1 × the measured 1.543 tokenizer ratio: **~372 tokens per resource row**,
  **~810 per local program row** (cross-checks against the Hamilton slice to within a few %)

**Two thresholds — they measure different things and move in OPPOSITE directions as areas are added:**

| | What it is | Today | Adding areas… |
|---|---|---|---|
| **Ratio warn, 70%** | core ÷ the whole rendered Layer 1. A *sharding-effectiveness* signal — how much of the corpus everyone reads. `SIZE_WARN_CORE_PCT`; the warn text names what it watches for: *"fed/prov depth growing faster than the local tier"*. | 67.2% | **pushes it DOWN** (new slice content enlarges the denominator). **Not the sprint's problem.** |
| **Absolute core, ~300K tokens** | the real size of the block every user reads. `retrieval_design.md` §8: past this, agentic index+fetch retrieval reopens — the architecture decision sharding won. | **235,650** → ~64K headroom (~27%) | **pushes it UP**, via the resource migration. **This is the sprint's problem.** |

**Projection at 47 areas, current rule vs the fix** (assumption: enumerations in core grow ~5K tokens across
47 areas / 444 municipalities; the cross-area row count is the uncertain input, so it is bracketed):

| Scenario | Rows promoted to core | Core | vs 300K trigger |
|---|---:|---:|---|
| Current rule — LOW (infrastructure + a few providers) | ~100 | **278K** | just under — no margin |
| Current rule — HIGH (regional clinics + providers too) | ~250 | **334K** | **OVER** |
| **Duplicate into slices instead** | 0 | **~241K** | **~20% headroom, and flat in geography** |

Slice side of the fix: each area's slice gains the ~10 regional bodies that serve it, **+~3.7K tokens**.
Deepest slice (Hamilton) **28.0K → 31.8K**, i.e. **64% of the ~50K/area trigger.**

---

## 3. The required change — cross-area resources duplicate into slices, never promote to core

**Today** (`shard_classify.classify_resource`): `jurisdiction=provincial_on` → core; `local_on` spanning
exactly one covered area → that slice; **spanning >1 covered area → core.** The last branch is documented as
"recall-safe: everyone sees them," and at 6 areas it costs ~10 rows. It does not survive contact with 47.

**Change to:** a `local_on` resource renders into **every** covered service area it serves. One area → one
slice (unchanged). Several → several slices, duplicated.

**Why this is right, not just cheaper:**
- **Recall is unchanged or better.** A family sees every body that serves *their* area — which is the set they
  could actually use. Nothing they can use disappears.
- **It removes waste, not signal.** Under the current rule a Thunder Bay family carries Toronto's DSO office
  and a Windsor family carries Simcoe's CTC. Duplication puts each row only where it applies.
- **It obeys the cascade invariant.** Sharing still decreases outward; nothing per-user moves ahead of a
  shared breakpoint.
- **Duplication is cheap in exactly the place it lands.** A slice is read by one area's families. A core row is
  read by all 47 areas' families, forever.

**What it touches:**
1. `scripts/shard_classify.py` — `classify_resource()` returns a **set** of destinations, not one; the module's
   docstring rule for `local resource` is rewritten.
2. `scripts/build_alpha_context.py` — slice assembly emits a resource into each of its areas.
3. `scripts/check_shard_reconstruction.py` — **the important one.** It proves core+slices reconstruct the
   compact artifact with zero rows lost, invented or duplicated. Deliberate duplication must become
   *expected and declared* rather than a failure, without weakening the "no row silently lost or misfiled"
   guarantee that is the whole point of the check.
4. `scripts/validate_data.py` — the cross-area report becomes "N resources duplicated across M slices"; the
   totality check still requires every row to reach at least one destination.
5. **Served-bytes change → full gate** (`landscape_onboarding_runbook.md` §4A). Rows move out of core into
   slices, so both change. Run it as its own clean arm.

---

## 4. Risks and thresholds, explicitly

| # | Risk | Threshold / today | Verdict |
|---|---|---|---|
| **R1** | **Cross-area resources flood core** as coverage grows | ~300K tokens reopens agentic retrieval; projected **278K–334K** under the current rule | **BLOCKING — fix §3 before the sprint.** Fixed: core flat at ~241K |
| **R2** | **A single slice outgrows its budget** | ~50K tokens/area reopens per-query retrieval; deepest today **28.0K**, **31.8K** after §3 (64%) | **Watch.** ~1.6× depth headroom on our deepest-modelled area. A Toronto/Ottawa/Peel modelled deeper than Hamilton is the case to re-measure |
| **R3** | **Both size warns are RATIOS and go blind at scale** | slice warn = 8% of the compact artifact. At 47 areas compact ≈ 1.18M tokens, so 8% ≈ 94K — **a slice could breach the 50K trigger and never warn** | **Small, real, fix with §3.** Convert `SIZE_WARN_CORE_PCT` / `SIZE_WARN_SLICE_PCT` to **absolute token budgets** (~300K core, ~50K slice) — the ratios stop meaning anything once the denominator is dominated by slices nobody reads together |
| **R4** | **Locale-name collisions** across 444 municipalities | ambiguous tokens are dropped **symmetrically** — both areas lose the name. **3 collisions at 6 areas**; unknown at 47 | **Measure before the sprint** (§5.2). Decide whether "drop" becomes "ask which one" |
| **R5** | **The golden control arm stops being runnable** | full-context artifact vs Sonnet's 1M window. **Conditional, not certain — see below** | **Downgraded 2026-08-11.** It may not bite at all, and it has a fix (§4.2). Was ranked #1 before both were worked out |
| **R6** | **Fed/prov depth growth** — the thing the 300K trigger was actually written for | census waves + deep-dives add to core directly; unaffected by §3 | **Unchanged by the sprint**, but it shares the same ~59K headroom. Budget core growth across both |
| **R7** | **Data labour** — 41 more areas of six-test verification | Hamilton→Simcoe: ~1 area per working session; contact verification is the long pole in every onboarding record | **The actual binding constraint.** Not an architecture problem, and no architecture change relieves it |

**Not a risk: per-turn cost.** Warm prefix at full coverage ≈ **261K tokens** vs **249K–264K today**. Coverage
going from 6 areas to 47 does not move what an answer costs. That is the design working.

### "Isn't duplication expensive?" — no, and the intuition is inverted

The duplication lands in the **stored** artifacts, which nobody reads in full. What a user reads is
`core + their own slice`. Compared per turn, at 47 areas:

| | core | + slice | **read per turn** |
|---|---:|---:|---:|
| Current rule (promote to core) | 306K | 16K | **322K** |
| **Duplicate into slices** | 241K | 20K | **260K** |

**The fix is ~61K tokens SMALLER per turn — 19% less, ~$0.064 → ~$0.052 per turn at the cached-read rate.**
The reason is the whole point: today a Toronto family carries every region's DSO office, CTC and home-care
branch in their prefix. Under the fix they carry only the ones that serve Toronto. **Duplication never
increases what any single user reads — it strictly reduces it**, because a body is stored in the slices of the
areas it serves and nowhere else. Latency follows the same direction (smaller prefix, not larger).

What genuinely does grow: **repo/artifact size on disk** and the aggregate bytes written across all 47 cache
entries if every area is exercised. Neither is on the serving path, and in practice only areas with real users
are ever written.

### 4.2 R5 re-assessed: conditional, not certain — and it has a fix

**The 1.18M projection assumed the remaining 41 areas are as large as the 6 we have. They are not.** We
onboarded the biggest first — Toronto, Peel, York, Halton, Hamilton, Simcoe — and the remaining 41 include the
**10 northern DSSABs** and many small counties. Our 6 average **21,231 tokens/slice**. Total corpus at 47:

| If the remaining 41 average… | Total corpus | Control arm |
|---|---:|---|
| 50% of ours | 803K | **survives** |
| 60% | 890K | **survives** |
| 70% | 977K | **survives** |
| 80% | 1,064K | dies |
| 100% (the old linear assumption) | 1,239K | dies |

**So R5 straddles the threshold, and which side it lands on turns on how deep the small regions get modelled —
a variable we control.** **Track total corpus size per wave**; it is one line of the validator output, and it
converts a surprise into early warning.

**The fix that makes it moot either way: the control arm never needed to be the WHOLE corpus.** What
full-vs-sharded proves is *"does a sliced context answer as well as one holding everything the scenarios
touch?"* — which does not require the other 40 areas to be present. **Redefine the control arm as `core + the
areas under test in this wave`.** It stays under the window forever, because a wave is bounded, and it is
arguably a *better* control: the comparison stops being padded with 40 regions no scenario references. The
strong claim — a slice loses nothing against the entire corpus — was already proven once, at 6 areas, in the
sharding gate.

**Batching does NOT solve R5.** R5 is a threshold on total corpus size, not on how many gate runs we do: 41
areas produce the same corpus whether gated one at a time or seven at a time. **Batching solves labour, cost
and approval count (§4.3); redefining the control arm solves R5.** They are different problems.

### 4.3 Batching the sprint — the arithmetic

| Areas per wave | Waves | Gate spend (~$10/wave) | Owner approvals |
|---:|---:|---:|---:|
| 1 | 41 | ~$410 | 41 |
| **5** | **9** | **~$90** | **9** |
| **7** | **6** | **~$60** | **6** |

**5–7 per wave is the right call.** It cuts the serial human loop by ~85% while keeping a wave small enough
that a failure is still attributable — beyond ~7, a regression has too many candidate causes, and the variance
floor already makes attribution the hard part. Waves also batch the **cold core rewrites** into one deploy
each, the discipline `layer1-census` and memory `warmer-cost-discipline` already apply. **Pair each wave with
the §4.2 control arm** (core + that wave's areas + a couple of incumbents) so the gate stays runnable and
cheap as coverage grows.

### Risk ranking — probability × impact, AFTER the fixes we know

| Rank | Risk | Why it ranks here |
|---|---|---|
| **1** | **R7 — data labour** | **Certain**, and it sets the schedule. Not an architecture risk. §4.1 says what actually parallelizes — and the piece most likely to be under-planned is the one that *outlasts* the sprint: a permanent ~8× freshness obligation. |
| **2** | **R4 — locale collisions** | **Unmeasured** at 47 areas and **fails silently** — a family's own town name stops reaching their slice and nothing errors, so it degrades real answers with no signal. Cheap to measure; the risk is that we skip it. |
| **3** | **R1 — cross-area flood** | Near-certain and reopens the architecture, but **the fix is specified**. Residual is execution: `check_shard_reconstruction.py` must admit *declared* duplication without weakening "no row silently lost or misfiled" — the delicate part of this whole plan. |
| **4** | **R5 — control arm dies** | **Downgraded from #1.** Now **conditional** (§4.2 — may never bite) **and fixable** (redefine the arm as core + areas under test). Still decide it before the corpus grows, not after. |
| **5** | **R3 — size warns go blind** | Certain if unfixed, and it **hides R1 and R2** — but the fix is two constants. **Do it inside the R1 change**; residual then ≈ 0. |
| **6** | **R2 — slice outgrows budget** | Only bites if an area is modelled deeper than Hamilton. Detectable per area, in advance, by the validator. |
| **7** | **R6 — fed/prov depth growth** | Slow, visible every run, orthogonal to the sprint. |

**Read that as: worry about the human constraint (R7), the thing nobody has measured that fails silently (R4),
and executing R1's delicate check correctly. The scary token numbers all have answers.**

### 4.1 What parallelizes, and what does not

**Fan-out works, and it is already proven here.** The Simcoe onboarding ran a regional-programs agent, a
provider-landscape agent and two geography agents (north/south) and covered 16 municipalities without 16 serial
passes (runbook v1.4 changelog). Discovery, the second index-wide sweep, URL harvesting and first-pass
classification are all embarrassingly parallel. **Assume the research half compresses well.**

Four things do not compress, and they are what sets the real schedule:

1. **The gate loop is serial and human.** Every wave needs owner approval, a paid run, and an attribution read
   (memory `golden-suite-variance-floor` — a regression is not attributable from one sample per arm). Waves of
   5 ⇒ ~10 gates ⇒ ~10 owner decision points and ~$100. Agents cannot approve spend or exercise the judgement
   the variance floor demands.
2. **An irreducible phone-call tail.** Six-test #5 is *verifiable contact*, and some facts are published
   nowhere — the roadmap already carries "Burlington/Milton support-person cards — **verify by phone**". Agents
   cannot make calls.
3. **Robot-blocked sources.** hamilton.ca, yssn.ca, vaughan.ca, ctnsy.ca, empowersimcoe.ca and townofbwg.com
   all block automated fetches; those need in-browser verification, which is slower and less parallel.
4. **Scrutiny does not scale with output.** The six-test bar exists *because* we kept shipping rows modelled
   from landing pages. Fan-out multiplies candidate rows faster than it multiplies verification, and the
   failure mode is not slowness — it is **silent quality drift** across 682 resources that each need two
   independent sources and independently-checked child URLs. Design the sprint with adversarial verification
   per wave (the `layer1-census` critic pattern), not just more finders.

**And the part that outlasts the sprint: it creates a permanent ~8× freshness obligation.** The commitment is
quarterly re-verification plus event triggers (memory `layer-one-freshness-commitment`), and it is
non-negotiable because stale data is precisely what destroys the trust the local tier exists to earn
(`reliability-over-polish`). Six areas is already a real refresh load; 47 is a standing operational cost.
**Do not plan the sprint without planning the refresh capacity that follows it** — that is the strongest
argument for §5.1 (which makes a field-level refresh slice-only and therefore cheap) landing *before* the
sprint, not after.

---

## 5. The other prerequisites

### 5.1 Take the derived row counts out of core (was the headline; now second to §3)

**Goal:** adding or removing a local row in an already-covered area leaves core byte-identical, so its gate
narrows structurally to that area's scenarios (§4A row 1) instead of a core rewrite for everyone.

**Important scope correction:** this makes **adding a row to an area we already cover** slice-only. It does
**not** make **onboarding a new area** slice-only, and that cannot be fixed — the area list must stay in core
so the model can answer "do you cover Ottawa?" for a family whose area has no slice. *(At full Ontario
coverage that question's answer is always yes, so the index can eventually compress — a saving, not a
constraint.)*

**All three count sites must go, or nothing narrows** (measured by appending a dummy Hamilton row and diffing
the built core):
1. `build_alpha_context._schema_fragments()` — the per-table row counts. Keep them for wholly-core tables;
   drop for `programs`, `local_resources`, `geography_crosswalk`, `program_interactions`.
2. `build_alpha_context.coverage_index()` — drop `: N municipal programs, N local organizations`. **Keep the
   area name, municipality list and separated-city clause.**
3. `alpha_system_prompt.md` Scope prose — the three phrases `check_coverage_sync.py` enforces; then update the
   guard to stop requiring counts (its **area-completeness** checks stay — that is the drift guard that caught
   the York omission).

**Prove it before spending anything:** append a throwaway local row, then
`python3 scripts/build_alpha_context.py --mode=core | diff alpha_context_core.txt -`. **Empty = done.**

**Gate:** two arms, counts-in vs counts-out, model constant, **its own clean arm** (never bundled with a data
change — memory `feedback-clean-eval-loop`). Read first the scenarios where counts could plausibly be doing
calibration work: the uncovered-locale negative path, "do you cover X", and local-depth answers. Attribution
per memory `golden-suite-variance-floor`. **~$10–12**, owner-gated. **If the counts turn out to be
load-bearing, keep them and record the measured negative** — that is a result, not a failure.

**Before or after the sprint? Honestly: the cost is the same either way, and the "before" case is weaker than
it first looks.** (Corrected 2026-08-11 after the owner pushed on it.)

- **It does NOT save money during the sprint.** The sprint's dominant activity is *new areas*, which rewrite
  core regardless of the counts (§5.1 scope correction above). And a *field-level* correction to an
  already-landed area is **already** slice-only today — field edits don't move counts. So the class this
  change converts (row **adds/removals** in already-covered areas) is a minority of sprint-time work.
- **The real payback is post-sprint**, when the workload shifts from building areas to maintaining 47 of them:
  census waves, retiring dead programs, corrections. That payback arrives whenever the change lands.
- **The one genuine "before" argument is validation quality, not cost.** The hypothesis being tested is subtle
  — *does the model get vaguer about local depth without the counts?* Attributing that against 6 areas and 44
  scenarios is materially easier than against 47 areas and a much larger suite, where the variance floor has
  more surface to hide in.

**So: do it before if the sprint isn't imminent; doing it after is defensible if you want to start sooner.**
It is not a blocker. **§3 is the blocker.**

### 5.2 Locale-collision policy at 444 municipalities

Today: **406 tokens over 6 areas · 3 dropped ambiguous (`clearview`, `sheridan`, `york`) · 43 dropped risky
bare forms.** Build the matcher over a projected full-Ontario crosswalk and **count the collisions before
choosing**. Then decide: does "drop on ambiguity" hold, or does an ambiguous token need to **ask**
("Clearview — the township in Simcoe County, or the Oakville neighbourhood?")? The asymmetry that justifies
dropping still holds — a miss is harmless, a false attach is not — but a question beats a miss and costs one
turn.

### 5.3 Gate design for a multi-area sprint

47 onboardings × a near-full gate is neither affordable nor useful, and the suite cannot carry representative
scenarios for 47 areas. Settle before the first sprint area: the batching unit (per area? per wave of 5? one
gate per wave?), what the representative subset is, and what each new area must contribute (today: its
scenarios + its locale fixtures — runbook Phase G). Batching areas also batches the cold core rewrites into
one deploy — the same discipline `layer1-census` and memory `warmer-cost-discipline` already apply. **Fold in
R5: decide what replaces full-vs-sharded once the control arm no longer fits the window.**

---

## 6. Multi-province — future plan, deliberately NOT designed here

Owner direction (2026-08-11): **we design for Ontario.** Every user is in Ontario, so federal + provincial-ON
apply to everyone and correctly live in core. Additional provinces remain a future plan with **no design work
now**.

Two facts worth carrying forward so the future decision starts informed, and nothing more:
- Everything `provincial_on` is core today. That is correct for one province and would be wrong for two —
  **43 of our 70 fed/prov programs are provincial** (27 federal), plus most requirements, joins and
  interaction rules.
- When that day comes, the natural move is the existing cascade one tier deeper (federal core → province →
  service area → profile). `landscape_onboarding_runbook.md` §7 already records the prerequisite:
  `service_area_of()` / `AREA_PREFIXES` encode Ontario's CMSM structure and would need generalising first.

---

## Sequencing

1. **§3 — change the cross-area resource rule.** Blocking. Do it before the sprint; it is what makes Ontario
   coverage feasible. Full gate, own clean arm. Fold in **R3** (absolute size budgets) — same change, same run.
2. **§5.1 — counts out of core.** Cheap now, expensive later, pays back across the whole post-sprint workload.
   Own clean arm, ~$10–12.
3. **§5.2 and §5.3 — the two policy decisions.** Settle before the first sprint area, not during.
4. **Then the sprint**, running `landscape_onboarding_runbook.md` §4 per area with §4A governing gate scope,
   re-measuring core and the deepest slice every wave against **R1/R2**.

§3 and §5.1 both touch served bytes and both need a gate; they are **independent changes and must not share an
arm** — but they can run back-to-back in one approved session.

---

## Related

- `notes/region_structure_audit.md` §6 — the 47 SSMs and the region-system unit counts §1 is built on.
- `notes/retrieval_design.md` §8 (revisit triggers), §2.1 (per-section token composition), §10.2 (measured sizes).
- `landscape_onboarding_runbook.md` §4A (gate scope), Phase B (the cross-area resource note §3 rewrites), §7.
- `scripts/shard_classify.py` — the authoritative classification rules §3 changes.
- Memories: `ontario-expansion-prereqs`, `retrieval-sharding-decision`, `store-only-vs-served-gate`,
  `golden-suite-variance-floor`, `gated-opus-run-approval`, `feedback-clean-eval-loop`, `warmer-cost-discipline`,
  `region-structure-audit`.
