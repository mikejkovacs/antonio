# W2 Windsor — Modality 10: category-axis sweep C (sexuality · abuse prevention · justice · hospice · DTC/RDSP · fee-for-service · EarlyON · training · borderland)

## Victim Services of Windsor and Essex County

- **What it is:** A free, 24/7 volunteer-and-staff crisis-response service for victims of crime and tragedy, dispatched with police, including the Victim Quick Response Program (VQRP+) which covers emergency expenses for victims.
- **Who runs it:** Victim Services of Windsor and Essex County — charity (Ontario's Victim/Witness Assistance Program network), tier: community charity delivering a provincial (Ministry of the Attorney General) program locally.
- **Which municipality/municipalities:** Windsor, Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee (all of Windsor-Essex — "the crime must have occurred in Ontario" but the agency's own catchment is Windsor and Essex County).
- **Catchment:** "Victim Services of Windsor and Essex County" — Windsor-Essex, in the org's own name and address (Essex, ON).
- **Disability hook:** VQRP+ funds emergency expenses that can include disability-related aids for a victim (a 3rd-party search snippet named "aids for victims with disabilities" as a funded expense category of the provincial VQRP+ program that this agency delivers) — ⚠ I could NOT re-confirm this exact clause on vswec.ca's own VQRP page itself (a `grep -i disab` of the fetched page returned zero hits); the funded-expense list I DID read verbatim there was "counselling, home safety repairs, emergency accommodation, crime scene cleanup, transportation, and funeral assistance." **Disability hook is UNCONFIRMED first-party — treat as a lead, not a settled fact, until the provincial VQRP+ programme page itself is read.**
- **Ages:** Not stated by age on the pages read; general victim-services eligibility (no age floor/ceiling quoted).
- **Cost / value:** Free; VQRP+ funding amount not quoted on the pages read.
- **How to apply:** Police make on-scene referrals with victim consent; also self-referral by phone.
- **URLs:** `https://vswec.ca/` LOADED-OK · `https://vswec.ca/victim-quick-response-program/` LOADED-OK (curl --compressed + browser UA).
- **Contact:** (519) 723-2711, fax (519) 723-2010, toll-free 1-888-732-6228; PO Box 910 / 1219 Hicks Rd, 10th Concession, Essex, ON N8M 2Y2 — from vswec.ca.
- **Currency evidence:** Live intake page with a working referral phone line, read 2026-09-14; no explicit "last updated" date found.
- **Confidence:** medium — the entity, catchment and core VQRP+ program are solid; the disability-hook clause specifically needs re-verification against the provincial VQRP+ description, not vswec.ca alone.
- **Modality + provenance:** Axis 3 (justice/victim services) sweep; found via WebSearch then own-site fetch of vswec.ca.
- **Already carried?** `grep -i "Victim Services of Windsor" data/local_resources.csv data/programs.csv` → no hit. `grep -i "Victim Services"` hits two OTHER areas' rows (`loc_victim_services_niagara`, `loc_victim_services_waterloo`) — confirms this is the established row-type for this project, not a duplicate.

## Windsor Police Service — Vulnerable Persons Registry

- **What it is:** A voluntary police registry that lets a caregiver pre-register someone who may wander because of a cognitive/developmental condition, dementia, or a mental-health condition, so police have critical information on hand if the person goes missing.
- **Who runs it:** Windsor Police Service — municipal police service.
- **Which municipality/municipalities:** **City of Windsor and Town of Amherstburg only** — the other seven municipalities/Pelee are NOT covered by this registry (each has its own police service or OPP detachment, not swept here).
- **Catchment:** "The Vulnerable Person Registry is only accessible to those residents who reside within the City of Windsor or Town of Amherstburg" (windsorpolice.ca).
- **Disability hook:** "Any person having mental acuity deficiencies wherein the person cannot appreciate their surroundings and recognize inherent dangers" — explicitly covers developmental/cognitive disability, not only dementia/seniors (the elderly clause is a SEPARATE, additional category on the same registry, not the whole of it) — quoted verbatim from windsorpolice.ca.
- **Ages:** Not age-restricted in the quoted eligibility language (covers "any person," with a separate elderly-wandering clause) — in-scope for the 0–65 population.
- **Cost / value:** Free.
- **How to apply:** Online via a registry portal (coplogic.ca) with annual renewal, or by phone.
- **URLs:** `https://www.windsorpolice.ca/services/reporting/vulnerablepersonsregistry` LOADED-OK.
- **Contact:** (519) 255-6700 ext. 4151 (24/7, 200+ languages); wandering incidents reported to 519-258-6111.
- **Currency evidence:** Live, working registration portal and phone line read 2026-09-14; the page itself carries no visible "last updated" date — noted as a gap, not treated as stale (an active police-operated portal is itself currency evidence of a kind, but a dated artifact was not found).
- **Confidence:** high for Windsor + Amherstburg; this is an emergency-services-registry finding (a category axis this checklist already tracks) that ALSO serves the abuse-prevention axis (a real safety tool for a family whose disabled member could wander into danger).
- **Modality + provenance:** Axis 2 (abuse prevention / vulnerable-persons) sweep; found via WebSearch then own-site fetch.
- **Already carried?** `grep -i "Vulnerable Persons Registry"` → hits SEVEN other police services' own rows (York, Brampton Fire, Peel, Toronto, Niagara, Waterloo) — none for Windsor. Confirms the established per-police-service row pattern; this is a new, non-duplicate row for Windsor Police.

## CMHA Windsor-Essex County Branch — Justice Program Services

- **What it is:** A cluster of four justice-involvement programs for people with mental illness in contact with, or at risk of contact with, the criminal justice system: Court Support Services (feeding the "672 Court" mental-health court), Release From Custody, Justice Case Management, and a Homelessness Initiative Program.
- **Who runs it:** Canadian Mental Health Association, Windsor-Essex County Branch — charity, DSO-adjacent but NOT a DSO/CSCN program (a separate CMHA branch delivery, distinct from the already-carried RSA Dual Diagnosis Justice Case Management).
- **Which municipality/municipalities:** All nine (charges "within Windsor Essex County"; Justice Case Management for "individuals residing in Windsor and Essex County").
- **Catchment:** Quoted verbatim above, per sub-program.
- **Disability hook:** Court Support Services — "18 years of age and older, with a mental illness (diagnosis not required)"; Justice Case Management — "over 16 years of age, who have been involved or are at risk of involvement with the criminal justice system," implicitly tied to CMHA's mental-illness mandate. Mental illness is an in-scope disability category for this project.
- **Ages:** Court Support / Release From Custody 18+; Justice Case Management and the Homelessness Initiative Program 16+.
- **Cost / value:** Free; voluntary participation.
- **How to apply:** CMHA Coordinated Access, 519-255-9940 ext. 249, or the referral form on the program page; for Release From Custody, referrals come from an Ontario Detention Centre (e.g. Southwest Detention Centre) or Probation and Parole; anyone (accused, family, lawyers, police, courts) may refer to Court Support.
- **URLs:** `https://windsoressex.cmha.ca/programs/justice-support-services/` LOADED-OK (page itself last updated December 7, 2022 — see currency note below); `https://windsoressex.cmha.ca/wp-content/uploads/2024/03/Final-672-Court-Brochure.pdf` — found in search results (2024-dated PDF), NOT independently fetched/read by me — flagged as unverified, a needed follow-up.
- **Contact:** 519-255-9940 ext. 249 (CMHA Coordinated Access).
- **Currency evidence:** The program page itself is dated "Last updated December 7, 2022" — nearly 4 years old at the time of this sweep (2026-09-14). A more recent artifact exists (a 2024-dated PDF brochure filename) but I did not open it to confirm the program is still running as described. **This is a currency gap, not a confirmed-stale program** — flagging for the verifier rather than asserting either way.
- **Confidence:** medium — program structure and eligibility are clearly quoted from the org's own site, but the currency evidence is weaker than the six-test bar wants (a 2022-dated page, an unopened 2024 PDF).
- **Modality + provenance:** Axis 3 (justice, stigmatised class) — own-site read required by the standing rule; found via WebSearch, verified on windsoressex.cmha.ca directly.
- **Already carried?** `grep -i "CMHA Windsor"` → no hit in `data/`. Not a duplicate of the already-carried `prog_rsa_ddjcm` (Regional Support Associates' Dual Diagnosis Justice Case Management, which explicitly covers "Sarnia and Essex" and is DSO-gated) — CMHA's justice programs are MH-mandate, non-DSO-gated, and organizationally separate.

## Legal Assistance of Windsor (LAW)

- **What it is:** A Legal Aid Ontario-funded community legal clinic providing integrated legal and social-work services to marginalized and low-income people, including individual and systemic advocacy.
- **Who runs it:** Legal Assistance of Windsor — Legal Aid Ontario-funded community legal clinic (the same institutional type as the many other community legal clinic rows already carried across Ontario, e.g. `loc_nlslm` for London).
- **Which municipality/municipalities:** "Windsor-Essex region" (own-site language) — not broken out per municipality on the pages read.
- **Catchment:** "enhance access to justice by providing integrated legal and social work services to marginalized and low-income people" — Windsor-Essex.
- **Disability hook:** ⚠ **NOT explicitly confirmed on the pages I read.** Community legal clinics of this type routinely handle ODSP appeals as part of "income assistance" law, and a WebSearch snippet stated generically that "you can get help with your ODSP appeal through most community legal clinics" — but I did NOT find a sentence on legalassistanceofwindsor.com itself naming ODSP or disability-benefits appeals as a practice area. **This is a lead, not a confirmed disability-hook candidate** — the six-test bar's "in-population service match... stated by the source, not inferred" is NOT yet met.
- **Ages:** Not stated.
- **Cost / value:** Free legal services (standard for an LAO clinic); client may still owe filing/medical-record fees per general LAO guidance (not clinic-specific).
- **How to apply:** Online intake via the website, or call to schedule; walk-in/phone Monday–Friday 9:00 AM–4:00 PM.
- **URLs:** `https://www.legalassistanceofwindsor.com/` LOADED-OK.
- **Contact:** 519-256-7831, fax 519-256-1387, TTY 519-256-5287; 2-443 Ouellette Ave., Windsor, ON N9A 4J2.
- **Currency evidence:** Live intake system, online booking; no explicit dated artifact captured.
- **Confidence:** low-medium — entity, catchment and general mandate are solid; the specific disability/ODSP hook needed to justify shipping this as a disability-relevant row is NOT yet sourced in the organisation's own words. **Flag for a verifier to open the clinic's "areas of law" or "services" page specifically and quote the ODSP/disability-benefits language before shipping.**
- **Modality + provenance:** Axis 3 (justice, stigmatised class) sweep, own-site read.
- **Already carried?** `grep -i "Legal Assistance of Windsor"` → no hit.

## The Hospice of Windsor and Essex County

- **What it is:** A community hospice providing physical, social, emotional and spiritual palliative and end-of-life support "from early illness to bereavement," for both adults and children, plus children's grief/bereavement programming.
- **Who runs it:** The Hospice of Windsor and Essex County Inc. — registered charity (charitable number 108084393 RR0001), founded 1979.
- **Which municipality/municipalities:** Two physical sites — Windsor Campus (6038 Empress St., Windsor) and Erie Shores Campus (197 Talbot St. W., Suite 701, Leamington) — so at minimum Windsor and Leamington are directly served; broader Windsor-Essex catchment implied by the org's name but not enumerated per municipality on the pages read.
- **Catchment:** Org's own name ("...of Windsor and Essex County"); two site addresses above.
- **Disability hook:** "specialized wrap-around services to adults, **children**, and their caregivers" — explicit statement that this is not seniors-only. ⚠ I could NOT pull a more specific quote separating pediatric palliative eligibility (diagnosis/age band) from adult eligibility on the pages read — **the illness-vs-disability scope test (working-age adult or child with a life-limiting condition is in-scope; seniors-only palliative is not) is PARTIALLY met**: the "adults, children" language clears the bar in principle, but I did not verify there is no age floor that would exclude, say, a 40-year-old with a life-limiting condition, nor did I confirm the split of services BY SITE (the addendum's per-site rule) — Windsor Campus vs. Erie Shores Campus may not offer identical programs.
- **Ages:** "adults, children" stated; no numeric age band quoted.
- **Cost / value:** Not stated on the pages read (hospice residential/in-home palliative care in Ontario is typically funded, not fee-for-service, but this was not confirmed first-party here).
- **How to apply:** Not detailed on the pages read (referral route not captured — a gap).
- **URLs:** `https://www.thehospice.ca/` LOADED-OK.
- **Contact:** 519.974.7100 (both campuses share this number); fax 519.974.7111 (Windsor), 519.326.3810 (Erie Shores).
- **Currency evidence:** Site copyright notice spans "2007–2026," i.e. actively maintained through the current year.
- **Confidence:** medium-high on existence/catchment/currency; medium on the precise pediatric-vs-senior eligibility split and the per-site program breakdown, which a verifier should confirm before authoring rows (per addendum rule 7, "when a body has several sites, the service list is PER SITE").
- **Modality + provenance:** Axis 4 (hospice-palliative under 65) sweep; found via WebSearch, verified on thehospice.ca.
- **Already carried?** `grep -i "Hospice of Windsor"` → no hit.

## Family Respite Services Windsor-Essex

- **What it is:** The region's dedicated children's respite agency — in-home and out-of-home short-break/respite care, including Community Respite, Enhanced Respite, weekend/summer camp-style respite programs (Fantastic Fridays, Super Saturdays, Summer Support, Weekend with Friends & Spago Respite Home), and administration of Special Services at Home (SSAH) and Assistance for Children with Severe Disabilities funding locally.
- **Who runs it:** Family Respite Services (FRS) — charity, community organization, since 1981; ~1,200 families served, ~600 Direct Support Providers.
- **Which municipality/municipalities:** Windsor-Essex broadly; community-based respite delivered "in partnership with the City of Windsor, Lakeshore and Leamington" specifically for recreation-based community participation (per the planyourtransition.com summary — this specific partner-municipality list is SECONDARY-sourced, not yet confirmed on familyrespite.org itself).
- **Catchment:** "Windsor/Essex" per the org's own name and address (2565 Ouellette Ave. Suite 150, Windsor).
- **Disability hook:** Serves "children with disabilities" 0–18 — autism spectrum disorder, Down syndrome, medical health challenges, physical disabilities and mental-health disorders named explicitly (per WebSearch synthesis of the org's own description) — ⚠ the precise verbatim disability-eligibility sentence was not directly quoted from a fetched page (WebFetch of the homepage summarized rather than quoted this clause) — a verifier should pull the exact sentence before shipping.
- **Ages:** 0–18 (stated as "0-18 years of age since 1981").
- **Cost / value:** Not itemized on the pages read; SSAH and other funding streams it administers are the usual government-funded programs (already carried provincially), so FRS's OWN direct-support fee structure, if any, needs a verifier follow-up.
- **How to apply:** Electronic referral form at `https://familyrespite.emhware.ca/child-referral/`, or call 519-972-9688; "A Family Coordinator will contact you to talk about coordination of respite supports."
- **URLs:** `https://familyrespite.org/` LOADED-OK (WebFetch). ⚠ `https://familyrespite.org/sitemap.xml` returned a Drupal "Page not found" body at a 200 status — a block-by-body case (the sitemap path is wrong, not evidence the site is down); `https://familyrespite.org/training` 404 (guessed path, wrong — the "Respite Training Portal" mention is UNCONFIRMED beyond the homepage's passing reference).
- **Contact:** 519-972-9688 (French services ext. 136); 2565 Ouellette Ave. Suite 150, Windsor, ON N8X 1L9.
- **Currency evidence:** Live referral portal (emhware.ca booking system) — an active intake system is itself operational evidence; no explicit dated news item captured.
- **Confidence:** high on existence/catchment/contact; the exact disability-eligibility quote and the "Respite Training Portal" (possible axis-8 finding) need a verifier's direct read of familyrespite.org's own sub-pages (I could not locate them past the homepage within this sweep's budget — see hunt record).
- **Modality + provenance:** Axis 6 (fee-for-service agency layer) — found via the `planyourtransition.com/resources/support-services/` local transition-planning collaborative page (itself a strong Phase-B lead, not first-party, but every organization it named was independently confirmed to exist on its own domain), then verified on familyrespite.org directly.
- **Already carried?** `grep -i "Family Respite Services"` → hits ONE unrelated row, `loc_participation_house_durham` (a Durham-region program that mentions "family respite" in its free-text description, not this organisation) — confirmed NOT a duplicate.

## Avenues Support Services (Family Services Windsor-Essex)

- **What it is:** A fiscal-intermediary / fee-for-service support program that provides "personalized human resource and financial support for individuals using Individualized or Passport funding" — staff help adults with developmental disabilities recruit, hire, and manage independent contractors or employees as direct support workers.
- **Who runs it:** Family Services Windsor-Essex (FSWE) — charity, part of its "Programs" list (fswe.ca/programs-2/avenues-support-services/).
- **Which municipality/municipalities:** All nine — "Windsor and Essex county, as well as virtual and telephonic support."
- **Catchment:** Quoted above, verbatim from fswe.ca.
- **Disability hook:** Serves "adults 18+ with a developmental disability" who hold Individualized or Passport funding — explicit.
- **Ages:** 18+.
- **Cost / value:** "The cost of this service varies depending on the services chosen" — fee-for-service, exact fee schedule not published on the page read.
- **How to apply:** "Referrals are accepted from family, friends, advocates, Developmental Services Ontario (DSO) and other professionals." Voluntary program; ~30 days' notice to withdraw.
- **URLs:** `https://fswe.ca/programs-2/avenues-support-services/` LOADED-OK (found via `fswe.ca/sitemap.xml`, a WordPress/AIOSEO sitemap enumerated directly — the guessed path `/programs/support-services/avenues-support-services/` 404'd first; the real path required the sitemap).
- **Contact:** 519-966-5010.
- **Currency evidence:** Page reads as current; no explicit date stamp captured, but the sitemap's `lastmod` metadata (not individually checked per-URL) and the live phone/referral structure support currency.
- **Confidence:** high — clean six-test match: independently named org, live URL, explicit catchment, explicit disability+funding-type eligibility, phone contact, and a functioning voluntary-program structure.
- **Modality + provenance:** Axis 6 (fee-for-service / fiscal-intermediary layer) — found via a broken third-party link (`supportyourway.ca`, which turned out to be a non-functional/misconfigured landing page — see hunt record) that led to the real fswe.ca sitemap.
- **Already carried?** `grep -i "Avenues Support\|Family Services Windsor-Essex\|FSWE"` → no hit in `data/`.

## Adult Protective Service Worker Program — Family Services Windsor-Essex

- **What it is:** A DSO-gated case-worker program: an Adult Protective Service Worker (APSW) helps an adult with a developmental disability who lives independently (or is working toward it) navigate housing, money, and community supports.
- **Who runs it:** Family Services Windsor-Essex (FSWE) — the LOCAL delivery agent for this already-carried generic program type (`prog_apsw`, with existing per-area rows `prog_catulpa_apsw` for Simcoe and `prog_fcc_niagara_apsw` for Niagara — this project's established pattern is ONE row per area's delivery agent).
- **Which municipality/municipalities:** All nine — "Individuals residing in Windsor-Essex."
- **Catchment:** Quoted above, verbatim from fswe.ca.
- **Disability hook:** "help adults with developmental disabilities to be independent and active in the community"; referral required through DSO (South West Region / CSCN, already carried as `loc_cscn`).
- **Ages:** Adult (18+ implied by the DSO-eligibility gate; not separately age-stated on the page).
- **Cost / value:** Free (standard for this MCCSS-funded program type).
- **How to apply:** Obtain a DSO referral via dsontario.ca, then contact FSWE directly to enroll.
- **URLs:** `https://fswe.ca/programs-2/apsw-protective-service/` LOADED-OK.
- **Contact:** 519-966-5010 or 1-888-933-1831; 1770 Langlois Avenue, Windsor, ON N8X 4M5.
- **Currency evidence:** A 2025-dated image/stamp on the page (per WebFetch summary) — a weak but present currency signal; a verifier should re-check for a stronger dated artifact.
- **Confidence:** high — this is exactly the row-type this project already carries for other areas' APSW delivery agents, and FSWE's own page states the eligibility, referral route and contact plainly.
- **Modality + provenance:** Found incidentally during the axis-6 sweep of fswe.ca's sitemap (not one of my nine assigned category axes, but it is squarely in the general Layer-1 program rubric and directly parallels two already-carried rows) — flagged here rather than discarded, per "proactivity is the product."
- **Already carried?** `grep -i "Adult Protective Service Worker\|APSW"` → hits the GENERIC provincial row `prog_apsw` plus two OTHER areas' delivery-agent rows (`prog_catulpa_apsw` Simcoe, `prog_fcc_niagara_apsw` Niagara) — confirms this is a new, non-duplicate delivery-agent row for Windsor-Essex.
