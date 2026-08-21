# 06_snowball — SUB-FINDER: SEAC member-association rosters (London + Middlesex)

STATUS: **COMPLETE** (2026-08-21). Written early per the brief and re-saved five times during the run.
All three deliverables done: four rosters · four transition/special-education plans · the extra roster surfaces.
Agent: **Opus (claude-opus-5)**, sub-finder of modality 06_snowball. Spawned NO sub-agents.
Area: City of London + Middlesex County's eight lower-tier municipalities (Adelaide-Metcalfe,
Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex, Southwest Middlesex,
Strathroy-Caradoc, Thames Centre).
Dedup baseline: all 19 files in `notes/w1_pool/london/findings/` heading-indexed before any
fetch (`grep -h '^#\{2,4\} ' *.md`). Only NEW candidates are written up here.

---

# PART 1 — THE FOUR SEAC ROSTERS

## ROSTER 1 of 4 — THAMES VALLEY DISTRICT SCHOOL BOARD (TVDSB) — ✅ ESTABLISHED IN FULL

**How:** `robots.txt` → `sitemap-xml/` (6,702 URLs, LOADED-OK, 1.47 MB) →
`/programs/special-education/special-education-advisory-committee/` (LOADED-OK, 100,817 bytes) →
three linked PDFs on the board's govstack CDN. **Zero WebSearch calls spent on this board.**

TVDSB is the board for **all nine municipalities in this area** — its own eligibility clause
states a member must be *"a resident of Elgin County, Oxford County, Middlesex County or the
City of London."* (SEAC Handbook p.5, LOADED-OK.)

### The by-law rule that makes this roster a directory
> "An eligible association is defined as 'an association or organization of parents that operates
> **locally within the area of jurisdiction of a board**' … incorporated and operates throughout
> Ontario to further the interests and well-being of one or more groups of exceptional children
> or adults." — SEAC Handbook, pp.5–6

Membership = max **12** local-association reps + alternates, **3** trustees, First Nations reps,
plus board-appointed members-at-large. SEAC meets **at least ten times per school year**, open to
the public, at **TVDSB Education Centre, 1250 Dundas Street, London**.

### THE ROSTER, verbatim from the SEAC Handbook (as amended March 2021), pp.7–9
`https://media-002-ca.cdn.govstack.com/tvdsb-014-ca/media/kw3penle/seac-handbook-as-amended-march-2021-complete.pdf` — **LOADED-OK** (372,935 bytes, 14 pp, pypdf)

**Reg. 464/97 s.2 LOCAL ASSOCIATIONS (max 12):**
| Association | Address / contact as published | Status for this sweep |
|---|---|---|
| Association for Bright Children (ABC Ontario) | www.abcontario.ca · Beth Mai, President **London Chapter**, president.abclondon@gmail.com | ❌ REJECT — giftedness, see §R1 |
| Autism Ontario | **1340 Dundas Street East, London N5W 3B6** · (519) 433-3390 · london@autismontario.com | already worked (04_provlocal: "London chapter no longer exists as a chapter") |
| Community Living London | 190 Adelaide Street South, London N5Z 3L1 · (519) 686-3000 · cll.on.ca | CARRIED in-sweep — but **7 NEW child programs** surfaced, see §C1 |
| Easter Seals Ontario | **London Office: 2265 Oxford St. W., Unit 1, London N6K 4P1** · 519-432-9669 · 1-888-278-7797 | already in findings (04_provlocal) |
| **Epilepsy Support Centre** | **690 Hale Street, London N5W 1H4** · (519) 433-4073 · epilepsysupport.ca · also jayme@**epilepsyswo.ca** | ⭐ **NEW — see §C2** |
| **LDA London (Learning Disabilities Association London Region)** | **303 Richmond Street, Unit 205, London N6B 2H8** · (519) 438-6213 · ldalondon.ca · ed@ldalondon.ca · supportgroup@ldalondon.ca | ⭐ **NEW — see §C3** |
| Ontario Parents Advocating for Children with Cancer (OPACC) | 705-828-7965 · info@opacc.org · opacc.org | see §C4 |
| Vanier Children's Services | 871 Trafalgar Street, London N5Z 1E6 · (519) 433-3101 | carried — but **3 NEW sub-programs**, see §C5 |
| **VOICE for the Deaf and Hard of Hearing** | admin@voicefordeafkids.com · voicefordeafkids.com · reps Michele Barbeau (mbarbeau@**uwo.ca**), Natalie Davison | ⭐ **NEW — see §C6** |

**Section 2 ORGANISATIONS — MEMBER AT LARGE:**
| Body | Contact as published | Status |
|---|---|---|
| CAS of London & Middlesex | P.O. Box 7010, 1680 Oxford St., London N5Y 5R8 · (519) 455-9000 | out of scope (child protection, no disability hook) — one line, §X |
| Community Services Coordination Network (CSCN) | cscn.on.ca | carried |
| **Fetal Alcohol Spectrum Disorder Network** | **fasdelmo@gmail.com · fasdelmo.wordpress.com** ("ELMO" = **E**lgin **L**ondon **M**iddlesex **O**xford) | ⭐ **NEW — see §C7** |
| **London Autism Developmental Disabilities Support Group** | Suzanne Young, suzanne_young1@hotmail.com | ⭐ NEW lead — see §C8 |
| TVCC | 779 Baseline Road East, London N6C 5Y6 · (519) 685-8700 | carried |
| Thames Valley Council of Home & School Associations | tvchsa.com | out of scope (not disability-specific) |

**First Nations representatives:** Chippewas of the Thames First Nation (cottfn.com) ·
Munsee-Delaware Nation (munsee.ca) — **both inside Middlesex County**; see §C9.

### Currency of the roster
⚠ The handbook is **"as amended March 2021"** — STRONG for the association set, **WEAK for
currency of the named individuals**. The board's live SEAC page (LOADED-OK, fetched 2026-08-21)
independently dates the committee: *"The current membership term is **November 15, 2026 to
November 14, 2030**"* and the board is **now re-advertising**: *"Applications are now open for
community and association representatives."* Nomination form is a live MS Forms link. Contact for
nominations: **boardservices@tvdsb.ca**.

Also on the SEAC page (all LOADED-OK on the govstack CDN):
- SEAC Brochure — `…/media/kmwofmkp/seac_brochure-interactive.pdf` (769,671 bytes)
- **SEAC Community Partners Information** — `…/media/kdeouhuy/seac-community-partners-info.pdf`
  (334,691 bytes, 6 pp) — a per-agency one-pager pack: ABC Ontario, Community Living London,
  CSCN, TVCC, Vanier. **This is the document that yielded §C1 and §C5.**

---

# PART 2 — CANDIDATES

## §C2 ⭐ Epilepsy Support Centre / Epilepsy Southwestern Ontario
- **What it is:** the regional epilepsy agency for southwestern Ontario — counselling, school
  in-services, seizure-first-aid training and family support, seated on TVDSB's SEAC as a local
  association.
- **Who runs it:** independent registered charity (charity tier).
- **Which municipality/municipalities:** office in the **City of London**; SEAC seat is board-wide,
  so its catchment reaches all eight Middlesex municipalities — **to be pinned first-party below.**
- **Address as published:** **690 Hale Street, London, ON N5W 1H4**, **(519) 433-4073**;
  Executive Director named as Michelle Franklin.
- **URLs:** `https://epilepsysupport.ca` and `https://epilepsyswo.ca` — **status recorded in the
  own-site leg below.**
- **Modality + provenance:** TVDSB SEAC Handbook member table, p.8 (the snowball — it appears on
  no municipal or CMSM surface in this area's other five findings files).
- **Already carried?** `grep -i 'Epilepsy' data/local_resources.csv data/programs.csv` → **0 hits.** NEW.
- **Confidence:** medium pending own-site leg (below).

## §C3 ⭐ Learning Disabilities Association — London Region (LDA London)
- **What it is:** the London-region chapter of the Learning Disabilities Association of Ontario —
  parent support group, advocacy and navigation for LD/ADHD.
- **Address as published:** **303 Richmond Street, Unit 205, London, ON N6B 2H8**, **(519) 438-6213**;
  Executive Director contact `ed@ldalondon.ca`, support group `supportgroup@ldalondon.ca`.
- **URL:** `https://www.ldalondon.ca` — status in the own-site leg below.
- **⚠ Precedent in the repo:** the project already carries the Halton-Hamilton LDA under its new
  name — *"Centre for Diverse Learners … Formerly the Learning Disabilities Association of
  Halton-Hamilton"* (`data/local_resources.csv`). **So this class ships**; the London chapter is a
  sister body, not a duplicate. `grep -i 'ldalondon\|LDA London'` → **0 hits.** NEW.
- **Modality + provenance:** TVDSB SEAC Handbook member table, p.8.

## §C7 ⭐ FASD Network — "FASD ELMO" (Elgin · London · Middlesex · Oxford)
- **What it is:** a local Fetal Alcohol Spectrum Disorder network holding a SEAC member-at-large
  seat, run on a `wordpress.com` site and a gmail address — **exactly the kind of body that exists
  only on a bigger organisation's list.**
- **Which municipality/municipalities:** the acronym is the catchment — Elgin, **London**,
  **Middlesex**, Oxford.
- **URLs:** `https://fasdelmo.wordpress.com` · `fasdelmo@gmail.com` — status in the own-site leg.
- **⚠ Precedent:** the repo ships a Halton FASD collaborative and an FASD-informed camp, so the
  class is in scope. `grep -i 'fasdelmo'` → **0 hits.** NEW.
- **Modality + provenance:** TVDSB SEAC Handbook, p.9 (member-at-large table).

## §R1 ❌ REJECT (recorded, with the repo's own precedent quoted)
**Association for Bright Children (ABC Ontario), London Chapter** — president.abclondon@gmail.com.
The repo has already adjudicated this exact body for another area:
> "ABC Ontario is the Association for Bright Children, a GIFTEDNESS body with no York chapter —
> **giftedness is an Education Act exceptionality, not a disability, so it is a reject under the
> disability-relevance rule**" — `data/local_resources.csv`

⚠ **One difference a verifier should see before applying that precedent unchanged:** unlike York,
**London DOES have a chapter with a named president**, and the TVDSB partner one-pager describes
its population as *"Diverse needs, 2e, multi-E, complex needs i.e., **dual or multiple
exceptionalities and diagnoses** (including giftedness)"* — i.e. twice-exceptional children who DO
carry a disability. Still a reject on the same rule (no program, no funding, no service), but the
2e wording is the one thing that could reopen it.

---

## ROSTER 2 of 4 — LONDON DISTRICT CATHOLIC SCHOOL BOARD (LDCSB) — ✅ ESTABLISHED, AND CURRENT

### ⚠⚠ CORRECTION TO MY TASK BRIEF — LDCSB IS **NOT** JS-RENDERED
The brief warned that ldcsb.ca "returned nothing to curl or r.jina.ai in an earlier pass."
**Measured today: it is fully server-rendered.** `curl --compressed` on `https://www.ldcsb.ca/`
returned **32,838 bytes of real HTML with the complete mega-menu in the markup** — 100+ nav links,
no JS execution needed. Both sides quoted, per the correction rule:
- earlier pass's claim: "its own site is JS-rendered and returned nothing to curl or r.jina.ai"
- what the host returns today: `HTTP 200, 32838 bytes`, containing e.g.
  `/apps/pages/index.jsp?uREC_ID=1076477&type=d | Special Education`

**What probably caused the earlier miss:** `ldcsb.ca/robots.txt` and `ldcsb.ca/sitemap.xml` both
**404**, and `/sitemap` **403s** — so a sitemap-first agent gets three failures in a row and
concludes the site is closed. The 404 body leaks the platform:
`<!-- prod-cms-static-ca-v2026082101-002.edlio Apache (404) -->` → **Edlio / Scholantis**, whose
page tree is walkable from the home page's own nav. **No search budget was spent on this board.**

### THE ROSTER — first-party, from the LDCSB SEAC page (LOADED-OK, 28,313 bytes)
`https://www.ldcsb.ca/apps/pages/index.jsp?uREC_ID=1080359&type=d&pREC_ID=1361363`

> **SEAC Members — Local Association:**
> Dr. M. Bertoldi, **Association for Bright Children**, Chair
> N. Sasso Mitchell, **Autism Ontario - Western Region**
> D. Van Bakel, **Easter Seals London**
> J. Specht, **Learning Disabilities Association London**
> J. Bell, **TVCC**
> **School Board Representatives:** L. Steel (Trustee), J. Jevnikar (Trustee)

Meetings: *"usually held at 6 pm at the Catholic Education Centre … All meetings of the Special
Education Advisory Committee are open to the public."*
**Currency evidence, and it is excellent:** the page lists **ten dated 2026–27 meetings**
(Mon 14 Sep 2026 → Mon 7 Jun 2027), including *"Monday, September 28, 2026 (SEAC presentation to
the Board of Trustees)"*. This roster is CURRENT, unlike TVDSB's 2021 handbook.

### What LDCSB's roster adds over TVDSB's
1. **It independently corroborates LDA London and Easter Seals London** as live local associations
   — two boards, two documents, five years apart. That closes evidence test 1 for both.
2. ⚠ **A NAME CORRECTION worth carrying:** LDCSB names the autism body
   **"Autism Ontario - Western Region"**, not "Autism Ontario London". This is consistent with —
   and gives the successor name for — the finding already in `04_provlocal` that the **London
   chapter no longer exists as a chapter**. Both sides: TVDSB's 2021 handbook still carries
   *"Autism Ontario, 1340 Dundas Street East, London N5W 3B6, (519) 433-3390"*; LDCSB's current
   page carries *"Autism Ontario - Western Region"* with no address. **The London address is the
   stale side.**
