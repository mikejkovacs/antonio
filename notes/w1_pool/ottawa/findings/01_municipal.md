# Ottawa — modality 01_municipal (City of Ottawa's own site)

Status: COMPLETE. Primary agent model: Sonnet 5 (claude-sonnet-5). Two sub-agents spawned, both
Sonnet 5, declared in `01_municipal_hunt.md`.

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

### Essential Health and Social Supports (EHSS) — **NEW** (primary find; eligibility tables added by sub-agent A)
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
- **Disability hook:** Not disability-gated by diagnosis; the hook is functional — the item
  list itself (ADP 25% co-pay, bathroom aids, diabetic/surgical supplies, hearing aids, mobility
  devices) is disability-driven even though the gate itself is income-based. Per the brief's
  inclusion rule (income-based programs WITH a disability hook are in scope), this qualifies on
  the ADP-bridge line alone. If receiving OW or ODSP, a caseworker must approve the application
  first — a direct disability-population routing step.
- **Ages:** Not stated as a criterion on the fetched eligibility page; family-based means test.
  A couple must both attend intake if married/common-law.
- **Cost / value:** Same means-test engine as Home Support Services (see below) — asset table
  **$5,000–$11,000** scaling by family size/dependants; income table (LICO-based)
  **$2,159.08/mo (1 person) up to $5,662/mo (7+)**. Pays for the listed items/arrears up to
  program limits (exact per-item caps not surfaced).
- **How to apply:** OW/ODSP recipients — through their caseworker (caseworker must approve
  first). Others — an in-person intake appointment; call 3-1-1, press 4 (Social Services), then
  3, or use the City's own eligibility estimator tool linked from the page.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/essential-health-and-social-supports-ehss` —
    **LOADED-OK, full text including the asset/income tables and the "what you need"
    identification list** (confirmed independently by both the primary agent, browser,
    2026-08-21, and sub-agent A, r.jina.ai, 2026-08-21 — two independent fetch methods, same
    result).
  - `https://ottawa.ca/en/family-and-social-services/older-adults/services-and-supports/financial-supports-older-adults` —
    LOADED-OK, corroborating summary paragraph.
- **Contact:** 3-1-1 (select 4, then 3).
- **Currency evidence:** Live application wizard with an active-looking notice ("The City of
  Ottawa will not pay for an item or service that has already been purchased"), read
  2026-08-21. **⚠ The eligibility page itself states "Currently, the 2022 threshold is used"**
  for the LICO figure — a stale-looking year reference on an otherwise live page (the same
  wording appears verbatim on the Home Support Services page below, suggesting a shared
  template last refreshed with 2022 figures) — a genuine currency flag, not fabricated.
  **Independently corroborated as currently funded** by a dated 2026 Council budget artifact:
  "In Draft Budget 2026, $2.18 million was allocated for essential health and social supports
  for vulnerable residents."
- **Confidence:** high — full eligibility page loaded verbatim by two independent methods, the
  disability-relevant item list is quoted, and the program's current funding is corroborated by
  a 2026 budget line even though the LICO-year text itself is stale.
- **Modality + provenance:** 01_municipal (primary agent, browser) + sub-agent A (A-Z sweep,
  r.jina.ai) — independently found and converged.
- **Already carried?** `grep -i "Essential Health and Social Supports\|EHSS"` — no hits. Not
  carried.

---

### Water utility deferral program — **NEW** (primary find; full eligibility text added by sub-agent A)
- **What it is:** A deferral of water/wastewater utility bill payments — parallel to, and
  identically structured as, the property-tax deferral Phase A already documented in full. Not
  a rebate: a deferral of the full water-bill amount at 5%/year interest, repayable on
  sale/death/loss of eligibility.
- **Who runs it:** City of Ottawa, Revenue Services.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** City of Ottawa property owners only (own-and-occupy).
- **Disability hook, quoted:** Eligibility requires meeting one of four criteria; the fourth is
  verbatim **"A person living with a disability and receiving disability benefits."** (The
  other three are age/pension-based: 65+, 60–64 on the OAS Allowance, 55+ on a pension — so the
  disability route is the one door open to a working-age person.) The required supporting
  document is stated explicitly: **"T4A – T5007 – For applicants receiving Disability
  benefits."**
- **Ages:** No explicit age floor is tied to the disability criterion — the age-based criteria
  carry their own floors (55/60/65), but the disability bullet itself states none. This is
  inferred from the absence of an age qualifier on that specific bullet, not affirmatively
  stated as "any age," so treat as likely-but-not-guaranteed no age floor.
- **Cost / value:** Deferral of the water bill amount at 5%/year interest on the deferred
  balance; a non-refundable application fee applies (fee schedule linked, not itself fetched).
- **How to apply:** Register online via ottawa.ca (a combined property-tax/water-utility
  deferral form); accessible option is 613-580-2400 via Canada Video Relay Service. Initial
  application any time in the year sought, due by Dec 31; annual renewal due Sept 30.
- **URLs:**
  - Parent: `https://ottawa.ca/en/living-ottawa/water-utility-bills/water-utility-deferral-program` —
    LOADED-OK, intro paragraph only (primary agent, browser + r.jina.ai, 2026-08-21).
  - **Child: `https://ottawa.ca/en/living-ottawa/water-utility-bills/water-utility-deferral-program/water-utility-deferral-program`
    — LOADED-OK, full eligibility/interest/repayment text read VERBATIM by sub-agent A
    (r.jina.ai, 2026-08-21).** This resolves the primary agent's earlier gap (the JS-tab
    click-through that would not render for me) — the actual eligibility content lives at this
    distinct child URL, not behind a JS pane on the parent.
  - `https://ottawa.ca/en/living-ottawa/taxes/property-tax-mitigation-programs` — LOADED-OK
    (r.jina.ai), confirms this program is administratively paired with the property-tax
    deferral under the same "Tax adjustments, rebates and deferrals" section.
