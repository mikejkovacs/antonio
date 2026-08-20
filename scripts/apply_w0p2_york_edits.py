#!/usr/bin/env python3
"""
apply_w0p2_york_edits.py — W0 Part 2's York CORRECTION AND DEPTH EDITS (one-shot, idempotent).

Companion to add_w0p2_york_rows.py. Every edit below is a verified fact from
notes/w0p2_pool/york/verify_york_build.md and its cluster files (_verify_york_part_V1..V4.md),
verified live 2026-08-20, applied to a row we already carry. Idempotent: each edit checks for
its own marker (or its own end state) before writing.

Two edits are NOT appends and must be read before running:
  · prog_york_home_repair_program — its four URL fields are EMPTIED, not repointed. The row is
    a POSITIVE ABSENCE on six legs and this is not a confidence downgrade: a wrong URL on a
    dead programme is worse than no URL, because it looks like verification. The PHONE item
    stands and stays PHONE — absence of records is not cancellation.
  · prog_hrps_vulnerable_person_registry (HALTON) — an exact-span replacement inside `notes`,
    shipped in the SAME COMMIT as York's Project Lifesaver row, because shipping that row is
    what arms the defect. Halton's four-leg verification is untouched; only the scope of the
    sentence changes.

Run from project root:  python3 scripts/apply_w0p2_york_edits.py
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"
DEPTH = "W0P2 YORK DEPTH (2026-08-20):"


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
    for missing in sorted(set(edits) - seen):
        sys.exit(f"ERROR: {path.name} has no row {missing!r} — refusing to write a partial edit")
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"  {path.name}: {changed} row(s) edited")


# ── programs.csv ────────────────────────────────────────────────────────────────────────

def home_repair(r):
    """CS-1. POSITIVE ABSENCE on six legs. EMPTY the URLs; fix a figure stale since Nov 2014."""
    if not r["overview_url"] and "$7,500" in r["typical_annual_value_notes"]:
        return False
    r["plain_language_summary"] = (
        "We cannot confirm this programme is still running, and you should know that before you "
        "count on it. York Region ran a Home Repair Program giving low- and moderate-income "
        "homeowners grants — not loans — for accessibility work like ramps, grab bars, stair lifts "
        "and bathtub-to-shower conversions, and for critical repairs like a failing furnace. "
        "Seniors, people with disabilities and low-income households were all eligible. But it has "
        "had no live page on york.ca since 2016, it is absent from the Region's own site search, "
        "site navigation and the regional service directory, and no cancellation was ever "
        "announced. Call Access York at 1-877-464-9675 and ask for Housing Services before you "
        "plan around it. If it does still run, the last published limits were $7,500 per grant "
        "with a $15,000 lifetime maximum."
    )
    r["typical_annual_value_high"] = "7500"
    r["typical_annual_value_notes"] = (
        "Last published figures, from a Council report adopted April 21, 2016: the November 2014 "
        "update 'raised the single-grant limit from $5,000 to $7,500, and introduced a life-time "
        "maximum of $15,000 for homeowners who may need assistance in subsequent years'. The 2015 "
        "thresholds were a home-value limit of $424,175 and an income limit of $77,269 — set at "
        "'the 40th percentile of the income range in York Region', indexed annually to the "
        "Regional Official Plan's affordable home-ownership threshold, with households up to 5% "
        "over either limit admissible 'provided there are extenuating circumstances'. ⚠ THESE ARE "
        "2015 FIGURES AND THE CURRENT VALUES ARE UNPUBLISHED — never quote them as today's. The "
        "programme's annual budget was $300,000, and 2015 activity was 54 grants totalling "
        "$282,897 (94% of budget), of which 77% of recipients were seniors."
    )
    r["diagnosis_gate_notes"] = (
        "⚠ DISABILITY IS ONE OF THREE QUALIFYING ROUTES, NOT A GATE. From the 2016 Council report: "
        "'The program initially limited eligibility to seniors and people with disabilities. One of "
        "the 2014 Council-approved updates... was expanding eligibility to low-income households "
        "who are not seniors or people with disabilities.' So a low-income homeowner qualifies "
        "without a disability, and a disabled homeowner does not need to be a senior. The "
        "accessibility stream is oriented to physical and mobility needs (ramps, grab bars, stair "
        "lifts, bathtub conversion); the critical-repair stream is need-based. No diagnosis list "
        "was ever published."
    )
    r["overview_url"] = ""
    r["eligibility_url"] = ""
    r["apply_url"] = ""
    r["action_url"] = ""
    r["confidence"] = "low"
    r["last_verified_date"] = VERIFIED
    r["notes"] += (
        " " + DEPTH + " ⛔ THE URL FIELDS WERE EMPTIED, NOT REPOINTED, AND THAT IS THE CORRECTION. "
        "All four previously resolved to york.ca/support/housing/ — a real, current, well-"
        "maintained hub which, loaded 2026-08-20 (200, 223,877 bytes, 21,460 characters of body), "
        "names sixteen programmes and contains ZERO occurrences of 'repair', 'home repair' or "
        "'Renovate'. A wrong URL on a dead programme is worse than no URL, because it looks like "
        "verification: a caregiver clicking apply_url landed somewhere plausible that offered them "
        "nine other things and gave no signal the thing they came for was gone. There is no "
        "correct york.ca page to point at. POSITIVE ABSENCE ON SIX LEGS, four re-verified "
        "2026-08-20 and two of those new: (1) the Region's own sitemap (3,292 URLs) does not "
        "contain it [sweep]; (2) the 582-document /resource/ policy library does not contain it "
        "[sweep]; (3) Council's Subject Index under H, Nov 2022 - Jun 2026, does not contain it, "
        "and an exact-phrase eSCRIBE search finds it in ONE document, the Committee of the Whole "
        "package of 2023-04-13, and nothing after [sweep]; (4) york.ca's own search (?search=, not "
        "the decoy ?keys=) returns 'Results 1 - 5 of 5', all council or committee records dated "
        "April 2016 and November 2014, and zero live pages; (5) the regional service directory's "
        "'Home Maintenance and Repair - York Region' category lists Mr. Fix Senior, the "
        "nine-municipality Snow Removal Assistance Network, CANES, CHATS, Snow Angels and Tarion "
        "— and no York Region home-repair grant; (6) the Housing Solutions 2022 Progress Report "
        "and 2023 Action Plan contains zero occurrences of 'home repair' — a live homeowner grant "
        "absent from its own programme's annual accounting [sweep]. NEW LEGS: york.ca renders its "
        "entire authored global navigation on every page and it contains ZERO occurrences of "
        "'repair' — stronger than a crawl, because it is the site's own menu of what it offers; "
        "and the directory's 'See Also' cross-link space is likewise empty. CAVEAT that must "
        "travel with leg 4: york.ca's on-site search does not index PDF text, so leg 4 alone is "
        "not an absence; legs 5, 7 and 8 are not site-search based and are what make this "
        "positive. ⛔ THE PHONE ITEM STANDS AND STAYS PHONE: no termination date was found by "
        "anyone, and the delegated-authority clause explains why — 'the Commissioner... approves "
        "all projects and allocations' — so a quiet wind-down leaves no council paper. ABSENCE OF "
        "RECORDS IS NOT CANCELLATION; do not convert this row to a ship or to a deletion by "
        "inference. ⚠ CITATION CORRECTION: this row's two hard-won notes — York DECLINED Ontario "
        "Renovates for homeowners, and the $50,000 forgivable loan is the housing-PROVIDER stream "
        "— are KEPT, but they are NOT ratified by the April 2016 Council report (york.ca/media/"
        "62766/download), which was fetched and grepped and contains neither 'Renovates' nor "
        "'forgivable'. They came from the 2014 report. A correct fact attached to the wrong "
        "document is a citation that fails silently the first time anyone checks it."
    )
    return True


def mobility_on_request(r):
    """CS-2. Live fares, written to be true in both windows; the fare BAND, not just the adult line."""
    if "$4.24" in r["typical_annual_value_notes"]:
        return False
    r["typical_annual_value_notes"] = (
        "Fare is the same as a regular YRT trip. Since July 1, 2026 the adult fare is $4.24 by "
        "PRESTO and $4.65 by cash, credit or debit (a 3% increase approved in the Region's 2026 "
        "budget; the previous fares were $4.12 and $4.50). ⭐ QUOTE THE BAND, NOT JUST THE ADULT "
        "FARE: YRT's own chart defines Adult as ages 20-64, Youth as 13-19 ($3.29 PRESTO), "
        "Children as 6-12 ($2.60 PRESTO), and children five and under ride free — so a large share "
        "of the people we serve are not 'adults' for fare purposes, and quoting $4.24 overstates "
        "the cost of a trip by $0.95 for a teenager and $1.64 for a child. Cash, credit and debit "
        "are $4.65 flat for every age. There is no separate registration fee for Mobility "
        "On-Request. Also live: PRESTO fare capping, and 'Ride to GO' — free YRT travel with a "
        "valid GO fare."
    )
    r["last_verified_date"] = VERIFIED
    r["notes"] += (
        " " + DEPTH + " Fares re-read live from yrt.ca/en/fares-and-passes/fare-chart.aspx "
        "(200, 106,103 bytes), whose own wording is now past tense: 'Fares increased on July 1, "
        "2026.' The row previously carried $4.12/$4.50 with the forward-looking clause 'YRT fares "
        "increase July 1, 2026' — seven weeks after the event. ⚠ URL REPOINT: the old "
        "yrt.ca/en/fares/fare-prices.aspx path 404s today; the tree moved to /en/fares-and-passes/, "
        "and the live fare chart is at /en/fares-and-passes/fare-chart.aspx. The programme NAME is "
        "correct and current — do not rename; the 'Mobility Plus' alias already carried is right. "
        "⚠ AND THE RELATED ABSENCE, NARROWED: YRT has no reduced fare for a RIDER'S OWN disability "
        "— fares are set by age only, and a disabled adult pays the full $4.24/$4.65. What does "
        "exist is the Support Person Assistance Card (prog_york_yrt_support_person_card), which "
        "carries a companion free; TAP (prog_york_tap), which is income-based, not "
        "disability-based; and this service at the same fare. 'No disability fare on YRT' reads to "
        "a caregiver as 'being disabled gets you nothing on the bus', and that is false. Unlike "
        "Milton and Oakville, York publishes no disability concession for the rider."
    )
    return True


def tax_deferral(r):
    """The tax-deferral rebuild: by-law number, three formulations, the deadline, two hidden gates."""
    if "A-0339" in r["notes"]:
        return False
    r["plain_language_summary"] = (
        "If you own your home in York Region, have a low income and receive ODSP (or GAINS for the "
        "Disabled, or Social Assistance Reform Act disability amounts), you can postpone the yearly "
        "INCREASE on your property tax bill — interest-free — until the home is sold. You apply to "
        "your own town or city's tax office, not to the Region, and you have to re-apply EVERY "
        "year: eight of the nine municipalities set the deadline at September 30. Two things worth "
        "knowing before you apply: several towns say the deferred amount may be registered as a "
        "lien on your property, and Markham and Richmond Hill will not process a deferral if your "
        "tax account is already in arrears. And if you cannot produce an ODSP or GAINS slip but you "
        "are between 55 and 64 with a low income, there is a separate partial deferral you may "
        "qualify for instead — nobody advertises it."
    )
    r["diagnosis_gate_notes"] = (
        "⚠ THE DISABILITY TEST IS RECEIPT-BASED, NOT DTC-BASED — the row previously had this "
        "backwards, and no York town publishes DTC eligibility on its own. All nine were loaded "
        "2026-08-20. THE TEST: receipt of ODSP, Social Assistance Reform Act disability amounts, or "
        "GAINS for the Disabled — PLUS, in Whitchurch-Stouffville, Newmarket, Markham and Aurora, "
        "you must ALSO be eligible to claim the disability amount under the Income Tax Act (the "
        "DTC). Income must be $23,000 or less for one person, $40,000 or less for a family of two "
        "or more. THREE FORMULATIONS, and the wording varies by town: CONJUNCTIVE (receipt AND DTC) "
        "in Whitchurch-Stouffville, Newmarket, Markham and — on its FORM only, its page publishes "
        "no test at all — Aurora; RECEIPT-ONLY in East Gwillimbury, Georgina, Richmond Hill and "
        "King; and CATEGORY LABEL ONLY, with no test on the page, in Aurora, King and Vaughan. "
        "⛔ A family that is DTC-eligible but NOT receiving ODSP, SARA disability amounts or GAINS "
        "will be refused in all nine towns — check your own town's page or form before assuming "
        "you qualify or do not. ⭐ THE 55-64 FALLBACK, and it is exactly for the family this row "
        "used to mis-advise: the regional application also carries a PARTIAL deferral for a "
        "'Low-Income Senior' aged 55 to 64 — age and income only, NO disability test — where a "
        "reassessment-year increase exceeds $100. It is inside our population and it is a route no "
        "one has told them about. Do not model it as a disability stream. The 65+ full stream is "
        "out of V1 scope; the disability stream has no age floor."
    )
    r["typical_annual_value_notes"] = (
        "The benefit is the deferred portion of the annual property-tax INCREASE (Regional, local "
        "and Provincial portions), not a fixed payout. Interest-free; repaid in full on sale or "
        "transfer of title, except a transfer to a spouse. ⚠ TWO LIMITS THE ROW PREVIOUSLY MISSED: "
        "East Gwillimbury, Richmond Hill and Aurora all publish that 'The amount of the tax "
        "deferral may be registered as a lien against the owner's property' — a lien shows on a "
        "title search and affects refinancing, which is not the same fact as 'repay on sale'. And "
        "East Gwillimbury, Newmarket, Markham, Richmond Hill and Aurora publish a ceiling: 'The "
        "cumulative amount of the deferred and outstanding taxes (including interest) cannot exceed "
        "75% of the assessed value of the property.'"
    )
    r["program_mechanics"] = (
        "Defers all or part of the annual increase (Regional + local + Provincial portions) on the "
        "principal residence; the property must be in York Region and owned by the applicant or "
        "their spouse as of January 1 of the taxation year. You apply to the LOWER-TIER tax office "
        "where the property sits. ⛔ THE ARREARS BAR — you must be current to defer: Markham, 'In "
        "order to qualify for the Tax Deferral, all taxes must be received in full by September 30 "
        "of the year for which the application refers'; Richmond Hill, 'If the account is in "
        "arrears, a tax deferral cannot be processed.' (Markham publishes a separate Low-Income "
        "Seniors Property Tax Assistance Program that forgives late-payment charges on arrears and "
        "then enrols you in the deferral — 65+/GIS only, so out of our population, but it is the "
        "named door for a Markham family in arrears.) Deferred balance repaid on sale or title "
        "transfer, spousal transfer exempt."
    )
    r["eligibility_url"] = ""
    r["apply_url"] = ""
    r["last_verified_date"] = VERIFIED
    r["notes"] += (
        " " + DEPTH + " ⭐ THE LEGAL ANCHOR IS York Region By-law No. A-0339-2004-026, as amended "
        "by By-law No. 2008-17 — NOT A-0399. Richmond Hill's application form (Rev. 2026-01-07) "
        "and King's form both print A-0339, King's twice and naming the amending instrument; East "
        "Gwillimbury's page prints A-0399 and its sentence also misspells 'Pursuant'. Two "
        "controlled application forms against one web page: East Gwillimbury has a transposed "
        "digit. Do not propagate it and do not silently correct the towns' quotes when reproducing "
        "them. ⏰ DEADLINE: September 30 in EIGHT of the nine, each confirmed on that town's own "
        "page or form 2026-08-20 (Vaughan, Richmond Hill, Newmarket, East Gwillimbury, "
        "Whitchurch-Stouffville, Markham, Aurora — form only — and King). GEORGINA PUBLISHES NO "
        "DEADLINE, on its page or on its 2026-07 fillable form, and its silence looks deliberate: "
        "the very next programme on the same page does say 'This program must be applied for "
        "annually.' A deadline cannot be inferred from neighbours — confirm with Georgina Revenue, "
        "revenue@georgina.ca / 905-476-4301. This is an ANNUAL re-application, so existing "
        "recipients must re-apply too. ⚠ URL FIX: eligibility_url and apply_url were EMPTIED, and "
        "york.ca/york-region/regional-property-taxes kept as overview_url only. The row told the "
        "family three times to apply at their local tax office and then linked them to the Region, "
        "where they cannot apply. A single regional apply_url is not repairable by pointing it "
        "somewhere better — there are nine right answers. THE NINE ROUTES, all live 2026-08-20: "
        "VAUGHAN vaughan.ca/residential/property-tax-assessment/tax-payments-and-assistance, "
        "Service Vaughan 905-832-2281, service@vaughan.ca (browser-lane-only host) - RICHMOND HILL "
        "richmondhill.ca/en/online-services/Tax-Assistance-Programs.aspx, 905-771-8949, "
        "revenue@richmondhill.ca - MARKHAM markham.ca/permits-licences-taxes/property-taxes/"
        "tax-relief-and-rebates, 905-477-5530, etax@markham.ca (the deferral body is inside a "
        "collapsed accordion) - NEWMARKET newmarket.ca/resident-services/property-taxes/"
        "property-tax-rebates, 905-953-5300 ext. 2140, taxes@newmarket.ca - AURORA "
        "aurora.ca/town-services/apply-register-and-pay/property-taxes/, Access Aurora "
        "905-727-1375, tax@aurora.ca (page has no test or deadline; both are on the form) - KING "
        "king.ca/propertytaxes, Finance 905-833-5321 ext. 4572 - EAST GWILLIMBURY "
        "eastgwillimbury.ca/en/municipal-services/tax-rebate-and-incentive-programs.aspx, "
        "905-478-4282 - GEORGINA georgina.ca/municipal-government/taxes/"
        "tax-rebate-and-incentive-programs, revenue@georgina.ca - WHITCHURCH-STOUFFVILLE "
        "townofws.ca/live/property-taxes/tax-appeals-rebates-and-grants/, 905-640-1900 ext. "
        "2462/2240, revenue@townofws.ca. ⚠ FRESHNESS TRIGGER, now overdue: Regional Council "
        "approved a review of the Low-Income Seniors and Persons with Disabilities Tax Relief "
        "Program on 2024-03-27 and said initial survey findings would be reported in 2025; nothing "
        "has been reported. The $23,000/$40,000 thresholds are not indexed on any page and should "
        "not be restated as settled. ⚠ EAST GWILLIMBURY ALSO OFFERS A SECOND DEFERRAL WE DO NOT "
        "CARRY — 'The Town also has a similar deferral option for water/wastewater' (form at "
        "forms.eastgwillimbury.ca/Taxes_Water_Sewer/Seniors-Low-Income-Deferral-Water-Application). "
        "Its eligibility prose is unread; do NOT infer it from this row."
    )
    return True


def housing_stability(r):
    """CS-3. Four URLs 301. HPP is an EDIT to this row, not a new row — the row already said so."""
    old = "https://www.york.ca/support/financial-assistance/rent-and-utility-assistance"
    new = "https://www.york.ca/support/housing/rent-and-utility-assistance"
    if r["overview_url"] == new:
        return False
    for col in ("overview_url", "amount_url", "eligibility_url", "apply_url"):
        if r[col] == old:
            r[col] = new
    r["last_verified_date"] = VERIFIED
    r["notes"] += (
        " " + DEPTH + " ⚠ URL REPOINT — all four URL fields resolved to a 301: "
        "york.ca/support/financial-assistance/rent-and-utility-assistance now redirects to "
        "york.ca/support/housing/rent-and-utility-assistance. That was the row's ONLY real defect: "
        "a correction claim that it was 'scoped too wide' and needed the recipient gate, the "
        "two-year lockout, the correct phone number and a new HPP row was checked against the row "
        "itself and is 80% refuted — the gate is here, the lockout is here twice (in prose and in "
        "renewal_interval_years), the 1-888-256-1112 line is here, and HPP is named, characterised "
        "and its exclusion recorded as a deliberate decision. THE HOMELESSNESS PREVENTION PROGRAM "
        "IS AN EDIT, NOT A ROW, and here is what a family needs so they are not bounced: HPP is for "
        "York residents who are homeless or at risk of homelessness and are NOT receiving OW or "
        "ODSP (the Region's own words on the live page); its door is ACCESS YORK 1-877-464-9675, "
        "Mon-Fri 8:30-4:30, TTY 711 — NOT the 1-888-256-1112 Housing Stability line; its published "
        "income limits are 1 person $47,952 - 2 $67,814 - 3 $83,056 - 4 $95,904 - 5 $105,224 - 6 "
        "$117,458 - 7+ $126,870; and it covers things this programme does not, including 'First and "
        "last month's rent', 'Assistance with mortgage payments or arrears' and 'Landlord and "
        "tenant mediation'. HPP has no disability eligibility prose at all — it is purely "
        "income-tested, which is why it stays routing knowledge under the disability-relevance "
        "inclusion rule rather than becoming a row. FOLLOW-UP, both programmes: contact at 'two "
        "weeks, one month, three months and six months after receiving benefits'."
    )
    return True


def tap(r):
    """The one TAP edit that must ship: the sunset has to reach SERVED prose, not sit in notes."""
    if "December 31, 2026" in r["plain_language_summary"]:
        return False
    r["plain_language_summary"] += (
        " ⚠ TAP is approved to run until December 31, 2026 and spots are limited — the page says "
        "'There are a limited number of spots available.' It has not yet been confirmed for 2027, "
        "so it is worth asking when you call."
    )
    r["typical_annual_value_notes"] += (
        " ⚠ The programme is authorized only to December 31, 2026; continuation into 2027 is not "
        "confirmed."
    )
    r["last_verified_date"] = VERIFIED
    r["notes"] += (
        " " + DEPTH + " Re-read live 2026-08-20: 'The program will run until December 31, 2026' "
        "and 'Applications for 2026 are now being accepted by telephone... There are a limited "
        "number of spots available.' The sunset was in notes and in a tracked interaction and NOT "
        "in the served summary — a note in a field nobody serves is not a plan, and the row was "
        "inviting families to apply to an annual programme without saying it may not exist next "
        "year. Now carried in the summary and the value prose so it survives compaction. ⚠ The "
        "'inverted eligibility gate' correction was checked against the live page and is REFUTED — "
        "the page reads 'Currently not receiving transit assistance through Ontario Works or the "
        "Ontario Disability Support Program (e.g. Transit Discount Program)', which confirms the "
        "row's anti-double-dip reading exactly. Do not re-file it."
    )
    return True


def play(r):
    """PLAY: an internal contradiction, an OR read as an AND, and three streams with three statuses."""
    if "meet at least one" in r["diagnosis_gate_notes"]:
        return False
    before_gate, before_notes = r["diagnosis_gate_notes"], r["notes"]
    r["diagnosis_gate_notes"] = r["diagnosis_gate_notes"].replace(
        "Youth Overnight Camp 12–17, restricted to Housing York Inc./non-profit/co-op residents",
        "Youth Overnight Camp 12-17, where families 'meet at least one of the following criteria': "
        "receive a Rent Subsidy, OR live in Housing York Inc. / York Region non-profit / co-op "
        "housing, OR receive Ontario Works, ODSP or ACSD. ⚠ IT IS OR, NOT AND — an ODSP or ACSD "
        "family that does not live in Housing York DOES qualify, and this row previously told them "
        "they did not",
    )
    r["notes"] = r["notes"].replace(
        "Markham, East Gwillimbury, Georgina and Whitchurch-Stouffville have no own-municipal "
        "program and route here.",
        "SIX municipalities run their own recreation subsidy — Vaughan RecAssist, Richmond Hill Fee "
        "Assistance, Newmarket CARE, Aurora F.A.I.R. Access, King CAP and EAST GWILLIMBURY FAIR EG "
        "(prog_east_gwillimbury_fair_eg, which we ship and which this row previously contradicted). "
        "Georgina and Whitchurch-Stouffville are verified absences. Markham is UNCONFIRMED — a "
        "sweep reports an unpublished programme reachable at 905-477-7000 ext. 6258, and "
        "unpublished is unverifiable.",
    )
    if r["diagnosis_gate_notes"] == before_gate:
        sys.exit("ERROR: prog_york_play — the overnight-camp span was not found verbatim")
    if r["notes"] == before_notes:
        sys.exit("ERROR: prog_york_play — the four-municipality blanket sentence was not found verbatim")
    r["last_verified_date"] = VERIFIED
    r["notes"] += (
        " " + DEPTH + " ⏰ THREE STREAMS, THREE DIFFERENT STATUSES, re-read live 2026-08-20 — a "
        "family asking about camp today gets a different answer for each: PLAY 2026 is OPEN, but "
        "'applications for Summer 2026 are now closed. Any new applications submitted will be "
        "considered for Fall 2026 and Winter 2027 periods only'; the Summer Day Camp subsidy is "
        "CLOSED ('The approval period for the summer day camp subsidy is from January to August'); "
        "and 'Applications for the 2026 PLAY Youth Overnight Camp are now open.' Also confirmed: "
        "'York Region does not guarantee space in programs or camps' and 'Applications only need to "
        "be submitted once per calendar year.' ⚠ STACKABILITY IS PER MUNICIPALITY AND ONLY ONE TOWN "
        "COULD BE SOURCED: Richmond Hill's Fee Assistance eligibility ends 'Are not receiving "
        "funding from another source OR are receiving funding from York Region PLAY and require "
        "assistance with top-up' — so its default is NO other funding and PLAY is a named "
        "exception, for a top-up only. That is narrower than 'stacking is permitted'. Vaughan, "
        "Newmarket, Aurora and King are UNESTABLISHED — one sentence across five municipalities is "
        "five claims. Richmond Hill also publishes a $200-per-family-member annual subsidy that "
        "must be used by December 31 and does not carry over, and accepts 'a current Ontario "
        "Disability Support Program (ODSP) statement with income and name/address' as proof of "
        "income."
    )
    return True


def support_person_card(r):
    if DEPTH in r["notes"]:
        return False
    r["notes"] += (
        " " + DEPTH + " Re-read live 2026-08-20 (200, 101,620 bytes). CERTIFIERS — the list is "
        "broader than families assume and it changes the effort estimate: Part B must be completed "
        "and stamped by a 'Licensed physician - Registered nurse - Registered occupational "
        "therapist - Physiotherapist - Licensed optometrist or ophthalmologist - Certified "
        "rehabilitation specialist'. An OT or physiotherapist will do; you do not need a doctor's "
        "appointment. Also required: one current passport-quality photo, 50 mm wide by 70 mm high, "
        "and 'Incomplete forms will not be accepted.' A cardholder 'may travel with different "
        "support persons at different times', and 'Additional companions must pay a fare'. A "
        "support person is defined as someone who assists 'with communication, mobility, personal "
        "care/medical needs or with access to goods, services or facilities'. ⚠ A DRAFTING DEFECT "
        "ON YRT'S OWN PAGE, carried so a family is not tripped by it: the page describes only Parts "
        "A and B, then instructs that the reverse of the photo 'must be initialed by the authorized "
        "regulated health care professional who completes Part C of the application form' — Part C "
        "is never defined. Have the professional initial the back of the photo and complete their "
        "section, and do not worry about the missing label. ⚠ The card lives under "
        "/en/schedules-and-maps/, not under /en/fares-and-passes/ — a fares-section enumeration "
        "cannot find it, which is why it was invisible to a sweep; the /en/fares-and-passes/ path "
        "404s and must not be stored."
    )
    r["last_verified_date"] = VERIFIED
    return True


def halton_vpr(r):
    """CS-7. Exact-span replacement, shipped in the same commit as prog_yrp_project_lifesaver."""
    old = (
        "W0 verification: Project Lifesaver Halton (the radio-tracking bracelet in the E0c backlog) "
        "is VERIFIED ABSENT — its halton.ca URL dissolves into the parent page, its HRPS URL 404s, "
        "it is missing from the fully-enumerated HRPS services menu, and its community-index record "
        "carries the directory's retirement disclaimer. This registry is what a family should be "
        "pointed to instead."
    )
    new = (
        "W0 verification: Project Lifesaver has no HALTON delivery — verified absent on four legs "
        "2026-08: its halton.ca URL dissolves into the parent page, its HRPS URL 404s, it is "
        "missing from the fully-enumerated HRPS services menu, and its community-index record "
        "carries the directory's retirement disclaimer. In Halton, this registry is what a family "
        "should be pointed to instead. ⚠ DO NOT READ THIS AS PROGRAMME-DEAD: Project Lifesaver "
        "operates elsewhere in Ontario, including York Region (York Regional Police, verified live "
        "2026-08-20 — prog_yrp_project_lifesaver) and Caledon and Dufferin County (Caledon Meals on "
        "Wheels with Caledon and Dufferin OPP, verified live 2026-08-20). The absence is a fact "
        "about Halton delivery, not about the programme."
    )
    if new in r["notes"]:
        return False
    if old not in r["notes"]:
        sys.exit("ERROR: the CS-7 span was not found verbatim in prog_hrps_vulnerable_person_registry.notes")
    r["notes"] = r["notes"].replace(old, new)
    # Nothing else changes: serves_municipalities, the four-leg evidence, last_verified_date,
    # the annual-expiry rule and the contact block are all untouched. The four legs were correct
    # when written and are correct now; only their scope was implicit.
    return True


PROGRAM_EDITS = {
    "prog_york_home_repair_program": home_repair,
    "prog_york_mobility_on_request": mobility_on_request,
    "prog_york_property_tax_deferral_pwd": tax_deferral,
    "prog_york_housing_stability": housing_stability,
    "prog_york_tap": tap,
    "prog_york_play": play,
    "prog_york_yrt_support_person_card": support_person_card,
    "prog_hrps_vulnerable_person_registry": halton_vpr,
}


# ── local_resources.csv ─────────────────────────────────────────────────────────────────

def reena(r):
    """CS-4. A York provider carried as Toronto-only — the row contradicts itself in three fields."""
    if "Vaughan" in r["serves_municipalities"]:
        return False
    r["serves_municipalities"] = "Toronto|Vaughan|Markham|Richmond Hill"
    r["geography_type"] = "custom"
    r["service_system_region"] = "Toronto and York Region (HQ Vaughan/Thornhill)"
    r["plain_language_summary"] = (
        "Reena supports people with developmental disabilities — including complex needs, dual "
        "diagnosis, autism, and aging — with residential, community, employment, and mental-health "
        "programs. It serves Toronto AND York Region, and its head office and much of its housing "
        "are in York: Thornhill, Vaughan, Markham and Richmond Hill."
    )
    r["last_verified_date"] = VERIFIED
    r["notes"] += (
        " " + DEPTH + " ⚠ CATCHMENT CORRECTED. The row previously read serves_municipalities = "
        "Toronto and said 'It serves Toronto residents from a hub just north of the city' — while "
        "its own address field carried 927 Clark Avenue West, Thornhill L4J 8G6, an L postal code, "
        "i.e. Vaughan, INSIDE York Region, and its own notes said the catchment is GTA-wide. Three "
        "fields, three answers. Reena's own Family Handbook gives the catchment as 'Toronto and "
        "York Region', with programmes published in Vaughan, Markham, Richmond Hill and Thornhill. "
        "A geography-matched retrieval for a York family was missing the region's largest Jewish "
        "developmental-services provider whose buildings are in York — with the added absurdity "
        "that its head-office municipality is one we serve. ⚠ AND THE POOL'S already_carried COLUMN "
        "WAS WRONG HERE: a sweep candidate recorded Reena as not carried; this row predates the "
        "sweep. The carried row refutes the pool, not just the pool's correction claims — extend "
        "and annotate, never author a duplicate. CROSS-LINK: 919 Clark Avenue West, the Lou "
        "Fruitman Reena Residence, is one of the York buildings where March of Dimes Canada "
        "delivers attendant services under the ASAC application "
        "(int_york_reena_lou_fruitman_attendant_allocation) — Reena is the housing organisation, "
        "March of Dimes the attendant-service provider, and the two have different eligibility "
        "gates."
    )
    return True


def cilt(r):
    """The delivery layer, the 90-hour cap, the respite exclusion, and a first-party intake URL."""
    if DEPTH in r["notes"]:
        return False
    r["intake_url"] = "https://cilt.ca/programs-and-services/asac/asac-application-and-guide/"
    r["notes"] += (
        " " + DEPTH + " ⛔ THE RESPITE EXCLUSION — the row's one real gap, and the likeliest wrong "
        "turn our data could produce. The existing warning is about the APPLICANT'S diagnosis; it "
        "says nothing to a CAREGIVER arriving here for respite, whom the ASAC Application Guide "
        "('Revised: 2026 06') excludes explicitly: 'Professional Services such as nursing care, "
        "physiotherapy, occupational therapy, physician services; respite care; short term "
        "temporary services; supervision; care or taking responsibility for the person with a "
        "disability.' The guide's own warning to referrers: these organisations 'specialize in "
        "providing a service (as directed by the consumer; doing with the consumer) and not in "
        "providing care... or supervision'. And the register it uses on the family: 'IF YOU DO NOT "
        "MEET THE ABOVE ELIGIBILITY REQUIREMENTS YOUR APPLICATION FOR ATTENDANT SERVICES WILL NOT "
        "BE ACCEPTED' — the cost of a wrong application here is a wait, not just a refusal. "
        "⭐ WHO ACTUALLY SHOWS UP IN YORK, which this row promised and never named: exactly TWO "
        "organisations deliver attendant services in York Region — March of Dimes Canada "
        "(loc_mod_york, prog_mod_attendant_outreach_york) and Participation House Markham "
        "(loc_participation_house_markham) — across nine sites, every postal code L. Every other "
        "provider in the guide is Toronto-located. ⭐ THE NUMBER THAT DECIDES THE ANSWER: Attendant "
        "Outreach is capped at '90 (Approximately 3 hours daily)' hours a month, pre-scheduled "
        "only, 6am to midnight, with no on-call — and it lets the person keep their own housing. "
        "The building programmes give pre-scheduled AND on-call 24-hour care but only if the person "
        "MOVES INTO that specific building. That distinction is routinely flattened and it is the "
        "whole answer. ⚠ intake_url upgraded from a third-party registry record to CILT's own ASAC "
        "application page; store the PAGE, never the version-stamped PDF. ⚠ FETCHABILITY UPDATE "
        "2026-08-20: r.jina.ai returned a 403 today where a sweep measured a 200 of 482 bytes the "
        "day before — the same block, a different status code, one day apart. Treat a 200 carrying "
        "an interstitial and a 403 identically as BLOCKED, never as thin or dead; an ordinary "
        "browser pane clears it with no grant and no extension."
    )
    r["last_verified_date"] = VERIFIED
    return True


def ctn(r):
    """The CTN Family Fund's provider-must-apply trap, plus the SmartStart facts a family needs."""
    if DEPTH in r["notes"]:
        return False
    r["notes"] += (
        " " + DEPTH + " ⭐ THE CTN FAMILY FUND — money CTN holds for families, which this row did "
        "not mention at all. Verbatim: 'Families of kids and youth with disabilities and "
        "developmental needs often face additional costs... The CTN Family Fund helps address some "
        "of these pressures by providing modest, financial support for essential needs not fully "
        "funded through other sources. Support may be used for items such as transportation to "
        "appointments, therapeutic or safety equipment and some medications.' ⏰ THE TRAP IS THE "
        "WHOLE POINT: 'If you are a family that would like to apply for support from the CTN Family "
        "Fund, please talk with one of your current service providers.' A FAMILY CANNOT APPLY — a "
        "provider must apply for them, which is the same shape as ErinoakKids' Family Support Fund "
        "and Inclusion Support Services. No cap, no criteria and no amounts are published anywhere; "
        "the gate is a provider's judgement plus an internal policy on a provider-only hub. "
        "CTNfamilyfund@ctnsy.ca, 1-866-377-0286, 13175 Yonge St., Richmond Hill L4E 0G6. "
        "Charitable Registration Number 830649141RR001. ⚑ COORDINATION NOTE: the fund is also "
        "carried as prog_ctn_family_fund, whose serves_municipalities covers the SIMCOE half of "
        "CTN's catchment only — so for a York family the facts above are the only copy that "
        "renders. Widening that row to York and trimming this paragraph is the right end state and "
        "is a reclassifying edit, so it is flagged rather than done here. SMARTSTART HUB DEPTH, quoted live "
        "2026-08-20: 'We serve kids and youth from birth up until their 19th birthday (or until "
        "completion of high school)'; 'There is no cost for SmartStart Hub services'; 'You have "
        "concerns about their development. No diagnosis is needed'; and the boundary — 'If you live "
        "in Toronto, please connect with the SmartStart Hub at Surrey Place Toronto.' Self-referral, "
        "English or French. ⚠ The agency's 'until completion of high school' and the province's 'up "
        "to 21 if in school' are the SAME RULE stated two ways, not a conflict — the carried age "
        "band is correct and needs no fix. Currency is site-level only; medium-high."
    )
    r["last_verified_date"] = VERIFIED
    return True


