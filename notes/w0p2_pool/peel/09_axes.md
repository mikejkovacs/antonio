# PEEL — FINDER 09 — ZERO-COVERAGE AXIS SWEEP — CANDIDATES

Run date 2026-08-19. Written early, re-saved constantly.
Scope: the five zero-coverage axes named in `08_critic.md` §4, plus §3.1 (the two unswept healthlines).
Everything below was grepped against `peel_pool.csv` (246 candidates) before being reported.

---

# AXIS 1 — EMERGENCY-SERVICES DISABILITY REGISTRATION

**Headline: Peel does not have "a" vulnerable-persons registry. It has FIVE separate registries run
by FOUR different responder organisations, plus TWO wandering-technology programs — and no two have
the same catchment, the same eligibility, the same renewal rule, or the same responder.** The critic
found two of the five. The pool contains zero of the other three and zero of the two technology
programs. A Mississauga family and a Brampton family should each register with **two** bodies (police
AND their city's fire service); a Caledon family has **no police registry at all** and a different
technology option.

**The find that unlocked the axis:** `centralwesthealthline.ca` and `mississaugahaltonhealthline.ca`
each carry a taxonomy node literally called **"Wandering"** (`listServices.aspx?id=11460`). Six
records on the Central West instance, five on the Mississauga Halton instance. That single node name
is the whole axis, pre-enumerated by someone else, on the two indexes nobody swept.

---

### A1.1 Vulnerable Person Registry — Mississauga Fire and Emergency Services ★ NEW, evidence-complete
- **What it is:** a City-run, fire-service registry. Registered residents "can receive special
  assistance from Mississauga Fire and Emergency Services (MFES) firefighters during an emergency."
- **Who runs it:** City of Mississauga, Fire and Emergency Services. Data held in the **Joint Fire
  Communication Centre** and "available to responding MFES firefighters".
- **Catchment, in the source's words:** City of Mississauga residents (the City's own service page;
  the alternate phone is given as "905-615-4311 outside City limits", i.e. for Mississauga business).
- **Disability hook, quoted:** *"You can register if you have: Mobility limitations, Visual and
  hearing impairment, Oxygen use or other requirements"*. Coverage note: this is a
  **functional-assistance** gate, not a diagnosis gate — it is the *narrowest* of Peel's five on
  cognitive disability (autism and dementia are not named, unlike Brampton's form and the PRP
  registry), which is itself a fact a caregiver needs.
- **Ages:** none stated — "**no age restrictions**" per the launch coverage; the City page states no
  age limit. Children IN.
- **Cost:** no fee published. Described in coverage as "a confidential, no-cost, voluntary registry."
- **How to apply:** online form on the City page; or "obtain a form from the City by dialling 311
  (905-615-4311 outside City limits)".
- **⚠ The operational fact that matters most:** *"The information will be stored in the system for
  one year"* and *"must be removed from the system after one year starting from the submission
  date."* **Silent one-year expiry — the City does not say it will remind you.** Same shape as
  Caledon's "Renewals are your responsibility", and the opposite of the PRP registry, which emails a
  reminder ~2 months ahead. Three registries, three renewal regimes.
- **URLs:**
  - `https://www.mississauga.ca/services-and-programs/health-and-safety/fire-and-emergency-services/register-as-a-vulnerable-person/` — **LOADED-OK** (WebFetch)
  - `https://www.centralwesthealthline.ca/displayService.aspx?id=177454` — corroborating MFES record (surfaced in search; not separately loaded)
  - `https://www.insauga.com/mississauga-fire-and-emergency-services-launches-vulnerable-persons-registry/` — independent launch coverage
- **Contact:** 311 · 905-615-4311 from outside the City · **firesafety@mississauga.ca**
- **Currency:** live City service page carrying the current City IA; independent press coverage of
  the launch; the retention rule is stated as current operating policy.
- **Confidence: HIGH.** **New? YES** — pool grep for "vulnerable person" = 0 hits; the critic found
  only the police and Caledon-fire registries.

### A1.2 Vulnerable Persons Registry — Brampton Fire and Emergency Services ★ NEW, evidence-complete
- **What it is:** a City-run fire-service registry ("Vulnerable Persons Registry List") offering
  "specialized assistance to residents who have disabilities, during an emergency."
- **Who runs it:** City of Brampton, Brampton Fire and Emergency Services, **Communications
  Division**.
- **Catchment:** City of Brampton residents (the form is addressed to Brampton residents; the
  in-city contact is "311 (within Brampton city limits)").
- **Disability hook — the form's own condition list, quoted:** *"Autism: Non-Verbal" · "Autism:
  Verbal" · "Dementia: Alzheimer disease" · "Dementia: Frontal temporal lobe" · "Dementia:
  Vascular" · "Hearing Impaired" · "Heart Problems" · "Mobility Limitations" · "Oxygen in use" ·
  "Require wheelchair" · "Visual impairment" · "Other"*.
  **This is the most disability-explicit of the five — it names autism twice, split by verbal
  status, which is precisely the operational distinction a first responder needs.**
- **Ages:** no age gate. The form collects an age range per occupant — *"Under 12, 12-17, 18-24,
  25-34, 35-44, 45-64, 65+"* — so children are explicitly in scope.
- **Cost:** none published.
- **How to apply — three routes, quoted:** *"Complete online form below"* · mail to **"Brampton Fire
  and Emergency Services, Communications Division, 425 Chrysler Drive, Brampton, Ontario L6S 6G3"* ·
  fax **905.456.5710**.
- **⚠ Operational fact:** *"Your form will be retained for a period of one (1) year from the date
  received"*, and residents must *"notify the service if the 'Vulnerable Person Resident' no longer
  resides at the address"*. **Again a silent one-year expiry.**
- **URLs:** `https://www.brampton.ca/EN/residents/Fire-Emergency-Services/Pages/special-care-form.aspx`
  — **LOADED-OK** (WebFetch). Note the URL slug is `special-care-form` — **the page is titled
  "Vulnerable Persons Registry Form" but lives at a "special care" URL**, which is one reason a
  site-search sweep for "vulnerable" on brampton.ca can miss it.
