# W0 Part 2 — Toronto V2 verification, Part A2

Verifier run date: **2026-08-19**. Six items: Cota · WoodGreen · JVS Toronto (RiseAbility) · SAAAC Autism Centre · Strides Toronto · Bob Rumball.

Bar: six tests (independent entity ID · every URL loaded live today · documented catchment quoted · in-population eligibility QUOTED or declared absent · verifiable contact · dated 2025/2026 evidence of operation). Verdicts: BUILD-RESOURCE / REJECT / PHONE / ALREADY-CARRIED.

_Items appended below as each is finished._

---

## 1. Cota (Cota Health / "Cota Inspires") — **BUILD-RESOURCE** · confidence HIGH

- **name**: Cota (legal/charitable: Cota Health)
- **resource_type**: `service_provider`
- **summary draft (caregiver-facing)**: Cota supports Toronto adults living with mental health challenges, a brain injury, or a developmental disability. They run case management, day programs and supportive housing — most of it reached through Developmental Services Ontario or the Toronto ABI Network rather than by calling Cota directly.
- **address**: see contact block below · **phone**: 416 785 9230
- **confidence**: HIGH

### Test 1 — independently verifiable entity
Charitable registration published on site: **"Charitable Tax Number: 12196-9661-RR0001"**. Also named as the referral destination by DSO Toronto Region and the Toronto ABI Network (funder/routing listings).

### Test 2 — URLs loaded live 2026-08-19
| URL | Status (2026-08-19) |
|---|---|
| https://cotainspires.ca/ | 200 |
| https://cotainspires.ca/developmental-services/ | 200 |
| https://cotainspires.ca/acquired-brain-injury-services/ | 200 |

**Bot-block note CONFIRMED-AND-CORRECTED:** the prior 406 is a plain-`curl` user-agent block, not a live-site problem. With a browser UA all three return **200**. `r.jina.ai` also renders them. So: not dead, never was.

### Test 3 — documented catchment (quoted)
Catchment is **per-program, and this is the load-bearing detail** — Cota is not uniformly "Toronto":
- Dual Diagnosis Case Management — **"City of Toronto"**
- APSW — **"currently resides within the City of Toronto borders"**
- ABI Case Management — **Toronto and South York Region** (the only stream reaching outside Toronto)
- ABI Crisis Case Management / ABI Adult Day Service — **"City of Toronto"**
- Modular Housing Support — **Mid-West Toronto and Southwest Scarborough**

### Test 4 — in-population eligibility (QUOTED)
All four prior DS gates **RE-VERIFIED LIVE TODAY, all four hold**:
1. **Dual Diagnosis Case Management** — **"adults (16+ years) living with a co-occurring developmental disability and a diagnosis of serious mental illness"**. The unusual **16+** floor is confirmed, not a transcription error. Accepts **self-referrals** as well as agency referrals — the only open front door in the DS arm.
2. **APSW (transition to independent living)** — **"adults with developmental disabilities who have lower support needs"**, living **"with a caregiver(s) 50+ years of age"**, who **"want to live more independently in the community"**, and who **"currently resides within the City of Toronto borders"**. The caregiver-50+ gate is confirmed. Routed via **DSO Toronto Region, 1 (855) 372-3858**.
3. **Specialized Care Program** — quote confirmed verbatim: **"The service does not accept external referrals"**. Serves young adults with a developmental disability in fee-for-service residential settings who completed the Special Needs Team at Skylark. **Closed door — carry it as a named closed door, not as something a family can apply to.**
4. **Supportive Housing / Dual Possibilities & Madison** — dual diagnosis (developmental disability + mental illness); **10 and 8 residents** respectively; routed via **DSO Toronto Region, 1 (855) 372-3858**.

**NEW — not in the prior evidence (5th and 6th DS streams):**
5. **Quality Assurance / Fee-for-Service Oversight** — adults formerly in Toronto Children's Aid Societies care, in fee-for-service residential settings; **only four Toronto child welfare agencies may refer**. Another closed door.
6. **Modular Housing Support (24/7 on-site)** — people exiting chronic homelessness, with **6 units at each of two sites** reserved for residents with a developmental disability.

**NEW — the ABI arm, which the prior evidence did not itemise. Four programs, and the age band is a hard 16–64:**
- **ABI Case Management** — **"between the ages of 16 and 64"**; **"Have a documented acquired brain injury and are experiencing long-term (>6 months) functional and/or psychosocial challenges"**; **"Are willing to participate in, and have consented to, a goal-driven service"**; **"Have complex support needs (excluding degenerative conditions such as Korsakoff, dementia, or other degenerative conditions)"**; **"Are not in receipt of insurance funds"**; **"Do not currently have other case management services in place of a similar nature"**. Catchment Toronto **and South York Region**. Referral: ABI Client Community Profile at abinetwork.ca or Toronto ABI Network **416-597-3057**.
  - Two hidden screen-outs worth carrying: **"Are not in receipt of insurance funds"** (an MVA settlement disqualifies you) and the **degenerative-condition exclusion**.
