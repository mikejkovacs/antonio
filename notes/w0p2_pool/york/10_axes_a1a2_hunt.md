# York W0P2 — FINDER 10 — AXES A1 (school-board special education) + A2 (condition-specific family associations)
STATUS: IN PROGRESS (started 2026-08-19)
Rules applied: "Ontario" appended to every WebSearch; M-postal disqualification rule; sibling-index rule (211central.ca x centralhealthline.ca).

## HUNT LOG (chronological; nulls included)

### Phase 1 — repo grounding (Read/Bash, no web)
- Read `00_finder_brief.md`, `00_inventory_york.md`, `09_critic.md` (full).
- `data/local_resources.csv` — searched for school boards, Down syndrome, learning disabilities,
  Easter Seals, VOICE, OPVIC, Bright Children. **RESULT (load-bearing):** Antonio carries
  `loc_hwdsb_specialed`, `loc_hwcdsb_specialed`, `loc_csviamonde_specialed`,
  `loc_cscmonavenir_specialed` — ALL FOUR scoped `serves_municipalities: Hamilton`. **No York board
  row of any kind.** Also carries `loc_halton_down_syndrome` and `loc_centre_diverse_learners`
  (ex-Learning Disabilities Association of Halton-Hamilton) — the Halton analogues of two of my
  York candidates. A1 and A2 are therefore carried categories with a missing area, not new categories.
- `data/programs.csv` — `prog_sea` (Special Equipment Amount) and `prog_iep` (IEP/IPRC) are carried
  PROVINCIALLY; `prog_easterseals_on_equipment` and `prog_access2` carry Easter Seals provincially.
  So the board-specific *route* is the only local gap on those.
- Pool greps: `LDAYS` appears ONLY in `08_sub_a_grants.md` + `00_corrections_08_gapfill.md`;
  `OPVIC` / `VOICE for Deaf` / `Bright Children` appear ONLY in `09_critic.md` (i.e. the critic's own
  leads) — confirming the critic's "in no finder file" claim.

### Phase 2 — YRDSB (axis A1), direct URL probing (curl + browser UA)
NULL PROBES (recorded so a truncated hunt is distinguishable from a converged one):
- `https://www2.yrdsb.ca/schools/special-education/special-education-advisory-committee` → **404**
- `https://www2.yrdsb.ca/schools/special-education` → **404**
- `https://www.yrdsb.ca/programs/special-education/special-education-advisory-committee-seac` → **404**
- `https://www2.yrdsb.ca/about-us/committees/special-education-advisory-committee` → **404**
- `https://www2.yrdsb.ca/about-us/board/committees/special-education-advisory-committee-seac` → **404**
- `https://www.yrdsb.ca/sitemap.xml` and `https://www2.yrdsb.ca/sitemap.xml` → **404 (no sitemap at root)**
  ⚠ NOTE FOR THE RUNBOOK: yrdsb.ca returns a **404 page that is 84 KB of full site chrome**. A
  size-only or "did it return HTML" check reads it as a successful load. Check the status code.
  ⚠ The live special-education tree is `/student-support/special-education/…`, NOT `/programs/…`
  and NOT `/schools/…`. `www.yrdsb.ca` and `www2.yrdsb.ca` serve identical content.
- WebSearch #1 (Ontario appended): `YRDSB Special Education Advisory Committee SEAC members
  association Ontario` → located the live path; also surfaced `yrdsb.civicweb.net` (the board's
  eSCRIBE-equivalent minutes portal) as an unexploited registry lane.

LOADED-OK (curl, browser UA, HTTP 200 each):
- `/student-support/special-education` (124 KB)
- `/student-support/special-education/special-education-advisory-committee-seac`
- `/student-support/special-education/special-education-advisory-committee-seac/seac-members-list`
  → **the whole 14-organisation roster with addresses, phones and emails; page stamped
  "Updated August 10, 2026"** (nine days before this sweep = strong currency evidence)
- `/student-support/special-education/specialized-equipment-allocation-sea`
- `/student-support/special-education/special-equipment-allocation-sea/ignite-technology-grant`
- `/student-support/special-education/transitions-hub`
- `/student-support/special-education/transitions-hub/adulthood`
- `/student-support/special-education/transitions-hub/skill-development-day-program-pathway`
- `/student-support/special-education/special-education-plan`
- `/student-support/special-education/work-experience-program`
- `/community/community-supports` — **47,499 characters of a board-curated agency directory in 14
  categories** (2SLGBTQIA+ · Accessibility Services · Clothing · Community Centres & Libraries ·
  Crisis and Support Lines · Culturally-Relevant and Newcomer · Financial & Employment · Food &
  Nutrition · Housing · Legal · Mental Health Community Services · Recreation Subsidies · Sex
  Assault & Human Trafficking · Transportation Services · Other Resources). This is the single
  highest-yield artefact of my run after the SEAC roster.
- `/community/special-interest-service-providers` — paid third-party lunch/after-school programs;
  OUT OF SCOPE (private vendors) but its selection criteria include *"provide accessibility for
  students who cannot afford to participate"*; 2026-2027 applications close **September 11, 2026**.
- PDF `https://www2.yrdsb.ca/sites/default/files/2025-06/TransitionStrategy.pdf` — downloaded via
  curl, **HTTP 200, 3,444,306 bytes** ("YRDSB Transition Strategy: Toward Disability Justice").

### ⭐ METHOD FIND — the DSAYR currency gap is CLOSED, and the method generalises
The critic left F2 (DSAYR) with one open test: *"currency ⚠ — the site's news feed is empty."*
**The empty feed is a RENDERING artefact, not dormancy.** `https://dsayr.ca/` renders
"Latest News / No more posts" (a broken loop query), but the site is WordPress and its REST API
answers:
- `https://dsayr.ca/wp-json/wp/v2/posts?per_page=10&_fields=date,title,link` → **HTTP 200, 7 dated
  posts**, most recent **2026-06-06 "21st Annual DSARY Summer Picnic"**, then 2026-02-21
  "Winterfest Bowling", 2025-10-26 "21st Annual Buddy Walk", 2025-10-02 "AGM and Speaker Night",
  2025-06-07 "Dsayr Summer Picnic 2025", 2025-03-21 "World Down Syndrome Day in York Region".
- `https://dsayr.ca/wp-json/tribe/events/v1/events` → total 0 (the Events Calendar plugin is empty —
  which is why the front page tile is blank; the *posts* are where the org publishes).
**RUNBOOK ITEM:** an empty or "No more posts" news feed on a rendered WordPress page is NOT evidence
that an organisation is dormant. Probe `/wp-json/wp/v2/posts` (and `/feed/`) before writing a
currency doubt. This is the same class of silent failure as the collapsed-accordion miss.

### ⭐ CORRECTION-GRADE FIND — `ldayr.org` is DOMAIN-SQUATTED and YRDSB still publishes it
- `https://ldayr.org/` → **HTTP 200, 11,338 bytes — a Turkish online-casino page** ("Abebet Casino",
  welcome-bonus copy). It is NOT the Learning Disabilities Association's site in any form.
- YRDSB's own `/community/community-supports` page publishes *"The Learning Disabilities Association
  of York Region … info@ldayr.org"* — i.e. the board's curated family-facing index routes families
  to a hijacked domain and a stale organisation name.
- The live organisation is `https://ldays.org/` — **Learning Disabilities Association of York-Simcoe
  (LDAYS)** — HTTP 200, 100 KB.
This is the "after a relaunch/rename a stale URL is worse than no URL" pattern, and the reason the
finder brief says a 200 is not a load. **Any Antonio row must use `ldays.org`, never `ldayr.org`.**
