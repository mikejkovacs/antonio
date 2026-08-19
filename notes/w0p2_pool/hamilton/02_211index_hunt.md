# Hamilton W0P2 — modality 02: 211 / community information index — HUNT RECORD
STATUS: IN PROGRESS (written early per brief; re-saved as work proceeds)

## STEP 1 — PLATFORM IDENTIFICATION (this IS the `community_info_211` cell)

### The index that serves Hamilton is **the Red Book of Community Information, run by Hamilton Public Library**.

| thing | value |
|---|---|
| **Current name** | Red Book of Community Information by HPL |
| **Current URL** | `https://redbook.hpl.ca/` — LOADED-OK (HTTP 200, curl) |
| **Operator TODAY** | **Hamilton Public Library** (a City of Hamilton library board), not a United Way body, not Findhelp |
| **Platform** | **Drupal 8 on Pantheon**, Acquia Search (Solr) behind it. `x-generator: Drupal 8`, `x-pantheon-styx-hostname`. **NOT OpenCIOC, NOT the Findhelp/WordPress `dataportal` stack that Toronto's 211central runs.** Both platform guesses in my brief were wrong for Hamilton. |
| **Search interface** | `GET https://redbook.hpl.ca/search?search=<terms>` (Drupal views exposed form, `id="views-exposed-form-acquia-search-page"`, single input `search`). |
| **Record URL form** | `https://redbook.hpl.ca/node/<id>` |
| **Predecessor** | **Information Hamilton** — non-profit in the Central Library, "has connected Hamilton residents to community services since 1970". Its board **wound down operations in early 2019**; HPL took responsibility for the Red Book, announced **2018-12-07**. Its Early Years Information Line was redirected to the City's 546-CITY line. Source: `https://lha.hpl.ca/news/responsibility-red-book-transitions-hamilton-public-library-0` LOADED-OK. |
| **Legacy host** | `informationhamilton.ca` (and `/redbook/record/HAM####` records) — **403 to every fetch** (Sucuri WAF), still indexed by search engines. Treat as legacy; not the live route. |
| **United Way question (brief flagged it)** | **SETTLED: the Red Book has no dependence on United Way today.** It is HPL-operated and HPL-maintained. The dissolution of United Way Halton & Hamilton (2026-04-01) does not touch it. Evidence: the dataset's own `MAINTAINED_BY` field on 1,501 of 1,564 records reads verbatim *"Data is maintained by the Red Book by Hamilton Public Library"*. |
| **Contact route published** | "You can call 211 or email redbook@hpl.ca for Community Information" (HPL support article) |
| **Currency** | The open-data mirror was **last modified 2026-08-17** (two days before this sweep). 1,005 records carry a 2026 `LAST_UPDATED` stamp; 544 carry 2025; 14 carry 2020. |

### Federation with 211 — measured from the data, not asserted
The Red Book **carries records maintained by other Ontario information-and-referral bodies**, i.e. it is
federated with the 211 network rather than replaced by it. `MAINTAINED_BY` distribution across the
5,508 raw rows:

| MAINTAINED_BY (verbatim) | rows |
|---|---|
| Data is maintained by the Red Book by Hamilton Public Library | 1,501 |
| Data is maintained by Findhelp Information Services | 39 |
| Data is maintained by Community Navigation of Eastern Ontario | 16 |
| Data is maintained by ON211 | 3 |
| Data is maintained by Contact Brant | 2 |
| Data is maintained by Findhelp / FindHelp | 2 |
| *(null — mostly the exploded multi-value rows)* | 3,945 |

So: **Hamilton's `community_info_211` answer is two-headed** — the *local* directory is the HPL Red Book;
the *phone* route is 211 Ontario, and HPL itself points callers there.

### Other platforms checked
- `hamiltonhealthline.ca` — **DNS does not resolve** (curl: "Could not resolve host"). Dead hostname.
- `https://www.hnhbhealthline.ca/` — HTTP 200, live. HNHB-region health-services directory (separate from the Red Book).
- `https://211ontario.ca/` — HTTP 200, live.
- `211central.ca` — serves **Toronto, Durham, Peel and York** only (measured on the Toronto sweep); **not** Hamilton.

---

## STEP 2 — THE CAP: **N/A — I bypassed keyword search entirely and enumerated the whole index**

I did **not** have to establish a keyword cap, because the Red Book publishes its **entire database as
an open dataset**, which is a complete, uncapped enumeration:

