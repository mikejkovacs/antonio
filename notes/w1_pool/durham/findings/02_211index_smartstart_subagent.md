# Durham W1 — FINDINGS: the SmartStart Hub children's layer, and whether 211 carries it
Sub-agent: FINDER (Opus, claude-opus-5). Lane: Grandview Kids / SmartStart Hub roster × 211central.ca index check.
Sibling lanes untouched: centraleasthealthline.ca; 211 taxonomy enumeration.
**Repo baseline: `grep -i grandview data/local_resources.csv data/programs.csv` = 0 hits. Durham's Children's
Treatment Centre is not carried in any form. Every block below is a NEW candidate unless marked otherwise.**

---

### Grandview Kids (Grandview Children's Centre) — Durham's Children's Treatment Centre AND SmartStart Hub
- **What it is:** Durham Region's children's treatment centre and the province-designated single front door ("SmartStart Hub") for any worry about a child's development — no diagnosis and no doctor's referral needed.
- **Who runs it:** Grandview Children's Centre, a charity, provincially funded (MCCSS/MOH); provincially-designated-delivered-locally.
- **Which municipality/municipalities:** Six sites — Ajax (HQ), Ajax (Grandview School), Clarington (Bowmanville Health Centre), Oshawa (Dwyer), Scugog (Port Perry), Whitby (Abilities Centre). **No site in Brock, Uxbridge or Pickering**, though catchment covers them.
- **Catchment:** in the source's words — "Anyone who lives in **Durham Region**, with a concern about a child's development, can contact the Grandview Kids SmartStart Hub". The 211 record's own line: **"Serving Durham Region"**.
- **Disability hook (QUOTED):** "SmartStart Hubs support children and youth who may have concerns in one or more of the following areas: Mobility and movement / Daily activities such as feeding or eating / Communication and understanding others / Behaviour or social challenges that impact participation in activities." And: "children and youth up to age 19, and up to age 21 for youth in school, can access a SmartStart Hub, as well as all publicly funded child development services, for example, **services for kids with physical disabilities, developmental disabilities or communication disorders**."
- **Ages:** "a child aged 0 – 19, or up to age 21 if they are in school". Fully inside the 0–65 bound.
- **Cost / value:** "There is no cost."
- **How to apply:** Self-referral online at grandviewkids.ca/refer/ — "No diagnosis or referral is required." Or phone Service Navigation. Intake is a 20–30 min phone interview using the CanChild **About My Child** tool. Fax 1-855-698-4725. Mail 1461 Harwood Ave N, Ajax ON L1T 0R3.
- **URLs:** parent https://grandviewkids.ca/smartstarthub/ **LOADED-OK** · https://grandviewkids.ca/smartstart-hub-partners/ **LOADED-OK** · https://grandviewkids.ca/smartstart-hub-frequently-asked-questions/ **LOADED-OK** · https://grandviewkids.ca/resources/service-navigation/ **LOADED-OK** · https://grandviewkids.ca/contact/ **LOADED-OK** · https://grandviewkids.ca/contact-us/ **404 (nav still renders)**
- **Contact:** Service Navigation **905-728-1673 ext. 2468**, toll-free **1-800-304-6180 (press 4)** — both from the SmartStart Hub and Service Navigation pages.
- **Currency evidence:** sitemap `lastmod` on the live page inventory; site news items dated July 31 2026; careers page modified 2026-08-21 (today). Hub pages actively maintained.
- **Confidence:** **high**.
- **Modality + provenance:** grandviewkids.ca WordPress sitemap → /smartstarthub/.
- **IN THE 211 INDEX?** Query `searchTerms=Grandview` (Oshawa centroid, full parameter set) → **CARRIED.** Record name "**Grandview Kids**", own service-area line "**Serving Durham Region**".
- **Already carried?** `grep -i grandview data/*.csv` → **0 hits in local_resources.csv and programs.csv.** Appears only in `data/geography_crosswalk.csv` and W1 pool notes. **NEW — and it is the single most important missing row in Durham.**

---

### The MCCSS formal-partner roster for Durham's Hub — 8 named bodies
Verbatim from https://grandviewkids.ca/smartstarthub/ (this is MCCSS's own designation, not Grandview's editorial choice):

> "Formal partners are identified by the Ministry of Children, Community and Social Services for all Hubs. Our partners, which require formal partnership agreements, were identified as: **Oak Valley Health, Lakeridge Health, Healthy Baby, Healthy Child and Infant and Child Development, Resources for Exceptional Children (Service Coordination), Access OAP, Kinark Child and Family Services and the Durham Preschool Speech and Language program.** Some agreements are still in development."

