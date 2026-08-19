#!/usr/bin/env python3
"""
apply_w0p2_toronto_edits.py — W0 Part 2's Toronto DEPTH EDITS (one-shot, idempotent).

Companion to add_w0p2_toronto_rows.py. Every edit below is a verified fact from
notes/w0p2_pool/verify_toronto_V1.md / verify_toronto_V3.md (verified live 2026-08-19),
applied to a row we already carry. Idempotent: each edit checks for its own marker before
appending.

Run from project root:  python3 scripts/apply_w0p2_toronto_edits.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-19"


def edit_csv(path, key_col, edits):
    with path.open(encoding="utf-8", newline="") as f:
        rdr = csv.DictReader(f)
        fields = rdr.fieldnames
        rows = list(rdr)
    changed = 0
    for r in rows:
        if r[key_col] in edits:
            if edits[r[key_col]](r):
                changed += 1
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"  {path.name}: {changed} row(s) edited")


# ── programs.csv edits ──────────────────────────────────────────────────────────────────

def tess_medical_items(r):
    marker = "W0P2 DEPTH (2026-08-19):"
    if marker in r["notes"]:
        return False
    r["notes"] += (
        " " + marker + " EYEGLASSES stream verified — eligibility verbatim: OW/EA recipients, "
        "'dependents aged 18 and older whose parent is receiving Ontario Disability Support (ODSP) "
        "and low-income Toronto residents who cannot afford the cost of eyeglasses'. The benefit is "
        "a VOUCHER faxed to City Optical (all locations; 905-713-4033), not cash; ODSP adult "
        "dependants go through the parent's ODSP caseworker; non-recipients go through the Hardship "
        "Fund. Eye exams: OHIP covers under-20 and 65+ annually; 'People between 20 and 65 can get a "
        "free eye exam, once every 24 months if they are receiving Ontario Works or Ontario "
        "Disability Support Program' — the 20-64 gap-filler that is exactly our population. "
        "FREQUENCY CAPS (page mod. 2026-06-30): blood pressure monitor 2 yrs · breast prostheses "
        "2 yrs · compression stockings 2 pairs/6 mo · orthotics 3 yrs · hearing aids 5 yrs · "
        "mastectomy bras 12 mo · medical alert bracelet 2 yrs · wigs 1/yr · diabetic socks 6 mo · "
        "CPAP tubing/filters 6 mo, masks annually · temporary ostomy up to 6 mo. NOT covered: "
        "fitting fees for braces/splints, ceiling track lifts, central AC, ceiling fans. THE ONE "
        "THAT REROUTES A FAMILY: incontinence supplies are NOT covered for dependent children under "
        "18 — the City redirects to Easter Seals Ontario (we carry the Easter Seals incontinence "
        "grant). GOVERNING RULE for the TESS menu (verbatim): discretionary benefits 'can only be "
        "granted to persons in receipt of OW or Ontario Disability Support Program' — non-recipients "
        "route to the Hardship Fund."
    )
    r["last_verified_date"] = VERIFIED
    return True


def hardship_fund(r):
    marker = "W0P2 DEPTH (2026-08-19):"
    if marker in r["notes"]:
        return False
    r["notes"] += (
        " " + marker + " The TESS discretionary menu's governing rule makes THIS the door for "
        "non-recipients (verbatim): discretionary benefits 'can only be granted to persons in "
        "receipt of OW or Ontario Disability Support Program' — a low-income family NOT on "
        "OW/ODSP gets nothing from that menu and comes here instead. Application Support Centre "
        "416-338-8888 OPTION 3 (medical items and cooling devices). Health-related discretionary "
        "benefits are cost-shared 80/20 with the province."
    )
    r["last_verified_date"] = VERIFIED
    return True


def ais(r):
    marker = "W0P2 DEPTH (2026-08-19):"
    if marker in r["notes"]:
        return False
    r["notes"] += (
        " " + marker + " THE CAPS (verbatim, previously uncarried): inclusive support 'for up to a "
        "maximum of two weeks per child for summer camps city-wide' and 'for one recreation "
        "activity during each of the following seasons: fall, winter, spring'; NOT provided 'for "
        "evenings and weekends in the summer', for museum camps / Creative Arts Centre, or 'in "
        "cases where participants require 1:1 support for behavioural, personal or medical care'. "
        "'There is limited availability of inclusive support staff' — support is RATIONED, not "
        "on-request. Own support person: complete the external support agreement. Washroom scope "
        "(verbatim): staff 'only assist in the washroom by providing verbal prompts, assisting with "
        "buttons, minimal dressing assistance and washing hands'. SUB-SERVICES: therapeutic "
        "pool/fitness time (medical documentation from a regulated practitioner required, drop-in, "
        "space limited, fees apply) · sledge loan (free at leisure skates; book 10+ business days "
        "ahead via hotline/aiscw@toronto.ca) · Snoezelen room at Agincourt RC ($8.50/45 min) — "
        "CLOSED UNTIL FURTHER NOTICE since August 2025 (technical issues; notice live on a page "
        "dated 2026-04-07) — call the hotline before planning a visit. Camp caps + Welcome Policy "
        "(credit explicitly covers camps) together are Toronto's camp answer: the Welcome Policy is "
        "the subsidy, AIS is the support."
    )
    r["last_verified_date"] = VERIFIED
    if r["confidence"] == "medium":
        r["confidence"] = "high"
    return True


def special_diet(r):
    marker = "Toronto restatement verified 2026-08-19:"
    if marker in r["notes"]:
        return False
    r["notes"] += (
        " " + marker + " Toronto's OW page (mod. 2026-05-13) reproduces the provincial rule "
        "unchanged — $250/month cap confirmed from a second jurisdiction's page. Two operational "
        "facts worth knowing: 'Within 90 days of your Special Diet Allowance ending, a letter and "
        "new Application for Special Diet Allowance form will be mailed to you. You can reapply if "
        "necessary', and eligibility is reviewed at least every 12 months. (Toronto's linked "
        "per-condition schedule PDF is a 2014 form — the provincial schedule here is the current "
        "source.)"
    )
    return True


def welcome_policy(r):
    marker = "Camps confirmed 2026-08-19:"
    if marker in r["notes"]:
        return False
    r["notes"] += (
        " " + marker + " the credit explicitly covers camps (verbatim, page mod. 2026-06-24): 'The "
        "credit can be used towards the cost of all registered recreation programs including any "
        "instructional swim and sports programs, camps, after-school care programs, as well as all "
        "memberships and multi-use passes.' Amounts confirmed: $683.04 child/youth (to 24), $314.60 "
        "adult. Toronto has no separate disability camp subsidy — Welcome Policy is the subsidy, "
        "AIS (prog_toronto_adapted_inclusive_rec) is the support, with a two-weeks-per-child summer "
        "camp cap on inclusive staffing."
    )
    r["last_verified_date"] = VERIFIED
    return True


def fair_pass(r):
    marker = "Cross-ref 2026-08-19:"
    if marker in r["notes"]:
        return False
    r["notes"] += (
        " " + marker + " the OW Medical Transportation benefit "
        "(prog_toronto_medical_transportation) caps public-transit claims at the cost of a TTC "
        "Monthly Pass — a denominator that retires with the pass on 2026-08-31. Both rows share the "
        "September 2026 refresh trigger."
    )
    return True


PROGRAM_EDITS = {
    "prog_toronto_tess_medical_items": tess_medical_items,
    "prog_toronto_hardship_fund": hardship_fund,
    "prog_toronto_adapted_inclusive_rec": ais,
    "prog_special_diet_allowance": special_diet,
    "prog_toronto_welcome_policy": welcome_policy,
    "prog_toronto_fair_pass": fair_pass,
}


# ── local_resources.csv edits ───────────────────────────────────────────────────────────

def holland_bloorview(r):
    if "prog_hb_family_support_fund" in r["administers_programs"]:
        return False
    r["administers_programs"] = (
        (r["administers_programs"] + "|" if r["administers_programs"] else "")
        + "prog_hb_family_support_fund"
    )
    r["notes"] += (
        " W0P2 (2026-08-19): administers the Family Support Fund — note the trap: a family whose "
        "child only uses fee-for-service programs (aquatics, dental, Spiral Garden camp) is NOT "
        "eligible for the fund; only OHIP-covered clinical services qualify."
    )
    r["last_verified_date"] = VERIFIED
    return True


def surrey_place(r):
    marker = "W0P2 (2026-08-19):"
    if marker in r["notes"]:
        return False
    r["notes"] += (
        " " + marker + " Surrey Place is the LEAD AGENCY for Toronto's SmartStart Hub — the "
        "primary intake point for children's developmental services, ages 0-19 (to 21 if in "
        "school), free, no referral or diagnosis needed, 1-833-575-KIDS (5437), drop-in sessions "
        "at five Toronto locations (confirmed on surreyplace.ca 2026-08-19). ⚠ STALE-REFERRAL "
        "HAZARD: Surrey Place's own respite referral list (dated 2025-10-01) still routes families "
        "to CHAP via respiteservices.com 416-322-6317 ext. 1 — that registry ended 2025-04-01. If "
        "Surrey Place hands you that route, ask for the current agency-by-agency respite options "
        "instead. ⚠ SITE RELAUNCH: surreyplace.ca relaunched mid-2026; old /services/... URLs 404 "
        "with a 'page may have moved' banner — re-verify any stored deep link before citing it."
    )
    r["last_verified_date"] = VERIFIED
    return True


def dso_toronto(r):
    new = "https://www.surreyplace.ca/programs/inquire/ea07bcca-784d-f111-bec7-7c1e52531a50/developmental-services-ontario-dso-toronto-region"
    if r["overview_url"] == new:
        return False
    r["overview_url"] = new
    r["contact_url"] = new
    r["notes"] += (
        " URL repointed 2026-08-19: the pre-relaunch /services/dso-toronto-region/ path 302s to "
        "the new programs/inquire page (followed and stored at its final 200)."
    )
    r["last_verified_date"] = VERIFIED
    return True


RESOURCE_EDITS = {
    "loc_holland_bloorview": holland_bloorview,
    "loc_surrey_place": surrey_place,
    "loc_dso_toronto": dso_toronto,
}

if __name__ == "__main__":
    print("W0 Part 2 Toronto batch — depth edits")
    edit_csv(ROOT / "data" / "programs.csv", "program_id", PROGRAM_EDITS)
    edit_csv(ROOT / "data" / "local_resources.csv", "resource_id", RESOURCE_EDITS)
