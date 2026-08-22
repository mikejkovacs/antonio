#!/usr/bin/env python3
"""
w1_fix_guide_dog_benefit.py — session W1, 2026-08-22. One-shot, idempotent.

The Guide Dog Benefit is set in PROVINCIAL REGULATION and is MANDATORY under both social
assistance programs; only its delivery is local. Layer 1 carried it as a Toronto city row and a
York region row, and carried NOTHING for ODSP — so a family on ODSP with a certified guide dog,
the person most likely to have one, got nothing from Layer 1 in any covered area.

Verified first-party on both sides (2026-08-21):
  · Ontario Works directive 7.7 "Other Benefits", citing s.59 of O. Reg. 134/98, listed MANDATORY:
    "Each member of the benefit unit who, due to a disability, has a specially trained dog
     certified for use as a guide, hearing or service dog by an accredited training facility is
     eligible for an amount of $84 per month to assist with the costs for the routine care of
     the dog."
  · ODSP directive 9.9 "Guide Dog Benefit", legislative authority s.44(1)5 of O. Reg. 222/98,
    $84/month, same per-member rule, "verification of certification from an accredited training
    facility is required".

This authors the two provincial rows. It deliberately does NOT delete the Toronto and York rows:
their genuine content is the LOCAL DELIVERY fact — and York's row records that the region does
not publish the benefit at all, which is a real finding worth keeping.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "programs.csv"

COMMON = {
    "jurisdiction": "provincial_on",
    "program_type": "reimbursement_funding",
    "acquisition_model": "entitlement",
    "age_min": "0", "age_max": "65",
    "is_gateway": "false",
    "is_means_tested": "true",
    "means_tested_on": "income_and_assets",
    "eligible_diagnosis_categories": "any",
    "application_lifecycle": "ongoing_reimbursement",
    "last_verified_date": "2026-08-21",
    "confidence": "high",
    "appeal_window": "Internal Review within 30 days → Social Benefits Tribunal.",
    "diagnosis_gate_notes": (
        "No diagnosis list. The gate is the DOG's certification, not the person's diagnosis: the "
        "dog must be certified as a guide, hearing or service dog by an accredited training "
        "facility. Under Ontario Works the person must also have a disability; under ODSP "
        "disability is already established by entitlement."),
    "typical_annual_value_low": "1008", "typical_annual_value_high": "2016",
    "typical_annual_value_notes": (
        "$84/month = $1,008/year PER CERTIFIED DOG. Both directives say 'each member of the "
        "benefit unit', so a household with two certified dogs is entitled to two payments — "
        "which is why the high figure is 2x, not a range on one dog."),
    "program_mechanics": (
        "Tell the caseworker and provide verification of certification from an accredited "
        "training facility — a certificate from a designated facility, or the handler's "
        "registration card from Ontario's Ministry of the Attorney General. The amount is then "
        "added to the monthly payment. It is MANDATORY: once certification is verified the "
        "office must pay it. ⚠ NOBODY IS TOLD TO ASK. It is set provincially and delivered by "
        "the local office, and at least one service manager (York) does not publish it at all."),
}

ROWS = [
    dict(COMMON,
         program_id="prog_ow_guide_dog_benefit",
         name="Guide Dog Benefit (Ontario Works)",
         short_name="OW Guide Dog Benefit",
         plain_language_summary=(
             "If you are on Ontario Works and someone in your household has a disability and a "
             "dog certified as a guide, hearing or service dog, you are entitled to $84 a month "
             "for the dog's routine care. It is a mandatory benefit — once you show the "
             "certification, the office has to pay it. It counts per person, so two certified "
             "dogs in one household means two payments. Most people are never told it exists."),
         administering_body="MCCSS policy; delivered by the local CMSM / DSSAB / First Nation OW Administrator",
         gateway_program_id="prog_ow",
         legislation_reference="Ontario Works Act, 1997; O. Reg. 134/98 s.59 (policy directive 7.7)",
         overview_url="https://www.ontario.ca/document/ontario-works-policy-directives/77-other-benefits",
         eligibility_url="https://www.ontario.ca/document/ontario-works-policy-directives/77-other-benefits",
         amount_url="https://www.ontario.ca/document/ontario-works-policy-directives/77-other-benefits",
         apply_url="https://www.ontario.ca/document/ontario-works-policy-directives/77-other-benefits",
         action_url="https://www.ontario.ca/document/ontario-works-policy-directives/77-other-benefits",
         notes=("MANDATORY benefit, quoted verbatim from directive 7.7: 'Each member of the "
                "benefit unit who, due to a disability, has a specially trained dog certified "
                "for use as a guide, hearing or service dog by an accredited training facility "
                "is eligible for an amount of $84 per month to assist with the costs for the "
                "routine care of the dog.' Previously carried ONLY as prog_toronto_guide_dog_"
                "benefit and inside York's unpublished-benefits row — i.e. invisible in every "
                "other covered area. Found by the Niagara pass-2 finder, W1.")),
    dict(COMMON,
         program_id="prog_odsp_guide_dog_benefit",
         name="Guide Dog Benefit (ODSP)",
         short_name="ODSP Guide Dog Benefit",
         plain_language_summary=(
             "If you are on ODSP and you have a dog certified as a guide, hearing or service "
             "dog, you are entitled to $84 a month toward the dog's routine care. You need "
             "verification of the certification from an accredited training facility. It counts "
             "per person in the benefit unit, so two certified dogs means two payments."),
         administering_body="MCCSS — Ontario Disability Support Program",
         gateway_program_id="prog_odsp",
         legislation_reference="Ontario Disability Support Program Act, 1997; O. Reg. 222/98 s.44(1)5 (policy directive 9.9)",
         overview_url="https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/99-guide-dog-benefit",
         eligibility_url="https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/99-guide-dog-benefit",
         amount_url="https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/99-guide-dog-benefit",
         apply_url="https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/99-guide-dog-benefit",
         action_url="https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/99-guide-dog-benefit",
         notes=("Legislative authority s.44(1)5 of O. Reg. 222/98; $84/month. Acceptable "
                "verification includes a certificate from a designated training facility or the "
                "handler's registration card from Ontario's Ministry of the Attorney General. "
                "Layer 1 carried NOTHING for ODSP before W1 — the single most likely holder of a "
                "certified guide dog had no row in any area.")),
]


def main():
    rows = list(csv.DictReader(P.open(encoding="utf-8")))
    cols = list(rows[0].keys())
    have = {r["program_id"] for r in rows}
    added = 0
    for spec in ROWS:
        if spec["program_id"] in have:
            print(f"  already present: {spec['program_id']}")
            continue
        unknown = set(spec) - set(cols)
        if unknown:
            raise SystemExit(f"unknown column(s) for {spec['program_id']}: {sorted(unknown)}")
        rows.append({c: spec.get(c, "") for c in cols})
        added += 1
        print(f"  + {spec['program_id']}  {spec['name']}")

    # The two local rows stay, but must stop reading as though they were the entitlement.
    # ⚠ The guard is case-INSENSITIVE. It was not, and the prefix it looks for is written in
    # caps, so a second run appended the same warning twice — a one-shot script that is not
    # actually idempotent, which is the class of defect this repo keeps its fix scripts
    # re-runnable to avoid.
    for r in rows:
        if r["program_id"] == "prog_toronto_guide_dog_benefit" and "province-wide" not in (r["notes"] or "").lower():
            r["notes"] = ("⚠ THE ENTITLEMENT IS PROVINCE-WIDE AND MANDATORY (O. Reg. 134/98 s.59 "
                          "— see prog_ow_guide_dog_benefit). This row is Toronto's DELIVERY of "
                          "it, not a Toronto-only program. " + (r["notes"] or "")).strip()[:4000]
            print("  ~ re-scoped prog_toronto_guide_dog_benefit")

    with P.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    print(f"\n{added} row(s) added; {len(rows)} programs total")
    return 0


if __name__ == "__main__":
    sys.exit(main())
