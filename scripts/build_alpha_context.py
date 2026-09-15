#!/usr/bin/env python3
"""
Assembles the alpha runtime context block from Layer 1 + supporting docs.

Four modes:
  --mode=full    Comprehensive dump of everything in Layer 1. Reference baseline; used
                 for design audits and future scaling.
  --mode=compact The full-context runtime artifact. Trims verbose internal fields the
                 runtime doesn't need. What production serves today, and Arm A of the
                 sharding golden gate.
  --mode=core    The SHARED core of the locale-sharded context: behavior, the whole
                 federal/provincial layer, every reasoning table, the province-wide
                 interaction rules, and the derived coverage index. Byte-identical for
                 every user, so it caches once for all traffic.
  --mode=slices  One alpha_context_slice_<area>.txt per service area: that area's local
                 programs, resources, geography rows, local joins, single-area interaction
                 rules and routing prose — whole, not a query-matched subset.

Core + one slice is the sharded prefix (notes/retrieval_design.md §4.1–§4.4). The split is
by GEOGRAPHY only — the one axis that partitions Layer 1 losslessly; age, diagnosis, income
and life-stage are never filtered, because surfacing what the family didn't ask is the
product. `scripts/shard_classify.py` owns the row-level rules, `validate_data.py` enforces
them, and `check_shard_reconstruction.py` proves core+slices == compact at the artifact level.

Usage:
  python3 scripts/build_alpha_context.py --mode=full    > alpha_context_full.txt
  python3 scripts/build_alpha_context.py --mode=compact > alpha_context_compact.txt
  python3 scripts/build_alpha_context.py --mode=core    > alpha_context_core.txt
  python3 scripts/build_alpha_context.py --mode=slices --outdir .

Never run these by hand for a commit — `sh scripts/regenerate_artifacts.sh` emits all of
them together and CI fails if any drifts from data/*.csv.
"""
import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shard_classify  # noqa: E402  (sibling module; see its docstring for the rules)
import re
from shard_classify import CORE  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

# Fields per table to include in COMPACT mode.
# "full" mode includes everything by setting field_filter=None.
COMPACT_FIELDS = {
    "programs": [
        "program_id", "name", "short_name", "plain_language_summary",
        "jurisdiction", "serves_municipalities", "administering_tier",
        "administering_body", "program_type", "acquisition_model",
        "age_min", "age_max", "gateway_program_id", "is_gateway",
        "is_means_tested", "means_tested_on", "eligible_diagnosis_categories",
        "diagnosis_gate_notes",
        "typical_annual_value_low", "typical_annual_value_high",
        "typical_annual_value_notes",
        "application_lifecycle", "renewal_interval_years",
        "overview_url", "amount_url", "eligibility_url", "apply_url", "contact_url",
        # Operational layer (wired into served context Phase 3, AD v1.1 2026-06-23):
        # the action source (form/portal) distinct from the explainer apply_url,
        # plus the appeal / retroactive / funding-period / mechanics fields that the
        # answer-design rules surface. `program_mechanics` + `funding_period_rules`
        # are prose → truncated in COMPACT_TRUNCATE below.
        "action_url", "alt_action_urls",
        "appeal_window", "retroactive_window",
        "funding_period_rules", "program_mechanics",
        "last_verified_date", "confidence",
        # `legislation_reference` and `notes` excluded in compact mode
    ],
    "fund_spend_catalog": [
        "program_id", "category", "eligibility", "description",
        "source_url", "confidence",
        # `catalog_id`, internal `notes`, `last_verified_date` excluded in compact mode
    ],
    "requirements": [
        "requirement_id", "name", "description", "category", "relates_to_role",
        "submission_frequency", "delegation_allowed",
        "reusable_across_programs", "is_universal",
        # Long internal `notes` excluded
    ],
    "evidence_types": [
        "evidence_type_id", "name", "description", "category", "form_name",
        "produced_by", "produced_by_alternates",
        "is_enrollment_artifact", "produced_by_enrollment_in_program_id",
        "family_pays_out_of_pocket", "cost_low_cad", "cost_high_cad",
        "cost_mechanism",
        # Long internal `notes` and `cost_notes` excluded
    ],
    "program_requirement_evidence": [
        "program_id", "requirement_id", "evidence_type_id",
        "is_mandatory", "is_primary", "recency_required_months",
        "applies_when_age_min", "applies_when_age_max",
        "applies_when_diagnosis_category", "applies_when_other_condition",
        # `where_submitted`, `submission_stage`, internal `notes` excluded
    ],
    # ⚠ `service_system_region` was REMOVED from the served render on 2026-08-21 (W1), and the
    # budget was the weaker half of the reason.
    #
    # THE FIELD IS UNRELIABLE IN THE ONE DIRECTION THAT MATTERS. `scripts/audit_region_vs_catchment.py`
    # measured 22 rows whose `service_system_region` prose names a service area the row's own
    # `serves_municipalities` EXCLUDES — three of them saying "York Region and South Simcoe"
    # while serving no Simcoe municipality at all. Serving that prose to the model alongside the
    # real filter is a grounding hazard: the model can read "South Simcoe" and tell a Bradford
    # family the body serves them, when the filter that decides what they may claim says it does
    # not. `serves_municipalities` is the fact; this field was a human's summary of it, and the
    # two disagree 22 times.
    #
    # It stays in the STORE, where it does useful work as that audit's input — this is a render
    # allowlist, so removing it here removes no data.
    #
    # Measured recovery, exact: simcoe 1,052 tokens · york 862 · hamilton 780 · peel 490. That is
    # what made W1 shippable: Simcoe sat 2 tokens from its 120,000 fail line with four more
    # cross-area extensions still to land, and the budgets are permanently FIXED (R1 review,
    # 2026-08-21 — the full arm that validated the last raise no longer exists, so raise-and-gate
    # is retired). Served change -> full gate; it rides W1's.
    "local_resources": [
        "resource_id", "name", "short_name", "plain_language_summary",
        "resource_type", "jurisdiction", "geography_type",
        "serves_municipalities", "administers_programs",
        "parent_org", "address", "phone",
        "overview_url", "intake_url", "contact_url",
        "last_verified_date", "confidence",
        # Long internal `notes` excluded in compact mode
    ],
    "geography_crosswalk": [
        "municipality", "municipality_type", "upper_tier",
        "former_municipalities", "everyday_names", "cmsm", "dso_region", "oh_athome_region",
        "ctc_name", "school_boards", "last_verified_date", "confidence",
        # Long internal `notes` excluded in compact mode
    ],
    # Interactions and diagnoses keep all fields in compact mode — they're
    # already small and every field is reasoning-relevant.
}

# Long-text prose fields, capped in compact mode as a safety ceiling (not a
# squeeze). Raised 2026-06-24: the old caps predated the AD v1.1 operational
# layer and were silently truncating the tails of our richest programs out of
# the SERVED prompt (e.g. Passport program_mechanics = 3,263 chars vs a 650 cap
# → SUPPORTING DOCUMENTS / ADVANCES / pre-approval never reached the model; see
# memory served-context-truncation). Ceilings now sit comfortably above the
# longest live value per field (full coverage today, ~+3.7K tokens / <2% of the
# prefix) and report_compact_truncations() flags anything that overruns again.
# F1/RAG retires caps entirely (retrieval sends full rows).
# ── RAISED 2026-09-14 (W1, owner decision) — THESE ARE GUARDS, NOT A SERVING SHAPE. ─────────
# The caps below were set when the "live max" comments were true, and every one of them was a
# few hundred characters above it. W1's authors wrote to the brief — full depth — and the
# renderer silently cut what they wrote: 293 W1 local summaries at 400 chars (292 of them
# mid-sentence, ~41K verified tokens gone, London 75 of 75 rows) and 78 program prose fields
# (76 mid-sentence). Nothing validated, nothing warned, and the slice-size projector measured
# THROUGH the cut as if it were the rendering. notes/w1_decision_local_summary_cap.md.
#
# Each cap now sits above the live maximum so it cuts nothing today and still stops a runaway
# field. If one binds again, that is an authoring or budget conversation — never a silent cut.
# The served bytes this raise produces were NOT golden-gated (owner, 2026-09-14: bundle into
# the next run); the gated build is commit 045a637.
COMPACT_TRUNCATE = {
    "diagnosis_gate_notes": 1600,       # live max 1,546 (prog_york_property_tax_deferral_pwd)
    "typical_annual_value_notes": 1200, # live max 1,169 (prog_waterloo_ontario_renovates)
    "funding_period_rules": 1000,       # live max 805
    "program_mechanics": 4000,          # live max 3,413 (prog_passport_*)
}