Per-body 211 verdict (every verdict re-run with a single distinctive token — see the hunt file for why):

| # | MCCSS-named body | In the 211 index? | The record's own Service Area line |
|---|---|---|---|
| 1 | Grandview Kids (the Hub) | ✅ CARRIED | Serving Durham Region |
| 2 | Oak Valley Health | ❌ **NOT under that name** — carried as legacy "Markham Stouffville Hospital. Uxbridge Site" | Serving Uxbridge |
| 3 | Lakeridge Health | ✅ CARRIED (17 records) | Serving Durham Region |
| 4 | Healthy Baby, Healthy Child | ❌ **NOT IN THE INDEX** (only Métis Nation's version exists) | — |
| 5 | Infant and Child Development | ✅ CARRIED | Serving Durham Region |
| 6 | Resources for Exceptional Children (Service Coordination) | ✅ CARRIED (3 records) | Serving Durham Region |
| 7 | Access OAP | ✅ CARRIED as "AccessOAP" | Serving Ontario |
| 8 | Kinark Child and Family Services | ✅ CARRIED | Serving Durham Region |
| 9 | Durham Preschool Speech and Language program | ❌ **NOT IN THE INDEX** | — |

**THE HEADLINE: 3 of the 9 core bodies are not findable in the 211 index by the name MCCSS uses.**

---

### Children's Developmental and Behavioural Supports (CDBS) — Region of Durham
- **What it is:** the Region's own behaviour-consultation service — caregiver-mediated behaviour coaching for parents of children with a developmental disability, and consultation to licensed child care educators.
- **Who runs it:** The Regional Municipality of Durham, Children's Services Division (municipal/regional tier), provincially funded under Special Needs Resourcing.
- **Which municipalities:** all eight (regional service).
- **Catchment:** regional — Durham Region.
- **Disability hook (QUOTED):** "If you have a child **under the age of seven with a developmental disability**, behaviour consultation is offered to support skill development and to reduce challenging behaviours." And: "CDBS supports child care professionals and their families who have **children with behaviour challenges** in licensed child care programs."
- **Ages:** parents' stream **under 7**; child-care consultation stream is tied to licensed child care enrolment.
- **Cost / value:** no fee stated; a Region-delivered SNR service (SNR services are free to families).
- **How to apply:** parents self-refer via the online "Parent Caregiver Referral for Consultation" form at forms.durham.ca; educators use the Child Care Room / Child Specific Consultation forms. Phone **1-800-387-0642 ext. 2829**, email **behaviouralsupports@durham.ca**.
- **URLs:** https://www.durham.ca/living-here/child-care-and-early-years/children-with-special-concerns-and-needs/ **LOADED-OK** · the URL Grandview links to, https://www.durham.ca/en/living-here/children-with-special-needs-and-concerns.aspx, **301→404** ("This is most likely because we've launched our new website") — a MOVED URL after a site relaunch, not an ended program.
- **Currency evidence:** linked PDFs dated 2026-08-10 (consent form), 2026-03-27 (SNR handbook and infographics), 2025-09-03 (referral guide). Actively maintained.
- **Confidence:** **high**.
- **Modality + provenance:** Grandview's Community Supports page named "**Durham Behaviour Management Services**" and linked the old durham.ca page; following that link through the relaunch showed the service **renamed to Children's Developmental and Behavioural Supports**.
- **IN THE 211 INDEX?** `searchTerms=Behaviour` scanned **86 records** pages 0–5 → no "behaviour management" record. `searchTerms=Developmental` scanned **100 records** pages 0–4 → no "developmental and behavioural" record. Also enumerated **all 21 "Durham (Region of)" records** via `searchTerms=Durham` across 180 records — the Region's Health and Social Services records are there (Infant and Child Development, Parent Supports, Children's Services Division, Adult Protective Services…) but **CDBS is not among them.** → **VERIFIED ABSENT from the 211 index**, at the grain of "no record under either the old or the new name, and not among the Region's own 21 records."
- **Already carried?** `grep -i "durham behaviour"` → 0 hits. **NEW.**

---

