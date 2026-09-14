#!/usr/bin/env python3
"""
validate_data.py — structural + referential integrity check for the Layer 1 data CSVs.

Guards the class of bug that silently corrupts the dataset:
  - ragged rows (e.g. unquoted commas in a notes field → wrong column count),
  - duplicate primary keys,
  - dangling foreign keys (a join/interaction/local_resource pointing at a program that doesn't exist),
  - is_mandatory inconsistency within a (program, requirement) pair,
  - off-enum values in the well-defined enum columns.

Usage:
    python3 scripts/validate_data.py          # validate, print report
    python3 scripts/validate_data.py --quiet   # only print on failure

Exit code 0 = clean, 1 = at least one error. Wire into CI / a pre-commit hook to keep the data honest.

Deliberately NOT validated (known, intentional divergences from schema.md's stated enums):
    programs.means_tested_on, evidence_types.produced_by — the populated data uses a looser vocabulary
    than the schema doc; checking them strictly would produce false failures.
"""
import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# --- enum vocabularies (from schema.md; only the well-defined, data-clean ones) ---
CONFIDENCE = {"high", "medium", "low"}
DIAGNOSIS_CATS = {
    "autism", "intellectual_disability", "developmental_disability",
    "physical_disability", "mental_health", "sensory", "any",
}
CATEGORY = {
    "identification", "demographics", "financial", "proof_of_disability",
    "functional_assessment", "professional_certification", "legal_authority",
    "application_action", "consent", "historical_documentation",
}

errors = []   # blocking
warnings = []  # informational


def err(msg):
    errors.append(msg)


def load(name):
    """Return (header, list-of-raw-rows, list-of-dict-rows). Flags ragged rows as errors."""
    path = DATA / f"{name}.csv"
    raw = list(csv.reader(path.open(encoding="utf-8")))
    header, body = raw[0], raw[1:]
    n = len(header)
    for i, row in enumerate(body, start=2):  # line 2 = first data row
        if len(row) != n:
            err(f"{name}.csv line {i}: {len(row)} columns, expected {n} "
                f"(id={row[0] if row else '?'!r}) — likely an unquoted comma")
    dicts = [dict(zip(header, r)) for r in body if len(r) == n]
    return header, body, dicts


def unique(name, rows, key):
    seen = set()
    for r in rows:
        v = r[key]
        if v in seen:
            err(f"{name}.csv: duplicate {key}={v!r}")
        seen.add(v)
    return seen


def check_fk(name, rows, col, valid, *, pipe=False, allow_empty=True, label=None):
    for r in rows:
        raw = (r.get(col) or "").strip()
        if not raw:
            if not allow_empty:
                err(f"{name}.csv: empty {col} for id {next(iter(r.values()))!r}")
            continue
        vals = raw.split("|") if pipe else [raw]
        for v in vals:
            v = v.strip()
            if v and v not in valid:
                err(f"{name}.csv: {col}={v!r} has no matching {label or col} row")


def check_enum(name, rows, col, allowed, *, pipe=False):
    for r in rows:
        raw = (r.get(col) or "").strip()
        if not raw:
            continue
        vals = raw.split("|") if pipe else [raw]
        for v in vals:
            v = v.strip()
            if v and v not in allowed:
                err(f"{name}.csv: {col}={v!r} not in allowed set {sorted(allowed)}")


# ── sharding guards (notes/retrieval_design.md §4.1) ─────────────────────────
# Sharding's failure mode is NOT "retrieval missed a row" — it is "a row was mis-filed", which
# looks like working code. So classification is enforced here, on every commit, rather than
# trusted: every shardable row must reach AT LEAST ONE destination, and every destination it
# reaches must be a real one. Only one class may reach several — a local resource serving
# several covered areas, which renders into each of their slices (shard_classify's docstring
# has the rule and why). The one INTERACTION class that spans areas is a province-wide rule and
# must be named on shard_classify.UNIVERSAL_INTERACTION_ALLOWLIST — so a NEW cross-area edge,
# which would otherwise be a silent recall leak between slices, stops the build for a human look.
#
# SIZE BUDGETS ARE ABSOLUTE REAL TOKENS, NOT RATIOS (converted 2026-08-11).
# The old warns were shares of the compact artifact — core >70%, slice >8% — and they go blind
# exactly when they are needed. Ratios measure SHARDING EFFECTIVENESS, and adding areas pushes
# both DOWN by enlarging the denominator: at 47 areas compact ≈ 1.18M tokens, so an 8% slice
# warn sits at ~94K and a slice could sail past its 50K architecture trigger without a word
# (`notes/spec_ontario_expansion_prereqs.md` §4, R3). What the architecture actually cares about
# is absolute: core past ~300K reopens agentic index+fetch retrieval, and a slice past ~50K
# reopens per-query retrieval within an area (retrieval_design.md §8). So the budgets are those
# triggers, with a warn band below each.
#
# "Real tokens" is load-bearing: chars/4 understates these artifacts ~54%. The numbers below
# come from build_alpha_context.real_tokens (measured chars→token factors; see its calibration
# table, which reproduces the production Neon cache-write rows to within ~5 tokens). Run
# `scripts/measure_context_tokens.py` for the exact API count when a number has to be exact.
SIZE_FAIL_CORE_TOKENS = 300_000   # reopens agentic retrieval — the decision sharding won
SIZE_WARN_CORE_TOKENS = 280_000