- **Contact:** 905.874.2700 · 311 within Brampton · 905.874.2000 from outside.
- **Currency:** live City page with a working online form and a current civic address.
- **Confidence: HIGH.** **New? YES.**

### A1.3 Project Lifesaver Caledon — Caledon Meals on Wheels ★ NEW, evidence-complete — the critic's open question, answered
The critic wrote: *"Caledon Meals on Wheels lists a 'Lifesaver' program — establish what it is."*
**It is a radio-transmitter wander-location program run jointly with police, and it is the single
most concrete elopement answer in Peel.**
- **What it is, quoted from the record:** *"This project helps families to protect members who may
  wander, individuals living with Alzheimer's disease, Autism, Down Syndrome, acquired brain injury
  or other kinds of cognitive impairment. These individuals can be equipped with a one-ounce
  wrist-transmitter which sends a radio signal that can be tracked up to a 2 kilometer radius"*;
  *"The system operates 24-7, 365 days a year"*; *"When notified by caregivers that an individual is
  missing, specially trained police officers use mobile tracking equipment to find them"*.
- **Who runs it:** **Caledon Meals on Wheels** (10 McEwan Dr W, Unit 1, Bolton), with **police**
  doing the tracking. A named coordinator post exists: **Roxanne Dinova, Project Lifesaver
  Coordinator, roxanne.dinova@cmow.org**.
- **Catchment, quoted:** eligibility field — *"Participants must live in Caledon."* Description field
  — *"Participants must live in Caledon or Dufferin. Participants who move from this area will have
  to withdraw from the program"*. Area Served: **Caledon**.
  ⚠ **The record contradicts itself on Dufferin** (eligibility says Caledon only; the description
  says Caledon or Dufferin). Immaterial for a Peel row — Caledon is in either reading — but do not
  write "Caledon and Dufferin" as though it were settled.
- **Disability hook, quoted:** *"The program is for people with a history of wandering."* plus
  *"The program applies to people with a history of wandering or who have been deemed by a physician
  as someone that may wander due to cognitive disability or impairment"*. **A physician's opinion is
  an accepted route in — you do not need a wandering history.** Explicitly names autism, Down
  syndrome and **acquired brain injury** (ABI is unambiguously in scope for us).
- **Ages:** none stated. The record's own caution — *"radio-locating technology used in this project
  is not intended as a substitute for responsible childcare or caregiver practices"* — implies
  children are served.
- **COST — and this is the row-critical fact:** *"There is an initial charge of $400 to lease the
  transmitter; however, a subsidy may be available for low income participants"* and *"There is a
  $10 monthly fee for transmitter batteries"*. Fees field: *"For Service- subsidies available"*.
  **This is the only PAID entry on the axis; every registry is free. A caregiver told "register with
  Project Lifesaver" without the $400 + $10/month would be misled.** The subsidy is un-quantified —
  see PHONE below.
- **How to apply:** *"Call office"* — 905-857-7651 ext 122.
- **URLs:** `https://www.centralwesthealthline.ca/displayService.aspx?id=191821` — **LOADED-OK**
  (curl 200, full record parsed). Own site `www.cmow.org/project-lifesaver/` — **NOT loaded**
  (see BROWSER-NEEDED / next-step list).
- **Contact:** 905-857-7651 ext 122 · info@cmow.org · roxanne.dinova@cmow.org · fax 905-951-3706.
- **Currency:** *"This information was last completely updated on September 3, 2025"*; named
  serving coordinator and Executive Director (Christine Sevigny).
- **Confidence: HIGH** on the record; **MEDIUM** on the own-site tail (the $400 figure should be
  re-read first-party before it goes in a row — it is a 2025-stamped directory number).
- **New? YES.** Pool grep: Caledon Meals on Wheels appears only via `CWL0724` (the meal program);
  "Lifesaver" appears nowhere as a worked candidate.

### A1.4 Tracking Devices (MedicAlert Safely Home) — Alzheimer Society Peel ★ NEW, evidence-complete as a route
- **What it is, quoted:** *"Nation-wide service created through a partnership between MedicAlert and
  the Alzheimer Society of Canada"*; *"tracking device (or locating device) helps identify a person
  with dementia who is lost and assist them to safely return home"*.
- **⚠ The line that puts it in scope for us, quoted verbatim:** *"might also be appropriate for
  **people with autism and developmental disabilities**"*. That sentence is in the record itself —
  this is not our inference.
- **Who runs it / local delivery agent:** **Alzheimer Society Peel** — the local agent for a
  national program. Only the local agent counts as a row, per the standing rule, and the record
  names one: *"professionals can refer patient by sending referral to **First Link at Alzheimer
  Society Peel**"*.
- **Catchment:** Area Served — **Peel Region** (all three municipalities; the only axis-1 entry with
  region-wide reach).
- **Eligibility, quoted:** *"People that may be affected by dementia and wander or a risk of being
  lost"*.
- **Cost, quoted:** *"Besides the initial purchase cost, there might be monthly fees to keep the
  device active and operational"* — **paid, amount unpublished.**
- **How to apply:** *"Call for information * professionals can refer patient by sending referral to
  First Link at Alzheimer Society Peel"*.
- **URLs:** `https://www.mississaugahaltonhealthline.ca/displayService.aspx?id=188027` —
  **LOADED-OK**. `alzheimer.ca/en/help-support/im-caring-person-livi...` (truncated in the record) —
  not loaded.
- **Contact as published:** 416-488-8772 · 1-800-616-8816 · 1-855-705-4636 (INFO) · info@alzheimer.ca.
  ⚠ **These are the provincial/national numbers, not Alzheimer Society Peel's own line** — the
  record names the Peel agent but publishes head-office contact. Flag for the row-builder; this is
  exactly the §3.6 findability defect.
- **Currency:** *"last completely updated on **May 19, 2026**"* — the freshest record found on this
  run.
- **Confidence: MEDIUM-HIGH.** In scope on the record's own autism/DD sentence; needs the Peel
  chapter's own contact before shipping.
