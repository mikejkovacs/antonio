# Phase 2 · M2.1 — Layer 1 action-source audit

**Status:** M2.1 complete, 2026-06-19. Part of Phase 2 of the action-source plan
([`plan_action_source_coverage.md`](plan_action_source_coverage.md)); kickoff
[`next_session_phase2_layer1_audit.md`](next_session_phase2_layer1_audit.md).

Enumerates all **95 programs** × the typed URL columns and classifies what each `apply_url`
points to (action vs explainer), records `last_verified_date`, and names the action source we
still want to capture in the new additive column (M2.2 → M2.4). **Audit only — no data changed.**

## How `apply_url` is classified

- **ACTION** — `apply_url` already reaches a direct form, online-apply portal, or fillable PDF
  (you can *act* from it). 21 programs.
- **action-adj** — `apply_url` is an apply / eligibility-registration / how-to-apply *step* page
  that is the real entry to an assessment-gated or intake-routed process (no standalone form to
  link because the process is an assessment or a phone intake). 12 programs.
- **explainer** — `apply_url` is an info/overview page, a tax-return line, an automatic-enrolment
  program, or a legal mechanism with no government form. 62 programs.

**Headline:** **33 of 95** programs are action-proximate today (21 ACTION + 12 action-adj);
**62 are explainers**. The 21 true ACTION rows are concentrated in the **local tier** (Hamilton
fillable PDFs + municipal form portals) plus a handful of federal/provincial online-apply portals
(CDB, CDCP, CPP-D, EI, ODSP/OW via SADA, accessible-parking, Trillium). The **federal/provincial
"big five" discovery benefits mostly point at explainers** — exactly the gap the action_url column
closes. **39 programs carry a ★ action-source to capture or hunt** in M2.3.

## Cheap-freshness sub-audits folded in (kickoff "re-verify while in the data")

- **D-data-4 (legacy hosts) — RESOLVED CLEAN.** Scanned all 5 URL columns of all 95 rows against
  the legacy-host list (`mcss.gov.on.ca`, `children.gov.on.ca`, `health.gov.on.ca`,
  `officelocator.mcss.gov.on.ca`, `hub.partnersforplanning.ca`). **Zero legacy/stale hosts.** The
  only `*.mcss.gov.on.ca` URL is `www.sada.mcss.gov.on.ca` on `prog_odsp` — the **current** Social
  Assistance Digital Application online-apply portal (an ACTION source we *want*), not a legacy
  redirect. Our own data does not carry the stale hosts Planning Network does.
- **D-data-5 (LHIN → Ontario Health atHome) — CONFIRMED current.** `prog_fmhc` points at
  `ontariohealthathome.ca`; the schema/compact context already documents `oh_athome_region`'s
  legacy-LHIN *names* as the current 14-branch operative names (one agency since 2024). No "LHIN"
  string remains in any program URL or row. No change needed.
- **Note (not a gap):** 45 of 475 URL cells are empty across the 5 columns — to spot-check in
  M2.3 against the schema's "all five required, repeat overview where shared" convention, but not
  blocking and out of the action-source scope.

## Audit table

### Federal (18)

| program | apply_url class | last_verified | action_url to capture (★ = currently lacked) |
|---|---|---|---|
| `prog_dtc` (DTC) | explainer | 2026-05-27 | ★ T2201 form (canada.ca/.../forms/t2201.html) — the form itself, not the how-to |
| `prog_rdsp` (RDSP) | explainer | 2026-05-27 | ★ HUNT: canonical CRA RDSP page + ESDC issuer/where-to-open route (no central applicant form — opened at a financial institution) |
| `prog_cdb` (CDB) | ACTION | 2026-05-27 | apply portal present; optional add: official CDB estimator (service.canada.ca) |
| `prog_cdb_child` (CDB-child) | explainer | 2026-05-27 | — auto-assessed via CCB once T2201 approved; no separate application |
| `prog_cwb_disability` (CWB-disability) | explainer | 2026-05-27 | — claimed on the income-tax return (Schedule 6); no application form |
| `prog_cdcp` (CDCP) | ACTION | 2026-05-27 | apply portal present |
| `prog_ccc` (CCC) | explainer | 2026-05-27 | — claimed on the tax return (caregiver amount line); no form |
| `prog_metc` (METC) | explainer | 2026-05-27 | — claimed on the tax return (medical-expense lines); no form |
| `prog_hatc` (HATC) | explainer | 2026-05-27 | — claimed on the tax return (line 31285); no form |
| `prog_cpp_d` (CPP-D) | ACTION | 2026-05-27 | apply landing present; optional add: ISP-1151 application kit (more action-proximate) |
| `prog_dsd` (DSD) | explainer | 2026-05-27 | — claimed on the tax return (line 21500); no form |
| `prog_ei_fcb_child` (EI FCB (Child)) | ACTION | 2026-05-27 | apply portal present |
| `prog_ei_fcb_adult` (EI FCB (Adult)) | ACTION | 2026-05-27 | apply portal present |
| `prog_csg_disability` (CSG-PD) | explainer | 2026-05-27 | ★ applied via provincial student aid (OSAP) — capture the OSAP application route |
| `prog_csg_services` (CSG-SE) | explainer | 2026-05-27 | ★ applied via OSAP/student-aid — capture the OSAP application route |
| `prog_gst_smv` (SMV Rebate) | ACTION | 2026-05-27 | GST518 form present |
| `prog_qdt` (QDT) | explainer | 2026-06-15 | — elected on the T3 trust return; no standalone application |
| `prog_lbt` (LBT) | explainer | 2026-06-15 | — established via will/estate planning; no government form |

