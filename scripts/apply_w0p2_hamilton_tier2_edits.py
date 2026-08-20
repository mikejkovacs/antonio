#!/usr/bin/env python3
"""
apply_w0p2_hamilton_tier2_edits.py — W0 Part 2's Hamilton TIER 2 depth edits
(one-shot, idempotent).

Companion to scripts/add_w0p2_hamilton_tier2_rows.py. Tier 1's corrections and depth edits are
in scripts/apply_w0p2_hamilton_edits.py and have already been applied; this file carries the
FIVE that were deferred with their rows when the slice came in over the old 72,000-token cap.

WHY THESE ARE CHEAP. `notes` is NOT a served field — it is excluded from COMPACT_FIELDS for both
programs and local_resources (build_alpha_context.py), so every edit below is store-only and
costs the Hamilton slice nothing. The one exception is `loc_lawson_ministries`, where `address`
and `phone` are served fields that are currently EMPTY; filling them adds about 60 characters.

A CORRECTION QUOTES BOTH SIDES. The one correction here — Autism Ontario's Hamilton region — is
written with the carried value and the source's value, per the tier-1 rule.

IDS, FROZEN (each maps to its item name; prose cites by name):
  H124  Hamilton Health Sciences Corp — the ADP device-category registrations → loc_rjchc
  H136  CHOICES Association Inc. — the DSOHNR by-product ................... → loc_dsohnr
  H208  CLH Children's Inclusion Services / Special Needs Resourcing ....... → prog_special_needs_resourcing
                                                                            + loc_community_living_hamilton
  H274  Salvation Army Lawson Ministries — D.A.R.E. and the service menu ... → loc_lawson_ministries
  H210  Autism Ontario — Hamilton ...................................... → loc_autism_ontario (CORRECTION)

NOT HERE, ON PURPOSE:
  · H146b AbleLiving / Bethany Residence is a HALTON edit
    (DEPTH-EDIT prog_halton_housing_related_supports). Its four facts are handed to the
    coordinator in notes/w0p2_pool/hamilton/tier2_build_report.md under "HAND TO HALTON".
  · H038's prog_hamilton_access_to_housing depth edit SHIPPED in tier 1.
  · H130 folds into prog_vlrc_hamilton and H258 into prog_ancaster_cs_meals — both are row
    content in the add script, not edits.

Run from project root:  python3 scripts/apply_w0p2_hamilton_tier2_edits.py
(after scripts/add_w0p2_hamilton_tier2_rows.py)
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"
MARK = "W0P2 HAMILTON TIER 2 (2026-08-20):"


def edit_csv(path, key_col, edits):
    with path.open(encoding="utf-8", newline="") as f:
        rdr = csv.DictReader(f)
        fields = rdr.fieldnames
        rows = list(rdr)
    seen = set()
    changed = 0
    for r in rows:
        if r[key_col] in edits:
            seen.add(r[key_col])
            if edits[r[key_col]](r):
                changed += 1
    missing = sorted(set(edits) - seen)
    if missing:
        raise SystemExit(f"ERROR: {path.name} has no row for {missing}")
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"  {path.name}: {changed} row(s) edited")


def _append(r, text, *, confidence=None):
    """Append a marked note once. Returns False if this file's marker is already present.
    The tier-1 marker is a different string, so tier 1's edits are untouched and both files
    remain independently idempotent."""
    if MARK in r["notes"]:
        return False
    r["notes"] = (r["notes"] + " " + MARK + " " + text).strip()
    r["last_verified_date"] = VERIFIED
    if confidence:
        r["confidence"] = confidence
    return True


# ═══════════════════ programs.csv ═══════════════════

def special_needs_resourcing(r):
    """H208 — Children's Inclusion Services. NOT a new row: prog_special_needs_resourcing
    already carries the province-wide programme and already names Community Living Hamilton as
    Hamilton's delivery agent. What the CLH page adds is four facts the carried row does not
    have, and one of them corrects a near-universal parental assumption."""
    return _append(r, (
        "DEPTH — HAMILTON. Source: communitylivinghamilton.com/services-supports/for-children-"
        "youth/child-care-supports/, 200 LOADED-OK, body read 2026-08-20. The delivery agent was "
        "already carried; these four things were not. ** (1) THE HAMILTON PROGRAMME HAS A NAME A "
        "PARENT WILL ACTUALLY HEAR: \"Children's Inclusion Services\". The carried row knew the "
        "agent, not the local brand. ** (2) THE MECHANIC, VERBATIM, AND IT CORRECTS A "
        "NEAR-UNIVERSAL PARENTAL ASSUMPTION: \"a childcare provider or Resource Consultant can "
        "request enhanced classroom support. This may include the time-limited assignment of an "
        "Inclusion Facilitator to assist the entire classroom—not just one child—by modeling "
        "inclusive practices and supporting adaptations that benefit everyone.\" FAMILIES ASK FOR "
        "SPECIAL NEEDS RESOURCING EXPECTING A 1:1 AIDE. IT IS NOT A 1:1 AIDE, AND IT IS "
        "TIME-LIMITED. Telling a parent that before they ask is worth more than a second row would "
        "have been. Two roles on the ground: Resource Consultants and Inclusion Facilitators. "
        "** (3) THE NAMED PARTNER SET, verbatim: \"Alongside our partners, including Ron Joyce "
        "Children's Health Centre, Early Words and Affiliated Services for Children & Youth\" — "
        "which independently matches the separately-built Hamilton lead-agency map, and is the "
        "corroboration leg. ** (4) A DIRECT PHONE INTO THE PROGRAMME where the carried row had "
        "only \"the child-care programme refers\": Children's Inclusion Services team, "
        "905-528-0281. Also carried: the transition hook, \"assist with transitions—such as moving "
        "into the school system.\" ⚠ ONE THING THE REGISTER ASSERTS THAT THE PAGE DOES NOT: the "
        "register records \"free to families (CMSM-funded)\". THE CLH PAGE SAYS NOTHING ABOUT "
        "COST. The \"free\" fact is carried provincially on this row and is fine to keep — but do "
        "not cite the CLH page for it. ⚠ Catchment claim, verbatim: \"Community Living Hamilton is "
        "proud to have been selected as the provider of Special Needs Resourcing in the City of "
        "Hamilton.\" No date renders on the page; the currency leg is the org's 2026 site rebuild "
        "and its 2026/07 document uploads."))


PROGRAM_EDITS = {
    "prog_special_needs_resourcing": special_needs_resourcing,
}


# ═══════════════════ local_resources.csv ═══════════════════

def rjchc(r):
    """H124 — the ADP device-category registrations. A SECOND depth edit on loc_rjchc, after
    the routing-rule edit that shipped in tier 1. Not its own row: a registry entry is an
    attribute of an organisation we already carry, not a service a family attends, and the
    six-test bar cannot be met by a registry (no eligibility prose, no catchment, no currency
    of service). The spec attaches two do-nots and they are the point of the edit."""
    return _append(r, (
        "DEPTH — THE ADP REGISTRATIONS, verified 2026-08-20 by WHOLE-FILE ENUMERATION of the "
        "ministry's open-data vendor lists, not by keyword search. Four resource CSVs downloaded "
        "and parsed in full from data.ontario.ca, every row read, all four resources "
        "last_modified 2026-03-25: communication_aids_vendors_en_march_2026.csv (88 rows), "
        "mobility_devices_vendors_en_march_2026.csv (1,173), hearing_aids_vendors_en_march_2026"
        ".csv (1,145) and telecommunication_device_vendors_en_march_2026.csv (33 province-wide). "
        "** HAMILTON HEALTH SCIENCES CORP HOLDS FIVE REGISTRATIONS ACROSS FOUR FILES: "
        "Communication Aids as a CLINIC; Communication Aids as an INDIVIDUAL AUTHORIZER; SEATING "
        "(inside the mobility file); HEARING AIDS; and a TELECOMMUNICATION DEVICE (TTY) "
        "registration. Within the mobility file HHS appears under SEATING ONLY — the Hamilton "
        "rows for Ambulation Aids, Manual Wheelchairs and Power Wheelchairs are all commercial "
        "vendors (AGTA, C & Dc Orthopaedic, Essential Home Care, First Place Pharmacy, "
        "Independent Abilities Group, Limeridge Medical Pharmacy, Main Street Health Recovery, "
        "Motion Hamilton, Rexall, Wellwise). The TTY file is the striking one: 33 rows in the "
        "whole province and EXACTLY TWO IN HAMILTON — HHS and Canadian Hearing Services "
        "(loc_chs_hamilton). ** ⚠ DO-NOT #1 — THE ADDRESS DISCREPANCY IS SETTLED AND THE TWO "
        "ADDRESSES MUST NOT BE MERGED. 325 Wellington St N is the family-facing SERVICE address, "
        "published on every clinic page loaded 2026-08-20. 237 Barton St E is Hamilton General "
        "Hospital's address, used by the ADP registry as the CORPORATE address of the registered "
        "vendor entity \"Hamilton Health Sciences Corp\" (the registry writes it as \"237 Barton "
        "St E., c/o RJCHC\"). NEVER PUBLISH 237 BARTON ST E TO A FAMILY AS AN RJCHC ADDRESS. "
        "** ⚠ DO-NOT #2 — NEVER PUBLISH THE REGISTRY E-MAIL ADDRESSES TO A FAMILY. They are ADP "
        "administrative mailboxes belonging to named staff, and the comm-aids list demonstrably "
        "belongs to a different service: P&O-ProstheticsEstimates@HHSC.CA is the Prosthetics & "
        "Orthotics estimates box. The family-facing address is tacinfo@hhsc.ca, from the "
        "Technology Access Clinic's own page (prog_rjchc_technology_access_clinic). ** ⚠ A "
        "REGISTRY PROVES EXISTENCE AND CATCHMENT, NEVER CURRENCY OF THE SERVICE. All five "
        "clinic-level currency legs come from the HHS pages, not from here; the march_2026 "
        "filename and the 2026-03-25 resource timestamp date the REGISTRATION and nothing else. "
        "The three clinic rows this supports are prog_rjchc_technology_access_clinic, "
        "prog_hhs_adult_wheelchair_seating and prog_hhs_audiology_clinic."))


def dsohnr(r):
    """H136 — the by-product that outranked the candidate that produced it. A SECOND depth edit
    on loc_dsohnr, after the tier-1 edit that confirmed the Hamilton direct line."""
    return _append(r, (
        "DEPTH — THE FULL PER-AREA DIRECT-DIAL LIST, first-party. Source: dsohnr.ca/contact-us/ "
        "and dsohnr.ca/contact/, both 200 LOADED-OK 2026-08-20. Our row carried exactly one "
        "number (1-877-376-4674) and no e-mail. DSOHNR's own contact page publishes, verbatim: "
        "\"Toll-Free Phone: 1-877-DSO-HNR4 / 1-877-376-4674 · Hamilton: 905-297-5604 · Brant: "
        "905-512-0010 · Niagara: 289-477-5305 · Haldimand, Norfolk, Six Nations, New Credit: "
        "905-296-0104 · Email: info@dsohnr.ca · Address: 140 King Street East, Suite 4, Hamilton, "
        "ON, L8N 1B2 · TTY: 905-667-0672 · Toll-Free Fax: 1-844-777-6663 · Hours: Monday – "
        "Friday: 8:30 am – 4:30 pm\". So the Red Book's 905-297-5604 is NOT a competing number to "
        "reconcile — it is DSOHNR's own Hamilton direct line, first-party confirmed, and a family "
        "in Brant, Niagara or Haldimand-Norfolk has a direct line of their own that our row did "
        "not carry. ⚠ dsontario.ca/dso-offices/hamilton-niagara-region 404s today — the province's "
        "office index no longer holds that path; use dsohnr.ca as the source. THE ROW THIS RODE "
        "IN WITH: loc_choices_association, whose own route reads \"Referral through Developmental "
        "Services Ontario (DSO) Hamilton 905-297-5604\"; DSO is also the adult door on "
        "prog_clh_respite_charlton and the residential door on loc_beth_tikvah_hamilton."))


def community_living_hamilton(r):
    """H208's second half — the contact facts the register does not have."""
    return _append(r, (
        "DEPTH — CONTACT FACTS THE REGISTER DID NOT HAVE, all from CLH's own pages loaded "
        "2026-08-20 (eight CLH URLs, all 200, bodies read). ⚠ CLH'S E-MAIL DOMAIN IS clham.com, "
        "NOT communitylivinghamilton.com — info@clham.com, decoded from the Employment page's "
        "Cloudflare data-cfemail obfuscation. Fax 905-528-5156. THE HAMILTON NAME FOR SPECIAL "
        "NEEDS RESOURCING IS \"CHILDREN'S INCLUSION SERVICES\", with its own team line on "
        "905-528-0281 — see the matching depth edit on prog_special_needs_resourcing, which "
        "carries the mechanic (an Inclusion Facilitator for the whole classroom, NOT a 1:1 aide). "
        "FIVE CLH PROGRAMME ROWS NOW HANG OFF THIS ORGANISATION: "
        "prog_clh_passport_ssah_fund_mgmt (10% Passport fund management, and CLH fronts the "
        "cost), prog_clh_respite_charlton (two streams, two referral doors), "
        "prog_clh_in_the_know_on_the_go, prog_clh_dragonfly_adventures (18+ despite the name) and "
        "prog_clh_employment_services (two gates: any disability 16+, developmental 18+). "
        "⚠ communitylivinghamilton.com/respite/ 404s — do not store it. Currency: the org's 2026 "
        "site rebuild plus a 2026-2029 Strategic Plan and a 2025-26 Annual Report uploaded "
        "2026/07; no individual programme page carries a date, which is why the CLH programme "
        "rows lean on their live registration calendars for currency."))


