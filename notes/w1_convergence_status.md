# W1 convergence status — 2026-08-21

Run `python3 scripts/w1_convergence_report.py` for the live numbers. This file records what the
first run measured and what it means for the wave.

## The measurement

```
  ottawa    files p1/p2/p3=38/14/ 6  p1:+395 -> p2:+45 -> p3:+11   NOT CONVERGED (p3: 11 new, 4 high)
  durham    files p1/p2/p3=45/ 0/ 0  p1:+173                       NOT CONVERGED (p1: 173 new, 83 high)
  waterloo  files p1/p2/p3=44/ 0/ 0  p1:+135                       NOT CONVERGED (p1: 135 new, 98 high)
  london    files p1/p2/p3=27/ 0/ 0  p1:+107                       NOT CONVERGED (p1: 107 new, 53 high)
  niagara   files p1/p2/p3=26/ 0/ 0  p1:+120                       NOT CONVERGED (p1: 120 new, 73 high)
```

**Five of five areas are not ready for their critic.** The brief ships an area on two consecutive
dry passes. Ottawa has run three passes and none of them is dry. The other four have run **one**.

## Why this was not visible before

Two different failures, and they masked each other:

1. **Ottawa's register append silently dropped 42 of 55 pass-2/3 candidates.** Three agent
   attempts reported success and left the file unchanged at 409 rows. So pass 3 "produced no new
   rows", and that was read as "pass 3 was dry".
2. **The other four areas were never consolidated at all.** They ran 45/44/27/26 finder files
   each and had no register file in the repo. Their findings existed only as prose, so there was
   nothing to count and nothing to notice was missing.

The common cause is that convergence was being judged from **narrative** — a pass reporting what
it found — rather than from **arithmetic** over a register. A pass that reports "3 finds, all
already carried" and a pass whose output was dropped on the floor produce the same sentence.

## What the wave actually needs now

| area | state | remaining before its critic |
|---|---|---|
| ottawa | 451 rows, p3 not dry | ≥1 more pass, then a dry pass; 67 prose-only leads triaged |
| durham | 173 rows, p1 only | pass 2, pass 3, then two dry passes |
| waterloo | 135 rows, p1 only | pass 2, pass 3, then two dry passes |
| london | 107 rows, p1 only | pass 2, pass 3, then two dry passes |
| niagara | 120 rows, p1 only | pass 2, pass 3, then two dry passes |

986 candidates are now on the shelves, all `VERIFY-FIRST`, none dispositioned. That is the real
W1 position — earlier in the pipeline than the session state implied, but for the first time it
is a *counted* position rather than an asserted one.

## The method item this generates

**Convergence is a counting claim and must be answered by counting.** A finder pass does not get
to certify itself as dry; the register does, by not growing. Any pass whose output has not been
mechanically folded into a register has not been assessed at all, however confident its report
reads. This is the same shape as the assertion phrasing-vs-behaviour class already measured ten
times in the golden suite — a report about the work is not the work.


---

## Owner decision, 2026-08-21: ONE MORE PASS, THEN VERIFY

Put to the owner as a spend fork against the 71M-effective-tokens-per-area measurement. Decided:

- **one further finder pass per area** — pass 2 for durham / waterloo / london / niagara, and one
  more pass for ottawa (its p3 was not dry, and its 67 prose-only leads are untriaged);
- **then straight to critic + verification.** No pass-3-plus-two-dry-passes cycle.
- **each area ships with its convergence state named honestly.** Precedent is W0, whose labels
  were deliberately non-uniform and ratified by frontier review — Hamilton converged, Peel and
  Simcoe by ruling, **York swept-not-converged**. An area that has had two passes says so; it
  does not borrow Hamilton's label.

The bar being held is the receipts, not the pass count. What must not happen is an area shipping
with an asserted convergence it did not earn — which is precisely the defect this file exists to
record.


---

## Pass 2 complete — 2026-08-21

All five finders returned. Registers **986 → 1,367 rows**.

```
  ottawa    p1:+418 -> p2:+73 -> p3:+13   NOT CONVERGED (p3: 13 new, 4 high)
  durham    p1:+264 -> p2:+17             NOT CONVERGED (p2: 17 new, 10 high)
  waterloo  p1:+171 -> p2:+21             NOT CONVERGED (p2: 21 new,  6 high)
  london    p1:+158 -> p2:+17             NOT CONVERGED (p2: 17 new,  8 high)
  niagara   p1:+184 -> p2:+30             NOT CONVERGED (p2: 30 new, 16 high)
```

**No area is dry, and per the owner's decision that is not a blocker** — one more pass, then
verify, with each area's convergence state named honestly. These curves ARE that honest label:
every area ships as *swept-twice, not converged*, and no area borrows Hamilton's word.

**But most of pass 2's growth was not new research.** The finders' dominant finding was that the
ingest step had been discarding finished work — ~204 KB across three areas invisible on heading
depth alone, 44 headings collapsed to the word "CANDIDATE", 14 blocks killed by a meta-word
filter, and a gap record suppressing the very find it recorded as missing (method item 125).
**The p2 numbers above are therefore a floor on what pass 1 actually found, not a measure of
what pass 2 added.** Convergence cannot be judged until the ingest defects stop moving — they
are now frozen under eight probes.

**Next: the critic, then verification.** Cross-cutting findings that touch the six already-covered
areas are in `w1_pass2_cross_cutting.md` — the guide-dog benefit defect is the one to act on
before shipping.


---

## Owner decision, 2026-08-22: CALIBRATE VERIFICATION ON ONE AREA FIRST

Verification is the expensive phase and 1,443 candidates is a large pile. Decided: **verify
Waterloo (the smallest area, 198 rows) end-to-end first, measure the real move rate and cost per
row, then scope the other four from measured numbers.**

The reason this is the right shape here: *"verification is editing, not triage — 17 SHIP
proposals returned 17 corroborated-WITH-CORRECTION and zero clean"* is currently a claim resting
on **one 17-row sample**. It is the single assumption that determines what the remaining
verification costs, and it has never been measured at scale. Calibrating measures it.

**Before any verification runs**, three things that change how rows must be WRITTEN — doing them
after would throw the verification away:

1. the structural findings (London's City/Middlesex two-body answers, Waterloo's home-care split,
   Niagara's five shared systems with Hamilton, Durham's northern-township thinness);
2. the guide-dog fix (`w1_finding_guide_dog_benefit.md`) — safe to apply now the critics are done;
3. the two axes the shared checklist lost (attendant services, camps-geography).
