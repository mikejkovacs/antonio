# W0 Part 2 — Toronto V2 verification, Part B3 (live re-verify 2026-08-19)

Verifier: Layer-1 data VERIFIER agent. Date of all live checks: **2026-08-19**.
Scope: 7 items from the DSO Toronto Region agency lead list (2021-05-06 Wayback capture).
Prior pass: 2026-08-18. This pass re-verifies live and closes the named gaps.
Do NOT confuse with `_v2_partB2.md` (APTUS, CORE Toronto, Montage, CARD) — separate agent, not redone here.

Items: addus · Karis (Christian Horizons) · Common Ground Co-operative · United for Literacy (Frontier College) · Harmony Place · Meta Centre · LIGHTS

---

## 1. Addus — VERDICT: BUILD-RESOURCE (MEDIUM-HIGH)

**Six tests**
1. **Independently verifiable entity** — WEAK-PARTIAL. About page says "registered non-profit charitable organization" but publishes **NO charity registration number** anywhere on the site. Verifiable instead by: incorporated operating history since 1997, six published Toronto street addresses with distinct phone extensions, and a published AGM package. *Gap not fully closed: no BN/RR number found.*
2. **URLs live 2026-08-19** — `https://addus.org/` **200** · `/about/` **200** · `/contact/` **200** · `/day-supports-programs/` **200** · `/events/` **200** · `/f-a-q-s/` **200** (shop FAQ only). All loaded.
3. **Documented catchment** — Toronto only, by implication of addresses; the only catchment prose is "**in partnership with the Toronto community**". No formal catchment statement published.
4. **In-population match** — QUOTED: "Since 1997, in partnership with the Toronto community, Addus has provided fun, meaningful, and individualized day supports for **young adults with developmental disabilities**." That is the ONLY population prose on the site. **NO ELIGIBILITY PROSE PUBLISHED** — no age band, no minimum/maximum age, no DSO requirement, no intake screen. Re-checked /about/, /day-supports-programs/, /f-a-q-s/ (retail-only), /contact/, /events/.
5. **Verifiable contact** — YES. Head office **40 Orchard View Blvd., Suite 213, Toronto, ON M4R 1B9 · 416-544-8847 · fax 416-544-0951**. Named staff: Mary Vieni, Executive Director (ext. 222); Ann Beatty, Program Manager (ext. 223); Lorne Weinreb, Office Manager (ext. 221). Sites: **Windermere 360 Windermere Ave., M6S 3L4 · 416-604-2449**; **Mt. Pleasant 745 Mt Pleasant Rd., M4S 2N4 · 416-481-9930**; **Orchard View 40 Orchard View Blvd. Suite 209, M4R 1B9 · 416-544-8847 ext. 228**; **Addus@Work same address, ext. 224**; **Art Club & Art Plus Studio Suite 213, ext. 223**.
6. **Dated evidence of current operation** — **GAP CLOSED.** `https://addus.org/wp-content/uploads/2019/07/Website-flyer-crop.pdf` returns HTTP 200 with `last-modified: Wed, 29 Jul 2026 17:24:37 GMT` — a server-side artifact modified **3 weeks before today**. Secondary: AGM package PDF `last-modified: Wed, 11 Jun 2025`. Footer "©2026 Addus".

**MOVEMENT vs 2026-08-18:** Currency upgraded — the flyer now carries a verifiable 2026-07-29 Last-Modified header, better than the AGM-only evidence. Funding partly clarified (see below). No content regressions.

**Funding gap — PARTLY CLOSED.** The About page names "**Passport Funding**" as accommodated and references **fee-for-service** options. Confirmed across all fetched pages: **no MCCSS / ministry / transfer-payment claim appears anywhere on addus.org.** This corroborates the prior read: Addus is Passport-purchased / fee-for-service, NOT an MCCSS transfer-payment agency. **Referral implication: a family needs Passport dollars or private funds; there is no DSO-allocated route into Addus.** Fee amounts remain unpublished.

**Field-ready**
- name: **Addus**
- resource_type: **service_provider**
- summary draft: "Addus runs day programs, art studios and supported employment in Toronto for young adults with developmental disabilities. You pay with Passport funding or privately — there's no waitlist through DSO — so call 416-544-8847 to ask about space and cost."
- catchment: Toronto (five program sites across the city)
- eligibility quote: "day supports for young adults with developmental disabilities" — **no age band or eligibility screen published**
- address: 40 Orchard View Blvd., Suite 213, Toronto, ON M4R 1B9
- phone: 416-544-8847
- URLs: addus.org (200), /about/ (200), /contact/ (200), /day-supports-programs/ (200) — all 2026-08-19
- currency: flyer PDF Last-Modified 2026-07-29; AGM package 2024–25 (Last-Modified 2025-06-11)
- confidence: **MEDIUM-HIGH**

**GAPS I COULD NOT CLOSE:** age band, eligibility screen, fee schedule, charity registration number. All four are unpublished — this is a site-level absence, not a search failure. **PHONE would settle:** "What is the age range, and what does a day of Day Supports cost per Passport hour?"

---