- **Contact:** 613-580-2400 (Canada VRS option, from the child page); general Revenue Services
  613-580-2444 (Phase A's number for the sibling property-tax program); 3-1-1 for the
  department generally.
- **Currency evidence:** Dollar figures explicitly dated **"(2026)"** in the eligibility text —
  household-income threshold **$59,397.64 (2026)** (matching Phase A's property-tax figure
  exactly, confirming the two programs share one threshold), assessed-value cap **$498,000
  (2026)**. Live, current-year figures, not a stale carryover.
- **Confidence:** HIGH — eligibility prose quoted verbatim from a directly-loaded page, with
  dated current-year figures and a clear disability-specific criterion distinct from the
  age-based ones.
- **Modality + provenance:** 01_municipal (primary agent found the parent page and the
  administrative pairing with the property-tax deferral) + sub-agent A (A-Z sweep, found the
  operative child URL with the full eligibility text via a WebSearch query, then r.jina.ai
  fetch).
- **Already carried?** `grep -i "Water utility deferral"` — no hits. Not carried. (Phase A
  already carries the *property tax* deferral sibling; this is the separate water-bill
  instrument, same mechanism and same 2026 income threshold, different bill.)

---

### Home Support Services — **NEW** (primary find; full eligibility page loaded by sub-agent A)
- **What it is:** Light housekeeping help (floors, bathrooms, laundry, kitchen, light dusting)
  for people who cannot manage it themselves and have no community support to do it for them.
- **Who runs it:** City of Ottawa, Employment and Social Services (financial-assistance intake)
  — presented on the site partly under "Older adults" and partly under general "Financial and
  social assistance."
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** City-wide; eligibility confirmed only after an in-home visit.
- **Disability hook, quoted:** **"Have a documented medical reason that prevents you from doing
  homemaking tasks on your own."** Not age-gated in the eligibility text itself — the three
  eligibility bullets are medical-reason, little-or-no-help, and
  income/assets-below-LICO-or-on-social-assistance. **This is the brief's exact trap-4
  pattern** (an in-scope program sitting under a `/seniors-services/`-style URL branch): the
  eligibility prose itself carries no age floor even though the site groups the page under
  "Older adults."
- **Ages:** Not stated as an eligibility criterion — inferred openness to working-age adults,
  not affirmatively confirmed by an explicit "any age" statement, so flagged as resolved-by-
  absence rather than resolved-by-statement.
- **Cost / value:** Free if eligible (means-tested). Asset table **$5,000–$8,000** scaling by
  family size/dependants; income table (LICO) **$2,159.08/mo (1 person) up to $5,662/mo (7+)**.
- **How to apply:** A home visit is required to determine eligibility. Call 3-1-1 → select
  language → press 4 (Social Services) → press 3 to apply.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/older-adults/services-and-supports/home-support-services` —
    LOADED-OK (primary agent, browser, 2026-08-21) — short stub page.
  - **`https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/home-support-services`
    — LOADED-OK, full eligibility/asset/income tables read verbatim by sub-agent A**
    (r.jina.ai, 2026-08-21). This is the operative eligibility page and resolves the primary
    agent's earlier gap (this page had only been found by title via WebSearch, not fetched).
- **Contact:** 3-1-1 (language selection → 4 → 3).
- **Currency evidence:** ⚠ The page states **"Currently, the 2022 threshold is used"** for the
  LICO figure — a live page with a stale-looking year reference (identical wording to the EHSS
  page above, suggesting a shared template last refreshed with 2022 figures and not updated
  since) — a genuine currency flag, not fabricated.
- **Confidence:** HIGH on existence/eligibility mechanism (full page loaded verbatim, disability
  hook quoted directly, no age floor in the eligibility prose itself), MEDIUM on the LICO-year
  currency (2022 reference read on a page fetched in 2026).
- **Modality + provenance:** 01_municipal (primary agent found the program via WebSearch and
  loaded the short stub) + sub-agent A (A-Z sweep, loaded the full operative eligibility page).
- **Already carried?** `grep -i "Home Support Services"` — no hits. Not carried.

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

## New candidates from sub-agent A (A-Z / topic-index sweep — housing, child care, employment,
## parking, vulnerable-person registry)

Sub-agent A (Sonnet 5, one level deep, zero further sub-agents) swept ottawa.ca outside the
AODA hub per instruction #2 — no literal `/a-z-services` page exists (confirmed 404), so it
worked from the `family-and-social-services`, `living-ottawa` and topic-specific WebSearch
entry points instead, per the brief's fallback guidance. Full sourcing, hunt record and
verified absences (no City-delivered respite for the 0-65 population) are in
`_subagent_az_sweep.md`; six of its nine candidates are genuinely new (the other three —
water utility deferral, Home Support Services, EHSS — were independently found by both agents
and have already been merged into the blocks above). Two items it flagged for the orchestrator
to resolve are addressed here: **neither Accessible Parking Permit nor Ontario Renovates
duplicates anything the primary agent found** — `grep -n -i "parking permit\|ontario
renovates" 01_municipal.md` against my own pre-merge file returned no hits, so both are
genuinely new, not internal collisions. The Employment page's contact details (sourced by the
sub-agent from a WebSearch summary, not a direct fetch) have been independently re-verified by
the primary agent below, clearing the six-test "verifiable contact" bar.

