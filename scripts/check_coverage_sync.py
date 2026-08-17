#!/usr/bin/env python3
"""Coverage-prose sync guard — fail if the hand-written coverage prose drifts from data/.

WHY THIS EXISTS (memory: prompt-coverage-sync). The served context hand-enumerates the onboarded
local areas in alpha_system_prompt.md. Every onboarding must update every such place; a miss is
SILENT and ships a self-contradicting context that degrades answers (the v0.7.4 "Hamilton-only"
drift; the York omission in build_alpha_context.py's "Covered local areas" line that sat one unit
behind from York→Simcoe; line 13's "Schema target" missed in the Simcoe sync). This converts that
silent partial-update miss into a hard failure — mechanism over vigilance (memory:
pre-send-check-over-prose, data-integrity-guard).

CHECK (against data/ as the source of truth):
  AREA COMPLETENESS — every onboarded area (derived from geography_crosswalk) appears in each
  prose block that is SUPPOSED to enumerate all areas (anchored blocks below).

SCOPE NARROWED 2026-08-11 — the COUNT check is gone because the counts are gone. The served
context used to carry derived row counts in three places: the schema summary's `programs (N
rows)`-style lines, the COVERAGE INDEX's per-area "17 municipal programs, 24 local
organizations", and the Scope prose this file policed. All three rendered into the SHARED core,
so adding one local row to one area rewrote the block every user in the province reads — a full
golden gate and a ~$0.59 cold cache rewrite for a row nobody outside that area can use. The
counts were decoration (the model reads the rows themselves), so they went; this guard's count
check went with them. Live per-area counts are still reported by `validate_data.py` on every run
— off the served path, where they cost nothing.

What did NOT change, and must not: the AREA LIST. A family in an uncovered area gets no slice,
so "do you cover Ottawa?" is answerable only from the enumeration in core. Onboarding a new area
therefore still rewrites core and still needs a full gate (`landscape_onboarding_runbook.md`
§4A) — and this guard is still the thing that catches a half-finished onboarding.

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
    """Short, searchable area token: the row's SERVICE AREA minus any prefix. Reads the
    `service_area` column rather than inferring the area from the municipal tier — an
    inference that misfiles 193 of Ontario's 444 municipalities (`shard_classify` docstring)."""
    sa = geo_row["service_area"]
    for pre in _PREFIXES:
        if sa.startswith(pre):
            return sa[len(pre):].strip()
    return sa.strip()

def compute():
    # COVERED rows only. Since session S1 the crosswalk is a province-wide spine — a row for
    # every Ontario municipality, most of them flagged covered=false and carrying nothing but
    # a name. Those have no slice and no local tier, so the prose is not supposed to enumerate
    # them; counting them here would demand the served prompt list all 47 service areas.
    geo = [g for g in rows("geography_crosswalk.csv") if g.get("covered") != "false"]
    areas = []
    for g in geo:
        t = _area_token(g)
        if t not in areas:
            areas.append(t)
    return {"areas": areas}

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

    # 2. NO derived counts may reappear in the SERVED prose. The counts were removed on
    #    2026-08-11 so that a local row add/remove leaves core byte-identical (see the module
    #    docstring). Nothing stops someone reintroducing one in a later edit, and the failure
    #    would be silent — a re-widened gate that nobody notices until a wave costs a full
    #    suite over one row. So the guard is inverted: it now fails on a count, not without one.
    sp = file_cache.get("alpha_system_prompt.md") or open(p("alpha_system_prompt.md"), encoding="utf-8").read()
    served = sp.split("<!-- SERVED-PROMPT-START -->", 1)[-1]
    COUNT_PROSE = re.compile(
        r"\b\d+\s+(?:programs|municipal programs|federal/provincial|local resources|"
        r"local organizations|common diagnoses|multi-program interaction)", re.I)
    for m in COUNT_PROSE.finditer(served):
        line = served[:m.start()].count("\n") + 1
        errors.append(f"[alpha_system_prompt.md] a derived ROW COUNT is back in the served "
                      f"prose (~line {line} after the sentinel): {m.group(0)!r}. Counts were "
                      f"removed so a local row add leaves core byte-identical and its gate "
                      f"narrows to that area. Describe the data, don't count it.")

    if errors:
        sys.stderr.write("COVERAGE SYNC FAILED — prose drifted from data/:\n")
        for e in errors:
            sys.stderr.write("  ✗ " + e + "\n")
        sys.stderr.write("\nFix the prose in the named file(s), then re-run "
                         "scripts/regenerate_artifacts.sh. (See memory prompt-coverage-sync.)\n")
        return 1
    print(f"COVERAGE SYNC OK — areas {d['areas']} present in every enumerating prose block; "
          f"no derived row count in the served prose.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