## 2. Karis Disability Services (formerly Christian Horizons) — VERDICT: UPDATE-EXISTING-ROW `loc_karis` (HIGH)

**Six tests**
1. **Independently verifiable entity** — YES, and now with an independent government/funder listing: **torontocentralhealthline.ca record id=130361, "Karis Disability Services - Central District Office", last updated July 14, 2026** (HTTP 200). Also listed on 211 Ontario North, Erie St. Clair Healthline, NSM Healthline, giveconfidently.ca accredited member.
2. **URLs live 2026-08-19** — `https://karis.org/` **200** · `/find-services/community` **200** (parent `/community/` 308→ no trailing slash) · `/our-services` **200** · `/find-services/community/toronto/summer-experience-2026` **200** · `https://www.christian-horizons.org/` **308 → christian-horizons.org** (redirect intact, confirms rename) · healthline record **200**. NOTE: `karis.org/find-services/respite` **404** — there is no standalone respite page; respite lives on `/our-services#community-supports-and-respite`. `karis.org/sitemap.xml` returns the SvelteKit app shell, not XML.
3. **Documented catchment — FULL ONTARIO COMMUNITY LIST, verbatim from `/our-services` and `/find-services/community`:**
   - **Central District: "Toronto, Simcoe & York"**
   - Central East District: "Cobourg, Port Hope, Lindsay, Durham & Peterborough"
   - East District: "Ottawa & Kingston"
   - North District: "Algoma & Sudbury, Nipissing, Almaguin, Muskoka, & Orillia"
   - South District: "Elgin, Essex, Kent, Lambton, London, & Oxford"
   - West District: "Halton-Peel, Hamilton-Niagara & Waterloo-Wellington"
   - (Non-Ontario: Saskatchewan — Waldheim, Saskatoon, Moose Jaw, Creighton, Regina, North Battleford, Prince Albert.)
   Independent corroboration: healthline record areas served = "**Toronto, York and Simcoe regions**".
   **→ TORONTO IS CONFIRMED, NAMED VERBATIM, on the live page today.**
4. **In-population match** — QUOTED: "**Community Participation Supports are available for adults aged 18 and older with a developmental disability.**" Healthline eligibility: "Adults with a developmental disability". Respite ages quoted below.
5. **Verifiable contact — TORONTO-SPECIFIC GAP CLOSED:**
   - **Toronto CPS: 416-633-0614 and 416-744-8067 · torontoCPS@karis.org** (published on the Toronto Summer Experiences 2026 page)
   - **Toronto program site: 2972 Islington Ave, Unit 2-5, Toronto** (and a second Toronto venue at 1035 Sheppard Ave. W)
   - **Central District Office (serves Toronto/York/Simcoe): 3901 Hwy 7, Suite 301, Woodbridge, ON L4L 8L5 · 416-630-3646 · cdo@karis.org**
   - HQ (Waterloo): 26 Peppler St, Waterloo N2J 3C4 · 519-783-6810 · 1-866-362-6810
   A Toronto family now has a Toronto phone number and a Toronto address — the named gap is closed.
6. **Dated evidence** — STRONG. Live Toronto program page lists **2026-dated events**: "Return to Grace" **July 28, 2026**; "Splash Blast: The Wave Pool" **July 29, 2026**; "Summer In The 6ix" **August 4, 2026**; "Music & Culture" Mamma Mia! **August 5, 2026**; "Splash Blast: Wet'n'Wild" **August 7, 2026**; "Summer in the 6IX" Centre Island **August 12, 2026** (one week before today). Plus healthline record **last updated July 14, 2026**.

**RESPITE — THE PRECISE ANSWER (this is the question the brief asked me not to fudge):**
- Karis publishes respite at the **organization level only**, on `/our-services#community-supports-and-respite`:
  - **Adult Respite** — "Sometimes you just need time away to be your best self! Adult Respite is a short-term stay away from home so you and your family can refresh and recharge." Ages: "**for adults 18 years of age or over**." Model: "matched with a Host Family or a group living home … a night, weekend, or week away."
  - **Children's Respite** — "Take some time to recharge and be your best self with Children's Respite. This can include an afternoon, a day, or, **in some areas, overnight** with a host family." Ages: "**for people with developmental disabilities who are under 18 years old**."
- **TORONTO RESPITE IS *NOT* CONFIRMED.** No page ties respite delivery to Toronto. Evidence against assuming it: (a) the phrase "**in some areas**" on Children's Respite is an explicit signal that respite availability varies by community; (b) the independent **Central District Office record (the unit that covers Toronto) describes only "supportive living and employment supports" — respite is NOT named**; (c) `/find-services/community` exposes "Respite" only as a *search filter checkbox*, and the two Toronto community listings surfaced are day/recreation programs (Summer Experience, Baking Fundamentals @ Humber Polytechnic), not respite. A province-level "we offer respite" sentence is exactly what I was told not to let stand in for Toronto availability — so I am not letting it.
- **PHONE to settle:** call **Toronto CPS 416-633-0614** or **Central District Office 416-630-3646** and ask: *"Do you place Toronto families for Adult Respite and Children's Respite host-family stays, or is respite only run out of other districts?"*

