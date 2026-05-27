#!/usr/bin/env python3
"""
Assembles the alpha runtime context block from Layer 1 + supporting docs.

Two modes:
  --mode=full    Comprehensive dump of everything in Layer 1 (~112K tokens).
                 Reference baseline; used for design audits and future scaling.
  --mode=compact V1 alpha runtime version (~52K tokens). Trims verbose internal
                 fields the runtime doesn't need. Used by run_golden_tests.py
                 and the eventual alpha runtime.

Usage:
  python3 scripts/build_alpha_context.py --mode=full    > alpha_context_full.txt
  python3 scripts/build_alpha_context.py --mode=compact > alpha_context_compact.txt

Rebuild both whenever Layer 1 changes; commit both to the repo as snapshots
of "what the alpha sees at this schema version."
"""
import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Fields per table to include in COMPACT mode.
# "full" mode includes everything by setting field_filter=None.
COMPACT_FIELDS = {
    "programs": [
        "program_id", "name", "short_name", "plain_language_summary",
        "jurisdiction", "administering_body", "program_type", "acquisition_model",
        "age_min", "age_max", "gateway_program_id", "is_gateway",
        "is_means_tested", "means_tested_on", "eligible_diagnosis_categories",
        "diagnosis_gate_notes",
        "typical_annual_value_low", "typical_annual_value_high",
        "typical_annual_value_notes",
        "application_lifecycle", "renewal_interval_years",
        "overview_url", "amount_url", "eligibility_url", "apply_url", "contact_url",
        "last_verified_date", "confidence",
        # `legislation_reference` and `notes` excluded in compact mode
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
    # Interactions and diagnoses keep all fields in compact mode — they're
    # already small and every field is reasoning-relevant.
}

# Long-text fields we truncate aggressively in compact mode.
COMPACT_TRUNCATE = {
    "diagnosis_gate_notes": 400,
    "typical_annual_value_notes": 350,
}


def header(title: str) -> str:
    return f"\n\n{'=' * 78}\n{title}\n{'=' * 78}\n\n"


def read_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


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
        else:
            row_label = next(iter(row.values()))

        out_lines.append(f"--- {row_label}")
        cols_to_iter = field_filter if field_filter else list(row.keys())
        for col in cols_to_iter:
            if col not in row:
                continue
            val = row[col]
            if not val:  # Skip empty fields
                continue
            if truncate_fields and col in truncate_fields:
                val = truncate_field(val, truncate_fields[col])
            out_lines.append(f"  {col}: {val}")
        out_lines.append("")
    return "\n".join(out_lines)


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


def schema_compact_summary() -> str:
    """A 1-page schema overview for compact mode."""
    return """Layer 1 (schema v0.11) consists of six tables. Use these to reason about programs.

programs (38 rows): one row per government program or legal mechanism.
  Key fields: program_id, name, plain_language_summary, jurisdiction (federal/provincial_on),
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

requirements (55 rows): one row per kind of info or action programs ask for.
  Identification, demographics, financial, proof_of_disability, functional_assessment,
  professional_certification, legal_authority, application_action, consent,
  historical_documentation. Relates to care_receiver / caregiver / both / family_unit.

evidence_types (50 rows): kinds of artifacts that satisfy requirements.
  Examples: et_t2201_part_b (DTC practitioner form), et_dso_eligibility_letter,
  et_psychoed_assessment, et_cra_notice_of_assessment, et_henson_trust_deed.
  Some are enrollment artifacts (produced by completing enrollment in another program).
  Cost info per artifact (e.g. T2201 fees, psychoed cost).

program_requirement_evidence joins: which programs ask for which requirements and which
  evidence types satisfy. is_primary indicates the main satisfying artifact.

program_interactions (52 rows): the multi-program rules. cascades (DTC unlocks RDSP/CDB/etc.),
  bypasses (DSO letter bypasses ODSP DDP), exemptions (RDSP balance exempt from ODSP asset
  test; CDB doesn't claw back from ODSP), clawbacks (RDSP 10-year AHA), calculation_rule
  (phase-outs, thresholds), re_verification_triggers (age-18 transition density),
  evidence_reuse (psychoed assessment satisfies multiple programs).

diagnoses (26 rows): vocabulary bridge mapping common diagnosis names to the
  eligible_diagnosis_categories enum. Critical limit: diagnosis maps to category, but
  category alone does NOT determine eligibility — every program has a functional gate
  in diagnosis_gate_notes that must be evaluated.

All URLs in Layer 1 are authoritative government sources or government-designated
administrators (canada.ca, ontario.ca, dsontario.ca, ontariohealthathome.ca,
marchofdimes.ca, sada.mcss.gov.on.ca, forms.ontariodrugbenefit.ca, services.gov.on.ca).
"""


def build_full() -> str:
    parts = []
    parts.append("# ALPHA RUNTIME CONTEXT — FULL MODE\n")
    parts.append("# Generated from Layer 1 v0.11. Last verified: 2026-05-27.\n")
    parts.append("# This is the comprehensive baseline; runtime uses the compact variant.\n")

    parts.append(header("SYSTEM PROMPT"))
    parts.append(read_file(ROOT / "alpha_system_prompt.md"))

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

    parts.append(header("DIAGNOSES LOOKUP"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "diagnoses.csv", "diagnoses"))

    return "".join(parts)


def build_compact() -> str:
    parts = []
    parts.append("# ALPHA RUNTIME CONTEXT — COMPACT MODE\n")
    parts.append("# Generated from Layer 1 v0.11. Last verified: 2026-05-27.\n")
    parts.append("# This is the V1 alpha runtime variant. Trimmed for production use.\n")

    parts.append(header("SYSTEM PROMPT"))
    parts.append(read_file(ROOT / "alpha_system_prompt.md"))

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

    parts.append(header("DIAGNOSES LOOKUP"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "diagnoses.csv", "diagnoses"))

    return "".join(parts)


def main():
    parser = argparse.ArgumentParser(description="Build alpha runtime context block.")
    parser.add_argument(
        "--mode",
        choices=["full", "compact"],
        default="compact",
        help="full = comprehensive (~112K tokens); compact = V1 alpha runtime (~52K tokens).",
    )
    args = parser.parse_args()

    if args.mode == "full":
        output = build_full()
    else:
        output = build_compact()

    print(output)
    sys.stderr.write(
        f"\nAssembled alpha context ({args.mode} mode): "
        f"{len(output):,} chars (~{len(output)//4:,} tokens estimated)\n"
    )


if __name__ == "__main__":
    main()
