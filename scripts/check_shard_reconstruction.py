#!/usr/bin/env python3
"""
check_shard_reconstruction.py — RECALL BY CONSTRUCTION, observed rather than argued.

The sharding design's whole safety claim (`notes/retrieval_design.md` §4.4) is that a
correctly-sliced context omits no fact any query from that user could need. That claim rests
on classification being TOTAL and EXACT: every row the served compact artifact renders must
appear in precisely the set of artifacts `shard_classify` declares for it — no more, no
fewer — and every row those artifacts render must come from the compact one. Nothing about
that is provable by reading the classifier: a mis-filed row looks like correct code. So this
script proves it at the ARTIFACT level, by comparing the rendered row blocks themselves.

A row block is the renderer's own output for one CSV row — the `--- <label>` line plus its
indented fields, byte-for-byte. Comparing rendered text (not CSV rows) also catches a field
filter or truncation cap that diverges between modes, which a CSV-level check would miss.

DUPLICATION IS NOW DECLARED, NOT FORBIDDEN (2026-08-11). A local resource serving several
covered service areas renders into EACH of their slices rather than being promoted to core
(`shard_classify`'s docstring has the rule and the reason). That makes "this row appears
twice" no longer a bug on its face — so the check does NOT loosen to "at least once", which
would silently accept a row landing in an area it doesn't serve. Instead it gets STRICTER in
the one way that matters: it derives the expected destination set per row and requires the
artifacts to match it EXACTLY. Four distinct failures each have to fail it:

    dropped            row missing from an artifact its fields put it in
    mis-filed          row present in an artifact its fields do NOT put it in
    over-duplicated    row in more artifacts than declared (e.g. an extra slice, or twice
                       inside one artifact)
    under-duplicated   row in fewer artifacts than declared

The two derivations are kept INDEPENDENT on purpose and cross-checked against each other:

  1. DECLARED — `shard_classify.classify_all()` reading `data/*.csv`. The manifest.
  2. RENDERED — re-derived from each block's OWN rendered text: a program's
     `serves_municipalities`, a crosswalk row's `municipality`, an interaction's `prog_`
     references. This is what catches a renderer whose field filter drops the very column
     the classification depends on — the artifact would look internally consistent and be
     unroutable.

Set equality alone was never enough, and a negative test proved it: moving a Hamilton program
into the Peel slice keeps the totals perfect while hiding the program from every Hamilton
family. Hence the placement half. `scripts/test_shard_reconstruction_negatives.py` re-proves
all four failure modes against the live build on every run.

WHAT IS DELIBERATELY NOT COMPARED (whitelisted): the prose. The schema overview is reworked by
design — the per-area two-tier narratives move from the core copy into their slices, and the
core gains the coverage index. Those deltas are the point of the rework, so the script checks
prose separately and loosely: the system prompt and decline templates must be byte-identical
in core and compact (they are behavior, and a silent divergence there would be serious), and
each area's routing prose must appear in that area's slice.

Usage:
    python3 scripts/check_shard_reconstruction.py           # build in memory, compare, report
    python3 scripts/check_shard_reconstruction.py --quiet    # only print on failure
Exit 0 = equivalent, 1 = a row was lost, invented, mis-filed, or duplicated off its manifest.
"""
import argparse
import re
import sys
from collections import Counter, defaultdict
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


def label_of(block: str) -> str:
    return block.split("\n")[0][4:]


def rendered_destinations(table: str, block: str, muni_map: dict, slice_program_ids: dict) -> set:
    """The SET of artifacts this row belongs in, re-derived from its OWN rendered fields —
    never from the classifier's answer. Returns area slugs and/or shard_classify.CORE. An
    empty set means the row's own fields place it nowhere, which is itself a failure."""
    core = shard_classify.CORE

    if table == "programs":
        if field(block, "jurisdiction") != "local_on":
            return {core}
        areas = shard_classify.areas_of_serves(field(block, "serves_municipalities"), muni_map)
        # A local program must resolve to exactly ONE area. Programs do not duplicate: a
        # municipal program is delivered by one service system manager. Anything else is a
        # data error, surfaced here as "belongs nowhere" so it can't pass silently.
        return areas if len(areas) == 1 else set()

    if table == "local_resources":
        if field(block, "jurisdiction") == "provincial_on":
            return {core}
        # THE DUPLICATING CLASS: every covered area this body's own catchment names.
        return shard_classify.areas_of_serves(field(block, "serves_municipalities"), muni_map)

    if table == "geography_crosswalk":
        want = shard_classify.service_area_of(field(block, "municipality"), muni_map)
        return {want} if want else set()

    if table == "joins":
        pid = field(block, "program_id")
        return next(({s} for s, ids in slice_program_ids.items() if pid in ids), {core})

    if table == "interactions":
        if field(block, "interaction_id") in shard_classify.INTERACTION_CORE_OVERRIDES:
            return {core}
        refs = set(re.findall(r"\bprog_[a-z0-9_]+", block))
        areas = {s for s, ids in slice_program_ids.items() if refs & ids}
        # >1 area = a province-wide rule (validator enforces the allowlist) -> core.
        return areas if len(areas) == 1 else {core}

    # requirements / evidence_types / diagnoses / fund_spend_catalog are shared vocabulary.
    return {core}


def section(text: str, title: str) -> str:
    """The body of one '==== TITLE ====' section, for the prose-identity checks."""
    marker = f"\n{title}\n"
    i = text.find(marker)
    if i < 0:
        return ""
    start = text.index("\n", i + len(marker)) + 1  # skip the closing rule line
    j = text.find("\n" + "=" * 78, start)
    return text[start: j if j >= 0 else len(text)].strip()


