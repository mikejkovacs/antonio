#!/usr/bin/env python3
"""
add_w0p2_york_tier2_rows.py — W0 Part 2's York Region batch, TIER 2 (one-shot, idempotent).

Companion to scripts/add_w0p2_york_rows.py (tier 1) and scripts/apply_w0p2_york_tier2_edits.py.
Source of truth: notes/w0p2_pool/york/tier2_shelf.md and the four cluster files
(_verify_york_part_V1..V4.md), all verified live 2026-08-20. Build report:
notes/w0p2_pool/york/tier2_build_report.md.

WHY THERE IS A TIER 2. The tier-1 build was bounded at <=72,000 real tokens for the York
slice and shelved ~14 of ~82 verified items, WITH their reasons. Session R1 raised the
budgets as a declared change (slice warn 90K / fail 120K). This batch takes the shelf's
§A (BUDGET — verified, ships as-is) and the §B items whose single failing test one
page-load closed. It does NOT take §C, which was never verified by anyone.

⚠ YORK'S LABEL IS "SWEPT, NOT CONVERGED" AND THIS BATCH INHERITS IT. Nothing here makes
York complete. §C's ten registry-currency rows, eighteen undriven provider rows, the
Mackenzie Health OAP streams and the Employment Ontario roster are all still unverified,
and the 20-item phone ledger is still 20 items.

CANDIDATE ID → ITEM NAME (frozen; prose cites by name, never by id):
  Y014 Whitchurch-Stouffville assistive devices at Town facilities
  Y016 Georgina B.A.S.E. Camp
  Y017 Georgina inclusion supports (free companion · Adaptics · Adapted Membership)
  Y018 King Inclusion Membership
  Y019 King adaptive equipment loans (Hippocampe at Cold Creek)
  Y021 Aurora Mediator Passes
  Y022 Aurora Inclusion Services
  Y077 the nine municipal windrow / snow-clearing services (split, per the verifier)
  Y143 York Region Child Care Fee Subsidy — special-needs / exceptional-circumstance stream
  Y151 Housing York Inc. Social Work Program (three names)
  Y152 Community Housing Family Support Worker Program
  Y153 Client Intervention and Support Services (CISS)
  Y226 Circle of Care Meals on Wheels
  Y244 YRDSB Preschool Home Visiting Program (Deaf / Hard of Hearing)
  Y245 YRDSB Care and Treatment Education Programs (CTEP / day treatment)
  Y255 YCDSB Special Education Advisory Committee and its member associations
  Y258 YCDSB Early Facilitation Process
  Y259 Kerry's Place York ASD School Support Program (in YCDSB schools)
  Y261 YCDSB Home Instruction — Special Education
  Y263 YCDSB Deaf/Hard-of-Hearing and Blind/Low-Vision identification thresholds
  Y296/Y297/Y305 Special Olympics Ontario — York South and York North, and the Vaughan gap
  Y299 Islanders Sledge Hockey Club
  Y309 Hospice Georgina        Y310 Cortellucci Hospice Vaughan
  Y312 Hill House Hospice      Y313 Evergreen Hospice (Markham)
  Y314 Hope House Community Hospice (Aurora)   Y315 Margaret Bahen Hospice
  Y316 Bereaved Families of Ontario — York Region
  Y321 Aurora Assisted Recycling and Garbage
  Y320 Vaughan Medical Waste Exemption Program
  Y330 East Gwillimbury Accessible Parking Exemption
  Y344 Aurora PL · Y345 King TPL · Y346 East Gwillimbury PL · Y347 Georgina PL ·
  Y348 Whitchurch-Stouffville PL · Y400 Newmarket PL
  Y368 YRDSB PEAK · Y369 YRDSB Work Experience Program · Y370 YRDSB Transitions Hub
  Y371 YCDSB "Life After High School" symposium
  C-12-4 East Gwillimbury water/wastewater deferral
  (Kayla's Children Centre carries no pool id in the verification files; cited by name.)

WHAT IS ON THE SHELF AND STILL DOES NOT SHIP, and why (short form; report has the rest):
  · ADAPT (transportation) — no operator, catchment, gate, contact or URL exists anywhere.
    A name is not a row.
  · Y404 Vaughan accessible taxis at meter rate — NV-HOLD + PHONE. The sentence is
    historical and there is nothing to call.
  · Y407 "no sensory kit in eight of nine libraries" — ⛔ REFUTED at any count. Two false
    absences measured. Needs a Lendery-scoped re-sweep, out of scope here.
  · Y080 Kinark's York sites — the rebuild (drop Thornhill, drop the clinician count, drop
    SLP/OT/Psychological Assessment, re-verify four sites) was not done, so no row.
  · Y398 Vaughan Public Libraries' four collections — the verifier upheld LOW on currency
    and low does not ship. Content stays on the shelf as depth.
  · Y322 Markham's no-bag-limit — REJECT as a row (no application, no gate, no decision) and
    MUST-CARRY as prose. It ships inside prog_vaughan_medical_waste_exemption's notes.
  · The Extended Health Benefit, the LTC Rate Reduction and the CWELCC camp mechanic are
    PROVINCIAL / cross-area: they render into the shared core and belong to a core batch.
  · §C in full (ten registry-currency rows, eighteen undriven providers, Mackenzie Health's
    OAP streams, YSAN's membership count, Shadow Lake, Georgina Island, March of Dimes,
    the Employment Ontario roster, Catulpa, Mary Centre, VLRC Newmarket) — UNVERIFIED, and
    shelved as unverified. Not promoted on the register's disposition.

Run from project root:  python3 scripts/add_w0p2_york_tier2_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"
YORK9 = ("Vaughan|Markham|Richmond Hill|Newmarket|Aurora|King|East Gwillimbury|"
         "Georgina|Whitchurch-Stouffville")

NEW_PROGRAMS = []
NEW_RESOURCES = []