- **ABI Crisis Case Management** — same criteria plus **"Have met the definition of 'situational crisis', and require a direct visit (face-to-face) minimally once/week"**; City of Toronto.
- **ABI Supportive Housing** — downtown Toronto, 20 residents, **"rent-geared-to-income accommodation"**. Eligibility prose **NOT PUBLISHED** for this stream.
- **ABI Adult Day Service** — **"adults 16-64 years of age"**, City of Toronto.

The **16–64 ABI band sits neatly inside our 0–65 population**; the DS **16+** floor has no published ceiling.

### Test 5 — verifiable contact
Phone **416 785 9230**. Program referral lines: DSO Toronto Region **1 (855) 372-3858**; Toronto ABI Network **416-597-3057**. No street address or email is published on the homepage — see the gap note.

### Test 6 — dated evidence of current operation
**"A New Anchor Support Program Takes Root" — November 2025**; **"June is Brain Injury Awareness Month: Community, Creativity & Connection" — June 2025**; footer **"COTA Health © 2025"**. Dated 2025 artifacts, so the bar is met, but note the freshest dated item is **9 months old** and the copyright has **not** rolled to 2026.

### Gaps (named, honestly)
- No street address or general email on the homepage; a contact page was not loaded.
- **Fees are not stated for ANY Cota program** — every stream reads "not specified". Do not assert "free".
- ABI Supportive Housing has **NO ELIGIBILITY PROSE PUBLISHED**.

---

## 2. WoodGreen Community Services — **BUILD-RESOURCE** · confidence HIGH

- **name**: WoodGreen Community Services
- **resource_type**: `service_provider` (large multi-service; also a community hub, but service_provider is the better primary)
- **summary draft (caregiver-facing)**: WoodGreen is one of Toronto's biggest community agencies, and it runs free developmental-disability support for both children and adults in the city's east end. Adult services are reached only through Developmental Services Ontario, so start there — but the children's stream and their employment help you can approach directly.
- **address**: 815 Danforth Avenue, Suite 100, Toronto, ON M4J 1L2 · **phone**: (416) 645-6000 (head office); (416) 578-1952 (developmental disability services)
- **confidence**: HIGH

### Test 1 — independently verifiable entity
Charitable registration published on its own contact page: **891038507 RR0001**. Also listed on the **DSO Toronto** agency list (Family Support / Residential Services / Specialized Supports) and registered as an in-house lobbying organization with the Office of the Commissioner of Lobbying of Canada.

### Test 2 — URLs loaded live 2026-08-19
| URL | Status (2026-08-19) |
|---|---|
| https://www.woodgreen.org/programs/services-for-adults-with-developmental-disabilities | 200 |
| https://www.woodgreen.org/services/disability | 200 |
| https://www.woodgreen.org/contact-us | 200 |
| https://www.woodgreen.org/blog/community-care-in-action-how-woodgreen-is-transforming-lives-across-toronto | 200 |

Prior URL **confirmed still correct** — no repoint needed.

### Test 3 — documented catchment (quoted)
**A REAL GAP, stated plainly: NO CATCHMENT IS PUBLISHED on the developmental disability program pages.** The pages name no geographic boundary at all. What we can say from independent evidence is that WoodGreen is a **Toronto** agency historically rooted in the **east end**, with head office at 815 Danforth Ave. Do not fabricate a boundary — for adult services the effective gate is the DSO referral, not a WoodGreen catchment.

### Test 4 — in-population eligibility (QUOTED)
Two disability-specific streams, and **the prior evidence missed the children's one**:
- **Services for Adults with Developmental Disabilities** — **"Adults 18+ with a developmental disability."** and **"Clients must be referred by Developmental Services Ontario."** Fees: **"Free"**. Also offered in French as *Services pour les Adultes ayant d'une Déficience Intellectuelle* — **"Offert aux adultes de plus de 18 ans"**.
- **NEW — Services for Children with Developmental Disabilities** — **"Children under 18 with a developmental disability"**. Also in French: **"Offert aux enfants de moins de 18 ans ayant une déficience intellectuelle"**. This was **not** in the prior evidence and it matters: it is a **non-DSO front door**, since DSO only serves 18+.
- **Meals on Wheels** — **"Seniors ages 55+ and adults living with disabilities who are unable to prepare nutritious meals"**. Disability-relevant, in-population via the "adults living with disabilities" limb.
- **Wellesley Central Residences** — **"Seniors ages 59+ and people living with HIV/AIDS"**. Mostly out of our 0–65 band on the seniors limb; the HIV/AIDS limb has no age floor stated.

