# FINDER 03 — CMSM LAYER (Region of Peel) — CANDIDATES

Modality: sweep of peelregion.ca as Consolidated Municipal Service Manager, driven off a COMPLETE
sitemap enumeration (3,349 URLs, live 2026-08-19) plus the A–Z services index, plus the PDFs those
pages link to. See `03_cmsm_hunt.md` for the hunt record and verified absences.

---

### Peel Inclusion Resource Services (PIRS)
- **What it is:** Peel Region's special-needs resourcing service — free resource consultants who help a child who needs extra support take part fully in licensed child care.
- **Who runs it:** Peel Region (Children's Services), CMSM / Child Care Service System Manager tier. Delivered in-house under the Peel Region name; the page names no contracted agency.
- **Catchment:** "children 12 years and younger who attend licensed child care in Peel"
- **Disability hook:** "Peel Inclusion Resource Services (PIRS) is a free service that helps children who need extra support to participate fully in licensed child care." · "PIRS is available to children 12 years and younger who attend licensed child care in Peel."
- **Ages:** 12 years and younger
- **Cost / value:** Free
- **How to apply:** Online referral/consent form; "A resource consultant will contact you within 20 days."
- **URLs:** parent `http://peelregion.ca/a-z` — LOADED-OK · page `http://peelregion.ca/services/children-who-need-extra-support-child-care` — LOADED-OK · referral `https://regionofpeel.my.site.com/pirsconsent` — link extracted from the page, NOT independently loaded (Salesforce form)
- **Contact:** PIRS@peelregion.ca · InfoPeel 905-890-9432 (Brampton/Mississauga), 1-888-836-5550 (Caledon) — all from `/services/children-who-need-extra-support-child-care`
- **Currency evidence:** Listed as a live entry in the current A–Z services index and present in the 2026-08-19 sitemap; live Salesforce referral form on the current `regionofpeel.my.site.com` platform.
- **Confidence:** high — Region-operated, named eligibility prose, live intake route.
- **Modality + provenance:** A–Z index + sitemap `/services/` enumeration.
- **New?** YES — not in the Peel inventory. This is the `smartstart_or_child_access`-adjacent special-needs-resourcing gap; Toronto's equivalent ("Every Child Belongs") was the named comparator.

### Peel Region Respite Care (overnight respite beds)
- **What it is:** Scheduled overnight respite stays in Peel-run long-term care centres so a family caregiver gets a break.
- **Who runs it:** Peel Region — Long Term Care / Seniors Services (upper-tier, Region-operated).
- **Catchment:** "caregivers in the community"; beds located in Brampton and Caledon, Peel Region.
- **Disability hook:** "Respite care overnight stays give caregivers in the community a scheduled break so they can rest, recharge, and take care of themselves." Eligibility: adults who are "frail, living with dementia, a disability, chronic illness, or other conditions", "18 years or older with a valid Ontario health card."
- **Ages:** 18+ (NO upper age limit stated — in-scope for 18–65 care receivers, not a seniors-only program)
- **Cost / value:** "$82.04" per day for short-term respite; "Subsidized fees based on income may be available"; fees reviewed and updated annually.
- **How to apply:** Integrated Care Coordinator, 905-791-6905 ext. 7663 or seniorsservices@peelregion.ca. Minimum 7-day / maximum 2-week stay at Peel Manor (first stay capped at 2 nights for new clients); minimum 13-night stay at the Davis Centre. Davis Centre bed is reserved for clients attending in-person Adult Day Services.
- **URLs:** `http://peelregion.ca/services/respite-care` — LOADED-OK · `http://peelregion.ca/a-z` — LOADED-OK
- **Contact:** 905-791-6905 ext. 7663 · seniorsservices@peelregion.ca — from `/services/respite-care`. Sites: Seniors Health and Wellness Village at Peel Manor (Brampton), 8 beds; Davis Centre (Caledon), 1 bed.
- **Currency evidence:** A current published fee ($82.04/day) with a stated annual review; live A–Z entry.
- **Confidence:** high
- **Modality + provenance:** A–Z index.
- **New?** YES — fills the `respite_provider` coverage cell with a Region-operated respite bed, which no carried row covers.

### Peel Region Adult Day Services
- **What it is:** A supervised daytime program at all five Peel long-term care centres offering activities and social interaction, and the entry point that unlocks the Davis Centre respite bed.
- **Who runs it:** Peel Region — Long Term Care (upper-tier, Region-operated).
- **Catchment:** Five Peel Long Term Care centres — Peel Manor (Brampton), Tall Pines (Brampton), Davis Centre (Bolton/Caledon), Sheridan Villa (Mississauga), Malton Village (Mississauga).
- **Disability hook:** "Adult Day Services is for adults who are frail, living with dementia, have a disability, chronic illness, or other condition."
- **Ages:** "adults" — NO minimum or maximum age stated on the page. NOT seniors-restricted in its own prose (contrast the Thrive program below, which explicitly requires 65+).
- **Cost / value:** "$27.35 per day"; "Subsidies may be available upon application"; fees reviewed annually.
- **How to apply:** Referral through Ontario Health atHome — Mississauga Halton 310-2222 / 1-877-336-9090; Central West 310-2222 / 1-888-733-1177. A virtual program also runs.
- **URLs:** `http://peelregion.ca/services/adult-day-services` — LOADED-OK · `http://peelregion.ca/services/adult-day-services-virtual-program` (in sitemap + A–Z, not separately loaded) · `/health/seniors/adult-day-services/locations` — link extracted, not loaded
- **Contact:** Site coordinators, all from `/services/adult-day-services`: Bhawan Sandhu (Peel Manor) bhawanjot.sandhu@peelregion.ca 437-224-8759 · Mabel Oppong-Agyei (Tall Pines, Davis Centre) mabel.oppongagyei@peelregion.ca 437-236-5843 · Kelsey Schiller (Sheridan Villa, Malton Village) kelsey.schiller@peelregion.ca 437-224-8932 · Micaela Mennaman (virtual) micaela.mannaman@peelregion.ca 905-791-7800 ext. 1125
- **Currency evidence:** Current published per-diem ($27.35) with stated annual review; named staff with current 437- area-code numbers; live A–Z entry.
- **Confidence:** high on existence and terms; **medium on age scope** — the disability wording is explicit but the program sits inside Seniors Services, so a verifier should confirm whether an under-65 adult is in practice admitted.
- **Modality + provenance:** A–Z index.
- **New?** YES.

### Peel Region Bathing Assistance Program
- **What it is:** A booked one-hour personal-care appointment at a Region long-term care centre for people who cannot bathe safely at home.
- **Who runs it:** Peel Region — Long Term Care (Sheridan Villa).
- **Catchment:** Sheridan Villa, 2460 Truscott Dr., Mississauga (single site serving Peel).
- **Disability hook:** "Offers help to people that need assistance to bathe or who cannot safely use their bathroom at home." Eligibility: "Adults who are having trouble with at-home facilities are eligible" — the page names seniors, **people with disabilities**, and people recovering from illness, accident or surgery.
- **Ages:** "Adults" — no age cap stated.
- **Cost / value:** "$10.56 per one-hour appointment"; subsidies may be available; fees reviewed annually.
- **How to apply:** Call Kelsey Schiller at 437-224-8932; minimum 24 hours' notice. Client arranges own transportation.
- **URLs:** `http://peelregion.ca/services/bathing-assistance` — LOADED-OK · `http://peelregion.ca/a-z` — LOADED-OK
- **Contact:** 437-224-8932; Sheridan Villa, 2460 Truscott Dr., Mississauga — from `/services/bathing-assistance`
- **Currency evidence:** Current published fee ($10.56) with stated annual review; live A–Z entry.
- **Confidence:** high
- **Modality + provenance:** A–Z index.
- **New?** YES — this is the closest thing Peel Region operates to the `homemaking_support` cell (see the absence note in the hunt file: there is no Region homemaking or personal-support-at-home program).

### Funeral, burial and cremation financial help (Region of Peel)
- **What it is:** The municipal funeral/burial benefit — Peel pays basic funeral costs for a deceased resident whose estate cannot.
- **Who runs it:** Peel Region — Human Services, under the Ontario Works Act (CMSM tier).
- **Catchment:** "The deceased must have been a Peel resident at the time of death."
- **Disability hook:** NO-ELIGIBILITY-PROSE for disability specifically — this is an income/asset-tested Ontario Works Act benefit. Included because it is a named item in the OW discretionary/mandatory benefit family the carried "Peel Disability Additional Benefits" row is expected to cover, and it is routinely reached by ODSP and OW households. Flag for scope adjudication.
- **Ages:** Any age; for a deceased child, eligibility is assessed on "Parents' or guardians' eligibility".
- **Cost / value:** "The recommended maximum for funeral and burial/cremation is $2,250" (excluding tombstones; includes grave markers and cemetery perpetual-care charges). Two approved packages — Type A: no visitation or service; Type B: one visitation/service plus cremation or burial.
- **How to apply:** **Call BEFORE contacting a funeral home** — "We will not reimburse the cost of any funeral, burial, or cremation if a contract has already been signed or if it has already been paid for (in whole or in part)." 905-793-9200 Mon–Fri 8:30 a.m.–4:30 p.m.; after hours 905-791-7800.
- **URLs:** `http://peelregion.ca/services/funeral-arrangements-financial-help` — LOADED-OK · `http://peelregion.ca/a-z` — LOADED-OK
- **Contact:** 905-793-9200 · after-hours 905-791-7800 — from the page
- **Currency evidence:** Live A–Z entry; current published cap and current business hours.
- **Confidence:** high on the facts; medium on in-scope-ness (no disability hook).
- **Modality + provenance:** A–Z index.
- **New?** YES.

### Peel Infant-Parent Program (PIPP)
- **What it is:** A free infant mental-health / parent-child clinical service delivered inside EarlyON centres for parents of children under 3.
- **Who runs it:** **EveryMind Mental Health Services**, in partnership with Peel Region and EarlyON Child and Family Centres.
- **Catchment:** Peel Region (Brampton and Mississauga); delivered at 3 EarlyON locations.
- **Disability hook:** WEAK. The eligibility prose is caregiver-state, not disability: child under 3 AND caregiver is "Feeling sad, worried, or alone" OR "Finding it hard to know what your child needs" OR "Dealing with stressful life events". Peel's own EarlyON page frames PIPP as being for families with children under 3 experiencing "parental stress, relationship concerns, or **developmental questions**." No disability or developmental-delay eligibility prose. → likely OUT-OF-SCOPE as a row; valuable as routing knowledge and as the discovery path to EveryMind.
- **Ages:** under 3
- **Cost / value:** Free for Peel residents
- **How to apply:** Parents call intake 905-451-4655 or `https://wheretostart.ca/request-an-intake/`; providers email a referral package to info@wheretostart.ca or fax 905-696-0352.
- **URLs:** `https://wheretostart.ca/infant-toddler-services/` — LOADED-OK · `http://peelregion.ca/children-parenting/earlyon-child-family-centres` — LOADED-OK
- **Contact:** 905-451-4655 · info@wheretostart.ca · Clinical Supervisor mdisanto@everymind.ca, 647-209-9206 — from wheretostart.ca
- **Currency evidence:** Live intake portal with a working request-an-intake route; named current clinical supervisor.
- **Confidence:** high on existence; **low that it clears the disability-relevance bar.**
- **Modality + provenance:** followed out of the Peel EarlyON page.
- **New?** YES.

### EveryMind Mental Health Services (and wheretostart.ca)
- **What it is:** Peel's lead child and youth mental-health agency; operates the `wheretostart.ca` intake portal that is the single front door for infant/child/youth mental health services in Peel.
- **Who runs it:** EveryMind Mental Health Services (community agency; formerly Peel Children's Centre). Partner of Peel Region on PIPP.
- **Catchment:** Peel Region — Brampton, Mississauga, Caledon.
- **Disability hook:** NO-ELIGIBILITY-PROSE captured at this depth. Mental health is in-population but I did not load an eligibility page stating a disability criterion. Needs a verification pass on the agency's own service pages before shipping as an organisation row.
- **Ages:** infant through youth (PIPP is under 3; broader child/youth services referenced)
- **Cost / value:** PIPP free; other services not priced at this depth.
- **How to apply:** `https://wheretostart.ca/request-an-intake/` or 905-451-4655
- **URLs:** `https://wheretostart.ca/infant-toddler-services/` — LOADED-OK · `https://wheretostart.ca/request-an-intake/` — link extracted, NOT loaded · everymind.ca — NOT loaded
- **Contact:** 905-451-4655 · info@wheretostart.ca · fax 905-696-0352 — from wheretostart.ca; mdisanto@everymind.ca 647-209-9206
- **Currency evidence:** Live intake portal; named current staff; listed as a current event provider on InfoPeel's SNIP calendar.
- **Confidence:** medium — existence and role are certain, the row-level eligibility detail is not yet gathered.
- **Modality + provenance:** followed out of Peel's EarlyON page; corroborated independently by the InfoPeel SNIP calendar, which lists EveryMind as a programming organisation.
- **New?** YES — not in the Peel inventory, and it is the obvious front door for child/youth mental health in Peel.

### Child Development Resource Connection Peel (CDRCP)
- **What it is:** The Peel agency that runs InfoPeel (the special-needs and community services directory + navigation service) AND operates EarlyON Child and Family Centres AND the child-care quality initiatives.
- **Who runs it:** CDRCP — a registered charity (Charitable Registration No. 88778 3215RR0001), contracted into Peel Region's early-years system.
- **Catchment:** Peel Region.
- **Disability hook:** InfoPeel/Service Pathways is described as "Free resources on specialized services for children, youth, and adults with special needs".
- **Ages:** EarlyON birth to 6; InfoPeel spans "children, youth, and adults".
- **Cost / value:** EarlyON free; InfoPeel free.
- **How to apply:** Walk-in / call InfoPeel 905-890-9432 (ext. 309 for Francophone services).
- **URLs:** `https://www.cdrcp.com/` — LOADED-OK · `https://infopeel.ca/snipcal/` — LOADED-OK · `https://infopeel.ca/special-needs-directory/` — link extracted, NOT loaded · `https://infopeel.ca/community-services-directory/` — link extracted, NOT loaded
- **Contact:** 905-890-9432 · contact@infopeel.ca · 75 Watline Avenue, Unit #103, Mississauga, ON L4Z 3E5 — address and phone from `https://infopeel.ca/snipcal/`
- **Currency evidence:** 2025 AGM report published; Strategic Plan 2024–2028 active; SNIP calendar carries currently-scheduled events. Peel Region's own PIRS page links to infopeel.ca, independently confirming the relationship.
- **Confidence:** high
- **Modality + provenance:** followed the outbound links on Peel's PIRS page (`/services/children-who-need-extra-support-child-care`).
- **New?** YES — and it is the operator behind Peel's EarlyON system, which is the `family_hub` / `community_info_211`-adjacent gap. Note the toll-free 1-888-836-5550 (Caledon) that Peel publishes for InfoPeel.

### InfoPeel — Special Needs Directory and SNIP Calendar
- **What it is:** A Peel-specific special-needs service directory and events calendar — the local counterpart to 211 for disability services.
- **Who runs it:** Community Information Partners Peel / CDRCP, operating as InfoPeel.
- **Catchment:** "Peel region… specifically serving Brampton, Mississauga, and Caledon."
- **Disability hook:** "Special Needs and Community Events Calendar"; the sibling directory is the "Special Needs Directory"; listed programming covers "ADHD strategies, behavior management, autism support, parenting workshops, and special services navigation."
- **Ages:** No explicit age restriction; listings reference young children, teens and adults.
- **Cost / value:** Free to use.
- **How to apply:** N/A — a directory. Staffed hours: "Monday, Wednesday, Friday: 8:30 am–5 pm. Tuesday & Thursday: 8:30 am–7.30pm".
- **URLs:** `https://infopeel.ca/snipcal/` — LOADED-OK · `https://infopeel.ca/special-needs-directory/` — extracted, NOT loaded · `https://infopeel.ca/` — referenced by Peel Region, NOT separately loaded
- **Contact:** contact@infopeel.ca · 905-890-9432 · 75 Watline Avenue, Unit #103, Mississauga, ON L4Z 3E5 — from the SNIP calendar page
- **Currency evidence:** The calendar carries currently-scheduled events from EveryMind, Kerry's Place Autism Services, Autism Ontario, CADDAC and Developmental Services Ontario.
- **Confidence:** high
- **Modality + provenance:** outbound link from Peel Region's PIRS page.
- **New?** YES.

### Infant and Child Development Services Peel (ICDS Peel)
- **What it is:** Peel's infant and child development service — developmental assessment and home-based support for young children with or at risk of developmental delay.
- **Who runs it:** Sponsored by **Trillium Health Partners** (Women's and Children's Health); funded by Ontario's Ministry of Children, Community and Social Services.
- **Catchment:** Peel Region.
- **Disability hook:** NOT CAPTURED at this depth — the landing page did not state eligibility prose. The organisation is a member of the Ontario Association for Infant and Child Development (oaicd.ca), whose programs serve children with or at risk of developmental delay, but I did not load a Peel page stating that in its own words. **Needs one more fetch of the ICDS Peel eligibility/referral page before shipping.**
- **Ages:** not stated on the page loaded (OAICD-model programs are typically 0–5)
- **Cost / value:** not stated on the page loaded
- **How to apply:** "How to Refer" section on icdspeel.ca (not loaded)
- **URLs:** `https://www.icdspeel.ca/` — LOADED-OK (landing page only) · `http://oaicd.ca/` — extracted, NOT loaded · child pages NOT loaded
- **Contact:** 905-568-3806 · TTY (through CDRCP) 905-890-8089 — from icdspeel.ca
- **Currency evidence:** WEAK — the site's copyright notice reads 2016. However Peel Region's *current* PIRS page (live in the 2026-08-19 sitemap) links to icdspeel.ca, which independently evidences that the Region still routes families there.
- **Confidence:** medium — existence and sponsor are solid and independently corroborated by Peel Region; the eligibility, ages, cost and currency are not.
- **Modality + provenance:** outbound link from Peel's PIRS page.
- **New?** YES.

### EarlyON Child and Family Centres (Peel) + EarlyON Resource Consultants
- **What it is:** Free drop-in early-years programs for families with children 0–6, with a developmental-support layer staffed by Resource Consultants.
- **Who runs it:** Peel Region as Service System Manager; centres operated by contracted agencies — **CDRCP is confirmed as one operator** ("EarlyON Child and Family Centres — Free early learning programs for parents and caregivers with children from birth to age 6 years", cdrcp.com). The full operator list is behind the registration system, not on peelregion.ca.
- **Catchment:** Peel Region.
- **Disability hook:** The Region's page names "Developmental support through EarlyON Resource Consultants" and "inclusive programming"; some locations offer French services and Indigenous-led programs. This is a developmental-support stream, not a disability eligibility test — **no eligibility prose gates it on disability.** Treat the Resource Consultant line as the disability-relevant element.
- **Ages:** "children 6 years and younger"; PIPP sub-stream under 3.
- **Cost / value:** Free.
- **How to apply:** Register and find locations at `https://childcare.earlyyears.peelregion.ca/cso/en-ca/services`.
- **URLs:** `http://peelregion.ca/children-parenting/earlyon-child-family-centres` — LOADED-OK · `http://peelregion.ca/children-parenting/earlyon-child-family-centres/guide-accessing-earlyon-programs` — in sitemap, NOT loaded · `https://childcare.earlyyears.peelregion.ca/cso/en-ca/services` — **JS-only registration system, NOT loaded — see BROWSER-NEEDED**
- **Contact:** **Resource Consultant: 905-795-3527, extension 3550** — from the Region's EarlyON page. Feedback form `https://web.apps.peelregion.ca/forms/s/Child-care-services-feedback-form`.
- **Currency evidence:** Live in the 2026-08-19 sitemap; live registration platform.
- **Confidence:** high on the service and the Resource Consultant contact; **low on the operator list** (not obtained — see BROWSER-NEEDED).
- **Modality + provenance:** sitemap `/children-parenting/` enumeration.
- **New?** YES — the brief flagged this as measured at ZERO coverage in Toronto. The dedicated Resource Consultant phone line is the single most actionable item here.

### Canada-Ontario Housing Benefit — Peel local administration
- **What it is:** A portable monthly housing allowance; Peel Region is the local administrator.
- **Who runs it:** Peel Region — Housing Services (CMSM), delivering a provincial/federal benefit.
- **Catchment:** "Be a current resident of Peel"
- **Disability hook:** NO-ELIGIBILITY-PROSE. **I specifically checked for a disability or special-priority stream and the page has none.** Recorded as the disposition for the `cohb_local_admin` coverage cell, not as a disability row.
- **Ages:** not stated
- **Cost / value:** "A monthly housing allowance for low-income households to assist with housing costs", set from household income, household size and "local Peel Region rental market rates". No figures published.
- **How to apply:** **YOU CANNOT.** "Residents cannot apply for this housing benefit directly. We're currently in the process of determining which clients will be referred for the benefit with a fair and unbiased process. If you are eligible for the benefit, we will contact you." Prerequisite: be on the centralized wait list (or meet its criteria) or live in community housing, and "Consent to being removed from the centralized wait list in Peel."
- **URLs:** `http://peelregion.ca/housing-social-support/financial-social-support/canada-ontario-housing-benefit` — LOADED-OK
- **Contact:** 905-453-1300 — from the page
- **Currency evidence:** The page states a currently-in-progress referral process (present tense, live page in the 2026-08-19 sitemap).
- **Confidence:** high
- **Modality + provenance:** sitemap `/housing-social-support/` enumeration.
- **New?** YES as a distinct fact. **The operationally important fact is the referral-only route and the wait-list-removal consent** — a caregiver told to "apply for COHB" in Peel will hit a wall.

### Keep housing and avoid eviction (Peel emergency housing financial help)
- **What it is:** One-time financial help with rent or utility arrears to prevent eviction, plus ongoing Housing Support Workers.
- **Who runs it:** Peel Region — Housing Services (CMSM).
- **Catchment:** Peel Region.
- **Disability hook:** NO-ELIGIBILITY-PROSE. Need-tested, not disability-tested. Relevant because the ODSP discretionary benefits page **routes housing-related requests here** (moving expenses, first/last month's rent, overdue rent) instead of through the ODSP discretionary form.
- **Ages:** not stated
- **Cost / value:** "one-time financial help if you're behind in your bills or facing eviction"; utilities means electricity and heating. No cap published. "Eligibility is determined based on need."
- **How to apply:** Via `/housing-social-support/help-housing`. **NOTE THE BREAK:** the help-housing page states "The housing screening tool is no longer available" and directs to an updated application process — while the ODSP discretionary benefits page still tells people to "complete the housing support screening tool". See corrections.
- **URLs:** `http://peelregion.ca/housing-social-support/financial-social-support/keep-housing-avoid-eviction` — LOADED-OK · `http://peelregion.ca/housing-social-support/help-housing` — LOADED-OK
- **Contact:** no direct number on the page (it defers to `/about/contact-us`); housing line 905-453-1300 from the sibling housing pages.
- **Currency evidence:** Live in the 2026-08-19 sitemap and current A–Z ("Help with housing").
- **Confidence:** high that this is the live program; **medium that it is the same thing as our carried "Peel Housing Stability" row** — see corrections.
- **Modality + provenance:** sitemap `/housing-social-support/financial-social-support/` enumeration.
- **New?** Probably NOT new — probably our carried "Peel Housing Stability" under its current name. Dispositioned as a CORRECTION.

### Service Peel counters — the CMSM social-services offices
- **What it is:** Peel Region's in-person service counters, where OW/housing/TransHelp business is done in person.
- **Who runs it:** Peel Region.
- **Catchment:** Peel Region.
- **Disability hook:** N/A — administrative locations, recorded to settle the `cmsm_social_services_office` coverage cell.
- **Ages:** N/A
- **Cost / value:** N/A
- **How to apply:** Walk in.
- **URLs:** `https://peelregion.ca/sites/default/files/2026-06/transhelp-passenger-guide.pdf` — LOADED-OK (HTTP 200, 527,281 bytes, 36 pages, extracted with pypdf) · `http://peelregion.ca/services/dental-care-ontario-seniors` — LOADED-OK (corroborates both addresses independently)
- **Contact / addresses:**
  - **Service Peel — 10 Peel Centre Dr., Brampton, Suite B** (Mon–Fri 8:30 a.m.–4:30 p.m.)
  - **Service Peel — 7120 Hurontario St., Mississauga** (Mon–Fri 8:30 a.m.–4:30 p.m.)
  - PAMA Museum and Art Gallery, 9 Wellington St. E, Brampton (TransHelp fare/voucher sales only)
  - Human Services mailing/FOI address: **10 Peel Centre Dr., Suite B, PO Box 2700, STN B, Brampton ON L6T 0E6** (from the ODSP Discretionary Benefit Request Form, V-10-700 2025/10)
  - TransHelp office: **3190 Mavis Rd, Mississauga, ON L5C 1T9**
  - Phones: general Human Services 905-791-7800 · OW/emergency assistance Brampton-Mississauga 905-793-9200, Caledon 1-800-327-5379 · Housing 905-453-1300 · TransHelp 905-791-1015 · Public Health 905-799-7700 / 1-888-919-7800
- **Currency evidence:** Two independent current sources (a 2026-06-dated PDF and a live A–Z-linked page) give the same two Service Peel addresses.
- **Confidence:** high
- **Modality + provenance:** PDF extraction + cross-check.
- **New?** YES as addresses — we carry "Region of Peel — Human Services" as an organisation but the coverage cell asks for actual office locations.

### Peel Public Health dental screening clinics (children)
- **What it is:** Free dental screening by a registered dental hygienist, plus preventive dental services, for children.
- **Who runs it:** Peel Public Health (Region tier).
- **Catchment:** Peel Region — clinics in Brampton and Mississauga.
- **Disability hook:** NO-ELIGIBILITY-PROSE for disability. Recorded to settle the `public_health_dental` coverage cell.
- **Ages:** "Children 17 years and younger."
- **Cost / value:** Free.
- **How to apply:** Call 905-799-7700 or 1-888-919-7800.
- **URLs:** `http://peelregion.ca/services/dental-screening-clinics` — LOADED-OK · `http://peelregion.ca/children-parenting/childrens-dental-health` and its 6 children — in sitemap, NOT individually loaded
- **Contact:** 905-799-7700 · 1-888-919-7800. Clinics: **Brampton East Dental Clinic, 10 Peel Centre Drive, Suite A, Suite 101, Brampton ON L6T 4B9**; **Fairview Clinic, 325 Central Parkway W., Unit 21, Mississauga**.
- **Currency evidence:** Live A–Z entry; the same Fairview address appears independently on the seniors dental page.
- **Confidence:** high
- **Modality + provenance:** A–Z index.
- **New?** YES. **Pairs with a verified absence: Peel Public Health provides NO dental program for adults 18–64** — see the hunt file. Peel's only adult dental page is the Ontario Seniors Dental Care Program (65+, net income ≤$25,480 single / ≤$42,290 couple). This is the Peel answer to the Toronto question the brief flagged, and it is a clean "no".

### Healthy Babies Healthy Children (Peel delivery)
- **What it is:** Free voluntary home visiting by Peel Public Health nurses for pregnant people and families with young children.
- **Who runs it:** Peel Public Health, delivering the provincial HBHC program.
- **Catchment:** Peel Region.
- **Disability hook:** NO-ELIGIBILITY-PROSE. "This program is for: Pregnant people. Families with children from birth to school entry, who are having challenging or stressful life situations." I looked specifically for developmental-delay or disability wording and there is none on Peel's page — worth noting, because HBHC provincially includes a developmental screening function.
- **Ages:** birth to school entry (plus pregnancy)
- **Cost / value:** "This program is free."
- **How to apply:** Call 905-799-7700 or 1-888-919-7800, Mon–Fri 8:30 a.m.–4:30 p.m., and ask for a Public Health Nurse.
- **URLs:** `http://peelregion.ca/services/healthy-babies-healthy-children` — LOADED-OK
- **Contact:** 905-799-7700 · 1-888-919-7800 · peelhealth@peelregion.ca — from the page
- **Currency evidence:** Live A–Z entry and current published hours.
- **Confidence:** high on facts; disability relevance is weak.
- **Modality + provenance:** A–Z index.
- **New?** YES (as the Peel local-delivery fact).

### HART Hub Brampton
- **What it is:** A free daily walk-in hub for mental health, addiction, housing or basic-care needs, no appointment.
- **Who runs it:** Named on Peel Region's community support page; the operating agency is not stated there. (HART = Homelessness and Addiction Recovery Treatment hub, a provincial model.)
- **Catchment:** Brampton / Peel.
- **Disability hook:** Mental health and addiction — "free walk in support" for "mental health, addiction, housing, or basic care needs". No disability eligibility prose.
- **Ages:** not stated
- **Cost / value:** Free
- **How to apply:** Walk in, no appointment, daily 9:30 a.m. to 8:30 p.m.
- **URLs:** `http://peelregion.ca/housing-social-support/financial-social-support/community-support` — LOADED-OK
- **Contact:** **10 Peel Centre Drive, Brampton** — from the community-support page. No phone published there.
- **Currency evidence:** Live page in the 2026-08-19 sitemap with current daily hours.
- **Confidence:** medium — the operator and phone are missing; needs one verification pass.
- **Modality + provenance:** sitemap `/housing-social-support/financial-social-support/` enumeration.
- **New?** YES.

### Accerta — administrator of Ontario Works dental, denture and emergency eye care in Peel
- **What it is:** The third-party administrator through which OW recipients in Peel actually get dental, denture and emergency eye care coverage.
- **Who runs it:** Accerta (private administrator), under Peel Region / provincial social assistance.
- **Catchment:** Peel OW recipients.
- **Disability hook:** NO-ELIGIBILITY-PROSE on Peel's page. Recorded as an ADMINISTRATOR fact, not a program row — it is the missing "how do I actually use it" step.
- **Ages:** not stated
- **Cost / value:** "Dental, denture, and emergency eye care coverage available through Accerta."
- **How to apply:** via `https://www.accerta.ca/`
- **URLs:** `http://peelregion.ca/services/ontario-works-or-emergency-assistance` — LOADED-OK · `https://www.accerta.ca/` — extracted, NOT loaded · `https://seniors.accerta.ca/` (the OSDCP portal, extracted from the seniors dental page, NOT loaded)
- **Contact:** via accerta.ca
- **Currency evidence:** Live A–Z-linked page.
- **Confidence:** medium — Peel states the relationship plainly, but I did not load Accerta itself.
- **Modality + provenance:** A–Z index.
- **New?** YES as a routing fact.

### TransHelp — the operational layer (support person, fares, demerit points)
- **What it is:** Depth on a program we already carry. Everything below is quoted from Peel's own current pages and the 2026 Passenger Guide.
- **Who runs it:** Peel Region — TransHelp.
- **Catchment:** "Reside in Brampton, Caledon, or Mississauga."
- **Disability hook (eligibility categories, quoted):**
  - Unconditional — "A permanent disability is not expected to change or improve with time."
  - Temporary — "A short-term disability is expected to change or improve over time; for example, an operation, treatment, or therapy." Also covers visitors with disabilities staying in Peel up to 3 weeks.
  - Conditional — "A disability or a barrier is stopping you from using conventional public transit only sometimes or during certain conditions."
  - Applicants must "Have a permanent or temporary disability per the Ontario Human Rights Code" and a disability preventing use of conventional transit. "Eligibility is determined case-by-case and does not depend on age, income, transit familiarity, or local transit availability."
- **Support person / attendant provision (THE ASSIGNED ITEM):**
  - "A maximum combination of 2 people can travel with you on TransHelp."
  - Companion: "If you are able to travel on your own, your account will be charged for each friend or family member travelling with you as a companion, up to 2."
  - Support person: "If you are unable to travel on your own some or all of the time, you may be approved for travel with a support person." · **"A support person travels for free."**
  - Mandatory designation: "If you have a Mandatory Support Person designation on your file, you must travel with a support person at all times." Removal request form: `/sites/default/files/2026-01/transhelp-removal-support-form.pdf`
  - Children 12 and under must be accompanied by a parent, guardian or support person. Ages 5 and under ride free (unless a registered passenger) while the accompanying adult pays; ages 6–12 both pay. Children under 9 kg or unable to sit upright must be held on a lap; strollers must be collapsed.
- **Ages:** no age criterion for eligibility.
- **Cost / value:** One-way $3.75 · return $7.50 · monthly pass (MPASS) $124 · account-opening prepayment $37.50. Taxi Voucher Program offers discounted vouchers (cannot be used outside Peel or with non-participating vendors; not purchasable via online banking — phone or in person only).
- **Application / assessment:** A healthcare professional must complete the Health Care Information section, within 90 days ("physicians, psychologists, occupational therapists, nurses, and others"). TransHelp may require an in-person or virtual assessment of up to one hour, "completed by a licensed healthcare professional." New applicants using a mobility aid must have it inspected by a TransHelp Inspector before service begins.
- **No-show / demerit policy:** Cancel at least 4 hours before the start of the 30-minute pick-up window. Late cancellation = 1 demerit point; cancel-at-door or no-show = 2 points, plus the full fare is deducted. Points accumulate on a rolling 4-month window: 7 points → notification letter; 14 → second letter; 21 → **14-day account suspension**. Points are NOT added if you cancel ≥4 hours ahead, if the vehicle arrives outside the 30-minute window, or on a weather advisory day. Appeal online or by calling 905-791-1015. **"If Transhelp brought you to a location and you miss your ride home and still require a trip, please let us know, we will not leave you stranded."** Missing a trip auto-cancels all other trips booked that day.
- **Other operational facts:** door-to-door (first accessible door) service, subject to AODA-compliant ramps (slope ratio 1:15, railings, non-slip, clear of ice/snow); up to 90 minutes on the bus; 3-bag limit; trips generate 7 days in advance; account may be closed after 12 months of non-use or on eligibility expiry.
- **URLs:** `http://peelregion.ca/transhelp/travelling/travelling-support-persons-companions-others` — LOADED-OK · `http://peelregion.ca/transhelp/eligibility-categories-application-guidelines/transhelp-eligibility-application-guidelines` — LOADED-OK · `http://peelregion.ca/transhelp/fares-payments` — LOADED-OK · `https://peelregion.ca/sites/default/files/2026-06/transhelp-passenger-guide.pdf` — LOADED-OK (HTTP 200, 527,281 bytes, 36 pp, pypdf)
- **Contact:** 905-791-1015 · transhelp@peelregion.ca · fax 905-277-5864 · Region of Peel – TransHelp, 3190 Mavis Rd, Mississauga, ON L5C 1T9 · online account `https://mytranshelp.peelregion.ca/hiwire#/auth/signinregister`
- **Currency evidence:** Passenger Guide published at a `2026-06` path with "2026" in its running footer; support-removal form at a `2026-01` path; a 2025 passenger satisfaction survey page is live.
- **Confidence:** high
- **Modality + provenance:** sitemap `/transhelp/` enumeration + PDF extraction.
- **New?** The program is carried; **all of the operational detail above is new depth**, and the free-support-person rule plus the demerit/suspension ladder are the two most caregiver-relevant facts.
