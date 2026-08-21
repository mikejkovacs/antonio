#!/usr/bin/env python3
"""
shard_classify.py — the CLASSIFICATION LAYER for the locale-sharded context
(`notes/retrieval_design.md` §4.1).

Every Layer 1 row has a DESTINATION SET: the artifacts it renders into. A destination
is either the shared **core** (behavior + federal/provincial data + all reasoning
tables, byte-identical for every user) or an **area slice** (the local tier for one
service area). Every row's set is non-empty; almost every row's set has exactly one
member. The ONE class that legitimately has several is a local resource serving
several covered areas — see the rule below. This module is the single source of that
decision, imported by:

  - `build_alpha_context.py`  — to emit `alpha_context_core.txt` + the slices
  - `validate_data.py`        — to enforce classification totality on every commit
  - `check_shard_reconstruction.py` — to prove core+slices == the compact artifact

WHY A SEPARATE MODULE. Sharding's recall risk is not "retrieval missed a row" — it
is "a row was mis-filed". That makes classification the load-bearing correctness
surface, so it lives in one place, is derived from the data (never hand-listed),
and is enforced by the validator rather than by reading the renderer.

THE RULES (mechanical):
  service area   READ from the crosswalk's own `service_area` column. It is NOT derived
                 from `upper_tier` — see WHY THE SERVICE AREA IS DATA below. The separated
                 cities Barrie and Orillia are not crosswalk rows at all and reach the data
                 only through programs.serves_municipalities, so they keep a hand map
                 (SEPARATED_CITY_SERVICE_AREA).
  program        jurisdiction=local_on -> the service area of serves_municipalities;
                 federal / provincial_on -> core.
  local resource jurisdiction=provincial_on -> {core}. local_on -> EVERY covered
                 service area its catchment serves: one area -> that one slice;
                 SEVERAL areas -> all of them, DUPLICATED. A local body is NEVER
                 promoted to core. (Changed 2026-08-11 — see below.)
  interaction    collect every `prog_` reference across ALL columns (description,
                 trigger, consequence and notes carry references the
                 programs_involved column does not). No local program referenced
                 -> core. All local references inside ONE area -> that slice.
                 Local references spanning >1 area -> a universal rule -> core
                 (validator requires it to be on UNIVERSAL_INTERACTION_ALLOWLIST).
  join           follows its program.
  crosswalk row  its own service area.
  requirements / evidence_types / diagnoses / fund_spend_catalog -> core
                 (shared vocabulary + provincial funds).

WHY A CROSS-AREA RESOURCE DUPLICATES INSTEAD OF BEING PROMOTED (2026-08-11; the
rationale is `notes/spec_ontario_expansion_prereqs.md` §3, and the interaction rule
above is deliberately NOT changed with it):

  The old rule promoted a local resource spanning >1 covered area into core, on a
  recall-safe argument that held at 6 areas and cost ~10 rows. It inverts at 47:
  Ontario's regional infrastructure — 9 DSO regions, 14 Ontario Health atHome
  branches, 21 CTCs, ~9 Passport agencies, ~72 legal clinics — spans several service
  areas BY CONSTRUCTION, so the province's whole regional tier would migrate into the
  block every user reads (projected core 278K–334K tokens against a ~300K trigger
  that reopens agentic retrieval).

  Duplicating into each served area's slice instead:
    - keeps recall identical or better — a family still sees every body that serves
      THEIR area, which is the set they could actually use;
    - strictly REDUCES what any one user reads. Under promotion a Thunder Bay family
      carried Toronto's DSO office; under duplication each body sits only in the
      slices of the areas it serves. Projected per-turn prefix at 47 areas: 260K
      duplicated vs 322K promoted;
    - keeps core FLAT in geography (~241K projected at 47 areas), so the only thing
      that grows core is federal/provincial depth — which is what the 300K trigger
      was written for;
    - obeys the cascade invariant: sharing still decreases outward.
  The cost lands in STORED artifact bytes, which nobody reads in full, and it is
  DECLARED — `check_shard_reconstruction.py` derives the expected duplication from
  this module and fails on any row that is in one artifact too many or too few.

  Interactions did NOT change. A cross-area interaction is a *rule*, not a body: it
  is province-wide in substance and must reach families in areas we have not
  onboarded, so it stays in core behind UNIVERSAL_INTERACTION_ALLOWLIST.

WHY THE SERVICE AREA IS DATA, NOT A DERIVATION (2026-08-12, session E0c):

  Until now a municipality's area was INFERRED — single-tier meant "its own area",
  otherwise "whatever its upper tier is". That is right for all six areas covered at
  the time and WRONG for 26 of Ontario's 47. Measured against the MMAH snapshot:

    - 153 single-tier municipalities whose Service System Manager is NOT themselves.
      Every municipality in the nine northern DSSABs is single-tier, so the inference
      would have created 153 one-municipality "areas" instead of 9 district slices.
    - 40 lower-tier municipalities whose upper tier is NOT the SSM. Middlesex County's
      towns are served by the City of London; Essex by Windsor, Elgin by St. Thomas,
      Perth by Stratford, Frontenac by Kingston, SD&G by Cornwall, Brant by Brantford,
      Haliburton by Kawartha Lakes, Prince Edward by Lennox & Addington, Haldimand by
      Norfolk.

  193 municipalities in total. Wave 1 hits it immediately through London/Middlesex.
  Nothing about the inference could have been patched into correctness: who serves whom
  is a fact about Ontario's service system, not a fact about its municipal tiers, and
  the two are only accidentally aligned. So it is now a column, seeded from the MMAH
  snapshot and checked against it on every commit by `validate_data.py`.

Areas are keyed by SLUG (hamilton, toronto, peel, halton, york, simcoe) — the same
token used in `alpha_context_slice_<slug>.txt` and, from Session 3, by the locale
matcher. CORE is the sentinel string "core".
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

CORE = "core"

AREA_PREFIXES = ("Regional Municipality of ", "Region of ", "County of ",
                 "District Municipality of ", "United Counties of ", "City of ", "Town of ")

# Separated cities: single-tier municipally, but the County of Simcoe remains their
# Service System Manager (it delivers their social services), so they belong to the
# Simcoe SERVICE area.
#
# ⚠ UPDATED 2026-08-20 (session R1). This comment used to read "They are not rows in
# geography_crosswalk — they reach the data only through programs.serves_municipalities."
# That stopped being true when R1 flipped their `covered` flags: Barrie and Orillia now
# carry full crosswalk rows with their own regional bodies, like every other municipality
# in the area. The map stays because the RELATIONSHIP is still not derivable from a row —
# nothing in the columns distinguishes "single-tier municipality that is its own service
# area" (the City of London) from "single-tier municipality whose service area is somebody
# else" (Barrie). That distinction is a curated fact, in the same spirit as
# AMBIGUOUS_TOKEN_RESOLUTIONS, and area_groups() uses it to keep `municipalities` and
# `separated` disjoint so a separated city is named once, not twice.
SEPARATED_CITY_SERVICE_AREA = {
    "Barrie": "County of Simcoe",
    "Orillia": "County of Simcoe",
}

# Interaction rules whose local references span MORE than one service area. Such a rule
# is province-wide by nature and renders into core. The validator FAILS on any multi-area
# rule that is not listed here — so a new cross-area edge (which would otherwise be a
# silent recall leak between slices) has to be looked at by a human.
UNIVERSAL_INTERACTION_ALLOWLIST = {
    # AODA support-person entitlement: every Ontario transit provider must carry a
    # support person free. Names one transit program per area; the rule itself is
    # province-wide and must reach families in areas we have not onboarded.
    "int_aoda_support_person_transit_universal",
}

# Interactions that classify to a single area by the mechanical rule but are in
# substance province-wide, so they are PROMOTED to core. Recall-conservative by
# construction (core is seen by everyone); each entry needs a reason.
INTERACTION_CORE_OVERRIDES = {
    # GO/Metrolinx support-person designation obtained by showing an existing disability
    # credential. The rule is province-wide (Access 2 / CNIB are the main paths); it
    # touches exactly one local program only because the TTC card is named as an example.
    # Filing it in the Toronto slice would hide a province-wide multi-hop from everyone else.
    "int_go_support_person_via_credential": "province-wide GO/Metrolinx rule; TTC card is one example credential",
}

_PROG_REF = re.compile(r"\bprog_[a-z0-9_]+")


# ─────────────────────────── data access ───────────────────────────

def load(name: str) -> list:
    """Read data/<name>.csv as a list of dict rows.

    For `geography_crosswalk` this returns the COVERED rows only — the municipalities we
    actually hold a local tier for. See crosswalk() for why, and spine() for the rest."""
    rows = load_raw(name)
    return [r for r in rows if r.get("covered") != "false"] if name == "geography_crosswalk" else rows


def load_raw(name: str) -> list:
    """Read data/<name>.csv verbatim — no covered filter."""
    with (DATA / f"{name}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def crosswalk(covered_only: bool = True) -> list:
    """The geography crosswalk. `covered_only` (the default) is the LOCAL TIER: the
    municipalities that have a slice, local programs and a filled-in set of regional bodies.

    THE SPINE IS NOT THE LOCAL TIER (session S1, 2026-08-14). Since S1 the crosswalk carries
    a row for every one of Ontario's 414 municipalities, most of them flagged
    `covered=false`. Those rows exist for ONE job — recognising a place name the family
    writes, so the system can say plainly that it has no local specifics for Kenora instead
    of behaving as though no location was mentioned at all. They carry no service area, no
    regional bodies and no local rows, and they must never render into a served artifact:
    380 municipalities of empty columns in the block every user reads would cost real tokens
    to say nothing.

    So everything that RENDERS or CLASSIFIES reads the covered rows, and only the locale
    matcher reads the whole spine. That is why the default is True and why load() applies the
    same filter — a new consumer gets the safe answer without having to know this rule."""
    return [r for r in load_raw("geography_crosswalk")
            if not covered_only or r.get("covered") != "false"]


def spine() -> list:
    """Every Ontario municipality, covered or not — the place-name layer (Job 1)."""
    return load_raw("geography_crosswalk")


def short_name(full: str) -> str:
    """'Regional Municipality of York' -> 'York'; 'Hamilton' -> 'Hamilton'."""
    for pre in AREA_PREFIXES:
        if full.startswith(pre):
            return full[len(pre):].strip()
    return full.strip()


def slug_of(full_or_short: str) -> str:
    """Area slug used in filenames and as the classification key."""
    return re.sub(r"[^a-z0-9]+", "_", short_name(full_or_short).lower()).strip("_")


def area_groups() -> list:
    """The onboarded local areas, DERIVED from geography_crosswalk — the SINGLE source for
    every area enumeration in the served context, so the lists can't drift behind the data
    (the York-omission / Simcoe-sync class of bug). Returns ordered dicts:
      {'slug': 'peel', 'short': 'Peel', 'full': 'Region of Peel',
       'kind': 'single'|'lower', 'municipalities': [...]}
    single-municipality areas first (file order), then multi-municipality areas (file order),
    each carrying its municipalities in file order, plus any separated cities that group into
    it for service delivery ('separated' — Barrie/Orillia under Simcoe).

    Grouping is by the `service_area` COLUMN, so an area whose members are not all the same
    municipal tier holds together: the City of London serves itself (single-tier) AND
    Middlesex County's lower-tier towns, and they are one slice because they are one service
    system. `kind` is then a fact about the AREA rather than about any one row — 'single' only
    when the area is exactly one single-tier municipality that manages itself, which is what
    the renderer's "delivers both tiers itself" lead-in actually asserts."""
    order, members = [], {}
    for r in load("geography_crosswalk"):
        full = r["service_area"]
        if full not in members:
            order.append(full)
            members[full] = []
        members[full].append(r)

    singles, regions = [], []
    for full in order:
        rows = members[full]
        alone = (len(rows) == 1 and rows[0]["municipality_type"] == "single_tier"
                 and rows[0]["municipality"] == full)
        # ssm_city: the Service System Manager IS one of the area's own municipalities — a
        # single-tier CITY that manages itself AND is the SSM for a neighbouring county's
        # lower-tier municipalities. London/Middlesex is the first (W1); Windsor/Essex is the
        # second (W2). The area is genuinely multi-municipality, so `kind` stays 'lower' and
        # every consumer that means "more than one municipality" keeps working — but the
        # derived two-tier lead-in's BRIDGE sentence is false here: Adelaide-Metcalfe is in
        # Middlesex County, not "part of the City of London", and telling a Strathroy family
        # otherwise is wrong in the way that makes them stop reading.
        #
        # The single_tier test is what keeps the City of Waterloo out of it: short_name of
        # 'Regional Municipality of Waterloo' is also 'Waterloo', but that municipality is
        # lower_tier, so it is a member of the region, not the manager of it.
        ssm_city = (not alone and len(rows) > 1
                    and any(r["municipality"] == short_name(full)
                            and r["municipality_type"] == "single_tier" for r in rows))
        (singles if alone else regions).append({
            "slug": slug_of(full), "short": short_name(full), "full": full,
            "kind": "single" if alone else "lower",
            "ssm_city": ssm_city,
            "municipalities": [] if alone else [r["municipality"] for r in rows]})
    groups = singles + regions
    for g in groups:
        g["separated"] = [city for city, area in SEPARATED_CITY_SERVICE_AREA.items()
                          if slug_of(area) == g["slug"]]
        # Keep the two lists DISJOINT. Before R1 a separated city had no crosswalk row, so
        # `municipalities` (read from the rows) and `separated` (read from the map) could not
        # overlap. Barrie and Orillia now have rows, and without this every rendering that
        # concatenates the two would name them twice — the slice header, the coverage index
        # tail and the two-tier lead-in all do exactly that.
        sep = set(g["separated"])
        g["municipalities"] = [m for m in g["municipalities"] if m not in sep]
    return groups