### Ontario Autism Program – Durham (OAP-D) — the local delivery consortium
- **What it is:** the named partnership that actually delivers OAP caregiver-mediated early-years programs in Durham; it determines which of three programs a family can pick.
- **Who runs it:** "The OAP-D is **led by Grandview Kids in partnership with The Regional Municipality of Durham, Lake Ridge Community Support Services and Resources for Exceptional Children and Youth**" (durham.ca). Grandview's own page: "The Ontario Autism Program, Durham (OAP-D) partnership provides caregiver-mediated programs through **Grandview Kids, Lake Ridge Community Support Services, and The Regional Municipality of Durham**."
- **Which municipalities:** region-wide; Grandview coaching sessions at Ajax, Dwyer (Oshawa) or Bowmanville (Clarington) sites.
- **Catchment:** Durham Region.
- **Disability hook (QUOTED):** "help parents and caregivers find new ways for their young children **with Autism (12 to 48 months)** to learn skills and achieve goals in social communication."
- **Ages:** 12–48 months overall. Social ABCs **12–42 months**; Project ImPACT **12–48 months**; The PLAY Project "up to 48 months of age".
- **Cost / value:** funded through OAP; families are **invited by MCCSS** via the AccessOAP portal — you cannot simply self-register.
- **How to apply:** "The Province of Ontario will invite families directly via your Access OAP Portal… Once you have received an invitation, submit a referral [to Grandview]." **Children may only participate in one of the three.**
- **The three programs and their distinct providers:** Social ABCs → **Grandview Kids** · Project ImPACT → **Lake Ridge Community Support Services** · The PLAY Project → **The Regional Municipality of Durham**.
- **URLs:** https://grandviewkids.ca/caregiver-mediated-programs/ **LOADED-OK** (comparison chart image dated 2026-06) · durham.ca special-concerns page **LOADED-OK**
- **Currency evidence:** Grandview's chart asset is named `2026-06_Ontario-Autism-Program…`; page states "We are currently accepting registrations."
- **Confidence:** **high**.
- **IN THE 211 INDEX?** The *consortium* is not indexed as such. `searchTerms=Play` scanned 50 records pages 0–3 → **no "PLAY Project" record**. Component bodies are indexed separately (Grandview Kids ✅, Lake Ridge CSS ✅, Region of Durham ✅). **The routing fact that decides which program a Durham family gets — who delivers which of the three — exists in neither index.**
- **Already carried?** 0 hits. **NEW.**

---

### Lake Ridge Community Support Services (LRCSS)
- **What it is:** ABA/behaviour therapy provider for Durham, and the OAP-D provider of Project ImPACT.
- **Who runs it:** Lake Ridge Community Support Services, a charity (distinct from Lakeridge Health — **note the space; the two are unrelated bodies with near-identical names**, a real disambiguation hazard for any retrieval layer).
- **Catchment:** 211 record's own line: **"Serving Durham Region"**.
- **Disability hook (QUOTED):** Grandview's description — "Applied Behaviour Analysis services for individuals living in Durham Region with a **diagnosis of Autism Spectrum Disorder or Intellectual Disability**". 211 record name: "Behaviour Therapy Services".
- **Ages:** OAP-D Project ImPACT stream 12–48 months; ABA services broader.
- **URLs:** http://www.lrcss.com/ (from Grandview's roster)
- **Confidence:** high for existence/catchment; medium on the full service list (I read the 211 record name + Grandview's one-line description, not LRCSS's own site).
- **IN THE 211 INDEX?** `searchTerms=Lake`, scanned 49 records → **CARRIED**: "**Lake Ridge Community Support Services | Behaviour Therapy Services**" — "**Serving Durham Region**".
- **Already carried?** 0 hits. **NEW.**

---

### Resources for Exceptional Children and Youth – Durham Region (RFECY)
- **What it is:** Durham's coordinated-service-planning / service-coordination body for children with complex needs, plus early-learning inclusion support and an FASD service.
- **Who runs it:** RFECY Durham Region, a charity; an MCCSS-designated SmartStart formal partner and one of the Region's four SNR agency partners.
- **Catchment:** all three 211 records read **"Serving Durham Region"**.
- **Disability hook (QUOTED):** Grandview's roster — "offering a range of services for children and youth **age 0 to 18 years of age with a variety of needs, including case** [coordination]". durham.ca — "offers general programs and services to support **children two to 12 years of age with an identified need**" (that's specifically its early-learning-inclusion stream).
- **Ages:** 0–18 overall; early-learning inclusion stream 2–12.
- **URLs:** http://www.rfecydurham.com/ · https://rfecydurham.com/programs-and-services/early-learning-inclusion/ (both cited by durham.ca / Grandview)
- **Confidence:** high.
- **IN THE 211 INDEX?** `searchTerms=Exceptional` → **CARRIED, 3 records**: "Coordination Services for Children and Youth", "**Fetal Alcohol Spectrum Disorder Coordination**", "Programs and Services" — all "**Serving Durham Region**".
- **Already carried?** 0 hits. **NEW.** (The FASD Coordination record is the most easily-missed of the three.)

