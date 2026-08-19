# W0 Part 2 — Pool v2, Part B2 (re-verification pass)

**Verifier run date: 2026-08-19.** Re-verifies the 2026-08-18 findings LIVE and attempts to close named gaps.
Scope: 12 items from the DSO Toronto Region agency lead list (2021-05-06 Wayback capture).

Legend: verdict = BUILD-RESOURCE · REJECT · PHONE · ALREADY-CARRIED.
Items appended below as each is completed.

---

## 2. APTUS Treatment Centre — BUILD-RESOURCE · HIGH
**⚠ MOVED-CHECK RESULT: NOT MOVED — THE OPSEU STRIKE IS STILL ACTIVE AS OF 2026-08-19.**

- **T1 Entity:** Charitable/incorporated agency est. 1979; MCCSS-funded developmental services agency; listed on DSO Toronto Region agency list. Ontario Charitable status referenced via `/accountability-1`.
- **T2 URLs (all checked 2026-08-19):**
  - `https://aptustc.com/` → **200**
  - `https://aptustc.com/sitemap.xml` → **200** (index)
  - `https://aptustc.com/sitemap.website.xml` → **200**, every page `lastmod` **2026-08-06**
  - `https://aptustc.com/sitemap.blog.xml` → **200**
- **T3 Catchment (quote):** "Toronto and York Region"
- **T4 Service/eligibility:** Children and adults with developmental disabilities and complex needs / dual diagnosis. **NO EXPLICIT AGE-BAND PROSE PUBLISHED** — gap NOT closed (see below). Programs named live today: Supported Living Homes, Re-Imagined Day Program, Community-Based Activity, Clinical Services, ECPP, Sensory Workout, Jardin d'apprentissage / Entraînement sensoriel (French).
- **T5 Contact:** 40 Samor Rd, Toronto M6A 1J6 · 416-633-5775 · `/contact-us` live. Children's Day Program 111 Anthony Rd M3K 1B7 · 416-633-3971. York Region 301 Roney Ave, Richmond Hill.
- **T6 Currency:** Sitemap `lastmod` **2026-08-06** across all pages; `/45th-anniversary-event-1` page live (1979+45=2024/25); Labour Update notices dated **June 4, 2026** and **June 30, 2026** still posted.

### ⚠ LIVE SERVICE-AVAILABILITY FACT (re-verified today, unchanged)
Quote still on the site: **"Aptus is currently experiencing a legal strike involving employees represented by OPSEU following the expiry of the collective agreement in October 2022"** (Labour Update, June 4 2026).
Still stated as of today:
- **School programs in Toronto and York Region remain CLOSED.**
- **Adult Day Program at the Samor Road location remains CLOSED.**
- Supported living services continue operating, with temporary staff deployed for continuity of care.
- A second update dated **June 30 2026** addresses picketing at residential homes.

**No update newer than June 30 2026 was found.** The strike is therefore ~2.5 months old and UNRESOLVED at time of writing. Any caregiver-facing row MUST carry this: do not send a family to the Samor Rd adult day program or the school programs today.

- **resource_type:** service_provider
- **Caregiver summary draft:** "Aptus supports children and adults with developmental disabilities and complex needs, including dual diagnosis, across Toronto and York Region — supported living homes, day programs and clinical services. Important right now: Aptus is in a legal strike, and as of the last update its school programs and the adult day program at Samor Road are closed. Supported living is still running. Call 416-633-5775 to check what's open before you plan around it."
- **Confidence: HIGH** (operating + strike status). **GAP NOT CLOSED: no published age bands.**

---

## 6. CORE Toronto — BUILD-RESOURCE · HIGH ✅ NAMED GAP CLOSED
The 2026-08-18 404 on `/eligibility-how-to-apply/` was a **wrong guessed URL, not a missing page.** `core-toronto.ca/sitemap.xml` → 200 led to `wp-sitemap-posts-page-1.xml`, which shows the real page: **`/apply-now/`**.

