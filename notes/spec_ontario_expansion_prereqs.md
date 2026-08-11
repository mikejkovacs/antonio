# Spec — prerequisites for the Ontario-wide local expansion sprint

**Status:** SPEC, not scheduled. Written 2026-08-11 (Session 3A), before any sprint is planned.
**Trigger:** read this **before** onboarding a batch of new local areas — i.e. before the sprint that takes us
from 6 Service System Managers to most or all of Ontario's ~45.
**Owner decision required** on §1 (do it / skip it) and §3–§4 (policy) before the sprint starts.

---

## 0. The correction this spec exists to record

The obvious reading — *"adding row counts to core is what makes onboarding expensive, so remove them and the
sprint gets cheap"* — is **half right, and the wrong half is load-bearing.**

**Measured 2026-08-11** (append a dummy Hamilton program, rebuild core, diff — `retrieval_design.md` §10.5–§10.6):

| Change | What it moves in core | Does §1 fix it? |
|---|---|---|
| Add a local **row to an area we already cover** | three counts only (schema summary `programs (N rows)`, the COVERAGE INDEX per-area count, the hand-written Scope prose) | **Yes** — it becomes slice-only |
| Onboard a **brand-new area** | those counts **plus** the area LIST, the municipality enumeration in the `geography_crosswalk (34 rows — …)` line, and the "six onboarded local areas" prose | **No** — and it can't be fixed |

**Why the second row can't be fixed:** the model needs the area list *in core* to answer *"do you cover
Ottawa?"* at all. A family whose area has no slice sees only core. Remove the list and the model cannot tell
"we have no local data for Ottawa" from "we have none for Markham either" — it will either under-claim coverage
it has or invent specifics it doesn't. **The list stays. Therefore every new-area onboarding rewrites core and
carries a full gate, before and after §1.**

**So why do §1 before the sprint at all?** Three reasons, and they are good ones:

1. **The change gets more expensive the longer we wait.** §1 is itself a served-bytes change needing its own
   full gate. Validating it against 6 areas and a 44-scenario suite is cheap and attributable. Validating it
   against 45 areas and whatever the suite has grown into is neither.
2. **The sprint multiplies the work §1 removes.** Every local row add today forces a human to fix three
   hand-written prose phrases or the build fails (`check_coverage_sync.py`). Across a sprint's worth of
   backfill, corrections and census waves, that is a recurring manual step on a path we want boring.
3. **The payback lands *after* the sprint, and it is large.** Post-sprint the dominant Layer 1 workload stops
   being "new areas" and becomes census waves, refreshes and corrections across ~45 areas — exactly the class
   §1 converts from full gate to slice-only.

**Bottom line: yes, do §1 before the sprint — but for the post-sprint payback and the cheap-now validation, not
because it makes onboarding itself cheaper. It does not.** And §1 is **not the only prerequisite**: §2 is the
one that could genuinely block the sprint.

---

## 1. Prereq A — take the derived row counts out of the shared core

**Goal:** adding or removing a local row in an already-covered area leaves `alpha_context_core.txt`
byte-identical, so its gate narrows structurally to that area's scenarios (`landscape_onboarding_runbook.md`
§4A, row 1) instead of being a core rewrite for everyone.

### What changes (all three, or the narrowing doesn't happen)

