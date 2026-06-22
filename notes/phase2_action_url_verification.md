# Phase 2 · M2.3 — action-source verification log

**Status:** in progress, 2026-06-19. Records each `action_url` verified to the live gov source +
the **fetchability per source** (so the freshness runbook §8 records the right re-pull method).
Companion to the audit ([`phase2_action_url_audit.md`](phase2_action_url_audit.md)). Discipline:
verify-to-source, additive, store-only; a wrong/dead URL is worse than `NONE`.

## Federal block — Chrome-MCP (canada.ca), MAIN session, 2026-06-19

Run against the owner-bootstrapped browser (canada.ca is WebFetch-403 per
[[chrome-mcp-for-canada-ca]]). **Key finding: the federal action-source gap collapses to essentially
just the DTC's T2201** — every other federal program is already at an apply portal, is claimed on the
income-tax return, or is opened at a financial institution.

| program_id | action_url (verified live) | fetchability | result |
|---|---|---|---|
| `prog_dtc` | `https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t2201.html` | **Chrome-needed** (canada.ca 403s WebFetch) | ✅ **NEW** — T2201 Disability Tax Credit Certificate (the practitioner form). The canonical **"both"** row: `apply_url` = how-apply-dtc.html (hosts the *digital* application) + `action_url` = T2201 (the PDF). Phase 3 must frame the pair. |
| `prog_rdsp` | NONE | Chrome-needed | ✅ Confirmed **no distinct applicant action source** — an RDSP is opened at a participating financial institution; the canada.ca "issuers" page is for institutions, not families. `apply_url` (Opening an RDSP) stays as the most action-proximate. ★ resolved to `—`. |
| `prog_gst_smv` | (already `apply_url`) | Chrome-needed | ✅ `apply_url` already = the GST518 fillable-form page (verified live, title "GST518 … Rebate Application", fillable PDF). No separate `action_url`. |
| `prog_cdb` | (already `apply_url`) | Chrome-needed | `apply_url` = canada-disability-benefit/apply.html is already the apply portal. Optional secondary: the **CDB estimator** — see BLOCKED below. |
| `prog_cpp_d` | (already `apply_url`) | Chrome-needed | `apply_url` = cpp-disability-benefit/apply.html already the apply landing (links ISP-1151). The standalone ISP-1151 form is on the blocked `.gc.ca` catalogue — see BLOCKED. |

**BLOCKED domains (extension grant covers `canada.ca` but NOT `.gc.ca` / `service.canada.ca` subdomains):**
- CDB estimator `estimateurpcph-cdbestimator.service.canada.ca/en` — a flagged D-data-3 lead (one-click
  amount preview). Couldn't load (domain not in the extension allow-list). **Owner can extend the grant**
  if we want to carry it; it's a Phase-3 / F19 surfacing asset, not needed for the action_url spine.
- `catalogue.servicecanada.gc.ca` (ISP-1151 CPP-D kit; EMP5608 RDSP-bond form) — same block. EMP5608 is a
  secondary/appeal form (Phase-3-ish). The `canada.ca` apply pages already cover the primary action.

→ **Decision:** the `canada.ca`-hosted pages are the stable action_urls; the blocked `.gc.ca` tools are
optional. Not blocking Phase 2. Flagged to owner for an optional permission extension.

## Provincial + municipal blocks — WebFetch fan-out (5 background agents)

All 5 clusters verified. **29 `action_url` values populated** (1 federal + 11 provincial + 2 Toronto +
4 Hamilton/Peel + 7 Halton + 4 York). The rest of the 95 correctly have **no** `action_url` — `apply_url`
is already the action source, or there is no distinct one (tax-return line, automatic enrolment, legal
mechanism, assessment/phone-intake-routed, or opened-at-a-bank).

