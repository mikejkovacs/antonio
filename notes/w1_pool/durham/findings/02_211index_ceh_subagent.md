# Durham W1 — centraleasthealthline.ca FINDER — candidate findings

Surface: `centraleasthealthline.ca` (thehealthline.ca ASP.NET platform, operated by Ontario Health atHome; formerly Central East LHIN).
Regions swept: `DurhamWest` **and** `DurhamNorthEast` (both, for every node — see the hunt record on why the platform's West/NorthEast line is not Durham's real municipal geography).
Method: taxonomy-driven enumeration (81 leaf nodes × 2 regions = 162 listing pages), then eligibility prose read on the detail page of every candidate below.

**Currency caveat applied throughout:** every "Currency evidence" line below cites the healthline's own per-record *"This information was last completely updated on <date>"* stamp. **This is WEAK evidence for currency** — it is the directory's self-attestation that a volunteer/staff reviewer touched the record, not a dated publication by the program itself. It is useful as a *staleness floor* (a 2025 stamp is a flag) and nothing more. Every row below still needs its own operator-site verification before shipping.

**Grep note:** `grep -i '<name>' data/local_resources.csv data/programs.csv` was run for every candidate. Where an org is already carried for *another* area (March of Dimes Hamilton/York, Participation House Toronto/Markham, Vision Loss Rehab Halton/Peel, AREP Hamilton), that is **not** an EDIT — those rows are correctly scoped to their own area, and the Durham instance is a genuinely NEW row. The real EDITs are listed in their own section at the end.

---

## A. Core Durham disability infrastructure (highest value)