def area_slugs() -> list:
    """Canonical slice order — the order slices are emitted and concatenated."""
    return [g["slug"] for g in area_groups()]


# ─────────────────────────── geography ───────────────────────────

def municipality_area_map() -> dict:
    """municipality name -> area slug, for every municipality the local tier covers.
    Read from geography_crosswalk's `service_area` column plus the separated-city grouping —
    NOT inferred from the municipal tier (see the module docstring: the inference misfiles
    193 of Ontario's 444 municipalities)."""
    m = {}
    for r in load("geography_crosswalk"):
        m[r["municipality"]] = slug_of(r["service_area"])
    for city, area in SEPARATED_CITY_SERVICE_AREA.items():
        m.setdefault(city, slug_of(area))
    return m


def service_area_of(municipality: str, _map=None) -> str:
    """The service-area slug for a municipality, or None if it is not in the local tier
    (an un-onboarded municipality — e.g. Niagara appearing in a regional org's catchment)."""
    m = _map if _map is not None else municipality_area_map()
    return m.get((municipality or "").strip())


def areas_of_serves(serves_municipalities: str, _map=None) -> set:
    """The set of COVERED service areas a pipe-separated serves_municipalities spans.
    Municipalities outside the local tier are ignored — they carry no slice."""
    m = _map if _map is not None else municipality_area_map()
    out = set()
    for name in (serves_municipalities or "").split("|"):
        a = service_area_of(name, m)
        if a:
            out.add(a)
    return out


