#!/usr/bin/env python3
"""
strip_area_for_blind_validation.py — remove one covered service area from a THROWAWAY copy
of this repo, so the onboarding protocol can be run against it blind and scored.

WHY THIS EXISTS. `landscape_onboarding_runbook.md` §4 claims to find what exists in an area.
Nobody had ever measured whether it does — the 41-area Ontario sprint would have inherited
its blind spots 41 times over before anyone found out. Session E0c measures it the only way
that is honest: delete an area we have already built to the six-test bar (Halton), run the
protocol as if the area were new, and score the result against what was deleted. This script
is the deletion, and its answer key is the score sheet.

MECHANICAL BY CONSTRUCTION. Which rows belong to the area is decided by
`scripts/shard_classify.py` — the same module that decides which slice each row renders into —
never by grepping for the area's name. A hand-picked strip would quietly leave the rows the
author forgot, and those are exactly the rows a recovery rate needs to count.

THE ONE SUBTLETY: cross-area resources. A regional body that serves the stripped area AND a
covered one (DSO Central West serves Peel and Halton; Ontario Health atHome HNHB serves
Hamilton and Halton) is NOT deleted — the other area still needs it. Instead the stripped
area's municipalities come out of its `serves_municipalities`, which is exactly what the row
would have looked like had the area never been onboarded. The answer key records the removed
catchment, because "extend the existing row" is a thing the protocol is supposed to get right
and a blind run that authors a duplicate body has made a real mistake.

    # from inside the blind COPY (not a git repo — see the guard below)
    python3 scripts/strip_area_for_blind_validation.py --area halton \
        --answer-key /somewhere/outside/halton_answer_key.json

SAFETY. Refuses to run in a directory that has a `.git` — the blind fixture is a copy with no
history (the plan's requirement: no access to the real rows, the slice artifact, or the git
history of them), and that same check is what stops this from ever being pointed at the real
repo by accident.
"""
import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

# Tables stripped row-wise by classification. local_resources is handled separately because
# it is the one table whose rows can legitimately belong to several areas.
ROW_TABLES = {
    "programs": "program_id",
    "program_interactions": "interaction_id",
    "program_requirement_evidence": None,     # no single id column; keyed by the whole row
    "geography_crosswalk": "municipality",
}


def rowkey(row):
    """A stable identity for a CSV row across two independent reads of the same file.
    `id()` is not one: `classify_all()` reads the CSVs itself, so its row objects are
    different objects from the ones re-read here even though the bytes are identical, and
    an id()-keyed lookup silently matches nothing — a strip that removes zero rows and
    reports success."""
    return tuple(sorted(row.items()))


def read_csv(path):
    raw = path.read_text(encoding="utf-8")
    newline = "\r\n" if "\r\n" in raw else "\n"
    rows = list(csv.DictReader(io.StringIO(raw)))
    return rows, list(rows[0].keys()), newline


def write_csv(path, rows, cols, newline):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator=newline)
    w.writeheader()
    w.writerows(rows)
    with path.open("w", encoding="utf-8", newline="") as f:
        f.write(buf.getvalue())


