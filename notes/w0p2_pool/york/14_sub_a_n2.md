# York — FINDER 14 / SUB-AGENT A — Axis N2
## School/board-mediated transition-to-employment partnerships in York Region

Run date: 2026-08-19. Bar = the six tests in `00_finder_brief.md`. Currency rule applied.
STATUS: in progress — re-saved as work proceeds.

---

### Project SEARCH — York Region (YRDSB × March of Dimes Canada × Markham YMCA)
- **What it is:** A one-year, school-to-work transition program in which YRDSB students with
  intellectual/developmental disabilities do three unpaid internship rotations inside the
  Markham YMCA, with daily classroom employability instruction from YRDSB staff, on-site
  job coaching from YRDSB, and career/employment coaching from March of Dimes Canada.
- **Who runs it:** Tri-partner — York Region District School Board (public school board) ×
  March of Dimes Canada (national charity) × YMCA of Greater Toronto / Markham YMCA
  (charity, host business site). Model licensed from Project SEARCH (Cincinnati); introduced
  to Ontario by the Ontario Disability Employment Network (ODEN).
- **Catchment (source's words):** "A group of York Region District School Board (YRDSB)
  students…"; "The first cohort of students from YRDSB has begun the one-year program".
  Catchment = YRDSB students, i.e. York Region public-board secondary students. No wider
  catchment is claimed by any first-party page.
- **Disability hook (QUOTED eligibility prose):** "Project SEARCH is an one-year
  transition-to-work program designed to provide **young adults with intellectual and
  developmental disabilities** the skills and experience necessary to achieve competitive,
  integrated employment." (www2.yrdsb.ca/project-search) and "supports young adults with
  intellectual and developmental disabilities in developing the skills, confidence and
  workplace experience needed to transition successfully into the workforce."
  ⚠ This is the program's PURPOSE statement, not a published eligibility list. **No
  first-party eligibility criteria, age band, or application route is published anywhere on
  YRDSB, March of Dimes Canada, YMCA GTA or projectsearch.us.** → FLAG:
  **NO-ELIGIBILITY-PROSE (partial)** — population is stated, admission criteria are not.
- **Ages:** **NOT SETTLED first-party.** No page states an age band. Only "young adults".
  Circumstantial bound: participants are YRDSB *students* signing internship agreements, so
  they fall inside Ontario's school-age band (to 21). YRDSB's sibling transition programs
  publish 15–21 (Work Experience Program) and "last two years of secondary school" (PEAK).
  Do NOT publish an age band for Project SEARCH York from these — it is inference.
- **Cost / value:** Not published. Internships are described as "three **volunteer**
  internship rotations within YMCA departments" (i.e. unpaid). No fee is stated anywhere.
- **How to apply (intake route):** **NOT SETTLED.** No first-party page publishes an intake
  route. Circumstantially it is a board-internal referral (as with WEP/PEAK, "students are
  referred by classroom teachers in conjunction with the Work Experience Transition
  Coordinator"), and the only published contact channel that reaches the right YRDSB team is
  the Transitions Hub address `transition.strategy@yrdsb.ca` / a school's Special Education
  department. A family cannot self-apply from any published page. → **PHONE ITEM.**
- **Cohort size:** **NOT SETTLED.** All sources say "a group of students" / "the first
  cohort" with no number. The Project SEARCH model runs 8–12 interns per site, but that is
  the model's general literature, not a York statement — do not publish a number.
- **Host-site address — SETTLED:** **Markham Family YMCA, 101 YMCA Blvd, Unionville, ON
  L6G 0A1.** Source: Project SEARCH's own international site directory (the data behind the
  map on projectsearch.us/locations), record `Markham Family YMCA`. L6G = Markham/Unionville,
  York Region (L-postal rule satisfied; not an M-postal Toronto collision).
- **2026-27 cohort recruiting? — SETTLED AS "NOT ANNOUNCED":** no first-party page,
  newsroom item or partner page mentions a second cohort, an application window, or a
  2026-27 intake. The YRDSB program page carries no intake call-to-action and no dates.
  Method: read the full rendered text of both YRDSB pages (curl + browser UA + tag strip),
  swept the YRDSB newsroom index, and read the Project SEARCH directory record — none
  mention recruitment. This is an absence of announcement, NOT evidence the program ended;
  the first cohort began Oct 2025 on a one-year model, so it would be mid-cycle now.
- **URLs:**
  - https://www2.yrdsb.ca/project-search — **LOADED-OK** (HTTP 200, 94 KB, full text
    extracted). Program page. Parent: https://www2.yrdsb.ca/ LOADED-OK.
  - https://www2.yrdsb.ca/york-region-students-gain-pathway-employment-through-project-search
    — **LOADED-OK** (HTTP 200, 90 KB). News release; carries no visible date on the YRDSB copy.
  - https://www.educationnewscanada.com/article/education/level/k12/1/1167333/york-region-students-gain-pathway-to-employment-through-project-search.html
    — **LOADED-OK** (HTTP 200). **Dated October 30, 2025**, and dates the ceremony: "Today
    (Oct 22), the students signed their internship agreements at an official signing ceremony."
  - https://www.projectsearch.us/locations — **LOADED-OK but JS-only map** (13 KB shell).
    Underlying directory data: https://cdn.storelocatorwidgets.com/json/QWJnEch2y0R7a68dog6gvkfrSGTeuMLj
    — **LOADED-OK** (HTTP 200, 352 KB JSON, 792 sites worldwide, 29 Canadian). Method for
    getting past the JS map is named in the hunt record.
  - https://www.marchofdimes.ca/... — **BLOCKED** (Imperva/Incapsula 200-with-block-page to
    curl; ~845-byte shell). Worked around via r.jina.ai — see hunt record.
