---
name: expansion-research-cost
description: "The Ontario expansion's dominant cost is RESEARCH, not golden runs — 71M effective tokens for one area. E0d then measured cheap finders VIABLE (2.83x yield at 0.57x tool calls) but not yet adopted."
metadata:
  node_type: memory
  type: project
---

**The expansion plan's spend forecast was wrong by ~30×, and the error was structural, not arithmetic: it
counted only PAID GOLDEN RUNS.** Golden gates are ~$85 across the whole 47-area sprint. The research is where
the money goes, and until 2026-08-12 nobody had measured it.

**MEASURED (session E0c, one area, blind, to convergence-attempted depth) — from the session transcripts,
effective tokens weighted cache-read 0.1× / cache-write 2× / output 5×:**

| | |
|---|---|
| Effective tokens | **71.1M** for ONE area |
| Agents | **25** — 12 launched by the executor, **13 the agents spawned themselves** |
| Tool calls | 2,715, of which **1,977 web fetches** |
| Split | research agents **74%** · orchestrator **25%** · adversarial critic **1.5%** |
| Mechanism | **~89% of agent cost is INPUT.** About half of everything is agents *re-reading* pages they already fetched. Only 9% is generation |

**Three non-obvious facts that should change how a session is designed:**

1. **The critic is almost free (1.5%) and produced 7 of the run's new findings.** It is the last thing to
   downgrade, not the first. Frontier capability belongs where judgment concentrates — the existing model
   assignment rule was right and is now priced.
2. **Unobserved fan-out was a quarter of the run.** Finder agents spawned their own sub-hunts, two of those
   spawned helpers in turn, and the tree ran three levels deep with no visibility into the bottom two. Yield
   was wildly uneven. Bounded in runbook v1.10 — ≤2 sub-agents, one level, distinct source class, declared
   and reported, **model named explicitly** (a sub-agent may inherit the SESSION model, not its parent's, so
   a cheap agent can silently spawn expensive helpers).
3. **Cost tracks context size × number of steps, not model cleverness.** Every page an agent fetches stays in
   its context and is re-read at every subsequent step; long agents carried 90–170K and re-read it across
   100–170 steps. **Shorter, more focused agents that extract and discard are cheaper without looking at less.**

**OWNER DECISION (2026-08-12): pace the cost, do not cut the depth.** Usage-plan upgrade + overage off,
sessions stopping at the limit and resuming — converting money into wall-clock. The reasoning is measured,
not cautious: **Halton had been through three passes before E0c and still yielded ~40 gaps**, and E0c
measured three *false absences* produced by thinner method. See [[layer1-comprehensiveness-model]].

**Free levers taken regardless** (none changes what gets looked at): bounded fan-out · the orchestrator
working from persisted findings files instead of holding every report in context · capped report verbosity ·
the national/provincial funder register built **once** province-wide rather than per area (~10% — and only
that genuinely invariant slice; the local-funder sweep must stay per-area, because local chapters, their
actual offers, and the *absences* are area-specific facts a province-wide pass cannot produce).

**ANSWERED — session E0d, 2026-08-13: cheap finders are VIABLE, on one sample. NOT yet adopted.**
Sonnet-5 finders + capped declared fan-out + fetch-persistence, same blind Halton fixture, same 12 briefs:
**known rows 25/25 (identical to E0c)**, and **102 adjudicated-shippable novel finds against E0c's 36 = 2.83×**,
at **1,547 research tool calls against E0c's 2,715 (0.57×)** — ~5× the shippable finds per tool call.
Yield was scored by **blind pooled adjudication**: all 286 items from both arms shuffled, blinded and ruled
by four judges who did not know the arms. Full record `notes/e0d_results.md`.

**Three things to carry, because each is a trap the next session could fall into:**

1. **Do NOT compare tool calls or harness token counts to the 71.1M above.** That figure is *weighted*
   effective tokens (cache-read 0.1× / write 2× / output 5×); the harness reports on a different basis.
   E0d deliberately claims no token ratio. Tool calls are the comparable unit.
2. **The precision gap (E0c 92.3% vs E0d 41.3%) is a CURATION artifact, not noise.** E0c's 39 items were
   curated-to-shippable by its executor; E0d's 247 were deliberately uncurated so blind judges could rule
   scope themselves. Only the shippable COUNTS are comparable, and 2.83× is an **upper bound** — E0c's
   discarded candidates were never adjudicated. The conclusion survives doubling E0c's count.
3. **Lever attribution corrected: the ≤2 fan-out cap barely binds.** 12 finders → 16 sub-agents, against
   E0c's 12 → 13. **It is the ONE-LEVEL rule that bounds cost**, because E0c's unobserved 25% came from
   three-level recursion, not from top-level breadth. Fetch-persistence worked and did not lose cross-report
   connections (791 digests persisted), but finders need telling to read their own sub-agents' files back.

**The one regression: alias tokens 11/28 vs E0c's 28/28** — diagnosed as **brief-fit, not capability**. The
brief says "historic villages, hamlets and well-known *neighbourhoods*"; E0c served the neighbourhood reading,
E0d the historic one. Fix the instruction before any wave runs this config. See [[ontario-expansion-prereqs]].

**Before adopting: a second sample, on a DIFFERENT area, run SEQUENTIALLY.** One sample cannot separate
configuration from run-to-run variance ([[golden-suite-variance-floor]]), and E0d's own over-parallelisation
produced sub-agent-limit, WebSearch and Chrome-tab contention — all of which *suppressed* the cheap arm.
The critic remains **unmeasured** on this fixture (Fable 529'd four times; an Opus substitute ran and its
finds are excluded from both arms), so **there is no convergence evidence from this run**.

Related: [[golden-suite-variance-floor]], [[sonnet5-solo-golden-eval]],
[[gated-opus-run-approval]] (which governs golden runs only — this memory governs the research spend).
