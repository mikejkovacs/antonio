#!/usr/bin/env python3
"""
w1_derive_wave_areas.py — session W1, 2026-08-21. Derives the gate's `--wave-areas` list.

WHY THIS EXISTS. `diff_golden_arms.py` HARD-FAILS when the control arm's wave context did not
hold every area the treatment attached — a control thinner than the treatment inverts what the
gate measures, and the "regression" is then the control failing, backwards. That failure is
only discoverable AFTER both arms have run and been paid for.

The W1 block says the list is "re-derived at run time: the five new areas + every covered area
whose scenarios run in the §4A subset", and warns explicitly: *derive the list right rather
than paying a run to find out.* This is that derivation, done mechanically.

It computes exactly what the treatment arm will attach — `run_golden_tests.scenario_areas` in
`sharded` mode, including running the production matcher for `area: "auto"` scenarios — and
unions it with the areas under test.

    python3 scripts/w1_derive_wave_areas.py                    # the whole suite
    python3 scripts/w1_derive_wave_areas.py --ids 3,7,28,72    # a §4A subset

Prints the `--wave-areas` value and the full control-arm command. Costs nothing: no API call,
no model, just the matcher.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

# The areas this wave onboards. They are included unconditionally: a new area's slice must be
# in the control even if some scenario set happens not to attach it, because the point of the
# control is to hold the whole wave's content in one undivided block.
import os as _os
WAVE_UNDER_TEST = _os.environ.get("WAVE_UNDER_TEST", "ottawa,durham,waterloo,london,niagara").split(",")


def main():
    ids = None
    argv = sys.argv[1:]
    for i, a in enumerate(argv):
        if a == "--ids" and i + 1 < len(argv):
            ids = {int(x) for x in argv[i + 1].replace(" ", "").split(",") if x}
        elif a.startswith("--ids="):
            ids = {int(x) for x in a.split("=", 1)[1].replace(" ", "").split(",") if x}

    import golden_scenarios
    import locale_match

    scenarios = [s for s in golden_scenarios.SCENARIOS if ids is None or s["id"] in ids]
    if ids:
        missing = ids - {s["id"] for s in scenarios}
        if missing:
            print(f"ERROR: --ids names scenarios that do not exist: {sorted(missing)}",
                  file=sys.stderr)
            return 1

    attached, by_area, auto_ids, core_only = set(), {}, [], []
    for sc in scenarios:
        area = sc.get("area")
        if area == "auto":
            # Reproduce the production matcher on the scenario's own first user message,
            # exactly as the sharded arm does on a live turn.
            first = sc.get("user_query")
            turns = sc.get("turns") or []
            if turns and turns[0].get("user_query"):
                first = turns[0]["user_query"]
            areas = locale_match.detect_areas([{"role": "user", "content": first or ""}])
            auto_ids.append(sc["id"])
        elif area is None:
            areas = []
            core_only.append(sc["id"])
        else:
            areas = [area] if isinstance(area, str) else list(area)
        for a in areas:
            attached.add(a)
            by_area.setdefault(a, []).append(sc["id"])

    control = sorted(set(WAVE_UNDER_TEST) | attached)
    extra = sorted(attached - set(WAVE_UNDER_TEST))

    print(f"scenarios in scope: {len(scenarios)}"
          f"{'' if ids is None else ' (subset)'}")
    print(f"  core-only (area=None), attach nothing: {len(core_only)} → {core_only}")
    if auto_ids:
        print(f"  area='auto', matcher-decided: {auto_ids}")
    print()
    print("AREAS THE TREATMENT WILL ATTACH:")
    for a in sorted(attached):
        print(f"  {a:10s} {len(by_area[a]):3d} scenario(s)  {sorted(by_area[a])}")
    print()
    print(f"the five areas under test: {', '.join(WAVE_UNDER_TEST)}")
    print(f"covered areas also attached by the subset: "
          f"{', '.join(extra) if extra else '(none)'}")
    print()
    print("--wave-areas " + ",".join(control))
    print()
    print("CONTROL ARM:")
    print(f"  python3 scripts/run_golden_tests.py --context-mode wave \\")
    print(f"      --wave-areas {','.join(control)} \\")
    print(f"      --thinking disabled{'' if ids is None else ' --ids ' + ','.join(str(i) for i in sorted(ids))} \\")
    print(f"      --out arm_control.json")
    print("TREATMENT ARM:")
    print(f"  python3 scripts/run_golden_tests.py --context-mode sharded \\")
    print(f"      --thinking disabled{'' if ids is None else ' --ids ' + ','.join(str(i) for i in sorted(ids))} \\")
    print(f"      --out arm_wave.json")
    print()
    print("⚠ RUN THE ARMS SEQUENTIALLY. R1 ran them concurrently, 15 calls timed out and it "
          "cost ≈$8-9 in forced cold rewrites.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
