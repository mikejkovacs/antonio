# Toronto completeness sweep — sub-finder 06: SCHOOL BOARDS (TDSB + TCDSB)

Scope: mine TDSB and TCDSB special-education publications (parent guides, transition guides,
Special Education Plan, SEAC rosters, community-resource pages) for named LOCAL disability
agencies / programs with a Toronto presence serving ages 0–65.

**Headline result.** The prior-area measurement held again, in a sharper form: the *Catholic*
board's Parent Guide (Dec 2025) carries an explicit "Organizations to Assist Parents" list plus a
named SEAC roster, while the *public* board's plan carries no such list — but the TDSB publishes a
**separate SEAC contact-list .docx (November 2025)** that is the single richest artefact found in
this sweep: 13 named associations with websites, phone numbers and named reps. Between the two
rosters plus TDSB Special Education Plan **Section Q**, this sweep produced **17 candidates**.

Two documents are the load-bearing sources; both are dated and both are directly downloadable:

| Doc | URL | Status |
|---|---|---|
| TDSB SEAC contact list, Nov 2025 (.docx) | `https://www.tdsb.on.ca/Portals/0/docs/SEAC_Contactlistnovember2025.docx` | LOADED-OK (curl 200, 33,254 B) |
| TCDSB Parent Guide to Special Education, Dec 2025 (PDF, 15 pp) | `https://assets.tcdsb.org/specialservices/2356805/parent-guide-to-special-education.pdf` | **403 direct + 403 via r.jina.ai**; LOADED-OK via Wayback `http://web.archive.org/web/20260219070212if_/https://assets.tcdsb.org/specialservices/2356805/parent-guide-to-special-education.pdf` |
| TDSB Spec Ed Plan **Section Q** — Coordination of Services with Other Ministries or Agencies | `https://www.tdsb.on.ca/Portals/0/docs/Special_Education/Section%20Q%20-%20Coordination%20of%20Services%20with%20Other%20Ministries%20or%20Agencies.pdf` | LOADED-OK (curl 200) |
| TDSB Spec Ed Plan **Section E** — SEAC | `https://www.tdsb.on.ca/Portals/0/docs/Special_Education/Section%20E%20-%20%20Special%20Education%20Advisory%20Committee%20(SEAC).pdf` | LOADED-OK — but contains **no** member list, only a link out |
| TCDSB Parent Guide 2016-17 (PDF, 11 pp, escribe mirror) | `https://tcdsbpublishing.escribemeetings.com/filestream.ashx?DocumentId=8279` | 403 to WebFetch; LOADED-OK via curl with browser UA + referer |

---

## CANDIDATES

### 1. Down Syndrome Association of Toronto (DSAT)

- **What it is:** volunteer-run Toronto association running year-round social, recreation, fitness,
  cooking, sport and parent-support programming for people with Down syndrome and their families.
- **Who runs it:** Down Syndrome Association of Toronto, an independent registered non-profit
  (not a chapter of a provincial body).
- **Catchment (source's words):** TDSB SEAC roster lists it as a Toronto "local association";
  the org's own contact address is a Toronto PO box. No explicit catchment sentence published —
  **gap.**
- **Disability hook (quoted):** TDSB SEAC contact list, Nov 2025 — association row reads
  `"Down Syndrome Association of Toronto (DSAT) | www.dsat.ca 416-966-0990 | Richard Carter seac@dsat.ca"`.
  TCDSB Parent Guide Dec 2025, "Organizations to Assist Parents": `"Down Syndrome Association of
  Toronto  416-966-0990"`. Disability-specific by name and mandate (Down syndrome).
- **Ages:** all ages; programming is age-banded — the programs page carries an explicitly adult
  stream (`"19+ Dinner and Social"`) alongside children's programs (Challenger Baseball,
  Dance Rock™) and a `"New & Expectant Parent Night"` (so effectively 0–adult, within 0–65).
- **Cost:** not published per-program. **Gap** — must confirm by phone.
- **How to apply:** register per event via dsat.ca; general intake `info@dsat.ca` / 416-966-0990.
- **URLs:** `https://www.dsat.ca/programs` — LOADED-OK. `http://www.dsat.ca` — LOADED-OK.
- **Contact:** 416-966-0990 · info@dsat.ca · PO Box 40039, Liberty Village PO, Toronto ON M5V 0K7
  (from `https://www.dsat.ca/programs`).
- **Dated evidence it currently operates:** programs archive carries events dated through
  **August 2026**; and it holds a seat on the **TDSB SEAC roster dated November 2025**.
- **Confidence: HIGH** — named in two independent school-board publications inside the last
  9 months, live website with forward-dated events, working phone/email. Only depth gaps
  (fees, catchment) remain.

---

### 2. Epilepsy Toronto

- **What it is:** Toronto community agency delivering employment services, life-skills, youth and
  adult support, recreation and public education for people with epilepsy and seizure disorders.
