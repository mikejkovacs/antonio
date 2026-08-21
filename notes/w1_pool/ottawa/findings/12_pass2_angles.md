# Ottawa — 12_pass2_angles (pass 2, structurally new angles) — NEW CANDIDATES ONLY

Status: IN PROGRESS (written early per brief; re-saved as the hunt proceeds).
Register read first: `notes/w1_pool/ottawa/ottawa_pool.csv` — 396 rows, FROZEN. Everything below
is checked against those 396 names before being called new.

---

## ANGLE 1 — THE BY-LAW AND POLICY LAYER

### P2-01 · Special Considerations Program (diapers, incontinence and home-healthcare waste collection)
- **What it is:** A registered exemption from Ottawa's three-item bi-weekly garbage limit: an enrolled
  household may set out one extra 15 kg bag of medical/incontinence waste on the OFF week, on its
  fibres-recycling collection day.
- **Who runs it:** City of Ottawa, Solid Waste Services (municipal). Statutory basis: **Solid Waste
  Services By-law No. 2024-453**, s.8 (curbside limits and exemptions), s.12 (set-out requirements)
  and **Schedule "J"** (as added by By-law 2026-22).
- **Which municipality:** Ottawa (whole city, every curbside-eligible property).
- **Catchment, source's words:** by-law s.6(1) — the collection system applies "to all eligible
  properties approved for curbside collection services in accordance with Schedule 'B'"; the
  Program is for "eligible registered residential property locations."
- **Disability hook (quoted, from the by-law's Schedule "J" and the City page):** accepted items are
  "Diapers · Incontinence products · Casts · Catheters · Colostomy bags (empty and rinsed) ·
  Disposable pads · Gloves, masks, gowns, and aprons · Dialysis waste like tubing, filters,
  disposable towels, and sheets · Gastric and nasal tubes (empty and rinsed) · IV bags and tubing
  (empty and rinsed) · Used dressings (not blood saturated)". The City page frames it as
  "an exemption program for the collection of diapers, incontinence waste and home healthcare
  waste that cannot be disposed of within the three-item garbage limit."
  ⚠ **The hook is the WASTE STREAM, not a named disability** — there is no diagnosis test and no
  income test published. A family caring for a tube-fed, catheterised or incontinent person
  qualifies on the waste alone. This is exactly the "unnamed sentence, not a programme" shape.
- **Ages:** none published — no age condition anywhere in the by-law or on either page.
- **Cost / value:** free. Value = avoiding the yellow-bag fee (Schedule "A") for every bag over the
  three-item limit. Standard limits still apply on garbage weeks.
- **How to apply:** register at `311.ottawa.ca` (service id `863c338c-b0d8-ea11-a813-000d3af4346a`)
  or call **3-1-1**. ⚠ **Registration must be RENEWED ANNUALLY** — "If the registration has not been
  renewed before the one-year deadline, the address will be removed from the collection list." That
  renewal trap is the operational fact a caregiver loses.
- **URLs:**
  - `https://ottawa.ca/en/garbage-and-recycling/garbage/special-considerations-program` — LOADED-OK (r.jina.ai, full body quoted above)
  - `https://ottawa.ca/en/3-1-1/apply-or-register/diapers-and-incontinence-products-collection` — LOADED-OK (r.jina.ai)
  - `https://ottawa.ca/en/living-ottawa/laws-licences-and-permits/laws/laws-z/solid-waste-services-law-no-2024-453` — LOADED-OK, 111,707 b, Schedule "J" read verbatim
  - `https://311.ottawa.ca/en/3-1-1/service/?id=863c338c-b0d8-ea11-a813-000d3af4346a` — the registration form (external 311 portal), not loaded
- **Contact:** 3-1-1 (TTY 613-580-2401 per the City's standard contact block); 311.ottawa.ca
- **Currency evidence:** the by-law text carries **2026 amendments in-line** — Schedule "J" is
  "(By-law 2026-22)", the yellow-bag definition cites "By-law 2025-467, By-law 2026-22", and
  Schedule "A" fees cite By-law 2026-247. The programme is being actively amended in 2026.
- **Confidence:** HIGH — two City pages plus the by-law itself, mutually corroborating on the item list.
- **Modality + provenance:** ANGLE 1. Found by enumerating the by-law A-Z index (which pass 1's A-Z
  sweeper explicitly dismissed as "a by-law index, not a services index") and reading Schedule "J"
  of the Solid Waste Services By-law. The web page was reached FROM the by-law, not the other way round.
- **Already carried?** `grep -i "special consideration|incontinence" data/local_resources.csv
  data/programs.csv` → 0 in local_resources, 9 in programs, **none of them Ottawa**. The project
  already ships this exact SHAPE for other areas — `prog_halton_healthcare_bag_tags`,
  `prog_vaughan_medical_waste_exemption`, `prog_aurora_assisted_collection` — which both confirms
  it is in-scope and confirms Ottawa's is missing.
- ⚠ **Web-page-vs-by-law divergence found (the angle-1 signature, small but real):** the 3-1-1 apply
  page tells residents to "visit the City's [Solid Waste Management by-law]" at
  `ottawa.ca/en/solid-waste-management-law-no-2006-300` — a **repealed** by-law number. The
  governing instrument is 2024-453. The 3-1-1 page also says the off-week bag goes out "on the same
  day as **black bin** collection" while the programme page says "**fibres recycle bin** collection
  (formally called black bin)". Same day, two vocabularies, one stale legal citation.

---

## ANGLE 2 — PROCUREMENT AND CONTRACTS AS A PROVIDER INDEX

Method: downloaded the City's **Delegation of Authority — Contracts Awarded** reports (every
procurement ≥ $25,000) as PDFs from `documents.ottawa.ca`, extracted with `pypdf`, and read the
**Community and Social Services** and **Transit Services** rows in full rather than searching them.
Three reports read: Jan–Jun 2024 (28 pp, 235,000 chars), Jul–Dec 2024 (49 pp, 243,344 chars),
Jan–Jun 2025 (51 pp, 259,088 chars). ⚠ **Jan–Jun 2025 is the most recent report the City has
published** — read 2026-08-21, so the disclosure is ~14 months stale; a 2025-H2 or 2026 award
would not appear.

### P2-02 · The six agencies contracted to deliver the City's Home Support Services
- **What it is:** The City of Ottawa's subsidised **Home Support Services** (homemaking / light
  housekeeping etc., pool O035 + O132) is not delivered by City staff — it is bought on a
  **standing offer from six named home-care agencies**. The pool carries the City programme; it
  does not carry the agencies that actually show up at the door.
