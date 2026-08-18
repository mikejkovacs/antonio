# 07-gapfill — Toronto retro sweep, gap-fill findings
Run 2026-08-18. Covers the five named unswept items. Sub-agent results appended at the end.

---
# PART A — CORRECTIONS AND STATE CHANGES (read these first)

These are worth more than new finds because they touch rows we already ship.

## A1. REFRESH TRIGGER — Surrey Place OPSEU strike, still on as of 2026-08-18
**NOT a row edit** (standing ruling: strikes are transient, dissolutions are persistent).
Record as a dated refresh trigger against every Surrey Place–dependent row.

- **Struck:** 2026-05-25. Legal strike position declared **2026-05-08**. ~350 Surrey Place
  workers out, part of an OPSEU action across ~two dozen agencies (~4,500 workers province-wide),
  coordinated with Sistering.
- **Still on:** Surrey Place's own status page carries **"Last update: August 17, 2026, 10:45 AM"**
  with no end date. Independently, `dsontario.ca/agencies/dso-toronto` still displays:
  *"The DSO team at Surrey Place is currently experiencing a labour disruption. As a result,
  response times to inquiries may be delayed and all scheduled meetings are cancelled until a
  return-to-work date has been confirmed."*
- **Blast radius, quoted:** *"During the strike only our South office (2 Surrey Place) and our
  North York location (2 Champagne Dr.) will be open."* West and East locations **closed**.
  Disrupted: autism services, Entry to School, Preschool Speech & Language, Newborn Hearing Screening.
- **Urgent Response Services:** *"If you registered for URS after May 21, 2026, please expect
  significant delays"* — a stated **6–8 week** delay to service start for new registrants;
  existing waitlist served in referral order. Clients not charged for cancelled services;
  pre-paid deposits refunded.
- **Why it matters:** Surrey Place simultaneously holds SmartStart Hub, DSO Toronto Region, the
  PSL/IHP/BLV lead-agency designations and OAP core clinical services. One strike degrades all
  five of Toronto's developmental front doors at once.
- **URLs:** `https://www.surreyplace.ca/OPSEU-Strike` LOADED-OK ·
  `https://www.dsontario.ca/agencies/dso-toronto` LOADED-OK
- **Confidence:** HIGH — two independent live sources plus contemporaneous press.

## A2. CORRECTION — the respite registry has NO successor for Toronto (verified absence)
The `respite_provider` cell for Toronto is a live failure moment and should be dispositioned
as a **verified absence with a named replacement route**, not left implicitly filled.

- `respiteservices.com` Toronto/CHAP page, quoted: *"Effective April 1, 2025, this site no
  longer operational. The Geneva Centre in Toronto…has made the difficult decision to end their
  role as owner and host."* and *"Recognizing the importance of this service to families across
  the province, alternative solutions are being explored."*
- The closure notice hands families to **16 named regional host agencies** (Algoma, Sudbury &
  Manitoulin, Thunder Bay, Kenora, Muskoka/Parry Sound & Nipissing, Ottawa, York, Durham, Peel,
  Halton, Hamilton, Simcoe, Perth, Chatham-Kent, Frontenac-L&A, Windsor-Essex).
  **Toronto is not among them.** The one city whose host quit is the one city with no fallback.
- **`supportyourway.ca` is NOT a successor** — it was the same platform's consumer-facing domain.
  Evidence: DNS `supportyourway.ca → 74.208.236.157` and `respiteservices.com → 74.208.236.163`
  (adjacent IPs, same host block), and its TLS now fails outright
  (`tlsv1 alert internal error`) = abandoned with it.
- **Live consequence to fix:** Surrey Place's *current* while-you-wait / DSO referral list
  (dated **2025-10-01**) still sends Toronto families to **CHAP via respiteservices.com,
  416-322-6317 ext. 1** — a service dead since 2025-04-01.