### Provincial — Ontario (28)

| program | apply_url class | last_verified | action_url to capture (★ = currently lacked) |
|---|---|---|---|
| `prog_dso` (DSO) | action-adj | 2026-05-27 | ★ dsontario.ca/find-your-dso (regional front-door finder = the action entry) |
| `prog_passport_baseline` (Passport (baseline)) | explainer | 2026-05-27 | ★ application is via the DSO; eClaim/reimbursement portal (passportfunding.ca) for spending |
| `prog_passport_full` (Passport (full)) | explainer | 2026-05-27 | ★ same as baseline (DSO application + eClaim portal) |
| `prog_odsp` (ODSP) | ACTION | 2026-05-27 | SADA online-apply portal present (current host) |
| `prog_ssah` (SSAH) | explainer | 2026-05-27 | ★ SSAH application Form 006-1915E (forms.ontario.ca / forms.mgcs.gov.on.ca) |
| `prog_acsd` (ACSD) | explainer | 2026-05-27 | ★ ACSD application form (find the ontario.ca/forms path) |
| `prog_oap_foundational` (OAP-Foundational) | explainer | 2026-05-27 | ★ AccessOAP registration portal (accessoap.ca) |
| `prog_oap_core` (OAP-Core) | explainer | 2026-05-27 | ★ AccessOAP registration portal |
| `prog_enhanced_respite` (Enhanced Respite) | explainer | 2026-05-27 | — accessed via local agency / SSAH; likely no central applicant form |
| `prog_iep` (IEP / IPRC) | explainer | 2026-05-27 | — school-based process (IPRC); no parent application form |
| `prog_adp` (ADP) | explainer | 2026-05-27 | ★ ADP device-category application forms (ontario.ca/forms) — practitioner-completed |
| `prog_odb` (ODB) | explainer | 2026-05-27 | — automatic enrolment (age/ODSP-linked); no application |
| `prog_henson_trust` (Henson Trust) | explainer | 2026-05-27 | — legal instrument drafted with a lawyer; no government form |
| `prog_residential_supports` (Residential) | explainer | 2026-05-27 | — accessed via the DSO; no separate applicant form |
| `prog_apsw` (APSW) | explainer | 2026-05-27 | — accessed via the DSO; no separate applicant form |
| `prog_trillium_drug` (TDP) | ACTION | 2026-05-27 | TDP application portal present |
| `prog_ohip_plus` (OHIP+) | explainer | 2026-05-27 | — automatic for eligible under-25s; no application |
| `prog_healthy_smiles` (HSO) | explainer | 2026-05-27 | ★ HSO application form (ontario.ca/forms) |
| `prog_fmhc` (FMHC) | action-adj | 2026-05-27 | — accessed via Ontario Health atHome intake (1-833 number); intake page present |
| `prog_hvmp` (HVMP) | action-adj | 2026-05-27 | how-to-apply on the designated administrator (March of Dimes) present |
| `prog_sda_legal` (SDA (POA/Guardianship)) | explainer | 2026-05-27 | — legal process (POA/guardianship); court/lawyer route, no single form |
| `prog_odsp_employment` (ODSP-ES) | explainer | 2026-05-27 | — referral via an ODSP-ES service provider; no central form |
| `prog_accessible_parking_permit` (Accessible Parking Permit (APP)) | ACTION | 2026-06-02 | services.ontario.ca online application form present |
| `prog_ow` (Ontario Works (OW)) | ACTION | 2026-06-02 | SADA online-apply portal present |
| `prog_inheritance_trust` (Inheritance Trust) | explainer | 2026-06-15 | — legal instrument; no government form |
| `prog_march_break_reimbursement` (March Break Reimbursement) | ACTION | 2026-06-16 | Autism Ontario apply page present (designated administrator) |
| `prog_bswd` (BSWD) | explainer | 2026-06-16 | ★ BSWD application via the ODSP caseworker / OSAP route — capture the application form |
| `prog_sea` (SEA) | explainer | 2026-06-18 | — school-board administered; no parent application form |

