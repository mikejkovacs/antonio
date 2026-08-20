# Hamilton W0P2 — FINDER 10 — HUNT RECORD
STATUS: COMPLETE 2026-08-19 (written early per brief; re-saved as work proceeded)

## 0. Method spine — what I actually drove

I did **not** run keyword search against the live index. `redbook.hpl.ca/search` sits behind a
**Sucuri human-verification interstitial** (measured on the 02 run and not re-attempted here —
**defeating a bot check is out of bounds**). Instead I re-pulled and re-grouped the **Red Book
open-data export**, which is a complete enumeration of the export, so **no cap applies to any
count below**.

**A correction to the 02 hunt record's collapse method, worth carrying forward.**
The raw pull is 5,508 rows, of which **3,945 have a NULL `ID`** — they are *continuation rows*
carrying only the extra values of a multi-valued field, keyed by `OBJECTID` order behind their
parent. Grouping on `ID` alone therefore dumps 3,945 rows into one giant phantom record. The
correct collapse is: **sort by `OBJECTID`, start a new record on each non-null `ID`, and fold
every following null-`ID` row into it.** That yields **1,563 records** (02 reported 1,564 — a
one-record difference from the phantom). All counts below use the corrected grouping.

- Export endpoint: `https://services.arcgis.com/rYz782eMbySr2srL/arcgis/rest/services/Red_Book_of_Community_Information/FeatureServer/13` (cached locally from the 02 pull at `/tmp/rbdump/redbook_all.json`; re-grouped by me to `/tmp/rbdump/grouped.json`).
- ⚠ **The export is a SUBSET of the live index** (HPL's own 2018 announcement: "more than 4,000 records"; `Rygiel Supports` and `Woodview` both return **0** hits although both plainly serve Hamilton). **Every absence below is scoped to the export, not to the index.**

---

## 1. JOB 1 — the condition-by-condition table

Two columns of method: **RB** = what the Red Book export holds (complete enumeration of the
export). **WEB** = the live-web verdict on whether the body has a Hamilton chapter/office/named
Hamilton service, established by the declared sub-agent (§4). **Every WEB cell resolves in §1a below.**

| # | Condition | Body found | RB record(s) | Hamilton chapter / provincial-only / not found | Method |
|---|---|---|---|---|---|
| 1 | **Epilepsy** | Epilepsy South Central Ontario | **0 — `epilep` matches nothing in 1,563 records** | **RESOLVED → §1a** | regex over complete export + web hardening |
| 2 | Cerebral palsy | — | **0** (`cerebral palsy`) | **RESOLVED → §1a** | regex over complete export + web |
| 3 | Spina bifida / hydrocephalus | — | **0** (`spina bifida`, `hydroceph`) | **RESOLVED → §1a** | regex over complete export + web |
| 4 | Muscular dystrophy | — | **0** (`muscular dystroph`) | **RESOLVED → §1a** | regex over complete export + web |
| 5 | MS | MS Canada; McMaster PACE | **34531** (MS Canada Support Groups, AREA Hamilton) · **10866** (MacMS-FITT, McMaster PACE, AREA Hamilton) | **MacMS-FITT is HAMILTON-LOCAL** (McMaster PACE, in-person, Hamilton). MS Canada itself: **RESOLVED → §1a** | target-pop node `Multiple Sclerosis` (2 records) pulled |
| 6 | ALS | ALS Society of Canada | **17816** (Equipment Program, AREA "Hamilton \| Ontario") | **RESOLVED → §1a** | target-pop node `Amyotrophic Lateral Sclerosis` |
| 7 | Parkinson's (<65 onset) | Parkinson Canada | **37826** (Support Groups, AREA "Hamilton \| Ontario") | **RESOLVED → §1a** | target-pop node `Parkinson's Disease` |
| 8 | Arthritis / JIA | Arthritis Society Canada | **17911** (programmes for Burlington/Hamilton/Niagara) · **41431** (**AREP** — Arthritis Rehabilitation and Education Program, OT/PT, "**funded by OHIP**") | **RESOLVED → §1a** | target-pop node `Arthritis` |
| 9 | Diabetes (disability hook) | — | 17 records match `diabet`, all either diabetes education/foot care (generic chronic-disease, no disability hook) or a *dietary accommodation* inside a meal programme | **NOT FOUND** as a disability-hooked row | regex over complete export; each of the 17 read |
| 10 | Tourette's | Tourette Canada | **33076** — title is literally "**Virtual** Support Groups", "Open to all ages **13 and older**" | **RESOLVED → §1a** | target-pop node `Tourette's Syndrome` |
| 11 | ADHD | Centre for Diverse Learners | **41248** — only record in the export naming ADHD; **already carried** (02 #53) | **already covered** | regex `ADHD\|attention deficit` |
| 12 | Learning disabilities | Centre for Diverse Learners; LDAO? | **41248** only | **RESOLVED → §1a (VERIFIED ABSENCE: no LDA Hamilton chapter)** | target-pop node `Learning Disabilities` (1 record) |
| 13 | Deafblindness | CNIB Deafblind Community Services; Mohawk College DEP | **41230** (DEP) · **27596** (Get SET) — **both already carried** (02 #30, #31); CNIB DBCS carried (02 #24) | **already covered** | target-pop node `Deaf-Blindness` (2 records) |
| 14 | Rare disease | — | **0** (`rare disease`, `rare disorder`) | **RESOLVED → §1a** | regex over complete export |
| 15 | Stroke (<65) / aphasia | March of Dimes **After Stroke** | **40641** (After Stroke, AREA Hamilton) · **10861** (MacWheelers — SCI, already carried) | **RESOLVED → §1a (SETTLED: SAM Aphasia Program)** | target-pop node `Stroke` |
| 16 | Congenital heart | — | **0** (`congenital heart`) | **RESOLVED → §1a** | regex over complete export |
| 17 | Sickle cell / thalassemia | — | **0** (`sickle cell`, `thalassem`) | **RESOLVED → §1a** | regex over complete export |
| 18 | Crohn's & colitis | — | **0** (`crohn`, `colitis`, `inflammatory bowel`) | **RESOLVED → §1a** | regex over complete export |
| 19 | Cystic fibrosis | Cystic Fibrosis Canada | **32651** — website field is `https://linktr.ee/**cfcanada_hamilton**`, a chapter-shaped handle | **RESOLVED → §1a** | target-pop node `Cystic Fibrosis` |
| 20 | Hemophilia | Hemophilia Ontario | **32806** — phone **905-522-2545**, a Hamilton-exchange number on a provincial charity | **RESOLVED → §1a** | target-pop node `Hemophilia` |
| 21 | Scleroderma | Scleroderma Society of Ontario | **37891** — phone **905-544-0343** (Hamilton exchange), site `hardword.ca` | **RESOLVED → §1a** | target-pop node `Scleroderma` |
| 22 | Lupus | Lupus Ontario | **37391** — "**Online** Support Groups", 905-415-1099 | **RESOLVED → §1a** | target-pop node `Lupus` |
| 23 | Brain tumours | Brain Tumour Foundation of Canada | **35726** — Support Groups, 1-800 only | **RESOLVED → §1a** | target-pop node `Brain Tumours` |
| 24 | Spinal cord injury | Spinal Cord Injury Ontario; McMaster PACE | **38441** (SCIO Programs, AREA Hamilton, "Adults **16 years and older**, who have a physical disability that affects their mobility **and their families**") · **10861** MacWheelers (**already carried**, 02 #49) | **RESOLVED → §1a** | target-pop node `Spinal Cord Injuries` (2 records) |
| — | Down syndrome | DSAH | **32681** — **already carried** (02 #48, 05 #12) | already covered | target-pop node `Down Syndrome` |

### 1a. THE VERDICT TABLE — resolved (RB + the sub-agent's live-web leg)

**Result: 11 HAMILTON-LOCAL · 12 PROVINCIAL-ONLY · 4 NOT FOUND.** The scoping rule did most of
the work: two thirds of the "Hamilton" records in the export are the provincial tier wearing a
local area tag, exactly as the export's shape predicted.

| # | Condition | Body | **VERDICT** | Method |
|---|---|---|---|---|
| 1 | Epilepsy | **Epilepsy South Central Ontario** | **HAMILTON-LOCAL (regional; NO service sited in Hamilton)** | epilepsysco.org `/about/areas-served/` + `/contact-us/` LOADED-OK; hnhbhealthline 60584 publishes a dedicated **Hamilton line 289-639-8393** |
| 1b | Epilepsy — any other body | Epilepsy Ontario (Concord) · Epilepsy Niagara · Canadian Epilepsy Alliance | **PROVINCIAL-ONLY / other-area** | hnhbhealthline alphaListing "E" sweep — **no other epilepsy body sited in Hamilton** |
| 2 | Cerebral palsy | Ontario Federation for Cerebral Palsy (Etobicoke) | **PROVINCIAL-ONLY** — and **NOT defunct** | hnhbhealthline 14005 = Etobicoke; ofcp.ca live, Aug-2026 social activity, no closure notice. **No Hamilton CP body exists.** |
| 3 | Spina bifida / hydrocephalus | **Hydrocephalus Canada** (formerly SB&H), Toronto | **PROVINCIAL-ONLY** | ⚠ **`sbhao.on.ca` DNS-fails (HTTP 000)** — the old SB&H domain is dead; the body renamed. hnhbhealthline lists only "Hydrocephalus Canada :: Toronto" (14607) |
| 4 | Muscular dystrophy | Muscular Dystrophy Canada | **PROVINCIAL-ONLY** | muscle.ca WP search `?search=Hamilton` → 1 hit, a *Walk & Roll* **fundraiser** only; hnhbhealthline has only "MDC – Ontario Regional Office :: Toronto" (13861) |
| 5 | MS | MS Canada | **PROVINCIAL-ONLY** | mscanada.ca/ms-support-groups LOADED-OK — **20 group slugs, no Hamilton**; hnhbhealthline "MS Canada :: Toronto" (13853). Only Hamilton presence = the Hamilton-Burlington MS **Walk** |
| 5b | MS — exercise | **MacMS-FITT (McMaster PACE)** | **HAMILTON-LOCAL** | Red Book 10866, AREA Hamilton, 905-525-9140 |
| 6 | ALS | ALS Society of Canada | **PROVINCIAL-ONLY** | als.ca `?search=Hamilton` → 2 province-wide pages; hnhbhealthline "ALS Canada :: Toronto" (12250); als.ca support-groups **302s to home** |
| 7 | Parkinson's | **Parkinson Canada — Hamilton Support Group** | **HAMILTON-LOCAL** | parkinson.ca/care-finder/hamilton-support-group/ LOADED-OK: "**Type: in-person**", "Address: **Hamilton, ON L8P 2B6**", "Cost: free" |
| 8 | Arthritis | **Arthritis Society Canada — AREP Hamilton** | **HAMILTON-LOCAL** | hnhbhealthline **212759** LOADED-OK, "Area Served: **Hamilton and area**", updated **2026-04-08** |
| 8b | Juvenile arthritis | **McMaster Children's Hospital Rheumatology Clinic** | **HAMILTON-LOCAL** (hospital clinic) | hamiltonhealthsciences.ca `/mcmaster-childrens-hospital/areas-of-care/medicine/rheumatology-clinic/` LOADED-OK |
| 9 | Diabetes + disability hook | — | **NOT FOUND** | 17 `diabet` records read individually (mine) + HNHB A–Z sweep (sub-agent). Two independent methods, same answer. |
| 10 | Tourette's | Tourette Canada | **PROVINCIAL-ONLY** | tourette.ca support-groups LOADED-OK — **all four groups virtual/national**; tourette.ca WP search "Hamilton" → `[]`; hnhbhealthline "Tourette Canada :: **Brampton**" (15956) |
| 11 | ADHD | CADDAC (Toronto) | **NOT FOUND** — no Hamilton ADHD body | hnhbhealthline A–Z: only "Centre for ADHD Awareness, Canada :: Toronto" (196776) |
| 12 | **Learning disabilities** | **LDAO — there is NO Hamilton chapter** | **NOT FOUND** | ldao.ca/contact-us/ldao-chapters/ LOADED-OK, **full chapter list parsed**: Chatham-Kent · Durham · London · Niagara · Ottawa-Carleton · Peel · Toronto District · Wellington · Windsor-Essex · York-Simcoe. **0 occurrences of "Hamilton", 0 of "Halton"** on the page. `ldahamilton.ca` / `.org` / `ldahh.ca` / `ldawentworth.ca` **all DNS-fail (000)**. `ldahalton.ca` is live but says "providing … to the **Halton Region**" |
| 13 | Deafblindness | DeafBlind Ontario Services | **PROVINCIAL-ONLY — no Hamilton location** | deafblindontario.com WP search "Hamilton" → `[]`; hnhbhealthline 130482 = Newmarket HQ. (CNIB Deafblind Community Services – Hamilton, 181303, is the Hamilton row we already carry.) |
| 14 | Rare disease | CORD | **PROVINCIAL-ONLY** | hnhbhealthline 163953 = Toronto; no Hamilton rare-disease programme in the A–Z sweep |
| 15 | Stroke (<65) | **March of Dimes Canada — Hamilton Young Stroke Survivors** | **HAMILTON-LOCAL** | hnhbhealthline **181070** LOADED-OK |
| 15b | Stroke peer support | **Hamilton-Wentworth Stroke Recovery Association** | **HAMILTON-LOCAL** | hamiltonstrokerecovery.ca + hnhbhealthline **180518** LOADED-OK |
| 15c | **Aphasia** | **SAM Aphasia Program (Good Shepherd Centres)** | **HAMILTON-LOCAL** | hnhbhealthline **189495** LOADED-OK + goodshepherdcentres.ca own page. **⇒ This SETTLES the critic's named unsettled thin spot.** |
| 15d | Stroke system | Central South Regional Stroke Network | HAMILTON-LOCAL but **clinical system, not a benefit** | hnhbhealthline 223588; 237 Barton St E |
| 16 | Congenital heart | — | **NOT FOUND** (no family-support body) | HHS search returns only clinical pages (Adult CHD Clinic, Pediatric Cardiology); HNHB A–Z cardiac sweep found no CHD family charity |
| 17 | Sickle cell / thalassemia | SCAGO (North York) · Thalassemia Fdn (Vaughan) — **PROVINCIAL-ONLY**; **HHS Hemoglobinopathy Clinic — HAMILTON-LOCAL** | mixed | hnhbhealthline 144513 & 163567; HHS clinic page LOADED-OK |
| 18 | Crohn's & colitis | **Crohn's and Colitis Canada — Hamilton Chapter** | **HAMILTON-LOCAL (WEAK — mailing address is Toronto)** | hnhbhealthline **181024** LOADED-OK, updated 2026-02-04; ⚠ the charity's own chapter index **404s** |
| 19 | Cystic fibrosis | **CF Canada — Hamilton Chapter** | **HAMILTON-LOCAL (fundraising chapter only — NOT a row)** | linktr.ee/cfcanada_hamilton LOADED-OK → FB + IG (**both login-walled**) + walk.cysticfibrosis.ca; cysticfibrosis.ca chapter index **404**; hnhbhealthline carries only the **Halton-Peel** chapter |
| 20 | Hemophilia | Hemophilia Ontario — **the South Central Ontario Region chapter is GONE** | **PROVINCIAL-ONLY** | hemophilia.on.ca LOADED-OK: "**headquartered in Toronto with outreach across all of Ontario**". ⚠ **The 905-522-2545 lead is REFUTED** — the contact page shows it belongs to **a staff member (Luke Chasse) who is leaving in August 2026**, not a chapter office. Wayback CDX for `hemophilia.on.ca/*region*` returns only **1998–2003** captures. Hamilton presence = the **HHS hemophilia treatment centre** (hospital) |
| 21 | Scleroderma | Scleroderma Society of Ontario — **head office IS in Hamilton** | **PROVINCIAL-ONLY with a Hamilton head office** | hardword.ca LOADED-OK + hnhbhealthline **112346** (updated 2025-11-11): **41 King William St Unit 202, Hamilton L8R 1A2**, ED John Malcolmson — **but "Area Served: Ontario"** and no Hamilton-specific programme. **The 905-544-0343 lead is CONFIRMED as a real Hamilton office and still does not make it a local row.** |
| 22 | Lupus | Lupus Ontario | **PROVINCIAL-ONLY** | lupusontario.org WP search "Hamilton" → walk + clinical-trial pages only; `/support-groups/` **404**; hnhbhealthline 13657 = **Oshawa** |
| 23 | Brain tumours | Brain Tumour Foundation of Canada | **PROVINCIAL-ONLY for Hamilton** | braintumour.ca/support-groups/ LOADED-OK, **no Hamilton**; hnhbhealthline has a **Burlington** group (178892) and London HQ (12407) |
| 24 | Spinal cord injury | **SCIO — Hamilton and Region office** | **HAMILTON-LOCAL** (a real office with a street address) | sciontario.org/contact-us/regions/ LOADED-OK + hnhbhealthline **181015** |

**The two leads that looked strongest from the export split in opposite directions, and that is
the finding.** A Hamilton-exchange phone number on a provincial charity is a *lead*, not evidence:
Hemophilia Ontario's **905-522-2545 is one departing staff member's desk**, while the Scleroderma
Society's **905-544-0343 really is a Hamilton head office** — and *neither* is a local row.
**Do not promote a phone-number tell to a finding without loading the contact page.**

**Three Red Book signals that a chapter may exist and are the highest-value leads on this axis**
(all handed to the sub-agent): a **Hamilton-exchange phone number published against a provincial
charity** (Hemophilia Ontario 905-522-2545 · Scleroderma Society of Ontario 905-544-0343) and a
**chapter-shaped link handle** (`linktr.ee/cfcanada_hamilton`). A national body with a local phone
number is the cheapest available tell for a real local chapter.

**Two records I can call in-scope without the sub-agent, because they are Hamilton institutions:**
- **MacMS-FITT Exercise Program for Adults with MS** (McMaster PACE, node 10866) — "Open to all
  adults with Multiple Sclerosis who can be cleared by a physician for physical activity",
  AREA Hamilton, LAST_UPDATED 2025-10-07, 905-525-9140, fee-for-service (assessment + monthly
  membership). The pool carries **MacWheelers** from the same centre (02 #49) and missed this one
  — the same silent-truncation shape as JOB 2, inside a single agency.
- **Arthritis Society Canada — AREP** (node 41431) — OT and PT, "**Services are funded by OHIP**",
  AREA "Burlington | Hamilton | Niagara", "Open to all with a confirmed diagnosis of arthritis",
  LAST_UPDATED 2026-03-18. An OHIP-funded rehab programme with a documented Hamilton catchment is
  a benefit, not a support group. Needs the sub-agent's finding on whether it is delivered
  **in person in Hamilton**.

### 1b. Axis EXTENSION — the disability target-population nodes my assigned list did not name

The assigned list covered 19 conditions. The export carries **16 more** disability
target-population nodes. I enumerated all of them too (**24 records**), because a zero-coverage
axis the critic did not happen to name is worth exactly as much as one it did. Results:

| node | records | verdict |
|---|---|---|
| Amputations | 5 (all **War Amps**) | **COVERED at the provincial tier** — 5 hits in `notes/provincial_funder_register.md`, **0** in `programs.csv`/`local_resources.csv`, no Hamilton chapter or office (HQ Ottawa, AREA "Ontario"). Scoping rule → not a local row. Extract #17. |
| Dual Diagnosis | 1 | **NEW — Lynwood Charlton Forest Avenue Program**, youth 10–18, free, out-of-home respite, referral via Contact Hamilton. Extract #16. **The single best find of this extension.** |
| Wheelchair Users | 2 | already carried (Hamilton Steel City Wheelers, 02 #44) |
| Multiple Disabilities | — | Capability Support Services **Vis-Able** — already carried (02 #15) |
| Reading Disorder | 4 | Dyslexia Resource Centre ×2 already carried (02 #54); **International Dyslexia Association Ontario** = provincial, no Hamilton chapter |
| Psychotic Disorders / Schizophrenia | 3 | St. Joseph's **SCIS** — already in the pool (04 #20, 06 #14); its 9-programme sub-list (ACTT, Centralized Rehab, CTO, **Family Education Program for Schizophrenia**, HSC, Patient & Family Collaborative Support, inpatient, SOC, TOPSS) is worth a depth read |
| Anxiety Disorders | 1 | CMHA Hamilton **BounceBack** — CMHA Hamilton carried with 6 programmes (02 #35); check it is one of them |
| Eating Disorders | 2 | **NEDIC helpline** — national, no Hamilton presence → provincial tier |
| Homebound | 2 | HPL Home Library Service (carried, 02 #69); St. Joseph's Home Care Falls Prevention (55+, weak) |
| Veterans With Disabilities | 1 | **Veterans Affairs Canada Hamilton District Office** — federal programme, out of scope per the brief |
| Workplace Accident Victims | 2 | Office of the Worker Adviser (provincial); Hamilton & District Injured Workers' Group already carried (02 #59) |
| Communication Impairments | 1 | Early Words PSL — already carried (01 #57, 04 #1) |
| Accessibility Issues · Intellectual Disabilities · Compulsive Hoarding · Developmental Issues | 1 each | all resolve to bodies already in the pool (L'Arche, CLH, CMHA) |

---

## 2. JOB 2 — per-agency service-line walk

**Method per agency:** (a) group the complete Red Book export on `AGENCIES_LOCATIONS_AGENCY` and
read **every** line's `ELIGIBILITY` and `DESCRIPTION`; (b) load the agency's own services index
and diff it against (a). A hook = eligibility/description prose naming disability, mobility,
cognitive impairment, mental health, ODSP, or a support person — **regardless of title**.

| Agency | RB lines retrieved | hooked | own-site index loaded | own-site lines NOT in the export | new hooked lines (not already in the pool) |
|---|---|---|---|---|---|
| **VON Hamilton** | 12 | 11 | `von.ca/en/site/hamilton` 200 + `…/Meals-on-Wheels-Hot` 200 | — | **7** (Meals on Wheels ×1 node covering hot+frozen · Nursing at Home · Telephone Assurance · Volunteer Visiting · Hospice/Palliative Volunteer Visiting · Specialized Palliative Care · Adult Day Program[weak]) |
| **Ancaster Community Services** | 8 | 4 | `/programs-services/` 200 | 0 (8 = 8) | **2** (Meals on Wheels · Frozen Meals) |
| **Dundas Community Services** | 10 | 7 | `/` 200 (index) + `/meals-on-wheels/` 200 | 0 | **5** (Hot Meal ⚠ · Frozen Meal · Friendly Calling · Friendly Visiting · Short-Term Crisis Intervention) |
| **Glanbrook Community Services** | 9 | 3 (+**1 my regex missed**) | `/services/` 200 + 3 child pages 200 | 0 | **3** (Meals on Wheels **Hot** · the **LICO subsidy** on the meals programme · **Foot Care Clinic**) |
| **Flamborough Connects** | 6 | 2 | `/our-services/` 200 + 7 child pages 200 | **8** — Community Services · Food Bank Delivery · Senior Services · Seniors Social Connection · In-Home Help · Information & Referral · Community Guide · (resources tree) | **2** (Snow Angels *depth* — income test + City-subsidy mutual exclusion + Waterdown-only · In-Home Help *routing, stale*) |
| **Community Living Hamilton** | 6 | 5 | — (deeply walked already at 06) | — | **1** (Child Care Supports — merge with 06 #9, do not duplicate) |
| **Rygiel Supports** | **0** | 0 | `rygiel.ca/page-sitemap.xml` 200 — **33 pages, no services section**; `rygiel.on.ca` **DNS fail** | n/a | **0** — the agency publishes no service list anywhere |
| **YWCA Hamilton** | 25 | 10 | — | — | **0** — the only disability-gated line (The Opportunities Program) is already carried (06 #15); the other 9 hooks gate on newcomer/gender status |
| **Banyan Community Services** | 7 | 4 | `page-sitemap.xml` 200 + Grocer-Ease page 200 | 0 | **1** (**Grocer-Ease** grocery shopping and delivery) |
| **Good Shepherd Centres** | 29 | 12 | — | — | **2** (Non-Profit Homes · Adult Day Programs) |
| **Wesley** | 12 | 3 | — | — | **2** (Supportive Housing · Special Care Unit) |
| **Compass Community Health** | 15 | 2 | — | — | **0** — *negative result*: no disability-specific eligibility prose in any of 15 lines |
| **St. Joseph's Home Care** | 5 | 2 | `/client-services/help-at-home/home-maintenance` 200 | — | **1** (**Home Maintenance Program** ⚠ age conflict) |
| **Canadian Red Cross Hamilton** | 4 | 1 | branch page **403 to curl** (recorded, not worked around) | — | **0** — Transportation already carried (02 #65) |
| **Hamilton Public Library** | 8 | 1 | `hpl.ca/accessibility-services` 200 (hub + 4 children) | — | **0** — Home Library Service carried (02 #69); the whole Accessibility Services branch is already captured by gapfill #5/#6 |
| **TOTALS** | **156** | **68** | 15 agencies | **8** | **26** |

**The headline for the method, not just for Hamilton:** the critic's S2 said "walk the agency's
full list". Doing it revealed that **grouping the index by agency is not enough** — Flamborough
Connects publishes 14 service pages and the export holds 6. **S2's fix must be stated as: the
agency's OWN services index AND its full record set, diffed.** And the Glanbrook Foot Care Clinic
proves the second half: a *keyword* net over the eligibility prose still under-recalls ("physical,
mental, or financial limitations" contains no disability keyword). **The prose has to be read.**

### 2b. THE SILENT SET — the S2 shape measured index-wide (the number to carry to Peel/York/Simcoe)

The per-agency walk proves S2 for 15 agencies. This measures it for **the whole index**, which is
the form the finding needs to be in before the next area inherits it.

**Method:** over the complete grouped export, apply a disability-hook net to **ELIGIBILITY prose
only**, and separately apply a disability-keyword net to **NAME + CLASSIFICATIONS_TERM_NAME +
CLASS_TARGET_POP_NAME**. Count the records that pass the first and fail the second.

> **153 of 1,563 records carry a disability hook in their eligibility prose.**
> **56 of those 153 — 37% — have NO disability keyword in their name, their AIRS classification,
> or their target-population tag.**

**A keyword-driven sweep of a community index is structurally blind to more than a third of the
disability-relevant records in it — no matter how good the keywords are.** That is a stronger and
more portable statement of S2 than "walk the agencies", and it is measured, not argued.

I read all 56. The reassuring half: most resolve to rows the pool already holds (Fare Assist,
Snow Clearing Subsidy, Special Supports, RCF Subsidy, Home Management, ADP, Able Sail, the adult
day programmes, the CNIB/CHS lines, COAST, Extend-A-Family, L'Arche…). **Nine are new** and are
filed as extract #18–#26; three are disposed as out-of-scope at #27. The single most consequential:

- **#18 Stoney Creek Seniors Outreach Services** — "Seniors and people with disabilities who live
  in **Stoney Creek and Winona**." **This closes critic S7's residual.** S7 recorded that Dundas,
  Ancaster, Glanbrook and Flamborough each have a community-services body in the pool while Stoney
  Creek carried only HBIA, a soccer club and Trans-Cab. **Stoney Creek has one too** — and every
  pass missed it because its title says "Seniors". Hamilton's former-municipality axis is
  **five** bodies, not four.
- **#22 HART Hub Hamilton** — and behind it, **Hamilton Urban Core Community Health Centre**, a
  whole Hamilton CHC that returns **0 hits across the entire pool and 0 in `local_resources.csv`**
  while the sweep caught Compass and CSCHN.
- **#24 Farley Foundation** — an ODSP/CPP-D veterinary subsidy that is **not in
  `notes/provincial_funder_register.md` either** (0 hits). A hole in the provincial register that
  a local sweep surfaced.

**The recurring sub-shape, worth naming for the next area:** *a seniors-framed title with an
in-population disability clause in the body.* It caught us at least four times here — Stoney Creek
Seniors Outreach (#18), Wheels for **Seniors** (#21), Heritage Green **Seniors** Apartments (#26),
and every one of the meal programmes. The brief's carve-out ("a seniors-framed service that
explicitly names people with disabilities in its eligibility **is IN scope**") is not an edge case
in Hamilton — **it is where a large share of the yield lives.**

---

## 3. Verified absences — with METHOD

1. **No epilepsy record in the Red Book open-data export.** METHOD: case-insensitive regex
   `epilep` across **every field** of all 1,563 grouped records → **0**. Complete enumeration of
   the export, so no cap applies. ⚠ SCOPED: the export is a subset of the live index and
   `redbook.hpl.ca/search` is behind a bot check I did not defeat. **This is not an absence from
   Hamilton, only from the export.**
2. **Same method, same scoping, all 0 in the export:** `cerebral palsy` · `spina bifida` ·
   `hydroceph` · `muscular dystroph` · `sickle cell` · `thalassem` · `crohn` · `colitis` ·
   `inflammatory bowel` · `congenital heart` · `rare disease` · `rare disorder`.
3. **No Hamilton diabetes programme with a disability hook.** METHOD: all **17** records matching
   `diabet` pulled and read individually. Every one is either generic diabetes education/foot
   care (chronic-disease self-management, no disability eligibility) or a *dietary accommodation
   clause inside a meal programme*. **Verdict: NOT FOUND, not merely unswept.**
4. **Rygiel Supports publishes no service list.** METHOD: sitemap enumeration of the live host
   (`rygiel.ca/wp-sitemap.xml` → `page-sitemap.xml`, both 200) — 33 pages, none of them services.
   Plus **0 of 1,563** Red Book records. Two independent methods, same answer.
5. **Compass Community Health has no disability-gated service line.** METHOD: all 15 of its Red
   Book lines read individually; the closest, Mental Wellness Services, is "Open to all". A
   *negative* result recorded so nobody re-sweeps it.
6. **HPL's Accessibility Services branch has no children the pool has not already reached.**
   METHOD: loaded `hpl.ca/accessibility-services` (200) and read its own child list — Tools ·
   Accessible Collections · HPL AODA · Centre for Equitable Library Access — all four already in
   gapfill #5/#6. Plus all 8 HPL Red Book lines read; only Home Library Service (already carried)
   carries an eligibility hook, and it is framed on **homebound-ness**, not disability.

## 3b. Currency problems found (not absences — flags for the builder)

- **Glanbrook Foot Care Clinic** — own page publishes a **2025-only** schedule; no 2026 dates.
- **Flamborough Connects In-Home Help** — names "Ministry of Community and Social Services"
  (renamed MCCSS) and "Home and Community Care Support Services" (renamed **Ontario Health
  atHome**). Stale routing on a live page.
- **Banyan Grocer-Ease** — funder line names "Home and Community Care Support Services" **and**
  "United Way Halton & Hamilton" (now under **UWGH** per the standing fact). Two stale names.
- **St. Joseph's Home Care Home Maintenance** — funder "HCCSS"; page footer "Copyright © 2013".
- **Dundas Community Services hot meals** — the **directory carries a disability clause the
  agency's own page does not**. The uwhh shape reversed.
- **Flamborough Connects Seniors Social Connection Program** — states its own end ("**PAUSED** …
  funding … has concluded") behind a live services-index link.

---

## 3c. Diffed against the CARRIED ROWS (critic S1's rule applied to my own output)

The critic's S1 rule — *"a correction may not be filed against a carried row without quoting the
row's current value"* — so before filing anything I grepped `data/programs.csv` and
`data/local_resources.csv` directly:

- `Meals on Wheels` — **1 hit, and it is NOT Hamilton**: `loc_woodgreen` (WoodGreen, Toronto)
  mentions it in prose. **No Hamilton meals row exists.**
- `Grocer` — **2 hits, both false positives** on the substring: `loc_canadian_helen_keller_centre`
  ("go with you … to the **grocer**y store") and `prog_newtecumseth_community_transport`. **No
  grocery-delivery row exists.**
- `Home Maintenance` · `Snow Angel` · `Flamborough` · `Glanbrook` · `Ancaster Community` ·
  `Dundas Community` · `Home Library` · `Foot Care` · `Epilep` · `After Stroke` · `Spinal Cord` ·
  `Arthritis` — **0 hits each, in both files.**
- The `VON` hit in `programs.csv` is the substring inside `prog_peel_disability_additional_benefits`
  ("**prOVisioN**"-class match), not a VON row.

**Conclusion: every candidate in `10_axes_extract.md` is genuinely absent from the carried data;
none of my findings restates a row we already hold.** The two exceptions are declared as such —
Flamborough Snow Angels (DEPTH on 02 #64) and CLH Child Care Supports (merge with 06 #9).

## 4. Sub-agents declared

**One sub-agent, ONE level deep, model named explicitly as `opus`, spawned via the Agent tool
(`general-purpose`, `model: "opus"`).**

- **Brief given:** settle, for Hamilton Ontario, a **24-row condition-by-condition verdict**
  (HAMILTON-LOCAL / PROVINCIAL-ONLY / NOT FOUND) with the method named per row; harden or refute
  **Epilepsy South Central Ontario**'s currency from a source that is **not** the third-party
  hnhbhealthline directory (2025/2026 event, newsletter, annual report, **CRA registered-charity
  return**, job posting, funder announcement, dated social feed); and produce a six-test evidence
  block for every HAMILTON-LOCAL. Given the Red Book leads verbatim (the two Hamilton-exchange
  phone numbers, the `cfcanada_hamilton` handle, the AREP OHIP line, After Stroke node 40641) and
  the measured tooling facts (UA-spoofed curl · `r.jina.ai` · hnhbhealthline `displayservice.aspx`
  · CRA charity listing · Wayback CDX · **append "Ontario" to every search** · **do not defeat a
  bot check** · **may not spawn its own sub-agents** · shared WebSearch ceiling, mandatory
  out-of-search line).
- **Returned:** the full 24-row verdict table plus six-test evidence blocks for eight
  HAMILTON-LOCAL bodies, three hospital-clinic dispositions, two judgement calls handed back to
  me (Epilepsy SCO, Scleroderma Society of Ontario), and six named unsettled items.
- **Its reported tool-call count: 42** — 1 ToolSearch · 35 Bash (curl/parse) · **6 WebSearch**.
- **Its mandatory out-of-search line, reproduced verbatim:** "**I did NOT run out of WebSearch.**
  6 searches used, all for disambiguation after direct probing … No search quota error was
  returned."
- **Mid-run correction I sent it** (declared for the record): after measuring the export's
  epilepsy zero I messaged it to (a) return partial output rather than go deep on the tail,
  (b) prioritise Epilepsy SCO currency → the three Hamilton-phone-number leads → LDAO → After
  Stroke, and (c) use the `redbook.hpl.ca/node/<id>` route I had just proved. It completed on the
  original brief before the reprioritisation could change much.
- **The single best method fact it brought back, worth carrying to Peel/York/Simcoe:**
  `hnhbhealthline.ca/alphaListing.aspx?filter=<LETTER>` returns the **full A–Z organisation index
  with a city column** for the whole HNHB region, **server-rendered and fetchable**. Pulling all
  26 letters once and regex-filtering is far cheaper than per-org probing, and it produced most
  of the verdicts below. ⚠ Casing trap: the href is `displayService.aspx` (capital S) on listing
  pages but `displayservice.aspx` in external links — **both resolve**.

---

## 5. Queries and URLs — including the empty ones

**Local / export (no network):** 5 regex passes over the complete grouped export
(`pop` node select · full-record condition terms ×10 · `diabet` ×1 · agency group ×15 ·
targeted record dumps ×2). Every count in §1 and §2 comes from these.

**A route worth recording for the next area:** `redbook.hpl.ca/**search**` is WAF'd, but
`redbook.hpl.ca/**node/<id>**` is **not** — plain UA-spoofed curl returns 200 and the record page
renders the **complete** record, including fields the open-data export truncates or omits and a
human-readable "**Last Full Update**" date. I used it to harden three candidates
(2236 · 5641 · 41206) from record-level to page-level evidence. **Pull the id from the export,
then load the node page** — that combination is uncapped, unblocked, and dated.

**Fetched, LOADED-OK 200:**
`redbook.hpl.ca/node/2236` (Stoney Creek Seniors Outreach — full record incl. address, phone,
email, service list, "Last Full Update: April 7, 2026") ·
`redbook.hpl.ca/node/5641` (Heritage Green — "Rental rates are as directed by the City of
Hamilton", "Last Full Update: July 6, 2026") ·
`redbook.hpl.ca/node/41206` (PAWS — full eligibility list, **no contact published**) ·
`lynwoodcharlton.ca/live-in-treatment/forest-avenue` (6-bed, free, ages 10–18, referral via
Contact Hamilton) ·
`goodshepherdcentres.ca/services/good-shepherd-non-profit-homes-hamilton/` (9 named sites,
"© 2026", fax-in application form) ·
`ancastercommunityservices.ca/programs-services/` · `…/meals-on-wheels/` · `…/frozen-meals/` ·
`dundascommunityservices.on.ca/` · `…/meals-on-wheels/` ·
`glanbrookcommunityservices.ca/services/` · `…/meals-on-wheels-hot/` · `…/foot-care-clinic/` ·
`…/info-referrals/` ·
`flamboroughconnects.ca/our-services/` · `…/community-services/` · `…/food-bank-delivery/` ·
`…/senior-services-flamborough-ontario/` · `…/seniors-social-connection-program/` ·
`…/snow-angels/` · `…/information-referral/` · `flamboroughconnects.ca/in-home-help/` ·
`von.ca/en/site/hamilton` · `von.ca/en/locations/hamilton` · `von.ca/en/von-care/Meals-on-Wheels-Hot` ·
`stjosephshomecare.ca/client-services/help-at-home/home-maintenance` ·
`hpl.ca/accessibility-services` ·
`banyancommunityservices.org/wp-sitemap.xml` · `…/page-sitemap.xml` ·
`…/what-we-do/helping-adults/grocery-shopping-program-grocer-ease/` ·
`rygiel.ca/wp-sitemap.xml` · `rygiel.ca/sitemap_index.xml` · `rygiel.ca/page-sitemap.xml`

`http://seniorsoutreach.net/` + `/pagefiles/aboutus.html` + `/pagefiles/contact.html` (Stoney
Creek SOS — the disability clause confirmed independently of the Red Book) ·
`redbook.hpl.ca/node/6306` (Text with 911, "Last Full Update: March 13, 2026")

**⚠ An HTTP-ONLY host, worth a standing note.** `https://seniorsoutreach.net/` returns **curl exit
000**; `http://seniorsoutreach.net/` returns **200**. DNS resolves fine (107.180.46.162, Outlook
MX). **The site has no TLS at all.** Any stored URL must keep the `http://` scheme or the next
freshness pass will score it as a dead link — and the memory note on bot-block false-negatives
(*"a curl/WebFetch 404-or-refused on a gov/portal host is often bot-blocking, not a dead link"*)
has a **sibling failure mode: a scheme mismatch**. Note also that `r.jina.ai` cannot help here,
because it requires the inner scheme to stay `https`.

**Blocked / empty — recorded, not worked around:**
- `redcross.ca/…/hamilton-branch-transportation` → **403** to UA-spoofed curl. Not retried through
  `r.jina.ai` because the line is already carried (02 #65) — no decision depended on it.
- `rygiel.on.ca/sitemap.xml` and `/wp-sitemap.xml` → **curl exit 000, DNS does not resolve.** The
  live host is `rygiel.ca` (which is what our carried row already stores — no correction needed).
- `compassch.org/wp-sitemap.xml` → **200 but an application error page** ("Missing Controller"), not
  a sitemap. Compass runs a non-WordPress CMS; no sitemap route found. Its 15 Red Book lines were
  read instead, and the result was negative anyway.
- `redbook.hpl.ca/search?…` → **not attempted.** Sucuri human-verification interstitial, measured
  on the 02 run. **Bypassing a bot check is out of bounds**; this is why every export-based absence
  above is scoped rather than asserted.

**⚠ MANDATORY LINE — did I run out of search?**
**No.** I ran **zero** WebSearch calls myself; my whole JOB 2 leg was direct URL probing, sitemap
enumeration and local analysis of the open-data export, exactly as the brief's budget rule asks.
The agent-tree's shared WebSearch budget was spent entirely by the single declared sub-agent, and
its own out-of-search line is reproduced in §4.

## 6. Tool-call count

**~48 tool calls by me**: file reads 5 · repo greps and diffs 6 · python analysis over the export
10 · curl batches 11 · Agent spawn 1 · ToolSearch 1 · SendMessage 1 · file writes/edits 13.
**Zero WebSearch calls of my own** — the whole JOB 2 leg was direct URL probing, sitemap
enumeration, Red Book node-page loads and local analysis of the open-data export.
**Plus 42 by the declared sub-agent** (§4), of which 6 were WebSearch.
**Agent-tree total ≈ 90 tool calls, 6 WebSearch.**

---

## 7. What I could NOT settle — handed up explicitly

1. **Epilepsy South Central Ontario's current operation.** Hunted specifically; no dated
   non-directory evidence exists. **PHONE 289-639-8393.** If it is dormant, Hamilton has no
   epilepsy body at all — the A–Z sweep found no other one sited here.
2. **Dundas Community Services hot meals — does the disability clause still apply?** The Red Book
   says "Seniors or adults living with a disability"; the agency's own page says "Seniors or
   older adults". **PHONE 905-627-5461.**
3. **St. Joseph's Home Care Home Maintenance — is the 60+ gate real?** The record reads the
   disability stream as an alternative to 60+; the own page reads 60+ as a hard gate on everyone.
   This decides whether the programme is in our population at all. **PHONE 905-522-6887 x2252.**
4. **Heritage Green Seniors Apartments — is it City-administered RGI?** "Rental rates are as
   directed by the City of Hamilton" suggests yes, which would attach it to
   `prog_hamilton_access_to_housing` and its Modified Unit Request route rather than standing
   alone. **Verify from the City side.**
5. **Glanbrook Meals on Wheels subsidy thresholds.** The LICO formula is real and quoted, but the
   three supporting documents are **Adobe Acrobat cloud viewer links — JS-only**. A browser is
   needed to read the actual income cut-offs.
6. **Glanbrook Foot Care Clinic 2026 schedule.** Own page publishes 2025 dates only.
7. **Crohn's and Colitis Canada Hamilton Chapter.** Exists in hnhbhealthline (updated 2026-02-04)
   with a **Toronto** mailing address, while the charity's own chapter index **404s**. Classic
   uwhh shape — a chapter that exists only in a third-party directory.
8. **Whether MODC "Hamilton Young Stroke Survivors" IS the Hamilton delivery of the After Stroke
   programme** (Red Book 40641) or a separate offering. Two records, one axis, unreconciled.
9. **`rygiel.ca/new-era/`** — an unexplored page on a carried org's site that may be a rebrand or
   programme relaunch. One load would settle it.

## 8. Method corrections this sweep produced (for the runbook, not just for Hamilton)

1. **The export's collapse method was wrong.** Group on `OBJECTID` sequence, not on `ID` — 3,945
   of 5,508 rows are null-`ID` continuation rows (§0). Grouping on `ID` creates a phantom record.
2. **S2 must be stated as "the agency's OWN services index AND its full record set, diffed."**
   Grouping the index by agency is not enough: Flamborough Connects publishes 14 service pages
   and the export holds 6.
3. **A hook-keyword net over eligibility prose still under-recalls — the prose must be read.**
   Glanbrook's Foot Care Clinic ("physical, mental, or financial limitations") contains no
   disability keyword and my own regex missed it.
4. **37% is the number to carry.** 56 of the 153 records with a disability hook in their
   eligibility prose have no disability keyword in name, classification or target-population tag.
5. **`redbook.hpl.ca/node/<id>` is not WAF'd even though `/search` is.** Pull ids from the export,
   then load the node page — uncapped, unblocked, and it carries a human-readable
   "Last Full Update" date the export lacks.
6. **`hnhbhealthline.ca/alphaListing.aspx?filter=<LETTER>` is a fetchable A–Z organisation index
   with a city column** for the whole HNHB region. 26 pulls beats per-org probing. Casing trap:
   `displayService.aspx` on listing pages vs `displayservice.aspx` in external links — both work.
7. **A local-exchange phone number on a provincial charity is a LEAD, never evidence** (§1a).
8. **A scheme mismatch is a sibling of the bot-block false-negative.** `seniorsoutreach.net` is
   **HTTP-only**; `https://` returns curl exit 000 while `http://` returns 200. Store the scheme
   that works, or the next freshness pass scores a live org as a dead link.
9. **Seniors-framed titles are where a large share of the yield lives** — not an edge case (§2b).