The **French-language parallel delivery** of both DD streams is a genuinely useful, non-obvious fact for a francophone Toronto family.

### Test 5 — verifiable contact
815 Danforth Avenue, Suite 100, Toronto, ON M4J 1L2 · (416) 645-6000 · DD services (416) 578-1952. Employment Ontario / Integrated Employment Services sites given in the brief (815 Danforth Ave, 1533 Victoria Park Ave, 219 Dufferin St, 2930 Lake Shore Blvd W) were **not individually re-verified today** — see gaps.

### Test 6 — dated evidence of current operation
Strong and fresh: the **2025–2026 Impact Report blog post, published 22 January 2026**, with hard figures — 2,836 young people through the Youth Wellness Centre, 29,437 Toronto Seniors Helpline calls, 64,422 Meals on Wheels meals, 166,695 assisted-living days for 600 clients, 1,260 clients employed, **"$22 million dollars in tax benefits secured for clients"**, 1,846 social housing units across 39 properties. This is the freshest currency evidence of any item in this batch.

### Gaps (named, honestly)
- **NO CATCHMENT PROSE PUBLISHED** for the disability programs.
- The four Employment Ontario site addresses were not individually confirmed on a live page today; carry them as unverified or drop them.
- No eligibility detail beyond the one-line age/diagnosis statement — nothing on support-needs level, waitlist, or what the service actually consists of.

---

## 3. JVS Toronto — **BUILD-RESOURCE** · confidence HIGH · **(one PHONE question attached)**

- **name**: JVS Toronto (legal: Jewish Vocational Service of Metropolitan Toronto)
- **resource_type**: `service_provider`
- **summary draft (caregiver-facing)**: JVS Toronto helps people with disabilities find and keep work. Most of their disability employment services are free and government-funded, including streams for people on ODSP and for young adults on the autism spectrum. Their year-long RiseAbility skills program is different — it charges a fee, and the fee is large, so ask about cost early.
- **address**: Al Green Resource Centre, Toronto · **phone**: 416-787-1151 · **email**: intake@jvstoronto.org
- **confidence**: HIGH

**Scope ruling, as instructed:** JVS Toronto is a **registered charity with mixed public funding** (Employment Ontario, ESDC grants on the federal open-grants register, ODSP Employment Supports), **not a private fee-only business**. The fee-for-service RiseAbility stream sits inside a charity — **IN SCOPE**. The "private fee-only businesses are out" rule does not bite here.

### Test 1 — independently verifiable entity
Legal name **Jewish Vocational Service of Metropolitan Toronto**, business/charitable number **107535015RR0001**. Independently listed as a member of the **Ontario Disability Employment Network**, on **211 Ontario** as an Integrated Employment Services provider, and as a recipient on the federal **open.canada.ca grants and contributions** register (including a 2025-2026 Q2 record).

### Test 2 — URLs loaded live 2026-08-19
| URL | Status (2026-08-19) |
|---|---|
| https://www.jvstoronto.org/riseability/ | 200 |
| https://www.jvstoronto.org/riseability-registration/ | 200 |
| https://www.jvstoronto.org/find-a-job/disability-employment-services/ | 200 |
| https://www.jvstoronto.org/service-category/people-with-disabilities/ | **404 — does not exist** |

### Test 3 — documented catchment (quoted)
- RiseAbility — **Toronto and York Region**.
- The free Employment Ontario / ODSP streams — **"must be resident of Ontario and eligible to work in Canada"**. So the free streams are **province-wide by eligibility**, not Toronto-bounded.

### Test 4 — in-population eligibility (QUOTED)
**RiseAbility — all three prior quotes RE-VERIFIED LIVE, all three hold**, and the registration page adds a fourth:
- **"18 years of age or older"**
- **"Diagnosed with developmental disabilities"**
- **"Able to commute to and from the program site"** — confirmed. This is the hidden screen-out: a young adult who cannot travel independently is excluded before anything else is assessed.
- plus: able to use supervised transportation for community outings (TTC or alternative).
Structure confirmed: **1-year in-person**, quarterly intake **January, April, July, October**, at Full-Time 5 days/wk, Part-Time 3 days/wk (Mon/Tue/Fri) or Part-Time 2 days/wk (Wed/Thu), 9:30 am–3:30 pm.

