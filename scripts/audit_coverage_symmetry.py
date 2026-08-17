#!/usr/bin/env python3
"""
audit_coverage_symmetry.py — the wave sprint's asymmetry detector.

THE FAILURE MODE IT EXISTS FOR. Fan-out multiplies candidate rows faster than it multiplies
verification (`notes/spec_ontario_expansion_prereqs.md` §4.1), and the resulting damage is
not a wrong row — it is a MISSING one, in an area nobody looked at from that angle. A family
in Waterloo asks about snow clearing, we have nothing, and the answer is silently thinner
than the identical answer for a Hamilton family. Nothing errors. Nothing fails a validator.

So: if a grid cell is filled in K or more comparable areas and an area has neither a row nor
a recorded verified-absence for it, that is a hole until someone says otherwise.

    python3 scripts/audit_coverage_symmetry.py                    # every covered area
    python3 scripts/audit_coverage_symmetry.py --areas london,ottawa
    python3 scripts/audit_coverage_symmetry.py -k 3 --show-filled

INPUTS
  scripts/fixtures/coverage_grid.json      the cells + their crude detectors
  notes/coverage_grid_dispositions.csv     the DECISIONS: area, cell, disposition, source, date
  data/*.csv via shard_classify            what actually exists

A cell is SATISFIED when it has a row, or a `verified-absence` disposition with a source and
a date. `row` dispositions are for the case the detector cannot see (a cell filled by a row
whose wording the keywords miss) — they are a human override, and they still need a source.
The audit never writes; it prints what needs a decision.

⚠ THE HOLE THIS AUDIT HAD, AND WHY IT MATTERED (fixed in W0, 2026-08-17).
`disposition=row` was a human override on the word alone. It asserted "a row fills this" and
nothing checked whether one did. Measured: Halton's `home_accessibility_repair` cell read
GREEN for two months while HARP appeared in `data/programs.csv` ZERO times — the E0c blind
run had recorded its FINDING in the cell where a SHIPPED ROW belongs, and the audit dutifully
counted it as coverage. That is the audit's own failure mode turned inward: an area silently
thinner than it reports, with nothing erroring.

So `row` now requires `row_ids` — semicolon-separated ids that must (a) exist in `data/`, and
(b) classify into THAT AREA, because a row that exists but serves a different region satisfies
nothing for this family. A `row` disposition without ids, or with an id that does not resolve,
is reported as UNVERIFIED and counts as UNSATISFIED — it flags rather than passing quietly.
The whole point of an override is that someone stood behind it; this is what standing behind
it looks like.
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shard_classify as sc  # noqa: E402

GRID = ROOT / "scripts" / "fixtures" / "coverage_grid.json"
DISPOSITIONS = ROOT / "notes" / "coverage_grid_dispositions.csv"
VALID_DISPOSITIONS = ("row", "verified-absence", "not-applicable", "phone-pending")

# `phone-pending` (added W0, 2026-08-17) is the honest state for a cell whose answer is
# genuinely not on the web — HARP is the standing example: three sweeps have now concluded it
# needs a call, not more searching. It counts as UNSATISFIED and keeps flagging, because a
# queued question is not coverage; what it buys is the distinction between "known, asked, and
# waiting on a phone call" and "nobody has looked". It must name its notes/phone_ledger.md
# line in `source`, so the flag and the ledger cannot drift apart.


def load_grid():
    return json.loads(GRID.read_text(encoding="utf-8"))["cells"]


def load_dispositions():
    """(area, cell) -> row. Missing file is fine — an unstarted sprint has no decisions yet."""
    out = {}
    if not DISPOSITIONS.exists():
        return out
    with DISPOSITIONS.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if not r.get("area") or not r.get("cell"):
                continue
            out[(r["area"].strip(), r["cell"].strip())] = r
    return out


def row_index():
    """id -> set of areas it renders into. The (b) half of the row_ids check: existence is
    not enough, because a row serving another region satisfies nothing for this one."""
    m = sc.municipality_area_map()
    idx = {}
    for r in sc.load("programs"):
        if r.get("jurisdiction") != "local_on":
            idx[r["program_id"]] = {"__nonlocal__"}
            continue
        area = sc.classify_program(r, m)
        idx[r["program_id"]] = {area} if area else set()
    for r in sc.load("local_resources"):
        idx[r["resource_id"]] = {a for a in sc.classify_resource(r, m) if a != sc.CORE} or {sc.CORE}
    return idx


def verify_row_ids(dispositions, idx):
    """(area, cell) -> problem string, for every `row` disposition that does not check out.
    A cell in here is treated as UNSATISFIED: it flags instead of passing quietly."""
    problems = {}
    for (area, cell), d in dispositions.items():
        if d.get("disposition") != "row":
            continue
        ids = [i.strip() for i in (d.get("row_ids") or "").split(";") if i.strip()]
        if not ids:
            problems[(area, cell)] = ("no row_ids — a `row` disposition that names no row is "
                                      "an assertion, and this is exactly how HARP read green "
                                      "for two months with no row in data/")
            continue
        missing = [i for i in ids if i not in idx]
        if missing:
            problems[(area, cell)] = f"row_ids not present in data/: {', '.join(missing)}"
            continue
        # CORE and non-local rows legitimately satisfy a local cell (a provincial body that
        # IS the area's front door); a row filed to a DIFFERENT area does not.
        wrong = [i for i in ids
                 if area not in idx[i] and not ({sc.CORE, "__nonlocal__"} & idx[i])]
        if wrong:
            detail = "; ".join(f"{i} -> {sorted(idx[i]) or 'nowhere'}" for i in wrong)
            problems[(area, cell)] = f"row_ids exist but do not serve {area}: {detail}"
    return problems


def haystack(row, table):
    keys = (["name", "short_name", "plain_language_summary", "notes"]
            if table == "programs" else
            ["name", "short_name", "plain_language_summary", "notes", "administers_programs"])
    return " ".join((row.get(k) or "") for k in keys).lower()


def detect(cells):
    """area slug -> cell id -> [row labels] that appear to fill it."""
    m = sc.municipality_area_map()
    found = defaultdict(lambda: defaultdict(list))

    programs = [r for r in sc.load("programs") if r.get("jurisdiction") == "local_on"]
    for r in programs:
        area = sc.classify_program(r, m)
        if not area:
            continue
        hay = haystack(r, "programs")
        for c in cells:
            if c["table"] == "programs" and any(k in hay for k in c["any_of"]):
                found[area][c["id"]].append(r["name"])

    for r in sc.load("local_resources"):
        hay = haystack(r, "local_resources")
        for area in sc.classify_resource(r, m):
            if area == sc.CORE:
                continue
            for c in cells:
                if c["table"] == "local_resources" and any(k in hay for k in c["any_of"]):
                    found[area][c["id"]].append(r["name"])
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-k", "--threshold", type=int, default=None,
                    help="a cell is EXPECTED once this many areas fill it "
                         "(default: a majority of the covered areas, minimum 3)")
    ap.add_argument("--areas", help="comma-separated slugs to audit (default: all covered)")
    ap.add_argument("--show-filled", action="store_true")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 if any flag is unresolved — for a wave's close-out check")
    args = ap.parse_args()

    cells = load_grid()
    by_id = {c["id"]: c for c in cells}
    dispositions = load_dispositions()
    found = detect(cells)
    row_problems = verify_row_ids(dispositions, row_index())

    all_areas = sc.area_slugs()
    audit_areas = ([a.strip() for a in args.areas.split(",")] if args.areas else all_areas)
    unknown = [a for a in audit_areas if a not in all_areas]
    if unknown:
        sys.stderr.write(f"ERROR: not covered areas: {unknown}. Covered: {all_areas}\n")
        sys.exit(2)

    k = args.threshold or max(3, len(all_areas) // 2 + 1)

    # how many areas fill each cell, counting a `row` disposition as filling it
    def claims_row(a, cid):
        """A `row` disposition only counts once its row_ids resolve — otherwise an unbacked
        override would keep inflating the expectation threshold for every OTHER area too."""
        return (dispositions.get((a, cid), {}).get("disposition") == "row"
                and (a, cid) not in row_problems)

    fill_count = {c["id"]: sum(1 for a in all_areas
                               if found[a].get(c["id"]) or claims_row(a, c["id"]))
                  for c in cells}

    print(f"Coverage-symmetry audit — {len(cells)} cells, {len(all_areas)} covered areas, "
          f"expectation threshold k={k}\n")

    bad = [(kk, v) for kk, v in dispositions.items()
           if v.get("disposition") not in VALID_DISPOSITIONS]
    for (a, c), v in bad:
        print(f"  BAD DISPOSITION  {a}/{c}: {v.get('disposition')!r} "
              f"(must be one of {VALID_DISPOSITIONS})")
    missing_source = [(a, c) for (a, c), v in dispositions.items()
                      if v.get("disposition") in ("verified-absence", "row", "phone-pending")
                      and not (v.get("source") or "").strip()]
    for a, c in missing_source:
        print(f"  UNSOURCED        {a}/{c}: a verified absence without a source is an assertion")
    for (a, c), why in sorted(row_problems.items()):
        print(f"  UNVERIFIED ROW   {a}/{c}: {why}")

    flags = 0
    for area in audit_areas:
        lines = []
        for c in cells:
            cid = c["id"]
            has_row = bool(found[area].get(cid))
            d = dispositions.get((area, cid))
            disp = (d or {}).get("disposition")
            if (area, cid) in row_problems:
                flags += 1
                lines.append(f"    ** UNVERIFIED ROW  {cid:<32} {row_problems[(area, cid)][:80]}")
                continue
            if has_row or disp == "row":
                if args.show_filled:
                    lines.append(f"    row              {cid:<34} {', '.join(found[area].get(cid, []))[:70]}")
                continue
            if disp == "phone-pending":
                flags += 1
                lines.append(f"    ** PHONE-PENDING   {cid:<32} {(d.get('source') or 'NO LEDGER REF')[:60]}")
                continue
            if disp in ("verified-absence", "not-applicable"):
                if args.show_filled:
                    lines.append(f"    {disp:<16} {cid:<34} {d.get('source', '')[:70]}")
                continue
            if fill_count[cid] >= k:
                flags += 1
                lines.append(f"    ** UNDISPOSITIONED {cid:<32} filled in {fill_count[cid]}/{len(all_areas)} "
                             f"areas · {c['expected_tier']} · {c['label'][:60]}")
        print(f"  {area}")
        print("\n".join(lines) if lines else "    (nothing to disposition)")
        print()

    print(f"{flags} cell(s) need a disposition — add a row, or record a verified absence with a "
          f"source and date in {DISPOSITIONS.relative_to(ROOT)}.")
    if args.strict and (flags or bad or missing_source or row_problems):
        sys.exit(1)


if __name__ == "__main__":
    main()
