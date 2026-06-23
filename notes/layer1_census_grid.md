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

---

# 5. LOCAL CENSUS — the 5 onboarded regions (2026-06-23)

Per-region breadth audit of **Hamilton, Toronto, Peel, Halton, York** (49 carried local program rows), run via
`layer1-census` with one sub-agent per region triangulating our set against each municipality/region's own
financial-assistance + accessibility pages and 211. Providers (Community Living, CTCs, legal clinics, DSO/
Passport agencies) are modeled separately as `local_resources` and were excluded from the program count.
Inclusion rule applied throughout ([[disability-relevance-inclusion-rule]]): disability-specific or clearly
disability-relevant only; generic low-income-no-hook = routing knowledge, OUT; ≤65 scope ([[v1-population-bounds]]).

## 5.1 HEADLINE FINDING — the gaps are systematic, not random

Every Ontario municipality/region delivers a recurring **"local disability bundle"** on top of the
transit + recreation + RGI core. The 5 regions were onboarded **unevenly** on that bundle: **Hamilton** (our
first, most-complete region) carries most of it; **Peel / Halton / York** (later, beta-driven onboards) got the
transit + rec + RGI-access core but were **under-onboarded on four recurring categories**. The census gap list
is dominated by the **same four program types repeating across regions** — which is exactly the breadth signal
the census exists to surface (and a cheap, high-confidence fix: we already know the shape from Hamilton/Toronto).

| Recurring local category | Ham | Tor | Peel | Halton | York |
|---|:--:|:--:|:--:|:--:|:--:|
| **Discretionary disability/health benefit** (devices, dental, accessibility items for ODSP/low-income) | ✅ special_supports | ❌ Hardship Fund + TESS | ❌ Disability Additional Benefits | ❌ LIFA | ◻ (OW-discretionary; thin) |
| **Emergency housing / rent-stabilization fund** | ❌ Housing Emergency Fund | ✅ HSF + ❌ Rent Bank | ❌ Peel Housing Stability | ❌ Housing Stability Fund | ✅ housing_stability |
| **Accessibility home-modification** (local "Ontario Renovates" / Home Repair) | ✅ ontario_renovates_pwd | ⊘ Toronto Renovates (DISCONTINUED) | ❌ Peel Renovates | ❌ HARP | ❌ Home Repair Program |
| **Property-tax relief/deferral with a PWD (not just senior) hook** | ✅ property_tax_deferral | ✅ property_tax_relief (+❌ water/solid-waste siblings) | ❌ Property Tax Rebate | ❌ Property Tax Increase Deferral | ❌ Property Tax Deferral |

✅ = carried · ❌ = real program, MISSING · ⊘ = discontinued (OUT) · ◻ = thin/unclear.
**Read:** 13 of the 20 missing rows are these four categories. We carry the Hamilton/Toronto exemplars, so each
missing row is a known quantity — low modeling risk at the Phase-3 row-build.

## 5.2 Per-region result

| Region | Carried | Confirmed-IN gaps | OUT / N/A (recorded) | Data-accuracy / freshness |
|---|:--:|:--:|---|---|
| **Hamilton** | 14 | **3** | child-care fee subsidy (no hook), support-person card (none exists), tax rebate (only deferral), assistive-device loan (none) | taxi_scrip PDF URL; prop-tax cap $44,568; snow/home-mgmt/special-supports blank URLs+dates |
| **Toronto** | 10 | **5** | A/C program (seniors/infant), Toronto Renovates (DISCONTINUED), RGI Special Priority (DV-based, not disability) | support_person_card 5-yr/URL; prop-tax threshold→$60K + rename to incl. water/solid-waste; PH-dental CDCP note |
| **Peel** | 5 | **5** | Caledon own rec-subsidy (none — routes to partners); PIRS (provider-modeled) | Peel Renovates canonical URL/funding; https→http quirk; affordable_transit name ("Discounted Monthly Bus Pass") |
| **Halton** | 10 | **4** | generic child-care subsidy; adapted rec (routing); COHB/rent-supp (under HATCH) | **SPLIT mislabeled** (it's conventional-fare assist, not specialized transit); HARP status uncertain; care-A-van URL 404 |
| **York** | 10 | **5** | Markham/Georgina/Whitchurch-Stouffville rec (rely on region-wide PLAY — N/A); ISS/EIS (provider); York dental (thin) | prop-tax deferral thresholds (post-review); Home Repair caps; FAIR-EG thresholds |

**HATCH resolved:** `prog_halton_hatch_housing` IS Halton's RGI-access program (Halton Access To Community
Housing) — no separate RGI-access row needed. **York municipal-rec resolved:** 6 of 9 municipalities run their
own subsidy (the 5 carried + **East Gwillimbury "FAIR EG"**, newly found); Markham/Georgina/Whitchurch-Stouffville
genuinely rely on region-wide PLAY → N/A, not gaps.

