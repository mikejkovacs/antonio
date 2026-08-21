# Axis 6 (Justice involvement) — City of Ottawa — Findings

STIGMATISED CLASS axis. Sweep run 2026-08-21. Own-site provider-enumeration leg completed per the framing brief (index/search null results are expected here, not evidence of absence). See companion `09_axes_b_axis6_justice_hunt.md` for the full search/tool-call log.

Population match check applied throughout: Ontario, catchment includes Ottawa, ages 0–65, disability relevance STATED by the source (not inferred).

---

## Candidates

### Connect Protect (MedicAlert vulnerable-persons registry — Ottawa Police Service)
- **What it is:** A partnership between Ottawa Police Service and MedicAlert Foundation Canada that lets a vulnerable person register their medical/disability profile in a database so police and paramedics can pull it up during an emergency encounter — the closest Ottawa equivalent to other services' "vulnerable persons registry."
- **Who runs it:** Ottawa Police Service (municipal), delivered via MedicAlert Foundation Canada (national non-profit).
- **Which municipality/municipalities:** City of Ottawa (Ottawa Police Service jurisdiction).
- **Catchment:** Ottawa Police Service's own page frames it as a community safety program for OPS's jurisdiction; national MedicAlert database, but OPS administrators/officers are the ones who query it in Ottawa.
- **Disability hook:** "MedicAlert Connect Protect service aims to enhance the safety of the most vulnerable individuals in our community." The program is stated to serve "individuals living with Alzheimer's disease, autism, and other vulnerable populations" — the Autism Registry the service replaced was explicitly "open to any vulnerable-sector person living with autism, Fetal alcohol spectrum disorder, dementia, traumatic brain injury, brain disease, mental illness, multiple sclerosis, diabetes, epilepsy, and other conditions" (per the wider MedicAlert Connect Protect national description echoed in search results).
- **Ages:** Not age-restricted on the page (registers "anyone who may be vulnerable").
- **Cost / value:** Subscription-based, NOT free: "$129.99 per year plus a registration fee" (MedicAlert subscription).
- **How to apply:** Register through MedicAlert directly at medicalert.ca/subscription-plans.
- **URLs:**
  - Parent (old path, now dead): `https://www.ottawapolice.ca/en/community-safety-and-crime-prevention/connect-protect.aspx` — 404 (site relaunched on a new structure; jina-proxy read confirmed the "we've launched our new website" 404 message).
  - Current page: `https://www.ottawapolice.ca/en/community-safety-and-crime-prevention/community-safety-and-well-being/connect-protect/` — LOADED-OK (WebFetch retrieved full program text).
  - Registration child (MedicAlert): `https://medicalert.ca/subscription-plans` — not independently loaded this pass; cited from the OPS page's own text, not visited directly. **Flag: this child URL is unverified — treat as a lead until loaded.**
