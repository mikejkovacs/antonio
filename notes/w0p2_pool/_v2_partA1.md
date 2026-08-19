# W0 Part 2 — Toronto pool, verification batch A1 (6 items)

Verifier run date: **2026-08-19**. All HTTP statuses below observed on 2026-08-19 unless noted.
Bar: the six tests (entity / URLs live today / documented catchment / in-population match via quoted prose / verifiable contact / dated 2025-26 evidence of operation).
Scope reminder: Ontario, care receivers aged 0–65. Title trap is measured — eligibility never inferred from a name.

Status: COMPLETE — all 6 items verified. Summary table at the foot of the file.

---
## 1. ARCH Disability Law Centre — VERDICT: **ALREADY-CARRIED** (and the province-wide question is SETTLED: province-wide, NOT a Toronto row). Confidence **HIGH**.

**Repo status:** already in `data/local_resources.csv` as `loc_arch`, `jurisdiction=provincial_on`, `geography_type=province`, `resource_type=advocacy_legal`, `serves_municipalities` empty, `last_verified_date=2026-06-02`, confidence high. **Do NOT author a Toronto row.** The existing row's characterisation ("province-wide specialty disability-rights legal clinic… does NOT handle routine individual ODSP appeals") is confirmed correct by today's evidence.

### The critical question, settled with quotes
- ARCH's own About page: it is *"a specialty legal clinic that practices exclusively in disability rights law"*, dedicated to advancing the rights *"of persons with disabilities in Ontario"*, and it provides Summary Advice and Referrals *"directly to persons with disabilities from across Ontario"*.
- ARCH's own eligibility line (legal-services page, verbatim): **"All persons with disabilities who reside in Ontario can access ARCH's Summary Advice and Referral service."** — that is a province-wide catchment stated by the org itself, not a Toronto catchment.
- Legal Aid Ontario / healthline characterisation: LAO-funded, and the provincial healthline registries classify it as **"Specialty Community Legal Clinic"** (northeasthealthline.ca record 132332 — i.e. a NORTH-EAST Ontario healthline carries it, which is itself proof of province-wide reach; a Toronto-only clinic would not appear there). It is also listed in 211 Ontario North (record 69794066, Timmins search) and Hamilton Public Library's Red Book.
- Conclusion: ARCH is a **province-wide specialty clinic** authored once at the provincial tier. Its Toronto street address is its head office, not its catchment.