- **Who runs it:** City of Ottawa, Community and Social Services (buyer) → six contracted providers.
- **Quoted verbatim from the Jan–Jun 2025 report, contract `38624-95254-S01`:**
  > "Community and Social Services — Standing Offer to provide Professional Home Support Services
  > for a two-year and ten-month period. PE = Specialized Expertise. Initial $ 9,208,333.33 —
  > **COMFORT KEEPERS, ALTERNACARE INC, GEM HEALTH CARE, PARAMED HOME HEALTH, SECOND FAMILY CARE,
  > VHA HOME HEALTHCARE**"
  A predecessor two-month bridge extension of the same contract number (`24421-95254-S01`) appears
  in the same report, which is how you can see this was a re-procurement, not a new service.
- **Which municipality:** Ottawa (city-wide).
- **Catchment:** the City's Home Support Services catchment — city-wide; the contract does not zone
  the providers, unlike Snow Go.
- **Disability hook:** inherited from the City programme (Home Support Services is means-tested and
  keyed to being unable to do the work; see pool O035/O132 for the eligibility prose). The
  procurement record itself carries no eligibility text — it is a PROVIDER index, which is the point.
- **Cost / value:** $9,208,333.33 over 2 years 10 months — the size tells you this is the City's
  main purchased home-support channel, not a pilot.
- **How to apply:** through the City programme (3-1-1 / Community and Social Services), not the
  agencies directly.
- **URLs:** `https://documents.ottawa.ca/sites/default/files/Contracts%20Under%20Delegation%20of%20Authority%20January%201%20to%20June%2030%202025-AODA.pdf`
  — LOADED-OK (HTTP 200, 1,629,499 bytes, 51 pages, text extracted with pypdf);
  `https://ottawa.ca/en/business/procurement/contracts-awarded` — LOADED-OK (r.jina.ai, 8,324 b), the index page.
- **Contact:** via 3-1-1; each provider has its own Ottawa office (not individually verified this pass).
- **Currency evidence:** an award dated inside the Jan 1 – Jun 30 2025 reporting period, for a term
  running 2 years 10 months from award — i.e. live now.
- **Confidence:** HIGH that these six hold the City contract (first-party procurement disclosure);
  **MEDIUM** on each agency as an Ottawa row until its own site is swept — that own-site leg is NOT
  done and is the honest residual.
