# Durham batch 1 — EDITs and deferred items

Authored by the W1 Durham batch-1 authoring agent, 2026-08-28, from
`notes/w1_pool/authoring/durham_batch1_INPUT.csv` (80 verified rows).
Verification date carried on every authored row: **2026-08-22**.

**None of the 80 input rows carried an `EDIT` verdict** (73 SHIP-WITH-CORRECTION, 5 SHIP-THIN,
2 SHIP). The edits below are ones the **verification itself forced** — cases where the correct
action is to change a row already in `data/`, not to author a Durham duplicate. Duplicate
authoring is a measured ~18% defect and each of these is a live instance of it.

---

## EDIT 1 — `prog_arep_hamilton` is scoped wrongly; AREP is province-wide

**Target:** `data/programs.csv` → `prog_arep_hamilton`
**Source row:** D097, Arthritis Rehabilitation and Education Program (Arthritis Society Canada)
**Why this is an edit and not a new row:** the pool row was found via a Durham-tagged directory
record and looked like "the Durham instance of AREP". It is not. The record's own eligibility
prose says the programme is **province-wide with site-matching**, so authoring a Durham row would
create a second copy of a national programme already carried under Hamilton.

Changes, each quoted from the record the verifier read:

1. **`serves_municipalities`** — currently `Hamilton`. AREP is not a Hamilton programme.
   Verbatim: *"Ontario residents"*, and *"clients are matched on registration to the closest
   available site to their home **or virtually**."* The `Area Served: Durham Region` line on the
   Durham record is **the portal's own regional tagging**, not a catchment — the rule in the
   flesh: catchment comes from the record's own eligibility prose, never from the URL it was
   reached by. **Either broaden `serves_municipalities` to every onboarded municipality, or
   re-file the row as `provincial_on` with an empty `serves_municipalities`.** The second is
   probably correct; it is a jurisdiction change, so it belongs to whoever owns the gate.
2. **`name`** — drop "— Hamilton" if the jurisdiction changes.
3. **`age_min` / `age_max`** — the pool row read `adults`. The record: *"**Ontario residents of
   all ages (including children)** with a suspected or confirmed arthritis diagnosis."*
   **Juvenile idiopathic arthritis is squarely in this project's 0–65 population, and an
   adults-only row excludes every child.** Set `age_min = 0`.
4. **Cost** — the pool row read `not published`. The record: *"Fees: **Free to Ontario residents
   with a valid OHIP card**."* It is published, and it is free.
5. **Contact** — `1-800-321-1433` is the Arthritis Society's **general line**. The record gives
   *"Toll-Free: 1-800-321-1433 **ext 3307**"*. Without the extension the caller lands in the wrong
   place. Also add fax 1-888-519-6869 and **arep@arthritis.ca**.
6. **Route** — the pool row read `phone`. The record: *"**Self-referral** or referral from a
   health care provider. Call or download referral form."* **Self-referral is permitted**, which
   is the fact that decides whether a family can act today.
7. **What it is** — services from **Occupational Therapists, Physiotherapists and Social
   Workers**, including *"consultation and guidance on arthritis self-management in the community
   / home / **workplace**"*, a customized arthritis service plan, and group education. Delivered
   *"individually (in person, by telephone, or videoconferencing) or in a **virtual group
   setting**."* **By appointment only.**
8. **Languages** — English and French, with *"French services available for **virtual**
   appointments and for in-person appointments in **select regions**."*
9. **`last_verified_date`** → 2026-08-22 (record updated 8 April 2026).

⭐ **Durham note worth carrying on the row:** this is one of the very few services where a
region-wide claim is *properly founded rather than asserted* — clients are matched to the closest
site **or virtually**, and delivery is available by telephone and videoconference, so **a Brock,
Scugog or Uxbridge family can be served without travelling.** That is exactly the evidence the
§DURHAM addendum asks for, supplied by the service's own delivery model rather than by a location
list.

---

## EDIT 2 — `loc_surrey_place` must be extended to Durham, not duplicated

