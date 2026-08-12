#!/usr/bin/env python3
"""
test_shard_reconstruction_negatives.py — prove the reconstruction check still BITES.

`check_shard_reconstruction.py` is the recall argument for sharding: it is the only thing
standing between "a row was silently mis-filed" and shipping. A check that passes is
worthless unless we know it can fail, and the 2026-08-11 duplication change made that
question live — the check had to start ACCEPTING a row in several artifacts, which is exactly
the loosening that could quietly turn it into "at least one destination, close enough".

So this test corrupts the real build, one failure mode at a time, and asserts the check
catches each. It is not a fixture: it runs against whatever `data/` currently holds, so it
keeps testing the check as the data grows.

The four modes, and why each has to fail:

  DROPPED           a row missing from a slice its fields put it in — the family that needs
                    it never sees it, and nothing else looks wrong.
  MIS-FILED         a row in a slice its fields do NOT put it in. Totals stay perfect; one
                    area gains a resource it can't use and another loses one it can. This is
                    the mode the 2026-08-10 negative test found set-equality blind to.
  OVER-DUPLICATED   a row in more slices than declared. The pre-2026-08-11 check caught this
                    for free (any duplication failed); after the change it has to be caught
                    against the manifest instead.
  UNDER-DUPLICATED  a multi-area body present in only some of the areas it serves. THE NEW
                    RISK the duplication change creates: it is indistinguishable from a
                    correct single-area row unless the manifest is consulted. If only one
                    of these tests matters, it is this one.

Usage:  python3 scripts/test_shard_reconstruction_negatives.py
Exit 0 = every mode is caught (and the clean build still passes); 1 = the check has a hole.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_alpha_context as bac
import check_shard_reconstruction as chk
import shard_classify


# ─────────────────────────── block surgery on rendered text ───────────────────────────

def _block_bounds(text: str, label: str) -> tuple:
    """(start, end) of the rendered block whose header is '--- <label>...'. A block runs to
    the next '--- ' line, the next '# ' heading, or the next section rule."""
    marker = f"\n--- {label}"
    i = text.find(marker)
    if i < 0:
        raise AssertionError(f"fixture block not found: {label!r}")
    start = i + 1
    ends = [text.find("\n--- ", start), text.find("\n# ", start), text.find("\n" + "=" * 8, start)]
    ends = [e for e in ends if e >= 0]
    return start, (min(ends) + 1) if ends else len(text)


def extract(text: str, label: str) -> str:
    a, b = _block_bounds(text, label)
    return text[a:b]


def drop(text: str, label: str) -> str:
    a, b = _block_bounds(text, label)
    return text[:a] + text[b:]


def insert_after(text: str, label: str, block: str) -> str:
    """Insert `block` immediately after the block headed `label`, so it lands under the same
    '# <table> (N rows)' heading and the parser reads it as that table."""
    _, b = _block_bounds(text, label)
    return text[:b] + block + text[b:]


def append_to_resources(text: str, block: str) -> str:
    """Append into an artifact's LOCAL RESOURCES block — the last rendered table in both a
    slice and the core, so the last '--- ' block in the text is a local_resources row."""
    last = text.rsplit("\n--- ", 1)[1].split("\n")[0]
    return insert_after(text, last, block)


# ─────────────────────────── the harness ───────────────────────────

def run(compact, core, slices) -> list:
    return chk.reconstruction_errors(compact, core, slices)[0]


def expect(name: str, errors: list, needle: str) -> bool:
    hit = [e for e in errors if needle in e]
    if hit:
        print(f"  ✓ {name}: caught — {hit[0][:120]}")
        return True
    print(f"  ✗ {name}: NOT CAUGHT. The check has a hole.", file=sys.stderr)
    for e in errors[:5]:
        print(f"      (it said: {e[:120]})", file=sys.stderr)
    return False


def pick_fixtures():
    """Choose live rows to corrupt: one multi-area resource (with its declared area set),
    one single-area resource, and a slice the multi-area one does NOT serve."""
    manifest = chk.declared_resource_destinations()
    rows = {r["resource_id"]: r for r in shard_classify.load("local_resources")}
    slugs = shard_classify.area_slugs()

    multi = next((rid for rid, d in manifest.items()
                  if len(d) > 1 and shard_classify.CORE not in d), None)
    assert multi, ("no multi-area local resource in data/ — the duplication path is untested. "
                   "Either the data changed or classify_resource regressed.")
    single = next(rid for rid, d in manifest.items()
                  if len(d) == 1 and shard_classify.CORE not in d)
    single_area = next(iter(manifest[single]))
    # The stranger slice must be foreign to BOTH fixtures. Excluding only the multi-area
    # one is not enough: if it lands on the single-area row's own area, test 2 "moves" that
    # row into the slice it already belongs to — a no-op corruption that the check correctly
    # does not flag, reported as "the check has a hole". Found 2026-08-12 running the E0c
    # blind fixture, where removing Halton made the two collide.
    stranger = next((s for s in slugs if s not in manifest[multi] and s != single_area), None)
    assert stranger, ("no slice is foreign to both fixture rows — with this few areas the "
                      "mis-filing corruption cannot be constructed, so the test would pass "
                      "vacuously. Pick different fixtures rather than skipping.")

    def label(rid):
        return f"{rid} ({rows[rid]['name']})"

    return {
        "multi": multi, "multi_label": label(multi), "multi_areas": sorted(manifest[multi]),
        "single": single, "single_label": label(single), "single_area": single_area,
        "stranger": stranger,
    }


def main():
    f = pick_fixtures()
    compact = bac.build_compact()
    core = bac.build_core()
    slices = {slug: bac.build_slice(slug) for slug in shard_classify.area_slugs()}

    print("SHARD RECONSTRUCTION — negative tests")
    print(f"  fixtures: multi-area {f['multi']} → {f['multi_areas']} · "
          f"single-area {f['single']} → {f['single_area']} · stranger slice {f['stranger']}")

    ok = True

    # Control: the real build must pass, or every result below is meaningless.
    base = run(compact, core, dict(slices))
    if base:
        print(f"  ✗ CONTROL: the clean build already fails ({len(base)} errors) — fix that first.",
              file=sys.stderr)
        for e in base[:5]:
            print(f"      {e}", file=sys.stderr)
        return 1
    print("  ✓ control: the clean build passes")

    # 1. DROPPED — a single-area resource missing from the one slice it belongs to.
    s = dict(slices)
    s[f["single_area"]] = drop(s[f["single_area"]], f["single_label"])
    ok &= expect("dropped", run(compact, core, s), "LOST")

    # 2. MIS-FILED — a single-area resource moved into a slice its catchment excludes.
    s = dict(slices)
    blk = extract(s[f["single_area"]], f["single_label"])
    s[f["single_area"]] = drop(s[f["single_area"]], f["single_label"])
    s[f["stranger"]] = append_to_resources(s[f["stranger"]], blk)
    ok &= expect("mis-filed", run(compact, core, s), "MIS-FILED")

    # 3. OVER-DUPLICATED — a declared 2-area body rendered into a third slice as well.
    s = dict(slices)
    blk = extract(s[f["multi_areas"][0]], f["multi_label"])
    s[f["stranger"]] = append_to_resources(s[f["stranger"]], blk)
    ok &= expect("over-duplicated (extra slice)", run(compact, core, s), "MIS-FILED")

    # 3b. OVER-DUPLICATED — the same block twice inside ONE artifact.
    s = dict(slices)
    a = f["multi_areas"][0]
    s[a] = insert_after(s[a], f["multi_label"], extract(s[a], f["multi_label"]))
    ok &= expect("over-duplicated (twice in one slice)", run(compact, core, s), "OVER-DUPLICATED")

    # 4. UNDER-DUPLICATED — the body kept in one declared area, removed from the other.
    #    The whole point of the manifest: without it this looks like a single-area row.
    s = dict(slices)
    s[f["multi_areas"][1]] = drop(s[f["multi_areas"][1]], f["multi_label"])
    errs = run(compact, core, s)
    ok &= expect("under-duplicated", errs, "MISSING from")

    # 5. The old rule, reintroduced: a multi-area body PROMOTED to core instead of duplicated.
    #    Regression guard — this is what the 2026-08-11 change removed, and it must not pass.
    s = dict(slices)
    blk = extract(s[f["multi_areas"][0]], f["multi_label"])
    for area in f["multi_areas"]:
        s[area] = drop(s[area], f["multi_label"])
    ok &= expect("promoted to core (the pre-2026-08-11 rule)",
                 run(compact, append_to_resources(core, blk), s), "MIS-FILED")

    if not ok:
        print("\nNEGATIVE TESTS FAILED — check_shard_reconstruction.py does not catch every "
              "mis-filing mode. Do not ship a data or classification change on it.", file=sys.stderr)
        return 1
    print("  all six corruptions caught · the check bites")
    return 0


if __name__ == "__main__":
    sys.exit(main())