### Grandview Children's Centre
- **What it is:** Durham Region's children's treatment centre — the single front door for paediatric OT/PT/SLP, autism services, audiology, respite and specialised clinics.
- **Who runs it:** Grandview Kids (charity / provincially-funded children's treatment centre).
- **Which municipality/municipalities:** Ajax (main site), serving all of Durham.
- **Catchment:** "Durham Region"
- **Disability hook:** *"Must have a disability. Must be between 0 years and 19 years of age."* Service description: *"specialized programs, outpatient clinical treatment and support to children and youth with special needs and their families"* — including *"autism program | occupational therapy | physiotherapy | speech-language pathology | ABA-based autism services | medical services | social work services | audiology | respite services | preschool outreach program | specialized clinics: orthopaedics, orthotics and muscle tone | therapeutic recreation"*.
- **Ages:** 0–19.
- **Cost / value:** Not stated on the record (publicly funded children's treatment centre).
- **How to apply:** *"Physician referral for some services."* Wait: *"Wait times vary for each service."*
- **URLs:** parent `https://www.centraleasthealthline.ca/displayService.aspx?id=50698` LOADED-OK · child `www.grandviewkids.ca` (not fetched by me — verify)
- **Contact:** 905-728-1673 · info@grandviewkids.ca · Main site, 1461 Harwood Ave N, Ajax, ON L1T 0R3 — from displayService.aspx?id=50698
- **Currency evidence:** healthline stamp *"last completely updated on September 23, 2025"* — WEAK, and the **oldest-but-one** stamp in this whole sweep. Flag for re-verification.
- **Confidence:** high (identity/role), medium (operational detail — the stamp is ~11 months old)
- **Modality + provenance:** taxonomy node 10136 "Children and Youth with Disabilities", run 1 (in-region), DurhamWest. Record id `50698`.
- **Already carried?** `grep -i "Grandview"` → **0 hits. NEW.**

### Grandview School Authority
- **What it is:** One of Ontario's six school authorities — an on-site school for Grandview clients whose therapy needs require education co-located with treatment.
- **Who runs it:** Grandview School Authority (provincially-constituted school authority, co-located with Grandview Kids).
- **Which municipality/municipalities:** Ajax; serves all Durham.
- **Catchment:** "Durham Region"
- **Disability hook:** *"Students, under the age of 21, requiring physio, occupational and speech therapy * child must be a client on Grandview Children's Centre caseload"*; provides *"programs for students with complex. physical and speech needs"*.
- **Ages:** under 21.
- **Cost / value:** Not stated (public education).
- **How to apply:** *"Referral must be submitted by a Grandview therapist before Jan 31."* — **a hard annual deadline; high navigational value.**
- **URLs:** `https://www.centraleasthealthline.ca/displayService.aspx?id=224276` LOADED-OK · `www.grandviewkids.ca`
- **Contact:** 905-576-8403 · school@grandviewkids.ca · 1461 Harwood Ave N, Bldg B, Ajax, ON L1T 0R3
- **Currency evidence:** stamp *"August 7, 2026"* — WEAK but very recent (2 weeks before this sweep).
- **Confidence:** high
- **Modality + provenance:** node 10136, run 1, DurhamWest. Record id `224276`.
- **Already carried?** **0 hits. NEW.**

### Durham Region Transit — Specialized Services
- **What it is:** Durham's door-to-door accessible paratransit for residents who cannot board conventional transit.
- **Who runs it:** Durham Region Transit (municipal — Regional Municipality of Durham).
- **Which municipality/municipalities:** Ajax (depot); serves all eight Durham municipalities.
- **Catchment:** "Durham Region"
- **Disability hook:** *"Must have a permanent or temporary disability that prevents the client from using conventional public transit. Must be unable to walk 177 meters."* — note the **explicit 177 m functional threshold**, an unusually concrete eligibility test worth carrying verbatim.
- **Ages:** not restricted on the record.
- **Cost / value:** *"Contact office for current fee schedule"* (fare-based).
- **How to apply:** *"Eligibility Application Form must be completed by a physician."* Booking: *"Trips are based on availability. Transportation may be pre-booked up to 7 days in advance."*
- **URLs:** `https://www.centraleasthealthline.ca/displayService.aspx?id=50583` LOADED-OK · `www.durhamregiontransit.com`
- **Contact:** 1-866-247-0055 · drtspecialized@durham.ca · 110 Westney Rd S, Ajax, ON L1S 2C8
- **Currency evidence:** stamp *"August 4, 2026"* — WEAK but very recent.
- **Confidence:** high
- **Modality + provenance:** node **10109 "Transportation - Accessible"**, run 1, DurhamWest. Record id `50583`. **Note: this record does NOT appear under node 10510 "Public Transportation", which returned ZERO in-region records for both Durham slugs** — see the verified-absence section of the hunt record.
- **Already carried?** `grep -i "Durham Region Transit"` → **0 hits. NEW.**

### Developmental Services Ontario — Central East (lead agency: York Support Service Network)
- **What it is:** The mandatory single access point for all adult developmental-services funding and supports in Durham, including Passport.
- **Who runs it:** Provincial (MCCSS) delivered locally; **Central East lead agency = York Support Service Network**.
- **Which municipality/municipalities:** serves all eight Durham municipalities as part of the Central East DSO catchment.
- **Catchment:** healthline "Area Served: Ontario"; the record names the regional lead: *"Central East - York Support Service Network (905-953-0796 or 1-855-277-2121)"*.
- **Disability hook:** *"Adults age 18 and older with documentation confirming age, proof of residency in Ontario and proof of a developmental disability (psychological assessment) * applicants are screened against a cognitive, adaptive and age-of-onset criteria"*.
- **Ages:** 18+.
- **Cost / value:** *"Fees: None"*.
- **How to apply:** *"Call or visit the local Developmental Services Ontario agency"*; 1-855-277-2121.
- **URLs:** `https://www.centraleasthealthline.ca/displayService.aspx?id=171997` LOADED-OK · `www.dsontario.ca`
- **Contact:** 905-953-0796 / 1-855-277-2121
- **Currency evidence:** stamp *"January 14, 2026"* — WEAK.
- **Confidence:** high
- **Modality + provenance:** node 10882 "Community Living Services" + 10295, run 1, both Durham slugs. Record id `171997`.
- **Already carried?** **CARRIED as `loc_dso_central_east` — but its catchment omits Durham. See EDIT section.**

### Lake Ridge Community Support Services — Autism / Intellectual Disability Services
- **What it is:** Durham's ABA and behaviour-therapy provider for ASD and intellectual disability across the whole lifespan, and a designated Ontario Autism Program (OAP) service provider.
- **Who runs it:** Lake Ridge Community Support Services (charity), part-funded by MCCSS.
- **Which municipality/municipalities:** Whitby (base). Area served enumerates: **Ajax, Beaverton, Clarington, Courtice, Oshawa, Pickering, Port Perry, Scugog, Whitby**.
- **Catchment:** *"Durham Region (Ajax, Beaverton, Clarington, Courtice, Oshawa, Pickering, Port Perry, Scugog, Whitby)"*
- **Disability hook:** *"Children, youth and adults with a diagnosis of Autism Spectrum Disorder or an Intellectual Disability"*; delivers *"fee-based ABA programs | consultative ABA services for adults | children and youth skill building groups | adult education groups | specialized treatment services | OAP foundational family services | OAP caregiver mediated early years programs | OAP entry to school program"*.
- **Ages:** all (children, youth, adults).
- **Cost / value:** *"Some services are funded by the Ministry... We also offer services at a fee which ranges based on need and goals."*
- **How to apply:** Children/youth self-refer via `https://www.lrcss.com/service-navigator`; **adults must go through DSO at 1-855-277-2121** — a routing fact worth carrying.
- **URLs:** `https://www.centraleasthealthline.ca/displayService.aspx?id=192370` LOADED-OK · `www.lrcss.com`
- **Contact:** 905-666-9688 · lrcss@lrcss.com · 900 Hopkins St, Unit 8, Whitby, ON L1N 6A9
- **Currency evidence:** stamp *"May 11, 2026"* — WEAK.
- **Confidence:** high
- **Modality + provenance:** nodes 402564 (Autism Assessments & Clinical Services) and 10273 (Mental Health for DD), run 1. Record id `192370`.
- **Already carried?** **0 hits. NEW.** This is the strongest single miss — it is Durham's OAP delivery agent.

### Resources for Exceptional Children and Youth — Durham Region (RFECY)
- **What it is:** Durham's coordinated service planning body for children/youth with complex special needs, plus a dual-diagnosis respite fund and a special-needs resource library.
- **Who runs it:** RFECY Durham (charity, MCCSS-funded).
- **Which municipality/municipalities:** Oshawa (office); serves all Durham.
- **Catchment:** ⚠ **the record contradicts itself.** Structured field says *"Area Served: Oshawa"*, but the eligibility prose says *"Families residing in Durham Region."* Per rule 3, the eligibility prose is the filter — treat as **Durham-wide** and verify with the operator.
- **Disability hook:** *"Families residing in Durham Region. Services available vary depending on the age of the child/youth."* Programs: *"Coordination Services for Children and Youth facilitates service planning for a child or youth up to 18 years of age, when the complexity of the child's needs are beyond the capacity of the existing system"*; *"Dual Diagnosis Respite Funding - For children between 8 to 18 years of age with a mental health and develo[pmental disability]"*.
- **Ages:** 0–18 (dual-diagnosis respite fund 8–18).
- **Cost / value:** *"Fees: No fees"*.
- **How to apply:** *"Referral required"*.
- **URLs:** `https://www.centraleasthealthline.ca/displayService.aspx?id=51265` LOADED-OK · `www.rfecydurham.com`
- **Contact:** 905-427-8862 · info@rfecydurham.com · 1320 Airport Blvd, Suite 2400, Oshawa, ON L1J 0C6
- **Currency evidence:** stamp *"April 1, 2026"* — WEAK.
- **Confidence:** high (existence/role); medium on catchment because of the internal contradiction above.
- **Modality + provenance:** node 10136 + 10929, run 1. Record id `51265`.
- **Already carried?** **0 hits. NEW.** The **dual-diagnosis respite fund** is a distinctive money item.

### Participation House Project Durham Region
- **What it is:** Group homes, supported independent living and fee-for-service community activation for adults with physical or developmental disabilities.
- **Who runs it:** Participation House Project (Durham Region) — charity.
- **Which municipality/municipalities:** Whitby (admin, 1 Jim Flaherty St); serves all Durham.
- **Catchment:** "Durham Region"
- **Disability hook:** *"Individuals must have a physical or developmental disability since birth and be receiving Ontario Disability Support Program (ODSP) and must at least 18 years old."* — note the **triple gate: disability since birth + ODSP recipiency + 18+**. The ODSP-recipiency condition is an unusual and load-bearing eligibility fact.
- **Ages:** 18+.
- **Cost / value:** *"Most programs offered are a fee-for- service"*.
- **How to apply:** *"Waiting Period - Fluctuates depending on availability."*
- **URLs:** `https://www.centraleasthealthline.ca/displayService.aspx?id=51147` LOADED-OK · `www.phdurham.com`
- **Contact:** 905-579-5267 · contact@phdurham.com · East Administrative Tower, 1 Jim Flaherty St, Suite 1, Whitby, ON L1N 0J2
- **Currency evidence:** stamp *"August 26, 2025"* — WEAK, and the **oldest stamp in the sweep**. Re-verify before shipping.
- **Confidence:** high (identity), medium (details, given stamp age)
- **Modality + provenance:** node 10295 (Housing & Residential DD) + 10296, run 1. Record id `51147`.
- **Already carried?** `grep -i "Participation House"` → 8 hits, **all Toronto/Markham rows correctly scoped to those areas. The Durham body is NEW.**

### Abilities Centre (+ T.I.M.E. Program, Gentle Motion)
- **What it is:** A large fully-accessible sport/arts/life-skills centre in Whitby, with clinical exercise programs for neuromuscular conditions.
- **Who runs it:** Abilities Centre (charity).
- **Which municipality/municipalities:** Whitby (1 Jim Flaherty St); serves Durham.
- **Catchment:** "Durham Region" (main record) / "Durham" (T.I.M.E., Gentle Motion)
- **Disability hook:** main record *"All ages and abilities"* + *"delivers sports, arts, music, and life skills opportunities for all ages and abilities... promote inclusivity and accessibility"*. **T.I.M.E. Program** is the sharper hook: *"an exercise program for people with a range of neuromuscular conditions such as stroke, multiple sclerosis or acquired brain injury * participants must be able to walk 10m (with or without a mobility aid - cane/walker/rollator) to be considered"*, eligibility *"People with a range of neuromuscular conditions"*.
- **Ages:** all ages.
- **Cost / value:** *"Membership fees apply"*.
- **How to apply:** T.I.M.E. — *"Physician referral required"*. Main centre — membership.
- **URLs:** `displayService.aspx?id=146589` (main), `?id=188169` (T.I.M.E.), `?id=224384` (Gentle Motion) — all LOADED-OK · `www.abilitiescentre.org`
- **Contact:** 905-665-8500 · services@abilitiescentre.org / postrehab@abilitiescentre.org · 1 Jim Flaherty St, Whitby, ON L1N 0J2
- **Currency evidence:** all three stamped *"May 22, 2026"* — WEAK.
- **Confidence:** high
- **Modality + provenance:** node 10428 (Fitness/Rec/Social PWD), run 1, DurhamWest. Record ids `146589`, `188169`, `224384`.
- **Already carried?** **0 hits. NEW.**

---

## B. Community Living / developmental-disability agencies (three separate Durham bodies)

Durham has **three distinct Community Living corporations**, not one — a fact worth modelling explicitly because intake and geography differ.

### Community Living Ajax/Pickering and Whitby (CLAPW)
- **What it is:** Developmental-disability agency covering the western lakeshore municipalities — SIL, residential, vocational, employment, community participation.
- **Who runs it:** CLAPW (charity, MCCSS-funded).
- **Which municipality/municipalities:** Ajax, Pickering, Whitby (office 36 Emperor St, Ajax).
- **Catchment:** "Durham Region"
- **Disability hook:** *"Development Services Ontario has to approve eligibility criteria prior to entering service support programs"*; services *"to individuals with developmental disabilities... Supported Independent Living Program | Residential Supports | Vocational Supports | Employment Program | Community Participation Programs"*.
- **Ages:** adults (DSO-gated, so 18+).
- **Cost / value:** *"$10 annual membership fee * Community Participation Program is a fee for service"*.
- **How to apply:** *"Contact Development Services Ontario at 1-855-277-2121"*.
- **URLs:** `displayService.aspx?id=50451` LOADED-OK; child records `?id=50454` (Accommodation Supports–Group Living), `?id=50453` (Community Connections / NextGen Fusion / Spirit of Summer) · `www.clapw.org`
- **Contact:** 905-427-3300 · info@clapw.org · 36 Emperor St, Ajax, ON L1S 1M7. Community Connections site: 177 Dowty Rd, Ajax — 905-683-6732.
- **Currency evidence:** stamps *"March 27, 2026"* (parent) / *"March 24, 2026"* (Community Connections) — WEAK.
- **Confidence:** high
- **Modality + provenance:** nodes 10882, 10295, 10136, run 1. Record ids `50451`, `50454`, `50453`.
- **Already carried?** **0 hits. NEW.**

### Community Living Durham North
- **What it is:** Developmental-disability agency for the three northern townships, with two dedicated overnight respite homes and a housing/homelessness support program.
- **Who runs it:** Community Living Durham North (charity).
- **Which municipality/municipalities:** Port Perry office; explicitly **Scugog, Brock and Uxbridge**.
- **Catchment:** *"Durham Region - Scugog, Brock and Uxbridge Townships"* — the cleanest north-Durham catchment statement found anywhere in this sweep.
- **Disability hook:** *"Potential clients must have a developmental disability."* Services: *"Social Groups... Family Supports - Assistance with planning for the future, problem solving and advocacy. | Residential Services - Supported Independent Living program, group homes and the Family Home | Respite Services - Two respite homes provides brief periods of planned, overnight respite for families | Housing and Homelessness Support Program"*.
- **Ages:** not stated; DSO-gated for adults.
- **Cost / value:** *"No fees for most services. Fee for respite"*.
- **How to apply:** *"Apply through Developmental Services Ontario at 1-855-277-2121 | Waiting period varies"*.
- **URLs:** `displayService.aspx?id=50457` LOADED-OK · `www.cldn.ca`
- **Contact:** 905-985-8511 · CLDurhamNorth@cldn.ca · 188 Mary Street, Port Perry, ON L9L 1B7
- **Currency evidence:** stamp *"May 27, 2026"* — WEAK.
- **Confidence:** high
- **Modality + provenance:** nodes 10882, 10929, 10276, 10347, run 1, DurhamNorthEast. Record id `50457`.
- **Already carried?** **0 hits. NEW.** Note *"Partially Accessible"* is the record's own accessibility flag.

### Community Living Oshawa/Clarington (+ 5 child programs)
- **What it is:** Developmental-disability agency for Oshawa and Clarington, with a distinct set of named sub-programs.
- **Who runs it:** Community Living Oshawa/Clarington (charity).
- **Which municipality/municipalities:** Oshawa, Clarington (Bowmanville/Courtice).
- **Catchment:** "Durham Region"
- **Disability hook:** *"adults and children with developmental disabilities"*.
- **Ages:** children and adults; **Foundations Services for Young Adults is 18–30**.
- **Cost / value:** varies; respite *"Contact office for fee schedule"*.
- **How to apply:** *"Contact Developmental Services Ontario at 1-855-277-2121"*.
- **URLs / child records (all LOADED-OK):**
  - `?id=50460` parent
  - `?id=50465` **Supported Independent Living**
  - `?id=50462` **My Stay My Way Respite Services** — *"respite for adults and children who have a developmental disability and may have a physical disability or other special needs * short-term care and accommodation to give the family occasional periods of planned respite"*
  - `?id=50464` **Foundations Services for Young Adults** — **transition-to-adulthood**: *"Planning and support for young adults with a developmental disability between the ages of 18-30 to ensure successful transition from school to community life"*; eligibility *"Must have an intellectual disability and be between 18 - 30 years of age"*; **wait *"6 - 12 months"***
  - `?id=50461` Adult Residential Options / My Day My Way / Children and Adult Respite Options (fee for service)
  - `?id=50466` **The Clarington Project** (Bowmanville day program, 905-623-4179)
  - `www.communitylivingoc.ca`
- **Contact:** 905-576-3011 · info@communitylivingoc.ca · 39 Wellington Ave E, Oshawa, ON L1H 3Y1. Foundations: 905-576-3261, The Wellness Centre, 947 Adelaide Ave E, Oshawa.
- **Currency evidence:** all six stamped *"July 7, 2026"* — WEAK but recent and consistent (looks like a bulk agency review).
- **Confidence:** high
- **Modality + provenance:** nodes 10882, 10929, 10296, 10347, run 1. Record ids `50460`, `50461`, `50462`, `50464`, `50465`, `50466`.
- **Already carried?** **0 hits. NEW.** *Foundations (18–30) is the clearest transition-to-adulthood asset found in Durham.*

---

## C. Respite (children and adults)

### Durham Association For Family Resources and Support (DAFRS)
- **What it is:** Family-support and short-term respite organisation for families of people with intellectual disability, plus family-leadership networking and workshops.
- **Who runs it:** DAFRS (charity).
- **Which municipality/municipalities:** Oshawa office; serves all Durham.
- **Catchment:** "Durham Region"
- **Disability hook:** *"Adults with a developmental disability, children with a physical or developmental disability. Adults must apply through Developmental Services Ontario"*; *"works in partnership with families with a member who has an intellectual disability or a child with a physical disability * provides short term family respite."*
- **Ages:** children and adults.
- **Cost / value:** *"There are no fee-for-services available."* (i.e. no fees)
- **How to apply:** *"Adults - vacancies assigned by Developmental Services Ontario. Children - no wait list."* — **the children's stream has no wait list; a high-value navigational fact.**
- **URLs:** `displayService.aspx?id=50544` LOADED-OK · `www.dafrs.com`
- **Contact:** 905-436-2500 · info@dafrs.com · 850 King St W, Suite 20, Oshawa, ON L1J 8N5
- **Currency evidence:** stamp *"July 20, 2026"* — WEAK but recent.
- **Confidence:** high
- **Modality + provenance:** node 10929/10164, run 1 in DurhamNorthEast, **run 2 in DurhamWest** (see boundary note in hunt record). Record id `50544`.
- **Already carried?** **0 hits. NEW.**

### Footprints 4 Autism — Recreational Respite Service / Whitby Respite Service
- **What it is:** Church-hosted recreational respite sessions for autistic children and youth.
- **Who runs it:** Footprints 4 Autism (charity).
- **Which municipality/municipalities:** Pickering (Dunbarton-Fairport United Church) and Whitby (St. Mark's United Church).
- **Catchment:** *"Durham Region ; York Region"* (Pickering record) / *"Durham Region"* (Whitby record) — **note the Pickering site's catchment crosses into York Region.**
- **Disability hook:** autism-specific respite (organisation name and node placement under 10929 "Respite Care for Children with Disabilities" and 10136).
- **Ages:** children/youth.
- **Cost / value:** not stated on the record — verify.
- **How to apply:** phone.
- **URLs:** `?id=50661` (Recreational Respite, Pickering), `?id=189348` (Whitby) — both LOADED-OK
- **Contact:** 905-420-0388 · Dunbarton-Fairport United Church, 1066 Dunbarton Rd, Pickering, ON L1W 1G8 · St. Mark's United Church, 201 Centre St S, Whitby, ON L1N 4V7
- **Currency evidence:** stamps *"May 21, 2026"* / *"June 3, 2026"* — WEAK.
- **Confidence:** medium (existence high; fees and schedule not published on the record)
- **Modality + provenance:** node 10136 + 10929, run 1, DurhamWest. Record ids `50661`, `189348`.
- **Already carried?** **0 hits. NEW.**

### Aja Support Services
- **What it is:** Fee-based respite and community support for families caring for people with complex needs.
- **Who runs it:** Aja Support Services (private/community provider — verify incorporation status before shipping).
- **Which municipality/municipalities:** Oshawa office.
- **Catchment:** *"Toronto (Scarborough) and Durham Region"*
- **Disability hook:** *"Disabled adults and children"*; *"Provides respite and community support to families and organizations who are caring for individuals with complex needs"*.
- **Ages:** adults and children.
- **Cost / value:** *"Call for current fee schedule"*.
- **How to apply:** *"Intake required"*.
- **URLs:** `displayService.aspx?id=216952` LOADED-OK · `www.ajasupportservices.com/about-us`
- **Contact:** 289-688-9874 · Info@ajasupportservices.com · 600 Hillcrest Dr, Unit 403, Oshawa, ON L1H 8R2
- **Currency evidence:** stamp *"December 3, 2025"* — WEAK and ageing.
- **Confidence:** medium — **flag: may be a private business, which is OUT of scope.** Confirm charitable/non-profit status or family-facing funded status before shipping.
- **Modality + provenance:** node 10929 + 10276, run 1, DurhamNorthEast. Record id `216952`.
- **Already carried?** **0 hits.**

### Community Care Durham — In-Home Respite (and the seven-site network)
- **What it is:** Durham's largest community-support charity; in-home respite via PSWs, adult day programs, transportation, plus hub offices in seven municipalities.
- **Who runs it:** Community Care Durham (charity).
- **Which municipality/municipalities:** the record itself enumerates *"office locations in Ajax, Pickering, Brock, Clarington, Oshawa, Whitby, Scugog"* (Uxbridge also has a day program record — see below).
- **Catchment:** *"Durham Region and area"*
- **Disability hook:** parent — *"Adults with needs related to aging, physical and mental health and their caregivers"*; In-Home Respite — *"Older adults and people with disabilities"*. **Disability hook present but partly aging-framed; the under-65 disability population is explicitly included.**
- **Ages:** adults. ⚠ Some CCD streams are aging-focused; screen per-stream against the 0–65 bound.
- **Cost / value:** *"Visit the website for fees"* / *"See website"*.
- **How to apply:** *"Call * no referral required * Ontario Health atHome referral required for adult day program"* — **note the split intake route.**
- **URLs:** parent `?id=50417`; In-Home Respite `?id=154207`; Clarington Transportation `?id=179680`; Adult Day Programs `?id=173709` (Ajax/Pickering), `?id=176694` (Whitby), `?id=173707` (Clarington), `?id=173710` (Uxbridge); hub records `?id=50418` Ajax/Pickering, `?id=50420` Clarington, `?id=50421` Oshawa, `?id=50422` Scugog, `?id=50423` Uxbridge, `?id=50424` Whitby — all LOADED-OK · `www.communitycaredurham.on.ca`
- **Contact:** 905-668-6223 · 20 Sunray St, Whitby, ON L1N 8Y3. In-Home Respite: 905-837-0017, 1420 Bayly St, Unit 6, Pickering. Clarington Transportation: 905-623-2261.
- **Currency evidence:** stamps *"October 23, 2025"* (parent), *"October 31, 2025"* (respite), *"October 28, 2025"* (Clarington transport) — WEAK **and all ~10 months old**. Re-verify.
- **Confidence:** high (existence/role), medium (fees, per-site detail)
- **Modality + provenance:** nodes 10164, 10883, 10347, 10109, run 1, both slugs. Record id `50417` + children.
- **Already carried?** `grep -i "Community Care Durham"` → **0 hits. NEW.** This is a large multi-site miss.

---

## D. Adult day programs / recreation (under-65 disability)

### WindReach Farm
- **What it is:** Accessible farm offering outdoor recreation, summer camp, an adult day program and overnight accommodation for people with disabilities.
- **Who runs it:** WindReach Farm (charity).
- **Which municipality/municipalities:** Ashburn (Whitby).
- **Catchment:** "Durham Region"
- **Disability hook:** *"Individuals with disabilities"*; programs *"Acres of Fun summer camp | day visitor program | homespun wool program | Learning-4-Life Adult Day program | overnight accommodations program"*.
- **Ages:** not restricted (camp = children; Learning-4-Life = adults).
- **Cost / value:** *"Fees vary depending on program"*.
- **How to apply:** *"Registration forms or application forms as needed"*.
- **URLs:** `displayService.aspx?id=166229` LOADED-OK · `www.windreachfarm.org`
- **Contact:** 905-655-5827 · 312 Townline Rd, Ashburn, ON L0B 1A0
- **Currency evidence:** stamp *"June 8, 2026"* — WEAK.
- **Confidence:** high
- **Modality + provenance:** node 10347 (Adult Day Programs) + 10428, run 1, DurhamWest. Record id `166229`.
- **Already carried?** **0 hits. NEW.** Covers both camp/recreation and adult day in one body.

### Sunrise Developmental Support Services
- **What it is:** Day program and supports for youth and adults with developmental disabilities.
- **Who runs it:** Sunrise DSS — *"Registered charity"*.
- **Which municipality/municipalities:** Whitby.
- **Catchment:** "Durham Region"
- **Disability hook:** *"Youth and Adults Diagnosed with Developmental Disabilities"*; *"Members must be aged 14 or older"* — **note the age-14 floor, unusually low for a day program and useful for transition-age families.**
- **Ages:** 14+.
- **Cost / value:** *"Annual Membership Fee, Program Fees"*.
- **How to apply:** *"Tour and Interview Required for Membership"*.
- **URLs:** `displayService.aspx?id=170598` LOADED-OK · `www.sunrisedss.ca/`
- **Contact:** 905-438-9910 · 1621 McEwen Dr, Unit 6, Whitby, ON L1N 9A5
- **Currency evidence:** stamp *"April 9, 2026"* — WEAK.
- **Confidence:** high
- **Modality + provenance:** node 10347, run 1, DurhamWest. Record id `170598`.
- **Already carried?** **0 hits. NEW.**

### Tania's Place
- **What it is:** Activity centre and day program for people with developmental and/or physical disability, plus PA-day/March-break/summer and evening social programming for teens.
- **Who runs it:** Tania's Place.
- **Which municipality/municipalities:** Ajax.
- **Catchment:** "Durham"
- **Disability hook:** *"Activity centre for individuals with developmental and/or physical disability"*; eligibility *"Day Program must be 18 years of age or older. Summer programs, PA days, March Break and night social dances and camps are for those 10 to 17 years of age."* — **two distinct age streams, cleanly stated.**
- **Ages:** 10–17 (youth streams) and 18+ (day program).
- **Cost / value:** *"Please call for further information as fees vary."*
- **How to apply:** *"Wait list for those with very high needs."*
- **URLs:** `displayService.aspx?id=51519` LOADED-OK · `www.taniasplace.com`
- **Contact:** 905-686-9532 · 74 Commercial Ave, Ajax, ON L1S 2H5
- **Currency evidence:** stamp *"April 15, 2026"* — WEAK.
- **Confidence:** high
- **Modality + provenance:** node 10347, run 1, DurhamWest. Record id `51519`.
- **Already carried?** **0 hits. NEW.**

### Enhanced Day Program (Enhanced Center)
- **What it is:** Fee-for-service adult day program for youth and adults with disabilities and developmental challenges.
- **Who runs it:** Enhanced Center (fee-for-service provider — verify non-profit status).
- **Which municipality/municipalities:** Pickering.
- **Catchment:** "Durham Region"
- **Disability hook:** *"Adults with disabilities"*; *"support services to youth and adults with various disabilities and developmental challenges"*.
- **Ages:** youth and adults.
- **Cost / value:** *"Sliding scale"* — notable, most peers are flat fee-for-service.
- **How to apply:** *"Call to apply or visit website"*.
- **URLs:** `displayService.aspx?id=172737` LOADED-OK · `www.edayprogram.com`
- **Contact:** 905-831-3103 · Enhanced Center, 940 Brock Rd, Unit 6, Pickering, ON L1W 2X9
- **Currency evidence:** stamp *"February 18, 2026"* — WEAK.
- **Confidence:** medium (sliding scale is valuable but the body may be a private business — verify)
- **Modality + provenance:** node 10347, run 1, DurhamWest. Record id `172737`.
- **Already carried?** **0 hits.**

### Brodie Community and Residential Services — Adult Day Program
- **What it is:** Adult day program attached to a residential-services provider.
- **Who runs it:** Brodie Community and Residential Services.
- **Which municipality/municipalities:** Durham (north-east slug).
- **Catchment:** *"Durham Region and surrounding areas"*
- **Disability hook:** placement under 10347 Adult Day Programs and the disability tree; **eligibility prose not fully published on the record — verify.**
- **Ages:** adults.
- **Cost / value:** not published.
- **How to apply:** phone.
- **URLs:** `displayService.aspx?id=50150` LOADED-OK
- **Contact:** 905-240-2437
- **Currency evidence:** stamp *"December 11, 2025"* — WEAK.
- **Confidence:** low–medium — thin record; needs an operator-site pass before shipping.
- **Modality + provenance:** node 10347, run 1, DurhamNorthEast. Record id `50150`.
- **Already carried?** **0 hits.**

### Durham Warm Water Aquatic Program (+ Ajax site)
- **What it is:** Volunteer-run warm-water therapeutic exercise classes for musculoskeletal disability.
- **Who runs it:** DWWAP — *"Not-for-profit organization run by a volunteer Board of Directors"*.
- **Which municipality/municipalities:** Whitby (PO box) with an Ajax site.
- **Catchment:** "Durham Region"
- **Disability hook:** *"Must have some form of arthritis or degenerative musculo-skeletal illness. Must be mobile, continent and have no infectious disease."*
- **Ages:** not stated.
- **Cost / value:** **"$60 for a 10-week program"** — one of the few concrete published prices in the sweep.
- **How to apply:** *"Physician's referral required * **currently not accepting new applications**"* — ⚠ **intake is closed as published. Carry the closure, not just the program.**
- **URLs:** `?id=50587` (parent), `?id=50588` (Ajax site) — LOADED-OK · `www.dwwap.com`
- **Contact:** 905-430-1665 · registrar@dwwap.com · PO Box 10042, Whitby, ON L1P 1P7
- **Currency evidence:** stamps *"January 21, 2026"* / *"March 17, 2026"* — WEAK; **the "not accepting new applications" flag especially needs live re-checking.**
- **Confidence:** medium (the closure status is the volatile part)
- **Modality + provenance:** node 10428, run 1, DurhamWest. Record ids `50587`, `50588`.
- **Already carried?** `grep -i "Warm Water"` → 2 hits, **both non-Durham. The Durham program is NEW.**

---

## E. Housing, supportive living, attendant services

### March of Dimes Canada — Oshawa Supportive Housing / Whitby Supportive Housing
- **What it is:** Two site-specific supportive-housing/attendant-services locations.
- **Who runs it:** March of Dimes Canada (charity).
- **Which municipality/municipalities:** Oshawa; Whitby.
- **Catchment:** *"Oshawa (City of)"* and *"Whitby"* respectively — **site-bound, not Durham-wide.**
- **Disability hook:** March of Dimes supportive housing / attendant outreach model (node placement 10295 + 402596 Assisted Living for Adults with Physical Disabilities).
- **Ages:** adults.
- **Cost / value:** not published on the records.
- **How to apply:** phone.
- **URLs:** `?id=164241` (Oshawa), `?id=164242` (Whitby) — LOADED-OK
- **Contact:** Oshawa 905-404-0688 · Whitby 905-579-4111
- **Currency evidence:** stamps *"May 4, 2026"* / *"April 21, 2026"* — WEAK.
- **Confidence:** medium (site existence high; per-site eligibility thin on the record)
- **Modality + provenance:** nodes 10295, 402596, run 1. Record ids `164241`, `164242`.
- **Already carried?** March of Dimes appears 13× in `data/` but **only for Hamilton and York Region, each correctly scoped. The two Durham sites are NEW rows.**

### March of Dimes Canada — Durham/Ajax Post-Polio Chapter
- **What it is:** Peer-support chapter for post-polio syndrome.
- **Who runs it:** March of Dimes Canada (charity).
- **Which municipality/municipalities:** Ajax/Durham.
- **Catchment:** "Durham Region"
- **Disability hook:** post-polio syndrome peer support (condition-specific).
- **Ages:** adults.
- **Cost / value:** not published.
- **How to apply:** phone.
- **URLs:** `displayService.aspx?id=166682` LOADED-OK
- **Contact:** 1-800-540-6666
- **Currency evidence:** stamp *"March 26, 2026"* — WEAK.
- **Confidence:** medium
- **Modality + provenance:** node 10892 (Diseases/Conditions Support Groups) + 10471, run 1. Record id `166682`.
- **Already carried?** **0 hits. NEW.**

### Stewart Homes — Pickering
- **What it is:** Residential/group-living provider for people with disabilities.
- **Who runs it:** Stewart Homes.
- **Which municipality/municipalities:** Pickering.
- **Catchment:** *"Durham Region, Peterborough"*
- **Disability hook:** placement under 10295 (Housing & Residential DD) and 10136; eligibility prose thin on the record — verify.
- **Ages:** not stated.
- **Cost / value:** not published.
- **How to apply:** phone.
- **URLs:** `displayService.aspx?id=51494` LOADED-OK
- **Contact:** 905-686-3111 · 1993 Guild Rd, Pickering, ON L1V 1X9
- **Currency evidence:** stamp *"March 12, 2026"* — WEAK.
- **Confidence:** low–medium — verify operator status and eligibility.
- **Modality + provenance:** node 10295 + 10136, run 1, DurhamWest. Record id `51494`.
- **Already carried?** **0 hits.**

### Rapha Residential and Community Living (RaphaRCL)
- **What it is:** A four-room group home for youth and young adults, with life-skills training and transition-to-independent-living support.
- **Who runs it:** Rapha RCL.
- **Which municipality/municipalities:** Oshawa.
- **Catchment:** *"Ontario East"* — broader than Durham but Oshawa-sited and listed in-region for DurhamNorthEast.
- **Disability hook:** *"Vulnerable youth and youth with developmental disabilities"*; *"residential care | individualized care | life skills training | educational opportunities | community integration | family engagement | transition support to prepare residents for independent living"*.
- **Ages:** youth / young adults.
- **Cost / value:** not published.
- **How to apply:** *"Community services referral and self-referral. Assessment provided to create a care plan"*.
- **URLs:** `displayService.aspx?id=224358` LOADED-OK · `www.rapharcl.com`
- **Contact:** 647-460-9908 · info@rapharcl.com · 661 Olive Ave, Oshawa, ON L1H 2R9
- **Currency evidence:** stamp *"September 3, 2025"* — WEAK and **second-oldest in the sweep**.
- **Confidence:** medium. ⚠ The record flags *"Not Wheelchair Accessible"* — carry that.
- **Modality + provenance:** node 10295 + 10929, run 1, DurhamNorthEast. Record id `224358`.
- **Already carried?** **0 hits.**

---

## F. Condition-specific and other in-scope bodies

### Brain Injury Association of Durham Region
- **What it is:** ABI peer support and community programming for Durham.
- **Who runs it:** BIA Durham Region (charity).
- **Which municipality/municipalities:** Durham (Oshawa area).
- **Catchment:** "Durham Region"
- **Disability hook:** acquired brain injury (organisation mandate; node 10385 + 10347).
- **Ages:** adults.
- **Cost / value:** not published.
- **How to apply:** phone.
- **URLs:** `displayService.aspx?id=50135` LOADED-OK
- **Contact:** 905-723-2732
- **Currency evidence:** stamp *"January 16, 2026"* — WEAK.
- **Confidence:** medium–high
- **Modality + provenance:** node 10385 (Acquired Brain Injury) + 10347, run 1, DurhamNorthEast. Record id `50135`.
- **Already carried?** `grep -i "Brain Injury Association"` → 1 hit = **Hamilton BIA, correctly scoped to Hamilton. The Durham body is NEW.**

### Vision Loss Rehabilitation Canada — Whitby
- **What it is:** Clinical vision-rehabilitation service (O&M, independent living skills) for people with sight loss.
- **Who runs it:** Vision Loss Rehabilitation Canada (charity, health-service provider arm of CNIB).
- **Which municipality/municipalities:** Whitby.
- **Catchment:** "Durham Region"
- **Disability hook:** vision loss (organisation mandate; node 10383 Blindness & Vision Loss).
- **Ages:** all.
- **Cost / value:** not published on the record (VLRC services are generally OHIP/provincially funded — verify).
- **How to apply:** phone / referral.
- **URLs:** `displayService.aspx?id=224832` LOADED-OK
- **Contact:** 1-844-887-8572
- **Currency evidence:** stamp *"January 29, 2026"* — WEAK.
- **Confidence:** medium–high
- **Modality + provenance:** node 10383, run 1. Record id `224832`.
- **Already carried?** 6 hits, **all the Halton/Peel office and Hamilton program, correctly scoped. The Whitby office is NEW.**

### Alzheimer Society of Durham Region — Young Onset Dementia Adult Day Program (+ CARERS)
- **What it is:** An adult day program specifically for **young-onset** dementia, plus the Reitman Centre CARERS caregiver-skills program.
- **Who runs it:** Alzheimer Society of Durham Region (charity).
- **Which municipality/municipalities:** Oshawa; serves Durham.
- **Catchment:** "Durham Region"
- **Disability hook:** **young-onset dementia — i.e. under 65, which places it squarely inside the 0–65 bound** where the Society's mainstream programming would not be. The CARERS record is caregiver-facing.
- **Ages:** young-onset (under 65).
- **Cost / value:** not published.
- **How to apply:** phone.
- **URLs:** `?id=186936` (Young Onset Day Program), `?id=50052` (Client Support Services), `?id=186942` (Reitman CARERS) — LOADED-OK
- **Contact:** 905-576-2567
- **Currency evidence:** stamp *"March 10, 2026"* (Young Onset) — WEAK.
- **Confidence:** medium–high
- **Modality + provenance:** node 10347, run 1, DurhamWest. Record id `186936`.
- **Already carried?** **0 hits. NEW.** ⚠ Screen the Society's *other* Durham records against the 65+ exclusion; only the young-onset and caregiver streams are clearly in-scope.

### Arthritis Rehabilitation and Education Program (AREP) — Durham Region
- **What it is:** Community arthritis rehabilitation and education.
- **Who runs it:** AREP.
- **Which municipality/municipalities:** Durham.
- **Catchment:** "Durham Region"
- **Disability hook:** arthritis rehabilitation (node 10192/10892 + disability tree placement).
- **Ages:** adults.
- **Cost / value:** not published.
- **How to apply:** phone.
- **URLs:** `displayService.aspx?id=176487` LOADED-OK
- **Contact:** 1-800-321-1433
- **Currency evidence:** stamp *"April 8, 2026"* — WEAK.
- **Confidence:** medium
- **Modality + provenance:** disability tree, run 1. Record id `176487`.
- **Already carried?** 1 hit = **AREP Hamilton, correctly scoped. The Durham instance is NEW.**

### Oshawa (City of) — Snow Clearing Assistance Program for Seniors and Residents with Disabilities
- **What it is:** Municipal sidewalk and windrow clearing for eligible households.
- **Who runs it:** City of Oshawa (municipal, lower tier).
- **Which municipality/municipalities:** Oshawa only.
- **Catchment:** *"City of Oshawa"*
- **Disability hook:** *"Must be a senior citizen or have a physical disability, occupy a single family dwelling which fronts on to a city street. Must have no able-bodied persons under the age of 65 years of age residing on the property."* — the **household composition test** is the operative and easily-missed condition.
- **Ages:** disability route has no age floor; the household test references 65.
- **Cost / value:** not published (typically subsidised/free — verify).
- **How to apply:** *"An application must be completed... Obtain application at http://www.oshawa.ca/residents/snow-clearing-assistance.asp"*. Service starts *"the day after a snowfall ends"*.
- **URLs:** `displayService.aspx?id=51134` LOADED-OK · child `http://www.oshawa.ca/residents/snow-clearing-assistance.asp` (not fetched — **the http:// and `.asp` extension suggest a stale link; verify**)
- **Contact:** 905-436-3311 · service@oshawa.ca · West Wing 1st floor, 50 Centre St S, Oshawa, ON L1H 3Z7
- **Currency evidence:** stamp *"June 3, 2026"* — WEAK.
- **Confidence:** medium–high (we already carry the Hamilton/Georgina/Oakville analogues, so the pattern is modelled)
- **Modality + provenance:** disability tree + 402559 Govt Services–Municipal, run 1. Record id `51134`.
- **Already carried?** `grep -i "Snow Clearing"` → 6 hits, **Hamilton, Oakville and Georgina only. Oshawa is NEW.** Worth sweeping the other seven Durham municipalities for equivalents.

### Durham Region — Social Services / Family Services Division
- **What it is:** The regional social-services department — OW, child care, housing and the Family Services Division.
- **Who runs it:** Regional Municipality of Durham (upper tier).
- **Which municipality/municipalities:** all eight.
- **Catchment:** "Durham Region"
- **Disability hook:** routing/administration body for the region's income and housing systems (per the project's CMSM split, the Region delivers OW/childcare/housing+disability in two-tier Durham).
- **Ages:** all.
- **Cost / value:** n/a.
- **How to apply:** phone.
- **URLs:** `?id=50577` (Social Services), `?id=50579` (Family Services Division) — LOADED-OK
- **Contact:** 1-888-721-0622
- **Currency evidence:** stamp *"August 19, 2026"* — WEAK but **the freshest stamp in the sweep** (2 days before).
- **Confidence:** high
- **Modality + provenance:** disability tree + 402559, run 1. Record ids `50577`, `50579`.
- **Already carried?** **0 hits. NEW** — and it is the CMSM anchor for Durham.

### Other in-region records worth triage (thinner records, listed for completeness)
| Record | Name | Municipality | Catchment (source words) | Stamp | Note |
|---|---|---|---|---|---|
| `176331` | Ontario Para Network | (Ontario body, in-region listed) | "Ontario" | Feb 24, 2026 | Adaptive sport; verify Durham delivery |
| `200272` | Total Access Solutions | — | "Keswick, Durham Region, Peel Region, York…" | Jun 25, 2026 | Accessibility/home-mod vendor — **likely private business, probably OUT** |
| `193482` | Stay At Home - Home Modifications | — | "Durham Region & Surrounding Areas" | Apr 17, 2026 | **Likely private business, probably OUT** |
| `191148` | The Insight Clinic | — | "Toronto and Durham area" | Apr 9, 2026 | Mental/behavioural health; **likely private clinic — verify** |
| `207380` | Mission Kare Life - Pickering | Pickering | "Toronto (Scarborough), Durham Region, Peel…" | Apr 24, 2026 | Verify status |
| `161159` | CanDo Support Services | Oshawa | "Durham Region and GTA Region" | Jun 30, 2026 | Eligibility *"Anyone"* — **no disability hook; likely OUT** as a private home-care vendor |
| `50568` | Durham Rapid Taxi | — | (accessible transport node) | — | Private taxi — **OUT** |
| `50123` | BlueLine Taxi | — | (accessible transport node) | — | Private taxi — **OUT** |
| `51250` | Rapid City Transportation | — | (accessible transport node) | — | Private — **OUT** |
| `159425` | Durham Region Paramedic Services | — | Durham | — | Under accessible transport node; **not a disability service — a Rule-3 false positive** |
| `203266` | Durham Region Health Dept — Paramedic Services — Primary Care Outreach Program | Durham | Durham | — | Outreach to vulnerable residents; verify disability hook |

---

## G. EDITs to rows we already carry — BOTH SIDES QUOTED

All three are the same defect: `service_system_region` **names Durham**, but `serves_municipalities` **contains none of the eight Durham municipalities** (Ajax, Brock, Clarington, Oshawa, Pickering, Scugog, Uxbridge, Whitby). Each is corroborated by an independent healthline record listing the body in the Durham index.

### EDIT 1 — `loc_dso_central_east` (Developmental Services Ontario Central East Region)
- **What we carry (`service_system_region`):** `Central East (York, Durham, Simcoe, Kawartha Lakes, Peterborough, Northumberland, Haliburton)`
- **What we carry (`serves_municipalities`):** `Barrie|Orillia|Vaughan|Markham|Richmond Hill|Newmarket|Aurora|King|East Gwillimbury|Georgina|Whitchurch-Stouffville|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|Ramara|Severn`
  → **Durham municipalities present: NONE.** Our own `service_system_region` contradicts our own filter.
- **What the source says:** record `171997`, listed in run 1 (in-region) for **both** `DurhamWest` and `DurhamNorthEast`. The record names the lead agency: *"Central East - York Support Service Network (905-953-0796 or 1-855-277-2121)"*. Corroborated across the Durham index by every Community Living record, each of which routes intake to it — e.g. CLAPW (`50451`): *"Contact Development Services Ontario at 1-855-277-2121"*; Community Living Durham North (`50457`): *"Apply through Developmental Services Ontario at 1-855-277-2121"*; Lake Ridge (`192370`): *"Adults make a referral through Developmental Services Ontario at 1-855-277-2121"*.
- **Proposed fix:** add `Ajax|Brock|Clarington|Oshawa|Pickering|Scugog|Uxbridge|Whitby` to `serves_municipalities`.
- **Severity: HIGH.** DSO is the mandatory front door for every adult developmental-services item in Durham. With Durham absent from the filter, no Durham caregiver asking about Passport or adult DD supports can be routed to it.

### EDIT 2 — `loc_cnsc_central_east` (Community Networks of Specialized Care — Central East)
- **What we carry (`service_system_region`):** `Central East (Simcoe, York, Durham, Haliburton, Kawartha, Pine Ridge)`
- **What we carry (`serves_municipalities`):** `Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|Ramara|Severn`
  → **Durham municipalities present: NONE.**
- **What the source says:** record `146301`, *"Area Served: **Ontario**"*, eligibility *"Specialized services and professionals who treat and support adults with high support and complex needs"*. It is returned in the Durham index (run 2 — the platform's *"located outside of <Region>, but provide service to <Region>"* run) for **both** Durham slugs, i.e. the source asserts it serves Durham.
- **Proposed fix:** add the eight Durham municipalities.
- **Severity: HIGH** for the dual-diagnosis / complex-needs pathway.

### EDIT 3 — `loc_kinark_central_east` (Kinark Child and Family Services — Central East)
- **What we carry (`service_system_region`):** `Central East (Simcoe, York, Durham)`
- **What we carry (`serves_municipalities`):** `Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|Ramara|Severn`
  → **Durham municipalities present: NONE.**
- **What the source says:** record `50852` is titled **"Kinark Child and Family Services - Durham Region"**, *"Area Served: **Durham Region**"*, phone **905-668-2411** (a Durham number), eligibility *"Up to 12 years of age"*. Listed in run 1 (in-region) for `DurhamNorthEast`.
- **Proposed fix:** add the eight Durham municipalities; consider a distinct Durham-office row given the dedicated local number.
- **Severity: HIGH** for children's mental health and autism routing.

**Non-EDITs (checked and cleared):** March of Dimes (Hamilton, York), Participation House (Toronto, Markham), Vision Loss Rehabilitation (Halton/Peel, Hamilton), AREP (Hamilton), Brain Injury Services (Muskoka-Simcoe, York-Simcoe, Hamilton), snow-clearing (Hamilton, Oakville, Georgina). Every one of these is correctly scoped to its own area; the Durham instances are new rows, not catchment corrections.
