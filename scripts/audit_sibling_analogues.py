#!/usr/bin/env python3
"""
audit_sibling_analogues.py — "who else carries this, and why don't we?"

OWNER-APPROVED 2026-08-20 (the R1 block, item 5): a sibling-analogue wave pass —
data-diff each area against every other area's carried categories, then verify the gaps.
Three measured misses earned it. This script is the DATA-DIFF half. It reports; it never
gates, and it never writes a row.

WHY THIS EXISTS ALONGSIDE audit_coverage_symmetry.py, AND HOW THEY DIFFER
------------------------------------------------------------------------
`audit_coverage_symmetry.py` checks a FIXED 28-cell grid at k=4. That instrument has two
measured blind spots, both on the roadmap:
  (a) k=4 means a category carried in one, two or three areas generates no expectation
      anywhere — epilepsy and home-delivered meals stayed invisible exactly this way;
  (b) its `any_of` keyword matchers fill cells on false positives, so silence reads as
      coverage.
This script attacks (a) directly: the categories are DERIVED FROM THE DATA rather than
declared in advance, and the threshold is a parameter you can drop to 2. It attacks (b) by
printing, for every match, the row id that produced it — provenance, so a filled cell can
be disbelieved by looking rather than by trusting.

⚠ AND IT HAD (b)'s MIRROR IMAGE, MEASURED ON ITS OWN FIRST RUN. Provenance guards against
believing a FILLED cell. It does nothing for an EMPTY one — and on 2026-08-20 a verification
pass over the first 14 flags found **5 of them were this script's blind spot, not gaps**:
Hamilton's "Recreation ASSISTANCE Program" and "HOUSING EMERGENCY Fund", Toronto's
"Property Tax, Water and Solid Waste Relief", Halton's TWO property-tax rows, Peel's
ActiveAssist. Every one is a well-modelled row with a recent `last_verified_date`; the
regex simply did not know the name. **A false absence here is worse than a false positive**,
because the work it invites is authoring a second, thinner row on top of a good one.

Two things came out of that and both are in the code below: the six measured patterns were
added (each tagged with the row it missed), and every flag now prints the THREE rows in that
area whose names are nearest the sibling exemplar's — so "Recreation Assistance Program"
appears directly under the flag "hamilton lacks recreation fee assistance" and a reader
disbelieves it at a glance. Turn it off with --no-neighbours if it is ever in the way.

It is deliberately NOT a replacement. A fixed grid can assert that something SHOULD exist
everywhere; a data diff can only notice what some sibling already has. Absence everywhere
is invisible to this script by construction, and that is what the critic's category-axis
checklist (runbook v1.14, Phase B2) is for.

READ THE OUTPUT AS A WORK LIST, NOT AS A FINDING
------------------------------------------------
A flag here means "some sibling area carries this concept and you do not". It does NOT
mean the programme exists in your area. Three outcomes are all common and all legitimate:
  · a real gap    -> verify to the six-test bar, then author the row;
  · a real ABSENCE-> record it as a verified absence with its GRAIN named ("no municipal
                     recreation subsidy in Tay" is a different claim from "...in Simcoe");
  · a shape difference -> the service exists but is delivered by a tier or body this area
                     structures differently, so the analogue is a different row entirely.
Nothing here ships without verification. `low` confidence does not ship.

Usage:
    python3 scripts/audit_sibling_analogues.py            # k=2, the default
    python3 scripts/audit_sibling_analogues.py --k 3
    python3 scripts/audit_sibling_analogues.py --area hamilton
    python3 scripts/audit_sibling_analogues.py --show-covered   # what each area DOES carry
Exit 0 always.
"""
import argparse
import csv
import difflib
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import shard_classify  # noqa: E402

