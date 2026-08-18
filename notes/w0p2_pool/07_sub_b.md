# Toronto DSO agency verification — sub-batch B (items 1–13)
Verification pass date: 2026-08-18. Source list: DSO Toronto Region agency list (2021 Wayback capture).
Status: IN PROGRESS — re-saved as work proceeds.

---

## 5. The Salvation Army Broadview Village (Toronto) — **OPERATING** (confidence: HIGH)

**TLS note:** `https://broadviewvillage.ca/` serves an **EXPIRED TLS certificate** (curl error 60). The site itself is fully live and current — fetched with `curl -k`. This is a cert-hygiene failure, not a closure. Browsers will show an interstitial; worth flagging to users.

**What it is:** "Broadview Village is a Ministry Unit of The Salvation Army providing supports and services across the Greater Toronto Area for adults with developmental disabilities and/or struggling with mental health challenges, through Housing, Residential, Day Supports and Spiritual Care." (home page)

**Catchment (their words):** "across the Greater Toronto Area"; residential: "The Salvation Army Broadview Village supports people with a developmental disability in established communities within the Greater Toronto Area." Campuses in Toronto, North York, plus a rural Glencairn campus.

**Disability hook — ELIGIBILITY PROSE (quoted from /admission-information/):**
- *Residential & SIL Supports* — "Individuals eligible for admission: ◾ Have a developmental disability ◾ Are over 18 years old and receiving ODSP". "Funded Vacancies – Application for admission must be made through the DSO process: Link to DSO"
- *Respite Supports* — "Have a developmental disability ◾ Are over 18 years old and receiving ODSP"
- *Community Engagement and Pre-Employment (CEPE)* — "Have a developmental disability ◾ Are over 18 years old and receiving ODSP"
- *Booth Supportive Services* — **NOT a developmental-services program.** "To be eligible to receive supports, you must: ◾ Have a mental health diagnosis provided by a medical practitioner or a clinical psychologist. For the Concurrent Disorders Supportive Housing Program (CDSH), must have Mental Health diagnosis and struggling with Addictions ◾ Have experienced homelessness and have recently been housed, or you are in the process of being housed ◾ Be willing to work with a Caseworker / Counsellor … ◾ Are 18 years of age or older"
- *Transitional Employment Program (TEP)* and *P.L.U.S.* — "Have a mental health diagnosis provided by a medical practitioner or a clinical psychologist. ◾ Are 18 years of age or older" (mental health, not DS)
- **TRAP CONFIRMED:** the ODSP-receipt requirement on the DS streams is a real gate beyond "has a developmental disability."

**Ages:** 18+ on every stream.

**Cost / funding:** Mixed and explicitly stated. BVEP day program: "This program is partially funded by MCCSS Government funding as well as revenues generated from the Fee for Service Program (a purchase of service option where Individuals may use their **Passport Funding, ODSP, Respite or other appropriate funding** to access services)." Residential funded vacancies are MCCSS/DSO-allocated. Respite and CEPE admission is explicitly "Application for Fee for Service admission".

**Intake:** Residential/SIL funded vacancies → **DSO** ("Application for admission must be made through the DSO process"). Fee-for-service respite/CEPE → direct to Sr. Day Program Manager.

**Contact (from /admission-information/ and /contact-us/):**
- Main: 416-425-1052
- Sr. Day Program Manager Séamus Harraher — 416-425-1052 ext. 277 (day/respite/CEPE); 416-693-2116 ext. 214 (Booth/TEP/PLUS) — seamus.harraher@salvationarmy.ca
- Main Campus: 1132 Broadview Avenue, Toronto, ON M4K 2S5
- Railside Campus: 150 Railside Road, North York, ON M3A 1A3
- Tycos Campus: 120 Tycos Drive, North York, ON M6B 1V9
- Glencairn Campus: 998614 Mulmur–Tosorontio Town Line, Glencairn, ON L0M 1K0
- Charitable Registration number: 10795 1618 RR0014

**Currency evidence (DATED):**
- Page schema `dateModified` on the home page: **2025-10-22**.
- Site footer: "Copyright © 2026".
- **Letter of Compliance for Salvation Army Toronto, February 28 2025** hosted at `/wp-content/uploads/2025/03/Letter-of-Compliance-for-Salvation-Army-Toronto_February-28-2025.pdf` — a compliance letter is exactly the MCCSS-inspection artifact you want.
- Current home-page news item: Broadview Village joining OCSA for Community Support Services Month / Adult Day Program Week.
- Active job postings page.

