#!/usr/bin/env python3
"""
r1_flip_barrie_orillia_covered.py — session R1, 2026-08-20. One-shot, idempotent.

THE DECISION. The Barrie/Orillia `covered`-flag question was deferred by the owner on
2026-08-20 ("flipping them is a core edit + full gate and implies complete local coverage")
to the retrieval-era crosswalk work, and the R1 block carries the wake-up: "decide it here
or re-defer with a reason, but do not let it fall between sessions."

DECIDED: FLIP. The reasoning, in the order it actually mattered.

1. The families are ALREADY SERVED, so the flag is not protecting anyone from an
   over-promise — it is withholding. `detect_locale("We live in Barrie")` returns
   `{areas: ['simcoe']}` today, the Simcoe slice attaches, and 27 programmes and 21 local
   resources reach a Barrie or Orillia family, including eight rows that exist for those
   two cities alone (Barrie's Transit Attendant Card, Property Tax Deferral, Inclusion
   Programs & Services, accessible parking, the Police Vulnerable Person Registry;
   Orillia's OWLS, its accessible fare provisions, its parking exemption).

2. What `covered=false` DID withhold is this row — the Job-2 mapping. Every other
   municipality in the area tells the model its DSO region, its home-care region, its
   children's treatment centre, its school boards and its Service System Manager. A Barrie
   family asking which board handles their child's IEP, or who their home-care region is,
   got nothing structured. That is a real answer we were declining to give.

3. It was also an INTERNAL CONTRADICTION, which is a live grounding hazard. The Simcoe
   slice header already lists Barrie and Orillia as municipalities of the area; the core
   behaviour block already names them as County-served; and the core's
   `geography_crosswalk (...)` enumeration and COVERAGE INDEX already carried them in the
   separated-cities tail — while the rows themselves said uncovered. The model was told
   both things at once.

4. The catchment is DOCUMENTED, not researched. County of Simcoe, first-party, read
   2026-08-20: "The County of Simcoe is composed of 16 member municipalities and, as an
   upper tier municipality, provides a wide-range of crucial public services to County
   residents in addition to providing paramedic and social and community services to the
   separated cities of Barrie and Orillia."
   (https://simcoe.ca/government/clk/municipal-partners/) and, on housing specifically:
   "As the provincially appointed Service Manager for this area, The County of Simcoe is
   responsible to plan, fund, and manage the County's social housing system, including
   services to the cities of Barrie and Orillia."
   (https://simcoe.ca/residents/housing/about/). The regional bodies corroborate it
   independently from the other direction: `loc_dso_central_east`, `loc_ctn_simcoe_york`
   and `loc_oh_athome_nsm` each already name Barrie and Orillia in
   `serves_municipalities`, and each was verified to the six-test bar.

5. Cost: two crosswalk rows into the Simcoe slice, plus the three core enumeration lines an
   area change always moves. That is a CORE EDIT and therefore a FULL GATE — which R1's
   batch already is, so the marginal cost is zero.

WHAT THIS DELIBERATELY DOES NOT DO. `former_municipalities` and `everyday_names` stay
EMPTY for both cities. Adding names is a ROUTING change with its own gate and its own
failure mode (a name that attaches the wrong slice serves a family the wrong region's
data), the bare city names already resolve unambiguously, and bundling a routing change
into a data batch is how a regression becomes unattributable. If Barrie's neighbourhood
names are worth carrying, that is its own change with its own exclusion diff.

Run from project root:  python3 scripts/r1_flip_barrie_orillia_covered.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CROSSWALK = ROOT / "data" / "geography_crosswalk.csv"
VERIFIED = "2026-08-20"

SHARED = {
    "service_area": "County of Simcoe",
    "cmsm": "County of Simcoe (Consolidated Municipal Service Manager / Service System Manager)",
    "dso_region": "Central East Region (DSO CER, operated by YSSN)",
    "oh_athome_region": "North Simcoe Muskoka",
    "ctc_name": "Children's Treatment Network of Simcoe York (CTNSY)",
    "school_boards": "Simcoe County DSB|Simcoe Muskoka Catholic DSB|CS Viamonde|CSC MonAvenir",
    "last_verified_date": VERIFIED,
    "confidence": "high",
    "covered": "true",
}

# The County's own words, quoted once here and referenced from both rows so the two cannot
# drift apart. Read 2026-08-20.
COUNTY_QUOTE = (
    "County of Simcoe, verbatim (simcoe.ca/government/clk/municipal-partners, read 2026-08-20): "
    "'The County of Simcoe is composed of 16 member municipalities and, as an upper tier "
    "municipality, provides a wide-range of crucial public services to County residents in "
    "addition to providing paramedic and social and community services to the separated cities "
    "of Barrie and Orillia.' On housing specifically (simcoe.ca/residents/housing/about, read "
    "2026-08-20): 'As the provincially appointed Service Manager for this area, The County of "
    "Simcoe is responsible to plan, fund, and manage the County's social housing system, "
    "including services to the cities of Barrie and Orillia.'")

COUNTY_DELIVERED = (
    "County-delivered for a family here: Ontario Works (the County runs an Ontario Works office "
    "in each city), child-care fee subsidy and Special Needs Resourcing, social / rent-geared-to-"
    "income housing, Ontario Renovates accessibility modifications, and discretionary "
    "health-related benefits. Adult developmental-services front door is DSO Central East Region "
    "(operated by Your Support Services Network / YSSN), shared with York Region. Passport "
    "funding is administered by Catulpa Community Support Services in Barrie — the Simcoe "
    "Passport agency, NOT YSSN, which is York's. Children's treatment and service navigation is "
    "the Children's Treatment Network of Simcoe York (CTNSY), also shared with York. Home care "
    "is Ontario Health atHome North Simcoe Muskoka. School boards: Simcoe County DSB (Eng "
    "public), Simcoe Muskoka Catholic DSB (Eng Catholic), CS Viamonde (Fr public, region-wide), "
    "CSC MonAvenir (Fr Catholic, region-wide). Non-coincident geographies.")

FLAG_NOTE = (
    "`covered` flipped false -> true 2026-08-20 (session R1). It had been a spine row since S1. "
    "The reason for the flip is in scripts/r1_flip_barrie_orillia_covered.py: the slice already "
    "attached, the local rows already served this city, and the core prose already named it — "
    "only this row's regional-body columns were withheld. `former_municipalities` and "
    "`everyday_names` are deliberately left EMPTY: adding names is a routing change with its own "
    "gate, and the bare city name already resolves unambiguously.")

ROWS = {
    "Barrie": dict(SHARED, notes=(
        "SEPARATED SINGLE-TIER CITY. Barrie governs itself and is NOT a member municipality of "
        "the County of Simcoe — bridge as 'the County of Simcoe, which delivers Barrie's social "
        "services', NEVER 'the County of Simcoe, which Barrie is part of', which is false and is "
        "the mistake the two-tier phrasing invites. " + COUNTY_QUOTE + " " + COUNTY_DELIVERED +
        " CITY-delivered and Barrie's own, so a County answer does not cover them: Barrie Transit "
        "and its Transit Attendant Card (prog_barrie_attendant_card), Inclusion Programs & "
        "Services — adapted and integrated recreation with 1:1 support at extra cost and not "
        "guaranteed for the slot you ask for (prog_barrie_inclusion_services), the Property Tax "
        "Deferral Program — ODSP at any age or 65+, interest free, a DEFERRAL not a rebate, "
        "re-apply every year by August 31 (prog_barrie_property_tax_deferral), free parking in "
        "ANY municipal paid space on a provincial accessible permit "
        "(prog_barrie_accessible_parking), and the Barrie Police Service Vulnerable Person "
        "Registry (prog_barrie_vulnerable_person_registry). Simcoe County LINX inter-municipal "
        "routes connect Barrie to the County towns, but Barrie's conventional and specialized "
        "transit is the City's, not the County's. " + FLAG_NOTE)),
    "Orillia": dict(SHARED, notes=(
        "SEPARATED SINGLE-TIER CITY. Orillia governs itself and is NOT a member municipality of "
        "the County of Simcoe — bridge as 'the County of Simcoe, which delivers Orillia's social "
        "services', NEVER 'the County of Simcoe, which Orillia is part of'. " + COUNTY_QUOTE +
        " " + COUNTY_DELIVERED +
        " CITY-delivered and Orillia's own: OWLS, the Orillia Wheelchair Limousine Service — "
        "application-based curb-to-curb specialized transit, book at least 24 hours and up to a "
        "month ahead, first come first served (prog_orillia_owls); Orillia Transit's accessible "
        "fare provisions — one flat $2.00 adult/senior fare, CNIB card rides free, support person "
        "free on both conventional transit and OWLS, applied for separately "
        "(prog_orillia_transit_accessible_fares); and free parking ONLY in a MARKED accessible "
        "space (prog_orillia_accessible_parking) — NARROWER than Barrie's exemption, and the "
        "difference gets people ticketed. Simcoe County LINX Route 3 (Barrie-Orillia) and Route 6 "
        "(Midland-Orillia) connect Orillia to the County towns. " + FLAG_NOTE)),
}


def main() -> int:
    with CROSSWALK.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    changed = []
    for r in rows:
        patch = ROWS.get(r["municipality"])
        # Guard: match on the SPINE shape, not on the name alone. Since S1 two municipalities
        # can share a name, and a blind name match is exactly the bug that handed the City of
        # Hamilton the Township of Hamilton's designation when the spine was seeded.
        if not patch or r["municipality_type"] != "single_tier" or r["designation"] != "City":
            continue
        if r.get("covered") == "true" and r.get("service_area") == patch["service_area"]:
            continue  # already applied — idempotent
        r.update(patch)
        changed.append(r["municipality"])

    if not changed:
        print("no change — Barrie and Orillia are already covered")
        return 0

    with CROSSWALK.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"flipped covered=true and filled the regional-body columns for: {', '.join(changed)}")
    print("Now run: sh scripts/regenerate_artifacts.sh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
