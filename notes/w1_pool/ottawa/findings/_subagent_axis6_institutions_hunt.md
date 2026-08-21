# Ottawa — Axis 6: Institutions — hunt record

Sweep of seven named institutions (Algonquin College, La Cité collégiale, Carleton
University, University of Ottawa, CHEO, The Ottawa Hospital Rehabilitation Centre, Perley
Health) for community-facing (non-enrolled/non-patient) programs. This is the companion
hunt record to `_subagent_axis6_institutions.md`.

## Method, overall

- Grepped `data/local_resources.csv` and `data/programs.csv` for each institution's name
  BEFORE writing up any candidate, per the brief's mandatory step. Baseline result: zero
  hits for Algonquin, La Cité, Carleton, University of Ottawa/uOttawa, CHEO, "Rehabilitation
  Centre" (Ottawa-specific — the string DOES hit Hamilton's `loc_rjchc` and
  `loc_sciontario_hamilton` rows, both irrelevant to Ottawa and confirmed as such by
  reading the matched rows), and Perley. CHEO also independently checked and returns one
  incidental hit in `prog_enhanced_respite` that only cites an ontario.ca URL and does not
  name CHEO as an agency — not a duplicate.
- Led with direct URL probing and sitemap/own-site navigation per the brief's tooling
  rules; used `r.jina.ai` as the default renderer for JS-heavy or Cloudflare-fronted sites,
  and fell back to WebFetch when `r.jina.ai` returned only cookie-consent/mega-nav chrome
  (this happened specifically on ottawahospital.on.ca's relaunched Drupal site — WebFetch
  succeeded where r.jina.ai did not, worth carrying forward for any later Ottawa Hospital
  page).
- Used the Read tool's native PDF support once, on a PDF found via WebSearch
  (`Horizons-LIFE-program-at-Algonquin.pdf`) — worked cleanly, no extraction issues.
- WebSearch was used more heavily than a pure own-site sweep for the university/hospital
  institutions specifically because their own navigation trees are large and a
  keyword-targeted search located the relevant sub-pages faster than a blind crawl; direct
  URL loads were still used to VERIFY every WebSearch lead before writing it up, except
  where explicitly flagged as an unverified lead (Perley's Adult Day Program and Guest
  House/Respite House, the Rehabilitation Consumer Advisory Committee at TOHRC).

## Per-institution queries and results

### Algonquin College
- WebSearch: `Algonquin College "Community Integration through Cooperative Education"
  Ontario` → no CICE-named program at Algonquin (exists at Durham, Sault, St. Clair — not
  here). Established Algonquin does NOT have a direct CICE analogue by that name.