## 5.3 Consolidated gap list → Phase-3 LOCAL row-build (golden-gated)

**~20 confirmed-IN new rows**, grouped by type (each: region · tier · what · source). All are **served → batch
into the single Phase-3 golden gate**. The Phase-3 row-build should model each with `layer1-program-deepdive`
(most are thin-where-real municipal subsidies; the source URLs below are the starting anchors).

**A. Discretionary disability/health benefit (4):**
1. **Toronto Hardship Fund** — discretionary eyeglasses/dental/meds/medical-items for low-income NOT on OW/ODSP. `toronto.ca/.../hardship-fund`
2. **Toronto TESS Medical Items, Devices & Supplies** — mobility/hearing/prosthetics/respiratory/incontinence, incl. ADP co-pay. `toronto.ca/.../medical-supplies-and-devices`
3. **Peel Disability Additional Benefits** — ODSP discretionary: equipment, dental, grab bars, lifts, hearing aids. `peelregion.ca/services/disability-additional-benefits`
4. **Halton LIFA (Low-Income Financial Assistance)** — bath aids/lifts/beds/orthotics/meds/eyeglasses/ADP top-ups/emergency dental. `halton.ca/.../low-income-program`

**B. Emergency housing / rent-stabilization fund (4):**
5. **Hamilton Housing Emergency Fund** — last-month-rent / rent+utility arrears; ODSP/OW hook. `hamilton.ca/.../housing-emergency-fund`
6. **Toronto Rent Bank** — up to $5,000 arrears/deposit for renters NOT on social assistance (distinct population from HSF). `toronto.ca/.../toronto-rent-bank`
7. **Peel Housing Stability** — one-time eviction-prevention rent/utility help. `peelregion.ca/.../keep-housing-avoid-eviction`
8. **Halton Housing Stability Fund** — one-time emergency rent/utility/moving help. `halton.ca/.../housing/housing-stability-fund`

**C. Accessibility home-modification / local Ontario Renovates (3):**
9. **Peel Renovates** — ~$15K low-income home repair + accessibility renos (forgivable). `peelregion.ca/housing/peelrenovates/` *(verify live URL/amount)*
10. **Halton HARP / PWD Ontario Renovates** — up to ~$15K ramps/lifts/bathroom mods. *(⚠ freshness: one source says discontinued; Halton-Hills factsheet 2021 — verify live status before shipping)*
11. **York Home Repair Program (Ontario Renovates)** — forgivable loan/grant, accessibility mods + repairs, all 9 municipalities. `york.ca` Home Repair guide

**D. Property-tax relief/deferral with PWD hook (3 new rows + 1 extension):**
12. **Peel Property Tax Rebate** — annual rebate for PWD-on-ODSP (under-65 path). `peelregion.ca/.../apply-rebate-your-property-taxes`
13. **Halton Property Tax Increase Deferral** — interest-free deferral, PWD (ODSP/CPP-D/DTC), income ≤$43,200. `halton.ca/.../Property-Tax-Increase-Deferral`
14. **York Property Tax Deferral** — low-income DTC-eligible PWD (≤$23K single/$40K family), under-65 path. `york.ca/form/propertytax-deferral-for-seniors`
15. **Toronto Water + Solid Waste Rebate** — same application as the carried property-tax relief, disability (ODSP/CPP-D/WSIB) path; either new row(s) or extend `prog_toronto_property_tax_relief`. `toronto.ca/.../property-tax-and-utility-relief-program`