**Target:** `data/local_resources.csv` → `loc_surrey_place` (currently `Toronto`-scoped)
**Source row:** D210, Special Needs Resourcing in Durham
**Why:** Surrey Place is named **first-party on durham.ca**, in the Region's own "SNR agency
partners" list, as one of Durham's four Special Needs Resourcing agencies. Verbatim: *"Surrey
Place — the **Blind-Low Vision Early Intervention Program** provides early intervention and
support to children **birth to six years** with a diagnosed visual impairment."*

This is **the same body serving a second area**, not a new agency. Per the rule the addenda apply
in Niagara, **extend `loc_surrey_place`'s `serves_municipalities` to include the eight Durham
municipalities** — `Ajax|Brock|Clarington|Oshawa|Pickering|Scugog|Uxbridge|Whitby` — rather than
creating a Durham duplicate.

**Scope the extension honestly in `notes`:** what is evidenced in Durham is the **Blind-Low Vision
Early Intervention Program specifically** (birth to six, diagnosed visual impairment). Nothing in
this batch evidences Surrey Place's Toronto DSO, coordinated service planning, or general clinical
services reaching Durham families. Do not let the catchment widen past the one named programme.

Also set `last_verified_date` → 2026-08-22 for the Durham leg, and note the SNR programme row
`prog_durham_snr` (this batch) as the Durham-side link.

---

## EDIT 3 — `loc_dso_central_east` excludes Durham, and Durham is inside its region

**Target:** `data/local_resources.csv` → `loc_dso_central_east`
**Basis:** `data/geography_crosswalk.csv` records `dso_region = "Central East Region (DSO CER,
operated by YSSN)"` for **all eight Durham municipalities**, and the row's own `notes` already
say: *"DSO region covers 7 areas (much larger than York); serves_municipalities scoped to the
onboarded York 9 — **extend if Durham/Simcoe etc. are onboarded** (runbook §2.11)."* Its
`plain_language_summary` already names Durham, and its `notes` quote the body's own inclusive
list verbatim: *"We serve Port Severn · York · Kawartha Lakes · Simcoe · Peterborough ·
Northumberland · **Durham**."*

**Change:** append `Ajax|Brock|Clarington|Oshawa|Pickering|Scugog|Uxbridge|Whitby` to
`serves_municipalities`, and update `last_verified_date`.

⚠ **Flagged rather than asserted:** this edit rests on the crosswalk and the row's own recorded
statement, **not** on a first-party DSO CER page read in this batch. The only in-batch touch is
D204's route line (*"Contact Developmental Services Ontario at 1-855-277-2121"*), which is weak.
If the merge wants a first-party read before extending a DSO catchment, this one should wait.

**Not proposed:** the same question arises for `loc_cnsc_central_east` (Community Networks of
Specialized Care — Central East) and `loc_kinark_central_east`, both of which are Simcoe-scoped
today. **No evidence for either reaching Durham appears anywhere in this batch**, so no edit is
proposed for them and their absence should not be read as a verified absence.

---

## EDIT 4 — `prog_access2` cross-reference (notes only, no field change)

**Target:** `data/programs.csv` → `prog_access2`
Add to `notes`: the Access 2 Card has **two distinct Durham uses**, both authored this batch —
the **Municipality of Clarington** formally accepts it for free support-person admission at its
recreation facilities (`prog_durham_clarington_support_person_admission`), and the **City of
Oshawa** accepts it as one of five disability proofs for automatic enrolment in R.A.M.P.
(`prog_durham_oshawa_ramp`). No other field changes.

---

## Candidates surfaced and verified during this batch but NOT authored

These are not EDITs. Each was verified first-party by a Durham verifier, is quoted here so the
work is not lost, and each was explicitly flagged as **outside the batch's own row set**. They
are recorded in the `notes` of the closest authored row and listed here for the orchestrator.