- WebSearch: `Algonquin College program developmental disability not enrolled community
  Ontario` → surfaced the AAADD cancellation controversy (TCF-FCA advocacy article,
  211north.ca record, the college's own now-404 program page, several news outlets).
- Direct load: `algonquincollege.com/cal/` (r.jina.ai, 200) — full nav read, all
  community-facing leads (Register, Student Portal, Express Registration, Student
  Resources, Faculty Resources, Test Services, CAL Services, Apprenticeship Success
  Centre) confirmed enrolled-student-only.
- Direct load: `algonquincollege.com/access/aaadd/` — **410 Gone** ("This site has been
  archived or suspended"). Confirms the program page was formally retired.
- Direct load: `algonquincollege.com/access/` (r.jina.ai, 200) — current Academic Access
  Centre program list; AAADD/LIFE absent, confirming delinking from the college.
- WebFetch: `ctvnews.ca/.../algonquin-college-to-phase-out-adult-special-needs-program...`
  → page loaded (200) but article body did not extract past the site's navigation chrome in
  the render obtained; WebSearch's own synthesis (same URL cited as source) supplied the
  phase-out date and reasoning, treated as sufficiently corroborated given the URL itself
  loaded and the nav/metadata confirmed it as the right page (published 2025-05-25).
- WebSearch: `Algonquin College "LIFE" program "Living, Independence, Functional Skills"
  young adults intellectual disability autism 2026` → located
  `horizonsbehaviourconsulting.com/adult-life-program/` and the SCS PDF flyer.
- Direct load: `horizonsbehaviourconsulting.com/adult-life-program/` (r.jina.ai, 200) — full
  program content.
- Direct load: `scsonline.ca/wp-content/uploads/2026/04/Horizons-LIFE-program-at-
  Algonquin.pdf` via curl + native PDF read — 1-page flyer, matches web page.
- Direct load: `scsonline.ca/2026/04/10/algonquin-college-life-program/` (r.jina.ai, 200) —
  dated news post, cross-links to the CHEO Transition to Adulthood post (this is how CHEO's
  Foundational Family Services was found — see below).
- WebSearch: `Horizons Behaviour Consulting LIFE program Algonquin College cost tuition
  apply eligibility ages` → cost figures ($2,750/term, $1,375 spring) and Passport-funding
  detail, via synthesis of multiple hits including the same PDF and web page already
  loaded directly — NOT independently re-verified verbatim on a freshly loaded page this
  pass, flagged as medium confidence in the findings file.
- `web.archive.org/cdx/search/cdx?url=algonquincollege.com/access/aaadd*` — worked once
  (returned a long history of old AAADD snapshots back to 2006), then Internet Archive
  returned a **"Temporarily Offline"** 503-style HTML page on a second, broader CDX query —
  not retried; not needed once the 410 and the news coverage were both in hand.
- `algonquincollege.com/sitemap.xml` → 301 redirect to `wp-sitemap.xml` (not itself walked
  in full — time budget; the direct-URL + WebSearch combination was sufficient to find and
  verify AAADD/LIFE without a full sitemap crawl).

### La Cité collégiale
- WebSearch: `Collège La Cité "intégration communautaire" cooperative education ICEC
  Ottawa program` → located the program's own page directly plus 211/scsonline
  corroboration.
- Direct load: `collegelacite.ca/en/programmes/41668` (r.jina.ai, 200) — full program page,
  two passes to capture overview+admission conditions and then curriculum+fee table.
- Direct load: `collegelacite.ca/en/services-communaute` (r.jina.ai, 200) — full "Services
  à la communauté" page; every listed service read and found to lack a disability hook.
- Did not crawl La Cité's full sitemap or navigation beyond these two direct targets — the
  earlier finder's SEAC-snowball find (already in 06_snowball.md) meant this was a
  verify/extend pass, not a from-scratch sweep, so effort was concentrated on confirming
  and enriching that one candidate plus one adjacent community-services check.

### Carleton University
- WebSearch: `Carleton University READ Initiative Ottawa disability program` → established
  READ Initiative has been absorbed into "Accessibility Institute"; surfaced the Onley
  Initiative and CUAEL project.
- Direct load: `carleton.ca/accessibility-institute/` (r.jina.ai, 200) — full top
  navigation read.
- Direct load: `carleton.ca/accessibility-institute/projects/completed-projects/
  onley-initiative/` (r.jina.ai, 200) — confirmed "Completed Projects" filing and
  employer/student-facing framing.
- Direct load: `carleton.ca/accessibility-institute/student-accessibility-champions/`
  (r.jina.ai, 200, though body mostly nav in this render — URL/menu placement under
  "Employment" made audience clear regardless).
- `curl -sIL carleton.ca/read/` and `carleton.ca/pmc/read/` → both 301 redirects, confirmed
  destinations (`/accessibility-institute/` and a 2025 PMC exam-tips blog post
  respectively) — the `/pmc/read/` redirect target is UNRELATED to the READ Initiative
  (likely a coincidental old short-URL reuse), noted so a later agent doesn't chase it.
- WebSearch: `Carleton University community clinic speech language psychology autism
  families Ottawa open to public` → returned only private Ottawa practices and
  eMentalHealth/Champlain Healthline listings, none Carleton-run. Treated as sufficient to
  rule out a Carleton-run clinic without a full own-site sitemap crawl, given the null
  result was consistent and specific.
- WebSearch: `Carleton University "Kids on Campus" OR summer camp autism disability
  inclusion Ottawa` → found Carleton STEM Camps (general, inclusion-themed sessions, no
  disability eligibility gate) and, notably, `scsonline.ca/2026/02/27/summer-camps-list-
  2026/` — a cross-reference resource worth flagging to a Phase B recreation-axis sweep,
  not opened in full this pass.

### University of Ottawa
- WebSearch: `University of Ottawa community clinic disability family program not students
  uOttawa` → returned mostly Community Legal Clinic (already carried) and Family Medicine
  residency program noise; did not directly surface CPSR.
- WebSearch: `uOttawa "Roger Guindon" OR "Faculty of Health Sciences" clinic community
  speech audiology psychology public Ottawa` → surfaced the School of Rehabilitation
  Sciences graduate-program pages (Audiology, SLP, OT, PT) — these are degree programs with
  clinical PLACEMENT components in external settings, not a standalone public clinic; no
  in-house public clinic page was found. NOT independently sitemap-swept — recorded as a
  probable-but-not-fully-verified absence in the findings file.
- WebSearch: `"University of Ottawa" psychology training clinic community services low
  cost uOttawa` → located the Centre for Psychological Services and Research (CPSR)
  directly.
- Direct load: `uottawa.ca/faculty-social-sciences/centre-psychological-services-research/
  client-services` (r.jina.ai, 200) — full page: fees, who-we-serve, services offered,
  live monthly-revised waitlist statuses, contact.
- Did not independently load the CPSR parent hub page or the 211/Champlain Healthline
  corroborating entries — the client-services child page was judged sufficient on its own
  (first-party, complete, dated).

### CHEO
- WebSearch: `uOttawa autism research family program CHEO partnership community Ottawa` →
  surfaced CHEO's Foundational Family Services page, Autism Services page, and "Next
  steps: Ottawa" page directly.
- Direct load: `cheo.on.ca/en/clinics-services-programs/family-foundational-services.aspx`
  (r.jina.ai, 200) — THREE separate passes at increasing offsets (`sed -n '1,200p'`,
  `'200,400p'`, then a targeted `grep -n -i -A5` pass for "transition to adult|sibling|
  toilet") were needed to get past the long navigation header and reach the full program
  catalogue, which runs to roughly 800 lines of rendered markdown on this single page.
  Confirmed the page's own "Last updated: February 2026" footer.
- Background bash call: `r.jina.ai/.../forms.cheo.on.ca/en/Autism-Program/Foundational-
  Family-Services` — ran long (>120s), was moved to background and completed, but returned
  mostly chrome/redirect scaffolding rather than live session-date content in the time
  available; not re-run, since the parent page's own embedded program descriptions were
  judged sufficient for the evidence bar (they include verbatim programme descriptions,
  age bands and the registration route, just not live calendar dates).
- Direct load: `scsonline.ca/2026/04/08/register-for-cheo-foundational-family-services-
  transition-to-adulthood-series/` (r.jina.ai, 200) — dated 2026-04-08, gave concrete 2026
  Transition to Adulthood series dates (May 19 + 26) and confirmed this was the exact
  cross-link that led here from the Algonquin LIFE program finding's own "Post navigation"
  links — a genuinely useful discovery technique (SCS's `category/community/` feed chains
  related Ottawa institutional finds together).
- WebSearch: `CHEO camp Ottawa disability children family program summer` → surfaced an
  "Autism School Support Transition Camp" (OAP-registration-gated) and a "Community
  supports" routing/links page — neither independently opened this pass, flagged in the
  findings file as an unverified lead / a routing page respectively.
- Direct load: `cheo.on.ca/en/resources-and-support/transition-to-adult-care.aspx`
  (r.jina.ai, 200) — confirmed this is itself a routing/resource page (links out to
  clinic-specific transition pages like Neurology's), not a standalone program; not
  written up as a candidate per the brief's routing-page rule.
- Direct load: `cheo.on.ca/en/clinics-services-programs/next-steps-ottawa.aspx` (r.jina.ai,
  200) — used specifically to read CHEO's full A-Z Autism Services sub-navigation
  (School Support Program, School Support Services, Urgent Response Services, NDH PFAC),
  none of which were independently opened this pass — flagged for Phase B.

### The Ottawa Hospital Rehabilitation Centre
- WebSearch: `"Ottawa Hospital" "Rehabilitation Centre" community program driving
  assessment peer support Ottawa` → surfaced the Driving Rehabilitation Service (multiple
  independent index corroborations: 211ontario, Champlain Healthline) plus incidental
  mentions of community-based ABI life-skills programming, a chronic-pain group program,
  and a "Rehabilitation Consumer Advisory Committee."
- Direct load attempt #1: `r.jina.ai/https://www.ottawahospital.on.ca/en/departments-and-
  services/rehabilitation-centre/specialty-services-care-stream/driving` → returned ONLY
  cookie-consent-banner chrome and mega-navigation, twice, across two separate `sed`
  offset windows (`1-150`, `200-400`). **The Ottawa Hospital's site appears to have
  recently relaunched onto a JS-heavy Drupal build that r.jina.ai does not render past the
  cookie/nav layer** — noted as a host-specific tooling failure for any future Ottawa
  Hospital page.
- Direct load attempt #2 (successful): same URL via **WebFetch** instead of r.jina.ai —
  got the full page body (what-it-is, eligibility, cost, referral requirements, contact,
  approvals). **WebFetch succeeded where r.jina.ai failed on this specific host** — the
  opposite of the more common pattern in this pool where r.jina.ai clears blocks WebFetch
  can't. Recorded as a reusable tooling note.
- Same failure/success pattern repeated on `ottawahospital.on.ca/en/departments-and-
  services/rehabilitation-centre/programs` — r.jina.ai returned only nav chrome; not
  re-tried via WebFetch since the Driving Rehabilitation Service page already supplied a
  strong candidate and time budget was moving to the next institution.
- WebFetch: `champlainhealthline.ca/displayservice.aspx?id=212344` → full corroborating
  record, independently dated "Last updated April 30, 2026," with a $900 fee figure and a
  slightly different phone number/fax route than the hospital's own current page — recorded
  as an explicit cross-source discrepancy in the findings file rather than silently picking
  one number.
- WebSearch: `"Ottawa Hospital Rehabilitation Centre" "Rehabilitation Consumer Advisory
  Committee" OR "chronic pain" community program peer` → surfaced the Chronic Pain
  Management Program (self-management group, strong peer-support component, but no clean
  disability-specific eligibility gate found — recorded as checked-but-not-written-up) and
  the RCAC (recorded as an unverified lead only, sourced from a WebSearch snippet whose
  likely origin, a 2017-dated PDF handbook, is itself a currency concern).

### Perley Health
- WebSearch: `Perley Health Ottawa community program family caregiver not resident
  veterans campus` → surfaced the Adult Day Program, Guest House, and the newly-announced
  Active Seniors and Veterans Living Centre (ASVLC).
- WebSearch: `Perley Health "Adult Day Program" eligibility age dementia Ottawa` →
  established the 55+ age floor and the dementia-diagnosis gate via synthesis of multiple
  index snippets (champlainhealthline, 211ontario, dementia613.ca, caredove.com) — **NOT
  independently loaded on a primary Perley Health page this pass**; recorded explicitly as
  a LOW-MEDIUM-confidence lead in the findings file, not a fully verified find, given the
  time budget was by this point concentrated on closing out the institution set rather than
  opening a seventh institution's every page in full.
- Direct load: `perleyhealth.ca/active-living-centre-announcement` (r.jina.ai, 200) — full
  press-release page; confirmed clean seniors/veterans-only framing (Ministry for Seniors
  and Accessibility quoted), no disability-specific stream. Ruled OUT.
- WebSearch: `Perley Health "Centre of Excellence" research innovation frailty community
  Ottawa program` → confirmed the Centre of Excellence in Frailty-Informed Care is a
  research/knowledge-translation institute for older adults and Veterans, uOttawa-affiliated
  research chair, "frailty" as its organizing clinical concept (not a tracked disability
  category, and explicitly an older-adult concept). Ruled OUT as a verified absence on the
  same shape as Carleton's Accessibility Institute.
- Perley Health's own sitemap was NOT walked — this institution received the least direct
  own-site verification of the seven, reflected honestly in the lower confidence tier
  assigned to its two candidate leads.

## Verified absences recorded (grain + method + source, per the brief's bar)

1. **Algonquin College Centre for Accessible Learning** — grain: the CAL's own full
   navigation tree (Register, Portal, Express Registration, Student Resources, Faculty
   Resources, Test Services, CAL Services, Apprenticeship Success Centre). Method: full
   page load + read of every linked tile's own description. Source: `algonquincollege.com/
   cal/`. Result: every single tile gates on Algonquin enrollment. Distinguishes "no
   community programme" (true here) from "no help available" (false — CAL genuinely serves
   its own students well; this is a population-mismatch absence, not a coverage gap).

2. **Carleton University READ Initiative / Accessibility Institute as a family-facing
   service** — grain: the Institute's full top navigation (About, Research, Training,
   Leadership, Engage) plus its two most family-adjacent projects opened in full (Onley
   Initiative, Student AccessAbility Training Program). Method: direct page loads. Source:
   `carleton.ca/accessibility-institute/` and its two named sub-pages. Result: every
   current activity is professional training, academic research, or enrolled-student
   support; the one project that most resembled family programming (Onley) is explicitly
   filed under Completed Projects and points outward to an employer-facing awareness
   campaign, not a family service.

3. **La Cité "Services à la communauté"** — grain: the page's own six listed services
   (restaurant-école, dental clinic, medical clinic, optometry clinic, reprographics, room
   rental). Method: full page load, every service's own description read. Source:
   `collegelacite.ca/en/services-communaute`. Result: genuinely public-facing (the page's
   own words: "des services... autant aux étudiants qu'à la communauté") but none carries a
   disability hook — "no programme keyed to disability," explicitly distinguished from "no
   help available" in the findings file.

4. **Perley Health Active Seniors and Veterans Living Centre** — grain: the program's own
   full announcement page. Method: direct load. Source:
   `perleyhealth.ca/active-living-centre-announcement`. Result: explicitly seniors/veteran-
   framed throughout, including a provincial Minister for Seniors and Accessibility quote;
   no disability-specific stream. Clean scope exclusion (seniors-only), not a
   disability-hook absence.

5. **Perley Health Centre of Excellence in Frailty-Informed Care** — grain: the Centre's
   own about/research/leadership pages (three URLs, read via WebSearch synthesis of their
   direct content, not all individually loaded in full — weaker leg than the other four
   absences on this list, flagged as such). Method: WebSearch across multiple Perley-owned
   URLs. Result: research/knowledge-translation institute for older adults and Veterans;
   "frailty" is an aging-specific concept outside this project's tracked categories and
   0-65 population.

## Sub-agents spawned

**Zero.** This finder's brief explicitly prohibits spawning sub-agents at this axis's
level ("yours may not spawn any"), and none were spawned.

## Tool-call count and time

Approximate tool-call count: **~55**, split roughly as: 2 Read (brief files) + 1 Read
(Phase A) + 1 Read (PDF, native) = 4 Read; ~20 Bash (curl/r.jina.ai/grep, several running
multiple sequential HTTP fetches inside one call); ~14 WebSearch; 3 WebFetch; ~10 Edit (to
the findings file, incrementally per institution); 3 Write (initial skeleton files); 1
ToolSearch. Ran for the full session without a background-task gap beyond the one CHEO
forms-portal fetch that was auto-backgrounded and completed on its own.

## "I ran out of search" — did NOT run out

WebSearch calls used: approximately 14 of the shared ~200-call ceiling for this
agent-tree. Well under budget. The sweep was NOT truncated by the search ceiling; where
institutions (Perley Health specifically, and to a lesser extent University of Ottawa's
rehab-sciences clinics) got less own-site verification than the others, that was a
deliberate time/effort allocation choice — concentrating verification depth on the
highest-value finds (Algonquin/Horizons LIFE, La Cité ICEC, CHEO Foundational Family
Services, uOttawa CPSR, TOH Driving Rehabilitation Service) — not a search-budget
exhaustion. This is flagged explicitly so a verifier can decide whether to spend further
budget closing out Perley Health and the uOttawa rehab-sciences absence to full confidence.
