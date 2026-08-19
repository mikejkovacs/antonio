# Toronto verification V3 — benefit funds · the mental-health cluster · grid-cell closure

**Verifier: V3. Date: 2026-08-19. Every item below was RE-VERIFIED LIVE today**, starting from the
sweep's evidence rather than from a fresh search. Load statuses and quotes are from fetches made on
2026-08-19 unless a line says otherwise.

**No file under `data/` was edited by this verifier.** This document is a build spec.

## Verdict summary

| item | verdict |
|---|---|
| A. SMILE Canada Accessibility Fund | **BUILD-PROGRAM — CORE** (`federal` tier, not a Toronto slice) |
| B. Holland Bloorview Family Support Fund | **BUILD-PROGRAM — Toronto SLICE** + **DEPTH-EDIT** on `loc_holland_bloorview` |
| C. Salvation Army Broadview Village | **BUILD-RESOURCE** (one resource row, four ODSP-gated streams in notes) |
| D1. Habitat Services | (not my item — in-scope confirmed; TAP gate quoted below) |
| D2. Neighbours Community Homes | **BUILD-RESOURCE** — in scope, via The Access Point's own gate |
| D3. LOFT Community Services | **BUILD-RESOURCE** — in scope on its OWN prose |
| D3b. The Access Point | **BUILD-RESOURCE** (`intake_routing`) — the settling source for the whole cluster |
| D4. A-Way Express | **REJECT + reason** (scope: no functional-impairment gate) — recorded, not dropped |
| D5. Fresh Start Cleaning and Maintenance | **REJECT + reason** (scope: same) — recorded, not dropped |
| E. Grid cells | 9 **DISPOSITION-LINEs** specified · 2 **OPEN-CELLs** named · 18 already closed in `data/` |
| F. respite_provider | **DISPOSITION-LINE** (below, verbatim) + **DEPTH-EDIT** on `loc_surrey_place` |

**Counts: 5 BUILD (1 core program, 1 slice program, 3 resources) · 2 DEPTH-EDIT · 2 REJECT ·
9 DISPOSITION-LINE · 2 OPEN-CELL · 0 PHONE.**

---

# A. SMILE Canada — Accessibility Fund

**VERDICT: BUILD-PROGRAM, CORE (province-wide-and-beyond). Not a Toronto slice row.**

## The tier answer, which was the question asked

**SMILE Canada is CANADA-WIDE, stated in its own eligibility prose, so this is a core row.**
From `https://www.smilecan.org/become-a-smile-family` (LOADED-OK 200, 2026-08-19):

> "SMILE Canada supports children and youth with disabilities, along with their families, **across
> Canada**. To register, the child must: 1. Have a disability and/or long-term health condition (no
> formal diagnosis required), 2. Be under 30 years old, and **3. Live in Canada.**"

There is no geographic catchment on the Accessibility Fund page itself; the org-level registration
gate is the catchment, and it is national.

**Field: `jurisdiction` = `federal`.** This follows the exact precedent set by the 2026-08 charity
batch: `prog_pc_childrens_charity` (President's Choice Children's Charity) and `prog_shine_foundation`
are both national charities coded `federal` with `serves_municipalities` empty. Ontario-only charities
in the same batch (`prog_jennifer_ashleigh`, `prog_variety_ontario`, `prog_easterseals_on_equipment`)
were coded `provincial_on`. SMILE is the first class, not the second.

⚠ **This makes it a CORE row, so it changes every user's cached prefix.** Gate scope per
[[store-only-vs-served-gate]]: new rows in core → full golden gate, not the narrow one. It should be
batched with any other core-tier work in this build (notably the deferred `prog_odsp_employment` edit
from dossier §2c), not shipped alone.

## Six tests

1. **Independently verifiable entity** — PASS. Registered charity **CRA no. 846663623 RR 0001**
   (published in the site footer); carried as a 211 Central record `/record/…` found by the 211
   modality; independently named on the Holland Bloorview ASD resource guide.
2. **Every URL live** — PASS, all loaded 2026-08-19:
   `https://www.smilecan.org/` 200 · `https://www.smilecan.org/accessibility-fund` 200 ·
   `https://www.smilecan.org/become-a-smile-family` 200 · `https://www.smilecan.org/contact-us` 200.
   ⚠ `https://www.smilecan.org/service-navigation` returns **404** — do not store it.
3. **Documented catchment** — PASS: "across Canada" / "Live in Canada" (quoted above). Office is
   Scarborough. **The Hospital Support Program is a different, narrower thing** and names its sites:
   "We currently serve families at SickKids, Holland Bloorview, and are working to expand our support
   to London Children's Hospital." Do not merge the two.
4. **In-population service match** — PASS, quoted eligibility, not a title inference:
   > "The Accessibility Fund assists families with costs associated with the child and/or youth's
   > disability such as therapies, adaptive equipment and respite services. To access the program,
   > families must be registered with SMILE Canada, be 30 years of age or younger and be in financial
   > need."
   > "In order to be eligible for the SMILE Accessibility Fund, children and/or youth must be:
   > a) **Registered with SMILE Canada (A needs assessment must be on file with SMILE).**
   > b) **30 years of age or younger.** c) **In financial need — as determined by a total combined
   > annual household income of $70,000 or under** *Exception to income will only be considered if a
   > family is applying for more than one child that qualifies under our guidelines"
5. **Verifiable contact** — PASS: **2075 Kennedy Rd, Unit 709, Scarborough ON M1T 3V3 ·
   1-888-959-8344 · Info@smilecan.org** (footer of every page fetched).
6. **Evidence of current operation** — PASS: "SMILE Canada gratefully recognizes the generous support
   of Islamic Relief Canada for helping make our **2025/26 Accessibility Fund** possible."
   ⚠ **Internal staleness confirmed still live today:** the covered-items FAQ on the same page still
   reads "The following items are eligible to be covered by the **2024** SMILE Accessibility Fund."
   The funder credit is 2025/26 and the item list is labelled 2024. Ship the item list with that
   caveat, or ship the categories without the year.

## Field-ready facts

