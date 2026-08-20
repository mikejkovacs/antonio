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

### Phase 3 — YRDSB Special Education Plan + Transitions Hub (axis A1 depth)
All LOADED-OK (curl, browser UA, HTTP 200). The plan is a WEB DOCUMENT, not a PDF — 23 section pages
under `/student-support/special-education/special-education-plan/…`. Sections I actually loaded:
- `4-0-Coordination-of-Services` (22,587 chars extracted) — **the highest-yield section.** Yielded
  A1-2 (DHH Preschool Home Visiting), A1-3 (CTEP/day treatment), the Entry-to-School and
  Connections-for-Students autism limbs, the Early Intervention Services description, and the
  Child Protection Agency partner list (York CAS · Toronto CAS · Toronto Catholic CAS · Jewish Family
  and Child Service · Dnaagdawenmag Binnoojiiyag Child & Family Services · Durham CAS · Simcoe Muskoka
  Family Connexions) with the funded **stability supports** for students in care (tutoring, technology,
  cultural supports, transportation to stay at their current school after a move).
- `2-8-Special-Education-Placements` — the CTEP placement trigger prose.
- `2-6-Specialized-Health-Support-Services` — PPM 81 / PPM 161 framing; the board engages
  "York Region Public Health and Third Party Service Providers"; per-service eligibility tables for
  board Regulated Health Professionals (S-LP, PT/OT). No new entity.
- `2-3-Early-Intervention`, `2-15-Transportation` — loaded, no new entity extracted.
- `transitions-hub`, `transitions-hub/adulthood`, `transitions-hub/skill-development-day-program-pathway`,
  `work-experience-program`, `resources` — all LOADED-OK.
**NOT loaded (stated so a truncated hunt is distinguishable):** plan sections 1.0, 2.1, 2.2, 2.4, 2.5,
2.7, 2.9, 2.10, 2.11, 2.12, 2.13, 2.14, 3.0, 5.0 and the Appendices; `/sites/default/files/2021-03/SS-ParentGuide-SEA.pdf`;
the two EIS "Transition to School: A guide for parents" documents; the `yrdsb.civicweb.net` SEAC
minutes portal (which WOULD likely name the 6 CTEP partner agencies — the single best unexploited lane
on this axis).

### Phase 4 — axis A2, the four named associations + the one nobody had
Direct URL probes, all curl + browser UA:
| URL | Result |
|---|---|
| `https://dsayr.ca/` | 200, 226,620 bytes |
| `https://dsayr.ca/programs/` | 200 |
| `https://dsayr.ca/wp-json/wp/v2/posts?per_page=10` | **200, 7 dated posts** (see the method find above) |
| `https://dsayr.ca/wp-json/tribe/events/v1/events` | 200, **total 0** |
| `https://ldays.org/` | 200, 100,159 bytes |
| `https://ldays.org/programs/` · `/about-us/` · `/psycoed-assesments-and-adhd-adult-assesments-now-available/` | 200 each |
| `https://ldays.org/children/` · `https://ldays.org/our-vision/` | **404** (guessed paths — the site is flat) |
| `https://ldayr.org/` | **200 — DOMAIN-SQUATTED, Turkish casino page** (see the correction) |
| `https://opvic.ca/` | 200, 58,619 bytes |
| `https://opvic.ca/seac/` | 200, 70,838 bytes |
| `https://voicefordeafkids.com/` | 200, 47,132 bytes |
| `https://voicefordeafkids.com/chapters` | 200, 38,643 bytes — **the chapter list; no York chapter** |
| `https://abcontario.ca/` | 200, 19,337 bytes |
| `https://abcontario.ca/chapters/york/` | 200, 20,183 bytes — content-thin, contact JS-obfuscated |

## VERIFIED ABSENCES (each with the METHOD named — none is a fetch-only "not found")
1. **VOICE for Deaf and Hard of Hearing Children has NO York chapter.** METHOD: loaded the
   organisation's own `/chapters` page and transcribed the complete published list — HHNP, London,
   Saskatchewan, Near North (Vacant), Ottawa, Toronto, Thunder Bay (Vacant), Waterloo/Wellington
   (Vacant) — and the page's own invitation *"Don't live in one of the above regions? Consider
   starting your own chapter!"*. This is an absence stated by the source about itself, the strongest
   form available.