# ─────────────────────────── classifiers ───────────────────────────

def classify_program(row: dict, _map=None) -> str:
    """CORE for federal/provincial; the area slug for a local_on program.
    Returns None if a local program's serves_municipalities resolves to no covered
    area or to more than one (both are classification FAILURES — the validator reports)."""
    if row.get("jurisdiction") != "local_on":
        return CORE
    areas = areas_of_serves(row.get("serves_municipalities", ""), _map)
    return next(iter(areas)) if len(areas) == 1 else None


def classify_resource(row: dict, _map=None) -> set:
    """The SET of artifacts this local_resources row renders into.

    {CORE} for province-wide orgs. For a local_on org, the set of COVERED service areas
    its catchment spans — one area is one slice, several areas are several slices and the
    row is DUPLICATED into each. A local body is never promoted to core (see the module
    docstring for why: promotion is what floods core as Ontario coverage grows).

    An EMPTY set means the row reaches no covered area at all — a classification failure
    the validator reports."""
    if row.get("jurisdiction") == "provincial_on":
        return {CORE}
    return areas_of_serves(row.get("serves_municipalities", ""), _map)


def program_area_index(programs=None, _map=None) -> dict:
    """program_id -> area slug, for LOCAL programs only."""
    programs = programs if programs is not None else load("programs")
    m = _map if _map is not None else municipality_area_map()
    return {r["program_id"]: classify_program(r, m)
            for r in programs if r.get("jurisdiction") == "local_on"}


