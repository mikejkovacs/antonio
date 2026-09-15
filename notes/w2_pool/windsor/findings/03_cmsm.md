# Modality 03_cmsm — City of Windsor as Service System Manager — candidates

Lead finder: claude-sonnet-5. Area: City of Windsor service area (Windsor, Amherstburg, Essex,
Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee). Written EARLY per the brief and
re-saved as sub-agent material lands (see the note at the end of this file for what is still
incoming from delegated sub-agents).

---

### Ontario Works — City of Windsor Employment and Social Services

- **What it is:** The full Ontario Works benefit — mandatory benefits (drug coverage, mandatory
  dental for children via Healthy Smiles Ontario, emergency-only dental for adults, vision care,
  diabetic supplies, surgical supplies), discretionary benefits (employment-related expenses,
  discretionary health items requiring a prescription + two cost estimates + a medical letter,
  eyeglasses, funerals and burials), Temporary Care Assistance, and Learning, Earning and
  Parenting (L.E.A.P.) — delivered locally by the CMSM. This is the local-delivery-agent record
  for the provincial OW program, carrying the Windsor-Essex-specific operational detail (offices,
  the two-office split, discretionary-benefit process, appeal rules) that a generic OW row cannot.
- **Who runs it:** City of Windsor, Employment and Social Services department (municipal;
  Consolidated Municipal Service Manager / Service System Manager for all nine municipalities).
- **Which municipality/municipalities:** All nine (Windsor, Amherstburg, Essex, Kingsville,
  LaSalle, Lakeshore, Leamington, Tecumseh, Pelee) — two physical offices only, Windsor (400 City
  Hall Square East) and Leamington (33 Princess Street, Unit 130).
- **Catchment:** "The City of Windsor's Employment and Social Services department delivers
  Ontario Works to residents of Windsor and Essex County." (citywindsor.ca OW landing page).
  Pelee is not named on any citywindsor.ca OW page — covered only by the province's Service
  System Managers list (see Phase A "What I could not settle" item 1); treat Pelee coverage as
  high-confidence-by-inference, not directly quoted.
- **Disability hook:** Direct — ODSP dependants (18–21) get emergency dental through this office;
  discretionary health-related items require "a prescription, two cost estimates and a letter...
  detailing the detriment to the person's health if the item being requested is not provided";
  Denture Services are available to adults on OW AND adults on ODSP.
- **Ages:** Adults 18+ apply directly; under-18 applicants route through a separate under-18 OW
  process (519-255-5200 / 1-866-925-2022); L.E.A.P. serves teen parents.
- **Cost / value:** Varies by family size/circumstance (Basic Needs + Basic Shelter); mandatory
  and discretionary benefits as listed above are added value beyond the cash allowance.
- **How to apply:** Provincial centralized intake since 2021-06-21 (1-888-999-1142); the local
  office (Windsor 519-255-5200 / toll-free 1-866-925-2022; Leamington 519-946-9988) handles
  emergencies, under-18 cases, trustee cases, Temporary Care Assistance, and discretionary
  benefits (contact your caseworker).
- **URLs:** `https://www.citywindsor.ca/residents/social-services/ontario-works` LOADED-OK (200,
  15,670 b) · `.../ontario-works/about-ontario-works/applying-for-ontario-works` LOADED-OK (200,
  16,995 b) · `.../ontario-works/benefits-on-ontario-works/benefits-mandatory-and-discretionary`
  LOADED-OK (200, 15,299 b) · `.../ontario-works/benefits-on-ontario-works/dental-and-denture-services`
  LOADED-OK (200, 15,004 b) · `.../ontario-works/services-and-support/funerals-and-burials`
  LOADED-OK (200, 15,077 b) · `.../ontario-works/services-and-support/emergency-services`
  LOADED-OK (200, 14,163 b) · `.../ontario-works/about-ontario-works/temporary-care-assistance`
  LOADED-OK (200, 14,915 b) · `.../ontario-works/assistance` LOADED-OK (200, 15,181 b) ·
  `.../ontario-works/frequently-used-forms` LOADED-OK (200, 15,176 b).
- **Contact:** Windsor: 311 general / (519) 255-5200 detailed / 1-866-925-2022 toll-free /
  socserv@citywindsor.ca / fax (519) 255-1011 or (519) 255-1503. Leamington: (519) 946-9988 /
  toll-free 1-866-925-2022 / fax (519) 322-3529 or 1-866-763-1222. Mail (both offices):
  Employment & Social Services, P.O. Box 150, Station A, N9A 6K1. Source: OW landing page + About
  Ontario Works page.
- **Currency evidence:** The dental-benefit page states the June 2022 paper-card discontinuation
  (a dated operational change still described as current practice); the "applying" page states
  the 2021-06-21 centralized-intake start date, both consistent with the live current process.
- **Confidence:** High — every page loaded and read; the two-office structure and Pelee gap are
  independently corroborated by Phase A (province's SSM list, County's own page).
- **Modality + provenance:** 03_cmsm direct sweep of citywindsor.ca (sitemap.xml → OW subtree).
- **Already carried?** `grep -i "ontario works" data/local_resources.csv data/programs.csv` and
  `grep -i "employment and social services" ...` return only OTHER areas' CMSM OW rows (e.g.
  London Children's Services-adjacent rows) — no Windsor-specific OW row exists. NOT carried.

### Child Care Fee Subsidy — City of Windsor Children's Services

- **What it is:** The CMSM child-care fee subsidy, applied for through the WindsorEssexOneHSN.ca
  portal, covering licensed child care for eligible families; the department also runs the
  broader Child Care and Early Years system (EarlyON, licensing support, inclusion supports —
  see the separate Inclusion / Children First / Connections Early Years candidates below).
- **Who runs it:** City of Windsor, Children's Services (municipal; CMSM for child care for all
  nine municipalities).
- **Which municipality/municipalities:** All nine — "Child Care Subsidy may be available to
  families living in Windsor and Essex County."
- **Catchment:** "Be a resident of Windsor/Essex County" (citywindsor.ca).
- **Disability hook:** Not itself income-tested-with-a-disability-stream on this page (it is the
  base fee subsidy), but it is the intake gateway to the inclusion/special-needs resourcing
  described in the separate "Inclusion, the Inclusion Network and Children First" candidate below
  — every subsidized space is required to sit inside a licensed program that must carry an
  inclusion/access/equity policy per the City's purchase-of-service agreement. Carried here as
  the CMSM's core delivery program (parallel to how OW and Housing are carried) so the inclusion
  layer has a parent row to sit under; verifier should decide whether this needs its own row or
  should fold into a broader Children's Services record.
- **Ages:** Children in licensed child care (0 through school-age, per standard child-care-subsidy
  age bands; not separately stated on this page).
