# Niagara — modality 06_snowball — CANDIDATES

**STATUS: IN PROGRESS** (written early per the brief, re-saved throughout)

Modality: **the agency snowball** — walk each known agency's own site for the pages that name OTHER
organisations (partner lists, referral pages, "community resources", newsletters, annual reports,
funder grantee lists), then one level deeper on anything new.

⚠ **Precision warning applied to my own output.** This modality is measured at 32%. Everything in
the CANDIDATES section below clears the six-test bar or says exactly which test it fails.
Everything that does not is in **§LEADS**, and out-of-scope trip-overs are one line each in the
hunt record.

⚠ **Recall loss stated, not absorbed** (brief's requirement): the 211 family is no longer a
discovery instrument, and the 211 index was the thing that reached bodies whose disability hook
sits only in eligibility prose (measured 37–76% of records in past areas). `niagarahealthline.ca`
does not exist — Niagara shares Hamilton's `hnhbhealthline.ca`. **The snowball is now carrying
recall the index used to carry, and an absence I assert here is weaker than the same absence would
have been two weeks ago.** I have not asserted any region-wide absence on the strength of this
modality alone.

---

# CANDIDATES

## A. The Community Living cluster — the programmes INSIDE the five agencies

Earlier modalities established the five agencies as BODIES (`02_211index.md`). None of them walked
the agencies' own sites. Everything in this section is a **named programme with its own contact
and its own eligibility**, reached from the agency's own pages, and none of it is in any findings
file or in `data/`.

### All Hands In / "Well Preserved" — a supported-employment social enterprise (Inclusion West Niagara)
- **What it is:** a working food-production social enterprise that employs adults with
  developmental disabilities making and selling preserves under the *Well Preserved* brand.
- **Who runs it:** Inclusion West Niagara (charity; the MCCSS-funded DD agency for west Niagara)
- **Which municipality/municipalities:** **Grimsby · Lincoln · West Lincoln** (production and
  ordering run out of the Grimsby administration office / Beamsville centre)
- **Catchment:** in the agency's words, its services "are delivered throughout **West Niagara**"
- **Disability hook (quoted):** *"has grown into a successful venture that **creates meaningful
  employment opportunities for people with developmental disabilities**"*
- **Ages:** adults (the agency's adult services are 18+; the page states no separate gate)
- **Cost / value:** it is a *job*, not a fee service. Product side: *"Our condiments and jellies
  are available in 250 ml jars. **$9.00 each.**"*
- **How to apply:** work placements route through the agency's employment service (Skills to
  Success); product/custom orders on **905-563-4115 ext. 274** /
  **wellpreserved@inclusionwestniagara.ca**
- **URLs:** parent `https://inclusionwestniagara.ca/services-supports/` — **LOADED-OK**;
  child `https://inclusionwestniagara.ca/services-supports/all-hands-in/` — **JS-only in the raw
  HTML** (the rendered page returns a cookie-banner shell), **content recovered LOADED-OK via
  `wp-json/wp/v2/pages?per_page=100`**, which is the brief's prescribed order and cost no search
  budget.
- **Contact:** 905-563-4115 ext. 274 · wellpreserved@inclusionwestniagara.ca (the All Hands In
  page). Admin office **191 South Service Road, Grimsby, ON L3M 4H6**, 905-563-4115,
  info@inclusionwestniagara.ca (the GENERAL INQUIRIES page).
- **Currency evidence:** the wp-json `modified` stamp on the All Hands In page is
  **2026-04-03**, and on the site's partners page **2026-06-05** — first-party dated artifacts,
  not a registry.
- **Confidence:** **HIGH** — first-party, dated, contactable, disability hook quoted.
- **Modality + provenance:** snowball — Community Living Fort Erie's partner list → the five-agency
  DD map → Inclusion West Niagara's own site → wp-json page enumeration.
- **Already carried?** `grep -i 'All Hands In\|Well Preserved' data/local_resources.csv data/programs.csv` → **0 hits**. `grep -il` across `notes/w1_pool/niagara/findings/*.md` → **0 hits**.

### Summer Camp Inclusion Program (Inclusion West Niagara) — ⭐ the west-Niagara answer to the gap Phase A found
- **What it is:** IWN supplies a **dedicated 1:1 inclusion worker** so a child with a developmental
  disability can attend an ordinary community summer camp.
- **Who runs it:** Inclusion West Niagara (charity, MCCSS-funded)
- **Which municipality/municipalities:** **Grimsby · Lincoln · West Lincoln**
- **Catchment:** west Niagara — the agency's stated service area
- **Disability hook (quoted):** *"The Summer Camp Inclusion Program provides **dedicated inclusion
  workers for children attending local community camps**. Support is tailored to each child to
  promote participation, engagement, and a positive camp experience."*
- **⚠ Read for the EXCLUSION, not only the inclusion (brief's rule):** *"**Availability is limited
  and depends on registration numbers and staffing resources.**"* It is not an entitlement. Do not
  publish it as "there is a worker for your child."
- **Ages:** children (referral is through Contact Niagara, the 0–17 access body)
- **Cost / value:** none published
- **How to apply:** *"contact the **Family Support Coordinator at 905-563-4115 ext. 113**. If you
  are not connected to our Family Support Program, **a referral through Contact Niagara is
  required**. They can be reached at **1-800-933-3617**"*
- **URLs:** `https://inclusionwestniagara.ca/services-supports/children/` — JS-only raw, content
  **LOADED-OK via wp-json**; `https://www.contactniagara.org/` — carried route, already verified in
  `04_provlocal.md`
- **Contact:** 905-563-4115 ext. 113 (from the Children's Services page)
- **Currency evidence:** wp-json `modified` **2026-04-19** on the Children's Services page
- **Confidence:** **HIGH**
- **⚠ WHY THIS MATTERS MORE THAN ITS SIZE:** Phase A and `01_municipal_sub_west.md` established
  that **Grimsby, Lincoln and West Lincoln have no municipal recreation fee assistance, no OW
  counter and no in-town specialized transit**, and that West Lincoln's own site refers residents
  to YMCA Helping Hands. This is a **camp-inclusion service inside those three towns** that no
  municipal page names. It is the "agency that exists only on a bigger agency's page" shape the
  brief says to aim at.
- **Already carried?** 0 hits in `data/`; 0 hits in findings.

### Weekend Respite Services (Inclusion West Niagara)
- **What it is:** planned **centre-based weekend respite** for children and youth with
  developmental disabilities.
- **Who runs it:** Inclusion West Niagara
- **Which municipality/municipalities:** Grimsby · Lincoln · West Lincoln (centre-based; the
  agency's two centres are the **CD Hopkins Centre, 4330 Lincoln Avenue, Beamsville L0R 1B0** and
  the **Livingston Resource Centre, 41 Livingston Avenue, Grimsby L3M 1L2**)
- **Catchment:** west Niagara
- **Disability hook (quoted):** *"Weekend Respite provides planned, centre-based support for
  children and youth… **Respite offers families time to rest**, manage personal commitments, or
  spend focused time with other family members"* — on the agency's Children's Services page, whose
  own framing sentence is *"We support **children with developmental disabilities** and their
  families"*
- **Ages:** children and youth (0–17; adult respite is a different route)
- **Cost / value:** none published
- **How to apply:** *"contact the Respite Program at **905-563-4115 ext. 116**. **A referral
  through Contact Niagara is required.** They can be reached at 1-800-933-3617"*
- **URLs:** as above — wp-json LOADED-OK; the rendered page is JS-only
- **Contact:** 905-563-4115 ext. 116
- **Currency evidence:** wp-json `modified` 2026-04-19
- **Confidence:** **HIGH**
- **Already carried?** 0 hits in `data/` for "Weekend Respite"; 0 hits in findings.

### Children's Supported Living (Inclusion West Niagara) — ⚠ a hard exclusion nobody has recorded
- **What it is:** a staffed residential home for children/youth with developmental disabilities.
- **Disability hook + the exclusion, quoted:** *"provides a safe, home-based setting for **up to
  six male youth** who require ongoing supervision and support… Our team is trained to support a
  wide range of developmental and complex needs, including **FASD, Autism Spectrum Disorder, Dual
  Diagnosis, and Acquired Brain Injury**."*
- ⚠ **It is MALE-ONLY.** The page says "six male youth". A family with a daughter is excluded and
  no page says so anywhere else. This is exactly the eligibility-prose read the brief demands.
- **Other operational facts, first-party:** 1:2 staffing ratio; overnight staffing includes *"both
  an awake and a sleeping team member"*; access to *"occupational therapy, behavioural services,
  speech and language therapy, and nursing consultation."*
- **Which municipalities:** Grimsby · Lincoln · West Lincoln
- **How to apply:** referral through **Contact Niagara, 1-905-684-3407**
- **URLs:** `https://inclusionwestniagara.ca/services-supports/children/` — wp-json LOADED-OK
- **Currency:** wp-json `modified` 2026-04-19
- **Confidence:** **HIGH** for the programme and the exclusion; **MEDIUM** on current vacancy (no
  page states it)
- **Already carried?** 0 hits.

### Hopkins Community Participation Services + Adult Case Management + Homeshare (Inclusion West Niagara)
- **What they are:** the agency's three adult streams — a **centre-based day programme**, an
  **Adult Case Management Coordinator** service, and a **Homeshare** host-family living option.
- **Which municipalities:** Grimsby · Lincoln · West Lincoln. Hopkins runs at **4330 Lincoln
  Avenue, Beamsville, Monday to Friday, 8:00 a.m. – 4:00 p.m.**, *"from one to five days per week."*
- **Catchment (quoted):** *"Services are delivered throughout **West Niagara** and take place in a
  mix of centre-based programs and community-based locations"*
- **Disability hook (quoted):** *"Community Participation Services (CPS) support **adults** in
  building life skills… "* on a page whose parent states the agency supports *"adults with
  developmental disabilities"*
- **Ages (quoted):** *"**Eligibility: Participants must be 18 or older.**"*
- **How to apply (quoted):** *"Referrals are coordinated through **Developmental Services Ontario
  (DSO)**… DSO Hamilton–Niagara 1-877-376-4674"*. Homeshare directly:
  **rkubik@inclusionwestniagara.ca / 905-563-4115 ext. 123**
- **URLs:** `/services-supports/community-participation-services/` and `/services-supports/adults/`
  — JS-only raw, both **LOADED-OK via wp-json**
- **Currency:** wp-json `modified` **2026-06-30** (adults) and **2026-04-09** (CPS)
- **Confidence:** **HIGH**
- ⚠ **A correction candidate for the DSO row, quoting BOTH sides:** IWN's Adult Services page
  publishes the DSO Hamilton-Niagara address as *"**40 King Street East** Hamilton, ON L8N 1B2"*.
  **DSOHNR's own contact page (verified in Phase A) says "140 King Street East, Suite 4."** We
  carry 140. **The agency page is wrong, not us** — recorded here so a later pass does not "fix"
  a correct row from this source.
- **Already carried?** 0 hits for Hopkins / Homeshare / Adult Case Management Coordinator.

### People Helping People Achieve — Port Colborne Self Advocates
- **What it is:** a **self-advocate-led peer support group** for adults with an intellectual /
  developmental disability, meeting monthly.
- **Who runs it:** Community Living Port Colborne-Wainfleet (charity)
- **Which municipality/municipalities:** **Port Colborne · Wainfleet**
- **Catchment:** CLPCW's own stated population — *"people who have been identified as having an
  **intellectual/developmental disability**"* (the sentence sits in the site footer on every page)
- **Disability hook (quoted):** *"**Port Colborne Self Advocates** — A support group of
  self-advocate leaders who are strong and stand together. Talking* Learning* Listening* Giving —
  **Monthly Meetings**"*
- **Ages:** adults (not stated numerically)
- **Cost / value:** none published — a peer group, no fee named
- **How to apply:** *"Contact: **905 835 8941 x175 (leave a message)** · By email:
  **peoplehelpingpeople@clpcw.com**"*
- **URLs:** parent `https://www.portcolbornecommunityliving.com/` — **LOADED-OK** (200, 16,150 B);
  child `https://www.portcolbornecommunityliving.com/community-resources/` — **LOADED-OK** (200,
  13,789 B, real body containing the group's own block)
- **Contact:** 905-835-8941 ext. 175; agency office **100 McRae Ave., Port Colborne, ON L3K 2A8**,
  905-835-8941, info@clpcw.com
- **Currency evidence:** the page's wp-json `modified` is **2024-07-04**; the agency's site index
  and news pages are stamped **2026-07-22 / 2026-07-24**, i.e. the site is actively maintained.
  ⚠ **Currency is the weak leg here** — the resource page itself has not been touched since 2024.
  **MEDIUM on currency, HIGH on existence.**
- **Confidence:** **MEDIUM-HIGH** (fails test 6 partially — see above)
- **Modality + provenance:** snowball — the DSO county register's agency URL →
  `portcolbornecommunityliving.com` → wp-json enumeration → the `/community-resources/` page
- **Already carried?** `grep -i 'People Helping People'` in `data/` → **0 hits**; in findings → **0 hits**.

### S.T.A.R. (Stop, Think, Act, Report) — rights and abuse training
- **What it is:** **rights-and-abuse-recognition training delivered to people with an intellectual
  disability themselves**, not to staff — the self-advocacy counterpart of a safeguarding policy.
- **Who runs it:** Community Living Port Colborne-Wainfleet
- **Which municipalities:** Port Colborne · Wainfleet
- **Disability hook (quoted):** *"**S.T.A.R (Stop, Think, Act, Report) Rights and Abuse
  Training**"*, published under the agency's stated population (intellectual/developmental
  disability)
- **How to apply:** *"contact: **905 835 8941 ext. 175** (leave a message) · By email:
  **peoplehelpingpeople@clpcw.com**"*
- **URLs:** `https://www.portcolbornecommunityliving.com/community-resources/` — **LOADED-OK**
- **Currency evidence:** same page, `modified` 2024-07-04 — **MEDIUM**
- **Confidence:** **MEDIUM** — real, contactable, disability-specific, but thin on published
  operating detail and the page is two years stale. **This is a LEAD-grade currency with
  CANDIDATE-grade everything else**; flagged rather than smoothed.
- **Already carried?** 0 hits.

### Without Borders Day Services (Community Living Port Colborne-Wainfleet)
- **What it is:** the agency's named **day service** for adults with a developmental disability.
- **Which municipalities:** Port Colborne · Wainfleet
- **Disability hook:** published under the agency's footer statement of population (quoted above)
- **Hours, quoted:** *"All Without Borders Day Services are **9am-3pm** (**Note: Starting Oct. 21st,
  Without Borders will be Mon-Sun 9am-3pm**)"* — ⚠ **seven days a week**, which is unusual for a
  day programme and is the kind of fact a caregiver needs.
- **How to apply:** *"To register email **withoutborders@clpcw.com** or call **905-835-8941 ext.
  786**. For more information call **Bobbie Broughton, Manager at 905 835-8941 x 116**"*
- **URLs:** `https://www.portcolbornecommunityliving.com/news-events/without-borders-activities/`
  — **LOADED-OK** (200, 13,348 B)
- **Currency evidence:** wp-json `modified` **2026-07-08** — a first-party dated artifact six weeks
  old. **This one passes test 6 cleanly.**
- **Confidence:** **HIGH**
- **Already carried?** `grep -i 'Without Borders'` → **0 hits** in `data/` and in findings.
- ⚠ **Note the named individual.** Prefer ext. 786 / withoutborders@clpcw.com over the manager's
  name, which will churn.

### Community Living St. Catharines — the address and phone nobody has recorded, plus its catchment
- `02_211index.md` reports the four CL agencies as one block with no contact detail. From the
  agency's own site: **Administrative Office, 79 Welland Avenue, St. Catharines, ON L2R 2M8 ·
  Phone (905) 688-5222 ext. 231 (Reception/General Inquiries) · Fax (905) 688-9926.**
  CEO listed on the same page (role, not carried here — names churn).
- **URLs:** `https://www.clstcatharines.ca/contact` — **LOADED-OK** (200, 10,088 B);
  `https://www.clstcatharines.ca/sitemap.xml` — **LOADED-OK** (200, real, 36 URLs). ⚠ It is a
  **HubSpot** site, **not WordPress** — `wp-json` 404s and `sitemap_index.xml` returns a
  **HubSpot 404 page under HTTP 200 wearing `<title>Error 404 | Page not found</title>`** — an
  **eighth measured false-200 variant** for the trap catalogue (see the hunt record).
- **Services published:** Children's Services · Adult Accommodations · Community Participation.
- **Currency evidence:** sitemap `lastmod` **2026-07-08**; a news item *"70 years of Community
  Living St. Catharines"*.
- **Confidence:** HIGH on contact; this is an **EDIT to a body an earlier modality reported**, not
  a new candidate.

### Best Buddies × Community Living St. Catharines — a friendship-matching chapter operating in Niagara
- **What it is:** **Best Buddies** volunteer friendship matching, running jointly with Community
  Living St. Catharines.
- **Which municipality:** **St. Catharines**
- **Disability hook:** the programme runs with, and for, CLSC's population (people with
  intellectual disabilities); the page is titled *"Best Buddies and Community Living
  St.Catharines"*
- **Currency evidence — dated and recent:** *"On **Saturday, February 7**, our community came
  together for a Valentine's Day canvas painting event… We also had the chance to interview a few
  of our amazing **Best Buddies volunteers**"* (Saturday 7 February falls in **2026**). Sitemap
  `lastmod` on the CLSC story index is 2026.
- **URLs:** `https://www.clstcatharines.ca/stories-best-buddies-cls` — **LOADED-OK** (200, 8,589 B)
- **Confidence:** **MEDIUM** — the *activity* is first-party and dated, but **I have not yet
  established the chapter's own intake route, its host institution or a Best Buddies Canada page
  naming a Niagara chapter.** By the brief's rule that is a **LEAD on tests 3 and 5**, and it is
  reported here only because the disability hook and the currency are solid.
- **Already carried?** `grep -i 'Best Buddies'` → **0 hits** in `data/` and **0 hits** in findings.

## B. The developmental-services access layer

### Family Counselling Centre Niagara — Adult Protective Service Worker (APSW) Program ⭐
`03_cmsm.md` surfaced this as a **name in a register with no operational detail** and correctly
labelled it a lead. **I walked the agency's own site and it now clears all six tests.** This is a
lead promoted to a candidate, not a re-report.
- **What it is:** Niagara's **Adult Protective Service Worker** programme — the caseworker who
  helps an adult with a developmental disability living independently stay safe and housed.
- **Who runs it:** Family Counselling Centre Niagara (charity, operating since 1964; shares
  privacy/accountability infrastructure with FACS Niagara)
- **Which municipality/municipalities:** **all twelve** — the agency publishes **three offices**
  (St. Catharines head office, Welland, Niagara Falls) and describes itself as serving *"the
  Niagara Region"*
- **Catchment (quoted):** *"The Family Counselling Centre has been offering quality counselling
  services to individuals, couples and families in **the Niagara Region** since 1964… **If you live
  or work in the Niagara region**…"*
- **Disability hook (quoted, and it is unambiguous):** *"The Adult Protective Service Worker (APSW)
  program supports **adults with a developmental disability** to live independently, safely, and
  securely in the community… assessment, referrals, goal setting, advocacy, case coordination,
  problem solving, life skills development, and counselling."*
- **Ages / eligibility (quoted in full, because the exclusions matter):** *"The APSW program is
  open to those individuals **18 years and above who have a confirmed developmental disability**.
  Individuals may **already be living independently or be moving towards independence**.
  Individuals may **voluntarily request service** or express a desire to be part of the program.
  **Having the support of family is helpful, but the program is also open to those who have limited
  social supports.**"*
  ⚠ Note what that excludes: **a confirmed developmental disability is required** (so it is a
  DSO-gated service, not an open-door one), and it is aimed at people living **independently or
  moving toward it** — not at someone in a staffed group home.
- **Cost / value:** the APSW programme itself is MCCSS-funded, no fee published. (The agency's
  *counselling* services are separately fee-based on a published sliding scale — see the next
  block.)
- **How to apply (quoted):** *"Referrals to the program can be made through **Developmental
  Services Ontario** by calling **905-297-5604 locally** or **1-877-376-4674** for toll free
  assistance."*
- **URLs:** parent `https://www.fccniagara.on.ca/` — **LOADED-OK** (200, 19,255 B);
  child `https://www.fccniagara.on.ca/adult-protective-service-worker-program/` — **LOADED-OK**
  (200, 18,007 B); child `https://www.fccniagara.on.ca/contact-us/` — **LOADED-OK** (200, 18,062 B)
- **Contact:** **Head Office, Family Counselling Centre, 82 Hannover Drive, St. Catharines, ON
  L2W 1A4 · Phone 905-937-3226 · Toll-free 1-888-394-3226 · Fax 905-641-9892** (from
  `/contact-us/`). The same page names **Welland** and **Niagara Falls** offices in a **tabbed
  widget whose addresses do not render in the served HTML** — see the hunt record; that is an
  open item, not an absence.
- **Currency evidence:** the page carries its own machine stamp **`2024-11-25T20:05:18+00:00`**;
  the contact page **`2026-06-25T13:07:42+00:00`**; footer **"© Copyright 2026"**; the careers page
  wp-json `modified` **2026-06-25**. And independently: **the DSO funded-services register names
  the programme**, while the agency's own site describes it — two sources, one of them dated 2026.
- **Confidence:** **HIGH.**
- **Modality + provenance:** snowball — `dsontario.ca/funded-services` Niagara county list (pulled
  by `03_cmsm`) named the body → I walked `fccniagara.on.ca` via `wp-json/wp/v2/pages` (15 pages)
  → the APSW page.
- **Already carried?** `grep -i 'Family Counselling Centre Niagara' data/local_resources.csv
  data/programs.csv` → **0 hits.** ⚠ `grep -i 'Adult Protective Service'` **does** hit `data/` —
  we carry `prog_apsw` plus delivery agents in Simcoe (`prog_catulpa_apsw`), Hamilton
  (`loc_banyan`) and Peel (`loc_family_services_peel`) — **but no Niagara agent.** This fills that
  hole. **Do not author a duplicate of `prog_apsw`; this is the Niagara DELIVERY AGENT.**
- ⚠ **Do not merge with Willowbridge Community Services** (o/a Family Counselling Centre of
  **Brant**), a different corporation in the same DSO area — the confusion `03_cmsm_hunt.md`
  flagged. `fccniagara.on.ca` and `willowbridge.ca` are different bodies.

### Family Counselling Centre Niagara — published sliding-scale counselling fee subsidy
- **What it is:** a **published, numeric** fee-subsidy schedule for counselling — rare; most
  agencies say "sliding scale" and publish nothing.
- **Disability hook:** ⚠ **NONE stated.** This is an **income** test, not a disability test. Under
  the brief's scope rule it is *routing knowledge, not a row* **on its own** — I record it because
  it attaches to a body that IS in scope (the APSW agency) and because a caregiver referred for
  counselling needs the number.
- **Cost / value (quoted):** rates of **$25 / $50 / $75 per hour** banded by *"Combined Monthly Net
  Income"* × *"Number of People in the Family Unit"* — e.g. a family of 4 at $0–3,690/month net
  pays **$25/hr**; $0–5,360 pays $75/hr. **PAR program 12-week rate $200 if paid in full.**
  *"**The minimum fee is $25.00.**"*
- **Procedure (quoted):** *"Proof of income (paystub, T4, notice of assessement, **OW letter**)…
  child support and day care expenses may be deducted from net income… **The fee may be reduced
  where housing costs and utilities exceed 30% of net income**… **Clients must pay at each
  session.**"*
- ⚠ **STALENESS, first-party and explicit:** *"**Fee Schedule effective March 4, 2019** — Based on
  **2016** Low Income measure thresholds."* The page's own machine stamp is **2023-10-26**. **The
  dollar bands are seven years out of date on their own stated basis.** Publish the mechanism and
  the phone number; **do not publish these thresholds as current.** This is the "live-looking page"
  failure mode the brief says to aim at.
- **URLs:** `https://www.fccniagara.on.ca/fee-subsidy-schedule/` — **LOADED-OK** (200, 17,530 B)
- **Confidence:** **HIGH that the page says this; LOW that the numbers are current** — and those
  are different claims.
- **Already carried?** 0 hits.