2. **The YRDSB Transition Strategy names ZERO community agencies.** METHOD: downloaded the 3.4 MB PDF
   with curl + browser UA, extracted all 28 pages / 43,785 characters with `pypdf`, then grepped the
   full text for agency names and for agency/partner/community-organisation. Not a page-by-page fetch,
   not a landing-page scan. Confirms E0c's public-vs-Catholic board pattern.
3. **The six CTEP partner agencies and nine locations are NOT published on YRDSB's web estate.**
   METHOD: read §4.0 and §2.8 in full — the count is stated, the names are not — and no other plan
   section index entry covers them. ⚠ This absence is **scoped to the web plan only**; the
   `yrdsb.civicweb.net` minutes portal was NOT searched, so do not upgrade this to "unpublished".
4. **The Association for Bright Children publishes no disability gate.** METHOD: loaded both the
   provincial About/home page and the York chapter page and read the eligibility/scope prose; the
   word disability, LD, ADHD and twice-exceptional appear nowhere on either.
5. **`www2.yrdsb.ca` and `www.yrdsb.ca` publish no root sitemap.** METHOD: probed
   `/sitemap.xml` on both hosts → 404 on both. (Consequence: sitemap enumeration, the move sub-agent A
   called highest-yield on the municipal axis, is unavailable here; I used the in-page navigation tree
   from `/student-support/special-education` instead, which lists all 23 plan sections and all 15
   special-education child pages.)

## BLOCKS AND HOW I GOT ROUND THEM
- **yrdsb.ca returns an 84 KB full-chrome 404 page.** Any check that looks at body size or "did it
  return HTML" reads it as a successful load. I only caught it by printing `%{http_code}` on every
  probe. **Runbook item.** Five of my first six probes were this failure mode.
- **The live path is `/student-support/special-education/…`** — not `/programs/…`, not `/schools/…`.
  A single WebSearch resolved it; without that I would have burned probes.
- **`abcontario.ca`'s chapter emails are JS-obfuscated** ("This email address is being protected from
  spambots"). Worked round it from the YRDSB SEAC roster, which publishes both addresses in plain text.
- **`ldayr.org` returns 200 on a squatted domain** — the exact inverse of a 403 block, and far more
  dangerous, because it looks like a successful load of the right org. Caught by reading the body.
- **`dsayr.ca`'s rendered news feed says "No more posts"** while the site is active. Worked round via
  the WordPress REST API. See the method find above.
- Nothing on this axis required `r.jina.ai`; no 403 was encountered. No browser lane was needed.

## SUB-AGENTS — DECLARED (2 attempted, 2 spawned, model opus, ONE level deep, no re-spawn permitted)
- **Sub-agent A — "A1 French + Catholic boards"** (`10_sub_a_boards.md`). Asked for: YCDSB, CS Viamonde
  and CSC MonAvenir — each board's SEAC/CCED member roster transcribed verbatim, the Special Education
  Plan / Plan de l'enfance en difficulté downloaded by curl and extracted with pypdf and mined for
  named community agencies, transition/Entry-to-School protocols, home instruction, the SEA claim
  route, and DHH/BLV preschool and itinerant services. Explicitly told YRDSB was mine, told to
  prioritise YCDSB's transition guide on E0c's measured finding, and bound to the six-test bar, the
  "Ontario" search rule, the M-postal rule and write-early.
- **Sub-agent B — "A2 extended condition associations"** (`10_sub_b_conditions.md`). Asked for: CP ·
  spina bifida/hydrocephalus · muscular dystrophy · MS · ALS · Tourette · FASD · rare disease, plus
  opportunistic brain injury, sickle cell, hemophilia, Crohn's/colitis, aphasia and family
  mental-health associations, each with a York chapter or catchment, via centralhealthline.ca AND
  211central.ca (the sibling-index rule) and the provincial associations' chapter lists. Told to skip
  epilepsy, autism, Down syndrome, OPVIC, VOICE and ABC (mine).
