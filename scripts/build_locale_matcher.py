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
  - every `former_municipalities` alias (Stayner, Scarborough, Woodbridge …) and every
    `everyday_names` alias (Bramalea, Clarkson, Keswick, Malton, Aldershot …) —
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

# ── FUZZY MATCHING FOR VOICE (S1) ────────────────────────────────────────────────────
# Speech-to-text mangles proper nouns: "Penetanguishene" comes back as "Penny Tang wishing",
# "Oro-Medonte" as "Oro Medanti". Voice is a first-class MVP requirement, so a mangled
# municipality name must not be silently indistinguishable from no location at all.
#
# FUZZY PROPOSES; IT NEVER ATTACHES ON ITS OWN JUDGEMENT. A false attach serves a family
# another region's municipal layer and invites a confident local answer for the wrong town —
# strictly worse than asking. So a near miss routes to the clarifying ask by default, and
# attaches only when ONE candidate clears the high bar AND the runner-up is well behind it.
# Both numbers live here and are copied into the artifact, so the TypeScript and Python
# implementations cannot drift apart on a threshold (check_locale_parity.py runs both).
FUZZY_MIN_TOKEN_CHARS = 6     # below this, an edit or two is a different word, not a mangling
FUZZY_PROPOSE = 0.78          # similarity worth asking about
#
# ── THE ATTACH RULE CHANGED 2026-08-17, and the change is "the GAP decides, not the score" ──
# It used to need 0.92 absolute. Measured cost of that: "Wichurch Stoufville" scores 0.857
# against Whitchurch-Stouffville with the runner-up at 0.40 — nothing else is remotely close,
# a human reads it instantly — and we refused to attach, told the model the family probably
# means "the Regional Municipality of York", and withheld York's slice. The model then named
# Mobility Plus from training knowledge in 4 of 6 samples. That was never the model inventing;
# it was us naming the place and hiding the data.
#
# The owner's rule (2026-08-17): "reference it against a list we have. If there's no conflict,
# then we know. If there is a conflict, we just ask." A GAP is what "no conflict" means, and an
# absolute threshold cannot express it — 0.857 with nothing behind it is certain, while 0.909
# with a rival at 0.909 is a coin toss. Re-admitting the everyday names makes this sharper, not
# looser: it introduces Buttonville/Huttonville at 0.909 (Markham vs Brampton) and Brown
# Hill/Crown Hill at 0.889. A LOWER absolute bar would start guessing between those pairs. The
# gap rule sends them to the ask, which is exactly right, while letting Whitchurch through.
FUZZY_ATTACH = 0.80           # a mangling this close is worth acting on…
FUZZY_RUNNER_UP_GAP = 0.15    # …only when the next-best candidate is decisively behind
FUZZY_MAX_WORDS = 7           # longest token, in words, so the runtime knows its window

