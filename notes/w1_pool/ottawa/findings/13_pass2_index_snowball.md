# Ottawa — pass 2, index + snowball (`13_pass2_index_snowball`)

**Model: Opus (claude-opus-5), named explicitly on the spawn.** Run 2026-08-21.
Register `notes/w1_pool/ottawa/ottawa_pool.csv` (396 rows, O001–O396, FROZEN) read FIRST.
This file reports **NEW candidates only** plus **corroboration verdicts** on pass-1
single-witness items. Nothing here re-states a candidate the register already holds.

**Why this modality exists:** pass 1's `02_211index` exhausted WebSearch at the full 200/200,
contributed **39 single-modality candidates**, and reported roughly half its write-up
budget-truncated. Its specific unfinished thread was named: it pulled **3 of the 21 leaf nodes**
of `champlainhealthline.ca`'s disability taxonomy and listed the other 16 as "a real gap."
**I pulled all 20 distinct node ids, and it cost zero WebSearch calls.**

Cite by NAME — these are not registered ids.

---

# PART 1 — NEW candidates from the champlainhealthline taxonomy

Method and node table are in the hunt record. Headline: 20 nodes → 439 in-region + 108
out-of-region rows → **381 distinct records**, **177 with an Ottawa-area address**, of which
**73 have no name match anywhere in the frozen register**. Every one below was then read at
RECORD level for its **Eligibility / Target Population** prose, because the index both
under-includes and over-includes.

## The three best

### BEING Studio
- **What it is:** a working art studio and artist collective for adults with developmental
  disabilities — studio space, tools, representation, exhibitions, and **commercialisation of
  the artists' own work**.
- **Who runs it:** BEING Studio, registered non-profit arts organisation (charity tier).
- **Which municipality:** City of Ottawa (single-tier). Premises inside the Bronson Centre.
- **Catchment:** healthline `Area Served` field, verbatim: **"Ottawa (City of)"**.
- **Disability hook (quoted eligibility):** **"Residents of Ottawa, 19 years and older who have
  a developmental disability."** Own site, verbatim: *"BEING is a diverse community of artists
  with developmental disabilities."*
- **Ages:** 19+.
- **Cost / value:** **"$100-$268 per month, fees eligible for reimbursement under Ontario
  Passport Program."** ⚠ This is the operational fact that makes it worth a row — it is a
  **named Passport-reimbursable community-participation purchase**, the exact question a
  Passport-funded family asks and the exact answer our Passport rows cannot currently give for
  Ottawa.
- **How to apply:** email `studio@beingstudio.ca` to book a tour or a trial date, or call.
  No DSO referral required — this is a direct-purchase door, not an allocated one.
- **URLs:** `https://www.champlainhealthline.ca/displayService.aspx?id=210275` (LOADED-OK 200,
  19,009b, curl+browser-UA) · `https://beingstudio.ca` (LOADED-OK 200, 18,663b — own site, an
  independent second witness for the disability hook).
- **Contact:** 613-234-8497 · `studio@beingstudio.ca` · The Bronson Centre, 211 Bronson Ave
  Rm 304, Ottawa ON K1R 6H5. Wheelchair accessible. Hours published per day
  (Mon–Fri 10am–2:30pm, plus Tue/Wed evenings 6–8pm, Sat 9–12 and 1–4). Source: the healthline
  record. ED Walter Howell; administrator Irene Gambone.
- **Currency evidence:** healthline record **"last completely updated on February 5, 2026"**
  (registry date — STRONG for existence/catchment, WEAK for currency per the schema rule), plus
  a live own-site load of current programme copy the same day I ran.
- **Confidence:** high — two independent surfaces, quoted eligibility, a fee schedule.
- **Modality + provenance:** healthline node 10428 (Fitness, Recreation and Social Programs for
  People with Disabilities), in-region repeater.
- **Already carried?** `grep -i "BEING Studio" data/local_resources.csv data/programs.csv` → **0
  hits.** Not in the Ottawa register either.

### Métis Nation of Ontario — Ottawa Community Support Services (and the MNO caregiver stream)
- **What it is:** MNO's **Community Support Services** delivered from an Ottawa office —
  medical transportation, advocacy, referrals, reassurance calls, friendly visiting — plus a
  **separate MNO caregiver peer-support/education stream** listed at the Slater St office.
- **Who runs it:** Métis Nation of Ontario (Indigenous governance body; provincial-delivered-
  locally).
- **Which municipality:** City of Ottawa. Two distinct addresses, two distinct records.
- **Catchment:** both records' `Area Served`, verbatim: **"Ottawa and area"**.
- **Disability hook:** ⚠ **read the eligibility, not the title.** The Ottawa CSS record's
  eligibility is **"People who are frail, elderly and or chronically ill"** — *chronically ill*
  is the in-scope hook and *elderly* is not a gate but one of three alternatives. The caregiver
  record's eligibility is **"Members of the Métis community who regularly provide physical,
  social, or emotional supports"** — no age or diagnosis gate at all.
- **Ages:** not stated on either record.
- **Cost:** **"None"** / **"Free"**.
- **How to apply:** call; **"no referral required"**; the CSS record adds that referrals are
  accepted from family, caregivers, health professionals, agencies or self.
- **URLs:** `…displayService.aspx?id=208440` (LOADED-OK 200) MNO Ottawa CSS ·
  `…displayService.aspx?id=208430` (LOADED-OK 200) MNO caregiver support ·
  `…displayService.aspx?id=208439` (LOADED-OK 200) MNO Aboriginal Healing and Wellness.
- **Contact:** CSS **613-748-1880**, `carmenp@metisnation.org`, 214 Montreal Rd Suite 400,
  Ottawa K1L 8L8 · caregiver stream 613-798-1488 / 1-800-263-4889 ext 7, 66 Slater St Suite
  1100, Ottawa K1T 5H1.
- **Currency evidence:** records last completely updated **June 5, 2026** (CSS) and **June 24,
  2026** (caregiver). Registry dates — needs a first-party MNO artifact at verification.
- **Confidence:** high on existence and catchment; medium on the under-65 population match,
  which turns on how hard "frail, elderly and or chronically ill" is applied in practice.
- **⚠ Already carried? THIS IS THE CATCHMENT-STOPS-SHORT CASE.**
  `grep -i "Métis Nation" data/programs.csv` → **`prog_mno_community_support_services_simcoe`**,
  "Community Support Services Program — Métis Nation of Ontario (Midland)", `last_verified_date`
  2026-08-20. Its `serves_municipalities` enumerates **eighteen Simcoe-area municipalities and
  no Ottawa**. We carry the programme; we do not carry the Ottawa delivery site. Its own notes
  already flag the wedge-relevant sentence — *"CSS Coordinators can also provide support with
  FILLING OUT FORMS, applying for … ODSP FORMS"* — so an Ottawa Métis family is currently
  invisible to a capability we already model. **This is a sibling local row (or an `EDIT`),
  and it is invisible to a "do we carry this body?" check.**

### Residential Placement Advisory Committee (RPAC) — Eastern Ontario
- **What it is:** the **statutory** committee that reviews the residential placement of a child
  or youth — whether the placement and plan of care actually suit the child — and advises the
  parents and the youth on alternatives. This is a right a family has and will not be told
  about; it is the sort of find the brief points finders at.
- **Who runs it:** a committee constituted under Ontario child-and-family-services legislation
  (provincial, convened locally). Its published contact is an Eastern Ontario coordinator.
- **Which municipality:** City of Ottawa; `Area Served` reads **"Ottawa (City of)"** while the
  coordinator's own email is `rpaceasternontario@rogers.com`, so the operating grain is
  plausibly wider than the filing. **Flagged, not asserted** — the verifier should settle it.
- **Disability hook (quoted eligibility):** **"Children and youth 18 years and under who will be
  living in a residential facility of 10 or more beds for a period of more than 90 days."**
  Not disability-gated on its face, but residential placement at that grain is overwhelmingly
  the developmental-disability and complex-needs population — the same class as the ANCHOR
  ruling in `00_scope_rulings.md` (relevance, not eligibility, is the test).
- **Ages:** 18 and under.
- **Cost:** **"None"**.
- **How to apply:** call. Meetings are scheduled by the coordinator "as the need arises"; the
  committee "meets several times per year to perform case reviews."
- **URLs:** `…displayService.aspx?id=211916` (LOADED-OK 200). **No own website exists** — which
  is exactly why no other modality found it.
- **Contact:** **613-741-2599 / 1-888-741-2599**, `rpaceasternontario@rogers.com`.
- **Currency evidence:** record last completely updated **September 15, 2025** — the oldest of
  my top finds, and the one most in need of a phone call.
- **Confidence:** medium-high on existence, medium on currency. **PHONE at verification.**
- **Already carried?** `grep -i "Residential Placement Advisory"` → **0 hits** in `data/` and 0
  in the Ottawa register.

## The rest of the new pile

Each read at record level; eligibility quoted; all `grep`-checked against `data/` (0 hits
unless noted) and against `ottawa_pool.csv` (0 hits unless noted).

**Day programmes / community participation (adults)**
- **Ottawa Foyers Partage** — francophone; eight homes plus two supported-independent-living
  apartments. Eligibility: *"Adults 18 years and older with multiple disabilities, including a
  physical disability."* Fees **"$80 - $130 average"**. Route is the **DSOER two-hop**:
  *"Contact Developmental Services Ontario Eastern Region (DSOER) at 1-855-376-3737 … Waiting
  list for funded spots."* 764 Belfast Rd, 613-744-3562, `info@ofp.ca`. Record id 212372,
  updated **March 18, 2026**; own site `https://www.ottawafoyerspartage.org/` LOADED-OK 200
  (231,598b). **High.**
- **Ottawa Foyers Partage — ComputerWise** — a distinct record (id 212371, updated **Feb 9,
  2026**): assistive-tech makerspace, 3D printers, accessible design software, laser cutting.
  Eligibility *"Adults 18 years and older living with developmental and physical disabilities."*
  Filed under the **Employment Assistance** node. **High.**
