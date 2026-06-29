#!/usr/bin/env python3
"""Coverage-prose sync guard — fail if the hand-written coverage prose drifts from data/.

WHY THIS EXISTS (memory: prompt-coverage-sync). The served context hand-enumerates the onboarded
local areas and the program/interaction/resource COUNTS in ~7 places across two files
(alpha_system_prompt.md + the schema summary in build_alpha_context.py). Every onboarding must
update ALL of them; a miss is SILENT and ships a self-contradicting context that degrades answers
(the v0.7.4 "Hamilton-only" drift; the York omission in build_alpha_context.py's "Covered local
areas" line that sat one unit behind from York→Simcoe; line 13's "Schema target" missed in the
Simcoe sync). This converts that silent partial-update miss into a hard failure — mechanism over
vigilance (memory: pre-send-check-over-prose, data-integrity-guard).

CHECKS (against data/ as the source of truth):
  1. AREA COMPLETENESS — every onboarded area (derived from geography_crosswalk) appears in each
     prose block that is SUPPOSED to enumerate all areas (anchored blocks below).
  2. COUNTS — the live Scope counts in alpha_system_prompt.md equal the computed data counts.

It does NOT police the dated Version changelog at the top of alpha_system_prompt.md (those are
historical entries; see the separate note in prompt-coverage-sync about the changelog being served).

Run standalone (CI + regenerate_artifacts.sh):  python3 scripts/check_coverage_sync.py
Exit 0 = in sync; exit 1 = drift (with a precise per-location message).
"""
import csv, os, re, sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
def p(*a): return os.path.join(ROOT, *a)
def rows(name): return list(csv.DictReader(open(p("data", name), encoding="utf-8")))

# ── derive the canonical area set + counts from data ──────────────────────────
_PREFIXES = ["Regional Municipality of ", "Region of ", "County of ",
             "District Municipality of ", "United Counties of ", "City of ", "Town of "]
def _area_token(geo_row):
    """Short, searchable area token: single-tier -> municipality; lower-tier -> upper_tier minus prefix."""
    if geo_row["municipality_type"] == "single_tier":
        return geo_row["municipality"]
    ut = geo_row["upper_tier"]
    for pre in _PREFIXES:
        if ut.startswith(pre):
            return ut[len(pre):].strip()
    return ut.strip()

def compute():
    progs = rows("programs.csv")
    municipal = sum(1 for r in progs if r["jurisdiction"] == "local_on")
    geo = rows("geography_crosswalk.csv")
    areas = []
    for g in geo:
        t = _area_token(g)
        if t not in areas:
            areas.append(t)
    return {
        "areas": areas,
        "n_programs": len(progs),
        "n_municipal": municipal,
        "n_fedprov": len(progs) - municipal,
        "n_interactions": len(rows("program_interactions.csv")),
        "n_local": len(rows("local_resources.csv")),
        "n_diagnoses": len(rows("diagnoses.csv")),
    }

# ── the prose blocks that MUST enumerate every area (file, start_anchor, end_anchor) ──
# Each is a spot whose job is to list all onboarded areas. A contrastive sentence that names
# only a subset (e.g. "in PEEL ... but in HALTON ...") is deliberately NOT listed here.
AREA_BLOCKS = [
    # Only the still-HAND-WRITTEN served enumerations are guarded. Two classes are intentionally absent:
    #  - the "**Schema target:**" line — lives ABOVE the SERVED-PROMPT-START sentinel (human-only, not embedded);
    #  - the build_alpha_context.py schema-summary enumerations (LOCAL TIER header / geography_crosswalk list /
    #    "Covered local areas") — now COMPUTED from geography_crosswalk via _area_groups (the MEDIUM change),
    #    so they can't drift and there are no literal names left to check.
    ("alpha_system_prompt.md", "Layer 1 includes a municipal layer for", "the grounding rule below governs"),
    ("alpha_system_prompt.md", "the family's municipality is in the local tier (", ")"),
]

def _segment(text, start, end):
    i = text.find(start)
    if i < 0:
        return None
    j = text.find(end, i + len(start))
    return text[i: j if j >= 0 else i + 600]

def main():
    d = compute()
    errors = []

    # 1. area completeness per anchored block
    file_cache = {}
    for fname, start, end in AREA_BLOCKS:
        if fname not in file_cache:
            file_cache[fname] = open(p(fname), encoding="utf-8").read()
        seg = _segment(file_cache[fname], start, end)
        if seg is None:
            errors.append(f"[{fname}] coverage block not found (anchor moved?): {start!r} — "
                          f"update AREA_BLOCKS in check_coverage_sync.py")
            continue
        missing = [a for a in d["areas"] if a not in seg]
        if missing:
            errors.append(f"[{fname}] block {start!r} is missing area(s) {missing} "
                          f"(expected all of {d['areas']})")

    # 2. counts in the live Scope of alpha_system_prompt.md
    sp = file_cache.get("alpha_system_prompt.md") or open(p("alpha_system_prompt.md"), encoding="utf-8").read()
    required_phrases = [
        (f"{d['n_programs']} programs", "total program count"),
        (f"{d['n_fedprov']} federal/provincial + {d['n_municipal']} municipal", "fed/prov + municipal split"),
        (f"{d['n_diagnoses']} common diagnoses", "diagnosis count"),
        (f"{d['n_interactions']} multi-program interaction", "interaction count"),
        (f"{d['n_municipal']} municipal programs and {d['n_local']} local resources", "municipal + local-resource totals"),
    ]
    for phrase, label in required_phrases:
        if phrase not in sp:
            errors.append(f"[alpha_system_prompt.md] Scope {label} stale/missing — "
                          f"expected the phrase {phrase!r} (computed from data/)")

    if errors:
        sys.stderr.write("COVERAGE SYNC FAILED — prose drifted from data/:\n")
        for e in errors:
            sys.stderr.write("  ✗ " + e + "\n")
        sys.stderr.write("\nFix the prose in the named file(s), then re-run "
                         "scripts/regenerate_artifacts.sh. (See memory prompt-coverage-sync.)\n")
        return 1
    print(f"COVERAGE SYNC OK — areas {d['areas']} + counts "
          f"({d['n_programs']} programs / {d['n_municipal']} municipal / {d['n_interactions']} interactions / "
          f"{d['n_local']} local resources) consistent across all enumerating prose blocks.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