**★ THE BIGGEST MOVE IN THIS BATCH — THE RISEABILITY FEE SCHEDULE IS PUBLISHED AND IT IS LARGE:**
- **Package 1 (Full-Time): "Fees: $25,000"**
- **Package 2 (Part-Time): "Fees: $17,500"**
- **Package 3 (Part-Time): "Fees: $10,000"**
- **"A deposit of first and last months' fees will be required to secure the package of your choice. Monthly payment options are available for the remainder of the fee."**

This is decision-changing for a family. Ontario **Passport** funding runs on the order of ~$5,500/year for most recipients — so Passport covers roughly **a fifth to a half of the cheapest package**, and nowhere near the full-time one. Any suggestion that "Passport pays for RiseAbility" is misleading and we must not imply it.

**★ AND A CONTRADICTION INSIDE JVS'S OWN SITE:** the *Disability Employment & Inclusion Programs* page lists **RiseAbility with "Cost: Free"**, while the RiseAbility pages publish the $25,000/$17,500/$10,000 schedule. Both were loaded today. **This is the named PHONE question** — see below.

**The free, publicly funded disability streams — NEW, the prior evidence had not itemised them:**
- **Get Ready To Work** — **"Identify as having a disability. Not in school and not working full-time. Ontario resident, eligible to work in Canada. Actively looking for work."** · **Free**.
- **Specialized Employment Services (ODSP)** — **"Receiving ODSP supports, must be resident of Ontario and eligible to work in Canada. Open to individuals of legal working age."** · **Free**.
- **ASD Job Readiness Project** — **"Age 18 to 30, who have been diagnosed on the Autism Spectrum, including Asperger's, and are struggling to find or maintain employment."** · **Free, includes a paid work placement**, 6 months. Squarely in our population and a genuinely strong offer.
- **Al Green Resource Centre** — **"Individuals with learning or developmental disabilities. These programs require a referral from Developmental Services Ontario."**
- **Developing Work Connections** — **"Individuals 18 and older, with developmental disabilities."**
- **Youth: Community Choices for Success** — **"Individuals aged 18 to 29 with Dual Diagnosis"**.

So the honest shape is: **a free EO/ODSP-funded side and a paid side, in the same charity.** A family told only about RiseAbility is being shown the expensive door first.

### Test 5 — verifiable contact
416-787-1151 · intake@jvstoronto.org · program site: JVS Toronto Head Office, Al Green Resource Centre, Toronto.

### Test 6 — dated evidence of current operation
Federal **open.canada.ca** grants record under **2025-2026 Q2**; live quarterly intake calendar; ODEN membership listing. Note: **no 2025/2026 dated news item or annual report was located on jvstoronto.org itself** — the currency evidence is external (government funding register), which is arguably stronger.

### PHONE — the specific named question
**Does RiseAbility cost $25,000 / $17,500 / $10,000, or is it free?** JVS publishes both claims on pages that are simultaneously live. Ask on **416-787-1151**: (a) which is current; (b) whether any subsidy, sliding scale or Passport-topped arrangement exists; (c) whether the "Cost: Free" listing refers to a differently funded RiseAbility cohort. **Do not ship a fee statement for RiseAbility until this is settled** — publishing "free" would be a serious harm to a family that then commits, and publishing "$25,000" would wrongly scare off a family who qualifies for a funded seat. Everything else about JVS is shippable now.

---

## 4. SAAAC Autism Centre — **BUILD-RESOURCE** · confidence HIGH

- **name**: SAAAC Autism Centre
- **resource_type**: `service_provider`
- **summary draft (caregiver-facing)**: SAAAC is a Scarborough autism centre offering therapy, family support, art, camps and adult day programs. Despite its origins serving South Asian families, it is open to everyone, and it deliberately keeps a set of services free for families who cannot pay.
- **address**: Head Office 705 Progress Ave, Unit 63, Scarborough, ON M1H 2X1 · Birchmount Campus 1870 Birchmount Road, Scarborough, ON M1P 2J7 · **phone**: 416-289-0100 · **email**: info@saaac.org
- **confidence**: HIGH

### Test 1 — independently verifiable entity
Charitable registration **822333829RR0001** (published on site). Independently corroborated by a **Toronto Foundation** grantee profile and an **Autism Ontario** partner listing that carries the CARES program. Named as an **Ontario Autism Program** provider.

### Test 2 — URLs loaded live 2026-08-19
| URL | Status (2026-08-19) |
|---|---|
| https://saaac.org/programs/ | 200 |
| https://saaac.org/about/ | 200 |
| https://saaac.org/our-story/ | 200 |
| https://saaac.org/contact-us/ | 200 |
| https://saaac.org/program/saaac-cares/ | 200 |

