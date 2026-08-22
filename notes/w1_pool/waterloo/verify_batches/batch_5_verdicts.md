# Waterloo batch 5 — verifier verdicts (38 rows)

Verifier run 2026-08-22. Format per `notes/w1_pool/00_verifier_brief.md`.
Area: Region of Waterloo (Kitchener · Cambridge · City of Waterloo · North Dumfries · Wellesley ·
Wilmot · Woolwich). Two-tier: catchment answered per municipality wherever the row asserts one.

---

### W015 External Support Worker (family-provided attendant) — City of Cambridge
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Cambridge, a lower-tier municipality inside the Region; municipal
     corporation, not a name that needed guessing. PASS.
  2. *URLs* — parent+child on one host: `cambridge.ca/resident-services/equity-accessibility/support-accommodations/`
     loaded 200 and returned the accordion prose in full; the sibling
     `/equity-accessibility/accessibility/` also 200. PASS.
  3. *Catchment* — **City of Cambridge only.** The policy governs "City of Cambridge programs and
     camps". It is NOT a Regional programme; a Kitchener, Waterloo or township family cannot use
     it. The finder's `catchment: Cambridge` is right and must stay that narrow.
  4. *In-population* — support person exists for "program adaptations, behavioural support for
     safety, opportunities for sensory or emotional breaks, and assistance with personal care."
     Serves a participant with a developmental disability, any age band the City's camps run. PASS.
  5. *Contact* — `inclusion@cambridge.ca` confirmed on-page. **Added:** City main line
     **(519) 623-1340**, which the finder did not carry; an email-only route is a bad route for a
     family without email.
  6. *Currency* — live City service page inside the current cambridge.ca IA; the accompanying
     CORAL registration instructions name current camp barcodes. Adequate. PASS.
- **What moved:**
  - **The form's name is wrong in the row.** Row says "External Support Agreement form". The page
     calls it, verbatim, **"External Support Worker Agreement Form"** in the request sentence
     ("to request an External Support Worker Agreement Form, email inclusion@cambridge.ca"). A
     family asking for the wrong form name gets bounced.
  - **A material obligation is missing entirely.** The page states, verbatim: *"A support person
     is fully responsible for the participant's care, support, and safety during all activities
     and must remain with them at all times."* The row sells this as free admission; it is free
     admission **with full custodial responsibility transferred to the family's own worker**. That
     is the difference between this and the City's own Inclusion Support (1:1/2:1/3:1 staff).
  - **The contrast the row needs**: the *other* door is "Fill out the City of Cambridge Leisure
     Buddy Application & Child Participant Information form… Search in CORAL for the Inclusion
     Support Camp Barcodes… identify… the level of support requested (1:1, 2:1, or 3:1 support)."
     External Support is the route when you already have a worker; Inclusion Support is when you
     do not. The row states only the first and reads as if it were the only option.
  - Confirmed unchanged: attendant age floor **16**, attends **at no cost**, register in the camp
     directly and NOT the inclusion barcode.
- **Catchment, per municipality:** Cambridge ✅ · Kitchener ❌ · Waterloo ❌ · North Dumfries ❌ ·
  Wellesley ❌ · Wilmot ❌ · Woolwich ❌ (City-run programmes only).
- **Dated facts:** none.

---

### W025 Cambridge Accessibility Advisory Committee (CAAC)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — a statutory municipal committee under AODA 2005; named on two City pages
     (`/boards-committees/` and `/equity-accessibility/accessibility/`). PASS.
  2. *URLs* — both 200. PASS.
  3. *Catchment* — City of Cambridge. It advises **Cambridge Council** only; Kitchener and
     Waterloo run their own, and the townships are covered by the Region's committee. PASS.
  4. *In-population* — ⚠ **This is not a service.** Its function, verbatim: *"advises Council and
     provides input on City projects related to the Accessibility for Ontarians with Disabilities
     Act, 2005 (AODA)"* and supports *"the City's efforts to create a barrier-free Cambridge by
     reviewing municipal policies, programs, and services, and identifying, removing, and
     preventing barriers for people with disabilities."* A family gets nothing from it directly.
     It is a **place to report a barrier / a seat to apply for**, not a benefit. Ships as routing
     knowledge, thin, and must be written so no caregiver is sent there expecting help.
  5. *Contact* — **CORRECTION: the row carries emails only.** The page also publishes a phone:
     **(519) 513-7076** for accessibility inquiries, alongside `accessibility@cambridge.ca`. The
     row's second address, `clerks@cambridge.ca`, is for the Code of Conduct — a different
     purpose, and the row should say which is which.
  6. *Currency* — live City committee listing; no dated artifact for the committee itself (no
     posted agenda/minutes date recovered within budget). **This is the thin leg.**
- **What moved:** the phone number was added; the row's two emails were disambiguated; and the
  row's implicit framing as a support was corrected to advisory-only.
- **Catchment, per municipality:** Cambridge ✅ only.
- **Dated facts:** none.

---

### W030 Leisure Access (fee assistance) — City of Kitchener
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Kitchener, Neighbourhood Programs and Services. PASS.
  2. *URLs* — parent `/recreation-and-sports/program-registration/leisure-access-fee-assistance/`
     200, full body read twice; the row's child `/using-your-leisure-access-funds/` and the
     `form.kitchener.ca` application host are cited as link targets. PASS.
  3. *Catchment* — **Kitchener residents only**, verbatim: *"You may qualify for Leisure Access if
     you are a resident of Kitchener and your total household income (before taxes) is at or below
     the 2026 Leisure Access Annual Household Income Eligibility."* PASS.
  4. *In-population* — income-tested, not disability-gated, but **ODSP receipt is an accepted proof
     of income**: the accepted-documents list carries *"Ontario Disability Support Program (ODSP)
     statement (include address portion)"* and *"Ontario Works (OW) statement including address and
     Ontario Works eligibility card."* Meets the income-based-with-a-disability-hook rule. PASS.
  5. *Contact* — **519-741-2892** and **leisureaccess@kitchener.ca** confirmed on-page. Paper route
     confirmed: forms at community centres, pools, arenas, the Kitchener Market and City Hall. PASS.
  6. *Currency* — the income table is labelled **"2026 Leisure Access Annual Household Income
     Eligibility"**; the page carries a 2026 camp-form window. Strong. PASS.
- **What moved — and this is the load-bearing one:**
  - **The row states October 31 as if it were an APPLICATION deadline. It is not.** The page reads,
     verbatim: **"The last day to use 2026 Leisure Access funds is October 31, 2026."** That is a
     **spend-by** date on money already granted. Applications, separately: *"Leisure Access must be
     renewed annually (applications for the following year are made available in October)."* A row
     that tells a family "apply by October 31" will make them think they have missed nothing when
     in fact their unspent $400 expires that day — the opposite error, and the more expensive one.
  - **Decision time added and now sourced:** *"Within two weeks of your application, we'll send you
     an email (or a letter, if you don't have an email address)."* The row asserted two weeks with
     no quote; it is now quoted, and the letter fallback (which matters for a family without email)
     was missing.
  - **The free-camp window is dated, not "summer 2026":** *"The request form for summer 2026 will
     be available from June 16 to August 31, 2026."*
  - Confirmed exactly as written and NOT moved: **$400 per person per year**; the whole seven-row
     income table ($34,177 / $42,545 / $52,304 / $63,506 / $72,025 / $81,234 / $90,442); the ODSP
     and OW proof documents; 519-741-2892; leisureaccess@kitchener.ca; the paper route.
- **Catchment, per municipality:** Kitchener ✅ · all six others ❌. Note for the answer layer:
  Waterloo's equivalent is a different application (see W140) and Cambridge's is different again —
  the three cities do **not** share a fee-assistance programme.
- **Dated facts (both windows):**
  - "2026 Leisure Access funds **must be used by 31 October 2026** — the credit does not carry
     over." (True today, 22 Aug 2026: funds are live and there are ~10 weeks left. True after
     31 Oct 2026: they expired.)
  - "The free week-of-camp request form for summer 2026 **is open until 31 August 2026**." (True
     today — **9 days left**, which is the operationally urgent fact. True after: window closed.)
  - "Applications for the following year **open in October**." (Tense-safe as written.)

---

