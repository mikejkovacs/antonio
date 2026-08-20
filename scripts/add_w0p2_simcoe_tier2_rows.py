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
  S259  Learning Disabilities Association of York-Simcoe (LDAYS) — ships as a DEPTH EDIT in the
        companion script, not as a new row: loc_ldays is already carried (from York onboarding)
  S264  York-Simcoe Brain Injury Services (Barrie)
  S292  Special Olympics South Simcoe
  S293  Special Olympics Orillia
  S297  CMHA Simcoe County — justice-facing streams
  S309  Challenger Baseball — Barrie Minor Baseball
  S310  Georgian College CICE (Barrie campus)
  S311  Wasaga Beach Transit — free fare for CNIB cardholders
  —     Wasaga Beach Transit — support person free travel (in no candidate record)
  —     Midland/Penetanguishene Accessible Transit + Transportation Linking Communities
  S062  Kerry's Place Autism Services — Simcoe depth — also a DEPTH EDIT in the companion script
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

COMPANION: scripts/apply_w0p2_simcoe_tier2_edits.py carries the two shelf items that land on rows
we already have (S062 Kerry's Place, S259 LDAYS) rather than as new rows.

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
            "Free home delivery of library books and audiobooks in Barrie — and one of "
            "the very few services here written for the CAREGIVER: you qualify if caring "
            "for a disabled or critically ill person keeps you at home. No age condition. "
            "You need a Barrie library card, and deliveries depend on volunteers being "
            "available."
        ),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="Barrie Public Library",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Six alternative conditions, any ONE of which qualifies, verbatim: 'not able "
            "to leave their home address or senior's residence without assistance · "
            "confined to their home due to temporary immobilization because of accident, "
            "illness, or surgery · confined to their home seasonally · the parents of "
            "multiples · THEY ARE THE PRIMARY CAREGIVER OF A DISABLED OR A CRITICALLY ILL "
            "INDIVIDUAL, AND ARE THEREFORE UNABLE TO LEAVE THEIR HOME · physically unable "
            "to choose and/or transport library materials.' No age condition appears in "
            "the list."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free. The library is fine-free — 'we no longer have late fees'.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.barrielibrary.ca/services/visiting-library-service",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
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
        eligibility_url="",
        apply_url="",
        contact_url="",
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
        eligibility_url="",
        apply_url="",
        contact_url="",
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
            "The only bookable sensory ROOM in the Simcoe area — everything else here is "
            "a portable kit. Book a 45-minute slot at the Lakeshore branch on a Friday or "
            "Saturday and choose a calm or a stimulating set-up. A child 17 or under, or "
            "a dependent adult, needs an adult in the room throughout; library staff do "
            "not supervise."
        ),
        jurisdiction="local_on", serves_municipalities="Innisfil",
        administering_tier="single_tier",
        administering_body="Innisfil ideaLAB & Library",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="autism|any",
        diagnosis_gate_notes=(
            "Verbatim: 'The sensory space… aims to provide a comfortable and inclusive "
            "environment for individuals with sensory sensitivities or disabilities… Its "
            "primary goal is to serve those seeking access to equipment for therapeutic "
            "reasons; HOWEVER, LIBRARY STAFF ARE NOT QUALIFIED THERAPISTS AND CANNOT "
            "OFFER ADVICE OR RECOMMEND SPECIFIC EQUIPMENT OR ACTIVITIES.' Nobody should "
            "arrive expecting therapy."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No fee is published; a library card number is required to book.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.innisfilidealab.ca/sensory-room/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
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
        eligibility_url="",
        apply_url="",
        contact_url="",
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
        name=(
            "Sensory Support Kit, Reader Pens and Light Therapy Lamps — Bradford WG "
            "Public Library"
        ),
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
            "No gate — a library card is the only condition. Verbatim: 'Designed in "
            "partnership with Autism Canada, the Sensory Support Kit helps individuals "
            "self-regulate in overwhelming or stimulating environments like restaurants, "
            "shopping centers, or community events… Helps prevent sensory meltdowns or "
            "shutdowns.' The Reader Pen 'reads printed text aloud in English, Spanish, or "
            "French… ideal for… anyone with reading difficulties like dyslexia.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free with a library card.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://bradford.library.on.ca/iguana/www.main.cls?surl=accessibility",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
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
            "Hot and frozen meals delivered at home across the northern part of Simcoe "
            "County. The part most families miss: you do not have to be 65. A mental "
            "health or developmental disability is a route in on its own, with no age "
            "floor. You do have to live north of Highway 89. Call 705-721-3313 and press "
            "2 for hot meals, 3 for frozen."
        ),
        jurisdiction="local_on", serves_municipalities=NSM_15,
        administering_tier="region",
        administering_body="Canadian Red Cross — Simcoe Muskoka Branch",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="mental_health|developmental_disability|physical_disability",
        diagnosis_gate_notes=(
            "Five alternative routes, verbatim from the 211 record: 'Individuals 65 years "
            "and older OR a person convalescing from hospital OR terminally or "
            "chronically ill OR MENTAL HEALTH OR DEVELOPMENTAL DISABILITY OR Indigenous "
            "Individuals 55 years and older.' THE DISABILITY ROUTE CARRIES NO AGE FLOOR. "
            "⚠ This and the residency rule live ONLY in the 211 listing — attribute them "
            "to the directory, not to Red Cross."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Price is not published anywhere — the 211 record says only 'Price varies depending on area'. Ask when you call; do not quote a figure.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.redcross.ca/in-your-community/ontario/find-a-branch/simcoe-muskoka-branch/simcoe-muskoka-branch-meals-on-wheels",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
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
            "Hot and frozen meals delivered in Orillia and the townships around it. Read "
            "the gate before planning around it: this one is for seniors and adults with "
            "a PHYSICAL disability. A cognitive or developmental disability is not a "
            "stated route in here — the Red Cross programme north of Highway 89 is. "
            "705-325-7861, answered 24/7."
        ),
        jurisdiction="local_on", serves_municipalities="Orillia|Oro-Medonte|Ramara|Severn",
        administering_tier="region",
        administering_body="Helping Hands Orillia",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="physical_disability",
        diagnosis_gate_notes=(
            "211 record, verbatim: 'Seniors or individuals living with physical "
            "disabilities.' Corroborated first-party: 'We provide services that help keep "
            "seniors and adults with physical disabilities healthy and independent at "
            "home.' ⚠ THE GATE IS PHYSICAL DISABILITY — not cognitive, not developmental. "
            "Both sources agree."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Fees are not published. The site says only 'Our services are subsidized by government funding' — do not imply free.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.helpinghandsorillia.ca/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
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
        name=(
            "Meals on Wheels — CHATS (South Simcoe)"
        ),
        short_name="CHATS Meals on Wheels (South Simcoe)",
        plain_language_summary=(
            "Meals delivered in south Simcoe by CHATS, the York-based home-support "
            "agency. Adults with disabilities qualify at any age — the 55+ figure applies "
            "to the older-adult route, not yours. A caregiver may place the order on "
            "someone else's behalf. Orders must be in by noon on Monday for the following "
            "week."
        ),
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
            "Not published. CHATS' own page says only 'Applicable fees will be quoted "
            "during client registration process.' The directory adds that a subsidy 'may "
            "be available based on a fee assessment and availability of funds' — say it "
            "MAY be assessed; do not promise one."
        ),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://chats.on.ca/in-home-services/meals-on-wheels/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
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
        name=(
            "Wheels 4 Wheels — wheelchair-accessible transportation, North Simcoe (HSVCT)"
        ),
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
        eligibility_url="",
        apply_url="",
        contact_url="",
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
        name=(
            "Adult Day Program — County of Simcoe (Penetanguishene and Elmvale)"
        ),
        short_name="Simcoe County Adult Day Program",
        plain_language_summary=(
            "Supervised daytime programming for adults 18+ living at home with a "
            "cognitive or physical disability, chronic illness, communication disability "
            "or social isolation — and the County's stated goal for it is daytime RESPITE "
            "for families. You cannot self-refer, it costs $26.50 plus HST a day, and "
            "getting there is on you."
        ),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="County of Simcoe — Long Term Care and Seniors Services",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="18", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability|physical_disability|developmental_disability|sensory",
        diagnosis_gate_notes=(
            "Full eligibility list, verbatim [sic]: 'Live at home and are having "
            "difficulty with daily living activities · Would benefit from a small group, "
            "social, recreational and supportive atmosphere · HAVE A COGNITIVE DISABILITY "
            "AND ARE ABLE TO COPE WITHIN A MORE GENERIC PROGRAMS · REQUIRE SERVICES "
            "RELATED TO PHYSICAL DISABILITY, CHRONIC ILLNESS OR CONDITION, DIMINISHED "
            "FUNCTIONAL AND/OR PHYSICAL IMPAIRMENT, COMMUNICATION DISABILITY AND SOCIAL "
            "ISOLATION · 18 YEARS OF AGE OR OLDER.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "It costs money, it does not pay money: $26.50 + HST per person per day when "
            "read 2026-08-20, lunch and a snack included. ⚠ THE MISSED-DAY RULE BITES, "
            "verbatim: 'notify the program 48 hours in advance or will be charged 1/2 "
            "program attendance fee… No Shows will incur full program costs.'"
        ),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://simcoe.ca/residents/seniors/adult-day-programs/",
        amount_url="https://simcoe.ca/residents/seniors/adult-day-programs/",
        eligibility_url="",
        apply_url="",
        contact_url="",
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
            "Someone who comes to the school meeting with you. The Education Liaison "
            "advocates on specialized classroom placements, modified days, accommodations "
            "and understanding an IEP. Nothing else in this landscape does that. For the "
            "families of the agency's member communities, from five offices inside "
            "Simcoe. 1-844-523-2237."
        ),
        jurisdiction="local_on", serves_municipalities="Barrie|Midland|Tiny|Ramara",
        administering_tier="region",
        administering_body="Dnaagdawenmag Binnoojiiyag Child & Family Services",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "What the liaison does, verbatim: 'We advocate in SPECIALIZED CLASSROOM "
            "PLACEMENTS, alternative learning opportunities, increasing or decreasing "
            "MODIFIED DAYS, visuals, data tracking, MODIFICATIONS, UNDERSTANDING AN "
            "INDIVIDUAL EDUCATION PLAN (IEP), relationship building, TRANSITION PLANNING, "
            "ATTENDING SCHOOL MEETINGS…' The gate is community membership, not diagnosis."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Cost is not published — say so rather than assuming a funded agency means free.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.binnoojiiyag.ca/service/education-liason/",
        amount_url="",
        eligibility_url="",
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
        name=(
            "Jordan's Principle and Post-Majority Care — Dnaagdawenmag Binnoojiiyag"
        ),
        short_name="Binnoojiiyag Jordan's Principle",
        plain_language_summary=(
            "Their Opportunities & Funding Specialists can act as your AUTHORIZED "
            "REPRESENTATIVE for Jordan's Principle — researching the funding, preparing "
            "and submitting the request, and FILING THE APPEAL IF IT IS DENIED. Appeals- "
            "filing on a family's behalf is not carried anywhere else in this landscape, "
            "for any programme."
        ),
        jurisdiction="local_on", serves_municipalities="Barrie|Midland|Tiny|Ramara",
        administering_tier="region",
        administering_body="Dnaagdawenmag Binnoojiiyag Child & Family Services",
        program_type="service_eligibility_gateway", acquisition_model="gateway",
        age_min="", age_max="", gateway_program_id="", is_gateway="true",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'Our OPPORTUNITIES & FUNDING SPECIALISTS CAN ACT AS AUTHORIZED "
            "REPRESENTATIVES to help in the following ways: Research applicable funding "
            "for First nations, Inuit and Métis children, youth and families; Prepare and "
            "submit requests; Access approved products, services and supports; and SUBMIT "
            "APPEALS WHEN REQUESTS ARE DENIED.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Cost of the support service is not published. Jordan's Principle funding itself is determined by Indigenous Services Canada, request by request.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.binnoojiiyag.ca/service/jordans-principle-and-post-majority-care/",
        amount_url="",
        eligibility_url="",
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
        name=(
            "Jordan's Principle Navigator — Beausoleil First Nation (Christian Island)"
        ),
        short_name="Beausoleil FN Jordan's Principle Navigator",
        plain_language_summary=(
            "Beausoleil First Nation's own Navigator explains the Jordan's Principle "
            "process, gathers the supporting information, submits the application and "
            "connects families with providers — special education, medical equipment, "
            "recreational therapy, mental health and cultural supports, on reserve or "
            "off. She submits; Indigenous Services Canada decides."
        ),
        jurisdiction="local_on", serves_municipalities="Tiny",
        administering_tier="region",
        administering_body="Beausoleil First Nation",
        program_type="service_eligibility_gateway", acquisition_model="gateway",
        age_min="", age_max="", gateway_program_id="", is_gateway="true",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'The Navigators' role is to help identify barriers and bridge any "
            "gaps when it comes to accessing services, supports, and acquiring products "
            "that meet the needs of our younger generations… AREAS COVERED INCLUDE: "
            "MENTAL HEALTH · CULTURAL PRODUCTS, SUPPORTS AND SERVICES · SPECIAL EDUCATION "
            "· RECREATIONAL THERAPY · MEDICAL EQUIPMENT · and more…'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No amount is published; each Jordan's Principle request is decided on its own facts.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.chimnissing.ca/jp.html",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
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
            "MNO's Community Support Services coordinators will sit with you and FILL OUT "
            "THE FORMS — ODSP forms are named specifically — and advocate on your behalf. "
            "They also refer for respite care and friendly visiting, for the caregiver as "
            "much as the person cared for. Open to all Indigenous people, not only Métis."
        ),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Métis Nation of Ontario (Georgian Bay Métis Council, Midland)",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "⚠ WIDER THAN 'MÉTIS', verbatim: 'The CSS Program is available to all "
            "Indigenous people who wish to access our services.' ⚠ AND NARROWER THAN "
            "'DISABILITY': the stated focus is people 'who are ELDERLY AND/OR CHRONICALLY "
            "ILL and who may be experiencing isolation or are having difficulty managing "
            "their disease or dealing with a terminal illness.' Under 65 the route in is "
            "the chronically-ill limb."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Fees are not published.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.metisnation.org/programs-and-services/healing-wellness/community-support-services-program/",
        amount_url="",
        eligibility_url="",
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

    # ══════════ PRIORITY 5 — THE MUNICIPAL INCLUSION SET: EIGHT TOWNS, EIGHT DIFFERENT DEALS ══════════
    # ⚠ THE STANDING RULE FOR THIS WHOLE BLOCK. The terms are NOT equivalent town to town, so these
    # are separate rows on purpose and none of them may be generalised. Four different models sit
    # inside 40 km of each other: Barrie employs 1:1 inclusion staff for a fee; Orillia supplies a
    # free camp Buddy but will NOT arrange a support worker for anything else; Springwater and
    # Bradford's free tier depend on someone the family or a volunteer pool brings; New Tecumseth
    # caps its facilitator at two weeks for residents only. A caregiver told "Simcoe towns run
    # inclusion programmes" is misled about who supplies the worker, what it costs and how long it
    # lasts. See int_simcoe_inclusion_support_not_equivalent below.
    P(
        program_id="prog_barrie_partners_in_recreation",
        name="Partners in Recreation — support person admitted free (City of Barrie)",
        short_name="Barrie Partners in Recreation",
        plain_language_summary=(
            "Barrie admits a support person to a City recreation programme at no extra "
            "cost — but only if you do a separate thing first. They must be registered "
            "into 'Partners in Recreation' for that session and named to Inclusion "
            "Services BEFORE it starts, and be at least 16."
        ),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="City of Barrie — Community & Recreation, Inclusion Services",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'The City of Barrie welcomes support persons in our programs at no "
            "additional cost… Must be at least 16 years of age.' The gate on the participant is the "
            "same disability framing the City uses across Inclusion Services; the 16-year floor is "
            "on the SUPPORT PERSON, not on the participant."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="The support person's admission is free; the participant still pays the normal programme fee.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services/inclusion",
        amount_url="",
        eligibility_url="",
        apply_url="https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services",
        contact_url="https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE DISCRETE ACT A CAREGIVER WILL OTHERWISE MISS: the support person must be "
            "SEPARATELY REGISTERED into 'Partners in Recreation' for the applicable session and "
            "named to Inclusion Services before the programme starts. This is not automatic and it "
            "is not the same as registering the participant. Registration is done per session — the "
            "City's own worked example on the page names the Winter 2026 session, so treat it as a "
            "per-term act rather than a one-off. Inclusion.Services@barrie.ca. DISTINCT FROM "
            "prog_barrie_attendant_card, which is TRANSIT-only, and carried today only inside "
            "prog_barrie_inclusion_services.notes, where a family will not find it. CONTRAST THAT "
            "DECIDES A FAMILY'S PLAN: Barrie employs 1:1 inclusion staff for a fee AND admits your "
            "own support person free; Orillia will not arrange a worker at all."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_barrie_specialized_transit",
        name="Barrie Specialized Transit (door-to-door accessible transit)",
        short_name="Barrie Specialized Transit",
        plain_language_summary=(
            "Door-to-door shared rides inside Barrie for people who cannot use the "
            "regular bus because of a disability — permanent, temporary or conditional "
            "registration. One attendant travels free and must be 12 or older. Combined "
            "passenger-and-device weight can be up to 800 lbs here; the County's LINX "
            "PLUS+ stops at 600."
        ),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="City of Barrie — Barrie Transit",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'Specialized Transit is a door-to-door shared ride accessible "
            "public transit service intended for persons unable to use Barrie Transit's "
            "conventional accessible fixed-route system due to a disability', 'available "
            "on an unconditional (permanent), temporary or conditional basis, depending "
            "on eligibility.' Catchment quoted: 'within the City of Barrie limits' — this "
            "does not stand for the county."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Fares are the Barrie Transit fares; a CNIB cardholder rides free, and one attendant travels at no cost.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.barrie.ca/services-payments/transportation-parking/barrie-transit/specialized-transit",
        amount_url="https://www.barrie.ca/services-payments/transportation-parking/barrie-transit/fares-passes",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "OPERATIONAL RULES, VERBATIM: 'An Attendant must be 12 years of age or older and capable "
            "to meeting all your needs. A REGISTERED CLIENT CANNOT ACT AS AN ATTENDANT FOR ANOTHER "
            "REGISTERED CLIENT. One Attendant is permitted to travel at no cost.' And: 'the combined "
            "weight of the passenger and their assistive device must not exceed 800 lbs.' ⚑ THE "
            "DEVICE-LIMIT DIVERGENCE IS REAL AND MATERIAL: Barrie 800 lbs, County LINX PLUS+ 600 lbs "
            "— both confirmed in live bodies on 2026-08-20. A family whose combined weight falls "
            "between the two figures can use Barrie's service and NOT the County's. That is the kind "
            "of thing nobody tells you until you are at the kerb. CONTACT: 705-792-5033 press 1; "
            "automated booking line 705-737-6949; ServiceBarrie@barrie.ca; 705-726-4242. Live online "
            "booking portal. Currency: the linked fare table carries current 2026 prices and cites a "
            "Council decision of June 10, 2026."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_barrie_transit_cnib_free",
        name="Barrie Transit — free fare for CNIB cardholders",
        short_name="Barrie Transit CNIB free fare",
        plain_language_summary=(
            "A valid CNIB card rides free on Barrie Transit — and not only on the regular buses: it "
            "covers Transit ON Demand and Specialized Transit too. There is nothing to apply for. "
            "Show the card."),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="City of Barrie — Barrie Transit",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="sensory",
        diagnosis_gate_notes=(
            "The fare table row, verbatim 2026-08-20: 'Visually impaired (valid CNIB card required) "
            "| FREE'. A CREDENTIAL GATE, NOT AN APPLICATION — the CNIB card is the whole test. Scope "
            "stated on the same page: 'The below fares, passes and ride cards apply to fixed routes, "
            "Transit ON Demand, and Specialized Transit services.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free travel. Barrie adult fares sit on the same published table if you need to size what is being waived.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.barrie.ca/services-payments/transportation-parking/barrie-transit/fares-passes",
        amount_url="https://www.barrie.ca/services-payments/transportation-parking/barrie-transit/fares-passes",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "THIRD OF THREE CNIB-FREE SYSTEMS IN THE SIMCOE SERVICE AREA, alongside Orillia Transit "
            "(carried in prog_orillia_transit_accessible_fares) and Wasaga Beach Transit. If a "
            "family moves between these towns the credential keeps working; outside them it does "
            "not, and no county-wide CNIB rule was found. ServiceBarrie@barrie.ca · 705-726-4242. "
            "Currency: the same table carries 2026 prices and the June 10, 2026 Council motion."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_orillia_day_camp_buddy",
        name="Day Camp Buddy Program — City of Orillia",
        short_name="Orillia Day Camp Buddy Program",
        plain_language_summary=(
            "Orillia will put a one-to-one Buddy alongside a child who needs extra help to manage a "
            "City day camp. The benefit test is unusually broad and worth reading out loud — it "
            "includes anxiety and social difficulty in new places, not only physical or "
            "developmental disability. camps@orillia.ca · 705-325-4386."),
        jurisdiction="local_on", serves_municipalities="Orillia",
        administering_tier="single_tier",
        administering_body="City of Orillia — Parks, Recreation and Culture",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Six-clause benefit test, verbatim: 'A child may benefit from a Buddy if "
            "they: Have PHYSICAL, VISUAL, HEARING, DEVELOPMENTAL, OR INTELLECTUAL "
            "CHALLENGES. Require extra support to participate in group activities. "
            "Receive assistance at school or from a community agency. EXPERIENCE ANXIETY "
            "OR SOCIAL CHALLENGES IN NEW ENVIRONMENTS. Need help staying engaged, "
            "following instructions, or managing emotions in a group setting.' No "
            "diagnosis is required by any clause."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "⚠ NO FAMILY FEE IS PUBLISHED AND NONE IS ASSERTED. The '$400 sponsors one "
            "child at camp' line is DONATION framing, not a price — do not read a fee out "
            "of it, and do not say it is free either. Ask when you register. On the phone "
            "ledger."
        ),
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.orilliarec.ca/recreation-and-culture/programs-leagues-and-camps/camps/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "ROUTE: a Participant Intake Form on the camps page, plus a Parent Handbook the City "
            "requires be signed off on the first day. camps@orillia.ca · recreation@orillia.ca · "
            "705-325-4386 · 255 West Street South. ⚑ THE ASYMMETRY THAT DECIDES WHICH ORILLIA DOOR A "
            "FAMILY USES: the Buddy Program is the route for a family that does NOT already have a "
            "support worker. Orillia's other provision — external support persons attend free — only "
            "helps a family that already has one, because the City states plainly that it does not "
            "arrange workers. Two doors, two different situations; do not offer one for the other."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_orillia_external_support_person",
        name="External support persons attend free — City of Orillia recreation",
        short_name="Orillia external support person free",
        plain_language_summary=(
            "If you already have a support worker they can come with you to any Orillia "
            "programme or facility free. But THE CITY DOES NOT ARRANGE THE WORKER. Before "
            "the programme starts they need a Police Record Check with Vulnerable Sector "
            "Screening from the last 12 months and a completed Mediator Support Form."
        ),
        jurisdiction="local_on", serves_municipalities="Orillia",
        administering_tier="single_tier",
        administering_body="City of Orillia — Parks, Recreation and Culture",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'Individuals may attend any of our programs or facilities with "
            "their own external support person or personal mediator that is arranged by "
            "the participant. THE CITY OF ORILLIA DOES NOT ARRANGE EXTERNAL SUPPORT "
            "WORKERS. The support person/facilitator will not be charged any additional "
            "fees.' Gates: a Vulnerable Sector Police Record Check 'within 12 months', "
            "and 'The Mediator Support Form must be completed prior to the participant "
            "starting the program.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="The support person is admitted at no additional fee; the participant pays the ordinary programme fee.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.orilliarec.ca/recreation-and-culture/programs-leagues-and-camps/camps/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚑ THE ASYMMETRY IS THE POINT OF THIS ROW. Orillia will not supply a worker; Barrie "
            "employs 1:1 inclusion staff for a fee. A family with no worker and no funding is not "
            "helped by a free-admission policy — for them the Orillia route is the Day Camp Buddy "
            "Program, and outside camp season there is no municipal answer in Orillia at all. Say "
            "that plainly rather than letting 'Orillia has inclusion support' stand. The two gates "
            "take TIME to satisfy — a vulnerable-sector check is not same-day — so the family has to "
            "start weeks before the programme does. 705-325-4386 · recreation@orillia.ca."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_orillia_rec_financial_assistance",
        name="Recreation Financial Assistance Program — City of Orillia",
        short_name="Orillia Recreation Financial Assistance",
        plain_language_summary=(
            "A 70% discount on monthly FUN Pass memberships at the Orillia Recreation Centre for "
            "low-income Orillia residents. Applications are open all year, one per household. This "
            "one is income-tested only — there is no disability stream and no ODSP route, so do not "
            "expect the disability to help the application."),
        jurisdiction="local_on", serves_municipalities="Orillia",
        administering_tier="single_tier",
        administering_body="City of Orillia — Parks, Recreation and Culture",
        program_type="discount_access", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="true", means_tested_on="household_income_statscan_low_income_threshold",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "⚠ NO DISABILITY ELIGIBILITY PROSE EXISTS ON THIS PAGE — recorded plainly "
            "rather than dressed up. It ships on the same precedent as the four income- "
            "only Simcoe recreation rows already carried: a family living on ODSP is very "
            "often income-eligible, and that is the honest connection, not a disability "
            "gate. Verbatim: 'Applications are accepted year-round, with one submission "
            "per household, and eligibility is based on Statistics Canada low-income "
            "thresholds.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Verbatim: 'Eligible Orillia residents receive a 70% discount on monthly FUN "
            "Pass Memberships.' The fee schedule was published as 'effective as of May 1, "
            "2026' when read 2026-08-20 — quote the percentage and check the current "
            "schedule."
        ),
        application_lifecycle="annual", renewal_interval_years="1",
        legislation_reference="",
        overview_url="https://www.orilliarec.ca/parks-facilities-and-rentals/orillia-recreation-centre/",
        amount_url="https://www.orilliarec.ca/parks-facilities-and-rentals/orillia-recreation-centre/",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Catchment quoted: 'Eligible Orillia residents'. AGENCY STREAM, verbatim and useful to a "
            "support worker rather than to a parent: 'Agencies may request a maximum of 50 day "
            "passes per request, and a minimum of 14 business days must pass between requests' — so "
            "a day programme or respite agency can get passes in bulk. 705-325-4386 · "
            "recreation@orillia.ca · 255 West Street South."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_midpen_transit_support_person",
        name="Mid-Pen Transit — support person travels free (Midland and Penetanguishene)",
        short_name="Mid-Pen Transit support person free",
        plain_language_summary=(
            "One support person travels free on Mid-Pen Transit, the bus network shared by Midland "
            "and Penetanguishene. They must be able to help you on and off and manage your medical, "
            "behavioural and personal needs. There is no card and no application — it is a policy "
            "applied at the farebox."),
        jurisdiction="local_on", serves_municipalities="Midland|Penetanguishene",
        administering_tier="single_tier",
        administering_body="Town of Midland (Mid-Pen Transit, with the Town of Penetanguishene)",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'One support person can travel free on Mid-Pen Transit and must be "
            "able to assist with boarding and exiting, as well as manage the client's "
            "medical, behavioral, and personal needs.' A support person is required 'If "
            "the passenger is prone to seizures or other medical conditions that require "
            "support · needs physical assistance with mobility · cannot travel alone · "
            "poses a flight risk when left alone · displays unsafe or unacceptable "
            "behaviour.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="The support person's fare is waived. Mid-Pen's published 2026 fares when read 2026-08-20 were $3.25 adult cash, $2.75 student.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.midland.ca/getting-around/mid-pen-transit/accessible-transit/",
        amount_url="https://www.midland.ca/getting-around/mid-pen-transit/mid-pen-transit-fares-rates/",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ TIMESTAMPED NEGATIVE — DO NOT INVENT AN APPLICATION STEP. No card and no application "
            "route is published for the Mid-Pen support-person provision as of 2026-08-20; method: "
            "full-body read of both Mid-Pen pages. This is UNLIKE Barrie's Attendant Card, the "
            "County's LINX Support Person Card and Bradford's Support Person Pass, all of which do "
            "require an application. Write it as an at-the-farebox policy. 575 Dominion Avenue · "
            "service@midland.ca · 705-526-4275 ext. 2255. Currency: the fares page carries current "
            "2026 rates and a live midland.usetransit.com Smart Card portal."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_midpen_accessible_transit",
        name=(
            "Accessible Transit and Transportation Linking Communities — Midland and "
            "Penetanguishene"
        ),
        short_name="Midland/Penetanguishene Accessible Transit",
        plain_language_summary=(
            "The specialized-transit answer for Midland and Penetanguishene — not the "
            "County's LINX PLUS+ and not South Georgian Bay TransitPLUS. The Town names "
            "Community Reach as the operator, for residents who cannot use the regular "
            "bus because of a physical, cognitive, visual or sensory disability. Expect a "
            "registration form AND a medical assessment form."
        ),
        jurisdiction="local_on", serves_municipalities="Midland|Penetanguishene",
        administering_tier="single_tier",
        administering_body="Town of Midland, service operated by Community Reach",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="physical_disability|intellectual_disability|sensory",
        diagnosis_gate_notes=(
            "Verbatim from the Town's own page 2026-08-20: 'Accessible Transit (AT), a service "
            "operated by COMMUNITY REACH for residents who are unable to use public transit due to a "
            "PHYSICAL, COGNITIVE, VISUAL, OR SENSORY DISABILITY.' The Town also names a "
            "'Transportation Linking Communities Program' — door-to-door for Midland and "
            "Penetanguishene — 'requiring an Online Registration Form and a Medical Assessment "
            "Form.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Fares are not restated on the Town's accessible-transit page; ask Community Reach or the Town when registering.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.midland.ca/getting-around/mid-pen-transit/accessible-transit/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚑ WHY THIS ROW EXISTS. The operator (loc_community_reach) is carried, but the "
            "PROGRAMMES were not, so a Midland or Penetanguishene family asking about specialized "
            "transit had nothing to be offered. Neither of the two carried specialized services "
            "reaches them: prog_simcoe_linx_plus is the County's 16-member service and "
            "prog_sgb_transitplus is Wasaga Beach / Collingwood / Clearview only. THE MEDICAL "
            "ASSESSMENT FORM IS THE LEAD TIME — a family cannot book a ride for next week if the "
            "doctor's form has not been filled in. Community Reach transportation 705-528-6999 is "
            "the number the County's own Adult Day Program page gives for rides in this area. Town "
            "contact: service@midland.ca · 705-526-4275 ext. 2255."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_springwater_camp_inclusion",
        name="Camp and Recreation Inclusion Services — Township of Springwater",
        short_name="Springwater Camp Inclusion Services",
        plain_language_summary=(
            "Two hard limits before you plan the summer. Springwater's section is called "
            "'Inclusion Services', but THE TOWNSHIP SUPPLIES NO WORKER — a family member, "
            "friend, trained support person or social worker aged 16+ provides it. And "
            "campers must be fully potty trained and washroom independent, no pull-ups."
        ),
        jurisdiction="local_on", serves_municipalities="Springwater",
        administering_tier="single_tier",
        administering_body="Township of Springwater — Recreation",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'Additional support is required, if: Extra support is required at "
            "school · A disability exists that could affect the safety of the participant "
            "or other participants · Extra support is required at home for basic care · "
            "Participant is associated with a support agency and/or program · Participant "
            "has a safety plan with their educational institution · There are behaviours "
            "to be managed i.e.: biting, scratching, pinching, eloping etc.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Ordinary camp fees apply; no inclusion fee and no subsidy is published, because the Township provides no worker to charge for.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.springwater.ca/recreation-culture/camps/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE TITLE-VERSUS-PROSE TRAP, LIVE. The heading says 'Inclusion Services'; the prose "
            "says 'A family member, friend, trained support person or social worker, at least 16 "
            "years of age, or older, can provide support.' The Township supplies nobody. A caregiver "
            "told only that 'Springwater has inclusion services' is misled on both counts. ⚠ BOTH "
            "HARD LIMITS MUST TRAVEL WITH THE ROW, VERBATIM: 'participation in camps requires all "
            "campers be fully potty trained and washroom independent (no pull-ups)… Campers who are "
            "unable to be fully independent may result in the camper's removal from the program.' "
            "And: 'The Township of Springwater reserves the right to re-evaluate a participant's "
            "registration if: The participant's needs cannot be safely met · The participant poses a "
            "danger to themselves or others · Staff are unable to meet the care level necessary… · "
            "The participant's medical, physical or behavioural condition is significantly different "
            "to what was disclosed.' The last clause is a reason to disclose fully at registration, "
            "not to under-report. Camps run in Elmvale, Minesing and Midhurst. 705-728-4784 x2053 · "
            "recreation@springwater.ca. ⚠ CURRENCY CAVEAT: a stale line — 'Registration is now open "
            "for 2025 Springwater Summer Camps' — still sits beside current 2026 content on the same "
            "page. Do not read the year off that sentence."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_penetanguishene_affordable_rec",
        name="Access to Affordable Recreation — Town of Penetanguishene",
        short_name="Penetanguishene Access to Affordable Recreation",
        plain_language_summary=(
            "Fee help for recreation in Penetanguishene, open to residents of any age. It is purely "
            "income-tested against a CRA Notice of Assessment — there is no ODSP route and no "
            "disability stream. The Town does not publish how much it takes off, so ask before you "
            "count on a number."),
        jurisdiction="local_on", serves_municipalities="Penetanguishene",
        administering_tier="single_tier",
        administering_body="Town of Penetanguishene — Recreation & Community Services",
        program_type="discount_access", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="true", means_tested_on="household_income_cra_notice_of_assessment_vs_statscan_lim",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "⚠ PURELY INCOME-TESTED. NO ODSP ROUTE, NO DISABILITY STREAM, NO SUPPORT- "
            "PERSON PROVISION. Verbatim from the application PDF: 'Household income will "
            "be determined using the Notice of Assessment document from the CRA… must be "
            "from within 12 months of the date of application… compared to Statistics "
            "Canada Low Income Measure.' The policy 'extends to residents of "
            "Penetanguishene, REGARDLESS OF AGE'."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "⚠ NO SUBSIDY RATE AND NO CAP IS PUBLISHED. Timestamped negative as of 2026-08-20; "
            "method: full-body read of the policy page plus full text extraction of the one-page "
            "fillable application PDF. Do not estimate a figure."),
        application_lifecycle="annual", renewal_interval_years="1",
        legislation_reference="",
        overview_url="https://www.penetanguishene.ca/recreation-and-culture/recreation-programs/access-to-affordable-recreation/",
        amount_url="",
        eligibility_url="https://www.penetanguishene.ca/media/cofc3ehp/access-to-affordable-recreation-application-fillable.pdf",
        apply_url="https://www.penetanguishene.ca/media/cofc3ehp/access-to-affordable-recreation-application-fillable.pdf",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "WHAT IT COVERS, VERBATIM: 'Recreation programs directly delivered by the Recreation & "
            "Community Services Department · Annual Membership Fee for the Penetanguishene 55+ "
            "Centre · Annual Membership Fee for the Penetanguishene Centennial Museum · Registration "
            "in a Day Camp hosted by BGC North Simcoe · Registration in recreation programs offered "
            "by third-party organizations as approved by the town of Penetanguishene.' Plus 'Some "
            "registration restrictions apply.' The BGC North Simcoe day-camp limb is the one that "
            "matters most to a family needing summer cover. ⚠ CONTACT CONFLICT, RESOLVED WITHOUT A "
            "CALL: the web page and the fillable PDF name two DIFFERENT personal mailboxes at the "
            "same extension. Neither is shipped. The Town's own instruction uses neither, verbatim: "
            "'Complete an application form, in person at Townhall or by emailing "
            "recreation@penetanguishene.ca' — so this row carries the department mailbox "
            "recreation@penetanguishene.ca and 705-549-7453 ext. 231, and no personal address. That "
            "removes the need to guess which staffer is current."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_bwg_inclusion_support_services",
        name=(
            "Inclusion and Support Services — BWG Leisure Centre"
        ),
        short_name="BWG Inclusion and Support Services",
        plain_language_summary=(
            "Bradford's one-to-one inclusion support is NOT free — the fee is added on "
            "top of the programme fee and the amount is not published — and it is "
            "rationed to one week per child, first come first served. You cannot register "
            "yourself: the Inclusion Coordinator does it, after an in-person meeting and "
            "a Camper Profile Package. Start weeks ahead."
        ),
        jurisdiction="local_on", serves_municipalities="Bradford West Gwillimbury",
        administering_tier="single_tier",
        administering_body="Town of Bradford West Gwillimbury — Community Services",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: the Town 'promotes and encourages people with any exceptionalities "
            "and/or disabilities to participate.' ⚠ THREE GATES TRAVEL WITH IT, VERBATIM. "
            "Participation: 'it is asked that participants show the ability to "
            "participate in 50% of the programs.' Behaviour: harm 'to self, others, or "
            "property' may mean 'the participant may be denied access.' Medical: staff "
            "'DO NOT PROVIDE ANY ONGOING MEDICAL INTERVENTIONS OR SUPPORT THERAPIES (i.e. "
            "injections, g-tube feeding, administering medication etc.)'."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "⚠ A PAID ADD-ON, NOT A FREE SERVICE, verbatim: 'Additional one-to-one "
            "Inclusion fees are added on top of the general registration fees.' THE "
            "AMOUNT IS NOT PUBLISHED (timestamped negative 2026-08-20). The free tier "
            "here is the Sidekick Volunteer Program — a different thing."
        ),
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/recreation-programs-and-camps/inclusion-and-support-services/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "RATIONED, VERBATIM: 'The inclusion one-to-one support is a limited resource and is "
            "available on a first come, first serve basis and is available for a MAXIMUM OF 1 WEEK "
            "PER CHILD.' One week — not a summer. ⚠ REGISTRATION IS NOT SELF-SERVE, VERBATIM: "
            "'Registration must be completed by the Inclusion Coordinator.' Before that a family "
            "must 'schedule and attend an in-person \"Get to Know You\" meeting with the Inclusion "
            "Coordinator' and complete 'A mandatory Camper Profile Package that includes an All "
            "About Me package, Independent Education Plan, and a Safety Plan'. That is a multi-week "
            "lead time nobody can guess, and it is the single most useful operational fact in this "
            "row. CONTACT: Natalie Coutts, Inclusion Coordinator, 905-775-7529 ext. 8307 (present in "
            "the live body three times on 2026-08-20)."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_bwg_sidekick_volunteer",
        name="Sidekick Volunteer Program — Town of Bradford West Gwillimbury",
        short_name="BWG Sidekick Volunteer Program",
        plain_language_summary=(
            "The FREE tier at the BWG Leisure Centre that the paid one-to-one service is "
            "not. The Town recruits and trains volunteers to support children with "
            "disabilities in any active, arts or education programme, ages 3 to 13, at no "
            "additional cost — programme fees still apply. The honest catch: a Sidekick "
            "cannot be guaranteed."
        ),
        jurisdiction="local_on", serves_municipalities="Bradford West Gwillimbury",
        administering_tier="single_tier",
        administering_body="Town of Bradford West Gwillimbury — Community Services",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="3", age_max="13", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'The Town of Bradford West Gwillimbury obtains and trains "
            "volunteers to support CHILDREN WITH DISABILITIES to participate in our general "
            "registered programming. A Sidekick Volunteer is offered at NO ADDITIONAL COST (program "
            "fees still apply). Support is available for CHILDREN 3-13 in any active, arts, or "
            "education program based on the resources available.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No additional cost for the volunteer; the ordinary programme fee still applies.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/recreation-programs-and-camps/inclusion-and-support-services/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ SAY THE LIMIT OUT LOUD, VERBATIM: 'sidekick volunteers cannot be guaranteed and are "
            "based on a first-come, first-serve basis.' A family should register early and ask "
            "directly whether a Sidekick has been matched, rather than assume one is coming. ⚑ THE "
            "PAIR IS THE POINT: at the same Leisure Centre, on the same page, there are TWO "
            "different supports with two different deals — a PAID one-to-one Inclusion Facilitator "
            "capped at one week per child, and this FREE but unguaranteed trained volunteer for ages "
            "3 to 13. A family that hears only 'Bradford has inclusion support' does not know which "
            "one it is being offered. Natalie Coutts, Inclusion Coordinator, 905-775-7529 ext. 8307. "
            "This programme was found on the same live page and appears in no candidate record — it "
            "would have been missed entirely."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_bwg_support_person_pass",
        name="Support Person Pass — BWG Leisure Centre",
        short_name="BWG Support Person Pass",
        plain_language_summary=(
            "At the Bradford Leisure Centre a support person gets in free to drop-in programmes. If "
            "you come regularly, pick up a free Support Person Pass card at the customer service "
            "desk and show it on arrival."),
        jurisdiction="local_on", serves_municipalities="Bradford West Gwillimbury",
        administering_tier="single_tier",
        administering_body="Town of Bradford West Gwillimbury — BWG Leisure Centre",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'Support Person Pass — Individuals in need of support to "
            "participate in a drop in program may attend with a support person to assist "
            "him/her. If the support person's sole purpose for attending is to support "
            "and integrate an individual with special needs, access for the support "
            "person is free… Present the card upon arrival and the support person will "
            "enter at no charge. Forms are available at the customer service desk.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free entry for the support person; the card itself is free.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/accessibility-inclusion-and-adapted-programs/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Scope is the BWG Leisure Centre's DROP-IN programmes — this is not the same thing as "
            "the paid one-to-one inclusion support for registered programmes and camps, and it is "
            "not the transit pass. Three separate Bradford provisions with three separate routes. "
            "905-775-7529 ext. 8100."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_bwg_adapted_aquatics",
        name="Adapted and special-needs swimming — BWG Leisure Centre",
        short_name="BWG adapted swimming",
        plain_language_summary=(
            "Special-needs swim lessons at Bradford's aquatic centre, with a Participants "
            "with Special Needs form before the first lesson. The building answers what "
            "caregivers ask: a leisure pool at about 86°F, a relaxation pool at 90°F, "
            "ramp entry, chair lifts, a water wheelchair, and a family change room with a "
            "Hoyer lift and adult change table."
        ),
        jurisdiction="local_on", serves_municipalities="Bradford West Gwillimbury",
        administering_tier="single_tier",
        administering_body="Town of Bradford West Gwillimbury — BWG Leisure Centre",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Swimming Adapted Programs — Specialized instructional programs "
            "are available in Aquatics that promote the dignity, independence and potential of "
            "persons with disabilities. The special needs swim lessons strive to meet the swimming "
            "goals of individuals with identified special needs. All participants are required to "
            "complete a Participants with Special Needs form prior to his/her first lesson.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Ordinary lesson fees apply.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/accessibility-inclusion-and-adapted-programs/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "ADAPTED INFRASTRUCTURE, VERBATIM, and it is worth carrying because it answers the "
            "question a caregiver asks first: 'The leisure pool is heated to approximately 86°F and "
            "the relaxation pool to approximately 90°F, which can accommodate those with muscular, "
            "circulatory or neurological impairment who require warmer temperatures. The aquatic "
            "centre also includes RAMP ENTRY into the leisure pool and CHAIR LIFT entry to both the "
            "lap pool and the relaxation pool. A WATER WHEELCHAIR is available for clients to use "
            "between the change room and the pool itself. The family change room also includes a "
            "HOYER LIFT AND AN ADULT CHANGE TABLE to assist persons requiring transfer.' The Hoyer "
            "lift and adult change table are the rarest items on that list — an adult who cannot "
            "self-transfer has very few places to change. 905-775-7529 ext. 8100."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_bwg_transit_support_person",
        name="BWG Transit — Support Person Pass",
        short_name="BWG Transit Support Person Pass",
        plain_language_summary=(
            "A support person rides free on Bradford West Gwillimbury's on-demand transit once you "
            "have a Support Person Pass. You apply on a fillable PDF from the Town's transit "
            "accessibility page."),
        jurisdiction="local_on", serves_municipalities="Bradford West Gwillimbury",
        administering_tier="single_tier",
        administering_body="Town of Bradford West Gwillimbury — BWG Transit (operated through Argo)",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'Support Person Program — If you require a support person to "
            "accompany you on BWG Transit, complete a Support Person Pass application. "
            "SUPPORT PERSONS TRAVEL FOR FREE to assist you throughout your journey.' A "
            "distinction worth keeping straight: Argo buses have 'a Priority Seating area "
            "for people with disabilities and a Courtesy Seating area for passengers who "
            "may benefit from a seat but do not have a disability, such as support "
            "persons'."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="The support person's fare is waived.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.townofbwg.com/living-in-bwg/roads-and-transit/transit/accessibility/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE RETURN ADDRESS IS NOT ASSERTED HERE. The application is a fillable PDF that was "
            "NOT loaded during verification; the Town's page states only that 'The address and "
            "e-mail to return it to are included on the form.' Carry it that way — 'the return "
            "details are on the form' — rather than inventing an address. This is a SUPPORT-PERSON "
            "provision, not a low-income fare; do not merge it with fare-assistance questions."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_innisfil_air_camp_inclusion",
        name="A.I.R. inclusion counsellors at Town camps — Town of Innisfil",
        short_name="Innisfil A.I.R. camp inclusion",
        plain_language_summary=(
            "Innisfil has inclusion counsellors at its Town camps, but they are not guaranteed — if "
            "none is available, the camper may bring their own qualified mediator or support worker "
            "instead. Register early, and email activeinnisfil@innisfil.ca for the Accessible "
            "Inclusive Recreation information package."),
        jurisdiction="local_on", serves_municipalities="Innisfil",
        administering_tier="single_tier",
        administering_body="Town of Innisfil — Community Services",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'If your child requires assistance, we have inclusion counsellors "
            "available to offer support. Please make sure to register early, as we have "
            "limited space. IN THE EVENT THAT THERE IS NOT AN INCLUSION FACILITATOR "
            "AVAILABLE TO SUPPORT A CAMPER, THEN THE CAMPER DOES HAVE THE OPTION TO "
            "PROVIDE THEIR OWN QUALIFIED MEDIATOR OR SUPPORT WORKER.' No diagnosis test "
            "is published."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No separate inclusion fee is published; ordinary camp fees apply. Innisfil's F.A.I.R. fee-assistance programme is a separate row.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.innisfil.ca/community-recreation/recreation-wellness-programs/camps",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ NOT GUARANTEED — SAY SO. The fallback is the family's own worker, which is only a "
            "fallback if the family has one. ROUTE, verbatim: 'Please contact us at "
            "activeinnisfil@innisfil.ca and we will send you a copy of our Accessible Inclusive "
            "Recreation (AIR) Information Packages and add you to our mailing list. If you attended "
            "camp in the past, you will receive the AIR Information Package in the mail.' "
            "activeinnisfil@innisfil.ca · 705-436-3710."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_colltrans_support_person",
        name="Colltrans — support person travels free (Town of Collingwood)",
        short_name="Colltrans support person free",
        plain_language_summary=(
            "A support person is not charged on Collingwood's town buses. There is no application "
            "and no card — it is applied at the farebox. A support person is defined as someone who "
            "assists with communication, mobility or medical needs."),
        jurisdiction="local_on", serves_municipalities="Collingwood",
        administering_tier="single_tier",
        administering_body="Town of Collingwood — Colltrans",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'A support person will not be charged while assisting a rider*' "
            "and the footnote '*A support person is defined as a person who assists the rider with "
            "communication, mobility or medical needs.'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="The support person's fare is waived. Colltrans fares when read 2026-08-20: adults $2.25, seniors 60+ and students $1.75; monthly adult $41.00, seniors $31.00, BLINK $41.00.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.collingwood.ca/community-access-mobility/public-transit",
        amount_url="https://www.collingwood.ca/community-access-mobility/public-transit",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "Catchment quoted: 'Within Collingwood, three transit routes operate, including a "
            "connection to the Town of The Blue Mountains.' Terminal at 28 Second Street. Service "
            "Collingwood 705-445-1030 · service@collingwood.ca. ⚠ CURRENCY CAVEAT, TIMESTAMPED: THE "
            "SAME LIVE PAGE STILL CARRIES 2022 TRANSITPLUS LAUNCH TEXT — 'Accepting applications as "
            "of Friday October 21st 2022, service is expected to start in November 2022' — present "
            "on 2026-08-20. The Colltrans fare table is current; the TransitPLUS block on this page "
            "is not maintained. Do not source South Georgian Bay TransitPLUS currency from it; the "
            "Wasaga Beach transit page is the better source for that service."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_newtecumseth_inclusion_support",
        name="Inclusion Support Services — Town of New Tecumseth",
        short_name="New Tecumseth Inclusion Support Services",
        plain_language_summary=(
            "New Tecumseth provides a dedicated 1:1 or 1:2 Inclusion Facilitator at its "
            "summer day camps — for a MAXIMUM OF TWO WEEKS, RESIDENTS ONLY, and the Town "
            "says the service fills quickly. Otherwise the route is your own External "
            "Support Person with an agreement to sign. A Support Person Card for everyday "
            "facility access is separate."
        ),
        jurisdiction="local_on", serves_municipalities="New Tecumseth",
        administering_tier="single_tier",
        administering_body="Town of New Tecumseth — Recreation",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'Inclusion Support Services provides: 1:1 and 1:2 Inclusion "
            "Facilitator's in our Summer Day Camps, consultation, planning, accommodation "
            "strategies… and support for participants attending with their own support "
            "person.' And: 'the Town provides RESIDENTS who require Inclusion Support "
            "with a dedicated 1:1 or 1:2 Inclusion Facilitator for A MAXIMUM OF TWO "
            "WEEKS. THIS SERVICE FILLS QUICKLY.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No inclusion fee is published; ordinary camp fees apply.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.newtecumseth.ca/live-here/recreation/registered-programs/inclusion-services/",
        amount_url="",
        eligibility_url="",
        apply_url="https://www.newtecumseth.ca/live-here/recreation/registered-programs/camps/",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "THE OPERATIVE FACTS ARE THE CAP AND THE QUEUE — two weeks maximum, 'This service fills "
            "quickly', residents only. The request form opens ALONGSIDE camp registration, so the "
            "date to watch is the camp registration date, not a separate inclusion deadline. "
            "FALLBACK, verbatim: 'External Support Persons – Camps and Registered Programs — When an "
            "Inclusion Facilitator cannot be provided, families may choose to bring their own "
            "dedicated External Support Person', who must complete 'An External Support Person "
            "Agreement'. SEPARATE SUB-PROVISION, verbatim: 'Participants may request an internally "
            "issued Support Person Card to support ongoing ease of entry' for general facility "
            "access and drop-in programmes — that one is not camp-season-limited. CONTACT: "
            "inclusionsupportservices@newtecumseth.ca · 24 Tupper St. W., Alliston · 705-435-3900 / "
            "905-729-0057."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_wasaga_beach_mobi_mats",
        name="Mobi-Mats, Mobi-Decks and Mobi-Chairs — Town of Wasaga Beach",
        short_name="Wasaga Beach Mobi-Mats",
        plain_language_summary=(
            "Wasaga Beach has roll-out mats, decks and beach wheelchairs that let a "
            "mobility device cross the sand — at Beach Areas 2, 4 and 5 of the eight. "
            "They sit on provincial park beachfront in collaboration with Ontario Parks, "
            "and the Town publishes no way to borrow a Mobi-chair. Ask on site, and ask "
            "the Town at 705.429.3844 first."
        ),
        jurisdiction="local_on", serves_municipalities="Wasaga Beach",
        administering_tier="single_tier",
        administering_body="Town of Wasaga Beach (devices purchased by the Town, deployed with Ontario Parks)",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="physical_disability",
        diagnosis_gate_notes=(
            "A beach-access device rather than a gated programme — no eligibility test is "
            "published. Ontario Parks' framing on the Town page, verbatim: 'Wasaga Beach "
            "Provincial Park offers a range of accessible features to help visitors of "
            "all abilities enjoy the shoreline. Select beach areas include mobi-mats, "
            "accessible washrooms, and nearby parking.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No fee is published for the devices themselves. Beach parking is charged separately.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.wasagabeach.com/our-organization/accessibility/",
        amount_url="",
        eligibility_url="https://www.wasagabeach.com/programs-services/beaches/",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "NAMED AT BEACH AREAS 2, 4 AND 5 of eight, verified against the live Beaches page "
            "2026-08-20 ('an accessible mobi-mat' / 'an accessible Mobi-Mat'). Beach Areas 1, 3 and "
            "6 carry amenity lists with NO mobi-mat named — so the beach area is the fact, not "
            "'Wasaga Beach'. QUANTIFIED BY COUNCIL ACTION, verbatim: 'Since 2015, the Town, in "
            "collaboration with Ontario Parks, has purchased and installed 14 Mobi-mats, two "
            "Mobi-decks and four Mobi-chairs', plus a 2024 approval to invest $7,500 in two "
            "Mobi-Wings and two Mobi-Decks and a 2025 approval to invest $10,000 in another 25-foot "
            "Mobi-Mat and six more Mobi-Decks. ⚠ OWNERSHIP NUANCE THAT DECIDES WHO TO ASK ON SITE: "
            "the devices are Town-purchased but deployed on PROVINCIAL-PARK beachfront in "
            "collaboration with Ontario Parks. ⚠ THE BORROWING ROUTE IS NOT PUBLISHED — DO NOT "
            "INVENT ONE. Timestamped negative as of 2026-08-20; method: full-body reads of the Town "
            "accessibility page, the Beaches page and the accessibility news release. The Town "
            "acknowledges the gap in its own words: 'In 2025, funds have also been set aside to "
            "improve signage and communications at Ontario Parks, to better inform and educate "
            "people on how to access the Town's Mobi-mats during their visits.' Ship the existence "
            "and the three beach areas; omit the route. Town of Wasaga Beach, 30 Lewis Street, "
            "705.429.3844. On the phone ledger."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_wasaga_transit_accessible_fares",
        name=(
            "Wasaga Beach Transit — accessible fare provisions"
        ),
        short_name="Wasaga Beach Transit accessible fares",
        plain_language_summary=(
            "Two provisions on Wasaga Beach Transit. A CNIB card rides free, on single fares and "
            "monthly passes alike, with nothing to apply for. And a support person can travel free "
            "'with confirmed eligibility' — that one does need an application form."),
        jurisdiction="local_on", serves_municipalities="Wasaga Beach",
        administering_tier="single_tier",
        administering_body="Town of Wasaga Beach — Wasaga Beach Transit",
        program_type="discount_access", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="sensory|any",
        diagnosis_gate_notes=(
            "CNIB: both live fare tables carry the row verbatim 2026-08-20 — One-way Transit Fees "
            "'Visually Impaired (CNIB Card) | FREE' and Monthly Transit Pass 'Visually Impaired "
            "(CNIB Card) | FREE'. A credential gate with no application. SUPPORT PERSON, verbatim: "
            "'A support person can travel for free with confirmed eligibility. Complete the "
            "application form and follow the submission instructions.' Note the difference: the CNIB "
            "waiver is automatic, the support-person waiver is not."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Free travel. For scale, the tables read 2026-08-20 gave one-way adult $2.00, "
            "senior 60+ $1.50, student $1.50, youth 6-19 $1.50, child under 5 free; "
            "monthly adult $40, senior $30, student $30, youth $5."
        ),
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.wasagabeach.com/programs-services/transit/",
        amount_url="https://www.wasagabeach.com/programs-services/transit/",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚑ THE SUPPORT-PERSON PROVISION WAS THE EIGHTH IN THE SERVICE AREA AND THE SWEEP HAD "
            "ENUMERATED SEVEN — it appears in no candidate record. Eight municipal transit systems "
            "in this one service area carry a support-person provision and NOT ONE of them works the "
            "same way: Barrie needs an Attendant Card, the County needs a LINX Support Person Card, "
            "Bradford needs a PDF application, Wasaga needs 'confirmed eligibility' and a form, and "
            "Mid-Pen and Colltrans need nothing at all. Never generalise one town's route to "
            "another. CNIB-FREE is the third such system after Barrie and Orillia. Transit line "
            "705.429.7873. Currency: current published fare tables plus a live Route 1 extension "
            "notice. Also on this page and better sourced than Collingwood's stale block: South "
            "Georgian Bay TransitPLUS's tri-municipal catchment, verbatim — 'Specialized Transit "
            "enable residents to stay active within the service areas of the Town of Wasaga Beach, "
            "Town of Collingwood and Township of Clearview' — with the application route running "
            "sections A and B (health-care professional) to Landmark Bus Lines, "
            "reserve.st@landmarkbus.com, 705-446-1196."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_collingwood_aquatic_accessibility",
        name=(
            "Centennial Aquatic Centre — accessible and adapted aquatics (Collingwood)"
        ),
        short_name="Collingwood Centennial Aquatic Centre accessibility",
        plain_language_summary=(
            "Collingwood's aquatic centre has accessible change rooms, ramp entry and "
            "lift equipment, a universal change room with a hydraulic adult bench, a main "
            "pool at 81°F and a warm water pool at 91°F. Low-sensory swim times happen "
            "'when possible' and no schedule is published — call 705-445-1030 ext. 3382 "
            "first."
        ),
        jurisdiction="local_on", serves_municipalities="Collingwood",
        administering_tier="single_tier",
        administering_body="Town of Collingwood — Parks, Recreation & Culture",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim: 'The Town of Collingwood provides accessible and inclusive aquatic "
            "facilities. Features include accessible change rooms, showers, pool access "
            "supports such as ramp entry and lift equipment, and LOW SENSORY SWIM TIMES "
            "WHEN POSSIBLE. Lesson accommodations are available upon request.' Support- "
            "person provision: the Family/Accessible Change Room is intended for "
            "'Individuals with special needs accompanied by an opposite gender support "
            "worker.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Ordinary admission applies — single admission was $5.50 and a Frequent Swim Card $41.81 on the schedule read 2026-08-20. Collingwood's Affordable Recreation Program (carried separately) can offset it.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.collingwood.ca/recreation/aquatics",
        amount_url="https://www.collingwood.ca/recreation/aquatics",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "ADAPTED INFRASTRUCTURE, VERBATIM: 'Main Pool Temperature: 81 degrees F' · 'Warm Water "
            "Pool Temperature: 91 degrees F' · 'Main pool includes a \"lift chair\" to assist "
            "transfer patrons transfer from the dect to the pool and from the pool to the deck' [sic "
            "— the Town's own typo] · 'Universal changeroom with hydraulic adult bench as well as "
            "accessible cubicles with seating and shower area'. ⚠ DO NOT STATE A LOW-SENSORY SWIM "
            "SCHEDULE. The page hedges — 'when possible' — and publishes no times. Timestamped "
            "negative as of 2026-08-20; method: full-body read of the aquatics page. Telling a "
            "caregiver there are low-sensory swims when none are scheduled is precisely the failure "
            "this project exists to prevent. Carry the hedge intact or route the family to the call. "
            "ROUTE, verbatim: 'please call 705-445-1030 ext. 3382 or email prc@collingwood.ca in "
            "advance of your visit to make any additional arrangements.'"),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ PROVIDERS' OWN PROGRAMMES (shelf §2) ══════════════
    P(
        program_id="prog_cads_adaptive_snowsports_simcoe",
        name="CADS Ontario adaptive snowsports — Snow Valley, Horseshoe and The Heights",
        short_name="CADS adaptive snowsports (Simcoe)",
        plain_language_summary=(
            "Adaptive ski and snowboard lessons at three Simcoe hills — Snow Valley, "
            "Horseshoe and The Heights — for all ages and a wide range of disabilities. "
            "Two things before you spend anything: EVERY PROGRAMME HAS A WAITING LIST, "
            "and CADS asks you to contact the Program Director BEFORE buying a "
            "membership."
        ),
        jurisdiction="local_on", serves_municipalities="Barrie|Springwater|Oro-Medonte",
        administering_tier="region",
        administering_body="Canadian Adaptive Snowsports (CADS) Ontario",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="physical_disability|autism|intellectual_disability|sensory",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Our students have a range of challenges – PARAPLEGIA, "
            "NEURODIVERSITY, AMPUTATION AND OTHERS – and are of ALL AGES. Each student is screened "
            "to determine his or her equipment and instructional needs, and then matched with "
            "trained volunteer instructors and assistants.' Screening determines equipment and "
            "instruction, not admission."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "⚠ THE WIDELY-QUOTED $50 IS THE VOLUNTEER MEMBERSHIP FEE, NOT A STUDENT FEE, "
            "verbatim: 'VOLUNTEERS are required to become a member of the CADS "
            "organization to participate – a $50 fee provides you with membership and "
            "insurance.' Student fees are unpublished."
        ),
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://cadsontario.ca/snow-valley/",
        amount_url="",
        eligibility_url="",
        apply_url="https://cadsontario.ca/",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ THE WAITLIST IS THE FIRST THING TO SAY, VERBATIM: 'CADS SNOW VALLEY HAS AN ON-GOING "
            "WAITLIST, AS DO ALL PROGRAMS. Please contact the Program Director if you or a family "
            "member is interested in being part of our program, AND BEFORE PURCHASING A MEMBERSHIP "
            "TO ENSURE AVAILABILITY.' THREE SIMCOE SITES on CADS' own Programs menu: Snow Valley, "
            "The Heights and Horseshoe. Snow Valley's own words: 'This CADS program operates out of "
            "Snow Valley Resort near Barrie.' ⚠ 'Huronia Region' is a directory label, not CADS' "
            "framing — CADS publishes no such region. SEASON, PHRASED TRUE IN BOTH WINDOWS: the "
            "published programme season when read on 2026-08-20 was the one just past — a "
            "seven-week programme starting January 6 or the weekend of January 10/11, 2026 — and the "
            "following season was not yet evidenced. CADS publishes season dates in the autumn, so "
            "tell a family to get on the list now and expect dates later; do not say the programme "
            "is running or not running today. CONTACT: Snow Valley Program Director, "
            "snowvalley@cadsontario.ca. NO PUBLIC TELEPHONE — confirmed, still true. URL note: "
            "/programs/snow-valley/ 301s to /snow-valley/; /find-a-program/ is a 404."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_catulpa_family_resource_program",
        name=(
            "Family Resource Program and Brief Resource Service — Catulpa"
        ),
        short_name="Catulpa Family Resource Program",
        plain_language_summary=(
            "If you are stuck on one or two things — a camp, respite money, working out "
            "what your child qualifies for — Catulpa's Brief Resource Service is usually "
            "one to three sessions with a worker. The same programme administers enhanced "
            "respite funding. The gate: an intellectual disability with a full-scale IQ "
            "of 70 or below, up to 18."
        ),
        jurisdiction="local_on", serves_municipalities="New Tecumseth|Orillia|Midland|Collingwood",
        administering_tier="region",
        administering_body="Catulpa Community Support Services",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="", age_max="18", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability|developmental_disability",
        diagnosis_gate_notes=(
            "Verbatim: 'The child/youth must have an INTELLECTUAL DISABILITY and may or "
            "may not accompany another diagnosis, such as Autism Spectrum Disorder, Fetal "
            "Alcohol Spectrum Disorder · ELIGIBILITY IS BASED ON A PSYCHOLOGICAL "
            "ASSESSMENT WITH A FULL-SCALE IQ OF 70 OR BELOW · Provides service from "
            "school-age children and youth (up to 18 years of age).' The IQ-70 line is a "
            "hard documentary gate — no psychological assessment, no entry."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No fee is published for the service. The enhanced respite funding it administers is a separate, needs-assessed amount.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.catulpa.on.ca/programs/family-resource-services",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="https://www.catulpa.on.ca/about-us",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "BRIEF RESOURCE SERVICE, VERBATIM, and nothing else in Layer 1 has this shape: 'BRS can "
            "support families who have ONE TO TWO GOALS, and are short term · BRS may be used to "
            "assist children or youth with developmental needs and their families TO ACCESS FUNDING, "
            "CAMPS, RESPITE AND OTHER SERVICES · BRS IS USUALLY ONE TO THREE SESSIONS with a Family "
            "Resource Worker.' A short, bounded, goal-shaped door — offer it to a family that is "
            "overwhelmed by a single blocked thing rather than by everything. SECOND MONEY STREAM, "
            "verbatim: the programme 'Administers enhanced respite funding for children/youth who "
            "qualify for the Family Resource Program, as well as a respite need and a plan to use "
            "the funding.' ⚠ CATCHMENT, VERBATIM AND WITHOUT BARRIE: 'Designated service areas: "
            "Alliston, Orillia, Midland, Collingwood, and surrounding areas' — the same footprint as "
            "Catulpa's carried children's respite row. Note that Catulpa's APSW programme DOES list "
            "Barrie; the agency's footprint differs programme by programme. CONTACT: (705) 733-3227 "
            "· toll-free 1-877-803-3227 · 165 Ferris Lane, Barrie L4M 2Y1. The page gives "
            "705-735-6826 for enhanced-respite assistance, which is also the published fax number — "
            "use the toll-free. Currency: republished 2026-08-19. Note /contact-us is a 404; use "
            "/about-us."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_catulpa_apsw",
        name=(
            "Adult Protective Service Worker Program — Catulpa"
        ),
        short_name="Catulpa APSW Program",
        plain_language_summary=(
            "If your adult son or daughter has a developmental disability and lives on "
            "their own — or wants to — an Adult Protective Service Worker helps with "
            "housing, money and getting around. It is FREE, and you or they start it by "
            "calling Developmental Services Ontario on 1-855-277-2121; a family member "
            "may call with consent."
        ),
        jurisdiction="local_on",
        serves_municipalities="Barrie|Orillia|Midland|Collingwood|New Tecumseth|Bradford West Gwillimbury",
        administering_tier="region",
        administering_body="Catulpa Community Support Services (funded by MCCSS)",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="18", age_max="", gateway_program_id="prog_dso", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="developmental_disability|intellectual_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20 (sic on the site's own typo): 'ADULTS (18 YEARS OF AGE AND OLDER) "
            "WHO HAVE A DEVELOPMENTAL DISABILITY, ARE LIVING INDEPENDENTLY OR HAVE AN IMMEDIATE GOAL "
            "TO LIVE INDEPENDENTLY AND HAVE BEEN DEEMED ELIGIBLE BY DEVELOPMENTAL SERVICES OF "
            "ONTARIO may be referred to the Adult Protective Servies Worker program.' DSO "
            "confirmation is the gate — so the DSO application is the first step, not this one."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Verbatim: 'Funding for this service is provided by the Ministry of Children, Community, and Social Services. There is no fee for this service.'",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.catulpa.on.ca/programs/adult-protective-service-worker-program",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="https://www.catulpa.on.ca/about-us",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ CATCHMENT NAMES BOTH SEPARATED CITIES, verbatim: 'Offices are located in Midland, "
            "Collingwood, Orillia, Barrie, and Alliston/Bradford.' Wider than the same agency's "
            "Family Resource Program — one agency, different footprints per programme, so check the "
            "programme rather than the agency. ROUTE, VERBATIM, AND THE LAST SENTENCE IS THE USEFUL "
            "ONE: 'Referral for this service is facilitated through Developmental Services Ontario "
            "(DSO). AN INDIVIDUAL, FAMILY, OR SUPPORT PERSON WORKING WITH THE INDIVIDUAL (WITH "
            "CONSENT) MAY CONTACT DSO TO INQUIRE ABOUT SUPPORT.' A parent does not have to wait for "
            "their adult child to make the call. DSO Central East: (905) 953-0796 / 1-855-277-2121 / "
            "dsocentraleast@yssn.ca. Catulpa: (705) 733-3227 · 1-877-803-3227. Currency: republished "
            "2026-08-19."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_catulpa_apsw_resource_days",
        name=(
            "Adult Protective Service Worker Resource Days — Catulpa"
        ),
        short_name="Catulpa APSW Resource Days",
        plain_language_summary=(
            "Once a month in Barrie, Alliston, Collingwood, Orillia and Midland, Catulpa holds an "
            "appointment-only session where you can ask questions about adult developmental "
            "services. Two unusual things: family members and allies may attend, not only the person "
            "served — and you can come if you USED to be an APSW client and are not now."),
        jurisdiction="local_on",
        serves_municipalities="Barrie|Orillia|Midland|Collingwood|New Tecumseth",
        administering_tier="region",
        administering_body="Catulpa Community Support Services",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="18", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="developmental_disability|intellectual_disability",
        diagnosis_gate_notes=(
            "Verbatim, and the second limb is the unusual one: they 'are available to "
            "individuals who have been deemed eligible by Developmental Services Ontario "
            "OR HAVE FORMERLY RECEIVED SERVICE FROM THE ADULT PROTECTIVE SERVICE WORKER "
            "PROGRAM.' Who may attend: 'ADULTS (18 YEARS OF AGE AND OLDER), FAMILY "
            "MEMBERS, AND ALLIES ARE WELCOME TO ATTEND… by appointment only.'"
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No fee is published.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.catulpa.on.ca/programs/adult-protective-service-worker-program",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="https://www.catulpa.on.ca/about-us",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "CADENCE AND PLACES, VERBATIM: 'Catulpa Community Support Services currently hosts Adult "
            "Protective Service Worker Resource Days ONCE PER MONTH IN BARRIE, ALLISTON, "
            "COLLINGWOOD, ORILLIA, AND MIDLAND.' Dates are published on the agency's Events "
            "Calendar. BY APPOINTMENT ONLY — this is not a drop-in despite reading like one. "
            "Contact: (705) 733-3227 · 1-877-803-3227. The programme coordinator's direct extension "
            "circulates in directories; route through the toll-free rather than a named extension "
            "that may move. Currency: republished 2026-08-19."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_clh_supported_employment",
        name=(
            "Supported Employment Program — CLH DSS (Midland)"
        ),
        short_name="CLH Supported Employment Program",
        plain_language_summary=(
            "Job coaching and career exploration for adults 18 and over with developmental support "
            "needs in north Simcoe — one-to-one co-ops on real job sites, plus certificate training "
            "in workplace health and safety and the AODA. You get in through Developmental Services "
            "Ontario on 1-855-277-2121, not by calling CLH directly."),
        jurisdiction="local_on", serves_municipalities=NORTH_SIMCOE_7,
        administering_tier="region",
        administering_body="CLH Developmental Support Services",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="18", age_max="", gateway_program_id="prog_dso", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="developmental_disability|intellectual_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Supported Employment Program (SEP) assists INDIVIDUALS 18 YEARS "
            "OF AGE AND OLDER WHO HAVE DEVELOPMENTAL SUPPORT NEEDS to explore different careers and "
            "develop the necessary skills to be successfully employed.' Route, verbatim: 'THESE "
            "SERVICES ARE ACCESSED THROUGH DEVELOPMENTAL SERVICES ONTARIO (1-855-277-2121).'"),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Cost is NOT published on the page. Do not assert free.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.clhmidland.on.ca/adult-services/supported-employment-program-sep",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "WHAT IT ACTUALLY DOES, VERBATIM (sic — the site spells it WHIMIS): 'One-on-one job site "
            "co-ops with one of our job coaches to assess skills … Certificate training in WHIMIS, "
            "Worker Health and Safety, and Accessibility for Ontarians with Disabilities Act.' The "
            "certificates are transferable and worth naming — they are the part a young adult keeps "
            "even if the placement ends. ⚠ CATCHMENT GRAIN: the page states NO catchment ('Simcoe' "
            "and 'catchment' both return zero hits as of 2026-08-20). This row is scoped to CLH's "
            "published north-Simcoe footprint and the agency does not restate it — say so rather "
            "than implying a county-wide service. CLH DSS, 339 Olive Street, Midland L4R 2R4 · "
            "(705) 526-4253. Currency: CLH homepage WordPress modified 2026-08-12."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_clh_summer_tay_camp",
        name="Summer TAY Camp — CLH Developmental Support Services",
        short_name="CLH Summer TAY Camp",
        plain_language_summary=(
            "A July-and-August camp for teens and young adults with developmental support "
            "needs, ages 14 to 25 — an age band that deliberately carries past 18, where "
            "most youth programmes stop. Paid for by the CLH Foundation, so no fee to the "
            "family. Their page is not updated for this year's season, so call (705) "
            "526-4253 to check."
        ),
        jurisdiction="local_on", serves_municipalities=NORTH_SIMCOE_7,
        administering_tier="region",
        administering_body="CLH Developmental Support Services (funded by the CLH Foundation)",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="14", age_max="25", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="developmental_disability|intellectual_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'SUMMER TAY CAMP IS RUN DURING THE MONTHS OF JULY AND AUGUST FOR "
            "TEENS WITH DEVELOPMENTAL SUPPORT NEEDS BETWEEN THE AGES OF 14-25.' The 14-to-25 band "
            "straddling age 18 is the row's value — the transition years are where most families "
            "find the door closes."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Verbatim: 'fully funded by CLH Foundation through \"camp card\" donations' — i.e. free to the family, which is a cost structure worth stating plainly.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.clhmidland.on.ca/youth-services/teen-camp",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ SHIP WITHOUT DATES AND DO NOT SAY IT RUNS THIS SUMMER. '2026' returned ZERO hits on "
            "the page as of 2026-08-20, and the page's WordPress modification stamp is 2025-05-27. "
            "The programme, the age band and the cost structure are shippable; the season is not. "
            "Phrase it as 'a July-and-August camp — call to confirm this year's session', which "
            "stays true whether or not it runs. Catchment is not restated on the page; scoped to "
            "CLH's published north-Simcoe footprint. Route: the general mailbox; CLH DSS "
            "(705) 526-4253."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_class_passages",
        name=(
            "Passages fee-for-service day programming — CLASS (south Simcoe)"
        ),
        short_name="CLASS Passages (fee for service)",
        plain_language_summary=(
            "The answer in south Simcoe when your adult child has no allocated funding, "
            "or when you want to spend Passport money on something structured. CLASS "
            "sells day programming for people with an intellectual disability, youth and "
            "adults — relationships, internet safety, staying home alone. Prices are "
            "settled at the intake meeting."
        ),
        jurisdiction="local_on", serves_municipalities=SOUTH_SIMCOE_5,
        administering_tier="region",
        administering_body="Community Living Association for South Simcoe (CLASS)",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability|developmental_disability",
        diagnosis_gate_notes=(
            "Verbatim: 'PASSAGES PROGRAM IS A FEE FOR SERVICE PROGRAM THAT SUPPORTS "
            "PEOPLE WITH AN INTELLECTUAL DISABILITY to build on strengths and interests "
            "by exploring meaningful opportunities in the community.' And: 'Passages (Fee "
            "for service programs) are offered for BOTH ADULTS AND YOUTH.' No DSO "
            "confirmation is required — which is why it answers the unfunded-family "
            "question."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "⚠ NO PRICE IS PUBLISHED AND THE ABSENCE IS THE FACT, verbatim: 'Fees an "
            "Agency charges will vary based on the needs of people supported AT THE TIME "
            "OF THEIR INTAKE MEETING… Staff ratios can vary greatly for each person and "
            "will also have a bearing on cost.' Do not invent a figure."
        ),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.class.on.ca/services/fee-for-service",
        amount_url="https://www.class.on.ca/services/fee-for-service",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "NAMED COURSES, VERBATIM: Facilitating Youth Involvement (FYI) · Relationship group · "
            "Internet safety · Home alone course · Ethics of touch workshop · Connections (youth "
            "transitions) · Behaviour management. 'Home alone' and 'Connections' are the two a "
            "transition-age family usually wants first. Because it is fee-for-service, PASSPORT and "
            "SPECIAL SERVICES AT HOME money can generally be directed at it — confirm at intake. "
            "CLASS, 233 Church Street, Alliston L9R 2B7 · 705.435.4792 · info@class.on.ca. Catchment "
            "is not restated on the page; scoped to CLASS's carried south-Simcoe footprint, which "
            "does NOT include Barrie or Orillia."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_scrcs_resource_consultation",
        name=(
            "Simcoe County Resource Consultation Services (SCRCS)"
        ),
        short_name="Simcoe County Resource Consultation Services",
        plain_language_summary=(
            "If your child has extra needs at daycare, before-and-after-school care or a "
            "licensed camp, a resource consultant can come in and work with the "
            "educators, at no cost to you. Ask your childcare centre to bring them in, or "
            "call 1-888-399-8394. The door is your child's LICENSED programme."
        ),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="CLH Developmental Support Services, on behalf of the County of Simcoe",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="0", age_max="12", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Resource Consultants are a dedicated team of CHILD DEVELOPMENTAL "
            "SPECIALISTS WHO WORK ALONGSIDE EDUCATORS TO SUPPORT THE INCLUSION OF CHILDREN WITH "
            "SPECIAL NEEDS IN LICENSED CHILD CARE SETTINGS, INCLUDING HOME CHILD CARE, CAMPS AND "
            "APPROVED CHILDREN'S RECREATION PROGRAMS.' No diagnosis is required. ⚠ THE ENTRY POINT "
            "IS THE CHILD'S LICENSED PROGRAMME, NOT THE FAMILY."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "No cost to the family. The County publishes, verbatim: 'Services are free "
            "and funded through the County of Simcoe, Ministry of Education, Children's "
            "Treatment Network…' ⚠ That sentence names two ministries that ceased to "
            "exist in 2018-19 — current publication, old text."
        ),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.clhmidland.on.ca/scrcs/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="https://simcoe.ca/residents/children-services/early-intervention/contacts/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "SIX OFFICES, VERBATIM: 'Offices: Midland · Alliston · Barrie · Bradford · Collingwood · "
            "Orillia' — county-wide, naming both separated cities. Head office 230 Aberdeen Blvd, "
            "Unit 9, Midland L4R 5N4. CONTACT: 705-302-0078 · 1-888-399-8394 · info@scrcs.ca, with a "
            "live Formstack childcare consent form linked from the page. ⚠ STORE THE CLH PATH, NOT "
            "THE BRAND DOMAIN: scrcs.ca fails TLS on https (measured 2026-08-20T13:09:06Z) and only "
            "http://www.scrcs.ca/ forwards — and a browser tries https first, so a family clicking "
            "the brand domain gets an error page. clhmidland.on.ca/scrcs/ is the working path. ⚠ THE "
            "LIVE PAGE IS WRITTEN FOR CENTRES, NOT FAMILIES — it opens 'This webpage is created to "
            "provide Licensed Childcare Centres with information on CLH DSS offered services…' — so "
            "translate it for the parent rather than quoting it at them. ⚑ THIS ROW ALSO CARRIES THE "
            "SIMCOE LEG OF THE PROVINCIAL SPECIAL NEEDS RESOURCING COLLABORATIVE (SNRC), because "
            "prog_special_needs_resourcing is a provincial row that renders into the shared core and "
            "opening it is a bigger gate than a Simcoe slice change. THE SIMCOE DELIVERY AGENT IS "
            "CLH DEVELOPMENTAL SUPPORT SERVICES, 1-888-399-8394, confirmed in CLH's own words: "
            "'Supporting infants, toddlers, and children up to the age of 12 through Simcoe County "
            "Resource Consultation Services, Ontario Autism Programs, and Quality Inclusive Support "
            "Services.' SNRC composition, verbatim: 'SNRC Consists of RESOURCE CONSULTANTS, SPEECH & "
            "LANGUAGE THERAPISTS, AND OCCUPATIONAL THERAPISTS' — so the speech and OT limbs come "
            "through the same door. The County bounds the early-intervention side at 'infants and "
            "young children with special needs up to six (6) years old, or those who may be at risk "
            "of experiencing barriers to development, who live in Simcoe County.'"),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_empower_family_support",
        name="Family Support Program including Sibshops — Empower Simcoe",
        short_name="Empower Simcoe Family Support Program",
        plain_language_summary=(
            "SIBSHOPS IS THE FIND HERE, and it is for the sibling who does NOT have a "
            "disability — a group where kids can talk about what it is actually like at "
            "home. Empower also runs a social-skills group for neurodiverse youth 12-16 "
            "with parallel parent support. Five places only: Barrie, Bradford, Innisfil, "
            "Angus and Base Borden."
        ),
        jurisdiction="local_on",
        serves_municipalities="Barrie|Bradford West Gwillimbury|Innisfil|Essa",
        administering_tier="region",
        administering_body="Empower Simcoe",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="0", age_max="18", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability|developmental_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'ELIGIBILITY CRITERIA: CHILDREN (UNDER 18 YEARS OLD) DIAGNOSED "
            "WITH AN INTELLECTUAL DISABILITY WHO ARE LIVING WITHIN THE FAMILY HOME.' Note that the "
            "child with the disability is the eligibility anchor even where the SERVICE is delivered "
            "to their sibling."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Cost is NOT published. Do not assert free.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.empowersimcoe.ca/family-services/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "SIBSHOPS, VERBATIM: 'Sibshops are designed just for SIBLINGS OF KIDS/YOUTH WITH "
            "DISABILITIES or developmental needs. It's a chance to make new friends and talk about "
            "what it's like to have a sibling with a disability or developmental need.' Nothing else "
            "in this landscape serves the non-disabled sibling, and a caregiver rarely thinks to ask "
            "for it — offer it. YOUTH LET'S SOCIALIZE, VERBATIM: 'A social skills program for "
            "NEURODIVERSE YOUTH AGED 12-16, offering sessions on social skills and healthy "
            "sexuality, with parallel support for parents to enhance ongoing development.' ⚠ DO NOT "
            "MERGE THIS WITH EMPOWER'S ADULT FEE-FOR-SERVICE 'Let's Socialize' — same name, "
            "different programme, different funding. ⚠ GEOGRAPHIC AREA, VERBATIM AND NARROW: "
            "'Geographic Area: Barrie, Bradford, Innisfil, Angus, and Base Borden' — FIVE PLACES, "
            "NOT THE COUNTY, and narrower than the same agency's Family Home Program. Angus and CFB "
            "Borden both sit in Essa Township. ROUTE, verbatim: 'To refer to the Family Support "
            "Program, please fill out the Referral form linked below'; familyservicesintake@"
            "empowersimcoe.ca, fax 705-720-1083, 705-726-9082 ext. 2281. FETCH NOTE: "
            "empowersimcoe.ca Cloudflare-403s every robot fetch and loads normally in a real "
            "browser — blocked, not dead."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_empower_family_home",
        name="Family Home Program — Empower Simcoe",
        short_name="Empower Simcoe Family Home Program",
        plain_language_summary=(
            "An alternative living option for children and adults with intellectual "
            "disabilities who cannot, or choose not to, live with their family — as part "
            "of an approved Family Home Provider's household. Contact with the natural "
            "family is encouraged and a social worker monitors the placement. Children "
            "must live in Simcoe County; adults go through DSO."
        ),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Empower Simcoe (MCCSS-funded)",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability|developmental_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'CRITERIA FOR SERVICE: CHILDREN AND YOUTH: MUST BE UNDER 18 YEARS "
            "OLD, HAVE A PRIMARY DIAGNOSIS OF AN INTELLECTUAL DISABILITY, AND RESIDE IN SIMCOE "
            "COUNTY. ADULTS: MUST BE 18 YEARS OR OLDER WITH A PRIMARY DIAGNOSIS OF AN INTELLECTUAL "
            "DISABILITY.' Note the asymmetry: the residency test is stated for children and not for "
            "adults, because the adult route runs through DSO."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Cost is not published. MCCSS-funded.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.empowersimcoe.ca/family-services/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "WHAT IT IS, VERBATIM: 'The Family Home Program offers AN ALTERNATIVE LIVING OPTION FOR "
            "CHILDREN AND ADULTS WITH INTELLECTUAL DISABILITIES WHO CANNOT OR CHOOSE NOT TO LIVE "
            "WITH THEIR FAMILY. This program supports individuals to live as integral members of an "
            "alternative family setting, under the care of an approved Family Home Provider. "
            "MAINTAINING RELATIONSHIPS WITH NATURAL FAMILIES IS ENCOURAGED, AND PLACEMENTS ARE "
            "MONITORED BY A SOCIAL WORKER to ensure all needs are met.' That last clause is what a "
            "parent contemplating this most needs to hear. ⚠ THIS CATCHMENT IS WIDER THAN THE SAME "
            "AGENCY'S OTHER TWO PROGRAMMES — Family Support names five places and Family Relief is "
            "bounded by a described box of roads. Three programmes, three footprints, on one page: "
            "never read one Empower catchment across to another. ROUTE: children through Children's "
            "Case Coordination; adults through DSO 1-855-277-2121 / dsocentraleast@yssn.ca. Empower "
            "705-726-9082."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_waypoint_ccs_dual_diagnosis",
        name=(
            "Community Consultation Service — Dual Diagnosis (Waypoint, Midland)"
        ),
        short_name="Waypoint CCS Dual Diagnosis",
        plain_language_summary=(
            "For someone 16 or over who has BOTH a mental health diagnosis AND a "
            "developmental disability or autism, and significant behavioural difficulty, "
            "Waypoint runs a specialist consultation service from Midland, also virtual. "
            "You cannot refer yourself — it must come from a primary care provider. And "
            "it is not a crisis service."
        ),
        jurisdiction="local_on", serves_municipalities=NSM_15,
        administering_tier="region",
        administering_body="Waypoint Centre for Mental Health Care",
        program_type="direct_service", acquisition_model="discretionary_allocation",
        age_min="16", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="mental_health|intellectual_disability|developmental_disability|autism",
        diagnosis_gate_notes=(
            "Unusually precise, verbatim: 'INDIVIDUALS WHO ARE 16 YEARS OF AGE AND OLDER "
            "WHO HAVE A MENTAL HEALTH DIAGNOSIS, IN ADDITION TO A DIAGNOSIS OF "
            "INTELLECTUAL/DEVELOPMENTAL DISABILITY AND/OR AUTISM SPECTRUM DISORDER AND "
            "WHO ARE EXPERIENCING SIGNIFICANT ADAPTIVE/BEHAVIOURAL CHALLENGES. This "
            "program is specifically for individuals with an identified dual diagnosis.' "
            "Both diagnoses are required."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No fee is published; Waypoint is a public hospital.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.waypointcentre.ca/services/community-consultation-service-dual-diagnosis",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ YOU CANNOT SELF-REFER, VERBATIM: 'REFERRALS TO CCS-DD MUST BE COMPLETED BY A PRIMARY "
            "CARE PROVIDER USING THE WAYPOINT REFERRAL FORM. Completed referral forms need to be "
            "submitted to Waypoint's Central Intake department … or contact Central Intake at "
            "705-549-3181 ext. 2308.' Programme extension 2442; fax 705-526-2426. ⚠ NOT A CRISIS "
            "SERVICE, VERBATIM, AND CARRY THE ALTERNATIVES WITH IT: 'Please Note: CCS-DD is not a "
            "crisis service. If an individual is in need of immediate assistance, please access the "
            "following crisis supports: CANADIAN MENTAL HEALTH ASSOCIATION CRISIS LINE: 705-728-5044 "
            "· Call or text 9-8-8 for the Suicide Crisis Helpline · 9-1-1 · Visit the nearest "
            "emergency department.' ⚠ CATCHMENT GRAIN: THE PAGE PUBLISHES NO CATCHMENT. What it "
            "gives is a LOCATION, verbatim: 'The hours of operation are Monday to Friday from 8 a.m. "
            "to 4 p.m. at the Community Health Hub (287 Bayshore Dr., Midland). Services are also "
            "available virtually or by telephone.' Waypoint's service list elsewhere is North Simcoe "
            "Muskoka-framed, and NSM does NOT include Bradford, Alliston or Tottenham — they are on "
            "the Central side of the Highway-89 line. Tell a south-Simcoe family the location and "
            "the virtual option and let them ask; do not assert a county-wide catchment the source "
            "does not give."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_cmha_simcoe_justice_supports",
        name="Justice-facing mental health supports — CMHA Simcoe County Branch",
        short_name="CMHA Simcoe justice supports",
        plain_language_summary=(
            "CMHA Simcoe County names intellectual disability, acquired brain injury and "
            "FASD explicitly in the eligibility for its Release from Custody programme. "
            "Court Support and Diversion covers Simcoe residents 16 and over, with a "
            "youth stream for 12-17 in Barrie, Orillia, Midland and Collingwood. "
            "Referrals can be made by anyone, INCLUDING YOURSELF, and it is free."
        ),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Canadian Mental Health Association — Simcoe County Branch",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="12", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="mental_health|intellectual_disability|developmental_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20, Release from Custody: for people '16 years of age or older… with a "
            "mental illness/mental disorder (e.g. psychiatric illness, INTELLECTUAL DISABILITY, "
            "ACQUIRED BRAIN INJURY, FASD, etc.)'. Court Support and Diversion: 16+, Simcoe "
            "residents, with a 12-17 youth stream 'attending Court in Barrie, Orillia, Midland and "
            "Collingwood'."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Free.",
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://cmhastarttalking.ca/adult-services/court-support-and-diversion/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="https://cmhastarttalking.ca/adult-services/",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "SELF-REFERRAL ACCEPTED, VERBATIM: 'Referrals can be made by anyone, including "
            "self-referrals.' Court office (705) 739-6577; Release from Custody (705) 733-2113. "
            "⚠ THREE FURTHER STREAMS ON THE SAME ROSTER ARE GATEKEEPER-ONLY AND MUST BE LABELLED AS "
            "SUCH, or a family will try a door that does not open for them: the Transitional "
            "Rehabilitation Housing Program (referrals 'can only be made by the Director' of "
            "Waypoint Regional Forensics), the Forensic Supportive Housing Program (an Ontario "
            "Review Board disposition is required) and Adult Pre-Charge Diversion ('the investigating "
            "Officer will complete the referral form'). A Dual Diagnosis Case Management stream also "
            "exists on the roster; its own page was not opened and it is on the phone ledger. "
            "Currency: the Court Support page's WordPress modification stamp is 2026-08-12."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ COUNTY ROW (shelf §3) ══════════════
    P(
        program_id="prog_simcoe_temporary_care_assistance",
        name="Temporary Care Assistance — County of Simcoe",
        short_name="Simcoe Temporary Care Assistance",
        plain_language_summary=(
            "If you are raising a child who is not your own — a grandchild, a niece, a "
            "nephew — and no agency is paying you to do it, the County can issue monthly "
            "assistance FOR THE CHILD. Your own income and assets are not looked at; the "
            "test is the child's. Call 705-722-3132."
        ),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="County of Simcoe — Ontario Works",
        program_type="income_support", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="true",
        is_means_tested="true", means_tested_on="child_income_and_assets_only",
        eligible_diagnosis_categories="any",
        diagnosis_gate_notes=(
            "⚠ A DISABILITY-ADJACENT ROW, NOT A DISABILITY ROW — there is no disability "
            "eligibility prose here and the hook is caregiving. What earns it a place: a "
            "grandparent raising a disabled grandchild qualifies on the CHILD'S means "
            "rather than their own, and receipt of Temporary Care Assistance is "
            "independently named by the County's child care page as a qualifying route "
            "into fee subsidy."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "Verbatim: 'The maximum amount of assistance… is $274 FOR THE FIRST CHILD AND "
            "$224 FOR EACH ADDITIONAL CHILD. The maximum amount of assets a child in "
            "temporary care can have is $500 PER CHILD.' Monthly maxima as published "
            "2026-08-20; rates are set provincially and change."
        ),
        application_lifecycle="ongoing_reimbursement", renewal_interval_years="",
        legislation_reference="Ontario Works Act, 1997",
        overview_url="https://simcoe.ca/residents/ontario-works/financial-assistance/",
        amount_url="https://simcoe.ca/residents/ontario-works/financial-assistance/",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "FULL ELIGIBILITY, VERBATIM: 'Temporary Care Assistance refers to assistance that is "
            "available to an adult who is caring for a child who is NOT THEIR NATURAL OR ADOPTED "
            "CHILD and they are not receiving money to provide for the child's basic needs from "
            "another agency such as the Children's Aid Society. THE INCOME AND ASSETS OF THE ADULT "
            "APPLYING FOR TEMPORARY CARE ASSISTANCE IS NOT TAKEN INTO CONSIDERATION when determining "
            "eligibility for Temporary Care Assistance.' The carer-income exemption is the whole "
            "point — a working grandparent is not disqualified by their wage. CONTACT: 705-722-3132, "
            "any County Ontario Works office. Currency: the same live page publishes current EFT "
            "overpayment-repayment instructions (owpayments@simcoe.ca) and the current Advanced Age "
            "Allowance figure; there is no rate table on the page, so currency rests on the "
            "maintained site and dated operational content."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),

    # ══════════════ ASSOCIATIONS, PATHWAYS AND INSTITUTIONS (shelf §5) ══════════════
    P(
        program_id="prog_simcoe_infant_early_childhood_mh_pathway",
        name=(
            "Simcoe infant and early childhood mental health pathway (0 to 3.8)"
        ),
        short_name="Simcoe infant/early-childhood mental health pathway",
        plain_language_summary=(
            "A mapped pathway of care for babies and toddlers up to about four whose "
            "emotional or social development is a worry, built by Simcoe agencies with "
            "SickKids. Two front doors and the language decides which: in FRENCH call La "
            "Clé at 705 549-3116 ext. 7162; in ENGLISH call Healthy Babies Healthy "
            "Children at 705 721-7520 ext. 6850."
        ),
        jurisdiction="local_on", serves_municipalities=SIMCOE_18,
        administering_tier="region",
        administering_body="Comité de la mise en œuvre du comté de Simcoe (SCIC), co-chaired from Family Connexions of Simcoe Muskoka and EarlyON Child and Family Centre – Simcoe North",
        program_type="service_eligibility_gateway", acquisition_model="gateway",
        age_min="0", age_max="4", gateway_program_id="", is_gateway="true",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="mental_health|developmental_disability",
        diagnosis_gate_notes=(
            "No diagnosis required — the pathway exists to identify. Verbatim: 'Les "
            "principaux organismes du comté de Simcoe … se sont associés au programme de "
            "promotion de la santé mentale des nourrissons et des jeunes enfants du "
            "SickKids afin de créer un parcours des soins… de 0 à 3,8 ans.' Screening "
            "instruments: ASQ-3 and ASQ:SE-2, leading to a 'Plan de soutien au "
            "développement'."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="No fee — the two entry-point services are publicly funded.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://lacle.ca/enfance-famille/onyva/sante-mentale-infantile/",
        amount_url="",
        eligibility_url="https://lacle.ca/wp-content/uploads/2025/05/Parcours-en-sante-mentale.pdf",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "TWO-LANGUAGE ROUTE, VERBATIM: 'Pour obtenir un aiguillage vers un service EN FRANÇAIS, "
            "appelez La Clé au 705 549-3116, poste 7162.' · 'Pour obtenir un aiguillage vers un "
            "service EN ANGLAIS, appelez le programme « Bébés en santé, enfants en santé » au 705 "
            "721-7520, poste 6850.' A third named entry point on the pathway map is Family "
            "Connexions of Simcoe Muskoka, which completes the ASQ and development support plan "
            "in-house or refers on. ⚑ WHY THIS IS NOT ONLY A FRANCOPHONE ROW: the ENGLISH referral "
            "line is Healthy Babies Healthy Children at the health unit — published on a francophone "
            "agency's page and on a SickKids-edited map, and appearing nowhere in the County's own "
            "early-intervention material. An English-speaking Simcoe family would never find it. "
            "OWNERSHIP: carry the two ORGANISATIONS, not the two personal names in the user guide — "
            "the guide is dated March 2025 and staff move. The map is stamped 'Édité par SickKids : "
            "Février 2025'. A SECOND PATHWAY for ages 3.9 to 6 is stated as in development, so the "
            "3.8 ceiling is a current limit rather than a permanent one."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_special_olympics_south_simcoe",
        name="Special Olympics South Simcoe",
        short_name="Special Olympics South Simcoe",
        plain_language_summary=(
            "Year-round sport for children, youth and adults with an intellectual disability across "
            "Adjala-Tosorontio, Essa, New Tecumseth, Cookstown and CFB Borden. Softball and bocce "
            "run in the summer out of Alliston. Contact Hellaina Rothenburg on 1-888-333-5515 ext. "
            "276. Costs are not published — ask."),
        jurisdiction="local_on",
        serves_municipalities="Adjala-Tosorontio|Essa|New Tecumseth|Innisfil",
        administering_tier="region",
        administering_body="Special Olympics Ontario — South Simcoe District Community",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability",
        diagnosis_gate_notes=(
            "Verbatim: 'Dedicated to enriching the lives of individuals in South Simcoe "
            "WITH INTELLECTUAL DISABILITIES through the power of sport' and it 'offers "
            "sports activities for CHILDREN, YOUTH, AND ADULTS WITH INTELLECTUAL "
            "DISABILITIES.' ⚠ DO NOT SHIP 'EIGHT YEARS OF AGE OR OLDER' AS AN ELIGIBILITY "
            "RULE — it is not on the community page and could not be located anywhere on "
            "Special Olympics Ontario's live site on 2026-08-20."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Cost is not published anywhere on the community page. Say 'not published; ask' — do not say free. On the phone ledger.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://southsimcoe.specialolympicsontario.ca/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "CATCHMENT VERBATIM, AT MUNICIPALITY GRAIN: 'South Simcoe District Community of Special "
            "Olympics has a very broad service area which includes: The Township of "
            "Adjala-Tosorontio · The Township of Essa · The Town of New Tecumseth · Cookstown (Town "
            "of Innisfill) · and CFB BORDEN.' [sic on 'Innisfill'.] A looser second sentence on the "
            "same page adds 'the Angus, Borden, Alliston, Beeton, Tottenham, & South Simcoe areas, "
            "as well as other places not specifically listed here.' ⚑ CFB BORDEN REACHES A "
            "MILITARY-FAMILY POPULATION NOTHING ELSE IN LAYER 1 REACHES — a posted family with a "
            "child with an intellectual disability has almost nothing else named for them here. "
            "SEASONS, phrased with their year: the 2026 softball season was published as starting "
            "May 21, 2026 at Alliston Union Public School, Thursday evenings 6:30–8 pm, and the 2026 "
            "bocce season as starting May 26, 2026 at the Nottawasaga Inn in Alliston. ⚠ THE WINTER "
            "ENTRIES ON THE SAME PAGE ARE STALE AT 2024-2025 — carry the summer sports as current "
            "and do not restate the winter schedule as live. CONTACT: Hellaina Rothenburg, "
            "1-888-333-5515 ext. 276, HellainaR@specialolympicsontario.com; bocce "
            "southsimcoe.bocce@specialolympicsontario.ca. Corroborated on Special Olympics Ontario's "
            "own Central Ontario district page, news-fresh to 2026-08-15."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_special_olympics_orillia",
        name="Special Olympics Orillia",
        short_name="Special Olympics Orillia",
        plain_language_summary=(
            "Sport in Orillia for people with an intellectual disability — 129 community "
            "athletes and 58 school-based athletes across 12 sports, accommodating ages 8 "
            "to 65 and over. Email the registrar at "
            "orillia.registrar@specialolympicsontario.ca, and check which sports are "
            "actually running this season before promising a child anything."
        ),
        jurisdiction="local_on", serves_municipalities="Orillia",
        administering_tier="region",
        administering_body="Special Olympics Ontario — Orillia Community",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Special Olympics Orillia (SOO) is dedicated for people with AN "
            "INTELLECTUAL DISABILITY' and 'We accommodate athletes AGES 8 TO 65 + YEARS. … In "
            "Orillia we have 12 sports to offer.' ⚠ READ THE AGE LINE CORRECTLY: 'ages 8 to 65+' is "
            "an ACCOMMODATION STATEMENT, not a gate — it says who they serve, not who is excluded. "
            "Do not turn it into an eligibility rule."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Cost is not published. On the phone ledger.",
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://orillia.specialolympicsontario.ca/",
        amount_url="",
        eligibility_url="",
        apply_url="https://orillia.specialolympicsontario.ca/registration",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ CURRENCY HOLDS ONLY AT DISTRICT GRAIN, AND THE ROW MUST SAY SO. The Orillia community "
            "site's newest dated content is from 2020 and its own /contact-us path 404s. What is "
            "current is Special Olympics Ontario's own Central Ontario district page, loaded "
            "2026-08-20 with news items to 2026-08-15, which lists Orillia as a current community "
            "with a staffed coordinator seat. THAT EVIDENCES THAT THE COMMUNITY EXISTS AND IS "
            "STAFFED — NOT THAT ANY PARTICULAR SPORT IS RUNNING THIS SEASON. Offer it on that basis "
            "and tell the family to confirm. CONTACT: lead with the registrar, "
            "orillia.registrar@specialolympicsontario.ca, published on the community site; the "
            "generic seat orillia.coordinator@specialolympicsontario.ca is on the district page with "
            "no person named for Orillia. The registration page's only currency signal is 'We "
            "welcome new Athletes and Volunteers anytime during the session.'"),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_challenger_baseball_barrie",
        name="Challenger Baseball — Barrie Minor Baseball Association",
        short_name="Challenger Baseball (Barrie)",
        plain_language_summary=(
            "Adaptive baseball in Barrie for children and youth aged 5 to 18 living with physical "
            "and/or cognitive disabilities, at Painswick C off Ashford Drive. There was no cost to "
            "players in 2026 because the Jays Care Foundation covered it — confirm the current "
            "season's fee rather than assuming it repeats. Space is limited."),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="Barrie Minor Baseball Association (Jays Care Challenger network)",
        program_type="direct_service", acquisition_model="entitlement",
        age_min="5", age_max="18", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="physical_disability|intellectual_disability|developmental_disability|autism",
        diagnosis_gate_notes=(
            "Verbatim 2026-08-20: 'Challenger Baseball is an adaptive baseball program specifically "
            "designed to empower CHILDREN, YOUTH AND ADULTS LIVING WITH PHYSICAL AND/OR COGNITIVE "
            "DISABILITIES.' The Barrie programme states ages 5 to 18 and that 'Space is limited.' "
            "Catchment grain: NO RESIDENCY RULE IS PUBLISHED — it is venue-scoped, at Painswick C "
            "off Ashford Drive in Barrie, not residency-scoped."),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes=(
            "⚠ PHRASE THE FEE WAIVER WITH ITS YEAR, verbatim: 'There is NO COST TO "
            "PLAYERS IN 2026 thanks to the Jays Care Foundation.' Do not ship 'free' "
            "unqualified — confirm the current season."
        ),
        application_lifecycle="periodic", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://barriebaseball.com/challenger-baseball-2/",
        amount_url="https://barriebaseball.com/challenger-baseball-2/",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "⚠ DEDUP — THIS IS NOT THE BARRIE INTEGRATED BASEBALL ASSOCIATION. Two different "
            "organisations play at the same Painswick diamonds with complementary age bands: "
            "Challenger Baseball is 5-18 and was free in 2026; Barrie Integrated Baseball is adults "
            "18+ at $100 a season (barrieintegratedbaseball.com). Offer both and never merge them — "
            "a family with an 19-year-old sent to Challenger is sent to the wrong one. SEASON, with "
            "its year: the 2026 season was published as 'July 8 - August 26, 2026, Wednesdays at "
            "5:30pm OR 7:00pm at Painswick C'. Venue detail worth carrying for a family without a "
            "car: next to Saint John Paul School / St. Peter's SS, bus stop Yonge St. @ Ashford Dr. "
            "CONTACT: Barrie Minor Baseball, PO Box 28074, Barrie · info@barriebaseball.com · a "
            "'Register Now!' link on the page. Footer © 2026."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
    P(
        program_id="prog_georgian_college_cice",
        name=(
            "Community Integration through Co-operative Education (CICE) — Georgian "
            "College Barrie"
        ),
        short_name="Georgian College CICE (Barrie)",
        plain_language_summary=(
            "A two-year Ontario College certificate for students who need curriculum "
            "modification, accommodation and a Learning Facilitator, with three field "
            "placements. Within Simcoe it runs at the Barrie campus only. First-year "
            "enrolment is limited, and entry needs an Advocate Reference Form and an "
            "admissions interview."
        ),
        jurisdiction="local_on", serves_municipalities="Barrie",
        administering_tier="single_tier",
        administering_body="Georgian College",
        program_type="education", acquisition_model="discretionary_allocation",
        age_min="", age_max="", gateway_program_id="", is_gateway="false",
        is_means_tested="false", means_tested_on="",
        eligible_diagnosis_categories="intellectual_disability|developmental_disability|any",
        diagnosis_gate_notes=(
            "⚠ THE GATE IS FUNCTIONAL, NOT A NAMED DIAGNOSIS. Verbatim: 'designed for "
            "STUDENTS WITH DIVERSE LEARNING CHALLENGES WHO REQUIRE ACADEMIC "
            "ACCOMMODATIONS AND MODIFICATIONS.' Applicants must 'DEMONSTRATE ACADEMIC "
            "NEEDS WHICH REQUIRE CURRICULUM MODIFICATION, ACCOMMODATION, AND LEARNING "
            "FACILITATOR SUPPORT IN ORDER TO SUCCEED' and 'DEMONSTRATE A LEVEL OF "
            "INDEPENDENCE THAT DOES NOT REQUIRE CONSTANT SUPERVISION'. Entry: OSSD/OSSC, "
            "or 19+ on the first day."
        ),
        typical_annual_value_low="", typical_annual_value_high="",
        typical_annual_value_notes="Tuition is not published on the programme page; it links to Georgian's general tuition and fees page, and points to OSAP and to 'awards, scholarships and bursaries'.",
        application_lifecycle="one_time", renewal_interval_years="",
        legislation_reference="",
        overview_url="https://www.georgiancollege.ca/academics/full-time-programs/community-integration-through-co-operative-education-cice/",
        amount_url="",
        eligibility_url="",
        apply_url="",
        contact_url="",
        last_verified_date=VERIFIED, confidence="high",
        notes=(
            "TWO GATES EASILY MISSED, VERBATIM: 'FIRST-YEAR ENROLMENT IS LIMITED; SATISFYING MINIMUM "
            "ENTRANCE REQUIREMENTS DOES NOT GUARANTEE ADMISSION', and 'Students may be required to "
            "obtain a CRIMINAL REFERENCE/VULNERABLE SECTOR CHECK for their CICE field placements'. "
            "SELECTION PROCESS, verbatim: 'have a third party complete an ADVOCATE REFERENCE FORM; "
            "book and attend a PROGRAM ADMISSIONS INTERVIEW where they will be asked to complete "
            "comprehension exercises and answer questions about themselves.' The Advocate Reference "
            "Form needs someone lined up — start early. CAMPUS, phrased true in both windows: CICE "
            "is offered at Georgian's Barrie campus and at Owen Sound, which is outside Simcoe; "
            "Georgian's own footer campus list today reads Barrie · Midland · Orangeville · Owen "
            "Sound, with NO Orillia campus. ⚑ GRADUATE CAVEAT WORTH CARRYING BECAUSE IT SHAPES "
            "EXPECTATIONS, verbatim: 'Students may choose to apply to other college programs after "
            "completing the program provided admission requirements are met. ALL OTHER COLLEGE "
            "PROGRAMS ARE COMPLETED WITHOUT MODIFICATION OR LEARNING FACILITATOR SUPPORT.' Also: a "
            "Bring-Your-Own-Device requirement. CONTACT: CICE@georgiancollege.ca. The phone number "
            "circulating in directories is not on the programme page; ship the email."),
        action_url="", appeal_window="", retroactive_window="", alt_action_urls="",
        funding_period_rules="", program_mechanics="",
    ),
]


NEW_RESOURCES = [
    # ══════════════ THE LIBRARY AXIS — the systems behind the programme rows above ══════════════
    {
        "resource_id": "loc_barrie_public_library",
        "name": "Barrie Public Library",
        "short_name": "Barrie Public Library",
        "plain_language_summary": (
            "The library for the largest city in the Simcoe area, and the one running the "
            "Visiting Library Service — the rare service written for the caregiver. It "
            "also lends Autism Canada sensory kits and DAISY players, and staff will "
            "register you for CELA in person or by phone. 705-728-1010."
        ),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Barrie|Oro-Medonte",
        "service_system_region": "",
        "administers_programs": "prog_barrie_visiting_library_service|prog_barrie_library_sensory_kits",
        "parent_org": "City of Barrie",
        "address": "",
        "phone": "705-728-1010",
        "overview_url": "https://www.barrielibrary.ca/about-bpl/accessibility",
        "intake_url": "https://www.barrielibrary.ca/about-bpl/get-a-card",
        "contact_url": "https://www.barrielibrary.ca/about-bpl/accessibility",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CELA ROUTE, VERBATIM 2026-08-20: 'As a member of the Centre for Equitable Library "
            "Access (CELA), the Barrie Public Library offers access to over 300,000 items to anyone "
            "who has a visual, physical, or learning disability that prevents them from reading "
            "conventional print.' DAISY: 'available for patrons who self-declare and register with "
            "Centre for Equitable Library Access (CELA), or have a current CNIB card. LIBRARY STAFF "
            "CAN HELP PATRONS REGISTER IN PERSON OR BY TELEPHONE.' That staff-assisted registration "
            "is the operational detail CELA's own site does not give, and it is what makes the "
            "difference for someone who cannot do the form alone. Route: 'To set up an account with "
            "CELA, please ask staff at any of the service desks for assistance.' DAISY disc players "
            "are borrowable from the Library of Things. ASSISTIVE TECHNOLOGY named on the "
            "accessibility page: Morphic, Helperbird, OpenDyslexia fonts, NVDA, document magnifiers, "
            "large-print keyboards, and ASL interpretation on notice. MEMBERSHIP: free to Barrie and "
            "Oro-Medonte residents plus those who 'Work in Barrie · Attend school in Barrie "
            "(Kindergarten to post-secondary) · Own property or a business in Barrie · Belong to "
            "Midland or Orillia Public Library AND live in Midland or Orillia · LIVE ON A FIRST "
            "NATIONS RESERVE · ARE MILITARY PERSONNEL STATIONED AT CFB BORDEN'; otherwise $100/yr. "
            "Fine-free — 'we no longer have late fees'. ⚠ A MEMBERSHIP RULE IS NOT A DELIVERY RULE: "
            "Oro-Medonte residents get a free card here, and NOTHING IS CLAIMED about whether the "
            "Visiting Library Service delivers to Oro-Medonte addresses. That question is the top "
            "item on the Simcoe phone ledger. CONTACT: 705-728-1010 · askus@barrielibrary.ca · "
            "vls@barrielibrary.ca for the visiting service. Footer © 2026. Street address is not "
            "carried because it was not verified in this pass — route by phone or the website."),
    },
    {
        "resource_id": "loc_orillia_public_library",
        "name": "Orillia Public Library",
        "short_name": "Orillia Public Library",
        "plain_language_summary": (
            "Home delivery for people who cannot get in, three borrowable DAISY players, "
            "and the one library here whose own words settle the age question about "
            "accessible formats: 'Eligible patrons of all ages.' Free membership in "
            "Orillia, Oro-Medonte and Severn, and for Chippewas of Rama First Nation. "
            "705-325-2338."
        ),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Orillia|Oro-Medonte|Severn|Ramara",
        "service_system_region": "",
        "administers_programs": "prog_orillia_visiting_library_service",
        "parent_org": "City of Orillia",
        "address": "36 Mississaga Street West, Orillia, ON L3V 3A6",
        "phone": "705-325-2338",
        "overview_url": "https://www.orilliapubliclibrary.ca/about-us/accessibility/",
        "intake_url": "https://www.orilliapubliclibrary.ca/about-us/library-memberships/",
        "contact_url": "https://www.orilliapubliclibrary.ca/about-us/accessibility/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CELA, VERBATIM 2026-08-20, and this is the sentence that settles a question no other "
            "source in the area settles: 'CELA provides services to public library members with "
            "print disabilities. ELIGIBLE PATRONS OF ALL AGES will find a broad range of choices "
            "including audio, braille, e-text and described video, delivered both physically and "
            "digitally, depending on the your preference.' [sic] DAISY, verbatim: 'The Library has "
            "THREE DAISY PLAYERS available to be borrowed by library card holders for up to four "
            "weeks at a time. DAISY players are portable CD players with brightly coloured tactile "
            "buttons that make them ideal for patrons who have trouble reading regular print.' "
            "ASSISTIVE TECHNOLOGY named: speech-to-text, NVDA, Google text-to-speech, headsets, a "
            "ZoomText large-print keyboard, a trackball mouse and BrowseAloud. ⚠ ONE SUB-CLAIM IS "
            "REJECTED AND MUST NOT BE CARRIED: the Digital Membership was previously described as "
            "being for people 'currently unable to visit the Library' — A DISABILITY-RELEVANT "
            "ROUTE. THE PAGE HAS BEEN REWRITTEN AND THAT SENTENCE IS GONE. Today's eligibility is "
            "purely geographic: 'You are eligible to apply for a free Digital Membership if you live "
            "or own property in the City of Orillia, Township of Oro-Medonte, or Township of Severn, "
            "or if you are a member of the Chippewas of Rama First Nation', plus 'if you already "
            "have a Library card, you do not need to sign up for a Digital Membership.' Do not offer "
            "it as a disability route. MEMBERSHIP, verbatim: free 'if you live or own property in "
            "the City of Orillia, Township of Oro-Medonte or Township of Severn. Chippewas of Rama "
            "First Nation are also eligible… (By mutual agreement, OPL invoices each township "
            "directly for its residents' memberships.)' Reciprocal both ways with Barrie and "
            "Midland; Georgian College and Lakehead students, faculty and staff free. Paid: $15 for "
            "one month individual, $80 for six months family. CONTACT: 705-325-2338 main · "
            "705-325-2556 accessibility, DAISY and the visiting service · 705-325-2339 digital "
            "memberships · info@orilliapubliclibrary.ca · fax 705-327-1744."),
    },
    {
        "resource_id": "loc_innisfil_idealab",
        "name": "Innisfil ideaLAB & Library",
        "short_name": "Innisfil ideaLAB & Library",
        "plain_language_summary": (
            "Innisfil's library runs the only bookable sensory room in the area, a monthly home "
            "delivery service, and the clearest explanation anywhere in this county of who counts as "
            "having a print disability — including the boundary that stops a wrong recommendation. "
            "705-431-7410 · accessibility@innisfilidealab.ca."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Innisfil",
        "service_system_region": "",
        "administers_programs": "prog_innisfil_library_sensory_room|prog_innisfil_home_library_service",
        "parent_org": "Town of Innisfil",
        "address": "967 Innisfil Beach Road, Innisfil, ON",
        "phone": "705-431-7410",
        "overview_url": "https://www.innisfilidealab.ca/accessibility-at-the-library/",
        "intake_url": "https://www.innisfilidealab.ca/cela/",
        "contact_url": "https://www.innisfilidealab.ca/accessibility-at-the-library/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ THE BEST PRINT-DISABILITY EXPLAINER IN THE AREA, VERBATIM 2026-08-20, AND THE LAST "
            "SENTENCE PREVENTS A WRONG RECOMMENDATION: 'A print disability is a learning, physical, "
            "or visual disability that prevents a person from reading conventional print. More "
            "specifically, a print disability can be a: LEARNING DISABILITY: An impairment relating "
            "to comprehension — Examples: Dyslexia, ADHD, Aphasia. PHYSICAL DISABILITY: The "
            "inability to hold or manipulate a book — Examples: Unable to hold a book or turn a "
            "page, Arthritis, Cerebral Palsy, Parkinson's Disease. VISUAL DISABILITY: Severe or "
            "total impairment of sight… Examples: Astigmatism, Macular Degeneration, Diabetic "
            "Retinopathy, Glaucoma, Cataracts.' And the boundary: 'A PRINT DISABILITY, AS DEFINED IN "
            "THE CANADIAN COPYRIGHT ACT, DOES NOT INCLUDE READING DIFFICULTIES THAT RESULT FROM LOW "
            "LITERACY LEVELS.' Use this explainer when a caregiver is deciding whether a family "
            "member qualifies at ANY library, not only this one. CELA partnership, verbatim: 'The "
            "Innisfil ideaLAB & Library partners with the Centre for Equitable Library Access (CELA) "
            "to further increase our accessible collection and provide accessible materials to "
            "patrons with print disabilities and professionals who work with people with print "
            "disabilities', for all ages, free with membership. Also: 'CELA members with proof of "
            "disability can also borrow from Bookshare (a US-based accessible online library)'. "
            "CONTACT GAP CLOSED: 705-431-7410 and accessibility@innisfilidealab.ca now appear on the "
            "accessibility page under 'Feedback may be directed to'. ⚠ The CELA page's own "
            "modification stamp is old (2023-04-05); the parent accessibility page, modified "
            "2026-08-04, restates the partnership, so the service is current."),
    },
    {
        "resource_id": "loc_bwg_library",
        "name": "Bradford West Gwillimbury Public Library and Cultural Centre",
        "short_name": "Bradford WG Public Library",
        "plain_language_summary": (
            "Bradford's library lends an Autism Canada sensory kit, reader pens and light therapy "
            "lamps, and holds a growing CELA deposit collection of DAISY audiobooks plus two "
            "borrowable VictorReader players. Free with a library card. 905-775-3328 ext. 6100."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Bradford West Gwillimbury",
        "service_system_region": "",
        "administers_programs": "prog_bwg_library_sensory_kits",
        "parent_org": "Town of Bradford West Gwillimbury",
        "address": "425 Holland Street West, Bradford, ON L3Z 0J2",
        "phone": "905-775-3328",
        "overview_url": "https://bradford.library.on.ca/iguana/www.main.cls?surl=accessibility",
        "intake_url": "",
        "contact_url": "https://bradford.library.on.ca/iguana/www.main.cls?surl=accessibility",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CELA DEPOSIT COLLECTION AND DAISY HARDWARE, VERBATIM 2026-08-20, with the operational "
            "layer CELA's own site does not give: 'The Bradford West Gwillimbury Public Library "
            "maintains a continually growing Centre for Equitable Library Access Program (CELA) "
            "deposit collection including DAISY audiobooks and magazines. THESE CAN BE BORROWED FOR "
            "6 WEEKS AT A TIME AND CAN BE RENEWED ONCE. At present, the Library owns TWO VICTORREADER "
            "DAISY PLAYBACK DEVICES. These devices can be borrowed for six (6) weeks at a time and "
            "can be renewed multiple times. IF A DEVICE IS NOT AVAILABLE, PLEASE PLACE A HOLD ON "
            "IT.' The two VictorReaders were 'generously supplied by the Friends of the Bradford "
            "West Gwillimbury Public Library'. Alternate formats listed: large print, a literacy "
            "collection, audiobooks, eBooks and eAudiobooks. BUILDING ACCESSIBILITY is unusually "
            "specific: five priority parking spaces, automatic openers at all first-floor washroom "
            "entrances, a family washroom. MEMBERSHIP: free and reciprocal with New Tecumseth, "
            "Caledon, Essa, Innisfil and King Township. 425 Holland Street West L3Z 0J2 · "
            "905-775-3328 ext. 6100 · bwgmailbox@bradford.library.on.ca. Footer '© 2026'. ⚠ The "
            "short domain bwglibrary.ca does not resolve; use bradford.library.on.ca. Fetch note: "
            "both Iguana URLs were recorded as browser-only in earlier research and are curl-"
            "fetchable as of 2026-08-20."),
    },
    {
        "resource_id": "loc_collingwood_library",
        "name": "Collingwood Public Library",
        "short_name": "Collingwood Public Library",
        "plain_language_summary": (
            "The only library in the Simcoe area offering NNELS as well as CELA — two "
            "national accessible-format services, so a title missing from one may be in "
            "the other. Also the largest DAISY fleet around, desktop video magnifiers, "
            "and the only infrared assistive listening system in any Simcoe library. "
            "705-445-1571."
        ),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Collingwood",
        "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Town of Collingwood",
        "address": "",
        "phone": "705-445-1571",
        "overview_url": "https://collingwoodpubliclibrary.ca/about/accessibility",
        "intake_url": "",
        "contact_url": "https://collingwoodpubliclibrary.ca/about/accessibility",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ THE ONLY NNELS ROUTE FOUND ANYWHERE IN THE AREA, VERBATIM 2026-08-20: 'Collingwood "
            "Public Library offers access to BOTH Centre for Equitable Library Access (CELA) AND THE "
            "NATIONAL NETWORK FOR EQUITABLE LIBRARY SERVICE (NNELS), which offer a broad range of "
            "titles in a variety of formats including DAISY audio CDs & downloadable DAISY files, "
            "print braille, e-braille, described video, MP3s, PDFs and more.' CELA is a registration "
            "route at eight of the nine library systems swept here; NNELS is at one. If a family "
            "cannot find an accessible edition through CELA, this is the second place to look. Also "
            "verbatim: 'As a member of the Centre for Equitable Library Access (CELA), Collingwood "
            "Public Library offers access to over 300,000 items to anyone who has a visual, "
            "physical, or learning disability that prevents them from reading conventional print.' "
            "MAGNIFIERS: 'The Library has electronic desktop video magnifiers designed to assist "
            "people with low-vision available for use.' HEARING: 'an infrared assistive listening "
            "system that provides personal hearing assistance when background noise or distance from "
            "a sound source makes hearing difficult' — the only hearing-assistance technology found "
            "in any Simcoe library. Seven DAISY players, the largest fleet in the area. Free with "
            "membership. 705-445-1571, Public Services Desk. Currency: live dated site banner and "
            "live dated programme listings. One stale detail deliberately not carried: the page "
            "still says the public computers run Windows 10."),
    },
    {
        "resource_id": "loc_new_tecumseth_library",
        "name": "New Tecumseth Public Library",
        "short_name": "New Tecumseth Public Library",
        "plain_language_summary": (
            "Three branches — Alliston, Beeton and Tottenham — with CELA registration, two "
            "borrowable Victor Reader DAISY players available at any branch on request, BrowseAloud "
            "on the website, and a Virtual Membership for people who cannot get in. Membership is "
            "free to New Tecumseth and Adjala-Tosorontio residents."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "New Tecumseth|Adjala-Tosorontio",
        "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Town of New Tecumseth",
        "address": "17 Victoria St. E., Alliston, ON L9R 1T3",
        "phone": "705-435-5651",
        "overview_url": "https://ntpl.ca/your-library/accessibility/",
        "intake_url": "https://ntpl.ca/your-library/library-services/",
        "contact_url": "https://ntpl.ca/your-library/accessibility/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CELA AND DAISY, VERBATIM 2026-08-20: 'The Centre for Equitable Library Access (CELA) "
            "Public library service is for Canadians with print disabilities. The CELA collection is "
            "available to any person who has trouble reading print because of a visual, physical or "
            "learning disability.' … 'At present, the New Tecumseth Public Library owns TWO VICTOR "
            "READER DAISY PLAYBACK DEVICES. UPON REQUEST, THESE UNITS CAN BE BORROWED AT ANY OF OUR "
            "BRANCHES.' VIRTUAL MEMBERSHIP, verbatim, with its honest limit: 'It allows you to "
            "explore our virtual collection of online resources from the comfort of your living "
            "room, hospital bed, cottage, or other remote location. PHYSICAL LIBRARY MATERIALS (SUCH "
            "AS PRINT BOOKS/MAGAZINES, DVDS, INTERLIBRARY LOANS ETC.) CANNOT BE BORROWED WITH A "
            "VIRTUAL MEMBERSHIP.' Nobody delivers physical items in this township — the three "
            "branches run no home-delivery service, and that is the gap here. BrowseAloud Plus is "
            "free on the website. ⚠ THERE ARE THREE BRANCHES, and the page contradicts itself, "
            "saying 'both library branches' in one place and 'all three branches' in another. Three: "
            "Memorial Branch (Alliston) 17 Victoria St. E., L9R 1T3, 705-435-5651 · D A Jones Branch "
            "(Beeton) 42 Main St. W., L0G 1A0, 905-729-3726 · Pam Kirkpatrick Branch (Tottenham) 139 "
            "Queen St. N., L0G 1W0, 905-936-2291. MEMBERSHIP, verbatim: 'Membership is FREE to "
            "everyone who lives in or pays property or business taxes in New Tecumseth and the "
            "contracting municipalities of ADJALA-TOSORONTIO, Mono and Mulmur. Library membership is "
            "also FREE to residents of Bradford-West Gwillimbury, Caledon, Essa, Innisfil and King "
            "Township & vice versa through reciprocal borrowing agreements, with the provision of a "
            "membership card from that library as part of the ID presented when registering for a "
            "card.' Non-resident $30/yr. Fine free, except interlibrary loans at $1.00/day. "
            "Currency: the accessibility page's own stamp is old (2023-05-05) but the library is "
            "plainly active — its Adult Programs & Events page was modified 2026-08-17 and the "
            "membership and fine-free rules are current."),
    },

    # ══════════════ THE INDIGENOUS AGENCY BEHIND TWO OF THE PROGRAMME ROWS ══════════════
    {
        "resource_id": "loc_dnaagdawenmag_binnoojiiyag",
        "name": "Dnaagdawenmag Binnoojiiyag Child & Family Services",
        "short_name": "Dnaagdawenmag Binnoojiiyag",
        "plain_language_summary": (
            "An Indigenous child-well-being agency with five offices inside the Simcoe "
            "area — Barrie, Midland, two on Christian Island and one at Rama. Two things "
            "it does are carried nowhere else here: advocating inside the school's "
            "special education process, and acting as authorized representative on "
            "Jordan's Principle, appeals included."
        ),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Barrie|Midland|Tiny|Ramara",
        "service_system_region": "",
        "administers_programs": "prog_dbcfs_education_liaison|prog_dbcfs_jordans_principle",
        "parent_org": "",
        "address": "64 Cedar Pointe Drive, Unit 1405, Barrie, ON L4N 5R7",
        "phone": "1-844-523-2237",
        "overview_url": "https://www.binnoojiiyag.ca/about/communities/",
        "intake_url": "https://www.binnoojiiyag.ca/contact/",
        "contact_url": "https://www.binnoojiiyag.ca/contact/local-offices/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "FIVE OFFICES INSIDE THE TARGET GEOGRAPHY, all verified 2026-08-20: Barrie, 64 Cedar "
            "Pointe Drive, Unit 1405, L4N 5R7 · Midland, 175 Yonge St., L4R 2A7 · Beausoleil First "
            "Nation, 9 Zhingwak Miikan, Christian Island L9M 0A9 · Cedar Point, 3 Dock Lane, "
            "Christian Island (Cedar Point) L9M 0W5 · Rama First Nation, 6036 Rama Road, Suite 300, "
            "L3V 6H6. Head office 517 Hiawatha Line, Hiawatha K9J 0E6. MEMBER COMMUNITIES on its own "
            "page: Beausoleil First Nation and Chippewas of Rama First Nation, alongside Hiawatha "
            "and Alderville. THE GRAIN OF THE CATCHMENT: this is a MEMBER-COMMUNITY service, not a "
            "municipal catchment — the municipalities above are where the offices sit. A "
            "non-Indigenous family in Barrie is not the audience, and saying so plainly is kinder "
            "than a wasted call. Mon–Fri 8:30 a.m.–4:30 p.m. · info@binnoojiiyag.ca. ⚠ Two domains "
            "that circulate — dnaagdawenmag.ca and dbcfs.ca — are DEAD and are not the agency's. "
            "Currency: WordPress modification stamps of 2026-08-17, 2026-07-16 and 2026-07-08; "
            "footer © 2026."),
    },

    # ══════════════ PROVIDERS AND AGENCIES (shelf §2 and §5) ══════════════
    {
        "resource_id": "loc_breaking_down_barriers",
        "name": (
            "Breaking Down Barriers Independent Living Resource Centre"
        ),
        "short_name": "Breaking Down Barriers",
        "plain_language_summary": (
            "The independent-living centre for South Georgian Bay — peer support, "
            "independent-living skills, resources and referrals across Simcoe, Grey and "
            "Bruce, for visible and invisible disabilities alike. They also help you fill "
            "in a Direct Funding application and manage the funding afterwards. (705) "
            "445-1543 ext. 301."
        ),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "Simcoe, Grey and Bruce Counties",
        "administers_programs": "",
        "parent_org": "",
        "address": "234 Ste. Marie St., Collingwood, ON L9Y 3K5",
        "phone": "705-445-1543",
        "overview_url": "https://breakingdownbarriers.ca/",
        "intake_url": "https://breakingdownbarriers.ca/programs-and-services/direct-funding/",
        "contact_url": "https://breakingdownbarriers.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CATCHMENT, VERBATIM 2026-08-20: 'Located in Collingwood, ON, we are an accredited "
            "member of Independent Living Canada and provide a wide range of independent living "
            "skills programs, peer support activities, services and supports, resources and "
            "referrals ACROSS SIMCOE, GREY AND BRUCE COUNTIES.' DISABILITY-GATED IN ITS OWN WORDS: "
            "'Breaking Down Barriers is a registered charity and INCLUSIVE AGENCY SERVING "
            "INDIVIDUALS WITH VISIBLE AND INVISIBLE DISABILITIES. THESE DIVERSE DISABILITIES INCLUDE "
            "PHYSICAL, SENSORY, EMOTIONAL AND INTELLECTUAL.' ⚑ THIS ROW MATTERS DISPROPORTIONATELY "
            "BECAUSE IT COVERS COLLINGWOOD, WASAGA BEACH AND CLEARVIEW, which returned almost "
            "nothing else in the whole Simcoe sweep. ⚠ DIRECT FUNDING — SAY IT THE RIGHT WAY ROUND. "
            "Breaking Down Barriers is NOT the delivery agent or administrator for Ontario's Direct "
            "Funding programme; that claim is refuted by BDB's own words, verbatim: 'BDB SUPPORTS "
            "the Direct Funding Program for Simcoe, Grey and Bruce Counties. We work with individuals "
            "THROUGH THE QUALIFYING PROCESS', and the page links out to the programme's own site — "
            "which an administering agency would not do. Direct Funding is administered by the "
            "Centre for Independent Living in Toronto with a province-wide waitlist, and the 16+ "
            "permanent-physical-disability rule belongs to that provincial programme, not to BDB. "
            "PHRASE IT AS: they help you APPLY and help you MANAGE the funding once you have it — "
            "never as 'delivers' or 'administers'. (The corresponding contact addition to "
            "prog_direct_funding is deferred: that row is provincial and renders into the shared "
            "core.) Charitable Registration # 11881 7246 RR 0001. 234 Ste. Marie St. L9Y 3K5 · "
            "(705) 445-1543 ext 301 · fax (705) 445-1656 · toll free 1-800-843-6943. Currency: a "
            "'2026-2031 Strategic Plan', a '2025-2026 Annual General Report' and a live event "
            "calendar carrying events in the week of verification."),
    },
    {
        "resource_id": "loc_community_connection_211",
        "name": "Community Connection — 211 Central East Ontario",
        "short_name": "Community Connection (211 Central East)",
        "plain_language_summary": (
            "Dialling 2-1-1 in Simcoe reaches Community Connection, the local 211 operator, any hour "
            "of the day, and you can text it too. If your phone cannot dial three digits — some "
            "prepaid and VoIP lines cannot — use 1-877-330-3213."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "Central East Ontario (211)",
        "administers_programs": "",
        "parent_org": "",
        "address": "199 Campbell Street, Collingwood, ON L9Y 4J9",
        "phone": "2-1-1",
        "overview_url": "https://communityconnection.ca/",
        "intake_url": "https://cc.search211.ca/",
        "contact_url": "https://communityconnection.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ THIS IS A ROUTING SURFACE, NOT A DISABILITY PROGRAMME, and it must never be rendered "
            "as though it had a disability gate. It ships under the same class rule as the other "
            "carried 211 bodies: an information-and-referral service whose 'catchment' means the "
            "geography its index covers. ⚠ AND IT IS NOT A 211central.ca BODY — that platform serves "
            "the Toronto and York side. The Simcoe records live at cc.search211.ca. CONTACT: 199 "
            "Campbell Street, Collingwood L9Y 4J9 · 705-444-0040 · 2-1-1 by CALL OR TEXT, 24/7 · "
            "alternate 1-877-330-3213, published because 'Some prepaid phones or VoIP phone services "
            "cannot dial our three-digit phone number' — a detail that decides whether a "
            "low-income family can reach the service at all. Currency: 'Copyright © 2026 Community "
            "Connection' in the live footer. ⚠ STANDING RULE THAT APPLIES TO EVERYTHING SOURCED FROM "
            "THIS INDEX: a 211 record's 'Last Updated' stamp is a REGISTRY STAMP and is not currency "
            "evidence. Several Simcoe rows carry facts that exist only in this index — the Red Cross "
            "meals eligibility and the Highway-89 residency rule among them — and those are "
            "attributed to the directory rather than to the operator."),
    },
    {
        "resource_id": "loc_sciontario_barrie",
        "name": "Spinal Cord Injury Ontario — Barrie region",
        "short_name": "SCI Ontario (Barrie region)",
        "plain_language_summary": (
            "Barrie is a named region on Spinal Cord Injury Ontario's own site, and they serve all "
            "of Ontario. You do not necessarily need a spinal cord injury — directory listings "
            "describe their reach as people whose physical disability affects their mobility, and "
            "their families. Call 1-877-422-1112, or press 1 for service in French."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "Barrie region (SCI Ontario)",
        "administers_programs": "",
        "parent_org": "Spinal Cord Injury Ontario",
        "address": "",
        "phone": "1-877-422-1112",
        "overview_url": "https://www.sciontario.org/",
        "intake_url": "https://www.sciontario.org/contact-us/",
        "contact_url": "https://www.sciontario.org/contact-us/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CATCHMENT, VERBATIM 2026-08-20: the Regional Offices list reads 'Region: BARRIE · "
            "Hamilton & Region · Kingston · London · Mississauga Halton · Ottawa · Peel Dufferin · "
            "Peterborough · Sault Ste. Marie · Sudbury · Thunder Bay · Toronto · Waterloo · York "
            "Region', and the site states 'WE SERVE ALL OF ONTARIO. If you are unsure which region "
            "you fall under and would like to tap into our services, please contact "
            "referrals@sciontario.org or complete this online form.' ⚠ ATTRIBUTE THE BROADER "
            "ELIGIBILITY CLAIM: the useful clause — that support reaches 'People who have a physical "
            "disability that affects their mobility and their families' — is DIRECTORY-SOURCED, not "
            "on SCI Ontario's own pages. It is worth having, because a family assumes the name is "
            "the gate, but say where it comes from. ⚠ THE BARRIE STREET ADDRESS IS 211-ONLY and is "
            "not carried here. CONTACT: Provincial Office 520 Sutherland Drive, Toronto M4G 3V9 · "
            "416-422-5644 · 1-877-422-1112 · info@sciontario.org · referrals@sciontario.org · "
            "SERVICES EN FRANÇAIS: 1-877-422-1112, APPUYER SUR 1. URL note: sciontario.org 301s to "
            "www.sciontario.org; /regional-offices/ is a 404."),
    },
    {
        "resource_id": "loc_osmh_childrens_therapy",
        "name": "Children's Therapy Services — Orillia Soldiers' Memorial Hospital",
        "short_name": "OSMH Children's Therapy Services",
        "plain_language_summary": (
            "For a child from birth to school entry (about six) in the Orillia area with functional "
            "limitations, Orillia Soldiers' Memorial has its own children's therapy service, covered "
            "by OHIP. All intakes go through the Children's Treatment Network on 1-866-377-0286 — "
            "that is the route to use."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_NORTH_8,
        "service_system_region": "Simcoe North",
        "administers_programs": "",
        "parent_org": "Orillia Soldiers' Memorial Hospital",
        "address": "170 Colbourne St W, Orillia, ON L3V 2Z3",
        "phone": "1-866-377-0286",
        "overview_url": "https://www.nsmhealthline.ca/displayService.aspx?id=206467",
        "intake_url": "https://www.ctnsy.ca/",
        "contact_url": "https://simcoe.ca/residents/children-services/early-intervention/contacts/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⚑ WHY THIS ROW EXISTS: Simcoe has TWO children's-therapy hospital services and Layer 1 "
            "carried only RVH in Barrie, so an Orillia or Midland family was being sent to the wrong "
            "hospital. ELIGIBILITY, VERBATIM: 'Eligibility / Target Population: CHILDREN FROM BIRTH "
            "TO SCHOOL ENTRY OR 6 YEARS OF AGE WHO HAVE FUNCTIONAL LIMITATIONS.' COST, VERBATIM: "
            "'Fees: COVERED BY OHIP' — which is not the same as 'free', and is worth saying that way "
            "because it tells a family what to bring. ROUTE, VERBATIM: 'Application: For all "
            "Intakes, contact Children's Treatment Network 1-866-377-0286.' ⚠ CATCHMENT GRAIN: 'Area "
            "Served: SIMCOE NORTH' — NOT Simcoe County. And the source enumerates North Simcoe "
            "Muskoka, so it is silent about Bradford West Gwillimbury, New Tecumseth and "
            "Adjala-Tosorontio by construction rather than by evidence. ⚠ THE HOSPITAL DOES NOT "
            "PUBLISH THIS SERVICE AT ALL: osmh.on.ca/programs-services/childrens-therapy-services/ "
            "is a 404 as of 2026-08-20, the site's navigation has no Children's Therapy entry, and "
            "the Rehab page redirects to an adult-only page. ⚠ TWO DIFFERENT PHONE NUMBERS ARE "
            "PUBLISHED BY THE COUNTY IN THE SAME DOCUMENT — 705-325-2201 ext. 6753 and 705-558-2260 "
            "— so neither is offered as the primary route. Use the CTN intake line, which is "
            "first-party-confirmed and independent of the conflict; the two OSMH numbers are "
            "alternates, flagged. CURRENCY IS MEDIUM AND THAT IS WHY CONFIDENCE IS MEDIUM: the "
            "nsmhealthline record's 'last completely updated June 2, 2026' is a registry stamp and "
            "not currency evidence; the County of Simcoe's own live Early Intervention page naming "
            "the service is a non-registry corroboration but is undated. On the phone ledger."),
    },
    {
        "resource_id": "loc_enaahtig_healing_lodge",
        "name": "Enaahtig Healing Lodge and Learning Centre — Simcoe County outreach",
        "short_name": "Enaahtig Healing Lodge (Simcoe)",
        "plain_language_summary": (
            "Indigenous community mental health and addictions outreach for Simcoe County, run from "
            "an Orillia office with its own intake coordinator — (705) 330-4059 ext. 130 or "
            "outreachintake@enaahtig.ca. Enaahtig also runs the Miikanaake Justice Program out of "
            "Midland."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "Simcoe County",
        "administers_programs": "",
        "parent_org": "Enaahtig Healing Lodge and Learning Centre",
        "address": "334 West Street North, Orillia, ON L3V 5E3",
        "phone": "705-330-4059",
        "overview_url": "https://www.enaahtig.ca/locations",
        "intake_url": "https://www.enaahtig.ca/locations",
        "contact_url": "https://www.enaahtig.ca/locations",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ A WORDING CLARIFICATION FIRST, BECAUSE THE SOURCE RECORD'S TITLE MISLEADS: the "
            "candidate was filed as 'Simcoe County office — contact CLOSED', which reads as though "
            "the office had shut. IT HAS NOT. 'Closed' meant the open question about the missing "
            "contact was closed. The office is open and publishing. CONTACT, VERBATIM AND COMPLETE "
            "2026-08-20: 'Community Mental Health and Addictions Outreach Services - Simcoe County · "
            "334 West Street North, Orillia, ON L3V 5E3 · Office: (705) 330-4059 · Fax: (705) "
            "330-4067 · INTAKE COORDINATOR 705-330-4059 EXT. 130 · Email: outreachintake@enaahtig.ca "
            "· Program Manager Phone: 705-330-4049 ext. 124 · Email: outreachpm@enaahtig.ca.' A "
            "direct intake extension is worth more than a switchboard number to a family that has "
            "already been passed around. ALSO LIVE ON THE SAME PAGE: the MIIKANAAKE JUSTICE PROGRAM, "
            "Community Justice Centre, 184 Pillsbury Dr, Midland L4R 2S7, 249-388-2990, "
            "justicepm@enaahtig.ca. Service framing: concurrent disorders and child/youth mental "
            "health case management, not restated on the locations page. CURRENCY: the site's Wix "
            "pages-sitemap lastmod is 2026-08-18, two days before verification — the strongest "
            "currency stamp in this cluster."),
    },
    {
        "resource_id": "loc_cbhs_barrie",
        "name": (
            "Centre for Behaviour Health Sciences — Barrie site (Mackenzie Health)"
        ),
        "short_name": "Centre for Behaviour Health Sciences (Barrie)",
        "plain_language_summary": (
            "Hospital-run behaviour support for children and adults with a developmental "
            "disability and significant cognitive delay, autism, or the effects of an "
            "acquired brain injury — with a community site in Barrie. 705-728-9143 or "
            "1-888-577-6955, French on request. For ADULTS the way in is DSO on "
            "1-855-277-2121, not the clinic."
        ),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "York Region and Simcoe County",
        "administers_programs": "",
        "parent_org": "Mackenzie Health",
        "address": "570 Bryne Drive, Unit H, Barrie, ON L4N 9P6",
        "phone": "1-888-577-6955",
        "overview_url": "https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences",
        "intake_url": "https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences",
        "contact_url": "https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "FULLY FIRST-PARTY, VERBATIM 2026-08-20: 'Mackenzie Health's Centre for Behaviour Health "
            "Sciences provides care for individuals who have a DEVELOPMENTAL DISABILITY WITH A "
            "SIGNIFICANT COGNITIVE DELAY, AUTISM OR ARE LIVING WITH THE EFFECTS OF AN ACQUIRED BRAIN "
            "INJURY. SERVICES ARE OFFERED IN YORK REGION AND SIMCOE COUNTY.' And: 'The type of "
            "service offered is determined by evaluation of needs and may be provided through "
            "individual and/or group support. BEHAVIOUR INTERVENTION IS PROVIDED TO CHILDREN AND "
            "ADULTS through a comprehensive assessment followed by positive-based teaching and "
            "programming. A full range of challenging needs are addressed and include general "
            "management issues, aggression, self injury, skill promotion and social problem "
            "solving.' ⚠ THE ADULT DSO GATE IS THE PART THAT DECIDES WHETHER A SIMCOE FAMILY GETS IN "
            "AT ALL: for adults the route is Developmental Services Ontario, 1-855-277-2121; for "
            "children in York it is 905-773-2362. Cost is not published — do not assert free. "
            "CONTACT: Barrie 705-728-9143 / 1-888-577-6955, fax 705-728-7456; Richmond Hill, Pateras "
            "Plaza, 13311 Yonge Street L4E 3L6, 905-773-2362 / 1-888-557-5550. FRENCH ON REQUEST, "
            "verbatim: 'Les services sont disponibles en français sur demande… York Region "
            "1-888-557-5550 SIMCOE COUNTY 1-888-577-6955.' ⚠ STANDING RULE: the County of Simcoe's "
            "Early Intervention contacts table cannot carry a provider designation on its own — it "
            "names a body dissolved in 2021 and two dead domains. This row does not rely on it; the "
            "hospital's own page is the leg."),
    },
    {
        "resource_id": "loc_york_simcoe_brain_injury",
        "name": "York-Simcoe Brain Injury Services (Barrie office)",
        "short_name": "York-Simcoe Brain Injury Services",
        "plain_language_summary": (
            "A Mackenzie Health and March of Dimes partnership serving people 16 and over "
            "with an acquired brain injury across York Region, Simcoe County and Muskoka. "
            "Barrie is the office, not the catchment. The referral form differs by "
            "region: York and south Simcoe use Mackenzie Health's, North Simcoe Muskoka "
            "uses the NSM ABI Collaborative's."
        ),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "York Region, Simcoe County and Muskoka",
        "administers_programs": "",
        "parent_org": "Mackenzie Health and March of Dimes Canada",
        "address": "570 Bryne Dr, Unit H, Barrie, ON L4N 9P6",
        "phone": "705-728-9143",
        "overview_url": "https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences-for-adults/york-simcoe-brain-injury-services/york-simcoe-brain-injury-services",
        "intake_url": "https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences-for-adults/york-simcoe-brain-injury-services/york-simcoe-brain-injury-services",
        "contact_url": "https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences-for-adults/york-simcoe-brain-injury-services/york-simcoe-brain-injury-services",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ THE CATCHMENT CORRECTION IS THE BIG ONE. Directory listings show 'Area Served: "
            "Barrie' — that is the OFFICE, not the catchment. The operator's own page, verbatim "
            "2026-08-20: 'To be eligible, patients must be 16 years and older living with an "
            "acquired brain injury. SERVICE IS AVAILABLE TO INDIVIDUALS LIVING WITHIN YORK REGION, "
            "SIMCOE COUNTY AND MUSKOKA.' ⚠ SHIP THE 16+ FLOOR PROMINENTLY: BOTH Barrie ABI doors "
            "exclude children, and a family with an injured child must be told so rather than "
            "discovering it after a referral. ⚠ THE REFERRAL ROUTE IS SPLIT BY REGION, VERBATIM: "
            "'For clients residing in YORK REGION AND SOUTH SIMCOE REGION, please complete this "
            "referral form.' · 'For clients residing in the NORTH SIMCOE MUSKOKA REGION, please find "
            "and complete the referral form on the North Simcoe Muskoka Acquired Brain Injury "
            "Collaborative website.' · 'For more information or help with referrals, please contact "
            "905-773-3038 or 1-800-362-7793.' Sending a Midland family to the York form wastes "
            "weeks. LANGUAGES: English and French. Barrie office 570 Bryne Dr, Unit H L4N 9P6 · "
            "705-728-9143 · toll-free 1-877-557-6955 · fax 705-728-7456 · Mon–Fri 8:30–4:30. ⚠ "
            "CURRENCY GRAIN: the nsmhealthline record's 'last completely updated October 2, 2025' is "
            "a registry maintenance date and is NOT currency evidence; currency comes from the "
            "operator's own live page. UNREAD TAIL: Mackenzie Health lists a sibling 'Acquired Brain "
            "Injury (ABI) Adult Day Program' under the same Centre — not assessed. This is a "
            "different body from the carried loc_bisms (Brain Injury Services Muskoka Simcoe); both "
            "exist and both have a 16+ floor."),
    },
    {
        "resource_id": "loc_on_solid_ground",
        "name": (
            "On Solid Ground Inc. (Barrie) — OAP Project ImPACT provider"
        ),
        "short_name": "On Solid Ground (Barrie)",
        "plain_language_summary": (
            "A Barrie clinic named by the province as a Project ImPACT provider for the Ontario "
            "Autism Program's caregiver-mediated early years stream — for children 12 to 48 months "
            "registered in the OAP. The ministry-funded, no-fee part is Project ImPACT, and you "
            "reach it through AccessOAP, not by walking in. (705) 984-4441."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": SIMCOE_18,
        "service_system_region": "York and Simcoe (ministry grain for the OAP stream)",
        "administers_programs": "",
        "parent_org": "",
        "address": "89 Edgehill Drive, Barrie, ON",
        "phone": "705-984-4441",
        "overview_url": "https://www.osgbehaviour.ca/",
        "intake_url": "https://www.osgbehaviour.ca/contact",
        "contact_url": "https://www.osgbehaviour.ca/contact",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "TWO LEGS. Ontario's caregiver-mediated early years page, verbatim 2026-08-20 (page "
            "'Updated: May 08, 2026'): 'ON SOLID GROUND INC. · Program offered: PROJECT IMPACT · "
            "Local areas served: YORK AND SIMCOE · info@osgbehaviour.ca · 705-984-4441 · "
            "http://www.osgbehaviour.ca'. The clinic's own site says 'Serving Barrie - Simcoe "
            "County, York Region, Peterborough and The Kawartha's'. USE THE MINISTRY GRAIN for the "
            "OAP stream — that is the one that binds. ELIGIBILITY, verbatim: 'Most children who are "
            "12 TO 48 MONTHS OLD and REGISTERED IN THE ONTARIO AUTISM PROGRAM are eligible to "
            "receive caregiver-mediated early years programs', and per-programme 'For: children 12 "
            "to 48 months (4 years) at start of intervention.' OAP registration is the diagnosis "
            "gate. ⚠ SAY THE MIXED-ECONOMY PART PLAINLY OR A FAMILY BOOKS A PRIVATE ASSESSMENT "
            "THINKING IT IS COVERED: the clinic sells Eating & Feeding Intervention and ABA "
            "alongside the funded stream, and its page title is literally 'OAP Provider — Autism "
            "Services Barrie Peterborough ABA'. The ministry-funded, no-fee part is Project ImPACT "
            "under CMEY, and access runs through AccessOAP and the CMEY selection process. ALSO "
            "WORTH CARRYING, because geography is not an absolute bar: 'Online/virtual programs: "
            "yes, for families located anywhere in Ontario as space allows.' Second site: 354 "
            "Charlotte St, Peterborough."),
    },
    {
        "resource_id": "loc_mamaway_wiidokdaadwin",
        "name": (
            "Mamaway Wiidokdaadwin Indigenous Primary Care Team (BANAC)"
        ),
        "short_name": "Mamaway Wiidokdaadwin",
        "plain_language_summary": (
            "Indigenous primary care with clinics in both Barrie and Orillia, accepting "
            "new Indigenous patients, with partnership reach into Rama Health Centre and "
            "Beausoleil Family Health Centre. Free culturally based CBT for Indigenous "
            "adults — self-referral on 1-877-341-4729 ext. 2883. The clinic publishes its "
            "own current wait time."
        ),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": "Barrie|Orillia|Ramara|Tiny",
        "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Barrie Area Native Advisory Circle (BANAC)",
        "address": "125 Bell Farm Rd, Suite 200, Barrie, ON",
        "phone": "705-721-9554",
        "overview_url": "https://mamaway.ca/clinic-information/",
        "intake_url": "https://mamaway.ca/clinic-information/",
        "contact_url": "https://mamaway.ca/clinic-information/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "TWO CLINICS, ONE IN EACH SEPARATED CITY: Barrie, 125 Bell Farm Rd Suite 200, "
            "(705) 721-9554; Orillia, 210 Memorial Ave Unit 112A&B, (705) 259-9520; both 8:00 "
            "a.m.–4:00 p.m. Published partnership reach into both Simcoe First Nations: Rama Health "
            "Centre and Beausoleil Family Health Centre. MENTAL HEALTH, VERBATIM 2026-08-20: 'FREE, "
            "culturally based, face-to-face COGNITIVE BEHAVIOURAL THERAPY FOR INDIGENOUS ADULTS "
            "experiencing depression, anxiety, and the effects of trauma. Potential clients are "
            "assessed for readiness to participate in a CBT program.' CBT self-referral or provider "
            "referral: 1-877-341-4729 ext. 2883. Also: 'Chronic Conditions Support — We offer "
            "chronic disease prevention and management support for conditions such as diabetes, high "
            "blood pressure, respiratory conditions and much more.' ⚑ CARRY THE WAIT TIME AS A "
            "PUBLISHED FIGURE, NOT AS A FACT ABOUT TODAY: the clinic-information page — whose title "
            "is literally 'Accepting New Indigenous Patients' and whose WordPress modification stamp "
            "is 2026-08-07 — states 'We are currently experiencing a wait time of 2-3 months.' Phrase "
            "it as 'the clinic publishes a current wait time' so the row does not go stale the day "
            "it changes. It is the single most useful thing on the page. HONEST LIMIT ON THE "
            "NON-PATIENT ROUTE, verbatim: 'you may still be access counselling through external "
            "mental health partners of our clinic… PLEASE NOTE THAT THIS SERVICE CANNOT BE "
            "GUARANTEED.' [sic] ⚠ mamawaywiidokdaadwin.ca and .com are NOT the organisation's "
            "domains."),
    },
    {
        "resource_id": "loc_employnext",
        "name": (
            "EmployNext — Employment Ontario service system manager (KW-Barrie)"
        ),
        "short_name": "EmployNext (Employment Ontario SSM)",
        "plain_language_summary": (
            "The body the province put in charge of Employment Ontario services across this "
            "catchment. It is routing infrastructure, not a service you receive — the disability "
            "supports sit with the providers it contracts. One oddity worth knowing: Barrie is "
            "absent from the published municipality list of a catchment named after it."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": "Orillia|" + SIMCOE_16,
        "service_system_region": "Kitchener-Waterloo-Barrie (Employment Ontario)",
        "administers_programs": "",
        "parent_org": "Serco Canada",
        "address": "",
        "phone": "1-888-319-7197",
        "overview_url": "https://employnext.ca/",
        "intake_url": "https://employnext.ca/service-providers/",
        "contact_url": "https://employnext.ca/about-us/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "SELF-DESCRIBED, VERBATIM 2026-08-20: 'EmployNext, powered by Serco is a partner of the "
            "Government of Ontario and combines the latest job search tools with effective community "
            "resources and partners to provide employment services for both jobseekers and employers "
            "in Kitchener – Waterloo – Barrie.' Independently corroborated by the County of Simcoe's "
            "own news release of 2026-04-21 naming EmployNext as service system manager. ⚠ NO "
            "ELIGIBILITY PROSE, AND THAT IS CORRECT FOR THIS CLASS — it is a system manager, not a "
            "programme, and the disability hook lives in the providers it contracts. Ship it as "
            "routing infrastructure, never as a service. ⚠ BARRIE IS ABSENT FROM ITS OWN PUBLISHED "
            "CATCHMENT LIST. The About page enumerates 'Penetanguishene, Midland, Tay, Tiny, "
            "Gravenhurst, Severn, Oro-Medonte, Orillia, Ramara, Wasaga Beach, Collingwood, "
            "Springwater, Clearview, Essa, Innisfil, East Gwillimbury, Adjala-Tosorontio, New "
            "Tecumseth, Bradford West Gwillimbury, Shelburne, Mono, Orangeville, Minto, Wellington "
            "North, Erin, Mapleton, Centre Wellington, Woolwich, Wellesley, Perth East, Wilmot, "
            "North Dumfries, Cambridge, Puslinch, Guelph/Eramosa, Guelph' — all 16 Simcoe members "
            "plus Orillia, and no Barrie, in a catchment named 'Kitchener-Waterloo-Barrie'. Say so "
            "plainly rather than papering over it; a Barrie jobseeker should still ask. URL notes: "
            "serco.com/na/employnext 403s and employnext.ca/kitchener-waterloo-barrie/ is a 404."),
    },
]