def lawson_ministries(r):
    """H274 — the row carries overview_url and contact_url only: no address, no phone, no email.
    address and phone are SERVED fields and are currently empty, so this edit changes what the
    model can say, not only what the store records."""
    changed = _append(r, (
        "DEPTH — THE OWN-SITE READ THE REGISTER SKIPPED. Address, phone and e-mail added to this "
        "row (they were empty): 533 Main St E, Hamilton ON L8M 1H9 · (905) 527-6212 · "
        "HamiltonLM.Hello@salvationarmy.ca. Source: lawsonministries.org/d-a-r-e-and-learning-"
        "for-life/, 200 LOADED-OK 2026-08-20, plus Red Book 12666 (Last Full Update 2026-02-02). "
        "⚠ THE REGISTER'S URL 301s: /our-services/d-a-r-e-and-learning-for-life/ redirects to "
        "/d-a-r-e-and-learning-for-life/ — store the canonical, not the redirect. THE D.A.R.E. "
        "PROGRAMME NOW HAS ITS OWN ROW, prog_lawson_dare, with a named case manager (Ruby Gill, "
        "905-527-6212 x226, rupinder.gill@salvationarmy.ca), the Juchniewicz DARE Learning "
        "Centre, and the Mohawk College partnership the site heads \"LET'S LEARN\" while its URL "
        "slug and footer still say \"Learning for Life\". ** THE BIGGEST FINDING HERE IS NOT THE "
        "PROGRAMME: Lawson's own navigation lists a full service menu the sweep walked NONE of — "
        "Camp Smores N' Snores · Commuting Confidently · CPS Adult Day Services · D.A.R.E and "
        "Lets Learn · Fee For Service · Paparella Innovative Art Program · Residential Supports · "
        "S.A.F.E. Hub · SIL – Supported Independent Living · Spiritual Care. That is at least "
        "four more candidate rows sitting in plain sight at an organisation Layer 1 already "
        "carries — an adult day service, a travel-training programme, a purchasable "
        "fee-for-service stream and a camp — and it is convergence evidence that the Hamilton "
        "sweep had not finished. Recommend to the pool."))
    if changed:
        if not (r["address"] or "").strip():
            r["address"] = "533 Main St E, Hamilton, ON L8M 1H9"
        if not (r["phone"] or "").strip():
            r["phone"] = "905-527-6212"
    return changed