- **Modality + provenance:** ANGLE 2. Nobody searched for these; they fell out of reading the
  Community and Social Services rows of a procurement PDF.
- **Already carried?** `grep -i` on `data/local_resources.csv` + `data/programs.csv`: Comfort
  Keepers 0, Alternacare 0, GEM Health Care 0, Second Family Care 0, ParaMed 5 (carried for other
  areas — **catchment check needed, not an Ottawa row**), VHA carried and also already pool O259.
  Five of six are new to the pool; none is an Ottawa row in `data/`.

### P2-03 · Vezina Opticians — the City's contracted vision-care supplier for social-services clients
- **What it is:** The optical benefit a City of Ottawa social-assistance client actually receives is
  supplied under a City contract by one named optician. This is the delivery agent behind the
  discretionary/mandatory vision benefit, and it is not on any City programme page.
- **Quoted verbatim, Jan–Jun 2024 report, contract `30022-62526-T01`:**
  > "Community and Social Services — Supply of vision care products and services **to clients of the
  > Community and Social Services Department** for a three-year period and two optional one-year
  > periods. Amendment $ 65,800.14 — **VEZINA OPTICIANS**"
- **Which municipality:** Ottawa.
- **Catchment:** "clients of the Community and Social Services Department" — the City's own OW /
  social-assistance caseload, in the contract's words.
- **Disability hook:** indirect but real — vision care for social-assistance recipients is the
  route by which an ODSP/OW client in Ottawa gets glasses; the disability hook lives in the benefit,
  not the contract.
- **Cost / value:** no cost to the client; $65,800.14 amendment on a 3-year + 2×1-year contract.
- **How to apply:** through a City caseworker, not by walking in — the contract is with the City.
- **URLs:** `https://documents.ottawa.ca/sites/default/files/Contracts%20awarded%20under%20delegation%20of%20authority%20for%20Jan-June%202024-AODA.pdf`
  — LOADED-OK (HTTP 200, 751,267 bytes, 28 pages, pypdf).
- **Currency evidence:** an amendment awarded in the Jan–Jun 2024 window on a term with two
  optional one-year extensions — plausibly live; **not** independently confirmed against a 2026 source.
- **Confidence:** MEDIUM — the contract is first-party and unambiguous, but I did not confirm the
  contract is still in force in 2026 and did not do the own-site leg on the optician.
- **Already carried?** `grep -i vezina data/` → 0; pool → 0.

### P2-04 · Para Logistics Ltd — the contracted operator of Para Transpo's taxi service
- **What it is:** Para Transpo's wheelchair-accessible and non-accessible **taxi** trips are not run
  by OC Transpo; they are bought from a single contractor.
- **Quoted verbatim (same contract number in two consecutive reports), `01316-95294-G01`:**
  > Jul–Dec 2024: "Transit Services — Provision of wheelchair accessible and non-accessible taxi
  > services for Para Transpo **until 31 January 2026**. Extension & Amendment $ 6,654,444.00 —
  > **PARA LOGISTICS LTD**"
  > Jan–Jun 2025: same description, "Extension & Amendment $ 791,444.00 — PARA LOGISTICS LTD"
- **Why it matters:** it dates an expiry. The contract is written to **31 January 2026** — already
  past — and no successor award appears, because the City has published no procurement report after
  Jun 2025. Whoever operates Para Transpo taxi trips today is not established by the public record.
  Pool O040 (Para Transpo Taxi Coupon Program), O060 (accessible-taxi mandate), O114 and O115 name
  taxi bodies; **none of them is the actual Para Transpo taxi contractor.**
- **URLs:** the Jul–Dec 2024 and Jan–Jun 2025 DOA PDFs above — both LOADED-OK.
- **Confidence:** HIGH on the contract as awarded; **LOW on current operation** — the term has expired.
- **Already carried?** `grep -i "para logistics" data/` → 0; pool → 0.
- **Related, same reports:** `34924-93937-G01` — LAVA COMPUTER MFG. INC., "Maintenance services for
  290 card readers/adapters … for the Mobile Fare Payment Application solution **used in Para
  Transpo buses and taxis**" — corroborates that ParaPay hardware sits in contractor taxis, which is
  why Presto/ParaPay behave differently across the two (pool O008/O023).