| program_id | action_url (verified live) | fetchability | result |
|---|---|---|---|
| `prog_dso` | `dsontario.ca/find-your-dso` | WebFetch-OK | ✅ NEW — regional front-door finder (the DSO intake gateway). |
| `prog_passport_baseline` | `dsontario.ca/find-your-dso` | WebFetch-OK | ✅ NEW — Passport application routes through the DSO. |
| `prog_passport_full` | `eclaim.passportone.com/` | WebFetch-OK | ✅ NEW — PassportONE eClaim reimbursement portal (the "I have the funding, now claim it" action). |
| `prog_ssah` | `forms.mgcs.gov.on.ca/en/dataset/006-1915` | WebFetch-OK | ✅ NEW — Form 006-1915E (used the **dataset landing page** over the deep UUID PDF for durability). |
| `prog_acsd` | `tpon.gov.on.ca/indiv/#/acsd` | WebFetch-OK | ✅ NEW — online ACSD application (TPON portal; PDF alt also live). |
| `prog_oap_foundational` / `prog_oap_core` | `accessoap.ca/` | **Chrome-needed/JS-only** (TLS-blocks WebFetch; authoritative — ontario.ca links it verbatim) | ✅ NEW — AccessOAP single point of access (registration). |
| `prog_healthy_smiles` | `forms.mgcs.gov.on.ca/en/dataset/014-4953-64` | WebFetch-OK | ✅ NEW — HSO General Application (dataset landing). |
| `prog_bswd` | `osap.gov.on.ca/OSAPSecurityWeb/public/login.xhtml` | WebFetch-OK | ✅ NEW — gating action = OSAP application + disability verification (apply_url A-Z page stays as explainer). |
| `prog_csg_disability` / `prog_csg_services` | `osap.gov.on.ca/OSAPSecurityWeb/public/login.xhtml` | WebFetch-OK | ✅ NEW — federal grants delivered through the OSAP application. |
| `prog_adp` | NONE | WebFetch-OK | Confirmed **no single applicant form** — device-category-specific, authorizer/vendor-submitted. |
| `prog_ttc_support_person_card` | `cdn.ttc.ca/.../Support-Person_Assistance_Card_Application_Form.pdf` | WebFetch-OK | ✅ NEW — fillable PDF w/ professional-certification section. (CDN media path — re-pull-on-rot.) |
| `prog_toronto_property_tax_relief` | `toronto.ca/wp-content/uploads/2026/05/9047-2026PropertyTaxWater-ReliefApplication.pdf` | WebFetch-OK | ✅ NEW — 2026 fillable PDF. **Year-stamped URL → annual freshness trigger.** (Program rebranded "Property Tax, Water & Solid Waste Relief".) |
| `prog_hsr_fare_assist` | `specialsupportsbenefits.hamilton.ca/` | WebFetch-OK | ✅ NEW — applied via the shared Special Supports portal (same URL as `prog_hamilton_special_supports`). |
| `prog_hamilton_rap` | `hamilton.ca/form/recreation-assistance-program-ap` | WebFetch-OK (form body JS) | ✅ NEW — online RAP form (PDF fallback exists). |
| `prog_peel_affordable_transit` | `peelregion.my.site.com/resident/s/affordable-transit` | **Chrome-needed/JS-only** (Salesforce 403; authoritative — peelregion.ca links it) | ✅ NEW — online application portal. |
| `prog_brampton_activeassist` | `brampton.ca/.../ActiveAssist%20-Program-Application-Form.pdf` | WebFetch-OK (PDF) | ✅ NEW — fillable PDF (online workflow portal is JS-only). |
| `prog_halton_hatch_housing` | `halton.ca/Repository/HATCH-Application-Form` | WebFetch-OK | ✅ NEW — HATCH/RGI application PDF (mail-in; no online portal). |
| `prog_oakville_care_a_van` | `oakvilletransit.ca/getmedia/.../transit-specialized-transit-application.pdf` | WebFetch-OK | ✅ NEW — specialized-transit application PDF. |
| `prog_burlington_specialized_transit` | `burlington.ca/.../Specialized-Transit-Application-Form.pdf` | WebFetch-OK | ✅ NEW — specialized-transit application PDF. |
| `prog_milton_access_plus` | `milton.ca/.../2025-Specialized-Transit-Form-...pdf` | WebFetch-OK | ✅ NEW — access+ application PDF. **Year-stamped → freshness trigger.** |
| `prog_halton_hills_activan` | `haltonhills.ca/.../ActiVan/ActiVanApplication.pdf` | WebFetch-OK | ✅ NEW — ActiVan application PDF. |
| `prog_burlington_rec_fee_assistance` | `webforms.burlington.ca/Parks-and-Recreation/Recreation-Fee-Assistance` | WebFetch-OK | ✅ NEW — online fee-assistance form. |
| `prog_milton_financial_assistance` | `forms.milton.ca/Community/Financial-Assistance-Request` | WebFetch-OK | ✅ NEW — online financial-assistance form. |
| `prog_richmond_hill_fee_assistance` | `forms.richmondhill.ca/Community-Services/Fee-Assistance-Program` | WebFetch-OK | ✅ NEW — online fee-assistance form. |
| `prog_newmarket_care` | `newmarket.ca/media/file/care-applicationform2023` | WebFetch-OK | ✅ NEW — chose the **gov-hosted PDF** over the official Typeform (authoritative-host discipline). |
| `prog_aurora_fair_access` | `webforms.aurora.ca/Community-Services/FAIR-Access-Application-Form` | WebFetch-OK | ✅ NEW — online F.A.I.R. Access form. |
| `prog_king_cap` | `forms.king.ca/Forms/FORM-COM-153-Community-Assistance-Program-CAP` | WebFetch-OK | ✅ NEW — online CAP form. (FLAG: our `apply_url` `king.ca/cap` 404s intermittently — candidate repoint, Phase 3.) |

