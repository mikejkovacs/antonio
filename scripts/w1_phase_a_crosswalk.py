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
#
# THE RULE, stated once so the eleven entries below are not eleven judgements:
#
#   1. **The incumbent keeps the token.** A token claimed by a NEW area and an ALREADY-COVERED
#      one is dropped as ambiguous — SYMMETRICALLY — so the existing area loses it too. That is
#      the one way an onboarding degrades an area nobody touched (runbook Phase A step 6). The
#      new area has thirty other names; the incumbent's families have been reaching their slice
#      by this one. Eight of the eleven are this case, and they were found MECHANICALLY by
#      intersecting the proposed aliases against the live crosswalk — not by inspection.
#   2. **A neighbourhood does not outrank a municipality.** `served-beats-unserved` (S1) hands a
#      token claimed by one covered and one uncovered area to the covered one. That rule is right
#      for Hamilton-the-city against Northumberland's Hamilton-the-township, and wrong when the
#      covered claimant is a NEIGHBOURHOOD and the uncovered one is a place 108,000 people live.
#      Three of the eleven are this case.
#
# Not written as AMBIGUOUS_TOKEN_RESOLUTIONS entries, deliberately: that map exists for genuine
# contests in the data, and these are contests this wave would have CREATED by claiming a name.
# Declining to claim it is the smaller, more honest move, and it keeps the resolution map
# meaningful (it holds exactly one entry today, `york`).
DROP_ALIASES = {
    # ── (1) the incumbent keeps it ────────────────────────────────────────────────────
    ("London", "Stoney Creek"):
        "HAMILTON'S. Stoney Creek is a former CITY of ~60,000 and one of Hamilton's most-used "
        "aliases; London's is a planning-district name. Claiming it would have dropped the "
        "token for both and cost Hamilton families a name they use today.",
    ("Brock", "Port Bolster"):
        "YORK'S (Georgina). The hamlet straddles the Brock/Georgina line, so this is a real "
        "contest rather than an error — and a real contest is exactly where the incumbent "
        "should keep the name. Flagged for verification, not settled by this drop.",
    ("Uxbridge", "Udora"):
        "YORK'S (Georgina). Same straddling shape as Port Bolster; same disposition.",
    ("Uxbridge", "Brown Hill"):
        "YORK'S (East Gwillimbury), where Brown Hill actually sits.",
    ("Clarington", "Bond Head"):
        "SIMCOE'S (Bradford West Gwillimbury), where Bond Head is a substantial community. "
        "Clarington's is a small waterfront locality at Newcastle.",
    ("Oshawa", "Lakeview"):
        "PEEL'S (Mississauga), a major neighbourhood. Also already declared generic in "
        "RISKY_BARE_ALIASES — but ambiguity-drop fires BEFORE the cue gate, so the cue gate "
        "would not have saved either area.",
    ("Pickering", "Mount Pleasant"):
        "PEEL'S (Brampton), where Mount Pleasant is a district with its own GO station.",
    ("Pickering", "Dixie"):
        "PEEL'S (Mississauga) — Dixie Road, Dixie Outlet Mall, the Dixie industrial belt.",
    # ── (3) not a place name at all ───────────────────────────────────────────────────
    # Surfaced by the exclusion diff, not by inspection: each went ambiguous between two W1
    # areas, and reading them showed the problem is not the ambiguity — it is that they are
    # not names anyone uses to say where they live.
    ("Ajax", "Downtown"):
        "'Downtown' is a generic word, not a place name. It went ambiguous against Kitchener's, "
        "which is the same non-name. Dropped from both.",
    ("Kitchener", "Downtown"):
        "The other half of the same non-name. Dropped from both.",
    ("Ajax", "Southwood"):
        "A subdivision/employment-area name, ambiguous against Cambridge's neighbourhood of the "
        "same name. Neither is how a family says where they live. Dropped from both.",
    ("Cambridge", "Southwood"):
        "The other half. Dropped from both.",
    ("Oshawa", "Mount Carmel"):
        "NORTH MIDDLESEX'S. Mount Carmel is a genuine hamlet there; Oshawa's is a "
        "neighbourhood/cemetery name its residents would never write instead of 'Oshawa'.",

    # ── (2) a neighbourhood does not outrank a municipality ───────────────────────────
    ("Fort Erie", "Thunder Bay"):
        "A real Fort Erie urban area, correctly sourced from the Town's own Official Plan — and "
        "also a city of 108,000. served-beats-unserved would have routed every Thunder Bay "
        "family to the Niagara slice.",
    ("London", "Carling"):
        "Also the Township of Carling (Parry Sound). London's is a Planning District name "
        "families do not type as their location, and 'Carling' is additionally a major Ottawa "
        "arterial — an area this wave is onboarding.",
    ("Clarington", "Enniskillen"):
        "Also Enniskillen Township (Lambton, ~2,900 people), for whom it IS their municipality's "
        "name. Clarington's is a hamlet. Dropping it leaves Lambton's families recognised-but-"
        "unserved, which is the correct answer for an area we do not cover.",
}