### P2-05 · Cultural Interpretation Services — contracted language access to City social services
- **Quoted verbatim, Jan–Jun 2024 report, contract `30023-96175-P01`:**
  > "Community and Social Services — **Cultural interpretation services to facilitate access to City
  > of Ottawa Community and Social Services Department programs and support for non-French and
  > English speakers** for a three-year period and two optional one-year periods. PE = Specialized
  > Expertise. Initial $ 1,216,350.73 — **CULTURAL INTERPRETATION SERVICES**" (the vendor's name is
  > the same phrase as the service, which is why a keyword search never finds it)
- **Why it matters:** Ottawa's published access story is bilingual (English/French, pool O021, O057).
  This contract is the THIRD channel — a $1.2M interpretation service for families who speak
  neither. For a caregiver navigating OW, child care subsidy or Residential Services Homes in a
  third language, this is the access route, and it appears on no programme page I loaded.
- **Confidence:** MEDIUM — first-party contract; the vendor's own surface not swept this pass.
- **Already carried?** pool 0, `data/` 0.
- ⚠ Distinguish from `29122-96146-S01` (Office of the City Clerk, LIONBRIDGE LTD / IRVINE
  INTERPRETATION INC.) — that is Council-meeting interpretation, not client-facing.

### P2-06 · Ottawa Public Health Dental Health Clinics (four sites) — and the ODSP WRONG-DOOR routing
- **What it is:** Ottawa Public Health runs **four City-operated dental clinics** and is the local
  delivery agent for Healthy Smiles Ontario. Found via ANGLE 2 (three separate procurement rows
  fitting out the clinics), then verified on OPH's own site.
- **Who runs it:** Ottawa Public Health (a City of Ottawa entity) — municipal.
- **Which municipality:** Ottawa. **Four Locations Serving Ottawa**, quoted verbatim:
  > "NEW! East: **255 Centrum Boulevard** · West: **1580 Merivale Road, Suite 400** ·
  > South: **2525 St. Laurent Boulevard, Suite 201** · Downtown: **40 Cobourg Street**"
- **Catchment:** Ottawa residents enrolled in the named programmes.
- **Disability hook — TWO, and the second is a trap.** Quoted verbatim from OPH:
  1. > "Note: If your family is covered by Ontario Works or **Ontario Disability Support Program**,
     > your children **17 and under are automatically enrolled in the Healthy Smiles Ontario
     > program**. You will receive a Healthy Smiles Ontario card…"
     — an automatic, no-application child benefit that follows an ODSP household.
  2. ⚠ **The clinics themselves do NOT serve ODSP adults.** "Our services are available for those
     enrolled in: Healthy Smiles Ontario (HSO) · Ontario Seniors Dental Care Plan (OSDCP) ·
     **Ontario Works (OW)** · **Essential Health and Social Supports (EHSS)** · Canadian Dental Care
     Plan (CDCP)*". ODSP is absent from that list; the ODSP section of the same page instead says
     "The Ontario Disability Support Program covers the cost of dental health services. Visit the
     **Ottawa Dental Society** webpage or call **613-523-3876**." So an ODSP adult who books at a
     City dental clinic is at the wrong door, and the right door is a private-practice referral line.
     **This is the angle-1/2 signature on a health service:** one page, two audiences, opposite routes.
  3. *CDCP clients "must first call Ottawa Public Health's Dental Information Line … to determine
     eligibility to receive dental services at our clinics" — the CDCP card alone is not admission.
- **Ages:** HSO is 17 and under; the clinics serve adults through OW/EHSS/CDCP/OSDCP.
- **Cost / value:** free at the clinic to those enrolled in the listed programmes.
- **How to apply:** **Dental Information Line 613-580-3300** — "Services are by appointment only."
  OW adults: 613-580-3300 **option 2**.
