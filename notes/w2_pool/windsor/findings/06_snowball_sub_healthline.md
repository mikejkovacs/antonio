# W2 Windsor — 06 snowball: healthline + WEOHT + autism (candidates)

Modality: `06_snowball_sub_healthline`. Seeds worked: (1) eriestclairhealthline.ca "People with
Disabilities" taxonomy + region=WindsorEssex alpha listing, (2) WEOHT partner list + snowball
into partner sites, (3) Autism Services of Windsor-Essex / Down-syndrome chapter. See the hunt
file for the full method, including why the taxonomy node itself was a dead end and alphaListing
carried the real recall.

---

### Autism Services Incorporated of Windsor and Essex County
- **What it is:** A Windsor-Essex autism charity (est. 1984) running a summer day program, a
  lending library, an autism registry, and advocacy/support for families of school-aged autistic
  children and youth.
- **Who runs it:** Autism Services Incorporated of Windsor and Essex County — registered charity
  (since Feb 1991), tier: charity.
- **Which municipality/municipalities:** Windsor and Essex County (both school locations named
  are in the City of Windsor and the Town of Essex).
- **Catchment:** "Windsor and Essex County, Ontario" (own site).
- **Disability hook:** Bruce Awad Summer Program is for "school aged children and youth (6-17
  yrs) with autism" — explicit ASD diagnosis requirement, high-needs ASD named specifically.
- **Ages:** 6–17 for the flagship summer program (registry/library/advocacy not age-limited on
  the page read).
- **Cost / value:** not published on the pages read (no fee schedule found).
- **How to apply:** contact the organisation for admission criteria; 2026 program window was
  already closed at read time, 2027 applications directed to contact the org.
- **URLs:** `https://autismservicesinc.com/` — LOADED-OK (curl 200, WebFetch read full program
  content: summer program, library, registry, advocacy, address, contact). Child URL guessed
  (`/programs/`) was 404 — content lives on the homepage, not a sub-page; no separate child page
  found.
- **Contact:** 519-966-7283 · info@autismservicesinc.com (general) · autism@mdirect.net (Summer
  Program Coordinator) · 3640 Wells Street, Windsor, ON N9C 1T9 (Cottage #2, "Maryvale Campus" —
  shares a campus address with LDAWE, see below). Page: homepage.
- **Currency evidence:** news items dated through September 2026; an "Inclusive Halloween With
  ASI" event listed for October 28, 2026.
- **Confidence:** high — first-party site, explicit eligibility, current-dated events, verifiable
  contact.