- **What Toronto families are actually pointed to instead**, from that same Surrey Place page:
  Surrey Place's own Respite Program (416-925-5141), **Respite Now** (`respite-now.com`, a free
  matching app), and fee-for-service staffing agencies (wm+a, Bartimaeus, VHA, Dorvict).
  Nothing MCCSS-funded replaces the registry function.
- **Confidence:** HIGH.

## A3. CORRECTION — the DSO Toronto Region agency list is GONE from the live web
`dsotoronto.ca` now 303-redirects into `surreyplace.ca`, and the historic `/agencies-list`
path resolves to a **Surrey Place 404 page**. A Toronto family searching for "DSO Toronto
agencies" today lands on a dead end. The only surviving enumeration is the Wayback capture
used in Part B. Worth carrying as routing knowledge on the `dso_office` row.

## A4. NO CORRECTION NEEDED — the six community legal clinics are intact
Query never previously run; now settled. **No amalgamation, rename or closure among the six.**
All six still have live Legal Aid Ontario clinic pages (= still LAO-funded and still separate):

| Clinic | LAO clinic page | Own site |
|---|---|---|
| Neighbourhood Legal Services | `legalaid.on.ca/legal-clinics/neighbourhood-legal-services/` **200** | `nlstoronto.org` 200 |
| West Toronto Community Legal Services | `…/west-toronto-community-legal-services/` **200** | `wtcls.org` 200 |
| Scarborough Community Legal Services | `…/scarborough-community-legal-services/` **200** | `scarboroughcommunitylegal.ca` 200 |
| Willowdale Community Legal Services | `…/willowdale-community-legal-services/` **200** | **`willowdalelegal.com`** 200 |
| Rexdale Community Legal Clinic | `…/rexdale-community-legal-clinic/` **200** | **`rexdalecommunitylegalclinic.ca`** 200 |
| West Scarborough Community Legal Services | `…/west-scarborough-community-legal-services/` **200** | **`westscarboroughlegal.ca`** 200 |

**Small URL corrections to check against our shipped rows** (these are the domains that
actually resolve; the plausible-looking alternates are all dead):
- Willowdale is **`.com`**, not `.ca` — `willowdalecls.ca` and `willowdalelegal.ca` do not resolve.
- Rexdale is **`rexdalecommunitylegalclinic.ca`** — `rexdalelegal.org` does not resolve.
- West Scarborough is **`westscarboroughlegal.ca`** — `wsclsclinic.ca` does not resolve.
- Willowdale contact, as published: 245 Fairview Mall Dr., Suite 106, Toronto · 416-492-2437.

## A5. RENAME — Christian Horizons is now Karis Disability Services
`christian-horizons.org` **redirects to `karis.org`**. Christian Horizons is on the DSO Toronto
agency list. A rename IS a persistent-state change under the standing ruling. (Sub-agent A was
asked to date the rename and confirm the Toronto catchment — see appended results.)

## A6. LIKELY DISSOLUTIONS on the DSO Toronto agency list
- **Surex Community Services** — `surexcs.com` now serves a **HugeDomains "domain for sale"**
  page. A DS provider whose domain went to a squatter is almost certainly wound up. (Sub-agent B
  tasked with confirming and dating.)
- **Goodwill (Toronto)** — `goodwill.on.ca` **does not resolve (NXDOMAIN)**.
- **Participation House Toronto** — `participationhousetoronto.org` **does not resolve**.
- **Salvation Army Broadview Village** — `broadviewvillage.ca` TLS **certificate expired**.
- **Muki Baum** — `mukibaum.com` TLS `SSL_ERROR_SYSCALL`.
These are signals, not verdicts; sub-agent B was asked to settle each.

---
# PART B — THE DSO TORONTO REGION AGENCY LIST (item 2: RETRIEVED)

Recovered from `https://web.archive.org/web/20210506012331id_/https://www.dsotoronto.ca/agencies-list/`
(**HTTP 200, 31,988 bytes**) after the live site 303'd into a Surrey Place 404.
**Currency caveat stated plainly: this is a 2021-05-06 snapshot — a LEAD LIST, not a verified
2026 roster.** I ran a liveness check over every agency domain (see hunt file) and dispatched
two sub-agents for per-agency currency evidence.

