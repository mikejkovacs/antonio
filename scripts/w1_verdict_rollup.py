#!/usr/bin/env python3
"""
w1_verdict_rollup.py — session W1, 2026-08-22.

Rolls verifier verdict files up into the calibration measurement: what fraction of a pool MOVES
under verification, and — the part that decides the answer — how that movement splits between
**completion** (the row survives, changed) and **rejection** (it does not ship as proposed).

The whole reason Waterloo was verified first: "verification is editing, not triage" rested on a
single 17-row sample, and it is the assumption that prices every remaining area.

    python3 scripts/w1_verdict_rollup.py --area waterloo
"""
import argparse
import collections
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERDICTS = ["SHIP-WITH-CORRECTION", "SHIP-THIN", "SHIP", "EDIT", "REJECT", "ABSENCE", "PHONE"]
# SHIP means the row was right as written. Everything else is movement; these two kinds of
# movement are different findings and only the split is actionable.
COMPLETION = {"SHIP-WITH-CORRECTION", "SHIP-THIN", "EDIT"}
REJECTION = {"REJECT"}
HELD = {"PHONE", "ABSENCE"}


def parse(path):
    """Yield (cand_id, verdict). The verdict line is `- **VERDICT:** X`; the id leads the heading."""
    cur = None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        h = re.match(r'^#{2,4}\s+([A-Z]\d{3})\b', line.strip())
        if h:
            cur = h.group(1)
            continue
        m = re.match(r'^\s*[-*]\s*\*\*VERDICT:?\*\*:?\s*(.+)$', line)
        if m and cur:
            raw = m.group(1).upper()
            # ⚠ Take the verdict that appears EARLIEST in the line, and at that position the
            # LONGEST match. A plain list scan reported batch 5's `PHONE — do not SHIP` as SHIP
            # and inflated its clean count fourfold, because `SHIP` was checked before `PHONE`
            # regardless of where each sat in the sentence. Verifiers write prose after the
            # verdict, and the verdict is the first thing they write.
            best = None
            for v in VERDICTS:
                i = raw.find(v)
                if i < 0:
                    continue
                if best is None or i < best[0] or (i == best[0] and len(v) > len(best[1])):
                    best = (i, v)
            if best:
                yield cur, best[1]
            cur = None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=True)
    ap.add_argument("--pool-dir", default="notes/w1_pool")
    a = ap.parse_args()
    d = ROOT / a.pool_dir / a.area / "verify_batches"
    seen, per_batch = {}, {}
    for p in sorted(d.glob("*_verdicts.md")):
        got = dict(parse(p))
        per_batch[p.stem.replace("_verdicts", "")] = got
        seen.update(got)

    print(f"{a.area}: {len(seen)} rows with a verdict, across {len(per_batch)} batch(es)\n")
    print(f"  {'batch':<10}{'n':>4}  " + "".join(f"{v[:9]:>11}" for v in VERDICTS) + f"{'moved':>9}")
    for b, got in sorted(per_batch.items()):
        c = collections.Counter(got.values())
        moved = sum(v for k, v in c.items() if k != "SHIP")
        print(f"  {b:<10}{len(got):>4}  " + "".join(f"{c.get(v,0):>11}" for v in VERDICTS)
              + f"{100*moved/max(1,len(got)):>8.0f}%")

    c = collections.Counter(seen.values())
    n = len(seen) or 1
    comp = sum(v for k, v in c.items() if k in COMPLETION)
    rej = sum(v for k, v in c.items() if k in REJECTION)
    held = sum(v for k, v in c.items() if k in HELD)
    clean = c.get("SHIP", 0)
    print(f"\n  {'TOTAL':<10}{n:>4}  " + "".join(f"{c.get(v,0):>11}" for v in VERDICTS)
          + f"{100*(n-clean)/n:>8.0f}%")
    print(f"\n  clean as written   {clean:>4}  {100*clean/n:>5.1f}%")
    print(f"  COMPLETION         {comp:>4}  {100*comp/n:>5.1f}%   (row survives, changed)")
    print(f"  REJECTION          {rej:>4}  {100*rej/n:>5.1f}%   (does not ship as proposed)")
    print(f"  held (phone/absence){held:>3}  {100*held/n:>5.1f}%")
    if rej:
        print(f"\n  completion:rejection = {comp/rej:.1f} : 1")

    # Coverage against the pool, so a partial run cannot read as a whole one.
    reg = ROOT / a.pool_dir / a.area / f"{a.area}_pool_v2.csv"
    rows = list(csv.DictReader(reg.open(encoding="utf-8")))
    ship = [r for r in rows if r["confidence"] != "low" and r.get("kind") != "amendment"]
    missing = [r["cand_id"] for r in ship if r["cand_id"] not in seen]
    print(f"\n  pool: {len(rows)} rows, {len(ship)} verifiable, {len(missing)} still unverified"
          + (f" ({', '.join(missing[:8])}{'…' if len(missing) > 8 else ''})" if missing else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
