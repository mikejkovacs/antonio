#!/usr/bin/env python3
"""
check_shard_reconstruction.py — RECALL BY CONSTRUCTION, observed rather than argued.

The sharding design's whole safety claim (`notes/retrieval_design.md` §4.4) is that a
correctly-sliced context omits no fact any query from that user could need. That claim rests
on classification being TOTAL and LOSSLESS: every row the served compact artifact renders must
appear in exactly one of {core, one slice}, and every row those artifacts render must come
from the compact one. Nothing about that is provable by reading the classifier — a mis-filed
row looks like correct code. So this script proves it at the ARTIFACT level, by comparing the
rendered row blocks themselves:

    compact rows  ==  core rows  ⊎  slice rows        (set equality)
    every row appears exactly ONCE across core + slices  (no duplication)

A row block is the renderer's own output for one CSV row — the `--- <label>` line plus its
indented fields, byte-for-byte. Comparing rendered text (not CSV rows) also catches a field
filter or truncation cap that diverges between modes, which a CSV-level check would miss.

Set equality alone is NOT enough, and a negative test proved it: moving a Hamilton program
into the Peel slice keeps the totals perfect while hiding the program from every Hamilton
family. So the script also re-derives each row's PLACEMENT from the rendered text itself —
a program's own `serves_municipalities`, a crosswalk row's own `municipality`, an
interaction's own `prog_` references — and fails if a row sits in a slice its own fields
don't put it in. That is the check that actually guards recall.

WHAT IS DELIBERATELY NOT COMPARED (whitelisted): the prose. The schema overview is reworked by
design — the per-area two-tier narratives move from the core copy into their slices, and the
core gains the coverage index. Those deltas are the point of the rework, so the script checks
prose separately and loosely: the system prompt and decline templates must be byte-identical
in core and compact (they are behavior, and a silent divergence there would be serious), and
each area's routing prose must appear in that area's slice.

Usage:
    python3 scripts/check_shard_reconstruction.py           # build in memory, compare, report
    python3 scripts/check_shard_reconstruction.py --quiet    # only print on failure
Exit 0 = equivalent, 1 = a row was lost, duplicated, or invented.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_alpha_context as bac
import shard_classify


_TABLE_HEADING = re.compile(r"^# (\w+) \(\d+ rows\)$")


def row_blocks(text: str) -> Counter:
    """Every rendered CSV row in an artifact, as a Counter keyed (table, exact block text).

    A block starts at a line beginning with '--- ' and ends at the next such line, at a
    section rule ('====...'), or at a '# label (N rows)' heading — which also tells us which
    table the following blocks belong to. Trailing blank lines are stripped so a block is
    identical wherever it is rendered. (No Layer 1 field contains a newline — verified — so
    no field value can fake a block boundary.)"""
    blocks, current, table = Counter(), None, "?"

    def flush():
        if current is not None:
            blocks[(table, "\n".join(current).rstrip())] += 1

    for line in text.split("\n"):
        m = _TABLE_HEADING.match(line)
        if line.startswith("--- "):
            flush()
            current = [line]
        elif line.startswith("=" * 8) or m or (line.startswith("# ") and current is not None):
            flush()
            current = None
            if m:
                table = m.group(1)
        elif current is not None:
            current.append(line)
    flush()
    return blocks


def field(block: str, name: str) -> str:
    """Read one rendered field out of a row block ('' when the renderer skipped it as empty)."""
    for line in block.split("\n"):
        if line.startswith(f"  {name}: "):
            return line[len(name) + 4:]
    return ""


def placement_errors(table: str, block: str, expected: str, muni_map: dict,
                     slice_program_ids: dict) -> list:
    """Re-derive where this rendered row belongs, from its OWN fields, and compare with the
    artifact it was found in. `expected` is an area slug or shard_classify.CORE."""
    out = []
    label = block.split("\n")[0][4:]
    core = shard_classify.CORE

    def bad(where):
        out.append(f"MISFILED in {expected}: {table} {label} belongs in {where}")

    if table == "programs":
        juris = field(block, "jurisdiction")
        areas = shard_classify.areas_of_serves(field(block, "serves_municipalities"), muni_map)
        if juris == "local_on":
            if len(areas) != 1:
                bad(f"no single area (serves {sorted(areas) or 'nothing covered'})")
            elif next(iter(areas)) != expected:
                bad(next(iter(areas)))
        elif expected != core:
            bad(core)

    elif table == "local_resources":
        juris = field(block, "jurisdiction")
        areas = shard_classify.areas_of_serves(field(block, "serves_municipalities"), muni_map)
        want = core if (juris == "provincial_on" or len(areas) != 1) else next(iter(areas))
        if want != expected:
            bad(want)

    elif table == "geography_crosswalk":
        want = shard_classify.service_area_of(field(block, "municipality"), muni_map)
        if want != expected:
            bad(want or "no covered area")

    elif table == "joins":
        pid = field(block, "program_id")
        want = next((s for s, ids in slice_program_ids.items() if pid in ids), core)
        if want != expected:
            bad(want)

    elif table == "interactions":
        refs = set(re.findall(r"\bprog_[a-z0-9_]+", block))
        areas = {s for s, ids in slice_program_ids.items() if refs & ids}
        if field(block, "interaction_id") in shard_classify.INTERACTION_CORE_OVERRIDES:
            want = core
        else:
            want = next(iter(areas)) if len(areas) == 1 else core
        if want != expected:
            bad(want)

    elif expected != core:
        # requirements / evidence_types / diagnoses / fund_spend_catalog are shared vocabulary
        bad(core)

    return out


def section(text: str, title: str) -> str:
    """The body of one '==== TITLE ====' section, for the prose-identity checks."""
    marker = f"\n{title}\n"
    i = text.find(marker)
    if i < 0:
        return ""
    start = text.index("\n", i + len(marker)) + 1  # skip the closing rule line
    j = text.find("\n" + "=" * 78, start)
    return text[start: j if j >= 0 else len(text)].strip()


def main():
    ap = argparse.ArgumentParser(description="Prove core+slices reconstruct the compact artifact.")
    ap.add_argument("--quiet", action="store_true", help="only print on failure")
    args = ap.parse_args()

    compact = bac.build_compact()
    core = bac.build_core()
    slices = {slug: bac.build_slice(slug) for slug in shard_classify.area_slugs()}

    compact_rows = row_blocks(compact)
    core_rows = row_blocks(core)
    slice_rows = {slug: row_blocks(text) for slug, text in slices.items()}

    sharded_rows = Counter()
    sharded_rows.update(core_rows)
    for rows in slice_rows.values():
        sharded_rows.update(rows)

    errors, notes = [], []

    for (table, block), n in (compact_rows - sharded_rows).items():
        errors.append(f"LOST ×{n}: {table} {block.splitlines()[0]}")
    for (table, block), n in (sharded_rows - compact_rows).items():
        errors.append(f"INVENTED ×{n}: {table} {block.splitlines()[0]}")

    # Duplication: a row in more than one artifact means two cache entries can disagree and
    # the model sees it twice. Compact itself may legitimately render the same block once per
    # table, so compare against compact's own multiplicity rather than assuming 1.
    for key, n in sharded_rows.items():
        if key in compact_rows and n != compact_rows[key]:
            where = [s for s, rows in slice_rows.items() if key in rows]
            if key in core_rows:
                where.append("core")
            errors.append(f"DUPLICATED ×{n} (compact has {compact_rows[key]}) in "
                          f"{'+'.join(where)}: {key[0]} {key[1].splitlines()[0]}")

    # PLACEMENT — re-derive each row's destination from its own rendered fields.
    muni_map = shard_classify.municipality_area_map()
    slice_program_ids = {
        slug: {field(b, "program_id") for (t, b) in rows if t == "programs"}
        for slug, rows in slice_rows.items()
    }
    for (table, block) in core_rows:
        errors += placement_errors(table, block, shard_classify.CORE, muni_map, slice_program_ids)
    for slug, rows in slice_rows.items():
        for (table, block) in rows:
            errors += placement_errors(table, block, slug, muni_map, slice_program_ids)

    # Behavior blocks must not diverge silently between the served artifact and the core.
    for title in ("SYSTEM PROMPT", "DECLINE LANGUAGE TEMPLATES"):
        if section(compact, title) != section(core, title):
            errors.append(f"PROSE DIVERGENCE: '{title}' differs between compact and core "
                          f"(this block is behavior — it must be byte-identical)")

    # Each area's routing prose must actually reach its slice (the whitelisted schema-overview
    # delta is a MOVE, not a deletion).
    for slug in shard_classify.area_slugs():
        prose = bac.area_routing_prose(slug)
        for para in prose.split("\n\n"):
            if para.strip() and para.strip() not in slices[slug]:
                errors.append(f"ROUTING PROSE MISSING from slice '{slug}': {para.strip()[:60]}…")

    total_rows = sum(compact_rows.values())
    notes.append(f"{total_rows:,} rendered rows in the compact artifact")
    notes.append(f"core carries {sum(core_rows.values()):,}")
    for slug in shard_classify.area_slugs():
        notes.append(f"slice {slug} carries {sum(slice_rows[slug].values()):,}")

    if errors:
        print(f"SHARD RECONSTRUCTION FAILED — {len(errors)} problem(s):", file=sys.stderr)
        for e in errors[:40]:
            print(f"  ✗ {e}", file=sys.stderr)
        if len(errors) > 40:
            print(f"  … and {len(errors) - 40} more", file=sys.stderr)
        return 1

    if not args.quiet:
        print("SHARD RECONSTRUCTION OK — core + slices reconstruct the compact artifact exactly.")
        print("  " + " · ".join(notes))
        print("  zero rows lost · zero invented · zero duplicated · behavior blocks identical")
    return 0


if __name__ == "__main__":
    sys.exit(main())