### Test 3 — documented catchment (quoted)
Two different answers depending on the program, which is the useful nuance:
- The **centre** is physically Scarborough (both campuses), and independent description places it as **"located in Scarborough and caters to diverse communities across the GTA"**.
- **SAAAC CARES is NOT Scarborough-bounded** — it is **"Operating across Ontario with partners like SAAAC Autism Centre and Autism Ontario"**. A caregiver anywhere in Ontario can access CARES.

### Test 4 — in-population eligibility (QUOTED)

**★ THE TITLE TRAP IS SETTLED, AND IT SETTLES IN THE INCLUSIVE DIRECTION.** The name reads as a South Asian community gate; it is not one. From *Our Story*, verbatim mission: **"Making autism services equitable for all Canadians."** The page states the organisation **"began providing services to diverse newcomer communities"** as it grew and **"modified our mission to help make autism services equitable for ALL Canadians."** Vision: **"All individuals with autism in Canada have equal access to comprehensive, culturally responsive, and high-quality services..."** — *culturally responsive*, not culturally restricted. **A non-South-Asian family is eligible. Say so explicitly in any answer, because the name will otherwise put families off.**

**SAAAC CARES (the caregiver stream) — the strongest single finding here:**
- Eligibility, verbatim: **"Have a child diagnosed with Autism Spectrum Disorder (ASD)."** That is the whole gate — no income test, no diagnosis-of-the-caregiver test, no municipal boundary.
- Cost, verbatim: **"No cost"** — **"This program is generously supported by the Ministry of Children, Community, and Social Services."**
- 8-week group counselling for caregivers, peer-facilitated, **"serves over 200 families annually"**, **"offers multilingual access"**.
- Intake is two-step: register with SAAAC (intake form + speak to the Intake Team), then register for CARES separately.
- Award-recognised (CFPC / Canadian Psychiatric Association Collaborative Mental Health Care Award).
- **This is a caregiver-directed mental health service, free, province-wide, gated only on the child's diagnosis.** That is rare and directly serves the person asking us the question.

**The FREE vs FEE split — the load-bearing distinction, as far as it is published:**
- **Free (ministry-funded):** SAAAC CARES; Urgent Response Services; Entry to School; and OAP-funded services generally.
- **Core Clinical Services:** ABA Therapy, Speech-Language Therapy, Occupational Therapy, Case Management, Urgent Response Services.
- **Arts:** Visual Arts — Children's Foundations (7–12), Youth Foundations (13–20), Adult Foundations (21+), Advanced.
- **Camps & Recreation:** Healthy Living, Fit & Fun, **Living'N'Learning Adult Day Program (21+)**.
- Age bands used by the catalogue filter: Preschool 1.5–6 · Primary-Junior 7–12 · Teens 13–20 · Adults 21+. **All inside our 0–65 population.**
- **HONEST GAP: the programs catalogue publishes NO ELIGIBILITY PROSE for the individual clinical programs, and does not label each one free or fee on the page itself.** The page says only: **"Can't find what you are looking for? Please contact our Centre and we will be happy to answer your questions."** So we can state the CARES free/eligibility facts with confidence and must route everything else to intake rather than asserting a price.

### Test 5 — verifiable contact
705 Progress Ave Unit 63, Scarborough M1H 2X1 · 1870 Birchmount Rd, Scarborough M1P 2J7 · 416-289-0100 · info@saaac.org · **"By Appointment Only"** · **"Our team will aim to respond to your inquiry within 24-48 hours."**

### Test 6 — dated evidence of current operation
**"© SAAAC Autism Centre 2026"** re-verified live. **2026 Walk-A-Thon raised over $143,000** — corroborated by a *Walk-A-Thon 2026 | Every Step Counts* video and SAAAC's peer-to-peer fundraising site. Currency **confirmed for 2026**, the freshest of the batch alongside WoodGreen.

### Gaps
- Per-program fee amounts are not published; only CARES is explicitly "No cost".
- No per-program eligibility prose outside CARES.

---

## 5. Strides Toronto — **BUILD-RESOURCE** · confidence HIGH

- **name**: Strides Toronto
- **resource_type**: `service_provider`
- **summary draft (caregiver-facing)**: Strides Toronto runs autism and developmental services for children, youth and young adults in Toronto's east end and Scarborough, including some of the only respite left in the city — Saturday programs, after-school, and cover for March break, summer and school closure days. Some of it is free through the Ontario Autism Program; the respite and after-school programs charge a session fee.
- **address**: 100 Consilium Place, Suite 600, Toronto, ON M1H 3E3 · programs at 184 Galloway Road, Toronto · **phone**: 416-438-3697 (option 1 for Autism and Developmental Services) · **email**: contactus@stridestoronto.ca
- **confidence**: HIGH

