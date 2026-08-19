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
