# Ottawa — Modality 03_cmsm (Service System Manager layer) — findings

All read 2026-08-21. Ottawa is a single-tier City acting as its own CMSM (O.Reg 367/11 Sch. 2
item 24 — see Phase A). Lead: Sonnet 5 (claude-sonnet-5, thinking off), working directly on
Silos 1, 4 and 6. Two Sonnet-5 sub-agents (declared in the hunt file) covered Silo 2 (Housing)
and Silos 3+5 (Children's Services; Long-term care & community support). This file merges all
three streams, organised by silo. Duplicate finds (Residential Services Homes was independently
found by both the lead and the housing sub-agent) are consolidated into one block.

---

## Silo 1 — Ontario Works / Employment and Social Services discretionary layer

### Essential Health and Social Supports (EHSS) — Ottawa's combined discretionary health + housing-crisis fund
- **What it is:** Ottawa's single umbrella discretionary-benefits program — it combines what
  other areas split into two funds (a Toronto-style Housing Stabilization Fund + a separate
  health-benefits program). EHSS covers rent arrears/eviction prevention AND the classic
  discretionary health-benefit basket (dental, eyeglasses, medical supplies/ADP top-ups,
  prescription-drug deductibles, funerals) in ONE program with ONE intake door.
- **Who runs it:** City of Ottawa, Employment and Social Services (Community and Social
  Services). Delivered through the "Apply for financial assistance" family of pages plus the
  dedicated "Help paying for health services" sub-section.
- **Which municipality:** Ottawa (city-wide; single intake via 3-1-1).
- **Catchment:** City of Ottawa residents ("Proof that you live in Ottawa such as a rent
  receipt, lease, mortgage document, hydro bill").
- **Disability hook (quoted, load-bearing):** "EHSS may help to pay for things like: …
  **Assistive Devices Program (ADP) 25% consumer contribution** … **Bathroom aids** … Surgical
  and diabetic supplies …" (quote independently confirmed by the housing sub-agent). Critically,
  ODSP recipients are explicitly IN, not excluded: **"If you are receiving Ontario Works or
  ODSP, talk to your case worker. A case worker must first approve your application."** For
  people NOT on OW/ODSP, EHSS is its own income/asset-tested door (see amounts below) — this is
  the "income-based program with a genuine disability hook" pattern the brief asks to watch for,
  not a generic low-income fund that would exclude ODSP.
- **Ages:** Not independently age-gated; family/household-size based.
- **Cost / value — full item list assembled from the EHSS page + its four child pages (Dental
  health, Eyeglass and eye exams, Cost of medical supplies, Prescription drugs) + the "Health
  benefits — while receiving Ontario Works" page:**
  - **Dental:** Adults on OW or EHSS-eligible must first apply for the federal **Canada Dental
    Care Plan (CDCP)**; OW recipients then use a City dental clinic or a CDCP provider (City
    clinics will see clients in an emergency before CDCP approval comes through). Low-income
    non-CDCP-eligible people apply to EHSS directly. **ODSP recipients contact their ODSP
    worker for a dental card** (separate provincial channel, not routed through EHSS). Children
    17 and under go through the provincial **Healthy Smiles Ontario** program, not EHSS. City
    runs **four dental clinics**: West (1580 Merivale Rd, Suite 400), South (2525 St. Laurent
    Blvd, Suite 201), Downtown (40 Cobourg St), East (255 Centrum Blvd) — 613-580-3300.
  - **Eyeglasses/eye exams:** OW/ODSP recipients go through their case worker; everyone else
    applies to EHSS with family size, housing costs, income and asset details.
  - **Medical supplies / Assistive Devices Program top-up:** ADP itself is provincial (covers
    75% of specialized equipment/supplies for anyone with a valid OHIP card and a 6-month+
    disability need). Ottawa's own page states the residual-funder chain explicitly: **"Private
    insurance companies, service clubs and charitable organizations such as the March of Dimes,
    and Easter Seals may be able to help you cover additional costs. Social Services can help
    you when all other options are exhausted."** — i.e. EHSS/Social Services is the LAST-RESORT
    payer for the 25% ADP gap, after insurance and charity are tried.
  - **Prescription drugs:** Ontario Drug Benefit (automatic for OW/ODSP recipients, seniors,
    LTC/home-for-special-care residents, Home Care Program clients) and the Trillium Drug
    Program (low-income, deductible varies by family size/income — "usually a minimal pharmacy
    fee of $2 for each prescription"). The City "will look at your financial situation" to help
    with the Trillium/ODB deductible if a family can't afford it.
  - **Special dietary needs (already carried provincially as `prog_special_diet_allowance`):**
    Ottawa's own OW health-benefits page names it (chart of amounts linked to the provincial
    Special Diet Allowance policy directive) — confirms Ottawa delivers this via the standard
    3-1-1 → OW caseworker door; no separate Ottawa-specific amount.
  - **Pregnancy nutritional / breast-feeding allowance:** named on the same page, linked to the
    provincial policy directive — same delivery-confirmation, not a new amount.
  - **Medical transportation (mandatory OW benefit):** "You may receive money for transportation
    costs to attend medical appointments" if costs are **$15.00/month or more** and not already
    covered, for regular appointments with a health professional or a drug/alcohol recovery
    program.
  - **Financial thresholds for EHSS itself (non-OW/ODSP applicants), 2022 LICO-based:** assets
    $5,000 (single, 0 dependants) up to $8,500 (7 dependants) / $7,500–$11,000 with a spouse;
    income $25,909/yr ($2,159.08/mo) for 1 person up to $67,944/yr ($5,662/mo) for 7+.
- **How to apply:** Call 3-1-1 (English=1/French=2, then 4 for Community and Social Services;
  Bell Relay 7-1-1 or Canada Video Relay Service for D/deaf/hard-of-hearing/speech-disabled
  callers). Both spouses must attend the intake appointment. OW/ODSP recipients go through their
  case worker first. City will not reimburse an item/service already purchased before approval.
- **URLs (all LOADED-OK via r.jina.ai unless noted):**
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/essential-health-and-social-supports-ehss` — parent, 200
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/help-paying-health-services/dental-health` — 200
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/help-paying-health-services/dental-health/dental-care-adults` — 200
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/help-paying-health-services/dental-health/city-dental-clinics` — 200
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/help-paying-health-services/eyeglass-and-eye-exams` — 200
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/help-paying-health-services/cost-medical-supplies` — 200
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/help-paying-health-services/prescription-drugs` — 200
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/ontario-works/while-receiving-ontario-works/health-benefits` — 200 (mandatory-benefit list: medical transportation, special diet, pregnancy/breastfeeding)
- **Contact:** 3-1-1, Mon–Fri 8:30am–4pm (dental clinics 613-580-3300 separately).
- **Currency evidence:** Live intake wizard with current LICO thresholds (2022 vintage, stated
  as such — flag for Phase B drift check); dental page's CDCP-first routing reflects the current
  (2024+) federal CDCP rollout, a genuinely current operational fact, not boilerplate.
- **Confidence:** HIGH.
- **Modality + provenance:** Direct URL probing of ottawa.ca's Family and Social Services
  navigation tree via r.jina.ai, cross-checked against a WebSearch that surfaced the EHSS page
  name. (Core EHSS/rent-arrears framing independently corroborated by the housing sub-agent,
  who found the same page via a different WebSearch query — see that stream's write-up above.)
- **Already carried?** `grep -i "essential health and social supports\|EHSS"
  data/programs.csv data/local_resources.csv` — no hits. Genuinely new. `prog_special_diet_allowance`
  and ADP itself are already carried provincially — this row is the LOCAL delivery mechanic
  (last-resort payer, dental-clinic locations, CDCP-first routing), not a duplicate.

### Funerals — separate application door under EHSS/OW
- **What it is:** A distinct application process (own City page, own phone-menu selection) for
  burial/cremation costs of a person who dies while on OW/ODSP, or while low-income and
  EHSS-eligible/receiving.
- **Who runs it:** City of Ottawa, Employment and Social Services.
- **Which municipality:** Ottawa.
- **Catchment:** "A resident of the city of Ottawa" at time of death.
- **Disability hook:** Gate is the deceased's assistance status, not a diagnosis: eligible if
  "Getting Ontario Works or the Ontario Disability Support Program (ODSP) **or** Low income and
  eligible or receiving Essential Health and Social Supports."
- **Ages:** Not age-gated (any deceased resident meeting the assistance/income test).
- **Cost / value:** **No dollar figure published** (unlike the provincial OW policy-directive
  guideline of $2,250) — amount is set case-by-case by a case worker weighing the deceased's
  assets/income/RRSPs/life insurance; the City recovers costs from the estate afterward and
  withholds the Proof of Death Certificate (up to 6 months) until recovery is complete. Family
  may add extras (flowers, notices) at their own expense.
- **How to apply:** Call 3-1-1 → 4 (Community and Social Services) → 3 (Ontario Works). Outside
  Ontario: 1-866-261-9799. Invoices must be received within 30 days of application.
- **URLs:** `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/funerals` — LOADED-OK, 200.
- **Contact:** 3-1-1, or 1-866-261-9799 outside Ontario.
- **Currency evidence:** Live intake page with current phone-menu routing and the same 30-day
  invoice rule stated twice.
- **Confidence:** HIGH.
- **Modality + provenance:** Found in the ottawa.ca "Apply for financial assistance" navigation
  list; loaded directly.
- **Already carried?** `grep -i funeral data/programs.csv data/local_resources.csv` — funeral
  benefits exist as OW policy-directive knowledge and other areas' discretionary-benefit rows
  (e.g. Simcoe's `prog_simcoe_discretionary_benefits` bundles funerals in); no Ottawa-specific
  row. New for Ottawa (or a sub-note on EHSS, verifier's call).

### Home Support Services — homemaking subsidy (documented medical need)
- **What it is:** A means-tested homemaking/housekeeping subsidy for someone with a documented
  medical reason preventing them from doing housekeeping tasks and with little/no informal
  help. Administered through the same OW/ESS "apply for financial assistance" family as EHSS,
  though functionally closer to a community-support service than a discretionary health benefit
  — noted here since I (lead) found it while sweeping this section; flagged for the verifier to
  file wherever makes most sense (Silo 1 or adjacent to Silo 5's community-support finds).
- **Who runs it:** City of Ottawa, Community and Social Services.
- **Which municipality:** Ottawa.
- **Catchment:** Proof of living in Ontario (not a visitor/tourist); implicitly Ottawa via the
  3-1-1/case-worker intake.
- **Disability hook (quoted):** "Have a documented medical reason that prevents you from doing
  homemaking tasks on your own" + "Have little or no help with housekeeping tasks. For example,
  you live alone and have no family close by."
- **Ages:** Not age-gated on the page.
- **Cost / value:** Income/asset-tested on the same EHSS scale (2022 LICO; assets $5,000–$11,000
  by family size, income $25,909–$67,944/yr). No dollar amount for the service itself is
  published — eligibility determined by case-worker home visit.
- **How to apply:** Call 3-1-1 → 4 (Community and Social Services). Eligibility can only be
  determined after a home visit.
- **URLs:** `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/home-support-services` — LOADED-OK, 200.
- **Contact:** 3-1-1, Mon–Fri 8:30am–4:30pm.
- **Currency evidence:** Live intake wizard, same LICO table as EHSS (2022 vintage).
- **Confidence:** HIGH on existence/eligibility text; MEDIUM on how it should be filed relative
  to Silo 5's community-support programs (a verifier judgment call, not a sourcing gap).
- **Modality + provenance:** Found via the ottawa.ca "Apply for financial assistance" navigation
  list; loaded directly.
- **Already carried?** `grep -i "home support services\|homemaking" data/programs.csv
  data/local_resources.csv` — no direct hit for an Ottawa-equivalent municipal homemaking
  subsidy. New for Ottawa.

### Assistance for Children with Severe Disabilities (ACSD) — Ottawa's page is a pure router, not a local program
- **Checked and excluded as a distinct row:** Ottawa's ACSD page under "Apply for financial
  assistance" contains no local delivery mechanic — it is three bullet points (travel to medical
  appointments, special shoes/clothes, parental relief/respite) and a single link out to the
  provincial Ministry of Children, Community and Social Services site. **No Ottawa-specific
  intake, amount, or contact.** ACSD is already carried as `prog_acsd` (provincial). Not shipped
  as a separate Ottawa row — noted per the brief's one-line rule for something tripped over but
  out of scope.

### Temporary Care Assistance / Emergency Assistance — checked, generic, no disability hook
- **Temporary Care Assistance:** a kinship/informal-caregiver benefit for someone caring for
  another person's child (custody arrangement through CAS or courts) — no disability gate found.
  Out of scope per the brief (generic, no disability hook).
- **Emergency Assistance:** a general crisis fund for any Ontario resident "in a crisis or
  emergency" — does not exclude ODSP recipients but has no disability-specific hook or amount
  published (routes to `ontario.ca/page/apply-emergency-assistance` for online applicants).
  Out of scope as a standalone row; noted as a general safety-net fact only.

---

## Silo 2 — Housing (from the housing sub-agent; see hunt file for full method)

### The Social Housing Registry of Ottawa (Centralized Wait List / RGI intake)
- **What it is:** The single centralized waiting list for rent-geared-to-income (RGI) social
  housing across the whole city — the front door before RGI housing, COHB, or a supportive-
  housing unit from a Registry-member provider.
- **Who runs it:** **NOT the City directly and NOT Ottawa Community Housing Corporation** — an
  independent non-profit, **The Social Housing Registry of Ottawa ("The Registry")**, operating
  under the Housing Services Act, 2011, board drawn from Ottawa's community-housing
  organizations. Quoted: "While The Registry supports applicants, it does not operate or offer
  affordable housing itself." The City's Housing Services Branch funds/administers the overall
  program; intake/waitlist is delegated to this arm's-length body.
- **Which municipality:** Ottawa (city-wide; 51 member non-profit housing organizations).
- **Catchment:** "our role within the constellation of community housing organizations is to
  maintain a centralized list of people awaiting subsidized housing in Ottawa."
- **Disability hook — two distinct mechanisms, do not collapse:**
  1. **Local Priority Access Status (LPAS) – Life-Threatening Medical**: "if you or someone in
     your household has a terminal illness or life-threatening medical condition that is made
     worse by your current housing situation." Physician sign-off required. Priority holders get
     30% of available RGI units in year 1, 50% after.
  2. **Accessible/Modified Unit form** — a separate unit-*matching* mechanism: "If any member of
     your household has specific housing needs, please make sure these are clearly indicated on
     your application... an Accessible/Modified Unit form may be completed by a qualified health
     professional."
- **Ages:** Household application; no applicant age floor/ceiling stated.
- **Cost / value:** Free to apply. RGI rent = 30% of household income (AFNI). Asset limits
  (since 2023-07-01): $50,000 single-person / $75,000 for 2+. Household Income Limits (HIL) by
  bedroom count: 1-bed $50,000, 2-bed $60,000, 3-bed $72,000, 4+-bed $92,500.
- **How to apply:** "Application for Rent-Geared-to-Income Housing in Ottawa" via The Registry;
  mail/drop off to Suite 110, 240 Catherine St, Ottawa ON K2P 2G8 (not accepted by fax/email).
  ~10,000 households on the list; waits "up to five (5) years or more."
- **URLs:** `family-and-social-services/housing-and-homelessness/subsidized-housing` (parent),
  `.../subsidized-housing/rent-geared-income-assistance`, `.../subsidized-housing/facts-glance`,
  `housingregistry.ca/`, `housingregistry.ca/the-process/` — all LOADED-OK.
- **Contact:** 613-526-2088 (application status), Suite 110, 240 Catherine St, Ottawa ON K2P 2G8.
- **Currency evidence:** 2023-07-01 asset/HIL rule change is dated; Accessible/Modified Unit form
  PDF filename dated 2025-07; Life-Threatening Medical form PDF filename dated 2025-06.
- **Confidence:** HIGH.
- **Modality + provenance:** WebSearch → Phase A's known ottawa.ca housing tree → housingregistry.ca.
- **Already carried?** No hits for Ottawa Community Housing / centralized waiting list / Social
  Housing Registry anywhere in `data/`. Every other onboarded area carries its own RGI-class row
  (Hamilton Access to Housing, Peel Housing Subsidy, Toronto Access to Housing, Halton HATCH,
  York Subsidized Housing, Simcoe Subsidized Housing) — Ottawa did not yet. Genuinely new.

### Canada-Ontario Housing Benefit — Ottawa local administration (COHB)
- **What it is:** Portable monthly rental subsidy for the private market (follows the household,
  not the unit) — distinct from RGI. Delivered as part of Ottawa's Rent Supplement Program.
- **Who runs it:** City of Ottawa, Housing & Homelessness Services. Council report
  ACS2024-CSS-GEN-014 (Community Services Committee 22 Oct 2024 / Council 30 Oct 2024): "the
  Director, Housing & Homelessness Services continue[s] to administer the Canada-Ontario Housing
  Benefit Program in accordance with the provincial guidelines." COHB itself is a provincial/
  federal design (National Housing Strategy, 2019); Ottawa is the local delivery agent — same
  pattern as Toronto/Peel/Hamilton's already-carried COHB rows, but COHB is delivered per-CMSM,
  so each city needs its own row.
- **Which municipality:** Ottawa (city-wide); benefit is portable anywhere in Ontario once
  approved.
- **Disability hook (quoted):** Priority groups include **"Seniors Aged 60+ and People with
  Disabilities."** The 2024 council report restates it as a sub-bullet under "Households
  Experiencing or At-Risk of Homelessness": "...including: Seniors Aged 60+ and People with
  Disabilities; Indigenous Persons; Young Adults; Newcomers." ⚠ **Ambiguity flagged, not
  resolved:** whether this is one combined 60+-and-disabled category or two independent
  qualifying routes (age 60+ OR has a disability, any age) could not be settled from the text
  read — flag for the verifier. If disjunctive, this covers the 0–65 population directly.
- **Cost / value:** Monthly benefit = gap between (30% of household AFNI ÷ 12) and (80% of
  Ottawa's average market rent). Program figures (dated council report): **$11.8M total
  allocated since the 2020-21 launch; $2.2M for 2024-25, estimated ~247 households, average
  monthly subsidy $954.** Additional $1.8M allocated 2023-24 for asylum claimants.
- **How to apply:** No separate application — must already be on The Social Housing Registry's
  Centralized Wait List; COHB is **"by invitation only"** to priority-group households, oldest
  application dates first, "limited funds – first-received-first-served." Household is removed
  from the RGI wait list once approved for COHB.
- **URLs:** `.../subsidized-housing/rent-supplement-program` (redirects to
  `rent-supplement-program-tenants`), `.../subsidized-housing/portable-housing-benefit` (same
  program, alternate City label), council report PDF `escribemeetings.com/filestream.ashx?DocumentId=208197`
  — all LOADED-OK.
- **Contact:** Kale Brown, Acting Director, Housing & Homelessness Services,
  613-580-2424 ext. 33014, kale.brown@ottawa.ca (staff/escalation contact); applicant-facing door
  is the Registry, 613-526-2088.
- **Currency evidence:** Council report gives sequential dated amendments (2020/2022/2023/2024)
  and the most recent allocation year (2024-25) with dollar figures.
- **Confidence:** HIGH on existence/administration/funding; MEDIUM on the exact disability-
  eligibility boundary (ambiguity above).
- **Already carried?** `grep -i "COHB\|Canada-Ontario Housing Benefit"` hits Toronto
  (`prog_toronto_cohb`), Peel (`prog_peel_cohb`), Hamilton (`prog_hamilton_cohb`) only — no
  Ottawa row. Genuinely new, same program class.

### Ontario Renovates program — Homeowner stream (City of Ottawa)
- **What it is:** The home-repair/accessibility-modification forgivable-loan-and-grant program
  the brief specifically asked about. **Ottawa HAS one** — resolves the coverage-grid cell.
- **Who runs it:** City of Ottawa — Housing Solutions, Real Estate and Investments Services,
  delivering provincial COCHI/OPHI funding locally.
- **Which municipality:** Ottawa (city-wide).
- **Catchment:** "You own a home in the City of Ottawa as your sole and principal residence."
- **Disability hook (quoted):** "The Ontario Renovates homeowner program provides financial
  assistance to low-income seniors and to persons with disabilities for essential repairs and
  accessibility modifications to support independent living." Three independent qualifying
  routes (any one suffices): "You are 65 years of age or older / **You have a disability** /
  **You live with a senior or a person with a disability**" — a family with a disabled member
  under 65 qualifies on the disability route without needing to hit 65.
- **Ages:** No age floor on the disability route; 65+ is an alternate route, not the only one.
- **Cost / value:** Up to **$20,000 total**: a 10-year forgivable loan of $15,000 for essential
  repairs and/or accessibility modifications, PLUS a $5,000 grant for accessibility modifications
  only (ramps, handrails, chair/bath lifts, height-adjusted countertops). Home-value ceiling
  $670,908 (MPAC-assessed). Household income ceiling by size: 1 person $40,000 up to 7+
  $109,000. **Funding is time-limited: "available … until March 31, 2027."**
- **How to apply:** Verified project quotes required before approval; work started before
  approval is not eligible; applicant must own/live in the home for the full 10-year forgiveness
  period.
- **URLs:** `.../housing-and-homelessness/ontario-renovates-program` (parent),
  `.../ontario-renovates-program/homeowner` (child, all 6 wizard tabs read) — LOADED-OK. Two
  sibling streams exist (private rental, not-for-profit rental) but are provider/landlord-facing,
  not chased to full depth.
- **Contact:** 613-580-2424 ext. 12300, TTY 613-580-2401, ontariorenovates@ottawa.ca.
- **Currency evidence:** Explicit funding sunset date (March 31, 2027) and specific MPAC
  home-value ceiling are live, dated operational parameters.
- **Confidence:** HIGH.
- **Already carried?** Hamilton (`prog_hamilton_ontario_renovates_pwd`), Peel
  (`prog_peel_renovates`), York (`prog_york_home_repair_program`), Simcoe
  (`prog_simcoe_ontario_renovates`) all carry this class — no Ottawa row. Genuinely new, same
  class.

*(Residential Services Homes / domiciliary hostels — the fourth housing-silo target,
"supportive housing streams" — is consolidated into Silo 6 below, since both the housing
sub-agent and the lead independently found it and it maps most directly onto the brief's
residential-care/domiciliary-hostel class.)*

**Lower-confidence lead, not shipped:** Red Maple Supportive Residence / Justice Transition Home
(John Howard Society of Ottawa) — transitional supportive housing for adults with developmental
disabilities and complex needs leaving correctional facilities. Funding source (City vs.
provincial justice-system transfer payment) could not be established from the operator's own
page. `johnhoward.on.ca/ottawa/services/residences/` — LOADED-OK. Do not ship without settling
the funder question.

**Explicitly excluded:** Ottawa Salus Corporation supportive housing (mental-health focused) —
reads as Ministry-of-Health/Ontario-Health-funded, no stated City funding link. Not a City
program for this silo's purposes.

---

## Silo 3 — Children's Services (from the children/LTC sub-agent; see hunt file for method)

### Ottawa Child Care Fee Subsidy — local delivery mechanic (depth on the existing provincial row)
- **What it is:** Ottawa's operational mechanic for the province-wide Child Care Fee Subsidy's
  disability/extra-support-needs door — a DEPTH fact for the already-carried
  `prog_child_care_fee_subsidy` row, not a new program.
- **Who runs it:** City of Ottawa Children's Services (the CMSM), directly.
- **Catchment:** Must "Live in Ottawa."
- **Disability hook (quoted):** "**Parent/Caregiver or Child is a person with a special or
  social need** — Child Care Fee Subsidy program will provide you with a medical form to be
  completed by your doctor." Separately, the general child-care APPLICATION (not the
  fee-subsidy application) has its own non-mandatory "Children with special needs" step feeding
  inclusion supports (see CISS below) — a second, independent door.
- **Ages:** ⚠ Ottawa's own "About" page states the base subsidy is for "a child who is
  12 years-old or younger" — NARROWER than the provincial base row's stated <18 extra-support
  extension language. Flagged discrepancy for the verifier to reconcile against the existing
  provincial row.
- **Cost / value:** Same provincial fee-minus-family-contribution formula; Ottawa's
  CWELCC-enrolled rate is capped at $22/day as of Jan 1, 2025.
- **How to apply:** Secure a licensed (CWELCC-enrolled for ages 0–5) child-care space via the
  City's online portal first, then submit the fee-subsidy application; for the special/social-
  need door, Children's Services issues a medical form for the family doctor.
- **URLs:** `.../childrens-services/get-help-your-child-care-costs` (About),
  `.../child-care-fee-subsidy/check-your-eligibility-child-care-fee-subsidy`,
  `.../child-care-fee-subsidy/apply-child-care-fee-subsidy` (carries the "special or social
  need" quote), `.../childrens-services/apply-child-care` (carries the "Children with special
  needs" application-step quote) — all LOADED-OK.
- **Contact:** ChildrensServices@ottawa.ca, 613-580-2424 ext. 24100 (medium confidence — search-
  snippet sourced, page not independently re-loaded).
- **Confidence:** HIGH on the mechanic; MEDIUM on the age-12-vs-18 discrepancy (needs a
  verifier decision).
- **Already carried?** `prog_child_care_fee_subsidy` (provincial base row) and
  `prog_york_child_care_fee_subsidy` (York has its own standalone row, a different pattern than
  a shared-row-with-notes) exist; no Ottawa note yet. Note this is a DEPTH addition.

### Children's Inclusion Support Services (CISS) — Ottawa's delivery of Special Needs Resourcing
- **What it is:** The funded stream placing Resource Consultants, Behaviour Consultants and
  Inclusion Facilitators into licensed child-care settings — Ottawa's local delivery of the
  province-wide Special Needs Resourcing program (`prog_special_needs_resourcing` already
  carried; local brands elsewhere: Hamilton "Children's Inclusion Services"/CLH, Toronto "Every
  Child Belongs", Peel "PIRS", Halton "Children's Developmental Services"+ErinoakKids, York
  in-house "Inclusion Support Services").
- **Who runs it:** **Andrew Fleck Children's Services** (a large multi-service Ottawa non-
  profit), branded "Children's Inclusion Support Services (CISS)," City of Ottawa Children's
  Services-funded (itself funded via Ministry of Education Special Needs Resource funding).
  700 Industrial Avenue, Suite 600, Ottawa ON K1G 0Y9.
  - ⚠ **Name collision, NOT a duplicate:** York Region separately uses "CISS" for an unrelated
    seniors' program (`prog_york_ciss`, Client Intervention and Support Services, 60+). Different
    org, different acronym expansion, different population — do not conflate.
- **Which municipality:** Ottawa (city-wide, English and French).
- **Catchment (quoted):** "provides support...to licensed child care programs (nursery schools,
  child care centres and home child care agencies) to promote the inclusion of children with
  special needs within the City of Ottawa."
- **Disability hook (quoted, CCEYA definition):** "A child whose cognitive, physical, social,
  emotional or communicative needs, or whose needs relating to overall development, are of such
  a nature that additional supports are required for the child." Both City and Andrew Fleck
  state explicitly: "A child does not require a diagnosis to be considered a child with special
  needs or to receive inclusion support."
- **Ages:** 0–12 (licensed child care age range per the City's search-indexed description).
- **Cost / value:** Free — "at no additional cost to families." Also funds "Enhanced Staff
  Support Funding" directly to the child-care PROGRAM (not the family) to hire a program
  assistant for a child meeting a higher support-need bar.
- **How to apply:** Not a direct family application — access via the licensed child-care
  program's referral (Resource Consultant develops a Program Inclusion Plan; an Individual
  Support Plan for the child when required). A family signals need at intake via the CCRAW
  (Child Care Registry and Waitlist) special-needs section; the provider then connects with
  CISS.
- **URLs:** `afchildrensservices.ca/childrens-inclusion-support-services/` (LOADED-OK, direct
  curl, `article:modified_time` = 2026-08-21 — same-day currency),
  `.../childrens-services/child-care-service-providers/inclusion-support-children-special-needs`
  (provider-facing), `.../childrens-services/special-needs-child-care/inclusion-support-children-special-needs`
  (family-facing — names CISS, the Inclusion Pedagogist Program, and CHEO as the three
  inclusion-support partners), `.../childrens-services/special-needs-child-care` (About) — all
  LOADED-OK.
- **Contact:** General ciss@afchildrensservices.ca. Intake/Training & Resources Director:
  Ginette Bédard, 613-736-1913 ext. 231, intake-ciss@afchildrensservices.ca. Also Meghan Scott
  ext. 284, Tara Matte ext. 229.
- **Currency evidence:** Same-day Yoast `article:modified_time` (2026-08-21).
- **Confidence:** HIGH.
- **Already carried?** Only the unrelated York "CISS" rows hit on grep — no Andrew Fleck, no
  Ottawa CISS. Genuinely new local delivery agent for `prog_special_needs_resourcing`, plus a
  candidate `local_resources.csv` row for Andrew Fleck Children's Services itself.

### First Words — Ottawa & Renfrew County Preschool Speech and Language Program
- **What it is:** Ottawa/Champlain's local delivery of the province-wide Preschool Speech and
  Language Program — free screening, assessment and therapy for preschoolers. The SLP half of
  the brief's Silo 3 item 3, distinct from (and a partner alongside) the Infant and Child
  Development Program, not the same service under two names.
- **Who runs it:** LED by **Pinecrest-Queensway Community Health Centre (PQCHC)** — quoted from
  CHEO's own page: "First Words is Ottawa's Preschool Speech and Language Program for children
  from birth to eligibility for junior kindergarten. This program, led by the Pinecrest-Queensway
  Community Health Centre (PQCHC)..." CHEO is a named community partner (referral intake via the
  CHEO Access Team), not the lead agency.
- **Which municipality:** Ottawa (city-wide) plus Renfrew County (outside this area's scope).
- **Catchment (quoted):** "First Words offers free preschool speech and language services to
  children ages 0 to school eligibility living in Ottawa and Renfrew County."
- **Disability hook:** Not diagnosis-gated — concern/functional entry, same pattern as ICDP:
  "You do not need a referral from a doctor/primary health care provider."
- **Ages:** 0 to Junior Kindergarten eligibility (birth to school entry).
- **Cost / value:** Free.
- **How to apply:** (1) online "First Words Communication Checkup" screening at firstwords.ca
  (15–30 min, no doctor needed), or (2) call the **CHEO Access Team, 613-737-2757** (fax
  613-738-4841). English/French; other languages via cultural interpreter.
- **Wait time (quoted):** "Our wait times vary but most children receive an assessment within
  six months."
- **URLs:** `firstwords.ca/`, `firstwords.ca/communication-checkup`,
  `cheo.on.ca/en/clinics-services-programs/first-words-program.aspx`,
  `pqchc.com/services/first-words` — all LOADED-OK, mutually corroborating.
- **Contact:** CHEO Access Team 613-737-2757 (fax 613-738-4841); Ottawa Public Health "613-
  PARENTS" (613-580-6744) for general child-development questions.
- **Confidence:** HIGH.
- **Already carried?** No hits for First Words/Pinecrest-Queensway/PQCHC anywhere in `data/`.
  New for Ottawa. ⚠ No existing base `prog_preschool_speech_language` row appears to exist the
  way `prog_icdp` does — may need a NEW program row rather than a depth-note; verifier to
  confirm.

### Infant and Child Development Program (ICDP) — Ottawa/Champlain delivery
- **What it is:** Ottawa's local delivery of the already-carried provincial `prog_icdp` row.
- **Who runs it:** **CHEO** directly — confirmed on the Ontario Association for Infant and Child
  Development's (OAICD) province-wide directory: **"CHEO Infant and Child Development Service /
  Service de Développement Ottawa."** Corroborates and sharpens Phase A's Champlain Healthline
  finding (CHEO CTC West Ottawa, Western Ottawa Community Resource Centre, 2 MacNeil Court 3rd
  Flr, Kanata ON K2L 4H7, Access Team 613-737-2757 / 1-866-391-2914). ICDP in Ottawa sits inside
  CHEO's CTC function, not a separately designated agency.
- **Ages:** 0 to school entry (ICDP's own cap; the CTC's "ages 18 and under" describes the CTC
  as a whole, not ICDP specifically — do not conflate).
- **Disability hook:** Same as the provincial row — "at risk of developmental delay," no
  diagnosis/doctor referral required.
- **Cost / value:** Free.
- **How to apply:** Referral via CHEO Access Team (613-737-2757 / 1-866-391-2914). A specific
  mailing address (395 Smyth Road) surfaced only via a WebSearch snippet, not independently
  loaded — MEDIUM confidence on that detail only.
- **URLs:** `oaicd.ca/infant-child-development-program` (LOADED-OK, directory listing),
  `champlainhealthline.ca/displayService.aspx?id=211262` (Phase A, LOADED-OK). No CHEO-first-
  party ICDP-specific page was independently located — flagged as a gap, not an absence.
- **Confidence:** MEDIUM-HIGH — delivering body corroborated on two independent sources, but no
  direct CHEO-first-party ICDP page loaded.
- **Already carried?** Only the base `prog_icdp` row; no Ottawa note yet. DEPTH addition.

---

## Silo 4 — Property-tax and water relief

Phase A already found the **Full property tax deferral program** at high depth (55+ on a
pension OR a person living with a disability receiving disability benefits; household gross
≤$59,397.64 (2026), CPI-indexed; owned ≥1 yr; principal residence; renew by Sept 30; 5%/yr
interest; non-refundable application + renewal fees). This pass adds the **full instrument set**
the brief asked for — cancellation vs. deferral are genuinely different things, and there is a
third, separate WATER instrument.

### Partial property tax deferral program — the tax-INCREASE-only sibling
- **What it is:** A second, distinct deferral program from the Full deferral Phase A found —
  this one defers only the YEAR-OVER-YEAR INCREASE in taxes, not the whole bill.
- **Who runs it:** City of Ottawa, Revenue Services.
- **Disability hook (quoted, identical gate to the Full program and to the water deferral
  below):** "Must meet one of the following criteria: A person 65 years of age or older OR A
  person 60-64 years of age and in receipt of an Allowance under the Old Age Security Act... OR
  A person 55 years of age or older and receiving either a pension or a pension annuity... OR
  **A person living with a disability and receiving disability benefits.**" The disability route
  has NO age floor — a person of any age on disability benefits qualifies.
- **Cost / value:** Relief = the tax increase over the previous year, capped at 75% of current
  assessed value. Real property tax increase must be **>$100 AND >5%** over the prior year to
  qualify at all. Interest 5%/annum on deferred amounts. Same income ceiling as the Full program
  ($59,397.64/2026, CPI-indexed), same $498,000 (2026) CVA ceiling, Residential/Farm class only,
  ≥1 year continuous ownership, no CRA/Crown liens.
- **Repayment trigger:** applicant no longer meets eligibility; property sold/transferred; death
  (unless a qualifying spouse survives — cannot transfer to the estate).
- **How to apply:** Online form (`ottawa.ca/en/forms/property-tax-and-water-utility-bill-deferral-program`
  — the SAME form covers both tax and water deferral, see below), email
  taxdeferralprogram@ottawa.ca, mail, or in-person by appointment (100 Constellation Drive, 4th
  floor East). Non-refundable application + renewal fees; legal/title-search costs charged to
  the tax account.
- **URLs:** `.../tax-adjustments-rebates-and-deferrals/partial-property-tax-deferral-program` —
  LOADED-OK, full eligibility/apply/contact text.
- **Contact:** 613-580-2444 (TTY 613-580-2401), taxdeferralprogram@ottawa.ca.
- **Confidence:** HIGH.
- **Already carried?** `grep -i "property tax deferral" data/programs.csv` — no Ottawa row.
  Other areas' property-tax relief classes are distinct instruments; genuinely new for Ottawa,
  and genuinely distinct from the Full deferral program already in Phase A's notes.

### Tax Relief: Unable to pay due to sickness or extreme poverty — CANCELLATION, not deferral
- **What it is:** A statutory tax CANCELLATION/reduction/refund instrument, legally and
  operationally distinct from both deferral programs above — this is the class the brief
  specifically asked to distinguish ("a deferral, a cancellation or a rebate — those are
  different things to a family").
- **Legal basis (quoted):** "Applications for tax relief may be made under Section 357 of the
  _Municipal Act, 2001_ for the following reason: (d.1) the applicant is unable to pay taxes
  because of sickness or extreme poverty."
- **Who runs it:** City of Ottawa, Revenue Services (Assessment Unit), reviewed by the
  Assessment Review Board's standard.
- **Disability hook:** Not disability-labelled by name, but functionally reaches a disabled
  household through "sickness" and required documentation explicitly includes "Disability
  Benefits" income statements (T4A–T5007) as substantiating evidence.
- **Cost / value:** No fixed threshold or amount — quoted directly: **"The provision... is not
  an assistance program; it is a technical provision to address the most extreme cases where all
  options to make payment have been considered and exhausted... the threshold for qualification
  set in law and by the Assessment Review Board is exceptionally high."** Two-step review: first
  whether there is an inability to pay, then whether it's due to sickness/extreme poverty. Does
  NOT address tax arrears from years before the year applied for.
- **How to apply:** Deadline = last day of February of the calendar year following the year
  being appealed. Requires CRA Notices of Assessment, T4 slips (incl. Disability Benefits),
  monthly expenses/bank/credit-card/mortgage statements for the appeal year, for all owners,
  spouse, and adult occupants.
- **URLs:** `.../tax-adjustments-rebates-and-deferrals/tax-relief-unable-pay-due-sickness-or-extreme-poverty`
  — LOADED-OK, full eligibility text (took several retries past an Incapsula bot-check — see
  hunt file). The general "Property taxes cancellation, reduction or refund" page (s.357/358)
  is a DIFFERENT, non-disability instrument (change of tax class, demolished buildings, clerical
  assessment errors) — do not conflate the two "cancellation" pages.
- **Contact:** taxadjustments@ottawa.ca, 613-580-2444.
- **Confidence:** HIGH on the legal instrument and its distinctness from deferral; the "high bar,
  no published amount" framing is itself the load-bearing fact for a family (i.e. don't oversell
  this as an easy win).
- **Already carried?** `grep -i "sickness or extreme poverty\|s\. 357"` — no hits. Genuinely new;
  worth carrying precisely because it is easy for a caregiver to confuse with the deferral
  programs (same policy area, same office, very different mechanics and bar).

### Water utility deferral program — the water-bill sibling, SAME disability gate
- **What it is:** A parallel deferral program for WATER UTILITY bills, using the identical
  disability/senior/pensioner eligibility gate as the property tax deferral programs. The two
  programs even share ONE application form.
- **Who runs it:** City of Ottawa, Revenue Services.
- **Disability hook (quoted, identical wording to the tax deferral programs):** "The City of
  Ottawa offers a deferral program for water utility bills for **low-income seniors and low-
  income people with disabilities**." Eligibility list is byte-identical to the property tax
  deferral's: 65+, OR 60–64 on OAS Allowance, OR 55+ on a registered pension, OR "**a person
  living with a disability and receiving disability benefits**" (no age floor on this route).
- **Cost / value:** Full deferral of water bill payment at 5%/annum interest (same rate as the
  tax deferrals); deferred amount is a lien under Municipal Act 2001 ss.319(4)/349(3). Same
  income ceiling ($59,397.64/2026) and same $498,000 CVA ceiling as the tax program, since it's
  the same applicant-eligibility gate.
- **How to apply:** **Same combined form** as the tax deferral —
  `ottawa.ca/en/forms/property-tax-and-water-utility-bill-deferral-program` — a household can
  register for "property tax, water utility bill or both" in one application. Enrolling cancels
  any active Pre-Authorized Debit (PAD) plan.
- **URLs:** `.../water-utility-bills/water-utility-deferral-program` (parent, overview quote),
  `.../water-utility-deferral-program/water-utility-deferral-program` (child, full eligibility/
  apply/contact) — both LOADED-OK.
- **Contact:** 613-580-2444, taxdeferralprogram@ottawa.ca.
- **Currency evidence:** Same 2026 dollar figures as the tax deferral pages, read the same day.
- **Confidence:** HIGH.
- **Already carried?** `grep -i "water utility\|water bill" data/programs.csv
  data/local_resources.csv` — no hits for any area's water-bill relief program. Genuinely new,
  and a useful cross-reference: this is exactly the "ask specifically about a class" pattern —
  water relief would have been missed entirely without checking the water-utility-bills section
  independently of the tax section.
- **Also checked and excluded:** the City's **Leak Assistance Program** (one-time interest-free
  payment plan for a high bill caused by a leak) — general homeowner relief, no disability or
  income gate found; out of scope.

---

## Silo 5 — Long-term care and community support (from the children/LTC sub-agent)

### City of Ottawa — municipally-operated long-term-care homes (operator role)
- **What it is:** The City directly owns and operates **FOUR** long-term-care homes — corrects
  the task brief's uncertainty about current count/status (not "at least one, possibly
  historically more" — currently FOUR, all operating). Also directly delivers an Adult Day
  Program inside two of its own homes — a genuine City-DELIVERED, not just City-funded,
  community support service.
- **Who runs it:** City of Ottawa (Long Term Care Services branch) directly — "not-for-profit,
  long-term care homes owned and operated by the City of Ottawa and accredited by Accreditation
  Canada."
- **Sites:** **Carleton Lodge** (161 beds, Nepean), **Centre d'accueil Champlain** (160 beds,
  Vanier — "dedicated to serving the needs of Ottawa's francophone population"), **Garry J.
  Armstrong** (180 beds, Central Ottawa, bilingual), **Peter D. Clark** (216 beds, Nepean). Total
  **717 City-operated beds**.
- **Disability hook:** LTC generally — "Nursing and personal care on a 24-hour basis," help with
  daily activities/mobility, secure units for residents needing them (dementia/behavioural). Not
  age-restricted by City policy (though skews 65+ in practice) — in scope for a 0–65 caregiver's
  care receiver needing 24-hour nursing/personal care.
- **Cost / value:** Standard provincial LTC accommodation-rate system applies uniformly at
  City-operated homes — no City-specific subsidy angle found. (Rate figures — basic
  $1,731.62/mo, semi-private $2,066.21/mo, private $2,438.81/mo, income-tested reduction
  threshold ~$27,338/yr effective July 1, 2026 — are WebSearch-snippet-sourced only, NOT
  independently loaded on a first-party page; MEDIUM confidence, re-verify before shipping.)
- **⭐ City-DELIVERED Adult Day Program (quoted):** "**Carleton Lodge and Centre d'accueil
  Champlain offer Adult Day Programs** for seniors who have dementia or face other barriers that
  prevent them from taking part in regular activities... The programs also provide a break for
  caregivers. To apply... contact the Home and Community Care Support Services Champlain or call
  310-2222 (no area code)." City delivers the program inside its own buildings/staff; the
  referral gate is still provincial (Ontario Health atHome/Champlain).
- **How to apply:** Standard provincial LTC application via Ontario Health atHome/Champlain; a
  family can name a City-operated home as one of up to 5 preferred homes.
- **URLs:** `.../housing-and-homelessness/long-term-care/care-and-services` (LOADED-OK, bed
  counts + Adult Day Program paragraph), `.../long-term-care/city-operated-homes/centre-daccueil-champlain`
  (LOADED-OK). Bare `.../long-term-care` root returned a "Pardon Our Interruption" bot-check
  interstitial via r.jina.ai (a blocked-200 recurring one layer up from ottawa.ca directly) — the
  specific sub-pages loaded fine.
- **Contact:** Long-Term Care Action Line 1-866-434-0144 (search-snippet sourced, not
  independently confirmed); Home and Community Care Support Services Champlain intake 310-2222
  (no area code) — a THIRD Champlain intake number beyond Phase A's two (1-833-515-1234 info
  line; 613-745-5525/1-800-538-0520 to request services) — worth reconciling.
- **Confidence:** HIGH on the four-home roster, bed counts, francophone/bilingual designations,
  and the City-delivered Adult Day Program. MEDIUM on rate figures and the Action Line number.
- **Already carried?** No hits for any of the four home names in `data/`. New — candidates for
  `local_resources.csv` (four homes, or one operator row) plus a note on the provincial LTC
  program row about the City's operator status.

### Community Funding Framework (CFF) — names disability explicitly; funding-source trap flagged
- **What it is:** A NEGATIVE/nuanced finding as much as a positive one. The City's CFF (funds
  the non-profit social-services sector) explicitly names **"People with disabilities"** as one
  of eleven priority groups — directly answering whether the City's own page names disability.
  But no CFF-funded program was found that is BOTH disability-specific AND delivers adult day
  programs/homemaking/medical transportation beyond what Phase A already captured (Snow Go/Snow
  Go Assist, Ottawa Hand in Hand).