# ── SLICE BUDGET RAISED 2026-08-17 (session W0), on the first MEASUREMENT of a completed area ──
#
# The old 45K/50K band was set in E0 (2026-08-11) when the deepest slice was 29,193 tokens and
# no area had yet been built to the six-test bar. It was a projection from areas that were
# INCOMPLETE, and it was reasonable on what was then known.
#
# W0 measured the real thing. Halton — the best-studied area in the province, swept three times
# and then retro'd to the bar — went from 25 rows / 19,127 tokens to 83 rows / ~54,100. That is
# **2.8x the tokens for 3.3x the rows**, and it is not prose bloat: per-row cost FELL from 765
# to 652 tokens, because the new rows were written leaner than the old ones. A completed area
# is simply about three times an incomplete one, and the old ceiling made a completed area
# impossible to ship.
#
# Halton is also the FRIENDLIEST case: four municipalities. Niagara has twelve and Durham eight,
# and E0c measured that the recreation/tax/snow layer diverges WITHIN a region in ways no
# regional page states — so per-municipality rows scale with municipality count. A ceiling set
# at Halton's own number would stop W1 on its first two-tier area.
#
# NEW BUDGETS: warn 60K / fail 80K.
#   - 60K warn ≈ Halton complete plus modest headroom, so a finished area does not sit permanently
#     amber and teach everyone to ignore the warning.
#   - 80K fail ≈ room for a twelve-municipality area at Halton's measured per-municipality depth,
#     which is what W1 actually has to fit.
#
# ⚠ THIS IS A REASONED RAISE, NOT A MEASURED-SAFE ONE. What the budget ultimately protects is
# not cost (slices are cached; the marginal read is ~$0.01/turn) but whether the model can still
# USE a slice this size — and that is answered by the golden gate, not by arithmetic. W0's gate
# is the first test of a 54K slice. If recall or proactivity degrades there, the number comes
# back down and the honest conclusion is that per-query retrieval inside a slice is due.
#
# ── RAISED AGAIN 2026-08-20 (session R1). READ THIS BEFORE TREATING IT AS DRIFT. ───────────
#
# The 60K/80K band above did exactly what its own warning said it might: it became the binding
# constraint on real verified work. W0 Part 2's four-area build verified ~418 rows and could
# only ship ~225 of them; the remaining ~193 were shelved as tier-2
# (notes/w0p2_pool/*/tier2_shelf.md) purely to stay under this number. Nothing about those rows
# was in doubt — they are shelved for BUDGET, not for evidence.
#
# So the number had to be either defended or moved, and R1 measured it (full write-up:
# notes/r1_retrieval_decision_brief.md). Three things came out:
#   1. The only alternative — per-query retrieval inside a slice — buys 33-41% of a slice
#      (measured: an index-only rendering is 0.59-0.67x the full one, because the deferrable
#      mass is operational DEPTH and the index has to stay in context or proactivity dies),
#      and it costs MORE per turn, because the second model pass re-reads the cached core and
#      that read is larger than everything the split removed.
#   2. Cost is not what binds. The worst prefix this batch can produce is ~353K, which is
#      +16% per turn for the four affected areas and zero for everyone else — sharding already
#      made cost flat in coverage.
#   3. The size question has a direct test that R1 has to run anyway. The golden suite's
#      full-context arm serves alpha_context_compact.txt at 576,019 real tokens as GROUND-TRUTH
#      RECALL — a context 63% larger than the worst prefix here, carrying five other areas'
#      local rows as distractors on top.
#
# NEW BUDGETS: slice warn 90K / fail 120K; prefix warn 360K / fail 400K (below).
#   - 120K fail ≈ the deepest projected slice (~117K simcoe) plus nothing, deliberately: it is
#     a ceiling on THIS batch, not an allowance for the next one.
#   - 400K prefix fail ≈ ~47K above the worst projected prefix — one more depth pass of
#     headroom — and 69% of the arm the gate validates.
#
# ⚠ THIS RAISE IS THE DECLARED CHANGE THAT RIDES R1's GATE (R1 block step 4: "when the diff IS
# green, retiring/raising them is its own declared change, shipped in the same arm"). It is NOT
# validated yet. The gate's treatment arm serves the raised build; if recall or proactivity
# degrades against either the control (303K) or the full arm (576K), these numbers come back
# down and per-query retrieval inside a slice is due — with a measured number behind it instead
# of an assumption, which is the one thing the 2026-08-17 raise could not offer.
#
# ── RAISED AGAIN 2026-09-14 (session W1). ─────────────────────────────────────────────────
#
# The 120K line did what its own comment said it would: it was a ceiling on R1's batch, and the
# next batch had to re-justify it. W1 authored 769 verified rows into five areas and four slices
# landed past it — niagara 141,147 · london 135,316 · waterloo 123,612 · durham 120,648. The
# overrun is row COUNT from composite finder blocks splitting into several real rows, not depth
# (665–778 real tokens/row against a 720 projection). A 52-row spine-first hold-back was built
# (scripts/w1_trim_proposal.py) and NOT applied: the owner chose to ship every verified row.
#
# What justified moving the number rather than the rows, in order:
#   1. The PREFIX line is the one that describes a real turn, and every W1 area fits under it:
#      core 240,555 + niagara = 381,702, the worst; all four W1 areas sit in the 360K warn band.
#      The 400K fail line is untouched.
#   2. Cost is ~2 cents per warm turn for families in those four areas (≈$0.112 vs $0.091 at
#      the pre-W1 deepest served prefix) and zero for everyone else.
#   3. Retrieval does not rescue this — R1 measured it twice as costing MORE, and more rows do
#      not change that arithmetic (the saving and the second-pass cost grow together).
#   4. The gate that runs anyway answers the only open question: does 375K degrade recall or
#      proactivity. If it does, these numbers come back down and the trim proposal is applied
#      WITH a measured reason. The full arm the gate validates against is still larger.
#
# 145K fail ≈ the deepest slice this batch produced plus one small depth pass; same rule as
# before — a ceiling on THIS batch, re-justified by the next one. 120K warn = the old fail line,
# so the next wave hears about it before it is binding. Prefix warn/fail unchanged (360K/400K):
# niagara has ~18K of prefix headroom left, and THAT is the number the next depth pass must
# watch — the day core + deepest slice cannot fit under 400K is when per-query retrieval on the
# requirements/evidence/joins block (retrieval_design.md §11.4) is due, not before.
#
# ── 145K → 155K, same day (owner decision 2026-09-14, second): the renderer's 400-char cap on
# local summaries was cutting 293 W1 rows mid-sentence (notes/w1_decision_local_summary_cap.md).
# Lifting it puts ~41K verified tokens back into the slices (and ~1.7K into core, which carried
# eight cut rows of its own). Measured EXACT after the lift (count_tokens, and 382,554 on the
# wire): london 142,041, served prefix 382,529 — 17.5K under 400K. (This comment first carried
# 154,447 / 396,694: the old single-factor estimate, which erred 7.5% high; the estimator now
# reads per-artifact factors from scripts/fixtures/token_calibration.json.) That 17.5K is the
# number every future depth pass on london must clear first — roughly one small pass. After
# that, the trim proposal or per-query retrieval on the requirements/evidence block stops being
# theoretical.
SIZE_FAIL_SLICE_TOKENS = 155_000  # reopens per-query retrieval inside an area
SIZE_WARN_SLICE_TOKENS = 120_000

# ── THE CHECK THAT WAS MISSING: what a real turn actually costs ────────────────────────────
# Core and slice had independent budgets and NOTHING checked their sum — but no family is ever
# served a core or a slice. They are served core + slice, and that sum is the only number that
# describes a real turn, both for cost and for how much the model must reason over at once.
# Measured today: 233,052 + 54,091 = 287,143, against warm prefixes of 245K-264K that E0 and S1
# both measured working. This guard couples the two budgets so that core growth and slice growth
# cannot each stay "in budget" while together putting a family past what the system can serve.
#
# Raised 2026-08-20 (session R1) with the slice band above and for the same declared reason —
# see the block on SIZE_FAIL_SLICE_TOKENS. This is the number that matters most of the two,
# because it is the only one that describes a real turn.
SIZE_FAIL_PREFIX_TOKENS = 400_000
SIZE_WARN_PREFIX_TOKENS = 360_000