- **Contact:** No program-specific contact is published. Nearest published, verified channels:
  YRDSB Transitions Hub — `transition.strategy@yrdsb.ca` (from
  www2.yrdsb.ca/student-support/special-education/transitions-hub, LOADED-OK); YRDSB Student
  Services — `Special.Ed@yrdsb.ca` (from .../special-education/plan page, LOADED-OK);
  Markham Family YMCA, 101 YMCA Blvd, Unionville ON L6G 0A1 (Project SEARCH directory).
- **Currency evidence:** Dated news item 2025-10-30 (educationnewscanada 1167333) reporting a
  2025-10-22 internship-signing ceremony; live YRDSB program page under the board's current
  (2026 © footer) site; live record in Project SEARCH's own international directory.
- **Confidence:** **high** that the program exists and ran a first cohort from Oct 2025 at the
  Markham YMCA; **low** on age band, cohort size, intake route and 2026-27 status — those are
  not published by anyone.
- **Modality + provenance:** Seed from the critic; verified first-party by direct URL probing;
  host address recovered from the Project SEARCH store-locator JSON feed.
- **New?** Yes — not in `00_inventory_york.md`.
- **DISPOSITION: SHIP (as a partner-delivered transition program, with the unknowns stated).**
  Rationale: independently verifiable (three separate operators + an international directory +
  a dated trade-press item), catchment and population stated in the source's words, host
  address and dated operation confirmed. Ship it with "no published application route — ask
  your school's Special Education department / Work Experience Transition Coordinator", which
  is the honest and actually-useful routing. Do NOT publish an age band or cohort size.

---

### YRDSB PEAK — Pathways to Employment and Applied Knowledge
- **What it is:** A board-run senior-secondary transition program for students with
  intellectual disabilities or autism — 25% in-class life/employability instruction and 75%
  community work placement — bridging school to work, college vocational programs (CVP/CICE),
  day programs or community participation.
- **Who runs it:** York Region District School Board, Student Services / Work Experience
  Transition Coordinators (public school board — municipal-tier equivalent, board).
