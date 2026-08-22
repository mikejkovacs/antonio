# W1 Waterloo — batch_1 verdicts (39 rows)

Verifier run 2026-08-22. Format per `notes/w1_pool/00_verifier_brief.md`.
Method note: all typed URLs were status-checked with a browser UA (parent AND child, each on its
own); page bodies were then fetched and read as text. Browser-only hosts (`vswr.ca`,
`epilepsysco.org`, `wrfn.info`) are handled per the Waterloo calibration brief's CDN-403 rule.

---

### W001 Township of Wilmot — Recreation Financial Assistance Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Township of Wilmot, a lower-tier Ontario municipality inside Waterloo Region;
     own domain `wilmot.ca` plus its statutory existence under the Municipal Act. PASS.
  2. *URLs* — child `…/budget-and-finance/financial-assistance-program/` 200 (74,873 B, read in
     full); parent `…/township-office/budget-and-finance/` 200 (74,033 B). Both checked
     separately. PASS.
  3. *Catchment* — Wilmot ONLY, in the source's words: *"the applicant must have been a resident
     of the municipality for a period of not less than six months"* and *"Only programs offered
     within the Township of Wilmot and by Township-affiliated organizations are eligible."* PASS.
  4. *In-population* — ⚠ WEAK. This is an income-tested recreation-fee credit, **not** a
     disability-keyed benefit. The only disability contact point is that an **ODSP statement is
     accepted as proof of income** in place of a Notice of Assessment. Under the project's
     disability-relevance inclusion rule this is access convenience, not a hook. See "What moved".
  5. *Contact* — read off the page's own Contact Us block: Township of Wilmot Administration
     Complex, 60 Snyder's Road West, Baden ON N3A 1A1 · 519-634-8444 · Toll Free 1-800-469-5576 ·
     **TTY 1-866-620-2994** · F 519-634-5522. All four confirmed verbatim. PASS.
  6. *Current operation* — live income table; page carries the 2026 nav (2026 Municipal Election
     in the same section). PASS.
- **What moved:**
  - **CONFIRMED EXACTLY, digit for digit** — every one of the finder's 24 income-band figures
    (100% band 1p under 22,175 … 6+ under 52,049; taper to 25% at 1p 24,456–25,683,
    4p 48,428–50,851, 6+ 57,388–60,257), the $200 per-participant-per-calendar-year cap, the
    six-month residency rule, the ODSP/OW proof-of-income route, the online portal + hard copy at
    the Wilmot Recreation Complex or Township Administration Complex, the 1-year validity, and
    the full TTY/toll-free contact block. This is the cleanest row in the batch on stated facts.
  - **⚑ MISSING MATERIAL FACT (the correction).** The page states, and the finder's row does not
    carry: *"Funding for this annual program is provided on a **first-come, first-serve** basis
    through the Township's Community Grants Program. **The program is capped at $2,500 per
    annum**."* At the $200 maximum credit that is **at most ~12 participants in the whole
    township per year**. A family told "you may receive up to $200" and not told the pot is
    $2,500 and first-come-first-served has been told the wrong thing about their odds. This must
    be in the row.
  - **⚑ THE TABLE IS IRREGULAR AND MUST BE COPIED, NOT INTERPOLATED.** The finder quoted the
    100% band for all six household sizes but only three of the 25% bands (1 person, 4 persons,
    6+). The intermediate bands do not follow a uniform step — the page reads **3 persons: 100%
    under 37,666 · 75% 37,666–39,546 · 50% 39,546–43,599 · 25% 43,599–45,784**, a 50% band nearly
    twice the width of the 75% band. Anyone reconstructing the missing cells by proportion will
    get 3-person families wrong. The full 6×4 table is on the page and the row should carry it or
    point at it, not paraphrase it.
  - The finder's settlement list (Baden, New Hamburg, New Dundee, St. Agatha, Petersburg,
    Mannheim, Philipsburg, Haysville, Wilmot Centre) is **not on the page** — it is correct as
    geography but it is the finder's gloss, not the source's words. Attribute it as such.
- **Catchment, per municipality:** Wilmot ✓ (all settlements). Kitchener ✗ · Waterloo ✗ ·
  Cambridge ✗ · North Dumfries ✗ · Wellesley ✗ · Woolwich ✗ — residency in Wilmot is required
  and the eligible programme set is Wilmot-run or Wilmot-affiliated only.
- **Dated facts:** none with an expiry. The $2,500 pot is **per calendar year and resets**; write
  it as "capped at $2,500 per annum, first-come first-served", never as "$2,500 remaining".
- **Note on scope:** if the project applies the disability-relevance rule strictly this is
  routing knowledge (a generic low-income subsidy) rather than a Layer 1 row. I am shipping it
  **with the hook stated honestly as ODSP-statement-accepted-as-proof-of-income**, and flagging
  the scope call to the orchestrator rather than silently upgrading the hook.

---

### W006 Kiwanis Transit eligibility, as published by the Township of Wellesley
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — ⚑ **SETTLED, AND THE ROW'S OWN SOURCES COULD NOT HAVE SETTLED IT.** See "What
     moved": the operator's real domain is **`k-transit.com`**, not the `kiwanistransit.ca` a
     guesser reaches, and it is corroborated by a second, independent publisher (Region of
     Waterloo / GRT). PASS, but only after leaving the row's cited sources.
  2. *URLs* — `wellesley.ca/home-property-and-roads/regional-services/` 200 (86,640 B) and
     `wellesley.ca/council-and-administration/accessibility/` 200 (76,802 B). Both loaded and
     read. PASS.
  3. *Catchment* — not stated on either Wellesley page (both say "residents" with no service
     area), but **now settled from two other publishers** — see below. PASS after correction.
  4. *In-population* — PASS, explicitly: *"Physically disabled"*, *"Developmentally disabled"*,
     CNIB registrant, temporary mobility disability, or 65+. Squarely in-population and not
     age-gated upward.
  5. *Contact* — FAIL on the row's own sources (neither Wellesley page publishes a Kiwanis
     phone, address or booking route), **but PASS once the operator's site is reached**: the
     Phase A number **519-669-4533 is confirmed first-party**, with an address and an email.
  6. *Current operation* — the Wellesley pages only evidence that *Wellesley describes*
     Kiwanis. The operator's own site publishes current vehicle and office hours and a live
     Service Alerts section. PASS after correction.