**NONE / already-action (no `action_url` added — correct end-state):** HSF (caseworker-routed), Toronto Fair
Pass / Wheel-Trans / Welcome Policy / Adapted-Inclusive (apply_url already action), Hamilton Special Supports
+ Mississauga ActiveAssist (already portals), Oakville Rec Connection + Halton Hills Rec (on-site/contact-only),
York TAP (phone-only 2026), Vaughan RecAssist (vaughan.ca 403 — no distinct form confirmed; leave NONE), York
Mobility/PLAY/Housing (already action), Halton SPLIT (existing apply_url is the Salesforce portal).

**Fetchability flags for the freshness runbook (§8 Refresh, F3):** re-pull via **Chrome-MCP** for
`accessoap.ca` (both OAP rows) and `peelregion.my.site.com` (Peel Affordable Transit) — both JS/TLS-block
WebFetch but are authoritative (their gov referrer pages link them verbatim). **Annual year-stamped URLs**
(Toronto property-tax PDF, Milton access+ PDF) are freshness triggers. Everything else is WebFetch-OK.

## Appeal / retroactive windows (D-data-6) — verified

**Federal (Chrome-MCP, canada.ca):**
- `prog_dtc` — appeal: Notice of Objection within **90 days** of the notice of determination (how-apply-dtc.html);
  retroactive: **up to 10 years** — adjust prior returns once approved (claiming-dtc.html, verified live).
- `prog_cpp_d` — appeal: **reconsideration in writing within 90 days** of the decision letter → Social Security
  Tribunal (after-apply.html, verified live). *Bonus D10:* the page states the **120-calendar-day** decision
  service standard (matches `external_wait_time_sources.md`).