- **T1 Entity:** Registered charity; complies with MCCSS Quality Assurance Measures (QAM); funded intake flows through DSO Toronto Region (see T4).
- **T2 URLs (checked 2026-08-19):**
  - `https://core-toronto.ca/` → **200** (`lastmod` 2026-04-02)
  - `https://core-toronto.ca/apply-now/` → **200** ← the eligibility page
  - `https://core-toronto.ca/about-us/programs/` → **200**
  - `https://core-toronto.ca/contact-us/` → **200** (`lastmod` 2025-09-17)
  - `https://core-toronto.ca/about-us/strategic-plan-2025-2030/` → **200** (`lastmod` **2026-01-05**)
  - `https://core-toronto.ca/about-us/board-of-directors/` → 200 (`lastmod` **2026-08-06**)
  - `https://core-toronto.ca/donate/sfc/` → 200 (`lastmod` **2026-05-22**, Summer Fitness Challenge)
  - `https://core-toronto.ca/eligibility-how-to-apply/` → **404** (confirmed again today — this URL does not exist; do not cite it)
  - `https://core-toronto.ca/sitemap_index.xml` → 404 · `https://core-toronto.ca/sitemap.xml` → **200**
- **T3 Catchment:** **GAP NOT CLOSED — no explicit geographic catchment statement published.** Implied Toronto by the DSO-Toronto-Region intake route and the Alma Ave location, but not stated in prose. Treat as Toronto-region via DSO-TR.
- **T4 Eligibility (QUOTED — gap closed):** **"CORE supports adults (age 18+) who have a developmental disability or dual diagnosis."**
  Route, quoted: **"Applications for funded supports at CORE are processed through Developmental Services Ontario – Toronto Region (DSO-TR)."** Fee-for-service also offered for people with **Passport funding or private pay** (direct contact, not DSO).
  → **AGE BAND CLOSED: 18+.** Within our 0–65 population from 18 up.
- **T5 Contact:** 41 Alma Ave, 2nd Floor, Toronto M6K 3L6 · **416-340-7929** · information@core-toronto.ca · **intake@core-toronto.ca** · Service en français (`/apply-now/service-en-francais/`, lastmod 2025-07-22).
- **T6 Currency:** Strategic Plan 2025–2030 page `lastmod` **2026-01-05**; board page **2026-08-06**; Summer Fitness Challenge **2026-05-22**. Dated 2026 artifacts — solid.
- **resource_type:** service_provider
- **Caregiver summary draft:** "CORE runs a day program in west-end Toronto for adults 18 and over who have a developmental disability or a dual diagnosis. If you want government-funded support, the application goes through Developmental Services Ontario – Toronto Region; if you have Passport funding or are paying privately, you can contact CORE directly at intake@core-toronto.ca or 416-340-7929. Service is available in French."
- **Confidence: HIGH.** Gaps closed: eligibility prose ✅, age band ✅. Gap open: no catchment quote.

---

## 11. Montage Support Services — BUILD-RESOURCE · HIGH ✅ ALL FOUR NAMED GAPS CLOSED
Prior status was HIGH-operating / MEDIUM-detail with **no eligibility, no ages, no catchment, no contact at all.** All four are now captured, plus the respite detail.

- **T1 Entity:** MCCSS-funded developmental services agency on the DSO Toronto Region agency list, incl. the DSO's **Respite / Caregiver Support** category; requires DSO registration for its own respite intake (T4) — a funder-side confirmation of status.
- **T2 URLs (checked 2026-08-19):**
  - `https://montagesupport.ca/` → **200** (`lastmod` **2026-08-08**)
  - `https://montagesupport.ca/sitemap_index.xml` → **200** — **sitemap header reads "dynamically generated on August 19, 2026"** (today)
  - `https://montagesupport.ca/contact/` → **200**
  - `https://montagesupport.ca/our-services/` → **200**
  - `https://montagesupport.ca/our-services/respite/` → **200** ← correct respite URL
  - `https://montagesupport.ca/our-services/respite-services/` → **404** (wrong guess; use `/respite/`)
  - `/our-services/relationship-group/` → 200 (`lastmod` **2026-07-21**) · `/about/montage-policies/` → 200 (**2026-06-05**) · `/about/board/` → 200 (**2026-05-21**) · `/resources/` → 200 (**2026-05-04**)
  - `/our-services/residential/`, `/our-services/innovative-supports/`, `/our-services/person-directed-planning/` → all in sitemap
