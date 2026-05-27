#!/usr/bin/env python3
"""
Validates the four source CSVs and generates the two derived matrix views.
Reads from ../data/, writes to ../views/.
Run as: python scripts/build_views.py
"""

import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent.parent
DATA = ROOT / "data"
VIEWS = ROOT / "views"

def load_csv(filename):
    rows = []
    with open(DATA / filename, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

def validate(programs, requirements, evidence_types, pre, interactions):
    """Sanity checks across the five source tables."""
    errors = []
    program_ids = {p["program_id"] for p in programs}
    requirement_ids = {r["requirement_id"] for r in requirements}
    evidence_type_ids = {e["evidence_type_id"] for e in evidence_types}

    # Require the five typed URL columns on every program (schema v0.10).
    # Per convention, when one page serves multiple intents the same URL
    # repeats across columns — no nulls allowed.
    typed_url_columns = (
        "overview_url",
        "amount_url",
        "eligibility_url",
        "apply_url",
        "contact_url",
    )
    for p in programs:
        for col in typed_url_columns:
            if not p.get(col, "").strip():
                errors.append(
                    f"Program {p['program_id']} missing required URL column: {col}"
                )

    for row in pre:
        if row["program_id"] not in program_ids:
            errors.append(f"PRE row references unknown program_id: {row['program_id']}")
        if row["requirement_id"] not in requirement_ids:
            errors.append(f"PRE row references unknown requirement_id: {row['requirement_id']}")
        if row["evidence_type_id"] not in evidence_type_ids:
            errors.append(f"PRE row references unknown evidence_type_id: {row['evidence_type_id']}")

    # Check that enrollment-artifact evidence types reference real programs
    for et in evidence_types:
        if et["is_enrollment_artifact"] == "true" and et["produced_by_enrollment_in_program_id"]:
            if et["produced_by_enrollment_in_program_id"] not in program_ids:
                errors.append(
                    f"Evidence type {et['evidence_type_id']} marks is_enrollment_artifact=true "
                    f"but produced_by_enrollment_in_program_id ({et['produced_by_enrollment_in_program_id']}) "
                    f"does not exist in programs table"
                )

    # Check is_mandatory consistency: all rows for the same (program, requirement) pair should
    # have the same is_mandatory value, because mandatoriness is a property of the pair, not the evidence type
    pair_mandatory = defaultdict(set)
    for row in pre:
        key = (row["program_id"], row["requirement_id"])
        pair_mandatory[key].add(row["is_mandatory"])
    for key, values in pair_mandatory.items():
        if len(values) > 1:
            errors.append(
                f"Inconsistent is_mandatory for ({key[0]}, {key[1]}): {values}. "
                f"All rows for the same program-requirement pair must agree."
            )

    # Check that program_interactions references valid program_ids
    for row in interactions:
        involved = row.get("programs_involved", "")
        if involved:
            for pid in involved.split("|"):
                pid = pid.strip()
                if pid and pid not in program_ids:
                    errors.append(
                        f"Interaction {row['interaction_id']} references unknown program_id: {pid}"
                    )

    return errors


def build_program_requirements_matrix(programs, requirements, pre):
    """Programs as columns, Requirements as rows. Cell = M (mandatory) / M* (conditional) / O (optional) / empty."""
    # Collect, for each (program, requirement), one summary cell
    cell = {}
    for row in pre:
        key = (row["program_id"], row["requirement_id"])
        is_mand = row["is_mandatory"] == "true"
        # Conditional if any applies_when_* field is set on any of the rows for this pair
        is_conditional = any([
            row.get("applies_when_age_min"),
            row.get("applies_when_age_max"),
            row.get("applies_when_diagnosis_category"),
            row.get("applies_when_other_condition"),
        ])
        marker = "M" if is_mand else "O"
        if is_conditional:
            marker = "M*" if is_mand else "O*"
        # If multiple rows for the same pair, take the strongest marker
        if key in cell and cell[key] == "M":
            continue
        cell[key] = marker

    program_ids = [p["program_id"] for p in programs]
    requirement_rows = []
    for req in requirements:
        row = {"requirement_id": req["requirement_id"], "name": req["name"], "category": req["category"]}
        program_count = 0
        for pid in program_ids:
            value = cell.get((pid, req["requirement_id"]), "")
            row[pid] = value
            if value:
                program_count += 1
        row["program_count"] = program_count
        requirement_rows.append(row)

    requirement_rows.sort(key=lambda r: -r["program_count"])
    return requirement_rows, program_ids


def build_requirement_evidence_matrix(requirements, evidence_types, pre):
    """Evidence Types as rows, Requirements as columns. Cell = P (primary) / A (alternate) / empty."""
    cell = {}
    for row in pre:
        key = (row["requirement_id"], row["evidence_type_id"])
        is_primary = row["is_primary"] == "true"
        marker = "P" if is_primary else "A"
        if key in cell and cell[key] == "P":
            continue
        cell[key] = marker

    requirement_ids = [r["requirement_id"] for r in requirements]
    evidence_rows = []
    for et in evidence_types:
        row = {"evidence_type_id": et["evidence_type_id"], "name": et["name"], "category": et["category"]}
        requirement_count = 0
        for rid in requirement_ids:
            value = cell.get((rid, et["evidence_type_id"]), "")
            row[rid] = value
            if value:
                requirement_count += 1
        row["requirement_count"] = requirement_count
        evidence_rows.append(row)

    evidence_rows.sort(key=lambda r: -r["requirement_count"])
    return evidence_rows, requirement_ids


def write_matrix(rows, columns_keys, columns_human, filename, label_keys):
    """Write a matrix CSV. label_keys = list of (key, human) tuples that come before the matrix columns."""
    VIEWS.mkdir(exist_ok=True)
    with open(VIEWS / filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        header = [h for _, h in label_keys] + columns_human + ["count"]
        writer.writerow(header)
        for row in rows:
            line = [row[k] for k, _ in label_keys]
            for ck in columns_keys:
                line.append(row.get(ck, ""))
            # last key in row that holds the count
            count_key = "program_count" if "program_count" in row else "requirement_count"
            line.append(row[count_key])
            writer.writerow(line)


def main():
    programs = load_csv("programs.csv")
    requirements = load_csv("requirements.csv")
    evidence_types = load_csv("evidence_types.csv")
    pre = load_csv("program_requirement_evidence.csv")
    interactions = load_csv("program_interactions.csv")

    print(f"Loaded: {len(programs)} programs, {len(requirements)} requirements, "
          f"{len(evidence_types)} evidence types, {len(pre)} program_requirement_evidence rows, "
          f"{len(interactions)} program_interactions rows.")

    errors = validate(programs, requirements, evidence_types, pre, interactions)
    if errors:
        print(f"\nVALIDATION ERRORS ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
    else:
        print("\nValidation: PASS")

    # Build matrix 1: programs x requirements
    pr_rows, program_ids = build_program_requirements_matrix(programs, requirements, pre)
    write_matrix(
        pr_rows,
        columns_keys=program_ids,
        columns_human=program_ids,
        filename="program_requirements_matrix.csv",
        label_keys=[("requirement_id", "requirement_id"), ("name", "name"), ("category", "category")],
    )
    print(f"\nWrote program_requirements_matrix.csv ({len(pr_rows)} requirement rows × {len(program_ids)} program cols)")

    # Build matrix 2: evidence_types x requirements
    re_rows, requirement_ids = build_requirement_evidence_matrix(requirements, evidence_types, pre)
    write_matrix(
        re_rows,
        columns_keys=requirement_ids,
        columns_human=requirement_ids,
        filename="requirement_evidence_matrix.csv",
        label_keys=[("evidence_type_id", "evidence_type_id"), ("name", "name"), ("category", "category")],
    )
    print(f"Wrote requirement_evidence_matrix.csv ({len(re_rows)} evidence rows × {len(requirement_ids)} requirement cols)")

    # Print a short summary
    print("\n=== Overlap summary ===")
    print("\nRequirements ranked by how many programs reference them (highest first):")
    for row in pr_rows[:10]:
        print(f"  {row['program_count']:3d}  {row['requirement_id']:40s} {row['name']}")

    print("\nEvidence Types ranked by how many Requirements they can satisfy:")
    for row in re_rows[:10]:
        print(f"  {row['requirement_count']:3d}  {row['evidence_type_id']:40s} {row['name']}")


if __name__ == "__main__":
    main()