1. **`scripts/build_alpha_context.py` `_schema_fragments()`** — the per-table row counts in the schema summary
   (`programs (151 rows): one row per government program…`, and the same pattern for the other tables).
   Decide per table: drop the count, or keep it only where the table is core-only (a fed/prov-only count
   doesn't move when a local row is added). **Recommended: keep counts for tables that are wholly core, drop
   them for `programs`, `local_resources`, `geography_crosswalk` and `program_interactions`,** which all carry
   local rows.
2. **`scripts/build_alpha_context.py` `coverage_index()`** — drop `: N municipal programs, N local
   organizations` from each area line. **Keep the area name, the municipality list, and the separated-city
   clause.** Keep the surrounding guidance paragraph verbatim.
3. **`alpha_system_prompt.md` Scope prose** — the three phrases `check_coverage_sync.py` enforces
   (`151 programs`, `70 federal/provincial + 82 municipal`, `82 municipal programs and 96 local resources`).
   Rewrite them without counts, then **update `check_coverage_sync.py` to stop requiring them** — the area
   *completeness* checks stay (they are the drift guard that caught the York omission); only the count
   assertions go. Leaving the guard asserting counts that no longer exist would fail the build forever.

### Verification (before any model run)

```bash
sh scripts/regenerate_artifacts.sh
```

Then prove the narrowing by construction — append a throwaway local program row to an existing area, rebuild,
and diff:

```bash
python3 scripts/build_alpha_context.py --mode=core | diff alpha_context_core.txt -
```

**Empty diff = done.** Non-empty = a count is still leaking into core; find it before spending anything on a
model run. Revert the throwaway row. (This is exactly how the three-count finding was measured; it takes
under a minute.)

### The gate

- **Two arms, counts-in vs counts-out, model held constant** (`claude-sonnet-5`, thinking OFF, max_tokens
  16000 — memory `model-and-runtime-config`).
- **Run it as its own clean arm.** Do **not** bundle it with a data change or an onboarding: two changes in one
  run cannot be attributed (memory `feedback-clean-eval-loop`).
- **Weight the reading toward where counts could plausibly matter.** The hypothesis being tested is *"the model
  reads these counts to calibrate how much local depth to promise."* So the scenarios that decide it are:
  the **uncovered-locale negative path** (does it still decline cleanly for London/Ottawa?), any **"do you
  cover X"** scenario, and **local-depth answers** in a covered area (does it get vaguer, or start
  overpromising?). Run the full suite, but read those first.
- **Attribution:** memory `golden-suite-variance-floor`. No regression is attributable from one sample per arm
  — re-sample the disputed scenarios (`scripts/diff_golden_arms.py --resample` / `--b-resample`), read the
  failing **item**, then the **answer**.
- **Cost:** full 44 ≈ **$4.76/arm** → ~$9.50 for two arms, ~**$10–12** with resampling. Same shape and roughly
  the same price as the sharding gate ($9.86 all-in). **Owner go-ahead required** (memory
  `gated-opus-run-approval`).

### Done when

- [ ] All three count sites removed; `check_coverage_sync.py` updated to match (area completeness still enforced).
- [ ] The throwaway-row diff above comes back **empty**.
- [ ] Two-arm gate run, owner-approved, result attributed per the variance floor.
- [ ] `landscape_onboarding_runbook.md` §4A table row 2 updated — a local row add is now slice-only.
- [ ] Memory `store-only-vs-served-gate` + `retrieval-sharding-decision` updated with the new rule.
- [ ] **If the gate says the counts were load-bearing** (declines get vaguer, local promises get looser):
      **keep them, revert, and record that in §4A as a measured negative.** That is a real result, not a
      failure — it means the shared block is doing calibration work we didn't know about.

---

## 2. Prereq B — measure what a sprint does to CORE SIZE (the one that could block it)

**This is the prerequisite that matters most, and §1 does nothing for it.**

A local resource whose catchment spans **more than one covered service area renders into CORE**, not into any
slice (`shard_classify.classify_resource` — recall-safe by design). **Today that is 10 rows**, and the
validator prints them on every run:

```
SHARDING — 10 local resource(s) serve >1 area and render into core: loc_oh_athome_hnhb, loc_woodview,
loc_mch_autism_program, loc_dsocwr, loc_cwsds_passport, loc_erinoakkids, loc_kerrys_place,
loc_dso_central_east, loc_ctn_simcoe_york, loc_ysan
```

**The hazard: that number is a function of how much of Ontario we cover.** With 6 areas, few regional bodies
span more than one of them. With ~45 areas, **the 9 DSO regions, the Children's Treatment Centres, the Passport
agencies and the Ontario Health atHome regions each span many covered areas** — so a large share of what is
today slice-local **migrates into core**. Core grows, slices shrink, and the per-area prefix stops being cheap.