### Test 1 — independently verifiable entity
**"Charity Registration No. 87040 9489 RR0001"**, published on site. Formed by the merger of **Aisling Discoveries + East Metro Youth Services** — confirmed. Independently corroborated as **"Lead Agency for Infant, Children and Youth Mental Health" since 2015** (an MCCSS designation), and carried on **211 Ontario** and **torontocentralhealthline**.

### Test 2 — URLs loaded live 2026-08-19 — **BOTH DOMAINS, as asked**
| URL | Status (2026-08-19) |
|---|---|
| https://stridestoronto.ca/ | 200 |
| https://stridestoronto.ca/programs-services/autism-and-developmental-services/ | 200 |
| https://stridestoronto.ca/reports-policies/ | 200 |
| https://stridestoronto.ca/wp-content/uploads/2025/04/Operational-Plan-2025-2026.pdf | 200 |
| **https://stridestorontoautismservices.ca/** | **200** |
| https://stridestorontoautismservices.ca/programs-services/ | 200 |
| https://stridestorontoautismservices.ca/program-service/galloway-saturday-program/ | 200 |
| https://stridestorontoautismservices.ca/program-service/galloway-school-break-program/ | 200 |

**★ THE 2026-08-18 TLS FAILURE IS DIAGNOSED, AND IT IS NOT A DEAD SITE.** `stridestorontoautismservices.ca` returns **HTTP 200** today and served content. The certificate is **valid** (`CN=stridestorontoautismservices.ca`, issued by *Go Daddy Secure Certificate Authority - G2*), but **the server ships an INCOMPLETE CHAIN — it omits the GoDaddy intermediate**, producing `unable to get local issuer certificate` / `unable to verify the first certificate`. Clients carrying the intermediate (curl on macOS, browsers with AIA fetching) succeed; strict clients that will not chase the issuer — including WebFetch — fail.

Consequences we should act on: **(a)** yesterday's "TLS failed" was a client-side artifact, not a disappearance — no archive lookup needed, the site never went away; **(b)** this is a *persistent server misconfiguration*, so any automated freshness checker we run will keep flagging this host as broken. Fetch it through `r.jina.ai` or with a full-trust-store client. Both domains are live and **both should be carried**.

### Test 3 — documented catchment (quoted)
- Organisation-level: **"Toronto's east end"**.
- Autism and Developmental Services specifically: **"Various Scarborough locations"**; the respite/after-school programs run at **184 Galloway Road, Toronto** (Scarborough).
So: **East Toronto / Scarborough — CONFIRMED**, as the prior evidence suspected.

### Test 4 — in-population eligibility (QUOTED)

**★ THE RESPITE PICTURE MOVED — the prior "Youth Respite, 12–18" is not one program, it is a family of four, and one of them reaches to 35.**

**Galloway Saturday Respite Program** — the headline correction:
- Ages, verbatim: **"youth aged 12 to 18 and adults aged 18 to 35"** — **NOT 12–18. It runs to 35.** For a Toronto family with a young adult past school age this is one of very few open doors.
- Eligibility, verbatim: **"Must have an ASD diagnosis and/or developmental disability"**
- **"accessible relief services"** that **"promote the development of both social and life skills"**
- **Fee: "$90.00 a session"** · alternate Saturdays, **10 AM – 4 PM** · 184 Galloway Road
- **No referral needed** — call **416-438-3697** (option 1), book an intake appointment, complete paperwork with support available. **An open, self-referral front door.**

**Galloway School Break Program** — this is the March-break/summer/closure-day cover:
- Ages **"12 – 18"** · **"Must have an ASD diagnosis and/or developmental disability"**
- Covers, verbatim: **"service during school holidays, March Break, and an 8-week summer program"**, with **"community access, outings, physical activities, and skill development"**
- **Fees: "$50.00 a session/$250.00 a week"** · 184 Galloway Road · same self-referral intake · 4:1 ratio

**The full Autism and Developmental Services catalogue (from the autism-services domain):**
- *OAP Core Clinical, fee-based:* 1-to-1 Centre-Based ABA (0–18) · Group-based ABA (0–18) · ABA Behaviour Consultations (0–18)
- *Ministry-funded OAP, free:* Foundational Family Services (0–18) · **Caregiver Mediated Early Years Services (12–48 months)** · Entry to School (3–6) · Urgent Response Services (0–18)
- *Developmental Services, fee-based:* Galloway After School Program / GASP (12–18) · AYCES After School (12–18, for youth with high-functioning autism) · **Galloway Saturday Respite (12–35)** · AYCES Saturday (12–18) · Galloway School Break (12–18) · AYCES School Break (12–18)
- *Adult day program:* **AAIMS — Adults Achieving Independence through Motivation and Skill (18–35)**