- **T3 Catchment (QUOTED — gap closed):** **"Residing in the Greater Toronto Area (GTA)"** — Toronto explicitly in scope.
- **T4 Eligibility (QUOTED — gap closed):** **"Adults 18 and over with a developmental disability"** · **"Residing in the Greater Toronto Area (GTA)"** · **"Registered with Developmental Services Ontario (DSO)"**
  → **AGE BAND CLOSED: 18+.** DSO registration is a hard prerequisite.
  Respite framing, quoted: **"Respite isn't just about a safe space; it's about creating a supportive community where both families and people supported can re-charge and thrive."**
  **Intake route:** submit a form directly to Montage → confirmation within 7 business days → review → intake meeting → trial visits. (DSO registration required first, but the application itself goes direct to Montage.)
- **T5 Contact (gap closed):** **416.780.9630** · **Unit #1 – 130 North Queen Street, Etobicoke, ON M8Z 2E4**. No public email published on the contact page.
- **T6 Currency:** Sitemap generated **2026-08-19** (today); home `lastmod` **2026-08-08**; "Gone Country" fundraiser image uploaded to `/wp-content/uploads/2026/06/`; multiple 2026 page revisions. Strong.
- **Services:** Community Homes (residential), Person-Directed Planning, Innovative Supports (fee-for-service), **Respite Services**, Supported Independent Living, Relationship Group, employment.
- **resource_type:** service_provider
- **Caregiver summary draft:** "Montage supports adults 18 and over with a developmental disability who live in the GTA — group homes, supported independent living, planning help, and respite. You need to be registered with Developmental Services Ontario first; after that you apply to Montage directly and they get back to you within about seven business days, then arrange an intake meeting and trial visits. Call 416-780-9630."
- **Confidence: HIGH.** Gaps closed: contact ✅, eligibility ✅, ages ✅, catchment ✅, respite detail ✅. Gap open: **respite fees/funding model NOT PUBLISHED** (no Passport/MCCSS/private-pay statement).

---

## 3. CARD (Community Association for Riding for the Disabled) — BUILD-RESOURCE · HIGH
**⚠ TWO OF THE THREE PRIOR HEADLINE FACTS MOVED. Both corrections matter to families.**

- **T1 Entity:** Registered charity **11887 0138 RR0001** (printed in the site footer, verified today).
- **T2 URLs (checked 2026-08-19):**
  - `https://card.ca/` → **200** (`lastmod` **2026-08-06**)
  - `https://card.ca/sitemap.xml` → **200**
  - `https://card.ca/program-riders/` → **200** ← the eligibility + fee page
  - `https://card.ca/riding-program/` → **200** ("2026 Program", `lastmod` **2026-06-26**)
  - `https://card.ca/summer-camp-program/` → 200 (`lastmod` **2026-07-17**) · `/our-horses/` → 200 (**2026-08-13**) · `/staff/` → 200 (**2026-05-19**) · `/volunteer/` → 200 (**2026-08-06**)
  - NOTE: `r.jina.ai` returned a **Cloudflare "Robot Challenge Screen"** for card.ca — a bot-block, not a dead page. Direct curl with a browser UA returned full content. Do not read the jina failure as evidence of anything.
