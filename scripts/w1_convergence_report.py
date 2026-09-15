#!/usr/bin/env python3
"""
w1_convergence_report.py — session W1, 2026-08-21.

Reports, per area, the convergence curve the finder brief gates on: how many candidates each
finder pass contributed, and therefore whether the LAST pass run was dry.

WHY THIS EXISTS. Ottawa's pass 3 was recorded as dry and was not — it produced 10 candidates,
4 of them high confidence. It looked dry because the pass wrote its blocks, the append that was
supposed to fold them into the register silently dropped 42 of 55, and "no new rows in the
register" was read as "no new findings". The brief's ship gate is TWO CONSECUTIVE DRY PASSES,
so a mis-read dry pass does not just delay an area — it banks a false convergence and sends a
pool to the critic while a live pass is still producing.

The gate is a counting question. It should be answered by counting.
"""
import collections
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AREAS = ["ottawa", "durham", "waterloo", "london", "niagara"]
import sys as _sys
POOL = "w2_pool" if "--w2" in _sys.argv else "w1_pool"
if "--w2" in _sys.argv:
    AREAS = ["windsor"]


def pass_of(fname):
    """Which finder pass produced this file. Pass 1 is the six E0d modalities + the axis
    sub-agents (numbered 01-10); passes 2 and 3 name themselves."""
    f = fname.lower()
    if "pass3" in f or "_p3" in f:
        return 3
    if "pass2" in f or "_p2" in f:
        return 2
    return 1


def report(area):
    reg = ROOT / "notes" / POOL / area / f"{area}_pool_v2.csv"
    fdir = ROOT / "notes" / POOL / area / "findings"
    if not reg.exists():
        return f"{area:<9} NO REGISTER"
    rows = [r for r in csv.DictReader(reg.open(encoding="utf-8")) if r.get("provenance")]
    cand = collections.Counter(pass_of(r["provenance"].split(" :: ")[0]) for r in rows)
    high = collections.Counter(pass_of(r["provenance"].split(" :: ")[0])
                               for r in rows if r["confidence"] == "high")
    files = collections.Counter(pass_of(f.name) for f in fdir.glob("*.md"))
    if not files:
        return f"{area:<9} NO FINDER FILES"
    last = max(files)
    n, h = cand.get(last, 0), high.get(last, 0)
    # Two consecutive dry passes ship. A pass never run cannot be dry.
    dry = [p for p in sorted(files) if cand.get(p, 0) == 0]
    consecutive = any(p in dry and p - 1 in dry for p in dry)
    verdict = ("CONVERGED" if consecutive else
               f"NOT CONVERGED — last pass run (p{last}) yielded {n} candidates, {h} high")
    curve = " -> ".join(f"p{p}:+{cand.get(p, 0)}" for p in sorted(files))
    return (f"{area:<9} files p1/p2/p3={files.get(1,0):>2}/{files.get(2,0):>2}/{files.get(3,0):>2}  "
            f"{curve:<28}  {verdict}")


def main():
    print("W1 convergence — the finder brief ships an area on TWO CONSECUTIVE DRY PASSES\n")
    lines = [report(a) for a in AREAS]
    for line in lines:
        print("  " + line)
    n = sum(1 for line in lines if "NOT CONVERGED" in line or "NO " in line)
    print(f"\n  {n} of {len(AREAS)} areas are not ready for their critic.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
