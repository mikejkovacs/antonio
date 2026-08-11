---
name: ontario-expansion-prereqs
description: "VERDICT: full Ontario coverage (47 SSMs) IS achievable on the current architecture and per-turn cost stays flat — but the cross-area-resource rule must change first or core breaches its ~300K trigger. Spec: notes/spec_ontario_expansion_prereqs.md."
metadata:
  node_type: memory
  type: project
---

**Design target (owner, 2026-08-11): every resident of Ontario.** Federal + provincial-ON apply to every user
and stay in core; local content is sliced per service area. **Multi-province is a future plan with NO design
work now** — don't spec it. Full analysis: **`notes/spec_ontario_expansion_prereqs.md`**.

## The verdict

**YES — Ontario-wide coverage works on this architecture, and per-turn cost does NOT rise with coverage**
(warm prefix ~261K tokens at 47 areas vs 249K–264K today). **But one rule must change first, and it is not the
one we were worried about.**

**The blocker (R1):** a local resource serving >1 *covered* area is currently **promoted into core**. Written
when 6 areas were covered and ~10 rows spanned them; it **inverts at scale**, because Ontario's region systems
are all far coarser than the SSM partition — 9 DSO regions (~5.2 SSMs each), 14 OH atHome branches (~3.4), 21
CTCs (~2.2), ~9 Passport agencies (~5.2) = **~53 infrastructure rows multi-SSM by construction**, plus regional
legal clinics and providers. Projected core: **278K–334K tokens against the ~300K trigger** that reopens
agentic retrieval — the sprint walking into the architecture decision sharding won.

**The fix:** render a cross-area resource into **each covered area's slice (duplicated)**, never promote to
core. Then **core is flat in geography** (~241K; only fed/prov depth grows it, as designed), deepest slice
28.0K → 31.8K (64% of the ~50K/area trigger). Recall is unchanged — a family sees every body serving *their*
area — and it deletes real waste (today a Thunder Bay family carries Toronto's DSO office). Touches
`shard_classify.classify_resource` (returns a SET), slice assembly, and **`check_shard_reconstruction.py`**,
where declared duplication must become expected without weakening "no row silently lost or misfiled".
Served-bytes change → full gate, own clean arm.

## Sizing (measured vs projected)

**Measured:** 47 SSMs = 37 CMSM + 10 DSSAB (`region_structure_audit` §6, MCCSS) — we have **6**. Core 235,650
tok; slices 13.4K–28.0K; 10 cross-area resources today; ~372 real tokens/resource row, ~810/local program row.
**Projected at 47 areas:** ~634 local programs, ~682 local resources; full-context artifact ~1.18M tokens.

**Two thresholds, opposite directions — never confuse them.** The **70% ratio warn** (core ÷ the whole rendered
Layer 1, 67.2% today) measures *sharding effectiveness* and adding areas pushes it **DOWN**. The one that binds
is the **absolute core, ~300K tokens** (235,650 today, ~27% headroom). **R3: both warns are ratios and go blind
at scale** — at 47 areas the 8% slice warn ≈ 94K, so a slice could breach its 50K trigger silently. Convert
both to absolute token budgets.

## Duplication is NOT a serving cost — the intuition is inverted

Duplication lands in the **stored** artifacts; a user reads `core + their own slice`. At 47 areas, per turn:
**current rule 306K core + 16K slice = 322K** vs **fix 241K + 20K = 260K** — the fix is **~61K tokens SMALLER
per turn (19% less, ~$0.064 → ~$0.052)**, because a Toronto family stops carrying every other region's DSO
office, CTC and home-care branch. **Duplication never increases what one user reads; it strictly reduces it.**
Latency follows the prefix, so it improves too. What grows is repo/artifact size and aggregate cold-write
bytes across 47 cache entries — neither on the serving path, and only exercised areas are ever written.

## Risk ranking (probability × impact, AFTER the fixes we know)

**1. R5 golden control arm dies** — certain, and the **only one with no designed replacement**; we lose the
harness that caught every context regression, exactly when making 47 changes. **2. R7 data labour** — certain,
sets the schedule. **3. R4 locale collisions** — unmeasured and **fails silently**. **4. R3 warns go blind** —
certain if unfixed, and it **hides R1/R2**; trivial fix, best value-per-effort. **5. R1 cross-area flood** —
highest raw, but **fixed by a specified change** (residual = executing the reconstruction-check rework).
**6. R2 slice budget**, **7. R6 fed/prov growth** — watch items.
**Worry about no-fix (R5), no-measurement (R4), no-visibility (R3) — not the scary number (R1).**

## Fan-out works; four things don't compress

Parallel research is **proven here** — Simcoe used 4 agents for 16 municipalities without serial passes
(runbook v1.4). Discovery, the index-wide sweep, URL harvesting, first-pass classification all parallelize.
What doesn't: (1) **the gate loop is serial and human** — per wave: owner approval + paid run + attribution
read; waves of 5 ⇒ ~10 gates, ~$100, 10 decision points; (2) an **irreducible phone-call tail** (six-test #5
verifiable contact; the roadmap already carries "verify by phone" items); (3) **robot-blocked sources** needing
in-browser checks; (4) **scrutiny doesn't scale with output** — fan-out multiplies candidates faster than
verification, and the failure mode is silent quality drift across ~682 resources, not slowness. Use adversarial
verification per wave, not just more finders.

**The part that outlasts the sprint: a permanent ~8× freshness obligation** (quarterly + event triggers,
non-negotiable — stale data destroys the trust the local tier exists to earn). Don't plan the sprint without
the refresh capacity behind it; this is the strongest argument for landing counts-out-of-core *before* the
sprint, since it makes a field-level refresh slice-only and therefore cheap.

## The other prereqs, and the real constraint

- **Counts out of core** — makes a row add to an *already-covered* area slice-only. **Does NOT make onboarding
  a new area slice-only** (the area list must stay in core for "do you cover Ottawa?"). All three count sites
  or nothing narrows. Cheap to validate at 6 areas, expensive at 47. ~$10–12, own clean arm.
- **R4 locale collisions** at 444 municipalities — dropped **symmetrically** (both areas lose the name). 3 at 6
  areas; unknown at 47. Measure, then decide if "drop" becomes "ask which one".
- **R5 the golden control arm dies** — full context ~1.18M tokens exceeds the 1M window partway through the
  sprint. Full-vs-sharded has validated every context change to date; re-baseline before that point.
- **R7 — the actual binding constraint is DATA LABOUR**, not architecture: 41 more areas of six-test contact
  verification, the long pole in every onboarding record since Hamilton. No architecture change relieves it.

**Sequencing:** cross-area rule (+ absolute budgets) → counts out of core → the two policy decisions → sprint,
re-measuring core and the deepest slice each wave. The first two both touch served bytes and **must not share
a gate arm**.

**How to apply.** `layer1-onboard-area` points here, so a request to add areas surfaces it. **One** area: run
the runbook normally — this governs the sprint. Related: [[landscape-onboarding-runbook-plan]],
[[retrieval-sharding-decision]], [[store-only-vs-served-gate]], [[golden-suite-variance-floor]],
[[gated-opus-run-approval]], [[region-structure-audit]], [[warmer-cost-discipline]].