def interaction_areas(row: dict, local_areas: dict) -> set:
    """The covered service areas an interaction touches, from every `prog_` reference in
    ANY column — programs_involved is not the only place references appear (description,
    trigger, consequence and notes all carry them)."""
    refs = set()
    for v in row.values():
        if v:
            refs.update(_PROG_REF.findall(v))
    return {local_areas[p] for p in refs if p in local_areas and local_areas[p]}


def classify_interaction(row: dict, local_areas: dict) -> str:
    """CORE when the rule touches no local program, spans >1 area (universal rule), or is
    explicitly promoted; otherwise the single area it belongs to."""
    if row.get("interaction_id") in INTERACTION_CORE_OVERRIDES:
        return CORE
    areas = interaction_areas(row, local_areas)
    if len(areas) == 1:
        return next(iter(areas))
    return CORE


def classify_join(row: dict, program_areas: dict) -> str:
    """A join follows its program."""
    return program_areas.get(row["program_id"], CORE)


def classify_crosswalk(row: dict, _map=None) -> str:
    """A crosswalk row belongs to its own service area."""
    return service_area_of(row["municipality"], _map)


# ─────────────────────────── whole-dataset view ───────────────────────────

def _one(dest) -> set:
    """Normalize a single-destination classifier's answer to a destination SET, so
    classify_all() has ONE shape for every table: an empty set is the uniform signal for
    'this row reaches nothing' (was None), and a caller never has to know which tables can
    duplicate. The single-destination invariant for these tables is still enforced by the
    classifiers themselves — they return None rather than a multi-member set."""
    return set() if dest is None else {dest}


