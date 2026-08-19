# FINDER 06 SUB-AGENT A — Peel: Indigenous-specific + Francophone axis

Status: COMPLETE (2026-08-19). Written incrementally; this is the final save.

**Relationship to `02_211index_verify_B.md`** — that file (a different modality of this same sweep) already
authored The Indigenous Network parent org, its Lifelong Care / Akwe:go / Wholistic Mental Wellness /
Journey Together programs, the ANCFSAO absence, the AHAC absence, and MNO Brampton at MEDIUM confidence,
and left a list of OPEN ITEMS on the francophone axis. **This file does NOT re-author those.** It
(i) closes that file's open items, (ii) adds new candidates it did not reach, and (iii) records verified
absences. Deltas against that file are marked **Δ**.

Scope filter applied as briefed: disability-specific or disability-relevant; income-based WITH a disability
hook; Care Receiver 0–65. SMI counts only where the programme's own eligibility requires functional
impairment at substantial-impairment level. Organisational self-description is never a hook — the bar is
applied to individual programmes.

---

## BROWSER-NEEDED

1. **URL:** `https://iphcc.ca/myhealth/`
   **Question:** the Indigenous Primary Health Care Council "find a provider" map is JS-rendered. Does ANY
   member site's stated catchment include **Peel Region**? (This is the last unclosed step of
   `02_211index_verify_B.md` §A3's "no Indigenous primary care in Peel" claim.)

2. **URL:** `https://www.autismontario.com/` — the chapter/region finder and any French-service page
   **Question:** does Autism Ontario publish a **French-language** contact or service **for Peel /
   Central West Region**? The Peel French Language Services Directory lists Autism Ontario under
   **"Full services in French"** with Areas Served *"Ontario ; Peel Region"* and names
   **Elizabeth Mitchell, Family Support Coordinator – Central West Region** (elizabeth@autismontario.com).
   Confirm at source that a francophone family in Peel can actually be served in French, and by whom.

3. **URL:** `http://www.portailfranco.ca/comite-francophone-familles-de-peel`
   **Question:** this resource is **login-gated** — plain fetch returns *"You are not authorised to view
   this resource."* Who sits on the **Comité francophone familles de Peel**, and does any seat represent a
   disability / besoins particuliers body? (A browser alone may not clear this — it needs credentials. Treat
   as "contact CDRCP" rather than "browse it".)

4. **URL:** `https://www.chs.ca/locations` and `https://www.chs.ca/contact`
   **Question:** both return **403** to fetch, and the jina-proxied `/contact-us` shows only the Toronto head
   office. Confirm on-site what the **Mississauga Regional Office** (2227 South Millway) delivers and its
   direct phone — the toll-free 1-866-518-0000 is the only published number.

---

## CANDIDATES

### Canadian Hearing Services — Mississauga Regional Office  ★ best new find on this sweep
- **What it is:** The regional office and hearing clinic of Ontario's Deaf/hard-of-hearing service agency —
  audiology, communication devices, ASL interpreting, counselling, information and referral — serving Peel,
  and one of only two entities in the Peel French Language Services Directory that carries **both** a
  disability mandate and French capacity.
- **Who runs it:** Canadian Hearing Services / Société canadienne de l'ouïe (registered charity, est. 1940;
  Service Level "(50) Non Profit ; (51) Registered Charity"). Provincial charity delivered locally.
- **Catchment (source's words):** Areas Served — **"Dufferin ; Halton Region ; Peel Region"**.
- **Disability hook (quote, eligibility field):** **"Deaf, deafened, hard of hearing persons of all ages"**.
  Description: *"…remove barriers to communication * advance hearing health * promote equity for people who
  are culturally Deaf, oral deaf, deafened and hard of hearing * addresses accessibility issues and
  services…"*
- **Ages:** *"of all ages"* — 0–65 fully in population.
- **Cost / value (verbatim):** *"Membership ; Program - most programs are free (except ASL classes and
  Hearing Help classes) * fees may apply to interpreting services ; Service ; Donation"*
- **How to apply:** Mon–Fri 09:00–17:00, some evening appointments; *"For communication devices
  consultation, call to book appointment"*. After-hours emergency interpreting: TTY 416-712-6637 (also
  text) / 1-866-518-0000 / urgent@chs.ca.
- **URLs:**
  - https://peel-francais.cioc.ca/record/MHL0162 — **LOADED-OK** (the record; full field set)
  - https://peel-francais.cioc.ca/bresults.asp?SubjID=1123 (Impaired hearing) / 1953 / 1954 / 2015 / 561 /
    139 — **LOADED-OK** (it is the sole entity under Impaired hearing, Deafness, Sign language courses and
    Sign language interpretation in the Peel French directory)
  - https://www.chs.ca/locations — **403** to fetch; https://www.chs.ca/contact-us — **403** direct,
    **LOADED-OK via `https://r.jina.ai/https://www.chs.ca/contact-us`** (Toronto HO only)
  - https://r.jina.ai/https://www.chs.ca/hearing-clinic-locations — **LOADED-OK**; ten clinics listed,
    **"Mississauga - 2227 South Millway, #104"** among them → own-source corroboration of the Peel site.