# ── The concept vocabulary. ───────────────────────────────────────────────────────────
# One entry per SERVICE CONCEPT a family would recognise, with the patterns that identify
# it in a row's name + summary. These are matchers, not truth: every hit prints the row
# that produced it so a false positive is visible rather than silently filling a cell.
#
# Ordering note: a row can match several concepts and that is correct — a "recreation fee
# assistance for children with disabilities" row is both recreation-subsidy and child-focused.
# The diff is per concept, so double-counting costs nothing.
CONCEPTS = {
    # ── municipal tier ──
    "specialized_transit":       [r"\bspecialized transit\b", r"door[- ]to[- ]door", r"paratransit",
                                  r"accessible transportation services", r"\bATS\b",
                                  r"\bTransHelp\b", r"\bDARTS\b", r"\bWheel[- ]Trans\b", r"\bLINX PLUS",
                                  r"\bActiVan\b", r"\bOWLS\b", r"\bMobility (Plus|on Request)\b"],
    "transit_fare_assistance":   [r"fare (assist|subsid|discount)", r"affordable transit",
                                  r"transit fare", r"discounted (bus|transit) (pass|fare)"],
    "support_person_transit":    [r"attendant card", r"support person.{0,30}(ride|travel|free)",
                                  r"companion (card|pass|rides)"],
    "taxi_scrip":                [r"taxi scrip", r"taxi voucher", r"accessible taxi"],
    # The bracketed names below are MEASURED misses, not guesses — each one is a real row this
    # concept failed to see (see the header note on the 2026-08-20 verification pass).
    "recreation_fee_assistance": [r"(recreation|rec).{0,30}(fee assist|subsid|bursary|financial assist)",
                                  r"\bJumpstart\b", r"fee assistance in recreation", r"\bRecAssist\b",
                                  r"recreation assistance",        # prog_hamilton_rap
                                  r"\bActive ?Assist\b",           # Mississauga + Brampton ActiveAssist
                                  r"affordable recreation"],       # Collingwood, Tiny
    "adapted_recreation":        [r"adapt(ed|ive) (recreation|sport|program)", r"inclusive (recreation|camp|program)",
                                  r"integrated (recreation|program)", r"1:1 support.{0,25}(camp|program)"],
    "accessible_parking":        [r"accessible parking", r"parking permit"],
    # The qualifier does NOT have to be adjacent: "Property Tax, Water and Solid Waste Relief"
    # (Toronto) and "Property Tax INCREASE Deferral" (Halton) both interpose words, and
    # "reduction" was missing from the alternation entirely (Burlington).
    "property_tax_relief":       [r"property tax\b.{0,40}\b(deferral|relief|rebate|reduction|credit|assistance)",
                                  r"tax deferral"],
    "snow_windrow":              [r"windrow", r"snow (clearing|removal|shovel)"],
    "municipal_water_waste":     [r"water (rebate|assistance)", r"(waste|garbage) collection assist"],
    # ── income, housing, money ──
    "rent_bank_housing_stability": [r"rent bank", r"housing stability", r"eviction prevention",
                                    r"emergency (rent|housing) (fund|assist)",
                                    r"housing emergency (fund|assist)",   # word order is not fixed
                                    r"housing retention"],                # County of Simcoe
    "home_accessibility_repair": [r"home (accessibility|repair|modification)", r"Ontario Renovates",
                                  r"\bHARP\b", r"ramp (program|grant)"],
    "subsidized_housing":        [r"rent[- ]geared[- ]to[- ]income", r"\bRGI\b", r"subsidized housing",
                                  r"centralized waiting list", r"social housing"],
    "supportive_housing":        [r"supportive housing", r"housing with supports", r"group home",
                                  r"residential (respite|program|support)"],
    "discretionary_health_benefits": [r"discretionary (health|benefit)", r"health[- ]related benefit"],
    "emergency_financial_assist":[r"emergency (financial|assistance|fund)", r"hardship fund",
                                  r"crisis (fund|grant)"],
    # ── care and respite ──
    "respite":                   [r"\brespite\b", r"caregiver relief", r"family relief"],
    "adult_day_program":         [r"adult day", r"day (program|wellness)"],
    "personal_support_homemaking": [r"personal support", r"homemaking", r"\bPSW\b", r"attendant (care|service)"],
    "meals":                     [r"meals on wheels", r"home[- ]delivered meal", r"frozen meal",
                                  r"congregate dining"],
    "medical_transportation":    [r"medical transport", r"volunteer driv", r"assisted transportation",
                                  r"rides to (appointment|medical)", r"wheels for seniors"],
    "equipment_loan":            [r"equipment (loan|lending|bank)", r"loan (cupboard|program).{0,20}equipment",
                                  r"assistive device.{0,25}(loan|lend)"],
    # ── clinical / developmental doors ──
    "adp_authorizer":            [r"\bADP\b.{0,40}(authoriz|clinic|registration)", r"assistive devices program",
                                  r"seating clinic", r"hearing aid clinic", r"communication aids"],
    "childrens_treatment":       [r"children'?s? (treatment|development|rehabilitation)",
                                  r"infant[- ](parent|child) (program|development)", r"\bCTN\b"],
    "school_transition":         [r"transition (to|program|planning)", r"work experience program",
                                  r"\bProject SEARCH\b", r"\bPEAK\b", r"co[- ]op.{0,20}(disab|special)"],
    "employment_supports":       [r"employment (services|support|program)", r"supported employment",
                                  r"job (coach|development|readiness)", r"pathways to employment"],
    "mental_health_crisis":      [r"crisis (line|team|support|outreach)", r"\bCOAST\b", r"mobile crisis",
                                  r"safe bed"],
    "mental_health_therapy":     [r"psychotherapy", r"counsell?ing", r"mental health (program|clinic|service)",
                                  r"child.{0,10}youth mental health"],
    "dental":                    [r"dental", r"Healthy Smiles"],
    "vision":                    [r"\bCNIB\b", r"vision (loss|rehabilitation|care)", r"low vision",
                                  r"blind[- ]low vision"],
    "hearing":                   [r"hearing (aid|program|service|clinic)", r"\bdeaf\b", r"hard of hearing",
                                  r"infant hearing", r"\bASL\b", r"interpret"],
    "brain_injury":              [r"brain injury", r"acquired brain", r"\bABI\b"],
    "epilepsy":                  [r"epilep", r"seizure"],
    "service_dogs":              [r"service dog", r"guide dog", r"assistance dog", r"autism dog"],
    "vulnerable_person_registry":[r"vulnerable person", r"Project Lifesaver", r"safety registry",
                                  r"wander(ing)? (registry|program)", r"elopement",
                                  r"functional needs registry"],   # prog_tay_functional_needs_registry
    # ── navigation, community, identity-specific ──
    "passport_ssah_admin":       [r"passport (agency|program|funding|administrat)", r"\bSSAH\b",
                                  r"fund (management|administration)"],
    "dso_intake":                [r"Developmental Services Ontario", r"\bDSO\b"],
    "legal_clinic":              [r"legal (clinic|aid|services)", r"advocacy centre"],
    "indigenous_services":       [r"indigenous", r"aboriginal", r"first nation", r"métis|metis", r"inuit",
                                  r"native (centre|friendship)"],
    "francophone_services":      [r"francophone", r"french[- ]language", r"centre de santé", r"en français"],
    # NB: NOT a bare /association|society/ — the first draft used one and matched a Project
    # Lifesaver row on the words in its partner's name. A condition association is identified
    # by the CONDITION, not by the corporate suffix.
    "condition_association":     [r"\bAutism (Ontario|Society)\b", r"Down Syndrome Association",
                                  r"Alzheimer Society", r"Epilepsy (Ontario|[A-Z][a-z]+)",
                                  r"(Brain Injury|Multiple Sclerosis|Muscular Dystrophy|Cerebral Palsy|Spinal Cord Injury|Arthritis) (Association|Society|Ontario|Canada)",
                                  r"Canadian (Hard of Hearing|Mental Health) Association"],
    "library_accessibility":     [r"librar", r"sensory kit", r"lend(ery|ing) (of )?things"],
    "camps":                     [r"\bcamp\b", r"summer program"],
    "food_security":             [r"food bank", r"good food box", r"grocery (card|program)"],
    "military_family":           [r"military family", r"\bMFRC\b", r"Canadian Armed Forces", r"\bCFB\b"],
    "seniors_60_plus":           [r"\bseniors?\b", r"\b(60|55|65)\+", r"older adult"],
}


