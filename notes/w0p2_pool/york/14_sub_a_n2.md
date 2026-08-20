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
