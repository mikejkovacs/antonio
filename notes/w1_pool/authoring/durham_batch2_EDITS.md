# Durham batch 2 — EDITs, deferrals and cross-batch corrections

**Input:** `notes/w1_pool/authoring/durham_batch2_INPUT.csv`, 79 rows (65 SHIP-WITH-CORRECTION, 14 SHIP-THIN).
**Output:** `durham_batch2_programs.csv` (46 rows) + `durham_batch2_local_resources.csv` (33 rows).

**There are ZERO `EDIT` verdicts in this batch**, so nothing here folds into an existing `data/` row on a
verdict. What follows is (A) corrections that belong to rows another agent is authoring, (B) candidates I
could not author as rows, (C) in-batch duplicates I collapsed, and (D) leads raised for a later pass.

---

## A. Corrections that belong to rows ANOTHER Durham agent is authoring

These are verified corrections with no home in my own output. **Do not drop them** — a correction lost is a
row that ships wrong.

### A1 — Lions Foundation of Canada Dog Guides (my D259; authored by durham batch 1 as D266)

I did **not** author a row, to avoid the measured ~18% duplicate-authoring defect. The corrections must be
applied to whatever row batch 1 produces.

⚠ **The published age/condition table is wrong in the pool and would send a family to apply for something
their child cannot get.** First-party, from `get-a-dog-guide`:

