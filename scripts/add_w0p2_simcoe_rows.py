#!/usr/bin/env python3
"""
add_w0p2_simcoe_rows.py — W0 Part 2's Simcoe TIER-1 batch (one-shot, idempotent).

Source of truth: notes/w0p2_pool/simcoe/verify_simcoe_build.md — the six-test verification
pass, 165 records, all four clusters, verified live 2026-08-20. Every fact below is quoted
from that document, which quotes it from a body loaded on 2026-08-20.

WHY THIS IS A TIER-1 CUT, NOT THE WHOLE VERIFIED SET. The Simcoe slice must land at or under
72,000 real tokens (owner decision "A"); it stood at 27,187 before this batch, so the addition
budget is ~45K — roughly 55 rows-equivalent against ~120 verified candidates. Simcoe has the
hardest cut of the four areas. The cut was made in the owner's priority order:
  (1) every correction and depth edit (the 15 settled catchment fixes, the Empower
      supportyourway.ca stale route, S140's self-referral reversal, S131's therapy carve-out);
  (2) the five grid-cell closers, which need five rows to exist before their disposition
      lines validate;
  (3) unique-category rows — the categories Layer 1 carries for ZERO areas today;
  (4) money rows;
  (5) the providers those rows depend on.
Everything else is enumerated on notes/w0p2_pool/simcoe/tier2_shelf.md with its verification
intact, so the next session builds rather than re-verifies.

NOT SHIPPED HERE, AND WHY (the ones a reader will look for):
  · CT Link — DEAD. ctlink.ca/ct-link-ended, 200 LOADED-OK 2026-08-20: "As of April 1, 2026,
    funding for the CT Link coordination initiative has ended and this website is no longer
    accepting service requests." A curl of the homepage still serves the old marketing page;
    only a real browser shows the notice. Shipping it would have sent a family to a
    coordinated medical-ride service that stopped taking requests in April.
  · Everything on the PHONE ledger stays PHONE (verify_simcoe_build.md §5). No row here is
    hedged on an unresolved fact: where a fact is contested or unpublished the row omits it
    (Innisfil Fair Transit's discount size, Project Lifesaver's ongoing cost, SCDSB's
    application route, LDAYS assessment pricing).
  · Everything filed OPEN by the verification (S055 ILS Assisted Living, S099 COHB, S176
    Catulpa guide, S190 CBHS, S218 RVH Rehab Day) — an OPEN is not a ship.
  · The six DO-NOT-TOUCH catchment rows (§2.0 + the LINX PLUS+ refutation): adding Barrie or
    Orillia to loc_class_south_simcoe, loc_clh_dss, loc_e3_community, loc_community_reach,
    prog_sgb_transitplus or prog_simcoe_linx_plus is a regression, not a fix.

Run from project root:  python3 scripts/add_w0p2_simcoe_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"

# The County's 16 member municipalities, plus the two separated cities the County's own
# Municipal Partners page says it delivers social and community services to.
SIMCOE_16 = ("Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|"
             "Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|"
             "Oro-Medonte|Ramara|Severn")
SIMCOE_18 = "Barrie|Orillia|" + SIMCOE_16
# North Simcoe Muskoka side of the Highway-89 line (13 members) + the two cities = 15.
NSM_15 = ("Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|"
          "Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn")


def P(**kw):
    return kw


NEW_PROGRAMS = [
    # ══════════════ GRID CELL: property_tax_relief_disability (two of three instruments) ══════════════
    P(
        program_id="prog_simcoe_property_tax_relief",
        name="Property Tax Relief for Low-Income Seniors and Low-Income Persons with Disabilities (County of Simcoe By-law 7071-24)",
        short_name="Simcoe Property Tax Relief (By-law 7071-24)",
        plain_language_summary=(
            "If you own and live in your home in one of Simcoe County's 16 member municipalities and "
            "you receive ODSP, the County's tax-relief by-law cancels your property tax INCREASE, up "
            "to $250 a year. There is no age limit on the ODSP route — the 65-and-over route is a "
            "separate door, not a gate on yours. Two things to be clear about before you plan around "
            "it: it cancels an increase, so if your taxes went down or stayed flat you get nothing; "
            "and you apply to your OWN town's tax office, not to the County. Barrie and Orillia are "
            "separated cities with their own tax base and are not covered by this by-law — Barrie "
            "runs its own deferral instead."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_16,
        administering_tier="region",
        administering_body="County of Simcoe (By-law 7071-24), administered by the lower-tier municipal tax offices",
        program_type="tax_credit", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="prog_odsp", is_gateway="false",
        is_means_tested="true", means_tested_on="odsp_or_gis_receipt",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "ODSP receipt IS the disability gate, and it carries no age floor. Town of Innisfil, "
            "verbatim 2026-08-20: qualify by being or being the spouse of 'A low-income senior who "
            "receives payments under the Guaranteed Income Supplement (GIS) or Ontario Works Act; or "
            "A low-income person with disabilities who receives financial assistance under the "
            "Ontario Disability Support Program Act'. Town of Midland's application PDF puts it the "
            "same way: 'A disabled person of any age who is eligible for benefits under the Ontario "
            "Disability Support Program (ODSP).' Owner-occupied principal residence only — 'No relief "
            "can be granted for properties used on a seasonal or occasional basis, that are tenanted "
            "or are otherwise used for a purpose other than the owner's primary residence.'"),
        typical_annual_value_low="0", typical_annual_value_high="250",
        typical_annual_value_notes=(
            "Cancels the year-over-year tax INCREASE to a maximum of $250. Midland's own worked "
            "example is the clearest thing to carry: an increase of $200 is cancelled in full ($200); "
            "an increase of $600 is cancelled to the $250 cap; a DECREASE pays $0. Budget for nothing "
            "in a year your assessment falls."),
        application_lifecycle="annual", renewal_interval_years="1",
        legislation_reference="Municipal Act, 2001, s. 319; County of Simcoe By-law 7071-24",
        overview_url="https://www.innisfil.ca/resident-services/property-taxes",
        amount_url="https://www.innisfil.ca/resident-services/property-taxes",
        eligibility_url="https://www.innisfil.ca/resident-services/property-taxes",
        apply_url="https://www.midland.ca/living-here/property-taxes/tax-relief-rebate-programs/",
        contact_url="https://www.innisfil.ca/resident-services/property-taxes",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Verified 2026-08-20 from two lower tiers, both first-party. ⚠ THE LOWER TIERS PUBLISH "
            "DIFFERENT AMOUNTS OF THE SAME BY-LAW — quote the town the family actually lives in. "
            "INNISFIL adds two rules Midland does not mention: 'have owned the property for at least "
            "12 consecutive months before the application' and a window of 'annually between June 1 "
            "and December 31. Applications cannot be made for prior years.' MIDLAND publishes only "
            "the deadline: 'Applications may be made once final tax bills have been issued and must "
            "be received by December 31st of the year for which relief is being requested.' Tell a "
            "family the deadline is December 31 and to ask their own town's tax office what else it "
            "asks for; do not present one town's form as the County's rule. TIMESTAMPED NEGATIVE ON "
            "THE INSTRUMENT: the by-law number is real and County-attributed by a member "
            "municipality, but the by-law DOCUMENT is on no County page as of 2026-08-20 — method: "
            "simcoe.ca site search returns only map books; /government/commonly-requested-bylaws/ "
            "(200) lists no tax-relief by-law; /government/clk/bylaw/ is a 404; the County's own "
            "by-law PDF URL convention was probed across all 36 month paths 2024-2026 with zero "
            "200s; two web searches surfaced other County by-laws by that exact pattern but never "
            "7071-24. CONTACTS: Midland 575 Dominion Ave, 705-526-4275 ext. 2226; Innisfil "
            "finance@innisfil.ca, 2101 Innisfil Beach Road. ⚠ ORILLIA'S s.319 INSTRUMENT IS "
            "UNLOCATED, AND THAT IS NOT AN ABSENCE — the Municipal Act obliges the City to have one. "
            "The answer to an Orillia family is 'the City runs one, ask for it', never 'there is "
            "none'. Barrie's own instrument is prog_barrie_property_tax_deferral."),
        action_url="", appeal_window="",
        retroactive_window="None — 'Applications cannot be made for prior years' (Innisfil).",
        alt_action_urls="", funding_period_rules="",
        program_mechanics=(
            "Apply to your own lower-tier municipality's tax office, annually, on that town's form. "
            "Relief is a CANCELLATION of the tax increase applied against the tax account, not a "
            "cheque. Innisfil: June 1 - December 31 window, 12 consecutive months' ownership. "
            "Midland: by December 31 of the year relief is sought, no ownership-duration rule "
            "published, help line 705-526-4275 ext. 2226."),
    ),
    P(
        program_id="prog_barrie_property_tax_deferral",
        name="Property Tax Deferral Program (City of Barrie)",
        short_name="Barrie Property Tax Deferral",
        plain_language_summary=(
            "Barrie freezes your property taxes at the previous year's amount if you receive ODSP — "
            "at any age — or if you are 65 or older. The freeze is interest free. The part people "
            "miss: this is a DEFERRAL, not a rebate. Every dollar deferred is still owed and comes "
            "due in full when the property is sold. You must re-apply every year by August 31, and "
            "all your property taxes must be paid up to date on the day you apply."),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="City of Barrie — Service Barrie",
        program_type="tax_credit", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="prog_odsp", is_gateway="false",
        is_means_tested="true", means_tested_on="odsp_receipt",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim from the live page 2026-08-20: 'The Property Tax Deferral Program is available "
            "to any property owner aged 65 or older and/or any individual who is currently receiving "
            "benefits under the Ontario Disability Support Program. All property taxes must be paid "
            "up to date in order to apply for the program.' The 65+ clause is a PARALLEL route joined "
            "by 'and/or' — the ODSP route carries no age floor."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "No dollar figure is published — the benefit is the deferral of whatever that year's "
            "increase turns out to be. Omitted rather than estimated."),
        application_lifecycle="annual", renewal_interval_years="1",
        legislation_reference="Municipal Act, 2001, s. 319",
        overview_url="https://www.barrie.ca/services-payments/permits-licences-applications/property-tax-deferral-application",
        amount_url="",
        eligibility_url="https://www.barrie.ca/services-payments/permits-licences-applications/property-tax-deferral-application",
        apply_url="https://www.barrie.ca/services-payments/permits-licences-applications/property-tax-deferral-application",
        contact_url="https://www.barrie.ca/services-payments/permits-licences-applications/property-tax-deferral-application",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Barrie is a separated city and levies its own tax, so this does not overlap the County's "
            "By-law 7071-24 (prog_simcoe_property_tax_relief). Mechanics verbatim 2026-08-20: "
            "'Eligible property owners will have their property taxes frozen at their base year "
            "amount (the year prior to the application.) … The tax deferrals are interest free, "
            "however, the total deferral amount must be re-paid in full when the property is sold.' "
            "And: 'A new application must be completed each year by August 31 to confirm continued "
            "eligibility in the program.' PHRASE THE DEADLINE AS A STANDING ANNUAL RULE, never as a "
            "countdown to one date — 'the application must be re-filed every year by August 31', not "
            "'apply by August 31, 2026'. Any urgency must be computed from the recurring rule. "
            "Apply via Service Barrie Online → Property Tax Rebates, Deferrals & Adjustments; Service "
            "Barrie, 70 Collier Street, Barrie ON L4M 4T5, 705-726-4242, ServiceBarrie@barrie.ca. "
            "⚠ CURRENCY CORRECTION: the 'Updated: February 12, 2026' banner belongs to barrie.ca's "
            "site-wide State-of-Emergency encampment alert, which sits above every page — the "
            "deferral page itself carries NO date and its worked example still says 'if applying in "
            "2022'. Do not cite Feb 12 2026 as this page's freshness."),
        action_url="https://www.barrie.ca/services-payments/permits-licences-applications/property-tax-deferral-application",
        appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="",
        program_mechanics=(
            "Annual application by August 31 through Service Barrie Online. Taxes must be current at "
            "the time of applying. Taxes are frozen at the base year (the year before the "
            "application); the deferred total accrues no interest and is repaid in full on sale of "
            "the property. A deferral is a debt against the house, not a discount."),
    ),

    # ══════════════ GRID CELL: low_income_transit_fare ══════════════
    P(
        program_id="prog_innisfil_fair_transit",
        name="Fair Transit Program (Town of Innisfil)",
        short_name="Innisfil Fair Transit",
        plain_language_summary=(
            "Innisfil is the only municipality in the Simcoe service area with an income-tested "
            "transit fare, and receiving ODSP is a door into it on its own — you do not also have to "
            "prove low income. Once you are in, you also get two free return trips to the Innisfil "
            "Food Bank each month, and you can tick one box on the same form to be automatically "
            "approved for the Town's recreation fee assistance without filing a second application. "
            "The Town does not publish how big the fare discount is; ask when you apply."),
        jurisdiction="local_on", serves_municipalities="Innisfil",
        administering_tier="single_tier",
        administering_body="Town of Innisfil — Innisfil Transit",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="true", means_tested_on="income_or_odsp_or_ow_receipt",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "ODSP receipt is a CATEGORICAL eligibility route parallel to the income test — the same "
            "'and/or' structure as Barrie's tax deferral. Verbatim from the application at "
            "online.innisfil.ca/Transit, read at source 2026-08-20: 'Only Innisfil residents in "
            "households below the Low Income Cut-Off established by Statistics Canada or currently "
            "receiving Ontario Works or Ontario Disability Support Program payments will be "
            "eligible.' Proof list includes 'Statement of Ontario Disability Support benefits (if "
            "applicable)' alongside Notice of Assessment, proof of residence, Child Tax Benefit and "
            "HST notice."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "⚠ THE DISCOUNT SIZE IS NOT PUBLISHED as of 2026-08-20. Timestamped negative, method: "
            "full-body reads of the Town transit page and of the COMPLETE application form — the "
            "form states no figure anywhere. The 2019-era '50%' figure appears on neither live "
            "source and must not be carried. What IS published: the Town covers up to $10 of a trip "
            "fare for up to 50 subsidized trips per month (raised from 30), under the distance-based "
            "pricing structure introduced 2026-07-01; standard flat minimums are $3.25 single "
            "passenger and $6.50 for UberX. Ask the Town what the Fair Transit discount is — it is "
            "on the phone ledger, not guessed here."),
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.innisfil.ca/resident-services/transportation-parking/transit",
        amount_url="",
        eligibility_url="https://online.innisfil.ca/Transit",
        apply_url="https://online.innisfil.ca/Transit",
        contact_url="https://www.innisfil.ca/resident-services/transportation-parking/transit",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Innisfil Transit is an on-demand Uber-operated system. Published after-tax LICO table on "
            "the form (family of 1 $21,637 · 2 $26,336 · 3 $32,793 · 4 $40,913 · 5 $46,588 · 6 "
            "$51,668 · 7+ $56,746); 'Family size includes you, your spouse or partner and dependents "
            "under 18 living in your home.' Decision time: 'the Town will make best efforts to "
            "provide a written response to the Applicant within 5 business days.' Food bank, "
            "verbatim: 'Once you're enrolled in the program, you'll also get two free return trips to "
            "the Innisfil Food Bank each month.' Privacy note worth telling a family: 'Information "
            "may be disclosed to Uber for the purpose of implementing the program, if approved.' "
            "⚠ NAME COLLISION, and it hides a real link: prog_innisfil_fair is Fee Assistance In "
            "Recreation — a different department's recreation subsidy. The Fair Transit application "
            "auto-approves it (see int_innisfil_fair_transit_auto_approves_rec). Customer service "
            "705-436-3710 / inquiry@innisfil.ca. Related disability provisions on the same system: "
            "a Personal Support Worker is not counted as an additional passenger (so the rider pays "
            "the $3.25 single-passenger minimum, not the $6.50 multi-passenger one), and a "
            "wheelchair-accessible vehicle is booked through Barrie-Innisfil Taxi 705-721-7777 with "
            "24 hours' notice — SAY 'INNISFIL TRANSIT' WHEN BOOKING or you are charged taxi rates "
            "instead of the subsidized transit fare."),
        action_url="https://online.innisfil.ca/Transit",
        appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="",
        program_mechanics=(
            "Apply on the Town's online form (server-rendered, no account needed). Attach proof: "
            "Notice of Assessment, or an ODSP/OW statement, plus proof of Innisfil residence. "
            "Written decision in about 5 business days. Tick the 'Fee Assistance in Recreation' box "
            "on the same form to be auto-approved for recreation fee assistance — one form, two "
            "programmes."),
    ),

    # ══════════════ GRID CELL: adapted_inclusive_recreation ══════════════
    P(
        program_id="prog_barrie_inclusion_services",
        name="Inclusion Programs & Services (City of Barrie)",
        short_name="Barrie Inclusion Services",
        plain_language_summary=(
            "Barrie runs adapted and integrated recreation across all City programs, and will assign "
            "one-to-one support staff to a participant who needs it. Two things to know before you "
            "count on it: the one-to-one support costs extra on top of the program fee, and it is not "
            "guaranteed for the date and time you ask for. Inclusive camps run for ages 4 to 21, with "
            "adult camp programming in the summer."),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="City of Barrie — Community & Recreation",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="4", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'The City is dedicated to providing meaningful recreation "
            "opportunities for participants experiencing disability through both adapted and "
            "integrated program options.' The published support-need test, verbatim: 'A participant "
            "usually benefits from one-to-one support in a recreation program if they: Need or "
            "currently have additional support in a school setting · Have a safety plan in place at "
            "their school setting · Engage in behaviours often that could affect their safety or the "
            "safety of others · Need extra support at home for personal care such as feeding or "
            "toileting · Are currently using services from a disability or mental health agency.' "
            "Age scope verbatim: 'Inclusive camp experiences are provided for kinder-age, school-age "
            "and youth campers (i.e. campers 4-21 years old). Adult camp programming is offered in "
            "the summer.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "The 1:1 support is a PAID ADD-ON: 'There is an additional cost and separate registration "
            "required for inclusion one-to-one support staff.' The amount is not published. A 'Summer "
            "camp one-to-one support subsidy' is named on the page but not priced — on the phone "
            "ledger (705-739-4220 ext. 4773), not guessed."),
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services",
        amount_url="",
        eligibility_url="https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services",
        apply_url="https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services",
        contact_url="https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "inclusion.services@barrie.ca · 705-739-4220 ext. 4773. Registration through the live "
            "play.barrie.ca portal; two named serving staff with direct extensions on the page. "
            "⚠ BOTH CAVEATS MUST TRAVEL WITH THIS ROW OR IT MISLEADS AT THE POINT OF REGISTRATION: "
            "the 1:1 support is charged, and 'it is not guaranteed that Inclusion One-to-One Support "
            "Staff will be available for the date(s) and time(s) requested.' SEPARATE Barrie "
            "provision on the same axis: 'Partners in Recreation' — a support person attends City "
            "programs at no additional cost, must be at least 16, and must be SEPARATELY REGISTERED "
            "into 'Partners in Recreation' for the applicable session and named to Inclusion Services "
            "before the program starts (a discrete act a caregiver will otherwise miss). That is "
            "distinct from prog_barrie_attendant_card, which is transit-only. GRAIN: this cell is "
            "filled MUNICIPALLY, not county-wide — at least eight municipalities in the service area "
            "publish an inclusion or support-person recreation provision, and the terms differ "
            "sharply (Springwater and Innisfil supply no worker of their own; Bradford West "
            "Gwillimbury charges for 1:1 and caps it at one week per child; New Tecumseth caps its "
            "facilitator at two weeks and residents only; Orillia will not arrange a worker at all "
            "but runs a Day Camp Buddy Program instead). See notes/w0p2_pool/simcoe/tier2_shelf.md."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="",
        program_mechanics=(
            "Register for the program through play.barrie.ca, then contact Inclusion Services to "
            "request one-to-one support — a separate registration and a separate charge. Support is "
            "rationed by staff availability, so register early in the season."),
    ),

    # ══════════════ GRID CELL: homemaking_support ══════════════
    P(
        program_id="prog_ils_simcoe_homemaking",
        name="Homemaking Program (Independent Living Services Simcoe County)",
        short_name="ILS Simcoe Homemaking",
        plain_language_summary=(
            "Light housekeeping, laundry, meals and shopping at home for an adult with a physical "
            "disability — one to four hours a month, weekdays. You pay a rate scaled to your income. "
            "Two limits decide whether it is for you: it is available in Barrie and area ONLY, and "
            "if you already receive government-funded homemaking through another program you are not "
            "eligible for this one."),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="Independent Living Services Simcoe County (ILS)",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="18", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="true", means_tested_on="income_for_subsidized_rate",
        eligible_diagnosis_categories="physical_disability",
        diagnosis_gate_notes=(
            "Verbatim from ILS's own page 2026-08-20: 'To be eligible for homemaking services you "
            "must meet the following requirements: Be an adult with a physical disability or a senior "
            "55 years or older · Be able to direct your own care · Have a safe home environment · "
            "Live within the Barrie and Area region · Be able to provide the cleaning equipment and "
            "products required.' The exclusion, also verbatim: 'Homemaking services are not available "
            "to individuals already receiving government-funded support services that include a "
            "homemaking service.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Fee-for-service on a sliding scale, from ILS's own words rather than a directory: 'The "
            "ILS homemaking service is a fee-for-service program that is subsidized by Ontario Health "
            "with a subsidized rate based on your income.' Dose: 'a minimum one-hour visit up to a "
            "maximum of four hours per month'."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://ilssimcoe.ca/programs/homemaking-services/",
        amount_url="",
        eligibility_url="https://ilssimcoe.ca/programs/homemaking-services/",
        apply_url="https://ilssimcoe.ca/contact/",
        contact_url="https://ilssimcoe.ca/contact/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE CATCHMENT RUNS THE OPPOSITE WAY TO EVERY OTHER SIMCOE ROW: Barrie is a SEPARATED "
            "CITY, so 'Barrie & area only' means this programme does NOT serve the County's 16 member "
            "municipalities. A Midland or Alliston family must not be routed here. Verbatim: 'This "
            "program is available in Barrie & area only at this time.' Scheduling: 'Monday through "
            "Friday from 8:00 a.m. to 5:00 p.m.' ILS 705-737-3263 · TTY 705-737-3242 · toll-free "
            "1-800-465-1133. THE COUNTY DOES NOT DELIVER HOMEMAKING AT ALL — method named: the "
            "simcoe.ca WordPress REST API, which indexes full page BODY text, returned zero hits "
            "across all 466 pages and 667 posts, and the County's own division page enumerates its "
            "five departments exhaustively (2026-08-20). Everywhere outside Barrie and area the "
            "honest route is Ontario Health atHome (loc_oh_athome_nsm, 310-2222 / 1-888-721-2222)."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="",
        program_mechanics=(
            "Call ILS; an assessment establishes eligibility and the income-scaled rate. You supply "
            "the cleaning equipment and products. Visits are pre-scheduled, one hour minimum, four "
            "hours per month maximum, weekdays 8-5."),
    ),
    P(
        program_id="prog_ils_simcoe_personal_support",
        name="Personal Support Services (Independent Living Services Simcoe County)",
        short_name="ILS Simcoe Personal Support",
        plain_language_summary=(
            "A personal support worker who comes to your home, workplace or adult education facility "
            "for help with bathing, dressing, toileting and transfers — any day of the week between "
            "6 a.m. and midnight. You need a permanent physical disability, you must be able to "
            "direct your own care, and you must be able to be safely alone between visits. If a "
            "car-accident or workplace insurer already pays for attendant care that meets your "
            "assessed needs, ILS cannot serve you. They do not publish a price; ask when you call."),
        jurisdiction="local_on", serves_municipalities="Barrie|Orillia|Collingwood|Midland",
        administering_tier="single_tier",
        administering_body="Independent Living Services Simcoe County (ILS)",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="16", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="physical_disability",
        diagnosis_gate_notes=(
            "Nine clauses, verbatim from ILS's own page 2026-08-20: 'Be 16 years of age or older. Be "
            "insured under the Health Insurance Act of Ontario. Have a permanent physical disability. "
            "Require assistance with activities of daily living, such as bathing, dressing, toileting "
            "and transferring. Be able to direct your own care. Be able to live safely unattended and "
            "manage their own affairs to living independently. Have your medical needs met by an "
            "existing community health networks. The home has the physical features necessary to "
            "enable services to be provided safely.' TWO EXCLUSIONS THAT DECIDE CASES: 'We do not "
            "provide support in long-term care, hospitals or other care settings', and 'If you are "
            "receiving insurance benefits for Attendant Care Services that meet your assessed care "
            "needs you will not be eligible for ILS personal support services.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Cost is NOT published on ILS's own page. The 'None' in the 211 record is directory-only "
            "and is not carried. Say the cost is not published and give the number."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://ilssimcoe.ca/programs/personal-support-services/",
        amount_url="",
        eligibility_url="https://ilssimcoe.ca/programs/personal-support-services/",
        apply_url="https://ilssimcoe.ca/contact/",
        contact_url="https://ilssimcoe.ca/contact/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Hours verbatim: 'We will pre-schedule services from 6:00 a.m. - 12:00 a.m. Monday to "
            "Sunday, depending on your needs.' Delivered at home, workplace or adult education "
            "facility. ⚠ ONE DOOR, NOT TWO: ILS's own page says the assessment offers 'either "
            "assisted living support or personal support depending on your needs' — so 'Assisted "
            "Living Services' is an OUTCOME of this assessment, not a separately-gated programme. "
            "There is no Assisted Living page on ilssimcoe.ca (404 as of 2026-08-20, and absent from "
            "the site's own 41-page index); the only source for it is a 211 record whose eligibility "
            "text is word-for-word identical to this one. A second row would tell a family there are "
            "two doors when ILS says there is one. Phones: 705-737-3263 · TTY 705-737-3242 · fax "
            "705-737-1874 · toll-free 1-800-465-1133. The intake number 705-817-8300 that the 211 "
            "records route through is NOT published anywhere on ilssimcoe.ca (method: full-text "
            "search of four ILS pages, 2026-08-20) — treat it as directory-sourced."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ UNIQUE CATEGORY: public health unit (carried for ZERO areas) ══════════════
    P(
        program_id="prog_smdhu_dental_clinics",
        name="Public Dental Clinics — Simcoe Muskoka District Health Unit (Barrie and Gravenhurst)",
        short_name="SMDHU Dental Clinics",
        plain_language_summary=(
            "An adult on ODSP can be treated at the health unit's own dental clinic — this is the "
            "local place that actually does the work behind the ODSP dental benefit. Coverage is not "
            "the same for everyone: ODSP gets basic dental care, while Ontario Works gets emergency "
            "procedures only. There are just two treating sites, Barrie and Gravenhurst, so a family "
            "in Midland or Alliston travels. Bring proof of your coverage and photo ID, and expect "
            "that some requests go on a waitlist or start as a video consultation rather than a chair."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Simcoe Muskoka District Health Unit — Oral Health",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="prog_odsp", is_gateway="false",
        is_means_tested="true", means_tested_on="odsp_or_ow_or_public_dental_program_enrolment",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'We provide emergency, essential and preventive dental care to "
            "eligible children, adults and seniors based on services covered under publicly funded "
            "dental programs (OW, ODSP, NIHB, OSDCP and HSO).' And the ODSP line: 'Ontario Disability "
            "Support Program (ODSP) - if you are on ODSP you are covered for basic dental care.' "
            "⚠ THE STREAMS ARE NOT THE SAME SIZE and the page says so: OW recipients get only the "
            "'Adult Emergency Dental Program which covers emergency dental procedures'. Carry the "
            "difference — it is exactly the kind of thing a family plans around."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "No charge to the patient beyond what the underlying public plan covers; the health unit "
            "bills the plan. ODSP = basic dental care; OW = emergency procedures only."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="Health Protection and Promotion Act",
        overview_url="https://www.simcoemuskokahealth.org/Topics/Dental/Dental-Clinics",
        amount_url="",
        eligibility_url="https://www.simcoemuskokahealth.org/Topics/Dental/Dental-Clinics",
        apply_url="https://www.simcoemuskokahealth.org/Topics/Dental/Dental-Clinics",
        contact_url="https://www.simcoemuskokahealth.org/Topics/Dental/Dental-Clinics",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Booking 1-877-721-7520 ext. 8818; appointment required. SITES: Barrie — 80 Bradford "
            "Street, Suite 403, L4N 6S7, 'Enter building via door #5'; Gravenhurst — 2-5 Pineridge "
            "Gate, P1P 1Z3. Oral Health fax 705-734-9369. Financial-help line (Healthy Smiles "
            "Ontario) 705-721-7520 / 1-877-721-7520 ext. 8804. OPERATIONAL REALITY, verbatim: 'Some "
            "appointment requests will be added to a waitlist' and you may be offered 'a "
            "tele-dentistry consultation appointment with a dentist' rather than a chair. Bring "
            "'proof of your valid coverage and identification'. CAREGIVER ACCOMMODATION, verbatim — "
            "it reads as a restriction until you read it properly: 'You will be asked to attend your "
            "appointment alone when possible or limit your visit to one caregiver if you are a parent "
            "of a young child or a substitute decision maker for a client.' ⚠ CDCP ROUTING TRAP, live "
            "and shippable: 'Canadian Dental Care Plan - Eligibility for adults continues to expand… "
            "SMDHU does not provide services under this plan. Please visit the Sunlife website for a "
            "list of dental providers that accept CDCP.' A CDCP-only adult CANNOT be seen here and "
            "must find a Sun Life participating dentist. This row is the direct analogue of "
            "prog_toronto_public_health_dental, and it is the local delivery agent for the ODSP "
            "dental benefit that Layer 1 otherwise has no agent for."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_smdhu_hbhc",
        name="Healthy Babies Healthy Children — Simcoe Muskoka District Health Unit",
        short_name="SMDHU Healthy Babies Healthy Children",
        plain_language_summary=(
            "Free home visits from a public health nurse or family home visitor, from pregnancy until "
            "your child starts school, if you have concerns about how your child is growing and "
            "developing. It is voluntary and you can refer yourself. The honest limit: a referral is "
            "not an admission — a public health nurse assesses at the point of referral and decides "
            "whether home visiting is offered."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Simcoe Muskoka District Health Unit",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="0", age_max="6", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "The developmental hook, verbatim 2026-08-20: 'The HBHC Program may be for you if you are "
            "pregnant, have an infant or a pre-school child, and • have concerns about your child's "
            "growth and development and need support with how you help your child reach their "
            "milestones • would like support with building and maintaining a strong bond and "
            "connection with your child • are interested in support with adjusting to postpartum "
            "changes and parenthood • need support with understanding your new baby and how to "
            "respond to them • would like support meeting your parenting goals • have other needs "
            "that make pregnancy and parenting challenging like housing, finances, your own health, "
            "being new to Canada.' No diagnosis is required. Scope: 'a voluntary program for families "
            "who may benefit from additional support during pregnancy or any time up until children "
            "begin school'."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free: 'provides free home visiting services.'",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="Health Protection and Promotion Act",
        overview_url="https://www.simcoemuskokahealth.org/HealthUnit/Services/HealthyBabiesHealthyChildren.aspx",
        amount_url="",
        eligibility_url="https://www.simcoemuskokahealth.org/HealthUnit/Services/HealthyBabiesHealthyChildren.aspx",
        apply_url="https://www.simcoemuskokahealth.org/HealthUnit/Services/HealthyBabiesHealthyChildren.aspx",
        contact_url="https://www.simcoemuskokahealth.org/HealthUnit/Services/HealthyBabiesHealthyChildren.aspx",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Page footer 'Updated: August 5, 2026' — first-party and dated fifteen days before "
            "verification. 705-721-7520 ext. 6850 · toll-free 1-877-721-7520 · fax 705-734-9265 · "
            "15 Sperling Dr, Barrie. Online HBHC Referral Form; families can self-refer. ⚠ CARRY THE "
            "GATE WITH THE OFFER SO THE ROW DOES NOT OVER-PROMISE, verbatim: 'Please Note: Referral "
            "to the Program does not guarantee Home Visiting Service for Clients. Eligibility for the "
            "Home Visiting Program is based on assessments completed by a Public Health Nurse at the "
            "time of referral.' No catchment narrower than the health unit's own is published "
            "(method: full-text search 2026-08-20), so this reaches Barrie and Orillia. INDIGENOUS "
            "STREAMS NAMED ON THE SAME PAGE, and this is dated government evidence that all three are "
            "delivering: Métis Nation of Ontario, offices in Barrie and Midland, servicing Simcoe "
            "County and Muskoka, OneMNO 1-800-263-4889 ext. 7; Barrie Native Friendship Centre "
            "705-619-4311; Georgian Bay Native Friendship Centre 705-526-5589 ext. 260. HBHC is also "
            "the ENGLISH-language entry point to Simcoe's infant and early-childhood mental health "
            "pathway (705-721-7520 ext. 6850) — the French entry point is La Clé (prog_la_cle_sej, "
            "705 549-3116 ext. 7162), and that pairing appears on a francophone agency's page and a "
            "SickKids-edited map but NOWHERE in the County's own early-intervention material."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ UNIQUE CATEGORY: Deaf-serving organisation (carried for ZERO areas) ══════════════
    P(
        program_id="prog_deaf_access_employment",
        name="Employment Services and Assistive-Device Funding (Deaf Access Simcoe Muskoka)",
        short_name="Deaf Access Employment Services",
        plain_language_summary=(
            "Filed as employment services, this is also one of the only local routes to MONEY for "
            "hearing aids, cochlear implant processors and visual alerting devices — as long as "
            "hearing loss is affecting your work. Worth asking about even if you are not job-hunting "
            "today. Staff work in ASL, English and French. It is a general Employment Ontario site "
            "with a Deaf and hard-of-hearing specialism, not a Deaf-only service."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Deaf Access Simcoe Muskoka (Employment Ontario)",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="15", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="sensory",
        diagnosis_gate_notes=(
            "⚠ BROADER THAN THE ORGANISATION'S NAME SUGGESTS. 211 record, verified 2025-11-19: "
            "'Eligibility: Individuals of legal working age must be resident of Ontario and eligible "
            "to work in Canada. … Services at this site are open to all client groups but have a "
            "special focus on Deaf, deafened and hard of hearing people as well as those living with "
            "other barriers to using spoken communication.' First-party: 'Our Employment Services "
            "consultants specialize in working with individuals who have identified hearing loss as a "
            "barrier to finding or maintaining employment.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Employment services free (211 gives 'Fees: None', and lists Better Jobs Ontario and the "
            "Canada-Ontario Job Grant under this site — both Employment Ontario programmes). Deaf "
            "Access's own page says neither 'free' nor 'Employment Ontario', so attribute the free "
            "claim to 211. ONE ITEM IS CHARGED and the agency says so: sign-language CLASSES for "
            "employees working alongside culturally Deaf staff are 'fee for service'."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.deafaccess.ca/employment-services/",
        amount_url="",
        eligibility_url="https://www.deafaccess.ca/employment-services/",
        apply_url="https://www.deafaccess.ca/employment-services/",
        contact_url="https://www.deafaccess.ca/contact/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "THE BURIED FUNCTION, verbatim from the agency's own page 2026-08-20 — this is why the "
            "row matters: consultants help you 'Obtain FUNDING to purchase necessary assistive "
            "hearing and/or visual alerting devices (including hearing aids and cochlear implant "
            "processors), interpreting or notetaking services.' Contact: (705) 728-3577 · TTY (705) "
            "728-3599 · toll-free 1-844-728-3511 · fax 705-728-7613 · info@deafaccess.ca. Named staff "
            "from the 211 record: Employment Specialist Yolanda Soos Anglin; Executive Director Sari "
            "Russell. ⚠ STREET ADDRESS DELIBERATELY OMITTED — see loc_deaf_access: the site publishes "
            "two different Barrie addresses in the English and French footers of every page, with "
            "identical phones. Deaf Access is contracted under the Employment Ontario system manager "
            "for Kitchener-Waterloo-Barrie (EmployNext, 1-888-319-7197), whose own published "
            "municipality list omits Barrie — a real omission from a catchment named after it, and on "
            "the phone ledger."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_deaf_access_interpreting",
        name="ASL-English Interpreting and Emergency Interpreting (Deaf Access Simcoe Muskoka)",
        short_name="Deaf Access Interpreting",
        plain_language_summary=(
            "ASL-English interpreting across Simcoe and Muskoka — medical appointments, hospitals, "
            "clinics and in-home care — with a separate emergency stream covering ER visits, "
            "after-hours urgent care, crisis centres, shelters and police, fire and ambulance. You "
            "can ask for a male or female interpreter and for the same interpreter each time. The "
            "cost is not published; ask when you book."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Deaf Access Simcoe Muskoka",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="sensory",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'American Sign Language (ASL) - English Interpreters provide deaf "
            "and hard of hearing people, and those using spoken English in our community, with mutual "
            "access to clear communication with one another.' Catchment verbatim: 'provide "
            "communication access in a variety of settings throughout Simcoe County and Muskoka.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Cost is NOT published. Do not invent one.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.deafaccess.ca/interpreting-notetaking/",
        amount_url="",
        eligibility_url="https://www.deafaccess.ca/interpreting-notetaking/",
        apply_url="https://www.deafaccess.ca/interpreting-notetaking/",
        contact_url="https://www.deafaccess.ca/contact/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Live 'Request an Interpreter' route on the page; sitemap lastmod 2026-03-31. "
            "(705) 728-3577 · TTY (705) 728-3599 · info@deafaccess.ca. Notetaking is offered "
            "alongside interpreting. Street address omitted — see loc_deaf_access."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ THE RESPITE DOORS ══════════════
    P(
        program_id="prog_catulpa_childrens_respite",
        name="Children's Respite Services (Catulpa Community Support Services)",
        short_name="Catulpa Children's Respite",
        plain_language_summary=(
            "Respite funding for a school-aged child with a developmental disability, free, with "
            "applications open year-round and a re-application every year. Which agency is yours "
            "depends on where you live: Catulpa covers Orillia, Midland, Collingwood and Alliston and "
            "their surrounding areas; the Barrie-Innisfil-Base Borden area is Empower Simcoe's. There "
            "may be a wait — they will tell you if there is."),
        jurisdiction="local_on",
        serves_municipalities="Orillia|Midland|Collingwood|New Tecumseth|Penetanguishene|Tiny|Tay|Severn|Ramara|Wasaga Beach|Clearview",
        administering_tier="region",
        administering_body="Catulpa Community Support Services (MCCSS-funded)",
        program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
        age_min="4", age_max="18", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability|developmental_disability",
        diagnosis_gate_notes=(
            "Verbatim from Catulpa's own page, republished 2026-08-19 and read 2026-08-20: available "
            "to 'families residing in Orillia, Midland, Collingwood, Alliston, and surrounding areas "
            "who have a school-age child (up to 18 years of age) with a confirmed diagnosis of a "
            "developmental disability (IQ below 70).' The IQ-below-70 threshold is a hard "
            "psychological-assessment gate — a child with autism and an IQ above 70 does not meet it."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Verbatim: 'Funding is provided by the Ministry of Children, Community, and Social "
            "Services. There is no fee for this service. The program will take into consideration "
            "other funds your family receives for respite when developing the plan.' No per-family "
            "amount is published."),
        application_lifecycle="annual", renewal_interval_years="1",
        legislation_reference="",
        overview_url="https://www.catulpa.on.ca/programs/childrens-respite-services",
        amount_url="",
        eligibility_url="https://www.catulpa.on.ca/programs/childrens-respite-services",
        apply_url="https://www.catulpa.on.ca/programs/childrens-respite-services",
        contact_url="https://www.catulpa.on.ca/programs/childrens-respite-services",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Whitney Moore, Children's Services Intake, wmoore@catulpa.on.ca, (705) 733-3227 ext. "
            "2335; adults Angie Bridekirk ext. 2235, abridekirk@catulpa.on.ca; general respite "
            "mailbox catulparespite@catulpa.on.ca; 165 Ferris Lane, Barrie ON L4M 2Y1. Waitlist, "
            "verbatim: 'In some cases, funding may not be immediately available, and it may be "
            "necessary for you to be placed on a waitlist for services. We will notify you if this is "
            "the case.' Renewal: 'A Renewal Application and Family Respite Plan must be completed "
            "each year by families receiving funding.' ⚠ THE RESPITE-MATCHING WEBSITE IS DEAD AND "
            "TWO AGENCIES TOOK OVER, NOT ONE. respiteservices.com / supportyourway.ca stopped "
            "operating 2025-04-01 (Geneva Centre ended its role as owner and host); the closure "
            "notice's own host-agency list names 'Community Simcoe — Host Agency Empower Simcoe · "
            "Catulpa Community Support Services'. Empower Simcoe's live Family Services page STILL "
            "tells families to 'Visit supportyourway.ca', which now fails a TLS handshake in any "
            "browser (measured 2026-08-20T12:57:33Z). Never store that URL. Catulpa's own position: "
            "'alternative solutions are being explored' — a province-wide replacement is being "
            "SOUGHT, not in place. ⚠ CATCHMENT: Catulpa's respite and Family Resource service areas "
            "are NARROWER than its Passport catchment and do NOT name Barrie. Do not widen this row "
            "to loc_catulpa_passport's county-wide list. If a family is near the edge, call either "
            "agency and ask — they will say which is theirs."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="",
        program_mechanics=(
            "Apply directly to Catulpa year-round. A psychological assessment showing a full-scale IQ "
            "of 70 or below is the documentary gate. A Family Respite Plan is developed with a worker "
            "and re-filed annually alongside a Renewal Application. Catulpa also runs a Brief "
            "Resource Service — one to three sessions with a Family Resource Worker for families who "
            "have one or two goals (finding a camp, accessing respite money) rather than ongoing "
            "case management — and an enhanced respite funding stream for children who qualify for "
            "the Family Resource Program."),
    ),
    P(
        program_id="prog_empower_family_relief",
        name="Family Relief Program and Residential Respite (Empower Simcoe)",
        short_name="Empower Simcoe Family Relief",
        plain_language_summary=(
            "Respite money for a child under 18 with an intellectual disability living at home, and "
            "for adults referred through Developmental Services Ontario. Empower also runs "
            "'Respitality' — a hotel night, a dinner out, a membership — aimed at the caregiver "
            "rather than the child, which nothing else in this landscape does. The catchment is a "
            "boundary line, not a list of towns: broadly the Barrie-Innisfil-Base Borden area. If you "
            "live in Orillia, Midland, Collingwood or Alliston, Catulpa is your agency instead."),
        jurisdiction="local_on",
        serves_municipalities="Barrie|Innisfil|Springwater|Essa|Oro-Medonte",
        administering_tier="region",
        administering_body="Empower Simcoe (MCCSS-funded)",
        program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability",
        diagnosis_gate_notes=(
            "Verbatim, read in a driven browser 2026-08-20 (curl gets a Cloudflare 403, not a page): "
            "'CRITERIA FOR SERVICE: Children (under 18 years old) diagnosed with an Intellectual "
            "Disability and Adults who are deemed eligible and referred through Developmental "
            "Services Ontario and are living at home with their parent/guardian.' Geographic area, "
            "verbatim and NOT to be paraphrased into a municipality list because it does not map onto "
            "one: 'The area bounded by Elmvale with Horseshoe Valley Road to the north, 9th line of "
            "Oro to the east, Simcoe County boundary to the south, Highway 27 up to Thornton and Base "
            "Borden from Highway 27 to 90 on the west.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Family Relief funding amount is not published. Residential Respite is fee-for-service "
            "and the rate is NOT published — verbatim: 'Services are available on a fee-for-service "
            "basis, with fees due after booking and prior to service commencement.' The rate is on "
            "the phone ledger (705-726-9082 ext. 2259), not estimated here."),
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="Services and Supports to Promote the Social Inclusion of Persons with Developmental Disabilities Act; Child and Family Services Act",
        overview_url="https://www.empowersimcoe.ca/family-services/",
        amount_url="",
        eligibility_url="https://www.empowersimcoe.ca/family-services/",
        apply_url="https://www.empowersimcoe.ca/family-services/",
        contact_url="https://www.empowersimcoe.ca/family-services/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "THREE LIVE ROUTES, verbatim: 'Children's Family Relief Program: Complete the online "
            "application form (below) and upload the supporting diagnostic documentation · Adult "
            "Funding: Apply through Developmental Services Ontario at 1-855-277-2121, "
            "dsocentraleast@yssn.ca · Residential Respite: Contact the Respite Coordinator at "
            "705-726-9082 ext. 2259.' Program mailbox familyreliefadmin@empowersimcoe.ca. "
            "⚠ THE FOURTH ROUTE ON EMPOWER'S OWN LIST IS DEAD, and this row exists partly to say so. "
            "The page instructs: 'Respite Information and Options: Visit supportyourway.ca to connect "
            "with a screened respite provider (Community Helper for Active Participation).' That site "
            "stopped operating 2025-04-01. Measured 2026-08-20T12:57:33Z: https fails the TLS "
            "handshake outright (so a family typing the address as published gets an error page, "
            "because every modern browser tries https first); plain http 302s to respiteservices.com, "
            "which says 'effective April 1, 2025, this site no longer operational. The Geneva Centre "
            "in Toronto, which has hosted the site since its launch, has made the difficult decision "
            "to end their role as owner and host of this site. Please contact your local host agency…' "
            "DO NOT STORE supportyourway.ca AS A URL ANYWHERE. The closure notice names TWO Simcoe "
            "successors, not one — Empower Simcoe (familyreliefadmin@empowersimcoe.ca) and Catulpa "
            "(catulparespite@catulpa.on.ca) — and the geographic split above decides which is yours. "
            "RESPITALITY, verbatim, and it is a programme type nothing else in Layer 1 resembles: "
            "'The goal is for Caregivers to experience a well-deserved break in a welcoming and "
            "comfortable environment through overnight stays at Hotels and Resorts, dinners out, "
            "memberships, and attractions in their community.'"),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="",
        program_mechanics=(
            "Children: online application plus diagnostic documentation, direct to Empower Simcoe. "
            "Adults: Developmental Services Ontario 1-855-277-2121 first — Empower cannot take an "
            "adult referral directly. Residential Respite: book through the Respite Coordinator; fees "
            "are due after booking and BEFORE the stay, and additional assessments may be required to "
            "tailor the placement."),
    ),
    P(
        program_id="prog_e3_respite",
        name="Respite Care (E3 Community Services, Collingwood)",
        short_name="E3 Respite",
        plain_language_summary=(
            "Paid respite at a fully accessible site in Collingwood — $150 for a day, $150 for an "
            "overnight stay. You register through Developmental Services Ontario rather than with E3 "
            "directly, so the gate is DSO's: an adult 18 or over with a developmental disability."),
        jurisdiction="local_on", serves_municipalities="Collingwood|Wasaga Beach|Clearview",
        administering_tier="region",
        administering_body="E3 Community Services Inc.",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="18", age_max="", gateway_program_id="prog_dso", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="developmental_disability|intellectual_disability",
        diagnosis_gate_notes=(
            "E3 publishes NO disability gate and NO age split of its own. Its entire eligibility "
            "prose, verbatim 2026-08-20: 'Eligibility is determined through an application process.' "
            "The route IS the gate: 'Register via Developmental Services Ontario to start' — and "
            "DSO's statutory function under SIPDDA is adults 18+ with a developmental disability "
            "(loc_dso_central_east). State the gate as DSO's, in DSO's words, not as E3's. The 211 "
            "record's children's/adult age split is a bare age statement with no disability content "
            "and is NOT carried."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "$150 per day or $150 per overnight stay, from E3's own page 2026-08-20: 'Families can "
            "arrange respite care for a fee of $150 per day or $150 per overnight stay.' ⚠ THREE "
            "TIMES the $50 figure in the 211 record (last updated 2026-01-09) — a $100-a-night error "
            "on the exact number a caregiver budgets against. Use $150, sourced to E3."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://e3.ca/services/respite-services/",
        amount_url="https://e3.ca/services/respite-services/",
        eligibility_url="https://e3.ca/services/respite-services/",
        apply_url="https://e3.ca/services/respite-services/",
        contact_url="https://e3.ca/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Catchment: E3 publishes only the location — 'The location is in Collingwood, Ontario and "
            "is fully accessible.' The three-municipality serves list is loc_e3_community's South "
            "Georgian Bay footprint and must NOT be widened to the county. Both register-implied "
            "paths (/childrens-services/respite-services/ and /adult-services/respite-services/) "
            "redirect to ONE page. (705) 445-6351; 100 Pretty River Pkwy N, Collingwood ON L9Y 4X2. "
            "The 211 record's ext. 328 is directory-only."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ CTN — the two doors that do NOT require client status the way you'd expect ══════════════
    P(
        program_id="prog_ctn_equipment_loan",
        name="Equipment Loan Program (Children's Treatment Network of Simcoe York)",
        short_name="CTN Equipment Loan",
        plain_language_summary=(
            "You can borrow adapted recreation equipment — a beach wheelchair, a sledge, an adapted "
            "bike, a floating chair — for two weeks, and you do NOT need to be a CTN client. Email "
            "equipment@ctnsy.ca and pick it up in Barrie. Therapy and complex clinical equipment are "
            "longer loans but only if your child already receives OT or PT through CTN."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Children's Treatment Network of Simcoe York (CTNSY)",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="0", age_max="19", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Three tiers, three gates, all verbatim 2026-08-20. RECREATION: 'Recreation equipment can "
            "be borrowed for two weeks by families living in Simcoe County or York Region who have "
            "kids and youth with disabilities or developmental needs, REGARDLESS OF CTN STATUS.' "
            "THERAPY: 'Therapy equipment can be borrowed for up to 12 weeks by families who are "
            "actively receiving OT/PT services through CTN.' COMPLEX CLINICAL: 'can be borrowed for "
            "long periods of time (up to one year) by families of kids and youth who receive OT/PT "
            "services through CTN.' The 'regardless of CTN status' clause is the one that opens the "
            "door to non-clients and it is why this row exists."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free loan; no fee published.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.ctnsy.ca/Program-Services/Equipment-Loan-Program.aspx",
        amount_url="",
        eligibility_url="https://www.ctnsy.ca/Program-Services/Equipment-Loan-Program.aspx",
        apply_url="https://www.ctnsy.ca/Program-Services/Equipment-Loan-Program.aspx",
        contact_url="https://www.ctnsy.ca/Program-Services/Equipment-Loan-Program.aspx",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "equipment@ctnsy.ca, or speak to your OT/PT. Pickup, verbatim: 'Recreation equipment is "
            "stored and may be picked up at our Barrie and Richmond Hill sites' — Barrie site is The "
            "Common Roof, 165 Ferris Lane. Named inventory: Hippocampe · Snow Coach · sledges for "
            "adapted skating and hockey · Polar Ski Sets · adapted bikes and adult trikes · Stab Fixe "
            "bike wheel stabilizer · Freewheel for manual wheelchairs · We Carry Kevan backpack · The "
            "Overcomer · GRIT Freedom Chair · Mobi-Chair floating wheelchair. Currency: live events "
            "panel carried dated August 22 and August 24, 2026 sessions."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_ctn_family_fund",
        name="CTN Family Fund (Children's Treatment Network of Simcoe York)",
        short_name="CTN Family Fund",
        plain_language_summary=(
            "A small hardship fund for the things nothing else covers — getting to appointments, "
            "therapeutic or safety equipment, some medications. The rule that decides whether you can "
            "use it: you CANNOT apply yourself. Ask a service provider you already work with to apply "
            "on your behalf. They do not publish an amount, and they describe the support as modest "
            "and limited."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Children's Treatment Network of Simcoe York (CTNSY)",
        program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
        age_min="0", age_max="19", gateway_program_id="", is_gateway="false",
        is_means_tested="true", means_tested_on="demonstrated_financial_barrier",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Families of kids and youth with disabilities and developmental "
            "needs often face additional costs that can add to the challenges of daily life. The CTN "
            "Family Fund helps address some of these pressures by providing modest, financial support "
            "for essential needs not fully funded through other sources. Support may be used for "
            "items such as transportation to appointments, therapeutic or safety equipment and some "
            "medications. While limited, this support can make a meaningful difference for families "
            "facing immediate financial barriers.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Amount is undefined beyond 'modest' and 'limited'. Do not invent a figure."),
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.ctnsy.ca/About-Us/CTN-Family-Fund.aspx",
        amount_url="",
        eligibility_url="https://www.ctnsy.ca/About-Us/CTN-Family-Fund.aspx",
        apply_url="https://www.ctnsy.ca/About-Us/CTN-Family-Fund.aspx",
        contact_url="https://www.ctnsy.ca/About-Us/CTN-Family-Fund.aspx",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE ROUTE IS THE WHOLE POINT, verbatim: 'If you are a family that would like to apply "
            "for support from the CTN Family Fund, please talk with one of your current service "
            "providers. If you are a service provider and would like to apply to the fund on behalf "
            "of a family, please review the Family Fund Policy and complete the Family Fund "
            "Application Form available on the Network Hub.' A FAMILY CANNOT SELF-APPLY — the useful "
            "advice is to name the provider they already see and ask that person to file it. "
            "CTNfamilyfund@ctnsy.ca; Children's Treatment Network, 13175 Yonge St., Richmond Hill ON "
            "L4E 0G6 (Attn: Finance Department, Family Fund). Charitable Registration Number "
            "830649141RR001."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ OWNER-APPROVED 2026-08-20 (ADJ-13 flag resolved) ══════════════
    P(
        program_id="prog_matthews_house_memory_care",
        name="Memory Care & Dementia Day Program (Matthews House, Alliston)",
        short_name="Matthews House Memory Care Day Program",
        plain_language_summary=(
            "A weekday day program in Alliston, 9:30 to 3, $30 a day with lunch and snacks included, "
            "for someone with mild-to-moderate cognitive change — including from Parkinson's or a "
            "stroke, not only from dementia. No age limit is published. There is a PSW on site for "
            "toileting and an RPN for medications, and the programme's own stated purpose includes "
            "giving the caregiver a break."),
        jurisdiction="local_on",
        serves_municipalities="New Tecumseth|Adjala-Tosorontio|Essa|Bradford West Gwillimbury|Innisfil",
        administering_tier="region",
        administering_body="Matthews House Hospice, Alliston",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="physical_disability|mental_health",
        diagnosis_gate_notes=(
            "FOUR criteria, verbatim 2026-08-20: 'Mild-Moderate dementia or cognitive impairment "
            "(open to those with Parkinson's Disease, Stroke, etc. with cognitive changes) · Requires "
            "assistance with Instrumental Activities of Daily Living (IADLs), cueing for ADLs · "
            "Requires no more than one person assistance for transfers and mobility · Responsive "
            "behaviours need to have a management plan.' NO AGE GATE IS PUBLISHED — confirmed by "
            "reading the whole page; the four bullets contain no age term. ⚠ THE FOURTH BULLET IS A "
            "REAL GATE: a family whose relative has unmanaged responsive behaviours is not yet "
            "eligible, and should be told that rather than turned away at the door. This programme "
            "enters Layer 1 through its DAY-PROGRAM door, not its hospice door: it names a "
            "disability-shaped population (Parkinson's, stroke) and states a functional-impairment "
            "requirement. An under-65 stroke or Parkinson's family in South Simcoe otherwise gets "
            "silence from us."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Verbatim: 'Monday to Friday, 9:30am to 3pm, $30 per day · Lunch & snacks are provided · "
            "Facilitated by a Recreational Therapist, PSW, and trained volunteers.'"),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.matthews.house/memory-care-dementia-day-program",
        amount_url="https://www.matthews.house/memory-care-dementia-day-program",
        eligibility_url="https://www.matthews.house/memory-care-dementia-day-program",
        apply_url="https://www.matthews.house/memory-care-dementia-day-program",
        contact_url="https://www.matthews.house/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Route, verbatim: 'Contact us to speak with a Hospice Care Coordinator.' (705) 435-7218 · "
            "fax (705) 435-2755 · communications@matthews.house · 131 Wellington Street East, Alliston "
            "ON L9R 1G7. A 'Health care Provider Referral Form' is published site-wide. TWO STAFFING "
            "FACTS A FAMILY WILL WANT, verbatim: 'We will provide assistance with toileting and will "
            "have a PSW on site to assist with toileting routines. We also have an RPN on site to "
            "assist with administering medications.' Stated purpose includes 'to provide respite for "
            "caregivers to reduce burnout'. ⚠ CATCHMENT GRAIN: the programme page publishes NO "
            "catchment at all. The organisation-level statement on the same site is 'must fundraise "
            "over $2 million to continue to serve South Simcoe County' — so the serves list here is "
            "South Simcoe on the organisation's words, and the row must say the PROGRAMME sets no "
            "published geographic rule. Do not invent 'New Tecumseth' as a published gate. ⚠ URL: "
            "matthewshospice.ca is NXDOMAIN as of 2026-08-20 (dig returns status NXDOMAIN with zero "
            "answer records on A, ANY and NS; curl exits 000 on http and https, www included). It is "
            "NOT a redirect — the domain no longer resolves. Store www.matthews.house only."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ FRANCOPHONE ══════════════
    P(
        program_id="prog_chigamik_fls_navigation",
        name="French Language System Navigation (Centre de santé communautaire CHIGAMIK, Midland)",
        short_name="Chigamik French System Navigation",
        plain_language_summary=(
            "A navigator who works in French to find you services — health, food, money, housing, "
            "education, employment, mental health — and who connects you to French-speaking "
            "professionals, by video through the Ontario Telemedicine Network if there is nobody "
            "local. This is a service the Province has formally designated in French under the French "
            "Language Services Act, so the right to get it in French is statutory, not a courtesy."),
        jurisdiction="local_on",
        serves_municipalities="Midland|Penetanguishene|Tiny|Tay|Severn|Springwater|Oro-Medonte|Wasaga Beach|Collingwood|Clearview|Ramara|Barrie|Orillia",
        administering_tier="region",
        administering_body="Centre de santé communautaire Chigamik Community Health Centre",
        program_type="service_eligibility_gateway", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="true",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "⚠ THE GATE IS FUNCTIONAL AND LINGUISTIC, NOT DIAGNOSTIC — flagged rather than dressed "
            "up. Verbatim 2026-08-20: 'Si vous éprouvez des difficultés dans les domaines de la "
            "santé, de l'alimentation, des finances, du logement, de l'éducation, de l'emploi, de la "
            "santé mentale et plus, et que vous êtes à la recherche d'autres personnes qui parlent le "
            "français, veuillez communiquer avec la navigatrice du système en français.' The words "
            "handicap / incapacité / besoins particuliers do NOT appear. The referral form's own "
            "reason-for-referral checklist is broader still and names 'Mental Health (coping skills, "
            "psychological assessments)', 'Income and Social Status', 'Housing', 'Justice or Legal', "
            "'Healthy Child Development' and 'Services via OTN'. This ships on the same class rule as "
            "the carried 211 bodies: navigation is the designated service, and the disability hook is "
            "the population navigated FOR."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free; no fee published.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="French Language Services Act, O. Reg. 398/93 para. 35.0.2(ii)",
        overview_url="https://www.chigamik.ca/fr/services/allied-health/navigation-du-systeme-en-francais",
        amount_url="",
        eligibility_url="https://www.chigamik.ca/fr/services/allied-health/navigation-du-systeme-en-francais",
        apply_url="https://www.chigamik.ca/fr/services/allied-health/navigation-du-systeme-en-francais",
        contact_url="https://www.chigamik.ca/fr/a-notre-sujet/devenez-client",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "THE STATUTORY HOOK, discharging ADJ-15's condition so a later session can re-judge the "
            "scope call without re-fetching. O. Reg. 398/93 (Designation of Public Service Agencies) "
            "under the French Language Services Act, body verified live 2026-08-20 via r.jina.ai "
            "(a direct curl returns a 200 that is a JavaScript shell with NO Schedule content — a 200 "
            "that is not a read), para. 35.0.2 verbatim: 'Centre de santé communautaire Chigamik "
            "Community Health Centre in respect of the following programs carried out on behalf of "
            "the Ministry of Health: i. Primary Care Services. ii. Community Outreach, FRENCH "
            "LANGUAGE SYSTEM NAVIGATION, Mental Health and Addictions Counselling, Physiotherapy and "
            "Nutrition Services. iii. Administration and Management.' The designation is "
            "PROGRAMME-scoped, not organisation-scoped, and French Language System Navigation is "
            "designated in its own right. Consolidation amended through O. Reg. 181/25 and 332/25. "
            "⚠ CATCHMENT, and it is the single thing a caregiver cannot get anywhere else: the page "
            "states its own geography as 'la zone de service du RLISS de Simcoe Nord Muskoka' — carry "
            "North Simcoe Muskoka as the geography, and do NOT repeat 'RLISS' to a family (the LHIN "
            "was dissolved in 2021 and the name on the page is stale). Chigamik's primary-care "
            "eligibility widens for francophones: 'Si vous préférez recevoir les services en français "
            "ou que vous en avez besoin, vous devez habiter dans la zone de service ou dans la plus "
            "vaste région de Simcoe Muskoka' — so a Barrie or Orillia francophone family IS in "
            "catchment. CONTACT: 705-527-4154 ext. 258, referrals to celeste.lalonde@chigamik.ca, fax "
            "705.526.2870. Ship the ROLE ('la navigatrice du système en français') and the extension; "
            "the personal name is corroborated only on an undated agency-hosted form, so treat it as "
            "medium confidence and do not lead with it. The register's 'ext. 7258' is wrong. "
            "⚠ ROUTING HAZARD worth telling a family: on the FRENCH page the link labelled "
            "'Formulaire … (FR)' serves an ENGLISH-ONLY PDF; _FR.pdf and _FRE.pdf both 404. "
            "ESCALATION, verbatim: 'S'il nous est impossible de trouver les services dont vous avez "
            "besoin dans votre collectivité, nous vous mettront en contact avec des professionnels "
            "qui parlent le français par le biais des services du Réseau Télémédecine Ontario.'"),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_la_cle_sej",
        name="Service d'aide pour les enfants et les jeunes (La Clé d'la Baie en Huronie)",
        short_name="La Clé — child & youth mental health (French)",
        plain_language_summary=(
            "Free, confidential mental health support in French for children and youth up to 18 "
            "anywhere in Simcoe County, including in every French-language school in the county. It "
            "covers self-esteem, emotional regulation, behaviour, social skills, depression, anxiety, "
            "ADHD and stress. The limit to know up front: it is for MILD TO MODERATE difficulties — a "
            "child in crisis is not the population. A youth of 16 or older can call for themselves."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="La Clé d'la Baie en Huronie (MCCSS-funded)",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="0", age_max="18", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="mental_health",
        diagnosis_gate_notes=(
            "Verbatim from /services-offerts/ 2026-08-20: 'Notre service francophone travaille en "
            "étroite collaboration avec les parents, les écoles et les organismes communautaires pour "
            "soutenir les enfants et les jeunes qui présentent des difficultés LÉGÈRES OU MODÉRÉES en "
            "santé mentale tel que : Estime de soi · Gestion des émotions · Problèmes de comportement "
            "· Problèmes d'habileté sociale · Dépression · Anxiété · TDA/H · Stress.' The "
            "mild-to-moderate limit must ship with the row. Catchment verbatim: 'La Clé offre des "
            "services de santé mentale aux enfants et aux jeunes du comté de Simcoe jusqu'à l'âge de "
            "18 ans', and delivery: 'Nous offrons des services dans toutes les écoles francophones du "
            "comté de Simcoe.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Free, stated twice: 'Ce service est gratuit et confidentiel' and 'Doit-on payer pour "
            "obtenir les services de santé mentale jeunesse de La Clé ? Non, nos services sont "
            "entièrement gratuits.'"),
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://lacle.ca/enfance-famille/sej/",
        amount_url="",
        eligibility_url="https://lacle.ca/enfance-famille/sej/services-offerts/",
        apply_url="https://lacle.ca/enfance-famille/sej/comment-sinscrire/",
        contact_url="https://lacle.ca/enfance-famille/sej/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "ROUTE, verbatim: 'Si tu es âgé de 16 ans ou plus, tu peux communiquer directement avec "
            "nous au 705 549-3116, poste 7162. Un intervenant te contactera pour faire l'évaluation "
            "initiale des besoins.' Under 16 — a downloadable 'Formulaire de référence'. "
            "serviceenfance@lacle.ca; head office 63 rue Main, Penetanguishene, 705 549-3116; Barrie "
            "office 2 promenade Marsellus, 705 725-9755; toll-free 1 877 316-6449. OPERATIONAL LAYER "
            "worth carrying: year-round with no summer break; sessions need not happen at school "
            "('notre bureau, des centres communautaires, dans les bibliothèques, les bureaux de New "
            "Path'); the child may request the worker's gender at the cost of a longer wait; parent "
            "support exists ONLY where the child is already a client, and otherwise 'Nous pourrons "
            "référer les parents … vers une ressource appropriée du comté de Simcoe.' La Clé is also "
            "the FRENCH entry point to Simcoe's infant and early-childhood mental health pathway "
            "(0-3.8 years) — 705 549-3116 poste 7162; the English entry point is Healthy Babies "
            "Healthy Children at SMDHU, 705-721-7520 ext. 6850 (prog_smdhu_hbhc). That pathway is "
            "owned by the Comité de la mise en œuvre du comté de Simcoe, co-chaired from Family "
            "Connexions of Simcoe Muskoka and EarlyON Child and Family Centre - Simcoe North, with a "
            "SickKids-edited pathway map (Feb 2025) and a user guide (March 2025)."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ MONEY ROWS ══════════════
    P(
        program_id="prog_dsasc_childrens_bursary",
        name="Children's Recreation & Therapy Bursary (Down Syndrome Association of Simcoe County)",
        short_name="DSASC Children's Bursary",
        plain_language_summary=(
            "Up to $500 a year toward recreation, therapy, or assistive devices and equipment for a "
            "member under 21 with Down syndrome. Two mechanics decide whether you can actually use "
            "it: you must hold a current DSASC membership, and the money is a REIMBURSEMENT — you pay "
            "first and are paid back within 30 days of submitting receipts. Membership is $25 a year "
            "and the Association will waive that fee if it is a barrier; ask."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Down Syndrome Association of Simcoe County (DSASC)",
        program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
        age_min="0", age_max="21", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability|developmental_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'We invite all DSASC members under the age of 21 who are living "
            "with Down syndrome to apply… Funding will be divided evenly among eligible applicants, "
            "with a maximum of $500 per individual.' And the hard gate: 'Applicants must hold a "
            "current DSASC membership.' Bursaries are NOT open to associate members — full membership "
            "only."),
        typical_annual_value_low="", typical_annual_value_high="500",
        typical_annual_value_notes=(
            "Maximum $500 per individual, and the pot is divided evenly among eligible applicants — "
            "so the actual amount depends on how many apply. ELIGIBLE EXPENSES, verbatim and the "
            "sharpest thing on the page: 'Eligible expenses include recreation and therapy programs, "
            "as well as assistive devices and equipment (e.g., bikes, tablets) FOLLOWING THE "
            "GUIDELINES OF THE PROVINCIAL SSAH PROGRAM' — so what SSAH will fund is the test."),
        application_lifecycle="annual", renewal_interval_years="1",
        legislation_reference="",
        overview_url="https://www.dsasc.ca/bursaries.html",
        amount_url="https://www.dsasc.ca/bursaries.html",
        eligibility_url="https://www.dsasc.ca/bursaries.html",
        apply_url="https://www.dsasc.ca/bursaries.html",
        contact_url="https://www.dsasc.ca/contact-us.html",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ PHRASE THE CYCLE TRUE IN BOTH WINDOWS: the bursary runs an annual cycle that has "
            "opened around September 1 with an early-October deadline (notified November 1, receipts "
            "by June 1, reimbursed within 30 days); the page read 'Applications now closed.' when "
            "checked 2026-08-20. Confirm the current cycle before applying. ⚠ TWO MECHANICS THAT "
            "DECIDE WHETHER THIS HELPS OR MISLEADS: (a) it is a REIMBURSEMENT — 'Bursary funds will "
            "be reimbursed to parents within 30 days of submission' — a family that cannot front the "
            "money cannot use it; (b) the application form carries a REQUIRED volunteer/fundraising "
            "commitment field: 'Please list specific ways you can volunteer, and/or which fundraiser "
            "you are your family plan to participate in'. MEMBERSHIP: $25/year full membership, "
            "January-December; adults 18+ with Down syndrome can apply for a FREE full membership as "
            "a self-advocate; and 'If the $25 fee is a barrier to membership, please email … to have "
            "this fee waived' — that waiver sentence is the most useful thing on the site. "
            "⚠ INTERNAL INCONSISTENCY, live, flagged not smoothed: the form is headed 'Children's and "
            "Young Adults Independence Bursary Application, 2026' but asks 'I have paid my membership "
            "fees for the 2024 year.' 705.817.1019 · info@dsasc.ca · 170 Steel St, Barrie ON L4M 2G4."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules=(
            "Annual cycle: applications have opened around September 1 with an early-October "
            "deadline; notification November 1; receipts submitted by June 1; reimbursement within 30 "
            "days of submission. Divided evenly among eligible applicants to a $500 per-person cap."),
        program_mechanics="",
    ),
    P(
        program_id="prog_dsasc_young_adults_bursary",
        name="Young Adults Independence Bursary (Down Syndrome Association of Simcoe County)",
        short_name="DSASC Young Adults Bursary",
        plain_language_summary=(
            "Up to $600 a year for a DSASC member with Down syndrome who has finished school, toward "
            "programs and supports that build independence, or assistive devices and equipment. Same "
            "mechanics as the children's bursary: current full membership required, and it pays you "
            "back after you spend rather than up front."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Down Syndrome Association of Simcoe County (DSASC)",
        program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
        age_min="18", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability|developmental_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'We also invite all DSASC young adult members with Down syndrome, "
            "WHO HAVE COMPLETED SCHOOL, to apply… maximum of $600 per individual… Eligible expenses "
            "include programs and supports that encourage independence, as well as assistive devices "
            "and equipment (e.g., bikes, tablets) following the guidelines of the Provincial SSAH "
            "program.' And: 'Applicants must hold a current DSASC membership.' The gate is completion "
            "of school, not an age number."),
        typical_annual_value_low="", typical_annual_value_high="600",
        typical_annual_value_notes="Maximum $600 per individual; funding divided evenly among eligible applicants.",
        application_lifecycle="annual", renewal_interval_years="1",
        legislation_reference="",
        overview_url="https://www.dsasc.ca/bursaries.html",
        amount_url="https://www.dsasc.ca/bursaries.html",
        eligibility_url="https://www.dsasc.ca/bursaries.html",
        apply_url="https://www.dsasc.ca/bursaries.html",
        contact_url="https://www.dsasc.ca/contact-us.html",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Shipped as a SIBLING stream, not merged with prog_dsasc_childrens_bursary: the gate "
            "('completed school' vs 'under 21') and the amount ($600 vs $500) both differ, and "
            "merging them would mislead. Same cycle, same reimbursement mechanic, same required "
            "volunteer/fundraising field, same 'Applications now closed.' status when checked "
            "2026-08-20 — see the children's row for the full mechanics and the membership fee "
            "waiver. 705.817.1019 · info@dsasc.ca."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules=(
            "Annual cycle: opens around September 1, early-October deadline, notification November 1, "
            "receipts by June 1, reimbursed within 30 days. Applications were closed when last "
            "checked on 2026-08-20."),
        program_mechanics="",
    ),
    P(
        program_id="prog_simcoe_extended_health_benefits",
        name="Extended Health Benefits on Leaving Ontario Works (County of Simcoe)",
        short_name="Simcoe Extended Health Benefits",
        plain_language_summary=(
            "If your income rises enough to end your Ontario Works but your health costs are high, "
            "the County can keep paying them. The two disability items are the ones nobody expects: "
            "it pays the CONSUMER CONTRIBUTION you owe under the Assistive Devices Program, and it "
            "pays batteries and repairs for mobility devices. The trap is the timing rule — you must "
            "have been receiving Ontario Works in the month immediately before the month you became "
            "ineligible. Not 'you used to be on OW'; last month."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="County of Simcoe — Ontario Works",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="prog_ow", is_gateway="false",
        is_means_tested="true", means_tested_on="assets_and_prior_ow_receipt",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim from the County's live page 2026-08-20: 'People who have high prescription drug "
            "or other health-related costs and who are no longer eligible for assistance due to the "
            "amount of their income may be eligible to receive Extended Health Benefits. People are "
            "required to continue to meet the prescribed asset limits to be eligible and MUST HAVE "
            "BEEN IN RECEIPT OF ONTARIO WORKS ASSISTANCE IN THE MONTH IMMEDIATELY BEFORE THE MONTH IN "
            "WHICH THEY BECAME INELIGIBLE.' The two disability items, verbatim from the benefit list: "
            "'consumer contribution for an assistive device and eligibility assessment under the "
            "Assistive Devices Program (ADP)' and 'batteries and necessary repairs for mobility "
            "devices'."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Also covers prescription drugs, vision care for dependent children, diabetic and "
            "surgical supplies and dressings, 'medical transportation costs over $15 per month per "
            "benefit unit', and routine eye exams once per 24 months. ⚠ DURATION IS NOT PUBLISHED — "
            "'How long a person can receive these benefits for will depend upon the type of income "
            "they are receiving.' Do not invent a window."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://simcoe.ca/residents/ontario-works/benefits/",
        amount_url="",
        eligibility_url="https://simcoe.ca/residents/ontario-works/benefits/",
        apply_url="https://simcoe.ca/residents/ontario-works/contact/",
        contact_url="https://simcoe.ca/residents/ontario-works/contact/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "705-722-3132, any County OW office. THE ADP INTERACTION IS THE REAL PRIZE and it is why "
            "this row exists: ADP requires a 25% consumer contribution and this benefit pays it — see "
            "int_simcoe_ehb_pays_adp_contribution. County OW offices: Alliston, Barrie, Bradford, "
            "Collingwood, Orillia, Midland, and Angus by appointment; the County operates offices "
            "INSIDE both separated cities (Barrie Ontario Works Office, 136 Bayfield Street, 4th "
            "Floor; Orillia Ontario Works Office, 250 West Street N, Unit#6), which is part of why "
            "the County rows carry Barrie and Orillia. ⚠ CURRENCY CORRECTION: there is no 2026 rate "
            "table on this page (method: full-text search of the fetched body 2026-08-20, zero hits "
            "for rate/effective/amount figures) — currency rests on the maintained site plus dated "
            "operational content elsewhere in the OW set. Only Toronto's equivalent "
            "(prog_toronto_extended_health_benefit) was carried before this row."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_orillia_owls",
        name="OWLS — Orillia Wheelchair Limousine Service",
        short_name="Orillia OWLS",
        plain_language_summary=(
            "Orillia's specialized transit: an application-based, curb-to-curb, wheelchair-accessible "
            "service for residents who cannot use conventional transit. Book at least 24 hours ahead "
            "— up to a month ahead — and trips are first come, first served. A support person rides "
            "free on both OWLS and conventional Orillia Transit, but you apply for that separately "
            "using Section E of the ridership application."),
        jurisdiction="local_on", serves_municipalities="Orillia",
        administering_tier="single_tier",
        administering_body="City of Orillia — Transit Division (operated under contract by TOK Transit)",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="physical_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Accessible transportation in Orillia is provided through the "
            "City's Orillia Wheelchair Limousine Service (OWLS). Residents can apply for this "
            "application-based, curb-to-curb service if they are unable to use conventional public "
            "transit and need the assistance of a wheelchair-accessible vehicle.' Support-person "
            "provision, verbatim: 'Support persons ride free of charge. Riders who require a support "
            "person must show a need for assistance with mobility, communication, accessibility, or "
            "personal or medical care. A support person may be a personal support worker, volunteer, "
            "family member, or friend.' Constraint: 'A registered OWLS client cannot act as an "
            "attendant.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "See prog_orillia_transit_accessible_fares for the fare, which is the same $2.00 as "
            "conventional transit. Companions who are not support persons 'must pay the fares they "
            "would pay if they were travelling on conventional transit.'"),
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="Accessibility for Ontarians with Disabilities Act — Integrated Accessibility Standards",
        overview_url="https://www.orillia.ca/en/living-here/transit/accessible-transportation/",
        amount_url="https://www.orillia.ca/en/living-here/transit/transit-schedule-and-fares/",
        eligibility_url="https://www.orillia.ca/en/living-here/transit/accessible-transportation/",
        apply_url="https://www.orillia.ca/en/living-here/transit/accessible-transportation/",
        contact_url="https://www.orillia.ca/en/living-here/transit/accessible-transportation/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Booking 705-327-0411; Transit Division 705-325-3975; service@orillia.ca; 50 Andrew St. "
            "S. OPERATIONAL RULES, verbatim: 'Request your trip at least 24 hours ahead. Trips may be "
            "booked up to one month in advance. All trips are scheduled on a first-come, first-served "
            "basis'; 'Children under 13 travelling without an attendant must be met by an adult at "
            "their destination.' A written appeal route to the Transit Division exists. Support-person "
            "route, verbatim: 'please have the support person fill out Section E: Support Person "
            "Application of the ridership application' — and unlike Barrie's card, Orillia's applies "
            "to BOTH conventional and specialized service. CROSS-BOUNDARY: an Orillia resident is "
            "'outside Simcoe County's service area' for County LINX PLUS+ but reaches it through "
            "OWLS by cross-boundary application with a week's notice — see prog_simcoe_linx_plus."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_orillia_transit_accessible_fares",
        name="Orillia Transit — Accessible Fare Provisions (CNIB free, support person free, affordable transit initiative)",
        short_name="Orillia Transit accessible fares",
        plain_language_summary=(
            "Orillia charges one flat $2.00 fare to every adult and senior alike, with a $10 seven-day "
            "pass and a $30 thirty-day pass. Two disability provisions sit on top: a valid CNIB card "
            "rides free, and a support person rides free on both conventional transit and OWLS. Be "
            "clear about what the low fare is and is not — it is a UNIVERSAL reduction that applies "
            "to everyone regardless of income, not a low-income fare, and the City has committed to "
            "it only through March 31, 2027."),
        jurisdiction="local_on", serves_municipalities="Orillia",
        administering_tier="single_tier",
        administering_body="City of Orillia — Transit Division",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="sensory|physical_disability",
        diagnosis_gate_notes=(
            "CNIB, verbatim 2026-08-20: 'Those with a valid CNIB card may ride Orillia Transit for "
            "free.' A credential gate, no application. Support person, verbatim: 'Support Persons "
            "apply to both conventional and specialized transportation services'; 'Neither service "
            "can charge fares to support persons. People who need assistance from a support person "
            "when travelling must demonstrate this need.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "⚠ PHRASED TRUE IN BOTH WINDOWS. Orillia Transit and OWLS charge a single fare of $2.00 "
            "for all adults and seniors alike, with a $10.00 7-day pass and a $30.00 30-day pass. "
            "These are reduced rates set under the City's affordable transit initiative, which "
            "applies to EVERY rider regardless of income and which the City has committed to through "
            "March 31, 2027; the rates after that date are set by Council and are not yet published. "
            "The City's own sentence: 'Through the affordable transit initiative, reduced fares are "
            "currently in place until March 31, 2027.' THE INITIATIVE KILLED THE USUAL DISCOUNTS — "
            "there is no separate senior fare and no separate student fare to be had, because the one "
            "flat adult fare already sits below them; teens ride free. So a family comparing Orillia "
            "with Barrie will find no concession card to apply for here."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.orillia.ca/en/living-here/transit/transit-schedule-and-fares/",
        amount_url="https://www.orillia.ca/en/living-here/transit/transit-schedule-and-fares/",
        eligibility_url="https://www.orillia.ca/en/living-here/transit/transit-schedule-and-fares/",
        apply_url="https://www.orillia.ca/en/living-here/transit/accessible-transportation/",
        contact_url="https://www.orillia.ca/en/living-here/transit/accessible-transportation/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "705-325-3975 · service@orillia.ca. ⚠ THIS DOES NOT FILL THE low_income_transit_fare CELL "
            "AND MUST NEVER BE PRESENTED AS THOUGH IT DOES — the reduction is universal, not "
            "income-tested. The only income-tested fare in the whole Simcoe service area is Innisfil's "
            "(prog_innisfil_fair_transit). Verified absence of an income-tested fare on six other "
            "systems (Barrie, Orillia, County LINX, Mid-Pen, Colltrans, Wasaga Beach), method = the "
            "complete published fare table read in the live page body 2026-08-20. But 'no income-"
            "tested fare' is NOT 'no disability fare': CNIB rides free on Barrie, Orillia and Wasaga "
            "Beach, and a support person travels free on all seven systems. Support-person "
            "application: Section E of the OWLS ridership application."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ GRID CELL: accessible_parking_municipal — FOUR RULES, FOUR ROWS ══════════════
    # §4a of the verification: "The rule is genuinely different in every town that publishes one.
    # There is no county-wide answer and this cannot be one row." A caregiver told "an accessible
    # permit parks free in Simcoe" is WRONG in Orillia (marked spaces only), WRONG in Oro-Medonte
    # and Bradford West Gwillimbury (no exemption at all), and only PARTLY right in Barrie (time
    # limits still apply) and Collingwood (May-October season).
    P(
        program_id="prog_barrie_accessible_parking",
        name="Free Municipal Parking with an Accessible Parking Permit (City of Barrie)",
        short_name="Barrie accessible parking exemption",
        plain_language_summary=(
            "In Barrie a valid provincial accessible parking permit parks you free in ANY municipal "
            "paid space — not just the marked accessible ones. Two conditions survive: you still have "
            "to obey the posted time limit (most downtown on-street parking is two hours), and the "
            "waterfront spillover areas still need a separate waterfront permit."),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier", administering_body="City of Barrie",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "A credential gate — a provincially-issued Accessible Parking Permit, no municipal "
            "application. Verbatim 2026-08-20: 'Individuals displaying a valid provincially-issued "
            "accessible parking permit can park for free in all municipal paid parking locations (in "
            "any of the parking spots, not just the designated accessible parking spots), but are "
            "required to abide by any time limits that may apply to that location. A waterfront "
            "parking permit is required to park in waterfront spillover areas.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Exemption from payment only; no dollar value published.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.barrie.ca/services-payments/transportation-parking/parking",
        amount_url="",
        eligibility_url="https://www.barrie.ca/services-payments/transportation-parking/parking",
        apply_url="", contact_url="https://www.barrie.ca/services-payments/transportation-parking/parking",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE EXEMPTION IS FROM PAYMENT, NOT FROM TIME LIMITS — 'Most on-street downtown parking "
            "has a two-hour maximum time limit' — and waterfront spillover still needs its own "
            "permit. The provision sits in a collapsed FAQ block, not on any accessibility-titled "
            "page, so a caregiver looking under Accessibility will not find it. ServiceBarrie@barrie.ca "
            "· 705-726-4242. Barrie's rule is the WIDEST of the four published in the service area — "
            "do not generalise it to any other town."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_orillia_accessible_parking",
        name="Free Parking in Marked Accessible Spaces (City of Orillia)",
        short_name="Orillia accessible parking exemption",
        plain_language_summary=(
            "Orillia's exemption is narrower than Barrie's and the difference gets people ticketed: "
            "here a valid accessible permit parks free ONLY in a MARKED accessible space. Park in an "
            "ordinary paid space and you pay. Parking is enforced Monday to Saturday, 9:00 a.m. to "
            "5:30 p.m."),
        jurisdiction="local_on", serves_municipalities="Orillia",
        administering_tier="single_tier", administering_body="City of Orillia",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Credential gate. Verbatim 2026-08-20: 'Marked accessible spaces are free for vehicles "
            "displaying a valid accessible parking permit.' Scope: downtown on-street and municipal "
            "lots; 'Parking is enforced Monday to Saturday from 9:00 a.m. to 5:30 p.m.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Current posted rates on the same page: $3.00 / $1.75 on-street, $1.00-$1.25 in lots; "
            "Passport Parking is the live payment app."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.orillia.ca/en/roads-and-environment/parking/",
        amount_url="",
        eligibility_url="https://www.orillia.ca/en/roads-and-environment/parking/",
        apply_url="", contact_url="https://www.orillia.ca/en/roads-and-environment/parking/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ MUST STAY A SEPARATE ROW FROM BARRIE'S — the scopes genuinely differ and a family gets "
            "ticketed on the difference. Confirmed 2026-08-20 that Orillia's /parking/parking-permits/ "
            "page carries NO accessible provision, so a reader who lands there sees nothing. Also "
            "verified on the same page: 'Parking at Couchiching Beach Park, Centennial Park, and "
            "Veterans' Memorial Park is free for everyone with the exception of boat trailer "
            "parking.' 705-325-1311 · service@orillia.ca."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_collingwood_accessible_parking",
        name="Free Municipal Parking with an Accessible Parking Permit (Town of Collingwood)",
        short_name="Collingwood accessible parking exemption",
        plain_language_summary=(
            "A valid accessible permit parks free in all Collingwood municipal paid parking, "
            "including the paid waterfront lots. Time limits and posted restrictions still apply, and "
            "paid parking only runs in season — May to October."),
        jurisdiction="local_on", serves_municipalities="Collingwood",
        administering_tier="single_tier", administering_body="Town of Collingwood",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Credential gate. Verbatim 2026-08-20: 'Am I permitted to park for free if I have an "
            "Accessible Parking Permit? — Individuals displaying a valid Accessible Parking Permit "
            "are permitted to park for free in all municipal paid parking locations but are required "
            "to abide by any time limits or restrictions that may apply to that location.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Exemption from payment only.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.collingwood.ca/parking",
        amount_url="",
        eligibility_url="https://www.collingwood.ca/parking/waterfront-parking",
        apply_url="", contact_url="https://www.collingwood.ca/parking",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Wording is near-identical to Barrie's, but they are separate municipal rules and must "
            "stay separate rows. Seasonal scope verbatim: 'A resident/non-resident parking permit is "
            "valid for the current calendar year only (May to October) when paid parking is in "
            "effect.' Service Collingwood 705-445-1030 · service@collingwood.ca."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_innisfil_accessible_parking",
        name="Free Parking in Town Lots with an Accessible Parking Permit (Town of Innisfil)",
        short_name="Innisfil accessible parking exemption",
        plain_language_summary=(
            "Innisfil publishes its rule two ways and they are not identical in scope: town-wide, "
            "'parking is free in Town-owned lots with a valid accessible parking permit'; per-lot, "
            "'accessible parking spots are free if you have an Accessible Parking Permit'. Do not "
            "read it as free in any space — that is Barrie's rule, not Innisfil's. Parking in an "
            "accessible space without a permit costs $310."),
        jurisdiction="local_on", serves_municipalities="Innisfil",
        administering_tier="single_tier", administering_body="Town of Innisfil",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Credential gate. Town-wide sentence verbatim 2026-08-20: 'Parking is free in Town-owned "
            "lots with a valid accessible parking permit.' Repeated per lot as: 'Accessible parking "
            "spots are free if you have an Accessible Parking Permit' (found twice in the live body, "
            "under Innisfil Beach Park and under the Shore Acres / Guest Road block). ⚠ THE TWO ARE "
            "NOT IDENTICAL IN SCOPE — ship the town-wide sentence as the rule and the per-lot "
            "sentence alongside it."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "2026 fee-schedule figures on the page: Innisfil Beach Park 'Cars, boat trailers, and "
            "vehicles cost $10.60 per hour up to a maximum of $53.10'; Shore Acres / Guest Road "
            "'$6.20 per hour up to a maximum of $39.80'. Penalty for parking in an accessible space "
            "without a permit: $310."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.innisfil.ca/resident-services/transportation-parking/parking",
        amount_url="",
        eligibility_url="https://www.innisfil.ca/resident-services/transportation-parking/parking",
        apply_url="", contact_url="https://www.innisfil.ca/resident-services/transportation-parking/parking",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Named lots verified: Innisfil Beach Park, Guest Road Lot, Shore Acres (Neilly Road Lot). "
            "By-law Enforcement 705-436-3710 ext. 5 · inquiry@innisfil.ca."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ UNIQUE CATEGORY: emergency / vulnerable-person registries ══════════════
    # Layer 1 carried NO emergency or functional-needs registry for ANY of the six areas before
    # this batch. Three instruments in Simcoe, three different data holders, three different
    # jurisdictional gates — and one is a prerequisite for the other.
    P(
        program_id="prog_barrie_vulnerable_person_registry",
        name="Vulnerable Person Registry (Barrie Police Service)",
        short_name="Barrie Vulnerable Person Registry",
        plain_language_summary=(
            "You can register a family member with Barrie Police so that if they go missing or "
            "police meet them in a crisis, officers already know their photo, how to approach them, "
            "what they are drawn to, and who to call. It is free, no diagnosis or documentation is "
            "needed, and you can do it online. The catch is the renewal: it is entirely on you to "
            "re-register every year with a new photo, and only the ONLINE route sends you a "
            "reminder."),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="Barrie Police Service — Crime Prevention Unit",
        program_type="service_eligibility_gateway", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="true",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "NO DIAGNOSIS IS REQUIRED TO ENROL — the registration is descriptive, not diagnostic. "
            "Verbatim 2026-08-20: 'A Vulnerable Person is defined as a person who due to a medical, "
            "mental health or physical condition may exhibit patterns of behaviour that may pose a "
            "danger to that person', with named examples \"Alzheimer's Disease · Autism Spectrum "
            "Disorder · an Acquired Brain Injury · a Mental Health condition that causes a person to "
            "exhibit the behaviours above\". The form asks for name, date of birth, physical "
            "descriptors, contact information, 'Special needs, Methods of approach, Objects of "
            "attraction' and a JPEG photo. No documentation, no assessment, no fee. CATCHMENT IS "
            "POLICE-JURISDICTION-SCOPED and the source says so: 'To use the registry the vulnerable "
            "person must live in Barrie. If they do not live within Barrie, check with other "
            "surrounding police services to see if they have a similar registry.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free.",
        application_lifecycle="annual", renewal_interval_years="1",
        legislation_reference="",
        overview_url="https://www.barriepolice.ca/safety/vulnerable-person-registry/",
        amount_url="",
        eligibility_url="https://www.barriepolice.ca/safety/vulnerable-person-registry/",
        apply_url="https://www.barriepolice.ca/safety/vulnerable-person-registry/",
        contact_url="https://www.barriepolice.ca/safety/vulnerable-person-registry/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE OPERATIONAL FACTS A FAMILY LOSES, all verbatim: 'Please note that it is the "
            "responsibility of the caregiver or vulnerable person to update the registration annually "
            "(including a new photo) to keep the registration active'; 'The renewals are the sole "
            "responsibility of the parent/guardian. It is recommended that you renew the registration "
            "during the month of the registrant's birthday'; and the reason to choose one route over "
            "the other — 'Online registration is preferable as you will receive a yearly email "
            "reminder to update information.' REGISTER ONLINE, NOT ON PAPER: the paper route has no "
            "reminder. Cross-police sharing needs consent: 'The consent of the individual involved, "
            "or their parent/guardian, is required before any information is shared among police "
            "agencies.' Crime Prevention Unit, 110 Fairview Road, Barrie ON L4N 8X8 · 705-725-7025 · "
            "updates line 705-725-7025 ext. 2919. ⚑ THIS IS A PREREQUISITE, not just a service: "
            "enrolment here is a stated condition of Project Lifesaver in Barrie "
            "(prog_project_lifesaver_simcoe). Fetch note: barriepolice.ca 403s some fetchers but "
            "loads fine with a browser UA — a bot-block, not a dead page."),
        action_url="https://www.barriepolice.ca/safety/vulnerable-person-registry/",
        appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_project_lifesaver_simcoe",
        name="Project Lifesaver Simcoe (locating bracelet for a person at risk of wandering)",
        short_name="Project Lifesaver Simcoe",
        plain_language_summary=(
            "A radio-tracking bracelet for someone who may wander — dementia, autism, an acquired "
            "brain injury or a mental health condition — so police can find them fast. Registration "
            "is $500 for the transmitter, bracelet and batteries. Two things decide whether it suits "
            "your family: in Barrie you must already be on the Police Vulnerable Person Registry "
            "first, and this is not a set-and-forget device — a caregiver checks the battery daily "
            "and changes the battery and band every 60 days."),
        jurisdiction="local_on",
        serves_municipalities="Barrie|Innisfil|Bradford West Gwillimbury|Collingwood|Clearview",
        administering_tier="region",
        administering_body="Alzheimer Society of Simcoe County (registration) · Senior Helpers (device fitting) · the participating police service (response)",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="prog_barrie_vulnerable_person_registry",
        is_gateway="false", is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "NOT DEMENTIA-ONLY. Alzheimer Society of Simcoe County, verbatim 2026-08-20: "
            "'Individuals with conditions such as Alzheimer's Disease, Dementia, Autism Spectrum "
            "Disorder, acquired Brain Injuries, or Mental Health challenges', available 'to "
            "vulnerable residents of Simcoe County of all ages'. Barrie Police's own eligibility "
            "list, verbatim: 'Be living with a cognitive impairment such as Alzheimer's, dementia, "
            "autism, or another condition that may place them at risk of wandering · Reside with a "
            "caregiver or in the non-secure section of a facility · Be registered with the Barrie "
            "Police Vulnerable Persons Registry' · 'Reside in the city of Barrie'. CATCHMENT IS "
            "POLICE-JURISDICTION-SCOPED, NOT A MUNICIPALITY LIST: 'Currently, it is available through "
            "the Barrie Police, South Simcoe Police, and the Collingwood and Blue Mountains O.P.P.' "
            "Each detachment applies its own residency gate."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "$500 to enrol, covering the transmitter, bracelet and batteries — that figure is agreed "
            "by both live sources. ⚠ THE ONGOING COST IS CONTESTED BETWEEN TWO LIVE SOURCES AND IS "
            "DELIBERATELY OMITTED RATHER THAN HEDGED: the Alzheimer Society says '$500, with no "
            "additional fees at this time' plus a yearly mailed supply 'annually for as long as you "
            "registered'; Barrie Police says '$500 for one year. After the first year, batteries, "
            "bracelets and administration fees are $120 annually or $10 per month.' Ask before you "
            "commit — the question is on the phone ledger (ASSC 705-722-1066 ext. 234, cross-check "
            "Barrie Police 705-725-7025)."),
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://alzheimer.ca/simcoecounty/en/node/3783",
        amount_url="https://alzheimer.ca/simcoecounty/en/node/3783",
        eligibility_url="https://www.barriepolice.ca/safety/project-lifesaver/",
        apply_url="https://alzheimer.ca/simcoecounty/en/node/3783",
        contact_url="https://alzheimer.ca/simcoecounty/en/node/3783",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THREE BODIES, THREE ROLES — the row's title says so because getting it wrong costs "
            "time in an emergency. Alzheimer Society of Simcoe County, verbatim: 'ASSC handles the "
            "administrative registration process, including setting up the initial bracelet and "
            "assisting with questions or updates related to client profiles. However, if an "
            "individual enrolled in the PLS program goes missing, DO NOT CONTACT ASSC. Instead, "
            "immediately report the situation to police services.' Barrie Police names a different "
            "body for the device itself: 'Senior Helpers, a Barrie business that specializes in the "
            "needs of seniors, will meet with potential participants and their caregivers to provide "
            "the bracelets and transmitters. Call 1-249-888-0249 to book an appointment.' ASSC is "
            "listed by the police among bodies that 'supported by', alongside Autism Ontario. "
            "⚠ CAREGIVER BURDEN, verbatim: 'Batteries and bracelets are changed every 60 days by "
            "client's caregiver' and 'Caregivers are responsible for daily battery checks.' ASSC, 20 "
            "Anne Street South, Unit 3, Barrie ON L4N 2C6 · 705-722-1066 ext. 234 · toll-free "
            "1-800-265-5391 · Mon-Fri 8:30-4:30, closed 12-1. NOTE ON A FORM, grain named so it is "
            "not over-read: an embedded form on the ASSC page returns 'Sorry… This form is closed to "
            "new submissions' — the PAGE does not say the programme is closed, and it must not be "
            "reported as closed. projectlifesaversimcoe.ca 301s to a JavaScript single-page app that "
            "renders no text to a fetcher: the domain is alive but unusable as a citation."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_tay_functional_needs_registry",
        name="Accessibility and Functional Needs Registry (Township of Tay)",
        short_name="Tay Functional Needs Registry",
        plain_language_summary=(
            "A free, voluntary and confidential list held by Tay Township's Fire Department, so that "
            "if there is an emergency at your address, police, fire and paramedics already know "
            "someone there has a disability that would make evacuation hard — and know about things "
            "like home oxygen or a lock box. There is no age limit and no diagnosis needed, despite "
            "it living under the Township's Seniors pages."),
        jurisdiction="local_on", serves_municipalities="Tay",
        administering_tier="single_tier",
        administering_body="Township of Tay — Fire and Emergency Services",
        program_type="service_eligibility_gateway", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="true",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Do you or a loved one have medical, access, or functional needs "
            "that would place you at higher risk during an emergency event? … If you are on oxygen, "
            "have a physical disability that would make it difficult to evacuate or have other "
            "medical needs, you are strongly encouraged to fill out the Tay Township Accessibility "
            "and Functional Needs Registry as part of your Emergency Preparedness Plan.' NOT "
            "age-gated, despite living under a /living-here/seniors/ path. Free."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.tay.ca/en/living-here/seniors.aspx",
        amount_url="",
        eligibility_url="https://www.tay.ca/en/living-here/seniors.aspx",
        apply_url="https://forms.tay.ca/Fire-Department/FNR-Form",
        contact_url="https://www.tay.ca/en/living-here/seniors.aspx",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "WHO HOLDS THE DATA, answered rather than assumed — the submission text on the form "
            "itself, verbatim: 'By submitting this completed form, I am requesting this information "
            "be entered into the database for the Tay Township Functional Needs Registry. The "
            "information in this registry will be used to alert public safety responders (police, "
            "fire and EMS) that an individual residing at this address has a disability that may "
            "hinder evacuation or transport. This will also notify them of premise information such "
            "as lock boxes, hidden keys etc. This information is confidential and will only be used "
            "in the event of an emergency.' The Township holds it, through its Fire Department, and "
            "discloses it to police, fire and EMS. Paper copies at the Municipal Office, 450 Park "
            "Street, Victoria Harbour. Contact: Jenny, jduffy@tay.ca, 705-534-7248 x262; programme "
            "owner Shawn Aymer (GM Protective & Development Services / Fire Chief / CEMC), "
            "705-534-7248 x253, saymer@tay.ca. ⚠ CURRENCY, corrected: the launch news release is "
            "dated June 19, 2023 — provenance, not currency. What carries currency is stronger than "
            "a release: the submit form at forms.tay.ca/Fire-Department/FNR-Form returns 200 with a "
            "live field set today (including 'Home Oxygen System'), and the description sits on the "
            "current /living-here/seniors/ page. A live form endpoint is an operating service. "
            "CATEGORY NOTE: this and the two Barrie instruments are the first emergency / "
            "functional-needs registries in Layer 1 for any area — worth flagging to the census skill "
            "as a possibly missing CATEGORY, not just missing rows. No equivalent was found for the "
            "other sixteen municipalities in the service area, and they were not swept for one."),
        action_url="https://forms.tay.ca/Fire-Department/FNR-Form",
        appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ THE TINY TOWNSHIP LIBRARY CHOICE — the decision instrument ══════════════
    # Tiny runs no library and reimburses ONE membership per household at one of four systems.
    # The four are not equivalent for a disabled child, and NOTHING — not the Township's page, not
    # any of the four libraries' pages — publishes the comparison. Every page is accurate and the
    # family still cannot see the answer. This row is the comparison.
    P(
        program_id="prog_tiny_library_membership",
        name="Reimbursed Library Membership (Township of Tiny)",
        short_name="Tiny library membership reimbursement",
        plain_language_summary=(
            "Tiny Township has no library of its own, so it pays for ONE membership per household at "
            "Midland, Springwater, Penetanguishene or Wasaga Beach. You are asked to choose once — "
            "and for a child with a disability the four are not remotely equivalent. Midland is the "
            "richest by a distance: sensory bags at the desk, home delivery, reader pens, cognitive "
            "care kits and accessible-format borrowing. Wasaga Beach has home delivery, accessible "
            "formats and a decodable collection for dyslexia. Penetanguishene publishes accessible "
            "formats only. Springwater publishes nothing. Nothing on the Township's page tells you "
            "this, and no library's page mentions the others."),
        jurisdiction="local_on", serves_municipalities="Tiny",
        administering_tier="single_tier", administering_body="Township of Tiny",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "No disability gate — it is a residency benefit, open to every Tiny household. The "
            "disability relevance is entirely in WHICH library you pick, because the services behind "
            "the four cards differ sharply."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "The Township pays the non-resident membership fee. For scale, Midland Public Library's "
            "published non-resident rates are $200/yr household, $150/yr individual, $35 for one "
            "month — so the reimbursement is worth roughly $150-$200 a year, and choosing badly costs "
            "the family a year of the wrong services rather than money."),
        application_lifecycle="annual", renewal_interval_years="1",
        legislation_reference="",
        overview_url="https://midlandlibrary.com/memberships-general-services/",
        amount_url="",
        eligibility_url="https://midlandlibrary.com/memberships-general-services/",
        apply_url="", contact_url="https://www.tiny.ca/",
        last_verified_date=VERIFIED, confidence="medium",
        notes=(
            "⚑ THE COMPARISON THIS ROW EXISTS TO MAKE — four options, one choice, and the comparison "
            "exists nowhere in the world. MIDLAND (strongest, and by a wide margin — see "
            "loc_midland_library): KultureCity sensory-inclusive certification with sensory bags at "
            "either service desk and a downloadable Social Story · Books on Wheels home delivery · "
            "C-Pen reader pens and reading bars · nine themed Cognitive Care Kits · DAISY players · "
            "CELA. Tiny's own arrangement is stated on Midland's live membership page, verbatim: "
            "'Tiny Township has made arrangements with MPL for the payment of non-resident membership "
            "fees.' (The previously-published 'For 2024' qualifier has been REMOVED from that "
            "sentence as of 2026-08-20 — it now reads as a standing arrangement.) WASAGA BEACH "
            "(second — see loc_wasaga_beach_library): Books on Wheels home delivery · CELA · a "
            "decodable collection for dyslexia. PENETANGUISHENE: accessible formats only. "
            "SPRINGWATER: no disability service published at all — and that absence was established "
            "by ENUMERATING ALL 41 PAGES of the library's site, not by failing to find one. "
            "⚠ CONFIDENCE IS MEDIUM AND HERE IS EXACTLY WHY, so a later session knows what to "
            "re-check rather than re-doing the lot: the Midland and Wasaga Beach inventories were "
            "verified verbatim in the live page bodies on 2026-08-20 and are HIGH; the "
            "Penetanguishene and Springwater legs come from the sweep's own 15-system enumeration "
            "rather than from a page loaded on 2026-08-20, and the Township's four-option "
            "reimbursement rule itself is carried from the sweep. RE-VERIFY THE TOWNSHIP'S OWN PAGE "
            "AND THE TWO WEAKER LEGS BEFORE ANY ANSWER TREATS THIS AS SETTLED. ⚠ AND A SEPARATE OPEN "
            "QUESTION THAT BEARS DIRECTLY ON THIS CHOICE, deliberately left open: whether Midland's "
            "or Wasaga Beach's HOME-DELIVERY service actually reaches Tiny Township addresses is NOT "
            "published by either library. A membership rule is not a delivery rule. It is the top "
            "item on the phone ledger, and no answer should promise home delivery into Tiny until it "
            "returns. NEIGHBOURING ARRANGEMENTS for contrast, both confirmed: Oro-Medonte residents "
            "get FREE membership at Barrie, Orillia AND Midland — three cards, no choice required; "
            "Adjala-Tosorontio contracts into New Tecumseth Public Library's three branches."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="",
        program_mechanics=(
            "Choose one of the four systems and join it; the Township pays the non-resident "
            "membership fee. Midland renews annually for non-residents (every two years for Midland "
            "residents). Before choosing, ask the library whether its home-delivery service reaches "
            "your address in Tiny — neither Midland nor Wasaga Beach publishes its delivery area."),
    ),
]


NEW_RESOURCES = [
    {
        "resource_id": "loc_midland_library",
        "name": "Midland Public Library",
        "short_name": "Midland Public Library",
        "plain_language_summary": (
            "The richest library in the Simcoe service area for a family with a disabled child: "
            "KultureCity sensory bags handed out at either service desk, a Social Story you can read "
            "before you visit, home delivery, reader pens, nine cognitive care kits and "
            "accessible-format borrowing through CELA. Free to Midland residents, to people living "
            "on Christian Island and in Oro-Medonte, and paid for by the Township for Tiny "
            "residents."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Midland|Tiny|Tay|Penetanguishene|Oro-Medonte",
        "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Town of Midland",
        "address": "320 King Street, Midland, ON",
        "phone": "705-526-4216",
        "overview_url": "https://midlandlibrary.com/",
        "intake_url": "https://midlandlibrary.com/memberships-general-services/",
        "contact_url": "https://midlandlibrary.com/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ KULTURECITY SENSORY-INCLUSIVE CERTIFICATION — a VENUE certification, not a borrowable "
            "kit, and nothing of this class exists anywhere else in Layer 1. Verbatim 2026-08-20: "
            "\"We've partnered with KultureCity to help assist and accommodate patrons with sensory "
            "needs. Sensory bags from KultureCity, equipped with noise cancelling headphones "
            "(provided by Puro Sound Labs), fidget tools, verbal cue cards, and weighted lap pads, "
            "will be available at either service desk to patrons at MPL who may feel overwhelmed by "
            "the environment. MPL staff will be trained annually.\" And the part a family can use "
            "BEFORE they arrive: 'Prior to visiting the library, families can download the free "
            "KultureCity App where they can view what sensory features are available and where they "
            "can access them. Also on the App is our Social Story, which will provide a preview of "
            "what to expect while visiting MPL.' Funder named: Huronia Community Foundation. No fee "
            "is published for any of it and there is no application — ask at either service desk. "
            "OTHER DISABILITY SERVICES, all verified verbatim: Books on Wheels home delivery · C-Pen "
            "reader pens and reading bars · nine themed Cognitive Care Kits (funded by the Government "
            "of Ontario), described as being for people with dementia 'or other cognitive "
            "disabilities' · DAISY players · CELA registration for accessible formats. MEMBERSHIP "
            "RULES, which are the reason this row matters to a Tiny family: free to 'all residents of "
            "Midland… those living on Christian Island or in Oro-Medonte' (Christian Island is "
            "Beausoleil First Nation); reciprocal with Barrie, Orillia, Penetanguishene and Tay; "
            "'Students living in other communities but going to high school in Midland are also "
            "eligible for free MPL membership'; and 'Tiny Township has made arrangements with MPL for "
            "the payment of non-resident membership fees' (the previously-published 'For 2024' "
            "qualifier has been removed). Non-resident fees $200/yr household, $150/yr individual, "
            "$35 for one month; renewal every 2 years for Midland residents and ANNUALLY for everyone "
            "else; replacement card $3. ⚠ HOME-DELIVERY REACH INTO TINY IS NOT PUBLISHED — a "
            "membership rule is not a delivery rule, and this is the top item on the phone ledger. Do "
            "not promise delivery into Tiny or Oro-Medonte. FETCH NOTE: midlandlibrary.com 403s curl "
            "and wp-json behind a Cloudflare interstitial, and r.jina.ai returns a FAKE 200 carrying "
            "that interstitial — it loads normally in a real browser with no CAPTCHA. Blocked, not "
            "dead. /membership/ 301s to /memberships-general-services/."),
    },
    {
        "resource_id": "loc_wasaga_beach_library",
        "name": "Wasaga Beach Public Library",
        "short_name": "Wasaga Beach Public Library",
        "plain_language_summary": (
            "Home delivery through Books on Wheels, accessible-format borrowing through CELA, and a "
            "decodable collection for readers with dyslexia. Tiny Township residents can join on a "
            "non-resident membership the Township reimburses. 705-429-5481."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Wasaga Beach|Tiny",
        "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Town of Wasaga Beach",
        "address": "544 River Road West, Wasaga Beach, ON",
        "phone": "705-429-5481",
        "overview_url": "https://wasagabeachpubliclibrary.ca/",
        "intake_url": "https://wasagabeachpubliclibrary.ca/accessibility/",
        "contact_url": "https://wasagabeachpubliclibrary.ca/contact-us/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Three disability services, all verified verbatim 2026-08-20: Books on Wheels home "
            "delivery · CELA registration for accessible formats · a decodable collection for "
            "dyslexia. Also serves Tiny Township residents through a township-reimbursed "
            "non-resident membership, which makes it one of the four options in "
            "prog_tiny_library_membership — the SECOND-strongest of the four, behind Midland. "
            "Contact gap closed from the site's own Contact Us page: 544 River Road West · "
            "705-429-5481 · info.wbpl@wasagabeach.com. ⚠ HOME-DELIVERY REACH INTO TINY IS NOT "
            "PUBLISHED — same caveat as Midland; a membership rule is not a delivery rule, and it is "
            "on the phone ledger. NOTE for anyone comparing: CELA is a registration route at eight of "
            "the nine library systems swept in this area; COLLINGWOOD is the ONLY system anywhere in "
            "the area offering NNELS as well. The clearest eligibility explainer for a caregiver "
            "deciding whether a family member qualifies for accessible formats is Innisfil "
            "ideaLAB's, and it carries the boundary that prevents a wrong recommendation: 'A print "
            "disability, as defined in the Canadian Copyright Act, does not include reading "
            "difficulties that result from low literacy levels.' Orillia's is the only source that "
            "settles the age question — 'Eligible patrons of all ages will find a broad range of "
            "choices.'"),
    },
    {
        "resource_id": "loc_smdhu",
        "name": "Simcoe Muskoka District Health Unit (SMDHU)",
        "short_name": "SMDHU",
        "plain_language_summary": (
            "The public health unit for Simcoe County and Muskoka — eight offices, and the body "
            "behind two things families need: free home visiting for pregnancy and the pre-school "
            "years, and dental clinics that treat adults on ODSP. One number reaches all of it: "
            "Health Connection, 1-877-721-7520, with interpretation in over 200 languages."),
        "resource_type": "program_administrator",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "Simcoe Muskoka (Board of Health under the Health Protection and Promotion Act)",
        "administers_programs": "prog_smdhu_hbhc|prog_smdhu_dental_clinics|prog_healthy_smiles",
        "parent_org": "",
        "address": "15 Sperling Drive, Barrie, ON L4M 6K9",
        "phone": "705-721-7520",
        "overview_url": "https://www.simcoemuskokahealth.org/HealthUnit/About/Profile",
        "intake_url": "https://www.simcoemuskokahealth.org/HealthUnit/About/Contact.aspx",
        "contact_url": "https://www.simcoemuskokahealth.org/HealthUnit/About/Contact/Locations-and-Hours",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "AN ENTIRE TIER THAT LAYER 1 CARRIED FOR NO AREA: there was no public-health-unit row "
            "anywhere before this one. SMDHU is the enrolment point for the carried provincial "
            "prog_healthy_smiles (which had no Simcoe agent), the delivery agent for Healthy Babies "
            "Healthy Children, and the local place that treats an ODSP adult's teeth. Still "
            "independent under its own name, verified 2026-08-20: own Board of Health, a 'Board "
            "Orientation Manual 2026', an open tender RFP26-07, a 2026-2029 strategic plan. Ontario's "
            "voluntary health-unit merger programme has been running since 2023 and a Simcoe/York + "
            "Muskoka split has been floated publicly — no evidence any of it has happened; SET A "
            "RE-VERIFY TRIGGER. EIGHT OFFICES, verbatim: 'The Simcoe Muskoka District Health Unit has "
            "eight office locations across Simcoe County and the District of Muskoka.' Barrie main 15 "
            "Sperling Dr (705-721-7520) · Barrie Clinic 403-80 Bradford St, appointment only · "
            "Collingwood 280 Pretty River Pkwy (705-445-0804) · Cookstown 2-25 King St S "
            "(705-458-1103) · Midland A-925 Hugel Ave (705-526-9324) · Orillia 120-169 Front St S "
            "(705-325-9565) · Gravenhurst 2-5 Pineridge Gate (705-684-9090) · Huntsville 34 Chaffey "
            "St (705-789-8813). Six are in Simcoe County, two in Muskoka. ⚠ GEOGRAPHIC HOLE: there is "
            "no Alliston/New Tecumseth office — south Simcoe is served from Cookstown. Health "
            "Connection 705-721-7520 / 1-877-721-7520, Mon-Fri 8:30-4:30, 'Interpretation is "
            "available in over 200 languages'; after-hours public health emergencies 1-888-225-7851. "
            "⚠ DEAD LINK INSIDE THEIR OWN FOOTER: /Home/About/Contact/OfficeLocations returns a 200 "
            "that serves the homepage rather than the locations page. Do not use it."),
    },
    {
        "resource_id": "loc_ils_simcoe",
        "name": "Independent Living Services Simcoe County (ILS)",
        "short_name": "ILS Simcoe",
        "plain_language_summary": (
            "A CARF-accredited agency supporting the independence of adults with permanent physical "
            "disabilities across Simcoe County — personal support at home, work or school, and "
            "homemaking in Barrie and area. Seven locations including Barrie, Collingwood, Midland "
            "and Orillia. Phone 705-737-3263, TTY 705-737-3242."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "",
        "administers_programs": "prog_ils_simcoe_homemaking|prog_ils_simcoe_personal_support",
        "parent_org": "",
        "address": "15 Cedar Pointe Drive, Unit 10, Barrie, ON",
        "phone": "705-737-3263",
        "overview_url": "https://ilssimcoe.ca/",
        "intake_url": "https://ilssimcoe.ca/programs/",
        "contact_url": "https://ilssimcoe.ca/contact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Own eligibility framing, verbatim 2026-08-20: 'We are here to support the independence "
            "of adults with permanent physical disabilities and seniors…'. CARF-accredited; publishes "
            "a Service Accountability Agreement, a Strategic Plan 2024-2027 and annual reports. "
            "SEVEN LOCATIONS from its own contact page: Central Office 15 Cedar Pointe Dr Unit 10 "
            "Barrie · 20 Bell Farm Rd Unit 10 Barrie · 64 Cedar Pointe Dr Units 1412 and 1413 Barrie "
            "· 199 Campbell St Collingwood · 727 William St Unit 7 Midland · 125 Fittons Rd Orillia. "
            "Tel 705-737-3263 · TTY 705-737-3242 (new — not previously carried) · fax 705-737-1874 · "
            "toll-free 1-800-465-1133. ⚠ The intake number 705-817-8300 that the 211 records route "
            "through is published NOWHERE on ilssimcoe.ca (method: full-text search of /programs/, "
            "/contact/, /homemaking-services/ and /personal-support-services/, 2026-08-20). Carry "
            "705-737-3263 as the verified number and treat 705-817-8300 as directory-sourced. "
            "wp-json modified stamps: Team & Board 2026-08-12. Canonical programs path is "
            "https://ilssimcoe.ca/programs/ — the www form 301s and drops to http."),
    },
    {
        "resource_id": "loc_deaf_access",
        "name": "Deaf Access Simcoe Muskoka",
        "short_name": "Deaf Access",
        "plain_language_summary": (
            "The Deaf-serving agency for Simcoe and Muskoka: counselling and community support, "
            "employment services with a route to device funding, and ASL-English interpreting "
            "including an emergency stream. It will also take on people who have hearing loss AND a "
            "developmental or behavioural disability — a combination most services will not. Phone "
            "(705) 728-3577, TTY (705) 728-3599."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "Simcoe County and Muskoka",
        "administers_programs": "prog_deaf_access_employment|prog_deaf_access_interpreting",
        "parent_org": "",
        "address": "",
        "phone": "705-728-3577",
        "overview_url": "https://www.deafaccess.ca/",
        "intake_url": "https://www.deafaccess.ca/community-support-services/",
        "contact_url": "https://www.deafaccess.ca/contact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CLOSES A STANDING CROSS-AREA GAP: no Deaf-serving organisation was carried for ANY of "
            "the six areas. Charitable No. 11896 5771 RR0001. Community Support Services, verbatim "
            "2026-08-20: 'Our Community Support Services counsellors support teens and adults living "
            "with hearing loss, and their families in Simcoe County and Muskoka.' (A 211 record says "
            "'all ages'; the agency's own page says teens and adults — the agency's wording is "
            "carried.) Who it serves, verbatim: 'those who are culturally Deaf, deaf or hard of "
            "hearing, those experiencing sudden or progressive loss of hearing or speech, individuals "
            "with adaptive communication needs, and their families.' THE DUAL-DISABILITY CLAUSE is "
            "the reason this row matters, verbatim: 'Specialized services can be made available to "
            "meet the needs of individuals with hearing loss and additional considerations "
            "(developmental, behavioural, adaptive communication), including support to their "
            "families and/or caregivers.' ⚠ STREET ADDRESS DELIBERATELY OMITTED — the conflict is "
            "live and unresolved as of 2026-08-20: on every page, in the same footer block, the "
            "ENGLISH column reads '11 Victoria Street, Suite 214, Barrie, Ontario L4N 6T3' and the "
            "FRENCH column reads '20 Anne St. South, Unit 9, Barrie, Ontario L4N 2C6', with IDENTICAL "
            "phone, TTY and fax. The /contact/ page carries only the same two footers. Tell a family "
            "to confirm where to go before they travel. Phones agree across both columns and with "
            "211: T (705) 728-3577 · TTY (705) 728-3599 · toll-free 1-844-728-3511 · F (705) 728-7613 "
            "· info@deafaccess.ca. Currency: homepage news item by Sari Russell, 31 March 2026; "
            "sitemap lastmod 2026-03-31; a 'Community Picnic - Saturday, June 6, 2026' item."),
    },
    {
        "resource_id": "loc_bisms",
        "name": "Brain Injury Services Muskoka Simcoe (BIS)",
        "short_name": "Brain Injury Services Muskoka Simcoe",
        "plain_language_summary": (
            "Free services across Simcoe County and Muskoka for someone with a diagnosed acquired "
            "brain injury, aged 16 to 65, with a valid Ontario health card. You can refer yourself — "
            "you do not need a doctor to start it. They do not assess or treat concussion; that goes "
            "through your own physician. Phone 705-734-2178 or 1-877-320-1950."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "Simcoe County and the District of Muskoka",
        "administers_programs": "",
        "parent_org": "",
        "address": "",
        "phone": "705-734-2178",
        "overview_url": "https://braininjuryservices.ca/",
        "intake_url": "https://braininjuryservices.ca/apply-for-services/",
        "contact_url": "https://braininjuryservices.ca/contact-us/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "FILLS A CATEGORY CARRIED FOR ZERO OF THE SIX AREAS. Catchment verbatim 2026-08-20: "
            "'Services are available in Simcoe County and the District of Muskoka.' ELIGIBILITY "
            "verbatim: 'Between 16 and 65 years of age (persons 65 years and older are evaluated for "
            "services on an individual basis) · Valid Ontario Health Card · Have a diagnosed acquired "
            "brain injury.' The health-card requirement is a hard gate and was not previously "
            "recorded anywhere. SELF-REFERRAL CONFIRMED, verbatim: 'Referrals can be initialed [sic] "
            "by the applicant, health care providers, community members and family members/caregivers "
            "with the applicants consent.' EXCLUSION worth carrying: 'We do not have clinical "
            "services to assess, diagnose or treat concussion. Individuals experiencing persistent "
            "symptoms should be referred by their treating [physician]…' Cost/funder, verbatim: "
            "'funded through Ontario Health Central Region and provides services to individuals with "
            "a valid OHIP card' — free. ⚠ STREET ADDRESS OMITTED: the conflict is live on two pages "
            "of the same site as of 2026-08-20 — /contact-us/ says 'Main Office 121 Wellington Street "
            "West' and /faq/ says 'BIS Main Office in Barrie: 21 Essa Rd. Barrie, ON L4N 3K4'. Ship "
            "705-734-2178 · 1-877-320-1950 · fax 705-734-1598 · bis@braininjuryservices.ca, and the "
            "NSM ABI System Navigator at 705-734-2178 ext 228. ⚠ CONFIDENCE MEDIUM ON CURRENCY, not "
            "on facts: the site footer reads © 2024 and nothing on it is dated 2025 or 2026. "
            "Re-verify at refresh. THE SINGLE-DOOR ROUTE, verbatim: 'The NSM ABI Collaborative is a "
            "partnership between Ontario Health at Home, York Simcoe Brain Injury Services (YSBIS) — "
            "a partnership of Mackenzie Health and March of Dimes Canada — Brain Injury Services "
            "Muskoka Simcoe (BIS) and March of Dimes Canada (MODC).' ⚠ THE OTHER BARRIE ABI DOOR, "
            "York-Simcoe Brain Injury Services (570 Bryne Dr Unit H, Barrie, 705-728-9143 / "
            "1-877-557-6955, English and French), serves York Region, Simcoe County AND Muskoka — the "
            "'Area Served: Barrie' in the directory is the office, not the catchment — and its "
            "referral route is SPLIT: York and South Simcoe use Mackenzie Health's form; North Simcoe "
            "Muskoka uses the NSM ABI Collaborative's. BOTH Barrie ABI doors have a 16+ floor: a "
            "family with an injured CHILD must be told so rather than discovering it."),
    },
    {
        "resource_id": "loc_cope_service_dogs",
        "name": "COPE Service Dogs (Barrie)",
        "short_name": "COPE Service Dogs",
        "plain_language_summary": (
            "A registered charity in Barrie that places MOBILITY service dogs with people who use a "
            "wheelchair or have limited mobility, within a three-hour drive. It does not place guide, "
            "hearing, seizure-alert, diabetic-alert, autism or psychiatric service dogs. Budget "
            "before you hope: $3,500 in non-refundable fees plus your own travel and accommodation "
            "for a mandatory two-week training camp."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "Within a three-hour drive of Barrie (placements prioritised in Simcoe County)",
        "administers_programs": "",
        "parent_org": "",
        "address": "PO Box 20035, Barrie, ON L4M 6E9",
        "phone": "705-734-2673",
        "overview_url": "https://www.copedogs.org/",
        "intake_url": "https://www.copedogs.org/programs/apply-for-a-dog/",
        "contact_url": "https://www.copedogs.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Catchment verbatim 2026-08-20: 'Geographic Eligibility: COPE serves applicants within a "
            "three-hour drive of our Barrie, Ontario office, and within Canada. We prioritize "
            "placements in Simcoe County and our operating areas.' WHAT THEY PROVIDE: 'Mobility "
            "Service dogs for people with physical disabilities · Facility dogs for teachers, "
            "counsellors, health & social care workers · Dogs trained to open doors, turn on lights, "
            "retrieve items, assist with dressing and more · Approximately 90 trained commands before "
            "placement · Ongoing support and a formal Partner Agreement.' ⚠ THE EXCLUSION LIST IS THE "
            "MORE USEFUL HALF — it tells everyone else to look elsewhere. Verbatim, 'What we do not "
            "provide': 'Guide dogs for people who are blind or visually impaired · Hearing dogs for "
            "people who are deaf or hard of hearing · Seizure alert or response dogs · Diabetic alert "
            "dogs · Autism assistance dogs · Psychiatric service dogs (PTSD, depression, anxiety, "
            "etc.)'. Also: 'Ideal for people who: Use a wheelchair or have limited mobility • Live "
            "within 3 hours of Barrie, Ontario • Can commit to a two-week team training camp • ARE "
            "APPLYING PERSONALLY, NOT THROUGH A FAMILY MEMBER.' ⚠ COST, published in full and "
            "load-bearing — the fact most likely to decide whether a family can use this at all: "
            "'Application fee $100 — Non-refundable. Due with the completed application form. "
            "Interview fee $100 + mileage — Non-refundable. Due with the completed pre-interview "
            "form. Team Training deposit $800 — Non-refundable. Due prior to attending Team Training. "
            "Team Training balance $2,500 — Non-refundable. Due during Team Training.' Plus "
            "'Applicants are responsible for their own travel and accommodation.' That is $3,500 plus "
            "mileage plus two weeks away, every dollar non-refundable. WAITLIST, verbatim: 'Please be "
            "aware that wait lists can be significant, and we occasionally close our waiting list due "
            "to high application volumes.' Training camp is 'held in mid September'. "
            "705-734-COPE (705-734-2673) · info@copedogs.org · page stamp 2026-07-18; applications "
            "were open when verified."),
    },
    {
        "resource_id": "loc_borden_mfrc",
        "name": "Borden Family Resource Centre (CFB Borden Military Family Resource Centre)",
        "short_name": "Borden MFRC",
        "plain_language_summary": (
            "The military family resource centre at CFB Borden, in Essa. If a serving member's family "
            "posted to Borden includes someone with a disability, this is the body built for exactly "
            "that situation — information, support and referrals through its Special Needs & "
            "Inclusion Support function. 705-424-1200 ext. 3994, weekdays 8:00 to 4:30."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Essa|Barrie|Springwater|New Tecumseth|Innisfil|Clearview|Adjala-Tosorontio",
        "service_system_region": "CFB Borden military community",
        "administers_programs": "",
        "parent_org": "Canadian Forces Morale and Welfare Services (CFMWS)",
        "address": "56 Gibraltar Road, Bldgs. E-123, PO Box 1000 Station Main, CFB Borden, ON L0M 1C0",
        "phone": "705-424-1200",
        "overview_url": "https://cfmws.ca/borden/borden-family-resource-centre",
        "intake_url": "https://cfmws.ca/borden/borden-family-resource-centre",
        "contact_url": "https://cfmws.ca/borden/borden-family-resource-centre",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "OPENS THE MILITARY-FAMILY AXIS, structurally invisible to every prior area because none "
            "had a base. THE DISABILITY HOOK IS ON THE CENTRE'S OWN PAGE, verbatim 2026-08-20: "
            "'Special Needs & Inclusion Support — Recognizing that the challenges of the military "
            "lifestyle can be amplified for families with individuals with special needs, the Centre "
            "offers information, support and referrals to assist families.' ⚠ ELIGIBILITY IS NOT ON "
            "THE CENTRE'S OWN PAGE (method 2026-08-20: full-text search returned 'immediate famil' → "
            "0 hits and 'eligible' → 0 hits; the page's own framing is 'military connected "
            "families'). It comes from the nsmhealthline directory record, last completely updated "
            "2026-05-15, verbatim: 'Canadian Armed Forces members and their immediate families * DND "
            "civilian employees and their immediate families * others who provide direct support to "
            "the CAF and other consumers on a space availability basis.' ⚠ VETERANS ARE NOT NAMED "
            "ANYWHERE IN THE PUBLISHED ELIGIBILITY, and the third clause is discretionary, not a "
            "right. Do NOT tell a veteran's family they are covered — tell them to ask. Reservists "
            "are CAF members and so arguably sit inside the first clause. Contact: 705-424-1200 ext. "
            "3994, Monday to Friday 8:00 am to 4:30 pm, bordenfamilyresourcecentre@gmail.com. Named "
            "functions: Hilary Doner, Information Services Facilitator, 705-424-1200 x 270-3994; "
            "Family Navigators Maude Jean Workman and Darby Briggs, ext. 270-1304 / 270-2046. "
            "⚠ GRAIN: nsmhealthline's 'Area Served: Simcoe' enumerates North Simcoe Muskoka — CFB "
            "Borden sits in Essa, on the NSM side — and should not be read as the whole county. The "
            "MFRC's own page publishes no geographic catchment. OPEN DEPTH QUESTION on the phone "
            "ledger: a posted family's provincial waitlist positions do not transfer between "
            "provinces, which is the whole reason this body matters to us — does the Centre hold that "
            "knowledge or refer it out?"),
    },
    {
        "resource_id": "loc_matthews_house",
        "name": "Matthews House Hospice (Alliston)",
        "short_name": "Matthews House",
        "plain_language_summary": (
            "A South Simcoe hospice in Alliston that also runs a weekday Memory Care & Dementia Day "
            "Program — $30 a day, with a PSW for toileting and an RPN for medications on site. Ask "
            "for a Hospice Care Coordinator. (705) 435-7218."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "New Tecumseth|Adjala-Tosorontio|Essa|Bradford West Gwillimbury|Innisfil",
        "service_system_region": "South Simcoe County",
        "administers_programs": "prog_matthews_house_memory_care",
        "parent_org": "",
        "address": "131 Wellington Street East, Alliston, ON L9R 1G7",
        "phone": "705-435-7218",
        "overview_url": "https://www.matthews.house/",
        "intake_url": "https://www.matthews.house/memory-care-dementia-day-program",
        "contact_url": "https://www.matthews.house/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "This organisation enters Layer 1 through its DAY-PROGRAM door, not its hospice door "
            "(ADJ-13: illness alone is not a disability hook; the day programme names a "
            "disability-shaped population and states a functional-impairment requirement). Owner-"
            "approved 2026-08-20. Organisation-level catchment, from the site's own fundraising "
            "statement: 'must fundraise over $2 million to continue to serve South Simcoe County' — "
            "the day-programme page itself publishes NO catchment. ⚠ URL: matthewshospice.ca is "
            "NXDOMAIN as of 2026-08-20 (dig status NXDOMAIN, zero answers on A/ANY/NS; curl exit 000 "
            "on http and https, www included). It is NOT a 301 — the domain no longer resolves; store "
            "www.matthews.house only. fax (705) 435-2755 · communications@matthews.house. A 'Health "
            "care Provider Referral Form' is published site-wide. ⚠ THE FOUR OTHER SIMCOE HOSPICES "
            "ARE NOT IN LAYER 1 and this row does not imply they are; Hospice Huronia (705-549-1034) "
            "remains a PHONE item — its admission criteria have never been read, and the question is "
            "whether admission names disability, medical fragility or a disability-shaped population "
            "rather than prognosis alone."),
    },
    {
        "resource_id": "loc_chigamik",
        "name": "Centre de santé communautaire CHIGAMIK Community Health Centre (Midland)",
        "short_name": "Chigamik CHC",
        "plain_language_summary": (
            "A community health centre in Midland, formally designated by the Province to deliver in "
            "French. Primary care is for Midland, Penetanguishene, Tiny and Tay — but if you need or "
            "prefer service in French, or you are First Nations, Métis, Inuit or urban Indigenous, "
            "the catchment widens to all of Simcoe Muskoka. Its community programmes are open to "
            "anyone, registered client or not. 705-527-4154."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Midland|Penetanguishene|Tiny|Tay|Severn|Springwater|Oro-Medonte|Wasaga Beach|Collingwood|Clearview|Ramara|Barrie|Orillia",
        "service_system_region": "Primary care: Midland, Penetanguishene, Tiny, Tay. French-language and Indigenous services: the wider Simcoe Muskoka region.",
        "administers_programs": "prog_chigamik_fls_navigation",
        "parent_org": "",
        "address": "287, promenade Bayshore, Midland, ON L4R 0H1",
        "phone": "705-527-4154",
        "overview_url": "https://www.chigamik.ca/fr/a-notre-sujet/devenez-client",
        "intake_url": "https://www.chigamik.ca/fr/a-notre-sujet/devenez-client",
        "contact_url": "https://www.chigamik.ca/fr/a-notre-sujet/devenez-client",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "DESIGNATED UNDER THE FRENCH LANGUAGE SERVICES ACT, O. Reg. 398/93 para. 35.0.2 — "
            "programme-scoped, and the full paragraph is quoted on prog_chigamik_fls_navigation so a "
            "later session can re-judge the scope call without re-fetching (ADJ-15's condition, "
            "discharged). Agency's own corroboration: 'Chigamik est un organisme désigné pour les "
            "services en français… les francophones de Simcoe Nord Muskoka ont accès aux services et "
            "aux programmes de soins de santé de qualité à Chigamik, dans la langue de leur choix.' "
            "⚠ THE AGENCY'S LIST IS NOT THE REGULATION'S LIST — the agency adds diabetes education "
            "and health promotion and drops Community Outreach and Administration. THE REGULATION "
            "GOVERNS; the agency's wording is looser. CATCHMENT RULE, verbatim from its own French: "
            "'Habiter dans la zone de service qui comprend Midland, Penetanguishene, le canton de "
            "Tiny ou le canton de Tay' — then the two wideners: 'Si vous préférez recevoir les "
            "services en français ou que vous en avez besoin, vous devez habiter dans la zone de "
            "service ou dans la plus vaste région de Simcoe Muskoka' and the same widening for anyone "
            "who identifies as 'personne des Premières nations, Métis, Inuit, ou autochtone urbain'. "
            "⚠ BOUNDARY THE ANSWER MUST NOT BLUR: those criteria are headed 'soins de santé "
            "primaires', so the widening governs PRIMARY CARE. The community programmes are "
            "separately and unconditionally open — 'Nul besoin d'être client inscrit de Chigamik pour "
            "participer aux programmes gratuits — tous sont les bienvenus!' — and the navigation "
            "service states its own geography (North Simcoe Muskoka). Do not paste the Simcoe-Muskoka "
            "widening onto every Chigamik service without saying which one it governs. ⚠ PRIMARY-CARE "
            "INTAKE IS WAITLISTED at 12 months to 2 years, with the queue position withheld. Hours: "
            "Mon 8h30-16h, Tue-Thu 8h30-19h30, Fri 8h30-16h, closed 12h-13h daily. Fax 705.526.2870. "
            "Currency: WP modified 2026-08-18 on the community-hub page."),
    },
    {
        "resource_id": "loc_la_cle",
        "name": "La Clé d'la Baie en Huronie",
        "short_name": "La Clé",
        "plain_language_summary": (
            "The francophone community organisation for Simcoe County, with offices in "
            "Penetanguishene and Barrie. It runs free child and youth mental health services in "
            "French across the whole county, including inside every French-language school, and it is "
            "the French entry point to Simcoe's infant and early-childhood mental health pathway. "
            "705 549-3116 or 1 877 316-6449."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "",
        "administers_programs": "prog_la_cle_sej",
        "parent_org": "",
        "address": "63, rue Main, Penetanguishene, ON",
        "phone": "705-549-3116",
        "overview_url": "https://lacle.ca/enfance-famille/sej/",
        "intake_url": "https://lacle.ca/enfance-famille/sej/comment-sinscrire/",
        "contact_url": "https://lacle.ca/enfance-famille/sej/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Head office 63 rue Main, Penetanguishene (705 549-3116); Barrie office 2, promenade "
            "Marsellus (705 725-9755); toll-free 1 877 316-6449; serviceenfance@lacle.ca. Direct "
            "youth line for 16+: 705 549-3116, poste 7162. Independently corroborated as a named "
            "referral point in the County's own French early-intervention parent guide and in the "
            "SickKids-edited infant mental health pathway map. Sibling pages carry WP modified stamps "
            "2026-08-06 / 08-11 / 08-14; site footer © 2026. FRENCH CAPABILITY ELSEWHERE IN SIMCOE, "
            "verbatim from the County's own French parent guide (32 pp, extracted 2026-08-20): 'Les "
            "services sont gratuits et financés par le comté de Simcoe…'; '[Empower Simcoe ICDP] Des "
            "bureaux satellites se situent dans tout le comté de Simcoe. Les services sont offerts en "
            "français et en anglais'; '[CLH / SCRCS] Des services de soutien sont offerts dans les "
            "deux langues…'. And the honest limit, verbatim, which must NOT be read as designation: "
            "'Certains services peuvent être offerts en français.' TWO PROVINCIAL BODIES ARE "
            "FLSA-DESIGNATED and reach Simcoe: Ontario Health atHome, unqualified (O. Reg. 398/93 "
            "para. 158, which carries no 'in respect of' limiter at all — see loc_oh_athome_nsm), and "
            "Autism Society Ontario for the Ontario Autism Service Navigation Program (para. 16)."),
    },
    {
        "resource_id": "loc_dsasc",
        "name": "Down Syndrome Association of Simcoe County (DSASC)",
        "short_name": "DSASC",
        "plain_language_summary": (
            "The Down syndrome association for Simcoe County — two annual bursaries, a young adults "
            "day program for people 20 and over, and programs run in different parts of the county. "
            "Membership is $25 a year and unlocks the bursaries; the fee is waived on request if it "
            "is a barrier, and an adult with Down syndrome can join free as a self-advocate. "
            "705.817.1019."),
        "resource_type": "advocacy_legal",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "",
        "administers_programs": "prog_dsasc_childrens_bursary|prog_dsasc_young_adults_bursary",
        "parent_org": "",
        "address": "170 Steel St, Barrie, ON L4M 2G4",
        "phone": "705-817-1019",
        "overview_url": "https://www.dsasc.ca/",
        "intake_url": "https://www.dsasc.ca/join-us.html",
        "contact_url": "https://www.dsasc.ca/contact-us.html",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "MEMBERSHIP, verbatim 2026-08-20: '2026 Membership: January 2026-December 2026 · Full "
            "Membership $25/year — Members receive monthly e-newsletters and are eligible for all "
            "subsidized or free programs and events, as well as bursaries'; 'Adults (18+) living with "
            "Down syndrome can apply for a free full membership as a self-advocate and are entitled "
            "to 1 vote'; 'Associate Membership $25/year … Bursaries are not open to associate "
            "members'; and the sentence that matters most: 'If the $25 fee is a barrier to "
            "membership, please email … to have this fee waived.' YOUNG ADULTS DAY PROGRAM: for "
            "people with Down syndrome who are 20+, ratio 'approximately 3 participants to 1 staff "
            "member', 'It's important that attendees can participate independently in a group "
            "environment', invoice payable before the first class. Phrase the intake true in both "
            "windows: registration for the Fall 2026 session was published as closing 2026-08-21 at "
            "4 pm and sessions run on a term cycle, so ask about the next intake. Two SEAC seats "
            "confirmed on its own About page (Amanda Burton, SCDSB; Stephanie Saunders, SMCDSB). "
            "⚠ ADDRESS MOVED: the previously-circulated 'PO Box 35086, Barrie ON L4N 5Z2' is "
            "superseded by 170 Steel St, Barrie ON L4M 2G4. ⚠ Two organisation-level catchment "
            "sentences that circulate in directories are NOT on dsasc.ca today (home, about, join and "
            "contact all read 2026-08-20) and are not carried. The catchment here rests on the "
            "organisation's name, its stated aim ('in different areas of Simcoe County') and its "
            "membership gate. info@dsasc.ca."),
    },
]


NEW_INTERACTIONS = [
    {
        "interaction_id": "int_innisfil_fair_transit_auto_approves_rec",
        "name": "Innisfil Fair Transit approval auto-approves Fee Assistance in Recreation",
        "description": (
            "Innisfil runs two separately-named low-income programmes in two departments — Fair "
            "Transit (transit fares) and F.A.I.R., Fee Assistance In Recreation. They are different "
            "programmes, but the Fair Transit application form links them: a household approved for "
            "Fair Transit is AUTOMATICALLY approved for F.A.I.R. by ticking one box on the same form, "
            "with no second application. Verbatim from the application at online.innisfil.ca/Transit, "
            "read at source 2026-08-20: 'Fee Assistance in Recreation Program — If eligible for the "
            "Fair Transit program, you will also be automatically approved for the Town's Fee "
            "Assistance in Recreation program where you may receive up to 25% off of a program "
            "registration fee to a maximum of $200 per year/ per participant. This assistance will "
            "only apply to Town of Innisfil programs and shinny/ skating passes.' The form asks: "
            "'Would you also like to participate in the Fee Assistance in Recreation program ☐ Yes "
            "☐ No'."),
        "programs_involved": "prog_innisfil_fair_transit|prog_innisfil_fair",
        "kind": "bypass",
        "trigger": "A household is approved for the Innisfil Fair Transit Program and ticks the Fee Assistance in Recreation box on the same application form.",
        "consequence": (
            "F.A.I.R. is granted without a separate application. ⚠ Note the scope limit in the same "
            "breath: the auto-approved F.A.I.R. 'will only apply to Town of Innisfil programs and "
            "shinny/ skating passes' — narrower than the general F.A.I.R. grant. Without this rule we "
            "would send a qualifying Innisfil family through a second application they do not need "
            "to file."),
        "applies_when_age_min": "", "applies_when_age_max": "",
        "applies_when_other_condition": "Innisfil residents only.",
        "source_url": "https://online.innisfil.ca/Transit",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "The name collision is the reason this link was lost once already: 'Fair Transit' and "
            "'F.A.I.R.' are near-homophones for two different programmes in two different departments. "
            "Both rows carry disambiguating names for that reason."),
    },
    {
        "interaction_id": "int_simcoe_ehb_pays_adp_contribution",
        "name": "Simcoe Extended Health Benefits pays the ADP consumer contribution",
        "description": (
            "The Assistive Devices Program pays 75% of an approved device's cost and leaves the "
            "family the 25% consumer contribution. The County of Simcoe's Extended Health Benefits — "
            "for someone who has just left Ontario Works because their income rose — lists among its "
            "covered items, verbatim from the County's live page 2026-08-20: 'consumer contribution "
            "for an assistive device and eligibility assessment under the Assistive Devices Program "
            "(ADP)' and 'batteries and necessary repairs for mobility devices'. So the co-payment "
            "that usually stops a low-income family from taking up an approved device is itself "
            "payable, for as long as Extended Health Benefits continue."),
        "programs_involved": "prog_simcoe_extended_health_benefits|prog_adp",
        "kind": "cascade",
        "trigger": (
            "A County of Simcoe resident leaves Ontario Works because of income, was in receipt of OW "
            "in the month immediately before the month they became ineligible, still meets the "
            "prescribed asset limits, and needs an ADP-approved assistive device."),
        "consequence": (
            "The 25% ADP consumer contribution and the ADP eligibility assessment are covered by "
            "Extended Health Benefits, as are batteries and repairs for mobility devices. ⚠ Duration "
            "is not published — 'How long a person can receive these benefits for will depend upon "
            "the type of income they are receiving' — so do not promise a window."),
        "applies_when_age_min": "", "applies_when_age_max": "",
        "applies_when_other_condition": "County of Simcoe Ontario Works service area, which the County states includes Barrie and Orillia.",
        "source_url": "https://simcoe.ca/residents/ontario-works/benefits/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": "705-722-3132. The month-immediately-before rule is the trap that decides most cases.",
    },
]


def append(path: Path, rows: list):
    with path.open(encoding="utf-8", newline="") as f:
        fieldnames = csv.DictReader(f).fieldnames
    existing = {r[fieldnames[0]] for r in csv.DictReader(path.open(encoding="utf-8"))}
    fresh = [r for r in rows if r[fieldnames[0]] not in existing]
    if not fresh:
        print(f"  {path.name}: nothing new")
        return
    missing = {k for r in fresh for k in r} - set(fieldnames)
    if missing:
        raise SystemExit(f"ERROR: unknown columns for {path.name}: {sorted(missing)}")
    with path.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        for r in fresh:
            w.writerow({k: r.get(k, "") for k in fieldnames})
    print(f"  {path.name}: +{len(fresh)} rows")


if __name__ == "__main__":
    print("W0 Part 2 Simcoe batch — TIER-1 new rows")
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES)
    append(ROOT / "data" / "program_interactions.csv", NEW_INTERACTIONS)