### Ontario Renovates — Homeowner Program (City of Ottawa delivery)
- **What it is:** Ottawa's local delivery of the provincial Ontario Renovates program for
  homeowners — a forgivable loan + a separate grant, for essential repairs and, distinctly,
  accessibility modifications. Same local-delivery-agent shape as Hamilton's, Peel's and
  Simcoe's Ontario Renovates rows already carried for other areas.
- **Who runs it:** City of Ottawa, Housing Solutions, Real Estate and Investments Services —
  municipal delivery of a provincially-funded program.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** "You own a home in the City of Ottawa as your sole and principal residence."
- **Disability hook, quoted:** Eligibility is an OR-list; two of five bullets are
  disability-specific — **"You have a disability"** and **"You live with a senior or a person
  with a disability."** Document requirement, quoted: **"Government disability document or
  doctor's note stating disability for homeowner under 65 years of age"** — an explicit
  under-65 disability-population evidence route, distinct from the seniors route.
- **Ages:** No lower age bound on the disability route; the seniors route is 65+. Eligible
  accessibility modifications named: ramps, handrails, chair and bath lifts, height-adjusted
  countertops.
- **Cost / value:** Up to $20,000 total — a 10-year forgivable loan of $15,000 for essential
  repairs and/or accessibility modifications, PLUS a separate **$5,000 grant for accessibility
  modifications only**. Household income caps $40,000 (1 person) to $109,000 (7+). Home value
  cap $670,908 (MPAC-assessed). Funding is first-come-first-served **until March 31, 2027** —
  a hard, dated funding-window ceiling.
- **How to apply:** By mail or in person at City of Ottawa Housing Solutions, Real Estate and
  Investments Services, Ontario Renovates program, 100 Constellation Drive, 2nd Floor East,
  Ottawa, ON K2G 6J8.