- **Contact:** 2227 South Millway, Ste 300, Mississauga ON L5L 3R6 (regional office; the clinic is unit
  **#104** in the same building per chs.ca) · **1-866-518-0000** · TTY **1-877-215-9530** ·
  fax 1-833-203-4421 · info@chs.ca · chs.ca. Intersection Erin Mills Pkwy / Burnhamthorpe Rd W; near South
  Common transit terminal; *"Fully Accessible ; Free parking"*. Source: CIOC record MHL0162 + chs.ca.
- **Currency evidence:** CIOC record **"Last Full Update: 23 Oct 2025"** (not merely "Last Modified"), and
  chs.ca's live clinic-locations page still lists the Mississauga address today.
- **Confidence: HIGH** — two independent sources (a Peel-run directory record fully re-verified in Oct 2025,
  and the agency's own current clinic list) agree on the address and the service.
- **FRENCH NUANCE — read before writing a row:** the record's Languages field says
  **"English ; French ; American Sign Language (ASL) ; Interpretive Services"**, but the directory's own
  quick-list classification puts CHS in **"Interpretive service only" (GHID 295)**, NOT in "Full services in
  French". Do not tell a francophone caregiver they will get direct French service here; the directory's
  own reading is that French arrives via interpretation.
- **Modality + provenance:** Peel French Language Services Directory → quick list GHID=295 (depth 1) and
  taxonomy nodes SubjID 1123/561/1953/1954/2015/139 (depth 1) → record MHL0162 (depth 2) → chs.ca
  clinic list (depth 3, via jina proxy).
- **NOTE:** not on the do-not-duplicate list, so treat as genuinely new to this sweep.

### Centre francophone du Grand Toronto (CFGT) — Services d'aide juridique (SAJ), Peel service line
- **What it is:** A free French-language community legal service that advises on **ODSP/POSPH** income
  support and on **Ontario Human Rights Code** discrimination, with a dedicated toll-free summary-advice
  line for callers **from Peel**, plus a Mississauga office and a Brampton office.
- **Who runs it:** Centre francophone du Grand Toronto (CFGT) — non-profit, French Language Services Act
  designated. Charity / community-legal tier.
- **Catchment (source's words):**
  - Own legal pages: *"Si vous nous contactez de la région de **Peel**, York ou Durham, vous pouvez obtenir
    des conseils juridiques sommaires en français au (877) 966-7345, du lundi au vendredi de 9 h à 17 h.
    Les appels sont gratuits et confidentiels."*
  - Independent corroboration, CIOC record **CDR0874** ("Centre Francophone de Toronto, Services d'Aide
    Juridique, Legal Advice - French"): Areas Served **"Durham Region ; Peel Region ; York"**;
    Fees **"None"**; Languages **"English ; French"**; toll-free **1-877-966-7345**.
  - Own contact page, office headed **"Peel"** — *"SERVICES D'ÉTABLISSEMENT, EMPLOI & AIDE JURIDIQUE
    (sur RDV) — 3660 Hurontario Street, bureau 601, Mississauga, ON L5B3C4"*, services *"Aide juridique ·
    Nouveaux arrivants · Emploi · Accès au logement"*; and **"BRAMPTON — 60 Queen Street East, Unit L12,
    Brampton, L6V 1A9"**, services *"Nouveaux arrivants · Accès au logement"*.
  - **Caveat, stated plainly:** the org's mission prose is narrower — *"le CFGT est la porte d'entrée pour
    les francophones qui vivent à Toronto"*. The Peel claim rests on the two Peel offices, the Peel-named
    legal line, and the CIOC Areas-Served field — **not** on the mission statement.
    Δ closes `02_..._verify_B.md`'s "CFGT own site: Peel service list + eligibility + currency" open item.
- **Disability hook (quote):** page `aide-au-revenu` — *"Nos services sont specialisees avec des programmes
  tels que: L'aide sociale (Ontario au travail) · **Le Programme ontarien de soutien aux personnes
  handicapées (POSPH)** · L'Assurance-emploi · La pension du Canada"*. Page `droit-de-la-personne` —
  *"Nos services peuvent vous aider si vous êtes ou pensez être en situation de discrimination basée sur
  l'un des motifs énumérés du Code des droits de la personne"* (disability is an enumerated ground).
- **Ages:** not published (adult income-support / human-rights matters).
- **Cost / value:** **free** — *"Les appels sont gratuits et confidentiels"*; CIOC Fees field: **"None"**.
- **How to apply:** Peel/York/Durham summary-advice line **1-877-966-7345** (Mon–Fri 09:00–17:00); or the
  online "Demander des services" form; or 416-922-2672 ext. 300; or by appointment at the Mississauga /
  Brampton offices (both marked *sur RDV*). Head-office SAJ hours (CDR0874): *Mon, Tue, Fri 9–12 & 1–5;
  Wed 9–12 & 1–7; Thu 9–12.*
- **URLs:**
  - https://www.centrefranco.org/sitemap.xml — LOADED-OK (index; `pages-sitemap.xml` lastmod **2026-08-13**)
  - https://www.centrefranco.org/pages-sitemap.xml — LOADED-OK (96 page URLs; full enumeration)
  - https://www.centrefranco.org/aide-au-revenu — LOADED-OK  ← the POSPH prose
  - https://www.centrefranco.org/droit-de-la-personne — LOADED-OK  ← the Code prose
  - https://www.centrefranco.org/nous-joindre — LOADED-OK  ← the Peel + Brampton addresses
  - https://www.centrefranco.org/qui-nous-sommes — LOADED-OK
  - https://peel-francais.cioc.ca/record/CDR0874 — LOADED-OK (the independent record)
  - https://www.centrefranco.org/contact — **404** (the live path is `/nous-joindre`)
  - https://centrefranco.org/ (homepage) — LOADED but **truncated** by the fetch tool; read via raw curl.
- **Contact:** Peel office 3660 Hurontario St, bureau 601, Mississauga L5B 3C4 · **437-317-5648** /
  **877-480-5540**; Brampton 60 Queen St E, Unit L12, Brampton L6V 1A9; Peel/York/Durham legal line
  **1-877-966-7345**; head office 555 Richmond St W, ste 303, Toronto M5V 3B1 · 416-922-2672 ·
  fax 416-928-0850 · infos@centrefranco.org. From `/nous-joindre`, the two legal pages, and CDR0874.
- **Currency evidence:** `pages-sitemap.xml` **lastmod 2026-08-13** and `blog-posts-sitemap.xml`
  **2026-07-27** — the site was edited within the last month; footer *"© 2025 Centre Francophone du Grand
  Toronto"*; homepage impact figures name *"4 259 participant.e.s aux 398 activités pour nouveaux et
  nouvelles arrivant.e.s à **Toronto et Peel-Halton**"*.
- **Confidence: HIGH** on the Peel legal line, the Peel catchment and the two Peel offices (own site plus a
  Peel-run third-party directory agree). **MEDIUM** on depth — no published intake criteria, no service
  standard, no caseload/waitlist statement, and the ODSP help is described as *conseils sommaires*.
- **Modality + provenance:** brief's lead "Centre francophone du Grand Toronto (catchment?)" → `sitemap.xml`
  → `pages-sitemap.xml` (depth 2) → `aide-au-revenu` / `droit-de-la-personne` / `nous-joindre` (depth 3);
  independently re-found from the Peel French directory's "Full services in French" quick list (depth 1).

### Métis Nation of Ontario — Métis Disabilities Support Program (delivered via MNO Brampton)
- **What it is:** An MNO Education & Training fund that pays for the supports a Métis person with a
  disability needs in order to take job training — equipment, devices, specialised furniture, tutoring,
  transportation and assessment fees.
- **Who runs it:** Métis Nation of Ontario (Indigenous government), Education & Training Branch;
  provincial-delivered-locally through Regional MNO Employment and Training offices.
- **Catchment:** Ontario-wide, delivered through regional offices. The Peel-serving office is **MNO
  Brampton**, confirmed on MNO's own contact page: *"BRAMPTON — Suite 305, Plaza 2, 350 Rutherford Road
  South, Brampton, ON, L6W 3R6, Phone: 905-450-4844"*. **The page does not state that Brampton hosts an
  Employment & Training worker** — that is the residual uncertainty.
- **Disability hook (quote):** *"The Métis Nation of Ontario offers support to Indigenous people with
  disabilities pursuing job training… [the program] enables participants to purchase appropriate training
  from various accredited training institutions"*; eligibility as published: **Métis people with
  disabilities**, and the training must *"directly enhance a participant's employment marketability"*.
- **Ages:** not published (working-age employment programme → squarely in the 0–65 population).
- **Cost / value:** funding amounts **not published**; a downloadable fact sheet is offered on the page.
- **How to apply:** *"contact their Regional MNO Employment and Training office to complete an
  application"* — for Peel that is MNO Brampton, or the One MNO line.
- **URLs:**
  - https://www.metisnation.org/sitemap.xml — LOADED-OK ·
    https://www.metisnation.org/page-sitemap.xml — LOADED-OK (**331 URLs, full enumeration**)
  - https://www.metisnation.org/programs-and-services/education-training/metis-training-programs/metis-disabilities-support-program/
    — **LOADED-OK** (sitemap lastmod **2025-10-22**)
  - https://www.metisnation.org/about-the-mno/contact-us/ — LOADED-OK (the Brampton office entry)
  - https://www.metisnation.org/programs-and-services/healing-and-wellness/ — **404** (the live path has no
    "and": `/programs-and-services/healing-wellness/`)
- **Contact:** MNO Brampton, Suite 305, Plaza 2, 350 Rutherford Rd S, Brampton ON **L6W 3R6** ·
  905-450-4844. Provincial: 1-800-263-4889 ext. 7 · contactus@metisnation.org · MNO head office
  Suite 1100 – 66 Slater St, Ottawa K1P 5H1 · 613-798-1488.
  **Δ address correction:** `02_..._verify_B.md` A4 recorded L6W **4N6** from a third-party healthline
  listing; MNO's own contact page gives L6W **3R6** for the office and MNO's own council-contacts page
  gives L6W **4N6** for the Credit River Métis Council at the same street address. Both postal codes are
  in play at 350 Rutherford Rd S — do not silently pick one.
- **Currency evidence:** programme page lastmod **2025-10-22**; site footer **"© 2026 Métis Nation of
  Ontario"**; the council-contacts page carries lastmod **2026-07-06**.
- **Confidence: MEDIUM-HIGH** on the programme existing and being disability-gated (MNO's own page, dated);
  **MEDIUM** on Peel delivery — the Brampton office is MNO's own published office but the page does not
  name it as an Employment & Training delivery point.
- **Modality + provenance:** brief's "check the Métis" thread → metisnation.org `page-sitemap.xml`
  (331 URLs, depth 1) → programme page (depth 2) → contact-us office list (depth 2).
  **This is Δ NEW — `02_..._verify_B.md` had only the Community Wellness Workers Program at MNO Brampton.**

### Credit River Métis Council (CRMC) — MNO community council for Peel / Halton
- **What it is:** The MNO chartered community council whose territory covers Halton and Peel — the local
  citizen-facing Métis body through which MNO programming (including the Disabilities Support Program
  above) reaches Peel Métis families.
- **Who runs it:** Métis Nation of Ontario — community-council tier; volunteer council with an elected
  president.
- **Catchment (source's words):** Heritage Mississauga's Indigenous Organizations page describes it as a
  *"not-for-profit council of volunteers, who support citizens, plan events, and host council meetings"*
  for Métis in the **Halton and Peel** regions. MNO's own council-contacts page lists it at the Brampton
  address, i.e. the Peel office.
- **Disability hook:** **NO-ELIGIBILITY-PROSE** at council level. The council is the ROUTE, not the benefit.
  Carry it as routing knowledge attached to the MNO programmes, not as its own disability row.
- **Ages:** not published. **Cost:** not published.
- **How to apply:** crmc@metisnation.org, or the MNO Brampton office.
- **URLs:** https://www.metisnation.org/community-councils/council-contacts/ — **LOADED-OK**
  (sitemap lastmod **2026-07-06**) · https://heritagemississauga.com/indigenous-organizations/ —
  **LOADED-OK** · http://www.creditrivermetiscouncil.ca — **NOT LOADED** (not probed; out of budget)
- **Contact (verbatim from MNO's council-contacts page):** *"Credit River Métis Council — Debra Keaney,
  President — 350 Rutherford Road South, Unit 305, Plaza 2, Brampton, ON, L6W 4N6 — Email:
  crmc@metisnation.org"*; the page also links the council's Community Charter and Electoral Code.
- **Currency evidence:** MNO's council-contacts page carries **lastmod 2026-07-06** and names a sitting
  president. Δ this upgrades the council from a third-party mention to an own-source, dated entry.
- **Confidence: HIGH** on existence, Peel catchment and contact; **N/A** as a disability row (no hook).
- **Modality + provenance:** Heritage Mississauga Indigenous Organizations list (depth 1) → MNO
  council-contacts (depth 2).

### CFGT — Accès aux logements spécialisés (French-language supportive-housing navigation)
- **What it is:** French-language navigation and warm referral into supervised, safe and subsidised housing
  for people with "complex needs", with bilingual collaborative case management.
- **Who runs it:** CFGT (charity). "Accès au logement" is listed as an available service at **both** the
  Mississauga and the Brampton offices.
- **Catchment (source's words):** *"Êtes-vous en situation de vulnérabilité qui affecte votre accès au
  logement tel que décrit dans cette section et vous êtes dans le **Grand Toronto**?"* — and its companion
  page defines that term: *"le Grand Toronto, à savoir Toronto, York, **Peel**, Halton, Scarborough et
  Durham"*.
- **Disability hook (quote):** *"Qu'est-ce ce qui compte comme besoins complexes? Les défis additionnels
  considérés comprennent: la santé mentale, la violence entre partenaires intimes, la traite humaine ou
  l'exploitation, l'âge avancée, le VIH-SIDA, Maladie grâce [sic] avancée ou besoins de soins palliatifs
  (de fin de vie)."*
  **SCOPE VERDICT:** "la santé mentale" is named with **no functional-impairment threshold**, so under the
  ruling it does not clear the SMI bar on its own; HIV/AIDS and advanced-illness/palliative need are the
  parts that survive. **Disability-RELEVANT, borderline as a standalone row** — recommend carrying as
  francophone routing knowledge on the CFGT entity rather than authoring a separate row.
- **Ages:** not published.
- **Cost / value:** free; the page adds *"le soutien financier et cas de besoin (des critères et des
  conditions s'appliquent)"* — criteria not published.
- **How to apply:** online "Demander des services" form, or **logement@centrefranco.org**.
- **URLs:** https://www.centrefranco.org/accès-au-logements-spécialisés — LOADED-OK ·
  https://www.centrefranco.org/informations-generales — LOADED-OK (the "Grand Toronto = …Peel…" definition)
- **Contact:** logement@centrefranco.org · 416-922-2672 · Peel office as above.
- **Currency evidence:** same 2026-08-13 pages-sitemap lastmod; footer © 2025.
- **Confidence: MEDIUM** — catchment and service stated at source; the disability gate is soft.
- **Modality + provenance:** `pages-sitemap.xml` (depth 2) → page (depth 3).

---

## THE CENTRAL NEGATIVE FINDING (state this plainly to the caller)

**There is no francophone-specific disability provider in Peel Region, and no Indigenous-specific
disability provider in Peel other than The Indigenous Network's Lifelong Care Program.**

Method for the francophone half — this is a **taxonomy-driven enumeration, not a keyword search.**
I enumerated **all 299 subject headings A–Z** in the Peel French Language Services Directory
(`browsebysubj.asp?Let=A…Z`), selected every disability-relevant node, and pulled each node's **full,
unpaginated** result list (`bresults.asp?SubjID=<id>`), plus the three language quick lists
(`bresults.asp?GHType=AG&GHID=296|298|295`). Nodes swept: Assistive devices (139), Autism (152), Blindness
(228), Caregiver relief (325), Day programs (558), Deafness (561), Developmental disabilities (587),
Disabilities (601), Disability benefits (602), Dual diagnosis disabilities (654), Impaired hearing (1123),
Impaired vision (1124), Learning disabilities (1251), Mental health (1375), Mental health services (1378),
Mobility aids (1394), Mobility services (1395), Occupational therapy (1492), Physical disabilities (1612),
Physical rehabilitation (1614), Respite care (1827), Sign language courses (1953), Sign language
interpretation (1954), Speech disorders (2015), Speech therapy (2016), Speech therapy services (2404),
Supportive housing (2373), Vision aids (2234), Vocational rehabilitation (2241).

**The complete universe of disability entities in Peel's French-language directory is:** Canadian Hearing
Services Mississauga · CNIB Halton/Peel · ErinoakKids · Autism Ontario · Brampton Caledon Community Living ·
CDRCP / Special Needs Information Peel · Community Living Mississauga · EveryMind (6 records) ·
Kids Pathways Peel · Peel DSB · Dufferin-Peel CDSB · Peel Respite Services · Trillium Health Partners Peel
Behavioural Services · CMHA Peel Dufferin (6 records) · CAMH · Distress Centres of Greater Toronto ·
Ontario Health atHome Brampton · the two ODSP offices · MCCSS Central West + SSAH · Mississauga Community
Legal Services · Camp Tournesol · Cawthra Gardens · Sheridan Villa · WellFort/Bramalea CHC · Veterans
Affairs Mississauga. **Every one of them is a mainstream (non-francophone) body.** The francophone axis in
Peel disability is therefore a *language-capacity* question layered on mainstream providers, not a separate
service system.

**The directory's own three-tier language classification is the useful artefact** (it is published, and it
is Peel-specific):
- **"Full services in French" (GHID 296, 66 records)** — of these, the disability-relevant ones are
  **Autism Ontario · ErinoakKids-adjacent none · Infant and Child Development Services Peel · SSAH ·
  MCCSS Central West · the two ODSP offices · Conseil scolaire Viamonde (Peel schools) · Conseil scolaire
  catholique MonAvenir (Peel schools) · Centre Francophone de Toronto SAJ**.
- **"Some French language services available" (GHID 298, 36 records)** — includes **CMHA Peel Dufferin
  (ACTT, Supported Housing, McEvenue Home Works, Outreach, Recovery West, Mental Health & Justice) ·
  EveryMind (all streams) · Brampton Caledon Community Living · Community Living Mississauga · CDRCP/SNIP ·
  Kids Pathways Peel · THP Peel Behavioural Services · Ontario Health atHome Brampton · Peel DSB ·
  Dufferin-Peel CDSB · Mississauga Community Legal Services**.
- **"Interpretive service only" (GHID 295, 14 records)** — includes **ErinoakKids · CNIB Halton/Peel ·
  Canadian Hearing Services Mississauga · Peel Respite Services · Peel CAS · Trillium Health Partners
  (Mississauga Hospital & Credit Valley) · William Osler Brampton Civic**.
This is directly caregiver-useful: it tells a francophone family which Peel door actually answers in French.

---

## LEADS TESTED AND REJECTED / CLOSED
*(Each of these is a place a later sweep would otherwise re-spend on.)*

- **The Indigenous Network — Wasa-Nabin (youth 13–18).** Δ closes `02_..._verify_B.md` A1c ("not yet
  fetched"). FETCHED https://theindigenousnetwork.com/programs-services/wasa-nabin-program/ — LOADED-OK.
  Supports listed: *social skills · youth in care · nutrition · fitness · education · justice · violence
  prevention*; mission *"promote cultural identity, self-esteem, educational values and career goals"*.
  **No mention of disability, special needs or mental health. NO-ELIGIBILITY-PROSE. VERDICT: OUT** as a
  disability row — unlike its sibling Akwe:go, which does name "work with children with disabilities".
- **The Indigenous Network — Indigenous Wholistic Mental Wellness.** Independently re-fetched; confirms the
  earlier verdict. General mental/emotional/spiritual wellness, elders, sweat ceremonies, sharing circles,
  case management, holistic nutritionist. **NO-ELIGIBILITY-PROSE**, no functional-impairment threshold.
  **VERDICT: OUT** under the SMI ruling.
- **The Indigenous Network — address in the brief is STALE. Δ CORRECTION.** The brief gives *75 Watline
  Avenue Unit #103, Mississauga L4Z 3E5*. Three current sources give **208 Britannia Rd E, Unit 1,
  Mississauga ON L4Z 1S6**: the org's `/contact-us/`, its `/programs-services/lifelong-care-program/`, and
  the **OFIFC** friendship-centre directory. **Root cause found:** 75 Watline Ave Unit #103 is the address
  of **CDRCP** (Child Development Resource Connection Peel) — it appears in the footer of every record in
  the Peel directory, which is almost certainly where the mis-attribution came from. Correct current
  contacts: 905-712-4726 · fax 905-712-9803 · info@theindigenousnetwork.com (OFIFC still lists a legacy
  pan.info@icloud.com). Also: `theindigenousnetwork.com/page-sitemap.xml` LOADED-OK — 28 pages, lastmod
  2025-09-26 → **2025-10-29**.
- **Region of Peel (peelregion.ca) — NO Indigenous-specific and NO francophone service page.**
  Method: full URL enumeration, not keyword search — `sitemap.xml` → `?page=1` + `?page=2` =
  **3,351 URLs**, sitemap lastmod **2026-08-19**. Grep for `indigen|aborig|first-nation|metis|french|franco`
  returns **seven URLs, all press releases** (PAMA exhibitions; National Day for Truth and Reconciliation
  *service hours*). **No service, no programme, no stream.** Caveat: URL-level enumeration cannot see a
  stream that has no page of its own.
- **CMHA Peel Dufferin — NO Indigenous and NO francophone stream at URL level.** Method: `sitemap.xml` →
  `program-sitemap.xml` + `page-sitemap.xml` = **110 URLs**; grep for
  `indigen|aborig|native|french|franco|first-nation|metis` returns **zero**. Same URL-level caveat.
  (Note this does not contradict the directory's "some French available" classification — that is a
  language-capacity flag, not a programme.)
- **MNO Community Support Services Program — NOT delivered in Peel.** The MNO programme closest in shape to
  the Indigenous Network's Lifelong Care (friendly visits, medical transportation, caregiver support,
  respite referral, chronically/terminally ill focus) is published as running in **15 named communities:
  Fort Frances, Kenora, Dryden, Thunder Bay, Sault Ste. Marie, Sudbury, Timmins, North Bay, Ottawa,
  Bancroft, Midland, Toronto, Thorold, Windsor, Kingston, Kitchener** — **Brampton/Peel is not among them**
  (nearest is Toronto). Source: https://www.metisnation.org/programs-and-services/healing-wellness/community-support-services-program/
  — LOADED-OK. Supervisor Caitlyn Morris, 437-449-3112, caitlynm@metisnation.org.
  **This is a verified absence by named-list method, not by a failed search.**
- **Collège Boréal, Peel campus — NO disability-specific employment stream published.** Δ closes the open
  item. Method: `sitemap.xml` → `service-sitemap.xml` (**48 service URLs, full enumeration**) and
  `emplacement-sitemap.xml`. https://collegeboreal.ca/emplacement/peel/ — LOADED-OK — lists exactly two
  service lines: *"Services et programmes en immigration"* and *"Services d'employabilité"*. Address
  confirmed at source: **"Sussex Centre, bureau 300, 50, rue Burnhamthorpe West, Mississauga ON L5B 3C2"**,
  1-800-361-6673, liaison@collegeboreal.ca (note: the brief's 905-306-1562 is not published on this page;
  the pattern `-1562` matches Sudbury's 705-560-1562). Footer **"©2026 Collège Boréal"**.
  The employability landing page https://collegeboreal.ca/service/services-demployabilite/ — LOADED-OK —
  names six of its *"treize emplacements"* and Peel is not among the six.
- **Collège Boréal — Service d'accessibilité: real eligibility prose, but OUT for Peel.** LOADED-OK at
  https://collegeboreal.ca/service/service-daccessibilite/. It carries a genuine functional bar —
  *"Vous avez la responsabilité de fournir la documentation officielle confirmant les **limitations
  fonctionnelles** reliées à vos besoins particuliers… La documentation doit provenir d'un professionnel
  autorisé"* — covering *trouble d'apprentissage · TDA · condition psychologique/santé mentale · condition
  médicale · limitation physique · **traumatisme crânien (ABI)** · trouble du spectre de l'autisme · trouble
  du langage · trouble auditif ou visuel*; 705-560-6673 x2020, servicedaccessibilite@collegeboreal.ca.
  **But** it is a service to *enrolled students of a campus*, and the Peel site offers no postsecondary
  programmes. **VERDICT: OUT for Peel** — relevant only to a Peel resident enrolling at Boréal
  elsewhere/online. (This is exactly the trap the brief warned about, inverted: a real hook, wrong place.)
- **Centre de services de santé de Peel et Halton (CSSPH) — WEB PRESENCE DEFUNCT.** Δ closes
  `02_..._verify_B.md`'s "live CHC or planning body?" open item, partially. Method: (1) **DNS** —
  `csante-peel-halton.com` and `cliquezsante.ca` both **NXDOMAIN** (`getaddrinfo ENOTFOUND`); (2) **Wayback
  CDX** (`http://web.archive.org/cdx/search/cdx?url=csante-peel-halton.com*&output=json&limit=-5`) — last
  captures **2021**, and by then the host was serving junk pages (`weak_overcome.php`,
  `without_difficulty.php`), i.e. the domain had already been lost/parked; `cliquezsante.ca` last real
  capture 2019 then 403. Its last published address was **75 Watline Ave, Suite 116, Mississauga** —
  *the same building as CDRCP*, which is a second reason to be careful with that address.
  **VERDICT: do not carry as a live service.** **NOT a verified absence of the corporation** — only of its
  web presence; incorporation status not checked. The practical francophone-health answer for Peel is the
  CFGT Peel offices + EveryMind as the CYMH FLS provider (already carried).
  *(Note: archive.org itself was intermittently returning "Temporarily Offline" during this run; the CDX
  API answered on retry.)*
- **Réseau franco-santé du Sud de l'Ontario (RFSSO, francosantesud.ca) — a PLANNING ENTITY, not a service,
  and it publishes no provider directory.** Method: `sitemap.xml` → `sitemap-post-type-page.xml`
  (**26 URLs, full enumeration**) + `sitemap-post-type-project.xml` (**14 URLs**). Its projects are
  *appui aux décideurs · stratégie ressources humaines en santé · accès-équité · planification et
  prestation des soins de longue durée en français · communauté accueillante · santé-immigration
  francophone · franco-santé*. **No disability project.** Its `/ressources/` page is a link list of
  province-wide bodies (AFO, Commissariat aux services en français, Médecins francophones du Canada,
  Ministère des Affaires francophones, Savoir-santé, Vieillissement optimal) — **no Peel provider list**.
  **VERDICT: routing/planning knowledge only.** Δ closes the "Entité de planification" open item.
  (`reseaufransante.ca` — NXDOMAIN; the live domain is `francosantesud.ca`.)
- **portailfranco.ca — catchment claim CONFIRMED, but no disability content.** LOADED-OK. It is the
  *Réseau régional Meilleur Départ du Centre-Ouest* prenatal/early-years portal; it states its region as
  **"Peel, Halton, Dufferin, Wellington et Waterloo"**, confirming the brief. Every outbound link is
  prenatal education / healthy-baby / optimal-aging / dementia wayfinding / community radio. **No
  disability-specific service.** It hosts the **Comité francophone familles de Peel**, which is
  **login-gated** — see BROWSER-NEEDED #3.
- **Heritage Mississauga Indigenous Organizations list — walked in full (4 entries).** LOADED-OK.
  **Credit River Metis Council** (carried above) · **Mississaugas of the New Credit First Nation**
  (mncfn.ca — located in **Haldimand County**; no Peel-resident-catchment programme surfaced → OUT per the
  brief's own ruling) · **Peel Aboriginal Network** (= The Indigenous Network, already carried; the list
  still uses the **old name** and the dead URL `www.peelaboriginalnetwork.com`) · **Six Nations of the
  Grand River** (near Brantford → OUT). **No new Peel disability-relevant Indigenous body on this list.**
- **Camp Tournesol (CDR0320) — OUT.** Appears in the Peel French directory's "Full services in French" and
  under Day programs. But: Service Level **"(60) Commercial"** (a private business — excluded by scope),
  fees *"$310 plus HST"*, ages 4–14, and **no disability or special-needs hook anywhere in the record**.
  Record stale: *Last Full Update 10 Jan 2020*.
- **French-language school boards (Conseil scolaire Viamonde, CSC MonAvenir) — DO NOT DUPLICATE.**
  Both appear in the Peel French directory's "Full services in French" list with Peel Region schools, and
  Viamonde's `services/enfance-en-difficulte` page (LOADED-OK) names a *Comité consultatif pour les élèves
  ayant des besoins particuliers* and a **Plan annuel 2026-2027**. **But `04_sub_schoolboards.md` already
  carries both boards' CCÉS, Viamonde's 2026-2027 Plan annuel PDF and the Guide des parents.** Recorded here
  only so the francophone axis is not later reported as having missed them.
- **ACFO Peel-Dufferin-Halton — NOT REACHED.** `acfopdh.ca` → NXDOMAIN. Not re-searched (budget). A
  francophone advocacy association is unlikely to carry a disability programme, but this is a **lead left
  open**, not a verified absence.
- **Oasis Centre des femmes (Brampton Office, CWL0991) — NOT PROBED at own source.** It appears in the Peel
  French directory's "Full services in French" list. Francophone women's anti-violence service; no
  disability subject node returned it in the full taxonomy sweep above, which is meaningful evidence that
  the directory does not classify it as disability-relevant. **Lead left open, low expected value.**
- **Le Cercle de l'amitié (CDR0871) / Garderie Du Cercle de l'Amitié Brampton (MAL0127) — no hook.**
  Peel's francophone sociocultural/recreation association ("activités socioculturelles, sportives et
  récréatives en français, tous âges"). Did not appear under any disability subject node. **OUT.**

---

## HUNT RECORD

### The snowball tree
- **Anchor A (Indigenous):** The Indigenous Network / Peel Aboriginal Network.
  - d1 `theindigenousnetwork.com/sitemap.xml` → d2 `page-sitemap.xml` (**28 URLs, complete**) →
    d3 individual programme pages (lifelong-care, indigenous-mental-wellness, wasa-nabin,
    programmes index, contact-us, who-we-are).
  - d1 `ofifc.org/friendship-centre/the-indigenous-network/` → address + programme list + the treaty-territory
    catchment sentence.
  - d1 `heritagemississauga.com/indigenous-organizations/` → **Credit River Métis Council** (new) →
    d2 `metisnation.org/community-councils/council-contacts/` → president + address + charter links.
  - d1 `metisnation.org/sitemap.xml` → d2 `page-sitemap.xml` (**331 URLs, complete**) → **Métis Disabilities
    Support Program** (new), Community Support Services Program (negative), Community Wellness Worker
    Program, contact-us office list.
- **Anchor B (Francophone):** the Peel French Language Services Directory (`peel-francais.cioc.ca`, a CIOC
  instance run by CDRCP).
  - d1 homepage raw HTML → discovered the real query surfaces: `bresults.asp?SubjID=<n>` (taxonomy) and
    `bresults.asp?GHType=AG&GHID=<n>` (quick lists). **The `tresults.asp?TC=` pattern named in the brief is
    NOT what this instance uses** — recording that so the next agent doesn't lose a call to it.
  - d1 `browsebysubj.asp?Let=A…Z` → **299 subject headings, complete A–Z enumeration** → 29 disability nodes
    → d2 each node's full unpaginated result list.
  - d1 quick lists GHID **296** (66 records), **298** (36), **295** (14) — all three pulled complete.
  - d2 record pages MHL0162 (Canadian Hearing Services), CDR0889 (Autism Ontario), CDR0874 (CFGT SAJ),
    CDR0320 (Camp Tournesol) → d3 own-source sites (`chs.ca` via jina, `centrefranco.org`).
  - Directory header links → `portailfranco.ca`, `snipeel.ca`, `peel.cioc.ca`, `peelchildcare.cioc.ca`,
    `peelfamilyconnect.cioc.ca`, `thehealthline.ca`, **Comité francophone familles de Peel** (gated).
  - d1 `centrefranco.org/sitemap.xml` → d2 `pages-sitemap.xml` (**96 URLs, complete**) → d3
    `aide-au-revenu`, `droit-de-la-personne`, `accès-au-logements-spécialisés`, `informations-generales`,
    `nous-joindre`, `qui-nous-sommes`, `intégration-garderies`, `developpement-nourrisson`,
    `santé-mentale-adultes`.
  - d1 `collegeboreal.ca/sitemap.xml` → d2 `service-sitemap.xml` (48) + `emplacement-sitemap.xml` +
    `page-sitemap.xml` → d3 `emplacement/peel/`, `service/services-demployabilite/`,
    `service/service-daccessibilite/`, `a-propos/carte-de-nos-campus/`.
  - d1 `francosantesud.ca/sitemap.xml` → d2 page + project sitemaps (26 + 14, complete) → d3 `/ressources/`.

### Sources that returned NOTHING useful (empties, recorded on purpose)
- `portailfranco.ca` — real, on-catchment, zero disability content.
- `francosantesud.ca` — real, on-catchment, planning body, zero services and zero provider directory.
- `peelregion.ca` (3,351 URLs) — zero Indigenous or francophone service pages.
- `cmhapeeldufferin.ca` (110 URLs) — zero Indigenous or francophone stream.
- `csante-peel-halton.com`, `cliquezsante.ca`, `reseaufransante.ca`, `acfopdh.ca` — all NXDOMAIN.
- `everymind.ca/sitemap.xml`, `erinoakkids.ca/sitemap.xml` — returned **empty**; not pursued (both agencies
  are already carried by other modalities).
- CFGT `intégration-garderies` (special-needs childcare resource consultation) — **explicitly Toronto-only**:
  *"aider à l'inclusion des enfants de 0-12 ans, ayant des besoins spéciaux dans les services de garde de
  **la ville de Toronto**"*. A genuinely tempting francophone × disability programme that **does not serve
  Peel** — worth recording so nobody carries it as a Peel row.
- CFGT `developpement-nourrisson` (PDNE, 0–4 early intervention, real hook: *"ayant besoin d'accompagnement
  au niveau du développement global… ou étant à risque de développer les retards de développement"*) —
  but **the Peel offices do not list Enfance et famille among their services** (Mississauga: aide juridique,
  nouveaux arrivants, emploi, logement; Brampton: nouveaux arrivants, logement). **Not a Peel service.**

### Blocks encountered and workarounds
| Block | Workaround | Result |
|---|---|---|
| `chs.ca/locations`, `/contact` → **403** | `https://r.jina.ai/https://www.chs.ca/…` | LOADED-OK; clinic list recovered |
| `centrefranco.org/` homepage truncated by fetch tool | raw `curl` + local HTML→text | full page recovered |
| `csviamonde.ca/services/enfance-en-difficulte` empty to raw curl (JS/TYPO3) | WebFetch | LOADED-OK |
| `csante-peel-halton.com` NXDOMAIN | Wayback **CDX API** | dated the disappearance to ≤2021 |
| archive.org intermittently "Temporarily Offline" | retry | CDX answered |
| `metisnation.org/programs-and-services/healing-and-wellness/` **404** | `page-sitemap.xml` enumeration | real path is `/healing-wellness/` |
| `collegeboreal.ca/services-demploi` **404** | `service-sitemap.xml` enumeration | real path found |
| `centrefranco.org/contact` **404** | `pages-sitemap.xml` enumeration | real path `/nous-joindre` |
| `portailfranco.ca/comite-francophone-familles-de-peel` login-gated | none available | → BROWSER-NEEDED #3 |
| CIOC "keyword search caps results" trap | never used keyword search; drove taxonomy + quick lists | complete enumerations |

### Verified absences (with method)
1. **No francophone-specific disability provider in Peel.** Method: complete A–Z taxonomy enumeration
   (299 headings) of the Peel French Language Services Directory + all three language quick lists, all
   pulled unpaginated. Every disability entity returned is a mainstream body. *Source: CDRCP's own Peel
   French Language Services Directory.*
2. **No Indigenous-specific disability programme in Peel other than Lifelong Care.** Method: complete
   programme enumeration of The Indigenous Network (28-URL sitemap, every programme page classified);
   complete 331-URL enumeration of metisnation.org; full walk of Heritage Mississauga's Indigenous
   Organizations list; complete 3,351-URL enumeration of peelregion.ca.
3. **MNO Community Support Services does not run in Peel.** Method: the programme's own published list of
   15 delivery communities (a named list, not a search).
4. **No Indigenous or francophone stream at CMHA Peel Dufferin (URL level).** Method: 110-URL sitemap
   enumeration. *Caveat stated: URL-level enumeration cannot see an unpaged stream.*
5. **CSSPH web presence is dead.** Method: DNS NXDOMAIN on two domains + Wayback CDX dating.
   *Explicitly NOT a verified absence of the corporation.*

### Not verified absences (leads left open — do not report these as "checked")
- ACFO Peel-Dufferin-Halton (domain guess failed; not re-searched).
- Oasis Centre des femmes, Brampton (own site not probed).
- `creditrivermetiscouncil.ca` (own site not probed).
- Whether MNO Brampton hosts an Employment & Training worker who can take a Disabilities Support Program
  application.
- Whether Autism Ontario's Peel/Central West family support is actually available in French.
- IPHCC provider map (BROWSER-NEEDED #1).

### Tool-call count
**58** (WebFetch 21 · WebSearch 4 · Bash/curl 30 · Write 3). WebSearch was deliberately held to 4 of the
~30 allowed, because every enumeration above was obtained by direct URL probing and sitemap/taxonomy
walking instead.

**I ran out of search: no.**