def kinark(r):
    """A dated, first-party, provider-stated discontinuation. It reaches every row that could route there."""
    if "2026-02-18" in r["notes"]:
        return False
    r["notes"] += (
        " " + DEPTH + " ⛔ SERVICES DISCONTINUED 2026-02-18, AGENCY-WIDE — a dated, first-party "
        "notice on Kinark's own site, re-fetched live 2026-08-20 and still live: Speech-Language "
        "Pathology (SLP), Occupational Therapy (OT) and PSYCHOLOGICAL ASSESSMENT services are "
        "discontinued 'effective immediately', for organisational realignment 'to focus resources "
        "on core program areas', with families told to 'connect with community-based providers "
        "offering these supports'. The notice is NOT site-specific — it is agency-wide — and the "
        "Thornhill ABA Centre (in York Region) closed by 2026-03-31, with programmes there "
        "concluding or shifting to alternate delivery models. The limiting sentence is also still "
        "there: 'All other Kinark sites and programs remain operational.' ⛔ NOTHING MAY ROUTE A "
        "FAMILY TO KINARK FOR AN ASSESSMENT. This carried row is Simcoe-scoped and offers no "
        "assessment service, so its text is not contradicted — but the discontinuation is the fact "
        "that has to travel with the name. ⚠ A York Kinark row was NOT built: its currency evidence "
        "counted roughly 30 clinicians at the Thornhill site five months after that site closed, "
        "which is exactly how a stale provider list produces confident wrong answers. ⚠ Do NOT "
        "carry the OPSEU Local 355 strike (Simcoe CYMH, 2026-05-25 to 2026-08-07): strikes never "
        "hedge a row, discontinuations do, and that one is resolved and was never in York."
    )
    r["last_verified_date"] = VERIFIED
    return True


