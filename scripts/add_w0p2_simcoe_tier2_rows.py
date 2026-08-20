#!/usr/bin/env python3
"""
add_w0p2_simcoe_tier2_rows.py — W0 Part 2's Simcoe TIER-2 batch (one-shot, idempotent).

Companion to add_w0p2_simcoe_rows.py (Tier 1). Source of truth for every fact below:
notes/w0p2_pool/simcoe/tier2_shelf.md, which quotes notes/w0p2_pool/simcoe/verify_simcoe_build.md,
which quotes a page body loaded on 2026-08-20. The shelf's own instruction governs this batch:
"the next session BUILDS from it, it does not re-verify … Re-fetch to refresh last_verified_date,
not to re-establish the fact." 2026-08-20 IS the verification date and IS today, so
last_verified_date is carried forward unchanged and nothing here was re-fetched.

WHY THIS SWEEPS THE SHELF INSTEAD OF TIERING IT AGAIN. The shelf's hand-off says "the next session
must tier again rather than sweep the shelf." That sentence was written against a 72,000-token
slice cap. Session R1 raised the cap as a declared change (slice warn 90,000 / fail 120,000 — see
the block on SIZE_FAIL_SLICE_TOKENS in scripts/validate_data.py). Simcoe's slice measures 65,290
real tokens today, so the whole shelf fits inside the new fail line with headroom. The instruction
is superseded by the budget it was derived from. Landing is projected at roughly 117K, which is
inside the fail line but not far inside it, so NO ROW HERE PADS ITS PROSE.

BUILD ORDER = the shelf's own §6 priority order, so that a stop leaves the most value shipped:
  (1) Barrie PL Visiting Library Service, then the rest of the library axis
  (2) the meals axis — four operators, four gates
  (3) the County Adult Day Program — a respite entry hiding under a /seniors/ URL
  (4) the Indigenous block — IEP advocacy and appeals-filing, unmatched anywhere in Layer 1
  (5) BWG Sidekick Volunteer + the municipal inclusion set
  then the providers, the county row and the associations/institutions.

CANDIDATE ID → ITEM NAME. The ids are frozen; prose cites by NAME, not by id.
  S002  Barrie — Partners in Recreation (support person free)
  S003  Barrie Specialized Transit
  S004  Barrie Transit — free fare for CNIB cardholders
  S010  Orillia Day Camp Buddy Program
  S011  Orillia — external support persons attend free
  S012  Orillia Recreation Financial Assistance Program
  S024  Mid-Pen Transit — support person travels free
  S025  Springwater — Camp & Recreation Inclusion Services
  S030  Penetanguishene — Access to Affordable Recreation
  S033  Breaking Down Barriers (Collingwood) — independent living resource centre
  S034  BWG Leisure Centre — Inclusion and Support Services
  —     BWG Sidekick Volunteer Program (found on the same page; in no candidate record)
  S035  BWG Leisure Centre — Support Person Pass
  S036  BWG — adapted / special-needs swimming
  S037  BWG Transit — Support Person Pass
  S038  Innisfil A.I.R. — inclusion counsellors at Town camps
  S042  Colltrans — support person free fare
  S044  New Tecumseth — Inclusion Support Services
  S045  Wasaga Beach — Mobi-Mats, Mobi-Decks, Mobi-Chairs
  S047  Collingwood — Centennial Aquatic Centre accessibility
  S052  Community Connection / 211 Central East Ontario
  S063  Spinal Cord Injury Ontario — Barrie Regional Office
  S065  CADS Ontario — adaptive snowsports at three Simcoe hills
  S072  Canadian Red Cross Simcoe Muskoka — Meals on Wheels
  S073  Helping Hands Orillia — Meals on Wheels
  S074  CHATS — Meals on Wheels
  S075  Huronia Seniors' Volunteer Care Team — Wheels 4 Wheels
  S086  Special Needs Resourcing Collaborative — the Simcoe delivery agent (carried here, see below)
  S087  County of Simcoe Adult Day Program
  S093  Centre for Behaviour Health Sciences (Mackenzie Health) — Barrie site
  S095  County of Simcoe — Temporary Care Assistance
  S122  EmployNext — Employment Ontario service system manager
  S126  On Solid Ground Inc. — OAP Project ImPACT provider, Barrie
  S173  Catulpa Family Resource Program (incl. Brief Resource Service)
  S174  Catulpa Adult Protective Service Worker Program
  S175  Catulpa APSW Resource Days
  S182  CLH Supported Employment Program
  S186  CLH Summer TAY Camp
  S187  CLASS "Passages" fee-for-service programme
  S223  Children's Therapy Services — Orillia Soldiers' Memorial Hospital
  S224  Simcoe County Resource Consultation Services (SCRCS)
  S232  Empower Simcoe — Family Support Program (Sibshops, youth Let's Socialize)
  S233  Empower Simcoe — Family Home Program
  S243  Dnaagdawenmag Binnoojiiyag — Education Liaison
  S244  Dnaagdawenmag Binnoojiiyag — Jordan's Principle and Post-Majority Care
  S245  Beausoleil First Nation — Jordan's Principle Navigator
  S246  Métis Nation of Ontario — Community Support Services (Midland)
  S247  Mamaway Wiidokdaadwin Indigenous Interprofessional Primary Care Team (BANAC)
  S253  Simcoe infant and early-childhood mental health pathway (0–3.8 years)
  S256  Waypoint — Community Consultation Service, Dual Diagnosis
  S258  Enaahtig Healing Lodge — Simcoe County outreach office
  S259  Learning Disabilities Association of York-Simcoe (LDAYS)
  S264  York-Simcoe Brain Injury Services (Barrie)
  S292  Special Olympics South Simcoe
  S293  Special Olympics Orillia
  S297  CMHA Simcoe County — justice-facing streams
  S309  Challenger Baseball — Barrie Minor Baseball
  S310  Georgian College CICE (Barrie campus)
  S311  Wasaga Beach Transit — free fare for CNIB cardholders
  —     Wasaga Beach Transit — support person free travel (in no candidate record)
  —     Midland/Penetanguishene Accessible Transit + Transportation Linking Communities
  S316  Barrie PL — Visiting Library Service
  S317  Barrie PL — Sensory Support Kits
  S318  Barrie PL — CELA route + assistive technology
  S322  Orillia PL — Visiting Library Service
  S323  Orillia PL — CELA / DAISY / assistive technology
  S324  Innisfil ideaLAB — Sensory Room (bookable)
  S325  Innisfil ideaLAB — Home Library Service
  S326  Innisfil ideaLAB — CELA registration route
  S328  Bradford WG PL — Sensory Support Kit, Reader Pens, Light Therapy Lamps
  S329  Bradford WG PL — CELA deposit collection + VictorReader DAISY
  S331  Collingwood PL — CELA and NNELS, DAISY players, magnifiers, infrared listening
  S333  New Tecumseth PL — CELA, Victor Reader DAISY, BrowseAloud, Virtual Membership

NOT SHIPPED HERE, AND WHY (the ones a reader will look for):
  · THE EPILEPSY FALLBACK REPOINT (shelf §0) — there is no target for it in data/. It stays a
    recorded absence with its grain named, not an invented row. Layer 1 carries no epilepsy row for
    any of the six areas; if one is ever added it must be recorded as a fallback to a York-based
    agency, and the closed Barrie office said out loud.
  · int_healthy_smiles_excludes_cdcp_under_18 (shelf §0) — ALREADY FIXED. It rode the w0p2c gate on
    2026-08-20 as the CDCP core fix; verified against data/program_interactions.csv before this
    batch was written. Not re-opened.
  · prog_direct_funding's local application-support contact (shelf §0) — deferred for the same
    architectural reason the shelf gives: prog_direct_funding is a PROVINCIAL row and renders into
    the shared CORE, so editing it rewrites every user's cached prefix. That is a core gate, not a
    Simcoe slice change. The Breaking Down Barriers row below carries the *application-support*
    framing in its own notes so the fact is not lost while the core edit waits.
  · S086 SPECIAL NEEDS RESOURCING — same reason. prog_special_needs_resourcing is provincial_on and
    renders into core. Rather than open core for it, the Simcoe delivery agent (CLH Developmental
    Support Services, 1-888-399-8394) and the licensed-ELCC entry rule are carried on the Simcoe
    Resource Consultation Services row below, which is Simcoe-scoped and lands in the slice.
  · Everything on the PHONE ledger (verify_simcoe_build.md §5) stays PHONE. A PHONE item is not a
    deferred build; it is a fact we do not have. Where a fact is contested or unpublished, the row
    omits it: Barrie PL's delivery reach into Oro-Medonte and Tiny, the Orillia Day Camp Buddy
    family fee, Wasaga Beach's Mobi-chair borrowing route, the BWG 1:1 inclusion fee amount,
    Penetanguishene's subsidy rate, CADS student fees, LDAYS assessment pricing, Special Olympics
    fees, Kerry's Place's local Barrie number, the two OSMH numbers.
  · S345 SCDSB ASD After-School / Inclusive Recreation — PHONE, not shelf. Five of six tests pass;
    the route is the failing one (the URL printed on all three seasonal pages 404s and the
    coordinator's address is CMS-obfuscated). It ships the moment the call lands.
  · S316's delivery reach into Oro-Medonte and Tiny is STRIPPED and stays stripped. A membership
    rule is not a delivery rule.

Run from project root:  python3 scripts/add_w0p2_simcoe_tier2_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"

# The County's 16 member municipalities, plus the two separated cities the County's own Municipal
# Partners page says it delivers social and community services to. Identical to Tier 1's constants.
SIMCOE_16 = ("Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|"
             "Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|"
             "Oro-Medonte|Ramara|Severn")
SIMCOE_18 = "Barrie|Orillia|" + SIMCOE_16
# North Simcoe Muskoka side of the Highway-89 line (13 members) + the two cities = 15.
NSM_15 = ("Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|"
          "Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn")
# The five south-Simcoe members, as CLASS and CHATS describe their own reach.
SOUTH_SIMCOE_5 = "New Tecumseth|Bradford West Gwillimbury|Adjala-Tosorontio|Essa|Innisfil"
# CLH Developmental Support Services' published north-Simcoe footprint (matches loc_clh_dss).
NORTH_SIMCOE_7 = "Midland|Penetanguishene|Tiny|Tay|Springwater|Severn|Oro-Medonte"
# "Simcoe North" as nsmhealthline uses it for the Orillia hospital record — NOT the county.
SIMCOE_NORTH_8 = "Orillia|Midland|Penetanguishene|Tay|Tiny|Severn|Ramara|Oro-Medonte"


def P(**kw):
    return kw


NEW_PROGRAMS = [
    # ══════════════ PRIORITY 1 — THE LIBRARY AXIS, BARRIE'S VISITING SERVICE FIRST ══════════════
    P(
        program_id="prog_barrie_visiting_library_service",
        name="Visiting Library Service — Barrie Public Library",
        short_name="Barrie PL Visiting Library Service",
        plain_language_summary=(
            "Free home delivery of library books and audiobooks in Barrie — and one of the very few "
            "services in this whole landscape written for the CAREGIVER rather than the person being "
            "cared for. The eligibility list says in so many words that you qualify if you are the "
            "primary caregiver of a disabled or critically ill person and therefore cannot leave the "
            "house. There is no age condition anywhere in the list. You need a Barrie Public Library "
            "membership, and deliveries depend on volunteers being available."),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="Barrie Public Library",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Six alternative conditions, verbatim 2026-08-20, any ONE of which qualifies: 'A person "
            "may be eligible for VLS if they meet one or more of the following conditions: They are "
            "not able to leave their home address or senior's residence without assistance · They "
            "are confined to their home due to temporary immobilization because of accident, "
            "illness, or surgery · They are confined to their home seasonally (winter conditions) · "
            "They are the parents of multiples (eligible for up to one year of service) · THEY ARE "
            "THE PRIMARY CAREGIVER OF A DISABLED OR A CRITICALLY ILL INDIVIDUAL, AND ARE THEREFORE "
            "UNABLE TO LEAVE THEIR HOME · They are physically unable to choose and/or transport "
            "library materials.' NO AGE CONDITION APPEARS ANYWHERE IN THE LIST — the age-gate "
            "assumption is answered by the source itself. Two of the six are explicitly "
            "disability or caregiver conditions. Also verbatim: 'Applications will be reviewed by "
            "library staff. VLS Patrons must have a Barrie Public Library Membership.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free. The library is fine-free — 'we no longer have late fees'.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.barrielibrary.ca/services/visiting-library-service",
        amount_url="",
        eligibility_url="https://www.barrielibrary.ca/services/visiting-library-service",
        apply_url="https://www.barrielibrary.ca/services/visiting-library-service",
        contact_url="https://www.barrielibrary.ca/services/visiting-library-service",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ CARRY THIS CAVEAT VERBATIM OR THE ROW OVERPROMISES: 'The Library reserves the right "
            "to discontinue VLS at any time for any reason. VLS deliveries are always contingent on "
            "the availability of volunteers.' ROUTE: an online 'Visiting Library Service New Client "
            "Form' on the page, asking for library card number, date of birth, address (with "
            "long-term-care or retirement-home unit and buzz code), an emergency contact with "
            "consent to disclose, format preferences including Large Print / DAISY / a CELA number, "
            "and how many items per delivery. Phone or email works too. DEDICATED MAILBOX: "
            "vls@barrielibrary.ca · 705-728-1010 · general askus@barrielibrary.ca. MEMBERSHIP is "
            "the prerequisite and it is free to Barrie and Oro-Medonte residents plus those who "
            "'Work in Barrie · Attend school in Barrie (Kindergarten to post-secondary) · Own "
            "property or a business in Barrie · Belong to Midland or Orillia Public Library AND live "
            "in Midland or Orillia · Live on a First Nations Reserve · Are Military personnel "
            "stationed at CFB Borden'; otherwise $100/yr. ⚠ NAMED ABSENCE, AND THE GRAIN MATTERS: "
            "WHETHER DELIVERY REACHES ORO-MEDONTE OR TINY ADDRESSES IS NOT PUBLISHED AND IS NOT "
            "CLAIMED HERE. Oro-Medonte residents get free MEMBERSHIP at Barrie — a membership rule "
            "is not a delivery rule, and the two are easy to conflate. This is the top item on the "
            "Simcoe phone ledger. Do not tell an Oro-Medonte or Tiny family the van comes to them. "
            "URL NOTE: /get-a-card 301s to /about-bpl/get-a-card; /borrow/visiting-library-service "
            "is a 404."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_barrie_library_sensory_kits",
        name="Sensory Support Kits (Library of Things) — Barrie Public Library",
        short_name="Barrie PL Sensory Support Kits",
        plain_language_summary=(
            "Borrow an Autism Canada sensory kit from Barrie Public Library for three weeks, free, "
            "on a library card — noise-reducing ear covers, fidget items and tinted safety glasses. "
            "You can put one on hold and pick it up at any Barrie branch."),
        jurisdiction="local_on", serves_municipalities="Barrie|Oro-Medonte",
        administering_tier="single_tier",
        administering_body="Barrie Public Library",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="autism|any",
        diagnosis_gate_notes=(
            "No gate — a library card is the only condition. The kit's stated purpose, verbatim "
            "2026-08-20: 'Developed by Autism Canada, Sensory Support Kits are designed to support "
            "those on the Autism Spectrum by offering a selection of sensory and tactile items for "
            "self-regulation, comfort and to stimulate learning.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free with a library membership; a replacement fee applies only if a kit is damaged or lost.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.barrielibrary.ca/borrow/library-of-things/sensory-support-kits",
        amount_url="",
        eligibility_url="https://www.barrielibrary.ca/borrow/library-of-things/sensory-support-kits",
        apply_url="https://www.barrielibrary.ca/borrow/library-of-things/sensory-support-kits",
        contact_url="https://www.barrielibrary.ca/borrow/library-of-things/sensory-support-kits",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "CONTENTS, verbatim: 'Noise reducing ear covers; Fidget items (cube, spinner, squishy "
            "ball, ball roller, liquid bubbler toy); Tinted Safety glasses to help manage visual "
            "sensitivity.' LOAN RULES, verbatim: kits 'can be borrowed for up to 3 weeks. You can "
            "place them on hold and choose to pick them up at any Barrie Public Library location. "
            "Limit of two \"Library of Things\" items per card holder.' Same Autism Canada kit design "
            "as the carried prog_halton_library_sensory_kits and as Bradford West Gwillimbury's — "
            "three systems, one kit, so a family that cannot get one locally can ask a neighbouring "
            "system. Barrie PL is fine-free. 705-728-1010 · askus@barrielibrary.ca."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_orillia_visiting_library_service",
        name="Visiting Library Service — Orillia Public Library",
        short_name="Orillia PL Visiting Library Service",
        plain_language_summary=(
            "Free home delivery of library material for City of Orillia residents who cannot get "
            "into the library. Four conditions, three of them disability, and no age condition at "
            "all. A volunteer brings a bag roughly every four weeks and takes the last one away."),
        jurisdiction="local_on", serves_municipalities="Orillia",
        administering_tier="single_tier",
        administering_body="Orillia Public Library",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Who is eligible for Home Delivery? Our Delivery Service is for "
            "those who cannot make it into the Library due to: Long-term illness; Mobility issues; "
            "Physical disability; Visual disability.' And on the accessibility page: 'This service "
            "is available to customers with a valid Library card who are confined to their home.' No "
            "age condition appears in the list."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.orilliapubliclibrary.ca/services/visiting-library-service/",
        amount_url="",
        eligibility_url="https://www.orilliapubliclibrary.ca/services/visiting-library-service/",
        apply_url="https://www.orilliapubliclibrary.ca/services/visiting-library-service/",
        contact_url="https://www.orilliapubliclibrary.ca/services/visiting-library-service/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "CATCHMENT, verbatim: 'a free Visiting Library service for City of Orillia residents who "
            "cannot make it into the Library.' ROUTE, verbatim: 'Apply now for the Visiting Library "
            "Service. For more information or to register, please email us or call (705) 325-2556.' "
            "OPERATIONS: delivery roughly once every four weeks, the bag exchanged at the door. "
            "BORROWABLE: regular and large-print books, books on CD, DVDs, music CDs. NOT "
            "BORROWABLE: Fast-Track books and DVDs, interlibrary loans, books published within the "
            "past year, DVDs added within the past year — worth saying, because a family expecting "
            "new releases will be disappointed. 36 Mississaga Street West, Orillia L3V 3A6 · "
            "705-325-2338 main · 705-325-2556 for this service · info@orilliapubliclibrary.ca. "
            "MEMBERSHIP is the prerequisite and it is free to people who live or own property in "
            "Orillia, Oro-Medonte or Severn, and to Chippewas of Rama First Nation — but the "
            "SERVICE is scoped to City of Orillia residents. Do not widen it on the strength of the "
            "membership rule. ⚠ The library's old /en/*.aspx paths 404 after a site relaunch; that "
            "is a rebuild, not a discontinued service."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_innisfil_library_sensory_room",
        name="Sensory Room (bookable) — Innisfil ideaLAB & Library",
        short_name="Innisfil ideaLAB Sensory Room",
        plain_language_summary=(
            "The only bookable sensory ROOM found anywhere in the Simcoe service area — every other "
            "sensory offer around here is a portable kit. You book a 45-minute slot at the Lakeshore "
            "branch on a Friday or Saturday, and choose a calm set-up or a stimulating one. A child "
            "17 or under, or a dependent adult, must have an adult stay in the room the whole time; "
            "library staff do not supervise."),
        jurisdiction="local_on", serves_municipalities="Innisfil",
        administering_tier="single_tier",
        administering_body="Innisfil ideaLAB & Library",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="autism|any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'The sensory space at Innisfil IdeaLAB Library aims to provide a "
            "comfortable and inclusive environment for individuals with sensory sensitivities or "
            "disabilities to access library resources, engage in activities, and use the space for "
            "relaxation or focus. This unique space was created with those with sensory processing "
            "needs in mind. Its primary goal is to serve those seeking access to equipment for "
            "therapeutic reasons; HOWEVER, LIBRARY STAFF ARE NOT QUALIFIED THERAPISTS AND CANNOT "
            "OFFER ADVICE OR RECOMMEND SPECIFIC EQUIPMENT OR ACTIVITIES.' Keep that second sentence "
            "— it is the honest limit and a family should not arrive expecting therapy."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No fee is published; a library card number is required to book.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.innisfilidealab.ca/sensory-room/",
        amount_url="",
        eligibility_url="https://www.innisfilidealab.ca/sensory-room/",
        apply_url="https://www.innisfilidealab.ca/sensory-room/",
        contact_url="https://www.innisfilidealab.ca/sensory-room/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "BOOKING RULES, verbatim: 'The Sensory Room is currently available on Fridays and "
            "Saturdays… Bookings are for 45 minutes, with a maximum of one booking per day' and may "
            "be booked up to two weeks in advance, through an on-page inquiry form asking for the "
            "client's name, the responsible adult's name, how many are attending, a library card "
            "number, email and phone. SUPERVISION RULE, verbatim: 'When the client is 17 years of "
            "age or younger, or is a dependent adult, a minimum of one adult/caregiver (must be 18 "
            "years of age or older) must supervise the client and stay in the room at all times. "
            "Library Staff will not provide supervision.' ⚠ IT IS NOT A DEDICATED ROOM, verbatim: "
            "it is set up 'in the Program Room at the rear of the Lakeshore Branch as needed. It is "
            "not a dedicated Sensory space.' EQUIPMENT — calm set-up: soft lighting, blackout tent, "
            "light-up shapes, rocking seat, quiet handheld fidgets, large floor pillow, sky "
            "projector. Stimulating set-up: spinning seat, tactile discs for hands and feet, tumble "
            "mat and tunnel, balance walk, handheld fidgets. Not linked from the library's own "
            "accessibility page — a family browsing that page will not find it."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_innisfil_home_library_service",
        name="Home Library Service — Innisfil ideaLAB & Library",
        short_name="Innisfil Home Library Service",
        plain_language_summary=(
            "A volunteer delivers library material to your door once a month in Innisfil if you "
            "cannot get to the library because of mobility, disability or illness. Free, no age "
            "limit, deliveries in the second week of the month."),
        jurisdiction="local_on", serves_municipalities="Innisfil",
        administering_tier="single_tier",
        administering_body="Innisfil ideaLAB & Library",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Home Library Service is available to people in Innisfil who are "
            "unable to come to the Library to check out materials. Home Library is a service that "
            "delivers library materials once a month to people unable to visit the library due to "
            "issues with mobility, disability, or illness.' No age condition in the prose."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.innisfilidealab.ca/accessibility-at-the-library/",
        amount_url="",
        eligibility_url="https://www.innisfilidealab.ca/accessibility-at-the-library/",
        apply_url="https://www.innisfilidealab.ca/accessibility-at-the-library/",
        contact_url="https://www.innisfilidealab.ca/accessibility-at-the-library/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "ROUTE: contact the library — there is no dedicated form or dedicated line. The contact "
            "gap the finder recorded is CLOSED: the accessibility page now publishes 705-431-7410 "
            "and accessibility@innisfilidealab.ca, at 967 Innisfil Beach Road. The Home Library "
            "Service Coordinator's own line remains unpublished; ask for the coordinator. "
            "OPERATIONS, verbatim: 'Volunteers pick-up bags of materials selected and prepared by "
            "the Staff Home Library Service Coordinator and deliver them directly to the homes of "
            "residents who are unable to visit the Library. During the same visit, Volunteers "
            "pick-up the previous delivery… All deliveries are contact-free.' Deliveries happen "
            "'during the second week of the month'; volunteers 'Pass a Vulnerable Sector Check'. "
            "The named staff role is itself the evidence that this is a real, staffed programme "
            "rather than a page left up."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_bwg_library_sensory_kits",
        name="Sensory Support Kit, Reader Pens and Light Therapy Lamps — Bradford West Gwillimbury Public Library",
        short_name="BWG Library Sensory Support Kit",
        plain_language_summary=(
            "Bradford West Gwillimbury's library lends an Autism Canada sensory kit for three weeks, "
            "a Reader Pen that reads printed text aloud for seven days, and a light therapy lamp for "
            "three weeks — all free on a library card, reservable online. The kit here has the "
            "fullest contents list of any in the area."),
        jurisdiction="local_on", serves_municipalities="Bradford West Gwillimbury",
        administering_tier="single_tier",
        administering_body="Bradford West Gwillimbury Public Library and Cultural Centre",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="autism|any",
        diagnosis_gate_notes=(
            "No gate — a library card is the only condition. Verbatim 2026-08-20: 'Designed in "
            "partnership with Autism Canada, the Sensory Support Kit helps individuals self-regulate "
            "in overwhelming or stimulating environments like restaurants, shopping centers, or "
            "community events. These kits provide a comforting, calming experience for those on the "
            "spectrum or anyone managing sensory sensitivities… Helps prevent sensory meltdowns or "
            "shutdowns.' The Reader Pen 'reads printed text aloud in English, Spanish, or French, "
            "making it ideal for language learners, students, and anyone with reading difficulties "
            "like dyslexia.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free with a library card.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://bradford.library.on.ca/iguana/www.main.cls?surl=accessibility",
        amount_url="",
        eligibility_url="https://bradford.library.on.ca/iguana/www.main.cls?surl=accessibility",
        apply_url="https://bradford.library.on.ca/iguana/www.main.cls?surl=accessibility",
        contact_url="https://bradford.library.on.ca/iguana/www.main.cls?surl=accessibility",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE LIGHT THERAPY LAMP'S HEDGE MUST TRAVEL WITH IT, VERBATIM: 'Ideal for those "
            "experiencing seasonal light-related mood changes or lack of focus. DOES NOT MAKE "
            "MEDICAL CLAIMS. CONSULT A PHYSICIAN BEFORE USING IF YOU HAVE HEALTH CONCERNS.' Never "
            "present it as a treatment. LOANS: Sensory Support Kit 3 weeks, up to 5 renewals, and "
            "'Please return kits to the Service Desk (not the dropbox)'; Reader Pen 7 days; Light "
            "Therapy Lamp 3 weeks with 5 renewals. Reserve online with a library card. KIT CONTENTS "
            "— the fullest list of the three Autism Canada kits in the area: noise-reducing ear "
            "covers, push-pop bubble game, fidget spinner, soft squeeze ball, tinted safety glasses, "
            "fleece blanket, plush bear, sensory book, wipes, user guide, red lightweight backpack. "
            "425 Holland Street West, Bradford L3Z 0J2 · 905-775-3328 ext. 6100 · "
            "bwgmailbox@bradford.library.on.ca. FETCH NOTE: the register recorded these Iguana URLs "
            "as browser-only; both are curl-fetchable as of 2026-08-20. The library's short domain "
            "bwglibrary.ca does not resolve — use bradford.library.on.ca."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ PRIORITY 2 — THE MEALS AXIS: FOUR OPERATORS, FOUR DIFFERENT GATES ══════════════
    # Nothing in Layer 1 covered home-delivered meals for Simcoe before this batch. The four rows
    # below are deliberately NOT merged: the catchments are different, the disability gates are
    # different, and two of the four carry NO AGE FLOOR on the disability route while a third is
    # physical-disability-only. A single "meals on wheels in Simcoe" answer would be wrong for most
    # families who asked.
    P(
        program_id="prog_red_cross_mow_simcoe_muskoka",
        name="Meals on Wheels — Canadian Red Cross, Simcoe Muskoka Branch",
        short_name="Red Cross Meals on Wheels (Simcoe Muskoka)",
        plain_language_summary=(
            "Hot and frozen meals delivered at home across the northern part of Simcoe County. The "
            "part most families miss: you do not have to be 65. A mental health or developmental "
            "disability is a route in on its own, with no age floor at all — as is convalescing "
            "from hospital, or being terminally or chronically ill. You do have to live north of "
            "Highway 89. Call 705-721-3313 and press 2 for hot meals or 3 for frozen."),
        jurisdiction="local_on", serves_municipalities=NSM_15,
        administering_tier="region",
        administering_body="Canadian Red Cross — Simcoe Muskoka Branch",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="mental_health|developmental_disability|physical_disability",
        diagnosis_gate_notes=(
            "Five alternative routes, verbatim from the 211 record 2026-08-20: 'Age Requirements: "
            "Individuals 65 years and older OR a person convalescing from hospital OR terminally or "
            "chronically ill OR MENTAL HEALTH OR DEVELOPMENTAL DISABILITY OR Indigenous Individuals "
            "55 years and older.' THE DISABILITY ROUTE CARRIES NO AGE FLOOR — the 65+ clause is a "
            "parallel door, not a gate on the disability door. ⚠ ATTRIBUTION MATTERS HERE: this "
            "sentence and the residency rule live ONLY in the 211/Community Connection listing. Red "
            "Cross's own branch page publishes no eligibility and no catchment at all. Say the "
            "eligibility comes from the 211 listing rather than from Red Cross."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Price is not published anywhere — the 211 record says only 'Price varies depending on area'. Ask when you call; do not quote a figure.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.redcross.ca/in-your-community/ontario/find-a-branch/simcoe-muskoka-branch/simcoe-muskoka-branch-meals-on-wheels",
        amount_url="",
        eligibility_url="https://www.redcross.ca/in-your-community/ontario/find-a-branch/simcoe-muskoka-branch/simcoe-muskoka-branch-meals-on-wheels",
        apply_url="",
        contact_url="https://www.redcross.ca/in-your-community/ontario/find-a-branch/simcoe-muskoka-branch/simcoe-muskoka-branch-meals-on-wheels",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "CATCHMENT — TWO GRAINS, AND THE RULE BEATS THE LIST. The eligibility prose gives a "
            "rule, verbatim: 'Residency Requirements: must live north of Hwy 89 for all programs, "
            "consistent with the Ontario Health atHome boundary.' The directory's Service Area field "
            "gives a shorter list (Angus, Barrie, Borden CFB, Bracebridge, Clearview, Collingwood, "
            "Essa, Gravenhurst, Innisfil, Midland, Muskoka District, Penetanguishene, Wasaga Beach) "
            "that OMITS Tay, Tiny, Springwater, Oro-Medonte, Ramara, Severn and Orillia — all of "
            "which are north of 89. Carry the rule; the list is incomplete. ⚠ Note also that the "
            "Highway-89 line is stated HERE and nowhere else: it does not appear on any Ontario "
            "Health atHome page, so do not present it as an atHome-published boundary. CONTACT: 65 "
            "Cedar Pointe Dr, Unit 809B, Barrie L4N 5R7 · 705-721-3313 ext 2 hot meals, ext 3 frozen "
            "· toll-free 1-800-387-2251 · fax 705-739-9916. Two coordinators split the county: "
            "Barrie and South Simcoe ext 5, Midland/Collingwood/Muskoka ext 4. ⚠ URL CORRECTION: the "
            "previously-circulated redcross.ca/…/community-health-services-in-ontario/meals-on-wheels "
            "path is a REAL 404 (a browser renders Red Cross's own 'Page Not Found' template), not a "
            "bot-block. The branch URL above is the working first-party page. The 211 record's "
            "'Last Updated' stamp is a registry stamp and is not currency evidence; currency here "
            "rests on the live, maintained Red Cross branch site."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_helping_hands_orillia_meals",
        name="Meals on Wheels — Helping Hands Orillia",
        short_name="Helping Hands Orillia Meals on Wheels",
        plain_language_summary=(
            "Hot and frozen meals delivered in Orillia and the townships around it. Read the gate "
            "carefully before you plan around it: this one is for seniors and adults with a PHYSICAL "
            "disability. A cognitive or developmental disability is not a stated route in here — "
            "the Red Cross programme north of Highway 89 is. 705-325-7861, and they answer the "
            "phone 24/7."),
        jurisdiction="local_on", serves_municipalities="Orillia|Oro-Medonte|Ramara|Severn",
        administering_tier="region",
        administering_body="Helping Hands Orillia",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="physical_disability",
        diagnosis_gate_notes=(
            "211 record, verbatim 2026-08-20: 'Seniors or individuals living with physical "
            "disabilities.' Corroborated in the operator's own words: 'We provide services that help "
            "keep seniors and adults with physical disabilities healthy and independent at home.' "
            "⚠ THE GATE IS PHYSICAL DISABILITY — not cognitive, not developmental. Both sources "
            "agree, and the difference from the Red Cross gate is the whole reason these are two "
            "rows."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Fees are not published. The site says only 'Our services are subsidized by government funding' — do not imply free.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.helpinghandsorillia.ca/",
        amount_url="",
        eligibility_url="https://www.helpinghandsorillia.ca/",
        apply_url="https://www.helpinghandsorillia.ca/",
        contact_url="https://www.helpinghandsorillia.ca/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "CATCHMENT — two grains. The 211 Service Area is Orillia, Oro-Medonte, Rama, Ramara and "
            "Severn (Rama = Chippewas of Rama First Nation, which sits inside Ramara); the "
            "operator's own words are vaguer — 'We service the Orillia and surrounding area.' Carry "
            "the municipality list and attribute it to the directory. CONTACT: 575 West St S, Unit "
            "13A, Orillia L3V 7N6 · 705-325-7861 · fax 705-325-8212 · payments@hhorillia.ca. Office "
            "hours Mon–Fri 8:30–4:30, but verbatim: 'However, we accept phone calls 24/7, 365 days a "
            "year.' Online application through search.caredove.com, with separate links for frozen "
            "and hot meals. CURRENCY: this is the ONLY meals record in the area with genuine "
            "first-party dated evidence — posts on the operator's own site dated August 7, 2026, "
            "footer © 2026 — rather than a directory stamp."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_chats_meals_on_wheels_south_simcoe",
        name="Meals on Wheels — CHATS (Community & Home Assistance to Seniors), South Simcoe",
        short_name="CHATS Meals on Wheels (South Simcoe)",
        plain_language_summary=(
            "Meals delivered in south Simcoe by CHATS, the York-based home-support agency. Adults "
            "with disabilities qualify at any age — the 55+ figure applies to the older-adult route, "
            "not to yours. A caregiver or family member is allowed to place the order on someone "
            "else's behalf, which matters more than it sounds. Orders must be in by noon on Monday "
            "for the following week."),
        jurisdiction="local_on", serves_municipalities=SOUTH_SIMCOE_5,
        administering_tier="region",
        administering_body="CHATS — Community & Home Assistance to Seniors",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "211 record, verbatim 2026-08-20: 'Older adults 55 years and older and adults with "
            "disabilities.' The disability limb carries no age floor. ⚠ CHATS' own Meals on Wheels "
            "page publishes NO eligibility gate whatsoever — this quote is directory-only and must "
            "be attributed as such."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Not published. CHATS' own page says only 'Applicable fees will be quoted during client "
            "registration process.' The directory adds 'Subsidies may be available based on a fee "
            "assessment and availability of funds' — say a subsidy MAY be assessed; do not promise "
            "one."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://chats.on.ca/in-home-services/meals-on-wheels/",
        amount_url="",
        eligibility_url="https://chats.on.ca/in-home-services/meals-on-wheels/",
        apply_url="https://chats.on.ca/in-home-services/meals-on-wheels/",
        contact_url="https://chats.on.ca/in-home-services/meals-on-wheels/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE SOURCE CONTRADICTS ITSELF ON CATCHMENT AND BOTH SIDES ARE NAMED HERE. The 211 "
            "record's eligibility prose says 'Residency Requirements: York Region and South Simcoe'; "
            "the SAME record's Service Area field says 'Simcoe County; York Region' — the whole "
            "county. CHATS' own page publishes no service area at all. This row carries the "
            "NARROWER prose claim, south Simcoe, because that is the one stated as a rule; a family "
            "in Midland or Collingwood should be told the wider claim exists and to ask. OPERATIONAL "
            "RULES, verbatim and hard: 'All orders must be received by 12:00 noon Monday to be "
            "delivered the following week' and 'Someone must be at home to receive meals.' WORTH "
            "CARRYING FOR CAREGIVERS, verbatim: 'Often caregivers/family members enter orders on "
            "behalf of clients.' CONTACT: 240 Edward St, Suite 1, Aurora L4G 3S9 · 905-713-6596 · "
            "toll-free 1-877-452-4287 · ordering mealsonwheels@chats.on.ca or voicemail "
            "905-713-3373 ext 7021. The 211 stamp is a registry stamp, not currency; currency rests "
            "on CHATS' own live page and its working registration flow."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_wheels4wheels_hsvct",
        name="Wheels 4 Wheels — Huronia Seniors' Volunteer Care Team (wheelchair-accessible transportation, North Simcoe)",
        short_name="Wheels 4 Wheels (HSVCT)",
        plain_language_summary=(
            "Volunteer-driven wheelchair-accessible rides around North Simcoe for people who cannot "
            "transfer out of a wheelchair or scooter into an ordinary vehicle. There is no age "
            "limit despite 'Seniors' in the name. Donations are accepted but not required. Book "
            "several days ahead — it depends on a volunteer being free."),
        jurisdiction="local_on", serves_municipalities="Penetanguishene|Midland|Tay|Tiny|Springwater",
        administering_tier="region",
        administering_body="Huronia Seniors' Volunteer Care Team (HSVCT)",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="physical_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Clients must be reliant on a wheelchair or scooter for mobility "
            "(unable to transfer to seat of regular transportation).' Indexed under 'Disabilities – "
            "Disability Related Transportation'. No age floor, despite the operator's name."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Verbatim: 'Donations accepted but not required.'",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://wheels4wheels5566.wixsite.com/hsvct",
        amount_url="",
        eligibility_url="https://wheels4wheels5566.wixsite.com/hsvct",
        apply_url="https://wheels4wheels5566.wixsite.com/hsvct",
        contact_url="https://wheels4wheels5566.wixsite.com/hsvct",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE ESCORT RULE IS NOT ABSOLUTE, AND TELLING A FAMILY IT IS SHUTS A DOOR THAT IS "
            "OPEN. Verbatim: 'For the safety of our clients and drivers, all clients must travel "
            "with an escort who is capable of meeting the needs of the client during the trip and at "
            "the destination. TO BE CONSIDERED FOR EXEMPTION FROM THIS POLICY, PLEASE CONTACT OUR "
            "DISPATCHER WELL IN ADVANCE OF YOUR TRAVEL DATE.' A client with no one to send should "
            "ask the dispatcher about an exemption. BOOKING REALITY, verbatim: 'We require at least "
            "a few days to arrange a volunteer driver, and our service operates on a first come, "
            "first served basis.' CATCHMENT, verbatim: 'Pickup includes Penetanguishene, Midland, "
            "Townships of Tay, Tiny, and Springwater. Destinations outside North Simcoe will be "
            "considered on a case by case basis depending on availability of drivers.' ⚠ DOMAIN "
            "CORRECTION: huroniaseniors.ca DOES NOT RESOLVE (DNS failure). The live site is the "
            "wixsite address above. CONTACT: 658 King St, Midland L4R 0H7 · (705) 526-5566 · "
            "w4wdispatch@gmail.com · online booking. Registered charity, first-party: 'Ontario "
            "Corporation 1193640; BN 88971 1966 RR0001', founded 1996 by volunteers of The Villa "
            "Care Centre, Midland. Footer © 2026, live booking link. NOTE ON FILING: this operator "
            "was carried on the shelf beside the three meals programmes, but it delivers RIDES, not "
            "meals — do not offer it as a meal service."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ PRIORITY 3 — A RESPITE ENTRY HIDING UNDER A /seniors/ URL ══════════════
    P(
        program_id="prog_simcoe_adult_day_program",
        name="Adult Day Program — County of Simcoe (Georgian Village, Penetanguishene and Elmvale)",
        short_name="Simcoe County Adult Day Program",
        plain_language_summary=(
            "Supervised daytime programming for adults 18 and over living at home with a cognitive "
            "disability, a physical disability, a chronic illness, a communication disability or "
            "social isolation — and the County's own stated goal for it is daytime RESPITE for "
            "families and caregivers. Three things to know before you get your hopes up: you cannot "
            "refer yourself, it costs $26.50 plus HST a day, and getting there is on you."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="County of Simcoe — Long Term Care and Seniors Services",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="18", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability|physical_disability|developmental_disability|sensory",
        diagnosis_gate_notes=(
            "Full eligibility list, verbatim 2026-08-20: 'Live at home and are having difficulty "
            "with daily living activities · Would benefit from a small group, social, recreational "
            "and supportive atmosphere · HAVE A COGNITIVE DISABILITY AND ARE ABLE TO COPE WITHIN A "
            "MORE GENERIC PROGRAMS · REQUIRE SERVICES RELATED TO PHYSICAL DISABILITY, CHRONIC "
            "ILLNESS OR CONDITION, DIMINISHED FUNCTIONAL AND/OR PHYSICAL IMPAIRMENT, COMMUNICATION "
            "DISABILITY AND SOCIAL ISOLATION · 18 YEARS OF AGE OR OLDER · Have a valid health card · "
            "Do not pose a risk to self or others.' And: 'Adult day programs offer supervised "
            "programming in a community setting for adults, including those with Dementia and "
            "physical disabilities.' (Sic on 'a more generic programs' — the County's own typo.)"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "It COSTS money, it does not pay money: $26.50 + HST per person per day when read on "
            "2026-08-20, lunch and an afternoon snack included, with bathing and showers on a "
            "fee-for-service basis. ⚠ THE MISSED-DAY RULE BITES, verbatim: attendees are 'required "
            "to notify the program 48 hours in advance or will be charged 1/2 program attendance fee "
            "for the missed day. No Shows will incur full program costs for missed day.' A family "
            "juggling hospital appointments needs to hear that before they book."),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://simcoe.ca/residents/seniors/adult-day-programs/",
        amount_url="https://simcoe.ca/residents/seniors/adult-day-programs/",
        eligibility_url="https://simcoe.ca/residents/seniors/adult-day-programs/",
        apply_url="",
        contact_url="https://simcoe.ca/residents/seniors/adult-day-programs/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ YOU CANNOT SELF-REFER, verbatim: 'Ontario Health at Home manages the wait list and "
            "referral process for Adult Day Programs.' The door is a care coordinator and there is a "
            "waitlist. Referral line 310-2222 (no area code) or 1-888-721-2222. ⚠ TRANSPORT IS ON "
            "YOU, verbatim: 'Transportation to the program is the responsibility of the attendee' — "
            "the page itself suggests Red Cross Transportation 705-721-3313 and Community Reach "
            "Transportation 705-528-6999. TWO SITES: Georgian Village, 101 Thompsons Road, "
            "Penetanguishene L9M 0V3, (705) 549-6277, Mon–Fri 9 a.m.–4 p.m.; and 17 Allenwood Drive, "
            "Elmvale L0L 1P0, (705) 322-4786, Mon–Thu 9 a.m.–3 p.m., running 'since 1991'. ⚠ GRAIN: "
            "no catchment statement is published on the page — the referral gate is the real "
            "boundary, and both sites sit in the north of the county, so a Bradford or Alliston "
            "family should ask the care coordinator what is reachable rather than assume this one "
            "is. THIS IS SIMULTANEOUSLY A RESPITE ENTRY: the page's own stated goal is 'to provide "
            "daytime respite, support and education for families and caregivers'. It sits under a "
            "/residents/seniors/ URL where nothing disability-shaped would ever look — which is "
            "exactly why a caregiver will not find it alone. Funding: 'The Adult Day Program is "
            "funded in part by the Ontario Ministry of Long-Term Care.'"),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ PRIORITY 4 — THE INDIGENOUS BLOCK ══════════════
    # Two things here exist nowhere else in Layer 1: verbatim IEP and special-education-placement
    # advocacy, and appeals-filing on a family's behalf. And there are TWO independent Jordan's
    # Principle front doors into Simcoe — model both, not one.
    P(
        program_id="prog_dbcfs_education_liaison",
        name="Education Liaison — Dnaagdawenmag Binnoojiiyag Child & Family Services",
        short_name="Binnoojiiyag Education Liaison",
        plain_language_summary=(
            "Someone who comes to the school meeting with you. The Education Liaison advocates on "
            "specialized classroom placements, modified days, accommodations and understanding an "
            "IEP, and helps you understand what the board's professionals have just told you. "
            "Nothing else in this landscape does that. It is for the families of the agency's member "
            "communities, and it is delivered from five offices inside Simcoe. 1-844-523-2237."),
        jurisdiction="local_on", serves_municipalities="Barrie|Midland|Tiny|Ramara",
        administering_tier="region",
        administering_body="Dnaagdawenmag Binnoojiiyag Child & Family Services",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "What the liaison does, verbatim 2026-08-20: 'We advocate in SPECIALIZED CLASSROOM "
            "PLACEMENTS, alternative learning opportunities, increasing or decreasing MODIFIED DAYS, "
            "visuals, data tracking, MODIFICATIONS, UNDERSTANDING AN INDIVIDUAL EDUCATION PLAN "
            "(IEP), relationship building, educating the school on the barriers our youth may be "
            "facing, TRANSITION PLANNING, ATTENDING SCHOOL MEETINGS, and ensuring the youth and "
            "family understand the information given by school board professionals.' The gate is "
            "community membership, not diagnosis — this is an Indigenous child-well-being agency and "
            "the service is for its member communities' families. A non-Indigenous family in Barrie "
            "is not the audience."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Cost is not published — say so rather than assuming a funded agency means free.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.binnoojiiyag.ca/service/education-liason/",
        amount_url="",
        eligibility_url="https://www.binnoojiiyag.ca/service/education-liason/",
        apply_url="https://www.binnoojiiyag.ca/contact/",
        contact_url="https://www.binnoojiiyag.ca/contact/local-offices/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "FIVE OFFICES INSIDE THE SIMCOE SERVICE AREA, all verified 2026-08-20: Barrie, 64 Cedar "
            "Pointe Drive, Unit 1405, L4N 5R7 · Midland, 175 Yonge St., L4R 2A7 · Beausoleil First "
            "Nation, 9 Zhingwak Miikan, Christian Island L9M 0A9 · Cedar Point, 3 Dock Lane, "
            "Christian Island (Cedar Point) L9M 0W5 · Rama First Nation, 6036 Rama Road, Suite 300, "
            "L3V 6H6. Member communities named on the agency's own page: Beausoleil First Nation and "
            "Chippewas of Rama First Nation (alongside Hiawatha and Alderville). CONTACT: "
            "1-844-523-2237 · info@binnoojiiyag.ca · Mon–Fri 8:30 a.m.–4:30 p.m. · head office 517 "
            "Hiawatha Line, Hiawatha K9J 0E6. ⚠ URL NOTE: the slug is misspelled at source "
            "('education-liason') — it is correct as typed. The dead domains dnaagdawenmag.ca and "
            "dbcfs.ca are not the agency's. CURRENCY: first-party WordPress modification stamps of "
            "2026-08-17, 2026-07-16 and 2026-07-08; footer © 2026."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_dbcfs_jordans_principle",
        name="Jordan's Principle and Post-Majority Care — Dnaagdawenmag Binnoojiiyag Child & Family Services",
        short_name="Binnoojiiyag Jordan's Principle",
        plain_language_summary=(
            "Their Opportunities & Funding Specialists can act as your AUTHORIZED REPRESENTATIVE for "
            "Jordan's Principle — they research what funding exists, prepare and submit the request, "
            "help you access what is approved, and FILE THE APPEAL IF IT IS DENIED. Appeals-filing "
            "on a family's behalf is not carried anywhere else in this landscape, for any programme. "
            "1-844-523-2237."),
        jurisdiction="local_on", serves_municipalities="Barrie|Midland|Tiny|Ramara",
        administering_tier="region",
        administering_body="Dnaagdawenmag Binnoojiiyag Child & Family Services",
        program_type="service_eligibility_gateway", acquisition_model="gateway",
        age_min="", age_max="", gateway_program_id="", is_gateway="true",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Our OPPORTUNITIES & FUNDING SPECIALISTS CAN ACT AS AUTHORIZED "
            "REPRESENTATIVES to help in the following ways: Research applicable funding for First "
            "nations, Inuit and Métis children, youth and families; Prepare and submit requests; "
            "Access approved products, services and supports; and SUBMIT APPEALS WHEN REQUESTS ARE "
            "DENIED.' Jordan's Principle itself 'applies to all First Nations children whether they "
            "live on or off-reserve'. The page's own framing of the disability origin: 'Jordan River "
            "Anderson was born in 1999 with multiple disabilities and stayed in the hospital from "
            "birth.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Cost of the support service is not published. Jordan's Principle funding itself is determined by Indigenous Services Canada, request by request.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.binnoojiiyag.ca/service/jordans-principle-and-post-majority-care/",
        amount_url="",
        eligibility_url="https://www.binnoojiiyag.ca/service/jordans-principle-and-post-majority-care/",
        apply_url="https://www.binnoojiiyag.ca/contact/",
        contact_url="https://www.binnoojiiyag.ca/contact/local-offices/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THIS IS THE SECOND OF TWO INDEPENDENT JORDAN'S PRINCIPLE FRONT DOORS INTO SIMCOE. The "
            "other is Beausoleil First Nation's own Jordan's Principle Navigator, on Christian "
            "Island. Model two doors, not one: an agency route and a community route, and a family "
            "may be eligible through either. Carry the appeals function precisely — they act as "
            "authorized representative, prepare and submit, and appeal denials; they do not decide. "
            "Same five Simcoe offices and same contact as the Education Liaison row: 1-844-523-2237 "
            "· info@binnoojiiyag.ca. Currency as that row: WordPress modified 2026-08-17, © 2026."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_bfn_jordans_principle_navigator",
        name="Jordan's Principle Navigator — Beausoleil First Nation (Christian Island / Chimnissing)",
        short_name="Beausoleil FN Jordan's Principle Navigator",
        plain_language_summary=(
            "Beausoleil First Nation's own Navigator will explain the Jordan's Principle process, "
            "help you gather the supporting information, submit the application and connect you with "
            "providers. Areas covered include special education, medical equipment, recreational "
            "therapy, mental health and cultural supports. Jordan's Principle applies to all First "
            "Nations children whether they live on reserve or off. The Navigator submits — Indigenous "
            "Services Canada decides."),
        jurisdiction="local_on", serves_municipalities="Tiny",
        administering_tier="region",
        administering_body="Beausoleil First Nation",
        program_type="service_eligibility_gateway", acquisition_model="gateway",
        age_min="", age_max="", gateway_program_id="", is_gateway="true",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'The Navigators' role is to help identify barriers and bridge any "
            "gaps when it comes to accessing services, supports, and acquiring products that meet "
            "the needs of our younger generations. I work with individuals and/or families who have "
            "Education, Health and Social related requests… AREAS COVERED INCLUDE: MENTAL HEALTH · "
            "CULTURAL PRODUCTS, SUPPORTS AND SERVICES · SPECIAL EDUCATION · RECREATIONAL THERAPY · "
            "MEDICAL EQUIPMENT · and more…' And: it 'applies to all First Nations children whether "
            "they live on or off-reserve'."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No amount is published; each Jordan's Principle request is decided on its own facts.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.chimnissing.ca/jp.html",
        amount_url="",
        eligibility_url="https://www.chimnissing.ca/jp.html",
        apply_url="https://www.chimnissing.ca/jp.html",
        contact_url="https://www.chimnissing.ca/jp.html",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE OUTCOME IS NOT THE NAVIGATOR'S TO GIVE, verbatim: 'Every situation is different, "
            "and ALL REQUESTS ARE EVALUATED BY INDIGENOUS SERVICES CANADA ON A CASE-BY-CASE BASIS.' "
            "Never let a family hear a promise here. What she does do is substantial and should be "
            "named: 'explain the application process, compile supporting information, submit "
            "applications, connect families with appropriate service providers.' FEDERAL BACKSTOP "
            "published on the same page: JORDAN'S PRINCIPLE CALL CENTRE 1-855-JP-CHILD "
            "(1-855-572-4453) — use it if the local post is vacant. CONTACT as published: Jordan's "
            "Principle Navigator, Christian Island · rebecca.monague@bfhc.ca · 705-247-2955. ⚠ "
            "CONFIRM THE NAMED INCUMBENT BEFORE PUTTING A PERSON'S NAME IN FRONT OF A FAMILY: the "
            "band's site is demonstrably current (notices dated August 11 and August 19, 2026, a "
            "2026 ferry schedule) but THIS page carries '© 2024' and the line 'More information "
            "coming soon!'. The band administration is unquestionably operating; the page is not "
            "independently dated. Route to the role and the email, and to the federal call centre. "
            "GEOGRAPHY: Christian Island / Chimnissing sits in the Township of Tiny. This is the "
            "FIRST of the two Jordan's Principle doors into Simcoe — Dnaagdawenmag Binnoojiiyag is "
            "the second."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_mno_community_support_services_simcoe",
        name="Community Support Services Program — Métis Nation of Ontario (Midland)",
        short_name="MNO Community Support Services (Midland)",
        plain_language_summary=(
            "MNO's Community Support Services coordinators will sit with you and FILL OUT THE FORMS "
            "— ODSP forms are named specifically — and they advocate on your behalf to get the "
            "service. They also make referrals for respite care and friendly visiting, for the "
            "caregiver as much as the person cared for. And it is open to all Indigenous people, not "
            "only Métis. Under 65, the route in is the 'chronically ill' limb."),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Métis Nation of Ontario (Georgian Bay Métis Council, Midland)",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "⚠ WIDER THAN 'MÉTIS', verbatim 2026-08-20: 'The CSS Program is available to all "
            "Indigenous people who wish to access our services.' ⚠ AND NARROWER THAN 'DISABILITY': "
            "the programme's stated focus is 'to help people who are ELDERLY AND/OR CHRONICALLY ILL "
            "and who may be experiencing isolation or are having difficulty managing their disease "
            "or dealing with a terminal illness.' For someone under 65 the route in is the "
            "'and/or chronically ill' limb — do not oversell it as a general disability service. MNO "
            "runs a separate Aging at Home programme for the 65+ stream."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Fees are not published.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.metisnation.org/programs-and-services/healing-wellness/community-support-services-program/",
        amount_url="",
        eligibility_url="https://www.metisnation.org/programs-and-services/healing-wellness/community-support-services-program/",
        apply_url="",
        contact_url="https://www.metisnation.org/community-councils/council-contacts/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "THE WEDGE-RELEVANT SENTENCE, VERBATIM: 'CSS Coordinators can also provide support with "
            "FILLING OUT FORMS, applying for Old Age Security, the Guarantee Income Supplement, ODSP "
            "FORMS, and other such needs. CSS COORDINATORS ARE THERE TO ADVOCATE ON THEIR CLIENT'S "
            "BEHALF to help get them the services they need.' CAREGIVER STREAM, verbatim: 'we "
            "provide REFERRALS FOR RESPITE CARE and friendly visits to help reduce isolation for "
            "both clients and caregivers', plus bereavement support and help with death-benefit "
            "applications. ⚠ THE MEDICAL-TRANSPORT DOCUMENTATION RULE WILL OTHERWISE FAIL A FAMILY "
            "AT THE DOOR, verbatim: 'clients will need to provide PROOF OF APPOINTMENT AND "
            "ATTENDANCE in the form of a prescription copy, stamped appointment card, doctor's note, "
            "discharge papers, or admittance bracelet.' Tell them to bring it, not to discover it. "
            "CONTACT: Community Support Services Supervisor, 437-449-3112, "
            "caitlynm@metisnation.org · MNO 1-800-263-4889 · Georgian Bay Métis Council, 845 King "
            "Street Unit 10, Midland L4R 0B7. CORROBORATION: SMDHU's Healthy Babies Healthy Children "
            "page, footer dated August 5, 2026, independently names 'Metis Nation of Ontario Offices "
            "in Barrie and Midland, servicing Simcoe County and Muskoka, OneMNO: 1-800-263-4889 ext. "
            "7' — dated, government-published evidence that the Midland office is delivering. Note "
            "the register's /community-council-contacts/ path is a 404; the working path is "
            "/community-councils/council-contacts/."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