- **URLs:**
  - `https://www.ottawapublichealth.ca/en/public-health-topics/dental-health.aspx` — **LOADED-OK**
    (HTTP 200, 46,540 bytes raw, 29,848 chars of text). ⚠ Client note: `r.jina.ai` returned a
    242-byte stub for this host; a **plain `curl --compressed` with a desktop browser User-Agent**
    got the full body. Vary the client.
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/help-paying-health-services/dental-health/dental-care-adults` — **BLOCKED/JS-only**: r.jina.ai returns
    242 bytes with "This page contains iframe that are currently hidden"; a browser-UA curl to
    `ottawa.ca` gets an **Incapsula** stub ("Request unsuccessful. Incapsula incident ID:
    10230000524268"). Two clients, both refused. Not recorded as absent — recorded as blocked.
- **Contact:** Dental Information Line **613-580-3300**; four addresses above.
- **Currency evidence:** the "**NEW!** East: 255 Centrum Boulevard" flag on OPH's live page,
  independently corroborated by the City's own procurement record — Jul–Dec 2024 report,
  `30924-90922-T04`, "All labour, equipment and materials for the fit-up of the **Centrum Ottawa
  Public Health Dental Clinic**. Amendment $1,581,000.00 BRAWN CONSTRUCTION LTD", plus
  `37324-42594-C01` "furniture for the **Orleans Dental Clinic, located at 255 Centrum Blvd**"
  and `30923-90922-T01` "fit-up of the Ottawa Public Health Dental Clinic located at **40 Cobourg
  Road**". A build-out contract is stronger currency evidence than a page date.
- **Confidence:** HIGH.
- **Modality + provenance:** ANGLE 2 → ANGLE 1. The clinics surfaced as construction line-items in
  the Delegation of Authority reports; the eligibility list and the ODSP wrong-door routing came
  from OPH's own page.
- **Already carried?** `grep -i dental` — 6 pool hits, all other things (Wabano's clinic O265, an
  ottawa.ca dental-health URL fragment). **No OPH dental clinic row in the pool.** `data/` has 30
  dental hits, none of them Ottawa Public Health.

### P2-07 · The Olde Forge Recreation Fee Assistance Program — ⚠ THE DURHAM/AJAX SHAPE, FOUND IN OTTAWA
- **What it is:** A fee-assistance fund at The Olde Forge Community Resource Centre that pays up to
  **$50 per program period** toward its recreation program fees. **It exists only inside a
  three-page application PDF on the agency's own server. There is no web page for it**, and the
  numbers that decide eligibility are printed nowhere else.
- **Who runs it:** The Olde Forge Community Resource Centre (charity / community resource centre;
  also one of the nine City-contracted Snow Go agencies — pool O014, which carries it ONLY as a
  snow agency).
- **Which municipality:** Ottawa. Catchment, quoted: "All members of the Olde Forge Recreation
  Program **who reside within the City of Ottawa** can apply for fee assistance"; applicants who are
  not City of Ottawa residents are excluded.
- ⚠ **THE CONTRADICTION — the prose says seniors, the criteria say disability.** The information
  sheet's narrative frames it twice as a seniors' programme:
  > "The Olde Forge Community Resource Centre offers an inclusive barrier free **seniors'**
  > recreational program open to all Ottawa **seniors**." … "The Recreation Fee Assistance Program
  > provides financial assistance to low income **seniors**."
  But the binding **Eligibility Criteria (section B)**, and the tick-list on the application form
  itself, read:
  > "Participants must be residents of the city of Ottawa, and will provide proof of active
  > enrolment in one or more of the following programs: a. GIS (Guaranteed Income Supplement).
  > b. **ODSP (Ontario Disability Support Program)** c. **Canada Pension Plan Disability Benefit**
  > d. **Ontario Works plus proof of disability and/or senior.** e. **Essential Health and Social
  > Supports plus proof of disability and/or senior** f. Revenue Canada Notice of Assessment
  > g. Special Circumstances…"
  **ODSP and CPP-D each qualify on their own, with no age condition** — while the surrounding prose
  would stop a 45-year-old ODSP recipient from ever applying. This is the Whitby MS-410 pattern
  reproduced: the governing criteria are more generous than the page's framing.
- **Corroborating that under-65 disability really is in scope here:** the agency's own site title,
  read verbatim from `oldeforge.ca` (HTTP 200, 31,015 b): "Olde Forge Community Resource Centre —
  **Programs and services for seniors and adults with disabilities**." The agency serves both; only
  the fee-assistance narrative says "seniors".
- **Numbers published in the PDF and NOWHERE else** (the Ajax "fee is on page 1 of the application
  and on no web page" shape):
  > "**Low income is defined as below $25,000 for a single individual, and below $32,000 for a
  > household** (defined as two or more persons). **Senior is considered any person over the age of
  > 60 years.**"
  and "Approved applicants may be eligible up to a maximum amount of **$50** in fee assistance
  during each program period and are strongly encouraged to pay a **minimum of 25%** of the program fee."
- **Ages:** no age floor for the ODSP / CPP-D routes; "senior" defined as 60+ for the age route.
- **Cost / value:** up to $50 per program period; membership in the recreation program is free
  ("There is no cost to become a member").
- **How to apply (three steps, all offline — quoted):** "Step 1: Pick-up an application form at the
  Olde Forge (**2730 Carling Ave**) in person or call and ask to have one mailed to you. Step 2:
  Complete the application form. Step 3: Call the Olde Forge to schedule a convenient time to bring
  in your completed application for review and approval **in confidence to the Program Manager**."
  Accepted at any time; "Funds are limited."
- **URLs:**
  - `https://www.oldeforge.ca/images/forms/Rec-Fee-Support-Program-information-and-application-form.pdf`
    — **LOADED-OK** (HTTP 200, 106,869 bytes, 3 pages, extracted with pypdf; browser-UA curl)
  - `https://www.oldeforge.ca/` — LOADED-OK (HTTP 200, 31,015 b)
  - `https://www.oldeforge.ca/programs-services/recreation` — **404** (guessed path; the programme
    has no page at that address)