- **New? YES.**

### A1.5 CORRECTION-GRADE ADDITION to the critic's §2.1 (Peel Regional Police VPR): the eligibility is BROADER than the peelpolice.ca page states, and ABI is named
The critic quoted peelpolice.ca: *"Autistic, on the Autism Spectrum, living with
Dementia/Alzheimer's Disease or other related disorders"* or wandering. **The healthline record for
the same registry states a materially wider gate**, quoted:
> *"Those eligible to participate are people who because of a **medical (e.g. Alzheimer's diseases,
> Autism Spectrum Disorder, brain injury, etc.), mental health or physical condition** may pose a
> danger to themselves and/or others"*
**Three populations the critic's quote excludes are named here: brain injury, mental-health
conditions, and physical conditions.** A row built only on the peelpolice.ca wording would tell an
ABI family or a serious-mental-illness family they are not eligible. Both readings are first-party
(the healthline record's source is the police service).
- Also new from the record: the registry's own submission requirements are enumerated (*"Two recent
  photos (.jpg format)… Diagnosis… Life sustaining medications… GPS device information… Triggers or
  subjects to avoid discussing… Redirection strategies and communication techniques"*) — **this is a
  substantial preparation burden a caregiver should know about before starting**, and the
  privacy assurance *"Information provided will only be used by police personnel for the purposes of
  this program"*.
- Renewal, confirming the critic: *"For vulnerable person 17 years and younger information to be
  renewed yearly · For vulnerable persons 18 years and older information to be renewed every two
  years"*.
- **Two healthline records exist for the same registry**, and they are NOT identical in framing:
  - `https://www.centralwesthealthline.ca/displayService.aspx?id=216115` — LOADED-OK — "Peel
    Regional Police - Vulnerable Persons Registry - Brampton - Hurontario St", **updated October 3,
    2025**, Area Served **Brampton**.
  - `https://www.mississaugahaltonhealthline.ca/displayService.aspx?id=188025` — LOADED-OK — "Peel
    Regional Police - **Community Safety & Well-Being Services** - Vulnerable Persons Registry",
    **updated November 17, 2025**.
  The second gives the internal owner unit — **Community Safety & Well-Being Services** — which the
  police page does not.
- **Disposition: CORRECTION to the critic's §2.1 row text, not a new row.**

### A1.6 Project Lantern — Peel Regional Police × Alzheimer Society of Peel ★ NEW as a candidate (the critic saw the name only as currency evidence)
- **What it is, quoted:** *"A joint initiative between Peel Regional Police and the Alzheimer's
  Society of Peel that helps safeguard and reduce incidents of missing vulnerable persons living
  with Alzheimer's disease or dementia within the Region of Peel. The 'First Link Referral' to the
  Alzheimer's Society of Peel will connect families living with Alzheimer's disease or dementia to
  numerous outside resources, support from trained professional counsellors, day programs and
  education for families"*.
- **Full name as indexed:** "Peel Regional Police - **Project Lantern - First Link Referral
  Program**" — i.e. **the police can refer a family straight into the Alzheimer Society's First Link
  stream.** That is a police-to-community warm handoff, which is a genuinely unusual route and
  exactly the kind of thing a family cannot ask for by name.
- **Catchment:** Area Served **Brampton** on this record; the description says *"within the Region of
  Peel"*. ⚠ Record-level catchment (Brampton) and prose catchment (Peel) disagree — do not overstate.
- **Eligibility, quoted:** *"People living with Alzheimer's disease or Dementia"*.
  **⚠ SCOPE: dementia-only on its own words. For our 0–65 population this is IN only for
  early-onset dementia and for the dementia that accompanies Down syndrome — real, but narrow.**
  Record it; do not oversell it as an autism route (unlike the VPR, which is).
- **Ages:** not stated.
- **Cost, quoted:** *"None"*. Free.
- **How to apply, quoted:** *"Contact Peel Regional Police to connect with the Alzheimer's First Link
  Program"*.
- **URLs:** `https://www.centralwesthealthline.ca/displayService.aspx?id=225413` — **LOADED-OK**.
- **Contact:** 905-453-2121 · 905-453-3311 · VPR@peelpolice.ca ·
  **Cst Brad Grozier, Community Liaison Officer, 905-453-3311 ext 2260 · 3677@peelpolice.ca** ·
  7750 Hurontario St, Brampton L6V 3W6.
- **Currency:** *"last completely updated on October 3, 2025"*; named serving officer.
- **Confidence: HIGH** on facts; **narrow** on population.
- **New? YES** as a candidate. (The critic named "Project Lantern" once, inside §2.1's currency
  evidence, with no eligibility, no cost, no route and no contact.)

### A1.7 OPP Caledon Detachment — the critic's unconfirmed OPP-side answer, now stated in writing
- The critic recorded *"no OPP registry found — recorded as a search-negative, not a verified
  absence"* and listed it as BROWSER-NEEDED.
- **What I did:** drove the healthlines' own **Police Services** node on **both** instances — the
  index that lists every police service record for the area — and read the OPP Caledon record.
  - `https://www.centralwesthealthline.ca/listServices.aspx?id=10466` — **LOADED-OK** — 13 records.
    **Ontario Provincial Police - Caledon Detachment** is present (id **60245**) and carries **no
    registry program record**, while the same node carries TWO separate Peel Regional Police
    registry records (VPR id 216115, Project Lantern id 225413) as distinct entries.
  - `https://www.mississaugahaltonhealthline.ca/listServices.aspx?id=10466` — **LOADED-OK** — 21
    records; carries **Halton Regional Police Service - Vulnerable Person Registry** (id 163229) and
    **Peel Regional Police … Vulnerable Persons Registry** (id 188025) as named registry records.
    **No OPP registry record on either instance.**
  - `https://www.centralwesthealthline.ca/displayService.aspx?id=60245` — **LOADED-OK** — OPP
    Caledon Detachment, 905-584-2241, toll-free non-emergency 1-888-310-1122, TTY 1-888-310-1133.
    No registry program.
  - The **Wandering** node (`id=11460`) on the Central West instance — the node an OPP registry would
    be filed under — returns 6 records and **none is an OPP program**; the Caledon entries are the
    **Town's fire registry** and **Project Lifesaver** (which uses police tracking but is run by
    Caledon Meals on Wheels).
