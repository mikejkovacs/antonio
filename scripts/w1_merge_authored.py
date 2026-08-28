#!/usr/bin/env python3
"""
w1_merge_authored.py — 2026-08-28.

Merges the ten authoring batches' staging CSVs into `data/programs.csv` and
`data/local_resources.csv`.

**Written BEFORE the staging files existed, deliberately.** A merge tool authored after looking
at the data tends to encode whatever that data happens to do; these checks are what the merge
SHOULD require, decided in advance. Every one of them is a defect this wave has already measured
somewhere else.

    python3 scripts/w1_merge_authored.py --dry-run     # always run this first
    python3 scripts/w1_merge_authored.py --apply
"""
import argparse
import collections
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGE = ROOT / "notes" / "w1_pool" / "authoring"
TABLES = {"programs": ("programs.csv", "program_id"),
          "local_resources": ("local_resources.csv", "resource_id")}


def norm(s):
    """Loose name key, for spotting the same BODY authored twice under different ids."""
    s = re.sub(r"\(.*?\)", " ", (s or "").lower())
    s = re.sub(r"\b(the|inc|of|and|a|for)\b", " ", s)
    return re.sub(r"[^a-z0-9]+", "", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    munis = {r["municipality"] for r in
             csv.DictReader((ROOT / "data" / "geography_crosswalk.csv").open(encoding="utf-8"))}
    errors, warnings, staged = [], [], {}

    for table, (fname, idcol) in TABLES.items():
        live_path = ROOT / "data" / fname
        live = list(csv.DictReader(live_path.open(encoding="utf-8")))
        cols = list(live[0].keys())
        live_ids = {r[idcol] for r in live}
        live_names = collections.defaultdict(list)
        for r in live:
            live_names[norm(r["name"])].append(r[idcol])

        rows, seen_ids, seen_names = [], {}, collections.defaultdict(list)
        for f in sorted(STAGE.glob(f"*_{table}.csv")):
            batch = f.name.replace(f"_{table}.csv", "")
            got = list(csv.DictReader(f.open(encoding="utf-8")))
            if not got:
                warnings.append(f"{f.name}: empty")
                continue
            # 1. COLUMN SET must match exactly. A missing column silently blanks a served field;
            #    an extra one is a schema invention that validate_data will reject downstream.
            extra = set(got[0].keys()) - set(cols)
            missing = set(cols) - set(got[0].keys())
            if extra:
                errors.append(f"{f.name}: columns not in {fname}: {sorted(extra)}")
            if missing:
                warnings.append(f"{f.name}: {len(missing)} column(s) absent, will be blank: "
                                f"{sorted(missing)[:6]}")
            for r in got:
                rid = (r.get(idcol) or "").strip()
                if not rid:
                    errors.append(f"{f.name}: a row has no {idcol}")
                    continue
                # 2. ID COLLISION, three ways: within a batch, across batches, and against live.
                if rid in live_ids:
                    errors.append(f"{f.name}: {rid} already exists in {fname}")
                elif rid in seen_ids:
                    errors.append(f"{f.name}: {rid} also authored by {seen_ids[rid]}")
                else:
                    seen_ids[rid] = batch
                # 3. THE SAME BODY UNDER TWO IDS — the measured ~18% duplicate-authoring defect.
                #    A warning, not an error: two genuinely different programmes can share a name.
                k = norm(r.get("name"))
                if k and k in live_names:
                    warnings.append(f"{f.name}: {rid} name matches live {live_names[k]} — "
                                    f"extend that row's catchment instead of authoring a duplicate?")
                if k:
                    seen_names[k].append(rid)
                # 4. MUNICIPALITY SPELLING. A misspelt name silently NARROWS a catchment, which
                #    is invisible in review and wrong for a family.
                for m in [x.strip() for x in (r.get("serves_municipalities") or "").split("|")]:
                    if m and m not in munis:
                        errors.append(f"{f.name}: {rid} serves_municipalities has {m!r}, which is "
                                      f"not a municipality in geography_crosswalk")
                # 5. `low` DOES NOT SHIP — the standing rule.
                if (r.get("confidence") or "").strip() == "low":
                    errors.append(f"{f.name}: {rid} has confidence=low, which does not ship")
                rows.append({c: (r.get(c) or "") for c in cols})
        for k, ids in seen_names.items():
            if len(ids) > 1:
                warnings.append(f"{fname}: {len(ids)} authored rows share a name key: {ids[:4]}")
        staged[table] = (live_path, cols, live, rows)
        print(f"  {table:<16} {len(rows):>4} staged rows from "
              f"{len(list(STAGE.glob(f'*_{table}.csv')))} file(s)")

    print()
    for w in warnings[:25]:
        print(f"  ! {w}")
    if len(warnings) > 25:
        print(f"  ! …and {len(warnings) - 25} more warnings")
    for e in errors[:25]:
        print(f"  ✗ {e}")
    if len(errors) > 25:
        print(f"  ✗ …and {len(errors) - 25} more errors")

    if errors:
        print(f"\n  {len(errors)} error(s) — NOTHING MERGED. Fix the staging files and re-run.")
        return 1
    total = sum(len(v[3]) for v in staged.values())
    print(f"\n  {total} rows ready to merge, {len(warnings)} warning(s)")
    if not a.apply:
        print("  (dry run — nothing written; re-run with --apply)")
        return 0
    for table, (path, cols, live, rows) in staged.items():
        with path.open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
            w.writeheader(); w.writerows(live + rows)
        print(f"  wrote {len(live) + len(rows)} rows -> data/{TABLES[table][0]}")
    print("\n  Now run: python3 scripts/validate_data.py && sh scripts/regenerate_artifacts.sh")
    return 0


if __name__ == "__main__":
    sys.exit(main())