### Two thresholds, and only one of them is about this sprint

They are easy to confuse. They measure different things and move in **opposite directions** as we add areas.

| | What it is | Today | Adding local areas… |
|---|---|---|---|
| **Ratio warn — 70%** | core chars ÷ the **whole** rendered Layer 1 (`alpha_context_compact.txt` = core + every slice). A **sharding-effectiveness** signal: the higher it goes, the less sharding buys, because more of the corpus is in the block everyone reads. `SIZE_WARN_CORE_PCT` in `validate_data.py`; the warn text names the cause it watches for — *"fed/prov depth is growing faster than the local tier"*. | **67.2%** (so ~33% is dispersed across the six slices) | **pushes it DOWN.** Every new area adds slice content to the denominator. A 45-area landscape would put this well below 70%. **This threshold is not the sprint's problem.** |
| **Absolute core — ~300K tokens** | the real size of the block every user reads. `retrieval_design.md` §8: core past **~300K tokens reopens agentic retrieval** — i.e. reverses the architecture decision sharding was chosen over. | **235,650 tokens** → **~64K tokens of headroom (~27%)** | **pushes it UP**, via the resource migration above. **This is the sprint's problem.** |

So the sprint makes the *ratio* look better while eating the *absolute* headroom. Measure the absolute.

### The measurement (cheap, do it before committing to the sprint)

Onboard **two or three adjacent regions in a scratch branch — Durham, Waterloo, Niagara are the natural
candidates** — to *crosswalk + shared-regional-bodies depth only* (not full program depth; this is a
measurement, not an onboarding). Then read the validator's size report and record:

- the cross-area resource count (10 → ?), and which rows migrated;
- core size as a % of compact, and in real tokens;
- extrapolate to ~45 areas and compare against the ~300K-token trigger.

### The decision it feeds

If the extrapolation puts core anywhere near the trigger, **the sprint needs a design answer first**, not a
bigger budget. Options to weigh at that point (not decided here): a per-region tier between core and slice;
attaching multiple slices for shared bodies rather than promoting them to core; or accepting the agentic-
retrieval reopen that §8 anticipates. **Do not start a 40-area sprint without this number.**

---

### One more sprint consequence: the full-context arm stops being runnable

The golden gate's control arm is the **whole** compact artifact. That is 358K tokens today. At ~45 areas it
lands near the **~1.18M tokens** §1/§2 of `retrieval_design.md` already projected for all-Ontario full context
— **over Sonnet's 1M window**. So somewhere during the sprint, "full vs sharded" stops being a runnable
comparison, and with it the harness that has validated every context change to date. **That is an input to
prereq §4 (gate design), and it has a deadline attached: the last chance to re-baseline against a full-context
arm is before the corpus outgrows the window.**

---

## 3. Prereq C — locale-collision policy at Ontario scale (decision needed)

Today: **406 tokens over 6 areas · 3 dropped as ambiguous (`clearview`, `sheridan`, `york`) · 43 dropped as
risky bare forms.** The rule is *any token resolving to more than one area is dropped* — **symmetrically**, so
both areas lose it (`landscape_onboarding_runbook.md` Phase A step 6, Phase F step 3).

**At 6 areas, 3 collisions is a rounding error. At 45 areas covering an Ontario full of repeated township and
settlement names, it may not be** — and every drop is a family whose own town's name no longer reaches their
local data.

**Decide before the sprint:** does "drop on ambiguity" remain right at scale, or does an ambiguous token need
to **ask** ("Clearview — the township in Simcoe County, or the Oakville neighbourhood?") instead of silently
routing to core-only? The asymmetry that justifies dropping — a miss is harmless, a false attach is not —
still holds, but a *question* is strictly better than a miss and costs one turn. **Measure first:** build the
matcher over the projected full-Ontario crosswalk and count the collisions before choosing.

