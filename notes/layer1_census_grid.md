# Layer 1 — Landscape Census Grid (Phase 2.5b)

**Status:** v0 — 2026-06-22. Built by `layer1-census` during the Phase 2.5b conviction sweep. This is the
**maintained census artifact** (the coverage grid + triangulation + gap list). Pure analysis — **no golden
gate** (adding the gap programs via deep-dive IS gated; that batches into Phase 3). Governed by
`plan_action_source_coverage.md` + [[layer1-comprehensiveness-model]].

**Completion state:** the **no-browser** census is done here — grid built, triangulated against the
independent maps already mined into `notes/` (Planning Network / Compass), beta logs, and a breadth-critic
expert sweep (provincial candidates WebFetch-verified). **PENDING (owner-in-the-loop, Chrome-MCP):** the
federal **canada.ca Benefits Finder** + federal disability-pages triangulation (canada.ca 403s WebFetch —
[[chrome-mcp-for-canada-ca]]). Two federal candidates are parked for that block (below).

Current set: **95 programs** — 18 federal · 28 provincial (ON) · 49 local (Hamilton, Toronto, Peel, Halton, York).

---

## 1. Coverage grid (category × jurisdiction × life-stage)

Cells list the program_id(s) we carry. **`— (gap?)`** = an empty/thin cell a caseworker would expect served.
Life-stage noted as C(child <18) / T(16–18 transition) / A(adult 18–64). 65+ is out of V1 scope.

| Category | Federal | Provincial (ON) | Local | Gap flag |
|---|---|---|---|---|
| **Income support / replacement** | cdb (A), cdb_child (C), cpp_d (A), ei_fcb_child (C), ei_fcb_adult (A) | odsp (A), acsd (C), ow (A) | hamilton_rcf_subsidy, property-tax-relief (Ham/Tor) | — solid |
| **Tax credits / deductions** | dtc, ccc, metc, hatc, dsd, gst_smv, cwb_disability | — | property-tax deferral/relief | ⚠ **Refundable Medical Expense Supplement (fed) — MISSING**; no distinct ON disability tax credit (flows through DTC — OK) |
| **Drug** | (cdcp = dental; pharmacare national nascent) | odb, trillium_drug, ohip_plus | — | — solid (provincial-anchored) |
| **Dental** | cdcp | healthy_smiles (C) | toronto_public_health_dental | — solid |
| **Vision** | — | (bundled in ODSP/OHIP eye exams) | — | ⚠ thin — no standalone vision benefit row (ADP covers some devices); likely OK (bundled) |
| **Medical equipment & devices** | csg_services (students) | adp, sea (school) | — | — solid (ADP anchors) |
| **Respite** | (ei_fcb = caregiver leave, adjacent) | ssah (C), enhanced_respite/MFTD (C), passport_baseline/full (A), march_break_reimbursement (C) | — | — solid |
| **Housing / RGI** | — | (cohb is fed-prov, modeled local) | access-to-housing ×5 regions, cohb, housing-stabilization-fund, york_housing_stability | — solid (local-anchored) |
| **Transit (specialized + fare)** | — | accessible_parking_permit | full set ×5 regions (DARTS, TransHelp, Wheel-Trans, SPLIT, York mobility, fare-assist/scrip) | — solid |
| **Recreation** | — | — | full set ×5 regions (RAP, ActiveAssist, Welcome Policy, PLAY, etc.) | — solid |
| **Education / school** | csg_disability, csg_services | iep, sea, bswd | — | — solid (school-therapy = service, see early-childhood gap) |
| **Employment** | cwb_disability, csg | odsp_employment | — | ◻ thin — only ODSP-ES; Employment Ontario / ODEN out (generic/provider). Acceptable |
| **Legal-financial (trusts/POA)** | qdt, lbt, rdsp | henson_trust, inheritance_trust, sda_legal | — | — solid |
| **Developmental-services gateway** | — | dso, residential_supports, apsw, passport_*, oap_* | (CTCs as local_resources) | — solid for ADULT; ⚠ **CHILD early-intervention front-door MISSING** (see gap cluster) |
| **Home & vehicle modification** | hatc, gst_smv | hvmp | hamilton_ontario_renovates_pwd | — solid |
| **Home care** | — | fmhc, enhanced_respite | (Ontario Health atHome as local_resources) | ◻ OHaH mainstream PSW/nursing = service-delivery org, modeled as local_resource not program-row — acceptable |
| **Early-childhood developmental (0–6)** | — | **— GAP CLUSTER** (see §3.2) | (ErinoakKids/Surrey/Holland Bloorview/CTN deliver, modeled as local_resources) | 🔴 **MISSING program rows** — Infant Hearing, Blind-Low Vision EI, Preschool Speech-Language, ICDP |
| **Special-diet / medical-need top-ups** | — | **— GAP** (Special Diet Allowance) | — | 🔴 **MISSING** — SDA ($250/mo, ODSP+OW, medical-gated) |

