---
name: faster-operating-model
description: "Owner directive — move faster by default. Autonomy mandate + 3 real stop points; spec-then-execute; parallelize fan-out; batch gates; terse execution reporting. Keep verification, cut process."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e48f31bc-5eac-4da4-bd34-14933591e0e9
  modified: 2026-08-06T20:48:28.996Z
---

**Owner directive (2026-08-06): we move too slowly; default to speed.** The slowness was **process, not the model and not the verification** — per-step approval cadence, serial execution, and verbose mid-execution reports.

**Why:** the verification (validate_data / regenerate / source-check / golden gate) is the moat and catches real bugs (CRLF slips, stale-figure propagation, recall regressions) — **keep all of it.** Cut the **process wrapper** around it.

**How to apply:**
- **Autonomy mandate.** For well-specified, contained work (outcome is known, and the gates still catch the dangerous error class), execute the whole milestone end-to-end and report **once**. Do not check in per step.
- **The only real stop points:** (1) a **paid golden run** (approve + spend estimate first), (2) a **production push / anything outward-facing** (confirm exactly what goes live), (3) a **genuine judgment call / scope fork / ambiguity**. Everything else — validate, regenerate, wave-by-wave building, URL checks, local commits — just do it.
- **Spec-then-execute.** Front-load only the questions that actually change the implementation → get answers → execute autonomously to the stop points → one review. Do **not** interleave spec + execution + approval (that was the main drag).
- **Parallelize fan-out.** Use concurrent subagents or a **Workflow** for embarrassingly-parallel work (onboard N regions, verify N programs, multi-source research). A strong orchestrator directing cheap workers is the advisor/orchestrator pattern applied to the *build* — the runbook already endorses parallel research agents.
- **Batch the gates.** Stage a whole milestone locally → one golden run + one push (the Option-B pattern used for the census batch).
- **Terse execution reporting;** deep write-ups only at the stop points.

Money spent building is small vs. the value — **spend a bit more (parallel agents, compute) to go much faster.** The eval gate is what makes speed safe (*Efficiency gated on Legibility*, [[outcome-map-decision-spine]]). Reversible, well-specified work → run free; irreversible/paid/outward-facing → the three stop points.