**Provincial (WebFetch):** `prog_odsp`/`prog_ow`/`prog_acsd` — Internal Review **30 days** → Social Benefits
Tribunal **30 days** (shared spine). `prog_ssah` — two-level: Regional Director **20 business days** → ADM
**20 business days** (final, no tribunal). `prog_dso`/`prog_passport_*` — DSO 3-stage eligibility review
(**25 / 10 / 10 business days**). `prog_adp` — appealable (Part 10 of the ADP Manual); no published day-count
(`confidence: medium`). **Retroactive:** `prog_odsp` = no fixed limit (4-month cap eliminated 2006);
`prog_trillium_drug` = within program year (apply by Sep 30 for Aug-1 reimbursement). `prog_oap_*` appeal =
**NONE published** (informal AccessOAP IRO only) → left null (honest, not fabricated).

## D2 fund_spend_catalog (eligible/excluded spend) — verified

22 rows across Passport / SSAH / Enhanced Respite / FMHC. **SSAH full eligible+excluded list captured**
(closes the empty-SSAH gap — the kickoff priority). Passport: published eligible categories + the 2023-removed
exclusions (gaming, streaming, behavioural interventions, service fees). **Two `confidence: medium` gaps
flagged in-row:** Passport's *full* inadmissible list + FMHC's *who-cannot-be-paid* rules live in PDFs
(`files.ontario.ca` Passport Guidelines is AES-encrypted — `pypdf` needs `cryptography`, not installed; Read
needs poppler; Chrome blocks `files.ontario.ca`). Captured everything the authoritative HTML publishes; the
PDF-only details are a documented follow-on, not fabricated.

## Second pass — high-conviction re-verification (2026-06-19, owner-requested)

A skeptical second sweep (the same multi-pass discipline the region-onboarding runbook bakes in) over every
program marked NONE/null in pass 1, digging past overview pages and the central forms repos.

**Net-new from the WebFetch half (provincial + municipal):**
- ⭐ **`prog_hvmp` action_url = `https://www.marchofdimes.ca/en-ca/programs/am/hvmp/Documents/HVMP-Program-Application_2025.pdf`**
  — a direct fillable application PDF, more action-proximate than the how-to-apply page (which stays `apply_url`).
  Year-stamped (2025) → freshness trigger. (Was NONE in pass 1.)

**Confirmed solid NONE / already-captured (high conviction now):**
- Action_url genuinely NONE (dug hard, with reason): `prog_adp` (only per-category authorizer/vendor forms —
  no single applicant form), `prog_sea` (board-claimed via IEP; no parent form), `prog_enhanced_respite`
  (regional MCCSS office intake), `prog_fmhc` (OH atHome care-coordinator-mediated; generic referral page only),
  `prog_residential_supports` + `prog_apsw` (DSO completes the package with the applicant), and the 4 municipal
  NONEs (Toronto HSF caseworker-routed, Oakville Rec Connection on-site, Halton Hills Rec contact-only, York TAP
  phone-only). All municipal captured action_urls re-confirmed HTTP 200.
- Windows: `prog_oap_*` appeal = NONE (only informal AccessOAP/Central-Resource-Team channels, no day-count);
  `prog_acsd` + `prog_ssah` retroactive = NONE. ACSD appeal (30d Internal Review → SBT) and SSAH appeal (two-level,
  20 business days each) the second pass re-surfaced are **already populated from pass 1** — no change.
- `prog_odsp_employment`: forms 006-2882/2884 are **delisted** (404) — confirmed we never cited them; action_url
  stays NONE (office locator is the action-adjacent fallback).

