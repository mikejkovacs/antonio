# York Region — BUILD VERIFICATION (W0 Part 2)

**Verified live 2026-08-20.** Every URL recorded below was loaded on 2026-08-20 by the agent that
records it; the status is today's status, not the sweep's. Where a fact moved between the sweep
(2026-08-19) and today, the move is stated, not smoothed over.

Scope: every `SHIP` candidate in `notes/w0p2_pool/york/york_pool.csv` plus every candidate re-marked
`SHIP → NEEDS-VERIFICATION` on registry-only currency, taken to the six-test bar; the correction
specs the build applies to carried rows; and York's four undispositioned grid cells.

**This file does not edit `data/`, prompts or scripts.** It is a build-ready spec.

---

## 0. Register state as read (timestamped — the standing rule)

| fact | value | when checked |
|---|---|---|
| `york_pool.csv` rows | **353** (Y001–Y353), 17 fields each, parses clean | 2026-08-20 08:52 |
| CSV last modified on disk | **2026-08-19 21:04:43** — unchanged since the dossier commit | 2026-08-20 08:52 |
| `git status` | clean but for an unrelated `landscape_onboarding_runbook.md` edit | 2026-08-20 08:52 |
| **the final fold (Y354+)** | **NOT LANDED.** No critic-3 record, no `14_axes_n1n3` record and no `15/16 Z1–Z2` record has an id in the register. | 2026-08-20 08:52 |
| SHIP | **98** (the brief said 96) | 2026-08-20 |
| re-marked registry-currency rows | **35** (the brief and the summary say 29; critic #3 C3-7 already measured 35) | 2026-08-20 |

*(sections filled in per batch below — early-write, commit per batch)*

## Verdict summary

*(pending — written when the last batch lands)*