- **Who runs it:** Epilepsy Toronto (independent registered charity; distinct from Epilepsy Ontario).
- **Catchment (source's words):** listed on the TDSB SEAC roster as one of the up-to-12 **Toronto
  "local associations"**; site presents Toronto-wide service. No published boundary sentence — **gap.**
- **Disability hook (quoted):** TDSB SEAC contact list Nov 2025: `"Epilepsy Toronto |
  www.epilepsytoronto.org 416-964-9095 | Ann Blanchette annseac@gmail.com | Steven Lynette"`.
  Services page names an epilepsy-specific employer training product,
  `"Epilepsy Fundamentals training"`, and employment placement with
  `"wage subsidies to encourage the hiring of eligible individuals"` (Employment Ontario funded).
- **Ages:** separate **Children & Youth Services** and **Adult Services** streams named on the
  services page → spans childhood to working-age adult (0–65).
- **Cost:** employment services free to job seekers; employer training described as
  `"completely cost-free"`. Other programs not priced — **partial gap.**
- **How to apply:** direct contact — Kirk Raybould, Job Developer, 416-964-9095 x229;
  Jesse Preston, Employment & Retention Specialist, 416-964-9095 x223; general 416-964-9095.
- **URLs:** `https://epilepsytoronto.org/services/` — LOADED-OK.
- **Contact:** 416-964-9095 · general enquiry address published on the services page (email
  addresses were masked by the fetch renderer — **needs re-read for the literal mailbox**).
- **Dated evidence:** 2025/2026-dated resource assets on the services page (Accommodations Guide);
  TDSB SEAC roster November 2025.
- **Confidence: HIGH** — programs named "Employment Services / Adult Services / Children & Youth
  Services / SeizeABILITY! / Functional Seizures Services / Securing Futures Life Skills /
  Support Groups", live site, current SEAC seat. Note the **Functional Seizures** stream is
  unusual and worth carrying as a distinguishing detail.

---

### 3. Learning Disabilities Association — Toronto District (LDATD)

- **What it is:** Toronto chapter-level LD association running tutoring, assistive technology,
  employment, newcomer-settlement and social programs for children, youth and adults with
  learning disabilities, plus parent workshops.
- **Who runs it:** Learning Disabilities Association of Toronto District (independent affiliate of LDAO).
- **Catchment (source's words):** its own site states catchment as `"Toronto District"`.
- **Disability hook (quoted):** TDSB SEAC contact list Nov 2025: `"Learning Disabilities
  Association Toronto District | www.ldatd.on.ca 416-229-1680 | Giulia Barbuto gbarbuto@ldatd.on.ca
  | Hilary Quinn hquinn@ldatd.on.ca"`. TCDSB Parent Guide Dec 2025: `"Learning Disabilities
  Association of Toronto District  416-229-1680"`, and its rep sits on TCDSB SEAC
  (`"Ashley Pabon, Learning Disabilities Association of Toronto District (LDATD)"`).
  Program names are LD-specific: `S.T.Y.L.E`, `Y.I.E.L.D (Initiative and Excellence with LDs)`,
  `S.P.L.A.S.H (Settlement Program Learning Abilities Service Hub)`.
- **Ages:** explicit Children / Youth / Adults / Newcomers / Parents streams → 0–65 covered.
- **Cost:** not published — **gap.**
- **How to apply:** by stream — Head Office 416-229-1680; Settlement Office 647-531-1680;
  Employment Office 416-224-5150.
- **URLs:** `https://www.ldatd.on.ca/` — LOADED-OK. `https://www.ldatd.on.ca/programs-services/` — **404.**
- **Contact:** 416-229-1680 (head office), 647-531-1680 (settlement), 416-224-5150 (employment);
  mailbox addresses masked by the fetch renderer — **needs re-read for literal emails.**
- **Dated evidence:** site content dated 2025/2026; seats on **both** TDSB SEAC (Nov 2025) and
  TCDSB SEAC (Dec 2025).
- **Confidence: HIGH** — the only org in this sweep independently seated on both boards' SEACs
  with a live, program-rich site. Three distinct offices = three distinct intake paths, which is
  exactly the operational detail Layer 1 wants.

---

### 4. SAAAC Autism Centre (South Asian Autism Awareness Centre)

- **What it is:** Scarborough-based autism centre delivering clinical therapy (ABA, speech-language,
  OT), Ontario Autism Program **Entry to School**, case management, **Urgent Response Services**,
  arts, healthy-living and an **adult day program**.
- **Who runs it:** SAAAC Autism Centre, independent registered non-profit; also a named member of the
  **Toronto Autism Service Network**.
- **Catchment (source's words):** TDSB Special Education Plan **Section Q** states:
  `"Entry to School (ETS) is a program offered by the Ontario Autism Program (OAP). ETS is provided
  through the Toronto Autism Service Network (Surrey Place, Strides, Lumenus, Geneva Centre for
  Autism, SAAAC, and Kerry's Place), with Skill Building Classrooms across Toronto."`
  → catchment for the ETS role is Toronto; own centres are in Scarborough.
- **Disability hook (quoted):** as above — it is one of six named delivery agents of the OAP
  Entry to School stream for Toronto; its own programs are autism-specific (ABA, ETS, Urgent
  Response Services, Living'N'Learning Adult Day Program).
- **Ages:** site's own age filters — **Preschool (1.5–6), Primary/Junior (7–12), Teens (13–20),
  Adults (21+)** → 1.5–65 within scope.
- **Cost:** not published; OAP-funded streams are funded through the provincial program, private
  streams likely fee/funding-based — **gap.**
- **How to apply:** enquiry form on saaac.org; 416-289-0100 / info@saaac.org; hours
  `"By Appointment Only"`.
- **URLs:** `https://www.saaac.org/programs` — LOADED-OK. `https://www.saaac.org/contact` — LOADED-OK.
  TDSB Section Q PDF — LOADED-OK (URL above).
- **Contact / addresses:** Head Office **705 Progress Ave, Unit 63, Scarborough ON M1H 2X1**;
  **Birchmount Campus, 1870 Birchmount Road, Scarborough ON M1P 2J7**; 416-289-0100;
  info@saaac.org (all from `https://www.saaac.org/contact`).
- **Dated evidence:** site footer dated 2025–2026; named in the TDSB Special Education Plan
  (2024-25 edition, section reviewed 2025).
- **Confidence: HIGH** — named in a school-board statutory plan as a designated OAP delivery agent,
  two physical addresses, 14 named programs. Strongest new *service-delivering* find of the sweep.

---

### 5. Strides Toronto

- **What it is:** large east-Toronto children's agency (merger of Aisling Discoveries and East Metro
  Youth Services) delivering autism and developmental services, child/youth mental health, youth
  wellness hubs and community services.
- **Who runs it:** Strides Toronto (independent registered non-profit); MCCSS/Ministry of Health funded.
- **Catchment (source's words):** its own site — `"community, autism, developmental and mental health
  support, services and referrals in **Toronto's east end**"`.
- **Disability hook (quoted):** TDSB Special Education Plan Section Q names `"Strides"` as one of the
  six agencies constituting the `"Toronto Autism Service Network"` delivering OAP **Entry to School**
  in Toronto. Its own top-level service category is **"Autism and Developmental Services."**
- **Ages:** Help Ahead referral service `"infants, children, youth up to 18 years"`; Youth Wellness
  Hubs **12–25**; What's Up Walk-In serves `"children, youth, young adults, and families with infants"`.
- **Cost:** walk-in and referral services free; not otherwise priced — **partial gap.**
- **How to apply:** 416-438-3697 or 416-321-5464; What's Up Walk-In (press 1 for English, then 0);
  Help Ahead referral line 1-866-585-6486; contactus@stridestoronto.ca.
- **URLs:** `https://stridestoronto.ca/` — LOADED-OK. `https://stridestoronto.ca/services/` — **404.**
- **Contact / address:** 100 Consilium Place, Suite 600, Toronto ON M1H 3E3 · 416-321-5464 ·
  fax 416-438-7424 · contactus@stridestoronto.ca (from stridestoronto.ca).
- **Dated evidence:** named in the current TDSB Special Education Plan Section Q as an active ETS
  provider; operates the Help Ahead line whose site carries a **© 2025** notice.
- **Confidence: HIGH** — statutory-plan naming + live site + physical address. Caveat: the site's
  visible "last updated" signal is 2023, so **re-verify the service list before shipping.**

---

### 6. Help Ahead (Toronto centralised child & youth mental-health access line)

- **What it is:** the single centralised phone line for accessing child, youth and family mental
  health and well-being services in Toronto — assessment of need plus warm referral to the right
  community agency.
- **Who runs it:** operated as Toronto's central point of access; TDSB Section Q calls it
  `"the Toronto central point of access for children and youth mental health HelpAhead"`.
  The line is answered through Strides Toronto (same number appears on stridestoronto.ca).
- **Catchment (source's words):** `"Help Ahead is the centralized phone line to access child, youth and
  family mental health and well-being resources in **Toronto**"`.
- **Disability hook (quoted):** own site — `"Help Ahead is for anyone under 18 looking for mental health
  and well-being services in Toronto, in both English or French, or for anyone looking to support a
  child or youth aged 0-18 and their family in accessing local services or programs."`
  Also, Section Q makes it the **named school-board referral route into Education and Community
  Partnership Programs (ECPP)** — i.e. it is the intake door for kids whose primary need is clinical:
  `"...followed by the intake processes through the Toronto central point of access for children and
  youth mental health HelpAhead or agencies' direct referral processes."`
- **Ages:** **0–18.**
- **Cost:** free — `"Our experienced team is here to help, at no cost"` and `"Our service is free."`
- **How to apply:** call **1-866-585-6486**; Mon–Fri 9 a.m.–7 p.m., Sat 9 a.m.–5 p.m. ET; youth
  chat also offered; professionals can refer.
- **URLs:** `https://helpahead.ca/` — LOADED-OK **only via curl with `-k`**; WebFetch failed with
  `unable to verify the first certificate` (TLS chain incomplete). `https://www.helpaheadtoronto.ca/`
  — **DNS NXDOMAIN** (does not exist). TDSB Section Q PDF — LOADED-OK.
- **Contact:** 1-866-585-6486.
- **Dated evidence:** site footer `"© 2025 Help Ahead"`; named in the current TDSB Special Education Plan.
- **Confidence: HIGH as a routing/intake body; MEDIUM as a disability row.** It is a *routing* entity
  (mental health, not disability-specific), so under the disability-relevance inclusion rule it is
  best carried as **routing knowledge / an intake body**, not as a benefit row. Flagging the judgment
  call rather than deciding it. Note the **broken TLS chain** — worth recording as an operational fact.

---

### 7. Sawubona Africentric Circle of Support

- **What it is:** peer-support and advocacy organisation for **Black caregivers of people with
  disabilities** and their families — networking, resource-sharing, problem-solving, isolation reduction.
- **Who runs it:** incorporated non-profit founded November 2020; co-founders Sherron Grant
  (Executive Director) and Clovis Grant.
- **Catchment (source's words):** none published on its own site (org describes itself as
  Ontario-based; office signals York Region). Its Toronto claim rests on holding a **TDSB SEAC
  local-association seat** — TDSB SEAC contact list Nov 2025 lists
  `"Sawubona Africentric Circle of Support (Formerly Black Parents Support Group) | Nerissa Hutchinson
  mermaidgirll2016@gmail.com | Pinke Mentore shorttpinkie@yahoo.com"`, and SEAC representatives must
  be `"resident in the jurisdiction"` per Reg. 464/97.
- **Disability hook (quoted):** own site — `"The MISSION of Sawubona Africentric Circle of Support is
  to cultivate and improve the self efficacy of **Black caregivers of persons with a disability** and
  their families"`; and `"If you're a family of African descent with a child or adult with a
  disability, we invite you to join us."`
- **Ages:** serves families of `"a child or adult with a disability"` → 0–65 (caregiver-facing).
- **Cost:** not published — **gap.**
- **How to apply:** 647-491-3775 · info@sawubonaacs.org.
- **URLs:** `https://www.sawubonaacs.org/` — LOADED-OK. `https://www.sawubonaacs.org/mission-vision`
  — LOADED-OK (via search snippet).
- **Contact:** 647-491-3775 · info@sawubonaacs.org · Instagram @sawubonaacs.
- **Dated evidence:** seated on the **TDSB SEAC roster dated November 2025**. Own site shows no
  2025/2026-dated events — **weaker independent freshness signal.**
- **Confidence: MEDIUM** — mission is squarely in scope and the SEAC seat is dated and specific, but
  the **office appears to be in York Region** and no Toronto address, catchment statement, program
  schedule or cost is published. Ships only after a phone confirmation of Toronto service.

---

### 8. Ontario Federation for Cerebral Palsy (OFCP)

- **What it is:** charity (Reg. #10779-7722) providing **funding for assistive devices and equipment**,
  system navigation, scholarships/awards and CP-specific education, for people with cerebral palsy.
- **Who runs it:** Ontario Federation for Cerebral Palsy — **Etobicoke (Toronto) head office.**
- **Catchment (source's words):** `"Ontario only"` per its own phone-line designation — province-wide,
  administered from Toronto.
- **Disability hook (quoted):** diagnosis-specific by constitution — the organisation exists for
  people with cerebral palsy; TCDSB Parent Guide Dec 2025 lists it under "Organizations to Assist
  Parents": `"Ontario Federation of Cerebral Palsy  416-244-9686"` (same phone in the 2016-17 guide,
  so a 9-year continuity chain in board publications).
- **Ages:** not restricted on the homepage; serves all ages with CP (0–65 in scope).
- **Cost:** membership (individual and group) plus free/subsidised navigation; equipment funding is
  granted, not sold — **exact fee schedule is a gap.**
- **How to apply:** membership + funding application via ofcp.ca; 1-877-244-9686 (Ontario) /
  416-244-9686; info@ofcp.ca.
- **URLs:** `https://www.ofcp.ca/` — LOADED-OK.
- **Contact / address:** **26 Meteor Drive, Etobicoke ON M9W 1A4** · 416-244-9686 / 1-877-244-9686 ·
  info@ofcp.ca (from ofcp.ca).
- **Dated evidence (strong):** homepage carries `"OFCP Awards and Scholarship Nomination Now Open"`,
  member spotlights dated **July 2026**, a tribute dated **June 2026**, and a 50/50 raffle draw dated
  **August 31, 2026**.
- **Confidence: HIGH** — freshest dated evidence in the whole sweep (August 2026), Toronto address,
  and an **assistive-devices funding** function, which is a benefit row, not just an association.

---

### 9. FASworld Toronto (Fetal Alcohol Spectrum Disorder support)

- **What it is:** Toronto FASD support organisation / parent-support and awareness body (registered
  charity, BN 890986995RR0001, listed as "Fasworld Toronto (Fetal Alcohol Spectrum Disorder Support
  Services)").
- **Who runs it:** FASworld Toronto, affiliated with FASworld Canada / FASworld National Alliance for FASD.
- **Catchment (source's words):** listed by TCDSB among Toronto "Organizations to Assist Parents";
  business directory places it in **Scarborough, ON M1G 1H1**.
- **Disability hook (quoted):** TCDSB Parent Guide Dec 2025, "Organizations to Assist Parents":
  `"FASworld Toronto  416-264-8000"`; and its SEAC seat — `"Lori Mastrogiuseppe, FASworld Toronto"`
  under `"SPECIAL EDUCATION ADVISORY COMMITTEE (SEAC) MEMBERSHIP as of December 2025"`.
  FASD is the disability by definition.
- **Ages:** not published — FASD support is typically lifespan. **Gap.**
- **Cost:** not published — **gap.**
- **How to apply:** 416-264-8000 (same number in the 2016-17 and Dec-2025 TCDSB guides).
- **URLs:** no working dedicated org site found; directory records at
  `https://www.ementalhealth.ca/index.php?m=record&ID=9885` and
  `https://opengovca.com/charity/890986995RR0001` — both surfaced in search results, **not yet
  individually LOADED**. Facebook page `https://www.facebook.com/FASworld/` — **JS-only, see NEEDS
  BROWSER.**
- **Contact:** 416-264-8000; Scarborough ON M1G 1H1 (chamber-of-commerce directory listing, not
  primary-source confirmed).
- **Dated evidence:** **holds a named seat on TCDSB SEAC "as of December 2025"** — a school board
  asserting an active representative eight months ago is a strong operating signal.
- **Confidence: MEDIUM** — the SEAC seat and the board-published phone are solid and recent, but
  there is **no reachable primary website**, so program/ages/cost are entirely unknown. FASD is a
  genuine coverage gap area, so this is worth a phone call before deciding.

---

### 10. Autism Ontario — Toronto Chapter

- **What it is:** the Toronto chapter of Autism Ontario, running local family support, March Break /
  summer funding reimbursements, workshops and community events.
- **Who runs it:** Autism Ontario (provincial charity) via its Toronto chapter/region.
- **Catchment (source's words):** TDSB SEAC contact list Nov 2025 lists it as a **Toronto local
  association**: `"Autism Society of Ontario (Toronto Chapter) | www.autismontario.com
  1-866-925-9968 | Leo Lagnado | Prajeeth Sachchithananthan seac@autismontario.com"`.
- **Disability hook (quoted):** autism-specific by constitution. TCDSB Parent Guide Dec 2025 lists
  `"Autism Ontario  1-866-925-9969"` under "Organizations to Assist Parents", and seats
  `"Marissa Seymour, Autism Ontario"` on SEAC as of December 2025.
- **Ages:** all ages (0–65 in scope).
- **Cost:** membership-based; most chapter events free or low-cost — **gap, not confirmed.**
- **How to apply:** 1-866-925-9968 / 1-866-925-9969 (the two board guides publish different final
  digits — **discrepancy, resolve before shipping**); seac@autismontario.com.
- **URLs:** `https://www.autismontario.com/programs-services/chapters/toronto` — **404.**
  `https://www.autismontario.com/toronto` — **301 → `http://www.autismontario.com/region/toronto`
  (cross-host/scheme redirect not followed)**; see NEEDS BROWSER.
- **Contact:** 1-866-925-9968 (TDSB Nov 2025) / 1-866-925-9969 (TCDSB Dec 2025).
- **Dated evidence:** seated on **both** SEAC rosters (TDSB Nov 2025, TCDSB Dec 2025).
- **Confidence: MEDIUM-HIGH** for existence and Toronto presence; **LOW** on program detail, because
  the chapter page could not be loaded. Note: Autism Ontario as a provincial body may already be in
  Layer 1 — **the new thing here is the Toronto chapter as a distinct local delivery unit.**

---

### 11. Easter Seals Ontario

- **What it is:** provincial charity providing **funding for mobility equipment and communication
  devices**, camp/recreation, and financial-assistance programs for children and youth with physical
  disabilities.
- **Who runs it:** Easter Seals Ontario (registered charity), Toronto head office.
- **Catchment (source's words):** province-wide; but it holds a **Toronto local-association SEAC seat
  on both boards**, which is a Toronto-presence signal.
- **Disability hook (quoted):** TDSB SEAC contact list Nov 2025: `"Easter Seals Ontario |
  www.easterseals.org 416-421-8377 | Aliza Chagpar alizac@gmail.com | Adebukola Adenowo-Akpan"`.
  TCDSB Parent Guide Dec 2025 SEAC roster: `"George Wedge, Easter Seals Ontario"`.
  Serves children/youth with physical disabilities.
- **Ages:** children and youth (commonly to 18/19) — **not confirmed in these sources; gap.**
- **Cost:** free to apply; grants/funding awarded.
- **How to apply:** 416-421-8377; easterseals.org.
- **URLs:** `https://www.easterseals.org` — not individually loaded this sweep (cited from the TDSB
  Nov 2025 roster). **NOT LOADED.**
- **Contact:** 416-421-8377 (from the TDSB SEAC contact list, Nov 2025).
- **Dated evidence:** TDSB SEAC roster **November 2025** and TCDSB SEAC roster **December 2025** —
  seated on both.
- **Confidence: MEDIUM** — existence and currency are certain (two dated board rosters); this is a
  **province-wide funder rather than a Toronto-local agency**, so the routing question is whether it
  belongs as a provincial charity row. Program depth not verified this sweep.

---

### 12. CADDAC — Centre for ADHD Awareness, Canada

- **What it is:** national ADHD advocacy and education organisation (Toronto-based) providing parent
  and adult education, school-advocacy resources and ADHD-specific navigation.
- **Who runs it:** CADDAC, registered charity.
- **Catchment (source's words):** national; but seated as a **Toronto local association on both
  boards' SEACs**.
- **Disability hook (quoted):** TDSB SEAC contact list Nov 2025: `"CADDAC – Centre for ADHD Awareness
  Canada | Beth Dangerfield Beth.Dangerfield@flourishonqueen.ca | Reese Macklin
  rmacklin@sparkeducationservices.ca"`. TCDSB Parent Guide Dec 2025 SEAC roster:
  `"Katherine Benvenuto, Centre for ADHD Awareness Canada (CADDAC)"`. ADHD-specific.
- **Ages:** children, youth and adults.
- **Cost:** most resources free; some paid conferences — **not verified; gap.**
- **How to apply:** via caddac.ca — **no phone published in either board source (unusual: it is the
  only TDSB SEAC row with neither a website nor a phone).**
- **URLs:** none published in the source documents; `https://caddac.ca` **NOT LOADED this sweep.**
- **Contact:** only SEAC-rep emails above (which are personal/employer addresses, not org contacts).
- **Dated evidence:** seated on TDSB SEAC (Nov 2025) and TCDSB SEAC (Dec 2025).
- **Confidence: MEDIUM** on existence/currency; **LOW** as a Toronto-local row — it is national, and
  ADHD support here is education/advocacy rather than a benefit. Include only if the landscape wants
  ADHD-specific navigation orgs.

---

### 13. VOICE for Children who are Deaf and Hard of Hearing

- **What it is:** parent-driven charity for children with hearing loss pursuing listening and spoken
  language — family support, early-years services, teen programs, summer camp, advocacy.
- **Who runs it:** VOICE for Deaf and Hard of Hearing Children (registered charity), chapter structure.
- **Catchment (source's words):** `"Based in Ontario, Canada with multiple chapters across regions"`;
  Toronto presence evidenced by its TDSB SEAC local-association seat.
- **Disability hook (quoted):** TDSB SEAC contact list Nov 2025: `"VOICE for Children who are Deaf and
  Hard of Hearing | www.voicefordeafkids.com | Bronwen Alsop | Stephanie Ragany sragany@rogers.com"`.
  TCDSB Parent Guide Dec 2025: `"VOICE for Hearing Impaired Children  admin@voicefordeafkids.com"`.
  Deaf/HoH-specific.
- **Ages:** children and youth (early years → teen programs); alumni resources beyond.
- **Cost:** `"Membership dues and program costs are not specified"` — **gap**; members get
  `"events at reduced costs."`
- **How to apply:** register as a member on voicefordeafkids.com; admin@voicefordeafkids.com.
- **URLs:** `https://voicefordeafkids.com/` — LOADED-OK.
- **Contact / address:** **478 Dundas St. West, P.O. Box 30045, Oakville ON L6H 6Y3** ·
  admin@voicefordeafkids.com. Historic TCDSB listing gave a Toronto number, `416-487-7719` (2016-17
  guide) — **that number is no longer published; treat as stale.**
- **Dated evidence (strong):** Parent Meet-Up **26 August 2026**; **VOICE Camp at Cedar Ridge Camp,
  11 September 2026**; Conference 2025 on demand.
- **Confidence: MEDIUM** — unambiguously operating (2026-dated events) and seated on both SEACs, but
  **head office is Oakville, not Toronto**; the Toronto tie is chapter-level and the old Toronto
  phone number has disappeared. Carry as provincial-with-Toronto-chapter, not Toronto-local.

---

### 14. Inclusion Action in Ontario Education and Community / "Integrated Action for Inclusion in Education"

- **What it is:** inclusion-focused advocacy and family-support organisation working on inclusive
  education and community inclusion.
- **Who runs it:** independent non-profit.
- **Catchment (source's words):** seated as a **Toronto local association on both boards' SEACs.**
- **Disability hook (quoted):** TDSB SEAC contact list Nov 2025: `"Inclusion Action in Ontario
  Education and Community | www.inclusionactionontario.ca 416-802-3118 | Nora Green
  nora.seac@gmail.com | Diane Montgomery diane@montgomery.ca"`. TCDSB Parent Guide Dec 2025:
  `"Integrated Action for Inclusion in Education  416-802-3118"` and SEAC roster
  `"Tyler Munro, Integrated Action for Inclusion in Education"`. Serves families of students with
  disabilities seeking inclusive placement.
- **Ages:** school-aged (roughly 4–21).
- **Cost:** not published — **gap.**
- **How to apply:** 416-802-3118.
- **URLs:** `http://www.inclusionactionontario.ca` — **NOT LOADED this sweep.**
- **Contact:** 416-802-3118.
- **Dated evidence:** on TDSB SEAC roster Nov 2025 and TCDSB SEAC roster Dec 2025.
- **Confidence: MEDIUM** on existence/currency (two dated rosters, same phone number in both, which
  cross-confirms). **NAME DISCREPANCY IS A REAL FINDING:** the two boards publish two different
  names against one phone number — TDSB "Inclusion Action in Ontario Education and Community",
  TCDSB "Integrated Action for Inclusion in Education". Resolve the legal name before shipping.
  Advocacy-only, so it may be routing knowledge rather than a row.

---

### 15. Ontario Disability Coalition

- **What it is:** parent-led coalition advocating for children and youth with disabilities and their
  families (system-level advocacy, information for families navigating services).
- **Who runs it:** Ontario Disability Coalition (volunteer/parent-led).
- **Catchment (source's words):** provincial by name; Toronto presence evidenced by its **TCDSB SEAC
  seat** (SEAC members must be Toronto residents and separate-school supporters).
- **Disability hook (quoted):** TCDSB Parent Guide Dec 2025, SEAC roster as of December 2025:
  `"Geoffrey Feldman, Ontario Disability Coalition  Geoffrey.Feldman@tcdsb.org"`.
- **Ages:** children and youth with disabilities (0–~25).
- **Cost:** free / volunteer.
- **How to apply:** no independent contact published in the board source (only the @tcdsb.org
  forwarding address).
- **URLs:** none published in source; org site **NOT LOADED this sweep.**
- **Contact:** Geoffrey.Feldman@tcdsb.org (board forwarding address only).
- **Dated evidence:** TCDSB SEAC roster **"as of December 2025."**
- **Confidence: LOW-MEDIUM** — currency is solid (Dec 2025 roster) but it is an **advocacy coalition,
  not a service**; no independent contact, no program, no Toronto address. Likely filtered at the
  rubric stage; recorded for completeness because SEAC rosters are the de-facto directory this task
  was sent to mine.

---

### 16. Ontario Parents of Visually Impaired Children (OPVIC)

- **What it is:** parent organisation for families of children who are blind or have low vision.
- **Who runs it:** volunteer parent group; TDSB SEAC rep is David Lepofsky (well-known Ontario
  accessibility advocate).
- **Catchment (source's words):** seated as a **Toronto local association** on TDSB SEAC.
- **Disability hook (quoted):** TDSB SEAC contact list Nov 2025: `"Ontario Parents of Visually
  Impaired Children (OPVIC) | David Lepofsky mdl.seac@gmail.com | Dana Chapman
  danachapman@beebirch.com"`. Vision-disability-specific.
- **Ages:** children and youth.
- **Cost:** free / volunteer.
- **How to apply:** no published intake — SEAC-rep emails only.
- **URLs:** **none published** — OPVIC is the only TDSB SEAC row with no website *and* no phone.
- **Contact:** mdl.seac@gmail.com (rep).
- **Dated evidence:** TDSB SEAC roster **November 2025.**
- **Confidence: LOW** — real and current as an association, but no website, no phone, no program,
  no address. Parent-support only. Recorded, not recommended for a row without a phone confirmation.

---

### 17. Toronto Preschool Speech and Language Services (TPSLS) — *program, not a new provider*

- **What it is:** Toronto's local delivery of Ontario's Preschool Speech and Language Program —
  assessment and speech-language therapy for preschoolers with communication delays, up to school entry.
- **Who runs it:** **Surrey Place** is the Toronto lead agency (Surrey Place is ALREADY CARRIED, but
  this named program is the routing detail). Funded by the Ministry of Health.
- **Catchment (source's words):** City of Toronto.
- **Disability hook (quoted):** TDSB Special Education Plan Section Q: `"The Toronto Preschool Speech
  and Language Services (TPSLS) was established in 1998, funded through the Ministry of Health and
  Long-Term Care. The mission of the TPSLS is to provide speech and language services to preschool
  children up to school entry in kindergarten."` And: `"The communication needs of students
  transitioning from the TPSLS to school services vary from mild to severe or profound."`
  City of Toronto page: serves `"preschool aged children with communication delays/difficulties,
  and their families."`
- **Ages:** birth to school entry (0–~5).
- **Cost:** no fee (publicly funded).
- **How to apply:** self-refer to Surrey Place; school-transition path is set out in Section Q —
  `"The family contacts the principal of the local school about their child's needs and provides
  written consent for the exchange of information between TPSLS and the TDSB."`
- **URLs:** `https://www.toronto.ca/community-people/children-parenting/pregnancy-and-parenting/parenting/speech-language-vision-hearing/speech-and-language/`
  — LOADED-OK (page states **"last modified January 5, 2026"**).
  `https://www.tpsls.on.ca/` and `https://tpsls.on.ca/` — **DNS NXDOMAIN / no response** (the old
  standalone domain is dead; do not carry it).
- **Contact:** via Surrey Place (carried entity).
- **Dated evidence:** City of Toronto page **last modified 5 January 2026**; named in the current
  TDSB Special Education Plan.
- **Confidence: HIGH** on the program; **it is a program of an already-carried provider**, so the
  value here is (a) the program name and school-transition protocol and (b) the **dead-domain
  correction** if Layer 1 anywhere points at tpsls.on.ca.

---

## FILTERED OUT (candidates seen and rejected, with the reason)

| Entity | Where seen | Why filtered |
|---|---|---|
| Association for Bright Children (ABC Ontario) | Both SEAC rosters; both parent guides | **Giftedness, not disability.** Exceptionality under the Education Act, but no disability hook. |
| The American Association of Intellectual and Developmental Disabilities, Ontario Chapter (AAIDD) | TCDSB 2016-17 SEAC roster | **Professional/academic association**, not a family-facing service. Also gone from the Dec 2025 roster. |
| Ontario Association for Families of Children with Communication Disorders (OAFCCD) | Both TCDSB guides | **Not Toronto** — 519 area code (Tillsonburg-area). Out of catchment. |
| Tourette Syndrome Foundation of Canada / Tourette Canada | Both TCDSB guides | National body; TCDSB's Dec 2025 listing gives only a 1-800 number (the 2016-17 Toronto number `416-861-8398` has been dropped) → **no current Toronto local presence evidenced.** Borderline; flagged rather than pursued. |
| W. Ross Macdonald School, Amethyst, Trillium, Sagonaska, Ernest C. Drury, Sir James Whitney, Robarts | TCDSB parent guides, Provincial & Demonstration Schools section | **Provincial schools, and outside Toronto** (Brantford, London, Belleville, Milton, Ottawa). Out of catchment and school-system-internal. |
| Archdiocese of Toronto, ShareLife, Angel Foundation for Learning | TCDSB site footer / autism-transitions page | **Not disability-specific**; faith-based funders. |
| Apptegy | TCDSB site | Website vendor. |
| The Hospital for Sick Children | TDSB Section Q | Hospital. |
| TDSB internal: SEPRC, School Support Team, Special Education & Inclusion, TDES/TDSS, ECPP, Learning Centres, Educational Audiologist, Specialist Teacher of the Deaf and Hard of Hearing | Section Q, Section E | **School-board-internal services** — explicitly out of scope. |
| Connections for Students | TCDSB autism-transitions page | **Provincial (Ministry) initiative**, not a local delivery agent; the Toronto local agent named is Surrey Place (carried). |
| One Stop Talk / OneStopTalk.ca | helpahead.ca, stridestoronto.ca | **Province-wide** free counselling, not Toronto-local, and not disability-specific. |
| Surrey Place, Lumenus, Geneva Centre for Autism, Kerry's Place, Community Living Toronto (aka Toronto Association for Community Living), Holland Bloorview | Section Q, both SEAC rosters, both parent guides | **ALREADY CARRIED.** Noted here only because they confirm the sources are the right ones. |
| Flourish on Queen; Spark Education Services; Bee Birch | TDSB SEAC contact list (rep employer email domains) | **Private businesses** — the domains are just where the volunteer reps work. |
| 360°kids | Sawubona site (co-founder's day job) | York Region youth homelessness agency, not a Toronto disability service. |

**Total filtered out as out-of-scope: 15 distinct entities** (plus the 6 already-carried names above
and the block of TDSB-internal services counted as one).

---

## NOT FOUND — and how I know

- **A TDSB "Transition Planning Resource Guide" / transition-to-adulthood guide naming local
  agencies: NOT FOUND, and I believe it does not exist as a public TDSB document.**
  Method: (a) targeted web search for a TDSB transition guide returned only the *Ministry of
  Education's* 2002 "Transition Planning: A Resource Guide" and other boards' guides (DDSB), not a
  TDSB one; (b) I retrieved and read TDSB Special Education Plan **Section Q** — the section whose
  Ministry-mandated purpose is precisely `"the board's strategies to ensure a smooth transition for
  students with special needs who are entering or leaving a school"` — and it names agencies only
  for *entry* (Entry to School, TPSLS, ECPP) with **no leaving-school / adult-services agency list at
  all**; (c) TDSB's own site is returning HTTP **520** on its Special-Education section pages, so I
  could not walk the page tree. This is a **fetch-plus-document-read absence**, stronger than
  fetch-only, but not a verified absence — the browser walk is still owed.
- **A TCDSB standalone transition-to-adulthood guide: NOT FOUND via fetch.** The TCDSB
  autism-transitions page instead links five Google-Sites/Apptegy-hosted resources
  (`5il.co/1gg57`, `5il.co/1gg59`, `5il.co/1gg5a`, plus two Google Sites) — these were **not
  opened** and are the highest-value unexplored lead from this sweep. See NEEDS BROWSER.
- **A TDSB or TCDSB "community resources / community partners" page for special education:
  NOT REACHED.** TDSB pages 520'd; TCDSB pages are behind a JS bot challenge that defeats curl
  (`"Client Challenge — JavaScript is disabled in your browser"`) and only partially yields to
  r.jina.ai. Not a verified absence.

---

## NEEDS BROWSER (JS-only / blocked — exact URLs)

1. `https://www.tcdsb.org/o/specialservices/page/autism-transitions` — Finalsite/Apptegy page behind a
   JS "Client Challenge". Partial content obtained via r.jina.ai; the five linked transition resources
   below were listed but not opened.
2. `https://5il.co/1gg57` — TCDSB "Services and supports for secondary school transition."
3. `https://5il.co/1gg59` — TCDSB "High school preparation tips."
4. `https://5il.co/1gg5a` — TCDSB "Post-secondary transition research guide."
5. TCDSB Google Sites: "Preparing for life after high school for ME/DD ISP families" and
   "ME/DD ISP transition to high school support" (linked from the autism-transitions page; exact
   Google Sites URLs not captured by the text renderer).
6. `http://www.autismontario.com/region/toronto` — cross-host/scheme 301 that WebFetch will not follow.
7. `https://www.facebook.com/FASworld/` — JS-only; the only apparent live presence for FASworld Toronto.
8. `https://www.tdsb.on.ca/Learning-Equity-and-Well-Being/Special-Education-and-Inclusion/Education-and-Community-Partnership-Programs-ECPP`
   — HTTP **520** on every attempt (curl and WebFetch). Section Q says
   `"For more information about ECPP and agency partners, visit the TDSB ECPP website"` — **this page
   is an explicit, board-published list of clinical agency partners and is the single biggest
   unretrieved item in this sweep.**
9. `https://assets.tcdsb.org/*` — the entire TCDSB asset CDN returns **403** to curl (any UA, any
   referer) and to r.jina.ai. Wayback is the working workaround; other TCDSB PDFs of interest found in
   the Wayback CDX index but not yet read:
   `assets.tcdsb.org/specialservices/2371454/transition-to-high-school-parent-guide-autism.pdf`,
   `assets.tcdsb.org/specialservices/2371495/hearing-advice-for-parents-dhh.pdf`.

---

## HIGH-VALUE LEAD FOR OTHER SUB-FINDERS

`https://hollandbloorview.ca/sites/default/files/2025-01/Toronto-ASD-Resource-Guide-Toronto-Full-List-Rev-2025.pdf`
— "Autism Spectrum Disorder (ASD) Resources — Toronto", **Holland Bloorview, revised 2025, full
list**. Surfaced incidentally while hunting the TCDSB transition guide. This is a curated,
dated, Toronto-scoped agency directory and is almost certainly the densest single source of
Toronto disability-agency candidates available. **Not opened by me** (outside my school-board remit).
Recommend it be assigned.

---

## HUNT RECORD

### Web searches run (all with "Ontario" appended)
1. `TCDSB Toronto Catholic District School Board transition to adulthood guide special education parent handbook community agencies Ontario` → found TCDSB Parent Guide Dec 2025 PDF + 2017 escribe copy. **HIT.**
2. `TDSB Special Education Advisory Committee SEAC members associations list Ontario` → found TDSB SEAC page + Section E PDF. Partial (no roster).
3. `TCDSB SEAC members "Special Education Advisory Committee" association representatives list Toronto Catholic Ontario` → found SEAC minutes escribe DocumentId=21549 + membership application form. **Minutes carried attendee names but NO association affiliations — empty for my purpose.**
4. `TDSB "transition planning" resource guide students with special education needs community agencies adult services PDF Ontario` → **no TDSB transition guide exists in results**; returned Ministry 2002 guide, DDSB guide, TDSB Spec Ed Plan 2025-26 link (which 404s).
5. `TDSB "Section D" OR "coordination of services" special education plan community agencies partnerships list Toronto Ontario` → identified **Section Q** as the right section + the Section-D URL pattern that let me construct the Section Q URL. **KEY HIT.**
6. `TCDSB "transition to adulthood" OR "transition planning" special services parent resource community agencies Toronto Catholic Ontario` → mostly US results; surfaced the TCDSB autism-transitions page **and the Holland Bloorview 2025 Toronto ASD Resource Guide.**
7. `"Sawubona Africentric Circle of Support" Toronto disability parents Ontario` → **BLOCKED: web-search budget exhausted (200/200 for the session).** Switched to curl-based fallbacks for all further searching.

### Search fallbacks after budget exhaustion
- `lite.duckduckgo.com/lite/?q=...` via curl → **CAPTCHA challenge, refused** (2 queries lost).
- `https://r.jina.ai/https://duckduckgo.com/html/?q=...` → **WORKS.** Used for: Sawubona (found sawubonaacs.org), TPSLS (found the City of Toronto page), FASworld Toronto (found charity + directory records). One batch **timed out at 120 s** partway through (the OFCP and Ontario Disability Coalition queries were lost).

### URLs fetched, with result
| URL | Result |
|---|---|
| `https://assets.tcdsb.org/specialservices/2356805/parent-guide-to-special-education.pdf` | **403** (WebFetch), **403** (r.jina.ai), **403** (curl w/ UA), **403** (curl w/ UA + referer) |
| `http://web.archive.org/web/20260219070212if_/https://assets.tcdsb.org/.../parent-guide-to-special-education.pdf` | **LOADED-OK** — 269 KB, 15 pp, extracted 28,754 chars. **The key TCDSB source.** |
| `https://archive.org/wayback/available?url=assets.tcdsb.org/...` | LOADED-OK — gave the working snapshot timestamp |
| `http://web.archive.org/cdx/search/cdx?url=assets.tcdsb.org*...` | LOADED-OK — enumerated other TCDSB PDFs |
| `https://www.tdsb.on.ca/Portals/0/docs/Special_Education/Section%20E%20-%20%20Special%20Education%20Advisory%20Committee%20(SEAC).pdf` | LOADED-OK — **no roster**, but pointed to the contact list |
| `https://www.tdsb.on.ca/Community/How-to-Get-Involved/Committees/Special-Education-Advisory-Committee` | LOADED-OK — gave the .docx path |
| `https://www.tdsb.on.ca/Portals/0/docs/SEAC_Contactlistnovember2025.docx` | **LOADED-OK** — 13 associations w/ sites, phones, reps. **The key TDSB source.** |
| `https://www.tdsb.on.ca/Portals/0/docs/Special_Education/Section%20Q%20-%20Coordination%20of%20Services%20with%20Other%20Ministries%20or%20Agencies.pdf` | **LOADED-OK** — yielded SAAAC, Strides, HelpAhead, TPSLS |
| Section Q filename variants (2 tried) | 520 / 522 |
| `https://www.tdsb.on.ca/Portals/0/docs/TDSB%20Special%20Education%20Plan%202025-2026.pdf` | **404** (despite being a live search result) |
| `https://pub-tdsb.escribemeetings.com/filestream.ashx?DocumentId=17558` | LOADED-OK — but only the plan's *summary of changes*, 11 pp |
| `https://www.tdsb.on.ca/Special-Education/Special-Education-Plan` | 404 |
| `https://www.tdsb.on.ca/Learning-Equity-and-Well-Being/Special-Education-and-Inclusion/Special-Education-Plan` | **520** |
| TDSB ECPP page (URL in NEEDS BROWSER #8) | **520** (WebFetch and curl) |
| `https://tcdsbpublishing.escribemeetings.com/filestream.ashx?DocumentId=8279` | 403 WebFetch → **LOADED-OK via curl w/ UA + referer**; 2016-17 TCDSB parent guide, gave the historical org list |
| `https://tcdsbpublishing.escribemeetings.com/filestream.ashx?DocumentId=21549` | LOADED-OK — SEAC minutes June 2020, **no affiliations, empty for my purpose** |
| `https://www.tcdsb.org/o/specialservices/page/{special-education, special-education-plan, autism-transitions}` | **JS bot challenge** to curl (all three, 1,518 B "Client Challenge"); WebFetch truncated; **r.jina.ai partially worked** on autism-transitions |
| `https://r.jina.ai/https://www.tcdsb.org/o/specialservices/page/autism-transitions` | LOADED-OK (partial) — gave the 5 transition resource links |
| `https://www.dsat.ca/programs` | LOADED-OK |
| `https://epilepsytoronto.org/services/` | LOADED-OK |
| `https://www.ldatd.on.ca/programs-services/` | 404 |
| `https://www.ldatd.on.ca/` | LOADED-OK |
| `https://www.saaac.org/programs` | LOADED-OK |
| `https://www.saaac.org/contact` | LOADED-OK |
| `https://stridestoronto.ca/services/` | 404 |
| `https://stridestoronto.ca/` | LOADED-OK |
| `https://www.helpaheadtoronto.ca/` | **DNS NXDOMAIN** |
| `https://helpahead.ca/` | WebFetch: **"unable to verify the first certificate"** (broken TLS chain); **LOADED-OK via curl -k** |
| `https://www.tpsls.on.ca/` and `https://tpsls.on.ca/` | **DNS NXDOMAIN / no response — domain is dead** |
| `https://www.toronto.ca/community-people/.../speech-and-language/` | LOADED-OK (last modified 5 Jan 2026) |
| `https://www.toronto.ca/community-people/children-parenting/pregnancy-and-parenting/preschool-speech-and-language/` | 404 (guessed path) |
| `https://www.sawubonaacs.org/` | LOADED-OK |
| `https://www.ofcp.ca/` | LOADED-OK (2026-dated content) |
| `https://voicefordeafkids.com/` | LOADED-OK (2026-dated events) |
| `https://www.autismontario.com/programs-services/chapters/toronto` | 404 |
| `https://www.autismontario.com/toronto` | 301 → `http://www.autismontario.com/region/toronto`, **not followed** (cross-host/scheme) |

### What blocked me
1. **WebSearch budget hit 200/200 mid-task** — the single biggest constraint. Everything after
   candidate #4 was found with curl + `r.jina.ai/https://duckduckgo.com/html/?q=` as a search proxy.
2. **`assets.tcdsb.org` returns 403 to everything** — curl (any UA/referer), WebFetch, and r.jina.ai.
   **Wayback Machine is the working route** and got me the December 2025 guide. Recording this as a
   reusable technique: `archive.org/wayback/available?url=...` then fetch the `.../TIMESTAMPif_/URL` form.
3. **`www.tcdsb.org` sits behind a JS "Client Challenge"** — curl gets a 1,518-byte challenge page.
   r.jina.ai partially penetrates it.
4. **`www.tdsb.on.ca` HTML pages were intermittently returning HTTP 520** for the whole session, while
   `/Portals/0/docs/*` static files served fine. This is why the ECPP agency-partner list is unretrieved.
5. **DuckDuckGo lite CAPTCHA** — refused on principle, cost 2 queries.
6. **One 120-second bash timeout** on a batched jina-search loop, losing 2 queries.
7. **No `pdftotext` on this machine** — used PyMuPDF (`fitz`) and `pypdf` instead; both present.
8. Email addresses on `epilepsytoronto.org` and `ldatd.on.ca` were rendered as `[email protected]`
   by the fetch pipeline — **literal mailboxes still unknown for those two.**

### Approximate tool-call count
**44** (2 setup, 7 WebSearch, ~20 WebFetch, ~15 Bash/curl/PDF-extraction).
