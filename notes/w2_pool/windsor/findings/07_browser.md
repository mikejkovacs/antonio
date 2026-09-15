# W2 Windsor — modality 07_browser (JS-gated / accordion / interstitial / bot-walled layer)

Candidates found with a real browser tab against the hosts Phase A flagged as unsettled. Method
notes and full hunt record are in `07_browser_hunt.md`.

### Essex County Library — Accessibility Plan & Collections

- **What it is:** The library's AODA accessibility plan and the accessible-format collection it
  actually runs (not just a policy document) — Reachdeck assistive reading software on the
  website, a CELA (Centre for Equitable Library Access) partnership for audio/braille/electronic
  text, large print, DVDs with closed captions, and a fee waiver.
- **Who runs it:** Essex County Library (ECL) — a shared library system for the seven county
  lower-tier municipalities (not Windsor, which has its own library).
- **Which municipality/municipalities:** Amherstburg, Essex, Kingsville, LaSalle, Lakeshore,
  Leamington, Tecumseh (ECL's 14 branches; Windsor is NOT served — Windsor Public Library is
  separate and out of this sweep's target list).
- **Catchment:** the ECL branch network, in the source's own accessibility-plan page.
- **Disability hook (quoted):** "Through our partnership with CELA (Centre for Equitable Library
  Access), the Essex County Library can facilitate or provide access to over 300,000 items in
  accessible formats including audio, braille, and electronic text." And: "Most programs are
  offered at no cost. If a program has a registration fee, the fee will be waived for Personal
  Support Asistants [sic]." And: "Service animals are welcome at all branches and at all
  programmes."
- **Ages:** not age-restricted; general patron service.
- **Cost / value:** free; CELA access via library card; PSA program-fee waiver.
- **How to apply:** no application — ask any branch, or email customerservice@essexcountylibrary.ca
  for programme accommodation requests; Reachdeck runs automatically on the site.
- **URLs:** `https://www.essexcountylibrary.ca/` (parent) — LOADED-OK via real browser (a plain
  `curl`/first hit shows a "Checking your connection" interstitial that a real browser clears in
  ~3s; content then renders). Accessibility sub-page reached via in-site nav
  `?rm=ACCESSIBILITY+0|||1|||1|||true` (BiblioCommons CMS, no clean static URL) — LOADED-OK,
  content quoted above read directly from the rendered page.
- **Contact:** customerservice@essexcountylibrary.ca (page); Administrative Offices
  519-776-5241 (from the Services page, same site).
- **Currency evidence:** the site's own home page carries dated 2026-09 news items (a September
  2026 TAG newsletter, a "Tuesday Night Trivia" post dated the current week) proving the whole
  site — accessibility page included — is actively maintained now, 2026-09-14.
- **Confidence:** high — first-party, read directly, disability hook quoted verbatim, currency
  evidence from the same domain the same day.
- **Modality + provenance:** browser navigation cleared the Cloudflare-style interstitial that
  blocked Phase A's `curl` attempt (recorded there as a 403); in-page nav clicks/URLs reached the
  Using-the-Library sub-pages.
- **Already carried?** `grep -i "Essex County Library" data/local_resources.csv data/programs.csv`
  → no hits.

### Essex County Library — Extension Services (home delivery for shut-ins and nursing homes)

- **What it is:** a free home-delivery and outreach service — large-print books, recorded/audio
  books for people who cannot read standard print, and staff who select and deliver materials to
  people who cannot get to a branch, plus regular visits to nursing/retirement homes.
- **Who runs it:** Essex County Library, same body as above — a distinct programme from the
  Accessibility Plan, listed separately in the site's own "Using the Library → Services" menu.
- **Which municipality/municipalities:** all seven ECL lower-tier towns (branch-by-branch; "if
  you live near one of our branch libraries").
- **Catchment:** "near one of our branch libraries" — branch-grain, not county-wide by name.
- **Disability hook (quoted):** "If you have impaired vision, or another disability that makes
  reading difficult, you may find that books read and recorded on CDs meet your needs." And,
  directly on the home-delivery mechanism: "If you are a shut-in (either short-term or
  long-term), who lives near one of our branch libraries, you can call your nearest Essex County
  branch library & ask us to select books, magazines, videos, or recordings to suit you. ... we
  can bring the materials to you."
- **Ages:** not age-restricted (framed as "seniors and shut-ins," but the eligibility test in the
  text is disability/inability to travel, not an age floor).