3. ⚠ **LDCSB's SEAC has only FIVE local associations against TVDSB's twelve.** Not an absence —
   a smaller board — but it means **the TVDSB roster is the load-bearing one for this area.**

---

## §C10 ⭐⭐⭐ ROBARTS SCHOOL FOR THE DEAF — **A PROVINCIAL SCHOOL PHYSICALLY IN LONDON**
- **What it is:** one of Ontario's four Provincial Schools for the Deaf, **operated by the Ministry
  of Education**, located in London and serving **western Ontario**.
- **Who runs it:** Province of Ontario (Ministry of Education), Provincial and Demonstration
  Schools Branch — provincial-delivered-locally.
- **Which municipality:** **City of London** (the school site). Catchment is far wider.
- **Catchment, in the source's words:** *"Robarts School for the Deaf in London (**serving western
  Ontario**)"* — so **all nine municipalities in this area are inside it.**
- **Disability hook, quoted:** *"Provide education for students who are deaf or blind, or who have
  severe learning disabilities."* … *"Provide rich and supportive bilingual/bicultural educational
  environments … through American Sign Language (ASL) and English."*
- **Ages:** *"elementary and secondary school programs for deaf students from pre-school level to
  high school graduation."*
- **Cost / value:** Ministry-operated, no fee stated. **Two hidden benefits a family would not
  guess:** *"Provide **residential facilities five days per week** for those students who do not
  live within reasonable commuting distance from the school"* and *"**Transportation to Provincial
  Schools for students is provided by school boards.**"* For a Strathroy-Caradoc or North Middlesex
  family that is the whole difference between accessible and not.
- **How to apply:** ⚠ **NOT a parent application.** *"Admittance … is determined by the Provincial
  Schools Admission Committee in accordance with … Regulation 296 and an **IPRC recommendation as
  per PPM 1**"*, and *"All considerations for admission need to proceed through a process which
  begins with a **district school board personnel contacting resource services** at the
  Provincial/Demonstration School."* → **The route runs through the child's own school board, not
  direct.** This is exactly the kind of routing fact families get wrong.
- **URL:** LDCSB Special Education Plan and Report 2026-2027,
  `https://22.files.edl.io/fd72/07/07/26/152044-f7d4b1d4-613c-4210-8cc8-e98059a4235c.pdf` —
  **LOADED-OK** (1,506,671 bytes, 72 pp, extracted with pypdf), pp.45–47.
- **Currency evidence:** the plan is titled **2026-2027** and reports a dated headcount table —
  *"Number of students from the London District Catholic School Board attending the following
  Provincial Schools in **2026-27**: The Robarts School for the Deaf, London, Ontario — 0 students"*.
- **Confidence:** high for existence/catchment/route; **medium for the London site's current
  operating footprint** (LDCSB sends 0 students; own-site leg is an open item, see §OPEN).
- **Modality + provenance:** pure snowball — reached from LDCSB's SEAC page → its Special Education
  Plan. It appears in **none** of this area's other five modality files.
- **Already carried?** `grep -ic 'Robarts'` on both CSVs → **0 : 0.** NEW.

## §C11 ⭐⭐⭐ AMETHYST SCHOOL — **A PROVINCIAL DEMONSTRATION SCHOOL, IN LONDON, WITH LIVE ENROLMENT**
- **What it is:** Ontario's Provincial **Demonstration** School for students with **severe learning
  disabilities**, located in London.
- **Who runs it:** Ministry of Education (Provincial and Demonstration Schools Branch).
- **Which municipality:** **City of London.**
- **Disability hook, quoted:** *"Provincial/Demonstration Schools serve students who are blind,
  deafblind, low-vision, deaf, hard of hearing, or have a **severe learning disability**."*
- **Cost / value:** Ministry-operated; residential 5 days/week where commuting is unreasonable;
  board-provided transportation (same clauses as §C10).
- **How to apply:** same board-mediated route as §C10 — *"A Provincial/Demonstration School is a
  placement option in Ontario that occurs through discussion with school board personnel and
  parents."*
- **⚠ Currency evidence — this is the strong one:** *"**Amethyst School, London, Ontario — 9
  students**"* from LDCSB alone in **2026-27**. A dated, first-party, non-zero enrolment count is
  better currency evidence than any web page.
- **Independent corroboration (test 1):** **LDA London's own news feed** carries
  `…/blog/amethyst-demonstration-school-information-session-and-tour` — a local parent association
  running tours of it. Two unrelated sources.