- `program_id`: `prog_smile_accessibility_fund`
- `name`: SMILE Canada Accessibility Fund · `short_name`: SMILE Accessibility Fund
- `jurisdiction`: `federal` · `serves_municipalities`: (empty) · `administering_tier`: (empty)
- `administering_body`: SMILE Canada — Support Services
- `program_type`: `reimbursement_funding` · `acquisition_model`: `discretionary_allocation`
- `age_min` 0 · `age_max` **30** (note: exceeds V1's ≤65 bound harmlessly; it is a child/youth fund)
- `is_means_tested` true · `means_tested_on` `family` · threshold **$70,000 combined annual household
  income or under**, with the published multi-child exception
- `eligible_diagnosis_categories`: `any` — the org gate is "a disability and/or long-term health
  condition (**no formal diagnosis required**)", which is itself worth serving: it is one of the very
  few funds in the landscape that does not require a diagnosis.
- **Gateway/precondition worth carrying as the trap it is:** you cannot apply to the fund directly.
  You must first register as a SMILE family AND **have a needs assessment on file**. Published
  timeline for that: a Service Navigator "reaches out to the family to schedule a needs assessment
  typically at the **4–8 week period** after the intake form was submitted", then a care plan, then
  enrolment "within 2 weeks". A family that needs money this month cannot use this fund this month.
- **Priority-group caveat — carry it, do not hide it, and do not overstate it:**
  > "Our priority is to support families from specific ethno-cultural backgrounds who need help
  > navigating services in Urdu, Arabic, Farsi, Dari, or Somali. Requests from families outside these
  > priority groups are **reviewed individually, based on our capacity and operational needs**."
  This is a priority, not an exclusion. Intake forms are published in English, Arabic, Somali, Farsi.
- Covered (verbatim): therapeutic activities (SLP, behavioural, OT, PT, aquatic, music), counselling
  and mental-health services for the child/youth, respite services, parent coaching, assistive
  technology and adaptive equipment (wheelchairs, walkers, standers, bath seats, hospital beds and
  mattresses, ceiling track/lifts).
- NOT covered (verbatim, and this list is the useful half): non-adaptive strollers · **iPads (with or
  without doctor recommendation) or any other electronic devices** · medications, dental care or
  prescription glasses · household items · food and drink · **accessibility vehicles and
  modifications** · tutoring and educational classes.
- **`typical_annual_value_low/high`: LEAVE EMPTY.** No per-family cap is published anywhere on the
  site. Do not infer one.
- URLs: overview/eligibility/amount → `https://www.smilecan.org/accessibility-fund`;
  apply/gateway → `https://www.smilecan.org/become-a-smile-family`; contact →
  `https://www.smilecan.org/contact-us`
- `last_verified_date` 2026-08-19 · `confidence` **high**

---

# B. Holland Bloorview Family Support Fund

**VERDICT: BUILD-PROGRAM, Toronto SLICE + DEPTH-EDIT on `loc_holland_bloorview`.**

## Catchment — the question asked, answered precisely

**The catchment is not geographic. It is clinical: being a Holland Bloorview client receiving an
OHIP-covered clinical service.** Verbatim from the live page (2026-08-19):

> "A child under the age of 19 who is receiving clinical care and/or therapy through an OHIP-covered
> service at Holland Bloorview. **Please note that if your child only uses fee-for-service programs
> such as aquatics, dental, or Spiral Garden camp they are not eligible for the Family Support Fund.
> The fee-for-service programs are not clinical services.** … **Accessing care through Holland
> Bloorview after the age of 19 does not qualify your child for this fund.**"

Holland Bloorview is already carried as `loc_holland_bloorview` with
`service_system_region = "Toronto (GTA-wide referral)"`. **Tier: Toronto slice**, exactly as Halton
shipped `prog_erinoak_family_support_fund` (`local_on`, the CTC's own municipalities) — the same
class of row, the same reasoning. Write `serves_municipalities = Toronto` and put the GTA-wide
referral reality in `notes`, because the row must not tell a Peel family they are ineligible when the
actual gate is "are you a client".

## Current-year intake — CONFIRMED OPEN

> "The application submission period runs from **April 1, 2026, to March 31, 2027, or until funds run
> out. Should funds run out before the submission deadline, your application might be declined.**"

The application form link is annotated "**(last updated April 2026)**". Site footer: "Copyright ©
Holland Bloorview Kids Rehabilitation Hospital. **2026**."

⚠ **Phrase this true in both windows.** Today (2026-08-19) the window is OPEN and mid-cycle. Write it
as "the 2026-27 cycle runs 1 April 2026 – 31 March 2027, **or until the fund is exhausted**" rather
than "applications are open", so the sentence stays true if funds run out in February. Refresh
trigger: **April 2027**, when the next cycle's dates and caps publish.

## Six tests

1. **Independently verifiable entity** — PASS. Found via the Holland Bloorview ASD resource guide by
   the snowball modality; the host organisation is already carried and independently verified.
2. **Every URL live** — PASS. `https://www.hollandbloorview.ca/our-services/family-workshops-resources/holland-bloorview-family-support-fund`
   → 200 (301s to the apex `hollandbloorview.ca`, same path). Store the apex form.
3. **Documented catchment** — PASS (clinical gate quoted above; hospital address 150 Kilgour Road,
   Toronto ON M4G 1R8).
4. **In-population service match** — PASS. Quoted eligibility; the population is a children's
   rehabilitation hospital's clinical caseload.
5. **Verifiable contact** — PASS: **416-425-6220 ext. 6303** · **fsfdoc@hollandbloorview.ca**
   (both published on the page).
6. **Evidence of current operation** — PASS (dated 2026-27 cycle, April-2026 form, 2026 footer).

## Field-ready facts

- `program_id`: `prog_hb_family_support_fund` · `name`: Holland Bloorview Family Support Fund
- `jurisdiction` `local_on` · `serves_municipalities` `Toronto` · `administering_tier` — leave blank
  or `ctc`; `administering_body`: Holland Bloorview Kids Rehabilitation Hospital
- `program_type` `reimbursement_funding` · `acquisition_model` `discretionary_allocation`
- `age_min` 0 · `age_max` **18** (the prose is "under the age of 19")
- `is_means_tested` true · `means_tested_on` `family_need` — no dollar threshold is published;
  "Funding decisions are based on **financial need**, and impact of potential funding awarded on
  client safety, client wellness and family wellness."
- **Caps, verbatim:** total **$1,000 per fiscal year** across all categories. Equipment $1,000/yr max
  (**"Families may request up to $1,500 for a single piece of equipment that is billed on one
  invoice"**) · Respite $750/yr · Recreation activities $500/yr · Medication $500/yr.
- **The mechanic families get wrong, and it is the best thing in this row —**
  > "the total amount **requested** across all applications may not exceed $1,000 per year. When
  > reviewing additional applications, the Family Support Fund considers **the total amount previously
  > requested, not the amount approved or funded**. Example: A family submits an application
  > requesting $800 for equipment. Even if only $300 is approved, the full $800 request counts towards
  > their annual requested limit of $1,000."
  Combined with "**Due to the high volume of applications to the fund, full funding is not
  guaranteed. For most families, a portion of the requested amount will be approved**", the operational
  advice is: **ask for what you need, not for the maximum** — an inflated ask burns the annual limit.
- Deadlines: apply **no more than six months before** an item is needed; **three months from approval
  to use the funds**; decisions "typically… within one to four weeks"; money "within eight weeks of
  the date the application is received".
- Required with every application: a **Letter of Support** from a member of the care team detailing
  the need, plus a **cost estimate/invoice or receipt** from the vendor. Respite via a non-agency
  worker needs the published **support worker invoice claim form**. Medication needs the prescription.
  Equipment: "If you are eligible for insurance, please also provide a document indicating the
  outstanding balance."
- Who may submit: the client · a parent/legal guardian/caregiver · a member of the clinical care team
  including **community care clinicians** (with consent).
- **Once approved, nothing can be changed** — "we cannot make any changes… you can contact us at
  fsfdoc@hollandbloorview.ca to withdraw your application and re-apply."
- Application languages: Arabic, Chinese, English, Spanish, Tamil, Urdu; interpreters on request.
- `action_url` / `apply_url`: the page's "Application Form" button (a REDCap survey). **Store the
  hospital page, not the raw REDCap survey URL** — the survey token in the sweep's note
  (`redcap.hollandbloorview.ca/surveys/?s=37EECD38YXXFHLWR`) is exactly the kind of link that rotates
  between cycles.
- `last_verified_date` 2026-08-19 · `confidence` **high**

## DEPTH-EDIT on `loc_holland_bloorview`

Add to `administers_programs`: `prog_hb_family_support_fund`. Add to `notes` the fee-for-service
exclusion in one sentence, because it is a live failure moment: a family whose child does Spiral
Garden camp or hospital aquatics believes they are "a Holland Bloorview family" and they are not
eligible. Also refresh `last_verified_date` (currently 2026-06-03) — the org page loaded today.

---

# C. The Salvation Army Broadview Village

**VERDICT: BUILD-RESOURCE — one `local_resources` row. NOT four program rows.**

## The org identification, precisely

The org is **The Salvation Army Broadview Village**, a Ministry Unit of The Salvation Army —
`https://broadviewvillage.ca/` (the `www.` form redirects to the apex). **Charitable Registration
10795 1618 RR0014.** Main campus 1132 Broadview Avenue, Toronto ON M4K 2S5, 416-425-1052. It is NOT
"The Broadview". Booth Supportive Services is a page inside Broadview Village's own menu, not a
separate entity — treat "Salvation Army Booth Centre" (which is how the 2021 DSO list names it) as
**absorbed into Broadview Village**.

## ⚠ The item that MOVED on verification — the scope framing was wrong

`notes/w0p2_pool/README.md` §1 says the four ODSP-gated streams quote "a diagnosis from a medical
practitioner or clinical psychologist, plus, for its residential/SIL/respite/CEPE lines, 'over 18 and
receiving ODSP'". **That conflates two different eligibility ladders.** Read live from
`https://broadviewvillage.ca/admission-information/` today, Broadview publishes two disjoint gates:

**The DEVELOPMENTAL-DISABILITY ladder — the four ODSP-gated streams, verbatim:**
> **Residential & SIL Supports** — "Individuals eligible for admission: ◾ **Have a developmental
> disability** ◾ **Are over 18 years old and receiving ODSP**. Funded Vacancies – Application for
> admission must be made through the DSO process"
> **Respite Supports** — "Individuals eligible for admission: ◾ Have a developmental disability
> ◾ Are over 18 years old and receiving ODSP. Application for **Fee for Service** admission is made by
> calling the Sr. Day Program Manager…"
> **Community Engagement and Pre-Employment (CEPE) Program** — "Individuals eligible for admission:
> ◾ Have a developmental disability ◾ Are over 18 years old and receiving ODSP. Application for
> **Fee for Service** admission is made by calling…"

**The MENTAL-HEALTH ladder — a different set of streams, verbatim:**
> **Booth Supportive Services** — "◾ **Have a mental health diagnosis provided by a medical
> practitioner or a clinical psychologist.** For the Concurrent Disorders Supportive Housing Program
> (CDSH), must have Mental Health diagnosis and struggling with Addictions ◾ Have experienced
> homelessness and have recently been housed, or you are in the process of being housed ◾ Be willing
> to work with a Caseworker / Counsellor… ◾ Are 18 years of age or older"
> **TEP** and **P.L.U.S.** — "◾ Have a mental health diagnosis provided by a medical practitioner or
> a clinical psychologist. ◾ Are 18 years of age or older"
> **Affirmative Business** — "Eligible for people who are referred by one of Broadview Village's Day
> Support Programs and who are job ready and want to do light assembly packaging work. Are 18 years
> of age or older"

**Consequence for the build: the four ODSP-gated streams never depended on the serious-mental-illness
scope ruling at all.** They are developmental-disability streams and are in scope under
`dx_developmental_disability` on their own. The scope ruling is what admits Booth/CDSH, TEP and
P.L.U.S. — and those quote *"a mental health diagnosis provided by a medical practitioner or a
clinical psychologist"*, which is a **diagnosis** gate, not a **functional-impairment** gate.
Booth/CDSH adds a homelessness gate on top, which does establish severity. TEP and P.L.U.S. do not.

**Verdict on the mental-health ladder specifically: carry it in notes, do not build it as programme
rows.** TEP/P.L.U.S. eligibility ("have a mental health diagnosis… are 18 or older") does not meet the
`dx_severe_mental_illness` bar as our own model defines it ("substantial functional impairment in work
and self-care… distinct from common mental health conditions in functional severity"). Booth/CDSH
does, via the homelessness condition. Rather than ship one stream and drop three from the same org,
ship **one resource row that describes the two ladders accurately**, which is also what a caregiver
actually needs: "this agency serves both, and the door you use depends on which one you have."

## Six tests

1. **Independently verifiable entity** — PASS. Salvation Army ministry unit; 211 Central records for
   residential `/record/78271848/` and Booth `/record/97671915/`; a linked
   **`Letter-of-Compliance-for-Salvation-Army-Toronto_February-28-2025.pdf`** labelled "Compliance
   Letter 2025" — an MCCSS compliance review, i.e. third-party evidence of a funded operation.
2. **Every URL live** — PASS **with a real defect, re-confirmed today:**
   `https://broadviewvillage.ca/admission-information/` returns 200 **only with certificate
   validation disabled**. Plain `curl` fails with `SSL certificate problem: certificate has expired`.
   **The certificate read live 2026-08-19: `notBefore = Mar 20 2026`, `notAfter = Jun 18 2026`
   — expired 62 days ago and not renewed.** A caregiver in Chrome, Safari or Edge hits a full-page
   "Your connection is not private" interstitial and must click through a warning.
   **Carry this in the row's notes.** It is not a link-rot false negative (see
   [[url-freshness-bot-block-false-negatives]]) — the site is fully live; the cert is genuinely dead.
3. **Documented catchment** — PASS: "The Salvation Army Broadview Village supports people with a
   developmental disability in established communities within the **Greater Toronto Area**."
   Four campuses published: Main 1132 Broadview Ave Toronto · Railside 150 Railside Rd North York ·
   Tycos 150 Tycos Dr North York · **Glencairn 998614 Mulmur–Tosorontio Town Line, Glencairn ON
   L0M 1K0** — well outside the GTA, which is worth a note, not a catchment change.
4. **In-population service match** — PASS, quoted at length above.
5. **Verifiable contact** — PASS: **416-425-1052** · 1132 Broadview Avenue, Toronto ON M4K 2S5 ·
   named referral contact **Sr. Day Program Manager Séamus Harraher, 416-693-2116 ext. 214,
   seamus.harraher@salvationarmy.ca** for Booth/TEP/P.L.U.S./Affirmative Business, and
   **416-425-1052 ext. 277** for Respite and CEPE fee-for-service. Both numbers published for the same
   person on different programme lines; carry both as published.
6. **Evidence of current operation** — **PASS, but MIXED and the mix must ship.** Footer "Copyright ©
   **2026**"; careers page live; MCCSS compliance letter through **2025-02-28**. Against that: the
   site's own service-status channel, **"Update Notices", has its latest update dated 1 March 2023**
   and its content is entirely COVID-era; the Housing and Residential page still opens with COVID
   framing ("a temporary suspension of some of our supports and a gradual reopening of others"); the
   "What's New" page renders empty.

## ⚠ The strike question — UNRESOLVED, and it must not be resolved from the web

The 211 record carries "Services may be affected by OPSEU strike action as of May 23, 2026". The
sweep searched nine pages of the org's own 270 KB site for *strike · OPSEU · labour · job action ·
disruption · picket · work stoppage · union* and got **zero matches**. That is **not** a refutation:
the org's own service-status channel has not been updated since March 2023, so it would not carry a
May 2026 notice either way. **→ PHONE LEDGER: call 416-425-1052 and ask whether residential and day
supports are running normally.** Until then the row ships without any strike claim in either
direction. Do not write "no strike"; do not write "on strike".

## Field-ready facts

- `resource_id`: `loc_broadview_village` · `name`: The Salvation Army Broadview Village
- `resource_type` `service_provider` · `jurisdiction` `local_on` · `serves_municipalities` `Toronto`
  (notes: published catchment is "Greater Toronto Area"; a Glencairn campus sits outside it)
- `parent_org`: The Salvation Army · `address` 1132 Broadview Avenue, Toronto ON M4K 2S5 ·
  `phone` 416-425-1052
- `overview_url` `https://broadviewvillage.ca/` · `intake_url`
  `https://broadviewvillage.ca/admission-information/`
- What it runs, for the notes field: **14 residential homes** ("With 14 Homes (and growing!)"),
  **two SIL sites** ("ideal for adults with an intellectual disability that require minimal and
  individualized support… Staff supports are usually minimal **4-6 hours a week**"), **BVEP** day
  programme at two sites ("also offers **After Hours Respite and Summer Respite**"; "As resources are
  available, and pending community needs/enrollment, BVEP offers Saturday programs as well"),
  **CEPE** (12-week pre-employment), **TEP**, **P.L.U.S.**, **Affirmative Business**, **Booth
  Supportive Services / CDSH**, **SPARC** spiritual care.
- **The hard gate to lead with:** funded residential/SIL vacancies go **through the DSO process**;
  respite and CEPE are also available **fee-for-service by phone**, which is the door families miss.
  And **"over 18 and receiving ODSP"** excludes an adult with a developmental disability who is not
  on ODSP — an easy-to-miss, materially narrowing condition.
- **No price is published for any programme.** Do not invent one; fee-for-service is quote-by-phone.
- `last_verified_date` 2026-08-19 · `confidence` **medium-high** (high on eligibility and contact;
  the stale Update Notices channel and the unresolved strike question cap it)

---

# D. The rest of the mental-health cluster

## The settling source nobody had read: The Access Point publishes the gate

Habitat, Neighbours and LOFT's Toronto supportive housing are all reached through **The Access Point**
(the Toronto Mental Health and Addictions Access Point), and the sweep flagged that our project does
not carry it. Its **live programme brochure**, `theaccesspoint.ca/wp-content/uploads/2025/04/
Access-Point-Program-Brochure.pdf` (fetched via r.jina.ai 2026-08-19, Published Time
**Mon, 14 Apr 2025**, InDesign source `LOFT_AccessPointBrochure_Final.indd`), publishes the eligibility
for each service type. Verbatim:

> **Mental Health Supportive Housing** — "These programs offer a variety of unit types including
> boarding homes, shared houses and independent apartments. Various levels of support are available:
> occasional support, daily support and 24 hour support onsite. Applicants must be:
> • **16 years or older** • **Living with serious and persistent mental health concerns**"
> **Intensive Case Management (ICM)** — "One-on-one support for people living with **severe and
> persistent mental health concerns** who are: • 16 years or older • **living within the Access Point
> boundaries (Port Union Rd. to Highway 427, Lake Ontario to Steeles Ave.)**"
> **Assertive Community Treatment Teams (ACTT)** — "Applicants must: • Be 16 years or older • **Have a
> specific diagnosis with a priority for those experiencing psychosis** • **Have a history of
> hospitalization for mental health concerns – supporting hospital records are required**"

**"Serious and persistent" / "severe and persistent" is the functional-severity language our
`dx_severe_mental_illness` definition asks for**, and it is published by the body that actually
adjudicates eligibility for all three agencies. That settles the cluster from a source, not from
judgment — which is what the scope question asked for.

**→ BUILD-RESOURCE: `loc_the_access_point`, `resource_type = intake_routing`.** This is the higher-
value row than any single agency: it is the door a Toronto caregiver cannot bypass, and none of the
50+ partner agencies can be applied to directly. Facts: **145 Front St East, Unit 301, Toronto ON
M5A 1E3 · 416-640-1934 · 1-888-640-1934 · info@theaccesspoint.ca · Mon–Fri 9am–5pm ·
`https://theaccesspoint.ca/`** · self-referral accepted ("You can apply to The Access Point yourself,
or have a professional refer you") · **free** ("there are no fees for any of the support services") ·
service also available in French · **lead agency is LOFT Community Services** · six service types ·
partner list published at `/partners/` (LOADED-OK, 60+ agencies incl. CAMH, CMHA Toronto, Cota,
Fred Victor, Habitat, LOFT, Lumenus, Neighbours, PARC, Reena–Chai Tikvah, WoodGreen, YWCA Toronto).
⚠ **Two honest warnings to carry:** "We cannot offer immediate services", intake assessment "may take
several weeks due to the volume", and from the site's own data page — **"In Toronto, more than 14,000
people are currently on the waitlist for supportive housing."** A row that offers this without the
waitlist number would be the polished-but-uncertain answer, not the reliable one.

## D2. Neighbours Community Homes — **BUILD-RESOURCE, IN SCOPE**

**In-scope on the eligibility that actually governs it (The Access Point's), which its own page
points to.** Its own prose is weaker and would not clear the bar alone — that is the honest reading.

Own eligibility, verbatim from `https://neighbours.org/supportive/` (LOADED-OK 200, 2026-08-19):
> "**People living with mental illness may qualify for supportive housing.** You must also meet these
> requirements: You are a Canadian citizen, have landed status, or are a refugee claimant. **You are
> 16 years of age or older.** You do not owe rent to any other non-profit housing authority or are
> repaying if you do. You do not own a house, or if you do, you have agreed to sell it within six
> months of moving into Neighbours Community Homes. **You are able to live on your own or with support
> from family, friends or other social agencies.**"
And on the route:
> "Applications are managed through **The Access Point**. They maintain a centralized waitlist for
> supportive housing providers in Toronto."
And on the population:
> "For nearly 50 years, Neighbours has been providing supportive housing to individuals managing
> **mental health and and substance use challenges**." *(the doubled "and" is in the source)*

**Verdict logic:** "people living with mental illness" on its own is a diagnosis-level gate, not a
functional-impairment one. But Neighbours does not adjudicate its own intake — The Access Point does,
against "serious and persistent mental health concerns". **IN, on the adjudicating body's gate.**
Write the row so the served answer quotes The Access Point's criterion, not Neighbours' looser one.

Six tests: **entity** — charitable registration **12310 9845 RR0001**, listed as a partner on The
Access Point's own partners page (independent source). **URLs** — `https://neighbours.org/` 200,
`https://neighbours.org/supportive/` 200. **Catchment** — "**more than 50 professionally managed
properties in Canada's largest city**"; 805 Bloor St W. **Population** — quoted above. **Contact** —
**416-703-9266 · 805 Bloor St W, Toronto**. **Currency** — 211 record updated 2026-04-19; live
featured project "**We have started construction on The Queensway**… 38 modern and comfortable
supportive units"; site footer reads "©2025", one year stale, so lean on the 211 date and the project.

⚠ **Naming fact worth carrying, found on A-Way's own history page:** Neighbours Community Homes was
formerly **Houselink Community Homes** ("1985: Community members at Progress Place and **Houselink
Community Homes (now Neighbours Community Homes)**"). Put *Houselink* in `short_name` or notes for the
same reason Griffin was kept on `loc_lumenus_griffin`: families and clinicians will say Houselink for
years. Rent is **geared to income**.

`resource_id` `loc_neighbours_community_homes` · `service_provider` · `local_on` · Toronto ·
`last_verified_date` 2026-08-19 · confidence **high**.

## D3. LOFT Community Services — **BUILD-RESOURCE, IN SCOPE ON ITS OWN PROSE**

This is the one in the cluster that clears the bar without borrowing The Access Point's gate.
Verbatim from `https://loftcs.org/housing/`:
> **High Support** — "We offer a higher level of support to individuals whose **serious mental health
> issues or other complex challenges prevent them from living independently**."
> **Intermediate Support** — "For clients who have **less severe challenges or are more stable on
> their recovery journey**, we offer housing with supports on a weekly basis."
> "We provide a recovery-based model of supportive housing for people living with **complex mental
> health and/or addiction challenges in over 30 residential locations**. In addition, we have a
> partnership with **Toronto Community Housing (TCH)** and Simcoe County Housing (SCH) to provide
> supports so clients can continue to live in TCH or SCH locations."
And from `https://loftcs.org/`:
> "LOFT provides mental health services, addictions support, and supportive housing for **youth,
> adults, and seniors in Ontario**… We offer one-on-one and group support services for **individuals
> 16+** struggling with mental health, addiction, and/or homelessness."

"**prevent them from living independently**" is functional impairment stated by the source. **IN.**

⚠ **Tooling note for the next verifier: `loftcs.org` sits behind a Cloudflare bot challenge.** Plain
`curl` returns **403**, and **r.jina.ai also fails** ("Just a moment… security verification"). It
loads fine in a real browser — I read it through Chrome. Per
[[url-freshness-bot-block-false-negatives]] this is a bot block, not link rot; do not record LOFT's
site as dead, and do not waste a fetch budget on it. Also: `/what-we-do/`, `/housing-services/` and
`/support-services/` all render LOFT's own 404 page — the real paths are **`/housing/`** and
**`/services/`**.

Six tests: **entity** — charitable business number **13058 6605 RR0001** (published in The Access
Point brochure, an independent host); lead agency of The Access Point. **URLs** — `https://loftcs.org/`
and `https://loftcs.org/housing/` both loaded in-browser 2026-08-19. **Catchment** — "in Ontario";
operationally **Toronto, York Region, and Simcoe/Muskoka**, with the access route differing by region:
"Our services can be accessed through a referral system, **based on location**. If you are in Toronto
or York Region, apply using the buttons below… **Our Simcoe/Muskoka Region services are available by
referral only through our hospital and shelter partners.**" **Population** — quoted above.
**Contact** — head office **15 Toronto Street, 9th Floor, Toronto ON M5C 2E3 · 416-979-1994**.
**Currency** — the April-2025 brochure, live "Stories of Transformation" posts, an active newsletter
signup naming the current address.

`resource_id` `loc_loft_community_services` · `service_provider` · `local_on` ·
`serves_municipalities` **Toronto** for the V1 slice, with a note that LOFT also delivers in York and
Simcoe/Muskoka — **flag for W0 Part 2's York and Simcoe passes so it is not re-discovered from
scratch there.** `last_verified_date` 2026-08-19 · confidence **high**.

## D4. A-Way Express — **REJECT on scope. Recorded, not dropped.**

**It is real, live and current.** `https://www.awayexpress.ca/` 200; "© **2026** A-Way Express";
milestone "**2026**: A-Way launches Shopify Delivery App"; 2168 Danforth Avenue, Toronto ON M4C 1K3 ·
**416-424-2266** · orders@awayexpress.ca; "**Funded by the Ontario Ministry of Health since
inception**"; "A-Way employs **45 people with lived experience each year**"; "2006: A-Way becomes lead
**Consumer-Survivor Initiative** of the Toronto Central LHIN".

**But its own eligibility prose is an equal-opportunity statement, not a gate**
(`https://www.awayexpress.ca/jobs`, verbatim):
> "A-Way is an equal opportunity employer and **encourages applications from people with lived
> experience of mental illness, disabilities, and other under-represented groups**. Accommodations are
> available on request for candidates taking part in all aspects of the selection process."

"Encourages applications from" is not "requires". Nothing on the site conditions access on functional
impairment; the phrase "people with serious mental illness usually face unemployment rates of 70-90%"
appears in *contextual* prose about why the model exists, not in eligibility. Under scope question 1
as ruled — "does this **programme's own eligibility** require functional impairment at that level?" —
the answer is no. **REJECT.** Also note `https://www.awayexpress.ca/jobs` currently reads "**No job
opportunities at this time. Please check again.**" and `/prep-employment-services` **404s** while the
nav still links to it.

⚠ **Flagged to the owner as a check, not closed silently** — the same treatment the sweep gave the
Chai Lifeline cluster. A-Way and Fresh Start are MOH-funded consumer/survivor supported-employment
initiatives; they are excluded on the *wording* of their eligibility, not on quality or relevance.
If the scope rule is ever widened to "funded specifically to serve people with serious mental
illness", both come straight back in and the evidence is here.

## D5. Fresh Start Cleaning and Maintenance — **REJECT on scope. Recorded, not dropped.**

Also real and live: `https://freshstartclean.com/` 200; legal entity **Cross-Toronto Community
Development Corporation operating as Fresh Start Cleaning and Maintenance**; **3345 Dundas Street
West, Toronto ON M6P 2A6 · 416-504-4262**; funder "**Ontario Health**, formerly the Toronto Central
Local Health Integration Network"; signed MSAA and a 2024 MSAA extension letter published on site.

Own eligibility, verbatim (`https://freshstartclean.com/employment/`):
> "Fresh Start **strictly hires individuals who are personally dealing with mental health issues**.
> While the applicant can be struggling with dual disabilities, such as physical or learning
> disabilities, and/or addiction, **they must also be dealing with one that falls under mental
> health**."

This IS a hard gate — but the gate is "mental health issues", with no severity or functional-impairment
qualifier. Under the scope ruling that is a general mental-health hook, which stays out. **REJECT**,
with the same owner flag as D4.

⚠ **One thing here is NOT an employment programme and deserves its own look in a later pass:** Fresh
Start's **Extreme Cleaning Program**, described in its own words as "**The City of Toronto directly
funds Fresh Start's Extreme Cleaning Program; a service offering residents of Metropolitan Toronto
'West of Yonge Street' cleaning, bedbug spraying preparation and de-hoarding services for those who
face imminent eviction from their household based on the lack of cleanliness or fire risk present in
their homes**." That is a family-facing, City-funded eviction-prevention service. It carries **no
disability gate in its published eligibility**, so under the standing rule it is **routing knowledge,
not a row** — but it is the correct answer to a hoarding-related eviction question in west Toronto and
should be recorded in the pool rather than lost. Note the geographic asymmetry: **west of Yonge only.**

---

# E. Grid-cell closure for Toronto — what the build session must not forget

Method: the 28-cell list in `notes/w0p2_pool/00_inventory_at_sweep.md`, crossed against the 13 Toronto
programmes and 24 Toronto resources actually present in `data/` (re-read today), against
`notes/coverage_grid_dispositions.csv` (which today contains **exactly one** Toronto line), and
against the sweep pool's own settling evidence.

**`notes/coverage_grid_dispositions.csv` currently has 1 Toronto row (`home_accessibility_repair`).
Halton has 28. Toronto's grid is 1/28 recorded, not 9/28 — the dossier's "coverage cells settled"
list is a claim in prose that has not been written to the file.** Writing those lines is a
build-session deliverable in its own right, independent of any new row.

**The 28 cells account for exactly: 18 already closed in `data/` (E.1) + 8 that need a line and, in
six cases, a row built first (E.2) + 2 genuinely open (E.3).**

## E.1 — the 18 cells already closed in `data/` — they need only a CSV line

**17 cells are genuinely covered by a shipped row, and one (`home_accessibility_repair`) is an
absence whose line is already written.** They lack only the routine CSV line. Ship the lines; do not
re-hunt these cells. (`discretionary_health_benefits` is covered but its line carries a depth gap —
the full text is E.2 #8.)

| cell | carried row(s) |
|---|---|
| `housing_stability_fund` | `prog_toronto_housing_stabilization_fund` |
| `property_tax_relief_disability` | `prog_toronto_property_tax_relief` |
| `cohb_local_admin` | `prog_toronto_cohb` |
| `rgi_housing_registry` | `prog_toronto_access_to_housing` |
| `specialized_transit` | `prog_ttc_wheel_trans` |
| `support_person_transit_card` | `prog_ttc_support_person_card` |
| `low_income_transit_fare` | `prog_toronto_fair_pass` |
| `recreation_fee_subsidy` | `prog_toronto_welcome_policy` |
| `adapted_inclusive_recreation` | `prog_toronto_adapted_inclusive_rec` |
| `public_health_dental` | `prog_toronto_public_health_dental` |
| `dso_office` | `loc_dso_toronto` |
| `passport_agency` | `loc_family_service_toronto` |
| `childrens_treatment_centre` | `loc_holland_bloorview` (+ `loc_surrey_place`) |
| `cmsm_social_services_office` | `loc_toronto_employment_social_services` |
| `community_legal_clinic` | six clinic rows (gap noted: ARCH not carried) |
| `developmental_services_agency` | `loc_community_living_toronto` + 9 others |
| `home_accessibility_repair` | **already written to the CSV** ✅ |
| `discretionary_health_benefits` | `prog_toronto_hardship_fund` + `prog_toronto_tess_medical_items` |

## E.2 — DISPOSITION-LINEs to write, with the settling evidence already in hand

The exact lines follow. **Column order is `area,cell,disposition,row_ids,source,date,note`.** Where a
line names a `row_id` that does not exist yet, write the line **after** that row ships, in the same
commit — a disposition pointing at a nonexistent id is worse than no line.

**1. `snow_or_yard_assistance` — VERIFIED ABSENCE (dossier §3.3).**
```
toronto,snow_or_yard_assistance,verified-absence,,https://www.toronto.ca/services-payments/streets-parking-transportation/snow-and-ice/,2026-08-19,"No separate disability/senior snow-clearing assistance programme. The City replaced it with universal citywide clearing: the page (mod. 2026-07-16) states the service is delivered '...without the need for a separate assistance program', with ~98% of sidewalks cleared by City operations. NOTE the sweep's 211-index finder explicitly REFUSED to call this an absence off its own queries (16 snow-removal and 9 yard-maintenance records, seniors-framed) — the absence rests on the City's own wording, not on the index. Contrast Halton, where all four municipalities run a per-municipality windrow programme with a disability stream; 'your municipality clears your driveway if you have a disability' is wrong in Toronto specifically, and for a better reason than usual."
```
⚠ Re-verify the toronto.ca URL and the "without the need for a separate assistance program" sentence
at build time — I did not re-fetch that page today (out of my item scope); the quote is the sweep's,
dated 2026-07-16.

**2. `smartstart_or_child_access` — settled on Surrey Place.** The sweep's own confidence note says
the "Toronto-Hub-is-Surrey-Place" mapping "came from search synthesis rather than a Surrey Place page
I loaded myself. **Verifier should confirm on surreyplace.ca.**" **That confirmation has not been
done** — not by me (out of item scope) and not by anyone else in the pool. **Do not write this line
until one page on surreyplace.ca names the SmartStart Hub designation.** Draft, to complete after that
fetch:
```
toronto,smartstart_or_child_access,row,loc_surrey_place,<surreyplace.ca SmartStart page>,2026-08-__,"Toronto's SmartStart Hub function sits with Surrey Place (already carried). Free; no referral required; central line 1-833-575-KIDS (5437). Cited as the current referral route on a City of Toronto 'extra support needs' page modified 2026-05-14. The Hub DESIGNATION and the 1-833 number are the parts not previously carried -> DEPTH-EDIT on loc_surrey_place. Five drop-in Hub locations in Toronto are named but not enumerated in the pool."
```

**3. `community_info_211` — settled, and it needs a row (Halton shipped the equivalent).**
```
toronto,community_info_211,row,loc_findhelp_211_central,https://211central.ca/,2026-08-19,"Findhelp Information Services / '211 Central Serving Toronto and Durham, Peel and York Regions' is Toronto's 211 feed. Confirmed three independent ways: 211toronto.ca and www.211toronto.ca both 301 to 211central.ca; the site footer; and its own 211 record (last updated 2026-07-21). The nuance worth carrying: Findhelp is the OPERATOR, '211 Central' is the service BRAND -- a caregiver told to 'call 211' in Toronto reaches Findhelp's Central Region contact centre. Free, 24/7, 180 languages. 1 St Clair Ave W 10th Fl Toronto M4V 1K6 / 416-392-4605 / 1-800-836-3238 / TTY 1-888-340-1001. NOTE this one record also covers Durham, Peel and York -- reuse it in those areas' passes rather than rebuilding it."
```

**4. `family_hub` — settled on EarlyON.**
```
toronto,family_hub,row,<new loc row or note on loc_toronto_employment_social_services>,https://211central.ca/record/69795876/,2026-08-19,"City of Toronto Children's Services EarlyON Child and Family Centres locator -- City-operated, free ('Fees: None'), ages 0-6, 416-338-8888 / 311, Metro Hall 55 John St 10th Fl. 211 record last updated 2026-03-31. CAVEAT: the locator itself carries NO disability eligibility prose; the disability hook sits on the parent record ('some subsidies available for special need situations'). Ship as the family-hub routing layer, not as a disability programme. Extend-A-Family Toronto (loc_extend_a_family_toronto, resource_type community_hub) is already carried and is the disability-specific hub; EarlyON is the universal one. The critic's open category 'EarlyON specialized developmental streams' (dossier section 6) is NOT closed by this line."
```

**5. `homemaking_support` — settled, needs a row.**
```
toronto,homemaking_support,row,<prog_toronto_homemakers_nurses>,https://www.toronto.ca/community-people/children-parenting/seniors-services/homemakers-and-nurses-services/,2026-08-__,"City of Toronto Homemakers and Nurses Services. Quoted eligibility: 18+, a 'physical disability or mental condition that a physician confirms, in writing, is not expected to improve'. 416-392-8579. THE REASON IT WAS MISSED IS THE FILING: it sits under a /seniors-services/ URL, so every disability-shaped crawl walks past it -- the same failure mode as Halton's assisted-living row. Ship with the age framing caveat: the page is filed under seniors, the eligibility is not age-capped above 18."
```
⚠ URL is reconstructed from the sweep's description, not fetched by me. **Fetch it before writing
the line** and correct the path if it differs.

**6. `residential_care_subsidy` — settled on Habitat Services.**
```
toronto,residential_care_subsidy,row,<loc_habitat_services>,https://habitatservices.org/intake-and-referral/,2026-08-19,"Habitat Services is Toronto's domiciliary-hostel-equivalent: it 'funds and monitors 45 boarding homes and 31 apartment units at sites across the City of Toronto', current capacity 1001 tenants, sites of 8-52 tenants, some female-only, two serving the East and South Asian population, most staffed 24 hours. RENT IS THE ROW: tenants on ODSP pay $543.30/month, tenants on Ontario Works pay $356.72/month, other income is a percentage of income, and tenants ineligible for subsidy negotiate individually with the owner/operator -- read live 2026-08-19. Referral is NOT direct: 'All referrals to Habitat-funded housing must be made through The Access Point office' (416-640-1934), self-referral accepted. 416-537-2721, 2238 Dundas St W Suite 301. Eligibility gate is The Access Point's Mental Health Supportive Housing criterion: 16+, 'living with serious and persistent mental health concerns'. NOTE habitatservices.org returns 403 to plain curl -- read via r.jina.ai; a bot block, not link rot."
```

**7. `respite_provider`** — see section F below for the full line.

**8. `discretionary_health_benefits`** — a row exists, but the line should record the depth gap so the
next sweep does not re-find it:
```
toronto,discretionary_health_benefits,row,prog_toronto_hardship_fund;prog_toronto_tess_medical_items,https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/,2026-08-19,"Carried as two rows. DEPTH GAP, not a coverage gap: the City's discretionary-benefit menu is ~12 items and we serve two. Not carried: Guide Dog Benefit, Special Diet Allowance, Medical Transportation, dental and dentures, eyeglasses, medication, health-related supports from other sources, extended health on leaving OW, funeral and burial (Halton ships the equivalent -- a straight symmetry gap), and a free portable air conditioner installed once per four years with intake May 1 - July 31 (CLOSED as of 2026-08; next window opens ~May 2027). Governing quote: 'Discretionary benefits extend to both Ontario Works and ODSP recipients.' GUIDE DOG BENEFIT DEPTH: the 'certified by an accredited training facility' gate was ruled discriminatory by the HRTO and upheld by the Divisional Court on 2024-07-18 and is STILL ENFORCED -- an owner-trained service dog is common in our population and the honest answer is two-layered."
```

**9. `accessible_parking_municipal` — settled by the municipal modality, needs a row.**
```
toronto,accessible_parking_municipal,row,<prog_toronto_accessible_parking>,https://www.toronto.ca/services-payments/streets-parking-transportation/sidewalk-tours-wayfinding/accessible-streets/accessible-parking-permits/,2026-08-__,"The PERMIT is provincial (ServiceOntario) and out of scope; the DESIGNATION, the EXEMPTIONS and enforcement are municipal and have real cash value. To request a designated space in front of your home you must 'Have a valid permanent Accessible Parking Permit, Live at the address where the space is requested, Have no available off-street parking'; non-drivers 'must provide confirmation from the Toronto Transit Commission (TTC) that you are a regular Wheel-Trans user'. Holders 'may park at on-street parking meters, parking machines or mobile only zones without depositing a payment during the hours of legal operation' and are exempt from signed prohibited-parking areas (10am-3pm only), signed permit-parking streets, and signed 1- and 2-hour limits, all 'for a period not to exceed a maximum of 24 hours'. Free; request via 311. City page last modified 2026-07-03. CONTRAST HALTON, where the cell is a verified absence except Burlington -- the asymmetry is real and worth serving."
```
⚠ The finder rated this "HIGH on the City services; MEDIUM-HIGH on the City-vs-ServiceOntario split"
and flagged that "the ServiceOntario-as-issuer half is **inference, not a quoted City sentence**."
Ship the exemptions (quoted) and do not assert the issuer split as a City statement.

## E.3 — OPEN CELLS: the two Toronto cells that will still lack both a row and a disposition

**OPEN CELL 1 — `camp_subsidy`.** The 211 finder ran `camp subsidy` and got **5 records region-wide,
the sole Toronto hit being YWCA Camp Tapawingo (not disability)**, and `integrated camp` → 227; it
filed the cell **NEEDS-VERIFICATION and explicitly refused to call it an absence.** Nothing since has
settled it. The unresolved question is precise: *does a disability-specific camp subsidy exist in
Toronto, distinct from the Welcome Policy and from Variety Village's membership subsidy?*
**Likeliest sources, in order:** (1) the City's own **Welcome Policy** terms — whether City-run
summer camps are inside the credit, which would close the cell inside a carried row;
(2) **`prog_toronto_adapted_inclusive_rec` (AIS)** — the dossier records an uncarried operational
layer including "**inclusive-support-worker caps: two weeks per child for camp, one activity per
season, unavailable where 1:1 personal/behavioural/medical support is needed**", plus **annual
membership renewal** and a **four-week lead time before registration**; that is support, not subsidy,
but it is what a Toronto family actually gets and it is currently unserved; (3) **Variety Village**
and **SAAAC** membership/day rates as the charitable top-up layer. **Most likely landing: the cell
closes as "no separate disability camp subsidy; the Welcome Policy is the subsidy and AIS is the
support", i.e. `row` pointing at the two carried rows plus a DEPTH-EDIT** — but that needs one live
read of the Welcome Policy and AIS pages, which is a 20-minute job nobody has done.

**OPEN CELL 2 — `oh_athome_branch`.** Not open for lack of evidence — open because **Toronto is split
across FOUR Ontario Health atHome branches and no source publishes the dividing lines.** The
`04_provlocal` finder established the four, all URLs LOADED-OK:
1. **Toronto Central** — 250 Dundas St W Suite 305, Toronto M5T 2Z5 · 1-866-243-0061 · publishes
   School Health Support Services referral forms for **TDSB, TCDSB, Viamonde and MonAvenir**, plus
   Mental Health & Addictions Nursing
2. **Central** (North York) — 45 Sheppard Ave E Suite 600, North York M2N 5W9 · 1-888-470-2222
3. **Central East** (Scarborough) — 100 Consilium Place Suite 801, Scarborough M1H 3E3 ·
   1-800-263-3877 · publishes a Mental Health and Addictions Nurse referral form for students to 21
4. **Mississauga Halton** (Etobicoke) — 401 The West Mall Suite 900, Etobicoke M9C 5J5 · 1-877-336-9090

**Common access number for all four: 310-2222 (no area code) or 1-833-515-1234, 7 days a week, 365
days a year** — which is the answer that actually serves a family and makes the boundary question
much less load-bearing. **The blocker named by the finder: `find-my-hccss`'s postal-code lookup is
JS-driven → NEEDS BROWSER.** That is a solved problem now (Chrome MCP works; I used it for LOFT
today). **Recommendation: ship the row on the four branches + the single access number, note that the
internal boundary is not published, and resolve the postal-code map in a browser session rather than
holding the cell open.** This is the same shape as Halton's `oh_athome_branch` seam, which shipped
with the split stated explicitly.

## E.4 — the four zero-coverage categories are NOT cells, and must not be lost

Dossier §6 / critic §3.5 names four categories with **zero coverage across every file in the sweep**:
**Indigenous-specific services** (nothing on Native Child and Family Services, Anishnawbe Health,
2-Spirits beyond a TCCS partner mention) · the **francophone axis** · **EarlyON specialized
developmental streams** · the **fee-for-service DS agency MyMaps layer**. None of these maps to a
grid cell, so **closing all 28 cells will not surface them** — which is precisely the failure mode the
2026-08-19 review's new **category-coverage check** was added to catch. Carry them forward to W1/W2 as
named assignments, not as a residual.

---

# F. The respite encoding

**VERDICT: DISPOSITION-LINE (verbatim below) + DEPTH-EDIT on `loc_surrey_place`. No new row.**

## What I re-verified live, 2026-08-19

- `https://respiteservices.com/` → **200**, redirects to `/index.html`, serving the closure notice.
  Verbatim, read today:
  > "Thank you for your involvement with RespiteServices.com / SupportYourWay.ca, whether you are
  > seeking or providing direct support in Ontario. Unfortunately, **effective April 1, 2025, this
  > site no longer operational. The Geneva Centre in Toronto, which has hosted the site since its
  > launch, has made the difficult decision to end their role as owner and host of this site.**
  > Please contact your local host agency for further information regarding supports in your community.
  > Recognizing the importance of this service to families across the province, **alternative solutions
  > are being explored.**"
- `https://respiteservices.com/toronto/` → **200 but redirects to `/index.html`** — the Toronto path
  no longer resolves to anything Toronto-specific. Confirms the loss at the URL level.
- **The surviving host list, counted live today: 16 communities — Algoma · Chatham Kent ·
  Frontenac-Lenox-Addington · Halton · Muskoka/Parry Sound & Nipissing · Ottawa · Peel · Perth ·
  Hamilton · Simcoe · York · Durham · Sudbury & Manitoulin · Thunder Bay · Kenora · Windsor-Essex.**
  **Toronto is not among them.** ⚠ **This MOVED on verification: the dossier says 17 hosts; the live
  page today lists 16.** I am not asserting one host was removed — I am recording that the count I can
  read today is 16 and that the dossier's 17 is not reproducible from the live page. **Write the
  line with 16 and the date**, not with 17.
- **`supportyourway.ca` — the dossier's phrasing needs a correction.** It says the domain "fails TLS
  even in a real browser". Precisely: **`https://supportyourway.ca/` fails the TLS handshake**
  (`tlsv1 alert internal error`, host resolves to 2607:f1c0:100f:f000::200), **but
  `http://supportyourway.ca/` returns 200 and redirects to `https://www.respiteservices.com/index.html`**
  — the same closure notice. The domain is not dead; it lands on the notice over http and breaks over
  https. Encode that, because a family who types the address with `https://` sees a browser error and
  concludes the service is gone-and-unexplained, while `http://` explains it.
- **Directly relevant to the rest of W0 Part 2:** Halton's host is **CWSDS**, and **Hamilton, Peel,
  Simcoe, York and Durham all still have hosts.** Toronto is the only one of this batch's five areas
  with no host. That asymmetry is the answer, not a footnote.

## The exact disposition line

```
toronto,respite_provider,verified-absence,,https://respiteservices.com/index.html,2026-08-19,"NO SUCCESSOR HOST AS OF 2026-08 -- phrased as a dated state, not a permanent one, because the closure notice itself says 'alternative solutions are being explored'. respiteservices.com, the region-wide respite-worker matching registry, ceased 2025-04-01 when the Geneva Centre for Autism (Toronto) ended its role as owner and host. Re-read live 2026-08-19: the site serves only the closure notice, /toronto/ redirects to /index.html, and the surviving host list names 16 communities -- Algoma, Chatham Kent, Frontenac-Lenox-Addington, Halton (CWSDS), Muskoka/Parry Sound & Nipissing, Ottawa, Peel, Perth, Hamilton, Simcoe, York, Durham, Sudbury & Manitoulin, Thunder Bay, Kenora, Windsor-Essex -- and TORONTO IS NOT AMONG THEM. (The dossier recorded 17 hosts on 2026-08-18; 16 is what the live page lists on 2026-08-19. Not asserting a removal, recording the count that is reproducible.) supportyourway.ca fails the TLS handshake over https but over http returns 200 and redirects to the same closure notice. THE CITY WHOSE HOST QUIT IS THE ONE CITY WITH NO FALLBACK. LIVE HAZARD: Surrey Place's own referral list, dated 2025-10-01, still sends Toronto families to CHAP via respiteservices.com at 416-322-6317 ext. 1 -- dead since April 2025 -- so a Toronto family is currently being routed to a dead line by the region's own developmental-services hub. What survives is agency-by-agency, not a registry: the DSO Toronto Region's own Respite/Caregiver Support category names 12 agencies, four of which we do not carry; Broadview Village runs fee-for-service respite plus After Hours and Summer Respite through BVEP (gated on a developmental disability AND being over 18 AND receiving ODSP); Strides Toronto and CALC also run respite. REFRESH TRIGGER: re-check respiteservices.com/index.html quarterly and on any Toronto-respite event trigger, specifically for a named successor host or a supportyourway.ca relaunch; this line must be revisited the moment 'alternative solutions' resolves. CROSS-JURISDICTION ASYMMETRY: Halton, Hamilton, Peel, Simcoe, York and Durham all still have hosts, so 'use the respite registry' is wrong in Toronto specifically."
```

## The DEPTH-EDIT that goes with it

**`loc_surrey_place` — add the stale-referral hazard to `notes`.** Surrey Place is carried and is a
front door Toronto families are sent to. Its own published referral list (dated 2025-10-01) still
routes families to CHAP via respiteservices.com, 416-322-6317 ext. 1. The row should say, in the
caregiver-warm register: when Surrey Place's respite list points at respiteservices.com, that route
ended in April 2025 — ask them for the current agency-by-agency options instead. This is the single
highest-value sentence in the whole respite finding, because it is a wrong turn our user will
otherwise take on the advice of a real, trusted, carried organisation.

⚠ **Also worth checking in the same edit:** the sweep flagged an unresolved OPSEU strike at Surrey
Place as of 2026-08-18 (`https://www.surreyplace.ca/OPSEU-Strike`, marked NEEDS BROWSER and never
read). That is material to every Surrey-Place-fronted answer. → phone ledger or one browser fetch.

## No row edit is needed for `loc_rygiel_supports`

The flat error (respiteservices.com was hosted by **Geneva Centre**, not Rygiel) was already corrected
and shipped in `9717b93`. The live notice re-confirms Geneva Centre as the host, so that correction
stands. **Rygiel remains the surviving HAMILTON-side fact** — and the live host list today confirms
Hamilton still has a host, which is exactly why Hamilton families still have a respite route and
Toronto families do not.

---

# Cross-cutting notes for the build session

1. **Tier split in this batch: 1 core row (SMILE) + everything else in the Toronto slice.** Per
   [[store-only-vs-served-gate]] the SMILE row alone converts this from a narrow gate to a full one.
   **Batch it with the deferred `prog_odsp_employment` core edit from dossier §2c** so one full gate
   covers both, rather than paying for two.
2. **Three sites in this batch defeat plain fetching and none of them is dead:** `loftcs.org` and
   `habitatservices.org` return 403 (Cloudflare/bot); `broadviewvillage.ca` fails cert validation with
   a genuinely expired certificate. r.jina.ai cleared Habitat and the Access Point PDF but NOT
   loftcs.org — Chrome cleared it. Record the working method against each URL so the next refresh pass
   does not re-derive it.
3. **Two "hospital resource guide" finds both cleared the bar** (this item's A and B, plus Easter Seals
   Incontinence Supplies Grant on another verifier's list). That is a 3-for-3 hit rate on a single
   guide. Dossier §6 flags **SickKids and CAMH family-resource guides as formally unswept** — on this
   evidence they are the highest-yield remaining surface in Toronto, and should be an explicit W1 item
   rather than a note.
4. **Nothing here is shipped.** No file under `data/` was touched by this verifier.