- **URLs:**
  - Parent: `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/ontario-renovates-program` —
    LOADED-OK (r.jina.ai).
  - Child: `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/ontario-renovates-program/homeowner` —
    LOADED-OK on retry (first attempt hit the Incapsula "Pardon Our Interruption" interstitial
    — the brief's documented retry-once pattern worked). Full eligibility, funding structure,
    document list and eligible-repairs list read verbatim.
  - **The same program is ALSO mirrored under**
    `ottawa.ca/en/city-hall/creating-equal-inclusive-and-diverse-city/accessibility-city/housing/ontario-renovates-program/homeowner`
    — this is an internal mirror WITHIN the sub-agent's own two finds (one URL under
    `family-and-social-services`, one under the accessibility hub), not a collision with the
    primary agent's own sweep (confirmed by grep above — the primary agent never independently
    found or wrote this program). **Resolution: one program, one candidate block** — write a
    single row with both URLs noted as parent-tree mirrors, not two rows.
- **Contact:** Address above; no phone/email captured (application is by mail/in-person only
  per the text read).
- **Currency evidence:** Funding window explicitly dated **"until March 31, 2027"** — a live,
  forward-dated program ceiling.
- **Confidence:** HIGH.
- **Modality + provenance:** 01_municipal, sub-agent A (A-Z sweep) only — not independently
  found by the primary agent or by Phase A.
- **Already carried?** `grep -i "Ontario Renovates"` — hits for Hamilton, Peel, Simcoe, and
  York's Home Repair Program (unclear-status) — no Ottawa row. Not carried; fits the
  established one-row-per-area pattern for this program.

### Social Housing Registry of Ottawa — Rent-Geared-to-Income (RGI) Assistance
- **What it is:** Ottawa's centralized wait list and application process for subsidized
  (rent-geared-to-income) housing, run by a third-party registry body under contract to the
  City — the same structural role as Hamilton's "Access to Housing" and Halton's "HATCH,"
  already carried for their areas.
- **Who runs it:** **The Social Housing Registry of Ottawa** (housingregistry.ca) — a distinct
  legal/operating body from the City corporation itself, functioning as the City's designated
  registry.
- **Which municipality/municipalities:** City of Ottawa (one centralized list city-wide).
- **Catchment:** City of Ottawa; applicants specify which buildings/providers they prefer
  across the city's housing providers.
- **Disability hook, quoted:**
  1. Eligibility requirement #2, verbatim: **"You are able to live independently and make your
     own arrangements for support services"** — a gating condition that screens OUT some
     disabled applicants from the standard RGI stream (they need a supportive-housing route
     instead) — important for a caregiver to know explicitly.
  2. Application step 1: applicants specify "their unique needs (**like family size and
     accessibility requirements**)" — accessibility/adapted-unit need is a first-class
     application field, not an afterthought.
  3. A "Life Threatening Medical Households" local priority-access tier exists (already noted
     by Phase A), disability-adjacent but keyed to terminal/life-threatening medical condition
     specifically, not disability generally.
- **Ages:** "At least one (1) person in your household is 16 years of age or older."
- **Cost / value:** RGI = pay no more than the geared-to-income rent. A separate "Affordable
  Housing" (AH) stream has its own, HIGHER income-limit table ($62,000–$94,500 by bedroom
  count) — distinct from the RGI Household Income Limits on the ottawa.ca page itself
  ($50,000–$92,500 by bedroom count). **These are two different housing tiers with two
  different income tables on two different first-party pages — do not conflate them when
  authoring a row.**
- **How to apply:** "Application for Rent-Geared-to-Income Housing in Ottawa," mailed or
  dropped off at Suite 110, 240 Catherine Street, Ottawa, ON K2P 2G8 (Mon/Wed/Thu/Fri
  8:30am–4:30pm, Tue 1–4:30pm; arrive before 4pm).
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/rent-geared-income-assistance` —
    LOADED-OK, full priority list and process read verbatim.
  - `https://housingregistry.ca/the-process/` — LOADED-OK (the registry's own site),
    corroborating and adding the independent-living clause and the AH income table.
- **Contact:** The Social Housing Registry of Ottawa, 613-526-2088, Suite 110, 240 Catherine
  Street, Ottawa, ON K2P 2G8.
- **Currency evidence:** Explicit reference to the province-wide **July 1, 2023** HIL/asset-
  limit rule change, with current 2026-read dollar tables sitting under that rule.
- **Confidence:** HIGH.
- **Modality + provenance:** 01_municipal, sub-agent A (A-Z sweep) only.
- **Already carried?** `grep -i "Social Housing Registry\|Rent-Geared-to-Income"` — hits for
  Hamilton (Access to Housing), Peel, Toronto, Halton (HATCH), York, Simcoe — no Ottawa row.
  Not carried; fits the established one-row-per-area pattern.