- **Confidence:** **high.**
- **Already carried?** `grep -ic 'Amethyst'` → **0 : 0.** NEW. (Also 0 for "demonstration school",
  "Provincial School", "W. Ross Macdonald", "Sagonaska", "Ernest C. Drury" — **this project holds
  no Provincial/Demonstration School anywhere in Ontario.** That is a landscape-level gap this
  area's onboarding happens to surface.)

## §C12 ⭐ ROBARTS HOME VISITING PROGRAM (deaf infants and preschoolers) + the TVDSB Preschool Program
- **What it is:** an in-home service for deaf children **from the age of initial diagnosis**, run
  out of Robarts, handing over to a school-board preschool program.
- **Disability hook + ages, quoted verbatim:** *"Students who are deaf receive support from the
  **Robarts Home Visiting Program from the age of initial diagnosis**. The Home Visiting Program
  continues until students enter the **Pre-school Program offered by the Thames Valley District
  School Board**. When a child is of age to attend a school program, the pre-school teacher,
  speech/language pathologist or the parent may initiate transition planning."*
- **Why it matters:** it is a **0-to-4 disability service delivered at home** in this area, and
  **the parent can initiate** the next step — a rare parent-openable door in a board-mediated chain.
- **Source:** LDCSB Special Education Plan and Report 2026-2027, p.65 — LOADED-OK.
- **⚠ Not to be confused with** the Infant Hearing Program (Southwest Region, TVCC as lead agency)
  already written up in `04_provlocal_sub_children`. **Different body, different mechanism** — a
  verifier must not merge them. Repo grep: 0 hits for "Robarts".
- **Confidence:** medium — described only from the board's side; Robarts' own surface is an open item.

## §C13 ⭐ "PASSAGES" — the annual transition-to-adulthood information fair (TVDSB + LDCSB + TVCC)
- **What it is:** an annual evening event where **community agencies display** for students with
  special education needs and their caregivers, about services **"available to student during or
  after secondary school."**
- **Who runs it:** jointly — *"LDCSB Special Education team members participate in **Transition
  Collaborative Meetings held twice per year with the TVDSB and TVCC** to discuss and steer shared
  transition events … One example of a shared educational event is called **"Passages"**. At this
  annual late afternoon/evening event, students with special education needs and their caregivers
  are hosted at **TVDSB or LDCSB** to receive information about local community services … The
  format includes displays by community agencies and optional lectures."*
- **Which municipality:** hosted at a board site in the **City of London**; open to the boards'
  whole jurisdiction, i.e. **all nine municipalities**.
- **Independent corroboration:** LDA London's site carries
  `https://www.ldalondon.ca/blog/passages-transition-planning-information-fair` — a member
  association advertising it. **Two independent sources, one board and one charity.**
- **Why it is a candidate and not just colour:** the single highest-frequency caregiver question in
  this space is "what happens at 18?", and this is a **named, recurring, free, local answer** that
  appears on no municipal or 211-class surface.
- **Confidence:** medium — the mechanism and the hosts are first-party and dated to the 2026-27
  plan; **the next date is not published** (open item).
- **Already carried?** grep "Passages" → 0 hits in a transition sense. NEW.

## §C14 "Community-School Transitions" resource — Student Support Leadership Initiative
- **What it is:** a local cross-sector transition framework published in **two versions, a PARENT
  version and a SERVICE PROVIDER version**.
- **Quoted:** *"The Community-School Transitions resource, **parent version and service provider
  version**, developed by the **Student Support Leadership Initiative**, outlines our collective
  responsibility and commitment **in the London District community** to a consistent framework for
  transitions across school boards, agencies, health organizations and families."*
- **Status:** ⚠ **the document itself is not linked from the plan** — named but not hyperlinked.
  Recorded as a **named artifact to chase**, not a finished candidate. See §OPEN.

---

## §C1 Community Living London — SEVEN children's services the sweep has not written up
`04_provlocal` carries **Community Living London — Respite Services**. The TVDSB SEAC partner
one-pager (`seac-community-partners-info.pdf`, LOADED-OK) lists its **children's** menu verbatim,
and six of the seven are not in any findings file:
> "**CHILDREN'S SERVICES** • Augmentative Communication • Children's Respite • Family Support •
> Fee for Service • **Leisure Nights** • **Social Sexual Safety Awareness Classes** • **Snoezelen
> Room** • **Summer Leisure Program**"
- **Disability hook, quoted:** *"Community Living London provides supports to children, youth and
  adults who have a developmental disability [and] their families."*
- **Contact as published:** 190 Adelaide Street South, London N5Z 3L1 · **519-686-3000** · cll.on.ca
- **Why it matters:** *Leisure Nights*, *Summer Leisure Program* and the *Snoezelen Room* are
  **recreation/respite-adjacent offers for children with a developmental disability in London**, and
  the sweep currently records only the residential respite homes. `grep -i 'Snoezelen\|Leisure Night'`
  → **0 hits.** Flagged for a verifier to price and age-bound on cll.on.ca.
- **Confidence:** medium (named first-party by the board pack; not yet confirmed on cll.on.ca).

## §C5 Vanier Children's Mental Wellness — THREE named sub-programs not in the sweep
Same PDF, Vanier's own one-pager. The sweep carries Vanier as lead agency and its Talk-In clinics.
These three are named with **their own separate contact routes**, which is what makes them rows:
1. **SCIP — School Community Intervention Partnership.** Quoted: *"SCIP … is available for
   **children in grades 1-5**. It helps families with children who are struggling at home, school
   and / or in the community … **Your child's school team can make a referral.** Email:
   **information@scipinlondon.com**"* → ⚠ note the **separate domain, `scipinlondon.com`**, i.e. a
   partnership with its own identity. Repo grep 'SCIP' → 0.
2. ⭐ **HOPE — "Helping Other Parents Excel".** Quoted: *"HOPE (Helping Other Parents Excel) – is a
   **parent peer support model lead by parents with lived experiences**. We offer **advocacy, 1:1
   and group support, resource sharing**. Email: **cfortnum@vanier.com**"* → a **free local parent
   peer-advocacy service with a named staff contact**; this is the class of thing families ask for
   most and find least. Repo grep 'HOPE' as a program → 0.
3. **Tandem — 24/7 Intake & Crisis Line, 519.433.0334.** Quoted: *"**24/7 Intake & Crisis Line
   through Tandem** 519.433.0334"*. ⚠ **This is a DIFFERENT number from "Reach Out" (1-866-933-2023)
   already in the sweep** — a verifier must not collapse them. Repo grep 'Tandem' → 0.
- **Vanier catchment, quoted (useful and specific):** *"Vanier supports families who have a child
  (**0-14**) struggling with social, emotional, behavioural and mental health issues. Services are
  offered **in London and in rural Middlesex communities (Strathroy, Parkhill, Glencoe, Dorchester
  and Lucan)**. Most of our services are supported through provincial funding and are offered
  **at no cost to the family**."* → that names **Strathroy-Caradoc, North Middlesex, Southwest
  Middlesex, Thames Centre and Lucan Biddulph** — five of the eight, at municipality grain.


## ROSTER 3 of 4 — CONSEIL SCOLAIRE VIAMONDE (French public) — ✅ ESTABLISHED, AND IT IS THIN FOR THIS AREA
### ⚠ CORRECTION — Viamonde is NOT JS-only either
`csviamonde.ca/robots.txt` → **200**, `Allow: /`, and it names `sitemap.xml`, which is a real
sitemap index (TYPO3 CMS). `sitemap/pages/sitemap.xml` → **434 URLs, LOADED-OK.** No search spent.

The committee is called **CCÉS — Comité consultatif pour l'enfance en difficulté**.
`https://csviamonde.ca/gouvernance/calendrier-du-comite-enfance-en-difficulte` — **LOADED-OK**,
16,889 bytes — and it publishes **every agenda pack and every procès-verbal as a PDF**, ten
meetings 2025-26 (23 Sep 2025 → 9 Jun 2026, 17h30–18h30, MS Teams). Excellent currency.

### THE ROSTER, from the June 2026 pack (Rencontre no 10) — LOADED-OK, 18,870,751 bytes, 101 pp
> **Membres d'organismes:**
> Mme Manoushka Aimable, représentante du **Centre francophone du Grand Toronto** (co-présidente)
> M. Aliou Sene, représentant de l'organisme **CAMH**
> Mme Marguerite Schabas, représentante d'**Autism Ontario**
> Mme Nancy Komi, représentante de **Epilepsy Southwestern Ontario**
> Mme Joanne Bovine, représentante de **Contact Niagara**

**The honest reading:** Viamonde runs from Windsor to Niagara, so four of its five member
organisations are **out-of-area** (Toronto ×2, Niagara ×1, provincial ×1) and are **not**
candidates. **This roster contributes exactly one thing to London/Middlesex — and it is a big
one: it puts Epilepsy Southwestern Ontario on a THIRD board's committee** (see §C2). ESWO now has
TVDSB (2021) + Viamonde (2026) naming it, plus its own site: evidence test 1 closed twice over.

## ROSTER 4 of 4 — CONSEIL SCOLAIRE CATHOLIQUE PROVIDENCE — ✅ ESTABLISHED, AND ⚠ **IT IS NOT AN ASSOCIATION ROSTER**
Also **Edlio**, and also fully server-rendered (`cscprovidence.ca/sitemap.xml` → 200, 500 URLs).
Catchment, first-party: *"Le Csc Providence englobe les régions de Windsor-Essex, Chatham-Kent,
Lambton/Sarnia, **London-Middlesex-Elgin**, Woodstock/Oxford, Huron-Perth et Grey-Bruce."*

⚠ **The structural finding:** Providence's own Plan annuel says in terms that its CCÉS is built
from **parents and clinicians, not local associations**:
> *"**Les parents siégeant au comité consultatif sont parents d'élèves identifiés et non
> nécessairement affiliés à un organisme ou association.**"* — Plan annuel ÉS, p.123

So **the snowball does not fire here**, and that is a finding rather than a failure. Roster
(*Liste des membres 2025-2026*, p.123, LOADED-OK):
| Member | Body |
|---|---|
| Cathy Dufort-Gibbs, orthophoniste | Pathways Health Centre for Children – Lambton (out of area) |
| **Emily Powell**, Responsable des services de thérapie en milieu scolaire | **Thames Valley Children's Centre** (emily.powell@tvcc.on.ca) — in area, carried |
| Erica Robertson | Children Treatment Center Chatham-Kent (out of area) |
| Faten Khanafer | Children First (Windsor-Essex, out of area) |
| **Ginette Lamothe** | **FASDWorld** — see §C8b |
| Solange Mikanagu | Parent (no organisation) |
Plus trustees Pauline Morais (chair), Christine Brooks, Doris Sauvé and five board staff.
**Ten CCÉS meetings held in 2025-26**, dates published (24 Sep 2025 → 18 Jun 2026) — good currency.
Source: *Plan annuel ÉS* (published 2026-06-30),
`https://22.files.edl.io/6928/06/30/26/130037-f7f20a77-6173-4907-a748-bdfb11e8a8d9.pdf` —
**LOADED-OK**, 14,954,146 bytes, 130 pp, pypdf. Board address: 7515 promenade Forest Glade,
Windsor N8T 3P5 · (519) 948-9227 · **Bureau d'assistance aux élèves et aux familles: (855) 543-9912**.

### ⚠ A TRAP ON THIS SITE, recorded for the trap list
Providence's nav carries a link literally labelled **"Partenaires communautaires"**. It is **not a
partner list.** `…/index.jsp?uREC_ID=1122244&type=d` (LOADED-OK, 15,617 bytes) is a **sponsorship
application page** — *"Providence commandite parfois des activités et des événements
communautaires"* with a $2,000 threshold and a form. A finder skimming link text would log a
community-partner directory that does not exist.

---

# PART 3 — DELIVERABLE 2 FINDS (board transition guides / special-education plans)

## §C11b ⭐⭐ AMETHYST SCHOOL + ROBARTS — **THE ADDRESS, AND THEY ARE THE SAME BUILDING**
Viamonde's *Plan annuel 2026-2027* (LOADED-OK, 5,605,728 bytes, 104 pp) publishes the addresses
the LDCSB plan omits, pp.64–65:
> **Robarts School for the Deaf — 1515 Cheapside Street, London (Ontario) N5Y 3N9 —
> Téléphone : 519 453-4400**
> **Amethyst School — 1515 Cheapside Street, London (Ontario) N5Y 3N9 —
> Téléphone : 519 453-4408**

⚠ **Same street address, two different phone numbers.** That is an operational fact a caregiver
needs and no single board page states: **Ontario's western school for the deaf and its
demonstration school for severe learning disabilities share one London campus.** (Viamonde also
lists Ernest C. Drury/Milton, Sir James Whitney/Belleville, W. Ross Macdonald/Brantford,
Sagonaska/Belleville, Trillium/Milton and Centre Jules-Léger/Ottawa — all **out of area**, listed
here only so a verifier does not chase them.)

**Third independent corroboration of Amethyst** comes from Csc Providence's plan, p.94:
*"Les écoles d'application de langue anglaise desservent les conseils scolaires de langue anglaise
— Sagonaska School, Belleville · Trillium School, Milton · **Amethyst School, London**."*
So **four sources** now: LDCSB plan (with a 2026-27 headcount), Viamonde plan (with address and
phone), Providence plan, and LDA London's tour announcement. Confidence: **high.**

⚠ **A francophone routing fact that inverts the answer:** for a French-language family the
equivalent is **NOT** Amethyst. Providence's plan, p.94: *"L'admission de l'élève est déterminée
par le comité d'admission de l'**École provinciale du Consortium Centre Jules-Léger**"* (Ottawa),
with **two fixed application deadlines a year — 30 April for an August start, 30 November for a
late-January second-semester start.** A London francophone family's provincial-school route runs
to Ottawa on a deadline; an anglophone family's runs to Cheapside Street with no deadline stated.

## §C15 ⭐ VIAMONDE SUMMER CAMP FOR STUDENTS WITH SPECIAL EDUCATION NEEDS — **WITH A LONDON SITE**
- **What it is:** a board-run summer camp for students with special education needs, five sites
  across Viamonde's territory, one of them in London.
- **Quoted verbatim (Plan annuel 2026-2027, p.84, LOADED-OK):** *"**Du 28 juillet au 15 août, un
  camp d'été a été offert aux élèves avec des besoins particuliers en éducation spécialisée. Le
  camp a eu lieu sur 5 sites couvrant différentes régions du territoire du Conseil (Peel, London,
  Windsor, Niagara et Hamilton) et a desservi 32 élèves des 3e, 4e et 5e années de 12 écoles du
  Conseil.**"*
- **Which municipality:** **City of London** (one of the five named sites).
- **Ages:** grades 3, 4 and 5 (*3e, 4e et 5e années*).
- **Disability hook:** the camp's stated population *is* "élèves avec des besoins particuliers en
  éducation spécialisée" — the eligibility is the population, not an add-on.
- **Cost:** none stated — a board-delivered program inside the school year's funding.
- **⚠ Gate:** open to **Viamonde students** (12 schools), so it is a French-public-school-family
  offer, not an open community camp. Say so on the row.
- **Currency:** dated to the 2026 summer, in a plan revised 2026.
- **Confidence:** medium-high (dated first-party report of a camp that RAN; no forward-looking
  registration page found).
- **Already carried?** 0 hits. NEW.

## §C16 SCIP / PIEC — ⚠ **INDEPENDENTLY CORROBORATED FROM A SECOND BOARD**
Csc Providence's plan, p.128, lists its inter-agency protocols:
> *"Nous avons plusieurs protocoles d'entente avec diverses agences et organismes … **SCIP / PIEC
> de la région de London** · SCIP / PIEC de la région Chatham-Kent · … · **Stratégies pour les
> services en matière des besoins particuliers / Les services coordonnés et les services intégrés
> (Windsor-Essex, Chatham Kent, Sarnia, London et Oxford, Grey-Bruce)** · … JPSA (SAE Région de
> London)"*
This confirms **SCIP (§C5.1) is a region-level program with a French acronym (PIEC) and formal
protocols with at least two boards**, not just a Vanier line item. It raises SCIP's confidence to
**high for existence and catchment**, medium for the parent-facing intake route.

## §C17 The London preschool-to-school SPEECH transition committee (a dated piece of infrastructure)
Providence's professional-development schedule names, twice and with a date:
> *"**Rencontre Comité de Transition (London) des services orthophonie de la petite enfance aux
> services scolaires — 5 novembre 2026**"* and, in its 2026-27 forecast, *"Comité de transition des
> services préscolaires de **Middlesex**, Oxford et Grey-Bruce"*.
⚠ Note the grain: **London and Middlesex are named as SEPARATE transition committees.** That is a
catchment fact for the tykeTALK-to-school handover already in `04_provlocal_sub_children`, and it
is evidence the handover is administered at **two different tables** for this area. Not a row —
**a correction risk flagged for whoever writes the tykeTALK transition prose.**

---

# PART 4 — MORE CANDIDATES

## §C6 VOICE for Deaf and Hard of Hearing Children
- TVDSB SEAC local association; `https://www.voicefordeafkids.com/` → **HTTP 200, 11,143 bytes**
  (loaded; a thin page).
- **Both TVDSB reps are LOCAL and one is institutional:** Michele Barbeau (**mbarbeau@uwo.ca** —
  a Western University address) and Natalie Davison. `admin@voicefordeafkids.com`.
- **⚠ Verdict: LEAD, not a candidate.** VOICE is a **provincial** parent association; the SEAC seat
  proves local parent members exist but **no London office, phone or program was found**. Under
  the disability-relevance + local-presence rule this is a **routing body**, not a row — unless a
  verifier finds a London chapter page. Repo grep 'VOICE' → 0 hits. Recorded so it is not re-chased.

## §C4 Ontario Parents Advocating for Children with Cancer (OPACC)
- TVDSB SEAC local association. `info@opacc.org` · 705-828-7965 · opacc.org.
- **Verdict: OUT for this area as a local row** — a **provincial** body with a phone in the 705 area
  code (central/northern Ontario), no London or Middlesex address on the roster entry. Childhood
  cancer is also only a disability hook where it produces a lasting impairment. Recorded in one line
  per the brief so the next sweep does not re-open it.

## §C8 London Autism Developmental Disabilities Support Group — LEAD, low confidence
- TVDSB SEAC **member-at-large**: Suzanne Young (suzanne_young1@hotmail.com), alternate Christina
  Devlin. **No URL, no address, no phone** on the roster — two personal Hotmail/Gmail addresses.
- **This is the profile of a volunteer parent group with no web presence**, which is exactly what
  modality 06 exists to surface — and also exactly what the brief excludes if it turns out to be a
  Facebook group. **Not resolvable from the roster alone.** Handed on as a named lead with a
  named contact. Repo grep → 0 hits.

## §C8b FASDWorld — LEAD, and probably out of area
- Csc Providence CCÉS member (Ginette Lamothe, `lamothe.ginette@sympatico.ca`). FASDWorld is a
  **provincial/national FASD body**; the rep's address is personal, and Providence's other members
  cluster in Windsor-Essex. **Recorded as a lead only** — the in-area FASD body for this sweep is
  **FASD ELMO (§C7)**, which is named on the TVDSB roster with an Elgin-London-Middlesex-Oxford
  acronym. Do not merge them.

## §C2 (completed) — EPILEPSY SOUTHWESTERN ONTARIO — own-site leg done
- **⚠ TWO CORRECTIONS to the SEAC handbook's entry, both sides quoted:**
  1. **Name:** handbook says *"Epilepsy Support Centre"*; the body now trades as **Epilepsy
     Southwestern Ontario (ESWO)**. `https://epilepsysupport.ca/` **301-redirects to
     `https://epilepsyswo.ca/`** (HTTP 200, 25,881 bytes) — so the old URL still works, but the
     stored URL should be the new one.
  2. **⚠ Address:** handbook says *"690 Hale Street, London N5W 1H4"*. **The live contact page says
     the office is now `98 Centre St., St. Thomas, ON N5R 2Z7`**, and adds *"**Our office is only
     open by appointment only.**"* → **ESWO no longer has a walk-in London office.** A row carrying
     the Hale Street address would send a family to a building the agency has left. Phone is
     unchanged: **519.433.4073**.
- **Catchment, in the source's words (about-us, modified 2025-10-16):** *"Epilepsy Southwestern
  Ontario provides a range of services to those affected by epilepsy in Erie-St. Clair and
  Southwest LHIN region (Huron, Perth, Grey, Bruce, Oxford, Elgin, **Thames Valley**, Windsor,
  Essex, Sarnia, Lambton and Chatham-Kent counties)."* — "Thames Valley" is London + Middlesex.
  Its news feed tags posts by region and one of the tags is literally **"London/Middlesex"**.
- **Disability hook:** the entire mandate — *"enhances the lives of people who are affected by
  epilepsy."* Epilepsy is the eligibility.
- **Programs (each its own page, all reached via `wp-json/wp/v2/pages`, LOADED-OK):**
  - **Clinic To Community ©** — 1:1 session with an Epilepsy Educator at/after diagnosis;
    *"Provide individuals and their families with information about seizures, seizure first aid and
    epilepsy"*; self-referral via info@epilepsyswo.ca. ⚠ Delivered *"in partnership with the
    **Epilepsy Programs at London Health Sciences Centre**"* — a named London hospital link.
  - **Student Support Program** — *"Teacher Training … **School Safety Plans**: We will help develop
    an individualized safety plan to address your child's seizure related safety concerns and work
    with the school … **Classroom Presentations**"*, plus *"Help you move through the special
    education p[rocess]"*. **This is a free school-advocacy service** for a specific diagnosis.
  - **Support Groups** — *"two virtual support groups … our **Teen Support Group is open to teens
    between the ages of 14-17**, while our **Adult Support Group is open to adults 18+**. The groups
    will meet **bi-weekly on Tuesdays from 12:00 – 1:00 pm** … drop-in"*; register with Holly
    O'Neill, **holly@epilepsyswo.ca**.
  - **Peer-to-Peer Network** — matched peer volunteers; *"Whether you have epilepsy yourself or you
    have a **family member living with seizures**, we can match you with a peer."* ← a **caregiver**
    hook, not just a patient hook.
  - **Classroom Presentations** — *"Book now to arrange an online or in-person classroom
    presentation for your kids. **Ages 3+.**"*
  - Also listed on `children-and-youth`: **Project UPLIFT**, **YEP!**, **Workplace Support**,
    **Epilepsy for Educators Toolkit**, ⚠ **"Wacky Wednesday Summer Camp"** and ⚠ **"Game On"** —
    the last two have **no page in the wp-json page list**, i.e. named in navigation but unpublished.
    Flagged, not asserted. See §OPEN.
- **Cost:** no fee published on any program page.
- **Contact:** **519.433.4073**, `info@epilepsyswo.ca`, Mon–Thu 8:30–4:30, Fri 8:30–4:00 (contact
  page). Named staff: Sandra Pidduck (Pediatrics Clinical Educator), Lynda DeBuck (Adults Clinical
  Educator), Holly O'Neill (groups).
- **Currency evidence:** `about-us` modified **2025-10-16**; `our-team` modified **2026-06-15**;
  a dated live event, *"Seize the Day – London … Sunday, September 27th, 2026, for the 13th
  Anniversary"* at **16033 Medway Rd, Arva** (⚠ **Arva is in MIDDLESEX CENTRE**, not London);
  charitable registration number printed in the footer.
- **Confidence:** **high.**
- **Already carried?** `grep -i 'Epilepsy'` on both CSVs → **0 hits.** NEW.

## §C3 (completed) — LDA LONDON REGION (LDALR) — own-site leg done, and it is a strong row
- `https://www.ldalondon.ca/` → **HTTP 200, 34,156 bytes, LOADED-OK** (Squarespace);
  `sitemap.xml` → **200**, ~95 URLs enumerated with no search spent.
- **Catchment, in the source's words:** *"The Learning Disabilities Association of London Region
  (LDALR) is a charitable, not-for-profit agency that serves **the City of London as well as
  Middlesex, Elgin and Oxford counties**."* → **all nine municipalities, explicitly.**
- **Disability hook:** *"ongoing strategies and accommodations for **children and youth with
  LD/ADHD**. We also provide support for **parents** of students with LD/ADHD."*
- **⭐ The fee-waiver clause, quoted (it appears on BOTH the programs page and the camps page):**
  *"**At LDALR, we do not want our fees to act as a barrier to any family registering for our
  programs. During the intake and registration for program phase, our staff would be pleased to
  discuss with you the option of reducing or waiving fees.**"* — a published, unconditional
  fee-reduction offer. That is the single most useful sentence on the site for this project.
- **Parent Services and their PUBLISHED PRICES** (parent-services page, LOADED-OK):
  | Service | Cost as published |
  |---|---|
  | Initial Consult (phone, email or in person) | **FREE** |
  | Documentation Analysis — *"help decoding their child's psychological/medical/speech and language assessments, IEPs, and/or report cards"* | **$75** |
  | **School Advocacy** — *"help advocate for your child … in parent-school meetings and IEP planning sessions"* | **$75** |
  | Parent Advocacy Workshops | **$25** |
  | Parent Group | **FREE** |
  (Checkout also shows a 2-instalment option: $38.51 + $38.51, or $76.73 in full.)
- **Summer camps, priced and dated (2026):** Executive Functioning (Gr 7-10, Aug 17-21, **$280**) ·
  Literacy (Gr 3-6, Aug 10-14, **$280**) · Transition to post-secondary (Gr 8-9, Jul 27-30,
  **$225**) · Young Einstein's STEM (Gr 5-8, Aug 4-7, **$225**) · Adventures in Learning (Gr 4-6,
  Jul 20-24, **$280**). *"Camp Registration for Summer 2026 is now OPEN!"*
  ⚠ One is marked **"TEMPORARILY CLOSED"** (Tech Discovery / Adventures in Learning Jul 13-17) —
  read the page, do not assume the grid is all live.
