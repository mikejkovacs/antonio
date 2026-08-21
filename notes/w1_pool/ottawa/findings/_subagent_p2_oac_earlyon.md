# Ottawa PASS-2 gap-fill sub-agent — candidates (OAC · FASD/rare · EarlyON)

Model: Opus. Modality `11_pass2_gapfill` (sub-agent). Run 2026-08-21.
Hunt record: `_subagent_p2_oac_earlyon_hunt.md` (same directory).
Register checked for every block below (`ottawa_pool.csv`, 396 rows) AND `grep -i` against
`data/local_resources.csv` + `data/programs.csv`.

---

## NEW CANDIDATES

### Groupe de jeu CHEO / CHEO Playgroup — Centre des services communautaires Vanier (CSC Vanier) EarlyON "ON y va"
- **What it is:** A specialised, referral-gated CHEO playgroup running inside CSC Vanier's
  francophone EarlyON centre — the **third** known CHEO-embedded EarlyON stream in Ottawa and the
  only **bilingual/francophone** one.
- **Who runs it:** Centre des services communautaires Vanier (charity / community health &
  resource centre), in partnership with CHEO. Tier: charity, City-funded EarlyON operator.
- **Which municipality:** City of Ottawa (single-tier) — Vanier, 270 av. Marier.
- **Catchment:** EarlyON centres are, in the operator's own framing, open to families in Ontario;
  this stream is gated by referral rather than geography.
- **Disability hook (quoted, both languages as published):** *"Un groupe de jeu **spécialisé** pour
  les enfants qui sont **référés par des intervenant.e.s ou par le CHEO**. A **specialized**
  playgroup for children who are **referred by family resource workers or by CHEO**."*
  This is the same pre-diagnosis / waiting-for-CHEO developmental pathway the register already
  records at WOCRC (O283), now evidenced at a third operator.
- **Ages:** *"Groupe d'age: 0-6 ans"* (as published on the event record).
- **Cost / value:** Free (EarlyON drop-in model); *"Inscription sur place / Register upon arrival."*
- **How to apply:** Referral from a family resource worker or from CHEO, then drop in and register
  on arrival. Info line for the stream: **(613) 744-2890 x 4**, earlyonyva@cscvanier.com.
- **URLs:**
  - `https://cscvanier.com/calendrier/groupe-de-jeu-cheo/2024-09-30/` — **LOADED-OK** (39,852 b),
    the event-series record carrying the eligibility prose above.
  - `https://cscvanier.com/services/enfants-jeunes-parents/biengrandir/` — **LOADED-OK** (parent
    service tree showing the ON y va / Centre ON y va programme family).
  - `https://cscvanier.com/wp-json/wp/v2/search?search=CHEO` — **LOADED-OK** (JSON), the route the
    stream was found by.
- **Contact:** Organiser "Early ON y va", 613-744-2892 / EarlyONyva@cscvanier.com; venue 270 av.
  Marier, Ottawa K1L 5P8. Main org: 290 rue Dupuis, Ottawa K1L 1A2, (613) 744-2892,
  cscv@cscvanier.com. All from the event page + site footer.
- **Currency evidence:** The event page's own "Évènements liés" block lists a **live upcoming
  instance, "Groupe de jeu CHEO (FR/ENG) — août 24 @ 9h30 - 11h30"**, alongside "Groupe de jeu
  bilingue — août 22" and "ESPACE jeunesse — août 21"; site footer "© 2026 CSCV". The series has
  therefore been running continuously from at least 2024-09 to 2026-08.
- **Confidence:** **HIGH.** First-party, eligibility prose quoted verbatim in both languages, a
  dated forthcoming instance, a stream-specific phone extension.
- **Modality + provenance:** Enumerated Ottawa's EarlyON operator set (24 operators, see hunt
  record), then ran `wp-json/wp/v2/search` per operator for CHEO / First Words / infant development
  / special needs / resource consultant. `cscvanier.com` returned this event series on the first
  term. NOT reachable from the WOCRC page the register's O283 came from.
- **Already carried?** **No.** `grep -i` on `data/local_resources.csv` + `data/programs.csv` for
  "andrew fleck|inclusion support" returns hits only for the already-carried CISS; nothing for
  CSC Vanier's CHEO playgroup. Register: O283 covers WOCRC + Mothercraft only; O109 covers the
  *legal clinic* run out of CSC Vanier, a different service.
- **Note for the verifier:** this materially strengthens O283 — the CHEO-embedded playgroup is a
  **pattern across operators**, not a WOCRC one-off, and it now has a French-language instance.

### Clinique Bien grandir — CSC Vanier (developmental follow-up clinic for children with no family doctor)
- **What it is:** A free clinic giving growth-and-development follow-up, well-baby exams and routine
  immunisation to 0–5-year-olds in Ontario who have **no family doctor or nurse practitioner**.
- **Who runs it:** Centre des services communautaires Vanier (charity/CHC-adjacent). Sits in the
  same "Enfants, jeunes et parents" service line as the EarlyON and as *Pédiatrie sociale de Vanier*.