**37 agencies, with the DSO's own service categorisation** — this categorisation is itself
valuable, because it tells you which agency to send a family to for WHICH service:

- **Community Participation Supports:** addus · APTUS · Bob Rumball Centre for the Deaf · CARD ·
  Corbrook · CORE · Christian Horizons · Common Ground Cooperative · Community Living Toronto ·
  Frontier College · Geneva Centre · Griffin Centre · Harmony Place · JVS Toronto · Meta Centre ·
  New Leaf · Pegasus · Reena · Salvation Army Broadview Village · Salvation Army Booth ·
  Springboard · Surex Community Services · Vita Community Living Services
- **Crisis Supports:** Griffin Centre *(sole listed provider)*
- **Family Support:** Community Living Toronto · Cota · Family Service Toronto ·
  Operation Springboard · Surrey Place · Unison Health and Community Services · WoodGreen
- **Person-Directed Planning:** Community Living Toronto · Family Service Toronto · Montage
- **Residential Services and Supports:** Bob Rumball · Christian Horizons · Community Living
  Toronto · Family Service Toronto · Kerry's Place · L'Arche · Mary Centre · Meta Centre ·
  Montage · New Leaf · New Visions · Operation Springboard · Participation House · Reena ·
  Salvation Army Broadview Village · St. Vincent de Paul · Surex · Surrey Place · Unison ·
  Vita Community Living Services · WoodGreen
- **Respite / Caregiver Support:** Christian Horizons · Community Living Toronto · Geneva Centre ·
  Griffin Centre · Kerry's Place · Mary Centre · Meta Centre · Montage · Muki Baum ·
  New Visions · Reena · Vita Community Living Services
- **Specialized Supports:** Community Living Toronto · Surrey Place · WoodGreen

**Already in our inventory (14):** Community Living Toronto, Corbrook, Family Service Toronto,
Geneva Centre, Griffin Centre (Lumenus), Kerry's Place, L'Arche Toronto, Mary Centre,
New Visions Toronto, Pegasus, Reena, Springboard, Surrey Place, Vita Community Living Services.

**NOT in our inventory — 23 candidates, all NEW:**
addus · APTUS Treatment Centre · Bob Rumball Centre for the Deaf · CARD (Community Association
for Riding for the Disabled) · Christian Horizons / **Karis Disability Services** · Common Ground
Co-operative · CORE · Cota · Frontier College · Goodwill *(likely defunct)* · Harmony Place
Support Services · JVS Toronto · Meta Centre · Montage Support Services · Muki Baum Treatment
Centres · New Leaf: Living and Learning Together · Participation House Toronto *(domain dead)* ·
Salvation Army Booth · Salvation Army Broadview Village · Society of St. Vincent de Paul Toronto ·
Surex Community Services *(likely defunct)* · Unison Health and Community Services ·
WoodGreen Community Services.

**The `respite_provider` coverage cell is directly answered by this list**: the DSO's own
Respite/Caregiver Support category names 12 agencies, of which **Meta Centre, Montage, Muki Baum,
Christian Horizons/Karis** are ones we do not carry. That is the funded respite capacity that
survives the registry's death (A2).

---
# PART C — NEW CANDIDATES FROM THE HOSPITAL / CLINICAL GUIDES (item 1)

### SickKids Resource Navigation Service
- **What it is:** A SickKids service that walks families through the benefits stack — ACSD, SSAH,
  DSO, EI caregiving benefits, Wheel-Trans, Easter Seals, child care subsidy, OW/ODSP, CRA/DTC.
