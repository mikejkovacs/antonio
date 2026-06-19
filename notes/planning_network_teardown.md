# Planning Network (Partners for Planning) teardown — Phase 1

**Status:** research synthesis, 2026-06-18. Phase 1 of the action-source plan
([`plan_action_source_coverage.md`](plan_action_source_coverage.md)). Sibling to the books teardown
([`beta_resource_research.md`](beta_resource_research.md)) and the Leah teardown
([`resource_teardown_leah.md`](resource_teardown_leah.md)) — same 4-lens method (job / useful+why /
missing-stale / voice) + the six-priority read (JTBD · positioning · answer-design · UI · Layer 1
questions · problems). Two outputs: **§A Lessons** and **§B Lead-list** (the Phase 2 feed).

**Framing (non-negotiable, [[layer-one-freshness-commitment]]).** `planningnetwork.ca` is **valued but NOT
a source of truth** — non-gov association, demonstrably stale in places. We mine it for **leads + lessons**,
never imports. Every URL/fact below is a **candidate to verify** against the live gov source in Phase 2.
Nothing here is encoded to Layer 1 in this phase.

**Method.** Homepage enumerated the resource library (the `/resources` index itself is JS-only and was not
needed). A six-agent fan-out tore down the federal cluster (DTC ×3), the RDSP cluster (×3), the provincial
cluster (ODSP/SSAH/DSO), the action-guides + Henson + Independent Facilitation, the Benefits Wayfinder
(competitive study), and the four `get-connected` directories. All `/resources/*` pages were statically
fetchable; the `get-connected` **directory maps are JS-only** (listings render client-side).

---

## §A — LESSONS

### A0. Headline findings (read first)