- **Cost / value:** "free of charge."
- **How to apply:** call the nearest branch, or the Administrative Offices at 519-776-5241.
- **URLs:** `https://www.essexcountylibrary.ca/` (parent, same interstitial-clearing note as
  above) → in-site nav to "Using the Library → Services" — LOADED-OK, full "Extension Services"
  section read directly (quoted above), not summarized from a snippet.
- **Contact:** 519-776-5241 (Administrative Offices); or the patron's nearest branch (branch
  phone numbers are on the Branches/Hours page, not re-fetched here).
- **Currency evidence:** same live, actively-updated site as above (2026-09 news items on the
  same domain).
- **Confidence:** high — quoted disability-specific eligibility language, first-party, live site.
- **Modality + provenance:** same browser session/interstitial-clear as the Accessibility Plan
  candidate; distinct nav path (`Using the Library → Services`, not `→ Accessibility`).
- **Already carried?** no hits (see grep above).

### CareLink Health Transit — Community Support Centre of Essex County (lead agency confirmation)

- **What it is:** door-to-door accessible medical/social/shopping transportation. This confirms
  and materially extends Phase A's item 6/7 finding — Phase A could only reach CSC's record via
  the healthline (updated 2026-04-08) because `communitysupportcentre.ca` shows a "MAINTENANCE
  MODE" splash to a normal browser visit. **This modality found the site's WordPress REST API
  (`/wp-json/wp/v2/pages`) is NOT gated by the maintenance splash** and returns full, currently
  maintained page content — the CareLink page itself was last modified **2026-09-10, four days
  before this sweep**, i.e. it is being actively edited right now, not abandoned.
- **Who runs it:** Community Support Centre of Essex County (CSC) — stated as "the lead
  transportation provider for CareLink Health Transit," a collaboration described by CSC itself
  as spanning "Windsor/Essex, Chatham/Kent and Sarnia/Lambton" (wider than the Windsor-Essex-only
  framing in Phase A's three-agency table — CSC's own page claims a tri-region collaboration).