- **Who runs it:** The Hospital for Sick Children (hospital / charity tier).
- **Catchment:** SickKids patient families; the hospital serves children across Ontario.
- **Disability hook:** The service's own program list is built around childhood disability —
  it front-doors ACSD (*"children, under 18 years of age, with a severe disability, who live at
  home"*, income *"$65,000 or less annually"*) and SSAH (*"families caring for children with
  developmental and/or physical disabilities"*).
- **Ages:** 0–17 (patient population).
- **Cost:** free.
- **How to apply:** direct contact, no clinician referral stated.
- **URLs:** `https://www.sickkids.ca/en/patients-visitors/financial-legal-assistance/` LOADED-OK ·
  `https://www.sickkids.ca/en/patients-visitors/family-resources/` LOADED-OK
- **Contact:** resource.navigation@sickkids.ca · 416-813-6787 / 416-813-8548 / 416-813-5021 ·
  Mon–Fri 9:00–16:30 — from the financial-legal-assistance page.
- **Currency:** page carries August 2026 news items; hours and three current phone lines published.
- **Confidence:** HIGH.
- **New?** Not in inventory.

### SickKids Family Legal Health Program (medical–legal partnership, PBLO at SickKids)
- **What it is:** A free on-site lawyer for SickKids families, for the non-medical legal problems
  that wreck a family's capacity to care for a sick child.
- **Who runs it:** SickKids with Pro Bono Law Ontario (hospital + charity).
- **Catchment:** SickKids patients and families.
- **Disability hook:** scope quoted as employment loss from caring for a sick child, *"health
  related housing issues"*, *"benefits related to child's health"*, **special education**,
  domestic abuse, immigration. Benefits-and-special-education advocacy is the disability hook.
- **Ages:** paediatric (0–17).
- **Cost:** free; *"low- and moderate-income patients and families"*.
- **How to apply:** **clinician referral required** — *"Ask a staff member to refer you."*
  A triage lawyer is on site and meets families in her office or at the child's bedside.
  Explicitly **excludes** complaints about SickKids or its staff.
- **URLs:** `https://www.sickkids.ca/en/patients-visitors/financial-legal-assistance/` LOADED-OK.
  A dedicated program page was not found at the guessed path (SickKids returned its search page).
- **Confidence:** MEDIUM-HIGH — described on the SickKids page I loaded and corroborated by an
  independent Health Standards Organization leading-practice write-up; the referral mechanics
  come from that second source.
- **New?** Not in inventory. **Note:** this is a SEVENTH Toronto legal-help route beyond the six
  LAO clinics, and it reaches families the clinics' income tests may not.

### SickKids ABILITY Program
- **What it is:** *"a referral-based clinic for children and youth with a diagnosis of Autism
  Spectrum Disorder and/or an Intellectual and Developmental"* disability
  (Adaptive, Behavioural, Intellectual & Developmental Disability, Integrated Tertiary care).
- **Who runs it:** SickKids.
- **Catchment:** Ontario-wide.
- **Ages:** *"Children and youth 17 years and younger."*
- **Cost:** *"Most services are covered by OHIP."*
- **How to apply:** referral-based.
- **Disability hook — own-site eligibility prose, quoted (this is the real filter, and the name
  hides it):** *"child or youth with diagnosed IDD or ASD requiring **tertiary level medical care
  at SickKids** and **any one of the four indications**"* —
  (1) behavioural challenges impacting ability to receive medically necessary care, requiring
  Adaptive Care Planning; (2) behavioural/developmental escalation leading to significant health
  impact or family crisis; (3) developmental, functional or behavioural regression;
  (4) infants and young children with **Down syndrome with medical complexity**.
  **This is NOT a general ASD/IDD clinic** — the tertiary-care-at-SickKids gate plus one of four
  indications screens out most families. Exactly the trap the brief warns about.
- **How it works:** consultation service only; *"does not provide primary care"*. Appointments
  1–2 hours. **Partners with Surrey Place** and works with Paediatric Medicine and Psychiatry.
- **URLs:** `https://www.sickkids.ca/en/care-services/clinics/ability-program/` **LOADED-OK** ·
  `https://familyinfo.ca/en/Services/Display/191420/ABILITY_Program` LOADED-OK
- **Contact — ⚠ two different numbers, flagging rather than guessing:** the SickKids clinic page
  gives **416-813-5184**, fax 416-813-8938, ability.program@sickkids.ca, **170 Elizabeth St.,
  Main Floor, Clinic 7 or 9**, Mon–Fri 08:00–16:00 excluding holidays. The familyinfo.ca record
  (updated 2026-04-06) gives **416-813-5839** and 555 University Ave. Prefer the SickKids page;
  the directory record is likely stale on both number and address.
- **Currency:** SickKids clinic page live with current hours; third-party record stamped 2026-04-06.
- **Confidence:** HIGH on existence, eligibility and contact; the phone discrepancy is noted, not resolved.
- **New?** Not in inventory. Note the **Surrey Place partnership** — this clinic is downstream of
  an agency currently on strike (Part A1).

### CAMH Adult Neurodevelopmental Services (ANS)
- **What it is:** CAMH's outpatient mental-health service and adult autism diagnostic assessment
  for people with intellectual disability and/or autism.
- **Who runs it:** Centre for Addiction and Mental Health (hospital).
- **Catchment — quoted, and it is a genuinely useful split:** autism assessment and psychiatry
  *"serves all of Ontario"*; Behavioural Therapy, OT, Social Work, Nursing, Developmental Service
  Work and Psychology *"serve Toronto (postal codes starting with M)"*.
- **Disability hook — eligibility quoted, not inferred:** outpatient MH requires *"Are 16 years of
  age or older"*, *"Have a confirmed diagnosis of an intellectual disability and/or autism"*,
  *"Are experiencing a mental health concern or behaviours that challenge"*. Autism diagnostic
  assessment requires *"Are 18 years of age or older"*.
- **Ages:** 16+ (assessment 18+). In our 0–65 band.
- **Cost:** OHIP.
- **How to apply:** *"Physician referral required"* — physician or NP, submitted electronically
  or faxed to Access CAMH at **416-979-6815**.
- **Wait time, published and important to tell a family:** outpatient consultations are
  *"short-term / time-limited interventions up to 6 months"* and waits *"can be several years."*
- **URLs:** `https://www.camh.ca/en/patients-and-families/programs-and-services/adult-neurodevelopmental-services` LOADED-OK
- **Contact:** 416-535-8501 ext. 37800 · ANSinfo@camh.ca · 1025 Queen St W, 3rd floor ·
  Mon–Fri 08:30–16:30.
- **Currency:** listed with this phone/address on the CAMH **Neurodiversity Resources** sheet
  stamped **"Updated May 2026"**.
- **Confidence:** HIGH.
- **New?** Not in inventory. **This is the strongest single new find in Part C** — it is the
  adult ID/autism mental-health door for Toronto, and the caregiver-facing sheet frames it as
  serving *"Caregivers of individuals 16 years and older with a diagnosis of developmental
  disability."*

### CAMH Community Resource Sheets (a standing, DATED, Toronto-specific directory set)
- **What it is:** A maintained set of ~20 curated resource sheets, several Toronto-specific and
  several carrying explicit revision stamps.
- **Why it matters to us:** the two I opened are **dated** — Neurodiversity Resources *"Updated
  May 2026"*, Family Supports *"Updated September 2025"* — which makes them unusually good
  currency evidence AND a repeatable refresh source for Toronto.
- **Sheets most relevant to us (all under `camh.ca/-/media/health-info-files/community-resource-sheets/`):**
  `neurodiversity-crs-pdf.pdf`, `family-supports-pdf.pdf`, `fasd-resources---may-2024-pdf.pdf`,
  `odsp-and-ow-may-2024-pdf.pdf`, `housing-resources-toronto-pdf.pdf`, `shelters-toronto-pdf.pdf`,
  `crisis-resources-pdf.pdf`, and four quadrant sheets for child & youth mental health
  (Toronto NE / NW / SE / SW, 2023).
- **URLs:** index `https://www.camh.ca/en/health-info/guides-and-publications/community-resource-sheets` LOADED-OK;
  the two PDFs LOADED-OK via `r.jina.ai`.
- **Confidence:** HIGH.
- **New?** Not in inventory. Recommend adding as a standing Toronto refresh source.

### Organisations surfaced by the CAMH Neurodiversity sheet (2026-05) — LEADS, in scope, not yet verified by me
Named with Toronto addresses and phones on a May-2026 CAMH sheet, disability-specific, none in
our inventory. Each still needs its own eligibility prose loaded before it ships:
- **Centre for Independent Living in Toronto (CILT)** — 365 Bloor St E, Suite 902 · 416-599-2458.
  ⚠ `cilt.ca` returned **403 to WebFetch and a CAPTCHA wall to r.jina.ai** — needs a real browser.
  **MEASURED TRAP APPLIES:** past sweeps found "Independent Living" programs that required a
  permanent **physical** disability. Do not ship on the name.
- **Learning Disabilities Association of Toronto District (LDATD)** — adult support group,
  121 Willowdale Ave · 416-229-1680; **EmployABILITY**, 2 Lansing Square Unit 506, North York ·
  416-224-5150.
- **TNG Community Services** — employment, 1415 Bathurst St / 3036 Danforth Ave ·
  416-925-2103 ext. 4000 (Central), ext. 5400 (East).
- **JVS Toronto — Disability Employment Services** — `jvstoronto.org/find-a-job/disability-employment-services`
  · 416-787-1151 · nine GTA offices. (Also on the DSO agency list; sub-agent A verifying.)
- **The Redpath Centre** — 40 Holly St, Suite 201 · 416-920-4999. *Likely fee-for-service private —
  check against the private-business exclusion.*
- **Toronto Community Housing affordable-rent program** — 416-981-4771. *Check whether it adds
  anything over the Access to Housing row we already carry.*

---
# PART D — NEW CANDIDATES FROM THE SURREY PLACE "WHILE YOU WAIT" LIST (dated 2025-10-01)

This is the DSO-adjacent referral list the brief flagged. It is the single richest artefact found.
It yields these in-scope, not-in-inventory candidates (I dispatched sub-agent B to verify the
first three; the rest are leads with published contacts):
- **Variety Village** — adapted sport/fitness/life skills · 416-699-7167 · `varietyvillage.ca`
- **The Access Point** — Toronto centralized access to mental-health/addictions supported housing
  and case management · 416-640-1934 · `theaccesspoint.ca`
- **LIGHTS (Community Living Toronto)** — independent-living exploration · 647-725-1326 · `lights.to`
- **Surrey Place Respite Program** — 416-925-5141 (relevant to the `respite_provider` cell)
- **Respite Now** — free respite-worker matching app · `respite-now.com`
- **ConnectABILITY** — directory of NON-MCCSS programs · `connectability.ca` (note: `/agencies/`
  404s; the live root is `connectability.ca/en/`)
- **Community Living Toronto Home Management** — 647-725-1268 · gstergiotis@cltoronto.ca
- **Gerstein Crisis Centre** 416-929-5200 · **Toronto Community Crisis Service (TCCS)** via 211 ·
  **CMHA Toronto short-stay crisis beds** 416-789-7957 — crisis cell, none in inventory
- **Trying It On For Size (L'Arche Toronto)** — 416-406-2869 ext. 35 (we carry L'Arche; this is a
  named program under it)
- **Partners for Planning** 416-232-9444 · **PLAN Institute** 1-844-311-7526 — future planning
- **Toronto Ride** 416-481-5250 · **iRide (Circle of Care)** 1-844-474-3301 — accessible transport
  beyond Wheel-Trans
- **Mount Sinai Hospital specialized dental care** — disability-accommodating dentistry; relevant
  to the `public_health_dental` cell, which we currently fill with Toronto Public Health only
- **George Brown Vocational Program** and **Humber CICE** — post-secondary for students with
  intellectual disabilities

Out of scope, noted once so nobody re-sweeps them: wm+a, Bartimaeus, VHA, Dorvict, Danna, Nesta,
Care.com, Beaver/BTS/Dignity Transportation, Pooran Law, Ability Private Client Group — private
fee-for-service businesses.

---
# PART E — THE LABOUR-DISRUPTION SWEEP (item 4), run properly

Standing ruling applied throughout: **a strike or paused intake is NOT a row edit; a
dissolution, closure or rename IS.** Everything below is therefore filed as a dated REFRESH
TRIGGER, except A5/A6 which are candidate persistent changes.

## The Toronto picture, 2026-05-25 onward
A coordinated OPSEU action hit ~two dozen community agencies province-wide (~4,500 workers).
**Four Toronto agencies, ~800 workers**, and **three of the four are developmental-services
providers on the DSO Toronto agency list**:

| Agency | Workers | Action | Date | Service impact, as reported |
|---|---|---|---|---|
| **Surrey Place** | ~350 | strike | 2026-05-25 | Etobicoke + Scarborough clinics **closed**; downtown (2 Surrey Place) and North York (2 Champagne Dr.) open. Still on at 2026-08-17. |
| **Salvation Army Broadview Village** | ~200 | strike | 2026-05-25 | not detailed |
| **APTUS Treatment Centre** | ~180 | **LOCKOUT** (weekend before 05-25) | ~2026-05-23 | programs for students in **Toronto and York Region school boards** *"closed until further notice"*; one North York adult day program temporarily shuttered |
| **Sistering** (24/7 drop-in, women + gender-diverse) | ~60 | strike | 2026-05-25 | all services remain open |

**Cause, as reported:** pressure on the province to raise agency funding so employers can raise
wages; OPSEU's framing is years of underfunding reaching a *"crisis"* point.

**Why this matters beyond Surrey Place:** the strike is concentrated in exactly the sector we
model. Three of Toronto's MCCSS-funded DS providers are simultaneously degraded, and APTUS's
school-board programs are the ones serving students — i.e. it lands on the 0–18 population too.

**Two things a verifier should note:**
1. **APTUS is a lockout, not a strike** — different mechanics, same effect on a family. Worth
   recording accurately.
2. **Broadview Village's expired TLS certificate is almost certainly a strike side-effect**
   (nobody renewing certs), not evidence of closure. Do **not** file it as a dissolution.

**Sources:** TorontoToday, *"Hundreds of community workers begin strike in Toronto"* (loaded via
`r.jina.ai`) · `https://www.surreyplace.ca/OPSEU-Strike` LOADED-OK, last update 2026-08-17 10:45 ·
`https://www.dsontario.ca/agencies/dso-toronto` LOADED-OK.

## What I could NOT settle on item 4
- Whether any of the four has since ratified / returned to work. Surrey Place's own page said
  ongoing at 2026-08-17, so the answer for Surrey Place is no. For Broadview Village, APTUS and
  Sistering I have no post-May source — `opseu.org` is behind a CAPTCHA wall to both WebFetch
  and r.jina.ai, and `torontotoday.ca` and `refdesk.ca` both 403 direct (only r.jina.ai got
  through to TorontoToday).
- No evidence found of any **permanent** closure attributable to the dispute. The permanence
  test is not met by anything in this section.

# PART F — BONUS: Toronto's Preschool Speech & Language provider set (dated 2026-05-26)

Found inside the Surrey Place resource library while sweeping item 1. This is a **complete,
dated, official enumeration of the six agencies that deliver Toronto's Preschool Speech and
Language Program** — i.e. the `childrens_treatment_centre` / early-intervention neighbourhood
of the coverage checklist. Surrey Place is the PSL lead agency for Toronto, so this list is
authoritative, not a third-party guess.

- **Source:** `https://www.surreyplace.ca/resources/preschool-speech-language-program-service-providers`
  LOADED-OK, **document date 2026-05-26**.
- **Routing rule, quoted:** *"You will be matched to a clinic that is close to where you live and
  accessible by transit."* — so a family does not pick; they are assigned by geography.

| Provider | Address | Site | Catchment as given | In inventory? |
|---|---|---|---|---|
| Lumenus Community Services | 155 McNicoll Ave, North York M2H 2C1 | lumenus.ca | North York | **yes** |
| **Macaulay Centres for Children** | 2010 Eglinton Ave W, Suite 400, York M6E 2K3 | macaulaycentres.org | York / Eglinton | **NEW** |
| **The Hanen Centre** | 110 Eglinton Ave E, Suite 601, Toronto M4P 2Y1 | hanen.org | Central Toronto | **NEW** |
| **The George Hull Centre for Children and Families** | 81 The East Mall, 2nd Fl, Suite 203, Etobicoke M8Z 5W3 | georgehullcentre.ca | Etobicoke | **NEW** |
| **Strides Toronto** | 100 Consilium Pl, Suite 600, Scarborough M1H 3E3 | stridestoronto.ca | Scarborough | **NEW** |
| Surrey Place | 2 Surrey Pl, Toronto M5S 2C2 | surreyplace.ca | Central Toronto | **yes** |

**4 new candidates**, each with a published address and a borough-level catchment, from a
document three months old. Confidence **HIGH** on existence and role; **MEDIUM** until a
verifier loads each org's own eligibility prose (the six tests still apply — do not ship on
the strength of the roster alone).