GEO_AUTHORITY = ROOT / "scripts" / "fixtures" / "projected_ontario_crosswalk.csv"

# ── SPINE EXEMPTIONS: places a person can live that are NOT MMAH municipalities ─────────────
# The authority check below refuses any crosswalk row whose name is not one of Ontario's 444
# municipalities, and that refusal is what stops a wave inventing a town. But the spine has to
# mean "places a person can live", and a First Nation is a place a person lives that the
# province's municipal list does not contain — by design, not by omission. Three of them sit
# inside the London service area and EACH ADMINISTERS ONTARIO WORKS FOR ITS OWN RESIDENTS. With
# no spine row, a family living on one is routed to the City of London's office, which is
# simply the wrong door (notes/w1_decision_first_nations_spine.md; owner decision 2026-09-14).
#
# So a row with municipality_type="first_nation" is admitted ONLY if its name is declared here
# with a reason, and it is held to everything else a covered row is held to: a real
# service_area, the regional-body columns, and — through X3 — a cmsm-tagged local row that
# actually serves it, so "who runs Ontario Works here" points at the Nation's own office and
# never at the municipal one. Ontario has 133 First Nations; Six Nations of the Grand River sits
# beside two areas already served. Add an entry per Nation as a wave verifies its own OW office;
# never add one because a name appears in a catchment. A separate spine table joined at match
# time is the right long-term shape (option 2 in the decision note) — not inside a wave.
SPINE_EXEMPTIONS = {
    "Chippewas of the Thames First Nation":
        "administers Ontario Works through its own OW Department at Muncey (loc_cottfn_ontario_works)",
    "Munsee-Delaware Nation":
        "administers Ontario Works through its own office, with a Transitional Support Fund in place "
        "of municipal discretionary benefits (loc_munsee_delaware_ow)",
    "Oneida Nation of the Thames":
        "administers Ontario Works through Community and Social Services and runs a parallel Home "
        "and Community Care programme (loc_oneida_social_services, loc_oneida_home_community_care)",
}


def check_geography_against_authority(geo):
    """Every municipality we carry must be spelled as the province spells it, and must sit in
    the service area the province puts it in.

    WHY THIS IS MECHANICAL AND NOT A RUNBOOK SENTENCE. Onboarding an area reads two different
    sources, and they disagree. The MCCSS service-system-manager page is authoritative for WHO
    SERVES WHOM, but its own municipality lists are stale in 13 of the 47 entries — it still
    names Haileybury, New Liskeard and Dymond (amalgamated into Temiskaming Shores in 2004),
    Michipicoten (Wawa), North Himsworth (Callander) and Toronto's five pre-1998 boroughs — and
    carries typos ("Smith Falls", "Fort Francis", "North Algona-Wilbeforce", "Township Essa").
    A wave that copies a name off that page ships a municipality that does not exist, and
    NOTHING ELSE CATCHES IT: the row validates, the slice renders, and the only symptom is that
    a family writing their real town name never reaches their own local tier.

    So the authoritative names live in a committed snapshot of MMAH's `municipalities` dataset
    (all 444, with tier and service system manager), and this refuses anything that is not in
    it. `scripts/build_projected_ontario_names.py --refresh` re-fetches it — do that when a
    real amalgamation lands, which is roughly annual.

    It also checks the ASSIGNMENT, which is the second half of the same guarantee: the area a
    row classifies into must be the area the province says serves it. That catches the class
    `shard_classify.service_area_of()` gets wrong province-wide — a lower-tier municipality
    whose upper tier is not its service system manager (Middlesex is served by the City of
    London), and a single-tier municipality whose manager is not itself (every municipality in
    the nine northern DSSABs)."""
    if not GEO_AUTHORITY.exists():
        warnings.append(f"{GEO_AUTHORITY.relative_to(ROOT)} is missing — municipality names and "
                        f"service-area assignments are UNCHECKED. Rebuild with "
                        f"python3 scripts/build_projected_ontario_names.py")
        return

    def fold(s):
        s = unicodedata.normalize("NFKD", s)
        s = "".join(c for c in s if not unicodedata.combining(c))
        s = s.replace("’", "'").replace("&", "and")
        s = re.sub(r"[‐-―\-/]+", " ", s)
        return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", "", s.lower())).strip()

    authority = defaultdict(list)
    with GEO_AUTHORITY.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["municipal_status"] == "Upper Tier":
                continue     # a container, not a place anybody lives in
            authority[fold(r["municipality"])].append(r)

    # COMPLETENESS. Since session S1 the crosswalk is a province-wide spine, so the check runs
    # both ways: no municipality we carry may be absent from the snapshot (below), and no
    # municipality in the snapshot may be absent from the crosswalk (here). A missing spine row
    # is silent in exactly the way the spine exists to prevent — the family writes their real
    # town name and the system behaves as though they said nothing.
    ours = {(fold(r["municipality"]), r.get("municipality_type", "")) for r in geo}
    absent = sorted(a["municipality"] for names in authority.values() for a in names
                    if (fold(a["municipality"]),
                        {"Single Tier": "single_tier", "Lower Tier": "lower_tier"}[a["municipal_status"]])
                    not in ours)
    if absent:
        err(f"geography_crosswalk: {len(absent)} Ontario municipalities are missing from the "
            f"spine ({', '.join(absent[:6])}{'…' if len(absent) > 6 else ''}). A family in one of "
            f"them writes their own town name and the matcher sees nothing. Rebuild: "
            f"python3 scripts/build_municipality_spine.py")

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import shard_classify

    carried = {r["municipality"] for r in geo if r.get("municipality_type") == "first_nation"}
    for name in sorted(set(SPINE_EXEMPTIONS) - carried):
        err(f"geography_crosswalk: {name!r} is declared in SPINE_EXEMPTIONS but has no "
            f"first_nation row. A declaration without a row is a routing promise nobody keeps.")

    muni_map = shard_classify.municipality_area_map()
    for row in geo:
        name = row["municipality"]
        if row.get("municipality_type") == "first_nation":
            # Admitted by declaration, never by lookup — see SPINE_EXEMPTIONS.
            if name not in SPINE_EXEMPTIONS:
                err(f"geography_crosswalk: {name!r} is municipality_type=first_nation but is not "
                    f"declared in SPINE_EXEMPTIONS. A First Nation joins the spine only with a "
                    f"stated reason (its own social-assistance office, verified), so that the "
                    f"exemption cannot become a back door for un-checked place names.")
                continue
            if row.get("covered") == "false" or not row.get("service_area"):
                err(f"geography_crosswalk: {name!r} is an exempted First Nation and must be "
                    f"covered=true with a service_area — the only reason to carry it is to "
                    f"route its residents to the right office inside a served slice.")
                continue
            if not (row.get("cmsm") or "").strip():
                err(f"geography_crosswalk: {name!r} has no `cmsm`. The whole point of the row is "
                    f"that social assistance here is NOT the municipal service manager's — name "
                    f"the Nation's own office.")
            if row.get("designation") or row.get("upper_tier"):
                err(f"geography_crosswalk: {name!r} carries a designation or upper_tier. A First "
                    f"Nation has neither; the matcher would build a form like 'First Nation of "
                    f"…' and the lead-in would call it part of a county.")
            continue
        candidates = authority.get(fold(name))
        if not candidates:
            err(f"geography_crosswalk: {name!r} is not a municipality in "
                f"{GEO_AUTHORITY.name}. Ontario has 444 and this is not one of them — check the "
                f"spelling against MMAH, NOT against the MCCSS service-system-manager page, "
                f"whose municipality lists are stale. If a real restructuring happened, refresh "
                f"the snapshot: python3 scripts/build_projected_ontario_names.py --refresh")
            continue
        if not any(c["municipality"] == name for c in candidates):
            err(f"geography_crosswalk: {name!r} is spelled {candidates[0]['municipality']!r} by "
                f"the province. Use the official spelling — the locale matcher builds its tokens "
                f"from this string, so a variant costs the town its own name.")
        covered = row.get("covered") != "false"
        if not covered:
            # A SPINE row: a name the matcher must recognise, nothing more. It deliberately
            # carries no service area and no regional bodies — that is Job 2, done at
            # onboarding. Its name, designation and tier are still held to the snapshot below.
            if row.get("service_area"):
                err(f"geography_crosswalk: {name!r} is covered=false but carries a "
                    f"service_area. An uncovered municipality has no slice to route into; "
                    f"either flip `covered` to true and onboard the area properly, or clear "
                    f"the column.")
            _check_designation(row, name, candidates, None)
            continue
        if not row.get("service_area"):
            err(f"geography_crosswalk: {name!r} has no `service_area`. It is a column, not a "
                f"derivation — write the Service System Manager the province assigns "
                f"({candidates[0]['service_system_manager']!r}); see scripts/shard_classify.py.")
            continue
        ours = shard_classify.service_area_of(name, muni_map)
        theirs = {c["area_slug"] for c in candidates}
        if ours and ours not in theirs:
            official = candidates[0]["service_system_manager"]
            err(f"geography_crosswalk: {name!r} classifies into the {ours!r} slice, but its "
                f"service system manager is {official!r} ({sorted(theirs)}). The row's local tier "
                f"would render into an area that does not serve this family.")

        _check_designation(row, name, candidates, ours)