1. ⭐⭐ **Region of Durham Adult Day Programs — Beaverton and Port Perry, $23/day.** The single
   highest-value northern find in the batch, and it **corrects the §DURHAM addendum's own worked
   example**. durham.ca publishes, verbatim: *"The Regional Municipality of Durham runs **three
   Adult Day Programs**… The Lakeview Manor Adult Day Programs, located in **Beaverton and Port
   Perry**, offer integrated programs for adults living with a wide range of physical and
   cognitive abilities"* (Hillsdale Estates' is dementia-specific). **Daily Fee: $23**, including
   a hot lunch and snacks. Eligibility: willing to participate; able to maintain activities of
   daily living with support (bowel/bladder control, transfer with help from one person, minimal
   feeding support); able to participate in a group without compromising safety. Locations and
   hours: **Lakeridge Health Port Perry, 451 Paxton Street — Tue & Thu 9:00–3:00**; **Lakeview
   Manor, 133 Main St, Beaverton — Mon, Wed & Fri 9:00–3:00**; Hillsdale Estates, Oshawa.
   Booking **705-426-7388 ext. 5327**. Two northern, Region-run, funded and cheap. Recorded in
   `loc_durham_ltc`'s notes. **This should be authored as a `programs.csv` row.**
2. **Youth Exceptionalities Camp (13–23 yrs), City of Pickering** — a dedicated disability camp
   reaching to age 23 with a *softer* toileting rule than the inclusion stream: *"Campers must be
   able to manage changing and toileting independently, **unless attending camp with a personal
   support staff**."* Chestnut Hill Developments Recreation Complex, Meeting Room 4. Recorded in
   `prog_durham_pickering_camp_inclusion_support`.
3. **Durham ODSP local office** — Ministry of Children, Community and Social Services, ODSP,
   850 King Street West, Oshawa ON L1J 2L5, main 905.440.1030, toll-free 1.800.722.1196. The repo
   carries no Durham ODSP office. Recorded in `prog_durham_pickering_tax_grant`.
4. **Ajax Snow Removal Assistance Program** (the free/assisted counterpart on the accessibility
   page, distinct from the paid programme authored here): 65+, or *"Unable to do the work due to a
   physical disability, as indicated by a doctor's note"*; *"Applicants will be added to the
   program within **seven days**"*; Operations & Environmental Services 905-683-2951.
5. **Whitby "Sickness or Extreme Poverty" property-tax relief** and Whitby **Inclusion Services**
   — two sibling municipal candidates named on pages read for this batch, neither verified.
