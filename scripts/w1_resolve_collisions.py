#!/usr/bin/env python3
"""
w1_resolve_collisions.py — 2026-08-28.

When two authoring batches in the same area independently author the same real-world programme
from different candidate rows, they collide on the id. This shows both versions field-by-field so
the choice is made on evidence, and can apply a defensible default.

**The default is COMPLETENESS, not recency.** Both versions were authored from verified rows by
agents holding the same brief; neither is "later" in any meaningful sense, and picking by filename
order would be arbitrary. The version carrying more populated fields is the one that lost less,
and the diff is printed so a wrong default is visible rather than silent.

⚠ It never merges field-by-field across the two. A row assembled from two authors' halves is one
nobody checked as a whole, and this wave has measured what happens when a row's fields come from
different places (W103 carried another organisation's phone number for weeks).

    python3 scripts/w1_resolve_collisions.py            # show every collision
    python3 scripts/w1_resolve_collisions.py --apply    # keep the fuller one, drop the other
"""
import argparse
import collections
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGE = ROOT / "notes" / "w1_pool" / "authoring"
IDCOL = {"programs": "program_id", "local_resources": "resource_id"}


def filled(r):
    return sum(1 for v in r.values() if (v or "").strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    total = dropped = 0
    for table, idcol in IDCOL.items():
        byid = collections.defaultdict(list)
        for f in sorted(STAGE.glob(f"*_{table}.csv")):
            for r in csv.DictReader(f.open(encoding="utf-8")):
                byid[(r.get(idcol) or "").strip()].append((f, r))
        for rid, hits in sorted(byid.items()):
            if len(hits) < 2 or not rid:
                continue
            total += 1
            print(f"\n=== {rid} — authored {len(hits)}x ===")
            # Index, not identity: `(f, r) is best` compares freshly-built tuples and was never
            # true, so every version printed as "drop" and the tool told me nothing.
            best_i = max(range(len(hits)), key=lambda i: filled(hits[i][1]))
            for i, (f, r) in enumerate(hits):
                mark = "KEEP " if i == best_i else "drop "
                print(f"  {mark}{f.name:<40} {filled(r):>2} fields filled")
                for c in ("name", "serves_municipalities", "plain_language_summary"):
                    v = (r.get(c) or "").strip()
                    if v:
                        print(f"        {c}: {v[:96]}")
            # A disagreement on catchment is not a formatting difference — flag it loudly.
            # Compare SETS. The pipe order is not information, and flagging a reordering as a
            # disagreement is the fastest way to teach a reviewer to ignore this warning.
            cats = {frozenset(x.strip() for x in (r.get("serves_municipalities") or "").split("|")
                              if x.strip()) for _f, r in hits}
            if len(cats) > 1:
                print(f"  ⚠ THE TWO VERSIONS DISAGREE ON CATCHMENT — {cats}. Keeping the fuller "
                      f"row silently picks one; check which is right before applying.")
            if a.apply:
                for i, (f, r) in enumerate(hits):
                    if i == best_i:
                        continue
                    keep = [x for x in csv.DictReader(f.open(encoding="utf-8"))
                            if (x.get(idcol) or "").strip() != rid]
                    cols = list(csv.DictReader(f.open(encoding="utf-8")).fieldnames)
                    with f.open("w", encoding="utf-8", newline="") as fh:
                        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
                        w.writeheader(); w.writerows(keep)
                    dropped += 1
    print(f"\n  {total} collision(s)"
          + (f"; dropped {dropped} duplicate row(s)" if a.apply else "; nothing changed (add --apply)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