def _check_designation(row, name, candidates, area_slug):
    """DESIGNATION and TIER against the snapshot. The designation's only consumer is the
    locale matcher, which builds exactly one qualified form from it ("Town of Milton"). A
    wrong one is silent twice over: the family's own spelling stops matching, and the
    invented form can collide with a real place that holds it. Matched within the row's own
    area where we know it, because two municipalities can share a name and NOT a
    designation — Hamilton is a City here and a Township in Northumberland; a spine row
    disambiguates on the tier instead, which is the only thing that separates those two."""
    tier_of = {"Single Tier": "single_tier", "Lower Tier": "lower_tier"}
    mine = [c for c in candidates if c["area_slug"] == area_slug] if area_slug else []
    if not mine:
        mine = [c for c in candidates
                if tier_of.get(c["municipal_status"]) == row.get("municipality_type")]
    mine = mine or candidates
    official = mine[0]
    official_designation = official["designation"]
    if not official_designation:
        # Three municipalities carry their designation INSIDE the official name — Haldimand
        # County, Norfolk County, The Nation Municipality — so MMAH publishes no separate
        # designation and there is no qualified form to generate. An empty column is correct.
        if row.get("designation"):
            err(f"geography_crosswalk: {name!r} carries designation {row['designation']!r}, but "
                f"the province publishes none — the name already contains it. Leave it empty.")
    elif not row.get("designation"):
        err(f"geography_crosswalk: {name!r} has no `designation`. MMAH calls it a "
            f"{official_designation!r}; the locale matcher needs it to generate the one "
            f"qualified form the place actually has.")
    elif row["designation"] != official_designation:
        err(f"geography_crosswalk: {name!r} is designated {row['designation']!r} here but "
            f"{official_designation!r} by the province. The matcher would generate "
            f"'{row['designation']} of {name}' — a form nobody writes, and one that can "
            f"collide with a real place that holds that designation.")
    official_tier = tier_of.get(official["municipal_status"])
    if row.get("municipality_type") != official_tier:
        err(f"geography_crosswalk: {name!r} is {row.get('municipality_type')!r} here but "
            f"{official_tier!r} by the province.")


# ════════════════════════════════════════════════════════════════════════════════════════
# CROSS-SURFACE CONSISTENCY  (session W1, step 0, 2026-08-21)
# ════════════════════════════════════════════════════════════════════════════════════════
# R1's Burlington/HNHB error survived every check we run because TWO SURFACES INSIDE ONE
# SYSTEM DISAGREED and nothing joined them: `geography_crosswalk.oh_athome_region` said
# "Mississauga Halton" for Burlington while `loc_oh_athome_hnhb.serves_municipalities`
# already carried Burlington — and the right answer had been sitting in
# `notes/coverage_grid_dispositions.csv` since 2026-08-12. Both URLs were live, both rows
# looked verified, and no freshness check can see a contradiction; only a reader could.
#
# These joins run over STRUCTURED surfaces only. Prose notes are deliberately not parsed —
# a check that reads prose is a check that guesses.
#
#   X1  every municipality named in `serves_municipalities` is a real crosswalk municipality
#   X2  the crosswalk's service-system partition agrees with the bodies' catchments
#   X3  every covered municipality naming a service system has a body that serves it
#   X4  every coverage-grid disposition joins to data/ (area · cell · row_ids)
#
# `local_resources.service_system_role` exists so X2/X3 need no name matching and no
# hand-maintained id list in this file. It is store-only — not in
# build_alpha_context.COMPACT_FIELDS — so tagging a row moves no served byte.

SERVICE_SYSTEM_ROLES = {
    # role value on local_resources  ->  the geography_crosswalk column it must agree with
    "cmsm": "cmsm",
    "dso_region": "dso_region",
    "oh_athome_region": "oh_athome_region",
    "ctc_name": "ctc_name",
}