**Fees/funding (verbatim):** community programs are **fee-for-service booked through MyCommunityHub**, with per-activity prices published — e.g. **$110, $140, $145, $150, $155, $160** per Toronto summer day activity. Residential/supported living is MCCSS/DSO-routed: healthline intake = "**Contact Developmental Services Ontario to apply for services**"; healthline fees = "**Program fees may apply, call for more information**". Karis also accepts existing **Passport** funding.

**THE ROW ACTION**
- Existing row **`loc_karis`** currently has `serves_municipalities = "Hamilton"` **ONLY**. That is wrong.
- Karis's own live list names, among our 12 in-scope areas: **Toronto · York · Simcoe · Durham · Peterborough · Ottawa · Halton · Peel · Hamilton · Niagara · Waterloo** (plus out-of-scope Kingston, Cobourg, Port Hope, Lindsay, Algoma, Sudbury, Nipissing, Almaguin, Muskoka, Orillia, Elgin, Essex, Kent, Lambton, London, Oxford).
- **This is a CATCHMENT CORRECTION, not a new row.** Add Toronto and the other named in-scope areas to `serves_municipalities`; add the Toronto contact block; add the 18+ CPS eligibility quote and the MyCommunityHub fee-for-service route.
- confidence: **HIGH** for the catchment correction and the Toronto contact. **MEDIUM** for respite-in-Toronto — hold that as PHONE.

---

## 3. Common Ground Co-operative — VERDICT: PHONE (MEDIUM — does NOT ship at HIGH)

**Six tests**
1. **Independently verifiable entity** — YES. Charity **88401 6411 RR0001**. Incorporated co-operative ("Common Ground Co-operative Inc."), operating since 2000.
2. **URLs live 2026-08-19** — `https://commongroundco-op.ca/` **200** · `/foundations-program/` **200** · `/annual-reports-and-audited-financial-statements/` **200** · `/news-events/` **200** · `/newsletters/` **200** · `/leadership-update/` **200** · `/our-organization/` **200** · `/about-the-coffee-shed/` **200**. All loaded. Note `/wp-sitemap-posts-page-1.xml` returns empty.
3. **Documented catchment** — QUOTED gate: "**Lives within the Toronto region**". Enterprise sites: "Two Toronto Locations: Surrey Place" and "The University of Toronto's New College Campus", plus "Third location coming soon!"
4. **In-population match — ALL GATES RE-CONFIRMED LIVE, verbatim from `/foundations-program/`:**
   - "**An 18-week, work skills development and training program**"
   - "**18+ with developmental disability**"
   - "**Developmental Services Ontario (DSO) Eligible Entities**"
   - "**Lives within the Toronto region**"
   - "**Able to travel independently, ready to be trained for employment, and works well in a group environment**"
   - **NEW this pass (not in the 08-18 findings): "TTC oriented and/or can take the TTC independently"** — a harder, more concrete mobility gate than "able to travel independently".
   - New DSO applicants directed to "**1-855-DS-ADULT (1-855-372-3858)**".
5. **Verifiable contact** — YES. **(416) 421-7117**; Foundations Program Coordinator **Andrea Di Caro, ext. 703 · foundations@commongroundco-op.ca**; PO Box 55314, 300 Borough Dr, Scarborough M1P 4P0.
6. **Dated evidence of current operation — GAP *NOT* CLOSED. This is the finding.**
   - Newest annual report is now **2023** (not 2022 as recorded on 08-18) — `Annual-Report-2023-2.pdf`, but its server header is `last-modified: Thu, 14 Dec 2023`. Newest audited financial statement also **2023**.
   - **The WordPress RSS feed (`/feed/`) newest post is "Everyday Champions: Alejandra Gonzalez", pubDate Tue, 08 Feb 2022.** Nothing has been posted in 4.5 years.
   - `/news-events/` newest item: 2022 Annual Report. `/newsletters/` items undated. Strategic plan on display is "**Value to the Community 2020-2023**" — expired.
   - `/leadership-update/` is the **2021** ED-transition announcement (Jennifer Hope departing "at the end of April 2021"); no successor named on-site.
   - Targeted web searches for 2026 CGC activity returned nothing dated.
   - **No 2025 or 2026 dated artifact exists anywhere I could reach.** Newest server-side artifact of any kind: **December 2023**.

**MOVEMENT vs 2026-08-18:** newest annual report corrected 2022 → **2023**. Everything else unchanged, and the currency picture is now measurably worse than "no 2025/2026 item" implied — the site's last *post* was Feb 2022 and its strategic plan expired in 2023.

**Fee/funding model — GAP NOT CLOSED.** No fee, cost, or funder statement on `/foundations-program/`, `/our-organization/`, or `/about-cgc/`. Only revenue facts published: $25.00 membership fee, Canada Helps donations, and revenue-sharing social enterprises ("Client-Partners … work, grow and share revenue as non-share capital partners"). DSO eligibility is a *screen*, not evidence of an MCCSS transfer payment.