- **What moved:**
  - **The eligibility quote is confirmed word-for-word on both pages**, all five criteria and
    both proof requirements. Nothing moved there.
  - **⚑ THE CLAIMED CORROBORATION IS ONE WITNESS PUBLISHED TWICE.** The finder's own framing —
    "Wellesley publishes it on **two** of its own pages … identically" — is the tell. Two pages of
    one municipal CMS are one publisher, not two authorities. As cited, this row had **zero**
    independent corroboration of Kiwanis Transit as an operating body.
  - **⚑ THE OPERATOR'S DOMAIN IS `k-transit.com`, AND EVERY NAME-GUESS FAILS.** `kiwanistransit.ca`
    resolves (54.236.162.93) but **refuses HTTPS** — `curl` over TLS returns
    `SSL_ERROR_SYSCALL`/connection refused, and `www.kiwanistransit.ca` and `kiwanistransit.com`
    return nothing at all. A finder or a freshness pass probing the obvious domain records this
    agency as dead. It is not: over plain HTTP `kiwanistransit.ca` redirects to
    **`https://www.k-transit.com/`**, which returns **200, 121,284 bytes**. I found the real
    domain by reading the `href` out of the Region's own GRT page, not by guessing — which is the
    method the brief prescribes.
  - **⚑ CATCHMENT NOW HAS TWO INDEPENDENT WITNESSES, NEITHER OF THEM WELLESLEY.**
    - **Region of Waterloo / Grand River Transit**, verbatim on the MobilityPLUS township page:
      *"Kiwanis Transit offers specialized transit service to **Wellesley, Wilmot and Woolwich
      townships**."*
    - **The operator itself**, as its own page title: *"Kiwanis Transit — **Serving Woolwich,
      Wellesley & Wilmot**"*, and *"…accessible transportation for eligible residents of Woolwich,
      Wellesley and Wilmot townships."*
    The finder's three-township catchment was right; it just had no evidence for it. Now it does.
  - **⚑ FIRST-PARTY CONTACT, CONFIRMING PHASE A EXACTLY:** Kiwanis Transit, **13 Industrial Drive,
    Unit #C, Elmira, Ontario** (i.e. the operator is based **in Woolwich**) · **519-669-4533** ·
    **info@k-transit.com**.
  - **⚑ SERVICE HOURS — AND THE ONE FACT THAT DISTINGUISHES THE TWO SPECIALIZED SERVICES.**
    Kiwanis vehicle hours: **Mon–Fri 6:00 a.m.–6:00 p.m., Saturday AND Sunday 7:00 a.m.–5:00
    p.m.** MobilityPLUS (W071, verified in this batch): *"Sunday and statutory holidays: **no
    service on these days**."* **Kiwanis runs Sundays; MobilityPLUS does not.** Neither row
    carried this and it is the difference between getting to church, a Sunday hospital visit or a
    family dinner and not.
  - **⚠ Minor internal inconsistency on the operator's own page:** office hours are published
    twice and disagree on Saturday (*"Saturday 8:00 a.m. - 2:00 p.m."* in one block, *"Sat 9am -
    3pm"* in the footer). Do not ship a Saturday office hour without a call.
  - **Uncarried service:** Kiwanis also runs an **"Elmira Bus"** with its own information and
    schedule pages — a fixed-route service that appears nowhere in this pool.
  - The finder's cross-reference is worth keeping and is *itself* the most useful thing here:
    this is **word-for-word the same five-criterion test as MobilityPLUS North Dumfries**
    (confirmed against W071's GRT page in this same batch), so **eligibility does not
    discriminate between the two bodies — geography does.**
- **Catchment, per municipality:** **Wellesley ✓ · Wilmot ✓ · Woolwich ✓** — now stated by the
  operator and by the Region, not only by Wellesley. Wellesley additionally states, on its own
  page, that GRT *"does not currently have any bus routes in the Township of Wellesley"* — a
  useful confirmed absence at township grain.
  **Kitchener ✗ · Waterloo ✗ · Cambridge ✗ · North Dumfries ✗** — those are MobilityPLUS (W071),
  and MobilityPLUS's township service is North Dumfries only.
- **Dated facts:** none. ⚠ But see W151: Regional Council has approved new GRT township service
  for Wellesley, so the "no GRT routes in Wellesley" line is **true today and dated**; write it
  as "as of the Township's current page, GRT operates no fixed route in Wellesley; new township
  service is approved but not yet launched (see W151)".
- **Phone ledger:** Kiwanis Saturday office hours (the operator's page contradicts itself) →
  `notes/phone_ledger.md`. The booking number and liveness are now settled from the web and do
  **not** need a call.

---

### W136 Kiwanis Transit eligibility, as published by the Township of Wellesley — DUPLICATE
- **VERDICT:** REJECT (duplicate of W006)
- **Six tests:** not re-run; this is the same candidate.
- **What moved:** **W136 is a byte-level duplicate of W006** — same `name`, same `provenance`
  (`01_municipal.md :: Kiwanis Transit eligibility, as published by the Township of Wellesley
  (fills a Phase A gap)`), same two URLs with the same two byte counts, same `medium` confidence,
  same empty fields. The extractor emitted one finder heading twice. This is the instrument error
  the register's own caution warns about ("If a row looks like a duplicate of another row, it may
  be; say so and name the other id").
- **If REJECT:** the evidence is the register itself — `W006` and `W136` are field-identical.
  Fold W136 into W006 and drop it. **No content is lost by rejecting it.**

---

### W011 Woolwich horse-drawn parking spaces (second Old Order Mennonite service instrument)
- **VERDICT:** REJECT (as a Layer 1 row) — retain as area context only
- **Six tests:**
  1. *Entity* — Township of Woolwich. PASS.
  2. *URLs* — `woolwich.ca/pay-buy/parking/` 200 (12,157 chars of text read). PASS.
  3. *Catchment* — Woolwich. PASS.
  4. *In-population* — ⚑ **FAIL, and this is decisive.** A reserved horse-drawn parking space is
     not a service to a person with a disability. The finder's own block says so: *"What it still
     does NOT establish: telephone access, paper-intake necessity, or parochial schooling — those
     remain inference."* There is no disability hook of any kind, at any grain.
  5. *Contact* — n/a.
  6. *Current operation* — the by-law offence list is live. PASS on existence.
- **What moved:** nothing factual — the parking-offence line is real and the page loads. What
  changed is the **disposition**: the finder recorded it as a service-delivery *instrument*, and
  it is not a service at all. It is evidence about a **population**, which is useful when
  deciding whether a row's route needs a paper/in-person alternative — but it is not a row a
  family can be sent to, and it fails test 4 outright.
- **If REJECT:** the evidence is the source's own scope. `woolwich.ca/pay-buy/parking/` is a
  parking-payment and offence page; the cited text is a ticketable-offence list item. Nothing on
  it is keyed to disability, age, income or care need.
- **Carry forward instead:** the *usable* fact is the one the finder proved elsewhere in the same
  block and which several batch-1 rows depend on — **Woolwich, Wellesley and Wilmot publish
  paper/in-person intake routes** (Woolwich PAL, the Woolwich rec subsidy, Wilmot's hard-copy
  application at two named counters — confirmed by me on W001). That belongs in the *route* field
  of those rows, not in a row of its own.

---
### W016 Sunblast & Imagination Station — City of Cambridge adapted summer camp
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Cambridge, a lower-tier municipality of Waterloo Region. PASS.
  2. *URLs* — `cambridge.ca/resident-services/equity-accessibility/support-accommodations/` 200
     (96,739 B, read in full). The CORAL deep link returns 200 (59,513 B) but is an ActiveNet SPA
     shell — it is a **route pointer, not evidence**; nothing about the camp can be read from it
     without JS. Say so in the row rather than citing it as a loaded source.
  3. *Catchment* — Cambridge. The page does not state a residency rule; City recreation is
     open-registration with Cambridge programming. Do not assert a residency restriction.
  4. *In-population* — PASS, verbatim: *"An inclusive summer day camp for children ages 4–12 with
     exceptionalities"*, under *"we offer adapted programs for children with disabilities."*
  5. *Contact* — `inclusion@cambridge.ca`. ⚠ **The page also prints it once as
     `inclusion@cambrdge.ca`** (missing the "i") in Step 1 of the registration guide. Carry the
     correct address and do not copy the page's typo.
  6. *Current operation* — the page is structurally current, but its own worked example still
     reads *"Inclusion Support – Summer Camp **2025** Week 1 (June 30 - July 4)"*. Maintained, with
     stale fragments. MEDIUM.
- **What moved:**
  - **⚑ THE BIGGEST MISS IN THIS ROW IS A GATE, NOT A DETAIL.** The page states, above all the
    programme descriptions and applying to them: *"**Participants must be program ready**, meaning
    they can follow staff direction, engage safely in a group setting, and **participate in at
    least 50 percent of program activities** with support if needed."* The finder's row carries no
    eligibility condition at all. A family whose child cannot meet that test will be refused, and
    the row as written would have told them to go anyway. This must be in the row.
  - **Operational detail the finder did not have:** *"Programs run daily from **9 a.m. to 3 p.m.**
    and are led by trained inclusion facilitators with a **reduced staff-to-camper ratio of
    1:4**."* The finder claimed "reduced staff ratio" without the number; the number is published.
  - **The `route` field is EMPTY in the register and the route is fully published.** Verbatim
    four steps: fill out the *Leisure Buddy Application & Child Participant Information* form to
    create an inclusion portfolio → search CORAL for *Sunblast/Imagination Station Camps* →
    select the week(s) → enrol the participant. Note the trap: for the *generic* camps you must
    register in the **inclusion-support barcode, not the camp itself**; for Sunblast you register
    **in the camp**. Two different rules on one page.
  - **Fee: still not settled, and I am saying so rather than rounding.** The City page prices
    nothing. What the page does establish is that Sunblast is a **paid registered camp** (fees are
    in CORAL; separately, *"If a kinder or specialty camp with additional fees is selected, those
    fees must be paid prior to the first day of camp"*), and that **inclusion support itself is
    free** — *"Inclusion support is provided by City of Cambridge Inclusion Facilitators at no
    additional cost."* The finder's `medium on fee` self-note was accurate. → phone ledger.
  - **Sibling adapted programmes on the same page that the batch does not carry anywhere** —
    *Adaptive Sport Fundamentals* (ages 6–12 and 13–20) and *Adapted Leisure Swim* (children,
    youth **and adults**, sensory-friendly: no music, whistles only in emergencies). The
    Adapted Leisure Swim is the only adult-facing one and it is the one an adult with a
    developmental disability can actually use.
- **Catchment, per municipality:** Cambridge ✓ (city-run, city facilities). Kitchener / Waterloo /
  North Dumfries / Wellesley / Wilmot / Woolwich — not served by this programme; note that the
  **PAL card (W031) IS honoured by Cambridge municipal aquatics/arenas/leisure**, which is the
  cross-city fact a family needs.
- **Dated facts:** the camp is seasonal (summer) and recurring. Write it as "runs each summer,
  weekly sessions registered in CORAL", never with a specific 2026 week list. The page's own
  "Summer Camp 2025" example is stale and must not be copied forward.
- **Phone ledger:** Sunblast/Imagination Station weekly fee → `notes/phone_ledger.md`.

---

### W021 Program Ready Form + Participant Information Form (City intake instruments)
- **VERDICT:** EDIT — fold into W016 / the Cambridge inclusion rows; do not ship as a row
- **Six tests:**
  1. *Entity* — City of Cambridge. PASS.
  2. *URLs* — all three re-checked independently and all live, byte counts matching the finder
     exactly: `form.cambridge.ca/Community-Services/Program-Ready-Checklist` 200 (92,941 B) ·
     `…/Participant-Information-Form` 200 (273,615 B) · `…/Leisure-Buddy` 104,530 B. PASS.
  3. *Catchment* — Cambridge. PASS.
  4. *In-population* — ⚑ **N/A, and that is the point.** These are **forms**, not a service. A
     family cannot be "sent to" an intake instrument; they are sent to a programme whose route
     runs through one. Test 4 cannot be satisfied because there is no service to match.
  5. *Contact* — via `/resident-services/equity-accessibility/accessibility-applications/`. PASS.
  6. *Current operation* — live forms with substantial bodies. PASS.
- **What moved:**
  - **The disposition.** The finder's own confidence note is *"high (all three form URLs returned
    200 with substantial bodies)"* — i.e. the confidence is about **liveness**, not about this
    being a row. Read against the parent page, these three forms are **steps 1 and 2 of the
    Cambridge inclusion registration guide**, and they belong in the `route` field of W016 and of
    the Leisure Buddy / camps rows. Shipping them separately gives a family a form with no
    programme attached.
  - **⚑ NAMING CORRECTION.** There is no "Program Ready Form". The URL is
    `Program-Ready-Checklist` and "**program ready**" is an **eligibility criterion** stated on the
    parent page (*"Participants must be program ready, meaning they can follow staff direction…"*),
    not the name of a form a family fills in. The register's row name would send a searcher after
    a document that does not exist under that name.
  - **The third form is the load-bearing one and the row's name omits it**: the **Leisure Buddy
    Application & Child Participant Information** form is what the parent page actually instructs
    families to complete first, for *both* Leisure Buddy and Sunblast.
- **Catchment, per municipality:** Cambridge only.
- **Dated facts:** none.

---

### W026 City of Cambridge Multi-Year Accessibility Plan 2024–2028 + 2024-2025 status report
- **VERDICT:** REJECT (as a Layer 1 row) — retain as a currency artifact
- **Six tests:**
  1. *Entity* — City of Cambridge. PASS.
  2. *URLs* — plan PDF `cambridge.ca/media/dsdp5mit/…-2024-2028multi-year-accessibility-plan-remediated.pdf`
     **200, 11,436,970 bytes** (an 11 MB PDF — worth flagging for anyone on a metered connection).
     Status report `.docx` on the GovStack CDN **200, 45,678 bytes**. ⚠ The pre-rebuild path the
     finder found inside the `src=` query string —
     `cambridge.ca/en/learn-about/resources/MYAP-2024-2025-Progress-Report.docx` — **404s**, as
     expected; it is an artifact of the CMS migration, not a live alternate. PASS on the two real
     URLs, and the 404 is worth recording so nobody repoints to it.
  3. *Catchment* — Cambridge. PASS.
  4. *In-population* — ⚑ **FAIL.** An AODA multi-year accessibility plan is a **statutory
     compliance document about the municipality's own obligations**. It is not a service, has no
     eligibility, no intake and no contact route for a family. There is nothing here to send
     anyone to.
  5. *Contact* — none published as an intake route.
  6. *Current operation* — PASS, and this is the row's real value: a **2024-2025 progress report
     against a 2024–2028 plan** proves Cambridge's accessibility function is actively reporting.
- **What moved:** nothing factual — both documents are live and dated as the finder described,
  and the finder's own note (*"I did not extract the PDFs' full contents"*) is honest. What
  changed is the **disposition**: the finder filed it as a candidate; it is **evidence**, and it
  is exactly the kind of dated first-party artifact test 6 asks for on the *other* Cambridge rows
  (W016, W021). Attach it there as the currency evidence and do not author a row.
- **If REJECT:** the evidence is the documents' own scope. Neither is addressed to residents
  seeking a service; both are addressed to the City's AODA compliance obligation.
- **Dated facts:** the plan runs **2024–2028** and the latest status report covers **2024-2025**.
  Both read true today and will keep reading true; do not write "current plan" without the years.

---
### W031 Personal Assistance for Leisure (PAL) card — City of Kitchener
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Kitchener. PASS.
  2. *URLs* — child `…/accessibility-and-inclusion/personal-assistance-for-leisure-activities-pal/`
     200 (91,557 B) and parent `…/recreation-and-sports/accessibility-and-inclusion/` 200
     (79,159 B), each checked on its own. `form.kitchener.ca/CSD/NPS/PAL-Card-Application` 200
     (95,147 B). `access2card.ca` 200. PASS.
  3. *Catchment* — ⚑ **THE FINDER UNDER-ANSWERED THIS AND THE PAGE ANSWERS IT PRECISELY.** See
     below; the page publishes the honouring municipalities one by one.
  4. *In-population* — PASS, verbatim: *"is 4 years of age or older; has a disability that has
     lasted longer than six months; has a disability that cannot be eliminated by the use of a
     technical aid, such as eyeglasses."* No upper age bound. Temporary PAL cards exist.
  5. *Contact* — ⚠ **the PAL page itself publishes NO phone number.** The finder was honest about
     this ("the nearest staffed number… from the inclusion support page"), and the row must
     inherit that honesty: the published routes are the online form and in-person at any Kitchener
     community centre, pool or City Hall. PASS-with-caveat.
  6. *Current operation* — live partner accordion naming current venues; the application form
     resolves. PASS.
- **What moved:**
  - **Every quoted eligibility, attendant and reference rule is confirmed word-for-word**,
    including the MobilityPLUS shortcut (*"you may include your MobilityPLUS ID number… You won't
    need to provide references"*), the "We will contact both references" line, the four accepted
    reference types, the 15-year-old attendant minimum, and "card is mailed on approval."
  - **⚑ THE EXCLUSION THAT WILL HIT THIS PROJECT'S USER, AND THE ROW DOES NOT CARRY IT.**
    Verbatim: *"Where program or facility policies require adult supervision of a child PAL card
    holder, the PAL card will not be accepted, and the adult participating with the child with a
    disability will be required to pay the admission/fee. For example: A child who is too young to
    swim alone at a family swim."* The finder's row says *"In most cases, there is no extra cost
    for the assistant"* and stops. **A parent taking a young disabled child swimming is precisely
    the case where the card does not work**, and that is the commonest use a caregiver will try.
  - **Second exclusion, also uncarried:** *"The PAL card is not accepted for ticketed events held
    at municipal facilities that are operated by external organizations, businesses or
    promoters"* — Kitchener Rangers games and concerts at the Aud are named as examples.
  - **⚑ AND THE CINEPLEX EXCLUSION.** Verbatim: *"Cineplex Entertainment Theatres (Galaxy,
    Cineplex Odeon, Famous Players and Silver City) **do not participate in the PAL program**.
    However, they do participate in the Access 2 Entertainment Program."* The finder listed
    `access2card.ca` as a bare link with no explanation; the *reason* it is on the page is that
    PAL fails at the cinema and Access 2 is the substitute. That relationship is the useful fact.
- **Catchment, per municipality — the page publishes this and it is NOT region-uniform:**
  - **Kitchener ✓** and **City of Waterloo ✓** — municipal pools, arenas, community centres,
    and the Doon / Rockway / Grey Silo golf courses.
  - **Cambridge ✓** — municipal aquatics, arenas, direct leisure programs, arts/culture/events.
  - **Wilmot ✓ — but only at the Wilmot Recreation Complex, and only swimming and skating.**
  - **Woolwich ✓ — but only at the Woolwich Memorial Centre.**
  - **North Dumfries ✗ · Wellesley ✗ — neither appears anywhere on the partner list.**
  - Beyond the region: **Guelph ✓, including Guelph Transit.**
  The finder's "accepted at programs across Waterloo and Wellington Region" is true and useless;
  the per-municipality list is what a family in Ayr or Wellesley needs, and the answer for them
  is **no municipal acceptance in their own township**.
- **Dated facts:** none with an expiry. Partner lists change — cite the accordion, do not freeze it.

---

### W036 Life Made Accessible / NAAW AccessAbility Tradeshow & Conference
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **the row as written is already out of date**
- **Six tests:**
  1. *Entity* — a standing committee of 12 named bodies, co-chaired by the City of Kitchener and
     published on the City's own domain. PASS.
  2. *URLs* — `kitchener.ca/…/life-made-accessible/` 200 (91,596 B, read in full). ⚠ the register
     records this page as **91,557 bytes — which is the byte count of the PAL page (W031)**, i.e.
     the finder copy-pasted the neighbouring row's figure. `ilwr.ca/accessibility-tradeshow/`
     200 (106,159 B) — the finder marked this "not independently fetched"; **I fetched it, it is
     live.** PASS.
  3. *Catchment* — Waterloo Region. The committee spans all three cities plus the Region; the
     event is held in Kitchener. Townships are not separately addressed.
  4. *In-population* — PASS: *"products and services that support people with disabilities, their
     families, and extended networks."* Explicitly family- and caregiver-facing.
  5. *Contact* — none published; the committee members are named instead. The finder said this
     and it is correct. THIN.
  6. *Current operation* — PASS for the committee; see the dated-fact problem for the event.
- **What moved:**
  - **⚑ THE DATED FACT IS ALREADY IN THE PAST AND THE ROW STATES IT AS FUTURE.** The row's
    currency evidence reads *"Dated 2026 program — NAAW May 31–June 6 2026; tradeshow June 1
    (11 a.m.–7 p.m.) and June 2 (9 a.m.–4 p.m.) 2026."* **Today is 2026-08-22. That event happened
    eleven weeks ago.** The City page still opens with *"Join us for this year's two-day
    AccessAbility Tradeshow and Conference"* — **the page itself is the stale source**, which is
    exactly the trap test 6 warns about ("a carried agency's own live page can itself be the stale
    source"). Shipping this row unchanged sends a family to a tradeshow that is over.
  - **THE PHRASING THAT SURVIVES ITS DATE IS ON THE PAGE AND THE FINDER DID NOT QUOTE IT:**
    *"National AccessAbility Week takes place **every year, starting on the last Sunday in May**."*
    That is the durable, recurrence-defining fact. Write the row as: *an annual free two-day
    accessibility tradeshow and conference held during National AccessAbility Week, which begins
    each year on the last Sunday in May; the 2026 edition ran 1–2 June 2026 at the Ken Seiling
    Waterloo Region Museum and has already taken place; dates for the next edition are published
    on the City of Kitchener page.*
  - **⚑ ORGANISATION-NAME ERROR, INHERITED FROM THE SOURCE.** Both the City page and the register
    write **"Exten*t*-A-Family Waterloo Region"**. The organisation is **Extend-A-Family Waterloo
    Region** — confirmed in this same batch at `eafwr.on.ca` (W106). Carrying the City's typo
    makes the body unsearchable. Fix it in our row and do not "correct" it back to the source.
  - **Confirmed unchanged:** *"Cost: FREE"*, the venue and address, the 50+ vendors / TFH Sensory
    Room / free Mobility Clinic / product testing list, workshop registration being required, and
    the full 12-member committee roster. The 2026 session list is confirmed verbatim, including
    Independent Living Waterloo Region on *"Direct Funding: Self Managed Attendant Services"*.
- **Catchment, per municipality:** all seven can attend (free, open, one venue in Kitchener), but
  **the venue is in Kitchener and no transport help is published** — for North Dumfries,
  Wellesley, Wilmot and Woolwich residents that is a real barrier, and Wellesley/North Dumfries
  have no GRT fixed route at all (W006, W151).
- **Dated facts:** NAAW 2026 = 31 May – 6 June 2026 (**past**); tradeshow 1–2 June 2026 (**past**);
  recurrence rule = last Sunday in May, annually (**durable**). Ship the recurrence rule; date the
  2026 edition in the past tense.

---

### W041 Vote at Home — City of Waterloo 2026 municipal election
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Waterloo Clerk's office. The page is the statutory **2026 Election
     Accessibility Plan** required by s.12.1 of the *Municipal Elections Act, 1996*, and it quotes
     s.12(3) and s.12.1(2) on the page. As strong as test 1 gets. PASS.
  2. *URLs* — `waterloo.ca/council-and-committees/municipal-elections/election-accessibility-support/`
     200 (96,806 B, read in full) · the 2026 Election Accessibility Plan PDF on the GovStack CDN
     `media-002-ca.cdn.govstack.com/waterloo-013-ca/media/uawbuf2g/election-accessibility-plan-2026.pdf`
     200 (271,131 B). Both checked separately. PASS.
  3. *Catchment* — City of Waterloo only. Every other municipality in the region runs its own
     election and its own accessibility plan; **do not generalise this to the Region.**
  4. *In-population* — PASS, verbatim: *"eligible electors in Waterloo who cannot attend a voting
     location without unreasonable difficulty due to illness, injury, or disability, or restricted
     mobility. **Caregivers who live at the same address and provide care, assistance, or support
     to another person are also eligible.**"* Confirmed word-for-word. 18+ (elector).
  5. *Contact* — 519-747-8704 · elections@waterloo.ca. ⚠ **Read the label:** on the page that pair
     is published under *"Get accessibility support — If you need help voting, require an
     accommodation or would like information in an alternative format"*, i.e. it is the general
     accessibility line. See the route correction below.
  6. *Current operation* — PASS, strongly: a statutory plan for a named, imminent election.
- **What moved:**
  - **⚑ THE ROW'S ROUTE IS WRONG FOR TODAY, AND THE PAGE SAYS SO.** The finder's `route` is
    *"contact the elections team at 519-747-8704 or email elections@waterloo.ca."* The page's own
    Vote at Home section says: *"**Requests for Vote at Home appointments will be made available
    once voter notification cards are mailed out at the end of September.** Check back here at
    that time for more information on how to request an appointment."* **As of 2026-08-22 the
    request channel does not exist yet.** A caregiver who calls today cannot book.
  - **⚑ THE OPERATIVE DATES ARE PUBLISHED AND THE ROW CARRIES NONE OF THEM.** Verbatim:
    appointments will be available on **Thursday 8 October, Friday 9 October, Tuesday 13 October,
    Wednesday 14 October and Thursday 15 October**; and *"**Appointments are limited and must be
    requested by October 13, 2026.** Appointment times will be scheduled based on availability."*
    "Limited" plus a hard request deadline is the whole usable content of this row and it was
    missing.
  - **Also uncarried, and useful:** on voting day the City establishes **six "super vote"
    locations** where any eligible Waterloo elector may attend; the **Waterloo Memorial Recreation
    Centre** is the accessibility hub (audio ballot marking device supporting sip-and-puff,
    adaptive switches and paddles; ASL and multilingual interpretation; available during advance
    voting and on Voting Day); **voting locations are placed in retirement homes and select
    independent living residences**; and vote tabulators handle voters who attend the wrong
    location within their ward.
  - **The page does not state the voting-day date** — do not infer one into the row.
- **Catchment, per municipality:** City of Waterloo ✓ only. Kitchener · Cambridge · North Dumfries
  · Wellesley · Wilmot · Woolwich ✗ — each runs its own election; **the caregiver-eligibility
  clause is a City of Waterloo policy choice and must not be asserted for any of them.**
- **Dated facts (all must read true in both windows — today is 2026-08-22, all of these are still
  in the future):**
  - Requests open **end of September 2026**, when voter notification cards are mailed → write
    "opens at the end of September 2026", never "open now".
  - Request deadline **13 October 2026** → "must be requested by 13 October 2026", never "closed".
  - Appointment days **8, 9, 13, 14, 15 October 2026**.
  - The programme is **election-cycle only**. The finder's note is right and belongs in the row:
    after the 2026 municipal election it is dormant until the next regular election. Write it as
    "available for the 2026 municipal election", not as a standing service.

---
### W046 Ontario Renovates Program (Region of Waterloo)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Regional Municipality of Waterloo, Housing Division; programme is a component of
     the federal/provincial **Ontario Priorities Housing Initiative (OPHI)**, stated on both the
     web page and the fact sheet. PASS.
  2. *URLs* — parent `…/employment-and-financial-supports/financial-support-for-renters-and-homeowners/`
     200 (223,704 B) · child `…/funding-for-home-repairs/` 200 (19,257 chars text, read in full) ·
     fact sheet PDF `…/media/z4lmvbaj/…-or_ontario_renovates_-_fact_sheet.pdf` 200 (293,142 B,
     **7 pages, extracted and read**) · application form PDF `…/media/5ipavyaj/…` 200 (361,070 B).
     Every one checked separately. PASS.
  3. *Catchment* — all seven municipalities, verbatim: *"Own a home in Waterloo Region as your
     sole and principal residence."* PASS, and genuinely region-uniform (a homeownership test,
     not a place-of-service test).
  4. *In-population* — PASS, verbatim: *"funds to do home repairs and **home modifications for
     persons with disabilities**"*, with an explicit social-assistance bypass on the income test
     and a CRA disability-tax-credit deduction. No age gate at all.
  5. *Contact* — **519-575-4821** (fact sheet, labelled as the Ontario Renovates line) vs
     **519-575-4400** (web page, labelled as the general Region number and *also* as the
     emergency-repair number). Two different numbers with two different labels; both correct,
     and the row must keep them apart. `OntarioRenovates@regionofwaterloo.ca` · fax 519-575-4026.
     PASS.
  6. *Current operation* — the strongest artifact in the batch: the fact sheet's own header reads
     **"Document Number: 4195350 Version: 3 / 2026-05-22"**, with a 2026 income table and 2026
     programme dates. PASS.
- **What moved:**
  - **⚑ THE HEADLINE DOLLAR FIGURE IS NOT SAFE AS THE FINDER WROTE IT, AND THIS IS THE MOST
    CONSEQUENTIAL CHANGE IN THE ROW. Both sides quoted:**
    - **Finder / register:** *"A forgivable loan of up to $25,000 for home repairs **and a further
      up to $25,000 for accessibility modifications for a person with a disability** — so up to
      ~$50,000 on one dwelling."*
    - **The Region's web page, verbatim:** *"You may qualify for up to **$25,000** in forgivable
      loans to keep your home in good repair **or** install accessibility features."*
    - **The fact sheet, verbatim:** *"There is a maximum of $25,000 per dwelling for homeowner
      repairs as a fully forgivable loan **and/or** up to $25,000 for eligible accessibility
      modifications for persons with disabilities (PLEASE NOTE: the maximum funding limits may be
      subject to change)."*
    The fact sheet's own worked examples then treat **$25,000 as "the current maximum"** (the RRAP
    deduction example: *"$25,000 current maximum - $10,000 RRAP = $15,000"*) and describe a
    $26,000 project as already requiring a mortgage on title. **The two first-party sources
    disagree on the ceiling and the "~$50,000" figure is the finder's arithmetic, not anyone's
    published number.** Ship the two quotes and the phone number; do not ship $50,000.
  - **⚑ THE FORGIVENESS IS NOT ALL-OR-NOTHING AND THE ROW IMPLIES IT IS.** Finder: *"Forgivable
    period 10 years; nothing repayable if the owner stays and does not default."* True but
    incomplete — the fact sheet publishes a **10%-per-year depreciation schedule** with a worked
    example: a $26,000 loan, house sold in year 6, 60% depreciated, **$10,400 repayable**. A family
    weighing a move inside ten years needs the schedule, not the headline.
  - **⚑ THE DOCUMENTATION BURDEN IS THE REAL BARRIER AND IT IS ABSENT FROM THE ROW.** The fact
    sheet requires, for **each household member 16 or older**, a **Bank Verification form
    completed and signed by the bank/trust company/credit union**, and an **Employment
    Verification Form signed by the employer**; plus status-in-Canada documents and proof of age
    for every member; plus — if the project will exceed $25,000 — **a letter from the existing
    mortgage lender confirming it permits a second mortgage in favour of the Region**. And:
    *"ALL of these documents must be received in order for your application to be processed."*
    For a disabled homeowner this is the step that stops the application.
  - **The deadline contradiction is REAL and I confirm all three dates independently** — web page
    *"apply before December 1"*; fact sheet p1 *"apply before **November 15, 2026** and have a
    signed agreement by December 15, 2026"*; fact sheet p2 *"Deadline to submit application is
    **December 1, 2026**."* The finder flagged it correctly. Ship the earliest (15 November 2026)
    as the operating deadline and name the conflict.
  - **Confirmed exactly:** the full 2026 income table (7 figures), the OW/ODSP sole-source bypass,
    the CRA line 316/318 deduction, the $600,000 home-value cap, the $5,000 non-repayable grant
    portion **inside** the accessibility maximum, promissory note ≤$25k / mortgage >$25k, the
    death-of-owner default clause, the eligible-work and ineligible-work lists, mould remediation,
    the 120-day start rule, and the three drop-off offices. Nothing in that set moved.
  - **Address discrepancy remains unresolved**: the web page gives Cambridge as **150 Main St.,
    N1R 6R1**; Phase A recorded the Cambridge Welcome Space as 150 Main St., **N1R 6P9**. The
    Help Paying Rent page (W051) also says 150 Main Street, Cambridge without a postal code.
    Flagged, not settled.
- **Catchment, per municipality:** Kitchener ✓ · Waterloo ✓ · Cambridge ✓ · North Dumfries ✓ ·
  Wellesley ✓ · Wilmot ✓ · Woolwich ✓ — the test is home ownership in Waterloo Region and nothing
  in either source narrows it. The three drop-off counters are in Kitchener, Cambridge and
  Waterloo only, so township applicants mail, email or fax.
- **Dated facts (today is 2026-08-22 — the 2026 intake is OPEN, not closed):**
  - *"funding for 2026 will be available starting **after April 1, 2026** once confirmed by the
    province"* → already true; write "2026 funding is confirmed and flowing" only if that is
    checked, otherwise quote the conditional.
  - **Apply before 15 November 2026** (fact sheet p1) / **1 December 2026** (page + fact sheet p2);
    signed agreement by **15 December 2026**. Write as "the 2026 intake closes in mid-November to
    early December 2026 — sources conflict; call 519-575-4821 to confirm", never as a past date.
  - *"placed on the O.R. List on a **first come first serve** basis"* + *"A limited amount of
    funding is available each year"* — durable, and it is what makes the deadline matter.
- **Phone ledger:** which deadline governs (15 Nov vs 1 Dec 2026); whether repairs and accessibility
  maxima stack to $50,000 or share one $25,000 ceiling → `notes/phone_ledger.md`. **The second
  question is the one that decides whether this row is honest.**

---

### W051 Emergency rent assistance / eviction prevention (Region of Waterloo)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Region of Waterloo (CMSM) plus the named delivery partner Starling Community
     Services. PASS.
  2. *URLs* — the register carries only a truncated fragment (`…/help-paying-rent/`). Resolved and
     checked: `https://www.regionofwaterloo.ca/programs-and-services/employment-and-financial-supports/financial-support-for-renters-and-homeowners/help-paying-rent/`
     200 (19,212 chars, read in full); parent 200. **The row must carry the full URL** — a
     fragment is not a typed URL and cannot be link-checked.
  3. *Catchment* — *"You live in Waterloo Region"*, all seven municipalities. PASS.
  4. *In-population* — ⚠ the finder is right and honest: **there is no disability hook in the
     eligibility**. The disability relevance is entirely in the route (*"Ontario Works and
     Ontario Disability Support Program recipients should contact their caseworker"*). Under the
     project's inclusion rule this is **routing knowledge with an ODSP hook**, not a
     disability-keyed benefit — ship it as the ODSP-recipient eviction route, not as a disability
     programme.
  5. *Contact* — three doors, three numbers, each with its own label, all confirmed on the page:
     **Ontario Works Intake 519-883-2100 Option 1** · **Region of Waterloo Welcome Spaces
     519-575-4400** · **Starling Housing Services 519-749-2450**. PASS.
  6. *Current operation* — live Region service page; Starling's own site had `lastmod` of the day
     before this check (W091). PASS.
- **What moved:**
  - **⚑ THE MAGIC PHRASE IS ATTACHED TO THE WRONG DOOR IN THE ROW. Both sides quoted:**
    - **Finder / register:** *"call **Ontario Works Intake 519-883-2100, Option 1**, and **'ask to
      be assessed for emergency rent assistance'** (the page says to use that phrase)."*
    - **The page:** the instruction *"Please ask to be assessed for emergency rent assistance when
      you call or visit"* is published **at the end of the Welcome Spaces paragraph**
      (519-575-4400, three named addresses) — not on the OW Intake line. It is advice for the
      **Welcome Space** door.
    The safe correction is to carry it as advice for **both** doors and to attribute it to the
    Welcome Space paragraph where it actually appears. Getting this wrong is small; getting the
    door wrong is what makes a family bounce.
  - **⚑ AN ENTIRE THIRD DOOR IS MISSING FROM THE ROW.** The **Region of Waterloo Welcome Spaces**,
    **519-575-4400**, at **150 Main Street, Cambridge · 20 Weber Street East, Kitchener ·
    99 Regina Street South, Waterloo** — the page's own answer to *"Help applying"*. For someone
    who cannot navigate a phone queue this is the door that works, and it was not carried.
  - **Starling's two offices are published and uncarried in the row**: **35 Dickson Street,
    Cambridge** and **41 Weber Street West, Kitchener**, 519-749-2450.
  - **The sequencing rule matters and is uncarried:** a Housing Advisor helps *"once Ontario Works
    eligibility is determined"* — so Starling is **second**, not an alternative first door.
  - **Confirmed exactly:** the four-part eligibility quote including *"You are 16 years of age or
    older"* and *"Your rent is sustainable for you over the long term"* — that last clause is a
    real screen-out and deserves to be quoted in the row, not summarised.
  - The trigger is named on the page and is the thing a family arrives with: an **N4: Notice to
    Evict for Non-Payment of Rent**. Carry the form name.
- **Catchment, per municipality:** all seven ✓ for eligibility. **But the three Welcome Spaces and
  both Starling offices are in Kitchener, Waterloo and Cambridge only** — a North Dumfries,
  Wellesley, Wilmot or Woolwich household has no in-township counter and must use the phone or
  the online Emergency Assistance application. State that rather than "region-wide".
- **Dated facts:** none.

---

### W056 Sunnyside Supported Living (Region of Waterloo)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Region of Waterloo, Sunnyside campus, Kitchener. PASS.
  2. *URLs* — ⚑ **the register's URL fragment does not resolve.** The row carries
     `…/community-programs-for-older-adults/sunnyside-supportive-living/`; reconstructed under
     `/programs-and-services/` that path **404s**. The live URL, found in the Region's own
     `sitemap.xml`, is
     `https://www.regionofwaterloo.ca/programs-and-services/**seniors-and-long-term-care**/community-programs-for-older-adults/sunnyside-supportive-living/`
     — 200, read in full. The missing path segment is the one that matters.
  3. *Catchment* — the building is in the **Stanley Park area of Kitchener**; eligibility runs
     through **Waterloo Region Housing** RGI, which is region-wide. So: region-wide eligibility,
     single Kitchener location. The register carries no catchment field at all.
  4. *In-population* — PASS **but narrowly, and the finder found the right clause**: *"Are at
     least **60 years old, or 55 if you are receiving services for mental health**."* Against this
     project's ≤65 population that means **only 55–65 on the mental-health route, and 60–65
     otherwise**. ⚠ This is also a live example of the brief's warning: the row sits under a
     `/seniors-and-long-term-care/` URL and is nonetheless partly in scope.
  5. *Contact* — two numbers, two labels, both confirmed: **Ontario Health @Home 519-310-2222**
     (labelled *"To apply to live in Sunnyside Supported Living"*) and **519-893-8494 ext. 6057**
     (labelled *"To find out more about the **services offered**"*). The finder kept these apart
     correctly — that is the label-reading test passed.
  6. *Current operation* — live Region page carrying the current "Ontario Health @Home (formerly
     Home and Community Care Support Services)" naming. PASS.
- **What moved:**
  - **⚑ THE 24-HOUR SUPPORT CLAIM IS AN INFERENCE, NOT A PUBLISHED FACT. Both sides quoted:**
    - **Finder / register:** *"a 30-unit one- and two-bedroom apartment building on the Sunnyside
      campus … with **24-hour on-site support available**."*
    - **The page:** 24-hour support appears **only inside the eligibility test** — *"You may be
      eligible to live in Supported Living if you … **need** help with personal care, laundry,
      meal preparation, medication reminders, housekeeping **or need 24-hour on-site support to be
      available**."* The published **Services** list is: personal care, housekeeping, medication
      reminders, **security checks**, preparing light meals, hot lunches, social activities,
      access to Sunnyside Wellness Centre. It does **not** say 24-hour on-site staffing is
      provided. A family choosing this over long-term care on the strength of "24-hour support"
      would be choosing on our sentence, not the Region's.
  - **⚑ THE NAME IS PUBLISHED TWO WAYS ON ONE PAGE.** The URL and page title say **"Sunnyside
    Supportive Living"**; every sentence of the body says **"Sunnyside Supported Living"**. Carry
    both or the row is unfindable from half the searches.
  - **The two-door application is confirmed exactly** — Ontario Health @Home 519-310-2222 determine
    eligibility for the supports, **and** you must separately apply to Waterloo Region Housing to
    have rent lowered. The finder's *"Missing either door fails"* is the right framing and should
    stay in the row verbatim.
  - **Uncarried and material:** *"Supported Living offers housing for **low-income** older
    adults"* — there is an income gate on top of the age and care-need gates, operating through
    RGI eligibility.
  - **Confirmed exactly:** 30 units, one- and two-bedroom, Stanley Park, on the Sunnyside campus
    with the Wellness Centre steps away, rent up to 30% of monthly earnings, and *"cable,
    telephone and the **emergency pendant system** are extra"*.
  - The body name is **Waterloo Region Housing** (the page also writes "Waterloo Regional Housing"
    once). Use the former.
- **Catchment, per municipality:** eligibility region-wide (all seven) via Waterloo Region Housing;
  **the only building is in Kitchener**, so accepting a unit means moving to Kitchener. For a
  Wellesley, Wilmot, Woolwich or North Dumfries family that is the fact, not "available in
  Waterloo Region".
- **Dated facts:** none.

---
### W061 EarlyON Child and Family Centres — Waterloo Region (YMCA of Three Rivers as lead)
- **VERDICT:** SHIP-WITH-CORRECTION (and see W146 — this row is the shell, W146 is the substance)
- **Six tests:**
  1. *Entity* — Region of Waterloo (CMSM) as funder/host; **YMCA of Three Rivers** as lead
     delivery agent; **Anishnabeg Outreach** operating the Indigenous-led centre. All three named
     on the Region's own page. PASS.
  2. *URLs* — `regionofwaterloo.ca/programs-and-services/children-and-youth/earlyon-child-and-family-centres/`
     200 (220,019 B, read in full); `earlyyearsinfo.ca/waterloo/on-site-services/` 200. PASS.
  3. *Catchment* — Waterloo Region. Site-level coverage is per-municipality and is **wrong in the
     pool** — see W184, which I confirm.
  4. *In-population* — ⚑ **FAIL on this page alone, and the row must say so.** The Region's
     EarlyON page contains **no disability hook of any kind**. It is a universal 0–6 drop-in
     service: play-based learning, advice from early childhood professionals, referral, and
     connection with other families. The register's rationale claims *"with a disability-relevant
     clinical layer"* — **that layer is not on this page.** It is on `earlyyearsinfo.ca`, and it is
     W146. Per the brief's rule a universal service is not an absence and is often exactly what a
     family needs — but the row must not import W146's hook into W061's citation.
  5. *Contact* — ⚠ the Region's page publishes **no phone number at all**. The finder's contact
     (**519-741-8585 ext. 3001**, `earlyyearsinfo@ymcathreerivers.org`) comes from the YMCA's
     `earlyyearsinfo.ca`, which the row's `urls` field does not fully cite. Cite the source you
     took the number from.
  6. *Current operation* — `earlyyearsinfo.ca` `modified` **2026-08-18**; the KEyON register
     (W184) returns 14 active Waterloo sites. PASS, strongly.
- **What moved:**
  - **Confirmed verbatim:** *"free drop-in programs for children from birth to age six, as well as
    the adults who care for them"*; *"**The YMCA of Three Rivers leads the delivery of EarlyONs in
    Waterloo Region. Anishnabeg Outreach operates the Indigenous-led Child and Family Centre.**"*
  - **⚑ THE REGION SAYS "CENTRE", SINGULAR — AND W184's EVIDENCE SAYS THAT IS PROBABLY WRONG.**
    The KEyON register shows **two** sites carrying Anishnabeg Outreach's phone (519) 208-5333:
    the named Anishnabeg Outreach centre and **EarlyON at Kingsdale Community Centre**. I confirm
    the phone match below (W184) and, like the finder, **record it as strong evidence and not as
    fact**. What ships is the Region's own singular wording, with the discrepancy flagged.
  - **The four listed activities are the whole of what this page offers a family** — play-based
    learning, advice from early childhood professionals, finding out about other services,
    connecting with other families. Anything richer belongs to W146.
  - **This row and W146 and W184 are three views of one service.** They should be **one row plus
    a site list**, not three candidates. Say so to the orchestrator rather than shipping three.
- **Catchment, per municipality:** all seven have at least one site — **but the count is wrong in
  the pool**: Woolwich has **three** (Elmira, Breslau, **St. Jacobs**), not two. See W184.
- **Dated facts:** none. "Free" and "birth to six" are durable.

---

### W066 Public Health Neighbourhood Nurses — Region of Waterloo Public Health
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — Region of Waterloo Public Health. The body is unimpeachable; the **programme** is
     witnessed by exactly one page, and that page is a **partner's** (the YMCA's
     `earlyyearsinfo.ca`), not Public Health's own. PARTIAL.
  2. *URLs* — `earlyyearsinfo.ca/waterloo/on-site-services/` 200 (88,459 B / 9,948 chars text,
     read in full). ⚠ **The row cites no Region of Waterloo URL for a Region of Waterloo
     programme.** That is the gap.
  3. *Catchment* — not stated. The nurses are described as meeting people "where they are,
     including at EarlyON centres"; nothing narrows or confirms a municipal footprint. THIN.
  4. *In-population* — PASS but weakly: *"**Childhood development** – Nurses can help you identify
     development concerns for your child."* That is a **screening/identification** function for
     0–6, not a service for an already-identified disability. Honest framing: this is a door
     **before** diagnosis, which is genuinely valuable (the beta-call finding that awareness
     precedes navigation) but is not a disability service.
  5. *Contact* — **phnnt@regionofwaterloo.ca**, **519-575-4400 ext. 5897**. Confirmed on the
     partner page. The extension is the kind of fact that rots; flag for re-verification.
  6. *Current operation* — the host page's `modified` is **2026-08-18**, four days before this
     check. Strong for the page; **the page is a partner's, so it is second-hand for the
     programme**. The finder's own note says exactly this and is right.
- **What moved:**
  - **Confirmed exactly:** *"Services are **free, and a health card is not needed**"* — and that
    second clause is the most useful thing in the row. No health card means it works for someone
    without status, without ID, or newly arrived, which is precisely who does not get seen.
  - **The finder's `medium-high` is the correct confidence and the row should ship at that level,
    not be rounded up.** Single source, partner-published, no first-party Region page cited.
  - **What is needed to lift it out of THIN:** a Region of Waterloo Public Health page naming the
    Neighbourhood Nurse team, or a dated Public Health artifact. I did not find one from the
    row's own citations and did not spend a search on it.
- **Catchment, per municipality:** unstated. Do **not** write "region-wide" — Public Health is a
  regional function, but the *Neighbourhood Nurse* deployment footprint is not published, and
  W184 shows EarlyON site coverage is itself unevenly documented.
- **Dated facts:** none.

---

### W071 GRT MobilityPLUS — North Dumfries
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Grand River Transit, a Region of Waterloo service. PASS.
  2. *URLs* — `grt.ca/mobilityplus/specialized-transit-services-for-township-residents/` 200
     (65,418 B, read in full). ⚑ **I independently reproduce the finder's trap**: the
     search-surfaced `grt.ca/en/rider-information/township-services.aspx` returns **HTTP 404 with
     a 53,344-byte body** carrying full site navigation. Any status-blind or size-blind check
     records it as live. Confirmed and worth keeping in the row's provenance.
  3. *Catchment* — ⚑ **sharper than the row states** — see below.
  4. *In-population* — PASS: the MobilityPLUS eligibility assessment is the standard specialized-
     transit test (65+, CNIB registrant, physical disability, developmental disability, temporary
     mobility disability — the same five-criterion test Wellesley publishes for Kiwanis, W006).
  5. *Contact* — booking **519-744-2241** (labelled *"To book a ride or cancel a trip booked for a
     future day"*) · GRT general 519-585-7555 · 250 Strasburg Rd, Kitchener N2E 3M6. Labels read
     and correct. PASS.
  6. *Current operation* — live page with published hours and a current booking procedure; site
     footer "© 2026 Grand River Transit". PASS.
- **What moved:**
  - **⚑ THE SERVICE HOURS ARE MISSING AND THE ROW CARRIES THE BOOKING HOURS IN THEIR PLACE.**
    The finder's `route` gives *"booking hours Mon–Sat 7 a.m.–10:15 p.m., Sun 8:30 a.m.–10:15
    p.m."* — correct, and confirmed. But the page separately publishes **when you can actually
    travel**: *"Monday to Friday: 6 a.m. - 6 p.m. · Saturday: 7 a.m. - 5 p.m. · **Sunday and
    statutory holidays: no service on these days.**"* **A family can phone at 9 p.m. on Saturday
    and book nothing for Sunday, because there is no Sunday service.** The row currently reads as
    though the long hours are the service hours.
  - **⚑ AND THE SUNDAY GAP IS ASYMMETRIC ACROSS THE REGION.** Kiwanis Transit — the township
    equivalent for Wellesley, Wilmot and Woolwich (W006) — publishes **Saturday and Sunday 7:00
    a.m.–5:00 p.m.** So a North Dumfries resident has **no Sunday specialized transit** while a
    Woolwich resident does. That is a per-municipality service difference and neither row had it.
  - **⚑ THE CATCHMENT RULE IS A TRIP RULE, NOT A RESIDENCY RULE.** Verbatim: *"**Either your
    pick-up or drop-off address must be a North Dumfries township address.**"* Combined with
    *"transportation to the North Dumfries and Cambridge areas"*, that means a North Dumfries
    resident **cannot** use this service for a Kitchener or Waterloo appointment — which is where
    the specialists are. The row's "North Dumfries (Ayr)" hides that.
  - **Uncarried booking checklist** (eight items the page requires you to have ready, including
    *"Whether you will be accompanied by a support person or guest"* and *"What mobility device
    (if any) will be used"*) — worth carrying, because being unprepared costs a call.
  - **Confirmed exactly:** the seven-days-in-advance / one-business-day-minimum rule, the
    30-minute pick-up window with "be ready at the accessible door", subscription bookings, and
    the MobilityPLUS North Dumfries application form link.
  - **The page is also the second witness for Kiwanis (W006)** — see that verdict.
- **Catchment, per municipality:** **North Dumfries ✓ only**, and only for trips with at least one
  end in North Dumfries, destinations in the North Dumfries and Cambridge areas.
  Kitchener / Waterloo / Cambridge — served by the main MobilityPLUS service, not by this township
  page; **Wellesley / Wilmot / Woolwich ✗ — Kiwanis Transit (W006), per this same page.**
- **Dated facts:** none. ⚠ W151 approves new GRT township service; when it launches this row's
  "North Dumfries has no fixed route" context changes. Cross-reference, do not pre-empt.

---
### W076 ⚠ HISTORICAL ANCHOR — the Affordable Transit Program discount has moved twice
- **VERDICT:** EDIT — fold into the ATP row as a freshness rule; do not ship as a row
- **Six tests:**
  1. *Entity* — Region of Waterloo / Grand River Transit. PASS.
  2. *URLs* — the register row carries **no URL at all**; the finder file carries
     `grt.ca/alerts-and-detours/posts/region-of-waterloo-expands-affordable-transit-program-eligibility/`
     (dated *"Jun 08, 2022"* on the page). The **2026** side of the claim rests on report
     **TSD-TRS-26-007 (2026-06-02)**, which is not cited in this row either. The row as extracted
     is unverifiable from its own fields; the finder file is not.
  3. *Catchment* — Waterloo Region (GRT fare policy). PASS.
  4. *In-population* — ⚑ N/A. This is not a service; it is **a warning about a number**.
  5. *Contact* — n/a.
  6. *Current operation* — the 2022 news post is live and correctly dated as history.
- **What moved:** nothing factual — the finder is right and the finding is a good one. What
  changes is the **disposition**: *"any ATP figure sourced before 2025 is stale"* is a **freshness
  rule for an existing row**, not a candidate. It belongs on the ATP row and in
  `notes/layer1_url_freshness_pass*` as a trigger, not in `local_resources.csv`.
- **Dated facts — and this is the whole point of the row:** the subsidy is stated as having moved
  **from 48% to 55%**. Write the ATP row as *"currently a 55% discount (Region report
  TSD-TRS-26-007, 2 June 2026); it was 48% until 2025, so any figure quoting 48% is out of date"*
  — the phrasing has to survive both windows, and "48%" must never appear as the current rate.
- ⚠ **I did not independently re-open TSD-TRS-26-007** (it is another batch's row); the 48%→55%
  claim is carried on the finder's reading. Flagged, not verified by me.

---

### W081 Elmira Sidewalk Snow Clearing Program — Township of Woolwich (DISCONTINUED)
- **VERDICT:** SHIP-WITH-CORRECTION — ⚑ **the attribution to the by-law is wrong**
- **Six tests:**
  1. *Entity* — Township of Woolwich. PASS.
  2. *URLs* — agenda item `pub-woolwich.escribemeetings.com/Meeting.aspx?Id=e2603087…&Item=53` 200
     (222,570 B) · staff report `FileStream.ashx?DocumentId=12278` 200, **3 pages, extracted and
     read in full** · enacted by-law `FileStream.ashx?DocumentId=12283` 200, **1 page, extracted
     and read in full**. PASS.
  3. *Catchment* — **Woolwich, and within it the settlement of Elmira only.** Confirmed by the
     report: the programme was *"funded by all property owners within the settlement of Elmira"*.
     PASS.
  4. *In-population* — ⚑ **NO DISABILITY HOOK.** This is a universal municipal service. Per the
     brief's rule that "a universal service is not an absence", the row's value is the **burden**
     it creates: from winter 2026–27 an Elmira property owner — including a disabled or elderly
     one — must clear the abutting sidewalk themselves. See the gap I flag below.
  5. *Contact* — Township of Woolwich, 24 Church Street West, PO Box 158, Elmira ON N3B 2Z6,
     519-669-1647 (from Phase A, not from these documents). PASS-with-caveat.
  6. *Current operation* — an enacted, numbered, signed by-law dated 23 June 2026. The strongest
     kind of artifact there is. PASS.
- **What moved:**
  - **⚑ THE BY-LAW DOES NOT DO WHAT THE ROW SAYS IT DOES. Both sides quoted:**
    - **Finder / register:** *"The Township of Woolwich discontinued the Elmira Sidewalk Snow
      Clearing Program **by By-law 39-2026**, enacted 23 June 2026 on report IS18-2026."*
    - **By-law No. 39-2026, its entire enacting text:** *"1. THAT Section 2.4 be amended by adding
      the following subsection: e. back-lotted properties in Elmira abutting the sidewalk along:
      i. Whippoorwill Drive between Arthur Street South and Barnswallow Drive; and, ii.
      Barnswallow Drive between Whippoorwill Drive and Aspen Crescent; 2. This by-law shall come
      into full force and effect on the date it is passed."*
    **The by-law adds two exemptions to By-law 55-2009. It does not discontinue anything.** The
    discontinuation is **recommendation 1 of staff report IS18-2026**, adopted by Council
    resolution on 23 June 2026 — a different instrument. Anyone who follows our citation to check
    will find a by-law that says nothing about discontinuation and will conclude the row is wrong.
    Correct citation: *"discontinued by Council resolution on report IS18-2026, 23 June 2026;
    By-law 39-2026, enacted the same day, amends By-law 55-2009 to exempt two back-lotted
    stretches."*
  - **⚑ THE TWO SOURCES DISAGREE ON WHERE THE SECOND EXEMPT STRETCH ENDS.** Report body:
    *"Barnswallow Drive, between Whippoorwill Drive and **Church Street West**"* (and, in an
    obvious typo, *"Whippoorwill Drive, between Arthur Street South and Whippoorwill Drive"*).
    By-law: *"Barnswallow Drive between Whippoorwill Drive and **Aspen Crescent**"*. **The enacted
    by-law governs.** The finder said "two named back-lotted stretches" without naming them, so
    the row is not wrong — but the row should carry the by-law's wording, not the report's.
  - **⚑ THE REPORT NUMBER IS PRINTED TWO WAYS INSIDE THE SAME PDF** — the running header on every
    page reads *"Report: **IS11-2026**"* while the body reads *"Report Number: **IS18-2026**"*.
    The finder used IS18-2026 (the body, and the number Council's recommendation cites). Correct,
    but note the header discrepancy so a re-check does not think we mis-cited.
  - **Confirmed exactly, and these are the family-facing facts:** the $133.68 average per
    household, levied on *"the 2026 final tax bills mailed at the beginning of July"*; that *"this
    line item will no longer appear on Elmira taxpayers' final tax bills in future years"*; and
    that the Township continues to clear public-facing township sidewalks.
  - **New, and worth carrying:** the 2026 sidewalk-snow budget was **$310,000** plus a **$150,550
    accumulated 2025 deficit**; **$85,000** goes into the **2027 general levy** for Elmira's
    township-responsibility sidewalks, *"consistent with how snow-clearing costs are funded in
    **Bloomingdale, Breslau, Conestogo, Heidelberg, Maryhill and St. Jacobs**"* — which names the
    six settlements the finder generalised as "every other Woolwich settlement".
  - **The contractor is for the TOWNSHIP's sidewalks, not for residents.** Recommendation 5 awards
    *"the contract for sidewalk snow clearing in Elmira, **that are the responsibility of the
    Township of Woolwich**, to **Mitchell Property Maintenance Incorporated**"* — the incumbent
    for Conestogo, Heidelberg and St. Jacobs, awarded Elmira *"for this season"*, with Elmira
    entering the Spring 2027 tender. **A family cannot hire them through the Township.**
- **Catchment, per municipality:** Woolwich ✓, Elmira settlement only. Bloomingdale, Breslau,
  Conestogo, Heidelberg, Maryhill, St. Jacobs — never had the programme; owners already clear
  their own. All other municipalities ✗.
- **Dated facts (today is 2026-08-22 — the discontinuation has ALREADY happened):**
  - Adopted **23 June 2026**; by-law in force **on the date it was passed**. Write *"discontinued
    with effect from 23 June 2026"* — **not** "will be discontinued for winter 2026–27". The
    finder's warning on this point is right and I confirm it.
  - The **$133.68 levy last appears on the 2026 final tax bill** (mailed early July 2026 — already
    mailed). Write *"appeared for the last time on the 2026 final tax bill"*.
- **⚑ GAP THIS ROW OPENS AND NOBODY HAS CLOSED:** Kitchener and the City of Waterloo both run
  assisted snow-clearing programmes for seniors and people with disabilities (W141). **I found no
  Woolwich equivalent in this batch's sources.** With the Elmira programme gone, a disabled Elmira
  homeowner now has a legal duty and, so far as this batch shows, no municipal help. That absence
  needs verifying at township grain before anything ships — it is more useful to a family than the
  by-law history.

---

### W086 Waterloo Region Family Network — Coffee Club
- **VERDICT:** SHIP-THIN — ⚑ **and the calibration brief's "a browser clears it" did NOT hold here**
- **Six tests:**
  1. *Entity* — WRFN is corroborated by **two independent 2026 publishers**: the City of
     Kitchener's Life Made Accessible committee roster (W036, a 2026 event page) and
     `earlyyearsinfo.ca` (`modified` **2026-08-18**), which lists the **WRFN Family Resource
     Coach** as a bookable EarlyON on-site service. PASS on the organisation.
  2. *URLs* — ⚑ **I COULD NOT LOAD `wrfn.info` AT ALL.** `curl` with a complete browser header set
     (UA + `Accept-Language` + all four `Sec-Fetch-*` + `sec-ch-ua*`) → **403, 3,329-byte
     Cloudflare body**. The **Chrome browser leg hung on the challenge** and `get_page_text`
     returned *"Page still loading (waited 45000ms)"* on three consecutive attempts. The Waterloo
     calibration brief says of this class *"**A browser clears it**"* — for `wrfn.info` on this
     run it did not. FAIL on live load.
  3. *Catchment* — WRFN describes itself as region-wide; Coffee Club's location is not published
     in the text I could reach. THIN.
  4. *In-population* — PASS, verbatim: *"This drop-in social group is open to people with
     disabilities who are **age 16 and older**."* One of very few adult-facing social offers in
     this whole batch.
  5. *Contact* — **500 Hallmark Drive, Waterloo ON N2K 3P5 · 519.886.9150 · info@wrfn.info** ✓
     (the Hallmark Drive address is the KidsAbility campus). PASS.
  6. *Current operation* — ⚑ **NOT ESTABLISHED FOR THE PROGRAMME.** See below.
- **What moved:**
  - **⚑ THE CONTENT IS VERIFIED AGAINST A 2025 ARCHIVE, NOT A LIVE PAGE — say so in the row.**
    Unable to load the site, I verified via the Wayback Machine snapshot of
    `wrfn.info/Programs.htm` dated **2025-04-28**. Every finder quote matches it exactly. **The
    Wayback CDX index returns no 2026 snapshot at all.** So: the Coffee Club *description* is
    confirmed as of April 2025 and its *current operation* is **not** confirmed. That is a
    materially weaker claim than the register's `confidence: high`.
  - **⚑ A SECOND, MORE ACCESSIBLE MODALITY IS MISSING FROM THE ROW.** *"Coffee Club also meets
    **virtually every Thursday from 3 to 4 pm**. During these Zoom calls, participants talk,
    laugh, and sometimes watch Youtube videos together."* The row carries only the two in-person
    Mondays 7–9 pm. **For a family in Wellesley or North Dumfries with no transit and no Sunday
    specialized service, the Zoom option is the one that is actually reachable** — and it was
    dropped.
  - **A currency smell the row should carry:** the same page still says *"COVID safety and public
    health restrictions are considered and obeyed when considering any in-person activity."*
  - **An entire uncarried WRFN programme sits on the same page: "Ask A Self-Advocate"** — one-to-one
    time with a self-advocate, *"open to individuals with disabilities, their families, or
    professional supports"*, contact **Cristina Stanger, cristina.stanger@wrfn.info,
    226-753-9090**. That is a distinct phone number and a distinct service.
  - Facilitator named on the page: **Carmen Suther[land]**. Cost is genuinely not published — the
    finder's "medium on cost" is right.
- **Catchment, per municipality:** region-wide by the org's own description; **the in-person
  venue is not published**, so per-municipality reachability cannot be answered. Do not write
  "all seven".
- **Dated facts:** none in the programme itself. The **verification date is the dated fact** —
  write "confirmed against an April 2025 archive; not re-confirmed live".
- **Phone ledger:** does Coffee Club still run, in person and/or on Zoom, and where → 519.886.9150.
  ⚑ **This is the highest-value call in the batch** — it is an adult social programme, the thing
  families ask for most and find least.
- **⚑ METHOD FINDING FOR THE TOOLKIT:** `wrfn.info` (Cloudflare) and `epilepsysco.org` / `vswr.ca`
  (the 15,482-byte branded 403) are **different blocks with different answers**. See W178.

---
### W091 Starling Community Services (formerly Lutherwood)
- **VERDICT:** SHIP-WITH-CORRECTION (completion, not refutation)
- **Six tests:**
  1. *Entity* — Ontario Public Accounts register (as "Lutherwood") + own domain + a provincially
     designated statutory role. Three independent legs. PASS, strongly.
  2. *URLs* — `lutherwood.ca` → **301 → `starlingcs.ca`**, reproduced by me (curl reported the
     effective URL as `https://starlingcs.ca/`, 200). `starlingcs.ca/mentalhealth/lead-agency`
     200 · `…/program-directory/community-services/front-door` 200 (read in full) ·
     `…/contact-us/mental-health-locations` 200 · `starlingcs.ca/sitemap.xml` 200 with **`lastmod`
     2026-08-21T10:19:46-04:00** — one day before this check. All separately verified. PASS.
  3. *Catchment* — Waterloo Region (the lead-agency designation is region-scoped); offices across
     the region, with Front Door – Cambridge named separately.
  4. *In-population* — PASS: *"children and youth from birth up to their **18th birthday**"*
     experiencing *"mental health, emotional or behavioral challenges."*
  5. *Contact* — Front Door **519-749-2932**, `familycompass@starlingcs.ca`. Labels read and
     correct. PASS.
  6. *Current operation* — sitemap `lastmod` yesterday; live programme directory. PASS, strongly.
- **What moved:**
  - **Nothing the finder wrote is wrong.** The `lutherwood.ca` 301, the title string, the free
    services, the up-to-18 scope, the phone self-referral and the sitemap `lastmod` all reproduce
    exactly. This is close to a clean row on the facts it asserts.
  - **⚑ THE HOURS ARE MISSING AND THEY ARE THE FIRST THING A CAREGIVER NEEDS.** Verbatim: *"To
    connect further with Front Door email familycompass@starlingcs.ca or call 519-749-2932
    **Monday to Friday 8:30 am – 4:30 pm**."* The row presents Front Door as the route with no
    hours, which reads as always-available. It is a weekday daytime line.
  - **Uncarried and directly useful:** *"**Whatever language you speak, if translation is
    required, please let us know and that can be arranged**"*; and the page's own framing of the
    caller's job — *"If you're unsure what the next steps are, **your job is to call us and our
    job is to help**"* — which is the single best sentence for a frightened parent in this batch.
  - **Uncarried and structurally important: Starling has THREE arms, and the row describes one.**
    Its own navigation publishes **Mental Health**, **Employment Services** and **Housing
    Services** — and the Housing arm is the delivery partner named on the Region's eviction-
    prevention page (W051, *"Starling Housing Services… 519-749-2450"*). A row that carries only
    Front Door will not connect the two, and **W051 and W091 are the same organisation reached by
    two different doors.**
  - **Uncarried programme set behind Front Door** (its own directory): Partners Program · Connect
    Parent Group · Brief Community Mental Health · **Intensive Support & Resource Coordination
    Program (ISRCP)** · Integrated Support Team · **Children's Mental Health Systems Advisor** ·
    Health Connect · Skills for Safer Living · **Youth Mental Health Court Support** · Court
    Diversion · **Day Treatment JR / SR** · **Woodlands Live-in Treatment** · **Birchlands Live-in
    Treatment** · Child and Parent Place (CAPP) · Safe Haven Youth Services · **Last Month's Rent
    (Rent Fund)**. Front Door is the triage door to all of it; none of it is in the pool.
  - **The Public Accounts figure is second-hand to me** — I did not re-open the register. The
    2024-25 $9,282,081 from the Ministry of Health is carried on the finder's reading. Flagged.
- **Catchment, per municipality:** the lead-agency designation covers Waterloo Region — all seven.
  Named service locations are in **Kitchener/Waterloo and Cambridge**; the townships are served by
  phone and by outreach (*"In their homes, out in the community, or at one of our offices across
  the region"*), not by a local counter.
- **Dated facts:** the name change Lutherwood → Starling is complete and the old domain still
  redirects. Write *"Starling Community Services (formerly Lutherwood) — lutherwood.ca still
  redirects"*, so neither name fails a search.

---

### W096 Huntington Society of Canada
- **VERDICT:** EDIT `prog_*` (the carried Huntington row) — do **not** author a Waterloo local row
- **Six tests:**
  1. *Entity* — own domain + **Charitable Registration Number 11896 5516 RR0001** printed in its
     own footer + accreditation by Imagine Canada + an OTF grant record. PASS, strongly.
  2. *URLs* — `huntingtonsociety.ca` 200 (197,450 B, read). PASS.
  3. *Catchment* — ⚑ **THIS IS THE WHOLE VERDICT.** HSC is a **national** organisation. Its head
     office is *in* Waterloo; its services are not *for* Waterloo. Confirmed first-party:
     **375 Hagey Blvd, Suite 114, Waterloo, ON N2L 6R5**.
  4. *In-population* — PASS: Huntington disease, a lifelong progressive neurological condition;
     the site publishes a **Family Services Team** and a support/services section.
  5. *Contact* — **1-800-998-7398** (a national toll-free line, not a Waterloo number) ·
     `info@huntingtonsociety.ca`. PASS.
  6. *Current operation* — footer **© 2026**; live Family Services Team list. PASS.
- **What moved:**
  - **The finder's own disposition is the right one and I am confirming rather than overturning
    it**: *"Recorded here for the funder-leg currency evidence only… Worth a catchment check by
    the orchestrator rather than a new row from me."* That restraint was correct.
  - **⚑ THE TRAP THIS ROW EXISTS TO AVOID.** A head office inside our geography is **not** a local
    resource. If this ships as a Waterloo row, `serves_municipalities` will say Waterloo Region for
    a body that serves all of Canada, and a Waterloo family will be told about a "local" service
    that is a national phone line at a Waterloo postal code. That is a catchment error, and it is
    the exact failure the W1 structural addenda flag for Niagara ("do not author a local door for
    a body already carried").
  - **What is genuinely new and worth adding to the CARRIED row:** the first-party street address
    **375 Hagey Blvd, Suite 114, Waterloo ON N2L 6R5**, the charitable number, and the national
    line 1-800-998-7398. `grep -ic Huntington` returns **1 hit in `programs.csv`, 0 in
    `local_resources.csv`** — so there is a target row to amend and no new row is needed.
  - The OTF FY2023-2024 Resilient Communities Fund $55,000 record is **second-hand to me**; I did
    not re-open the OTF register. It is currency evidence for the funder leg, not for a service.
- **Catchment, per municipality:** national. A Waterloo family is served on the same terms as one
  in Thunder Bay — with the single genuine local advantage that the head office is physically in
  Waterloo, which is worth one sentence and not a row.
- **Dated facts:** none.

---

### W101 WCDSB Section 23 Treatment Program Partnerships
- **VERDICT:** SHIP-WITH-CORRECTION — ⚑ **the "access rule" is refuted for three of the four**
- **Six tests:**
  1. *Entity* — Waterloo Catholic District School Board, a statutory school board. PASS.
  2. *URLs* — `wcdsb.ca/programs-and-services/special-education/section-23-treatment-program-partnerships/`
     200 (1,255,929 B; read in full). PASS.
  3. *Catchment* — see below; it is **per-programme**, not board-wide.
  4. *In-population* — PASS: *"Children experiencing **severe difficulties**"*; *"emergency
     psychiatric assessment, stabilization and treatment… for children and youth, **under the age
     of nineteen**"*; *"youth aged **16 – 21**"*.
  5. *Contact* — WCDSB 35 Weber St. W., Unit A, Kitchener N2G 4G2 · 519-578-3660 · info@wcdsb.ca ·
     Principal Erin Lemak. ⚠ **None of this is on the cited page**; it comes from elsewhere on the
     site. Cite it properly or drop it.
  6. *Current operation* — SEAC minutes to May 2026 with a June 2026 agenda (finder's evidence,
     not re-checked by me); ⚠ **this page is itself stale on at least one fact** — see below.
- **What moved:**
  - **⚑ THE ACCESS RULE THE FINDER RATED "HIGH" IS CONTRADICTED THREE TIMES ON THE SAME PAGE.
    Both sides quoted:**
    - **Finder / register:** *"HIGH for the partnership structure **and the access rule**"* — the
      rule being the board's general statement *"Placement of a student in a treatment centre is
      at parental request or referral and is a decision made by the parent, student and the
      treatment centre."*
    - **The same page, per programme:** CAIP — *"Children and youth are admitted to the program
      **by the unit psychiatrist**… The unit psychiatrist or psychiatrist-on-call and the Crisis
      Clinic will determine the need for admission."* YAP — *"**Grand River Hospital staff are
      responsible for student admission**, determining the length of stay and managing the
      waitlists."* Hope Harbour — *"The **length of stay is determined by the courts**."*
    **A parent cannot "request placement" into any of those three.** The general sentence is a
    board-level statement about residential care generally; it is true of the Carizon/Encompass
    school and false of the other three. Shipping it as *the* access rule tells a parent in crisis
    that they can choose, and they cannot.
  - **⚑ THE FOURTH PROGRAMME IS NOT A FAMILY SERVICE AT ALL AND THE ROW DOES NOT DISTINGUISH IT.**
    *"**Hope Harbour** House is a **16 bed open custody facility for Phase II Young Offenders**
    operated by **Ray of Hope Inc.** The residents are **males between the ages of 16 – 21**."*
    (rayofhope.net, Kitchener.) That is a **custody placement**, not a support a caregiver can
    seek. It must be labelled as such or left out.
  - **The board tells parents the search is theirs**, verbatim, and this is worth carrying because
    it is blunt and true: *"**Responsibility for seeking appropriate residential care facilities
    rests directly with the parents of each pupil.** School boards are, however, expected to
    assist parents in locating the appropriate care of treatment service."* With the useful
    counterweight: *"Student Services Collaborative team members can facilitate such a referral."*
  - **The finder's flagged operator-name staleness is CONFIRMED and now has a second witness.**
    The page still reads *"**Carizon**, Encompass Program"*. Carizon has merged into **Camino
    Wellbeing + Mental Health**, which I independently found named as a live body twice in this
    same batch: as a **Counselling Collaborative member agency** (W157, *"Camino Wellbeing + Mental
    Health, 400 Queen Street South, Kitchener, 519-743-6333"*) and as the partner behind Quick
    Response Counselling on `earlyyearsinfo.ca` (W146, `modified` 2026-08-18). **A family
    searching "Carizon" in 2026 will not find the operator.** Carry both names.
  - **Confirmed exactly:** four partnerships; *"operates the educational component of four Section
    23 treatment programs"*; the Carizon/Encompass catchment quote; the CAIP and YAP descriptions
    and team compositions; that WCDSB provides the teacher in each.
- **Catchment, per municipality — per programme, not board-wide:**
  - **Carizon/Encompass, St. Agatha (Wilmot)** — *"serves 40 primary and junior age students from
    **Waterloo Region, Wellington County, Brant County, and Wentworth County**"*, i.e. a body
    inside our geography whose catchment reaches well beyond it.
  - **CAIP and YAP — Grand River Hospital, Kitchener.** Hospital catchment, not board catchment;
    admission is clinical.
  - **Hope Harbour — Kitchener**, court-determined; catchment is the justice system's, not ours.
  - The educational component is WCDSB's, so the **Catholic-board** framing matters: WRDSB runs a
    separate set of eight.
- **Dated facts:** none with an expiry. The Carizon→Camino rename is the live currency risk.

---
### W106 Sex Talks — Extend-A-Family Waterloo Region, with SHORE Centre
- **VERDICT:** **SHIP** — right as written. Saying so explicitly, because a clean row is the
  surprising outcome and this run is a measurement.
- **Six tests:**
  1. *Entity* — own domain + **Charitable Registration Number 132784943RR0001** in EAFWR's own
     footer + named partner organisation. PASS.
  2. *URLs* — `eafwr.on.ca/training/sex-talks/` 200 (100,246 B, read in full) · parent
     `/training/` 200 (75,144 B). Both checked separately. PASS.
  3. *Catchment* — in the source's words, **not geographically restricted**: *"This workshop is
     also open to all community members 16 years of age or older."* Delivered in person at
     91 Moore Ave., Kitchener.
  4. *In-population* — PASS, verbatim: *"It is designed for people **16+ who have a developmental
     and/or physical disability**, and is delivered in partnership with SHORE Centre."* Squarely
     in-population, adult-facing, and on a topic almost nothing else in Layer 1 covers.
  5. *Contact* — **(519) 741-0190**, 91 Moore Ave., Kitchener N2H 3S4, `info@eafwr.on.ca`,
     office hours M–F 9:00 am–4:30 pm. Labels correct: the phone is published as the *in-person /
     alternative* registration route, exactly as the row states. PASS.
  6. *Current operation* — a **dated future cohort** (see below), footer **©2026**, and the parent
     `/training/` page live. PASS.
- **What moved:** **Nothing.** Every quoted string in the register — the disability scope, the 16+
  age, the under-18 caregiver-consent form, *"Cost: Free"*, the six-week one-hour structure, the
  Board Room location and address, both registration routes, the "read the Training Information
  sheet first" instruction, and the dated cohort — reproduces **word for word** on the live page.
  I looked for a correction and there is not one. Additions only, all optional:
  - **Named trainers**, which the register describes but does not name: **Cheryl Fuller (she/her)
    – Extend-A-Family Waterloo Region** and **Mary Ajayi (she/her) – SHORE Centre**.
  - An access instruction: *"If you are entering the building outside of regular office hours…
    please ring the doorbell to the left of the door closest to the parking lot."* (The cohort
    runs 3:30–4:30 pm, i.e. inside office hours, so this is a nicety, not a gate.)
  - **⚑ Far bigger than this row: EAFWR's own navigation shows it is a Passport / SSAH / Ontario
    Health atHome transfer-payment agency** — FamilyHome, Supported Independent Living, **Ontario
    Health atHome**, **Passport**, **Special Services at Home**, SEEDS, Teen Hangout Group, WALES
    Group, Weekend Social Club, Community Participation Day Supports. **None of that is in this
    batch.** A six-week workshop is the least of what this organisation does, and the pool has
    the workshop and not the Passport agency. Flagged to the orchestrator as a coverage gap, not
    as a defect in this row.
- **Catchment, per municipality:** open to all seven and beyond — no residency rule. In-person in
  Kitchener; **no virtual option is published**, so for North Dumfries and Wellesley (no GRT fixed
  route, W006/W151) reaching a 3:30 pm weekday session is a real barrier.
- **Dated facts (today is 2026-08-22 — the cohort is in the FUTURE and registration is open):**
  *"Which series dates would you like to register for? — **Tuesdays from Oct 6th – Nov 10th, 2026:
  3:30PM-4:30PM (IN PERSON)**"*. Write it as *"the current cohort runs Tuesdays 6 October –
  10 November 2026, 3:30–4:30 pm; the series is offered repeatedly, so check the page for the next
  intake"* — so that the row does not die on 11 November.

---

### W111 Adults in Motion — Kitchener–Waterloo and Cambridge (two new sibling sites)
- **VERDICT:** SHIP-WITH-CORRECTION — ⚑ **the Passport claim is not on the operator's site**
- **Six tests:**
  1. *Entity* — own domain + two carried sibling rows already in Layer 1
     (`loc_adults_in_motion_oakville`, `loc_adults_in_motion_hamilton`) + a healthline record.
     PASS. ⚠ Note the finder's own good catch, which I reproduce: **`adultsinmotion.ca` does not
     resolve**; the live domain is **`.org`**.
  2. *URLs* — `adultsinmotion.org/kitchener-waterloo/` → **301 → `/locations/kitchener-waterloo`**
     200 · `/cambridge/` → **301 → `/locations/cambridge`** 200. Both reproduced by me, both read
     in full. ⚠ **`/programs/day-programs` — the path the register's rationale implies — 404s;
     the live path is `/day-programs`.** Store destinations, not guesses (the carried Hamilton
     row already warns about this and the site has moved *again* since).
  3. *Catchment* — own site, verbatim: *"**One weekday home on Franklin Street for both cities**"*
     for KW; a separate Cambridge site. Confirmed.
  4. *In-population* — PASS: adult day programme for adults with developmental disabilities;
     the site's blog is explicitly disability-advocacy.
  5. *Contact* — KW: **317 Franklin Street North, Kitchener N2A 1V6 · 519-577-3723 (front desk) ·
     519-572-2420 (direct line)**, named staff contact **Caralee R, Regional Manager of Programs &
     Services, Waterloo Region**. Cambridge: **653 King St E, Cambridge N3H 3N7 · 519-277-3723**.
     All confirmed first-party. PASS.
  6. *Current operation* — named current staff on both location pages, and the sitemap carries an
     event page for the **2027 Glimmer Ball**. Strong. PASS.
- **What moved:**
  - **⚑ "PASSPORT-FUNDABLE (OWN SITE)" IS NOT SUPPORTED BY THE OWN SITE. Both sides quoted:**
    - **Finder / register:** *"fee-for-service, **Passport-fundable (own site, above)**."*
    - **The own site:** I searched `/locations/kitchener-waterloo`, `/locations/cambridge`,
      `/day-programs`, `/about` and `/join` — **the word "Passport" does not appear on any of
      them, and no fee, rate or funding route is published anywhere.**
    The Passport-fundability may well be true (it is how these programmes are normally paid for),
    but **it cannot be attributed to the operator's own site**, and the register says it can. Ship
    it as unattributed/needs-confirmation, or drop the attribution.
  - **⚑ AND THE SITE PUBLISHES A CONCRETE OFFER THE ROW DOES NOT CARRY:** *"**Come try a free
    day.** Come spend a full day with us: meet the group, try the activities, and see how it feels
    before you decide anything. **The first day is free.**"* For a family deciding whether a day
    programme will suit their adult child, a free trial day is the single most actionable fact on
    the site, and it is missing.
  - **Operating hours, uncarried:** *"**Weekdays 8:15 – 3:45** · **Respite By arrangement** · Stat
    holidays Closed."* The row says "respite by arrangement" but has no hours.
  - **The finder's two-route warning is right and should stay verbatim.** The operator says *"Drop
    in any weekday"* / "Join today"; the healthline record says apply via **Ontario Health atHome
    Waterloo-Wellington**. Those are the private-pay door and the subsidised door, and the row is
    correct to carry both and not average them.
  - **Confirmed exactly:** both addresses, all four phone numbers, "One weekday home on Franklin
    Street for both cities", the named regional manager, wheelchair accessibility, and that the
    live location set is **four sites — Kitchener–Waterloo, Cambridge, Hamilton, Oakville** — two
    of which we already carry.
- **Catchment, per municipality:** **Kitchener ✓ and Waterloo ✓** (one Franklin Street site serves
  both, by the operator's own words) · **Cambridge ✓** (own site). **North Dumfries · Wellesley ·
  Wilmot · Woolwich — no site and no published outreach.** A township family must travel to
  Kitchener or Cambridge daily, which is why the specialized-transit rows (W006/W071) and this one
  have to be read together.
- **Dated facts:** none. The 2027 Glimmer Ball page is currency evidence, not a service fact.
- **Build note:** two sibling rows in the same shape as `loc_adults_in_motion_hamilton`, per the
  finder — that instruction is sound and I confirm the two sites are distinct (different
  addresses, different phones, different location pages).
- **Phone ledger:** fee/rate and whether Passport funding is accepted → 519-577-3723.

---

### W116 Tri-County Mennonite Homes — Aldaview Services, New Hamburg
- **VERDICT:** SHIP-WITH-CORRECTION — ⚑ **the route is almost certainly wrong**
- **Six tests:**
  1. *Entity* — own domain + a healthline record (id 214752, 6-digit → healthline family, i.e.
     **not** a 211 skin). Two backends. PASS.
  2. *URLs* — ⚑ I reproduce the finder's finding: **`tcmhomes.com/aldaview-services/` → 404**
     (35,133-byte body). The live path is **`tcmhomes.com/developmental-services/` → 200**, read
     in full. `tcmhomes.com/sitemap.xml` → 301 → `wp-sitemap.xml` 200. PASS after repointing.
  3. *Catchment* — ⚑ **the two sources say different things** — see below.
  4. *In-population* — PASS, first-party: *"Aldaview Services in New Hamburg provides supports
     focused around physical and emotional wellness, personal growth, and Community participation
     … **for adults with developmental disabilities**."*
  5. *Contact* — ⚑ **two numbers, and the row carries only one.** The developmental-services page
     publishes *"For more information about Developmental Services accommodations, please call
     **519-662-5174**"* — which **confirms the healthline number first-party** — while the site
     header carries **519-662-2718 (Corporate Office)** and `info@tcmhomes.com`. Use 519-662-5174
     for this service. PASS.
  6. *Current operation* — live first-party page; healthline *"last completely updated September
     25, 2025"*. Adequate. PASS.
- **What moved:**
  - **⚑ "CALL OR EMAIL" IS NOT AN INTAKE ROUTE FOR THIS SERVICE, AND THE ROW SHIPS IT AS ONE.
    Both sides quoted:**
    - **Finder / register (from wwhealthline 214752):** `route:` *"**Call or email.**"*
    - **The operator's own page:** publishes **no intake route at all** — only *"For more
      information about Developmental Services accommodations, please call 519-662-5174."*
      "More information", not "apply".
    Adult developmental-services residential, supported-independent-living and community-
    participation supports in Ontario are **MCCSS-funded and allocated through Developmental
    Services Ontario** — for this area, **DSO Central West**. A family told "call or email" will
    call, and be told to register with DSO first. **The row must not present the agency number as
    the way in.** I am flagging this as a required correction rather than writing the DSO name
    into the row myself, because neither cited source states the route — which is itself the
    finding: **the operator does not publish how to get in.**
  - **⚑ THE SERVICE SET IS RESIDENTIAL-LED, AND THE ROW LEADS WITH RESPITE THAT THE OPERATOR DOES
    NOT MENTION.** The register's index-derived framing is *"Indexed under **10276 Respite Care
    Facilities for Adults with Disabilities**"* and the rationale says *"day/community supports
    and **adult respite**"*. The operator's own page describes **three** things and respite is not
    among them: **residential opportunities** (*"Aldaview operates residential homes in
    neighborhoods in the New Hamburg and surrounding areas"*, *"a 'family like' environment"*),
    **supported independent living** (*"Supports are provided weekly… laundry, groceries, and meal
    preparation"*), and **community participation supports**. The finder's own hedge — *"MEDIUM on
    whether the respite is purchasable vs allocated — the record does not carry a Fees field,
    which is itself a finding"* — was pointing at exactly this. **Lead with residential and SIL;
    treat respite as unconfirmed.**
  - **⚑ CATCHMENT: the operator is broader than the index.** wwhealthline says Area Served
    *"**Wilmot and area**"*; the operator says *"residential homes in neighborhoods in **the New
    Hamburg and surrounding areas**"*. Neither is a municipality list. Do not write "Wilmot only".
  - **Confirmed exactly:** New Hamburg location, the developmental-disability population, the
    activity list (workshops, service clubs, fitness/hiking/sports, employment search,
    volunteering, arts and crafts, social activities), and 519-662-5174.
- **Catchment, per municipality:** **Wilmot ✓** (New Hamburg, first-party). "Surrounding areas" is
  the operator's own hedge and is **not** resolvable to municipalities from either source — say so
  rather than guessing. ⚑ This is still the batch's only developmental-services provider based
  **inside a township**, which is the reason the row matters.
- **Dated facts:** none.
- **Phone ledger:** the intake route (agency vs DSO), and whether purchasable respite exists →
  519-662-5174.

---
### W121 Brain Injury Association Waterloo Wellington (BIAWW)
- **VERDICT:** SHIP-WITH-CORRECTION — ⚑ **the carried postal code is wrong and the hours are wrong**
- **Six tests:**
  1. *Entity* — own domain + a healthline record (213743, 6-digit). Two backends. PASS.
  2. *URLs* — ⚑ I reproduce the finder's finding: **`biaww.com` → 301 → `https://www.biaww.org/`**,
     200 (194,092 B, read). PASS. ⚑ **But see the email correction — the redirect does NOT mean
     the `.com` is dead.**
  3. *Catchment* — healthline: *"Waterloo Region and Wellington County areas"*. The org's own name
     says the same. Not resolved to municipalities by either source.
  4. *In-population* — PASS: *"adults living with the effects of an acquired brain injury"*, plus
     a distinct **Caregiver Programs** stream (its own nav section: *Caregivers · Caregiver Program
     for Parents · Family Caregivers: Introduction to Brain Injury*) — which is directly this
     project's user and is the best thing in the row.
  5. *Contact* — **226 747-6246** confirmed first-party. ⚠ address and hours corrected below.
  6. *Current operation* — ⚠ **mixed.** The footer reads *"**Copyright 2024**"*, but the site's own
     Events archive is labelled *"2024/2025/2026"* and the healthline record says *"last completely
     updated April 20, 2026"*. Maintained, unevenly. MEDIUM.
- **What moved:**
  - **⚑ POSTAL CODE — both sides quoted, and the index is wrong:**
    - **Finder / register (from wwhealthline 213743):** *"41 River Rd E, Unit 1, Kitchener, ON
      **N2B 3G3**"*.
    - **BIAWW's own site, twice, in the header block and again in the footer:** *"**1-41 River Rd.
      E., Kitchener, On N2B 2G3**"* and *"1-41 River Road East, Kitchener, ON **N2B 2G3**"*.
    **N2B 2G3, not N2B 3G3.** A postal code is what a mapping app routes on and what a
    Wheelchair-taxi booking uses. First-party wins.
  - **⚑ HOURS — the index says walk in, the org says call first:**
    - **Finder / register:** *"Mon 10am-4pm"*.
    - **BIAWW's own site:** *"**Our staff are working flexible hours. If you are planning to drop
      by, please call ahead to make sure we're here!**"*
    Shipping "Mon 10am-4pm" sends someone with a brain injury on a trip to a locked door.
  - **⚑ THE EMAIL AND THE WEBSITE ARE ON DIFFERENT DOMAINS, AND "STORE THE .ORG" WOULD BREAK THE
    EMAIL.** The finder's instruction — *"the index publishes the `.com`; **store the `.org`**"* —
    is right **for the website only**. I checked DNS: **`biaww.com` has an MX record
    (`biaww-com.mail.protection.outlook.com`); `biaww.org` has NO MX record at all.** So
    `info@biaww.com` is the live mailbox and `info@biaww.org` would bounce. **Website `.org`,
    email `.com`** — and the row must say so, or a future "consistency" fix will break it.
  - **The programme set is far richer than the healthline extract and the row should say what is
    actually offered.** From BIAWW's own navigation: **Survivor Programs** (Art Programs — greeting
    cards, Unmasking Brain Injury, acrylic paint pouring, fused glass, ceramics, brain art;
    **Brain Connect / Device Program**, Tech Talks, Tech Guides, Tech Videos; **Fraud Awareness and
    Financial Literacy**; Brain Makers), **Support Groups** (drop-in groups, **Peer Support
    Program**, **Young Brain Circle** with stress management, pain management, social relationships
    and communication, apps and technology, mindfulness), **Caregiver Programs** (three named),
    and **Community Programs** (Lidz on Kidz helmets and education by grade band, **Seniors-Brain
    Link**, an **IPV Program**). A **Device Program** and a **fraud/financial-literacy** stream for
    ABI survivors are unusual and are exactly the kind of thing families never find.
  - **Confirmed exactly:** the ABI population and eligibility, the peer-support and art-therapy
    streams, Lidz on Kidz, *"Varies per program"* on cost, and 226-747-6246.
- **Catchment, per municipality:** Waterloo Region **and** Wellington County per both sources —
  **not resolved to municipalities by either.** The single office is in **Kitchener**. Do not
  write "all seven"; write "region-wide by the organisation's own description, one Kitchener
  office, township reach unverified".
- **Dated facts:** none. The © 2024 footer against a 2026 events archive is a currency caveat to
  carry, not a date to ship.

---

### W126 Vision Loss Rehabilitation Canada — Kitchener
- **VERDICT:** SHIP-WITH-CORRECTION — ⚑ **the register invites a family to "walk into" an
  appointment-only office**
- **Six tests:**
  1. *Entity* — ⚑ **the register cites ONE witness (wwhealthline 208459) and carries NO url field
     at all.** I supplied the second: VLRC's own national location list. PASS **after** my work,
     not as submitted.
  2. *URLs* — ⚑ **the row has none, and the domain in its contact field is not a website.**
     `vlrehab.ca` **has no A record and does not resolve to a site**; the live web domain is
     **`visionlossrehab.ca`** (200). ⚠ **Do not "fix" the email to match:** `vlrehab.ca` **does**
     have an MX record (`vlrehab-ca.mail.protection.outlook.com`), so `info@vlrehab.ca` is a live
     mailbox on a domain with no website. Both facts must be in the row.
     Verified page: `https://visionlossrehab.ca/en/locations` 200, Ontario section read in full.
  3. *Catchment* — a Kitchener office within VLRC's national network. Not stated as a catchment by
     either source; VLRC serves by referral across Ontario.
  4. *In-population* — PASS: *"Rehabilitation and healthcare services for people with low
     vision"*, independent-living and assistive-device training.
  5. *Contact* — **1-844-887-8572** and **fax 519-742-4003** confirmed first-party. ⚑ **Note what
     this means: every Ontario VLRC office publishes the same national toll-free number.** There
     is **no local Kitchener phone.** The office is local; the intake is not.
  6. *Current operation* — listed on VLRC's own current national locations page. PASS.
- **What moved:**
  - **⚑ THE MOST CONSEQUENTIAL CORRECTION IN THIS ROW. Both sides quoted:**
    - **Finder / register:** *"a real staffed office with a street address, hours"*, hours
      *"Mon–Fri 8:30am–4:30pm"*, and — in the `already_carried` note — *"**A Waterloo family now
      has a local VLRC office to walk into**"* for a new CNIB Card application.
    - **VLRC's own locations page, for Kitchener and for every one of its Ontario offices:**
      *"Hours: **Services by Appointment**, Monday to Friday, 8:30 - 4:30."*
    **You cannot walk in.** The register's sentence is an explicit invitation to do the one thing
    the source rules out, and it is attached to a *carried* row (`prog_cnib_card`) — so the error
    would propagate. Correct to: *"a VLRC office at 31 Kingsbury Dr, Kitchener; **services by
    appointment only**, Monday to Friday 8:30–4:30 — call 1-844-887-8572 to arrange."*
  - **Address, minor but worth matching the source:** the finder has *"Unit 113"*; VLRC publishes
    *"**Suite 113**"* — **31 Kingsbury Dr, Suite 113, Kitchener ON N2A 0K5**. Both resolve; use the
    operator's.
  - **The accessibility details are single-witness and must stay attributed.** *"Braille labelling
    of rooms and talking elevators"* and wheelchair accessibility appear **only** on the healthline
    record, not on VLRC's own page. Keep them, credit them.
  - **Confirmed exactly:** the Kitchener street address, the toll-free number, the fax, the
    low-vision population and the service description; and that VLRC's own Ontario list contains
    Kitchener alongside Halton/Peel (Mississauga) and Hamilton — i.e. the finder's "sibling of
    `loc_vlro_halton_peel`" instruction is exactly right and I confirm the sibling relationship
    from the operator's own page.
- **Catchment, per municipality:** the Kitchener office is the nearest VLRC site for all seven
  municipalities, but **VLRC publishes no catchment** — service is by referral and appointment,
  and the same national line serves everyone. Write "nearest office", not "serves Waterloo Region".
- **Dated facts:** none.

---

### W131 Lisaard & Innisfree Hospice
- **VERDICT:** SHIP-WITH-CORRECTION — the finder's correction is **confirmed**, and the catchment
  it was missing is the best fact on the page
- **Six tests:**
  1. *Entity* — own domain + **Registered Charity #87274 9536 RR0001** + a healthline record
     (218650). PASS.
  2. *URLs* — `lisaardandinnisfree.com/` 200 (102,619 B) · `/faqs-2/` 200 (11,111 chars text, read
     in full). Both checked separately. PASS.
  3. *Catchment* — ⚑ **published, unusual, and absent from the register** — see below.
  4. *In-population* — PASS, with an honest caveat: the hook is **life-limiting illness**, not
     disability. It is in-scope as end-of-life care that a disabled person or their caregiver will
     need; it is not disability-keyed and the row should not imply it is.
  5. *Contact* — `intake@lisaardandinnisfree.com` · **519-208-5055 x253** (labelled on the page as
     the number for help *navigating the referral system*, not for self-referral — the label read
     matters here and the finder got it right). PASS.
  6. *Current operation* — live FAQ carrying a current PHIPA/PIPEDA privacy statement and a MAiD
     section; healthline *"last completely updated May 27, 2026"*. PASS.
- **What moved:**
  - **THE FINDER'S CORRECTION IS CONFIRMED VERBATIM, BOTH SIDES.** The healthline record 218650
    says *"Application: **Call · no referral required**."* The org's own FAQ says: *"**All
    referrals for hospice palliative care will be completed through a patient's physician, nurse
    practitioner, or through a specific community service provider such as Ontario Health
    atHome.** Because referrals are triaged daily, one of our Clinical Resource Nurses will call
    the patient and/or their family… When a bed becomes available, our Clinical Resource Nurse
    will again reach out to the patient to offer a bed."* The finder was right; ship the
    first-party route.
  - **⚑ AND THE CATCHMENT — WHICH THE REGISTER LEAVES BLANK — IS CAREGIVER-ANCHORED, WHICH IS
    EXTRAORDINARY FOR THIS PROJECT.** Verbatim, its own FAQ: *"**Do residents have to live in the
    Region of Waterloo to access care at Lisaard & Innisfree Hospice? The short answer is, no. If
    the primary caregiver or family members live in the Region of Waterloo, you're eligible for a
    referral.**"* The eligibility follows **the caregiver's** address, not the patient's. A family
    caring at a distance — the commonest hard case — is explicitly covered, and the row said
    nothing about catchment at all.
  - **Bed counts, uncarried and decisive when someone is waiting:** *"**Lisaard House has six
    private rooms, and Innisfree House has ten**"* — sixteen beds for the region. That is the
    context for *"When a bed becomes available…"* and for the offer-and-decline mechanic (*"patients
    may decide that staying in their current location and remaining on the list for the next
    available bed is the best choice"*).
  - **Uncarried practicalities:** all rooms private with ensuite, mini-fridge, patio doors; the
    staff mix (nurses, PSWs, social workers, **music therapist**, bereavement coordinator,
    spiritual care, pet therapy) with **four palliative physicians on one-month rotations, visiting
    twice weekly with 24-hour coverage seven days a week**, and **150+ volunteers**; *"a valid
    Ontario Health Card, paperwork for any applicable Powers of Attorney, medications, toiletries
    and some clothing"* to bring; overnight family stays welcome with notice; pets may visit with
    a waiver; a privacy-code system (*"only individuals with that code may receive phone
    updates"*) that a family needs to know about before they call for news.
  - **Confirmed exactly:** the cost quote (*"no overall charge… there may be some expenses"* —
    medical transport, medication not covered by ODB or third-party insurance, personal care
    items), both addresses (**Lisaard House, 990 Speedsville Road, Cambridge**; **Innisfree House,
    2375 Homer Watson Boulevard, Kitchener N2P 0E9**), *"both locations are accessible by Grand
    River Transit"*, and free accessible parking at both.
- **Catchment, per municipality:** **all seven ✓ — and beyond**, by the org's own rule: a referral
  is available if the **patient _or_ the primary caregiver / family** lives in Waterloo Region.
  Houses are in Cambridge and Kitchener; both are on GRT routes, which matters for
  North Dumfries (MobilityPLUS serves Cambridge, W071) but not for Wellesley/Wilmot/Woolwich,
  whose Kiwanis service is township-anchored (W006).
- **Dated facts:** none.

---
### W141 Assisted Snow Clearing Program — City of Waterloo
- **VERDICT:** SHIP-WITH-CORRECTION — ⚑ **an income test and a rationing rule are both missing**
- **Six tests:**
  1. *Entity* — City of Waterloo. PASS.
  2. *URLs* — `waterloo.ca/home-and-property/snow-removal-and-leaf-collection/apply-for-snow-clearing-help/`
     200 (64,971 B, read in full) · sibling `/sidewalk-snow-removal/` 200 (65,683 B). PASS.
  3. *Catchment* — *"live in the City of Waterloo"*. City only. PASS.
  4. *In-population* — PASS: *"be 65 or older, or have a disability that prevents snow removal,
     **or live with someone who does**"*. The finder is right that the third clause is broader
     than Kitchener's and lets a caregiver household qualify through the person they care for —
     that is a genuinely good catch and it holds.
  5. *Contact* — `snowclearingassistance@waterloo.ca` · **519-886-1177 ext. 27248**. ⚠ Label check:
     the page prints this pair **twice**, once for *"If you are already receiving snow clearing
     assistance and have questions about your service"* and once under *"Get help with your
     application"*. So it serves both existing clients and applicants — the finder's use is
     defensible, and the row should carry both labels rather than either alone. PASS.
  6. *Current operation* — the page distinguishes the closed 2025–2026 season from a 1 September
     reopening, i.e. it has been touched since the season ended. PASS.
- **What moved:**
  - **⚑ THE INCOME TEST IS ABSENT FROM THE ROW AND IT IS A HARD GATE.** The page: *"You must meet
    **all** general **and income** requirements… **Income requirements: single household: annual
    income of $32,894 or less; two or more people: annual income of $46,000 or less.**"* The
    register's `disability_hook` field lists the four general requirements and stops. **A person
    on ODSP with a working spouse can be over $46,000 and ineligible.** This is the single biggest
    omission in the row.
  - **⚑ AND ELIGIBILITY DOES NOT GET YOU IN.** *"**Space is limited**, so we review applications in
    the order we receive them: **meeting the eligibility rules does not guarantee a spot**; if the
    program is full, we will add your name to a **waiting list**."* The row promises a free
    service; the City promises a queue.
  - **⚑ WHAT IS *NOT* CLEARED IS WHAT A DISABLED RESIDENT MOST NEEDS CLEARED.** The finder has the
    inclusions right (*"sidewalks on your property, the driveway apron… windrows"*) but omits the
    exclusions, verbatim: *"**We do not clear: the rest of the driveway; paths leading to entry
    points; porches or decks.**"* **The path from the door to the cleared sidewalk is excluded.**
    For a wheelchair user or someone with a mobility impairment that is the decisive fact, and the
    row as written implies the opposite.
  - **⚑ THE FALLBACK FOR PEOPLE WHO FAIL THE INCOME TEST IS ON THE PAGE AND UNCARRIED:** *"The city
    also has a **fee-based snow removal program managed by Home Support Services. Call
    519-579-6930** to learn more or to join the waiting list."* A third number, a different body,
    and the only answer for a disabled homeowner over the income line.
  - **Confirmed exactly:** the four general requirements including the ownership/no-rental-income
    rule, and the accessibility-accommodation route the finder rightly flagged as unusual —
    *"Contact the city if you need: accessibility accommodations; translation; help filling out
    the form; help applying without computer or internet access."* That last clause matters for
    the paper-intake population the batch keeps running into.
- **Catchment, per municipality:** **City of Waterloo ✓ only.** Kitchener runs its own (intake
  handed to Community Support Connections in fall 2025 per the finder — not re-verified by me).
  Cambridge, North Dumfries, Wellesley, Wilmot, Woolwich ✗ from this row. ⚑ **And see W081: Elmira's
  programme has just been abolished, so the township side of this axis is now worse, not better.**
- **Dated facts (today is 2026-08-22 — the reopening is TEN DAYS AWAY):**
  *"Applications for the **2025–2026** program are now closed. Applications will **reopen for next
  winter on September 1**."* Write it as *"the 2025–2026 intake is closed; applications for winter
  2026–2027 open on 1 September 2026"* — a row that says only "closed" is wrong from 1 September,
  and a row that says only "apply online" is wrong today. **Both windows, one sentence.**

---

### W146 EarlyON On-Site Services — the disability layer inside EarlyON
- **VERDICT:** SHIP-WITH-CORRECTION — the best find in the batch, and the count is short
- **Six tests:**
  1. *Entity* — YMCA of Three Rivers (EarlyON lead agent for Waterloo Region, named as such on the
     Region's own page, W061). PASS.
  2. *URLs* — `earlyyearsinfo.ca/waterloo/on-site-services/` 200 (88,459 B / 9,948 chars text, read
     in full). PASS.
  3. *Catchment* — ⚑ **the site is NOT Waterloo-only, and the row does not say so** — see below.
  4. *In-population* — PASS, and this is the row that carries the disability hook the parent
     EarlyON row (W061) does not have. KidsAbility, Special Needs Resourcing, Monarch House
     screening, the WRFN Family Resource Coach and Quick Response Counselling are all
     developmental/mental-health services delivered on site.
  5. *Contact* — per partner, each with its own booking route (JotForms) and, for Public Health,
     `phnnt@regionofwaterloo.ca` / 519-575-4400 ext. 5897. PASS.
  6. *Current operation* — `modified` **2026-08-18**, four days before this check, and every
     booking link resolves. Strongest currency in the batch. PASS.
- **What moved:**
  - **⚑ THE COUNT IS WRONG — IT IS NINE NAMED ON-SITE SERVICES, NOT SEVEN.** The finder wrote *"a
    single page carries **seven** named clinical/navigation partners"*. The page's own service
    filter lists: **Breastfeeding Buddies · Children's Resource Consultant · Early Years and Child
    Care Navigators · Family Resource Coach · Kinder Cookers · Monarch House Screening Clinics ·
    Public Health Neighbourhood Nurses · Quick Response Counselling · smallTalk** — nine — and
    **Special Needs Resourcing** appears in the page prose but **not** in the filter, so it cannot
    be found by filtering. The missed one that matters is **Children's Resource Consultant**, a
    distinct disability-relevant role the finder's list does not contain.
  - **⚑ THE SITE COVERS PERTH/STRATFORD AS WELL AS WATERLOO, AND A FAMILY WILL LAND ON THE WRONG
    SITES.** The location filter offers *"All Regions / Online / **Stratford** / Waterloo"* and the
    location list includes **EarlyON at Stratford Education and Recreation Centre (SERC)**,
    **EarlyON at Stratford YMCA**, **EarlyON at Anne Hathaway Public School** and **EarlyON at the
    Commons at Huron-Perth Children's Aid Society**. `earlyyearsinfo.ca` is a **YMCA of Three
    Rivers** property spanning two service-system areas. Any row citing it must say "filter to
    Waterloo", or a Kitchener parent will be offered an appointment in Stratford.
  - **⚑ AN UNCARRIED SERVICE ON THE SAME PAGE, AND IT IS THE ONE FAMILIES ASK ABOUT MOST.** The
    Neighbourhood Nurses do **dental**, verbatim: *"**Dental health – Nurses can help you figure
    out if you are eligible for dental coverage.** They can provide information on dental care
    options."* W066 carries only the childhood-development function. Dental access for a
    low-income disabled child is a standing gap in every area we cover.
  - **Confirmed exactly, word for word:** the KidsAbility **SmartStart Hub for Waterloo Region**
    designation and the *"birth to 18 (or until age 21 if attending a publicly funded school in our
    area)"* extension; the 45-minute Intake Social Worker appointment and the *"this is not a
    therapy assessment"* caveat; the SNR drop-in description; Monarch House's free 15–30 minute
    screening with **LookSee checklist**; the WRFN Family Resource Coach scope (*"all families
    impacted by special needs; with or without a diagnosis"*); and Quick Response Counselling's
    age rules (*"Children/youth ages 12 or over may attend the appointment on their own… Youth must
    be 16 years of age or older to enter EarlyON without an adult. The parent or legal guardian for
    children ages 11 and under may attend with or without their child"*) — the finder had the 12+
    and 16+ rules and not the 11-and-under one.
  - **Quick Response is delivered by Woolwich Counselling Centre "through a partnership with
    **Camino Wellbeing + Mental Health**"** — the second independent witness for the
    Carizon→Camino rename that W101's page has not caught up with.
  - **The finder's own hedge on Monarch House is right and should stay**: it is a **private (CBI
    Health)** clinic, but *this* clinic is free and hosted inside the CMSM-funded EarlyON.
- **Catchment, per municipality:** the on-site services rotate across EarlyON sites, and per W184
  every municipality has at least one site — **Kitchener ✓ (4 sites) · Waterloo ✓ (2 + Virtual) ·
  Cambridge ✓ · North Dumfries ✓ (Ayr) · Wellesley ✓ · Wilmot ✓ (Baden) · Woolwich ✓ (three:
  Elmira, Breslau, St. Jacobs)**. **But which on-site service visits which site is scheduled, not
  fixed** — the row must not promise KidsAbility intake in Wellesley without checking the calendar.
- **Dated facts:** none fixed; the schedule is the dated part and lives behind the site's own
  date filter. Point at the filter; do not freeze a schedule into a row.

---

### W151 GRT Township Transit Strategy — new/improved service for the four townships
- **VERDICT:** SHIP-WITH-CORRECTION — ⚑ **"Council has approved" overstates a report that says
  "For information", and the launch date is the row**
- **Six tests:**
  1. *Entity* — Region of Waterloo, Transportation Services / Transit Services. PASS.
  2. *URLs* — report PDF `pub-regionofwaterloo.escribemeetings.com/FileStream.ashx?DocumentId=17691`
     200 (116,599 B, **3 pages, extracted and read in full**) · parent agenda `Meeting.aspx?Id=8401ca6c…`
     200 (192,739 B). Both separately verified. PASS.
  3. *Catchment* — **North Dumfries and Wellesley** (new fixed routes + on-demand); **Wilmot and
     Woolwich** (improved services). Confirmed verbatim. PASS.
  4. *In-population* — a **universal** service with an explicit abilities framing, verbatim: *"new
     and improved transit services connect Township residents of **all ages, abilities, and
     incomes** to community services and local jobs across Waterloo Region."* Per the brief's rule
     a universal service is not an absence and this is what the family needs. PASS as
     disability-relevant, not disability-keyed — and the row should say which.
  5. *Contact* — n/a (a service-level change, not an application). Report authors named: Kevan
     Marshall, Doug Spooner, Mathieu Goetzke.
  6. *Current operation* — report **TSD-TRS-26-005, dated 2 June 2026**, on that day's
     Sustainability, Infrastructure and Development Committee agenda. PASS.
- **What moved:**
  - **⚑ "APPROVED" — both sides quoted:**
    - **Finder / register rationale:** *"**Regional Council has approved** new Grand River Transit
      service for the two townships that today have no GRT fixed route at all."*
    - **The report itself, section 1:** *"**1. Recommendation — For information.**"* And section 4:
      *"GRT **applied** to the Ontario Transit Investment Fund (OTIF) in December 2025 to introduce
      new fixed routes and on-demand services for North Dumfries and Wellesley, and improved
      services for Wilmot and Woolwich (**TSD-TRS-25-009**)."*
    This June 2026 report **approves nothing** — it is a delay notice on a plan whose approval sits
    in an earlier report (TSD-TRS-25-009) that this row does not cite. Write *"a service plan the
    Region has applied to fund"*, not *"Council has approved"*.
  - **⚑ AND THE LAUNCH IS NOT MERELY LATE — IT IS UNSCHEDULED.** Verbatim: *"Implementation of
    GRT's township transit service plan **depends on funding from the Ontario Transit Investment
    Fund (OTIF)**. **With no announcement made as of yet, service launch will be delayed until fall
    2027.**"* And: *"GRT has consulted with the provincial team administering the OTIF program. The
    team has reported there is **no immediate timeline for a decision** on our funding
    application."* So "fall 2027" is itself contingent. The finder's *"pushed back a full year"* is
    arithmetically right (fall 2026 → fall 2027) but reads as a firm new date, and it is not one.
  - **Confirmed exactly:** the four-township split, the strategic-plan quote, and the OTIF terms —
    *"OTIF provides an average of **50% operational funding** for rural transit services for up to
    five years, with up to **80% funding in the first year**."*
  - **Uncarried context from the same report:** the plan is tied to the Region's Strategic Plan
    pillars *Homes for All*, *Climate-aligned Growth* and *Equitable Services and Opportunities* —
    which is why it is framed around abilities and incomes at all.
- **Catchment, per municipality:** **North Dumfries** and **Wellesley** — new fixed + on-demand
  (today they have **no GRT fixed route**, independently confirmed for Wellesley on the Township's
  own page, W006). **Wilmot** and **Woolwich** — improvements to existing service. Kitchener,
  Waterloo, Cambridge — unaffected.
- **Dated facts (today is 2026-08-22 — nothing has launched and nothing is guaranteed):**
  - Applied to OTIF **December 2025**; intended launch **as early as fall 2026** — **that window
    has effectively passed and must never be shipped as upcoming.**
  - **"service launch will be delayed until fall 2027"**, with **no provincial decision timeline**.
    Write: *"As of the Region's report of 2 June 2026, the new township service has not launched.
    The Region is waiting on a provincial OTIF funding decision for which there is no announced
    timeline, and the earliest launch stated is fall 2027."* That sentence reads true today and
    still reads true in fall 2027 whether or not it happens.
  - ⚑ **The practical consequence, which is what a family needs:** until then, **Wellesley and
    North Dumfries have no GRT fixed route**, and specialized transit is the only public option —
    **Kiwanis Transit for Wellesley/Wilmot/Woolwich (W006), MobilityPLUS for North Dumfries
    (W071), with no Sunday service on the MobilityPLUS side.**

---
### W157 Counselling Collaborative of Waterloo Region (CCWR)
- **VERDICT:** SHIP-WITH-CORRECTION (completion — the register's `contact` field is truncated
  mid-sentence and the missing part is the whole catchment answer)
- **Six tests:**
  1. *Entity* — own domain, six named member charities each with its own address and phone, and a
     third-party citation in **WRDSB's Special Education Plan 2025-2026**. PASS, strongly.
  2. *URLs* — `counsellingwr.ca/` 200 (93,850 B, read in full) · `/autism-mental-health-services/`
     200 (84,128 B, read in full). Both checked separately. PASS.
  3. *Catchment* — see below; now fully resolved per municipality.
  4. *In-population* — PASS, verbatim from the "We Can Help With" list: *"**Autism, ADHD,
     Neurodiveristy**"* [sic, the site's own typo] and *"**Coping with health concerns and
     disabilities**"*; plus a dedicated autism stream.
  5. *Contact* — **519-884-0000**, plus six member-agency numbers. ⚠ label correction below. PASS.
  6. *Current operation* — live intake form, current Quick Response hours, and a 2025-2026 WRDSB
     plan naming it. PASS.
- **What moved:**
  - **⚑ THE REGISTER'S `contact` FIELD ENDS AT "Member agencies, verbatim from the same page:" AND
    THEN STOPS.** The ingest truncated it. Here is what it cut, and it is the row's most useful
    content — **six agencies, five municipalities, six phone numbers:**
    - **Camino Wellbeing + Mental Health** — 400 Queen Street South, **Kitchener** — 519-743-6333
    - **Interfaith Counselling Centre** — 23 B Church Street, **New Hamburg (Wilmot)** — 519-662-3092
    - **Muslim Social Services Waterloo Region** — 480 Charles St. E, **Kitchener** — 226-240-8996
    - **Porchlight Counselling & Addiction Services** — 1315 Bishop St N, Unit 203, **Cambridge** — 519-621-5090
    - **Shalom Counselling Services** — 9 Avondale Avenue South, **Waterloo** — 519-886-9690
    - **Woolwich Counselling Centre** — 65 Memorial Avenue, **Elmira (Woolwich)** — 519-669-8651
  - **⚑ LABEL CORRECTION ON THE INTAKE NUMBER. Both sides quoted:**
    - **Finder / register:** *"Call our **Centralized Intake line** at 519-884-0000."*
    - **The page:** *"Contact information and electronic request forms are available by clicking
      the green tab, below: Click here to request counselling. **If you are unsure where you would
      like to receive service, or are unsure what the right service is for you, please call
      519-884-0000 to speak with an Intake Worker.**"*
    The page's **primary** route is the request form or contacting a member agency directly;
    **519-884-0000 is the "if you're unsure" line.** It is still the right number for a family who
    does not know where to start — which is most of them — but calling it "Centralized Intake"
    describes a single funnel the page does not describe.
  - **⚑ AN ENTIRE PROVINCIAL PROGRAMME IS IN THE NAVIGATION AND NOT IN THE ROW: "Ontario
    Structured Psychotherapy Program"** sits in CCWR's top-level menu alongside Quick Response.
    OSP is a publicly funded, no-cost provincial CBT programme. For a family that cannot pay, that
    is a different and better answer than a sliding scale, and it is missing.
  - **Confirmed exactly, word for word:** the six-agency partnership description and *"wherever you
    live in the region"*; the fee rule (*"fees are calculated based on your income and ability to
    pay… **No one is turned away based on an inability to pay for service**"*); the three payment
    options including **"Ontario Autism Core Funding (if you have been approved through OAP)"** —
    which is confirmed on the autism page and is, as the finder says, a *use* for OAP core funding
    that Layer 1 carries nowhere else; *"**Adults of any age, children and youth are all
    welcome**"*; and every one of the autism-stream training numbers (56 therapists, 17 in group
    therapy, 21 support staff, one certified clinical supervisor).
  - **Uncarried and practical:** *"**Intake interviews are held during regular business hours,
    Monday to Friday. Counselling appointments are offered throughout the week, including evenings
    and Saturdays**"*; and *"We offer services in **multiple languages**. We also have access to
    **interpreters** as needed."*
  - **Also on the autism page and worth carrying:** *"You may also be eligible for **other funding
    options**. These will be discussed at the time of Intake."*
- **Catchment, per municipality — now answerable, and it is not uniform:**
  **Kitchener ✓ (two agencies) · Waterloo ✓ · Cambridge ✓ · Wilmot ✓ (New Hamburg) · Woolwich ✓
  (Elmira)** have a member-agency office. **North Dumfries ✗ and Wellesley ✗ have none** — the
  collaborative's *"wherever you live in the region"* is a promise of service, not of a local
  office, and for those two townships (which also have no GRT fixed route, W006/W151) the nearest
  offices are in Cambridge and Elmira/New Hamburg respectively. **Say that; do not write
  "region-wide" and stop.**
- **Dated facts:** none. The WRDSB Special Education Plan **2025-2026 (amended July 2025)**
  citation is currency evidence with a year on it — cite it with the year.

---

### W162 Special Olympics New Hamburg (Wilmot)
- **VERDICT:** SHIP-THIN — ⚑ **and the published contact must NOT be shipped as the route**
- **Six tests:**
  1. *Entity* — a dedicated Special Olympics Ontario subdomain with New Hamburg-specific content;
     parent org corroborated by **Special Olympics Ontario Registered Charitable Number
     11906 8435 RR0001**, printed in the site's own footer. PASS for the parent; **the local
     community council is witnessed only by its own subdomain.** PARTIAL.
  2. *URLs* — `newhamburg.specialolympicsontario.ca/` 200 (176,131 B) · `/contact-us` 200 (read in
     full) · `/programs`, `/about-us` 200 per the finder; `/sports` 404. PASS.
  3. *Catchment* — **New Hamburg, Township of Wilmot**, in the site's own words: *"Dedicated to
     enriching the lives of individuals in **New Hamburg** with intellectual disabilities through
     the power of sport."* PASS.
  4. *In-population* — PASS: *"individuals with intellectual disabilities"*, with published age
     bands **Active Start (2-4)** and **FUNdamentals (7-12)** plus a full seasonal sport list
     (5-pin and 10-pin bowling, alpine skiing, bocce, basketball, figure skating, floor hockey,
     golf, multi-sport, powerlifting, rhythmic gymnastics, snowshoeing, soccer, softball, swimming,
     track & field). PASS.
  5. *Contact* — ⚑ **FAIL, and this is the verdict.** I reproduce the finder's finding exactly:
     the Contact Us page is an **unfilled template** — *"Community Coordinator/Chair — **Jane Smith
     - community.coordinator@specialolympicsontario.ca**"* followed by **seven rows reading
     literally "Name - Email"** (Volunteer Coordinator, Secretary, Communication & Support,
     Treasurer, Events & Fundraising, Sports & Competition, Social Media Coordinator, Athlete
     Representatives). **There is no real person and no local phone number.**
  6. *Current operation* — ⚑ **WEAK, and unchanged from the finder's assessment.** No dated
     artifact anywhere on the site. The subdomain, the New Hamburg-specific copy and the
     New Hamburg land acknowledgement (*"Treaty 3, 1792"*) show the community **was constituted**;
     nothing shows it **currently runs**. I looked for an independent witness: Special Olympics
     Ontario's own `/communities/` page is a JavaScript picker with no static list, so it neither
     confirms nor refutes. Not settled.
- **What moved:**
  - **⚑ THE ROW MUST NOT PUBLISH "Jane Smith / community.coordinator@specialolympicsontario.ca" AS
    THE ROUTE.** "Jane Smith" is placeholder text. Sending a family to a placeholder is worse than
    sending them nowhere, because it looks like a working answer. **The honest route is Special
    Olympics Ontario's provincial athlete-registration intake**, with the New Hamburg community
    named as the local club to ask for.
  - **The finder's `medium` and its own note — *"existence high, currency weak… flagged for
    verifier phone check"* — is exactly right and I am confirming it rather than upgrading it.**
    This is a case where the register's self-assessment was better calibrated than a
    `high`-confidence row would have been.
  - **The finder's subdomain-probe result is worth keeping as a verified absence at township
    grain**: `elmira.`, `wilmot.`, `northdumfries.`, `ayr.`, `wellesley.`, `woolwich.`,
    `waterloo.`, `kitchener.` and `waterlooregion.` **do not resolve**, so the Special Olympics
    footprint in this region is exactly three communities — **KW, Cambridge and New Hamburg**.
    ⚠ Name the method (subdomain probe) and the grain (Special Olympics Ontario community
    subdomains) in the absence note, per the brief.
  - **Cost is not published** anywhere on the site — confirmed, not moved.
- **Catchment, per municipality:** **Wilmot ✓ (New Hamburg)** by the site's own words. Whether it
  draws from surrounding townships is not published. North Dumfries, Wellesley and Woolwich have
  **no Special Olympics community of their own** — their nearest are New Hamburg, Cambridge or KW.
- **Dated facts:** none — and the absence of any dated artifact is the finding.
- **Phone ledger:** does Special Olympics New Hamburg currently run, which sports this season, and
  who the real community coordinator is → **Special Olympics Ontario provincial office** (the local
  page has no number to call).

---

### W167 John Howard Society of Waterloo-Wellington — Bail Verification and Supervision
- **VERDICT:** SHIP-THIN as **routing knowledge**, not as a disability programme
- **Six tests:**
  1. *Entity* — a member society of John Howard Society of Ontario, published on the provincial
     platform with its own local pages, two offices and a courthouse line. PASS.
  2. *URLs* — `johnhoward.on.ca/waterloo/services/adult-programs/` 200 (153,003 B) ·
     `/youth-programs/` 200 (159,027 B) · `/services/` 200 · `/contact/` 200 (read in full). ⚑ I
     reproduce both domain findings: **`jhswaterloo.ca` does not resolve at all** (`curl: (6)
     Could not resolve host`) and **`www.jhsww.ca` returns 200 with a 434-byte stub**. A
     domain-probe-only finder records this agency as dead; it is very much alive on a **path**.
     ⚑ **New:** the agency's own contact block publishes its canonical address as
     **`www.waterloo.johnhoward.on.ca`** — a subdomain form neither the register nor I had.
  3. *Catchment* — Waterloo Region and Wellington County; two Waterloo-Region offices. ⚑ The
     **employment arm is narrower** — see below.
  4. *In-population* — ⚑ **THIS IS THE VERDICT AND THE FINDER ASKED FOR IT EXPLICITLY.** The
     disability language is a **targeting clause, not an eligibility gate**: *"focusing special
     attention on the vulnerable population (indigenous, homeless, **mental health and
     addiction**)"* and *"Bail program staff… assist[] clients in addressing various issues
     including **mental health**, addictions, housing, employment and interpersonal supports."*
     Nothing restricts the programme to disabled people and nothing guarantees accommodation.
     Under the project's disability-relevance inclusion rule this **does not meet the
     disability-hook bar for a full row**. It *does* meet the bar for **routing knowledge**: a
     caregiver whose disabled adult child is arrested has, so far as this batch shows, **no other
     door in Layer 1**, and this one is real, staffed and free at the point of use. Ship thin, with
     the hook stated as targeting-not-gating, exactly as the finder framed it.
  5. *Contact* — confirmed first-party, and richer than the row: **Main Office 310 Charles Street
     East, Kitchener N2G 2P9 · t (519) 743-6071 · f (519) 743-9632 · e inquiries@jhsww.ca** ·
     **Cambridge Office 40 Ainslie Street South, Cambridge N1R 3K1 · t (519) 622-0815 · f (519)
     622-7043 · e ccc@jhsww.ca · www.cambridgecareerconnections.com** · **Courthouse Bail Line
     (226) 971-1833** · **Guelph Office — fax 519-836-9944 only, no phone and no address
     published**. PASS.
  6. *Current operation* — live pages on the provincial platform, a working PAR online-registration
     route, an AODA policy statement with a staffed extension. ⚠ **No page date is published**; the
     finder is right that the strongest current artifact is the staffed courthouse bail line.
     MEDIUM.
- **What moved:**
  - **⚑ THE ROW'S REFERRAL MAILBOXES ARE NOT ON THE CITED CONTACT PAGE. Both sides quoted:**
    - **Finder / register:** *"separate Waterloo/Guelph referral mailboxes — **`WRJHS@jhsww.ca`**
      for Waterloo Region, **`GJHS@jhsww.ca`** for Guelph/Wellington"*, and *"Waterloo Region
      referrals **WRJHS@jhsww.ca**"* as the route.
    - **`johnhoward.on.ca/waterloo/contact/`, the whole of its published email set:**
      **`inquiries@jhsww.ca`** (main office) and **`ccc@jhsww.ca`** (Cambridge). Neither WRJHS@ nor
      GJHS@ appears.
    The two mailboxes may be published on a services page, but **the row's headline route is not
    on the page the row cites**, and a bounced referral email in a bail matter is a serious
    failure. Cite the page that carries them or ship `inquiries@jhsww.ca`.
  - **⚑ AGE SPLIT — the org serves 12+, not 18+.** *"Youth Programs… individuals who were
    **between the ages of 12 and 17** at the time of the offence."* The row's `ages: adults 18+`
    is correct **for BVSP** but wrong for the organisation, and the row's name is the organisation.
    Scope the age to the programme.
  - **⚑ THE EMPLOYMENT ARM HAS A DIFFERENT, NARROWER CATCHMENT:** *"Employment Related Programs
    for adults and youth in the **Cambridge & North Dumfries area** through Cambridge Career
    Connections."* Catchment is per-arm, exactly as the London addendum warns.
  - **Uncarried accessibility route:** *"You may request a copy of JHSWW Accessibility Policy by
    contacting reception at 519-743-6071, **Ext. 210**"* and *"If another format is required to
    provide your feedback, please contact reception at 519-743-6071, Ext. 210."* An
    alternate-format route with a named extension.
  - **Confirmed exactly:** the vulnerable-population targeting quote, the bail-programme
    description, the delivery settings (*"in schools, police stations, churches, courthouses and
    various community-based settings"*), and the fee rules the finder collected — **PAR** *"fee for
    service… no one will be refused entry due to inability to pay"*; **Record Suspensions** and the
    federal **Adult Diversion Program** *"sliding scale according to income"*; **Aftercare** *"This
    is a free program."*
- **Catchment, per municipality:** offices in **Kitchener** and **Cambridge**; services delivered
  region-wide and in Wellington County. **Employment (Cambridge Career Connections): Cambridge and
  North Dumfries only.** BVSP is court-initiated, so its catchment is the courthouse's.
  North Dumfries ✓ (employment) · Wellesley, Wilmot, Woolwich — no office, no published outreach.
- **Dated facts:** none published — which is itself the currency weakness.
- **Phone ledger:** confirm the courthouse bail line is answered and that WRJHS@jhsww.ca is live →
  (226) 971-1833 / 519-743-6071.

---
### W173 Medically-tailored meals — Community Care Concepts
- **VERDICT:** EDIT — fold into the Community Care Concepts Meals on Wheels row; do not ship
  separately. ⚑ **And the URL scheme in the row will fail a link check.**
- **Six tests:**
  1. *Entity* — Community Care Concepts of Woolwich, Wellesley and Wilmot. PASS.
  2. *URLs* — ⚑ **`communitycareconcepts.ca` HAS NO WORKING HTTPS.** `https://` returns **000 — no
     TLS handshake at all**, on both apex and `www`. `http://` returns **200**. The page verified:
     `http://www.communitycareconcepts.ca/mow.htm`, read in full. **Any row must type the `http://`
     URL, and any freshness pass that probes `https://` will record this agency as dead.** This is
     the same shape as the Kiwanis `kiwanistransit.ca` finding in W006 — a live agency behind a
     broken domain configuration.
  3. *Catchment* — Woolwich, Wellesley, Wilmot (the organisation's own remit). Not restated on the
     Meals on Wheels page itself.
  4. *In-population* — PASS, and the finder's insight is confirmed verbatim: *"**Some special diets
     can also be accommodated such as diabetic, minced, low fat, low cholesterol, etc.** ask for
     details."* **"Minced" is a texture-modified (dysphagia) diet** — the finder is right that this
     is the most disability-specific word on the axis, and it is what a person with swallowing
     difficulty after a stroke, or with cerebral palsy, actually needs.
  5. *Contact* — **519-664-1900** (from the finder / Phase A; the Meals on Wheels page itself
     carries no number in the body). THIN.
  6. *Current operation* — ⚠ old-style static HTML with no date. The finder's *"frozen at 2015"* is
     consistent with what I see. WEAK.
- **What moved:**
  - **The disposition.** The finder's own note says it: *"**Already carried?** covered by the
    Community Care Concepts Meals on Wheels block above."* This is a **facet of an existing row**
    (the special-diets clause), not a separate service. Ship it as a field on the Meals on Wheels
    row — a row called "Medically-Tailored Meals" would imply a distinct programme that does not
    exist.
  - **⚑ THE HTTPS FAILURE (see test 2) is new and is the most operationally important thing here.**
  - **Uncarried operational facts on the same page, all of which a caregiver needs:**
    - **Lead time:** *"This can take approximately **two days** to set up and start with our
      program."* — the row is silent, and a discharge-planning caregiver needs it.
    - **Meal pattern:** *"Our hot meals consist of soup, salad, and entrée and dessert. **Hot meals
      are available Monday to Friday at lunch time. Frozen meals are available for evening and
      weekend meals.**"*
    - **⚑ A SAFETY-CHECK FUNCTION THAT IS NOT ABOUT FOOD AT ALL:** *"Meals on Wheels are delivered
      by volunteers that also provide friendly contact and a **security check** to clients who are
      homebound. **Meals will not just be left at your door for food safety reasons. If we have not
      been notified that you will not require a meal and there is no answer we will try to get in
      touch with you or an emergency contact to ensure that everything is all right.**"* For a
      person living alone with a disability this is a daily wellness check with an escalation
      path, and it is a stronger reason to sign up than the meal is.
    - **Cost is stated only as *"a minimal fee"*** — no figure published. The finder's
      "medium-low on the specific diet list" hedge should extend to the fee.
  - ⚠ **Do not conflate Community Care Concepts (CCC) with Community Support Connections (CSC).**
    They are different organisations with different territories, and this batch contains stale
    third-party copy that muddles them (VSWR's own links page, W189, describes CSC as serving
    *"Cambridge and surrounding areas"*).
- **Catchment, per municipality:** **Woolwich ✓ · Wellesley ✓ · Wilmot ✓** (the organisation's
  remit). **Kitchener ✗ · Waterloo ✗ · Cambridge ✗ · North Dumfries ✗** — those are Community
  Support Connections' territory. The Meals on Wheels page itself does not restate the catchment,
  so cite the organisation's remit, not this page.
- **Dated facts:** none — and the total absence of a date is the currency problem.
- **Phone ledger:** confirm the therapeutic-diet list (especially **minced/texture-modified**) and
  the current fee → **519-664-1900**. The finder said this must be done before it ships and I
  agree; the 2015-era page cannot carry a clinical diet claim on its own.

---

### W178 Epilepsy South Central Ontario (ESCO)
- **VERDICT:** EDIT `loc_epilepsy_sco` (catchment + service set + intake rule) — a substantial
  amendment to a carried row, not a new row
- **Six tests:**
  1. *Entity* — own domain + **Charitable Organization # 80288 6218 RR0001** printed in its own
     footer. PASS.
  2. *URLs* — `epilepsysco.org/programs-services/` 200 · `/about/areas-served/` 200 ·
     `/about/contact-us/` 200. All three read in full. ⚑ **See the method correction below — I
     reached all three with plain `curl`, not a browser.**
  3. *Catchment* — verbatim: *"Halton | Peel | Hamilton | Brantford | Haldimand-Norfolk |
     **Kitchener-Waterloo** | Guelph | **Cambridge** | and neighboring communities."* ⚑ Two of
     Waterloo's three cities are named; **the four townships and North Dumfries fall only under
     "neighboring communities"** — the finder's reading is exactly right.
  4. *In-population* — PASS: epilepsy across the lifespan, *"From early childhood through older
     adulthood."*
  5. *Contact* — **519-745-2112 (Kitchener-Waterloo / Guelph)** · main **905-450-1900** · fax
     905-820-9393 · `info@epilepsysco.org` *(general inquiries only)* · mailing address
     **250-A Lakeshore Road East, Mississauga ON L5G 1G9** · office hours Mon–Fri 9:00 a.m.–4:00
     p.m., **by appointment only**. ⚑ **But read the label — see the intake rule.** PASS.
  6. *Current operation* — ⚠ mixed, unchanged from the finder: current programme structure and
     recent-sounding routing rules, **footer still reads "© 2022"**. MEDIUM.
- **What moved:**
  - **⚑ METHOD CORRECTION, AND IT MATTERS BEYOND THIS ROW. Both sides quoted:**
    - **Finder / register:** *"**THE HOST NOW 403s EVERY NON-BROWSER CLIENT** — `curl` with a
      Chrome UA on `/wp-json/wp/v2/pages` returned the same 15,482-byte branded 403 page…
      re-verification of this row will need a browser."*
    - **What I measured:** `curl` **with a Chrome UA alone** does still 403. `curl` with a
      **complete browser header set** — `User-Agent` + `Accept` + `Accept-Language` + all four
      `Sec-Fetch-*` + `sec-ch-ua` / `-mobile` / `-platform` + `Upgrade-Insecure-Requests` —
      returned **200** on all three pages. **The block is header-shaped, not browser-shaped.**
      And the contrast is the useful part: **`wrfn.info` (Cloudflare) still 403s with the identical
      header set** (W086), and my Chrome leg timed out on it. So the calibration brief's single
      rule — *"A CDN 403s several Ontario nonprofits with a byte-identical ~15,482-byte body…
      **A browser clears it**"* — is **two different blocks with two different answers**: the
      15,482-byte branded 403 (`epilepsysco.org`, `vswr.ca`) yields to complete headers, and
      Cloudflare (`wrfn.info`) does not yield to headers and did not yield to my browser either.
      **That distinction should go into the standing toolkit** — it is the difference between a
      cheap re-verification and an expensive one, across every area.
  - **Every substantive quote in the register is confirmed verbatim** — the areas-served list, the
    *"around 40,000 individuals"* figure, the seven programme descriptions, the funding warning
    (*"our organization **operates without sustainable government funding**… there may be a
    **waiting period of up to one month** for certain services"*), and the intake rule in full:
    *"**Emails or calls about the following will NOT be responded to:** Client support services
    (e.g., counselling, seizure response plans, or **intake requests**) · Epilepsy education
    session bookings · **Sunny Days Camp registration or inquiries** · Family & Youth Conference
    registration or inquiries"* and *"**Phone calls asking for client intake or program info will
    be redirected to the proper online form.**"*
  - **⚑ SO THE PHONE NUMBER WE CARRY IS THE WRONG ROUTE FOR EVERY SERVICE A FAMILY WANTS**, exactly
    as the Waterloo calibration brief warns. The row must publish the **online forms** as the
    route — client support → `/programs-services`, education → `/programs-services/epilepsy-education`,
    camp → `/programs-services/sunny-days-camp`, conference → `/programs-services/family-youth-conference`
    — and carry 519-745-2112 only as a general-inquiry number, explicitly labelled as such.
  - **The navigable programme list is slightly larger than the row's prose**: **Counselling and
    Support Groups · EPI Buddy · Epilepsy Education · Family & Youth Conference · HOBSCOTCH ·
    Seniors Helping Seniors · Sunny Days Camp**. **EPI Buddy** and **Seniors Helping Seniors** are
    named programmes the register's description does not mention.
  - **The finder's starred insight holds and should be in the row:** *"Sunny Days Camp offers a
    safe, inclusive summer experience where **kids with epilepsy — and their siblings** — can have
    fun."* **A camp that takes siblings is a respite fact**, and families do not find it.
  - **No fees are published anywhere** — confirmed, not moved.
- **Catchment, per municipality:** **Kitchener ✓ · Waterloo ✓ · Cambridge ✓** — named. **North
  Dumfries · Wellesley · Wilmot · Woolwich — covered only by "and neighboring communities"**, which
  is not a catchment; do not assert them. ⚑ **And the carried row is currently worse than that:**
  `loc_epilepsy_sco` has `serves_municipalities = "Hamilton"`, which is wrong for every family in
  this region. **Extending that catchment is the single highest-value edit in this row.**
  There is **no Waterloo office** — the only address is the Mississauga mailing address, by
  appointment.
- **Dated facts:** none in the services. The **© 2022 footer** is the currency caveat. The finder's
  `wp-json modified 2026-05-26` on the contact page is second-hand to me and I did not re-measure
  it.

---

### W184 TWO ACTIVE EarlyON SITES MISSING FROM EVERY LIST, ONE OF THEM IN A TOWNSHIP
- **VERDICT:** SHIP-WITH-CORRECTION — ⚑ **independently reproduced from the API; the finding
  stands and gains a per-township site list**
- **Six tests:**
  1. *Entity* — the KEyON registration system, named by the delivery agent as authoritative:
     `earlyyearsinfo.ca/waterloo/earlyon-programs/` says *"the **most up-to-date information can
     always be found at www.KEyON.ca**."* PASS.
  2. *URLs* — `www.keyon.ca/` 200 (40,086 B) · `www.keyon.ca/api/site/sitesinfo` **200, 206,361 B,
     unauthenticated JSON, fetched and parsed by me** · `/api/site/getsitesformap` 200 (242,134 B).
     ⚑ I reproduce the TLS finding: **`https://keyon.ca/` without `www` fails with
     `tlsv1 unrecognized name`** — the apex has no certificate. **Use `www`.** PASS.
  3. *Catchment* — per site; now enumerated below.
  4. *In-population* — inherits EarlyON's 0–6 universal scope; the disability layer is W146.
  5. *Contact* — per site, from the API.
  6. *Current operation* — every Waterloo record carries `"isActive": true`. PASS.
- **What moved:**
  - **⚑ I RE-RAN THE API AND THE FINDING REPRODUCES EXACTLY.** `regionId: 68` returns **14
    records, all `isActive: true`** — eleven directory sites, **`Virtual Delivery` (siteId 302)**,
    and the two missing physical sites: **siteId 259 — EarlyON at Kingsdale Community Centre,
    72 Wilson Avenue, Kitchener, (519) 208-5333** and **siteId 559 — EarlyON at St. Jacob's Branch
    Library, 29 Queensway Dr., St. Jacobs, (519) 741-8585 x3001**. The finder's counts, ids,
    addresses and phones are correct in every particular. **323 sites across 30 `regionId`s**
    confirmed.
  - **⚑ THE PHONE TELL IS STRONGER THAN THE FINDER STATED, AND STILL NOT PROOF.** Twelve of the
    fourteen Waterloo records carry `(519) 741-8585` **with `phoneExtension: "3001"`**. Exactly two
    carry `(519) 208-5333` — **siteId 272 (Anishnabeg Outreach EarlyON Child and Family Centre,
    236 Woodhaven Road, Kitchener) and siteId 259 (Kingsdale)** — and **both of those carry
    `phoneExtension: null`**, i.e. they differ from the YMCA pattern on **two** fields, not one.
    Against that, the Region's own page says *"Anishnabeg Outreach operates the Indigenous-led
    Child and Family Centre"*, **singular** (W061). I am recording this exactly as the finder did:
    **strong evidence that Kingsdale is a second Anishnabeg-Outreach-operated site, asserted as
    evidence and not as fact.**
  - **⚑ THE FULL SITE LIST, WHICH THE REGISTER ROW DOES NOT CARRY AND WHICH IS THE ACTIONABLE
    OUTPUT** (siteId · name · address · city):
    227 EarlyON | Riverside · 250 William St · **Elmira (Woolwich)** ·
    228 EarlyON | Roger Street · 161 Roger St · **Waterloo** ·
    229 EarlyON | Cedar Creek · 55 Hilltop Dr · **Ayr (North Dumfries)** ·
    250 EarlyON | Water Street · 73 Water Street North · **Cambridge** ·
    254 EarlyON at Wellesley Recreation Complex · 1401 Queens Bush Road · **Wellesley** ·
    259 EarlyON at Kingsdale Community Centre · 72 Wilson Avenue · **Kitchener** ·
    262 EarlyON at Victoria Hills Community Centre · 10 Chopin Drive · **Kitchener** ·
    272 Anishnabeg Outreach EarlyON Child and Family Centre · 236 Woodhaven Road · **Kitchener** ·
    302 Virtual Delivery · 161 Roger St · **Waterloo** ·
    367 EarlyON at the Stork Family YMCA · 500 Fischer-Hallman Rd North · **Waterloo** ·
    369 EarlyON | St. Boniface · 225 Starlight Ave · **Breslau (Woolwich)** ·
    450 EarlyON | Oak Creek · 80 Tartan Ave · **Kitchener** ·
    559 EarlyON at St. Jacob's Branch Library · 29 Queensway Dr · **St. Jacobs (Woolwich)** ·
    618 EarlyON at Baden Public School · 155 Livingston Boulevard · **Baden (Wilmot)**.
  - **⚑ CONFIRMED IN THE FAMILY'S FAVOUR: Woolwich has THREE sites — Elmira, Breslau and
    St. Jacobs — not two.** The carried block's township line is wrong and the correction makes
    coverage better, not worse. **All four townships have a site**, and the pool's claim to that
    effect survives.
  - **The finder's honesty about the API's limits is correct and should be preserved**: the
    programme endpoints are account-gated (`/api/program/calendar-programs` 500,
    `/api/program/programsearch` 412, `/api/program/kiosk-programs` 404,
    `/api/site/sitedropdown` 404), **so the per-site programme SCHEDULE is not settled from
    KEyON**, and the finder correctly did not create an account.
  - **Standing-toolkit note, confirmed:** `www.keyon.ca/api/site/sitesinfo` is an **open,
    unauthenticated, multi-region Ontario EarlyON site register covering ~30 service-system
    areas**. It is worth registering as a reusable source for every future area, not just Waterloo.
- **Catchment, per municipality:** **Kitchener 4 sites · Waterloo 2 + Virtual · Cambridge 1 ·
  North Dumfries 1 (Ayr) · Wellesley 1 · Wilmot 1 (Baden) · Woolwich 3 (Elmira, Breslau,
  St. Jacobs).** Every municipality is covered.
- **Dated facts:** none. Site lists change — cite the API, not a frozen table, and re-pull on
  refresh.

---
### W189 Victim Services of Waterloo Region (VSWR)
- **VERDICT:** SHIP-WITH-CORRECTION as routing knowledge — ⚑ **"24/7" must come out of the row**
- **Six tests:**
  1. *Entity* — own domain, and a police-service email address (`victimservices@wrps.on.ca`) tying
     it to Waterloo Regional Police. PASS.
  2. *URLs* — `www.vswr.ca/services/client-eligibility/` 200 (read in full) · `www.vswr.ca/special-needs/`
     200 (read in full). ⚑ **Method correction, same as W178:** the finder recorded *"the whole
     host 403s every non-browser client… It yields to a real browser and nothing else."* **I
     reached both pages with plain `curl` using a complete browser header set** (no browser
     needed). ⚠ Separately, **`https://vswr.ca/` without `www` fails TLS** (`SSL_ERROR_SYSCALL`)
     while `https://www.vswr.ca/…` succeeds — **use `www`**, the same apex-certificate problem as
     `keyon.ca`. PASS.
  3. *Catchment* — Waterloo Region. Not restated per municipality on either page.
  4. *In-population* — victims of *"any crime or tragic circumstance"* — assaults, arson, break and
     enter, criminal harassment, domestic violence, family crisis, fraud, fire, grief and
     bereavement, hate crime, human trafficking, homicide, missing persons, motor vehicle
     collisions, robbery, sexual assault, sudden death, suicide. **Not disability-keyed**; in scope
     as routing knowledge for a disabled victim and for the exclusion below.
  5. *Contact* — **(519) 585-2363**, and read the label: it is published as *"**Office – Monday to
     Friday**"*. `victimservices@wrps.on.ca` — ⚑ **and read that label too**: on `/special-needs/`
     it is published as the address to **suggest a link for the directory**
     (*"Should you know of a link that should be added, please email it to…"*), **not** as an
     intake address. The finder listed it as a contact.
  6. *Current operation* — the site is live behind an active bot-protection CDN; the eligibility
     page is coherent. ⚠ **No published date**, and parts of the site are provably years stale —
     see below. MEDIUM.
- **What moved:**
  - **⚑ THE "24/7" CLAIM IS CONTRADICTED BY THE ORGANISATION'S OWN FOOTER. Both sides quoted:**
    - **Finder / register:** *"a **24/7** volunteer-delivered crisis-response service for victims
      of crime and tragic circumstance, region-wide."*
    - **VSWR's own site, in the contact block and repeated in the footer of every page:**
      *"**Please note: This is NOT an emergency response service. For emergencies please CALL
      911.** Office – **Monday to Friday** (519) 585-2363."*
    The published number is a **weekday office line**, and the organisation goes out of its way to
    say it is not an emergency service. ⚠ This is the mirror image of the failure the verifier
    brief cites (a crisis line wrongly corrected to "not an emergency service" when it *was*
    answered 24/7) — so I am being explicit: **I am not inferring; the organisation states both
    things itself, in its own footer, on both pages I read.** Crisis-response deployment is
    police-initiated at scene; that is consistent with a weekday office line for everything else.
    **Ship "Monday to Friday office line, not an emergency service — call 911 in an emergency."**
  - **THE EXCLUSION THE FINDER WAS AFTER IS CONFIRMED VERBATIM, AND THERE ARE FIVE OF THEM, NOT
    ONE:** *"Please note that there are situations that are beyond the services we are mandated to
    perform, are too dangerous to the volunteers or will not help victims to benefit. Examples of
    these are: Violent situations, domestic or otherwise, where the combatants have not been
    separated through arrest, detention or removal…; Victims who are utilising other services that
    provide crisis assistance; **Individuals experiencing an active mental health crisis will be
    directed to the appropriate service for direct care**; Victim Services will **not provide
    immediate on scene assistance if there is concern of substance abuse** — Victim Services will
    provide a follow-up at a future date; **Child victims of physical or sexual assault who are not
    under their parent's care and control fall under the mandate of Family and Children's
    Services**… children under sixteen years of age who are in their guardians care and control may
    be assisted."* The mental-health-crisis exclusion is the one the finder quoted; the substance-
    use and under-16 rules are equally operative and were not carried.
  - **⚑ AND A SERVICE THE ROW OMITS ENTIRELY: money.** The site's own service list includes the
    **Victim Quick Response Program** alongside crisis response, safety planning and a **Mobile
    Tracking System**; the footer describes VSWR as providing *"immediate crisis intervention,
    safety planning and **financial assistance** to victims of crime."* VQRP is a real provincial
    financial-assistance route and it is missing.
  - **The stale-content warning is confirmed with specifics.** `/special-needs/` still lists
    *"**Community Care Access Centre**"* — a body abolished in 2017 — pointing at
    `healthcareathome.ca`, and *"**Canadian Hearing Society**"*, renamed Canadian Hearing Services
    in 2019. **Treat the eligibility rules as current and the resource list as not**, exactly as
    the finder said.
  - **The "Hide Your Visit" escape route is confirmed** on every page — worth carrying, because it
    tells a caregiver the site is safe to open in a controlling household.
- **Catchment, per municipality:** Waterloo Region; not published per municipality. VSWR is tied to
  Waterloo Regional Police, whose jurisdiction is all seven, so region-wide is a fair reading —
  but say it is inferred from the police tie, not stated.
- **Dated facts:** none published. The absence of any date, on a site whose resource list contains
  a body dissolved nine years ago, is the finding.
- **Disposition note:** the finder proposed *"NOT A ROW: a quoted exclusion"*. I part-disagree.
  The **exclusion** is routing knowledge and should be carried as such. But VSWR also runs VQRP
  and safety planning, which a disabled victim can use — so carry it as a **routing/alias row with
  the exclusions and the corrected hours**, rather than dropping it to a note.

---

### W196 ⚠ A DIFFERENT CAMBRIDGE TAX DEFERRAL EXISTS, IT IS NOT THIS ONE, AND IT HAS ENDED
- **VERDICT:** SHIP-WITH-CORRECTION as a disambiguation note — ⚑ **and the live programme it warns
  you not to confuse it with is now fully quoted**
- **Six tests:**
  1. *Entity* — City of Cambridge Council. PASS.
  2. *URLs* — the register row carries **no URL**; the finder file cites
     `pub-cambridge.escribemeetings.com/FileStream.ashx?DocumentId=13152` (**377 pages, 645,335
     chars, read with pypdf by the finder**). I did **not** re-open that 377-page package — the
     confusion-hazard claim is verifiable from the *other* side, which I did check: the City's live
     tax page. PARTIAL, honestly stated.
  3. *Catchment* — City of Cambridge. PASS.
  4. *In-population* — ⚑ **the finder is right: the 2025 tariff deferral has NO disability hook.**
     It was *"property tax relief measures… to eligible residents **and businesses**"*. Out of
     scope as a row — confirmed.
  5. *Contact* — n/a for the expired programme; the live one has a counter (below).
  6. *Current operation* — the expired programme's own terms date it; see below.
- **What moved:**
  - **THE FINDER'S DISPOSITION IS CORRECT AND I CONFIRM IT.** Report **25-019-CRS**, *"Impacts of
    US Tariffs on City Procurements and Potential Property Tax and Fee Deferrals"*, Council
    15 April 2025, enacted in the 2025 final tax by-law 29 April 2025: *"a tax deferral program to
    eligible residents and businesses for a **maximum six-month term not to exceed November 30,
    2025**."* A temporary economic-hardship measure, residents **and** businesses, no disability
    hook, expired.
  - **⚑ AND HERE IS THE OTHER HALF, WHICH MAKES THE NOTE USABLE INSTEAD OF MERELY CAUTIONARY.** I
    loaded `https://www.cambridge.ca/resident-services/taxes/` (200, read in full). The City runs a
    **standing, live, disability-keyed deferral**, verbatim: *"**Tax deferral for seniors and
    disabled persons** — Seniors who receive the Old Age Security benefit and supplement, and
    **disabled persons who receive Ontario disability support payments** can also apply for a tax
    deferral. **Annual tax increases determine the amount of the deferral. You must pay a portion
    of the tax increase, with a minimum deferral of $50.** Seniors and disabled persons **must
    apply annually** for this tax deferral. **We only accept applications once the City issues the
    final tax bills.** Pick up an application from the Tax Office located at: **50 Dickson Street,
    Cambridge, ON N1R 5W8**."*
    So the disambiguation is now evidenced **from both sides**: the ODSP-keyed deferral is live,
    annual, and defers only part of the *increase*; the tariff deferral was temporary, universal
    and is over. **A note that only says "not this one" is half a finding; this is the whole one.**
  - **⚑ THREE FACTS ABOUT THE LIVE PROGRAMME THAT WILL SURPRISE A FAMILY** and belong wherever it is
    carried: it defers only a **portion of the annual increase** (not the tax bill); there is a
    **$50 minimum**; and you **cannot apply until the final tax bills are issued** and must
    **reapply every year**. Also: the application is **picked up in person** at 50 Dickson Street —
    another paper/in-person intake, consistent with the pattern across this batch.
- **Catchment, per municipality:** City of Cambridge only — **both** programmes. Kitchener,
  Waterloo and the four townships run their own tax-relief regimes; nothing here transfers.
- **Dated facts (today is 2026-08-22):**
  - The tariff deferral ran *"a maximum six-month term **not to exceed November 30, 2025**"* —
    **already over.** Write *"a temporary tariff-hardship deferral ran in 2025 and ended on
    30 November 2025"*, never *"Cambridge offers a tax deferral programme"* unqualified.
  - The seniors/disabled deferral is **annual and recurring**: *"must apply annually"*, and
    applications open *"once the City issues the final tax bills"*. Write it as a recurring annual
    window tied to the final tax bill, with no fixed date — that reads true in every window.
- ⚠ **Not settled by me:** I did not re-open the 377-page eSCRIBE package, so the report number,
  the two Council dates and the quoted resolution are carried on the finder's reading. Everything
  I add about the live programme I read myself.

---

## Batch summary

**39 rows verified. Counts by verdict:**

| Verdict | Count | Rows |
|---|---|---|
| **SHIP** (clean, right as written) | **1** | W106 |
| **SHIP-WITH-CORRECTION** | **26** | W001 · W006 · W016 · W031 · W036 · W041 · W046 · W051 · W056 · W061 · W071 · W081 · W091 · W101 · W111 · W116 · W121 · W126 · W131 · W141 · W146 · W151 · W157 · W184 · W189 · W196 |
| **SHIP-THIN** | **4** | W066 · W086 · W162 · W167 |
| **EDIT** (fold into an existing row / carried row; do not ship separately) | **5** | W021 · W076 · W096 · W173 · W178 |
| **REJECT** | **3** | W011 · W026 · W136 |
| **ABSENCE** | 0 | — |
| **PHONE** (as sole disposition) | 0 | — but **eight rows carry a phone-ledger item** alongside their verdict: W006 · W016 · W086 · W111 · W116 · W162 · W167 · W173 |

1 + 26 + 4 + 5 + 3 = **39**.

**Movement: 38 of 39 rows moved = 97.4%**
- **CORRECTION / COMPLETION — 35 of 39 = 89.7%** (26 SHIP-WITH-CORRECTION + 4 SHIP-THIN +
  5 EDIT). Every one of these still ships; what changed is what they say.
- **REJECTION — 3 of 39 = 7.7%**: W011 (a parking by-law; no disability hook and not a service),
  W026 (an AODA compliance document; no service, no eligibility, no intake), W136 (a
  field-identical duplicate of W006 emitted twice by the extractor).
- **UNMOVED — 1 of 39 = 2.6%**: W106 (Sex Talks) alone.

**Corroboration that turned out to be one witness published twice: 2 rows.**
- **W006 / W136** — the finder's own framing gives it away: *"Wellesley publishes it on **two** of
  its own pages… identically."* Two pages of one municipal CMS are one publisher. (Resolved: I
  found two genuinely independent witnesses — GRT and the operator's own site at `k-transit.com`.)
- **W026** — a plan PDF and its own progress report, both City of Cambridge, presented as
  mutually corroborating; they are one publisher's document and its own status report on it.

Related but distinct — **7 rows rested on a single witness with no second source at all**:
W066, W086, W096, W126, W162, W173, W196. W126 is the sharpest case: it carried a healthline
record and **no URL field whatsoever**.

**Cross-cutting findings that belong outside this batch:**
1. **The CDN-403 rule in the Waterloo calibration brief is two rules.** The 15,482-byte branded
   403 (`epilepsysco.org`, `vswr.ca`) **yields to a complete browser header set over plain
   `curl`** — no browser needed. Cloudflare (`wrfn.info`) yields to neither headers **nor** my
   browser leg, which timed out three times. See W178 and W086.
2. **Four Waterloo bodies are alive behind broken domain configurations**, and each would be
   recorded dead by a naive probe: `kiwanistransit.ca` (no HTTPS; real site is **k-transit.com**),
   `communitycareconcepts.ca` (**no HTTPS at all** — must be typed `http://`), `keyon.ca` and
   `vswr.ca` (apex certificates fail; **use `www`**), `jhswaterloo.ca` (does not resolve; the
   agency lives on a **path**, `johnhoward.on.ca/waterloo/`). Add domain-shape checks to the
   freshness pass rather than treating a failed probe as a death.
3. **`earlyyearsinfo.ca` spans two service-system areas** (Waterloo **and** Perth/Stratford). Any
   row citing it must say "filter to Waterloo".
4. **`www.keyon.ca/api/site/sitesinfo` is an open, unauthenticated EarlyON site register for ~30
   Ontario service-system areas** (323 sites). It is a standing toolkit source for every future
   area, not a Waterloo one-off.
5. **Waterloo's home-care split (the structural addendum) did not arise in this batch.** No row in
   batch 1 asserts a home-care region for Wellesley or Wilmot; the nearest thing is W056, which
   routes through Ontario Health @Home 519-310-2222 without naming a region — which is correct
   behaviour under the addendum's rule 2.