NEW_INTERACTIONS = [
    {
        "interaction_id": "int_simcoe_inclusion_support_not_equivalent",
        "name": "Municipal inclusion support in Simcoe is not equivalent town to town",
        "description": (
            "Eight municipalities in the Simcoe service area publish something called "
            "inclusion support for recreation and camps, and NO TWO ARE THE SAME DEAL. "
            "Read at source 2026-08-20, each quote on its own row: BARRIE employs 1:1 "
            "inclusion staff for a fee and admits a family's own support person free, but "
            "that person must be separately registered into 'Partners in Recreation' for "
            "the session. ORILLIA supplies a free one-to-one Buddy at day camp, and "
            "otherwise says 'The City of Orillia does not arrange external support "
            "workers.' SPRINGWATER'S section is titled 'Inclusion Services' but 'A family "
            "member, friend, trained support person or social worker, at least 16 years "
            "of age, or older, can provide support' — the Township supplies nobody, and "
            "campers must be 'fully potty trained and washroom independent (no pull- "
            "ups)'. BRADFORD WEST GWILLIMBURY runs TWO tiers at one Leisure Centre: a "
            "PAID 1:1 facilitator where 'Additional one-to-one Inclusion fees are added "
            "on top of the general registration fees' and support is 'available for a "
            "maximum of 1 week per child', and a FREE Sidekick Volunteer for children "
            "3-13 that 'cannot be guaranteed'. INNISFIL has inclusion counsellors but 'In "
            "the event that there is not an Inclusion Facilitator available… the camper "
            "does have the option to provide their own qualified mediator or support "
            "worker'. NEW TECUMSETH gives residents a facilitator 'for a maximum of two "
            "weeks' and warns 'This service fills quickly'."
        ),
        "programs_involved": (
            "prog_barrie_inclusion_services|prog_barrie_partners_in_recreation|"
            "prog_orillia_day_camp_buddy|prog_orillia_external_support_person|"
            "prog_springwater_camp_inclusion|prog_bwg_inclusion_support_services|"
            "prog_bwg_sidekick_volunteer|prog_innisfil_air_camp_inclusion|"
            "prog_newtecumseth_inclusion_support"),
        "kind": "eligibility_rule",
        "trigger": "A caregiver in the Simcoe service area asks whether their town provides inclusion support for recreation or summer camp.",
        "consequence": (
            "Answer for the town the family actually lives in, and name the three things "
            "that differ: WHO SUPPLIES THE WORKER (the municipality, a volunteer pool, or "
            "the family), WHAT IT COSTS (Barrie and Bradford charge for 1:1; Orillia's "
            "Buddy and Bradford's Sidekick do not), and HOW LONG IT LASTS (one week in "
            "Bradford, two in New Tecumseth, a camp season in Orillia, unstated "
            "elsewhere). Where the family must bring their own worker, say so early — a "
            "vulnerable-sector check and an agreement form take weeks, and the deadline "
            "is usually camp registration day. Never generalise one town's terms to a "
            "neighbour."
        ),
        "applies_when_age_min": "", "applies_when_age_max": "",
        "applies_when_other_condition": (
            "Municipal recreation and summer camps in the Simcoe service area. Wasaga "
            "Beach, Collingwood, Midland, Penetanguishene, Tay, Tiny, Essa, Adjala- "
            "Tosorontio, Clearview, Ramara, Severn and Oro-Medonte were not swept for an "
            "inclusion provision and are UNKNOWN — twelve named municipalities "
            "individually unverified, not 'the rest of the county'."
        ),
        "source_url": "https://www.townofbwg.com/recreation-culture/bwg-leisure-centre/recreation-programs-and-camps/inclusion-and-support-services/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Each limb is verified verbatim on its own programme row; this interaction "
            "exists so the COMPARISON survives, because the failure mode is a confident "
            "county-level answer. The same non-equivalence holds on transit: eight "
            "municipal systems here carry a support-person provision and the routes "
            "differ — Barrie needs an Attendant Card, the County a LINX Support Person "
            "Card, Bradford a PDF application, Wasaga Beach 'confirmed eligibility' and a "
            "form, and Mid-Pen and Colltrans nothing at all."
        ),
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
    print("W0 Part 2 Simcoe batch — TIER-2 new rows (the shelf, swept)")
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES)
    append(ROOT / "data" / "program_interactions.csv", NEW_INTERACTIONS)