**URLs loaded:** https://broadviewvillage.ca/ — LOADED-OK (via `curl -k`; **expired cert**) · /admission-information/ · /housing-and-residential/ · /day-programs/ · /contact-us/ · /funders-and-partners/ — all LOADED-OK (curl -k). Note: `-k` was required for every one; plain WebFetch/curl fails.

**Confidence:** HIGH — dated compliance letter (Feb 2025), 2025 page modification, explicit DSO intake language, explicit MCCSS funding language.

---

## 6. The Salvation Army Booth Centre (Toronto) — **NO developmental-services program; the "Booth" program is mental-health/homelessness** (confidence: HIGH for the program characterization; MEDIUM on whether the DSO list meant this program)

The Salvation Army "Booth" name in Toronto now appears as **Booth Supportive Services**, run **under Broadview Village** (it is a page in the Broadview Village menu, staffed by the same Sr. Day Program Manager). Its published eligibility is squarely mental health + homelessness, with **no developmental-disability route**:

> "To be eligible to receive supports, you must: ◾ Have a mental health diagnosis provided by a medical practitioner or a clinical psychologist. For the Concurrent Disorders Supportive Housing Program (CDSH), must have Mental Health diagnosis and struggling with Addictions ◾ Have experienced homelessness and have recently been housed, or you are in the process of being housed … ◾ Are 18 years of age or older" (/admission-information/)

Program description: "Booth Supportive Services is a brokerage case management program that provides intensive supports while working alongside clients (adults 18+) that have experienced chronic homelessness and who have mental health challenges/addictions. BSS utilizes the evidence-based model Critical Time Intervention…" (/housing-and-residential/)

**Read-through:** if the 2021 DSO list carried "Salvation Army Booth Centre" as a Toronto DS agency, the DS capacity today sits under **Broadview Village**, not under a separate Booth entity. Treat "Booth Centre" as **absorbed/re-scoped**: contact 416-425-1052.
Intake: referral to Séamus Harraher, 416-693-2116 ext. 214.
Currency: same 2025/2026 evidence as item 5.
**Confidence:** HIGH that Booth Supportive Services is not a DS program. MEDIUM that this fully accounts for the historical listing.

---

## 8. Surex Community Services — **DOMAIN LOST / SITE GONE** (investigation continuing)

`surexcs.com` now resolves to a **HugeDomains "SureXcs.com is for sale"** parking page (HTTP 404 from Kestrel on the root path; the for-sale page renders). Domain has been released. Registry/charity checks in progress — see final version of this file.

---

## 2. Muki Baum — **ORIGINAL DOMAIN DEAD** (investigation continuing)

`mukibaum.com` and `www.mukibaum.com` both resolve to **185.53.179.128** (a parking IP), return **HTTP 410 Gone** over plain HTTP, and fail TLS entirely (`SSL_ERROR_SYSCALL`) — i.e. the domain is parked, not served. `mukibaum.ca` **does not resolve** (NXDOMAIN). Current entity search in progress.

---

## 4. Participation House Toronto — **DOMAIN DOES NOT RESOLVE** (investigation continuing)

`participationhousetoronto.org` → NXDOMAIN. Investigation in progress.

---

## 1. Montage Support Services — **OPERATING** (confidence: HIGH)

**What it is:** "Montage Support Services delivers person-inspired services to people who require diverse supports." Residential (Community Homes) + person-inspired planning + innovative/fee-for-service supports + respite + employment/supported independent living for adults with developmental disabilities.

**Catchment:** Toronto / Metropolitan Toronto area (legal charity name references Metropolitan Toronto). *Needs a tighter quote — see follow-ups.*

**Disability hook:** home page does not publish eligibility prose; services framed around "people who require diverse supports" (developmental disability sector). **GAP — eligibility prose not obtained from the home page.**

**Ages:** not published on the home page (adults implied).

**Cost/funding:** both — donations plus an explicitly named **"Innovative Supports (fee-for-service)"** stream alongside MCCSS-funded community homes.

**Intake:** contact page only; funded residential in this sector routes via DSO.

**Currency evidence (DATED):** fundraising event **"Gone Country" scheduled SEPTEMBER 27th, 2026**; current CEO blog (August); Instagram post "1 day ago"; live Careers page.