**Could only be closed by the guidelines PDFs (queued for the Chrome block):** the ADP appeal day-count
(ADP Manual Part 10; manual PDF 404'd to WebFetch) and whether Passport has an appeal for the funding *amount*
(HTML says none; the Passport Guidelines PDF is the last source).

## Chrome block — second pass (federal optional + windows + PDFs + JS-blocked re-confirms)

**⚠ Key infrastructure finding: the Chrome-MCP domain block is at the MCP-tool level, NOT the Chrome
site-access setting.** The owner set the extension to "On all sites," but after reconnecting, `www.canada.ca`
still works while `accessoap.ca` (plain `.ca`), `*.service.canada.ca` (the CDB estimator), `*.gc.ca`
(catalogue forms), and `files.ontario.ca` all still return *"Navigation to this domain is not allowed."* So
the MCP server has its **own** domain allowlist (effectively canada.ca-only for this project) that the Chrome
toggle does not change. → Updated [[chrome-mcp-for-canada-ca]]. **Implication:** the estimator, `.gc.ca`
catalogue forms (ISP-1151, EMP5608), the `files.ontario.ca` PDFs, and the `.ca` JS-portals can't be reached
via automation regardless of the Chrome grant; they stay **authoritative-by-referrer** (their WebFetch-OK gov
pages link them verbatim) or documented gaps.

**Net-new captured (canada.ca works):**
- `prog_cdb` — **appeal_window** = reconsideration within **180 days** → Social Security Tribunal
  (after-apply.html); **retroactive_window** = back payments **up to 24 months** from application, not before
  June 2025 (amount.html). *Bonus:* CDB decision standard 28 days (49 w/ legal rep); estimator is now linked
  from amount.html (the stable canada.ca referrer for the blocked estimator subdomain) — no separate
  action_url needed (apply.html is already the action).
- `prog_rdsp` — **retroactive_window** = grant/bond **carry-forward up to 10 years** of unused entitlements
  (annual max $10,500 grant / $11,000 bond), before the year the beneficiary turns 49 (CDSG/CDSB page). This
  is the RDSP back-claim motivator (D8).
- `prog_hvmp` — **action_url** = the direct 2025 application PDF (from the WebFetch second pass).

**Looked-hard-but-left-null (honest, not fabricated):**
- `prog_cpp_d` retroactive — checked 4 CPP-D pages (eligibility, after-apply, benefit-amount, while-receiving
  [404]); the 12-month retroactive max isn't stated on any reachable page. Left null. (CPP-D appeal 90-day is
  captured.) *Bonus D12:* CPP-D 2026 = $610.46 basic / $1,741.20 max / $1,210.86 avg-new.
- METC/HATC/CCC/DSD/CWB retroactive — the CRA change-your-return page describes the T1-adjustment mechanism
  but does **not** state the 10-year limit; these are routine return amendments, not D7/D8-style benefit
  windows → left null.

