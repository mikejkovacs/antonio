# Durham — verify batch 4 verdicts (44 rows)

Verifier pass 2026-08-22. Method: bulk curl with a full browser header set into a private
scratchpad, HTML→text locally, then grep. Repo greps run first against `data/local_resources.csv`
and `data/programs.csv`. Durham addendum rules applied: region-wide claims required northern-three
evidence; Lakeridge-scoped absences treated as weak for Uxbridge; MSIFN by member-community.

---

### D003 Whitby Snow and Windrow Clearing Services
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Town of Whitby, a municipal corporation; page served from `whitby.ca` under the Town's own Public Works navigation. Governmental. PASS.
  2. URLs — `https://www.whitby.ca/services-and-payments/parking-roads-and-transportation/snow-and-windrow-clearing-services/` re-loaded by me 2026-08-22, **HTTP 200, 116,132 bytes**, full prose read. Parent `/services-and-payments/parking-roads-and-transportation/` present in the page's own section menu. PASS.
  3. Catchment — "resides in the **Town of Whitby**", verbatim. Whitby only. PASS.
  4. Population match — the disability stream is open below 65 but ONLY on a doctor's certificate of being **"physically unable to clear snow."** PASS with the narrowing recorded (below).
  5. Contact — the page's own contact block publishes a **programme-specific** line: "Windrow Snow Clearing Program **905-668-3437**", distinct from the Town general line 905-430-4300. Label read; it is the programme's own number, not a general enquiry desk. PASS.
  6. Currency — dated first-party application window **14 September 2026 – 1 November 2026** on the live page. PASS.
- **What moved:** the finder's facts all held verbatim; the movement is **completion**, and the missing facts are the ones that decide whether the service is usable.
  - **It is not cleared every snowfall.** Verbatim: *"Sidewalks will be cleared when there is at least **5cm/2"** of snowfall. Windrows will be cleared when there is at least **10cm/4"** of snowfall."* The finder's row implies an on-demand service.
  - **Timing:** *"typically begin about **36 hours** after the snow has stopped falling."* And: *"There is no need to call us."*
  - **No ice, no salt/sand:** *"clearing ice formation is the responsibility of the homeowner… Salt or sand is not provided."*
  - **The household test is a real gate**, not a footnote: *"you must **not have someone in the home under age 65 who can assist** with snow clearing."* A care receiver under 65 living with an able-bodied adult under 65 is excluded even with the doctor's certificate.
  - **Not removed for occasional help:** *"You will not be removed from the service list if you sometimes receive help."*
  - The finder's flag stands and I confirm it: Whitby's wording is **"physically unable"** certified by a **medical doctor**. Unlike Pickering it names no cognitive, developmental or psychiatric route. Ledger this.
  - Side-finding on the same site's section menu, not in this batch: Whitby publishes **"Low Income Homeowner with Disabilities"** and "Sickness or Extreme Poverty" property-tax rebates. Not verified here; flagged as a lead.
- **Catchment, per municipality:** Whitby only. Not region-wide; no Brock/Scugog/Uxbridge claim made or implied.
- **Dated facts:** application window opens **14 September 2026** and closes **1 November 2026**. Today is 2026-08-22, so the phrasing that survives both windows is *"registration for the 2026-27 winter opens on 14 September 2026 and closes 1 November 2026"* — **not** "apply now" and **not** "closed".

---

### D014 Inclusion Membership Discount (Clarington)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Municipality of Clarington, Community Services. Governmental. PASS.
  2. URLs — child `/parks-and-recreation/accessible-recreation/inclusion-membership-discount/` **200, 87,337 b**; parent `/parks-and-recreation/accessible-recreation/` **200, 97,229 b**; cross-link `/parks-and-recreation/financial-assistance/` **200, 98,998 b**. All three loaded separately. PASS.
  3. Catchment — Clarington recreation facilities only. PASS.
  4. Population — *"individuals with **permanent or temporary disabilities**"*; adults 18+ and youth 13–17 streams both published. In-population 0–65. PASS.
  5. Contact — 905-623-3379 on the page's own contact block; `inclusionservices@clarington.net` confirmed on the parent Accessible Recreation page. PASS.
  6. Currency — live page, current fee framing, Clarington 2026 footer. PASS.
- **What moved:** amounts and age tiers held **verbatim**. Two completions, one of them large:
  - **Renewal rule, missing from the row:** *"Approved applicants with a **permanent disability** are eligible to access the discounts **indefinitely. There is no re-application process.** Those with a **temporary disability need to apply annually**."* For a family with a lifelong disability this converts a yearly chore into a one-time application — exactly the kind of fact the product exists to surface.
  - **Support-worker gate, from the parent page:** *"personal support workers must complete the **External Support Worker Release Form** and email it to inclusionservices@clarington.net **before the start of the program**."* A caregiver who brings a PSW without this is turned away at the door.
- **Catchment, per municipality:** Clarington only (Bowmanville, Courtice, Newcastle and the rural settlements are inside it). No northern-three claim.
- **Dated facts:** none dated. "Currently 50 per cent off the adult rate" is a live-framing phrase, not a dated commitment — carry it as "the senior rate, currently 50% off adult", which survives a rate change.

---

### D031 Brock Day Camp — Inclusion Support / Additional Needs
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Township of Brock, Recreation. Governmental. PASS.
  2. URLs — child `/recreation-and-events/recreation/day-camp/` **200, 89,786 b**; parent `/recreation-and-events/recreation/` **200, 68,482 b**. Both loaded on their own. PASS.
  3. Catchment — Township of Brock. **CORRECTED, see below.** PASS with correction.
  4. Population — 1:1 support triggers include *"A physical, medical, behavioural and/or developmental disability that could affect your child's safety or ability to participate"*, ages 4–12. In-population. PASS.
  5. Contact — `camp@brock.ca`; Township 705-432-2355 / 1-866-223-7668. PASS.
  6. Currency — nine dated 2026 sessions, "© 2026 Township of Brock", "March Break Camp has concluded for 2026". PASS.
- **What moved:**
  - **CORRECTION — camp locations. The finder's rationale says camps run in "Sunderland, Cannington and Beaverton."** The live page's own per-camp location lines name only **Beaverton** and **Cannington** (e.g. *"Beaverton & Cannington: Sessions 1-9"*, *"Beaverton: Session 4"*, *"Cannington: Session 7"*). **Sunderland appears nowhere as a camp location.** A Sunderland family must travel. This is exactly the northern-township precision the addendum asks for, inside a township rather than across the region.
  - **COMPLETION — the fee subsidy, entirely absent from the row.** Verbatim: *"To apply for Fee Subsidy or for more information, visit: **Child Care Fee Help (Subsidy) - Region of Durham**… Fee Subsidy funds will be issued **directly to the camp agency**. Depending on your family's income, you may have a parent fee."* Brock camp is therefore reachable on the regional child-care subsidy — a money route the row does not mention at all.
  - **COMPLETION — a second pre-registration step.** *"Families who are applying a subsidy to camp registration are encouraged to contact **camp@brock.ca** for further information and assistance **prior to registering**."* So `camp@brock.ca` is the pre-registration door for BOTH the 1:1 interview and the subsidy — the same address, two different reasons.
  - **COMPLETION — cancellation risk runs both ways.** *"Camps that have not reached minimum enrollment by this deadline will be **cancelled**"*; the $25/$10 cancellation fee is **not** charged when the Township cancels.
  - Fees confirmed verbatim: **$185.00/week** Mites (4–6) and Variety (7–12); **$205.00/week** for the specialty camps. Before Care 7:30–8:30 / After Care 4:30–5:30 at extra registration fee, "available at select camps".
  - Confirmed: **no published surcharge for 1:1 support**, and the **two-week cap** on 1:1 support.
- **Catchment, per municipality:** Brock only — and *within* Brock, delivery is Beaverton and Cannington. Northern-township evidence is first-party here.
- **Dated facts:** Summer 2026 registration **opened 1 April 2026**; the season runs **29 June – 27 August 2026** over nine sessions, so **Session 9 (24–27 Aug) is running as I write**. "March Break Camp has concluded for 2026; 2027 dates not yet published." Winter 2026/2027: "Stay tuned." Phrasing that survives: *"Summer 2026 registration opened 1 April 2026 and the season ends 27 August 2026; 2027 dates are not yet published."*

---

### D175 Pickering Tax Grant for Low Income Seniors and Low Income Persons with Disabilities
- **VERDICT:** SHIP-WITH-CORRECTION — and this is the most consequential correction in the batch.
- **Six tests:**
  1. Entity — City of Pickering, Taxation Section. Governmental. PASS.
  2. URLs — `/property-roads-safety/property-taxes/tax-deferrals-grants-and-rebates/` **200, 106,585 b**, full prose read. PASS.
  3. Catchment — Pickering owner-occupiers only; "principal residence for at least one year". PASS.
  4. Population — the ODSP stream carries **no age floor**; in scope for an under-65 care receiver who owns their home. PASS.
  5. Contact — "Tax Section at **905.420.4614**", `propertytaxes@pickering.ca`. Label read: it is the Taxation Section, the administering office. PASS.
  6. Currency — *"The grant for **2026** is **$620**."* PASS.
- **What moved:**
  - ⚠ **THE DEADLINE IS PUBLISHED AND IT HAS PASSED.** Verbatim on the live page: *"**Application is due by August 19th.**"* The finder rated itself *"medium on the deadline"* and left the field blank. **Today is 2026-08-22 — the 2026 window closed three days ago.** A row shipped as written would send a Pickering ODSP homeowner to a closed application. Phrasing that reads true in both windows: *"Applications are due by **19 August** each year. The 2026 round (a $620 grant) closed on 19 August 2026; the next round is for the 2027 tax year."*
  - ⚠ **CORRECTION to the finder's headline reading, both sides quoted.** The finder wrote: *"Note 'in receipt of OR QUALIFY FOR' — on the published wording a person who qualifies for ODSP is eligible even if not currently receiving it. That is broader than Whitby's 'be a current recipient'."* The page does say *"in receipt of or qualify for the Ontario Disability Support Program"* — **but the very next sentence says** *"**Every registered owner must be receiving the GIS/ODSP benefit** or must be the spouse of the owner who is in receipt of the benefit."* The page contradicts itself. **Do not ship the finder's "broader than Whitby" claim as fact**; ship both sentences and tell the family to phone 905.420.4614 before relying on the "qualify for" limb.
  - **COMPLETION — the co-ownership rules, entirely missing.** All four, verbatim in substance: every registered owner must be receiving GIS/ODSP or be the recipient's spouse · spouses co-owning, either one suffices · non-spouse co-owners, **all** must be receiving · husband+wife+additional owner, the additional owner and one spouse must be receiving, and a non-resident additional owner must submit proof of address. An adult child on title — a very common arrangement in a family with a disabled member — can disqualify the household.
  - **COMPLETION — it is a credit, not a cheque.** *"The rebate is applied to your account to offset the final instalment of your property taxes in **late September**. **No cheques will be issued.** Late payment charges that have been applied… **will not be cancelled, reduced or refunded**."*
  - **COMPLETION — annual reapplication:** *"You must reapply every year… With each year's application, the required supporting documents must be provided."* Plus *"Only one application per household"* and *"cannot be submitted by an owner for more than one property per year."*
  - **Side-finding, high value:** the same page publishes the **Durham ODSP local office — Ministry of Community and Social Services, ODSP, 850 King Street West, Oshawa ON L1J 2L5, Main 905.440.1030, Toll free 1.800.722.1196.** The repo carries no Durham ODSP office. Flagged for the orchestrator as a candidate the batch did not contain.
- **Catchment, per municipality:** Pickering only.
- **Dated facts:** grant amount **$620 for 2026**; deadline **19 August** annually, 2026 round closed; credit lands against the **late-September** instalment.

---

### D176 Pickering Tax Deferral for Low Income Seniors and Low Income Persons with Disabilities
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — City of Pickering, Taxation Section, under **s.319 of the Municipal Act**. Governmental, statute-named. PASS.
  2. URLs — same page as D175, **200, 106,585 b**, deferral block read separately. PASS.
  3. Catchment — Pickering. PASS.
  4. Population — disability stream: *"must be eligible to receive payment under the **Ontario Disability Support Program Act** (ODSP) or the Guaranteed Annual System (GAINS)"*; owner or spouse must have owned the property **at least 1 year**. No age floor on the disability stream. PASS.
  5. Contact — 905.420.4614 / propertytaxes@pickering.ca (same section). PASS.
  6. Currency — live online application form linked on the page. PASS.
- **What moved:**
  - **The finder's one open question is now settled.** It recorded *"unresolved on whether it is currently accepting applications"*. The live page publishes a working **"Tax Deferral Application (online form)"** link and **no deadline of any kind** — unlike the grant immediately above it, which does publish one. So: the deferral is open, with no published closing date. That asymmetry between the two Pickering programmes on the same page is itself the fact to carry.
  - Confirmed verbatim and unchanged: the deferral covers **only the assessment-related tax increase in excess of the first 5% or $100, whichever is greater** — it is not a deferral of the tax bill.
  - Confirmed: *"Deferred amounts represent a **lien** against the property, under… **Section 319 of the Municipal Act**, and must be **repaid when the property is sold or a change in ownership occurs**."* Ship it as a debt, never as relief.
  - Note the page's own typo, as published: the disability limb says **"Guaranteed Annual System (GAINS)"** where the seniors limb says "Guaranteed Annual Income System (GAINS)". Same programme; quote carefully.
- **Catchment, per municipality:** Pickering only.
- **Dated facts:** none. The absence of a deadline is itself verified against the live page, in contrast to D175's 19 August.

---

### D011 Pickering Camp Inclusion Support (1:1)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — City of Pickering. Governmental. PASS.
  2. URLs — `/parks-recreation-culture/recreation-programs/camps/` **200, 158,674 b**. PASS.
  3. Catchment — *"Inclusion support is available **exclusively for Pickering residents**."* PASS.
  4. Population — *"children who require extra help due to **physical, developmental, and/or learning disabilities**"*. PASS — but see the toileting gate.
  5. Contact — "program registration by phone at **905.420.4621** or email **registration@pickering.ca**". PASS.
  6. Currency — dated 2026 deadline and a live 2026 camp roster. PASS.
- **What moved:** the register row is **materially incomplete** — the exclusions live in the finder's *provenance heading* but not in any field of the row, so they would not have shipped.
  - ⚠ **TOILET-TRAINING GATE, verbatim:** *"**Participants must be toilet trained, as we do not change diapers during camp.**"* For a large share of care receivers with a developmental disability this single sentence decides the answer. It must be on the row.
  - ⚠ **INTEGRATION GATE, verbatim:** *"The child **must be able to be integrated into the larger camp program**, meaning they should be able to participate in activities with additional support provided by their 1:1 support staff."* This is not a segregated placement; a child who cannot join the main programme is out.
  - ⚠ **NOT GUARANTEED, AND CAPPED:** *"Support is available for a **maximum of 4 weeks**, depending on available resources… **support is not guaranteed and is subject to availability**."*
  - **Behaviour clause:** removal from the programme for conduct that harms staff or participants.
  - **Participant Profile is mandatory** for all inclusion campers (form linked, download/print available).
  - **NEW CANDIDATE FOUND ON THE SAME PAGE, not in this batch:** *"**Youth Exceptionalities Camp (13 - 23 yrs)** — This camp is designed for **youth with disabilities**… Campers must be able to manage changing and toileting independently, **unless attending camp with a personal support staff**."* Held at Chestnut Hill Developments Recreation Complex, Meeting Room 4. This is a **dedicated disability camp reaching to age 23** with a *softer* toileting rule than the inclusion stream, and the pool does not appear to carry it. Flagged to the orchestrator.
- **Catchment, per municipality:** Pickering residents only, explicitly.
- **Dated facts:** *"Deadline to apply for Inclusion Support: **May 30th, 2026**"* — **passed**. Phrasing that survives: *"Applications for 1:1 inclusion support close at the end of May for that summer; the 2026 deadline (30 May 2026) has passed and 2027 dates are not yet published."*

---

### D283 Fee Assistance Program (FAP) — Clarington
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Municipality of Clarington, Community Services. Governmental. PASS.
  2. URLs — `/parks-and-recreation/financial-assistance/` **200, 98,998 b**, full eligibility, LICO table, terms and document list read. PASS.
  3. Catchment — *"Clarington families and individuals"*. PASS.
  4. Population — **ODSP income support is a standalone qualifying route**, named on its own line. Per the repo's disability-relevance rule this is income-based **with** a disability hook, so it is in scope. PASS.
  5. Contact — **905-623-3379**, ext. 2590 for financial assistance generally, `subsidy@clarington.net`, TTY route via the site. Labels read; `subsidy@` is the programme's own address. PASS.
  6. Currency — live LICO table and live application form; sitemap-fresh municipal site. PASS.
- **What moved:** amounts, the retroactivity bar and the 15-business-day lead time all held verbatim. Completions:
  - **The LICO table itself, which the row only gestured at.** After-tax household income: **1 person $22,361 · 2 $27,214 · 3 $33,888 · 4 $42,278 · 5 $48,142 · 6 $53,390 · 7+ $58,639.**
  - **Document recency rules:** *"All supporting documents must be from the **current tax year**. Ontario Works and Ontario Disability Support Program must be from the **current month**."*
  - **A second, separate regional route on the same page:** *"**Durham Region Social Services** offers Clarington residents in the Ontario Works program the opportunity to participate in recreation activities… contact the Region of Durham Social Services Department at **905-428-8982**."* ⚠ **Number conflict, both sides quoted:** Scugog's own accessible-recreation page calls the same regional recreation-card service and publishes **905-428-7400**. Two first-party municipal pages, two numbers, one Region service. Do not pick one silently — carry both and flag.
  - **Canadian Tire Jumpstart** is brokered here too, ages 4–18, Clarington residents.
