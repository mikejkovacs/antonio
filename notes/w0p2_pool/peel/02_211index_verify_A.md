# Peel — 211 index verification pass A (own-website corroboration)

Sub-agent: VERIFIER A. Date run: **2026-08-19**.
Method: load each organisation's OWN website (not the 211 index). WebFetch first; `https://r.jina.ai/https://…` proxy on 403. All web searches appended "Ontario". Raw `curl` used only to read `sitemap.xml` (for real page slugs + `lastmod` dates as currency evidence).

**STATUS: COMPLETE.** 12/12 organisations loaded. Two final drill-down fetches (DEEN day-program page, SHIP contact page) were cut off by a session rate limit — the specific gaps they would have closed are named explicitly under each org as OPEN.

**Nothing under `data/` was edited.**

---

## HEADLINE FINDINGS (read these first)

1. **CALEDON IS NOT AS THIN AS THE INDEX SUGGESTS.** CCS runs a **disability-specific Specialized Transportation service for persons with a disability aged 16+**, with a **published fare schedule** ($4 in-Caledon → $30 to Toronto), online booking, and 7-day service. It also runs **Respite Companionship "for seniors and adults with disabilities"**. The index's "seniors transitional care only" picture is **wrong/incomplete**.
2. **THREE ELIGIBILITY TRAPS CONFIRMED**, all of the measured "title lies" type:
   - **AbleLiving Supportive Housing** — "Clients must be able to **live safely in their home, direct their own services** and qualify to **lease their own apartment**." A self-direction + tenancy capacity gate.
   - **SHIP's Peace Ranch (Caledon)** main residency — "dedicated to mental health recovery for individuals **with schizophrenia**." A *diagnosis-specific* gate hidden inside a general mental-health housing org.
   - **Peel Cheshire Homes Brampton** — "adults who live with a **physical disability**", **non-medical** personal support. Developmental-disability-only clients do not qualify.
3. **CRUISERS SPORTS FEES RECOVERED IN FULL, and they are substantial** — $50 membership + **$350 first competitive sport** (+$175 each additional, +$75 para ice hockey), fee page **"Updated Dec. 23, 2025 for the 2025-26 season."** A bursary exists. This is a real affordability barrier a caregiver must be warned about.
4. **THE TWO FEES YOU ASKED FOR (SNAPSO, LDAPR camp) ARE NOT PUBLISHED ANYWHERE** — not on their sites, not in search. They are contact-to-obtain. Record as "fee-based, amount not published" + the named contact; do not guess.
5. **DSAP is active-uncertain.** The only current marker is a 2026 copyright footer. **No 2025 or 2026 dated event, news item, or schedule exists on the site.** Corroborates the no-phone finding rather than fixing it.

---

## 1. Mind Forward Brain Injury Services — https://www.mindforward.org

- **Status:** homepage **LOADED-OK**; `/day-program` **LOADED-OK**; `/contact-us` **LOADED-OK** (via r.jina.ai).
- **What it does (own words):** "community-based rehabilitation and life-long support to adults affected by acquired brain injury (ABI)." Not-for-profit, **funded by Ontario Health**.
- **Programs on own site — far richer than one index record:**
  - *Community:* VISTA · Day Program · Case Management · Senior Services · Supported Independent Living
  - *Clinical:* **Concussion** · Caregiver/Family Services · Counselling · Psychiatric Medication Management · Psychosocial Support · System Navigation · ABI Education
  - *Assisted Living — 5 named residences:* **Goegan House · Williams House · Britannia · Conover · Windsor Hill**
  - Also: **Fee for Service** offerings · **Virtual Programs**
- **ELIGIBILITY PROSE:** the only published gate is "**adults affected by acquired brain injury (ABI)**". **No verbatim eligibility paragraph is published** on the homepage, the Day Program page, or the contact page. OPEN.
- **Ages served:** "adults"; no numeric range published. A separate **Senior Services** stream exists, so the adult stream carries no published upper age cap.
- **Fees:** not published. Note the **two funding routes** — Ontario Health-funded programs *and* a distinct **Fee for Service** line. Rate not published.
- **How to apply:** "**APPLY FOR SERVICES**" Microsoft Forms web form (self-referral accepted — no professional referral gate published). Day Program adds: "To register, clients can access the online **Cognito form** which is provided by the Day Program Group Leader or Senior Staff."
- **Contact:** **176 Robert Speck Parkway, Mississauga, ON L4Z 3G1** · **info@mindforward.org** · Ombudsperson Ashley Budd, ombudsperson@mindforward.org, **905-302-3423**. (The 905-302-3423 number is the *ombudsperson*, not general intake — do not present it as the intake line.) No general intake phone is published anywhere I loaded.
- **CURRENCY EVIDENCE — STRONG:** dated future events on their own site — **Walk-a-Thon / Minds in Motion community walk, 20 September 2026, 9:00am–12:00pm**; **Bella Notte 2026**. A live "Apply for Services" form. Unambiguously operating.
- **Beyond the index:** the 5 named residences; the Concussion clinical stream; Fee-for-Service; Virtual Programs; a formal **Ombudsperson** complaints channel (a trust signal); catchment **Peel + Halton + Dufferin** confirmed on own site.

