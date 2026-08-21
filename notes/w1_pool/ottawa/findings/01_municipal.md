# Ottawa — modality 01_municipal (City of Ottawa's own site)

Status: IN PROGRESS — re-saving as the sweep proceeds. Primary agent model: Sonnet 5
(claude-sonnet-5). Two sub-agents spawned, both Sonnet 5, declared in `01_municipal_hunt.md`.

Ottawa is a single-tier City that delivers BOTH the "regional" and "local" service bundles
itself, so this modality (the City's own site) is unusually load-bearing — there is no separate
CMSM site to catch what this sweep misses. Phase A (`00_phase_a.md`) already did deep
geography-level work on six trap-2 services (OC Transpo, Para Transpo, 3 fare products, Ottawa
Hand in Hand, property-tax deferral, Snow Go); this file turns those into formal candidate
blocks per the finder-brief format AND adds new finds from the City's own AODA-hub sweep that
Phase A did not do. New finds are marked **NEW**.

---

### OC Transpo a-card (Accessibility Card)
- **What it is:** A photo ID card issued by OC Transpo that (a) gives CNIB cardholders free
  travel and (b) lets a customer bring a support person for free on buses, the O-Train, and
  through fare gates — the support person rides free, not the cardholder's own fare. Two
  separate eligibility routes converge on the same card.
- **Who runs it:** OC Transpo (City of Ottawa department).
- **Which municipality/municipalities:** City of Ottawa (city-wide; card is issued in person
  only at the Rideau Centre location).
- **Catchment:** City of Ottawa transit network (bus, O-Train). Explicitly **not valid on Para
  Transpo** ("Not valid on Para Transpo" — transit-accessibility page).
- **Disability hook:** Route 1 (blind/low vision): "Free travel for CNIB cardholders and support
  persons... Apply with a valid CNIB card." Route 2 (any disability needing a support person):
  "Bring photo ID and your documentation indicating that you require a support person from an
  authorized health care professional to the Rideau Centre OC Customer Service Centre." A long
  list of authorized professionals is published (physician, psychiatrist, OT/RT,
  audiologist/SLP, certified O&M instructor, certified teacher, etc.).
- **Ages:** Not age-restricted; explicitly excludes children aged 10 and under (they already
  ride free) from the related Travel Training t-Card program, not from the a-card itself.
- **Cost / value:** Free card; free travel for the CNIB-route holder; support person always
  rides free with either route.
- **How to apply:** CNIB route — apply with a valid CNIB card (link to CNIB's own application,
  "Apply for the a-card"). Support-person route — in person only, at the Rideau Centre OC
  Customer Service Centre, with photo ID + professional documentation; a photo is taken on the
  spot.
- **URLs:**
  - `https://www.octranspo.com/en/our-services/accessibility/` — LOADED-OK (browser; get_page_text
    returned the a-card block directly, 2026-08-21).
  - `https://www.octranspo.com/en/our-services/accessibility/support-persons/` — LOADED-OK
    (browser, 2026-08-21). Full eligibility + professional list read directly.
- **Contact:** accessibility@octranspo.com; general line 613-560-1000 / 613-560-5000.
- **Currency evidence:** Live page read 2026-08-21, active application flow described
  (photo taken same-visit), cross-referenced from three different current pages (transit
  accessibility hub, support-persons page, and the "Persons who are blind or partially
  sighted" reduced-fares tile).
- **Confidence:** high — first-party, cross-corroborated, eligibility prose quoted directly.
- **Modality + provenance:** 01_municipal. Found via the AODA "Accessibility at the City" hub →
  Transportation → Transit accessibility (redirects to octranspo.com), then `find` inside the
  page for "support persons" / "CNIB".
- **Already carried?** `grep -i "a-card" data/local_resources.csv data/programs.csv` hit only a
  Barrie library "get-a-card" URL fragment — false positive. Not carried.

---

### OC Transpo Travel Training Program
- **What it is:** A program that teaches people with disabilities and seniors to use OC Transpo
  independently — trip planning, boarding/alighting, safety — delivered by ~100 partner
  agencies (school boards, hospitals, day programs), not by OC Transpo directly. If a family's
  agency doesn't offer it, OC Transpo will provide the same training-kit materials (a Travel
  Training pass "t-Card" + English/French manuals) directly to a friend/family/informal helper.
- **Who runs it:** OC Transpo funds and materials-supplies it; delivery is through ~100
  third-party partner agencies city-wide.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** City-wide, wherever a partner agency operates, or via the self-service Tool Kit
  route for anyone else in the city.
- **Disability hook:** "The Travel Training Program helps people with disabilities and seniors
  learn how to use OC Transpo services safely and independently." No time limit; paced to the
  individual; "success" is defined as comfort travelling with a support person, not necessarily
  full independence.
- **Ages:** Not stated as age-gated (school boards among partner agencies implies youth are
  served; no upper/lower bound published).
- **Cost / value:** Free (t-Cards belong to the City/OC Transpo and can be recalled).
- **How to apply:** Not directly bookable — contact your own agency (school, hospital, day
  program) if they're a partner, or email OC Transpo's Accessibility specialist
  (accessibility@octranspo.com) for the self-service Tool Kit if no partner agency covers you.
- **URLs:**
  - `https://www.octranspo.com/en/our-services/accessibility/travel-training/` — LOADED-OK
    (browser, full page text read 2026-08-21).
- **Contact:** accessibility@octranspo.com.
- **Currency evidence:** Page carries an embedded current-production video ("Daniel's story",
  produced by BBC StoryWorks Commercial Productions) and describes an active partner-agency
  network; read live 2026-08-21.
- **Confidence:** high on existence/mechanism; medium on exactly how a caregiver with NO partner
  agency in their life gets in touch (the page names an email, not a phone line, for that path).
- **Modality + provenance:** 01_municipal. Found via Transit accessibility page's "At a glance"
  section, `find` for "travel training".
- **Already carried?** `grep -i "travel training"` hit only TTC Wheel-Trans (Toronto) and
  Hamilton rows — not this program. Not carried.

---

### City of Ottawa Inclusive Recreation (unit + program bundle)
- **What it is:** The City's dedicated unit for integrating people with disabilities into
  Recreation, Cultural and Facility Services programming. Distinct from — and the umbrella over
  — Ottawa Hand in Hand (which is purely financial). Components: **Shared Care** (1:1 camp
  integration support, up to 2 weeks/summer, first-come-first-served), **Inclusive Mentor
  support** (staff training/adaptation for programs that don't need full 1:1), a roster of
  **specialized programs** (Variety Adult Day Program, Acquired Brain Injury program, Summer
  Plus camp, Rock Rattle and Roll, Spirit, inclusive swim streams by age/colour), private swim
  lessons, and district-based **Inclusive Recreation coordinators**.
- **Who runs it:** City of Ottawa, Recreation, Cultural and Facility Services (RCFS).
- **Which municipality/municipalities:** City of Ottawa — coordinators are organized by
  **district** (East / Central / South / West), each with its own extension.
- **Catchment:** City-wide, district-coordinated.
- **Disability hook:** Explicit throughout — "The City of Ottawa welcomes people with
  disabilities to courses and camps..."; the specialized-programs chart is organized by
  disability-need type (Developmental / Cognitive / Therapeutic / Medically fragile or
  technology dependent) for adult, youth and child bands separately, with different
  registration routes for each (some are Register Ottawa self-serve, some require a referral —
  e.g. child "Spirit" requires "Referral by the Children's Hospital of Eastern Ontario").
- **Ages:** Explicit bands published — Child 5–12, Youth ~13–17, Adult 18+.
- **Cost / value:** Program fees per Register Ottawa; financial assistance available through
  Ottawa Hand in Hand and the (universal, non-disability-specific) Play Free initiative; Shared
  Care support itself does not appear to carry a separate fee beyond the underlying camp fee.
- **How to apply:** Two routes — (1) Register Ottawa (self-serve, for camps/courses/PA days and
  the "Inclusive Recreation" activity category) then a follow-up intake meeting with a
  coordinator; (2) direct contact with Inclusive Recreation for programs not listed on Register
  Ottawa (Acquired Brain Injury, Variety Day programs, other therapeutic programs).
- **URLs:**
  - `https://ottawa.ca/en/recreation-and-parks/register-courses-and-camps/inclusive-recreation` →
    redirects to `.../specialized-programs-and-services` — LOADED-OK (browser, full chart read
    2026-08-21).
  - `.../registration-information-inclusive-recreation` — LOADED-OK.
  - `.../staff-roles-and-contact-information` — LOADED-OK. District phone extensions: East
    613-580-2424 x29300, Central x29292, South x28482, West x41226, Health Programs x29320,
    French Programs x77456, Hintonburg Social Rec x37411.
  - `.../financial-options-inclusive-recreation` — LOADED-OK. Surfaces the **Play Free**
    initiative (universal, free drop-in for 17-and-under — not disability-hooked, noted for
    completeness only, not a candidate on its own) alongside Hand in Hand.
- **Contact:** Inclusive Recreation general mailbox (linked, not printed as plain text);
  district lines above; feedback specifically to RCFSAccessibilityServices@ottawa.ca.
- **Currency evidence:** Live registration chart tied to Register Ottawa's current activity
  system; read 2026-08-21.
- **Confidence:** high.
- **Modality + provenance:** 01_municipal. Found via WebSearch (`site:ottawa.ca "people with
  disabilities" services`) which surfaced "Specialized programs and services - Inclusive
  recreation", then walked the hub's own child-page list.
- **Already carried?** `grep -i "Inclusive Recreation"` hit only Hamilton's "Adapted and
  Inclusive Recreation Programming" and Toronto's "Adapted and Inclusive Recreation Services
  (AIS)" — different cities, not duplicates. Not carried for Ottawa.

---

### Ottawa Hand in Hand (recreation fee assistance)
- **What it is:** The City's financial-assistance program for recreation and culture program
  fees. Formally documented at depth by Phase A; repeated here as a candidate block per the
  finder-brief format since Phase A wrote geography notes, not a findings file.
- **Who runs it:** City of Ottawa, Recreation, Cultural and Facility Services.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** City-wide; approval happens **only in person at a recreation or cultural
  facility**, not online.
- **Disability hook:** Serves ODSP/ACSD recipients among others (income-tested via LICO); one of
  the two financial-options doors named on the Inclusive Recreation "Financial options" page,
  i.e. the City itself treats it as the disability-relevant recreation subsidy alongside the
  universal Play Free initiative.
- **Ages:** Not age-gated; a parent can transfer entitlement to a child (per Phase A).
- **Cost / value:** $185/person/year; applicant encouraged to pay ≥25% of program cost.
- **How to apply:** In person at a recreation/cultural facility only; an OW caseworker can
  complete the application for a recipient.
- **URLs:**
  - `https://ottawa.ca/en/recreation-and-parks/register-courses-and-camps/registration-terms-and-cancellations/financial-support-ottawa-hand-hand` —
    LOADED-OK per Phase A (200, 2,990 b, read 2026-08-21).
- **Contact:** Via recreation/cultural facility front desk; general 3-1-1.
- **Currency evidence:** Live dollar figure and LICO means test on a current page, 2026-08-21.
- **Confidence:** high.
- **Modality + provenance:** 01_municipal / carried forward from Phase A geography sweep,
  reformatted here.
- **Already carried?** `grep -i "Hand in Hand"` — no hits. Not carried.

---

### Essential Health and Social Supports (EHSS) — **NEW**
- **What it is:** A City-run discretionary financial-assistance program for residents who
  cannot afford items/services needed to maintain housing or health-related items not covered
  elsewhere: urgent dental care and dentures, eye exams/glasses, fuel/hydro arrears and
  reconnection fees, rent arrears/deposits, the **Assistive Devices Program (ADP) 25% consumer
  contribution** (a direct disability-hook bridge to the provincial ADP program already
  carried), bathroom aids, surgical and diabetic supplies, cremations/burials, extreme-heat
  supports, hearing aids and mobility devices.
- **Who runs it:** City of Ottawa, Employment and Social Services (family and social services
  branch).
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** City-wide; delivered via 3-1-1 intake.
- **Disability hook:** Explicitly funds the ADP 25% co-pay, bathroom aids, diabetic/surgical
  supplies, hearing aids and mobility devices — items whose need is disability-driven even
  though the gate itself is income-based. Per the brief's inclusion rule (income-based programs
  WITH a disability hook are in scope), this qualifies on the ADP-bridge line alone. OW/ODSP
  recipients apply through their existing caseworker; others are income/asset tested (LICO +
  asset ceiling).
- **Ages:** Not age-gated in what was read; a couple must both attend intake if
  married/partnered.
- **Cost / value:** Variable — pays for the listed items/arrears up to program limits (exact
  caps not surfaced in what was read; flagged for Phase B).
- **How to apply:** OW/ODSP recipients — through their caseworker (caseworker must approve
  first). Others — call 3-1-1, press 4 (Social Services), then 3, or use the City's own
  eligibility estimator tool linked from the page.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/essential-health-and-social-supports-ehss` —
    LOADED-OK (browser, 2026-08-21). Multi-step wizard (Before you begin / Eligibility / What
    you need / Apply / What's next / Contact) — only the first pane's text rendered on load
    without further clicks; the item list and application-approval rule were captured from the
    intro text, which is stable across panes.
  - `https://ottawa.ca/en/family-and-social-services/older-adults/services-and-supports/financial-supports-older-adults` —
    LOADED-OK, corroborating summary paragraph.
- **Contact:** 3-1-1 (select 4, then 3).
- **Currency evidence:** Live application wizard with an active-looking notice ("The City of
  Ottawa will not pay for an item or service that has already been purchased"), read 2026-08-21.
- **Confidence:** medium-high — program and disability-relevant item list are solid (multiple
  corroborating first-party pages + a third-party settlement.org listing pointing at the same
  URL); exact dollar caps/asset thresholds not directly read (WebSearch summary cites LICO +
  asset ceiling but I did not load the specific numbers table — Phase B should pull the
  "Eligibility" and "Cost" panes directly).
- **Modality + provenance:** 01_municipal. Found via WebSearch snippet off the "Financial
  supports for older adults" page, then loaded first-party.
- **Already carried?** `grep -i "Essential Health and Social Supports"` — no hits. Not carried.

---

### Water utility deferral program — **NEW**
- **What it is:** A companion program to the property-tax deferral (which Phase A already
  documented in full): defers water/wastewater bill payment at a reduced interest rate for
  qualifying low-income seniors and low-income people with disabilities.
- **Who runs it:** City of Ottawa, Revenue Services.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** City-wide.
- **Disability hook, quoted:** "The City of Ottawa offers a deferral program for water utility
  bills for low-income seniors and low-income people with disabilities. Under this program, the
  City defers full payment of water bills at a reduced interest rate, for those who meet the
  eligibility criteria." A WebSearch-sourced summary (not independently confirmed by me on the
  live eligibility pane, which is JS-gated) states the disability route requires "receiving
  ongoing disability benefits (such as ODSP) or eligible to claim a disability amount on your
  CRA return" — i.e. likely mirrors the property-tax deferral gate Phase A already fully sourced
  ($59,397.64 household gross ceiling, 2026, CPI-indexed; 5%/yr interest).
- **Ages:** Two routes — 55+ on a pension (mirroring the property-tax program), OR any age with
  qualifying disability benefits.
- **Cost / value:** Deferred payment at 5%/yr interest (inferred to match the property-tax
  sibling program; not independently re-confirmed on this program's own "Cost" pane).
- **How to apply:** Online registration form at ottawa.ca; register anytime before Dec 31;
  renewals by Sept 30 (mirroring the property-tax deferral pattern per the sibling-program
  framing on the page itself: "The City also offers a property tax deferral program...").
- **URLs:**
  - `https://ottawa.ca/en/living-ottawa/water-utility-bills/water-utility-deferral-program` —
    LOADED-OK, intro paragraph (browser AND r.jina.ai both returned identical text,
    2026-08-21). The Eligibility/What you need/Cost/Apply tabs are JS-driven panes on the same
    URL; I could not get a click-through to render new text in two attempts (ref went stale
    across a re-navigation) — **flagged, not fabricated**: the numbers above other than the
    quoted intro sentence come from a WebSearch summary, not a page I loaded directly.
  - `https://ottawa.ca/en/living-ottawa/taxes/property-tax-mitigation-programs` — LOADED-OK
    (r.jina.ai), confirms this program is administratively paired with the property-tax
    deferral under the same "Tax adjustments, rebates and deferrals" section.
- **Contact:** Revenue Services 613-580-2444 (same line Phase A recorded for the property-tax
  deferral).
- **Currency evidence:** Live page, current section structure, cross-referenced from the
  "Financial supports for older adults" page, both read 2026-08-21.
- **Confidence:** medium — existence and disability hook are high-confidence (quoted first-party
  text); the specific dollar thresholds and interest rate are inferred from the sibling
  property-tax program and a WebSearch summary, not independently re-verified on this
  program's own eligibility pane. Phase B should click through the JS wizard directly.
- **Modality + provenance:** 01_municipal. Found via the "Financial supports for older adults"
  page (itself found by WebSearch off the disability-services query).
- **Already carried?** No existing row for Ottawa water utility relief.

---

### Home Support Services — **NEW**
- **What it is:** Light housekeeping help (floors, bathrooms, laundry, kitchen, light dusting)
  for eligible low-income residents with a medical need and little/no community support.
- **Who runs it:** City of Ottawa, Employment and Social Services / Family and Social Services.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** City-wide; eligibility confirmed only after an in-home visit.
- **Disability hook:** Targets "eligible residents, including social assistance Ontario Works
  (OW) and Ontario Disability Support Program (ODSP) recipients who have a medical need and no
  supports in the community" (per WebSearch summary of the City's own page); the City's own
  "Services and supports" landing page frames it as a program for "eligible low-income
  residents who have a medical need," listed alongside older-adult supports but not age-gated
  to seniors in the text I read.
- **Ages:** Not stated as age-gated in the page text I loaded directly (it sits under the
  "Older adults" section of the site, which is itself worth flagging — see caveat below).
- **Cost / value:** Not stated (service is described, not priced, on the page read).
- **How to apply:** Call 3-1-1, select language, press 4 (Social Services), then 3.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/older-adults/services-and-supports/home-support-services` —
    LOADED-OK (browser, 2026-08-21) — short stub page, links out to a fuller apply page.
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/home-support-services` —
    NOT independently loaded by me (found via WebSearch title only); Phase B should confirm
    this is the full eligibility/apply page and pull exact criteria.
- **Contact:** 3-1-1.
- **Currency evidence:** Live stub page, 2026-08-21; cross-referenced from a WebSearch snippet
  quoting the same OW/ODSP eligibility language.
- **Confidence:** medium — program is real and disability-relevant (WebSearch summary
  explicitly names ODSP recipients as a target group), but I did not load the full
  apply/eligibility page myself, only the short "services and supports" stub and a search
  summary of the fuller page. **Caveat per the brief's title-vs-eligibility trap:** this page
  sits under `/older-adults/` in the URL path, but the eligibility text names OW/ODSP recipients
  generally, not a seniors-only test — treat the URL placement as non-authoritative and have
  Phase B confirm there is no age floor.
- **Modality + provenance:** 01_municipal. Found via WebSearch off the disability-services
  query, corroborated by a second WebSearch specifically for eligibility language.
- **Already carried?** No existing row.

---

### Smaller green bin for seniors/people with disabilities — minor accommodation, noted not fully verified
- **What it is:** A smaller green (organics) bin available on request, sized for a household
  that doesn't fill a standard bin — reduces the weight/bulk a resident has to move to the curb.
- **Who runs it:** City of Ottawa, Solid Waste Services.
- **Disability hook (per WebSearch summary, not independently loaded on a first-party page by
  me):** "Seniors (65+) and people with a disability can request a smaller green bin by calling
  3-1-1."
- **How to apply:** Call 3-1-1.
- **URLs:** NOT independently loaded — `ottawa.ca/en/garbage-and-recycling/green-bin/get-green-bin`
  is the likely first-party page (surfaced by WebSearch, title matches) but I did not open it
  myself; time-boxed out given this is a minor accommodation, not a benefit.
- **Confidence:** low-medium — real (multiple independent WebSearch corroborations of the same
  wording) but NOT first-party verified by me directly; flagged for Phase B rather than
  dropped, per the brief's instruction to surface even minor genuine finds.
- **Modality + provenance:** 01_municipal, WebSearch only.
- **Already carried?** No hit.

### Canada Video Relay Service (VRS) access to the City's general line
- **What it is:** Not a program but a communication-access channel: the City publishes that
  Deaf, hard-of-hearing or speech-impaired residents can reach the City's general phone line
  (613-580-2400) through Canada VRS, connecting via a sign-language (ASL/LSQ) interpreter.
- **Who runs it:** City of Ottawa (client-facing) + Canada VRS (federally licensed relay
  service, third-party infrastructure).
- **Which municipality/municipalities:** City of Ottawa (as the receiving line); Canada VRS
  itself is national.
- **Catchment:** Anyone contacting the City of Ottawa.
- **Disability hook, quoted:** "Canada VRS is a service that allows Canadians who are Deaf, hard
  of hearing or speech-impaired to make phone calls... This allows callers to express themselves
  in their first language, American Sign Language (ASL) or Langue des signes québécoise (LSQ)."
- **Ages:** N/A.
- **Cost / value:** Free.
- **How to apply:** No application — call 613-580-2400 via the Canada VRS app/service.
- **URLs:**
  - `https://ottawa.ca/en/3-1-1/services-phone-e-mail-and-person/canada-video-relay-service-vrs` —
    LOADED-OK (this is where the AODA hub's "Emergency plans for persons with disabilities" link
    actually redirects to, 2026-08-21 — a mismatch between the hub's link label and its
    destination worth noting for anyone else navigating this hub).
- **Contact:** 613-580-2400 (general line via VRS).
- **Currency evidence:** Live page, 2026-08-21.
- **Confidence:** high on existence; **low priority as a standalone "row"** — this is an access
  channel, not a benefit/service in the programs.csv sense. Flagged for the verifier to decide;
  noted here rather than silently dropped since it is genuinely disability-specific and the
  brief says surface, don't pre-filter.
- **Modality + provenance:** 01_municipal. Found by clicking the AODA hub's "Emergency plans for
  persons with disabilities" link, which does NOT go to an emergency-plans page — it redirects
  to this VRS page. **The hub's actual emergency-preparedness content was not located** — see
  hunt file for what was checked.
- **Already carried?** No hit.

---

## Carried forward from Phase A (formal candidate blocks — Phase A did the sourcing; this
## section exists so every trap-2 finding has a proper block per the finder-brief format)

### OC Transpo Community Pass
- **What it is:** Discounted transit fare for ODSP recipients — bus, O-Train AND Para Transpo.
- **Who runs it:** OC Transpo.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** Valid on bus/O-Train/Para Transpo city-wide, excluding the rural zone (flat
  $11.00 fare there).
- **Disability hook, quoted:** "available to Ontario Disability Support Program (ODSP)
  recipients."
- **Ages:** Valid "for as long as you qualify for ODSP or until you turn 65."
- **Cost / value:** $43.25/month, $1.75/ride (fares effective Jan 1, 2026, re-confirmed by me
  2026-08-21 on the live page).
- **How to apply:** Phone only — 613-560-5000, with ODSP number + Presto/Para Transpo ID ready.
  **No Customer Service Centre visit required for this pass** — confirmed on the live page,
  2026-08-21 (see correction note below).
- **URLs:** `https://www.octranspo.com/en/fares/reduced-fares/community-pass/` — LOADED-OK,
  re-read by me 2026-08-21 (full text captured, matches Phase A's read).
- **Contact:** 613-560-5000, relay 711, Canada VRS.
- **Currency evidence:** "Transit fares effective January 1, 2026" printed on the live page.
- **Confidence:** high.
- **Modality + provenance:** carried forward from Phase A; re-verified by me 2026-08-21.
- **Already carried?** No hit.

### OC Transpo EquiPass
- **What it is:** Low-income (not disability-specific) discounted transit fare — included here
  only because the wrong-door warning is disability-relevant: "You should not apply for an
  EquiPass if: You receive Ontario Disability Support Program (ODSP) benefits. The Community
  pass is a better value for you."
- **Who runs it:** OC Transpo.
- **Catchment:** City of Ottawa.
- **Disability hook:** Negative/routing hook only — steers ODSP recipients away to Community
  Pass. Out of scope as its own row per the brief ("generic low-income programs with no
  disability hook = routing knowledge, not a row") but the wrong-door warning is exactly the
  kind of fact this project should carry on the Community Pass / ODSP side.
- **2026 income thresholds (re-confirmed live 2026-08-21):** 1 person $25,909; 2 $31,533; 3
  $39,265; 4 $48,986; 5 $55,781; 6 $61,862; 7+ $67,944.
- **URLs:** `https://www.octranspo.com/en/fares/reduced-fares/equipass/` — LOADED-OK, 2026-08-21.
- **Confidence:** high (existence); not a disability-hook candidate on its own — flagged as
  context for the Community Pass row, not a row itself.
- **Already carried?** No hit.

### OC Transpo Access Pass
- **What it is:** Full-fare conventional pass for Para Transpo customers who also ride
  conventional transit; saves 1/3 on Para Transpo single rides but requires a $2.75 top-up per
  Para Transpo ride.
- **Who runs it:** OC Transpo.
- **Catchment:** City of Ottawa.
- **Disability hook, quoted:** for registered Para Transpo customers (Para Transpo itself is
  disability-gated — "unable to take conventional transit... due to a disability").
- **Ages:** N/A.
- **Cost / value:** $43.25/month; per-ride $4.10 (Presto); rural Para Transpo zone flat $11.00
  (children ≤10 free); $2.75 Para Transpo top-up per ride.
- **How to apply:** Phone (613-560-5000, fastest), mail/fax, or in person. **The in-person tab
  itself says: "Apply by telephone to avoid line ups at the Customer Service Centre. Apply
  in-person if you need to..."** — this line only makes sense if the Customer Service Centre is
  OPEN (you cannot have "line ups" at a closed location). See correction note below.
- **URLs:** `https://www.octranspo.com/en/fares/reduced-fares/access-pass/` — LOADED-OK,
  2026-08-21, including the "Apply in-person" pane text.
- **Contact:** 613-560-5000.
- **Confidence:** high.
- **Already carried?** No hit.

### Para Transpo — **correction/addition: application is contracted to Lifemark Health Group**
- **What it is:** Ottawa's specialized/paratransit service, run by OC Transpo (per Phase A) —
  but **the functional-eligibility APPLICATION itself is administered by a third-party
  contractor, Lifemark Health Group**, not by OC Transpo directly. This is new information
  Phase A's geography pass did not surface (it correctly identified Para Transpo as an OC
  Transpo division for service delivery, but not the intake contractor).
- **Who runs it:** OC Transpo (service delivery, booking, fares) + **Lifemark Health Group**
  (eligibility application intake — a private rehab/health-assessment company).
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** City-wide, including the rural zone (flat $11.00 fare).
- **Disability hook:** "Para Transpo is a transit service open to eligible customers who are
  unable to take conventional transit (buses and O-Train) some or all of the time due to a
  disability."
- **How to apply:** Application form filed with Lifemark Health Group — Tel 613-218-8417, Fax
  613-218-8417, email Paratranspo.lifemark@lifemark.ca, mail to Lifemark Health Group, 2121
  Carling Ave Unit 12, Ottawa, ON K2A 1S3. (Bookings/cancellations, separately, go through OC
  Transpo at 613-560-5000 opt.1 or My Para Transpo.)
- **URLs:** `https://www.octranspo.com/en/contact-us/#para-transpo-cs` — LOADED-OK (browser
  accessibility-tree read, 2026-08-21) — the Lifemark contact block sits under "Para Transpo" →
  "Application" on this page.
- **Contact:** Lifemark 613-218-8417; OC Transpo Para Transpo line 613-560-5000 opt.1
  (7am–5pm daily).
- **Currency evidence:** Live contact page, 2026-08-21.
- **Confidence:** high — first-party, OC Transpo's own contact page names Lifemark explicitly.
- **Modality + provenance:** 01_municipal. Found while chasing the Customer Service Centre
  closure-banner open question via the contact-us page's full accessibility-tree read.
- **Already carried?** No existing "Lifemark" row (`grep -i "Lifemark"` — no hits).

### OC Transpo Priority Seating card (for invisible disabilities) — **NEW**
- **What it is:** A free ID card a customer with an invisible disability can show to make it
  easier to ask for a Cooperative Seating spot (the labelled priority-seating area near a bus's
  front doors / O-Train entrances) without having to explain their condition.
- **Who runs it:** OC Transpo.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** OC Transpo network city-wide; card issued only at one physical location.
- **Disability hook, quoted:** "If you have an invisible disability, you can get a free Priority
  Seating card. Showing your card can make it easier to ask for Cooperative Seating without
  explaining further."
- **Ages:** Not age-gated.
- **Cost / value:** Free.
- **How to apply:** In person only — "Visit our Customer Service Centre at the Rideau Centre
  during regular business hours. Bring valid government-issued photo ID." Photo taken on the
  spot.
- **URLs:** `https://www.octranspo.com/en/our-services/accessibility/cooperative-seating/` —
  LOADED-OK (browser, full page read 2026-08-21).
- **Contact:** OC Transpo Customer Service, Rideau Centre CSC.
- **Currency evidence:** Live page, 2026-08-21. **This is the THIRD independent page today
  describing the Rideau Centre Customer Service Centre as currently open for in-person service**
  (alongside the a-card support-persons page and the Access Pass "Apply in-person" tab, plus the
  Contact Us hours table) — see the hunt file's "Open question resolved" section; each new page
  found strengthens the case that Phase A's closure banner is stale.
- **Confidence:** high.
- **Modality + provenance:** 01_municipal. Found via octranspo.com Transit Accessibility nav →
  Cooperative Seating.
- **Already carried?** No hit.

### Rural transportation options — Rural Community Support Services (3 agencies) — **NEW**
- **What it is:** A scheduled-ride transportation service for seniors and adults with a
  physical disability in rural Ottawa, run jointly by three community-support agencies that
  have "partnered together to provide enhanced transportation options" — passenger vans or
  volunteer drivers to scheduled appointments, wheelchair-accessible transport (rural-to-rural
  only), and escort support for stairs/elevators at the destination.
- **Who runs it:** Three community agencies, each covering a rural zone — **the same three
  agencies that cover Snow Go's rural FSA zones** (Western Ottawa CRC, Rural Ottawa South
  Support Services, Eastern Ottawa Resource Centre), corroborating Phase A's Snow Go agency
  table from an independent City page.
- **Which municipality/municipalities:** rural City of Ottawa, split three ways:
  - **Western Ottawa Community Resource Centre** — serving Nepean, Kanata, West Carleton —
    613-591-3686, www.wocrc.ca
  - **Rural Ottawa South Support Services (ROSSS)** — serving Osgoode and Rideau-Goulbourn —
    613-692-4697, rosss.ca
  - **Eastern Ottawa Resource Centre (EORC)** — serving Gloucester, Orléans, Cumberland,
    Sarsfield, Navan and Vars — 613-741-6025, www.eorc-creo.ca
- **Catchment:** Rural Ottawa, zoned per agency above; travel is "to locations within the City
  and nearby areas."
- **Disability hook, quoted:** "If you are a senior citizen or an adult living with a physical
  disability in rural Ottawa..." Wheelchair-accessible transport is explicitly named as a
  distinct, more limited service ("only from one rural area to another rural area").
- **Ages:** Seniors and adults (18+ implied by "adult"); no explicit age floor stated for the
  disability route.
- **Cost / value:** Cost based on distance driven from the client's home; free parking at
  several local hospitals, client pays where not free; **"Financial assistance may be available
  to those who require it, if resources permit"** — contact the agency directly.
- **How to apply:** Contact each agency directly (phone/website above) to arrange a ride and/or
  discuss financial assistance; reservations must be made in advance.
- **URLs:** `https://www.octranspo.com/en/our-services/accessibility/rural-transportation-options/` —
  LOADED-OK (browser, full page read 2026-08-21).
- **Contact:** as above, per agency.
- **Currency evidence:** Live OC Transpo accessibility page, cross-referencing live Para
  Transpo/Taxi Coupon/Shopper-route pages; read 2026-08-21.
- **Confidence:** high on the three agencies and their zones (first-party, quoted); medium on
  "financial assistance... if resources permit" since exact amounts/criteria are not published
  and depend on each agency's own resources — flag for Phase B to contact each agency directly.
- **Modality + provenance:** 01_municipal. Found via the octranspo.com Transit Accessibility
  nav sidebar, `find` had earlier surfaced this link's existence but I had not yet opened it.
- **Already carried?** `grep -i "Western Ottawa Community Resource\|Rural Ottawa South Support\|Eastern Ottawa Resource"` —
  no hits (checked below); not carried. These three agencies are the SAME ones Phase A named
  for Snow Go, so if a verifier authors a resource row for WOCRC/ROSSS/EORC it should carry
  BOTH services (Snow Go delivery + this rural transportation program), not just one.

### Para Transpo Taxi Coupon Program — **NEW**
- **What it is:** Lets registered Para Transpo customers use participating Ottawa taxi companies
  instead of Para Transpo, at 55% off regular taxi fare, via a coupon-book system.
- **Who runs it:** OC Transpo / City of Ottawa, funded in part through the Vehicle-for-Hire
  Accessibility Fund (see below).
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** Wherever a participating taxi company operates in Ottawa (Blue Line, Capital
  Taxi, West-Way listed live — "subject to change").
- **Disability hook:** Eligibility is downstream of Para Transpo registration, which itself
  requires being "unable to take conventional transit... due to a disability."
- **Ages:** N/A (follows Para Transpo eligibility).
- **Cost / value:** $18 per coupon book worth $40 in taxi fares (55% discount); up to 8 books/
  month; coupons are hole-punched for customers who are blind or visually impaired. Friends/
  family can ride along at no extra charge.
- **How to apply:** No separate application — automatic for registered Para Transpo customers.
  Order by phone (613-842-3670, credit card) or by mail (cheque/money order to "Para Transpo
  Taxi Coupon Program, 1500 St. Laurent Blvd., Ottawa ON K1G 0Z8"). New: **Automatic Ordering**
  sign-up for recurring monthly coupon books, payment processed on the 1st, mailed 2-5 business
  days later.
- **URLs:** `https://www.octranspo.com/en/para-transpo/taxi-coupons/` — LOADED-OK (browser, full
  page read 2026-08-21).
- **Contact:** 613-842-3670 (phone orders); general OC Transpo Customer Service otherwise.
- **Currency evidence:** Live page names current participating taxi companies with phone
  numbers and describes an actively-enrolling "Automatic Ordering" enhancement funded by a
  named Council report; read 2026-08-21.
- **Confidence:** high.
- **Modality + provenance:** 01_municipal. Found via the Vehicle-for-Hire "History" page's
  mention of the Accessibility Fund reducing taxi-coupon costs, then followed to the program's
  own page.
- **Already carried?** `grep -i "taxi coupon"` — no hits. Not carried.

### Vehicle-for-Hire Accessibility Fund — **NEW**
- **What it is:** A dedicated reserve fund built from a voluntary per-trip surcharge that
  Private Transportation Companies (Uber, Lyft) pay into ($0.10/trip since July 1, 2020,
  up from $0.07). Funds are allocated to (a) support non-profit/community agencies expanding
  accessible transportation in rural areas, (b) reduce the cost of Para Transpo taxi coupons,
  and (c) increase the number of taxi coupons available per customer. This is a funding
  mechanism behind two other rows (Taxi Coupon Program pricing, and potentially rural
  accessible-transport grants to community agencies), not itself something a caregiver applies
  to directly.
- **Who runs it:** City of Ottawa, Emergency and Protective Services (EPS), by Council
  delegation.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** City-wide, with an explicit rural-area allocation stream.
- **Disability hook:** The fund's entire purpose, per Council's own report titles ("Vehicle-for-
  Hire Accessibility Fund – Allocation Plan," approved 2019-03-27), is accessible
  transportation.
- **Ages:** N/A.
- **Cost / value:** Not a direct-to-resident payment; a funding pool. Surcharge currently
  $0.10/trip on PTC rides.
- **How to apply:** N/A directly — flows to community agencies and into the taxi coupon
  subsidy. Worth flagging to the verifier as background/context for the Taxi Coupon Program
  row and as a possible lead to unnamed rural community agencies that receive grants from it
  (not identified by name in what I read — Phase B could FOI or search Council minutes for
  the actual grant recipients).
- **URLs:** `https://ottawa.ca/en/city-hall/creating-equal-inclusive-and-diverse-city/accessibility-city/transportation/taxi-limousine-and-private-transportation-companies/history` —
  LOADED-OK (browser, full page read 2026-08-21).
- **Contact:** N/A (governance/funding mechanism, not a service line).
- **Currency evidence:** Dated Council actions (2019-03-27 approval, 2021-06-17 committee
  report, surcharge increase effective 2020-07-01); read 2026-08-21.
- **Confidence:** high on existence; this is background/context rather than a standalone
  caregiver-facing row — flagged for the verifier to decide whether it belongs as its own
  entity or as a note on the Taxi Coupon Program.
- **Modality + provenance:** 01_municipal. Found via the AODA hub's Transportation → Taxi,
  Limousine and Private Transportation Companies → History page (a page I almost skipped as
  "licensing regime, not a program" — worth flagging that this instinct was wrong here).
- **Already carried?** No hit.

### Snow Go / Snow Go Assist — nine agencies, FSA-zoned, plus city-wide francophone channel
Fully sourced by Phase A (agency table, FSAs, eligibility, 3-1-1 routing) — see
`00_phase_a.md` "Snow Go / Snow Go Assist" section for the complete agency-by-zone table. Not
re-derived here; carried forward as IN SCOPE (disability hook: "60+ or a person with a
disability"). Confidence: high. Already carried? No hit.

### Full / Partial property tax deferral programs
Full program fully sourced by Phase A ($59,397.64 2026 threshold, 55+ or disability route,
5%/yr interest, Sept 30 renewal). A **Partial** property tax deferral program also exists as a
sibling (`.../tax-adjustments-rebates-and-deferrals?page=2237006`, seen on the tax-mitigation
hub 2026-08-21) — **not yet individually verified**; flagged for Phase B to confirm it carries
the same disability gate as the Full program (title suggests it does, per the section grouping,
but eligibility prose was not independently read for the Partial variant).

---

## French-tree check (task instruction #4) — answered: NO French-only content
A dedicated sub-agent (Sonnet 5) walked ottawa.ca's French tree against the English tree across
the accessibility hub (2 levels, all 7 branches), the French Language Services hub (2 levels,
all 5 branches), and the Family & Social Services / Recreation & Parks hubs (top level). Result:
**exact 1:1 parity everywhere checked — no page, program, contact or eligibility detail exists
in French that is absent from English.** ottawa.ca's French tree is a direct, paired translation
of the English tree (professionally maintained bilingual Drupal CMS), unlike the Snow Go-style
pattern Phase A found (a francophone-only *delivery channel*, Montfort Renaissance, existing
off-site rather than as an ottawa.ca page). Full method and evidence in
`01_municipal_hunt.md` and `_subagent_french_tree.md`.

## Out of scope, noted per the brief
- **Play Free initiative** — universal (all children/youth 17-and-under, no disability test).
  Not a row; noted because it sits right next to Hand in Hand in the City's own "Financial
  options" list and a less careful sweep could mistake it for disability-hooked.
- **Property taxes cancellation/reduction/refund (Municipal Act ss.357-358) and "Tax Relief:
  Unable to pay due to sickness or extreme poverty"** — general hardship relief, not
  disability-gated on the section list read; not swept further (Phase B could check the
  "extreme poverty" variant's eligibility prose if there's reason to think it has a disability
  test, but nothing seen so far suggests one).

See `01_municipal_hunt.md` for the full source/query log, verified absences, sub-agent
declarations and tool-call count.
