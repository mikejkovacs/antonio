#!/usr/bin/env python3
"""
add_w0p2_hamilton_tier2_rows.py — W0 Part 2's Hamilton batch, TIER 2 (one-shot, idempotent).

Source: notes/w0p2_pool/hamilton/verify_hamilton_build.md (verified live to the six-test bar on
2026-08-20) and the work list notes/w0p2_pool/hamilton/tier2_shelf.md. Companion edits:
scripts/apply_w0p2_hamilton_tier2_edits.py. Tier 1 is add_w0p2_hamilton_rows.py.

WHY THIS FILE EXISTS NOW. The tier-2 shelf was never in doubt — it was deferred for SLICE BUDGET
under the 72,000-token cap the owner's tiering ruling set on 2026-08-20. Session R1 raised the
budgets as a declared change (slice warn 90K / fail 120K; see the block on SIZE_FAIL_SLICE_TOKENS
in scripts/validate_data.py), so the shelf ships.

MEASURED, NOT PROJECTED. The brief's baseline of 65,840 real tokens is a little stale: the
Hamilton slice measures 68,868 with tier 1 applied (`scripts/validate_data.py`). The shelf was
projected to take it to ~112K; this file, applied on top of tier 1, measures it at **117,362 —
98% of the 120,000 fail line, with 2,638 tokens of headroom** (served prefix core+slice =
354,431, under the 360,000 prefix warn). That is the real number and it is TIGHT ON PURPOSE:
the first draft of this file measured 125,484 and was over. It was brought under by shortening
the SERVED prose — plain_language_summary, diagnosis_gate_notes, typical_annual_value_notes —
and by clearing URL fields that were byte-identical duplicates of `overview_url`. NOTHING WAS
DROPPED: `notes` is not a served field (see COMPACT_FIELDS in build_alpha_context.py), so the
full verbatim record stayed on every row at zero slice cost. Every row here is written LEAN —
where the spec carries three good quotes, the served fields carry the one that changes what a
family does and `notes` carries the rest.

⚠ ANYONE ADDING A HAMILTON ROW AFTER THIS ONE HAS ~2,600 TOKENS, i.e. about three rows.

CURRENCY. The shelf was verified 2026-08-20, which is the date this file was written, so no
re-verification was required. But the runbook v1.13 tense rule still binds: every dated or
time-sensitive fact is written true in BOTH windows, with a refresh trigger named. Applied to
Ancaster's frozen-meals change (a future-dated sentence that is now in the past), the Dragonfly
and RHYC season ends, the Unique Optimism sold-out blocks, and the S.W.A.M. season link.

THE IDS ARE FROZEN. Every candidate id used below is mapped to its item NAME here, once, and
prose cites by NAME. (Peel §15d's lesson: register ids re-pointed mid-critique dangled every
citation.) Two of these ids resolve to an EDIT, not a row — they are in the edits file.

  H038  Indwell Community Homes — Hamilton .................. loc_indwell_hamilton
  H101  Technology Access Clinic (RJCHC), ADP AAC ............ prog_rjchc_technology_access_clinic
  H102  Children's Developmental Rehabilitation Program ...... prog_rjchc_childrens_dev_rehab
  H103  Infant-Parent Program (RJCHC) ........................ prog_rjchc_infant_parent
  H118  Ontario Structured Psychotherapy (OSP) West .......... prog_osp_west_hamilton
  H119  COAST — Crisis Outreach and Support Team ............. prog_coast_hamilton
  H120  Homes for Special Care, via St. Joe's SCIS ........... prog_homes_for_special_care_scis
  H122  Adult Complex Wheelchair and Seating Clinic .......... prog_hhs_adult_wheelchair_seating
  H123  HHS Audiology Clinic (RJCHC) ......................... prog_hhs_audiology_clinic
  H124  HHS Corp — the ADP device registrations ............ → DEPTH-EDIT loc_rjchc (edits file)
  H125  St. Joseph's Healthcare Hearing Aid Clinic ........... loc_stjoes_hearing_clinic
  H127  Canadian Hearing Services — Hamilton ................. loc_chs_hamilton
  H131  Centre de santé communautaire Hamilton/Niagara ....... loc_cschn_hamilton
  H132  Above and Beyond Adult Day Program ................... prog_above_and_beyond_adult_day
  H133  Adults in Motion — Hamilton .......................... loc_adults_in_motion_hamilton
  H136  CHOICES Association Inc. ............................. loc_choices_association
  H137  Dundas Learning Centre and Civitan Place ............. prog_dundas_learning_centre
  H138  Unique Optimism Outdoor and Community Support ........ loc_unique_optimism
  H139  S.A.I.L. Special Needs Services ...................... loc_sail_special_needs
  H148  Mishka — Twilight Connections Respite Program ........ prog_mishka_twilight_connections
  H154  Kemp Care Network — Adult Day Wellness Program ....... prog_kemp_adult_day_wellness
  H155  CNIB Deafblind Community Services — Intervenor ....... prog_cnib_dbcs_intervenor_hamilton
  H156  Vision Loss Rehabilitation Canada — Hamilton ......... prog_vlrc_hamilton
  H130  VLRC relocation + by-appointment-only .............. → folded into prog_vlrc_hamilton
  H157  CNIB Card ............................................ prog_cnib_card
  H158  Canadian Hard of Hearing Association — Hamilton ...... loc_chha_hamilton
  H159  Mohawk College — Deaf Empowerment Program ............ prog_mohawk_deaf_empowerment
  H161  Hamilton Brain Injury Association .................... loc_hbia
  H162  Head Injury Rehabilitation Ontario (HIRO) ............ loc_hiro
  H163  IntAc — Intensive Case Management Access Coord. ...... loc_intac_hamilton
  H164  CMHA Hamilton — branch + four gated programmes ....... loc_cmha_hamilton +
                                                               prog_cmha_community_enrichment,
                                                               prog_cmha_baldwin_housing,
                                                               prog_cmha_mh_justice_housing,
                                                               prog_cmha_mh_court_support
  H165  Hamilton Program for Schizophrenia ................... loc_hpfs
  H167  Barrett Centre for Crisis Support Services ........... prog_barrett_centre_crisis
  H169  Hamilton Peer Support Chapter — PCMH ................. prog_pcmh_hamilton_peer_support
  H170  Rainbow's End Community Development Corporation ...... prog_rainbows_end_work
  H171  Hamilton Challenger Sports Association ............... prog_hamilton_challenger_sports
  H174  TEAD Therapeutic Riding Centre ....................... prog_tead_therapeutic_riding
  H175  Saltfleet Stoney Creek SC — All Abilities ............ prog_saltfleet_all_abilities_soccer
  H176  Club GAIN Dances (DSAH) .............................. prog_dsah_club_gain
  H177  Down Syndrome Association of Hamilton ................ loc_dsah
  H178  DSAH — O.W.L.S. and Owlets ........................... prog_dsah_owls
  H179  MacWheelers Exercise Program — McMaster PACE ......... prog_macwheelers_pace
  H180  Royal Hamilton Yacht Club — Able Sail ................ prog_rhyc_able_sail
  H181  S.W.A.M. Hamilton .................................... prog_swam_hamilton
  H184  Tetra Society — Hamilton/Halton Chapter .............. prog_tetra_hamilton_halton
  H185  Cancer Assistance Program — Equipment Loans .......... prog_cancer_assist_equipment_loans
  H189  Empowering Abilities — The Career Foundation ......... prog_career_foundation_empowering
  H190  Goodwill Pathways to Employment ...................... prog_goodwill_pathways
  H191  Hamilton and District Injured Workers' Group ......... loc_hdiwg
  H192  Ancaster CS — Assisted Volunteer Driving ............. prog_ancaster_assisted_driving
  H193  Dundas CS — Assisted Transportation Services ......... prog_dundas_assisted_transport
  H195  Glanbrook CS — Volunteer-Assisted Transportation ..... prog_glanbrook_assisted_transport
  H199  De dwa da dehs nye>s — Healthy Living / FASD ......... prog_ddn_healthy_living_fasd
  H200  Beth Tikvah Foundation of Hamilton ................... loc_beth_tikvah_hamilton
  H204  Community Living Hamilton — Passport & SSAH Fund Mgmt  prog_clh_passport_ssah_fund_mgmt
  H205  CLH — In The Know & On The Go ........................ prog_clh_in_the_know_on_the_go
  H206  CLH — Dragonfly Adventures ........................... prog_clh_dragonfly_adventures
  H207  CLH — Adult Respite + Child & Youth Respite .......... prog_clh_respite_charlton
  H208  CLH — Children's Inclusion Services / SNR ......... → DEPTH-EDIT prog_special_needs_resourcing
  H209  CLH — Employment Access + Transitional Employment .... prog_clh_employment_services
  H210  Autism Ontario — Hamilton ......................... → CORRECTION-EDIT loc_autism_ontario
  H233  Graceful Abilities Day Program (Waterdown) ........... prog_graceful_abilities_day
  H234  CSCHN — Services d'ergothérapie ...................... prog_cschn_ergotherapie
  H239  McMaster Children's Hospital — CYMH Outpatient ....... prog_mch_cymh_outpatient
  H240  McMaster Children's Hospital — CYMH Day Treatment .... prog_mch_cymh_day_treatment
  H257  Ancaster CS — Meals on Wheels (hot) .................. prog_ancaster_cs_meals
  H258  Ancaster CS — Frozen Meals ........................ → folded into prog_ancaster_cs_meals
  H265  Good Shepherd Non-Profit Homes (Hamilton) ............ prog_good_shepherd_nonprofit_homes
  H270  Lynwood Charlton Centre — Forest Avenue Program ...... prog_lynwood_forest_avenue
  H274  Salvation Army Lawson Ministries — D.A.R.E. .......... prog_lawson_dare
  H275  De dwa da dehs nye>s — Wheels for Seniors ............ prog_ddn_wheels_for_seniors
  H280  Extend-A-Family — Buddy streams + Host Family ........ prog_extend_a_family_buddy
  E4    Arthritis Society Canada — AREP Hamilton ............. prog_arep_hamilton
  ASCY  Blind-Low Vision Early Intervention Program .......... prog_central_south_blind_low_vision
  ASCY  Central South Infant Hearing Program ................. prog_central_south_infant_hearing

HOLDS APPLIED EXACTLY:
  · WSIB FIGURES DO NOT SHIP IN ANY FORM, including on the Injured Workers' Group row (H191).
    The organisation ships; its own post's claims about the WSIB age-65 cut-off and the Loss of
    Earnings rate do not, because an advocacy group reporting an announcement is not the
    government's dated source.
  · H135 Bloom Adult Day Program — BACKLOG (fails dated currency). Not here.
  · H198 HRIC Indigenous Community Mental Health — REJECT as its own row (ancestry gate, no
    disability hook); it is depth inside loc_hric, which shipped in tier 1.
  · H197 HRIC "FASD and Nutrition Program" — NOT AUTHORED. §D proposed BUILD-PROGRAM from a Red
    Book record; §A's own-site grep of hric.ca found no FASD programme at all ("FASD" and "fetal
    alcohol" appear nowhere across five pages of raw HTML). §A's own-site grep governs. What
    exists on the site is the Canada Prenatal Nutrition Program, which carries no disability
    hook and is therefore routing knowledge, not a row. Recorded as a verified absence in
    notes/w0p2_pool/hamilton/tier2_build_report.md.
  · H146b AbleLiving / Bethany Residence is a HALTON row (DEPTH-EDIT
    prog_halton_housing_related_supports). Its four facts are handed to the coordinator in the
    build report, not authored here.
  · §P's phone items, the ten PHONE verdicts and §L's 37 backlog candidates stay out.
  · Already SHIPPED in tier 1 and re-checked in data/ before writing: H147 (loc_rygiel_supports
    depth), H281 (loc_larche_hamilton), H236 (loc_banyan), E1 (loc_sciontario_hamilton).

Run from project root:  python3 scripts/add_w0p2_hamilton_tier2_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"

NEW_RESOURCES = [
    # ═══════════ THE FRANCOPHONE AXIS — PREREQUISITE PROVIDER (H131) ═══════════
    {
        "resource_id": "loc_cschn_hamilton",
        "name": "Centre de santé communautaire Hamilton/Niagara — Hamilton",
        "short_name": "CSCHN Hamilton",
        "plain_language_summary": (
            "Hamilton's French-language community health centre, on Barton Street East. "
            "Health and social services in French for francophone residents of Hamilton "
            "and Niagara — free, no referral needed. Its occupational therapy service is "
            "open to francophones who are not patients of the clinic. Call 905-528-0163."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "prog_cschn_ergotherapie",
        "parent_org": "",
        "address": "1320 Barton St E, Hamilton, ON L8H 2W1",
        "phone": "905-528-0163",
        "overview_url": "https://cschn.ca/apercu-des-services/",
        "intake_url": "https://cschn.ca/clinique-medicale/services-dergotherapie/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "PREREQUISITE PROVIDER ROW, and the shelf's two structural facts sit on it: Layer 1 "
            "carried ZERO francophone health bodies and, before loc_hamilton_urban_core_chc, zero "
            "Community Health Centres in any area. ⚠ A DISPOSITION CONTRADICTION, RESOLVED AND "
            "RECORDED. The spec's §B ruled H131 \"REJECT — out of population at the organisation "
            "level; ship the programme instead\", because the ORGANISATION's gate is language, not "
            "disability (hnhbhealthline 179879: \"Eligibility / Target Population: Varies per "
            "program\"). The tier-2 shelf lists it BUILD-RESOURCE. Resolved the way the batch "
            "already resolved the identical shape at HART Hub — the programme carries the "
            "disability hook and this row exists so the programme does not hang off an "
            "organisation the answer cannot describe (the same prerequisite-provider rule that "
            "produced loc_ableliving_services and loc_von_hamilton in tier 1). This row is NOT a "
            "disability programme and must not be offered as one. Contact: toll-free "
            "1-866-437-7606, cschn@cschn.ca, fax general 905-528-9196 / medical clinic "
            "905-528-9001, Mon-Thu 08:30-17:00, Fri 08:30-16:30, wheelchair accessible, Crown "
            "Point. Catchment verbatim: \"Health and social services to the French-speaking "
            "community of the Hamilton and Niagara regions\"; Area Served \"Hamilton, Burlington "
            "and area\". Fees: Free. Route: \"Call or visit * no referral required * appointments "
            "required for some programs\". Record last completely updated 2026-06-09. ⚠ NAME "
            "VARIANT a builder should expect: the directory lists the OT service as "
            "\"Occupational Therapy Services (Progression)\", not \"Services d'ergothérapie\". "
            "CSCHN also operates ON y va EarlyON sites. ⚠ DO NOT REPEAT \"RLISS\" anywhere: "
            "CSCHN's older catchment prose still names the dissolved LHIN structure. ⚠ Its child "
            "and youth mental health service is a PHONE item, not shipped — its page gives a "
            "Hamilton family the WELLAND number (905-734-1141 poste 2222) and we will not publish "
            "a Welland number as the Hamilton contact."),
    },
    # ═══════════ THE MENTAL-HEALTH LAYER (H164, H163, H165) ═══════════
    {
        "resource_id": "loc_cmha_hamilton",
        "name": "Canadian Mental Health Association, Hamilton Branch",
        "short_name": "CMHA Hamilton",
        "plain_language_summary": (
            "Hamilton's CMHA branch, at 131 John Street South: case management, two "
            "supportive-housing streams, court support, a peer drop-in and an evening "
            "social programme for adults with serious mental illness — all free. Most of "
            "it is entered through one door, IntAc, not by calling the programme. "
            "905-521-0090."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": (
            "prog_cmha_community_enrichment|prog_cmha_baldwin_housing|"
            "prog_cmha_mh_justice_housing|prog_cmha_mh_court_support"),
        "parent_org": "Canadian Mental Health Association",
        "address": "131 John Street South, Hamilton, ON L8N 2C3",
        "phone": "905-521-0090",
        "overview_url": "https://cmhahamilton.ca/",
        "intake_url": "https://cmhahamilton.ca/intac/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CMHA HAMILTON WAS ENTIRELY ABSENT FROM data/local_resources.csv as of 2026-08-20 — "
            "the single largest organisational gap the 211 modality found in Hamilton, and it "
            "verifies clean. Charitable Registration Number 12658 3855 RR0001 on its own site. "
            "info@cmhahamilton.ca, Mon-Fri 08:00-16:00, closed statutory holidays. Catchment, own "
            "footer verbatim: \"Serving Hamilton, Ancaster, Dundas, Flamborough, Glanbrook, and "
            "Stoney Creek\" — the former municipalities, enumerated. Currency: own site footer "
            "\"© 2026 CMHA Hamilton\" plus four of six Red Book records updated June/July 2026. "
            "** EVERY ONE OF THE SIX PROGRAMMES IS FREE. Four have their own gate and their own "
            "row; two are depth and live here because they have no gate and no separate door: "
            "PEER SUPPORT DROP-IN SERVICES (Red Book 41155, updated 2026-06-09) — eligibility "
            "verbatim \"Open to all facing mental health challenges\", fee none; and the EVENING "
            "SOCIAL RECREATION REHABILITATION PROGRAM (Red Book 28126, updated 2026-06-08) — "
            "\"Program is designed for consumers of mental health services\", fee none. ** 131 "
            "John Street South is also a named, \"fully accessible\" delivery site for Ontario "
            "Structured Psychotherapy West (prog_osp_west_hamilton) and the address of IntAc "
            "(loc_intac_hamilton), of which CMHA is one of three provider agencies. ⚠ A BLOCK "
            "RECORDED AS A BLOCK, NOT AN ABSENCE: Red Book nodes 27911 and 27921 and records "
            "HAM1174 and HAM0101 return 403 to every fetch. They may hold further CMHA services; "
            "this row's programme list is not proven complete."),
    },
    {
        "resource_id": "loc_intac_hamilton",
        "name": "IntAc — Intensive Case Management Access Coordination (Hamilton)",
        "short_name": "IntAc",
        "plain_language_summary": (
            "One door into intensive mental-health case management in Hamilton. You do "
            "not pick the agency — IntAc's admissions team decides which of three fits, "
            "so one referral covers all. In its own words: “Who can refer to IntAc? "
            "Anyone! There is no wrong door.” Call 905-528-0683. Not a crisis service; no "
            "counselling."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Canadian Mental Health Association, Hamilton Branch",
        "address": "131 John St S, Hamilton, ON L8N 2C3",
        "phone": "905-528-0683",
        "overview_url": "https://cmhahamilton.ca/intac/",
        "intake_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "ITS OWN ROW, NOT DEPTH ON CMHA, and the reason matters: IntAc is the single door to "
            "THREE different organisations, only one of which is CMHA. Filing it as CMHA depth "
            "would tell a caregiver they are being routed to CMHA when admissions may place them "
            "with the City or with HPS. THE THREE PROVIDERS, verbatim: \"Canadian Mental Health "
            "Association (CMHA), Hamilton Branch · Community Mental Health Promotion Program "
            "(CMHPP) – City of Hamilton · Hamilton Program for Schizophrenia (HPS)\". ELIGIBILITY, "
            "verbatim: living in Hamilton · 16 years of age or older · \"Diagnosed with a serious "
            "and persistent mental illness or concurrent disorder\" · \"Under the care of a "
            "physician (some services require a Hamilton physician)\" · willing to participate and "
            "work on wellness goals. PROCESS: self- or professional referral by Service Request "
            "Form → coordinator meets the client for consents → admissions team decides eligibility "
            "and which agency fits → client and referrer told the outcome. Printable Service "
            "Request and Consent forms on the page. ⚠ THE SCOPE CAVEAT MUST TRAVEL WITH THIS ROW, "
            "verbatim: \"IntAc does not provide counselling services or crisis support.\" CMHA "
            "itself points crisis cases to ConnexOntario 1-866-531-2600, 9-8-8, or COAST Hamilton "
            "905-972-8338 (prog_coast_hamilton). ⚠ PHONE NUMBER PROVENANCE: 905-528-0683 does NOT "
            "appear on CMHA's own /intac/ page, which publishes only 905-521-0090; the IntAc line "
            "is published on the Red Book records (node 37396, updated 2026-06-09) labelled \"Work: "
            "905-528-0683 (IntAc)\". Both are carried on purpose. Mon-Fri 08:00-16:00, "
            "info@cmhahamilton.ca. ⚠ AN UNCARRIED BODY SURFACES HERE: the Community Mental Health "
            "Promotion Program (CMHPP) — City of Hamilton is a City-operated intensive case "
            "management service and is in no Layer 1 row as of 2026-08-20."),
    },
    {
        "resource_id": "loc_hpfs",
        "name": "Hamilton Program for Schizophrenia",
        "short_name": "HPS",
        "plain_language_summary": (
            "A small Hamilton agency providing psychiatry, case management and peer "
            "support to adults with schizophrenia — free, with a Family Association for "
            "relatives. One of the three agencies IntAc can place you with. Call "
            "905-525-2832. Its website is not maintained, so confirm anything "
            "time-sensitive by phone."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "20 Hughson St S, Suite 405, Hamilton, ON L8N 2A1",
        "phone": "905-525-2832",
        "overview_url": "https://www.hpfs.on.ca/",
        "intake_url": "https://cmhahamilton.ca/intac/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "STRUCTURALLY LOAD-BEARING: HPS is one of three IntAc member agencies "
            "(loc_intac_hamilton), so dropping it would leave IntAc's routing description naming "
            "an organisation Layer 1 cannot resolve. Eligibility, Red Book 41186 verbatim: \"Open "
            "to all adults with schizophrenia.\" Areas Served: Hamilton. Fee: None. Hours, own "
            "site: \"Monday to Friday 9:00am-5:00pm (Closed daily 12:00pm-1:00pm)\". Fax "
            "905-546-0055; info@hpfs.on.ca (obfuscated on-site). Services named on its own site: "
            "psychiatry · case management · peer support · Client Betterment Committee · Cottage "
            "Studio · education · FAMILY ASSOCIATION · steering committee. The Family Association "
            "is caregiver-facing and is the part of this row most likely to matter to our user. "
            "⚠ CURRENCY IS THIRD-PARTY ONLY AND THE ROW SAYS SO — confidence medium. There is no "
            "first-party dated artifact: the site's only date is an auto-generated \"HPFS © 2026\" "
            "footer, and its posted governing documents are all 2019-2020 vintage. The homepage "
            "still states \"HPS is accountable to the HNHB LHIN\" — a governance claim that has "
            "been wrong for about five years and a direct signal the site is unmaintained. What "
            "carries currency: CMHA's live 2026 page naming HPS as a current IntAc provider, and "
            "Red Book 41186 Last Full Update 2025-11-03. REFRESH TRIGGER: re-confirm by phone at "
            "the next Hamilton pass; do not write \"verified current on the organisation's own "
            "site\". ⚠ francais.hpfs.on.ca was never load-checked — not a verified absence, and "
            "not stored."),
    },
    # ═══════════ HOSPITAL-BASED ADP ROUTES AND DEAF-SERVING BODIES ═══════════
    {
        "resource_id": "loc_stjoes_hearing_clinic",
        "name": "St. Joseph's Healthcare Hearing Aid Clinic",
        "short_name": "St. Joe's Hearing Aid Clinic",
        "plain_language_summary": (
            "A second hospital-based hearing route in Hamilton, in Audiology at St. "
            "Joseph's Charlton campus. It is registered with the province's Assistive "
            "Devices Program, so it can handle ADP funding paperwork. 905-521-6101 — 50 "
            "Charlton Avenue East, Level O, Room D03."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "St. Joseph's Healthcare Hamilton",
        "address": "50 Charlton Avenue East, Audiology Dept, Level O, Rm D03, Hamilton, ON L8N 4A6",
        "phone": "905-521-6101",
        "overview_url": "https://data.ontario.ca/dataset/assistive-devices-program-hearing-aids-vendors",
        "intake_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⚠ THIS IS THE WEAKEST ROW IN THE HAMILTON BATCH AND IT IS NOT DRESSED UP. It ships "
            "on a ministry registry alone: hearing_aids_vendors_en_march_2026.csv from "
            "data.ontario.ca (HTTP 200, 1,145 rows read in full, resource last_modified "
            "2026-03-25), which lists \"St. Joseph's Healthcare Hearing Aid Clinic\", 50 Charlton "
            "E., Audiology Dept, Level O, Rm D03, Hamilton L8N 4A6, 905-521-6101. NO own-site page "
            "was located on stjoes.ca; NO catchment is published; there is NO eligibility prose, "
            "because a registry is a directory. The 2026-03-25 date proves the REGISTRATION, not "
            "that the clinic is operating. It ships because a hospital audiology department at a "
            "fixed room number with a direct phone is a low-risk, high-value pointer. ⚠ ADDRESS "
            "DISAMBIGUATION, important: the same registry file lists HearingLife at \"unit 402, 25 "
            "Charlton Ave E\" — a different vendor at a nearby Charlton address. St. Joe's is 50 "
            "Charlton; HearingLife is 25 Charlton. Do not conflate. ⚠ THE REGISTRY E-MAIL "
            "(breaburn@stjosham.on.ca) IS A NAMED ADMINISTRATIVE MAILBOX AND IS NOT PUBLISHED TO "
            "FAMILIES here. The dollar figures for ADP hearing funding are on "
            "prog_hhs_audiology_clinic, which has an own-site source for them. REFRESH TRIGGER: "
            "find an own-site Audiology page on stjoes.ca at the next pass and re-anchor."),
    },
    {
        "resource_id": "loc_chs_hamilton",
        "name": "Canadian Hearing Services — Hamilton",
        "short_name": "CHS Hamilton",
        "plain_language_summary": (
            "Hamilton's office of Canadian Hearing Services, on Dundurn Street South. It provides "
            "counselling delivered in ASL and LSQ by counsellors who sign, sign-language "
            "interpreting, and access to funded hearing and telephone devices. Counselling line "
            "1-877-215-9530; general 1-866-518-0000; info@chs.ca."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Canadian Hearing Services",
        "address": "50 Dundurn St S, Unit 119, Hamilton, ON L8P 4W3",
        "phone": "1-866-518-0000",
        "overview_url": "https://www.chs.ca/",
        "intake_url": "https://www.chs.ca/counselling",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "WHY IT MATTERS: free ASL/LSQ-native mental-health counselling plus Hamilton's "
            "sign-language interpreting route — two named gap axes at one body. Corroborated on a "
            "first-party dated ministry registry in TWO device categories, both resources "
            "last_modified 2026-03-25: hearing_aids_vendors_en_march_2026.csv and "
            "telecommunication_device_vendors_en_march_2026.csv, both listing Canadian Hearing "
            "Services at this address with 905-522-0755. ** CONFIRMED BY WHOLE-FILE ENUMERATION: "
            "the telecommunication-device file holds 33 rows province-wide and EXACTLY TWO are in "
            "Hamilton — Canadian Hearing Services and Hamilton Health Sciences Corp. CHS holds one "
            "of only two Hamilton TTY registrations. ⚠ THE MINISTRY REGISTRY MISSPELLS THE STREET "
            "as \"Dunburn St S\". The street is Dundurn Street South; the misspelling is recorded "
            "here only as a search aid. ⚠ THE REGISTRY E-MAIL SGreeff@chs.ca IS NOT PUBLISHED TO "
            "FAMILIES — it is a named corporate ADP mailbox that also appears against CHS's "
            "TORONTO hearing-implant registration, so it is not the Hamilton office. Use "
            "info@chs.ca. ⚠ CURRENCY IS INHERITED, NOT RE-VERIFIED: the 2026-03-25 registry date "
            "proves the ADP registration at a Dundurn Street address, not that the counselling "
            "programme runs. The own-site leg (chs.ca/counselling) and three Red Book records "
            "(LAST_UPDATED 2025-09-29) were not re-loaded on 2026-08-20. Confidence medium for "
            "that reason. REFRESH TRIGGER: re-load chs.ca/counselling at the next pass. ADP/"
            "registry line 905-522-0755."),
    },
    {
        "resource_id": "loc_chha_hamilton",
        "name": "The Canadian Hard of Hearing Association — Hamilton Branch",
        "short_name": "CHHA Hamilton",
        "plain_language_summary": (
            "A Hamilton self-help and advocacy group run by people who are hard of "
            "hearing or deafened themselves. Its local job is pressing the City on the "
            "barriers hearing loss creates, alongside peer support. Membership is open to "
            "anyone, so a partner or parent can join. There is a fee. 289-780-CHHA "
            "(2442)."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Canadian Hard of Hearing Association",
        "address": "", "phone": "289-780-2442",
        "overview_url": "https://chha-hamilton.ca/",
        "intake_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "NAME CORRECTION: the organisation's own heading is \"The Canadian HARD of HEARING "
            "Association – Hamilton Branch\"; the sweep's version dropped \"Branch\". The phone is "
            "rendered by the org in letters, 289-780-CHHA. ⚠ THE ELIGIBILITY FIELD IS A TRAP AND "
            "THE ANSWER IS \"BOTH\". Red Book 23051 says \"Membership is open to all and not "
            "limited to people with hearing loss.\" That is a deliberately OPEN-MEMBERSHIP rule "
            "for families and allies — not an absence of population. The population is in the "
            "org's own words: \"a non-profit organization led by hard of hearing and deafened "
            "individuals with varying degrees of hearing loss\" and \"a self-help support group "
            "made up of hard of hearing people, who have come together to share their problems, "
            "needs, experiences and strategies for coping\". Ship the hook from the description "
            "and the open membership as a FEATURE. COST: membership fees vary by type — this is "
            "not free. THE LOCAL FUNCTION, verbatim: it \"advocates the rights and needs of hard "
            "of hearing and deafened persons at the municipal level in an effort to break down "
            "social barriers\" — that is what makes it a local row rather than a pointer to CHHA "
            "national. ⚠ THE \"© Copyright 2021\" FOOTER IS A RED HERRING: the site's own "
            "WordPress API reports the home page modified 2026-08-13, one week before "
            "verification. Do not date this organisation from its footer. No street address is "
            "published."),
    },
    # ═══════════ BRAIN INJURY (H161, H162) ═══════════
    {
        "resource_id": "loc_hbia",
        "name": "Hamilton Brain Injury Association",
        "short_name": "HBIA",
        "plain_language_summary": (
            "A Hamilton association for people living with an acquired brain injury and "
            "their families. Programs are free unless stated, and you can try them before "
            "any intake paperwork. Telephone peer support is explicitly open to unpaid "
            "caregivers too. 289-442-4023. The office is in Stoney Creek, part of "
            "Hamilton."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "B-20 King Street West, Stoney Creek, ON L8G 1G8",
        "phone": "289-442-4023",
        "overview_url": "https://hbia.ca/",
        "intake_url": "https://hbia.ca/programs/support-programs",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Acquired brain injury is a population none of the 35 previously-carried Hamilton rows "
            "covered. Eligibility, Red Book 37046 verbatim: \"Open to all people in Hamilton who "
            "have an acquired brain injury, and their friends and families.\" COST: \"All programs "
            "are free to attend unless otherwise specified.\" ** THE SINGLE MOST USEFUL SENTENCE "
            "FOR A HESITANT FAMILY, verbatim: \"A formal intake will be conducted after a trial of "
            "our programs is completed\" — you may try before intake. ** THE PEER SUPPORT PROGRAM "
            "(telephone) is \"available to people living with the effects of acquired brain "
            "injury, unpaid caregivers and family members\" — directly caregiver-facing. ⚠ ADDRESS "
            "TRAP: B-20 King Street West is in STONEY CREEK, amalgamated into the City of Hamilton "
            "in 2001. In area and correct, but a family searching \"Hamilton\" will not recognise "
            "it — render the municipality explicitly. AGES: adults; NO numeric band is published, "
            "so none is set here. CURRENCY: Red Book 37046 Last Full Update 2025-11-05; City "
            "Enrichment Fund multi-year grantee (2025 $18,800, 2026 recommended $18,800, report "
            "2026-05-20); own site © 2026. ⚠ hamiltonbraininjury.org is a DNS failure — never cite "
            "it. INTERACTION: the carried prog_hamilton_rcf_subsidy names acquired brain injury in "
            "its diagnosis gate; HBIA is the community-side counterpart to that residential row."),
    },
    {
        "resource_id": "loc_hiro",
        "name": "Head Injury Rehabilitation Ontario (HIRO)",
        "short_name": "HIRO",
        "plain_language_summary": (
            "Rehabilitation for adults with an acquired brain injury, from a downtown "
            "Hamilton office: a free weekday day programme, free outreach at home or in "
            "the community, and residential homes. It reaches well beyond Hamilton — "
            "Burlington, Niagara, St. Catharines, Brant and Haldimand-Norfolk. "
            "905-523-8852."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "225 King William St, Suite 508, Hamilton, ON L8R 1B1",
        "phone": "905-523-8852",
        "overview_url": "https://hiro.ca/services/",
        "intake_url": "https://hiro.ca/services/residential-services/",
        "contact_url": "https://hiro.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ THE SWEEP'S THREE HTTP 500s WERE TRANSIENT AND ARE RESOLVED — /services/, "
            "/services/community-services/group-services/ and /outreach-services/ all returned 200 "
            "with full bodies on 2026-08-20. Nothing here is defunct. ⚠ CATCHMENT CORRECTION, and "
            "it is the point of this row: the Red Book says \"Hamilton\" on all three records; "
            "HIRO's own outreach page says \"HIRO provides ABI rehabilitation in the community, at "
            "home and/or virtually throughout the following regions: Hamilton / Burlington / "
            "Niagara / St. Catharines / Brant / Haldimand-Norfolk\", and residential homes are in "
            "\"Hamilton, Vineland and St. Catharines\". serves_municipalities is Hamilton for this "
            "pass; extend when Halton and Niagara disposition their own cells. ELIGIBILITY, all "
            "three Red Book records verbatim and identical: \"Open to all adults with an acquired "
            "brain injury\", ages 18 and older. THE THREE SERVICES. (1) GROUP SERVICES, a day "
            "programme, cost NONE: Mon-Fri at the main office, virtually or in the community; "
            "\"Clinic Wednesdays\" add a behaviour therapist, dental hygiene, nursing and vitals, "
            "social work and case co-ordination; fully accessible recreation room, accessible "
            "kitchen, quiet area, dedicated medication room, \"Accessible via public transit and "
            "DARTS\". (2) OUTREACH SERVICES, cost NONE: in-home, in-community and virtual skill "
            "development, including \"hospital/emergency department avoidance, managing medications "
            "or physical health, establishing predictable daily routines\". (3) RESIDENTIAL: six "
            "named homes — Campden Heights, Cathy Wever Place, Elmhurst Place, John Reesor Centre, "
            "Kenny House, Ravenda Place — plus a Transitional Living Service; \"fees vary, contact "
            "for details\" and NO figure is published anywhere; placement is decided on \"risk to "
            "self or others, risk of elopement, degree of support required and accessibility "
            "requirements\". ROUTE: application and medical status forms online, returned by email, "
            "fax or mail; an APPLY FOR SERVICE button on the site. ⚠ THE 24-HOUR HELPLINE IS "
            "INTERNAL — it is for existing clients, not a public crisis line, and must not be "
            "presented as one. CURRENCY: board minutes PDFs uploaded 2026/06 and 2026/07; Red Book "
            "36571, 41368 and 36576 all updated 2025-11-04. info.news@hiro.ca. INTERACTION: shares "
            "225 King William St with Goodwill's Hamilton Downtown Career Centre "
            "(prog_goodwill_pathways) — two disability services at one downtown address."),
    },
    # ═══════════ CONDITION ASSOCIATIONS AND PROVIDERS ═══════════
    {
        "resource_id": "loc_dsah",
        "name": "Down Syndrome Association of Hamilton",
        "short_name": "DSAH",
        "plain_language_summary": (
            "Hamilton's parent-led association for people and families affected by Down "
            "syndrome. Membership is $25 a year for a family and free for adults with "
            "Down syndrome. It runs the O.W.L.S. literacy programme and the Club GAIN "
            "dances. The number takes texts as well as calls: 289-200-3786."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "prog_dsah_owls|prog_dsah_club_gain",
        "parent_org": "",
        "address": "420 Crerar Dr, Hamilton, ON L9A 5K3",
        "phone": "289-200-3786",
        "overview_url": "https://dsah.ca/",
        "intake_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "contactus@dsah.ca. Corroborated on Red Book 32681 (2026-02-17) AND hnhbhealthline "
            "180758 (\"last completely updated on April 8, 2026\") — two independent dated legs. "
            "Currency, first-party: dsah.ca's WordPress API reports pages modified to 2026-08-13. "
            "⚠ THE ELIGIBILITY FIELD READS \"Open to all.\" — that is an INCLUSIVE MEMBERSHIP rule, "
            "not a missing population (same shape as loc_chha_hamilton). The hook is in the "
            "description: \"support services to people and families impacted by Down syndrome\". "
            "COST: membership $25 per year; FREE for adults with Down syndrome. Route: register "
            "online, in person, or by mail. ⚠ dsahamilton.ca is a DNS failure — never cite it. "
            "INTERACTIONS: DSAH holds a seat on the HWCDSB Special Education Advisory Committee, "
            "already named in loc_hwcdsb_specialed. Its two gated programmes ship as their own "
            "rows: prog_dsah_owls and prog_dsah_club_gain. Note 420 Crerar Dr is the same address "
            "as S.A.I.L.'s day programme (loc_sail_special_needs) — a shared building, two "
            "unrelated operators."),
    },
    {
        "resource_id": "loc_hdiwg",
        "name": "Hamilton and District Injured Workers' Group",
        "short_name": "HDIWG",
        "plain_language_summary": (
            "A free, peer-run group on Barton Street for people disabled or injured at "
            "work, and their families. They sit down with you privately, help fill in the "
            "forms, and run monthly peer meetings. Not a law firm and not the WSIB — the "
            "help between “my claim was denied” and a lawyer. 905-543-9090."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "709 Barton St, Hamilton, ON L8L 3A5",
        "phone": "905-543-9090",
        "overview_url": "https://hdiwg.net/",
        "intake_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Fills the work-acquired-disability path Layer 1 does not cover locally. Eligibility, "
            "Red Book 36696 verbatim: \"Open to all injured workers in Hamilton and their "
            "families.\" Service: \"Offers a variety of services to help disabled or injured "
            "workers, and family, friends, and co-workers of workers injured or killed on the "
            "job.\" FEE: None. WHAT YOU GET, verbatim: \"educational seminars and workshops / guest "
            "speakers / information on current and pending legislation / private consultation / "
            "assistance with completing forms / monthly peer support meetings\". Toll-free "
            "1-877-543-4349 (in the Red Book, not in the sweep's register); fax 905-543-1775; "
            "hamiltoninjuredworkers@hdiwg.net. CURRENCY IS THE STRONGEST IN THE BATCH: a live "
            "dated post archive running continuously through July 2026 (RISE UP! 2026-07-21; "
            "Rights Don't Retire and LOE Updates 2026-04-13; National Day of Mourning 2026-03-23; "
            "Tenant Help from the City of Hamilton 2026-02-26), footer © 2026. ⚠⚠ WSIB FIGURES DO "
            "NOT SHIP FROM THIS ROW IN ANY FORM. Their own 2026-04-13 post reports a ministerial "
            "announcement touching the WSIB age-65 cut-off and the Loss of Earnings rate. An "
            "advocacy group reporting an announcement is not the government's dated source, and "
            "both numbers would matter enormously to our users if wrong. No figure is carried "
            "here; the lead is logged for a separate authoritative WSIB check. CROSS-REFERENCE "
            "loc_hamilton_legal_clinic. Also genuinely useful and no-internet-required: they will "
            "print and hold a copy of the City's Tenant Support Program guide for anyone who calls "
            "905-543-9090 for an appointment."),
    },
    {
        "resource_id": "loc_beth_tikvah_hamilton",
        "name": "Beth Tikvah Foundation of Hamilton",
        "short_name": "Beth Tikvah Hamilton",
        "plain_language_summary": (
            "A Hamilton developmental-services agency running group living, intensive "
            "support and supported independent living residences, and managing Passport "
            "funding. Its homes are Orthodox Jewish and keep kosher — and “one does not "
            "have to be Jewish to live or work there”. Residential places come through "
            "DSO; for Passport call 905-523-0411 ext. 308."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "1605 Main Street West, Hamilton, ON L8S 1E6",
        "phone": "905-523-0411",
        "overview_url": "https://bethtikvahhamilton.org/",
        "intake_url": "https://bethtikvahhamilton.org/services/",
        "contact_url": "https://bethtikvahhamilton.org/about/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "A Hamilton developmental-services agency Layer 1 carried NOWHERE as of 2026-08-20, "
            "with a faith-and-culture specificity nothing else in Layer 1 covers. Founded 1990; "
            "first home opened August 1991 in Westdale. THE PORTFOLIO, verbatim: \"Presently Beth "
            "Tikvah operates 1 group living residence, 5 intensive support residence, 3 supported "
            "independent living residence, supports 3 other individuals within their own homes "
            "through supported independent living and provides Passport Funding Supports.\" "
            "PASSPORT, verbatim: \"Beth Tikvah Foundation of Hamilton will work with families to "
            "administer the direct funding they receive from the Passport Supports Program... you "
            "can also use your funding to purchase service from Beth Tikvah\" — NO FEE IS "
            "PUBLISHED, unlike Community Living Hamilton's 10% (prog_clh_passport_ssah_fund_mgmt). "
            "It is one of Hamilton's three Passport/SSAH fund managers alongside CLH and "
            "S.A.I.L.; the fee comparison across the three exists nowhere and only one of the "
            "three publishes a price. ** THE ANTI-EXCLUSION FACT, and it must ship, verbatim: "
            "\"The Beth Tikvah residences are Orthodox Jewish homes that strictly follows the "
            "rules of kashrut, but one does not have to be Jewish to live or work there.\" ** THE "
            "HONEST COUNTERWEIGHT, also verbatim: all properties are kept kosher; there are "
            "programming constraints on religious holidays and especially Shabbat; Sabbath rituals "
            "are observed in the homes; all agency-sponsored activities observe kosher dietary "
            "laws. A family choosing this should know both halves. ROUTE: residential/MCCSS-funded "
            "→ DSO referral (DSOHNR 1-877-376-4674 or Hamilton direct 905-297-5604); direct "
            "funding or purchase of service → Chris Barone ext. 308, cbarone@bethtikvahhamilton.org "
            "or Anna Fischer ext. 311, af@bethtikvahhamilton.org. info@bethtikvahhamilton.org. "
            "CURRENCY: a fetched first-party dated artifact — /wp-content/uploads/2026/03/"
            "April-2026-Newsletter.pdf, 200, application/pdf. Ignore the site footer's \"Copyright "
            "2022\". ⚠ bethtikvahfoundation.com is DEAD (000) — never store it. ⚠ the nav label "
            "\"Accessing Services\" resolves to /services/, NOT /accessing-services/, which 404s. "
            "The organisation's own claim to uniqueness, carried as ITS claim and not as our "
            "finding: it says it is \"the only agency providing services to individuals with a "
            "focus on the individual's culture, religion and history that is not the mainstream "
            "Christian Anglo-Saxon\"."),
    },
    # ═══════════ SUPPORTIVE HOUSING (H038) ═══════════
    {
        "resource_id": "loc_indwell_hamilton",
        "name": "Indwell Community Homes — Hamilton",
        "short_name": "Indwell Hamilton",
        "plain_language_summary": (
            "A Christian charity operating fourteen supportive-housing communities in "
            "Hamilton — about 554 apartments — for adults with mental health challenges, "
            "with staff support on site. You do not apply to Indwell: seven buildings are "
            "on the City's Access to Housing list, and for the rest you join Hamilton's "
            "by-name list through a partner agency. 905-529-0454."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "1430 Main St E, Hamilton, ON L8K 1C3",
        "phone": "905-529-0454",
        "overview_url": "https://indwell.ca/housing-programs/",
        "intake_url": "https://indwell.ca/eoi/",
        "contact_url": "https://indwell.ca/contact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "NOT A PROGRAMME ROW: Indwell publishes no eligibility criteria, no rents and no "
            "application. What it publishes is how you get REFERRED, which is an attribute of the "
            "organisation. ⚠ THE APPLICATION ROUTE, now established — indwell.ca/apply/ still 404s, "
            "but the live slug is indwell.ca/eoi/ (\"Applying for housing\"), verbatim: \"Indwell "
            "partners with local community organizations to connect individuals with priority-based "
            "waitlists (by-name lists). To find a partner in your area, click on the housing helper "
            "icon in the bottom-right corner of your screen\". That is a COMPLETELY DIFFERENT "
            "mechanism from the RGI registry, and both are live for different buildings. ⚠ UNIT "
            "COUNT CORRECTION: the sweep said \"approximately 600 units across 14 buildings\"; the "
            "directory's own per-programme counts total 554 — King William Flats 24, McQuesten "
            "Lofts 50, North End Landing 45, Ottawa Street Apartments 12, Rudy Hulst Commons 47, "
            "The Oaks–Ain-dah-ing 13, The Oaks–Dairy Lofts 43, The Oaks–Heartwood 52, Perkins "
            "Centre 46, Prinzen Flats 42, Caroline Apartments 40, Parkdale Landing 57, Strathearne "
            "Suites 39, Wentworth Program 44. The four buildings tagged Enhanced Support today are "
            "McQuesten Lofts, Parkdale Landing, Strathearne Suites and Wentworth Program (NOT North "
            "End Landing, which the sweep tagged). SUPPORT MODEL, verbatim: standard supports may "
            "add \"Nursing, Behavioural Therapy, Recreationist, Psychosocial, or Therapeutic "
            "Rehabilitation\"; enhanced supports add \"Furnished Apartment · Daily Meals · "
            "Medication Support\". ⚠ POPULATION: there is NO published eligibility criterion "
            "anywhere on the site. The population is named indirectly — the org serves \"vulnerable "
            "adults dealing with mental health challenges\" and surveys tenants with the Ontario "
            "Perception of Care survey \"for Mental Health and Addictions\". IN-POPULATION AS "
            "MENTAL-HEALTH DISABILITY; DO NOT FILE IT UNDER DEVELOPMENTAL DISABILITY. RENTS ARE "
            "NOT PUBLISHED ANYWHERE — seven buildings are RGI through Access to Housing (≈30% of "
            "income), the other seven have no published rent. Do not state a figure. ROUTE, in "
            "order: (1) tick the Indwell buildings on the City's ATH Building Selection Form if you "
            "want one of the seven RGI ones — free, and you may already be on the list; (2) for the "
            "rest, get onto Hamilton's by-name list through a partner agency; (3) 905-529-0454 to "
            "find out which agency that is. ⚠ THE TOP-RANKED PHONE RIDER IN THE WHOLE HAMILTON "
            "BATCH IS OPEN AGAINST THIS ROW — 145 units turn on the Access to Housing household-type "
            "question, and Indwell names the by-name-list mechanism but not the Hamilton partner "
            "(it lives inside a chatbot). ⚠ page.joonbot.com/... returns 200 but is a JS-only "
            "chatbot shell whose entire fetched body is the word \"Joonbot\" — NOT a usable URL and "
            "not stored. Also on file from the City's Residential Care Facility directory: Indwell "
            "Community Homes, 118 Wentworth Street South, Daniel Wooster, 905-546-0617, ward 3, "
            "\"Limited (elevator)\". Toll-free 1-866-529-0454, fax 905-529-0355, info@indwell.ca, "
            "Mon-Fri 09:00-16:00 (\"Please call ahead of time if you plan on meeting someone\"). "
            "Currency: indwell.ca's own posts API returns 2026-08-17, 2026-08-13, 2026-08-07, "
            "2026-08-04. Org-wide it supports \"over 1,450 tenants\" across southwestern Ontario."),
    },
    # ═══════════ RESPITE, DAY AND DEVELOPMENTAL-SERVICES PROVIDERS ═══════════
    {
        "resource_id": "loc_sail_special_needs",
        "name": "S.A.I.L. Special Needs Services",
        "short_name": "S.A.I.L.",
        "plain_language_summary": (
            "A private Hamilton and Stoney Creek operator selling respite and day "
            "programmes for autistic children, teens and adults and people with "
            "developmental disabilities — hourly, daily, overnight or weekend, in your "
            "home or at their support home. It also offers Passport brokerage. It is not "
            "funded: you pay, or direct Passport money to it. No rates published. "
            "905-979-0307."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "420 Crerar Dr, Hamilton, ON L9A 5K3",
        "phone": "905-979-0307",
        "overview_url": "https://www.sailspecialneedsservices.ca/",
        "intake_url": "https://www.sailspecialneedsservices.ca/services",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ THE RULING THAT DECIDES HOW THIS ROW IS USED: S.A.I.L. is a PRIVATE PAY-FOR-SERVICE "
            "OPERATOR that is Passport-purchasable — NOT a funded door. No charity registration, no "
            "funder, no MCCSS or CMSM claim, a gmail contact address and a storefront with a /cart. "
            "It therefore does NOT discharge the respite_provider coverage cell; that cell is "
            "filled by the funded doors — Community Living Hamilton (prog_clh_respite_charlton), "
            "Lynwood Charlton's Forest Avenue Program (prog_lynwood_forest_avenue), VON "
            "(prog_von_hamilton_adult_respite, prog_von_hamilton_overnight_respite) and Mishka "
            "(prog_mishka_twilight_connections). S.A.I.L. is the paid option you name AFTER those, "
            "for a family whose funded respite is capped or waitlisted. THREE NAMES, ONE OPERATOR "
            "— carry the aliases: the org is \"S.A.I.L. Special Needs Services\", the Red Book "
            "service record is \"S.A.I.L. Support Services\", the website brands itself \"Sail "
            "Support Services\". FOUR THINGS MOVED AGAINST THE REGISTER. (1) A SECOND ADDRESS the "
            "register does not have — the DAY PROGRAM at 420 Crerar Dr, Hamilton L9A 5K3, in the "
            "footer of every page; the Red Book carries only the Stoney Creek residential address, "
            "102 Athenia Dr, Stoney Creek L8J 1S8. There is also an unnamed \"Support Home\" for "
            "overnight stays. (2) AGES — the Red Book says \"Open to all adults with developmental "
            "disabilities and their families\"; the own site is materially WIDER: \"supportive "
            "respite and day programs for autistic children, teens, and adults\". (3) IT SELLS "
            "PASSPORT BROKERAGE, verbatim: \"Our Brokerage Services help families navigate the "
            "often complex process of accessing and managing funding supports. We provide guidance "
            "with applications, including Passport funding, and assist in organizing and allocating "
            "funds\" — the direct competitor to Community Living Hamilton's published 10%. (4) THE "
            "RESPITE MENU, verbatim and unusually flexible: \"Hourly, daily, overnight, and weekend "
            "care · In-home support or care at our fully equipped Support Home · Personalized care "
            "tailored to each individual · Support for all ages and abilities · Weekly stays "
            "available upon request · Pick-up and drop-off transportation available\". ⚠ CATCHMENT: "
            "the own site claims \"across Ontario\" in one place and \"across Hamilton and Stoney "
            "Creek\" in another; Red Book says Hamilton. Carry Hamilton/Stoney Creek as the real "
            "service area and treat \"across Ontario\" as marketing. ⚠⚠ NO PUBLISHED RATES FOR "
            "ANYTHING — not respite, not the day programme, not brokerage. Red Book Fees = "
            "\"Service\" with the amount blank; the site's own store returns \"No results found\". "
            "The row must say \"no published rates\" in plain words; presenting this as free or "
            "funded would be a real harm. A PHONE RIDER IS OPEN: 905-979-0307 — what is the hourly "
            "in-home respite rate, the overnight rate at the Support Home, the day-programme day "
            "rate, and the Passport brokerage fee? sailspecialneedsservices@gmail.com. Currency: "
            "own sitemap lastmod 2026-05-20 for /home, /about and /services; Red Book 41192 Last "
            "Full Update 2025-11-10."),
    },
    {
        "resource_id": "loc_choices_association",
        "name": "Choices Association Inc.",
        "short_name": "Choices",
        "plain_language_summary": (
            "A not-for-profit in Dundas providing free supports for adults with a "
            "confirmed developmental disability across Dundas, Flamborough and Hamilton — "
            "group living, supported independent living, a Host Family programme and two "
            "community participation sites. Everything starts with DSO. 905-628-6147."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "459 Ofield Rd S, Dundas, ON L9H 5E2",
        "phone": "905-628-6147",
        "overview_url": "https://www.choicesgroup.org/",
        "intake_url": "https://www.choicesgroup.org/services",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ CATCHMENT IS BROADER THAN THE SWEEP RECORDED: the sweep had the Area field as "
            "\"Dundas\"; Red Book 28301's Areas Served block lists THREE — Dundas, Flamborough, "
            "Hamilton. The own site adds \"community-based programs throughout the Hamilton area\" "
            "and \"Dundas, Hamilton, and Waterdown areas\". Eligibility, Red Book verbatim: "
            "\"Individuals with a confirmed developmental disability.\" FEE: None — free at the "
            "point of use, funded ministry/DSO-side. ROUTE, verbatim: \"Referral through "
            "Developmental Services Ontario (DSO) Hamilton 905-297-5604.\" ** FOUR SERVICES THE RED "
            "BOOK RECORD DOES NOT NAME AT ALL, all first-party. SUPPORTED GROUP LIVING RESIDENCES: "
            "\"With the support of Developmental Services Ontario (DSO), the matching process at "
            "Choices is designed to ensure that each person is supported to live in an environment "
            "where they are compatible with their peers\". SUPPORTED INDEPENDENT LIVING: \"SIL "
            "supports individuals in a variety of living arrangements — including those living on "
            "their own, with family members, or with roommates... The level of support varies from "
            "a few hours each day to a few hours each week\". HOST FAMILY: \"This program connects "
            "adults with developmental disabilities to families in the community... Choices is "
            "responsible for screening, approving, and providing ongoing supervision of these "
            "living arrangements\" — HOST FAMILY IS THE RAREST OF THESE AND WORTH NAMING: Layer 1 "
            "carried nothing describing a host-family arrangement in Hamilton as of 2026-08-20. "
            "COMMUNITY PARTICIPATION: \"We currently have two Community Participation Programs "
            "available - Mohawk CP (Hamilton Mountain) and Ernest CP (Dundas)\", "
            "community@choicesgroup.org. Hours Mon-Fri 8am-4pm; choices@choicesgroup.org. Currency: "
            "own sitemap lastmod 2026-03-06; Red Book 28301 updated 2026-04-21. Union-certified "
            "(S.E.I.U.). ⚠ /passport-funding and /annual-reports-financial-statements 404 at those "
            "guessed paths — the live nav items exist but the paths differ; do not store guesses."),
    },
    {
        "resource_id": "loc_unique_optimism",
        "name": "Unique Optimism Outdoor and Community Support Services",
        "short_name": "Unique Optimism",
        "plain_language_summary": (
            "A small, very active Hamilton operator running paid social and outing "
            "programmes for adults with developmental disabilities — an eight-week "
            "evening club and outings of three to six people, deliberately low-capacity "
            "for people who find crowds hard. Support workers and guardians come free. "
            "Prices are published and blocks sell out. 905-746-3841."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "", "phone": "905-746-3841",
        "overview_url": "https://www.uniqueoptimism.ca/",
        "intake_url": "https://www.uniqueoptimism.ca/trailblazersclub",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Founder and Director Ashley Wilson, named on both legs. NO STREET ADDRESS — it is a "
            "programme-at-venues operation, not a facility; the named venue is "
            "St. Stephen-on-the-Mount, 625 Concession St., Hamilton. Eligibility: Red Book 41220 "
            "\"Open to all adults with developmental disabilities\"; own site \"adults with "
            "developmental disabilities who are ready to step out, build confidence, and engage in "
            "life beyond four walls\". ⚠ TWO REGISTER FACTS DO NOT SURVIVE. (1) \"Some programs are "
            "Passport friendly\" is a RED BOOK-ONLY CLAIM: the string \"Passport\" appears ZERO "
            "times across all four of the org's own service pages. DO NOT PRINT PASSPORT "
            "ELIGIBILITY AS A FACT FOR THIS PROVIDER. (2) \"Fees vary\" badly understates it — the "
            "site publishes hard prices. PRICES, first-party: THE TRAILBLAZERS CLUB, 8 weeks, "
            "Wednesdays 6:30-8:30pm at 625 Concession St, \"All-Inclusive Price: $260 (Future "
            "sessions may vary in price)\" including themed weeks, snacks and materials. THE "
            "ADVENTURE CLUB, small-group outings of 3-6 people, per outing, HST included: Club GAIN "
            "$50 · Movie Adventure $75 · The Beatles Band $105 · Bowling $56 · Triple C Farm $50 · "
            "Friday Night Hangs $85, and \"All outings and pricing are inclusive, including "
            "transportation (unless otherwise stated)\". ** SUPPORT WORKERS AND GUARDIANS ARE FREE, "
            "verbatim: \"1:1 Support Workers | Guardians — Welcome at no extra cost and encouraged "
            "to join the fun\". CAPACITY AND SENSORY POSTURE, first-party: \"Tracking numbers in "
            "real time helps us stick to very comfy low-capacity limits. No overcrowding... I "
            "recognize the need to keep things sensory friendly in terms of space and crowds.\" "
            "⚠ TWO FACTS PHRASED TRUE IN BOTH WINDOWS. (a) The Trailblazers Club block that runs "
            "23 September to 11 November 2026 SOLD OUT before it started — \"All spots have been "
            "filled! Thank you!\" as at 2026-08-20 — and several Adventure Club outings are marked "
            "FULL (Club GAIN, The Beatles Band, Bowling, Friday Night Hangs). The programme runs; "
            "the fall block is closed; the next block opens after it. (b) TGIF NIGHTS ARE NOT "
            "RUNNING — the TGIF page says \"Check back in 2027!\" Do not carry TGIF as an available "
            "stream. REFRESH TRIGGERS: re-check /uo-tgif-nights in January 2027, and re-read prices "
            "each season. THIS IS A PAID, PRIVATE-PAY PROVIDER WITH SMALL CAPACITY THAT SELLS OUT — "
            "not a funded service. Currency is the strongest kind: own sitemap lastmod 2026-08-11, "
            "plus a fully dated Fall 2026 schedule; Red Book 41220 updated 2026-03-31."),
    },
    {
        "resource_id": "loc_adults_in_motion_hamilton",
        "name": "Adults in Motion — Hamilton",
        "short_name": "Adults in Motion Hamilton",
        "plain_language_summary": (
            "The Hamilton site of Adults in Motion, a community-based day programme on Main Street "
            "East for adults with developmental disabilities who are fairly independent. The first "
            "day is free, so you can try it before deciding. Weekdays 8:15 to 3:45. "
            "905-541-3723, hamilton@adultsinmotion.org."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Adults in Motion",
        "address": "627 Main St E, Hamilton, ON L8M 1J5",
        "phone": "905-541-3723",
        "overview_url": "https://adultsinmotion.org/day-programs",
        "intake_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "SIBLING ROW to the carried loc_adults_in_motion_oakville — same organisation, "
            "different site, built the same shape on purpose so the two read as siblings. The "
            "sweep's \"already carried: no\" was right about the Hamilton site and wrong about the "
            "organisation. ⚠ URL: the sweep's deep path "
            "/day-programs-for-adults-with-developmental-disabilities/ 301s to /day-programs — the "
            "destination is stored, and the redirect is recorded so nobody logs it as a 404. "
            "⚠ THE THREE EXCLUSIONS ARE THE WHOLE VALUE OF THIS ROW, own site verbatim: \"You can "
            "travel safely, in a small supervised group, out in the community.\" / \"Day-to-day "
            "personal care is something you manage on your own.\" / \"You're comfortable around "
            "others, without aggressive or disruptive behaviours.\" (Red Book 4956 states the same "
            "three harder.) A CAREGIVER OF AN ADULT WHO NEEDS PERSONAL CARE IS NOT ELIGIBLE HERE "
            "and should be routed to prog_above_and_beyond_adult_day, which publishes a hoyer lift "
            "and an adult change table. ⚠ AGES ARE NOT 18+ AS THE RED BOOK SAYS: the org's own page "
            "says adult members are \"Typically 21 and up. Many people join us after finishing high "
            "school\" and high-school students \"Around 16 and up\" on PD days, March break and "
            "holidays or through a school placement. SUPPORT RATIO, first-party: \"an average 5:1 "
            "level of support needs\", fluctuating by activity. HOURS: Mon-Fri 8:15-15:45 (both "
            "legs agree). COST: \"fees vary, contact for details\" — NO PRICE IS PUBLISHED ON "
            "EITHER LEG; do not invent one, and check before copying the Oakville row's Passport "
            "claim onto Hamilton. ROUTE, verbatim: \"Come spend a full day with us: meet the group, "
            "try the activities, and see how it feels before you decide anything. The first day is "
            "free.\" Currency: \"© 2026 Adults in Motion\" plus a live per-location contact form; "
            "Red Book 4956 Last Full Update 2025-08-27. The org has four sites — "
            "Kitchener-Waterloo, Cambridge, Hamilton, Oakville."),
    },
]

NEW_PROGRAMS = [
    # ═══════════ PRIORITY 3 — THE TWO UNIQUE CATEGORIES ═══════════
    {
        "program_id": "prog_rjchc_technology_access_clinic",
        "name": "Technology Access Clinic (Ron Joyce Children's Health Centre) — communication aids",
        "short_name": "Technology Access Clinic",
        "plain_language_summary": (
            "Hamilton's clinic for communication devices — it assesses what a child or "
            "adult needs in order to be understood, and authorises Assistive Devices "
            "Program funding for it. Parents can refer directly; no doctor needed. "
            "905-521-2100 ext. 77833. One warning first, because it costs families real "
            "money: buy a device — including an iPad with a communication app — before "
            "your assessment here and ADP will not reimburse it."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Health Sciences — Ron Joyce Children's Health Centre",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|developmental_disability|sensory|any",
        "diagnosis_gate_notes": (
            "Verbatim: \"provides augmentative and alternative communication (AAC) "
            "services for children and adults whose speech does not meet their "
            "face-to-face communication needs. TAC also serves children and adults whose "
            "handwriting does not meet their written communication needs due to a "
            "physical disability.\" ⚠ THE PEDIATRIC GATE IS HARD AND A SCHOOL-ONLY NEED "
            "DOES NOT QUALIFY — the goal \"cannot be exclusively at school\". But failing "
            "it is not a closed door: those children get a caregiver workshop and up to "
            "three follow-ups and \"can be referred to TAC again if they later meet the "
            "criteria.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "The clinic is the ADP authoriser, not the funder. ADP pays a share and, verbatim, "
            "\"client co-payment is often required\". Other funders named on the page: ACSD, ODSP, "
            "extended benefits, the Ontario Federation of Cerebral Palsy, the Ontario Autism "
            "Program and ALS Canada."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/developmental-pediatrics-and-rehabilitation/technology-access-clinic/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/developmental-pediatrics-and-rehabilitation/technology-access-clinic/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "AAC was a named gap axis and this is Hamilton's door. CATCHMENT, verbatim, and note "
            "the asymmetry: \"TAC serves residents of the Greater Hamilton Area, Brant and "
            "Haldimand-Norfolk Counties as well as adults who live in Burlington.\" BURLINGTON IS "
            "ADULTS-ONLY — a Burlington child is not served here. ** THE MONEY TRAP, stated twice "
            "on the page, verbatim: \"If you purchase a communication device (including an iPad "
            "with a communication app) before your TAC assessment, you will not be able to receive "
            "reimbursement for it through the Assistive Devices Program (ADP). ADP requires that an "
            "individualized assessment is completed to determine the most appropriate technology "
            "and vocabulary layout in order to access funding for a communication aid. Your TAC "
            "clinician may recommend something different than the device you have purchased prior "
            "to coming to our clinic. TAC can only recommend funding for communication systems "
            "approved by ADP.\" Surface it unasked, and attach it to any ADP answer. ** A SECOND "
            "MONEY CAVEAT, verbatim: \"Depending on length of time since original prescription, the "
            "client may not be immediately eligible to access Assistive Devices Program (ADP) "
            "funding\" — replacement is not automatic. ROUTE, verbatim: \"TAC accepts referrals "
            "from parents or caregivers, clinicians and physicians\" — PARENTS CAN SELF-REFER. Five "
            "named referral forms: Face-to-Face, Written, Face-to-Face AND Written, Consultation, "
            "Re-Open. CONTACT: RJCHC, 325 Wellington St N, Level 2 · 905-521-2100 ext. 77833 · fax "
            "905-521-4964 · tacinfo@hhsc.ca · Mon-Fri 07:30-17:30 · appointment changes 905-521-2100 "
            "ext. 44446. CURRENCY: per-URL sitemap lastmod 2025-12-16, corroborated independently "
            "by the ministry's communication_aids_vendors_en_march_2026.csv (resource last_modified "
            "2026-03-25), which registers Hamilton Health Sciences Corp under Communication Aids as "
            "both a Clinic and an Individual Authorizer. A duplicate adult-path page exists at "
            "/areas-of-care/medicine-and-complex-care/clinics/technology-access-clinic. ⚠ THE "
            "REGISTRY'S ADDRESS (237 Barton St E) IS THE CORPORATE ADDRESS AND MUST NEVER BE GIVEN "
            "TO A FAMILY AS AN RJCHC ADDRESS — see the loc_rjchc depth edit."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_cschn_ergotherapie",
        "name": "Services d'ergothérapie — Centre de santé communautaire Hamilton/Niagara (francophone occupational therapy)",
        "short_name": "CSCHN ergothérapie",
        "plain_language_summary": (
            "Occupational therapy in French, in Hamilton, for francophone adults 18 and "
            "over — and you do not have to be a patient of the health centre. Home safety "
            "and mobility assessment, help getting canes, walkers and wheelchairs funded, "
            "memory and cognitive assessment, chronic pain management, and navigation "
            "into home care. By appointment: Karine Wibrin, 905-528-0163 ext. 3236."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Centre de santé communautaire Hamilton/Niagara",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|mental_health|any",
        "diagnosis_gate_notes": (
            "The gate is language plus age, not diagnosis, and it is OPEN TO NON-CLIENTS "
            "— verbatim: \"Toutes les personnes francophones des régions de Hamilton et "
            "du Niagara, client ou non de l'équipe médicale du CSCHN.\" Age: \"adultes 18 "
            "ans et plus\". The disability hook is the service list: home safety and "
            "mobility assessment, help obtaining canes, walkers and wheelchairs, "
            "cognitive/memory assessment, chronic pain management, and navigation into "
            "home care."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⚠ COST IS NOT STATED ON THE OT PAGE and must not be flattened to \"free\". "
            "The best evidence is ORGANISATION-LEVEL: the directory records \"Fees: "
            "Free\" for CSCHN as a whole (2026-06-09). Carry it as \"the organisation's "
            "services are recorded as free; the OT page itself does not state a fee\"."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://cschn.ca/clinique-medicale/services-dergotherapie/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://cschn.ca/clinique-medicale/services-dergotherapie/",
        "contact_url": "https://cschn.ca/apercu-des-services/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "LAYER 1 CARRIED ZERO FRANCOPHONE HEALTH SERVICES BEFORE THIS ROW. The organisation's "
            "own gate is language, not disability (see loc_cschn_hamilton, where that disposition "
            "is recorded); THIS PROGRAMME is where the disability hook lives, which is why the "
            "programme ships and the organisation ships only as its provider row. ROUTE, verbatim: "
            "\"Tous nos services individuels sont sur rendez-vous.\" Phone the Hamilton extension, "
            "or complete the Formulaire de demande de services if you are not already a client. "
            "CONTACT — HAMILTON ONLY: Karine Wibrin, OT Reg. (Ont.), 905-528-0163 ext. 3236, 1320 "
            "rue Barton Est, Hamilton ON L8H 2W1, toll-free 1-866-437-7606, fax confidentiel "
            "905-528-9001. ⚠ THE WELLAND COUNTERPART (Jini Joo, OT Reg. (Ont.), 905-734-1141 ext. "
            "2251) IS RECORDED HERE SO IT IS NOT PUBLISHED TO A HAMILTON FAMILY BY MISTAKE. THE "
            "PAGE POSITIONS ITSELF AS A ROUTE INTO ADP — its own Resources block links "
            "\"Programme d'appareils et accessoires fonctionnels\", so wire this to the carried ADP "
            "rows. RELATED at the same centre: \"Gardez l'équilibre\", falls-prevention exercise "
            "and education groups with an occupational therapist, 55+. ⚠ DO NOT REPEAT \"RLISS\" "
            "ANYWHERE — CSCHN's older catchment prose still names the dissolved LHIN structure; it "
            "did not appear on the OT page loaded 2026-08-20, but the wording survives elsewhere on "
            "the site. ⚠ NAME VARIANT: the hnhbhealthline record calls this \"Occupational Therapy "
            "Services (Progression)\"."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ═══════════ THE HOSPITAL LAYER (RJCHC / HHS / MCH) ═══════════
    {
        "program_id": "prog_rjchc_childrens_dev_rehab",
        "name": "Children's Developmental Rehabilitation Program (Ron Joyce Children's Health Centre)",
        "short_name": "Children's Developmental Rehab",
        "plain_language_summary": (
            "Hospital-based rehabilitation for Greater Hamilton children and youth from birth to 19 "
            "whose neurological or developmental condition limits what their body can do — "
            "everything from serial casting and splinting to a Motion Lab, feeding programs, "
            "learn-to-skate, social thinking groups and a Moving on Teen Independence Program. "
            "905-521-2100 ext. 77950, at 325 Wellington Street North."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Health Sciences — Ron Joyce Children's Health Centre",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "19", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|developmental_disability|any",
        "diagnosis_gate_notes": (
            "Verbatim: \"provides services to children and youth from birth to 19 years "
            "old who experience functional limitations due to neurological or "
            "developmental issues in the Greater Hamilton Area.\" The gate is functional "
            "limitation from a neurological or developmental cause, not a named "
            "diagnosis."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⚠ COST IS NOT STATED ANYWHERE ON THE PAGE. Do not write \"free\". A phone question."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/developmental-pediatrics-and-rehabilitation/childrens-developmental-rehabilitation-program/",
        "amount_url": "",
        "eligibility_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/developmental-pediatrics-and-rehabilitation/childrens-developmental-rehabilitation-program/",
        "apply_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "CONTACT: 905-521-2100 ext. 77950; Therapeutic Recreationist ext. 74482; RJCHC, 325 "
            "Wellington St N. THE SERVICE LIST IS UNUSUALLY CONCRETE and is the useful part: "
            "balance bike training · choir · climbing wall, scootering and magic group · constraint "
            "therapy · feeding programs · Motion Lab · Moving on Teen Independence Program · "
            "occupational therapy groups (early hands) · pressure mapping · recreational therapy, "
            "learn to skate · serial casting · splinting · social thinking groups · speech groups · "
            "Youth Advisory Committee · 24-hour postural care. ** THE PAGE'S RECREATION BLOCK "
            "ROUTES FAMILIES TO MONEY, and none of it was in the sweep. Verbatim: \"City of "
            "Hamilton Recreation Fee Assistance Program: Acts as a broker for families who require "
            "assistance to financially access recreation programs in the community – Up to $100 "
            "(sports, music, art or dance). Contact Pat Mitchell: 905-546-2424 ext 4569\" — that is "
            "the carried prog_hamilton_rap, with a named contact we did not have. And: "
            "\"Recreational Choices Program through Easter Seals: Easter Seals will pay up to $250 "
            "per child registered to attend a recreational summer program. Application must be "
            "received by July 1st each year.\" A HARD ANNUAL DEADLINE, currently uncarried — flag "
            "it every spring. Also named: Jump Start (Canadian Tire) via \"Warren Oda (City of "
            "Hamilton) 905-546-2424 ext. 1395\", KidSport, the Hamilton Accessible Sports Council, "
            "the Ontario Wheelchair Sports Association, the free Hamilton Paracycling Training "
            "Program, and Community Living Hamilton's Cool Teen Summer Activities (ages 12-17). "
            "⚠ CURRENCY IS THE WEAK LEG — confidence medium: per-URL sitemap lastmod 2025-01-15 is "
            "a bulk-migration date and should be treated as undated, and the page still links a "
            "\"Community Camps 2019\" item."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_rjchc_infant_parent",
        "name": "Infant-Parent Program (Ron Joyce Children's Health Centre) — Hamilton's Infant and Child Development Program",
        "short_name": "Infant-Parent Program",
        "plain_language_summary": (
            "Hamilton's infant and child development service, for families with children "
            "0 to 30 months: developmental screening and assessment, speech-language "
            "consultation, home visits and parenting groups. You can refer your own child "
            "— no doctor's note — and workshops need no referral at all. 905-521-2100 "
            "ext. 77406. In-person workshops include transport help and limited on-site "
            "childcare."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Health Sciences — Ron Joyce Children's Health Centre",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "2", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|any",
        "diagnosis_gate_notes": (
            "⚠ THERE IS NO DISABILITY OR DIAGNOSIS CRITERION ON THE HOSPITAL'S PAGE — "
            "what it states is scope: \"services to children 0-30 months old and their "
            "families.\" ⚠ THE AGE DISCREPANCY MUST NOT BE AVERAGED: HHS says 0-30 "
            "months, the provincial band for Infant and Child Development Programs is "
            "birth to school entry, and HHS's own Circle of Security workshop runs to age "
            "6. Carry 0-30 months as the local intake band and do not split the "
            "difference."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Not stated on the page.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/developmental-pediatrics-and-rehabilitation/infant-parent-program/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/developmental-pediatrics-and-rehabilitation/infant-parent-program/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "THE ICDP DESIGNATION IS EXTERNAL, NOT ON THE HOSPITAL'S PAGE: HHS titles this only "
            "\"Infant-Parent Program\" and never uses the provincial name; the designation and the "
            "catchment both come from the OAICD member directory, which lists \"Infant-Parent "
            "Program Hamilton\" as the Hamilton member. ROUTE, verbatim: \"Please fill out the "
            "Family Referral Form and fax (or deliver) it to Ron Joyce Children's Health Centre. "
            "You are able to fill out this form as a parent/caregiver.\" Workshops need no referral "
            "— call ext. 77406 or register online. SERVICES: virtual and in-person parenting groups "
            "and workshops · IN-HOME SESSIONS · developmental assessments and screenings (Ages & "
            "Stages Questionnaires) · speech-language consultation · information and referral. "
            "Team: infant-parent specialists, a psychometrist, a psychologist, an SLP. ** THE "
            "PRACTICAL DETAIL THAT DECIDES WHETHER A CAREGIVER CAN ATTEND, verbatim: \"Our "
            "in-person workshops include prizes, transportation assistance & limited on-site "
            "childcare.\" NAMED WORKSHOPS: \"Ready, Set, Smile!\" (60-minute virtual) · \"Circle of "
            "Security Parenting Group\", 8 sessions, \"for moms, dads and, caregivers of children "
            "up to 6 years of age\" · \"Treasuring Your Toddler, Taming Their Tantrums\". CURRENCY "
            "IS STRONG AND BETTER THAN THE SITEMAP: the page publishes future-dated 2026 sessions "
            "(15 July 2026; eight weekly Friday sessions 11 September to 30 October 2026; Wednesday "
            "afternoons 16 and 23 September 2026); per-URL sitemap lastmod 2026-04-17. REFRESH "
            "TRIGGER: those dated session lists turn over each term — carry the shape, not the "
            "calendar. Contact: ext. 77406, ipp@hhsc.ca, fax 905-521-7953, RJCHC 325 Wellington St "
            "N Level 2."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hhs_adult_wheelchair_seating",
        "name": "Adult Complex Wheelchair and Seating Clinic (Hamilton Health Sciences)",
        "short_name": "Adult Wheelchair & Seating Clinic",
        "plain_language_summary": (
            "The Hamilton clinic that prescribes power and manual wheelchairs and custom "
            "seating, whose occupational therapists are registered to authorise Assistive "
            "Devices Program funding and fill in the forms for you. Two things worth "
            "knowing: on ODSP you are fully covered for most equipment, and you choose "
            "your vendor unless you need a power chair with tilt, recline or power legs. "
            "905-521-2100 ext. 77128."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Health Sciences",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|any",
        "diagnosis_gate_notes": (
            "No diagnosis gate is published. The service is defined by need: \"This "
            "service focuses on the prescription of power wheelchairs, manual "
            "wheelchairs, and postural seating supports (modular and custom), including "
            "facilitating access to funding through the Assistive Device Program.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⚠ TWO FACTS A FAMILY WILL NOT OTHERWISE BE TOLD, both verbatim. (1) \"ADP "
            "covers a percentage of the cost and you are responsible for the balance... "
            "CLIENTS WHO ARE ODSP RECIPIENTS ARE FULLY COVERED FOR MOST EQUIPMENT.\" (2) "
            "\"you will be asked to identify a vendor with whom you wish to work. The "
            "only exception... is if you require a power chair with powered seating "
            "options (tilt, recline, power legs) in which case you are limited to the "
            "vendor selected by the Ministry of Health.\""),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/rehabilitation/outpatient/adult-complex-wheelchair-and-seating-clinic/",
        "amount_url": "",
        "eligibility_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/rehabilitation/outpatient/adult-complex-wheelchair-and-seating-clinic/",
        "apply_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ CATCHMENT IS NOT PUBLISHED AND NO CATCHMENT STRING IS WRITTEN HERE. The page states "
            "a location, not a service area — and its sibling clinic (the Technology Access Clinic) "
            "DOES publish one, so this is a real asymmetry, not a site convention. Record: "
            "catchment not published; the clinic is located at RJCHC, 325 Wellington St N, Hamilton. "
            "THE OTs ARE THE AUTHORISERS, verbatim: \"The OTs in the seating clinic are registered "
            "authorizers for ADP and will complete the funding forms for you.\" Staffed by OTs "
            "registered with the College of Occupational Therapists of Ontario plus an OTA/PTA. "
            "⚠ RELOCATION, STILL POSTED AND NOT AN ERROR: \"Please note, the Adult Complex "
            "Wheelchair and Seating Clinic has moved across Wellington Street to the Ron Joyce "
            "Children's Health Centre.\" The ADULT clinic now sits inside the CHILDREN'S centre — "
            "do not let anyone \"fix\" this. CONTACT, new and much better than a switchboard: "
            "RJCHC, 325 Wellington St N, Level 1, inside the Prosthetics & Orthotics Clinic · "
            "905-521-2100 ext. 77128 · fax 905-577-8231 · 08:30-16:30. PREPARATION INSTRUCTIONS "
            "WORTH SURFACING: wear form-fitting clothing; bring information about your current "
            "wheelchair; bring someone if you need help with toileting or remembering details; "
            "\"we have a ceiling lift and are prepared to transfer you as needed\". ⚠ REGISTRY "
            "CAVEAT, stated plainly: HHS appears in the ministry's mobility_devices file under "
            "SEATING ONLY — not Ambulation Aids, Manual Wheelchairs or Power Wheelchairs, whose "
            "Hamilton rows are commercial vendors. The registry publishes VENDORS, not mobility "
            "AUTHORISERS, so it cannot corroborate the authoriser role; only this page can. "
            "Currency: per-URL sitemap lastmod 2025-01-15 is a bulk-migration date; the live "
            "relocation notice is the better signal."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hhs_audiology_clinic",
        "name": "HHS Audiology Clinic (Ron Joyce Children's Health Centre)",
        "short_name": "HHS Audiology Clinic",
        "plain_language_summary": (
            "The hospital audiology clinic at 325 Wellington Street North — the regional diagnostic "
            "centre for the Infant Hearing Program, and a full testing and hearing-aid service for "
            "all ages. Your doctor has to make the referral; you cannot book it yourself. The "
            "hearing test is paid by OHIP. Hearing aids are not: the Assistive Devices Program pays "
            "$500 toward one aid and $1,000 toward two, and you pay the rest. 905-521-7951."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Health Sciences",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory|any",
        "diagnosis_gate_notes": (
            "\"for people of all ages\", and explicitly \"including those with physical, "
            "developmental and emotional issues.\" ⚠ TWO DIFFERENT CATCHMENTS ON ONE "
            "PAGE: \"We are the regional diagnostic centre for the Infant Hearing Program "
            "for Hamilton, Brantford, Niagara, Haldimand and Norfolk\", but for general "
            "referral \"We serve anyone in Ontario.\""),
        "typical_annual_value_low": "500", "typical_annual_value_high": "1000",
        "typical_annual_value_notes": (
            "The split is the useful part: \"You do not have to pay for the hearing test. "
            "It is paid for by OHIP.\" But \"The cost of a hearing aid is not covered by "
            "OHIP. Most people will receive funding through the Assistive Devices "
            "Program... which will pay $500 towards the cost of one hearing aid and $1000 "
            "for the cost of two hearing aids.\" ⚠ THE 40-DAY TRIAL HAS A TRAP: exchange "
            "is free, \"but if you return them, the hearing aid deposit is "
            "non-refundable.\""),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/services/audiology-clinic/",
        "amount_url": "",
        "eligibility_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/services/audiology-clinic/",
        "apply_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ THE ROUTE IS PHYSICIAN-GATED — A PARENT CANNOT SELF-REFER, verbatim: \"It is easy to "
            "arrange a referral and an appointment in audiology. Please ask your family doctor to "
            "call our department or fax in a referral.\" A TAX FACT WORTH SURFACING, verbatim: "
            "\"You will be provided with the paperwork that can be submitted to your insurance "
            "company or for your income taxes, as hearing aids may be claimed as a medical "
            "device.\" A TRUST SIGNAL WORTH CARRYING: \"You will not feel pressured to buy. Our "
            "certified audiologists do not receive any money from hearing aid sales.\" CONTACT: "
            "RJCHC, 325 Wellington St N, Level 2 · 905-521-7951 · fax 905-521-4994 · Mon-Fri "
            "08:00-16:30, CLOSED 12:00-13:00. ** THE TWO-ROLE INTERACTION IN THE INFANT HEARING "
            "PROGRAM, and neither body's page states both: ASCY holds the IHP LEAD-AGENCY "
            "designation (loc_ascy, prog_central_south_infant_hearing); HHS Audiology is the "
            "regional DIAGNOSTIC centre. Two different roles in one programme. CURRENCY: per-URL "
            "sitemap lastmod 2025-11-18, corroborated by hearing_aids_vendors_en_march_2026.csv "
            "(resource last_modified 2026-03-25) listing Hamilton Health Sciences Corp at \"237 "
            "Barton St E., c/o RJCHC\". A duplicate adult-path page exists at "
            "/areas-of-care/medicine-and-complex-care/clinics/audiology-clinic."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_mch_cymh_outpatient",
        "name": "McMaster Children's Hospital — Child and Youth Mental Health Outpatient Clinic",
        "short_name": "MCH CYMH Outpatient",
        "plain_language_summary": (
            "Hospital outpatient mental health assessment and treatment for children and "
            "youth up to their 18th birthday, at two sites — McMaster Children's Hospital "
            "and Ron Joyce Children's Health Centre. Hamilton residents get more than "
            "families from the surrounding region: clinical outreach and psychological "
            "testing are Hamilton-only. 905-521-2100 ext. 77621. Expect a 20-30 minute "
            "questionnaire before the first visit."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Health Sciences — McMaster Children's Hospital",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Verbatim: \"These services are available to children and youth, up to their "
            "18th birthday.\" No diagnostic or disability criterion is stated — the gate "
            "is a presenting mental-health need, the same basis on which Layer 1 already "
            "carries loc_lynwood_charlton."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Cost not stated. An OHIP card is required in person; \"not needed for virtual care\"."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/mental-health/outpatient-clinic/",
        "amount_url": "",
        "eligibility_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/mental-health/outpatient-clinic/",
        "apply_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "** THE HAMILTON-VS-REGIONAL SERVICE SPLIT IS THE REASON THIS ROW EXISTS, and it is "
            "invisible from the parent page. Verbatim: \"Outpatient Services for City of Hamilton "
            "Residents — These services are available to children and youth, up to their 18th "
            "birthday, that live in the city of Hamilton: Mental Health Consultation and Assessment "
            "· Individual, Family, and Group Treatment · Clinical Outreach Services · Psychological "
            "Testing and Consultation Services · Brief Intervention Services\" versus \"Regional "
            "Outpatient Services — These services are available to children and youth that live in "
            "the region of Niagara, Haldimand, Brant, Burlington and Norfolk: Mental Health "
            "Consultation and Assessment · Individual, Family, and Group Treatment · Brief "
            "Intervention Services\". A HAMILTON FAMILY GETS CLINICAL OUTREACH AND PSYCHOLOGICAL "
            "TESTING THAT A BURLINGTON FAMILY DOES NOT. ⚠ TWO SITES, NOT ONE: \"McMaster Children's "
            "Hospital, 1200 Main St W, Hamilton ON L8N 3Z5, Level 3, Section G (Red)\" and \"Ron "
            "Joyce Children's Health Centre, 325 Wellington St N, Hamilton ON L8L 0A4, Level 3\". "
            "⚠ CONTACT CORRECTION: ext. 44446 does NOT appear on this page — it is the "
            "appointment-change line on the Technology Access Clinic page. This clinic publishes "
            "ONE number for both jobs, ext. 77621: \"For Outpatient Services at the Ron Joyce "
            "Children's Health Centre call 905-521-2100 ext. 77621\" and \"If you have lost the "
            "link, call us at (905) 521-2100 x. 77621 and we will resend the email.\" ⚠ THE "
            "REFERRAL ROUTE IS UNSETTLED AND MUST NOT BE INVENTED. The page names a \"Mental Health "
            "Consultation Referral Form\" and referral information via Access & System Navigation, "
            "but DOES NOT STATE WHO MAY REFER. Do not write \"self-referral\" or \"physician "
            "referral\" — neither is evidenced. A phone question is open on ext. 77621: can a "
            "parent refer directly, or must it come from a physician or from Contact Hamilton? "
            "PRACTICAL FACTS: the pre-visit email questionnaire is mandatory and takes 20-30 "
            "minutes; the first visit runs 1-2 hours; virtual or in-person is the family's choice; "
            "interpreters are arranged if you tell the scheduler; check in on the 1st floor at "
            "Central Registration & Scheduling, then take the lift to the 3rd floor. AN ATTENDANCE "
            "RULE WITH TEETH, verbatim: \"Patients who frequently cancel or fail to attend their "
            "appointments may not be able to continue receiving service\" — give 24-48 hours "
            "notice. ENTITY LEG: the page credits \"the Lynwood Charlton Centre (Hamilton's Lead "
            "Agency) Youth and Family Engagement\" teams as co-creators, which is a live tie to the "
            "carried loc_lynwood_charlton. Currency is the weak leg — sitemap lastmod 2025-01-15 is "
            "a bulk-migration date; the co-authorship credit to the current lead agency is the "
            "better signal."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_mch_cymh_day_treatment",
        "name": "McMaster Children's Hospital — Child and Youth Mental Health Day Treatment",
        "short_name": "MCH CYMH Day Treatment",
        "plain_language_summary": (
            "A voluntary four to six week day programme for youth 13 to 17 with complex "
            "mental health challenges — Monday to Friday at Ron Joyce Children's Health "
            "Centre, home every evening. A school board teacher is on the team, so "
            "schoolwork continues and the return to school is planned. Two surprises: it "
            "adds to existing care rather than replacing it, and a capable youth of any "
            "age can consent for themselves. 905-521-2100 ext. 72831."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Health Sciences — McMaster Children's Hospital",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "13", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Verbatim: \"a voluntary, intensive, short-term program for youth aged 13-17 "
            "years who are experiencing complex mental health challenges that are "
            "affecting their ability to function at home, in school or work, and in their "
            "community\". ⚠ CATCHMENT IS NOT STATED ON THIS PAGE and the sibling "
            "outpatient clinic's must not be asserted as this programme's own."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Cost not stated.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "Health Care Consent Act, 1996",
        "overview_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/mental-health/day-treatment/",
        "amount_url": "",
        "eligibility_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/childrens-health/mental-health/day-treatment/",
        "apply_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "THE FRESHEST PAGE IN THE WHOLE HAMILTON BATCH: per-URL sitemap lastmod 2026-08-14, six "
            "days before verification. ** TWO FACTS A CAREGIVER NEEDS AND CANNOT GET ELSEWHERE. (1) "
            "SCHOOL CONTINUES, verbatim: \"Our team includes a teacher from the Hamilton Wentworth "
            "District School Board. Our teacher will work with you and your school to plan how you "
            "can continue your schoolwork at your own pace while you are at Day Treatment\" — and "
            "the team will \"Send a letter to your principal explaining why you are not at school, "
            "and Speak with the school to better understand you and plan your return to school.\" "
            "(2) THE YOUTH CAN CONSENT FOR THEMSELVES, verbatim: \"The hospital operates under the "
            "Health Care Consent Act. This Act states that a capable patient of any age can consent "
            "(agree) to a treatment. The consent of a parent or caregiver is not necessary.\" The "
            "capacity test is published — the youth must understand the information relevant to the "
            "decision, understand the consequences of deciding or not, and be able to tell the team "
            "the decision — with a substitute-decision-maker fallback. And the part caregivers "
            "feel: \"If you are capable, you have the right to keep your information private from "
            "anyone you choose, including your parents/caregivers.\" ** IT DOES NOT REPLACE "
            "EXISTING CARE, verbatim: \"Day Treatment is an adjunct (complimentary) service, "
            "meaning it adds to and does not replace existing care. Youth continue to work with "
            "their community-based mental health providers, who remain actively involved in "
            "treatment planning and follow-up.\" (\"complimentary\" is the hospital's own typo.) "
            "** ATTENDANCE IS ENFORCED, verbatim: \"If you repeatedly cancel or fail to attend Day "
            "Treatment, you may be asked to leave the Day Treatment Program.\" SHAPE: \"a 4-6 week, "
            "group-based program that runs Monday to Friday. Youth attend during the day and return "
            "home each evening.\" Team: child and youth workers, occupational therapists, social "
            "workers, teachers. SPACES, worth surfacing to a sensory-sensitive family: multipurpose "
            "room, classroom, gymnasium, outdoor natural spaces, 3rd floor terrace garden, fully "
            "equipped kitchen, SENSORY ROOMS WITH ADJUSTABLE LIGHTING. LIMITS OF CONFIDENTIALITY, "
            "published and worth carrying because families ask: reporting is required if a child or "
            "youth under 16 is being hurt or at risk; if anyone is in imminent danger; if a "
            "regulated health professional has been sexually inappropriate; if a court official "
            "asks for records. HOUSE RULES: no racism, sexism or negative comments about sexual "
            "identity including on clothing; no violence, aggression, self-harm, bullying, "
            "threatening, lying or verbal abuse; no substances; \"Romantic relationships are not "
            "permitted between young people attending Day Treatment.\" ⚠ THE REFERRAL ROUTE IS NOT "
            "STATED ON THIS PAGE EITHER — same open phone question as the outpatient clinic, or ask "
            "on ext. 72831. Location: RJCHC, 325 Wellington Street N, 3rd floor."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ═══════════ ASCY'S OTHER TWO PROVINCIAL PROGRAMMES ═══════════
    {
        "program_id": "prog_central_south_blind_low_vision",
        "name": "Central South Blind-Low Vision Early Intervention Program (ASCY)",
        "short_name": "Blind-Low Vision (Central South)",
        "plain_language_summary": (
            "Free provincial early intervention for babies and young children who are blind or have "
            "low vision, delivered locally by ASCY from 26 Arrowsmith Road. It serves Hamilton, "
            "Niagara, Brant and Haldimand-Norfolk — wider than Hamilton alone. 905-385-7927 "
            "extension 221, or toll-free 1-866-826-4327."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Affiliated Services for Children and Youth (ASCY), for the Ontario Ministry of Children, Community and Social Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "5", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory",
        "diagnosis_gate_notes": (
            "Blindness or low vision, identified in the early years. The provincial programme's own "
            "eligibility lives on the ministry page; ASCY is the delivery agency for Central "
            "South."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Provincially funded; free to families.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://ascy.ca/",
        "amount_url": "",
        "eligibility_url": "https://www.ontario.ca/page/blind-low-vision-early-intervention-program",
        "apply_url": "https://ascy.ca/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ THE CATCHMENT RULE THAT BINDS ALL THREE ASCY PROGRAMMES: they have THREE DIFFERENT "
            "SERVICE AREAS and no row may give them one. Early Words is HAMILTON ONLY; Blind-Low "
            "Vision and the Infant Hearing Program both reach four counties. A Niagara or Brant "
            "family sent to Early Words is sent to the wrong door and is correctly served by these "
            "two. ⚠ AND THE CATCHMENT IS NOT ON THE PROGRAMME PAGE. ASCY's Blind-Low Vision "
            "programme page contains NO catchment prose at all — storing it as the catchment source "
            "would be a live 200 that does not evidence the fact built on it. The catchment source "
            "for this row is ascy.ca's own About block, verbatim: \"Central South Blind Low Vision "
            "Early Intervention Program, offered in Hamilton, Niagara, Brant, and Haldimand "
            "Norfolk\". CORROBORATING DATED LEG: ontario.ca/page/blind-low-vision-early-intervention"
            "-program lists ASCY under the heading \"Hamilton, Niagara, Brant and Haldimand-"
            "Norfolk\" with 905-385-7927 and toll-free 1-866-826-4327, page Updated 2025-10-15. "
            "CONTACT: 26 Arrowsmith Road Unit 1, Hamilton · 905-385-7927 ext. 221. "
            "serves_municipalities is Hamilton for this pass; extend when Niagara and Brant "
            "disposition their own cells rather than authoring duplicates. ⚠ DO NOT QUOTE ASCY'S "
            "HOMEPAGE IHP CARD as prose — its region label carries the typo \"Norolk\"; the About "
            "block is spelled correctly and is what is quoted here."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_central_south_infant_hearing",
        "name": "Central South Infant Hearing Program (ASCY)",
        "short_name": "Central South IHP",
        "plain_language_summary": (
            "The provincial Infant Hearing Program for Hamilton, Niagara, Brant and "
            "Haldimand-Norfolk — newborn hearing screening, follow-up, and language development "
            "support for babies and young children who are deaf or hard of hearing. ASCY is the "
            "lead agency and the regional office is in Hamilton; the diagnostic testing itself is "
            "done at the HHS Audiology Clinic. 905-385-7927 or 1-866-826-4327."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Affiliated Services for Children and Youth (ASCY), for the Ontario Ministry of Children, Community and Social Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "5", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory",
        "diagnosis_gate_notes": (
            "Permanent hearing loss identified in infancy or the early years, plus infants at risk "
            "identified through newborn screening."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Provincially funded; free to families.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://ascy.ca/",
        "amount_url": "",
        "eligibility_url": "https://www.ontario.ca/page/infant-hearing-program",
        "apply_url": "https://ascy.ca/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ UNLIKE BLIND-LOW VISION, THIS PROGRAMME'S OWN PAGE CARRIES ITS CATCHMENT, verbatim: "
            "\"The Central South Infant Hearing Program (CSIHP) serves the Brant, Haldimand-Norfolk, "
            "Hamilton and Niagara communities. The Regional Infant Hearing Program Office is "
            "located in Hamilton. The Central South IHP is part of a provincial system of 12 Infant "
            "Hearing Programs.\" Store the catchment from the programme page for THIS row and from "
            "ascy.ca's About block for Blind-Low Vision — see the H095 rule recorded on "
            "prog_central_south_blind_low_vision, and never give ASCY's three programmes one "
            "service area (Early Words is Hamilton only). CORROBORATING DATED LEG: "
            "ontario.ca/page/infant-hearing-program lists ASCY under \"Hamilton, Niagara, Brant and "
            "Haldimand Norfolk\" with 905-385-7927 and 1-866-826-4327, page Updated 2026-07-13 — "
            "the freshest of the three ministry pages. ** TWO ROLES IN ONE PROGRAMME, and neither "
            "body's page states both: ASCY holds the LEAD-AGENCY designation; the HHS Audiology "
            "Clinic (prog_hhs_audiology_clinic) is the REGIONAL DIAGNOSTIC CENTRE for Hamilton, "
            "Brantford, Niagara, Haldimand and Norfolk. A family told only \"go to ASCY\" will not "
            "know where the test happens. CONTACT: 26 Arrowsmith Road Unit 1, Hamilton, "
            "905-385-7927. serves_municipalities is Hamilton for this pass; extend when the other "
            "counties disposition their own cells."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════ COMMUNITY LIVING HAMILTON'S PROGRAMME LAYER ═══════════
NEW_PROGRAMS += [
    {
        "program_id": "prog_clh_passport_ssah_fund_mgmt",
        "name": "Passport and SSAH Fund Management (Community Living Hamilton)",
        "short_name": "CLH fund management",
        "plain_language_summary": (
            "Community Living Hamilton will manage your Passport or Special Services at Home money "
            "for you — and, crucially, it fronts the cost of eligible purchases and handles the "
            "claims, so you are never left paying out of pocket and waiting to be paid back. The "
            "fee is 10% of what you spend, for Passport. Ask separately about SSAH; no SSAH fee is "
            "published. 905-528-0281 extension 262."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Community Living Hamilton",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "prog_passport_full", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "The gate is holding MCCSS individualised funding — Passport or SSAH — which "
            "is itself developmental-disability gated. Passport is 18+ and SSAH is 0-17, "
            "so THIS ROW SPANS BOTH SIDES OF THE 18 TRANSITION, which almost nothing else "
            "does."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "It is a fee, not a benefit: \"Passport fund management services is offered "
            "at fee of just 10% of the total cost of funds spent, making it a flexible "
            "option that adapts to your actual usage.\" ⚠ DO NOT GENERALISE THE 10% — the "
            "page prices PASSPORT only and publishes no SSAH fee. Write \"10% for "
            "Passport fund management; ask about SSAH\"."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://communitylivinghamilton.com/services-supports/for-adults/passport-ssah-fund-management/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://communitylivinghamilton.com/services-supports/for-adults/passport-ssah-fund-management/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "** THE SINGLE MOST USEFUL SENTENCE IN THE HAMILTON BATCH, verbatim: \"Community Living "
            "Hamilton will front the cost of any eligible purchases, programs, and services—and "
            "handle all the paperwork and claims—so you're never stuck paying out of pocket or "
            "navigating the process on your own.\" PASSPORT IS A REIMBURSEMENT PROGRAMME AND A "
            "FAMILY WITHOUT FLOAT CANNOT USE IT. Cost-fronting is the workaround, and it is the "
            "answer to \"we were approved but we can't afford to pay first\". ROUTE: Coordinator of "
            "Community Resources, 905-528-0281 ext. 262; the page also points to the Passport One "
            "website for building your own plan. ⚠ CLH'S E-MAIL DOMAIN IS clham.com, NOT "
            "communitylivinghamilton.com — info@clham.com (decoded from the site's Cloudflare "
            "data-cfemail obfuscation). Fax 905-528-5156. HAMILTON HAS THREE PASSPORT/SSAH FUND "
            "MANAGERS and only this one publishes a price: Community Living Hamilton (10%), Beth "
            "Tikvah Foundation (loc_beth_tikvah_hamilton, no fee published) and S.A.I.L. "
            "(loc_sail_special_needs, no fee published). The comparison a family most wants is the "
            "one nobody can make. ⚠ CURRENCY IS THE WEAKEST LEG IN THE CLH CLUSTER — no date on the "
            "page itself; the org-wide dated artifacts are a 2026-2029 Strategic Plan and a 2025-26 "
            "Annual Report uploaded 2026/07."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_clh_respite_charlton",
        "name": "Adult Respite and Child & Youth Respite, Charlton site (Community Living Hamilton)",
        "short_name": "CLH Charlton respite",
        "plain_language_summary": (
            "Overnight and weekend respite at Community Living Hamilton's Charlton site — "
            "two streams, reached through two different agencies. Adults are referred by "
            "Developmental Services Ontario, 1-877-376-4674; children and youth by "
            "Contact Hamilton, 905-570-8888. Weekend day respite runs ages 6 to 18; "
            "overnight runs to 21. Both can be bought fee-for-service with Passport or "
            "SSAH, but no rate is published."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Community Living Hamilton",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "6", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Adults: \"a fun, enriching experience for adults with developmental "
            "disabilities.\" Children and youth: for \"a child with an intellectual or "
            "developmental disability\". AGES: day respite \"for kids aged 6 to 18... on "
            "Saturdays and Sundays\"; overnight \"children and youth aged 6 to 21... on "
            "weekends, holidays, March break, and over the Summer and Winter breaks\". ⚠ "
            "THE OVERNIGHT BAND RUNS TO 21, THREE YEARS PAST THE DAY BAND."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Ministry-funded when accessed by referral. Fee-for-service is available on "
            "both streams — adult \"ideal for individuals with Passport funding\", child "
            "and youth \"ideal for families with SSAH funding\" — but ⚠ NO RATE IS "
            "PUBLISHED FOR EITHER. A phone question is open on 905-528-0281."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://communitylivinghamilton.com/services-supports/for-adults/overnight-childrens-respite-charlton/",
        "amount_url": "",
        "eligibility_url": "https://communitylivinghamilton.com/services-supports/for-children-youth/childrens-day-respite/",
        "apply_url": "https://communitylivinghamilton.com/services-supports/for-children-youth/childrens-day-respite/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "THE STRONGEST SINGLE ANSWER TO \"who provides respite in Hamilton\", and the "
            "two-doors fact is the part a generic answer gets wrong. ** TWO DIFFERENT DOORS, both "
            "verbatim. Adults: \"By referral from the Developmental Services Ontario Hamilton – "
            "Niagara Region office at 1-877-376-4674.\" Children and youth: \"By referral from "
            "Contact Hamilton at 905-570-8888\". A FAMILY WITH A 17-YEAR-OLD AND A FAMILY WITH A "
            "19-YEAR-OLD GO TO DIFFERENT AGENCIES. This row is where the carried loc_dsohnr and "
            "loc_contact_hamilton finally do visible work. ⚠ URL TRAP: the adult page's slug is "
            "/for-adults/overnight-childrens-respite-charlton/ but the page renders \"Adult "
            "Respite\" — do not label the stored URL from the slug. ⚠ A DEAD LINK ON CLH'S OWN "
            "PAGE: the child and youth page routes families to http://contacthamilton.com/main/; "
            "the carried loc_contact_hamilton stores https://contacthamilton.ca/, which is correct. "
            "Store ours, not theirs. communitylivinghamilton.com/respite/ 404s. Currency is the "
            "weak leg — no date on either page; the org's 2026 site rebuild and 2026/07 document "
            "uploads are the signal."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_clh_in_the_know_on_the_go",
        "name": "In The Know & On The Go (Community Living Hamilton)",
        "short_name": "In The Know & On The Go",
        "plain_language_summary": (
            "Evening social sessions and day outings for adults and transitional-age "
            "youth 18+ with a developmental disability — cooking clubs, men's and ladies' "
            "nights, coffee socials and trips around the city. You pay per session and "
            "Passport or SSAH can pay for it: outings roughly $60 to $170, eight-week "
            "evening sessions roughly $320 to $680. 905-528-0281 ext. 262."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Community Living Hamilton",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Verbatim: \"In The Know & On The Go sessions and outings are available to adults and "
            "transitional age youth (18+) with a developmental disability and are an allowable "
            "expense under Passport and SSAH.\""),
        "typical_annual_value_low": "60", "typical_annual_value_high": "680",
        "typical_annual_value_notes": (
            "⚠ CARRY THE SHAPE, NOT THE CALENDAR — the session list turns over every "
            "term. THE DURABLE FACTS: single-day outings about $60-$170; multi-week "
            "evening sessions about $320-$680 for eight weeks; all "
            "Passport/SSAH-allowable; register online per session. (Autumn 2026 prices "
            "read 2026-08-20 ran from a $320 Coffee Social to a $680 eight-week Community "
            "Kitchen.) REFRESH TRIGGER: re-read the band each term."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://communitylivinghamilton.com/services-supports/fee-for-service-programming/in-the-know-on-the-go/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://communitylivinghamilton.com/services-supports/fee-for-service-programming/in-the-know-on-the-go/",
        "contact_url": "https://communitylivinghamilton.com/services-supports/fee-for-service-programming/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "WHY IT MATTERS: this is the concrete answer to \"what can I actually spend Passport on "
            "in Hamilton\" — a question Layer 1 previously answered only in the abstract. CURRENCY "
            "IS THE STRONGEST IN THE CLH CLUSTER: a live registration calendar with future-dated "
            "sessions running to 28 November 2026, loaded 2026-08-20. Venue 191 York Blvd and "
            "around the city. Contact 905-528-0281 ext. 262, info@clham.com."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_clh_dragonfly_adventures",
        "name": "Dragonfly Adventures (Community Living Hamilton)",
        "short_name": "Dragonfly Adventures",
        "plain_language_summary": (
            "A summer week-long day programme at 22 Leeming Street, Monday to Friday 8:30 to 3:30, "
            "$950 a week — and despite the name it is for ADULTS and transitional-age youth 18 and "
            "over with a developmental disability, not children. Passport and SSAH can pay for it. "
            "Ask the Manager of Client Services on 905-961-7122."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Community Living Hamilton",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Verbatim: \"available to adults and transitional age youth (18+) with a "
            "developmental disability and are an allowable expense under Passport and "
            "SSAH.\" ⚠ A NAME TRAP THAT RUNS THE OPPOSITE WAY TO THE USUAL ONE: "
            "\"Dragonfly Adventures\" reads as a children's camp, so a caregiver of a "
            "22-year-old would skip it on the name."),
        "typical_annual_value_low": "950", "typical_annual_value_high": "950",
        "typical_annual_value_notes": (
            "$950 per week, Monday to Friday 08:30-15:30, per the programme page. Passport and SSAH "
            "allowable."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://communitylivinghamilton.com/services-supports/fee-for-service-programming/dragonfly-summer-adventures/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://communitylivinghamilton.com/services-supports/fee-for-service-programming/dragonfly-summer-adventures/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ PHRASED TRUE IN BOTH WINDOWS: this is an ANNUAL SUMMER WEEK-LONG DAY PROGRAMME. As "
            "at 2026-08-20 its 2026 calendar showed weeks of 10-14, 17-21 and 24-28 August with "
            "registration open, and 24-28 August was the last session posted. After 28 August 2026 "
            "the page will show no open sessions until the 2027 calendar posts. DO NOT SHIP THE "
            "WORDS \"REGISTRATION IS OPEN\" AS A STANDING FACT. REFRESH TRIGGER: 2026-08-28, then "
            "each spring. KEPT AS A SEPARATE ROW FROM In The Know & On The Go DELIBERATELY: "
            "different site (22 Leeming St), different manager and phone (905-961-7122, not ext. "
            "262), different cost model (flat weekly, not per session), different season. A family "
            "asking \"is there a summer programme for my 19-year-old\" and a family asking \"is "
            "there something on Thursday evenings\" are asking different questions. FILLS A REAL "
            "HOLE: Layer 1 carries prog_hamilton_camp_kidaca_support, a CHILDREN'S camp subsidy, "
            "and nothing for adult or transitional-age summer programming."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_clh_employment_services",
        "name": "Employment Access Program and Transitional Employment Program (Community Living Hamilton)",
        "short_name": "CLH employment services",
        "plain_language_summary": (
            "Two employment streams with two different doors. Employment Access supports "
            "anyone 16 and over with any disability to find work. Transitional Employment "
            "is for people 18 and over with a developmental disability, through "
            "pre-employment training and volunteer placements. So a physically disabled "
            "17-year-old qualifies for one and not the other. 905-528-0281, "
            "info@clham.com."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Community Living Hamilton",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any|developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "TWO GATES ON ONE PAGE and the contrast is the point. Employment Access: "
            "\"support individuals aged 16 and up with a disability\" — ANY DISABILITY, "
            "16+. Transitional Employment: \"If you're 18 or older and have a "
            "developmental disability\" — DEVELOPMENTAL ONLY, 18+. A physically disabled "
            "17-year-old qualifies for one and not the other. No other Layer 1 row makes "
            "that distinction locally."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⚠ COST AND FUNDER ARE NOT STATED ON THE PAGE. Do not write \"free\"."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://communitylivinghamilton.com/services-supports/for-employment/employment-services/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://communitylivinghamilton.com/services-supports/for-employment/employment-services/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "THE BENEFITS HOOK, verbatim: the Employment Access supports list includes \"Accessing "
            "financial supports (including ODSP Employment Start-Up Benefits)\" — a direct join to "
            "the carried ODSP rows. ON SITE: a \"fully accessible Employment Services Centre\" with "
            "computers, printers, fax, resume software and a job board, plus regular workshops on "
            "job readiness, interviews, networking, workplace safety and job retention. "
            "TRANSITIONAL EMPLOYMENT CONTENT: pre-employment training, VOLUNTEER placements, "
            "practical workshops, one-on-one coaching. ⚠ THE PLACEMENT IS UNPAID VOLUNTEER WORK — "
            "the honest contrast is prog_goodwill_pathways, where the placement pays minimum wage. "
            "CONTACT: Community Placement Specialists, 905-528-0281, info@clham.com (decoded from "
            "the page's Cloudflare data-cfemail obfuscation). Currency: current 2026 site, no page "
            "date — medium confidence, and the cost silence is why."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════ RESPITE, ADULT DAY PROGRAMMES AND SERVICE LINES ═══════════
NEW_PROGRAMS += [
    {
        "program_id": "prog_lynwood_forest_avenue",
        "name": "Forest Avenue Program (Lynwood Charlton Centre) — youth dual-diagnosis out-of-home respite",
        "short_name": "Forest Avenue Program",
        "plain_language_summary": (
            "Free scheduled out-of-home respite and treatment for youth aged 10 to 18 who have both "
            "developmental needs and mental health needs alongside challenging behaviour — a "
            "six-bed house on Forest Avenue. Each family gets a stay once a month on a rotating "
            "basis, so it is a planned break rather than something you can call on in a crisis. "
            "Referrals go through Contact Hamilton, 905-570-8888."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Lynwood Charlton Centre",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "10", "age_max": "18", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability|mental_health",
        "diagnosis_gate_notes": (
            "Own page, verbatim, AND IT DEFINES DUAL DIAGNOSIS WHERE THE DIRECTORY DOES "
            "NOT: \"Youth (10-18 years) with a dual diagnosis (developmental needs + "
            "mental health in combination with challenging behaviours) that have made "
            "home life unstable or unsafe.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Programme Details block, verbatim: \"Fees: Free\".",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.lynwoodcharlton.ca/live-in-treatment/forest-avenue",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://www.lynwoodcharlton.ca/live-in-treatment/forest-avenue",
        "contact_url": "https://www.lynwoodcharlton.ca/contact",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CLOSES TWO ZERO-COVERAGE AXES AT ONCE — dual diagnosis in children and youth, and free "
            "out-of-home respite — and the sweep nearly missed it because the programme is named "
            "after a street. The carried loc_lynwood_charlton is an intake_routing row about the "
            "CYMH lead-agency function and carries none of this. SHAPE, verbatim: \"The Forest "
            "Avenue Program is a 6-bed, intensive out of home treatment program for youth aged "
            "10-18\". ** THE FACT A CAREGIVER ACTUALLY NEEDS, verbatim: \"Each famil[y] receive[s] "
            "services 1x/month on a rotating basis.\" THIS IS SCHEDULED MONTHLY RESPITE, NOT "
            "ON-DEMAND — a family in crisis this week is not helped by it. Respite framing, "
            "verbatim: \"Short-term stays designed to prevent burnout for families · Consistent, "
            "scheduled breaks tailored to each family's needs\". STAFFING: child and youth workers, "
            "an on-site occupational therapist, and consultative resources including a psychiatric "
            "nurse practitioner, an FASD CONSULTANT and a complex needs consultant. SCHOOL: \"We "
            "will support children attending their current school placement, or will work with them "
            "to explore other school options\". ROUTE, verbatim: \"Referrals to the Forest Avenue "
            "Program are made through Contact Hamilton\" — 905-570-8888, info@contacthamilton.ca, "
            "i.e. the carried loc_contact_hamilton; there is a Make a Referral button on the site. "
            "⚠ TWO NAMES FOR ONE SERVICE ARRAY, BOTH LIVE, NEITHER RETIRED: the own page says it is "
            "\"part of the Children with Complex Needs Partnership service array which includes "
            "case management support and respite support\", while Red Book 34646 (updated "
            "2026-05-06) says it is \"part of the service array available through the Guiding "
            "Partnerships and Solutions (GPS) Program\". Carry the own-site name as current and GPS "
            "as the alias a referring professional may use; DO NOT DECLARE GPS DEFUNCT — there is "
            "no dated record of a rename. Site: 135 Forest Ave, Hamilton ON L8N 1X6, 905-527-3396; "
            "organisation 905-389-8765, info@lynwoodcharlton.ca."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_extend_a_family_buddy",
        "name": "Buddy, 1:1 Buddy, Virtual Buddy and the Host Family Program (Hamilton & District Extend-A-Family)",
        "short_name": "Extend-A-Family Buddy & Host Family",
        "plain_language_summary": (
            "Free volunteer matching for neurodivergent children and teens in Hamilton — "
            "and real respite for the family. A Buddy takes your child out 6 to 8 hours a "
            "month; a 1:1 Buddy comes with them to group programmes; a Virtual Buddy "
            "meets online. The Host Family Program goes further: a volunteer family gives "
            "at least 8 hours of respite a month for at least a year. 905-383-2885."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton and District Extend-A-Family",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism|developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "The organisation \"provides social opportunities and friendships to children "
            "with neurodivergencies and/or developmental delays while providing respite "
            "to their families.\" Red Book: \"Open to all youth with special needs.\" The "
            "Buddy streams are child- and teen-facing, but the organisation's Connections "
            "Club reaches 13-25, so IT IS NOT AN ADULT-FREE ORGANISATION."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Red Book FEES_FEE: None — free.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamiltonextendafamily.com/our-programs",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://www.hamiltonextendafamily.com/our-programs",
        "contact_url": "https://www.hamiltonextendafamily.com/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "THE FOUR STREAMS, own-site wording. BUDDY: \"encourages a one-to-one match between a "
            "volunteer and a neurodivergent child. The volunteer takes the child or teen on outings "
            "in the community for 6-8 hours each month.\" 1:1 BUDDY: \"A volunteer is matched with a "
            "neurodivergent child and the two attend our ASD/Recreation programs together... a "
            "fantastic opportunity for youth who wish to attend our group programs, but typically "
            "do best with 1:1 support.\" VIRTUAL BUDDY: \"matched with volunteers from the community "
            "and meet regularly over online platforms... while caregivers can take some time for "
            "themselves.\" ** THE HOST FAMILY PROGRAM IS THE DEEPEST RESPITE EAF OFFERS AND THE "
            "SWEEP MISSED IT, verbatim: \"Volunteer families from the community are matched with a "
            "child or teen that has a developmental delay... The family agrees to provide a minimum "
            "of 8 hours of respite each month for at least a year.\" THE RESPITE HOOK IS EXPLICIT, "
            "Red Book: \"the caregivers benefit from additional respite.\" ROUTE: one Online "
            "Membership Application (or a downloadable PDF) registers the child with the "
            "organisation, then you choose programmes. ⚠ A LIVE PRE-SCREENING GATE, verbatim: \"All "
            "participants must complete a pre-screening survey online each time prior to attending "
            "our programs. Participants will not be permitted to join in-person events until a "
            "parent/guardian has successfully completed the survey\", plus a contactless temperature "
            "check. ⚠ ADDRESS: the carried loc_extend_a_family address is RIGHT and the Red Book's "
            "is WRONG — own site footer today: \"Hamilton & District Extend-A-Family, 200 Glendale "
            "Avenue North, Hamilton, ON, L8L 7K3\", 905-383-2885, "
            "officemanager@hamiltonextendafamily.com, mail to 3-200 Glendale Ave N. Red Book 36676 "
            "gives 1022 Barton St E and eaf@execulink.com — DO NOT STORE EITHER. Currency: Red Book "
            "Last Full Update 2026-01-07; own site live with an application and the pre-screening "
            "requirement, but no dated post — medium currency, high on substance. The org's fuller "
            "menu, for context: The Day Program (\"a minimum of six hours of respite time\") · "
            "ASD/Recreation Program (about six programmes a month across Hamilton) · Teen and Young "
            "Adult Connections Club (13-25) · Summer Support Program (four student workers, 8-12 "
            "children each, July-August) · Holiday Hamper Program · Homework Club, PAUSED (say "
            "\"paused\", not \"gone\")."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_mishka_twilight_connections",
        "name": "Twilight Connections Respite Program (Mishka Social Services)",
        "short_name": "Twilight Connections",
        "plain_language_summary": (
            "Free out-of-home respite for newcomer, immigrant and refugee youth with developmental "
            "disabilities, run by Mishka Social Services in Hamilton in English and Arabic. There "
            "is nothing else in Hamilton at that intersection. No age band and no schedule are "
            "published, so call extension 705 before turning up: 289-864-4100 ext. 705 or "
            "intake@mishkasocialservices.org."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Mishka Social Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Verbatim: \"newcomers, immigrants, and refugee youth with developmental "
            "disabilities\". ⚠ THERE IS NO AGE BAND ANYWHERE. \"Youth\" is the only word "
            "either source uses, the directory Age Range field is empty and the own page "
            "says nothing. DO NOT INVENT A RANGE."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Red Book Fee: None. The organisation's own page publishes no fee at all, so \"free\" "
            "is registry-sourced here."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://mishkasocialservices.org/respite/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://mishkasocialservices.org/respite/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Layer 1 carried nothing at the newcomer × developmental-disability intersection in "
            "Hamilton as of 2026-08-20. Mishka Social Services is Registered Charity No. 796452092 "
            "RR 0001, published on its own footer. LANGUAGES: English and ARABIC. ROUTE: \"Fill out "
            "the registration form online or contact for information\" — first-party there is a "
            "REGISTER button linking to a Google Form. ⚠ NO SCHEDULE AND NO VENUE ARE PUBLISHED ON "
            "THE ORGANISATION'S OWN PAGE; the venue — Hamilton Mountain Mosque, 1545 Stone Church "
            "Rd E, Hamilton ON L8W 3P8 — comes from Red Book 41267 only. A family should call ext. "
            "705 first. ⚠ A BLOCK RECORDED AS A BLOCK, NOT AN ABSENCE: "
            "mishkasocialservices.org/respite/ returns 403 to a UA-spoofed curl because of a "
            "Cloudflare interstitial (body = \"Just a moment...\"). It is NOT a 404 and NOT a dead "
            "page — the real body was retrieved through a text-extraction proxy and carries the "
            "org's own nav, the programme prose quoted here and the charity number. CURRENCY, "
            "first-party: \"Copyright © 2026 Mishka Social Services\" and page assets served from "
            "/wp-content/uploads/2026/08/ and /2026/04/; Red Book updated 2026-04-29. The Red Book "
            "files it under \"Children's Out of Home Respite Care\" with sub-tags "
            "\"Immigrants/Refugees\" and \"Developmental Disabilities\". THE ORGANISATION IS BIGGER "
            "THAN THIS ROW — it also runs Sanad, Mishka Therapy, BarakahBox, Sawa Youth Centre, a "
            "Senior Wellness Program and a Parenting Program in Hamilton plus Niagara programmes; "
            "only Twilight Connections is evidenced to the disability bar today."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_above_and_beyond_adult_day",
        "name": "Above & Beyond Adult Day Program (Copetown)",
        "short_name": "Above & Beyond Adult Day",
        "plain_language_summary": (
            "A weekday adult day programme at the Copetown community centre for adults 18 and over "
            "with special needs or an intellectual or developmental disability. It is the one "
            "Hamilton adult day programme that publishes a hoyer lift and an adult change table, "
            "so it is the option for someone who needs personal care. Passport funding pays for it; "
            "the base rate is $90 a day. 905-979-4813."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Above & Beyond Adult Day Program",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "intellectual_disability|developmental_disability",
        "diagnosis_gate_notes": (
            "Red Book 41483 eligibility, verbatim: \"Adults who are diagnosed with special needs, "
            "intellectual disabilities, or developmental disabilities.\" Age Range field: \"18+\"."),
        "typical_annual_value_low": "90", "typical_annual_value_high": "90",
        "typical_annual_value_notes": (
            "\"Base rate $90 daily. Program is covered by DSO Passport Program.\" ⚠ THIS FIGURE IS "
            "RED BOOK-SOURCED (record 41483, Last Full Update 2026-07-27) — the organisation's own "
            "site publishes NO price. Attribute it, do not present it as first-party."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.anbadultdayprogram.ca/",
        "amount_url": "https://redbook.hpl.ca/node/41483",
        "eligibility_url": "https://redbook.hpl.ca/node/41483",
        "apply_url": "https://www.anbadultdayprogram.ca/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Before this row Layer 1 carried NO Hamilton adult day programme at all — the only "
            "adult-day row in the inventory was loc_adults_in_motion_oakville, a Halton row. ** THE "
            "ACCESSIBILITY FACT IS THE REASON THIS ROW MATTERS, first-party verbatim: \"We are a "
            "fully accessible program with an adult change table and hoyer lift\". It is the only "
            "Hamilton adult day programme in the batch that publishes either, and it is the mirror "
            "image of the Dundas Learning Centre's published exclusion "
            "(prog_dundas_learning_centre, \"The building is not wheelchair accessible\") and of "
            "Adults in Motion's personal-care exclusion. ROUTE THE HIGH-SUPPORT CASE HERE. HOURS: "
            "Mon-Fri 09:30-15:30, closed weekends. ROUTE: \"Contact for information\" — phone "
            "first; Passport is the payment path, so a family holding Passport can direct it here. "
            "⚠ MUNICIPALITY CAVEAT, not smoothed over: the sweep and the Red Book address block say "
            "\"1950 Governors Rd, Dundas\"; the organisation's OWN site says \"1950 Governors Rd, "
            "Hamilton\". Copetown is in the former Township of Flamborough, not Dundas. The plain "
            "address and postal code are stored and no former municipality is asserted. NAME: the "
            "org styles it with an ampersand, the Red Book uses \"and\". Contact 905-979-4813, "
            "anbadultdayprogram@gmail.com, Copetown Community Centre, 1950 Governors Rd, Hamilton "
            "ON L9H 5E3. CURRENCY, first-party: own sitemap lastmod 2026-06-11 plus the live line "
            "\"We are accepting new students\"; Red Book updated 2026-07-27. INTERACTION: the "
            "City's prog_hamilton_special_supports funds an \"Adult Day Program\" item for "
            "OW/ODSP/low-income streams."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_dundas_learning_centre",
        "name": "Dundas Learning Centre and Civitan Place",
        "short_name": "Dundas Learning Centre",
        "plain_language_summary": (
            "A free weekday day programme in Dundas for adults with a developmental disability — "
            "math and literacy classes, makerspaces, exercise and computers, 8 to 4 Monday to "
            "Friday. Two things to check first, in the programme's own words: the building is not "
            "wheelchair accessible, and you need to be independent when eating and generally "
            "independent in the washroom. 905-627-2678."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Dundas Learning Centre and Civitan Place",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Red Book verbatim, and the second sentence stands on its own line: \"Open to "
            "all adults with a developmental disability, who are independent when eating "
            "and generally independent in the washroom.\" / \"The building is not "
            "wheelchair accessible.\" ⚠ BOTH THE FUNCTIONAL GATES AND THE ACCESSIBILITY "
            "EXCLUSION MUST BE ON THE FACE OF THIS ROW."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Fee: None. Free.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.dundaslearningcentre.com/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/36086",
        "apply_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "THE PUBLISHED ACCESSIBILITY EXCLUSION IS THE REASON TO CARRY THIS ROW — it is the "
            "opposite pole from prog_above_and_beyond_adult_day, which publishes a hoyer lift and "
            "an adult change table. ⚠ CATCHMENT: Red Book 36086 Areas Served lists BOTH \"Dundas\" "
            "and \"Hamilton\"; the sweep recorded only Dundas. WHAT IT DOES, Red Book verbatim: "
            "\"educational classes including math and literacy\", makerspaces, exercise programs, "
            "computers and internet. HOURS Mon-Fri 08:00-16:00. ROUTE: \"Contact for information.\" "
            "CONTACT: 905-627-2678; the record carries TWO emails, dlearningc@gmail.com and "
            "dundascivitan@gmail.com; 15 Baldwin St, Dundas ON L9H 1A5. ⚠ THE OWN SITE IS A THIN "
            "LEG: dundaslearningcentre.com loads 200 but is a Wix site whose visible text is almost "
            "entirely navigation plus the address block — NO PROGRAMME PROSE RENDERS IN THE HTML. "
            "First-party currency is its pages-sitemap lastmod 2025-09-15; the substantive leg is "
            "Red Book 36086, Last Full Update 2026-04-21. SECOND ENTITY: the record covers two "
            "named things, the Dundas Learning Centre day programme and Civitan Place, but only one "
            "programme is described — not split into two rows on this evidence."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_kemp_adult_day_wellness",
        "name": "Adult Day Wellness Program (Kemp Care Network)",
        "short_name": "Kemp Adult Day Wellness",
        "plain_language_summary": (
            "A free Wednesday day programme, 10 to 2, at Dr. Bob Kemp Hospice for adults "
            "living with a progressive life-limiting illness — art therapy, pet therapy, "
            "lunch and mindfulness with palliative care staff. Two hard limits: you must "
            "be able to feed yourself, manage toileting and personal care and manage your "
            "own medications; and you arrange your own transport. 905-387-2448 ext. 2209."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Kemp Care Network (Dr. Bob Kemp Hospice)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|any",
        "diagnosis_gate_notes": (
            "\"adults living with a progressive life-limiting illness\". ⚠ THE REAL GATE "
            "IS FUNCTIONAL, NOT DIAGNOSTIC, and the directory omits it: \"prospective "
            "clients must be able to: Feed themselves independently / Manage toileting "
            "and personal care / Manage own medications / Participate safely in a group "
            "setting\". A PERSON WHO NEEDS HELP FEEDING, TOILETING OR WITH MEDICATIONS IS "
            "NOT ELIGIBLE."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim: \"Thanks to the generosity of our community supporters and donors, this "
            "program is offered at no cost to eligible clients.\""),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://kempcarenetwork.org/program/adult-day-wellness/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://kempcarenetwork.org/program/adult-day-wellness/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "POPULATION RULING, STATED SO IT CAN BE OVERRULED: \"progressive life-limiting "
            "illness\" is a condition gate, not a disability label — but for an Ontario care "
            "receiver under 65 the conditions that meet it (ALS, advanced MS, Huntington's, "
            "metastatic cancer, advanced organ failure) are disabling conditions and the person's "
            "caregiver is exactly our user. What narrows the row is the functional gate above, not "
            "the diagnosis. WHEN: \"Every Wednesday... The program runs from 10:00am - 2:00pm\" "
            "(Red Book's hours table agrees: Wednesday 10:00-14:00, all other days closed). DAY "
            "SHAPE: 10-11 group check-in; 11-12 art therapy or pet therapy with the SPCA; 12 lunch; "
            "1-2 mindfulness meditation. Staffed by palliative care specialists and trained hospice "
            "volunteers. ⚠ TRANSPORT IS THE FAMILY'S PROBLEM, first-party verbatim: \"clients must "
            "have their own way of transportation to the program (i.e. DARTS, taxi, family members, "
            "drive themselves, etc.).\" THAT CHAINS DIRECTLY TO prog_hamilton_ats_darts — a family "
            "needs DARTS eligibility FIRST, and DARTS registration is not same-week — and to "
            "prog_von_hamilton_transportation. ROUTE: \"Contact for information or fill out and "
            "submit the hospice referral form\" (Red Book) / \"Fill the Interest Form\" (own site) "
            "/ or call the coordinator. CONTACT: 905-387-2448, admin@kempcarenetwork.org; "
            "programme-specific and first-party, Kayla Dennahower (R/TRO), Program Coordinator, "
            "volunteerprogram@kempcarenetwork.org or 905-387-2448 ext. 2209; 277 Stone Church Rd E, "
            "Hamilton. Charitable Registration #134922392RR0001. ⚠ FOUR CAVEATS THAT MUST NOT BE "
            "SMOOTHED OVER: the four-part functional gate; ONE DAY A WEEK ONLY; transport not "
            "provided; and it is a hospice programme — a family will read the framing, and the row "
            "should not disguise that. Currency: live programme schedule and a current 50/50 raffle "
            "promotion on the page; Red Book 10531 updated 2026-01-27."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_lawson_dare",
        "name": "D.A.R.E. and Let's Learn (Salvation Army Lawson Ministries Hamilton)",
        "short_name": "Lawson D.A.R.E.",
        "plain_language_summary": (
            "Free literacy and life-skills teaching for adults with developmental disabilities at "
            "Lawson Ministries on Main Street East — one-to-one lessons plus group computer classes "
            "in the Juchniewicz DARE Learning Centre, and a partnership with Mohawk College called "
            "Let's Learn on healthy living, relationships and recreation therapy. Ask for Ruby "
            "Gill, the D.A.R.E. case manager, on 905-527-6212 extension 226."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "The Salvation Army Lawson Ministries Hamilton",
        "program_type": "education", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Red Book: \"Open to adults with a developmental disability.\" Own page: "
            "\"providing and enhancing literacy skills for adults with developmental "
            "disabilities, including the development of necessary skills to eventually "
            "attain employment and independence in the community.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Red Book FEES_FEE: None. Free.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://lawsonministries.org/d-a-r-e-and-learning-for-life/",
        "amount_url": "",
        "eligibility_url": "https://lawsonministries.org/d-a-r-e-and-learning-for-life/",
        "apply_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⚠ STORE THE CANONICAL URL, NOT THE REDIRECT: the sweep's "
            "/our-services/d-a-r-e-and-learning-for-life/ 301s to "
            "/d-a-r-e-and-learning-for-life/. ⚠ THE SECOND PROGRAMME IS CALLED \"LET'S LEARN\", NOT "
            "\"LEARNING FOR LIFE\" — the page's own heading is \"D.A.R.E AND LET'S LEARN\" while "
            "the URL slug and the site footer still say \"Learning for Life\". Two names on one "
            "site; carry both. What Let's Learn actually is, verbatim: \"In partnership with Mohawk "
            "College we are pleased to announce the Lets Learn! program. We have partnered with the "
            "Mohawk's Health and Wellness program to offer students a unique opportunity to pair up "
            "and learn about healthy living, healthy relationships, and many other topics, as well "
            "as involvement with the Recreation Therapy program to explore exercise and other "
            "elements of a healthy lifestyle.\" THERE IS A NAMED VENUE AND IT IS NOT ONLY 1:1, "
            "verbatim: \"The Juchniewicz DARE Learning Centre is equipped with a library and "
            "computer lab where group classes are taught for those looking to develop their "
            "computer skills.\" CONTACT — A NAMED HUMAN THE REGISTER DID NOT HAVE: Ruby Gill, "
            "D.A.R.E. program Case Manager, 905-527-6212 x226, rupinder.gill@salvationarmy.ca. "
            "Organisation: 533 Main St E, Hamilton ON L8M 1H9, (905) 527-6212, "
            "HamiltonLM.Hello@salvationarmy.ca. CURRENCY IS THE WEAK LEG — medium: Red Book 12666 "
            "Last Full Update 2026-02-02; the own site's only dated item is a \"Ministry Compliance "
            "2024\" entry. ** THE BIGGEST FINDING IN THIS ITEM IS NOT THIS ITEM: Lawson's own "
            "navigation lists a full service menu the sweep walked none of — Camp Smores N' Snores, "
            "Commuting Confidently, CPS Adult Day Services, Fee For Service, the Paparella "
            "Innovative Art Program, Residential Supports, S.A.F.E. Hub, SIL – Supported "
            "Independent Living and Spiritual Care. That is at least four more candidate rows at an "
            "organisation Layer 1 already carries, and it is convergence evidence that the Hamilton "
            "sweep had not finished."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_graceful_abilities_day",
        "name": "Graceful Abilities Day Program (Grace Anglican Church, Waterdown)",
        "short_name": "Graceful Abilities",
        "plain_language_summary": (
            "A two-day-a-week day programme for adults with developmental disabilities in "
            "Waterdown — Wednesdays and Fridays 9:30 to 4:30, $715 a month, including "
            "crafts, weekly outings, transport for outings and a daily snack. It exists "
            "because Waterdown families were being sent downtown, and it takes people who "
            "need more support than many day programmes will. (905) 689-6715 x83."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Grace Anglican Church, Waterdown (Diocese of Niagara)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Own page: \"Graceful Abilities Day Program exists to support adults with "
            "developmental disabilities in leading active and fulfilling lives.\" ⚠ ONE "
            "WIDENING TO RESIST: the independent article says \"adults with "
            "disabilities\"; ship the own page's DEVELOPMENTAL gate."),
        "typical_annual_value_low": "8580", "typical_annual_value_high": "8580",
        "typical_annual_value_notes": (
            "\"The fee for Graceful Abilities Day Program is $715 per month for 2 days "
            "each week payable on the first day of the month.\" The annual figures are "
            "$715 x 12 as an order of magnitude only — the programme takes week-long "
            "breaks at the end of each term, so confirm the billed months. The fee "
            "includes crafts and materials, weekly afternoon outings, a monthly full-day "
            "outing, transport for outings and a daily snack."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.graceanglicanwaterdown.org/graceful-abilities-day-program",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://www.graceanglicanwaterdown.org/graceful-abilities-day-program",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "SCHEDULE, verbatim: \"runs two days a week, Wednesdays and Fridays, from 9:30am until "
            "4:30pm\" and \"divides the year into 3 terms. Term 1 is January to April. Term 2 is "
            "May to August. Term 3 is September to December. The program takes week long breaks at "
            "the end of each term (last weeks of April, August, and December), and will have a week "
            "long break during the first week of January.\" ROUTE: download the application from "
            "the page, email the completed form to Tracey Adomeit, "
            "dayprogram@graceanglicanwaterdown.org; questions to the same address or (905) 689-6715 "
            "x83. Grace Anglican Church, 157 Mill Street North (parking at 182 Main Street North), "
            "P.O. Box 727, Waterdown ON L0R 2H0. Waterdown is in the former Flamborough, "
            "amalgamated into the City of Hamilton in 2001 — in area. ** TWO FACTS ONLY THE SECOND "
            "SOURCE HAS, AND BOTH ARE ROUTING GOLD. Why it exists, verbatim: \"there was not a "
            "suitable day program in the Waterdown area, and that programming in other areas of "
            "Hamilton were difficult to access due to distance, transportation issues, and the "
            "level of support that some participants required.\" And: \"Graceful Abilities is able "
            "to provide higher levels of support than many day programs.\" For a Waterdown or "
            "Flamborough family that has been told to go downtown, that is the whole answer. "
            "Launched January 2023; start-up funders named (Diocese of Niagara Walking on Water "
            "Fund, Hamilton Community Foundation's Edith H. Turner Fund, Unity for Autism); the "
            "page also states it is \"funded in part by the City of Hamilton Enrichment Fund\". "
            "CURRENCY IS INDEPENDENT AND DATED: niagaraanglican.news/"
            "building-belonging-through-graceful-abilities-day-program/, 200 LOADED-OK, dated 4 "
            "June 2026. ⚠ DO NOT CITE the Grace page's \"© 2024 by The Focused View\" footer as a "
            "content date — it is the web designer's credit. SCOPE RULING: church-run, but "
            "family-facing with published eligibility, hours, a fee and an application form — a "
            "service, not an institutional fundraiser, so the service-clubs exclusion does not "
            "bite."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════ SUPPORTIVE HOUSING, EMPLOYMENT ═══════════
NEW_PROGRAMS += [
    {
        "program_id": "prog_good_shepherd_nonprofit_homes",
        "name": "Good Shepherd Non-Profit Homes (Hamilton) — supportive rental housing",
        "short_name": "Good Shepherd Non-Profit Homes",
        "plain_language_summary": (
            "Supportive rental housing in Hamilton, applied for on Good Shepherd's own form — not "
            "through the City's Access to Housing list. Some Good Shepherd buildings are on the "
            "City list and some are not, so you need both applications. The one thing families get "
            "wrong: if you need a subsidy you must tick the subsidy box on the form, because a "
            "separate subsidy list is kept. Ages 16 and over. 905-525-5188."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Good Shepherd Non-Profit Homes Inc. (Good Shepherd Centres)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household income",
        "eligible_diagnosis_categories": "physical_disability|mental_health|any",
        "diagnosis_gate_notes": (
            "⚠ TWO SOURCES, ONLY ONE HAS A GATE IN IT. The own page DESCRIBES — \"Tenants "
            "are typically those with mental or physical disabilities and victims of "
            "domestic violence\" — and \"typically\" is not a criterion. The directory "
            "carries the gate: \"Open to all low income applicants, as well as those who "
            "have been homeless, who are living with a mental illness and/or physical "
            "disabilities, street youth, victims of domestic violence, the frail elderly, "
            "and individuals living with HIV/AIDS.\" Ages 16+."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Good Shepherd Square is \"20% below the average market rental costs... as "
            "determined by CMHC\" — NOT rent-geared-to-income. The three Good Shepherd "
            "Homes sites inside the City's Access to Housing registry ARE RGI. ** THE "
            "HIDDEN SECOND LIST: \"THERE MAY BE LIMITED SUBSIDIES AVAILABLE. If you "
            "require a subsidy, please ensure you have checked off the subsidy box on "
            "this application, as a separate subsidy list is maintained.\" Miss that box "
            "and you are on the wrong list."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://goodshepherdcentres.ca/services/good-shepherd-non-profit-homes-hamilton/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/5146",
        "apply_url": "https://goodshepherdcentres.ca/services/good-shepherd-non-profit-homes-hamilton/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ THE SWEEP'S HEADLINE NEEDS ONE QUALIFICATION. \"A separate application from the "
            "City's Access to Housing registry — a door a family will miss if they only join the "
            "municipal waitlist\" is TRUE for the buildings on the application form and FALSE as a "
            "blanket claim: three Good Shepherd Homes sites are inside Access to Housing. Write it "
            "as \"some Good Shepherd housing is on the City list and some is not — you need "
            "both.\" ⚠ THE FORM'S BUILDING LIST IS FIVE ADDRESSES AND THEY DO NOT RECONCILE WITH "
            "THE NINE NAMES ON THE WEB PAGE. The form, verbatim: \"15 Ray St N — Family Building, "
            "Smoke Free · 10 Pearl St N — Seniors Building (55+), Smoke Free · 100 Locke St S — "
            "Smoke Free · 194 Gage Ave S — Seniors Building (65+), Smoke Free · 1320/1322 King St E "
            "— Smoke Free, Market Rent Only\". The web page's nine names (Brennan House, Emmaus "
            "Place, Taylor Apartments, Aberdeen Avenue, Mathias Place, Emmanuel House, John Street "
            "North, Simcoe Street, Good Shepherd Square) MUST NOT be presented as \"buildings you "
            "can apply to on this form\". ROUTE, in order: download the form → complete ALL "
            "sections in blue or black ink → TICK THE SUBSIDY BOX IF YOU NEED A SUBSIDY → fax "
            "905.525.2366 or mail to Good Shepherd Non-Profit Homes, 15 Ray Street, Box A1, "
            "Hamilton ON L8R 2X5. SEPARATELY, tick the three Good Shepherd Homes entries on the "
            "City's Access to Housing Building Selection Form. ⚠ TWO SOURCES NAME TWO DIFFERENT "
            "DIRECTORS: the own page (fresher, © 2026) says \"Director of Tenant and Housing "
            "Services: Jillian Bennett\"; Red Book 5146 (2025-09-15) says Heidi Billyard. CARRY "
            "JILLIAN BENNETT. CONTACT: 15 Ray Street North, Hamilton ON L8R 2X5, 905-525-5188, fax "
            "905.525.2366, info@gsch.ca. Crisis lines appear on every Good Shepherd page and are "
            "DIFFERENT SERVICES: Mental Health Crisis 905-529-7878 (the Barrett Centre line) and "
            "Women's Services Crisis 905-523-6277. CURRENCY: the application PDF is stamped \"July "
            "2025\" on all four pages — a first-party dated artifact, much better than its 2020/07 "
            "upload path suggests. INTERACTION: this second door matters precisely because "
            "Hamilton's social-housing waitlist has NO disability priority category — see "
            "prog_hamilton_access_to_housing."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_career_foundation_empowering",
        "name": "Empowering Abilities Program (The Career Foundation, Hamilton)",
        "short_name": "Empowering Abilities",
        "plain_language_summary": (
            "A free ten-week employment programme for people with disabilities at 110 James Street "
            "South — job coaching, work placements with wage subsidies, and certifications like "
            "SmartServe, Safe Food Handling, WHMIS and First Aid/CPR. The reason to lead with it: "
            "the disability is SELF-DISCLOSED. No medical documentation, no ODSP status, no "
            "Disability Tax Credit certificate. (905) 667-0321."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "The Career Foundation",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Own site: \"Eligible participants must have a self-disclosed disability and "
            "be willing to participate in different program elements for up to 10 "
            "weeks.\" ⚠ THE TWO LEGS DISAGREE ON HOW MANY GATES THERE ARE — the Red Book "
            "adds \"legally entitled to work in Canada\" and \"little to no recent "
            "employment history\". Carry all four, attribute the extra two, and A FAMILY "
            "WITH A RECENT WORK HISTORY SHOULD ASK RATHER THAN SELF-REJECT."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Fee: None. What you get, verbatim: \"job coaching / work placements / "
            "industry-specific certifications / first aid/CPR and WHMIS training / wage "
            "subsidies for job placements\". Certifications named: Customer Service, "
            "Retail Sales & Loss Prevention, SmartServe, Safe Food Handling, WHMIS, First "
            "Aid/CPR."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://careerfoundation.com/programs/eap/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://careerfoundation.com/programs/eap/",
        "contact_url": "https://careerfoundation.com/contact-us/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "** THE FACT WORTH LEADING WITH IS \"SELF-DISCLOSED\" — no medical documentation, no "
            "ODSP status, no DTC certificate. That is rare in this landscape and it is what makes "
            "the row useful to a family still waiting on an assessment. FUNDER, Red Book verbatim: "
            "\"This program is funded by the Government of Canada through the Opportunities Fund.\" "
            "ROUTE: complete the registration form online / a \"Submit Now\" application-of-interest "
            "button on the own site. CONTACT, both first-party and both real: office line (905) "
            "667-0321 (carry as primary), eap@careerfoundation.org, 110 James Street South, "
            "Hamilton ON L8P 2Z2, Mon-Fri 08:30-16:30; and staff-direct Elaine Logie, Project "
            "Coordinator, 437-703-7646 ext. 730, elogie@careerfoundation.org. Catchment confirmed "
            "first-party on the org's own contact page: \"Empowering Abilities - Hamilton / James "
            "Street South & Hunter Street West / 110 James Street South / Hamilton, ON L8P 2Z2\". "
            "⚠ DOMAIN SPLIT, BOTH LIVE AND NEITHER IS AN ERROR: the website is careerfoundation.com, "
            "the email domain is careerfoundation.org. ⚠ CURRENCY IS WEAK ON THE FIRST-PARTY LEG: "
            "\"Copyright © 2025 The Career Foundation\" — a stale copyright in August 2026 — and no "
            "date-modified; the page is otherwise fully live with a working application button, "
            "current staff names and current funder logos. The dated leg is Red Book 27496, Last "
            "Full Update 2026-04-27."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_goodwill_pathways",
        "name": "Pathways to Employment (Goodwill Industries, Ontario Great Lakes — Hamilton)",
        "short_name": "Goodwill Pathways",
        "plain_language_summary": (
            "A PAID employment programme for people aged 15 to 30 with disabilities or "
            "health conditions, from Goodwill's Hamilton Downtown Career Centre at 225 "
            "King William Street. Seven weeks of paid training at minimum wage for 150 "
            "hours, then a twelve-week job with coaching alongside it. 905-526-8482 ext. "
            "2307; walk-ins Tuesdays and Thursdays 9 to 3."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Goodwill Industries, Ontario Great Lakes",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "15", "age_max": "30", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: \"people between 15 and 30 years of age with disabilities or "
            "health conditions that make it difficult for them to find work.\" THE 15-30 "
            "BAND IS HARD."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Fee: None — AND IT PAYS: \"It offers 7 weeks of paid employment skills "
            "training, where participants earn minimum wage for 150 hours of "
            "pre-employment training\", plus coaching and mentorship, then \"a 12 week "
            "employment opportunity\" with staff support through the first 12 weeks. ⚠ "
            "WAGE INCOME INTERACTS WITH ODSP EARNINGS RULES — flag it, do not compute it. "
            "Funded by the Government of Canada."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.goodwillindustries.ca/hamilton-downtown-career-centre/",
        "amount_url": "",
        "eligibility_url": "https://www.goodwillindustries.ca/hamilton-downtown-career-centre/",
        "apply_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CATCHMENT SETTLED FIRST-PARTY, and the sweep's worry was wrong twice. (1) Red Book "
            "41321's Areas Served block lists BOTH \"Halton\" and \"Hamilton\", not Halton alone. "
            "(2) Goodwill's own Hamilton page says \"visit us at 225 King William St (Suite 107) in "
            "Hamilton, Ontario\" with \"Phone: 905-526-8482 ext. 2307\" — the exact number and "
            "extension the Red Book carries — and lists Pathways to Employment by name under \"Our "
            "Goodwill Career Centre in Hamilton services all job seekers and is also funded to "
            "facilitate the following specialized employment programs\". ⚠ THERE IS NO DEDICATED "
            "PATHWAYS PAGE — the programme lives inside the Hamilton Downtown Career Centre page, "
            "so store that URL and never a guessed /pathways/. ⚠ the own page obfuscates the "
            "programme email; the Red Book gives customerservice@goodwillindustries.ca. ROUTE: "
            "\"Contact for information\" — no online form. HOURS: in-office and virtual Mon-Fri "
            "08:30-17:00; walk-ins \"EVERY TUESDAY & THURSDAY 9:00 am – 3:00 pm\". CURRENCY IS "
            "FIRST-PARTY AND STRONG: a dated upcoming workshop on the page (\"August 24, 2026 @ "
            "09:30 am... Networking Session with Employment Development Specialists, Hamilton, "
            "ON\") and a \"Read Our 2026 Annual Report!\" banner; Red Book updated 2026-07-16. "
            "⚠ THREE MORE DISABILITY-RELEVANT GOODWILL HAMILTON PROGRAMMES SIT ON THE SAME PAGE AND "
            "ARE IN NO LAYER 1 ROW — recorded as leads, not modelled: ODSP CASEWORKER SUPPORT "
            "(\"If you are between the ages of 16-65, have a disability (or self-identified barrier "
            "to employment), and are having trouble finding or keeping a job, we can provide free "
            "services...\" — an explicit 16-65 gate, exactly our population band); T.E.A.M. "
            "(Transitional Employment and Mentoring), \"An 8-week program designed to assist people "
            "with disabilities obtain and identify skills\"; and Better Jobs Ontario, generic but "
            "with \"Additional funding may be available for childcare, disability-related supports, "
            "living away from home...\" INTERACTION: same address as HIRO (loc_hiro), 225 King "
            "William St — two disability services at one downtown door."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════ THE MENTAL-HEALTH LAYER ═══════════
NEW_PROGRAMS += [
    {
        "program_id": "prog_osp_west_hamilton",
        "name": "Ontario Structured Psychotherapy — West Region (Hamilton)",
        "short_name": "OSP West",
        "plain_language_summary": (
            "Free publicly funded cognitive behavioural therapy for adults 18+ living in "
            "Ontario with anxiety, depression, panic, trauma, phobias or obsessive "
            "thoughts — and you can refer yourself, on 1-833-944-9966. Read the "
            "exclusions before planning around it; one catches our families in "
            "particular, because moderate or severe cognitive impairment is a hard "
            "exclusion. There is no walk-in service."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "St. Joseph's Healthcare Hamilton and St. Joseph's Health Care London, with community partners",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "INCLUSION: 18 or older, living in Ontario, needing help with anxiety, stress "
            "or worry, feeling down or hopeless, panic attacks, traumatic memories and "
            "flashbacks, social anxiety, phobias, or obsessive thoughts. ⚠⚠ THE EXCLUSION "
            "LIST IS DECISION-CHANGING AND MUST TRAVEL WITH THE ROW — \"OSP will not meet "
            "your needs if:\" you are in crisis, currently self-harming, have an "
            "addiction, have had mania or psychosis in the last 12 months, have an "
            "untreated eating or personality disorder, are actively suicidal or attempted "
            "suicide in the past six months, or \"YOU HAVE MODERATE OR SEVERE COGNITIVE "
            "IMPAIRMENT.\" That last one lands on our population: someone with an "
            "intellectual disability and co-occurring anxiety would be turned away at "
            "screening. HONEST SCOPE: adults 18+ with anxiety or depression AND WITHOUT "
            "moderate or severe cognitive impairment."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free. Verbatim: \"provides access to free, evidence-based psychotherapy and related "
            "approaches for individuals 18+ with depression, anxiety and anxiety-related "
            "concerns\". Free publicly funded psychotherapy WITH REAL SELF-REFERRAL is rare and "
            "high-value."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.ospwest.ca/locations",
        "amount_url": "",
        "eligibility_url": "https://www.ospwest.ca/refer-yourself-now",
        "apply_url": "https://www.ospwest.ca/refer-yourself-now",
        "contact_url": "https://www.stjoes.ca/hospital-services/mental-health-addiction-services/ontario-structured-psychotherapy-program",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "GENUINE SELF-REFERRAL, verbatim: \"OSP West accepts referrals from health care "
            "providers and self-referrals from potential clients.\" Providers may also use the "
            "Ocean eReferral Network. A screening call follows submission. ⚠ NO WALK-IN SERVICE, "
            "verbatim and still published: \"OSP West does not offer walk-in service.\" Clients go "
            "through central intake, NOT the local sites — this is the routing fact that would "
            "otherwise waste a family's trip. THE THREE HAMILTON DELIVERY SITES, all published as "
            "accessible: CMHA Hamilton, 131 John Street South (\"This location is fully "
            "accessible\") — the same address as loc_cmha_hamilton and loc_intac_hamilton; Hamilton "
            "Family Health Team Queensdale hub, 688 Queensdale Avenue East, Suite 3 (\"Accessible "
            "parking and a small elevator are available on site\"); and the OSP West Hamilton "
            "office, 1 King Street West, Unit 400 (\"This location is fully accessible\"). ⚠ A "
            "SMALL PRACTICAL CAVEAT THE PROGRAMME PUBLISHES ITSELF, verbatim: \"If you are using "
            "GPS to guide you to this location, ensure that your directions are going to lead you "
            "to King Street in downtown Hamilton and not to King Street in Stoney Creek.\" REGIONAL "
            "STRUCTURE, verbatim: \"In Ontario's West Region, OSP is managed through a partnership "
            "between St. Joseph's Health Care London and St. Joseph's Healthcare Hamilton, along "
            "with a number of community organizations who provide local therapy to clients.\" "
            "CONTACT: 1-833-944-9966, OSPWest@stjoes.ca. Currency: live hospital and programme "
            "pages; no date-modified is published."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_coast_hamilton",
        "name": "COAST — Crisis Outreach and Support Team (Hamilton)",
        "short_name": "COAST Hamilton",
        "plain_language_summary": (
            "Hamilton's 24-hour mental health crisis line and mobile team, run jointly by St. "
            "Joseph's Healthcare and Hamilton Police. It serves all ages, children included. Call "
            "905-972-8338 any time. The team will come to a home, workplace, school, coffee shop or "
            "any other safe place, in an unmarked car. In their own words: \"COAST is not a "
            "rapid-response unit. If your situation is a life threatening emergency, please call "
            "911.\""),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "St. Joseph's Healthcare Hamilton with Hamilton Police Service",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Verbatim, and explicitly all ages: \"COAST serves all ages from seniors, adults, "
            "youth, and children who are in crisis and have a mental health and addiction "
            "concern.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.stjoes.ca/health-services/mental-health-addiction-services/mental-health-services/coast",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://www.stjoes.ca/health-services/mental-health-addiction-services/mental-health-services/coast",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠⚠ THE CAVEAT MUST TRAVEL WITH THIS ROW EVERY TIME IT IS SURFACED, verbatim: \"COAST "
            "is not a rapid-response unit. If your situation is a life threatening emergency, "
            "please call 911.\" WHAT IT IS, verbatim: \"COAST is a unique partnership between mental "
            "health professionals from St. Joseph's Healthcare Hamilton and specially trained "
            "police officers from Hamilton Police Service.\" 24-hour / 7 days a week crisis line "
            "905-972-8338. Clinical Manager Jenn Sansalone. TWO MOBILE RESPONSE MODELS, verbatim: "
            "\"Mobile visits will occur with the officer and mental health worker in an unmarked "
            "vehicle or two COAST staff in a co-response model.\" Team: nurses, social workers, "
            "occupational therapists, crisis triage workers and PLAINCLOTHES police officers. WHERE "
            "THEY WILL COME, verbatim: \"The team will response to a residence, workplace, school, "
            "a coffee shop, or any other safe location\" (their \"will response\"). A CHILD AND "
            "YOUTH RESOURCE THE SWEEP MISSED, verbatim: \"A Nurse Practitioner provides support to "
            "children and youth, and their families/caregivers.\" THREE STAGES: intake and triage → "
            "outreach → FOLLOW-UP, including \"Ongoing bridging support by telephone may also be "
            "provided to individuals, families, and caregivers as needed\" — caregiver-facing, "
            "which is our user. COAST ALERT, a non-urgent route the sweep did not have, verbatim: "
            "\"If you would like the COAST team to provide additional non urgent crisis support, "
            "click here to submit an alert. Once submitted, please follow up with a phone call so "
            "the team may gather additional information.\" IT ROUTES ONWARD, verbatim: \"Making "
            "connections to other supports (i.e. outpatient programs, Barrett Centre)\" — "
            "prog_barrett_centre_crisis. ⚠ DISTINCT AND SEPARATE, DO NOT MERGE: the Mobile Crisis "
            "Rapid Response Team (MCRRT) is \"First Responders consisting of mental health "
            "professionals and dedicated uniformed police officers in a marked police cruiser, "
            "responding to 911 calls for persons in crisis\". Same clinical manager, different "
            "service, different door, and it is not in Layer 1. ⚠ URL: the sweep's "
            "/hospital-services/... path is a SITE RE-PATH, not a dead programme — /health-services/ "
            "is live and is what is stored."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_homes_for_special_care_scis",
        "name": "Homes for Special Care — Hamilton, via St. Joseph's Schizophrenia and Community Integration Service",
        "short_name": "Homes for Special Care (Hamilton)",
        "plain_language_summary": (
            "Residential placement for adults with a serious mental illness in Hamilton and "
            "Vineland, coordinated by St. Joseph's Healthcare's Schizophrenia and Community "
            "Integration Service at 100 West 5th Street, alongside two Skills Centres where "
            "residents build life and social skills. A referral is required — you cannot refer "
            "yourself. 905-522-1155 extension 36328."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "St. Joseph's Healthcare Hamilton — Schizophrenia and Community Integration Service (SCIS)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Verbatim: \"Eligibility - Population(s) Served: Adults with a serious mental "
            "illness.\" Areas Served: \"Vineland and Hamilton\"."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Cost is not stated on either source.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.stjoes.ca/health-services/mental-health-addiction-services/mental-health-services/schizophrenia-community-integration-service-scis-",
        "amount_url": "",
        "eligibility_url": "https://www.hnhbhealthline.ca/displayService.aspx?id=179561",
        "apply_url": "",
        "contact_url": "https://www.hnhbhealthline.ca/displayService.aspx?id=179561",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ THREE THINGS THIS ROW HANDLES DELIBERATELY. (1) DO NOT STORE "
            "hnhb.rehabcareontario.ca AS A SOURCE URL. That host serves the same record but banners "
            "the page, in August 2026, with \"This website is in beta testing, please return in "
            "March 2016.\" It is a decade-stale skin over live thehealthline.ca data; the record "
            "underneath is current but any future re-verifier who loads it will reasonably conclude "
            "the source is dead. The stored URL is hnhbhealthline.ca/displayService.aspx?id=179561 "
            "— same record, same data, maintained chrome, 200 on 2026-08-20. (2) THE TWO SOURCES "
            "CONTRADICT EACH OTHER ON WHO OWNS THE HOMES, AND THE ROW RESOLVES NEITHER. Directory: "
            "\"Residential care program for adults with a serious mental illness * owns and "
            "operates nine residential homes in urban and rural areas * operates day programs in "
            "two Skills Centres in Hamilton and Vineland where participants develop life and social "
            "skills\". St. Joe's own page: \"Homes for Special Care (HSC) program works with "
            "independently owned group homes to provide quality living experiences and operate two "
            "Skills Centres (Hamilton & Vineland)\". \"Owns and operates\" versus \"works with "
            "independently owned\" is a material difference to a family deciding whether St. Joe's "
            "is the landlord. The own-site wording is preferred per the own-site rule, and the "
            "discrepancy is carried as a caveat. (3) THE DIRECTORY'S DATE \"8/3/2026\" IS M/D ON "
            "THAT SKIN — read as 2026-08-03; the ambiguity is noted rather than asserted silently. "
            "ROUTE: \"Call * referral required\" — NOT self-referable. CONTACT: 100 West 5th St, "
            "Level 2, Block D, Hamilton ON L8N 3K7 · 905-522-1155 ext 36328 · fax 905-381-5600 · "
            "Manager Mark Fellin, 905-522-1155 ext 36624 · wheelchair accessible · at West 5th St "
            "and Fennell Ave W. WHY THE ROW MATTERS: residential capacity for adults with serious "
            "mental illness was a real gap in Hamilton's coverage, and this answers who "
            "administers Homes for Special Care locally — not centrally, but SCIS at St. Joe's. "
            "⚠ SCIS'S OWN PAGE ENUMERATES A WHOLE UNCARRIED SERVICE CLUSTER, flagged and not "
            "modelled: Hamilton ACTT1 and Hamilton ACTT2 (both \"serving City of Hamilton\"), Brant "
            "ACTT, Haldimand-Norfolk ACTT, the Family Education Program for Schizophrenia with its "
            "own referral form, the Community Treatment Order Program, the Schizophrenia Outpatient "
            "Clinic, TOPSS, three 24-bed inpatient units, the Patient and Family Collaborative "
            "Support Service, Centralized Rehabilitation and Therapeutic Recreation. ASSERTIVE "
            "COMMUNITY TREATMENT FOR HAMILTON IS A GENUINE HOLE IN LAYER 1."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

NEW_PROGRAMS += [
    {
        "program_id": "prog_cmha_community_enrichment",
        "name": "Community Enrichment Services (CMHA Hamilton)",
        "short_name": "CMHA Community Enrichment",
        "plain_language_summary": (
            "Free long-term intensive case management and counselling for Hamilton residents 16 and "
            "over with a serious mental illness, including where a substance use or gambling "
            "disorder sits alongside it. You need a diagnosis from your family doctor or "
            "psychiatrist. Referrals go through IntAc on 905-528-0683 — anyone can refer, including "
            "the person themselves or a family member — and taking part is voluntary."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Canadian Mental Health Association, Hamilton Branch",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Verbatim: \"Individuals 16 years of age and older, with a diagnosis of a "
            "serious mental illness/concurrent disorder from their family physician or "
            "psychiatrist, who live in the City of Hamilton.\" THE DIAGNOSIS MUST COME "
            "FROM A PHYSICIAN OR PSYCHIATRIST — a real gate, not a formality."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Fee: None.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://cmhahamilton.ca/programs-services/community-enrichment-services/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/28051",
        "apply_url": "https://cmhahamilton.ca/intac/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CMHA Hamilton's flagship. Service, verbatim: \"A community-based program offering "
            "counselling and case management services to individuals with serious mental illness... "
            "Provides long-term intensive case management to individuals diagnosed with a combined "
            "or co-occurring substance use disorder and/or gambling disorder and serious mental "
            "illness.\" Goals include \"Reduce the likelihood of re-hospitalization\". ROUTE, "
            "verbatim: \"All referrals are processed through IntAc, call 905-528-0683... Referrals "
            "accepted from medical professionals, social service agencies, family members, or from "
            "the individual. Participation is voluntary.\" — see loc_intac_hamilton, which decides "
            "WHICH of three agencies you are placed with. CURRENCY: Red Book 28051 Last Full Update "
            "2026-06-09; CMHA's own programme page live. 131 John Street South, Hamilton ON L8N "
            "2C3, 905-521-0090, info@cmhahamilton.ca."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_cmha_baldwin_housing",
        "name": "Baldwin Housing and Community Support Program (CMHA Hamilton)",
        "short_name": "CMHA Baldwin Housing",
        "plain_language_summary": (
            "Free supportive housing in Hamilton for people 16 and over with a serious "
            "mental illness who do not need 24-hour support. Three conditions decide "
            "whether you can apply, and a family that does not know them applies and is "
            "refused: no round-the-clock support needs, an existing clinical support "
            "system, and any history of drug or alcohol abuse must be in treatment. "
            "905-521-0090."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Canadian Mental Health Association, Hamilton Branch",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Verbatim, and all three gates are in one sentence: \"Open to Hamilton "
            "residents age 16 and older with serious mental illness who don't require "
            "24-hour support. All residents must have a clinical support system such as a "
            "doctor, psychiatrist, or social worker, and those with a history of "
            "drug/alcohol abuse must be involved in a recognized treatment program.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Fee: None.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://redbook.hpl.ca/node/39031",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/39031",
        "apply_url": "https://cmhahamilton.ca/",
        "contact_url": "https://cmhahamilton.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "THREE HARD GATES ARE THE WHOLE VALUE OF THIS ROW — see diagnosis_gate_notes. A family "
            "told only \"CMHA has housing\" will apply and be refused. Currency: Red Book 39031 "
            "Last Full Update 2025-09-04 — the older of CMHA's six records; the organisation-level "
            "currency (own site © 2026, four sibling records updated June/July 2026) carries it. "
            "Contact via loc_cmha_hamilton: 131 John Street South, 905-521-0090, "
            "info@cmhahamilton.ca. Compare with prog_hamilton_access_to_housing and "
            "loc_indwell_hamilton — three different supportive-housing doors in one city, with "
            "three different application mechanisms."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_cmha_mh_justice_housing",
        "name": "Mental Health and Justice Housing Support Services (CMHA Hamilton)",
        "short_name": "CMHA MH & Justice Housing",
        "plain_language_summary": (
            "Free housing support for Hamilton residents 16 and over with a serious mental illness "
            "who are currently involved with the criminal justice system and assessed as low risk. "
            "It is a narrow door and a family would never infer it exists. CMHA Hamilton, "
            "905-521-0090."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Canadian Mental Health Association, Hamilton Branch",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Verbatim: \"Hamilton residents 16 years of age or older with a serious mental illness, "
            "who are currently involved with the criminal justice system and deemed low risk.\" "
            "BOTH the justice-involvement AND the low-risk assessment are gates."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Fee: None.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://redbook.hpl.ca/node/28131",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/28131",
        "apply_url": "https://cmhahamilton.ca/",
        "contact_url": "https://cmhahamilton.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "A justice-involved plus low-risk gate found nowhere else in Layer 1; a family cannot "
            "infer it, which is exactly why it earns a row rather than a line inside the "
            "organisation. Pairs with prog_cmha_mh_court_support, which is the court-based side of "
            "the same population. Currency: Red Book 28131 Last Full Update 2025-09-04, carried by "
            "the organisation-level currency on loc_cmha_hamilton. 131 John Street South, "
            "905-521-0090."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_cmha_mh_court_support",
        "name": "Mental Health Court Support Services (CMHA Hamilton)",
        "short_name": "CMHA Court Support",
        "plain_language_summary": (
            "Free court-based support for people with a serious mental illness who become involved "
            "in the criminal justice system in Hamilton. It has its own phone number rather than "
            "going through the branch line: 905-645-5252 extension 3662. Eligibility varies by "
            "programme, so call and ask."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Canadian Mental Health Association, Hamilton Branch",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Verbatim: \"Program is designed for individuals with a serious mental illness who "
            "become involved in the criminal justice system. Eligibility varies by program, contact "
            "for details.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Fee: None.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://redbook.hpl.ca/node/28136",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/28136",
        "apply_url": "",
        "contact_url": "https://cmhahamilton.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "ITS OWN PHONE NUMBER IS THE ROUTING FACT: 905-645-5252 ext 3662, not the CMHA branch "
            "line — court support is delivered at the courthouse, not at 131 John Street South. "
            "The freshest of CMHA Hamilton's six Red Book records: node 28136, Last Full Update "
            "2026-07-14. Pairs with prog_cmha_mh_justice_housing (the housing side of the same "
            "population) and with loc_hamilton_legal_clinic."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_barrett_centre_crisis",
        "name": "Barrett Centre for Crisis Support Services (Good Shepherd Centres)",
        "short_name": "Barrett Centre",
        "plain_language_summary": (
            "Hamilton's free 24-hour crisis service for people 16 and over in a mental "
            "health or substance use crisis who do not need a hospital stay — a crisis "
            "line, in-person counselling, and short-stay crisis beds, 365 days a year, "
            "all genders. Crisis line 905.529.7878 or 1.844.777.3571. Check first: the "
            "directory records that overnight guests must be able to care for themselves "
            "physically or have supports in place."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Good Shepherd Centres",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Own site: \"individuals who are experiencing a mental health and/or "
            "substance use crisis and who do not require a hospital stay. We serve all "
            "genders, 16 years of age or older... available 24 hours a day, 365 days a "
            "year.\" ⚠ AN ACCESSIBILITY GATE THAT IS NOT ON THE ORGANISATION'S OWN PAGE, "
            "carried ATTRIBUTED to the directory: \"People who stay overnight at Barrett "
            "Centre must be able to physically care for themselves or have supports in "
            "place.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://goodshepherdcentres.ca/services/barrett-centre-for-crisis-support/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://goodshepherdcentres.ca/services/barrett-centre-for-crisis-support/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "SERVICES, verbatim: \"Telephone crisis assessment, intervention and support · "
            "In-person crisis counselling · Short-term crisis stabilization bed stay (including "
            "police designated Safe Beds) · Group counselling · Peer support drop-in group\". "
            "CONTACT: 24-Hour Crisis Line 905.529.7878 · toll-free 1.844.777.3571 · Administration "
            "Office 905.529.4343 · fax 905.529.3993 · 126 Emerald St S, Hamilton ON L8N 2V5. "
            "** PAIRS WITH COAST: COAST (prog_coast_hamilton) is the mobile crisis line and team, "
            "Barrett is the crisis-bed and short-stay counterpart; COAST's own page names Barrett "
            "as an onward connection and the City names both. ⚠ A SECOND GOOD SHEPHERD CRISIS LINE "
            "IS PUBLISHED SITE-WIDE AND IS A DIFFERENT SERVICE — Women's Services Crisis "
            "905-523-6277. Do not merge them. ⚠ THE PAGE NAMES A RETIRED MINISTRY: \"The Barrett "
            "Centre is funded by the Ontario Ministry of Health and Long-Term Care\" — MOHLTC was "
            "split into the Ministry of Health and the Ministry of Long-Term Care in 2019. Do not "
            "repeat the retired name. CURRENCY IS FIRST-PARTY AND 2026-DATED: the page publishes "
            "\"Referral Form 2026 (fillable)\" and \"Referral Form 2026 (PDF)\"; Red Book 4716 "
            "LAST_UPDATED 2025-09-09."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_pcmh_hamilton_peer_support",
        "name": "Hamilton Peer Support Chapter — Parents for Children's Mental Health",
        "short_name": "PCMH Hamilton chapter",
        "plain_language_summary": (
            "A free monthly virtual meeting for parents and caregivers of children and youth with "
            "mental health challenges — first Wednesday of the month, 7:00 to 8:30pm. It is for "
            "you, not for your child. Register online or email hamilton@pcmh.ca. There is no phone "
            "number published anywhere, so email is the only way in."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Parents for Children's Mental Health (PCMH)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Verbatim: \"Open to all parents and caregivers of children with mental "
            "health challenges.\" The gate is the caregiving relationship, not a "
            "diagnosis."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Fee: None.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://family.cmho.org/find-a-peer-support-chapter/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/37811",
        "apply_url": "https://family.cmho.org/find-a-peer-support-chapter/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "A CAREGIVER-FACING ROW, AND OUR USER IS THE CAREGIVER. WHEN: \"Wednesday: 19:00-20:30, "
            "1st Wednesday monthly\", virtual. ROUTE: \"Register online or contact for "
            "information.\" ⚠ NO PHONE. The chapter's only published contact is hamilton@pcmh.ca — "
            "DO NOT INVENT A NUMBER, and say plainly that a caregiver without email cannot reach "
            "this chapter. That limitation should be visible rather than papered over. Hosted on "
            "Children's Mental Health Ontario's family site, whose chapter finder lists both "
            "\"Hamilton\" and \"Hamilton (Virtual)\" and publishes the email. Currency: Red Book "
            "37811 Last Full Update 2025-09-11 plus the live CMHO chapter finder read 2026-08-20."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_rainbows_end_work",
        "name": "Rainbow's End Community Development Corporation — jobs and volunteer roles",
        "short_name": "Rainbow's End",
        "plain_language_summary": (
            "Real paid work in Hamilton, not a job-search service. Rainbow's End runs five social "
            "enterprises — Mow-Town lawn care, Colours Cafe, the Clean-up Crew, Pins 'n Needles "
            "sewing and Get R.E.A.L general labour — and gives priority to applicants with lived "
            "experience of mental illness. Apply by emailing a cover letter and resume; you can "
            "also apply to join the board. Free to apply. 905-667-1840."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Rainbow's End Community Development Corporation",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "A PRIORITY RULE, NOT AN EXCLUSION. Verbatim: \"Open to all, applicants who "
            "have lived experience of mental illness will be given priority.\" Confirmed "
            "first-party: \"Rainbow's End prioritizes applications to work from people "
            "who have lived experience of mental illness.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Fee: None to apply — and the positions are PAID WORK. ⚠ Employment income interacts "
            "with ODSP earnings rules; flag, do not compute."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://rainbowsend.ca/work-volunteer-opportunities/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/38426",
        "apply_url": "https://rainbowsend.ca/work-volunteer-opportunities/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "THIS BELONGS IN A DIFFERENT MENTAL SLOT FROM AN EMPLOYMENT AGENCY — it is real paid "
            "work with mental-illness priority, not job search. THE FIVE SOCIAL ENTERPRISES, "
            "enumerated first-party (the sweep had the count, not the list): \"Mow-Town – lawn "
            "maintenance and landscaping · Colours Cafe – cafe and food services · Clean-up Crew – "
            "janitorial services and outdoor clean-up · Pins 'n Needles – sewing · Get R.E.A.L – "
            "general labour\". ROUTE: \"To apply for a posted position send in a cover letter and "
            "resume via email.\" A SECOND ROUTE THE SWEEP MISSED: applications TO JOIN THE BOARD, "
            "also by cover letter and resume — board participation is a real inclusion pathway for "
            "someone with lived experience. Hours Mon-Fri 08:00-16:00. 905-667-1840, "
            "info@rainbowsend.ca. Catchment, verbatim: \"Provides job and volunteer opportunities "
            "for people in Hamilton who have a lived experience of mental illness.\" ⚠ NO STREET "
            "ADDRESS IS PUBLISHED in Red Book or on the page — phone before travelling. Currency is "
            "third-party: Red Book 38426 Last Full Update 2025-11-07; the own site carries live job "
            "and board application routes but no date."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════ SENSORY AND DEAF-SERVING ═══════════
NEW_PROGRAMS += [
    {
        "program_id": "prog_cnib_dbcs_intervenor_hamilton",
        "name": "Intervenor Services (CNIB Deafblind Community Services, Hamilton)",
        "short_name": "DBCS Intervenor Services",
        "plain_language_summary": (
            "Free intervenor support for Deafblind adults 18 and over, delivered from 565 "
            "Sanatorium Road in Hamilton. An intervenor is the person who makes the world reachable "
            "— relaying what is happening and helping you act on it. Call 905-688-0022 extension "
            "5333 to start an eligibility assessment. There is a separate emergency line, "
            "1-855-862-6001, and that is the number that matters in a crisis."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "CNIB Deafblind Community Services",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory",
        "diagnosis_gate_notes": (
            "Own site: \"Our intervenor services are available to Deafblind adults who "
            "are at least 18 years old\" who live in Ontario, Saskatchewan or British "
            "Columbia. THE 18 FLOOR IS HARD ON BOTH SOURCES."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Red Book Fee: None. Free.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.deafblindservices.ca/programs-and-services/intervenor-services/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://www.deafblindservices.ca/programs-and-services/intervenor-services/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "LAYER 1 CARRIED ZERO DEAFBLIND COVERAGE ANYWHERE before this row (grep of "
            "data/programs.csv and data/local_resources.csv, 2026-08-20). ⚠ TWO FACTS THE SWEEP DID "
            "NOT HAVE. (1) A SEPARATE EMERGENCY INTERVENOR LINE, 1-855-862-6001, published in the "
            "site header — this is the number a caregiver needs in a crisis, and it is not the "
            "office line. (2) A PUBLISHED SERVICE BOUNDARY: \"Clients in Northern Ontario can "
            "access services from the Canadian Hearing Services.\" Not a Hamilton constraint, but "
            "do not describe DBCS as covering all of Ontario without it. ROUTE: contact for an "
            "eligibility assessment, then \"Request Intervenor Services\" on the own site, or "
            "phone. CONTACT: 905-688-0022 ext 5333, info@deafblindservices.ca, 565 Sanatorium Rd, "
            "Hamilton ON L9C 7N4. ⚠ 565 SANATORIUM RD HOUSES THREE DIFFERENT CORPORATE ENTITIES — "
            "CNIB Deafblind Community Services, Vision Loss Rehabilitation Canada (Unit 207) and "
            "the AbleLiving Services office. DO NOT MERGE THEM. Currency: own-site footer "
            "\"Copyright 2026 CNIB Deafblind Community Services\"; Red Book 26091 Last Full Update "
            "2025-08-26."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_vlrc_hamilton",
        "name": "Vision Loss Rehabilitation Services — Hamilton (Vision Loss Rehabilitation Canada)",
        "short_name": "VLRC Hamilton",
        "plain_language_summary": (
            "Free rehabilitation from certified specialists for people living with vision loss — "
            "learning to move around safely, manage daily tasks and use low-vision aids. The "
            "Hamilton clinic is at 565 Sanatorium Road, Unit 207. It is APPOINTMENT ONLY, not a "
            "walk-in office, Monday to Friday 8:30 to 4:30. Call 1-844-887-8572; you can refer "
            "yourself."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Vision Loss Rehabilitation Canada",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory",
        "diagnosis_gate_notes": (
            "Red Book: \"Open to all visually impaired individuals. Volunteers of any age "
            "are welcomed.\" ⚠ DO NOT DERIVE A CLIENT AGE BAND FROM THAT SECOND SENTENCE "
            "— it is about VOLUNTEERS. VLRC does serve children, but that fact must come "
            "from a services page, not this field."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://visionlossrehab.ca/en/locations",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/25976",
        "apply_url": "https://visionlossrehab.ca/en/locations",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ ADDRESS CORRECTION — THE UNIT NUMBER. Every source the sweep used (and Red Book "
            "25976) says \"565 Sanatorium Rd, Hamilton, ON L9C 7N4\"; VLRC's own locations page "
            "says \"Hamilton — 565 Sanatorium Rd, Unit 207, Hamilton ON, L9C 7N4\". 565 Sanatorium "
            "Rd is a large medical building shared with at least two other CNIB-family entities. "
            "SHIP UNIT 207. ⚠ APPOINTMENT-ONLY IS CURRENT AND IS NOT A HAMILTON PECULIARITY — this "
            "settles a flag that had rested on a January 2021 news item. VLRC's own locations page, "
            "loaded 2026-08-20, publishes EVERY VLRC clinic in Canada with the same access mode; "
            "the Hamilton entry reads \"Hours: Services by Appointment, Monday to Friday, 8:30 - "
            "4:30\" and Belleville reads \"By appointment only\". Write it as a plain service fact, "
            "NOT as \"this office changed in 2021\". THE 2021 CNIB RELOCATION NEWS ITEM IS "
            "SUPERSEDED AND MISSPELLS THE STREET (\"Sanitorium\") — drop it entirely and never "
            "carry the misspelling. CONTACT: 1-844-887-8572, fax 905-527-9536 or 1-855-251-4156. "
            "ROUTE: phone, or visionlossrehab.ca/en/referrals, which accepts SELF-REFERRAL as well "
            "as health-professional referral. ⚠ visionlossrehab.ca/en/where-we-are/ontario/ is a "
            "404 — a path that does not exist; the live one is /en/locations. WORTH NOTING FOR THE "
            "WEDGE: VLRC publishes /en/disability-benefits-navigation, a benefits-navigation "
            "service directly adjacent to our own value proposition. Currency: the own locations "
            "and \"New Locations\" pages are maintained into 2026 (they announce \"Regina, SK – As "
            "of January 2, 2026\"); Red Book 25976 Last Full Update 2025-08-28. VLRC is the "
            "CNIB-family HEALTH-SERVICES body and is DISTINCT from the CNIB Foundation — see "
            "prog_cnib_card, where the two organisations own different halves of one process."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_cnib_card",
        "name": "CNIB Card",
        "short_name": "CNIB Card",
        "plain_language_summary": (
            "An identity card for people who are legally blind, widely accepted as proof "
            "for concessions. It costs $10 and needs a colour passport-style photo from "
            "the last six months. The trap is which number to call: a NEW card goes "
            "through Vision Loss Rehabilitation Canada, 1-844-887-8572, but RENEWALS and "
            "replacements go through CNIB, 1-800-563-2642. There is no online payment "
            "option."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "CNIB Foundation (issuer), with Vision Loss Rehabilitation Canada as the application channel",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "true",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory",
        "diagnosis_gate_notes": (
            "A hard clinical threshold: \"You're eligible for a CNIB card if you are "
            "legally blind, meaning: Your visual acuity is 20/200 or less in both eyes "
            "after correction, and/or [a visual field of 20 degrees or narrower].\" Low "
            "vision below that threshold does not qualify."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "The card COSTS $10. ⚠ PAYMENT METHODS DIFFER BETWEEN APPLY AND RENEW AND "
            "THERE IS NO ONLINE OPTION — new: \"payable by cheque, money order or credit "
            "card\"; renew: \"payable by credit card, visa debit, cheque, or money "
            "order\". Also required: \"A colour passport-style photo taken within the "
            "last six months.\""),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.cnib.ca/en/cnib-card?region=on_west",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://www.cnib.ca/en/cnib-card?region=on_west",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ THE MOST LIKELY USER ERROR ON THIS ROW IS CALLING THE WRONG ORGANISATION. ROUTE, in "
            "order: (1) NEW CARD → Vision Loss Rehabilitation Canada, 1-844-887-8572, or the VLRC "
            "Contact Us form; (2) RENEW, or replace a lost or damaged card → CNIB, 1-800-563-2642; "
            "(3) \"CNIB will connect with the client to arrange for the payment and photo to be "
            "received.\" Sending a renewal to VLRC or a new application to CNIB is the failure mode. "
            "The Hamilton issue point is 565 Sanatorium Rd (see prog_vlrc_hamilton). The card is "
            "national; this row is filed locally so it reaches Hamilton families with the local "
            "issue point attached. Currency: cnib.ca's card page carries 2025/2026 date literals; "
            "Red Book 26036 Last Full Update 2025-08-28."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_mohawk_deaf_empowerment",
        "name": "Deaf Empowerment Program (Mohawk College)",
        "short_name": "Mohawk Deaf Empowerment",
        "plain_language_summary": (
            "Free college-preparation upgrading taught in American Sign Language at Mohawk College's "
            "Fennell campus — a genuine post-secondary route for a Deaf adult, at no cost. Four "
            "things all have to be true: you are Deaf, deafened or hard of hearing; you can "
            "communicate in ASL; you are 19 or older; and you are a Canadian citizen, permanent "
            "resident or protected person. 905-575-2029, dep@mohawkcollege.ca."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Mohawk College",
        "program_type": "education", "acquisition_model": "entitlement",
        "age_min": "19", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory",
        "diagnosis_gate_notes": (
            "ALL FOUR PARTS BIND: \"Applicants must be: Deaf, deafened, or hard of "
            "hearing; Able to communicate using American Sign Language (ASL); 19 years of "
            "age or older; A Canadian Citizen, Permanent Resident, or Protected Person in "
            "Canada\". ⚠ THE ASL REQUIREMENT EXCLUDES A DEAF YOUNG ADULT WHO DOES NOT "
            "SIGN, and the status clause is the second most likely disqualifier."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Red Book Fee: None. Free. Languages of delivery: ASL and English.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.mohawkcollege.ca/community-partnerships-learning/upgrading/deaf-empowerment-program",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://www.mohawkcollege.ca/community-partnerships-learning/upgrading/deaf-empowerment-program",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "A genuine post-secondary transition route for a Deaf young adult at zero cost — it "
            "belongs on the education and transition axis, not the recreation one. 135 Fennell Ave "
            "W, Hamilton ON L9C 7V7. Currency: Red Book 41230 Last Full Update 2025-10-22; the own "
            "page is live with forward-dated academic content. Pairs with loc_chs_hamilton "
            "(ASL/LSQ counselling and interpreting) and loc_chha_hamilton."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_dsah_owls",
        "name": "O.W.L.S. and Owlets (Down Syndrome Association of Hamilton)",
        "short_name": "O.W.L.S. and Owlets",
        "plain_language_summary": (
            "A free speech-and-language-led literacy programme for people with Down syndrome of "
            "all ages, run by DSAH. Owlets, for ages 0 to 8, works through signs, stories and songs "
            "— and siblings and caregivers are explicitly welcome, which matters if you have two "
            "children. O.W.L.S., for ages 8 and up, runs Thursday evenings and is CURRENTLY "
            "WAITLISTED, so what you join is the queue. Email contactus@dsah.ca."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Down Syndrome Association of Hamilton",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "intellectual_disability|developmental_disability",
        "diagnosis_gate_notes": (
            "\"O.W.L.S. is a literacy and SLP led speech program for individuals with "
            "Down syndrome of all ages.\" Two streams: OWLETS, ages 0-8, \"early literacy "
            "and communication skill building\" through signs, stories and songs; "
            "O.W.L.S., \"a registered program for ages 8 and older.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim: \"Thanks to our generous donors, we provide this program free to our "
            "members.\" Membership itself is free for adults with Down syndrome and $25 a year for "
            "families — see loc_dsah."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://dsah.ca/owls/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://dsah.ca/owls/",
        "contact_url": "https://dsah.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "** SIBLINGS AND CAREGIVERS ARE EXPLICITLY INCLUDED IN OWLETS, verbatim: \"This is a "
            "free program for our youngest members, their siblings and caregivers.\" That is "
            "directly on our value proposition and it changes the answer for a parent with two "
            "children. ⚠⚠ THE WAITLIST MUST SHIP WITH THE ROW. O.W.L.S. (8+) runs \"Thursday "
            "evenings\" and the page's own words are \"Currently Waitlisted\" — the route is a "
            "WAITLIST REGISTRATION, not a registration. The honest answer to a parent is \"this "
            "exists, it is free, and there is a queue.\" ⚠ THE $0 CITY FUNDING IS CONTEXT, NOT "
            "CLOSURE: the City Enrichment Fund 2026 report (2026-05-20) records \"O.W.L.S. · rating "
            "D · 2025 $0 · request $11,000 · 2026 recommended $0\". That explains the queue; it is "
            "NOT evidence the programme ended, because the registration page was updated after the "
            "funding decision. CURRENCY IS THE STRONGEST KIND FOR AN INTAKE-GATED PROGRAMME: "
            "dsah.ca's WordPress API reports owls-registration-form modified 2026-07-30. No phone "
            "or address is published on the programme page — use DSAH's, 289-200-3786 (calls and "
            "texts), 420 Crerar Dr."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_dsah_club_gain",
        "name": "Club GAIN Dances (Down Syndrome Association of Hamilton)",
        "short_name": "Club GAIN",
        "plain_language_summary": (
            "A supervised social dance night at Delta United Church on Ottawa Street South, $6 at "
            "the door, for people aged 14 and over with developmental disabilities. Although DSAH "
            "runs it, you do not need to have Down syndrome — it is open to developmental "
            "disabilities generally. 905-383-9784 or clubgain2013@gmail.com."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Down Syndrome Association of Hamilton",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "14", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Verbatim: \"Open to all people ages 14 and older with developmental disabilities.\" "
            "⚠ DESPITE BEING A DSAH PROGRAMME THE GATE IS DEVELOPMENTAL DISABILITIES GENERALLY, NOT "
            "DOWN SYNDROME — a wider door than the host organisation implies. DO NOT NARROW IT."),
        "typical_annual_value_low": "6", "typical_annual_value_high": "6",
        "typical_annual_value_notes": "$6 admission.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://dsah.ca/club-gain/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/35696",
        "apply_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Venue: Delta United Church, 47 Ottawa St S, Hamilton ON L8K 2C9. Route: contact for "
            "information. Currency: Red Book 35696 Last Full Update 2026-02-17; the parent site is "
            "maintained to 2026-08-13. One of the very few evening social options in Hamilton with "
            "a published price and a published age floor — compare prog_clh_in_the_know_on_the_go "
            "(18+, $60-$680) and loc_unique_optimism (18+, $50-$260)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════ ADAPTED RECREATION AND SPORT ═══════════
NEW_PROGRAMS += [
    {
        "program_id": "prog_hamilton_challenger_sports",
        "name": "Hamilton Challenger Sports Association",
        "short_name": "Challenger Sports",
        "plain_language_summary": (
            "Year-round adapted sport for youth and adults with disabilities in Hamilton — baseball "
            "$120 for the season, off-season programs $100. Contact is by email only: "
            "hcba.connect@outlook.com. 558 Upper Gage Avenue."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Challenger Sports Association",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Red Book 31021: \"Open to youth and adults with disabilities.\" Own site: \"a program "
            "for players with special needs\". No numeric age band is published."),
        "typical_annual_value_low": "100", "typical_annual_value_high": "120",
        "typical_annual_value_notes": "Baseball $120; off-season programs $100.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://hamiltonchallengersports.ca/",
        "amount_url": "https://redbook.hpl.ca/node/31021",
        "eligibility_url": "https://redbook.hpl.ca/node/31021",
        "apply_url": "https://hamiltonchallengersports.ca/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ NO PHONE IS PUBLISHED — email only, hcba.connect@outlook.com. 558 Upper Gage Ave, "
            "Hamilton ON L8V 4J6. ⚠ CHECK LEAGUE AFFILIATION BEFORE PROMISING THE RAP DISCOUNT: the "
            "carried prog_hamilton_rap gives 50% off AFFILIATED minor-sport league fees to a "
            "maximum of $100 on baseball, and RAP's cap language is affiliation-dependent. Nothing "
            "in either source establishes that Challenger is an affiliated league. CURRENCY IS "
            "MEDIUM AND THE ROW SHOULD NOT OVERSTATE THE SEASON: the own site's only date is a "
            "footer literal (\"© 2026 ... Hamilton Challengers Sports Association\") beside a live "
            "\"BASEBALL REGISTRATION\" nav item; the dated leg is Red Book 31021, Last Full Update "
            "2026-02-25. Acceptable because that record is under six months old and the fees are "
            "specific — but do not describe the 2026 season as confirmed."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_tead_therapeutic_riding",
        "name": "TEAD Therapeutic Riding Centre (Mount Hope)",
        "short_name": "TEAD",
        "plain_language_summary": (
            "Therapeutic riding at a farm in Mount Hope, inside the City of Hamilton, for "
            "people with physical, cognitive or emotional challenges — more than 120 "
            "riders. It also delivers OT, speech therapy and psychotherapy alongside "
            "riding. Fees are not published. There is a subsidy, but it is not always "
            "available and you must apply before registration opens, every session. "
            "905-679-8323 ext. 226."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "TEAD Therapeutic Riding Centre (Equestrian Association for the Disabled)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "need, assessed on TEAD's subsidy form",
        "eligible_diagnosis_categories": "physical_disability|intellectual_disability|mental_health|any",
        "diagnosis_gate_notes": (
            "Red Book 36236: \"Open to all with physical, cognitive, or emotional challenges.\" Own "
            "programmes page: \"more than 120 riders with a disability\"."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Fee-based; \"fees vary by program, contact for details\" and NO FIGURE IS "
            "PUBLISHED. ⚠ THE SUBSIDY IS REAL BUT CONDITIONAL AND MUST BE QUOTED: "
            "\"Occasionally, TEAD is able to offer subsidies to participants in need. Our "
            "ability to do this depends on any grants given to us, therefore subsidies "
            "are not always available.\""),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://tead.on.ca/programs",
        "amount_url": "https://tead.on.ca/subsidies",
        "eligibility_url": "https://redbook.hpl.ca/node/36236",
        "apply_url": "https://tead.on.ca/subsidies",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ THE SUBSIDY ROUTE IS THE CLAUSE FAMILIES GET WRONG, verbatim: submit the TEAD "
            "Subsidy Request Form and the TEAD Subsidy Policy to troton@tead.on.ca \"before "
            "registration begins\" — and \"TEAD does not keep subsidy submissions on file; new "
            "forms must be submitted before each session to be considered.\" EVERY SESSION, EVERY "
            "TIME. CONTACT: 905-679-8323 ext 226, troton@tead.on.ca (programs, camp, subsidies), "
            "clinical@tead.on.ca, 8360 Leeming Rd, Mount Hope ON L0R 1W0 — Mount Hope is within the "
            "City of Hamilton. ⚠ tead.ca is a DNS failure and is NOT the live domain — never cite "
            "it; tead.on.ca is correct. CURRENCY IS UNUSUALLY GOOD FOR A SMALL CHARITY: the City "
            "funded THE SUBSIDY LINE ITSELF in two consecutive years — City Enrichment Fund, \"TEAD "
            "Therapeutic Riding Centre · Subsidies · rating B · 2025 $3,750 · 2026 recommended "
            "$3,750\", report dated 2026-05-20; Red Book 36236 updated 2026-03-11. INTERACTIONS: "
            "TEAD's integrated summer camp touches the camp axis alongside the carried "
            "prog_hamilton_camp_kidaca_support."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_saltfleet_all_abilities_soccer",
        "name": "Special Needs / All Abilities Program (Saltfleet Stoney Creek Soccer Club)",
        "short_name": "Saltfleet All Abilities soccer",
        "plain_language_summary": (
            "Free year-round soccer in Stoney Creek for children with cognitive and physical "
            "disabilities — indoor October to April, outdoor June to August. The club's own words: "
            "it \"continues to be NO COST to the player\". You have to create an online profile to "
            "register. info@saltfleetstoneycreeksc.ca."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Saltfleet Stoney Creek Soccer Club",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "3", "age_max": "14", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|intellectual_disability|developmental_disability",
        "diagnosis_gate_notes": (
            "⚠ AN AGE CONFLICT THE ROW RESOLVES BY NAMING ITS SOURCE. Red Book "
            "(2026-02-23): \"Open to children ages 3-14 years with cognitive and physical "
            "disabilities.\" The club's own page says \"youth and young adults with "
            "cognitive and physical disabilities\" AND PUBLISHES NO NUMERIC BAND. The "
            "3-14 band is carried WITH THE DIRECTORY NAMED; a parent of a 17-year-old "
            "should ask rather than self-reject."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free — own site verbatim: \"this program continues to be NO COST to the player.\"",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://saltfleetstoneycreeksc.ca/special-needs-program/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/39756",
        "apply_url": "https://saltfleetstoneycreeksc.ca/special-needs-program/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "TWO SEASONS, NOT ONE — year-round is accurate: indoor October to April, outdoor June to "
            "August. As at 2026-08-20 the own page published \"2026 OUTDOOR PROGRAM ... Starting "
            "June 2026 - August 2026\" and \"2025/2026 INDOOR PROGRAM ... Starting October 2025 - "
            "April 2026\", so the outdoor season is ending and the indoor season posts in the "
            "autumn. REFRESH TRIGGER: re-read the season dates each September and each spring. "
            "ROUTE: \"Creating an online profile through the website is required in order to "
            "register.\" ⚠ NO PHONE IS PUBLISHED — email only. Catchment: Red Book Areas Served "
            "\"Stoney Creek\", a former municipality within the City of Hamilton. Founded 2006 by "
            "Frank Ragona — a useful going-concern signal. CURRENCY: forward-dated first-party "
            "season copy; Red Book 39756 updated 2026-02-23; City Enrichment Fund 2026 \"$5,794 · "
            "2026 recommended $5,794\", report 2026-05-20."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_macwheelers_pace",
        "name": "MacWheelers Exercise Program (McMaster Physical Activity Centre of Excellence)",
        "short_name": "MacWheelers",
        "plain_language_summary": (
            "Supervised exercise at McMaster's PACE centre for adults 18+ with a spinal "
            "cord injury — and only a spinal cord injury; a wheelchair user without one "
            "is not eligible. Your doctor faxes a referral to 905-525-7629, then a "
            "physiotherapist assesses you and builds a programme with one-to-one student "
            "volunteers. There are assessment, membership and parking fees. 905-525-9140 "
            "x 27223."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "McMaster University — Physical Activity Centre of Excellence (PACE)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "\"Adults (18+) with a diagnosis of a spinal cord injury\" plus \"Medical "
            "clearance to exercise (completed physician referral form)\". ⚠ AN EXPLICIT "
            "EXCLUSION: \"the program currently serves only participants who have "
            "sustained a spinal cord injury.\" THIS IS NOT GENERAL ADAPTED EXERCISE — a "
            "wheelchair user without an SCI is not eligible."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "\"Fees for initial assessment, as well as monthly fees for membership\", "
            "plus PARKING, which PACE's own reimbursement policy shows is a standing "
            "cost. ⚠⚠ CANCELLATION PENALTIES ARE A REAL FINANCIAL RISK: \"Cancellations "
            "within 48 hours are subject to a $30 charge. No-shows and same day "
            "cancellations will be charged 100% of the appointment cost.\" For a care "
            "receiver whose health fluctuates that is decisive. Fees are credited after a "
            "full month's absence."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://pace.mcmaster.ca/programs/macwheelers",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://pace.mcmaster.ca/programs/macwheelers",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "ROUTE, in order: the physician completes the downloadable referral form → FAX TO "
            "905-525-7629 (confirmed still the published number) → intake assessment by a "
            "REGISTERED PHYSIOTHERAPIST at the Centre → an individualised programme with "
            "one-on-one assistance from trained student volunteers. CONTACT: 905-525-9140 x 27223, "
            "pacesm@mcmaster.ca, 1280 Main St W, Hamilton ON L8S 4L8. Currency: the live PACE "
            "programme page with a current downloadable referral form and fee schedule; Red Book "
            "10861 Last Full Update 2025-10-07. Pairs with loc_sciontario_hamilton, which is the "
            "peer-support and navigation side of the same population."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_rhyc_able_sail",
        "name": "Able Sail (Royal Hamilton Yacht Club)",
        "short_name": "RHYC Able Sail",
        "plain_language_summary": (
            "Adapted sailing on Hamilton Harbour for people aged 8 and up with a physical "
            "or developmental disability, running since 2001. Two things decide whether a "
            "family tries it: the first sail is free with no obligation, and parents and "
            "caregivers can learn alongside at no extra cost. Wheelchair accessible, with "
            "transfer lifts. No electric or sip-and-puff controls. ablesail@rhyc.ca."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Royal Hamilton Yacht Club",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "8", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "\"for individuals aged 8 and up with physical or developmental "
            "disabilities\", corroborated independently on Parasport Ontario. No upper "
            "age limit. ⚠ THE PUBLISHED LIMIT THAT SAVES A WASTED TRIP: \"We do not "
            "currently offer electric or sip-and-puff control systems, but we are "
            "committed to helping connect individuals with programs across Ontario that "
            "do.\""),
        "typical_annual_value_low": "0", "typical_annual_value_high": "257",
        "typical_annual_value_notes": (
            "2026 published fees: Full Season (30 June - 22 August) $257 · Half Season "
            "$153 · Single Sail $40 · FREE TRIAL SAIL $0 — \"First time participants are "
            "welcome to try a free trial sail with no cost or obligation... including "
            "sailors who have not participated in at least 2 years!\" ** THE CAREGIVER "
            "PROVISION: \"parents and caregivers to learn alongside participants at no "
            "extra cost.\" ⚠ \"Cancelled or missed sessions cannot be refunded.\""),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.rhyc.ca/able-sail",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://www.rhyc.ca/able-sail",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ PHRASED TRUE IN BOTH WINDOWS: the fees and structure above are the PUBLISHED 2026 "
            "SET, and the 2026 season closes on 22 August 2026 — two days after verification. "
            "Registration for 2026 was open; the next registration window is spring 2027, when RHYC "
            "publishes new season dates and fees. REFRESH TRIGGER: spring 2027. SCHEDULE: evenings "
            "(racing, introductory, select) Monday and Wednesday 1:00pm-8:30pm; daytime (lessons "
            "and recreation) Tuesday, Thursday, Friday 9:00am-4:00pm. ACCESS: wheelchair-accessible "
            "facility with \"specialized transfer lifts developed and designed through our "
            "program\"; fleet Hansa Access 2.3 and 303, Martin 16s, and a \"new-for-2026\" Freedom "
            "Independence 20. Delivered through the Greater Hamilton Community Sailing School to "
            "Sail Canada standards. CONTACT: ablesail@rhyc.ca (programme-specific), 555 Bay Street "
            "North, Hamilton ON L8L 1H1, 905-528-8464, sail@rhyc.ca. ⚠ THE RHYC PAGE IS A Vue SPA "
            "whose programme content is URL-encoded inside column_prop attributes and must be "
            "decoded from raw HTML; and a text-extraction proxy on this URL returns a Cloudflare "
            "challenge, which is a fake-200 route — do not use it. CURRENCY: \"2026 Registration is "
            "Open\", 2026 season dates, and a City Enrichment Fund 2026 award (\"RHYC Able Sail · "
            "rating A · 2025 $5,753 · 2026 recommended $5,753\", report 2026-05-20)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_swam_hamilton",
        "name": "S.W.A.M. Hamilton — one-on-one swimming lessons for children with disabilities",
        "short_name": "S.W.A.M. Hamilton",
        "plain_language_summary": (
            "Low-cost one-to-one swimming lessons for children with disabilities, run by McMaster "
            "student volunteers at the Boys and Girls Club Hamilton-Halton pool, 45 Ellis Avenue. "
            "Thirty minutes a week with the same instructor, no set curriculum. Two things to know: "
            "demand often exceeds capacity so a spot is not guaranteed, and this is NOT a Boys and "
            "Girls Club programme — do not phone the club. Email hamilton@swamcanada.ca."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "S.W.A.M. Canada — Hamilton chapter (McMaster University)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "3", "age_max": "18", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism|physical_disability|intellectual_disability|developmental_disability|sensory|any",
        "diagnosis_gate_notes": (
            "Chapter page: \"1-on-1 swimming lessons for children with disabilities\". "
            "National policy page: \"open to children and youth (typically ages 3-18) "
            "with a wide range of disabilities... ADD & ADHD; Autism spectrum disorder "
            "(ASD); Cerebral palsy; Developmental or intellectual disabilities; Down "
            "syndrome; Medical conditions that make traditional lessons inaccessible; "
            "Physical disabilities; Sensory differences\". The band is a guide, not a "
            "hard gate."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⚠ THE PRICE IS NOT PUBLISHED ANYWHERE. The national page says only \"Programs are "
            "offered at a low cost (price is chapter dependant)\" and the fee is disclosed inside "
            "the registration form. DO NOT INVENT ONE — carry it as \"low, not published; "
            "chapter-dependent; set at registration\"."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.swamcanada.ca/swam-hamilton",
        "amount_url": "",
        "eligibility_url": "https://www.swamcanada.ca/our-lessons",
        "apply_url": "https://www.swamcanada.ca/swam-hamilton",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⚠ MANDATORY URL CORRECTION: hamilton.on.swamcanada.ca — which the sweep loaded 200 on "
            "2026-08-19 — has NO A RECORD as of 2026-08-20 (dig returns NOERROR with ANSWER: 0) and "
            "HTTP 000. DO NOT STORE THE CHAPTER SUBDOMAIN. The content survives intact on the "
            "national site at swamcanada.ca/swam-hamilton (200, 232 KB), which carries the venue, "
            "the route, both disclaimers and the contact. swamcanada.ca/faq is a 404. ⚠ DO NOT "
            "CARRY THE NATIONAL NUMBERS (1-888-530-5618 ext. 123, canada@swamcanada.org) — they "
            "were surfaced by a search engine and appear on no page that was loaded. FORMAT, "
            "verbatim: \"Lessons are one-on-one, for 30 minutes, once a week with the same "
            "instructor for the duration of the session. There is no specific curriculum so "
            "instructors will work with the swimmers on their specific needs and goals.\" "
            "⚠ CAPACITY, verbatim: \"Registration is done on a first come, first serve basis. "
            "Please note that the demand for the program often exceeds our capacity, so a spot is "
            "not guaranteed.\" ⚠⚠ TWO DISCLAIMERS, BOTH MUST SHIP: (1) \"S.W.A.M. Hamilton is not a "
            "Boys and Girls Club program and does not have a presence at the Hamilton-Halton pool "
            "except during lessons.\" — SO DO NOT PHONE THE BOYS AND GIRLS CLUB. (2) \"We reserve "
            "the right to remove a participant from the program if they are repeatedly displaying "
            "behaviour that is a danger to themselves or others at the pool.\" ⚠ SEASON CAVEAT, "
            "PHRASED TRUE IN BOTH WINDOWS AND THE REASON CONFIDENCE IS MEDIUM: as at 2026-08-20 the "
            "only registration link published was the \"S.W.A.M. Hamilton Winter 2026 Registration "
            "Link\" — a season that ended in spring — and the instructor link read \"(Coming "
            "Soon)\". The chapter is volunteer-run by McMaster students, so CAPACITY FOLLOWS THE "
            "ACADEMIC YEAR. Tell a family the posted link may be stale and to email "
            "hamilton@swamcanada.ca. REFRESH TRIGGER: a new season link should appear in September. "
            "Venue: Boys and Girls Club Hamilton-Halton Pool, 45 Ellis Avenue, Hamilton — the same "
            "site as an EarlyON programme. Chapter socials: Instagram @swamhamilton, Facebook "
            "\"SWAM Hamilton\"."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_tetra_hamilton_halton",
        "name": "Tetra Society of North America — Hamilton/Halton Chapter (custom assistive devices)",
        "short_name": "Tetra Hamilton/Halton",
        "plain_language_summary": (
            "Volunteer engineers and skilled builders who design and build custom assistive devices "
            "— free for people with a disability, any age, and you refer yourself. The headline: "
            "Tetra does not require any written medical information. That makes it a door that is "
            "open to a family still waiting on a diagnosis. Call the national line, 1-877-688-8762, "
            "or use the Request for Assistance form."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Tetra Society of North America",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "⚠ THE HEADLINE FACT: \"All ages are eligible for assistance. Clients are "
            "assessed individually based on need. Tetra does not require clients to "
            "provide written medical information.\" NO MEDICAL DOCUMENTATION, AND "
            "SELF-REFERRAL ACCEPTED."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim: \"Services are free for people with a disability; donations are "
            "appreciated.\""),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.tetrasociety.org/eastern-region/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/40171",
        "apply_url": "https://www.tetrasociety.org/eastern-region/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CATCHMENT SETTLED: the sweep recorded the Area field as \"Halton\" against a chapter "
            "named \"Hamilton/Halton\" and flagged it. Red Book 40171 actually reads \"Areas "
            "Served: Halton | Hamilton | Niagara\" — THREE areas, Hamilton explicitly among them; "
            "the sweep's transcription dropped two. ROUTE, verbatim: \"Self-referral or referral by "
            "family members or health professionals. Request for Assistance form is available on "
            "the website or by calling 1-877-688-8762.\" ⚠ ROUTE THROUGH THE NATIONAL LINE, and "
            "here is why the row says so: the ORGANISATION is current (tetrasociety.org posts "
            "published 2026-07-30, 2025-12-17, 2025-11-06) and Red Book 40171 is five weeks old "
            "(Last Full Update 2026-07-13, the freshest record in the Hamilton batch) — but THE "
            "CHAPTER'S OWN WEB EVIDENCE STOPS IN 2015. Every Hamilton-Halton item on the eastern "
            "region page dates from 2013, 2014 or 2015, and the chapter email sbaliko@ belongs to "
            "the volunteer named in those items. Publish 1-877-688-8762 as the route; treat the "
            "chapter phone 289-208-2315 and sbaliko@tetrasociety.org as secondary and unverified. "
            "ALL AGES."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_cancer_assist_equipment_loans",
        "name": "Home Health Equipment Loans (Cancer Assistance Program, Hamilton)",
        "short_name": "CAP equipment loans",
        "plain_language_summary": (
            "A free equipment cupboard for people living with cancer in the Greater Hamilton area — "
            "wheelchairs, walkers, rollators, commodes, crutches and bath rails, borrowed for as "
            "long as you need them, with no limit on how many items and free delivery to your door. "
            "It is only for people living with cancer. 905-383-9797 extension 108 or "
            "equipment@cancerassist.ca."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Cancer Assistance Program (CAP)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "⚠⚠ A HARD CONDITION GATE THAT MUST NOT BE SOFTENED: \"Open to all "
            "individuals living with cancer.\" A HAMILTON FAMILY WHOSE CARE RECEIVER HAS "
            "CEREBRAL PALSY CANNOT USE THIS. It is carried because it supplies mobility "
            "equipment to people whose cancer has produced a mobility impairment, and IT "
            "MUST NEVER BE SURFACED AS A GENERAL EQUIPMENT-LOAN OPTION."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim: \"CAP carries a variety of home health equipment that are available FREE of "
            "charge, for as long as you need it. There is no limit to the number of items you may "
            "borrow at any given time and exchanges can be made as many times as needed.\""),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://cancerassist.ca/services/equipment/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://cancerassist.ca/services/equipment/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "** FREE DELIVERY IS THE FACT THAT MAKES THIS USABLE FOR A HOUSEHOLD WITHOUT A CAR, "
            "verbatim: \"Equipment loans can be picked up by appointment or arrangements can be "
            "made for delivery to any address within the Greater Hamilton area.\" ITEMS: walkers, "
            "wheelchairs, commodes, rollators, crutches, bath rails — \"including, but not limited "
            "to\". CAP also publishes an instructional video series (walker height adjustment, "
            "walking with a rollator, rollator brakes) made \"in collaboration with local community "
            "occupational therapists\". ** THE PAIRING MUST BE CARRIED SO THE NON-CANCER CASE HAS "
            "SOMEWHERE TO GO: this is mobility equipment WHILE ADP PAPERWORK IS PENDING, and the "
            "carried prog_hamilton_special_supports funds health-related equipment for low-income "
            "residents with NO cancer gate. CONTACT: 905-383-9797 ext 108, "
            "equipment@cancerassist.ca, 555 Concession St, Hamilton ON L8V 1A8. CURRENCY IS "
            "FIRST-PARTY AND ONE DAY OLD AT VERIFICATION: cancerassist.ca's WordPress API reports "
            "pages modified 2026-08-19; Red Book 33636 Last Full Update 2026-06-22."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════ COMMUNITY TRANSPORT — THE FORMER MUNICIPALITIES ═══════════
# These three must not blur. Each has its own catchment, fee, notice period and mobility rule,
# and the mobility rules differ in ways that decide eligibility. NONE OF THE THREE ACCOMMODATES
# A WHEELCHAIR USER WHO CANNOT TRANSFER — the carried prog_hamilton_ats_darts is the route for
# that case, and every one of these rows says so.
NEW_PROGRAMS += [
    {
        "program_id": "prog_ancaster_assisted_driving",
        "name": "Assisted Volunteer Driving (Ancaster Community Services)",
        "short_name": "Ancaster assisted driving",
        "plain_language_summary": (
            "Volunteer drivers for Ancaster residents 65 and over OR with a disability. "
            "The part worth knowing: it is explicitly the bridge WHILE your DARTS "
            "application is going through. There is a nominal fee for gas and mileage, "
            "invoiced monthly. Register first with the Program Manager, Kristin "
            "Shuttleworth, on 905-648-6675. Passengers must be independently mobile; a "
            "wheelchair cannot be carried."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Ancaster Community Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: \"Ancaster residents who are 65 years or older or have a "
            "disability and are in the process of arranging more permanent transportation "
            "such as DARTS or have limited or no other means of transportation.\" "
            "EXCLUSIONS: \"cognitively sound and independently mobile\"; walkers and "
            "canes permitted."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim: \"There is a nominal fee associated with the service in order to help offset "
            "the cost of gas, and mileage on the volunteers car.\" Clients are invoiced monthly. NO "
            "FIGURE IS PUBLISHED."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://ancastercommunityservices.ca/programs-services/assisted-volunteer-driving/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/2356",
        "apply_url": "https://ancastercommunityservices.ca/programs-services/assisted-volunteer-driving/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "** THE HEADLINE FACT IS THE DARTS BRIDGE — the eligibility explicitly names transport "
            "WHILE A DARTS APPLICATION IS IN PROGRESS, and a caregiver would never find that. It "
            "directly complements the carried prog_hamilton_ats_darts, whose own decision window is "
            "up to 14 calendar days. ⚠ PROVENANCE CAVEAT, not smoothed over: the DARTS-bridge "
            "clause and the four-business-days notice period are in the RED BOOK RECORD ONLY (node "
            "2356, Last Full Update 2026-06-17). The agency's own page states neither. Attribute "
            "them to the directory, not to the agency. ROUTE: register with the Program Manager "
            "FIRST, verbatim — \"Please call Kristin Shuttleworth at 905-648-6675 or email... to "
            "register for this program.\" A named person is a better contact than a switchboard. "
            "CATCHMENT: Red Book Areas Served lists BOTH \"Ancaster\" and \"Hamilton\". 300 Wilson "
            "St E, Ancaster ON L9G 2B9, ancastercommunityservices@gmail.com. Currency, first-party: "
            "ancastercommunityservices.ca's WordPress API reports pages modified to 2026-08-12. "
            "⚠ THIS SERVICE CANNOT CARRY A WHEELCHAIR USER WHO CANNOT TRANSFER — DARTS is the route "
            "for that case."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_dundas_assisted_transport",
        "name": "Assisted Transportation Services (Dundas Community Services)",
        "short_name": "Dundas assisted transportation",
        "plain_language_summary": (
            "Door-to-door volunteer transport for seniors and people with disabilities who live in "
            "Dundas. Book at least a week ahead. Fees vary — ask the office on 905-627-5461. The "
            "exclusion that decides eligibility for most of our families is published plainly: NO "
            "WHEELCHAIRS, though a collapsible walker or cane can be accommodated."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Dundas Community Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "\"Open to seniors and people with disabilities or limited means of "
            "transportation who live in Dundas.\" ⚠⚠ THE EXCLUSION MUST BE ON THE FACE OF "
            "THE ROW: \"Users must be independently mobile and cognitively sound. No "
            "wheelchairs, but collapsible walkers or canes can be accommodated.\" HARDER "
            "THAN EITHER SIBLING SERVICE."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim: \"Fees vary, please inquire with office.\" No figure is published."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://dundascommunityservices.on.ca/assisted-transportation/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/2161",
        "apply_url": "https://dundascommunityservices.on.ca/assisted-transportation/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "ROUTE: pre-booking required, MINIMUM ONE WEEK NOTICE. Catchment: Red Book Areas Served "
            "\"Dundas\" — narrower than the Ancaster service, which lists Ancaster and Hamilton. "
            "⚠ DOMAIN NOTE — TWO DOMAINS, BOTH REAL, DO NOT \"FIX\" EITHER: "
            "dundascommunityservices.on.ca is the live website (its WordPress API responds and "
            "pages are current) and dundascommunityservices.com is the MAIL domain — "
            "dcs@dundascommunityservices.com. CONTACT: 905-627-5461, 2 King St W, Hamilton ON L9H "
            "6Z1. Currency, first-party: the assisted-transportation page itself reports modified "
            "2026-05-12 and site pages run to 2026-08-07; Red Book 2161 Last Full Update "
            "2026-01-12. ⚠ A WHEELCHAIR USER CANNOT USE THIS SERVICE AT ALL — the carried "
            "prog_hamilton_ats_darts is the route. ⚠ Dundas Community Services' MEALS programme and "
            "its CAREGIVER SUPPORT GROUP are both PHONE items and are deliberately not carried: the "
            "meals disability clause in the directory is NOT on the operator's own, newer page."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_glanbrook_assisted_transport",
        "name": "Volunteer-Assisted Transportation (Glanbrook Community Services)",
        "short_name": "Glanbrook assisted transportation",
        "plain_language_summary": (
            "Volunteer drivers for seniors and people with disabilities in rural "
            "Glanbrook and Binbrook — and unlike most such services it is NOT "
            "medical-only: a social outing or a grocery run counts. Each ride is a flat "
            "$20 home to home, invoiced monthly. The catch is lead time: two to three "
            "weeks' notice. 905-692-3464. Passengers must be independently mobile and "
            "cognitively alert."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Glanbrook Community Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: \"Open to seniors and people with disabilities in the Glanbrook area. "
            "Passengers must be independently mobile and cognitively alert. Walkers are "
            "permitted.\""),
        "typical_annual_value_low": "20", "typical_annual_value_high": "20",
        "typical_annual_value_notes": (
            "⚠ CORRECTION — THE FEE IS A PUBLISHED FLAT RATE, NOT ZONE PRICING. The "
            "directory says \"Standard prices have been set for local geographic areas in "
            "Glanbrook\" and gives no figure; the agency's own page says \"Each ride is "
            "$20.00 from Home to Home.\" SHIP $20 HOME-TO-HOME, invoiced at month end. ⚠ "
            "THE E-TRANSFER ADDRESS ON THEIR PAGE HAS A DOUBLED c — "
            "\"glanbrookccommunityservices.ca\" — reproduced as published, not silently "
            "corrected."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://glanbrookcommunityservices.ca/services/assisted-transportation/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://glanbrookcommunityservices.ca/services/assisted-transportation/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ CORRECTION 2 — THE NOTICE PERIOD IS LONGER THAN THE DIRECTORY SAYS. Red Book: "
            "\"please book at least 10 business days in advance\". The agency's own page: \"our "
            "team needs at least 2-3 weeks notice for all transportation requests\". Ten business "
            "days is two weeks; the agency asks for up to three. SHIP THE AGENCY'S NUMBER — a "
            "family told \"10 days\" and refused at 12 has been misinformed. ⚠ IT IS NOT "
            "MEDICAL-ONLY, and that breadth is what distinguishes it from DARTS and the Red Cross, "
            "verbatim: \"Whether it's a medical appointment, a social outing, or a routine trip to "
            "the grocery store\". THE DRIVER MAY WAIT, verbatim: \"Our volunteer drivers may wait "
            "for participants during appointments depending on the estimated appointment time, or "
            "will temporarily leave and return for the end of the errand.\" CONTACT: 905-692-3464, "
            "carole@glanbrookcommunityservices.ca, 4280 Binbrook Rd, Binbrook ON L0R 1C0; office "
            "hours Mon-Thu 08:30-15:00, Fri 08:30-12:30. Currency, first-party: the site's "
            "WordPress API reports pages modified to 2026-08-19, one day before verification; Red "
            "Book 2276 Last Full Update 2026-02-12. INTERACTIONS: pairs with Trans-Cab, which "
            "serves the same rural area from the transit side, and with the carried "
            "prog_glanbrook_cs_meals at the same agency. ⚠ THIS SERVICE CANNOT CARRY A WHEELCHAIR "
            "USER WHO CANNOT TRANSFER — DARTS is the route."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_ancaster_cs_meals",
        "name": "Meals on Wheels and Frozen Meals (Ancaster Community Services)",
        "short_name": "Ancaster meals",
        "plain_language_summary": (
            "Meals delivered to Ancaster residents, including adults living with a "
            "disability — the agency says so in its own eligibility list. Hot meals are "
            "$8.75, delivered weekdays 11:00 to 12:30, any combination of days, invoiced "
            "monthly; no weekend or holiday delivery and 24 hours' notice to start or "
            "cancel. Frozen meals are collected from the office: $7.25 an entree, $3.25 "
            "soup, $2.75 dessert. 905-648-6675."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Ancaster Community Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "The hot-meals eligibility list on the agency's own page names our "
            "population: \"Seniors who are finding it challenging preparing their own "
            "meals · Adults who are chronically ill · Adults living with a disability · "
            "Adults recovering from surgery or illness · Adults undergoing medical "
            "treatment\". ⚠ THE FROZEN LINE'S OWN PAGE CARRIES NO DISABILITY CLAUSE — it "
            "exists only in the directory, which is why hot and frozen are ONE ROW."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "HOT: $8.75 per meal, invoiced at month end, delivered by volunteers Mon-Fri "
            "11:00-12:30, any combination of days, NO WEEKEND OR HOLIDAY DELIVERY, 24 "
            "hours notice to start or cancel; specialty diets \"may be accommodated\". "
            "FROZEN: \"$7.25 - Entree only / $3.25 - Soup only / $2.75 - Dessert only\", "
            "ordered Thursday before 15:00 and collected the following Wednesday at the "
            "office. ⚠ NO INCOME SUBSIDY HERE — prog_glanbrook_cs_meals is the Hamilton "
            "meals row that carries one."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://ancastercommunityservices.ca/programs-services/meals-on-wheels/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://ancastercommunityservices.ca/programs-services/meals-on-wheels/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠⚠ A FUTURE-DATED FACT THAT IS NOW IN THE PAST, WRITTEN IN TODAY'S TENSE. The frozen "
            "page still reads \"Beginning the week of August 17, 2026, frozen meals will be ordered "
            "two week in advance\" (the \"two week\" is theirs). THAT WEEK HAS BEGUN. The true "
            "statement in both windows is: AS OF THE WEEK OF 17 AUGUST 2026, ANCASTER FROZEN MEALS "
            "ARE ORDERED TWO WEEKS IN ADVANCE. REFRESH TRIGGER: confirm the page's own wording "
            "catches up at the next pass — until then a family should be told the two-week lead "
            "time is now in force, not \"coming\". PUBLISHED IMPACT, first-party and dated: \"From "
            "April 2024 to March 2025 ... 4,068 meals delivered\" on the hot line, and 6,047 frozen "
            "meals to 103 seniors. CONTACT: 905-648-6675, Kristin Shuttleworth (Program Manager, "
            "Business Programs and Social Services), 300 Wilson St E, Ancaster ON L9G 2B9. ⚠ THE "
            "EMAIL IS OBFUSCATED ON THE SITE — phone or use a directory lookup; DO NOT GUESS AN "
            "ADDRESS. CAVEAT: pickup is effectively open to any registered person; DELIVERY is the "
            "gated part. Currency: Red Book 631 Last Full Update 2026-03-26 and 2046 2026-06-17; "
            "own-site pages modified to 2026-08-12. THIS IS THE THIRD OF THREE HAMILTON MEALS ROWS "
            "— prog_von_hamilton_meals_on_wheels covers the city broadly and prog_glanbrook_cs_meals "
            "carries the LICO fee subsidy."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════ INDIGENOUS-DELIVERED SERVICES ═══════════
# A shared population ruling: these bodies gate on Indigenous ancestry, not disability. That is
# not disqualifying — an ancestry gate simply narrows who can walk through the door. The test is
# whether the SERVICE has a disability hook. Both rows below name FASD, which is in our diagnosis
# set. HRIC's Indigenous Community Mental Health Program does not name any condition and is
# therefore depth inside loc_hric, not a row; and the HRIC "FASD and Nutrition Program" is NOT
# AUTHORED AT ALL — see this file's docstring and the build report.
NEW_PROGRAMS += [
    {
        "program_id": "prog_ddn_healthy_living_fasd",
        "name": "Healthy Living Department, including FASD support (De dwa da dehs nye>s Aboriginal Health Centre)",
        "short_name": "De dwa da dehs nye>s Healthy Living",
        "plain_language_summary": (
            "Culturally grounded support at Hamilton's Indigenous health centre on Main Street "
            "East, including programming for children and youth affected by fetal alcohol spectrum "
            "disorder or at risk of it — and explicitly for their parents and caregivers too. Free, "
            "for First Nations, Métis and Inuit community members living in Hamilton. "
            "905-544-4320."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "De dwa da dehs nye>s Aboriginal Health Centre",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "is_means_tested": "false", "means_tested_on": "",
        "diagnosis_gate_notes": (
            "Ancestry gate plus a disability hook. \"Open to all First Nations, Metis, "
            "and Inuit community members living in Hamilton.\" The FASD sub-programme "
            "reaches the caregiver too: \"children and youth affected by this disorder, "
            "those at risk, as well as parents and caregivers\". THIS IS THE STRONGER OF "
            "HAMILTON'S TWO INDIGENOUS FASD ROUTES for an already diagnosed child, "
            "because it is not limited to the prenatal window."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://aboriginalhealthcentre.com/healthy-living-department/",
        "amount_url": "",
        "eligibility_url": "https://redbook.hpl.ca/node/12991",
        "apply_url": "https://aboriginalhealthcentre.com/healthy-living-department/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ EXPLICITLY SERVES CAREGIVERS AS WELL AS THE CHILD — \"parents and caregivers\" is in "
            "the eligibility prose, which puts it directly on our value proposition. ⚠ DISTINCT "
            "FROM the De dwa da dehs nye>s × McMaster FASD Diagnostic and Assessment Service, which "
            "is a different, diagnostic service. DO NOT MERGE: one diagnoses, one supports. (The "
            "diagnostic route is a declared backlog candidate and is not carried yet.) CONTACT: "
            "905-544-4320, info@dahac.ca, 678 Main St E, Hamilton ON L8M 1K2. ⚠ De dwa da dehs "
            "nye>s IS ALSO A COMMUNITY HEALTH CENTRE, and CHCs are a category-wide hole in Layer 1 "
            "— that belongs to a census pass, not to this row. Currency, first-party: the site's "
            "WordPress API reports pages modified to 2026-08-07 and an October Moon Gala ticket "
            "page modified 2026-07-28; Red Book 12991 Last Full Update 2026-02-17."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_ddn_wheels_for_seniors",
        "name": "Wheels for Seniors — medical transportation (De dwa da dehs nye>s Aboriginal Health Centre)",
        "short_name": "Wheels for Seniors",
        "plain_language_summary": (
            "Free door-to-door transport to medical appointments for Indigenous people — "
            "and despite the name it is not only for seniors: the eligibility includes "
            "people with early onset aging and people with complex physical disabilities, "
            "so an under-65 care receiver can qualify. Give at least 48 hours' notice on "
            "905-544-4320 ext. 234. Call volume means they may not take every request, so "
            "have a backup."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "De dwa da dehs nye>s Aboriginal Health Centre",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "⚠ THE TITLE SAYS SENIORS AND THE ELIGIBILITY DOES NOT. Own site: \"medical "
            "transportation to Indigenous Seniors (and those with early on-set aging), as "
            "well as those with complex physical disabilities\". The under-65 clause is "
            "confirmed on the agency's OWN page, not only in the registry — that was the "
            "whole question and it is answered."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free — and that is the contrast worth carrying, because the carried "
            "prog_hamilton_ats_darts charges a fare."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://aboriginalhealthcentre.com/wheels-for-seniors-medical-transportation/",
        "amount_url": "",
        "eligibility_url": "",
        "apply_url": "https://aboriginalhealthcentre.com/wheels-for-seniors-medical-transportation/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "ROUTE, in order, verbatim: \"Please contact a driver with at least 48 hours notice to "
            "book a ride... Drivers will connect directly with clients regarding time and location "
            "of appointment and pick up locations.\" Door-to-door, MEDICAL APPOINTMENTS ONLY. "
            "⚠⚠ THE CAPACITY CAVEAT MUST SHIP, verbatim: \"due to the volume of calls our service "
            "may not be able to accommodate all requests so consider what your other options may "
            "be.\" The agency itself tells families to have a backup — do not present this as a "
            "reliable ride. ⚠ CATCHMENT IS WIDER THAN THE REGISTRY SAYS: Red Book says Hamilton; "
            "the agency says the whole Hamilton Niagara Haldimand Brant area and publishes three "
            "regional lines — Hamilton 905-544-4320 ext. 234 or 212, Brantford 519-752-4340, "
            "Niagara 289-438-1540. Ship the agency's catchment with the Hamilton line as the local "
            "route. ⚠ THE AGENCY'S OWN PAGE STILL SAYS \"LHIN\", a structure replaced by Ontario "
            "Health — the wording is stale, the service is not; DO NOT REPEAT \"LHIN\" IN OUR COPY. "
            "678 Main St E, Hamilton ON L8M 1K2. Currency: site pages modified to 2026-08-07; Red "
            "Book 12981 Last Full Update 2026-02-17. INTERACTION: this is a DIFFERENT DOOR from "
            "DARTS for an Indigenous family, and it is free."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_arep_hamilton",
        "name": "Arthritis Rehabilitation and Education Program — Hamilton (Arthritis Society Canada)",
        "short_name": "AREP Hamilton",
        "plain_language_summary": (
            "Free arthritis rehabilitation for children and adults, delivered by "
            "occupational therapists, physiotherapists and social workers — "
            "self-management guidance at home, at work or in the community, a customised "
            "plan and group education. Free to Ontario residents with a valid OHIP card, "
            "and you can refer yourself. By appointment only, 1-800-321-1433 ext. 3307. "
            "There is no Hamilton street address."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Arthritis Society Canada",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "⚠ TAKEN FROM THE SERVICE DESCRIPTION, NOT THE ELIGIBILITY FIELD — SEE NOTES: "
            "\"Range of services for children and adults with arthritis * the services "
            "provided by Occupational Therapists, Physiotherapists and Social Workers "
            "include: consultation and guidance on arthritis self-management in the "
            "community/home/workplace... customized arthritis service plan; group "
            "education\". NO numeric age bound is published; juvenile arthritis is "
            "explicitly in scope."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim: \"Free to Ontario residents with a valid OHIP card.\" A clean, checkable "
            "gate."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hnhbhealthline.ca/displayService.aspx?id=212759",
        "amount_url": "",
        "eligibility_url": "https://www.hnhbhealthline.ca/displayService.aspx?id=212759",
        "apply_url": "",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⚠⚠ CAVEAT 1 — THE DIRECTORY'S ELIGIBILITY FIELD IS GARBLED AND MUST NEVER BE "
            "MACHINE-EXTRACTED. hnhbhealthline record 212759's \"Eligibility / Target Population\" "
            "field contains, in full: \"Auto-aiguillage ou référence du fournisseur de soins de "
            "santé * appelez ou téléchargez le formulaire de référence\" — that is the FRENCH "
            "TRANSLATION OF THE APPLICATION FIELD, mis-mapped into the eligibility slot. (The "
            "English Application field on the same record reads \"Self-referral or referral from a "
            "health care provider. Call or download referral form\" — the same sentence.) It is a "
            "data-entry error at the directory, not a statement about who is eligible. Anything "
            "that machine-extracts that field will produce French application instructions as an "
            "eligibility rule. The disability hook on this row comes from the Service Description "
            "instead. ⚠⚠ CAVEAT 2 — NO PUBLISHED HAMILTON STREET ADDRESS, CONFIRMED. The record has "
            "no Address field at all — only a toll-free number, an email, a fax and \"By "
            "appointment only\". Combined with \"Clients are matched on registration to the closest "
            "available site to their home or virtually\", this may well be a virtual or outreach "
            "service with no Hamilton premises. DO NOT PRINT A HAMILTON ADDRESS FOR AREP. ⚠ AND "
            "arthritis.ca/support-education/find-support 404s — NO FIRST-PARTY PAGE FOR THIS "
            "PROGRAMME EXISTS AT THE PUBLISHED PATH, which is why confidence is medium and why the "
            "stored URL is a directory record. ENTITY LEG: sibling records exist per catchment "
            "(AREP Brantford 179044, AREP St Catharines 179162, AREP Mississauga 60568), so "
            "Hamilton has its own record BY DESIGN, not by accident. Area Served: \"Hamilton and "
            "area\". ROUTE: SELF-REFERRAL ACCEPTED, or health-provider referral — call "
            "1-800-321-1433 ext 3307 or download the referral form; arep@arthritis.ca; fax "
            "1-888-519-6869. DELIVERED BY REGULATED PROFESSIONALS — OTs, PTs and social workers — "
            "which is a stronger service than \"education and support\" implies. Currency: "
            "hnhbhealthline \"last completely updated on April 8, 2026\", third-party; there is no "
            "first-party dated artifact. WORTH A \"Suggest an Update\" to hnhbhealthline about the "
            "garbled field."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]


def append(path: Path, rows: list):
    if not rows:
        return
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
    print("W0 Part 2 Hamilton batch (tier 2) — new rows")
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES)
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