---

### Grandview Kids Family Support Fund
- **What it is:** a needs-based equipment fund for families of active Grandview clients — the local analogue of the ErinoakKids Family Support Fund we already carry for Peel.
- **Who runs it:** Grandview Kids (charity, donor-funded).
- **Catchment:** Grandview clients — i.e. Durham Region.
- **Disability hook (QUOTED):** "intended to cover **equipment and tool costs recommended by a Grandview Kids clinician to improve a child or youth's daily functioning, independence and inclusion**."
- **Cost / value:** covers adaptive bikes, ramps, bathroom equipment, supportive chairs, adjustable tables, custom orthotics, serial casting materials, post-operative hospital expenses, mobility aids and positioning equipment (specialized seating, gait trainers), safety and transfer devices. Dollar cap not published on the page.
- **⚠ Stacking rule (QUOTED, operationally important):** support is offered "**after the Assistive Devices Program and private insurance have been accessed (if applicable)**" — it is a payer of last resort, and that ordering is the kind of fact that decides whether a family's application succeeds.
- **How to apply:** clinician-gated — "**Only equipment recommended by a Grandview Kids clinician is eligible**": get a Recommendation Form from your clinician, get a vendor quote, then apply online at https://gvk-forms.powerappsportals.com/.
- **Eligibility:** "families of clients who are **actively receiving services at Grandview Kids** (including school-based rehabilitation and Purchased Services)."
- **URLs:** https://grandviewkids.ca/family-support-fund/ **LOADED-OK**
- **Confidence:** **high**.
- **IN THE 211 INDEX?** Not indexed as its own record (211 carries "Grandview Kids" as a single agency record). Comparable charity funds ARE indexed — e.g. "Jennifer Ashleigh Children's Charity | Financial Support — Serving Ontario" (`searchTerms=Ashleigh` → CARRIED).
- **Already carried?** 0 hits. **NEW.** We carry `prog_erinoak_family_support_fund` for Peel — this is the direct Durham counterpart and its absence is a visible asymmetry in Layer 1.

---

### Grandview Kids Adolescent Transition Program
- **What it is:** structured support for the paediatric→adult services handover, with a published age-by-age toolkit and checklist.
- **Who runs it:** Grandview Kids; grant-funded by TD Bank Group.
- **Catchment:** Durham Region ("preparing to transition from paediatric to adult care in Durham Region").
- **Disability hook (QUOTED):** "Youths, aged 15 to 21, who have **communication, physical or developmental needs**."
- **⚠ Notable eligibility (QUOTED):** "**The youth may or may not have been a Grandview Kids client in the past.**" — open beyond Grandview's own caseload, which is unusual and easy to get wrong.
- **Ages:** 15–21; planning "would start at age 15 (Grade 10) to prepare for critical applications".
- **Cost / value:** free; toolkit + checklist are open PDFs.
- **How to apply:** online referral at grandviewkids.ca/refer/. Immediate support via the TAPS parent group; "A Grandview Kids Peer Navigator will call you." Contact familyengagement@grandviewkids.ca.
- **URLs:** https://grandviewkids.ca/adolescent-transition-program/ **LOADED-OK** · Toolkit and Checklist PDFs **LOADED-OK**
- **Confidence:** **high**.
- **IN THE 211 INDEX?** Not a separate record; subsumed in the single "Grandview Kids" agency record.
- **Already carried?** 0 hits. **NEW.** Directly serves the 18-transition JTBD.

---

### Bodies in the 211 index that Grandview's roster does NOT name (found by index-side scanning)
Each verified by its own record name and Service Area line:
- **Autism Home Base Durham | Social and Recreational Programs** — "Serving Durham Region". Adult/young-adult autism social programming; not on Grandview's page at all.
- **Autism Ontario, Central East Region** — "Serving Durham Region". (Grandview links only the generic chapter page.)
- **Geneva Centre for Autism** — "Serving Durham Region".
- **FOOTPRINTS 4 Autism | Autism Respite and Support Services** — "Serving Durham Region". *(3 grep hits in data/ — verify catchment before treating as new.)*
- **Kerry's Place Autism Services, Durham | Autism Residential and Support Services** — "Serving Durham Region". *(18 grep hits in data/ — likely carried; catchment needs checking for Durham.)*
- **Durham Deaf Services | Support Services** — "Serving Durham Region".
- **Canadian Hearing Services - Durham Region** — "Serving Durham Region".
- **March of Dimes Canada, Durham Region | Aphasia and Communication Disabilities Program** — "Serving Durham Region". (Grandview links only national March of Dimes pages.)
- **Surrey Place** — **10 records reading "Serving Durham Region"**, including "Developmental Disabilities, Blind-Low Vision Early Intervention Program", "TRE-ADD", "Developmental Disabilities - Children and Youth Program". Confirmed by durham.ca as one of Durham's four SNR agency partners for Blind-Low Vision. **A Toronto-based body whose catchment explicitly includes Durham — stating that explicitly as instructed.**
- **Community Living Oshawa/Clarington | Supports and Services** and **| Clarington Project Hub** — "Serving Durham Region" (only surfaced on page 4 of the query).
- **Durham Association for Family Resources and Support | Caregiver Support** — "Serving Durham Region". **Note the name:** Grandview's roster still calls it "Durham Association for Family Respite Services" (dafrs.com). The index carries it under a *different, apparently newer* name. Either name alone finds only one of the two sources.

