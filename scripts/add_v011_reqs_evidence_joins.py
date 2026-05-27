#!/usr/bin/env python3
"""
Schema v0.11 — extend requirements, evidence_types, program_requirement_evidence,
and program_interactions for the 13 new programs added to programs.csv.

Adds:
- 10 new requirements
- 9 new evidence types
- ~80 program_requirement_evidence join rows
- 7 new program_interactions

Idempotent: skips any IDs that already exist.

Run from project root: python3 scripts/add_v011_reqs_evidence_joins.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

VERIFIED_DATE = "2026-05-27"

# ──────────────────────────── NEW REQUIREMENTS ────────────────────────────
NEW_REQUIREMENTS = [
    {
        "requirement_id": "req_no_other_drug_coverage",
        "name": "Declaration of no other drug coverage",
        "description": "Declaration that the Care Receiver does not have access to private drug insurance or another government drug program. Required by Ontario drug programs that backstop the uninsured (OHIP+, Trillium).",
        "category": "application_action",
        "relates_to_role": "care_receiver",
        "submission_frequency": "annual",
        "delegation_allowed": "either",
        "reusable_across_programs": "true",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Parallel to req_no_other_dental_coverage. Trillium asks at application; OHIP+ effectively excludes when a private plan is detected via pharmacy adjudication.",
    },
    {
        "requirement_id": "req_specialist_medical_certificate_critical",
        "name": "Specialist medical certificate of critical illness or injury",
        "description": "A medical certificate from a specialist physician (or nurse practitioner) confirming the Care Receiver is critically ill or injured — significant change from baseline, life-threatening risk within 26 weeks. Required by EI Family Caregiver Benefits.",
        "category": "professional_certification",
        "relates_to_role": "care_receiver",
        "submission_frequency": "per_application",
        "delegation_allowed": "either",
        "reusable_across_programs": "false",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Specific to EI FCB (child + adult). Not satisfied by general DTC / ODSP / DSO disability proofs — the critical-illness gate is acute, not chronic.",
    },
    {
        "requirement_id": "req_ei_insurable_hours",
        "name": "EI insurable employment hours (caregiver)",
        "description": "Caregiver applying for EI benefits must have accumulated 600+ hours of insurable employment in the qualifying period (typically 52 weeks prior to application). Documented via the Record of Employment (ROE) and Service Canada records.",
        "category": "historical_documentation",
        "relates_to_role": "caregiver",
        "submission_frequency": "per_application",
        "delegation_allowed": "either",
        "reusable_across_programs": "false",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Specific to EI Family Caregiver Benefits. Most lifelong-caregiver parents who are out of the workforce will not meet this; relevant only when the caregiver is currently working.",
    },
    {
        "requirement_id": "req_post_secondary_enrollment",
        "name": "Enrolment in designated post-secondary program",
        "description": "Confirmation of enrolment (full-time or part-time) in a Canadian post-secondary institution designated for federal student aid purposes. Required by Canada Student Grants for Students with Permanent Disabilities.",
        "category": "application_action",
        "relates_to_role": "care_receiver",
        "submission_frequency": "annual",
        "delegation_allowed": "either",
        "reusable_across_programs": "false",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Specific to CSG-PD and CSG-SE. In Ontario, captured via the OSAP application; the educational institution confirms enrolment directly to OSAP.",
    },
    {
        "requirement_id": "req_permanent_disability_documentation_education",
        "name": "Permanent disability documentation (student aid context)",
        "description": "Medical or assessment documentation confirming a permanent disability that restricts the student's ability to perform daily activities at the post-secondary level. Accepted forms include T2201 DTC approval, psychoeducational assessment, or a permanent-disability verification form completed by a regulated health professional.",
        "category": "proof_of_disability",
        "relates_to_role": "care_receiver",
        "submission_frequency": "once",
        "delegation_allowed": "either",
        "reusable_across_programs": "true",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Specific to CSG-PD and CSG-SE. Granular because the student-aid disability test is its own gate, though the artifacts accepted overlap heavily with DTC / DSO evidence.",
    },
    {
        "requirement_id": "req_vehicle_modification_documentation",
        "name": "Documentation of vehicle modification expenses",
        "description": "Receipts and invoices documenting modifications made to a motor vehicle to accommodate a person with a disability (wheelchair-accessible features, auxiliary driving controls). Also documents that the modifications were performed for an eligible disabled person.",
        "category": "financial",
        "relates_to_role": "family_unit",
        "submission_frequency": "once",
        "delegation_allowed": "either",
        "reusable_across_programs": "false",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Specific to GST/HST Specially-Equipped Motor Vehicle Rebate. Submitted with Form GST518. Application must be filed within 4 years of GST/HST being paid.",
    },
    {
        "requirement_id": "req_ot_modification_assessment",
        "name": "Occupational therapist assessment of modification needs",
        "description": "Assessment by a licensed occupational therapist describing the Care Receiver's mobility-related functional limitations and recommending specific home and/or vehicle modifications that would address them. Required by HVMP.",
        "category": "functional_assessment",
        "relates_to_role": "care_receiver",
        "submission_frequency": "per_application",
        "delegation_allowed": "either",
        "reusable_across_programs": "false",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Specific to HVMP. The OT assessment shapes the modification scope; HVMP funds only what the OT recommends as necessary.",
    },
    {
        "requirement_id": "req_capacity_to_grant_poa",
        "name": "Capacity to grant power of attorney",
        "description": "The Care Receiver, at the time of signing, must understand the nature and effect of granting a power of attorney (POA). The standard for capacity to grant POA is intentionally lower than the standard for capacity to manage one's own affairs — many adults with significant intellectual disability can still execute a valid POA with proper support and explanation.",
        "category": "legal_authority",
        "relates_to_role": "care_receiver",
        "submission_frequency": "once",
        "delegation_allowed": "care_receiver_only",
        "reusable_across_programs": "false",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Specific to SDA POA path. The capacity test is decision-specific (POA for Personal Care vs. POA for Property may be answered differently for the same person). Capacity is presumed unless rebutted; in practice a lawyer's certification of capacity is the standard documentation.",
    },
    {
        "requirement_id": "req_guardianship_court_application",
        "name": "Guardianship court application and capacity assessment",
        "description": "Court application for guardianship of person and/or property under the Substitute Decisions Act, supported by a capacity assessment by a qualified Capacity Assessor (an OPGT-trained professional). Required when the Care Receiver cannot validly grant a POA.",
        "category": "legal_authority",
        "relates_to_role": "caregiver",
        "submission_frequency": "once",
        "delegation_allowed": "caregiver_with_authority",
        "reusable_across_programs": "false",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Specific to SDA guardianship path. Court application typically requires a lawyer; total cost often $2,500-$10,000+. Capacity Assessor is a Crown-trained professional separate from the lawyer.",
    },
    {
        "requirement_id": "req_substantial_barrier_to_employment",
        "name": "Documentation of substantial barrier to competitive employment",
        "description": "Verification of Disability/Impairment form completed by an approved health care professional, confirming the disability/impairment creates a substantial barrier to competitive employment. Required by ODSP Employment Supports unless the applicant is already on ODSP Income Support.",
        "category": "proof_of_disability",
        "relates_to_role": "care_receiver",
        "submission_frequency": "once",
        "delegation_allowed": "care_receiver_only",
        "reusable_across_programs": "false",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Specific to ODSP Employment Supports. Distinct from req_proof_of_substantial_disability (ODSP Income Support gate): the Employment Supports gate focuses specifically on the employability impact, not on inability to support oneself overall.",
    },
    {
        "requirement_id": "req_ontario_health_athome_care_plan",
        "name": "Ontario Health atHome plan of service",
        "description": "An approved plan of service developed by Ontario Health atHome's care coordinator, setting out the patient's home-care needs in hours of nursing / PSW / other services. Required for Family-Managed Home Care and for traditional home care.",
        "category": "application_action",
        "relates_to_role": "care_receiver",
        "submission_frequency": "annual",
        "delegation_allowed": "caregiver_with_authority",
        "reusable_across_programs": "false",
        "is_universal": "false",
        "confidence": "high",
        "notes": "Specific to FMHC. The plan of service defines what FMHC funds; revised at least annually as needs change.",
    },
]

# ──────────────────────────── NEW EVIDENCE TYPES ────────────────────────────
NEW_EVIDENCE_TYPES = [
    {
        "evidence_type_id": "et_ei_specialist_certificate",
        "name": "EI specialist medical certificate (critical illness)",
        "description": "Medical certificate completed by a specialist physician (or nurse practitioner in some cases) on the Service Canada form, attesting that the Care Receiver is critically ill or injured for EI Family Caregiver Benefit purposes.",
        "category": "professional_certification",
        "form_name": "Medical Certificate for Employment Insurance Family Caregiver Benefits",
        "produced_by": "medical_doctor",
        "produced_by_alternates": "nurse_practitioner",
        "recency_typical_months": "12",
        "is_enrollment_artifact": "false",
        "produced_by_enrollment_in_program_id": "",
        "family_pays_out_of_pocket": "true",
        "cost_low_cad": "50",
        "cost_high_cad": "200",
        "cost_mechanism": "uninsured_paperwork",
        "cost_notes": "Doctor's fee for completing the form; sometimes covered by OHIP for hospitalized patients.",
        "confidence": "high",
        "notes": "Distinct from T2201: not interchangeable; this is acute critical-illness certification, not chronic disability.",
    },
    {
        "evidence_type_id": "et_record_of_employment",
        "name": "Record of Employment (ROE)",
        "description": "Employer-issued document detailing the caregiver's recent employment history (hours, earnings, reason for separation) used by Service Canada to assess EI eligibility.",
        "category": "historical_documentation",
        "form_name": "ROE Form",
        "produced_by": "government_agency",
        "produced_by_alternates": "",
        "recency_typical_months": "3",
        "is_enrollment_artifact": "false",
        "produced_by_enrollment_in_program_id": "",
        "family_pays_out_of_pocket": "false",
        "cost_low_cad": "",
        "cost_high_cad": "",
        "cost_mechanism": "no_cost",
        "cost_notes": "Employer must issue; no fee.",
        "confidence": "high",
        "notes": "Most ROEs are now filed electronically directly to Service Canada by the employer; the caregiver doesn't need to handle the paper anymore.",
    },
    {
        "evidence_type_id": "et_osap_application_form",
        "name": "OSAP application",
        "description": "Ontario Student Assistance Program application; the conduit through which Ontario students apply for both Ontario and federal student aid including the Canada Student Grants for Students with Permanent Disabilities.",
        "category": "application_action",
        "form_name": "OSAP Application",
        "produced_by": "applicant",
        "produced_by_alternates": "",
        "recency_typical_months": "12",
        "is_enrollment_artifact": "false",
        "produced_by_enrollment_in_program_id": "",
        "family_pays_out_of_pocket": "false",
        "cost_low_cad": "",
        "cost_high_cad": "",
        "cost_mechanism": "no_cost",
        "cost_notes": "No application fee.",
        "confidence": "high",
        "notes": "OSAP is annual; permanent-disability status flag, once set, carries forward without re-documentation in subsequent years.",
    },
    {
        "evidence_type_id": "et_ot_assessment_hvmp",
        "name": "Occupational therapist assessment for HVMP",
        "description": "Written assessment by a licensed occupational therapist describing the Care Receiver's mobility-related functional limitations and recommending specific home/vehicle modifications. Used as the primary recommendation document for HVMP applications.",
        "category": "functional_assessment",
        "form_name": "",
        "produced_by": "occupational_therapist",
        "produced_by_alternates": "",
        "recency_typical_months": "12",
        "is_enrollment_artifact": "false",
        "produced_by_enrollment_in_program_id": "",
        "family_pays_out_of_pocket": "true",
        "cost_low_cad": "200",
        "cost_high_cad": "1500",
        "cost_mechanism": "private_assessment",
        "cost_notes": "OT in private practice; some OHIP-funded routes available through community care or hospitals.",
        "confidence": "medium",
        "notes": "HVMP requires a complete recommendation including modification details, suppliers, and quoted costs.",
    },
    # et_power_of_attorney_personal_care already exists in evidence_types.csv; not re-added.
    {
        "evidence_type_id": "et_poa_property",
        "name": "Continuing Power of Attorney for Property",
        "description": "Signed and witnessed POA document under Ontario's Substitute Decisions Act, appointing one or more attorneys to make property and financial decisions for the grantor. 'Continuing' means it survives the grantor's later incapacity.",
        "category": "legal_authority",
        "form_name": "Continuing Power of Attorney for Property",
        "produced_by": "legal_professional",
        "produced_by_alternates": "applicant",
        "recency_typical_months": "",
        "is_enrollment_artifact": "true",
        "produced_by_enrollment_in_program_id": "prog_sda_legal",
        "family_pays_out_of_pocket": "true",
        "cost_low_cad": "0",
        "cost_high_cad": "800",
        "cost_mechanism": "legal_services",
        "cost_notes": "Same cost structure as POA Personal Care.",
        "confidence": "high",
        "notes": "Distinct document from POA Personal Care; many people execute both at the same time.",
    },
    {
        "evidence_type_id": "et_guardianship_order",
        "name": "Court-issued guardianship order",
        "description": "Ontario Superior Court order appointing a guardian of person and/or guardian of property for an adult lacking capacity. Includes the scope of the guardian's authority and any reporting requirements.",
        "category": "legal_authority",
        "form_name": "",
        "produced_by": "government_agency",
        "produced_by_alternates": "",
        "recency_typical_months": "",
        "is_enrollment_artifact": "true",
        "produced_by_enrollment_in_program_id": "prog_sda_legal",
        "family_pays_out_of_pocket": "true",
        "cost_low_cad": "2500",
        "cost_high_cad": "10000",
        "cost_mechanism": "legal_services",
        "cost_notes": "Court application typically requires a lawyer; total legal fees $2,500-$10,000+ plus court filing fees. Public Guardian and Trustee available as guardian of last resort.",
        "confidence": "high",
        "notes": "Issued after court hearing; involves capacity assessment by Crown-trained assessor. Ongoing reporting to Public Guardian and Trustee typically required.",
    },
    {
        "evidence_type_id": "et_ohah_care_plan",
        "name": "Ontario Health atHome plan of service",
        "description": "Care coordinator-developed plan of service from Ontario Health atHome (formerly Local Health Integration Networks), specifying the Care Receiver's home-care needs in hours of nursing, PSW, and other services.",
        "category": "application_action",
        "form_name": "",
        "produced_by": "government_agency",
        "produced_by_alternates": "",
        "recency_typical_months": "12",
        "is_enrollment_artifact": "true",
        "produced_by_enrollment_in_program_id": "prog_fmhc",
        "family_pays_out_of_pocket": "false",
        "cost_low_cad": "",
        "cost_high_cad": "",
        "cost_mechanism": "no_cost",
        "cost_notes": "Developed by OH@H care coordinator at no cost.",
        "confidence": "high",
        "notes": "The plan defines what FMHC funds. Revised at least annually as needs change.",
    },
    {
        "evidence_type_id": "et_odsp_es_verification_disability",
        "name": "ODSP Employment Supports Verification of Disability/Impairment form",
        "description": "ODSP Employment Supports-specific form completed by an approved health care professional, describing the applicant's disability/impairment and explaining how it impacts their ability to find and keep work.",
        "category": "professional_certification",
        "form_name": "Verification of Disability/Impairment",
        "produced_by": "medical_doctor",
        "produced_by_alternates": "nurse_practitioner|psychologist|occupational_therapist|physiotherapist",
        "recency_typical_months": "24",
        "is_enrollment_artifact": "false",
        "produced_by_enrollment_in_program_id": "",
        "family_pays_out_of_pocket": "true",
        "cost_low_cad": "0",
        "cost_high_cad": "200",
        "cost_mechanism": "uninsured_paperwork",
        "cost_notes": "If applicant is already on ODSP Income Support, existing disability documentation suffices and this form is not required.",
        "confidence": "high",
        "notes": "Distinct from the ODSP Income Support DDP package; the employment supports version focuses specifically on employment barrier.",
    },
]

# ──────────────────────────── JOIN ROWS ────────────────────────────
#   For each new program, the (requirement, evidence, is_mandatory, is_primary) triples.
#   Existing requirements/evidence types are referenced by ID; new ones from above
#   are referenced by their new IDs.

# Helper: produce a join row
def join(prog, req, ev, mandatory=True, primary=True, stage="initial_application", notes=""):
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
        "applies_when_other_condition": "",
        "where_submitted": "",
        "submission_stage": stage,
        "confidence": "high",
        "notes": notes,
    }

NEW_JOINS = [
    # ───── prog_dsd (Disability Supports Deduction) ─────
    join("prog_dsd", "req_applicant_name", "et_cra_notice_of_assessment"),
    join("prog_dsd", "req_applicant_dob", "et_cra_notice_of_assessment"),
    join("prog_dsd", "req_applicant_sin", "et_cra_notice_of_assessment"),
    join("prog_dsd", "req_canadian_residency_tax_purposes", "et_cra_notice_of_assessment"),
    join("prog_dsd", "req_tax_return_filed", "et_cra_notice_of_assessment"),
    join("prog_dsd", "req_practitioner_certification", "et_t2201_part_b",
         notes="DSD does not require DTC approval, but T2201 Part B or equivalent practitioner letter establishes the impairment and the need for supports."),

    # ───── prog_ei_fcb_child ─────
    join("prog_ei_fcb_child", "req_applicant_name", "et_birth_certificate"),
    join("prog_ei_fcb_child", "req_applicant_dob", "et_birth_certificate"),
    join("prog_ei_fcb_child", "req_canadian_residency_tax_purposes", "et_cra_notice_of_assessment"),
    join("prog_ei_fcb_child", "req_specialist_medical_certificate_critical", "et_ei_specialist_certificate"),
    join("prog_ei_fcb_child", "req_ei_insurable_hours", "et_record_of_employment"),

    # ───── prog_ei_fcb_adult ─────
    join("prog_ei_fcb_adult", "req_applicant_name", "et_birth_certificate"),
    join("prog_ei_fcb_adult", "req_applicant_dob", "et_birth_certificate"),
    join("prog_ei_fcb_adult", "req_canadian_residency_tax_purposes", "et_cra_notice_of_assessment"),
    join("prog_ei_fcb_adult", "req_specialist_medical_certificate_critical", "et_ei_specialist_certificate"),
    join("prog_ei_fcb_adult", "req_ei_insurable_hours", "et_record_of_employment"),

    # ───── prog_csg_disability ─────
    join("prog_csg_disability", "req_applicant_name", "et_osap_application_form"),
    join("prog_csg_disability", "req_applicant_dob", "et_osap_application_form"),
    join("prog_csg_disability", "req_applicant_sin", "et_osap_application_form"),
    join("prog_csg_disability", "req_canadian_residency_tax_purposes", "et_cra_notice_of_assessment"),
    join("prog_csg_disability", "req_proof_of_ontario_residency", "et_osap_application_form"),
    join("prog_csg_disability", "req_post_secondary_enrollment", "et_osap_application_form"),
    join("prog_csg_disability", "req_permanent_disability_documentation_education", "et_psychoed_assessment", primary=False),
    join("prog_csg_disability", "req_permanent_disability_documentation_education", "et_t2201_part_b",
         notes="If DTC approval is on file, the same documentation supports the CSG permanent-disability gate."),

    # ───── prog_csg_services ─────
    join("prog_csg_services", "req_applicant_name", "et_osap_application_form"),
    join("prog_csg_services", "req_applicant_dob", "et_osap_application_form"),
    join("prog_csg_services", "req_applicant_sin", "et_osap_application_form"),
    join("prog_csg_services", "req_canadian_residency_tax_purposes", "et_cra_notice_of_assessment"),
    join("prog_csg_services", "req_post_secondary_enrollment", "et_osap_application_form"),
    join("prog_csg_services", "req_permanent_disability_documentation_education", "et_psychoed_assessment", primary=False),
    join("prog_csg_services", "req_permanent_disability_documentation_education", "et_t2201_part_b",
         notes="DTC approval, where on file, satisfies the CSG-SE permanent-disability gate."),

    # ───── prog_gst_smv ─────
    join("prog_gst_smv", "req_applicant_name", "et_cra_notice_of_assessment"),
    join("prog_gst_smv", "req_applicant_sin", "et_cra_notice_of_assessment"),
    join("prog_gst_smv", "req_canadian_residency_tax_purposes", "et_cra_notice_of_assessment"),
    join("prog_gst_smv", "req_vehicle_modification_documentation", "et_t2201_part_a",
         primary=False,
         notes="Form GST518 captures the vehicle modification documentation."),

    # ───── prog_trillium_drug ─────
    join("prog_trillium_drug", "req_applicant_name", "et_ohip_health_card"),
    join("prog_trillium_drug", "req_applicant_dob", "et_ohip_health_card"),
    join("prog_trillium_drug", "req_applicant_sin", "et_cra_notice_of_assessment"),
    join("prog_trillium_drug", "req_proof_of_ontario_residency", "et_ohip_health_card"),
    join("prog_trillium_drug", "req_tax_return_filed", "et_cra_notice_of_assessment"),
    join("prog_trillium_drug", "req_no_other_drug_coverage", "et_ohip_health_card", primary=False,
         notes="Declaration on Trillium application."),
    join("prog_trillium_drug", "req_consent_release_information", "et_ohip_health_card", primary=False),

    # ───── prog_ohip_plus ─────
    join("prog_ohip_plus", "req_applicant_dob", "et_ohip_health_card"),
    join("prog_ohip_plus", "req_proof_of_ontario_residency", "et_ohip_health_card"),
    join("prog_ohip_plus", "req_no_other_drug_coverage", "et_ohip_health_card", primary=False,
         notes="OHIP+ excludes those with private plan; checked at pharmacy adjudication, not declared on application."),

    # ───── prog_healthy_smiles ─────
    join("prog_healthy_smiles", "req_applicant_name", "et_ohip_health_card"),
    join("prog_healthy_smiles", "req_applicant_dob", "et_ohip_health_card"),
    join("prog_healthy_smiles", "req_proof_of_ontario_residency", "et_ohip_health_card"),
    join("prog_healthy_smiles", "req_financial_eligibility", "et_cra_notice_of_assessment"),
    join("prog_healthy_smiles", "req_consent_release_information", "et_ohip_health_card", primary=False),

    # ───── prog_fmhc ─────
    join("prog_fmhc", "req_applicant_name", "et_ohip_health_card"),
    join("prog_fmhc", "req_applicant_dob", "et_ohip_health_card"),
    join("prog_fmhc", "req_proof_of_ontario_residency", "et_ohip_health_card"),
    join("prog_fmhc", "req_ontario_health_athome_care_plan", "et_ohah_care_plan"),
    join("prog_fmhc", "req_legal_authority_to_represent", "et_power_of_attorney_personal_care", primary=False,
         notes="SDM identification — POA or guardianship for adult Care Receivers."),
    join("prog_fmhc", "req_legal_authority_to_represent", "et_guardianship_order", primary=False),

    # ───── prog_hvmp ─────
    join("prog_hvmp", "req_applicant_name", "et_ohip_health_card"),
    join("prog_hvmp", "req_applicant_dob", "et_ohip_health_card"),
    join("prog_hvmp", "req_proof_of_ontario_residency", "et_ohip_health_card"),
    join("prog_hvmp", "req_financial_eligibility", "et_cra_notice_of_assessment"),
    join("prog_hvmp", "req_ot_modification_assessment", "et_ot_assessment_hvmp"),
    join("prog_hvmp", "req_physical_disability_long_term", "et_t2201_part_b", primary=False,
         notes="HVMP requires mobility-impairing disability; medical certification document can be the T2201 or other medical letter."),

    # ───── prog_sda_legal ─────
    join("prog_sda_legal", "req_capacity_to_grant_poa", "et_power_of_attorney_personal_care",
         notes="The act of executing a valid POA is itself evidence of capacity; lawyer-drafted POAs typically include capacity confirmation."),
    join("prog_sda_legal", "req_capacity_to_grant_poa", "et_poa_property", primary=False),
    join("prog_sda_legal", "req_guardianship_court_application", "et_guardianship_order",
         notes="Court order is the output, not the input; the application + capacity assessment lead to the order."),

    # ───── prog_odsp_employment ─────
    join("prog_odsp_employment", "req_applicant_name", "et_ohip_health_card"),
    join("prog_odsp_employment", "req_applicant_dob", "et_ohip_health_card"),
    join("prog_odsp_employment", "req_proof_of_ontario_residency", "et_ohip_health_card"),
    join("prog_odsp_employment", "req_substantial_barrier_to_employment", "et_odsp_es_verification_disability"),
    join("prog_odsp_employment", "req_consent_release_information", "et_ohip_health_card", primary=False),
]

# ──────────────────────────── NEW INTERACTIONS ────────────────────────────
NEW_INTERACTIONS = [
    {
        "interaction_id": "int_sda_age_18_transition",
        "name": "SDA legal mechanisms required at age 18 transition",
        "description": "When the Care Receiver turns 18, parental authority ends automatically. To continue acting on the adult Care Receiver's behalf — banking, healthcare consent, signing benefit applications — the family needs POA (created by the CR while capable) OR court-appointed guardianship. Without either, the Public Guardian and Trustee becomes the substitute decision-maker by default. Setting up the SDA mechanism BEFORE the 18th birthday avoids a procedural cliff.",
        "programs_involved": "prog_sda_legal|prog_odsp|prog_dso|prog_passport_baseline",
        "kind": "cascade",
        "trigger": "Care Receiver approaches age 18",
        "consequence": "SDA mechanism (POA or guardianship) needed to maintain caregiver authority. Without it, downstream program interactions (signing for ODSP, managing Passport funds, consenting to medical decisions) are blocked.",
        "applies_when_age_min": "16",
        "applies_when_age_max": "19",
        "applies_when_other_condition": "",
        "source_url": "https://www.ontario.ca/page/make-power-attorney",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "high",
        "notes": "Added in schema v0.11. Critical procedural step that families frequently miss until they hit a wall (a bank refusing to act, a hospital not letting parent consent, ODSP requiring CR signature). POA requires CR capacity; if CR lacks capacity, guardianship court application is the only path.",
    },
    {
        "interaction_id": "int_ohip_plus_mutually_exclusive_private",
        "name": "OHIP+ mutually exclusive with private drug coverage",
        "description": "OHIP+ provides drug coverage only when the Care Receiver does NOT have private drug insurance. If covered under a parent's employer plan, the Care Receiver is not eligible for OHIP+. When private coverage ends (e.g., parent leaves job, dependent ages off employer plan), OHIP+ resumes automatically if CR is still under 25.",
        "programs_involved": "prog_ohip_plus",
        "kind": "exemption",
        "trigger": "Care Receiver has private drug coverage",
        "consequence": "OHIP+ does not apply. Pharmacy bills the private plan first.",
        "applies_when_age_min": "0",
        "applies_when_age_max": "24",
        "applies_when_other_condition": "Care Receiver has private drug insurance through employer or other source",
        "source_url": "https://www.ontario.ca/page/learn-about-ohip-plus",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "high",
        "notes": "Added in schema v0.11. Operational detail: pharmacists bill private plan first; if that fails, OHIP+ kicks in. Resumption when private coverage ends is automatic — no re-enrollment.",
    },
    {
        "interaction_id": "int_trillium_drug_mutually_exclusive_odb",
        "name": "Trillium Drug Program mutually exclusive with ODB",
        "description": "Trillium and ODB are alternative paths for Ontario drug coverage. ODSP recipients are auto-enrolled in ODB (no Trillium needed). Non-ODSP families with high drug costs enroll in Trillium and pay the income-based deductible before drug costs are covered. The two never overlap for the same person.",
        "programs_involved": "prog_trillium_drug|prog_odb|prog_odsp",
        "kind": "exemption",
        "trigger": "Care Receiver becomes enrolled in either program",
        "consequence": "Enrolling in one excludes the other. ODSP→ODB is automatic; Trillium is the alternative for non-ODSP.",
        "applies_when_age_min": "",
        "applies_when_age_max": "",
        "applies_when_other_condition": "",
        "source_url": "https://www.ontario.ca/page/get-coverage-prescription-drugs",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "high",
        "notes": "Added in schema v0.11. Under-25 Care Receivers on OHIP+ would also not need Trillium typically; OHIP+ is the under-25 universal coverage and is itself excluded by private plans.",
    },
    {
        "interaction_id": "int_healthy_smiles_excludes_cdcp_under_18",
        "name": "Healthy Smiles Ontario excludes CDCP for under-18",
        "description": "CDCP eligibility requires no other dental coverage. Enrolment in Healthy Smiles Ontario counts as other dental coverage. Therefore for under-18 Care Receivers in low-income Ontario families, Healthy Smiles is the dental-coverage route, not CDCP.",
        "programs_involved": "prog_healthy_smiles|prog_cdcp",
        "kind": "exemption",
        "trigger": "Under-18 Care Receiver enrolled in Healthy Smiles Ontario",
        "consequence": "CDCP not available while Healthy Smiles is active. CDCP becomes available at 18 once Healthy Smiles ages out (if other CDCP criteria met).",
        "applies_when_age_min": "0",
        "applies_when_age_max": "17",
        "applies_when_other_condition": "",
        "source_url": "https://www.canada.ca/en/services/benefits/dental/dental-care-plan/coverage.html",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "high",
        "notes": "Added in schema v0.11. At the 18th-birthday transition, families should check whether to switch from Healthy Smiles to CDCP — Healthy Smiles aged out and CDCP available if no other coverage and income within tiers.",
    },
    {
        "interaction_id": "int_hvmp_hatc_compatibility",
        "name": "HVMP and HATC can compound on same renovation expense",
        "description": "HVMP (Ontario, direct funding) and HATC (federal, tax credit) can both apply to the same accessibility renovation expense. HVMP funds the modification up front (subject to means-tested contribution); HATC offsets via a 15% federal credit on up to $20,000 of qualifying expenses. Both can be claimed.",
        "programs_involved": "prog_hvmp|prog_hatc",
        "kind": "calculation_rule",
        "trigger": "Family undertakes accessibility renovation eligible for both programs",
        "consequence": "Family applies for HVMP funding for the modification AND claims HATC on the family's portion (the part not covered by HVMP). Net out-of-pocket can be very low.",
        "applies_when_age_min": "",
        "applies_when_age_max": "",
        "applies_when_other_condition": "",
        "source_url": "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-31285-home-accessibility-expenses.html",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "high",
        "notes": "Added in schema v0.11. Worth surfacing because families undertaking accessibility renovations are often stretched financially and may not know about the layered support.",
    },
    {
        "interaction_id": "int_odsp_employment_distinct_from_income_support",
        "name": "ODSP Employment Supports has separate eligibility from ODSP Income Support",
        "description": "ODSP Employment Supports has its own disability gate (substantial barrier to competitive employment) and does NOT require enrolment in ODSP Income Support. A person can be on Employment Supports without Income Support, or on Income Support without using Employment Supports, or on both. The two programs share an administering ministry (MCCSS) and a legislative basis (ODSP Act) but operate separately at the eligibility level.",
        "programs_involved": "prog_odsp|prog_odsp_employment",
        "kind": "calculation_rule",
        "trigger": "Person seeks ODSP Employment Supports",
        "consequence": "Employment Supports eligibility assessed separately from Income Support. If already on Income Support, existing disability documentation suffices for Employment Supports eligibility.",
        "applies_when_age_min": "16",
        "applies_when_age_max": "65",
        "applies_when_other_condition": "",
        "source_url": "https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-employment-supports/21-program",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "high",
        "notes": "Added in schema v0.11. Counters common assumption that ODSP is monolithic. Also: in some regions Employment Ontario delivers these services instead of MCCSS directly; the eligibility and service content are the same, just different administering body.",
    },
    {
        "interaction_id": "int_fmhc_complements_enhanced_respite",
        "name": "FMHC and Enhanced Respite serve different layers for MFTD families",
        "description": "Both Family-Managed Home Care and Enhanced Respite address medically complex children, but operate at different layers. FMHC funds the ongoing nursing and PSW care (what professional carers do day-to-day). Enhanced Respite ($4,130/year) funds purchased respite — a break for the family caregiver when the regular care plan is paused. Families can have both.",
        "programs_involved": "prog_fmhc|prog_enhanced_respite",
        "kind": "calculation_rule",
        "trigger": "Family of medically complex child enrolls in either program",
        "consequence": "Both programs can be received together; they fund different categories of need.",
        "applies_when_age_min": "0",
        "applies_when_age_max": "17",
        "applies_when_other_condition": "",
        "source_url": "https://ontariohealthathome.ca/home-care/family-managed-home-care/",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "high",
        "notes": "Added in schema v0.11. The naming is confusing because both involve 'family' and 'respite-like' concepts; this rule disambiguates.",
    },
]


def append_csv(path: Path, new_rows, key_col):
    """Append new_rows to path's CSV, skipping any with key_col already present."""
    if not new_rows:
        return 0
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        existing = {r[key_col] for r in reader}

    to_add = [r for r in new_rows if r.get(key_col) not in existing]
    if not to_add:
        return 0

    # Sanity check fields
    for r in to_add:
        missing = set(fieldnames) - set(r.keys())
        extra = set(r.keys()) - set(fieldnames)
        if missing:
            print(f"WARNING: row {r.get(key_col)} missing fields: {missing}")
        if extra:
            print(f"WARNING: row {r.get(key_col)} has extra fields: {extra}")

    with path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        for r in to_add:
            writer.writerow(r)
    return len(to_add)


def append_join_rows(path: Path, new_rows):
    """Append join rows; dedupe by full (program_id, requirement_id, evidence_type_id) tuple."""
    if not new_rows:
        return 0
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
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


def main() -> None:
    n_reqs = append_csv(DATA / "requirements.csv", NEW_REQUIREMENTS, "requirement_id")
    n_evs = append_csv(DATA / "evidence_types.csv", NEW_EVIDENCE_TYPES, "evidence_type_id")
    n_joins = append_join_rows(DATA / "program_requirement_evidence.csv", NEW_JOINS)
    n_inter = append_csv(DATA / "program_interactions.csv", NEW_INTERACTIONS, "interaction_id")

    print(f"Added: {n_reqs} requirements, {n_evs} evidence types, "
          f"{n_joins} join rows, {n_inter} interactions.")


if __name__ == "__main__":
    main()
