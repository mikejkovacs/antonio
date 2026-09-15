#!/usr/bin/env python3
"""
w1_trim_proposal.py — 2026-08-28. Proposes which rows to hold back where a slice is over budget.

**Spine-first, the rule the Ottawa critic gave and the wave has followed since.** Corrections,
interactions, verified absences and routing/intake rows are never cut: a correction held back
leaves a row shipping WRONG, and an intake row held back leaves a family with no door. The cut
falls only on LEAF PROVIDERS, and among those on the weakest evidence first.

It PROPOSES. It does not cut. Which verified rows a family does not get told about is not a
decision a script should take.

    python3 scripts/w1_trim_proposal.py
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_alpha_context as b  # noqa: E402
import shard_classify  # noqa: E402
import validate_data as V  # noqa: E402

CONF = {"high": 0, "medium-high": 1, "medium": 2, "medium-low": 3}
# Never cut these: they are the spine.
SPINE_TYPES = {"intake_routing", "program_administrator"}
EVIDENCE = ["plain_language_summary", "overview_url", "contact_url", "intake_url", "apply_url",
            "eligibility_url", "phone", "address", "diagnosis_gate_notes", "program_mechanics"]


def main():
    import os
    # W2: the PREFIX line binds (core + slice must fit 400K); propose to the tighter of the two.
    core_tok = b.real_tokens(b.build_core(), "core", "core")
    cap = min(V.SIZE_FAIL_SLICE_TOKENS, V.SIZE_FAIL_PREFIX_TOKENS - core_tok)
    if os.environ.get("TRIM_CAP"):
        cap = int(os.environ["TRIM_CAP"])
    print(f"  cap used: {cap:,} (slice line {V.SIZE_FAIL_SLICE_TOKENS:,}; prefix line leaves {V.SIZE_FAIL_PREFIX_TOKENS - core_tok:,})")
    progs = list(csv.DictReader((ROOT / "data" / "programs.csv").open(encoding="utf-8")))
    locs = list(csv.DictReader((ROOT / "data" / "local_resources.csv").open(encoding="utf-8")))
    cls = shard_classify.classify_all()
    area_of = {}
    for table, key in (("programs", "program_id"), ("local_resources", "resource_id")):
        for row, dests in cls[table]:
            area_of.setdefault(row[key], set()).update(dests)

    total = 0
    for slug in shard_classify.area_slugs():
        tok = b.real_tokens(b.build_slice(slug), "slice", slug)
        if tok <= cap:
            continue
        over = tok - cap
        rows = [("programs", r) for r in progs if slug in area_of.get(r["program_id"], ())]
        rows += [("local_resources", r) for r in locs if slug in area_of.get(r["resource_id"], ())]
        n_rows = len(rows) or 1
        per_row = tok / n_rows

        # ⚠ HOW MANY ROWS REACH EACH MUNICIPALITY. Ranking by "weakest evidence" alone cuts
        # small-municipality rows first, because a service in Wainfleet or West Lincoln has
        # thinner published evidence than one in St. Catharines — so the trim would fall hardest
        # on exactly the places this wave spent the most effort finding a door for, and would
        # undo the finding that Wainfleet went from zero named doors to three.
        # ⚠ COUNT DOORS, NOT REACH. A first version counted every row whose catchment includes a
        # municipality — so Wainfleet looked well served at 52 rows and lost its guard, when only
        # three of those are a door IN TOWN and the rest are region-wide services requiring a
        # 40-minute drive. That is the exact distinction this wave measured and then nearly
        # discarded: a region-wide row serves you, a local row is one you can walk into.
        DOOR_MAX = 4          # a row naming <= 4 municipalities is a local door, not region-wide
        doors = {}
        for _t, r in rows:
            ms = [x.strip() for x in (r.get("serves_municipalities") or "").split("|") if x.strip()]
            if len(ms) > DOOR_MAX:
                continue
            for m in ms:
                doors.setdefault(m, []).append(r)
        thin_munis = {m for m, rs in doors.items() if len(rs) <= 4}
        # A municipality with NO local door at all is thinner still, and must not lose more.
        all_munis = {m for _t, r in rows
                     for m in (r.get("serves_municipalities") or "").split("|") if m.strip()}
        thin_munis |= {m.strip() for m in all_munis if m.strip() not in doors}

        def sole_door(r):
            """Is this row one of very few reaching some municipality? Then it is not spare."""
            ms = [x.strip() for x in (r.get("serves_municipalities") or "").split("|") if x.strip()]
            return any(m in thin_munis for m in ms) and len(ms) <= DOOR_MAX

        def cuttable(t, r):
            if r.get("jurisdiction") != "local_on":
                return False          # federal/provincial live in core; cutting them is a lie
            if t == "local_resources" and r.get("resource_type") in SPINE_TYPES:
                return False          # a door is spine
            if r.get("service_system_role"):
                return False          # a service-system body is spine by definition
            if sole_door(r):
                return False          # one of the few doors a small municipality has
            return True

        cand = [(t, r) for t, r in rows if cuttable(t, r)]
        cand.sort(key=lambda tr: (
            -CONF.get(tr[1].get("confidence", "medium"), 2),           # weakest confidence first
            sum(1 for c in EVIDENCE if (tr[1].get(c) or "").strip()),  # then thinnest evidence
        ))
        need = int(over / per_row) + 1
        pick = cand[:need]
        total += len(pick)
        print(f"\n{slug}: {tok:,} tokens, over by {over:,} — propose holding {len(pick)} of "
              f"{len(cand)} cuttable ({len(rows)} rows total; {len(rows)-len(cand)} protected as "
              f"spine or as a small municipality's few doors)")
        for t, r in pick[:8]:
            rid = r.get("program_id") or r.get("resource_id")
            print(f"   {r.get('confidence','?'):<12} {rid:<44} {r['name'][:44]}")
        if len(pick) > 8:
            print(f"   … and {len(pick)-8} more")
    print(f"\n  {total} rows proposed for hold-back across all over-budget areas.")
    print("  NOT APPLIED. Which verified rows a family is not told about is the owner's call.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
