# Waterloo Region — sub-agent B — provincial/federal programme → LOCAL DELIVERY AGENT
## Scope: children's/youth cluster (OAP, IDP, PSL, coordinated access/SmartStart, KidsAbility CTC, SSAH)
Status: **COMPLETE** — 2026-08-21. Sub-agent B (Opus). 48 tool calls, 2 of 25 WebSearch used.

## SUMMARY — the six brief items, answered
| # | Question | Answer | Conf |
|---|---|---|---|
| 1 | OAP local delivery | **AccessOAP/Accerta** provincially (1-833-425-2445). Locally **KidsAbility** delivers FFS + Entry to School + Caregiver-Mediated Early Years (SCERTS). **Its ABA is PAUSED since 2026-01-01.** Provider directory blocked → private-provider enumeration UNSETTLED | high / high / n-a |
| 2 | Infant & Child Development | **KW HABILITATION** — 99 Ottawa St S, Kitchener N2G 3S8 · 519-744-6307 ext 1204 (also 519-964-2227 ext 101) · icdp@kwhab.ca. **Home-based; names 13 township communities** | high |
| 3 | Preschool Speech & Language | **KidsAbility** — intake 519-886-8886 **ext. 1214**. **NOT the same body as ICDP** | high |
| 4 | Coordinated access / SmartStart | **YES — KidsAbility IS the SmartStart Hub.** Hub = CTC, one body. No separate network entity | high |
| 5 | KidsAbility CTC | 5 sites (Waterloo/Kitchener/Cambridge/Guelph/Palmerston). **Zero township sites.** Self-referral. Waitlist exists, unquantified | high |
| 6 | SSAH processing | **MCCSS CENTRAL region — Mississauga office**, 6733 Mississauga Rd Ste 200 · 1-877-832-2818. **No local agent for approval.** (Brief's "Central West" premise was wrong — that's DSO, not MCCSS) | high |