### Accessible Parking Permit (APP) — City of Ottawa on-street/off-street privileges
- **What it is:** The municipal side of the provincial Accessible Parking Permit — Ottawa's
  own by-law privileges (free Pay & Display, extended time limits, no-parking-zone exemption)
  layered on top of the ServiceOntario-issued permit itself.
- **Who runs it:** Issuance is provincial (ServiceOntario); the *privileges* and *enforcement
  exemptions* are municipal, set by Ottawa's Traffic and Parking By-law 2017-301 Part C.
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** "Ottawa residents with temporary or permanent disabilities," plus the City
  honours out-of-jurisdiction permits.
- **Disability hook, quoted:** **"Any person who holds an accessible parking permit (APP) is
  eligible."** Permit issuance itself is via ServiceOntario (1-800-267-8097), not the City —
  the City's role is the on-street/off-street privilege structure.
- **Ages:** Not age-gated.
- **Cost / value:** Free parking at Pay & Display machines; extended 4-hour limits; up to 4
  hours permitted in no-parking zones; all 20+-space public lots must reserve at least one
  accessible space.
- **How to apply:** Apply for the underlying permit through ServiceOntario; no separate City
  application — City-side privileges apply automatically to any valid permit.
- **URLs:**
  - `https://ottawa.ca/en/city-hall/creating-equal-inclusive-and-diverse-city/accessibility-city/transportation/parking-permits/accessible-parking-permit-app` —
    LOADED-OK, full text read verbatim (a live `Published Time` header confirmed "Fri, 21 Aug
    2026" — same-day freshness). **This URL sits under the AODA hub's `transportation` branch,
    which the primary agent's own Transportation-hub read (three children: Para Transpo,
    Transit accessibility, Taxi/Limousine/PTC) did NOT surface as a fourth child link** — so
    this is a real gap in the primary agent's own read, not a duplicate. Confirmed by grepping
    the primary agent's pre-merge file for "parking permit": no hits.
  - Related by-law text: `https://ottawa.ca/en/living-ottawa/laws-licences-and-permits/laws/laws-z/traffic-and-parking-law-no-2017-301/part-c-parking-required-persons-disabilities` —
    found via search, not independently fetched.
- **Contact:** ServiceOntario 1-800-267-8097 for the permit itself; City parking questions via
  3-1-1 (not separately confirmed).
- **Currency evidence:** Live `Published Time` header, 2026-08-21, same-day.
- **Confidence:** HIGH.
- **Modality + provenance:** 01_municipal, sub-agent A (A-Z sweep) only — NOT a duplicate of
  anything the primary agent found (verified by grep, see above); the primary agent's own
  Transportation-hub sweep simply did not surface this child page.
- **Already carried?** `grep -i "Accessible Parking Permit"` — hits for the generic
  **provincial** program (`prog_accessible_parking_permit`) and several OTHER municipalities'
  local privilege rows (Hamilton, Burlington, Toronto, Barrie, Orillia, Collingwood, Innisfil,
  Mississauga, East Gwillimbury, York) — no Ottawa-specific row exists. Not carried; fits the
  established one-row-per-area pattern for this program type.

### Children's Inclusion Support Services (CISS) — City of Ottawa Special Needs Resourcing delivery
- **What it is:** Ottawa's local delivery of the province's Special Needs Resourcing function
  for licensed child care. Funded via the Ministry of Education's Special Needs Resource
  funding, delivered on the City's behalf.
- **Who runs it:** Funded by the City of Ottawa (Children's Services); **delivered by Andrew
  Fleck Children's Services** (a community agency) — same shape as the project's existing
  generic `prog_special_needs_resourcing` (SNR) row and `prog_york_inclusion_support_services`
  for York.
- **Which municipality/municipalities:** City of Ottawa — "all licensed child care programs in
  Ottawa for children 0 to 12 years of age" (age range per a WebSearch summary; not
  independently re-confirmed on the fetched pages, which did not restate it explicitly —
  flagged as medium-sourced on the exact ceiling).
- **Catchment:** Licensed nursery schools, child care centres, schools, and home child care
  agencies in Ottawa.
- **Disability hook, quoted:** The provincial definition, from the City's own page: a child
  with special needs is one **"whose cognitive, physical, social, emotional or communicative
  needs, or whose needs relating to overall development, are of such a nature that additional
  supports are required."** Explicitly no-diagnosis-required: **"A child does not require a
  diagnosis to be considered a child with special needs."** Barriers named include
  "Developmental differences" and "Disabilities" specifically.