### Local — Ontario (49)

| program | apply_url class | last_verified | action_url to capture (★ = currently lacked) |
|---|---|---|---|
| `prog_hsr_fare_assist` (Fare Assist) | explainer | 2026-06-02 | ★ Hamilton Fare Assist application form (PDF) |
| `prog_hamilton_ats_darts` (ATS / DARTS) | action-adj | 2026-06-02 | eligibility/registration page present (assessment-based) |
| `prog_hamilton_accessible_parking_permit` (Reserved Accessible Parking Permit) | explainer | 2026-06-02 | — gated by the provincial Accessible Parking Permit (see int_provincial_app_gates_hamilton_parking) |
| `prog_hamilton_rap` (RAP) | explainer | 2026-06-02 | ★ Recreation Assistance Program application form |
| `prog_hamilton_camp_kidaca_support` (Camp Kidaca Support) | explainer | 2026-06-02 | — registration via recreation; thin |
| `prog_hamilton_adapted_inclusive_rec` (Adapted & Inclusive Programming) | explainer | 2026-06-02 | — program info; registration via recreation |
| `prog_hamilton_rcf_subsidy` (RCF Subsidy) | explainer | 2026-06-02 | — RCF subsidy info; intake via housing |
| `prog_hamilton_property_tax_deferral` (Property Tax Deferral) | ACTION | 2026-06-02 | fillable PDF application form present |
| `prog_hamilton_special_supports` (Special Supports) | ACTION | 2026-06-02 | online application portal present |
| `prog_hamilton_snow_clearing_subsidy` (Snow Clearing Subsidy) | ACTION | 2026-06-02 | fillable PDF application form present |
| `prog_hamilton_access_to_housing` (Access to Housing) | ACTION | 2026-06-02 | PDF application package present |
| `prog_hamilton_taxi_scrip` (Taxi Scrip) | action-adj | 2026-06-02 | PDF user guide present (hard-gated on ATS/DARTS); confirm the order form |
| `prog_hamilton_home_management` (Home Management) | ACTION | 2026-06-02 | fillable PDF referral form present |
| `prog_hamilton_ontario_renovates_pwd` (Ontario Renovates (Accessibility)) | ACTION | 2026-06-02 | PDF homeowner application form present |
| `prog_peel_transhelp` (TransHelp) | action-adj | 2026-06-03 | eligibility/registration page present (assessment-based) |
| `prog_peel_affordable_transit` (Affordable Transit) | explainer | 2026-06-03 | ★ Affordable Transit application form/portal |
| `prog_peel_housing_subsidy` (Peel Housing Subsidy) | action-adj | 2026-06-03 | applying-for-housing-subsidy page present |
| `prog_mississauga_activeassist` (ActiveAssist Mississauga) | ACTION | 2026-06-03 | forms.mississauga.ca/activeassist application portal present |
| `prog_brampton_activeassist` (ActiveAssist Brampton) | explainer | 2026-06-03 | ★ Brampton ActiveAssist application form/portal |
| `prog_toronto_fair_pass` (Fair Pass) | action-adj | 2026-06-03 | apply page present (in-person/MyChild intake) |
| `prog_ttc_support_person_card` (Support Person Card) | explainer | 2026-06-03 | ★ TTC Support Person Card application form |
| `prog_ttc_wheel_trans` (Wheel-Trans) | action-adj | 2026-06-03 | how-to-apply page present (assessment-based) |
| `prog_toronto_welcome_policy` (Welcome Policy) | action-adj | 2026-06-03 | application page present |
| `prog_toronto_adapted_inclusive_rec` (Adapted & Inclusive Recreation) | ACTION | 2026-06-03 | first-contact intake form present |
| `prog_toronto_access_to_housing` (Access to Housing) | explainer | 2026-06-03 | — RGI access info; intake via MyAccessToHousingTO |
| `prog_toronto_housing_stabilization_fund` (Housing Stabilization Fund (HSF)) | explainer | 2026-06-03 | ★ HSF application form/route |
| `prog_toronto_property_tax_relief` (Property Tax & Utility Relief) | explainer | 2026-06-03 | ★ property-tax & utility relief application form |
| `prog_toronto_public_health_dental` (TPH Free Dental) | explainer | 2026-06-03 | — info; intake via clinic/phone |
| `prog_toronto_cohb` (COHB (Toronto)) | explainer | 2026-06-03 | — COHB referral-based (caseworker); no open application |
| `prog_halton_split` (SPLIT) | ACTION | 2026-06-03 | one.halton.ca SPLIT online application present |
| `prog_halton_hatch_housing` (HATCH (RGI)) | explainer | 2026-06-03 | ★ HATCH/RGI application route (Halton Access to Community Housing) |
| `prog_oakville_care_a_van` (care-A-van) | explainer | 2026-06-03 | ★ care-A-van registration form |
| `prog_burlington_specialized_transit` (Burlington Specialized Transit) | explainer | 2026-06-03 | ★ Burlington specialized-transit registration form |
| `prog_milton_access_plus` (Milton access+) | explainer | 2026-06-03 | ★ Milton access+ registration form |
| `prog_halton_hills_activan` (ActiVan) | explainer | 2026-06-03 | ★ ActiVan registration form |
| `prog_oakville_recreation_connection` (Oakville Recreation Connection) | explainer | 2026-06-03 | ★ Oakville affordable-access application |
| `prog_burlington_rec_fee_assistance` (Burlington Rec Fee Assistance) | explainer | 2026-06-03 | ★ Burlington rec fee-assistance application |
| `prog_milton_financial_assistance` (Milton Rec Financial Assistance) | explainer | 2026-06-03 | ★ Milton rec financial-assistance application |
| `prog_halton_hills_rec_assistance` (Halton Hills Rec Assistance) | explainer | 2026-06-03 | ★ Halton Hills rec financial-assistance application |
| `prog_york_mobility_on_request` (Mobility On-Request) | action-adj | 2026-06-15 | registration/eligibility page present (assessment-based) |
| `prog_york_tap` (TAP (York)) | explainer | 2026-06-15 | ★ York TAP application form |
| `prog_york_housing_subsidy` (York Subsidized Housing) | action-adj | 2026-06-15 | applying-for-subsidized-housing page present |
| `prog_york_play` (York PLAY) | ACTION | 2026-06-15 | york.ca recreation-subsidy application form present |
| `prog_vaughan_recassist` (Vaughan RecAssist) | explainer | 2026-06-15 | ★ Vaughan RecAssist application form |
| `prog_richmond_hill_fee_assistance` (Richmond Hill Fee Assistance) | explainer | 2026-06-15 | ★ Richmond Hill fee-assistance application |
| `prog_newmarket_care` (Newmarket CARE) | explainer | 2026-06-15 | ★ Newmarket CARE application form |
| `prog_aurora_fair_access` (Aurora F.A.I.R. Access) | explainer | 2026-06-15 | ★ Aurora F.A.I.R. Access application |
| `prog_king_cap` (King CAP) | explainer | 2026-06-15 | ★ King CAP application form |
| `prog_york_housing_stability` (Housing Stability Program (York)) | explainer | 2026-06-16 | — rent/utility assistance; intake via caseworker |