- **Contact:** The Olde Forge, **2730 Carling Ave**, Ottawa — **613-829-9777** (both from the PDF).
- **Currency evidence:** the form is the agency's current published application (live on its own
  server, reached from a search index today); it names a current Program Manager sign-off block and
  current thresholds. ⚠ The PDF carries **no revision date** — that is the honest weakness here, and
  the reason I am not calling the $25,000/$32,000 thresholds "current" without a phone check.
- **Confidence:** **HIGH** that the document is the agency's real application and that ODSP/CPP-D
  are standalone eligibility routes; **MEDIUM** on the dollar thresholds being current (undated PDF).
- **Modality + provenance:** ANGLE 1. Reached by hunting for the APPLICATION FORM behind a
  fee-assistance programme rather than for a programme name — the search that found it was for
  Ottawa recreation fee assistance policy, and this PDF sat on a community agency's server, not the
  City's. Nothing on ottawa.ca points to it.
- **Already carried?** `grep -i "olde forge" data/local_resources.csv data/programs.csv` → the
  agency is not in `data/`. Pool O014 carries The Olde Forge **as a Snow Go zone agency only** —
  this programme is not in the pool at any of the 396 rows.

### P2-08 · WOCRC's blanket Community Support Services subsidy — an UNNAMED SENTENCE in a dated brochure PDF
- **What it is:** A means-tested subsidy that applies to **every** WOCRC Community Support Service —
  transportation, Diners Clubs, Meals on Wheels, foot care, the Adult Day Program. It has no name,
  no web page and no application form; it is **one sentence on page 3 of a brochure PDF**.
- **Quoted verbatim** (WOCRC *Community Support Services* brochure, "Updated May 2025", p.3):
  > "**Financial subsidy may be available for any of the services.** Please speak to a Program and
  > Service Coordinator by calling **613-591-3686, option 3**."
- **Who runs it:** Western Ottawa Community Resource Centre (charity; also a City Snow Go agency,
  pool O019).
- **Which municipality:** Ottawa. **Catchment, quoted:** "Our Community Support Services are
  available to **seniors aged 55+ and adults with a physical disability** living in the communities
  of **Kanata, Stittsville, Nepean and West Carleton**." ⚠ Note the floor is **55**, not 65 — and
  "adults with a physical disability" carries **no age condition at all**. Squarely in the 0–65 scope.
- **Disability hook, quoted:** "Community Support Services are for individuals who need support to
  function independently at home, **because of a disability**, illness or limitation due to aging."
- **Cost / value — the fee schedule this subsidy discounts, all quoted from the same PDF and
  published nowhere else I found:**
  - Transportation: 1–10 km **$12** · 11–30 km **$17** · 31–50 km **$22** · 51–70 km **$32** ·
    71–90 km **$42** · over 91 km **$0.50/km**. "Drives not cancelled are subject to fees."
    Wheelchair-accessible vehicles can be requested.
  - Diners Clubs **$12.00/meal**; transportation to Diners Clubs **$10.00/round trip (up to 30 km)**
  - Meals on Wheels hot **$8.50/meal**; frozen **$7.50 each (min. 5 delivered)**; fresh vegetarian
    Indian meals **$10.00 each**
  - Foot care clinics **$27.00** ("please bring your own clean towel")
  - Adult Day Program **$26.00/full day, $21.00 evening, $13.00/half day**; ADP transportation
    **$11/round trip (up to 30 km)**
  - Telephone Assurance and Activity Café (Crafty Seniors): **free**