# Tokens in `serves_municipalities` that are deliberately NOT municipality names. Each needs
# a reason. Keep the list short: a token here is a catchment X2/X3 cannot join, so it is a
# hole in the check, not a convenience.
NON_MUNICIPALITY_CATCHMENT_TOKENS = {
    "Haldimand": "Haldimand County — out of scope; named on regional bodies so the row states "
                 "its real catchment. MMAH spells the municipality 'Haldimand County'.",
    "Norfolk": "Norfolk County — out of scope; same reason and same spelling caveat.",
}

# X3's split, exported for tests: {role: {"asymmetry": [...], "queue": [...]}}. Populated on
# every run of check_cross_surface_consistency.
X3_SPLIT = {}
GRID_FIXTURE = ROOT / "scripts" / "fixtures" / "coverage_grid.json"
GRID_DISPOSITIONS = ROOT / "notes" / "coverage_grid_dispositions.csv"
VALID_GRID_DISPOSITIONS = {"row", "verified-absence", "not-applicable", "phone-pending"}


def _pipe(v):
    return [x.strip() for x in (v or "").split("|") if x.strip()]


def check_cross_surface_consistency(geo, local, programs):
    """Four joins over structured surfaces. Appends to errors/warnings; returns report lines."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import shard_classify

    lines = []
    xw_names = {r["municipality"] for r in geo}
    covered = [r for r in geo if (r.get("covered") or "").strip() == "true"]

    # ── X1 — catchment name integrity ──────────────────────────────────────────────────
    # A municipality misspelt in `serves_municipalities` narrows a catchment silently: the
    # row still classifies, the family still fails to reach it. W1 adds 37 names, several
    # of which invite a typo (Niagara-on-the-Lake, St. Catharines, Adelaide-Metcalfe).
    unknown = {}
    for rows, idcol, table in ((local, "resource_id", "local_resources"),
                               (programs, "program_id", "programs")):
        for r in rows:
            for m in _pipe(r.get("serves_municipalities")):
                if m in xw_names or m in NON_MUNICIPALITY_CATCHMENT_TOKENS:
                    continue
                unknown.setdefault(m, []).append(f"{table}:{r[idcol]}")
    for m, who in sorted(unknown.items()):
        err(f"cross-surface X1: {m!r} appears in serves_municipalities "
            f"({', '.join(who[:3])}{'…' if len(who) > 3 else ''}) but is not a municipality "
            f"in geography_crosswalk. A misspelt catchment name narrows the catchment "
            f"silently — fix the spelling, or declare the token in "
            f"validate_data.NON_MUNICIPALITY_CATCHMENT_TOKENS with a reason.")

    # ── X2 — service-system PARTITION agreement (the Burlington class) ─────────────────
    # Municipalities the crosswalk puts in the same service-system group must be served by
    # the SAME role-tagged body. The converse is NOT an error: one row may legitimately roll
    # two branches together (loc_oh_athome_peel_halton covers both the Mississauga Halton
    # and Central West branches on purpose), which is why this checks the crosswalk's
    # partition against the resources' and not the other way round.
    role_rows = {}
    for r in local:
        role = (r.get("service_system_role") or "").strip()
        if not role:
            continue
        if role not in SERVICE_SYSTEM_ROLES:
            err(f"local_resources: {r['resource_id']!r} has service_system_role={role!r}, "
                f"not one of {sorted(SERVICE_SYSTEM_ROLES)}")
            continue
        role_rows.setdefault(role, []).append(r)
    tagged = sum(len(v) for v in role_rows.values())

    for role, col in sorted(SERVICE_SYSTEM_ROLES.items()):
        serves = {b["resource_id"]: set(_pipe(b.get("serves_municipalities")))
                  for b in role_rows.get(role, [])}
        groups = {}
        for r in covered:
            val = (r.get(col) or "").strip()
            if val:
                groups.setdefault(val, []).append(r["municipality"])
        for val, munis in sorted(groups.items()):
            byset = {}
            for m in munis:
                byset.setdefault(frozenset(rid for rid, s in serves.items() if m in s),
                                 []).append(m)
            nonempty = {k: v for k, v in byset.items() if k}
            if len(nonempty) > 1:
                detail = " · ".join(f"{', '.join(sorted(v))} → {', '.join(sorted(k))}"
                                    for k, v in sorted(nonempty.items(),
                                                       key=lambda kv: sorted(kv[1])))
                err(f"cross-surface X2: geography_crosswalk puts these municipalities in the "
                    f"SAME {col} ({val!r}), but the {role}-tagged bodies serving them DIFFER "
                    f"— {detail}. Two surfaces inside one system disagree about who delivers "
                    f"here; one is wrong and a family is being routed to a branch that does "
                    f"not serve them. (R1's Burlington/HNHB defect, made commit-blocking.)")
            elif nonempty and len(byset) > 1:
                blank = sorted(byset.get(frozenset(), []))
                served_by = ", ".join(sorted(next(iter(nonempty))))
                warnings.append(
                    f"cross-surface X2: {', '.join(blank)} share {col}={val!r} with "
                    f"municipalities served by {served_by}, but no {role}-tagged row lists "
                    f"them. Either that body's catchment under-claims or the crosswalk value "
                    f"is wrong. (Runbook v1.14: catchment fixes are per-row verdicts, never "
                    f"a sweep — the fix can over-claim exactly as the original under-claimed.)")

    # ── X3 — service-system COMPLETENESS ──────────────────────────────────────────────
    # A covered municipality naming a service system that no role-tagged body serves is a family
    # with no "who do I call". This is what fires when a wave onboards an area and forgets to
    # extend the shared regional body (runbook principle §2.11).
    #
    # SPLIT IN TWO, 2026-08-21. The single warning was unreadable: 37-38 municipalities in one
    # line, mixing Hamilton — live since W0, 107 programs, named 58 times in its own slice — with
    # Niagara, which has no content at all. Those are opposite problems and only one is a defect.
    # A municipality with nothing shipped is a WORK QUEUE ITEM, not an asymmetry; a municipality
    # with content but no role-tagged body is the real signal, and it was drowning.
    #
    # Hamilton is the worked example of the real signal. It is not a service failure — a family
    # there can act, because the function is carried through programs and the crosswalk lead-in.
    # It is a genuine ASYMMETRY: every other covered area names a CMSM body and Hamilton names
    # none, so the one question "who runs Ontario Works here" is answerable in five areas by
    # pointing at a body and in the sixth only by inference.
    X3_SPLIT.clear()
    onboarded = set()
    for r in programs:
        onboarded |= set(_pipe(r.get("serves_municipalities")))
    for r in local:
        onboarded |= set(_pipe(r.get("serves_municipalities")))
    for role, col in sorted(SERVICE_SYSTEM_ROLES.items()):
        serves = set()
        for b in role_rows.get(role, []):
            serves |= set(_pipe(b.get("serves_municipalities")))
        gap = [r["municipality"] for r in covered
               if (r.get(col) or "").strip() and r["municipality"] not in serves]
        asym = sorted(m for m in gap if m in onboarded)
        queue = sorted(m for m in gap if m not in onboarded)
        # Exported as DATA, not only as a sentence. The warning text truncates to the first
        # eight names, and a test that reads the truncated sentence is testing the phrasing —
        # which is how the first version of the X3-split probe passed three checks and failed
        # the fourth for the wrong reason (Hamilton HAD moved; it was just past the ellipsis).
        X3_SPLIT[role] = {"asymmetry": asym, "queue": queue}
        if asym:
            warnings.append(
                f"cross-surface X3: {len(asym)} municipalit{'y' if len(asym) == 1 else 'ies'} "
                f"with shipped content name{'s' if len(asym) == 1 else ''} a {col} that no "
                f"{role}-tagged row serves "
                f"({', '.join(asym[:8])}{'…' if len(asym) > 8 else ''}). These families can "
                f"already act, so this is an ASYMMETRY rather than a hole — but the question "
                f"'who runs this here' is answerable by pointing at a body everywhere else and "
                f"only by inference here. Extend the existing body's serves_municipalities "
                f"rather than authoring a duplicate row.")
        if queue:
            lines.append(
                f"CROSS-SURFACE — X3 work queue: {len(queue)} municipalit"
                f"{'y' if len(queue) == 1 else 'ies'} name a {col} and have no shipped content "
                f"yet ({', '.join(queue[:6])}{'…' if len(queue) > 6 else ''}). Not onboarded; "
                f"not a defect. This line empties as the wave lands.")

    # ── X4 — the coverage grid joins to data/ ─────────────────────────────────────────
    # `audit_coverage_symmetry.py` already checks row_ids, but only when someone runs it. A
    # `row` disposition naming a row nobody shipped is how nine Halton cells read green with
    # nothing behind them (W0). At commit time it cannot rot.
    if GRID_DISPOSITIONS.exists() and GRID_FIXTURE.exists():
        cells = {c["id"] for c in json.loads(GRID_FIXTURE.read_text(encoding="utf-8"))["cells"]}
        area_slugs = set(shard_classify.area_slugs())
        classified = shard_classify.classify_all()
        idx = {}
        for table, keycol in (("programs", "program_id"), ("local_resources", "resource_id"),
                              ("program_interactions", "interaction_id")):
            for row, dests in classified.get(table, []):
                idx[row[keycol]] = set(dests)
        n = 0
        for d in csv.DictReader(GRID_DISPOSITIONS.open(encoding="utf-8")):
            n += 1
            area, cell = (d.get("area") or "").strip(), (d.get("cell") or "").strip()
            disp = (d.get("disposition") or "").strip()
            where = f"coverage_grid_dispositions.csv {area}/{cell}"
            if area not in area_slugs:
                err(f"cross-surface X4: {where} names area {area!r}, which is not a covered "
                    f"service area ({', '.join(sorted(area_slugs))})")
            if cell not in cells:
                err(f"cross-surface X4: {where} names cell {cell!r}, which is not in "
                    f"scripts/fixtures/coverage_grid.json")
            if disp not in VALID_GRID_DISPOSITIONS:
                err(f"cross-surface X4: {where} has disposition {disp!r}, not one of "
                    f"{sorted(VALID_GRID_DISPOSITIONS)}")
            if disp != "row":
                continue
            ids = [i.strip() for i in (d.get("row_ids") or "").split(";") if i.strip()]
            if not ids:
                err(f"cross-surface X4: {where} is disposition=row but names no row_ids. A "
                    f"cell that claims a row and names none reads green and serves nothing "
                    f"(W0's nine Halton cells, HARP among them).")
                continue
            missing = [i for i in ids if i not in idx]
            if missing:
                err(f"cross-surface X4: {where} names row_ids not present in data/: "
                    f"{', '.join(missing)}")
                continue
            wrong = [f"{i} → {', '.join(sorted(idx[i])) or 'nowhere'}"
                     for i in ids if area not in idx[i] and shard_classify.CORE not in idx[i]]
            if wrong:
                err(f"cross-surface X4: {where} names row_ids that render nowhere near "
                    f"{area}: {'; '.join(wrong)}")
        lines.append(f"CROSS-SURFACE — {n} grid disposition(s) joined to data/ · {tagged} local "
                     f"resource(s) carry a service_system_role across "
                     f"{len(role_rows)}/{len(SERVICE_SYSTEM_ROLES)} service-system classes")
    return lines


def check_shard_classification():
    """Classification totality + the duplication report + the absolute-token size budgets.
    Appends to `errors` / `warnings`; returns report lines."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import shard_classify
    import build_alpha_context as bac

    classified = shard_classify.classify_all()
    valid = set(shard_classify.area_slugs()) | {shard_classify.CORE}
    key_col = {"programs": "program_id", "local_resources": "resource_id",
               "program_interactions": "interaction_id", "geography_crosswalk": "municipality",
               "program_requirement_evidence": None}

    # TOTALITY: every row reaches at least one destination, and every destination is real.
    # Only local_resources may reach more than one.
    for table, rows in classified.items():
        if table == "_":
            continue
        col = key_col[table]
        for row, dests in rows:
            ident = row[col] if col else (f"{row['program_id']}/{row['requirement_id']}"
                                          f"/{row['evidence_type_id']}")
            bad = dests - valid
            if bad:
                err(f"{table}: row {ident!r} classifies to {sorted(bad)!r}, which is neither core "
                    f"nor a covered service area (see scripts/shard_classify.py)")
            elif not dests:
                extra = ""
                if table in ("programs", "local_resources"):
                    spans = shard_classify.areas_of_serves(row.get("serves_municipalities", ""))
                    extra = (f" — serves_municipalities spans {sorted(spans)}, which is not a single "
                             f"service area" if spans else
                             " — serves_municipalities reaches no covered service area")
                err(f"{table}: row {ident!r} reaches NO destination{extra}. Every row must render "
                    f"into at least one of core or a service-area slice, or it is invisible to "
                    f"every user (see scripts/shard_classify.py)")
            elif len(dests) > 1 and table != "local_resources":
                err(f"{table}: row {ident!r} classifies to {sorted(dests)} — only local_resources "
                    f"may render into more than one artifact")

    # A local-touching interaction spanning >1 area is a universal rule and must be declared.
    for iid, areas in classified["_"]["interaction_area_sets"].items():
        if len(areas) > 1 and iid not in shard_classify.UNIVERSAL_INTERACTION_ALLOWLIST:
            err(f"program_interactions: {iid!r} references local programs in {len(areas)} service "
                f"areas ({', '.join(sorted(areas))}). A cross-area rule is either province-wide — "
                f"add it to shard_classify.UNIVERSAL_INTERACTION_ALLOWLIST so it renders into core "
                f"— or the rule/data is wrong. It must not be filed in one slice.")
    for iid in shard_classify.UNIVERSAL_INTERACTION_ALLOWLIST:
        if len(classified["_"]["interaction_area_sets"].get(iid, ())) <= 1:
            warnings.append(f"shard_classify.UNIVERSAL_INTERACTION_ALLOWLIST lists {iid!r}, which no "
                            f"longer spans >1 service area — drop it or confirm it is still universal")

    # Size report against the ABSOLUTE real-token budgets, plus the per-area row counts —
    # which the COVERAGE INDEX stopped serving on 2026-08-11 (see coverage_index's docstring)
    # and which the wave tracker still wants. Reported here, not in the prompt.
    core_text = bac.build_core()
    core_tok = bac.real_tokens(core_text, "core", "core")
    area_counts = bac.area_row_counts()
    lines = [f"SHARDING — core {core_tok:,} real tokens "
             f"({100.0 * core_tok / SIZE_FAIL_CORE_TOKENS:.0f}% of the {SIZE_FAIL_CORE_TOKENS:,} "
             f"trigger; warn >{SIZE_WARN_CORE_TOKENS:,})"]
    if core_tok > SIZE_FAIL_CORE_TOKENS:
        err(f"core is {core_tok:,} real tokens, past the {SIZE_FAIL_CORE_TOKENS:,} budget — this is "
            f"the threshold that reopens agentic index+fetch retrieval, the architecture decision "
            f"sharding won (retrieval_design.md §8). Stop and re-read it.")
    elif core_tok > SIZE_WARN_CORE_TOKENS:
        warnings.append(f"core is {core_tok:,} real tokens (warn >{SIZE_WARN_CORE_TOKENS:,}, fail "
                        f">{SIZE_FAIL_CORE_TOKENS:,}) — core is flat in geography by construction, so "
                        f"this is federal/provincial depth growing. Budget it deliberately.")
    for slug in shard_classify.area_slugs():
        n = bac.real_tokens(bac.build_slice(slug), "slice", slug)
        c = area_counts[slug]
        lines.append(f"SHARDING — slice {slug}: {n:,} real tokens "
                     f"({100.0 * n / SIZE_FAIL_SLICE_TOKENS:.0f}% of the {SIZE_FAIL_SLICE_TOKENS:,} "
                     f"trigger) · {c['programs']} municipal programs, {c['resources']} local orgs "
                     f"· served prefix core+slice = {core_tok + n:,}")
        if n > SIZE_FAIL_SLICE_TOKENS:
            err(f"slice {slug} is {n:,} real tokens, past the {SIZE_FAIL_SLICE_TOKENS:,} budget — "
                f"past this an area needs per-query retrieval within its own slice "
                f"(retrieval_design.md §8). Stop.")
        elif n > SIZE_WARN_SLICE_TOKENS:
            warnings.append(f"slice {slug} is {n:,} real tokens (warn >{SIZE_WARN_SLICE_TOKENS:,}, "
                            f"fail >{SIZE_FAIL_SLICE_TOKENS:,}) — this area is modelled deeper than "
                            f"the budget assumed; flag it at the next gate")
        prefix = core_tok + n
        if prefix > SIZE_FAIL_PREFIX_TOKENS:
            err(f"served prefix for {slug} is {prefix:,} real tokens (core {core_tok:,} + slice "
                f"{n:,}), past the {SIZE_FAIL_PREFIX_TOKENS:,} budget. This is what a FAMILY IN "
                f"{slug.upper()} is actually served on every turn — core and slice each being "
                f"'in budget' does not make their sum servable. Stop.")
        elif prefix > SIZE_WARN_PREFIX_TOKENS:
            warnings.append(f"served prefix for {slug} is {prefix:,} real tokens (warn "
                            f">{SIZE_WARN_PREFIX_TOKENS:,}, fail >{SIZE_FAIL_PREFIX_TOKENS:,}) — the "
                            f"sum is what a real turn costs; neither budget alone catches this.")
    lines.append("SHARDING — token counts are the calibrated estimate (build_alpha_context."
                 "TOKENS_PER_CHAR, +0/+6% vs exact); `scripts/measure_context_tokens.py` for the "
                 "exact API count.")

    overrides = shard_classify.INTERACTION_CORE_OVERRIDES
    if overrides:
        lines.append(f"SHARDING — {len(overrides)} interaction(s) promoted to core by hand: "
                     + "; ".join(f"{k} ({v})" for k, v in overrides.items()))

    # The duplication report. Printed EVERY run, not only on change: cross-area bodies are the
    # class the 2026-08-11 rule change is about, and the count is the early-warning signal that
    # slices are absorbing what core used to. (Under the old rule this line read "N local
    # resource(s) serve >1 area and render into core".)
    dup = {r["resource_id"]: d for r, d in classified["local_resources"] if len(d) > 1}
    if dup:
        lines.append(f"SHARDING — {len(dup)} local resource(s) serve >1 covered area and are "
                     f"DUPLICATED across {len({s for d in dup.values() for s in d})} slice(s), "
                     f"{sum(len(d) for d in dup.values())} renderings: "
                     + "; ".join(f"{rid} → {'+'.join(sorted(d))}" for rid, d in sorted(dup.items())))
    else:
        lines.append("SHARDING — no local resource serves >1 covered area (no duplication yet)")
    return lines


