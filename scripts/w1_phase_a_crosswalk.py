#!/usr/bin/env python3
"""
w1_phase_a_crosswalk.py — session W1, Phase A, 2026-08-21. One-shot, idempotent.

Fills the 37 W1 municipalities' crosswalk rows from the researched Phase A files and flips
`covered` to true. Reads `notes/w1_pool/00_phase_a_extract.json`, which is the mechanical
extraction of the five `notes/w1_pool/<area>/00_phase_a.md` research files — so the values
have exactly one authored home and this script invents nothing.

WHAT THIS SCRIPT DOES NOT TOUCH. `municipality`, `municipality_type`, `designation` and
`upper_tier` are already correct on every one of the 37 rows: they came from the committed
MMAH snapshot when S1 built the province-wide spine, and `validate_data.py` checks all four
against that snapshot on every commit, quoting the official value back at you. Re-typing them
here would be the one way to get them wrong.

`covered` FLIPS LAST, WITH THE ROWS. S1's note 1: flipping it before an area's local rows
exist tells families we serve somewhere we do not. It is flipped here because this script runs
as part of the wave build, and the wave does not deploy until the gate passes — main is not
pushed until the ship stop point.

MANUAL EXCLUSIONS applied on top of the extract are listed in DROP_ALIASES below, each with
its reason. They are here rather than in the extract because they are JUDGEMENTS about routing,
not readings of the research: the research correctly found the name, and the name is correctly
sourced, and it still must not become a token.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XW = ROOT / "data" / "geography_crosswalk.csv"
EXTRACT = ROOT / "notes" / "w1_pool" / "00_phase_a_extract.json"

# ── Aliases the research found, sourced correctly, that must NOT become tokens ─────────
# Keyed (municipality, alias) so a name that is fine in one place is not dropped everywhere.
DROP_ALIASES = {
    ("Fort Erie", "Thunder Bay"):
        "A real Fort Erie place name, sourced from the Town's own Official Plan — and also a "
        "city of 108,000. Under served-beats-unserved (S1) a token claimed by one COVERED and "
        "one UNCOVERED area resolves to the covered one, so shipping it would route every "
        "Thunder Bay family to the Niagara slice. That rule is right for Hamilton-the-city "
        "against Hamilton-the-township and wrong when the covered claimant is a neighbourhood.",
}


def load_extract():
    if not EXTRACT.exists():
        print(f"ERROR: {EXTRACT.relative_to(ROOT)} does not exist — run the extraction first.",
              file=sys.stderr)
        sys.exit(1)
    return json.loads(EXTRACT.read_text(encoding="utf-8"))


def main():
    data = load_extract()
    rows = list(csv.DictReader(XW.open(encoding="utf-8")))
    header = list(rows[0].keys())
    by_name = {}
    for r in rows:                       # (municipality, tier, upper_tier) is the real key —
        by_name.setdefault(r["municipality"], []).append(r)   # two Hamiltons share a name

    dropped, written, problems = [], 0, []
    for slug, area in data["areas"].items():
        uniform = area.get("uniform", {})
        for muni, vals in area["municipalities"].items():
            cands = by_name.get(muni)
            if not cands:
                problems.append(f"{muni!r} ({slug}) is not in geography_crosswalk")
                continue
            if len(cands) > 1:
                # Disambiguate by upper tier, which the extract does not carry: the only
                # duplicate names in the file are Hamilton (city vs township) and neither is
                # a W1 municipality, so this is a guard rather than a path we expect to take.
                problems.append(f"{muni!r} ({slug}) is ambiguous — {len(cands)} rows share the "
                                f"name; disambiguate by upper_tier before writing")
                continue
            row = cands[0]

            def alias_list(key):
                out = []
                for a in vals.get(key, []) or []:
                    a = a.strip()
                    if not a:
                        continue
                    if (muni, a) in DROP_ALIASES:
                        dropped.append((muni, a, key))
                        continue
                    if a not in out:
                        out.append(a)
                return out

            row["service_area"] = area["service_area"]
            row["cmsm"] = vals.get("cmsm") or uniform.get("cmsm", "")
            row["dso_region"] = vals.get("dso_region") or uniform.get("dso_region", "")
            row["oh_athome_region"] = vals.get("oh_athome_region", "")
            row["ctc_name"] = vals.get("ctc_name") or uniform.get("ctc_name", "")
            row["school_boards"] = vals.get("school_boards") or uniform.get("school_boards", "")
            row["former_municipalities"] = "|".join(alias_list("former_municipalities"))
            row["everyday_names"] = "|".join(alias_list("everyday_names"))
            row["notes"] = vals.get("notes") or row.get("notes", "")
            row["last_verified_date"] = "2026-08-21"
            row["confidence"] = vals.get("confidence", "high")
            row["covered"] = "true"
            written += 1

    if problems:
        print("REFUSING TO WRITE — unresolved problems:", file=sys.stderr)
        for p in problems:
            print(f"  ✗ {p}", file=sys.stderr)
        return 1

    with XW.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=header, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    print(f"wrote {written} crosswalk rows across {len(data['areas'])} areas")
    for muni, a, key in dropped:
        print(f"  dropped alias {a!r} from {muni} ({key}) — {DROP_ALIASES[(muni, a)][:70]}…")
    return 0


if __name__ == "__main__":
    sys.exit(main())