- **Other programs:** Academic Tutoring · Reading · Writing · Executive Functioning ·
  **Pathways To Post-Secondary** (a transition-to-adulthood offer).
- **How to apply:** *"New Client Registration Process"* form; *"Please be prepared to include
  documents … (assessment documentation, IEPs, report cards)."* → **an assessment is effectively
  required** — worth carrying, because it is the gate families hit.
- **Contact (about-us page, first-party):** **303 Richmond Street, Unit 205, London N6B 2H8** ·
  **519-438-6213** · Paul Cook, Executive Director, `ed@ldalondon.ca` x1 · Kate Chute, Program and
  Volunteer Coordinator, `k.chute@ldalondon.ca` x2 · Wendy Murray, `ldainfo@ldalondon.ca` x5 ·
  Lynne Hart, Literacy Coordinator · Sarah Lahaie, `communityconnector@ldalondon.ca`.
- **Currency evidence:** Summer 2026 camp registration open with 2026 dates; live blog.
- **Independent verification (test 1):** named on **two** school-board SEACs — TVDSB (2021) and
  **LDCSB (current, 2026-27)**.
- **Confidence:** **high.**
- **Already carried?** 0 hits for `ldalondon` / `LDA London`. NEW. (Precedent: the project already
  ships the Halton-Hamilton LDA as *"Centre for Diverse Learners"*, so the class is established.)


---

# PART 5 — ⚠⚠ THE **CURRENT** TVDSB ROSTER (2022–2026), AND IT IS NOT THE 2021 ONE

The TVDSB **Special Education Plan 2026/2027** carries the live table.
`https://media-002-ca.cdn.govstack.com/tvdsb-014-ca/media/trjmvsqk/tvdsb-26-27-final-special-education-plan.pdf`
— **LOADED-OK, 2,277,606 bytes, 125 pp**, extracted with pypdf. This supersedes the 2021 handbook
and **adds three associations the handbook does not have**.

### ⚠ GOVERNANCE FACT A VERIFIER MUST KNOW BEFORE QUOTING ANY TVDSB PAGE
> *"SEAC consists of representatives of local associations, additional members and the **Minister of
> Education appointed Supervisor**/Board of Trustees"* … *"**MINISTRY-APPOINTED BOARD SUPERVISOR —
> Board Supervisor Paul Boniferro, paul.boniferro@tvdsb.ca**"*

**TVDSB is under a Ministry-appointed Supervisor.** Every SEAC recommendation now goes to a
Supervisor, not to trustees. And the plan states the committee is **under-filled**:
> *"The TVDSB SEAC is comprised of twelve (12) associations, and six (6) additional members, **as of
> 2026 there are eight (8) local associations**"*

Eight of twelve seats filled. That is a real, dated, first-party fact about the strength of the
local parent-association layer in this area.

### THE LIVE ROSTER — Special Education Advisory Committee Membership 2022-2026 (plan pp.117–119)
**LOCAL ASSOCIATIONS (8 of a maximum 12):**
| Association | Address / phone as published in the 2026-27 plan | Verdict |
|---|---|---|
| Association for Bright Children | abcontario.ca | ❌ reject (§R1) |
| **Autism Ontario London** | **1340 Dundas St. E., London, ON N6G 2V9 · 519-433-3390 · london@autismontario.com · autismontario.com/london** | ⚠ see the conflict below |
| Easter Seals Ontario | HQ Toronto M3C 3N6 **or 2265 Oxford Street W., Unit 1, London N6K 4P1 · 519-432-9669** | already in findings |
| **Inclusion Action Ontario** | **53 Robertson Dr., Stratford, ON N5A 0J6 · contact@inclusionactionontario.ca** | see §C19 |
| **Learning Disabilities Association London** | 303 Richmond St., Unit 205, London N6B 2H8 · 519-438-6213 | ⭐ §C3, now on THREE sources |
| ⭐⭐ **London Down Syndrome Association** | **PO Box 52022, Commissioners Rd., London N6C 0A1** | ⭐⭐ **NEW — §C18, the best find of this modality** |
| VOICE for D/deaf and Hard of Hearing Children | **478 Dundas St W, Oakville ON L6H 6Y3** | ❌ out — see §C6, now settled |
| **Ontario Parents for Visually Impaired Children** | 613-825-9467 | see §C20 |

**ADDITIONAL MEMBERS (6):**
| Body | Address / phone as published | Note |
|---|---|---|
| CAS of London & Middlesex | 1680 Oxford St., London N5Y 5R8 · (519) 455-9000 | out of scope (child protection) |
| **Children's Hospital, LHSC** | **Victoria Hospital, 800 Commissioners Rd. E., London N6A 5W9** — rep **Carol Fortnum** | ⚠ see §C21 |
| Community Services Coordination Network (CSCN) | **171 Queens Ave. Suite 750, London N6A 5J7** | carried — ⚠ suite-number conflict, see §X2 |
| **Fetal Alcohol Spectrum Disorder Network** | fasdelmo@gmail.com · fasdelmo.wordpress.com — reps **Craig Read**, Tracy Grant | ⭐ §C7, still live in 2026 |
| **London Autism and Disabilities Group** | ⚠ **"No email"** — reps Suzanne Young, Christina Devlin | §C8, and the 2026 plan RENAMES it |
| Vanier Children's Services | 871 Trafalgar St., London N5Z 1E6 · 519-433-3101 | carried |

### ⭐ A REUSABLE INFRASTRUCTURE FACT — **TVSEAC HAS ITS OWN DOMAIN, AND IT SERVES NO WEBSITE**
Every 2026 SEAC representative is reachable at **`@tvseac.ca`** (e.g. `chair@tvseac.ca`,
`raskew@tvseac.ca`) rather than at their own agency. **`https://www.tvseac.ca/` and
`https://tvseac.ca/` both fail to connect (HTTP 000, 0 bytes).** DNS explains it exactly:
`dig tvseac.ca A` → **no A record**; `dig tvseac.ca MX` → **`0 tvseac-ca.mail.protection.outlook.com`**.
**It is a mail-only domain.** So: `chair@tvseac.ca` is a **live, stable, association-neutral route
to the SEAC chair** — but there is no site to scrape, and a finder probing the domain would have
recorded it as dead. (Repo grep 'tvseac' → 0.)

### ⚠⚠ THE AUTISM ONTARIO CONFLICT — BOTH SIDES QUOTED, NOT RESOLVED HERE
- `04_provlocal` (this sweep): *"Autism Ontario in London-Middlesex — **THE LONDON CHAPTER NO LONGER
  EXISTS AS A CHAPTER**."*
- **TVDSB's 2026/2027 Special Education Plan**, published this year, still lists
  *"**Autism Ontario London**, 1340 Dundas St. E., London, ON **N6G 2V9**, Phone: 519-433-3390,
  london@autismontario.com, **www.autismontario.com/london**"* with two named reps.
- LDCSB's current page instead names *"**Autism Ontario - Western Region**"*.
- The 2021 handbook gave the same street address with a **different postal code (N5W 3B6)**.
**Three different renderings of one body in three board documents.** My reading: the *chapter*
structure was dissolved provincially and replaced by regions, while boards continue to seat a
"London" representative and reprint a legacy block. **A verifier must load
`autismontario.com/london` before storing that URL, and must not treat the board plan as evidence
the chapter survives.** Flagged, not asserted.

---

## §C18 ⭐⭐⭐ LONDON DOWN SYNDROME ASSOCIATION (LDSA) — **and it runs a therapy BURSARY**
- **What it is:** a volunteer-run registered charity supporting people with Down syndrome and their
  families, founded 1983; **it pays cash therapy bursaries and runs free playgroups.**
- **Who runs it:** independent charity (charity tier). *"Volunteer-led … governed by a dedicated
  volunteer Board of Directors"*, **"No government funding. We operate entirely on community
  support."**
- **Which municipality/municipalities:** based in the **City of London**; catchment stated as
  **Elgin County, Huron County, Middlesex County, Oxford County, Perth County** — i.e. **all eight
  Middlesex lower-tier municipalities**, plus the City by the mission sentence
  *"all individuals and families living with Down syndrome **in London and the surrounding
  counties**."* ⚠ Note the two statements differ in whether the separated City is named; the
  About-page mission sentence is the one that includes London explicitly.
- **Catchment in the source's words:** *"Serving Elgin, Huron, Middlesex, Oxford & Perth Counties
  Since 1983"* (site header, every page).
- **Disability hook, quoted:** *"works to support individuals with **Down syndrome** and their
  families through programs, events, resources, and advocacy."* Diagnosis IS the eligibility.
- ⭐⭐ **THE MONEY — Therapy Bursaries, verbatim from `ldsa.ca/pages/resources` (LOADED-OK, 31,315 bytes):**
  > *"LDSA offers annual therapy bursaries to help offset the cost of **private therapy** for
  > individuals with Down Syndrome. **There are no age restrictions** — any family in our service
  > area is welcome to apply."*
  > **10 bursaries per year · $500 maximum per recipient · Applications open June 1 – Aug 31**
  > *"**June** Applications open … **September** Board reviews all applications … **October**
  > Recipients notified — all decisions at the discretion of the Board"*
  > *"Covers **speech, occupational, physical, behavioural, and other therapies**."*
  **This is a dated, deadline-bearing, dollar-valued local fund — the highest-value row class this
  project carries, and it exists on no municipal, CMSM or index surface in this area.**
  ⚠ **"No age restrictions" also puts it outside the usual child-only bursary pattern** — an adult
  with Down syndrome in Strathroy can apply.
- **Other programs, with prices as published (Shopify store = the registration system):**
  **Wee Ones Playgroup — $0.00** · **All Abilities Playgroup — $0.00** · **LDSA Family Picnic —
  $0.00** · **Jazzercise, May 5 – Aug 25 2026 — $80.00**.