1. **The real competitor is the Disability Benefits Compass, not the generic Wayfinder.** Prosper Canada
   runs *two* tools: the **Benefits Wayfinder** (`benefitswayfinder.org`, all-Canada, all-low-income) and a
   disability-specific **Disability Benefits Compass** (`disability.benefitswayfinder.org`, launched Nov
   2022) that explicitly serves *"individuals **and caregivers**,"* localizes province-first, and gives
   **step-by-step application guidance** for **5 core income benefits** (DTC, CPP-D, RDSP, CDB, provincial
   income support). The Compass sits squarely in Antonio's lane and is an **entrenched, gov-funded
   incumbent** (their self-reported: 70k Compass users; 300k Wayfinder; 911 orgs / 4,419 frontline staff
   trained; 86% of users applied to ≥1 benefit within 12 months, 43% wouldn't have without it). Full study
   in §A3. **Differentiation must be *felt*, not claimed** — "covers disability benefits / for caregivers"
   is already taken.

2. **"Action Guide" on this site means *reflective explainer*, never an ordered do-this-next artifact.**
   Both flagship "Action Guides" are a flat program-card directory (Funding & Support) or a philosophical
   essay (Passport Dollars). Neither branches, sequences, or says "start here." **The literal action-guide
   slot — ordered, dependency-aware, current-facts, do-this-next — is unoccupied.** That is precisely
   Antonio's wedge. (Positioning gold; queued to [`positioning.md`](positioning.md).)

3. **The site explains well but rarely connects you to the government to act.** The RDSP cluster (3 pages)
   surfaces **exactly one** real gov URL (a bare ESDC homepage); the decision-critical CRA RDSP page and the
   **ESDC Issuers form** are *named in prose but never linked*. This is the awareness→navigation gap the
   betas keep surfacing, shown from the best non-gov source — and it is the exact gap Antonio closes by
   carrying the **action source** (Phase 2/3).

4. **Stale landmines confirm the freshness thesis.** "LHIN" is still presented as a live program despite its
   2021 dissolution into Ontario Health / Ontario Health atHome; dollar figures everywhere are **undated and
   uncited** ($87,123 / $25,356 RDSP thresholds, ODSP $40k/$50k/$1,000/75%/$10k, $5,000 Passport, $15/hr,
   $2,500 IF cap, $10,000 Henson). Internal links route to a **legacy `hub.partnersforplanning.ca` domain** —
   a site-migration tell that the embedded numbers predate review. **Copy their freshness *reflex* where they
   have one; be the live, dated source where they aren't.**

5. **A second unmet job beyond discovery: post-allocation *utilization*.** "I have Passport dollars — now
   what / who processes claims / what can I spend on?" The Passport-Dollars guide and the SSAH eligible-vs-
   excluded list own this. Enumeration is solved; *filter / sequence / cross-program-reason / freshness /
   utilization / continuity* is the unmet job — same conclusion as the books and Leah teardowns, now from a
   third corpus.

### A1. Per-page 4-lens teardown (condensed)

*Full per-reader detail preserved in this session's transcript; condensed to the load-bearing points. Every
dollar figure is a **verify-candidate**, never a fact.*

**Federal — DTC cluster**
- **How to Apply for the DTC** *(understand+apply).* Borrow: the **"eligibility is the *effects* on daily
  living, not the diagnosis"** reframe (caregivers self-disqualify on diagnosis severity); the matter-of-fact
  **appeal framing** ("if denied: 90 days to file a notice of objection"). Missing: no sense of DTC *worth* or
  the **retroactive up-to-10-years** claim — a major missed motivator; sends Ontarians to a **BC-specific**
  self-assessment tool (Disability Alliance BC). Links the **T2201 form** directly (the flagship action URL).
- **Free DTC Application Support** *(find-a-provider).* High-value core fact: the federal government **funds
  free 1:1 DTC/benefits navigation** — the antidote to paid "DTC mills" that take a cut of the refund. States
  the DTC→CDB+RDSP gateway cleanly. **Gap: no clearly-surfaced Ontario navigator** — the named orgs are
  national or other-province; a caregiver still has to do the triage the page should do. Antonio could *be*
  that triage layer.
- **The Canada Disability Benefit** *(understand+apply).* **Standout pattern: the "Impact on Other Benefits"
  module** — proactively answers "will applying cost me my existing benefits?" (Ontario = confirmed
  no-clawback; CDB doesn't reduce CCB/CWB/GST). This is the bidirectional value prop in the wild. Gives 3
  apply channels + the official **CDB Estimator**. Stale-candidate: "$200/mo / $2,400/yr" max; the year-pinned
  "filed 2024 return" requirement rolls forward annually (a freshness trigger).

**Federal — RDSP cluster**
- **What is an RDSP?** *(understand).* Clean three-part stack (contribution + Grant + Bond, "$1 → up to $3");
  surfaces the two facts families miss — **retroactive eligibility up to 10 yrs** and **RDSP doesn't affect
  ODSP in Ontario**. **Zero external links** — convinced reader has nowhere to act.
- **After Opening an RDSP** *(ongoing-management).* The dated-figure **hotspot** ($87,123 grant threshold /
  $25,356 bond threshold / $10,500 carry-forward — all indexed, all unstamped). Borrow: the **"grants/bonds
  don't *belong* to you until they've been in the plan 10 years"** reframe (clearer than "clawback"); the
  **"pay service fees in cash, not from withdrawals"** clawback-avoidance tip; the **"verify your grant/bond
  actually landed"** proactive nudge.
- **The RDSP Calculator** *(router to tools).* Curates **two** non-gov calculators with an explicit trade-off:
  rdsp.com (PLAN Institute + Prosper, *simple lifetime breakdown*) vs. Reegan Financial (*year-by-year, with
  an early-withdrawal **clawback penalty** calc*). **Directly informs F19** — see UI notes.

**Provincial cluster**
- **How to Apply for ODSP** *(apply+steps).* Borrow: the four-phase arc + the **exempt-vs-counted asset**
  framing (primary residence/vehicle/RDSP exempt; $10k/12-mo gift allowance) — the "claim without tripping a
  clawback" knowledge. Stale-candidates: $40k/$50k asset limits, $1,000/mo + 75% clawback, $200/mo reporting.
  **Gap: omits the Disability Determination Package / Health Status Report** — the actual medical-eligibility
  bottleneck. No direct ontario.ca apply portal linked (only a legacy office locator).
- **SSAH Introduction** *(understand+apply).* Borrow: the **eligible-vs-excluded expense contrast** ("will
  this expense be reimbursed?") and the memorable **F-Words bucket** (Function/Family/Friends/Fun/Fitness/
  Future). Gap: no funding ceiling, and no "allocated-not-guaranteed" (waitlist) reality — the benefit-
  structure axis is absent. Child-only (≤18). Application **Form 006-1915E** referenced; MyDirectPlan is a
  third-party claim app (verify ministry endorsement).
- **Developmental Services Ontario** *(apply+steps, best-structured).* Borrow: the **honest numbered timeline
  with expectation-setting** — "two 3-hour assessment meetings, two character references, be patient, months"
  — exactly the wait-time clarity our F7 cycle wants. Reinforces the **psychoeducational-assessment wedge**
  (psych assessment is the gate). Routes through `dsontario.ca` (provincial agency, not ontario.ca — still a
  verify-candidate).

**Action guides + trusts + facilitation**
- **Action Guide to Figuring Out Funding & Support.** Structurally a **flat program-card directory** (not
  steps), segmented **Children vs Adults** — a borrow-worthy low-cognitive-load router that matches how a
  caregiver self-identifies *before* they know program names. **Stale: still lists "LHIN" as live; no federal
  layer at all (no DTC/CDB/RDSP); no dependency ordering.** The clearest single artifact of the gaps Antonio
  fills.
- **Action Guide to Using Passport Dollars.** A reflective essay on **post-allocation utilization** ("roles
  not activities," hire-a-chef/mentor examples, the "$5,000/yr ≈ 6 hrs/wk at $15/hr" math). Borrow the
  *concreteness*, not the coach-y register (counter to [[reliability-over-polish]]). Surfaces **Passport One**
  (Family Service Toronto) as the reimbursement processor.
- **Henson Trust.** Plain-language intro to the discretionary-trust ODSP-shield; the **>$10,000/yr
  distributions may reduce ODSP** rule is the load-bearing fact. **Asserts ODSP rules with zero authoritative
  citation** — a case study in why Antonio must cite the gov source the trusted non-gov explainer omits.
- **Independent Facilitation — Overview.** Borrow: the symmetric **"what the Person/Family does / what the
  Facilitator does"** two-list expectation-setter, and the **honest disqualifier** — *"if your family is in a
  crisis situation, this is not a time to get started with facilitation."* Telling a caregiver when a path is
  **not** right builds Trust (fits don't-over-apply + reliability-over-polish). Funds via Passport (up to
  ~$2,500). **IF is not currently in Layer 1 — see §B2 coverage gaps.**

### A2. Cross-cutting synthesis — by learning priority

**1 · JTBD.**
- **Segment-first routing (Children vs Adults)** before naming programs — candidate onboarding affordance,
  matches the "newly-diagnosed orientation" dominant live-query shape.
- **Two distinct downstream jobs beyond discovery:** (a) **"connect me to a free human helper"** (the Free
  DTC Support page) → maps to the help-maturity ladder (F15) + caseworker-brief (E1/E2); (b) **post-allocation
  utilization** ("I have Passport $, now what?"). Antonio should plan for both, not just acquisition.
- **DSO/RDSP confirm the dependency-ordering job** (DTC→RDSP; DSO determination→Passport) that their flat
  lists leave the reader to infer.

**2 · Positioning** *(queued to [`positioning.md`](positioning.md)).*
- **Own the literal "action guide" slot** — ordered, current, do-this-next — which this most-credible non-gov
  source leaves empty.
- **Be the live, dated source.** Their LHIN-still-listed + uncited-dollar staleness is the concrete proof
  point for the quarterly-freshness commitment as a trust wedge.
- **"Free help exists — you don't pay a cut of your refund."** A borrowable trust message.
- **Do NOT position on "disability benefits" or "for caregivers"** — the Compass already claims both. Position
  on **personalized multi-hop reasoning + local-tier depth + don't-over-apply + continuity**.

**3 · Answer-design** *(patterns to borrow; feeds [`answer_design.md`](answer_design.md)).*
- **"Impact on Other Benefits" as a standard answer module** — proactively answer "will this hurt what I
  already get?" before asked (the clawback fear is a top trust blocker). The single most borrow-worthy pattern.
- **"Effects not diagnosis" reframe** when a caregiver doubts DTC eligibility; surface the **appeal window**
  proactively on any denial.
- **Eligible-vs-excluded contrast** for any "will this be covered/reimbursed?" question.
- **Honest numbered timeline** ("this takes months, two meetings, two references") for waitlisted programs —
  the wait-time-clarity F7 item, with a voice to copy.
- **Honest disqualifier** — tell the caregiver when a path is *not* right / not now (the IF crisis caveat).
- **"Don't belong to you yet"** plain-language gloss for clawback mechanics.
- **Cite the gov source precisely where the trusted explainer doesn't** (Henson) — reinforces evidence-
  requirement surfacing.

**4 · UI affordances** *(roadmap F18 / F19).*
- **F19 estimator = the two-tier calculator model:** tier-1 fast lifetime estimate (1–2 inputs: net-income
  band + planned annual contribution → projected Grant+Bond), progressively disclosing a tier-2 **year-by-year
  mode with an early-withdrawal clawback calculator** (the Reegan killer feature — the 10-year-rule penalty is
  exactly the decision families get wrong). Lead with the **input model** ("outcomes depend on income,
  contributions, growth, time open") as an honest-expectations preamble. Grounded on **CRA-verified, dated**
  Layer 1, Antonio's estimator can be *more* trustworthy than the non-gov tools by being transparently sourced.
- **Province/region-first → step-by-step guide** is the Compass bar to beat; Antonio's one-click jobs
  (caseworker-brief, form-help) are the gap *past* their gov-site handoff.
- **Symmetric "what you do / what they do"** two-list for any service surfaced.
- **"Start here by life phase"** entry for low-context users (their four-mode menu validates it).

**5 · Layer 1 questions to verify** *(all → Phase 2, not facts):* CRA DTC test wording + retroactive window;
CDB current max + income thresholds + Ontario no-clawback (re-verify on cadence); RDSP income thresholds /
carry-forward / age cutoffs; ODSP $40k/$50k/$1,000/75%/$10k + the Disability Determination Package; SSAH
funding ceiling + acquisition_model=allocated + the Form 006-1915E canonical URL; DSO/Passport
acquisition_model=waitlisted + Passport amounts + Passport One as reimbursement admin; Henson >$10k/yr-vs-ODSP
rule; confirm **LHIN→Ontario Health atHome** naming is current in our data.

**6 · Problems / pain themes:** "I don't know if we even qualify" (diagnosis-vs-effect confusion); "where do I
start / who do I trust to help"; clawback fear ("will claiming cost me what I have?"); "I have the money, now
what?"; the demoralizing application process the Compass *names* but then leaves the user to face alone.

### A3. Benefits Wayfinder / Disability Benefits Compass — competitive study

**What they are.** Prosper Canada (national anti-poverty charity; TD-sponsored; Disability Component part-
funded by the federal Social Development Partnerships Program). **Two tools:** the general **Benefits
Wayfinder** (all-Canada, all-low-income, bilingual) and the **Disability Benefits Compass** (disability-
specific, serves individuals *and caregivers*, province-first, 5 core income benefits, step-by-step
application guides). Output: plain-language benefit cards — description + eligibility + **program max dollar
amount** + **link to the official gov site**. Anonymous, stateless, no account; no application filed in-tool.

**Interaction model.** NOT conversational, NOT free-text. Four discrete modes: **Starting Points** (pre-baked
lists by group/life-phase), a short **structured questionnaire** → personalized list, **Browse all** (keyword
lookup), and **Already-receiving → related benefits** (a primitive cross-program nudge). The Compass adds
province-first localization + per-benefit "challenges you may encounter" + tips + peer/advocate examples.

**Strengths to respect/learn from:** plain language + bilingual at scale; **max dollar amount shown inline**
(Antonio should at minimum match); **official gov link on every benefit** (the action-source discipline);
"already-receiving → related" validates multi-hop; the Compass **step-by-step guides with "challenges you'll
hit" + peer examples** are the navigation-not-enumeration job; the **frontline-worker co-pilot + 911-org
training** is the distribution lesson (they solved "awareness precedes navigation" via trained agencies, not
the tool alone — they essentially concede the tool *alone* doesn't drive awareness).

**Weaknesses (where Antonio wins):** static questionnaire, **not a dialogue** (no voice, no probing, no
emotional-disclosure surface); **filters a catalog, doesn't reason across programs** ("related" is a lookup
table, not inference); **no held profile / no continuity** (anonymous, stateless); shows **program maximums,
not a personalized likely-amount or eligibility verdict**; **national breadth = shallow depth** with **no
local/municipal layer** (our 5-unit local set is a clear edge); **purely additive** — no bidirectional
"don't-over-apply" guidance; **soft freshness** ("updated as info becomes available") vs our quarterly +
event-trigger commitment; **disability scope is narrow** (5 income benefits — does NOT model ADP devices,
SSAH, respite, recreation, transit, ASD/dev-services, ODSP add-ons, or the school/psychoed pathway); **hands
off at the gov-site door** — no form-help, no caseworker-brief, no one-click jobs.

**Net for Antonio:** don't re-fight enumeration; win on **reasoning + navigation + local depth + holding the
thread + don't-over-apply + a dated/sourced estimator**. Borrow their inline max-dollar, "challenges you may
encounter," and peer examples — but deliver them *conditioned on the user's situation*, not as boilerplate.

### A3.1 Disability Benefits Compass — hands-on teardown (D26, 2026-06-18)

*Deep WebFetch crawl of the live tool (the outside-in study above was structural; this went into the actual
content). Verbatim where reachable. Competitor — capture leads/lessons, not facts.*

**Structure.** Every benefit follows the same 6-section skeleton: **Introduction → Eligibility → Apply →
After you apply → FAQ → Resources.** Critically, the "Apply" section is a **yes/no progress-checklist
wizard** — each step is a *question about your progress* (Yes / No / "I'm not sure" branches), **not rich
instructional prose**. The explanatory content lives in the step-detail + After-you-apply pages.

**Verbatim step lists (the "granularity" — note it's a progress tracker, not a how-to):**
- **DTC (5):** have T2201 → filled Part A → asked practitioner for Part B → sent to CRA → done.
- **CPP-D (6):** have form → filled it → filled medical-report §1–2 → practitioner filled §3–9 → sent to
  Service Canada → done.
- **RDSP (12)** — *the valuable one; encodes cross-program sequencing:* resident? → SIN? → **DTC-approved?** →
  **tax returns filed?** → chosen institution → chosen holder → opened RDSP → aware of other benefits? →
  chosen investments → **will updated?** → protect/manage → done.
- **CDB (3+):** received 6-digit code letter → completed form → submitted to Service Canada → done.
- **ODSP (9)** — *exactly the owner's examples:* all family members present → collected all info → entered
  personal info → ODSP reviewed → met office to sign/verify → met financial eligibility → submitted
  **Disability Determination Package** → DDP reviewed → approved.

**"Challenges you may encounter" — advertised but DEFERRED to the denial/after stage**, not surfaced at the
decide-to-apply moment. The only universal up-front heads-up: *"You will need a doctor and/or medical
professional to fill in the medical forms…"* The real candor lives in After-you-apply → denial reasons,
verbatim e.g. DTC: *"incomplete information… Some doctors are not familiar with the eligibility criteria"*;
CPP-D: decisions take *"up to 8 months,"* denial if not "severe and prolonged" or *"insufficient
contributions (minimum 4 of 6 years required)."* **Antonio's win (sharpens D13): surface the snag BEFORE the
user invests effort, not after denial.**

**Peer/advocate examples — advertised but NOT reachable in static HTML** (likely JS, or aspirational). The
"advocate" content that exists is *referral lists* (PovNet, DABC, Plan Institute), not stories. They
**under-deliver** here → validates the D16 skip and is a potential Antonio differentiator if we ever do it well.

**Action URLs — strong on APPEAL/denial, weak on PRIMARY application** (mirrors our own gap, and is an edge
to beat). New leads for Phase 2: RDSP **Bond application EMP5608**
(`catalogue.servicecanada.gc.ca/content/EForms/en/Detail.html?Form=EMP5608`); ODSP **Internal Review form**
`forms.mgcs.gov.on.ca/en/dataset/006-2878`; Social Benefits Tribunal `tribunalsontario.ca/sbt/`; SST
`sst-tss.gc.ca`. **No T2201, no ODSP online-apply, no CDB portal surfaced** — even the incumbent doesn't
carry the action source.

**Their current dollar figures (freshness benchmark; verify-candidates, not imports):** DTC max ~$10,138
(2025); ODSP up to ~$1,408/mo single; CPP-D max ~$1,538.67 (2023); RDSP up to ~$90k grants/bonds.

**Fetchability verdict (for a competitor-monitoring cadence):** the Compass's *substantive* content
(benefits, eligibility, steps, denial guidance, action URLs) is **server-rendered → WebFetch-automatable**.
The general Wayfinder **questionnaire** and any **peer-story** content are **JS-only → need a Chrome pass**.
Quarterly WebFetch is sufficient to monitor content/amount/URL drift.

**Decision feedback:** **D1** — the bar is a *personalized yes/no progress checklist*, not generated prose
(cheaper than first framed); validate our **Layer 1 RDSP dependency graph** against their 12-step sequence.
**D13** — surface challenges up-front. **Phase 2 lead-list** — add EMP5608 + 006-2878 + the appeal/tribunal
URLs.

### A4. BORROW THIS / IMPROVE ON THIS *(quick reference)*

**BORROW:** the "Impact on Other Benefits" clawback module · "effects not diagnosis" + proactive appeal
window · eligible-vs-excluded expense contrast · honest numbered timeline with "this takes months" · the
honest disqualifier ("not now if you're in crisis") · "don't belong to you yet" clawback gloss · segment-first
(Children/Adults) routing · the two-tier RDSP calculator + clawback-penalty feature (F19) · symmetric
"what you do / what they do" · inline max-dollar amount + official-link-per-benefit (from the Compass) ·
"free help exists, you don't pay a cut."

**IMPROVE ON:** own the literal action-guide slot (ordered, current, do-this-next) · be the live + **dated +
cited** source (no LHIN-still-listed, no uncited dollars) · carry + surface the **action source** (the T2201
form, not just the how-to) · reason across programs + hold the thread (vs their stateless catalog filter) ·
go **local/municipal-deep** (they stop at federal+provincial) · add the **bidirectional don't-over-apply**
guidance they lack · be the **triage layer** the Free-DTC-Support page punts · cite the gov source where the
trusted explainer (Henson) doesn't.

---

## §B — LEAD-LIST *(structured; feeds Phase 2 — candidates to VERIFY, not facts)*

### B1. Candidate action/form URLs per program

★ = the action source we currently lack (highest-priority Phase 2 captures). All are **candidates to verify
against the live gov source** before encoding; several sit on **legacy hosts** (a tell that *our own* URLs on
those hosts may also need re-pointing).

| program_id | Candidate action URL | Type | Notes |
|---|---|---|---|
| `prog_dtc` ★ | `https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t2201.html` | **ACTION** (T2201 form) | The flagship find — the form itself, not the how-to. |
| `prog_dtc` | `https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit/how-apply-dtc.html` | ACTION/EXPLAINER hybrid | Hosts the **digital DTC application** + practitioner guidance. |
| `prog_cdb` ★ | `https://www.canada.ca/en/services/benefits/disability/canada-disability-benefit/apply.html` | **ACTION** (apply portal) | |
| `prog_cdb` | `https://estimateurpcph-cdbestimator.service.canada.ca/en` | ACTION (official estimator) | Surfaces a personalized amount — one-click when eligibility signals line up. |
| `prog_rdsp` ★ | *(none found — ESDC Issuers form named in prose, never linked)* | — | **HUNT in Phase 2:** the ESDC "RDSP Issuers" form + the canonical CRA RDSP page. Non-gov calcs: `rdsp.com/calculator` (PLAN Institute), `calc.reeganfinancial.com`. |
| `prog_odsp` ★ | `http://www.officelocator.mcss.gov.on.ca/` | ACTION-adjacent (office locator) | **Legacy host** — find the current ontario.ca locator **and** the ODSP apply-online flow (not linked anywhere on the site). |
| `prog_ssah` ★ | SSAH application **Form 006-1915E** at `forms.ssb.gov.on.ca` (referenced, exact URL to confirm) | **ACTION** (application form) | Plus `https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services` for submission routing. |
| `prog_dso` ★ | `https://www.dsontario.ca/find-your-dso` | ACTION (DSO finder / apply entry) | Provincial-agency host, not ontario.ca — verify; also capture the ontario.ca DSO landing for the explainer. |
| `prog_passport_baseline` / `prog_passport_full` | `https://passportfunding.ca/learn-about-eclaim` (eClaim portal); Passport One via `familyservicetoronto.org` (reimbursement processor); `mcss.gov.on.ca/.../passport_agencies.aspx` (legacy agency finder) | ACTION / ACTION-adjacent | Verify which is the official claims system; MCSS→MCCSS rename = legacy redirect. |
| *cross-program support* | `https://offices.service.canada.ca/en/Search` (Service Canada offices); `https://www.canada.ca/en/revenue-agency/corporate/contact-information/check-cra-processing-times.html` (CRA processing-times) | ACTION / status-tool | Useful as in-person-application + status-check actions. |

**Pattern for Phase 2:** federal/provincial rows mostly point to *explainers*; the **action source is the
gap** (confirms the AD v1.1 audit). Local-tier rows already carry real forms (Hamilton PDFs). Legacy hosts
seen: `children.gov.on.ca`, `mcss.gov.on.ca`, `officelocator.mcss.gov.on.ca`, `health.gov.on.ca` (LHIN),
`hub.partnersforplanning.ca` — **re-verify any of OUR URLs on these hosts.**

### B2. Coverage gaps vs our 95-program Layer 1

*Program coverage is otherwise **complete** — the Compass competitor confirms all 5 core income benefits
(DTC, CPP-D, RDSP, CDB, ODSP) are present; `local_resources.csv` (79 rows) already models Ontario Health
atHome, children's treatment centres (ErinoakKids, Holland Bloorview, Ron Joyce), Passport agencies,
Community Living orgs, legal clinics. Gaps are thin and mostly provider-layer.*

**Owner-confirmed into Phase 2 scope (2026-06-18):**
1. **Independent Facilitation** — **not modeled** (no program row, no provider). Disability-specific service,
   Passport-fundable up to ~$2,500. **Owner decision: carve it out and source deliberately via OIFN**
   (`oifn.ca`, Ontario Independent Facilitation Network). Phase 2 decides program-row vs routing knowledge.
2. **Free-help navigator orgs serving Ontario** — candidate `local_resources` for the "get free human help to
   apply" job: **Plan Institute** (`planinstitute.ca` / `canadadisabilitybenefit.ca`), **Inclusion Canada**
   (`inclusioncanada.ca`), **benefitspathway.ca** (Mood Disorders Society of Canada), **Prosper Canada** (runs
   the Compass). **Verify Ontario catchment first** (the Free-DTC-Support page mixed in out-of-province orgs).

**Not gaps (noted for completeness):** EKO / Empowered Kids Ontario is a *directory* of children's treatment
centres we already model individually; the broad professional directory stays OUT (see M1.5).

### B3. Provider-directory leads for `local_resources`

- **Independent facilitators** → source from **OIFN** (`oifn.ca`) per the owner's carve-out, region by region.
- **P4P itself** → name as a **referral destination** (routing knowledge), not ingested — see M1.5.
- **Family-networks contact** → Lori Beesley, `lbeesley@p4p.ca` (if family-network coverage is pursued later).
- A **Chrome-MCP render pass** over the four JS-only `get-connected` maps is the only way to extract specific
  in-region (Hamilton/Toronto/Peel/Halton/York) facilitator entries, if wanted.

### M1.5 — Directory in/out decision *(RESOLVED 2026-06-18, owner-directed)*

**Decision: "Independent Facilitation only."** The broad **Professional Services Directory stays OUT** of
`local_resources` — it's disability-relevant but **non-gov, self-submitted (SurveyMonkey), self-attested
quality with an explicit liability disclaimer** ("does not constitute … endorsement … does not warrant the
… trustworthiness, knowledge, skill or ability"), JS-only with no stable feed, and ingesting it would import
freshness burden + quality/liability risk against [[reliability-over-polish]]. Antonio instead **names P4P as
a referral destination** (routing knowledge). The one **carve-out**: the **independent-facilitation** slice
(the most program-like part, Passport-fundable) is sourced deliberately via **OIFN** — see §B2(1). Consistent
with [[disability-relevance-inclusion-rule]] (relevant, but better as routing) and the landscape =
federal + Ontario *programs* framing.