**Field-ready (hold until the call)**
- name: **Common Ground Co-operative**
- resource_type: **service_provider**
- summary draft: "Common Ground runs Toronto social enterprises — a bakery, coffee shops and a cleaning service — where adults with developmental disabilities work and share the revenue. Its 18-week Foundations program trains you for that work; you need to be 18+, DSO-eligible, live in Toronto and travel on the TTC on your own."
- catchment: "Lives within the Toronto region"
- address: PO Box 55314, 300 Borough Dr, Scarborough M1P 4P0 · phone (416) 421-7117
- currency: **newest artifact Dec 2023; last website post Feb 2022**
- confidence: **MEDIUM** (down-weighted purely on currency; the eligibility data itself is HIGH quality and fully quoted)

**PHONE settles exactly this:** call **(416) 421-7117 ext. 703** and ask *"Is the Foundations Program running and accepting referrals in 2026, and what does it cost a family?"* Two answers, one call — currency and fees. Until then it does not ship at HIGH.

---

## 4. Frontier College → United for Literacy — VERDICT: **BUILD-RESOURCE (MEDIUM-HIGH) — THE PRIOR DELISTING RECOMMENDATION IS REFUTED**

**⚠ THIS IS THE BIGGEST MOVEMENT IN MY SET. The 2026-08-18 pass recommended DELIST on the grounds that no Toronto DD-specific stream exists. That is wrong. A Toronto developmental-disability-specific program is published, named, and running: the Independent Studies Program.**

**Six tests**
1. **Independently verifiable entity** — YES. Charity **10740 8445 RR0001** (unchanged through the 2022 Frontier College → United for Literacy rename). Independent listing: **torontocentralhealthline.ca id=190592, "United for Literacy", last updated February 27, 2026** (HTTP 200). Also 211 Ontario, Toronto Health & Social Services Directory (record 92364392), MTML.
2. **URLs live 2026-08-19** — `https://www.unitedforliteracy.ca/` **200** · `/Programs/Ontario` **200** · `/Programs/Learning-Disability-Program-Adults` **200** · `/About/News/noal-learning-disabilities-support-adults` **200** · `/sitemap.xml` **200** · healthline id=190592 **200**. **`https://www.frontiercollege.ca/` — 404 CONFIRMED AGAIN TODAY** (dead since ≥Jan 2025; the old domain does not redirect). Bot-blocked and not loadable by me: `211ontario.ca/service/92364392/…` and `torontoservicedirectory.ca/record/92364392/…` both return a "Verification" interstitial / 403 via curl, WebFetch **and** r.jina.ai — I flag these as *not loaded by me*, and I do not rest the verdict on them.
3. **Documented catchment — Toronto named verbatim on `/Programs/Ontario`:** Southern Ontario communities served = "**Guelph, Hamilton, Kingston, Kitchener-Waterloo, Toronto (Downtown and Scarborough), Ottawa, North Bay, Sudbury**"; Northwestern Ontario = "Thunder Bay, Terrace Bay, Schreiber, Marathon, Longlac, Nakina, and 20 First Nations". **Toronto-specific adult programming is listed verbatim as "Independent Studies, Computer Skills, and Credential Preparation."**
4. **In-population match — THE DISABILITY HOOK IS REAL AND PUBLISHED.**
   - `/Programs/Ontario` names **Independent Studies** as a Toronto adult program, alongside the generic descriptor "diverse range of learners, including newcomers, visible minorities, and adults with disabilities" — the 08-18 pass saw only the generic descriptor and missed the named program next to it.
   - The **Independent Studies Program** is described in its directory record as a program **for adults with developmental disabilities**, learning literacy and self-management skills, working with **adult learners who have mild intellectual disabilities**; eligibility **adults 18+ who have completed high school, have lower literacy and mild intellectual disabilities**; delivery **1-to-1 or small group with trained volunteer tutors, 1–2 hours/week, online and in person Monday–Thursday, mandatory weekly attendance September–June**; located at **35 Jackes Avenue, Toronto** (Yonge at St. Clair). ⚠ **CAVEAT: this eligibility text is from the 211/Toronto-directory record, which I could NOT load directly (bot-blocked, see test 2) — it reached me through search-result extraction. Treat the exact wording as unquoted-at-source until someone opens that record in a real browser.**
   - Separately and **fully loaded by me**: `/Programs/Learning-Disability-Program-Adults` (HTTP 200) — a **free national online** program, eligibility quoted verbatim: "**Must be 18 years or older**", "Access to a stable internet connection", "Access to a computer or tablet", "Motivated to learn and engage in the program"; cost "**At no cost to you**"; contact Madina Asefi. This one is a *learning-disability/literacy* program, national and remote — a weaker disability hook than Independent Studies, and not Toronto-scoped.
5. **Verifiable contact** — YES. **35 Jackes Ave, Toronto, ON M4T 1E2 · 1-800-555-6523 · fax 1-866-923-5837 · information@unitedforliteracy.ca** (healthline record, updated 2026-02-27).
6. **Dated evidence** — STRONG. Sitemap `lastmod` values include **2026-08-04**, **2026-07-20**, **2026-06-19**, **2026-06-16**; `/Programs/Ontario` lastmod **2025-11-24**. News item `/About/News/noal-learning-disabilities-support-adults` published **Feb. 06 2025**, describing the "Learning Disabilities Project" — "The Learning Disabilities Project offers comprehensive support for learners who are overcoming profound and severe obstacles to reading, writing, and processing information." Healthline record updated **2026-02-27**.