def main():
    ap = argparse.ArgumentParser(description="Validate Layer 1 data CSVs.")
    ap.add_argument("--quiet", action="store_true", help="only print on failure")
    args = ap.parse_args()

    # load every table (ragged-row check happens here)
    _, _, programs = load("programs")
    _, _, requirements = load("requirements")
    _, _, evidence = load("evidence_types")
    _, _, pre = load("program_requirement_evidence")
    _, _, interactions = load("program_interactions")
    _, _, diagnoses = load("diagnoses")
    _, _, local = load("local_resources")
    _, _, geo = load("geography_crosswalk")
    _, _, mtr = load("means_test_rules")
    _, _, catalog = load("fund_spend_catalog")

    # primary-key uniqueness
    prog_ids = unique("programs", programs, "program_id")
    req_ids = unique("requirements", requirements, "requirement_id")
    ev_ids = unique("evidence_types", evidence, "evidence_type_id")
    unique("program_interactions", interactions, "interaction_id")
    unique("diagnoses", diagnoses, "diagnosis_id")
    unique("local_resources", local, "resource_id")
    # The crosswalk's key is (municipality, tier, upper tier), not the name alone: the City of
    # Hamilton and the Township of Hamilton in County of Northumberland are two municipalities
    # that share a name, and since session S1 the spine carries both.
    unique("geography_crosswalk", [dict(r, _key=f"{r['municipality']}|{r['municipality_type']}"
                                        f"|{r['upper_tier']}") for r in geo], "_key")
    check_geography_against_authority(geo)
    unique("means_test_rules", mtr, "rule_id")
    unique("fund_spend_catalog", catalog, "catalog_id")

    # foreign keys
    check_fk("program_requirement_evidence", pre, "program_id", prog_ids, label="program")
    check_fk("program_requirement_evidence", pre, "requirement_id", req_ids, label="requirement")
    check_fk("program_requirement_evidence", pre, "evidence_type_id", ev_ids, label="evidence_type")
    check_fk("program_interactions", interactions, "programs_involved", prog_ids, pipe=True, label="program")
    check_fk("local_resources", local, "administers_programs", prog_ids, pipe=True, label="program")
    check_fk("programs", programs, "gateway_program_id", prog_ids, label="gateway program")
    check_fk("evidence_types", evidence, "produced_by_enrollment_in_program_id", prog_ids, label="program")
    check_fk("means_test_rules", mtr, "program_id", prog_ids, label="program")
    check_fk("means_test_rules", mtr, "source_interaction_id", set(r["interaction_id"] for r in interactions), label="interaction")
    check_fk("fund_spend_catalog", catalog, "program_id", prog_ids, pipe=True, label="program")

    # is_mandatory consistency within a (program, requirement) pair
    grp = defaultdict(set)
    for r in pre:
        grp[(r["program_id"], r["requirement_id"])].add(r["is_mandatory"])
    for (p, rq), vals in grp.items():
        if len(vals) > 1:
            err(f"program_requirement_evidence: is_mandatory inconsistent for ({p}, {rq}): {vals}")

    # enums (the data-clean, well-defined ones only)
    check_enum("programs", programs, "jurisdiction", {"federal", "provincial_on", "local_on"})
    check_enum("programs", programs, "program_type", {
        "income_support", "reimbursement_funding", "tax_credit", "savings_vehicle",
        "service_eligibility_gateway", "direct_service", "education", "legal_mechanism", "discount_access"})
    check_enum("programs", programs, "acquisition_model", {"entitlement", "discretionary_allocation", "gateway"})
    check_enum("programs", programs, "administering_tier", {"region", "city", "single_tier"})
    check_enum("programs", programs, "application_lifecycle", {
        "one_time", "periodic", "annual", "ongoing_reimbursement"})
    check_enum("programs", programs, "eligible_diagnosis_categories", DIAGNOSIS_CATS, pipe=True)
    check_enum("programs", programs, "confidence", CONFIDENCE)
    check_enum("requirements", requirements, "category", CATEGORY)
    check_enum("requirements", requirements, "confidence", CONFIDENCE)
    check_enum("evidence_types", evidence, "category", CATEGORY)
    check_enum("evidence_types", evidence, "confidence", CONFIDENCE)
    check_enum("program_requirement_evidence", pre, "confidence", CONFIDENCE)
    check_enum("program_interactions", interactions, "kind", {
        "cascade", "clawback", "exemption", "bypass",
        "re_verification_trigger", "calculation_rule", "evidence_reuse",
        "eligibility_rule"})
    check_enum("program_interactions", interactions, "confidence", CONFIDENCE)
    check_enum("diagnoses", diagnoses, "maps_to_categories", DIAGNOSIS_CATS, pipe=True)
    check_enum("local_resources", local, "confidence", CONFIDENCE)
    check_enum("means_test_rules", mtr, "rule_class", {
        "asset_limit", "asset_exemption", "income_exemption", "income_clawback"})
    check_enum("means_test_rules", mtr, "treatment", {
        "counts_to_limit", "exempt", "partial_exempt", "clawback"})
    check_enum("means_test_rules", mtr, "amount_unit", {"cad", "percent"})
    check_enum("means_test_rules", mtr, "period", {
        "monthly", "annual", "per_12_months", "lifetime", "one_time", "none"})
    check_enum("means_test_rules", mtr, "basis", {
        "per_benefit_unit", "per_member", "per_dependant", "none"})
    check_enum("means_test_rules", mtr, "confidence", CONFIDENCE)
    check_enum("fund_spend_catalog", catalog, "eligibility", {"eligible", "excluded", "conditional"})
    check_enum("fund_spend_catalog", catalog, "confidence", CONFIDENCE)

    # action_url (additive, store-only): must be https on a recognized gov/agency host.
    # Hard-fail non-https; warn (don't fail) on an unrecognized host so a legitimate new
    # agency domain flags for review rather than breaking the build.
    from urllib.parse import urlparse
    # `.org` Ontario school boards are public bodies; the .ca heuristic misses them.
    RECOGNIZED_NON_CA = {"eclaim.passportone.com", "peelregion.my.site.com",
                         "www.hcdsb.org", "merton.hcdsb.org"}
    for r in programs:
        for col in ("action_url", "alt_action_urls"):
            raw = (r.get(col) or "").strip()
            if not raw:
                continue
            for u in raw.split("|"):
                u = u.strip()
                if not u:
                    continue
                if not u.startswith("https://"):
                    err(f"programs.csv: {col} for {r['program_id']!r} is not https: {u!r}")
                    continue
                host = urlparse(u).netloc.lower()
                if not (host.endswith(".ca") or host in RECOGNIZED_NON_CA):
                    warnings.append(
                        f"programs.csv: {col} host {host!r} for {r['program_id']!r} "
                        f"is not a recognized gov/agency host — review before shipping")

    # --- sharding: classification totality + slice-size drift ---
    shard_lines = check_shard_classification()

    # --- cross-surface consistency (W1 step 0): join the surfaces that assert the same fact ---
    shard_lines = check_cross_surface_consistency(geo, local, programs) + shard_lines

    counts = (f"{len(programs)} programs · {len(requirements)} requirements · {len(evidence)} evidence "
              f"· {len(pre)} joins · {len(interactions)} interactions · {len(local)} local resources "
              f"· {len(diagnoses)} diagnoses · {len(geo)} geographies · {len(mtr)} means-test rules "
              f"· {len(catalog)} spend-catalog rows")

    if errors:
        print(f"DATA VALIDATION FAILED — {len(errors)} error(s):", file=sys.stderr)
        for e in errors:
            print(f"  ✗ {e}", file=sys.stderr)
        return 1

    if not args.quiet:
        print(f"DATA VALIDATION PASSED — {counts}")
        for line in shard_lines:
            print(f"  {line}")
        for w in warnings:
            print(f"  ! {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
