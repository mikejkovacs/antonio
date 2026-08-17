#!/usr/bin/env python3
"""
measure_locale_collisions.py — how many locale tokens go ambiguous as Ontario coverage
grows from 6 service areas to 47 (`notes/spec_ontario_expansion_prereqs.md` §5.2, risk R4).

R4 is the risk that fails SILENTLY: when two covered areas both claim a name,
`build_locale_matcher.py` drops the token from BOTH, so a family writing their own town's
name stops reaching their slice and nothing errors. At 6 areas that costs 3 tokens
(`clearview`, `sheridan`, `york`). Nobody has ever counted it at 47.

WHAT THIS DOES. It replays `build_locale_matcher.build()`'s token generation and exclusion
rules over the PROJECTED province-wide name table
(`scripts/fixtures/projected_ontario_crosswalk.csv`, written by
`build_projected_ontario_names.py`) instead of over `data/geography_crosswalk.csv`. The
exclusion constants are IMPORTED from the real builder, never restated, so a change to the
rules changes this measurement too.

Nothing here touches `data/` or any served artifact. It is a measurement, not a build.

    python3 scripts/measure_locale_collisions.py             # full-Ontario projection
    python3 scripts/measure_locale_collisions.py --by-wave   # what each wave breaks, in order
    python3 scripts/measure_locale_collisions.py --json      # machine-readable

READ THE OUTPUT THIS WAY. `newly ambiguous` is the honest number: tokens that resolve today
(or would resolve for a projected area) and stop resolving once a colliding area is
onboarded. The population figure is the population of the municipalities and areas whose
OWN primary name is the token being lost — i.e. people who would type their town's name and
get core-only. It is a LOWER bound: the projection has amalgamation-record former names but
not the hand-curated neighbourhood aliases the six onboarded areas carry.
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_locale_matcher as blm  # noqa: E402  — the rules live there, not here

FIXTURE = ROOT / "scripts" / "fixtures" / "projected_ontario_crosswalk.csv"
LIVE_MATCHER = ROOT / "web" / "prompt" / "locale_matcher.json"

# The six areas Layer 1 covers today. Everything else is projected.
COVERED = ("hamilton", "toronto", "peel", "halton", "york", "simcoe")

# The 12 areas the arc actually ships (owner decision 1, 2026-08-14: scope cut from 47 to
# 12 = 76.1% of Ontario). The 47-area arm below is kept because it is the worst case and
# because the manifest still describes it, but it is no longer a forecast of anything we
# intend to build — read the IN-SCOPE arm for what a wave will really cost.
IN_SCOPE = COVERED + ("ottawa", "durham", "waterloo", "london", "niagara", "windsor")

# The wave partition, from notes/ontario_wave_manifest.md (population-descending).
WAVES = [
    ["ottawa", "durham", "waterloo", "london", "niagara"],
    ["windsor", "wellington", "greater_sudbury", "kingston", "peterborough", "brantford"],
    ["hastings", "thunder_bay", "lambton", "oxford", "norfolk", "cornwall", "renfrew"],
    ["leeds_grenville", "chatham_kent", "grey", "kawartha_lakes", "prescott_russell",
     "st_thomas", "northumberland"],
    ["stratford", "nipissing", "lanark", "sault_ste_marie", "cochrane", "bruce",
     "lennox_addington"],
    ["muskoka", "dufferin", "huron", "parry_sound", "kenora", "algoma", "timiskaming"],
    ["manitoulin_sudbury", "rainy_river"],
]


def load_fixture():
    with FIXTURE.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def area_table(rows):
    """slug -> {short, full, municipalities, aliases, population}. `aliases` are the
    geographic-area names an SSM covers that are not its own short name — a Strathroy
    family says "Middlesex", not "London", and the real onboarding would add that form."""
    areas = {}
    for r in rows:
        a = areas.setdefault(r["area_slug"], {
            "slug": r["area_slug"], "short": r["area_short"],
            "full": r["service_system_manager"], "type": r["ssm_type"],
            "municipalities": [], "aliases": set(), "population": 0})
        a["municipalities"].append(r)
        a["population"] += int(r["population_2021"] or 0)
        if blm.normalize(r["geographic_area"]) != blm.normalize(r["area_short"]):
            a["aliases"].add(r["geographic_area"])
    return areas


def legacy_forms(name, status):
    """The PRE-E0c form generator, kept here verbatim so this measurement's "before" arm
    stays reproducible after the fix shipped.

    Until 2026-08-12 the crosswalk carried no designation, so `municipality_forms()` could
    not know whether a lower-tier place was a town or a township and emitted all of them —
    which is why a Township of Hamilton in Northumberland generated "City of Hamilton" and
    collided with the actual city. This function is what that looked like; the live builder
    now takes the real designation and `designated_forms()` below is what it does."""
    if status == "Single Tier":
        return [name, f"City of {name}"]
    return [name, f"City of {name}", f"Town of {name}", f"Township of {name}",
            f"Municipality of {name}", f"{name} Township"]


def designated_forms(name, designation, status):
    """The forms the LIVE builder generates now that the crosswalk carries the designation.
    Delegates to it rather than restating the rule (`status` is unused and kept for the
    call-site symmetry with `legacy_forms`)."""
    return blm.municipality_forms(name, designation)


def build_tokens(rows, active, use_designations=False):
    """Replay build_locale_matcher.build() over the projected table, restricted to the
    service areas in `active`.

    Returns (tokens, ambiguous, risky, owners). `owners[token]` is
    {"current": pop, "alias": pop} — the population of places whose CURRENT name is that
    token, and of places for which it is only a historic alias. The distinction is the
    whole measurement: losing "Sheridan" costs Mississauga nothing (its families write
    "Mississauga"), while losing "Hamilton" cuts 569,353 people off from their own slice."""
    candidates = defaultdict(lambda: defaultdict(list))
    owners = defaultdict(lambda: {"current": 0, "alias": 0})

    def add(form, slug, bare_name=None):
        key = blm.normalize(form)
        if not key:
            return
        candidates[key][slug].append("x")
        candidates[key]["_bare"] = bare_name  # type: ignore[index]

    def own(token, pop, kind):
        k = blm.normalize(token)
        owners[k][kind] = max(owners[k][kind], pop)

    areas = area_table(rows)
    for slug in active:
        a = areas[slug]
        kind = "single" if len(a["municipalities"]) == 1 else "lower"
        for form in blm.area_forms({"short": a["short"], "full": a["full"], "kind": kind}):
            add(form, slug)
        own(a["short"], a["population"], "current")     # the area's own short name
        for alias in sorted(a["aliases"]):
            for form in blm.area_forms({"short": alias, "full": alias, "kind": "lower"}):
                add(form, slug)
            own(alias, a["population"], "current")      # "Middlesex" IS what London's county is called

        for r in a["municipalities"]:
            pop = int(r["population_2021"] or 0)
            if use_designations:
                forms = designated_forms(r["municipality"], r["designation"], r["municipal_status"])
            else:
                forms = legacy_forms(r["municipality"], r["municipal_status"])
            for form in forms:
                add(form, slug, bare_name=r["municipality"] if form == r["municipality"] else None)
            own(r["municipality"], pop, "current")
            for alias in (r["former_municipalities"] or "").split("|"):
                alias = alias.strip()
                if alias:
                    add(alias, slug, bare_name=alias)
                    own(alias, pop, "alias")

    tokens, ambiguous, risky = {}, {}, {}
    for key, hits in sorted(candidates.items()):
        bare = hits.pop("_bare", None)  # type: ignore[arg-type]
        slugs = sorted(hits)
        if len(slugs) > 1:
            ambiguous[key] = slugs
            continue
        if bare and " " not in key:
            if len(key) < blm.MIN_BARE_ALIAS_CHARS:
                risky[key] = f"bare alias shorter than {blm.MIN_BARE_ALIAS_CHARS} characters"
                continue
            if bare in blm.RISKY_BARE_ALIASES:
                risky[key] = blm.RISKY_BARE_ALIASES[bare]
                continue
        tokens[key] = slugs[0]
    return tokens, ambiguous, risky, owners


def report(rows, active, label, total_pop=None, use_designations=False):
    tokens, ambiguous, risky, owners = build_tokens(rows, active, use_designations)
    lost = sum(owners[k]["current"] for k in ambiguous)
    print(f"\n{label}")
    print(f"  areas {len(active):>3} · tokens {len(tokens):>5} · ambiguous {len(ambiguous):>3} "
          f"· risky-bare {len(risky):>3}")
    if total_pop:
        print(f"  population that loses its OWN CURRENT place name: {lost:,} "
              f"({100 * lost / total_pop:.2f}% of {total_pop:,})")
    return tokens, ambiguous, risky, owners, lost


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--by-wave", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    rows = load_fixture()
    areas = area_table(rows)
    all_slugs = sorted(areas)
    total_pop = sum(a["population"] for a in areas.values())
    if len(all_slugs) != 47:
        sys.stderr.write(f"WARNING: fixture has {len(all_slugs)} areas, expected 47\n")

    live = json.loads(LIVE_MATCHER.read_text(encoding="utf-8"))

    # ── the two HISTORICAL arms: the pre-E0c form generator, kept so E0b's recorded numbers
    #    stay reproducible after the designation column shipped (2026-08-12). They are the
    #    "before" of a decision already taken, not a description of the live matcher.
    legacy_base_tokens, legacy_base_amb, _, _, _ = report(
        rows, list(COVERED), "TODAY (6 areas) — HISTORICAL: pre-E0c invented forms",
        total_pop=total_pop)
    _, legacy_full_amb, _, _, _ = report(
        rows, all_slugs, "FULL ONTARIO (47 areas) — HISTORICAL: pre-E0c invented forms",
        total_pop=total_pop)

    # ── the two SHIPPED arms: what the live builder does now that the crosswalk carries
    #    each municipality's designation. These are the numbers a wave should be read against.
    base_tokens, base_amb, _, _, _ = report(
        rows, list(COVERED), "TODAY (6 areas) — SHIPPED: designation-aware",
        total_pop=total_pop, use_designations=True)
    scope_tokens, scope_amb, _, scope_owners, _ = report(
        rows, list(IN_SCOPE), "IN SCOPE (12 areas) — SHIPPED: designation-aware",
        total_pop=total_pop, use_designations=True)
    full_tokens, full_amb, full_risky, owners, full_lost = report(
        rows, all_slugs, "FULL ONTARIO (47 areas) — SHIPPED: designation-aware",
        total_pop=total_pop, use_designations=True)

    # What the arc we are ACTUALLY running breaks. Since S1 this is the number that decides
    # anything: a token claimed by a covered area and an UNCOVERED one is settled by
    # served-beats-unserved and never becomes ambiguous at all, so only two IN-SCOPE areas
    # colliding still costs a token.
    declared = live.get("resolved_ambiguous", {})
    scope_collide = sorted(k for k in scope_amb if k in live["tokens"])
    scope_broken = [k for k in scope_collide if k not in declared]
    print(f"\n  LIVE tokens LOST across the 12 IN-SCOPE areas: "
          f"{len(scope_broken)} of {len(live['tokens'])}"
          f"{'' if scope_broken else '  ← nothing this arc onboards costs a live token'}")
    for k in scope_broken:
        print(f"     {k:<28} live→{live['tokens'][k]:<10} claimed by "
              f"{', '.join(scope_amb[k])}   pop {scope_owners[k]['current']:,}")
    for k in (k for k in scope_collide if k in declared):
        print(f"     (collides but DECLARED-RESOLVED: {k} → {declared[k]['to']} over "
              f"{', '.join(declared[k]['over'])})")

    # what breaks, against the SHIPPED generator
    lost_live = sorted(k for k in full_amb if k in live["tokens"])
    lost_proj = sorted(k for k in full_amb if k not in base_amb)
    killed = sorted(set(legacy_full_amb) - set(full_amb))
    print(f"\n  LIVE tokens (from web/prompt/locale_matcher.json) that go ambiguous at 47 areas: "
          f"{len(lost_live)} of {len(live['tokens'])}")
    for k in lost_live:
        print(f"     {k:<28} live→{live['tokens'][k]:<10} claimed by "
              f"{', '.join(full_amb[k])}   pop {owners[k]['current']:,}")
    print(f"  ({len(killed)} further collisions the designation column removed outright: "
          f"{', '.join(killed)})")

    print(f"\n  ALL newly-ambiguous tokens at 47 areas ({len(lost_proj)}); `own` is the population "
          f"whose CURRENT place name this is:")
    for k in sorted(lost_proj, key=lambda k: -owners[k]["current"]):
        kind = "own  " if owners[k]["current"] else "alias"
        print(f"     {kind} {k:<30} {owners[k]['current']:>9,}  {', '.join(full_amb[k])}")

    if args.by_wave:
        print("\n" + "=" * 78)
        print("PER-WAVE — what onboarding each wave costs areas already covered")
        print("=" * 78)
        active = list(COVERED)
        prev_tokens = base_tokens
        for i, w in enumerate(WAVES, 1):
            active += w
            t, amb, _, own_i, _ = report(
                rows, active, f"after W{i} ({', '.join(w)})", total_pop=total_pop,
                use_designations=True)
            broke = sorted(k for k in amb if k in prev_tokens)
            for k in broke:
                print(f"       breaks {k:<26} was→{prev_tokens[k]:<18} now {', '.join(amb[k])}"
                      f"   own-pop {own_i[k]['current']:,}")
            if not broke:
                print("       breaks nothing that already resolved")
            prev_tokens = t

    if args.json:
        (ROOT / "scripts" / "fixtures" / "collision_measurement.json").write_text(
            json.dumps({"total_population": total_pop,
                        "generator": "designation-aware (shipped 2026-08-12, session E0c)",
                        "tokens_6": len(base_tokens), "tokens_47": len(full_tokens),
                        "ambiguous_47": full_amb,
                        "own_population": {k: owners[k]["current"] for k in full_amb},
                        "live_tokens_lost": lost_live,
                        "population_losing_own_name_47": full_lost,
                        "ambiguous_47_legacy_generator": legacy_full_amb},
                       indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print("\nwrote scripts/fixtures/collision_measurement.json")


if __name__ == "__main__":
    main()