---

## 2. Triangulation results (independent maps)

| Source | Status | Result |
|---|---|---|
| **Planning Network teardown** (`planning_network_teardown.md` §B2) | ✅ done (no-browser) | "Program coverage is otherwise **complete**." One program-row candidate: **Independent Facilitation** (Passport-fundable, source via OIFN). Already owner-confirmed into queue. |
| **Disability Benefits Compass** (Prosper Canada) | ✅ via PN teardown | Confirmed all 5 core income benefits present (DTC, CPP-D, RDSP, CDB, ODSP). No new program. |
| **Beta-conversation logs** (`usage_review_2026-06-16.md`, `user_feedback/`) | ✅ reviewed | No program users named that we lack (dominant shape = newly-diagnosed orientation, not a missing-program signal). |
| **Breadth-critic expert sweep** (this session) | ✅ done (provincial WebFetch-verified) | Surfaced the **early-childhood cluster** + **Special Diet Allowance** + 2 federal candidates. See §3. |
| **canada.ca disability hub + CRA "Persons with disabilities" page** | ✅ done (Chrome-MCP, 2026-06-22) | Diffed both **canonical federal enumeration pages** against our 18 federal rows. All carried programs confirmed present. Surfaced **5 new federal candidates** (§3.3). *(Method note: the disability hub literally enumerates the complete federal disability-benefit set + the CRA page enumerates the complete tax-side set — higher-signal than the personalized Benefits Finder questionnaire, which filters by answers. Used the canonical lists; Benefits Finder questionnaire not separately run — its federal outputs are a subset of these two pages.)* |
| **ontario.ca / MCCSS / AccessOAP lists** | ◻ partial | Children's-special-needs page WebFetch-verified the early-childhood cluster; a full MCCSS list pass remains optional. |

---

## 3. Gap list (triaged)

> **Owner triage (2026-06-22):** **both gaps come IN as program rows** — SDA as its own program row; the
> early-childhood cluster as program rows. All deep-dived; served rows batch into the Phase 3 golden gate.
> Served findings held as an **exact-content queue** in `phase2.5_validation_findings.md` (not a staging branch).

### 3.1 IN-SCOPE → deep-dive (provincial, confirmed real & disability-relevant)

1. **Special Diet Allowance (SDA)** — ODSP + Ontario Works add-on; up to **$250/mo per benefit-unit member**;
   medical-condition-gated via the Special Diets Schedule; own form (3111E) + policy directives (ODSP 6.4 /
   OW 6.6). HIGH salience (a top "what else can I get" benefit). **Representation TBD:** standalone program row
   vs. `program_interactions`/`fund_spend_catalog` under ODSP+OW. Verified: ontario.ca directives.
2. **Early-childhood developmental cluster** (MCCSS Children's Special Needs; province-wide, locally delivered;
   front-door for 0–6 / birth–school-entry; free, no referral). All confirmed real on ontario.ca:
   - **Infant Hearing Program (IHP)** — screening + language-development services, birth–age 6/school entry.
   - **Blind-Low Vision Early Intervention Program (BLV)** — 0–school entry.
   - **Preschool Speech and Language Program (PSL)** — birth–school start.
   - **Infant and Child Development Program (ICDP)** — early intervention for developmental delay (eligibility
     detail to confirm at deep-dive).
   - *(possible wrapper:* **Coordinated Service Planning / Complex Special Needs** — the coordination service
     for kids with multiple/complex needs; confirm whether program-row or routing knowledge.)*
   These fill the **child developmental-gateway** cell, which today only has adult DSO. Our CTCs (ErinoakKids,
   Surrey Place, Holland Bloorview, CTN) are modeled as *providers* (local_resources) but the *programs* aren't
   rows. **Strong gap.**

### 3.2 Already queued (don't re-discover)

- **Independent Facilitation** — PN-teardown candidate, owner-confirmed; source via OIFN. (Phase 2 queue.)
- **Mandatory Special Necessities** (ODSP — medical transport / diabetic / surgical / incontinence supplies) —
  already in `phase2.5_validation_findings.md` (ODSP deep-dive). Decide program-interactions vs fund_spend home.

### 3.3 IN-SCOPE → deep-dive (federal, confirmed via canonical canada.ca/CRA pages 2026-06-22)