| Programme | Age | Condition gate |
|---|---|---|
| Canine Vision | **14+** | blind or visually impaired |
| Hearing | **16+** | "deaf or hard of hearing and unable to detect important sounds" |
| Service | **14+** | "a physical **or medical** disability" (wider than the pool's "mobility impairment") |
| Seizure Response | **14+**, NOT 10+ | **"intractable epilepsy"** — a diagnostic gate the pool does not carry at all |
| Diabetes Alert | **14+** | **type 1** diabetes; the healthline adds "with hypoglycemic unawareness" |
| Autism Assistance | **3–12** | the pool's one correct band; the 12-year ceiling is the real, non-obvious exclusion |
| Facility Support | n/a | **for professional agencies only, not for families** |

- Seizure Response floor is **14, not 10** — a four-year error.
- Cost: write **"free for qualified applicants"** / "no cost to a successful applicant", not "free".
  The qualification is the gate, not the money.
- Each programme has its **own application path** ("Select a program below to the view the application
  process"), and the organisation publishes an **applicant and client appeals** page.
- ⚠ `dogguides.com/programs/` **404s** — the org moved its programme URLs. Per the standing rule a 404 after a
  relaunch means *moved*, never *ended*; re-derive the child pages.
- Wait times ("often between 4 months – 1.5 years") come from the **index**, not the org — label them.
- Residential training in Oakville for **15–26 days**. From Brock or Beaverton that is a real logistical
  undertaking for a family, and the row should say so rather than "the only cost is getting to Oakville".
- Currency: index record refreshed **28 July 2026**; the organisation's own pages updated **21 August 2026**.

### A2 — Grandview Anesthesia Procedure (GAP) Clinic (my D277; authored by durham batch 1 as D298)

⚠ **Two quotes commonly attributed to the 6 May 2026 launch release are not in it.** Neither "4x", nor
"three times a year", nor "monthly" appears anywhere in that release (full body grepped, count zero). The
**4x** figure comes from the **11 April 2025** announcement. Her title also differs: the launch release says
*"Dr. Carolyn Hunt, Medical Director and Executive Lead, Medical Services at Grandview Kids."*

- Keep the 4x figure if wanted, but **cite the 2025 post** and use the **2026 title**.
- **Drop** "monthly appointments for qualifying children" unless it can be sourced.
- ⭐ Use the launch release's own plain statement instead, which is better than 4x: *"Before the GAP Clinic
  was introduced, Grandview Kids clients requiring anesthesia for Botox injections were referred to
  Lakeridge Health Oshawa and treated in an operating room. The GAP Clinic enables care to be delivered in
  one place, from consultation to delivery. This centralization eliminates the need for hospital visits and
  minimizes stress, anxiety and travel for families."*
- Address confirmed: *"Located within the Medical Services area at Grandview Kids' Ajax-based headquarters,
  The Jerry Coughlan Building"* — 1461 Harwood Avenue North, Ajax. Independently corroborated by an
  unrelated organisation publishing the same building for its own classes.
- Also confirmed: the parent testimony ("up to 16 Botox injections in his legs without sedation every four
  to six months since he was four"), the "first-of-its-kind in Canada" framing, ~$1M donor-funded equipment
  including the anesthesia gas machine, and the CEO's note that the building reached this capability "less
  than 18 months after The Jerry Coughlan Building opened its doors."
- ⏰ Phrase as **"the GAP Clinic opened at Grandview Kids' Ajax headquarters on 6 May 2026"** — never "will
  open", and do not date it from the April 2025 announcement, which was edited in place afterwards to carry
  an "is now OPEN!" banner.
- The **referral route and qualifying criteria are genuinely not published**. A family cannot self-refer from
  the release. Keep that gap visible.
- The GAP Clinic facts are also summarised in `loc_grandview_kids.notes` in my output; if batch 1 authors a
  separate GAP row, reconcile rather than duplicate.

---

## B. Candidates I could not author as rows

### B1 — D219, Fare Alignment and Seamless Transit Act (Schedule 4 of Bill 98)

**Not authored.** It is pending provincial enabling authority, not a program a family applies for and not a
body. There is no Durham Region Transit / Specialized Services row in `data/` to attach it to, and inventing
a `programs` row for unexercised legislation would put a non-existent benefit in front of caregivers.

**Attach this to the DRT / TAP specialized-transit row whenever one is authored:**

- Reported to DRT's Transit Executive Committee on **6 May 2026**. Three powers, verbatim: *"Setting up a
  common fare structure and fare prices, as well as rules for discounts, transfers and related matters"*;
  *"Making regulations to identify new or existing routes as priority routes, set service standards and
  service integration requirements"*; and ⭐ *"Creating a unified trip-booking system approved by the Minister
  and requiring transit systems to provide specialized transportation service to a prescribed distance
  outside their primary service area."*
- ⭐ The Committee's own published position, which is why nothing has changed on the ground: *"TEC fully
  supports efforts to enhance transit ridership across municipal boundaries, but it is critical that the
  province fund all operating, and capital pressures related to their decisions for fares, service
  integration and prescribed service standards, or mandatory trip booking systems. The Province of Ontario
  One Fare Program works because they reimburse transit agencies for all lost fare revenue."*
- ⚠ REQUIRED WORDING: *"as at 22 August 2026 this is enabling authority reported to DRT's Transit Executive
  Committee on 6 May 2026; no regulation setting a common fare structure or a cross-boundary
  specialized-service distance had been made."* **NEVER** "specialized service now extends outside the
  service area", and **never** "TAP has been replaced."
- The cross-boundary specialized-service power is the one that would most change life in the northern three,
  where trips routinely cross into York or Peterborough — which is exactly why it must not be described as in
  force.
- Source: `https://www.durhamregiontransit.com/news/posts/highlights-from-the-may-2026-transit-executive-committee-meeting/`

### B2 — D236, the Grandview Kids per-municipality recreation-funding crosswalk

**Not authored as its own row** — it is a stale document, not an entity, and every dollar figure in it is a
lead rather than a value. Its two durable findings are folded into rows I did author:

- **BROCK HAS NO JUMPSTART CONTACT OF ITS OWN — it is served by the Township of Scugog**, on the same
  905-985-8698 line. Two municipalities, one contact. Folded into `prog_scugog_accessible_recreation.notes`.
  The delegation pattern survives the document's staleness even though the named individual may have moved on.
- The R.A.M.P. free-caregiver-admission clause — *"A caregiver may accompany participants for supportive
  purposes at no additional cost. Caregivers who wish to fully participate in programs or actively use
  facilities are required to pay applicable fees."* — folded into `prog_oshawa_rec_fee_assistance.notes`.
  (The R.A.M.P. row itself belongs to durham batch 1, candidate D184.)
- The Clarington alias **"Membership Access Program (MAP)"** for what the live site now calls the Inclusion
  Membership Discount — folded into `prog_clarington_inclusion_membership_discount.notes`.
- ⚠ The document (`grandviewkids.ca/wp-content/uploads/Recreation-Funding-Info-Sheet-Final-Edit.pdf`) still
  cites **CERB**, uses the **2016** LICO table, and prints Grandview's **former** Oshawa address. Never quote
  a figure from it as current. Its Whitby Access Program figures ($125/$225/$150 per session, 100%/50%
  coverage, "values are updated each year in February") and its Clarington "$300 credit per person" are
  **leads to chase**, not values to ship — and the Whitby and Clarington rows belong to batch 1.

### B3 — D265, "Whitby and Oshawa have no community CVITP tax clinic"

**The absence is NOT verified and is not shipped as one.** The Region does not list clinics by municipality —
it links out to the CRA's "Find a local income tax clinic" tool, which was not re-run. The absence is also
**seasonal by nature** (clinics run Feb–Jun, Mar–Nov, Mar–Dec, Apr–Nov), so a list read in August is not the
list a family sees in March. An absence found out of season is a weak absence.

- **Grain:** a CVITP clinic with a Whitby or Oshawa address, in the CRA clinic finder, for the current filing
  season. **Method:** re-run the CRA finder by postal code. This is the one open action.
- What *was* verified and shipped instead is the Region's **per-municipality ID-clinic map**, authored as
  `loc_north_house` (Uxbridge / Scugog / Brock, year-round) with the John Howard Society (Whitby / Oshawa /
  Clarington, last Monday of each month) and Community Development Council Durham (Ajax / Pickering, every
  Thursday) legs carried in its notes and in `loc_jhs_durham.notes`.

### B4 — Their Opportunity (surfaced by D034 and D125)

**Not authored as a row.** It is a national low-income sport-funding charity with no disability hook, which
puts it on the routing-knowledge side of the disability-relevance rule. Its two decision-relevant facts —
the **$45,000 household income ceiling** and the **mandated Giveback obligation** ("within the 3 months of
receiving funding, each child is mandated to 'pay-it-forward'") — are carried in
`prog_scugog_accessible_recreation.notes`, `prog_durham_challenger_baseball.notes` and
`prog_durham_parasport_legacy_family_grant.notes`. Money with a condition attached should always be presented
with the condition.

---

## C. In-batch duplicates collapsed, and cross-batch merge risks

### C1 — Duplicates inside my own input, authored once

| Collapsed | Into |
|---|---|
| **D173 + D254** — Oak Ridges Hospice, twice | `loc_oak_ridges_hospice` |
| **D217 + D233** — Durham parasport fund, twice | `prog_durham_parasport_opportunities_fund` + `loc_durham_community_foundation` |
| **D108 + D213** — Durham OW Additional Benefits, twice | `prog_durham_ow_additional_benefits` |
| **D171 + D252** — CFSD designation claim + the agency | `loc_cfsd` (designation shipped as **unverified**, see below) |

⚠ **The CFSD French-language designation is deliberately not asserted.** O. Reg. 398/93 could not be read
first-party (ontario.ca serves a JS bot shield; the e-Laws REST endpoint 502'd; CanLII 403'd to both
browser-header curl and WebFetch; an `r.jina.ai` proxy 403'd). The only corroboration is one indirect
web-search synthesis. Following the Niagara precedent — where a "designated" claim not backed by the
regulation was simply wrong — the row ships the **French service** without the **legal designation**, and the
"only one in Durham" half is entirely unevidenced because nothing tested uniqueness.

### C2 — Rows where durham batch 1 holds an adjacent candidate; reconcile at merge

| My row | Batch 1 candidate | Relationship |
|---|---|---|
| `prog_clarington_sensory_support_kits` (D183) | D021 Clarington Library, Museums & Archives | Mine is the kit (a program); theirs is the body. Complementary — link them. |
| `prog_lrcss_safe_hub` (D295) | D099 Lake Ridge Community Support Services | Mine is the S.A.F.E. Hub programme; theirs is the agency body. Add `prog_lrcss_safe_hub` to that body's `administers_programs`. |
| `prog_scugog_accessible_recreation` (D034) | D033 Scugog Inclusion Services | **Genuine overlap risk.** Both describe the Township's accessible-recreation surface. Mine is written as the *brokering* row (Durham rec cards, Child Care Fee Subsidy, Jumpstart, Grade 5 Action Pass, Their Opportunity) and carries the 1 Nov / 1 Feb inclusion deadlines. If batch 1's row carries the same deadlines, merge into one row and keep the deadlines. |
| `loc_ddsb_transition_coordinators` (D153) | D154 DDSB "Life Beyond High School" | **Same page.** Merge into one row rather than shipping two. |
| `prog_oshawa_rec_fee_assistance` (D028, Oshawa leg) | D184 R.A.M.P. | Separate programmes on one policy (SRV-14-01). Mine is the income-tested one; theirs is the disability-keyed one. My notes carry the R.A.M.P. proof routes and the free-caregiver clause so nothing is lost if theirs is thinner. |
| `prog_pickering_youth_exceptionalities_camp` (D012) | D011 Pickering Camp Inclusion Support (1:1) | Distinct. I deliberately did **not** author the inclusion-support row; its terms are summarised in my notes as a cross-reference. |
| `prog_durham_rec_subsidy_streams` (D028, regional leg) | D105 Child Care Fee Subsidy, D177 Ajax recreation | Mine is the Region's voucher/certificate layer; do not fork the Child Care Fee Subsidy again. |
| `loc_ontario_shores_dual_diagnosis` (D130) | D131 Dual Diagnosis Outreach | Two units of one hospital. ⚠ **They publish DIFFERENT identification-age gates — 12 for the inpatient unit, 18 for outreach.** Both rows must carry the discrepancy so a person identified at 15 is routed to outreach rather than turned away. |
| `prog_ccd_*` ×4 + `loc_community_care_durham` (D121, D263) | D271 CCD Community Food Box | Add the Food Box programme id to `loc_community_care_durham.administers_programs` at merge. |

---

## D. Leads raised, not authored (for the orchestrator / a later pass)

Each is first-party-evidenced in this pass and has no row anywhere in Layer 1.

1. ⭐ **Precious Minds Support Services** — the funded, named north-Durham disability provider. Confirmed by
   THREE independent witnesses: the Durham Community Foundation grantee list (*"Fitness Zone Gym Program …
   in partnership with **Curves, Uxbridge**"*, plus an earlier Fitness Zone **Swim** Program), the Durham
   Catholic board's day-programme list, and the §DURHAM addendum. It is the strongest missing northern row.
2. ⭐ **DRPS Autism Registry** (`drps.ca/online-services/online-reporting-and-registries/autism-registry/`) —
   *"a platform for guardians to share information with police about communicating with, attending a
   residence of, or dealing with an emergency involving an individual with Autism."* Not a missing-person
   tool; a how-to-interact tool. (Note: durham batch 1 holds a candidate D246 "Autism Registry" — reconcile.)
3. ⭐ **DDSB Special Education Advisory Committee** as a free, region-wide, open-to-the-public caregiver access
   point — DDSB Education Centre, 400 Taunton Rd. E., Whitby, 6:30 p.m., 1st Thursday of the month, at least
   ten times a school year. Lauren Bliss, Superintendent of Education, 905-666-6371; lisa.wry@ddsb.ca.
   **Plus its six other seated associations**, all Durham disability parent organisations with no row:
   Association for Bright Children · Autism Ontario – Durham Chapter · Durham Down Syndrome Association ·
   Easter Seals Ontario · Learning Disabilities Association of Durham Region · Ontario Parents of Visually
   Impaired Children.
4. ⭐ **Brain Injury Association of Durham Homelessness Prevention Program** — *"helps people who have
   experienced a cognitive disability and are struggling with housing issues."* Squarely disability-hooked.
5. **Grove School Secondary Support Program (17–21)** at Ontario Shores — Ontario Secondary School credits
   earned during treatment, with the DDSB, by **self-referral**. A transition-age education door inside a
   hospital.
6. **School Health Support Services (to 21)** and **Children's In-Home Services (to 18)** — two adjacent
   programmes with two different age ceilings, named on the DDSB transition page. Families get this wrong.
7. **Clarington's translation and ASL service** — *"inclusive customer services in over 240 languages …
   supports American Sign Language (ASL)"*, by toll-free number plus a video-on-demand app and a conferencing
   feature that pulls an interpreter onto a call. (Batch 1 candidate D019 may cover it — reconcile.)
8. **Extreme Clean Program** and **Durham Hoarding Support Services** (Region of Durham housing supports).
9. **Ashley's Legacy for Life** — a hardship fund attached to Sarah's Place, for *"families in crisis and
   families in need"*. Terms, amounts and route unpublished; chase by phone.
10. **LRCSS Caregiver Coffee Club** — a standing low-barrier caregiver programme with a dated event series.
11. **MNO Developmental Services and Support Program** — the *clinical* Métis arm that the ELCC DRC programme
    is not; arguably a stronger row than the one I authored. Plus Métis Early Learning Workshops and Métis
    Healthy Babies Healthy Children.
12. **Clarington Library "Library of Things" — Assistive Technology** entry (sibling of the sensory kits).
13. **Lakeridge Crisis C.A.L.L. Line** (905-666-0483 / 1-800-742-1890, 24/7, 16+, with a mobile crisis team,
    Crisis Beds and Mental Health Safe Beds) and **Distress Centre Durham** (905-430-2522 / 1-800-452-0688).
    (Batch 1 candidates D159/D239 may cover these — reconcile.)
14. **Indigenous Addiction and Mental Health Outreach Worker** — Connie Spencer, 905-439-0268,
    cspencer@lh.ca. A named, reachable person, and directly relevant to the rule that MSIFN services flow by
    member-community rather than by municipality. (Batch 1 candidate D161 may cover it.)
15. From the Pickering FC grants page, all disability-keyed and none carried: **For the Love of a Child**
    (assistive devices not fully covered by ADP or private insurance) · **Easter Seals Recreational Choices
    Funding** (5–18, not attending an Easter Seals camp, up to $250) · **Ontario Federation for Cerebral
    Palsy** assistive-devices and activity funding · **PFC All Abilities Soccer Subsidy** · **Lucas MacIsaac
    Memorial Volunteer Scholarship**. The last two are Durham-local.

---

## E. Phone-ledger items generated by this batch

To `notes/phone_ledger.md`:

1. **Durham Region Social Services** — dial-check the two municipal variants **905-428-8982** (Clarington) and
   **905-428-7400** (Scugog) against the Region's own **905-666-6239**. This is the classic live-but-wrong
   number that no link or status check would ever flag.
2. **Durham Housing Stability Program** — two extensions published for one programme, **ext. 3474** and
   **ext. 1803**, both read first-party. Which one answers?
3. **Whitby Accessibility Improvement Grant** — grant maximum and intake window (both unpublished).
4. **Enhanced Day Program, Pickering** — does its transportation reach north Durham?
5. **Sarah's Place, Whitby** — day-programme fee; service area; Ashley's Legacy for Life terms.
6. **Oak Ridges Hospice** — catchment (289-225-0215). Also: report the **unfilled fax placeholder**
   ("(enter IA fax number)") on their live FAQ.
7. **DRPS Vulnerable Person Registry** — is it free? The page states no fee in either direction.
8. **Scugog Camps** — fees and dates (the listing widget is JS-only and returned an error).
9. **Clarington adapted swim** — current times (not published; "view the swim schedule or call 905-623-3379").
10. **Pinewood Centre** — where the parent and family groups actually meet (no site published).
11. **WindReach Farm** — confirm which of the five index-listed programmes actually run, and their fees.
12. **Rapha RCL, Oshawa** — re-verify by phone before this is used for anyone; corroboration is one index
    backend plus the operator's own marketing site.
13. **Their Opportunity / Sport Durham** — is the Parasport Games Legacy Fund still open, and is $500 current?
    (program@TheirOpportunity.com; the only witness is a second-party soccer-club page.)
14. **North House** — confirm the organisation's own URL and address; only the Region's page was read.
15. **Jouer pour apprendre** — session wall-clock time (the KEyON API's offset and timezone label disagree),
    and re-check the autumn calendar in September (0 events after 1 September is a system-wide publishing lag,
    not a closure — confirmed by testing five other site ids).