def classify_all() -> dict:
    """Classify every shardable table once. Returns
    {table: [(row, destination_set), ...]} plus derived indexes under '_'.

    A destination set holds CORE and/or area slugs. EMPTY = UNCLASSIFIABLE (a validator
    failure). More than one member is legitimate ONLY for local_resources, where a body
    serving several covered areas renders into each of their slices."""
    m = municipality_area_map()
    programs = load("programs")
    prog_areas = program_area_index(programs, m)
    full_prog_areas = {r["program_id"]: classify_program(r, m) for r in programs}

    resources = load("local_resources")
    interactions = load("program_interactions")
    joins = load("program_requirement_evidence")
    geo = load("geography_crosswalk")

    return {
        "programs": [(r, _one(classify_program(r, m))) for r in programs],
        "local_resources": [(r, classify_resource(r, m)) for r in resources],
        "program_interactions": [(r, _one(classify_interaction(r, prog_areas))) for r in interactions],
        "program_requirement_evidence": [(r, _one(classify_join(r, full_prog_areas))) for r in joins],
        "geography_crosswalk": [(r, _one(classify_crosswalk(r, m))) for r in geo],
        "_": {
            "municipality_area_map": m,
            "local_program_areas": prog_areas,
            "interaction_area_sets": {r["interaction_id"]: interaction_areas(r, prog_areas)
                                      for r in interactions},
            # resource_id -> declared destination set. This IS the expected-duplication
            # manifest check_shard_reconstruction.py verifies the artifacts against.
            "resource_destinations": {r["resource_id"]: classify_resource(r, m) for r in resources},
        },
    }