**E. Recreation — uncovered municipalities (2):**
16. **East Gwillimbury "FAIR EG"** — the 6th-of-9 York municipal rec/aquatics fee-assistance. `eastgwillimbury.ca/.../fee-assistance-program`
17. **Caledon Support & Inclusion** — disability-specific rec inclusion (support staff, free PSW admission, universal change rooms); Caledon has NO fee-subsidy. `caledon.ca/.../recreation-programs`

**F. Other single-region (3):**
18. **Hamilton Public Health Adult Dental Clinic** — free dental for low-income under-65 uninsured (peer to Toronto's carried PH dental). `hamilton.ca/.../adult-seniors-dental-health`
19. **York Region Homemakers Services** — in-home homemaking for illness/disability, income-tested, no age cap. `york.ca/.../homemakers-services`
20. **York YRT Support Person Assistance Card** — free travel for a support person (YRT + Mobility On-Request); peer to Toronto's carried card. `yrt.ca/.../support-person-assistance-card`

**FLAGGED — owner decision at row-build (special-needs childcare; 2 candidates):**
- **Hamilton Special Needs Resourcing** + **Toronto Child Care Fee Subsidy (extra-support-needs door)** — disability-specific childcare INCLUSION. The other regions' equivalents (Peel PIRS, York ISS/EIS) were judged provider/service (OUT). **Consistency call needed:** treat special-needs childcare resourcing as (a) program rows everywhere it's a household-claimable benefit, or (b) routing/provider knowledge everywhere. Lean (b) per [[reliability-over-polish]] unless it's a household cash/fee benefit — decide once, apply uniformly.

## 5.4 OUT (recorded so we don't re-litigate)
- **Toronto Renovates** — DISCONTINUED, not reactivating (routing note only). **Toronto A/C Assistance** — seniors/infant streams, no disability path. **Toronto/York RGI disability priority** — none exists (priority is DV/trafficking-based). **Caledon own rec-subsidy** — none (routes to partners; the Support & Inclusion program #17 is the real Caledon row). **Markham / Georgina / Whitchurch-Stouffville rec** — rely on region-wide PLAY (already carried) → N/A. **Generic child-care fee subsidy** (no disability hook), **adapted/inclusive rec programming** (service not benefit), **PIRS / ISS-EIS** (provider-delivered inclusion) — routing/provider knowledge, not rows. **Public-health dental in Peel/Halton/York** — folds into the discretionary benefit + provincial Healthy Smiles; no separate disability-dental row.

## 5.5 Data-accuracy fix + freshness (→ refresh pass / Phase-3 served edits)
- 🔴 **`prog_halton_split` is mislabeled** — our data calls it "SPLIT specialized transit, regional coordination";
  live SPLIT = **subsidized conventional-bus passes for low-income/ODSP/OW riders** across the 4 towns. Fix
  `plain_language_summary` + `program_type` (SERVED edit → Phase-3 batch).
- `prog_hamilton_rcf_subsidy` is the **Residential Care Facilities (domiciliary) subsidy** for adults (not a
  rec/childcare subsidy) — no data error; noted so the Hamilton childcare gap isn't mistaken for covered.
- Freshness flags (→ the local **refresh** pass, not fixed here): Toronto property-tax threshold raised to $60K +
  rename to include water/solid-waste; Toronto support_person_card now a 5-yr card; Hamilton snow/home-mgmt/
  special-supports rows have blank `overview_url`+`last_verified_date`; Peel re-platformed (https→http, moved
  paths); Peel `affordable_transit` actual name "Discounted Monthly Bus Pass"; HARP live status; York prop-tax
  thresholds post-review; York Home Repair caps; FAIR-EG / Peel-rebate dollar figures "set annually."

## 5.6 Local census — exit status
- [x] Per-region coverage grid built for all 5 regions (category × child/adult).
- [x] Triangulated against each region/municipality's own pages + 211.
- [x] Gap list produced + triaged (IN/OUT, with the cross-region pattern surfaced).
- **Net new in-scope LOCAL rows: ~20** (+2 flagged childcare). All **served → golden-gated → Phase-3 LOCAL
  row-build**. With the federal (5) + provincial (SDA + early-childhood cluster + Independent Facilitation +
  Mandatory Special Necessities) census-found rows already queued, Phase 3's row-build now has the **complete**
  new-row set across all three tiers. **Local census = COMPLETE.**