# Truncation applied only to the local_resources block. Was 400 (a one-sentence blurb);
# W1 local summaries run 800-1,000 by design.
COMPACT_TRUNCATE_LOCAL = {
    "plain_language_summary": 1600,     # live max 1,555 (loc_amethyst_school); see the block above
}


# ── REAL-TOKEN MEASUREMENT (the unit the size budgets are written in) ────────────────
#
# chars/4 understates these artifacts by ~54% and is the reason retrieval_design.md §2's
# absolute numbers had to be retracted (memory: golden-run-cost-forecasting). The budgets in
# validate_data.py are absolute REAL tokens, so we need a number that is actually comparable
# to what Neon logs off the wire.
#
# CALIBRATION (2026-08-11, `scripts/measure_context_tokens.py` against the live
# claude-sonnet-5 count_tokens endpoint, on the committed artifacts):
#
#     artifact      chars     tokens   tok/char      cross-check
#     core        626,262    235,652    0.37628      Neon cold write 235,650  ✓
#     peel         34,921     13,436    0.38475      Neon slice write 13,431  ✓
#     halton       41,031     15,973    0.38929
#     york         53,131     20,987    0.39500
#     toronto      60,919     23,953    0.39319
#     simcoe       61,021     24,884    0.40779      ← densest slice
#     hamilton     70,562     28,041    0.39740      Neon slice write 28,036  ✓
#     compact     932,014    358,103    0.38422      wire full prefix 358,101 ✓
#
# The API count reproduces the production wire/Neon numbers to within ~5 tokens, so it is
# ground truth and `measure_context_tokens.py` is the way to get it. These factors are the
# OFFLINE estimator for the pre-commit hook and CI, which have no network and no API key.
# Slices use the densest measured factor (addresses, phone numbers and URLs tokenize worse
# than prose) so a new area's estimate errs high, never low.
TOKENS_PER_CHAR = {"core": 0.3763, "slice": 0.4078, "compact": 0.3843}

# ── PER-ARTIFACT CALIBRATION (2026-09-14, W1 close-out) ─────────────────────────────
# The single "densest slice" factor above was measured on six slices in 2026-08-11 and erred
# high by design. With eleven slices measured it over-estimates every W1 slice by 6–8%
# (london: 152,758 estimated vs 142,041 exact), which under-reports the prefix HEADROOM — the
# one number the budget conversation now turns on (validate_data.py, SIZE_FAIL_SLICE_TOKENS).
# So the estimator now reads a per-artifact factor from a fixture that
# `scripts/measure_context_tokens.py --write-calibration` refreshes from the API, and falls
# back to the conservative factor for an artifact it has never measured (a NEW area's slice
# still errs high, never low, until its first measurement). Re-run the calibration after any
# served-bytes change; the fixture records when each factor was measured.
TOKEN_CALIBRATION = ROOT / "scripts" / "fixtures" / "token_calibration.json"


def _calibration() -> dict:
    try:
        import json
        return json.loads(TOKEN_CALIBRATION.read_text(encoding="utf-8")).get("factors", {})
    except (OSError, ValueError):
        return {}


def real_tokens(text: str, kind: str = "slice", slug: str = None) -> int:
    """Estimated REAL tokens for a rendered artifact — measured factor, not chars/4.
    `kind` is 'core', 'slice' or 'compact'; `slug` names the artifact ('core', 'compact' or an
    area slug) so a per-artifact measured factor is used when one exists. Falls back to the
    conservative per-kind factor (errs high, never low). `scripts/measure_context_tokens.py`
    gets the exact number from the API when a run needs one."""
    key = slug or (kind if kind in ("core", "compact") else None)
    factor = _calibration().get(key, {}).get("tok_per_char") if key else None
    return int(round(len(text) * (factor or TOKENS_PER_CHAR[kind])))


def header(title: str) -> str:
    return f"\n\n{'=' * 78}\n{title}\n{'=' * 78}\n\n"