- **How to apply:** bursary — *"Apply for a bursary" / "Download guidelines"* on
  `https://ldsa.ca/pages/resources`; programs — register through the site's cart.
  ⚠ **`https://ldsa.ca/pages/bursaries` 404s** even though the site's own footer links to
  "Bursaries" — **the working path is `/pages/resources`.** A finder trusting the nav label would
  have recorded a dead program.
- **URLs:** `https://ldsa.ca/` — **LOADED-OK, 36,436 bytes** · `/pages/resources` **LOADED-OK** ·
  `/pages/about` **LOADED-OK, 29,592 bytes** · `/pages/bursaries` **404**.
  ⚠ Six other plausible domains were probed and **all failed to resolve**
  (`londondownsyndrome.ca`, `londondsa.ca`, `londondownsyndromeassociation.ca`, `ldsa.on.ca`,
  `downsyndromelondon.ca` — HTTP 000 each). **`ldsa.ca` is the only live domain.**
- **Contact:** **PO Box 52022 Commissioners RD, London ON N6C 0A1 · 1-888-376-7008 ·
  info@ldsa.ca** (site footer). Chair Dan Twist; Vice-Chair **Norman Askew**; Treasurer
  **Rhonda Askew**.
- **Currency evidence:** ***"© 2026, London Down Syndrome Association"***; a **2026-dated program
  ("Jazzercise May 5-Aug 25, 2026")**; charitable registration **BN 86694 2493 RR 0001**; and a
  full named board of 12.
- **Independent verification (test 1):** named on the **TVDSB 2026/2027 Special Education Plan**
  with the **same PO Box**, and its TVDSB rep/alternate (**Rhonda Askew / Norman Askew**) are the
  **same two people** who appear as Treasurer and Vice-Chair on its own board page. Two sources,
  cross-matching at the level of individual names.
- **Origin story worth carrying:** *"The London Down Syndrome Association began as a **Parent
  Support Group through the CPRI in 1983**."* — it is a CPRI spin-out, which ties it to a body this
  sweep already carries.
- **Confidence:** **high.**
- **Modality + provenance:** pure snowball — it is on the TVDSB SEAC roster and nowhere else in the
  five prior modality files.
- **Already carried?** `grep -ic 'Down Syndrome'` → 5 hits in `local_resources.csv`, 7 in
  `programs.csv`, **all of them Halton, Hamilton, Simcoe or a Hamilton school board — none London.**
  **The class is established and shipping (`loc_halton_down_syndrome`, `loc_dsasc`, `loc_dsah`), and
  London is the gap.** ⚠ Also note `loc_ycdsb_seac` — the project **already ships a SEAC and its
  member associations as a row**, so this whole modality has a precedent shape to fill.

## §C19 Inclusion Action Ontario — ⚠ CORRECTS A REPO NOTE, both sides quoted
- TVDSB SEAC local association; rep is **Paul Cook** (who is also LDA London's Executive Director).
- **Address in the 2026-27 plan: `53 Robertson Dr., Stratford, ON N5A 0J6`**,
  `contact@inclusionactionontario.ca`.
- **The repo carries:** *"**Inclusion Action in Ontario (N3Y 4M7, Norfolk County)** are
  out-of-region headquarters"* (`data/local_resources.csv`, written for another area).
- **Both sides:** repo says Norfolk County N3Y 4M7; TVDSB's 2026-27 plan says **Stratford N5A 0J6**.
  **The body appears to have moved, or the repo captured a director's address.** Either way it is
  **still out-of-area for London/Middlesex** (Stratford is Perth County), so the verdict does not
  change — but the stored address may be stale. **Flagged as a possible correction to an existing
  row, not asserted.**

## §C20 Ontario Parents for Visually Impaired Children — LEAD, probably out
- TVDSB SEAC local association; **only a phone, `613-825-9467`** (Ottawa area code), reps Stephanie
  Antone and Brandy Sell. No address, no URL on the roster. **Provincial parent body, no London
  presence evidenced.** Recorded in one line; repo grep → 0. (Contrast with §C18, which has a local
  PO box, a local phone and local programs — that is the line this modality has to draw.)

## §C21 ⚠ Children's Hospital, LHSC — and a PERSON-LEVEL LINK worth noticing
- TVDSB SEAC **additional member**: *"Children's Hospital, LHSC, Victoria Hospital, 800
  Commissioners Rd. E., London, ON N6A 5W9"*, rep **Carol Fortnum** (`cfortnum@tvseac.ca`).
- ⚠ **The same person, Carol Fortnum, is the named contact for Vanier's HOPE parent-peer program
  (`cfortnum@vanier.com`, §C5.2).** One person carries the parent-peer function across the
  children's hospital SEAC seat and Vanier's peer-support program. **Not a row on its own — but it
  is the strongest single lead in this file for "who actually answers a London parent."**

---

# PART 6 — DELIVERABLE 2, TVDSB SIDE: the ECPP agency list (a first-party directory)

`https://www.tvdsb.ca/programs/special-education/education-and-community-partnership-programs-ecpp/`
— **LOADED-OK, 96,614 bytes.** This page publishes **a named list of care-and-treatment agency
partners with addresses and phone numbers** — a directory the board maintains and no index carries.

### ⚠ THE ROUTING SENTENCE — this is why it is in scope
> *"Community schools, **along with parents/guardians may advocate for students to receive a
> placement** within one of our programs. … **Point of access does not come through the Thames
> Valley District School Board, but could be through the agency itself, Children's Aid Society or
> CSCN (Community Services Coordination Network).**"*
A family **can** approach these, and the board says so — so this clears the "can a family in the
community access it?" test the task set.

### Who ECPP is for, quoted
> *"children and youth who **cannot attend school due to their primary need for care, treatment
> and/or rehabilitation services**"* … *"special education needs · physical or mental health needs
> requiring them to be hospitalized · possible or diagnosed mental health or psychiatric needs ·
> severe emotional and behavioural needs · addictions · conflict with the law."* Kindergarten–Gr 12.

### §C22 ⭐ MADELINE HARDY SCHOOL and W. D. SUTTON SCHOOL — the board's two care-and-treatment schools
- **Madeline Hardy School — at CPRI, 600 Sanatorium Road, London N6H 3W7 · TEL 519-858-2774
  ext. 2214 · FAX 519-452-8961.**
- **W. D. Sutton School — 600 Sanatorium Road, London N6H 3W7 · TEL 519-452-0840 · FAX
  519-452-8961 · Sutton@tvdsb.on.ca** — W.D. Sutton is the **umbrella for classrooms hosted inside
  partner agencies**, listed below.
- **Administration (first-party, same page):** Principal **Tiffany Frederick**, 519-452-0840
  ext. 41551, t.frederick@tvdsb.ca · Vice-Principal **Karen Ternowski**, 519-452-2000 ext. 41552 ·
  Admin Assistant Rebecca Springer ext. 41553 · Superintendent **Jeff Bruce** ext. 20075.
- **Already carried?** `grep -ic 'Madeline Hardy'` → **0 : 0**. NEW. (The one 'Sutton' hit in each
  CSV is unrelated text, not this school.)
- **Confidence:** high — addresses, phones and named staff on a board page.

### §C23 The W.D. Sutton host-agency list, verbatim (each with its own address and phone)
| Agency / site | Address | Phone | New? |
|---|---|---|---|
| **CPRI – Child and Parent Resource Institute** | 600 Sanatorium Road, London N6H 3W7 | 519-858-2774 x2214 | carried |
| **Vanier Children's Mental Wellness** | 871 Trafalgar Street, London N5Z 1E6 | 519-433-3101 | carried |
| **London Health Sciences Centre — Child and Adolescent Mental Health Care Program** | 800 Commissioners Road East N6A 5W9 | 519-685-8500 | ⚠ the *named program* is new |
| ⭐ **Youth Centre for Change (YCFC)** | **1233 Dundas Street East, London N5W 3B1** | **519-455-6317** | ⭐ **NEW — §C24** |
| **Humana Community Services — King Street** | 583 King Street, London N6B 1T4 | 519-433-0695 | site-level detail is new |
| ⭐ **Humana Community Services — PARKHILL, Therapeutic Care Residence** | **258 Hastings Street, Parkhill N0M 2K0** | **519-435-1099** | ⚠ **NORTH MIDDLESEX** — §C25 |
| **Humana — Belton House** | 70 Riverside Dr, London N6G 5R3 | — | new site |
| **Humana — Maitland Street Residence** | 372 Maitland Street, London N6B 2Y9 | 519-432-2209 x3601 | new site |
| **Humana — Hardes Geddes House** | 507 Queens Ave., London N6B 1Y3 | 519-432-2209 | new site |
| Wellkin Child & Youth Mental Wellness — Day Treatment Classroom | Springfield Public School, 51336 Ron McNeil Line, Springfield N0L 2J0 | 519-539-0463 x3 | **Elgin County — OUT OF AREA**, listed so it is not chased |

### §C24 ⭐ Youth Centre for Change (YCFC) — a candidate, **and its website is broken**
- **What it is:** a London agency hosting a TVDSB care-and-treatment classroom for youth.
- **Address / phone as published by TVDSB:** **1233 Dundas Street East, London N5W 3B1 ·
  TEL 519 455-6317 · FAX 519 453-0124.**
- **URL as published:** `https://www.ycfc.ca` → **404 (918 bytes)**; `https://ycfc.ca/` → **404**,
  and the body is a **Wix `ConnectYourDomain Error`** page — i.e. the domain is pointed at Wix but
  **no site is connected**. ⚠ Per the brief's rule I am **not** recording this as a dissolution: a
  broken domain-connect is a hosting failure, and the board reprinted the link in its **2026-27**
  material. **Liveness is UNSETTLED — see §OPEN.**
- **Already carried?** grep 'Youth Centre for Change' / 'ycfc' → **0 : 0.** NEW.
- **Confidence:** **low-medium** — strong first-party address/phone from a board page, but no
  own-site leg and no dated artifact from the agency itself.

### §C25 ⚠ Humana Community Services, PARKHILL Therapeutic Care Residence — **a treatment bed in NORTH MIDDLESEX**
- `04_provlocal` already records *"Humana Community Services — supported community living, Parkhill
  and London."* **What is new here is the FUNCTION and the phone:** TVDSB's ECPP page names the
  Parkhill site specifically as a **"Therapeutic Care Residence" hosting a board-taught classroom**,
  at **258 Hastings Street, Parkhill N0M 2K0, TEL 519-435-1099**.
- **Which municipality:** **Parkhill is in the Municipality of NORTH MIDDLESEX** — not London, and
  not "part of London." At the catchment grain this task demanded, this is **one of very few
  disability treatment beds physically inside the eight rural municipalities.**
- Plus **four London Humana sites** the sweep does not name (Belton House, Maitland Street, Hardes
  Geddes House, King Street), each with its own address.
- **Confidence:** high for the addresses (board page, 2026); medium for what each site does.

---

# PART 7 — DELIVERABLE 2, the TVDSB plan's own agency lists (Standard 18)

From the same 2026/2027 plan, pp.120–123 — **agencies the board names as its transition partners**:
- **Coordinated Service Planning partners, verbatim:** *"Community Services Coordination Network
  (CSCN); TVCC; Infant Hearing Program; **Community Living Elgin and London**; **Community Living
  Tillsonburg**; **Middlesex London Health Unit**; **Ontario Health at Home (OHAH)**; tykeTALK."*
- **Pre-school nursery transitions:** *"school teams consult with pre-school resource consultants
  from **All Kids Belong** and **Child Oxford**."* (All Kids Belong is already the headline find of
  `03_cmsm`; **Child Oxford is Oxford County — out of area.**)
- **Autism:** *"TVDSB collaborates with community-based teams such as **CPRI**, **All Kids Belong**,
  and **Ontario Autism Program (OAP) providers**"*, and *"The **Behaviour Intervention Team**
  supports students transitioning from OAP services to attendance at school … in support of the
  **OAP Family Service Plan**."* ← a named board-side team that receives OAP leavers; nothing in the
  sweep names it. Lead.
- **tykeTALK's catchment, first-party and finer than the sweep's:** *"tykeTALK (Thames Valley Region
  Preschool Speech and Language Program **delivered through TVCC [London, Middlesex, and Elgin
  sites]**, **Western University** and **Woodstock Hospital**)"* — three delivery organisations,
  not one.
- **Provincial schools, TVDSB's own wording:** *"**Robarts School for the d/Deaf in London is a day
  school serving Western Ontario**"* ⚠ (LDCSB's plan says residential 5 days/week is available at
  Provincial Schools generally; **TVDSB calls Robarts a DAY school** — a conflict a verifier must
  resolve before telling a rural family they can board there) · *"**Amethyst School in London, with
  Learning Disability (LD) and LD/ADHD programs**"* · and the gatekeeper is named: *"applications
  are submitted by TVDSB, with parental consent. The **Provincial Committee on Learning Disabilities
  (PCLD)** …"*
- ⭐ **FIRST NATIONS — three communities, and two are IN MIDDLESEX COUNTY:** *"TVDSB personnel work
  collaboratively with representatives from the **Munsee Delaware Nation**, the **Oneida Nation of
  the Thames** and **Chippewas of the Thames First Nation** to plan and support successful
  transitions, **including applications, if appropriate, for Special Equipment Amount (SEA)
  equipment for First Nations students transitioning to TVDSB**, as well as referrals to specialized
  classes and programs."* Also: *"**Alternative secondary classes are provided at N'Amerind
  Friendship Centre** and at the **Oneida Nation of the Thames Community site**."*
  **Repo grep: `Oneida` 0, `Munsee` 0, `Chippewas of the Thames` 0, `N'Amerind` 0.** All four are
  **NEW**, and the SEA-equipment route for a First Nations student entering TVDSB is a concrete,
  money-adjacent fact. Flagged as leads for a verifier with an Indigenous-services lane.