- Discovery route: `https://opendata.arcgis.com/api/v3/datasets?q=red%20book%20hamilton` (ArcGIS Hub search API).
- The dataset: **`https://services.arcgis.com/rYz782eMbySr2srL/arcgis/rest/services/Red_Book_of_Community_Information/FeatureServer/13`** — LOADED-OK.
- Service description, verbatim: *"Red Book of Community Information by HPL provides trusted, up-to-date information about social services and community resources for residents of Hamilton. Red Book Data is gathered, organized and maintained by Hamilton Public Library (HPL). For more information, visit https://redbook.hpl.ca/"*
- Hub landing page: `https://open.hamilton.ca/datasets/red-book-of-community-information` — HTTP 200.
- `returnCountOnly=true` → **`{"count": 5508}`** raw rows. `maxRecordCount` 2000, so I paged at offsets 0 / 2000 / 4000 and got 2000 / 2000 / 1508. **Every row retrieved; nothing truncated.**
- Rows are *exploded* on multi-valued fields → **1,564 distinct records (1,563 distinct names)**, node ids 401–41483.
- Fields include the ones that matter for the six-test bar: `ELIGIBILITY`, `DESCRIPTION`, `PUBLIC_NOTE`,
  `APPLICATION_INSTRUCTIONS`, `AREAS_SERVED_AREA`, `FEES_FEE`, `FEES_FEE_NOTE`, `PHONE_NUMBERS_*`,
  `EMAILS_EMAIL`, `WEBSITES_URL`, `AGENCIES_LOCATIONS_ADDRESS`, `LAST_UPDATED`, `MAINTAINED_BY`,
  `CLASSIFICATIONS_TERM_NAME` + `_CODE` (AIRS/211 taxonomy), `CLASS_TARGET_POP_NAME` + `_CODE`.

**This is the recall-complete route the brief asks for, one better: it is not a taxonomy node dump,
it is the whole index.** Local copies: `/tmp/rbdump/redbook_all.json` (raw), `/tmp/rbdump/redbook_collapsed.json` (1,564 records).

### ⚠ Caveat on the dump's completeness — UNSETTLED, flagged
The 2018 HPL announcement said the Red Book "consists of more than 4,000 records". The open dataset
holds **1,564**. Two possible readings — I could not distinguish them (see the WAF note below):
(a) the collection genuinely shrank when HPL rebuilt it on Drupal, or (b) the open-data mirror is a subset.
**Two known Hamilton disability agencies return ZERO hits in the dump: `Rygiel Supports` and `Woodview
Mental Health and Autism Services`** — both of which Antonio already carries, and both of which plainly
serve Hamilton. That is a real recall hole in this modality and the orchestrator should treat the dump as
**near-complete, not complete**. (`Bethesda`, `DSOHNR`, `Special Olympics Hamilton`, `Disability Justice
Network of Ontario`, `Niwasa`, `Native Women's Centre`, `Centre de Santé Communautaire` all ARE present.)

### ⚠ The live site's keyword search is behind a bot-check I did not bypass
`https://redbook.hpl.ca/search?...` returns **403 from a Sucuri WAF** to curl, to WebFetch, and to
`r.jina.ai`. Driving it in a real browser reaches a Sucuri interstitial with a "Click to Proceed to Page"
human-verification button. **I did not click it — bypassing bot-detection is out of bounds for me.**
Consequence: I could not cross-check the dump's record count against the live search, and I could not
run exact-phrase name lookups against the live index.
**HANDBACK TO ORCHESTRATOR (needs a human or an approved browser session):** run
`https://redbook.hpl.ca/search?search=Rygiel`, `?search=Woodview`, `?search=respite`, `?search=211`,
`?search=Red+Book` and report the total result count shown, to settle whether the open-data mirror is
the whole index.
**Individual record pages are NOT WAF'd** — `https://redbook.hpl.ca/node/<id>` returns 200 to plain curl.
Every candidate URL below was verified that way.

---

## STEP 3 — TAXONOMY ENUMERATION (drove the taxonomy, not the keywords)

The Red Book classifies on the **AIRS/211 taxonomy** (`CLASSIFICATIONS_TERM_CODE`, e.g. `BD-2400.2590`,
`BH-7000.5100-330`, `LR-3100.1800`) plus an AIRS **target-population** axis (`CLASS_TARGET_POP_CODE`,
e.g. `YB-8000`). Across the 1,564 records there are **1,221 distinct classification terms**.

I selected on the taxonomy first (term name + target population), and used prose only as a third net.
**333 of 1,564 records (21%) are disability-relevant** on at least one of the three nets:
`TERM` (classification), `POP` (target population), `PROSE` (eligibility/description text).