def read_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def report_compact_truncations() -> list:
    """Flag any program field that still exceeds its COMPACT_TRUNCATE cap, so a
    silent drop from the SERVED context becomes a visible warning rather than
    quiet data loss (the 2026-06-24 finding: rich program_mechanics was being
    truncated out of the served prompt). Returns a list of
    (program_id, field, length, cap) tuples."""
    flagged = []
    with (ROOT / "data" / "programs.csv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for field, cap in COMPACT_TRUNCATE.items():
                v = row.get(field, "") or ""
                if len(v) > cap:
                    flagged.append((row.get("program_id", "?"), field, len(v), cap))
    return flagged


def truncate_field(value: str, max_chars: int) -> str:
    if len(value) <= max_chars:
        return value
    # Truncate at last sentence boundary before max_chars if possible
    cut = value[:max_chars]
    last_period = cut.rfind(". ")
    if last_period > max_chars * 0.6:
        return cut[: last_period + 1] + " […]"
    return cut.rstrip() + " […]"


def csv_to_yaml_like(
    path: Path,
    label: str,
    field_filter: list = None,
    row_filter=None,
    truncate_fields: dict = None,
) -> str:
    """Render a CSV as a YAML-like block.
    Args:
        field_filter: if set, only include these fields per row (in this order).
        row_filter: callable taking a dict row, returning True to include.
        truncate_fields: dict of {field_name: max_chars} to apply truncation.
    """
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if row_filter:
        rows = [r for r in rows if row_filter(r)]

    out_lines = [f"# {label} ({len(rows)} rows)\n"]
    for row in rows:
        # Pick the most identifying field for the row header
        if "program_id" in row and "name" in row:
            row_label = f"{row['program_id']} ({row['name']})"
        elif "requirement_id" in row and "name" in row:
            row_label = f"{row['requirement_id']} ({row['name']})"
        elif "evidence_type_id" in row and "name" in row:
            row_label = f"{row['evidence_type_id']} ({row['name']})"
        elif "interaction_id" in row and "name" in row:
            row_label = f"{row['interaction_id']} ({row['name']})"
        elif "diagnosis_id" in row and "common_name" in row:
            row_label = f"{row['diagnosis_id']} ({row['common_name']})"
        elif "resource_id" in row and "name" in row:
            row_label = f"{row['resource_id']} ({row['name']})"
        elif "municipality" in row:
            row_label = f"{row['municipality']}"
        elif "catalog_id" in row and "program_id" in row:
            row_label = f"{row['program_id']} / {row.get('category', '')}"
        else:
            row_label = next(iter(row.values()))

        out_lines.append(f"--- {row_label}")
        cols_to_iter = field_filter if field_filter else list(row.keys())

        # URL DE-DUPLICATION — lossless by construction.
        #
        # 87% of rows repeat at least one URL across their typed URL fields, and 56% of all
        # program URL bytes are repeats: a row whose overview / amount / eligibility / apply
        # links are one page emitted that URL four times. Measured recovery is 43.8 tokens per
        # shipped row, which moves the effective row cost from 763 to 719 and is the difference
        # between Waterloo's 161 verified rows fitting the slice budget and overshooting it.
        #
        # ⚠ WHAT MAKES IT LOSSLESS: every label is KEPT, on one line, against the shared value —
        # `overview_url, amount_url, eligibility_url: https://…`. The set of (label → URL) pairs
        # is unchanged; only the repetition of the URL STRING goes. Dropping labels down to a
        # single `url:` would be a semantic change ("this one is the apply link" is information a
        # caregiver needs) and is deliberately NOT what this does.
        #
        # Grouping is on EXACT field-value equality, not on URLs parsed out of a field. That is
        # the conservative choice: `alt_action_urls` is pipe-separated and may share a single URL
        # with another field, and collapsing across that boundary would be a judgement about
        # what a field means rather than a byte-level fact.
        url_group = {}
        for col in cols_to_iter:
            if col in row and row[col] and _URL_COL.search(col):
                url_group.setdefault(row[col], []).append(col)

        for col in cols_to_iter:
            if col not in row:
                continue
            val = row[col]
            if not val:  # Skip empty fields
                continue
            if _URL_COL.search(col):
                labels = url_group[val]
                if col != labels[0]:
                    continue          # already emitted, at the first label's position
                out_lines.append(f"  {', '.join(labels)}: {val}")
                continue
            if truncate_fields and col in truncate_fields:
                val = truncate_field(val, truncate_fields[col])
            out_lines.append(f"  {col}: {val}")
        out_lines.append("")
    return "\n".join(out_lines)


_URL_COL = re.compile(r"_urls?$")


def schema_full_section() -> str:
    """Read schema.md and truncate to just the Layer 1 section."""
    schema = read_file(ROOT / "schema.md")
    marker = "## Conventions for Layer Two"
    idx = schema.find(marker)
    if idx == -1:
        return schema
    return (
        schema[:idx].rstrip()
        + "\n\n[Layer 2 schema sections omitted — not used at runtime in V1.]\n"
    )


_SERVED_SENTINEL = "<!-- SERVED-PROMPT-START -->"


def read_served_prompt() -> str:
    """Embed only the OPERATIVE prompt — everything from the SERVED-PROMPT-START sentinel onward —
    so the human-only Version changelog at the top of alpha_system_prompt.md (stale counts, the
    historical 'Hamilton is the only municipality covered' phrase) never reaches the model
    (memory: prompt-coverage-sync). Fallback: if the sentinel is missing, serve the WHOLE file and
    warn loudly — never silently strip operative content."""
    text = read_file(ROOT / "alpha_system_prompt.md")
    idx = text.find(_SERVED_SENTINEL)
    if idx < 0:
        sys.stderr.write(
            "WARNING: SERVED-PROMPT-START sentinel not found in alpha_system_prompt.md — serving the "
            "WHOLE file (including the human-only changelog). Restore the sentinel before ## Identity.\n")
        return text
    return text[idx + len(_SERVED_SENTINEL):].lstrip("\n")


def _row_count(filename: str) -> int:
    """Count data rows (excluding header) in a data CSV — keeps the schema summary's
    stated counts derived from the live data so they can never drift (the 2026-06-23
    fix; the summary used to hardcode '91 rows' etc. into the served context)."""
    with (ROOT / "data" / filename).open(encoding="utf-8") as f:
        return sum(1 for _ in csv.DictReader(f))


_AREA_PREFIXES = shard_classify.AREA_PREFIXES

# The onboarded local areas, DERIVED from geography_crosswalk (single source; see
# shard_classify.area_groups). Kept under the old private name because every area
# enumeration in the served schema summary is computed from it.
_area_groups = shard_classify.area_groups


def IS_COVERED(row: dict) -> bool:
    """Render a crosswalk row only if we actually hold a local tier for it.

    Since session S1 the crosswalk is a province-wide SPINE: a row for each of Ontario's 414
    municipalities, 380 of them flagged `covered=false` and carrying nothing but a name, a
    designation and a tier. Those exist so the locale matcher recognises the place — a
    routing fact, not context. Rendering them would put 380 rows of empty regional-body
    columns into the block every user in the province reads, to tell the model nothing it
    can act on. The COVERAGE INDEX already states which areas have a slice, in six lines.

    The SLICES get this for free (a spine row classifies to no destination, so the slice
    row_filter never sees it); compact and full mode read the CSV directly and need the
    filter stated. Keeping the two in step is what makes core + slices still reconstruct the
    compact artifact exactly (`check_shard_reconstruction.py`)."""
    return row.get("covered") != "false"


def _local_area_list() -> str:
    """Short area names — e.g. 'Hamilton, Toronto, Peel, Halton, York, Simcoe' (singles first).
    Used by the runtime header + the LOCAL TIER summary line."""
    return ", ".join(g["short"] for g in _area_groups())


def _local_area_breakdown(style: str) -> str:
    """Per-area municipality breakdown for the schema summary, computed from _area_groups so the
    renderer's area enumerations can't drift. style='geography' -> short region names, '; '-led
    (the geography_crosswalk description); style='covered' -> full region names, ', '-led (the
    'Covered local areas' line)."""
    groups = _area_groups()
    singles = [g["short"] for g in groups if g["kind"] == "single"]
    regions = [g for g in groups if g["kind"] == "lower"]
    full = (style == "covered")
    parts = [f"{'the ' + g['full'] if full else g['short']} ({', '.join(g['municipalities'])})"
             for g in regions]
    region_str = (", ".join(parts[:-1]) + ", and " + parts[-1]) if len(parts) > 1 else (parts[0] if parts else "")
    if style == "geography":
        return "; ".join(singles) + "; the lower-tier municipalities of " + region_str
    return ", ".join(singles) + ", " + region_str


def _schema_fragments() -> list:
    """The schema overview as ORDERED, AUDIENCE-TAGGED fragments — one source of prose for
    three artifacts.

      'both'        -> compact AND core
      'compact'     -> the compact (full-context) artifact only
      'core'        -> the sharded core artifact only
      <area slug>   -> that area's slice (and, concatenated in order, the compact artifact)

    Concatenating every fragment tagged 'both' / 'compact' / <any area> in order reproduces
    the compact schema summary BYTE-FOR-BYTE. (That was the store-only constraint while the
    sharded artifacts were unserved. Since the seam landed — Session 3, 2026-08-10 — the CORE
    and SLICES are the served bytes and are golden-gated; the compact artifact is now the
    golden suite's full-context arm and the base of check_shard_reconstruction.py.)

    The split is the whole point of the rework: the per-area two-tier narratives (how Peel /
    Halton / York / Simcoe / Toronto route services between tiers, and which local dependencies
    are modelled) are exactly the prose a family in another area never needs, so it travels with
    that area's slice. What stays in core is the province-general geography guidance — which
    region systems exist, that they are parallel axes, and that geography changes WHERE you
    apply, not WHETHER you qualify.
    """
    # Row counts survive ONLY for the wholly-core tables. The four that a local row
    # add/remove would move — programs, program_interactions, geography_crosswalk,
    # local_resources — carry no count, so core stays byte-identical across a local
    # change and its gate narrows to that area (see coverage_index's docstring).
    n_requirements = _row_count("requirements.csv")
    n_evidence = _row_count("evidence_types.csv")
    n_diagnoses = _row_count("diagnoses.csv")
    n_catalog = _row_count("fund_spend_catalog.csv")
    # Area enumerations computed from geography_crosswalk (single source — can't drift; see _area_groups).
    area_plus = " + ".join(g["short"] for g in _area_groups())
    geo_breakdown = _local_area_breakdown("geography")
    covered_breakdown = _local_area_breakdown("covered")

    return [
        ("both", f"""Layer 1 (schema v0.13) consists of nine tables. Use these to reason about programs.

programs: one row per government program or legal mechanism.
  Key fields: program_id, name, plain_language_summary, jurisdiction (federal/provincial_on/local_on),
  serves_municipalities (LOCALE FILTER: empty = serves the whole jurisdiction, always
  applicable; populated, e.g. "Hamilton", = a municipal program that applies ONLY to
  residents of that municipality — surface it only when the user's locale matches),
  administering_tier (local_on only: region = delivered by the upper-tier service manager
  region-wide, e.g. Peel TransHelp covers all of Peel; city = delivered by one lower-tier
  municipality, e.g. Mississauga ActiveAssist; single_tier = a single-tier city like Toronto
  or Hamilton that delivers at one level. Use it to route correctly within two-tier regions,
  which INVERT which services sit at which tier — Peel keeps specialized transit regional,
  Halton keeps it municipal),
  program_type (income_support / reimbursement_funding / tax_credit / savings_vehicle /
  service_eligibility_gateway / direct_service / education / legal_mechanism),
  acquisition_model (entitlement / discretionary_allocation / gateway), age_min/age_max
  (Care Receiver's age), gateway_program_id (upstream program required), is_means_tested,
  eligible_diagnosis_categories (pipe-separated from: autism / intellectual_disability /
  developmental_disability / physical_disability / mental_health / sensory / any),
  diagnosis_gate_notes (functional gate explanation), typical_annual_value_low/high (CAD),
  application_lifecycle (one_time / annual / periodic / ongoing_reimbursement),
  and five typed URLs (overview_url, amount_url, eligibility_url, apply_url, contact_url)
  that you cite based on user intent ("what is" → overview; "how much" → amount;
  "do I qualify" → eligibility; "how to apply" → apply; "who do I contact" → contact).
  Every program has last_verified_date and confidence (high / medium / low).

requirements ({n_requirements} rows): one row per kind of info or action programs ask for.
  Identification, demographics, financial, proof_of_disability, functional_assessment,
  professional_certification, legal_authority, application_action, consent,
  historical_documentation. Relates to care_receiver / caregiver / both / family_unit.

evidence_types ({n_evidence} rows): kinds of artifacts that satisfy requirements.
  Examples: et_t2201_part_b (DTC practitioner form), et_dso_eligibility_letter,
  et_psychoed_assessment, et_cra_notice_of_assessment, et_henson_trust_deed.
  Some are enrollment artifacts (produced by completing enrollment in another program).
  Cost info per artifact (e.g. T2201 fees, psychoed cost).

program_requirement_evidence joins: which programs ask for which requirements and which
  evidence types satisfy. is_primary indicates the main satisfying artifact.

program_interactions: the multi-program rules. cascades (DTC unlocks RDSP/CDB/etc.),
  bypasses (DSO letter bypasses ODSP DDP), exemptions (RDSP balance exempt from ODSP asset
  test; CDB doesn't claw back from ODSP), clawbacks (RDSP 10-year AHA), calculation_rule
  (phase-outs, thresholds), re_verification_triggers (age-18 transition density),
  evidence_reuse (psychoed assessment satisfies multiple programs), eligibility_rule
  (who may qualify or be paid — e.g. who can be paid as a Passport support worker).

fund_spend_catalog ({n_catalog} rows): for the spending funds (Passport, Special Services at
  Home, Enhanced Respite, Family-Managed Home Care), one row per spend item with eligibility =
  eligible / excluded / conditional. Use it to answer "can I spend this funding on X?" /
  "will this be reimbursed?" — name the eligible-vs-excluded contrast and cite the source_url.
  When a spend item is not in the catalog, say you don't have it listed; do not guess.

diagnoses ({n_diagnoses} rows): vocabulary bridge mapping common diagnosis names to the
  eligible_diagnosis_categories enum. Critical limit: diagnosis maps to category, but
  category alone does NOT determine eligibility — every program has a functional gate
  in diagnosis_gate_notes that must be evaluated.

"""),

        # ── LOCAL TIER lead-in: the compact artifact carries the whole municipal layer;
        #    the core artifact carries none of it and explains where it arrives from.
        ("compact", f"""LOCAL TIER ({area_plus}). Two tables describe the municipal layer:

"""),
        ("core", """LOCAL TIER — CORE + AREA SLICE. This block is the CORE: everything that is the same for
every family in Ontario. The municipal layer is sharded by SERVICE AREA and travels in a
separate slice appended after this block. When the family's locale is known, that area's
local programs, local resources, geography rows, local joins and local interaction rules
arrive WHOLE — not a query-matched subset — so reason across them exactly as you do here.
Until a locale is known, and for any area not yet onboarded, the federal and provincial
layer below is complete on its own: answer it fully, and route locally by naming the TYPE
of resource plus the provincial front door (DSO, Ontario Health atHome, 211). The COVERAGE
INDEX below lists which areas have a slice. Two tables describe the municipal layer:

"""),

        # ── geography_crosswalk: general framing in core, per-area routing in the slices ──
        ("both", f"""geography_crosswalk ({geo_breakdown}): resolves a municipality to the set of non-coincident service regions
that overlap it (cmsm/Service System Manager, dso_region, oh_athome_region, ctc_name,
school_boards) plus former_municipalities aliases — places that were their OWN municipality
before amalgamation (e.g. Dundas/Ancaster -> Hamilton; Streetsville/Port Credit ->
Mississauga; Bolton/Caledon East -> Caledon; Georgetown/Acton -> Halton Hills; Woodbridge ->
Vaughan; Sutton -> Georgina; Stouffville -> Whitchurch-Stouffville; Alliston/Beeton/Tottenham
-> New Tecumseth; Stayner/Creemore -> Clearview; Coldwater -> Severn). Neighbourhood and
`former_municipalities` holds places that were their own municipality before amalgamation;
`everyday_names` holds the names families actually write for a place whether or not it was ever
incorporated — Bramalea, Clarkson, Keswick, Malton, Aldershot and their kind. Both resolve to
the same municipality, so a family writing either reaches their own local tier. Use the
crosswalk to (a) recognize a locale from any of these names, and (b) name the correct regional
body — and bridge the hop out loud ("Bramalea is part of Brampton, which is in the Region of
Peel"). Where a name genuinely belongs to two areas it is absent from the table on purpose;
ASK which city rather than guessing. """),
        # The core keeps the two-tier CONCEPT (it needs it to bridge a locale and to know the
        # detail exists); the per-region specifics travel with their slice.
        ("core", """TWO-TIER REGIONS: several areas split delivery between an upper-tier
region or county — the Service System Manager, which delivers Ontario Works, child care and
social housing — and a lower-tier city or town. WHICH services sit at WHICH tier is not
uniform: some regions keep specialized transit and fare subsidies regional, others leave them
with the town. Prefer the program's administering_tier field over inferring the tier, and
always BRIDGE the locale for the family — say "the Region of Peel, which Mississauga is part
of" rather than a bare "Peel". The routing detail for the family's own area arrives with that
area's slice. """),
        ("peel", """TWO-TIER REGIONS: Mississauga, Brampton, and
Caledon are lower-tier municipalities whose upper_tier/cmsm is the Region of Peel. In Peel,
social services (Ontario Works, child care, social housing) AND the region-wide transit
programs (TransHelp, Affordable Transit) are delivered by the Region of Peel; only
conventional transit and recreation are delivered by the lower-tier city. When you answer a
family in a lower-tier municipality, BRIDGE the locale for them — say "the Region of Peel,
which Mississauga is part of" rather than a bare "Peel". """),
        ("both", """Hamilton and Toronto, by contrast, are
single-tier. """),
        ("halton", """NB the region/city service split is NOT uniform across two-tier regions: in PEEL
the Region delivers the specialized transit + fare subsidy, but in HALTON specialized transit
stays at the lower-tier town/city and only the SPLIT fare subsidy is regional. """),
        ("york", """YORK is the
MOST-regional two-tier region: conventional transit (YRT), specialized transit (Mobility
On-Request, formerly "Mobility Plus"), the income fare subsidy (TAP), AND a region-wide
recreation/camp subsidy (PLAY) are ALL delivered by the Region of York — the lower-tier York
municipalities add only optional recreation fee-assistance programs on top (Vaughan RecAssist,
Richmond Hill, Newmarket CARE, Aurora F.A.I.R., King CAP; Markham/East Gwillimbury/Georgina/
Whitchurch-Stouffville have none and route to PLAY). Bridge a York family as "the Regional
Municipality of York, which Markham is part of". One more York twist worth carrying: York's
TAP fare subsidy excludes ONLY people already getting transit help through OW/ODSP (their
Transit Discount Program) — an anti-double-dip rule, NOT a blanket OW/ODSP exclusion and the
inverse of the Peel/Halton auto-qualify bypass; an OW/ODSP recipient who is NOT already getting
transit help can still use TAP. """),
        ("simcoe", """The COUNTY OF SIMCOE is a two-tier county: the County of Simcoe
(Service System Manager) delivers Ontario Works, child care, social housing/RGI, Ontario
Renovates (accessibility) AND the region-wide Simcoe County LINX transit + LINX PLUS+
specialized transit at the COUNTY (upper) tier; the 16 lower-tier municipalities add only some
local conventional transit and recreation fee-assistance (Collingwood, Tiny, Innisfil,
Oro-Medonte have one; most route to Canadian Tire Jumpstart) plus the South Georgian Bay
TransitPLUS (Wasaga Beach/Collingwood/Clearview) and New Tecumseth's own Community Transport.
Bridge a Simcoe family as "the County of Simcoe, which Wasaga Beach is part of". Two Simcoe
specifics: (1) Passport funding is administered by Catulpa Community Support Services (the Simcoe
agency), NOT YSSN (which is York's) — but the adult-DD front door DSO Central East and the
children's network CTNSY are SHARED with York; (2) home care SPLITS the county — Bradford West
Gwillimbury, New Tecumseth, and Adjala-Tosorontio are Ontario Health atHome CENTRAL, the other 13
municipalities are North Simcoe Muskoka. The separated cities Barrie and Orillia are single-tier
but the County still delivers their social services. """),
        ("both", """(Prefer the
program's administering_tier field over inferring the tier from prose.)"""),
        ("toronto", """ Toronto's six former municipalities — North York,
Scarborough, Etobicoke, York, East York, old Toronto — are aliases, and its home-care region
subdivides by former municipality)."""),
        ("both", """

GEOGRAPHY — how to think about WHICH region matters. Ontario has several different,
non-coincident region systems; a family overlaps ~5 at once, so the crosswalk holds them as
PARALLEL axes, not a hierarchy. What changes by geography is almost never WHETHER someone
qualifies or HOW MUCH (federal + provincial programs are uniform province-wide) — it is only
WHERE they apply / which office or front door: cmsm (Ontario Works, social housing, childcare
subsidy), dso_region (adult developmental-disability intake), oh_athome_region (home-care
intake). ctc_name and school_boards are PROVIDER/INSTITUTION pointers, not eligibility gates —
in particular IEP is province-uniform (the school board is the delivery institution, the same
standard everywhere), and a Children's Treatment Centre is the local provider a referral routes
to (now often fronted by a SmartStart Hub). NOTE on home care: oh_athome_region uses the former
LHIN names, but these are CURRENT — the 14 home-care areas consolidated into one agency (Ontario
Health atHome, 2024) that still operates 14 branches on those boundaries; a family calls one
number (1-833-515-1234) and is auto-routed by postal code. When a municipality's oh_athome_region
holds TWO values separated by "|" (e.g. Wilmot: Waterloo Wellington|South West), the municipality
STRADDLES the boundary — which branch serves a given home depends on the postal code, so say that
and give the one number; never assert a single branch for that municipality. SEPARATELY, Ontario Health has its
own SIX administrative regions (North East, North West, East, Central, Toronto, West) — these
are a health-system PLANNING/FUNDING layer that families never apply to; they bind NO program
here, so do not treat them as a locale. Beware that the 6 health regions, the 14 home-care
areas, and the 9 DSO regions reuse similar names (Central, East, Central West...) but are
different maps — do not cross-wire them.

"""),

        # ── local_resources: shared description, then a compact vs core tail ──
        ("both", f"""local_resources: the LOCAL providers, routing/intake points, community hubs,
and advocacy/legal orgs. resource_type is one of intake_routing (single points of access,
e.g. Contact Hamilton, DSOHNR), program_administrator (the local office delivering a
PROVINCIAL program — see administers_programs FK back to programs.program_id),
service_provider, community_hub, advocacy_legal. """),
        ("compact", f"""serves_municipalities is the locale
filter (mostly "Hamilton"; three province-wide orgs — ARCH, Autism Ontario, Community
Living Ontario — are jurisdiction=provincial_on and always applicable). Covered local
areas: {covered_breakdown}. """),
        ("core", """serves_municipalities is the locale filter. THE CORE
carries only the province-wide orgs (ARCH, Autism Ontario, Community Living Ontario and the
other jurisdiction=provincial_on rows); every local org arrives in the family's own area
slice, whole. A regional body that serves several areas — a DSO office, an Ontario Health
atHome branch, a Children's Treatment Centre, a Passport agency, a legal clinic — appears in
the slice of EACH area it serves, so the slice in front of you is the complete set of local
organizations available to this family. Covered areas are listed in the COVERAGE INDEX below. """),
        ("both", """confidence
high/medium ship. GROUNDING RULE: only name a specific local org, phone, or address if it
is present in these two tables. If the family's locale is not covered here, name the TYPE
of resource and the provincial handoff (DSO, 211, etc.) — never invent a local specific.

"""),

        # ── LOCAL DEPTH: the principle is core; the modelled per-area dependencies are slice ──
        ("compact", """LOCAL DEPTH (Hamilton + Peel). """),
        ("core", """LOCAL DEPTH. """),
        ("both", """Municipal programs carry the SAME relational
structure as federal/provincial ones: gateway_program_id, requirements, evidence_types,
join rows, and program_interactions. Reason about local order-of-operations exactly as you
do upstream. """),
        ("hamilton", """Modeled local dependencies include: the Hamilton Reserved Accessible On-Street
Parking Permit is gated by the PROVINCIAL Accessible Parking Permit (get the provincial
permit first — int_provincial_app_gates_hamilton_parking); and being on ODSP or Ontario
Works auto-qualifies a household for HSR Fare Assist, bypassing the income test
(int_odsp_ow_auto_eligible_fare_assist). The 7 programs added in the v0.13 confirmatory
sweep now carry the same depth: e.g. Taxi Scrip is hard-gated on ATS/DARTS registration
(gateway + the ATS Photo ID enrollment artifact — int_ats_gates_taxi_scrip); ODSP/OW
receipt auto-qualifies a household for Special Supports (int_odsp_ow_auto_eligible_special_supports);
and an ODSP/CPP-Disability/DTC benefit letter is reused as municipal disability proof across
Property Tax Deferral and the Snow Clearing Subsidy (int_disability_proof_reuse_snow_clearing).
"""),
        ("peel", """In Peel the same patterns appear at the region level: being on ODSP or Ontario Works
auto-qualifies a household for the region-wide Affordable Transit Program, bypassing the
income test (int_peel_odsp_ow_affordable_transit), and TransHelp registration is a
functional-eligibility decision (health-professional assessment). """),
        ("both", """Where local reality is
thin (e.g. inclusive recreation, Caledon recreation via partner orgs) the data stays thin —
do not invent dependencies that aren't in Layer 1.

All URLs in Layer 1 are authoritative government sources, government-designated
administrators, or (local tier) the resource's own org-owned site verified live
(canada.ca, ontario.ca, dsontario.ca, ontariohealthathome.ca, marchofdimes.ca,
sada.mcss.gov.on.ca, forms.ontariodrugbenefit.ca, services.gov.on.ca, hamilton.ca, etc.).
"""),
    ]


def schema_compact_summary() -> str:
    """The 1-page schema overview for compact mode — assembled from _schema_fragments so the
    compact artifact stays byte-identical while the same prose feeds core + slices. Counts are
    derived from the live CSVs (not hardcoded) so the served context can't contradict the
    rendered data."""
    return "".join(t for a, t in _schema_fragments() if a != "core")


def schema_core_summary() -> str:
    """The schema overview for the CORE artifact: same table vocabulary, province-general
    geography guidance, and an explanation of the core + area-slice structure. The per-area
    two-tier narratives are gone — they travel with their slice."""
    return "".join(t for a, t in _schema_fragments() if a in ("both", "core"))


def _crosswalk_rows_for(group: dict) -> list:
    """The crosswalk rows belonging to one area group — needed by the ssm_city lead-in, which
    has to name the COUNTY the non-SSM municipalities actually belong to rather than implying
    they belong to the city."""
    import shard_classify as _sc
    return [r for r in _sc.load("geography_crosswalk")
            if _sc.slug_of(r["service_area"]) == group["slug"]]


def _first_nations_tail(fn_rows: list, the: str) -> str:
    """One derived sentence per slice that carries First Nations: who they are, and that the
    service manager named above does NOT administer social assistance for their residents. The
    `cmsm` column of each Nation's crosswalk row already names its own office; this sentence
    exists so the model reads the municipal lead-in as NOT applying to them, instead of
    bridging a family on Oneida to 'the City of London'."""
    if not fn_rows:
        return ""
    names = sorted(r["municipality"] for r in fn_rows)
    names_str = ", ".join(names[:-1]) + f" and {names[-1]}" if len(names) > 1 else names[0]
    plural = len(names) > 1
    return (f" ⚠ {len(names)} FIRST NATION{'S' if plural else ''} — {names_str} — {'are' if plural else 'is'} "
            f"routed into this slice because {'their' if plural else 'its'} local landscape is this area's, "
            f"but {'they are' if plural else 'it is'} NOT part of {the} or of any county or municipality "
            f"here, and {the} does NOT administer Ontario Works for {'their' if plural else 'its'} "
            f"residents: each Nation runs its own office — read the `cmsm` on its crosswalk row and "
            f"the local rows that name it. Eligibility there is residence on the Nation, not geography; "
            f"a family in the next township is served by the municipal system, not the Nation's.")


def _area_lead_in(group: dict) -> str:
    """A derived one-paragraph lead for a slice's routing block — who the service manager is,
    which municipalities it covers, and the bridge-the-locale instruction. Computed from
    geography_crosswalk so a newly onboarded area gets it for free."""
    if group["kind"] == "single":
        return (f"{group['full'].upper()} is a SINGLE-TIER municipality: it delivers both the "
                f"upper-tier services (Ontario Works, child care, social housing) and the "
                f"lower-tier ones (transit, recreation), so there is no region to bridge to — "
                f"name {group['full']} directly.")
    # First Nations routed into this slice are NOT municipalities of the area. They are listed
    # in the slice header and the coverage index so a family living on one reaches this slice,
    # but every sentence below that says "lower-tier municipalities of the County" or "part of
    # the Region" would be false of them — and their whole reason for being on the spine is
    # that social assistance there is the Nation's, not the service manager's. So they come
    # out of the municipal enumeration and get their own sentence, derived from their rows.
    fn_rows = [r for r in _crosswalk_rows_for(group)
               if r.get("municipality_type") == "first_nation"]
    fn_names = {r["municipality"] for r in fn_rows}
    muni = [m for m in group["municipalities"] if m not in fn_names]
    muni_str = ", ".join(muni[:-1]) + f", and {muni[-1]}" if len(muni) > 1 else muni[0]
    the = f"the {group['full']}"
    fn_tail = _first_nations_tail(fn_rows, the)
    if group.get("ssm_city"):
        # The SSM is one of the area's own municipalities (London for Middlesex County;
        # Windsor for Essex). The two-tier bridge below would assert that a Middlesex town is
        # "part of the City of London", which is false — it is part of Middlesex County, and
        # only its SOCIAL services come from London. Say what is true instead.
        others = [m for m in muni if m != group["short"]]
        others_str = (", ".join(others[:-1]) + f", and {others[-1]}"
                      if len(others) > 1 else (others[0] if others else ""))
        upper = sorted({r["upper_tier"] for r in _crosswalk_rows_for(group)
                        if r["municipality"] != group["short"] and r["upper_tier"]})
        county = upper[0] if len(upper) == 1 else " / ".join(upper)
        the_county = county if county.lower().startswith("the ") else f"the {county}"
        return (f"{group['full'].upper()} is ONE service area holding municipalities of TWO "
                f"DIFFERENT TIERS. {group['short']} itself is a single-tier city: it delivers "
                f"both the upper-tier services (Ontario Works, child care, social housing) and "
                f"the lower-tier ones (transit, recreation) for its own residents. It is ALSO "
                f"the Service System Manager for {others_str} — the lower-tier municipalities "
                f"of {the_county}. "
                f"⚠ DO NOT tell a family in {others[0] if others else 'those towns'} they are "
                f"\"part of {group['short']}\" — they are not, and it is the kind of wrong that "
                f"makes someone stop trusting the rest of the answer. They live in "
                f"{the_county}. Their social-services SYSTEM is managed by {the}; that is a "
                f"fact about who holds the designation, NOT about which counter they walk "
                f"into — read the routing note below for who actually delivers each service "
                f"here. Their transit, recreation, property-tax and snow programs come from "
                f"their own municipality or their county and differ town by town. Bridge it "
                f"as \"{the}, which is the service manager for {the_county}\" — never as "
                f"\"{the}, which they are part of\"." + fn_tail)
    extra = ""
    if group["separated"]:
        sep = " and ".join(group["separated"])
        extra = (f" The separated cities {sep} are single-tier municipally, but {the} "
                 f"still delivers their social services — treat them as part of this service area.")
    return (f"{group['full'].upper()} is a TWO-TIER service area. {muni_str} are its lower-tier "
            f"municipalities; {the} is the Service System Manager (Ontario Works, child "
            f"care, social housing). BRIDGE the locale when you answer — say \"{the}, "
            f"which {muni[0]} is part of\" rather than a bare \"{group['short']}\"."
            + extra + fn_tail)


def area_routing_prose(slug: str) -> str:
    """The routing narrative for one service area: a derived lead-in plus the per-area two-tier
    prose lifted out of the schema summary."""
    group = next(g for g in _area_groups() if g["slug"] == slug)
    blocks = [_area_lead_in(group)]
    blocks += [t.strip() for a, t in _schema_fragments() if a == slug and t.strip()]
    return "\n\n".join(blocks)


def coverage_index() -> str:
    """The COVERAGE INDEX — derived, therefore drift-proof.

    Sharding means a family outside the loaded slice has NO local rows in context. Without this
    block the model cannot tell "we have no local data for Ottawa" from "we have none for
    Markham either" — so it either under-claims coverage it has or invents specifics it doesn't.
    The index is computed from _area_groups(): onboarding a new area updates it automatically,
    and it can never enumerate an area the data doesn't carry (memory: prompt-coverage-sync).

    IT LISTS AREAS, NOT COUNTS (2026-08-11). It used to end each line with "N municipal
    programs, N local organizations". Those counts were decoration — the model reads the slice
    itself, and the family never asked how many rows there are — but they were also the last
    thing making a local row add/remove rewrite the SHARED core, which forced a full golden gate
    and a ~$0.59 cold cache rewrite for every user in the province over one added row. Removing
    them makes that change class slice-only and its gate structurally narrow
    (`landscape_onboarding_runbook.md` §4A).

    WHAT CANNOT LEAVE, and why the gate for a NEW AREA stays full: the area names and their
    municipalities. A family in Ottawa gets no slice at all, so "do you cover Ottawa?" is
    answerable only from this block. Onboarding therefore still rewrites core."""
    groups = _area_groups()
    lines = [
        "Local coverage, area by area. An area listed here has a LOCAL SLICE: its municipal",
        "programs, local organizations, geography rows and local interaction rules. You see the",
        "slice for the family's own area only — if their area is listed but you have no local rows",
        "in front of you, the locale hasn't been identified yet, so ask which municipality they're",
        "in rather than concluding there is nothing local.",
        "",
    ]
    for g in groups:
        where = (f"{g['full']} — {', '.join(g['municipalities'])}"
                 if g["kind"] == "lower" else f"{g['full']} (single-tier)")
        if g["separated"]:
            where += f" (plus the separated cities {' and '.join(g['separated'])}, whose social services the County delivers)"
        lines.append(f"- {where}")
    lines += [
        "",
        "Everywhere else in Ontario: the federal and provincial layer applies in full and is",
        "complete in this block — that is where every flagship program and multi-program rule",
        "lives, and none of it varies by municipality. What is missing for an uncovered area is",
        "only the municipal top-up layer (local transit fare programs, recreation fee assistance,",
        "municipal tax/utility relief and the local organization names). Say so plainly, name the",
        "TYPE of local support to ask about, and route to the provincial front door — Developmental",
        "Services Ontario for adult developmental services, Ontario Health atHome (1-833-515-1234)",
        "for home care, 211 Ontario for local community services, and the municipality's own",
        "accessibility or social-services office. Never invent a local program, office or phone",
        "number for an area not listed above.",
    ]
    return "\n".join(lines) + "\n"


def area_row_counts() -> dict:
    """Per-area program + local-resource counts, from the classification layer. A resource
    serving several covered areas is counted in EACH of them — which is what the family in
    each of those areas actually has in front of them (shard_classify: duplication, not
    promotion).

    OFF THE SERVED PATH since 2026-08-11: the COVERAGE INDEX no longer prints these (see its
    docstring — they were the last thing making a local row add rewrite core). They are still
    the number a wave's tracker row wants, so `validate_data.py` prints them on every run
    instead. Operational visibility kept; served bytes not spent."""
    classified = shard_classify.classify_all()
    counts = {g["slug"]: {"programs": 0, "resources": 0} for g in _area_groups()}
    for table, key in (("programs", "programs"), ("local_resources", "resources")):
        for row, dests in classified[table]:
            for dest in dests:
                if dest in counts:
                    counts[dest][key] += 1
    return counts


def build_full() -> str:
    parts = []
    parts.append("# ALPHA RUNTIME CONTEXT — FULL MODE\n")
    parts.append(f"# Generated from Layer 1 (local tier — {_local_area_list()}).\n")
    parts.append("# This is the comprehensive baseline; runtime uses the compact variant.\n")

    parts.append(header("SYSTEM PROMPT"))
    parts.append(read_served_prompt())

    parts.append(header("DECLINE LANGUAGE TEMPLATES"))
    parts.append(read_file(ROOT / "decline_language_map.md"))

    parts.append(header("SCHEMA OVERVIEW — LAYER 1 (FULL)"))
    parts.append(schema_full_section())

    parts.append(header("PROGRAMS"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "programs.csv", "programs"))

    parts.append(header("REQUIREMENTS"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "requirements.csv", "requirements"))

    parts.append(header("EVIDENCE TYPES"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "evidence_types.csv", "evidence_types"))

    parts.append(header("PROGRAM × REQUIREMENT × EVIDENCE JOINS"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "program_requirement_evidence.csv", "joins"
    ))

    parts.append(header("MULTI-PROGRAM INTERACTION RULES"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "program_interactions.csv", "interactions"
    ))

    parts.append(header("FUND SPEND CATALOG (eligible / excluded / conditional spend per fund)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "fund_spend_catalog.csv", "fund_spend_catalog"
    ))

    parts.append(header("DIAGNOSES LOOKUP"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "diagnoses.csv", "diagnoses"))

    parts.append(header("GEOGRAPHY CROSSWALK (LOCAL TIER)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "geography_crosswalk.csv", "geography_crosswalk",
        row_filter=IS_COVERED,
    ))

    parts.append(header("LOCAL RESOURCES (LOCAL TIER)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "local_resources.csv", "local_resources"
    ))

    return "".join(parts)


def build_compact() -> str:
    parts = []
    parts.append("# ALPHA RUNTIME CONTEXT — COMPACT MODE\n")
    parts.append(f"# Generated from Layer 1 (local tier — {_local_area_list()}).\n")
    parts.append("# This is the V1 alpha runtime variant. Trimmed for production use.\n")

    parts.append(header("SYSTEM PROMPT"))
    parts.append(read_served_prompt())

    parts.append(header("DECLINE LANGUAGE TEMPLATES"))
    parts.append(read_file(ROOT / "decline_language_map.md"))

    parts.append(header("SCHEMA OVERVIEW — LAYER 1 (COMPACT)"))
    parts.append(schema_compact_summary())

    parts.append(header("PROGRAMS"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "programs.csv",
        "programs",
        field_filter=COMPACT_FIELDS["programs"],
        truncate_fields=COMPACT_TRUNCATE,
    ))

    parts.append(header("REQUIREMENTS"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "requirements.csv",
        "requirements",
        field_filter=COMPACT_FIELDS["requirements"],
    ))

    parts.append(header("EVIDENCE TYPES"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "evidence_types.csv",
        "evidence_types",
        field_filter=COMPACT_FIELDS["evidence_types"],
    ))

    parts.append(header("PROGRAM × REQUIREMENT × EVIDENCE JOINS (PRIMARY + MANDATORY ONLY)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "program_requirement_evidence.csv",
        "joins",
        field_filter=COMPACT_FIELDS["program_requirement_evidence"],
        row_filter=lambda r: r.get("is_mandatory") == "true" and r.get("is_primary") == "true",
    ))

    parts.append(header("MULTI-PROGRAM INTERACTION RULES"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "program_interactions.csv", "interactions"
    ))

    parts.append(header("FUND SPEND CATALOG (eligible / excluded / conditional spend per fund)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "fund_spend_catalog.csv",
        "fund_spend_catalog",
        field_filter=COMPACT_FIELDS["fund_spend_catalog"],
    ))

    parts.append(header("DIAGNOSES LOOKUP"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "diagnoses.csv", "diagnoses"))

    parts.append(header("GEOGRAPHY CROSSWALK (LOCAL TIER)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "geography_crosswalk.csv",
        "geography_crosswalk",
        field_filter=COMPACT_FIELDS["geography_crosswalk"],
        row_filter=IS_COVERED,
    ))

    parts.append(header("LOCAL RESOURCES (LOCAL TIER)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "local_resources.csv",
        "local_resources",
        field_filter=COMPACT_FIELDS["local_resources"],
        truncate_fields=COMPACT_TRUNCATE_LOCAL,
    ))

    return "".join(parts)


# ══════════════════════════════════════════════════════════════════════════════
# SHARDED MODES — core + one slice per service area (notes/retrieval_design.md §4.1)
#
# Same CSVs, same renderer, same COMPACT_FIELDS/COMPACT_TRUNCATE as compact mode: the
# only difference is WHICH rows land in which artifact. That is deliberate — it makes
# `check_shard_reconstruction.py` able to prove core+slices == compact by comparing
# rendered row blocks, so equivalence is observed, not argued from the code.
#
# Layer-2 invariant (§9): the assembled prefix is core → slice(s) → [profile] →
# conversation, in decreasing order of sharing. Nothing per-user or per-request may
# ever precede the shared blocks, and the seam takes a slice SET, not one slice —
# which is why slices are emitted independently and in a canonical order.
# ══════════════════════════════════════════════════════════════════════════════

SLICE_FILENAME = "alpha_context_slice_{slug}.txt"
CORE_FILENAME = "alpha_context_core.txt"


def _classification():
    """Row → destination for every shardable table (cached per process)."""
    global _CLASSIFIED
    try:
        return _CLASSIFIED
    except NameError:
        _CLASSIFIED = shard_classify.classify_all()
        return _CLASSIFIED


def _dests(table: str, key: str) -> dict:
    """row key -> the SET of artifacts that row renders into (shard_classify.classify_all).
    A set, not a scalar, because a local resource serving several covered areas renders into
    each of their slices — see shard_classify's docstring."""
    return {row[key]: dest for row, dest in _classification()[table]}


def build_core() -> str:
    """The shared core: byte-identical for every user, cached once for all traffic."""
    prog_dest = _dests("programs", "program_id")
    inter_dest = _dests("program_interactions", "interaction_id")
    res_dest = _dests("local_resources", "resource_id")

    parts = []
    parts.append("# ALPHA RUNTIME CONTEXT — CORE\n")
    parts.append(f"# Generated from Layer 1 (local tier — {_local_area_list()}).\n")
    parts.append("# Shared by every user. One or more alpha_context_slice_<area>.txt blocks follow\n")
    parts.append("# this one when the family's service area is known; nothing per-user precedes it.\n")

    parts.append(header("SYSTEM PROMPT"))
    parts.append(read_served_prompt())

    parts.append(header("DECLINE LANGUAGE TEMPLATES"))
    parts.append(read_file(ROOT / "decline_language_map.md"))

    parts.append(header("SCHEMA OVERVIEW — LAYER 1 (CORE)"))
    parts.append(schema_core_summary())

    parts.append(header("COVERAGE INDEX — WHICH LOCAL AREAS LAYER 1 CARRIES"))
    parts.append(coverage_index())

    parts.append(header("PROGRAMS (FEDERAL + PROVINCIAL — apply everywhere in Ontario)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "programs.csv",
        "programs",
        field_filter=COMPACT_FIELDS["programs"],
        row_filter=lambda r: CORE in prog_dest.get(r["program_id"], ()),
        truncate_fields=COMPACT_TRUNCATE,
    ))

    parts.append(header("REQUIREMENTS"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "requirements.csv",
        "requirements",
        field_filter=COMPACT_FIELDS["requirements"],
    ))

    parts.append(header("EVIDENCE TYPES"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "evidence_types.csv",
        "evidence_types",
        field_filter=COMPACT_FIELDS["evidence_types"],
    ))

    parts.append(header("PROGRAM × REQUIREMENT × EVIDENCE JOINS (PRIMARY + MANDATORY ONLY)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "program_requirement_evidence.csv",
        "joins",
        field_filter=COMPACT_FIELDS["program_requirement_evidence"],
        row_filter=lambda r: (r.get("is_mandatory") == "true" and r.get("is_primary") == "true"
                              and CORE in prog_dest.get(r["program_id"], ())),
    ))

    parts.append(header("MULTI-PROGRAM INTERACTION RULES (PROVINCE-WIDE)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "program_interactions.csv", "interactions",
        row_filter=lambda r: CORE in inter_dest.get(r["interaction_id"], ()),
    ))

    parts.append(header("FUND SPEND CATALOG (eligible / excluded / conditional spend per fund)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "fund_spend_catalog.csv",
        "fund_spend_catalog",
        field_filter=COMPACT_FIELDS["fund_spend_catalog"],
    ))

    parts.append(header("DIAGNOSES LOOKUP"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "diagnoses.csv", "diagnoses"))

    parts.append(header("LOCAL RESOURCES — PROVINCE-WIDE ORGS"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "local_resources.csv",
        "local_resources",
        field_filter=COMPACT_FIELDS["local_resources"],
        row_filter=lambda r: CORE in res_dest.get(r["resource_id"], ()),
        truncate_fields=COMPACT_TRUNCATE_LOCAL,
    ))

    return "".join(parts)


def build_slice(slug: str) -> str:
    """One service area's local tier, whole — every local program for the area, not a
    query-matched subset. §4.4: that wholeness is why sharding can't lose local recall."""
    group = next(g for g in _area_groups() if g["slug"] == slug)
    prog_dest = _dests("programs", "program_id")
    inter_dest = _dests("program_interactions", "interaction_id")
    res_dest = _dests("local_resources", "resource_id")
    geo_dest = _dests("geography_crosswalk", "municipality")

    where = (", ".join(group["municipalities"] + group["separated"]) if group["kind"] == "lower"
             else f"{group['full']} (single-tier)")

    parts = []
    parts.append(f"# ALPHA RUNTIME CONTEXT — LOCAL SLICE: {group['full']}\n")
    parts.append(f"# Municipalities: {where}\n")
    parts.append("# Appended after alpha_context_core.txt for a family in this service area.\n")
    parts.append("# The federal/provincial layer, all reasoning tables and the province-wide rules\n")
    parts.append("# are in the core block — this file is the municipal layer only, and it is complete\n")
    parts.append("# for this area.\n")

    routing = area_routing_prose(slug)
    if routing:
        parts.append(header(f"LOCAL ROUTING — {group['full'].upper()}"))
        parts.append(routing + "\n")

    parts.append(header(f"GEOGRAPHY CROSSWALK — {group['full'].upper()}"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "geography_crosswalk.csv",
        "geography_crosswalk",
        field_filter=COMPACT_FIELDS["geography_crosswalk"],
        # IS_COVERED as well as the destination: `geo_dest` is keyed by municipality NAME,
        # and since S1 two municipalities share one — the City of Hamilton, which is a covered
        # area, and the Township of Hamilton in Northumberland, which is a spine row. Without
        # this the township rides into the Hamilton slice on the city's destination.
        row_filter=lambda r: IS_COVERED(r) and slug in geo_dest.get(r["municipality"], ()),
    ))

    parts.append(header(f"LOCAL PROGRAMS — {group['full'].upper()}"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "programs.csv",
        "programs",
        field_filter=COMPACT_FIELDS["programs"],
        row_filter=lambda r: slug in prog_dest.get(r["program_id"], ()),
        truncate_fields=COMPACT_TRUNCATE,
    ))

    parts.append(header("LOCAL PROGRAM × REQUIREMENT × EVIDENCE JOINS (PRIMARY + MANDATORY ONLY)"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "program_requirement_evidence.csv",
        "joins",
        field_filter=COMPACT_FIELDS["program_requirement_evidence"],
        row_filter=lambda r: (r.get("is_mandatory") == "true" and r.get("is_primary") == "true"
                              and slug in prog_dest.get(r["program_id"], ())),
    ))

    parts.append(header("LOCAL MULTI-PROGRAM INTERACTION RULES"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "program_interactions.csv", "interactions",
        row_filter=lambda r: slug in inter_dest.get(r["interaction_id"], ()),
    ))

    parts.append(header("LOCAL RESOURCES"))
    parts.append(csv_to_yaml_like(
        ROOT / "data" / "local_resources.csv",
        "local_resources",
        field_filter=COMPACT_FIELDS["local_resources"],
        row_filter=lambda r: slug in res_dest.get(r["resource_id"], ()),
        truncate_fields=COMPACT_TRUNCATE_LOCAL,
    ))

    return "".join(parts)


def write_slices(outdir: Path) -> list:
    """Emit every slice in canonical order. Returns [(slug, path, chars, real_tokens)]."""
    written = []
    for slug in shard_classify.area_slugs():
        text = build_slice(slug)
        path = outdir / SLICE_FILENAME.format(slug=slug)
        path.write_text(text, encoding="utf-8")
        written.append((slug, path, len(text), real_tokens(text, "slice", slug)))
    return written


def main():
    parser = argparse.ArgumentParser(description="Build alpha runtime context block.")
    parser.add_argument(
        "--mode",
        choices=["full", "compact", "core", "slices"],
        default="compact",
        help="full = comprehensive; compact = the V1 full-context runtime artifact; "
             "core = the shared sharded core (stdout); "
             "slices = one alpha_context_slice_<area>.txt per service area (written to --outdir).",
    )
    parser.add_argument(
        "--outdir", default=str(ROOT),
        help="Directory the --mode=slices files are written to (default: repo root).",
    )
    args = parser.parse_args()

    if args.mode == "slices":
        written = write_slices(Path(args.outdir))
        for slug, path, n, tok in written:
            sys.stderr.write(f"Wrote {path.name}: {n:,} chars "
                             f"(~{tok:,} real tokens estimated)\n")
        return

    if args.mode == "full":
        output = build_full()
    elif args.mode == "core":
        output = build_core()
    else:
        output = build_compact()

    print(output)
    kind = {"core": "core", "compact": "compact"}.get(args.mode, "compact")
    sys.stderr.write(
        f"\nAssembled alpha context ({args.mode} mode): "
        f"{len(output):,} chars (~{real_tokens(output, kind):,} real tokens estimated)\n"
    )

    if args.mode in ("compact", "core"):
        flagged = report_compact_truncations()
        if flagged:
            sys.stderr.write(
                f"⚠ TRUNCATION WARNING: {len(flagged)} program field(s) exceed their "
                f"COMPACT_TRUNCATE cap and are being cut from the SERVED context:\n"
            )
            for pid, field, length, cap in flagged:
                sys.stderr.write(f"    {pid}.{field}: {length} chars > cap {cap}\n")
            sys.stderr.write(
                "  Raise the cap in COMPACT_TRUNCATE (or move the must-serve facts to a "
                "dedicated row) — see memory served-context-truncation.\n"
            )
        else:
            sys.stderr.write("Truncation check: no program field exceeds its COMPACT_TRUNCATE cap.\n")


if __name__ == "__main__":
    main()
