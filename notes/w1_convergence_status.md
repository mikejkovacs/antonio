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