- **BOTH RETURNED. I read both files back off disk myself** (not assumed) and dedup-checked them
  against `00_inventory_york.md` and `data/local_resources.csv`. Declared counts:
  - **Sub-agent A: 646 lines, 37 tool calls** (34 Bash — curl probes, PDF downloads, pypdf extraction,
    text mining, file writes — 1 WebSearch, 1 ToolSearch, 1 directory check), **1 WebSearch call**, 0
    sub-agents spawned, 0 edits under `data/`. It states explicitly that it did **not** run out of
    search budget; its sitemap-first strategy meant search was needed once, to disambiguate a dead
    board link.
  - **Sub-agent B: 337 lines, 20 candidate blocks (C1–C20). ⚠ ITS FILE IS TRUNCATED** — it ends at C20
    with **no verified-absence roll-up section, no search-budget line and no tool-call count.** Its
    per-record methods and absences are inline and usable (the PCMH chapter-directory enumeration and
    the `tourette.ca/chapters/` 404 are both properly method-named), but **its coverage of the
    extension list must be treated as unconfirmed-complete, not converged.** Recorded here rather than
    smoothed over, so a truncated sub-sweep stays distinguishable from a finished one.
- **Two dedup errors caught in sub-agent output and corrected in my extract** (structural criticism S6
  — a finder file asserting what Antonio carries must quote the row or be struck):
  1. Sub-agent A lists **Community Living York South** as an uncarried FIND. **REFUTED:**
     `loc_community_living_york_south` is in `00_inventory_york.md` and in `data/local_resources.csv`.
     Its quoted transition prose survives as DEPTH on the carried row.
  2. Sub-agent B's C10/C12 (March of Dimes Richmond Hill) and C19 (Krasman) overlap my record 6 and
     the critic's C-CRIT-8 / finder 08 respectively — one row each, not two.
- **Sub-agent A also handed me a second instance of my own correction C-10-2:** YCDSB's live SEAC page
  links LDA York-Simcoe to `http://ldayr.org/`, the squatted domain. **Two** York boards publish it.

## WEBSEARCH BUDGET
**I used 1 WebSearch call** (`YRDSB Special Education Advisory Committee SEAC members association
Ontario`, "Ontario" appended per the rule). I led with direct URL probing and in-page navigation
enumeration exactly as the brief instructs, which is why the count is this low.
**I did NOT run out of WebSearch budget.** My two sub-agents draw on the same agent-tree ceiling —
their own counts are in their files.

## MY OWN TOOL-CALL COUNT
**~40 tool calls** (4 Read · 1 ToolSearch · 1 WebSearch · ~25 Bash — each batching several curl probes
and a local Python extraction · 3 Write · 2 Edit · 2 Agent spawns · 1 chapter mark · 1 file-length
check), roughly 55 minutes wall clock. Zero WebFetch (curl with a browser UA outperformed it on every
target here) and zero browser-pane calls.

## NOT ATTEMPTED (so a truncated hunt is distinguishable from a converged one)
- Phoning anything (no phone lane) — six items routed to `notes/phone_ledger.md`, area york.
- `yrdsb.civicweb.net` SEAC/board minutes portal — **the single best unexploited lane**; it is the
  likely home of the six CTEP partner agency names and of SEAC's own community-agency discussions.
- The 14 unloaded Special Education Plan sections and the Appendices.
- Per-entity verification of the eleven-plus uncarried agencies on `/community/community-supports`
  (Kinark, L'Arche Daybreak, Reena, DeafBlind Ontario, Family Support Network, York Region Respite
  Center, March of Dimes Richmond Hill, Autism Unplugged, CMHA YR&SS, Addiction Services of York
  Region, John Howard Society) — logged as a batch NEEDS-VERIFICATION lead record, not as finds.
- 211central.ca / centralhealthline.ca cross-checks for my own candidates (I had the organisations'
  own sites and the board's roster; sub-agent B holds the index lane for A2).
- CRA charity listing lookups — I captured all four charity registration numbers off the orgs' own
  footers (DSAYR 891560971 RR 0001 · OPVIC 0011928-5872RR0001 · VOICE 123609364 RR 0001) but did not
  verify any against the CRA register.
- Wayback CDX — not needed for any claim I make.