- **Which municipality:** City of Ottawa — 270 av. Marier (Vanier).
- **Catchment (source's words):** *"les enfants de 0-5 ans **de l'Ontario** qui n'ont pas de médecin
  de famille"*; eligibility explicitly *"Résident de l'Ontario"*, and *"Les enfants qui résident en
  Ontario qui n'ont pas de carte d'assurance maladie (OHIP) vu leur statut au Canada, peuvent avoir
  accès à ce service."*
- **Disability hook:** *"offre des **suivis de croissance et de développement** pour les enfants de
  0-5 ans"* and *"Un **suivi de croissance et du développement** pour les enfants de 0 à 5 ans"* —
  developmental surveillance plus *"Appuyer les parents avec des **ressources et des références**"*.
  **This is a developmental-monitoring and referral route, not a disability-dedicated service** —
  flagged honestly as a *medium* hook, and the verifier should decide. Its value to a caregiver is
  that it is the only route to developmental follow-up for an unattached, possibly uninsured child.
- **Ages:** 0–5 (0–18 months for the well-baby exams). Explicit exclusion: *"Consulter des enfants
  de plus de 5 ans"* is listed under "Ce que nous ne faisons pas."
- **Cost:** *"La Clinique Bien grandir est un service **sans frais**."*
- **How to apply:** Referral only, at time of writing: *"ce service est seulement disponible par la
  référence d'un professionnel de la santé ou d'une agence partenaire."* No walk-ins.
- **URLs:** `https://cscvanier.com/services/enfants-jeunes-parents/biengrandir/` — **LOADED-OK**
  (39,114 b, full FAQ + eligibility read).
- **Contact:** (613) 744-2892 / cscv@cscvanier.com; site 270 av. Marier, Ottawa K1L 5P8 (page footer).
- **Currency evidence:** Site footer "© 2026 CSCV"; the FAQ references the current Ontario
  **Access Soins / Ontario Health Care Connect** waitlist and CHEO's "Clinique Enfants avant tout"
  as the sick-child alternative — current-state operational prose, not boilerplate.
- **Confidence:** **medium-high** on existence/contact/cost; **medium** on whether it clears the
  disability-relevance bar (see hook note).
- **Modality + provenance:** Same `wp-json` search leg as the CHEO playgroup above.
- **Already carried?** **No** — `grep -i 'bien grandir'` finds nothing in the register or in
  `data/`; O109 is CSC Vanier's legal clinic only.
- **Adjacent, NOT chased to depth (declared):** the same service tree lists **"Pédiatrie sociale de
  Vanier — Accompagnement d'enfants en situation de vulnérabilité"**, a social-paediatrics service.
  Social paediatrics centres routinely do developmental assessment; I did not open its page.

### Child Development Screening inside South-East Ottawa CHC's EarlyON
- **What it is:** A developmental-screening service delivered by the Registered Early Childhood
  Educators inside SEOCHC's Early Years / EarlyON line.
- **Who runs it:** South-East Ottawa Community Health Centre (CHC — provincially funded, locally
  delivered), a City-funded EarlyON operator (5 sites in the operator layer).
- **Which municipality:** City of Ottawa — 1355 Bank St Suite 600 (K1H 8K7) and 3320 Paul Anka Dr
  (K1V 0J9).
- **Catchment (source's words):** *"available to pregnant people and families with children birth
  to 6 years of age **within the South-East Ottawa Catchment area**"* — note this operator states a
  sub-city catchment, unlike the "open to all Ontario families" framing others use.
- **Disability hook (quoted):** under *Registered Early Childhood Educators Ext. 3112* → *"**Child
  Development Screening**"*, alongside *"Provide information about early childhood development"*
  and *"Provide one-on-one support."*  A screening/identification function, weaker than the CHEO
  referral streams — recorded at its true strength.
- **Ages:** birth to 6.
- **Cost:** not stated (EarlyON services are free).
- **How to apply:** *"Please call 613-737-5115 ext 2003"*; REC line ext. 3112, Family Resource
  Worker ext. 3133, Early Years Community Nurses ext. 2379, Community Dietitian ext. 2339.
- **URLs:** `https://www.seochc.on.ca/programs-and-services/children-and-family/about-early-years-and-earlyon-services/`
  — **LOADED-OK** (28,470 b).
- **Contact:** 613-737-5115 / office@seochc.on.ca / 1355 Bank St Suite 600, Ottawa K1H 8K7 (page footer).
- **Currency evidence:** The same site's news rail is dated **2026-08-19** (RFP for strategic plan),
  **2026-08-13** (AGM package for 2026-09-10) and 2026-07-30 — the site is actively maintained.
- **Confidence:** **medium** — first-party and current, but the hook is a screening line item, not
  a described program with its own eligibility.
- **Modality + provenance:** operator enumeration → `wp-json/wp/v2/search?search=infant+development`
  and `…=resource+consultant` on `seochc.on.ca`, both of which returned this page.
- **Already carried?** **No** for this stream. **CAUTION for the verifier:** SEOCHC's own nav
  carries a *"Seniors & Adults with Disabilities → Community Support Services"* section that is
  in-scope-shaped and that I did **not** open (outside my three gaps) — flagged, not swept.

### Ottawa EarlyON network — TWO centres closed, and a City Expression of Interest re-let their service in May 2026
- **What it is:** Not a program — a **currency/what-ended finding** about the EarlyON layer, of the
  kind the brief asks finders to aim at.
- **The quote (first-party, from the operator that absorbed the service):** *"following the
  **closure of two local EarlyON Child and Family Centres**, the City provided the OCCRC with
  **interim funding** to ensure families continued to have access to EarlyON programs and services.
  We're pleased to share that, through the City's **Expression of Interest process in May 2026**,
  the OCCRC has been selected to continue providing these services."*
- **Who:** Centre des ressources communautaires Orléans-Cumberland (OCCRC/CRCOC) — register **O205**,
  currently only a LEAD.
- **URLs:** `https://www.crcoc.ca/en/early-on/` — **LOADED-OK** (25,383 b).
- **Why it matters:** any Ottawa EarlyON site list — including the 104-location layer this sweep
  enumerated from, and any City page — is **stale by at least two sites**. A caregiver sent to a
  closed centre is a failure moment. The verifier should treat EarlyON site-level rows as
  operator-level rows plus a "confirm the site is open" instruction.
- **Also on that page (in-scope, first-party):** CRCOC's EarlyON hosts **First Words** (the Ottawa
  & Renfrew County Preschool Speech and Language Program — register **O139**, already SHIP) — *"We
  support families of preschool children of Ottawa and Renfrew County to reach their optimal
  communication development by providing **free** speech and language services"* — and
  **Parenting in Ottawa / Baby Weigh-In** drop-ins with an Ottawa Public Health nurse:
  *"Make sure your child is **on track with their growth and development** · Ask about your child's
  **social and emotional development**"*, for *"Expectant parents, parents and guardians of children
  aged birth to four years of age. No appointment is necessary."*
  → This is **evidence that O139 (First Words) and Ottawa Public Health's Parenting in Ottawa reach
  families through the EarlyON channel**, which is a routing fact the answer layer needs.
- **Confidence:** **high** on the closure/EOI statement (first-party, named process, named month);
  **not established** which two centres closed — see hunt record, I could not settle it because
  `ottawa.ca` blocks this client.
- **Already carried?** O205 exists as a LEAD; this evidence should upgrade it.

### Larga Baffin (Ottawa) — recorded, then ruled OUT-OF-SCOPE by residency
- Surfaced on the Ottawa Aboriginal Coalition's organisations directory and is **not** in the
  register (`grep -ic larga ottawa_pool.csv` → 0) nor in `data/` (0 hits, both CSVs).
- OAC's description: *"A full service boarding home for residents of the **Baffin Region of
  Nunavut**. Located in Ottawa our goal is to provide… the best possible atmosphere and service to
  our clients needing **specialized medical care not available in their home communities**."*
- **Disposition: OUT-OF-SCOPE — the care receivers are Nunavut residents, not Ontario residents**
  (brief: "Anything outside Ontario"), and V1 is Ontario-only. Recorded here **so a later pass does
  not re-find it and mis-file it as an Ottawa disability accommodation service.**

---

## VERIFIED ABSENCES (grain + method stated; full evidence in the hunt record)

1. **Kagita Mikam** (register O272) — no disability-specific program, stream, fund or stated
   accommodation provision on its own published surface. GRAIN: the published own-site surface as
   at 2026-08-21. METHOD: 6-page walk + complete `wp-json` page enumeration (15 pages) + `wp-json`
   media enumeration + local pypdf extraction of both customer-service policy PDFs. The single
   disability string on the whole surface is an AODA-compliance footnote.
   **→ O272 LEAD should become ABSENCE.** Useful by-catch: a real Ottawa satellite office at
   **815 St. Laurent Blvd., Room 231, (613) 565-8333** — the same building as Odawa (O260).
2. **Tewegan Housing for Aboriginal Youth** (register O273) — no disability stream, unit type or
   eligibility provision. GRAIN: the org's complete own site. METHOD: live probe with three
   distinct clients (all HTTP 500, WordPress fatal) **plus a complete Wayback read of the last
   healthy capture of every content page**. Content is homelessness/transitional housing for
   Indigenous women 16–29 only. **→ O273 LEAD should become ABSENCE.**
   **Separate reportable defect: `teweganhousing.ca` has served a WordPress fatal error for ~2.5
   years** (500s in the Wayback crawls of 2024-01-19 and 2025-08-03, and live today) while the org
   is still listed as current by the OAC. Any directory pointing a caregiver there sends them to a
   dead page. Archived contact, needs re-verification: 65 Harvey St, Ottawa K1S 0A8, 613-233-0672,
   welcome@teweganhousing.ca, charity # 86451482RR001.
3. **Gignul Non-Profit Housing Corporation** (register O270) — no disability-specific unit type,
   fund or eligibility provision. GRAIN: the org's complete published surface (own site + its
   current third-party service record). METHOD: found the real own site (`gignulhousing.org` — the
   register had **no URL**, and `gignul.ca` is a nine-year-old registrar park page), enumerated all
   21 pages/documents from its frame menu, read the substantive pages, and text-extracted the
   25-page Tenant Handbook (**zero occurrences** of disab/accessib/modif/wheelchair/mobility/
   barrier/adapt/ODSP); then read the **2026-07-20-dated** Champlain healthline record whose
   Eligibility field is *"Indigenous People-First Nations, Inuit, Métis 18 years and older"* — no
   disability hook. **→ O270 LEAD should become ABSENCE, with two caveats below.**
   - *Caveat A (partial hook, out of age scope):* Gignul's Madawan Lodge narrative says the seniors
     lodge *"would feature **units adapted to accommodate seniors with physical disabilities**"* —
     a **seniors** building (the healthline record calls it *"11 unit building for independent
     seniors only"*), so 65+ and outside V1's age bounds; and the prose is a 1999-era project
     history, not a current unit-type statement.
   - *Caveat B (named residual):* the two housing **application forms are scanned image PDFs with no
     text layer** (`Gignul_Housing_Application_Updated.pdf`, 4 pp, 3 extractable chars;
     `Madawan_Housing_Application.pdf`, 3 pp, 2 chars). A modified-unit / special-needs question
     could sit on those forms and I could not read them — `r.jina.ai` OCR returned HTTP 429
     (shared-IP rate limit). **This is the one place the Gignul absence is not airtight.**
4. **Inuit Non-Profit Housing Corporation (INPHC)** (register O271) — no disability-specific unit
   type or eligibility provision. GRAIN: INPHC's complete published surface. METHOD: the own-site
   leg is **impossible — INPHC has no website**: `inphc.ca` and `inuithousing.ca` are NXDOMAIN, and
   its healthline record carries *no* Website field (Gignul's, by contrast, does). Settled instead
   on the **2026-04-15-dated** Champlain healthline record: Service Description *"Housing for Inuit
   families and singles living in the Ottawa area * Inuit are given priority on waiting list for 63
   units, after which Métis and Status Indian applicants are considered"*; Eligibility *"Individuals
   16 years and older of Inuit or Aboriginal ancestry"*. No disability hook.
   **→ O271 LEAD should become ABSENCE (no-own-site variant).** Contact for the row: 311 McArthur
   Ave Suite 102, Ottawa K1L 8M3 · 613-741-1449 · 1-877-741-1449 · inphca@gmail.com.
5. **The Ottawa Aboriginal Coalition member list is NOT larger than the register's set.** GRAIN: OAC
   membership as published 2026-08. METHOD: two independent extractions from
   `/our-members` — member-logo `alt` filenames, and the site's embedded 264-entry Wix page map
   naming one member-profile lightbox per member — cross-read against the fuller
   `/indigenous-orgs-businesses` directory. Result: **10 members, all already O260–O273.**
   The only Ottawa body on the wider directory not already in the register is Larga Baffin (above).

---

## GAP 4 — FASD and rare disease in Ottawa (NEW CANDIDATES)

### FASD Worker Program / Fetal Alcohol Resource Program (FARP) — CHEO **with** ABLE2
- **What it is:** One of **Ontario's six** provincially funded FASD programs — free navigation,
  planning and advocacy support for families of children/youth with confirmed **or suspected** FASD.
  Jointly badged: CHEO holds the program, ABLE2 delivers it as its Fetal Alcohol Resource Program.
- **Who runs it:** CHEO (hospital) **+ ABLE2** (charity — register **O175**, SHIP). Funded by MCCSS.
- **Which municipality:** Ottawa (delivered from ABLE2, 1554 Carling Ave, PO Box M015, Ottawa K1Z 7M4).
- **Catchment (both sources agree, quoted):** CHEO — *"The program is offered to those living in
  **Ottawa, Stormont, Dundas & Glengarry and Prescott Russell**."*  ABLE2 — *"We serve people in
  Ottawa, Prescott and Russell, and Stormont, Dundas and Glengarry."*
  CHEO also publishes the out-of-area routes: *"If you live in Leeds, Lanark, and Grenville, please
  connect with **Kids Inclusive**… If you live in **Renfrew County**, please connect with the
  centralized intake at **Family & Children's Services of Renfrew County** by calling
  **613-735-6866**."*
- **Disability hook (quoted):** *"It provides support to families and children or youth with
  confirmed or suspected FASD… **FASD is a lifelong disability.**"* And crucially:
  ***"An FASD diagnosis is not needed to access services."***
- **Ages:** *"free for families and children and youth **up to age 18 (or 21 if they are still in
  school)**"* — squarely inside V1's 0–65 bounds.
- **Cost:** Free. Agency training workshops are also free — *"the fees to provide a workshop is
  covered by the Ministry of Children, Community and Social Services."*
- **How to apply:** **Self-referral** — *"Fill out a self-referral form: FASD Worker Program referral
  form (ABLE2)"*; or *"Contact the FASD Worker Program directly… or ask a professional (doctor,
  teacher, social worker etc.) to call on your behalf."*  No physician gate. **All services offered
  in French and English.**
- **What the program actually does (CHEO's list, quoted):** build community connections · understand
  the health-care system · access medical and community services · *"support an FASD diagnosis and
  assist access to FASD diagnosis"* · strengths-based planning · *"plan for school or moving to
  adulthood and adult services"* · access FASD workshops · educate teachers and other professionals.
  ABLE2 adds three named streams: **Community Capacity**, **Education Workshops**, **Community
  Navigation** (*"Our FASD Worker can provide community navigation to individuals with FASD and
  their families who live in Ottawa, Prescott and Russell, or Stormont, Dundas, and Glengarry"*).
- **URLs (both parents, cross-verifying each other):**
  - `https://www.cheo.on.ca/en/clinics-services-programs/fasd-worker-program.aspx` — **LOADED-OK** (38,526 b)
  - `https://www.able2.org/programs/fetal-alcohol-resource-program/` — **LOADED-OK** (30,941 b)
- **Contact:** **fasd@able2.org · 613-761-9522 ext. 231 · 1-866-222-2138 ext. 231 (toll free)**
  (from the CHEO page); ABLE2 main 613-761-9522, charity # 13036 2817 RR0001.
- **Currency evidence:** ABLE2's FARP page `modified` **2026-01-08** via `wp-json`; ABLE2's events
  feed carries **"GROW: FASD 101" and "GROW: FASD 102" dated 2026**; CHEO's page links a current
  Ottawa Citizen story. Multiple independent dated artefacts.
- **Confidence:** **HIGH.** Two first-party sources that corroborate each other line by line, a
  self-referral route, a named funder, 2026-dated artefacts on both sides.
- **Modality + provenance:** FASD ONE's Assessment Services page (third party) → CHEO's own A-Z
  directory → the two program pages; then ABLE2's `wp-json` search/page enumeration.
- **Already carried?** **NO.** `grep -icE "fetal alcohol resource|FARP" ottawa_pool.csv` → **0**;
  `grep -icE "fetal alcohol resource|FARP|able2" data/local_resources.csv data/programs.csv` → **0**.
  The register holds ABLE2 as an org (O175) and Reach Legal (O110) but **not** FARP.
- **This is the single most valuable find of this sub-agent's run** and it directly closes the
  Ottawa-local half of register **O297**.

### CHEO FASD Assessment Clinic (diagnostic) — and it takes ADULTS
- **What it is:** A multi-disciplinary FASD diagnostic assessment clinic, sitting under CHEO's
  Genetics Clinic in the A-Z directory.
- **Who runs it:** CHEO. Referrals routed through the **CHEO Access Team** (register **O172**, SHIP).
- **Catchment (quoted):** *"The individual must live within the Champlain LHIN (**Ottawa, Renfrew
  County, Prescott and Russell, North Lanark/North Grenville and Stormont, Dundas & Glengarry**)."*
- **Disability hook / eligibility (quoted in full, first-party):** *"The individual must have
  confirmed or suspected exposure to alcohol before birth · The individual must be **4 years of age
  or older – please note we will also accept referrals for adults** · The individual must have
  significant developmental, behavioural, and/or mental health concerns · [Champlain residency] ·
  If a child protection agency or adoption agency was involved… all available records must be
  provided."*  Plus: *"A completed psychological assessment is **no longer required** prior to
  referral. Our team will complete this assessment if one has not already been done."*
- **Ages:** **4 and up, adults accepted** — unusual and materially useful; most Ottawa paediatric
  diagnostic routes stop at 18.
- **Team:** *"a Social Worker, Psychologist, Psychometrist, Occupational Therapist, Speech Language
  Pathologist and Physicians."*
- **How to apply:** *"Referrals must be made by the legal guardian or by a physician. All referrals
  are made through the CHEO Access Team."*
- **URLs:** `https://www.cheo.on.ca/en/clinics-services-programs/fetal-alcohol-spectrum-disorder.aspx`
  — **LOADED-OK** (41,284 b). Corroborated independently by FASD ONE's Assessment Services page
  (`https://fasdontario.ca/service-areas/diagnostic/diagnostic-services/`, LOADED-OK, `modified`
  **2026-01-12**), which quotes the same eligibility text and adds **Access Team CHEO, 395 Smyth
  Road, Ottawa K1H 8L1 · 613-737-2757 ext 2759 · toll free 1-800-565-4839 · fax 613-738-4841.**
- **Currency evidence:** CHEO page live 2026-08-21 with the "no longer required" wording (a recent
  policy change, not boilerplate); FASD ONE's mirror `modified` 2026-01-12.
- **Confidence:** **HIGH** — two independent sources, verbatim-consistent eligibility.
- **Already carried?** **No** as a distinct clinic; O172 carries only the Access Team as a door.
  **Note the address discrepancy for the verifier — both sides quoted:** CHEO's own FASD Worker
  page footer gives **"CHEO 401 Smyth Road"**; FASD ONE's Access Team block gives **"395 Smyth
  Road"**. Not resolved here.

### The two Ottawa FASD caregiver support groups — and the two provincial indexes DISAGREE
- **FASD Group of Ottawa** — Location: Ottawa; Contact: **rosse@ncf.ca**
- **Wabano FASD Support Group** — Location: Ottawa; Contact: **cipeltier@wabano.com**
- Both are listed on FASD ONE's Support Groups page
  (`https://fasdontario.ca/service-areas/intervention-and-support/support-groups/` — **LOADED-OK**,
  `modified` **2025-11-17**). Contact-email-only; **neither has a web presence of its own.**
- **Ottawa FASD Coalition** — from FASD ONE's FASD Committees page (**LOADED-OK**, `modified`
  2025-11-17): *"Ottawa FASD Coalition — **Cathryn Fortier, Chair; CFortier@ottawayoungparents.com**"*.
  The `ottawayoungparents.com` domain **times out** (25s, twice; `.ca` is NXDOMAIN). Search places
  Ottawa Young Parents at **St. Mary's Home / Maison Sainte-Marie**, but St. Mary's own site
  publishes nothing on FASD (its `wp-json` search for "FASD" returns `[]` across a complete 27-page
  enumeration) — so the Coalition has **no verifiable published surface**. Recorded as a **LEAD**,
  not a candidate.
- **Confidence:** medium on the two support groups (single index, recently dated, email-only, no
  independent corroboration); low on the Coalition.
- **⚠ CORRECTION TO REGISTER O262 — both sides quoted.** O262 records **Wabano** as an
  **ABSENCE**: *"none stated — full nav walk … plus wp-json page-title dump (~100 pages); no
  dedicated disability/developmental program exists."*  Against that: FASD ONE lists a **"Wabano
  FASD Support Group"** with a wabano.com staff email, and Wabano's own `wp-json` search returns
  **two live "International Fetal Alcohol Spectrum Disorder Awareness Day" events**, one of which
  I loaded in full (`https://wabano.com/event/international-fetal-alcohol-spectrum-disorder-awareness-day-2/`,
  **LOADED-OK**, 32,071 b): a lunch-and-learn on **September 9** at *"Wabano Centre, Grand Gathering
  Space, 299 Montreal Road"*, 11:30–13:30, with a **live registration form** and the footer *"Funded
  by The Ministry of Children, Community and Social Services and the Ministry of Health and Long
  Term Care."*  **O262's absence was reached by a PAGE-title dump and missed the EVENTS post type
  entirely.** The absence should be narrowed to "no dedicated disability *program page*", not "no
  disability/developmental activity."

### Rare disease — Ottawa's actual surface is CHEO's Metabolics + NDDC clinics; CORD is not a service body
- **CHEO Metabolics Clinic** — `https://www.cheo.on.ca/en/clinics-services-programs/metabolics-clinic.aspx`
  **LOADED-OK** (42,644 b). *"Inherited metabolic diseases (IMDs) are genetic conditions… There are
  **hundreds** of different IMDs."*  Serves *"**children and adults** with known or suspected IMDs…
  children with a positive newborn screen… children and adults with a positive family history of an
  IMD… children and adults with unexplained seizures and/or neurological dysfunction."*
  **Family-facing support is explicit in the team composition:** *"three physicians, one nurse case
  manager, one newborn screening nurse, and two specialized metabolic dietitians. We also have a
  **part time social worker and a part time clinical psychologist**."*  Treatments named include
  *"specialized diets and medical foods, medications, enzyme replacement therapies, transplants, and
  more novel treatments (e.g. gene therapy)."*  Adults in scope → in V1's 0–65 band.
- **CHEO Neurodevelopmental Disorders Diagnostic Clinic (NDDC)** — named on the Metabolics page as
  the route for *"children and adults with **unexplained neurodevelopmental disorders** (global
  developmental delay, intellectual disability, autism spectrum disorder, or other complex
  developmental-behavioural disorder)… If they are diagnosed with an IMD, they will be transferred
  to the Metabolics Clinic for ongoing care."*  **This is the undiagnosed-child pathway** — the exact
  thing a rare-disease family needs and the register does not hold.