**URLs loaded:** https://montagesupport.ca/ — LOADED-OK.

**Confidence:** HIGH that it operates (a 2026-dated event + current social + careers). MEDIUM on program detail — eligibility/ages/fees not captured.

---

## 3. New Leaf: Living and Learning Together — **OPERATING, but based in YORK REGION, not Toronto** (confidence: HIGH operating / MEDIUM on Toronto catchment)

**What it is:** supportive living community for adults with developmental disabilities, rural property + multiple group homes.

**Catchment (their words):** **York Region, Ontario** — primary site Queensville. **This is a catchment flag:** a Toronto DSO listing for New Leaf would be cross-boundary. Do not carry it as a Toronto-catchment agency without a Toronto-specific statement.

**Disability hook:** site describes serving "adults with developmental disabilities"; **no explicit eligibility prose published** — GAP.

**Ages:** adults; no numeric range published.

**Cost/funding:** MCCSS affiliation indicated; structure not detailed.

**Intake:** French-language service referrals go through "Services de l'Ontario pour les personnes ayant une déficience intellectuelle" (= DSO). So **DSO-routed**.

**Contact (home page):** Phone (905) 478-1418 · Fax (905) 478-8102 · contactus@newleaf.ca · 19601 Leslie Street, P.O. Box 230, Queensville, ON L0G 1R0

**Currency evidence (DATED):** footer "© 2026"; active "Advance Your Career" recruitment for Direct Support Professionals.

**URLs loaded:** https://newleaf.ca/ — LOADED-OK.

**Confidence:** HIGH operating. MEDIUM–LOW that it belongs on a *Toronto* list.

---

## 11. Variety Village (Toronto) — **OPERATING** (confidence: HIGH)

**What it is:** "Toronto's leading inclusive community hub for fitness, recreation, and adaptive sports" — 168,000 sq ft accessible facility, 70+ years.

**Catchment:** Toronto (Scarborough). Facility-based, so catchment = whoever can travel to 3701 Danforth Ave.

**Disability hook:** framed as "people of all ages and abilities" / "every age, ability, and stage of life" — **inclusive, NOT disability-gated.** No disability eligibility test published. This matters: it is an *open-to-all adapted-recreation* facility, not an MCCSS developmental-services agency.

**Ages:** "kids to seniors."

**Cost / fee:** **fee-for-service membership** (not MCCSS-funded developmental services). "50+ weekly fitness classes (many free)." Fee schedule not on the landing page — GAP.

**Intake:** self-registration via the Community Portal — varietythechildrenscharityontario.my.site.com/s/registration — or phone/email.

**Contact:** 3701 Danforth Avenue, Scarborough, ON M1N 2G2 · (416) 699-7167 · info@varietyontario.ca · Mon–Fri 6am–10pm (home page).

**Currency evidence (DATED):** Fall program registration dates **September 2–4, 2026**.

**URLs loaded:** https://varietyvillage.ca/ — LOADED-OK.

**Confidence:** HIGH.

---

## 13. LIGHTS (Community Living Toronto) — **OPERATING** (confidence: MEDIUM)

**What it is:** a housing/independent-living support program established 2010, "in partnership with Community Living Toronto," that "empowers and provides networking opportunities and interim funding for families" of people with intellectual disabilities pursuing independent living. Supports: start-up funding, life planning, budget determination, help completing funding proposals, networking.

**Catchment:** Toronto-based, Ontario-facing.

**Disability hook:** people with **intellectual disabilities** pursuing independent living; **eligibility prose not published on the landing page** — visitors are told to contact. GAP.

**Ages:** not published.

**Cost/funding:** provides **interim funding** to families who "cannot afford the start-up process of independent living." Amounts not published. Runs under Community Living Toronto's charitable registration 10769 4143 RR0001.

**Intake:** five-step process starting "START THE PROCESS"; contact required.

**Contact:** 20 Spadina Road, Toronto, ON M5R 2S7 (home page).

**Currency evidence:** **WEAK — no 2025/2026 date found on the landing page.** Needs a dated artifact before this can be called HIGH.

**URLs loaded:** https://lights.to/ — LOADED-OK.

**Confidence:** MEDIUM — page is live and coherent but carries no date evidence.

---

## Items still open at this save: 2, 4, 7, 8, 9, 10, 12