### W035 Accessible golf cart — Doon Valley Golf Course (City of Kitchener)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Kitchener Golf, Doon Valley Golf Course. Municipal. PASS.
  2. *URLs* — `/recreation-and-sports/accessibility-and-inclusion/accessible-golf-carts/` 200,
     content read. PASS.
  3. *Catchment* — the asset is at **one course in Kitchener**. No residency test is published, so
     anyone in the Region can book it — but they must travel to Doon Valley. PASS.
  4. *In-population* — "allowing golfers, who use a wheelchair or have mobility challenges";
     features confirmed on-page: drive onto greens and tees, drive over rough terrain, **350-degree
     swivel seat** (the City's own wording, reproduced as-is). Physical-disability match. Note the
     population fit is partial: this serves the mobility axis, not the developmental axis.
  5. *Contact* — **519-741-2949** confirmed. **CORRECTION: no email address is published.** The
     page says "send us an email"; the row implies a specific address and there is none beyond the
     City's general `info@kitchener.ca`. A row must not invent one.
  6. *Currency* — live page, cart-donation note current, cross-linked from the City's 2026
     accessibility-and-inclusion section. Adequate for a single physical asset. PASS.
- **What moved:** the missing email; and the row's cost line. The page publishes **no fee at all** —
  the finder's "no separate fee published; normal green fees apply" is an inference and must be
  written as one. What IS supportable is the linkage: Leisure Access funds may be spent on golf
  carts per the City's own "using your funds" list, so a Kitchener family on Leisure Access can
  offset it — say that, do not say the cart is free.
- **Catchment:** asset located in Kitchener; open to anyone who can get there.
- **Dated facts:** none.
- **Note:** SHIP-THIN would also be defensible — this is one cart. It ships because it is a real,
  named, phone-bookable accommodation that no index carries.

---

### W040 Hidden Disability Sunflower program — City of Waterloo
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Waterloo (municipal) with Waterloo Public Library, inside the global
     Hidden Disabilities Sunflower network (`hdsunflower.com`). Two independent surfaces: the
     City's accessibility-services page and its own dated news release. PASS.
  2. *URLs* — `/…/find-accessibility-services/` 200 and returned the Sunflower prose verbatim.
     PASS.
  3. *Catchment* — **City of Waterloo facilities and Waterloo Public Library branches.** ⚠ The row
     says "no residency test", and the page supports that — but the *usable* catchment is the
     buildings, not the residents: a Wilmot family can collect a lanyard, and it does nothing for
     them in a Wilmot building. Write it as a **City-of-Waterloo-facilities** benefit.
  4. *In-population* — non-visible disability, explicitly including "autism, mental health
     conditions or learning differences". PASS.
  5. *Contact* — `info@waterloo.ca` confirmed verbatim on-page. **No phone published for the
     programme** — say so rather than borrowing the City switchboard.
  6. *Currency* — the launch release is bylined **25 May 2026**, three months old. Strong. PASS.
- **What moved:**
  - **The "first municipality in Waterloo Region" claim must be date-stamped, not stated flat.**
     It was true at launch (May 2026). Written as a bare present-tense fact it will silently rot
     the moment Kitchener or Cambridge launches one, and it also reads as *"Kitchener does not
     have this"* — an absence claim the row is not entitled to make on a press release's say-so.
     Phrase: *"When it launched in May 2026 the City of Waterloo said it was the first
     municipality in Waterloo Region to run the programme."*
  - **Repo context the row omits:** Layer 1 already carries `prog_hsr_sunflower` (Hamilton HSR) and
     `prog_miway_sunflower` (Mississauga). The row shape is established; this is the Waterloo
     instance and should be written to match, not as a novelty.
  - Confirmed exactly as written: free; **"you do not need to explain why you want one"**; honour
     system, no proof; available at any city facility or WPL branch.
- **Catchment, per municipality:** City of Waterloo facilities ✅ · Kitchener ❌ · Cambridge ❌ ·
  four townships ❌ (no municipal facility participates). The `hdsunflower.com` venue finder is the
  route for anywhere else.
- **Dated facts:** "launched 25 May 2026" — safe in both windows. The first-in-region claim is
  handled above.

---

### W045 Barrier-free ramp building permit — City of Kitchener
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Kitchener, Development Services. PASS.
  2. *URLs* — parent `/development-and-construction/building-permits/building-permit-fees/` 200;
     child **`/media/bb4pv5bd/dsd_2025_fee_schedule.pdf` 200, 1 page, extracted locally with
     `pypdf`**. PASS — and the child is the one that carries the fact, exactly as the brief warns.
  3. *Catchment* — Kitchener only. Each municipality sets its own permit fees; nothing here is
     Regional. PASS.
  4. *In-population* — the schedule carries a dedicated accessibility line item; a family building
     a ramp for a wheelchair user is the intended payer. PASS.
  5. *Contact* — permit application route only; no dedicated accessibility contact published.
  6. *Currency* — ⚠ **the weak leg, and it is confirmed weak.** The extracted PDF header reads
     verbatim **"PERMIT FEE SCHEDULE 2025"** while the parent page says *"Our fee schedule includes
     our current building permit fees."* A 2025 schedule is being served as current in August 2026.
- **What moved:**
  - **The $64.00 is CONFIRMED verbatim from the PDF text**, and its neighbour proves the point the
     row is making: `Barrier free Ramp $64.00 · Request for Environmental Records $181.50`. The
     finder flagged this figure as needing confirmation before shipping; it is now confirmed.
  - **The currency phrasing must change.** Not "the fee is $64.00" but *"Kitchener's current
     published permit fee schedule (the 2025 schedule, still linked as current in August 2026)
     lists 'Barrier free Ramp $64.00'."* Both facts, one sentence, survives a 2026 schedule
     appearing.
  - The row's own caveat is correct and load-bearing: **this is a reduced flat fee, NOT a waiver.**
     A row must not say "free".
- **Catchment, per municipality:** Kitchener ✅. Cambridge, Waterloo and the four townships each
  set their own fee — **unknown, and not claimed.**
- **Dated facts:** the schedule year, phrased above.

---

### W172 Plan Institute — Disability Planning Helpline
- **VERDICT:** REJECT — already carried
- **Evidence, not impression:** `grep -i "^loc_plan_institute" data/local_resources.csv` returns a
  full existing row:
  `loc_plan_institute,Plan Institute,Plan Institute,"Plan Institute is a national disability charity
  that runs a free Disability Planning Helpline (1-844-311-7526) — one-on-one help by phone or
  email with the Registered Disability Savings Plan (RDSP), the Disability Tax Credit (DTC), the
  Canada Disability Benefit (CDB), wills and trusts, and future planning…"` with
  `last_verified 2026-06-23`, `confidence high`, urls `planinstitute.ca` + `/helpline/`.
- **The finder's already-carried check was wrong.** It reported `grep -ic 'Plan Institute'
  data/local_resources.csv → 2 (mentions inside other rows)` and concluded "**Not carried as a
  programme**". One of those two hits **is the row itself**. The candidate is a duplicate.
- **The helpline number matches exactly** (1-844-311-7526), so nothing in the carried row is wrong
  and there is no correction to fold in.
- **What is genuinely new here, and is worth one line elsewhere:** EAFWR (Extend-A-Family Waterloo
  Region — already carried, 2 hits in `local_resources.csv`) publishes Plan Institute as its own
  onward route for DTC/CDB help. That is a Waterloo *routing* fact, not a new entity, and belongs
  in EAFWR's row if anywhere.
- ⚠ **Do NOT fold in the finder's CDB "$200 per month" figure.** Its source is a
  **12 March 2025** EAFWR blog post — 17 months old — and the carried row deliberately states no
  amount. Importing a stale dollar figure into a clean row is the "correction that damages a row
  that was already right" failure the brief names.

---

### W005 Regional tax relief for low-income seniors and low-income disabled persons (By-law 98-048)
- **VERDICT:** SHIP-WITH-CORRECTION — and the corrections are the row
- **Six tests:**
  1. *Entity* — the **Regional Municipality of Waterloo**, an upper-tier municipality; the
     instrument is a by-law made under **s. 373 of the Municipal Act**. Two independent surfaces:
     the policy PDF served from the Township of Wellesley's GovStack CMS origin, and the **City of
     Waterloo's own live tax page**, which publishes the same programme with its own application
     route. PASS — and note the second witness is a *different lower-tier municipality's* live
     site, not a re-publication of the same file.
  2. *URLs* — `wellesley-017-ca.govstack.com/media/kqzhqide/regional-tax-relief.pdf` **200,
     315 KB, 2 pages, extracted locally with `pypdf` and read in full**;
     `waterloo.ca/en/government/tax-rates-and-relief-programs.aspx` **200**. ⚠ The Wilmot copy
     (`wilmot.ca/…/Tax---Regional-Policy-on-Tax-Deferral-for-Low-Income-Seniors-or-Disabled-Persons.pdf`)
     and `waterloo.ca/…/Documents/Finance/Tax-Deferral-Policy.pdf` **both returned 404** on direct
     fetch — a live parent, dead children, exactly as the brief warns. Only the Wellesley-hosted
     copy is confirmed live.
  3. *Catchment* — **all seven lower-tier municipalities**, verbatim: *"The administration of this
     policy is the responsibility of the Treasurers of the Area Municipalities within the
     jurisdiction of the Regional Municipality of Waterloo"* and *"Applications for tax relief will
     be accepted and processed by the Area Municipality in which the individual resides."* Regional
     policy, seven local counters. PASS.
  4. *In-population* — **CONFIRMED, and this is the finder's best call.** Verbatim: *"For the
     purposes of this policy, a low-income disabled person is a person in receipt of an increment
     paid under the Ontario Disability Support Program Act (ODSP)."* The senior stream carries its
     own separate "65 years of age or older and in receipt of… (GIS)" clause. **The disabled-person
     definition carries no age clause at all** — so an ODSP recipient qualifies at any age. Squarely
     inside 0–65. PASS.
  5. *Contact* — the policy names no phone. The **City of Waterloo** publishes its counter:
     **519-747-8718 · revenue@waterloo.ca · fax 519-747-8760 · Mon–Fri 8:30 a.m.–4:30 p.m. · in
     person at City Hall.** The other six municipalities each have their own treasurer and are
     **not** enumerated here — the row must route to "your own municipality's tax/revenue office",
     not to Waterloo's.
  6. *Currency* — ⚠ mixed, and settled below. The instrument is dated (approved by Regional Council
     29 April 1998, policy approved 24 June 1998, **amended 27 June 2001**) with no later revision.
     What is current is that the City of Waterloo publishes it as a live programme today.
- **What moved — five things, and the first one is the row:**
  1. ⚠⚠ **THE TRIGGER HAS NOT FIRED IN A DECADE.** The policy relieves *"assessment related tax
     increases"* only, and, verbatim: *"Tax relief is provided upon each reassessment after 1998."*
     **Ontario has had no general reassessment since the 1 January 2016 valuation date** — the
     province suspended it in 2020 and has re-postponed it by regulation every year since, through
     2026; the 2026 tax year runs on fully phased-in 2016 values. So the deferral's own trigger — a
     reassessment-driven increase — has not occurred. The door is real and the municipalities still
     administer it; there is very likely **nothing to defer** right now. The finder's row does not
     mention reassessment as a precondition at all and would send a family to a treasurer's counter
     with an annual November application for a benefit with nothing to grant. **Phrase:** *"This
     defers reassessment-driven tax increases. Ontario has not run a general reassessment since the
     2016 valuation, so there may be no eligible increase to defer — ask your municipality's tax
     office before you file."*
  2. ⚠ **It is a DEFERRAL that becomes a DEBT, and the row does not say so.** Verbatim: *"Annual
     eligible amounts shall be deferred until the property is sold or transferred, at which time
     the total amount deferred… becomes a debt payable to the applicable Area Municipality."* And
     the clawback: *"If at any time, an eligible person… ceases to be an eligible person, all tax
     relief ceases and all amounts previously deferred… become a debt payable."* **Coming off ODSP
     makes the whole deferred balance due.** For a family weighing part-time work against benefits
     that is a decisive fact. One softener, also verbatim: *"Tax relief granted in this policy will
     not be subject to interest charges."*
  3. **The thresholds the finder flagged as unconfirmed are now confirmed verbatim:** *"the first
     3.0% of tax increases are the responsibility of the property owner"* and *"For tax increases
     greater than 3.0%, applications will be accepted for deferrals where the impact exceeds
     $50.00."* The finder was right to hold these at MEDIUM; they read true.
  4. **The by-law number is 98-048 and the row is RIGHT.** A search-surfaced secondary source
     asserts "Region of Waterloo Bylaw 98-049"; the primary instrument's own title block reads
     *"(Regional Municipality of Waterloo By-law 98-048)"*. **This is a correction pointing the
     opposite way — do not "fix" the row to 98-049.**
  5. **Four conditions the row omits, all disqualifying:** must have been assessed as owner for
     **not less than one year** before applying; relief covers **one single-family dwelling unit
     per year** only; **"Tax relief applies to current taxes only, not tax arrears"** and is not
     granted while any current or past amount is outstanding; a **spouse** of an eligible person
     also qualifies (spouse defined to include one year's cohabitation, a shared child, or a
     cohabitation agreement).
  - **Row NAME must change.** "Regional Municipality of Waterloo" is the issuer, not the
     programme. Name it *"Tax deferral for low-income seniors and low-income disabled persons
     (Region of Waterloo By-law 98-048)."*
- **Catchment, per municipality:** Kitchener ✅ · Cambridge ✅ · Waterloo ✅ (route published) ·
  North Dumfries ✅ · Wellesley ✅ (hosts the live policy copy) · Wilmot ✅ · Woolwich ✅ — all seven,
  applied at each one's own treasurer.
- **Dated facts (both windows):**
  - **"Applications must be submitted on or before November 1st in the year for which the
     application applies"** and **"Applications must be made annually."** Today, 22 Aug 2026: the
     2026 window is **still open — about ten weeks left.** Phrase as *"applications are due by
     1 November each year and must be re-filed annually"*, never as "the deadline was November 1".
  - Policy dates: approved 1998, **amended 27 June 2001, no later amendment** — safe as written.
  - Reassessment freeze: phrase as *"as of the 2026 tax year Ontario is still using 2016 values"*,
     not "there will never be a reassessment".

---

### W010 Community Care Concepts of Woolwich, Wellesley and Wilmot
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — **PASS, and now on a much stronger footing than the row claims.** Own domain
     `communitycareconcepts.ca` **plus** a CRA registered charity number **108221540RR0001**
     (charitydata.ca / CanadaHelps), **plus** four wwhealthline service records, **plus** the
     Township of Wilmot naming it. The finder had domain + one municipal mention; the registry leg
     was missing and is the one the six-test bar actually asks for.
  2. *URLs* — `communitycareconcepts.ca` and `/services.htm` were reachable to the finder;
     `/services.htm` **returned ECONNRESET on my fetch** (transient — the host is an old flat-file
     site). The load-bearing evidence here is not the org's own thin site.
  3. *Catchment* — **Woolwich, Wellesley and Wilmot. NOT North Dumfries, NOT the three cities.**
     The finder is right and the correction is that this is now sourced **per township from
     separate records**, not inferred from one sentence: record 209219 Area Served *"Woolwich and
     area"*; record **208351 Wilmot Adult Day Program**, Area Served *"Wilmot and area"*; record
     **208350 Woolwich Adult Day Program**. ⚠ **The Waterloo address-≠-catchment rule applies in
     reverse here**: the office is at 929 Arthur St S, **Elmira (Woolwich)**, and the catchment
     genuinely extends past it — a Wilmot family should not be turned away by the Elmira address.
  4. *In-population* — **PASS, and stronger than the row's thin "seniors and special needs
     clients".** Record 209219 Eligibility/Target Population, verbatim: *"Older adults and people
     with disabilities, who need physical, social, or emotional supports."* Record 208351:
     identical wording. Adults with disabilities are named as a served population in the
     eligibility field itself, not inferred from marketing prose.
  5. *Contact* — **929 Arthur St S, Elmira, ON N3B 2Z2 · 519-664-1900 · toll-free
     1-855-664-1900**, confirmed on the healthline records as well as the org's site and the
     Township of Wilmot. Hours **Mon–Fri 8:30 a.m.–4:30 p.m.** (added). Three-way consistent. PASS.
  6. *Currency* — ⚠ **the finder's stated gap is CLOSED.** The row says the org's own site is
     undated and leans on a municipal page for currency. The healthline records are first-party-fed
     and dated: 209219 and 209400 **last updated 28 May 2026**; **208351 last updated 3 July 2026**
     — seven weeks old. PASS on dated evidence.
- **What moved:**
  - **The finder wrote "LOW on service mechanics — nothing published." That is now wrong**, and it
     is the biggest completion in this row. The published service set: **transportation** (incl.
     to medical appointments), **congregate dining**, **home help / homemaking**, **friendly
     visiting**, **Meals on Wheels**, and **full-day adult day and Alzheimer's programmes run
     separately in Woolwich and in Wilmot**.
  - **Fees are published and they are not uniform.** Main record: *"Varies per program."* Friendly
     Visiting (209400): **"Free."** Wilmot Adult Day Program (208351): **"Set fees * subsidy
     available for eligible participants."** The subsidy clause is the sentence a family needs and
     the row has none of this.
  - **Adult day programme hours added:** service Mon–Fri **9 a.m.–3 p.m.**, administration
     8:30 a.m.–4 p.m.
  - **This is the caregiver-respite door for the three western townships** — the adult day
     programme record says so itself: *"helps to support family caregivers."* The row files it as
     transportation-and-in-home-support and misses the respite framing entirely.
  - ⚠ **CORROBORATION CHECK — one of the two hits is one backend.** `wwhealthline.ca` and
     `lignesanteww.ca` both serve record **208351** with identical content: **the same healthline
     backend under a French skin**, not two witnesses. Record ids are **6-digit**, i.e. the
     healthline family, *not* the 8-digit 211 family. The independent legs that do count are the
     CRA charity registration and the Township of Wilmot's own page.
- **Catchment, per municipality:** Woolwich ✅ · Wellesley ✅ · Wilmot ✅ · North Dumfries ❌ ·
  Kitchener ❌ · Waterloo ❌ · Cambridge ❌.
- **Home-care rule (§ WATERLOO):** this row must **not** state a home-care region. Two of its three
  townships (Wellesley, Wilmot) straddle **Waterloo Wellington / South West** and the boundary cuts
  inside the N3A FSA. CCC is a community-support agency, not the home-care coordinator, so the row
  simply must not name one — and where a family needs Ontario Health atHome, the row's answer is
  **the postal router**, not a region name.
- **Dated facts:** healthline update dates only; nothing with a future effective date.

---

### W020 Canadian Tire Jumpstart
- **VERDICT:** REJECT — out of scope as an own row (routing knowledge)
- **Evidence, not impression:**
  - **No disability hook exists on the programme's own eligibility page.** I loaded
     `jumpstart.canadiantire.ca/pages/individual-child-grants`: eligibility is **age 4–18** and
     **Revenue Canada's Low-Income Cut-Offs (LICO)**, using "the furthest column to the right of
     the chart." The page carries **no mention of disability, adaptive equipment or parasport**.
     Under the project's disability-relevance inclusion rule this is a **generic low-income
     programme**, and generic low-income is routing knowledge, not a Layer 1 row.
  - The finder reached the same conclusion in its own confidence note ("out-of-scope as an own
     row") — this verdict agrees with the finder and disagrees with the row's presence in the pool.
- **What moved anyway — two facts worth carrying wherever Jumpstart is mentioned:**
  - **The row has no dollar figure and the programme's is small: "The maximum amount of funding per
     application is $300"** per child per year. A family told "Jumpstart pays for sport" and then
     handed $300 against a $600 season fee has been misled by omission.
  - **The URL the City of Cambridge publishes is stale.** Cambridge links
     `http://www.canadiantire.ca/jumpstart` — plain HTTP, and on the wrong host. The live property
     is **`https://jumpstart.canadiantire.ca/`** (1.844.937.7529 · jumpstart_admin@cantire.com).
     If any row ever signposts Jumpstart, it must use the live host.
  - Age band: the City's prose "four to 18 years of age" **matches** the charity's own "Children
     must fall between the ages of 4 - 18 years old." Nothing moved there.
- **Catchment:** national charity; no Waterloo-specific arm found.

---

### W050 Canada-Ontario Housing Benefit (COHB) — Region of Waterloo local administration
- **VERDICT:** SHIP-WITH-CORRECTION — and the correction inverts the row's route
- **Six tests:**
  1. *Entity* — Region of Waterloo, the CMSM (Service Manager) for the area; COHB itself is
     provincially administered with federal funding. PASS.
  2. *URLs* — ⚠ **the row's URL is unusable as given.** The finder recorded the content as sitting
     in "accordion 1 of the 'Other affordable housing rental…'" with no resolvable address, and
     `regionofwaterloo.ca/en/living-here/canada-ontario-housing-benefit.aspx` **404s**. The live
     parent is **`regionofwaterloo.ca/en/living-here/find-affordable-housing.aspx` (200)** and the
     COHB content is inside it. The row must carry that URL.
  3. *Catchment* — the whole Region: all seven municipalities, administered centrally by the Region
     rather than by any lower tier. PASS.
  4. *In-population* — **PASS**, and doubly. Disability is a **named priority group** — *"Persons
     with disabilities requiring modified units"* — and the income formula is explicitly
     disability-favourable: AFNI *"excludes… net Registered Disability Savings Plan (RDSP) payments
     and net monthly Ontario Works (OW) or Ontario Disability Support Program (ODSP) payments."*
     **Added:** AFNI also excludes **full-time students**, which the row omits.
  5. *Contact* — Province's Information Centre **1-888-544-5101**, TTY **1-800-263-7776**,
     confirmed on the Region's page. ⚠ **Read the label:** that is the *provincial* line for a
     benefit the *Region* nominates you for. It cannot start an application. The row publishes it
     as though it were the route, which is the brief's patient-relations-line failure mode in a
     different costume.
  6. *Currency* — live Region page; the programme's own renewal cycle and 2029 sunset are current
     framing. PASS.
- **What moved — the single most consequential change in this batch:**
  - ⚠⚠ **YOU CANNOT APPLY. Verbatim from the Region's own page: "The application process is by
     invitation only."** *"The Region of Waterloo and eligible Community Partner referrals will be
     contacting applicants from the… identified priority groups about COHB based on the
     availability of benefits."* And *"There are a limited number of benefits available."* The
     finder's row states a formula, a priority list and a phone number, and reads exactly like an
     applyable benefit. It is not. **The action a family can actually take is to get onto the
     Region's Centralized Waiting List for rent-geared-to-income housing** — that list is what
     COHB invitations are drawn from — and to tell their worker they are in a priority group.
     A row that omits this hands a caregiver a phone number that will tell them no.
  - **The priority-group list is confirmed complete and verbatim** as the finder recorded it:
     persons experiencing homelessness · persons at risk of homelessness · survivors of domestic
     violence and human trafficking · seniors · Indigenous persons · **persons with disabilities
     requiring modified units** · young adults · newcomers. Nothing moved.
  - **The formula is confirmed verbatim**, including the AMR basis. Nothing moved. Note the
     narrowing clause inside the disability priority group — *"requiring modified units"* — which
     is stricter than "has a disability" and the row does not flag it.
  - **Not carried, and the row shape exists.** `grep` confirms `prog_peel_cohb`,
     `prog_hamilton_cohb` and `prog_toronto_cohb` in `data/programs.csv` and **no Waterloo COHB
     row**. Author it to match those three. ⚠ Worth a cross-check the other way: if the Peel or
     Hamilton rows assert an open application route, they may carry the same defect.
- **Catchment, per municipality:** all seven ✅ (Regional administration; no lower-tier variation).
- **Dated facts:** the COHB programme's sunset — phrase as *"the federal-provincial agreement funds
  COHB through to 2029"*, not "ends in 2029"; and *"invitations are issued as benefits become
  available"*, which carries no date at all.

---

### W055 Sunnyside Home — Region of Waterloo long-term care
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — **PASS on three legs.** Region of Waterloo's own pages; the province's LTC public
     reporting register (`publicreporting.ltchomes.net`, home code **M578**); and a wwhealthline
     record (211474). Municipal owner-operator, so the governmental leg is the entity itself.
  2. *URLs* — ⚠ **the row's URL fragment resolves but I had to find it.**
     `regionofwaterloo.ca/programs-and-services/seniors-and-long-term-care/sunnyside-home-long-term-care/`
     **200**, and `…/en/health-and-wellness/sunnyside-home-long-term-care.aspx` **200** — the site
     serves the home under **two different paths**. A guessed
     `/en/living-here/sunnyside-home.aspx` **404s**. Child page
     `…/apply-for-sunnyside-long-term-care/` **exists**.
  3. *Catchment* — ⚠ **the finder's framing is right and worth keeping verbatim in the row: the
     Region operates exactly ONE long-term care home, and it is in Kitchener.** There is no
     Region-run LTC bed in Cambridge or in any township. But LTC admission is province-wide by
     application — a Wilmot family may apply to Sunnyside; they simply must travel. Write it as
     *located in Kitchener, open to applicants region-wide*.
  4. *In-population* — ⚠ **the weakest test here and the row overstates it.** Ontario LTC is not
     age-gated above 18, so an adult under 65 is not excluded — but nothing on the Region's page
     addresses a younger adult with a developmental disability, and **placement of under-65 adults
     in LTC is an outcome most families are trying to avoid, not a benefit they are seeking.**
     Ships, but the row must be written as *what it is* — a municipal LTC home — and must not be
     surfaced as a support option for a young adult.
  5. *Contact* — **CORRECTED AND COMPLETED.** **247 Franklin Street North, Kitchener, ON N2A 1Y5 ·
     519-893-8482 · sunnyside@regionofwaterloo.ca**; visiting hotline **519-893-8494 ext. 6868**.
     The row carried none of these. **263 beds/residents** added.
  6. *Currency* — the live "There are currently no active outbreaks at Sunnyside Home" banner is a
     genuine currency signal (it is maintained daily) but **carries no printed date**, so it
     evidences that the page is maintained, not the date it was maintained. Adequate. PASS.
- **What moved:**
  - **The admission route's label is stale on the Region's own page, in one of two places.** The
     page names **"Home and Community Care Support Services"** for the eligibility determination
     and **"Ontario Health atHome"** elsewhere on the same page. HCCSS was folded into Ontario
     Health atHome; **the row must say Ontario Health atHome and note that the Region's page still
     uses the old name**, so a family reading it is not confused. Route: **519-748-2222**.
  - **Address, phone, email, bed count and the province's home code M578 all added** — the row had
     essentially no contact leg, which alone should have blocked it.
  - **The row is LTC-only and the page names four more Sunnyside things**: Sunnyside Supportive
     Living, Sunnyside Wellness Centre, Sunnyside Foundation, and Community Programs for Older
     Adults (dementia programmes, homemaking support). ⚠ Per the brief's *"three in-scope 18+
     programmes sat under /seniors-services/ URLs"* warning, **at least Supportive Living and the
     dementia/homemaking community programmes deserve their own pass** — they sit under a seniors
     heading and may not be seniors-only. Flagged, not verified here.
  - Confirmed and NOT moved: *"a fully accredited long-term care home owned and operated by the
     Region of Waterloo"* — the finder's core quote reads true verbatim.
- **Catchment, per municipality:** the home is in **Kitchener**; applications accepted region-wide
  (and province-wide) through Ontario Health atHome. No municipality is excluded; none is served
  locally either.
- **Dated facts:** none with a future effective date. The outbreak banner is a live-state field, not
  a dated fact — **never quote it into a row**, since it is true only at the moment of reading.

---

### W060 Infant and Child Development Program (ICDP) — Waterloo Region
- **VERDICT:** EDIT `prog_icdp` — do **not** author a new row
- **Six tests:**
  1. *Entity* — the programme is provincial (MCCSS); the **Waterloo delivery agent is KW
     Habilitation**, named on the Region of Waterloo's own children-with-special-needs page and
     confirmed on `kwhab.ca` itself. Two independent surfaces, one of them a municipal government
     site. PASS.
  2. *URLs* — Region page **200** and returned the eligibility prose in full; **`kwhab.ca/icdp-referral/`
     200** (the finder deliberately did not open it — I did). PASS on parent and child.
  3. *Catchment* — **all seven municipalities**, verbatim: *"children from birth to six years old
     who live in Waterloo Region."* One agent, whole region. PASS.
  4. *In-population* — **PASS, quoted in full for the first time.** *"Caregivers are eligible for
     ICDP support if their child: Is 0–6 years old (birth to school entry) · Lives in Waterloo
     Region · Has a suspected or confirmed developmental delay, or is at risk of developmental
     delay."* No diagnosis gate.
  5. *Contact* — **CORRECTED AND COMPLETED.** The row carried `icdp@kwhab.ca` only. Added from
     `kwhab.ca/icdp-referral/`: **519-744-6307**, **99 Ottawa Street South, Kitchener, ON N2G 3S8**,
     **Mon–Fri 8 a.m.–5 p.m.** A referral programme with no phone number is not a usable row.
  6. *Currency* — ⚠ the finder recorded "TO ESTABLISH". Still partly open: the Region page carries
     no date and `kwhab.ca` publishes no review date on the referral page. What is current is that
     both the Region and the agency serve live, consistent referral instructions and a staffed
     phone line with published hours. **Adequate but not dated — the thin leg.**
- **What moved:**
  - ⚠⚠ **AN ELIGIBILITY EXCLUSION THAT IS NOT IN THE CARRIED ROW.** KW Habilitation's own wording:
     *"supports for children from birth to six years old who live in Waterloo Region and **are not
     yet in licensed child care or kindergarten**."* The carried `prog_icdp` row says "birth to
     school entry" — which reads as *up to age 4–5*, when in Waterloo the door **also closes when
     the child enters licensed child care**, potentially at 12 months. A parent whose toddler is in
     daycare would read the carried row as eligible and be turned away. **The onward door for that
     family is SNAP (W145), which is exactly the children-in-licensed-child-care programme.** These
     two rows must point at each other.
  - **The delivery agent is missing entirely.** `prog_icdp` currently carries
     `serves_municipalities` blank and routes families to the OAICD directory or a SmartStart Hub.
     For Waterloo the answer is one named agency with one phone number. That is the edit.
  - **The service content is now quotable:** family visits · child development information ·
     developmental screening · linkage to other services · referral facilitation · service
     coordination.
  - **Referral route confirmed and unchanged:** *"Referrals can be made by parents, caregivers or
     professionals using the online referral form"* — self-referral works, consistent with the
     carried row's "no doctor's referral needed".
  - **Cost:** ⚠ **not published by either the Region or KW Habilitation.** The carried row asserts
     "Free service, no published $ value" from the provincial page. That is a provincial statement
     standing in for a local one; it is probably right and it is not locally sourced. Leave the
     carried value; do not add a Waterloo-specific fee claim.
- **Catchment, per municipality:** all seven ✅ — one region-wide agent.
- **Dated facts:** none.
- **Cross-links found on the same Region page and worth the orchestrator's attention:** SNAP,
  Child Care Subsidy, **ACSD**, **SSAH**, and named partners Extend-A-Family Waterloo Region,
  **KidsAbility**, Waterloo Region Family Network.

---

### W065 The 18-month developmental checklist — Region of Waterloo Public Health
- **VERDICT:** SHIP-WITH-CORRECTION (as routing knowledge, not a benefit row)
- **Six tests:**
  1. *Entity* — Region of Waterloo Public Health, an upper-tier municipal health unit. PASS.
  2. *URLs* — ⚠ **the row's URL is the only one that works.**
     `regionofwaterloo.ca/programs-and-services/public-health/pregnancy-parenting-and-child-health/child-growth-development-parenting/`
     **200** and returned the checklist prose. The `/en/health-and-wellness/…` variant I tried
     **404s**. PASS on the recorded URL.
  3. *Catchment* — all seven municipalities (the health unit is regional). PASS.
  4. *In-population* — this is the **earliest detection door** in the whole area file: an 18-month
     screen that catches developmental delay before any diagnosis exists. In-population by
     definition, at the youngest end of it. PASS.
  5. *Contact* — **519-575-4400 (Region of Waterloo Public Health)** — **NEW; the row carried no
     phone at all**, and the phone is the entire mechanism (see below).
  6. *Currency* — live Public Health page in the current regionofwaterloo.ca IA; no printed review
     date. Thin but adequate for a standing public-health service.
- **What moved — and it changes what the row tells a parent to do:**
  - ⚠ **The row says Public Health MAILS the checklist. It does not — you have to ask.** Verbatim:
     *"Call Public Health at 519-575-4400 to have the checklist mailed to you **or** to complete it
     over the phone with a public health nurse."* The finder's phrasing ("with Public Health
     mailing…") describes it as automatic. It is **pull, not push** — and a family waiting for an
     envelope that is never coming misses the screen. This is the correction.
  - **The phone-completion option is the accessibility feature and was missing:** a nurse will do
     the checklist with you over the phone. That is the route for a parent with low literacy, no
     printer, or no fixed address.
  - **The best sentence on the page is not in the row**, and it is the proactivity content the
     product exists to surface: *"If you have questions or concerns about your child's development
     at any age, speak to your health care provider or call Public Health at 519-575-4400 to speak
     with a nurse. **Don't wait and see if they will 'catch up' to other children their age. The
     earlier your child receives support, the more likely they are to reach their full
     potential.**"* Note "**at any age**" — the door is not limited to 18 months.
  - **The finder's own doubt is resolved: this is routing knowledge, not a Layer 1 benefit row.**
     Nothing is granted. It ships as *how to get a developmental concern taken seriously in
     Waterloo Region, and the number to call* — which is worth more to a worried parent than most
     benefit rows.
- **Catchment, per municipality:** all seven ✅.
- **Dated facts:** none.

---

### W070 Revive Occupational Therapy
- **VERDICT:** PHONE — currency cannot be settled from the web; do not ship until a call lands
- **Six tests:**
  1. *Entity* — ⚠ **one-and-a-half legs, not two.** Own domain `reviveoccupationaltherapy.ca`
     (200) names a practitioner, **Alexandra Bowen**, MOT (University of Sydney), and asserts she
     is *"registered and in good standing with the College of Occupational Therapists of
     Ontario."* **That is the site's claim about itself, not a registry hit** — and the brief is
     explicit that a self-asserted credential is not the registry leg. COTO does publish a public
     register (`otportal.coto.org` / coto.org "List of Registered Occupational Therapists"); I did
     not get an entry out of it within budget. **The registry leg is OPEN.**
  2. *URLs* — homepage 200, ~220 KB, read. No child pages verified.
  3. *Catchment* — ⚠ **the row is WRONG, and wrong in the direction that under-serves.** The row
     says *"Cambridge and Kitchener only within Waterloo Region."* The site's own service-area
     list reads: *"Hamilton, Brantford, Cambridge, Guelph, Brant, Norfolk, Haldimand, Brampton,
     **Kitchener, Waterloo**, Woodstock."* **The City of Waterloo is named.** A second, shorter
     list elsewhere on the site ("Hamilton, Brantford, Brant, Cambridge, Kitchener, Guelph, and
     MORE!") is what the finder quoted. Both exist; the longer one is the operative one. Either
     way **the four townships are named by neither** — no North Dumfries, Wellesley, Wilmot or
     Woolwich.
  4. *In-population* — ⚠ **narrower than the row implies, and the row does not say so.** The
     practice describes itself as serving **"adults and seniors in Southern Ontario."** The row's
     quote ("individuals with physical, mental, learning, and developmental disabilities") is
     marketing prose; the service list is **ADP authorisation for walkers, manual wheelchairs,
     power wheelchairs and scooters**, home safety assessments, mobility-aid training and fall
     prevention. **This is a mobility-equipment prescriber for adults. It is not a paediatric
     service and must never be surfaced for a child.**
  5. *Contact* — **226-552-8336** confirmed; **added:** `Reviveinhome@gmail.com`, fax
     519-964-8336. ⚠ **Head office is BRANTFORD, Ontario** — the row says "no fixed clinic address
     published"; there is a published head office and it is **outside Waterloo Region entirely.**
     A Gmail address as the practice's published contact is itself a signal about scale.
  6. *Currency* — ⚠⚠ **FAILS.** The site's footer reads **"Copyright © 2023 Revive In-Home
     Occupational Therapy Services - All Rights Reserved."** No dated posts, no sitemap `lastmod`,
     no review date, nothing later than 2023 anywhere I could reach. **Three years stale, on a
     GoDaddy shell, for a sole practitioner.** The six-test bar requires *a DATED first-party
     artifact*; there is none.
- **What moved:** the catchment (Waterloo city added, and it was omitted); the address (Brantford
  head office, not "none published"); the population (adults and seniors, not all-ages); the legal
  name (**Revive In-Home Occupational Therapy Services**, not "Revive Occupational Therapy"); and
  the currency verdict, which went from the finder's MEDIUM-LOW to a fail.
- **If it does not ship, the family still has an answer, and this is the more useful finding:**
  **ADP requires an authoriser, not this authoriser.** Mobility-device ADP authorisation is done
  free by hospital and Ontario Health atHome occupational therapists and by many clinics. A row is
  not needed for a family to get an ADP walker or wheelchair funded, so rejecting this costs
  nothing — which is why the currency bar should be held rather than waived.
- **Phone item for `notes/phone_ledger.md`:** call **226-552-8336** — (a) is the practice taking
  new Waterloo Region clients in 2026? (b) does it serve the four townships? (c) COTO registration
  number for Alexandra Bowen, to close the registry leg. Priority: LOW — see above.
- **Catchment, per municipality (as claimed by the site):** Kitchener ✅ · Waterloo ✅ ·
  Cambridge ✅ · North Dumfries ❌ · Wellesley ❌ · Wilmot ❌ · Woolwich ❌.

---

### W075 GRT discounted 2-ride fare card pilot for community agencies
- **VERDICT:** REJECT as a row — SHIP the fact inside Grand River Transit's row instead
- **Six tests:**
  1. *Entity* — Grand River Transit, an operating division of the Region of Waterloo. PASS.
  2. *URLs* — the post is **200 and dated on its face "Apr 14, 2026"**, and I read it. ⚠ **But its
     own onward link is dead: the post directs readers to `grt.ca/2ride`, which 404s.** A dated
     first-party post pointing at a dead child page — the exact parent-lives-child-dies failure
     the brief names, on the transit authority's own site.
  3. *Catchment* — region-wide, verbatim *"all eligible agencies in Waterloo Region"*. PASS.
  4. *In-population* — ⚠ **FAILS, and the finder said so honestly.** The post frames the pilot as
     reducing *"transportation barriers for clients"* generically. **Disability is nowhere in it.**
     More decisively: **this is not a benefit a family can receive.** It is a purchasing discount
     available to *agencies*. A caregiver cannot apply, cannot qualify, and cannot be referred.
  5. *Contact* — Grand River Transit, 250 Strasburg Rd, Kitchener N2E 3M6, **519-585-7555**. Fine.
  6. *Currency* — strong: dated 14 April 2026 and corroborated independently by the Region's fee
     by-law appendix. PASS.
- **What moved:**
  - **Two terms the row does not carry, and they decide whether an agency bothers:** the cards
     **expire after two years**, and there are **no exchanges or refunds**.
  - **The route the row calls "not published" IS published — and it is broken.** The post says to
     go to `grt.ca/2ride`; that URL returns 404. So the workable route today is the phone,
     **519-585-7555**, and the row's guess was accidentally right for the wrong reason.
  - Confirmed unchanged: **$3 discounted / $5 regular · up to 250 cards per agency · $25,000
     budget cap · first come, first served · started 14 April 2026.**
- **Why REJECT as its own row:** it fails the in-population test outright (no disability hook) and
  it fails the more basic test of being something a family can obtain. Per the project's inclusion
  rule this is **routing knowledge for a worker**, not a Layer 1 row. Carry it as one sentence
  inside a GRT row: *"Some community agencies can buy discounted GRT 2-ride cards and hand them to
  clients — if you are working with an agency, ask whether they have any."*
- **Dated facts (both windows), for whichever row absorbs it:**
  - *"The pilot opened 14 April 2026 and runs until the $25,000 budget is spent"* — no end date is
     published, so **never** write "the pilot has ended".
  - ⚠ *"The regular price of a 2-ride agency card **rose from $5.00 to $6.00 on 1 July 2026**"* per
     the Region's fee by-law appendix. **The finder wrote this as a future event ("its regular
     price rises to $6.00 on 1 July 2026"). Today is 22 August 2026 — it has already happened.**
     The $6.00 is the current regular price and the row must say so.

---

### W080 The Counselling Collaborative of Waterloo Region (CCWR)
- **VERDICT:** SHIP-WITH-CORRECTION — the row's agency list is wrong and its best fact is missing
- **Six tests:**
  1. *Entity* — **PASS, on a surface the row does not have.** CCWR has **its own live site,
     `counsellingwr.ca` (200)**. The finder's row carries **no URL at all** and evidenced the
     collaborative only from Region news prose. Second leg: the Region of Waterloo is a named
     funder ("funded in part by the Region of Waterloo", with United Way Waterloo Region
     Communities).
  2. *URLs* — `counsellingwr.ca` **200**, member list and intake read;
     `counsellingwr.ca/ontario-structured-psychotherapy-program/` exists. ⚠ Guessed child
     `counsellingwr.ca/fees/` **404s** — the fee prose is on the home page, not a `/fees/` path.
  3. *Catchment* — **"Waterloo Region."** The site publishes **no township-by-township agency
     assignment**, which is the finder's one over-claim: the row asserts Porchlight covers
     "Cambridge / North Dumfries" and Woolwich Counselling covers "Woolwich". Woolwich
     Counselling's own site *does* name Woolwich and Wellesley (see W090); **Porchlight's
     North Dumfries claim is not sourced here and must not be asserted from this row.**
  4. *In-population* — **PASS and now quotable.** *"Recipients of OW or ODSP qualify for 8 free
     counselling sessions through the Counselling Collaborative Program."* ODSP receipt is the
     eligibility key — income-based with an explicit disability route in.
  5. *Contact* — **519-884-0000** (intake worker; "ext 0" for reception), **Monday to Friday**
     business hours. **The row carried no phone number.** Alternative route, verbatim: *"To request
     counselling services, please contact your preferred Counselling Collaborative Agency
     directly."*
  6. *Currency* — live collaborative site with a current member roster and a current Ontario
     Structured Psychotherapy page. Adequate; no printed review date. PASS.
- **What moved — and the first item is the most consequential correction in this batch:**
  1. ⚠⚠ **THE COLLABORATIVE HAS SIX MEMBER AGENCIES, NOT FIVE, AND THE MISSING ONE IS
     `MUSLIM SOCIAL SERVICES WATERLOO REGION`.** The roster, verbatim from CCWR's own site:
     *"Camino Wellbeing + Mental Health, Interfaith Counselling Centre, **Muslim Social Services
     Waterloo Region**, Porchlight Counselling & Addiction Services, Shalom Counselling Services,
     Woolwich Counselling Centre."* The finder's row names five and drops exactly the
     minority-serving member — **the same failure shape the Waterloo calibration brief records for
     the CDN 403s that hit "stigmatised- and minority-serving bodies hardest."** A Muslim family in
     Waterloo Region reading our row would be told their own community's agency is not part of the
     free-counselling programme. It is.
  2. **The row's headline benefit is unstated: EIGHT FREE SESSIONS.** *"If you're a recipient of OW
     or ODSP, you qualify for 8 free counselling sessions through the Counselling Collaborative
     Program."* The row carries an *envelope* figure (~$500K) and a near-cut; a caregiver cannot
     use either. They can use "eight sessions, free, if you're on ODSP."
  3. **"Camino" is the current name.** The programme's own long-standing member was **KW
     Counselling Services / Carizon**; it is now **Camino Wellbeing + Mental Health**, and the
     legacy domain `kwcounselling.com/people-on-owodsp/` **now 404s.** Any row citing KWCS or
     Carizon as a live agency name is stale.
  4. **General fee rule added:** *"Fees are calculated based on your income and ability to pay"*
     and *"You may be eligible for one of our fully funded services."*
  - ⚠ **CORROBORATION CHECK:** the two `211ontario.ca` hits for CCWR carry record id **73443619** —
     **8 digits, the 211 family** — and both URLs (`/service/73443619/…agency/…` and
     `/service/73443619/…`) are **the same record on the same backend**, published twice. Not two
     witnesses. The independent legs are `counsellingwr.ca` and the Region's funder statement.
- **Catchment, per municipality:** the *collaborative* covers all seven ✅ through its member set;
  the *sites* cluster in Kitchener, Waterloo and Cambridge, with Woolwich Counselling reaching
  Woolwich and Wellesley. **North Dumfries has no named member site** — the finder's Porchlight
  claim is unsourced.
- **Dated facts:** the finder's "~$500K envelope and dated near-cut" were **not re-verified** and
  must not ship without a source; a funding-decision date that has since passed is exactly the
  both-windows trap. Ship the eight sessions and the phone number; leave the budget politics out.

---

### W085 Hospice Waterloo Region
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — accredited community hospice; own domain `hospicewaterloo.ca`, two physical sites,
     a residence with its own line. PASS.
  2. *URLs* — `/client-services/` **200** and `/faq/` **200**, both read in full. Parent and child
     both live. PASS.
  3. *Catchment* — ⚠ **narrower than "region-wide" in one important way, and the row must quote
     it.** Verbatim from the FAQ: *"Hospice Waterloo Region offers all programs and services to
     **residents of the Region of Waterloo** at no charge."* That is a **residency test** — the
     free-of-charge promise is tied to living in the Region. All seven municipalities qualify;
     someone from Perth East or Wellington does not.
  4. *In-population* — **PASS, verbatim and unusually wide:** *"Hospice palliative care is
     appropriate for any patient / client and or family affected by a life-threatening illness due
     to **any diagnosis, with any prognosis, regardless of age**."* No age gate, no diagnosis gate.
     Note the population fit: this serves *life-threatening illness*, so it reaches our families
     through a child or adult with a life-limiting condition, and — importantly — through
     **bereavement and caregiver support**, which are open to the family, not just the patient.
  5. *Contact* — **CORRECTED AND COMPLETED.** Row carried one address and one number. Actual:
     **head office / residence 100 Solstice Way, Waterloo, ON N2K 0G3 · 519-743-4114**;
     **Cambridge office: Langs Community Hub, 1145 Concession Road, Cambridge, ON N3H 4L5**
     (the row had "Cambridge office at the…" truncated to nothing); **residence line
     226-666-3547**, a separate number the row did not have.
  6. *Currency* — first-party `wp-json` `modified` dates through **7 August 2026**. Strong. PASS.
- **What moved:**
  - **The Cambridge address is now real**, and it matters structurally: Hospice's Cambridge site is
     **inside Langs Community Hub** — the same building that houses Ahwenehaode's Cambridge clinic
     (W177) and that appears in WRDSB's care-and-treatment partner roster (W100). One address,
     three of this batch's rows.
  - **Self-referral is confirmed verbatim and is stronger than the row says:** *"Community members
     looking for help do not need to fill in a form. Please call us directly."* Health
     professionals use a form; families do not. That sentence should be in the row.
  - **The full programme list, which the row lacks:** Volunteer Visiting · **Day Away Program** ·
     Complementary Therapies · **Transportation** · Hair Salon · Vigiling · Legacy Activities ·
     Bereavement Walking Group · One-to-One Bereavement Support · Professional Counselling.
     **Day Away is respite** and **Transportation** is a transport row in its own right; neither is
     visible in the candidate as written.
  - ⚠ **ONE FINDER CLAIM DOES NOT HOLD.** The row asserts *"Children's streams exist (Healing…)"*.
     **Neither `/client-services/` nor `/faq/` lists any children's or youth programme.** What the
     FAQ has is youth *volunteer* opportunities and family support. **Do not ship a children's
     stream.** "Regardless of age" means a child is not excluded — it is not evidence of a
     paediatric programme, and those are different promises to a bereaved parent.
  - Confirmed and NOT moved: free ("at no charge", verbatim), 100 Solstice Way, 519-743-4114.
- **Catchment, per municipality:** all seven ✅ by residency; **non-residents ❌** for the
  free-of-charge promise.
- **Dated facts:** none with a future effective date.

---

### W090 Woolwich Counselling Centre — ADHD services and the ODSP fee route
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — own domain `woolwichcounselling.org`; **CRA charitable registration
     11930 2099 RR0001** (the finder's registry leg, and it is the right kind of leg); and a
     **member agency of the Counselling Collaborative** (W080), independently corroborated on
     `counsellingwr.ca`. Three legs. PASS.
  2. *URLs* — `/adhd-services/` **200** and `/fees/` **200**, both read. PASS.
  3. *Catchment* — ⚠ **THE ROW IS WRONG AND IT UNDER-SERVES A WHOLE TOWNSHIP.** The row records
     the free-first-session catchment as **Woolwich**. The page says, verbatim: *"Try your first
     session for free at Woolwich Counselling Centre if you are a resident of **Woolwich or
     Wellesley Township**! This applies to all clients who have no other funding sources."*
     **Wellesley is in and the row leaves it out.** Wellesley is one of the two townships this area
     is structurally thinnest on; dropping it here is exactly the wrong place to drop it.
     ⚠ Second half of the same sentence is also missing from the row and is a real limit:
     **the free session applies only to clients with no other funding source.**
  4. *In-population* — PASS. Adult ADHD occupational therapy plus a children's stream; and the fee
     page's funded routes name ODSP explicitly (below).
  5. *Contact* — **519-669-8651** confirmed, **65 Memorial Ave, Elmira, ON N3B 2R9** confirmed. The
     row's two satellite sites (Breslau, inside Achieve Balance; St. Jacobs, inside Hallow
     Wellness) were **not** re-confirmed on the pages I read — carry them, but sourced to the
     contact page the finder read, not to `/adhd-services/`.
  6. *Currency* — sitemap `lastmod` on `/adhd-services/` is **2025-02-25** — 18 months old. The
     agency's live membership of CCWR (confirmed today on `counsellingwr.ca`) is the current
     evidence. Adequate. PASS.
- **What moved:**
  - **Wellesley added to the free-first-session catchment** (above) — the most consequential change
     in this row.
  - **The "no other funding sources" condition added.**
  - ⚠ **The row says the ADHD service is occupational-therapy-led. That is true for adults ONLY.**
     Named on the page: **Kate Suffling, Registered Occupational Therapist** delivers the adult
     ADHD service ("Occupational Therapy for ADHD: Making the Everyday Possible"); **Jessie Quinn,
     Registered Social Worker** delivers the children's/family stream. The row's framing
     ("Occupational-therapy-led ADHD support for adults **and children**") would tell a parent
     their child gets OT. They get social work. Two named practitioners, two different professions,
     two different services.
  - **The ODSP fee route is confirmed verbatim and unchanged:** *"we also work with various
     employee assistance plans, and offer subsidized or funded counselling provided through
     specific programs such as some doctor's referrals, Ontario Works, **Ontario Disability Support
     Program**, or Victim's Services."* Nothing moved.
  - **Sliding scale confirmed verbatim:** *"Fees are calculated on a sliding scale according to
     family income and number of family members."*
  - **The second, better door is missing:** as a CCWR member this agency also delivers the
     collaborative's **8 free sessions for OW/ODSP recipients** (W080). A Woolwich or Wellesley
     family on ODSP has *two* free routes here and the row shows neither clearly.
- **Catchment, per municipality:** **Woolwich ✅ · Wellesley ✅** (free first session, explicit) ·
  everyone else — served on the sliding scale, no free session.
- **Dated facts:** none with a future effective date.

---

### W095 Hidden Acres Mennonite Camp — LINC
- **VERDICT:** SHIP-WITH-CORRECTION — but it is an OUT-OF-AREA provider and must be labelled one
- **Six tests:**
  1. *Entity* — registered charity (CanadaHelps listing), member of Mennonite Camping Association,
     own domain, **plus an Ontario Trillium Foundation Resilient Communities Fund grant in OTF's
     own open-data file**. Registry leg is solid. PASS.
  2. *URLs* — `hiddenacres.ca` (200, after a 301 from `www.`), `/programs/linc` **200**,
     `/about/contact-maps` **200**. Parent and both children live and read. PASS.
  3. *Catchment* — ⚠⚠ **THE FINDER'S WARNING IS CORRECT AND I ALMOST OVERTURNED IT. The camp is in
     PERTH EAST, PERTH COUNTY — outside Waterloo Region.** The mailing address says
     **"1921 Line 37, New Hamburg, ON N3A 4B5"**, and *New Hamburg is in Wilmot Township, Waterloo
     Region* — so the address reads as in-region and is not. The camp settles it on its own contact
     page: **"Replace 'New Hamburg' with 'Perth East' in GPS."** It is also indexed by
     **Perth-Huron's** information service, not Waterloo's.
     **This is the same structural fact the § WATERLOO addendum records for home care, in a second
     guise: the N3A postal FSA straddles a boundary.** There it splits Waterloo Wellington from
     South West; here it splits Waterloo Region from Perth County. **A Waterloo postal code is not
     a Waterloo municipality, and a New Hamburg address is not necessarily Wilmot.**
     The camp publishes no catchment sentence; it publishes driving directions. Nothing stops a
     Waterloo Region family attending — but it is **~15 minutes past the regional boundary**, it is
     **not** a Waterloo Region service, and no Regional or Waterloo funding reaches it.
  4. *In-population* — **PASS, with exclusions the row must carry.** LINC = *"Learning IN
     Community"*, *"a place of connection and growth for young adults with special needs"*,
     **ages 18+**, **4:1 staff ratio**. ⚠ **Exclusions, verbatim: participants must be "generally
     independent in the washroom and not have any aggressive behaviors"** and must *"be able to
     participate fully."* The programme also states it *"will NOT have the same level of support
     that SYAC affords."* **These are the sentences a caregiver needs first**, and a row that omits
     them sends a family with a higher-support adult to be turned away at intake.
  5. *Contact* — **CORRECTED.** The row carried the coordinator only (**Cassie Lebold,
     cassie@hiddenacres.ca**). Added: **camp phone 519-625-8602 · info@hiddenacres.ca ·
     1921 Line 37, New Hamburg, ON N3A 4B5 (Perth East)**. A row with an email and no phone is a
     bad row for a family in crisis.
  6. *Currency* — dated OTF grant plus a live CampBrain registration system
     (`hiddenacresmcrc.campbrainregistration.com`) — a booking engine that is configured for the
     current season is real currency evidence. PASS.
- **What moved:** the phone number; the exclusions; the schedule; and the *label*. Also **$110/day
  confirmed verbatim** — nothing moved there.
- **Schedule, which the row lacks:** *"Two day programs will run on Mondays and Tuesdays each week
  from September to May… 9:30 am and finish our day at 4:30pm."* Combined with the row's *"You can
  sign up for as many or as few of the days"*, that is a **two-day-a-week, September-to-May adult
  day programme at $110/day** — i.e. roughly $220 a week for a family paying privately, or the
  thing a Passport budget buys. Say the price in the unit families think in.
- **Catchment, per municipality:** **none of the seven** — the camp is outside the Region.
  Attendance is open to anyone who travels; nearest Waterloo Region municipality is **Wilmot**.
- **Dated facts (both windows):** *"the LINC day programme runs Mondays and Tuesdays from September
  to May"* — a recurring season, safe as written. **Do not** write "runs until May 2026"; that has
  already passed and the next season begins in weeks.

---

### W100 WRDSB Education and Community Partnership Programs (ECPP) / Care and Treatment (CTEP)
- **VERDICT:** SHIP-WITH-CORRECTION — as CONTEXT + a provider roster, never as a family-facing row
- **Six tests:**
  1. *Entity* — Waterloo Region District School Board, a statutory public body; the instrument is
     its own Special Education Plan. PASS.
  2. *URLs* — the plan PDF **`wrdsb.ca/wp-content/uploads/Draft-WRDSB-Special-Education-Plan-2025-2026.pdf`
     loaded 200, 3.5 MB, 163 pages, extracted locally with `pypdf` (359,110 characters) and
     Appendix 9-D read in full at page 101.** PASS — and this is the row where the primary document
     mattered, because the roster is not on any web page.
  3. *Catchment* — WRDSB's jurisdiction: **all seven municipalities**, with the individual sites in
     Kitchener, Waterloo, Cambridge and Wilmot. ⚠ **WRDSB is the PUBLIC board only.** The Catholic
     board (WCDSB) runs a parallel set; a Catholic-board family is not served by this roster.
  4. *In-population* — verbatim from the appendix: funded *"for students who are unable to attend
     regular or special education classes within a community school for a variety of reasons."*
     **One entry is squarely in-population** — item 5, *"Adonai - Sunbeam Lodge · Live-In Care and
     Treatment for the Developmentally Challenged."* The rest are mental health, addictions,
     FASD, young-parent and **custody**. PASS, narrowly.
  5. *Contact* — WRDSB 519-570-0003, 51 Ardelt Avenue, Kitchener N2C 2R5; Special Education
     Superintendent Jodi Albrecht, jodi_albrecht@wrdsb.ca. ⚠ **These are board contacts and the
     board is NOT the door** — see below.
  6. *Currency* — the appendix's own title block reads **"Care, Treatment, Custodial and
     Correctional (ECPP) Programs and Services 2025-2026."** Dated, first-party, current school
     year. PASS.
- **What moved — the roster the row carries is not the roster in the document:**
  - ⚠⚠ **THE FINDER'S EIGHT NAMES ARE NOT THE DOCUMENT'S EIGHT ENTRIES.** The row lists
     *"Lutherwood, Pioneer Youth, Ray of Hope, Hatts Off, Langs, Temenos, Pine Grove and Adonai."*
     Appendix 9-D reads, verbatim and numbered:
     1. **Lutherwood** Treatment (Day & Live-In) — 6 teachers
     2. **Pine Grove - Pioneer Youth Services** · Care and Treatment, Pioneer Youth Services, Group
        Homes — 2 teachers *(one entry, which the row splits into two names)*
     3. **Ray of Hope** · Anchors (1 teacher) · **Secure Custody** (3 teachers) · Youth Support
        Services / Day Treatment for Addictions and Mental Health support (2 teachers)
     4. **Camino for Pregnant and Parenting Youth** · Young Parent Resource Centre, Day and
        Live-In Programs — 2 teachers **← MISSING FROM THE ROW ENTIRELY**
     5. **Adonai - Sunbeam Lodge** · Live-In Care and Treatment for the Developmentally Challenged
        — 1 teacher
     6. **7th Inning & Spark – Lang's Farm** · Day Treatment Programs — 2 teachers, 1 CYW
        *(the row's "Langs" is this, and it is a farm-based day-treatment programme, not
        Langs Community Health Centre — different body, same-sounding name)*
     7. **Haddington (Hatts Off)** · Care and Treatment, Hatts Off Group Homes — 2 teachers
     8. **Temenos – Camino** · FASD – Care and Treatment — 1 teacher
     So: **Camino appears twice and the row has it zero times**, and **"Langs" is a name collision
     the row would propagate.**
  - ⚠ **TWO OF THE EIGHT ARE CUSTODY/CORRECTIONAL, AND THE ROW DOES NOT SAY SO.** The appendix's
     own title is *"Care, Treatment, **Custodial and Correctional**"*; Ray of Hope runs **Secure
     Custody** with three teachers, and its Anchors stream is described as *"Connection to
     Probation Officer and YJ system."* The finder calls this list *"the single best enumeration of
     the region's youth day-treatment and live-in treatment providers."* It is partly a list of
     **youth justice placements**. Presenting it undifferentiated to a caregiver is a real harm.
  - **`Adonai - Sunbeam Lodge` connects to Layer 1 already:** `grep -ic Sunbeam` returns 1 hit in
     each of `data/programs.csv` and `data/local_resources.csv`. Sunbeam is carried; the Lodge's
     ECPP education agreement is not, and is a genuine addition to an existing row.
  - **The row's "NOT a direct family route" caveat is correct and must survive.** Access is via the
     treatment agency, not the board. Keep it.
- **Catchment, per municipality:** WRDSB-wide (all seven) ✅ for the public board; **WCDSB families
  ❌** — a separate roster this row does not cover.
- **Dated facts (both windows):** *"the 2025-2026 partner roster"* — phrase as *"as set out in
  WRDSB's Special Education Plan for the 2025-2026 school year (amended July 2025)"*, which stays
  true after the 2026-2027 plan appears. **Do not** write "current partners are…".

---

### W105 Jordan's Principle navigation and purchasing — SOAHAC
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Southwest Ontario Aboriginal Health Access Centre, an Indigenous-governed health
     access centre; delivered **in partnership with Indigenous Services Canada**, a federal
     department. Governmental leg satisfied. PASS.
  2. *URLs* — `soahac.on.ca/services/jordans-principle` **200** and read. PASS.
  3. *Catchment* — ⚠ **the row states a HEALTH-REGION label as if it were a place, and it needs
     unpacking.** Verbatim: *"Jordan's Principle Location Availability: London · **Waterloo
     Wellington** · Owen Sound · Windsor."* "Waterloo Wellington" is the **health region**, not a
     municipality — it spans Waterloo Region *plus* Wellington County and Guelph, and (per
     § WATERLOO) it does **not** cleanly contain Wellesley and Wilmot, parts of which sit in South
     West. For this row that ambiguity is harmless in one direction — SOAHAC also serves *South
     West* from London — but the row must not be written as "serves Waterloo Region"; write
     **"SOAHAC runs a Jordan's Principle service at a Waterloo Wellington location; call to confirm
     it covers your address."**
  4. *In-population* — **PASS, and this row's eligibility clause is the one families never hear.**
     Verbatim: *"First Nations children with status, entitled to status, recognized by their band,
     or have at least one parent/guardian with status."* Four routes in, not one — a child without
     status still qualifies if a parent has it. And the substantive-equality clause: *"In order to
     ensure substantive equality, this can also include services that are not ordinarily available
     to other children."* That sentence is why Jordan's Principle funds things no other programme
     will.
  5. *Contact* — ⚠ **EMAIL ONLY, and the row does not flag it.** `JordansPrinciple@soahac.on.ca`
     is the sole contact published on the service page; **no phone number appears on it.** For a
     family in crisis with no email, that is a broken door. **Flag it and source a phone before
     shipping** (SOAHAC publishes site numbers elsewhere on its own domain).
  6. *Currency* — live page inside SOAHAC's current service architecture; **no printed date.**
     Thin — the ISC partnership is ongoing but the page evidences no review. Acceptable for a
     federally-funded standing programme; noted.
- **What moved:**
  - **The service is more than navigation.** The page describes *"professional navigation and
     family support"* covering **applications, documentation, referrals and navigating the
     system** — the row's title says "navigation and purchasing" but the page does not say
     "purchasing". Do not assert a purchasing function this page does not describe.
  - **The Waterloo Wellington label was unpacked** (above).
  - **The email-only contact gap was found.**
  - **NEW to Layer 1 for this part of the province, and the row shape exists.** `grep` finds two
     Jordan's Principle rows — `prog_dbcfs_jordans_principle` (Dnaagdawenmag Binnoojiiyag) and
     `prog_bfn_jordans_principle_navigator` (Beausoleil First Nation) — **both Simcoe-area**, and
     **`grep -ic soahac` returns 0 in both CSVs.** Author to match those two.
- **Catchment, per municipality:** Kitchener ✅ · Waterloo ✅ · Cambridge ✅ (all Waterloo Wellington)
  · **Wellesley and Wilmot — confirm by address**, since parts sit in South West, which SOAHAC also
  serves from London · North Dumfries ✅ · Woolwich ✅.
- **Dated facts:** none.

---

### W110 bitKIDS Behaviour Consulting
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — own domain `bitkids.ca` (200) **plus** wwhealthline record **214605** (6-digit,
     healthline family — a different backend from the 211 skins). Private incorporated clinic.
     PASS.
  2. *URLs* — homepage 200 and read; the finder additionally enumerated 24 pages via
     `wp-json/wp/v2/pages` with `modified` dates. Parent and children live. PASS.
  3. *Catchment* — ⚠ **the two sources disagree and the row picks the narrow one.** The clinic's
     own site: *"Serving families in **Kitchener, Waterloo, Cambridge, Guelph** and surrounding
     areas."* The index record 214605: Area Served **"Kitchener and area."** Per the brief,
     catchment comes from the record's own service-area and eligibility prose — but here the
     *first-party* statement is wider and more recent. **Write the clinic's own list, and note that
     it reaches outside Waterloo Region into Guelph** (so it is a Waterloo-Wellington-shaped
     provider, not a Waterloo-Region one). **No township is named by either source.**
  4. *In-population* — PASS. Record 214605 Eligibility/Target Population, verbatim: *"Children that
     face challenges with mental health and autism."* Services: **1:1 Applied Behaviour Analysis ·
     Caregiver Coaching and Consultation · Determination of Needs (DON) Meeting Preparation ·
     Urgent Response Service.**
  5. *Contact* — **519-742-5437 · info@bitkids.ca · 1601 River Rd E, Suite 202, Kitchener, ON
     N2A 3Y4**, from record 214605. ⚠ **The phone and street address are NOT on the clinic's own
     homepage** — only the email is. So the contact leg rests on the index; consistent, but
     single-sourced. Note it.
  6. *Currency* — **strong and double-sourced:** first-party WordPress `modified` timestamps
     (homepage 2026-05-20, IBI page 2026-04-28) **and** record 214605 *"last completely updated
     March 10, 2026."* PASS.
- **What moved:**
  - **Catchment widened to the clinic's own wording, and the Guelph reach flagged** (above).
  - ⚠ **The row asserts bitKIDS delivers the Ontario Autism Program Urgent Response Service
     "through Sunbeam Developmental Resource Centre."** The clinic's own homepage lists **"Urgent
     Response Service"** as one of its four services and **names no partner.** The Sunbeam linkage
     comes from the *index* record's prose, not from the clinic. Both sides quoted; the row should
     say the clinic offers URS and that the index describes it as delivered through Sunbeam —
     **and Sunbeam is already in Layer 1**, so this is a link between two carried entities, not a
     new claim.
  - **`Determination of Needs (DON) Meeting Preparation` is the most caregiver-useful item here
     and the row buries it in a URL list.** A paid service whose whole purpose is preparing a
     family for the OAP Determination of Needs meeting is exactly the navigation artifact this
     product exists to surface. Give it a sentence.
  - **Cost:** record says **"Set fees."** No price published. This is the fee-for-service tier —
     spendable with OAP/SSAH funding. The row's framing is right; the absence of a price is a real
     gap a family will hit and should be stated, not glossed.
  - `grep -ic bitKIDS` → **0 / 0.** NEW, confirmed.
- **Catchment, per municipality:** Kitchener ✅ (clinic) · Waterloo ✅ · Cambridge ✅ · four townships
  **not named by either source — unknown, do not claim** · plus Guelph, outside the Region.
- **Dated facts:** none with a future effective date.

---

### W115 Recreational Respite
- **VERDICT:** SHIP-THIN — real, current and region-claiming, but with no Waterloo presence
- **Six tests:**
  1. *Entity* — own domain `recrespite.com` (200) plus a service record on
     `west.behaviouralsupportsontario.ca` (**record 74566**, 5-digit — healthline family). A
     private fee-for-service company, not a charity; no registry leg of the CRA kind exists or is
     needed. PASS.
  2. *URLs* — homepage 200. ⚠ **Guessed child `recrespite.com/waterloo-region` 404s — there is no
     Waterloo landing page.**
  3. *Catchment* — ⚠ **two first-party-ish surfaces, two different answers, and the row must carry
     the specific one.** Record 74566 Area Served, verbatim and complete: *"Hamilton, London,
     Toronto, Bruce County, Dufferin County, Durham Region, Grey County, Halton Region, Niagara
     Region, Peel Region, **Waterloo Region**, York Region, and Ottawa."* The company's **own
     homepage today says only "Ontario & British Columbia"** — broader, and it no longer prints the
     13-region list the finder quoted. So *the naming of Waterloo Region survives only in the index
     record*, which is nine days old. Ship the index's list, sourced to the index.
  4. *In-population* — PASS, verbatim from record 74566: *"Children, youth and adults with
     disabilities, mental health experiences, and/or barriers to participation."* And the
     caregiver-facing clause the row rightly highlights: services *"can be used as respite for a
     caregiver."* **No diagnosis required.**
  5. *Contact* — **1-877-855-7070 · info@recrespite.com · Alliston, ON.** ⚠ **The phone number is
     on the index record and NOT on the homepage I loaded** — the company's own site publishes the
     email only. Consistent across sources, but single-sourced for the number.
  6. *Currency* — **strong: record 74566 last updated 13 August 2026 — nine days ago**, plus the
     finder's first-party sitemap `lastmod` of 2026-08-07. PASS.
- **What moved:**
  - ⚠⚠ **THE FINDER'S WATERLOO CORROBORATION IS DEAD.** Search still surfaces
     `wrfn.info/CommunityNewsAndUpdates/Recreational-Respite-Programming.htm` — the Waterloo Region
     Family Network's page about this company. **I drove a browser to it (WebFetch got the CDN 403
     the calibration brief names for `wrfn.info`) and the page renders "404 - Page Not Found" on
     WRFN's own live site.** The local witness has been taken down and only the search index
     remembers it. **Method named: browser, not fetch.**
  - **The company's own site has dropped the region list.** That is a change since the finder's
     sweep and it weakens, not strengthens, the Waterloo claim.
  - **No Waterloo address, no Waterloo page, no Waterloo staff named** — head office is **Alliston,
     Ontario**, ~120 km away. The finder said so; it is confirmed and it is why this ships THIN.
  - **Not carried.** The single `grep` hit for "Recreational Respite" in `data/programs.csv` is
     inside **`prog_erinoak_respite`** (ErinoakKids), not a row of its own. The finder was right to
     say "verify which row mentions it" — it is that one, and it is a Peel/Halton row.
  - **Cost confirmed verbatim and unchanged:** *"Some services are free, others have a set fee."*
     **No referral required.**
- **Catchment, per municipality:** the index claims **Waterloo Region** without municipal
  breakdown. **No evidence for any specific municipality**, and none for the four townships.
  Write it as *"says it serves Waterloo Region; delivers from Alliston; call to confirm they cover
  your town."*
- **Dated facts:** none with a future effective date.
- **Note for the orchestrator:** **Waterloo Region Family Network (`wrfn.info`, 500 Hallmark Drive,
  Waterloo N2K 3P5, 519-886-9150, info@wrfn.info, © 2026)** is live, is named by the Region as a
  children-with-special-needs partner, and **does not appear anywhere in this batch as a candidate
  in its own right.** It is the region's family-network body. Worth checking whether the pool
  carries it at all.

---

### W120 Arthritis Society Canada — Arthritis Rehabilitation and Education Program (AREP)
- **VERDICT:** SHIP-WITH-CORRECTION — the finder's stated gap is closed
- **Six tests:**
  1. *Entity* — Arthritis Society Canada, a national health charity; the programme is
     **Ontario-government funded**. PASS.
  2. *URLs* — ⚠ **the finder's weakest leg is now fixed.** The row records
     `arthritis.ca/treatment/arthritis-rehabilitation-and-education-program-arep` as a **404 with a
     16,936-byte body** and says the live path was not found. **It is
     `arthritis.ca/campaigns/arep/` (200, read in full)**, with a second live path at
     `arthritis.ca/support-education/support-in-your-community/arthritis-rehabilitation-and-education-program-(arep)`.
     PASS. *(A second instance in this batch of a 404 serving a full-looking body — see W135.)*
  3. *Catchment* — the wwhealthline records give Area Served **"Waterloo-Wellington"** for both
     sites. **The Kitchener site's street address is now sourced: 751 Victoria St S, Kitchener.**
     The national page says only *"Services are available in most regions in Ontario."* The row's
     note about the two out-of-area sister sites (AREP **Erin** 222848, AREP **Palmerston** 222847)
     is right and should stay, so the catchment is not over-drawn.
  4. *In-population* — PASS. *"AREP provides a range of services for children and adults with
     arthritis."* Children explicitly included. Juvenile idiopathic arthritis is a lifelong
     disabling condition inside our population.
  5. *Contact* — **1-800-321-1433 ext. 3307**, confirmed on the national page and both index
     records. Consistent across three sources. PASS.
  6. *Currency* — index records *"last completely updated April 8, 2026"*; `arthritis.ca`
     `page-sitemap.xml` `lastmod` **2026-08-21**. Strong. PASS.
- **What moved:**
  - ⚠ **THE ELIGIBILITY GATE IS TIGHTER THAN THE ROW SAYS, AND THE TWO SOURCES DISAGREE.** The
     index records say *"Ontario residents of all ages (including children) with a **suspected or
     confirmed** arthritis diagnosis."* **Arthritis Society Canada's own page says: *"To be
     eligible for our services, you must have a valid Ontario health card number and have a
     diagnosis of arthritis."*** No "suspected". Both sides quoted. **The first-party wording is
     the one that will be applied at intake**, so the row must say *diagnosis required* and may
     note that the health-line records are looser.
  - ⚠ **"FREE" IS NOT UNQUALIFIED, AND THIS IS THE OMISSION THAT WILL BITE.** Verbatim: *"There is
     no fee for services for eligible clients, **however, you will be required to pay for splints
     and equipment if required**."* The row says flatly "Free to Ontario residents with a valid
     OHIP card." **A family sent to a free OT and then billed for a splint has been misinformed by
     our row.**
  - **Self-referral is confirmed and is the strong operational fact:** self-referrals are accepted;
     you *"request your free appointment by filling out a self-referral form"* and they contact you.
     No doctor needed. The row had this; it now has a first-party source.
  - **The Kitchener site address (751 Victoria St S) added** — the row carried no address at all,
     only "by appointment only".
- **Catchment, per municipality:** the two named sites are **Kitchener ✅ and Cambridge ✅**; Area
  Served is stated as the **Waterloo-Wellington** sub-region, so the four townships and Waterloo
  city are covered by the sub-region label but have **no named site**. Erin and Palmerston are
  **outside** the Region — do not fold them in.
- **Dated facts:** none with a future effective date.

---

### W125 Canadian Council of the Blind — Waterloo Regional Club
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — ⚠ **the finder had ONE witness; there are now two.** Beyond wwhealthline record
     **214911**, the CCB's own national publication **`Visions`, May 2024**, records the
     **Waterloo, Ontario chapter celebrating its 77th year as one of CCB's original chapters.**
     A national federation's own dated publication naming the local chapter is the federation leg
     the six-test bar asks for. PASS. ⚠ `ccbnational.net/shaggy/chapters-of-the-canadian-council-of-the-blind/`
     **404s** — the chapter list page the finder would have wanted is gone; the *Visions* article
     is what survives.
  2. *URLs* — index record 200. **The club has no own domain**, which is normal for a volunteer
     chapter and is why the registry/federation leg had to do the work.
  3. *Catchment* — record 214911 Area Served: **"Waterloo Region and area."** Address
     **130 Weston Pl, Waterloo, ON N2J 3W1** — a residential address, i.e. a volunteer's home, not
     a facility. **Address is not catchment** (§ WATERLOO): the club claims the Region; it meets
     in Waterloo.
  4. *In-population* — PASS, verbatim: *"People who are visually impaired, blind, or deaf blind."*
     Sensory disability, no age gate published.
  5. *Contact* — **519-572-5435 · 1-877-304-0968 · ccb@ccbnational.net**, wheelchair accessible,
     *"Meeting times vary."* ⚠ **Read the label**: `ccb@ccbnational.net` is the **national**
     address; only 519-572-5435 is local. The row treats them as one contact block.
  6. *Currency* — ⚠ record last updated **1 December 2025** — **nine months old**, the oldest
     currency evidence in this batch. The *Visions* corroboration is May 2024, older still. **This
     is the thin leg and it is genuinely thin.** A volunteer chapter is exactly the kind of body
     that quietly stops meeting.
- **What moved:**
  - ⚠ **THE ROW'S COST LINE IS MISLEADING AND SHOULD BE SOFTENED.** The finder wrote: *"⚠
     'Membership fees' — **a paid-membership club, not a free service. Say so.**"* CCB's own
     membership page asks for a **voluntary $10 membership**. "Paid-membership club" tells a
     blind person on ODSP this is not for them. **Ten dollars, voluntary, is not a barrier and the
     row must not present it as one.** *(Both sides quoted: the index says "Membership fees"; the
     national body says voluntary $10.)*
  - **The second witness was found** (above), taking this from single-witness to corroborated.
  - **The national contact was disambiguated from the local one.**
  - **The double filing is real and useful:** the index files this under **both** Blindness/Vision
     Loss **and** *Fitness, Recreation and Social Programs for People with Disabilities* — so it is
     a social/recreation door as well as a vision-loss one, which is what a peer club actually is.
- **Catchment, per municipality:** claims **Waterloo Region and area** ✅ region-wide; meets in
  **Waterloo**. No township-level evidence.
- **Dated facts:** the "77th year" is anchored to **May 2024** — write it as *"CCB's own newsletter
  described the Waterloo chapter in May 2024 as being in its 77th year"*, never as a live age.
- **Phone item for `notes/phone_ledger.md`:** call **519-572-5435** — is the Waterloo Regional Club
  still meeting in 2026, when and where, and what does membership cost? Priority: MEDIUM (the
  currency leg is the only weak one, and one call closes it).

---

### W130 Canadian Cancer Society — Ontario driving programme (Wheels of Hope) + Travel Treatment Fund
- **VERDICT:** SHIP-WITH-CORRECTION — as a province-wide row, not a Waterloo one
- **Six tests:**
  1. *Entity* — Canadian Cancer Society, a national registered charity. PASS.
  2. *URLs* — `cancer.ca/en/living-with-cancer/how-we-can-help/transportation` **200**, read in full.
     PASS.
  3. *Catchment* — **none specific to Waterloo, confirmed.** The Ontario block is province-wide and
     separates out only **Air Daffodil, which is Northern Ontario only** (100+ km travel). The
     finder's instruction to record it as a province-wide programme available to Waterloo
     residents is correct and must be kept — **do not file this as a local Waterloo body.**
  4. *In-population* — ⚠ **the honest answer is that its most important content is an EXCLUSION.**
     Verbatim: *"you must be able to get in and out of a vehicle without assistance. If you cannot
     travel independently, you must bring a travel escort (at least 18 years of age)"* and
     ***"we are unable to transport wheelchairs."*** The finder called this the single most
     important sentence on the page and was right. **For our population this row is mostly a
     warning**: a wheelchair user with cancer cannot use Wheels of Hope and needs a different
     answer.
  5. *Contact* — Cancer Information Helpline **1-888-939-3333**; **transportation@cancer.ca** is
     for *healthcare professionals requesting the referral form*, not for patients. **Read the
     label** — the row publishes it undifferentiated. Air Daffodil has its own address,
     `airdaffodil@cancer.ca`. A live chat also exists.
  6. *Currency* — `cancer.ca` sitemap `lastmod` values into 2026 and 2026 Wheels of Hope news; the
     transportation page prints no review date. Adequate. PASS.
- **What moved:**
  - ⚠ **THE FAMILY CANNOT SELF-REFER, AND THIS IS THE OTHER HALF OF THE EXCLUSION.** Verbatim:
     *"Clients need to be referred to our volunteer driver program by a member of their healthcare
     team at the hospital or cancer clinic where they are receiving treatment."* The row has this;
     it must be at the top, next to the wheelchair exclusion, because between the two of them most
     of our families are out.
  - **Air Daffodil is NORTHERN ONTARIO ONLY** — irrelevant to Waterloo and must not be carried into
     a Waterloo-facing row as if it were an option.
  - **The Travel Treatment Fund is real but province-scoped:** it offsets *"fuel and taxi or public
     transit fares"* and **"Application forms vary by province."** A row must send an Ontario family
     to the Ontario form, not to a generic fund.
  - `grep -ci "Canadian Cancer Society"` → **0 / 0.** NEW.
- **Catchment, per municipality:** province-wide; no Waterloo-specific arm evidenced. All seven ✅
  by virtue of being in Ontario, none by virtue of a local office.
- **Dated facts:** none.

---

### W135 Conestoga College — Community Integration through Co-operative Education (CICE)
- **VERDICT:** SHIP-WITH-CORRECTION — and one correction is disqualifying for many of our families
- **Six tests:**
  1. *Entity* — Conestoga College, a public Ontario college; programme **Code 1343**, Ontario
     College Certificate, Academic School of Community Services. PASS.
  2. *URLs* — `/fulltime/community-integration-through-co-operative-education/description?id=26778`
     **200** and `…/admissions?id=26778` **200**, both read. ⚠ **The finder's 404 warning is
     confirmed and is worth carrying forward as a method note:** the no-hyphen slug
     `…community-integration-through-cooperative-education` **returns a 404 with a 72,035-byte
     body.** *A body is not a status.* This is the second such case in this batch (see W120).
  3. *Catchment* — **Kitchener – Doon campus, 299 Doon Valley Drive, Kitchener N2G 4M4.** No
     residency test; open province-wide. But **the student must physically get to Doon** — see
     below, because the college makes that an admission requirement.
  4. *In-population* — ⚠⚠ **PARTIAL, AND THE ROW DOES NOT SAY WHERE THE LINE IS.** The programme is
     *"designed to provide individuals with exceptionalities and other significant learning
     challenges the opportunity to experience college life and enhance their academic and
     vocational skills with modified programming and support from Learning Strategists."* But the
     admission requirements include, **verbatim: "A level of independence that does not require
     constant support or supervision"** and *"Demonstrated academic needs which require curriculum
     modifications in order to succeed"* and the ability to *"manage transportation to the college
     and field placements."*
     **This is precisely the brief's "Developmental Disabilities Employment Skills required working
     WITHOUT a support worker" failure.** A young adult with a severe developmental disability who
     needs 1:1 support **is not admissible**, and the row as written reads like the obvious
     post-secondary destination for exactly that family. **Put the independence clause in the row.**
  5. *Contact* — **cice@conestogac.on.ca**, admissions@conestogac.on.ca, domestic applications
     1-888-892-2228. PASS.
  6. *Currency* — live intake selector, current admissions page. PASS.
- **What moved:**
  - **The independence requirement** (above) — the single most consequential change.
  - ⚠ **TWO MORE ADMISSION GATES THE ROW OMITS, BOTH OF WHICH TAKE TIME AND MONEY:** students must
     complete **TB testing** and obtain a **clear Police Check for Vulnerable Sector Screening**
     before field placements.
  - **The application route is confirmed and unchanged:** apply through **ontariocolleges.ca**;
     *"The CICE program will contact you to schedule an interview to determine suitability"* — and
     the admissions page restates the interview as a requirement (*"the ability to take part in an
     interview to determine program suitability"*).
  - **Programme length added: two years.** Credential: **Ontario College Certificate**. The row
     carries the annual cost without saying it is a **two-year** programme — so the real figure a
     family must plan for is roughly **double** the $4,281.54 the row quotes.
  - ⚠ **The tuition figures could not be re-confirmed.** The admissions page I loaded prints **no
     fee information at all**; the finder read `$2,696.00 tuition + $1,585.54 ancillary = $4,281.54`
     for 2026-27 from a different tab of the same programme. Carry them **labelled with their year
     and their source page**, not as a bare number.
- **Catchment, per municipality:** delivered at **Kitchener** ✅; open to applicants from anywhere,
  but the transportation requirement makes the four townships and Cambridge a real practical
  barrier the row should name.
- **Dated facts (both windows) — and this one is live:**
  ⚠ **The intake selector reads "SEP 2026 | Kitchener – Doon" with status "CLOSED."** Today is
  22 August 2026. So: *"The September 2026 intake is closed; the next intake to watch for is
  September 2027, and applications open through ontariocolleges.ca in the autumn."* **The row as
  written implies a family can apply now. They cannot.** Never write "starts September 2026" flat.

---

### W140 Personal Assistant for Leisure (PAL) card — City of Waterloo
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Waterloo, municipal. PASS.
  2. *URLs* — the recreation page **200** and read in full; `forms.waterloo.ca/PAL-Card-Application`
     and `access2card.ca/participating-venues/?province=4` cited as link targets. PASS.
  3. *Catchment* — ⚠ **the row understates the reach and the correction is a real gain.** The card
     is **issued by Waterloo** and honoured at *"partner programs across Waterloo and Wellington
     Region"* — with named partners including **YMCAs, Bingemans, Chicopee Ski Club**, and
     municipal facilities across **Cambridge, Guelph, Woolwich and Wilmot**. So it is a
     **cross-municipal and cross-county** card, and two of our four townships (**Woolwich and
     Wilmot**) are explicitly in. ⚠ **Kitchener is not among the named partners** — a family
     should not assume it works there. **No residency restriction** is stated in the eligibility
     prose, which the finder read correctly.
  4. *In-population* — **PASS, and the definition is usably broad**, verbatim: *"are 4 years or
     older; have a disability that lasts longer than 6 months and is not corrected by an aid (such
     as glasses)."* Plus a **temporary** stream for *"a temporary disability and are expected to
     make a full recovery."* No diagnosis required.
  5. *Contact* — **519-747-8512 · lynn.dicksegley@waterloo.ca**, both confirmed on-page. PASS.
  6. *Currency* — live partner accordion with venue-specific current restrictions; part of the
     current waterloo.ca IA. Adequate. PASS.
- **What moved:**
  - **The honoured-at list is now named** (above), including two townships and Guelph.
  - **The attendant-pays exception is confirmed verbatim and is the sentence that catches people:**
     *"If the activity has its own supervision age rules (for example, swimming), the attendant
     must follow those rules and may need to pay if they also participate."* Confirmed exactly as
     the finder recorded it. Nothing moved.
  - **The online-only route is confirmed.** The row's careful phrasing — *"Absence at the grain of
     this page, method = full read"* — is exactly right, and holds: **no in-person paper route is
     published**, in contrast to Kitchener's Leisure Access (W030), which does publish one. That
     contrast is worth carrying: **a Waterloo family with no internet has a harder time than a
     Kitchener family**, and the fallback is the phone, 519-747-8512.
  - Confirmed and NOT moved: cardholder **4+**, attendant **at least 15** *(note: Cambridge's
     equivalent floor is **16** — see W015; the three cities' rules genuinely differ and a row must
     not generalise)*, different attendants for different activities, card mailed if approved.
- **Catchment, per municipality:** issued by **Waterloo ✅**; honoured at named partners in
  **Cambridge ✅ · Woolwich ✅ · Wilmot ✅** (plus Guelph, outside the Region);
  **Kitchener ❔ — not named** · North Dumfries ❔ · Wellesley ❔.
- **Dated facts:** none with a future effective date.

---

### W145 SNAP — Special Needs Access Point
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Special Needs Resourcing Centre (SNRC), hosted at KW Habilitation; named on the
     **Region of Waterloo's** own children-with-special-needs page as the region's single access
     point. Municipal + own domain. PASS.
  2. *URLs* — `snrcwaterlooregion.ca/snap/` **200** and read. PASS.
  3. *Catchment* — **Waterloo Region**, all seven. PASS.
  4. *In-population* — **PASS, with the gate quoted:** *"SNAP is a single access point for children
     up to 12 years of age who are currently attending or seeking to enrol in a licensed childcare
     program."* Referral trigger is *"concerns regarding their child's development"* — no diagnosis
     needed.
  5. *Contact* — **519-514-7627 · snap@kwhab.ca** as the finder recorded. ⚠ **Neither appeared in
     the page body I extracted** (the page offers a general contact link); they are consistent with
     KW Habilitation's own numbers but should be treated as **single-sourced to the finder's read**
     and re-checked before shipping.
  6. *Currency* — live page; **no printed date.** Thin.
- **What moved:**
  - ⚠⚠ **THE GATE IS "IN LICENSED CHILD CARE", AND IT IS THE EXACT COMPLEMENT OF ICDP'S GATE.**
     SNAP: children **up to 12** who are *"currently attending or seeking to enrol in a licensed
     childcare program."* ICDP (W060): children **0–6** who are ***"not yet in licensed child care
     or kindergarten."* **Together they cover the field; separately each looks like a rejection.**
     Neither row currently points at the other, and the single most useful thing this batch can do
     for a Waterloo parent of a young child is make them a pair.
  - **The referral set is wider than the row says:** *"SNAP accepts referrals from childcare
     programs, parents and community agencies"* — **a parent can refer directly.**
  - **Eligibility is decided in person:** *"SNAP Coordinators will meet with you and your child to
     determine eligibility for these services."* No published criteria beyond the age and
     child-care gates — say so rather than implying a checklist exists.
  - **Cost is not published.** Do not assert free.
  - `grep -i "special needs access point"` → **0 hits in both CSVs.** NEW, confirmed. *(An earlier
     bare `grep -ic SNAP` returned 1/2; those are substring matches inside other words, not rows.)*
- **Catchment, per municipality:** all seven ✅.
- **Dated facts:** none.

---

### W150 ODSP — Cambridge Local Office
- **VERDICT:** SHIP — right as written, and this is a genuinely clean row
- **Six tests:**
  1. *Entity* — MCCSS field office; the finder's source is the **Ministry's own office locator**
     (`officelocator.mcss.gov.on.ca`). Governmental, first-party. PASS.
  2. *URLs* — the office locator query **200**. PASS.
  3. *Catchment* — Cambridge. wwhealthline record **214085** gives Area Served **"Cambridge and
     area"**. ⚠ **Which townships route to Cambridge rather than Kitchener is NOT published** —
     North Dumfries sits on the Cambridge side geographically, but no source says so. **Do not
     claim it.**
  4. *In-population* — ODSP is the income programme for our population. PASS by definition.
  5. *Contact* — **independently corroborated on a second backend today.** Ministry office locator
     and wwhealthline record 214085 (6-digit, healthline family) agree exactly:
     **73 Water St N, 4th Floor, Suite 400, Cambridge, ON N1R 7L6 · 519-623-1230 ·
     toll-free 1-888-214-0738 · ODSP.Cambridge@ontario.ca.** ⚠ **A stale directory number is in
     circulation:** business directories publish **519-623-6593** for the same office. **Two
     authoritative sources both say 519-623-1230; the row is right and the directories are wrong.**
  6. *Currency* — record 214085 *"last updated June 4, 2026"*; locator retrieved 2026-08-21. PASS.
- **What moved — almost nothing, and that is the finding:**
  - **Added: hours, Mon–Fri 8:30 a.m.–5 p.m.** (record 214085). The row had none, and for a walk-in
     office that is the missing operational fact.
  - ⚠ **One caution on the mailing address.** The row carries *"Mailing: PO Box 3399 Stn Main,
     Markham, ON L3R 6J2."* That is real — ODSP centralises document intake — but a Markham PO box
     next to a Cambridge street address will read as an error to a caregiver. **Label it: "send
     documents here, go to Water Street in person."**
  - **Structural note:** 73 Water Street N, Cambridge N1R 7L6 is the **same building** as
     Cambridge Family Early Years Centre's EarlyON site (W183, unit 105) — the ODSP office is on
     the 4th floor of it.
- **Catchment, per municipality:** Cambridge ✅. North Dumfries ❔ — plausible, unsourced, not
  claimed.
- **Dated facts:** none.
- **Why SHIP and not SHIP-WITH-CORRECTION:** every fact the row asserts read true against two
  independent authoritative sources, and the only additions are an hours line and a labelling note.
  Recording this as clean because the calibration run asks for an accurate count, not a flattering
  one.

---

### W156 Here 24/7 — coordinated access for addictions, mental health and crisis
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — lead agency **CMHA Waterloo Wellington** (charity 11883 4183 RR0001), one of the
     largest MOH transfer-payment recipients in the Public Accounts register. PASS.
  2. *URLs* — `here247.ca` **200** and read; `cmhaww.ca/find-help/` **200**. ⚠ The finder's two
     child pages (`/our-partners/`, `/walk-in-locations/`) are **JS-rendered** and their content is
     absent from the HTML — the finder marked them JS-only and was right.
  3. *Catchment* — ⚠ **"Waterloo Wellington", not "Waterloo Region", and the difference matters.**
     Verbatim: *"your front door to the addictions, mental health, and crisis services provided by
     **11 agencies across Waterloo Wellington**."* Named locations: **Guelph, Kitchener, Cambridge,
     Fergus, Mount Forest** — three of five are outside Waterloo Region. The row says "all of
     Waterloo Region"; that is true and incomplete. ⚠ Per § WATERLOO, **"Waterloo Wellington" is
     also the name of a home-care region whose boundary cuts inside Wellesley and Wilmot.** Those
     are different administrative systems and the row must not let a family conclude anything about
     home care from this. If a Wellesley or Wilmot family asks whether Here 24/7 covers them, the
     answer is *call and confirm* — not a region name.
  4. *In-population* — mental illness and substance-use disorder are the service. PASS.
  5. *Contact* — **1-844-437-3247 (1-844-HERE-247)** confirmed. ⚠ **Added: local number
     519-821-3582** (the finder's row had this truncated to nothing). Both live.
  6. *Currency* — live site, live partner count, and a route independently confirmed as the
     published access path by a *second* agency's page (CMHA WW's Mental Health and Justice
     Services, W188, routes to this exact number). PASS.
- **What moved:**
  - **The partner set has a NUMBER now: 11 agencies.** The finder marked the partner list as
     unreadable (JS-only) and rated it LOW; **the count and the five service locations are in the
     rendered HTML on the home page.** That converts an unknown into a stated fact.
  - **The local number 519-821-3582 was recovered.**
  - ⚠ **9-8-8 IS NOT HERE 24/7 AND THE ROW CONFLATES THEM.** The row's route reads *"call
     1-844-437-3247, or text/call 9-8-8 for suicide…"* as if they were two doors to the same
     service. **9-8-8 is the national Suicide Crisis Helpline** — *"9-8-8 is here to help… free,
     confidential… 24/7"* — a separate service that Here 24/7 signposts. Keep both numbers; do not
     present 9-8-8 as a local line.
  - ⚠ **The Here4Kids number (1-844-454-3711) in the row was NOT found on the pages I read.**
     Do not ship a children's crisis number that a verifier could not re-confirm — a wrong crisis
     number is the worst possible defect. **Re-source it or drop it.**
  - **Free**: the row asserts free with no published statement. 9-8-8 is stated toll-free; Here 24/7
     is a publicly funded access line and free is the reasonable read. **Not published — say
     "no fee is published" rather than "free".**
  - `grep -ic here247 / "Here 24/7"` → **0 / 0.** NEW.
- **Catchment, per municipality:** all seven ✅, plus Wellington County and Guelph.
- **Dated facts:** the Public Accounts figure (**2024-25: $28,528,289** to CMHA WW) is a
  fiscal-year fact — phrase as *"in 2024-25 CMHA Waterloo Wellington received…"*, never as a
  current budget.

---

### W161 Special Olympics Kitchener-Waterloo
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Special Olympics Ontario (charity **11906 8435 RR0001**), local KW Volunteer
     Community Council; **found by subdomain probing**, not by guessing a domain — and the finder
     recorded the negative result honestly (`waterloo.` and `kitchener.` do **not** resolve; `kw.`
     is the live host). That is the right method under test 1's warning. PASS.
  2. *URLs* — `kw.specialolympicsontario.ca` **200** and read; `/contact-us`, `/about-us`,
     `/sports` all 200. PASS.
  3. *Catchment* — **Kitchener and Waterloo.** Registration event is held in Kitchener. ⚠ The
     finder's note that **Wilmot is served by a separate New Hamburg community** is important and
     must survive into the row — otherwise a Wilmot family is sent to the wrong community council.
     **No township is claimed by the KW site.**
  4. *In-population* — **PASS and exact:** *"sport opportunities for individuals with intellectual
     disabilities."* This is the closest fit to our core population of any row in this batch.
  5. *Contact* — **CORRECTION: only one of the finder's five addresses is confirmed on the live
     page I read** — `kwvolcc@specialolympicsontario.ca` (volunteer coordinator). The other four
     (`kw.coordinator@`, `kw.registrar@`, `kw.communications@`, and the provincial consultant) came
     from `/contact-us` in the finder's read. Carry them, sourced to that page. ⚠ **The athlete
     route is the weak one:** the page's join path is written for **volunteers and coaches**, and
     an athlete's family is left to use the "Get Involved → Athletes" page or turn up at the
     registration event. **Say that plainly.**
  6. *Currency* — **strong: a dated future event and a dated 2026 news item** (KW athletes to the
     Special Olympics Canada Summer Games, Medicine Hat). PASS.
- **What moved:** the contact-source caveat; the athlete-vs-volunteer route gap; and the dated
  fact below. The **15 sports** and the event details are confirmed verbatim and did not move.
- **Cost:** ⚠ **not published anywhere on the site.** The row says so; keep it that way and do not
  imply free.
- **Ages:** ⚠ **not stated on the KW site.** The finder's provincial context (Active Start from
  age 2; the KW list being the adult/competitive set) is inference. **Do not put an age band in the
  row.**
- **Catchment, per municipality:** Kitchener ✅ · Waterloo ✅ · Wilmot ❌ (separate New Hamburg
  community) · Cambridge ❔ · North Dumfries, Wellesley, Woolwich ❔ — unclaimed by the source.
- **Dated facts (both windows) — LIVE, and three weeks away:**
  **"Fall/winter sport registration is Sunday, 13 September 2026, 4:30–6:30 p.m., Doon Pioneer Park
  Community Centre, 150 Pioneer Drive, Kitchener."** Today is 22 August 2026 — **it has not
  happened yet.** Phrase as *"registration is being held on Sunday 13 September 2026"*, and the row
  must be re-read after that date rather than left asserting a past event as upcoming.

---

### W166 Community Food Assistance Network — Food Bank of Waterloo Region
- **VERDICT:** REJECT as a row — SHIP the ROUTE as routing knowledge
- **Six tests:**
  1. *Entity* — The Food Bank of Waterloo Region, a registered charity with a CanadaHelps profile
     and a Wikipedia entry. Real beyond doubt. PASS.
  2. *URLs* — ⚠ guessed `thefoodbank.ca/get-help/` **404s**; the live paths are
     **`thefoodbank.ca/find-food/`** and **`thefoodbank.ca/community-food-assistance-network/`**.
     The finder's row records "all LOADED-OK as above" with **no URLs actually listed** — one of
     the pool's lossy-ingest casualties. The URLs above are the ones a row needs.
  3. *Catchment* — Waterloo Region, all seven. PASS.
  4. *In-population* — ⚠ **FAILS the disability-relevance inclusion rule.** Food assistance is
     **generic low-income** with no disability hook, no disability-specific stream and no
     disability eligibility clause anywhere in the network's published material. Per the project's
     own rule, generic low-income is **routing knowledge, not a Layer 1 row.**
  5. *Contact* — **RECOVERED, and this is the whole value of the candidate.** The row carries no
     contact at all. Actual: **Centralized Food Assistance Outreach line 519-743-5576 ext. 340 ·
     needfood@thefoodbank.ca ·** and a **postal-code "Find Food" tool** at `thefoodbank.ca/find-food/`.
  6. *Currency* — live site with a maintained programme finder. PASS.
- **Why REJECT as a row, concretely:** the candidate is *a roster*, not a programme. Authoring 61
  member agencies as Layer 1 rows would flood the area file with bodies that have no disability
  hook, and the finder's own count is unstable — **the Food Bank's site says "61 organizations /
  120+ programs" while the finder's `wp-json` pull returned 63 agency-partner records.** A roster
  whose size we cannot state to within two is not a row set; the *route to it* is.
- **What to carry instead, in one line:** *"For food help anywhere in Waterloo Region, use the Food
  Bank of Waterloo Region's Find Food tool (enter your postal code) at thefoodbank.ca/find-food, or
  call 519-743-5576 ext. 340."* One postal-code lookup replaces sixty-one rows and stays correct
  when the network changes.
- **Catchment, per municipality:** all seven ✅ via the postal-code finder.
- **Dated facts:** none.

---

### W177 Ahwenehaode — Indigenous Justice Program (Waterloo Region Community Legal Services)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Waterloo Region Community Legal Services, an independent Legal Aid Ontario clinic
     and a charity; the programme runs in a **named three-clinic partnership**. PASS.
  2. *URLs* — `/ahwenehaode-indigenous-justice-program/` **200** and read; `/cpp-disability/`,
     `/ontario-works-odsp/`, `/contact-us/` all 200 per the finder. ⚠ The finder's own find stands:
     **`/mobile-legal-clinics/` is in the site's navigation and 404s**; the working path is
     `/rural-mobile-legal-clinics/`. A broken nav link on the clinic's own site — worth reporting
     to them, and worth never trusting a nav label as a URL.
  3. *Catchment* — **confirmed verbatim and it is a three-region partnership, not a Waterloo
     programme**: *"Serving the Region of Waterloo through Waterloo Region Community Legal
     Services, Guelph and Wellington County through Legal Clinic of Guelph and Wellington County,
     and the City of Mississauga through Mississauga Community Legal Services."* All seven Waterloo
     municipalities ✅ through the WRCLS arm.
  4. *In-population* — **PASS, and the hook is the clinic's practice areas, exactly as the finder
     argued**: **CPP-Disability** (*"support with CPP-D application denials and may provide
     representation before the Social Security Tribunal"*) and **ODSP** (*"If you have applied for
     ODSP benefits and have been turned down, we can assist you in appealing… If you have applied
     for a special ODSP benefit such as a **Mandatory Special Necessities** benefit and have been
     denied…"*). Ahwenehaode is the culturally-specific door onto that. **This is a
     denial-and-appeal row, which is the highest-value shape in the whole landscape** — a family
     that has been refused has nowhere else free to go.
  5. *Contact* — **Lu Roberts, 519-743-0254, lu.roberts@wrcls.clcj.ca** — still published on the
     live page today, which answers the finder's own open question. Clinic: **450 Frederick Street
     Unit 101, Kitchener ON N2H 2P5**, fax (519) 743-1588. Cambridge site: **inside Langs Community
     Health Centre, Room N206, 1145 Concession Road** — *the same building as Hospice Waterloo's
     Cambridge office (W085)*.
  6. *Currency* — ⚠ **the thin leg, and it stays thin.** The programme page carries its **December
     2016 founding date** and no dated activity of its own. What is current: site footer
     *"Copyright © 2026"*, `wp-json` `modified` **2026-01-07** (contact) and **2026-04-14** (rural
     clinics), and the named contact still on the page. Adequate, not strong.
- **What moved:**
  - **Kitchener walk-in hours are more precise than the row:** verbatim *"Tuesday to Thursday:
     8:30 AM – 12:00 PM & 1:00 PM – 3:00 PM."* The row's "Tue/Wed/Thu 8:30–3:00, closed 12:00–1:00"
     is the same thing said less usably — a family reading "8:30 to 3:00" plans a 12:30 visit.
  - **The founding date is confirmed as December 2016**, which is what makes the currency leg thin;
     it is not evidence the programme ended.
  - **Free**: the row says free, citing legal-aid clinic status with financial eligibility. That is
     right in shape but **the page does not state it**. Say *"clinic services are free and subject
     to Legal Aid Ontario financial eligibility"* — the qualifier is the honest version.
  - `grep -ic 'Ahwenehaode'` → **0 / 0**, and **the parent clinic WRCLS is also not carried**
     (the finder traced this to a `## G.` heading the register's parser does not match). ⚑ **The
     orchestrator should note that Waterloo Region Community Legal Services itself — an ODSP/CPP-D
     appeals clinic — is missing from Layer 1 and from the pool.** That is a bigger gap than this
     candidate.
- **Dated facts:** the 2016 founding date, phrased as a founding date. Nothing with a future
  effective date.

---

### W183 Cambridge Family Early Years Centre — EarlyON | Water Street
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — **PASS, and now with a registry leg the row lacked.** `cfeyc.ca` states, verbatim,
     that it is *"an EarlyON Child and Family Centre"* and *"a charitable organization
     #11909 4639."* Independently: the **Region of Waterloo's own news item** *"Relocated EarlyON
     in Cambridge provides more space for families"*, plus a provincial health-inspection record
     for *"Cambridge Family Early Years and EarlyON Child and Family Centre, 73 Water St N."*
  2. *URLs* — `cfeyc.ca/wordpress/`, `?rest_route=/wp/v2/pages&per_page=100` (28 pages) and
     `/index.php/about/` all **200**. ⚠ **Plain HTTP, not HTTPS** — worth noting for a site a
     family will be sent to.
  3. *Catchment* — **Cambridge**, one site at **105-73 Water Street N, Cambridge, ON N1R 7L6**
     (*"Enter at the back of the building from the upper parking lot!"*). Not region-wide.
  4. *In-population* — ⚠ **THIS IS THE THIN LEG AND IT IS WHY THE VERDICT IS THIN.** EarlyON is a
     **universal** drop-in service: free programmes for all families with children prenatal to 6.
     The about page's only near-disability sentence is *"Our facility strives to protect children
     with potentially fatal allergies."* **There is no disability hook.** The one genuine thread is
     that **Monarch House** — a private autism/developmental therapy provider — is listed among its
     in-house services, which makes this site a *place where a Cambridge family can meet a
     developmental service*, not a disability programme. Ship it as an early-years door with that
     link named; do not dress it as a special-needs service.
  5. *Contact* — **519-740-8353 · cambridgefamily@bellnet.ca · www.cfeyc.ca.** PASS.
  6. *Currency* — **strong and first-party:** 28 pages via `wp-json`, **17 with `modified` dates in
     June or July 2026**; `/in-house-services/` 2026-07-20, `/about/` 2026-07-06. PASS.
- **What moved:**
  - ⚠ **THE ROW'S HEADLINE CLAIM NEEDS QUALIFYING.** The candidate's name *is* the finding —
     *"THE OPERATOR SET IS THREE, NOT TWO"* — and it is **half right**. CFEYC is genuinely a
     separate charity operating an EarlyON site, and the Region's own EarlyON page does not name
     it. But the governance is: **"The YMCAs of Cambridge & Kitchener-Waterloo lead programming for
     the centres in Waterloo Region with oversight from the Region of Waterloo"**, and EarlyON is
     **funded by the Ontario Ministry of Education**. So it is not a third co-equal operator so
     much as a separately-incorporated site inside a YMCA-led, Region-overseen, province-funded
     system. **Write the structure, not the slogan** — and note the row's NAME is a finding
     heading, not a programme name.
  - **The charitable number and the Region's own news corroboration were added.**
  - **Programme list added** (prenatal ME BREASTFEED · Baby Connections · Baby & Me · Infant
     Massage · Music & Movement · EarlyON Drop-In Playtime · Starting School · Make the Connection
     · Sleep and Your New Baby · Young Parents Connect · Clothing Closet · Family Outreach Program
     · Family Resource Coach · **Monarch House**). **Free, drop-in.**
  - **Structural note:** 73 Water Street N is the **same building as the ODSP Cambridge office**
     (W150, 4th floor). A Cambridge family can do both errands in one trip — the kind of fact only
     a landscape view produces.
  - ⚠ **CORROBORATION CHECK — one backend, published at least three times.** The 211 hits are
     `211ontario.ca/service/**73626084**/…`, `211ontario.ca/service/**73626084**/agency/…` and
     `waterloo.211centralsouth.ca/detail/**73626084**/` — **the same 8-digit record id on two
     hostnames and three URLs.** And `niagara.211centralsouth.ca/detail/**73626080**/site/` serves
     a *Cambridge* site record from **Niagara's** portal — a live demonstration that **a 211 detail
     endpoint is not portal-scoped**, exactly as the brief warns. **Not one of these is an
     independent witness.**
- **Catchment, per municipality:** Cambridge ✅ (one site). No other municipality.
- **Dated facts:** none.

---

### W188 Mental Health and Justice Services (CMHA Waterloo Wellington)
- **VERDICT:** SHIP-THIN — the finder's currency question is answered, but only partly
- **Six tests:**
  1. *Entity* — CMHA Waterloo Wellington (charity 11883 4183 RR0001). PASS.
  2. *URLs* — `cmhaww.ca/programs/mental-health-and-justice-services/` **200** and read;
     `cmhaww.ca/services/adults/` **200** and still links to it. PASS.
  3. *Catchment* — ⚠ **NOT UNIFORM, and the non-uniformity is the useful part.** Verbatim:
     *"individuals experiencing mental health concerns who are also charged with a criminal offence
     in the Waterloo and Wellington"* — and then, crucially, ***"Probation support and coordination
     is available to adults only in Waterloo Region."*** So one sub-service is Waterloo-only.
     Confirmed exactly as the finder recorded.
  4. *In-population* — PASS. Sub-services confirmed verbatim: **bail support · mental health court
     · drug treatment court · mental health diversion for youth and adults · probation support and
     coordination (adults, Waterloo Region only) · adult support coordination and youth
     counselling.** ⚠ And the gate the row rightly keeps: these are *"offered at the discretion of
     the Crown Attorney and Judiciary"* — **a family cannot self-select into diversion.**
  5. *Contact* — **route is Here 24/7, 1-844-437-3247.** ⚠ **And this is what resolves the finder's
     dilemma: I independently verified that number today against `here247.ca` (W156), where it is
     the live published front door for 11 agencies.** So the routing page's **destination** is
     confirmed live — which is the test the brief demands, not that the page 200s.
  6. *Currency* — ⚠⚠ **CONFIRMED WEAK, exactly as measured.** The programme page **still displays
     "June 6, 2018"**, and the finder's `wp-json` enumeration (155 pages, two `per_page=100` calls)
     found **it is not in the site's page collection at all**. Against that: the live
     `/services/adults/` index still lists it among its adult services with a Learn-More pointing
     at this exact URL. **Both sides quoted; they still disagree.**
- **What moved:**
  - **The finder's open leg is now half-closed, in the programme's favour**: the *access route*
     (Here 24/7) is verified live today by an independent page, so a family calling that number
     will reach a real, staffed service even if this specific programme has changed shape.
  - **Nothing in the eligibility or service prose moved** — every quote read true.
  - `grep -ic 'Mental Health and Justice'` → 0 in `local_resources.csv`, **1 in `programs.csv` and
     it is `prog_cmha_mh_justice_housing` — CMHA *Hamilton*'s MH & Justice HOUSING programme**.
     **Different corporation, different city, different service.** Confirmed NEW for Waterloo, and
     ⚠ **the two must not be conflated by name similarity** — a Waterloo family routed to Hamilton's
     housing programme is a real failure mode and the names are one word apart.
- **Why SHIP-THIN and not REJECT:** the eligibility prose is first-party and unambiguous, the
  service is listed on a current index, and the access route is verified live. Why not SHIP: an
  eight-year-old page absent from its own site's page collection is not evidence of current
  operation, and the brief is explicit that a carried agency's own live page can be the stale
  source.
- **Phone item for `notes/phone_ledger.md`:** call **Here 24/7, 1-844-437-3247** — is Mental Health
  and Justice Services still running in Waterloo Region in 2026; is probation support still
  Waterloo-adults-only; and who holds it now? Priority: **HIGH** — this is the only justice
  programme in the area with affirmative Waterloo eligibility, and one call settles it.
- **Dated facts:** the page's own **"Jun 6, 2018"** date — carry it as *"CMHA WW's programme page
  for this service was last dated 2018; the service is still listed on its current adult-services
  index"*, so both facts travel together.

---

### W195 "Repo pre-checks (done FIRST, per the timestamp rule)"
- **VERDICT:** REJECT — not a candidate
- **Evidence, not impression:** `provenance` is `04_provlocal_hunt.md :: Repo pre-checks (done
  FIRST, per the timestamp rule)`. **This is a METHOD heading from a finder's hunt record**, not a
  service, provider, programme or absence. Its `name` is the heading verbatim; its `catchment`
  field contains a fragment of prose about how `loc_karis` was found ("it was a 'hit', but its…");
  it has no URL, no contact, no eligibility and no entity. There is nothing here to verify.
- **This is an EXTRACTOR ARTIFACT and should be reported as one.** The verifier brief's own caution
  applies: *"It is an instrument, and instruments have error bars."* `w1_extract_pool_candidates.py`
  matched a `##` heading in a hunt record and emitted it as a `kind=resource` candidate with
  `confidence: medium`. **The `confidence` value here is meaningless — there was no finder claim
  to self-report on.**
- **The one real lead inside it should not be lost:** the fragment names **`loc_karis`** as an
  existing row whose grep "hit" was misleading (an address where a catchment belongs — the
  § WATERLOO pattern also flagged on W069, W112 and W126). **Route that to whoever holds the
  carried-row corrections; it is an EDIT lead, not a candidate.**
- **Recommendation to the orchestrator:** grep the other four areas' registers for rows whose
  `provenance` heading contains "pre-check", "hunt", "grep", "method" or "timestamp rule" — if the
  extractor emitted one, it very likely emitted others, and each one silently inflates the
  denominator this calibration run is measuring.