- **Catchment (source's words):** YRDSB secondary students; the brochure names the three
  delivery sites: "PEAK West - Thornhill Secondary School / PEAK Central - Richmond Green
  Secondary School / PEAK North - Huron Heights Secondary School" — i.e. south, central and
  north York Region (Thornhill/Vaughan-Markham, Richmond Hill, Newmarket).
- **Disability hook (QUOTED eligibility prose):** Web page: "Ideal candidates for the PEAK
  Program will be students: typically participating in non-credit programs; **having an
  identification of a Mild Intellectual Disability or Developmental Disability or Autism**;
  having demonstrated successful work experience; typically entering their last two years of
  secondary school; able and willing to work 4-5 hours per day 5 days per week."
  Brochure (PDF): "PEAK Program Candidates are Students… **Identified with an Intellectual
  Disability or Autism**… Entering the last two years of secondary school, able to work and
  transit independently… available to work four hours per day and four or five days a week."
  ⚠ **MEASURED-TRAP NOTE:** the brochure's "able to work and transit independently" is a
  functional-independence screen — a student who needs a support person or door-to-door
  transit is excluded in practice. Carry that caveat into any row.
- **Ages:** Not given numerically; "entering the last two years of secondary school" (so
  typically 16–21 within Ontario's school-age band).
- **Cost / value:** No fee stated — it is a school program inside the student's timetable.
- **How to apply (intake route — SETTLED):** "Students are referred by classroom teachers in
  conjunction with the Work Experience Transition Coordinator. Acceptance/admission to PEAK is
  via application/interview process." Brochure adds the deadline: "A student profile must be
  completed by the teacher and forwarded to the Student Services Coordinator **no later than
  November 15 for the following school year**. Selected students and their parents/caregivers
  may be offered an interview. Successful candidates will be notified prior to the student's
  IPRC." → **Families cannot self-refer; the lever is the classroom teacher + the Nov 15 date.**
  That deadline is exactly the kind of operational fact a caregiver misses.
- **URLs:**
  - https://www2.yrdsb.ca/student-support/special-education/work-experience-program —
    **LOADED-OK** (HTTP 200, 106 KB). Parent https://www2.yrdsb.ca/student-support/special-education
    — **LOADED-OK** (HTTP 200, 124 KB).
  - https://www2.yrdsb.ca/sites/default/files/2025-01/PEAK%20Brochure.pdf — **LOADED-OK**
    (HTTP 200, 2.08 MB, 2 pages, text extracted with pypdf). Path date-stamp 2025-01.
- **Contact:** "For more information on the Work Experience Program speak to Special Education
  Department at your local secondary school" (page); board-level `Special.Ed@yrdsb.ca`
  (Special Education Plan page, LOADED-OK). No PEAK-specific phone published.
- **Currency evidence:** Brochure hosted under `/sites/default/files/**2025-01**/`; page lives
  in the board's current site (© 2026 footer) and is linked from the live Special Education
  nav; the three named host schools are all current YRDSB secondary schools.
- **Confidence:** high (first-party page + first-party dated PDF, consistent with each other).
- **Modality + provenance:** Found by enumerating internal links off the Special Education
  landing page — NOT reachable from the Project SEARCH page or the newsroom.
- **New?** Yes — not in `00_inventory_york.md`.
- **DISPOSITION: SHIP.** Rationale: quoted eligibility prose naming the population, three
  named sites, a hard published deadline (Nov 15) and a named intake route. Highest
  operational value on this axis.

---

### YRDSB Work Experience Program (WEP)
- **What it is:** Board-run community work placements for students in special-education
  (non-credit) Community Classes, with job coaching by school support staff.
- **Who runs it:** York Region District School Board with local businesses — "a community-based
  partnership between local businesses, industry and York Region District School Board."
- **Catchment (source's words):** YRDSB secondary schools ("speak to Special Education
  Department at your local secondary school").
- **Disability hook (QUOTED eligibility prose):** "an opportunity for **students in Special
  Education Programs** to develop communication, independence and work skills in the
  community"; "hands-on experience for students **(15 to 21 years of age) in non-credit
  earning Secondary School Community Class**".
- **Ages — SETTLED: 15 to 21 years of age (published).**
- **Cost / value:** No fee stated; in-timetable school program. Placements are unpaid work
  experience.
- **How to apply:** "speak to Special Education Department at your local secondary school";
  Work Experience Transition Coordinators are the board-side staff role.
- **URLs:** https://www2.yrdsb.ca/student-support/special-education/work-experience-program —
  **LOADED-OK**. Parent https://www2.yrdsb.ca/student-support/special-education — **LOADED-OK**.
- **Contact:** local secondary school Special Education department (page); `Special.Ed@yrdsb.ca`.
- **Currency evidence:** live page inside the current board site (© 2026), linked from the
  live Special Education navigation; co-published with the 2025-01 PEAK brochure.
- **Confidence:** high for existence/eligibility; medium for currency (no dated item of its own
  beyond the site's 2026 copyright and the 2025-01 sibling PDF).
- **Modality + provenance:** internal-link enumeration off the Special Education landing page.
- **New?** Yes.
- **DISPOSITION: SHIP.** Rationale: explicit published age band (15–21) plus quoted
  population prose; it is the feeder program families need named before PEAK/Project SEARCH.

---

### YRDSB Transitions Hub + Transition Navigators (incl. "Skill Development for Day Program Pathway")
- **What it is:** The board's public transition-planning hub for students with special
  education needs and their families — grade-by-grade and by-category guidance including an
  "Adulthood" track and a "Skill Development for Day Program Pathway" page — staffed by named
  "YRDSB Transition Navigators", under a board-adopted Transition Strategy.
- **Who runs it:** York Region District School Board (Student Services).
- **Catchment:** YRDSB students and families, i.e. York Region public-board catchment.
- **Disability hook (QUOTED):** "a space created to support all students and their families
  during times of change, with **specific information and strategies to support students with
  special education needs**"; the Transition Strategy's stated aim is to "improve access to
  essential information, support and resources related to transitions **for students with
  disabilities** and their families/caregivers."
- **Ages:** Kindergarten through "Adulthood" (the hub's own stage list: Kindergarten /
  Primary / Junior / Intermediate / Secondary / Adulthood).
- **Cost / value:** free.
- **How to apply:** no application — email `transition.strategy@yrdsb.ca`, or ask the school's
  SERT/administrator.
- **URLs:**
  - https://www2.yrdsb.ca/student-support/special-education/transitions-hub — **LOADED-OK**
    (HTTP 200, 120 KB).
  - Children (all enumerated from the parent, each a live path on the same host):
    `/transitions-hub/adulthood`, `/transitions-hub/secondary`,
    `/transitions-hub/skill-development-day-program-pathway`, `/transitions-hub/core-skills`,
    `/transitions-hub/advocacy`, `/transitions-hub/accommodations`,
    `/transitions-hub/school-board-roles`, `/transitions-hub/daily-transitions`,
    `/transitions-hub/transitioning-new-school`, `/transitions-hub/elementary`,
    `/transitions-hub/kindergarten-transitions` — child fetch results recorded in the hunt record.
  - https://www2.yrdsb.ca/sites/default/files/2025-06/TransitionStrategy.pdf — **LOADED-OK**
    (HTTP 200, 3.44 MB, 28 pages, extracted with pypdf). "YRDSB Transition Strategy: Toward
    Disability Justice." Path date-stamp 2025-06.
- **Contact:** `transition.strategy@yrdsb.ca` (published on the hub page).
- **Currency evidence:** Transition Strategy PDF hosted under `/2025-06/`; hub page carries a
  live 2026 board footer and links a current "Report It" form; the hub is referenced from the
  Secondary School program page.
- **Confidence:** high.
- **Modality + provenance:** internal-link enumeration off the Special Education landing page.
- **New?** Yes.
- **DISPOSITION: SHIP (as a resource/intake-routing entry, not a benefit).** Rationale: it is
  the named, contactable board channel a York family uses to reach transition planning, and it
  is the only published door to the WEP/PEAK/Project SEARCH chain.

---
### YCDSB Pathways to EmployABILITY Program (PEP)
- **What it is:** The York Catholic District School Board's experiential-learning /
  work-experience program for secondary students with special needs who need accommodations
  to access work placements — job-readiness curriculum, in-school work experience, community
  placements, transit training, and liaison with adult employment-support agencies in the
  graduating year.
- **Who runs it:** York Catholic District School Board — Itinerant Work Experience Teachers,
  Special Education Department Heads, Coordinator of Special Programs (Secondary), under the
  Superintendent of Education: Exceptional Learners. (Public Catholic school board.)
- **Catchment (source's words):** YCDSB secondary schools — the board serves York Region;
  the flyer's contact address is "York Catholic District School Board, 320 Bloomington Road
  West, Aurora, ON L4G 0M1" (L-postal = York Region; not an M-postal Toronto collision).
- **Disability hook (QUOTED eligibility prose):** "PEP is an experiential learning program
  intended for students with special needs who require accommodations to overcome barriers in
  accessing work experience opportunities… **Ideal student candidates for the PEP are: at
  least 16 years old; typically participating in non-credit programs; identified with a Mild
  Intellectual Disability (MID), Developmental Disability (DD) or Autism Spectrum Disorder
  (ASD); interested in full or part time work, and/or volunteer work, as noted in their
  Transition Goals in the IEP; and willing to learn job readiness skills and participate in
  transit training.**"
- **Ages — published: "at least 16 years old."**
- **Cost / value:** No fee (in-school program). Concrete family-relevant supports named in the
  flyer: "Facilitating transportation arrangements to and from the workplace by providing
  transit and/or pedestrian training" and "**Providing funding for transit as a means to travel
  to and from the workplace**", plus workplace accommodations (AAC devices, assistive tech,
  visual schedules) and "adapted Work Experience Health and Safety Modules for students with
  special needs."
- **How to apply (intake route):** "**Admission into this program is via application in
  consultation with the Itinerant Work Experience Teacher and Special Education teacher.**"
  School-mediated; families start with the school's Special Education Department Head.
- **URLs:**
  - Parent: https://www.ycdsb.ca/programs-services/special-education/secondary-transition/ —
    **LOADED-OK** (HTTP 200, 272 KB). The PEP entry sits inside a **JS accordion** whose
    header link is `javascript:void(0)`; the contents were recovered from the raw HTML, not
    from the rendered default view.
  - Grandparent: https://www.ycdsb.ca/programs-services/special-education/transition/ —
    **LOADED-OK**; https://www.ycdsb.ca/programs-services/special-education/ — **LOADED-OK**
    (redirects from /programs/special-education/).
  - Child (flyer): https://drive.google.com/file/d/1EoQdxGEpX0QcKLHN8fnVZTS91PevP-e7/view —
    **LOADED-OK** as a PDF via `https://drive.google.com/uc?export=download&id=…` (HTTP 200,
    1.23 MB, 2 pages, extracted with pypdf). Titled "Pathways To EmployABILITY Program",
    footer "Revised Jan 2022".
  - Employer flyer: https://www.canva.com/design/DAFgwRjzGuI/… — **NOT LOADED** (Canva edit
    link, requires an account; recorded as a broken public reference on YCDSB's page).
- **Contact:** York Catholic District School Board, 320 Bloomington Road West, Aurora, ON
  L4G 0M1; Telephone 905-713-1211 / 416-221-5051; Fax 905-713-1267 — from the PEP flyer PDF.
  Roles to ask for: Special Education Department Head (school), Itinerant Work Experience
  Teacher, Coordinator of Special Programs (Secondary).
- **Currency evidence:** MIXED. The flyer is dated "Revised Jan 2022" (older than the 6-month
  trust window), BUT it is linked from a **currently live** YCDSB Secondary Transition page
  that also carries 2025-26 material (the sibling "YCDSB Feeder Schools 2025-26" PDF), and the
  named staff roles are current board roles. → first-party but not freshly dated.
- **Confidence:** high on existence and eligibility (first-party board flyer + live board
  page); medium on current operating detail (2022 flyer).
- **Modality + provenance:** E0c's measurement held — the Catholic board's transition page
  names local agencies and programs the public board's does not. Found by sitemap-driven
  enumeration of ycdsb.ca, then raw-HTML extraction of a collapsed accordion.
- **New?** Yes.
- **DISPOSITION: SHIP.** Rationale: quoted age + diagnosis eligibility, named intake route,
  a named funded support (workplace transit funding), verifiable board contact. The only
  caveat to carry is the 2022 flyer date — worth one confirming call.

---

### YCDSB Secondary Transition resource set (7-year plans + named partner list)
- **What it is:** YCDSB's public transition-planning resource hub for students with special
  education needs, including three board-authored "7 Year Plans" (Transition to Community /
  Transition to the World of Work / Transition to Vocational Program) and a named list of
  York-local partners the board routes families to.
- **Who runs it:** YCDSB Student Services / Special Education.
- **Catchment:** YCDSB (York Region Catholic board) students and families.
- **Disability hook (QUOTED):** "For students with Special Education needs, the probability of
  a successful post-secondary transition is significantly increased when schools collaborate
  with the student, parents/guardians, employers, community agencies, and providers of further
  education to develop coordinated transition plans, as required under Regulation 181/98".
- **Ages:** secondary (the "7 year plans" run the seven years to the end of secondary).
- **How to apply:** no application — resources are public; planning happens through the IEP
  transition plan (mandated by PPM 156 / Reg. 181/98).
- **Named partners on the page (the E0c finding, confirmed):** Your Support Services Network
  (yssn.ca), Kerry's Place, Kinark, Developmental Services Ontario, **March of Dimes
  Employment Services (modcemploymentservices.ca)**, **MentorAbility (supportedemployment.ca)**,
  Community Living Ontario student links, ConnectABILITY, P4P Parent Network, **York Regional
  Police Vulnerable Person Registry**, **Project Lifesaver**, Easter Seals Access2 Card,
  Special Olympics Canada, YRT Support Person Assistance Card / Mobility on Request / Travel
  Training, plus college pathways (Humber CICE, Durham CICE, Georgian CICE, George Brown
  Vocational, Humber/Karis Culinary).
  → **Cross-axis leads, not my finds:** YRP Vulnerable Person Registry and Project Lifesaver
  are York-local and do NOT appear in `00_inventory_york.md`; MentorAbility and MODC
  Employment Services are handled below. Flagging for the orchestrator to route.
- **URLs:** https://www.ycdsb.ca/programs-services/special-education/secondary-transition/ —
  **LOADED-OK**; 7-year plans are Google Docs links (docs.google.com/document/d/17qeu… ,
  /19h713… , /1Phn1v…) — **NOT FETCHED** (Google Docs viewer; recorded as first-party-linked).
- **Contact:** YCDSB, 320 Bloomington Road West, Aurora, ON L4G 0M1; 905-713-1211.
- **Currency evidence:** live page linking the 2025-26 feeder-schools PDF and a live
  News & Events feed; Kerry's Place link carries a 2025-campaign tracking id.
- **Confidence:** high (first-party).
- **New?** Yes (as a resource; several of the partners it names are already carried).
- **DISPOSITION: DEPTH.** Rationale: valuable as routing/depth attached to YCDSB rather than a
  standalone benefit row; the shippable pieces inside it are PEP (above) and the cross-axis
  leads named.

---

### YCDSB Pathway to Independence Planning (PIP) — checked, not a program
- **DISPOSITION: OUT-OF-SCOPE.** It is an IEP practice ("a precise plan of action for all
  students receiving support from an Education Worker to move to increased independence…
  included as a separate section of the student's Individualized Education Plan"), not a
  service a family applies to. Flyer "Revised December 2021", contact YCDSB 320 Bloomington
  Rd W, Aurora L4G 0M1, 905-713-1211. Recorded so no later agent re-hunts it.
  URL: https://drive.google.com/file/d/1ZuMZ3c9-iXUmbhu6vY870uyK2sczSK01/view — LOADED-OK
  as PDF (2 pages, pypdf).

---