def yssn_crisis(r):
    """Crisis and Safe Beds are ONE service with a gate the pool dropped — and it is the gate."""
    if DEPTH in r["notes"]:
        return False
    r["notes"] += (
        " " + DEPTH + " SAFE BEDS ARE PART OF THIS SERVICE, NOT A SEPARATE ONE, and YSSN publishes "
        "no sites and no addresses for them: 'Crisis and Safe Beds are accessible through our "
        "Community Crisis Response Service, 310-COPE.' No self-referral, no direct number, no "
        "walk-in. ⛔ NEVER PUBLISH A STREET ADDRESS FOR A SAFE BED — one directory record's "
        "postcode is the placeholder 'N1N 1N1', which is what a confidential address looks like. "
        "⚠ THE GATE THE SWEEP'S QUOTE DROPPED, and it is the gate: the Newmarket directory record "
        "reads 'Individuals who are 16 years of age and older, with a mental disorder (diagnosis "
        "not required) who are in crisis WITH POLICE INVOLVEMENT, are able to be safely supported "
        "in the community, are not at risk of harming themselves or others, and are voluntarily "
        "willing to abide by the requirements of the safe bed program.' The record's own purpose "
        "sentence says the beds divert people 'from incarceration, the justice system, and/or "
        "unnecessary hospitalization', and YSSN's own published case story is of a man 'referred to "
        "the Safe Bed Program by police'. THESE ARE JUSTICE-DIVERSION BEDS. A family calling "
        "310-COPE without police involvement may not be eligible, and the row has to say so or it "
        "sets up a failure moment; whether a family can reach a bed without police involvement is a "
        "phone question. The gate is attributed to the registry record — YSSN's own page publishes "
        "no eligibility at all. ⭐ THE SIBLING GAP: these are mental-health beds, and there is NO "
        "developmental-disability emergency safe bed in York. For a DD family the bridge is "
        "Streamlined Access's dual-diagnosis limb (loc_yssn_streamlined_access) — that is the thing "
        "to tell them. Currency: YSSN's own sitemap dates the crisis-beds page to 2025-03-30 — "
        "first-party but 17 months old, so medium on the service detail."
    )
    r["last_verified_date"] = VERIFIED
    return True