- **Ottawa-Carleton Lifeskills (OCL)** — Community Participation Support day programme, a
  **Home Share** programme (individual lives in staff's own home), and 7 residential locations
  including *"total care/high medical needs."* Eligibility: *"Developmentally disabled adults,
  18 years of age or older."* 1 Brewer Hunt Way Unit 9, 613-254-9400, `info@ocl.ca`. Record id
  212146, updated **June 24, 2026**; own site `https://ocl.ca/` LOADED-OK 200 (95,599b).
  **High.** Home Share is a service class we should not miss in a new area.
- **Sonshine Families (Sonshine Community Ministries)** — two named day programmes, **R.A.Y.S.**
  (adults with developmental *and physical* disabilities — cerebral palsy, seizure disorders)
  and **B.E.A.M.** (behavioural, global developmental delay, autism), Mon–Fri 9–3 year-round.
  Eligibility: *"People of all ages with developmental and physical disabilities."* Christian-
  values setting, stated. 3735 St Joseph Blvd Unit 1, Orléans K4A 0Z7. Record id 211676, updated
  **June 15, 2026**; own site `https://sonshinefamilies.ca/` LOADED-OK 200. **High.**
- **Main Street Community Services** — Kanata. Therapeutic residential and respite homes, Adult
  Day Program, Social Learning Day Program, Developmental Day Program, **After School Program,
  summer camp, March break camp**, and Down-syndrome youth groups. Eligibility: *"Individuals 5
  years and older who are challenged by a disability or an exceptionality."* 1002 Beaverbrook
  Rd, 613-831-6606. Record id 212567, updated **January 28, 2026**; own site LOADED-OK 200
  (31,068b), verbatim: *"Celebrating the Individuality of people with developmental disabilities
  and mental health needs … serving Ottawa and the surrounding areas."* **High.**
- **Fostering Forever Friendships** — day programme, *"adults 18-45 years old with special
  needs"*; eligibility field reads *"Adults with exceptionalities."* 1485 Duford Dr, Orléans,
  613-799-7021. Record id 197165, updated **March 16, 2026**; own site LOADED-OK 200. **Medium-
  high** — the 18–45 band is unusual and worth quoting exactly on any row.
- **Patro d'Ottawa** — ⚠ a **general** francophone community centre whose eligibility field says
  only *"Individuals aged 4 and older"* — but whose service description carries a real named
  stream: *"Integration of adults with intellectual disabilities through daily autonomy,
  personal development … workshops, diverse recreational activities, referral to specialised
  services."* This is the 37%-measurement shape in miniature: the hook is in the description,
  not the eligibility field. 33 Patro St, 613-789-7733. Record 212057, updated **July 22,
  2026**; own site LOADED-OK 200 (206,283b). **Medium** — the stream needs first-party
  confirmation it still runs.
- **Social Network for Youth of Ottawa-Carleton** — peer-organised social/recreational skills.
  Eligibility: *"Mildly developmentally-delayed youth 13-25 years old … Grad Club: mildly
  developmentally-delayed persons 25 years and older."* Answering machine 613-237-0113,
  `snforyouthottawa@gmail.com`. Record 211700, updated **March 18, 2026**. ⚠ Own site
  `socialnetwork.cfsites.org` returned 200 but only **1,210 bytes** — a near-empty free-host
  page, NOT a working site. **Medium-low; verify by phone.** A volunteer-run body with no real
  web surface is exactly the class no other modality reaches.

**Sport, recreation and arts (the axis pass 1 covered thinnest for adults)**
- **Propeller Dance** — integrated dance company; classes Sept–May, workshops, performance.
  Eligibility: *"individuals 4 years and older of all ability/disability types and experience,
  including those without a disability."* Fees **$13–$15/class**, *"Subsidies available * no one
  will be turned away due to financial reasons."* `Area Served`: **"Ottawa (City of) ; Gatineau
  * digital programming available outside Ottawa"** — cross-border, worth carrying. Record
  211947, updated **September 9, 2025**; own site `https://propellerdance.com/` LOADED-OK 200
  (27,765b). **High.**
- **SkiAbility Ottawa** — towed water sports, *"any disability, any severity"* — sit-skiing,
  wakeboarding, barefoot. Eligibility: *"Persons with a disability * 4 years and older * some
  exceptions may be made for siblings, where family support is key."* Based at Kars.
  613-692-4898. Record 211724, updated **October 8, 2025**; own site LOADED-OK 200 (4,236b —
  thin, flag it). **Medium-high.**
- **Special Hockey Heroes** — *"Hockey team and program for children with a mental or physical
  disability."* 586 Chenier Way, Orléans, 613-796-5333. Record 211662, **updated July 10,
  2026** — the freshest record in my pile. ⚠ Its published website
  `ottawaspecialhockeystars.ca` **does not resolve over TLS (curl exit 000) and 301s with an
  empty body over plain HTTP** — the record is fresh but the web surface is not. **Medium;
  phone before shipping.**
- **GleeCeptional** — singing club, *"Individuals 12 years and older with an exceptionality"*;
  **$80/year**; summer camps and trips; explicitly *"a parent-free environment."* Meets at
  St. Thomas the Apostle Church, 2345 Alta Vista Dr. 613-986-4299. Record 212159, updated
  **November 6, 2025**. Web presence is a Facebook page only — per the brief, Facebook groups
  are out of scope as *entities*, but this is a real organisation whose only surface is one.
  **Medium.**
- **Happy Trails Riding Stables — Special Needs Recreational Program** — Carlsbad Springs;
  minimum four 2-hour sessions, mandatory assessment. Eligibility: *"Individuals 4 years and
  older with developmental disabilities."* ⚠ **Fee currency defect quoted from the record
  itself: "requires a $50 assessment fee (2019)"** — the source dates its own figure to 2019.
  613-822-1482. Record 212203, updated **October 2, 2025**; own site LOADED-OK 200 (14,825b).
  **Medium — do not carry the fee without re-confirming it.**
- **The School of Dance — "Connecting with Dance"** — a **free** ("Fees: None") adapted dance
  programme **for people with Parkinson's disease**, care partners encouraged. Runs at two named
  accessible venues. Eligibility: *"Individuals diagnosed with Parkinson's Disease."* No age
  gate, so young-onset Parkinson's is in our 0–65 band. 613-238-7838. Record 211565, updated
  **November 28, 2025**; own site LOADED-OK 200 (28,724b). **High** — a free, condition-specific
  programme with no age floor is a strong row.
- **"Catch A Smile!" — FISF** — **free** accessible fishing and boating, a fleet of three
  wheelchair-accessible pontoon boats, operating from Dow's Lake Boathouse and both Long Island
  Locks. Eligibility: *"Persons with special needs …"*; *"no referral required."*
  `patobrien@sympatico.ca`. Record 212136, updated **April 21, 2026**; own site LOADED-OK 200
  (52,726b). **Medium-high** — seasonal, so verify the current season.

**Equipment, money and rights**
- **STRIDE Assistance for the Disabled — Grant Assistance Program (G.A.P.)** — a **local
  equipment grant fund**, plus a recycled-equipment depot selling on a *"payment-to-purchase
  plan."* Eligibility: *"Low-income individuals, those facing deterioration in their physical
  condition which necessitates on-going changes in equipment, or those whose equipment costs are
  prohibitive."* Route: *"fully completed applications and referrals from therapists or social
  services … reviewed on a first-come monthly basis. Expiry date for approved grants is four
  months,"* and it will *"cost-share with other agencies."* Delivery $40 one way / $50 both.
  Record 211634, **updated June 25, 2026**; own site `https://stridewheelchairsplus.ca` LOADED-OK
  200 (32,520b, but only ~3.5KB of extractable text — JS-heavy, flag it). **High on the
  programme, and this record also settles the pass-1 STRIDE address conflict — see Part 2.**
  `grep -i STRIDE data/` matches only `loc_strides_toronto` (**Strides Toronto** — a different
  organisation entirely; not a duplicate).
- **The War Amps** — national HQ **is in Ottawa** (2827 Riverside Dr). Runs the **CHAMP** Child
  Amputee Program: *"Financial assistance to child amputees, birth to 18 years, and their
  families for artificial limbs, recreational devices, travel to prosthetic facilities and
  support of amputee youth over 18 years to seek a higher education,"* plus **JUMPStart**
  (computer equipment for children with multiple amputations) and an Adult Prosthetics Program.
  Fees **"None"**; *"no referral required."* 1-800-267-4023 (CHAMP). Record 14978, updated
  **November 12, 2025**. `Area Served`: **"Canada"** — so this is a **province-wide/national
  body reaching Ottawa**, like `loc_arch`, not an Ottawa-local row. **High, and flagged as
  probably belonging at national grain rather than in the Ottawa area rows.** 0 hits in `data/`.
- **Ottawa Community Foundation** — appears under the **Financial Assistance for People with
  Disabilities** node, and its own eligibility prose disqualifies it for our purposes: *"Grants
  are made to non-profit … organizations must be based in Ottawa,"* and it explicitly does **not
  fund "individuals"** or "sports and recreation." **OUT OF SCOPE — recorded so it is not
  re-found.** A clean instance of the node over-including.

**Health and mental health**
- **CMHA Ottawa — Dual Diagnosis Case Management** — *"Persons 18 years and older with a dual
  diagnosis and complex needs (developmental disability and mental health diagnosis)"*; **free**;
  time-limited to one year; **"Individuals eligible for … DSOER must be referred by the DSOER."**
  311 McArthur Ave Unit 301, 613-737-7791, TTY 613-737-9480. Record 210244, updated **June 18,
  2026**. The register mentions a CMHA dual-diagnosis programme in passing via pass 1's node
  pull; **this record supplies the eligibility, the fee, the one-year limit and the DSOER
  referral gate, none of which the register carries.** Treat as a **depth addition**, not a new
  body. **High.**
- **The Phoenix Network Inc.** — brain-injury clinic: inpatient/outpatient immersion therapy,
  **respite care**, long-term living, chronic pain, neuropsych assessment. Eligibility:
  *"Individuals 18 years and older with brain injuries * patient must be medically stable."*
  Fee-for-service. 2450 Lancaster Rd Unit 36, 613-733-6313. `Area Served`: **"Québec ; Ottawa
  (City of)"**. Record 212046, updated **March 3, 2026**. **Medium** — a fee-for-service private
  clinic; ships only on the `00_scope_rulings.md` PPRC logic if it is publicly funded, which I
  did not establish. Flag for the same test.
- **Mental Illness Caregivers Association of Canada (MICA)** — ⚠ **a title/eligibility mismatch
  worth recording.** The name says caregivers; the eligibility field says *"Adults living with a
  mental illness."* Peer support group, recreational and educational activities. 613-884-6422,
  `info@micaontario.com`, own site LOADED-OK 200 (5,471b). Record 212757, updated **April 9,
  2026**. **Low-medium — the register should carry both readings, not pick one.**
- **Carefor Health & Community Services** — a **large** Ottawa community-support agency the
  frozen register does not contain at all (`grep -i carefor ottawa_pool.csv` → 0;
  `grep -i carefor data/` → 0). Adult day programme, **caregiver support**, homemaking, respite
  care, palliative/hospice, personal support. ⚠ Eligibility field reads **"No restrictions"** and
  fees **"Set fee"** — so the disability hook is *not* established by this record and it must be
  read on Carefor's own surface. 760 Belfast Rd, 1-833-922-2734, TTY 613-740-5786. Records 209970
  and 211064, updated **February 5, 2026**; own site `https://carefor.ca/` LOADED-OK 200
  (37,647b). **Recorded as a strong LEAD, not a candidate** — a body this size with an unstated
  hook is precisely what the eligibility rule is for. **Highest-value unfinished thread I am
  handing on.**
- **Coalition of Community Health and Resource Centres of Ottawa** — the routing body over
  **"six Community Health Centres, six Community Resource Centres, and a Community Service
  Centre"** with a which-CHRC-serves-my-address finder. Eligibility *"Varies according to
  programs."* Record 211330, updated **January 30, 2026**; own site `https://coalitionottawa.ca/`
  LOADED-OK 200 (21,409b). **Routing knowledge of high value in a city where the CHC/CRC layer
  IS the front door** — the register holds several individual CRCs (EORC, WOCRC, Orleans-
  Cumberland) but not the body that enumerates all thirteen.

**Sensory / condition-specific, new to the register**
- **VOICE for Deaf and Hard of Hearing Children — Ottawa Chapter** — parent/professional
  organisation, auditory-verbal therapy advocacy, school-system advocacy, family events.
  `Area Served`: **"Ottawa (City of)"**; head office is Oakville, so this is a **regional body
  based elsewhere whose catchment includes Ottawa** — in scope and stated as such. 416-880-7162,
  `admin@voicefordeafkids.com`. Record 211409, updated **October 9, 2025**. 0 hits in the Ottawa
  register, 0 in `data/`. **Medium** — the Ottawa chapter's own local activity is not evidenced
  by this record.
- **Canadian Council of the Blind — National Office, Ottawa** — 14 Chamberlain Ave Suite 200,
  613-567-0311; membership **$10/yr**; `Area Served` **"Ottawa (City of)"** despite being the
  national office. Record 210960 (and a duplicate at 12564), updated **January 6, 2026**. 0 hits
  in the register or `data/`. **Medium-low** — advocacy body, thin family-facing service.

**Checked and EXCLUDED, recorded so they are not re-litigated**
- **Canadian Cerebral Palsy Sports Association** (id 210951, House of Sport, Ottawa) — sits on
  the disability-recreation node but its eligibility field reads **"Provincial associations"**
  and `Area Served` **"Canada"**. It serves *organisations*, not families. **Over-inclusion by
  the node** — the same shape as pass 1's Veterans-service-under-disability-transportation catch.
- **Active Abilities Canada** (210474) — national alliance of agencies, `Area Served` "Canada",
  eligibility is about joining a network. Not a family-facing service.
- **Action Life Ottawa** (210470) — despite sitting on the disability-advocacy node, it is an
  anti-euthanasia/anti-abortion education body. No service to a disabled person or family.
  **Out of scope.**
- **Canadian Hard of Hearing Association** (35447) — national HQ in Ottawa, `Area Served`
  "Canada", membership organisation. National grain, not an Ottawa row.
- **Private-pay home care and trades** on the community-support / respite / home-modification
  nodes: **CBI Home Health (two sites), SE Health Ottawa, Comfort Keepers, Home Instead,
  Alternacare, Freiheit Care, My Place Home Care, Royal Family Healthcare, Precision Health
  Group–Edgewood, BuildAble, Renos4Life, Styles Design Build, Walk in Tubs Canada, Conval-Aid,
  ABA Connections, Building Blocks, Maximum Potential Autism Services, The Portia Learning
  Centre** (eligibility literally *"No restrictions"*). Private businesses selling to families —
  the class the brief excludes. **Conval-Aid is worth one line of routing knowledge only:** it is
  an **ADP-authorised vendor** and its record states the ADP mechanics (*"up to 75% funding
  through … the Ontario Assistive Devices (ADP) program"*, rentals while awaiting approval, OT
  seating-and-mobility assessment required).
- **Federal offices filed under the disability nodes** — CRA (two records), CMHC, Veterans
  Affairs Canada Ottawa. Federal programmes are already carried; a federal office is not a local
  delivery agent.
- **Group homes / Residential Services Homes** appearing individually — Elmwood Lodge, Hampton
  Lodge, Mon Plaisir Residence, Résidence Duford, Rothwell Heights, Springfield Residence,
  Cumberland Lodge, Parkway House, Journey House, Destiny's Way, Garden Terrace. These are the
  individual instances of the class the register already holds as **O144 Residential Services
  Homes**. Recorded as enumeration consumed, not as eleven new candidates.

---

# PART 2 — corroboration verdicts on single-witness SHIP proposals

The register reports **34 of 86 SHIP proposals resting on exactly one modality**. I derived that
list from the frozen CSV by script and split it: **17 to sub-agent A** (see
`_subagent_p13a_corroborate.md`), **17 to me**. Verdicts below are mine.

### O320 — Therapeutic Riding Association of Ottawa-Carleton (TROtt) — **CORROBORATED, with a catchment correction**
Second witness: champlainhealthline record 211562 (a genuinely separate ASP.NET platform from
the 211 backend pass 1's `09_axes_b` worked), LOADED-OK 200, last completely updated
**October 15, 2025**. Eligibility, verbatim: **"Individuals three years and older with physical
and/or developmental challenges."** Route: **"A physician's referral is required"** — an
operational gate a family must know about in advance. Fees "Set fees." Address *Trott, 6362
Bank St Suite 1, Greely ON K4P 1J4*; 613-821-1844; `operations@ottawatherapeuticriding.ca`.
**Correction, both sides quoted:** the register's row is filed as Ottawa; the source's own
`Area Served` field reads **"Eastern Ontario ; Québec"** — wider than we have it. Instruction:
CanTRA-qualified instructors, max four riders per group.

### O324 — Roger Neilson Children's Hospice — **CORROBORATED**
Second witness: healthline record 208422, LOADED-OK 200, updated **April 17, 2026**.
Eligibility: **"Children 19 years and under with a progressive life-limiting illness."**
`Area Served`: **"Eastern Ontario."** Route, and this is the fact a family needs: **"Referral to
the CHEO Palliative Care team by a physician or a nurse practitioner"** — it is not a
self-referral door. Fees **"Set fees covered by the Ontario Health Card."** Services named
beyond residential: transition from hospital to home, pain and symptom management, bereavement,
**perinatal hospice**, and a **visiting hospice programme**. 24-hour line 613-523-6300.

### O325 — Hospice Care Ottawa — **CORROBORATED, and the age question is settled in our favour**
Second witness: healthline records 209123 (May Court) and 209122 (Ruddy-Shenkman), LOADED-OK 200,
updated **April 21, 2026**. Eligibility: **"For persons 18 years of age and older diagnosed with
a life-limiting illness and their families"** — **no 65+ floor**, so it stays inside the project's
0–65 population bound. Fees **"None * donations welcome."** Two distinct doors, and the record
distinguishes them: community programmes (Home Support with volunteer visiting and **respite for
families up to 4 hours/week**; Day Hospice Tue/Thu 10–2) are reached on **613-680-0306**, while
**"admission to Residential Hospice is made through health care providers"** on 613-260-2906.
The register's single-line treatment does not carry the two-door split.

### O370 — Canadian Guide Dogs for the Blind, Autism Service Dog Program — **CORROBORATED from the org's own front page, and the index does NOT corroborate it**
Own-site second witness: `https://www.guidedogs.ca` LOADED-OK 200 (41,764b), body quoted:
**"professionally trained guide dogs (Nationally) and autism service dogs (Ottawa area)."** The
site also carries a live **"AUTISM SERVICE DOG EXPRESSION OF INTEREST"** nav entry. That is an
independent confirmation of both the programme and its **Ottawa-area restriction**.
⚠ **But the sister index is silent on it**, and that is the reportable half: healthline record
35425 for CGDB — updated **June 29, 2026**, i.e. fresher than most of my pile — describes only
*"guide dogs and assistance dogs for people with a visual impairment and for people with a
mobility-related disability"*, gives eligibility as *"registered legally blind and 16 years and
older"*, and **never mentions autism**. A verifier reading the index alone would conclude the
programme does not exist. Live instance of the index under-including.

### O022 · O023 · O030 · O031 · O038 · O040 — the OC Transpo / Passport-routing singletons — **NOT ATTEMPTED BY ME; explicitly handed on**
Six of my seventeen are municipal-transit and Passport-routing rows whose only plausible second
witness is `octranspo.com` and `ottawa.ca` — neither of which is an index or a snowball surface,
and both of which `01_municipal` and `07_browser` already worked directly. Spending this
modality's remaining budget re-loading them would have displaced the taxonomy sweep that is the
reason this agent exists. **Recorded as NOT CORROBORATED BY ME, not as uncorroborable** — the
distinction matters and the register should carry it that way. (Standing tooling note for whoever
does: **`octranspo.com` 403s a real browser and serves curl** — the opposite of the usual
direction.)

### O131 · O132 — the two `ottawa.ca` EHSS/OW doors — **NOT ATTEMPTED BY ME**, same reasoning.
⚠ For O132 (Home Support Services homemaking subsidy) there IS an index-side second witness
available cheaply: healthline node **10883 Community Support Services** carries 58 in-region
records, several of them the delivery agents this subsidy buys from. Named for the verifier.

### O374 · O377 · O381 · O383 — the four institution-surface singletons — **NOT ATTEMPTED BY ME**
Horizons LIFE at Algonquin, ICEC, uOttawa CPSR, CHEO Foundational Family Services. All four came
from `_subagent_axis6_institutions`, whose parent file's Axis 6 section is still the stub
recorded as O395. They need an institution-surface second witness (a college calendar, a uOttawa
clinic page, CHEO's own OAP delivery page), which is a different modality from mine.
**Recorded as an open gap, named, so it is not mistaken for converged.**

### O321 — SWAM Ottawa — **COULD NOT CORROBORATE via either index**
Scanned all 381 distinct champlainhealthline records across the 20 disability nodes: **no SWAM
record exists**, under that name or an expansion of it. Grain: this is an absence **in
champlainhealthline's disability taxonomy**, not an absence of the organisation — a small
volunteer body may simply never have registered. Method: full node enumeration, name-matched by
script, not by keyword search. **Handed on as needing an own-site or first-party leg.**

### O102 — Miracle League of Ottawa — **COULD NOT CORROBORATE via either index** (assigned to
sub-agent A; I note here only that the same full-node scan returns no healthline record for it,
under the same grain and method as SWAM above).

---

# PART 3 — LEAD-pile disposition

Delegated in full to **sub-agent B (Opus, named explicitly)**: 20 bodies, own-site leg on each —
Tamir, Causeway, OILRC, Neil Squire, CCRW, MS Society Ottawa, ROSSS (+ its Transportation
programme and the 65+ age conflict), The Good Companions (+ Transportation), The Glebe Centre,
Pathways to Independence, Autism Ontario Ottawa CLC, DEEN, CNIB Ottawa Hub, ACCESSCSS, DANEO,
Parkinson Canada Eastern Ontario, VHA Health & Home Support, Le P'tit Bonheur,
Orleans-Cumberland CRC. **Overbrook-Forbes CRC was explicitly excluded from the brief as already
resolved dead** and was not re-opened. Its verdicts are in
`findings/_subagent_p13b_leadpile.md` and are the authoritative record.

Two of its bodies I can pre-corroborate from my own node sweep, and both are index-side
confirmations it should not have to spend a call on:

- **O209 CNIB Ottawa Hub → evidence now exists.** healthline record 209393, LOADED-OK 200,
  updated **March 31, 2026**: *"CNIB Ottawa Community Hub - Eastern Ontario Regional Office"*,
  **Lansdowne Park, 425 Marché Way Unit 104, Ottawa K1S 5J3**, 613-563-4021 / 1-800-563-2642.
  Eligibility: **"Residents of Eastern Ontario of all ages living with vision loss and
  Deaf-blind adults."** It also names two things the register does not carry: the **Lake Joseph
  Centre summer programme** and **Phone it Forward** (donated smartphones for people with sight
  loss; 1-833-554-5020). Fees: assessment fees where the Regional Assessment Centre acts for
  **ADP**.
- **O257 DANEO → the organisation is real and its name is confirmed.** healthline record 210333,
  updated **October 14, 2025**: *"Disability Advocacy Network of Eastern Ontario"*, membership is
  *"advocacy groups"* while events/services are for *"individuals with a disability and their
  families"*, `Area Served` **"Eastern Ontario"**, `daneo.raipheo.ca@gmail.com`, site
  `daneo-raipheo.ca`. ⚠ **That domain does not resolve for me** — `curl` returns exit 000 on both
  the apex and `www`, over TLS and plain. A registry record plus a dead domain is the
  is-it-still-running question, not the does-it-exist question. **PHONE/registry check.**

---

# PART 4 — the taxonomy sweep extended past the disability tree

The disability category is not the only place a disability record is filed on this platform. I
pulled the leaf lists of four adjacent categories — **Respite Care (402553)**, **Rehabilitative
Care (11474)**, **Indigenous Communities (10960)** and **Legal Services (10029)** — and then
pulled eleven of their nodes that the disability tree does not reach. Grand total across
everything I enumerated: **470 distinct records.** Three genuinely new candidates and three
structural findings came out of it.

### Brain Injury Association of the Ottawa Valley (BIAOV)
- **What it is:** the local ABI association — peer support groups for survivors *and* family
  members, education, advocacy, an **Artistic Expressions Workshop**, and a **Peer Mentoring
  Program** matching partners and mentors on a weekly telephone call.
- **Who runs it:** independent charity, dual-membered with the Ontario Brain Injury Association.
- **Which municipality:** City of Ottawa (110 Didsbury Rd Suite M120, K2T 0C2 — Kanata).
- **Catchment:** `Area Served`, verbatim: **"Eastern Ontario."**
- **Disability hook (quoted):** **"Persons 16 years of age and over with acquired brain injuries,
  their families and/or caregivers and professionals."**
- **Ages:** 16+.
- **Cost:** **"Dual Membership with the Ontario Brain Injury Association and the Brain Injury
  Association of the Ottawa Valley: Individual $30; Family $50; Subsidized $5 (2023)"** — ⚠ the
  source dates its own fee to **2023**; do not carry it without re-confirming.
- **URLs:** `…displayService.aspx?id=210817` (LOADED-OK 200) · `www.biaov.org` (published,
  not loaded by me).
- **Contact:** 613-298-6669.
- **Currency evidence:** record last completely updated **June 4, 2026**.
- **Confidence:** high on existence and hook; medium on fees (self-dated 2023).
- **⚠ Already carried? THE SIBLING PATTERN IS ALREADY IN `data/`.**
  `grep -i "brain injury association" data/local_resources.csv data/programs.csv` → **`loc_hbia`,
  "Hamilton Brain Injury Association"**, whose own description already models the thing that
  matters here — *"Telephone peer support is explicitly open to unpaid [caregivers]"*. We have
  the Hamilton instance and not the Ottawa one. **This is the strongest single-row argument in
  my whole pile: an established, already-modelled row type with a live local sibling we do not
  hold.**
- **Modality + provenance:** node 11475 (Acquired Brain Injury Rehabilitation), a node outside
  the disability category entirely — which is why the disability-tree sweep alone would have
  missed it.

### The Robin Easey Centre — The Ottawa Hospital Rehabilitation Centre
- **What it is:** community-based ABI rehabilitation with **three distinct programme lengths** —
  a **residential programme (six months)**, a **day programme (three months)** and an **outreach
  programme (three months)** — teaching life skills in group and one-on-one sessions. The record
  enumerates the curriculum: anger management, emotional adjustment, family education,
  **financial management**, household management, impulse control, memory strategies,
  organisation and planning, problem solving, self-awareness.
- **Who runs it:** The Ottawa Hospital (hospital-delivered, publicly funded).
- **Which municipality:** City of Ottawa, 125 Scrivens St K2B 6H3.
- **Catchment:** `Area Served`, verbatim: **"Ottawa and area."**
- **Disability hook (quoted):** **"People 16 years and older who are survivors of acquired and
  traumatic brain injury * must arrange for own attendant care if necessary."** ⚠ That second
  clause is the operational trap a family must know before applying — the programme does **not**
  supply attendant care.
- **Ages:** 16+.
- **Cost:** "Set fees."
- **How to apply:** **"Both referrals and self-referrals accepted"** — a rare open door in this
  landscape and worth stating plainly.
- **URLs:** `…displayService.aspx?id=209115` (LOADED-OK 200).
- **Contact:** 613-761-5186, fax 613-726-1764.
- **Currency evidence:** record last completely updated **January 28, 2026**.
- **Confidence:** high.
- **Already carried?** `grep -i "Robin Easey"` and `grep -i "ottawa hospital"` → **0 hits in
  `data/`**; 0 name hits in the Ottawa register. The register contains no Ottawa Hospital
  Rehabilitation Centre record of any kind, and the same node also carries the Centre's main
  record (id 212343) and a **Respiratory Rehabilitation** service (212346).

### CHEO — Development and Rehabilitation, Ottawa Centre  *(this is a SECOND WITNESS, not a new body — see O172)*
Record 211244, LOADED-OK 200, updated **March 4, 2026**. Independently confirms the register's
single-witness **O172 CHEO Access Team**: **"Access Team 613-737-2757"**, referral by
**"Access Team's referral form found on the website … by fax or mail"**, eligibility
**"Children and youth 17 years and under who have: missed important developmental milestones …
complex physical and cognitive health issues … and families who may need a break from caring for
their child or youth with complex needs."** `Area Served`: **"Eastern Ontario ; Northern
Ontario"** — wider than the register's Ottawa framing. It also enumerates what the Access Team
routes to (social work, **autism diagnosis**, care and respite, PT, OT, recreation therapy,
behaviour services, First Words). O172 is assigned to sub-agent A; this is logged here so the
evidence is not lost between us.

## Three structural findings about the index itself

1. **The `Indigenous Friendship Centres` node (402616) is COMPLETELY EMPTY — zero in-region AND
   zero out-of-region records.** Odawa Native Friendship Centre plainly exists in Ottawa and is
   already in the register as O260; Wabano likewise. **This is a taxonomy NULL that is a filing
   artifact, not an absence** — the Indigenous bodies are filed under node 10071 (*Health Centres
   and Programs for Indigenous Peoples*, 20 in-region) instead. Recorded because a later agent
   pulling 402616 and finding nothing could reasonably, and wrongly, write an absence.
2. **The `Consent, Capacity, and Substitute Decision Making` node (10639) has ZERO in-region
   records** — its only two entries are the province-wide **Consent and Capacity Board**
   (Toronto) and the **Psychiatric Patient Advocate Office** (North York), both under the
   outside-the-region repeater. **Grain, stated precisely: this is an absence in
   champlainhealthline's SDM node, not a verified absence of guardianship/SDM help in Ottawa** —
   the legal clinics the register already holds (O108, O109, O110, O174) may well do this work
   without being filed here. But guardianship and substitute decision-making is a first-order
   need at the 18-transition, and **a whole-node null on it in the region's main health index is
   worth the verifier's attention.** The `Patient Rights` node (402568) is the same shape: zero
   in-region, four Toronto provincial bodies.
3. **The `Adult Day Programs` node (10347) has 44 in-region records and is dominated by
   SENIORS' programmes.** I read the Ottawa ones that were new to the register and **all four
   excluded on the age gate, quoted**: *West Nepean Ecumenical Residential Projects / Harmer
   House* — **"Individuals 60 years and older"**; its *Outreach Adult Day Program* —
   **"Seniors requiring minimal assistance … mild dementia"**; *Carefor Adult Day Program* —
   **"People living with dementia"**, $25/day plus $16 transport, applied for through Ontario
   Health atHome 1-833-515-1234; *Carefor "Let's Get Together" Club* — **"Isolated adults over
   60 living with a mental health diagnosis"**, $12.50 with fee assistance. ⚠ **That last set
   also sharpens the Carefor LEAD in Part 1**: Carefor's day-programme hook is **dementia and
   60+**, not disability generally, so a Carefor row written from the corporate record's
   *"No restrictions"* would be wrong.
   Also excluded from these nodes: **NeuroGym Rehabilitation** and **NeuroLogic Physiotherapy
   and the Centre for Myofascial Release** — private-pay clinics.

---

# PART 5 — three more, including a catchment trap that points the WRONG way

### Journey House — **NEW**
- **What it is:** an integrated community-living house — residents *"live and learn together"*
  under a stated "Relational Model," with facilitator support, aimed at independent-living skills
  and relationship building.
- **Who runs it:** a **registered charity**, operating out of the same office as Destiny's Way
  (38 Auriga Dr Suite 200, `info@destinysway.ca`) — the two are related but their catchments are
  NOT the same (see below).
- **Which municipality:** City of Ottawa.
- **Catchment:** `Area Served`, verbatim: **"Ottawa (City of) and area."**
- **Disability hook (quoted):** **"Adults with developmental disabilities * Case by case basis."**
- **Cost:** **"$1200 per month including rent, food cost and facilitator fee"** — an all-in
  published figure, unusual and directly comparable against Passport/ODSP shelter maths.
- **How to apply:** **"Application available online at journeyhouse.ca/application"** — a direct
  door, not a DSO-allocated one, which for adult DD housing in Ontario is notable in itself.
- **URLs:** `…displayService.aspx?id=212785` (LOADED-OK 200); `journeyhouse.ca` published.
- **Contact:** 1-888-540-2555, `info@destinysway.ca`.
- **Currency evidence:** record last completely updated **May 21, 2026**.
- **Confidence:** medium-high. **Already carried?** 0 hits in `data/` and 0 in the register.

### Destiny's Way — Support Services (respite) — **⚠ AN OTTAWA-ADDRESSED PROVIDER THAT DOES NOT SERVE OTTAWA**
Record 211868, LOADED-OK 200, updated **April 2, 2026**. Respite care; eligibility
**"Individuals diagnosed with cognitive, intellectual, and/or developmental disabilities"**;
Ottawa address (38 Auriga Dr Suite 200, K2E 8A5); 613-226-6222.

**But its `Area Served` field reads, verbatim: "Frontenac, Hastings, Lanark, Leeds and Grenville,
Renfrew, and Stormont, Dundas and Glengarry."** Ottawa is not in it.

This is worth recording as its own finding because it is the **inverse** of the defect this
project normally guards against. The usual trap is a body whose catchment is wider than we carry
it. Here an Ottawa **postal address** — the very field I used to shortlist 177 records out of
470 — would have put a provider into an Ottawa row that **explicitly excludes Ottawa**, while its
sister organisation at the identical address and email **does** serve Ottawa. Address is not
catchment, and two records from one office can differ. Dispositioned **OUT-OF-SCOPE for Ottawa,
recorded so it is not re-found and re-litigated.**

### CECCE and CEPEO — the two francophone boards' special-education service doors — **DEPTH ADDITION**
The register carries the **SEAC rosters** (18 rows, its largest axis) — the advisory committees.
These are different records: the boards' **operational special-education services**, with
eligibility prose, a contact and a route.

- **CECCE — Service du soutien à l'apprentissage / Enfance en difficulté** (record 211461,
  updated **October 29, 2025**). Eligibility, verbatim: **"French-speaking children between 3-21
  years of age within the school board's jurisdiction who require special programs because they
  are autistic, have a physical, developmental or learning disability or a behavioural
  disorder."** Fees **"None."** Multidisciplinary team named: speech therapists, social workers,
  psychologists, educational advisers. **613-744-2555 / 1-888-230-5131**, Centre éducatif, 4000
  Labelle St. ⚠ **`Area Served` enumerates NINE counties** — Lanark, Prince Edward, Renfrew,
  Frontenac, Hastings, South Algonquin, Lennox and Addington, Leeds and Grenville, **and Ottawa
  (City of)** — so any row must not imply Ottawa-only.
- **CEPEO — Services éducatifs, volet des élèves ayant des besoins particuliers** (record 211463,
  updated **June 5, 2026**). Eligibility enumerates the **four statutory anomaly categories**
  verbatim — behavioural, communication (autism, hearing impairment, speech/language, learning
  disabilities), intellectual (**including gifted**), physical (physical or visual). Fees
  **"None."** Route, and this is the operational fact: **"The identification, placement and
  review committee determines the child's needs in order to make a proper placement"** — i.e.
  **IPRC**, the process a francophone Ottawa parent has to navigate and will not be told the name
  of. **613-742-8960 / 1-888-332-3736**, 2445 St Laurent Blvd. `Area Served`: "Eastern Ontario."

`grep -i "Enfance en difficult"` → 1 hit in `data/`; `grep -i "besoins particuliers"` → 3 hits —
so the project already models this *class*, and the Ottawa francophone boards' own doors are the
part missing. **Depth addition, medium-high confidence.**

---

# PART 6 — the out-of-Ottawa in-region run, and one LEAD cleared from it

The Champlain in-region repeater covers **five counties**, not one city. Of my 470 distinct
records, **114 sit in the in-region run with a NON-Ottawa address and no name match in the
register** — Cornwall, Renfrew, Pembroke, Lanark, Prescott-Russell, Akwesasne, Pikwakanagan.
**Almost all are correctly out of scope for an Ottawa onboarding** (they are the *other*
counties' local bodies, and this project scopes by municipality). I did not sweep them as
candidates. I did read the handful whose names or nodes suggested an Ottawa catchment, and two
of those turned out to matter.

### O130 · Kiwanis Club of Ottawa — AKtion Clubs — **LEAD CLEARED TO CANDIDATE**
The register's row reads, verbatim: *"Surfaced only as a bare name in the 211north.ca
cross-check — no further detail captured, not cross-checked against 211ontario.ca or data/ …
plausible fit, unconfirmed locally."* **It is now confirmed locally, with a full record.**

- **What it is:** a **service club run BY adults with developmental disabilities** — members do
  the community service (fundraisers, environmental projects, park beautification, food drives,
  nursing-home visits) and attend sporting events and museums. Leadership and initiative, not
  recipiency. That inversion is why it is worth a row.
- **Who runs it:** Kiwanis Club of Ottawa (charity/service club).
- **Catchment:** `Area Served`, verbatim: **"Ottawa (City of)."**
- **Disability hook (quoted):** **"Adults and seniors, 18 years and older, with developmental
  disabilities."**
- **Cost:** **"None."**
- **How to apply:** *"Call to apply * referral through shelters or agencies that serve those who
  are developmentally challenged are accepted"* — self-referral works.
- **URLs:** `…displayService.aspx?id=212429` (LOADED-OK 200); `www.ottawakiwanis.org` published.
- **Contact:** **613-233-1900**, `office@ottawakiwanis.org`.
- **Currency evidence:** record last completely updated **November 3, 2025**.
- **Confidence:** medium-high. ⚠ **Note against the brief's own out-of-scope rule** — service
  clubs are excluded at a measured 4-shippable-out-of-33 — **but that rule excludes clubs with no
  family-facing disability fund, and this is not that.** The eligibility prose gates on
  developmental disability and the service is delivered to disabled adults, free. It ships on
  its eligibility, not on its sponsor.
- **Already carried?** 0 hits in `data/`.

### A Reaching Hand — recorded, EXCLUDED, with the catchment kept
Hammond, ON (Clarence-Rockland). Bilingual in-home respite, personal care, meal prep, medication
reminders. `Area Served`: **"Ottawa East ; Prescott Russel"** — so it **does** reach Ottawa. But
`Fees` is *"Set fees according to service"* with no subsidy named: a **private-pay business**,
the class the brief excludes. Recorded here rather than dropped **because its catchment reaches
Ottawa East and a later agent will find it again** — 613-407-9400, `areachinghand.ca`, record
197239, updated 2026-04-20.

### Groupe Action — Outreach Attendant Care — a textbook eligibility trap, correctly excluded
Hawkesbury. **Free** attendant care. Eligibility: *"People 16 years and older with a permanent
physical disability * **must be able to direct their own personal support**."* That second clause
is the measured trap the brief names — a service whose title reads open and whose prose excludes
much of our population. And its `Area Served` is **"Prescott and Russell United Counties"**
only — **it does not serve Ottawa.** Both facts recorded so it is not re-found and re-litigated.

### The grain of what I did NOT sweep, stated plainly
The 114 non-Ottawa in-region records are **not a verified absence of anything** and I make no
claim about them. They are the other four counties' local bodies, out of scope for *this* area,
and they will be the bulk of the work if Champlain is ever onboarded beyond the city. The
enumeration exists in `/tmp/p13/` and is reproducible from the node ids in the hunt record.

---

# PART 7 — the last unaccounted record, and it is a good one

I checked my own work: of the **73** Ottawa records with no register name match, all but one are
accounted for above (individually or inside a named group — the CBI/SE Health/Comfort Keepers
private-pay block, the CRA/CMHC/VAC federal block, the Residential Services Homes block, the two
francophone school boards, Carefor, Portia). **One was genuinely unaccounted, and it should not
have been.**

### The Dementia Society of Ottawa and Renfrew County — Support Groups — **NEW**
- **What it is:** a published, recurring schedule of **free** dementia support groups, virtual
  and in person, *"collaborative and led by a Dementia Care Coach and a peer support
  volunteer."*
- **Who runs it:** The Dementia Society of Ottawa and Renfrew County (charity).
- **Which municipality:** City of Ottawa (2327 St Laurent Blvd Unit 500, K1G 4J8), with named
  in-person sittings in **Kanata**, **Orléans** and at the Dementia Society Centre.
- **Catchment:** `Area Served`, verbatim: **"Renfrew County ; Ottawa (City of)."**
- **Disability hook (quoted):** **"Caregivers and persons supporting persons with dementia."**
  ⚠ Note what that does and does not gate: **it gates on the caring relationship, not on the age
  or diagnosis of the person cared for** — so it is in scope without needing a young-onset
  argument, and it is in scope for the *caregiver*, who is this project's user.
- **Ages:** none published.
- **Cost:** **"None."**
- **How to apply:** **"Register online."**
- **The schedule, because the specificity is the value** — Caregiver Support Groups Tuesdays
  1–3pm, Wednesdays (2nd and 4th of the month) 6:30–8:30pm, Thursdays 1–2pm · a **Long Term Care
  and Retirement Home Support Group** 2nd Wednesday 2–3:30pm · a **Young Caregiver Support
  Group** 3rd Thursday 6:30–8:30pm · a **Francophone Support Group in Orléans** 1st Wednesday
  1–3pm · in-person monthly groups in Ottawa 10am–12 (Kanata 2nd Friday, Dementia Society Centre
  3rd Wednesday).
- **URLs:** `…displayService.aspx?id=192536` (LOADED-OK 200) · `dementiahelp.ca` published.
- **Contact:** **613-523-4004 / 1-888-411-2067**, `info@dsorc.org`.
- **Currency evidence:** record last completely updated **May 25, 2026**.
- **Confidence:** high.
- **⚠ Already carried? NO — AND NEITHER IS THE WHOLE CLASS.**
  `grep -i "dementia society\|alzheimer society" data/local_resources.csv data/programs.csv`
  returns **three hits and not one of them is an Alzheimer/Dementia Society row** — they are
  `loc_yssn_streamlined_access`, `prog_project_lifesaver_simcoe` and `prog_peel_police_vpr`, all
  of which merely mention dementia in passing. **The project carries no Alzheimer Society or
  Dementia Society anywhere in Ontario.** That is a coverage observation well beyond this area
  and worth handing to the census skill rather than burying in an Ottawa row.
- **Modality + provenance:** node 10164 (Caregiver Support Services) — a node pass 1 *did* pull,
  which means this was missed on a read rather than on a fetch. Recorded plainly.


---

# PART 8 — the Employment Assistance node, which settles two LEADs and corroborates two register rows

Node 10707 (*Employment Assistance for People with Disabilities*) turned out to be the highest-
value single node in the whole sweep for **resolving things the register already had open**,
rather than for new bodies. Its 25 in-region records include Causeway, Neil Squire, Karis, MCCSS
Eastern, OCAPDD, SCIO Champlain, LDAO-C, March of Dimes and OCDSB Continuing Education — most of
the register's open employment threads in one unpaginated page.

⚠ **PPRC (O167) is NOT in this node.** The register's open contradiction is whether PPRC holds an
Employment Ontario contract. **Its absence from the region's disability-employment node is
evidence, but weak evidence and I am not stating it as more** — the node is not the EO contract
register, and Acclaim (which IS an Ontario Employment Assistance Services provider, and is
already in the register and in `data/`) appears while several EO providers do not. Grain: absent
from one index node, on one platform. It does not settle the ruling; it leans against it.

### O087 · Causeway Work Centre — **the exact question pass 1 could not read is answered here, verbatim**
Pass 1 recorded: *"Repeated WebFetch attempts against causewayworkcentre.org's About, Employment
Programs, and Find Work pages all returned only navigation chrome … the brief's 'barrier
impacting employment' phrasing could describe disability specifically or a broader
low-income/precarity population — this is exactly the title-trap the brief warns about, and I
could not read the actual eligibility prose to resolve it."*

healthline record **211112**, LOADED-OK 200, last completely updated **June 3, 2026**, gives the
prose. **Eligibility, verbatim:** *"Individuals 16 years and older living with mental illness,
mental health challenges or other disabilities and those who are economically disadvantaged -
unemployed or underemployed persons legally entitled to work in Canada * Youth Program also has
age consideration 16-30 years old."*

**The answer is BOTH, and the "and" is load-bearing.** It is not a disability service that
happens to reach poor people, and it is not a poverty service with a disability veneer — the
eligibility names *mental illness, mental health challenges or other disabilities* as a
first-class population alongside economic disadvantage. **That is a genuine disability hook and
the lead clears on it.** `Area Served`: **"Ottawa (City of)."** Fees: **"None."** Route:
*"Call to apply * self-referrals accepted."* 22 O'Meara St K1Y 4N6, 613-725-3494,
`intake@causewayworkcentre.org`. Named programmes: Resource Centre Drop In, **Needle Hunters**
and **Causeway Community Services** (social enterprises offering *paid* industry training and
supported work in cleaning, grounds keeping and pest control), and **RISE Ottawa**.
*(O087 is also assigned to sub-agent B for an own-site leg — `_subagent_p13b_leadpile.md` is
authoritative for its verdict. This is index-side evidence handed to it, not a competing one.)*

### O091 · Neil Squire Society, Ottawa — **evidence now exists, including a corrected address**
healthline record **212621**, LOADED-OK 200, updated **March 4, 2026**:
**"Neil Squire - Central Regional Office - Creative Employment Options"**, at the **Rideau
Community Hub (formerly Rideau High School), 815 St Laurent Blvd, Room 218, Ottawa K1K 3A7** —
an address the register does not carry at all (its `urls` and contact fields read "not stated").
**Eligibility, verbatim:** *"Individuals 15 years and older with disabilities."* Fees:
**"None."** `Area Served`: **"Ottawa (City of)."** Route: *"Appointment required."*
613-723-3575 / 1-866-939-6345, `on.info@neilsquire.ca`. Services enumerated include
**ergonomic and assistive technology assessment and recommendations** — the assistive-tech leg
is what distinguishes Neil Squire from every other employment provider in the node and is the
reason it is worth a distinct row.

### O078 · Karis Disability Services East District — **CORROBORATED, and it adds a band the register does not have**
The register's O078 is the flagship `already_carried = "yes, but the catchment stops short —
EDIT loc_karis"` row. healthline record **211292**, updated **April 28, 2026**, independently
confirms **the identical address and phone the register carries** — 1950 Merivale Rd Unit 3,
Ottawa K2G 5T5, 613-225-5900, `edo@karis.org` — which is exactly the corroboration an EDIT to a
shipped row needs before anyone touches `data/`.

It also adds two things the register does not carry: **`Area Served` is "Eastern Ontario"**, and
the eligibility reads **"Adults with developmental disabilities 18 years and older * Children's
Respite is limited to persons 8-18 years old"** — so Karis East runs a **children's respite
stream at 8–18**, a second population entirely, alongside Community Participation, Employment
Supports and Community Residences. Route: **"Through Developmental Services Ontario."**

### O184 · MCCSS Eastern Regional Office postal code — **one side re-confirmed, still not settled**
The register holds both sides quoted: **K1S 2T7** on the healthline/211 records, **K1S 3H8** on
ontario.ca's regional-offices page, contact recorded as "347/351 Preston St." My independent
load of healthline record **212545 — updated July 2, 2026, i.e. fresher than the sweep** —
re-confirms the healthline side and pins the street number: **"347 Preston St, 3rd Flr, Ottawa,
ON K1S 2T7"**, 613-234-1188 / 1-800-267-5111, fax 613-787-5284.

**This does NOT resolve the conflict and I am not claiming it does** — a correction is a claim
about a difference and I have only re-read one of the two sides. What it does is confirm the
healthline side is current rather than stale, which was the live possibility. Also captured for
the verifier: an **IVR line, 1-800-808-2268**, for automated payment details, payment history and
file status — an operational route for ODSP/OW callers that appears on no other record I read.

### One more, already known but under-detailed: OCDSB Adaptive Learning Program
The register carries the name (surfaced as a bare string in pass 1's 211north browse). Record
**212220**, updated **May 4, 2026**, gives it operationally: **free**, at 440 Albert St Room 209,
613-239-2325 ext 2022; training streams named for **food service, office and library, greenhouse
and plant maintenance, retail and customer service**. ⚠ And its eligibility is the measured trap
in full: *"Adults 21+ years and older with developmental disabilities who are: able to
demonstrate a high level of independence … able to attend classes four days a week … able to
work in a variety of environments … **able to function well in an unsupervised environment
during lunch and breaks**."* That last clause excludes a large share of the population the title
implies it serves. **Depth addition, and the eligibility must be quoted in full on any row.**


---

# PART 9 — the 211north × 211ontario diff pass 1 called its highest-value follow-up, DONE

Pass 1's `02_211index` ended its 211north section with: *"I did not systematically diff
211north.ca's Ottawa results against 211ontario.ca's to find records present in ONE but not the
OTHER … **this is the single most valuable follow-up a next pass could do**."* It could not,
partly for budget and partly because the browser widget defeated it — its own log records that
*"the location-autocomplete field silently substituted an unrelated suggestion … when typed via
the `computer` tool's `type` action."* **It is done, and it did not need a browser.**

## The tooling correction that made it possible
Pass 1 recorded `211north.ca` as *"403, Cloudflare block. Worked around entirely via the browser
MCP tools."* **The browser was never necessary.** Varying the client, per the brief's rule:

| client | result |
|---|---|
| default `curl --compressed` | **403**, 1,851b |
| **`curl` + browser UA + `Accept` / `Accept-Language` / `Sec-Fetch-Mode: navigate` / `Upgrade-Insecure-Requests`** | **200, 10,993b — full body** |
| `https://r.jina.ai/https://211north.ca/` | **HTTP 200 carrying `Warning: Target URL returned error 403: Forbidden`** — a proxy 200 wrapping an upstream failure, and a seventh measured variant of the misleading-200 for the register's list |

**211north filters on client fingerprint, not on being a browser.** Headers alone clear it.

## And the search is a plain GET — the widget can be bypassed entirely
Reading the form markup off the homepage gives the parameter names, so the autocomplete that
defeated pass 1 never has to be touched: `sa` (in / area) · `searchLocation` · `latitude` ·
`longitude` · `topicPath` · `sd` (distance km) · `ss` · `exct` · `l` · **`pg` (the page number —
`p=`, `page=`, `start=` and `from=` are all silently IGNORED and return page 1, which is exactly
the shape of a silent-failure bug; only `pg` works).**

Working call, for reuse by any later agent:
`https://211north.ca/results/?sa=in&searchLocation=Ottawa%2C+ON&latitude=45.4215&longitude=-75.6972&topicPath=34&sd=25&ss=string&exct=0&l=en&pg=N`

**Enumeration terminated naturally and hit no cap:** pg=1 → 25, pg=2 → 25, pg=3 → **8**, pg=4
onward → 0. **58 distinct records**, and 58 is neither round nor repeating. Record ids are the
same 8-digit space as 211ontario.ca (`data-id="68973484"`), re-confirming the shared backend from
a third angle.

## The diff
Of the 58, **23 appear neither in the frozen register nor anywhere in my champlainhealthline
sweep** — records this area's whole pass 1 never saw. Two of the 23 are false positives (Happy
Trails and The Portia Learning Centre, both already above under different name forms). The best
of the remaining 21:

### ⚠ City of Ottawa — Inclusive Recreation, Support Services: the SHARED CARE PROGRAM — **the biggest single miss in the Ottawa pool**
`grep -i "Inclusive Recreation"` returns **5 hits in the register and 6 in `data/`** — and
`grep -i "Shared Care"` returns **0 and 0**. We have Ottawa's inclusive-recreation layer and we
do not have the programme inside it that a working parent actually needs.

- **What it is:** **free** one-to-one integration support so a disabled child can attend a City
  summer camp or PA-day camp — *"an integration support (Shared Care) worker guides the children
  through their days at program, lending a hand or guidance as needed."*
- **Eligibility, verbatim:** **"Children aged 5-12 years old."**
- **Cost:** **"None."**
- **⚠ The rationing rule, verbatim, and it is the fact that decides a family's summer:**
  **"during the summer months, each person is eligible for up to two weeks of support."**
- **⚠ The two-step route, verbatim** — this is where families fail: *"Registration for Shared
  Care is a **separate process** that should be completed **after** registering for summer or PA
  Day camps … To determine if a camp has a Shared Care program at their location, consult the
  list of camps. **Camps with a Shared Care program are in bold.**"* Then the Inclusive Recreation
  department arranges an intake assessment.
- **Documents required, named:** Program Enrolment Form · Medical Administration Request ·
  Accessible Formats and Communication Supports Request Form.
- **Contacts — FOUR district coordinators, which no other source in this pool carries:**
  East **613-580-2424 ext 29300** · Central **ext 29292** · South **ext 29291** · West
  **ext 41226**; fax 613-580-2845; after hours **3-1-1**.
- **Catchment:** Service Area "Ottawa". **Languages:** English, French.
- **Currency evidence:** 211north record **"Last Verified On December 17, 2025."**
- **Confidence:** high on content; the row must be built against `ottawa.ca` first-party at
  verification, since a registry is WEAK for currency.

### Upstream Ottawa Community Mental Health Support — **NEW**
Long-term case management for *"severe and persistent mental illness."* Eligibility: **"Youth
aged 16-25 and Adults 25 years and older with a severe and persistent mental illness in Intensive
Case Management program * SAPACCY youth ages 12-29."** **Fees: None.** ⚠ **The route is the
find:** *"individuals should apply through the **Mental Health Community Support Services (MHCSS)
Central Intake portal housed at the Canadian Mental Health Association - Ottawa Branch at
613-737-7791**"* — a named central-intake door for the whole Ottawa MHCSS sector, which is
routing knowledge well beyond this one agency. Service Areas: **Orleans, Ottawa, Stittsville.**
100 Craig Henry Dr Suite 204; 613-248-3330. Languages English, Farsi, French, Polish. Also filed
under Supportive and Transitional Housing. Last Verified **August 11, 2025**.

### Ottawa Share Community Program — **NEW**
Community-based day programme: activities of daily living, cooking, housekeeping, weekly fitness
classes *"in collaboration with The Fitness Lab gym in Manotick"*, physical therapy, and
**vocational placements**. Eligibility: **"Dependent, semi-independent or independent individuals
of 18 years and older living with developmental disabilities."** 5492 S River Dr, K4M 0G2;
613-323-7909; Mon–Fri 9–4. **Languages include American Sign Language.** Last Verified
**August 6, 2026** — the freshest record in this whole pass.

### Coeur Ouvert Pour L'Intégration Sociale d'Ottawa — **NEW, and a location/catchment inversion**
Francophone: residential services, personal support, **respite**, person-centred planning,
accompaniment. Eligibility: **"Adults with an intellectual or autistic disability."** Bilingual.
343-262-2502. Last Verified **December 19, 2025**. ⚠ **`Location` is Gatineau and
`Service Area(s)` is Ottawa** — a Quebec-based body serving Ottawa, which is exactly the
"regional body based elsewhere whose catchment includes this area is IN scope" case, and which an
address-based filter (including my own healthline shortlist) would drop.

### The rest, briefly — all 0 hits in the register and 0 in `data/`
- **theSpace** — *"Social hub and creative studio for individuals who are neurodivergent"*;
  workshops, podcasts, publications, social events. 391 McArthur Ave; 613-263-5992. Verified
  **July 23, 2025**.
- **Proset Autism — Inclusive Tennis Program** — 10-week seasons, outdoor in summer / gyms
  otherwise. Eligibility names **ASD, PDD-NOS, Asperger, Down syndrome, developmental delay,
  behavioural problems**, all ages. Bilingual. 613-413-4315. Verified **June 23, 2026**.
- **Family Harmonies Familiales** — bilingual **respite**, caregiver support at home or in the
  community, accompaniment to appointments, employment supports, advocacy, semi-private skills
  sessions. ⚠ Eligibility field reads **"No restrictions"** while the description says *"including
  those living with a disability or mental health challenge"* — the hook is in the description,
  not the gate. Britannia United Church, 985 Pinecrest Rd; 613-302-5943. Verified July 28, 2025.
- **Ottawa Valley Ambassadors Hockey Club — Inclusive Hockey** — *"every team member plays in
  every practice and every game"*; eligibility *"Individuals living with developmental
  disabilities * **individuals do not need to know how to skate to join**."* 613-835-9197.
- Also surfaced and not yet read at record level, listed so the enumeration is consumed rather
  than decorative: **Hazelwood House** (613-799-1148) · **Résidence La Rose De Saron**
  (343-777-0018) · **Kathleen Rooney Therapeutic Education** (613-789-1212) · **Jemasen
  Homecare** (613-261-4190) · **Rideau Canoe Club** (613-225-5546) · **Wheelchair Rugby Canada**
  (613-523-0004) · **Little League Baseball Canada** (613-731-3301, presumptively the Challenger
  Division) · **YMCA of the National Capital Region** (two records, 613-237-1320 / 613-832-1234)
  · **two further City of Ottawa "City Operations" records** (613-746-3543, 613-580-2953) ·
  **Easter Seals Canada** (national; the register holds Easter Seals *Ontario* as O245).

## What this says about convergence
The register's own headline is that **71% of Ottawa candidates were found by exactly one
modality**. This diff is the direct measurement of what that costs: **one topic node, on one
skin of the shared 211 backend, at 25km, produced 21 real Ottawa bodies that ten pass-1 finders
and my own 470-record healthline sweep all missed** — including a free City programme sitting
next to five register rows about the same department. **Ottawa's tail is not converged, and the
remaining topicPath nodes on 211north have not been swept at all.** That is the next pass's
highest-value thread, and the recipe above makes it cheap.


---

# PART 10 — all TEN of 211north's disability nodes swept

Having found the recipe, I took the rest of the tree rather than stopping at the one node. The
node ids are not published anywhere; I recovered them by scanning `topicPath` and reading each
response's `<title>`. **The Disabilities branch is topicPath 33–42:**

| tp | node | pages | records |
|---:|---|---:|---:|
| 33 | Disabilities Employment Programs | 1 | 21 |
| 34 | Developmental Disabilities | 3 | 58 |
| 35 | Assistive Devices | 2 | 48 |
| 36 | Home Repairs | 1 | 6 |
| 37 | Disability Associations | 3 | 59 |
| 38 | Ontario Disability Support Program | 1 | 10 |
| **39** | **Learning Disabilities** | 1 | **0** |
| 40 | Physical Disabilities | 7 | 154 |
| 41 | Parking Permits for People with Disabilities | 1 | 6 |
| 42 | Transportation for People with Disabilities | 1 | 17 |

**266 distinct records; every node terminated naturally (a short final page then zero), so no cap
was hit anywhere.** Of the 266, **102 match nothing in the frozen register and nothing in my
healthline sweep.**

⚠ **Node 39, Learning Disabilities, returns ZERO Ottawa records** — and per the brief's rule I
checked the sister index's same node rather than writing an absence: **champlainhealthline node
10728 (Learning Disabilities) has 5 in-region records**, and the register already holds
**LDAO-C (O119)** at three modalities. **The null is a filing artifact on this skin, not an
absence.** Same shape as the empty Indigenous Friendship Centres node in Part 4.

## Honest scoping of the 102
The great majority are correctly **out of scope** and I did not write them up: **~40 national
condition associations** with no Ottawa delivery (Ataxia Canada, Lupus Ontario, Melanoma Canada,
PKD Foundation, Thalassemia Foundation, Dystonia, Loeys-Dietz, Barth Syndrome, Endometriosis
Network, Canadian Addison Society, Spondyloarthritis, Hemochromatosis, Alopecia Areata, Brain
Tumour Foundation, Concussion Legacy…), **~15 cancer bodies** (out on the same illness-not-
disability precedent `06_snowball` set for the CHEO camp cluster), and **~25 private clinics and
retailers** (Anatomy Physiotherapy ×4, Apollo, BioPed, Kent Chiro-Med, House of Kraft, Solea,
ReVive, Echo Audiology, Appletree, SenseToys, Fdmt, Social-Ability, Handyman Connection). The
condition-association block is worth one line to the critic: the register's condition-associations
axis holds 10 rows, and this node alone lists roughly forty — **the axis is a sampling, not an
enumeration**, and it should be described that way.

## The finds that matter

### ⚠ ABLE2 — Fetal Alcohol Resource Program — **the register has ABLE2's LEGAL arm and not ABLE2**
`grep -i ABLE2 ottawa_pool.csv` → **4 hits, all of them O110 "Reach Legal Services / ABLE2."**
ABLE2 is one of Ottawa's principal disability organisations and the pool reaches it only through
its legal service. Meanwhile **O240 (FASD/ONE) sits at LEAD** — and this is the actual local FASD
door:
- **What it is:** *"support, **in partnership with Children's Hospital of Eastern Ontario**, for
  children and youth who have or may have Fetal Alcohol Spectrum Disorder"* — education,
  training, **community navigation**, advocacy support.
- **Eligibility, verbatim:** *"Children/youth under 18 years of age (**or 21 years old if in
  school**) with **or suspected of having** Fetal Alcohol Spectrum Disorder."* The
  *or-suspected-of* clause matters enormously — it is a pre-diagnosis door, and pre-diagnosis
  doors are rare in this landscape.
- **Residency requirement, verbatim:** *"Ottawa, Prescott and Russell, or Stormont, Dundas, and
  Glengarry."* Service Areas confirm the same three.
- **Cost: "None."  Route: "Fill out the self-referral form"** — no professional referral needed.
- 312 Parkdale Ave K1Y 4X5 (record notes *"online service only"*); **613-761-9522**; bilingual;
  Mon–Fri 9–5. **Last Verified April 30, 2026.**
- **Confidence: high. This is my single strongest recommendation from Part 10** — and it also
  gives the verifier the evidence to lift O240 off LEAD.

### Ancoura — Residential Mental Health Program — **NEW**
Volunteer-supported affordable housing for adults with psychiatric illness, based at the First
Unitarian Congregation, 30 Cleary Ave. **Eligibility is long and exclusionary and must be quoted
in full, because the title does not warn a family:** *"Adults 25 years and older diagnosed with a
psychiatric illness | Residents are: able to live autonomously with support | able to live with
others | receptive to involvement with volunteers | willing to participate in social activities |
are connected to a health professional for on-going medical support | have a good understanding
of their mental illness | **are not abusing alcohol or drugs nor have a history of violence**."*
613-233-8130. Service Area Ottawa. **Last Verified July 6, 2026.** Confidence high.

### Belong Ottawa — Centre 454 — **NEW, and the eligibility is the reason**
A drop-in with meals, showers, laundry, phones, Wi-Fi, hygiene items and **respite cots**.
Eligibility, verbatim: *"Adults 18 years and older … Some of the people served include
individuals who are: homeless or at risk of homelessness | **psychiatrically disabled** | lonely
and isolated | unemployed | dealing with drug/alcohol addiction | recently discharged from
hospital or jail."* **"Psychiatrically disabled" named in the eligibility is the disability hook**
— this is not a generic low-income drop-in on its own words. Free. 454 King Edward Ave;
613-235-4351; **Last Verified August 11, 2026** — the freshest record in the entire pass.

### National Educational Association of Disabled Students (NEADS) — **NEW, and it is IN Ottawa**
National office **at Carleton University, 1125 Colonel By Dr, Room 514 Unicentre**. Information
and referral for post-secondary students with disabilities, skill-training resources, research on
access to post-secondary education and employment. **Fees: None.** 613-380-8065 /
1-877-670-1256. `Service Area(s)`: **Canada** — so **national grain, like The War Amps**, not an
Ottawa-local row. But the post-secondary transition is a live gap in this pool (the four
institution-surface singletons O374/O377/O381/O383 are all unconverged), and NEADS is the
national body sitting physically inside one of those institutions. **Last Verified December 23,
2025.**

### Two operational corrections to rows the register already holds
- **Para Transpo (O008, three modalities) — the ELIGIBILITY ASSESSMENT IS OUTSOURCED.**
  211north record 68969666, Last Verified **March 4, 2026**, states the application route
  verbatim: **"Apply via Lifemark to determine individuals functional ability,"** with a distinct
  phone — **613-218-8417 (Lifemark)** — separate from **613-560-5000** for booking, cancellation
  and registration. It also states the support-person rule: *"customers must provide a letter
  from their doctor to Para Transpo Administration, the letter must indicate whether they require
  a support person occasionally, or all the time."* A family told only "call Para Transpo" will
  not reach the assessor. **Both numbers belong on the row.**
- **Ottawa's MCCSS/ODSP presence is FOUR records, not one.** Node 38 (ODSP) plus nodes 33/35/40/42
  carry four distinct MCCSS Eastern records (ids 68972585, 68972587, 72359434, 72359463), all on
  1-800-267-5111. The register holds one (O162 ODSP Ottawa office) plus the O184 address conflict.
  The four should be reconciled rather than collapsed.

### Named, not written up, so the enumeration is consumed
**Hôpital Montfort** (two employment records, 613-746-4621 — francophone hospital, and the
register holds Montfort at only 2 mentions) · **CMHA Ottawa** employment stream (two records,
613-737-7791 — distinct from the Dual Diagnosis programme in Part 1) · **TRAC Group**
(1-866-526-0877) · **CommuniCare Therapy** (1-877-738-2871) · **EnviroCentre** (1-877-580-2582,
Home Repairs node) · **uberASSIST** (accessible ride option, Transportation node) ·
**Asperger Counselling & Therapy Services** · **Hopewell Eating Disorder Support Centre**
(613-241-3428) · **Douleur Chronique Outaouais** (francophone chronic pain, 819-663-4494) ·
**A Child's Voice Foundation** (1-888-837-3354) · **Military Police Fund for Blind Children** ·
**Ottawa Ostomy Support Group**, **Ottawa Anaphylaxis Support Group**, **National ME/FM Action
Network** (613-829-6667) · **five further "Ottawa. City Operations" records** under Assistive
Devices, Home Repairs, Parking Permits and ODSP · **SMILE Canada**, **St Joe's Women's Centre**,
**Rideau Family Health Team**, **ByWard Family Health Team**, **West End Family Care Clinic**.


---

# TALLY

## Two indexes swept to convergence, both at ZERO WebSearch cost

| index | nodes pulled | distinct records | Ottawa records unmatched in the frozen register |
|---|---:|---:|---:|
| `champlainhealthline.ca` (ASP.NET) — 20 disability leaf nodes + 11 from four adjacent categories | **31** | **470** | **73** |
| `211north.ca` (WordPress/Findhelp) — **all ten** disability nodes, topicPath 33–42 | **10** | **266** | **102** (of which ~80 correctly out of scope) |

Pass 1 pulled **3** of champlainhealthline's 21 leaf nodes and **1** of 211north's 10, and
exhausted its 200-call WebSearch budget doing so. Neither index needed a single search call.

## New candidates: 34 bodies from the healthline sweep + 12 more from the 211north diff

| grouping | bodies |
|---|---:|
| Day programmes / community participation / supported living | 9 — BEING Studio · Ottawa Foyers Partage · OFP ComputerWise · Ottawa-Carleton Lifeskills · Sonshine Families · Main Street Community Services · Fostering Forever Friendships · Patro d'Ottawa (DD stream) · Journey House |
| Sport, recreation and arts | 8 — Propeller Dance · SkiAbility Ottawa · Special Hockey Heroes · GleeCeptional · Happy Trails · The School of Dance "Connecting with Dance" · "Catch A Smile!" FISF · Social Network for Youth of Ottawa-Carleton |
| Equipment, money and statutory rights | 3 — STRIDE G.A.P. · The War Amps CHAMP/JUMPStart *(national grain)* · Residential Placement Advisory Committee |
| Health / rehab / mental health | 6 — Brain Injury Association of the Ottawa Valley · The Robin Easey Centre (TOH) · The Phoenix Network · Mental Illness Caregivers Association · Dementia Society of Ottawa and Renfrew County · CMHA Ottawa Dual Diagnosis *(depth)* |
| Indigenous | 1 body, 3 records — Métis Nation of Ontario Ottawa (CSS · caregiver support · Aboriginal Healing and Wellness) |
| Sensory / condition-specific | 2 — VOICE for Deaf and Hard of Hearing Children Ottawa Chapter · Canadian Council of the Blind Ottawa National Office |
| Routing / umbrella | 2 — Coalition of Community Health and Resource Centres of Ottawa · Carefor *(strong LEAD, hook unestablished)* |
| Education | 2 depth — CECCE Enfance en difficulté · CEPEO besoins particuliers |
| Cleared from the LEAD pile by me | 1 — **O130 Kiwanis Club of Ottawa AKtion Clubs** |
| **From the 211north diff (Parts 9–10)** | **12 — City of Ottawa SHARED CARE PROGRAM · ABLE2 Fetal Alcohol Resource Program · Upstream Ottawa · Ottawa Share Community Program · Coeur Ouvert Pour L'Intégration Sociale d'Ottawa · Ancoura · Belong Ottawa (Centre 454) · theSpace · Proset Autism · Family Harmonies Familiales · Ottawa Valley Ambassadors Hockey Club · NEADS** *(national grain)* |

**46 bodies total.** Confidence: high 22 · medium-high 11 · medium 10 · medium-low / LEAD 3.
Plus ~55 records checked and **excluded by name with a reason** so they are not re-litigated, and
two operational **corrections** to rows the register already holds (Para Transpo's Lifemark
assessment route; Ottawa's four MCCSS/ODSP records).

## The three I would put in front of the verifier first

1. **City of Ottawa Shared Care Program** — free 1:1 camp integration for children 5–12, rationed
   to **two weeks per summer**, behind a **separate second registration** most families will miss,
   with four district coordinator extensions. `grep "Inclusive Recreation"` = 5 register hits and
   6 rows in `data/`; `grep "Shared Care"` = **0 and 0**.
2. **ABLE2 Fetal Alcohol Resource Program** — free, self-referral, CHEO partnership, and open to
   children *"or suspected of having"* FASD. The register reaches ABLE2 only via its legal arm
   while O240 (FASD/ONE) sits at LEAD.
3. **Métis Nation of Ontario — Ottawa Community Support Services** — the third `already_carried`
   value in the flesh: we ship `prog_mno_community_support_services_simcoe`, whose
   `serves_municipalities` lists eighteen Simcoe municipalities and no Ottawa, and whose own notes
   already model help *"applying for … ODSP FORMS"*. Invisible to a do-we-carry-this-body check.

Runners-up worth naming: **Brain Injury Association of the Ottawa Valley** (we already ship
`loc_hbia`, its Hamilton sibling) and the **Residential Placement Advisory Committee** (statutory,
no website, reachable by no other modality).

## Corroboration on the 34 single-witness SHIP proposals

**17 taken by me, 17 by sub-agent A** (`_subagent_p13a_corroborate.md` is authoritative for its
half). **COMBINED RESULT: 21 of the 34 now have a second witness; 2 are named as not reachable
by index at a stated grain; 11 are named as NOT ATTEMPTED, not as uncorroborable.**

**Sub-agent A returned 17/17 CORROBORATED-WITH-CORRECTION — and ZERO clean.** Every one of its
seventeen carried a correction or a material addition. That is the most important number in this
pass: **the register's single-witness SHIP rows are not mostly wrong, they are systematically
INCOMPLETE**, which is a different remedy — they need a second read before authoring, not
re-adjudication. Three of its corrections change what a family would do: **O107 Horizons' camp is
current-clients-only** (the row as written sends families to a closed door); **O102 Miracle
League's `.ca` is a hijacked 200 pointing at a content farm**, dead since mid-2023, the org alive
on `.com`; and **O172's CHEO Access Team IS Ottawa's SmartStart Hub**, while the two SmartStart
rows already in `data/` cover Peel and Hamilton and not Ottawa.

⚠ **A's read supersedes one of mine.** In Part 8 I re-read healthline 212545 and pinned MCCSS
Eastern to **347 Preston St, K1S 2T7**. A worked both sides and found **K1S 2T7 belongs to 351
Preston**, with the Regional Office at **K1S 3H8** (ontario.ca plus healthline 212548). A
correction is a claim about a difference and cannot be evidenced from one side — I read one side,
A read two. **Take A's.** Of my 17: **4 CORROBORATED** — O320 TROtt *(with a catchment correction: the source says
"Eastern Ontario ; Québec")* · O324 Roger Neilson *(referral runs through the CHEO Palliative Care
team, not self-referral)* · O325 Hospice Care Ottawa *(18+, **no 65 floor** — it stays in
population, and it has two doors on two numbers)* · O370 CGDB *(from the org's own front page —
**"guide dogs (Nationally) and autism service dogs (Ottawa area)"** — while the index record,
fresher than most, never mentions autism at all)*. **2 COULD-NOT-CORROBORATE at a named grain**
(O321 SWAM, O102 Miracle League — absent from all 381 healthline disability-node records by
scripted name match). **11 NOT ATTEMPTED BY ME and named as such**, not passed off as
uncorroborable: the six OC Transpo / Passport-routing rows, the two `ottawa.ca` EHSS doors, and
the four institution-surface rows.

**Bonus corroborations outside my seventeen**, from the two index sweeps: **O172 CHEO Access
Team** · **O078 Karis East** *(identical address confirmed — what an EDIT to a shipped row needs
— plus a children's respite stream at 8–18 the register lacks)* · **O118 DSANCR** *(re-confirmed;
already resolved by another modality)* · **O184 MCCSS** *(healthline side re-read and pinned to
347 Preston St; **the conflict is NOT resolved** — one side re-read is not a correction)*.

## LEAD-pile disposition

20 bodies delegated to **sub-agent B** (`_subagent_p13b_leadpile.md` is authoritative).
**Overbrook-Forbes CRC was excluded as already-resolved-dead and not re-opened.** Cleared by me
from index evidence, independently: **O130 Kiwanis AKtion Clubs** (full record, Area Served
"Ottawa (City of)", free) · **O087 Causeway** — the eligibility prose pass 1 could not read behind
a JS shell, verbatim, and it is **both** a disability hook and an economic-disadvantage
population · **O091 Neil Squire** — an address the register did not have at all (Rideau Community
Hub, 815 St Laurent Blvd Rm 218), *"15 years and older with disabilities"*, fees None ·
**O209 CNIB Ottawa Hub** — full record plus two unheld programmes (Lake Joseph Centre, Phone it
Forward) · **O257 DANEO** — organisation real and named, **but its published domain does not
resolve**, so it is a phone/registry check, not a clearance.

## Ran out of search?

**NO. I made ZERO WebSearch calls.** Everything above came from direct URL probing, sitemap and
taxonomy enumeration. My sub-agents were each capped at 40 calls and report their own counts.

## What is still NOT converged, stated plainly

- **211ontario.ca's own 12 disability nodes were never enumerated by anyone** — pass 1 hit the
  CAPTCHA (O206) and worked around it only in a browser. My 211north recipe is the same backend
  on a skin that answers header-curl, so this is now cheap, and the two skins demonstrably do not
  carry identical Ottawa sets.
- **The 114 non-Ottawa in-region healthline records** (Cornwall, Renfrew, Pembroke, Lanark,
  Prescott-Russell) are untouched and out of scope for this area, not absent.
- **~80 of the 102 unmatched 211north records** were dispositioned by class rather than read
  individually — defensible for national condition associations and private clinics, thinner for
  the francophone and family-health-team entries.
- **The four institution-surface singletons** (O374, O377, O381, O383) still have no second
  witness from any modality.
