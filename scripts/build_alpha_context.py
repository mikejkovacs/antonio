#!/usr/bin/env python3
"""
Assembles the alpha runtime context block from Layer 1 + supporting docs.

Reads:
  - alpha_system_prompt.md
  - decline_language_map.md
  - schema.md (truncated to Layer 1 section)
  - data/programs.csv
  - data/requirements.csv
  - data/evidence_types.csv
  - data/program_requirement_evidence.csv
  - data/program_interactions.csv
  - data/diagnoses.csv

Writes:
  - alpha_context.txt (stdout by default) — single text artifact ready to prepend
    to any alpha conversation.

Usage:
  python3 scripts/build_alpha_context.py > /tmp/alpha_context.txt

Rebuild this any time Layer 1 changes.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def header(title: str) -> str:
    return f"\n\n{'=' * 78}\n{title}\n{'=' * 78}\n\n"


def read_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def csv_to_yaml_like(path: Path, label: str) -> str:
    """Render a CSV as a YAML-like block. Each row becomes a labeled stanza."""
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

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
        for col, val in row.items():
            if val:  # Skip empty fields
                out_lines.append(f"  {col}: {val}")
        out_lines.append("")
    return "\n".join(out_lines)


def schema_layer_one_section() -> str:
    """Read schema.md and truncate to just the Layer 1 section."""
    schema = read_file(ROOT / "schema.md")
    # Layer 2 starts at "## Conventions for Layer Two"
    marker = "## Conventions for Layer Two"
    idx = schema.find(marker)
    if idx == -1:
        return schema
    return schema[:idx].rstrip() + "\n\n[Layer 2 schema sections omitted — not used at runtime in V1.]\n"


def main() -> None:
    parts = []

    parts.append("# ALPHA RUNTIME CONTEXT — V1\n")
    parts.append("# Generated from Layer 1 v0.11 + supporting documents.\n")
    parts.append("# Layer 1 last verified: 2026-05-27.\n")

    parts.append(header("SYSTEM PROMPT"))
    parts.append(read_file(ROOT / "alpha_system_prompt.md"))

    parts.append(header("DECLINE LANGUAGE TEMPLATES"))
    parts.append(read_file(ROOT / "decline_language_map.md"))

    parts.append(header("SCHEMA OVERVIEW — LAYER 1"))
    parts.append(schema_layer_one_section())

    parts.append(header("PROGRAMS"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "programs.csv", "programs"))

    parts.append(header("REQUIREMENTS"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "requirements.csv", "requirements"))

    parts.append(header("EVIDENCE TYPES"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "evidence_types.csv", "evidence_types"))

    parts.append(header("PROGRAM × REQUIREMENT × EVIDENCE JOINS"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "program_requirement_evidence.csv", "joins"))

    parts.append(header("MULTI-PROGRAM INTERACTION RULES"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "program_interactions.csv", "interactions"))

    parts.append(header("DIAGNOSES LOOKUP"))
    parts.append(csv_to_yaml_like(ROOT / "data" / "diagnoses.csv", "diagnoses"))

    output = "".join(parts)
    # Print to stdout so caller can redirect
    print(output)
    # Also print stats to stderr
    sys.stderr.write(f"\nAssembled alpha context: {len(output):,} chars (~{len(output)//4:,} tokens estimated)\n")


if __name__ == "__main__":
    main()
