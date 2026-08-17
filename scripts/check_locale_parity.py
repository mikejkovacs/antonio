#!/usr/bin/env python3
"""
check_locale_parity.py — the drift guard on the locale matcher.

Locale routing exists twice: `web/lib/locale.ts` serves real caregivers, and
`scripts/locale_match.py` picks the slice for the sharded arm of the golden gate. Two
implementations of one decision is a standing invitation to drift, and drift here is
invisible in the worst way — the gate would certify a slice selection production never
makes, and the diff would still come back clean.

So this runs BOTH over `scripts/locale_fixtures.json` and checks two things:
  1. each implementation matches the fixture's expected areas, and
  2. the two implementations agree with each other, case by case.

The Node half compiles lib/locale.ts with the repo's own tsc (web/scripts/locale_parity.mjs),
so it exercises the real serving code, not a transcription of it. If web/node_modules is
missing, this FAILS rather than skipping: a guard that quietly opts out is worse than no
guard, because it reads as green.

Usage:  python3 scripts/check_locale_parity.py [--quiet]
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import locale_match  # noqa: E402

FIXTURES = ROOT / "scripts" / "locale_fixtures.json"
WEB = ROOT / "web"


def run_node() -> dict:
    if not (WEB / "node_modules" / ".bin" / "tsc").exists():
        sys.stderr.write(
            "ERROR: web/node_modules is missing, so the RUNTIME matcher cannot be run.\n"
            "       Install it (cd web && npm ci) — this check does not skip.\n")
        sys.exit(1)
    proc = subprocess.run(
        ["node", "scripts/locale_parity.mjs"], cwd=WEB,
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        sys.stderr.write("ERROR: web/scripts/locale_parity.mjs failed:\n" + proc.stderr)
        sys.exit(1)
    return json.loads(proc.stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    fixtures = json.loads(FIXTURES.read_text(encoding="utf-8"))
    node = run_node()

    failures = []
    checked = 0

    # The signal cases compare the WHOLE result (areas + the exact signal text) between the
    # two implementations, and the fixture's own expectation against a distinguishing
    # substring. Full-text equality is what makes this a drift guard; substring
    # expectations are what keep the fixture file readable when the wording is tuned.
    for case, ts in zip(fixtures.get("locale_cases", []), node.get("locale_cases", [])):
        checked += 1
        py = locale_match.detect_locale(case["turns"])
        if py != ts:
            failures.append(f"[DRIFT]  {case['name']}: python {py} vs runtime {ts}")
        if py["areas"] != case["expect_areas"]:
            failures.append(f"[python] {case['name']}: expected areas "
                            f"{case['expect_areas']}, got {py['areas']}")
        want = case["expect_signal"]
        if want is None:
            if py["signal"] is not None:
                failures.append(f"[python] {case['name']}: expected no signal, got {py['signal']!r}")
        elif py["signal"] is None or want not in py["signal"]:
            failures.append(f"[python] {case['name']}: signal should contain {want!r}, "
                            f"got {py['signal']!r}")

    for kind, runner in (
        ("text_cases", lambda c: locale_match.areas_in_text(c["text"])),
        ("conversation_cases", lambda c: locale_match.detect_areas(c["turns"])),
    ):
        cases = fixtures[kind]
        got_node = node[kind]
        if len(got_node) != len(cases):
            failures.append(f"{kind}: runtime returned {len(got_node)} results for {len(cases)} fixtures")
            continue
        for case, ts in zip(cases, got_node):
            checked += 1
            py = runner(case)
            if py != case["expect"]:
                failures.append(f"[python] {case['name']}: expected {case['expect']}, got {py}")
            if ts != case["expect"]:
                failures.append(f"[runtime] {case['name']}: expected {case['expect']}, got {ts}")
            if py != ts:
                failures.append(f"[DRIFT]  {case['name']}: python {py} vs runtime {ts}")

    if failures:
        sys.stderr.write("LOCALE PARITY FAILED\n" + "\n".join("  " + f for f in failures) + "\n")
        sys.exit(1)
    if not args.quiet:
        sys.stderr.write(
            f"LOCALE PARITY OK — {checked} fixtures, python == runtime == expected\n")


if __name__ == "__main__":
    main()
