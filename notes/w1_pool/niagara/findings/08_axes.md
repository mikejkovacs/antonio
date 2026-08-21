# 08_axes — Niagara — ASSIGNED SWEEP OF ALL EIGHTEEN STANDING CATEGORY AXES

**STATUS: IN PROGRESS** (written early per the brief; re-saved throughout)
**Model: claude-opus-5** (lead). Sub-agents declared at the foot of `08_axes_hunt.md`.

Axis split (three ways, per the task):
- **LEAD (this file):** emergency-services registries · sexuality and relationships · justice
  involvement · service-dog organisations · military-family/MFRC · DTC/RDSP help
- **SUB-AGENT A** (`08_axes_subA_identity.md`): Indigenous · francophone · EarlyON specialized
  developmental streams · SEAC rosters (esp. the two FRENCH boards + the 5th school authority) ·
  condition associations · institutions as provider surfaces
- **SUB-AGENT B** (`08_axes_subB_daily.md`): fee-for-service agency layer · home-delivered meals ·
  volunteer transport · adapted sport and recreation · hospice-palliative under 65 · food security
  with a disability hook

Findings below. The axis-by-axis table is at the top of `08_axes_hunt.md`.

---

# AXIS 13 — EMERGENCY-SERVICES REGISTRIES

**Prior coverage:** `01_municipal.md` already carries the **NRPS Vulnerable Persons Registry
(MedicAlert Connect Protect, $60/yr)** and **Project Lifesaver (SARN)**. Both were re-read here.
What follows is what those two files do **not** have.

### Text with 9-1-1 (T9-1-1) — NIAGARA 9-1-1 / Emergency Services of Niagara
- **What it is:** a FREE pre-registration that lets a Deaf, hard-of-hearing or non-verbal person be
  texted by the 9-1-1 operator. The registration is the whole product — an unregistered phone
  cannot use it in the emergency.
- **Who runs it:** **Niagara 9-1-1 and the Emergency Services of Niagara** jointly (police, fire,
  Niagara EMS, Niagara Parks Police); registration itself is done **at the person's own wireless
  carrier**, not at the police. Regional / emergency-services tier.
- **Which municipalities:** all twelve — the page's own scope is "the Niagara Region", and it names
  Niagara Parks Police as a covered responder, so it also covers the Parks corridor.
- **Catchment, verbatim:** *"Niagara 9-1-1 and the Emergency Services of Niagara are pleased to
  announce the delivery of Text with 9-1-1 (T9-1-1) service in the Niagara Region."*
- **Disability hook, verbatim:** *"T9-1-1 technology enables Communications operator to communicate
  with members of the **Deaf/HoH or non-verbal community** by text messaging. T9-1-1 can be used
  whenever a Police, Fire Department, Niagara EMS or Niagara Parks Police response is required."*
- **⚠ THE MECHANISM IS THE OPPOSITE OF THE NAME, and getting it wrong is dangerous**, verbatim:
  *"In order to use the T9-1-1 service, registered users must **place a conventional voice call to
  9-1-1**… Note that **NO cell phone can initiate a text messaging session with a 9-1-1 centre.
  Unsolicited text messages sent to the number 9-1-1 are not delivered.**"*
- **The prerequisite, verbatim:** *"Registered for T9-1-1 with the DHHSI subscriber's **cell phone
  company** in advance"* — plus an SMS-capable, cellular-connected handset.
- **Ages:** none stated — all ages.
- **Cost:** free; an active wireless subscription is required.
- **How to apply:** contact your own wireless carrier and ask to be registered for T9-1-1; the
  instructional material is at `www.textwith911.ca`.
- **⭐ THE SECOND HALF, WHICH IS NEW TO THIS PROJECT ENTIRELY — the NON-emergency route**, verbatim:
  *"For Non-Emergency Calls to the Police members of the Deaf/HoH or non-verbal community can use
  the **BELL RELAY SERVICE (BRS)**… **1 800 855-0511 (Voice to TTY) · 711 (TTY to Voice) ·
  1 800 855-1155 (TTY to TTY)**… Bell Relay operators are available **24 hours a day, 7 days a
  week**."* A caregiver who needs the police but not an emergency has a working route, and it is
  not published anywhere a family would look.
- **URLs:** `https://www.niagarapolice.ca/who-we-are/accessibility/accessibility-for-people-with-hearing-loss/`
  — **LOADED-OK, HTTP 200, 64,183 bytes, body read in full 2026-08-21** (parent
  `/who-we-are/accessibility/` also in the sitemap).