**Method note — how the 08-18 pass missed it:** the brief's prescribed searches were run. What found it was searching the *program name* pattern rather than the disability term: `"United for Literacy" "Independent Studies" adults developmental disabilities Ontario Toronto`. The sitemap does not expose an Independent Studies page — the program is named only inside the `/Programs/Ontario` prose and in third-party directory records. Guessed-URL and sitemap approaches both fail on it.

**Field-ready**
- name: **United for Literacy — Independent Studies Program** (formerly Frontier College)
- resource_type: **service_provider**
- summary draft: "United for Literacy runs Independent Studies in Toronto — free one-to-one and small-group tutoring for adults with a mild intellectual disability who want to keep building reading, writing and everyday self-management skills. It runs September to June, online or in person, and you don't need DSO approval to join."
- catchment: Toronto (Downtown and Scarborough), plus Guelph, Hamilton, Kingston, Kitchener-Waterloo, Ottawa, North Bay, Sudbury, Thunder Bay and Northwestern Ontario
- eligibility quote: Toronto adult programming = "Independent Studies, Computer Skills, and Credential Preparation" (site, verbatim); program-level eligibility "adults 18+ … lower literacy and mild intellectual disabilities" (directory record, **not loaded at source**)
- address: 35 Jackes Ave, Toronto, ON M4T 1E2 · phone 1-800-555-6523 · information@unitedforliteracy.ca
- fees: **free** — volunteer-tutor model, not DSO-gated
- URLs: unitedforliteracy.ca (200), /Programs/Ontario (200), /Programs/Learning-Disability-Program-Adults (200) — all 2026-08-19. **frontiercollege.ca 404 — must be repointed wherever we carry it.**
- currency: sitemap lastmod 2026-08-04; healthline record 2026-02-27
- confidence: **MEDIUM-HIGH** — HIGH on entity, catchment, contact, currency; the one soft spot is that the DD-specific eligibility sentence sits on a bot-blocked directory record. One browser load of `torontoservicedirectory.ca/record/92364392/` upgrades this to HIGH.

**DO NOT DELIST.** Our inclusion rule (generic service, no disability hook = routing knowledge, not a row) does **not** exclude this: the disability hook is explicit and Toronto-scoped.

---

## 5. Harmony Place Support Services — VERDICT: BUILD-RESOURCE (HIGH)

**Six tests**
1. **Independently verifiable entity** — YES. Charity **13740 8316 RR0001**, published on the site.
2. **URLs live 2026-08-19** — `https://harmonyplace.on.ca/` **301 → https://www.harmonyplace.on.ca/` (200)** · `/hp/accessing-services` **301→200** · `/hp/day-programs/` **301→200** · `/hp/contact-us/` **200**. No sitemap.xml and no wp-sitemap.xml (both absent) — the intake page was found by URL probing, since `/hp/day-programs/` links to it only as "click **HERE**". Dead guesses: `/hp/intake/` 404, `/hp/services/` 404, `/hp/how-to-access-services/` 404.
3. **Documented catchment** — Toronto. The funded route points at **DSO Toronto Region** specifically ("visit www.dsotoronto.ca"), and French service is described as for "adults with intellectual disabilities **in Toronto**". No formal catchment sentence beyond that.
4. **In-population match — THE SPLIT AGE GATE IS RE-VERIFIED LIVE TODAY, VERBATIM:**
   - Fee-for-service: "**Individuals over 18 interested in purchasing services may fill out HPSS' Intake Questionnaire and return it to Jackie Kelly, Program Manager by email to jackie@harmonyplace.on.ca or by mail to 132 Railside Rd. Unit #6 Toronto, ON. M3A 1A3**"
   - Government-funded: "**For funded services for people over 21 visit www.dsotoronto.ca or call 1-855-DS-ADULT (1-855-372-3858)**"
   - **→ The 18–21 private-pay-only window stands, unchanged, on the live page.** This is the single most useful fact in the set and it survived re-verification.
   - French: same DSO contact, 1-855-372-3858 (local 416-925-4930).
   - ⚠ Note the gate lives on `/hp/accessing-services`, NOT on the home page or `/hp/day-programs/` — neither of those publishes any age or eligibility text. Anyone re-checking must go to the intake page.
5. **Verifiable contact** — YES. **6-132 Railside Rd., Toronto, ON M3A 1A3 · (416) 510-3114 · info@harmonyplace.on.ca**. Intake: fee-for-service → **Jackie Kelly, Program Manager, jackie@harmonyplace.on.ca**; funded → **DSO Toronto 1-855-372-3858**.
6. **Dated evidence** — YES. Blog posts "**Harmony Place's 50/50 Raffle Fundraiser!**" dated **August 12–13, 2026** (one week before today) and "**Support Harmony Place – Enter our 50/50 Raffle!**" dated **May 1, 2026**.

**MOVEMENT vs 2026-08-18:** none of substance. Everything re-verified as recorded. The only refinement is the exact URL of the intake page (`/hp/accessing-services`, no trailing slash, 301s from the slashed form).