- **The trap (quoted from Western Ottawa Community Resource Centre's own site):** WOCRC — the
  same agency that runs the City-funded Snow Go Assist subsidy (Phase A) and also delivers Meals
  on Wheels, Adult Day Program, Transportation, Foot Care, Telephone Assurance, Caregiver
  Support "for seniors and adults with a physical disability" — states plainly: **"We are a
  Health Service Provider (HSP) funded, in part, by Ontario Health."** Its Adult Day Program
  page requires referral "**through Ontario Health atHome (OHA)** and a confirmed diagnosis of
  dementia" — i.e. the referral gate and most of the funding for these community-support
  services is PROVINCIAL (already captured under the Champlain-region finding), even though the
  same agency, on the same webpage, ALSO delivers a genuinely City-funded program (Snow Go
  Assist). A family cannot tell which door is City-funded vs. provincial from the agency's site
  alone without reading each program individually.
- **Disability-inclusive framing found, not gated to seniors:** WOCRC's own service lines serve
  BOTH populations without an under-65 exclusion — e.g. West Carleton CSS serves "older adults
  (55+) **and adults with disabilities**"; Meals on Wheels serves "a senior or an adult living
  with a physical disability"; Transportation serves "seniors and adults living with physical
  disabilities." Evidence the SERVICE POPULATION includes under-65 adults with physical
  disabilities even where funding is provincial.
- **Verified absence (grain/method/source, per the brief's standard):** "A City-funded (as
  opposed to OHA-funded) adult day program, homemaking service, or medical-transportation
  service, branded as such, under the CFF, beyond Snow Go/Hand in Hand." Method: own-site read of
  WOCRC's full program page (the most likely candidate agency) + two WebSearch queries targeting
  City funding-recipient disclosures. Result: NOT FOUND at this grain, but **NOT asserted as a
  settled absence** — the 2024/2025 Community Funding annual-report PDFs (which likely list
  grant recipients by name/amount) were not opened, and EORC's own site was not independently
  checked (generalizing from one of the nine Snow Go network agencies). Flagged as an
  unexhausted lead, not a converged absence.
- **URLs:** `.../community-funding/overview` (priority-groups list, LOADED-OK),
  `.../older-adult-plan-funding/funding-information` (confirms OAP stream is seniors-only, out
  of population — LOADED-OK), `wocrc.ca/programs/seniors-and-adults-with-a-physical-disability/`,
  `wocrc.ca/program/adult-day-program/`, `wocrc.ca/program/meals-on-wheels/` — all LOADED-OK
  direct curl (no bot-block on wocrc.ca).
- **Confidence:** HIGH on the priority-groups list and the OHA-vs-City funding distinction.
  LOW-MEDIUM on whether an additional City-funded (non-OHA) CSS program exists beyond what's
  captured — genuinely unresolved, not a confident absence.
- **Already carried?** WOCRC and EORC are not carried at all yet (Phase A named them only inside
  the Snow Go table). Candidates for `local_resources.csv` if the lead wants standalone
  provider rows.

---

## Silo 6 — Residential-care / domiciliary-hostel class

### Residential Services Homes (domiciliary hostels) — City-funded board-and-lodging subsidy
*(Consolidated from independent lead + housing-sub-agent finds — both converge on the same
program, different depth.)*
- **What it is:** City-funded per-diem/board-and-lodging subsidy for adults living in privately
  or non-profit-operated "domiciliary hostel" residences requiring supervision to maintain
  independent living. **Ottawa's own page confirms the official equivalence:** "Residential
  Services Homes, also known as domiciliary hostels, are private or non-profit residences that
  provide long-term housing to vulnerable adults who require some supervision and services to
  maintain their independent living." Standing coverage-grid cell per the brief — SETTLED for
  Ottawa: it exists, and it is genuinely hard to find (buried under Housing & Homelessness, not
  under any disability-labelled section).
- **Who runs it:** City of Ottawa (Community Supports branch) sets standards ("Residential
  Service Homes Standards" PDF) and provides the subsidy; homes are privately or non-profit
  operated.
- **Which municipality:** Ottawa. "Be a resident of the City of Ottawa" is an explicit admission
  criterion.
- **Disability hook (quoted, admission assessment):** "Be a person living with **psychiatric,
  developmental, physical illness and/or disability** or frailty." Overview text: "Residents are
  typically living with a psychiatric, developmental or physical illness and/or disability."
  Squarely the project's target population.
- **Ages:** 18+ ("Be 18 years of age, or older"), no stated ceiling.
- **Admission-assessment eligibility, full list (a hard exclusion buried in the fine print):**
  resident of Ottawa; 18+; living with psychiatric/developmental/physical illness and/or
  disability or frailty; voluntarily agrees to placement; immigration status other than
  visitor/student/temp-work/sponsored; able to live in a group setting with safe/respectful/
  non-violent behaviour; **able to bathe, dress, toilet independently OR qualify for community
  care services to manage these needs** (i.e. some functional floor, but community-care support
  can bridge it); **able to walk and change position, or use an assistive device to do so,
  independently** — ⚠ a genuine mobility-independence clause, though slightly softer than
  Hamilton's equivalent since it explicitly allows an assistive device; able to manage
  outings/transportation independently (unless rural-location services are provided); compliant
  with medication/treatment plan or medically stable; compliant with any court-ordered/community
  treatment order; manages alcohol/substance use responsibly (or compliant with a prescribed
  addiction program); able to manage finances independently or consents to Power of
  Attorney/Public Guardian/Operator management.
- **Financial eligibility:** Persons on **OW or ODSP are "deemed financially eligible for the
  subsidy"** automatically — an explicit ODSP-inclusion signal, same pattern as EHSS. Others
  qualify if assets <$40,000 and net monthly income <$2,101.07 ("subject to change"). Couples
  are assessed as separate applicants regardless of living arrangement.
- **Cost / value:** Residents contribute their monthly income toward board and lodging, **less a
  $149/month personal-needs exemption** (i.e. the resident keeps $149/mo; the rest goes to
  the operator, topped up by the City subsidy). **Scale (2023-24 Homelessness Prevention Program
  Investment Plan, council report ACS2023-CSS-GEN-007):** the City allocates **~$7.6 million to
  approximately 950 beds across 25 Residential Services Homes (RSHs)**. A 2005-era council report
  cites a per-diem top-up of $41.86 — explicitly historical, NOT carried forward as a current
  figure (18+ years stale; do not ship). The City's open-data GIS layer
  (`open.ottawa.ca/datasets/residential-services-domiciliary-hostels`) lists **31 mapped
  locations**, info last updated 2024-09-12 — the discrepancy between 25 (funded, 2023-24
  report) and 31 (mapped locations, 2024) is worth noting to a verifier rather than silently
  picking one number.
- **Services included (quoted):** furnished rooms (mostly shared), 24-hour urgent response,
  medication management, meals and snacks, housekeeping and personal laundry, social/
  recreational activities, access to on-site and community-based services.
- **How to apply:** Read the Instruction Guide first (linked PDF); admission assessment +
  financial assessment process; applicant must be willing to share a room. A Residential Care
  Service Worker verifies information and matches the resident to a home via a database of
  services/features. A directory/virtual tour of homes exists at a City sub-page.
- **URLs (all LOADED-OK):**
  - `.../financial-and-social-assistance/apply-financial-assistance/residential-services-homes`
    (application wizard, all 7 tabs: Before you begin/Eligibility/What you need/Cost/Apply/
    What's next/Contact)
  - `.../housing-and-homelessness/residential-services-homes` (overview/description page — took
    several retries past an intermittent Incapsula bot-check; succeeded on retry)
  - `.../housing-and-homelessness/subsidized-housing/supportive-housing-program` (thinner,
    generic "Supportive housing" description page that routes to The Social Housing Registry —
    corroboration only, not a separate program)
  - `documents.ottawa.ca/sites/default/files/RSH%20Standards_EN.PDF` (Residential Service Homes
    Standards, linked, not independently extracted)
  - `open.ottawa.ca/datasets/residential-services-domiciliary-hostels/about` (GIS dataset
    metadata, 31 records)
  - `pub-ottawa.escribemeetings.com/filestream.ashx?DocumentId=127898` (2023-24 HPP Investment
    Plan council report, extracted via r.jina.ai — the $7.6M/950-beds/25-RSHs figures)
- **Contact:** 613-580-2424 ext. 26586, CommunitySupports@ottawa.ca.
- **Currency evidence:** Live dollar figures ($149 personal-needs allowance, $40,000/$2,101.07
  thresholds marked "subject to change") on a current intake wizard; the 2023-24 council report
  is the most recent dated funding figure found (a 2025/2026 update was searched for but not
  located — see hunt file).
- **Confidence:** HIGH.
- **Modality + provenance:** Independently found twice — by the lead via WebSearch
  ("City of Ottawa Ontario Works discretionary benefits... Ontario") which surfaced the EHSS
  page and, from its parent navigation, the "Residential Services Homes" application wizard; and
  by the housing sub-agent via WebSearch ("City of Ottawa supportive housing developmental
  disabilities mental health funded program Ontario"). Both converge on the same program.
- **Already carried?** `grep -i "residential care\|domiciliary hostel\|residential services
  homes" data/programs.csv data/local_resources.csv` — the only hits are Hamilton's
  `prog_hamilton_rcf_subsidy` (Residential Care Facilities Subsidy, "formerly the Domiciliary
  Hostels program" — the same CLASS, different city) and generic mentions elsewhere. No Ottawa
  row. Genuinely new — and, per the brief, exactly the class that "is invisible on most
  municipal sites and matters enormously to the population this project serves."