## What M2.3 (research + verify) inherits from this audit

1. **39 ★ action-source captures**, prioritized: the **federal/provincial discovery "big five"**
   (`prog_dtc` T2201, `prog_rdsp` CRA/ESDC route, `prog_ssah` Form 006-1915E, `prog_dso`
   find-your-dso, `prog_passport_*` eClaim/DSO, `prog_adp`, `prog_oap_*` AccessOAP, `prog_acsd`,
   `prog_healthy_smiles`) are the highest-value because they are the entrenched explainers today.
2. **Tool-path split for verification** (per kickoff M2.3):
   - **canada.ca / *.gc.ca → Chrome MCP** (403s WebFetch): `prog_dtc` (T2201), `prog_cdb`
     (estimator), `prog_cpp_d` (ISP-1151), the RDSP CRA/ESDC pages, EMP5608. **MAIN-session,
     owner-bootstrapped browser, batched — cannot fan out.**
   - **ontario.ca / municipal → WebFetch** (works): SSAH/ACSD/ADP/OAP/HSO forms, AccessOAP,
     dsontario.ca, the municipal rec/transit/housing forms. **Fan-out-able** per jurisdiction.
3. **Many ★ municipal rec-subsidy rows will resolve to "apply_url is already the action source"**
   (the subsidy *is* an online form / the apply page hosts it) — M2.3 verifies and only adds an
   `action_url` where a *distinct* more-action-proximate URL exists. Additive, never destructive.
4. **`—` rows are confirmed "no distinct action source"** (tax-return lines, automatic enrolment,
   legal mechanisms, assessment/intake-routed services) — these correctly get **no** `action_url`;
   the explainer/apply_url stays. This is a valid end-state per ratified decision #2.