- **Confidence:** high on both (first-party, current, quoted). **Not swept to full depth** — I read
  the Metabolics page and reached NDDC only by reference; the NDDC's own page was not opened.
- **Already carried?** `grep` for rare disea/genetic/metabolic across the register returns nothing
  for either clinic (O298 is the *gap* row). **No.**
- **CORD (Canadian Organization for Rare Disorders) — register O298 SETTLED as OUT-OF-SCOPE, with a
  first-party quote.** CORD's own contact page states: ***"Please note that CORD does not provide
  any clinical services and staff are not able to assist in making a diagnosis or referrals."***
  (`https://www.raredisorders.ca/contact` — **LOADED-OK**, 15,136 b; the same sentence repeats in the
  site-wide footer.) Its full site (34 URLs, enumerated from the nav — `sitemap.xml` 404s and there
  is no `wp-json`; the site is static) has **no Ottawa chapter, no local page, no support-group
  directory, and no published Ottawa street address**. Its `/membership/affiliate-member-list` is
  **JS-only** (nav chrome renders, the list does not) — **handed to the parent's browser** as the
  one unresolved thread here.

### VERIFIED ABSENCE — no Ottawa FASD caregiver support group in the PROVINCIAL funded directory, while nearly every other region has one
- **GRAIN:** an Ottawa-based FASD family/caregiver support group carried in Ontario's provincial
  FASD services directory (`fasdinfotsaf.ca`), as at 2026-08-21.