- **Catchment, per municipality:** Clarington only.
- **Dated facts:** none dated. "Valid for one calendar year from the date the application is approved" is a rolling term, safe in both windows.

---

### D019 ASL + 240-language translation for municipal customer service (Clarington)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — Municipality of Clarington. Governmental. PASS.
  2. URLs — `/community-and-people/accessibility/` **200**, translation block read verbatim. PASS.
  3. Catchment — Clarington municipal customer service only. PASS.
  4. Population — ASL is a communication access service; it serves a Deaf care receiver or Deaf caregiver dealing with the municipality. In-population but **not disability-specific in the funding sense** — it is an access accommodation. PASS, thin.
  5. Contact — ⚠ **NO programme-specific contact is published.** The page names no number, no email and no booking route for the ASL service. Only the Municipality's general 905-623-3379. This is the weak leg.
  6. Currency — live accessibility page; no date on the block. WEAK.
- **What moved:**
  - **The decisive operational fact, which the row does not carry: this is a STAFF-SIDE tool, not a resident-side one.** Verbatim: *"**Staff can access** this translation service using a toll-free number and a video-on-demand app… **Staff** will also be able to use a conferencing feature during phone inquiries."* There is no number a Deaf resident can call and no form to book an interpreter. The correct instruction to a family is: *ask Clarington staff at the counter or on the phone to bring up the ASL video interpreter* — not "book an interpreter with Clarington."
  - It is **on demand, not scheduled** — no advance-notice requirement is published, which is a genuine advantage over booked-interpreter models and should be said.
  - No date, no service name, no vendor named. Ships thin, with the contact gap tracked.
- **Catchment, per municipality:** Clarington only.
- **Dated facts:** none.

---

### D034 Scugog Accessible Recreation (the brokered fee-assistance set)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Township of Scugog, Parks Recreation & Culture. Governmental. PASS.
  2. URLs — `/parks-recreation-culture/recreation/accessible-recreation/` **200, 18,857 b**, whole page read. PASS.
  3. Catchment — Scugog (Port Perry and the townships around it). **Northern-three, first-party.** PASS.
  4. Population — Inclusion Services is the disability-specific element: *"You may need extra support if… you have a **physical, medical, behavioral and/or developmental disability** that could affect your safety or ability to participate."* PASS.
  5. Contact — `recreation@scugog.ca`, **905-985-8698**, Scugog Community Recreation Centre. PASS.
  6. Currency — live page; Grade 5 Action Pass described as running "starting each September". PASS.
- **What moved:** the finder's framing was right — Scugog **brokers** and runs no income-tested subsidy of its own — but the row omits the single most actionable fact on the page.
  - ⚠ **INCLUSION SERVICES HAS HARD ADVANCE DEADLINES, verbatim:** *"requests for **March Break support are required by November 1** and **Summer support by February 1** to allow adequate time to assess and arrange for program support."* **A Scugog family must ask for 1:1 support roughly five months before summer camp.** Nothing in the register row says this. This is the strongest northern-township operational finding in the batch.
  - **Removal clause:** *"The Township of Scugog has the right to **remove participants** from a program if they cannot follow the code of conduct. The Township of Scugog Refund Policy will apply."*
  - **Their Opportunity — the income test and the string attached:** household income **$45,000 or less**; and *"within the 3 months of receiving funding, each child is **mandated** to 'pay-it-forward' through their **Giveback Program**."* Contact **1-844-943-4767** / program@theiropportunity.com. A mandated obligation attached to a charity grant is exactly the Waterloo-shaped fact (bursary needing volunteer hours) the wave brief warned about.
  - **Durham Regional Social Services Recreation Cards** — OW participants, via caseworker, **905-428-7400**. ⚠ conflicts with Clarington's published **905-428-8982** for the same regional service; both quoted, both first-party.
  - **Grade 5 Action Pass** — free, Durham-wide, from each September, obtained **at the Scugog Community Recreation Centre with proof of address and grade**; in Scugog it covers free public skating, public swimming and youth shinny. A universal service, and per the brief a universal service is not an absence — carry it as routing knowledge.
  - **Canadian Tire Jumpstart** ages 4–18; **Child Care Fee Subsidy** via durham.ca/subsidy.
- **Catchment, per municipality:** Scugog only for the Township's own brokering; the funds behind it are regional (Durham) or national (Jumpstart, Their Opportunity).
- **Dated facts:** the two annual inclusion deadlines, **1 November** (March Break) and **1 February** (Summer). Today 2026-08-22: the **1 February 2026** summer deadline has passed for summer 2026; the **1 November 2026** deadline for March Break 2027 is open and ~10 weeks away. Both must read forward, not as "ended".

---

### D187 Scugog Camps ("Camp Scugog")
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity — Township of Scugog. Governmental. PASS.
  2. URLs — `/parks-recreation-culture/recreation/camps-and-school-break-activities/` **200, 26,840 b**. PASS.
  3. Catchment — Scugog. PASS.
  4. Population — inclusion support with the same disability trigger list as D034. PASS.
  5. Contact — **905-985-8698**, `recreation@scugog.ca`, Scugog Community Recreation Centre. PASS.
  6. Currency — live 2026 camp descriptions and a live registration widget. PASS.
- **What moved:** I recovered a large amount of static content the finder recorded as unread, but **the fee/date widget is still JS-only and I confirm it, not work around it** — the page still serves *"We are having difficulty loading your requested events."* **Camp fees remain UNSETTLED.**
  - **Ratios, now numeric:** *"Discovery Camp and Mini Camps: **1:8** · General and Specialty Camps: **1:10**."* The finder said "small ratios" with no figure.
  - ⚠ **Payment plans exist but are NOT available online:** *"Registration can also be done in-person… or over the phone by calling 905-985-8698. **If you require a payment plan, you will need to register over the phone or in-person.**"* A low-income family who registers online silently loses the payment plan. Material.
  - Camp hours **9:00 a.m.–4:30 p.m.**; extended care **7:30–9:00** and **4:30–6:00** at additional cost.
  - The **same inclusion deadlines** (1 Nov / 1 Feb) are repeated here — corroborated on a second Scugog page.
  - Photo-ID required at pickup; code-of-conduct removal clause; nut-free lunch; SPF 30 provided with an opt-out.
  - Swim rule: children **6–9** who do not pass the swim test are shadowed in the shallow end, **max 4 children per counsellor**.
  - **Park and Play — a free universal option the row does not mention:** *"FREE games, sports, crafts… in parks all throughout Scugog… children aged 4 to 12… Registration is not required… maximum of 20 participants"*, with the parent required to stay **within 10 minutes of the park** and reachable by mobile. That last condition makes it unusable as respite, and that is the honest thing to say.
  - HIGH FIVE membership and First Aid/CPR-C staff certification confirmed.
- **Catchment, per municipality:** Scugog only.
- **Dated facts:** none I can date; the season roster renders client-side. Ships thin with the fee gap tracked.

---

### D085 Grandview Children's Centre (Grandview Kids)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — corroborated on **two independent backends**: Central East Healthline record `50698` (5-digit id = healthline family) **and** the organisation's own `grandviewkids.ca` (**200, 522,934 b**). Grandview is Durham's provincially designated children's treatment centre. PASS.
  2. URLs — `centraleasthealthline.ca/displayService.aspx?id=50698` **200, 19,555 b**; `grandviewkids.ca` **200**, and its `/services-programs/pre-school-outreach/` child **200, 410,623 b** (see D262). Parent and child checked separately. PASS.
  3. Catchment — healthline "Area Served: **Durham Region**", **and now backed by the northern evidence the Durham addendum requires** (below). PASS.
  4. Population — *"Must have a disability. Must be between 0 years and 19 years of age."* PASS.
  5. Contact — 905-728-1673, **toll-free 1-800-304-6180**, fax 1-855-698-4725, info@grandviewkids.ca; CEO **Tom McHugh**; hours **Mon–Thu 7am–7pm, Fri 7am–5pm, Sat twice a month during the school year 8:15am–4:15pm**. Labels read; these are the centre's own intake-hours block. PASS.
  6. Currency — the healthline stamp is **23 September 2025** and the finder rightly called it weak. **Currency now rests on the first-party site instead**, which serves a live six-site location directory and an Annual Report. PASS on the own-site leg.
- **What moved:** the row carried **one** site. The organisation publishes **six**, and this is the difference between "drive to Ajax" and "there is one in your town."
  - **Ajax – Headquarters**, 1461 Harwood Ave N, **905-728-1673**
  - **Grandview School**, 1461 Harwood Ave N **Building B**, Ajax — **905-576-8403**, its own distinct number. A *school*, not a clinic, and the row does not mention it exists.
  - **Bowmanville Health Centre**, 222 King Street East Suite 201 (**Clarington**)
  - **Oshawa – Dwyer**, 590 Rossland Rd W
  - **Port Perry**, S.A. Cawker Public School, 16200 Old Simcoe Road (**Scugog**)
  - **Whitby – Abilities Centre**, 1 Jim Flaherty Street
  - **Toll-free 1-800-304-6180 and the Saturday clinic hours** are both new to the row.
  - Also new: the record publishes accessibility (**wheelchair accessible, ramps at entrances**) and the intersection (Harwood Ave N & Williamson Dr W).
- **Catchment, per municipality:** Ajax ✔ (HQ + school) · Whitby ✔ · Oshawa ✔ · Clarington ✔ (Bowmanville) · **Scugog ✔ (Port Perry)** · Pickering — catchment yes, no site · **Brock — catchment yes, NO SITE** · **Uxbridge — catchment yes, NO SITE**. Per the Durham addendum this row's region-wide claim is now **evidenced as far north as Port Perry and no further**. A Brock or Uxbridge family travels to Port Perry at minimum. Say that; do not say "region-wide" flat.
- **Dated facts:** healthline stamp 23 September 2025 — carry as "index entry last refreshed September 2025; site details confirmed live 22 August 2026".

---

### D090 Tania's Place
- **VERDICT:** SHIP-WITH-CORRECTION — and one correction is a warning, not a detail.
- **Six tests:**
  1. Entity — two backends: Central East Healthline `51519` **and** the org's own `taniasplace.com` (**200, 33,120 b**), which is a real, maintained site (news items, newsletter signup, donation page). PASS.
  2. URLs — healthline record **200, 19,799 b**; `taniasplace.com` **200** (note: `www.` redirects to apex, and an `https://www.` fetch initially returned an empty body — the apex is the reliable form). PASS.
  3. Catchment — healthline "Area Served: **Durham**"; the org calls itself *"Durham's Largest Day Program"*. Single site, **74 Commercial Ave, Ajax**. PASS with the travel reality stated below.
  4. Population — *"Activity centre for individuals with **developmental and/or physical disability**"*; Day Program **18+**; youth streams **10–17**. In-population. PASS.
  5. Contact — 905-686-9532; info@taniasplace.com; Executive Director **Francie Trajkovski**, francie@taniasplace.com; **intake contact named on the site is "Jayden"**. Hours Mon–Fri 8am–4pm. PASS.
  6. Currency — healthline stamp **15 April 2026**; own site shows a **Summer Camp 2026** PDF, a 20th-anniversary item and a live mailing-list signup. PASS.
- **What moved:**
  - ⚠ **A FINANCIAL-DISTRESS SIGNAL ON THE ORGANISATION'S OWN FRONT PAGE, verbatim:** *"We have a **GoFundMe campaign to help keep our doors open**. Your assistance is appreciated."* and *"Help us keep to continue with our services."* Nothing in the register row hints at this. A caregiver being routed to a day programme deserves to know the provider is publicly fundraising to stay open. This does not make it a REJECT — it is open, taking clients and running camps — but it must be on the row and it must be re-checked sooner than a normal cycle.
  - ⚠ **THE WAIT-LIST CLAIM IS CONTRADICTED, both sides quoted.** Healthline record `51519`: *"Waiting Period - **Wait list for those with very high needs**."* The organisation's own front page: *"**We are accepting NEW clients including high needs.** Contact **Jayden** at 905 686-9532 to set up an **assessment**."* The first-party page is newer and more specific. Ship the org's wording and note the index disagrees.
  - **The intake step is an assessment**, not a registration — say so.
  - **Programme content completed from the record:** *"life skills, fitness, **work placement**, arts, social studies and events, community outings and fellowship"* plus *"summer camps and march break camps."* Work placement is new to the row.
  - **Fees:** the record says *"Please call for further information as fees vary"* — this is confirmed as genuinely unpublished, not a gap in the finder's work. Ships thin on cost.
  - Wheelchair accessible (record); location Ajax (Downtown).
- **Catchment, per municipality:** one site, Ajax. Ajax/Pickering/Whitby are a reasonable trip; **Brock, Scugog and Uxbridge are 45–75 minutes away** and there is no northern satellite. The "Durham" area-served field is a catchment, not a footprint.
- **Dated facts:** the site advertises *"REGISTER FOR OUR **2025/2026** DAY PROGRAM"* — a programme-year label that will read stale in a few weeks. Carry the fact (annual programme year, register by phone) rather than the label.

---

### D088 Footprints 4 Autism
- **VERDICT:** SHIP-WITH-CORRECTION — the row says the cost is unpublished; it is published.
- **Six tests:**
  1. Entity — ⚠ **the finder's two "independent" records are ONE BACKEND.** Both `50661` and `189348` are Central East Healthline ids (5–6 digits, healthline family) — one witness published twice, exactly the failure the brief names. **I supplied the second backend:** the organisation's own site `www.footprints4autism.org` **200, 45,570 b**, plus Wayback CDX captures of `footprints4autism.org` through **4 September 2025** confirming domain continuity. PASS, but only after correcting the corroboration claim.
  2. URLs — `displayService.aspx?id=50661` **200, 20,189 b**; `?id=189348` **200, 19,775 b**; own site **200**; own `/programs` **200, 31,536 b**. ⚠ guessed `/respite` **404** — take paths from the site's own nav, not by guessing. PASS.
  3. Catchment — Pickering record: *"Durham Region ; **York Region**"*; Whitby record: *"Durham Region"*. Own site: *"If you live **in or around Durham Region**"*. PASS.
  4. Population — *"Child and youth must be **diagnosed with Autism Spectrum Disorder**"*. PASS.
  5. Contact — **905-420-0388**; `respite@footprints4autism.org` (registration), `ourteam@`, `volunteer@`; **Michele Finney**, Director of Program Development, ext 2, michele@; **Samantha Hindorss**, Program Supervisor – Whitby, **ext 4**. Extensions are labelled per role — read them. PASS.
  6. Currency — stamps **21 May 2026** (Pickering) and **3 June 2026** (Whitby); own site live and running a "Stars of the Spectrum Gala". PASS.