**NEW ROWS: ~10.  CATCHMENT EDITS TO EXISTING ROWS: 4 (ErinoakKids, Kerry's Place ×7 programmes, DSO CW, EmployNext).**

---
Started 2026-08-21.

## Log

## 0. REPO BASELINE (grep run first, per protocol)
Repo: /Users/michaelkovacs/Developer/Antonio — `data/local_resources.csv` (244 rows), `data/programs.csv` (508 rows).

- `grep -ic KidsAbility` → **0 in both CSVs.** KidsAbility is NOT carried at all. Every KidsAbility finding below is a NEW ROW.
- No Waterloo-Region children's program row of any kind exists. `serves_municipalities` never contains Kitchener / Waterloo / Cambridge / North Dumfries / Wellesley / Wilmot / Woolwich anywhere in `programs.csv`.
- Comparable rows we DO carry (the template to match): ErinoakKids (Peel/Halton CTC) — `loc_erinoakkids`, `service_system_role=ctc_name`, plus `prog_erinoak_smartstart_hub`, `prog_erinoak_preschool_speech_language`, `prog_erinoak_oap_delivery`, `prog_erinoak_ssah_fund_management`. Hamilton — `prog_hamilton_smartstart_hub`, `prog_early_words`, `prog_rjchc_infant_parent`. So the schema shape for Waterloo is already proven.

### CATCHMENT-MISMATCH FLAGS (rows we carry whose filter omits Waterloo) — EDITS, not new rows
**(a) `loc_dsocwr` — Developmental Services Ontario Central West Region.**
- Value we carry: `service_system_region = "Central West (Peel, Halton, Dufferin, Wellington, Waterloo)"` but `serves_municipalities = Mississauga|Brampton|Caledon|Oakville|Burlington|Milton|Halton Hills` — **Waterloo Region's seven municipalities are absent from the filter while the region string names Waterloo.**
- Our own row is self-contradictory. Adult (18+) so it is outside my children's cluster, but it is a live routing defect for Waterloo users and belongs to whichever sub-agent owns DSO. Flagging, not fixing.

**(b) `loc_employnext` — EmployNext, Employment Ontario service system manager.**
- Value we carry: `service_system_region = "Kitchener-Waterloo-Barrie (Employment Ontario)"`, `serves_municipalities` = **Simcoe County municipalities only** (Orillia|Wasaga Beach|Collingwood|...|Severn). The row is literally named for Kitchener-Waterloo and serves zero Waterloo municipalities.
- Same class as (a). Flagged for the employment sub-agent.

**(c) `loc_karis` — Karis Disability Services.** `service_system_region` names "West (Halton-Peel, Hamilton-Niagara & **Waterloo**-Wellington)" but `serves_municipalities` omits all seven Waterloo municipalities. Lower-value than (a)/(b) (the region string is a quoted ministry-region label, not a service claim) but same shape.

## 1. WEB WORK LOG

### KidsAbility — sitemap enumeration (method note)
`https://www.kidsability.ca/robots.txt` → **LOADED-OK** (HTTP 200, 14 bytes, `User-agent: *` with no Disallow).
`https://www.kidsability.ca/sitemap.xml` → **LOADED-OK** (HTTP 200, 15,848 bytes). Enumerated the whole register, did NOT grep it for "Waterloo".
**Currency evidence (strongest available):** the sitemap body carries `<!-- Sitemap is generated on 2026-08-21 09:51:15 GMT -->` — i.e. regenerated the morning of the day I read it. The site is live and actively maintained.
Note: there is **no `/locations/` or `/our-locations/` path in the register.** Sites live under `/about-us/contact-us/`. This is the relaunch trap the brief warned about — guessing `/Our-Locations` would have 404'd and read as "no locations published."
No township-named path exists in the register (no `elmira/`, `new-hamburg/`, `ayr/`, `wellesley/`, `baden/`, `st-jacobs/`). The one rural path is `/rural-autism-services/`.

---

## ENTITY 1 — KidsAbility Centre for Child Development (the Children's Treatment Centre)

**What it is:** Ontario Children's Treatment Centre (CTC) for Waterloo Region and Wellington County. Delivers the region's rehab (OT/PT/SLP), autism/ABA, Preschool Speech and Language, Infant Hearing, Blind-Low Vision, augmentative communication, seating and mobility, school-based rehabilitation, plus a Section 68 school.
**Who runs it:** KidsAbility Centre for Child Development (independent charity; MCCSS/Ministry of Health funded). Also runs KidsAbility Foundation and KidsAbility School.
**Which municipality:** headquartered **Waterloo**; sites in Waterloo, Kitchener, Cambridge (+ Guelph, Palmerston outside Waterloo Region).

### 1a. ALL SITES — full addresses, from `/about-us/contact-us/` (LOADED-OK, HTTP 200, 316,993 bytes; text quoted below is read from the body, not inferred)

| Site | Address | In Waterloo Region? |
|---|---|---|
| **Waterloo** (head office) | 500 Hallmark Drive, Waterloo, ON N2K 3P5 | yes (City of Waterloo) |
| **Kitchener** | 4273 King Street East, Unit B, Kitchener, ON N2P 2E9 | yes (City of Kitchener) |
| **Cambridge** | 887 Langs Drive, Cambridge, ON N3H 5K4 | yes (City of Cambridge) |
| **Guelph** | 503 Imperial Road North, Unit 7, Guelph, ON N1H 6T9 | no — Wellington |
| **Palmerston** | 215 William Street, Palmerston, ON — "Located in the Palmerston EarlyOn Centre", **"By appointment only"** | no — Wellington (Town of Minto) |

Reception hours, quoted, identical at Waterloo/Kitchener/Cambridge/Guelph: "Monday to Thursday: 8 a.m. to 6 p.m. / Friday: 8 a.m. to 4:30 p.m." plus "Clients and families arriving outside of these hours will be met by their therapist."

**Phones (quoted from the same page):**
- General Enquiries: **519-886-8886 or 1-888-372-2259**; Fax 519-886-7292; info@kidsability.ca
- KidsAbility Foundation: 519-886-8886 ext. 1050; Fax 519-886-0105; foundationoffice@kidsability.ca
- **KidsAbility School: 519-886-1960**; Fax 519-885-6222; jcotter@kidsability.ca
- Media: media@kidsability.ca

### 1b. **THE TOWNSHIP ANSWER — the finding the brief asked for**
**KidsAbility publishes NO site in North Dumfries, Wellesley, Wilmot or Woolwich.** All three Waterloo-Region sites are in the three cities (Waterloo, Kitchener, Cambridge). A family in Ayr, Wellesley village, St. Clements, Linwood, Hawkesville, Heidelberg, New Hamburg, Baden, New Dundee, St. Agatha, Petersburg, Elmira, St. Jacobs, Breslau, Conestogo, Bloomingdale or Maryhill **travels to a city site** for centre-based service.

**The one partial exception, and it is narrow.** `https://www.kidsability.ca/rural-autism-services/` → **LOADED-OK** (HTTP 200, 346,661 bytes). Titled "Bringing Life-Changing ABA Therapy to Rural Communities / Supporting Families of Children with Autism in Waterloo Region and Wellington County", programme name **"KidsAbility's Behaviour Support Services: Expanding Horizons Project"**. Quoted catchment sentence:
> "KidsAbility is proud to extend our Applied Behaviour Analysis (ABA) services to rural communities across Wellington County and Waterloo Region, including Palmerston, Drayton, Arthur, Elora, Fergus, Erin, and **Elmira**."

**Of that list exactly ONE place is in Waterloo Region — Elmira (Township of Woolwich).** Drayton, Arthur, Elora, Fergus, Erin, Palmerston are all Wellington County. **Wellesley, Wilmot and North Dumfries are named nowhere on the rural page.** So the rural outreach is a Wellington-weighted programme with a single Waterloo-Region toehold, and three of the region's four townships get no named rural presence at all. That is the honest, non-uniform label.

**Caveat on this page's currency (why I rate it medium, not high):** its only dated content is a stale event — "Mount Forest / Thursday, November 28, 2024". No 2026 date on the page. The rural programme's *current* operating status is NOT settled by this page; the catchment list is what I am recording, not a claim that outreach is running today.

**Cost/funding for the rural ABA specifically (quoted):** "This service can be purchased using your Ontario Autism Program funding, out-of-pocket or other sources such as private insurance when available." and "Our Goal Planning Specialist will work with you to find a package that best suits your child's goals and your budget." Diagnosis is explicitly NOT required: "No, your child doesn't need a diagnosis." Intake = a free 30-minute consultation call with a "Goal Planning Specialist."
**This is a FEE-FOR-SERVICE / OAP-purchased line, not a free CTC service.** Important for a caregiver: the rural ABA is something you buy with OAP money, not an entitlement.

**Already carried?** `grep -i kidsability data/*.csv` → **0 hits. Entirely new.**

### 1c. CATCHMENT IN ITS OWN WORDS (the brief asked for the quoted sentence)
KidsAbility does **not** publish a single tidy "we serve X" catchment sentence. What it publishes instead, quoted verbatim from three pages, and together these are the catchment:

1. From `/about-us/` (LOADED-OK, HTTP 200, 323,845 bytes) — the age range and volume, not the geography:
   > "At KidsAbility, we support over 17,000 children and youth to reach their communication, social, physical and behavioural goals each year."
   > "By providing early, family-centered support **from birth to age 21**, we help children and youth reach key developmental milestones…"
   > "Founded by Rotary in 1957, KidsAbility is funded through the **Ministry of Children, Community and Social Services**, valued community partners, **purchased-service options** and the generous support of our community."

2. From `/rural-autism-services/` — the explicit two-county statement:
   > "Supporting Families of Children with Autism in **Waterloo Region and Wellington County**"

3. From `/programs-services/intake-referrals/` — the **negative** boundary, which is the operationally important one:
   > "**Attention Guelph Wellington Parents & Caregivers:** Families residing in Guelph & Wellington County, **Here4Kids (Tel: 1-844-454-3711) is the point of entry for all children's developmental services for children ages birth to six years old.**"

**Read this carefully — it is the single most useful routing fact on the page.** KidsAbility serves two counties, but for the **birth-to-six** window the doors are DIFFERENT: Guelph/Wellington families are pushed out to **Here4Kids**, while **Waterloo Region families use KidsAbility's own SmartStart Hub referral.** So "KidsAbility serves Waterloo + Wellington" is true for the org and false for the 0–6 front door. A Waterloo-Region caregiver should not be sent to Here4Kids; a Wellington one should.
**Confidence: high.** Directly quoted from the live intake page body.

---

## ENTITY 2 — **SmartStart Hub — Waterloo Region (hosted by KidsAbility)** ← ANSWERS BRIEF ITEM 4
**Waterloo Region DOES have a SmartStart Hub, and KidsAbility hosts it.** This is not inferred — the intake page's own `<h1>` is **"Intake & Referrals: SmartStart Hub"** and the body says, quoted:
> "**We are a SmartStart Hub!** As a SmartStart Hub, we support and connect families with concerns related to their child's development and day-to-day functioning. Depending on a child or families' needs, services may be provided by KidsAbility **or by other community Partner Agencies**. If you're unsure what services your child requires, or looking for support to navigate community services, please submit a referral below."

**This is simultaneously the answer to "is there a coordinated-access door for children's services in this region?" — yes, and it is the same body as the CTC.** Waterloo Region does not have a separate CTN-style network entity (contrast `loc_ctn_simcoe_york`, which we carry as a distinct `intake_routing` row). Here the Hub and the CTC are one organisation.

**Self-referral is explicitly allowed — quoted:** "As a family member and caregiver, **you can make your own referral for services.**" No physician gate for the general stream.
**The Hub's five focus domains, quoted:** "Mobility", "Daily Living Skills", "Communication", "Social Interaction", "Behavioral Impact: How the child/youth's behaviour affects their participation in activities."
**Ages:** birth to 21 (org-wide); the SmartStart Hub coordinated-access function is the general front door, with the 0–6 boundary noted in 1c.
**Cost:** free (MCCSS-funded core services); the ABA/behaviour packages are separately purchased — see Entity 1b and Entity 4.
**Referral platform:** **Caredove** online forms ("Submit a Referral"), referenced by name on the page for the SBRS stream.
**URLs:** `https://www.kidsability.ca/programs-services/intake-referrals/` — **LOADED-OK** (HTTP 200, 353,278 bytes). Parent `https://www.kidsability.ca/programs-services/` in the sitemap register.
**Contact:** 519-886-8886 / 1-888-372-2259; info@kidsability.ca; Fax 519-886-7292.
**Already carried?** No. We carry `prog_erinoak_smartstart_hub` (Peel) and `prog_hamilton_smartstart_hub` (Hamilton) but **nothing for Waterloo** — this is a NEW ROW that slots straight into an existing proven pattern.
**Confidence: high.**

### 2a. Referral routes by service — the operational table (all quoted from the intake page)
| Service | Who may refer | Route |
|---|---|---|
| SLP / OT / PT / Social Work / Therapeutic Recreation (early years AND school years) | **family self-referral** | online "Submit a Referral" (Caredove) |
| Augmentative Communication Services (ACS) | "All new referrals for ACS must come from a **professional**" — Communication Needs by an SLP; Writing Aids by an OT | ACS referral forms. Re-referral: "Parents may re-refer any time **up to age 18 or high school exit**." |
| **ASD Diagnostic Hub** | "Referrals to the ASD Assessment Team must be made by a **physician**." | signed form by **fax to 519-886-7292**, "Attention: Client Information Systems"; questions **519-886-8886 ext. 1373** |
| Seating and Mobility | "must come from an **Occupational Therapist (OT)**" | fax 519-886-7292, "Attention: Specialized CSA"; re-referral without an OT → **1-888-372-2259 ext. 1373** |
| School Based Rehabilitation Services (SBRS) | "**Schools must submit a referral to KidsAbility directly.** Parents/caregivers must speak with a school principal or teacher to initiate services at school." | Caredove SBRS referral + "SBRS SLP additional information form … completed by the **school board SLP**" |
| Enhanced Support Services (ESS) & **SPOT (Waterloo Region)** | "must be made by an **Early Learning Educator or by a home childcare provider**"; SPOT referrals "must come from licensed Early Learning and Childcare Programs … in collaboration with the Resource Consultant and SPOT clinician" | via the childcare programme |
| OAP Foundational Family Services (FFS) | family, but "Child/youth **must be registered for Ontario Autism Program (OAP) and have an OAP number**" | see Entity 4 |
| OAP **Entry to School (ETS)** | "The ETS program is **by invite only**." + OAP number required | AccessOAP invitation |
| OAP **Caregiver Mediated Early Years (CMEY)** | "The CMEY program is **by invite only**." + OAP number required | AccessOAP invitation |

### 2b. ⚠️ **HIGH-VALUE CATCHMENT EDIT — ErinoakKids is the Waterloo-Region lead for TWO programmes and our row says Peel/Halton only**
Quoted from KidsAbility's own intake page, twice, for two different programmes:
> "Referrals for **BLV** must go to **ErinoakKids** first. For inquiries about blind and low vision, visit ErinoakKids Client Services Intake Centre or call **1-877-374-6625, then press '1'**."
> "Referrals for **IHP** must go to **ErinoakKids** first. For inquiries about hearing screening for newborns, visit ErinoakKids Client Services Intake Centre or call **1-877-374-6625, then press '1'**."

**BOTH SIDES, as the brief requires:**
- **What the source claims:** ErinoakKids is the first-stop referral body for Blind–Low Vision and the Infant Hearing Program for **Waterloo Region** children (KidsAbility, the Waterloo CTC, routes its own region's families there).
- **What we carry:** `loc_erinoakkids` → `serves_municipalities = Mississauga|Brampton|Caledon|Oakville|Burlington|Milton|Halton Hills`, `service_system_region = "Peel, Halton, Dufferin"`. **Waterloo Region is absent.** Likewise `prog_infant_hearing` (prog row, `administering_body = MCCSS`, `serves_municipalities` empty) has no local agent attached for Waterloo at all.
- **Impact:** a Waterloo-Region parent of a newborn who fails hearing screening, or a child with low vision, is today routed by our data to nothing local. The correct answer — ErinoakKids at **1-877-374-6625 press 1** — is one field-edit away.
- This is exactly the "worth more than a new row" case the brief flagged. **Recommend: extend `loc_erinoakkids.serves_municipalities` to include the seven Waterloo municipalities for the IHP/BLV role, or add a Waterloo-scoped IHP/BLV routing row pointing at ErinoakKids.**
- Note KidsAbility also lists `/programs-services/infant-hearing-program/` and `/programs-services/blind-and-low-vision/` as its own service pages — so KidsAbility *delivers* locally while ErinoakKids holds *intake*. Both facts belong in the row.
**Confidence: high** (quoted twice from the live CTC's own intake page).

---

## ENTITY 3 — **Preschool Speech and Language (PSL) — Waterloo Region lead agency = KidsAbility** ← ANSWERS BRIEF ITEM 3
**What it is:** Ontario's Preschool Speech and Language Program, delivered locally.
**Who runs it here:** **KidsAbility** — i.e. the SAME body as the CTC and the SmartStart Hub. (Brief asked whether PSL and Infant/Child Development are the same body — see Entity 5 for the other half; PSL is unambiguously KidsAbility.)
**Which municipality:** service locations Kitchener, Waterloo, Cambridge (+ Guelph outside region).
**Catchment in the source's words** — this page DOES give a clean eligibility sentence, quoted:
> "The Preschool Speech and Language Program is appropriate for you and your child if: **You live in Waterloo Region or Wellington County** · Your child is **0-4 (eligible until they start school)** · Your child is experiencing speech and language challenges"

**Disability hook (quoted eligibility prose):**
> "The PSL service is meant for children with **speech disorders, who have trouble producing sounds, and those with language disorders, who may struggle with understanding or expressing ideas through words**."
> "About 1 in 10 children need help in developing their communication skills."

**Ages:** birth to school entry — "for children from birth until a child starts school"; eligibility line says 0–4, "eligible until they start school."
**Cost:** free (MCCSS-funded PSL); no fee mentioned anywhere on the page.
**How to apply — and the two-door split again, quoted:**
> "**If you reside in Waterloo Region:** Fill out the online referral form, or by contacting our Intake Team at **ext. 1214: 519-886-8886 or toll-free at 1-888-372-2259**."
> "**If you reside in Guelph Wellington:** Referrals come through our partner organizations **Here4Kids and Growing Great Generations**. **Referrals cannot be made directly to KidsAbility.** New referrals can be made by calling Here4KIDS, the central intake line, at **1-844-4KIDS-11 (1-844-454-3711)** or faxing at **1-844-454-3739** through Growing Great Generations."

**⇒ The Waterloo intake number for preschool speech is 519-886-8886 ext. 1214 (or 1-888-372-2259 ext. 1214). Self-referral by the family is fine.**

**Waitlist statement (quoted, and note the currency problem):**
> "Our dedicated team at KidsAbility is diligently reviewing and prioritizing each client's file. The waitlist for services is **actively managed, with priority given to children who will be starting school in September**."
**There is NO waitlist length and NO date on this statement.** It confirms a waitlist exists and that the rationing rule is school-entry priority; it does not give a current wait time. Recorded as-is — I am not going to invent a number.

**Service locations, quoted — and the township answer again:**
> "Our service locations include: **Kitchener, Waterloo, Guelph and Cambridge**."
Zero township locations. Consistent with Entity 1b.

**URLs:** `https://www.kidsability.ca/programs-services/preschool-speech-and-language-services/` — **LOADED-OK** (HTTP 200, 321,210 bytes). Parent: `/programs-services/`. Related child: `/programs-services/speech-language-therapy-early-years/` (in sitemap register).
**Contact:** 519-886-8886 ext. 1214 / 1-888-372-2259 ext. 1214.
**Currency evidence:** page is in the 2026-08-21-regenerated sitemap; content itself undated.
**Confidence: high** for lead agency / catchment / ages / intake number; **medium** for waitlist status (exists, unquantified, undated).
**Already carried?** We hold `prog_preschool_speech_language` as a bare provincial row (`administering_body = MCCSS`, `serves_municipalities` empty, verified 2026-06-23) with **no Waterloo local agent**. We hold a Hamilton local analogue (`prog_early_words`, ASCY) and a Peel one (`prog_erinoak_preschool_speech_language`). **Waterloo local PSL = NEW ROW**, same shape as those two.

---

## ENTITY 4 — **Ontario Autism Program in Waterloo Region** ← ANSWERS BRIEF ITEM 1

### 4a. The provincial administrator (recorded as the brief instructed)
**AccessOAP, delivered by Accerta Services Inc.** Contact details quoted verbatim from KidsAbility's `/oap-intake/` page (LOADED-OK, HTTP 200, 330,151 bytes):
> "Email: **info@AccessOAP.ca** · Toll-free Phone: **1-833-425-2445** · TTY to TTY: **1-800-855-1155** · Please note: **Accerta Services Inc. is responsible for the delivery of AccessOAP.**"

Second provincial line, quoted from `/programs-services/foundational-family-services/`:
> "You can also call the **Central Resource Team at 1-888-444-4530** or email **oap@ontario.ca** if you have questions." (repeated three times on that page, alongside "ontario.ca/autism")

**Already carried?** `grep -i accessoap` → 4 hits in each CSV; `prog_oap_core` and `prog_oap_foundational` exist with `administering_body = "MCCSS (administered by AccessOAP)"`, `serves_municipalities` empty, `last_verified_date = 2026-05-27`. **The provincial layer we already have. What is missing is the local delivery layer below it — which is the whole point of this modality.** Worth checking whether we carry the 1-888-444-4530 Central Resource Team number and the TTY line; if not those are cheap field adds to the existing rows.

### 4b. **KidsAbility as an OAP delivery agency** — the local agent
KidsAbility delivers, at minimum: Foundational Family Services, Entry to School, Caregiver-Mediated Early Years, and (as purchased service) ABA / Behaviour Support Services. Dedicated OAP intake line, quoted:
> "You can request support by emailing **intakeOAP@kidsability.ca** or by calling **519-886-8886 ext. 1349**." · "Our teams experience high call volumes during peak registration times."
Registration by a third party is allowed, quoted: "Yes. With appropriate documented consent from caregivers, registration can now be completed on a family's behalf."
**Already carried?** No Waterloo OAP delivery row exists. Direct analogue we hold: `prog_erinoak_oap_delivery` (Peel). **NEW ROW.**

### 4c. Foundational Family Services (FFS) — KidsAbility
**URL:** `/programs-services/foundational-family-services/` — **LOADED-OK** (HTTP 200, 329,666 bytes).
**Disability hook / eligibility (quoted):** "we provide Foundational Family Services to **anyone in our community with an Ontario Autism Program (OAP) number**." · "**Everyone registered in the Ontario Autism Program (OAP) is eligible** to receive foundational family services." · Brief Consultations narrow it: "For children **diagnosed with Autism Spectrum Disorder (ASD) AND who are currently enrolled in the Ontario Autism Program (OAP)**".
**Cost (quoted):** "Funded through the Ministry of Children, Community and Social Services, Foundational Family Services are offered **at no cost to families**." · "There are **no limits to the number of times** you can register for these services."
**Three distinct sub-services, all named:**
1. **FFS Brief Consultations** — "one-to-one **virtual or phone** appointments connect you with a **Registered Behaviour Analyst (RBA) or an Instructor Therapist (IT)**." Apply by online form; OAP number required.
2. **Workshops** — "**free workshops** … offered **virtually** at various times throughout the month", via the Workshops & Events page.
3. **Caregivers Addressing Autism Together (CAAT) — peer support** — quoted: "The group meets **virtually on Tuesday mornings from 10:00 – 11:30 a.m. (except the first Tuesday of each month)**." Registration form.
**Delivery formats (quoted):** "Virtual, Self-directed, In-person, or Group-based" and "Services cater to regional, language, and cultural needs."
**⇒ Township relevance: FFS is the one OAP stream that is largely VIRTUAL, so it is the least geography-punishing option for a Wellesley/Wilmot/Woolwich/North Dumfries family.** CAAT and the workshops are virtual outright.
**Note:** the page's own "Foundational Family Services Events" block rendered "**No events found.**" at fetch time — so the workshop calendar was empty when I read it. Recording that as observed, not as "no workshops exist."
**Confidence: high.**

### 4d. Caregiver-Mediated Early Years (CMEY) — KidsAbility, delivered as **SCERTS**
**URL:** `/programs-services/caregiver-mediated-early-years-programs/` — **LOADED-OK** (HTTP 200, 316,902 bytes).
**The named model:** "Social Communication Emotional Regulation and Transactional Supports (**SCERTS**)" — "SCERTS is a **virtual** program based on child development and Applied Behaviour Analysis (ABA)."
**Ages (quoted):** "**Ages for SCERTS: 12-36 months when starting the program.**" (page also says "between 1-3 years old")
**Eligibility (quoted):** "If your child is enrolled in the OAP and has received an **Invitation Letter** to the Caregiver-Mediated Early Years Programs **from the Ministry of Children, Community and Social Services**, they are eligible." — invite-gated.
**Cost + the funding interaction that actually matters (quoted):** "These services are **free, and you won't need to use your OAP funding. Plus, your child's place on the OAP waitlist for Core Clinical Services will stay secure.**"
**⇒ That last sentence is a genuine program-interaction fact worth carrying: taking CMEY does NOT consume Core Clinical Services funding and does NOT cost you your Core waitlist position.** This is exactly the sort of thing families get wrong.
**How to apply (quoted):** "call us at **519-886-8886, ext. 1214**, or email **intake@kidsability.ca**" — note ext. 1214 is the same extension as PSL intake.
**Delivery:** virtual — so **township-accessible**.
**Confidence: high.**

### 4e. Entry to School (ETS) — KidsAbility
**URL:** `/programs-services/entry-to-school-program/` — **LOADED-OK** (HTTP 200, 319,041 bytes).
**Ages/eligibility (quoted in full):** child must be "Registered in the Ontario Autism Program (and have an OAP number) · **Between three to six years old as of December 31 in the year they are starting school** · Starting kindergarten or Grade 1 **for the first time** · **No history of prior school attendance**" and "**Families must receive an invitation to register for the program.**"
**Structure (quoted):** "an **up to six-month** program … Phase 1: **In-Center Group** — Up to 6-months, **half-day, in-person** group program starting in either the **Spring (March/April) or Fall (September/October)**, morning or afternoon session. Phase 2: **Transition Support** — Up to six months of support for families and school-based teams; Registered Behaviour Analyst remains available to support your child's school team."
**Staffing (quoted):** "Instructor Therapists, overseen by a **Registered Behaviour Analyst**" plus "Speech and Language Pathologists, Occupational Therapists, and Resource Consultants."
**Cost (quoted):** "**Free of charge**."
**Rationing (quoted):** "Registration is done on a **first-come, first-served** basis. Access to specific cohorts is not guaranteed and spots will be filled as referrals are made."
**⇒ THE TOWNSHIP BURDEN, in the source's own words:**
> "Entry to School is offered at our KidsAbility locations in **Cambridge, Kitchener, Guelph, and Waterloo**. **Transportation is not provided.**"
**ETS is in-person, half-day, up to six months, city-sites-only, and the agency states outright that it will not transport your child.** For a family in Linwood, Hawkesville, St. Agatha or Ayr this is a daily half-day round trip for up to six months at their own cost. This is the single hardest-edged rural-access fact I found, and it is quoted, not inferred.
**Confidence: high.**

### 4f. 🚨 **KidsAbility has PAUSED its ABA therapy service — dated, verified, and it contradicts another live page on the same site**
**URL:** `https://www.kidsability.ca/2025/10/important-update-applied-behaviour-analysis-aba-therapy-services-at-kidsability/` — **LOADED-OK** (HTTP 200, 313,405 bytes). **Dateline on the page body: "21 October 2025."** Signed "Wayne Lew, Vice President of Client Services."
Quoted:
> "We have made the difficult decision to **temporarily pause our ABA therapy service offering after January 1, 2026**. We will use this pause to take several months to carefully assess how to thoughtfully adapt and ensure our future service offering can remain sustainable… Our dedicated ABA therapy team will continue providing care and support **until the end of 2025**. We are giving our clients advance notice and will support them in **finding other service options**."
> "This pause **does not impact** our other programs that support children and youth with an Autism diagnosis and an OAP number, including our **Entry To School (ETS), Foundational Family Services (FFS), and Caregiver Mediated Early Years (CMEY)** programs, which will continue to operate as usual."
Stated cause, quoted: "KidsAbility is not alone in facing challenges delivering Applied Behaviour Analysis (ABA) therapy services for clients within an **individualized, needs-based funding model**."

**TRIANGULATION — I did not take the news post's word for it.** Two independent confirmations from the live site today (2026-08-21):
1. `https://www.kidsability.ca/programs-services/applied-behaviour-analysis-therapy/` now **301-redirects (2 hops) to `/programs-services/autism-services/`** — the standalone ABA service page has been retired into a redirect. (This is the inverse of the brief's 404 trap: not a moved URL, a *withdrawn* service.)
2. `/programs-services/autism-services/` (LOADED-OK, HTTP 200, 321,658 bytes) lists under "Autism Programs" **only** Foundational Family Services, Caregiver Mediated Early Years, and Entry to School. **ABA is absent from the service list.**

**⇒ FINDING: as of 2026-08-21 the pause announced for 2026-01-01 is still in effect — roughly 7.5 months. KidsAbility is NOT currently an ABA/Core-Clinical-Services delivery option in Waterloo Region.**

**⚠️ AND THE STALE-PAGE CONFLICT, which matters for us:** `/rural-autism-services/` is **still live and still advertising ABA** ("We specialize in Applied Behaviour Analysis (ABA) therapy… Book a Consultation… Our Goal Planning Specialist will work with you to find a package"). That page was not taken down when ABA was paused, and its only date is a Nov-2024 event. **A naive scrape of KidsAbility would record a rural ABA programme that is not currently running.** Anyone modelling this must let the dated October-2025 notice + the redirect + the current service list override the undated rural page.
**Confidence: high** that ABA is paused (dated notice + redirect + absent from current service list). **Confidence: low** that rural "Expanding Horizons" ABA outreach is currently operating — the evidence points to no.
**Recommendation for Layer 1:** if we add a rural-ABA row at all, mark it paused/unavailable with the 2025-10-21 notice as the source. Better: carry the pause as a fact on the OAP-delivery row, because "the local CTC can't currently sell you ABA with your Core funding" is precisely the kind of unasked-for thing a caregiver needs told.

### 4g. **ASD Diagnostic Hub — KidsAbility is an OAP-designated diagnostic hub**
Quoted from `/programs-services/autism-services/`:
> "KidsAbility is **one of the diagnostic hubs designated under the Ontario Autism Program**. We provide Autism Spectrum Disorder assessments for children in **Waterloo Region and County of Wellington**."
(That is also the cleanest single catchment sentence on the whole site — recorded against brief item 5 as well.)
**Referral:** physician-only — "Referrals to the ASD Assessment Team must be made by a physician." Signed form by fax to **519-886-7292**, "Attention: Client Information Systems"; questions **519-886-8886 ext. 1373**.
**Child page:** `/programs-services/autism-spectrum-disorder-asd-diagnostic-hub/` — **LOADED-OK** (HTTP 200, 326,394 bytes).
**Already carried?** No diagnostic-hub row for Waterloo. **NEW ROW.** Note this is a *gateway*: an OAP diagnosis is the gate to `prog_oap_core` / `prog_oap_foundational`, so it belongs in the gateway chain.
**Confidence: high.**

### 4h. School Based Rehabilitation Services (SBRS) — the school-board arrangement the brief asked for
**URL:** `/programs-services/school-based-rehabilitation-services/` — **LOADED-OK** (HTTP 200, 329,914 bytes).
**What KidsAbility publishes about the board relationship, quoted:**
> "**All new referrals to SBRS must be made by the child's school.** Referrals require the parent/guardian's consent and **approval by the school principal or designate**."
> "Referrals to School Based Rehabilitation Services must come from a **school board partner**."
> "Our therapists coordinate with teachers, **Special Education Resource Teachers (SERTs), Special Education Technicians (SETs)**, and family members…"
> "The **SBRS SLP additional information form** is to be completed by the **school board SLP**…" (via the Caredove referral form)
> "The student must be registered and attending a publicly funded school **within KidsAbility SBRS catchment area**." (note: the catchment area itself is NOT enumerated on the page — see verified absence VA-2)
**Services:** OT, PT, Speech and Language Therapy. Year-round. Settings: "School, Virtual Sessions, or In-Centre Therapy."
**Ages (quoted):** "from **school entry up until their exit from secondary school**."
**Also a direct-referral path (quoted):** "A KidsAbility therapist can identify a child that meets the eligibility criteria for SBRS services. With the consent of the family or primary caregiver, the therapist will submit an SBRS referral."
**⚠️ THE PRIVATE-SCHOOL / HOMESCHOOL EXCLUSION — a real routing fact, stated twice, quoted:**
> "If your child attends a **private school or is homeschooled**, please inquire with **Home and Community Care Support Services in Waterloo Wellington** for **School Health Support Services**."
**⇒ SBRS is publicly-funded-school-only. Private-school and homeschooled children in Waterloo Region are routed to Home and Community Care Support Services Waterloo Wellington instead.** Worth carrying — it is a common family blind spot, and Waterloo Region has a substantial private/parochial and homeschooling population (notably in the Mennonite communities of Woolwich, Wellesley and Wilmot, where private schooling is common). This exclusion likely bites the townships harder than the cities.
**Note the naming caveat:** "Home and Community Care Support Services Waterloo Wellington" is the pre-Ontario-Health-atHome branding. I did NOT verify the current operating name/number for that body — flagged as an open item (see UNSETTLED).
**Also:** "In addition to SBRS, some rehabilitation services are also provided by school boards and other organizations" — i.e. boards deliver some rehab themselves; the split is not published.
**Confidence: high** for the SBRS rules as quoted; **medium** for the HCCSS successor body's current name/contact.
**Virtual option exists** — partially mitigates the township travel problem for school-age rehab, unlike ETS.

### 4i. ⛔ **BLOCK I DID NOT CIRCUMVENT — the official OAP Provider List explicitly disallows ClaudeBot**
KidsAbility's autism page links the official provider directory: `href="https://www.oapproviderlist.ca/"` → "OAP Provider List".
- `https://www.oapproviderlist.ca/` → **LOADED-OK** (HTTP 200, 14,979 bytes; `<title>OAP Provider List | Find Qualified Autism Professionals in Ontario</title>`; WordPress + Yoast).
- `https://www.oapproviderlist.ca/robots.txt` → **LOADED-OK** (HTTP 200, 838 bytes). It carries Cloudflare content-signals **and an explicit per-agent block**, quoted:
  > `User-agent: ClaudeBot` / `Disallow: /`
  (alongside CCBot, GPTBot, Google-Extended, meta-externalagent, CloudflareBrowserRenderingCrawler — all `Disallow: /`)
- `https://www.oapproviderlist.ca/sitemap.xml` → 301 → `sitemap_index.xml`, **LOADED-OK**, `lastmod 2026-07-29`. Enumerated `page-sitemap.xml` in full (56 URLs): it is **all account/application/renewal/legal chrome** — `/search/`, `/register/`, `/login/`, `/provider-application/`, renewal forms, `/family/`, `/provider/`, `/about/`, `/complaints/`, plus French mirrors. **There is no per-provider page in the register at all** — provider records are served only through the `/search/` form, not as crawlable pages.

**Decision, stated plainly: this is an explicit publisher instruction naming my crawler class, not incidental bot-blocking, so I did NOT vary the client to get around it.** The brief's "vary the client before recording a host as blocked" rule is for hosts that block by accident (WAF/UA heuristics); it is not a licence to evade a named `Disallow`. I stopped after robots.txt.
**Consequence — say it out loud rather than let it read as a thin result:** I could **not** enumerate the AccessOAP/Ministry provider directory for Waterloo Region. **The list of every private OAP Core-Clinical-Services provider (RBAs, SLPs, OTs) with a Waterloo-Region address is UNSETTLED and will stay unsettled by this method.** Even absent the block, the register shows it is form-only, so a crawl would not have enumerated it either — the correct route is an interactive session against `/search/` (Chrome MCP), which is the recommended follow-up, or asking AccessOAP directly at 1-833-425-2445.
**This is material** because with KidsAbility's own ABA paused (4f), private providers off that list are currently the *main* route to spend Core Clinical Services funding in this region — precisely the enumeration I cannot deliver.

---

## ENTITY 5 — **Infant and Child Development Program (ICDP) Waterloo = KW HABILITATION** ← ANSWERS BRIEF ITEM 2, AND IT IS THE BEST FIND IN THIS SWEEP

### How I got here (method, including the trap)
1. `https://www.ontario.ca/page/infant-child-development-program` — **LOADED-OK** (HTTP 200, 94,955 bytes). ontario.ca serves fine to plain `curl --compressed`; **no 403, no Chrome MCP needed.** Page footer carries **"Updated: April 15, 2026 · Published: September 29, 2022"** — good currency.
   It points at a register: "For more information read the **Ontario Association of Infant Child Development directory** of Infant and Child Development Programs."
2. **⚠️ TRAP CAUGHT — a 200 that is not the document.** That link's href is `https://www.oaicd.ca/wp-content/uploads/2017/06/OAICD-Directory-2022-January-2022-no-appendix.pdf`. Fetching it returns **HTTP 200 … and `content_type: text/html`, 25,174 bytes**, `file` says "HTML document text". **It is NOT a PDF.** oaicd.ca has been relaunched off WordPress, the `/wp-content/` tree is gone, and the site catch-all serves the live HTML directory page (`<title>OAICD - Infant & Child Development Program Directory</title>`) at the dead PDF path. **Status alone would have told me "got the 2022 directory"; the body told me I actually had the 2026 live directory.** Recording both: ontario.ca's cited directory link is **stale (points at a 2017-tree PDF path that no longer exists)**, and the live register is at `https://www.oaicd.ca/memberdirectory`.
   (Related: `https://www.oaicd.ca/sitemap_index.xml` → the site's own **404 error page** — "OAICD - Error". No sitemap. So I enumerated via the directory listing instead.)
3. **ENUMERATED the register, did not grep it.** Read all ~50 member programs and all 48 "Filter by Area" values top to bottom. "Waterloo Region" is a listed area; the member is **"Infant and Child Development Program Waterloo", city Kitchener**, at `/memberdirectory/infantandchilddevelopmentprogramwaterloo`.

### The record (from `https://www.oaicd.ca/memberdirectory/infantandchilddevelopmentprogramwaterloo` — **LOADED-OK**, HTTP 200, 42,169 bytes)
- **What it is:** the Ontario Infant and Child Development Program for Waterloo Region — free, **primarily home-based** early intervention, birth to school entry.
- **Who runs it — Sponsoring Agency, quoted from the record: "KW Habilitation".** ← this is the answer. Not KidsAbility, not the Region.
- **Which municipality:** Kitchener (office), serving region-wide **in the home**.
- **Address: 99 Ottawa Street South, Kitchener, ON, N2G 3S8**
- **Phone: 519-964-2227 ext 101**
- **Email: icdp@kwhab.ca** · **Web: https://kwhab.ca/early-learning/**
- **Named staff:** "Kristy Heimpel, Manager" (kheimpel@kwhab.ca); "Karen Marche, Supervisor" (kmarche@kwhab.ca)
- **Catchment in the source's words — "Area: Waterloo Region", "Includes:"** and then, quoted verbatim and in full:
  > "**Ayr, Baden, Branchton, Breslau, Cambridge, Elmira, Heidelberg, Kitchener, Linwood, New Dundee, New Hamburg, St. Agatha, St. Clements, St. Jacobs, Waterloo, Wellesley**"

### 🔑 **WHY THIS IS THE MOST VALUABLE ROW IN MY SCOPE**
**This is the ONLY body in the entire children's cluster that names the rural townships explicitly — and it names thirteen of them.** Cross-checked against the brief's township roster:
- **North Dumfries:** Ayr ✅, plus **Branchton** ✅ (a North Dumfries hamlet the brief didn't even list)
- **Wellesley Twp:** Wellesley ✅, St. Clements ✅, Linwood ✅, Heidelberg ✅ — *Hawkesville* not named
- **Wilmot Twp:** New Hamburg ✅, Baden ✅, New Dundee ✅, St. Agatha ✅ — *Petersburg* not named
- **Woolwich Twp:** Elmira ✅, St. Jacobs ✅, Breslau ✅ — *Conestogo, Bloomingdale, Maryhill* not named
- Cities: Cambridge ✅, Kitchener ✅, Waterloo ✅
**16 named communities covering all four townships.** The four unnamed hamlets (Hawkesville, Petersburg, Conestogo, Bloomingdale, Maryhill) are almost certainly in-catchment — the stated Area is flatly "**Waterloo Region**" and the "Includes" list reads as illustrative, not exhaustive. I am recording the Area line as the operative catchment and the Includes list as evidence, **not** treating the omissions as exclusions.

**And the service model is the right one for them:** ICDP is "**primarily home-based** early intervention… working with children and their parents/caregivers to build skills through routines in their daily environment" (ontario.ca, quoted). **A home-based service is the one thing in this whole cluster that does not make a Linwood or St. Agatha family drive to Kitchener.** Contrast Entry to School (Entity 4e): in-centre, half-day, six months, "Transportation is not provided."

### Eligibility / disability hook (quoted from ontario.ca, LOADED-OK)
> "The program serves children from **birth to school entry** who have a **developmental disability and/or risk of developmental delay**."
> "The Program works with children based on **functional needs and concerns; a medical diagnosis is not required, you do not need a referral from your doctor** to access ICDP services."
> "Your child is eligible for the program: if you have concerns about your child's development; from birth until they start school. **No medical diagnosis is required.**"
And from OAICD's own homepage (LOADED-OK, HTTP 200, 19,458 bytes): "**A diagnosis is not required for access to infant and child development service.** Your child is eligible if you have concerns for your child's development."
**⇒ No diagnosis, no doctor's referral, free, home-based, birth-to-school-entry. This is the lowest-barrier door in the entire children's cluster** and it is the one most likely to be missed, because it sits under an agency (KW Habilitation) whose name says nothing about infants.

**Ages:** birth to school entry.
**Cost:** free — "a **free** early child development program" (ontario.ca, quoted).
**How to apply (quoted, ontario.ca):** "You can register by contacting an ICDP program near you. **Referrals to ICDP can be made by parents, physicians and community agencies.** Check with your local program or a **SmartStart Hub** for more information…" ⇒ locally: call **519-964-2227 ext 101** or email **icdp@kwhab.ca**; or go via the KidsAbility SmartStart Hub (Entity 2).

### ANSWER TO THE BRIEF'S EXPLICIT QUESTION: **is ICDP the same body as Preschool Speech and Language? NO.**
| | Waterloo Region holder |
|---|---|
| **Preschool Speech and Language** | **KidsAbility** — intake 519-886-8886 **ext. 1214** |
| **Infant and Child Development** | **KW Habilitation** — 519-964-2227 **ext 101**, icdp@kwhab.ca |
| **SmartStart Hub / coordinated access** | **KidsAbility** |
| **CTC** | **KidsAbility** |
**Two different agencies, two different phone numbers, for two early-years programmes that families routinely confuse.** This is a genuinely useful distinction to carry — and it differs from other regions we already model (in Hamilton both sit with HHS/ASCY; in Peel both sit with ErinoakKids). A per-region assumption that "the CTC does everything" would be **wrong for Waterloo.**

**Structural note (quoted, OAICD homepage):** "**ICDPs are required partners for the SmartStart Hubs** and may act as the first point of contact with the children's service sector for many families." ⇒ KW Habilitation ICDP is a required partner of KidsAbility's SmartStart Hub. That is the formal link between Entity 2 and Entity 5.

**URLs:**
- `https://www.ontario.ca/page/infant-child-development-program` — **LOADED-OK** (parent)
- `https://www.oaicd.ca/memberdirectory` — **LOADED-OK** (register)
- `https://www.oaicd.ca/memberdirectory/infantandchilddevelopmentprogramwaterloo` — **LOADED-OK** (child, the record)
- `https://kwhab.ca/early-learning/` — cited by the record; verified separately below
- `https://www.oaicd.ca/wp-content/uploads/2017/06/OAICD-Directory-2022-January-2022-no-appendix.pdf` — **200-BUT-NOT-THE-DOCUMENT** (serves HTML, not a PDF). Do not cite as a PDF.
- `https://www.oaicd.ca/sitemap_index.xml` — **404** (site's own error page)
**Currency evidence:** ontario.ca "Updated: April 15, 2026"; OAICD site footer "© 2025", newsroom item "Board Meeting Highlights June 2025", "OAICD 2025-26 Strategic Plan".
**Confidence: high** on agency, address, phone, catchment, eligibility (all directly quoted from an authoritative provincial-association register reached from ontario.ca).
**Already carried?** `grep -i "KW Hab"` → **0 hits.** `prog_icdp` exists only as a bare provincial row (`administering_body = MCCSS`, `serves_municipalities` empty, verified 2026-06-23) with no local agent. We carry local ICDP analogues for York (`prog_york_infant_child_development`) and Hamilton (`prog_rjchc_infant_parent`). **Waterloo = NEW ROW (program) + NEW ROW (local_resources: KW Habilitation).**

### 5a. Independent corroboration on the agency's own site — **plus a phone conflict and a hidden exclusion**
I did not take the OAICD record on trust. `kwhab.ca` was **cited by the record** (not a guessed domain), and I verified it by body:
- `https://kwhab.ca/sitemap.xml` → **LOADED-OK** (HTTP 200, 346 bytes, `lastmod 2026-07-21`); enumerated `page-sitemap.xml` (89 URLs) in full.
- `https://kwhab.ca/early-learning/` → **LOADED-OK** (HTTP 200, 81,358 bytes). Footer, quoted: "**99 Ottawa Street South, Kitchener, ON N2G 3S8 · 519-744-6307**" and "**© Copyright 2026 KW Habilitation**". ✅ address matches the OAICD record exactly; the 2026 copyright is currency evidence.
  Scope, quoted: "Early Learning and Child Development is designed for children **across Waterloo Region from birth to 12 years**."
- `https://kwhab.ca/early-learning-child-care/infant-and-child-development-program/` → **LOADED-OK** (HTTP 200, 78,646 bytes) — the ICDP service page.
- `https://kwhab.ca/icdp-referral/` → **LOADED-OK** (HTTP 200, 71,452 bytes) — the online referral form.

**⚠️ CONFLICT 1 — two different phone numbers for the same programme.**
| Source | Number |
|---|---|
| OAICD member record | **519-964-2227 ext 101** |
| KW Habilitation's own ICDP page | "please email … or call **519-744-6307 extension 1204**" |
| KW Habilitation main switchboard (site footer) | **519-744-6307** |
Both are live-published today. 519-744-6307 is the agency's own main line and appears in its own footer, so **I rate 519-744-6307 ext 1204 as the primary and 519-964-2227 ext 101 as a secondary/direct line**, and I would carry both rather than pick. Do **not** silently drop one — a caregiver hitting a dead extension gives up.

**⚠️ CONFLICT 2 — KW Habilitation publishes an ELIGIBILITY EXCLUSION that ontario.ca does not.** Quoted from the KW Hab ICDP page:
> "We offer flexible, family-centred supports for children from birth to six years old **who are not attending licensed child care or Kindergarten** and who live in Waterloo Region."
And the eligibility box, quoted: "Is **0–6 years old (birth to school entry)** · **Lives in Waterloo Region** · Has a **suspected or confirmed developmental delay, or is at risk of developmental delay**."
**ontario.ca's ICDP page states no childcare/kindergarten exclusion at all.** The local agent is narrower than the provincial description. **This is a real gate and it would be missed by anyone modelling ICDP from the ontario.ca landing page alone** — exactly the operational-layer failure the project's deep-dive rule exists to catch. A Waterloo child in licensed childcare is routed instead to KW Hab's *other* stream, "Early Learning, Child Care and Family Resources", quoted: "We work together in licensed early learning and child care programs to help build the capacity of educators to support all children in their care." (i.e. the Resource-Consultant model — and note KidsAbility's ESS/SPOT sits in the same space.)
**Carry the exclusion.** Confidence: high — quoted twice on the delivering agency's own page.

**What ICDP support includes, quoted:** "Information about early childhood development · Developmental screening and assessment · Individualized developmental support · Family coaching and consultation · Connection to community services and resources · Help with referrals and service coordination"
**Staff title:** "Infant and Child Development Consultants… helping children learn and grow **within the comfort of their homes**."
**How to apply, quoted:** "Referrals can be made by **parents, caregivers or professionals** using the **online referral form**." → `https://kwhab.ca/icdp-referral/` (LOADED-OK). Or email icdp@kwhab.ca / call 519-744-6307 ext 1204.
**Welcome centre hours, quoted:** "our main office in Kitchener, is open **Monday to Friday from 8 a.m. to 5 p.m.**"

**Side-note for another sub-agent (out of my cluster, flagging not chasing):** KW Habilitation's page register also contains `https://kwhab.ca/passport-funding-information/` — i.e. **KW Habilitation appears to do Passport fund management in Waterloo Region**, the same role Community Living Hamilton plays in our `prog_clh_passport_ssah_fund_mgmt` row. Whoever owns the adult/Passport cluster should chase that page; I did not, it is 18+.

---

## ENTITY 6 — **Special Services at Home (SSAH): who processes a Waterloo Region application** ← ANSWERS BRIEF ITEM 6

### ⚠️ First, a correction to the brief's premise
The brief asked me to find "the **MCCSS Central West / Waterloo-area** regional office". **There is no MCCSS "Central West" region.** That name belongs to **Developmental Services Ontario** (DSO Central West — the adult 18+ stream, which we carry as `loc_dsocwr`), not to MCCSS's own regional structure. Conflating the two would send a family to the wrong body. The MCCSS answer is different, and I verified it from the ministry's own page.

### The answer
**Waterloo Region is served by the MCCSS *CENTRAL* region — and the office is in Mississauga.**
Source: `https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services` — **LOADED-OK** (HTTP 200, 104,950 bytes), footer **"Updated: March 30, 2026 · Published: December 09, 2021"**. Reached as a link from the SSAH page, not guessed.

Quoted: "The Ministry of Children, Community and Social Services divides the province into **5 regional offices**: Central region · West region · East region · North region · Toronto region."
**Central region — "Areas served", quoted verbatim and in full:** "Dufferin · Halton · Peel · Simcoe · **Waterloo** · Wellington · York"
**⇒ Waterloo is CENTRAL. Note it is explicitly NOT in West region**, whose areas served are (quoted) "Brantford · Bruce · Chatham-Kent · Grey · Hamilton - Niagara · Huron · Lambton · London · Norfolk · Oxford · St. Thomas · Stratford · Windsor" — geographically adjacent and easy to get wrong.

**Central region offices, quoted — "Contact the regional office that's closest to you":**
| Office | Address | Contacts |
|---|---|---|
| **Mississauga** (closest to Waterloo Region) | **6733 Mississauga Road, Suite 200, Mississauga, Ontario L5N 6J5** | **Tel 905-567-7177** · Fax 905-567-3215 · **Toll-free 1-877-832-2818** |
| Newmarket | 17215 Leslie Street, Unit #101, Newmarket, Ontario L3Y 8E4 | Tel 905-868-8900 · TTY 905-715-7759 · Fax 905-895-4330 · Toll-free 1-877-669-6658 |
| Youth justice services (Central) | 6733 Mississauga Road, Suite 200, Mississauga L5N 6J5 | Tel 905-567-7177 · Fax 905-567-3215 · TF 1-877-832-2818 |
**⇒ For a Waterloo Region family, the SSAH regional office is the Mississauga one: 6733 Mississauga Road, Suite 200 · 1-877-832-2818.** The Central region does **not** have a Kitchener/Waterloo office — worth stating plainly to a caregiver.

**What the regional office does, quoted:** "Regional offices can answer your questions and help you access programs such as the **Special Services at Home (SSAH)** and **Assistance for Children with Severe Disabilities (ACSD)** programs." and "The five regional offices also support transfer payment agencies in delivering ministry funded programs such as Developmental Services, Violence Against Women, Child Welfare and Protection Services, **Children with Complex Special Needs, Autism Services**, Anti-Human Trafficking Supports, and Youth Justice Services."

### **BRIEF'S EXPLICIT QUESTION — "is it centrally administered with no local agent?" ANSWER: yes for the DECISION, no for the MONEY-HANDLING.**
**SSAH has NO Waterloo-Region delivery agent for eligibility/approval.** The application is made to the province and adjudicated by the ministry; the nearest human office is in Mississauga. Stating that explicitly, as the brief instructed, is the finding — a caregiver should not go looking for a local SSAH office in Kitchener, because there isn't one.
**But there IS a local layer, and it is the fund-management option.** From the SSAH page, quoted:
> "**Funding managed by an agency:** an agency manages your funding on your behalf. **Please ask your local regional office for a list of agencies in your area.**"
(vs. "**Managing your own SSAH funding:** you get your own funding, buy services and supports on your own within the budget you've been approved for, and then submit expense claims to the ministry regional office to receive the amount back.")
**⇒ The list of Waterloo-Region SSAH fund-management agencies is NOT published — the ministry tells you to phone the regional office for it (1-877-832-2818).** That is a verified absence with a stated method: the register exists but is held, not published. (In Peel that role is ErinoakKids — our `prog_erinoak_ssah_fund_management`; in Hamilton it is Community Living Hamilton — our `prog_clh_passport_ssah_fund_mgmt`. The Waterloo equivalent is very likely **KW Habilitation** or **Community Living Cambridge/Waterloo**, given KW Hab already runs `kwhab.ca/passport-funding-information/` — but I did **not** verify that and am not recording it as fact.)

### Application route (current, quoted from `https://www.ontario.ca/page/special-services-home`, **LOADED-OK**, HTTP 200, 122,957 bytes, **"Updated: April 01, 2026"**)
- **Apply online** → `https://www.tpon.gov.on.ca/indiv/#/ssah` (this is the href behind "Apply online"; it matches the `apply_url` already on our `prog_erinoak_ssah_fund_management` row). "If you fill out the application form online, you will get an automated email confirming that it was received by the ministry."
- **Or by paper** — quoted: "You can also **download a paper copy** of the SSAH application to fill out and send to your **local regional office** of the Ministry of Children, Community and Social Services." (⇒ Mississauga address above)
- "**Only one individual** with decision-making responsibility for the child can apply for funding. If families have a parenting order (joint custody) for the child, **only one parent can apply**."
- **Live deadline on the page, quoted:** "If you received funding from the Special Services at Home program between **April 1, 2025, and March 31, 2026**, you must submit your expense claims by **March 31, 2027**, to be reimbursed. Expenses submitted after this deadline will not be reimbursed by the ministry." ← dated, actionable, and the strongest currency evidence on the page.
- **Expense/reimbursement rail:** MyDirectPlan — support@MyDirectPlan.com, **toll-free 1-844-637-6371, Mon–Fri 10:00 a.m.–6:00 p.m. EST**; also "submit your invoices directly to your regional office for approval."
- **Appeal, quoted:** "A family can ask for a review by writing to the … **Regional Office Director** or someone chosen by them **within 20 business days** of getting the decision letter." Second level: "**Within 20 business days** of receiving the decision from the first level review, the family can write to the **Assistant Deputy Minister, Community Collaboration Division**."
  ⇒ For Waterloo, the "Regional Office Director" to write to is the **Central region** director, at the Mississauga address.
- **Out-of-province pre-approval, quoted:** "If a service outside Ontario is cheaper and easier to reach than a similar service in Ontario, families may wish to seek **pre-approval from the local Ministry Regional Office Director**." ⇒ relevant to Waterloo's western townships near the Perth/Oxford line, and generally.

**Ages:** under 18. **Cost:** free to apply; it is a funding programme.
**Disability hook (quoted eligibility):** child must "need extra support, beyond what is expected for their age, because of a **physical and/or developmental disability**, so that they can take part in daily activities at home and in the community"; "be a **resident of Ontario** and legally entitled to live in Canada"; "be **under 18 years old**"; "live at home with their main caregiver or live separately from their main caregiver **without support from other government-funded out-of-home (residential) services**."
**Documentation gate (quoted, and this is the operational bit families get wrong):** "A **regulated health professional** must provide this documentation" — the page then lists 15 acceptable professions including "**behaviour analyst**", "social worker", "speech language pathologist", "registered practical nurse". **You do not need a physician.** And for infants: "in the case of an infant without a diagnosis, the determination of eligibility **must be undertaken again at approximately 6 years of age**."
**Confidence: high** throughout — all quoted from ontario.ca pages updated within the last five months.
**Already carried?** `prog_ssah` exists (verified 2026-05-27) with `administering_body = MCCSS` and empty `serves_municipalities`. **The MCCSS Central-region routing (Mississauga office, 1-877-832-2818, Waterloo-is-Central) is NOT carried anywhere and is the addable piece.** The regulated-health-professional list, the 20-business-day appeal windows and the age-6 re-determination are also worth checking against the existing row's `appeal_window` / `program_mechanics` fields.

---

## ENTITY 2 (CONFIRMED FROM THE PROVINCIAL SIDE) — the ministry's own CTC / SmartStart Hub table names KidsAbility for Waterloo
I did not leave the SmartStart answer resting on KidsAbility's self-description. Confirmed against MCCSS.

**Method note first — two 404s that are "URL moved", not "programme absent"** (exactly the trap the brief named):
- `https://www.ontario.ca/page/smartstart-hubs` → **404**
- `https://www.ontario.ca/page/smartstart-hubs-children-and-youth` → **404**
- `https://www.ontario.ca/page/childrens-treatment-centres` → **404**
None of those means SmartStart Hubs don't exist. The live pages are:
- `https://www.ontario.ca/page/childrens-rehabilitation-services` → **LOADED-OK** (HTTP 200, 101,879 bytes)
- `https://www.ontario.ca/document/smartstart-hubs-guidelines` → **LOADED-OK** (HTTP 200, 102,994 bytes), footer "Updated: May 28, 2024 · Published: May 28, 2024"

**The authoritative table, quoted row-for-row as published under "Find children's rehabilitation and SmartStart Hubs services":**
| MCCSS Region | Location(s) | Name |
|---|---|---|
| Central | Halton, Mississauga, Brampton, Orangeville | ErinoakKids Centre for Treatment and Development |
| **Central** | **Waterloo, Kitchener, Cambridge, Guelph, Fergus** | **Kidsability Centre for Child Development** |
| Central | Barrie, Richmond Hill, Allison, Collingwood, Keswick, Markham, Newmarket, Orillia, Maple | Children's Treatment Network Simcoe-York |

**⇒ CONFIRMED, from the ministry: KidsAbility is Waterloo Region's Children's Treatment Centre and its SmartStart Hub, in MCCSS Central region.** This independently corroborates Entity 1, Entity 2 and Entity 6's Central-region finding in one table.

**Structural quote that makes the Hub finding general, not a lucky one-off:**
> "Since 2022, the government has established a single point of entry called the SmartStart Hub, **available at every Children's Treatment Centre**." (and the guidelines describe "expectations for the delivery of SmartStart Hubs functions **within Children's Treatment Centres and Surrey Place**")
So the Hub-lives-inside-the-CTC pattern is the provincial design, and Waterloo follows it.

**Access rules, quoted from `/page/childrens-rehabilitation-services`:**
> "We are making it easier for your family to find trusted information and services to support your child's development needs, **without a doctor's referral**."
> "**You do not need a formal referral to access services.** However, education or health professionals may refer you for services."
> Eligibility: "Children and youth **up to 19 years, or up to age 21 if they are in school**, can access rehabilitation services … if they have **physical disabilities, developmental disabilities, communication difficulties and disorders**."
> "Children's Treatment Centres also provide these services **in schools** to students enrolled in Ontario public schools." (matches KidsAbility SBRS at 4h, incl. the public-school-only limit)
> "Have **one access point** so that your family is supported **without having to re-tell your story to each new provider**."
> "You can **still contact service providers directly** if you already know what your child's support needs are and where to go."

**⚠️ SITE-LIST DISCREPANCY between the two authorities — recording, not resolving:**
| | Waterloo | Kitchener | Cambridge | Guelph | **Fergus** | **Palmerston** |
|---|---|---|---|---|---|---|
| MCCSS table (`/page/childrens-rehabilitation-services`) | ✅ | ✅ | ✅ | ✅ | **✅** | ❌ |
| KidsAbility `/about-us/contact-us/` | ✅ | ✅ | ✅ | ✅ | ❌ | **✅ (by appointment only)** |
The ministry lists **Fergus** and omits Palmerston; KidsAbility lists **Palmerston** and omits Fergus. KidsAbility's own newsroom carries both `/2026/02/important-update-kidsability-fergus-site/` and `/2026/04/new-satellite-pilot-site-in-fergus/`, so the Fergus site has clearly been in flux during 2026. **Both disputed sites are in Wellington County, so neither affects the Waterloo-Region answer** — the three Waterloo sites (Waterloo, Kitchener, Cambridge) are agreed by both sources. I did not chase Fergus further; it is out of my area. Flagging for whoever onboards Wellington.
**Ministry-table currency: footer reads "Updated: July 24, 2026 · Published: July 05, 2021" — about four weeks before I read it, so this is a well-maintained page.** Even so, it still lists Fergus, which KidsAbility's contact page does not — mild evidence the ministry table lags the agency page. **When they disagree, prefer the agency's contact page for site/address facts and the ministry table for designation facts.**
**Also on that page:** "For more information about services and locations, contact **Empowered Kids Ontario (EKO)**" — EKO is the CTC sector association and is a plausible independent register for a future cross-check. I did not pursue it (budget).

---

## ENTITY 7 — ⚠️ **Kerry's Place Autism Services SERVES WATERLOO — and our row says it doesn't. CATCHMENT EDIT.**
`https://www.kerrysplace.org/contact-us/` — **LOADED-OK** (HTTP 200, 186,947 bytes). Under "Kerry's Place Regional Directory", quoted:
> "**Central Region** consists of seven different geographical areas including, Dufferin, Halton, Peel, Simcoe County, **Waterloo**, Wellington, and York Region."
Corroborated structurally: `https://kerrysplace.org/location-sitemap.xml` — **LOADED-OK** — enumerates 15 location taxonomy terms and **`https://kerrysplace.org/location/waterloo/` is one of them** (that page LOADED-OK, HTTP 200, 231,835 bytes; it is a news/taxonomy archive, not a site address — Kerry's Place does not publish a Waterloo street address, consistent with a community-delivered model).
**Central-region intake: Toll Free 1-833-77-KERRY (1-833-775-3779).** Head office 905-841-6611.

**BOTH SIDES:**
- **The source's claim:** Kerry's Place's Central Region explicitly includes Waterloo.
- **What we carry:** `loc_kerrys_place.serves_municipalities` = a 30-municipality list covering Toronto/York/Peel/Simcoe — **no Waterloo municipality in it.** Worse, **six children's programme rows in MY cluster** are scoped to `Mississauga|Brampton|Caledon` only: `prog_kerrys_peers_adolescents` (13–17), `prog_kerrys_peers_young_adults`, `prog_kerrys_my_safe_life` (5–9), `prog_kerrys_home_safety` (10–14), `prog_kerrys_supporting_the_self` (8–12), `prog_kerrys_childrens_respite_flexible_funding` (0–17), `prog_kerrys_childrens_respite_house` (0–17).
- **Impact — and this is the sharp bit:** with **KidsAbility's ABA paused (4f)**, Kerry's Place children's respite and group programmes are among the few remaining structured autism supports in Waterloo Region, and our data hides all seven rows from every Waterloo user.
- **Caveat I am not glossing:** "the org's Central Region includes Waterloo" does **not** by itself prove each of those seven specific programmes runs in Waterloo. Several are cohort-based groups that may run only where there is a site. **Recommend: extend `loc_kerrys_place` to Waterloo now (high confidence, directly quoted), and verify the seven programme rows individually against `kerrysplace.org` product pages before extending them.** Do not bulk-extend.
**Confidence: high** for the org catchment; **medium/unverified** for per-programme availability.
**Kerry's Place also publishes an OAP page** (`kerrysplace.org/autism-services-ontario/ontario-autism-program/`, surfaced in search, not loaded by me) — so it is plausibly an OAP purchase option in Waterloo. Not verified; see leads below.

---

## ENTITY 8 — Private OAP Core-Clinical-Services providers in Waterloo Region — **LEADS ONLY, EXPLICITLY NOT VERIFIED**
Because the authoritative directory is blocked (4i), I used one WebSearch (query appended with "Ontario" per the hard rule) to see whether the private market is even there. It is. **I am recording these as LEADS, not as findings, and they should NOT be entered into Layer 1 on this evidence.**

| Lead | What its own page says (body-verified where noted) | Status |
|---|---|---|
| **The Speech Associates — Kitchener** | **LOADED-OK** (HTTP 200, 280,714 bytes). Quoted: "Kitchener-Waterloo's Largest Speech Therapy and ABA Provider"; "clients throughout **Kitchener, Waterloo and Cambridge**"; in-person and virtual. **Address published: "55 King Street West Kitchener, ON, N2G 4W1"** | exists, serves area, **OAP status NOT verified** |
| **A Balanced Approach** (`abawaterloo.com`) | **LOADED-OK** (HTTP 200, 39,959 bytes). Quoted: "with autism in **Kitchener, Waterloo, Cambridge**" | exists, **OAP status NOT verified** |
| **Grand River Autism Services** | **LOADED-OK** (HTTP 200, 132,282 bytes). Quoted: "Trusted autism therapy services by a certified **BCBA/RBA**, proudly serving **Kitchener-Waterloo** and nearby communities." | exists, **OAP status NOT verified** |
| Nexus Therapy · Advance Therapy | search snippets only — **NOT loaded, NOT verified** | lead only |
| Kerry's Place Autism Services | see Entity 7; publishes an OAP page | lead |

**The honest caveat, stated so nobody upgrades these by accident:** "OAP approved" on a provider's own marketing page is a **self-claim**. The only authoritative check is the OAP Provider List — the register I am blocked from (4i). **None of the above is confirmed to be on it.** Also note none of these three published any township presence; all are city-based, and two lead with virtual/home options.
**Recommendation:** settle this with an interactive Chrome-MCP session against `https://oapproviderlist.ca/search/` filtered to Waterloo Region, or by calling AccessOAP on **1-833-425-2445**. Until then this sub-question stands **UNSETTLED**.

---

## VERIFIED ABSENCES — with GRAIN and METHOD (per protocol)

**VA-1 · No KidsAbility site, satellite or outreach office in North Dumfries, Wellesley, Wilmot or Woolwich.**
- *Grain:* organisational site/office level, all four townships.
- *Method:* (a) enumerated the complete `kidsability.ca` sitemap register (LOADED-OK, generated 2026-08-21) — **no township-named path exists**; (b) read the full "Our Locations" block on `/about-us/contact-us/` — five sites, all in Waterloo/Kitchener/Cambridge/Guelph/Palmerston; (c) the PSL page's own list — "Kitchener, Waterloo, Guelph and Cambridge"; (d) the ETS page's own list — "Cambridge, Kitchener, Guelph, and Waterloo"; (e) the MCCSS CTC table — "Waterloo, Kitchener, Cambridge, Guelph, Fergus". **Five independent enumerations, zero township site.** This is a verified absence, not a failed search.

**VA-2 · KidsAbility does not publish its SBRS catchment area.**
- *Grain:* one field on one page. *Method:* read `/programs-services/school-based-rehabilitation-services/` in full; it says only "within KidsAbility SBRS catchment area" and never enumerates it. Named school boards are never listed anywhere on the site.
- **Consequence: which school boards KidsAbility has an SBRS agreement with (WRDSB, WCDSB, and the French boards CSViamonde / CSC MonAvenir) is UNSETTLED.** Not chased — it needs the boards' own special-education plans, which is a separate sweep.

**VA-3 · No per-provider pages exist on the OAP Provider List site.**
- *Grain:* the whole register. *Method:* enumerated `page-sitemap.xml` in full (56 URLs) — every entry is account/application/legal chrome plus `/search/`. Provider records are form-served only. **So even without the ClaudeBot block, a crawl could not have enumerated it.** Absence of crawlable provider pages is verified; the providers themselves are not absent.

**VA-4 · MCCSS Central region has no Kitchener/Waterloo office.**
- *Grain:* ministry office locations, Central region. *Method:* read the complete Central-region block on the ministry's regional-offices page (Updated 2026-03-30) — exactly three addresses (Mississauga ×2, Newmarket). Waterloo's SSAH office is **Mississauga**. Verified absence.

**VA-5 · The list of SSAH fund-management agencies for Waterloo Region is not published anywhere.**
- *Grain:* the agency list. *Method:* ontario.ca's SSAH page (Updated 2026-04-01) states the register is held, not published — "Please **ask your local regional office** for a list of agencies in your area." **Method that would settle it: phone 1-877-832-2818.** This is a *held* register, not a missing one — an important distinction.

**VA-6 · Waterloo Region has NO separate coordinated-access entity distinct from the CTC.**
- *Grain:* region-level service-system architecture. *Method:* the SmartStart Hub function sits inside KidsAbility ("We are a SmartStart Hub!"), corroborated by the MCCSS table and by the guidelines' "available at **every** Children's Treatment Centre." **Contrast:** Simcoe-York has a distinct network body (CTNSY, which we carry as its own `intake_routing` row) and Guelph-Wellington has a distinct 0–6 door (Here4Kids). **Waterloo has neither — do not create a phantom network row for it.**

**VA-7 · No Waterloo-Region children's entity of any kind is currently in our Layer 1.**
- *Grain:* both CSVs. *Method:* parsed `local_resources.csv` (244 rows) and `programs.csv` (508 rows) in full and regex-scanned every field for Waterloo/Kitchener/Cambridge/Wellesley/Wilmot/Woolwich/Dumfries/Elmira/KidsAbility. Zero children's rows. Three adult/employment rows *name* Waterloo in a region string while excluding it from `serves_municipalities` (the three flags in §0).

---

## COMPLETE QUERY / URL LOG — including the empty ones

### WebSearch (2 of 25 budget used — every query had "Ontario" appended per the hard rule)
1. `SmartStart Hub Waterloo Region Ontario children's services designated hub` → useful: surfaced `ontario.ca/document/smartstart-hubs-guidelines` and the "every Children's Treatment Centre" framing. **Did not itself name Waterloo's hub** — the primary sources did.
2. `Ontario Autism Program core clinical services provider Kitchener Waterloo Cambridge Ontario ABA clinic` → surfaced five private provider leads (Entity 8). Also returned **noise proving the namesake risk is real**: a Wikipedia hit on "Region of Waterloo Paramedic Service."

**I did NOT run out of search. I used 2 of 25 WebSearch calls.** Direct URL probing + sitemap enumeration carried essentially the whole sweep, exactly as the brief instructed. The one thing search could not fix was the ClaudeBot block on the provider directory, which is an access decision, not a search shortage.

### URLs probed — LOADED-OK
`kidsability.ca`: `/robots.txt` · `/sitemap.xml` (15,848 B, generated 2026-08-21 09:51:15 GMT) · `/` · `/about-us/` · `/about-us/contact-us/` · `/about-us/contact-us/appointments/` · `/rural-autism-services/` · `/programs-services/intake-referrals/` · `/programs-services/autism-services/` · `/programs-services/preschool-speech-and-language-services/` · `/programs-services/school-based-rehabilitation-services/` · `/programs-services/foundational-family-services/` · `/programs-services/caregiver-mediated-early-years-programs/` · `/programs-services/entry-to-school-program/` · `/programs-services/autism-spectrum-disorder-asd-diagnostic-hub/` · `/oap-intake/` · `/2025/10/important-update-applied-behaviour-analysis-aba-therapy-services-at-kidsability/`
`ontario.ca`: `/page/infant-child-development-program` (Updated 2026-04-15) · `/page/preschool-speech-and-language-program` · `/page/special-services-home` (Updated 2026-04-01) · `/page/regional-offices-ministry-children-community-and-social-services` (Updated 2026-03-30) · `/page/childrens-rehabilitation-services` (**Updated 2026-07-24**) · `/document/smartstart-hubs-guidelines` (Updated 2024-05-28)
`oaicd.ca`: `/` · `/memberdirectory` · `/memberdirectory/infantandchilddevelopmentprogramwaterloo`
`kwhab.ca`: `/sitemap.xml` (lastmod 2026-07-21) · `/page-sitemap.xml` (89 URLs enumerated) · `/early-learning/` · `/early-learning-child-care/` · `/early-learning-child-care/infant-and-child-development-program/` · `/icdp-referral/`
`kerrysplace.org`: `/sitemap_index.xml` · `/location-sitemap.xml` · `/contact-us/` · `/location/waterloo/`
`oapproviderlist.ca`: `/` · `/robots.txt` · `/sitemap.xml`→`/sitemap_index.xml` (lastmod 2026-07-29) · `/page-sitemap.xml`
leads: `speechassociates.ca/location/kitchenerwaterloo` · `abawaterloo.com/` · `grandriverautismservices.com/`

### URLs probed — 404 / EMPTY / TRAP (all recorded, none silently dropped)
| URL | Result | Reading |
|---|---|---|
| `ontario.ca/page/smartstart-hubs` | **404** | URL moved, not programme absent |
| `ontario.ca/page/smartstart-hubs-children-and-youth` | **404** | guessed path; correctly discarded |
| `ontario.ca/page/childrens-treatment-centres` | **404** | live page is `/page/childrens-rehabilitation-services` |
| `oaicd.ca/sitemap_index.xml` | **404** (site's own "OAICD - Error" page) | no sitemap; enumerated the directory instead |
| `kerrysplace.org/sitemap.xml` | **404** (27,223 B HTML error page) | index is `sitemap_index.xml` |
| `kerrysplace.org/locations/` | **404** (154,679 B) | **a big 404 — size is not evidence of content** |
| `oaicd.ca/wp-content/uploads/2017/06/OAICD-Directory-2022-January-2022-no-appendix.pdf` | **HTTP 200, `content_type: text/html`, not a PDF** | ⚠️ **the trap.** ontario.ca's cited directory link is stale; the host catch-all serves live HTML at the dead PDF path. Verified by body + `file`, not by status. |

### Blocks encountered and how I handled them
| Host | Block | Handling |
|---|---|---|
| `oapproviderlist.ca` | `User-agent: ClaudeBot / Disallow: /` in robots.txt | **Respected. Did not vary the client.** An explicit named `Disallow` is a publisher instruction, not incidental WAF bot-blocking — the "vary the client" rule does not apply. Recorded as an unsettled sub-question with the route that would settle it. |
| `ontario.ca` | **none** — no 403 | Plain `curl --compressed` with a desktop UA worked on every ontario.ca page. **No Chrome MCP needed, no `r.jina.ai` needed.** Worth noting for the wave: ontario.ca is not the 403-prone host that Canada.ca is. |
| all others | none | A desktop Chrome UA + `--compressed` + `-L` was sufficient throughout. `r.jina.ai` was never required. |

## TOOL-CALL COUNT: **48** (44 Bash, 2 WebSearch, 1 ToolSearch, 1 file-create)