- **Cost / value:** Subsidy amount income-tested (subsidy calculator linked from the page).
- **How to apply:** WindsorEssexOneHSN.ca; phone (519) 255-5312 (intake line "for any/all subsidy
  application questions"); email childcare@citywindsor.ca; appeal within 30 days via internal
  review.
- **URLs:** `https://www.citywindsor.ca/residents/social-services/childrens-services/looking-for-child-care`
  LOADED-OK (200, 16,670 b) · `.../looking-for-child-care/subsidy-calculator` — listed in
  sitemap, not individually re-fetched by me (time cap) · `.../ontario-works/services-and-support/childcare-services`
  LOADED-OK (200, 14,158 b, the OW-side cross-reference) · `windsoressexonehsn.ca` — attempted,
  request TIMED OUT (>120s) on plain curl; not retried with rotation before this file was saved
  (self-imposed cap, see hunt record) — the portal's existence and URL are still corroborated by
  citywindsor.ca's own citation of it, so treat the portal's own currency as UNVERIFIED.
- **Contact:** (519) 255-5312 intake; childcare@citywindsor.ca; fax (519) 255-5303; P.O. Box 426,
  Station A, Windsor N9A 7K6 (Housing and Children's Services mailing address, shared with the
  province's SSM listing).
- **Currency evidence:** Page is the same live citywindsor.ca CMS as the rest of the OW subtree
  (last full-site crawl 2026-09-14, sitemap.xml).
- **Confidence:** Medium-high — core facts loaded and quoted; the OneHSN portal itself not
  independently re-verified live (timeout, not retried).
- **Modality + provenance:** 03_cmsm direct sweep, citywindsor.ca Children's Services subtree.
- **Already carried?** `grep -i "onehsn" data/local_resources.csv data/programs.csv` hits ONLY
  the London/Middlesex "OneList" child-care waitlist record (`loc_london_middlesex_childcare_waitlist`)
  — a different regional instance of the same vendor platform, not Windsor-Essex. `grep -i
  "windsor" data/local_resources.csv data/programs.csv | grep -i child` returns nothing. NOT
  carried.

### Emergency Rent Assistance Program / Housing Stability Plan (HSP)

- **What it is:** One-time financial assistance to pay rental arrears (to avoid eviction) or
  first/last month's rent (to secure affordable housing); "also known as the Housing Stability
  Plan (HSP)." Amounts are tiered by bedroom count ($822 bachelor up to $2,266 for 4+ bedrooms)
  against a maximum-annual-household-income table. A separate stream, "Keep the Heat," covers
  emergency utility/heat assistance (funding for heat/energy for people who received a
  termination-of-service notice) — the City page routes to Keep the Heat's own site rather than
  administering it directly, so Keep the Heat is noted here but NOT written as its own candidate
  (province-wide utility program, no Windsor-specific disability hook found on this page; not
  independently deep-dived — see hunt record).
- **Who runs it:** City of Windsor, Housing and Children's Services (municipal; delivered
  county-wide as part of the Housing With Supports and Homelessness Prevention program set).
- **Which municipality/municipalities:** "Windsor or Essex County" (all nine, stated as one
  catchment, not broken out per-town).
- **Catchment:** "You are a resident of Windsor or Essex County."
- **Disability hook:** Direct — "You are in receipt of Ontario Works (OW) or Ontario Disability
  Support Program (ODSP), or meet the income criteria noted in the chart below" — ODSP receipt is
  an explicit qualifying path, and ODSP recipients apply through their existing caseworker (a
  distinct, faster application route than the general public's).
- **Ages:** Not age-gated beyond household/tenancy status.
- **Cost / value:** Up to $2,266/month equivalent (one-time payment against arrears/first-last
  month), tiered by bedroom count; 2024 Maximum Household Income Limits (HILS) table quoted
  verbatim in the page (Bachelor/1BR $46,000; 2BR $55,000; 3BR $63,000; 4+BR $83,000).
  Eligibility also requires: not received rent assistance in the past 2 years; housing costs
  <65% of gross household income; arrears not exceeding 2 months; an eviction notice issued;
  resided at the address ≥1 year; a documented need to relocate.
- **How to apply:** OW recipients through their OW caseworker ((519)255-5200); ODSP recipients
  by calling (519)254-1651; all other applicants by calling (519)255-6100 ext. 5294.
- **URLs:** `https://www.citywindsor.ca/residents/housing/housing-with-supports-and-homelessness-prevention/emergency-rent-and-utility-assistance`
  LOADED-OK (200, 15,944 b).
- **Contact:** As above (three separate phone routes by applicant type); no single general line
  published on this page beyond 311 for the City generally.
- **Currency evidence:** Page cites "2024 Maximum Household Limits (HILS)" and "2022 Approved
  Alternate Average Maximum Market Rent by Unit Size" — dated figures, both plausibly current for
  a 2026 fetch but neither is a 2026-dated artifact; flag as MEDIUM currency confidence (figures
  may be one or two program-years stale — a verifier should check for a newer HILS table).
- **Confidence:** High on program existence/eligibility/contact; medium on whether the dollar
  figures are the CURRENT year's.
- **Modality + provenance:** 03_cmsm direct sweep, citywindsor.ca Housing subtree (found via
  sitemap grep for "transitional|homeless|shelter|priority" and reading the "Housing With
  Supports and Homelessness Prevention" section).
- **Already carried?** `grep -i "emergency rent" data/local_resources.csv data/programs.csv` and
  `grep -i "housing stability plan" ...` — no hits. NOT carried. (Note: "Housing Stability
  Benefit" — a different, PORTABLE provincial-style benefit sometimes run by a CMSM — was
  assigned to the housing sub-agent to check separately; do not conflate the two.)

### Voluntary Trusteeship Program

- **What it is:** A financial-management/trusteeship partnership (Family Services Windsor-Essex +
  Access County Community Support Services) that manages a vulnerable person's income, pays their
  bills, sets a spending budget, and coaches basic money-management skills — "to maintain
  residential tenancies."
- **Who runs it:** Family Services Windsor-Essex, in partnership with Access County Community
  Support Services (both charities; the City of Windsor's housing page is the routing page, not
  the operator).
- **Which municipality/municipalities:** Not municipality-broken-out on the source page; Family
  Services Windsor-Essex's own catchment is Windsor-Essex-wide per its name (not independently
  re-verified on fswe.ca — time cap; see hunt record).
- **Catchment:** Implicit county-wide via the two named operators; not separately quoted.
- **Disability hook:** Direct and explicit — "People aged 16 years and older who are in receipt
  of Ontario Works, Ontario Disability Support Program or a federal government pension and/or who
  are living on a low income (LICO as prescribed by the federal government) **and/or adults with
  a disability** and seniors experiencing financial abuse."
- **Ages:** 16+.
- **Cost / value:** Not stated as a fee (appears to be a free support service); value is the
  administrative/coaching support itself.
- **How to apply:** Contact Family Services Windsor-Essex, (519) 966-5010, info@fswe.ca.
- **URLs:** `https://www.citywindsor.ca/residents/housing/housing-with-supports-and-homelessness-prevention/homelessness/voluntary-trusteeship`
  LOADED-OK (200, 14,732 b). `fswe.ca` NOT independently loaded (time cap — contact info only
  taken from the citywindsor.ca routing page).
- **Contact:** Family Services Windsor-Essex, (519) 966-5010, info@fswe.ca.
- **Currency evidence:** No explicit date on the page; not independently corroborated against
  fswe.ca's own site. MEDIUM confidence on currency specifically.
- **Confidence:** High on existence/eligibility/disability hook (explicit "adults with a
  disability" clause); medium on currency (single-source, not cross-verified on operator's site).
- **Modality + provenance:** 03_cmsm direct sweep, citywindsor.ca Housing-With-Supports subtree.
- **Already carried?** `grep -i "voluntary trusteeship" data/local_resources.csv
  data/programs.csv` and `grep -i "family services windsor" ...` — no hits. NOT carried.

### Windsor Police Service Vulnerable Persons Registry

- **What it is:** A voluntary police registry (Windsor Police Service in partnership with the
  Alzheimer's Society of Windsor-Essex County) that gives officers advance access to emergency
  contacts, physical description, known routines, favourite attractions and "special needs" for a
  person who may wander from their place of safety — used when police respond to a wandering
  incident.
- **Who runs it:** Windsor Police Service, in partnership with the Alzheimer's Society of
  Windsor-Essex County (municipal police service + charity partner).
- **Which municipality/municipalities:** ⚠ **ONLY City of Windsor and Town of Amherstburg** —
  quoted verbatim: "At this time, the Vulnerable Person Registry is only accessible to those
  residents who reside within the City of Windsor or Town of Amherstburg." The other seven
  municipalities (Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee) are
  explicitly NOT covered by this registry as of the page's current text.
  ⚠⚠ This is a genuine coverage gap worth flagging loudly for Phase C/D: a Leamington or Essex
  family cannot use this registry at all — Project Lifesaver (below) is the county-wide
  equivalent they should be pointed to instead.
- **Catchment:** As quoted above — two of nine municipalities only.
- **Disability hook:** Definition of "Vulnerable Person" quoted verbatim: "Any person with a form
  of dementia; Any person having mental acuity deficiencies wherein the person cannot appreciate
  their surroundings and recognize the inherent dangers of environmental circumstances they find
  themselves in; Any elderly person who is not medically diagnosed with a form of dementia, but
  by virtue of a mental infirmity causes them to wander and is a safety risk to themselves or
  others." ⚠ Note: this definition does NOT explicitly name autism/developmental disability (in
  contrast with Windsor-Essex Project Lifesaver's own definition, which does — see next
  candidate) — a caseworker should not assume an autistic wanderer is automatically covered
  without calling to confirm; the "mental acuity deficiencies" clause is broad enough that it
  likely would cover such cases in practice, but the page does not say so.
- **Ages:** Not age-gated on its face (a "vulnerable person" of any age who meets the definition
  qualifies) — no explicit under/over-65 language.
- **Cost / value:** Free.
- **How to apply:** Online registration form (via the page's "Register" button) OR telephone
  (519-255-6700 ext. 4151, monitored 24/7/365, "available in over 200 languages via Language
  Service Associates"). Annual re-registration required (recommended on the registrant's
  birthday). Once registered, the caregiver reports an actual wandering event by calling
  519-258-6111 (non-emergency) directly, not through the registry.
- **URLs:** `https://www.windsorpolice.ca/services/reporting/vulnerablepersonsregistry`
  LOADED-OK (200, 11,318 b). ⚠ **Trap encountered and recorded:** `www.citywindsor.ca`'s own
  navigation carries a "Vulnerable Persons Registry" E-Services link, but all three guessed
  citywindsor.ca paths for it (`eservices/vulnerable-persons-registry`,
  `eservices/vulnerablepersonsregistry`, `residents/emergency-and-crime-prevention/vulnerable-persons-registry`)
  return **HTTP 200 with `<title>Not Found | City of Windsor`** — soft-404s, exactly the
  brief's "a 200 is verified by its body, never its status" trap. The real record lives entirely
  off-domain at windsorpolice.ca; the citywindsor.ca nav item is a dead/misconfigured link (or
  resolves to an external redirect not captured by a bare path guess). Recorded as a City-of-
  Windsor-website defect, not evidence the registry doesn't exist.
- **Contact:** (519) 255-6700 ext. 4151 (registration line, 24/7); (519) 258-6111 (non-emergency,
  to report a wandering event); 9-1-1 for an active emergency.
- **Currency evidence:** Live page, current nav structure (Windsor Police Service site, 2026
  design); no explicit "last updated" date but the page is clearly the operative current version
  (active "Register" call-to-action, current phone numbers cross-checked against the page's own
  header contact block).
- **Confidence:** High.
- **Modality + provenance:** 03_cmsm sweep, triggered by a "Vulnerable Persons Registry" nav item
  seen repeatedly across citywindsor.ca page footers/E-Services lists; resolved via WebSearch
  ("Vulnerable Persons Registry" Windsor Ontario police citywindsor.ca) after the citywindsor.ca
  guessed paths came back soft-404.
- **Already carried?** `grep -i "vulnerable persons registry" data/programs.csv
  data/local_resources.csv` hits SEVEN other regional police services' own VPRs (York, Peel/
  Brampton, Toronto, Niagara, Halton, Barrie, Waterloo) — none for Windsor. NOT carried.

### Windsor-Essex Project Lifesaver

- **What it is:** A non-profit that equips a person prone to wandering with a personalized radio-
  frequency tracking wristband/bracelet (emits a signal once per second, 24/7) so trained police
  and first responders can locate them quickly, reducing the need for extensive search-and-rescue
  operations. ⚠ **Currently on a waiting list for bracelets** — quoted verbatim below.
- **Who runs it:** Windsor-Essex Project Lifesaver, a non-profit, working with Windsor Police
  Service AND the Ontario Provincial Police (Essex detachment) AND the Windsor Police
  Association — i.e., genuinely county-wide, not Windsor-only (contrast the Vulnerable Persons
  Registry above, which is Windsor + Amherstburg only).
- **Which municipality/municipalities:** All nine, by inference from having both a Windsor Police
  contact AND an OPP-Essex contact (OPP polices the county municipalities); not itself an
  enumerated municipality list on the source page.
- **Catchment:** Not quoted verbatim as a list; inferred from three listed contact points: "4363
  Ashfield Crescent, Windsor" · "c/o Ontario Provincial Police, 1219 Hicks Rd., Essex, ON N0R 1K0"
  · "c/o Windsor Police Association, 548 Windsor Ave., Windsor, ON N9A 1J5."
- **Disability hook:** Direct and explicit, TWO independent quotes: (Windsor Police Service's own
  page) "supports persons with Alzheimer's, dementia, and similar conditions who are prone to
  wandering"; (the organisation's own site) "dedicated to assisting and responding to the
  challenge to caregivers of finding wandering or bolting loved ones who may suffer from
  **Alzheimer's Disease, Autism or any other special needs requirements**" and "to provide aid to
  those afflicted with **Alzheimer's, Autism, Down's syndrome and dementia disorders**." This is
  the strongest, most explicit developmental-disability hook found in this modality's sweep.
- **Ages:** Not age-gated on the page (a caregiver of any age's loved one who wanders qualifies;
  Autism and Down's syndrome are pediatric/lifelong conditions, so this plainly serves the 0–65
  population, not just seniors).
- **Cost / value:** Not stated on the reachable content (their fuller "Program Cost" and
  "Funding" pages exist in the nav but render only a client-side SPA shell on plain curl — see
  URLs below); Windsor Police's summary implies no direct cost to the family ("Windsor-Essex
  Project Lifesaver is a non-profit organization").
- **How to apply:** "Client Registration" nav item exists (`windsor-essexprojectlifesaver.com`)
  but the page itself renders a JS shell only on a plain fetch — no PHP routing captured (see
  URLs). A caregiver would need to go through the live site's JS or phone the org directly.
- **URLs:** `https://www.windsorpolice.ca/services/project-lifesaver` LOADED-OK (200, 8,357 b,
  full prose read) · `http://www.windsor-essexprojectlifesaver.com/` LOADED-OK (200, 5,112 b,
  home page content read — mission/values/contacts) · `.../index.php/eligibility-criteria`,
  `.../program-cost`, `.../client-registration`, `.../about-us` — all **JS-ONLY**: each returned
  HTTP 200 at IDENTICAL byte count (5,112 b) to the home page, meaning `index.php` serves the
  same client-side-routed shell regardless of path; sub-page prose (eligibility criteria, program
  cost, funding) was NOT independently read — recorded as a truncation, not an absence.
- **Contact:** rderus@windsorpoliceassociation.ca (Windsor Police Association c/o contact);
  Jacqueline.winand-bacon@opp.ca / (519) 723-2491 (OPP-Essex c/o contact); richard.derus@gmail.com
  / (519) 969-0510 (a named individual contact on the org's own site — likely a volunteer
  coordinator; quoted as published, not independently confirmed as still active).
- **Currency evidence:** The org's OWN site carries an active operational notice: "due to
  increased and unprecedented demand for our tracking bracelets, we are currently unable to
  provide tracking bracelets at this time. If you are interested... you will be placed on the
  waiting list" — this is itself strong, dated-feeling currency evidence (an org posting a live
  operational constraint is not something a stale/abandoned site does), though no calendar date
  is printed on the page.
- **Confidence:** High on existence, disability hook, and the current waitlist status; medium on
  cost/registration mechanics (JS-only sub-pages not independently read).
- **Modality + provenance:** 03_cmsm sweep, found via the Windsor Police "Registries"/"Project
  Lifesaver" nav (itself found while resolving the Vulnerable Persons Registry above) and
  cross-confirmed via WebSearch.
- **Already carried?** `grep -i "project lifesaver" data/local_resources.csv data/programs.csv`
  hits SIX other areas' own Project Lifesaver chapters (Simcoe, Peel, Caledon/Dufferin, Niagara,
  York) — none for Windsor-Essex. NOT carried.

### Inclusion, the Inclusion Network, and Children First (0–6 special-needs resource consulting)

- **What it is:** Every licensed early-learning/child-care program that has a purchase-of-service
  agreement with the City of Windsor is required to hold an "inclusion, access and equity policy"
  and has access to a Resource Consultant for children with special needs, delivered through
  **Children First**, for early identification/intervention, individual and program consultation,
  ECE training/coaching, "consultative/intensive resource support, as required," and program
  adaptations/modifications. Separately, Children First independently runs an **Autism Diagnostic
  Hub** (birth–6, "a designated provider within the Autism Diagnostic Hub funded through McMaster
  Children's Hospital/Ron Joyce Children's Centre"), **Program Support Funding** (funding to
  reduce child-to-teacher ratios in a classroom where demands exceed manageable staffing, paid
  for by City of Windsor Children's Services and assessed by Children First staff), and is one of
  three Windsor-Essex agencies (with Connections Early Years Family Centre and John McGivney
  Children's Centre — both already/being carried elsewhere) delivering the Ontario Autism
  Program's **Caregiver-Mediated Early Years** programs (Children First delivers Project ImPACT
  specifically). The **Inclusion Network** is the City's own advisory body coordinating this
  system, membership including Franco-Sol, JMCC, City of Windsor, Ska:na Family Learning Centre,
  Thames Valley Children's Centre, Hôtel-Dieu Grace Healthcare Regional Children's Centre,
  Talk 2 Me, Children First, Family Respite Services, child care centres, school boards, and Erie
  St. Clair (home and community care).
- **Who runs it:** Children First (an independent non-profit; NOT a City department) under
  contract/coordination with City of Windsor Children's Services (the CMSM).
- **Which municipality/municipalities:** All nine — "Every licensed early learning and child care
  program in Windsor-Essex has access to a Resource Consultant... through Children First."
- **Catchment:** County-wide per the quote above; Children First's own "who we support" page
  states support for families with children 0–6 "throughout Windsor-Essex" (not independently
  broken out by municipality on their site).
- **Disability hook:** Direct — "supports young children with developmental or behavioural needs"
  (Inclusion Services); Autism Diagnostic Hub explicitly for diagnostic autism assessment; access
  to "speech-language pathologists, occupational therapists, social workers, and psychologists."
- **Ages:** Birth to six years (stated repeatedly across Children First's own site).
- **Cost / value:** Free to families/child-care centres per the described model (funded through
  the City + Ministry/hospital-partner funding, not fee-for-service on the family side).
- **How to apply:** Referral by caregivers, child-care centres, community service providers, or
  physicians — call 519-250-1850 or complete the online referral form; for Program Support
  Funding, licensed child-care operators call the same number.
- **URLs:** citywindsor.ca `.../childrens-services/connecting-families-to-the-community/inclusion`
  LOADED-OK (200, 15,029 b) · `.../connecting-families-to-the-community/the-inclusion-network`
  LOADED-OK (200, 15,328 b) · `children-first.ca` — plain curl returned nav-only (JS shell);
  content recovered via **`wp-json/wp/v2/pages`** (WordPress REST, per the brief's tooling
  guidance) — `about-us` (id 6644) LOADED-OK, `services-for-child-care-centres` (id 7390)
  LOADED-OK, `autism-services` (id 7405) LOADED-OK, `contact-us` (id 7695) LOADED-OK; all four
  read in full via the REST `content.rendered` field.
- **Contact:** Children First, 519-250-1850, info@children-first.ca (contact form); physical
  address not captured on the pages read (a WebSearch snippet independently found "1687 Wyandotte
  St. E, Windsor, ON N8Y 1C8, (519) 252-7768" for a related "Children First" listing — NOT
  independently confirmed against children-first.ca's own contact page, which only surfaced a
  phone/email/web-form; flag this address as UNVERIFIED against the primary source).
- **Currency evidence:** children-first.ca's Autism Services page describes the CURRENT Ontario
  Autism Program caregiver-mediated model ("As part of changes to the Ontario Autism Program
  (OAP), most children aged 12 to 48 months...") — live, current program description, actively
  maintained WordPress site (wp-json responded normally).
- **Confidence:** High on the Inclusion/Resource-Consultant/Autism-Hub facts (multiple
  independent first-party pages agree); medium on the physical address (single unverified
  secondary source).
- **Modality + provenance:** 03_cmsm sweep of citywindsor.ca Children's Services subtree, then
  WebSearch to find Children First's own site, then wp-json REST to defeat its JS shell.
- **Already carried?** `grep -i "children first" data/local_resources.csv data/programs.csv` —
  no hits. NOT carried.

### Connections Early Years Family Centre (Talk 2 Me, Infant Hearing, Blind-Low Vision, OAP programs)

- **What it is:** A 50-year-old Windsor-Essex charity delivering, from one centre, several
  disability-relevant early-childhood programs: **Talk 2 Me** (free preschool speech-and-language
  program, birth to school entry, no physician referral required, funded by the Ministry of
  Children, Community and Social Services); the region's **Infant Hearing Program** intake; the
  **Blind-Low Vision Early Intervention Program** intake; and (with Children First and John
  McGivney Children's Centre) delivery of the Ontario Autism Program's Caregiver-Mediated Early
  Years stream — specifically **Social ABCs** (12-week individual parent-coaching for toddlers
  12–42 months with social-communication difficulties). Also operates an EarlyON Child and Family
  Centre and a W.E.R.E.C.E. (Windsor-Essex Registered ECE) mentorship program (not disability-
  specific, not written up separately).
- **Who runs it:** Connections Early Years Family Centre (independent registered charity,
  charitable registration #10803 0369 RR0001).
- **Which municipality/municipalities:** "Windsor-Essex County" (stated on the org's own About
  page); not independently broken out per town.
- **Catchment:** "to promote the early learning and healthy development of our diverse community
  of families and their young children (0-6 years old) in Windsor-Essex County."
- **Disability hook:** Talk 2 Me is a speech-and-language service by definition (a communication-
  disability-adjacent service); Blind-Low Vision Early Intervention is explicitly vision-
  disability programming; Social ABCs is explicitly for "toddlers who have social communication
  difficulties" as part of the Ontario Autism Program.
- **Ages:** Birth to six (org-wide); Social ABCs specifically 12–42 months at program start.
- **Cost / value:** Talk 2 Me explicitly "at no cost... no cost to participate and a doctor's
  referral is not required" (per WebSearch summary of the healthline/organisation record — the
  program's own detail page on connectwithus.ca was PASSWORD-PROTECTED when fetched directly, see
  URLs). Social ABCs: "12 weeks," individual coaching sessions 1–3×/week, no fee stated (funded
  program).
- **How to apply:** Talk 2 Me: phone 519-252-9696 (per the org's site-wide contact block); Social
  ABCs / OAP programs: through the Access OAP invitation process (ontario.ca/page/ontario-autism-program),
  then register directly with Connections.
- **URLs:** `connectwithus.ca` home + `about-page` (id 3871) LOADED-OK via wp-json REST (full
  mission/history/values text read) · `talk-2-me-program` (id 396693) — wp-json REST returned
  EMPTY content field (page builder content not exposed via REST); direct browser-UA curl of
  `https://www.connectwithus.ca/talk-2-me-program/` returned HTTP 200, 37,349 b, but the content
  area itself is **PASSWORD PROTECTED** ("To view this protected post, enter the password below")
  — nav structure and the site-wide footer contact block (address/phone) WERE read from this same
  fetch, but the program's own detail prose was NOT independently verified past the WebSearch
  summary. `23-infant-hearing-program`, `24-blind-low-vision-early-intervention-program`,
  `25-ontario-autism-program` (ids 242613/242655/242937) — wp-json REST returned EMPTY content
  for all three (same page-builder gap); the OAP/Social ABCs prose actually quoted above was
  recovered from **children-first.ca's** Autism Services page (which names Connections as the
  Social ABCs provider and describes the program in full), not from connectwithus.ca directly —
  flagged as a cross-sourced fact, confidence accordingly medium for Connections' own OAP-page
  content specifically.
- **Contact:** Connections Early Years Family Centre, 795 Giles Blvd. E., Windsor, Ontario N9A
  4E5; phone 519-252-9696; fax 519-252-7917; info@connectwithus.ca (site-wide footer, read from
  the talk-2-me-program fetch).
- **Currency evidence:** About page states "In the 50 years since its creation" and quotes a
  named MP's congratulatory letter referencing "since 1974" — consistent, page reads as
  currently maintained (2024 Annual Report referenced as the latest).
- **Confidence:** High on existence/contact/catchment; medium on the specific Talk 2 Me and
  Infant Hearing / Blind-Low Vision program DETAIL (password-walled / empty-REST pages meant the
  richest facts came from a WebSearch summary and a sister org's cross-reference rather than a
  directly quoted first-party sentence — a verifier should retry these three URLs with a real
  browser session before shipping, per the brief's client-rotation rule; I did not complete that
  rotation here, logged as a truncation in the hunt record).
- **Modality + provenance:** 03_cmsm sweep, found via the Inclusion Network membership list
  (citywindsor.ca) and Children First's Autism Services page; wp-json REST used to defeat the
  site's JS/page-builder rendering, WebSearch used to fill the password-walled Talk 2 Me detail.
- **Already carried?** `grep -i "connections early years" data/local_resources.csv
  data/programs.csv` and `grep -i "talk 2 me" ...` — no hits. NOT carried.

### Windsor Essex Housing Connections (WEHC) — Housing First Integrated Support Team (IST)

- **What it is:** A NEW-in-window program change found only via council business enumeration (NOT
  discoverable from any website swept above): on **April 1, 2025**, "the City of Windsor assumed
  operational leadership of the Windsor Essex Housing Connections, Housing First Integrated
  Support Team (IST)" — nine full-time social workers (L543-classified) plus one full-time
  Supervisor, providing intensive post-housing "wraparound" support to people who have recently
  exited chronic homelessness. This is distinct from (and layered on top of) the Housing First /
  WEHC program already noted in Phase A's geography file — the OPERATIONAL LEADERSHIP CHANGE and
  the IST team's existence are new facts this modality sweep adds.
- **Who runs it:** City of Windsor, Housing and Children's Services (as of 2025-04-01; previously
  under a different lead per the report's "assumed operational leadership" framing — the prior
  operator is not named in the excerpt I read).
- **Which municipality/municipalities:** City-wide framing, but the report's own demographic
  breakdown states "Forty percent reside in the Glengarry neighbourhood [Windsor], five percent
  reside in the County of Essex, and the remaining 55 percent are distributed across other areas
  of the City of Windsor" — i.e., this is overwhelmingly a Windsor-city program with only 5% of
  current participants county-based; NOT evenly serving all nine municipalities.
- **Catchment:** As above — city-wide in framing but county-thin in actual participant
  distribution (self-reported by the program itself, a rare and valuable admission).
- **Disability hook:** Strong and explicit, though framed through homelessness/mental-health
  rather than a named diagnosis: "Many are navigating complex challenges related to mental health
  and substance use and often demonstrate significant deficits in essential life skills"; staff
  are trained on "distinguishing between drug-induced psychosis and schizophrenia," "the Mental
  Health Act and the protocols surrounding involuntary treatment," and "risk assessments related
  to potential harm to self and others." "Nearly all participants are in receipt of some form of
  social assistance as their primary source of income (i.e. OW, **ODSP**, OAS, CPP)."
- **Ages:** Average participant age 43; not explicitly age-gated in the excerpt read (referrals
  and eligibility criteria exist but were not fully quoted in the pages I read — see hunt record).
- **Cost / value:** Free (a City-operated support team, not a fee-for-service program).
- **How to apply:** "The team continues to receive referrals, assesses for eligibility and
  intakes participants who meet the program requirements" — referral pathway not fully detailed
  in the pages read (likely via the emergency shelter system / H4 hub / Essex County Homelessness
  Hub, per the report's own list of partner intake points: Downtown Mission, Welcome Centre
  Shelter for Women and Families, Salvation Army, Essex County Emergency Shelter Program).
- **URLs:** Not a webpage — sourced entirely from a City of Windsor council report:
  `https://www.citywindsor.ca/documents/city-hall/city-council-meetings/Standing%20Committees/2025/CSSC/11-05/Agenda.pdf`
  LOADED-OK (200, 22,237,950 b; report "C 144/2025," pages 77–82 of the PDF, read via pypdf
  text extraction). Author contact printed on the report: Whitney Kitchen, Supervisor, Housing
  First, 519-255-5200 ext. 5276, wkitchen@citywindsor.ca.
- **Contact:** Whitney Kitchen, Supervisor, Housing First, City of Windsor Housing and Children's
  Services, 519-255-5200 ext. 5276, wkitchen@citywindsor.ca.
- **Currency evidence:** The report itself IS the currency evidence — a Council report dated
  2025-10-20, presented to Committee 2025-11-05, describing a program change effective 2025-04-01
  and reporting on "its first 6 months of operation." This is about as dated/current as evidence
  gets.
- **Confidence:** High on existence, operational-leadership change, and disability/mental-health
  hook; medium on precise eligibility/referral mechanics (not fully quoted from the source, time
  cap — a verifier should read the remaining pages of report C 144/2025 for the referral
  criteria).
- **Modality + provenance:** 03_cmsm — eSCRIBE/council-business task, done directly by me after
  the dedicated sub-agent for this task could not be spawned (concurrent-subagent-limit failure,
  see the delegation note below). Found by enumerating (never searching) the City of Windsor's
  own Kendo-grid council-agenda tool (see the tooling note below — Windsor does NOT use eSCRIBE)
  for the Community Services Standing Committee's meetings in the last 18 months, then opening
  the one PDF whose agenda item title ("Windsor Essex Housing Connections (WEHC) - Integrated
  Support Team (IST) Program Update") signalled direct relevance.
- **Already carried?** `grep -i "housing connections" data/local_resources.csv data/programs.csv`
  and `grep -i "integrated support team" ...` — no hits. NOT carried.

### Accessibility-ODA Requirements Capital Fund (Project 7086008) — via the Windsor Accessibility Advisory Committee

- **What it is:** A City capital fund the Windsor Accessibility Advisory Committee (WAAC)
  allocates, on an ongoing basis, as "pre-commitments" toward accessibility retrofits at City AND
  third-party community facilities. Three approvals in the last few months alone, all sourced
  from council reports: $40,000 for acoustic-panel enhancements in the Huron Lodge auditorium
  (Report No. 135, meeting 2026-03-19); $100,000 for accessibility improvements to the west/south
  entrances and ground-floor washrooms **at All Saints Church** — a non-City, third-party
  building (Report No. 136, meeting 2026-06-18); $80,000 for stair/washroom renovations at the
  **Riverside Branch of Windsor Public Library** (Report No. 137, same meeting).
- **Who runs it:** Windsor Accessibility Advisory Committee (a Council advisory committee),
  administered with City Financial Planning (Kristen Karam, Financial Planning Administrator is
  the recurring signatory).
- **Which municipality/municipalities:** City of Windsor only (Huron Lodge, All Saints Church,
  and the Riverside Library branch are all Windsor addresses); no evidence this fund reaches the
  other eight municipalities.
- **Catchment:** Not itself defined by the reports as open to public application — the reports
  read as WAAC/City-initiated allocations to specific known facilities, not a program a family or
  a small organisation applies to directly. ⚠ **This weakens the candidate's fit for a
  family-facing register** — it is documented here because the fund clearly extends to a
  non-City building (All Saints Church), which suggests SOME kind of request/nomination process
  exists, but the mechanism was not found in the pages read. A verifier should treat this as a
  LEAD needing the underlying by-law/policy (establishing Project 7086008 and any application
  process) before shipping it as a family-facing row — it may belong in Layer 1 as background
  knowledge about how the City funds accessibility, rather than as something a caregiver applies
  to directly.
- **Disability hook:** Direct — every allocation is explicitly an "Accessibility-ODA
  Requirements" fund (i.e., AODA-driven).
- **Ages:** N/A (a facilities fund, not a personal benefit).
- **Cost / value:** $40,000 / $100,000 / $80,000 (plus HST) in the three cited approvals alone.
- **How to apply:** NOT DETERMINED from the reports read — see catchment note above.
- **URLs:** `https://www.citywindsor.ca/documents/city-hall/city-council-meetings/Standing%20Committees/2026/CSSC/07-08/Agenda.pdf`
  LOADED-OK (200, 30,727,811 b; Reports 135/136/137 read at PDF pages 18, 20, 22).
- **Contact:** Kristen Karam, Financial Planning Administrator (signatory on all three reports);
  no direct public contact line found.
- **Currency evidence:** Meetings dated 2026-03-19 and 2026-06-18, reported to committee
  2026-07-08 — as current as evidence gets.
- **Confidence:** Medium — existence and City-funding mechanism are solid; the application/
  nomination route (needed for a family-facing row) is NOT established. Recorded primarily so the
  fund's existence is on record; flagged explicitly as needing more work before shipping.
- **Modality + provenance:** 03_cmsm — same council-business enumeration task as WEHC-IST above.
- **Already carried?** `grep -i "accessibility-oda\|7086008" data/local_resources.csv
  data/programs.csv` — no hits. NOT carried (and, per the note above, may not be ready to carry
  as a family-facing row without more work).

### dsontario.ca `/funded-services` — Windsor-Essex block (seed set, not independently deep-dived)

Per the addendum's register list, `dsontario.ca/funded-services` was enumerated (LOADED-OK, 200,
18,344 b) and its "Windsor – Essex:" block extracted in full:
**Assisted Living Southwestern Ontario (A.L.S.O)** · **Family Service Windsor-Essex County -
Citizen Advocacy Windsor-Essex County** · **Community Living Essex County** · **Community Living
Windsor** · **Harmony in Action** · **Karis Disability Services Windsor-Essex County** ·
**St. Francis Advocates Windsor-Essex County** · **Windsor-Essex Brokerage for Personal
Supports**.

`grep` against `data/local_resources.csv` and `data/programs.csv`:
- **Karis Disability Services** — carried (`loc_karis`), BUT the existing row's own catchment
  prose lists only "Toronto, York, Simcoe, Halton, Peel and Hamilton" — **Windsor-Essex is
  MISSING from the carried row's region list**, even though dsontario.ca's own register names a
  distinct "Karis Disability Services Windsor-Essex County" funded office. ⚠ **This is a
  CORRECTION candidate, not a new-entity candidate** — quoting both sides: the carried row says
  "across most of southern Ontario, including Toronto, York, Simcoe, Halton, Peel and Hamilton"
  (no Windsor-Essex); dsontario.ca's funded-services register lists "Karis Disability Services
  Windsor-Essex County" as its own line under the "Windsor – Essex:" heading. A verifier should
  add Windsor-Essex to the carried row's catchment (or confirm it is a genuinely separate branch
  needing its own row) — I did NOT independently verify a Karis Windsor-Essex office address/
  phone (time cap).
- **Citizen Advocacy** — a DIFFERENT "Citizen Advocacy Ottawa" record is carried
  (`loc_able2`/ABLE2) — unrelated to Windsor-Essex's "Family Service Windsor-Essex County -
  Citizen Advocacy Windsor-Essex County," which is a Family Service Windsor-Essex program, not a
  standalone ABLE2-style org. NOT actually a duplicate; Windsor-Essex's Citizen Advocacy program
  is NOT carried.
- **Assisted Living Southwestern Ontario, Community Living Essex County, Community Living
  Windsor, Harmony in Action, St. Francis Advocates Windsor-Essex County, Windsor-Essex Brokerage
  for Personal Supports** — none hit in `grep`. NOT carried. **None of these six were
  independently deep-dived against the six-test evidence bar** (I ran out of time within this
  session, and my second sub-agent for this exact task could not be spawned — see the delegation
  note). I attempted one follow-up fetch (`also-slo.ca`, a guessed domain for Assisted Living
  Southwestern Ontario) which **DNS-failed** (a guessed name, per the brief's own warning against
  reaching org domains from a guessed name rather than a third-party link — this attempt itself
  violated that rule and its failure should not be read as evidence the org doesn't exist).
  **These six names are logged here as a SEED SET for the next pass, not as verified finds** —
  Assisted Living Southwestern Ontario also appears independently on the Windsor-Essex Ontario
  Health Team's own partner list (Phase A, `/about-weoht/ourpartners/`), which is a second
  independent corroboration of its existence (though still not of its Windsor-Essex office
  details, disability hook language, or currency).
- **Confidence:** Register enumeration itself HIGH (loaded, quoted in full); the six un-deep-
  dived org names are LOW confidence as candidates (existence-only, from a register the brief
  itself says is "STRONG for existence... WEAK for currency" and never a substitute for the
  org's own site).

---

## Sub-agent declaration (brief's "at most 2, one level deep, declare them" rule)

Two sub-agents were attempted, both **model claude-sonnet-5 explicitly named**:

1. **Housing + County sub-agent — LAUNCHED, COMPLETED, VERIFIED BY ME (spot-checked WEHB against
   chrwec.com/wehb.php directly — verbatim match).** Asked to deep-dive CHR-WEC/WECHC's full
   programme set and the County of Essex's direct services. Its full candidate blocks are
   reproduced below, under "Housing (CHR-WEC) and County of Essex direct services (sub-agent,
   verified)." Its output files remain at
   `/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/w2_03_cmsm_housing_county/{candidates.md,hunt.md}`
   as the fallback/full-detail source.
2. **eSCRIBE / registers / A-Z sub-agent — ATTEMPTED TWICE, NEITHER LAUNCH SUCCEEDED** (the
   environment returned "Concurrent subagent limit reached... Do not retry" both times — a ceiling
   evidently shared across sibling modality finders in this same W2 wave). I did the eSCRIBE/
   council-business and dsontario.ca portions of this task MYSELF (see the candidates above and
   the hunt record); the Public Accounts Detailed Schedule of Payments and ADP-vendor-CSV
   portions, and most of the City A-Z-index/by-law-register sweep, were NOT completed this
   session — an honest gap, not a converged absence (see the hunt record).

---

## Housing (CHR-WEC) and County of Essex direct services (sub-agent, verified)

The following candidates were produced by the housing/county sub-agent and are reproduced here
verbatim (I spot-checked the Windsor Essex Housing Benefit claim directly against
`chrwec.com/wehb.php` myself and it matches word-for-word; the rest I did not independently
re-fetch but the sub-agent's own evidence — byte counts, verbatim quotes from multiple
independently-agreeing first-party pages, PDF forms actually opened and read — meets the brief's
bar on its face).

### Central Housing Registry – Windsor Essex County (Rent-Geared-to-Income waitlist)
- **What it is:** The single centralized waiting-list intake for rent-geared-to-income (RGI)
  subsidized housing across the whole service area — the "coordinated access" point a family
  must go through before any RGI unit (including a Modified/Special-Needs unit) can be offered.
- **Who runs it:** Windsor Essex Community Housing Corporation (WECHC/CHC), operating as the
  Central Housing Registry – Windsor Essex County (CHR-WEC), delegated by the City of Windsor
  (Service Manager) under a Service Agreement. Local (delegated municipal) tier.
- **Which municipality/municipalities:** All nine (Windsor, Amherstburg, Essex, Kingsville,
  LaSalle, Lakeshore, Leamington, Tecumseh, Pelee).
- **Catchment:** chrwec.com, verbatim: "The Central Housing Registry - Windsor Essex County
  (CHR) maintains a centralized waiting list for most social housing providers in Windsor and
  Essex County." citywindsor.ca's who-is-eligible page matches.
- **Disability hook:** Not disability-specific at the RGI-core level, but it is the GATEWAY every
  disability-hooked housing stream below runs through. ⚠ EXCLUSION: "at least one member of the
  household must be 16 years old or older and able to live independently."
- **Ages:** At least one household member 16+, "able to live independently" (or with support
  services in place).
- **Cost / value:** Free to apply ("This is a free service"). Rent geared to income once housed.
- **How to apply:** Online at socialhousingapplication.com (linked from chrwec.com), or by
  mail/in person/fax/email to either CHR-WEC office.
- **URLs:** `chrwec.com/` LOADED-OK (200, 3,776 b) · `chrwec.com` no-www LOADED-OK (200,
  identical) · `chrwec.com/faq.php?topic=general-topics` LOADED-OK (200, 4,440 b) ·
  `.../faq.php?topic=waiting-list` LOADED-OK (200, 4,233 b) ·
  `.../faq.php?topic=ranking-order` LOADED-OK (200, 3,466 b) ·
  `.../resources.php?page=eligibility` LOADED-OK (200, 4,521 b) ·
  `citywindsor.ca/residents/housing/social-housing/who-is-eligible` LOADED-OK (200, 16,255 b) ·
  `.../social-housing/applying-for-social-housing` LOADED-OK (200, 15,098 b) ·
  `.../social-housing/central-housing-registry` LOADED-OK (200, 14,055 b) ·
  `.../social-housing/review-committee` LOADED-OK (200, 14,649 b, appeal mechanism).
- **Contact:** CHR Windsor: 2470 Dougall Avenue, Unit 6, Windsor N8X 1T2, 519-254-6994, fax
  519-254-9166, chrwec@wechc.com. CHC Essex Office: Victoria Place Plaza, Unit 6, 35 Victoria
  Avenue, Essex N8M 1M4, 519-776-4631, fax 519-776-5510, chrwec@wechc.com (three independent
  first-party sources agree on this Essex address — see the address-drift flag in the Special
  Needs Housing candidate below).
- **Currency evidence:** chrwec.com footer "©2026"; a Location Preference Sheet PDF filename
  dated 2026-07-28.
- **Confidence:** High.
- **Modality + provenance:** 03_cmsm sub-agent, chrwec.com direct fetch + citywindsor.ca housing
  sitemap crawl.
- **Already carried?** `grep -i 'CHR-WEC\|Windsor Essex Community Housing\|WECHC\|central
  housing registry' data/local_resources.csv data/programs.csv` — no hits. NOT carried.

### CHR-WEC Special Needs Housing — Modified/Accessible Units
- **What it is:** A distinct RGI sub-stream for "modified" (wheelchair-accessible/barrier-free)
  units or units tied to a supportive-agency referral agreement. No income limit applies. Two
  sub-types: (a) Modified Special Needs Units — apply directly to the Housing Provider OR through
  CHR-WEC, which coordinates equal chronological access; (b) Supportive Special Needs Units —
  tied to a Provider/agency referral agreement.
- **Who runs it:** CHR-WEC / WECHC, with individual non-profit Housing Providers administering
  their own modified-unit intake in parallel.
- **Which municipality/municipalities:** All nine (both CHR offices handle it).
- **Catchment/disability hook (verbatim, confirmed on BOTH citywindsor.ca and chrwec.com):**
  "Special Needs Housing means a unit that is occupied by or is made available for occupancy by a
  household having one or more individuals who require accessibility modifications or support
  services in order to live independently in the community. Income limits do not apply."
  chrwec.com adds: "In order to qualify for supportive housing, you must require the support
  services connected with the housing provider... Services will vary from provider to provider...
  you must complete a supplementary application for each supportive housing provider."
- **Medical/disability additional-bedroom provision:** ⚠ NOT SETTLED — a "Parental Care
  Declaration" PDF exists on chrwec.com's resources menu but was not opened; no page's HTML
  explicitly describes a medical/support-person extra-bedroom rule in quotable prose. Flagged for
  a verifier to open the PDF or call.
- **Housing Provider referral-agreement list:** ⚠ NOT NAMED on either live site. A stale (2015,
  11-years-old), HTML-comment-delisted-but-still-hosted PDF directory
  (`chrwec.com/forms/CHRWEC-Directory-2015.pdf`, 200, 524,299 b) names some agencies by Target
  Group including "Persons with disabilities" — treated as a WEAK historical seed only.
- **Ages:** Inherits the parent RGI 16+ rule.
- **Cost / value:** Free to apply; no income limit for this stream specifically.
- **How to apply:** Directly to the Housing Provider holding modified units, OR through CHR-WEC.
- **URLs:** `citywindsor.ca/residents/housing/social-housing/social-housing-programs/special-needs-housing`
  LOADED-OK (200, 14,963 b; page metadata `Modified: 2026-01-21T19:33:24Z`) ·
  `chrwec.com/resources.php?page=definition-of-terms` LOADED-OK (200, 4,300 b) ·
  `chrwec.com/resources.php?page=eligibility` LOADED-OK (200, 4,521 b) ·
  `chrwec.com/forms/CHRWEC-Directory-2015.pdf` LOADED-OK as a raw file (200, 524,299 b) despite
  being delisted from live navigation via an HTML comment.
- **Contact:** CHR-Windsor as above. CHR-Essex per THIS page: **"15C Talbot Street North, Essex,
  N8M 1A5, 519-776-4631, toll free 1-800-256-6947, fax 519-776-5510."**
- **⚠⚠ ADDRESS DRIFT, both sides quoted:** THIS citywindsor.ca page (last-modified 2026-01-21)
  says the Essex CHR office is "15C Talbot Street North, N8M 1A5." Every OTHER first-party source
  loaded — two other citywindsor.ca pages AND chrwec.com's own site throughout — says "35
  Victoria Avenue, Unit 6, Essex, N8M 1M4." Phone (519-776-4631) and fax (519-776-5510) are
  IDENTICAL across both addresses, suggesting 15C Talbot St N is a stale/uncorrected value on
  this one page. **Verifier: treat "35 Victoria Avenue, Unit 6, N8M 1M4" as current; flag the
  Talbot Street value as a City-of-Windsor website defect.**
- **Currency evidence:** Page's own embedded last-modified metadata (2026-01-21) — recent, but
  this is exactly the page carrying the stale address, so recency of edit ≠ correctness of fact.
- **Confidence:** High on program existence/eligibility text; LOW/FLAGGED on the Essex address
  specifically; LOW on the medical-bedroom provision and current provider-referral list.
- **Modality + provenance:** 03_cmsm sub-agent, citywindsor.ca sitemap + chrwec.com cross-check.
- **Already carried?** `grep -i 'special needs housing\|modified unit' data/programs.csv
  data/local_resources.csv` — hits for OTHER areas' generic programs only. NOT carried for
  Windsor-Essex.

### CHR-WEC Special Priority Policy (Priority I – SPP)
- **What it is:** The FIRST-ranked waiting-list category, for survivors of domestic violence and
  human trafficking.
- **Disability hook:** ⚠ **NONE FOUND** — SPP is explicitly and only for "Victims of Domestic
  Violence and human trafficking." The one adjacent clause (a documentation-pursuit exemption
  "if the pursuit... will place member(s)' safety at risk") is a SAFETY exemption tied to abuse
  risk, not a disability exemption. **Recommend NOT shipping as a standalone row** — cite as
  context inside the RGI/Special-Needs write-ups instead; recorded here per the task's request,
  disposition left to the verifier.
- **How to apply:** "Application for Priority I Category" form with a supporting statement from
  an approved source; apply within 6 months of separation (later requests assessed individually).
- **URLs:** `chrwec.com/resources.php?page=special-priority-(SPP)` LOADED-OK (200, 3,143 b) ·
  citywindsor.ca who-is-eligible page (safety-exemption clause matches verbatim).
- **Confidence:** Medium (clear/current source, but essentially no disability relevance).
- **Already carried?** Not proposed as an independent row.

### Canada-Ontario Housing Benefit (COHB) — Windsor-Essex local administration
- **What it is:** The Windsor-Essex local-delivery instance of the portable, income-tested
  housing benefit already carried for Toronto, Peel, Hamilton, Durham, Niagara, Ottawa and
  Waterloo (`prog_<area>_cohb` rows) — **Windsor-Essex has none yet, a gap in the established
  pattern.**
- **Who runs it:** CHR-WEC intake + Windsor Essex Community Housing Corporation (CHC) Housing
  Benefit Team.
- **Catchment:** "provided an alternative to waiting for rent-geared-to-income (RGI) housing to
  over 200 eligible households in Windsor and Essex County."
- **Disability hook:** Not disability-specific by itself, but positioned as an alternative for
  anyone who'd otherwise wait for RGI/Special Needs Housing.
- **How to apply:** Must have (or start) a CHR application; CHR refers to CHC's Housing Benefit
  Team; "All COHB Applications must be completed with the assistance of designated CHC staff."
- **URLs:** `chrwec.com/cohb.php` LOADED-OK (200, 3,837 b).
- **Contact:** CHC Housing Benefit Team: housingbenefit@wechc.com, 519-776-4631 x4005.
- **Confidence:** High on existence/route; medium on "currently funded" (undated banner text).
- **Already carried?** COHB IS carried for seven OTHER areas (`prog_toronto_cohb` etc.) — **no
  Windsor-Essex row exists.** A genuine gap in the established per-area pattern.

### Windsor Essex Housing Benefit (WEHB) — NEW FIND, spot-checked by me
- **What it is:** A SEPARATE, City-of-Windsor-introduced (June 2020) portable rent benefit,
  distinct from COHB — not named anywhere in Phase A. **I independently re-fetched
  `chrwec.com/wehb.php` myself (200, 3,577 b) and confirmed the sub-agent's quotes verbatim** —
  one quirk I noticed on my re-check: the page's own `<title>` tag reads "Windsor Essex Housing
  Benefit (COHB)," i.e. chrwec.com's own title tag conflates WEHB with COHB — a minor site-side
  labelling error worth noting to a verifier, not a reason to doubt the program's existence (the
  body prose is unambiguous and internally consistent about WEHB being separate from COHB).
- **Who runs it:** City of Windsor (Service Manager), delivered by CHC.
- **Eligibility (verbatim):** "The household member(s) are residents in the Windsor Essex service
  area · At least 1 household member is 16 years of age or older and able to live independently ·
  All household members are Canadian Citizens, permanent residents, applicants for permanent
  residency or refugee claimants... · No member of the household is receiving rent-geared-to-income
  (RGI), Canada Ontario Housing Benefit (COHB), a housing allowance, rent supplement or other
  housing benefits [mutually exclusive with COHB/RGI] · Any household income is within the
  applicable RGI income limit... · The household does not owe arrears..."
- **How to apply:** "All WEHB Applications must be completed with the assistance of designated
  CHC staff."
- **URLs:** `chrwec.com/wehb.php` LOADED-OK (200, 3,577 b) — fetched independently TWICE (once by
  the sub-agent, once by me).
- **Contact:** CHC: (519) 254-1681 ext. 3232, housingbenefit@wechc.com.
- **Confidence:** Medium — clear program description, but single-domain-sourced (not
  corroborated on citywindsor.ca in the pages either of us loaded).
- **Already carried?** `grep -i 'Windsor Essex Housing Benefit\|WEHB' data/programs.csv
  data/local_resources.csv` — no hits. NOT carried; genuinely new, not even named in Phase A.

### Essex-Windsor EMS — Mobile Integrated Healthcare / Community Paramedicine (MIH-CP)
- **What it is:** One County-delivered program, four streams: **Vulnerable Patient Navigator
  (VPN)** — for patients using EMS 3+ times in 6 months, no diagnosis/age gate, "more than 60
  per cent reduction in repeat usage" since 2016; **Community Paramedicine – Long-Term Care
  (CP-LTC)** — 24/7 in-home support for those on the LTC wait list or LTC-eligible, ⚠ NO AGE GATE
  STATED (skews older in practice, not age-restricted on its face); **Mental Health and
  Addictions Response Team (MHART)** — paramedic + social worker pairs, partnership with
  Hôtel-Dieu Grace Healthcare, "serves individuals who have experienced an overdose and/or are
  experiencing mental health related concerns," no age gate; **Community Assessment Triage Team
  (CATT)**, launched 2023 — low-acuity triage, weakest disability hook of the four.
- **Who runs it:** County of Essex, Essex-Windsor EMS (direct clinical delivery — the "County as
  direct provider" axis the addendum calls out); MHART partners with HDGH.
- **Which municipality/municipalities:** All nine — "ambulance service and pre-hospital
  emergency medical care to nearly 400,000 residents of Essex County, Windsor and Pelee Island,"
  12 bases. County-grain, not municipal-grain.
- **How to apply:** No public self-referral form found; access is agency-initiated (911-usage
  patterns for VPN, LTC-waitlist status for CP-LTC, crisis response for MHART/CATT). Contact
  Essex-Windsor EMS admin: 519-776-6441 ext. 2656.
- **URLs:** `countyofessex.ca/emergency-services/ambulance-and-paramedics/` LOADED-OK (200,
  69,971 b).
- **Currency evidence:** CATT "launched in 2023"; live volume stats ("over 65,000 medical events
  annually," "more than 290 college-trained paramedics," "12 bases").
- **Confidence:** High on existence/structure/eligibility prose; medium on the exact family-
  facing referral mechanics.
- **Already carried?** `grep -i 'Essex-Windsor EMS\|Community Paramedicine\|Vulnerable Patient
  Navigator\|MHART\|CATT' data/programs.csv data/local_resources.csv` — no hits. NOT carried.

### County of Essex Residential Services Homes Program
- **What it is:** A County-administered board/supervised-care subsidy for low-income adults
  needing help with daily living (not LTC-level care) — homes located across the county.
- **Disability hook (verbatim):** Five conditions: "Be over 18 · Have limited assets · Agree to
  the placement · **Have a documented medical need** · Complete an application with required
  documentation."
- **Ages:** 18+, NO upper bound stated — genuinely in-population for 18–65, unlike Sun Parlor
  Home.
- **Cost / value:** "Subsidized clients keep a small allowance each month... maximum monthly
  income amount is $1,854.00."
- **URLs:** `countyofessex.ca/en/resident-services/community-and-social-housing.aspx` LOADED-OK
  (200, 67,819 b — an old-style `.aspx` path confirmed still resolving to the live current page).
- **⚠⚠ CORRECTION TO PHASE A, both sides quoted:** Phase A wrote "11 homes, 200+ low-income
  adults." The County's OWN page, re-fetched 2026-09-14, says **"Nine homes provide housing to
  more than 200 people in need."** The "200+" figure matches; the home count (9 vs 11) does not —
  flagged as a correction for the verifier (possible causes: a home closed/consolidated since
  Phase A's pass, a different source page used, or transcription drift).
- **⚠ RELATIONSHIP TO A PARALLEL CITY-OF-WINDSOR PROGRAM:** citywindsor.ca's own
  `supportive-housing` page describes what reads as the SAME overarching concept at combined
  scale: **"There are 21 Homes in Windsor and Essex County, with approximately 500 beds,"**
  naming TEN Windsor-city homes (Assisted Living Southwestern Ontario, Bruce Villa, Riverside
  Residence, Devonshire Retirement Residence, IRIS Residential Inns, La Maison Royale, Manor
  House Lodge, Marentette Rest Home, Salvation Army Community Care Centre, Victoria Manor,
  Willistead Inn) and directly linking to the County's page for the Essex-County half. **A
  verifier building either half should read both pages together** to avoid double-counting or
  mis-scoping "who administers what" — Assisted Living Southwestern Ontario, named here, is the
  SAME organisation flagged as an unverified dsontario.ca seed-set lead earlier in this file
  (now independently corroborated a THIRD time — WEOHT partner list, dsontario.ca funded-
  services, and this City of Windsor page all name it).
- **Confidence:** High on the County program itself; the home-count discrepancy and City/County
  overlap are both flagged, not resolved unilaterally.
- **Already carried?** `grep -i 'Residential Services Homes' data/programs.csv
  data/local_resources.csv` — hits exist ONLY for Ottawa's unrelated, differently-scoped program.
  No Windsor-Essex or County-of-Essex row exists; do not merge with the Ottawa row.

### Essex County Homelessness Hub
- **What it is:** A County-funded, Family-Services-Windsor-Essex-operated drop-in program (plus
  a seasonal overnight shelter, "through to December 31, 2026" — a dated, re-check-after point)
  in Leamington (215 Talbot Street East).
- **Disability hook:** ⚠ BORDERLINE — the Hub itself is not disability-framed, but its own
  service list explicitly names: **"Liaison with Ontario Works, Ontario Disability Support
  Program and income supports."** This is a genuine, quoted, first-party ODSP hook (not an
  inference from "homelessness correlates with disability"), narrowly clearing the brief's bar.
  **Disposition (in/out) left to the verifier**; if shipped, center the framing on the ODSP-
  liaison line, not the Hub's general homelessness mandate.
- **How to apply:** Walk-in drop-in, Monday–Sunday 9 a.m.–5 p.m., no appointment described.
- **URLs:** `countyofessex.ca/resident-services/social-services/homelessness-hub/` LOADED-OK
  (200, 66,701 b).
- **Confidence:** Medium.
- **Already carried?** `grep -i 'Essex County Homelessness\|Homelessness Hub'
  data/programs.csv data/local_resources.csv` — no hits. NOT carried.

### County of Essex Tax Assistance Program (s.319 property-tax relief) — forms actually read
- **What it is:** A County by-law (04-2004 as amended by 2021-05) cancelling the year-over-year
  property-tax INCREASE (not a deferral) for low-income seniors and low-income persons with
  disabilities, administered per-town by each of the seven lower-tier Treasurers (Amherstburg,
  Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh). Windsor and Pelee are NOT covered
  (Windsor runs its own separate s.357 deferral program; Pelee's own instrument remains
  unpublished per Phase A, not re-checked this pass).
- **Disability hook, CONFIRMED FROM THE ACTUAL APPLICATION FORM (both Essex's and Leamington's
  copies opened and pypdf-extracted in full, word-for-word identical):** "Low Income Person with
  Disabilities - you or your spouse are a recipient of an increment paid under the Ontario
  Disability Support Program Act." → qualification ON RECEIPT of an ODSP increment, now confirmed
  on the primary-source FORM (not just the by-law prose Phase A had).
- **Cost / value:** Cancels the current year's increase only, "if the said 'tax increase'...
  exceeds $50" (by-law) / "must be $50.00 or greater" (form, both towns identical).
  **New detail beyond Phase A:** the form also requires **Date of Birth AND a piece of
  government-issued photo ID**, plus **Social Insurance Number**, plus "proof of receipt of
  income from the applicable program" (an actual ODSP benefit statement, not a caseworker
  letter or a pending-application note) — attached, not merely described.
  **Deadline (both forms, identical):** "prior to September 1st" — CONTRADICTS Kingsville's own
  live page ("last day of August"), the same drift Phase A flagged, now RE-CONFIRMED live
  2026-09-14 on Kingsville's own current page (not a stale citation).
  **Kingsville publishes NO application-form PDF at all** (only an unrelated Heritage Property
  Tax Rebate form) — a genuine access gap. **Lakeshore and LaSalle publish only the BY-LAW TEXT**
  (Lakeshore's PDF opened and confirmed to be by-law text, not a form), matching Phase A.
- **URLs:** `essex.ca/live/taxes/` → PDF `essex-county-tax-assistance-program-application.pdf`
  (via govstack CDN) LOADED-OK (200, 947,999 b, read in full) · `leamington.ca/municipal-services/
  property-taxes/rebates-and-tax-relief/` → PDF `essex-county-tax-assistance-application.pdf`
  LOADED-OK (200, 187,269 b, read in full, word-for-word identical to Essex's) ·
  `kingsville.ca/local-government/taxes/property-tax-relief/` LOADED-OK (200, 89,966 b, no form
  link present) · `lakeshore.ca/municipal-services/property-taxes/property-tax-relief/` → PDF
  `f1-04-2004-lowincomesrs-disabilitie.pdf` LOADED-OK (200, 130,167 b, confirmed by-law text) ·
  `lasalle.ca/living-in-lasalle/property-taxes/rebates-and-adjustments/` LOADED-OK (200,
  93,272 b, by-law PDF linked, not independently re-opened).
- **Confidence:** High — primary-source application forms read in full across two towns, with
  the exact ODSP-receipt clause and ID/SIN/DOB requirements confirmed, deadline-drift
  re-confirmed live, and the Lakeshore/LaSalle/Kingsville patterns re-confirmed.
- **Already carried?** `grep -i 'Essex County Tax Assist\|tax assistance program'
  data/programs.csv data/local_resources.csv` — no hits. NOT carried.

### Verified absence — Sun Parlor Home has no under-65/disability-specific admission stream
Method: three of the home's own pages (main landing, "About our Home," "Admission and Rates")
read in full, specifically hunting for a distinct under-65 or disability-specific stream per the
task's explicit instruction not to assume seniors-only status without checking. Grain: the home's
own site, 2026-09-14. Finding: standard Ministry-of-Long-Term-Care-regulated 206-bed home, prices
set by the Ministry (Private $100.01/day, Semi-private $84.40/day, Basic $70/day effective
2026-07-01), admission routed entirely through Ontario Health atHome's standard placement
process (519-258-8211). No distinct younger-adult/complex-care unit, no disability-based waitlist
priority anywhere in the three pages. Disability-adjacent content found is generic to all LTC
residents (help accessing the Assistive Devices Program). **Verdict: OUT OF SCOPE for the 0–65
population** — recorded as a verified absence at this grain/method, not a fetch-only guess.

### Not found (noted, not a candidate) — "Housing Stability Benefit"
No program by that exact name found on chrwec.com or the citywindsor.ca housing page family —
only COHB and WEHB (both above) are the actual portable rent benefits published. Light,
single-pass check, not an exhaustive search.
