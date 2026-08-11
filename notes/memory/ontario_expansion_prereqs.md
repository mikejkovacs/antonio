---
name: ontario-expansion-prereqs
description: Before the Ontario-wide local-area sprint, four prerequisites must be settled — spec at notes/spec_ontario_expansion_prereqs.md. Core-growth measurement can block the sprint; counts-out-of-core is cheap now, expensive later.
metadata:
  node_type: memory
  type: project
---

**Owner intent (2026-08-11): a future sprint takes the local tier from 6 Service System Managers to most or
all of Ontario's ~45.** Not scheduled. Before it starts, read
**`notes/spec_ontario_expansion_prereqs.md`** — the four prerequisites and the order to take them.

**The correction the spec exists to hold onto.** Removing the derived row counts from the shared core makes
**adding a row to an area we already cover** slice-only. It does **NOT** make **onboarding a new area**
slice-only, and that cannot be fixed: the area LIST and its municipalities must stay in core, because a family
whose area has no slice sees only core and the model must be able to answer "do you cover Ottawa?" — without
the list it can't tell "no local data for Ottawa" from "none for Markham either". **So every new-area
onboarding rewrites core and carries a full gate, before and after this work.** Measured 2026-08-11 by
appending a dummy Hamilton row and diffing the built core: a local row add moves exactly three counts (schema
summary `programs (N rows)`, the COVERAGE INDEX per-area count, and three hand-written Scope phrases
`check_coverage_sync.py` blocks the build over) — **all three must go, or nothing narrows.**

**The four prereqs, in order:**

1. **§2 FIRST — measure core growth (the one that can block the sprint).** A local resource spanning >1
   *covered* area renders into CORE, not a slice. **10 rows today**; at ~45 areas the DSO regions, CTCs,
   Passport agencies and OH atHome regions each span many covered areas, so a large share of today's slice-local
   data **migrates into core**. Core is already 67.2% of the compact artifact (warn >70%), and
   `retrieval_design.md` §8 says core past ~300K tokens reopens agentic retrieval — i.e. reverses the
   architecture sharding was chosen over. Measure it by onboarding Durham/Waterloo/Niagara to crosswalk +
   shared-bodies depth on a scratch branch and reading the validator's size report. **Do not start a 40-area
   sprint without this number.**
2. **§1 — take the derived counts out of core.** Worth doing **before** the sprint, but for the right reasons:
   it is cheap to validate against 6 areas and a 44-scenario suite and expensive against 45; it removes a
   recurring "fix three prose phrases or the build fails" step; and the payback lands post-sprint, when the
   workload becomes census/refresh/corrections across 45 areas — exactly the class it converts from full gate
   to slice-only. Own clean arm, two arms, ~$10–12, owner-gated. **If the gate shows the counts were
   calibrating the model's local promises, keep them and record the measured negative.**
3. **§3 — locale-collision policy at scale.** Ambiguous tokens are dropped **symmetrically** (both areas lose
   the name). 3 collisions at 6 areas; unknown at 45. Decide whether "drop" should become "ask which one".
4. **§4 — gate design for a sprint.** 40 × a near-full gate is not affordable; the suite can't carry
   representative scenarios for 45 areas. Settle the batching unit before the first area.

**How to apply.** The `layer1-onboard-area` skill points here, so a request to add an area surfaces it. For a
**single** area, run the runbook normally — these prereqs govern the **sprint**, not one-off onboardings.
Related: [[landscape-onboarding-runbook-plan]], [[retrieval-sharding-decision]], [[store-only-vs-served-gate]],
[[golden-suite-variance-floor]], [[gated-opus-run-approval]], [[warmer-cost-discipline]].