- ⚠ **A GATE THAT EXCLUDES MOST DISABILITY CLIENTS, quoted:** the Adult Day Program's clients
  "are referred through **Ontario Health atHome** and **must have clear diagnosis of dementia**."
  So WOCRC's ADP is NOT open to the physical-disability population the rest of the bundle serves.
  Pool O246 flagged the dementia caveat abstractly; **this is the first-party sentence behind it.**
- **How to apply:** phone **613-591-3686 option 3** (Program and Service Coordinator) for everything,
  including the subsidy. Monthly billing; cancel ≥1 business day ahead or be charged.
- **URLs:** `https://wocrc.ca/wp-content/uploads/2025/05/CSS-Brochure-May-2025-new-1.pdf` —
  **LOADED-OK** (HTTP 200, 704,802 bytes, 3 pages, pypdf). Reached by enumerating `wocrc.ca`'s
  `wp-sitemap.xml` (400 URLs) and then a domain-scoped search — **it is not linked from any
  programme page I loaded.**
- **Contact:** WOCRC, 2 MacNeil Court, Kanata ON K2L 4H7; second site 3865 Old Richmond Road
  (Hollyer House), Bells Corners; 613-591-3686 opt. 3; fax 613-591-2501; css@wocrc.ca; adp@wocrc.ca.
- **Currency evidence:** the PDF's own footer, "**Updated May 2025**", plus the `/2025/05/` upload
  path — a dated first-party artefact, which is exactly what pool O246 records as missing
  ("Currency evidence: not established as a single artefact").
- **Confidence:** HIGH.
- **Modality + provenance:** ANGLE 1 (search for the HELP, not for a programme name). The subsidy
  is unnamed, so no programme-name search could ever have returned it.
- **Already carried?** pool has O019 (WOCRC as a snow agency), O313 (WOCRC Transportation) and O246
  (the bundle pattern, cost/route/currency all "not stated"). **The subsidy sentence, the whole fee
  schedule, the 55+ floor and the dementia gate are new.** `grep -i wocrc data/` → 0.
- **Corroborating the same shape one agency east:** EORC publishes the equivalent —
  "Subsidies may be available to low income individuals **pending a financial assessment**", with
  613-741-6025 ext. 123 named for subsidy enquiries. Same unnamed-sentence shape, different agency.
  I did not load EORC's `CSS_List_of_Services_Eng.pdf` (dated `/2021/01/`, so likely stale) — flagged.

### P2-09 · (Completion, not a new entity) Pool O246's bundle pattern — the missing dated artefact and the 55+ floor
- O246 records the "seniors + adults with a physical disability" bundle across the community
  support agencies with `cost` = "not stated", `route` = "not stated", `currency_evidence` = "not
  established as a single artefact". **P2-08 supplies all three for WOCRC** (dated May 2025
  brochure, full fee schedule, single phone route). It also corrects an assumption: the bundle's age
  floor at WOCRC is **55**, not 60 or 65, and the disability leg has **no age condition** — so the
  bundle is more in-scope for a 0–65 product than O246's framing implies.
- **Residual inside the same pattern, NOT chased to depth this pass** (named so a verifier can
  finish it): `wocrc.ca/program/social-prescribing/`, `wocrc.ca/program/fostering-inclusive-communities-for-senior-with-hearing-loss-fics-project/`,
  `wocrc.ca/program/caregiver-support/`, `wocrc.ca/program/diners-clubs/`,
  `eorc-creo.ca/program/home-help-programs/`, `eorc-creo.ca/program/client-intervention-assistance/`,
  `owcs.ca/services/assisted-living-service`, `owcs.ca/services/grocery-shopping-bus`.
  `grep -i` on the pool: "Social Prescribing" 0, "hearing loss" 0, "Home Help" 0, "Diners" 0,
  "Grocery Shopping Bus" 0. Method used to reach them: `wp-sitemap.xml` enumeration per agency
  (thegoodcompanions.ca 96 URLs · wocrc.ca 400 · rosss.ca 656 · eorc-creo.ca 109 · owcs.ca 47).

---

## ABSENCES AND NEGATIVES FROM THIS PASS (each with grain + method)

1. **No assisted / door-side waste collection for people who cannot get bins to the curb.**
   GRAIN: the governing instrument. METHOD: full text of **Solid Waste Services By-law No. 2024-453**
   (111,707 bytes, read end to end) searched for `unable`, `assisted collection`, `door-to-door`,
   `physically` — **zero matches**; plus the curbside-collection page. The project ships this exact
   service for another area (`prog_aurora_assisted_collection`), so its absence in Ottawa is
   informative, not an oversight. ⚠ BOUNDED: I did not walk the 311 service catalogue, where an
   unnamed accommodation could sit. Not a verified absence at the city grain — a verified absence at
   the by-law grain.