def autism_ontario(r):
    """H210 — a CORRECTION, both sides quoted. The spec's verdict was BUILD-RESOURCE for a
    Hamilton row; loc_autism_ontario already exists as the province-wide organisation row, so a
    second row would duplicate it. What the verification actually produced that Layer 1 did not
    have is a correction to the carried row's REGION, plus a first-party Hamilton contact."""
    return _append(r, (
        "CORRECTION — HAMILTON IS IN AUTISM ONTARIO'S **SOUTH** REGION, NOT CENTRAL WEST. Our "
        "side, verified 2026-06-02, in this row's own notes: \"Hamilton is in the Central West "
        "Region.\" Their side, first-party from Autism Ontario's own site search loaded "
        "2026-08-20: five Hamilton events published under Autism Ontario's own region–city naming "
        "convention, each prefixed \"South – Hamilton –\" — \"South – Hamilton – A Hamilton "
        "Tiger-Cats Experience\" (Wednesday, August 26, 2026), \"South – Hamilton – Kyoto Claw "
        "Arcade for Autistic Adults\" (Saturday, August 29, 2026), \"South – Hamilton – Family "
        "Fun at Adventure Village in Hamilton\" (Saturday, September 5, 2026), \"South – Hamilton "
        "– Canadian Warplane Museum in Hamilton Family Tour\" (Saturday, September 26, 2026) and "
        "\"South – Hamilton – Chocolate Truffle Making for Autistic Adults\" (Tuesday, September "
        "29, 2026). That is Autism Ontario stating, in its own naming, which region Hamilton sits "
        "in — and five future-dated Hamilton-located events is also the currency leg. "
        "** FIRST-PARTY HAMILTON-REACHABLE CONTACT, which the row did not carry: South Region's "
        "own published address, verbatim — \"For any queries, please reach out to "
        "vanessa@autismontario.com\"; French-language services, \"Pour les services en français, "
        "veuillez envoyer un courriel à melanie@autismontario.com\". ⚠ E-MAIL ONLY — NO HAMILTON "
        "PHONE OR ADDRESS IS PUBLISHED. Say so plainly rather than borrowing the provincial "
        "number. ** URLs: store autismontario.com/region/south as the regional page and "
        "autismontario.com/programs-services/under-18/service-navigation as the OAP navigation "
        "stream. ⚠ NEVER STORE /chapters/hamilton — the /chapters/ scheme is RETIRED and 404s; so "
        "do /regions/... paths. (The site is Drupal, not WordPress, so a wp-json probe 404s and "
        "is not evidence of anything.) ⚠ THE OAP NUMBERS ON THE SERVICE-NAVIGATION PAGE BELONG TO "
        "OTHER BODIES, NOT TO AUTISM ONTARIO — carry them as such: AccessOAP, info@AccessOAP.ca, "
        "1-833-425-2445 for registration, account and general OAP questions; the Central Resource "
        "Team, oap@ontario.ca, 1-888-444-4530 for families registered with OAP but not yet "
        "connected to AccessOAP, childhood budgets and interim one-time funding. South Region "
        "also runs a Summer Camp and Children and Youth Programs. ⚠ Red Book node 18146 (\"South "
        "Region, Autism Ontario\") 403s to every fetch — a BLOCK recorded as a block, not a "
        "verified absence; the first-party evidence above stands on its own. WHY IT MATTERS: "
        "Layer 1 carries McMaster's OAP delivery for Hamilton but had no autism family "
        "association attached to the city, and \"Autism Ontario\" returned zero hits across five "
        "prior Hamilton finders."))


RESOURCE_EDITS = {
    "loc_rjchc": rjchc,
    "loc_dsohnr": dsohnr,
    "loc_community_living_hamilton": community_living_hamilton,
    "loc_lawson_ministries": lawson_ministries,
    "loc_autism_ontario": autism_ontario,
}

if __name__ == "__main__":
    print("W0 Part 2 Hamilton batch (tier 2) — depth edits and one correction")
    edit_csv(ROOT / "data" / "programs.csv", "program_id", PROGRAM_EDITS)
    edit_csv(ROOT / "data" / "local_resources.csv", "resource_id", RESOURCE_EDITS)
