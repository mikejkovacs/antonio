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

**The register moved under this file while it was being written. Both states are recorded, because a
verification file that hides its own staleness is the exact defect this wave keeps measuring.**

| fact | at 2026-08-20 **08:52** (batch 1 launch) | at 2026-08-20 **09:04** (re-derived) |
|---|---|---|
| `york_pool.csv` rows | **353** (Y001–Y353) | **394** (Y001–Y394) |
| last modified | 2026-08-19 21:04:43 | **2026-08-20 09:01:24** (commit `9b4a967`) |
| SHIP | **98** | **112** |
| NEEDS-VERIFICATION | 127 | 133 |
| ABSENCE · DEPTH · OUT-OF-SCOPE · PHONE | 56 · 38 · 20 · 14 | 65 · 45 · 24 · 15 |
| re-marked registry-currency rows | **35** | **35** |

**Two count corrections to the brief, both re-derived from disk, neither inherited.** The brief
said *96 SHIP* and *29 registry-currency re-marks*; the register held **98** and **35** at batch-1
launch. The 35-vs-29 gap is not new — critic #3's C3-7 measured it and called the 29 *"already
folklore"*: six later fold-ins applied the rule prospectively. **State the rule by evidence CLASS —
"registry-date-only ⇒ NEEDS-VERIFICATION, no exceptions, count irrelevant" — or the next agent
reconciles numbers instead of evidence.**

### ⚠ The tail is a PARTIAL fold, and the hand-off says otherwise

The hand-off describes the register as *"complete at Y394"*, with the tail comprising *"critic-3
finds, the 14_axes_n1n3 records … and the 15/16 Z1-Z2 records incl. CTN Family Fund and the
FTEB-gone correction."* **Re-derived on disk at 09:04:04 rather than repeated:**

- All **41** tail rows (Y354–Y394) carry modality **`14_axes_n1n3`**.
- **No row anywhere in the 394 carries a `15_` or `16_` modality.**
- Name/rationale greps: *"Vulnerable Person"* → **1 hit, and it is Y269's rationale** — the unworked
  lead critic #3 named, not a record. *"Lifesaver"* → the same Y269. *"Vaughan Fire"*, *"Vision
  Loss"*, *"VLRC"*, *"FTEB"* → **0**.

**So the `14` fold landed and the `15/16` fold did not.** The Z1/Z2 material — York Regional Police
Vulnerable Person Registry, YRP Project Lifesaver, Vaughan Fire and Rescue's *separate* municipal
registry, Vision Loss Rehabilitation Canada's Newmarket office, and finder 16's OW-benefit
corrections (the quietly-ended FTEB, the CTN family fund) — **has no register id and must be read
from `15_critic3.md` §3 and `00_corrections_16_axes.md` directly.** It is listed as residue at the
end of this file so that no one inherits the gap.

**This is the second PRESENCE-asserting instance of the stale-disk-claim pattern in the York
record** (critic #3's C3-6 was the first, and named it as the worse direction, *"because it tells
readers they may skip the source file"*). Recorded, not worked around.

*(sections filled in per batch below — early-write, commit per batch)*

## Verdict summary

*(pending — written when the last batch lands)*