# ── Designation prefixes ──────────────────────────────────────────────────────────────
# The research files write "Township of Thorah", "Village of Crystal Beach"; the committed
# crosswalk carries bare names ("Dundas|Ancaster"). Both forms are kept — a family writes
# "Thorah", and keeping the qualified form as well costs nothing and cannot mis-fire, because
# the matcher matches on WORD BOUNDARIES.
#
# EXCEPT where the bare form is an ordinary English word: then only the qualified form ships.
# "Reach" would fire on "reach out to them", and nobody has said "I live in Reach" since Reach
# Township dissolved into Scugog in 1974. The cue gate could handle it, but a token nobody
# writes is not worth gating.
DESIGNATION_PREFIX = ("Township of ", "Village of ", "Town of ", "City of ", "Municipality of ")
QUALIFIED_ONLY = {
    "Reach": "an ordinary English verb; dissolved into Scugog in 1974 and not a name anyone writes",
    "Scott": "a common surname, already declared risky; dissolved into Uxbridge",
    "Clarke": "a common surname; dissolved into Clarington",
}

# ── Aliases the research surfaced but declined to decide ──────────────────────────────
ADD_ALIASES = {
    ("Ottawa", "everyday_names", "Ottawa-Carleton"):
        "The dissolved Regional Municipality's name, and still how many residents and many "
        "agencies describe the area — March of Dimes' own Passport page says it serves 'the "
        "communities of Ottawa-Carleton'. The Phase A file leaned yes and explicitly declined "
        "to decide; a family who writes it means Ottawa, and no municipality holds the name.",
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

    dropped, added, qualified_only, written, problems = [], [], [], 0, []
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

                def push(a):
                    if a and a != muni and a not in out:   # a self-reference is noise: the
                        out.append(a)                      # municipality name is already a token

                for a in vals.get(key, []) or []:
                    a = a.strip()
                    if not a:
                        continue
                    if (muni, a) in DROP_ALIASES:
                        dropped.append((muni, a, key))
                        continue
                    bare = a
                    for pre in DESIGNATION_PREFIX:
                        if a.startswith(pre):
                            bare = a[len(pre):].strip()
                            break
                    if bare != a:
                        push(a)                            # keep the qualified form always
                        if bare in QUALIFIED_ONLY:
                            qualified_only.append((muni, bare, key))
                        else:
                            push(bare)
                    else:
                        push(a)
                for (m, k, a), _why in ADD_ALIASES.items():
                    if m == muni and k == key:
                        push(a)
                        added.append((muni, a, key))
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
        print(f"  DROPPED  {a!r} from {muni} ({key}) — {DROP_ALIASES[(muni, a)][:64]}…")
    for muni, a, key in qualified_only:
        print(f"  QUALIFIED-ONLY  {a!r} ({muni}) — {QUALIFIED_ONLY[a]}")
    for muni, a, key in added:
        print(f"  ADDED  {a!r} to {muni} ({key})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