---

## 2. Peel Cheshire Homes Brampton — http://www.cheshirebrampton.com

- **Status:** homepage **LOADED-OK**; `/contact-us` **LOADED-OK** (via r.jina.ai).
- **What it does (own words):** "an accredited charitable not-for-profit organization fully funded by Ontario Health (OH) that provides **non-medical personal support services to adults who live with a physical disability**."
- **Two distinct services — the index likely carries only the residence:**
  1. A **12-unit supportive housing home** — private rooms/bathrooms, attendant care, food preparation.
  2. An **Outreach Program** serving approximately **30–35 adults with physical disabilities in their own homes**.
- **ELIGIBILITY PROSE (verbatim):** "**adults who live with a physical disability**", receiving "**non-medical personal support services**".
  → **TRAP CONFIRMED.** Physical-disability-gated. Not a route for developmental-disability-only or mental-health-only clients. "Non-medical" also excludes nursing needs.
- **Ages served:** "adults"; no numeric range published.
- **Fees:** not published.
- **How to apply:** not published as prose, **but the contact page splits the phone lines by function, which is the operative routing fact:**
  - **Referrals and Outreach Service: 905-450-8495**
  - **Residential Service: 905-450-5185**
- **Contact:** **156 Murray St, Brampton, ON L6X 3L7** · the two numbers above · **no email published**.
- **CURRENCY EVIDENCE — WEAK.** No dated 2024/2025/2026 item. Testimonials use relative time ("2 years ago", "over 6 years"). Site is maintained; nothing dated. Not proof of current operation on its own — but see #3, the sister home, which carries a 2026 footer and a 50-years mark, and Ontario Health funding is a stable base.
- **Beyond the index:** the separate referral vs residential phone lines; the ~30–35-client Outreach caseload size; self-described **accreditation**.

---

## 3. Peel Cheshire Homes Streetsville — http://cheshirestreetsville.ca

- **Status:** **LOADED-OK.**
- **What it does (own words):** "Cheshire House is a **10-bed home** that offers excellent service, supporting adults with disabilities while encouraging independence" in all aspects of life. **24/7 direct support staff.**
- **ELIGIBILITY — MATERIALLY BROADER THAN #2:** this home provides residential care for **adults with physical disabilities AND acquired brain injuries**. The ABI inclusion is a real difference from Brampton's physical-disability-only prose, and is exactly what a title-level index record flattens. No formal verbatim eligibility paragraph is published; the operative prose is "**supporting adults with disabilities**."
- **Ages served:** "adults"; no numeric range.
- **Fees / dollar values:** no fee published, but a concrete and useful funding fact: **"Residents receive rent subsidies through the Region of Peel."** That is a Region-of-Peel benefit interaction worth carrying.
- **How to apply:** not published.
- **Contact:** **cheshirestreetsville@gmail.com** (a Gmail address — small-org signal). **No phone published. No street address published.** Facebook + Instagram **@Cheshire_Streetsville**.
- **CURRENCY EVIDENCE — MODERATE:** **"Copyright 2026"** footer; logo carries a **"50 YEARS"** mark (est. 1975 → 50th anniversary 2025); a resident references a recent October staff awards night. Live, but no hard-dated intake page.
- **Beyond the index:** the ABI-inclusive eligibility; the Region of Peel rent subsidy; the 50th-anniversary/1975 founding date; that Brampton and Streetsville are **sister homes under Peel Cheshire Homes** but publish separate sites with different eligibility.

---

## 4. SNAPSO — https://www.snapso.ca