**Every age band falls inside our 0–65 population**, and the 12–35 respite plus the 18–35 AAIMS day program are the two that reach the hardest-to-serve group.

Note the parent-domain page is vague by design — **"Age eligibility vary by program"**, **"Eligibility criteria vary by program"**, **"Fees vary by program. Many programs are free funded by the OAP."**, **"Referral details vary"**. **The real detail lives only on the autism-services domain** — which is exactly the domain that fails strict TLS. That is why yesterday's failure cost us the eligibility prose.

### Test 5 — verifiable contact
100 Consilium Place, Suite 600, Toronto, ON M1H 3E3 · 416-438-3697 · fax 416-438-7424 · contactus@stridestoronto.ca · program site 184 Galloway Road, Toronto.
*(An independent source mentions a 2025 office move and cites Suite #102 at the same 100 Consilium Place address; the site itself says Suite 600. Minor, unresolved — use Suite 600 as published.)*

### Test 6 — dated evidence of current operation
**`Operational-Plan-2025-2026.pdf`, hosted at `/wp-content/uploads/2025/04/`, loaded live today at 200** — a dated, self-published operating document for the current fiscal year. Plus a 2025 Audited Financial Statement on the reports page, and a stated 2025/26 plan to refine outreach for **Autism and Developmental Services**, What's Up Walk-in, and One Stop Talk. Note the **news page carries no 2025/2026 items** — the currency evidence is the reports page, not the newsroom.

### Toronto respite context (why this item matters more than its size)
Toronto has had **no respite-matching registry since 2025-04-01**. Surviving agency respite capacity is therefore what families actually get, and Strides publishes **concrete ages, concrete fees, and a no-referral intake** for four respite/after-school programs. Carry the fee amounts — a family needs to know it is $50–$90 a session before they call.

---

## 6. Bob Rumball Foundation for the Deaf — **BUILD-RESOURCE** · confidence MEDIUM-HIGH

- **name**: Bob Rumball Foundation for the Deaf (campus: Bob Rumball Canadian Centre of Excellence for the Deaf)
- **resource_type**: `service_provider`
- **summary draft (caregiver-facing)**: Bob Rumball supports Deaf and hard-of-hearing adults who also have a developmental disability, with housing, day programs, community support and parent relief — all delivered in sign language rather than through an interpreter. Adult residential support is arranged through Developmental Services Ontario; other streams you can contact directly.
- **address**: 2395 Bayview Ave., North York, ON M2L 1A2 · **phone**: 416-449-9651 · **TTY**: 416-449-2728 · fax 416-449-8881
- **confidence**: MEDIUM-HIGH (high on entity/contact/currency; the eligibility prose comes from funder directories, not the org's own site)

**★ CATEGORY HOLE CONFIRMED FILLED.** No Deaf-serving organisation is carried in our Toronto data at all. This closes that gap, and it closes it with the *right* kind of organisation — the in-scope core is not "services for Deaf people" generally but **Deaf adults who ALSO have a developmental disability**, which is precisely a population that falls between two service systems and gets served badly by both.

### Test 1 — independently verifiable entity
**"Charitable Registration: 892423740 RR0001"** — published on site, **matches the number in the brief exactly**. Independently listed on **211 Central**, **211 Ontario**, **torontocentralhealthline**, **hipinfo.ca**, and Peel's community directory. **MCCSS-funded** status is corroborated by the ODSP requirement and DSO registration route in the funder directory records.

**Name nuance confirmed:** the charity is the **Bob Rumball Foundation for the Deaf**; the campus/operating name in every directory record is **Bob Rumball Canadian Centre of Excellence for the Deaf**. Carry both — a family will meet either.

### Test 2 — URLs loaded live 2026-08-19
| URL | Status (2026-08-19) |
|---|---|
| https://bobrumball.org/ | 200 |
| https://bobrumball.org/adult-developmental-services/ | 200 |
| https://www.torontocentralhealthline.ca/displayservice.aspx?id=166505 (Adult Residential) | 200 |
| https://www.torontocentralhealthline.ca/displayservice.aspx?id=166506 (Adult Community Programs) | 200 |
| https://211central.ca/record/82475255/ | 200 but **"Resource Not Found"** — record retired/moved |
| https://211central.ca/record/93014105/ | 200 but **"Resource Not Found"** — record retired/moved |

Note the two 211 Central record URLs return **HTTP 200 with a "Resource Not Found" body** — a soft 404. Do not carry those two as citations; the torontocentralhealthline records carry the same content and load properly.

### Test 3 — documented catchment (quoted)
**Differs by stream, and this is the important part:**
- **Adult Residential Services** — area served **"Toronto"**, with services also available in **Milton**.
- **Adult Community Programs** — area served **"Ontario"**. Province-wide, not Toronto-bounded.

**Which streams are Toronto and which are not, as asked:**
- **TORONTO** — Adult Developmental Services (residential, community participation, virtual/day program, respite and parent relief), EarlyON child and family centre, Sign Language & Adult Education. Main campus 2395 Bayview Ave, North York.
- **NOT TORONTO** — **Deaf Long Term Care, 1 Royal Parkside Drive, Barrie**; **Deaf Camp, 236 Blackstone Crane Lake Rd, Parry Sound**; Adult Residential also operates in **Milton**.
- Per the rule, the out-of-Toronto streams are fine to note, and **Adult Community Programs is IN because its catchment is Ontario-wide and therefore includes Toronto**.

### Test 4 — in-population eligibility (QUOTED)

**The org's own page does NOT publish eligibility.** Stating it plainly: on `bobrumball.org/adult-developmental-services/` there is a service description — services are for **"Deaf, deafened and Hard of Hearing individuals who also have a developmental disability and/or dual diagnosis"** and the mission **"We provide care and opportunities in a communication-rich environment that enhances the quality of life of the Deaf community."** — but **NO ELIGIBILITY CRITERIA, AGES, CATCHMENT, FUNDER, REFERRAL ROUTE OR FEES ARE PUBLISHED ON THE ORGANISATION'S OWN PAGE.**

**The eligibility prose exists only in the funder/directory records**, and it is specific:
- **Adult Community Programs** — **"Deaf or hard of hearing adults 18-65 years with a developmental delay * must be receiving Ontario Disability Support Program (ODSP) benefit"**. Area served **"Ontario"**. Fees **"Vary per service"**. Application **"Email, call, fax, or drop-in"**. Phone **416-993-7008** (a *different* number from the main line). **Last Updated: December 16, 2025.**
- **Adult Residential Services** — **"Deaf adults 18-65 years with developmental disabilities"**. Area served **"Toronto"**. Fees **"Vary per program"**. Application **"Email, call, fax, or drop-in"**. Individuals must be **deemed eligible and registered with Developmental Services Ontario (DSO)**. **Last Updated: December 16, 2025.**

**Two hidden gates worth carrying, both easy to miss:**
1. **The ODSP requirement on Adult Community Programs.** A Deaf adult with a developmental disability who is not on ODSP is screened out of that stream. This is an income-program prerequisite acting as a service gate — exactly the kind of thing families discover only after applying.
2. **The 18–65 ceiling.** Both adult streams stop at 65 — which lines up almost exactly with our 0–65 population bound, so everything here is in-population.

Sub-programs under Adult Developmental Services: **Residential Services · Community Participation Supports · Virtual and Day Program · Respite and Parent Relief**. The **respite/parent relief** limb is notable given the Toronto respite shortage — and it is *signing* respite, which effectively does not exist elsewhere in the city.

Organisation-wide the site claims service **"from 0 to 109"**; Seniors' Services is **age 59+** and partly outside our band.

### Test 5 — verifiable contact
2395 Bayview Ave., North York, ON M2L 1A2 · Tel 416-449-9651 · **TTY 416-449-2728** · Fax 416-449-8881 · Reception Mon–Fri 8:30 am–5:30 pm · Adult Community Programs direct line **416-993-7008**. **All contact details in the brief re-verified correct.** Carrying the **TTY** number is not optional for this org.

### Test 6 — dated evidence of current operation
- **ASL Adult Immersion Summer Camp 2026**, with an **Early Bird rate of $975 and a deposit deadline of July 13, 2026** — a dated, forward-looking, priced 2026 offering.
- **EarlyON programming scheduled for July and August 2026**, Tuesday–Saturday, including a "Getting Ready for Kindergarten" workshop with Toronto Public Health.
- Directory records **last updated December 16, 2025**.
Currency **confirmed for 2026**.

### Gaps (named, honestly)
- **Eligibility, fees and referral route are absent from the organisation's own website** and sourced from 211/healthline directories. Directory records can lag. Flag for a phone confirmation on the next refresh pass, though not blocking.
- **Fees are "vary per program"/"vary per service" everywhere** — no amounts published for any Bob Rumball adult stream.
- The ASL adult education stream is fee-for-service; it is inside a charity, so in scope, but it is adult education rather than a disability support and probably should not be carried as a disability row.