- **Contact:** Ottawa Police Service, P.O. Box 9634 Station T, Ottawa, ON K1G 6H5; phone 613-236-1222 (non-emergency); TTY 613-232-1123. From `ottawapolice.ca/.../connect-protect/`.
- **Currency evidence:** No explicit date on the page itself, but the page sits on OPS's newly-relaunched site structure (the entire nav was rebuilt, meaning this page reflects current site content, not an orphaned legacy page).
- **Confidence:** medium — strong disability hook and live parent page, but the registration child URL (medicalert.ca) was not independently verified this pass, and no explicit currency date was found.
- **Modality + provenance:** WebSearch → found new URL after old bookmarked-style URL 404'd → WebFetch on the live page.
- **Already carried?** `grep -i "connect protect\|medicalert" data/local_resources.csv data/programs.csv` → not found. New candidate. (Toronto's structurally-similar `prog_tps_vulnerable_person_registry` already exists in `data/programs.csv` — confirms this program archetype is already modelled for another city, so this fits the same shape.)

---

### Integrated Forensic Program (The Royal / Royal Ottawa Health Care Group) — including FITT-DD
- **What it is:** A specialized mental-health treatment and court-support program for people who are in conflict with the criminal justice system because of serious mental illness — including a distinct developmental-disability stream (FITT-DD).
- **Who runs it:** The Royal (Royal Ottawa Health Care Group), a provincial psychiatric hospital corporation — provincial-delivered-locally.
- **Which municipality/municipalities:** Ottawa (Forensic Treatment Unit, 1145 Carling Ave) and Brockville (Secure Treatment Unit / FITT), serving the Champlain and South East LHIN regions; youth stream serves "Youth Courts across the Champlain region."
- **Catchment:** "Services are available across the Champlain and South East regions, with inpatient/secure units in Ottawa and Brockville."
- **Disability hook:** "Specialized mental health treatment for individuals with serious mental illness who have come into contact with the criminal justice system or are at risk of doing so." Serves people "found Not Criminally Responsible or Unfit to Stand Trial." The FITT-DD stream requires participants to "have a developmental disability" with eligibility "confirmed by Developmental Services Ontario."
- **Ages:** Not explicitly stated on this page; adult forensic program (youth stream handled separately via Youth Services Bureau, see below).
- **Cost / value:** Not stated — hospital-delivered, presumed OHIP-covered; not confirmed.
- **How to apply:** "Accepts referrals from Crown attorneys, the courts and the Ontario Review Board." Secure Treatment Unit referrals are "initiated by the Ministry of the Solicitor General" only — i.e., not a self-referral program; a family cannot apply directly, only through the justice system.
- **URLs:**
  - `https://www.theroyal.ca/programs-clinics-services-directory/integrated-forensic-program/` — LOADED-OK (WebFetch retrieved full text).
- **Contact:** Forensic Treatment Unit, Ottawa: 613-722-6521; Forensic Treatment Unit, Brockville: 613-345-1461; Secure Treatment Unit, Brockville: 613-341-2870.
- **Currency evidence:** Page is part of The Royal's live "programs-clinics-services-directory" — not independently dated, but a functioning hospital program directory entry with working contact numbers.
- **Confidence:** high — explicit developmental-disability eligibility quote (FITT-DD), live parent URL, verifiable contact, clear (if restrictive) access route.
- **Modality + provenance:** WebSearch for "Royal Ottawa Integrated Forensic Program" → confirmed via champlainhealthline.ca listing first, then WebFetch on theroyal.ca directly.
- **Already carried?** `grep -i "royal ottawa\|integrated forensic" data/local_resources.csv data/programs.csv` → not found. New candidate.

---

### Youth Mental Health Court Worker Program (Youth Services Bureau of Ottawa)
- **What it is:** A dedicated court-worker role that helps youth in conflict with the law who also have a mental health disorder, developmental need, or chronic behavioural problem get diverted toward community mental-health services instead of deeper justice-system involvement.
- **Who runs it:** Youth Services Bureau of Ottawa (YSB / "Youth Services Jeunesse") — a community charity, delivered in partnership with the Crown Attorney's office, courts, and police as part of the Ottawa Youth Mental Health Court (YMHC).
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** Ottawa-area youth justice system (YMHC operates through the Ottawa Crown Attorney's office).
- **Disability hook:** Serves "youth (12 to 17) who are in conflict with the law, who also have serious mental health problems" — the wider YMHC program (per HSJCC's Ottawa YMHC guide) explicitly includes youth with "a mental health disorder (including substance use disorders), developmental needs (including Acquired Brain Injury), or chronic behavioural problems." The court worker's role explicitly addresses "mental health difficulties that may be masked by criminal behavior."
- **Ages:** 12 to 17 (older if the charge occurred before the youth's 18th birthday).
- **Cost / value:** Free (community/charity + justice-system program; no fee mentioned).
- **How to apply:** Defense/duty counsel submits a referral form to the Crown's office; the YMHC Crown reviews and determines eligibility. The court worker can also be contacted directly for initial consultation.
- **URLs:**
  - `https://www.ysb.ca/services/youth-justice-services/youth-mental-health-court-worker/` — LOADED-OK (WebFetch retrieved full program text, contact name, and referral-form date).
  - `https://www.ysb.ca/contact-us/` — LOADED-OK (WebFetch retrieved YSB's main address/phone).
- **Contact:** Michelle Pasztor, Youth Mental Health Court Worker: 613-808-0524 or 613-738-7776 x264, mpasztor@ysb.ca. YSB main: 2675 Queensview Dr, Ottawa ON K2B 8K2; 613-729-1000; info@ysb.ca; 24/7 crisis line 613-260-2360.
- **Currency evidence:** "Referral form dated February 2025; pamphlet dated January 2024" — both recent and dated.
- **Confidence:** high — explicit disability/mental-health eligibility quote, live parent+child URLs, named current staff contact, dated referral materials.
- **Modality + provenance:** WebSearch → found ysb.ca page directly (also independently corroborated by an HSJCC PDF guide and by John Howard Society Ottawa's own page, which references the same Ottawa Mental Health Court).
- **Already carried?** `grep -i "youth services bureau\|youth mental health court" data/local_resources.csv data/programs.csv` → not found. New candidate.

---

### Red Maple Supportive Residence / Justice Transition Home (John Howard Society of Ottawa)
- **What it is:** A specialized transitional-housing program for people with developmental disabilities and complex needs (dual diagnosis, concurrent disorders, behavioural challenges) who are being released from provincial institutions or correctional facilities and have no other place to go — interim, not permanent, housing with 24/7 supports.
- **Who runs it:** John Howard Society of Ottawa — charity.
- **Which municipality/municipalities:** Ottawa (exact site address not published in the excerpt captured).
- **Catchment:** Not explicitly stated in the page excerpt beyond "individuals... transitioning from provincial institutions and correctional facilities back into the community" — presumed Ottawa-area given JHS Ottawa's mandate, but not confirmed word-for-word.
- **Disability hook:** "Supports individuals with developmental disabilities and complex needs (including dual diagnosis, concurrent disorders, and behavioural challenges) who are transitioning from provincial institutions and correctional facilities back into the community."
- **Ages:** Not stated (adult program, presumed 18+ given "correctional facilities" framing).
- **Cost / value:** Not stated.
- **How to apply:** Not detailed on the page; contact the named coordinators below.
- **URLs:**
  - `https://johnhoward.on.ca/ottawa/services/residences/` — LOADED-OK (WebFetch retrieved program description and contacts).
- **Contact:** Shayan Shafique, Residential Coordinator, 613-421-7770 ext. 600; Tina Matchett-Bianco, Director of Reintegrative Housing, 613-789-7418.
- **Currency evidence:** Named current staff with direct extensions on JHS Ottawa's live residences page; no explicit date.
- **Confidence:** medium — explicit developmental-disability quote and live page, but catchment/application process/ages/cost are thin (not published on this page) and no dated evidence beyond current staff names.
- **Modality + provenance:** WebSearch for "John Howard Society Ottawa mental health court diversion developmental disability" → WebFetch on johnhoward.on.ca/ottawa/services/residences/.
- **Already carried?** `grep -i "john howard\|red maple\|justice transition" data/local_resources.csv data/programs.csv` → not found. New candidate.

---

### Court & Detention reintegration services (John Howard Society of Ottawa) — Ottawa Mental Health Court support
- **What it is:** John Howard Society of Ottawa's Custody Outreach Support Worker provides reintegration support to the remand population at the Ottawa-Carleton Detention Centre, and is also available at the Ottawa Mental Health Court for ongoing client support during court proceedings. (Distinct from the Bail Verification/Supervision and Direct Accountability diversion programs run by the same unit, which are general — not disability-specific — and are therefore OUT of scope on their own.)
- **Who runs it:** John Howard Society of Ottawa — charity, working alongside the Ontario Court of Justice's Mental Health Court.
- **Which municipality/municipalities:** Ottawa (Ottawa-Carleton Detention Centre; Ottawa courthouse).
- **Catchment:** "Male remand population at Ottawa-Carleton Detention Centre"; support "also available at the Ottawa Mental Health Court for ongoing support for clients currently involved in court proceedings."
- **Disability hook:** The program's placement at the "Ottawa Mental Health Court" is the disability hook — mental health court dockets are specifically for accused persons whose offence is linked to mental illness. The page itself does not restate the eligibility criteria of the Mental Health Court (that a mental illness underlies the charge); this is inferred from the court's name and function, not independently quoted from JHS's own page. **This weakens the hook below the "quoted" bar for a program in its own right** — flagged medium/low accordingly.
- **Ages:** Adult (male remand population).
- **Cost / value:** Free.
- **How to apply:** Reintegration Worker Lucie Carriere, 613-789-7418 ext. 233.
- **URLs:**
  - `https://johnhoward.on.ca/ottawa/services/services-court-detention/` — LOADED-OK (WebFetch retrieved full text).
- **Contact:** Lucie Carriere, Reintegration Worker, 613-789-7418 ext. 233.
- **Currency evidence:** Named current staff with direct extension; no explicit date.
- **Confidence:** low — the disability hook is structural (mental health court placement) rather than a quoted eligibility statement on JHS's own page; also explicitly limited to "male" remand population, narrowing who it actually serves.
- **Modality + provenance:** Same WebSearch/WebFetch pass as Red Maple above.
- **Already carried?** Same grep as above → not found. New candidate (carry with the low-confidence caveat, or fold into the Ottawa Mental Health Court entry as a delivery partner rather than a standalone row — orchestrator's call).

---

### Court Outreach / Justice Brokerage (Service Coordination Support — DSO Eastern Region)
- **What it is:** A named service under Service Coordination Support (SCS), the DSO-affiliated developmental-services coordination body for Eastern Ontario, that "provides support to divert individuals from the justice system toward mental health court and services in the community" for people with a developmental disability.
- **Who runs it:** Service Coordination Support (SCS) — the delivery agency for Developmental Services Ontario Eastern Region (DSOER); provincial-delivered-locally (MCCSS-funded, SCS-administered).
- **Which municipality/municipalities:** Ottawa is explicitly named as part of DSOER's catchment; SCS's office address is in Ottawa (1400 St. Laurent Blvd, Suite 507).
- **Catchment:** "The Eastern Region includes Ottawa; the United Counties of Stormont, Dundas and Glengarry; the United Counties of Prescott and Russell; and Renfrew County." (This is DSOER's general catchment statement; the Court Outreach service definition itself does not restate geography, but it sits under the same DSOER service-definitions document.)
- **Disability hook:** DSOER eligibility (which gates access to all its listed services, including Court Outreach): "You live in the Eastern Region, have a developmental disability, and are 18 years old" (applications may begin at 16). The Court Outreach service definition itself: "Court outreach provides support to divert individuals from the justice system toward mental health court and services in the community."
- **Ages:** 18+ to receive DSO-gated services (applications from 16); Court Outreach is a service unlocked only after DSO eligibility.
- **Cost / value:** Free.
- **How to apply:** Apply through DSOER (the general developmental-services intake), online at `scsonline.ca/en/intake/application-dsoer/`; requires a registered psychologist's assessment, proof of age, and proof of Ontario residency.
- **URLs:**
  - `https://scsonline.ca/services/dsoer/` — LOADED-OK (WebFetch retrieved DSOER eligibility/catchment/contact).
  - `https://scsonline.ca/intake/application-dsoer/service-definitions-dso/` — LOADED-OK (WebFetch retrieved the one-line "Court outreach" service definition).
  - `https://scsonline.ca/about-us/` — LOADED-OK (WebFetch retrieved SCS's mailing address/phone/email).
- **Contact:** SCS main: 507-1400 boul. St. Laurent Blvd, Ottawa ON K1K 4H4; 613-748-1788; admin@scsonline.ca. DSOER-specific intake: admin@dsoer.ca, 1-855-376-3737 (TTY via Bell Relay), fax 1-855-858-3737.
- **Currency evidence:** SCS's about-us page references a live "Strategic Plan 2023-2028."
- **Confidence:** medium — explicit developmental-disability gate and live pages, but the Court Outreach service definition itself is a single terse sentence with no independently-stated eligibility, process detail, or dedicated contact — thin depth even though the entity and disability hook are solidly verified.
- **Modality + provenance:** WebSearch for "scsonline.ca court outreach justice developmental disability Ottawa" → WebFetch on the three scsonline.ca pages directly.
- **Already carried?** `grep -i "service coordination support\|dso eastern\|dsoer" data/local_resources.csv data/programs.csv` → not found. New candidate. Note: DSO itself is already modelled province-wide as `prog_dso` in `data/programs.csv` — this SCS/DSOER row would be the Eastern-Region local delivery agency (comparable to how DSOHNR is modelled for Hamilton), with Court Outreach as one of its named services.

---

### Ottawa Police Service Mental Health Unit (MHU) / Mobile Crisis Response Teams (MCRT)
- **What it is:** A specialized OPS unit that triages mental-health/crisis calls and deploys Mobile Crisis Response Teams — a Crisis Intervention Team officer paired with a mental-health clinician from The Ottawa Hospital's Mobile Crisis Team — to provide on-scene assessment, de-escalation, and referral instead of (or alongside) a standard police response.
- **Who runs it:** Ottawa Police Service (municipal), in partnership with The Ottawa Hospital's Mobile Crisis Team.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** "Available across the city during weekday shifts."
- **Disability hook:** Responds when "a crisis may involve safety risks, and both police and clinical care are needed" for people "experiencing mental health or substance use crises." **This is the axis's weakest hook among the candidates found: the page frames this as a mental-health-crisis response service, not explicitly as a "disability" program, and it is not justice-diversion or victim/accused-specific in the way the other candidates are** — it is closer to a crisis-response service than a court/justice-involvement service. Flagged accordingly; borderline in-scope for this axis (a mental-health crisis response by police is disability-adjacent but does not itself involve court, charges, or victimization).
- **Ages:** Not stated.
- **Cost / value:** Free (police/hospital service).
- **How to apply:** Deployed through 9-1-1, non-emergency dispatch (613-236-1222), or on request by an OPS member — not a self-referral, appointment-based service.
- **URLs:**
  - `https://www.ottawapolice.ca/en/who-we-are/mental-health-change-initiative.aspx` (old path) — 404.
  - `https://www.ottawapolice.ca/en/community-safety-and-crime-prevention/community-safety-and-well-being/mental-health/` — LOADED-OK (WebFetch retrieved full text).
- **Contact:** mentalhealth@ottawapolice.ca; 613-236-1222 (non-emergency dispatch).
- **Currency evidence:** Live page on OPS's relaunched site; no explicit date.
- **Confidence:** low — borderline fit for the "justice involvement" axis specifically (it's crisis response, not court/charge/victim-related), and the disability hook is implicit (mental health crisis) rather than a stated disability-eligibility quote. Included for completeness/orchestrator judgment rather than as a firm find.
- **Modality + provenance:** WebSearch → old bookmarked URL 404'd → WebSearch again found current URL → WebFetch.
- **Already carried?** `grep -i "mental health unit\|mobile crisis response" data/local_resources.csv data/programs.csv` → not found.

---

## Considered and excluded (no disability hook stated — do not carry)

- **Ottawa Victim Services (OVS) / Victim Crisis and Referral Service (VCARS):** Own site (`ovs-svo.com/support-programs-for-victims-of-crime-and-tragedy/`, LOADED-OK) lists VCARS, VQRP+, VSCP, and the OVS-VSU Partnership Project. No dedicated disability stream; the only disability language found is a generic non-discrimination clause ("services... freely available no matter your race, ethnicity, religion or belief, sex, gender, sexual orientation, disability..."), which is an accessibility/non-discrimination statement, not a disability-specific program or eligibility hook. Does not meet the in-population-service-match bar (hook must be STATED, not inferred from a general non-discrimination line). Same for OPS's **Victim Support Unit / V/WAP** (`ottawapolice.ca/en/reports-and-services/support/victim-support/`, LOADED-OK) — mentions serving "victims with special needs" once, but this phrase is not defined or expanded into a disability-specific eligibility criterion.
- **Elizabeth Fry Society of Ottawa:** Own site (`efryottawa.com/programs-and-services/`, LOADED-OK) lists Court Support, Pre/Post-Charge Diversion, and In-Reach at OCDC — squarely justice-involvement programming for women/gender-diverse people — but no explicit mention of disability, developmental disability, mental illness, or cognitive impairment as an eligibility criterion anywhere on the programs page. Excluded per the "stated, not inferred" rule, despite the org's own materials elsewhere referencing "mental health challenges" as a contributing factor to criminalization generally (not a program eligibility criterion).
- **Adult Pre-Charge Diversion Unit (Ottawa Police Service):** Own site (`ottawapolice.ca/en/sections-and-units/community-policing/adult-pre-charge-diversion-unit/`, LOADED-OK) — general diversion for minor offences, age 18+, no disability criterion stated.
- **Ottawa Community Youth Diversion Program (BGC Ottawa / Boys and Girls Club of Ottawa):** General EJM/EJS youth diversion per the Youth Criminal Justice Act; no disability-specific stream found in search results. Not independently verified on BGC Ottawa's own site this pass — a lead, not a confirmed absence.
- **ARCH Disability Law Centre:** Own site (`archdisabilitylaw.ca/services/`, LOADED-OK) confirms Ontario-wide reach (not Ottawa-specific) but explicitly does NOT offer criminal-defense or accused-with-disability legal services — its scope is legal advice, law reform, public legal education, and test-case litigation on disability rights generally. Out of scope for this axis (no criminal-justice service).
- **Clinique Juridique Francophone d'Ottawa:** Offers general legal aid including income-maintenance (ODSP) support, but no criminal-justice-with-disability-hook service found. Out of scope for this axis (belongs to a benefits/income axis, not justice).
- **LaRessource (Ressource de services spécialisés en langue française):** A francophone professional-facing capacity-building/toolkit organization ("épaulons les professionnels et les agences" — supports professionals and agencies, not individuals directly) — publishes a justice-sector toolkit for professionals working with francophone clients with intellectual disabilities, but is not itself a direct service to caregivers/individuals. Excluded as out of scope (not a direct-service program).
- **Ottawa-Carleton Association for Persons with Developmental Disabilities (OCAPDD):** Confirmed large developmental-services agency (dual-diagnosis focus, ~third of clients with physical disabilities/high medical needs) but no justice-specific program page or service found in this pass. Not independently checked against OCAPDD's own site directly — a lead, not a confirmed absence (see Verified Absences below for the grain that WAS checked).

---

## Verified absences

**Grain: "Blue Envelope"-style police communication-card program for autistic/DD drivers, specifically branded or operated by Ottawa Police Service.**
- Method: WebSearch ("Ottawa Police Service Blue Envelope program autism disability Ontario") — returned only U.S. jurisdictions (Ontario, California; Naperville; Kettering; Indiana BMV). No Canadian or Ottawa-specific hit.
- Own-site leg: OPS's "Community Safety and Well-Being" page (own-site read via r.jina.ai proxy, LOADED-OK) lists its full vulnerable-persons-support program set — Connect Protect (MedicAlert) and Operation Access — with no separate envelope/card program named.
- Conclusion: Ottawa does not appear to run a distinct "Blue Envelope" card program; Connect Protect (MedicAlert registry) is the functional equivalent OPS has chosen instead. This is "no program keyed to this specific modality," not "no help available" — the registry above serves the same underlying need.

**Grain: OCAPDD's own site directly searched for a justice/court/dual-diagnosis-with-justice-involvement program page.**
- Method: WebSearch only this pass (`"Ottawa-Carleton Association for Persons with Developmental Disabilities OCAPDD justice dual diagnosis"`) — returned org overview, dual-diagnosis and high-medical-needs framing, residential/day-program counts, but no dedicated justice page turned up in the search results.
- Own-site leg: NOT completed — ocapdd.on.ca was not directly navigated/fetched this pass. **This is a gap, not a confirmed absence** — flag for a follow-up pass to visit ocapdd.on.ca's own site/sitemap directly before concluding OCAPDD has no justice-specific program.
- Conclusion: Unresolved lead, not a verified absence.

**Grain: BGC Ottawa's own site for a disability-specific stream within the Ottawa Community Youth Diversion Program.**
- Method: WebSearch only. bgcottawa.org was not independently navigated this pass.
- Conclusion: Unresolved lead, not a verified absence.

**Grain: Francophone-specific ("agent de liaison personnes vulnérables police Ottawa autisme") direct search for a distinct French-language police vulnerable-persons liaison role in Ottawa.**
- Method: WebSearch in French — returned only generic/non-Ottawa results (Sûreté du Québec, French autism-police guides, OPP career page). No distinct francophone-specific OPS liaison program found; Connect Protect (English page) does not appear to have a materially different French-language program, only presumed bilingual service delivery (OPS is a bilingual-city police service; not independently confirmed the French page of Connect Protect exists/was checked).
- Conclusion: No evidence of a SEPARATE francophone-specific justice-liaison program beyond OPS's general bilingual service delivery — consistent with "no program keyed to this specific modality," not "no help available in French."
