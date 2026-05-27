#!/usr/bin/env python3
"""
Schema v0.11 / Phase E — Requirements gap audit.

Adds requirements + evidence types + join rows for previously-unmodelled
universal needs:
  - Banking / direct deposit info
  - Marital status / household composition
  - Caregiver SIN (distinct from Care Receiver SIN)
  - Custody documentation for separated parents

These weren't gaps for one program — they were gaps across many. Adding them
once and joining to every applicable program closes the loop on "what does
the program actually require from a family."

Idempotent: skips IDs already present.

Run from project root: python3 scripts/add_v011_e_requirements_audit.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# ──────────────────────────── NEW REQUIREMENTS ────────────────────────────
NEW_REQUIREMENTS = [
    {
        "requirement_id": "req_banking_direct_deposit",
        "name": "Banking / direct deposit information",
        "description": "Banking information sufficient for the administering body to pay benefits or reimbursements directly to the Care Receiver's or Person Managing Funds' account. Typically: financial institution name, branch / transit number, account number. Documented via void cheque, direct deposit form, or pre-authorized form from the bank.",
        "category": "financial",
        "relates_to_role": "care_receiver",
        "submission_frequency": "on_change",
        "delegation_allowed": "caregiver_with_authority",
        "reusable_across_programs": "true",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Universal across income-support and reimbursement programs. Federal programs use the same CRA-recorded banking info across DTC-related cascade (CDB, CDB-child, CCB, etc.). Ontario programs typically capture banking on initial application and update on change. Not a 'universal' requirement (universal means every program); applies specifically to programs that pay money to the family.",
    },
    {
        "requirement_id": "req_marital_status_household_composition",
        "name": "Marital status and household composition",
        "description": "Current marital status (single / married / common-law / separated / divorced / widowed) and household composition (who lives in the home, ages, relationships) sufficient for the program to calculate means-test eligibility, family-rate benefit amounts, and AFNI-based phase-outs.",
        "category": "demographics",
        "relates_to_role": "family_unit",
        "submission_frequency": "on_change",
        "delegation_allowed": "either",
        "reusable_across_programs": "true",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Captured implicitly via tax returns for federal programs (T1 includes spouse's information if applicable). Provincial means-tested programs (ACSD, ODSP, HVMP, Trillium) ask explicitly on the application. A change in marital status triggers recalculation across many programs (CDB couple thresholds, ODSP couple rate, etc.).",
    },
    {
        "requirement_id": "req_caregiver_sin",
        "name": "SIN of the caregiver claiming the benefit or credit",
        "description": "The Social Insurance Number of the caregiver — distinct from req_applicant_sin (Care Receiver's SIN) and req_representative_name_sin (legal representative). Required when the caregiver claims a tax credit (CCC, transferred DTC, CDB-child if receiving CCB) or appears on a means-tested application's joint household income.",
        "category": "identification",
        "relates_to_role": "caregiver",
        "submission_frequency": "once",
        "delegation_allowed": "caregiver_with_authority",
        "reusable_across_programs": "true",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Distinct from req_applicant_sin (the Care Receiver's SIN). For federal tax credits like CCC, both SINs are needed on the same return (CR as dependant, caregiver as claimant). For family-income-tested programs, spouse's SIN also gets captured in the same way.",
    },
    {
        "requirement_id": "req_custody_documentation_separated_parents",
        "name": "Custody documentation for child-side programs (separated parents)",
        "description": "Court order, separation agreement, or other documentation establishing which separated parent has legal custody and is therefore eligible to claim child-side benefits. Required only when parents are separated/divorced and one parent claims; not required for intact families.",
        "category": "legal_authority",
        "relates_to_role": "caregiver",
        "submission_frequency": "on_change",
        "delegation_allowed": "either",
        "reusable_across_programs": "true",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Conditional requirement: applies when parents are separated/divorced. For shared-custody arrangements (50/50), CCB and CDB-child are split between parents (each gets half). For sole-custody arrangements, the custodial parent claims. Child-side provincial programs (SSAH, ACSD, OAP, IEP, Healthy Smiles, Enhanced Respite) typically follow the CCB designation as default.",
    },
]

# ──────────────────────────── NEW EVIDENCE TYPES ────────────────────────────
NEW_EVIDENCE_TYPES = [
    {
        "evidence_type_id": "et_banking_information",
        "name": "Banking information for direct deposit",
        "description": "Void cheque, direct deposit form printed from online banking, or pre-authorized banking form from the financial institution. Contains institution name, branch / transit number, and account number sufficient to set up electronic payment.",
        "category": "financial",
        "form_name": "",
        "produced_by": "financial_institution",
        "produced_by_alternates": "applicant",
        "recency_typical_months": "",
        "is_enrollment_artifact": "false",
        "produced_by_enrollment_in_program_id": "",
        "family_pays_out_of_pocket": "false",
        "cost_low_cad": "",
        "cost_high_cad": "",
        "cost_mechanism": "no_cost",
        "cost_notes": "Generally free to obtain through online banking or branch.",
        "confidence": "high",
        "notes": "CRA-administered programs use the banking info on file across multiple benefits (CDB, CDB-child, CCB, GST credit, etc.); one update to CRA banking covers them all. Ontario programs typically need separate banking setup per administering body.",
    },
    {
        "evidence_type_id": "et_custody_order_or_separation_agreement",
        "name": "Custody order or separation agreement",
        "description": "Court order, custody/parenting agreement, or separation agreement documenting the legal custody and parenting arrangement for a child of separated/divorced parents.",
        "category": "legal_authority",
        "form_name": "",
        "produced_by": "legal_professional",
        "produced_by_alternates": "government_agency",
        "recency_typical_months": "",
        "is_enrollment_artifact": "false",
        "produced_by_enrollment_in_program_id": "",
        "family_pays_out_of_pocket": "true",
        "cost_low_cad": "0",
        "cost_high_cad": "5000",
        "cost_mechanism": "legal_services",
        "cost_notes": "Cost varies enormously: simple uncontested separation agreement ($300-$1,500) to contested family law proceedings ($5,000+). Self-drafted separation agreements are also valid if properly signed and witnessed.",
        "confidence": "high",
        "notes": "Once produced, the same document satisfies the custody-documentation requirement across all child-side programs.",
    },
]

# ──────────────────────────── JOIN ROWS ────────────────────────────
# Programs that pay money to families or use family-income tests
PROGRAMS_NEEDING_BANKING = [
    # Federal income/reimbursement programs
    "prog_cdb", "prog_cdb_child", "prog_cpp_d", "prog_cwb_disability",
    "prog_ei_fcb_child", "prog_ei_fcb_adult",
    "prog_csg_disability", "prog_csg_services",
    # Note: tax credits (DTC, CCC, METC, HATC, DSD) flow through tax return so banking is captured at filing time
    # Ontario provincial direct-payment programs
    "prog_odsp", "prog_acsd",
    # Ontario reimbursement-funding programs
    "prog_passport_baseline", "prog_passport_full",
    "prog_ssah", "prog_enhanced_respite", "prog_oap_core",
    "prog_hvmp", "prog_trillium_drug",
    "prog_fmhc",
]

# Programs that use AFNI / family income / household composition tests
PROGRAMS_NEEDING_MARITAL_STATUS = [
    # Federal AFNI-based
    "prog_cdb", "prog_cdb_child", "prog_cwb_disability",
    "prog_cdcp", "prog_ccc", "prog_metc",
    "prog_csg_disability",  # OSAP need-based portion
    # Ontario means-tested
    "prog_odsp", "prog_acsd", "prog_healthy_smiles",
    "prog_hvmp", "prog_trillium_drug",
    # Federal grant/bond tier
    "prog_rdsp",
]

# Programs that involve a caregiver claim or family-income test where caregiver's SIN is needed
PROGRAMS_NEEDING_CAREGIVER_SIN = [
    "prog_ccc",  # caregiver claims
    "prog_cdb_child",  # spouse's SIN for AFNI calc
    "prog_cdb",  # spouse's SIN for AFNI calc
    "prog_cdcp",  # spouse's SIN for AFNI
    "prog_metc",  # household member's SIN if claiming for them
    "prog_hatc",  # caregiver claiming for dependant
    "prog_dtc",  # supporting family member SIN when transferring credit
    "prog_rdsp",  # holder SIN when not the same as beneficiary
    "prog_ssah", "prog_acsd",  # caregiver as applicant
]

# Child-side programs where custody can matter
PROGRAMS_NEEDING_CUSTODY_DOCS = [
    "prog_cdb_child", "prog_ssah", "prog_acsd",
    "prog_oap_foundational", "prog_oap_core",
    "prog_iep", "prog_healthy_smiles", "prog_enhanced_respite",
    "prog_ohip_plus",
]


def join(prog, req, ev, mandatory, primary, applies_when_condition="", notes=""):
    return {
        "program_id": prog,
        "requirement_id": req,
        "evidence_type_id": ev,
        "is_mandatory": "true" if mandatory else "false",
        "is_primary": "true" if primary else "false",
        "recency_required_months": "",
        "applies_when_age_min": "",
        "applies_when_age_max": "",
        "applies_when_diagnosis_category": "",
        "applies_when_other_condition": applies_when_condition,
        "where_submitted": "",
        "submission_stage": "initial_application",
        "confidence": "high",
        "notes": notes,
    }


NEW_JOINS = []

for prog in PROGRAMS_NEEDING_BANKING:
    NEW_JOINS.append(join(prog, "req_banking_direct_deposit", "et_banking_information", True, True))

for prog in PROGRAMS_NEEDING_MARITAL_STATUS:
    NEW_JOINS.append(
        join(prog, "req_marital_status_household_composition", "et_cra_notice_of_assessment", True, True)
    )

for prog in PROGRAMS_NEEDING_CAREGIVER_SIN:
    NEW_JOINS.append(
        join(prog, "req_caregiver_sin", "et_sin_record", True, True,
             notes="Caregiver / claimant SIN (distinct from Care Receiver's). For tax credits the SIN appears on the caregiver's T1.")
    )

for prog in PROGRAMS_NEEDING_CUSTODY_DOCS:
    NEW_JOINS.append(
        join(prog, "req_custody_documentation_separated_parents",
             "et_custody_order_or_separation_agreement", False, True,
             applies_when_condition="Parents are separated or divorced and one parent claims",
             notes="Conditional: only required when parents are not in an intact-family situation. For intact families this requirement does not apply.")
    )


def append_csv(path: Path, new_rows, key_col):
    if not new_rows:
        return 0
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames)
        existing = {r[key_col] for r in reader}
    to_add = [r for r in new_rows if r.get(key_col) not in existing]
    if not to_add:
        return 0
    with path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        for r in to_add:
            writer.writerow(r)
    return len(to_add)


def append_join_rows(path: Path, new_rows):
    if not new_rows:
        return 0
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames)
        existing = {
            (r["program_id"], r["requirement_id"], r["evidence_type_id"])
            for r in reader
        }
    to_add = [
        r for r in new_rows
        if (r["program_id"], r["requirement_id"], r["evidence_type_id"]) not in existing
    ]
    if not to_add:
        return 0
    with path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        for r in to_add:
            writer.writerow(r)
    return len(to_add)


def main():
    n_reqs = append_csv(DATA / "requirements.csv", NEW_REQUIREMENTS, "requirement_id")
    n_evs = append_csv(DATA / "evidence_types.csv", NEW_EVIDENCE_TYPES, "evidence_type_id")
    n_joins = append_join_rows(DATA / "program_requirement_evidence.csv", NEW_JOINS)
    print(f"Added: {n_reqs} requirements, {n_evs} evidence types, {n_joins} join rows.")


if __name__ == "__main__":
    main()
