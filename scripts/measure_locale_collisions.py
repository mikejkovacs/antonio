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


def designated_forms(name, designation, status):
    """The forms a municipality would generate if the crosswalk carried its DESIGNATION.

    `build_locale_matcher.municipality_forms()` cannot know whether a lower-tier place is a
    town or a township, so it emits all of them — which is why a Township of Hamilton in
    Northumberland would generate "City of Hamilton" and collide with the actual city. With
    the designation in hand there is exactly one qualified form, and the collision is only
    on the BARE name, which is a genuine ambiguity rather than a manufactured one."""
    if status == "Single Tier" or designation == "City":
        return [name, f"City of {name}"] if designation == "City" else [name, f"{designation} of {name}"]
    forms = [name, f"{designation} of {name}"]
    if designation == "Township":
        forms.append(f"{name} Township")
    return forms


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
                forms = blm.municipality_forms(
                    r["municipality"], "single" if r["municipal_status"] == "Single Tier" else "lower")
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

    # 1. the six today, as the projection models them — the apples-to-apples base
    base_tokens, base_amb, _, _, _ = report(
        rows, list(COVERED), "TODAY (6 areas, projected name table)", total_pop=total_pop)

    # 2. full Ontario
    full_tokens, full_amb, full_risky, owners, full_lost = report(
        rows, all_slugs, "FULL ONTARIO (47 areas)", total_pop=total_pop)

    # 3. full Ontario, if the crosswalk carried each municipality's DESIGNATION
    d_tokens, d_amb, _, d_owners, d_lost = report(
        rows, all_slugs, "FULL ONTARIO (47 areas), designation-aware forms",
        total_pop=total_pop, use_designations=True)

    # 4. what breaks
    lost_live = sorted(k for k in full_amb if k in live["tokens"])
    lost_proj = sorted(k for k in full_amb if k not in base_amb)
    print(f"\n  LIVE tokens (from web/prompt/locale_matcher.json) that go ambiguous at 47 areas: "
          f"{len(lost_live)} of {len(live['tokens'])}")
    for k in lost_live:
        fix = "" if k in d_amb else "   [fixed by designation-aware forms]"
        print(f"     {k:<28} live→{live['tokens'][k]:<10} claimed by "
              f"{', '.join(full_amb[k])}   pop {owners[k]['current']:,}{fix}")

    print(f"\n  ALL newly-ambiguous tokens at 47 areas ({len(lost_proj)}); `own` is the population "
          f"whose CURRENT place name this is:")
    for k in sorted(lost_proj, key=lambda k: -owners[k]["current"]):
        kind = "own  " if owners[k]["current"] else "alias"
        fix = "  [gone with designations]" if k not in d_amb else ""
        print(f"     {kind} {k:<30} {owners[k]['current']:>9,}  "
              f"{', '.join(full_amb[k])}{fix}")

    if args.by_wave:
        print("\n" + "=" * 78)
        print("PER-WAVE — what onboarding each wave costs areas already covered")
        print("=" * 78)
        active = list(COVERED)
        prev_tokens = base_tokens
        for i, w in enumerate(WAVES, 1):
            active += w
            t, amb, _, own_i, _ = report(
                rows, active, f"after W{i} ({', '.join(w)})", total_pop=total_pop)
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
                        "tokens_6": len(base_tokens), "tokens_47": len(full_tokens),
                        "ambiguous_47": full_amb,
                        "own_population": {k: owners[k]["current"] for k in full_amb},
                        "live_tokens_lost": lost_live,
                        "population_losing_own_name_47": full_lost,
                        "population_losing_own_name_47_with_designations": d_lost,
                        "ambiguous_47_with_designations": d_amb},
                       indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print("\nwrote scripts/fixtures/collision_measurement.json")


if __name__ == "__main__":
    main()