def ph_toronto(r):
    """A sibling-name warning: the emphatic 'no website' sentence would make a future agent dismiss the York org."""
    if "SIBLING-NAME WARNING" in r["notes"]:
        return False
    r["notes"] += (
        " ⚑ SIBLING-NAME WARNING (2026-08-20): PARTICIPATION HOUSE MARKHAM IS A DIFFERENT "
        "ORGANISATION — a separate registered charity (118848738 RR0001) in York Region, with a "
        "live and actively maintained site at participationhouse.net, three group homes and four "
        "assisted-living buildings, 379 Church St Suite 402, Markham L6B 0T1, 905-294-1008. It is "
        "carried as loc_participation_house_markham. The sentence above — 'THIS ORG HAS NO LIVE "
        "WEBSITE OF ITS OWN' — is correct for the TORONTO body and is exactly the sentence that "
        "would make a future agent dismiss participationhouse.net as a mis-hit. Same shape as the "
        "Bob Rumball Toronto/Milton pair, except that here the two are not the same organisation, "
        "which makes the warning more important, not less."
    )
    return True


def viamonde_hamilton(r):
    if "loc_csviamonde_specialed_york" in r["notes"]:
        return False
    r["notes"] += (
        " ⚠ 2026-08-20: York Region is ALSO inside this board's territory and is carried as a "
        "SEPARATE row, loc_csviamonde_specialed_york (two schools, both Richmond Hill). Do NOT "
        "widen this row's serves_municipalities — it is a reclassifying edit and a full gate, and "
        "this row's address and phone facts are Hamilton-specific and would be falsified by a "
        "catchment widening."
    )
    return True


