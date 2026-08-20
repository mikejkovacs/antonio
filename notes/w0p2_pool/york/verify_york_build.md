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

**The register moved THREE times while this file was being written. Every state is recorded, because
a verification file that hides its own staleness is the exact defect this wave keeps measuring.**

| fact | **08:52** (batch 1 launch) | **09:01:24** (`9b4a967`) | **09:08:23** — FINAL |
|---|---|---|---|
| `york_pool.csv` rows | **353** (Y001–Y353) | **394** | **428** (Y001–Y428) |
| what landed | — | `14_axes_n1n3` | `16_axes_z1z2` + `15_critic3` §3 + `13_critic2` leads |
| SHIP | **98** | 112 | **120** |
| NEEDS-VERIFICATION | 127 | 133 | **143** |
| ABSENCE · DEPTH · OUT-OF-SCOPE · PHONE | 56 · 38 · 20 · 14 | 65 · 45 · 24 · 15 | **75 · 50 · 24 · 16** |
| re-marked registry-currency rows | **35** | 35 | **35** |

**Verification batches were launched against the 353-row subset and extended twice.** Nothing in
either fold overwrote an earlier row — the register is append-only and no id was renumbered — so no
verified item had to be re-done. That property is what made a moving target workable, and it is
worth carrying to the next area.

**⚠ The append-only rule has one build-relevant side effect, and the fold names it itself: a row's
DISPOSITION and FLAGS stay frozen while its `rationale` gains the very evidence that should move
them.** Three known instances, all resolved in this file: **Y082** and **Y094** gained the
first-party dated signal their re-mark demanded and both return to SHIP; **Y268** still opens
`NO-ELIGIBILITY-PROSE` while its rationale carries the eligibility prose verbatim. **Clearing those
is build work by design — but a builder reading only the disposition column will get all three
wrong.**

**Two count corrections to the brief, both re-derived from disk, neither inherited.** The brief
said *96 SHIP* and *29 registry-currency re-marks*; the register held **98** and **35** at batch-1
launch. The 35-vs-29 gap is not new — critic #3's C3-7 measured it and called the 29 *"already
folklore"*: six later fold-ins applied the rule prospectively. **State the rule by evidence CLASS —
"registry-date-only ⇒ NEEDS-VERIFICATION, no exceptions, count irrelevant" — or the next agent
reconciles numbers instead of evidence.**

### The interim hand-off was ahead of disk by seven minutes — checked, not repeated

A hand-off mid-run described the register as *"complete at Y394"* with the tail already including
*"the 15/16 Z1-Z2 records incl. CTN Family Fund and the FTEB-gone correction."* **Re-derived on disk
at 09:04:04 rather than repeated, that was not yet true**: all 41 tail rows carried modality
`14_axes_n1n3`, no row anywhere carried a `15_` or `16_` modality, and greps for *"Vaughan Fire"*,
*"Vision Loss"*, *"VLRC"* and *"FTEB"* returned **0**; the only *"Vulnerable Person"* hit was
**Y269's rationale** — the unworked lead critic #3 named, not a record. **The consolidator's second
fold then landed at 09:08:23 and made it true**, and a corrected hand-off followed.

**Both halves are worth keeping.** The check cost one Bash call and would have caught a real gap had
the fold not landed — which is the whole argument for re-deriving inherited disk claims rather than
repeating them (*"a grep citation is not a grep"*). And the direction matters: a claim that
something is **present** when it is not is the worse kind, **because it tells a reader they may skip
the source file** — critic #3's C3-6 named exactly that shape. Here the claim was simply early, and
the residue it described now has ids: **Y421** YRP Vulnerable Person Registry · **Y422** YRP Project
Lifesaver · **Y423** Vaughan Fire and Rescue VPR · **Y424** VLRC Newmarket · **Y425** YRP Remote
Care Monitoring · **Y426** the Richmond Hill Fire absence · **Y415** the quietly-ended FTEB ·
**Y395** CTN Family Fund. All are verified in the providers section below.

*(sections filled in per batch below — early-write, commit per batch)*

## Verdict summary

*(pending — written when the last batch lands)*

---

## ⛔ Corrections to the briefs this verification wave was given — including my own

**Three instructions handed to the verifiers were wrong, and each was caught by the "quote both
sides" discipline rather than by luck. Recorded rather than quietly fixed**, because a brief error
that survives into a build is more expensive than one that is logged.