_CLASSIFIED = None


def _dests(table, id_col):
    """row id -> the slice slugs it renders into (CORE dropped), from the authoritative
    classifier — never re-derived here. classify_all() returns {table: [(row, dest_set)]}."""
    global _CLASSIFIED
    if _CLASSIFIED is None:
        _CLASSIFIED = shard_classify.classify_all()
    return {row[id_col]: tuple(d for d in dest if d != shard_classify.CORE)
            for row, dest in _CLASSIFIED[table]}


def area_rows():
    """{area_slug: [(kind, row_id, name, haystack)]} for every LOCAL row, by slice destination."""
    out = defaultdict(list)

    def add(path, table, id_col, name_col, text_cols, kind):
        dests = _dests(table, id_col)
        with (ROOT / "data" / path).open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                for slug in dests.get(r[id_col], ()):
                    # TWO HAYSTACKS, deliberately. A concept found in the row's NAME is what
                    # the row IS; a concept found only in its summary is usually something the
                    # row MENTIONS — a partner org, a routing note, a comparison. The first
                    # draft pooled them and reported a life-skills programme as library
                    # coverage. Both are still reported; only the strong one is trusted.
                    name = " ".join((r.get(c) or "") for c in (name_col, "short_name"))
                    body = " ".join((r.get(c) or "") for c in text_cols)
                    out[slug].append((kind, r[id_col], r.get(name_col, ""), name, body))

    add("programs.csv", "programs", "program_id", "name",
        ["name", "short_name", "plain_language_summary", "diagnosis_gate_notes"], "prog")
    add("local_resources.csv", "local_resources", "resource_id", "name",
        ["name", "short_name", "plain_language_summary", "resource_type"], "res")
    return out