---

## 4. Prereq D — gate design for a 40-area sprint (decision needed)

`§4A` already says an onboarding's gate can narrow to **a representative subset plus the new area's scenarios**
as a **judgement about risk**, never a structural guarantee. That judgement was written for onboarding areas
one at a time.

**A sprint breaks the arithmetic**: 40 onboardings × a full-or-near-full gate each is neither affordable nor
useful, and the suite cannot carry representative scenarios for 45 areas. **Decide before the sprint:** the
batching unit (per area? per wave of 5? one gate at the end?), what the representative subset is, and what a
new area must contribute to the suite (today: its scenarios + its locale fixtures — Phase G). Note that
batching areas into one gate also batches the **cold core rewrites** into one deploy, which is the same
discipline `layer1-census` and memory `warmer-cost-discipline` already apply.

---

## 5. Beyond the sprint — the SECOND PROVINCE needs a shard axis that doesn't exist yet

Not a prerequisite of the Ontario sprint. Recorded here because it is the thing that genuinely threatens the
~300K core trigger, and because the sprint's outcome feeds it.

**Today the design has exactly one shard axis: service area.** Everything provincial is **core** — read by
every user, by definition (`shard_classify`: `jurisdiction=provincial_on` → core). That is correct while we
serve one province. It stops being correct at two: an Ontario family would carry British Columbia's entire
provincial tier in their prefix, and vice versa.

**And provincial Ontario is not a rounding error — it is the largest single thing in core:**
**43 of the 70 fed/prov programs are `provincial_on`** (27 federal), plus 9 provincial local-resource rows,
plus most of the requirements, joins and interaction rules, which are Ontario mechanisms (ODSP, Passport,
ACSD, SSAH). A second province added the *current* way — straight into core — would push core through the
~300K trigger quickly, and a third would not be arguable.

**The fix is the cascade we already have, one tier deeper:** federal core (everyone) → **province slice** →
service-area slice → profile → conversation. It obeys the existing invariant (sharing decreases outward,
nothing per-user ahead of a shared breakpoint) and it **shrinks today's core substantially**, since Ontario's
provincial tier would move out of everyone's shared block into an Ontario slice. **That buys back the headroom
this spec is worried about rather than spending it.**

**So the sequencing insight worth holding:** the province axis is not only a new-province problem. It is also
the most direct answer to core-size pressure from the Ontario sprint, and `landscape_onboarding_runbook.md` §7
already records the prerequisite that `service_area_of()` / `AREA_PREFIXES` are Ontario-specific and must be
generalised first. **If prereq §2's measurement comes back tight, evaluate the province axis as the response —
before considering the agentic-retrieval reopen in `retrieval_design.md` §8.**

---

## Sequencing summary

1. **§2 first** (measure core growth) — it is the only one that can say *don't run the sprint in this shape*.
2. **§1** (counts out of core) — cheap to validate now, expensive to validate later, pays back across the
   whole post-sprint workload. Owner-gated, ~$10–12, its own clean arm.
3. **§3 and §4** (policy decisions) — settle before the first sprint area, not during.
4. **Then the sprint**, running `landscape_onboarding_runbook.md` §4 per area with §4A governing gate scope.

§1 and §2 are independent and can run in either order or in parallel; §2 is listed first because it is the one
that can change the plan.

---

## Related

- `landscape_onboarding_runbook.md` §4A — the gate-scope rule this spec would amend (row 2).
- `notes/retrieval_design.md` §8 (revisit triggers), §10.5–§10.6 (the measurements behind §0).
- `scripts/shard_classify.py` — the authoritative classification rules, incl. the cross-area resource rule in §2.
- `notes/roadmap.md` parking lot — the shorter form of §1.
- Memories: `ontario-expansion-prereqs`, `retrieval-sharding-decision`, `store-only-vs-served-gate`,
  `golden-suite-variance-floor`, `gated-opus-run-approval`, `feedback-clean-eval-loop`, `warmer-cost-discipline`.