- **Modality + provenance:** direct seed (#3 in brief); confirmed via WebSearch then WebFetch of
  the org's own site.
- **Already carried?** `grep -i "autism services" data/local_resources.csv data/programs.csv` —
  no hit. Genuinely new.

---

### Windsor-Essex Down Syndrome Association ("Up About Down")
- **What it is:** A volunteer-run charity (est. 1990, no physical premises) supporting people
  with Down syndrome and their families across Windsor-Essex — new-baby resource packages, peer
  support, social/developmental programming, advocacy and education.
- **Who runs it:** Windsor-Essex Down Syndrome Association ("Up About Down") — charity.
- **Which municipality/municipalities:** Windsor-Essex region (own site does not itemize the
  nine spine municipalities individually).
- **Catchment:** "Windsor-Essex region" (own site, About page).
- **Disability hook:** serves "individuals with Down syndrome and their families across all age
  groups" — explicit diagnosis-based scope, no exclusion language found.
- **Ages:** all ages named on the About page; a "Get Active Gym Class" is scoped to ages 6–12 and
  a Teen Activities Group runs separately — i.e. child/youth-specific streams exist within it.
- **Cost / value:** new-baby resource package is free; other program costs not published on the
  pages read.
- **How to apply:** email info@upaboutdown.org or join via the website.
- **URLs:** `https://www.upaboutdown.org/` — LOADED-OK (200). `https://www.upaboutdown.org/about/`
  — LOADED-OK (200, WebFetch read program list, ages, contact).
- **Contact:** 519-973-6486 · info@upaboutdown.org · 5060 Tecumseh Rd E, Suite 206, Windsor, ON
  N8T 1C1 (address per WebSearch snippet, not independently re-confirmed on-page in this pass).
  Page: About / homepage.
- **Currency evidence:** events listed through November 2026 (UAD Fall Teen Activities Group,
  Christmas Party Nov 29, 2026).
- **Confidence:** high — first-party site, explicit diagnosis-scoped programs, dated events.
- **Modality + provenance:** healthline alphaListing (letter U, "Up About Down" record, city
  Windsor) cross-checked via WebSearch/WebFetch of the org's own site.
- **Already carried?** `grep -i "down syndrome" data/local_resources.csv` returns Halton,
  Simcoe, Hamilton, Durham, London, National Capital Region chapters — no Windsor-Essex row.
  Genuinely new.

---

### Community Living Windsor
- **What it is:** The Windsor developmental-services agency — supported homes, supported
  independent living, respite, employment support, family support, and free service navigation
  for people with an intellectual disability.
- **Who runs it:** Community Living Windsor (CLW) — charity, DSO-Southwest catchment area.
- **Which municipality/municipalities:** City of Windsor (own site does not explicitly name the
  seven county municipalities as served by CLW — see the separate Community Living Essex County
  entry below for the county side; a verifier should confirm the tier split is genuinely
  city-vs-county and not overlapping).
- **Catchment:** "Windsor-Essex" is used for the Employment Support program specifically; other
  program pages do not state a catchment on the page read.
- **Disability hook:** "supports and services to individuals who have an intellectual disability
  and their families" (own site, About Us) — explicit diagnosis-based scope.
- **Ages:** not stated as age-limited on the pages read (developmental-services population is
  typically all-ages once diagnosed, so no 65+ exclusion apparent, but not independently
  confirmed either way — flag for verifier).
- **Cost / value:** Respite: "$745/night down to just $10/night (including staff)" with subsidy,
  restricted to "families connected with CLW." Employment support: free job search.
- **How to apply:** contact CLW directly / "Get FREE service navigation."
- **URLs:** `https://www.clwindsor.org/` — LOADED-OK (200). `https://www.clwindsor.org/get-support`
  — LOADED-OK (200, WebFetch enumerated 10 distinct program lines).
- **Contact:** not captured on the pages read in this pass — page: get-support (a verifier should
  pull the phone/address from the Contact page before shipping).
- **Currency evidence:** not independently dated in this pass (no event/news date captured) —
  WEAK leg, flag for verifier to add a dated artifact.
- **Confidence:** medium — strong disability hook and program detail, but contact info and
  currency evidence are incomplete from this pass.
- **Modality + provenance:** WEOHT-adjacent name recognition + WebSearch/WebFetch of clwindsor.org.
- **Already carried?** `grep -i "community living windsor" data/*.csv` — no hit. New.

---

### Community Living Essex County
- **What it is:** The Essex County developmental-services agency (since 1961) — supported
  living, community participation supports, employment supports (Career Compass), family
  supports, virtual supports, Select-a-Break respite, and Passport/SSAH funding assistance.
- **Who runs it:** Community Living Essex County — charity, DSO-Southwest catchment, funded by
  MCCSS.
- **Which municipality/municipalities:** "Essex County" broadly; the own-site pages read did not
  itemize the seven lower-tier municipalities by name (Amherstburg / Essex / Kingsville / LaSalle
  / Lakeshore / Leamington / Tecumseh) or state whether Pelee/Caldwell FN are included — a real
  gap, not a refusal to answer; flag for a verifier to confirm via the Contact/service-area page.
- **Catchment:** "throughout Essex County" (own site, Who We Are).
- **Disability hook:** "assisting people of all ages who have an intellectual disability and
  their families" — explicit diagnosis-based scope, "of all ages" stated directly (own site).
- **Ages:** "of all ages" (own site) — no exclusion language found on the pages read.
- **Cost / value:** "Reasonable fees for services are charged"; primarily MCCSS-funded plus
  donations/fundraising.
- **How to apply:** intake contact not itemized on the pages read; general Contact Us page
  exists.
- **URLs:** `https://www.communitylivingessex.org/` — LOADED-OK (200).
  `https://www.communitylivingessex.org/about-us/who-we-are/` — LOADED-OK (200).
  `https://www.communitylivingessex.org/services/` — LOADED-OK (200, no municipality list or
  First Nations mention found on this page).
- **Contact:** phone 519-776-6483 (per WebSearch synopsis of the org) — not independently
  re-confirmed on-page in this pass; page: Who We Are / Contact.
- **Currency evidence:** an "About Us Brochure" dated September 2023 was the only dated artifact
  surfaced — WEAK, more than a year old; a verifier should look for a more recent dated item
  (annual report, current news post) before shipping.
- **Confidence:** medium — strong disability hook, but catchment itemization, contact
  re-verification and stronger currency evidence are outstanding.
- **Modality + provenance:** WebSearch/WebFetch, triggered by CLW's DSO-Southwest reference and
  the "London/Middlesex again" tier-split note in the W2 addendum.
- **Already carried?** `grep -i "community living essex" data/*.csv` — no hit. New. NOTE: check
  this does not overlap/duplicate Community Living Windsor's catchment — a verifier should
  confirm the city/county split is real (CLW = Windsor city, CLEC = the seven county
  municipalities) rather than both serving the whole area.

---

### Brain Injury Association of Windsor and Essex County (BIAWE)
- **What it is:** A charity supporting acquired-brain-injury (ABI) survivors and their families
  through peer support groups, survivor programs, caregiver programs, and public/professional
  education.
- **Who runs it:** Brain Injury Association of Windsor and Essex County — charity.
- **Which municipality/municipalities:** "Windsor and Essex County" (own mission statement).
- **Catchment:** "residents of Windsor and Essex County affected by acquired brain injury" (own
  site mission statement).
- **Disability hook:** explicit ABI diagnosis scope — programs include "Youth with ABI Peer
  Support," "Under 40 ABI Peer Support Group," "ABI Parent Peer Support Program."
- **Ages:** youth-specific and under-40-specific streams exist alongside general survivor/
  caregiver programs — no upper age exclusion found, no lower age stated beyond "youth."
- **Cost / value:** not published on the pages read.
- **How to apply:** not itemized on the pages read — contact by phone/email.
- **URLs:** `https://biawe.com/` — LOADED-OK (200, WebFetch enumerated 13 survivor programs, 3
  caregiver programs, education offerings).
- **Contact:** (519) 981-1329 · info@biawe.com · 1100 University Drive W, Windsor, ON N9A 5S7.
  Page: homepage.
- **Currency evidence:** a 2026 Golf Tournament and Conference registration listed as upcoming.
- **Confidence:** high — first-party site, explicit diagnosis scope, dated upcoming events,
  verifiable contact. Cost and formal eligibility ages are the only gaps.
- **Modality + provenance:** healthline alphaListing (letter B) cross-checked via WebSearch/
  WebFetch of biawe.com.
- **Already carried?** `grep -i "brain injury association" data/*.csv` — no hit. New.
  NOTE: BIAWE shares an address (1100 University Drive W) with Assisted Living Southwestern
  Ontario's head office — worth a verifier checking whether they are co-located partners or the
  same administrative host.

---

### Family Respite Services (Windsor-Essex)
- **What it is:** A community respite agency supporting "over 1200 families" caring for children
  with disabilities across Windsor-Essex — community respite, enhanced respite, seasonal/weekend
  programs, an overnight respite home, and administration of provincial child-disability funding
  streams (ACSD, SSAH) plus autism- and mental-health-specific respite.
- **Who runs it:** Family Respite Services (Windsor-Essex) — charity.
- **Which municipality/municipalities:** Windsor-Essex region (own site does not itemize by
  municipality).
- **Catchment:** "Windsor/Essex County" (own site framing, corroborated by WebSearch summary of
  the org).
- **Disability hook:** programs explicitly named "Assistance for Children with Severe
  Disabilities (ACSD)," "Special Services at Home (SSAH)," and an "Autism Spectrum Disorder
  Program" and "Mental Health Therapeutic Respite" — strong, explicit disability scope across
  multiple streams.
- **Ages:** framed around "children" throughout (referral form is `/child-referral/`) — appears
  child/youth-scoped, not adult respite; a verifier should confirm the upper age cutoff.
- **Cost / value:** not published on the pages read.
- **How to apply:** electronic referral form at `https://familyrespite.emhware.ca/child-referral/`;
  phone 519-972-9688; "A Family Coordinator will contact you."
- **URLs:** `https://familyrespite.org/` — curl (plain UA) returned 403; **WebFetch (browser-
  equivalent client) LOADED-OK** and read the full program list, address, and annual-report
  reference — confirms this is a client-side block per the brief's rule, not a dead site. Referral
  sub-domain `familyrespite.emhware.ca/child-referral/` not independently fetched this pass (named
  only).
- **Contact:** 519-972-9688 · 2565 Ouellette Avenue, Suite 150, Windsor, ON N8X 1L9. Page:
  homepage.
- **Currency evidence:** "2025-2026 Annual Report" referenced as available on the site.
- **Confidence:** high — strong multi-program disability hook, dated annual report, verifiable
  address; block-then-WebFetch-succeeded is noted rather than treated as a failure.
- **Modality + provenance:** WEOHT partner list ("Family Respite Services") snowballed into its
  own site.
- **Already carried?** `grep -i "family respite" data/*.csv` — no hit (existing "respite" hits in
  data/ are Hamilton/Durham/Middlesex organisations, unrelated). New.

---

### Assisted Living Southwestern Ontario (ALSO) — day programs (Participation Industries, Chrysalis Day Club)
- **What it is:** A Windsor-based agency running day programs and other supports (attendant
  services, supportive housing, ABI services) for adults with physical disabilities and acquired
  brain injury. Two day programs confirmed in detail: Participation Industries (physical
  disability) and Chrysalis Day Club (ABI).
- **Who runs it:** Assisted Living Southwestern Ontario (ALSO) — charity/agency.
- **Which municipality/municipalities:** Windsor (Chrysalis site address in Windsor; head office
  in Windsor) — county-wide reach not confirmed in this pass.
- **Catchment:** not stated as a formal catchment statement on the pages read; addresses are all
  Windsor. A verifier should check whether ALSO serves the county municipalities too.
- **Disability hook:** Participation Industries — "Physical disability, age 18+." Chrysalis Day
  Club — per WebSearch record of the org's own listing, "Individuals must be 18 years or older
  and diagnosed with an Acquired Brain Injury. There is no cost to clients."
- **Ages:** both confirmed programs are 18+ (adult-only; still within the 0–65 window, no upper
  exclusion found).
- **Cost / value:** Chrysalis Day Club: no cost to clients (per WebSearch synopsis of the org's
  own record). Participation Industries: not published on the pages read.
- **How to apply:** not itemized on the pages read.
- **URLs:** `https://www.alsogroup.org/` — LOADED-OK (200). `https://www.alsogroup.org/day-programs/`
  — LOADED-OK (200, WebFetch read both program descriptions and eligibility). Additional linked
  categories (Attendant Services, Supportive Housing, Acquired Brain Injury Services, Client
  Intervention Services, Outreach, Mobile, Low Acuity) were NOT individually enumerated this pass
  — named on the day-programs page nav but not opened; flag as an incomplete leg for a verifier
  or a follow-on finder.
- **Contact:** 519-969-8188 (Chrysalis line: ext. 300) · info@alsogroup.org · head office 1100
  University Ave West Unit A, Windsor, ON N9A 5S7. Pages: day-programs / homepage.
- **Currency evidence:** not independently dated in this pass — WEAK leg, flag for verifier.
- **Confidence:** medium — clear disability hook and eligibility for the two enumerated programs,
  but the organisation's FULL programme list is only partly enumerated (six more categories
  named but unopened) and currency evidence is missing.
