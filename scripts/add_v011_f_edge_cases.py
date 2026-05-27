#!/usr/bin/env python3
"""
Schema v0.11 / Phase F — Edge case enrichment.

Adds interaction rules for low-frequency / high-impact scenarios:
- DTC retroactivity → RDSP retroactivity linkage
- ODSP rules during long hospital stay (90+ days)
- Marriage of adult Care Receiver
- Death of Care Receiver clawback stack
- Move out of Ontario (program effects)

These are scenarios families hit that the alpha needs to reason about
even though they're not the common case. Each rule has a clear trigger
and consequence so retrieval can find them when the situation comes up.

Run from project root: python3 scripts/add_v011_f_edge_cases.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

VERIFIED_DATE = "2026-05-27"

NEW_INTERACTIONS = [
    {
        "interaction_id": "int_dtc_retroactivity_unlocks_rdsp_retroactivity",
        "name": "DTC retroactive approval unlocks corresponding RDSP grant/bond catch-up",
        "description": "DTC can be approved retroactively for up to 10 prior tax years. When this happens, the Care Receiver becomes eligible for RDSP grants and bonds for the same retroactive years (via the 10-year carry-forward mechanism). A family who discovers DTC late and gets backdated approval can open an RDSP and immediately claim multiple years' worth of grants and bonds — up to $10,500 in grants and $11,000 in bonds in a single year against carry-forward entitlements.",
        "programs_involved": "prog_dtc|prog_rdsp",
        "kind": "cascade",
        "trigger": "DTC approved retroactively for prior tax years",
        "consequence": "Each retroactive DTC year unlocks corresponding RDSP grant and bond entitlement for that year, claimable via the carry-forward mechanism when the RDSP is opened (or contributions made).",
        "applies_when_age_min": "",
        "applies_when_age_max": "49",
        "applies_when_other_condition": "Carry-forward only available before end of year beneficiary turns 49.",
        "source_url": "https://www.canada.ca/en/employment-social-development/programs/disability/savings/how-much.html",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "high",
        "notes": "Added in Phase F (v0.11). One of the most-leveraged scenarios in the federal cascade: a single late-DTC-discovery + properly-shaped retroactive T2201 can recover ~$100K of missed grants and bonds for a family. The carry-forward mechanism only works before age 49 — past that, retroactive DTC doesn't unlock retroactive RDSP grants because the beneficiary is past the contribution-eligibility window.",
    },
    {
        "interaction_id": "int_odsp_long_hospital_stay_rules",
        "name": "ODSP rules change after long hospital stay (90+ days)",
        "description": "When an ODSP recipient is hospitalized for more than 90 continuous days, ODSP rules shift: the shelter portion is generally suspended (since shelter costs aren't being incurred), and the recipient transitions to a 'personal needs allowance' rate ($149/month as of 2026 — variable). When the hospital stay ends and the recipient returns home, the full ODSP rate resumes. Failure to notify ODSP of the hospitalization can result in overpayment and clawback.",
        "programs_involved": "prog_odsp",
        "kind": "calculation_rule",
        "trigger": "ODSP recipient hospitalized 90+ continuous days",
        "consequence": "Shelter portion suspended; recipient placed on personal needs allowance until discharge. Failure to report results in overpayment.",
        "applies_when_age_min": "18",
        "applies_when_age_max": "64",
        "applies_when_other_condition": "Hospital stay exceeds 90 continuous days",
        "source_url": "https://www.ontario.ca/page/ontario-disability-support-program",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "medium",
        "notes": "Added in Phase F (v0.11). Confidence medium because exact personal needs allowance amount varies; rule structure is firm but the specific dollar figure should be verified at each verification pass. Notification obligation falls on the recipient or their caregiver/representative.",
    },
    {
        "interaction_id": "int_marriage_of_adult_cr_program_effects",
        "name": "Marriage of adult Care Receiver triggers re-evaluation across programs",
        "description": "When an adult Care Receiver marries or enters a common-law relationship, multiple programs re-evaluate: (a) ODSP shifts from single to couple rates ($1,408 → couple rate; both spouses' assets count toward $50K asset limit); (b) CDB shifts from singles phase-out to couples phase-out (different AFNI threshold + reduction rate); (c) ACSD no longer applies if CR is now an adult living independently of caregivers; (d) Any existing POA / Henson Trust set up before marriage continues to operate but new spouse may have legal claims that affect them. Notification to ODSP / CRA within 30 days of marital change is required.",
        "programs_involved": "prog_odsp|prog_cdb|prog_cdb_child|prog_henson_trust|prog_sda_legal",
        "kind": "re_verification_trigger",
        "trigger": "Adult Care Receiver marries or enters common-law relationship",
        "consequence": "ODSP recalculates rate and asset test (couple basis); CDB recalculates per couple thresholds; spouse income now counted in family AFNI; new spouse may have legal interests affecting trust and POA arrangements.",
        "applies_when_age_min": "18",
        "applies_when_age_max": "65",
        "applies_when_other_condition": "",
        "source_url": "https://www.ontario.ca/page/ontario-disability-support-program-eligibility-income-support",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "high",
        "notes": "Added in Phase F (v0.11). Rare for the bounded population (severe lifelong disability) but real — supported-employment subset includes some adult marriages. Henson Trust and POA arrangements should be reviewed with a lawyer when marriage occurs; spouse's claim against the trust corpus is bounded but not zero.",
    },
    {
        "interaction_id": "int_cr_death_clawback_stack",
        "name": "Death of Care Receiver triggers federal and provincial clawback / wind-down cascade",
        "description": "When the Care Receiver dies, multiple program clawbacks and wind-downs are triggered: (a) RDSP — any grants and bonds paid within the prior 10 years are clawed back via the Assistance Holdback Amount, with remainder going to the estate; (b) ODSP — benefits paid for months after death must be repaid to MCCSS; (c) CDB and CDB-child stop the month of death (final pro-rated payment); (d) DTC final-year claim can be made on the deceased's final tax return; (e) Henson Trust distributes per the trust deed (typically to residual beneficiaries named by the settlor, e.g., siblings or charities). Final tax return filings (T1, possibly T3 for trust) must be completed. The estate handles all of this; a caregiver/executor coordinates.",
        "programs_involved": "prog_rdsp|prog_odsp|prog_cdb|prog_cdb_child|prog_dtc|prog_henson_trust",
        "kind": "clawback",
        "trigger": "Care Receiver dies",
        "consequence": "Multiple program clawbacks and wind-downs triggered. Estate / executor must coordinate notifications and final filings.",
        "applies_when_age_min": "",
        "applies_when_age_max": "",
        "applies_when_other_condition": "",
        "source_url": "https://www.canada.ca/en/employment-social-development/programs/disability/savings/payments-rdsp.html",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "medium",
        "notes": "Added in Phase F (v0.11). Out-of-scope for V1 alpha conversation (we don't currently handle end-of-life planning) but worth modeling because families ask. Confidence medium because exact procedural details vary by program and individual estate situation; lawyer / estate advisor consultation recommended.",
    },
    {
        "interaction_id": "int_move_out_of_ontario_program_effects",
        "name": "Care Receiver move out of Ontario — what stops, pauses, survives",
        "description": "When the Care Receiver moves out of Ontario, programs split into three groups: (a) Federal programs that continue: DTC, RDSP (federal vehicle, follows the person), CDB, CDB-child, CWB-disability, CDCP, CCC, METC, HATC, CPP-D — these are federally administered and follow Canadian residency. (b) Ontario provincial programs that stop or pause: ODSP, Passport, DSO, ADP, ODB, OHIP+, Trillium, Healthy Smiles, OAP, SSAH, ACSD, Enhanced Respite, FMHC, HVMP, ODSP Employment Supports, IEP (transferred to new province's school system, not portable). Henson Trust assets remain in place but ODSP-asset-exemption status no longer relevant (now subject to receiving province's social assistance rules). (c) Coverage gap: provincial drug + dental coverage typically gaps from the day of move until new-province eligibility is established (usually a 3-month waiting period in most provinces).",
        "programs_involved": "prog_dtc|prog_rdsp|prog_cdb|prog_cdb_child|prog_odsp|prog_passport_baseline|prog_passport_full|prog_dso|prog_oap_foundational|prog_oap_core|prog_henson_trust",
        "kind": "cascade",
        "trigger": "Care Receiver moves residence out of Ontario",
        "consequence": "Federal cascade continues unaffected; provincial cascade terminates; possible 3-month coverage gap until new province's programs activate. RDSP and Henson Trust portable; ODSP-asset-exemption no longer relevant in new jurisdiction.",
        "applies_when_age_min": "",
        "applies_when_age_max": "",
        "applies_when_other_condition": "",
        "source_url": "",
        "last_verified_date": VERIFIED_DATE,
        "confidence": "high",
        "notes": "Added in Phase F (v0.11). V1 alpha will decline the request to advise on the destination province's programs (decline category 6: Non-Ontario Users) but can describe what happens to Ontario-side programs at the point of move — that's still in-scope.",
    },
]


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


def main():
    n = append_csv(DATA / "program_interactions.csv", NEW_INTERACTIONS, "interaction_id")
    print(f"Added {n} new interaction rules.")


if __name__ == "__main__":
    main()
