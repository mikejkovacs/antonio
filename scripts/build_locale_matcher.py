#!/usr/bin/env python3
"""
build_locale_matcher.py — the BUILD-TIME half of locale routing
(`notes/retrieval_design.md` §4.3).

Emits `web/prompt/locale_matcher.json`: a flat token -> area-slug table the runtime
matcher (`web/lib/locale.ts`) and the golden harness both read. Nothing about the
geography is hand-listed here — every token is DERIVED from `data/geography_crosswalk.csv`
through `scripts/shard_classify.py`, the same module that decides which slice a row
renders into. That is the point: if the matcher and the classifier disagreed about what
"Bramalea" means, the seam would attach a slice that does not contain the programs the
answer needs, and nothing else in the pipeline would notice.

WHAT GOES IN THE TABLE
  - every municipality in the crosswalk, plus qualified forms ("Town of Milton",
    "Clearview Township") so a municipality whose bare name is ambiguous or risky is
    still reachable when the family writes it out;
  - every `former_municipalities` alias (Bramalea, Stayner, Scarborough, Woodbridge …) —
    these live in the crosswalk CSV, NOT in shard_classify.municipality_area_map(), so
    they are folded in here;
  - every area name and its natural variants ("Peel", "Region of Peel", "Peel Region",
    "Regional Municipality of Peel", "County of Simcoe", "Simcoe County");
  - the separated cities Barrie and Orillia, which reach the data only through
    shard_classify.SEPARATED_CITY_SERVICE_AREA and group into the Simcoe slice.

WHAT IS EXCLUDED, AND WHY IT IS EXCLUDED MECHANICALLY
  1. AMBIGUOUS — a token that resolves to more than one area is dropped, whatever it is.
     This is what catches bare "York" (Regional Municipality of York AND a former
     Toronto municipality) without anyone having to think of it, and it also catches
     "Sheridan" (Mississauga and Oakville both have one) and "Clearview" (a Simcoe
     township and an Oakville neighbourhood). The rule is the guard; the examples are
     just the rows it happens to hit today. A new area that collides with an existing
     token silently *loses* the token rather than silently mis-routing it.
     A token may be rescued from this rule ONLY by a declared entry in
     AMBIGUOUS_TOKEN_RESOLUTIONS below — one reasoned line per token, never a heuristic.
  2. RISKY BARE FORM — a one-word alias that is a common English word, a common personal
     name, or a better-known place elsewhere ("Maple", "Scott", "Tottenham"). These would
     fire on ordinary caregiver prose. Shorter than 5 characters is handled mechanically
     (King, Tiny, Tay, Essa, Oro, Ivy, Holt); the rest need judgement, so they are listed
     in RISKY_BARE_ALIASES with the reason. Exclusion applies to the BARE form only —
     "Township of Tiny" and "King City" stay in the table, so the locale is still
     reachable when it is written unambiguously.

The asymmetry behind both rules: a MISS costs nothing structural (core-only is a complete
federal/provincial answer and the prompt asks for locale early), while a FALSE ATTACH ships
another area's municipal layer and invites a local answer for the wrong town. When in doubt,
drop the token.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shard_classify as sc  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "web" / "prompt" / "locale_matcher.json"

# A bare one-word alias shorter than this is never matched on its own — too likely to be
# an ordinary word. Catches King, Tiny, Tay, Essa, Oro, Ivy, Holt without a hand list.
MIN_BARE_ALIAS_CHARS = 5

# One-word aliases whose bare form would fire on ordinary prose. Bare form only: the
# qualified forms generated below ("Town of X", "X Township") are unaffected, and so is
# any multi-word alias that contains the token ("Alton Village", "Churchill Meadows").
RISKY_BARE_ALIASES = {
    # common English words
    "Cachet": "common English word",
    "Concord": "common English word",
    "Dixie": "common English word / region name",
    "Lisle": "common English word (fabric)",
    "Maple": "common English word",
    "Rugby": "common English word (the sport)",
    "Snowball": "common English word",
    "Utopia": "common English word",
    # common personal names
    "Angus": "common personal name",
    "Baldwin": "common personal name",
    "Baxter": "common personal name",
    "Beaty": "common personal name",
    "Bronte": "common personal name (the Brontë sisters)",
    "Churchill": "common personal name",
    "Clarkson": "common personal name",
    "Coates": "common personal name",
    "Colgan": "common personal name",
    "Cornell": "common personal name / university",
    "Dempsey": "common personal name",
    "Edgar": "common personal name",
    "Egbert": "common personal name",
    "Everett": "common personal name",
    "Harrison": "common personal name",
    "Jefferson": "common personal name",
    "Loretto": "common personal name",
    "Scott": "common personal name",
    "Sharon": "common personal name",
    "Thornton": "common personal name",
    "Virginia": "common personal name / US state",
    "Willmott": "common personal name",
    # better known as a place elsewhere
    "Brentwood": "better known elsewhere (US/UK)",
    "Cheltenham": "better known elsewhere (UK)",
    "Dunedin": "better known elsewhere (NZ)",
    "Palermo": "better known elsewhere (Italy)",
    "Stroud": "better known elsewhere (UK)",
    "Tottenham": "better known elsewhere (London)",
}


# Tokens that two covered areas both claim, and which we nonetheless keep — resolved to ONE
# area by an explicit, reasoned decision. This is the owner-decided escape hatch on
# drop-on-ambiguity (2026-08-12, session E0b): the default stays "drop", because a false
# attach is worse than a miss, but a token whose two claimants are wildly unequal — a city of
# 569,353 against a township of 11,059 that shares its name — should not cost the city its own
# name. Rules:
#   - one entry per token, each carrying the reason and the loser, in writing;
#   - the losing area must still be reachable by another form the family would plausibly
#     write, and the entry has to say which;
#   - NEVER add an entry to make a validator quiet. It is a statement about which family is
#     more likely to have typed the word.
# Empty today. The first entry is Wave 4's, when Northumberland's Township of Hamilton
# collides with the City of Hamilton (measured: the only 2 of 406 live tokens the whole
# 41-area expansion breaks — `notes/ontario_wave_manifest.md`).
AMBIGUOUS_TOKEN_RESOLUTIONS: dict = {
    # "hamilton": ("hamilton", "City of Hamilton 569,353 vs Township of Hamilton 11,059; "
    #              "the township stays reachable as 'Hamilton Township' and 'Township of "
    #              "Hamilton', which is how Northumberland residents write it"),
}


def normalize(text: str) -> str:
    """Fold a token or a haystack into the matcher's comparison form: lowercase, no
    apostrophes ("Jackson's Point" == "Jacksons Point"), hyphens and dashes as spaces
    ("Oro-Medonte" == "Oro Medonte"), whitespace collapsed. The runtime matcher applies
    the IDENTICAL transform to conversation text — see web/lib/locale.ts, and the parity
    test that runs both implementations over the same fixtures."""
    text = text.replace("’", "").replace("'", "")
    text = re.sub(r"[‐-―\-/]+", " ", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def municipality_forms(name: str, designation: str) -> list:
    """The written forms of a municipality name, from its REAL designation.

    Until 2026-08-12 the crosswalk did not carry the designation, so a lower-tier place got
    all six forms — "City of Milton", "Township of Milton", "Municipality of Milton" — on the
    reasoning that a form nobody uses costs nothing. At 47 areas it costs plenty: a form
    nobody uses still COLLIDES. Ontario has a Township of Hamilton in Northumberland, and
    generating "City of Hamilton" for it would have taken that token away from the city of
    569,353 people that actually is one. Measured province-wide, inventing designations
    manufactured 6 of 26 collisions out of nothing (`notes/ontario_wave_manifest.md`).

    So: the bare name, the one qualified form the place actually has, and — for townships —
    the postfixed form ("Clearview Township") that people write as readily as the prefixed one.
    """
    if not designation:
        # Haldimand County, Norfolk County, The Nation Municipality: the official name already
        # contains the designation, so MMAH publishes none and there is no second form to make.
        return [name]
    forms = [name, f"{designation} of {name}"]
    if designation == "Township":
        forms.append(f"{name} Township")
    return forms


def area_forms(group: dict) -> list:
    """The written forms of an AREA name, from its own short/full names."""
    short, full = group["short"], group["full"]
    if group["kind"] == "single":
        return [short, full, f"City of {short}"]
    return [short, full, f"Region of {short}", f"{short} Region",
            f"Regional Municipality of {short}", f"County of {short}", f"{short} County"]


def build() -> dict:
    groups = sc.area_groups()
    slug_of_full = {g["full"]: g["slug"] for g in groups}

    # candidate token -> {slug: [source label, ...]}
    candidates = defaultdict(lambda: defaultdict(list))

    def add(form: str, slug: str, source: str, bare_name: str = None):
        key = normalize(form)
        if key:
            candidates[key][slug].append(source)
            candidates[key]["_bare"] = bare_name  # type: ignore[index]

    for g in groups:
        for form in area_forms(g):
            # Area SHORT names are exempt from the length heuristic (they are passed as
            # bare_name=None). That heuristic exists for obscure settlement aliases, not
            # for the six words the prompt itself teaches the model to use — dropping bare
            # "Peel" (4 chars) would gut the most-used locale token in the vocabulary.
            # They are still subject to the ambiguity rule, which is what keeps bare "York"
            # out. Residual risk accepted and named: "Simcoe" is also a town in Norfolk
            # County, which we do not cover, so a Norfolk family writing it gets the
            # County of Simcoe slice; the answer still bridges the locale, and they can
            # correct it.
            add(form, g["slug"], "area name")
        for city in g["separated"]:
            # Barrie / Orillia: municipally single-tier, but the County of Simcoe is their
            # Service System Manager, so they route to the Simcoe slice (shard_classify).
            # They are not crosswalk rows, so their designation is not data — both are
            # cities, which is why the map is typed as {city: area} and not {place: area}.
            for form in municipality_forms(city, "City"):
                add(form, g["slug"], "separated city", bare_name=city if form == city else None)

    for r in sc.load("geography_crosswalk"):
        muni = r["municipality"]
        slug = slug_of_full[r["service_area"]]
        for form in municipality_forms(muni, r["designation"]):
            add(form, slug, "municipality", bare_name=muni if form == muni else None)
        for alias in (r.get("former_municipalities") or "").split("|"):
            alias = alias.strip()
            if alias:
                add(alias, slug, f"former municipality of {muni}", bare_name=alias)

    tokens, ambiguous, risky, resolved = {}, {}, {}, {}
    for key, hits in sorted(candidates.items()):
        bare_name = hits.pop("_bare", None)  # type: ignore[arg-type]
        slugs = sorted(hits)
        if len(slugs) > 1:
            decision = AMBIGUOUS_TOKEN_RESOLUTIONS.get(key)
            if not decision:
                ambiguous[key] = slugs
                continue
            winner, reason = decision
            if winner not in slugs:
                raise SystemExit(
                    f"AMBIGUOUS_TOKEN_RESOLUTIONS[{key!r}] resolves to {winner!r}, which is not "
                    f"one of the areas claiming the token ({slugs}). Either the areas moved or "
                    f"the entry is stale — a resolution nobody claims routes a family nowhere.")
            resolved[key] = {"to": winner, "over": [s for s in slugs if s != winner],
                             "reason": reason}
            tokens[key] = winner
            continue
        if bare_name and " " not in key:
            if len(key) < MIN_BARE_ALIAS_CHARS:
                risky[key] = f"bare alias shorter than {MIN_BARE_ALIAS_CHARS} characters"
                continue
            if bare_name in RISKY_BARE_ALIASES:
                risky[key] = RISKY_BARE_ALIASES[bare_name]
                continue
        tokens[key] = slugs[0]

    unused = sorted(set(RISKY_BARE_ALIASES) - {n for n in RISKY_BARE_ALIASES
                                               if normalize(n) in risky})
    return {
        "_generated_by": "scripts/build_locale_matcher.py — do not hand-edit",
        "_source": "data/geography_crosswalk.csv via scripts/shard_classify.py",
        "_matching_rules": (
            "Normalize text and tokens identically (lowercase; drop apostrophes; hyphens "
            "and slashes to spaces; collapse whitespace), then match tokens on word "
            "boundaries, LONGEST TOKEN FIRST so 'Churchill Meadows' cannot also fire the "
            "'Churchill' token. Per turn: a user turn contributes every area it names; an "
            "assistant turn contributes only when it names exactly ONE area (a locale "
            "bridge names one — an enumeration or a clarifying question names several). "
            "Union across the whole history, so the attached set only ever grows."
        ),
        "area_slugs": sc.area_slugs(),
        "tokens": tokens,
        "excluded_ambiguous": ambiguous,
        "resolved_ambiguous": resolved,
        "excluded_risky_bare": risky,
        "_unused_risky_entries": unused,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if the committed artifact is stale (CI)")
    args = ap.parse_args()

    data = build()
    text = json.dumps(data, indent=2, ensure_ascii=False, sort_keys=False) + "\n"

    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            sys.stderr.write(f"STALE: {OUT} differs from data/. Run scripts/regenerate_artifacts.sh\n")
            sys.exit(1)
        sys.stderr.write("locale_matcher.json in sync\n")
        return

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    if data["_unused_risky_entries"]:
        sys.stderr.write(
            "  LOCALE MATCHER — RISKY_BARE_ALIASES entries that matched nothing (stale?): "
            + ", ".join(data["_unused_risky_entries"]) + "\n")
    sys.stderr.write(
        f"  LOCALE MATCHER — {len(data['tokens'])} tokens over {len(data['area_slugs'])} areas · "
        f"{len(data['excluded_ambiguous'])} dropped as ambiguous "
        f"({', '.join(sorted(data['excluded_ambiguous'])[:6])}"
        f"{'…' if len(data['excluded_ambiguous']) > 6 else ''}) · "
        f"{len(data['resolved_ambiguous'])} ambiguous but RESOLVED by declaration"
        f"{' (' + ', '.join(sorted(data['resolved_ambiguous'])) + ')' if data['resolved_ambiguous'] else ''} · "
        f"{len(data['excluded_risky_bare'])} dropped as risky bare forms\n")


if __name__ == "__main__":
    main()
