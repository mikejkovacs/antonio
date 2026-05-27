#!/usr/bin/env python3
"""
One-shot migration: replace programs.official_url with 5 typed URL columns.

Reads data/programs.csv (with official_url), writes back with:
- overview_url, amount_url, eligibility_url, apply_url, contact_url

Per-program URL map below is hand-curated from the Chrome MCP / WebFetch
verification pass (2026-05-27). Where we don't have a verified deep URL
for a given intent, we repeat the overview URL (per schema convention:
no nulls; same-URL-repeated is explicit).

Run from project root: python3 scripts/migrate_url_columns.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "programs.csv"

# (overview, amount, eligibility, apply, contact)
# When only one URL is known, it's repeated across all five.
URL_MAP = {
    "prog_dtc": (
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit/claim-disability-amount.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit/who-eligible-disability-tax-credit.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit/apply-disability-tax-credit.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit/contact-disability-tax-credit-unit.html",
    ),
    "prog_rdsp": (
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/registered-disability-savings-plan-rdsp.html",
        "https://www.canada.ca/en/employment-social-development/programs/disability/savings/how-much.html",
        "https://www.canada.ca/en/employment-social-development/programs/disability/savings/eligibility.html",
        "https://www.canada.ca/en/employment-social-development/programs/disability/savings/open.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/registered-disability-savings-plan-rdsp.html",
    ),
    "prog_cdb": (
        "https://www.canada.ca/en/services/benefits/disability/canada-disability-benefit.html",
        "https://www.canada.ca/en/services/benefits/disability/canada-disability-benefit/amount.html",
        "https://www.canada.ca/en/services/benefits/disability/canada-disability-benefit/eligibility.html",
        "https://www.canada.ca/en/services/benefits/disability/canada-disability-benefit/apply.html",
        "https://www.canada.ca/en/services/benefits/disability/canada-disability-benefit/contact.html",
    ),
    "prog_cdb_child": (
        "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/child-disability-benefit.html",
        "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/child-disability-benefit.html",
        "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/child-disability-benefit.html",
        "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/child-disability-benefit.html",
        "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/child-disability-benefit.html",
    ),
    "prog_cwb_disability": (
        "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/canada-workers-benefit.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-45300-canada-workers-benefit-cwb/how-much-you-can-get.html",
        "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/canada-workers-benefit.html",
        "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/canada-workers-benefit.html",
        "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/canada-workers-benefit.html",
    ),
    "prog_cdcp": (
        "https://www.canada.ca/en/services/benefits/dental/dental-care-plan.html",
        "https://www.canada.ca/en/services/benefits/dental/dental-care-plan/coverage.html",
        "https://www.canada.ca/en/services/benefits/dental/dental-care-plan/qualify.html",
        "https://www.canada.ca/en/services/benefits/dental/dental-care-plan/apply.html",
        "https://www.canada.ca/en/services/benefits/dental/dental-care-plan/contact.html",
    ),
    "prog_ccc": (
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/canada-caregiver-amount.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/canada-caregiver-amount.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/canada-caregiver-amount.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/canada-caregiver-amount.html",
        "https://www.canada.ca/en/revenue-agency/corporate/contact-information.html",
    ),
    "prog_metc": (
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/lines-33099-33199-eligible-medical-expenses-you-claim-on-your-tax-return.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/lines-33099-33199-eligible-medical-expenses-you-claim-on-your-tax-return.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/lines-33099-33199-eligible-medical-expenses-you-claim-on-your-tax-return.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/lines-33099-33199-eligible-medical-expenses-you-claim-on-your-tax-return.html",
        "https://www.canada.ca/en/revenue-agency/corporate/contact-information.html",
    ),
    "prog_hatc": (
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-31285-home-accessibility-expenses.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-31285-home-accessibility-expenses.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-31285-home-accessibility-expenses.html",
        "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-31285-home-accessibility-expenses.html",
        "https://www.canada.ca/en/revenue-agency/corporate/contact-information.html",
    ),
    "prog_cpp_d": (
        "https://www.canada.ca/en/services/benefits/publicpensions/cpp-disability-benefit.html",
        "https://www.canada.ca/en/services/benefits/publicpensions/cpp-disability-benefit/benefit-amount.html",
        "https://www.canada.ca/en/services/benefits/publicpensions/cpp-disability-benefit/eligibility.html",
        "https://www.canada.ca/en/services/benefits/publicpensions/cpp-disability-benefit/apply.html",
        "https://www.canada.ca/en/services/benefits/publicpensions/cpp-disability-benefit/contact-cpp-disability.html",
    ),
    "prog_dso": (
        "https://www.dsontario.ca/",
        "https://www.dsontario.ca/funded-services",
        "https://www.dsontario.ca/eligibility",
        "https://www.dsontario.ca/apply",
        "https://www.dsontario.ca/contact",
    ),
    "prog_passport_baseline": (
        "https://www.ontario.ca/page/passport-program-adults-developmental-disability",
        "https://www.ontario.ca/page/passport-program-adults-developmental-disability",
        "https://www.ontario.ca/page/passport-program-adults-developmental-disability",
        "https://www.ontario.ca/page/passport-program-adults-developmental-disability",
        "https://www.ontario.ca/page/passport-program-adults-developmental-disability",
    ),
    "prog_passport_full": (
        "https://www.ontario.ca/page/passport-program-adults-developmental-disability",
        "https://www.ontario.ca/page/passport-program-adults-developmental-disability",
        "https://www.ontario.ca/page/passport-program-adults-developmental-disability",
        "https://www.ontario.ca/page/passport-program-adults-developmental-disability",
        "https://www.ontario.ca/page/passport-program-adults-developmental-disability",
    ),
    "prog_odsp": (
        "https://www.ontario.ca/page/ontario-disability-support-program",
        "https://www.ontario.ca/page/ontario-disability-support-program-eligibility-income-support",
        "https://www.ontario.ca/page/ontario-disability-support-program-eligibility-income-support",
        "https://www.ontario.ca/page/applying-ontario-disability-support-program",
        "https://www.ontario.ca/page/contact-ministry-children-community-and-social-services",
    ),
    "prog_adp": (
        "https://www.ontario.ca/page/assistive-devices-program",
        "https://www.ontario.ca/page/assistive-devices-program",
        "https://www.ontario.ca/page/assistive-devices-program",
        "https://www.ontario.ca/page/assistive-devices-program",
        "https://www.ontario.ca/page/assistive-devices-program",
    ),
    "prog_odb": (
        "https://www.ontario.ca/page/get-coverage-prescription-drugs",
        "https://www.ontario.ca/page/get-coverage-prescription-drugs",
        "https://www.ontario.ca/page/get-coverage-prescription-drugs",
        "https://www.ontario.ca/page/get-coverage-prescription-drugs",
        "https://www.ontario.ca/page/get-coverage-prescription-drugs",
    ),
    "prog_henson_trust": (
        "https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/47-funds-held-trust",
        "https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/47-funds-held-trust",
        "https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/47-funds-held-trust",
        "https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/47-funds-held-trust",
        "https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/47-funds-held-trust",
    ),
    "prog_residential_supports": (
        "https://www.dsontario.ca/funded-services",
        "https://www.dsontario.ca/funded-services",
        "https://www.dsontario.ca/funded-services",
        "https://www.dsontario.ca/funded-services",
        "https://www.dsontario.ca/contact",
    ),
    "prog_apsw": (
        "https://www.dsontario.ca/funded-services",
        "https://www.dsontario.ca/funded-services",
        "https://www.dsontario.ca/funded-services",
        "https://www.dsontario.ca/funded-services",
        "https://www.dsontario.ca/contact",
    ),
    "prog_ssah": (
        "https://www.ontario.ca/page/special-services-home",
        "https://www.ontario.ca/page/special-services-home",
        "https://www.ontario.ca/page/special-services-home",
        "https://www.ontario.ca/page/special-services-home",
        "https://www.ontario.ca/page/special-services-home",
    ),
    "prog_acsd": (
        "https://www.ontario.ca/page/assistance-children-severe-disabilities-program",
        "https://www.ontario.ca/page/assistance-children-severe-disabilities-program",
        "https://www.ontario.ca/page/assistance-children-severe-disabilities-program",
        "https://www.ontario.ca/page/assistance-children-severe-disabilities-program",
        "https://www.ontario.ca/page/assistance-children-severe-disabilities-program",
    ),
    "prog_oap_foundational": (
        "https://www.ontario.ca/page/ontario-autism-program",
        "https://www.ontario.ca/page/ontario-autism-program",
        "https://www.ontario.ca/page/ontario-autism-program",
        "https://www.ontario.ca/page/ontario-autism-program",
        "https://www.ontario.ca/page/ontario-autism-program",
    ),
    "prog_oap_core": (
        "https://www.ontario.ca/page/ontario-autism-program",
        "https://www.ontario.ca/page/ontario-autism-program-guidelines-core-clinical-services-and-supports",
        "https://www.ontario.ca/page/ontario-autism-program-guidelines-core-clinical-services-and-supports",
        "https://www.ontario.ca/page/ontario-autism-program",
        "https://www.ontario.ca/page/ontario-autism-program",
    ),
    "prog_enhanced_respite": (
        "https://www.ontario.ca/page/family-support-and-respite-children-and-youth-special-needs",
        "https://www.ontario.ca/document/2025-2026-mccss-service-objectives-children-special-needs/2025-2026-services-delivered-38",
        "https://www.ontario.ca/document/2025-2026-mccss-service-objectives-children-special-needs/2025-2026-services-delivered-38",
        "https://www.ontario.ca/page/family-support-and-respite-children-and-youth-special-needs",
        "https://www.ontario.ca/page/family-support-and-respite-children-and-youth-special-needs",
    ),
    "prog_iep": (
        "https://www.ontario.ca/page/individual-education-plans",
        "https://www.ontario.ca/page/individual-education-plans",
        "https://www.ontario.ca/page/individual-education-plans",
        "https://www.ontario.ca/page/individual-education-plans",
        "https://www.ontario.ca/page/individual-education-plans",
    ),
}


def main() -> None:
    with CSV_PATH.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        old_fieldnames = list(reader.fieldnames or [])
        rows = list(reader)

    if "official_url" not in old_fieldnames:
        print("official_url column not present — nothing to migrate.")
        return

    idx = old_fieldnames.index("official_url")
    new_fieldnames = (
        old_fieldnames[:idx]
        + [
            "overview_url",
            "amount_url",
            "eligibility_url",
            "apply_url",
            "contact_url",
        ]
        + old_fieldnames[idx + 1 :]
    )

    missing = []
    for row in rows:
        prog_id = row["program_id"]
        urls = URL_MAP.get(prog_id)
        if urls is None:
            missing.append(prog_id)
            # Fall back to whatever was in official_url for all five
            fallback = row.get("official_url", "")
            urls = (fallback, fallback, fallback, fallback, fallback)
        (
            row["overview_url"],
            row["amount_url"],
            row["eligibility_url"],
            row["apply_url"],
            row["contact_url"],
        ) = urls
        row.pop("official_url", None)
        if None in row:
            del row[None]

    if missing:
        print(f"WARNING: missing URL map entries for: {missing}")

    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=new_fieldnames, extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(rows)

    print(
        f"Migrated {len(rows)} program rows: dropped official_url; "
        f"added overview_url / amount_url / eligibility_url / apply_url / contact_url."
    )


if __name__ == "__main__":
    main()