### Disability-relevant TARGET-POPULATION nodes enumerated (count of records tagged)
Developmental Disabilities 16 · Physical Disabilities 6 · Children and Youth With Disabilities 5 ·
People With Disabilities 5 · Brain Injuries 5 · Visual Impairments 4 · Reading Disorder 4 ·
Adults With Disabilities 3 · Fetal Alcohol Spectrum Disorders 3 · Schizophrenia 3 ·
Chronic/Severe Mental Illness 7 · Mental Health Issues 7 · Autism Spectrum Disorder 2 · Blindness 2 ·
Deaf-Blindness 2 · Disabilities Issues 2 · Down Syndrome 2 · Hard of Hearing 2 · Hearing Loss 2 ·
Multiple Disabilities 2 · Wheelchair Users 2 · Spinal Cord Injuries 2 · Stroke 2 · Homebound 2 ·
Workplace Accident Victims 2 · Multiple Sclerosis 2 · Cystic Fibrosis 2 · Hemophilia 2 ·
Eating Disorders 2 · Amyotrophic Lateral Sclerosis 2 · Accessibility Issues 1 · Amputations 1 ·
Communication Impairments 1 · Developmental Issues 1 · Dual Diagnosis 1 · Intellectual Disabilities 1 ·
Learning Disabilities 1 · Tourette's Syndrome 1 · Parkinson's Disease 1 · Lupus 1 · Scleroderma 1 ·
Brain Tumours 1 · Veterans With Disabilities 1 · Anxiety Disorders 1 · Psychotic Disorders 1 ·
Children and Youth With Emotional Disturbance 1 · Compulsive Hoarding 1
(also enumerated and used as cross-checks: Indigenous Communities 26 · Francophone Community 15 ·
French Community 3 · Youth 40 · Children 8 · At Risk Youth 13)

### Disability-relevant CLASSIFICATION nodes enumerated (records per node)
Day Camps 44 · Independent Living Communities/Complexes 36 · Recreational Clubs 21 ·
Recreational Activities/Sports 15 · **Adult Day Programs 15** · Health/Disability Related Support Groups 13 ·
Transitional Housing/Shelter 9 · Disease/Disability Information 9 ·
**Semi-Independent Living Residences for Adults With Disabilities 8** · Non-Emergency Medical Transportation 8 ·
Rehabilitation/Habilitative Medicine Referrals 5 · **Disability Related Transportation 5** ·
**Developmental Disabilities Activity Centres 5** · Caregiver/Care Receiver Support Groups 5 ·
**Supported Living Services for Adults With Disabilities 4** · Evaluation for Assistive Technology 4 ·
**Attendant Services for People With Disabilities 4** · **Adult Out of Home Respite Care 4** ·
Health/Disability Related Social Clubs 4 · Hospice Care 4 · Speech and Language Pathology 3 ·
Psychiatric Case Management 3 · Mental Health Drop In Centres 3 · **Disability Related Sports 3** ·
Condition Specific Rehabilitation Services 3 · **Comprehensive Disability Related Employment Programs 3** ·
**Children's Out of Home Respite Care 3** · **Adult In Home Respite Care 3** ·
Developmental Disabilities Day Habilitation Programs 2 · Early Intervention for Children With Disabilities/Delays 2 ·
Assistive Technology Training 2 · Assistive Technology Expense Assistance 2 ·
Assistive Technology Equipment Loan 2 · Assistive Technology Equipment Acquisition Assistance 2 ·
Automobile/Van Adaptations 2 · General Paratransit/Community Ride Programs 2 ·
Independent Living Skills Instruction 2 · Caregiver Training 2 · Caregiver Consultation and Support 2 ·
Provincial/Territorial Social Assistance Disability Programs 2 ·
Protection and Advocacy for Individuals With Disabilities 2 · Hearing Screening 2 ·
Elderly/Disabled Home Rental Listings 2 · Accessibility Related Standards/Legislation Compliance 2 ·
Psychiatric Rehabilitation 2 · Developmental Assessment 2 ·
and **1-record nodes**: Sign Language Interpretation · Telecommunication Relay Services ·
Communication Access Realtime Translation · Centres for Independent Living · Attendant Subsidies ·
Family Caregiver Subsidies · Camperships · Autism Therapy · Behavioural Learning Therapy ·
Transition Services for Students With Disabilities · Postsecondary Opportunities for People With Disabilities ·
Supported Employment · Vocational Rehabilitation · Orientation and Mobility Training ·
Recordings for the Blind and Dyslexic · Visual/Reading Aids · Cognitive/Learning Aids · Speech Aids ·
Hearing Aids · Hearing Augmentation Aids · Adapted Vehicles · Disability Parking Permits ·
Disability Awareness Training · Disability Related Libraries · Group Residences for Adults With Disabilities ·
Older Adult/Disability Related Supportive Housing · Therapeutic Group Homes · Adult Development Centres ·
Developmental Disabilities Social/Recreational Programs · Developmental Disabilities Behaviour Management Programs ·
Assistive Technology Information · Assistive Technology Equipment · Stroke Rehabilitation ·
Pediatric Rehabilitation · Recreational Therapy · Recreation Related Expense Assistance ·
Recreational/Leisure/Arts Instruction Expense Assistance · Central Intake/Assessment for Mental Health Services ·
Home Based Mental Health Services · Mental Health Facility Complaints · Psychiatric Mobile Response Teams

**No node was capped. Every node listed is a complete enumeration**, because the underlying pull was the
whole table, not a paginated search.

---

*(Queries, verified absences, sub-agents, and tool-call count are recorded at the bottom of this file.)*