**Programs published:** Health and Wellness · Leisure · Community Outings · Educational Programs · Life Skills · additional specialized day programs.

**Field-ready**
- name: **Harmony Place Support Services**
- resource_type: **service_provider**
- summary draft: "Harmony Place runs weekday programs in North York for adults with disabilities — wellness, life skills, community outings and learning. Two ways in, and the age matters: from 18 you can buy a spot directly through Jackie Kelly; government-funded spots only start at 21 and go through DSO Toronto."
- catchment: Toronto (funded route via DSO Toronto Region)
- eligibility quotes: as above, both verbatim
- address: 6-132 Railside Rd., Toronto, ON M3A 1A3 · phone (416) 510-3114 · info@harmonyplace.on.ca
- URLs: www.harmonyplace.on.ca (200), /hp/accessing-services (200), /hp/day-programs/ (200) — all 2026-08-19
- currency: blog posts 2026-08-12/13 and 2026-05-01
- confidence: **HIGH**

**Gap remaining:** the fee-for-service *price* is not published (only the route to request it). Minor.

---

## 6. Meta Centre — VERDICT: BUILD-RESOURCE (HIGH) — and **TORONTO RESPITE IS CONFIRMED**

**Six tests**
1. **Independently verifiable entity** — YES-PARTIAL. No charity number surfaced on `/contact/`, but the org is **FOCUS Accreditation accredited** (focusaccreditation.org linked from the home page), publishes **audited financial statements** (`/financial-statements/`), **annual reports** (`/annual-reports/`), a **governance** page, a **complaint process**, and runs an **MCSS-branded staff curriculum portal at `mcss.metacentre.ca/curriculum`** — a direct ministry linkage. It also links **dsontario.ca** and **dsotoronto.ca/fr/** from its own footer.
2. **URLs live 2026-08-19** — `https://metacentre.ca/` **200** · `/programs/respite-services/` **200** · `/contact/` **200**. Confirmed present in nav: `/programs/day-services/`, `/programs/supported-group-living/`, `/programs/supported-independent-living/`, `/annual-reports/`, `/financial-statements/`, `/strategic-plan-2026-2029/`, `/celebrating-40-years/`, `/fr-ca/`. As flagged, **`metacentre.ca/sitemap_index.xml` 404s** — nav-link extraction is the way in.
3. **Documented catchment** — GTA, delivered from four named sites: **Toronto (head office) 401 Champagne Drive, M3J 2C6** · **Vaughan 7465 Kipling Avenue, L4K 5K8** · **Scarborough (Morningside) 1345 Morningside Avenue, Unit 10** · **Scarborough (Morrish) 211 Morrish Road**.
4. **In-population match** — "people with developmental disabilities, persons with dual diagnoses, and individuals with multiple disabilities". **Age band GAP ONLY PARTLY CLOSED**: the only published age figure is summer camp "**10+**". No general minimum or maximum age is published for respite or day services. **NO GENERAL ELIGIBILITY AGE PROSE PUBLISHED.**
5. **Verifiable contact — ADDRESS GAP CLOSED.** **401 Champagne Drive, Toronto, ON M3J 2C6 · Tel 416-736-0199 · Fax 416-736-9181 · lcianfrini@metacentre.ca**. Named staff: CEO **Joe Passaretti**; Director of Operations **Carla Torbidone** ext. 341; **Respite Services Supervisor Nicole Corasaniti ext. 337 · ncorasaniti@metacentre.ca**; Toronto facilitator **Maredith Stephenson** ext. 317; Vaughan **Sara Williamson** ext. 320; Scarborough **Audrey Daley** 416-286-3634 ext. 604. French: "**Pour services en francais, composez le numero 416-749-5489**".
6. **Dated evidence** — already established (home-page items **August 17 2026**, "Celebrating 40 years!" **July 21 2026**, "Strategic Plan 2026–2029" **June 30 2026**); not re-litigated. Corroborated in nav by `/strategic-plan-2026-2029/` and `/celebrating-40-years/`.

**RESPITE — THE HIGH-VALUE ITEM, verbatim from `/programs/respite-services/`:**
- Definition: "**Respite care is a support service that provides families and caregivers with temporary relief from the physical and emotional demands of caring for a loved one with special needs.**"
- **Offerings, with TORONTO NAMED EXPLICITLY:**
  - **Saturday programs — run at BOTH Vaughan (7465 Kipling Avenue) AND Toronto (401 Champagne Drive), 9:00 AM–3:00 PM**
  - **Evening Respite Social Club — Tuesday and Thursday, 3:00–8:00 PM**
  - **Once-per-month Sunday program**
  - **Holiday and March Break camps**
  - **Summer camp, June–August, ages "10+"**
- **Intake route: "An initial intake is required before accessing any of these services."** → **Nicole Corasaniti, 416-736-0199 ext. 337, ncorasaniti@metacentre.ca**. **No DSO referral is stated as a requirement** — families appear to be able to approach Meta Centre directly. That is materially useful given Toronto has no respite-matching registry.
- **Fees: NOT DISCLOSED on the page.** Gap not closed.

**→ Unlike Karis, Meta Centre's Toronto respite is confirmed at a named Toronto street address with a named intake person.** Given respiteservices.com ceased 2025-04-01 with no successor host, this is one of the few directly-reachable respite doors left in Toronto and is worth shipping on that basis alone.

**Field-ready**
- name: **Meta Centre**
- resource_type: **service_provider**
- summary draft: "Meta Centre has supported people with developmental disabilities, dual diagnoses and multiple disabilities across the GTA for 40 years. Its respite programs run in Toronto and Vaughan — Saturdays, weekday evenings, one Sunday a month, and holiday and summer camps — and you can call Nicole Corasaniti directly at 416-736-0199 ext. 337 to arrange intake."
- catchment: GTA — Toronto, Vaughan, Scarborough (four named sites)
- eligibility quote: "people with developmental disabilities, persons with dual diagnoses, and individuals with multiple disabilities"; summer camp "10+"; otherwise **no age band published**
- address: 401 Champagne Drive, Toronto, ON M3J 2C6 · phone 416-736-0199 · French 416-749-5489
- URLs: metacentre.ca (200), /programs/respite-services/ (200), /contact/ (200) — all 2026-08-19
- currency: home-page news 2026-08-17; 40th anniversary 2026-07-21; Strategic Plan 2026–2029 dated 2026-06-30
- confidence: **HIGH**

**GAPS NOT CLOSED:** respite fees, general age band, charity registration number. **PHONE would settle:** "What does a Saturday respite day cost, is Passport accepted, and what's the age range?"

---

## 7. LIGHTS (Community Living Toronto) — VERDICT: BUILD-RESOURCE (MEDIUM-HIGH) — **UPGRADED FROM MEDIUM; ALL THREE NAMED GAPS CLOSED**

**Six tests**
1. **Independently verifiable entity** — YES. Operates under **Community Living Toronto, charity 10769 4143 RR0001** (published on lights.to). Funder linkage is documented: **MCCSS funds two LIGHTS Facilitator positions**, and LIGHTS is described as operating "In partnership with Community Living Toronto and the Ontario provincial government, Ministry of Children, Community and Social Services (MCCSS)". A 2016 CBC News piece independently reports provincial funding for the program.
2. **URLs live 2026-08-19** — `https://lights.to/` **301 → https://www.lights.to/` (200)** · `/faq` **200** · `/contact-us` **200** · `/our-services-1` **200** · `/our-impact` **200** · `/sitemap.xml` **200**. ⚠ **THE CLT-SIDE HAZARD IS REAL AND I HIT IT:** `https://cltoronto.ca/lights-newsletter-february-edition/` **404**, `https://cltoronto.ca/lights/` **404**, `https://cltoronto.ca/lights-to/` **404**, `https://cltoronto.ca/wp-sitemap.xml` **404** (returns a styled "Page not found | Community Living Toronto"). These URLs are indexed by search engines and were live before the CLT relaunch. **Per the hazard rule: these are MOVED, not dead — the program is verified alive on its own domain, so the CLT 404s carry no negative weight.** Do not cite cltoronto.ca deep links anywhere.
3. **Documented catchment — GAP CLOSED, verbatim from `/faq`:** applicants must "**live within and be seeking residential opportunities within the city of Toronto**". Strictly Toronto.
4. **In-population match — ELIGIBILITY PROSE GAP CLOSED. Full quoted screen from `/faq`:**
   - "**have an intellectual disability and be eligible for supports in the developmental services sector as assessed through Developmental Services Ontario -Toronto Region (DSOTR)**"
   - "**be at least 18 years of age**"
   - "**live within and be seeking residential opportunities within the city of Toronto**"
   - plus: desire to connect with other families and explore living arrangements; willing to develop comprehensive plans and budgets; prepared to self-manage the living situation.
   - ⚠ **CONTRADICTION WORTH CARRYING CAREFULLY:** CLT's own program description says "**You do not need DSO (Developmental Services Ontario) funding to access LIGHTS**", while the FAQ requires **DSOTR-assessed eligibility**. These are reconcilable — you must be *found eligible* by DSO Toronto, but you do not need *allocated DSO funding in hand*. LIGHTS explicitly supports families "**while waiting for Ministry-funded supports**". **Model it that way, and don't let a caregiver read "no DSO needed" as "no DSO assessment needed."**
5. **Verifiable contact — PHONE GAP CLOSED.** **647.725.1326 · LIGHTS@cltoronto.ca · 20 Spadina Road, Toronto, ON M5R 2S7**. Named staff: **Mike Adair, Senior Facilitator – LIGHTS, madair@cltoronto.ca**. Eligibility screening form at `/initial-consult-form`. (Also on file: Kate Zahnow, Fundraising Team Lead, 437.217.2728; Karla Dendrinos, PR & Marketing, 647.501.2075; CLT main line 647-426-3220 / contactus@cltoronto.ca.)
6. **Dated evidence — GAP CLOSED via sitemap lastmod (acceptable per the runbook).** `https://www.lights.to/sitemap.xml` shows **`/leadership-1` lastmod 2026-05-29**, **`/our-impact` lastmod 2026-04-30**, **`/ways-to-give` lastmod 2026-03-03**, **`/contact-us` lastmod 2026-01-21**, **`/therowanfund` lastmod 2026-01-21**, `/stay-in-touch-form` 2025-09-24, `/home` 2025-05-29. Five distinct 2026 modifications, the newest three months ago. Contrast the stale corners: `/faq` lastmod 2023-06-27, `/our-services-1` 2023-08-11, `/our-services` 2021-08-23 — so the *eligibility text* is 2023-vintage even though the site is actively maintained. Worth a re-check at next refresh.

**Money mechanics — captured (verbatim from `/faq` and `/our-services-1`):**
- "**LIGHTS funding is also available, up to a maximum of $25,000 annually for up to 5 years per family**"
- "**If there is a need to request funding from LIGHTS, families are asked to contribute a minimum of 20% of the funding gap.**"
- "**LIGHTS funding is possible through the support of our generous community of donors.**"
- 98% of donations directed to individualized living costs; program launched 2011; 81 people housed to date.
- Service steps: initial consultation & eligibility assessment → life planning → budget determination → funding proposal assistance → implementation support.
- Related: **TIFS (Trying-It-On-For-Size)** — a **fee-for-service** short-stay apartment program for building independent-living skills. Named in CLT's description; **not published on `/our-services-1`**, so treat as adjacent, not part of the LIGHTS row.

**Field-ready**
- name: **LIGHTS**
- resource_type: **program_administrator** (it administers interim funding and planning; it is not itself a residential service provider)
- summary draft: "LIGHTS helps Toronto families set up a home outside the family house for an adult with an intellectual disability — a facilitator works with you on the plan, the budget and the funding proposal, and the program can contribute up to $25,000 a year for up to five years while you wait for ministry funding. You need to be 18+, found eligible by DSO Toronto, and looking to live in Toronto; families are asked to cover at least 20% of the gap."
- catchment: City of Toronto only
- eligibility quote: as above, verbatim from /faq
- address: 20 Spadina Road, Toronto, ON M5R 2S7 · **phone 647.725.1326** · LIGHTS@cltoronto.ca
- URLs: www.lights.to (200), /faq (200), /contact-us (200), /our-services-1 (200) — all 2026-08-19. **Never cite cltoronto.ca/lights* — 404 after the relaunch.**
- currency: sitemap lastmod 2026-05-29, 2026-04-30, 2026-03-03, 2026-01-21
- confidence: **MEDIUM-HIGH** (was MEDIUM). Held just below HIGH because the eligibility and services pages themselves were last modified in 2023 — the *organization* is demonstrably current, the *eligibility text* is three years old.

---

## SUMMARY TABLE

| # | Item | Verdict | Confidence | Δ vs 2026-08-18 |
|---|------|---------|-----------|-----------------|
| 1 | Addus | BUILD-RESOURCE | MEDIUM-HIGH | Currency upgraded (PDF Last-Modified 2026-07-29); Passport/fee-for-service confirmed, no MCCSS anywhere |
| 2 | Karis Disability Services | **UPDATE-EXISTING-ROW `loc_karis`** | HIGH (catchment) / MEDIUM (respite) | Toronto contact found (416-633-0614, torontoCPS@karis.org); Toronto respite NOT confirmed |
| 3 | Common Ground Co-operative | **PHONE** | MEDIUM | Newest artifact corrected 2022→2023; last site post Feb 2022. No 2025/26 item exists |
| 4 | United for Literacy | **BUILD-RESOURCE — DELISTING REFUTED** | MEDIUM-HIGH | **REVERSAL.** Toronto DD-specific Independent Studies Program found |
| 5 | Harmony Place | BUILD-RESOURCE | HIGH | No movement. Split 18/21 gate re-verified verbatim |
| 6 | Meta Centre | BUILD-RESOURCE | HIGH | Toronto respite CONFIRMED at 401 Champagne Dr; address + intake person captured |
| 7 | LIGHTS | BUILD-RESOURCE | MEDIUM-HIGH (was MEDIUM) | **Upgraded.** Eligibility, phone and 2026 currency all found |

**Dead / moved URLs found this pass:** `frontiercollege.ca` **404** (confirmed again) · `karis.org/find-services/respite` **404** (no such page) · `cltoronto.ca/lights*` **404** (relaunch breakage — MOVED, not dead) · `metacentre.ca/sitemap_index.xml` **404** · `harmonyplace.on.ca` has no sitemap.

**Bot-blocked, NOT loaded by me:** `211ontario.ca/service/92364392/…` and `torontoservicedirectory.ca/record/92364392/…` — 403 / "Verification" interstitial via curl, WebFetch and r.jina.ai alike. One browser load upgrades United for Literacy to HIGH.

**Open PHONE questions (3):**
1. **Karis, 416-633-0614 or 416-630-3646** — does Toronto get Adult/Children's respite, or is it other districts only?
2. **Common Ground, (416) 421-7117 ext. 703** — is Foundations running and taking referrals in 2026, and what does it cost?
3. **Meta Centre, 416-736-0199 ext. 337** — respite fees, Passport acceptance, and the age range.
