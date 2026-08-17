#!/usr/bin/env python3
"""
measure_readmit_collisions.py — what actually breaks if the 187 pruned names come back.

THE QUESTION THIS ANSWERS, in the owner's own framing (2026-08-17): "reference it against a
list we have. If there's no conflict, then we know. If there is a conflict, we just ask."
So: of the 187 names session S1 pruned, how many resolve to exactly one area with no
conflict (they just work), how many genuinely clash (they route to the ask), and how many
are ordinary words that would fire on prose?

WHY THIS EXISTS. S1 pruned 233 aliases to 46 on the rule "was this place its own incorporated
municipality before amalgamation" — a fact about municipal history, not about what families
write. It dropped Bramalea, Clarkson, Keswick, Malton, Aldershot. W0 then measured the cost:
`detect_locale("we live in Bramalea")` returns NO area and NO signal, the model answers from
training knowledge, and it named TransHelp in 4 of 10 samples. It was right every time, which
is the danger. The answer — Bramalea, Brampton, peel — has been sitting in
`scripts/fixtures/pruned_former_names.csv` the whole time.

Nothing here touches `data/` or any served artifact. It is a measurement, not a build.

    python3 scripts/measure_readmit_collisions.py
    python3 scripts/measure_readmit_collisions.py --json
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_locale_matcher as blm   # noqa: E402 — the rules live there, never restated here
import locale_match as lm            # noqa: E402 — for the live token set and the similarity fn

PRUNED = ROOT / "scripts" / "fixtures" / "pruned_former_names.csv"


def load_pruned():
    with PRUNED.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def classify():
    live = lm._load()["tokens"]                     # token -> area slug, as shipped today
    rows = load_pruned()

    proposed = defaultdict(set)                     # normalised token -> {area slugs}
    origin = defaultdict(list)                      # token -> [(name, municipality, area)]
    for r in rows:
        key = blm.normalize(r["dropped_name"])
        proposed[key].add(r["area_slug"])
        origin[key].append((r["dropped_name"], r["municipality"], r["area_slug"]))

    clean, clash_live, clash_each, risky = [], [], [], []
    for key, areas in sorted(proposed.items()):
        name = origin[key][0][0]
        bare_words = len(key.split())
        # the builder's own exclusion rules, imported not restated
        if bare_words == 1 and len(key) < blm.MIN_BARE_ALIAS_CHARS:
            risky.append((name, key, areas, f"bare form under {blm.MIN_BARE_ALIAS_CHARS} chars"))
            continue
        if bare_words == 1 and name in blm.RISKY_BARE_ALIASES:
            risky.append((name, key, areas, blm.RISKY_BARE_ALIASES[name]))
            continue
        if key in live:
            if live[key] in areas and len(areas) == 1:
                continue                            # already reachable; nothing to re-admit
            clash_live.append((name, key, areas, live[key]))
            continue
        if len(areas) > 1:
            clash_each.append((name, key, areas, None))
            continue
        clean.append((name, key, areas, origin[key][0][1]))
    return live, rows, clean, clash_live, clash_each, risky


def fuzzy_risk(live, clean):
    """Adding tokens changes FUZZY behaviour too — a new token can sit close enough to an
    existing one that a mangled input can no longer be told apart. `malton` against `halton`
    is the worked example: 0.83 similarity, and Halton is a live AREA name."""
    out = []
    pool = list(live.keys()) + [k for _n, k, _a, _m in clean]
    for name, key, areas, _muni in clean:
        best = None
        for other in pool:
            if other == key:
                continue
            s = lm._similarity(key, other)
            if best is None or s > best[1]:
                best = (other, s)
        if best and best[1] >= blm.FUZZY_PROPOSE:
            out.append((name, key, best[0], round(best[1], 3), sorted(areas)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    live, rows, clean, clash_live, clash_each, risky = classify()
    fz = fuzzy_risk(live, clean)

    if args.json:
        print(json.dumps({
            "pruned_names": len(rows), "live_tokens": len(live),
            "clean": [{"name": n, "token": k, "areas": sorted(a)} for n, k, a, _ in clean],
            "clash_with_live": [{"name": n, "token": k, "wants": sorted(a), "live_area": l}
                                for n, k, a, l in clash_live],
            "clash_with_each_other": [{"name": n, "token": k, "areas": sorted(a)}
                                      for n, k, a, _ in clash_each],
            "risky_bare": [{"name": n, "token": k, "reason": r} for n, k, _a, r in risky],
            "fuzzy_near": [{"name": n, "token": k, "near": o, "score": s} for n, k, o, s, _ in fz],
        }, indent=1))
        return

    print(f"\nRE-ADMIT MEASUREMENT — {len(rows)} pruned names against {len(live)} live tokens\n")
    print(f"  CLEAN (one area, no conflict — these just work)        {len(clean):>4}")
    print(f"  CLASH with a live token                                {len(clash_live):>4}")
    print(f"  CLASH with each other (two areas claim the name)       {len(clash_each):>4}")
    print(f"  RISKY bare form (ordinary word / too short)            {len(risky):>4}")
    print(f"  {'-'*54}")
    print(f"  total dispositioned                                    "
          f"{len(clean)+len(clash_live)+len(clash_each)+len(risky):>4}\n")

    for label, items in (("CLASH with a live token — these route to the ASK", clash_live),
                         ("CLASH with each other — these route to the ASK", clash_each),
                         ("RISKY bare form — keep excluded, qualified forms still work", risky)):
        if items:
            print(f"  {label}")
            for n, k, a, extra in items:
                print(f"    {n:<26} {'|'.join(sorted(a)):<22} {extra or ''}")
            print()

    if fz:
        print("  FUZZY NEAR-MISSES introduced (a mangled input could confuse these)")
        for n, k, other, s, a in sorted(fz, key=lambda x: -x[3]):
            print(f"    {n:<26} ~ {other:<26} {s}   -> {'|'.join(a)}")
        print()

    ex = [c for c in clean if c[0] in ("Bramalea", "Clarkson", "Keswick", "Malton", "Aldershot")]
    if ex:
        print("  THE NAMES W0 MEASURED THE COST OF:")
        for n, k, a, muni in ex:
            print(f"    {n:<26} -> {muni:<18} -> {'|'.join(sorted(a))}")
        print()


if __name__ == "__main__":
    main()
