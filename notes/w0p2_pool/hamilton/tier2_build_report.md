# Hamilton — tier-2 build report

**Built 2026-08-20 (session R1). Two files, nothing under `data/` touched, nothing committed.**

- `scripts/add_w0p2_hamilton_tier2_rows.py` — **57 programmes + 17 local resources = 74 new rows**
- `scripts/apply_w0p2_hamilton_tier2_edits.py` — **6 edits** (5 depth, 1 correction) across 5 rows

Both parse, both are idempotent (verified by running each twice against a scratch copy of `data/`),
and `validate_data.py` **PASSES** against the result.

---

## The number that matters

| | tokens |
|---|---:|
| Hamilton slice, tier 1 applied (the real baseline — the brief's 65,840 is stale) | 68,868 |
| **Hamilton slice, tier 2 applied** | **117,362** |
| fail line | 120,000 |
| **headroom left** | **2,638 (2.2%)** |
| served prefix core + slice | 354,431 (prefix warn 360,000) |

**Roughly 655 real tokens per row across 74 rows** — at the low end of the measured 650–800 band,
and that is not an accident.

**The first draft measured 125,484 and was over the line.** It was brought under by three moves,
in this order, and none of them dropped a fact:

1. **The served prose was shortened, not the record.** `notes` is excluded from `COMPACT_FIELDS`
   for both programmes and local resources, so it costs the slice nothing. Every verbatim quote
   that came out of `plain_language_summary` / `diagnosis_gate_notes` /
   `typical_annual_value_notes` is still on the row in `notes`.
2. **Three fields were over the renderer's own truncation caps** and would have been silently cut
   from the served prompt anyway — `prog_rjchc_technology_access_clinic` and
   `prog_osp_west_hamilton` (`diagnosis_gate_notes`, cap 800) and four resource summaries (cap
   400). Fixed at source rather than left to the renderer.
3. **URL fields that were byte-identical duplicates of `overview_url` were cleared** —
   `contact_url` and `amount_url` everywhere, and `eligibility_url` only where the *same* URL was
   already in both `overview_url` and `apply_url`. Every row still carries its overview URL and,
   where it has one, a distinct apply/eligibility URL.

⚠ **The next person to add a Hamilton row has about three rows of room.** Hamilton is now the
deepest slice in the corpus (107 municipal programmes, 56 local orgs) and the amber warning at
>90,000 will be on it permanently. That is worth saying at the gate.

---

## What shipped

**Priority 3 — the two unique categories (2 programmes + 1 provider row)**
`prog_rjchc_technology_access_clinic` (H101, AAC — with the money trap quoted twice on its own
page, the hard pediatric gate, and the fact the pool missed: failing the gate is not a closed
door) · `prog_cschn_ergotherapie` (H234, francophone OT) with `loc_cschn_hamilton` (H131) as its
provider row.

**The hospital layer (6 programmes + 1 resource)** — `prog_rjchc_childrens_dev_rehab` (H102),
`prog_rjchc_infant_parent` (H103), `prog_hhs_audiology_clinic` (H123),
`prog_hhs_adult_wheelchair_seating` (H122), `prog_mch_cymh_outpatient` (H239, **two sites**, the
ext. 44446 correction, and the Hamilton-vs-regional service split), `prog_mch_cymh_day_treatment`
(H240), `loc_stjoes_hearing_clinic` (H125). H124's ADP registrations went to the edits file.

**ASCY's other two provincial programmes (2)** — `prog_central_south_blind_low_vision` and
`prog_central_south_infant_hearing`, each with **its own catchment source** per the H095 rule
(BLV's from `ascy.ca`'s About block, IHP's from its own programme page), and neither sharing Early
Words' Hamilton-only service area.

**Community Living Hamilton (5 programmes)** — `prog_clh_passport_ssah_fund_mgmt` (H204, the 10%
fee **and the cost-fronting sentence**), `prog_clh_respite_charlton` (H207, two streams and two
referral agencies), `prog_clh_in_the_know_on_the_go` (H205), `prog_clh_dragonfly_adventures`
(H206), `prog_clh_employment_services` (H209). H208 went to the edits file.

**Respite, adult day and providers (8 programmes + 5 resources)** — `prog_lynwood_forest_avenue`
(H270), `prog_extend_a_family_buddy` (H280, Buddy ×3 + Host Family), `prog_mishka_twilight_connections`
(H148), `prog_above_and_beyond_adult_day` (H132), `prog_dundas_learning_centre` (H137),
`prog_kemp_adult_day_wellness` (H154), `prog_lawson_dare` (H274), `prog_graceful_abilities_day`
(H233); `loc_sail_special_needs` (H139), `loc_choices_association` (H136), `loc_unique_optimism`
(H138), `loc_adults_in_motion_hamilton` (H133), `loc_beth_tikvah_hamilton` (H200).

**Housing, employment, brain injury (3 programmes + 3 resources)** —
`prog_good_shepherd_nonprofit_homes` (H265), `prog_career_foundation_empowering` (H189),
`prog_goodwill_pathways` (H190); `loc_indwell_hamilton` (H038), `loc_hiro` (H162), `loc_hdiwg`
(H191, **with no WSIB figure of any kind**).

**Mental health (10 programmes + 3 resources)** — `prog_osp_west_hamilton` (H118, exclusion list
included), `prog_coast_hamilton` (H119, caveat included), `prog_homes_for_special_care_scis`
(H120), `prog_cmha_community_enrichment` / `prog_cmha_baldwin_housing` /
`prog_cmha_mh_justice_housing` / `prog_cmha_mh_court_support` (H164), `prog_barrett_centre_crisis`
(H167), `prog_pcmh_hamilton_peer_support` (H169), `prog_rainbows_end_work` (H170);
`loc_cmha_hamilton` (H164), `loc_intac_hamilton` (H163), `loc_hpfs` (H165, medium).

**Sensory, conditions, recreation, transport, Indigenous (18 programmes + 4 resources)** —
`prog_cnib_dbcs_intervenor_hamilton` (H155), `prog_vlrc_hamilton` (H156 + H130 folded in),
`prog_cnib_card` (H157), `prog_mohawk_deaf_empowerment` (H159), `prog_dsah_owls` (H178),
`prog_dsah_club_gain` (H176), `prog_hamilton_challenger_sports` (H171),
`prog_tead_therapeutic_riding` (H174), `prog_saltfleet_all_abilities_soccer` (H175),
`prog_macwheelers_pace` (H179), `prog_rhyc_able_sail` (H180), `prog_swam_hamilton` (H181),
`prog_tetra_hamilton_halton` (H184), `prog_cancer_assist_equipment_loans` (H185),
`prog_ancaster_assisted_driving` (H192), `prog_dundas_assisted_transport` (H193),
`prog_glanbrook_assisted_transport` (H195, **both corrections**), `prog_ddn_healthy_living_fasd`
(H199), `prog_ddn_wheels_for_seniors` (H275); `loc_chs_hamilton` (H127), `loc_chha_hamilton`
(H158), `loc_hbia` (H161), `loc_dsah` (H177).

**Pulled back off the shelf and re-authored (2)** — `prog_arep_hamilton` (E4, with both caveats:
the garbled Eligibility field and the absent Hamilton address) and `prog_ancaster_cs_meals`
(H257 + H258 as one row).

**Edits (6)** — `loc_rjchc` (H124), `loc_dsohnr` (H136's by-product),
`prog_special_needs_resourcing` + `loc_community_living_hamilton` (H208),
`loc_lawson_ministries` (H274 — this one also fills the **empty served `address` and `phone`
fields**), `loc_autism_ontario` (H210, a correction — see below).

### Dated and time-sensitive facts, written true in both windows

| row | fact | how it is written | refresh trigger |
|---|---|---|---|
| `prog_ancaster_cs_meals` | the page's *"Beginning the week of August 17, 2026, frozen meals will be ordered two week in advance"* — **that week has begun** | "as of the week of 17 August 2026, Ancaster frozen meals are ordered two weeks in advance" | confirm the page's own wording catches up |
| `prog_clh_dragonfly_adventures` | 2026 registration open, last posted week 24–28 August | an annual summer week-long programme; no "Registration is OPEN" as a standing fact | 2026-08-28, then each spring |
| `prog_rhyc_able_sail` | 2026 season closes 22 August, two days after verification | the fees/structure are the published 2026 set; next window spring 2027 | spring 2027 |
| `loc_unique_optimism` | Trailblazers Fall 2026 sold out before it started; TGIF "Check back in 2027!" | the programme runs, the fall block is closed; TGIF is **not** a live stream | Jan 2027 for TGIF; each season for prices |
| `prog_swam_hamilton` | only a **Winter 2026** registration link is posted | capacity follows the McMaster academic year; the posted link may be stale | a new link should appear in September |
| `prog_saltfleet_all_abilities_soccer` | outdoor season Jun–Aug 2026 ending; indoor posts in autumn | two seasons, not one | each September and spring |
| `prog_hamilton_challenger_sports` | fees are Red Book-dated 2026-02-25 | do not describe the 2026 season as confirmed | next pass |

---

## What did **not** ship, and why

| item | why |
|---|---|
| **`H197` HRIC "FASD and Nutrition Program"** | **Recorded as a verified absence — see the section below.** |
| `H135` Bloom Adult Day Program | BACKLOG: fails dated currency by a wide margin; `confidence: low` does not ship. |
| `H191` WSIB figures | Do-not-ship hold honoured. The **organisation** ships as `loc_hdiwg`; the age-65 cut-off and Loss of Earnings figures from its own 2026-04-13 post do **not**, in any form. An advocacy group reporting a ministerial announcement is not the government's dated source. |
| `H198` HRIC Indigenous Community Mental Health | REJECT as its own row (ancestry gate + age floor, no condition named). It is depth inside `loc_hric`, which shipped in tier 1. |
| `H146b` AbleLiving / Bethany Residence | A **Halton** edit. Handed over below. |
| §P's 4 register items, the 10 PHONE verdicts, §L's 37 backlog candidates | Held out per the brief. |
| `H147`, `H281`, `H236`, `E1` | Already SHIPPED in tier 1 — confirmed present in `data/` before writing (`loc_rygiel_supports`, `loc_larche_hamilton`, `loc_banyan`, `loc_sciontario_hamilton`) and not re-authored. |
| A second `BUILD-RESOURCE` for Good Shepherd Non-Profit Homes | The spec offered it as optional ("if the build wants the operator carried in its own right"). Declined for slice budget; the programme row names Good Shepherd Centres as its administering body and carries the full contact block. |
| `H219`-style CHC coverage | Compass Community Health and the CHC category generally — the shelf's own structural finding says this wants a `layer1-census` pass, not one-off rows. Not attempted. |

---

## `H197` — Hamilton Regional Indian Centre: a **verified absence**, recorded

The two halves of the spec disagree and the brief rules that §A's own-site grep governs. Both
sides, quoted:

- **§D (BUILD-PROGRAM):** *"The only FASD-specific service in the entire Red Book index."*
  In-population leg: *"Indigenous pregnant women and their young children and families."* — with
  the note that *"FASD is named in the programme title"*. The title is the Red Book record's.
- **§A (correction):** *"FASD programme — NOT FOUND. The string `FASD` and the phrase `fetal
  alcohol` appear **nowhere** on hric.ca (I grepped the raw HTML of the home,
  supports-and-services, children-and-families, health-and-wellness and contact pages). What the
  site actually carries is the **Canada Prenatal Nutrition Program (CPNP)** … That is prenatal
  nutrition, not FASD. **Do not ship an HRIC FASD programme row on a Red Book record alone.**"*

**Reconciliation.** The disability hook §D relied on was the word "FASD" in a directory-supplied
title. The organisation's own site does not use it anywhere. What exists under its own name is the
**Canada Prenatal Nutrition Program** — *"culturally appropriate information for the purpose of
improving pregnant mothers' and fathers' knowledge in areas including: nutrition; healthy
lifestyle; preparation of labour and delivery…"*, `cpnp@hric.ca`, ext. 227. **That programme has
no disability hook at all**, so under the disability-relevance inclusion rule it is routing
knowledge, not a Layer 1 row. It is therefore neither authored under the false name nor authored
under the true one.

**Recorded as a verified absence: there is no FASD programme at the Hamilton Regional Indian
Centre.** Hamilton's Indigenous FASD route is `prog_ddn_healthy_living_fasd` at De dwa da dehs
nye>s, which names FASD on its own site and reaches *"children and youth affected by this
disorder, those at risk, as well as parents and caregivers"* — and which shipped. The CPNP
contact is worth a line inside `loc_hric` at a later pass; it was not added here because `loc_hric`
already enumerates CPNP in its programme list.

---

## HAND TO HALTON

**`H146b` — AbleLiving, Bethany Residence.** A `DEPTH-EDIT prog_halton_housing_related_supports`,
not a Hamilton row. Our Halton row currently says only *"Publicly named sites: Bethany Residence
(AbleLiving/Thrive Group, 127 beds, Burlington, 905-335-3463) and Millhouse Resthome (12 beds,
all-male, Acton)."*

AbleLiving's own `/programs/` page, **200 LOADED-OK 2026-08-20**, says verbatim:

> "Bethany Residence — Located in Burlington, Bethany Residence is owned by the Halton Region and
> operated by AbleLiving Services. Admission to Bethany Residence is coordinated with the Halton
> Region and clients have access to a visiting Psychiatrist and General Physician to support their
> mental health needs. Bethany offers shared bedroom accommodation with all meals included as well
> as life skills, recreation and housekeeping supports in a large congregate setting. Personal
> support services are coordinated by Ontario Health at Home."

**Four facts the Halton row does not carry**, and no contradiction — a clean depth edit:
1. **The ownership/operation split** — owned by Halton Region, operated by AbleLiving, and
   **admission is coordinated with the Region**, not with the operator.
2. **A visiting psychiatrist and general physician** attend, for residents' mental health needs.
3. **Shared bedroom accommodation with all meals included**, plus life skills, recreation and
   housekeeping, in a large congregate setting.
4. **Personal support hours come through Ontario Health atHome**, not from the operator — so a
   family negotiating PSW hours is negotiating with a different body than the landlord.

The provider row `loc_ableliving_services` already exists (shipped in Hamilton tier 1) and its
catchment note already flags that AbleLiving's real service area includes Burlington.

---

## Contradictions resolved, with both sides quoted

**1. `H131` CSCHN — REJECT (spec) vs BUILD-RESOURCE (shelf).**
- Spec §B: *"Verdict: `REJECT — out of population at the organisation level; ship the programme
  instead (H234).`… **the organisation's gate is language, not disability**"*, resting on
  *"Eligibility / Target Population: **Varies per program**"*.
- Shelf §Priority 3: *"`H131` `H234` … `BUILD-RESOURCE` + `BUILD-PROGRAM`"*.

**Resolved by shipping both, the way this batch already resolved the identical shape at HART
Hub** (`H276` rejected as a programme; the agency shipped as `loc_hamilton_urban_core_chc`). The
**programme** carries the disability hook and is the Layer 1 row; the **organisation** ships only
as a prerequisite provider row so the programme does not hang off a body the answer cannot
describe — the same rule that produced `loc_ableliving_services` and `loc_von_hamilton` in tier 1.
`loc_cschn_hamilton`'s own notes say in terms that it is not a disability programme and must not
be offered as one.

**2. `H125` St. Joseph's Hearing Aid Clinic — BUILD-PROGRAM (shelf) vs BUILD-RESOURCE (spec).**
Spec: *"**Verdict: `BUILD-RESOURCE`** (a second hospital-based hearing route), at reduced
confidence, with the currency gap named"*, and *"no eligibility prose exists — the registry is a
directory"*. Shelf table: *"ADP hearing authoriser | `BUILD-PROGRAM`"*. **Authored as a resource**
— a row with no eligibility prose, no catchment and no own-site page cannot be a programme.
Confidence `medium`, with all three weaknesses written onto the row.

**3. `H133` Adults in Motion — BUILD-PROGRAM (shelf) vs BUILD-RESOURCE (spec).**
Spec: *"**Verdict: BUILD-RESOURCE** (`loc_adults_in_motion_hamilton`). Sibling row to the carried
`loc_adults_in_motion_oakville`… Build it the same shape as Oakville — a `service_provider`
resource row — not as a programme row, **or the two siblings will not read as siblings**."*
Shelf table lists it among `BUILD-PROGRAM`. **Authored as a resource**, per the spec's reasoning.

**4. `H210` Autism Ontario — a new row (spec/shelf) vs a row that already exists.**
Spec: *"Verdict: `BUILD-RESOURCE`. Moved from `NEEDS-VERIFICATION` → `BUILD-RESOURCE`."* But
`loc_autism_ontario` is already live in `data/local_resources.csv` (verified 2026-06-02) as the
province-wide organisation row, so a Hamilton row would duplicate it. **Converted to a
CORRECTION-EDIT**, and the correction is worth more than the row would have been:
- **Our side**, `loc_autism_ontario` notes, verbatim: *"Hamilton is in the **Central West**
  Region."*
- **Their side**, first-party, loaded 2026-08-20: five Hamilton events published under Autism
  Ontario's own region–city naming, each prefixed *"**South** – Hamilton –"*.

The same edit carries the first-party South Region contact (`vanessa@autismontario.com`;
`melanie@autismontario.com` for French), the never-store note on the retired `/chapters/` scheme,
and the flag that the OAP numbers on the service-navigation page belong to AccessOAP and the
Central Resource Team rather than to Autism Ontario.

**5. `H164` CMHA Hamilton — "six programmes" vs what actually earns a row.** The spec's own
recommendation was followed rather than re-derived: **1 organisation row + 4 programme rows + 2
depth items**. Peer Support Drop-In (*"Open to all facing mental health challenges."*) and the
Evening Social Recreation Rehabilitation Program (*"Program is designed for consumers of mental
health services."*) have no gate, no separate door and no separate number, so they live inside
`loc_cmha_hamilton`.

**6. The brief's slice baseline.** Brief: *"Hamilton's slice is 65,840 real tokens today."*
Measured with tier 1 applied: **68,868**. The 3,028-token difference is the reason the first draft
came in over and is recorded in the add script's docstring.

---

## Phone-only facts and open phone questions found while building

**Do not merge these into `notes/phone_ledger.md` from here — listed for the coordinator.**
Ranked, highest value first.

1. **`loc_indwell_hamilton` (H038) — 905-529-0454.** *"Which Hamilton organisation holds the
   by-name list you draw tenants from, and how does a family get their relative onto it?"* Indwell
   names the mechanism but not the Hamilton partner; the partner lives inside a JS chatbot that a
   fetch cannot read. **This is the top-ranked rider in the whole Hamilton batch — roughly 145
   units of supportive housing turn on it.** Same call: *are rents at the seven non-Access-to-
   Housing buildings RGI, below-market, or market?* (No rent figure is published anywhere.)
2. **`loc_sail_special_needs` (H139) — 905-979-0307.** *"What do you charge for in-home respite
   per hour, for an overnight at the Support Home, and for a day-programme day — and what is your
   fee for Passport brokerage?"* S.A.I.L. publishes **no price for anything**; its own store
   returns "No results found". Until this is answered the row must say "no published rates" in
   plain words. The brokerage answer also completes Hamilton's three-way Passport fund-management
   fee comparison, of which **only Community Living Hamilton's 10% is published**.
3. **`prog_clh_respite_charlton` (H207) — 905-528-0281.** *"What is the hourly / per-day /
   per-overnight fee-for-service rate for adult respite, and for child and youth respite?"* Both
   streams are advertised as fee-for-service for Passport and SSAH holders and **neither rate is
   published**.
4. **`prog_mch_cymh_outpatient` (H239) — 905-521-2100 ext. 77621.** *"Can a parent refer directly,
   or does the referral have to come from a physician or from Contact Hamilton?"* The page names
   two referral forms and **never states who may refer**. Neither "self-referral" nor "physician
   referral" is written on the row, because neither is evidenced.
5. **`prog_mch_cymh_day_treatment` (H240) — same question**, or ext. 72831. Also unstated there.
6. **`loc_beth_tikvah_hamilton` (H200) — 905-523-0411 ext. 308 (Chris Barone) or ext. 311 (Anna
   Fischer).** *"What do you charge to administer Passport funding?"* No fee is published, and this
   is the second of the three Hamilton fund managers.
7. **`prog_barrett_centre_crisis` (H167) — 905.529.4343.** Confirm first-party the overnight
   self-care requirement, which today is **directory-sourced only**: *"People who stay overnight at
   Barrett Centre must be able to physically care for themselves or have supports in place."* Good
   Shepherd's own page does not state it, and it is material for our population.
8. **`prog_rjchc_childrens_dev_rehab` (H102) and `prog_clh_employment_services` (H209) — cost is
   not stated on either page.** Neither row says "free". Fold H102 into the same call as the
   SmartStart Hub cost question already on the ledger.
9. **`prog_hamilton_challenger_sports` (H171) — hcba.connect@outlook.com (no phone published).**
   *"Is Challenger an affiliated minor-sport league for the City's Recreation Assistance Program?"*
   `prog_hamilton_rap`'s 50%/$100 cap language is affiliation-dependent and nothing establishes it.
10. **`prog_arep_hamilton` (E4) — 1-800-321-1433 ext 3307.** *"Is there a physical Hamilton site,
    or is this virtual/outreach only?"* The record has **no Address field at all**. Worth a
    "Suggest an Update" to hnhbhealthline on the same visit, because the record's Eligibility field
    contains the French translation of its Application field.

**Refresh triggers rather than phone questions**, recorded on their rows: `loc_stjoes_hearing_clinic`
(find an own-site Audiology page on `stjoes.ca` and re-anchor — it ships on a registry alone),
`loc_chs_hamilton` (currency is **inherited, not re-verified** — re-load `chs.ca/counselling`),
`loc_hpfs` (no first-party dated artifact exists; the site still claims accountability to the
dissolved HNHB LHIN).

---

## Leads found while building, recorded so they are not re-derived

- **The Salvation Army Lawson Ministries' own service menu was never walked** — Camp Smores N'
  Snores, Commuting Confidently, **CPS Adult Day Services**, Fee For Service, the Paparella
  Innovative Art Program, Residential Supports, S.A.F.E. Hub, **SIL – Supported Independent
  Living**, Spiritual Care. At least four candidate rows at an organisation Layer 1 already
  carries. (Recorded on the `loc_lawson_ministries` edit.)
- **Assertive Community Treatment for Hamilton is a genuine hole.** St. Joe's SCIS page enumerates
  Hamilton ACTT1 and ACTT2 (both "serving City of Hamilton"), the Family Education Program for
  Schizophrenia, the Community Treatment Order Program, TOPSS, and more. None is in Layer 1.
- **The Community Mental Health Promotion Program (CMHPP) – City of Hamilton** is one of IntAc's
  three provider agencies and is in no Layer 1 row.
- **Three more disability-relevant Goodwill Hamilton programmes** sit on the same page as Pathways:
  **ODSP Caseworker Support** (an explicit 16–65 disability gate — exactly our population band),
  **T.E.A.M.**, and Better Jobs Ontario with its disability-related-supports funding.
- **MCRRT** (Mobile Crisis Rapid Response Team) is a distinct service from COAST — marked cruiser,
  911-dispatched — and is uncarried. Flagged on `prog_coast_hamilton`, deliberately not merged.
- **Easter Seals' Recreational Choices Program** carries a hard annual deadline — *"Application
  must be received by July 1st each year"* — and is uncarried. Recorded on
  `prog_rjchc_childrens_dev_rehab`, which is where it was found.
- **Blocks recorded as blocks, not absences:** Red Book nodes 27911, 27921, records HAM1174 and
  HAM0101 (CMHA, 403 to every fetch) and node 18146 (Autism Ontario South Region, 403). None is a
  verified absence.

---

## Handling notes for the coordinator

- Run order: `add_w0p2_hamilton_tier2_rows.py` **then** `apply_w0p2_hamilton_tier2_edits.py`, then
  `scripts/regenerate_artifacts.sh` as the final step. Neither script was run against the repo's
  `data/`; both were exercised against a scratch copy only.
- The edits file uses its own marker string (`W0P2 HAMILTON TIER 2 (2026-08-20):`), distinct from
  tier 1's, so both files stay independently idempotent and tier 1's notes are untouched.
- `apply_w0p2_hamilton_tier2_edits.py` is the only one of the two that changes a **served** field:
  it fills `loc_lawson_ministries`' empty `address` and `phone`. Everything else it writes goes to
  `notes`, which is store-only.