- **Verdict: this is now an OFF-HOST, MULTI-VOCABULARY absence, not a fetch-only one** — two
  independent indexes, three relevant taxonomy nodes ("Police Services", "Wandering", "Medical
  Information Alerts"), each of which DOES carry the analogous programs for PRP, Halton Regional
  Police and Caledon Fire. It meets the §3.6b protocol (concept queried in ≥2 vocabularies, ≥1
  off-host index). **Recorded as a VERIFIED ABSENCE with the method named: OPP Caledon publishes no
  vulnerable-persons registry; a Caledon family's registry is the Town fire service's, and their
  tracking option is Project Lifesaver.** One phone line (905-584-2241) would make it first-party.
- **Why this matters for the row:** Caledon is the only Peel municipality whose residents get **no
  police registry**, and it is also the only one with a **paid** tracking program. The
  rural-access asymmetry the orchestrator measured at §13c (306 serving bodies, 47 located in
  Caledon) shows up here as a concrete safety gap.

### A1.8 The Rubicon registration portal — loaded, and what it actually asks for
- `https://www.services.tryrubicon.com/peel-regional-police/registries/registry/vulnerable-persons`
  — see the hunt file for the load result and the exact reading. Recorded there rather than here
  because it is a portal, not a program.

---

*(axes 2–5 and the remainder of task 6 follow below as they are worked)*

---

# AXIS 2 — JUSTICE-SYSTEM INVOLVEMENT

**Verdict: SWEPT, and Peel's answer is emphatically statable — the critic's "currently unstatable"
is now false.** Peel has a **named therapeutic court**, a **staffed court office inside the
courthouse**, a **regional HSJCC with published co-chairs and a 26-organisation membership**, and a
**DSO-gated dual-diagnosis justice case-management route**. None of this is in the pool.

### A2.1 ★ Peel Alternative Resolution Court (ARC) — A Grenville and William Davis Courthouse, Brampton — THE headline find
- **What it is, quoted from the Human Services and Justice Coordinating Committee's own resource
  library:** *"The Peel Alternative Resolution Court is a collaborative approach in a 'therapeutic
  judicial' environment at the A Grenville and William Davis Court. ARC supports individuals who are
  living with **mental illness, developmental and intellectual delay, dual diagnosis, concurrent
  disorders, acquired** [brain injury — the abstract truncates here]"*.
- **Why this is the axis's centre of gravity:** it names our exact population — **developmental and
  intellectual delay** and **dual diagnosis** — in a COURT's own eligibility description. This is the
  single fact that turns "a DD adult in a Peel courthouse" from unanswerable into answerable.
- **Where:** A Grenville and William Davis Courthouse, **7765 Hurontario St, Brampton** (address
  confirmed first-party from CMHA's own contact block, A2.2).
- **Catchment:** Peel Region (the Brampton courthouse is Peel's Ontario Court of Justice seat; see
  also `centralwesthealthline.ca/displayService.aspx?id=60053` — "Ontario. Ministry of the Attorney
  General - Central West Region - **Peel Region - A Grenville and William Davis Courthouse**").
- **Cost:** court process, no fee.
- **Route:** not published on this source. In practice the door is Crown/court referral plus CMHA's
  in-courthouse team (A2.2) — but **do not assert the referral mechanism from this source; it does
  not state one.**
- **URLs:** `https://hsjcc.on.ca/resource-library/therapeutic-courts/` — **LOADED-OK** (curl 200,
  339KB, full text parsed; the ARC entry is an indexed item titled *"Alternative Resolution Court –
  How Do We Spell SUCCESS? – 2019-11-05"*).
- **⚠ CURRENCY IS THE WEAK LEG AND I AM LABELLING IT HONESTLY.** The HSJCC source item is dated
  **2019-11-05 / posted 2019-11-10**. What corroborates current operation is *indirect but strong*:
  CMHA Peel Dufferin's live page (updated site, © 2026) publishes a **staffed court office in that
  same courthouse with weekday hours**, describes **Mental Health Diversion at "the Brampton and
  Orangeville Courthouse"** as a current service, and the **Peel Regional HSJCC's serving co-chair is
  CMHA Peel Dufferin's Manager of Mental Health and Justice Services** (A2.3). **Disposition:
  NEEDS-VERIFICATION on the ARC name specifically** — the court's current name/status wants one
  first-party check (MAG or a call to the CMHA court office, 416-735-2965). The *service* behind it
  is verified; the *court program's current branding* is not.
- **Confidence: MEDIUM-HIGH on existence and population, MEDIUM on 2026 currency. New? YES.**

### A2.2 ★ Mental Health and Justice Services (MHJS) — CMHA Peel Dufferin — evidence-complete, and it has a physical office INSIDE the courthouse
- **What it is, quoted first-party:** *"CMHA Peel Dufferin's Mental Health and Justice Services
  (MHJS) offers a range of mental health supports to individuals experiencing mental health
  concerns, who are in conflict with the law and live in the Peel or Dufferin Region."*
- **Eligibility, quoted first-party:** *"**Anyone 18 years of age or over** who is experiencing
  mental health concerns, **charged with a criminal offense** and **reside in the Peel or Dufferin
  Region**."* (The healthline record states *"Ages 16 years and up"* — **the two sources disagree on
  the age floor, 16 vs 18. Do not state one without the other; this is a PHONE item.**)
- **Catchment, in its own words:** *"live in the Peel or Dufferin Region"* / Area Served *"Dufferin
  County and Peel Region"*.
- **The five streams, quoted:**
  1. **Court Support Services** — *"General assistance with navigating the mental health and justice
     system. The MHJS team support the Brampton and Orangeville courthouse to **coordinate forensic
     assessment orders**. Our court office phone number is: 416-735-2965"*
  2. **Mental Health Diversion** — *"When determined in court, the Brampton and Orangeville
     Courthouse can refer individuals to CMHA to address their mental health concerns, as an
     alternative resolution… **A Crown Attorney referral is required**"* (there is a published
     *Court Support Referral Form*).
  3. **Release from Custody** — *"reintegration support into their home communities once released
     from custody in court, **Maplehurst Correctional Complex, Ontario Correctional Institute or
     Vanier Centre for Women**"* (published *Release From Custody Referral Form*).
  4. **Post Court Transitional Support** — *"Intensive community support and access to a housing
     specialist… **in partnership with Services and Housing in the Province (SHIP)**"*.
  5. **Family Support** — *"Assistance and help with navigating the mental health and justice system
     is available for **loved ones** who are clients of MHJS programs."* **← this is a
     caregiver-facing service, which is directly our user.**
- **★ THE OPERATIONAL FACT THE ROW MUST CARRY, quoted verbatim:**
  > *"Court Office: **A Grenville and William Davis Courthouse, 7765 Hurontario Street, Brampton,
  > Room 321, Monday-Friday 8:30am – 4:30pm.** Phone: 416-735-2965"*
  **A staffed, room-numbered, weekday-hours mental-health office inside the Peel courthouse.** That
  is an answer a caregiver can act on in the worst hour of their life. Nothing in the 246-candidate
  pool comes close to it on this axis.
- **Ages:** 18+ first-party (16+ per healthline — unresolved, see above). **Youth are covered by a
  different body — see A2.4.**
- **Cost, quoted from the healthline record:** *"None"*. Free.
- **URLs:**
  - `https://cmhapeeldufferin.ca/programs/mental-health-and-justice/` — **LOADED-OK** (curl 200,
    91KB, full text parsed) — **this is the LIVE URL.**
  - `https://cmhapeeldufferin.ca/programs-services/mental-health-and-justice-services/` — **404**
    (confirmed twice, via `r.jina.ai` and direct) — **and this dead URL is what the healthline
    record `centralwesthealthline.ca/displayService.aspx?id=152666` publishes as the program's
    website.** See the correction file.
  - `https://www.centralwesthealthline.ca/displayService.aspx?id=152666` — **LOADED-OK**, record
    **updated April 16, 2026**.
- **Contact as published:** court office **416-735-2965** · main office **905-451-2123** /
  1-877-451-2123 · **courtsupport@cmhapeel.ca** · 7700 Hurontario St, Unit 314, Brampton L6Y 4M3.
- **Currency:** healthline record updated **April 16, 2026**; the org's own page carries a **© 2026**
  footer and current crisis-line numbers.
- **⚠ SCOPE, stated honestly:** the eligibility prose is *"experiencing mental health concerns"* —
  **that is NOT the "substantial functional impairment" bar our standing rule sets for serious mental
  illness.** What puts MHJS in scope anyway is (a) it **coordinates forensic assessment orders** —
  fitness/NCR work, which is by definition the severe end; (b) it is the community arm of the ARC,
  whose own description names developmental and intellectual delay; and (c) it **runs the FASD
  clinic** at A2.5, which is unambiguously a developmental disability. **Recommend SHIP with the
  hook written as the forensic/diversion function plus FASD, not as generic mental-health support.**
- **Confidence: HIGH. New? YES** — P134 in the pool is the CMHA **branch** as an organisation; the
  justice stream, the courthouse office, the five program streams and the FASD clinic are all absent.

### A2.3 ★ Peel Regional HSJCC — the coordinating body, with a published roster ★ NEW
- **What it is:** the **Peel Regional Human Services and Justice Coordinating Committee**, one of the
  HSJCC Network's 14 Regional Committees. The Network's own framing: committees exist to coordinate
  services for people in conflict with the law, with *"Priority consideration… for people with a
  **serious mental illness, developmental disability, acquired brain injury**, drug and alcohol
  addiction, and/or **fetal alcohol syndrome**"*. **Every one of those is our population, named by
  the body itself.**
- **Catchment:** Peel Region; the page also lists a **Dufferin Local HSJCC** under the same Peel
  regional grouping.
- **Co-chairs, published with e-mail addresses:**
  - **Lisa Mahibir**, *Manager, Mental Health and Justice Services*, **CMHA Peel Dufferin** —
    Mahabirl@cmhapeel.ca
  - **Shereen Rampersad**, *Equity, Diversity and Inclusion Manager*, **SHIP** —
    Shereen.Rampersad@shipshey.ca
  - **Conlin Delbaere-Sawchuk**, **Métis Nation of Ontario** — ConlinD@metisnation.org
  ⚠ Note the site publishes the surname two ways ("Mahibir" in the heading, "Mahabirl@" in the
  e-mail; "Delbaere-Sawchuk" vs "Delbaiere-Sawchuk"). Quote carefully.
- **★ The roster is an ENUMERATION OF PEEL'S JUSTICE-ADJACENT SERVICE LAYER — 26 organisations, and
  it is exactly the kind of collected list §1.11 says this sweep keeps dropping.** Verbatim:
  *Associated Youth Services of Peel · Brampton Youth Court · Canadian Mental Health Association Peel
  Dufferin · Crown Attorney Office · Dufferin Area Family Health Team · JDCS Law · John Howard
  Society of Peel-Halton-Dufferin · Keyser Mason Ball LLP · Legal Aid Ontario · Metis Nation of
  Ontario · Ministry of the Attorney General – Courts · Ministry of the Solicitor General –
  Probation & Parole · Mississauga Community Legal Services · Ontario Provincial Police · **Our
  Place Peel** · Peel Children's Aid Society · **Peel Crisis Capacity Network** · Peel Region Police ·
  **Punjabi Community Health Services** · **Revive** · Services and Housing in the Province (SHIP) ·
  **Springboard** · The Salvation Army · Victim Services of Peel · YMCA GTA · Zonta Club of
  Brampton – Caledon*
  **Cross-check against the pool: "Peel Crisis Capacity Network", "Our Place Peel", "Springboard",
  "JDCS Law" and "Zonta" have ZERO pool records. `Peel Crisis Capacity Network` is the highest-value
  unworked name on that list — a named crisis-capacity body for Peel, and the pool's crisis cell is
  thin (snipeel's Crisis Response node holds only 6 records).**
- **Cost / route:** it is a coordinating committee, **not a service a family applies to**. Correct
  disposition is **administrator / routing knowledge**, not a program row — but it is the right body
  to name when a caregiver asks "who is responsible for making this work in Peel".
- **URLs:** `https://hsjcc.on.ca/peel-regional-hsjcc/committee-members/` — **LOADED-OK** (WebFetch).
- **Currency:** named serving co-chairs with working institutional e-mail domains; the Network page
  states the current structure (39 Local, 14 Regional, 1 Provincial).
- **Confidence: HIGH. New? YES** — pool grep for "HSJCC": 0 hits.

### A2.4 EveryMind — Court Clinic (youth) — the 12–18 answer ★ NEW
- **What it is, quoted:** *"Court Clinic service provides **court-ordered assessments for youth
  charged under Section 34 of the Youth Criminal Justice Act (2003)** whose offence(s) were
  committed while between the ages of 12 and 18 years. The Court Clinic assessment process may
  include interviews with the youth and the parents or legal guardian, psychological testing, and
  the integration of information from other relevant service providers. A report is prepared and
  submitted to the Judge for consideration. This report summarizes the assessment and offers
  recommendations for sentencing, treatment, and community reintegration"*.
- **Who runs it:** **EveryMind Mental Health Services** (Peel's lead child & youth mental-health
  agency), 85A Aventura Court, Mississauga L5T 2Y6, via **WhereToStart.ca**.
- **Catchment:** Area Served **Peel Region**.
- **Eligibility, quoted:** *"A child sent by the judge looking into the case decides if the child
  comes to the program. **Children age 12-18 years**"*. Application: *"Court-ordered assessments for
  youth between the age of 12-18"*.
- **Cost, quoted:** *"None"*.
- **Route:** **court order only — a family cannot self-refer.** That limitation is itself the useful
  fact.
- **URLs:** `https://www.centralwesthealthline.ca/displayService.aspx?id=174137` — **LOADED-OK**,
  updated **October 1, 2025**. Referral line **905-451-4655** · info@everymind.ca · `wheretostart.ca`.
- **⚠ SCOPE, honestly:** the record states **NO disability eligibility gate** — the gate is a judge's
  order. It is in-scope as the **youth-justice assessment route in Peel** (and YCJA s.34 assessments
  are the mechanism by which a developmental or psychological condition gets before the court), but
  **the record does not say that, so do not write it as though it did.**
- **Disposition: NEEDS-VERIFICATION / routing knowledge. Confidence: MEDIUM. New? YES.**

### A2.5 ★ Fetal Alcohol Spectrum Disorder (FASD) Diagnostic Clinic — CMHA Peel Dufferin ★ NEW — and it fills the gap the critic named
The critic flagged (§2 leads) that *"the FASD axis currently has 3 records and no local family
organisation"*. **There is a diagnostic clinic, and it is hiding inside the justice stream.**
- **Quoted, first-party:** *"**Fetal Alcohol Spectrum Disorder (FASD) Diagnostic Clinic** — A FASD
  Nurse coordinator assists individuals in completing assessments needed to determine a diagnosis of
  FASD. This includes education for individuals, their loved ones/caregivers and other service
  providers working alongside the person with FASD."*
- **Who runs it:** CMHA Peel Dufferin, under Mental Health and Justice Services. **Staffed post: a
  FASD Nurse Coordinator.**
- **Catchment:** Peel and Dufferin (the MHJS catchment).
- **Disability hook:** FASD — a developmental disability; unambiguously in scope. **Caregivers are
  explicitly served** (*"education for individuals, their loved ones/caregivers"*).
- **Cost:** free (MHJS is free).
- **Route:** via MHJS — 416-735-2965 (court office) or 905-451-2123.
- **⚠ The finding beneath the finding:** **a FASD diagnostic clinic is filed under "justice", not
  under "developmental services".** A family looking for an FASD assessment would never look at a
  justice page, and a diagnosis-seeking route that is only discoverable through a criminal-justice
  program is a first-order findability defect — §3.6's pattern, in its sharpest form yet.
- **URLs:** `https://cmhapeeldufferin.ca/programs/mental-health-and-justice/` — **LOADED-OK**;
  corroborated on `centralwesthealthline.ca/displayService.aspx?id=152666` (**updated April 16,
  2026**), which carries the same clinic text.
- **Confidence: HIGH on existence and operator; MEDIUM on access route** (does the clinic take
  non-justice-involved referrals? — **PHONE**). **New? YES.**

### A2.6 Dual Diagnosis Justice Case Managers (DDJCM) — the DSO protocol the critic asked for
- **What it is, quoted:** *"people with a dual diagnosis – that is, **a developmental disability and
  mental health and/or behavioural issues** – receive the right community supports"*; and the access
  rule, quoted: *"**All our services are provided based on a referral from Developmental Services
  Ontario (DSO)**"*.
- **The provincial framing** (search-surfaced, from the program's public description): DDJCMs have
  been placed into Court Support and Court Diversion Services across Ontario since 2006; the target
  population is *persons 18 years or older involved in the criminal justice system who have a
  confirmed or suspected dual diagnosis*, and involvement runs *until the conclusion of their
  criminal proceedings*.
- **★ THIS IS THE ANSWER TO "IS THERE A DSO PROTOCOL FOR JUSTICE-INVOLVED ADULTS": YES — DSO is the
  access point, and the DDJCM is the instrument.** For our purposes that is a routing fact of high
  value: a Peel family whose DD adult son is charged should be told to contact **DSO Central West**,
  not only a lawyer.
- **URLs:** `http://www.community-networks.ca/collaboration/dual-diagnosis-justice-case-managers/`
  — **LOADED-OK** (WebFetch). Host is the **Community Networks of Specialized Care**.
- **⚠ WHAT I COULD NOT ESTABLISH — stated plainly:** the page says positions are *"housed in Mental
  Health Agencies and some are with Developmental Services Agencies"* but **does not name the Peel /
  Central West host agency**, and gives no Peel contact. **Given CMHA Peel Dufferin holds the
  courthouse office and the MHJS contract, CMHA is the obvious candidate — but that is inference,
  not evidence, and I am not recording it as a finding.** → **PHONE** (CMHA court office
  416-735-2965, or DSO Central West): *"who is the Dual Diagnosis Justice Case Manager for Peel?"*
- **Disposition: NEEDS-VERIFICATION (the route is real and citable; the local agent is not yet
  named). Confidence: MEDIUM-HIGH on the mechanism, LOW on the Peel agent. New? YES.**

### A2.7 Checked and ruled OUT / routing-only on this axis (recorded so nobody re-hunts them)
- **John Howard Society of Peel-Halton-Dufferin — Bail Verification and Supervision Program**
  (`centralwesthealthline.ca/displayService.aspx?id=152912`, **LOADED-OK, updated July 16, 2026**).
  Real, live, Peel-serving, 44 Peel Centre Dr Suite 400 Brampton, 905-459-0111, Program Manager
  **Tanya Colangelo** ext 213. **But its eligibility prose has NO disability hook** — quoted:
  *"Counter-Point Program… Federally sentenced medium to high risk male offenders"* and *"Anger and
  Emotions Management Program… Adolescent males (13-24yrs) * adult males (25yrs and older) at risk
  for inappropriate or violent behavior"*. **Fees: "Fees on a sliding scale may apply to some
  services"** — a paid justice service, worth knowing. **Routing knowledge, not a row.**
- **JHS "Healthy Partner Relationship program"** (id 174268, LOADED-OK, updated Nov 18 2025) — a
  10-week DV group; eligibility *"Persons involved in the justice system, persons at risk of becoming
  involved in the justice system"*. **No disability hook. OUT.** (It is indexed under *Sexual Health
  Clinics*, which is why it surfaced on axis 3 — a taxonomy artifact, not a sexuality-education
  program.)
- **Victim Services of Peel — Bail Court Program** (id 170783, LOADED-OK, **updated June 25, 2026**).
  Eligibility: *"For residence of Brampton and Mississauga"* — **no disability hook. OUT as a row**,
  but note it serves victims, and a person with a disability is disproportionately a victim; the same
  agency's *"Sexual Assault Centre and Anti-Human Trafficking Support Services"* (id 225303) is
  likewise generic.
- **African Community Services of Peel — Black Youth Re-engagement and Diversion Program** (id
  214559) — a real Peel diversion program, no disability hook in its title; **not opened** (search
  budget). Noted as an unworked lead.
- **Ontario Correctional Institute, Brampton** (ids 60103 / 223532) — a **provincial correctional
  facility with a "Treatment Centre" record**, in Brampton. Not a family-facing benefit; recorded
  because a Peel row on justice should know OCI is the local institution named in CMHA's own
  release-from-custody text.

---

# AXIS 4 — TAX-FILING / RDSP-UPTAKE HELP WITH A DISABILITY HOOK

**Verdict: 1 evidence-complete find; the local layer is a VERIFIED ABSENCE.** The critic was right
that Peel's own tax-clinic layer is generic low-income CVITP — and wrong that the axis was empty.

### A4.1 ★ Barrier-Free Benefits — Inclusion Canada ★ NEW
- **Quoted service description:** *"Canada wide free program that helps persons with disabilities and
  their families access federal supports such as the **Disability Tax Credit, Registered Disability
  Savings Plan and Canada Disability Benefit** * information on filing taxes and other free programs
  * trained navigators provide individual guidance with applications, documentation and follow-ups to
  reduce barriers"*.
- **Eligibility, quoted:** *"People with intellectual disabilities and their families"*.
- **Cost, quoted:** *"None"*. Free.
- **Local delivery agent — the thing the standing rule requires:** the record names **Kabira Jamal,
  Navigator, Ontario region, 1-855-661-9611 ext 277**, navigator.central@inclusioncanada.ca.
- **URLs:** `https://www.centralwesthealthline.ca/displayService.aspx?id=224637` — **LOADED-OK**;
  indexed on **both** instances under node 10448. Own site not loaded.
- **Currency:** *"last completely updated on October 22, 2025"*; covers the **Canada Disability
  Benefit**, which makes it more current than most tax-help entries in the landscape.
- **New? YES** — pool grep for "Inclusion Canada" / "Barrier-Free Benefits" returns only unrelated
  uses of "barrier-free".

### A4.2 VERIFIED ABSENCE — no Peel-local disability-hooked tax help
No Peel CVITP host, legal clinic or DS agency advertises a disability stream. Peel's layer is: Peel
Multicultural Council's free income tax clinic; the Region's own clinics at its Brampton and
Mississauga offices (**currently "fully booked and no longer accepting appointments"**); and the Peel
Poverty Reduction Committee's CRA partnership pointing at the CRA directory. **All generic
low-income = routing knowledge under the standing rule.** Method and controls in the hunt file.

---

# AXIS 5 — FOOD SECURITY WITH A DISABILITY HOOK

**Verdict: 1 evidence-complete find; otherwise a VERIFIED ABSENCE.** Closed cheaply, as the critic
asked.

### A5.1 Community Support Services — VON Peel Region ★ NEW
- **Eligibility, quoted:** *"Older adults **and people with disabilities**, who need physical,
  social, or emotional supports"* — the only Peel food program besides Caledon Meals on Wheels and
  Langar Seva whose eligibility prose states a disability gate.
- **What it carries:** Meals on Wheels (*"hot and frozen * volunteers deliver nourishing meals to
  people unable to cook or shop for themselves"*); dining programs (*"bring together community
  members who are at risk of isolation"*); Supports for Daily Living (24-hour PSW support,
  *"eligibility is determined by individual assessment * contact Mississauga Halton Central Registry
  at 905-281-4443"*).
- **⚠ CATCHMENT TRAP:** the organisation is named **"VON Peel Region"** but Area Served is
  *"Mississauga, South Etobicoke, Oakville, Milton"* — **it does NOT reach Brampton or Caledon.**
  A title-vs-eligibility trap expressed in the catchment field rather than the eligibility field.
- **Cost:** *"Varies per program"*. **Route:** *"Call * no referral required"*, 905-821-3254.
- **URL:** `https://www.centralwesthealthline.ca/displayService.aspx?id=61229` — **LOADED-OK**,
  updated **December 15, 2025**; *"VON is accredited with Exemplary Standing from Accreditation
  Canada"*.
- **⚠ Seniors-framing caution:** SMART and Supportive Housing are explicitly elderly-framed. Same
  shape as the P022/P207 Adult Day Services dispute — apply the critic's §1.3 rule (framing narrows
  the expectation, never the eligibility) and merge-check before build.

### A5.2 VERIFIED ABSENCE — everything else in Peel's food layer is generic low-income
181 record slots across 4 nodes × 2 instances. Enumerated in `09_axes_extract.md` record 17 so nobody
re-hunts it. Caledon Community Services' *The Exchange Food Support+* states only *"open to residents
of Caledon who are on limited incomes"* — no disability hook.

---

# §T6 — WHAT THE TWO HEALTHLINES HOLD THAT `snipeel.ca` AND `peelfamilyconnect.cioc.ca` DO NOT

All 21 children of the "People with Disabilities" tree driven on **both** instances (42 node reads),
then diffed by organisation token against all 246 pool candidates. **These are name-level leads, NOT
six-test finds** — I am labelling them honestly rather than inflating the count. Each needs one
record read to reach the bar; the record URLs are given so that read is one call.

### ★ The three that most change the picture
1. **Stride — Mississauga** (`centralwesthealthline` **223696**; also `mississaugahaltonhealthline`)
   and **Stride — Employment Peer Mentor Program** (**171978**), both under *Employment Assistance
   for People with Disabilities*. **This refutes the sweep's standing note that "no dedicated Peel
   disability-employment agency surfaced".**
2. **PCAS — Peel Career Assessment Services** (**160394** Adult Day Programs; **191426** Employment
   Services; **191435** Seniors Active Living Centre). A **second** Peel disability-employment body,
   Peel-named, with a distinct employment-services record. Neither Stride nor PCAS appears anywhere
   in the pool.
3. **Vision Loss Rehabilitation Canada — Halton/Peel Region** (**176022**, under both *Community
   Support Services* and *Life Skills for People with Disabilities*). A Peel-serving vision-rehab
   office distinct from CNIB (P128), which the pool carries only as NEEDS-VERIFICATION.

### Also present and absent from the pool (grouped by what they'd answer)
- **Dual diagnosis / specialised MH:** Waypoint Centre for Mental Health Care — **Bayview Program for
  Dual Diagnosis** (**206173**, node *Mental Health for People with Developmental Disabilities*) —
  provincial, but it is the tertiary dual-diagnosis bed and Peel's DD/justice families are routed to
  it.
- **Caregiver support (a cell the pool is thin on):** Punjabi Community Health Services — **Sahara
  Caregiver Support and Respite Program (SCSRP)** (**152655**) · WellFort Community Health Services —
  **WellCare Caregiver Support Program**, Bramalea (**188045**) and Four Corners (**188047**) ·
  **Wellspring Chinguacousy** (**60565**, Brampton) · Philip Aziz Centre for Hospice Care (**133468**)
  · Sinai Health **Reitman Centre for Alzheimer's Support and Training** (**120515**) and **Enhancing
  Care for Ontario Care Partners** (**145486**) · **caregiverexchange.ca** (**12590**).
- **Respite / home care providers (`respite_provider` depth):** Merrynath Support Service (**213965**)
  · Nnenia Extended Care Services (**188775**) · Vidal Home Care (**182612**) · Papillon Family Health
  — Brampton Clinic (**202672**) · HomeStay Health Services (**154614**) · Krish Hope Rehabilitation
  (**196485**) · **Trading Reins** (**216885**, therapeutic riding + respite for children).
- **Adult day / life skills:** **White Birch Special Needs Day Program** (**171489**) ·
  **VirtualRecConnect.ca — Virtual Adult Day Programs** (**197234**) · SurexCARE (7 site records,
  **131744/745/747/748/749/753/754**, under *Housing and Residential Services for People with
  Developmental Disabilities*) · Veera M Davis Community Care Centre (**60749**).
- **Moeen Centre For Physically Disabled and Developmentally Challenged Young Adults** (**179525**) —
  on both instances, under *Children and Youth with Disabilities* and *Fitness/Recreation/Social*.
  Name alone puts it squarely in our population; **zero pool records**.
- **Advocacy:** **OASIS** (**146162**) · **Ontario Federation for Cerebral Palsy** (**14005**) ·
  Links2Care — Care at Home for Seniors and Adults with Disabilities (**92394**) and its **Community
  Wellness Hub** (**226510**).
- **Two cells our grid has no name for:** *Service Animals* (node **10977**) — Lions Foundation of
  Canada Dog Guides (**13414**), National Service Dogs (**13880**); and *Vehicle Modification*
  (node **10942**). **Neither concept appears anywhere in the 246-candidate pool.**
- **Deaf:** **Volleyball for Deaf Children** (**188311**) — trivial alone, but it is a Peel-side Deaf
  record the specialist directory missed, which is the §14b pattern again.
- **Justice-adjacent housing:** Victim Services of Peel — **Transitional Housing and Support
  Services** (**170788**) · St Leonard's Place Peel (**154119**, org-level record; the pool has P026
  and the Community Residential Facility **173751**).

**Bottom line for §3.1: the critic's "two unswept indexes, two material finds" understates it.**
Two unswept indexes held **the entire emergency-registry axis** (a node literally named *Wandering*),
**the entire justice axis**, the **only** disability-hooked tax help, the **only** disability-hooked
food program, **two Peel disability-employment agencies the sweep declared absent**, and **two
coverage-grid cells that have no name in our vocabulary**. For a two-Ontario-Health-region area the
healthline pass is not optional polish — it is where a third of the answer lives.
