---
name: cost-to-serve-efficiency-plan
description: Cost-to-serve blocks broad sharing. Sonnet swap DONE (0.40×); sharding DONE. Per-query retrieval MEASURED AND NOT BUILT (R1, 2026-08-20) — it buys 27% of served bytes and COSTS more per turn; the real trigger is core past ~300K, not slice size. The Efficiency foundation.
metadata: 
  node_type: memory
  type: project
  originSessionId: e48f31bc-5eac-4da4-bd34-14933591e0e9
  modified: 2026-08-06T20:49:21.842Z
---

Cost-to-serve is the blocker to sharing Antonio broadly. It's **~96% INPUT tokens** — a ~232K-token Layer 1 prefix sent every turn, and *growing* as we onboard the rest of Ontario. This is the **Efficiency foundation** ([[outcome-map-decision-spine]]). Target: **cut cost 60–80%+** so it's sustainable at scale. (Started 2026-08-06.)

**Two multiplying levers (both hit the 96%-input cost):**
1. **Retrieval / RAG (F1) — the dominant lever.** Send only the slice a query touches, not the whole prefix. Cuts token *count*; the only thing that scales as Layer 1 grows (can't cache your way out of a 500K prefix on cold first-touches, which is most of a shared audience).
2. **Model swap Opus 4.8 → Sonnet 5.** Cuts input *price* (Sonnet input ≈ ⅓–⅕ of Opus). RAG × Sonnet **multiply** → plausibly 75–90%.

**The Advisor Strategy** (real Anthropic pattern, ~Apr 2026; `advisor_20260301` tool): a cheap executor (Sonnet/Haiku) consults a stronger advisor (Opus/Fable) only at hard moments, within one API call. It's tuned for **agentic multi-step** tasks; **our shape is single-turn reasoning over a big context**, so for us the advisor is a **quality backstop, not a cost lever** (it can *add* input cost by feeding a second model the context). **Decision: test Sonnet-5 SOLO first; add the advisor only if the eval shows solo fails the hard multi-hop.**

**Sequence (next thread = experiment + design, NOT full build):**
1. **Sonnet-5-solo golden eval** — cheap (~$4), decisive. Pass rate esp. on the proactivity / multi-hop scenarios + cost. Settles the model + advisor question before building anything.
2. **Retrieval design (recall-first).** Retrieve on the **person's situation** (age / diagnosis / income / locale / life-stage), NOT the query text (query-similarity fetches what they *asked*, misses the applicable-but-unasked — our differentiator). **Deterministic structured filter** on the eligibility gates (age/dx/geography/means-test) = lossless recall — our structured data is the superpower over prose RAG. **Traverse the explicit joins/cascade** (interactions/gateways) so the non-obvious multi-hop is a *graph edge*, not a lucky model glance. Small semantic top-k for the fuzzy residual. Result: a **small + high-recall** fetch (a typical family is structurally eligible for ~20–30 of 151, not all). Seam = `assembleSystemPrompt()` in `web/lib/context.ts`.
3. **Silent-regression guard (the safety net).** Golden diff: run each scenario **full-context (ground-truth recall) vs retrieval-context**, diff the surfaced programs; any drop = a caught recall miss; the proactivity scenarios (CCC / cascade / credential-hop) are the canary. **Don't ship until retrieval recall matches full-context.** (*Efficiency gated on Legibility.*)
4. **Conditional production-swap plan** (if Sonnet-5-solo passes): swap production **and** the golden default *together* (clean-eval rule: same model in + out, [[model-and-runtime-config]]), re-baseline the golden corpus on Sonnet-5, canary rollout + cost monitoring.
5. **Instrumentation — two tracks:** (a) **aggregate cost telemetry** (cost/query, cache-hit, retrieval-recall) for sustainability; (b) **Level-1 anonymous persistent visitor ID** for measurement (distinct people, return visits, cost-per-user) — a MEASUREMENT key, **explicitly NOT profile persistence**: it's Legibility, not the Layer-2 "earned profile," so each session is still a blank slate for the user (we don't replay "7yo autistic son"). Level-2 email/magic-link is an optional later step-up; Level-3 full accounts only for Layer 2.

**Near-term product milestones the owner knows cold** (deliver fast via [[faster-operating-model]]): all Ontario local regions · retrieval · model swap · PDF-upload form-help (the GET wedge). See [[future-roadmap-doc]] (F1 RAG, F8 fine-tune, F17 vSLM arc).

**STATUS 2026-08-20: steps 1 + 4 DONE (Sonnet swap live, [[sonnet5-solo-golden-eval]]); sharding DONE ([[retrieval-sharding-decision]]); steps 2 + 3 are now SESSION R1** — owner decided retrieval ships BEFORE W1, forced by W0's tier-2 shelf (~193 verified items against the 80K slice ceilings; three slices at 82–84% of fail). The paste-ready R1 block in `notes/ontario_expansion_plan.md` supersedes this file's sequence for execution: full-vs-retrieval diff on the 70-scenario suite, proactivity the bar, budgets stay until green, the shelf ships behind it. See [[ontario-expansion-prereqs]].

## ⚠ STATUS 2026-08-20 (session R1) — RETRIEVAL WAS MEASURED AND DELIBERATELY NOT BUILT

**This supersedes the paragraph above and the R1 block's step 1.** Owner decision, taken on R1's
measurement rather than on the plan: **do not build per-query retrieval now.** Canonical write-ups:
`notes/r1_retrieval_decision_brief.md` and `notes/retrieval_design.md` §11.

Three measured findings, all against the live build with `count_tokens`, not chars/4:

1. **The upside is 27% of served bytes, not the order-of-magnitude this file assumed.** Anything that
   survives [[proactivity-is-the-product]] must keep the whole INDEX in context, so only operational
   DEPTH can move behind a fetch — and depth is 33–41% of a slice (measured per area) and 25% of core.
   Best case 303K → ~220K. Step 2's "a typical family is structurally eligible for ~20–30 of 151" was
   the right instinct about the data and the wrong instinct about what we are allowed to withhold.
2. **It costs MORE per warm turn: $0.088 vs $0.061.** The second model pass re-reads the cached
   prefix, and that read is larger than everything the split removed. [[retrieval-cache-interaction]]
   re-measured at today's sizes and Sonnet prices, landing exactly as it did on 2026-08-07.
3. **The thing forcing it was a constant we chose.** The 80K slice / 350K prefix budgets were a
   declared REASONED raise in W0 on one measurement, and no gate had ever tested them — while the
   golden suite's full-context arm serves **576,019 real tokens** as designated ground-truth recall,
   63% larger than the worst prefix the shelf could produce.

**So R1 raised the budgets as its declared change, shipped the ~193-item shelf, and put all three
questions on one three-arm gate** (control 303K · treatment ~354K · full ~640K). If the treatment
degrades against either, the budgets come back down and per-query retrieval inside a slice is due —
with a number behind it instead of an assumption.

**The go-forward trigger is now specific, and it is NOT slice size.** `retrieval_design.md` §8's "50K
per slice" is retired (every completed area crossed it, and the crossing was about depth modelling).
The live trigger is **core past ~300K from federal/provincial depth** — core is at 236,038 — and §11.1
names where that build should aim: the requirements + evidence_types + joins block, 59,014 tokens and
25% of core, is the one genuinely index-and-fetch-shaped thing in the prefix.

**Still outstanding from this plan:** step 5(b), the Level-1 anonymous visitor ID. Nothing else here
is queued.