- **METHOD (a complete enumeration, not a capped search):** the site's public directory is a
  JetEngine JS widget that paginates 10-at-a-time — a capped view, not an enumeration. I read the
  post types off `wp-json/wp/v2/types`, found the custom type `service-provider`, and pulled
  **all 95 records** in one call
  (`https://www.fasdinfotsaf.ca/wp-json/wp/v2/service-provider?per_page=100` — **LOADED-OK**), then
  listed every title.
- **RESULT:** the only Ottawa-region entries in all 95 are **ABLE2** and **Children's Hospital of
  Eastern Ontario (CHEO)** — i.e. the FARP/FASD-Worker pair above. The two Renfrew entries
  (*Family and Children Services of Renfrew County*, *Renfrew County FASD Support Group*) are
  outside Ottawa. Meanwhile the directory carries a *named local caregiver support group* for
  Hamilton, Halton (two), Waterloo (three), Peterborough (two), London (three), Windsor-Essex,
  Sarnia-Lambton, Northumberland, Hastings & Prince Edward, Simcoe & York, Brant, Stouffville,
  Niagara, Sudbury (two), Algoma, Sault Ste. Marie, Kenora–Rainy River, Near North and Dufferin-
  Wellington-Guelph. **Ottawa — the province's second city — has none in the funded stream.**
