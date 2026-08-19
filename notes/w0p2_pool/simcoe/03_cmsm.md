# FINDER 03 — CMSM MODALITY (simcoe.ca) — County of Simcoe
W0 Part 2 retro-completeness sweep · 2026-08-19
STATUS: COMPLETE. 40 structured records in `03_cmsm_extract.md`; hunt record in `03_cmsm_hunt.md`; 13 corrections appended to `00_corrections.md`.
SUB-AGENTS: 0 — both declared sub-agents were REFUSED by the concurrency limiter (pool saturated by sibling finders). All three lanes worked solo; the council-staff-report lane is consequently unworked. See §R and the hunt record.
NOTHING APPENDED TO `notes/phone_ledger.md`: I placed no phone calls, so I hold no phone-only facts. Every figure below is from a published page. Three items are flagged as needing a call (County Clerk 705-726-9300 ext.1246 for the s.319 by-law; Orillia 705-325-1311; the domiciliary care per diem).

## ACCESS RECORD (measured, first)
- `https://www.simcoe.ca/` **301 → `https://simcoe.ca/`** (apex, no www). Follow redirects or you get an empty 301.
- **simcoe.ca is WORDPRESS** (wp-content, wp-json, Yoast sitemap). It was RELAUNCHED from a SharePoint site (`/Pages/default.aspx`, `/Social-Housing`, `/OntarioWorks` all now 404). Per the brief's rule, those 404s mean "URL moved", not "program ended". **Our carried URLs already use the new WordPress paths — no stale-URL correction needed.**
- `curl -sL --compressed -A "<Chrome UA>"` returns FULL HTML, ~140–190 KB per page. No proxy needed, no browser needed, zero WebSearch spend.
- **`--compressed` is required.** Without it some pages (e.g. `/residents/housing/affordable-housing-programs/`) return raw gzip that looks like a corrupted/binary page. This is a silent-failure trap: it reads as "blocked" when it is merely undecoded.
- `robots.txt` is bot-challenged (an Imperva/Incapsula "One moment, please…" interstitial with a JS reload). **`sitemap.xml` is NOT challenged** — go straight to the sitemaps.
- Sitemap index → `page-sitemap.xml` **466 pages**, `post-sitemap.xml` **667 posts**, `projects-sitemap.xml` 29, **`rgi_properties-sitemap.xml` 85** (a custom post type — the RGI property listings), `simcoe_archives`, `ajde_events`, `subscriber`, `category`.
- Tabbed panels (e.g. Access to Housing's RGI / Affordable / Rent Supplement / COHB / Barrier-Free tabs) are **fully present in the raw HTML** — the curl-raw method reads them without clicking. This is the accordion trap handled.

---

# FINDINGS

## A. ONTARIO WORKS — THE DISCRETIONARY / MANDATORY BENEFIT MENU
**We carry `prog_simcoe_discretionary_benefits` as ONE row. Here is what is actually inside it.**

### A1. The governing eligibility sentence — Simcoe's door is CLOSED, like Toronto's
- **Quoted prose:** "People in receipt of Ontario Works or Ontario Disability Support assistance may be eligible for other **discretionary** benefits such as: Dental care for adults · Vision care for adults · Dentures · Prosthetic devices · Other items required for health related reasons"
- **Reading:** the DISCRETIONARY menu is gated to OW/ODSP recipients — the same closed door the Toronto finder established. **Prosthetic devices** and "other items required for health related reasons" are the disability-load-bearing items.
- **URL:** https://simcoe.ca/residents/ontario-works/benefits/ — LOADED-OK
- **CRITICAL COMPLEMENT — the door is NOT closed to everyone (see A2).** Simcoe runs a *separate, named* programme for non-recipients that Toronto did not have in the same shape. This is the single most important structural fact in this modality: a Simcoe caregiver who is low-income but NOT on OW/ODSP still has a route, and we currently do not carry it.

### A2. Assistance for Residents who are not on Social Assistance — **NEW, and it re-opens the closed door**
- **What it is:** County-funded help with health-related items for low-income residents who are NOT on social assistance.
- **Quoted prose:** "Assistance is available to help low income and non social assistance recipients with expenses for the following health related items: **Eyeglasses · Dentures · Emergency Dental**. Eligibility for this program is based on the person's assets, income and shelter costs as well as the cost of the requested item(s). **Individuals who have these items covered through other benefit plans or agencies do not qualify for this program.**"
- **Who runs it:** County of Simcoe, Ontario Works (CMSM, upper tier).
- **Catchment:** County of Simcoe service area (incl. Barrie and Orillia).
- **Route / contact:** Ontario Works, 705-722-3132.
- **URL:** https://simcoe.ca/residents/ontario-works/programs/ — LOADED-OK
- **New?** YES — not in the inventory. **Disability hook is indirect** (no disability eligibility clause; it is an income-tested health-item fund). Flagged NEEDS-VERIFICATION rather than SHIP for that reason: by the strict rule ("income-based programs WITH a disability hook"), dentures/eyeglasses/emergency dental for non-recipients has no stated disability clause. Its real value is as **routing knowledge that corrects a wrong answer** — it is the answer to "I'm not on ODSP, is there anything?" Recommend DEPTH on the existing discretionary row rather than a standalone row.

### A3. Mandatory benefits menu (enumerated) — DEPTH on the carried row
- **Quoted prose:** "People in receipt of Ontario Works Assistance may be eligible for other mandatory benefits such as: Vision care for dependent children · **Travel and Transportation for medical appointments** · **Assistance with diabetic supplies** · **Assistance with surgical supplies** · **Guide Dog Benefit** · Transition Child Benefit · Advance Child Care Benefit"
- **Guide Dog Benefit is named explicitly** — matches the Toronto pattern the brief flagged.
- **URL:** https://simcoe.ca/residents/ontario-works/benefits/ — LOADED-OK

### A4. Extended Health Benefits (on leaving OW) — **NEW, strong disability hook, itemised**
- **What it is:** continued health coverage for people who lose OW eligibility because their income rose but who still carry high drug/health costs.
- **Quoted prose:** "People who have high prescription drug or other health-related costs and who are no longer eligible for assistance due to the amount of their income may be eligible to receive Extended Health Benefits. People are required to continue to meet the prescribed asset limits to be eligible and **must have been in receipt of Ontario Works assistance in the month immediately before the month in which they became ineligible.**"
- **What it covers (verbatim list):** "prescription drug coverage · vision care for dependent children · diabetic supplies, surgical supplies and dressings · **medical transportation costs over $15 per month per benefit unit** · **consumer contribution for an assistive device and eligibility assessment under the Assistive Devices Program (ADP)** · **batteries and necessary repairs for mobility devices** · routine eye examinations once in every 24-month period"
- **Disability hook:** the ADP consumer-contribution item and the mobility-device battery/repair item are explicitly disability-equipment benefits. **This is a genuine, high-value, currently-unmodelled interaction with ADP** — ADP requires a 25% consumer contribution and this benefit pays it.
- **Also stated:** "People with high prescription drug costs will be advised to apply to the Trillium Drug Benefit Program."
- **URL:** https://simcoe.ca/residents/ontario-works/benefits/ — LOADED-OK
- **New?** YES. **SHIP candidate** (as a row or as a strong DEPTH addition + a program_interaction to ADP).

### A5. Person-Centred Supports — NEW
- **Quoted prose:** "People in receipt of Ontario Works assistance work closely with their caseworker to address support needs and create an action plan based on individual goals. To help support these goals, additional assistance could be issued using person-centered supports. Person-Centered Supports can be considered under the following five pillars: **Crisis & Safety · Health · Community Supports · Life Skills · Employment**"
- No dollar figures published. Discretionary, caseworker-issued. NEEDS-VERIFICATION / DEPTH.
- **URL:** https://simcoe.ca/residents/ontario-works/benefits/ — LOADED-OK

### A6. Special Diet Allowance + Pregnancy/Breast-feeding Nutritional Allowance — DEPTH
- **Quoted prose:** "A Special Diet Allowance which provides additional assistance with the cost of a special diet that is **required due to an approved medical condition**." · "Pregnant or breast-feeding women are eligible for a Pregnancy/Breast-feeding Nutritional Allowance…"
- Also: "Each member of the family who is 65 years of age or older is eligible to receive the **Advanced Age Allowance of $44 per month**." (65+ → OUT of scope, recorded for completeness.)
- **URL:** https://simcoe.ca/residents/ontario-works/financial-assistance/ — LOADED-OK

### A7. Temporary Care Assistance — NEW, with figures
- **Quoted prose:** "Temporary Care Assistance refers to assistance that is available to an adult who is caring for a child who is not their natural or adopted child and they are not receiving money to provide for the child's basic needs from another agency such as the Children's Aid Society. **The income and assets of the adult applying for Temporary Care Assistance is not taken into consideration** when determining eligibility. The maximum amount of assistance that may be issued for a child in temporary care is **$274 for the first child and $224 for each additional child**. The maximum amount of assets a child in temporary care can have is **$500 per child**."
- **Why it matters for us:** this is the kinship-care route — a grandparent or aunt raising a disabled child who is not their own, income-tested on the CHILD not the carer. Directly relevant to caregivers.
- **URL:** https://simcoe.ca/residents/ontario-works/financial-assistance/ — LOADED-OK

### A8. Funerals and Burials — NEW
- **Quoted prose:** "Assistance may be available to assist with the costs associated with the funeral and burial of **social assistance recipients and low income individuals**. In order to assist with these costs **the person requesting the assistance must make the request prior to the funeral taking place.**"
- The "before the funeral" rule is the operational trap worth carrying.
- **URL:** https://simcoe.ca/residents/ontario-works/programs/ — LOADED-OK

### A9. OW rates and asset levels as published (currency evidence for the whole cluster)
- Single person **$733/mo**; recipient+spouse $1,136; recipient+spouse+1 child $1,191; recipient+2 children (no spouse) $1,057; recipient+spouse+3 children $1,309.
- Asset limits: single **$10,000**; couple $15,000; couple+1 child $15,500; single+1 child $10,500; +$500 per additional child.
- **URL:** https://simcoe.ca/residents/ontario-works/rates/ — LOADED-OK
- Consistent with the frozen-rates standing fact. **CONFIRMATION, not correction.**

---

## B. `housing_stability_fund` — **OPEN CELL, NOW FILLED.** Housing Retention Fund (HRF)
- **What it is:** the County's emergency rent/utility-arrears and move-in fund, funded by the provincial Homelessness Prevention Program.
- **Who runs it:** County of Simcoe (CMSM), delivered through Ontario Works caseworkers.
- **Catchment (source's words):** "eligible residents of Simcoe County" · "Must be a current resident of Simcoe County."
- **Disability hook (quoted):** "This program may be available to **recipients of social assistance**, as well as individuals and families with low-income (non-social application)." AND the ODSP-specific rule: "**First Month's Rent (FMR) – issued only to ODSP recipients receiving basic needs.**"
  - **That FMR clause is an explicit, ODSP-only benefit stream.** It is the strongest single disability hook in this modality and it is exactly the "ODSP auto-qualification" the brief asked me to find.
  - Cross-confirmed on the OW page: "Individuals in receipt of Ontario Works, **Ontario Disability Support (ODSP)**, or Individuals or families that are low-income and not in receipt of Social Assistance can apply."
- **Value (quoted):** "Singles or couples may be eligible for up to **$1,500** within a **24-month period**" · "Families may be eligible for up to **$3,500** within a **24-month period**"
- **Covers:** First Month's Rent (ODSP only) · Last Month's Rent · Rental **or mortgage** arrears · Utility arrears · Moving and/or storage costs.
- **Operational rules (quoted, all load-bearing):**
  - "HRF does not reimburse expenses already paid."
  - Utility arrears: "A **disconnection notice** in the applicant's name is required" AND "An application to **LEAP** must be submitted (Low-income Energy Assistance Program | Ontario Energy Board)" — a mandatory prerequisite to another programme.
  - Rental arrears: "An **N4 notice** is required."
  - "Utilities/rental arrears assistance is only issued **once per address**."
  - "Total housing costs must be sustainable compared to monthly income."
  - "Storage expenses may be issued for applicants that are unhoused or in temporary accommodations"
  - "**Funds are issued directly to third parties** (e.g., landlord, moving company)."
  - "If you wish to have a third party complete the application on your behalf, **consent is required**." ← the caregiver-acting-for-someone rule.
- **How to apply:** "Call **705-722-3132 ext. 1833** to complete an application over the phone." Phone-only intake; a caseworker calls back to determine eligibility. Non-social-assistance applicants must supply additional documentation after the phone application.
- **URLs:** https://simcoe.ca/residents/housing/housing-retention-program/ — LOADED-OK · https://simcoe.ca/residents/ontario-works/programs/ — LOADED-OK (independent second source, satisfies test 1) · https://simcoe.ca/residents/housing/affordable-housing-programs/ — LOADED-OK (third mention)
- **Currency evidence:** listed as a live programme on three current County pages; the LEAP prerequisite and the N4/disconnection-notice rules are operational detail that only a running programme publishes.
- **Confidence:** HIGH.
- **New?** YES. **SHIP.** Fills `housing_stability_fund`.

---

## C. `cohb_local_admin` — Canada-Ontario Housing Benefit: **CLOSED in Simcoe**
- **Quoted prose:** "The Canada-Ontario Housing Benefit (COHB) is a funding program administered by the Province of Ontario that started on April 1, 2020. The program started its fifth year in October 2024. **The County of Simcoe's current COHB allocation for Year 5 has been fully allocated and the program is currently closed to new applications.**"
- **For existing recipients:** "please call the Ontario's Ministry of Finance… **1-888-544-5101** · **1 800 263-7776 (TTY)**"
- **URL:** https://simcoe.ca/residents/housing/access-to-housing/ (COHB tab) — LOADED-OK
- **Confidence:** HIGH. **This is the Toronto-pattern check the brief demanded, and it came back NEGATIVE-but-important:** the programme exists but the local door is shut. Answering "apply for COHB" to a Simcoe caregiver today would be wrong.
- **Disposition:** SHIP as an ABSENCE/status fact attached to the COHB row — a caregiver must not be sent to a closed intake.

## D. `rgi_housing_registry` — Access to Housing + the **Barrier-Free unit stream**
- **Registry:** the County of Simcoe "maintains waitlists for rent-geared-to-income housing owned or delivery by the **Simcoe County Housing Corporation**, and non-profit or co-operative providers."
- **Eligibility (quoted):** "at least one member in your household must be **16 years or older**. You must be a Canadian Citizen, Landed Immigrant or have Refugee Claimant Status. You must not owe arrears to any social housing provider or have misrepresented your household income. If you own a house, you must agree to sell it within six months of being housed. **You may not have assets worth more than $50,000.**"
- **Stock:** "The Simcoe County Housing Corporation currently owns and operates **1,292 RGI units, and 360 affordable units**, countywide, and maintains a **Centralized Waitlist** for RGI assistance."
- **THE DISABILITY STREAM (quoted) — NEW:** "**Barrier-Free Units** — The County of Simcoe offers **modified or Barrier-Free (BF) units, which are identified on housing applications.** All new County-owned affordable housing builds include barrier-free units." · "**If you or someone you are assisting requires a modified or barrier-free unit, please contact Simcoe County Housing Corporation at 705-725-7215, then press 3.**"
  - Note the phrasing "**or someone you are assisting**" — the page explicitly addresses the caregiver. Worth carrying verbatim.
- **Indigenous stream (quoted):** "A secondary program for households with Indigenous status is available; to apply, please use this application."
- **Route:** online application (link on page); a separate form to update housing choices on an active application.
- **URL:** https://simcoe.ca/residents/housing/access-to-housing/ — LOADED-OK
- **Confidence:** HIGH. **New?** The RGI row is carried; **the Barrier-Free / modified-unit stream and the 705-725-7215 press-3 route are NEW** → DEPTH/correction on `prog` RGI row.

## E. Rent Supplement Program — NEW, but **currently closed**
- **Quoted:** "The County's Rent Supplement Program is a rent subsidy **paid directly to the landlord** on behalf of the tenant. Rent subsidies vary in amount depending on tenant income source, and are currently **5-years in duration**." Eligibility: "must be on (or eligible to be on) the Social Housing Waiting List; income cannot exceed 'Household Income Limits' as established by the Ministry of Municipal Affairs and Housing; cannot be related to the owner/landlord/managing agent."
- **Not eligible (quoted):** "rooms for rent, hostels, **group home/congregate living arrangements**, long term care and retirement homes" ← **a disability-relevant EXCLUSION**: group-home residents cannot use it.
- **Status (quoted):** "Please note, funding is limited and that this program is not always open to new applications. **Applications are currently closed.**"
- **URL:** https://simcoe.ca/residents/housing/access-to-housing/ (Rent Supplement tab) — LOADED-OK
- **Confidence:** HIGH. NEEDS-VERIFICATION on whether to carry a closed programme; the group-home exclusion is the shippable fact.

## F. Housing Resource Centres — **a NEW delivery agent surfaces**
- **Quoted:** "Housing Resource Centres are located throughout Simcoe County and can provide the following assistance: Resources to assist with securing and maintaining housing · Weekly housing list of available rentals · Landlord/tenant mediation · Referrals to community services · **Referrals to the Redwood Furniture Bank**"
- **Empower Simcoe** — Barrie, Orillia, Collingwood, and Midland — **(705) 739-0485** ← we carry Empower Simcoe, but **not this Housing Resource Centre function or this phone**. → CORRECTION/DEPTH.
- **CONTACT Community Services** — Alliston, Bradford, and South Simcoe area — **(705) 435-4900** ← **NOT IN OUR INVENTORY. NEW ORGANISATION.**
- **Redwood Furniture Bank** — named as a referral destination. NEW, needs its own check.
- **URL:** https://simcoe.ca/residents/housing/access-to-housing/ — LOADED-OK

## G. `home_accessibility_repair` — Ontario Renovates **CONFIRMED RUNNING** (contrast Toronto)
- **Quoted:** "The Ontario Renovates Program includes funding for urgent repairs, renovations, and **accessibility modifications** for low to moderate income homeowners. Funding of up to **$15,000 per unit** is available. **Accessibility modifications are particularly beneficial for seniors to allow them to 'age in place' and persons with disabilities who require unit modifications.**"
- **Intake status (quoted):** "Application intake for urgent home repairs and accessibility modifications is **year round**; however, as funding is limited, **applicants may be placed on a waitlist**. Applications are reviewed in the order they are received."
- **Contrast with Toronto:** Toronto's equivalent was discontinued c. March 2024 with a live-looking page. **Simcoe's is open, year-round, with a waitlist caveat.** Verified positively, not assumed.
- **URLs:** https://simcoe.ca/residents/housing/affordable-housing-programs/ — LOADED-OK · https://simcoe.ca/ontariorenovates (carried) — see hunt record
- **Confidence:** HIGH. → CORRECTION/DEPTH: confirm the $15,000 cap and the year-round-with-waitlist status are on our row.

## H. Other County housing programmes (context; disability hook weak → not proposed as rows)
- **Secondary Suites Program** — "funding of up to **$50,000 per unit**", year-round intake, first-come first-served. "Maximum Market Rents and Maximum Tenant Income – **2025-26**" (currency evidence). No disability eligibility clause → OUT unless a clause appears in the application package.
- **Affordable Homeownership Program** — "10% down payment assistance in the form of a **20-year forgivable loan**"; "A percentage of available funding will be designated for applicants currently living in Social Housing or those who self-identify as Indigenous households". **Status (quoted): "There is currently a waiting list… we are not taking further applications at this time."** Contact 705 725-7215 x 1119, iah@simcoe.ca. No disability clause → OUT of scope as a row; useful as a closed-door fact.
- **URL:** https://simcoe.ca/residents/housing/affordable-housing-programs/ — LOADED-OK

---

## I. `residential_care_subsidy` — **Domiciliary Care Assistance. OPEN CELL FILLED (rate pending).**
- **What it is:** the County funds beds in privately-owned residential facilities for people who cannot live independently but do not qualify for long-term care.
- **Quoted prose:** "Domiciliary Care Facilities are privately owned residential facilities that provide shelter, food and supervision to **vulnerable seniors and persons with special needs**. The County of Simcoe **funds beds in approved Domiciliary Care facilities** within the County in order to cover the costs of **shelter and personal needs** for **low-income individuals who cannot live on their own but do not qualify for long term care**. **Contracted domiciliary care providers are located throughout Simcoe County.**"
- **Disability hook:** "persons with special needs" + "cannot live on their own but do not qualify for long term care" — this is the classic ODSP domiciliary-hostel population (mental health, developmental disability), and it is explicitly NOT age-gated to seniors.
- **Catchment:** "within the County" / "throughout Simcoe County".
- **Route:** via Ontario Works, 705-722-3132.
- **URL:** https://simcoe.ca/residents/ontario-works/programs/ — LOADED-OK
- **Confidence:** HIGH that the programme exists and is in scope; **the per-diem rate and the list of contracted facilities are NOT published on the public page** — see hunt record for the pursuit.
- **New?** YES. **SHIP.** Fills `residential_care_subsidy`.

## J. Emergency Shelters and crisis routes (via OW)
- **Quoted:** "Emergency shelters provide board, lodging and personal needs to homeless people on a short term and infrequent basis. **Persons in an emergency hostel may be eligible for money for basic needs, a drug card and other supports.**"
- **Women and Children's Crisis Centres** (County-published table with phones) — Green Haven Shelter, Orillia **705-325-0686** · My Friend's House, Collingwood **705-444-2586** · My Sister's Place, Alliston **705-435-9400** · Rosewood Shelter, Midland **705-526-4211** · Women and Children's Shelter, Barrie **705-728-2544**. Quoted framing: "safe havens that are available to women and their children who are fleeing from abusive situations. Persons in a Women and Children's Crisis Centre may be eligible for such things as money for personal needs, a drug card and other support services."
- **Disability hook:** none stated. VAW shelters — no disability eligibility prose → OUT-OF-SCOPE as rows under the inclusion rule; recorded because the "money for personal needs + drug card while in shelter" rule IS an OW benefit fact worth carrying.
- **URL:** https://simcoe.ca/residents/ontario-works/programs/ — LOADED-OK

---

## K. `cmsm_social_services_office` — **the physical offices, as published. NEW DETAIL.**
All Ontario Works offices share one phone: **705-722-3132**. Hours: "Monday to Friday, 8:30 am to 4:30 pm, excluding holidays".
| Office | Address | Fax | Email |
|---|---|---|---|
| Alliston | 39 Victoria Street East, Alliston | 705-434-3001 | allistonowoffice@simcoe.ca |
| Barrie | 136 Bayfield Street, 4th Floor, Barrie | 705-727-7928 | barrieowoffice@simcoe.ca |
| Bradford | 151 Simcoe Road, Unit 1, Bradford L3Z 4P7 (closed 12:00–1:00pm) | 905-778-1512 | bradfordowoffice@simcoe.ca |
| Collingwood | 485 Second St, Collingwood | 705-444-9219 | collingwoodowoffice@simcoe.ca |
| Orillia | 250 West Street N, Unit #6, Orillia | 705-329-2926 | orilliaowoffice@simcoe.ca |
| Midland | 9226 Highway 93, Unit 109, Midland | 705-527-5952 | midlandowoffice@simcoe.ca |
| Angus (sub-office) | 199 Mill Street, Angus — **by appointment only; document drop-off must have an appointment** | — | — |
- Mailing/repayment address: **County of Simcoe, Ontario Works, 1110 Highway 26, Midhurst, Ontario L9X 1N6**; repayments by EFT to **owpayments@simcoe.ca**.
- **URL:** https://simcoe.ca/residents/ontario-works/contact/ — LOADED-OK
- **New?** The office set is richer than what we carry (7 locations incl. an appointment-only sub-office). → CORRECTION/DEPTH on `loc_county_of_simcoe_social_community_services`.

## L. CT Link — Community Transportation — **NEW, explicit disability hook**
- **Quoted prose:** "CT Link is a partnership of trusted transportation providers, helping Simcoe County's vulnerable get the transportation they need. **CT Link transportation partner organizations help seniors and people with disabilities who live in Simcoe County to get transportation to non-urgent medical appointments, including dialysis, chemotherapy and regular check-ups.**"
- **Catchment:** "who live in Simcoe County".
- **Member agencies (quoted list):** **BANAC · CHATS · Community Reach · County of Simcoe · Helping Hands · Red Cross**
  - Community Reach is carried. **BANAC, CHATS, Helping Hands, Canadian Red Cross (Simcoe transportation) are NOT in our inventory.** CHATS is a York-based body whose catchment reaches Simcoe — in scope per the brief's "bodies serving it from outside it" rule.
- **Route:** ctlink.ca → "Request Transportation" → find a local provider.
- **Funding:** "supported by the County of Simcoe and funding from the **Ministry of Transportation's Community Transportation Grant Program**".
- **Contact:** Community Services Department, County of Simcoe, **705-722-3132 ext 1470**, CommunityServicesDepartment@simcoe.ca
- **URL:** https://simcoe.ca/residents/social-services/ltp/ — LOADED-OK
- **Confidence:** HIGH on existence and disability hook. Currency: the page also carries 2013/2014 survey links (stale content alongside live content) → verify ctlink.ca is live before shipping.
- **New?** YES. **SHIP candidate** — a countywide medical-transportation route we do not carry, distinct from LINX PLUS+.

---
(continues — see sections below as the sweep proceeds)

---

## M. CHILD CARE — the special-needs door into fee subsidy
### M1. Child Care Fee Subsidy — a disability route that bypasses the work/school test — **NEW**
- **Quoted eligibility prose:** "In order to apply, Parents/Guardians must be: working · attending school · fulfilling a participation agreement with Ontario Works or **in need of developmental programming for a child with special needs** · in receipt of Ontario Works Temporary Care Assistance · Children's Aid Society Referrals"
- **Why this matters:** every other route requires the parent to be working or in school. The special-needs route does not. **A parent who left work to care for a disabled child still qualifies.** There is a dedicated form for it — "Recognized Need for Child Care Fee Subsidy – **Early Intervention**" (alongside Medical Professional, SMFC and Dnaagdawenmag Biinoojiiyag variants).
- **Assessment:** "Eligibility for Child Care Fee Subsidy is determined by a standard assessment **based on income only**." A subsidy estimator is published (needs Line 236 of the federal Notice of Assessment). An appeal form is published.
- **Current status (quoted):** "**Fee Subsidy Waitlist Opening Soon** — The County of Simcoe will soon be opening a **limited number** of fee subsidy applications for families who meet specific eligibility criteria… a member of our team will be reaching out to applicants on the waiting list directly." Also: "If we are in a waitlist situation, your application will be placed on a first come, first served waiting list with a **priority ranking based on income level**."
- **Route:** OLAF (On Line Application for Fee Subsidy), or call **705-722-3132 or 905-729-4514 and press 2**. Childcare arrangement must be in place before the assessment appointment.
- **Contact:** Sharon Barnes, Program Supervisor, **705-722-3132 ext. 1144**, sharon.barnes@simcoe.ca
- **URL:** https://simcoe.ca/childcare/ — LOADED-OK
- **Currency evidence:** "Early Learning and Child Care Service System Plan **2025 – 2029**"; "County of Simcoe Cost Based Funding Guidelines (**June-2026**)"; "2026 County of Simcoe Local Priorities Guidelines (June)".
- **Confidence:** HIGH. **SHIP.**

### M2. Special Needs Resourcing Collaborative (SNRC) — **NEW**
- **Quoted:** "Together, in partnership with ELCC programs across Simcoe County, the **Special Needs Resourcing Collaborative (SNRC)** foster inclusive environments, promote safe participation and ensure equitable access to programming for all children… **SNRC Consists of Resource Consultants, Speech & Language Therapists, and Occupational Therapists.**"
- **Who delivers resource consultation:** **CLH Developmental Support Services**, named on the Early Intervention contacts table as the provider of "Simcoe County Resource Consultation Services", 1-888-399-8394. That answers the brief's question directly.
- **URL:** https://simcoe.ca/childcare/ — LOADED-OK · https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK
- **Confidence:** HIGH. **SHIP.**

### M3. Early Intervention — the County's own service→agency routing map
The contacts table is the County's routing map for children's disability services. Three providers on it are **absent from our inventory**:
- **Kerry's Place Autism Services** — Autism Consultation — **705-713-6808 ext. 350** — NEW
- **Children's Therapy Services, Orillia Soldiers' Memorial Hospital (OSMH)** — Physiotherapy, OT, Psychological Assessment, Social Work — **705-325-2201 ext. 6753** (also listed as 705-558-2260) — NEW. **We carry RVH's Barrie-side equivalent but not OSMH's Orillia-side one — a real geographic hole.**
- **Centre for Behaviour Health Sciences, Mackenzie Health** — Behaviour Management — **705-728-9143** — NEW. Quoted: "care for individuals living in **York Region or Simcoe County** who have a **developmental disability with a significant cognitive delay, autism or are living with the effects of an acquired brain injury**… Behavioral intervention is provided to **children and adults**." Spans our full 0–65 range and covers ABI, which is thin for us.
- **Respite routing split (quoted):** Orillia/Midland/Collingwood/Alliston → **Catulpa, 705-733-3227 ext. 2282**; Barrie/Innisfil/Bradford/Angus → **Empower Simcoe, 705-726-9082 ext. 2259**.
- **System scope (quoted):** "support the early identification and treatment of infants and young children with special needs **up to six (6) years old**, or those who may be at risk of experiencing barriers to development, who live in Simcoe County." · "**Services are free** and funded through the County of Simcoe, Ministry of Education, Children's Treatment Network…"
- **URL:** https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK · .../services/ — LOADED-OK

---

## N. THE SENIORS-LABEL TRAP, PAID OFF: Adult Day Program is 18+
### N1. Adult Day Program — County of Simcoe — **NEW, SHIP**
- **Quoted eligibility, verbatim:** "Live at home and are having difficulty with daily living activities · Would benefit from a small group, social, recreational and supportive atmosphere · **Have a cognitive disability and are able to cope within a more generic programs** · **Require services related to physical disability, chronic illness or condition, diminished functional and/or physical impairment, communication disability and social isolation** · **18 years of age or older** · Have a valid health card · Do not pose a risk to self or others"
- **Also quoted:** "Adult day programs offer supervised programming in a community setting for adults, **including those with Dementia and physical disabilities**."
- **Caregiver framing (quoted):** the programme's stated goals are "to provide **daytime respite**, support and education for **families and caregivers**"; it allows families to "Take a break · Attend to their daily errands and their own physical and emotional needs · Keep working · Access caregiver support".
- **Cost:** **$26.50 + HST per person, per day**, lunch and afternoon snack included. Bathing/shower service available on a fee-for-service basis. Missed-day rule: 48 hours' notice or half the fee; no-shows pay full.
- **Sites:** Georgian Village, 101 Thompsons Road, Penetanguishene L9M 0V3 — **(705) 549-6277** — Mon–Fri 9am–4pm · 17 Allenwood Drive, Elmvale L0L 1P0 — **(705) 322-4786** — Mon–Thu 9am–3pm.
- **Route (quoted):** "**Ontario Health at Home manages the wait list and referral process for Adult Day Programs.**" **310-2222** (no area code) / toll-free **1-888-721-2222**.
- **Transportation** is the attendee's responsibility; the page names Red Cross Transportation **705-721-3313** and Community Reach Transportation **705-528-6999**.
- **Medication rule (quoted):** "Adult Day Program staff are only permitted to provide **medication reminders**… Program staff are **not able to hold, distribute or administer medication**." — an operational fact a family must know before enrolling.
- **URL:** https://simcoe.ca/residents/seniors/adult-day-programs/ — LOADED-OK
- **Confidence:** HIGH. **This is both a `respite_provider` and an `adapted_inclusive_recreation` entry, run by the CMSM itself, hiding under a `/residents/seniors/` URL.**

---

## O. PROPERTY TAX — `property_tax_relief_disability`
### O1. City of Barrie Property Tax Deferral — **CELL FILLED. SHIP.**
- **Quoted:** "The Property Tax Deferral Program is available to any property owner aged 65 or older **and/or any individual who is currently receiving benefits under the Ontario Disability Support Program**. All property taxes must be paid up to date in order to apply for the program."
- **Mechanism (quoted):** "Eligible property owners will have their property taxes '**frozen**' at their base year amount (the year prior to the application.)… The tax deferrals are **interest free**, however, the total deferral amount must be **re-paid in full when the property is sold**."
- **Deadline (quoted):** "A new application must be completed **each year by August 31** to confirm continued eligibility."
- **Contact:** Service Barrie, ServiceBarrie@barrie.ca, **705-726-4242**.
- **URL:** https://www.barrie.ca/services-payments/permits-licences-applications/property-tax-deferral-application — LOADED-OK
- **Currency evidence:** "Updated: February 12, 2026"; a same-dated live site alert ("State of Emergency to Address Encampments") confirms active maintenance.
- **Confidence:** HIGH. The textbook Municipal Act s.319 ODSP clause the brief predicted, in the service area's largest municipality.

### O2. County of Simcoe s.319 — **NOT FOUND, and NOT declared absent**
The County's by-law index lists only Development Charges (6930), Procurement (7147-25) and Fees and Charges (7176-26) under Finance. But that page is self-described as "**commonly requested**" by-laws — absence there proves nothing. WP REST API returned **0 results** for "deferral" and "tax relief" across all 466 pages and 667 posts. The page also states some services "are provided by your **local municipality** rather than the County of Simcoe as the upper-tier government", so relief may run municipality-by-municipality. **Next step is the Clerk's Department, 705-726-9300 ext. 1246 / Clerks@Simcoe.ca — not another fetch.**

### O3. City of Orillia s.319 — **UNRESOLVED**
Orillia's property-taxes page mentions only a charity rebate and tax sales. But its **site search is JavaScript-rendered and returns an empty shell**, its **sitemap carries only 183 URLs**, and its pre-relaunch `.aspx` URLs 404. Per the brief's rule, a fetch-only "not found" is not a verified absence — and s.319 is a statutory obligation on single-tier municipalities. **Needs a browser or a call to 705-325-1311.** Logged honestly rather than guessed.

### O4. Barrie items checked and dispositioned
- **Low-Income Water/Wastewater Relief** — income-tested only, **no disability clause** → routing knowledge, not a row. Value: ≤40% of the bill, max **$60 per billing cycle**, six bills, annual re-application; income table 1 person $31,264 → 7 persons $82,739 (+$8,424 each additional). Council-approved May 2021. Its FAQ redirects home-dialysis users to the **Ontario Renal Network** grant for added electricity and water costs — **worth checking against Layer 1 separately.**
- **"Disabled Parking Authorization"** — **a title-level trap.** It is a **property-owner/business** consent form letting by-law officers enforce on private property ("I, the undersigned, owner/authorized agent of the property known as (Business name)"). It is NOT a resident permit. Individual permits come from ServiceOntario, as the County's own resources page confirms. Recorded so no later sweep files it as an `accessible_parking_municipal` row.

---

## P. VERIFIED ABSENCE — `homemaking_support` is not a County programme
Method (three legs, not fetch-only):
1. WordPress REST API `search=homemaking` returned **0 results on both `/wp/v2/pages` and `/wp/v2/posts`**. The API matches **full body text** across all 466 pages and 667 posts — this is a whole-site body sweep, not a title check.
2. The County's Social & Community Services page **enumerates its departments exhaustively**: "Social Housing · Children's Services · Homelessness Services · Ontario Works · Local Immigration Partnership". Homemaking is not among them.
3. The only homemaking-like content anywhere on the site is **Home For Life**, a volunteer programme on an undated age-friendly link list ("friendly visiting, dog walking, shopping assistance, **meal preparation**, lawn care, and driving to appointments") — no eligibility prose, no contact, no currency evidence.
**Conclusion: homemaking in Simcoe routes through Ontario Health atHome, a provincial delivery agent, not the CMSM. Disposition the cell as "not a municipal programme in this area" rather than leaving it open.**

---

## Q. Items checked and ruled OUT of scope
- **Community Paramedicine** — eligibility is chronic illness ("chronic **CHF, COPD and/or Diabetes**"), not disability; no disability eligibility prose. Free, countywide, 705-726-9300 ext. 1579, commparamedicine@simcoe.ca. Two facts worth keeping as routing knowledge: Wellness Clinics run "in **homeless shelters and social housing buildings** throughout the County… collaborating with the **Canadian Mental Health Association (CMHA)**", and the Paramedic Referral Program has a formal **211 Ontario partnership**.
- **Social and Community Investment Fund (SCIF)** — organisation-facing grants (Micro-Grants $5,000–$20,000 opening **February 23, 2026**; Standard Grants $20,001–$100,000 **currently closed**). **No recipient list is published** — it goes to County Council for approval, so it lives in council reports (unworked). The brief's hope that the funded-agency list would act as a programme index is unreached, not refuted.
- **Secondary Suites Program** ($50,000/unit) and **Affordable Homeownership Program** (10% down, 20-year forgivable loan, **waitlist closed**, 705 725-7215 x 1119, iah@simcoe.ca) — no disability eligibility clause.
- **Emergency shelters and VAW crisis centres** — no disability eligibility prose; carried as routing knowledge only. The genuinely shippable OW fact from the same page: "**Persons in an emergency hostel may be eligible for money for basic needs, a drug card and other supports.**"

---

## R. WHAT I DID NOT REACH — see the hunt record for the full list
The sub-agent pool was saturated by sibling finders and **both of my declared sub-agents were refused**, so I worked all three lanes solo. The largest remaining hole is the **council and committee staff reports** lane — which is exactly where the OW discretionary item-level caps, the domiciliary care per diem, the HPP allocation and the SCIF recipient list actually live. Also unreached: the County's own housing **directives / policies / information-bulletins** PDFs, the **85 `rgi_properties` pages**, and the 16 member municipalities' tax by-laws. **I did not find the Central-vs-NSM Ontario Health atHome split stated anywhere on simcoe.ca** — the County references only NSM.