### Test 1 — Independently verifiable entity
Incorporated 1979 (ARCH's own About page: "Since its incorporation in 1979"). Funder listing: primarily funded by **Legal Aid Ontario**, and LAO's directory carries it (www-legacy.legalaid.on.ca clinic listing, place=600150). Also carried by third-party registries: northeasthealthline.ca, 211 Ontario North, HPL Red Book, CRWDP partner listing. Charitable registration number NOT published on the site — **GAP** (entity is nonetheless independently verifiable via the LAO funder listing, which is a stronger proof than a BN for this purpose).

### Test 2 — URLs loaded today (2026-08-19)
- `https://archdisabilitylaw.ca/about/` — **200**, loaded 2026-08-19.
- `https://archdisabilitylaw.ca/legal-services/` — **200**, loaded 2026-08-19.
- `https://archdisabilitylaw.ca/contact/` — **200**, loaded 2026-08-19. (NB `https://archdisabilitylaw.ca/contact-us/` → **404**; the live path is `/contact/`. The repo row carries no contact_url, so nothing to repoint, but do not add `/contact-us/`.)

### Test 3 — Documented catchment (quoted)
**"All persons with disabilities who reside in Ontario can access ARCH's Summary Advice and Referral service."** Province of Ontario. Toronto is included but is not the boundary.

### Test 4 — In-population match (Ontario, 0–65)
Eligibility prose is disability-gated and not age-gated: any person with a disability resident in Ontario. Subject-matter list, verbatim from the legal-services page: accessibility laws, **attendant/PSW services**, discrimination/human rights, access to services, workplace accommodation, **primary/secondary education**, post-secondary education, service animals, transportation, and **decision-making rights (including supported decision-making and removing a guardianship)**. Education + decision-making + attendant services are squarely the 0–65 care-receiver population. IN.

### The limits-of-service prose (the caregiver-critical bit)
Two explicit limits, from ARCH's own pages:
1. **"ARCH does not advise employees who are members of a union."** (verbatim)
2. For **landlord-and-tenant or ODSP matters**, the page directs people to their **local community legal clinic** instead of ARCH. So: ARCH does NOT run routine individual ODSP appeals; a Toronto family with an ODSP denial goes to their neighbourhood community legal clinic, not ARCH.
Beyond summary advice, ARCH's casework is **precedent-setting / test-case litigation** (provincial and federal courts and tribunals, up to the Supreme Court of Canada), plus law reform and public legal education — i.e. it selects cases for systemic impact, so an individual should expect advice + referral, not representation, in the ordinary case.

### Test 5 — Verifiable contact (verbatim from /contact/)
- Address: **55 University Avenue, Toronto, Ontario, M5J 2H7** (repo row says "55 University Ave, Suite 1500" — suite not restated on the current page; the street address and postal code MATCH, so no move, no correction needed).
- Telephone: **416-482-8255**; Toll-free **1-866-482-2724** (matches repo).
- TTY: **416-482-1254**; TTY toll-free **1-866-482-2728**. Fax 416-482-2981 / toll-free 1-866-881-2723.
- Office hours: **"ARCH's office hours are: 9:00 AM to 5:00 PM, Monday to Friday."**
- **Summary advice line quirk worth carrying:** *"ARCH's telephone summary advice and referral service is closed between 1:00 PM and 2:00 PM each day, and all day on Mondays."* A caregiver who phones on a Monday gets nothing and will conclude the service is dead. Not currently in the repo row.
- After-hours: ARCH directs urgent callers to the **Law Society Referral Service, 1-855-947-5255 (416-947-5255 in the GTA)**.

### Test 6 — Dated evidence of current operation
Copyright **©2026 ARCH Disability Law Centre** on the live About page; a **2025**-dated third-party writeup of ARCH's free legal advice service (Carleton PANL, carleton.ca/panl/2025/…). MEDIUM-strength — the About page's own "last modified" stamp reads January 6, 2022. Not a blocker for an already-carried row, but the strongest available artifact is the 2026 copyright + a 2025 external notice rather than an ARCH-published 2026 item. **Named gap.**

### Field-ready facts (for an UPDATE to `loc_arch`, not a new row)
- resource_type: `advocacy_legal` (unchanged, correct)
- Suggested additions to the existing row: direct line **416-482-8255**; TTY **416-482-1254**; the summary-advice hours limitation (**closed 1–2 PM daily and ALL DAY Monday**); the union-member exclusion; the Law Society Referral Service after-hours fallback (1-855-947-5255).
- Suggested contact_url: `https://archdisabilitylaw.ca/contact/` (NOT `/contact-us/`, which 404s).
- last_verified_date → 2026-08-19.

---

## 3. The Direct Funding Program (self-managed attendant services) — VERDICT: **BUILD — MISSING PROVINCIAL/CORE PROGRAM ROW**. Confidence **HIGH**.

> ### ⚠ FLAG: WE DO NOT CARRY THIS PROGRAM.
> `grep -ril "direct funding" data/` returns exactly ONE file, `data/program_interactions.csv`, and the only hit is the string "(Ontario, direct funding)" inside the **HVMP × HATC** interaction row — an unrelated coincidental phrase. There is **no `prog_direct_funding` row in `data/programs.csv`**, no attendant-services program row, and no CILT resource row. This is a **province-wide, Ministry-of-Health-funded entitlement-style program for people with permanent physical disabilities aged 16+, and it is absent from Layer 1.** For a Toronto family whose 17-year-old has a permanent physical disability, this is one of the highest-value things in the landscape (it buys up to ~212 hours/month of attendant care and makes the person the employer). It is also the program that explains the ASAC front door for items 2 and 6 below. Author it at the **provincial/core tier**, not as a Toronto row.

### Test 1 — Independently verifiable entity/program
Funded by the **Ontario Ministry of Health**; administered by the **Centre for Independent Living in Toronto (CILT), Inc.** in partnership with the **Ontario Network of Independent Living Centres (ONILC)**. Corroborated independently by multiple ILRCs that carry the program page for their own regions (Thunder Bay ILRC, RISE/risercil.ca, Niagara Centre for Independent Living) and by the Toronto Central Healthline record.

### Test 2 — URLs loaded today (2026-08-19)
- `https://www.dfontario.ca/` — **200**, loaded 2026-08-19. (Program's own site.)
- `https://www.dfontario.ca/df_public/df_application_guide_march_2025_en.pdf` — **200** via `https://r.jina.ai/…`, loaded 2026-08-19. **Discrepancy to note:** the filename says `march_2025` but the document's own masthead reads **"May 2023 (8th edition)"**. Treat the CONTENT as 2023-vintage-with-a-2025-posting; the figures below are from that guide.
- `https://www.torontocentralhealthline.ca/displayservice.aspx?id=186326` — **200**, loaded 2026-08-19 ("Centre for Independent Living in Toronto — Direct Funding Program").
- `https://www.dfontario.ca/df_public/df_general_info_en.pdf` — surfaced in search, **NOT loaded**; not counted as evidence.
- `https://www.torontocentralhealthline.ca/displayservice.aspx?id=10307` — **404** (a guessed id; not a dead link, just not a real record).

### Test 3 — Documented catchment (quoted)
**"you are a resident of Ontario"** (dfontario.ca eligibility list). The guide adds that the funding is **portable throughout Ontario**. Province-wide. Toronto included; the administering office is in Toronto but the catchment is Ontario.

### Test 4 — Eligibility, VERBATIM (dfontario.ca — applicants must meet ALL)
- **"you are age 16 or over"** ← the age floor is **16**, well inside our 0–65 population
- **"you are a resident of Ontario"**
- **"you require attendant services due to a permanent physical disability"** ← the gate is PERMANENT PHYSICAL disability
- **"you are able to complete the written application on your own initiative and in your own words"**
- **"you are able to meet with a Selection Panel to discuss your needs and determine your eligibility"**
- **"you are able to schedule attendants"**
- **"you are able to hire (and fire, if necessary), train and supervise one or more attendant workers"**
- **"you are able to meet all the legal requirements associated with being an employer"**
- **"you are capable of managing and accounting for your funding, according to DF program guidelines"**

From the Application Guide (adds detail the landing page omits):
- **OHIP:** must hold a **valid Ontario Health Card**. (NB: the dfontario.ca landing page does NOT state the OHIP requirement — it is in the guide only. Don't cite the landing page for it.)
- **Service threshold:** assistance required in **at least two categories, with at least one from basic personal care** (turning in bed, washing, dressing, or toileting).
- **Stability:** *"attendant services requirements that have been stable over a period of at least one year"*.
- Self-management, verbatim, the applicant must be capable of: *"scheduling their attendant services as well as making alternative arrangements"*; *"training or arranging the training of, supervising, instructing and communicating with attendant workers"*; *"recruiting, hiring and dismissing attendant workers"*; *"understanding and carrying out the responsibilities as an employer"*; *"managing and accounting for the expenditure of the funds"*.

**THE TRAP, STATED PLAINLY FOR THE ROW:** self-direction is a hard gate. A person who cannot direct their own care — and, critically, a person whose disability is developmental or intellectual — is **not** eligible, and a substitute decision-maker cannot self-manage on their behalf. This is the single most important thing to tell a caregiver before they invest weeks in an application.

### How the money works
- **Maximum hours, verbatim:** *"The maximum amount of attendant service allowed for any one individual is an average of 7 hours per day. When averaged over a year, the maximum is 212.2 hours per month."*
- Paid as **monthly funds** to the participant, who self-manages.
- The participant is the **employer of record** and must pay **Mandatory Employment Related Costs (MERCs) at 21% of total employee earnings** — CPP, EI, vacation pay, public holidays, and WSIB. (A caregiver must understand that the headline dollar figure is not all wages.)
- Portable throughout Ontario.

### Application route + waitlist reality
- Written self-assessment application completed **by the applicant, in their own words**, then an **Eligibility interview with a Selection Panel** at which the applicant demonstrates self-management capability.
- **Waitlist, verbatim from the guide:** *"Complete applications will be added to the province-wide waiting list."* The waiting list is **province-wide**, not local. Neither the site nor the guide publishes a current wait length — **NAMED GAP; a PHONE call to 416-599-2458 is the only way to get the current wait, and any row we ship should say the wait is real and unpublished rather than invent a number.**
- Apply / info: `www.dfontario.ca/application`.

### Test 5 — Verifiable contact
Centre for Independent Living in Toronto (CILT), Inc., **365 Bloor Street East, Suite 902, Toronto, ON M4W 3L4**. Tel **(416) 599-2458** (healthline record gives **ext. 227** for Direct Funding); Toll-free **1-800-354-9950**; TDD (416) 599-5077; Fax (416) 599-3555; Email **dfinfo@cilt.ca**; Web www.dfontario.ca.

### Test 6 — Dated evidence of current operation
**Toronto Central Healthline record 186326, "Last Updated: July 27, 2026"** — a dated, third-party, health-system registry artifact three weeks old at time of verification. Strong.

### Field-ready facts
- name: **Direct Funding Program (Self-Managed Attendant Services)**
- tier: **provincial_on** — a `programs.csv` row, plus a `local_resources.csv` row for CILT as `program_administrator` (see item 2).
- funder: Ministry of Health (Ontario) · administrator: CILT with ONILC
- acquisition model: **waitlisted** (province-wide list + selection panel) — not an entitlement
- plain-language summary draft: *"Direct Funding pays you to hire your own attendants instead of being assigned workers by an agency. You get money each month and you become the employer — you recruit, hire, train, schedule and pay the people who help you with things like washing, dressing and getting out of bed, up to about 212 hours a month. You need to be 16 or older, live in Ontario, have a permanent physical disability, and be able to run it yourself: the application has to be in your own words and you meet a selection panel in person. There is a province-wide waiting list, and they don't publish how long it is — call and ask. Being the employer means real paperwork, including about 21% on top of wages for CPP, EI, vacation and WSIB."*
- confidence: **HIGH** on eligibility, hours, employer mechanics and contact; **MEDIUM** on the current wait length (unpublished) and on the guide's vintage (filename says March 2025, masthead says May 2023 — re-pull the guide at refresh and check for a newer edition).

---
## 2. CILT — Centre for Independent Living in Toronto — VERDICT: **BUILD-RESOURCE**. Confidence **HIGH** on identity/programs/contact/eligibility; **MEDIUM** on catchment breadth (see below).

### THE TITLE TRAP — CONFIRMED, NOT REFUTED
Despite the words "Independent Living" in the name, the attendant-services CILT gates and administers are for **physical** disability only. Three independent quotes:
1. **Direct Funding (dfontario.ca, verbatim):** *"you require attendant services due to a permanent physical disability"*.
2. **ASAC (Toronto Central Healthline record 166582, verbatim):** *"Centralized point of access for individuals with **physical disabilities** to apply for the following attendant services offered by all attendant service providers in Toronto and York Region"*; eligibility = persons **16 years and older** with **"permanent physical disabilities"** who **"require ongoing personal support services"** and are **"able to direct their own services"**, with a valid **OHIP** card.
3. **PACE Attendant Outreach (pace-il.ca, verbatim):** applicants must *"Be at least 16 years of age or older"* and the completed application goes to ASAC at CILT.

**So: a Toronto family whose adult child has ONLY a developmental or intellectual disability is not served by CILT's attendant-services stream, and neither Direct Funding nor ASAC is their door.** Two further gates compound it: the person must be **able to direct their own services**, and (for Direct Funding) must write the application **in their own words**. Say this plainly in the row — the name promises far more than the eligibility delivers, and this is exactly the failure the title-trap rule exists to prevent.
Caveat for honesty: CILT's *non-attendant* programs (Peer Support, Independent Living Skills Training, the Parenting With a Disability Network, service navigation) publish **NO ELIGIBILITY PROSE** restricting them to physical disability — but they also publish no prose opening them to developmental disability. Do not infer either way; the physical-disability gate is proven only for **Direct Funding and ASAC**.

### Test 1 — Independently verifiable entity
Registered charity, **CRA charitable registration # 10689 7861 RR0001** (charitydata.ca; CanadaHelps listing). Formed **1984**. Also a **funder-designated administrator**: the Ontario Ministry of Health names CILT as the administrator of the province-wide Direct Funding Program. Third-party listings: Ontario Community Support Association (ocsa.on.ca/cilt), Toronto Catholic Children's Aid Society directory, CLEO Connect, CRWDP, Toronto Central Healthline.

### Test 2 — URLs, with today's status (2026-08-19)
- `https://www.dfontario.ca/` — **200** (curl + WebFetch). CILT's Direct Funding site; loads fine.
- `https://www.torontocentralhealthline.ca/displayservice.aspx?id=166582` (ASAC) — **200**, loaded.
- `https://www.torontocentralhealthline.ca/displayservice.aspx?id=186326` (CILT Direct Funding) — **200**, loaded.
- `https://www.ocsa.on.ca/cilt` — **200**, loaded.
- `https://getconnectedatccas.org/agency_programs/centre-for-independent-living-in-toronto-cilt/` — **200**, loaded.
- **`https://www.cilt.ca/` — 403 · `https://cilt.ca/programs-and-services/asac/` — 403 · `https://cilt.ca/programs-and-services/direct-funding/` — 403.** This is **Cloudflare bot-blocking, NOT a dead site.** Confirmed 403 across curl-with-browser-UA, WebFetch, AND `r.jina.ai` (jina returned Cloudflare's "verifying you are not a bot" interstitial three separate times). The org is demonstrably alive — its own dfontario.ca sub-brand returns 200 and two health-system registries updated its records in July 2026. **⚠ OPERATIONAL NOTE for the refresh pass: cilt.ca defeats curl, WebFetch AND r.jina.ai. Grant the Chrome extension cilt.ca before any re-verification, or re-verify via dfontario.ca + healthline. Do not let a future pass record cilt.ca as dead.**
- `https://cilt.ca/wp-content/uploads/2026/04/ASAC-Application-April-2026.pdf` — surfaced in the search index with an **April 2026** path, but **403 / NOT LOADED**. Reported as a lead, **not counted as evidence**.

### Test 3 — Documented catchment (quoted) — and the honest complication
Catchment is **program-specific, and this matters**:
- **ASAC:** *"Toronto and York Region"* (healthline "Area Served: Toronto, York Region"). Historic ASAC application guides are titled *"ATTENDANT SERVICE APPLICATION CENTRE (ASAC) — Toronto and York Region"*, corroborating it. So ASAC is a **two-region** front door, not Toronto-only — a York Region family uses the same door.
- **Direct Funding:** **province-wide** — *"you are a resident of Ontario"*, funding *"portable throughout Ontario"*. OCSA's listing describes CILT's area served as *"Province-wide Ontario"*.
- The Toronto Central Healthline record for Direct Funding lists "Area Served: Toronto (Old Toronto)" — that is the **registry's local-catchment field**, and it CONTRADICTS the program's own province-wide prose. Trust dfontario.ca. **Named gap/conflict, resolved in favour of the program's own statement.**
- Local programs (peer support etc.) are Toronto/GTA in practice; **no explicit catchment prose published** for them.

### Test 4 — In-population match (Ontario, 0–65)
IN, with the gate stated: **16+** (so the 16–65 band of our population), **permanent physical disability**, **able to direct own services**, **valid OHIP card**. Not age-capped at the top. The 0–15 band is **not served**.

### Test 5 — Verifiable contact
**365 Bloor Street East, Suite 902, Toronto, ON M4W 3L4.**
- Main: **416-599-2458** · Toll-free **1-800-354-9950** · TDD **416-599-5077** · Fax 416-599-3555
- **ASAC: 416-599-2458 ext. 225**, asac.info@cilt.ca
- **Direct Funding: 416-599-2458 ext. 227**, dfinfo@cilt.ca
- General: cilt@cilt.ca · Peer Support: 416-599-2458 ext. 291

### Test 6 — Dated evidence of current operation
- Toronto Central Healthline **ASAC record: "Last Updated: July 21, 2026"**.
- Toronto Central Healthline **Direct Funding record: "Last Updated: July 27, 2026"**.
- **CILT Awards 2026** open for submissions, deadline **September 1, 2026**.
- web.archive CDX for dfontario.ca shows live 200 snapshots through **2026-05-20**.
Strong: two independent health-system registries refreshed the records within the last four weeks.

### Field-ready facts
- name: **Centre for Independent Living in Toronto (CILT)**
- resource_type: **`program_administrator`** — this is the correct type, not `service_provider`. CILT does not deliver attendant care; it administers Direct Funding province-wide and runs ASAC, the single door to all attendant services in Toronto + York. (If only one type can be carried, `program_administrator` beats `intake_routing` because Direct Funding administration is the bigger role.)
- administers_programs: Direct Funding (province-wide) · ASAC (Toronto + York Region)
- catchment: Ontario for Direct Funding; **Toronto and York Region** for ASAC
- plain-language summary draft: *"CILT is the place you apply for attendant care in Toronto and York Region. Its Attendant Service Application Centre (ASAC) is the single front door — one application covers every attendant-service agency in both regions, so you do not apply to each agency separately, and CILT keeps the shared waiting list. CILT also runs Direct Funding, the Ontario program that pays you to hire your own attendants. Read the gate carefully before you invest time: attendant services here are for people 16 and older with a permanent physical disability who can direct their own care and have an OHIP card. Despite the 'Independent Living' name, this is not the route for someone whose disability is only developmental."*
- confidence: **HIGH** on eligibility, contact, program roles and dated operation (registry-corroborated). **MEDIUM** on the non-attendant programs, where no eligibility or catchment prose is published — **NO ELIGIBILITY PROSE PUBLISHED** for Peer Support / Skills Training / PDN.

---

## 4. Canadian Helen Keller Centre — VERDICT: **BUILD-RESOURCE**. Confidence **MEDIUM-HIGH** (named gap: no published age or deafblind-definition eligibility prose).

### What MOVED versus the prior evidence
1. **The 56-unit building is REAL and CONFIRMED — but it is NOT at Willowdale.** It is at **150 Eighth Street**, in **New Toronto / Etobicoke-Lakeshore** — a different building in a different part of the city from the 16-unit Willowdale residence. Anything in the sweep that implied a 56-unit Willowdale expansion is wrong.
2. **Its status TODAY is UNDER CONSTRUCTION, not open.** chkc.org/housing says *"56 unit affordable and accessible housing complex due to open in **Spring 2026**"*; the project's own site 150eighthstreet.ca says **"COMPLETION DATE: SUMMER 2026."** Today is 2026-08-19 and neither page has been updated to say "open." **The two dates conflict and both have passed or are passing — do NOT ship "opening Spring 2026" as fact. Ship it as "a second, larger building is being built at 150 Eighth Street; ask about the waiting list," or PHONE to confirm occupancy.**
3. **The "Copyright © 2019" footer warning is confirmed as a false staleness signal** — the content is current (2026 completion dates, live waiting-list contacts). Do not downgrade on the footer.
4. There is a **third address**: the **Training Centre at 210 Empress Avenue**, which the site says relocates into 150 Eighth Street on completion.

### Test 1 — Independently verifiable entity
Registered charity, **CRA charitable registration # 86423 9082 RR0001** (published on chkc.org). Government/funder corroboration: the 150 Eighth Street build is *"a partnership between the centre, the City of Toronto and the federal government through the Canada Mortgage and Housing Corporation"*; programs are **funded by the Ministry of Children, Community and Social Services**. Covered by CBC News, the Globe and Mail, Ontario Construction News and Daily Commercial News.

### Test 2 — URLs loaded today (2026-08-19)
- `https://www.chkc.org/` — **200**, loaded.
- `https://www.chkc.org/housing/` — **200**, loaded.
- `https://www.chkc.org/intervenors/` — **200**, loaded. (**NB `https://www.chkc.org/intervenor-services/` → 404**; the live path is `/intervenors/`.)
- `https://www.chkc.org/contact/` — **200**, loaded. (**NB `/contact-us/` → 404.**)
- `https://www.150eighthstreet.ca/` — **200**, loaded (project site for the new build).
- External intake site `accessintervenorservices.com` — referenced by CHKC as the apply route; **NOT loaded — flagged for the next pass.**

### Test 3 — Documented catchment (quoted)
*"CHKC provides intervenor services to both tenants and consumers who live throughout **Ontario**."* Corroborated: *"18 outreach clients who live independently or with family and friends somewhere in Ontario."* And *"All Programs and Services are funded by the Ministry of Children, Community and Social Services for **Ontario Residents**."*
**So: intervenor services = province-wide; the two housing buildings = Toronto-specific (Willowdale + New Toronto).** A body based in Toronto whose service catchment includes all of Ontario — worth saying explicitly on the row, because a family outside Toronto can still get the outreach service.

### Test 4 — In-population match
Service prose, verbatim: *"An intervenor is professionally trained to provide auditory and visual information to persons who are deafblind"* — an intervenor *"acts as the eyes and ears of a person who is deafblind"* and joins them *"on doctor, dental and banking appointments as well as grocery shopping or a coffee on a park bench."* Up to **24 hours** of intervenor service; hours vary by individual need.
**⚠ NO ELIGIBILITY PROSE PUBLISHED.** CHKC publishes **no age requirement and no formal definition of deafblindness** on any page I loaded. Deafblindness is squarely in our diagnosis model and the housing is adult-oriented in practice, but I will not assert an age gate that is not published. **Named gap — settle by phone or by loading accessintervenorservices.com.**
Bonus service worth carrying: a **Consumer Support Specialist (CSS)** who helps people access community resources and government programs — CHKC's own page names **ODSP** and **ADP** — i.e. CHKC is itself a navigation touchpoint into programs we already carry.

### Test 5 — Verifiable contact
- Main office: **101-422 Willowdale Ave., Toronto, ON M2N 5B1** · **TEL 416-730-9501** · **Toll-free 1-877-748-6964** · **info@chkc.org**
- Training Centre: **210 Empress Avenue, Toronto, ON M2N 3T9**
- New build: **150 Eighth Street, Toronto** (under construction)
- Housing waiting-list contacts, verbatim from the housing page: **cgregorio@chkc.org** or **lmorales@chkc.org**
- No TTY published — notable for a deafblind-serving agency, but that is what the page says.

### Test 6 — Dated evidence of current operation
**2026** completion date published on both chkc.org/housing and 150eighthstreet.ca; construction underway (groundbreaking Nov 2024, covered by CBC/Globe/DCN); the 16-unit Willowdale residence is described as currently occupied with 24-hour on-site intervenor coverage plus 18 active outreach clients. Solid.

### Field-ready facts
- name: **Canadian Helen Keller Centre**
- resource_type: **`service_provider`** (intervenor services + supportive housing)
- catchment: **Ontario** for intervenor services; **Toronto** for the two residences
- address: 101-422 Willowdale Ave., Toronto, ON M2N 5B1 · phone 416-730-9501 / 1-877-748-6964
- plain-language summary draft: *"The Canadian Helen Keller Centre supports people who are deafblind. Its intervenors act as your eyes and ears — they go with you to appointments, to the bank, to the grocery store, and help you communicate — and they serve people across Ontario, not just in Toronto. The Centre also runs a 16-apartment barrier-free building on Willowdale Avenue where deafblind tenants live on their own with intervenors on site around the clock, and a second, much larger building at 150 Eighth Street is being built now. Ask about the waiting list for either. A Consumer Support Specialist can also help you apply for things like ODSP and the Assistive Devices Program."*
- currency: 2026 construction/completion dates; CRA #86423 9082 RR0001
- confidence: **MEDIUM-HIGH** — downgraded from HIGH only because **no eligibility prose (age, deafblind definition) is published anywhere I loaded**, and because the new building's opening date is stale on the org's own pages.

---

## 5. Variety Village — VERDICT: **BUILD-RESOURCE**. Confidence **MEDIUM-HIGH**. The prior "not disability-gated, weak row" read is **PARTLY REFUTED**.

### The question, settled: it is BOTH — an open fee-for-service facility WITH real disability-gated streams, subsidy, and disability priority
Prior evidence said "fee-for-service and NOT disability-gated ('all ages and abilities')". That is true of the **building and its membership**, and false of several **programs inside it**. Three things move it from "weak open gym" to a real row:

**(a) Disability-gated program streams — quoted:**
- **Adult Day Program**, verbatim eligibility from varietyvillage.ca/adult-day-programs: *"**18 years of age or older. Identify as a person with a disability.** Be able to participate in a group setting with appropriate support."* Two structured streams: a **2-day stream (Tues + Thurs, 9:00–3:30, a 5-year program)** and a **3-day stream (Mon/Wed/Fri, 9:00–3:30, a 3-year program)** covering money management, travel training, health and wellness, community engagement and employment connections. This is a multi-year day program with an explicit disability gate — not drop-in gym access.
- **1:1 Adapted Swim (ages 3+)**, verbatim: *"1:1 Adapted Swim lessons are for **participants with a disability** who would benefit from 1:1 instruction."*
- **Respite programs (ages 14+)** — Funky Friday, Sport/Swim & Social, Wicked Wednesday. Named as respite, i.e. built for caregivers.
- Seasonal camps with **1:1 support**.
- **⚠ AGE CONFLICT TO FLAG:** Variety Village's own programs page says the Adult Day Program is *"Designed for individuals **21** years of age and older with a physical and/or developmental disability"*, its own adult-day-programs page says **18+ and "identify as a person with a disability"**, and Toronto Central Healthline (record 51586) says *"adults with **developmental** disabilities aged **21** years and older"* / eligibility *"Anyone with a developmental disability."* **Three different gates across three pages.** Carry the org's own dedicated page (**18+, any disability**) as authoritative and note that the intake team may apply 21+; **this is a named PHONE question if we want it exact.**

**(b) A real subsidy, quoted:** *"Membership subsidies are available for individuals and families who may need financial assistance, through Variety – the Children's Charity of Ontario (Foundation)."* Financial assistance is *"determined based on total household income"*; apply by completing a financial-assistance application with income documentation. Contact **membership@varietyontario.ca / 416-699-7167**. Note the gate is **income**, not disability.

**(c) Disability priority is structural, not rhetorical:** 211 Central (record 69797877) states *"priority given to children and youth with physical, developmental, or medical disabilities."* And registration itself is disability-first: **registration is by phone on the first day for persons with disabilities, while general registration is online** — i.e. people with disabilities get first call on scarce spots. Also a listed **Parasport Ontario** partner.

**What did NOT verify: Passport.** I found **no published statement anywhere** — not on varietyvillage.ca, not on the membership page, not on the day-program page, not on the healthline or 211 records — that Variety Village accepts **Passport** funding. Comparable day programs (e.g. Broadview Village) say so explicitly; Variety Village does not. **Do NOT assert Passport-payability. It is plausible (a Passport-eligible adult day program is a textbook Passport purchase) but UNVERIFIED — this is the single named PHONE question for this item: "can Passport funds pay for the Adult Day Program and for membership?"** Ask dayprograms@varietyontario.ca / 416-699-7167.

### Test 1 — Independently verifiable entity
Registered charity; operated by **Variety – the Children's Charity (Ontario)** / Variety Ontario, **charitable registration # 12362 5618 RR0001** (CanadaHelps / Charitable Impact listings). Carried by Toronto Central Healthline (records 51581, 51583, 51586), 211 Central (69797877), hipinfo.ca (MET5234), Behavioural Supports Ontario, and Parasport Ontario's partner list.

### Test 2 — URLs loaded today (2026-08-19)
- `https://www.varietyvillage.ca/` — **200** · `…/membership/` — **200** · `…/programs/` — **200** · `…/adult-day-programs/` — **200** (all curl-verified and content-loaded).
- `https://www.torontocentralhealthline.ca/displayService.aspx?id=51581` — **200**, loaded.
- `https://www.torontocentralhealthline.ca/displayservice.aspx?id=51586` — **200**, loaded.
- `https://211central.ca/record/69797877/` — **200**, loaded.
- `https://www.varietyvillage.ca/about-us/` — **404** (do not use this path).
- Program Directory PDF at `…/wp-content/uploads/2025/07/2024-2025-Program-Directory-WS-March-14.pdf` — surfaced in the index, **NOT loaded**; not counted.

### Test 3 — Documented catchment (quoted)
Two published answers, both worth carrying: Toronto Central Healthline says **"Toronto and Scarborough"**; **211 Central says "Durham Region, Greater Toronto Area, Halton Region, Peel Region, York Region"** — i.e. it draws regionally, not just from Scarborough. It is a **Toronto row with a GTA-wide draw**; say so.

### Test 4 — In-population match
IN, and cleanly: the Adult Day Program gate is **18+ and self-identified disability**; adapted swim is **3+ with a disability**; respite is **14+**; camps serve children with 1:1 support. Covers most of the 0–65 band. The membership *itself* is open to everyone at every age — that part is genuinely not disability-gated, and the row should say so rather than overclaim.

### Test 5 — Verifiable contact
**3701 Danforth Ave, Toronto, ON M1N 2G2** · **416-699-7167** · info@varietyontario.ca · Programs: 416-699-7167 **ext. 254** / programs@varietyontario.ca · Day programs: **dayprograms@varietyontario.ca** · Membership/subsidy: membership@varietyontario.ca.

### Test 6 — Dated evidence of current operation
211 Central record **"Last Updated: March 25, 2026"**; Toronto Central Healthline records **"Last Updated: November 27, 2025"**; a **Fall 2026 Program Guide** and open 2026 registration published on the live site. Solid.

### Field-ready facts
- name: **Variety Village**
- resource_type: **`community_hub`** (a facility with adapted-sport, recreation, respite and a structured adult day program; not a clinical service_provider)
- catchment: Toronto (Scarborough) with a published GTA-wide draw (Durham, Halton, Peel, York)
- plain-language summary draft: *"Variety Village is a sports and recreation centre in Scarborough built to be usable by people with disabilities — adapted swim lessons one-to-one, adapted sport, camps with a support worker, and evening respite programs so you get a break. It also runs a structured Adult Day Program for people 18 and older who identify as having a disability, two or three days a week, working on things like handling money, taking transit and finding work. Membership is open to everyone and costs money — about $67 a month for an adult, $136 for a family — but subsidies are available based on your household income, and people with disabilities register by phone on the first day, ahead of everyone else. Nobody publishes whether Passport funding can pay for it, so ask when you call."*
- fees (published, verbatim): annual membership paid monthly — Adult (21–64) **$67.48**, Child (2–13) **$36.28**, Youth (14–20) **$42.90**, Senior (65+) **$41.92**, Family **$136.28**, Infant/Toddler **$19.99**. Four-month one-time: Adult **$375.10**, Child **$194.75**, Youth **$231.54**, Senior **$225.65**, Family **$750.20**, Infant/Toddler **$106.60**.
- confidence: **MEDIUM-HIGH**. Named gaps: (i) Passport-payability **unverified**; (ii) the Adult Day Program age gate is published as **18+ on one page and 21+ on two others**; (iii) day-program **fees are not published anywhere**.

---

## 6. PACE Independent Living (incl. Edwards Manor) — VERDICT: **BUILD-RESOURCE for PACE overall** · **Edwards Manor: BUILD, but flag it OUT-OF-POPULATION at the margin (age 59+)**. Confidence **HIGH**.

### The prior corrections — BOTH CHECKED, BOTH CONFIRMED
1. **"Nine" is CORRECT and it is not a contradiction — it is a count of OTHER agencies, not of PACE's sites.** pace-il.ca/attendant-outreach, verbatim: *"**PACE is one of nine service providers that work together to assess applicants**"* for attendant outreach in Toronto. Meanwhile PACE's supportive-housing page lists **nine of its own sites**. The apparent self-contradiction in the sweep is two different nines. Resolved.
2. **The front door is CONFIRMED to be ASAC, not PACE** — and PACE says so itself. Verbatim from pace-il.ca/attendant-outreach: *"**The completed application is sent directly to the Attendant Service Application Centre (ASAC) at the Centre for Independent Living in Toronto (CILT).**"* **Correction to the prior note:** PACE's page names ASAC and CILT but does **NOT** print the phone number **416-599-2458** — that number comes from CILT/healthline (ASAC direct line is **416-599-2458 ext. 225**, asac.info@cilt.ca). Both facts are right; only their source differs.
3. **NEW, and it changes the scoping:** **Edwards Manor's front door is neither PACE nor ASAC — it is the Toronto Acquired Brain Injury Network.** Attendant outreach → ASAC. ABI supportive housing → Toronto ABI Network. Two different doors in one agency.

### ⚠ THE FINDING THAT MATTERS MOST: Edwards Manor is age 59+
PACE's own ABI supportive-housing page, verbatim eligibility:
- **"59 years of age or older"**
- **"mild/moderate acquired brain injury"** — requiring **medical documentation** of the diagnosis
- *"Able to work on long-terms goals and make a commitment to the program"* [sic, PACE's own typo]
- *"Do not present a harm to themselves or others"*
- *"Able to interact safely when out in the community"*
Corroborated by centralhealthline.ca record 133935, verbatim: *"**Minimum age requirement 59 years and older**, living with the effects of an acquired brain injury"*. The 59 floor is **imposed by the landlord, Toronto Community Housing**, not by PACE's clinical model.
**Consequence for us: Edwards Manor overlaps our 0–65 population only in the narrow 59–65 band.** ABI is in our diagnosis model, so it is in scope — but a row that says "PACE has ABI supportive housing" without the **59+** gate will send 40-year-olds with a brain injury to a door that will turn them away. **The age floor is load-bearing and must be on the row.** Note also: PACE's *other* ABI services (Acquired Brain Injury Day Programs, ABI Support Services, Community Support Services for ABI) carry **no published age floor** and are the realistic answer for a younger adult — but **NO ELIGIBILITY PROSE IS PUBLISHED** for them, so that is an assumption, not a finding. **PHONE question.**

### Test 1 — Independently verifiable entity
Non-profit attendant-services and supportive-housing agency; corroborated by Toronto Central Healthline (record 131352), centralhealthline.ca (133935), 211 Central (69801613), the Toronto Health and Social Services Directory, the Anishinabek Education System Wellness Portal, and Caredove (which carries PACE's Edwards Manor intake). It is one of the **nine ASAC-participating attendant-service providers** — i.e. named in a funder-side allocation structure. Charitable registration number **not published on the site — GAP**.

### Test 2 — URLs loaded today (2026-08-19)
- `https://www.pace-il.ca/` — **200**, loaded.
- `https://www.pace-il.ca/supportive-housing` — **200**, loaded.
- `https://www.pace-il.ca/attendant-outreach` — **200**, loaded.
- `https://www.pace-il.ca/acquired-brain-injury-supportive-housing` — **200**, loaded.
- `https://www.centralhealthline.ca/displayservice.aspx?id=133935` (Edwards Manor) — **200**, loaded.
- `https://www.torontocentralhealthline.ca/displayservice.aspx?id=131352` (PACE agency record) — **200**, loaded.
- `https://www.pace-il.ca/attendant-services` — **404**. Not a dead org, just a wrong path; the live path is `/attendant-outreach`.

### Test 3 — Documented catchment (quoted)
- Attendant Outreach, verbatim: services are for *"**individuals who live in the city of Toronto**"*.
- Agency-level (Toronto Central Healthline): area served **"Greater Toronto Area"**.
- Edwards Manor (centralhealthline): area served **"Toronto and area"**; the building is in **south Etobicoke**.

### Test 4 — In-population match (quoted)
- **Attendant Outreach:** *"Be at least **16** years of age or older"*; applicants must be able to direct their own services (ASAC's shared gate: **permanent physical disability**, 16+, OHIP). **IN**, ages 16–65.
- **Supportive Housing (general):** clients *"must be able to direct their services"* and communicate their needs to staff. For **Edwards Manor** specifically, individuals *"must not have behavioural challenges that prevent goal work or present risk of harm."* **No age floor published for the non-Edwards sites** — NOT stated, so not asserted.
- **Edwards Manor:** **59+** — mostly OUT of our population, as above.
- Agency eligibility (healthline): *"Adults with disabilities that require support services"*; PACE's own homepage: *"provide specialized services that enable **adults with physical disabilities and neurological conditions** to thrive in their community."* Note **"adults"** — PACE is not a children's service.

### Service model + sites
- **Attendant Outreach:** scheduled and on-call personal support delivered in the person's own home. Cap, verbatim: *"Approved applicants are eligible to receive **up to 21 hours of personal support/week maximum** unless PACE approval has been given."* (Compare Direct Funding's ~212 hrs/month — a very different level of service, worth contrasting for a caregiver.)
- **Supportive Housing — nine sites**, verbatim list: *"Bathurst/Prince Charles, Broadway, Caboto Terrace, Henry Lane, The Joanne Wilson Program, Windward Cooperative, Yonge Street, Edwards Manor"* plus the individually-listed **12 Broadway Ave, 8/10 Broadway Ave, 140 The Esplanade, 25 Henry Lane Terrace, 49 Henry Lane Terrace** on the healthline record. 24-hour on-site attendant care in designated buildings.
- **ABI stream:** Acquired Brain Injury Day Programs · ABI Support Services (community + day) · Community Support Services for ABI · Edwards Manor supportive housing.

### Test 5 — Verifiable contact
- Head office: **970 Lawrence Ave. West, Suite 210, Toronto, ON M6A 3B6** · **416-789-7806** · **pace@pace-il.ca**
- **Edwards Manor: 340 Royal York Rd, Toronto, ON M8Y 2P9**; Program Manager **Ghazala Mirza, 416-789-7806 ext. 314, gmirza@pace-il.ca**
- Attendant-services front door: **ASAC at CILT, 416-599-2458 ext. 225, asac.info@cilt.ca**
- Edwards Manor front door: **Toronto Acquired Brain Injury Network** (community referral form; the person, a caregiver, or a professional may all apply)

### Test 6 — Dated evidence of current operation
- **Multiple August 2026 events** published on pace-il.ca's own homepage — Train Your Brain, Laughter Healing Circle, Cooking, Breakfast Outing, Let's Learn — i.e. programming running **this month**. Strongest possible currency evidence.
- Toronto Central Healthline agency record **"Last Updated: April 24, 2026"**; centralhealthline Edwards Manor record **"Last Updated: April 24, 2026"**.
- ABI summer day programming noted as started.

### Field-ready facts
- name: **PACE Independent Living** (Edwards Manor as a named site/program)
- resource_type: **`service_provider`** (attendant care + supportive housing). Its ASAC dependency is a routing FACT to state in prose, not a reason to type it `intake_routing`.
- catchment: **City of Toronto** for attendant outreach; **GTA / "Toronto and area"** at agency level
- plain-language summary draft: *"PACE provides attendant care for adults in Toronto with physical disabilities and neurological conditions — workers who come to your own home to help with personal care, up to about 21 hours a week, and 24-hour on-site care in nine supportive-housing buildings. You do not apply to PACE. Attendant service applications for the whole city go through one place, the Attendant Service Application Centre at CILT — 416-599-2458 ext. 225 — and PACE is one of nine agencies that assess them together. PACE also runs day programs and support services for people living with an acquired brain injury. Its ABI housing, Edwards Manor in south Etobicoke, is a separate door: you apply through the Toronto Acquired Brain Injury Network, and be aware that the landlord sets a minimum age of 59, so it is not an option for a younger adult."*
- confidence: **HIGH** on the front door, the nine-provider fact, the 21-hour cap, the 59+ Edwards Manor gate, contacts and currency. **MEDIUM** on the non-Edwards supportive-housing sites, where age and diagnosis eligibility are **NOT PUBLISHED**, and on PACE's other ABI programs, where **NO ELIGIBILITY PROSE IS PUBLISHED**.

---

## Batch summary

| # | Item | Verdict | Confidence |
|---|------|---------|-----------|
| 1 | ARCH Disability Law Centre | **ALREADY-CARRIED** — province-wide, NOT a Toronto row (settled) | HIGH |
| 2 | CILT — Centre for Independent Living in Toronto | **BUILD-RESOURCE** (`program_administrator`) | HIGH / MED on non-attendant programs |
| 3 | Direct Funding Program | **BUILD — MISSING PROVINCIAL/CORE ROW** ⚠ | HIGH |
| 4 | Canadian Helen Keller Centre | **BUILD-RESOURCE** | MEDIUM-HIGH |
| 5 | Variety Village | **BUILD-RESOURCE** (`community_hub`) — prior "weak/not disability-gated" read partly refuted | MEDIUM-HIGH |
| 6 | PACE Independent Living (+ Edwards Manor) | **BUILD-RESOURCE**; Edwards Manor carries a 59+ gate | HIGH |

**Named PHONE questions left open (none blocking a build):**
- Variety Village: does **Passport** pay for the Adult Day Program and/or membership? And is the day-program age gate **18+ or 21+**? (416-699-7167 / dayprograms@varietyontario.ca)
- CHKC: has **150 Eighth Street** actually opened? And what is the published eligibility (age, deafblind definition) for intervenor services? (416-730-9501)
- Direct Funding: current **province-wide waiting-list length** — unpublished by design. (416-599-2458 ext. 227)
- PACE: age/diagnosis eligibility for the **non-Edwards** supportive-housing sites and the ABI day programs. (416-789-7806)

**Fetchability notes for the refresh pass:**
- **cilt.ca defeats curl, WebFetch AND r.jina.ai** (Cloudflare). Grant the Chrome extension cilt.ca, or re-verify via dfontario.ca + Toronto Central Healthline. Never record it as dead.
- Dead paths found (use the corrected ones): `archdisabilitylaw.ca/contact-us/` → use `/contact/`; `chkc.org/contact-us/` → use `/contact/`; `chkc.org/intervenor-services/` → use `/intervenors/`; `varietyvillage.ca/about-us/` → 404; `pace-il.ca/attendant-services` → use `/attendant-outreach`.