2. **The City of Ottawa Access By-law No. 2026-139 is about DRIVEWAYS, not accessibility.**
   Read in full (36,222 b): "A by-law … to regulate pedestrian and vehicular access to private
   property within City highways." Recorded because the name is a trap for the next agent — a
   by-law-index sweep will surface it under "Access" and it is not a disability instrument.
   Likewise **Safe Access By-law 2026-215** is not a disability instrument.
3. **No support-person free-admission provision in the Parks and Facilities By-law No. 2025-251.**
   GRAIN: that by-law only (47,057 b, read in full). It DOES define "mobility assistive device" and
   a service-animal test (visual indicators such as a vest/harness, **or** documentation from a
   named regulated health profession), but carries no support-person admission rule. The City's
   support-person answer, if any, is a fee-schedule/policy matter, not a by-law matter — and the
   national **Access 2 Card** (already in `data/programs.csv`, 4 hits) is the instrument that
   actually delivers this in Ottawa venues.
4. **Corroboration of pool O393 (no vulnerable-persons / emergency registry) from a second surface.**
   `…/accessibility-city/emergency-plans-persons-disabilities/emergency-preparedness` (loaded in a
   real browser) is 72-hour-kit ADVICE only — no registry, no sign-up, no list. Two independent
   City surfaces now agree.
5. **The City's own accessibility tree is a signpost layer, not a service catalogue.** Seven
   sections; the two that looked new resolve to prose. `…/community-supports-healthcare-recreation/financial-supports-recreational-programs-persons-disabilities`
   reads, in full: "To learn more about payment plans and financial supports for recreational
   programs, including people with disabilities, please visit the Registration, terms and
   cancellations webpage." It is a redirect in prose form — every route it names is already pool
   O009/O032/O049.
6. **The City has published no Delegation of Authority procurement report since Jan–Jun 2025.**
   Read 2026-08-21 from `ottawa.ca/en/business/procurement/contracts-awarded`. Consequence: the
   Para Transpo taxi contract (expiry written as **31 January 2026**) has no published successor,
   and any 2025-H2 / 2026 social-services award is invisible. This is a limit on ANGLE 2, not a finding.

7. **Ottawa's Licensing By-law licenses ROOMING HOUSES but NOT group homes, residential care homes
   or retirement homes — SETTLED, and it is a clean negative.**
   GRAIN: **Licensing By-law No. 2002-189**, its complete schedule list. METHOD: the by-law page is
   **iframe-rendered and defeated `r.jina.ai` twice (240 b)**; enumerated instead in the
   **claude-in-chrome browser**, which returned the full "Businesses Regulated by Licensing" list —
   **36 schedules**: Auctioneers (1), Driving School Operators and Driving Instructors (2), Public
   Garages (3), Snow Plow Contractors (4, By-law 2024-418), Amusement Places (5), All Night Dance
   Events (6), Food Premises (7, By-law 2026-160), Exotic Animal Entertainment (8), Exotic Animal
   Rescue (9), Limousine Service (10), Adult Entertainment Parlours (11), Tobacco and Vapour Product
   Retailers (12, By-law 2024-474), Rickshaws (13), Second-Hand Goods Shops (14), Salvage Yards (15),
   Exhibitions (16), Flea Markets (17), Temporary Sign Lessors (18), Adult Entertainment Stores (19),
   Body-rub Parlours (20), … **Rooming Houses (26)**, … Pet Shops (29), Private Parking Enforcement
   Agencies (30). **No residential-care, group-home, retirement-home, supportive-housing or
   personal-care-home schedule exists.**
   The by-law's own definition confirms the exclusion is deliberate: a "rooming house" is defined as
   a residential unit **other than a group home, retirement home or converted retirement home**.
   **Consequence for a caregiver:** there is no municipal licence, and therefore no municipal
   licence register, to check a group home against in Ottawa. Oversight of a supportive-living
   placement sits provincially (MCCSS / RHRA) and, for domiciliary hostels, in the City's *contract*
   rather than a licence — pool O144 (Residential Services Homes) is the right door, and pool O146
   already flags that the current per-diem rate is unpublished. **`Snow Plow Contractors — Schedule
   No. 4` is worth a verifier's glance**: the City licenses the trade that Snow Go (O011) matches
   families to, which is a quality signal a caregiver could be told about.