- **Ages:** 0–12 (see age-range sourcing caveat above).
- **Cost / value:** **"At no additional cost to families."** CISS provides consultation,
  resources, training, equipment loans and individualized support strategies to the *child
  care program*, plus "Enhanced support staff funding" to hire a program assistant for a child
  needing that level of support.
- **How to apply:** Families flag special needs on the Child Care Registry and Waitlist
  (CCRAW) application; the child care provider then connects with CISS. Direct CISS intake:
  cissintake@afchildrensservices.ca.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/childrens-services/special-needs-child-care/inclusion-support-children-special-needs` —
    LOADED-OK, full CISS team structure, Inclusion Pedagogist partner list, and CHEO Access
    Team cross-reference read verbatim.
  - `https://ottawa.ca/en/family-and-social-services/childrens-services/special-needs-child-care` —
    LOADED-OK (section landing page, confirms the five-page sub-structure).
  - `https://ottawa.ca/en/family-and-social-services/childrens-services/special-needs-child-care/resources-families-children-special-needs` —
    LOADED-OK, full resource list read verbatim (cross-references Service Coordination
    Support, ACSD and Autism Ontario — all already carried elsewhere or provincial).
  - `https://ottawa.ca/en/family-and-social-services/childrens-services/special-needs-child-care/applying-child-care-child-special-needs` —
    JS-only (r.jina.ai returned an iframe warning, no extractable text).