6. **Four in-scope sport/recreation bodies from Grandview Kids' community resource page**, one of
   them northern: All Abilities League – Oshawa Kicks Soccer Club · Challenge League Sports ·
   Durham Attack Recreational Volleyball (*"free sitting volleyball drop-in program on Friday
   nights for age 10 and over"*, flynn_lawrence@hotmail.com) · ⭐ **Durham Rowing Club, Port
   Perry — adaptive rowing, a NORTHERN (Scugog) disability sport programme.**
7. **`doht.ca` is substantially family-facing and warrants its own sweep** — Community Resources ·
   Cancer Resources · COPD Community Exercise Clinic · Durham OHT at Home · Elder Care Navigation ·
   External Navigation Supports · Family Supports · Navigation Services · Mental Health and
   Addictions Services · a Durham Care Compass. Several are candidate rows. Recorded in
   `loc_durham_oht`.
8. **Grandview Kids service lines not in this batch:** ASD Diagnostic Hub · Complex Care Program ·
   Hypertonia Clinic · Infant Hearing Program · Orthopaedic Clinic · Service Navigation ·
   SmartStart Hub · Social Work · Therapeutic Recreation · Behaviour Services · OAP Core Clinical
   Services · Ability Acceptance Program.
9. **Seven federally-funded disability-navigation organisations** named on the Region's DTC page —
   Canadian Association of the Deaf · Disability Alliance BC / Disability Alliance Canada ·
   Inclusion Canada · Indigenous Disability Canada · Mood Disorders Society of Canada · Plan
   Institute · Vision Loss Rehabilitation Canada. Free one-to-one help with a DTC form.
10. **North Durham Social Development Council** (a CDCD programme named for north Durham) and
    **COFRD – Conseil des Organismes Francophones de la Région de Durham** (the francophone axis).
11. **A second Lakeridge Indigenous role — "Indigenous Navigator"** — distinct from the DMHS
    outreach worker authored here.
12. **DMHS Family Support Program** is recorded in full inside `loc_dmhs_crisis`'s notes rather
    than authored as its own row; its **Family Education Nights** are drop-in with no intake
    required and are the no-barrier entry point a new caregiver should be told about first.

---

## Phone-ledger items raised by this batch

- Clarington: is the **Access 2 card** acceptance still current policy? It rests on a December
  2024 news post and the string "Access 2" is not on the live accessible-recreation page.
- Oshawa Public Libraries: **what are the Visiting Library Services eligibility criteria?**
  Published as *"Eligibility criteria do apply"* with no detail. (905) 579-6111 ext. 5267.
- Autism Home Base: **what is the current annual family fee?** The $100 figure exists on one
  source (a DDSB partner blurb) and appears nowhere on the organisation's own site. 289-278-3489.
- DWWAP: **is it accepting new registrations?** Its home page says no and its events page
  advertises a running session. 905-430-1665.
- Region of Durham: **what is the per-funeral maximum** for Funerals and Burials? Published
  nowhere — not on durham.ca, not in the budget book, not in any HSSC agenda 2022-12 → 2026-06.
- Pickering: does the **"in receipt of OR qualify for" ODSP** limb of the tax grant actually
  work? The page contradicts itself in adjacent sentences. 905.420.4614.
- DRPS: **do the Autism Registry and the Vulnerable Person Registry share one intake form**, or is
  one page's button a copy-paste error? Both point at the identical coplogic.ca report id.
- Brock Township Public Library: **which branch is the Timothy Findley Branch?** The assistive-
  technology split depends on it and the page never maps the four names it uses.
- VON Durham: **does the PCCT stream have a geographic limitation?** A quoted restriction the
  finder recorded is no longer anywhere on the page.
- Region of Durham recreation card: **905-428-7400 or 905-428-8982?** Two first-party municipal
  pages publish different numbers for the same Region service.

---

## Cross-batch id collisions with `durham_batch2` (checked 2026-08-28)

Four ids collided with the Durham batch-2 authoring agent's output. **One of them was not a
duplicate at all, and I have already broken it; the other three are genuine duplicates and go to
`w1_resolve_collisions.py`.**

### Already resolved by me — `loc_ontario_shores_dual_diagnosis` was TWO DIFFERENT ARMS

Batch 2 authored `loc_ontario_shores_dual_diagnosis` for the **Dual Diagnosis Service (DDS)** —
scoped to **Whitby**, delivered in person. I authored the **Dual Diagnosis OUTREACH** arm —
**virtual, no admission**, and therefore the arm that is actually reachable from Brock, Scugog and
Uxbridge. They also carry different identification cutoffs (DDS's age-12 rule vs the outreach
page's explicit 18), which was itself a correction the verifier made against the pool row.

**Catchment is per-ARM, not per-organisation** — this is that rule in the flesh, and a resolver
that picked one row would delete a real service. **My row's id is now
`loc_ontario_shores_dd_outreach`.** Keep both. Do not merge them field by field.

### For the resolver — three genuine duplicates

| id | batch 1 (this file) | batch 2 | note |
|---|---|---|---|
| `loc_community_care_durham` | notes 2,151 chars; carries the ⚠ northern test — five offices, **no Brock address**, and Meals on Wheels reaching Brock with **hot meals on Wednesdays only** | notes 1,222 chars | batch 1 is more complete and carries the addendum's own ground-truth example |
| `loc_grandview_kids` | notes 1,735 chars | notes 2,181 chars | **batch 2 is more complete** — prefer it, but check it carries the "Grandview Children's Centre" alias and the Ajax-travel caveat |
| `loc_north_house` | notes 1,373 chars; `medium` confidence, Region-sourced only | notes 2,947 chars; `medium` | **batch 2 is more complete** — prefer it. Both agree on `Brock\|Scugog\|Uxbridge` and on the two township-split phone lines, which is reassuring |

Both agents authored these from verified rows holding the same brief, so **default to
completeness, not recency**, per the resolver's own rule — and do not assemble a row from two
authors' halves.

⚠ Also check the **programs** side across the two Durham batches: my ids are all
`prog_durham_*`-prefixed and returned **no collisions** against batch 2's 46 programme rows, but a
real-world duplicate under two different ids (the Ottawa "Snow Go / Snow Go Assist" shape) would
not be caught by an id check. The likeliest candidates are the Region-delivered rows —
child care fee subsidy, RGI/DASH, COHB, SNR, the Infant and Child Development Program, and the
property-tax cluster.