- **T3 Catchment:** **GAP NOT CLOSED — no geographic catchment published.** Single facility in G. Ross Lord Park, North York; open to anyone who can travel there. No residency screen found.
- **T4 Eligibility (QUOTED, and CHANGED vs 2026-08-18):**
  - **"Riders can be as young as 4 years of age and there is no upper age limit"** — prior capture said "a rider must be at least 4 years of age". The **"no upper age limit"** clause is now explicit.
  - **⚠ THE WEIGHT CAP IS NO LONGER A HARD GATE.** Live quote: **"There is a weight restriction of 160 lbs for riders with no physical impairments. Riders with balance or motor control challenges will be assessed on a case-by-case basis for participation in mounted programs."**
    The 2026-08-18 finding recorded this as an absolute "under 160 lbs" screen-out. **It is conditional.** For a rider WITH a physical impairment — which describes many of our families — the cap does not automatically apply; they are assessed individually. Carrying the old absolute framing would wrongly screen families out.
  - Also quoted: **"All clients are assessed by CARD staff prior to program placement."** · "Riders are grouped by age, ability and goals. For riders 8 yrs and older, these levels are further differentiated by the sub-categories Physical, Cognitive, Dual and Sport."
  - Programs: Mounted Therapy (Therapy 1/2/3), Ground programs (for external groups/schools), Friends of CARD (able-bodied, for CARD volunteers only).
  - **Fits our 0–65 population from age 4 up.**
- **⚠ FEES MOVED — the published figure is now per SESSION, not per lesson:**
  - **"The cost of assessment is $100"** (confirmed; the "non-refundable" wording was not found on the live page today).
  - **"Each rider pays $570 – $870 per session – CARD fund raises to subsidize the remaining funds"** — the 2026-08-18 note recorded "$60–65" per lesson. Per-lesson maths is roughly consistent (9–11 weeks), but **$570–$870 up front per session is the number a family actually has to find**, and it is a very different affordability picture from "$60 a lesson". Use the session figure.
  - Context quoted: **"The cost for one rider to participate in a term is more than $1500"** — i.e. CARD subsidises roughly half.
  - Sessions: **"organized into Fall, Winter & Spring sessions which are 9-11 weeks long"**, classes 45–60 min, **max 4 riders per class**, run 6 days/week year-round, plus one-week summer blocks in July/August.
- **⚠ PASSPORT QUESTION — NOT SETTLED. GAP NOT CLOSED.** Passport funding is named **nowhere** on card.ca (searched the rider, program, and fee content directly). CARD states only that it fundraises to subsidise the gap. Since Passport can generally be used to purchase community-participation recreation, this is very likely payable — but **we have no published confirmation, and the affordability of a $570–$870 session turns on it.**
- **T5 Contact:** 4777 Dufferin Street, Toronto, ON M3H 5T3 · **416-667-8600** · info@card.ca
- **T6 Currency:** Full **2026** season calendar published live: **"WINTER SESSION 2026: January 12-March 14 · SPRING SESSION 2026: April 7-June 19 · SUMMER SESSION 2026: July 6-August 21 · FALL SESSION 2026: September 21-December 5"**. Home page `lastmod` 2026-08-06, `/our-horses/` 2026-08-13. Excellent currency. (Fall start Sept 21 2026 confirms the prior finding.)
- **resource_type:** service_provider
- **Caregiver summary draft:** "CARD runs therapeutic horseback riding in North York for children and adults with disabilities — riders start at age 4 and there's no upper age limit. Everyone is assessed by CARD staff first; that assessment costs $100, and a session (9–11 weeks) runs $570–$870, with CARD fundraising to cover the rest of the real cost. There's a 160 lb weight limit for riders without physical impairments; if balance or motor control is the issue, they assess case by case rather than turning you away on weight. Call 416-667-8600."
- **Confidence: HIGH** on operating, eligibility and fees. **Gaps open: Passport acceptance (PHONE question), no catchment statement.**
- **→ Recommend a PHONE follow-up on one question only: "Do you accept Passport funding as payment for session fees?" Everything else is now documented.**

