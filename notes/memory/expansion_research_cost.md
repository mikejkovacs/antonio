---
name: expansion-research-cost
description: "The Ontario expansion's dominant cost is RESEARCH tokens, not golden runs — measured 71M effective tokens for one area. Where it goes, and the levers that don't cost quality."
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

**OPEN — being measured in session E0d:** whether finder agents run as well on a cheaper tier. Not assumed
either way, and the scoring trap is written into the block: **the answer-key rows are saturated (~4 modalities
found each) and have almost no discriminating power; the gap finds averaged ~1.1 modalities each.** Score on
gap-find overlap, not on recovery. Related: [[golden-suite-variance-floor]], [[sonnet5-solo-golden-eval]],
[[gated-opus-run-approval]] (which governs golden runs only — this memory governs the research spend).