def nearest_names(area_rows_, exemplars, n):
    """The n rows in this area whose NAMES read most like ANY of the sibling exemplars'.

    Deliberately crude — a similarity ratio over lowercased names, not embeddings. It does not
    need to be right; it needs to put the candidate in front of a human's eyes. "Recreation
    Assistance Program" scores 0.72 against "Recreation Fee Assistance (Burlington)" precisely
    because the regex's failure was a one-word difference.

    Scored against EVERY printed exemplar, not just the first, and that is not a detail:
    "Hamilton Housing Emergency Fund" scores 0.29 against "Toronto Rent Bank" and would have
    fallen under the floor, while scoring far higher against a differently-named sibling. Taking
    the best match across exemplars is what makes the guard fire on the case it was built for."""
    exs = [e.lower() for e in exemplars]
    scored = []
    for _kind, rid, disp, _nh, _bh in area_rows_:
        d = disp.lower()
        scored.append((max(difflib.SequenceMatcher(None, e, d).ratio() for e in exs), rid, disp))
    scored.sort(reverse=True)
    return [t for t in scored[:n] if t[0] >= 0.30]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=2,
                    help="flag a concept for an area when at least K OTHER areas carry it (default 2; "
                         "the fixed-grid audit's k=4 is what hid epilepsy and meals)")
    ap.add_argument("--area", help="report one area only")
    ap.add_argument("--show-covered", action="store_true",
                    help="also print what each area DOES carry, with the row that matched")
    ap.add_argument("--no-neighbours", action="store_true",
                    help="suppress the nearest-name rows printed under each flag (the "
                         "false-absence guard; on by default, and it is the reason this "
                         "instrument can be trusted when it says an area lacks something)")
    args = ap.parse_args()

    rows = area_rows()
    slugs = [s for s in shard_classify.area_slugs() if s in rows]
    compiled = {c: [re.compile(p, re.I) for p in pats] for c, pats in CONCEPTS.items()}

    # concept -> area -> [(row_id, name, which pattern hit)]
    hits = defaultdict(lambda: defaultdict(list))       # strong: matched the row's own NAME
    weak = defaultdict(lambda: defaultdict(list))        # advisory: matched only the summary
    for slug in slugs:
        for kind, rid, disp, name_hay, body_hay in rows[slug]:
            for concept, pats in compiled.items():
                for p in pats:
                    if p.search(name_hay):
                        hits[concept][slug].append((rid, disp, p.pattern))
                        break
                    if p.search(body_hay):
                        weak[concept][slug].append((rid, disp, p.pattern))
                        break

    print(f"SIBLING-ANALOGUE DIFF — {len(CONCEPTS)} concepts, {len(slugs)} areas, k={args.k}")
    print("A flag means a sibling area carries this and you do not. It is a WORK LIST, not a finding:")
    print("verify to the six-test bar, or record a verified absence with its grain named.\n")

    total = 0
    unresolved = 0
    for slug in slugs:
        if args.area and slug != args.area:
            continue
        missing = []
        for concept in CONCEPTS:
            carriers = [s for s in slugs if hits[concept].get(s)]
            if slug in carriers or len(carriers) < args.k:
                continue
            # An advisory (summary-only) hit in THIS area is not coverage, but it is a lead:
            # it usually means the concept is mentioned on a row that is about something else.
            missing.append((concept, carriers, weak[concept].get(slug, [])))
        print(f"── {slug}  ({len(rows[slug])} local rows) — {len(missing)} concept(s) siblings carry")
        # SPLIT THE LIST, because the two halves are different work. A flag with NO lead is a
        # candidate gap someone has to go and look for. A flag WITH a lead means this area does
        # have a row that mentions the concept — nine times out of ten that is a MATCHER gap
        # (Hamilton's DARTS is specialized transit; the pattern list just did not know the
        # name), not a coverage gap. Presenting them together is how a work list becomes noise
        # and stops being read.
        missing.sort(key=lambda x: (bool(x[2]), -len(x[1])))
        for concept, carriers, leads in missing:
            if leads:
                print(f"   ? {concept:30s} carried by {len(carriers)}/{len(slugs)} — but this area "
                      f"MENTIONS it, so check the matcher before hunting:")
                for rid, name, pat in leads[:2]:
                    print(f"       here: {rid} — {name[:60]}   [summary only /{pat}/]")
                continue
            print(f"   • {concept:30s} carried by {len(carriers)}/{len(slugs)}: {', '.join(carriers)}")
            exemplars = []
            for c in carriers[:2]:
                rid, name, pat = hits[concept][c][0]
                exemplars.append(name)
                print(f"       e.g. {c}: {rid} — {name[:64]}   [name matched /{pat}/]")
            # THE FALSE-ABSENCE GUARD. Five of the first fourteen flags this script produced
            # were its own matcher's blind spot, and the rows it could not see were among the
            # best in the corpus. Nothing about provenance catches that, so: show the reader
            # what this area actually has under a similar name, and let them refuse the flag.
            if exemplars and not args.no_neighbours:
                near = nearest_names(rows[slug], exemplars, 3)
                if near:
                    print(f"       nearest here — REFUSE THE FLAG if one of these IS the concept:")
                    for score, rid, name in near:
                        print(f"         {score:.2f}  {rid} — {name[:62]}")
        total += len(missing)
        unresolved += sum(1 for m in missing if not m[2])
        if args.show_covered:
            carried = sorted(c for c in CONCEPTS if hits[c].get(slug))
            print(f"   carries: {', '.join(carried)}")
        print()

    print(f"{total} area×concept flag(s), of which {unresolved} have no local mention and are the "
          f"actual work list; the rest are marked '?' and most will be matcher gaps.")
    print("Provenance is printed for every match, so a keyword false positive can be SEEN rather "
          "than trusted — the blind spot the fixed-grid audit has. And the nearest-name rows under "
          "each flag guard the OTHER direction, which is the one that bites: a measured 5 of the "
          "first 14 flags were this matcher's blind spot, not gaps.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