- **Modality + provenance:** healthline alphaListing (letter A, "Assisted Living Southwestern
  Ontario" + "...Chrysalis Day Club" both listed under Windsor) cross-checked via WebSearch/
  WebFetch of alsogroup.org.
- **Already carried?** `grep -i "assisted living southwestern" data/*.csv` — no hit. New.

---

### Canadian Mental Health Association — Windsor-Essex County Branch (Dual Diagnosis Program)
- **What it is:** The local CMHA branch's mental-health/addictions service system, including a
  program specifically for people with a co-occurring developmental disability and mental
  illness (Dual Diagnosis Program), alongside general therapy, concurrent-disorders, justice,
  and homelessness-mental-health programs.
- **Who runs it:** Canadian Mental Health Association — Windsor-Essex County Branch (CMHA-WECB)
  — charity, WEOHT partner.
- **Which municipality/municipalities:** Windsor-Essex (own site framing; specific municipality
  breakdown not itemized on the pages read).
- **Catchment:** "Windsor-Essex" (site framing throughout).
- **Disability hook:** Dual Diagnosis Program — "provides services to individuals who have a
  pre-existing developmental disability, and mental illness" — explicit and disability-specific.
  ⚠ Most of the OTHER programs on this page (Therapy, Concurrent, CTO, Justice, Homelessness,
  MOST, Safe Beds, EPI) are general mental-health/addictions services, not disability-specific on
  their own — only ship the Dual Diagnosis stream as a disability-hook row unless a verifier
  finds an explicit ODSP/disability-recipient qualifier on the others.
- **Ages:** Therapy program stated as 16+; Dual Diagnosis Program age range not stated on the
  page read.
- **Cost / value:** not published on the pages read.
- **How to apply:** info-referral@cmha-wecb.on.ca or 519-255-7440 (Coordinated Access, "no wrong
  door" entry point) — this single intake number appears to route to all programs including Dual
  Diagnosis.
- **URLs:** `https://windsoressex.cmha.ca/` — LOADED-OK (200).
  `https://windsoressex.cmha.ca/programs-services/` — LOADED-OK (200, WebFetch enumerated 11
  program lines with partial eligibility per program).
- **Contact:** 519-255-7440 (Info & Referral) · info-referral@cmha-wecb.on.ca. Page:
  programs-services.
- **Currency evidence:** not independently dated in this pass — WEAK leg, flag for verifier.
- **Confidence:** medium — Dual Diagnosis hook is explicit and strong, but per-program cost,
  precise ages and a dated currency artifact are outstanding.
- **Modality + provenance:** WEOHT partner list ("Canadian Mental Health Association (WECB)")
  snowballed into windsoressex.cmha.ca.
- **Already carried?** `grep -i "CMHA\|Canadian Mental Health" data/*.csv | grep -i windsor` — no
  hit. New. (Other CMHA branches elsewhere in Ontario are carried under different area rows —
  none is Windsor-Essex.)

---

### Learning Disabilities Association of Windsor-Essex County (LDAWE)
- **What it is:** The local learning-disabilities association — information, support, and
  programs (including a parent support group and "Thrive Coaching") for children, youth and
  adults with learning disabilities and those who support them.
- **Who runs it:** Learning Disabilities Association of Windsor-Essex County — charity (part of
  the province-wide LDA network, sister chapters already carried for other regions e.g. London,
  Niagara, York-Simcoe, Ottawa-Carleton).
- **Which municipality/municipalities:** Windsor-Essex County (mission statement).
- **Catchment:** not itemized by municipality on the pages read.
- **Disability hook:** "assist children, youth, and adults with learning disabilities, and those
  who support them" — explicit diagnosis-based scope.
- **Ages:** "children, youth, and adults" stated — no exclusion language found; note Ontario
  Trillium Benefit-linked subsidy language suggests income-tested affordability, not an age gate.
- **Cost / value:** "committed to making programs accessible and affordable," with OTB-linked
  subsidies "on a first-come, first-served basis" — exact fee not published on the pages read.
- **How to apply:** programs@ldawe.ca; office at 3640 Wells St. Cottage 6, Windsor, ON N9C 1T9
  (Mon–Thu, 9am–4pm) — same "Maryvale Campus" block as Autism Services Inc. (Cottage #2), worth a
  verifier noting as a shared-campus cluster.
- **URLs:** `https://www.ldawe.ca/` — LOADED-OK (200). `https://www.ldawe.ca/programs2/` —
  LOADED-OK (200) but WebFetch's summarizer returned only nav structure, not full program
  descriptions (the page is likely JS-rendered below the fold) — a verifier should re-pull with a
  browser tool to get the actual program list (Programs / Parent Support Group / Thrive Coaching
  were named but not described).
- **Contact:** (519) 252-7889 · programs@ldawe.ca · 3640 Wells St. Cottage 6, Windsor, ON N9C 1T9.
  Page: Contact (surfaced via WebFetch's fallback summary).
- **Currency evidence:** not captured this pass — WEAK leg, flag for verifier.
- **Confidence:** medium — clear org-level disability hook and verifiable contact, but the
  individual program list needs a real re-fetch (JS-only suspected) and currency evidence is
  missing.
- **Modality + provenance:** WebSearch/WebFetch, triggered by the sister-chapter pattern already
  in data/ (LDA London, LDANR, LDAYS, LDA Ottawa-Carleton) — same network, new chapter.
- **Already carried?** `grep -i "learning disabilities" data/*.csv` — hits are London, Niagara,
  York-Simcoe, Ottawa-Carleton chapters; NONE is Windsor-Essex. New (catchment does not overlap
  an existing carried chapter — London's LDA is scoped to London/Middlesex).

---

### Windsor-Essex Project Lifesaver
- **What it is:** A radio-tracking bracelet program, run jointly with Windsor Police Service and
  the Essex County OPP detachment, for people at risk of wandering due to Alzheimer's, dementia,
  autism, or Down syndrome.
- **Who runs it:** Windsor-Essex Project Lifesaver (a registered non-profit) — in conjunction with
  Windsor Police Service and OPP Essex County; tier: charity operating with municipal/regional
  police partners.
- **Which municipality/municipalities:** City of Windsor and Essex County (per its two police
  partners' jurisdictions).
- **Catchment:** "in conjunction with the Essex County Detachment of the Ontario Provincial
  Police and the Windsor Police Service" (own site).
- **Disability hook:** own-site eligibility explicitly names "Alzheimer's, Autism, Down's
  syndrome and dementia disorders" — i.e. NOT dementia-only; autism and Down syndrome (both
  under-65-relevant) are named directly. ⚠ The Windsor Police Service's own page frames it only
  as "Alzheimer's, dementia, and similar conditions," which would look 65+-only — the fuller,
  disability-inclusive eligibility is on the program's OWN site, not the police partner's page.
  Ship using the program's own site language.
- **Ages:** not stated numerically; conditions named (autism, Down syndrome) are not age-gated.
- **Cost / value:** "There is a cost to utilize the program" (per WebSearch synopsis); exact fee
  not captured on the pages read.
- **How to apply:** Client Registration / Caregiver Requirements sections named on the org's own
  site; contact via phone.
- **URLs:** `http://www.windsor-essexprojectlifesaver.com/about_us.php` — LOADED-OK (200, plain
  http, no working https redirect confirmed — brief warns a host may be alive only on http).
  `https://windsorpolice.ca/services/project-lifesaver` — LOADED-OK (200) — the police partner
  page, narrower framing as noted above.
- **Contact:** (519) 969-0510 · richard.derus@gmail.com (board contact, per own site) — a
  personal-looking gmail contact for a volunteer-board non-profit; a verifier should look for an
  organisational email/phone as primary if one exists.
- **Currency evidence:** current board member names and contact info listed on the About page;
  no dated news item captured this pass.
- **Confidence:** medium — genuine, explicit disability hook (autism/Down syndrome named, not
  just dementia), but the personal-email contact and missing fee/date evidence hold it below
  high.
- **Modality + provenance:** healthline alphaListing (letter W) "Windsor-Essex Project Lifesaver"
  under Essex, cross-checked via WebSearch/WebFetch, then corroborated against the Windsor Police
  Service's own page.
- **Already carried?** `grep -i "project lifesaver" data/*.csv` — hits are York Region, Barrie,
  Simcoe, Peel, Caledon, Niagara — no Windsor-Essex row. New.

---

### Maryvale (Children's Mental Health Treatment Centre)
- **What it is:** Windsor's children's mental-health treatment centre (founded 1929) — a day
  treatment school program, an acute-care mental-health hospital program, outpatient counselling,
  parenting programs, a youth call-in line, and after-school/respite services for children and
  teens with serious emotional/psychological distress, including developmental disabilities
  combined with mental-health concerns.
- **Who runs it:** Maryvale — charity, provincially funded children's mental health agency;
  WEOHT partner.
- **Which municipality/municipalities:** "Windsor, Ontario region with satellite offices in
  Leamington, Essex, Belle River, and LaSalle" (own site) — i.e. explicit multi-municipality
  presence across four of the nine spine municipalities named directly; a verifier should check
  whether Amherstburg, Kingsville, Tecumseh, Lakeshore and Pelee are served via the Windsor hub
  or have no local office.
- **Catchment:** as above, own site.
- **Disability hook:** explicitly serves youth with "developmental disabilities combined with
  mental health concerns" alongside anxiety/depression/suicidal ideation/complex high-risk
  issues — this is the qualifying disability hook (dual-diagnosis mental-health + developmental
  population), not general child mental health alone.
- **Ages:** primary age group 13–17; hospital program covers children and teens up to 17.
  Younger children not clearly in scope from the pages read — a verifier should confirm whether
  any Maryvale program serves under-13s (After School & Respite Services may).
- **Cost / value:** not published on the pages read (provincially funded children's mental health
  centre — typically no direct fee, not independently confirmed).
- **How to apply:** intake (519) 258-0484; Youth Call-In Line 519-419-1397 (Mon–Fri 9am–5pm).
- **URLs:** `https://maryvale.ca/` — 301 redirect to `https://www.maryvale.ca/` — LOADED-OK (200
  final). Child pages not independently re-fetched by exact URL this pass (WebFetch summarized
  from the redirected homepage).
- **Contact:** (519) 258-0484 (intake) · 519-419-1397 (Youth Call-In Line). Address not captured
  this pass — flag for verifier.
- **Currency evidence:** news items dated June 25, 2025 and July 10, 2025 (provincial funding,
  community partnerships).
- **Confidence:** medium-high — strong, explicit dual-diagnosis disability hook and multi-
  municipality satellite presence, but address and cost are outstanding, and currency evidence is
  over a year old at the time of this pass (Sept 2026) — a verifier should look for something more
  recent.
- **Modality + provenance:** WEOHT partner list ("Children First" and "Maryvale" both partners;
  Maryvale also independently surfaced as the physical host of Autism Services Inc.'s Cottage #2
  address) — snowballed into maryvale.ca.
- **Already carried?** `grep -i "maryvale" data/*.csv` — no hit. New.

---

### John McGivney Children's Centre (JMCC) — likely Children's Treatment Centre for Windsor-Essex
- **What it is:** Windsor-Essex's children's treatment centre — autism services, speech &
  language therapy, physiotherapy, occupational therapy, audiology, augmentative communication,
  seating and mobility, service coordination/counselling, specialized clinics, therapeutic
  recreation, and transition services for children/youth with physical, neurological, or
  developmental needs.
- **Who runs it:** John McGivney Children's Centre (JMCC) — provincial-delivered-locally
  (children's treatment centre network, MCCSS-funded, per the W2 addendum's `ctc_name` role);
  also a school authority for children unable to attend regular school (per the PAS Agency
  listing surfaced in search).
- **Which municipality/municipalities:** "children and youth ... living in Windsor-Essex" per an
  independent description (WebSearch synopsis, not yet independently corroborated on JMCC's own
  site in this pass — the own-site catchment page 404'd, see below).
- **Catchment:** stated by an independent source (WebSearch synopsis) as Windsor-Essex, ages
  birth to 21. NOT independently confirmed on JMCC's own site in this pass — a verifier MUST pull
  this from jmccentre.ca directly (the guessed `/about-us/` URL 404'd; try the sitemap or the
  main nav).
- **Disability hook:** "children and youth with physical, neurological, or developmental needs"
  (own site, Get Help page) — explicit.
- **Ages:** birth to 21 (independent source); not independently confirmed on own site this pass.
- **Cost / value:** a "Family Support Fund" helps cover cost of specialized equipment/recreation
  — suggests core clinical services are no-fee, not independently confirmed.
- **How to apply:** SmartStart Hub as the entry point; `jmccentre.ca/request-a-service/`.
- **URLs:** `https://jmccentre.ca/` — LOADED-OK (200). `https://jmccentre.ca/get-help/` —
  LOADED-OK (200, WebFetch enumerated the 10 service lines above). `https://jmccentre.ca/about-us/`
  — 404 (wrong guessed path — the real About/catchment page was not located this pass).
- **Contact:** 519-252-7281 · Family Portal at jmcc.alayacare.ca/familyportal. No email or street
  address captured this pass — flag for verifier.
- **Currency evidence:** not captured this pass (family portal / active intake link implies
  current operation but no dated artifact found) — WEAK leg, flag for verifier.
- **Confidence:** medium — very likely the area's designated CTC (this was a directed seed and
  the service list matches a CTC exactly), but the catchment statement, address, and a dated
  currency artifact all need a verifier's own-site re-fetch since the guessed about-us URL 404'd.
- **Modality + provenance:** direct search for the CTC (raised by the W2 addendum's `ctc_name`
  enum requirement and this agent's WEOHT/healthline sweep not otherwise surfacing a distinct
  CTC); confirmed via WebSearch then WebFetch of jmccentre.ca.
- **Already carried?** `grep -i "mcgivney" data/*.csv` — no hit. New — and structurally important
  since `service_system_role: ctc_name` requires exactly one body per system; this is very likely
  it, but ships as SHIP-WITH-VERIFICATION not SHIP given the address/catchment gap.

---

## Leads (did not clear the six-test bar this pass — logged, not candidates)

- **Pozitive Pathways Community Services** (WEOHT partner, Windsor) — HIV/AIDS community health
  agency. Not fetched this pass; disability hook (if any, e.g. chronic-illness-as-disability
  framing) not established. LEAD, not a candidate.
- **Bulimia Anorexia Nervosa Association (BANA)** (healthline alphaListing, Windsor) — eating-
  disorder support association. Plausible disability hook (severe/chronic eating disorders) not
  read for eligibility/exclusion this pass. LEAD.
- **Mental Health Connections** (WEOHT partner, Windsor) — not fetched this pass; likely general
  mental-health service, disability-hook specificity unconfirmed. LEAD.
- **Mental Health Consumer Survivor Employment Association of Essex County — Ten Friends Diner**
  (healthline alphaListing, Windsor) — supported employment for psychiatric-disability
  consumers/survivors; strong plausible hook but not fetched this pass. LEAD — recommend a
  follow-on finder prioritize this one.
- **Windsor District Ostomy Support Group** (healthline alphaListing, Cottam) — plausible chronic-
  condition support group; not fetched, disability-hook and currency unconfirmed. LEAD.
- **ALSO's six unopened program categories** (Attendant Services, Supportive Housing,
  Collaborative Supportive Housing, Acquired Brain Injury Services, Client Intervention Services,
  Outreach/Mobile/Low Acuity Services) — named on alsogroup.org's nav but not individually
  enumerated this pass. LEAD for a verifier or follow-on finder to open each.
- **Windsor-Essex ALS Society** (healthline alphaListing, Windsor) — ALS affects working-age
  adults as well as older adults; not fetched, age range and disability-specific programming (vs.
  a support-group-only presence) unconfirmed. LEAD.
- **Erie Shores HealthCare / Healthcare partners, Handi-Transit, Vision Loss Rehabilitation
  Canada — Windsor, Canadian Hearing Services — Windsor** — all surfaced in the alphaListing pull
  or WEOHT list as plausible disability-relevant bodies, but not individually fetched this pass
  due to time/budget. LEAD — high-value next targets (VLRC and CHS in particular already have
  sister-region rows carried elsewhere in data/, so a Windsor-Essex office would very likely be a
  clean new row, not a duplicate — pattern-match to the carried CHS Hamilton/London/Newmarket/
  Mississauga rows).