- **JPSA (Joint Protocol for Student Achievement)** — CAS↔board protocol with a **REACH Team** and an
  *"individualized Education Success Plan"* offered to every identified student in CAS care.
  Corroborated independently by Csc Providence's list (*"JPSA (SAE Région de London)"*). Lead.

### §C26 TVDSB special-education PROGRAM GUIDES — a set of parent-facing PDFs, all LOADED-OK
On `/programs/special-education/special-education-resources/` (LOADED-OK, 92,663 bytes), each on the
govstack CDN — useful as **first-party descriptions of what a placement actually is**, which is what
families ask: IPRC Parent Resource Guide 2025 · IEP Parent Resource Guide 2025 · Example of an IEP ·
Communication Guide · Program Development Team Process brochure · Tiered Approach Framework · roles
of the Learning Support Teacher / Special Education TOSA / Educational Assistant · and five class
guides — **Accelerate Class · Autism Spectrum Disorder (ASD) Class · Developmental Education System
Class (Elementary and Secondary) · Transitions Class (Elementary and Secondary)**.
Not rows; **named artifacts a verifier can cite**, and the ASD/Developmental Education/Transitions
class names are the vocabulary a London parent will actually be given.


---

# PART 8 — ⭐⭐⭐ THE SINGLE BEST ARTEFACT I FOUND: LDCSB'S "TRANSITIONING OUT OF HIGH SCHOOL"

`https://www.ldcsb.ca/apps/pages/index.jsp?uREC_ID=1076477&type=d&pREC_ID=1398274`
— **LOADED-OK, 41,919 bytes.**

This is a **curated, live-linked, four-county transition-to-adulthood directory published by a
school board**, and it is exactly the "agency that exists only on a bigger body's page" surface
this modality was built for. Its own scope line:
> *"This information is intended to help students and families learn more about **community
> agencies available in London, Middlesex, Oxford and Elgin**. Please note: this information is
> provided to help you explore options and **does not imply endorsement**."*

### ⭐ THE AGE LADDER — first-party, and worth carrying almost verbatim
> **"Age 16 – Apply to Developmental Services Ontario (DSO)"**
> **"Age 17.5 – Apply to the Ontario Disability Support Program (ODSP)"**
> **"Age 18 – Apply for Passport Funding (through DSO)"**
> **"Age 18 – Apply for the Canada Disability Benefit"**
Four ages, four programs, one sentence each, from a board that has to get it right. ⚠ Note it
includes the **Canada Disability Benefit** — this page is current enough to carry the new federal
benefit, which is itself currency evidence for the whole page.
It also tells parents the school-side action: *"Ask your child's school to **add transition goals to
their Individualized Education Plan (IEP)**."*

### The day-program list, verbatim, split by area — ⚠ AND IT IS SPLIT AT THE RIGHT GRAIN
> *"Many day programs have waitlists through Developmental Services Ontario (DSO). Some can be paid
> for using **Passport funding** or by paying a fee."*
> **London-Middlesex:** Bluewater Respite Inc. · **Diversified Dynamic Care (Arva)** · Goodwill
> Industries Great Lakes · Hutton House · L'Arche London · Salvation Army-London Village
> **Oxford:** VON Oxford — **Elgin:** Community Living Elgin · VON Middlesex-Elgin · Our Place Respite

### Social / recreation list, verbatim
> **All four areas:** Autism Ontario West Region · Easter Seals Ontario Camp Program · Karis
> Disability Services Family Camp · **TVCC Horizons** · **TVCC Therapeutic Recreation**
> **London-Middlesex:** **All & Every** · Boys and Girls Club-London · Community Living London ·
> Hutton House · Salvation Army-London Village · VON Middlesex-Elgin

### Employment list, verbatim (London-Middlesex relevant entries)
ATN · Autism Ontario West Region · CNIB · Community Living London · Community Living Ontario
Student Links · **Employment Solutions (empsol.ca)** · **Forward House of London** · Goodwill
Industries Ontario Great Lakes (London Career Centre) · Hutton House · Karis · **LEADS** ·
**Life Skills Centre** · March of Dimes ⚠ *(this link is BROKEN — it resolves to a
`PageNotFoundError.aspx` URL on marchofdimes.ca; a stale link on a live 2026 page)* ·
**Middlesex Community Living** · **Middlesex Community Employment Choices** ·
**Participation Support Services (PHSS)** · WDDS (Oxford).

### Independent-living list: All & Every · CNIB · Community Living London *"Facilitating Your
Independence"* · Hutton House Life Skills · Karis · **L'Arche London** · **Lifeskills Centre** ·
**New Frontier Support Services**.

### ⭐ The board's own "apply for these" checklist — a benefits list a caregiver can act on
SSAH · ACSD · **access 2 card** · Disability Tax Credit · SIN · **RDSP** · **Henson trust** ·
Health Card renewal · Ontario Photo ID card · DSO South West · *"Open bank account in youth's name
or joint bank account."* Plus post-secondary money: **OSAP for under-represented learners**, the
**OSAP Bursary for Students with Disabilities** (direct PDF link) and the **Canada Student Grant for
Services and Equipment**.

### ⚠ Its TRANSIT answer for Middlesex is a single link — and it is Strathroy-Caradoc
Under "Middlesex" the page links **only** `strathroy-caradoc.ca/en/living-here/transit.aspx`.
That is one municipality standing in for eight, and it corroborates from an independent source the
transit gap `01_municipal_sub_transport` recorded for Adelaide-Metcalfe, Newbury, North Middlesex
and Southwest Middlesex. **Not an absence I am asserting — a second body making the same
simplification.**

### **Dated artifact:** `LDCSB High School Transition Checklist printable` —
`https://22.files.edl.io/0d20/04/07/26/143024-8fa67062-dae9-4065-85af-2521a0ae1a99.pdf`
(the Edlio path encodes **2026-04-07**).

---

## §C27 ⭐⭐ DIVERSIFIED DYNAMIC CARE (DDC) — **AN ADULT DAY PROGRAM PHYSICALLY IN MIDDLESEX CENTRE**
- **What it is:** a 12,000 sq ft secure day-program facility running an Adult Day Program, named by
  LDCSB under **"Day Programs → London-Middlesex."**
- **Which municipality:** **ARVA — which is in the Municipality of MIDDLESEX CENTRE**, not London.
  The site itself says *"located at **11 St. Johns Drive Arva, Ontario (North of London)**."*
  ⚠ At the catchment grain this task demanded: **a Middlesex Centre family has an adult day program
  in their own municipality**, and no municipal or CMSM file in this sweep names it.
- **Disability hook, quoted:** *"our Day program is designed for **individuals with developmental
  disabilities**"*; *"Our facility is **wheelchair accessible** and a **Semi-lockdown facility** so
  we can accommodate the needs of those that have **physical and cognitive needs**."*
- **⚠⚠ READ FOR EXCLUSIONS — AND THIS ONE CUTS BOTH WAYS.** The same page, two paragraphs later,
  describes the identical space as *"geared toward the social, physical, mental, and emotional needs
  of **seniors** in our community"* and closes *"If you're looking for a place that can help a
  **senior** in your life…"*. The developmental-disability framing and the seniors framing are
  **overlaid on one page**, and the nav has separate "Adult Day Program → For Seniors" and
  "→ Developmental Services" branches. **A verifier must confirm by phone whether the
  developmental-disability stream actually runs, and at what age**, before this ships. This is the
  precise failure mode the brief's test-4 warning describes.
- **The caregiver-facing operational detail, quoted:** *"Our **early drop-off and late pick-up** are
  designed to accommodate caregivers who have work responsibilities or who need **extended
  respite**. We are **open as needed on Saturdays**."* Hours listed as **8:00AM – 10:00PM**.
- **Cost:** none published. LDCSB's framing is the guide: *"Some can be paid for using **Passport
  funding** or by paying a fee."*
- **URL:** `https://www.ddchealthservices.com/adult-day-program/developmental-services` —
  **LOADED-OK, 25,508 bytes.**
- **Contact:** **11 St Johns Dr, Arva, ON N0M 1C0 · (519) 643-0001**, plus a published Monthly
  Calendar and Monthly Newsletter.
- **⚠ Scope caveat, stated plainly:** DDC is a **for-profit company** (it also sells "Healthcare
  Staffing", carries a "Post a Review" page and a Marketing 360 footer). The brief excludes private
  businesses. **I am recording it anyway, flagged**, because (a) a school board publishes it as a
  day-program option for this population, and (b) **Passport funding is spent at for-profit
  providers routinely**, so a caregiver asking "what day program is near Arva?" needs it. The scope
  call is the verifier's, not mine.
- **Currency evidence:** ⚠ **weak — the footer reads "©2023"**, and no dated item was found.
  LDCSB's 2026 page linking it is the stronger signal.
- **Confidence:** **medium** — location and disability framing are first-party and unambiguous;
  the seniors overlay, the ©2023 and the for-profit status are all unresolved.
- **Already carried?** repo 0:0; **absent from all 19 prior findings files** (grep across `*.md`).

## §C28 ⭐ ALL & EVERY — in-home special education and life skills, London-Middlesex
- **What it is:** *"Accessible and personalized community supports, special education, and life
  skills support for **Autistic people and people with complex needs from the comfort of their
  home**."*
- **Ages, quoted:** *"We help our clients—**from teenagers to adults**—strengthen their academic and
  everyday skills, practice regulation, and achieve independence. **We also teach strategies to the
  family members and caretakers**"* ← an explicit **caregiver-training** offer.
- **Focus areas, quoted:** **Autism** · **ADHD & Learning Difficulties** · **Acquired Brain
  Injuries** (*"Emphasis on executive functioning skills and community reintegration"*) ·
  **Physical Disabilities**.
- **Services:** Independent Living & Daily Living Skills · Special Education Tutoring & Academic
  Support · Social & Community Support · Consultation & Resource Sharing.
- **Which municipality:** listed by LDCSB under **London-Middlesex**; in-home delivery.
- **URL:** `https://www.allandevery.ca/` — **LOADED-OK, 39,885 bytes.**
  ⚠ **Its own nav carries an "Education Fund" item that 404s** (`/education-fund`, 404, 25,791
  bytes). If that fund is real it would be the most valuable thing on the site; **as published, it
  does not exist.** Logged, not assumed.
- **Cost:** not published — the site runs on "Book Now", an Intake Form and a **Service Agreement
  Form**, i.e. **fee-for-service**. Same for-profit caveat as §C27.
- **Currency:** ⚠ **"All content copyright All & Every 2023"** — LDCSB's 2026 page is the fresher
  signal.
- **Confidence:** medium. **Already carried?** repo 0:0; absent from all prior findings files.

## §C29 THE LIFESKILLS CENTRE — and it has a HIGH-SCHOOL TRANSITION program
- `https://www.lifeskillscentre.ca/services` — **LOADED-OK, 9,813 bytes.** Phone **+1 519-680-3808**.
- **Three services, quoted:**
  - **"Skills for Life: Day Program"** — *"our active day service that assists **people living with
    a disability** to identify any goals they may have for their future — whether it be to attain
    employment, a volunteer position, or simply to become a more active member of their community
    … divided into four main facilitation services: Home, Employment, Community, and Independence.
    This program runs **in our centre in a group environment**."*
  - ⭐ **"Next Steps: High School Transition"** — *"for individuals who are **currently still in
    highschool and are planning on graduating soon**. This program aims to assist with the
    transition from school to adult day programming. **Individuals can sign up to join us on PD
    days, March Break, and Summer Break.**"* ← **a school-year-aligned bridge program**; this class
    of offer is rare and is precisely what families ask for at 17.
  - **"Support Services: 1-on-1 Support"** — *"personalized support for individuals in their home
    and/or community … behavioural management, emotional regulation … **This service is available
    24/7 and can also be used for respite or overnight support.**"*
  - Plus **"Skills For Life: Home"** — *"We utilize an **apartment** to provide hands-on learning in
    our home management skills training"* (safety, independent living, housekeeping, basic cooking,
    **money management and consumer awareness**, emergency information).
- ⚠ **No address is published on the services page** — an open item. Same for-profit/fee caveat
  (an "assessment" gate: *"Please contact us for an assessment"*). No cost published.
- **Confidence:** medium. **Already carried?** repo 0:0; absent from all prior findings files.

## §C30 Two more from the same list, own-site leg NOT done (declared, not padded)
- **Our Place Respite** — `https://www.ourplacerespite.com/` **LOADED-OK, 216,792 bytes**, but
  LDCSB files it under **Elgin**, so it is out of this area unless catchment says otherwise.
  Not worked. Repo 0:0.
- **Bluewater Respite Inc.** — listed by LDCSB under **London-Middlesex** day programs
  (`bluewaterrespite.com/adult-services`). **Already surfaced by two sibling files
  (`02_211index.md`, `04_provlocal_sub_mccss.md`)**, so not re-worked here — but note **LDCSB
  independently places it in London-Middlesex**, which is corroboration those files may not have.

---

# PART 9 — DELIVERABLE 3 (the extra roster surfaces) — RUN, AND MOSTLY EMPTY

## Merrymount / All Kids Belong — ⚠ **VERIFIED ABSENCE at page grain**
- `https://www.merrymount.on.ca/` **LOADED-OK, 39,777 bytes**; `sitemap.xml` **LOADED-OK, 13,915
  bytes** — full page enumeration, no search spent.