def strip_scenarios(path, area, key):
    """Drop every golden scenario whose `area` is the stripped one. The scenarios are dict
    literals at a fixed indent in a plain .py file, so this walks brace depth rather than
    parsing Python — it has to survive the file being edited by hand between runs."""
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    out, i = [], 0
    while i < len(lines):
        if lines[i].rstrip("\n") == "    {":
            depth, j = 0, i
            while j < len(lines):
                depth += lines[j].count("{") - lines[j].count("}")
                j += 1
                if depth == 0:
                    break
            block = "".join(lines[i:j])
            if f'"area": "{area}"' in block:
                m = re.search(r'"id":\s*(\d+)', block)
                t = re.search(r'"title":\s*"([^"]*)"', block)
                key.append({"id": int(m.group(1)) if m else None,
                            "title": t.group(1) if t else None})
                i = j
                continue
            out.extend(lines[i:j])
            i = j
            continue
        out.append(lines[i])
        i += 1
    path.write_text("".join(out), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=True, help="service-area slug to strip, e.g. halton")
    ap.add_argument("--answer-key", required=True,
                    help="where to write the answer key — put it OUTSIDE the blind copy")
    args = ap.parse_args()
    area = args.area

    if (ROOT / ".git").exists():
        sys.exit(f"REFUSING: {ROOT} has a .git — this only runs inside the throwaway blind "
                 f"copy, which by design has no history of the area being stripped.")

    import shard_classify as sc
    classified = sc.classify_all()
    if area not in sc.area_slugs():
        sys.exit(f"{area!r} is not a covered area ({sc.area_slugs()})")

    municipalities = [r["municipality"] for r, d in classified["geography_crosswalk"]
                      if d == {area}]
    if not municipalities:
        sys.exit(f"REFUSING: no geography_crosswalk row classifies to {area!r} — either the "
                 f"area is already stripped or classification is not doing what this expects.")
    key = {"area": area, "municipalities": municipalities, "removed": {},
           "catchment_trimmed": [], "scenarios": [], "files_removed": [], "notes": []}

    # ── 1. whole-row deletions, by classification ───────────────────────────────
    for table, idcol in ROW_TABLES.items():
        path = ROOT / "data" / f"{table}.csv"
        rows, cols, nl = read_csv(path)
        dest = {rowkey(r): d for r, d in classified[table]}
        keep = [r for r in rows if dest.get(rowkey(r)) != {area}]
        gone = [r for r in rows if dest.get(rowkey(r)) == {area}]
        key["removed"][table] = [(r[idcol] if idcol else r) for r in gone]
        write_csv(path, keep, cols, nl)

    # ── 2. local_resources: delete single-area rows, TRIM the cross-area ones ───
    path = ROOT / "data" / "local_resources.csv"
    rows, cols, nl = read_csv(path)
    dest = {rowkey(r): d for r, d in classified["local_resources"]}
    keep, gone = [], []
    for r in rows:
        d = dest.get(rowkey(r), set())
        if d == {area}:
            gone.append(r)
            continue
        if area in d:
            served = [m.strip() for m in (r.get("serves_municipalities") or "").split("|")
                      if m.strip()]
            trimmed = [m for m in served if m not in municipalities]
            key["catchment_trimmed"].append(
                {"resource_id": r["resource_id"], "name": r.get("name"),
                 "removed_municipalities": [m for m in served if m in municipalities],
                 "also_serves": sorted(d - {area})})
            r["serves_municipalities"] = "|".join(trimmed)
        keep.append(r)
    key["removed"]["local_resources"] = [r["resource_id"] for r in gone]
    write_csv(path, keep, cols, nl)

    # ── 2b. surviving interactions that still POINT at a deleted program ───────
    # A province-wide rule names one local program per area as its example — the AODA
    # support-person entitlement names a transit program in each. Deleting the area leaves
    # the reference dangling (the validator catches it) and, worse, the id itself spells out
    # a program the blind run is supposed to find. So every deleted `prog_` token is removed
    # from id lists and redacted in prose. Place names in prose are deliberately NOT touched:
    # an adjacent onboarded area legitimately says "ErinoakKids serves Peel + Halton", and
    # that is the real situation a wave meets, not a leak this fixture invented.
    deleted_programs = set(key["removed"]["programs"])
    path = ROOT / "data" / "program_interactions.csv"
    rows, cols, nl = read_csv(path)
    redactions = []
    for r in rows:
        for col, val in list(r.items()):
            if not val:
                continue
            hits = [p for p in set(re.findall(r"\bprog_[a-z0-9_]+", val)) if p in deleted_programs]
            if not hits:
                continue
            new = val
            for p in hits:
                new = re.sub(rf"\b{p}\b", "prog_REDACTED_FOR_BLIND", new)
            new = re.sub(r"\|?\s*prog_REDACTED_FOR_BLIND\s*\|?", "|", new).strip("|") \
                if col == "programs_involved" else new
            r[col] = new
            redactions.append({"interaction_id": r["interaction_id"], "column": col,
                               "removed_program_ids": sorted(hits), "was": val})
    write_csv(path, rows, cols, nl)
    key["interaction_references_redacted"] = redactions

    # ── 3. the same trim on programs that name a stripped municipality but survive ──
    # (a program must resolve to exactly ONE area, so any program naming these
    # municipalities was deleted above; this is a belt-and-braces sweep that records
    # anything unexpected instead of silently leaving a name behind.)
    rows, cols, nl = read_csv(ROOT / "data" / "programs.csv")
    for r in rows:
        served = [m.strip() for m in (r.get("serves_municipalities") or "").split("|")
                  if m.strip()]
        if any(m in municipalities for m in served):
            key["notes"].append(f"programs: {r['program_id']} survived classification but "
                                f"names a stripped municipality — left as-is, investigate")

    # ── 4. non-CSV surfaces that carry the answer ──────────────────────────────
    strip_scenarios(ROOT / "scripts" / "golden_scenarios.py", area, key["scenarios"])

    fx = ROOT / "scripts" / "locale_fixtures.json"
    data = json.loads(fx.read_text(encoding="utf-8"))
    removed_fixtures = []
    for bucket in ("text_cases", "conversation_cases"):
        kept = []
        for c in data.get(bucket, []):
            if area in (c.get("expect") or []):
                removed_fixtures.append(c.get("name"))
            else:
                kept.append(c)
        data[bucket] = kept
    fx.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    key["locale_fixtures"] = removed_fixtures

    # The MMAH snapshot stays — its municipality names, tiers and SSM assignment are public
    # facts the blind run is entitled to, and validate_data's geography-authority check needs
    # them to run at all. But E0b merged our own hand-curated neighbourhood aliases into it,
    # which IS answer key, so those cells are blanked.
    snap = ROOT / "scripts" / "fixtures" / "projected_ontario_crosswalk.csv"
    rows, cols, nl = read_csv(snap)
    blanked = []
    for r in rows:
        if r["area_slug"] == area and r["former_municipalities"]:
            blanked.append({"municipality": r["municipality"],
                            "former_municipalities": r["former_municipalities"]})
            r["former_municipalities"] = ""
    write_csv(snap, rows, cols, nl)
    key["snapshot_aliases_blanked"] = blanked

    # Prose that is simply the answer written out.
    for rel in (f"notes/{area}_onboarding_research.md",
                f"alpha_context_slice_{area}.txt",
                f"web/prompt/alpha_context_slice_{area}.txt",
                f"notes/dossiers/{area}.md"):
        p = ROOT / rel
        if p.exists():
            key["files_removed"].append({"path": rel, "content": p.read_text(encoding="utf-8")})
            p.unlink()

    # Line-oriented files: drop the stripped area's lines, keep the rest.
    for rel, marker in ((f"notes/phone_ledger.md", area),
                        (f"notes/coverage_grid_dispositions.csv", area)):
        p = ROOT / rel
        if not p.exists():
            continue
        lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
        kept = [l for l in lines if marker not in l.lower()]
        key.setdefault("lines_removed", []).extend(
            {"path": rel, "line": l.rstrip("\n")} for l in lines if marker in l.lower())
        p.write_text("".join(kept), encoding="utf-8")

    out = Path(args.answer_key).resolve()
    if str(out).startswith(str(ROOT) + "/"):
        sys.exit(f"REFUSING: the answer key would land inside the blind copy ({out}).")
    out.write_text(json.dumps(key, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    n = sum(len(v) for v in key["removed"].values())
    print(f"stripped {area}: {n} rows removed "
          + " · ".join(f"{t} {len(v)}" for t, v in key["removed"].items())
          + f" · {len(key['catchment_trimmed'])} cross-area catchments trimmed"
          + f" · {len(key['scenarios'])} golden scenarios"
          + f" · {len(key['locale_fixtures'])} locale fixtures"
          + f" · {len(key['files_removed'])} files")
    print(f"answer key -> {out}")
    if key["notes"]:
        print("\n".join("  ! " + n for n in key["notes"]))


if __name__ == "__main__":
    main()
