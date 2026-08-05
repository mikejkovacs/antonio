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
import sys
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"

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
    unique("geography_crosswalk", geo, "municipality")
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
    RECOGNIZED_NON_CA = {"eclaim.passportone.com", "peelregion.my.site.com"}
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
        for w in warnings:
            print(f"  ! {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
