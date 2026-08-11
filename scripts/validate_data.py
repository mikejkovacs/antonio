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
SIZE_FAIL_SLICE_TOKENS = 50_000   # reopens per-query retrieval inside an area
SIZE_WARN_SLICE_TOKENS = 45_000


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
    core_tok = bac.real_tokens(core_text, "core")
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
        n = bac.real_tokens(bac.build_slice(slug), "slice")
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

    # --- sharding: classification totality + slice-size drift ---
    shard_lines = check_shard_classification()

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