def monavenir_hamilton(r):
    if "loc_cscmonavenir_specialed_york" in r["notes"]:
        return False
    r["notes"] += (
        " ⚠ 2026-08-20: York Region is ALSO inside this board's territory and is carried as a "
        "SEPARATE row, loc_cscmonavenir_specialed_york (seven schools across five municipalities). "
        "Do NOT widen this row's serves_municipalities: the board's own office list is 'Toronto "
        "Siege social' and 'Hamilton Point de service', so this row's Hamilton address and its "
        "905-524-2503 phone are locally true, and widening would ship a Hamilton street address and "
        "a Hamilton phone to a family in Georgina."
    )
    return True


RESOURCE_EDITS = {
    "loc_reena": reena,
    "loc_cilt": cilt,
    "loc_ctn_simcoe_york": ctn,
    "loc_kinark_central_east": kinark,
    "loc_yssn_crisis": yssn_crisis,
    "loc_participation_house_toronto": ph_toronto,
    "loc_csviamonde_specialed": viamonde_hamilton,
    "loc_cscmonavenir_specialed": monavenir_hamilton,
}

if __name__ == "__main__":
    print("W0 Part 2 York batch (tier 1) — correction and depth edits")
    edit_csv(ROOT / "data" / "programs.csv", "program_id", PROGRAM_EDITS)
    edit_csv(ROOT / "data" / "local_resources.csv", "resource_id", RESOURCE_EDITS)
