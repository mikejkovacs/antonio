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