- **Contact:** cissintake@afchildrensservices.ca (Andrew Fleck Children's Services).
- **Currency evidence:** The Inclusion Pedagogist partner list names current-sounding
  operating agencies (Centre éducatif La Clémentine, Children's Village of Ottawa-Carleton,
  City of Ottawa Municipal Child Care Centres, Inuuqatigiit Centre, Makonsag Aboriginal Head
  Start, La Coccinelle, YMCA of the National Capital Region) — a live partner roster, though
  not independently dated.
- **Confidence:** HIGH on existence and mechanism; MEDIUM on the exact 0–12 age ceiling.
- **Modality + provenance:** 01_municipal, sub-agent A (A-Z sweep) only.
- **Already carried?** `grep -i "Special Needs Resourcing"` — hits for the project's generic
  `prog_special_needs_resourcing` (SNR) row and York's `prog_york_inclusion_support_services`
  — no Ottawa-specific row. Not carried; a legitimate new local row (Andrew Fleck Children's
  Services as the Ottawa delivery agent), matching the established per-area SNR pattern.

### Employment and People with Disabilities — City of Ottawa (Employment Ontario)
- **What it is:** The City of Ottawa's own delivery of Employment Ontario employment supports,
  with a page specifically for people with disabilities — career exploration, skills training,
  financial supports, workplace accommodation, inclusive employer networks.
- **Who runs it:** City of Ottawa is the Employment Ontario **local delivery body / Service
  System Manager** for its own catchment (the City directly delivers Employment Ontario
  services itself, distinct from the KW-Barrie pattern already carried where a separate SSM —
  EmployNext — was appointed).
- **Which municipality/municipalities:** City of Ottawa.
- **Catchment:** City of Ottawa residents (implied; not separately stated as a distinct
  catchment clause beyond being a City service).
- **Disability hook, quoted:** **"City of Ottawa can help with career exploration, skills
  training, financial supports, workplace accommodation and inclusive employer networks."**
  Explicit ODSP-to-EO warm handoff: **"If you are in receipt of the Ontario Disability Support
  Program, ask your ODSP case worker to refer you to the City's Employment Ontario program. An
  employment specialist will work with you to help you figure out what supports you need to
  help you get and keep a job."**
- **Ages:** Not stated; implicitly working-age.
- **Cost / value:** Not stated as a fee; Employment Ontario supports are typically free to the
  job seeker (not independently confirmed on this specific page's text).
- **How to apply:** ODSP caseworker referral, or direct contact.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/employment-ontario/employment-and-people-disabilities` —
    LOADED-OK, full page text read verbatim.
  - `https://ottawa.ca/en/family-and-social-services/employment-ontario/employment-support` —
    LOADED-OK (parent hub, sub-navigation confirmed).
  - **`https://ottawa.ca/en/family-and-social-services/employment-ontario/contact-us` —
    LOADED-OK (primary agent, r.jina.ai, 2026-08-21) — direct fetch, resolving the flag that
    sub-agent A's contact details had rested on a WebSearch summary rather than a page load.**
    Confirmed verbatim: phone **613-580-2424 ext. 14372**, email **EOottawa@ottawa.ca**, a
    named D/deaf/hard-of-hearing/speech-disability accommodation ("Bell Relay 7-1-1 or Canada
    Video Relay Service"), hours **8am–4:30pm Monday to Friday**. This matches sub-agent A's
    WebSearch-sourced numbers exactly, so the two independent methods converge — the contact
    now clears the six-test "verifiable contact" bar with a direct fetch, not just a summary.
- **Contact:** 613-580-2424 ext. 14372; EOottawa@ottawa.ca; Bell Relay 7-1-1 / Canada VRS;
  8am–4:30pm Mon–Fri. **Verified by direct fetch of the contact-us page itself, 2026-08-21.**
- **Currency evidence:** The tri-logo image on the disability-specific page carries a
  `2026-03` path segment (a March 2026 asset-upload date) — reasonable currency evidence for
  an actively-maintained page.
- **Confidence:** HIGH — core eligibility/hook page and the contact page are both now
  independently, directly loaded and quoted.
- **Modality + provenance:** 01_municipal, sub-agent A (A-Z sweep, found the program and the
  disability-specific page) + primary agent (independently re-fetched the contact-us page to
  clear the verifiable-contact test).
- **Already carried?** `grep -i "Employment Ontario"` — hits for WoodGreen, JVS Toronto, March
  of Dimes York, and EmployNext (the KW-Barrie Employment Ontario SSM) — no Ottawa-specific
  delivery row. Not carried. (`prog_odsp_employment` is the separate PROVINCIAL ODSP Employment
  Supports program — this City-delivered EO service is a distinct local body the ODSP
  caseworker refers a client TO, not a duplicate of it.)

### MedicAlert Connect Protect — Ottawa Police Service (⚠ PAID, $129.99/yr — not free)
- **What it is:** A **paid** MedicAlert subscription registry, run in partnership with Ottawa
  Police Service, giving first responders 24/7 access to a subscriber's medical profile —
  including invisible-disability information, wandering history, and de-escalation notes —
  when they encounter that person in a crisis or missing-person situation. This is the
  vulnerable-person/emergency-registry item the brief asked this modality to hunt.
- **Who runs it:** Ottawa Police Service (a police services board, first-party but distinct
  from the City corporation), in partnership with **MedicAlert Foundation Canada** (a national
  charity).
- **Which municipality/municipalities:** Ottawa (Ottawa Police Service's jurisdiction).
- **Catchment:** Ottawa Police Service area = City of Ottawa. MedicAlert's underlying database
  is national — a subscriber's profile is visible to any partnered police service across
  Canada, not just Ottawa's — but the partnership/promotion is Ottawa-Police-specific.
- **Disability hook, quoted:** **"Assists officers dealing with individuals living with an
  invisible handicap such as: autism, fetal alcohol spectrum disorder, dementia, traumatic
  brain injury, brain disease, mental illness, multiple sclerosis, diabetes, epilepsy, etc"**
  (Champlain Healthline, quoting the program description). Ottawa Police's own page: "Anyone
  who may be vulnerable can add their information to the MedicAlert database to help police
  assist them in an emergency." Eligibility per Champlain Healthline: **"No restrictions *
  individuals from the vulnerable sector living with an invisible handicap."**
- **Ages:** No age restriction stated.
- **Cost / value — THE LOAD-BEARING FACT OF THIS ROW:** **"The cost of the service for 1 year
  is $129.99 per year plus the registration fee."** — quoted verbatim from the Ottawa Police
  FAQ. **This is a PAID subscription. The equivalent registries already carried for Toronto,
  Peel, York, Barrie and Mississauga are FREE.** A caregiver moving between these areas, or
  comparing Ottawa to a neighbouring area, needs this cost difference stated plainly — it is
  the entire value-comparison a family would want to know, not a footnote. Ottawa is now the
  **second** area found (after Hamilton, whose Special Supports row already references a
  `medicalert_connect_protect_chain` interaction noting Hamilton Police also uses the paid
  MedicAlert model) to use the paid shape instead of a free force-run registry — this is a
  real, recurring cross-area pattern a family should not have to discover by surprise.
- **How to apply:** Register directly at medicalert.ca/subscription-plans — NOT through Ottawa
  Police directly.
- **URLs:**
  - `https://www.ottawapolice.ca/en/community-safety-and-crime-prevention/community-safety-and-well-being/connect-protect/` —
    LOADED-OK — the correct, current URL. **The URL printed on the Champlain Healthline record
    and in general web search results (`.../connect-protect.aspx`) 404s** — a site-relaunch
    URL-move case matching the brief's "after a relaunch, 404 means moved, not ended" trap.
    Found the live URL by loading the parent hub page and locating the in-page link.
  - `https://www.ottawapolice.ca/en/community-safety-and-crime-prevention/community-safety-and-well-being/` —
    LOADED-OK, parent hub.
  - `https://www.medicalert.ca/connect-protect` — LOADED-OK, national program description
    (clarifies that free access is for FIRST RESPONDERS querying the database via the SHID
    Hotline/RapidSOS — this is NOT the same as the subscriber's own enrollment cost, which
    remains $129.99/yr per the Ottawa Police FAQ; do not conflate "free for police to query"
    with "free to join").
  - `https://www.champlainhealthline.ca/mobile/displayservice.aspx?id=210437` — LOADED-OK,
    third-party corroborating registry record, **"last completely updated on July 2, 2026."**
- **Contact:** info@ottawapolice.ca; Ottawa Police HQ, 474 Elgin St, Ottawa, Stn T PO Box 9634,
  Ottawa ON K1G 6H5.
- **Currency evidence:** Champlain Healthline record dated **"last completely updated on July
  2, 2026,"** plus the live, current Ottawa Police URL structure (working today, 2026-08-21,
  after the relaunch).
- **Confidence:** HIGH.
- **Modality + provenance:** 01_municipal, sub-agent A (A-Z sweep) only — recovered a 404'd URL
  via a second WebSearch and direct hub-page navigation.
- **Already carried?** `grep -i "Vulnerable Persons\|MedicAlert\|Connect Protect"` — Toronto,
  Peel, York, Barrie, Mississauga all carry FREE police vulnerable-person registries; Hamilton's
  Special Supports row references a `medicalert_connect_protect_chain` interaction noting
  Hamilton Police also uses the paid MedicAlert model. No Ottawa row exists. Not carried, and
  this is the second area confirmed on the paid shape rather than the free one — flag for
  whoever maintains the cross-area pattern, since the "same program name" could otherwise
  obscure a real cost difference for a family comparing areas.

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

## Verified absences (from sub-agent A's A-Z sweep)
1. **No City-delivered or City-funded respite program for the 0–65 disability population**,
   at the grain of "a City of Ottawa funder-or-deliverer role" (respite itself plainly exists
   in Ottawa, delivered by third parties — that is not this finding). Established by hub-tree
   navigation (`family-and-social-services`, `older-adults`, `childrens-services`) plus four
   independent WebSearch queries. Every result resolved to either the provincial ACSD program
   (already carried), the provincial Special Services at Home program, Service Coordination
   Support's community-index routing to third-party charities (e.g. Ottawa Rotary Home,
   already a named seed elsewhere in this sweep), or a seniors-framed LTC day program. Method:
   WebSearch + direct page reads, no phone call, no Wayback check.
2. **No literal `/a-z-services` page** — confirmed by a direct 404 fetch, not inferred; this is
   why sub-agent A worked from topic hubs and WebSearch instead.
3. **Variety Adult Day Program is not a fresh find belonging to sub-agent A** — it resolves
   under the primary agent's own Inclusive Recreation "Specialized programs and services" URL
   tree (already documented above as part of the Inclusive Recreation candidate block, which
   names the Variety Adult Day Program explicitly in its chart). Confirmed present in that
   block — no gap.
4. **Adult day programs at the City's own LTC homes (Carleton Lodge, Centre d'accueil
   Champlain)** — checked, not carried. WebSearch summaries describe these as serving "seniors
   who have dementia or face other barriers," a seniors-focused framing with no explicit
   under-65 disability-population statement found. Judgment call on thin evidence per the V1
   population bound (Care Receivers ≤65), not a hard absence — could be overturned by a
   dedicated LTC-specific pass finding an explicit under-65 admission stream.
5. **Ottawa's own Child Care Fee Subsidy page states an age-18 extension "for a child with a
   severe handicap"** (vs. the standard age-12 ceiling) — this is DEPTH on an already-carried
   PROVINCIAL program (`prog_child_care_fee_subsidy`), not a new local entity, so it is not
   authored as a candidate here. Flagged for whoever owns that row / for a future
   program-deepdive pass: the local page's stated age extension may not be captured in the
   generic provincial row.

See `01_municipal_hunt.md` for the full source/query log, sub-agent declarations and tool-call
count.