### 1. ⭐ THE BY-LAW NUMBER IN MY OWN BRIEF WAS WRONG — and it would have shipped a bad statutory citation
I instructed V2 to carry the property-tax deferral's legal anchor as **`A-0399-2004-026`**, quoting
East Gwillimbury's page (via the corrections register, which quoted it correctly *as East
Gwillimbury writes it*). **V2 loaded all nine towns and found the number is `A-0339`**, published
that way on **Richmond Hill's form (Rev. 2026-01-07)** and **twice on King's form**, the latter also
naming amending by-law **2008-17**.

**A statutory citation is exactly the kind of fact a reader cannot check and a caregiver cannot
recover from.** The error's shape is instructive: I inherited a quotation from a corrections
register, and the register was faithfully reproducing **one town's typo**. *"Quote both sides"*
protects against a wrong claim; it does not protect against a **correctly-quoted wrong source**.
**The defence is what V2 did — read the same fact at several publishers and compare.** For a
by-law, a statute or a regulation number, one publisher is never enough.

### 2. ⛔ THE `r.jina.ai`-BEATS-VAUGHAN METHOD NOTE IS NOW WRONG AGAIN — the rule has flipped twice in two days
The standing note said *"vaughan.ca is browser-lane-only"*; finder 12's **C-12-8** overturned it
(*"the rule is wrong; finder 12 got it another way"* — via `r.jina.ai`); critic #3 reconfirmed the
jina route on 2026-08-19. **V2 measured today that `r.jina.ai` now returns its own Cloudflare
challenge on `vaughan.ca`, alongside 403s to curl and WebFetch. Vaughan is browser-lane-only
again.** I measured the same class independently on `cilt.ca`: **`r.jina.ai` returned a 403 today
where the sweep recorded a 200 of 482 bytes** — *the same block, a different status code, one day
apart*.

**The general finding is worth more than the Vaughan fact: a bot-blocking result is not a stable
property of a host.** It changes with the edge provider's configuration, and it changes what it
returns — status code included. **Method notes of the form "host X is reachable via lane Y" have a
short half-life and must carry the date they were measured.** Neither direction of this rule should
be written into the runbook as settled.

### 3. ⚠ THE 2016 COUNCIL PDF DOES NOT RATIFY WHAT THE REGISTER SAYS IT RATIFIES
The corrections register says the recovered Home Repair council report *"ratifies two of the row's
hardest-won notes — York **declined** Ontario Renovates for homeowners, and the $50,000 forgivable
loan is the housing-**provider** stream."* **V2 fetched the PDF and searched it: it contains neither
"Renovates" nor "forgivable".** The two notes may well be true — they came from the **2014** report,
not the 2016 one. **Keep the notes; change their citation.** A correct fact attached to the wrong
document is a citation that fails silently the first time anyone checks it.

### 4. The Sutton dental instruction — a conflict inside the brief, flagged for resolution on evidence
My brief stated *"the Sutton dental item is OPEN-PHONE"*, which is **critic #2's C2-1**. **Critic
#3's C3-1 then broke C2-1** with a first-party Region publication. That supersession is exactly the
evidence standard this wave enforces everywhere else — **a first-party dated artifact beats an
argument from silence on two web pages** — so the brief's instruction is the stale half. It is
resolved on the evidence in the regional cluster below, and the resolution is stated explicitly
rather than assumed.

---

## How this file is organised

Four verification clusters ran against the register. **Each cluster's full per-item six-test detail
lives in its own part file**; this file carries the integrated build spec — verdicts, the correction
specs, the grid dispositions, the phone ledger and the residue.

| cluster | scope | part file |
|---|---|---|
| **V1** | regional / CMSM — dental, Housing with Supports, EIS-adjacent, provincial→local, OW benefits | `_verify_york_part_V1.md` |
| **V2** | municipal — the 6×9 table, windrow, tax deferral, home repair, fares, PLAY, libraries, transit, fire | `_verify_york_part_V2.md` |
| **V3** | providers — Kinark, LDAYS, attendant services, transport, camps, the registry-currency rows, Z1/Z2 | `_verify_york_part_V3.md` |
| **V4** | boards · EIS · francophone · community annex (hospice / adapted sport / meals) | `_verify_york_part_V4.md` |

**⚠ V3 was not a sub-agent.** Its spawn was refused — **`Concurrent subagent limit reached`,
2026-08-20 08:57** — which is the constraint the York sweep itself measured as binding (*"at wave
scale, parallelism — not search — is what rations a sweep"*), firing again one wave later. **The
orchestrator executed that cluster's scope itself**, per the pattern finder 08 established, and its
coverage is correspondingly narrower; the gaps are named in `_verify_york_part_V3.md` §G rather than
hidden. **Twenty SHIP provider rows in that cluster were not individually re-driven and remain at
the register's disposition, unverified by this pass.**