- `https://www.merrymount.on.ca/community-partners` — **LOADED-OK, 24,403 bytes.**
  **Grain:** the page titled "Community Partners". **Method:** full text extraction + link
  extraction of the rendered page. **Result: it names exactly ONE partner**, and it is not a
  disability body:
  > *"**Thames Valley Alternative Secondary School**: This program is designed to assist secondary
  > school-aged students who are either **pregnant or new parents** to continue with their education
  > … contact Tina at **519-434-6848 ext. 225**. **This program has a site at Merrymount.**"*
  **So the Merrymount partner-list snowball does not fire.** (The one program named is out of scope
  — no disability hook — but it is a real, unlisted, co-located London program, so I record it in a
  line rather than deleting it.)
- `https://www.merrymount.on.ca/akb-resources` — **LOADED-OK, 25,833 bytes**, and it too names **no
  external agencies**; it publishes AKB's own materials: **Reflective Tip Sheets · newsletters ·
  online courses for early childhood professionals · "Getting Ready for Kindergarten" · "All In
  Together – Preschool" · "All In Together – School Age".** Useful as named artifacts for the AKB
  row `03_cmsm` already holds; **no new bodies.**
- ⚠ **`allkidsbelong.ca` and `www.allkidsbelong.ca` and `allkidsbelong.on.ca` ALL FAIL TO RESOLVE
  (HTTP 000).** **AKB has no independent domain — it lives entirely inside merrymount.on.ca.**
  That is worth carrying, because a caregiver told "look up All Kids Belong" will find nothing.
- **Merrymount first-party contact:** 1064 Colborne Street, London N6A 4B3 · **519-434-6848** ·
  charitable registration **107692303RR0001** · footer *"© 2024 Merrymount"*.

## Family Service Thames Valley — ⚠ **THE DOMAIN IN THE BRIEF IS DEAD; THE REAL ONE IS `fstv.ca`**
- `https://www.familyservicethamesvalley.com/` and `https://familyservicethamesvalley.com/` →
  **HTTP 000, 0 bytes, both.** `https://fstv.ca/` → **HTTP 200, 23,892 bytes.**
  ⚠ A finder probing the obvious domain would record this agency as dead. **It is not.**
- Enumerated with **`wp-json/wp/v2/pages`** (LOADED-OK, 711 bytes, **25 pages with `modified`
  dates** — zero search cost).
- **No community-partner page exists** — verified absence at site grain, method = full wp-json page
  enumeration (25 of 25 slugs read). The nearest thing is `/about-us/crisis-resources/`, which
  lists **Reach Out** (already carried): *"Reach Out is a free, 24/7, confidential mental health and
  addictions support and services line for people living in **Elgin, Middlesex and Oxford and
  London**."*
- ⭐ **What the FSTV leg DID yield — a Developmental Services arm the sweep does not carry:**
  - *"Family Service Thames Valley's **Community Integration Program (Developmental Services)**
    supports **children, adults and their families who have a developmental disability**. We help
    link people to community resources, support planning and advocacy, and provide limited
    non-financial support."* (`/developmental-services/`, LOADED-OK)
  - ⚠⚠ **A THIRD PASSPORT DELIVERER.** `/developmental-services/passport-program-services/` —
    **LOADED-OK, 21,786 bytes**: *"**Family Service Thames Valley can help families manage their
    Passport funding through coordination of supports, hiring and supervising support staff and
    managing the Passport funding** according to the Ministry … guidelines."* And the referral
    route, verbatim: *"If you currently have Passport funding and are looking for coordination
    support, please contact **Community Services Coordination Network (CSCN) at 1-877-480-2726**.
    **We receive referrals through CSCN.**"*
    **The sweep currently records CSCN as the Passport agency and VON Middlesex-Elgin as an
    administering body at an 8% fee. FSTV is a third body doing Passport coordination in this area,
    and it is reached through the SAME CSCN number `04_provlocal` already carries.** Flagged as a
    completion to the Passport picture, not a correction.
  - Also `/developmental-services/family-services/` and `/individual-services/` (both LOADED-OK,
    modified 2023-12-06) — worked only to title level, declared.
- **FSTV contact, first-party:** **500 South Street, Suite 2, London, ON N6B 1C3 · 519-433-0183 ·
  reception@fstv.ca** · charitable no. **107376154RR0001**.
- **Currency evidence:** `/interim-executive-director-appointment/` **modified 2026-03-31** and
  `/board-of-directors-announcement/` **2026-02-26** — ⚠ **the agency is between executive
  directors as of March 2026.** Worth knowing before quoting staff contacts.
- **Already carried?** `04_provlocal` carries FSTV's **Adult Protective Service Worker (APSW)**.
  The **Community Integration Program** and the **Passport coordination service** are new.


---

# HUNT RECORD

## Scope reminder
Sub-finder of modality **06_snowball**, assignment = **the four SEAC / CCÉS member-association
rosters** for the City of London + the eight Middlesex lower-tier municipalities, plus each board's
transition guide / special-education plan agency appendix, plus (budget permitting) the Merrymount /
All Kids Belong and Family Service Thames Valley roster surfaces. **All three deliverables were
completed.** Model: **Opus (claude-opus-5)**, named explicitly by my parent. **Sub-agents spawned:
NONE** (I was forbidden to spawn any).

## ⚠ SEARCH BUDGET — MANDATORY LINE
**I did NOT run out of search. I did not use ANY of it: WebSearch calls = 0.**
Every source in this file was reached by **direct URL probing, robots/sitemap enumeration, CMS REST
endpoints (`wp-json`), PDF extraction and DNS**. The task warned the ~200-call WebSearch ceiling is
shared across the whole agent tree; **this sub-finder returned its entire share unspent.** Zero
searches also means zero exposure to the London/Middlesex/Newbury UK-namesake poisoning the brief
warns about — nothing in this file came from a keyword result set that could have been silently
mis-targeted.

## The method that made that possible (reusable)
1. `robots.txt` on all four boards **first**. It cost 4 calls and it identified every platform:
   TVDSB = Umbraco + a `sitemap-xml/` path, **LDCSB = Edlio (leaked in its own 404 comment)**,
   Viamonde = TYPO3, Providence = Edlio.
2. Sitemap or nav-tree enumeration, never site search. TVDSB's sitemap alone = **6,702 URLs**.
3. Each board's **special-education PLAN PDF** is where the roster and the agency appendix actually
   live — not the SEAC web page. Three of the four boards' rosters came out of a PDF.
4. `wp-json/wp/v2/pages` for the two WordPress agencies (ESWO 73 pages, FSTV 25 pages) — full page
   inventories with `modified` dates, zero search cost.
5. `dig` when a domain probe failed. It converted "tvseac.ca is dead" into
   "**tvseac.ca is a mail-only domain and `chair@tvseac.ca` is a live route**."

## Every source loaded, with what it returned — INCLUDING THE EMPTY ONES
### Board surfaces
| URL | Result |
|---|---|
| `tvdsb.ca/robots.txt` | 200, 154 b — named `sitemap-xml/` |
| `tvdsb.ca/sitemap.xml` | 200 (works despite robots naming another path) |
| `tvdsb.ca/sitemap-xml/` | **200, 1,467,066 b, 6,702 `<loc>`** |
| `tvdsb.ca/programs/special-education/special-education-advisory-committee/` | 200, 100,817 b |
| `…/media/kdeouhuy/seac-community-partners-info.pdf` | **200, 334,691 b, 6 pp** |
| `…/media/kw3penle/seac-handbook-as-amended-march-2021-complete.pdf` | **200, 372,935 b, 14 pp** |
| `…/media/kmwofmkp/seac_brochure-interactive.pdf` | 200, 769,671 b (downloaded, not mined — the handbook superseded it) |
| `tvdsb.ca/our-board/plans-and-reports/special-education-plan/` | 200, 129,505 b |
| `…/media/trjmvsqk/tvdsb-26-27-final-special-education-plan.pdf` | **200, 2,277,606 b, 125 pp** — the live roster |
| `tvdsb.ca/programs/special-education/special-education-resources/` | 200, 92,663 b — 15 parent PDFs |
| `tvdsb.ca/…/education-and-community-partnership-programs-ecpp/` | **200, 96,614 b — the ECPP agency directory** |
| `tvdsb.ca/parents/mental-health-and-well-being/community-partners/` | 200, 98,343 b — ⚠ **EMPTY for my purpose: it names NO external agency and carries no external link except an smho-smso.ca policy page.** A "community partners" page with no partners. |
| `ldcsb.ca/robots.txt` | **404** — but the body leaked `prod-cms-static-ca-v2026082101-002.edlio` |
| `ldcsb.ca/sitemap.xml` | **404** · `ldcsb.ca/sitemap` **403** · `/apps/sitemap/` **404** · `/apps/pages/` **404** |
| `ldcsb.ca/` | **200, 32,838 b — FULLY SERVER-RENDERED**, complete mega-menu in markup |
| `ldcsb.ca/…uREC_ID=1076477` (Special Education) | 200, 33,790 b |
| `ldcsb.ca/…uREC_ID=1080359&pREC_ID=1361363` (SEAC) | **200, 28,313 b — roster + ten 2026-27 dates** |
| `ldcsb.ca/…pREC_ID=1398274` (Transitioning out of High School) | **200, 41,919 b — the best artefact in this file** |
| `22.files.edl.io/fd72/…/Special Education Plan 2026-2027` | **200, 1,506,671 b, 72 pp** |
| `ldcsb.ca/…uREC_ID=1076314&pREC_ID=1359766` (Board + Committee Meetings) | 200, 25,930 b — nothing SEAC-specific |
| `csviamonde.ca/robots.txt` | 301 → 200, `Allow: /` |
| `csviamonde.ca/sitemap.xml` → `/sitemap/pages/sitemap.xml` | **200, 434 URLs** |
| `csviamonde.ca/sitemap_index.xml` | 404 (TYPO3) · `csviamonde.ca/wp-json/wp/v2/types` **404** (correctly — not WordPress) |
| `csviamonde.ca/gouvernance/calendrier-du-comite-enfance-en-difficulte` | **200, 16,889 b — every CCÉS pack + procès-verbal** |
| `csviamonde.ca/services/enfance-en-difficulte` | 200, 15,043 b |
| `…/Documentation_des_Comites/1._Documents_du_9_juin_CCES_Rencontre_10.pdf` | **200, 18,870,751 b, 101 pp — the roster** |
| `…/Plan_annuel_de_l_Education_specialisee_CSViamonde_2026_v2.pdf` | **200, 5,605,728 b, 104 pp** |
| `cscprovidence.ca/robots.txt` | 200 — ⚠ **self-contradictory** (`Disallow: *` then a later `User-agent: * / Disallow:`) |
| `cscprovidence.ca/sitemap.xml` | 200, 500 URLs · `sitemap_index.xml` **404** (Edlio) |
| `cscprovidence.ca/` | 200, 34,613 b — server-rendered |
| `cscprovidence.ca/…pREC_ID=1368264` (Comités du conseil) | 200, 16,103 b — trustees only |
| `cscprovidence.ca/…uREC_ID=1122244` ("Partenaires communautaires") | 200, 15,617 b — ⚠ **a SPONSORSHIP page, not a partner list** |
| `cscprovidence.ca/…pREC_ID=1368328` (Éducation spécialisée) | 200, 16,502 b |
| `cscprovidence.ca/…pREC_ID=1368276` (Plans et rapports) | 200, 18,292 b |
| `22.files.edl.io/6928/…/Plan annuel ÉS` | **200, 14,954,146 b, 130 pp — the CCÉS roster** |

### Agency own-site leg
| URL | Result |
|---|---|
| `epilepsysupport.ca/` | **301 → `epilepsyswo.ca/`**, 200, 25,881 b |
| `epilepsyswo.ca/contact/` | 200, 24,827 b — ⚠ the London address is gone, office now St. Thomas |
| `epilepsyswo.ca/wp-json/wp/v2/pages?per_page=100` | 200, 2,860 b — **73 pages with modified dates** |
| `epilepsyswo.ca/wp-json/…&_fields=slug,content` (all 73 at once) | ⚠ **HTTP 000 / timeout** — the payload is too big. Fixed by fetching **one slug at a time**; all six succeeded. *(A silent-failure note: a 000 here reads like a block and is actually a size problem.)* |
| `ldalondon.ca/` · `/sitemap.xml` · `/aboutus` · `/parent-services` · `/summer-camps` · `/programsandservices` | all **200**, 34,156 / 9,985 / 29,592 / … b |
| `ldsa.ca/` · `/pages/about` · `/pages/resources` | **200** — 36,436 / 29,592 / 31,315 b |
| `ldsa.ca/pages/bursaries` | ⚠ **404, even though the site's own footer links to it.** The bursary lives on `/pages/resources`. |
| `londondownsyndrome.ca` · `londondsa.ca` · `londondownsyndromeassociation.ca` · `ldsa.on.ca` · `downsyndromelondon.ca` | **HTTP 000 ×5** — none resolve |
| `voicefordeafkids.com/` | 200, 11,143 b |
| `fasdelmo.wordpress.com/` | 200, 23,970 b |
| `tvseac.ca/` and `www.tvseac.ca/` | **HTTP 000 ×2** → `dig`: **no A record, MX = outlook.com. Mail-only domain.** |
| `ycfc.ca/` and `www.ycfc.ca/` | **404 ×2**, body = Wix **`ConnectYourDomain Error`** |
| `ddchealthservices.com/adult-day-program/developmental-services` | 200, 25,508 b |
| `allandevery.ca/` | 200, 39,885 b · `allandevery.ca/education-fund` **404** (its own nav item) |
| `lifeskillscentre.ca/services` | 200, 9,813 b |
| `ourplacerespite.com/` | 200, 216,792 b (Elgin — not worked) |
| `merrymount.on.ca/` · `/sitemap.xml` · `/community-partners` · `/akb-resources` | 200 — 39,777 / 13,915 / 24,403 / 25,833 b |
| `allkidsbelong.ca` · `www.allkidsbelong.ca` · `allkidsbelong.on.ca` | **HTTP 000 ×3 — no independent domain** |
| `familyservicethamesvalley.com` and `www.…` | **HTTP 000 ×2 — the domain in my task brief is dead** |
| `fstv.ca/` | 200, 23,892 b — **the real domain** |
| `fstv.ca/wp-json/wp/v2/pages?per_page=100` | 200, 711 b — **25 pages, full inventory** |
| `fstv.ca/developmental-services/passport-program-services/` | 200, 21,786 b |