- **What moved:**
  - ⚠ **COST — the row says *"not stated on the record — verify."* It IS stated: `?id=50661` publishes *"Fees: **$30 per session**."*** The Whitby record says *"Call for current fee schedule."* Both quoted; the Pickering figure is the only published number.
  - ⚠ **WAIT — also published and also absent from the row: *"Waiting Period **2-6 months**."*** For a respite programme that is the decisive fact.
  - **The two sites are NOT the same programme.** Pickering (Dunbarton-Fairport United Church, 1066 Dunbarton Rd): **Saturdays 9am–5pm**, respite for children **4–13**. Whitby (St. Mark's United Church, 201 Centre St S): **Saturdays 9am–1pm**, children **13 and under** — *half the hours*. And the **teen/youth programme, ages 14–21, life-skills and social-skills focused, "youth with autism and their peers", runs at the WHITBY site only.**
  - The row's `ages: children/youth` is too coarse. The published gates are: respite **4–13** (Pickering) / **13 and under** (Whitby); overall *"18 years of age and under"*; youth social programme **14–21**.
  - **The domain `footprints4autism.org` is new to the row** — the finder recorded no URL for the organisation at all.
  - Both church venues are **wheelchair accessible with a ramp and elevator** (record).
- **Catchment, per municipality:** delivery is **Pickering and Whitby only**, on Saturdays. Ajax/Oshawa are close. **Brock, Scugog and Uxbridge have no site and no satellite** — a Saturday-morning 9am start in Whitby from Beaverton is a 70-minute drive each way. The "Durham Region" area-served field must not be read as a footprint. The Pickering record additionally serves **York Region**.
- **Dated facts:** none forward-dated.

---

### D096 Vision Loss Rehabilitation — Whitby office
- **VERDICT:** EDIT — author as a new office row consistent with the carried `loc_vlro_halton_peel`, **not** as a fresh unrelated organisation; and correct two "unpublished" claims.
- **Six tests:**
  1. Entity — two genuinely independent backends: Central East Healthline `224832` **and** the organisation's own locations page `https://visionlossrehab.ca/en/locations` (**200, 10,535 b**), which lists **"Whitby — 617 Victoria St W, Unit B116, Whitby ON, L1N 0E8."** The repo already carries the org's CRA registration **708628896RR0001** in `loc_vlro_halton_peel`'s notes. PASS.
  2. URLs — healthline record **200, 19,871 b**; own locations page **200**. PASS.
  3. Catchment — record "Area Served: **Durham Region**"; the own-site page says the organisation *"serve[s] clients anywhere in Canada by phone, online, in their homes or **within community locations**"*, with only two Ontario offices listed in this area (**Toronto** and **Whitby**). PASS.
  4. Population — *"People who have low vision"*, and critically **"Early Intervention Services — Supports for **children** with low vision and their families"**, covering transition into child care and school. In-population 0–65, both ends. PASS.
  5. Contact — ⚠ **the row carries only a toll-free number and no address. Both are now available:** **1-844-887-8572**, fax **905-430-7622**, `info@vlrehab.ca`, and the office is **inside Orange Healthcare, 617 Victoria St W, Unit B116, Suite 7, Whitby, ON L1N 0E8**. Hours **Mon–Fri 8:30–4:30, by appointment only**. PASS.
  6. Currency — healthline stamp **29 January 2026**; own locations page live 2026-08-22 with the same street address. Two-backend agreement on the address is the strong leg. PASS.
- **What moved:**
  - ⚠ **COST — the row says *"not published on the record (VLRC services are generally OHIP/provincially funded — verify)."* The record publishes it plainly: *"Fees: **Free**."*** The finder's hedge was unnecessary and would have shipped as uncertainty.
  - ⚠ **The address was never captured.** "Inside Orange Healthcare" matters — a caregiver looking for a standalone clinic sign will not find one.
  - ⚠ **"By appointment only"** — there is no drop-in.
  - **A paediatric stream exists and the row does not mention it:** Early Intervention Services for children with low vision and their families.
  - **Naming, both sides quoted, unresolved and flagged:** healthline calls it *"Vision Loss Rehabilitation **Canada** - Whitby"* and the organisation's own page titles itself *"Locations | **VLRC**"*; the repo's existing row is named *"Vision Loss Rehabilitation **Ontario** — Halton/Peel office"* with `parent_org = Vision Loss Rehabilitation Canada`. Ontario delivery is by the Ontario entity under the Canada brand. **Author the Whitby office the same way the Halton/Peel row is authored** so the two are consistent, and log the naming question rather than silently picking a side.
  - `already_carried` in the register is right that the Whitby office is new; the org is not new.
- **Catchment, per municipality:** the office is in **Whitby**, but the service model is explicitly **in the client's home and in community locations across Durham Region** — which is the one delivery model in this batch that genuinely reaches Brock, Scugog and Uxbridge without the family travelling. Worth saying so; it is rare here.
- **Dated facts:** none.

---

### D165 Métis Nation of Ontario — Whitby office
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — two independent backends: Central East Healthline `171991` **and** MNO's own `metisnation.org` council page (**200, 17,098 b**). MNO is an Indigenous representative government. PASS.
  2. URLs — healthline **200, 21,170 b**; `metisnation.org/community-councils/oshawa-and-durham-region-metis-council/` **200**. PASS.
  3. Catchment — record "Area Served: **Durham Region and surrounding**" (note: the finder's block did not carry the *"and surrounding"*). Office at 209 Dundas St E, Unit 106, **Whitby**. PASS.
  4. Population — the programme list includes *"chronic disease management… **independent living**… mental wellness"*, and the Whitby office runs **Healthy Babies Healthy Children**, Ontario's targeted early-child-development stream. In-population but **not disability-specific** — it is an Indigenous-specific service system with disability-relevant streams inside it. PASS, with that framing.
  5. Contact — ⚠ **the row carries one phone; the record publishes two, with different jobs.** **ONE MNO 1-800-263-4889 ext 7** (services) **and Registry 1-855-798-1006** (citizenship registry). ContactUs@metisnation.org. Named staff: **Caitlyn Morris**, Métis HBHC Coordinator, 705-875-0452, caitlynm@metisnation.org; **Helen Giacchetta**, Oshawa & Durham Region Métis Council, 416-453-1052. Hours Mon–Fri 8:30–4:30, closed statutory holidays. Wheelchair accessible, access ramp from Green St. PASS.
  6. Currency — healthline stamp **26 February 2026** (the finder recorded no stamp); MNO council page `modified` 2025-10-03; MNO site © 2026. PASS.
- **What moved:**
  - **The Registry line, 1-855-798-1006, is missing from the row and it is the one a family actually needs first.** MNO direct-benefit programmes run to MNO **citizens**, and citizenship is established through the Registry. Routing a family to the services line when they are not yet registered wastes the call.
  - ⚠ **CORRECTION to the row's `cost` field, both sides quoted.** The register asserts *"not published (MNO direct-benefit programmes are free to MNO citizens)"* — that parenthesis is the finder's inference, not a source. The record's own eligibility field says only: *"**Varies based on programs/services** * contact for more details."* Ship the record's wording; drop the inference.
  - **Two office roles, not one person:** the record's *Executives* field names **Margaret Froh** as President (of MNO, provincially) while *Public Contacts* names **Helen Giacchetta** for the Oshawa & Durham Region Métis Council. The finder's "ODRMC President" label is right in substance; keep the two distinct so a caregiver does not call the provincial president.
  - "Area Served: Durham Region **and surrounding**".
- **Catchment, per municipality:** one office, **Whitby**. Nothing on either source claims a northern-township presence, and I found none. Per the Durham rule, do **not** carry this as region-wide delivery: it is a Whitby office whose *catchment* is Durham and surrounding, with services reached by the toll-free lines from anywhere.
- **Dated facts:** none.

---

### D107 Region-operated long-term care homes
- **VERDICT:** SHIP-WITH-CORRECTION — the URL in the register is dead, and the section has been renamed.
- **Six tests:**
  1. Entity — The Regional Municipality of Durham. Governmental. PASS.
  2. URLs — ⚠ **the register's path `.../long-term-care-homes/` under `/living-here/health-and-wellness/` returns a 404 — and a 53,910-byte one, the brief's "a body is not a status" trap exactly.** I enumerated `durham.ca/sitemap.xml` (**200, 66,152 b**) and the live path is **`https://www.durham.ca/living-here/long-term-care-and-adult-day-programs/long-term-care-homes/`** (**200, 38,358 b**). The section is now called **"Long-Term Care AND ADULT DAY PROGRAMS"**. PASS after repointing.
  3. Catchment — Durham Region, and here the northern evidence is first-party and strong: **Lakeview Manor is in Beaverton (Township of Brock)**. PASS.
  4. Population — ⚠ **the register row's `disability_hook` field is EMPTY, and that is honest.** Long-term care is not a disability-keyed programme; each home publishes a **Dementia Care Unit** and 24/7 nursing but no under-65 disability stream. Per the repo's disability-relevance rule this is **routing knowledge with a genuine in-population destination** (a young adult with a severe progressive or acquired condition can be admitted through Ontario Health atHome). SHIP as routing, not as a disability programme, and say so on the row.
  5. Contact — per home, each with its own line and mailbox: **Hillsdale Estates**, 590 Oshawa Blvd N, Oshawa, **905-579-1777**, hillsdaleestatesinfo@durham.ca · **Hillsdale Terraces**, Oshawa, **905-579-3313**, hillsdaleterracesinfo@durham.ca · **Fairview Lodge**, 632 Dundas St W, Box 300, Whitby, **905-668-5851**, fairviewlodgeinfo@durham.ca · **Lakeview Manor**, 133 Main Street, **Beaverton**, **705-426-7388**, lakeviewmanorinfo@durham.ca · **Seaton Village**, seatonvillageinfo@durham.ca. Application is **not** through the homes: *"Contact **Ontario Health atHome - Central East** by telephone at **310-2222** (no area code required), or toll-free **1-800-263-3877**."* Labels read — the per-home numbers book **tours**, the atHome number is **intake**. That distinction is exactly the failure mode the brief warns about and the row must carry it. PASS.
  6. Currency — a **2026 Quality Improvement Report** published for each of the four operating homes; LTC & Services for Seniors Strategic Plan 2023–June 2027. PASS.
- **What moved:**
  - **Bed counts, absent from the row:** Hillsdale Estates **300**, Hillsdale Terraces **200**, Fairview Lodge **198**, Lakeview Manor **149 — "including one short-stay bed."** That single short-stay bed in Beaverton is the only Region-operated respite bed in northern Durham.
  - **The per-home phone/email set and the tours-vs-intake split**, above.
  - ⚠⚠ **A MUCH LARGER FIND ON THE SIBLING PAGE, not in this batch, and it contradicts the Durham addendum's stated ground truth.** `durham.ca/living-here/long-term-care-and-adult-day-programs/adult-day-programs/` (**200, 26,659 b**) publishes: *"The Regional Municipality of Durham runs **three Adult Day Programs**… **The Lakeview Manor Adult Day Programs, located in Beaverton and Port Perry, offer integrated programs for adults living with a wide range of physical and cognitive abilities**"* (Hillsdale Estates' is dementia-specific). **Daily Fee: $23**, including a hot lunch and snacks. Published eligibility: willing to participate; able to maintain activities of daily living with support (bowel/bladder control, transfer with help from one person, minimal feeding support); able to participate in a group without compromising safety. Locations and hours: **Lakeridge Health Port Perry, 451 Paxton Street — Tue & Thu 9:00–3:00**; **Lakeview Manor, 133 Main St, Beaverton — Mon, Wed & Fri 9:00–3:00**; Hillsdale Estates, Oshawa. Booking **705-426-7388 ext. 5327**. → **The addendum's line that "Precious Minds is the entire north-Durham adult-day footprint, unfunded and fee-based" does not survive this page:** the Region itself runs subsidised, non-dementia-specific adult day programming in **both Beaverton (Brock) and Port Perry (Scugog)** at $23/day. Flagged to the orchestrator as a high-value candidate the batch did not contain.
  - **Also on the sibling `/respite-care/` page (200, 23,905 b):** the Region's LTC respite is scoped *"families that are caring for **elderly relatives**"*, stays *"one week to two months"*, rates *"set each July by the Ministry of Health and Long-Term Care"*, and — note — a **different intake number, 905-430-3308**, for the same Ontario Health atHome – Central East. **Two numbers for one agency across two Region pages; both quoted.** The elderly framing puts this respite stream outside our 0–65 population; record it as such rather than as a gap.
- **Catchment, per municipality:** Oshawa ×2 · Whitby ×1 · **Brock (Beaverton) ×1** · Pickering ×1 from late 2026. **No home in Ajax, Clarington, Scugog or Uxbridge.**
- **Dated facts:** ⚠ **Seaton Village, Pickering, 200 beds, is *"projected to open in **late 2026**"* — it has NOT opened.** Today is 2026-08-22. The phrasing that reads true in both windows: *"Durham operates four homes today; a fifth, Seaton Village in Pickering (200 beds, dementia-friendly design, 24/7 nursing), is projected to open in late 2026 and is not yet accepting residents."* Never "five homes". The Strategic Plan runs **to June 2027** — in force, not expired.

---

### D111 Coordinated Access + the By-Name List
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Region of Durham, Housing and Homelessness. Governmental. PASS.
  2. URLs — `durham.ca/living-here/housing-and-homelessness/homelessness-supports/coordinated-access/` **200, 29,674 b**. PASS.
  3. Catchment — region-wide, **and this row carries genuine per-municipality evidence** — the access points are listed *by municipality* (below). PASS.
  4. Population — the row is honest that the disability hook is not published on this page. It is an intake mechanism. Confirmed: no disability eligibility text appears. SHIP as the intake mechanism, not as a disability programme.
  5. Contact — the access points each publish a phone and mailbox (below). PASS.
  6. Currency — **"Built For Zero Monthly Report Card June 2026"** is the newest dated artifact on the page, two months old, in a monthly series running unbroken Jan 2025 → Jun 2026. Strong. PASS.
- **What moved:**
  - ⚠ **THE BROKEN-LINK DEFECT THE FINDER FLAGGED IS STILL LIVE — I confirmed 3 occurrences in today's HTML.** All three Mobile Access Point links are published as `https://chrome-extension//efaidnbmnnnibpcajpcglclefindmkaj/https:/www.durham.ca/media/di2lkjkp/ss-outreach-teams-handout-revised-002.pdf` — someone pasted URLs out of Acrobat's Chrome extension into the CMS. **Broken for every visitor today.** The working file is `https://www.durham.ca/media/di2lkjkp/ss-outreach-teams-handout-revised-002.pdf`. Store the working URL, never the published one.
  - ⚠ **The MCOP/MHOP naming inconsistency is also still live**, on the Region's own two pages: this page says *"Mental Health Outreach Program (**MCOP**)"*, the Homelessness Support Services page says *"Mental Health Outreach Program (**MHOP**)"*. **MHOP** is the expansion-consistent form and the one used on the page that actually describes the programme.
  - **COMPLETION — the full Community Access Point list, by municipality, which the row does not carry:**
    - **Ajax** — Christian Faith Outreach Centre Ajax Hub, 158 Harwood Ave S, 905-619-1918, info.ahub@cfoc.ca · Durham Youth Services, 82 Kings Crescent, 905-239-9477 · CDC Durham Settlement Outreach, 458 Fairall St Unit 4, 905-686-2661 · CFOC, doc@cfoc.ca
    - **Clarington** — John Howard Society, 132 Church St, Bowmanville, 905-623-6814
    - **North Durham** — ⭐ **North House, B-2 Elgin Park Drive, Uxbridge — 289-640-1929 (Uxbridge and Scugog) or 705-432-8654 (Brock)**, info@northhouse.ca. **Two numbers, split by community.** This is the northern-three evidence the addendum demands, and it says something precise: the north has **one** access point, physically in **Uxbridge**, reached on a different line depending on which township you live in.
    - **Oshawa** — Boys & Girls Club Durham, 433 Eulalie Ave, 905-728-5121 ext 0 · Back Door Mission, 66 Simcoe St S (entrance on Debwewin Mikan, formerly Bagot St), 905-728-4664 · **The Denise House 24-hour crisis line 905-728-7311 / 1-800-263-3725** · The Refuge, 357 Simcoe St S, 905-404-2420 · Durham Community Health Centre, 115 Grassmere Ave, 905-723-0036 · Cornerstone, 133 Simcoe St S, 905-433-0254 / 1-844-433-0254
    - **Pickering** — Dedicated Advocacy Resource Services (DARS), 1915 Denmar Rd, 289-314-2261
    - **Whitby** — 1635 Dundas St E (CFOC), 365-885-3173, docintake@cfoc.ca · Muslim Welfare Centre, 425 Dundas St E, 905-665-0424
  - **The route is a vulnerability assessment**: *"you can be connected to the following Community Access Points, in order to **complete a vulnerability assessment** and be added to the Durham Region By-Name List."*
- **Catchment, per municipality:** access points exist in Ajax, Clarington, Oshawa, Pickering, Whitby and — for all three northern townships together — **Uxbridge only**. **Brock and Scugog have no physical access point**; they are served by North House's Uxbridge office on township-specific phone lines.
- **Dated facts:** the Built for Zero report-card series is current to **June 2026**.

---

### D286 MHOP and PCOP — Region-run outreach teams
- **VERDICT:** SHIP-WITH-CORRECTION — the count in the row's own title is wrong.
- **Six tests:**
  1. Entity — Region of Durham; MHOP is run by the **Family Services Division**, PCOP jointly by the **Health and Social Services Departments**. Governmental. PASS.
  2. URLs — ⚠ **the row typed no URL at all.** The programmes are **not** on the Homeless Hubs page (**200, 26,394 b** — I read it, they are absent). They are on **`https://www.durham.ca/living-here/housing-and-homelessness/homelessness-supports/homelessness-support-services/`** (**200, 25,810 b**), with a second listing under "Mobile Access Points" on the Coordinated Access page. PASS after supplying the URL.
  3. Catchment — *"in Durham Region"*, no municipal breakdown published, and these are **mobile** teams. No northern-township evidence exists either way; do not assert northern coverage. PASS, thin.
  4. Population — **PCOP is the in-population one**: it serves *"at-risk populations in the Durham Region, including those who are homeless/under-housed and struggling with **mental health, addictions, and physical health challenges**."* MHOP is *"outreach mental health and addiction counselling, and service navigation… to individuals who are **homeless or who are newly housed and at risk of homelessness**"* — the gate is housing status, not disability. Say that plainly. PASS with the gate stated.
  5. Contact — **all four routes in the row are confirmed verbatim: `Homelesshelp@Durham.ca` · 905-668-4113 extension 5510 · toll-free 1-800-372-1102 extension 5510 · 311 extension 5510.** PASS.
  6. Currency — live Region page; sibling Built for Zero series current to June 2026. PASS.
- **What moved:**
  - ⚠ **CORRECTION — "TWO Region-run outreach teams" is wrong. There are THREE.** The page describes, in this order: the **Regional Street Outreach Team** — *"works on a **24/7 basis**"*, encampment wellness and relocation supports, referrals, transportation support, wellness checks; **MHOP**; and **PCOP**. The Coordinated Access page's Mobile Access Points block lists the same three. The 24/7 team is the one a family in crisis would want first and the row omits it.
  - ⚠ **CAPACITY, verbatim and absent from the row: "MHOP consists of **two Social Workers**."** Two social workers for a region of ~730,000. And **"The PCOP team consists of an **Advanced Care Paramedic and a Social Worker**."** These are two- and one-plus-one-person teams, not services. A row that reads "the Region runs a mental health outreach programme" without this sets an expectation the service cannot meet.
  - **Escalation instruction, verbatim:** *"If you see a vulnerable resident in crisis, please **dial 9-1-1** and emergency services will respond."* — read the label: this page is **not** a crisis line.
  - The MCOP/MHOP naming split (see D111) applies here; **MHOP** is correct.
- **Catchment, per municipality:** unstated on the source at any finer grain than "Durham Region". Per the Durham addendum I am **not** recording this as region-wide-verified: it is a region-wide *claim* with no northern-township evidence, and with three-person teams the practical northern reach is unknown. Flag it, do not launder it.
- **Dated facts:** none.

---

### D287 Rent-Geared-to-Income (RGI) in Durham
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Region of Durham, Community Housing; statutory basis **Housing Services Act**, plus Durham Social Housing Directives and the RGI Guide. Governmental. PASS.
  2. URLs — ⚠ the row typed no URL. Live path via sitemap: **`https://www.durham.ca/living-here/housing-and-homelessness/housing-supports/community-housing/rent-geared-to-income-housing-rgi/`** (**200, 26,637 b**). PASS after supplying it.
  3. Catchment — *"There are RGI units at **all social housing providers in Durham Region**. Some private landlords offer RGI."* Region-wide by statute, and the qualifier "some private landlords" is worth carrying. PASS.
  4. Population — over 16, *"able to live independently **with or without support services**"* — that clause is what admits a person with a disability who has supports. Plus three explicit disability accommodations. PASS.
  5. Contact — routed through DASH (see D207); no separate RGI phone published. Thin but correct.
  6. Currency — live Region page. PASS.
- **What moved:** every figure the finder quoted held. The row is missing the half that decides eligibility.
  - **INCOME LIMITS, entirely absent from the row:** *"you cannot have income of more than **$64,000** for a one bedroom or bachelor unit · **$67,000** for a two bedroom · **$74,000** for a three bedroom · **$83,500** for a four or five bedroom."* And: *"Your income limit applies to the **largest unit that you are allowed to move into**, even if you move to a smaller unit."*
  - ⚠ **THE ODSP RULE, and this is the one that matters most to our population, verbatim: "If you receive Ontario Works or ODSP, you will normally pay a **set amount of RGI based on the size of your family**."** — i.e. **not** 30% of income. A row that says "you pay about 30 per cent of your income" is wrong for exactly the families we serve. This is a correction, not a completion.
  - **THREE disability-specific extra-bedroom rights, verbatim:** an additional bedroom may be requested if *"you and your spouse are unable to share a room because of a **disability or medical condition**"* · *"you need an **extension room to store medical or disability-related equipment**"* · *"you are **disabled and looking for a roommate**."* Together with the pain-and-suffering asset exclusion the finder found, that is the four disability provisions the provenance heading claims — now all four are quoted.
  - **THE REGION'S OWN WARNING, verbatim:** *"There is a **long wait list** for RGI… **Most people need to find their own rental housing in the private market while they are on the wait list because the wait can be very long.**"* Ship this. It is the difference between hope and a plan.
  - **Reporting duty:** *"You must tell your housing provider **right away** if your income or assets change or if someone moves in or out… If you do not… you could become **ineligible for RGI and have to start paying the full market rent**."*
  - **Occupancy standards**: no more than one bedroom per person; no fewer than one bedroom per two people; spouses expected to share.
  - Asset limits confirmed verbatim: **$50,000 single / $75,000 family**, with clothing, furniture, vehicles, RRSPs, RIFs, LIFs, life annuities and **pain-and-suffering awards** excluded.
- **Catchment, per municipality:** all eight, by statute — this is one of the few region-wide claims in the batch that is true in Brock because the Housing Services Act makes the Region the Service Manager for the whole area. No northern-specific evidence is needed for a statutory obligation, and I say so rather than pretending I found one.
- **Dated facts:** the income and asset limits are undated on the page and are set by regulation; carry them as "as published by the Region, confirmed 22 August 2026", not as permanent.

---

### D207 Durham Access to Social Housing (DASH)
- **VERDICT:** SHIP-WITH-CORRECTION — the register row is close to empty and the live page carries a whole disability apparatus.
- **Six tests:**
  1. Entity — Region of Durham, the Service Manager for community housing. Governmental. PASS.
  2. URLs — `durham.ca/living-here/housing-and-homelessness/housing-supports/durham-access-to-social-housing-dash/` **200, 26,946 b**; child `/dash-login/` and the market-vacancy app `apps.durham.ca/applications/social/DASHExternalListing/` are in the Region's own section menu. PASS.
  3. Catchment — *"social housing properties **and some private landlords** in the region"* — region-wide by statute; the private-landlord qualifier is the finder's missing nuance. PASS.
  4. Population — **two disability-specific application streams run through DASH** (below). PASS.
  5. Contact — no DASH phone published on the page; the routes are the online application, the printable application and the DASH login. Thin on phone; **flag for the ledger**.
  6. Currency — the page carries a live *"Coming soon"* notice about a new online application system, which is itself evidence of active maintenance. PASS.
- **What moved:** the register row carried a one-line description and three URLs. Everything below is new.
  - ⚠ **MODIFIED HOUSING REQUEST — a distinct disability stream.** *"If you or someone in your household needs a unit with accessibility features due to a **disability or medical condition**, you can apply through DASH. Submit a **Medical Request for Modified Unit Application Form**, completed by a **regulated health care provider**, along with your DASH Waitlist Application."* Examples: **widened doorways, roll-in showers, lowered counters, automatic doors.** *"Applicants must be able to **live independently, with or without support**."* And the caveat: *"Submitting this form **does not guarantee a unit**."*
  - ⚠ **MEDICAL REQUEST FOR ADDITIONAL BEDROOM — a second, separate form**, also signed by a regulated health care provider. Qualifying: *"A spouse needing a separate room due to a **chronic condition or disability**"* · *"A room required to store **large medical equipment**."* **And the exclusions are the part a family needs most, verbatim:** *"Conditions like **snoring or sleep apnea alone don't qualify** unless part of a broader medical issue"* and *"**Live-in caregiver requests must include a contract** confirming the need for a separate room; **caregivers with other housing are not eligible**."* That last clause hits our population directly — a family caregiver who keeps their own home cannot generate an extra bedroom.
  - **SPECIAL PRIORITY (SPP)**, verbatim: eligible if you are or have been a victim of human trafficking, are living with or recently stopped living with someone abusing you or your children, or your immigration sponsor is abusing you. *"You must be willing to live apart from this person **forever**."* Proof required from a professional working with you, plus proof of cohabitation.
  - **OVERHOUSED tenants** must transfer to a smaller unit and *"will be offered a transfer **before other applicants** on the DASH wait list."*
  - **APPEALS:** *"you can appeal to the **Regional Review Panel**."* The row mentions no appeal route at all.
  - **The Region's own warning, repeated here:** *"There is a **long wait list** for RGI **and for modified units**. Most people need to find their own rental housing in the private market while they are on the wait list."*
  - **Cross-link the row should carry:** *"Looking for help with last month's rent, rental or utility arrears? Please see the **Housing Stability Program**."*
- **Catchment, per municipality:** all eight, statutory. DASH is the single wait list for the whole Region; no northern-township carve-out exists or is needed.
- **Dated facts:** ⚠ *"**Coming soon**: A new way to apply and manage your DASH waitlist application online."* Undated. Phrasing that survives: *"the Region has announced a new online DASH application system; as of 22 August 2026 the existing application and login are still the live route."* Do not describe the new system as available.

---

### D248 Infant & Child Development (ICD) Program — Region of Durham
- **VERDICT:** SHIP-WITH-CORRECTION — including one quoted sentence that is no longer on the page.
- **Six tests:**
  1. Entity — The Regional Municipality of Durham, Health Department. Governmental. PASS.
  2. URLs — `durham.ca/health-and-wellness/babies-and-toddlers/infant-child-development-program/` **200**; `durham.ca/media/pd3aismc/icds-referral-form.pdf` **200, 199,488 b**; `durham.ca/media/lzebsskf/icd-flyer.pdf` **200, 218,416 b** — both PDFs re-loaded independently today, byte counts identical to the finder's. PASS.
  3. Catchment — Durham Region. ⚠ **See the correction: the sentence the finder quoted for this is gone.** PASS on substance, not on the quote.
  4. Population — *"available to families who **have concerns about their child's development**"*, *"children between the ages of **birth to school entry**"*; family service plan areas of focus, verbatim from the live page: *"**Care for themselves** (e.g., dressing, eating) · **Communicate with others** · **Move their body** (fine and gross motor movements) · **Play and socialize** · **Regulate emotions**."* Services include *"**Occupational therapy consultation**"* and *"informal and formal assessments"*. **No diagnosis gate is published** — I re-checked the whole served HTML and there is none. PASS.
  5. Contact — ⚠ see below; the three-way conflict is real and I am resolving it differently from the finder's reasoning, to the same answer.
  6. Currency — live Region page; two first-party PDFs still served at the same URLs and byte-lengths. PASS.
- **What moved:**
  - ⚠ **A QUOTED CATCHMENT SENTENCE IS NO LONGER ON THE PAGE.** The finder's block quotes: *"We help families with children that: Have a developmental concern · **Live in Durham Region**."* I searched today's full served HTML: the phrase **"Live in Durham Region" returns zero hits**, and "developmental concern" survives **only in the page's `<meta>` description**, not in the visible copy. The page has been rewritten. The catchment is still Durham — it is a Regional Health Department programme — but **do not ship that sentence as a quotation.**
  - ⚠ **THE PHONE CONFLICT, resolved with a reason.** The web page's contact block says *"Telephone (**within regional limits**): 311 extension 3203"* — read that qualifier. **311 does not work from outside Durham**, which is exactly where a caregiver phoning on a non-local mobile, or a relative helping from Toronto, will be. So the row must carry a ten-digit number. The referral form's **905-668-7711 ext 3203** is the right one to carry, and the flyer's 1-800-841-2729 ext 3203 is the toll-free alternative. **Extension 3203 and fax 905-666-6232 are consistent across all three sources**; only the trunk differs. Same conclusion as the finder, reached from the page's own "within regional limits" clause rather than from a preference between artifacts.
  - **Postal code:** today's page publishes **605 Rossland Road East, Whitby, Ontario L1N 6A3** — matching the web side of the finder's conflict; the two PDFs say L1N 0B2. Both live. Carry L1N 6A3 for the office and note the PO Box 730 form-return address separately.
  - ⚠ **SELF-REFERRAL IS NOW AN EXPLICIT, NAMED ROUTE — stronger than the finder recorded.** The page publishes three: *"**Online self-referral**"*, *"Download form"*, and *"Call 311"*. The finder inferred self-referral from an optional "Referred by" field; the page now says it outright.
  - **Cost confirmed verbatim:** *"There is **no cost** involved. This is a **free and voluntary** program. You can make a request to **end service at any time**."*
  - **New:** *"Visits are scheduled frequently and **may take place in your home**."* — "may", not "will"; the row calls it a home-visiting programme flatly.
  - Free child-development guides published alongside (birth-to-two, two-to-four, infant sleep, vision milestones birth-to-12-months).
- **Catchment, per municipality:** ⚠ **no northern-township-specific evidence exists on any of the three artifacts.** The region-wide claim rests on this being a Regional Health Department programme delivered under a provincial ICD mandate — a **structural** basis, not an evidential one. Per the Durham addendum I am saying that explicitly rather than recording it as verified region-wide. A Brock or Uxbridge family should be told the Region operates it region-wide and to confirm home-visit availability on the first call.
- **Dated facts:** none forward-dated.

---

### D201 Developmental Services Ontario (Central East)
- **VERDICT:** EDIT `loc_dso_central_east` — the register's own read is right, and I confirm the target row and the exact gap.
- **Six tests:**
  1. Entity — provincial (MCCSS) programme; Central East lead agency **York Support Service Network**. The repo already carries `loc_dso_central_east` with `parent` YSSN and CRA 108226606RR0001 in its notes. Governmental. PASS.
  2. URLs — healthline `displayService.aspx?id=171997` **200, 20,882 b**; the record links `www.dsontario.ca`; the repo's row points at `yssn.ca/access-services/dso-cer/`. PASS.
  3. Catchment — the healthline record's Area Served is *"**Ontario**"* (it is the province-wide DSO record, not a Durham record) and it names *"Central East - **York Support Service Network** (905-953-0796 or 1-855-277-2121)"*. **The Durham-specific catchment comes from the repo's own row**, whose `service_system_region` already reads *"Central East (York, Durham, Simcoe, Kawartha Lakes, Peterborough, Northumberland, Haliburton)"*. PASS.
  4. Population — *"Adults age 18 and older with documentation confirming age, proof of residency in Ontario and **proof of a developmental disability (psychological assessment)** * applicants are screened against a **cognitive, adaptive and age-of-onset** criteria."* PASS.
  5. Contact — **905-953-0796 / 1-855-277-2121**, both already carried; TTY 905-898-1609 in the repo's notes. Independently corroborated today on the **DDSB Life Beyond High School page**, which publishes *"register with Developmental Services Ontario (DSO) at **1-855-277-2121**"* — a third, non-index witness. PASS.
  6. Currency — healthline stamp **14 January 2026**; repo `last_verified_date` 2026-08-20. PASS.
- **What moved:**
  - **The register's `already_carried` note is exactly right and I confirm it against the file:** `loc_dso_central_east` exists, and its `serves_municipalities` runs *Barrie|Orillia|Vaughan|Markham|Richmond Hill|Newmarket|Aurora|King|East Gwillimbury|Georgina|Whitchurch-Stouffville|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|Ramara|Severn* — **not one Durham municipality**. The row's own note anticipates this: *"serves_municipalities scoped to the onboarded York 9 — **extend if Durham/Simcoe etc. are onboarded** (runbook §2.11)."* The edit is pre-authorised by the row itself.
  - **THE EDIT:** append **Ajax|Brock|Clarington|Oshawa|Pickering|Scugog|Uxbridge|Whitby** to `serves_municipalities`. **Do not author a Durham DSO row** — that is duplicate authoring against a row that is already correct in every other field.
  - **Completion for the plain-language summary:** the healthline record enumerates what DSO eligibility unlocks, and the repo's summary names only Passport: *"Residential Services and Supports… Community Participation Supports and Passport… **Caregiver Respite**… **Person-Directed Planning**… **Adult Protective Service Workers**… **Specialized Supports**… **Direct Funding**."* Fees: *"**None**."*
  - **Also worth carrying:** the record publishes the full nine-region lead-agency map, which is the cheapest way to answer "what if we move".
- **Catchment, per municipality:** all eight Durham municipalities, as part of the Central East DSO region. This is a **statutory single access point** — there is no northern-township exception, and the DSO office serving Brock is the same Aurora-based YSSN office serving Ajax. Say that plainly: a Brock family's DSO is in **Aurora**, reached by phone.
- **Dated facts:** none.

---

### D205 Durham Association For Family Resources and Support (DAFRS)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — ⚠ **the finder had one backend; I obtained a second.** Central East Healthline `50544` (5-digit) **plus** a 211 record at `211central.ca/record/**69806319**/` (8-digit = the 211 backend, genuinely different). Independently, the org is a 1978 MCCSS-partnered agency. PASS after supplying the second witness.
  2. URLs — healthline record **200, 20,728 b**. ⚠ **`dafrs.com` and `www.dafrs.com` both return a Cloudflare "Just a moment…" challenge (403, ~3.3 KB) over http and https.** Per the wave brief, Cloudflare yields to neither header sets nor readers, and it did not yield here. **Registry route used instead:** Wayback CDX confirms `https://www.dafrs.com/` returning 200 across 2024-11-10 → 2025-05-17, and live sub-paths `/about/`, `/get-in-touch/`, `/calendar/`, `/event/` are indexed. The domain is alive; only my probe is blocked. PASS with the block recorded.
  3. Catchment — healthline *"Area Served: **Durham Region**"*; the organisation's own description says it *"works with families **across Durham Region** around individualized day and living supports."* PASS.
  4. Population — *"**Adults with a developmental disability, children with a physical or developmental disability.** Adults must apply through Developmental Services Ontario."* PASS.
  5. Contact — **905-436-2500**, ⚠ **plus a toll-free line the row omits: 1-800-500-2850**; fax 905-436-3587; info@dafrs.com; **850 King St W, Suite 20, Oshawa, ON L1J 8N5** (intersection Thornton Rd & Hwy 2); wheelchair accessible; Mon–Fri 8:30–4:30. Named staff: **Janet Klees**, Executive Director, ext 2324; **Erin O'Reilly**, Data/Media/Communications Team Lead, ext 2511. Labels read — ext 2324 is the ED, not intake; the row should route to the main line. PASS.
  6. Currency — healthline stamp **20 July 2026** (a month old) plus a live events calendar on the org's own domain. PASS.
- **What moved:**
  - ⚠ **ALIAS — and it is the kind that breaks a grep.** The organisation presents itself as **"Durham Family Resources"**. A repo search for "DAFRS" or the full legal name will miss it, and so will a caregiver searching. **Carry both names.**
  - **Scale, new:** *"About **500 families** are supported each year."* Founded **1978**, *"a collaborative initiative of families, service providers and the Ministry of Community and Social Services."*
  - **Toll-free 1-800-500-2850** — absent from the row.
  - ⚠ **The finder's best fact needs a correction of emphasis.** The row says *"Children - no wait list — a high-value navigational fact."* True, and the record says exactly that. But the same field says *"Adults - **vacancies assigned by Developmental Services Ontario**"* — for an adult there is no direct door at all, and the row should not let "no wait list" read as if it applies to the whole agency.
  - **Also on the record and absent from the row:** *"Services provided through telephone and email"* and *"Adults wanting **long-term, ongoing facilitation support** must apply through DSO"* — i.e. short-term help may be reachable directly, long-term is DSO-gated.
  - Fees: *"There are no fee-for-services available"* — awkwardly phrased on the record; it means no fees. Say "free" and do not quote the sentence.
- **Catchment, per municipality:** one office, **Oshawa**, serving all of Durham, with services delivered *by telephone and email* — which is the model that actually reaches Brock, Scugog and Uxbridge. No northern satellite is claimed and none is needed for a phone/email service. This is an honest region-wide claim.
- **Dated facts:** none.

---

### D237 Child, Youth & Family Program (CYFP) — Lakeridge Health
- **VERDICT:** SHIP-WITH-CORRECTION — and the catchment correction is the Durham addendum's exact failure mode.
- **Six tests:**
  1. Entity — Lakeridge Health, a public hospital corporation. Governmental/Crown. PASS.
  2. URLs — `lh.ca/our-services/mental-health-and-addictions/child-youth-mental-health-services/child-youth-family-program-cyfp/` **200, 120,114 b**. PASS.
  3. Catchment — ⚠ **CORRECTED, see below.**
  4. Population — *"children and youth aged **5 to 18**, as well as **their caregivers**"*. Mental illness is in-population. ⚠ **Note what is NOT here:** unlike Durham Amaze (D137), this page publishes **no statement about developmental disability or autism** — neither an inclusion nor an exclusion. Record the silence; do not read it as either.
  5. Contact — Central Connect: **905-440-7534 / toll-free 1-833-392-7363 / fax 905-440-7560 / CentralConnectMHA@lh.ca**. PASS.
  6. Currency — live page; team roster names *"grove school teachers"*, i.e. the day-treatment school is staffed. PASS.
- **What moved:**
  - ⚠⚠ **CATCHMENT — "Durham Region" is true in Oshawa and questionable in the north.** The structural addendum establishes that **north-west Durham runs on York-region health infrastructure (Oak Valley / Markham Stouffville) for child and adolescent mental health**. This page is scoped to *"CYFP **at Lakeridge Health Oshawa**"* and says nothing about North Durham. **Do not ship "serves Durham Region" flat.** Ship: *"delivered at Lakeridge Health Oshawa; families in North Durham (Uxbridge in particular) may be routed instead to the York-region child and adolescent mental health service — confirm at intake."*
  - ⚠ **A PHYSICIAN'S REFERRAL IS REQUIRED, and the row does not say so plainly.** Verbatim: *"Referrals are accepted through Central Connect **with a physician's referral**."* Contrast D137 Durham Amaze on the same site, which explicitly accepts self-referral. Two Lakeridge child/youth mental-health programmes, two opposite intake rules — that contrast is the fact a caregiver needs.
  - **TWO STAGES OF CARE, new:** *"**Stage One**: Early intervention and psychoeducational groups · **Stage Two**: More intensive, specialized interventions."*
  - **CAREGIVER-FACING TREATMENT, new and directly relevant to this product:** *"Structured psychoeducation groups and group therapies (**for children, youth and parents/caregivers**) that draw on… **Cognitive Behavioural Therapy, Dialectical Behaviour Therapy**, and/or transdiagnostic and skills-based approaches."* Plus individual psychotherapy and psychiatric assessment and consultation.
  - **IAP correction, and it matters to a parent:** the row calls it a day-treatment SCHOOL. The page says *"**Although academics are not the priority in this program**, youth do have an opportunity to work on **some** academic credits while enrolled."* A family expecting their child to stay on track for graduation should be told otherwise.
  - **IAP referral gate confirmed verbatim:** *"Referrals for the IAP are **primarily made internally**, through other CYFP programs."* You get in by already being in CYFP.
  - Team, verbatim: social workers, psychotherapists, psychiatrists, nurse practitioners, child and youth counsellors, occupational therapists, grove school teachers, nurses.
  - **Central Connect is confirmed as a shared front door**, not a CYFP-specific one — see D137.
- **Catchment, per municipality:** Oshawa (site of delivery). Ajax, Pickering, Whitby, Clarington — served, with travel. **Brock, Scugog, Uxbridge — treat as unresolved and flag the York-infrastructure routing.**
- **Dated facts:** none.

---

### D137 Durham Amaze — Early Psychosis Intervention (Lakeridge Health)
- **VERDICT:** SHIP-WITH-CORRECTION — the row carries the inclusive clause and misses every gate around it.
- **Six tests:**
  1. Entity — Lakeridge Health. PASS.
  2. URLs — `.../child-youth-mental-health-services/early-psychosis-intervention/` **200, 130,527 b**. PASS.
  3. Catchment — *"offered through Lakeridge Health"*, no geographic clause published. Same North Durham caveat as D237 applies in principle, though EPI catchments are usually drawn provincially; **unresolved**, flagged.
  4. Population — **14–35**, and the inclusive clause is confirmed verbatim (below). PASS.
  5. Contact — office **905-721-4747 ext. 8**; external referrals via Central Connect **905-440-7534 / 1-833-392-7363 / fax 905-440-7560 / CentralConnectMHA@lh.ca**. PASS.
  6. Currency — the page describes referrals *"through **Epic** using the standard referral process"*, Lakeridge's current clinical information system. PASS.
- **What moved:** the finder's ⭐⭐ inclusive-eligibility finding **holds verbatim** — *"There will be **no exclusions based on prior psychiatric treatment, substance use, autism, or developmental disability** – provided applicants are able to meaningfully engage in the program. In such cases, eligibility will be determined on a case-by-case basis during an intake assessment."* That is real and rare and should ship. **But the row publishes an open door and omits three hard gates that sit right beside it on the same list:**
  - ⚠ **A DIAGNOSIS IS REQUIRED:** *"Have a **diagnosis of a psychotic mental health disorder** (affective or non-affective)."* Self-referral is accepted, but not for someone undiagnosed.
  - ⚠ **A FIVE-YEAR WINDOW:** *"Be **within five years of initial diagnosis**."* Absent from the row, and decisive — a family whose adult child was diagnosed six years ago is out.
  - ⚠ **VOLUNTARY:** *"**Participate voluntarily**."*
  - ⚠ **TWO PUBLISHED INELIGIBILITY RULES, entirely absent:** *"Individuals are **Ineligible** if: **Psychosis is caused by a medical condition** · Individual has received a **cumulative 3 years of service from one or more EPI teams**."*
  - **DURATION:** *"Services are offered to clients for a period of **up to three years**"* — the row does not say the service ends.
  - **Team, new:** psychiatrists, registered nurses, social workers, mental health clinicians, youth workers, and **a peer support specialist**.
  - **What is delivered, new:** psychoeducation; primary psychiatric care; psychiatric nursing support; individual and group therapy; community-based activities; **family education and support**; **vocational and educational support**; Individual Resiliency Training, cognitive restructuring, behavioural activation; relapse-prevention and recovery planning; **transition planning at programme completion**.
  - **The finder's side-flag is now CONFIRMED, not claimed:** `CentralConnectMHA@lh.ca` / 905-440-7534 / 1-833-392-7363 / fax 905-440-7560 is a **shared Lakeridge Mental Health & Addictions central intake** — the identical block appears on the EPI page, the CYFP page (D237) and the DMHS page (D214), three separately loaded pages. It is one front door for a large programme set.
  - Directions confirmed on the page, door-by-door, Whitby Mall, Lang Tower 2nd Floor Unit W-214, 1615 Dundas St E — *"Our office is at the end of the hall and is clearly labelled – EPI Program, Unit W-214."*
- **Catchment, per municipality:** delivery *"in-office, at home, at school, or in the community"* — a mobile model, which is the strongest reason to think it does reach the northern townships. No first-party northern evidence found; flagged rather than asserted.
- **Dated facts:** none. "Up to three years of service" is a per-client duration, not a programme end date.

---

### D214 Lakeridge Health — Durham Mental Health Services, Residential / Supportive Housing
- **VERDICT:** SHIP-WITH-CORRECTION — the exclusion the finder flagged is confirmed verbatim and must be carried.
- **Six tests:**
  1. Entity — Lakeridge Health, DMHS. Governmental/Crown. Legacy domain `dmhs.ca` resolves to the same body (confirmed: identical 155,235-byte response). PASS.
  2. URLs — `lh.ca/our-services/mental-health-and-addictions/durham-mental-health-services/` **200, 155,235 b**. ⚠ The finder's two warnings both stand and I did not re-break them: the `/supportive-housing-programs/` tile page is a shell, and the tiles point at a **`govstack.com` staging origin** — never store that host. PASS.
  3. Catchment — Durham Region; **McKay House is the only house whose town is published (Whitby)**. PASS with the gap recorded.
  4. Population — ⚠ **THE EXCLUSION IS REAL AND I QUOTE IT AGAIN BECAUSE IT DECIDES THE ROW:** *"The program **cannot accommodate individuals who have a significant cognitive/intellectual impairment as a primary diagnosis** or who are **in need of ongoing medical services**."* Eligibility is *"Individuals between the ages of **16 and up** with a **serious, long-standing mental illness**"*, *"willing and able to live cooperatively with others"*, *"want and need the services we offer"*. **A caregiver of an adult whose primary diagnosis is a developmental disability would be turned away.** The title says supportive housing; the prose is the filter. PASS — the row is in-population for serious mental illness only.
  5. Contact — Central Connect **905-440-7534 / 1-833-392-7363 / fax 905-440-7560 / CentralConnectMHA@lh.ca**; office 905-666-0831; 519 Brock St S, Whitby L1N 4K8. PASS.
  6. Currency — live `lh.ca` page with a © 2026 footer; the 211 Central record's own stamp is September 2024, which is why the first-party page carries currency here, exactly as the finder reasoned. PASS.
- **What moved:**
  - **THE HOUSES ARE A TIERED LADDER, and the row calls them a set.** Verbatim: *"Clients have the opportunity to **progress through our housing programs as greater independence is sought and achieved**, starting with the highest level of supportive housing."*
    - **McKay House, Whitby — highest support. NEW: "This home for **15 residents** is **double staffed 24 hours per day**."** Clients *"often require help in areas such as daily living skills, problem solving or coping skills, and in accessing needed services."*
    - **Scott, Skene, Sims and Ballantyne** — next level; *"Clients **actively participate in household management** and have an increased level of responsibility."*
    - **Smith and Barlow** — *"clients have the ability to **live independently with minimal support**. Limited assistance… is provided by **on site staff during specific hours**. **After hours emergency support is provided through staffing in our other programs**."* The row does not say that the lowest tier is unstaffed overnight, and it should.
  - **Rent Supplement Program** confirmed as a separate stream: *"A rent supplement, **plus housing support**, is available."* No amount published.
  - **TWO CAREGIVER-FACING PROGRAMMES FOUND ON THE SAME PAGE, not in this batch, and directly on-mission:** *"**Family Peer Support Groups** provide an opportunity to share with other **family caregivers**… staff facilitated sharing groups with an educational component. **Parents, Spouses, Siblings and others** are all welcome to engage in support **for themselves**. Members are expected to commit to the **full 10-week cycle**."* And *"**Suicide Survivors Groups**… for those whose loss took place **at least three months ago**."* Flagged to the orchestrator.
  - The 211 Central fee finding (rents aligned to social-housing rates) is from a September-2024 record and I could not re-verify it first-party; carry it with that date attached, as the finder cautioned.
- **Catchment, per municipality:** **Whitby is the only town published** (McKay House, and the DMHS office at 519 Brock St S). The other six houses are named but not located anywhere on the live page. Region-wide catchment with an entirely unlocated footprint — per the Durham rule I record it as **unevidenced outside Whitby**, and specifically **no northern-township house is named**.
- **Dated facts:** none forward-dated.

---

### D161 DMHS Indigenous Addiction and Mental Health Outreach
- **VERDICT:** SHIP-THIN — and the finder's one open question is now closed as far as a web check can close it.
- **Six tests:**
  1. Entity — DMHS / Lakeridge Health. PASS.
  2. URLs — the anchor `.../durham-mental-health-services/#IndigenousMentalHealthOutreach` resolves inside the page I loaded (**200, 155,235 b**) and the section content is present. PASS.
  3. Catchment — Durham Region; no municipal detail published; **no northern-township evidence**. Thin.
  4. Population — *"self-identified **First Nation, Metis, and Inuit (FNIM)** members of the community who require assistance with **mental health recovery**."* Indigenous-specific, mental-health-scoped. In-population where both apply. PASS.
  5. Contact — ⚠ **the row rests entirely on one named person, and the finder said "verify the person is still in post before shipping." I did:** the live Lakeridge page today, 22 August 2026, names *"**Connie Spencer**, Indigenous Addiction and Mental Health Outreach Worker"* and publishes *"contact Connie Spencer at **905-439-0268** or **cspencer@lh.ca**."* That is as far as a web check goes. PASS, with the single-point-of-failure recorded.
  6. Currency — the named worker is on the live current page alongside a © 2026 footer. PASS.
- **What moved:**
  - **The role description is fuller than the row:** *"committed to providing **holistic healing**, by promoting the **spiritual, emotional, mental, and physical** well-being of Indigenous individuals **and their families** by fostering **traditional values and beliefs**… will **collaborate with colleagues and community services** to build and promote respect, understanding, compassion, and knowledge of **FNIM cultural perspectives**."* The families clause matters for a caregiver-facing product.
  - **A SECOND, DISTINCT ROLE EXISTS ON THE SAME SITE and is not in the pool: "Indigenous Navigator"**, listed under Lakeridge's patient-services menu alongside Palliative Care and Life After Cancer Treatment. Different role, different service line. Flagged.
  - ⚠ **This is a one-person service.** Ship it thin and say so: if Connie Spencer is away or moves on, there is no published alternate. Route through Central Connect as the fallback.
  - ⚠ **Per the Durham addendum, note what this row is NOT:** MSIFN services flow **by member-community** and live at `scugogfirstnation.com`. A DMHS outreach worker is a hospital service open to self-identified FNIM people; it is not the MSIFN service route and must not be presented as one.
- **Catchment, per municipality:** unstated beyond "Durham Region". No northern evidence; not recorded as region-wide-verified.
- **Dated facts:** none.

---

### D253 VON Durham Hospice Services
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **and the correction removes a restriction the finder added.**
- **Six tests:**
  1. Entity — **Victorian Order of Nurses for Canada, Ontario Branch – Durham Site**, **Charitable Number 119 284 453 RR0001**, published in the footer of every programme page I loaded. Org domain + CRA registration = two legs. PASS.
  2. URLs — `/programs-and-services/palliative-care-community-team-pcct/` **200, 31,884 b**; `/programs-and-services/palliative-care-services/` **200, 27,139 b**. Both read in full. PASS.
  3. Catchment — *"VON Durham Hospice Services serves **all of the residents of Durham Region** with respect and dignity."* PASS — see the correction.
  4. Population — *"available to support people diagnosed with **any progressive life-limiting illness** from time of initial diagnosis through bereavement"*; *"available to individuals facing life-limiting illness **as well as caregivers**"*. **No age gate anywhere.** PASS.
  5. Contact — **905-240-4522 · toll-free 1-877-668-9414 · fax 905-240-4533 · vondurhamsite@von.ca · 1615 Dundas Street East, Lang Tower West Building, Whitby, ON L1N 2L1.** PASS.
  6. Currency — ⚠ the **© 2019** footer is confirmed still stale; currency rests on live downloadable referral forms and the maintained programme pages. PASS, weakly.
- **What moved:**
  - ⚠⚠ **THE PCCT GEOGRAPHIC RESTRICTION IS NO LONGER ON THE PAGE, AND SHIPPING IT WOULD TELL A PICKERING FAMILY THEY ARE INELIGIBLE WHEN THEY ARE NOT.** The finder's block asserts, in its own words: *"the PCCT stream is NOT yet region-wide — the team 'is currently available in the Municipality of Clarington and the Townships of Brock, Scugog and Uxbridge, and is in the early stages of expanding into Oshawa and Whitby.' **A Pickering or Ajax family is outside PCCT entirely.**"* **I searched today's PCCT page for "currently available", "expanding", "Clarington", "Brock", "Scugog" and "Uxbridge": the only hit in the whole document is the land acknowledgement's "Mississaugas of Scugog Island First Nation."** The restriction sentence is gone; the page now carries only the parent statement that VON Durham serves all of Durham. **Do not ship the exclusion.** This is a correction to a correction — exactly the class the brief warns about.
  - ⚠ **A CAREGIVER PROGRAMME THE ROW DOES NOT NAME, and it is the most on-mission item on the VON site: "C.A.R.E. — Caregivers Achieving Resiliency and Empowerment."** Verbatim: *"a **bi-weekly, 6 session, closed** peer support group that details topics and coping strategies specific to the caregiver journey. This group is **facilitated by volunteers who have lived experience as a caregiver** to an individual with a life-limiting illness. **Groups occur 3 times a year, and are dependent on registration numbers.** Please note that our supports are **not intended to replace professional counseling services**."* Closed group, three intakes a year, contingent on numbers — a family needs all of that to plan.
  - **Day Hospice Group, new:** staff- and volunteer-run; social interaction, peer support, activities and educational workshops in a group setting; *"**Caregivers are welcome too**, should they want to accompany the individual they care for or find benefit in the sessions."*
  - **One-to-One Support, new:** volunteers *"matched to clients based on individual preferences, and where possible, **shared interests, cultures, language and faith**"*; the role may include *"companionship, legacy work, practical assistance and a safe space to communicate."*
  - **Quality signal, new:** *"Our volunteers are **thoroughly screened** and complete the **Hospice Palliative Care of Ontario** volunteer training program."*
  - **The PCCT team composition, new:** **Hospice Navigators are Registered Nurses**, who *"assist with **Advance Care Planning**"* and *"**advocate on behalf of** individuals living with life-limiting illness **and their caregivers**."* **Supportive Care Counsellor** — a registered professional providing *"advocacy, grief and bereavement supports, information and resources, counselling and referral services."*
  - Referral is by a **downloadable form on each programme page**.
- **Catchment, per municipality:** all eight, on the organisation's own single published statement, with **no per-stream carve-out published as of 22 August 2026**. Note the honest weakness: this is a region-wide claim with **no northern-township-specific evidence** — the finder's northern detail was attached to the very sentence that has been removed. Flag for re-check.
- **Dated facts:** the PCCT common referral form is filename-stamped **Aug 2024** — carry as "the current referral form is dated August 2024", not as an expiry.

---

### D262 Grandview Kids Preschool Outreach Program (POP)
- **VERDICT:** SHIP-WITH-CORRECTION — the finder's central insight is right and understated.
- **Six tests:**
  1. Entity — Grandview Kids, corroborated across its own site and the healthline record (D085). PASS.
  2. URLs — `grandviewkids.ca/services-programs/pre-school-outreach/` **200, 410,623 b**, full prose read. PASS.
  3. Catchment — *"Children attending a licensed child care program **in Durham region** a minimum of **two days per week**."* PASS.
  4. Population — *"Children who have a **developmental need identified by the child care provider**."* PASS.
  5. Contact — Grandview Kids, 1461 Harwood Ave N, Ajax, **905-728-1673**. Thin — no POP-specific line is published. Ledger it.
  6. Currency — live page; funding chain named. PASS.
- **What moved:**
  - ⚠ **THE FINDER SAID A PARENT CANNOT SELF-REFER. TRUE — AND THE DEEPER FACT IS THAT THE SERVICE IS NOT FOR THE CHILD.** Verbatim: *"The Preschool Outreach Program (POP) provides support to **early childhood educators** in licensed child care programs. Our goal is to assist **the child care provider** to help the child fully participate… Our multi-disciplinary clinical team can provide support from physiotherapy, occupational therapy, and speech-language pathology **based on issues expressed by the child care provider**."* And on assessment: *"This information is used by the clinician **to address the needs of the child care centre**."* **A parent expecting their child to receive OT/PT/SLP through POP will not get it. It is consultation to the room.** That belongs on the row in the plainest words available.
  - **THE FIVE-STAGE MODEL, entirely absent from the row:** **Intake** (the Resource Consultant completes an online questionnaire **with the child care provider AND parents/guardians**) → **Assessment** (parent/caregiver report, direct observation, standardized tools, and/or playing with the child) → **Consultation** (provider meets the clinician(s), action plan, *"modelling and coaching by the clinician"*) → **Education** (workshops for providers and other community agencies) → ⭐ **Service Transition** (*"Information is shared with relevant community partners to help plan the **transition out of child care into school**"*). The transition stage is a genuine hand-off point a family should know exists.
  - **The parent-side route confirmed verbatim** and it is real: the POP Service Navigator *"can help facilitate discussions regarding these services with daycare Resource Consultants **at the request of: Parents/Legal Guardians**, Grandview Kids staff, Other community agencies."* So a parent cannot refer, but can ask for the conversation to be opened.
  - **Funding chain, verbatim and new:** *"Grandview Kids is a **Special Needs Resourcing** agency. The Preschool Outreach Program is funded through the **Regional Municipality of Durham** by the **Ministry of Education** to support licensed child care programs to provide inclusive environments for all children."* Free.
  - **School-aged extension confirmed:** *"School-aged children receiving services from a Grandview Kids physiotherapist and/or occupational therapist **may** be eligible."* Note "may".
  - `already_carried` resolved: `grep -ic 'Preschool Outreach'` over both CSVs → **0. NEW.**
- **Catchment, per municipality:** any licensed child care programme in Durham Region — which does include Brock, Scugog and Uxbridge centres, since the gate is the centre's licence and the child's two-day attendance, not geography. Structural rather than evidenced; no northern centre is named.
- **Dated facts:** none.

---

### D267 Support Our Troops — National Child and Youth Disability Reimbursement Program
### D250 SOT National Child and Youth Disability Reimbursement Program
- **VERDICT (both):** SHIP-WITH-CORRECTION — ⚠ **and these two rows are the SAME PROGRAMME. Merge them; do not ship twice.**
- **Duplicate finding:** D267 (`15_pass2_thin_axes.md :: Support Our Troops — National Child and Youth Disability Reimbursement Program`) and D250 (`08_axes.md :: E2. SOT National Child and Youth Disability Reimbursement Program`) describe one programme at one URL with one set of windows and one set of caps. D250 carries the fuller exclusions list; D267 carries the URL-shape warning. **Fold D267 into D250** (or vice versa) and keep both halves. Per the brief's instruction to name the other id when a row looks like a duplicate: **D267 ≡ D250.**
- **Six tests:**
  1. Entity — **Support Our Troops**, the CAF's official charity, administered by **CFMWS**. Federal-adjacent, recognised. PASS.
  2. URLs — `supportourtroops.ca/Get-Support/Special-Needs-Grant` **200, 28,434 b**, redirecting to the `www.` host. ⚠ The finder's URL-shape warning is confirmed: **the path still says `Special-Needs-Grant` while the programme is named "National Child and Youth Disability Reimbursement Program"** — findable by neither name alone. PASS.
  3. Catchment — national; a Durham CAF family qualifies by **membership, not address**. All eight municipalities. PASS.
  4. Population — *"Currently serving **Regular and Reserve Force** CAF members with **dependent school-aged children with disabilities** who require accommodations to access their education… enrolled in an accredited elementary or secondary school **or following a homeschool program**. Additional populations will be considered on a **case-by-case basis**."* PASS.
  5. Contact — **education@cfmws.com**. PASS.
  6. Currency — **three future-dated FY2026-27 windows on the live page**. Strongest currency evidence in the batch. PASS.
- **What moved:** every figure, window and exclusion in both rows is confirmed **verbatim**. Two additions, one of which changes today's answer:
  - ⚠ **THE FORM IS NOT AVAILABLE RIGHT NOW.** Verbatim, on the live page today: *"The request for reimbursement form **will be available here in the next application window**."* Today is 2026-08-22, between windows. A family sent to this page today cannot download the form, let alone apply. Neither row says this.
  - **The payment mechanic, new:** *"Eligible submissions will receive a **separate form by email to provide banking information** required for reimbursement. **Non-eligible submissions will be notified of denial.** Please check your email for your application status. Submissions will be reviewed on a **case by case** basis."*
  - **Confirmed verbatim, both caps and the split:** up to **$2,500 per applicant per fiscal year** — **$1,500** assessments/therapies and **$1,000** equipment, each *"not already covered by insurance"*, **one request per category per child per fiscal year**.
  - **Confirmed verbatim, the exclusions:** *"**Camps, respite care, tutoring services**, life sustaining medical services, medical travel expenses · Warranties, repair/replacement packages, **cellular devices**, delivery/shipping fees, **accessories (such as cases, screen protectors and equipment covers)**, life sustaining medical equipment/prescriptions."*
  - **Confirmed, and this is why camps and tutoring are excluded:** the same site runs a separate **Summer Camps Program** (`camps@cfmws.com`) and a separate **Tutoring Program**. Say so — the exclusion is a routing instruction, not a refusal.
  - **Confirmed verbatim, the funding caveat:** *"entirely funded by charitable donations, submissions are accepted **only while funding is available**"*, *"until the maximum funding amount for the application window is reached, whichever comes first"*, and *"Submitting the reimbursement request form **does not guarantee funding**."* **Never answer this as an entitlement.**
- **Catchment, per municipality:** all eight; membership-based, so Brock and Oshawa are identical here. One of the few genuinely uniform rows in the batch.
- **Dated facts:** ⚠ all three windows, in **Eastern Time**: **Window 1 — 15 June 2026 06:00 to 3 July 2026 16:00 (CLOSED)** · **Window 2 — 15 October 2026 06:00 to 5 November 2026 16:00 (NOT YET OPEN — opens in ~8 weeks)** · **Window 3 — 15 February 2027 06:00 to 5 March 2027 16:00 (NOT YET OPEN)**. Receipts dated **any time in the fiscal year from 1 April 2026** are accepted, and assessment/therapy receipts may go in one window with equipment receipts in another. Phrasing that survives both windows: *"applications open in three windows a year; the next opens 15 October 2026 — keep your paid invoices from 1 April 2026 onward, because there is no pre-approval and the form only appears when a window opens."*

---

### D124 Izzy Salangsang Sibling Scholarship (Durham Down Syndrome Association)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — org domain `ddsa.ca` **plus a CRA charitable registration published in the site footer: 89144 4572 RR0001.** PASS.
  2. URLs — parent `https://www.ddsa.ca/` **200, 167,139 b**; child `https://www.ddsa.ca/get-involved/izzy-salangsang-sibilng-scholarship` **200, 163,219 b**, checked separately. The typo `sibilng` is in the real published URL — confirmed, do not "fix" it. PASS.
  3. Catchment — ⚠ **CORRECTION: no geographic restriction is published at all.** The register says *"region-wide (DDSA is Durham-wide)"*. The page's eligibility is exactly two lines and neither is geographic: *"Students currently enrolled in a college or university program. Must have a sibling with Down syndrome."* Ship it as: *DDSA is a Durham organisation, but the published eligibility has no residency requirement* — that is broader than the row claims, and under-claiming a scholarship costs a family money.
  4. Population — ⚠ **read who this serves: the SIBLING, not the person with Down syndrome.** *"Each year, two scholarships are awarded to **siblings of individuals with Down syndrome** who are pursuing post-secondary education."* In-population as a family-facing benefit; the care receiver is not the applicant.
  5. Contact — `info@ddsa.ca`; P.O. Box 231, Whitby, Ontario L1N 5S1. **No phone published anywhere on the site.** Thin; ledger it.
  6. Currency — *"The DDSA is now accepting applications for the **2026** Izzy Salangsang Sibling Scholarship."* ⚠ see below. PASS, with a caveat.
- **What moved:**
  - ⚠ **THE PAGE CONTRADICTS ITSELF AND THE CONTRADICTION WOULD COST A FAMILY THE APPLICATION.** It says *"**Deadline: May 15**"* and, in two separate blocks, *"The DDSA is **now accepting applications** for the 2026 Izzy Salangsang Sibling Scholarship."* Today is **22 August 2026 — the 15 May deadline passed three months ago**, yet the page still reads as open. Both sides quoted. The phrasing that survives: *"Applications close **15 May** each year. The page still says 'now accepting' after the deadline, so treat 15 May as the operative date and apply for the 2027 round."*
  - ⚠ **CURRENCY CAVEAT — parts of this page are unedited template boilerplate.** The live page serves, verbatim, *"Page Title / This is a Paragraph. Click on 'Edit Text' or double click on the text box to start editing the content…"* and, beside a photo captioned "Meet Elory", the placeholder *"My name is Alexa Young."* The scholarship content itself is specific and real; the page around it is partly unmaintained, which is a reason to trust the "now accepting" line less, not more.
  - **Amount confirmed verbatim, with the floor:** *"We are awarding **two $500 scholarships**"* and *"the scholarships will **never be below the $500** per recipient, the more money raised… the more that will be evenly distributed amongst the winners."*
  - **Background, new and worth carrying for a family deciding whether to apply:** the scholarship was created in memory of Izzy Salangsang, with his family's blessing, to recognise the role siblings play.
  - `already_carried`: `grep -i 'Izzy'` and 'DDSA' over both CSVs → **0. NEW.** The 12 "Down Syndrome" hits in the repo are unrelated rows; DDSA itself is not carried by name.
- **Catchment, per municipality:** all eight, and beyond — the published eligibility imposes no residency test. Uniform across Brock and Ajax alike.
- **Dated facts:** deadline **15 May**, annually; the 2026 round has closed.

---

### D143 Autism Home Base (Durham)
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **and the region-wide claim is the Durham addendum's dominant failure mode, caught.**
- **Six tests:**
  1. Entity — own domain plus two independent school-board listings (DDSB Life Beyond High School page, which I loaded today at **200, 259,989 b**, and DCDSB Pathways). Charity, family-led. PASS.
  2. URLs — `autismhomebase.com/` **200, 38,557 b** · `/membership-terms/` **200, 29,801 b** · `/explore-programs/` **200, 33,857 b**. ⚠ **`/become-a-member` — 404, a 28,780-byte one titled "Page not found – Autism Home Base". And this is NOT a guessed path: it is `href="/become-a-member"` in the site's own top navigation, on every page.** The finder recorded it as a guess; it is a live broken link in the organisation's own menu, which is a worse and more useful finding. PASS with the defect recorded.
  3. Catchment — ⚠ **CORRECTED, see below.**
  4. Population — *"A social hub for **Autistic adults** and the people who love them"*; *"**Participants must be 18 years of age or older**."* In-population 18–65. PASS.
  5. Contact — ⚠ **the row carries no address at all. The site publishes two, with separate landlines:** **The HUB & Admin Office — 132 Church Street, 2nd Floor, Bowmanville, ON L1C 1T5, landline 905-419-7900** · **The Studio (Kitchen & Low Sensory Meeting Spaces) — 23 Scugog St., Bowmanville, ON L1C 3H7, landline 905-556-2871** · **Admin 289-278-3489** (which corroborates the number the finder took from the DDSB guide, now first-party). PASS.
  6. Currency — live members' area on MindBody (`clients.mindbodyonline.com`, studio id 5741076), a published events slate, and a DDSB-hosted Impact Report. PASS.
- **What moved:**
  - ⚠⚠ **"ACTIVITIES AT VENUES ACROSS DURHAM REGION" HAS NO NORTHERN EVIDENCE. I enumerated the programme page and every named venue is on the lakeshore:** *"**Drop-In** program at the Hub in **Bowmanville**… Open **weekdays 10 am – 4 pm**"* · *"Games, Gym & Swim – Thursdays (**Ajax**)… at the **Ajax Rec Centre**"* · *"Gym & Swim – Wednesdays (**Newcastle**)"* · *"5-Pin Bowling – Bi-weekly Fridays (**Newcastle**)"* · *"Boxing – Fridays"* · *"Indies – 1st Tuesdays, **Throughout Durham Region**"*. **Bowmanville and Newcastle are Clarington; Ajax is Ajax. Nothing in Brock, Scugog or Uxbridge.** The only region-wide phrase attaches to a monthly self-advocate meetup. **Ship the venue list, not the region claim.** (The two "Scugog" strings on the site are the Studio's street address, 23 Scugog St in Bowmanville — not the Township. That is precisely the trap the addendum describes.)
  - ⚠ **THE DROP-IN IS THE BIGGEST OMISSION.** *"Our Drop-In program at the Hub in Bowmanville offers a safe, judgement free gathering space where member families can relax, connect and make your own fun. Enjoy puzzles, board games, self-serve kitchen and Zen Den. **Open weekdays 10 am – 4 pm.**"* Five days a week, and the row does not mention it exists.
  - **The finder's headline exclusion is CONFIRMED VERBATIM and it stands:** *"**All members who require communication, behavioural or navigational support must be accompanied by a family caregiver/guardian who is 18 years of age or older and who will participate in the activity.** In the event that a family caregiver is unavailable, paid caregivers may attend as support **no more than 10% of sessions**."* **This is not respite.** Keep that sentence on the row in those words.
  - **The give-back obligation is CONFIRMED VERBATIM and is a condition, not an invitation:** *"Without whole family involvement our low annual fee would not be sustainable. Autism Home Base receives **no core funding**… **Each family will be asked to contribute volunteer hours and support fundraising efforts** through contribution of time and/or by making a tax deductible donation."*
  - **New terms the row does not carry:** *"Memberships are **not refundable or transferable**. Autism Home Base (AHB) reserves the right to **suspend, refuse or revoke a membership without reimbursement** if terms of agreement are broken."* And it is a membership corporation: *"Members are entitled to receive notice of meetings… Each family membership shall be entitled to **one vote**."* And *"The primary member and their family members are included under **one family membership**."*
  - ⚠ **THE FEE AMOUNT IS STILL NOT PUBLISHED ANYWHERE ON THE SITE — I re-checked the membership-terms page and the front page.** The terms say only *"an annual fee per family which **renews each December**"*, payable by cash, cheque or e-transfer. **The $100 figure exists on ONE source — a DDSB partner blurb — and must not ship as a current price.** → **phone_ledger.md**: confirm the current annual family fee with AHB Admin, 289-278-3489.
  - **Corroboration note:** the DDSB Life Beyond High School page I loaded today independently lists Autism Home Base with an Impact Report link, alongside Abilities Centre and Autism Ontario Durham Region Chapter — so this is genuinely multi-source, not one witness twice.
- **Catchment, per municipality:** **Clarington (Bowmanville hub + studio, Newcastle programmes) and Ajax (Ajax Rec Centre)** are evidenced. Oshawa, Whitby, Pickering — plausible travel, not evidenced. **Brock, Scugog, Uxbridge — no evidence, and the row must not imply coverage.**
- **Dated facts:** the membership year **renews each December** — an operating cadence, safe in both windows.

---

### D037 Brock Township Public Library — Outreach Library Services
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — a municipal library board. Governmental. PASS.
  2. URLs — `https://brocklibraries.ca/services/` **200, 87,332 b**. ⚠ The finder's domain warning is confirmed and important: the correct domain is **`brocklibraries.ca` (plural)**; `brocklibrary.ca` does not resolve. PASS.
  3. Catchment — *"residents of **Brock Township**"*; three branches. **First-party northern-township evidence.** PASS.
  4. Population — *"residents of Brock Township who for reasons of **restricted mobility, physical or visual disability, or long-term illness**, are unable to visit or use regular library facilities."* PASS.
  5. Contact — ⚠ **branch-level only:** *"Please discuss your specific requirements with your **local branch staff**."* No central number, no form, no named coordinator. Thin — ledger it.
  6. Currency — current branch hours published on the same page; a Strategic Plan 2023–2027 page on the site. PASS.
- **What moved:**
  - ⚠ **CORRECTION — ASSISTIVE TECHNOLOGY IS NOT THE SAME AT EVERY BRANCH, and the row says it is.** The finder's summary reads *"equips **all three branches** with assistive-technology workstations."* The page's own sentence: *"The **Beaverton and Sunderland** Branches have an assistive technology computer with **high contrast/large key keyboards and ergonomic mice**. The **Timothy Findley Branch** has an assistive technology computer with a **touch-screen monitor, multi-sized mice, and assistive software, i.e. ZoomText, System Access, and Read & Write Gold**."* A person who needs screen-reading or text-to-speech software must go to **one specific branch**. Flattening that is the difference between a wasted trip and a working one.
  - ⚠ **CORRECTION — the finder's branch mapping is refuted by that same sentence.** The register says *"Three branches: **Beaverton, Cannington and Timothy Findley (Sunderland)**."* But the page contrasts "the Beaverton **and Sunderland** Branches" against "the **Timothy Findley** Branch" — so **Timothy Findley cannot be Sunderland**. The page publishes hours for **Beaverton, Cannington and Sunderland**, so Timothy Findley is most likely the **Cannington** branch under a second name. I am flagging this rather than asserting it: the page names the branch four ways and never maps them. **Confirm branch identity before shipping the assistive-tech split.**
  - **Reciprocal borrowing confirmed verbatim, with the condition the row omits:** *"BTPL grants reciprocal borrowing privileges to residents of the **Region of Durham, City of Kawartha Lakes, Township of Ramara, Georgina Island First Nations Public Library and the Town of Georgina**. **A current library card (in good-standing) from one of these systems is required** to confirm eligibility."*
  - **Two more free services, new and disability-relevant:** *"Get **free, one-on-one, basic tech help** with computers, social media, smart devices, eReaders and OverDrive/Libby. **Sessions are 30 minutes long.** Contact your local branch to book an appointment."* And large-print: *"**All branches** have a collection of fiction and non-fiction items in a **larger font size (> 16 pts.)**."*
  - **Free homework help** provided by staff.
  - The "Servicies" typo is confirmed as published. Quote the meaning, not the spelling.
- **Catchment, per municipality:** **Brock only** — Beaverton, Cannington and Sunderland. This row is northern-township evidence in its own right, not a region-wide claim.
- **Dated facts:** none.

---

### D153 DDSB Transition Coordinators (Inclusive Student Services)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Durham District School Board, a public school board. Governmental. PASS.
  2. URLs — `ddsb.ca/about-ddsb/inclusive-student-services/life-beyond-high-school-transition-supports/` **200, 259,989 b**. PASS.
  3. Catchment — all eight; DDSB is the region's public English board. Structural, and genuinely uniform. PASS.
  4. Population — *"provide opportunities that assist in the growth and development for **students with disabilities**"*; the role runs **Individual Education Plans** and **Integrated Transition Planning**. PASS.
  5. Contact — ⚠ **the internal inconsistency the finder flagged is confirmed still live:** the prose says *"**Sade Gbalajobi and Braden Sherwood** work with the Inclusive Student Services team as Transition Coordinators"* while the contact block publishes **three**: **Sade Gbalajobi** `Folashade.gbalajobi@ddsb.ca` **905-706-5210** · **Ashley Romano** `Ashley.romano@ddsb.ca` **905-391-0153** · **Braden Sherwood** `Braden.Sherwood@ddsb.ca` **905-391-0702**. Take the contact block, as the finder advised. PASS.
  6. Currency — the page links a **2025**-stamped "Life Beyond High School Transition Planning" PDF. PASS.
- **What moved:** the role description held verbatim. The movement is that **the row treats this page as a staff contact and it is actually a structured community guide**, which is a much larger asset.
  - **The page is organised into seven named resource sections, each listing agencies with contacts:** *Community and Recreation Supports · Developmental Supports · Educational Supports · Employment Services · Housing Related Supports · Health Supports · Financial Supports*, plus a **"Life Beyond High School Community Guide"**. Named on it and independently useful: **Abilities Centre** (contact Mariam Maskell), **Autism Home Base** with its Impact Report, **Autism Ontario — Durham Region Chapter**, **ConnectABILITY**, and a Service Navigation block.
  - ⚠ **THE DSO NUMBER IS PUBLISHED HERE, which is a third independent witness for D201:** *"To access services for adults, please register with **Developmental Services Ontario (DSO) at 1-855-277-2121**; for children services contact the office at **905-576-3261 x 108**."* Also **905-953-0796 / 1-855-277-2121** and **TTY 1.877.215.9530**.
  - ⚠ **TWO PROGRAMMES NAMED ON THE PAGE THAT THE POOL SHOULD HAVE, with their age gates:** *"The **School Health Support Services** program can provide services to students **up to 21 years of age** to assist with **medical and/or rehabilitation needs that are beyond the range and responsibilities of school staff**. The **Children's In-Home Services** program provides medical and/or rehabilitation services to children/youth **up to 18 years of age**."* Two different ceilings, 21 and 18, on two adjacent programmes — exactly the kind of distinction a family gets wrong. Flagged to the orchestrator.
  - **The transition mechanism, fuller than the row:** *"They also support school teams in developing transition plans through **Integrated Transition Planning**. The plan will link school teams, families, and community partners together to develop **long term coordinated plans**… These conversations **should begin early**."*
  - `already_carried`: no DDSB body of any kind in `data/` — confirmed by grep. **NEW.**
- **Catchment, per municipality:** all eight, uniformly — DDSB schools exist in Brock, Scugog and Uxbridge, and the coordinators are board-wide staff reached by direct email and mobile. One of the few rows in this batch where "region-wide" needs no qualification.
- **Dated facts:** the linked planning guide is **2025**-stamped. Carry as "the board's 2025 transition planning guide", not as current-year.

---

### D025 Think Ahead (Grandview Kids + Durham fire services, delivered by Oshawa Fire Services)
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **the catchment claim is the failure mode this area was warned about.**
- **Six tests:**
  1. Entity — created by **Grandview Kids**, delivered by **Oshawa Fire Services**; both corroborated (Grandview independently at D085; Oshawa on its own municipal domain). PASS.
  2. URLs — `oshawa.ca/living-here/fire-services/fire-prevention-and-safety/people-with-disabilities/` **200, 24,081 b**; the Clarington cross-reference on `clarington.net/community-and-people/accessibility/` **200** — I confirmed "Think Ahead Program" appears on the Clarington accessibility page today. PASS.
  3. Catchment — ⚠ **CORRECTED, see below.**
  4. Population — *"community members **caring for children or youth with special needs**"*. Explicitly caregiver-facing. PASS.
  5. Contact — *"**Contact us** to schedule a home visit with **Oshawa firefighters**"* → Service Oshawa **905-436-3311**. ⚠ The label matters: this is Oshawa's general municipal line, not a Think Ahead line, and there is no programme-specific number published. Ledger it.
  6. Currency — live municipal page. No date. WEAK.
- **What moved:**
  - ⚠⚠ **"THE PROGRAMME ITSELF IS REGIONAL" IS NOT EVIDENCED, AND THERE IS ONE BOOKABLE DOOR.** The register says *"Oshawa (Oshawa Fire Services) — and referenced by Clarington; **the programme itself is regional**."* What the sources actually support: Oshawa's page says it was *"Created by Grandview Kids and **made possible by fire departments in Durham Region**"* — a sponsorship statement — and the only booking instruction on either page is *"schedule a home visit with **Oshawa firefighters**."* Clarington lists it as a resource **without publishing its own route**. **I found no evidence of a Brock, Scugog or Uxbridge fire-department route, and no evidence against one.** Ship it as: *an Oshawa Fire Services home visit, with Clarington listing it as a resource; families elsewhere in Durham — and especially in the northern townships — should ask their own fire department whether they participate.* Do not launder a sponsorship line into region-wide availability.
  - ⚠ **THE MOST VALUABLE SENTENCE ON THE PAGE IS MISSING FROM THE ROW, and it is what makes this the closest thing Durham has to a vulnerable-person registry:** *"During the visit, **local firefighters learn about the child's specific needs to plan for the most effective response in the event of an emergency**. In addition to sharing life safety information participating firefighters will develop a better understanding of the individual needs of each family and the **importance of assistive devices in an emergency, such as mobility aids, prosthetics, communication devices and service dogs**."* The value is not the fire-safety talk; it is that the responders learn the child before the emergency.
  - **What the visit covers, new:** home escape planning · fire education and prevention · fire safety and emergency planning · **smoke and carbon monoxide alarm checks**.
  - **Framing, new:** *"an opportunity for Oshawa firefighters and families to meet in a **low-stress environment**"* — for a family whose child finds uniforms or sirens frightening, that is the selling point.
- **Catchment, per municipality:** **Oshawa** evidenced with a bookable route · **Clarington** listed as a resource, route unpublished · **Ajax, Pickering, Whitby, Brock, Scugog, Uxbridge — no evidence found either way.**
- **Dated facts:** none. No date on either page — this is the weakest currency leg in the batch and should be re-checked on the next pass.

---

### D027 Oshawa Public Libraries — Visiting Library Services (VLS)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity — Oshawa Public Libraries, a municipal library board. Governmental. PASS.
  2. URLs — ⚠ `oshawalibrary.ca/visiting-library-services/` **redirects (200) to `oshawalibrary.ca/vls/`, 300,146 b.** Store `/vls/` as canonical and keep the long form as an alias — the finder listed both, which is right. PASS.
  3. Catchment — Oshawa. PASS.
  4. Population — *"customers in their homes or long-term care centres or retirement residences who have **no other access to the Library**"*. The gate is inability to get to a branch, not diagnosis — a hook by function. PASS.
  5. Contact — **(905) 579-6111 ext. 5267**; online application form; printable PDF droppable at any branch or mailed to **Oshawa Public Libraries, Attn: Visiting Library Services, 65 Debwewin Miikan (formerly Bagot Street), Oshawa, ON L1H 1N2**. PASS.
  6. Currency — live page with an embedded live application form. PASS.
- **What moved:**
  - ⚠ **"Eligibility criteria do apply" — and they are NOT published.** Verbatim: *"**Eligibility criteria do apply.** For more information, call (905) 579-6111 ext. 5267."* The row reads as though the service description is the eligibility. It is not; there is an unpublished screen. Say so, and route to the extension. → **phone_ledger.md**: what are the VLS eligibility criteria?
  - **How it actually works, new:** *"Let us know what you like to read or listen to, and **we will put together a different selection each month**."* Monthly, curated — not an on-demand request service.
  - ⚠ **A PROXY OPTION THE ROW DOES NOT MENTION, and it widens who can use this:** *"**You can designate family members or friends to pick up and return your books, too.**"* A caregiver can collect on the care receiver's behalf.
  - Address form confirmed: **65 Debwewin Miikan (formerly Bagot Street)**.
- **Catchment, per municipality:** Oshawa only. Siblings already carried in the repo for Brampton and Barrie make this a consistent row shape; **no Durham-wide claim is made or implied.**
- **Dated facts:** none.

---

### D141 Dental Clinic — Durham College
- **VERDICT:** REJECT as a Layer 1 row — **retain as routing knowledge.** The finder classified it as a LEAD and that classification is correct; I am ratifying it, not overturning it.
- **Six tests:**
  1. Entity — Durham College, a public college. Governmental. PASS.
  2. URLs — `durhamcollege.ca/student-life/health-and-wellness/dental-clinic` is **200 but nav-only**; the body loads through the WP REST route `wp-json/wp/v2/pages?slug=dental-clinic` (**200, 29,193 b**), which I used. PASS.
  3. Catchment — Oshawa campus, open to the public; no residency test. PASS.
  4. Population — ⚠ **FAILS.** There is no disability stream, no ODSP provision, no support-person clause, no accommodation statement. Per the repo's disability-relevance inclusion rule, a generic low-cost public service is **routing knowledge, not a row**. This is the test that decides the verdict.
  5. Contact — via the college; online payment only, **cash not accepted**. Adequate.
  6. Currency — ⭐ **REST `modified: 2026-08-20T13:11:04` — two days ago. The freshest artifact in the entire batch.** PASS.
- **What moved:** every fee and exclusion the finder recorded is confirmed **verbatim**. Two additions change how usable it is:
  - ⚠ **YOU CANNOT BOOK. YOU REGISTER AND WAIT TO BE CALLED.** Verbatim: *"Please be advised that **a student from the Dental Hygiene program will be reaching out to schedule your appointment**. **Due to the high volume of registrations, it may take some time before you receive correspondence.**"*
  - ⚠ **IT IS TERM-BOUND:** *"Appointments will be offered **from September to December**"* — Tue 8:30/1:30 · Wed and Thu 8:30/1:30/5:30 · closed Mon, Fri, Sat, Sun. Outside the academic term there is no service.
  - **Confirmed verbatim, and this is the disability-relevant fact worth keeping even though the row is rejected:** *"The majority of clients will require **3-5 appointments** on average to complete care and **all appointments will be 2.5 hours in length**."* For someone with a developmental disability, chronic pain or a sensory condition, a mandatory 2.5-hour chair time repeated three to five times is the decisive fact — and it is buried in the second paragraph.
  - **Confirmed verbatim:** *"**Walk-in visits and emergency cases are not accommodated**… we **do not provide restorative dental services or oral surgery**"*; no extractions, no fillings.
  - Fees confirmed: **$40 adults 17+ · $25 ages 13–16 · $15 ages 5–12 · $20 sports mouthguard · $45 whitening trays / $25 refills · $10 Dental Assisting clinical services.** Free parking in the **Commencement Lot** with ticket validation — explicitly **not** the Pay and Park lot.
  - New: a **wellness screening** is required before and on arrival; reschedule if unwell.
- **If REJECT — the evidence, not the impression:** the source's own eligibility prose is *"affordable dental cleanings **to the public**"* with a general fee schedule by age band and no disability provision of any kind. Test 4 asks whether the source's own eligibility prose shows it serves our population *as* that population; it does not. That is the evidence. It remains a real, current, cheap service and belongs in routing knowledge with the 2.5-hour and 3–5-visit facts attached, because those are what a caregiver needs to decide.
- **Catchment, per municipality:** Oshawa campus; open to anyone who can travel there. **A Brock or Beaverton family faces a ~70-minute drive, three to five times, for a 2.5-hour appointment** — which is why the travel facts matter more than the fee.
- **Dated facts:** the September–December appointment grid; re-read each term.

---

### D218 DRT Guest Services at Pickering City Centre — permanent closure
- **VERDICT:** SHIP-WITH-CORRECTION — the closure is solid; the row's headline claim about the counter network is not.
- **Six tests:**
  1. Entity — Durham Region Transit, a Regional service. Governmental. PASS.
  2. URLs — `durhamregiontransit.com/news/posts/guest-services-at-pickering-city-centre-permanently-closed-on-january-1-2026/` **200, 13,264 b**, real body. PASS.
  3. Catchment — Pickering, with region-wide consequences for anyone who used that counter. PASS.
  4. Population — an accessibility/access fact rather than a disability programme: it removes an in-person fare counter, which matters most to people who cannot or do not transact online. Records an ABSENCE. PASS as an absence record.
  5. Contact — ⚠ **the replacement route is published and the row does not carry it:** *"Customers who require in-person support can visit the **Durham Region Transit (DRT) Customer Service Desk at 110 Westney Road South in Ajax**."* Plus **311 (within Regional limits) · 1-866-247-0055 · TTY 1-866-247-0055**. PASS.
  6. Currency — the news post is dated **19 December 2025** and announces an effective date of **1 January 2026**. Dated first-party. PASS.
- **What moved:**
  - ⚠ **I COULD NOT VERIFY THE ROW'S HEADLINE CLAIM.** The provenance heading asserts the closure *"shrank the ODSP/OW fare-product counter network from **five to four**."* The DRT notice says nothing about ODSP or OW fare products, and the `Where to Buy` page I loaded (**200, 15,357 b**) renders its vendor list client-side and named **no** counters in the served HTML — the only in-person DRT location it publishes is the Ajax Customer Service Desk. **Both sides: the finder asserts a five-counter network; the sources I loaded evidence one DRT service desk and no ODSP/OW counter list. Do not ship "five to four."** Record the closure and the Ajax replacement; leave the network count open.
  - **The reason, verbatim, which forecloses "will it reopen?":** *"This change follows the **mall's direction to discontinue Guest Services** due to operational updates, and there are **no plans to reopen** Guest Services."* The closure is the mall's decision, not DRT's — so lobbying DRT will not bring it back.
  - **Ajax desk hours, new:** Customer Service Desk **Tue–Thu 08:00–18:00, Fri–Mon 08:00–16:00**; call centre **Mon–Fri 07:00–18:00, Sat–Sun 08:00–16:30**. Located **just south of the Ajax GO Station**. Mailing address 110 Westney Road South, Ajax L1S 2C8.
- **Catchment, per municipality:** the closure hits **Pickering**; the replacement is in **Ajax**. For a northern-township rider the practical position is unchanged and already poor — the nearest in-person DRT desk from Beaverton is Ajax, roughly an hour away. Say that.
- **Dated facts:** ⚠ **closed permanently on 1 January 2026 — this has already happened**, announced 19 December 2025. Phrasing: *"the Pickering City Centre Guest Services counter closed permanently on 1 January 2026 and will not reopen; in-person DRT support is now at 110 Westney Road South, Ajax."* Correct in both windows.

---

### D145 Nova's Ark
- **VERDICT:** SHIP-WITH-CORRECTION — the FAQ page answers almost everything the row left open, including the money.
- **Six tests:**
  1. Entity — **Registered Charity #85916 1176 RR0001**, printed in the header of every page of its own site; plus two independent school-board listings (DDSB transition page, DCDSB Pathways). Domain + CRA registration + two board listings. PASS.
  2. URLs — `novasark.ca/` **200, 17,373 b** · `/programs/` **200, 13,828 b** · `/support/faq/` **200** (note: `/faq/` redirects to `/support/faq/`). PASS.
  3. Catchment — ⚠ **not stated by the organisation.** The DDSB Event Guide places it in *"rural Whitby"*. The org's land acknowledgement names the Mississaugas of Scugog Island First Nation — **which is a treaty statement, not a location**, exactly as the finder said and as the addendum warns. Catchment stays: **Whitby (board-placed), unconfirmed by the org.**
  4. Population — *"individualized, strength-based programming for **individuals of all ages and abilities**"*; and see the age answer below. PASS.
  5. Contact — **905.706.1009**, `novasark@sympatico.ca`. ⚠ **The absence of an address is a POLICY, not a data gap** — see below. PASS.
  6. Currency — live site; charity number displayed; the **Summer Program "runs in conjunction with the Durham District School Board's summer break"**, an active cadence. The finder's "no date captured, currency MEDIUM" is improved but still has no hard date stamp. PASS, medium.
- **What moved:** the finder rated this **medium** and left ages, fees and address open. The organisation's own FAQ closes all three.
  - ⚠⚠ **HOW IT IS PAID FOR — the biggest single omission in this row, verbatim:** *"Many of our friends have various types of funding options to help pay for programming. This can include **Ontario Autism Program (OAP), Passport/Canopy Funding, Special Services at Home, Core Funding, Dual Diagnosis and Private Insurance**. Programming may also be paid through **personal funds**."* That maps Nova's Ark directly onto funding programmes the repo already carries — **Passport, SSAH, OAP** — and makes it a fund-spend destination, not just a provider.
  - ⚠ **OAP-FUNDED AND NON-FUNDED ARE DIFFERENT SERVICES, verbatim:** *"The Ontario Autism Funding Program (OAP) is managed by our **Registered Clinical Professionals**, who provide personalized one-on-one therapy that requires extensive documentation. In contrast, our **Non-Funded participants do not require the registered therapeutic counselling**… Participants will be accessing **Non-Registered Clinical Professionals** which will provide support in one-to-one or small-group settings."* A family paying privately gets a different staffing tier from a family using OAP. Nobody would guess that.
  - **AGES, now first-party:** *"You can be as young as **three** to join our programs at Nova's Ark! **There is no maximum age** for our programs. The age of the participant will influence the goal for their programming."*
  - ⚠ **THE MISSING ADDRESS IS DELIBERATE, verbatim:** *"Since we are **not open to the public, we do not post our address**. If you are looking for our address to attend a program, you can contact us at 905-706-1009."* And: *"Due to our unique programming for our pre-booked participants, we are **not open to the public**… **we are not a zoo**."* Record it as policy so nobody re-opens it as a gap.
  - **NO DIAGNOSIS REQUIRED, verbatim:** *"Is it okay that my child doesn't have a diagnosis? **Yes! We are inclusive of all.**"*
  - **Visits require an appointment**, even for prospective volunteers.
  - **Programmes confirmed:** *"Out of the Box"* — *"**weekday** programming designed for people of all ages and abilities who require a unique and personalized learning environment"*; **Summer Program** — structured freedom, therapy animals, outdoor activities, *"in conjunction with the DDSB summer break."* Plus internships/placements with *"over 10 Universities and Colleges across Ontario."*
- **Catchment, per municipality:** **Whitby (rural)**, per the DDSB guide only. The organisation publishes no catchment and no address. For a northern family the practical question is drive time to an address they cannot see until they phone — say that plainly.
- **Dated facts:** none dated; the summer programme tracks the DDSB calendar, which is a durable cadence rather than a date.

---

### D147 Karis Disability Services (Durham)
- **VERDICT:** EDIT `loc_karis` — ⚠ **NOT a new row. The register's "0 hits. NEW" is wrong.**
- **Six tests:**
  1. Entity — `karis.org` **200, 31,877 b**; province-wide charity, formerly Christian Horizons; already carried in the repo. PASS.
  2. URLs — ⚠ the finder's dead ends are confirmed: **`karis.org/locations/` 404, `karis.org/sitemap.xml` 404, `/wp-sitemap.xml` 404.** But the working enumeration path exists: **`https://karis.org/find-services/community` (200, 45,817 b)** and `/our-services` (200, 45,160 b), both without trailing slashes. PASS.
  3. Catchment — ⚠ **the finder recorded the Durham footprint as "Open." It is closed, first-party.** karis.org's own contact directory publishes, verbatim: *"**Cobourg, Port Hope, Lindsay, Durham & Peterborough — Central East District** · Central East District Office · **685 The Queensway, Peterborough, ON K9J 7J6** · **705-741-1977** · **cedo@karis.org**."* PASS.
  4. Population — *"**Eligibility: Open to people aged 18+ with a developmental disability**"*, verbatim from the community-supports listing. PASS.
  5. Contact — ⚠ **the register flagged "705-741-1977 · cedo@karis.org (a Peterborough number for a Durham service — flag for the verifier)". Verified: that is BY DESIGN, not an error.** Karis organises by **district**, not by location; Durham sits inside the Central East district and its office is in Peterborough. There is no Durham office and no Durham location page — which is why the finder could not find one. **The number is correct; the concern is resolved.** PASS.
  6. Currency — live site with a current programme catalogue and MyCommunityHub registration. PASS.
- **What moved:**
  - ⚠⚠ **THE `already_carried` FIELD IS WRONG, AND ACTING ON IT WOULD HAVE CREATED A DUPLICATE.** The register says *"`grep -Ei 'Karis Disability|karis.org|Christian Horizons'` → **0 hits. NEW.**"* My grep of the same files returns **`loc_karis` in `data/local_resources.csv`** — name "Karis Disability Services", short name "Karis (formerly Christian Horizons)", `overview_url` `https://karis.org/`, `last_verified_date` 2026-08-20, confidence high. **The row exists and is already good.** Worse, `loc_karis`'s own notes **already quote the Durham district line**: *"Central East 'Cobourg, Port Hope, Lindsay, **Durham** & Peterborough'."*
  - **THE EDIT:** `loc_karis.serves_municipalities` currently runs *Barrie|Orillia|Hamilton|Toronto|Vaughan|…|Caledon* and contains **no Durham municipality**. Append **Ajax|Brock|Clarington|Oshawa|Pickering|Scugog|Uxbridge|Whitby**. Do not author a second Karis row — duplicate authoring against an already-correct row is a measured defect in this pool.
  - **Completions for the existing row, new from the live page:** *"**Support Ratios: 1:1 and 1:5**, depending on the activity"* · *"**Person-Directed Planning**: Supports are tailored to each person's strengths, goals, and preferences"* · *"**Flexible Participation**: If a different support ratio is needed for a specific event, this will be communicated during registration"* · **MyCommunityHub** is the registration service and is *"For **Ontario residents only**."*
  - The DDSB Event Guide's *"faith-based developmental service provider in Durham"* placement under **Whitby** is a board's shorthand; the organisation itself places Durham in Central East with no Whitby office. Prefer the organisation's own structure.
- **Catchment, per municipality:** all eight, as part of the Central East district, **served from Peterborough**. There is no Durham address, so the honest statement for a Brock family is the same as for an Ajax family: you reach Karis at the Peterborough district office, 705-741-1977. That is a genuinely uniform region-wide claim.
- **Dated facts:** none.

---

### D256 Columbus Community United Church — food delivery
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **the route in the row is wrong, and the phone number is wrong.**
- **Six tests:**
  1. Entity — the church's own domain `columbusunitedchurch.ca` (**200**) plus the food-network agency registry record the finder used. Two backends. PASS.
  2. URLs — the finder ran **no own-site leg**; I ran it in full. Home **200**; `/groups/` **200, 38,550 b**; and I enumerated the whole site via `wp-json/wp/v2/pages` (**200**) — **14 pages, and not one is about food, a food bank or delivery.** The programme is described only inside the **Groups** page. PASS with that recorded.
  3. Catchment — *"To serve the **City of Oshawa**"* per the registry; the church is at **3285 Simcoe St N, Oshawa, ON L1H 0S1**. PASS.
  4. Population — the hook is by **function, not diagnosis** — inability to reach a food bank. The finder flagged this correctly and I confirm it: **no disability language appears on either source.** In-population by consequence. PASS, thin.
  5. Contact — ⚠ **CORRECTION, both sides quoted.** The register carries **289-385-1462** from the agency registry. **The church's own site publishes `(905) 655-8852` and `info@columbusunitedchurch.ca`, and the 289 number appears nowhere on the church's site.** Office hours, published: **Monday CLOSED · Tuesday CLOSED · Wednesday–Friday 7:30–3:30.** PASS after correction.
  6. Currency — ⭐ excellent: the church's home page carries *"Weekly Devotion, **August 19th, 2026**"* and *"Sunday, **August 16th, 2026**"*, and the Groups page was modified **2026-04-05**. Far stronger than the registry's May-2025 stamp. PASS.
- **What moved:**
  - ⚠⚠ **YOU CANNOT SELF-REFER, AND THE ROW IMPLIES YOU CAN.** The church's own words: *"Columbus Community United Church's most active group is the **Outreach group**. These volunteers **receive and sort food deliveries and then deliver the food to those in need**. We are very blessed to be affiliated with **Feed The Need, Simcoe Hall Settlement House, and Cobs Bread** who count on us to provide nourishment to **clients on THEIR lists**."* **The church delivers to lists held by its partner agencies.** A family gets on the route by going to **Feed The Need Durham** or **Simcoe Hall Settlement House**, not by calling the church. That is the whole navigational content of this row and it was inverted.
  - ⚠ **READ THE LABEL ON THE NUMBER.** The one call-to-action on the page is *"Please call our office **if you are interested in helping out** those less fortunate; 905-655-8852."* **That is a volunteer-recruitment line, not an intake line.** There is **no published route for a family to request delivery.** Ship that honestly rather than publishing an office number as intake — this is exactly the patient-relations-line failure the brief describes.
  - ⚠ **SCHEDULE CONFLICT, both sides quoted.** The registry says *"Deliveries on **Tuesday, Thursday and Saturday**."* The church's own published office hours are **closed Monday and Tuesday**, open Wed–Fri 7:30–3:30. Volunteer delivery need not track office hours, but the conflict is real and unresolved. Flag it.
  - **Address completed:** 3285 Simcoe St N, Oshawa, **L1H 0S1**.
- **Catchment, per municipality:** **Oshawa only**, by the registry's own words. No region-wide claim made; none should be added.
- **Dated facts:** none. Currency is strong (three days old) but attaches to the church, not to the food programme, which has no dated artifact anywhere.

---

### D268 Jouer pour apprendre @ École élémentaire Viola-Léger
- **VERDICT:** SHIP-THIN — and the finder's own low-confidence note about the disability hook is the right call.
- **Six tests:**
  1. Entity — the Region of Durham EarlyON system, hosted at a Conseil scolaire Viamonde school. Governmental. PASS. (⚠ note the brief's own warning: the real board domain is `csviamonde.ca`, not `viamonde.ca` — not typed on this row, but do not introduce it.)
  2. URLs — the KEyON booking API `https://www.keyon.ca/api/program/calendar-programs?selectedSite=506&...` **200**, JSON. PASS — with a major currency finding below.
  3. Catchment — **Clarington** — *"École élémentaire Viola-Leger, **116 Ontario Street, Bowmanville**"*, verbatim from the API record; administered under the Region's Bowmanville EarlyON site. EarlyON is open to all Durham families. PASS.
  4. Population — ⚠ **NO DISABILITY HOOK, and the finder said so rather than inflating it — I agree and confirm it.** The programme description is *"Programme d'acceuil pour parent/éducatrice avec des enfants de naissance à six ans"*, a French-language early-years drop-in. **This is a French-language ACCESS row, not a disability row.** Its value is that a francophone Durham family with a young child has a local French early-years door. SHIP-THIN on that basis, clearly labelled.
  5. Contact — Bowmanville EarlyON, 600 Townline Road South, **365-885-6317**; Region 311. PASS.
  6. Currency — ⚠ **see below.**
- **What moved:**
  - ⚠⚠ **THE FINDER FOUND 17 DATED EVENTS. I FIND ZERO FOR SEPTEMBER ONWARD — AND I CHECKED WHETHER THAT MEANS CLOSURE. IT DOES NOT.** Querying site 506: **1 June – 31 August 2026 returns 31 events**; **1 September – 31 December 2026 returns 0**; and **every other site id I tested (500, 502, 504, 508, 510) also returns 0 for September–October**. So the fall calendar has not been published across the whole KEyON system — a **publishing lag, not a closure**. Recording it that way is the difference between a correct row and telling a francophone family their only French early-years door has shut. **Re-check in September.**
  - **New operational facts from the API record itself, none of them in the row:** `eventType: "DropIn"` · **`isRegistrationRequired: false`** · **`capacity: 30`, with `participants: 5` and `spotsLeft: 25`** on a sampled session — it is not oversubscribed, which for a nervous first-time parent is the useful fact · sessions run **2.5 hours** · `programTypeIsEarlyOn: true` · `isCanceled: false`.
  - **The record's own event name is `"Jouer pour apprendre @Viola Leger"`** (no accents, no hyphen) and it carries the address inline: *"Addresse: Francophone Ecole elementaire Viola-Leger. 116 Ontario Street, Bowmanville."* Typos as published.
  - ⚠ I am **not** asserting a clock time. The API returns `start: 2026-07-14T13:00:00+00:00` with `timeZone: "Eastern Standard Time"` — the offset and the label disagree, so the wall-clock time is ambiguous. **Confirm the session time with Bowmanville EarlyON, 365-885-6317**, before publishing one. → phone ledger.
- **Catchment, per municipality:** **Clarington (Bowmanville)** is the venue; the Region's EarlyON system is open to all Durham families, so a Scugog or Uxbridge francophone family may attend but must travel — Beaverton to Bowmanville is roughly an hour. Say the venue, not the region.
- **Dated facts:** the summer 2026 sessions ran and have passed; **the autumn 2026 calendar is not yet published in KEyON as of 22 August 2026.** Phrasing that survives: *"a weekly French-language EarlyON drop-in at École élémentaire Viola-Léger in Bowmanville; the summer 2026 sessions have finished and the autumn schedule has not yet been posted — check keyon.ca or call 365-885-6317."*

---

### D171 Catholic Family Services of Durham — French-language agency designation
- **VERDICT:** SHIP-THIN — the agency and its French-language services are solid; **the legal designation is NOT verified from a document I loaded, and I will not ship it as fact.**
- **Six tests:**
  1. Entity — real and corroborated: charity **106880057RR0001** (per the register), own domain `cfsdurham.com` (**200**), plus records on two separate backends — **eMentalHealth.ca record ID 10975** and a 211 record. ⚠ **Corroboration caution: `211central.ca/record/69804649/` and `211ontario.ca/service/69804649/…` carry the IDENTICAL 8-digit id — those two are ONE witness, exactly the skin-over-one-dataset trap.** PASS on eMentalHealth + own domain.
  2. URLs — `cfsdurham.com` **200, 9,242 b**. The agency has rebranded to **"CFSD"** with the tagline *"Help to Heal, Move Forward, and Thrive."* PASS.
  3. Catchment — Durham Region; **707 Simcoe St S, Oshawa, ON L1H 4K5**. No northern-township evidence found. Thin.
  4. Population — CFSD is a family-counselling agency, not a disability-specific one. The row's whole claim is the **French-language designation**, which is an access axis. Ship as an access/routing row.
  5. Contact — the register row typed **no contact fields at all**; the address above is what I could establish. Thin.
  6. Currency — live site with a bilingual navigation and a "Services en Français" section. PASS — with the defect below.
- **What moved:**
  - ⚠⚠ **THE DESIGNATION CLAIM IS NOT VERIFIED AND MUST NOT SHIP AS SETTLED.** The register asserts *"Durham's **only legally designated** French-language public service agency."* The designating instrument is **O. Reg. 398/93 (Designation of Public Service Agencies)** under the French Language Services Act. **I could not load it: `ontario.ca/laws/regulation/930398` serves a JavaScript bot shield with no regulation text; the e-Laws REST endpoint returned 502; CanLII returned 403 to both a browser-header curl and WebFetch; an `r.jina.ai` proxy returned 403.** The only corroboration I obtained is an indirect web-search synthesis naming a bilingual entry — *"Catholic Family Services of Durham/Services à la famille catholiques de Durham"* — designated in respect of programs carried out on behalf of the **Ministry of Children, Community and Social Services**. That is **one indirect witness, not a document.** Per the Niagara precedent in the same addenda — where a "designated" claim not backed by the regulation was simply wrong — **ship this row without the designation, or with the designation explicitly marked unverified.** And the "**only** one in Durham" half is entirely unevidenced: I tested nothing that could establish uniqueness.
  - **What IS evidenced and worth shipping:** CFSD publishes a **"Services en Français"** section in its own navigation, and the agency staffs a **"Supervisor, French Language Services & Family Counselling"** role. So French-language service is real regardless of the legal designation.
  - ⚠ **A LIVE DEFECT ON THE AGENCY'S OWN FRENCH SURFACE, and it matters precisely because this row is about French service.** The live home page serves, verbatim, **Lorem ipsum placeholder text in the French block**: *"C'est en francais dolor sit amet, élite sociétal du lorem. Vérité douce, avenir lorem sans souci."* An agency whose French-language provision is the reason it is in this pool is shipping placeholder French on its front page. Record it; it is a real signal about the state of that service surface.
  - **Also surfaced, not in this batch:** CFSD runs **Rose of Durham Young Parents Support Services** as a named programme.
- **Catchment, per municipality:** one office, **Oshawa**. No francophone service point evidenced anywhere else in Durham, and specifically none in the northern three. Do not describe this as a region-wide French-language service.
- **Dated facts:** none. ⚠ Note the general addendum point that the FLSA's own Schedule was repealed 2026-01-01 — a row citing the *Schedule* would be stale; agency designation lives in O. Reg. 398/93, which I could not read. Both facts flagged so the next pass starts from the right instrument.