3. **CPP Children's Benefit** — monthly payment for a dependent child (under 18, or 18–25 in full-time
   school) of a **CPP-D** recipient. Meaningful $, disability-linked via the parent's CPP-D. **IN — strong**
   (families with a CPP-D parent routinely miss it). Source: canada.ca disability hub.
4. **Refundable Medical Expense Supplement** — refundable credit on the tax return for modest-income
   individuals with medical/disability expenses (distinct from the non-refundable METC we carry). **IN —
   strong** (refundable = real cash for low-income disabled workers). Source: CRA PWD page.
5. **Excise Gasoline Tax Refund** — refund of part of the federal excise tax on gasoline for individuals with
   a **permanent mobility impairment that cannot safely use public transit**. Disability-SPECIFIC. Small $ but
   clearly belongs (front-and-centre on the federal disability hub). **IN.** Source: canada.ca disability hub.
6. **Multigenerational Home Renovation Tax Credit (MHRTC)** — *refundable*, up to **$7,500**, for building a
   self-contained secondary unit for a **DTC-eligible adult** (or senior). Home-modification-adjacent (sits
   beside HATC/HVMP). **IN-thin** (real refundable money; model thin-where-real). Source: CRA PWD page.
7. **Home Buyers' Amount** — non-refundable credit; the **DTC waives the first-time-buyer requirement**, so a
   DTC-eligible person (or someone buying for a DTC-eligible relative) can claim it. **IN-thin** (DTC-cluster
   companion; deep-dive decides row vs DTC-interaction note). Source: CRA PWD page.

### 3.4 OUT / judgment-call (recorded so we don't re-litigate)

- **Northern Health Travel Grant** — real, but Northern-resident-focused (100km+ to specialist); our V1 regions
  are southern. **Out for V1** (revisit if a northern region onboards). Low caregiver hit-rate.
- **Easter Seals Ontario** — non-gov charity (equipment/incontinence/camp funding for kids with physical
  disabilities). Disability-specific but **non-gov, self-administered** → per [[disability-relevance-inclusion-rule]]
  + [[reliability-over-polish]], **out as a program row**; candidate as a `local_resources` referral only.
- **Family Caregiver Leave (Ontario ESA)** — job-protected *unpaid* leave (8 wks). Legal protection, not a
  benefit/money. **Out as a program row**; could be routing knowledge. Thin.
- **OAP sub-streams** (Entry to School, Urgent Response Services, Caregiver-mediated) — these are *depth* within
  OAP, not breadth. → handle in the OAP **deep-dive**, not as new census rows.
- **Employment Ontario / ODEN** — generic/provider-layer, not a disability benefit row. Out.
- **Home Buyers' Plan (HBP)** — an RRSP-withdrawal *mechanism* (withdraw for a related disabled person's home),
  not a benefit/payment. **Out as a program row**; routing knowledge at most. Thin/niche.
- **Canada Groceries & Essentials Benefit · Canada Child Benefit** — generic low/modest-income or all-children
  payments with **no disability hook** (the disability-gated child payment we carry is CDB-child). **Out** per
  [[disability-relevance-inclusion-rule]]. *(CCB is the gateway CDB-child rides on — keep as interaction knowledge.)*
- **Veterans disability benefits** — out of V1 scope (distinct population/system).
- **BC home renovation tax credit for seniors & PWD** — BC-only; out of [[v1-ontario-only-scope]].

---

## 4. Census exit-criterion status

- [x] Coverage grid built (category × jurisdiction × life-stage).
- [x] Triangulated vs Planning Network / Compass / beta logs / breadth-critic (no-browser).
- [x] **Triangulated vs canonical canada.ca disability hub + CRA PWD page** (Chrome-MCP, 2026-06-22).
- [x] Gap list produced + triaged (in/out with reasons).

**✅ CENSUS COMPLETE (2026-06-22).** All triangulation sources diffed. **Net new in-scope programs to
deep-dive: ~10–11** —
- *Provincial:* Special Diet Allowance; early-childhood cluster (Infant Hearing, Blind-Low Vision EI,
  Preschool Speech-Language, ICDP; +possible Coordinated Service Planning).
- *Federal:* CPP Children's Benefit, Refundable Medical Expense Supplement, Excise Gasoline Tax Refund,
  MHRTC (thin), Home Buyers' Amount (thin).
- *Already queued:* Independent Facilitation; Mandatory Special Necessities.

These feed `layer1-program-deepdive`; their program rows are **served → golden-gated → batch into Phase 3**
([[store-only-vs-served-gate]]). Census is the **first of the two exit criteria** for Layer 1 conviction; the
second is the deep-dive running clean over Tier 1–2 (the next stretch of the sweep).
