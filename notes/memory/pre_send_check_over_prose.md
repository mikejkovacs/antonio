---
name: pre-send-check-over-prose
description: "For a stubborn model behavior/tic, reach for a pre-send mechanical self-check (scan-and-delete), not another paragraph of explanation. Mechanism beats persuasion — for now."
metadata:
  type: feedback
---

When the model has a **stubborn, recurring behavior** (a voice tic, a habit) that an explanatory prompt rule
hasn't fixed, reach for a **pre-send mechanical self-check** — *"before sending, scan your draft for X and
delete/fix it"* — **not more explanatory prose** about why X is bad.

**Why — mechanism beats persuasion.** A procedural step the model *executes* (like a lint pass) outperforms a rule
it has to be *persuaded* by. Two confirmations in this project:
- **Acronym scan:** "before sending, scan for these acronyms and confirm Full Name (ACRONYM)" drove ID-leaks to
  **0**, where just *saying* "spell out acronyms" didn't.
- **VC-4 honest-tic:** the v0.7.3 *explanatory ban* (banned-phrases list + the reasoning) **raised** prevalence
  12% → 32%; a v0.8.1 *pre-send scan-and-delete* check **halved** it to 15% (`voice_calibration_log.md` VC-4).
- **Opening-register scan (v0.9.1, 2026-06-24):** a *third* pre-send scan — for the emotional-mirror opener
  ("you're holding a lot," "I can only imagine") — **worked on its first run: 0/41**, the desired situation-and-pivot
  shape landing verbatim. A *new* behavior caught cleanly by a scan from the start (vs. the honest-tic, where prose
  came first and entrenched it). Suggests: reach for the scan **first** on a stubborn behavior, before prose has a
  chance to entrench the wrong pattern.

**Scope / shelf-life — this is a *for-now* tactic in the prompt-architecture era.** It has a ceiling: even the
mechanism left a ~15% residual, because a deep tic is partly a *weights* problem, not a prompt one. As the
architecture moves to **fine-tuning (F8) / a dedicated vSLM (F17)**, the last-mile fix shifts to corpus
down-weighting / weights, and this tactic may matter less — revisit then. Pairs with [[prompt-iteration-ceiling]]
(explanatory prose has diminishing returns on deep behaviors); the residual routes to F8 per [[future-roadmap-doc]].