# One-word aliases whose bare form would fire on ordinary prose. Bare form only: the
# qualified forms generated below ("Town of X", "X Township") are unaffected, and so is
# any multi-word alias that contains the token ("Alton Village", "Churchill Meadows").
RISKY_BARE_ALIASES = {
    # common English words
    # common personal names
    "Baldwin": "common personal name",
    "Bronte": "common personal name (the Brontë sisters)",
    # better known as a place elsewhere
    "Tottenham": "better known elsewhere (London)",
    # ── added with the EVERYDAY NAMES re-admission (2026-08-17) ──────────────────
    # Ordinary English words and very common personal names. Listing one here no longer DROPS
    # it — since the cue gate landed the same day, it means "this bare name only counts in a
    # place position". "I live in Maple" reaches York; "we tapped the maple trees" reaches
    # nothing. The first draft of this list did drop them, which was the wrong trade: it cost a
    # Maple family their own local tier in order to stop somebody else's maple syrup, and the
    # owner rejected it on sight. Caught by the parity fixtures rather than by inspection —
    # the re-admit measurement checked against this list as it then stood, so it was blind to
    # the risks the re-admission itself created.
    # ── added with W1's five areas (2026-08-21) ───────────────────────────────────
    # Real, distinctive place names that are ALSO ordinary words or famous elsewhere. Cue-gated,
    # not dropped: "I live in Preston" reaches Waterloo; "Preston went to the meeting" reaches
    # nothing. The bare forms come from stripping a designation prefix off a former
    # municipality, which is where this class keeps appearing.
    "Carp": "a fish, as well as a village of Ottawa",
    "Kars": "a village of Ottawa; one letter from 'cars'",
    "Vars": "a village of Ottawa; one letter from 'cars'",
    "Newcastle": "a village of Clarington, and a large English city",
    "Preston": "a district of Cambridge, a common surname, and a large English city",
    "Angus": "common personal name, and a cattle breed",
    "Baxter": "common surname",
    "Churchill": "famous surname",
    "Concord": "ordinary word",
    "Cornell": "better known as the university",
    "Edgar": "common personal name",
    "Everett": "common personal name",
    "Harrison": "common surname",
    "Jefferson": "common surname",
    "Lakeview": "generic — fires on facility and building names",
    "Maple": "ordinary word (maple syrup, maple trees)",
    "Rugby": "ordinary word — the sport",
    "Scott": "very common personal name",
    "Sharon": "very common personal name",
    "Snowball": "ordinary word",
    "Utopia": "ordinary word",
    "Virginia": "common personal name",
    # ── added with the province-wide spine (S1, 2026-08-17) ──────────────────────
    # Small uncovered townships and former municipalities whose bare name is an ordinary
    # word or a very common surname. A false fire here attaches no wrong slice — there is
    # no slice — but it does tell the turn the family named a place we do not serve, when
    # what they wrote was a doctor's surname or a figure of speech. That is worse than
    # silence. Deliberately NOT listed: London, Windsor, Kingston, Chatham, Cambridge,
    # Perth, Essex, Woodstock, Norwich, Warwick. Those are better known elsewhere too, but
    # for a municipality the bare name is usually the ONLY form a family writes, and four of
    # them are areas this arc is about to onboard.
    "Alfred": "common personal name",
    "Armour": "common English word",
    "Arthur": "common personal name",
    "Athol": "common personal name",
    "Carling": "common personal name / a beer",
    "Casey": "common personal name",
    "Gordon": "common personal name",
    "Harris": "common personal name",
    "Hilton": "common personal name / hotel chain",
    "Hudson": "common personal name",
    "Laird": "common English word (a Scottish landowner)",
    "Machin": "common personal name",
    "Marathon": "common English word (the race)",
    "Morris": "common personal name",
    "Prince": "common English word / personal name",
    "Russell": "common personal name",
    "Ryerson": "common personal name / university",
    "Strong": "common English word",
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
# Note this map now fires ONLY on a covered-vs-covered collision. A token claimed by a
# covered area and an uncovered one is settled mechanically by served-beats-unserved (see
# build()), so the Hamilton case this map was originally written for — the City against
# Northumberland's township — never reaches it.
AMBIGUOUS_TOKEN_RESOLUTIONS: dict = {
    "york": ("york", "York Region 1,173,334 is a CURRENT place name; the City of York was "
                     "amalgamated into Toronto in 1998 and its residents write 'Toronto' or "
                     "their neighbourhood. Owner decision 2026-08-14."),
    # ── W1, 2026-08-21 — six genuine contests between two newly-onboarded areas ────────
    # These are NOT curation. Each name really is used in both places, so declining to claim
    # it for either would cost two areas a real name. The rule applied is the one the map
    # exists for: name the winner, the loser, the reason, and the form by which the loser
    # stays reachable. (The three tokens that went ambiguous and are NOT here — `downtown`,
    # `southwood`, `mount carmel` — were dropped at source instead, because reading them
    # showed they are not names anyone writes for where they live.)
    "vanier": ("ottawa",
               "Vanier is a former CITY of ~17,000 and one of Ottawa's eleven pre-2001 "
               "municipalities; Oshawa's is a small neighbourhood. An Oshawa family writes "
               "'Oshawa'. Decided W1, 2026-08-21."),
    "metcalfe": ("ottawa",
                 "Metcalfe is a current village in Ottawa, named verbatim in the City's own "
                 "Zoning By-law 2008-250 village list, and a major downtown street. The loser "
                 "is the former Township of Metcalfe, amalgamated into Adelaide-Metcalfe in "
                 "2001 — whose residents write 'Adelaide-Metcalfe', still its own token by "
                 "longest-match, or Strathroy. Decided W1, 2026-08-21."),
    "westmount": ("london",
                  "London's Westmount is a residential neighbourhood anchored by Westmount "
                  "Mall; Kitchener's is a road and golf club. Both are real, which is why this "
                  "is a resolution and not a drop. A Kitchener family reaches Waterloo Region "
                  "by writing 'Kitchener'. Decided W1, 2026-08-21."),
    "rockway": ("waterloo",
                "Rockway is a Kitchener neighbourhood with Rockway Gardens, the Rockway Centre "
                "and the Rockway golf course; Lincoln's is a rural hamlet on Rockway Road. A "
                "Lincoln family reaches Niagara as 'Lincoln', 'Beamsville' or 'Vineland'. "
                "Decided W1, 2026-08-21."),
    "rosebank": ("durham",
                 "Rosebank is a substantial lakeside Pickering neighbourhood; Wilmot's is a "
                 "hamlet. A Wilmot family reaches Waterloo as 'Wilmot', 'New Hamburg' or "
                 "'Baden'. Decided W1, 2026-08-21."),
    "roseville": ("waterloo",
                  "Roseville is a named North Dumfries hamlet on Roseville Road — and North "
                  "Dumfries is exactly the kind of township name residents do not write, which "
                  "makes the hamlet name load-bearing there. Uxbridge's is minor and its "
                  "residents write 'Uxbridge'. Decided W1, 2026-08-21."),

}


# THE RELIEF VALVE (owner decision 2026-08-17). Names decision 4's rule DROPS, re-admitted one
# at a time by explicit decision. It is deliberately NOT the `former_municipalities` column: that
# column means "this place was its own incorporated municipality", and writing a name into it that
# was not one would corrupt the rule and get the name re-pruned by the next person who applies it.
# So the exception lives here, in the open, where it can be read and reversed.
#
# The bar for an entry, in order:
#   1. MEASURED DEMAND in the no-match log (`npm run gaps:areas`, DROPPED NAMES) — never an
#      argument about how well known a name is. Everyone thinks their example is the famous one.
#   2. …OR the rule's own safety net is missing for this name. The prune is survivable because a
#      dropped name almost always sits inside a municipality whose CURRENT name families also
#      write: a Keswick family says "Georgina", a Malton family says "Mississauga". Where that
#      fallback does not exist, the drop costs the municipality every everyday form it had, and
#      waiting for the log means waiting while nobody can reach it.
#   3. One entry, one reason, in writing, naming the municipality it routes to.
RE_ADMITTED_NAMES = {
    "King City": ("King", "The rule drops it correctly — King City was never its own municipality, "
                          "just the largest settlement in King Township. It is re-admitted under "
                          "bar 2: bare 'King' is four characters and excluded as a risky bare "
                          "alias, so the prune left the Township of King with NO everyday name at "
                          "all — a family had to write 'King Township' or 'Township of King' to "
                          "reach their own area. That is the one case the fallback argument does "
                          "not cover. Owner decision 2026-08-17."),
}


# Municipalities that no BARE everyday name reaches — a family has to write the qualified form
# ("Township of Tiny") to get their own local tier. All four are sub-MIN_BARE_ALIAS_CHARS township
# names that the length heuristic excludes for good reason: they are ordinary English words and
# would fire on prose. This is the ACCEPTED baseline, and check_reachability() below fails the
# build if the set ever grows — which is the point. It is the relief valve's stopping rule, and it
# is a QUERY rather than a judgement: not "is this name well known?" (unfalsifiable, and the
# question decision 4 exists to stop us asking) but "can a family reach this municipality at all?"
#
# ⚠ W1 WILL TRIP THIS ON AJAX. Bare "ajax" is four characters, so onboarding Durham makes 126,666
# people reachable only as "Town of Ajax". The fix is a declared entry here or a re-admitted name
# — NOT lowering MIN_BARE_ALIAS_CHARS, which would re-admit bare king/tiny/tay/essa as a side
# effect and is a routing change needing its own gate.
NO_BARE_NAME_ACCEPTED = {
    "King": "4 chars; and 'King Street' is in every Ontario town. Reachable as King City "
            "(re-admitted 2026-08-17), King Township, Township of King.",
    "Tiny": "4 chars; an ordinary English word — 'a tiny chance he qualifies' must not fire.",
    "Tay":  "3 chars; a fragment of countless words.",
    "Essa": "4 chars; a fragment ('essay', names).",
}


# ── SHORT MUNICIPALITY NAMES, DECLARED ────────────────────────────────────────────────
# MIN_BARE_ALIAS_CHARS exists for OBSCURE SETTLEMENT ALIASES that are ordinary English words
# or word fragments — King, Tiny, Tay, Essa. It is right for those. It is wrong for a real
# municipality whose short name is a proper noun in every use, and S1 measured what that
# costs: a family who has already typed where they live gets asked for it again, and nothing
# anywhere records that they answered.
#
# Lowering the constant is NOT the fix — it would re-admit bare king/tiny/tay/essa as a side
# effect, which is a routing change for four other places at once (S1's own instruction). One
# declared entry per name, with the reason, is.
#
# Entries here skip the LENGTH heuristic only. Everything else still applies: ambiguity,
# served-beats-unserved, and the cue gate if the name is also in RISKY_BARE_ALIASES.
SHORT_MUNICIPALITY_NAMES = {
    # Rural villages named in their own municipality's official plan or zoning by-law, whose
    # MUNICIPALITY'S name is not what residents write. That is the criterion, not fame: a Carp
    # resident says Carp, and "Ottawa" is a city of a million they are 30 km outside. All are
    # additionally cue-gated below where the bare form is also an ordinary word.
    "Carp": "4 chars; a named village in Ottawa's Zoning By-law 2008-250. Cue-gated (a carp is "
            "also a fish). Onboarded W1, 2026-08-21.",
    "Kars": "4 chars; a named village in Ottawa's Zoning By-law 2008-250. Cue-gated. W1.",
    "Vars": "4 chars; a named village in Ottawa's Zoning By-law 2008-250. Cue-gated. W1.",
    "Arva": "4 chars; a Middlesex Centre settlement — and 'Middlesex Centre' is precisely the "
            "kind of municipality name nobody writes. W1, 2026-08-21.",
    "Birr": "4 chars; a Middlesex Centre settlement, same reasoning as Arva. W1, 2026-08-21.",
    "Ayr": "3 chars, and the everyday name of the Township of NORTH DUMFRIES — a family in Ayr "
           "says Ayr, not North Dumfries. Matching is on WORD BOUNDARIES, so a 3-character "
           "token cannot fire inside another word; the only real namesake is a town in "
           "Scotland, which nobody writes in a sentence about their Ontario family. Onboarded "
           "W1, 2026-08-21.",
    "Galt": "4 chars, a former CITY absorbed into Cambridge in 1973 and still the name half of "
            "Cambridge uses for where it lives. Same reasoning as Ayr: a proper noun in every "
            "use, on a word-boundary match. Onboarded W1, 2026-08-21.",
    "Ajax": "4 chars, and the ONLY name 126,666 people write for where they live — Durham's "
            "third-largest municipality. Not an ordinary English word and not a word "
            "fragment: 'Ajax' is a proper noun in every use it has (the town, the Greek "
            "hero, a cleaning brand, a Dutch football club, a web technique), none of which "
            "a caregiver writes in a sentence about their family. So it is NOT cue-gated "
            "either — cue-gating is for ordinary words like Maple and Concord, and gating "
            "this one would cost an Ajax family their slice to guard against a football "
            "score. Onboarded W1, 2026-08-21; predicted by S1's reachability check.",
}


def check_reachability(tokens: dict, groups: list) -> list:
    """Every covered municipality must be reachable by SOME token, and the ones reachable only by
    a qualified form must be declared. Returns report lines; raises if the accepted set grew.

    This exists because the alias prune removed 187 names and the honest question afterwards is
    not "did we drop a famous one" but "did we drop the last one". That question has an answer a
    machine can compute, so a machine computes it on every build."""
    covered = [r["municipality"] for r in sc.crosswalk()]
    unreachable, bare_only_qualified = [], []
    for muni in covered:
        # Compare in the MATCHER's own comparison form. Getting this wrong once already produced
        # a false "Adjala-Tosorontio is unreachable" — tokens fold hyphens to spaces and the raw
        # name does not.
        key = normalize(muni)
        forms = [t for t in tokens if key in t or t in key]
        if not forms:
            unreachable.append(muni)
        elif normalize(muni) not in tokens:
            bare_only_qualified.append(muni)

    if unreachable:
        raise SystemExit(
            f"UNREACHABLE MUNICIPALITIES: {unreachable}. No token of any form reaches them, so a "
            f"family in one cannot get their own local tier by writing anything at all. This is "
            f"never acceptable — fix the crosswalk or the exclusion rules.")
    grew = sorted(set(bare_only_qualified) - set(NO_BARE_NAME_ACCEPTED))
    if grew:
        raise SystemExit(
            f"NO BARE EVERYDAY NAME REACHES: {grew}. A family must write the qualified form "
            f"('Town of X') to reach their own area, and that is not how people write where they "
            f"live. Either re-admit a name they do write (RE_ADMITTED_NAMES) or add a declared "
            f"entry to NO_BARE_NAME_ACCEPTED with the reason. Do NOT lower MIN_BARE_ALIAS_CHARS "
            f"to make this pass — that changes routing for every short name at once.")
    stale = sorted(set(NO_BARE_NAME_ACCEPTED) - set(bare_only_qualified))
    return ([f"  LOCALE MATCHER — reachability OK: {len(covered)} covered municipalities, "
             f"{len(bare_only_qualified)} reachable only by a qualified form "
             f"({', '.join(sorted(bare_only_qualified))})"]
            + ([f"  LOCALE MATCHER — NO_BARE_NAME_ACCEPTED entries no longer needed (stale?): "
                f"{', '.join(stale)}"] if stale else []))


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


# ── AREA-NAME ALIASES ─────────────────────────────────────────────────────────────────
# Ten of the 47 service areas are NAMED FOR A CITY BUT SERVE A COUNTY (E0b structural
# finding (b)). A Strathroy family writes "Middlesex"; they do not write "London", because
# they do not live in London. Skipping these is a silent recall loss for exactly the rural
# families the local tier exists to reach.
#
# The source is `notes/ontario_wave_manifest.md`'s per-area `area-name aliases to carry`
# line — a fact about the area's name, not a research finding. One declared entry per
# alias, with the reason, the same discipline as AMBIGUOUS_TOKEN_RESOLUTIONS. W1 has
# exactly ONE (the W1 block's "W1 has several" is not what the manifest says; the manifest
# is the ground truth and it lists Middlesex alone). W2 adds Essex.
AREA_NAME_ALIASES = {
    "london": [("Middlesex",
                "The City of London is the Service System Manager for Middlesex County's "
                "eight lower-tier municipalities. A family in Strathroy-Caradoc, Newbury or "
                "Lucan Biddulph lives in MIDDLESEX and writes Middlesex; London is the city "
                "next door. No municipality is named Middlesex (Middlesex Centre is a "
                "different token), so the name is free. Manifest, W1.")],
}


def area_forms(group: dict) -> list:
    """The written forms of an AREA name, from its own short/full names."""
    short, full = group["short"], group["full"]
    extra = []
    for alias, _reason in AREA_NAME_ALIASES.get(group["slug"], []):
        extra += [alias, f"{alias} County", f"County of {alias}", f"{alias} Region"]
    if group["kind"] == "single" or group.get("ssm_city"):
        # ssm_city (London, Windsor): the area IS a city, so "Region of London" and
        # "County of London" are forms nobody writes and no place holds. Emitting them
        # would put invented tokens in the table for the sake of a template.
        return [short, full, f"City of {short}"] + extra
    return [short, full, f"Region of {short}", f"{short} Region",
            f"Regional Municipality of {short}", f"County of {short}",
            f"{short} County"] + extra


def describe(kind: str, name: str, row: dict = None, group: dict = None) -> str:
    """A phrase a family would recognise, for the clarifying ask.

    Decision 7 is explicit that an ambiguous locale is resolved by naming the PLACES —
    "Clearview near Oakville, or Clearview Township near Collingwood?" — never by asking
    which region someone is in. Most people cannot answer the second question; a Mississauga
    resident knows they live in Mississauga and does not necessarily know Mississauga is in
    Peel. So every token carries the wording of the place that claimed it, built here where
    the designation and the upper tier are in hand, rather than reconstructed at request
    time from a slug."""
    if kind == "area":
        return f"the {group['full']}"
    if kind == "separated city":
        return f"the City of {name}"
    where = f", in the {row['upper_tier']}" if row.get("upper_tier") else ""
    designation = row.get("designation") or ""
    formal = f"{designation} of {row['municipality']}" if designation else row["municipality"]
    if kind == "municipality":
        return f"the {formal}{where}"
    return f"{name}, a former municipality of the {formal}{where}"


def build() -> dict:
    groups = sc.area_groups()
    slug_of_full = {g["full"]: g["slug"] for g in groups}

    # token -> {"covered": {slug: [source, ...]}, "uncovered": [description, ...],
    #           "bare": name-or-None, "places": [description, ...]}
    def blank():
        return {"covered": defaultdict(list), "uncovered": [], "bare": None, "places": []}

    candidates = defaultdict(blank)

    def add(form: str, slug: str, source: str, description: str, bare_name: str = None):
        key = normalize(form)
        if not key:
            return
        c = candidates[key]
        if slug:
            c["covered"][slug].append(source)
        else:
            c["uncovered"].append(description)
        if description not in c["places"]:
            c["places"].append(description)
        if bare_name:
            c["bare"] = bare_name

    for g in groups:
        for form in area_forms(g):
            # Area SHORT names are exempt from the length heuristic (they are passed as
            # bare_name=None). That heuristic exists for obscure settlement aliases, not
            # for the six words the prompt itself teaches the model to use — dropping bare
            # "Peel" (4 chars) would gut the most-used locale token in the vocabulary.
            # They are still subject to the ambiguity rule. Bare "York" used to be dropped
            # by it; since 2026-08-14 it is RESOLVED to York Region by declaration instead
            # (AMBIGUOUS_TOKEN_RESOLUTIONS), which is the single largest recall repair in
            # the table — 1,173,334 people getting their own region's name back.
            add(form, g["slug"], "area name", describe("area", form, group=g))
        for city in g["separated"]:
            # Barrie / Orillia: municipally single-tier, but the County of Simcoe is their
            # Service System Manager, so they route to the Simcoe slice (shard_classify).
            # They are not crosswalk rows, so their designation is not data — both are
            # cities, which is why the map is typed as {city: area} and not {place: area}.
            for form in municipality_forms(city, "City"):
                add(form, g["slug"], "separated city", describe("separated city", city),
                    bare_name=city if form == city else None)

    for r in sc.spine():
        muni = r["municipality"]
        # A SPINE row (covered=false) contributes tokens with NO area. That is the whole
        # point of the spine: the name is recognised, so the turn can say plainly that we
        # have no local specifics for it, instead of behaving as though the family named
        # nowhere. It attaches no slice, because there is none to attach.
        slug = slug_of_full[r["service_area"]] if r.get("covered") != "false" else None
        for form in municipality_forms(muni, r["designation"]):
            add(form, slug, "municipality", describe("municipality", muni, row=r),
                bare_name=muni if form == muni else None)
        for alias in (r.get("former_municipalities") or "").split("|"):
            alias = alias.strip()
            if alias:
                add(alias, slug, f"former municipality of {muni}",
                    describe("former", alias, row=r), bare_name=alias)
        # EVERYDAY NAMES (2026-08-17) — the names families actually write, whether or not the
        # place was ever incorporated. `former_municipalities` answers a question about municipal
        # history; this column answers the only question that matters at a keyboard: "if someone
        # types this, where do they live?" They are separate columns on purpose, because
        # collapsing them is what got Bramalea deleted.
        for alias in (r.get("everyday_names") or "").split("|"):
            alias = alias.strip()
            if alias:
                add(alias, slug, f"everyday name for {muni}",
                    describe("former", alias, row=r), bare_name=alias)

    # The relief valve, applied after the rule has had its say — so the diff between what the rule
    # produced and what is served is always one readable list.
    covered_rows = {r["municipality"]: r for r in sc.spine() if r.get("covered") != "false"}
    for name, (muni, reason) in RE_ADMITTED_NAMES.items():
        row = covered_rows.get(muni)
        if row is None:
            raise SystemExit(
                f"RE_ADMITTED_NAMES[{name!r}] routes to {muni!r}, which is not a COVERED "
                f"municipality. Either the area was never onboarded or the row moved — a "
                f"re-admitted name that routes nowhere is worse than the drop it was undoing.")
        add(name, slug_of_full[row["service_area"]], f"re-admitted name for {muni}",
            describe("former", name, row=row), bare_name=name)

    tokens, uncovered, ambiguous, places = {}, {}, {}, {}
    risky, resolved, served_over_unserved = {}, {}, {}
    cue_required = {}
    for key, c in sorted(candidates.items()):
        slugs = sorted(c["covered"])
        bare_name = c["bare"]

        if len(slugs) > 1:
            decision = AMBIGUOUS_TOKEN_RESOLUTIONS.get(key)
            if not decision:
                ambiguous[key] = slugs
                places[key] = c["places"]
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

        # SERVED BEATS UNSERVED (S1, 2026-08-14). A token claimed by one covered area and one
        # or more uncovered ones goes to the covered area. Drop-on-ambiguity exists to stop a
        # false attach, and there is no false attach available here: the uncovered claimant
        # has no slice, so dropping the token protects nothing and costs the served family
        # everything. It is what keeps the City of Hamilton its own name against
        # Northumberland's Township of Hamilton — measured in E0b as the ONLY live token the
        # whole 41-area expansion would have broken.
        if slugs and c["uncovered"]:
            served_over_unserved[key] = {"to": slugs[0], "over": c["uncovered"]}

        # ── CUE-GATED RATHER THAN DROPPED (2026-08-17) ──────────────────────────────────
        # These used to be deleted outright, which threw away a real name to avoid a false
        # fire. But "I live in Maple" and "we tapped the maple trees" are trivially different,
        # and the mechanism that tells them apart already existed — S1 built PLACE_CUES for
        # the fuzzy path and the exact path simply never used it. So a risky bare name is now
        # KEPT as a token that only counts in a place position. A Maple family reaches York by
        # writing what they actually write, and nobody's maple syrup attaches a slice.
        if bare_name and " " not in key:
            if len(key) < MIN_BARE_ALIAS_CHARS and bare_name not in SHORT_MUNICIPALITY_NAMES:
                risky[key] = f"bare alias shorter than {MIN_BARE_ALIAS_CHARS} characters"
                continue
            if bare_name in RISKY_BARE_ALIASES:
                cue_required[key] = RISKY_BARE_ALIASES[bare_name]

        places[key] = c["places"]
        if slugs:
            tokens[key] = slugs[0]
        else:
            uncovered[key] = c["places"]

    unused = sorted(set(RISKY_BARE_ALIASES) - {n for n in RISKY_BARE_ALIASES
                                               if normalize(n) in risky or normalize(n) in cue_required})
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
            "Union across the whole history, so the attached set only ever grows. "
            "`tokens` attach a slice. `uncovered_tokens` and `excluded_ambiguous` attach "
            "nothing and instead raise a per-request SIGNAL in the message stream — never "
            "in the cached prefix (web/lib/locale.ts localeSignal)."
        ),
        "area_slugs": sc.area_slugs(),
        "tokens": tokens,
        # Ontario municipalities we RECOGNISE but do not serve. Value = the phrasings of the
        # place(s) claiming the token, for a clarifying question that names places.
        "uncovered_tokens": sorted(uncovered),
        "excluded_ambiguous": ambiguous,
        # token -> the phrasing(s) of the place(s) that claimed it, for a clarifying question
        # that names PLACES rather than asking which region someone is in (decision 7).
        # Covers every matchable token, ambiguous ones included.
        "places": places,
        # Shared thresholds for the fuzzy pass, in the artifact so the two implementations
        # (web/lib/locale.ts, scripts/locale_match.py) cannot drift apart on a number.
        "fuzzy": {
            "min_token_chars": FUZZY_MIN_TOKEN_CHARS,
            "propose": FUZZY_PROPOSE,
            "attach": FUZZY_ATTACH,
            "runner_up_gap": FUZZY_RUNNER_UP_GAP,
            "max_words": FUZZY_MAX_WORDS,
        },
        "resolved_ambiguous": resolved,
        "served_over_unserved": served_over_unserved,
        # Names the former-municipality rule drops and an explicit decision put back. Read this
        # next to notes/former_municipality_prune.md — together they are the whole story of what
        # the prune cost and what was bought back.
        "re_admitted": {normalize(n): {"to": m, "reason": r}
                        for n, (m, r) in RE_ADMITTED_NAMES.items()},
        "excluded_risky_bare": risky,
        "cue_required": cue_required,
        "_unused_risky_entries": unused,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if the committed artifact is stale (CI)")
    args = ap.parse_args()

    data = build()
    reach = check_reachability(data["tokens"], data["area_slugs"])
    text = json.dumps(data, indent=2, ensure_ascii=False, sort_keys=False) + "\n"

    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            sys.stderr.write(f"STALE: {OUT} differs from data/. Run scripts/regenerate_artifacts.sh\n")
            sys.exit(1)
        sys.stderr.write("locale_matcher.json in sync\n")
        return

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    for line in reach:
        sys.stderr.write(line + "\n")
    if data["_unused_risky_entries"]:
        sys.stderr.write(
            "  LOCALE MATCHER — RISKY_BARE_ALIASES entries that matched nothing (stale?): "
            + ", ".join(data["_unused_risky_entries"]) + "\n")
    sys.stderr.write(
        f"  LOCALE MATCHER — {len(data['tokens'])} tokens over {len(data['area_slugs'])} areas · "
        f"{len(data['uncovered_tokens'])} recognised-but-unserved · "
        f"{len(data['excluded_ambiguous'])} dropped as ambiguous "
        f"({', '.join(sorted(data['excluded_ambiguous'])[:6])}"
        f"{'…' if len(data['excluded_ambiguous']) > 6 else ''}) · "
        f"{len(data['resolved_ambiguous'])} ambiguous but RESOLVED by declaration"
        f"{' (' + ', '.join(sorted(data['resolved_ambiguous'])) + ')' if data['resolved_ambiguous'] else ''} · "
        f"{len(data['served_over_unserved'])} kept by served-beats-unserved · "
        f"{len(data['re_admitted'])} re-admitted by the relief valve"
        f"{' (' + ', '.join(sorted(data['re_admitted'])) + ')' if data['re_admitted'] else ''} · "
        f"{len(data['excluded_risky_bare'])} dropped as risky bare forms · "
        f"{len(data['cue_required'])} cue-gated (only count after 'in', 'near', 'we live in'…)\n")


if __name__ == "__main__":
    main()
