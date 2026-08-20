# FINDER 10 / SUB-AGENT B — Axis A2 extension: condition-specific parent/family associations & local service arms, York Region (Ontario)

Status: IN PROGRESS (written early, re-saved as work proceeds)
Scope swept: cerebral palsy · spina bifida/hydrocephalus · muscular dystrophy · MS · ALS · Tourette · FASD · rare disease · opportunistic (brain injury, sickle cell, hemophilia, Crohn's/colitis, stroke/aphasia <65, mental-health family associations, Alzheimer young-onset)
EXCLUDED by assignment (other agents): epilepsy, autism, Down syndrome, OPVIC/blind, VOICE/Deaf, Association for Bright Children.

## METHOD NOTE — the index I used and how

`centralhealthline.ca` is the Ontario Health atHome "thehealthline.ca" directory whose regional footprint explicitly includes **York Region** (its own region switcher lists: Central · North York · Etobicoke · York - Toronto · **York Region** · South Simcoe). It has a real *condition* taxonomy, not just a keyword search, so it can be **enumerated** rather than keyword-capped.

Taxonomy path established empirically:
- `https://www.centralhealthline.ca/listCategories.aspx?id=10026` = **Diseases and Conditions** — LOADED-OK (HTTP 200, 98,981 bytes). This is the enumerable index; I extracted all 90+ leaf condition IDs from its HTML.
- `https://www.centralhealthline.ca/listServices.aspx?id=<leafID>` = every record filed under that condition — LOADED-OK for each ID below.
- `https://www.centralhealthline.ca/displayService.aspx?id=<svcID>` = the record, with structured `Eligibility / Target Population`, `Area Served`, `Application`, `Fees`, and a dated `This information was last completely updated on <date>` line. That dated line is my currency evidence throughout.

Leaf condition IDs relevant to my scope (all enumerated, none keyword-searched):
ALS 10190 · FASD 10212 · Hydrocephalus and Spina Bifida 10223 · Alzheimer/Dementia 10329 · Genetic Disorders 10367 · Cerebral Palsy 10370 · Acquired Brain Injury 10385 · Schizophrenia 10406 · Blood Disorders/Hemophilia 10519 · Multiple Sclerosis 10530 · Spinal Cord Injuries 10539 · Digestive Diseases 10657 · Stroke 10691 · Muscular Dystrophy 10740 · Tourette 10762 · Speech and Language 10764 · Diseases and Conditions Support Groups 10892.

**Important structural finding for this axis:** for the conditions in my scope, centralhealthline's condition taxonomy returns almost entirely **provincial / national bodies with an Ontario- or Canada-wide `Area Served`**, not York-Region-incorporated chapters. Per my brief, a body based outside York whose documented catchment covers York **is in scope** — but I flag the base location and the M-vs-L postal code every time, and I state explicitly where a local York arm does *or does not* exist.

---

## 1. CANDIDATE BLOCKS

### C1 — Ontario Federation for Cerebral Palsy (OFCP)  [CEREBRAL PALSY]
- **Name:** Ontario Federation for Cerebral Palsy
- **What it is:** Provincial CP membership federation. Runs (a) Support Service and Navigation, (b) an **Assistive Devices Funding Program** for members, (c) a **Life Enriching Activity Fund** (recreation/camp/lessons grants for members).
- **Who runs it:** OFCP (registered charity; member-group federation). Board President listed as Deborah Wilkinson.
- **Catchment (source's words):** `Area Served: Ontario`. Eligibility adds `Must be resident of Ontario`. → **York Region residents are inside the catchment.** No York-Region-specific chapter/office; delivery is provincial + through member groups.
- **Disability hook (QUOTED eligibility prose):** "People with cerebral palsy of all ages, their families, caregivers and friends / Must be resident of Ontario"
- **Membership prose (quoted):** "Individual membership is open to all people with cerebral palsy, their parents/family members as well as professionals who have an interest in the welfare of persons with cerebral palsy"
- **Funding-program prose (quoted):** Assistive Devices Funding Program — "Enables members to access equipment for persons with cerebral palsy * categories of equipment include: communication and writing aids; orthotic devices; wheelchairs, positioning and ambulation aids; home accessibility aids; bathing and washroom aids and electronic aids for daily living". Life Enriching Activity Fund — "Provides opportunities to people with cerebral palsy who are a member of OFCP to participate in a Life Enriching Activity of their choice * examples include horseback riding, summer camp, swimming, art lessons, computer classes, or a community-based day program"
- **Ages:** "of all ages" — no upper bound; 0–65 fully included.
- **Cost:** `Fees: Membership fees * see website for membership options and application`
- **How to apply:** `Application: No referral required * call, email or visit`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=14005` **LOADED-OK** (HTTP 200, 72,810 B) · parent index `https://www.centralhealthline.ca/listServices.aspx?id=10370` **LOADED-OK** (200, 42,187 B) · own site `https://www.ofcp.ca` — see hunt record.
- **Contact:** 416-244-9686 · toll-free 1-877-244-9686 (Ontario only) · info@ofcp.ca · 26 Meteor Dr, Etobicoke, ON **M9W 1A4**. **M-POSTAL FLAG: M9W = Toronto/Etobicoke, NOT York Region.** In scope only because `Area Served: Ontario`. (Source of contact: the displayService record above.)
- **Currency evidence:** record states "This information was last completely updated on **March 10, 2026**" — 5 months old at time of sweep.
- **Confidence:** HIGH as a program that serves York residents; **LOW/NONE as a York-local entity** (it is a Toronto-based provincial body).
- **Provenance:** centralhealthline.ca condition leaf 10370 (Cerebral Palsy) — the ONLY record filed under that leaf.

### C2 — Hydrocephalus Canada (formerly Spina Bifida & Hydrocephalus Association of Ontario)  [SPINA BIFIDA / HYDROCEPHALUS]
- **Name:** Hydrocephalus Canada
- **What it is:** National support/information body. Personal support via online forum, support groups, a one-to-one linking program; resource centre and free lending library.
- **Who runs it:** Hydrocephalus Canada. Record states explicitly: "**Spina Bifida and Hydrocephalus Association of Ontario has been incorporated into Hydrocephalus Canada**" — i.e. the Ontario association my brief named (SB&H Ontario) **no longer exists as a separate body**; it was absorbed. This is a material correction for any Layer 1 row that still names SB&H Ontario.
- **Catchment (source's words):** `Area Served: Canada`. No York chapter named. → York residents inside catchment; **no York-Region delivery arm**.
- **Disability hook (QUOTED):** "People with spina bifida or hydrocephalus, their families, professionals and general public"
- **Ages:** none stated; site content described as featuring "tools and resources for children and young adults" → 0–65 covered.
- **Cost:** `Fees: Membership fee`
- **How to apply:** `Application: Call * no referral required`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=14607` **LOADED-OK** (200, 67,213 B) · parent `https://www.centralhealthline.ca/listServices.aspx?id=10223` **LOADED-OK** (200, 43,516 B) · own site `https://www.hydrocephalus.ca` — see hunt record.
- **Contact:** 416-214-1056 · toll-free 1-800-387-1575 · fax 416-214-1446 · info@hydrocephalus.ca · named public contact **Shauna Beaudoin, Director, Programs and Information, sbeaudoin@hydrocephalus.ca** · 16 Four Seasons Pl, Suite 111, Toronto, ON **M9B 6E5**. **M-POSTAL FLAG: M9B = Toronto/Etobicoke, not York.** (Source: the displayService record above.)
- **Currency evidence:** "last completely updated on **August 18, 2025**"; record also notes "Annual General Meeting September".
- **Confidence:** HIGH as the correct current entity for SB&H; **it is national, Toronto-based, with no York arm.**
- **Provenance:** centralhealthline.ca leaf 10223 — the ONLY record under that leaf.

### C3 — Muscular Dystrophy Canada — Ontario Regional Office  [MUSCULAR DYSTROPHY]
- **Name:** Muscular Dystrophy Canada - Ontario Regional Office
- **What it is:** Provincial regional office: education and support for people with a neuromuscular disorder registered with MDC, plus the **Mobility Equipment Program** (funding to purchase new equipment).
- **Who runs it:** Muscular Dystrophy Canada.
- **Catchment (source's words):** `Area Served: Ontario`. → York in catchment; office is the Ontario *regional* office, i.e. this **is** the local-delivery arm for York, but it sits in Toronto.
- **Disability hook (QUOTED):** "Valid neuromuscular disorder diagnosis * Canadian citizenship, landed immigrant or refugee claimant status"
- **Ages:** not stated → not age-gated; 0–65 in.
- **Cost:** `Fees: Free`
- **How to apply:** `Application: No referral required * completion of client registration form which includes confirmation of the disorder by a physician`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=13861` **LOADED-OK** (200, 62,253 B) · parent `https://www.centralhealthline.ca/listServices.aspx?id=10740` **LOADED-OK** (200, 45,888 B) · own site `https://www.muscle.ca` — see hunt record.
- **Contact:** toll-free 1-800-567-2873 · info@muscle.ca · 4211 Yonge St, Suite 316, Toronto, ON **M2P 2A9**. **M-POSTAL FLAG: M2P = Toronto (North York), not York Region** — this is the collision the M-postal rule is for: 4211 Yonge St reads "north Yonge corridor" but is south of Steeles.
- **Currency evidence:** "last completely updated on **December 15, 2025**".
- **Confidence:** HIGH (equipment-funding hook is concrete and disability-specific).
- **Provenance:** centralhealthline.ca leaf 10740.

### C4 — ALS Canada (Ontario delivery: ALS Community Lead + equipment loan)  [ALS]
- **Name:** ALS Canada
- **What it is:** Registered-client support: **home visits by an ALS Community Lead** (the regional-manager function my brief asked about), **equipment loan program / funding assistance**, support groups.
- **Who runs it:** ALS Canada (founded 1977 per its own About text on the record).
- **Catchment (source's words):** `Area Served: Canada`. No York-specific office named on this record. → York in catchment; delivery to York is via the Community Lead model, not a York office.
- **Disability hook (QUOTED):** "Persons with ALS and their families * general public"
- **Support-service prose (quoted):** "Registered clients and their families are eligible to receive the following support services: home visits by an ALS Community Lead who can assist in navigating the ALS journey and help connect patients with other health care providers and community support services; equipment and assistive devices available through the loan program or through funding assistance; the opportunity to be part of an ALS support group (where available)"
- **Ages:** not stated → not age-gated.
- **Cost:** not stated as a fee; support services are for registered clients. Equipment via loan program.
- **How to apply:** `Application: Call * no referral required`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=12250` **LOADED-OK** (200, 66,276 B) · parent `https://www.centralhealthline.ca/listServices.aspx?id=10190` **LOADED-OK** (200, 44,256 B) · own site `https://www.als.ca` — see hunt record.
- **Contact:** 416-497-2267 · toll-free 1-800-267-4257 · 180 Bloor St W, Suite 500, Toronto, ON **M5S 2V6**. **M-POSTAL FLAG: Toronto HQ, not York.**
- **Currency evidence:** "last completely updated on **September 15, 2025**".
- **Confidence:** HIGH as a serving program; no York-local arm evidenced.
- **Provenance:** centralhealthline.ca leaf 10190.

### C5 — MS Canada (Ontario) — Quality of Life grants, support groups, 1:1 peer support  [MULTIPLE SCLEROSIS]
- **Name:** MS Canada (record: "MS Canada"), plus its sub-programs held as separate records.
- **What it is:** Provincial information/support body. Sub-programs enumerated as their own centralhealthline records: **Quality of Life Program** (id 15488) — equipment purchase/repair grants; **MS Support Groups** (id 220890); **1:1 Peer Support** (id 220888); **MS Knowledge Network** (id 220891); **Accessible Physical Activity Programs** (id 220893).
- **Who runs it:** MS Canada.
- **Catchment (source's words):** parent record `Area Served: Ontario`. Support Groups record: "In-person and virtual options for volunteer led MS support groups in communities across **Ontario**", `Area Served: Ontario`.
- **Disability hook (QUOTED):** "People with multiple sclerosis and their families, friends and/or caregivers * general public for information" (identical prose on the parent and the Support Groups record).
- **Grant prose (quoted, parent record):** "Quality of Life Program - Grants for people with MS for purchasing or repairing equipment that help them remain independent * funds for cooling equipment also available"
- **Ages:** not stated → not age-gated. MS is overwhelmingly an under-65 diagnosis, so this is squarely in-population.
- **Cost:** `Fees: None`
- **How to apply:** parent — `No referral required - call, email or live chat available`; Support Groups — `Call or email to register`
- **URLs:** parent `https://www.centralhealthline.ca/displayService.aspx?id=13853` **LOADED-OK** (200, 68,903 B) · Support Groups `https://www.centralhealthline.ca/displayService.aspx?id=220890` **LOADED-OK** (200, 62,562 B) · QoL `https://www.centralhealthline.ca/displayService.aspx?id=15488` **LOADED-OK** (200, 63,697 B) · Accessible Physical Activity `…?id=220893` **LOADED-OK** (200, 63,389 B) · parent index `https://www.centralhealthline.ca/listServices.aspx?id=10530` **LOADED-OK** (200, 71,981 B).
- **Contact:** 416-922-6065 · 1-800-268-7582 · info@mscanada.ca · 250 Dundas St W, Suite 500, Toronto, ON **M5T 2Z5**. Support-group intake: **1-844-859-6789 · msnavigators@mscanada.ca**. **M-POSTAL FLAG: Toronto HQ.**
- **Currency evidence:** both records "last completely updated on **February 10, 2026**" — 6 months old, the freshest in this batch.
- **⚠️ Named-chapter check:** the MS leaf lists a **"MS Canada - Toronto Chapter"** (id 174659) but **NO York Region / York-Simcoe chapter record**. My brief hypothesised an "MS Canada York Region / York-Simcoe chapter" — see the verified-absence entry in §2.
- **Confidence:** HIGH for the programs; the York-chapter hypothesis is **NOT confirmed by this index**.
- **Provenance:** centralhealthline.ca leaf 10530.

### C6 — Tourette Canada  [TOURETTE]
- **Name:** Tourette Canada
- **What it is:** Charitable body: information/referral/resources, online and group support for patients and families, school and workplace in-services, advocacy.
- **Who runs it:** Tourette Canada (President listed: Brad Park).
- **Catchment (source's words):** `Area Served: Canada`. Chapters listed **verbatim on the record**: "Muskoka Resource Unit · Ottawa Chapter · Peterborough Region · **Greater Toronto Chapter**". **There is no York chapter in that list** — York families are served by the Greater Toronto Chapter. See §2 for how I tested this.
- **Disability hook (QUOTED):** "People affected by Tourette Syndrome and its associated disorders"
- **Ages:** not stated → not age-gated.
- **Cost:** `Fees: Membership fee available * no fee for information or meetings`
- **How to apply:** `Application: No referral required - Call for information or drop in to self help meetings * visit website for more information`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=15956` **LOADED-OK** (200, 65,162 B) · parent `https://www.centralhealthline.ca/listServices.aspx?id=10762` **LOADED-OK** (200, 44,195 B) · own site `https://www.tourette.ca` — see hunt record.
- **Contact:** 905-673-2255 · toll-free 1-800-361-3120 · admin@tourette.ca · 5 Nevets Rd, Brampton, ON **L6T 5T2**. **Postal note:** L6T = Brampton (Peel) — an `L` code, but Peel, **not York**. The L-prefix alone does not make something York.
- **Currency evidence:** "last completely updated on **November 13, 2025**".
- **Confidence:** MEDIUM-HIGH as a serving body; **the "Tourette Canada York chapter" in my brief is NOT evidenced** — the chapter covering York is the Greater Toronto Chapter.
- **Provenance:** centralhealthline.ca leaf 10762.

### C7 — FASD Ontario Network of Expertise (FASD ONE)  [FASD] — LEAD, not a find, for York
- **Name:** Fetal Alcohol Spectrum Disorder Ontario Network of Expertise
- **What it is:** Provincial network: information on FASD, prevention/awareness/education, system integration. Its record carries a **directory of Ontario FASD diagnostic clinics and caregiver support groups**.
- **Who runs it:** FASD ONE, hosted `c/o Girls Incorporated of Durham`.
- **Catchment (source's words):** `Area Served: Ontario`.
- **Disability hook:** **NO-ELIGIBILITY-PROSE.** The record has **no `Eligibility / Target Population` field at all** — it goes straight from the clinic/support-group list to `Application: Visit website`. Per the evidence bar this makes FASD ONE a **LEAD, not a FIND**.
- **Ages:** not stated.
- **Cost:** not stated.
- **How to apply:** `Application: Visit website`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=112311` **LOADED-OK** (200, 63,957 B) · parent `https://www.centralhealthline.ca/listServices.aspx?id=10212` **LOADED-OK** (200, 45,949 B).
- **Contact:** info@fasdontario.ca · c/o Girls Incorporated of Durham, 398 Bayly St W, suite 1, Ajax, ON **L1S 1P1**. **Postal note:** L1S = Ajax (Durham) — `L` but not York.
- **Currency evidence:** "last completely updated on **August 19, 2025**".
- **⚠️ York gap, and it is the sharpest negative result of this sweep:** the record's own enumerated lists of Ontario FASD **diagnostic clinics** and **caregiver support groups** name Toronto, Durham (Grandview), Halton, Hamilton, Guelph, Waterloo, London, Niagara, Windsor-Essex, Peterborough, Kingston, North Bay, Thunder Bay, Lindsay-Kawartha, Mount Forest, North Hastings, CHEO/Ottawa — and **no York Region entry of either kind**. The nearest listed caregiver group is "FASworld Family FASD Support Group - Toronto".
- **Confidence:** MEDIUM as an entity; **LOW for York-specific value.**
- **Provenance:** centralhealthline.ca leaf 10212 (only 2 records on the leaf; the other is an unrelated hospital pregnancy clinic).

### C8 — Brain Injury Association of York Region (BIAYR)  [BRAIN INJURY] ★ YORK-LOCAL, TOP FIND
- **Name:** Brain Injury Association of York Region
- **What it is:** A York-Region condition association run for survivors *and caregivers*: survivor and caregiver support groups, regular virtual and in-person programming, an educational talk series, awareness/education/advocacy.
- **Who runs it:** BIAYR itself. Named officers on the record: **Tazmeen Lalani – Chairperson/President (taz@biayr.org)**, **Rachel Greenwood – Vice Chair (rachel@biayr.org)**.
- **Catchment (source's words):** `Area Served: **York Region**` — a genuinely York-incorporated body, not a provincial arm.
- **Disability hook (QUOTED eligibility prose):** "Persons with brain injury and their families or caregivers"
- **Ages:** none stated → not age-gated; in-population.
- **Cost:** `Fees: None`
- **How to apply:** no referral field; `Hours: Visit website for programming calendar`.
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=132001` **LOADED-OK** · own site `https://www.biayr.org` — see hunt record · parent index `https://www.centralhealthline.ca/listServices.aspx?id=10385` **LOADED-OK**.
- **Contact:** **437-673-2067 · info@biayr.org** · 1136 Centre Street, Unit 354, Thornhill, ON **L4J 3M8** (`Location: Vaughan (Concord)`). **POSTAL CHECK: L4J = Thornhill/Vaughan, York Region. PASSES.**
- **Currency evidence:** "last completely updated on **September 30, 2025**"; record footer shows the newer "© 2026, Ontario Health atHome" stamp used on actively-maintained records.
- **Confidence:** **HIGH** — independently listed on a source that is not itself, York catchment in the source's own words, quoted caregiver-inclusive eligibility, verifiable phone + email + street address, dated.
- **Provenance:** centralhealthline.ca leaf 10385 (Acquired Brain Injury).

### C9 — York-Simcoe Brain Injury Services (Mackenzie Health × March of Dimes Canada)  [BRAIN INJURY] ★ YORK-LOCAL
- **Name:** York-Simcoe Brain Injury Services
- **What it is:** ABI case coordination + comprehensive functional assessment + individualized service plan, delivered by Program Consultants, Case Managers and Rehabilitation Workers. Record adds: "Mackenzie Health, through York-Simcoe Brain Injury Services, also offers **Adult Day Programs for people with acquired brain injuries at three locations within York Region**."
- **Who runs it:** stated verbatim — "**Partnership between Mackenzie Health and March of Dimes Canada**". A second office record exists (York-Simcoe Brain Injury Services - Barrie Office, id 207609).
- **Catchment (source's words):** `Area Served: **York Region and Simcoe County**`
- **Disability hook (QUOTED eligibility prose):** "Require medical documentation of an acquired brain injury and be 16 years of age and older". The record also defines the boundary: "Acquired brain injury is damage to the brain which occurs after birth as a result of a traumatic or non-traumatic event * Causes include assaults, motor vehicle accident, falls, infections and anoxia * **ABI is not related to a congenital disorder, developmental disabilities or progressive diseases such as Alzheimer's or Huntington's**" — a hard exclusion worth carrying into Layer 1, because it means this program does NOT serve congenital/developmental clients.
- **Ages:** **16+**, quoted above. Lower bound 16 → the 0–15 slice is excluded; 16–65 in.
- **Cost:** `Fees: None`
- **How to apply:** `Application: Self referral, professionals, family members or others with client consent`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=132052` **LOADED-OK** · Barrie office `…?id=207609` (listed, not opened) · parent leaf 10385 **LOADED-OK**.
- **Contact:** **905-773-3038 · toll-free 1-800-362-7793 · fax 905-773-5176 · ysbis@mackenziehealth.ca** · 13311 Yonge St, Suite 202, Richmond Hill, ON **L4E 3L6**. Named staff: Brigitte MacKay – Program Coordinator (ext 6201); Jen Godsoe – Coordinator (ext 6207). **POSTAL CHECK: L4E = Richmond Hill, York Region. PASSES.**
- **Currency evidence:** "last completely updated on **June 12, 2026**" — 2 months old, the freshest record in this whole sweep.
- **Confidence:** **HIGH**.
- **Provenance:** centralhealthline.ca leaf 10385.

### C10 — March of Dimes Canada – Richmond Hill – Brain Injury Outreach Groups and Case Management (York Region & Simcoe County)  [BRAIN INJURY] ★ YORK-LOCAL
- **Name:** March of Dimes Canada - Richmond Hill - Brain Injury Outreach Groups and Case Management - York Region and Simcoe County
- **What it is:** Peer/outreach groups for adults living with the effects of brain injury or **aphasia** — coping strategies, ABI education, socialisation — "groups are offered throughout Simcoe county and York Region", plus case management.
- **Who runs it:** March of Dimes Canada, Richmond Hill office (the same 13311 Yonge St address as C9, Suite 203 — the two are co-located partners).
- **Catchment (source's words):** `Area Served: **York Region and Simcoe County**`
- **Disability hook (QUOTED eligibility prose):** "Must be at least 16 years of age or older, living with the effects of a Brain Injury * **Must have OHIP coverage**"
- **Ages:** **16+** (quoted). 16–65 in.
- **Cost:** `Fees: None`
- **How to apply:** `Application: Self, family, or advocate and completion of ABI group Application`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=131074` **LOADED-OK** · sibling records seen on the same leaf: `…?id=131073` (MODC Richmond Hill parent), `…?id=131076` (MODC Richmond Hill – **Newmarket – Brain Injury Supportive Housing Program**).
- **Contact:** **905-773-7758 · 1-800-567-0315 · fax 905-773-5176 · info@marchofdimes.ca** · named navigator **Lyndsy Moffitt, Community Services Navigator, 905-773-7758 ext 6216, lmoffitt@marchofdimes.ca** · 13311 Yonge St, Suite 203, Richmond Hill, ON **L4E 3L6**. **POSTAL CHECK: L4E = Richmond Hill, York Region. PASSES.**
- **Currency evidence:** "last completely updated on **May 19, 2026**".
- **Confidence:** **HIGH**.
- **Provenance:** centralhealthline.ca leaf 10385; cross-listed on leaf 10892 (Diseases and Conditions Support Groups).

### C11 — Huntington Society of Canada — Resource Centre, Toronto and York Region  [RARE / GENETIC DISEASE] ★ YORK-BASED, TOP FIND
- **Name:** Huntington Society of Canada - Resource Centre - Toronto and York Region
- **What it is:** A **family services team of registered social workers** serving people with HD, people at risk, people with or without the genetic mutation, caregivers and family members. Services: information and education; individual short-term counselling; support groups; linkages to HD clinics, social services and community programs.
- **Who runs it:** Huntington Society of Canada. Named local director: **Rozalia Andrejas, RSW — Resource Centre Director, Toronto and York Region (randrejas@huntingtonsociety.ca)**; national: Sheri Mayhew, RSW, National Director, Family Services.
- **Catchment (source's words):** `Area Served: **York Region and Toronto**` — and the record's *address line is literally* `Richmond Hill, ON`. This is the one rare-disease body in my scope with a **York-based** delivery arm.
- **Disability hook (QUOTED eligibility prose):** "Individuals and families affected by Huntington disease"
- **Ages:** none stated → not age-gated. Adult-onset HD typically presents 30s–50s, i.e. **squarely under 65** — and juvenile HD exists, so the paediatric end is real too.
- **Cost:** `Fees: None`
- **How to apply:** `Meetings: Please contact the Resource Centre Director to obtain current support group options or complete this online form and someone will get back to you`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=130843` **LOADED-OK** · national parent record `…?id=13204` (listed, not opened) · parent leaf `https://www.centralhealthline.ca/listServices.aspx?id=10367` (Genetic Disorders) **LOADED-OK**.
- **Contact:** **1-800-998-7398 ext 206 · info@huntingtonsociety.ca** · address given as **Richmond Hill, ON** (no street number published). Hours Mon–Fri 9am–5pm.
- **Currency evidence:** "last completely updated on **February 26, 2026**".
- **Confidence:** **HIGH** (only weakness: no street address published, but a named local director + direct extension + York catchment in the source's words more than clear the contact bar).
- **Provenance:** centralhealthline.ca leaf 10367 (Genetic Disorders); cross-listed on leaf 10892.

### C12 — March of Dimes Canada – Richmond Hill – Aphasia and Communication Disabilities Program (ACDP)  [STROKE / APHASIA UNDER 65] ★ YORK-LOCAL, 4 York sites
- **Name:** March of Dimes Canada - Richmond Hill - Aphasia and Communication Disabilities Program
- **What it is:** Weekly therapeutic day programming for adults with aphasia and other communication disabilities. Description (quoted): "weekly therapeutic programming for adults (18 years and older) with aphasia and other communication disabilities caused by **stroke, brain injury, or brain illness such as Primary Progressive Aphasia, Parkinson's Disease or Multiple Sclerosis** where individuals experience difficulties to talk, to understand spoken words as well as to read and write". Adult conversation groups, Life History Communication books, communication aids, plus information/referral, advocacy, and "workshops for clients, **families**, and volunteers".
- **Who runs it:** March of Dimes Canada, Richmond Hill office.
- **Catchment (source's words):** parent program record says `Area Served: Central Ontario` — **but the program's own "Services and Programs" list names four delivery sites and all four are in York Region: Maple · Newmarket · Stouffville · Vaughan.** Each has its own record (ids 132048 Maple, 173017 Newmarket, 173013 Stouffville, 132050 Vaughan).
- **Disability hook (QUOTED eligibility prose):** "Adults 18 years and older with aphasia or related communication disorders following stroke, brain injury or brain illness * contact Aphasia Communication Disabilities Program, Speech Language Pathologist Consultant regarding eligibility criteria"
- **Ages:** **18+** (quoted). 18–65 in.
- **Cost:** `Fees: Set fee * subsidy available for eligible participants` — a fee program with subsidy, worth carrying as such.
- **How to apply:** `Application: Contact Ontario Health atHome or find referral form on www.marchofdimes.ca/acdp`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=132051` **LOADED-OK** · site records 132048 / 132050 / 173013 / 173017 (enumerated from leaf 10764, not individually opened) · parent leaf `https://www.centralhealthline.ca/listServices.aspx?id=10764` (Speech and Language) **LOADED-OK**; also on leaf 10691 (Stroke) **LOADED-OK**.
- **Contact:** **343-597-4214 · 1-800-567-0315 ext 6217 · fax 1-844-990-4160 · acdp@marchofdimes.ca** · 13311 Yonge St, Suite 202, Richmond Hill, ON **L4E 3L6**. **POSTAL CHECK: L4E = Richmond Hill, York Region. PASSES.**
- **Currency evidence:** "last completely updated on **June 1, 2026**".
- **Confidence:** **HIGH**.
- **Provenance:** centralhealthline.ca leaves 10764 + 10691.

### C13 — Alzheimer Society of York Region — **Young-Onset Caregiver Support Group**  [ALZHEIMER, UNDER-65 STREAM — conditional MET] ★ YORK-LOCAL
My brief said to include Alzheimer Society York Region **only if** it has an under-65 young-onset stream, and to quote the prose. **It does. Quoted below.**
- **Name:** Alzheimer Society of York Region - Young-Onset Caregiver Support Group
- **What it is:** Monthly virtual peer support group for caregivers of people with young-onset dementia, plus education/training. Description (quoted): "**Individual diagnosed younger than 65 years** * peer support groups, education, and training for family members, service providers, and caregivers * sessions may include information such as advanced directives and safety issues"
- **Who runs it:** Alzheimer Society of York Region (parent record id 132117; also has Georgina Office 132120 and Vaughan Office 132121).
- **Catchment (source's words):** `Area Served: **York Region**` (on both the group record and the parent org record).
- **Disability hook (QUOTED eligibility prose):** "**People who regularly provide physical, social, or emotional supports to people diagnosed with Alzheimer's Disease and related dementias younger than 65 years of age**"
- **Ages:** care receiver **younger than 65** — explicitly in-population, and this is the exact prose the conditional required.
- **Cost:** `Fees: Free`
- **How to apply:** `Application: Email or call to register * no referral required`. Meetings prose: "Meet with your peer virtually … using Zoom * Zoom meeting ID and password will be provided upon confirmation or registration."
- **URLs:** group `https://www.centralhealthline.ca/displayService.aspx?id=201711` **LOADED-OK** · parent org `…?id=132117` **LOADED-OK** · parent leaf `https://www.centralhealthline.ca/listServices.aspx?id=10329` **LOADED-OK**.
- **Contact:** **905-726-3477 · toll-free 1-888-414-5550 · fax 905-726-1917 · info@alzheimer-york.com** · named staff **Cassandra Calbert, Social Work Manager, 905-726-3477, ccalbert@alzheimer-york.com** · 240 Edward St, Unit 2, Aurora, ON **L4G 3S9**. **POSTAL CHECK: L4G = Aurora, York Region. PASSES.**
- **Currency evidence:** "last completely updated on **September 25, 2025**"; meeting cadence stated as "Second Tue of each month 1pm-2:30pm".
- **⚠️ Sibling caution:** the adjacent **"Young Adult Caregiver Support Group" (id 201713)** carries a live banner: "**Service Update: Support group currently on hold, call the office for updates.**" That one is a LEAD, not a find — do not carry it as active. This is exactly the kind of state a one-index sweep would miss.
- **Confidence:** **HIGH**.
- **Provenance:** centralhealthline.ca leaf 10329; sub-record links extracted from the parent org record's own program list.

### C14 — Sickle Cell Awareness Group of Ontario (SCAGO)  [SICKLE CELL — opportunistic]
- **Name:** Sickle Cell Awareness Group of Ontario
- **What it is:** Public education, advocacy, resources and e-learning, counselling and community service supports, **scholarships for youth (application available online)**.
- **Who runs it:** SCAGO.
- **Catchment (source's words):** `Area Served: Ontario` → York in catchment. No York arm.
- **Disability hook (QUOTED eligibility prose):** "Individuals living with sickle cell anemia, their families and caregivers * general public for information"
- **Ages:** not gated; youth scholarship stream explicitly for youth.
- **Cost (quoted):** "$30 per year for individual membership / $50 per year for family / $100 per year for organizations"
- **How to apply:** `Application: No referral required * visit website`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=144513` **LOADED-OK** · parent leaves 10367 (Genetic Disorders) and 10519 (Blood Disorders) both **LOADED-OK**.
- **Contact:** **GTA: 416-745-4267 · info@sicklecellanemia.ca** · 5109 Steeles Ave W, Suite 330, North York, ON **M9L 2Y8**. **M-POSTAL FLAG: M9L = Toronto (North York), NOT York Region** — another Steeles-corridor collision the rule catches.
- **Currency evidence:** "last completely updated on **December 14, 2025**".
- **Confidence:** MEDIUM-HIGH — clean provincial catchment covering York, but no local arm.
- **Provenance:** centralhealthline.ca leaves 10367 + 10519.

### C15 — Hemophilia Ontario – Toronto and Central Ontario Region  [HEMOPHILIA — opportunistic] — LEAD (catchment not explicit for York)
- **Name:** Hemophilia Ontario - Toronto and Central Ontario Region
- **What it is:** "Provides support, counselling and information for people with bleeding disorders" — the regional chapter of the provincial body (provincial parent record id 35343).
- **Catchment (source's words):** `Area Served: **Toronto and area**`. The **region name** says "Toronto and Central Ontario Region", which would ordinarily include York — **but the index's own catchment field says only "Toronto and area", which does not name York Region.** Per my evidence bar (test 3: documented catchment *in the source's own words*), this is a **LEAD, not a FIND**, pending the chapter's own regional-boundary statement.
- **Disability hook (QUOTED eligibility prose):** "Individuals with bleeding disorders" — present, but note it does **not** name families/caregivers.
- **Ages:** not gated.
- **Cost:** `Fees: Free`
- **How to apply:** `Application: **Services available to members only** * call to apply`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=162386` **LOADED-OK** · provincial parent `…?id=35343` (listed, not opened) · parent leaf 10519 **LOADED-OK**.
- **Contact:** **416-972-0641 · 1-888-838-8846 · fax 1-888-958-0307 · info@hemophilia.on.ca** · ED **Debra Thomson, dthomson@hemophilia.on.ca** · 10 Milner Business Court, Suite 300, Scarborough, ON **M1B 3C6**. **M-POSTAL FLAG: Toronto (Scarborough).**
- **Currency evidence:** "last completely updated on **July 28, 2026**" — 3 weeks old, the single freshest record I touched.
- **Confidence:** MEDIUM (entity certain; York catchment not stated in the source's words).
- **Provenance:** centralhealthline.ca leaf 10519.

### C16 — Southlake Health – Mental Health Program – Schizophrenia Clinic  [MENTAL HEALTH, York-local] — LEAD `NO-ELIGIBILITY-PROSE`
- **Name:** Southlake Health - Mental Health Program - Schizophrenia Clinic
- **What it is:** Outpatient assessment and treatment planning for people requiring long-acting injectable medication and monitoring. Description (quoted): "The program includes individual, group and **family education**, as well as medicine administration and monitoring."
- **Catchment (source's words):** `Area Served: **Counties: Regional Municipality of York**` — as York-specific as a catchment statement gets.
- **Disability hook:** **NO-ELIGIBILITY-PROSE.** The record has **no `Eligibility / Target Population` field**; it jumps from Service Description to Application. Downgraded to LEAD per the evidence bar.
- **Ages:** not stated; referral form is the **Adult** Outpatient Referral Form → adults.
- **Cost:** not stated (hospital outpatient / OHIP-funded by implication, not by prose).
- **How to apply (quoted):** "Clients referred must have a psychiatrist with admitting privileges at Southlake and/or have affiliation with the clinic. Each referral must be accompanied by a completed Adult Outpatient Referral Form. Call the clinic to request a form." — a **hard gate**: no self-referral.
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=195298` **LOADED-OK** · parent leaf `https://www.centralhealthline.ca/listServices.aspx?id=10406` **LOADED-OK**.
- **Contact:** **905-895-4521 ext 2310 · TTY 905-952-3062 · fax 905-830-5987** · 596 Davis Dr, Newmarket, ON **L3Y 2P9**. **POSTAL CHECK: L3Y = Newmarket, York Region. PASSES.**
- **Currency evidence:** "last completely updated on **July 21, 2025**"; record is maintained by ConnexOntario (footer: "© 2026, ConnexOntario Health Services Information").
- **Confidence:** MEDIUM. It is a clinical service, not a family association — carried because my brief asked for mental-health family bodies and this is the only York-catchment record on the schizophrenia leaf.
- **Provenance:** centralhealthline.ca leaf 10406 — which contains only TWO records total, the other being Institute for Advancements in Mental Health (Oakville).

### C17 — Mackenzie Health – Centre for Behaviour Health Sciences – **FASD Assessment and Diagnostic Collaborative**  [FASD] ★ YORK-LOCAL, TOP FIND — and **invisible to centralhealthline**
This is the single most valuable result of the sweep, and it is a direct payoff of the "check BOTH indexes" rule. centralhealthline's FASD leaf (10212) contains only 2 records and FASD ONE's own province-wide clinic list names **no York clinic**. **211central has one.**
- **Name:** Mackenzie Health — Centre for Behaviour Health Sciences (CBHS). The FASD arm is named on the record as "**Fetal Alcohol Spectrum Disorder (FASD) Assessment and Diagnostic Collaborative**".
- **What it is (quoted):** "Cares for individuals who have a developmental disability with a significant cognitive delay, Autism Spectrum Disorder (ASD) or who are living with the effects of an acquired brain injury". Programs enumerated on the record:
  - "**Fetal Alcohol Spectrum Disorder (FASD) Assessment and Diagnostic Collaborative** — for children, youth and adults **where prenatal exposure to alcohol is suspected**"
  - "Behavioural Services — for children, youth and adults with a developmental disability with a significant cognitive delay showing behaviour challenges interfering with ability to participate in activities of daily living **who reside in York Region or Simcoe County**"
  - "Program for Assessment and Treatment for Healthy Sexuality Clinic (PATHS) — for children, youth and adults with confirmed intellectual disability who have engaged in concerning or offensive sexual behaviour **living in York Region or Simcoe County**"
  - "York-Simcoe Brain Injury Services — for persons **age 16 and older**, diagnosed with an acquired brain injury **living in York Region, Simcoe County or Muskoka** … run in partnership with March of Dimes Canada" (this is C9, seen from the hospital's side)
  - "Acquired Brain Injury (ABI) Adult Day Program — for persons **aged 18 and older**, diagnosed with an acquired brain injury who are medically stable **living in York Region or South Simcoe**"
  - "Adult Day Program — for persons **age 18 and older** with an acquired brain injury **living in York Region** … **3 community locations in Vaughan, Maple and Newmarket**" (this names the "three locations within York Region" that C9's centralhealthline record referred to but did not list)
- **Who runs it:** Mackenzie Health (York Region's hospital corporation).
- **Catchment (source's words):** `Service Area(s): **Muskoka District · Simcoe County · York Region**`, with per-program residency conditions quoted above.
- **Disability hook (QUOTED eligibility prose):** "Individuals with a developmental disability, and/or an acquired brain injury; see description for additional eligibility information" — plus each program's own quoted residency/diagnosis line.
- **Ages:** FASD collaborative = "children, youth and adults" (no bound). Brain-injury streams 16+ / 18+. All in-population.
- **Cost:** `Fees: **None**`
- **How to apply (quoted):** "Behavioural Services for adults, call Developmental Services Ontario, 1-855-277-2121; for children living in York Region, call 905-773-2362 or 1-888-557-5550 / York Simcoe Brain Injury Services, ABI Adult Day Program and Adult Day Program, call 905-773-3038 or 1-800-362-7793 / PATHS, to refer an adult, call DSO at 1-855-277-2121; to refer a child living in York Region, contact 905-773-2362 or 1-888-557-5550"
- **URLs:** `https://211central.ca/record/69802673/` **LOADED-OK** (HTTP 200, 59,049 B — 211central *record* pages are server-rendered even though its *results list* is JS-only).
- **Contact:** **905-773-2362 (Behavioural Sciences) · toll-free 1-855-557-5550 · fax 905-773-8499** · Pateras Plaza, 13311 Yonge St, Richmond Hill, ON **L4E 3L6** (cross street Yonge St and Bloomington Rd). Fully Accessible. Mon–Fri 8:30am–4:30pm. **POSTAL CHECK: L4E = Richmond Hill, York Region. PASSES.**
- **Currency evidence:** `Last Updated On: **March 3, 2026**`.
- **Confidence:** **HIGH**.
- **Provenance:** 211central.ca, reached by keyword query `FASD` with a York Region location (see hunt record). **Not present on centralhealthline's FASD leaf** — a demonstrated index divergence.

### C18 — Parents For Children's Mental Health (PCMH) Peer Support — **York/Aurora chapter**  [MENTAL-HEALTH PARENT ASSOCIATION] ★ YORK-LOCAL — but stale, see caution
- **Name:** Parents For Children's Mental Health Peer Support - York/Aurora (program of **Children's Mental Health Ontario**)
- **What it is (quoted):** "Peer support groups for parents and caregivers in regions across Ontario. The groups are led by **volunteer Chapter Leaders who are parents and caregivers on their own journey supporting their child with mental health needs**. Chapters meet regularly providing parents and caregivers a safe and friendly place to connect with others, feel heard and get help navigating the child and youth mental health system."
- **Who runs it:** Children's Mental Health Ontario (CMHO), volunteer-led locally.
- **Catchment (source's words):** `Area Served: **Counties: Regional Municipality of York**`
- **Disability hook (QUOTED eligibility prose):** "**Caregivers Only ; Families Only**" — the eligibility field is caregiver-scoped. Note this is a *caregiver* eligibility, not a care-receiver diagnosis gate; the care receiver is "their child with mental health needs" per the description.
- **Ages:** child/youth mental health → in-population.
- **Cost:** not stated (peer support, volunteer-led).
- **How to apply:** `Application: Please call, email or visit the website to find a peer support chapter near you.`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=218531` **LOADED-OK** · parent leaf `https://www.centralhealthline.ca/listServices.aspx?id=11238` (Mental Health Peer and Family Programs) **LOADED-OK** · `https://pcmh.ca/` **connection failure over HTTPS (curl exit, HTTP=000)** → registry fallback used: `http://www.pcmh.ca/` returns **302 → http://family.cmho.org/**, which resolves **200 (final https://family.cmho.org/)**. So the old PCMH domain is alive but now redirects into CMHO's family site.
- **Contact:** **416-921-2109 ext 128 · yorkaurora@pcmh.ca** · Aurora Town Hall, 100 John West Way, Aurora, ON **L4G 6J1**. **POSTAL CHECK: L4G = Aurora, York Region. PASSES.**
- **Currency evidence:** ⚠️ **FAILS. "last completely updated on June 6, 2023"** — and I ran the org's own registry down to settle it.
- **🔴 VERIFIED ABSENCE — the York/Aurora chapter no longer exists. Method (registry, not another domain probe):** `pcmh.ca` over HTTPS gave a connection failure (HTTP 000); rather than re-probe, I followed the redirect chain — `http://www.pcmh.ca/` → **302 → `http://family.cmho.org/`** → 200. CMHO's family site (now branded "**Caregiver Connection**") publishes a live chapter directory at **`https://family.cmho.org/find-a-peer-support-chapter/` — LOADED-OK**, which enumerates **16 chapters**: Algoma · Brantford · Burlington · Cochrane-Timiskaming · Durham (*"currently on pause"*) · Guelph · Hamilton · Kenora/Rainy River · London · Nipissing–Parry Sound · Oxford County · Sudbury · Thunder Bay · Toronto · Waterloo (*"seeking volunteers"*) · Windsor. **York / Aurora / Newmarket / Markham / Vaughan / Richmond Hill appear nowhere on it.** The pattern `<region>@pcmh.ca` is still in use for the live chapters (e.g. `toronto@pcmh.ca`), which makes `yorkaurora@pcmh.ca` a plausibly-still-routing address for a chapter that is no longer listed.
- **Confidence:** **LOW — do NOT carry as a live York row.** It clears five evidence tests but fails test 6 outright, and the organisation's own current directory contradicts it. Correct treatment: the nearest live PCMH/Caregiver Connection chapter for a York family is **Toronto (virtual), toronto@pcmh.ca**.
- **Provenance:** centralhealthline.ca leaf 11238 (stale record) refuted by family.cmho.org's own chapter directory.

### C19 — Krasman Centre — Family Support Program  [MENTAL-HEALTH FAMILY SUPPORT] ★ YORK-BASED
- **Name:** Krasman Centre - Family Support Program
- **What it is (quoted):** "Offers support and resources services to families of individuals recovering from mental health issues."
- **Who runs it:** Krasman Centre (peer-run, Richmond Hill). Sibling York records on the same leaf: Warm Line and Peer Crisis Support (194706), Peer Support Drop-In Richmond Hill – Yonge Street (194707), **York Region Peer Support Outreach (194708)**, Peer Support Drop-In Richmond Hill – Essex Avenue (226586).
- **Catchment (source's words):** `Area Served: **LHINs: Central**` — the Central LHIN footprint contains York Region; the sibling record 194708 is titled "York Region Peer Support Outreach", which pins the local delivery.
- **Disability hook (QUOTED eligibility prose):** "**Caregivers Only ; Families Only**"
- **Ages:** not stated.
- **Cost:** not stated.
- **How to apply:** `Application: Self- referrals and family referrals are accepted. Please contact the program or visit the website for groups dates and times.`
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=198077` **LOADED-OK** · parent leaf 11238 **LOADED-OK**.
- **Contact:** **416-230-3639 · fax 905-780-1960** · krasmancentre.com · 10121 Yonge St, Richmond Hill, ON **L4C 1T7**. `Hours: Daily 24 hours`. **POSTAL CHECK: L4C = Richmond Hill, York Region. PASSES.**
- **Currency evidence:** "last completely updated on **February 13, 2026**".
- **Confidence:** **HIGH** for the record; note this is a general mental-health family program, not condition-specific — flagged in case another agent's axis already carries Krasman.
- **Provenance:** centralhealthline.ca leaf 11238.

### C20 — Tourette Canada national virtual support groups (incl. **"Moms of Children with Tourette Syndrome"**)  [TOURETTE — the actual York-accessible offering]
Because there is **no York chapter** (see §2 verified absence), the York-reachable Tourette offering is Tourette Canada's national virtual groups, listed on its own Programs and Services page:
- "**Moms of Children with Tourette Syndrome** — This support group offers a safe, confidential and encouraging environment for moms who have children, of any age, living with Tourette Syndrome … We now meet **every Monday** at 8pm EST" — a *parent* group, which is exactly the axis I was assigned.
- "Adults with Tourette Syndrome — … every **Tuesday** night at 8pm EST … connect with other adults throughout Canada"
- "**Youth Hangout (13-18)** — … for youth between the ages of 13 and 18 living with Tourette Syndrome … If you are a **parent of a youth**, or a youth interested in joining our virtual group please reach out and join us every **Wednesday** night at 8pm EST"
- "General Tourette Support Group — Anyone and everyone across Canada is welcome"
- **Catchment:** national/virtual ("throughout Canada", "across Canada") → York residents can join; there is nothing York-located.
- **Ages:** Youth Hangout **13–18** stated; others unbounded.
- **Cost:** parent record — "Membership fee available * no fee for information or meetings".
- **URLs:** `https://tourette.ca/` **LOADED-OK** (200) · `https://tourette.ca/programs-services/support-groups/` **LOADED-OK** (200, 194,979 B) · `https://tourette.ca/chapters/` **404**.
- **Currency evidence:** the site's own navigation carries "**April 2026 – Call for Board Nominations**" → the site is maintained into 2026.
- **Confidence:** MEDIUM-HIGH (national virtual; nothing York-specific).
- **Provenance:** tourette.ca's own Programs and Services page + centralhealthline record 15956.