def declared_resource_destinations() -> dict:
    """THE EXPECTED-DUPLICATION MANIFEST: resource_id -> the destination set
    `shard_classify` declares for it. Derived from data/, independently of the artifacts."""
    return shard_classify.classify_all()["_"]["resource_destinations"]


def reconstruction_errors(compact: str, core: str, slices: dict) -> tuple:
    """Compare the artifacts. Returns (errors, notes) — both lists of strings.

    Split out of main() so `test_shard_reconstruction_negatives.py` can feed it deliberately
    corrupted artifacts and prove each failure mode is actually caught."""
    compact_rows = row_blocks(compact)
    core_rows = row_blocks(core)
    slice_rows = {slug: row_blocks(text) for slug, text in slices.items()}
    sharded = {shard_classify.CORE: core_rows, **slice_rows}

    errors, notes = [], []

    # WHERE each row block actually landed: key -> {artifact: multiplicity}.
    where = defaultdict(dict)
    for artifact, rows in sharded.items():
        for key, n in rows.items():
            where[key][artifact] = n

    # ── 1. Nothing lost, nothing invented ────────────────────────────────────────
    for key, n in compact_rows.items():
        if not where.get(key):
            errors.append(f"LOST: {key[0]} {label_of(key[1])} renders in the compact artifact "
                          f"but in neither core nor any slice")
    for key in where:
        if key not in compact_rows:
            errors.append(f"INVENTED ×{sum(where[key].values())} in "
                          f"{'+'.join(sorted(where[key]))}: {key[0]} {label_of(key[1])}")

    # ── 2. Exactly the declared destination set — no more, no fewer ──────────────
    # DECLARED comes from classification (the manifest); RENDERED is re-derived from each
    # block's own text. Both are compared against WHERE the block actually landed, and
    # against each other, so neither derivation can cover for the other.
    muni_map = shard_classify.municipality_area_map()
    slice_program_ids = {
        slug: {field(b, "program_id") for (t, b) in rows if t == "programs"}
        for slug, rows in slice_rows.items()
    }
    manifest = declared_resource_destinations()

    for key in set(compact_rows) | set(where):
        table, block = key
        actual = where.get(key, {})
        rendered = rendered_destinations(table, block, muni_map, slice_program_ids)

        # 2a. A block must never appear twice INSIDE one artifact.
        expect_each = compact_rows.get(key, 1)
        for artifact, n in actual.items():
            if n != expect_each:
                errors.append(f"OVER-DUPLICATED ×{n} inside {artifact} (compact renders it "
                              f"{expect_each}×): {table} {label_of(block)}")

        # 2b. The set of artifacts must equal what the row's OWN fields say.
        if set(actual) != rendered:
            missing = sorted(rendered - set(actual))
            extra = sorted(set(actual) - rendered)
            bits = []
            if extra:
                bits.append(f"MIS-FILED in {'+'.join(extra)}")
            if missing:
                bits.append(f"MISSING from {'+'.join(missing)}")
            errors.append(f"{' and '.join(bits)}: {table} {label_of(block)} — its own rendered "
                          f"fields place it in {sorted(rendered) or ['nowhere']}, the artifacts "
                          f"put it in {sorted(actual) or ['nowhere']}")

        # 2c. The manifest and the rendered fields must agree. A disagreement means the
        # renderer dropped or altered the very column classification reads — the artifact
        # would look self-consistent and still be unroutable.
        if table == "local_resources":
            rid = field(block, "resource_id")
            declared = manifest.get(rid)
            if declared is None:
                errors.append(f"UNDECLARED: local_resources {label_of(block)} has no row in the "
                              f"classification manifest (resource_id {rid!r} not in data/)")
            elif declared != rendered:
                errors.append(f"MANIFEST DISAGREEMENT: local_resources {label_of(block)} — "
                              f"classification declares {sorted(declared)}, the rendered block's "
                              f"own fields say {sorted(rendered)}. The renderer is dropping or "
                              f"changing a field classification depends on.")

    # ── 3. Behavior blocks must not diverge silently between compact and core ────
    for title in ("SYSTEM PROMPT", "DECLINE LANGUAGE TEMPLATES"):
        if section(compact, title) != section(core, title):
            errors.append(f"PROSE DIVERGENCE: '{title}' differs between compact and core "
                          f"(this block is behavior — it must be byte-identical)")

    # ── 4. Each area's routing prose must actually reach its slice ───────────────
    for slug in slices:
        for para in bac.area_routing_prose(slug).split("\n\n"):
            if para.strip() and para.strip() not in slices[slug]:
                errors.append(f"ROUTING PROSE MISSING from slice '{slug}': {para.strip()[:60]}…")

    # ── notes ───────────────────────────────────────────────────────────────────
    dup = {rid: d for rid, d in manifest.items() if len(d) > 1}
    notes.append(f"{sum(compact_rows.values()):,} rendered rows in the compact artifact")
    notes.append(f"core carries {sum(core_rows.values()):,}")
    for slug in slices:
        notes.append(f"slice {slug} carries {sum(slice_rows[slug].values()):,}")
    notes.append(f"declared duplication: {len(dup)} resource(s) across "
                 f"{len({s for d in dup.values() for s in d})} slice(s), "
                 f"{sum(len(d) for d in dup.values())} renderings")
    return errors, notes


def main():
    ap = argparse.ArgumentParser(description="Prove core+slices reconstruct the compact artifact.")
    ap.add_argument("--quiet", action="store_true", help="only print on failure")
    args = ap.parse_args()

    errors, notes = reconstruction_errors(
        bac.build_compact(),
        bac.build_core(),
        {slug: bac.build_slice(slug) for slug in shard_classify.area_slugs()},
    )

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
        print("  zero lost · zero invented · zero mis-filed · duplication exactly as declared")
    return 0


if __name__ == "__main__":
    sys.exit(main())