- **Status:** homepage **LOADED-OK**. `/about-us` → **404** (my path guess, not a dead site).
- **What it does (verbatim):** "SNAPSO is a community based organization dedicated to providing **developmentally disabled adults** with supported opportunities to be **active, visible and included in community life**."
- **ELIGIBILITY PROSE (verbatim):** "**developmentally disabled adults**".
  → Developmental-disability-gated, adults. The exact mirror image of Cheshire (#2). **These two are not interchangeable referrals** — a caregiver sent to the wrong one is turned away.
- **Ages served:** "adults"; no numeric range published.
- **THE FEE — THE SPECIFIC ASK. FINDING: NOT PUBLISHED, ANYWHERE.**
  - Their own site publishes **no dollar figure**.
  - Independent search confirms the day support program **is fee-based**, and the published instruction is to **contact the Programs Director** for fee information.
  - Named contact surfaced: **Carmen Baker, Programs Director — c.baker@snapso.ca**.
  - **RECORD AS:** fee-based, amount not publicly published, obtain from Programs Director. Do not infer or estimate a figure.
- **How to apply:** contact the Programs Director / main office. No online form published.
- **Contact:** **905-458-6217** · **922 North Park Drive, Brampton, ON L6S 3Y5** — which is the **Ellen Mitchell Recreation Centre**, i.e. the program runs out of a **City of Brampton recreation centre**. That co-location is not obvious from the index and matters for accessibility/transit routing.
- **CURRENCY EVIDENCE — STRONG:** **2026 SNAPSO Charity Golf Classic, Monday 10 August 2026**, with registration marked **"SOLD OUT!"** — a dated 2026 event that has already transacted, nine days before this check. Unambiguously live.
- **Beyond the index:** the named Programs Director + her direct email; the rec-centre co-location; the fee-based-but-unpublished status.

---

## 5. DEEN Support Services — https://www.deensupportservices.ca

- **Status:** homepage **LOADED-OK** but **content-thin** on direct fetch (JS-heavy); re-loaded via r.jina.ai which yielded more. `/programs` and `/respite` → **404** (my path guesses). **`/day-program` drill-down was cut off by the session rate limit — OPEN.**
- **What it does:** disability support delivered within a **Muslim-community frame** — a distinguishing, culturally-specific service that is genuinely hard to find elsewhere in Peel.
- **Programs (recovered names, more precise than the first pass):**
  1. **Day Program** — "Adults with intellectual and developmental disabilities"; **Monday to Friday, 9AM to 4PM, in Mississauga**
  2. **Drop-In Program** — recreational activities at multiple locations
  3. **DEEN Mobility Network** — peer support for **people with mobility disabilities**
  4. **DEEN Vision Network** — community for **blind and partially sighted** individuals
  5. **DEEN Caregiver Network** — support for caregivers and families; **bi-weekly virtual support group, Tuesdays 8:00–9:00 pm EST**
  - Plus the **Masjid Accessibility Manual** (a published resource, not a service)
- **ELIGIBILITY PROSE:** the only verbatim gate recovered is on the Day Program — "**Adults with intellectual and developmental disabilities**". The Vision and Mobility Networks are self-evidently sensory/physical streams. **No formal eligibility paragraph recovered. OPEN.**
- **Ages served:** Day Program is **adults**; no numeric ranges published for any stream. **OPEN.**
- **RESPITE — THE SPECIFIC ASK:** **I could NOT confirm a distinct respite program on DEEN's own site.** No `/respite` page exists at that slug and no respite service appears in the recovered program list. The nearest things are the **Drop-In Program** and the **Caregiver Network**, which function as caregiver relief but are not labelled respite. **Treat "DEEN respite" as UNCONFIRMED from their own site.**
- **FEES — THE SPECIFIC ASK:** **no fee or dollar amount is published anywhere on DEEN's site.** OPEN.
- **How to apply:** not published.
- **Contact — three offices, which is a significant find:**
  - **Mississauga: +1 905-593-3461**
  - **Ottawa: +1 343-202-5558**
  - **Scarborough: +1 647-836-3461**
  - Service areas confirmed as **Mississauga, Ottawa, and Scarborough**.
- **CURRENCY EVIDENCE — MODERATE:** active donation campaigns (**Dhul Hijjah**, **Scarborough Home**, **Muneeba Centre**) and live CanadaHelps processing with tax receipts. A recurring, day-and-time-specific caregiver group (Tuesdays 8–9pm EST) implies live programming. **No calendar-dated 2025/2026 item captured.**
- **Beyond the index:** the **Vision Network** and **Mobility Network** as distinct streams; the **Masjid Accessibility Manual**; the **three-city footprint** (the index would carry Mississauga only); the specific day-program hours.

---

## 6. Down Syndrome Association of Peel (DSAP) — https://www.dsap.ca

**QUESTION: IS IT STILL ACTIVE? ANSWER: ACTIVE-UNCERTAIN. Probably yes as an entity; I found NO evidence any program currently runs.**

- **Status:** **LOADED-OK.**
- **What it does (verbatim):** "a **grassroots, not-for-profit** organization dedicated to **raising awareness, networking and advocating**" for individuals with Down Syndrome and their families **in the Region of Peel."
- **Programs listed — all described as recurring, NONE dated:** annual holiday parties · family BBQs and bowling nights · reading and speech/language programs · World Down Syndrome Day celebrations · martial arts and boxing classes.
- **ELIGIBILITY PROSE:** none published. Only a membership invitation: "**Join Down Syndrome Association of Peel and become part of our DSAP family today**". No diagnosis gate, no age gate stated.
- **Ages served:** not published; family-wide, all ages implied.
- **Fees:** **no membership fee published.** The **only** dollar figures on the entire site are merchandise: **DSAP T-Shirt $25.00 · DSAP Hoodie $50.00 · DSAP Mug $15.00**.
- **How to apply / join:** a "Join" call-to-action; **email only**.
- **Contact:** **email only, and the address is obfuscated/masked on the page.** **No phone published** — this **corroborates the index's no-phone finding rather than fixing it.** No street address.
- **CURRENCY EVIDENCE — WEAK / INCONCLUSIVE. Stating this explicitly as required:** the ONLY current-looking marker is a **"Copyright © 2026" footer**, which is a template value and is **not** evidence a program ran. **I found no 2025 or 2026 dated event, no newsletter, no news item, no program schedule, no registration link.**
- **RECOMMENDATION:** carry as **active-uncertain — no phone, email-only, no dated activity**. A grassroots parent-run group of this type commonly migrates to Facebook/Instagram while the website ossifies, so website silence is not proof of closure; but the site alone does **not** establish that anything currently runs. **Do not present DSAP to a caregiver as a confirmed live program** — present it as a community/advocacy contact worth an email, and verify via social media before relying on it.

---

## 7. Learning Disabilities Association of Peel Region (LDAPR) — http://www.ldapr.ca

- **Status:** **LOADED-OK.**
- **What it does (verbatim):** provides "creative, innovative, real-world programs and resources for **children and youth with learning differences** and their families."
- **Programs:** academic tutoring — **Reading Improvement** (phonics, sight words, fluency) and **Math Support (Grades 1–8**, targeting **dyscalculia and math anxiety**), delivered **one-on-one, individualized**. Plus the summer camp.
- **SUMMER CAMP — THE SPECIFIC ASK (fees + dates). FINDING: name and return confirmed; fees and dates NOT PUBLISHED.**
  - Verbatim: "**F.R.I.E.N.D.S. Summer Camp will return in 2026!**"
  - **No fee. No dates. No eligibility. No registration procedure.** None of it is on the site.
  - **RECORD AS:** camp exists, is named **F.R.I.E.N.D.S.**, is stated as returning in 2026; fee schedule and dates are **not publicly posted** — obtainable only from the program coordinator. Do not estimate.
- **ELIGIBILITY PROSE (verbatim, closest published):** "**children and youth with learning differences**". Note "learning **differences**", not a formal LD diagnosis — **no assessment or diagnosis gate is published**, which is unusual and worth carrying, since most LD services do gate on a psychoed assessment. Math Support carries the one hard gate: **Grades 1–8**.
- **Ages served:** children and youth; the only hard published bound is **Grades 1–8** (Math Support).
- **Fees:** **none published anywhere on the site**, for tutoring or camp.
- **How to register:** contact the program coordinator. No online registration published.
- **Contact:** **905-272-4100** · **programcoordinator@ldapr.ca** · **Rooms 205–206, St. Hilary Elementary School, 5070 Fairwind Drive, Mississauga, ON L5R 2N4**.
- **CURRENCY EVIDENCE — MODERATE, with a caveat worth flagging:** "**will return in 2026**" is a forward-looking dated statement that **implies a gap year** — the camp was not running when the page was written. That is good evidence the organisation is live, but **weak** evidence the camp actually ran in 2026. Given today is 19 Aug 2026 (post-summer), the page still saying "will return" is mildly stale.
- **Beyond the index:** the camp's actual name (**F.R.I.E.N.D.S.**); the co-location — LDAPR operates out of **two rooms inside a Dufferin-Peel Catholic elementary school**, which is a small-footprint signal; the absence of a diagnosis gate.

---

## 8. Services and Housing In the Province (SHIP) — https://shipshey.ca

- **Status:** direct WebFetch → **403 Forbidden** (bot-block, **not** a dead site — the known false-negative pattern). Retried **https://r.jina.ai/https://shipshey.ca → LOADED-OK**. `/programs-and-services/` → **404** (my path guess). **`/contact/` drill-down cut off by the session rate limit.** `/housing/peace-ranch/` → **LOADED-OK** via proxy.
- **What it does (verbatim):** a registered charity providing mental health support and affordable housing — "a safe place where individuals gain the ability to use tools, educational resources, and community connections to improve their overall quality of life."
- **Programs — 8 distinct, far more granular than one index record:**
  1. **Housing Support** — options for **youth, adults, families, and seniors**
  2. **Rental Assistance** — "**Subsidized rent** to provide clients with access to affordable, safe, secure, healthy, and comfortable housing"
  3. **Property Services** — landlord relationship management and maintenance
  4. **Tenancy Support** — "**Eviction prevention**, rent administration, tenancy support and engagement"
  5. **Alternative Dispute Resolution** — conflict mediation to help retain tenancy
  6. **Short-Term Support** — intensive case management
  7. **Long-Term Support** — ongoing case management and therapeutic support
  8. **Crisis Support** — "Voluntary support services to people with **serious mental illness**, who are experiencing a **crisis**"
- **ELIGIBILITY PROSE (verbatim):** Crisis Support — "people with **serious mental illness**, who are experiencing a crisis", and note "**Voluntary**" (not mandated/forensic). No general eligibility paragraph is published on the homepage. See Peace Ranch below for the sharper gate.
- **Ages served:** Housing Support explicitly spans "**youth, adults, families, and seniors**" — **not adult-only.** Youth are in scope, which matters for our ≤65 population.
- **Fees / rent:** none published; the **Rental Assistance** stream *is* the subsidy.
- **HOW TO APPLY (verbatim — the operationally valuable bit, from the Peace Ranch page):** "**Completing a SHIP Application form is the first step, however, program-specific referrals are made by health professionals submitted to the SHIP Central Intake department.**"
  → So: a self-serve application form exists **but** program placement requires a **health-professional referral through SHIP Central Intake**. A caregiver cannot self-refer into a program.
- **Contact:** **60 Courtneypark Drive West, Unit 2, Mississauga, ON L5W 0B3** · **+1 (905) 795-8742** (recovered from the site footer). Email not recovered — OPEN.
- **CURRENCY EVIDENCE — WEAK.** No dated 2025/2026 item captured on the pages I reached. The 403 bot-block on the live host is itself evidence of an actively-defended production site, and a live Central Intake function is described — but **no dated item.** OPEN.

### 8b. PEACE RANCH (Caledon) — https://shipshey.ca/housing/peace-ranch/ — **CONFIRMED as a SHIP program**

- **Status:** **LOADED-OK** via r.jina.ai. **The SHIP ↔ Peace Ranch link is CONFIRMED** — it sits at `/housing/peace-ranch/` on SHIP's own domain. (It is **not** mentioned on the SHIP homepage, which is why it is easy to miss.)
- **What it is:** a **transitional housing complex in Caledon, Ontario**, dedicated to mental health recovery, **situated on a 25-acre farm**, offering psychological rehabilitation paired with **life skills training** through therapeutic programs.
- **ELIGIBILITY PROSE (verbatim) — THE MOST IMPORTANT SINGLE QUOTE IN THIS REPORT:**
  - Main residency program: "**dedicated to mental health recovery for individuals with schizophrenia**"
  - Townhouse Program: accepts "**a diagnosis of any mental health disorder**"
  → **TRAP CONFIRMED.** A general mental-health housing organisation contains a **diagnosis-specific** program. Routing a client with, say, bipolar disorder or major depression to Peace Ranch's *main residency* would fail; the **Townhouse Program** is the broader door. **These two doors must be modelled separately.**
- **A third stream exists:** a **HART program** — for which "applicants should contact program staff directly" rather than using the main online application.
- **Ages served:** not published. OPEN.
- **Fees / rent:** not published. OPEN.
- **How to apply:** SHIP Application form first; **program-specific referrals made by health professionals** to **SHIP Central Intake**. HART: contact program staff directly.
- **Contact (named staff):** **Nicki Tame — nicole.tame@shipshey.ca** · **Cara Lyall — cara.lyall@shipshey.ca**.
- **Location:** Caledon, Ontario; **no street address published**.
- **CURRENCY EVIDENCE:** none dated. OPEN.
- **WHY THIS MATTERS FOR CALEDON:** Peace Ranch is a **substantive disability service physically located in Caledon** that is invisible under the "Caledon" heading because it is published under a Mississauga-headquartered organisation. This is a real Caledon asset the index framing hides.

---

## 9. Mary Centre — https://www.marycentre.com

- **Status:** **LOADED-OK.**
- **What it does (verbatim):** "**integrated support services**" for people with **developmental disabilities**, in **Toronto, Peel, and York Region**. Tagline: "**Building a Good Life**."
- **Programs:** Community Connections Support · **Respite Care** · **Faith Inclusion/Outreach** · **Day Programs (Toronto & Peel)** · Residential support services.
- **ELIGIBILITY PROSE:** no verbatim eligibility paragraph published. The operative gate is **developmental disability + the DSO route**, which in Ontario means a confirmed developmental disability and **age 18+**.
- **Ages served:** not published numerically; the DSO-referral route implies **adults 18+**.
- **Fees:** none published. **Passport Funding can be used to purchase Mary Centre services** — a concrete, actionable funding interaction worth carrying.
- **HOW TO APPLY (the valuable operational detail — Mary Centre is NOT direct-apply for its funded stream):**
  1. Contact your local **Developmental Services Ontario (DSO)** office
  2. **DSO provides a referral** to Mary Centre
  3. **Passport Funding can be used** for services
  - DSO published as **1-855-DS-ADULT (1-855-372-3858)** · www.dsontario.ca
- **Contact — Peel Region Office (Brampton):** **1 Bartley Bull Parkway, Suite 18, Brampton, ON L6W 3T7** · **905-866-6300** · fax 905-866-6304.
  Toronto office: 842 Wilson Avenue, 2nd Floor, Toronto ON M3K 1E5 · 416-630-5533 · fax 416-630-5702. Email **support@marycentre.com**.
- **CURRENCY EVIDENCE — STRONG:** a dated **Executive Director Update, August 2026** — "As we move into spring and summer, our commitment to advancing our Mission, Vision, and Values remains unwavering." A **current-month** dated item. Unambiguously live.
- **Beyond the index:** the **Faith Inclusion/Outreach** stream (Mary Centre has a Catholic-community origin — a culturally-specific option, the counterpart to DEEN's Muslim-community framing); explicit **Passport-purchasable** status; the three-region footprint with a real Brampton office.

---

## 10. AbleLiving Services — https://ableliving.org

- **Status:** homepage **LOADED-OK**; `/supportive-housing/` returned a near-empty template; **`/programs/` LOADED-OK and yielded the eligibility prose.**
- **What it does (verbatim):** independent living support for **adults and seniors with disabilities**, via in-home and communal living options, enabling clients to remain in their homes and communities. "**Funded by the Ministry of Health.**"
- **Programs (7):** **Supportive Housing** · **Shared Living** · **Community Outreach** · **Transitional Wellness** · **Recharge** · **Homemaking Program** · **Fee for Service**.
- **ELIGIBILITY PROSE (verbatim) — TRAP CONFIRMED, and it is the classic one:**
  - **Supportive Housing:** "**Clients must be able to live safely in their home, direct their own services and qualify to lease their own apartment.**" Serves individuals with complex, irregular, or unpredictable daily living needs requiring **24-hour on-site attendant availability**.
    → This is a **self-direction + tenancy-capacity gate**. A client who cannot direct their own care — which includes many people with developmental disability, significant cognitive impairment, or advanced ABI — **does not qualify**, despite the welcoming "Supportive Housing" title.
  - **Community Outreach:** clients must "**be able to direct their care needs and/or have an alternative support person or resource as a backup support if needed**."
    → Slightly softer: a substitute director is permitted. This is the more accessible door of the two.
  - **Transitional Care:** serves patients "**no longer in need of acute care**" designated **alternative level of care (ALC)** from hospitals. → A hospital-discharge pathway, not a community-entry one.
  - **Shared Living:** no specific criteria stated; described as similar to Supportive Housing.
  - **Recharge / Homemaking / Fee for Service:** no eligibility published. OPEN.
- **Ages served:** "adults and seniors"; **no numeric range published** for any program. OPEN.
- **Fees / rent:** none published. Note the distinct **Fee for Service** stream alongside the Ministry-funded ones.
- **How to apply:** not published on the pages loaded. OPEN.
- **Contact:** **no phone, email, or address published** on the homepage or programs page. OPEN.
- **STRUCTURAL FINDING THE INDEX WOULD NOT CARRY:** **AbleLiving is part of Thrive Group**, a non-profit umbrella of health-care charities. That parent-org relationship affects naming, funding, and how it is found.
- **SERVICE-AREA CAVEAT — important for scoping effort:** published footprint is **Mississauga, Burlington, Hamilton, Stoney Creek, Binbrook, Paris, Hagersville**. This is a **Hamilton-centred organisation with Mississauga as its only Peel presence**, and **no Peel office address is published**. Do not over-model Peel depth here.
- **CURRENCY EVIDENCE — NONE FOUND.** No dated 2025/2026 item on any page loaded. Ministry of Health funding is a stability signal, not a date. OPEN.

---

## 11. Cruisers Sports — https://www.cruisers-sports.com

**CONFIRMED: it is adapted/parasport, it IS in Peel (Mississauga), and it IS currently running. Fees recovered in full.**

- **Status:** homepage **LOADED-OK**; **`/register/fees.shtml` LOADED-OK**.
- **What it actually is:** a Canadian **registered charity (Charitable Registration #89955 5122 RR0001)** delivering **adaptive/parasport**. Mission verbatim: "**To enhance the quality of life for individuals with physical disabilities through sport and recreational activity.**"
- **Sports/programs (7):** **Para Athletics** (track and field) · **Boccia** · **Multi-Sports** · **Para Ice Hockey** · **Wheelchair Basketball** · **Cruisers Sports Schools Program** · **Try It Day**.
- **ELIGIBILITY PROSE (verbatim, best published):** "**individuals with physical disabilities**".
  → **This is the filter and it is narrower than "disability."** Physical-disability-gated — **not** a referral for a developmental-disability-only client. (Boccia in practice also serves cerebral palsy and high-support physical impairment.) **No formal classification requirement is published** — you do not need a para classification to join, which lowers the barrier considerably. Membership categories **Full vs Associate** are referenced in the By-Laws; the distinction is not explained on the fees page.
- **Ages served:** no numeric range published, but the divisions are **"Jr Division"** and **"Open Adult Division"** — so **both children/youth and adults**. Valuable: it **spans the 18-transition**, which very few programs do.
- **FEES — RECOVERED IN FULL (verbatim), 2025-26 season:**
  | Item | Fee | Note |
  |---|---|---|
  | **Cruisers Membership** | **$50** | club social events, insurance, general club administration |
  | **First-time Member** | **$50** | built into pricing; **includes a Cruisers Jacket** |
  | **First Competitive Sport** | **$350** | participation, insurance, and PSO registration |
  | **Second Competitive Sport** | **$175** | athlete responsible for additional PSO insurance if applicable |
  | **Third Competitive Sport** | **$175** | as above |
  | **Para Ice Hockey Fee** | **$75** | required for Para Ice Hockey athletes, to offset ice costs |
  - **Hard rule (verbatim):** "The **$50 Cruisers Membership fee MUST be paid before your first practice**, and **cannot be incorporated into any deferred payments or payment plan**."
  - **AFFORDABILITY DOOR:** "**Athletes unable to pay in full must apply for a Cruisers Bursary before registration.**" — note **before** registration, not after. That sequencing is exactly the sort of thing families get wrong.
  - **Realistic entry cost:** a first-time athlete in one competitive sport ≈ **$400** ($50 membership + $350 sport), and ≈ **$475** for para ice hockey. This is a genuine barrier to name.
- **How to register:** online via **cruiserssports.wildapricot.org/events**, or the Club Registration page.
- **Contact:** **questions@cruisers-sports.com** · **9-6975 Meadowvale Town Centre Circle, Suite #158, Mississauga, ON L5N 2V7**. **No phone published.** Instagram @CruisersSports, Facebook, LinkedIn.
- **CURRENCY EVIDENCE — STRONG and explicitly dated:** the fee page is stamped "**Updated Dec. 23, 2025 for the 2025-26 season**" — a **dated current fee schedule**, which is the strongest form of currency evidence available. Plus the **18th Annual Cruisers Cup** advertised for **2026** and a live Wild Apricot registration portal.
- **Beyond the index:** the **Schools Program** (they go into schools — a delivery channel entirely invisible to a service index); **Try It Day** (a free/no-commitment taster — the single best first-step suggestion for a hesitant family); the **bursary** and its before-registration rule; the full fee table.

---

## 12. Caledon Community Services (CCS) — http://www.ccs4u.org

**THE SPECIFIC ASK: does CCS run any DISABILITY-specific transportation, employment, or support program for people under 65?**
**ANSWER: YES — TRANSPORTATION (emphatically) and RESPITE. NO for employment (generic Employment Ontario, no disability stream).**
**The index's "seniors transitional care only" picture is incomplete and should be corrected.**

- **Status:** direct WebFetch → **403 Forbidden** (bot-block). Re-loaded via **r.jina.ai → LOADED-OK**. My initial slug guesses 404'd; I pulled **`sitemap.xml` via curl** to get the real paths, which also yielded `lastmod` dates as hard currency evidence.
- **CURRENCY EVIDENCE — STRONGEST IN THIS REPORT:** the sitemap shows **`/donate/*` pages with `lastmod` 2026-08-19** — **today, the day of this check**. Also: `/health/transportation/transportation-faq` and `/health/transportation/eligibility-quiz` **lastmod 2026-07-17**; all `/health/*` program pages **lastmod 2026-05-25**; `/jobs/*` **lastmod 2026-06-12**; `/life/*` **lastmod 2026-07-30**. **The disability-relevant program pages were revised within the last three months.** This is an actively maintained site, not a shell.

### 12a. SPECIALIZED TRANSPORTATION — **DISABILITY-SPECIFIC, UNDER-65, WITH A PUBLISHED FARE TABLE**

- **ELIGIBILITY PROSE (verbatim):**
  - "**All Caledon seniors 60+. Persons with a disability 16+.**"
  - "**Caledon residents unable to drive because of a short or long-term medical disability or are experiencing mobility issues**"
  - "**People who require dialysis**"
  - "**Transportation needed due to a temporary medical need**"
  - **TransHelp clients** and **York Region/WheelTrans transfer riders** also qualify.
  → **"Persons with a disability 16+" is unambiguous, published, and squarely inside our ≤65 population.** Note the age floor is **16**, not 18 — youth are in.
- **CRITICAL EXCLUSION (verbatim, and it is counter-intuitive):** "**Those requiring mobility aids (wheelchair/walker) must apply to Region of Peel's TransHelp program instead.**" / "For wheelchairs/walkers, apply to the **Region of Peel TransHelp program**."
  → **A wheelchair user is routed AWAY from CCS to TransHelp.** A caregiver would reasonably assume the opposite ("accessible transport = wheelchair transport"). **This is a routing rule that must be carried, or we will send people to the wrong door.** The wheelchair-accessible buses in the fleet are for the *other* riders.
- **Ages served:** **16+ for disability**; 60+ for seniors. (An eligibility quiz on the site branches on "**ages 13-59**" and "**Caledon resident 16-59 or 60+**", confirming under-65 service in the site's own logic.)
- **FARES — PUBLISHED IN FULL (verbatim). Registration is FREE.**
  - *Specialized Transportation:* Caledon **$4** · Orangeville shopping **$4** · Orangeville medical **$5** · Mall trips **$5** · Medical to **Brampton, Etobicoke, Woodbridge, Georgetown, Newmarket $10** · Medical to **Mississauga $20** · Medical to **Toronto $30**
  - *Community Transportation:* Caledon **$4** · Orangeville shopping **$4** · cross-boundary transfer points TBD
  - **"Escorts ride free."** (Directly relevant to caregivers.)
- **Destinations covered:** medical appointments, support groups, social service programs, **post-secondary education, employment training, employment**, volunteer activities, recreation facilities, health/wellness programs, monthly mall shopping trips, weekly grocery shopping.
  → Note it explicitly covers **employment and post-secondary education** trips — so it indirectly delivers the "disability employment support" the task asked about.
- **Service area (verbatim):** must reside "**within the municipal boundaries of the Town of Caledon, generally defined as south of Highway #9, North of Mayfield Rd, East of Winston Churchill Blvd and West of Albion-Bolton Townline**."
- **Booking (verbatim):** "**Ride requests must be received a minimum of two business days before the ride is required. Rides can be booked a maximum of seven days in advance.**" Last-minute rides accommodated if space allows.
- **Hours:** service **Monday–Saturday 6:00 a.m.–6:00 p.m.; Sunday and Statutory Holidays 6:00 a.m.–2:00 p.m.** Office **Mon–Fri 8:30 a.m.–4:30 p.m.** Service described as available **seven days a week**.
- **Contact:** **(905) 584-2300** ext. **217, 218, 221** · **Toll Free 1-833-552-2748 ext. 218** · **bookings@ccs4u.org** · **online booking at bookyourride.ccs4u.org** · **walk-in: Evolve Caledon (Upper Level), 4 Industrial Rd, Bolton, ON L7E 1K6** · mailing **55 Healey Rd., Unit 10, Bolton, ON L7E 5A2**. Manager of Transportation: **Fay Davy, 905-951-2330 ext 204, fdavy@ccs4u.org**.
- **Extra:** CCS received a **$168,600 Ontario Trillium Foundation grant to expand transportation services** — an expansion signal, not a contraction.

### 12b. RESPITE COMPANIONSHIP — **DISABILITY-SPECIFIC, UNDER-65, PAID**

- **ELIGIBILITY PROSE (verbatim):** "**Available for seniors and adults with disabilities**" — explicitly **not limited to 65+**.
- **What it is:** light meal prep, community accompaniment, and personal companionship, delivered **in homes or community settings**. Workers "**available 24/7/365**."
- **Fees (verbatim):** "**This is a paid service program**" — **no dollar amount published.** OPEN.
- **How to apply:** contact by email or phone to access the registry.
- **Contact:** **(905) 584-2300 Ext. 225** · **kshadlock@ccs4u.org**.
- → **This is a second genuine disability service for under-65s in Caledon**, and it is a *respite* service — high value for caregivers, and absent from the index picture.

### 12c. EMPLOYMENT (Jobs stream) — **NOT disability-specific**

- CCS is an **Employment Ontario funded service** (Employment Ontario Tri Word Mark 2021 displayed). Streams: **Job Seekers / Looking for Work · Employers / Looking to Hire · Youth Skills and Opportunities · Online Job Bank** (jobs.ccs4u.org).
- Services: self-directed (job postings, career tools, workshops, resource centre with internet/resume software/photocopier) and **supported services for "eligible job seekers"** (personal **job coach**, job matching, customised job search plan, one-on-one career counselling).
- **Fees: "at no cost to you."**
- **ELIGIBILITY PROSE:** none published; no age requirement stated. **The page does NOT mention people with disabilities, accessibility, or accommodation at all.**
- → **VERDICT: generic Employment Ontario, no disability-specific stream.** Still worth carrying as a *general* Caledon employment resource with a job-coach option (useful to a disabled job seeker), but **do not record it as a disability employment program** — that would be an unbacked claim.
- **Contact:** **(905) 584-2300** · **jobs@ccs4u.org** · 55 Healey Road, Unit 10, Bolton, ON L7E 5A2.

### 12d. Full CCS program inventory (from the site's own navigation + sitemap)

- **Health:** Specialized Transportation · Seniors Health & Wellness (wellness-programs) · **Assisted Living** · **Respite Companionship** · **Transitional Care** (+ a `tcc-eligibility-criteria` page) · Seniors Helping Seniors · **Caledon Specialist Clinic**
- **Jobs:** Job Seekers · Employers · Youth Skills and Opportunities · Online Job Bank
- **Life:** **The Exchange** (food support, + **Community Care Coordination**) · Newcomer & Settlement Services (LINC free English classes, Eh! Café, New to Canada) · **Evolve Caledon Thrift/Retail** · CCS Events and Campaigns
- **NOT YET CHECKED (rate limit):** `/health/assisted-living`, `/health/wellness-programs`, `/health/caledon-specialist-clinic`, `/life/the-exchange/community-care-coordination`. **Assisted Living and Community Care Coordination are the two most likely to hold further under-65 disability eligibility** — recommend a follow-up pass.
- **Address:** **55 Healey Road, Unit 10, Bolton, ON L7E 5A2**; walk-in at **Evolve Caledon, 4 Industrial Rd, Bolton**.

---

## OPEN ITEMS (cut off by the session rate limit, or genuinely unpublished)

**Genuinely not published anywhere (do not guess — record as contact-to-obtain):**
- SNAPSO day program fee → Carmen Baker, c.baker@snapso.ca, 905-458-6217
- LDAPR F.R.I.E.N.D.S. camp fee + dates → programcoordinator@ldapr.ca, 905-272-4100
- CCS Respite Companionship rate → kshadlock@ccs4u.org, (905) 584-2300 ext. 225
- DEEN fees (all programs)
- Mind Forward, Cheshire (both), AbleLiving, SHIP/Peace Ranch — no fees or rents published

**Cut off by rate limit — worth one short follow-up pass:**
- DEEN `/day-program` — eligibility, fees, whether a respite service exists at all
- SHIP `/contact/` — central intake email, any dated item (SHIP has **no currency evidence** at present)
- AbleLiving — contact details and any dated item (**no currency evidence** at present)
- CCS `/health/assisted-living` and `/life/the-exchange/community-care-coordination` — likely further under-65 disability eligibility

**Currency status summary:**
- **STRONG (dated 2026 evidence):** CCS (sitemap lastmod **today**), Cruisers (fee schedule dated Dec 23 2025 for 2025-26), SNAPSO (Aug 10 2026 event, sold out), Mind Forward (Sept 20 2026 event), Mary Centre (Aug 2026 ED update)
- **MODERATE:** Cheshire Streetsville (2026 footer + 50-years mark), LDAPR ("will return in 2026"), DEEN (live recurring group + active campaigns)
- **WEAK / NONE:** Cheshire Brampton (no dated item), SHIP + Peace Ranch (no dated item), AbleLiving (no dated item), **DSAP (copyright footer only — active-uncertain)**