## Blocks encountered, and how I got round them (or didn't)
1. **LDCSB "JS-rendered"** (asserted in my task brief) — **refuted.** Three sitemap-class 404/403s
   made it *look* closed; the home page serves the full nav in HTML. Route: read the 404 body →
   identify Edlio → walk the mega-menu. **Cost: 1 extra call.**
2. **Viamonde "JS-rendered"** — **refuted.** `robots.txt` is `Allow: /` and points at a working
   sitemap index.
3. **ESWO wp-json bulk fetch → HTTP 000.** Not a block: an oversized response. Per-slug fetches
   worked. **New entry for the shared trap list: a 000 on a `wp-json` bulk call with `content` in
   `_fields` is a SIZE failure, not a WAF.**
4. **`ycfc.ca` Wix ConnectYourDomain 404** — not got round. Recorded as **unsettled**, explicitly
   NOT as a dissolution, per the brief's rule.
5. **`familyservicethamesvalley.com` / `allkidsbelong.ca` HTTP 000** — got round by trying the short
   domain (`fstv.ca` worked) and by finding AKB inside its parent's site.
6. **`cscprovidence.ca` robots.txt is self-contradictory.** Recorded; I kept volume low
   (10 requests total to that host) and took everything from its own published PDF.
7. **`ldsa.ca/pages/bursaries` 404 from the site's own nav** — got round by reading `/pages/resources`.
8. **`allandevery.ca/education-fund` 404 from its own nav** — not got round; the fund may not exist.
9. **eSCRIBE:** ⚠ **not applicable and not attempted.** My task gave a detailed eSCRIBE
   GET-vs-POST tip, but **none of the four school boards uses eSCRIBE or BoardDocs** — TVDSB uses
   Umbraco + a `calendar.tvdsb.ca` app, LDCSB and Providence use Edlio, Viamonde uses TYPO3.
   **Every agenda and every set of minutes I needed was a directly-linked PDF.** I record this so
   the next agent does not spend calls looking for an eSCRIBE portal that is not there.
10. **The 211 family:** never touched. Not needed — no candidate in this file came from an index.

## Verified absences — each with GRAIN · METHOD · SOURCE
1. **Csc Providence's CCÉS is not a member-association roster.**
   *Grain:* the committee's own membership list. *Method:* full read of the board's Plan annuel ÉS
   §16 (pp.121–124). *Source:* the board's own statement — *"Les parents siégeant au comité
   consultatif sont parents d'élèves identifiés et **non nécessairement affiliés à un organisme ou
   association**."* This is a positive finding, not a failed search.
2. **Merrymount publishes no disability community-partner list.**
   *Grain:* the page titled "Community Partners" plus the AKB resources page. *Method:* full
   sitemap enumeration (13,915 b) + full text/link extraction of both pages. *Source:*
   `merrymount.on.ca/community-partners`, which names exactly one partner (a pregnant/parenting
   teen school program).
3. **Family Service Thames Valley publishes no community-partner page.**
   *Grain:* the whole site. *Method:* **complete `wp-json` page enumeration — 25 of 25 slugs**, not
   a keyword search. *Source:* `fstv.ca/wp-json/wp/v2/pages`.
4. **All Kids Belong has no independent web domain.**
   *Grain:* the domain namespace. *Method:* three DNS/HTTP probes, all HTTP 000. *Source:* AKB
   content exists only under `merrymount.on.ca/all-kids-belong-program` and `/akb-resources`.
5. **TVDSB's "Mental Health Community Partners" page names no community partner.**
   *Grain:* that one page. *Method:* full link extraction — the only external link is a policy page
   on `smho-smso.ca`. *Source:* `tvdsb.ca/parents/mental-health-and-well-being/community-partners/`.
6. **TVDSB's SEAC is running BELOW its statutory maximum.** *Grain:* the committee. *Method:* the
   board's own count in a 2026 document. *Source:* *"as of 2026 there are **eight (8) local
   associations**"* against a maximum of twelve.
   ⚠ **Recall-loss note the brief requires:** absences 2, 3 and 5 are about *pages*, not about the
   world. With the 211 family withdrawn as a discovery instrument, I cannot test "is there a London
   disability agency that appears only in an index's eligibility prose"; the measured 37–76% of
   index records whose disability hook lives only in eligibility text is **not reachable from board
   rosters**, which name only bodies that chose to sit on a committee. **This file's recall is
   biased toward organised, self-advocating parent associations and away from small service
   providers.** State that when reading its absences.

## Corrections to my own task brief (both sides quoted, per the rule)
| Brief said | What I measured |
|---|---|
| "LDCSB … its own site is JS-rendered and returned nothing to curl or r.jina.ai" | `HTTP 200, 32,838 bytes` of server-rendered HTML with the full nav |
| "Conseil scolaire Viamonde … JS-rendered in an earlier pass" | `robots.txt` = `Allow: /`; sitemap = 434 URLs; every CCÉS PDF directly linked |
| "eSCRIBE tip … GET returns iTotalRecords:0 while a hidden POST returns real results" | **No board here runs eSCRIBE.** Tip unused — recorded so it is not re-attempted |
| "Family Service Thames Valley community-partner pages" | `familyservicethamesvalley.com` **does not resolve**; the live domain is **`fstv.ca`**, and it has **no** community-partner page |

## OPEN ITEMS — named gaps, not unfinished work  {#open}
1. **Robarts School for the Deaf: day school or residential?** TVDSB's 2026-27 plan says *"Robarts
   School for the d/Deaf in London is a **day school** serving Western Ontario"*; LDCSB's 2026-27
   plan says Provincial Schools *"Provide **residential facilities five days per week** for those
   students who do not live within reasonable commuting distance."* **For a Strathroy or Parkhill
   family this is the whole answer.** Neither school's own site was loaded — that is the next step.
2. **Amethyst / Robarts own-site leg not done.** I have address, phone, catchment, admission route
   and a dated enrolment count, all from three boards — but **nothing from the schools themselves**.
   (`ontario.ca/page/provincial-and-demonstration-schools` or `pdsbnet.ca` would settle it.)
3. **Youth Centre for Change** — liveness unsettled; its domain is a broken Wix connect. Try Wayback
   CDX and the CRA charity register before anyone records it either way.
4. **ESWO's "Wacky Wednesday Summer Camp" and "Game On"** — named in site navigation but **absent
   from the 73-page `wp-json` inventory**. Either unpublished pages or a stale menu. A summer camp
   for children with epilepsy would be a strong row; unresolved.
5. **"Community-School Transitions" resource (parent + service-provider versions), Student Support
   Leadership Initiative** — named in LDCSB's plan, **not hyperlinked anywhere**. Worth one chase.
6. **"Passages" transition fair** — mechanism and hosts confirmed for 2026-27; **the next date is
   not published.** `boardservices@tvdsb.ca` or `chair@tvseac.ca` would get it.
7. **London Autism and Disabilities Group** — a SEAC member-at-large with **"No email"** in the
   board's own 2026 table and two named people. Cannot be resolved from public sources; needs a
   phone call, or acceptance that it is out of scope as an informal group.
8. **Diversified Dynamic Care** — the developmental-disability vs seniors overlay on one page, plus
   ©2023, plus for-profit status. **Do not ship without a phone call.**
9. **The LifeSkills Centre has no published address.** Phone 519-680-3808 only.
10. **Autism Ontario London vs Autism Ontario Western Region** — three board documents, three
    renderings, two different postal codes. `autismontario.com/london` must be loaded before any URL
    is stored.
11. **CSCN suite number conflict** — TVDSB's plan and the TVDSB partner pack both say **Suite 750**;
    **Viamonde's plan says "bureau 705"**. One digit-swap; someone should settle it. {#x2}

## Out-of-scope things I tripped over (one line each, per the brief)
- **CAS of London & Middlesex** — SEAC additional member; child protection, no disability hook.
- **Thames Valley Council of Home & School Associations** (tvchsa.com) — parent body, not disability.
- **Thames Valley Alternative Secondary School** — pregnant/parenting students, sited at Merrymount.
- **Wellkin (Springfield), Community Living Tillsonburg, Child Oxford, WDDS, VON Oxford, Pathways
  Health Centre (Sarnia), Children First (Windsor), Children's Treatment Centre Chatham-Kent,
  Hôtel-Dieu Grace, Contact Niagara, Centre francophone du Grand Toronto, Sunbeam, ROCK, DCAFS,
  Contact Hamilton** — all named on the boards' lists, **all outside London/Middlesex.** Listed so
  the next agent does not chase them.
- **Ernest C. Drury (Milton), Sir James Whitney (Belleville), W. Ross Macdonald (Brantford),
  Sagonaska (Belleville), Trillium (Milton), Centre Jules-Léger (Ottawa)** — out-of-area provincial
  schools. Only **Robarts** and **Amethyst** are in London.
- **CICE / Fanshawe** — already being worked by the sibling file `06_snowball_sub_dd.md`; noted
  from LDCSB's page but **not duplicated here.**

## Helper files (namespaced per the brief, never bare /tmp)
`/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/sub_seac/`
— holds every HTML and PDF above plus the extracted text (`tv_sep.txt`, `ldcsb_sep.txt`,
`via_plan.txt`, `prov_planES.txt`, `handbook.txt`), so a verifier can re-read without re-fetching.

## Repo pre-check (run before anything was flagged as new)
`grep -i` against `data/local_resources.csv` and `data/programs.csv` for: Epilepsy · Learning
Disabilit · LDA · VOICE · Fetal Alcohol · FASD · OPACC · Bright Children · Home & School ·
Children's Aid · Merrymount · All Kids Belong · SCIP · Tandem · HOPE · Snoezelen · Leisure ·
Amethyst · Robarts · demonstration school · Provincial School · Sagonaska · Trillium Demonstration ·
W. Ross Macdonald · Ernest C. Drury · Youth Centre for Change · ycfc · Madeline Hardy · Sutton ·
Wellkin · Humana · Down Syndrome · Inclusion Action · N'Amerind · Oneida · Munsee · Chippewas of the
Thames · Boniferro · tvseac · Visually Impaired Children · Bluewater Respite · Diversified Dynamic ·
Goodwill · L'Arche · Our Place Respite · All & Every · Forward House · Life Skills Centre ·
Employment Solutions · Horizons · CICE · Fanshawe.
**Two useful precedents came out of it:** (a) the ABC/giftedness reject is already adjudicated in
the repo and I applied it; (b) the project already ships **three** Down Syndrome associations and a
**SEAC-and-its-member-associations row (`loc_ycdsb_seac`)** — so §C18 and this whole file have a
shipping row shape to fill. Cross-file dedup was additionally run with
`grep -lic '<name>' notes/w1_pool/london/findings/*.md` before any §C2x candidate was written up.

## Tool-call count and duration
**≈78 tool calls**, of which **0 WebSearch**. Roughly 1 hour of wall-clock. Output file re-saved
**5 times** during the run (stub → after TVDSB → after the other three boards → after the live
TVDSB roster + ECPP → final), per the brief's unconditional write-early rule.

## COUNTS BY CONFIDENCE
- **HIGH (4):** London Down Syndrome Association (§C18) · LDA London Region (§C3) · Epilepsy
  Southwestern Ontario (§C2) · Amethyst School (§C11/§C11b).
- **MEDIUM-HIGH / MEDIUM (10):** Robarts School for the Deaf (§C10) · Robarts Home Visiting
  Program (§C12) · "Passages" transition fair (§C13) · Viamonde special-needs summer camp, London
  site (§C15) · SCIP/PIEC (§C16) · Vanier HOPE parent peer support (§C5.2) · Tandem 24/7 line
  (§C5.3) · Madeline Hardy + W.D. Sutton schools (§C22) · Humana Parkhill Therapeutic Care
  Residence (§C25) · Diversified Dynamic Care, Arva (§C27).
- **LOW-MEDIUM / LEADS (9):** FASD ELMO (§C7) · Youth Centre for Change (§C24) · All & Every
  (§C28) · The LifeSkills Centre (§C29) · Community Living London's seven children's services
  (§C1) · FSTV Community Integration Program + Passport coordination (Part 9) · London Autism and
  Disabilities Group (§C8) · Community-School Transitions resource (§C14) · the four
  First-Nations-in-Middlesex leads incl. the SEA-equipment route.
- **EXPLICIT REJECTS, recorded so they are not re-chased (5):** Association for Bright Children
  (giftedness — repo precedent quoted) · VOICE (Oakville HQ, no London presence) · OPACC
  (provincial, 705 area code) · Ontario Parents for Visually Impaired Children (613 area code) ·
  FASDWorld (Windsor-side lead, not the in-area FASD body).