- **SISTER-INDEX CHECK (the brief's rule, and the two indexes DISAGREE):** FASD ONE's own support-
  groups page *does* list two Ottawa groups (FASD Group of Ottawa; Wabano FASD Support Group).
  The honest reading is that Ottawa's groups are **community-run and outside the provincial grant
  stream** (or the FASD ONE list is stale) — **not** that no group exists. Recorded as an absence
  *at the funded-directory grain only*.
- **CURRENCY FINDING attached to this directory (a "what ended" item):** its own site-wide banner
  reads *"Following the **closure of Health Nexus on March 31, 2026**, **Partners for Planning (P4P)**
  will be managing and updating this website and the FASD Family & Caregiver Support Group Grants."*
  A provincial FASD infrastructure body **closed in 2026** and its grants moved to a new steward
  (P4P, 290 Carlaw Ave Unit 207, Toronto · (416) 232-9444 · fasdinfo@p4p.ca). Any carried reference
  to Health Nexus is now wrong.
- **NAME-COLLISION TRAP flagged for the verifier:** the same directory lists *"**Mothercraft**
  (Breaking the Cycle) FASD Diagnostic Clinic"* — that is **Toronto** Mothercraft, a different
  organisation from **Canadian Mothercraft of Ottawa-Carleton**, which is an Ottawa EarlyON operator
  in register O283. Do not merge them.

---

## GAP 5 — the EarlyON enumeration (the deliverable is the list, empties included)

**Ottawa has 24 distinct EarlyON operators across 104 site records** (88 Mainstream · 11 Francophone
· 5 Indigenous; 86 Outreach · 13 Main · 5 Permanent). Enumeration method and its caveat are in the
hunt record. Each operator below was checked on **its own site** for a specialised developmental
partnership. **20 of 24 checked by me; 4 were already swept in pass 1.**

| # | Operator | Sites | Own-site result |
|---|---|---|---|
| 1 | Western Ottawa Community Resource Centre | 11 | **CHEO Play and Learn** — already register **O283** (re-confirmed: `wocrc.ca` wp-json search returns the EarlyON programme page on "CHEO" and on "infant development") |
| 2 | Ottawa-Carleton District School Board | 9 | wp-json blocked (returns the full page HTML); board disability layer is Special Education/SEAC, already covered by pass 1. **NOT SETTLED at own-site depth** |
| 3 | City View Centre for Child and Family Services | 9 | Checked `/playgroups` (LOADED-OK). Only *"our **inclusive** playgroups"* — a generic inclusion adjective, **no developmental stream**. Nepean + Richmond; 613-825-5990; c.girard@cityviewcentre.ca. **Empty result, recorded** |
| 4 | **Centre des services communautaires Vanier** | 7 | ✅ **HIT — Groupe de jeu CHEO (referral-gated) + Clinique Bien grandir** (candidates above) |
| 5 | Les Services à l'enfance Grandir ensemble | 7 | `grandirensemble.ca` → **redirect loop (curl: max 50 redirects)**; `grandirensemble.com` → connection reset. **NOT SETTLED — a live domain fault, handed to the parent** |
| 6 | Canadian Mothercraft of Ottawa-Carleton | 7 | Site search + wp-json: the only "CHEO" hit is a 2021 news post about CHEO injury data — **the register's O283 Mothercraft leg is NOT corroborated on Mothercraft's own site**. Its EarlyON is at `/venues/ontario-early-years-centre/` and `/centre-de-la-petite-enfance/`. **Downgrade O283's Mothercraft half to unverified** |
| 7 | Global Child Care Services | 7 | `globalchildcare.org` 200 but **114-byte stub**; no other domain resolves. **NOT SETTLED** |
| 8 | **South-East Ottawa Community Health Centre** | 6 | ✅ **HIT — "Child Development Screening"** in the EarlyON REC line (candidate above) |
| 9 | Andrew Fleck Children's Services | 6 | EarlyON page LOADED-OK. **No CHEO stream**, but the org also runs **CISS** (register O046, SHIP) and hosts **First Words** visits/workshops as EarlyON events → a *routing* fact worth carrying: Ottawa South EarlyON and CISS share one operator |
| 10 | Ottawa Catholic School Board | 6 | wp-json search returns only school news; nothing developmental in the EarlyON line. **Empty result, recorded** |
| 11 | Rural Family Connections Inc | 5 | EarlyON page LOADED-OK. **No CHEO stream.** Hosts **Parenting in Ottawa** with an OPH nurse twice monthly (*"Privacy is provided in a separate room… You do not need to participate in playgroup to receive the support"*) and lists **First Words** under Additional Resources. Metcalfe; (613) 821-2899 |
| 12 | Pinecrest-Queensway CHC | 3 | Wix; `?s=` search is JS-only. Page-map extraction (73 pages) → `/children-and-families` LOADED-OK: Breastfeeding Support, **Circle of Support**, Early Learning & Parenting Workshops, Headstart Child Care, Toy Lending Library, EarlyON, Pre/Postnatal Health. **No developmental stream named. "Circle of Support" NOT opened — declared** |
| 13 | Carlington CHC | 2 | `carlingtonchc.org` → 301 to `carlingtonchc.com`. wp-json search: **0 hits** on CHEO, First Words, infant development. Live 2026 EarlyON playgroup calendar entries only. **Empty result, recorded** |
| 14 | Centre des ressources communautaires Orléans-Cumberland (OCCRC) | 2 | ✅ **HIT — the two-EarlyON-closure + May 2026 City EOI finding**, plus First Words and Parenting in Ottawa hosted (above). Register **O205** should be upgraded from LEAD |
| 15 | Nepean Rideau Osgoode Community Resource Centre | 2 | `nrocrc.org` and `www.nrocrc.org` both **403 to curl (bare and with full browser headers)**. **NOT SETTLED — host blocks datacentre egress; handed to the parent's browser** |
| 16 | Services à l'enfance et à la famille La Coccinelle | 2 | wp-json search across all six terms (incl. "développement"): **0 hits, every term**. **Empty result, recorded** |
| 17 | Tungasuvvingat Inuit | 2 | Pass 1 absence, register **O266** |
| 18 | Centrepointe Child Care Corporation | 1 | No domain resolves under any guessed name. **NOT SETTLED** |
| 19 | Centretown CHC | 1 | Wix; `?s=` JS-only; page-map extraction (63 pages) found only "Parent and Family Programs", whose URI **404s**. **NOT SETTLED — JS-only, handed to the parent** |
| 20 | Parent Preschool Resource Centre of the NCR | 1 | `/earlyon` LOADED-OK. Staffed by *"**Early Childhood Development Specialists**"* on-site for information/referral, plus Toy + Parent Resource Libraries and "Parents Chat & Kids Play" micro-learning. **A development-literate generalist EarlyON, not a specialised stream.** Recorded |
| 21 | Inuuqatigiit Centre | 1 | Pass 1 absence, register **O267** |
| 22 | Odawa Native Friendship Centre | 1 | Pass 1, register **O260** |
| 23 | Wabano Centre for Aboriginal Health | 1 | Pass 1 absence, register **O262** — **but see the FASD correction above** |
| 24 | Somerset West CHC | 6 | `swchc.on.ca` → **TLS cert name mismatch**; no working domain found without spending search. **NOT SETTLED** |

**Net for GAP 5:** the CHEO-embedded EarlyON pattern is now evidenced at **three** operators
(WOCRC ✅ first-party · **CSC Vanier ✅ first-party, NEW, francophone** · Mothercraft ⚠ *not*
corroborated on its own site). Two further operators carry a weaker but real developmental hook
(SEOCHC screening; CRCOC/RFC hosting First Words + OPH). **Six operators could not be settled** —
five by a client-side block or a broken domain, one JS-only — and all six are named above for the
parent's browser.