Note the interaction with Part A1: Surrey Place is the PSL **lead agency** and its Preschool
Speech and Language service is one of the named strike-disrupted programs. The other five
providers are the working fallback right now.

# PART G — BONUS: Toronto FASD diagnostic clinics (from the CAMH FASD sheet, May 2024)

FASD is squarely in-population and we appear to carry no Toronto FASD diagnostic route.
All three are Toronto-located, disability-specific, and published with contacts:

### Mothercraft — Breaking the Cycle FASD Diagnostic Clinic
- **What it is:** FASD diagnostic clinic with specialized early intervention, developmental
  assessments and tailored support plans.
- **Catchment / ages:** Toronto; **up to age 6**.
- **Contact:** 860 Richmond St. West, Suite 100, Toronto · 416-364-7373 · btcycle@mothercraft.org
- **Confidence:** MEDIUM — named on a CAMH sheet dated May 2024; own site not loaded by me.

### St. Michael's Hospital (Unity Health) — FASD Diagnostic Clinic
- **What it is:** FASD diagnostic assessments, medical consultations, ongoing care.
- **Catchment / ages:** 61 Queen St. East, 2nd Floor, Toronto; **up to age 6**. ⚠ The CAMH sheet
  records the eligibility as *"Peel Region residents with confirmed prenatal exposure"* — that
  reads like a transcription artefact for a Toronto-sited clinic and **must be checked against
  the clinic's own page before anything ships.** Flagging rather than resolving it.
- **How to apply:** healthcare-provider referral.
- **Contact:** 416-867-3655 · FASDclinic@unityhealth.to
- **Confidence:** MEDIUM — existence high, catchment prose contradictory.

### St. Joseph's Health Centre — Toronto Centre for Substance Use in Pregnancy
- **What it is:** *"Substance use, obstetric and neonatal care for people who are pregnant."*
  Prevention/upstream rather than a disability benefit; include only if the row model wants it.
- **Contact:** 30 The Queensway, Toronto · 416-530-6860
- **Confidence:** MEDIUM. Borderline scope.

Also named, province-wide not local: **FASD Ontario Online Portal** (`fasdinfotsaf.ca`) —
directory, useful as a refresh source rather than a row.

**Source:** `camh.ca/-/media/health-info-files/community-resource-sheets/fasd-resources---may-2024-pdf.pdf`
LOADED-OK via r.jina.ai, **document date May 2024** — the oldest of the CAMH sheets I opened, so
weakest currency of the three.