- **Which municipality/municipalities:** per Phase A's healthline record, Lakeshore, Tecumseh,
  Essex (CSC's own operating area); CSC's own page does not itself enumerate municipalities.
- **Catchment:** "Windsor/Essex, Chatham/Kent and Sarnia/Lambton" (CSC's own words, broader
  region-level claim — not reconciled against the other two agencies' narrower catchments).
- **Disability hook (quoted):** "Our fully accessible fleet services those who are: 55+ · 17+
  travelling for medical appointments · 17+ living with a disability travelling for social
  activity." This is the first first-party statement of CareLink's actual eligibility bands —
  Phase A had only "adults 17+" from a snow-page cross-reference.
- **Ages:** 17+ (medical or disability-social trips); 55+ (unrestricted trips). All rides
  "subject to availability and must be booked in advance."
- **Cost / value:** fee not published on this page (Phase A already flagged this as unpublished
  on the healthline record too — confirmed still unpublished on the org's own current page).
- **How to apply:** "Fill out our Client Intake Form. Fill out this PDF FORM or submit an online
  form... Bring in the form to the Community Support Centre or wait for someone to contact you...
  If you need assistance, please call us at 519-728-1435."
- **URLs:** `https://communitysupportcentre.ca/` — **JS-only / gated**: renders only "MAINTENANCE
  MODE / We are working hard to bring you a new experience!" in a real browser DOM (confirmed
  rendered, not a stale HTML comment — this is the actual painted page). `https://
  communitysupportcentre.ca/wp-json/wp/v2/pages?slug=carelink-health-transit` — **LOADED-OK**,
  200, returns the full page content quoted above, `modified: 2026-09-10T16:48:04`.
  `https://communitysupportcentre.ca/carelink-fillable-form/` — page also exists in the REST
  index (`modified: 2026-09-10T14:29:37`) but its rendered content was not fetched (fillable PDF
  form, likely a Gravity/WPForms embed — not chased further, self-imposed cap).
- **Contact:** 519-728-1435 (also 4-962 Old Tecumseh Road, Belle River N8L 0Y9 —
  info@communitysupportcentre.ca — from the site's `contact-us` REST content).
- **Currency evidence:** `modified: 2026-09-10` — 4 days before this sweep. This is stronger
  currency evidence than the healthline record Phase A had to rely on.
- **Confidence:** high on existence/eligibility/currency (first-party, dated within days);
  medium on the "three-region collaboration" claim (only one side sourced — the other two
  agencies' own sites, already read by Phase A, describe narrower catchments; a Windsor-Essex
  answer should ship the Windsor-Essex facts and flag the wider claim as CSC's own framing).
- **Modality + provenance:** WordPress `wp-json` REST API read directly with `curl` after the
  real-browser DOM confirmed the site's public face is gated; this is exactly the tooling-rule
  pattern ("a JS-only search box/gate is a REST endpoint you have not found yet" / "text
  extraction reads what a browser DOM cannot show" — here inverted: the REST API shows what the
  gated DOM does NOT).
- **Already carried?** `grep -i "Community Support Centre\|CareLink" data/local_resources.csv
  data/programs.csv` → no hits (one unrelated "community support centre" generic phrase in an
  Ottawa row).

### Community Support Centre of Essex County — Day Services (55+ Adult Day Program)

- **What it is:** a supervised day program for adults who need extra support during the day —
  cognitive changes, mobility challenges, or benefit from structured social contact.
- **Who runs it:** Community Support Centre of Essex County.
- **Which municipality/municipalities:** not enumerated on this page (CSC operates from Belle
  River/Lakeshore and Essex sites per its Congregate Dining page — same likely catchment as
  CareLink's Lakeshore/Tecumseh/Essex area, not confirmed here).
- **Catchment:** not stated on this page; inferred from CSC's other service pages, not verified.
- **Disability hook (quoted):** "Whether someone is living with cognitive changes, mobility
  challenges, or simply benefits from social connection, our program provides meaningful
  activities, companionship, and supervised care..." and "The program is designed for adults who
  may benefit from: Social engagement · Cognitive stimulation · Assistance with daily routines ·
  A safe, supervised daytime environment."
- **Ages:** "55+", no stated upper bound (so it reaches into the 55–65 in-scope band; not
  verified whether it also serves under-55 adults with disabilities — page frames it as a
  seniors program with a disability-relevant design, not disability-gated).
- **Cost / value:** not published on this page.
- **How to apply:** "Fill out our Client Intake Form. Call in advance to book your service. Print
  and fill out the Fillable form here before attending a class."
- **URLs:** `https://communitysupportcentre.ca/wp-json/wp/v2/pages?slug=day-services` —
  LOADED-OK via REST API (same maintenance-mode gate on the plain URL as CareLink above),
  `modified: 2026-09-10T16:39:58`.
- **Contact:** 519-728-1435 (CSC main line, same as above).
- **Currency evidence:** modified 2026-09-10, 4 days before this sweep.
- **Confidence:** medium — the disability hook is present but the programme reads primarily as a
  seniors' social/day program; ages and catchment are thin. Flag for a verifier to confirm this
  clears the disability-relevance bar versus being a generic seniors program with incidental
  accessibility framing.
- **Modality + provenance:** same wp-json harvest as CareLink, same maintenance-mode host.
- **Already carried?** no hits.

### Acquired Brain Injury (ABI) Program — Hôtel-Dieu Grace Healthcare

- **What it is:** a community-based outpatient program for people who have sustained a brain
  injury — physiatry, neuropsychology, occupational therapy, social work, a concussion clinic,
  and support groups.
- **Who runs it:** Hôtel-Dieu Grace Healthcare (HDGH), a Windsor hospital — this is a hospital
  outpatient/community program, not an inpatient-only clinical service, so it is in scope as a
  disability-specific community support (per the W2 addendum's "upper-tier/regional body as a
  direct clinical provider" axis and the general in-scope test).
- **Which municipality/municipalities:** Windsor (site of service); catchment below is
  county-wide.
- **Catchment (quoted):** "for any individual who has sustained a mild to moderate brain injury,
  is 16 years of age or older, resides in Windsor-Essex County, and has experienced problems with
  cognition, behaviours, emotions, and daily living."
- **Disability hook:** the whole program is disability-specific (acquired brain injury); quoted
  catchment line doubles as the hook.
- **Ages:** 16+ (no upper bound stated — in scope for the project's 0–65 band).
  ⚠ Exclusion, read for it per the brief's rule: "Patients whose injury is a result of a
  work-related event or motor vehicle collision (MVC) should seek services via their eligible
  insurance" — i.e., WSIB/auto-insurance claims are routed elsewhere, not excluded from the
  program outright but funded differently.
- **Cost / value:** "ABI services at HDGH are funded by the Ministry of Health and Long-Term
  Care. Services are provided without direct costs upon presentation of a valid OHIP card."
- **How to apply:** "Referrals to the ABI Program must be made by a physician or nurse
  practitioner."
- **URLs:** `https://www.hdgh.org/programsservices` (parent, A-Z directory) — LOADED-OK, full
  program list rendered directly in the DOM (no accordion gate on this particular listing page).
  `https://www.hdgh.org/acquiredbraininjury` — LOADED-OK, full program detail page read directly.
- **Contact:** Casgrain Wing, 3rd floor, 1453 Prince Road, Windsor, ON N9C 3Z4. Phone
  519.257.5111 ext. 75458. Fax 519.257.5299. Hours Mon–Fri 8am–4pm.
- **Currency evidence:** live program page with a working phone extension, referral process and
  fee statement (a page that exists with only an address would not clear this bar; this one has
  hours, a distinct extension, and a specific building/floor).
- **Confidence:** high — six-test bar cleanly met, first-party, quoted eligibility and exclusion.
- **Modality + provenance:** found via the HDGH A-Z "Programs & Services" directory, a plain
  server-rendered listing (no JS gate encountered on this specific page, despite the modality
  brief flagging HDGH as a JS-rendered target — worth noting as a target that turned out NOT to
  need special handling once the correct A-Z URL was found via `/programsservices` → "View All
  Services").
- **Already carried?** `grep -i "acquired brain injury\|hdgh\|hotel-dieu\|hôtel-dieu"
  data/local_resources.csv data/programs.csv` → no Windsor/Essex hits (many unrelated ABI
  agencies in other regions — Hamilton, London, Niagara, Waterloo, Simcoe — none is this one).

### Dual Diagnosis Consultation, Outreach Stabilization Service — Hôtel-Dieu Grace Healthcare

- **What it is:** an outreach stabilization/consultation service specifically for people with a
  pre-existing developmental disability AND a co-occurring psychiatric disorder — this is
  exactly the kind of program the addendum's category axes flag ("Indigenous-specific services...
  now includes..." pattern; here, dual-diagnosis is its own recognised axis in this project's
  existing data set, per the `grep` hits for "Dual Diagnosis" carried elsewhere in Ontario).
- **Who runs it:** Hôtel-Dieu Grace Healthcare, Toldo Neurobehavioural Institute (CPH floors).
- **Which municipality/municipalities:** Windsor (site); catchment not separately enumerated on
  this page (HDGH's other Windsor-Essex programs are county-wide; not independently confirmed for
  this one — flag for a verifier).
- **Catchment:** not explicitly stated as a geographic catchment on this page — only the
  eligibility criteria below.
- **Disability hook (quoted, exact eligibility, found ONLY inside a collapsed accordion the
  page's own `get_page_text`/innerText render did NOT surface — required reading `textContent`
  directly):** "is an outreach stabilization service for those individuals, 16 years of age or
  older, with a pre-existing Developmental Disability indicated by an IQ of 70 or less, and also
  have a Psychiatric Disorder."
- **Ages:** 16+ (in scope).
- **Cost / value:** "funded by the Ministry of Health and Long-Term Care. Services are provided
  at no cost to you upon presentation of a valid OHIP card."
- **How to apply:** "A two to three (2-3) hour assessment will take place to determine if you are
  eligible... completed by a registered nurse... at HDGH or potentially in your home."
  "Due to the specialization of the program, referrals to the Dual Diagnosis Program may only be
  received from physicians or psychiatrists" — a downloadable physician referral form is linked
  (`/uploads/Dual%20Diagnosis%20Consultation,%20Outreach%20Stabilization%20Service/4437%20DDP%20
  C29%20Dual%20Diagnosis%20Referral%20Locked.pdf`, not independently fetched).
- **URLs:** `https://www.hdgh.org/MHOutpatientPrograms` — LOADED-OK; the page's plain-text render
  (`get_page_text`) shows only the program NAME in a list — the eligibility, referral and cost
  paragraphs are DOM nodes that a plain visible-text extraction skips (an accordion/tab
  component whose panel is not the active one), recovered only via `textContent` harvesting of
  every leaf node matching the program name. This is the accordion trap the modality brief
  named directly.
- **Contact:** general HDGH line 519-257-5111 (a program-specific extension exists on the page
  among several other programs' extensions on the same shared listing; not cleanly attributable
  from the harvested nodes — a verifier should re-open the page and confirm which of the several
  "519.257.5111 ext. NNNNN" lines on the page belongs to this program before publishing a direct
  line).
- **Currency evidence:** live page, dated referral-form filename pattern, funded/free statement
  consistent with a currently operating MOH-funded program; no explicit "last updated" date on
  the page itself.
- **Confidence:** high on program existence/eligibility (verbatim, first-party); low on the
  direct-dial contact number (ambiguous extraction) and on catchment (not stated) — both flagged
  above for a verifier.
- **Modality + provenance:** this is the strongest accordion-trap find of the sweep — the exact
  failure mode the modality brief describes ("a program inside a collapsed accordion" as what
  good looks like). Found by loading `MHOutpatientPrograms`, then using `find` (which searches
  the full accessibility tree, not just visible text) to locate "Dual Diagnosis" nodes the
  plain-text extraction had skipped, then reading their `textContent` directly.
- **Already carried?** `grep -i "dual diagnosis"` → many hits, all in OTHER regions (Hamilton,
  Peel, Toronto, York, Durham, Niagara, London/Middlesex, Simcoe) — none for Windsor-Essex/HDGH.
  New.

### Windsor-Essex HART Hub (Homelessness and Addiction Recovery Treatment Hub)

- **What it is:** a low-barrier, integrated primary-care + social-support + mental-health/
  addictions hub, including 24/7 bedded live-in treatment — part of Ontario's province-wide HART
  Hub initiative (the project already carries a Niagara HART Hub as a different-region row, per
  `grep`, confirming this is a real recurring program type, not a one-off).
- **Who runs it:** co-led by Hôtel-Dieu Grace Healthcare, House of Sophrosyne, and Windsor-Essex
  Community Health Centre (weCHC).
- **Which municipality/municipalities:** "across Windsor-Essex" (own words); no per-municipality
  breakdown published.
- **Catchment:** "across Windsor-Essex."
- **Disability hook (quoted):** "provides encompassing supports for people 16 years and older who
  are experiencing homelessness and want help with substance use, mental health, and housing" —
  substance-use disorder and mental illness are the disability hooks; "No prior diagnosis
  required" for self-referral.
- **Ages:** 16+ (in scope).
- **Cost / value:** not stated as a fee; implied no-cost healthcare/social service (not
  explicitly quoted — flag as unconfirmed).
- **How to apply:** "Self-referrals accepted · Community provider referrals welcome... Call the
  HART Hub" or a downloadable referral form.
- **URLs:** `https://www.weharthub.org/` — LOADED-OK, full site rendered directly, no gate
  encountered (a plain server-rendered marketing/service site, despite being reached from behind
  HDGH's own A-Z listing which IS the JS-adjacent target named in this modality's brief).
- **Contact:** 519-257-5111 ext. 77500 / ext. 77502; 1453 Prince Road, Windsor (same building as
  HDGH's Toldo Institute).
- **Currency evidence:** "© 2026 Hôtel-Dieu Grace Healthcare" footer, live referral form links,
  crisis-line cross-reference to MHAUCC consistent with HDGH's own current crisis-centre framing.
- **Confidence:** high — first-party, quoted eligibility, live contact details.
- **Modality + provenance:** found via HDGH's A-Z Programs & Services listing ("HART Hub" entry
  linking out to `weharthub.org`), a separate dedicated domain.
- **Already carried?** `grep -i "hart hub"` → `loc_hart_hub_niagara` (a DIFFERENT region's HART
  Hub) is carried; no Windsor-Essex HART Hub row exists. New.

### City of Windsor — Property Tax Deferral (Low-Income Seniors or Persons with Disabilities)

- **What it is:** confirms and sharpens Phase A's citywindsor.ca summary with the actual
  application FORM content, per the addendum's rule that "the by-law, the council policy and the
  application form are a required leg."
- **Who runs it:** City of Windsor, Assessment Division (municipal, not the County by-law that
  binds the seven towns).
- **Which municipality/municipalities:** Windsor only (single-tier; the seven county towns and
  Pelee are under the separate County by-law 04-2004/2021-05, already documented in Phase A).
- **Catchment:** principal residence in Windsor, registered owner.
- **Disability hook (quoted, from the actual 2025 application form, `TAX PAYMENT DEFERRAL
  APPLICATION Low Income Seniors & Low Income Disabled Persons (Municipal Act, 2001 Section 319
  (c.25))`):** applicant checks "I RECEIVE PAYMENTS UNDER, OR HAVE BEEN QUALIFIED FOR FINANCIAL
  ASSISTANCE UNDER THE ONTARIO DISABILITY SUPPORT PROGRAM ACT (ODSP)" — **confirms Phase A's
  "qualifies on receipt" reading directly from the source document**, not inferred from a web
  page summary.
- **Ages:** no age floor for the disability stream (separate from the 65+/GIS senior stream on
  the same form).
- **Cost / value:** defers the year-over-year tax INCREASE only (worked example on the form:
  2024 final taxes $1,779.61 → 2025 final taxes $1,862.07 → eligible deferral amount $82.46);
  amount remains a debt owing to the City, due on sale.
- **How to apply:** mail to Assessment Division, 350 City Hall Sq. W. Suite 410, Windsor N9A 6S1;
  email propertytax@citywindsor.ca; or in person (drop box, 8:30am–4:30pm). Deadline: last day of
  February of the year following the tax year.
- **URLs:** `https://www.citywindsor.ca/documents/city-hall/taxes-and-assessment/Tax-Documents/
  Tax%20Deferral%20Program%202025%20Application.pdf` — **LOADED-OK via direct `curl` fetch**
  (200, 569,898 bytes; no browser or WAF issue encountered on this file — it was found by
  guessing the year pattern from a known 2024 filename via WebSearch, then confirmed live). A
  guessed `...2026%20Application.pdf` is 404 — not yet published for the 2026 tax year, which is
  expected (the 2026 cycle's application isn't due until Feb 2027).
- **Contact:** 311; (519) 255-CITY (2489); propertytax@citywindsor.ca; Manager, Property
  Valuation & Administration, 519-255-6100 ext. 6170.
- **Currency evidence:** the form is explicitly for the 2025 tax year ("DEFERRAL OF 2025 PROPERTY
  TAX INCREASE"), the most recent cycle published as of this sweep (2026-09-14).
- **Confidence:** high — this refines an already-Phase-A-sourced program with primary-document
  text; note for the verifier/author that this is the SAME program as Phase A's citywindsor.ca
  page, not a new one — ship as a correction/enrichment, not a duplicate row.
- **Modality + provenance:** WebSearch located the filename pattern (a City of Windsor "Documents"
  path is not linked from the visible tax-relief page's rendered nav in an obvious way); `curl`
  fetch of the PDF; `pypdf` text extraction.
- **Already carried?** `grep -i "tax deferral"` → many OTHER regions carried (Hamilton, Toronto,
  York, Barrie, Durham, Pickering, London, Niagara ×3, Ottawa, Waterloo); none for Windsor. This
  is a genuinely new area row (Windsor's own city-run deferral, distinct from the County by-law
  Phase A already wrote up for the seven towns).

### Handi-Transit (specialized/para transit) — confirmation and PDF sourcing, no first-party site

- **What it is:** confirms Phase A's finding (no first-party website) and adds primary-document
  sourcing: the actual Transit Windsor 2024–2027 Accessibility Plan PDF, located and fetched
  after Phase A could not settle the URL.
- **Who runs it:** "a non-profit organization contracted by the City of Windsor. Handi-Transit is
  not owned and/or operated by Transit Windsor. As a provincially regulated entity, Handi-Transit
  is not subject to federal accessibility laws." (verbatim from the PDF, matches Phase A's
  quote — independently re-confirmed here from the primary document itself, not a secondary
  citation.)
- **Which municipality/municipalities:** not stated for Handi-Transit itself. The SAME PDF states
  Transit Windsor's own CONVENTIONAL service area is "the City of Windsor in addition to
  LaSalle, Essex, Kingsville, Amherstburg, and Leamington" — this is Transit Windsor's bus
  network, not confirmed to be Handi-Transit's own catchment (AODA generally requires
  specialized service to shadow conventional service area, but the document does not say this
  explicitly for Handi-Transit). Flagged, not resolved — the LaSalle eligibility contradiction
  Phase A found (healthline: eligibility "Windsor" only, area served "LaSalle and Windsor")
  remains UNRESOLVED by this document.
- **Catchment:** unresolved (see above).
- **Disability hook:** "Specialized transportation for persons with disabilities."
- **Ages:** not stated.
- **Cost / value:** not stated in the PDF beyond the two paragraphs above.
- **How to apply:** per the healthline record (re-confirmed by real browser, 2026-09-14): "Call *
  registration required * medical form to be completed by physician."
- **URLs:** `https://www.citywindsor.ca/documents/residents/transit-windsor/Transit%20Windsor%20
  Accessibility%20Plan%20-%20Final%20V2.pdf` — **LOADED-OK**, curl, 200, 446,499 bytes, 14 pages,
  text-extracted with `pypdf`. `https://www.citywindsor.ca/residents/transit-windsor/special-
  services` — LOADED-OK but thin/placeholder ("Updates on future special events and services
  will be posted here as they become available" — a DOM-level check for "handi-transit" text on
  this page, including hidden/comment nodes via `outerHTML`, found ZERO matches — Handi-Transit
  genuinely has NO page anywhere on citywindsor.ca, not merely an unlinked one).
  `https://www.citywindsor.ca/residents/transit-windsor/accessibility-reporting` — LOADED-OK;
  states "As of January 1, 2026, Transit Windsor is no longer subject to the reporting
  requirements of the Accessible Canada Act" — a currency-relevant change since Phase A's PDF
  (dated as the "2024-2027" plan) was written under the old federal-reporting regime; the CITY's
  own accessibility framework has since superseded it for reporting purposes (does not affect
  Handi-Transit's operational existence).
  `https://www.eriestclairhealthline.ca/displayservice.aspx?id=40609` — LOADED-OK; re-confirmed:
  **no `tel:` href anywhere in the DOM** for the printed phone 519-966-0930 (checked via
  `javascript_tool` querying `a[href^="tel:"]`, returned empty array) — the phone number is
  plain text only, not a clickable link, on this record.
- **Contact:** 519-966-0930; fax 519-966-1249; 3737 Walker Rd, Windsor ON N8Y 2N7 (Walkerville).
- **Currency evidence:** healthline record "last completely updated on July 30, 2025" — over a
  year old relative to this sweep, WEAK for currency per the brief's registry rule; no fresher
  first-party source exists (confirmed absence of a Handi-Transit website, see hunt record).
- **Confidence:** medium — existence and basic facts are solid (multiple independent sources
  agree); catchment/LaSalle eligibility remains genuinely unresolved, and currency rests on a
  13-month-old registry record.
- **Modality + provenance:** WebSearch located the PDF's exact filename (guessable citywindsor.ca
  `/documents/...` path was not discoverable from the visible transit nav); curl fetch + pypdf
  extraction (a WAF-blocks-routes-not-uploads case per the task's own hint, though in practice
  citywindsor.ca's document host did not block a plain curl at all — recorded as unblocked, not
  assumed blocked).
- **Already carried?** `grep -i "handi-transit"` → no hits. Not itself a new row (Phase A already
  scoped it as a Phase-B lead); recorded here as verification support for whoever authors it.

## Verified absences

1. **`carelink.ca` is a PARKED DOMAIN, not the CareLink network's site and not bot-walled.**
   Real-browser navigation to `https://www.carelink.ca/` renders "carelink.ca — This domain is
   coming soon." (title: "carelink.ca - Coming Soon"). This is the parked-domain trap the finder
   brief names explicitly ("A parked domain serves a clean 200... reach org domains from a
   third-party link or the parent, never from a guessed name"). The task brief's framing of
   `carelink.ca` as "bot-walled" does not match what a real browser sees — it is simply unowned
   by any of the three CareLink agencies. The genuine CareLink content lives on each agency's own
   domain (amherstburg-cs.com, communitysupportcentre.ca via its REST API, secc.on.ca), all
   already covered by Phase A or this file. Method: real browser render, `get_page_text` +
   `read_page`, 2026-09-14. `carelinkhealthtransit.ca` — navigation denied/DNS-negative, not
   probed further.

2. **Pelee's 2026 Fees and Charges By-law (2026-10, consolidated, amended by 2026-35) contains NO
   disability-specific or income-tested recreation fee-assistance clause.** The only relief
   mechanism in the by-law is a general Council-discretion waiver ("Council may at its discretion,
   reduce the amount of or waive the requirement for the payment of the fee... where the Council
   is satisfied that it would be unreasonable") — not a program, not disability-keyed, and not
   self-serve. Grain: the FULL six-page consolidated by-law text, extracted in full with `pypdf`
   from the PDF found via the Township's own By-laws page (`pelee.org/municipality/by-laws/`),
   not a keyword search. This confirms and sharpens Phase A's "not published" note for Pelee
   recreation fee assistance — the by-law ITSELF, not just the website, carries no such
   provision. Method: browser DOM harvest of the PDF href, `curl` fetch, full-document `pypdf`
   extraction and grep, 2026-09-14.

3. **Caldwell First Nation's two members-portal pages are genuinely gated, confirmed by a real
   browser (not merely a bot-blocked fetch).** `caldwellfirstnation.ca/medical-transportation.html`
   and `caldwellfirstnation.ca/caldwell-medical-enhancement-program.html` both resolve, in a real
   browser, to the SAME Weebly member "Log In / Register — Reset password — Log in" page (page
   title: "Log In" for both) — no programme content of any kind renders, and there is no visible
   banner or partial content beyond the login form. This upgrades Phase A's curl-based finding
   (which read a "Reset password" stub) to a browser-confirmed absence: the content is not
   JS-rendered-elsewhere, it is authentically access-controlled. Grain: these two specific URLs
   only: the Nation's other 39 public pages (staff directory, department pages) remain public and
   were not re-checked here (Phase A already swept them). Method: real browser navigation +
   `get_page_text`, 2026-09-14.

4. **`https://www.citywindsor.ca/residents/transit-windsor/special-services` carries no mention
   of Handi-Transit anywhere in the DOM, including HTML comments.** Checked with
   `document.documentElement.outerHTML.match(/handi[- ]?transit/gi)` → `null`. This distinguishes
   "genuinely absent from this host" from "present but JS-gated/commented-out," per the
   addendum's rule that text extraction reads HTML comments but a browser DOM cannot — here the
   inverse check (does ANYTHING, including comments, mention it) also came back empty, so this is
   a clean absence, not a rendering trap. Grain: this one page (the site's dedicated
   "Special/Specialized Services" landing page); the wider site was not re-swept (Phase A already
   did a broader sweep and found nothing).

## What I could not settle (this modality)

- **Handi-Transit / LaSalle eligibility contradiction remains unresolved.** The Accessibility
  Plan PDF gives Transit Windsor's conventional-bus catchment (which includes LaSalle) but never
  states Handi-Transit's own catchment explicitly; the healthline record is internally
  contradictory (area served "LaSalle and Windsor" vs eligibility "Residents of Windsor"). No
  further first-party source was found. A phone call to 519-966-0930 would settle it; not made
  (out of scope for this modality).
- **CSC's tri-region CareLink framing ("Windsor/Essex, Chatham/Kent and Sarnia/Lambton") is only
  one-sided-sourced** — it is CSC's own claim about the collaboration's scope, not cross-checked
  against the other two agencies' own sites (Amherstburg Community Services, South Essex
  Community Council), which Phase A already read and which describe narrower catchments. Ship
  the Windsor-Essex facts; flag the wider claim.
- **CSC's Foot Care, Congregate Dining, Visiting & Social, and In-Home Support pages were read
  (see hunt record) but NOT written up as candidates** — they read as generic seniors'
  programming without a disability-specific hook strong enough to clear the six-test bar (per
  the brief's "generic low-income/seniors program = routing knowledge, not a row" exclusion).
  Foot Care is the closest borderline case (diabetic/mobility-issue hook) — flagged for a
  verifier, not shipped.
- **Did not independently verify Windsor's s.357(1)(d.1) "Extreme Poverty or Sickness" relief**
  (Phase A's other citywindsor.ca finding) — self-imposed cap, ran out of time budget on this
  modality before reaching it.
- **Windsor Regional Hospital's A-Z service list was read but not deep-dived** — it reads as
  acute/clinical hospital services (Emergency, Cardiology, Surgery, etc.) rather than
  disability-specific community programs; "Windsor-Essex District Stroke Centre" is a plausible
  disability-relevant lead not chased further (self-imposed cap).
- **Viamonde's zone-de-fréquentation page and Providence's school-list enumeration** — not
  reached this modality; still open per Phase A's own "could not settle" list.
- **Kingsville's Rec for All PDF form and hidden FAQ accordion were read in full** (see hunt
  record) but the resulting program is the SAME Recreation Assistance Program / Kingsville Youth
  Recreation and Culture Fund Phase A already summarized from the live page — not written up
  again as a separate candidate block here to avoid a near-duplicate; the PDF's added facts
  (max $600/child/year, ODSP/OW as an alternative income document, in-person + online submission
  steps) are recorded in the hunt file for whoever authors the Kingsville row.