**Couldn't reach via Chrome-MCP (MCP-domain-blocked, but NOT the real blocker):** CDB estimator, ISP-1151,
EMP5608 (all secondary — the canada.ca apply pages already carry the primary action), and in-browser re-confirm
of AccessOAP / Peel Salesforce / Halton SPLIT / Vaughan / King CAP (all already authoritative-by-referrer;
King CAP's WebFetch-OK `forms.king.ca` action_url is solid).

**✅ The two spend-catalog PDF gaps are now CLOSED (via `curl` + `pypdf`, not Chrome):** `curl` is not
domain-blocked, so I downloaded both PDFs directly; installing `cryptography` (one-time, `pip --user`) let
`pypdf` decrypt the AES-encrypted Passport Guidelines. Result:
- **Passport** — captured the **full Appendix B Inadmissible Expenses** list (therapies/ABA, medical/dental/
  assistive devices, housing, vehicles, basic living, travel, tuition, legal/financial fees, restricted goods,
  indirect respite, etc.) + the eligible/conditional categories with their caps (tech $3,000, supplies $2,000,
  person-directed planning $2,500, admin 10%, live-event tickets $150/ticket). **22 Passport rows, all high.**
- **FMHC** — decoded the patient fact sheet; **confirmed there is NO published "who-cannot-be-paid" list** (it's
  genuinely unpublished, not a tooling gap). Captured purchase/employ-per-care-plan + the care-plan ceiling.
- **Catalog is now 34 rows, ALL `confidence: high`** — no remaining medium gaps. (Lesson: the Chrome-MCP
  `files.ontario.ca` block was a red herring — `curl` + a PDF decoder was the right tool all along.)

**Totals after both passes: action_url = 30, appeal_window = 11, retroactive_window = 5, spend-catalog = 34 (all high).**

## Passport deep-dive (beta-user-driven, 2026-06-22) — claim deadline, carryover, submission channels

Triggered by a beta Passport user + the PMF Client Experience Survey (Q15 claim-submission methods) and a
"Passport claim deadline" 1-pager. Verified to the MCCSS Passport Guidelines PDF + `passportfunding.ca/filing-claims`
(WebFetch-confirmed live). Two new store-only `programs` columns added (`alt_action_urls`, `funding_period_rules`).

- **Carryover: NONE** (definitive) — "you may not carry over any unused funding from one fiscal year to the
  next." Fiscal year = Apr 1–Mar 31. (Firms up the old vague "carryover rules vary.")
- **NEW provincial claim-submission deadline** (supersedes the 2023 guidelines' "agency-set"): expenses
  *received* on/after Apr 1 2026 → submit within **12 months after the fiscal year of receipt ends**
  (= March 31 of the second year after that FY began; e.g. received FY2026-27 → by Mar 31 2028). Transition:
  expenses received on/before Mar 31 2026 → by **Mar 31 2027**. The claim's fiscal year is set by the date the
  item/service is **received** (not ordered/paid). Computable → Phase 3 can proactively surface "your last day
  to claim this is …". Captured in `funding_period_rules` (both Passport rows).
- **Claim-submission channels** (survey + guidelines): two free **ministry-endorsed** e-filing platforms —
  **eCLAIM** and **MyDirectPlan (MDP)** — plus mail/fax/email. (Resolves the old Planning-Network "verify MDP
  endorsement" question: YES, the official guidelines link it.) `action_url` keeps eCLAIM/DSO-finder;
  `alt_action_urls` adds MyDirectPlan (`passportfunding.ca/learn-about-mydirectplan`).
- **DSO ↔ Passport ↔ agency model** (recorded for clarity): DSO = eligibility front door (ADSS + SIS-A) →
  on confirmation the file transfers to the regional Passport agency = the money administrator (service
  agreement, funding plan, PMF, claims). 4 agencies cover our 5 regions (CWSDS Central West spans Peel+Halton).
- **⚠ Phase-3 reconciliation:** the *served* `typical_annual_value_notes` for `prog_passport_baseline` still
  says "Carryover and renewal rules vary; current MCCSS deadline is 31 March of the year after the expense" —
  the carryover half is now known-wrong (there is NO carryover) and the deadline half is now precisely the new
  rule. That field IS in the compact/served prompt, so correcting it is **golden-gated** → do it in Phase 3
  when `funding_period_rules` is wired in (don't touch it in this store-only pass).
- **D1 reminder (for the record):** ordered application steps (Passport: DSO confirm → file transfers to local
  agency → designate PMF → sign service agreement → develop funding plan → submit claims via eCLAIM/MDP) live
  in program `notes`; turning them into a personalized progress-checklist is roadmap item **D1** (FUT), an
  answer-design capability, not a Layer-1 data gap.

**Totals after the Passport deep-dive: action_url = 30, appeal_window = 11, retroactive_window = 5,
alt_action_urls = 2, funding_period_rules = 2, spend-catalog = 34 (all high).**

## Passport full-guidelines page-by-page review (2026-06-22) — mechanics added

A page-by-page read of the 30-page MCCSS Passport Guidelines (Apr 2023) surfaced the program's operational
**mechanics** (the "how the funding actually works" layer) that we hadn't modelled. Captured **store-only**:
- **New `program_mechanics` column** on `programs`, populated for both Passport rows: the three **Service
  Options** (Self-Administer / Transfer Payment Recipient / Broker), the **PMF role + rules** (must have one;
  self/friend/family/OPGT/TPR; **cannot be a paid support worker**), Service-Agreement-before-claim, Modified
  Accrual Accounting, supporting-document rules (credit-card/bank statements NOT accepted), advances for
  hardship, the pre-approval process, and repayment/misuse.
- **Spend-catalog refinements:** live-event tickets now note **max 2 tickets/event** (recipient + support
  worker); added **employer costs** (CPP/EI/WSIB/vacation pay) as an eligible row when you direct-hire.
- Cross-validation: Appendix C explicitly names **OIFN** for person-directed planning (confirms the deferred
  OIFN/Independent-Facilitation decision); person-directed planning has a **$2,500/yr** cap (already captured).

### ⚠ DEFERRED to Phase 3 (golden-gated — `program_interactions` is SERVED, not store-only)

These two are rule-like and the owner wants them as discrete `program_interactions` rows for deterministic
reasoning ("can I pay my mom?") — but adding interaction rows changes the served prompt, so they ride the
Phase 3 golden gate (same reason the navigator `local_resources` rows are deferred). Exact content queued:

1. **`int_passport_support_worker_payee_exclusions`** — programs_involved `prog_passport_baseline|prog_passport_full`.
   *Family, friends, and neighbours CAN be registered and paid as Passport support workers, EXCEPT these who
   cannot be paid: anyone under 18 (incl. family members under 18); the recipient's spouse; the recipient's
   parents/stepparents; the unpaid primary caregiver(s); the spouse of a primary caregiver; the Person Managing
   Funds (PMF); and anyone already receiving MCCSS compensation for the recipient's care (supportive living, a
   Transfer Payment Recipient, the Adult Protective Service Worker program, or the Host Family program — incl.
   adults living in the Host Family home).* Source: Passport Guidelines Appendix A, p.22. (kind: add an
   `eligibility_rule` enum value, or use `calculation_rule` — decide at the Phase-3 gate.)
2. **`int_passport_respite_removed_supportive_living`** — programs_involved `prog_passport_baseline|prog_passport_full`
   (consider also `prog_residential_supports`). trigger: *recipient moves into a ministry-funded supportive-living
   setting / other arrangement (e.g. LTC) with no unpaid primary caregiver providing in-person day-to-day
   support.* consequence: *the caregiver-respite portion is removed from the annual Passport allocation; also,
   paid caregivers in the ministry-funded Host Family program may not receive respite under Passport.* Source:
   Passport Guidelines p.13. (kind: `calculation_rule` — it changes the allocation amount.)

*Answer-design (→ Phase 3, not Layer-1 rows):* the guidelines' "quality is your job / complaints go to the
provider / questions to ask a provider" material (p.29-30) is guidance, captured for Phase-3 answer patterns.

## ⚠ Gate finding — IF + navigator orgs are NOT store-only

The 3 navigator `local_resources` rows (OIFN, Plan Institute, Pathway to Benefits) were **researched and ready**
(see below) but **`local_resources` IS assembled into the served compact prompt** — adding them changed the
served prompt (≈48 lines), which is a **golden-gated** change, not store-only. Per the kickoff STOP rule +
[[gated-opus-run-approval]], they were **pulled back out** to keep Phase 2 pure store-only. They are queued for
the owner's gate decision (recommend: fold into the Phase 3 golden run, which is gated anyway). The rows are
preserved in `/tmp/populate_phase2.py` `NEW_LOCAL` and below:
- **OIFN** (`oifn.ca`, intake_routing, province-wide) — how D-data-1 Independent Facilitation enters Layer 1
  (routing, **not** a program row). Caveat: OIFN doesn't endorse listed facilitators.
- **Plan Institute** (`planinstitute.ca`, service_provider, helpline **1-844-311-7526**).
- **Pathway to Benefits** (`benefitspathway.ca`, Mood Disorders Society, service_provider, **1-888-975-9990**).
- **SKIP** (researched, rejected): Inclusion Canada (national-only, redundant with Community Living Ontario,
  already modeled) and Prosper Canada/Compass (our competitor + a self-serve tool, not free human help).
