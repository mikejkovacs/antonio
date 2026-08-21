# Ottawa — pass 3, named-gap closure (NEW candidates only)

**Model: Opus (claude-opus-5).** 2026-08-21. Written early, re-saved as work proceeds.

Pass 1 (396 register rows) + pass 2 (~124) read first. Everything below was checked against
`ottawa_pool.csv`, every `findings/*.md`, `00_phase_a.md`, and `data/local_resources.csv` +
`data/programs.csv` before being written down.

**Headline, stated plainly because it is the convergence evidence this area needs:
the named gaps I closed myself produced FEW new candidates. Their value this pass is mostly
METHOD and one CORRECTION, not volume.** Details in `14_pass3_named_gaps_hunt.md`.

---

## A. NEW candidates from the 211 taxonomy enumeration (gaps 1 + 2)

### QuickStart — Early Intervention for Autism
- **What it is:** A charity that PAYS for private autism diagnostic assessments for babies aged
  12–24 months, to get them past the public wait-list and into early intervention sooner.
- **Who runs it:** QuickStart Autism, a registered Canadian charity (charity #**81455 1669 RR0001**),
  founded and run by **Suzanne Jacobson**. Tier: charity, Ottawa-based, no government funding.
- **Which municipality:** Ottawa.
- **Catchment:** 211 record Service Area(s): *"Ottawa"*; Location: *"Ottawa"*. Own site:
  *"QuickStart Autism is a registered Canadian Charity … located in Ottawa, Ontario"*.
- **Disability hook (eligibility prose, quoted):** *"Parents/caregivers of children aged 12-24 months
  who have concerns about their child's communication and/or social delays."*
- **Ages:** children **12–24 months** (the assessment funding). Care receiver age 0–65 ✅.
- **Cost / value:** **"Fees: None"** to the family — the charity funds the assessment.
  *"full assessment consists of 3 appointments, taking, on average, 3 months to complete"*.
- **How to apply:** *"Fill in the online request form"* at quickstartautism.ca.
- **URLs:** `https://cneo-nceo.ca/record/94639806/` — **LOADED-OK** (200, 9,896 b, header-curl).
  `https://quickstartautism.ca/` — **LOADED-OK** (200, 23,584 b, 885 chars of real article text
  read, not a nav-only render).
- **Contact:** **613-407-3747**; c/o Suzanne Jacobson, 23 Evanshen Cres, Ottawa, ON K2K 2Z6;
  hours Mon–Fri 9–5. Source: the 211 record above.
- **Currency evidence:** the 211 record's own **"Last Verified On July 15, 2026"** (five weeks old),
  plus a live own site carrying the current charity number.
- **Confidence:** **HIGH.** Two independent surfaces, a dated verification, live own site,
  eligibility prose that states the disability hook explicitly.
- **Modality + provenance:** `cneo-nceo.ca` taxonomy node **34 (Services for People with
  Developmental Disabilities)**, both `sa=in` and `sa=area`, via the `dataportal` AJAX recipe in
  the hunt record. Not reachable by keyword search on "autism" alone.
- **Already carried?** **No.** `grep -i quickstart data/` = 0. ⚠ **Do not merge with register
  O067.** O067 is *"Emerging Minds — Behaviour Support, Assessment Services, Quickstart Early
  Intervention"*, a clinical practice with a service line of that name. **This is a different
  body**: a charity at its own domain with its own charity number, its own founder and its own
  phone, whose product is *funding*, not therapy. Both sides quoted so the verifier can rule.

### AIDS Committee of Ottawa (ACO / CSO)
- **What it is:** HIV/AIDS support, prevention and outreach agency running one-to-one support,
  support and social groups, a **food bank**, complementary therapies, immigration support,
  advocacy, and a low-barrier Sexual Health/PrEP clinic.
- **Who runs it:** The AIDS Committee of Ottawa, a charity, serving since 1985. Tier: charity.
- **Which municipality:** Ottawa (19 Main St, Old Ottawa East).
- **Catchment:** own site: *"those living with, affected by, impacted by and at risk of HIV/AIDS
  **in Ottawa**"*. 211 record Location: Ottawa.
- **Disability hook (quoted):** the 211 eligibility field is *"No restrictions"* — **the hook is the
  service definition, not the eligibility line**: *"Support services for people living with HIV …
  complementary therapies, food bank, one-to-one support, support and social groups."* HIV is an
  ODSP-qualifying condition and this is the local disability-relevant support agency for it.
  ⚠ Flagged for the verifier as a **borderline** in-population call rather than asserted.
- **Ages:** not published as an age-gated service.
- **Cost / value:** **"Fees: None"**.
- **How to apply:** *"Call for more information * Appointment is strongly encouraged"*.
- **URLs:** `https://cneo-nceo.ca/record/68968946/` — **LOADED-OK** (200, 11,890 b).
  `https://aco-cso.ca/` — **LOADED-OK** (200, 80,552 b, real article prose read).
- **Contact:** **613-238-5014**, toll-free **1-800-461-2182**, fax 613-238-3425;
  19 Main St, Ottawa, ON K1S 1A9; named staff contact **Cory Wong, Manager of Support Services**,
  613-238-5014 ext 227. Languages Arabic, English, French, Mandarin. Accessibility, verbatim:
  *"Partially Accessible: Parking - Not Accessible; Entrance - ramp access but no push button"*.
- **Currency evidence:** 211 record **"Last Verified On May 25, 2026"**; own site carries a 2025
  Annual Report and a World AIDS Day 2025 item.
- **Confidence:** **MEDIUM-HIGH** on existence/contact/catchment; **MEDIUM** on in-scope, because
  the disability hook is inferred from the condition rather than stated as a disability criterion.
- **Modality + provenance:** `cneo-nceo.ca` nodes **37 (Disability Associations)** and **40
  (Physical Disabilities)**, `sa=in` and `sa=area`.
- **Already carried?** **No** — 0 hits in `data/local_resources.csv`, `data/programs.csv`, the
  register, and every pass-1/pass-2 findings file.

### Family Alliance Ontario — serving Ottawa from outside it
- **What it is:** A province-wide, family-led alliance for people with disabilities and their
  families: mutual-support networks, public awareness of family disability issues, education,
  coalition work and research.
- **Who runs it:** Family Alliance Ontario, hosted at **Durham Family Network**, Oshawa. Tier:
  charity / provincial family network. **Based outside Ottawa; catchment includes Ottawa — in scope
  per the brief, and flagged as such explicitly.**
- **Catchment (source's words):** Service Area(s) list, verbatim: *"Frontenac County, Hastings
  County, Lanark County, Leeds and Grenville United Counties, Lennox and Addington County,
  **Ontario**, **Ottawa**, Prescott and Russell United Counties, Prince Edward County, Renfrew
  County, Stormont, Dundas and Glengarry United Counties."*
- **Disability hook (quoted):** *"Individuals with a disability, their families, their friends,
  their allies."*
- **Ages:** not age-gated.
- **Cost / value:** *"Fees: Membership"*.
- **How to apply:** *"Membership brochures and form available on the website."*
- **URLs:** `https://cneo-nceo.ca/record/68968635/` — **LOADED-OK** (200, 9,556 b).
  ⚠ `https://family-alliance.com/` — **HTTP 500**, body is *"WordPress › Error — There has been a
  critical error on this website."* (1,173 b).
- **Contact:** **905-723-8111**; Durham Family Network, 20-850 King St W, Oshawa, ON L1J 8N5.
- **Currency evidence — MIXED, and this is the point:** the 211 record says **"Last Verified On
  September 23, 2025"**, but the org's own site is **down today**. Wayback CDX shows healthy 200s
  at 2025-12-04, 2025-12-06, 2026-03-09 and **2026-05-15**, then nothing — **the site broke between
  May and August 2026.** Per the brief, a domain probe does not settle liveness: this is recorded
  as a **broken web presence, NOT a dissolution**, and needs a registry/phone check.
- **Confidence:** **MEDIUM** — existence and catchment are strong; **current operation is
  unresolved** and says so.
- **Modality + provenance:** `cneo-nceo.ca` node **37 (Disability Associations)**, `sa=area` ONLY.
  ⚠ **It is invisible to `sa=in`** — this record exists only on the areas-served leg, which no
  previous pass ran. It is the clearest single justification for that leg.
- **Already carried?** **No** — 0 hits anywhere in `data/`, the register, or any findings file.

### Ottawa-Carleton Headstart Association for Preschools (OCHAP) — an 8-site operator with an explicit developmental-identification stream
- **What it is:** A licensed preschool Head Start operator running **eight Ottawa sites**, whose
  published service list includes early identification of developmental needs and in-house
  speech-and-language assessment.
- **Who runs it:** Ottawa-Carleton Headstart Association for Preschools (OCHAP), a non-profit.
  Tier: charity / non-profit, municipally subsidised.
- **Which municipality:** Ottawa — all eight addresses in-city: 755 Somerset St W · 429 Parkdale
  Ave · 250 Anna Ave · 1550 Caldwell Ave · 2330 Don Reid Dr Suite 102 · 2244 Russell Rd ·
  2860 Ahearn Ave · 1065 Ramsey Cres.
- **Catchment:** Ottawa (each record is a city site; Location field "Ottawa").
- **Disability hook (quoted, and it is in the SERVICE list, not the title):** *"Services for
  Children: **early identification for children with developmental needs**; **visits and
  assessments through OCHAP's Speech and Language Pathologist**; … **First Words program**"*.
  ⚠ This is the brief's 37% case exactly — **the record carries no disability keyword in its name
  or its classification** (it is filed under `Family services – School Readiness Programs`), and is
  unreachable by any disability-term search. It was found only by driving the taxonomy.
- **Ages:** *"Children from 18 months to 4 years old."*
- **Cost / value:** *"Each licensed Headstart program has full or partial subsidies for families
  who qualify * Parents may apply for a subsidy through the City of Ottawa Childcare Registry and
  Waitlist * For help applying for a subsidy call the program."*
- **How to apply:** *"Parents may make self-referrals or children may be referred by social service
  agencies."* Documents: immunization record + proof of subsidies if applicable.
- **URLs:** `https://cneo-nceo.ca/record/70076793/` — **LOADED-OK** (200, 11,304 b).
  `http://ochap.ca/nanny-goat-hill-nursery/` — child URL as published in the record (not
  independently loaded by me; ⚠ see the overlap note below, where the same site is reachable on a
  second operator's live page).
- **Contact:** **613-235-7561**, fax 613-288-2436; named manager **Cori Thompson-Smith**;
  755 Somerset St W, Ottawa K1R 6R1.
- **Currency evidence:** **"Last Verified On July 24, 2026"** — four weeks old.
- **Confidence:** **MEDIUM-HIGH.** Eight dated index records with distinct addresses and a named
  manager; the disability hook is quoted first-party service prose. Held below HIGH because I did
  not load `ochap.ca` myself.
- **Modality + provenance:** `cneo-nceo.ca` taxonomy leaf **361 (Family services → School Readiness
  Programs)** at `sa=in&sd=25` — a leaf **outside** the Disabilities category that no prior pass
  swept.
- **Already carried?** **No.** `grep -i 'headstart\|head start' data/` = 0/0. The register's one
  hit is **O261 Makonsag Aboriginal Head Start**, a different (Indigenous) operator.
  ⚠ **Overlap to reconcile, flagged rather than hidden:** my sub-agent `_subagent_p3a_blocked_hosts`
  independently cracked `swchc.on.ca` and filed *"SWCHC Headstart Programs — Nanny Goat Hill
  Nursery School & Queensway Preschool"* at **the same 755 Somerset St W site**. So OCHAP and
  Somerset West CHC both publish the Nanny Goat Hill programme. The verifier must decide which is
  the operating body before authoring a row — **this is precisely the ~18% duplicate-provider
  defect the brief warns about, caught before it was written.**


---

## B. CORRECTION — register **O226** rules out a Huntington chapter that demonstrably operates in Ottawa

**Both sides, as the rule requires.**

- **What we carry (O226, verbatim from `ottawa_pool.csv`):** *"Huntington Society of Canada …
  catchment: not stated (Waterloo-headquartered national body); disability_hook: **none stated for
  local Ottawa delivery** … proposed_disposition: **OUT-OF-SCOPE** … Named on the Ottawa Disability
  Coalition list but is a Waterloo-headquartered national body with **no independently confirmed
  local Ottawa** [delivery]."*
- **What the sources say, two of them, both loaded today:**
  1. **The Society's own chapters page**, `https://www.huntingtonsociety.ca/chapters-near-you/`
     → 301 → `https://www.huntingtonsociety.ca/chapters/` — **LOADED-OK, 206,185 b**. Under
     Ontario it lists **"Ottawa & Area Chapter — Volunteer · Email · Facebook."**
  2. **211 record `https://cneo-nceo.ca/record/68969182/`** — **LOADED-OK, 10,074 b**. It carries a
     **named local officer and a local phone**: *"Contact **Sharon Haig**, Volunteer President,
     **Ottawa Chapter** … Phone: **613-739-4446**"*, service description *"Activities are provided
     in collaboration with the **Ottawa Volunteer Chapter** of the Society"*, a local Facebook page
     `facebook.com/HSCOttawa/`, Service Area(s) including **Ottawa**, Fees **None**, and
     **"Last Verified On December 30, 2025"**.

**The difference:** the register's claim is that no local Ottawa delivery is *confirmed*. It is
confirmed — by the national body's own site and by a dated index record with a named local
president and a local number. The Waterloo HQ fact is correct; the OUT-OF-SCOPE inference drawn
from it is not. **Recommend O226 be re-opened as an Ottawa chapter candidate** (support groups,
counselling advice, resource materials, education sessions — all family-facing, all free).
`grep -i huntington data/` = 0 in `local_resources.csv`, 1 in `programs.csv` (a condition mention,
not this body).

---

## C. Ruled OUT after reading, recorded so pass 4 does not re-chase them

From the same enumeration, **not** flagged as candidates, each with the reason:

- **Health-condition peer-support groups with no disability eligibility prose** — Lymphoma Support
  Group of Ottawa (68978829) · Breast Cancer Action of Ottawa (68974626) · Prostate Cancer Support
  Ottawa (68975018) · The Ottawa Cancer Foundation (68974802) · Colorectal Cancer Canada (68973538)
  · Crohn's and Colitis Canada (76703093). All are real, Ottawa-present and index-classified under
  "Disability Associations" — but the eligibility prose is a **diagnosis**, not a disability
  criterion, and the brief's test is the eligibility prose, not the classification. **Left for a
  verifier's judgement rather than silently dropped.**
- **Private clinics and retail vendors** (out of scope per the brief): Anatomy Physiotherapy ×4 ·
  Apollo Physical Therapy · Appletree Medical · BioPed Foot Care · Canaven Medical Supplies ·
  House of Kraft Orthopedics · Kent Chiro-Med · Ottawa Physiotherapy and Sport Clinics ·
  Ottawa-Carleton Physiotherapy · Pro Physio · ProResp (Ottawa + Kanata) · ReVive Health Solutions
  · Affinity Health · Houle Healthcare · Cappelli & Associates · Ottawa Institute of CBT ·
  Ottawa Centre for Cognitive Therapy.
- **Outside Ottawa** — pulled in only because `sd=0` widens the radius: Almonte General Hospital ·
  Arnprior-Braeside-McNab Seniors at Home · Carebridge · Carleton Place & District Memorial ·
  Community Living Association Lanark County · Community Living North Grenville · Community Living
  Renfrew County South · ConnectWell Community Health · Developmental Services of Leeds and
  Grenville · Hawkesbury & District General · J.W. MacIntosh CSS · Lanark County Support Services ·
  Lanark (County of) · Orchard View Gardens (Mississippi Mills) · "Human Services Department"
  (= **Cornwall/North Dundas Ontario Works**, mis-titled in the index — worth knowing, since the
  record's title gives no clue it is Cornwall's).
- **Already carried federal/provincial bodies**: CMHC · Natural Resources Canada · MCCSS Eastern
  Ontario Region (4 records) · Ontario Health atHome – Champlain Area (3 office records —
  Labelle St, Moodie Dr, Winchester; the **Winchester** one is outside Ottawa).
- **Node 155 (Missing Persons / Vulnerable Persons Registries), never swept by any prior pass —
  yields exactly ONE Ottawa record and we already hold it**: *Ottawa Police Service — MedicAlert
  Connect Protect* (68973295). The other 20 records in the node are North Bay, Durham, York,
  Toronto, Peel, Halton, Sudbury, West Grey, Waterloo, Brantford, Saugeen Shores and Huron Perth.
  **A never-swept node that came back empty of anything new is convergence evidence, and it is
  recorded as such rather than left unsaid.**
- **The 9 records `211north` holds that `cneo-nceo` does not** (see hunt record §2.3) turned out to
  be **already captured by pass 2's own 211north diff** — Ottawa-Carleton Wheelchair Sports
  Association · Proset Autism Inclusive Tennis · Catch A Smile! FISF · Sledge Hockey of Eastern
  Ontario · Abilities Centre Ottawa · Rideau Canoe Club · YMCA-NCR · Special Olympics Ontario ·
  the City's Shared Care Program. **Pass 2's 211north leg holds up under an independent re-run.**

---

## D. Sub-agent output (gaps 3, 5, 6)
Two sub-agents, both **Opus (claude-opus-5) named explicitly on the spawn**, one level deep:
`_subagent_p3a_blocked_hosts.md` (gap 5 — seven blocked hosts) and
`_subagent_p3b_earlyon_esante.md` (gap 3 — the EarlyON operator list; gap 6 — eSanteMentale,
under an explicit instruction **not** to attempt the CAPTCHA). Their candidates live in their own
files; the roll-up is at the end of the hunt record.