---

### ⚠ CURRENCY WARNING — Grandview Saturday Respite Services (do NOT ship as live)
https://grandviewkids.ca/saturday-respite-services/ returns HTTP 200 and reads as a live page, but the only session dates on it are "**May 27, June 3 and 27, 2023**", and it still carries COVID-era mask language. The page is stale; the programme's current status is unverified. Eligibility, for the record: "Participants must be past or current Grandview Kids clients who can manage in a group environment of one staff for every three youths (3:1)… clients must be able to stand/transfer to the toilet." **Confidence: low. A 200 here proves the page exists, not that the programme runs.** Flagging rather than shipping.

---

### Also enumerated, lower priority (Grandview's own programme set, all NEW, none carried)
From the site's own navigation and sitemap — Grandview delivers, and none of these are separate 211 records:
Audiology · Autism Program (OAP Core Clinical Services / Purchased Services) · **ASD Diagnostic Hub** · Entry to School · Foundational Family Services (8 workshop posts) · **Blind-Low Vision Program** · **Extensive Needs Service** · Family Engagement Program · Family/Youth Advisory Councils · **Infant Hearing Program** · Medical Services · **Complex Care Program** · Grandview Anesthesia Procedure (GAP) Clinic · **Hypertonia Clinic** · Nutrition/Dietitian · Orthopaedic Clinic · Occupational Therapy · Physiotherapy · **Preschool Outreach Program** · School-Based Rehabilitation · Social Work · Speech-Language Pathology · **AAC (Augmentative and Alternative Communication)** · Therapeutic Recreation · **Grandview School** (Ajax, 905-576-8403) · Free to Read · Ability Acceptance Program · Gather by Grandview Kids.

---

## EDIT to a carried row — `loc_kerrys_place` catchment omits Durham
- **What we carry (our side, verbatim from `data/local_resources.csv`, row `loc_kerrys_place`, "Kerry's Place Autism Services"):**
  `serves_municipalities=Toronto|Vaughan|Markham|Richmond Hill|Newmarket|Aurora|King|East Gwillimbury|Georgina|Whitchurch-Stouffville|Mississauga|Brampton|Caledon|Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosoro…`
  — **no Durham municipality appears**: not Ajax, Brock, Clarington, Oshawa, Pickering, Scugog, Uxbridge or Whitby.
- **What the source says (their side, verbatim from the 211central.ca Durham portal, `searchTerms=Kerry`, Oshawa centroid, full mandatory parameter set):**
  record name "**Kerry's Place Autism Services, Durham | Autism Residential and Support Services**", the record's own service-area line "**Serving Durham Region**".
  Corroborated independently by Grandview Kids' Community Supports & Resources page, which lists Kerry's Place among Durham autism supports.
- **The correction:** add the eight Durham lower-tier municipalities to `loc_kerrys_place.serves_municipalities`. Kerry's Place operates a **named Durham branch** with its own 211 record; our row currently makes it invisible to any Durham resident.
- **Confidence:** high — both sides read directly, quoted above.
- **Scope note:** the 11 `prog_kerrys_*` rows in `data/programs.csv` are all scoped `Mississauga|Brampton|Caledon`. I did **not** verify whether those specific *programs* run in Durham, only that the *agency* serves Durham. Do not widen the programme rows on this evidence — that needs its own check against Kerry's Place's own site.

### Second, weaker signal (NOT a confirmed edit)
`loc_autism_ontario` ("Autism Ontario") carries an **empty** `serves_municipalities`. The 211 index shows both
"Autism Ontario — Serving Ontario" and a distinct "**Autism Ontario, Central East Region** — Serving Durham Region".
Empty may be intentional (province-wide). Flagging for the orchestrator to decide; I am not asserting an error.
