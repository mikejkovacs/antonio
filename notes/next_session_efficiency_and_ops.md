# Handoff prompt — Efficiency (cost-to-serve) + the faster operating model

> **STATUS 2026-08-10 — the model half of this plan is DONE.** Shipped `claude-sonnet-5`, **thinking OFF**,
> `max_tokens` 16000 (memory `model-and-runtime-config`). Cost-to-serve is now **0.40×** Opus: warm turn
> $0.083, cold write $0.91 (was $0.205 / $2.24). Retrieval is **NOT** built — Sessions 2–3 of
> `notes/next_session_swap_then_sharding.md` are outstanding, and its remaining value is mostly
> cold-write amortization rather than per-token savings. Any model/thinking reference below predates the
> swap; treat `model-and-runtime-config` as canonical. NB the served prefix is **358K real tokens**, not
> the ~232K chars/4 figure used in the cost maths here.

*Paste the block below to kick off the next thread. It also lives here for reference.*

---

You're picking up **Antonio** (this repo). The mission for this thread: **drive down cost-to-serve so we can share the product broadly.** The product works in the wild; the blocker to scaling is that we send the whole Layer 1 prefix (~232K tokens, ~96% of cost is input) on every turn, and it grows as we onboard more of Ontario.

## First, ground yourself (don't work from recall)
Your project memory loads automatically — lean on it, especially **cost-to-serve-efficiency-plan**, **faster-operating-model**, and **outcome-map-decision-spine**. Then skim, as needed: `notes/outcome_map.md` (the decision spine), `notes/roadmap.md` (F1 RAG, F8), `web/lib/context.ts` (`assembleSystemPrompt()` — the retrieval seam), `scripts/run_golden_tests.py` + `scripts/golden_scenarios.py` + `scripts/golden_assertions.py` (the eval harness), and `scripts/build_alpha_context.py` (how the served prefix is assembled). Current state: **Layer 1 = 151 programs / 6 local areas** (Hamilton, Toronto, Peel, Halton, York, Simcoe); model = `claude-opus-4-8`; last full golden run 2026-08-06 was clean (0 content regressions, ~$11.95, 44 scenarios).

## Operating model — MOVE FAST (this is a directive, not a suggestion)
The prior thread was too slow because of *process*, not the model or the verification. **Keep every verification step** (validate_data, regenerate_artifacts, source-checking, the golden gate — that's the moat and it catches real bugs). **Cut the process wrapper:**
- **Autonomy mandate.** For well-specified, contained work, execute the whole milestone end-to-end and report **once**. Do not check in per step.
- **The ONLY stop points that warrant a pause:** (1) a **paid golden run** (get go-ahead + a spend estimate first), (2) a **production push / anything outward-facing** (confirm what goes live), (3) a **genuine judgment call / scope fork / ambiguity**. Everything else — validate, regenerate, building, URL checks, local commits — just do it.
- **Spec-then-execute.** Ask only the questions that actually change the implementation, get answers, then execute autonomously to the stop points. Don't interleave spec + execution + approval.
- **Parallelize fan-out** with concurrent subagents or a **Workflow** (e.g. onboarding regions, verifying many programs, multi-source research).
- **Batch the gates** (stage a whole milestone locally → one golden run + one push).
- **Terse execution reporting;** deep write-ups only at the stop points.
- Spending a bit more to go faster is explicitly fine.

## This thread = EXPERIMENT + DESIGN (produce evidence + a plan), not the full build
Deliver, in order:

**1. Sonnet-5-solo golden eval (do this first — cheap, decisive).**
Run the existing golden suite on **`claude-sonnet-5` solo**, same full context. Report pass rate — *especially the proactivity / multi-hop scenarios* (CCC surfacing, the DTC cascade, the credential multi-hop) — and cost vs. the Opus baseline. This settles the model question and the advisor question:
- If solo passes clean → big cheap win; **no advisor needed.**
- If it fails specific hard scenarios → test **Sonnet-5 + Opus advisor** (the Advisor Strategy, `advisor_20260301` tool) on just those, and compare.
(The paid run is stop-point #1 — estimate + go-ahead first. It's ~a few dollars.)

**2. Retrieval design (recall-first) — the dominant cost lever.**
Design (don't necessarily build yet) retrieval at the `assembleSystemPrompt()` seam. Principles:
- Retrieve on the **person's situation** (age / diagnosis / income / locale / life-stage), **not** the query text.
- **Deterministic structured filter** on the eligibility gates (age/dx/geography/means-test) → lossless recall (our structured data is the advantage over prose RAG).
- **Traverse the explicit joins/cascade** (`program_interactions`, `gateway_program_id`) so the non-obvious multi-hop comes along as a graph edge, not a lucky glance.
- Small semantic top-k for the fuzzy residual. Net: a **small + high-recall** fetch.
- **The silent-regression guard:** a golden diff — run each scenario **full-context (ground-truth recall) vs retrieval-context**, diff the surfaced programs; the proactivity scenarios are the canary; **don't ship retrieval until recall matches full-context.**

**3. Conditional production-swap plan** (if the Sonnet-5-solo eval passes): swap production **and** the golden default *together* (clean-eval rule: same model in + out), re-baseline the golden corpus on Sonnet-5, canary rollout + cost monitoring. Write the mini-plan; execute the swap only with a stop-point-#2 confirmation.

**4. Instrumentation — two tracks:**
- **Aggregate cost telemetry** (cost/query, cache-hit rate, retrieval recall) → proves sustainability.
- **Level-1 anonymous persistent visitor ID** on the Neon log write → distinct people, return visits, cost-per-user. This is a **measurement key, explicitly NOT profile persistence** (each session stays a blank slate for the user; we don't replay their prior facts). Level-2 email/magic-link is an optional later step-up.

## Framing
This is the **Efficiency + Legibility foundations** from the outcome map, and it's gated on the principle *Efficiency doesn't ship until the eval proves it (Legibility)*. Downstream product milestones the owner knows cold and wants delivered fast under this operating model: **all Ontario local regions · retrieval · model swap · PDF-upload form-help (the GET wedge).**

**Start by** proposing a tight spec for step 1 (the Sonnet-5-solo eval) — the couple of decisions you need (e.g. run the full 44 or an affected subset; how to score the proactivity canary) — then, on go-ahead for the paid run, execute.
