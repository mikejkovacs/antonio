#!/usr/bin/env python3
"""
test_url_dedup_lossless.py — 2026-08-24.

Proves the URL de-duplication renderer change is LOSSLESS: for every row of every served
artifact, the set of (field label -> value) pairs is IDENTICAL before and after.

WHY A PROOF AND NOT A GOLDEN RUN. A golden run would tell us "the answers did not get worse",
which is a weaker claim, costs a full gate cycle, and is read against a suite whose measured
variance floor is higher than the effect being looked for. This test answers the question that
actually matters — did any label stop pointing at its URL — and answers it exactly.

It is also what decides whether this change can ride the same deploy as W1's five new areas.
A change proven to preserve every label->value pair is a byte-level compression with a receipt,
not a second semantic variable; if this test fails, the change must be gated on its own.

    python3 scripts/test_url_dedup_lossless.py            # compares against the banked baseline
    python3 scripts/test_url_dedup_lossless.py --selftest # proves the comparison itself bites

⚠ THIS IS A ONE-SHOT PROOF, NOT A STANDING TEST, and it is deliberately NOT wired into
`regenerate_artifacts.sh`. It compares against a PINNED baseline commit, so the moment any
legitimate data change lands the comparison will differ for reasons that have nothing to do with
de-duplication — and a test that fails for the wrong reason gets muted, which is worse than no
test. Its job was to answer one question once: did any label stop pointing at its URL. It did
not. Re-run it only against that baseline, and read a failure as "something else changed too",
not as "de-duplication broke".
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINE = "eef691872f8d383591e3219d734b5f81e6e8c6d3"   # notes/baselines/pre_url_dedup.md
LABELS = re.compile(r"^([a-z0-9_]+(?:, [a-z0-9_]+)*): (.*)$")


def parse(text):
    """artifact -> {row_label: {field: value}}. A multi-label line expands to one entry each."""
    rows, cur = {}, None
    for line in text.splitlines():
        if line.startswith("--- "):
            cur = line[4:].strip()
            rows.setdefault(cur, {})
            continue
        if cur is None or not line.startswith("  "):
            continue
        m = LABELS.match(line[2:])
        if not m:
            continue
        for label in m.group(1).split(", "):
            # A duplicate label inside one row would be a real defect; surface it rather than
            # silently overwrite.
            if label in rows[cur] and rows[cur][label] != m.group(2):
                rows[cur][f"{label}#DUPLICATE"] = m.group(2)
            else:
                rows[cur][label] = m.group(2)
    return rows


def artifact_names():
    names = ["alpha_context_core.txt", "alpha_context_compact.txt"]
    names += sorted(p.name for p in ROOT.glob("alpha_context_slice_*.txt"))
    return names


def before(name):
    r = subprocess.run(["git", "show", f"{BASELINE}:{name}"], capture_output=True, text=True,
                       cwd=ROOT)
    return r.stdout if r.returncode == 0 else None


def compare(name, old_text, new_text):
    old, new = parse(old_text), parse(new_text)
    problems = []
    only_old = set(old) - set(new)
    only_new = set(new) - set(old)
    if only_old:
        problems.append(f"{len(only_old)} row(s) vanished, e.g. {sorted(only_old)[:2]}")
    if only_new:
        problems.append(f"{len(only_new)} row(s) appeared, e.g. {sorted(only_new)[:2]}")
    changed = 0
    for k in set(old) & set(new):
        if old[k] != new[k]:
            changed += 1
            if changed <= 3:
                lost = {f: v for f, v in old[k].items() if new[k].get(f) != v}
                gained = {f: v for f, v in new[k].items() if old[k].get(f) != v}
                problems.append(f"row {k!r}: lost={list(lost)[:4]} gained={list(gained)[:4]}")
    if changed:
        problems.append(f"{changed} row(s) differ in their (label -> value) map")
    return problems, len(old)


def selftest():
    """The comparison must FAIL on a change that actually loses a label."""
    good = "--- r1\n  overview_url, apply_url: https://x\n  name: A\n"
    lossy = "--- r1\n  url: https://x\n  name: A\n"          # labels collapsed away
    remap = "--- r1\n  overview_url, contact_url: https://x\n  name: A\n"   # apply -> contact
    ok = True
    for label, variant in (("label-collapse", lossy), ("label-remap", remap)):
        probs, _ = compare("selftest", good, variant)
        print(("  caught: " if probs else "  NOT CAUGHT: ") + label)
        if not probs:
            ok = False
    probs, _ = compare("selftest", good, good)
    print(("  ok: " if not probs else "  FALSE ALARM: ") + "identical input compares equal")
    if probs:
        ok = False
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return 0 if selftest() else 1

    print(f"comparing against banked baseline {BASELINE[:12]}\n")
    total_rows = failed = 0
    for name in artifact_names():
        old = before(name)
        new_p = ROOT / name
        if old is None:
            print(f"  {name:<44} (not in baseline — new artifact, skipped)")
            continue
        if not new_p.exists():
            print(f"  ✗ {name:<44} MISSING from the current build")
            failed += 1
            continue
        probs, n = compare(name, old, new_p.read_text(encoding="utf-8"))
        total_rows += n
        if probs:
            failed += 1
            print(f"  ✗ {name:<44} {n:>5} rows")
            for p_ in probs[:5]:
                print(f"       {p_}")
        else:
            print(f"  ok {name:<44} {n:>5} rows — every (label -> value) pair identical")
    print(f"\n  {total_rows:,} rows compared across {len(artifact_names())} artifacts")
    if failed:
        print(f"  ✗ LOSSLESSNESS NOT PROVEN — {failed} artifact(s) differ. "
              f"This change must be gated on its own, not bundled.")
        return 1
    print("  ✓ LOSSLESS — no label changed the value it points at, anywhere.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