- **Contact:** NRPS HQ, 5700 Valley Way, Niagara Falls, ON L2E 1X8 · non-emergency 905-688-4111.
- **Currency evidence:** the sibling page `/what-we-do/communications-unit/next-generation-9-1-1/`
  (LOADED-OK, 200, 87,553 B) is **dated to a 2026 transition** — *"The Niagara Regional Police
  Service (NRPS) is planning to transition to the new system on **March 4, 2026**"* — and states
  *"For the deaf and hard of hearing community, **text with 9-1-1 services are available**."*
  Sitemap `lastmod` for the site root is **2026-08-21**.
- **Confidence:** **high** on existence, mechanism and the Bell Relay numbers.
- **Modality + provenance:** `08_axes` — NRPS `robots.txt` → `/sitemap-xml/` → 158 non-news URLs →
  grep for `accessib|regist|vulnerable`. No WebSearch spent.
- **⚠ Already carried? — the PATTERN is, this INSTANCE is not.** `grep -i "T9-1-1"` over
  `data/programs.csv` returns exactly one row, **`prog_hamilton_t911`**, whose jurisdiction is
  `local_on / Hamilton / single_tier` and whose provider is *"Hamilton Police Service"*. **It does
  not cover Niagara.** Niagara's service is operated by a different PSAP consortium, and the
  Hamilton row carries **no Bell Relay numbers**. This is the same shape the task warned about with
  Epilepsy Niagara: a Hamilton-scoped row is not evidence about the fourth service system.

### ⚠ NEW OPERATIONAL FACT — Niagara has SIX 9-1-1 answering points, not one
From the same NG9-1-1 page, verbatim: *"three of six **Public Safety Answering Points (PSAPs)** in
the Region will be operating on NG9-1-1"* and *"all emergency dispatch services in Niagara will be
switching… These include the **Niagara Regional Police Services, St. Catharines Fire Services,
Niagara Parks Police, OPP/Tillsonburg, Niagara Falls Fire Service, and Niagara Emergency Medical
Services (EMS)**."*
Two consequences worth carrying: **a registry held by one PSAP is not held by the others**, and
**St. Catharines Fire and Niagara Falls Fire run their own answering points** — which is why the
fire-service register question below is a real question and not a formality.

### Project Lifesaver — two things `01_municipal.md` does not have
Re-read `https://www.niagarapolice.ca/community/project-lifesaver/` — **LOADED-OK, 200, 64,645 B.**
1. **⚠ THE EXCLUSION CLAUSE, verbatim:** *"This program applies to those who have a history of
   wandering or who a physician has indicated may wander because of a cognitive disability or
   impairment **(and not related to interpersonal, parental, familial, child care or caregiver
   issues)**."* A physician's indication is required, and wandering arising from a family or
   custody situation is explicitly out. This is the eligibility prose, and it is the filter.
2. **The disability hook, verbatim:** *"…to locate wandering and disoriented loved ones due to
   **Alzheimer's, autism or other conditions or disorders**."*
3. **Cost: STILL UNPUBLISHED.** I confirm `01_municipal.md`'s open item — the page names only
   SARN/Project Lifesaver, **905-734-5614**, `projectlifesaverniagara@gmail.com` and a Facebook
   page. **Do not infer "free"**: its sibling registry on the same site charges $60/yr.

### ⭐ A per-municipality affordance nobody has carried — the SIX NRPS DISTRICT LINES
Printed in the footer of every NRPS page (read on five separate pages 2026-08-21, identical):
| district | municipalities | number |
|---|---|---|
| 1 District | St. Catharines & Thorold | 905-688-4111 ext. 1024233 |
| 2 District | Niagara Falls & Niagara-on-the-Lake | 905-688-4111 ext. 1022200 |
| 3 District | Welland & Pelham | 905-688-4111 ext. 1023300 |
| 5 District | Fort Erie | **905-871-2300** |
| 6 District | Port Colborne & Wainfleet | **905-735-7811** |
| 8 District | Grimsby, Lincoln & West Lincoln | **905-945-2211** |
Note the shape: the three west-Niagara municipalities that have no OW counter, no fixed-route
transit and no in-town specialized transit **do** have their own police district and their own
direct number. `4 District` and `7 District` do not appear — the numbering is not contiguous, so
do not infer a missing municipality from the gap; all twelve are accounted for above.
