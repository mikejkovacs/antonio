# Modality 01 — municipal (lead's own direct sweep)

This file covers candidates the lead finder verified directly (own fetches, this session).
Two sub-agents (declared in the hunt record) are covering: (1) accessibility/inclusion,
camps, accessible parking, vulnerable-person registries across all nine hosts, and (2) a
Pelee deep-dive plus the application-form leg for Windsor's tax deferral, Kingsville's Rec
for All, and Amherstburg/Tecumseh's property-tax relief. Their candidates will be appended to
this file (or a companion `01_municipal_addendum.md`) once they report back and are verified.

---

### Pathway to Potential (P2P) 90% Recreation Discount

- **What it is:** A regional fee-subsidy program that pays 90% of the registration fee for
  organized recreation, culture and arts programs (including day camps and specialty camps of
  at least 5 consecutive days), delivered by each municipality's own recreation department.
  The registrant pays the remaining 10% (plus HST where applicable).
- **Who runs it:** Pathway to Potential (P2P), jointly funded by the City of Windsor and the
  County of Essex; delivered locally by each municipality's recreation/culture department
  (municipal tier). Essex's own page: "P2P... is jointly funded by the City of Windsor and
  County of Essex."
- **Which municipality/municipalities:** Confirmed delivering: City of Windsor, Amherstburg,
  Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh (eight of nine; Pelee not
  published — see Pelee sub-agent report). Terms drift by town (see below).
- **Catchment:** "Windsor-Essex residents" (Amherstburg page); each municipality applies it to
  its own residents.
- **Disability hook:** The City of Windsor's shared eligibility page (P2P Eligibility
  Requirements) lists accepted proof-of-income documents including **"Proof of Ontario Works
  (OW) or Ontario Disability Support Program (ODSP) benefits"** — an ODSP/OW recipient is
  accepted on that basis alone, no separate income test needed. Amherstburg's own application
  FORM (opened, not just the summary page) goes further: **"If a resident is receiving Ontario
  Works (OW), their subsidy will automatically be renewed"** — an auto-qualification /
  auto-renewal provision. The Windsor city-run instance separately gives OW/ODSP recipients "a
  special rate of 15 percent of the program fee for one program per session per person" on its
  own department fees (citywindsor.ca Fees and Discounts page) — a parallel, City-specific
  disability/income hook layered on top of P2P.
- **Ages:** No universal age floor in the regional documents; Windsor's P2P child stream is
  "children up to 17 years of age"; Kingsville's twin instrument (separate candidate below)
  splits under-18 vs 60+.
- **Cost / value:** 90% off program registration fee (participant pays 10% + HST); Windsor
  department discount is 10% (P2P, children ≤17, two programs/session) or 15% (OW/ODSP, one
  program/session).
- **How to apply:** Per municipality — an application form submitted with proof of income to
  the LOCAL recreation department (not a single regional office). Confirmed contacts:
  - **Windsor:** email p2pprogram@citywindsor.ca or call 519-255-1161 (Central Booking Team).
  - **Amherstburg:** Libro Credit Union Centre, 3295 Meloche Rd, N9V 2Y8; phone 519-736-5712;
    email P2P@amherstburg.ca; **downloadable fillable application**:
    `https://media-001-ca.cdn.govstack.com/amherstburg-006-ca/media/hj3enzhq/p2p-fillable-application-rm.pdf`
    (opened in full — 6 pages).
  - **Essex:** 519-776-7336 ext 1052, or web form
    `https://webforms.essex.ca/Recreation-and-Culture/Pathway2Potential-Recreation-Assistance-Program`.
  - **Kingsville:** call the Arena or email programs@kingsville.ca.
  - Other towns per Phase A: LaSalle (Civic Centre 519-969-7770, LICO not MBM — see below),
    Leamington (Nature Fresh Farms Rec Centre), Tecumseh (519-735-4756 x425), Lakeshore
    (519-728-2700).
- **URLs:** all LOADED-OK this session (fresh fetches, 2026-09-14):
  - `https://www.citywindsor.ca/residents/recreation/registration-information/fees-and-discounts` — LOADED-OK (plain curl, 16,211 b)
  - `https://www.citywindsor.ca/residents/social-services/social-policy-and-pathway-to-potential/pathway-to-potential/p2p-programs/eligibility-requirements` — LOADED-OK (r.jina.ai, 5,514 b)
  - `https://www.amherstburg.ca/recreation-and-culture/recreation-and-activities/recreation-fee-assistance-p2p/` — LOADED-OK (r.jina.ai, 25,582 b) — ⚠ Phase A's guessed path `…/en/things-to-do/recreation-fee-assistance-p2p.aspx` is a 404; this is the live path, found via sitemap.
  - `https://media-001-ca.cdn.govstack.com/amherstburg-006-ca/media/hj3enzhq/p2p-fillable-application-rm.pdf` — LOADED-OK (curl, PDF, 6 pp, text-extracted with pypdf)
  - `https://www.essex.ca/play/financial-assistance/` — LOADED-OK (r.jina.ai, 16,443 b)
  - `https://www.kingsville.ca/resident-services/community-grants-and-subsidies/rec-for-all/` — LOADED-OK (r.jina.ai, 6,961 b)
- **Contact:** see "How to apply" above; each is on the page cited.
- **Currency evidence:** Amherstburg's MBM income table ("current as of 2024"); the form
  itself is undated but references "most recent tax base year"; Kingsville's page gives 2025/26
  MBM-derived dollar bands. Windsor's P2P eligibility page has no date stamp but is the live,
  in-nav page (not an archive). Treated as currently operating.
- **Confidence:** high (existence, catchment, disability hook, contact, currency all
  independently confirmed on ≥3 of the eight delivering municipalities' own sites, plus the
  regional eligibility page and one full application-form PDF).
- **Modality + provenance:** Municipal-website sweep (01_municipal); URLs identified from
  Phase A's per-municipality table, re-verified by direct fetch this session; Amherstburg's
  correct URL and its application PDF found via the town's own sitemap.xml after Phase A's
  cited path 404'd.
- **Already carried?:** `grep -i "Pathway to Potential" data/local_resources.csv data/programs.csv` → no hits. No Windsor-area P2P row exists. New.

⚠ **Correction — LICO vs MBM drift, sourced from the FORM not the page (addendum item 4
leg).** Amherstburg's own summary web page states the household-income test is the **Market
Basket Measure (MBM)** ("Household net income is less than Statistics Canada's Market Basket
Measure (MBM) thresholds (current as of 2024)"), and publishes an MBM-labelled dollar table.
But Amherstburg's own **application form PDF**, opened in full, states the opposite standard
in its own eligibility section: **"Household net income is less than Statistics Canada's
Low Income Cut-off (LICO)."** Both are first-party Amherstburg documents; they disagree with
each other, not just with Phase A's earlier LaSalle/Leamington LICO note. A family should be
told "bring your income proof and let the recreation department apply the test" rather than
be given a specific threshold number, since the town's own materials contradict themselves on
which test applies.

---

### Affordable Pass Program (APP) — Windsor-Essex transit fare subsidy

- **What it is:** A 49%-off subsidy on a 30-day Transit Windsor "Smart Pass" (or the local
  equivalent), for low-income Windsor-Essex households, funded by Pathway to Potential and
  sold/administered by each municipality's own transit or recreation department.
- **Who runs it:** P2P (City of Windsor + County of Essex funding); administered locally —
  Transit Windsor (Windsor), Town of LaSalle Civic Centre, Municipality of Leamington
  (Nature Fresh Farms Rec Centre) for Leamington/Kingsville/Essex residents. Not published on
  Amherstburg's or Tecumseh's own sites (per Phase A; Windsor's own APP page directs those
  residents to "contact your local municipal transit department").
- **Which municipality/municipalities:** Windsor, LaSalle, Leamington (+ serves Kingsville and
  Essex residents by referral); Amherstburg and Tecumseh have no published local point of sale.
  Essex, Kingsville, Lakeshore, Pelee have no conventional transit at all (Phase A) so the pass
  itself would only be useful for travel into Windsor/Leamington.
- **Catchment:** "eligible Windsor-Essex residents" (citywindsor.ca APP page).
- **Disability hook:** Proof of OW or ODSP benefits is one of the accepted income documents on
  the SHARED P2P/APP eligibility page (same page as the recreation discount, see above):
  "Proof of Ontario Works (OW) or Ontario Disability Support Program (ODSP) benefits." A
  **Letter of Endorsement** route also exists for an applicant who cannot produce standard
  income documentation — the letter must "indicate the barriers that prevent your client from
  applying to the program," which is a workable route for a family whose disability-related
  circumstances make standard paperwork hard to produce; template:
  `https://www.citywindsor.ca/documents/residents/social-services/social-policy-and-pathway-to-potential/pathway-to-potential/P2P%20Letter%20of%20Endorsement%20template.pdf`.
- **Ages:** Not age-gated by the regional program; "International students, full-time
  post-secondary students and foreign workers are not eligible (exceptions may apply within
  municipalities)."
- **Cost / value:** Windsor: adult 30-day pass $63.00 (vs full ~$123.50 at 49% off), youth
  $43.50 (Phase A figures, not re-verified this session — flag for the extractor/verifier to
  re-check against a live fare page).
- **How to apply:** "Please review the eligibility criteria below before applying... contact
  your local municipal transit department" — **the income test itself is explicitly stated to
  differ by municipality** ("Please note that eligibility criteria may differ across
  municipalities"), so the correct family-facing answer is the phone line for their own town,
  not a single number:
  - Windsor: Transit Windsor, 3700 North Service Road East, N8W 5X2; 311 or 519-944-4111.
  - LaSalle: Civic Centre, 519-969-7770 (per Phase A; uses LICO, not MBM).
  - Leamington (+ Kingsville, Essex residents): Nature Fresh Farms Rec Centre, 249 Sherk St
    (per Phase A; LICO, and the page is stale — see the ⚠ below).
- **URLs:**
  - `https://www.citywindsor.ca/residents/transit-windsor/fares/affordable-pass-program-(app)` — LOADED-OK (r.jina.ai, 15,323 b)
  - `https://www.citywindsor.ca/residents/social-services/social-policy-and-pathway-to-potential/pathway-to-potential/p2p-programs/affordable-pass-program` — LOADED-OK (r.jina.ai, 4,917 b)
  - `https://www.citywindsor.ca/residents/social-services/social-policy-and-pathway-to-potential/pathway-to-potential/p2p-programs/eligibility-requirements` — LOADED-OK (shared with the rec discount, above)
  - `https://www.lasalle.ca/living-in-lasalle/lasalle-transit/affordable-pass-program/` — LOADED-OK (r.jina.ai, 25,993 b; correct path found via sitemap — Phase A's URL guess had 404'd on my probe)
- **Contact:** as above.
- **Currency evidence:** live, in-nav pages, no discontinuation notice; Leamington's page is
  flagged stale by Phase A (still sells passes for the LTW route that ended 2026-04-30) —
  carry the phone number, not the fare table, for Leamington.
- **Confidence:** high on existence/catchment/disability hook (regional eligibility page is
  authoritative and explicit); medium on per-town fare amounts (not independently re-verified
  this session beyond Phase A).
- **Modality + provenance:** 01_municipal sweep; regional eligibility page read directly.
- **Already carried?:** `grep -i "Affordable Pass" data/local_resources.csv data/programs.csv` → no hits. New.

---

### Kingsville Youth Recreation and Culture Fund

- **What it is:** A LOCAL (not P2P) 50%-off recreation-fee fund for Kingsville families whose
  income is just above the P2P threshold — a distinct instrument from Pathway to Potential,
  funded by a municipal fundraiser (the Mayor's Spotlight on Business Golf Tournament) rather
  than the regional P2P budget.
- **Who runs it:** Town of Kingsville (municipal), alongside its P2P "Recreation Assistance
  Program" instance — the two sit on the same page but are legally/financially separate
  programs with different income bands.
- **Which municipality/municipalities:** Kingsville only.
- **Catchment:** "Eligible applicants must be Kingsville residents under 18 years of age."
- **Disability hook:** Shares the same accepted-documents list as P2P, including "Proof of
  Ontario Works (OW) or Ontario Disability Support Program (ODSP) benefits" as an alternative
  income document.
- **Ages:** Under 18 (this fund only; the P2P-twin "Recreation Assistance Program" on the same
  page also serves seniors 60+, but that's the regional program, not this local one).
- **Cost / value:** 50% discount on qualifying recreation program fees. Income band is
  explicitly the layer ABOVE the P2P/MBM cutoff — e.g. for a 1-person household: P2P applies at
  "$27,372 or under," this Fund applies at "$27,373 – $34,216."
- **How to apply:** Call the Arena or email programs@kingsville.ca.
- **URLs:** `https://www.kingsville.ca/resident-services/community-grants-and-subsidies/rec-for-all/` — LOADED-OK (r.jina.ai, 6,961 b); application form `rec-for-all-form-2025-updated-april-2025.pdf` (`media-003-ca.cdn.govstack.com/kingsville-ca/media/cx1m0z5n/...`) — LOADED-OK per sub-agent 2 (200, 221,115 b, 4 pp), not independently re-opened by me but the sub-agent's quotes are internally consistent with the parent page I did read.
- **Contact:** programs@kingsville.ca; Arena phone not printed on this page (call via the
  Town's general recreation line).
- **Currency evidence:** the page names 2025/2026 sponsors ("presenting sponsor... in 2025 and
  2026") — current.
- **Confidence:** high — existence, catchment and disability hook confirmed from the live page;
  the application form (opened by sub-agent 2) confirms the fund is a pure income test — ODSP/OW
  receipt is listed only as ONE of several alternative proof-of-income documents, not a
  disability-status gate ("this narrows the 'ODSP/OW proof accepted' framing to proof of
  INCOME, not a disability-specific track" — sub-agent 2's own caveat, which I accept). The form
  also adds real exclusions not on the summary page: funds are allocated **first-come,
  first-served** and the Town "reserves the right to reject any claim if funding is no longer
  available" and "to limit the number of programs per child"; only Town-approved programs are
  covered. A family can be turned down purely for arriving after the fund is exhausted,
  independent of need.
- **Modality + provenance:** 01_municipal sweep, direct fetch (parent page); application-form
  leg by sub-agent 2, declared model claude-sonnet-5, not independently re-opened by me (time
  budget) but internally consistent with my own read of the parent page and worth flagging to
  the verifier as sub-agent-sourced, one level removed from my own direct verification.
- **Already carried?:** `grep -i "Rec for All" data/local_resources.csv data/programs.csv` → no hits. New.

---

### Essex C.A.R.E. Program (Coordinator Assisted Recreation Experience)

⚠ **This block supersedes my own first-pass version** (written before a sub-agent opened the
Program Guide PDF). My first pass, based on the summary web page alone, wrongly framed the
whole program as free — spot-checked and confirmed wrong by me directly (I fetched the PDF
myself and grepped it; see below). Kept as one corrected block per the project's
both-sides-quoted correction rule, rather than two competing entries.

- **What it is:** A Town of Essex recreation-inclusion program with TWO distinct options: (1) a
  free, family-arranged external support person, or (2) a fee-based Town-staffed 1:1 C.A.R.E.
  facilitator, so a participant with a disability or additional need can take part in Town of
  Essex recreation programs and day camps.
- **Who runs it:** Town of Essex, Culture and Recreation Division (municipal, lower-tier).
- **Which municipality/municipalities:** Town of Essex (Essex Centre, Harrow, Colchester
  North/South catchment).
- **Catchment:** No residency restriction found in the source text (unlike Kingsville's Rec for
  All) — open to anyone registering for a Town of Essex program.
- **Disability hook, quoted:** "You or your child may benefit from a facilitator if: Have a
  physical, visual, hearing, developmental or intellectual disability. Have attention or
  behaviour challenges. Receive support or special education services at school or from a
  community agency." Explicitly for "children, youth, adults or seniors living with
  disabilities or additional needs."
- **Ages:** Not age-restricted in the source; the fee schedule below is written chiefly around
  children's day camps.
- **Cost / value — CORRECTED, both sides quoted:**
  - My first-pass claim (from the summary web page alone): the support "will not be charged
    any additional fees" — read as free across the board.
  - **The Program Guide PDF's actual claim (I opened and grepped the PDF myself,
    `https://essex-ca.govstack.com/media/ehdddlfm/care-program-guide.pdf`, 200, 6,433,216 b, 5
    pp, confirmed verbatim):** "Option #1: External Support... Cost: FREE + cost of
    camp/program" — free ONLY when the family supplies their own external support
    person/mediator. **"Option #2: Town of Essex Inclusion Support... Cost: $350/week for
    support + cost of camp"** for the Town's own 1:1 C.A.R.E. staff facilitator, plus "Day Camp
    Kick-Off Cost: $80 + cost of eight week program." The guide notes "Financial Assistance
    Available" and invites a call, but does not spell out an automatic offset via P2P — a
    family must ask.
  - So: free if you bring your own support person; **$350/week if you need the Town's own
    facilitator.** This is a material, family-facing distinction the summary page alone does
    not carry.
- **Exclusions (evidence-bar test 4 — read past the inclusion framing), quoted from the same
  PDF:** C.A.R.E. facilitators do **not** "have training on physical restraints," "provide
  toileting or personal care" beyond prompting, or perform lifts/transfers — "an individual who
  may require restraint holds or physical interventions requires an external support worker"
  (i.e., is routed OUT of the Town-staffed option). A **"program ready"** gate also applies:
  "All participants must be program ready... If a participant is not showing that they are
  program ready, they may be removed from the program or will be required to provide an
  external support worker."
- **How to apply:** A confidential "Participant Accommodation Form" (day camps) / "Participant
  Intake Form" (web-page wording) must be completed before registering; the participant's spot
  is held during review ("your spot in the program is guaranteed"). An external support person
  (Option #1) needs a Vulnerable Sector Police Record Check (≤12 months, if supporting anyone
  beyond their own family member) and a Mediator Support Form.
- **URLs:**
  - `https://www.essex.ca/play/recreation-programs-and-activities/support-and-inclusion/` — LOADED-OK (r.jina.ai, 4,741 b, and a fuller 78,941 b full-page read)
  - `https://essex-ca.govstack.com/media/ehdddlfm/care-program-guide.pdf` — LOADED-OK (curl, PDF, 5 pp; opened and text-extracted directly by me, confirming the $350/week figure, the restraint/toileting exclusions, and the "program ready" clause verbatim)
  - `https://essex-ca.govstack.com/media/p3hojf1t/behaviour-policy-detaildocx.pdf`, `https://essex-ca.govstack.com/media/ybbc4g3k/mediator-support-agreement.pdf` — linked live from the parent page, not independently byte-verified.
- **Contact:** 519-776-7336 ext 1052 (Assistant Manager, Programs).
- **Currency evidence:** the Program Guide PDF carries no internal revision date, but is the
  live, currently-linked document from the Town's current recreation page as of 2026-09-14.
- **Confidence:** high — first-party town document, opened and quoted directly, internally
  consistent with the web page, and the correction was independently re-verified (not just
  taken on the sub-agent's word).
- **Modality + provenance:** 01_municipal sweep; found via essex.ca sitemap enumeration
  (`support-and-inclusion` slug); the fee/exclusion correction was surfaced by sub-agent 2
  (Pelee/forms sub-agent) and independently re-verified by me against the source PDF before
  being folded in here.
- **Already carried?:** `grep -i "C.A.R.E" data/local_resources.csv data/programs.csv` → hits
  are all unrelated (VON Durham Hospice, a London dental-hygiene service, etc.) — no Essex or
  Windsor-area match. New.

---

### Essex Vulnerable Children Signage Policy

- **What it is:** A municipal traffic-signage program — the Town installs a "Vulnerable
  Children Warning" sign on a residential street where a child with a disability lives, to
  alert motorists.
- **Who runs it:** Town of Essex, Infrastructure Services (municipal).
- **Which municipality/municipalities:** Essex only (this exact instrument; a sibling program
  may exist elsewhere in the area but was not found this session).
- **Catchment:** Town of Essex residential streets (application is per-address).
- **Disability hook, quoted:** "Children under the age of 16 who may be at risk or limited by
  disability (as defined under the Accessibility for Ontarians with Disabilities Act
  ('AODA')." Requires "A physician's statement confirming the disability" as part of the
  application.
- **Ages:** Under 16 at installation; the sign is removed "when the child reaches a specified
  age (sixteen (16) years..." or after a 5-year increment lapses without reconfirmation.
- **Cost / value:** Free (no fee stated); the Town "will acquire the requested warning sign and
  complete the installation."
- **How to apply:** `https://webforms.essex.ca/Infrastructure-Services/Vulnerable-Children-Signage-Application-Form` plus a physician's statement and a written parental acknowledgement (the sign is "no guarantee of...safety"); the family must proactively notify the Town of any relocation or of a "positive change" in the child's impairment (worked example given: cochlear implants for a hearing impairment).
- **URLs:** `https://www.essex.ca/town-hall/accessible-essex/` — LOADED-OK (r.jina.ai, 9,869 b); the policy text sits on this same accessibility-index page, not a separate URL. Webform URL above not independently submitted/tested (form pages of this kind are typically JS-rendered; not fetched separately this session).
- **Contact:** Town of Essex Infrastructure Services (general Town line 519-776-7336; no
  program-specific number printed).
- **Currency evidence:** live in-nav page; no date stamp on the policy text itself — flag for
  the verifier to confirm against a by-law or committee minute if one exists.
- **Confidence:** medium-high — full policy text read and quoted (including the age-out and
  reconfirmation mechanics, which is exactly the kind of operational detail this project
  requires), but the application webform itself was not opened, and I did not find whether any
  other of the nine municipalities runs an equivalent program (a genuine gap, not a swept
  absence — see hunt record).
- **Modality + provenance:** 01_municipal sweep; found via essex.ca sitemap under
  `town-hall/accessible-essex/`, which on a first pass read only as AODA-compliance boilerplate
  — the actual family-facing program is appended at the bottom of that same page, which a
  sweep that stops at the page's own heading ("Why is accessibility important?") would miss.
- **Already carried?:** `grep -i "vulnerable children\|signage" data/local_resources.csv data/programs.csv` → no hits. New.

---

### Essex Fire and Rescue Services — Sensory Support Kits

- **What it is:** Sensory/communication-support kits (sensory and fidget tools, communication
  aids) carried on every Essex fire truck, developed with Autism Canada, to help firefighters
  support someone with autism spectrum disorder or sensory sensitivities during an emergency
  response.
- **Who runs it:** Essex Fire and Rescue Services (municipal), purchased via the Ontario Fire
  Marshal's Public Fire Safety Council, developed in partnership with Autism Canada.
- **Which municipality/municipalities:** Essex.
- **Catchment:** Anywhere Essex Fire and Rescue responds (all kits "currently installed on all
  fire trucks in the Town of Essex").
- **Disability hook, quoted:** "help firefighters better support individuals who may experience
  sensory overload or face communication challenges during an emergency... to assist
  individuals with autism spectrum disorder (ASD), sensory sensitivities and other
  communication or sensory processing needs."
- **Ages:** Not age-gated (any resident encountered during an emergency response).
- **Cost / value:** Free; not something a family applies for in advance — it is an
  equipment/training initiative, not an intake program. (Flag for the verifier: this may be
  better carried as a one-line note inside a broader "Essex Fire and Rescue Services" or
  emergency-preparedness entry than as its own standalone row — a family cannot "apply" for
  it. Recording it here because it is a genuine, sourced, disability-specific municipal
  initiative that the "emergency-services registries" category axis calls for sweeping.)
- **How to apply:** N/A — passive service, not an application-based program.
- **URLs:** `https://www.essex.ca/news/posts/essex-fire-and-rescue-services-introduces-sensory-support-kits/` — LOADED-OK (plain curl --compressed, 66,803 b; r.jina.ai returned nav-only on this page, plain curl got the full article — noted for the tooling record).
- **Contact:** Essex Fire and Rescue Services (general Town line 519-776-7336).
- **Currency evidence:** dated news post (undated in the text I extracted, but is a current
  news item, not an archived page — the Town's own "News and Notices" listing).
- **Confidence:** medium — real, quoted, sourced, but thin as a "service a family can act on"
  (see the cost/value note above); ships as a note, not a full row, pending verifier judgment.
- **Modality + provenance:** 01_municipal sweep; found via essex.ca sitemap under `/news/posts/`.
- **Already carried?:** `grep -i "sensory support kit\|Autism Canada" data/local_resources.csv data/programs.csv` → no hits. New (or fold into an Essex Fire Services entry).

---

### City of Windsor Property Tax Deferral Program (Low Income Seniors or Persons with Disabilities)

- **What it is:** A DEFERRAL (not a cancellation/rebate) of the year-over-year INCREASE in
  property tax for an owner-occupied principal residence in Windsor — the deferred amount is
  interest-free until the property is sold or changes ownership.
- **Who runs it:** City of Windsor, Finance Department, Assessment Division (municipal); under
  Municipal Act, 2001, s.319.
- **Which municipality/municipalities:** Windsor only (the County's own s.319 by-law, a
  separate instrument, covers the seven lower-tier towns — see next candidate).
- **Catchment:** Windsor property owners whose principal residence is in Windsor.
- **Disability hook, quoted:** "A low-income person with disabilities who is/was in receipt of
  assistance paid under the Ontario Disability Support Program Act, 1997 during the base year
  or the subject year" — **qualifies on receipt of ODSP**, no separate means test layered on
  top for the disability stream (the senior stream is the one with the GIS/OW income test).
- **Ages:** No age floor for the disability stream (the "low-income senior" stream is 65+; the
  "low-income person with disabilities" stream has none stated).
- **Cost / value:** The increase only, e.g. worked example: "2024 Final Taxes Levied $1,530,
  2025 Final Taxes Levied $1,595. The increase in taxes is $65" — that $65 is deferred, not the
  whole bill.
- **How to apply:** Annual application, due "on or before the last day of February," relating
  to the previous year's increase; download the **Tax Deferral Application** PDF (opened in
  full, 2 pages) at
  `https://www.citywindsor.ca/documents/city-hall/taxes-and-assessment/Tax-Documents/Tax%20Deferral%20Program%202024%20Application.pdf`;
  submit in person (350 City Hall Square West, Suite 410), by mail, or by email to
  propertytax@citywindsor.ca. **The form itself does not add any narrowing beyond the web
  page** — no asset ceiling, no RDSP clause (RDSP income/withdrawals are not mentioned at all —
  silent, not excluded), no additional disability-definition language; it simply asks the
  applicant to check a box for "LOW INCOME DISABLED PERSON" (self or spouse) and warns that
  documentation (an ODSP confirmation) will be requested afterward — the applicant has 60 days
  to supply it once asked, is NOT required to submit proof at filing, and approval is
  explicitly discretionary, not automatic on receipt of ODSP ("Completion of an application
  does not establish eligibility... All determinations... will be made at the discretion of the
  City of Windsor"). Confirmed independently by a sub-agent's own read of the same PDF, which I
  had already opened myself — the two reads agree.
- **URLs:**
  - `https://www.citywindsor.ca/city-hall/taxes-and-assessment/tax-rebates-and-relief` — LOADED-OK (r.jina.ai, 12,288 b; full page read including the Extreme Poverty/Sickness and Tax Deferral sections)
  - `https://www.citywindsor.ca/documents/city-hall/taxes-and-assessment/Tax-Documents/Tax%20Deferral%20Program%202024%20Application.pdf` — LOADED-OK (curl, PDF, 2 pp, pypdf text-extracted in full — the addendum's required "application form" leg, done)
- **Contact:** 311 or (519) 255-CITY (2489); TTY 711; propertytax@citywindsor.ca.
- **Currency evidence:** "Applications for 2025 tax deferral are due on or before February 28,
  2026" — an active, current-cycle deadline on the live page.
- **Confidence:** high — six-test bar fully met, including the application-form leg.
- **Modality + provenance:** 01_municipal sweep. ⚠ Note for the register: Phase A already
  documented this program's existence and eligibility text from the same web page; I am the
  first to open and quote the application FORM itself, which the project's evidence bar treats
  as a required, separate leg (addendum item 4) — recorded here as new verification, not a
  duplicate candidate.
- **Already carried?:** `grep -i "Tax Deferral" data/local_resources.csv data/programs.csv` →
  hits are London, Hamilton, York, Durham, Niagara, Ottawa, Waterloo, Barrie, Pickering
  instances — all different service areas, no Windsor row. New.

Same page, worth flagging alongside (not a separate row — see note): the **s.357(1)(d.1)
"Extreme Poverty or Sickness" relief** on the same page has a "Sickness" stream with a
disability-adjacent hook — "Prolonged sickness for at least 90 consecutive days... for a
family member that requires the primary income earner to take a leave from work" (requires an
Attending Physician's Form) — this could cover a caregiver who had to leave work for a
disabled family member's prolonged illness. Flagging for the verifier to judge whether this
clears the "income-based program WITH a disability hook" bar (the hook is about the FAMILY
MEMBER's illness reducing the applicant's income, one step removed from the applicant's own
disability) — I did not write it as its own candidate given the fit is arguable, but the full
eligibility text (income table down to $30,526 single-person; CVA ≤ $168,000; max 2 years;
forms: Tax Relief Application + Financial Disclosure Form + Attending Physician's Form) is
captured in the hunt record for the verifier to decide.

---

### County of Essex Tax Assistance Program (property tax relief, seven lower-tier towns)

- **What it is:** A CANCELLATION (not deferral) of the year's property-tax INCREASE for a
  low-income senior or a low-income person with disabilities, binding on the seven lower-tier
  Essex County towns by County by-law, administered locally by each town's own Treasurer.
- **Who runs it:** County of Essex (upper-tier by-law: By-law 04-2004 as amended by By-law
  2021-05, "Essex County Tax Assistance Program"), administered by each lower-tier
  municipality's Treasurer ("'Corporation' means a lower tier municipality within the County of
  Essex").
- **Which municipality/municipalities:** Amherstburg, Essex, Kingsville, LaSalle, Lakeshore,
  Leamington, Tecumseh (the by-law legally binds all seven regardless of whether the town
  publishes a page about it — see the Amherstburg/Tecumseh absence note below). Does NOT apply
  to Windsor (its own deferral, above) or Pelee (single-tier; needs its own instrument — Pelee
  sub-agent report pending).
- **Catchment:** Owner-occupied principal residence in one of the seven towns, "on a continuous
  basis," owned ≥1 year.
- **Disability hook, quoted (from the by-law text, via the County's 2025 Tax Policy report,
  already opened and quoted in full by Phase A — re-cited here, not re-fetched this session):**
  "'Low-income person with disabilities' means a person who is in receipt of an increment paid
  under the Ontario Disability Support Program Act" → **qualifies ON RECEIPT of ODSP**, same
  shape as Windsor's own deferral.
- **Ages:** No age floor for the disability stream (a parallel "low-income senior" stream is
  65+ and on GIS).
- **Cost / value:** The "tax increase" for the year, provided it "exceeds $50"; a cancellation,
  not carried forward as debt (unlike Windsor's deferral).
- **How to apply:** To the LOCAL Treasurer, by "on or before the first day of September" (the
  by-law's own deadline; Kingsville and Leamington's own pages instead say "last day of
  August" — a real deadline drift between the by-law and two towns' restatements of it, already
  flagged by Phase A). Confirmed published, town-by-town (re-verified live this session — see
  URLs): Essex, Kingsville, Lakeshore, LaSalle, Leamington all publish their own page/step guide
  and/or application PDF.
- **URLs (re-verified this session, plain curl --compressed unless noted):**
  - Amherstburg: `https://www.amherstburg.ca/home-and-property/property-taxes/tax-rebate-programs/` — LOADED-OK (r.jina.ai, 4,103 b nav / full body read) — **confirms Phase A: the page lists ONLY a Charity Rebate Program; no low-income/disability tax-assistance program is published here, even though the County by-law binds the Town.** (See the correction/absence note below — a sub-agent is doing a harder eSCRIBE sweep for a hidden form.)
  - County policy PDF citing the by-law text: not re-fetched this session (Phase A opened it in full; re-citing).
- **Contact:** Local Treasurer's office per town (see Phase A's per-municipality table for phone
  numbers — Essex 519-776-7336 x1052 is Recreation, not Treasury; the Treasury contact was not
  independently re-verified this session).
- **Currency evidence:** the County's 2025 Tax Policy report (dated, per Phase A); this
  session's Amherstburg re-fetch is dated today (2026-09-14) and shows no update since Phase A.
- **Confidence:** high on the by-law's binding force and the ODSP-qualifies-on-receipt clause
  (first-party by-law text, already fully quoted by Phase A); medium on Amherstburg/Tecumseh's
  practical answer to a family pending the sub-agent's harder eSCRIBE sweep.
- **Modality + provenance:** Phase A did the primary by-law read; this entry authors it as a
  proper candidate block per the extractor's requirement (Phase A geography files are not
  ingested — addendum item 10/12) and re-verifies the Amherstburg absence live.
- **Already carried?:** `grep -i "Tax Assistance" data/local_resources.csv data/programs.csv` →
  hits are Scugog and Middlesex County (different areas, different by-laws). No Windsor/Essex
  row. New.

⚠ **Verified absence, Amherstburg and Tecumseh — CONFIRMED by a harder sweep (sub-agent 2,
declared model claude-sonnet-5; grain: each town's complete sitemap + its two most plausible
dedicated tax pages, opened in full; method stated below).** Neither town's own site currently
publishes the County s.319 tax-assistance program, even though the by-law legally binds both
("'Corporation' means a lower tier municipality within the County of Essex" — both are named
lower-tier municipalities, unlike single-tier Pelee, see below).
- **Method:** the sub-agent first tried each town's eSCRIBE council-business portal for a
  by-law-register search — found the REAL hosts (Amherstburg uses `calendar.amherstburg.ca`,
  Tecumseh uses `events.tecumseh.ca`; the `pub-<name>.escribemeetings.com` guesses from the
  brief either serve a different/unused instance or are DNS-negative for these two towns), but
  both run a modern Angular/Syncfusion eSCRIBE build where `GetSearchData.asmx` 404s and the
  POST search form is CSRF-token-protected — **recorded honestly as UNPROBED, not blocked**,
  since a bare POST without the token returns a generic shell, not a false zero. Falling back,
  the sub-agent enumerated each town's full sitemap (Amherstburg 484 URLs, Tecumseh 461 —
  matching Phase A's own counts, confirming nothing new has been published since) and opened
  the two most plausible pages on each in full.
- **Amherstburg has a real, dedicated "Tax Rebate Programs" page**
  (`https://www.amherstburg.ca/home-and-property/property-taxes/tax-rebate-programs/`, LOADED-OK — I independently confirmed this page myself this session, see the P2P section above) —
  but it is **CHARITY-ONLY, under the Town's own By-law 05-2004** (a near-miss collision with
  the County's By-law 04-2004 — easy to conflate the two numbers). Amherstburg's "Financial
  Assistance" hub (`town-hall/financial-assistance/`) lists Amherstburg Community Services,
  Basement Flooding Protection Subsidy, Employment Assistance, Recreation Fee Assistance and
  Subsidized Housing — **no tax-relief item at all.**
- **Tecumseh's Taxes page** (`https://www.tecumseh.ca/town-government/taxes/`) is billing
  mechanics only, with sub-pages limited to Property Assessments and School Support — no
  rebate/relief/assistance sub-page exists.
- **What a family should be told:** apply directly to your own Town's Treasurer/tax department
  by the by-law's own deadline ("on or before the first day of September" — use the by-law
  text itself, not a neighbouring town's page, since neither Amherstburg nor Tecumseh publishes
  a deadline of its own), and **cite County By-law 04-2004 as amended by By-law 2021-05 by name
  when calling**, since front-line staff may have no page of their own to point to either.
  Amherstburg Town Hall (general): 271 Sandwich St. South, Amherstburg ON N9V 2A5,
  519-736-0012 — ask for Taxation. Tecumseh Finance/Tax: 917 Lesperance Rd, Tecumseh ON N8N 1W9
  (mailing address from the Taxes page) — ask for Taxation.
- This is not "no help exists" — it is "the County by-law still applies; a family must ask,
  because their own town's website will not tell them, and the one tax-rebate page Amherstburg
  DOES publish is a same-shaped decoy for a different by-law entirely."

---

### City of Windsor "Snow Angels" Volunteer Snow Removal Program

- **What it is:** A free volunteer-matching program that clears City sidewalks in front of an
  eligible resident's home.
- **Who runs it:** City of Windsor (municipal), via 311.
- **Which municipality/municipalities:** Windsor only.
- **Catchment:** City of Windsor sidewalks only ("Clearing of snow from City sidewalks");
  anything beyond that is at the individual volunteer's own discretion, not a program
  guarantee.
- **Disability hook, quoted:** "To qualify to receive the service, you must be: 65 years of age
  or older, or under 65 years of age with a disability. In addition, there must be no
  additional able-bodied adults living at the address."
- **Ages:** Under-65 disability stream has no floor; the alternative stream is 65+.
- **Cost / value:** Free.
- **How to apply:** Call 311, or use "311 Online" and select "Snow Angels Waiting List" for an
  online application. "New registrants will be put on a waiting list and contacted when a
  volunteer becomes available." Already-enrolled residents are not required to reapply
  annually; the City confirms interest before each winter season.
- **URLs:** ⚠ **Phase A's cited URL is now DEAD** —
  `citywindsor.ca/residents/social-services/snow-angels-volunteer-snow-removal-program/snow-angels-residents`
  returns a "Not Found" page (confirmed via WebFetch, 2026-09-14) and a nav-only 200 via plain
  curl (13,517 b, no body text — a nav-only partial render, exactly the addendum's warning
  case). **The live path is under a different section of the site**, found via
  `sitemap.xml`:
  `https://www.citywindsor.ca/residents/roads-sewers-sidewalks/snow-removal/snow-angels-volunteer-snow-removal-program/snow-angels-residents`
  — LOADED-OK (plain curl --compressed, 14,518 b, full body text extracted and quoted above).
  This is a genuine site-restructuring URL move (the "social-services" section was
  reorganized into "roads-sewers-sidewalks"), not a program that ended — flag for the register
  to carry the NEW url and for anyone else on this wave citing the old one to correct it.
- **Contact:** 311 (or 519-255-2489 from outside the city, per the general City pattern).
- **Currency evidence:** live, in-sitemap page at the corrected URL; no discontinuation notice.
- **Confidence:** high (content fully read and quoted at the corrected URL).
- **Modality + provenance:** 01_municipal sweep; URL correction found via
  `citywindsor.ca/sitemap.xml`.
- **Already carried?:** `grep -i "Snow Angels" data/local_resources.csv data/programs.csv` →
  hits are Flamborough/Waterdown and Strathroy-Caradoc (different areas). No Windsor row. New.

---

### Leamington Senior Snow Windrow Removal

- **What it is:** A municipal service clearing the plow-created snow pile ("windrow") from the
  foot of a driveway in urban Leamington.
- **Who runs it:** Municipality of Leamington (municipal).
- **Which municipality/municipalities:** Leamington ("urban Leamington" specifically — not
  stated to cover rural Leamington addresses).
- **Catchment:** Urban Leamington.
- **Disability hook, quoted:** "you must be either a resident over the age of 65 with no person
  under the age of 65 living in the residence, or a resident who is disabled with no person
  living in the residence under the age of 65."
- **Ages:** Under-65 disability stream has no floor; alternative stream is 65+.
- **Cost / value:** Not stated as free on the summary page; the application-form link is named
  **"Senior Snow Removal Application-with-Payment"**, implying a fee applies — this is a
  genuine drift from Phase A's framing (which did not flag a fee) and is worth a verifier
  check before shipping a "free" claim.
- **How to apply:** `https://webforms.leamington.ca/LLS/Senior-Snow-Removal-Application-with-Payment` (web form, not independently submitted/opened — JS-rendered form, flagged for a browser-based follow-up).
- **URLs:** `https://www.leamington.ca/our-community/transportation-and-roads/snow-clearing-and-removal/` — LOADED-OK (r.jina.ai, 4,523 b, full body read).
- **Contact:** Not printed on this specific page; use the Municipality's general line (per
  Phase A, Leamington Recreation is 519-326-5761 x — not independently re-verified for this
  specific department).
- **Currency evidence:** live in-nav page, part of the current Winter Control Policy page
  (which also documents the town's Winter Parking Permit program, an adjacent but not
  disability-specific service, noted for completeness).
- **Confidence:** medium-high — eligibility text fully quoted and confirmed; the "with Payment"
  naming on the application link is a real open question (does NOT match Phase A's framing of
  this as a free service) and should be resolved before the row ships.
- **Modality + provenance:** 01_municipal sweep, direct r.jina.ai fetch.
- **Already carried?:** `grep -i "Windrow" data/local_resources.csv data/programs.csv` → hits
  are Oakville, Burlington, Milton, York, Vaughan, Richmond Hill, Newmarket, Aurora, Whitby
  (all different areas). No Windsor/Essex row. New.

---

### Handi-Transit (Windsor specialized/para transit)

- **What it is:** Pre-booked, curb-to-curb specialized transit for people who cannot use
  conventional Transit Windsor service, requiring a physician-signed application.
- **Who runs it:** "A non-profit organization contracted by the City of Windsor. Handi-Transit
  is not owned and/or operated by Transit Windsor" (quoted from the Transit Windsor 2024–2027
  Accessibility Plan PDF, per Phase A — I did not re-fetch that PDF this session; re-citing
  Phase A's already-verified quote since it is the ONLY first-party source for this body, see
  below).
- **Which municipality/municipalities:** Windsor is confirmed; LaSalle is claimed on the
  healthline record but contradicted by the same record's own eligibility line — genuinely
  unresolved (see below).
- **Catchment:** healthline record (id 40609) states "Area Served: LaSalle and Windsor" but its
  own "Eligibility" field says "Residents of Windsor with physical disability" — **an
  internally inconsistent secondary source**, and Phase A confirmed there is **no first-party
  Handi-Transit website at all** (seven hostnames probed DNS-negative) and it is not mentioned
  on lasalle.ca.
- **Disability hook:** physician-signed application required (eligibility gated on disability,
  not income).
- **Ages:** Not stated.
- **Cost / value:** Not stated in any source found.
- **How to apply:** Phone 519-966-0930; office at 3737 Walker Rd, Windsor (source: the
  Accessibility Plan PDF, per Phase A).
- **URLs:** No first-party URL exists to load — this is the unusual case where the evidence bar
  is met through an official planning document (the municipality's own Accessibility Plan,
  which Phase A opened and quoted) plus a secondary healthline record, rather than the
  provider's own site, because no such site exists.
- **Contact:** 519-966-0930; 3737 Walker Rd, Windsor.
- **Currency evidence:** cited inside a 2024–2027 Transit Windsor Accessibility Plan — current
  planning horizon.
- **Confidence:** medium — existence and contact are solid (a municipal planning document is a
  strong first-party source for the CITY's side of the relationship), but catchment is
  contradictory in the only source that states it, and there is no operator website to resolve
  the contradiction. Ship with the LaSalle eligibility flagged as unconfirmed, per Phase A's
  own instruction.
- **Modality + provenance:** carried over from Phase A's geography pass (item under "trap 2,
  service 2"), authored here as a proper `###` candidate block since Phase A's own file is not
  machine-ingested (addendum item 10).
- **Already carried?:** `grep -i "Handi-Transit" data/local_resources.csv data/programs.csv` →
  no hits. New.

---

---

### Pelee Township — verified absences (rec fee assistance, property-tax relief, snow), by-law-register grain

Sub-agent 2 (declared, model claude-sonnet-5) did a full Pelee deep-dive at my request, going
past Phase A's page-level "not published" note to the actual by-law register and Official
Plan. I have not independently re-opened Pelee's by-law register myself, but the method is
sound (an enumerated register read in full via `wp-json`, not a keyword guess) and the verdict
is consistent with Phase A's own finding, so I am carrying it forward as a verified absence
rather than re-doing the work.

- **Recreation fee assistance — CONFIRMED ABSENT, and structurally so.** Pelee's current
  consolidated **Fees and Charges By-law 2026-10** (`pelee.org/wp-content/uploads/2026/07/2026-10_Consolidated.pdf`,
  read in full) has only a generic, discretionary Council waiver clause (s.3) with no
  income/disability/ODSP/age test, and Pelee's Schedule A has no line for fee-based recreation
  programming at all (only a campground and a marina) — **there is no recreation program to
  discount in the first place**, unlike the other eight municipalities. Grain: the Township's
  entire current fees by-law, read in full.
- **Property-tax relief — CONFIRMED ABSENT, and Pelee has no route at all.** Swept the full
  by-law register, 1997–2026 (via `wp-json/wp/v2/pages/2406`), for any tax-assistance,
  cancellation or s.319-analog instrument: found only routine annual rate-setting by-laws, a
  Legion tax exemption, and a mandatory charities rebate — nothing for an individual low-income
  or disability homeowner. As a **single-tier** municipality Pelee is structurally excluded
  from the County's By-law 04-2004 by that by-law's own definition of "Corporation," so there
  is no parent instrument to fall back on either, unlike Amherstburg/Tecumseh above. **What a
  Pelee family is actually told: nothing published.** The only real options are a generic MPAC
  reassessment appeal (not disability-specific) or writing directly to Council/the Clerk
  (clerk@pelee.ca, 519-724-2931) to ask for relief under the general fee-waiver clause — which
  is scoped to permit/service fees, not property tax, so this is a genuine, sourced gap in the
  landscape, not a research shortfall.
- **Snow clearing — CONFIRMED ABSENT**, cross-checked against the by-law register (no
  snow-removal by-law, formal or informal, 1997–2026) in addition to the page-level search.
- **Four new axes swept on Pelee, per my task:** an accessibility/inclusion page EXISTS
  (`pelee.org/community-2/accessibility/`) but is pure AODA-compliance boilerplate with no
  service, funding or program attached — not a candidate. No disability-support camps (Pelee
  runs no camps of any kind). No accessible-parking program beyond the standard
  province-wide permit (the only municipal parking product is general annual/winter lot
  passes). No vulnerable-person registry — checked directly against the Township's 2025
  Community Safety and Well-Being Plan (41 pp, read in full), zero hits for "registry,"
  "vulnerable person" or "disability" as a named program. One adjacent, non-disability-specific
  lead logged but not modelled: the Pelee Island Clinic (Erie Shores Healthcare) offers Meals
  on Wheels, footcare and mental-health supports generally (519-724-2160) — a possible thread
  for a future seniors/health-access pass, not a Layer 1 candidate on its own.
- **Already carried?:** `grep -i pelee data/local_resources.csv data/programs.csv` → 0 hits (per sub-agent 2). Confirmed clean.

---

---

## Sub-agent 1 candidates — accessibility / inclusion / camps / accessible parking / vulnerable-person registries (all nine municipalities + Windsor Police + county policing)

Sub-agent 1 (declared, model claude-sonnet-5) is COMPLETE. It swept all nine municipal hosts
plus Windsor Police Service for the four axes named in my task (accessibility/inclusion
services, camps with inclusion support, accessible parking, vulnerable-person registries). I
independently spot-checked five of its highest-stakes URLs myself (both Windsor Police registry
pages, the Windsor inclusive-recreation page, the Windsor on-street accessible-parking page, and
the LaSalle VPR page) — all LOADED-OK, matching byte sizes, and for the Windsor VPR page I
re-extracted the body text myself and confirmed its quotes verbatim. Full hunt record folded
into `01_municipal_hunt.md`. 11 candidates below; none were already carried (grep checked below
each, plus my own cross-check of "Vulnerable Persons Registry / Autism Registry / Project
Lifesaver / Inclusive Recreation / Accessible Parking" combined with every one of the nine
municipality names — zero joint hits in `data/`, confirming existing hits for these generic
program-category names all belong to other cities' own rows).

⚠ **Known overlap, by design:** the orchestrator notes the two Windsor Police registries may
also have been found independently by modality `10_axes_c` (the emergency-services-registries
category axis). Per the brief, overlap across finders is cheap and expected — recorded here
without deduplication; the register/critic step resolves duplicates.

### Windsor Police Service Vulnerable Persons Registry

- **What it is:** A voluntary police-held registry letting a caregiver pre-submit a vulnerable
  person's photo, physical description, routines and emergency contacts so officers have
  instant access if the person wanders and goes missing.
- **Who runs it:** Windsor Police Service, in partnership with the Alzheimer Society of
  Windsor-Essex County (provincial-delivered-locally / charity partner).
- **Which municipality/municipalities:** City of Windsor and Town of Amherstburg only.
- **Catchment, quoted:** "At this time, the Vulnerable Person Registry is only accessible to
  those residents who reside within the City of Windsor or Town of Amherstburg."
- **Disability hook, quoted:** "Any person with a form of dementia; Any person having mental
  acuity deficiencies wherein the person cannot appreciate their surroundings and recognize the
  inherent dangers of environmental circumstances they find themselves in; Any elderly person
  who is not medically diagnosed with a form of dementia, but by virtue of a mental infirmity
  causes them to wander and is a safety risk to themselves or others." The middle clause is not
  age-limited and would capture a pre-65 person with an intellectual/developmental disability or
  a cognitive condition who wanders — read for this on purpose, since the program's public
  framing otherwise skews dementia/elderly.
- **Ages:** Not explicitly age-gated in the registry's own definition; framing skews
  elderly/dementia, so a family should not assume automatic fit for a younger person without
  calling first.
- **Cost / value:** Free.
- **How to apply:** Online via `vulnerablepersons.citywindsor.ca` (MyWindsor account/login
  required), or telephone via the Telephone Reporting Unit, (519) 255-6700 ext. 4151 (24/7/365,
  200+ languages via Language Service Associates). Annual re-registration recommended on the
  registrant's birthday. A caregiver must separately call 519-258-6111 (non-emergency) to
  report an actual wandering incident.
- **URLs:** `https://windsorpolice.ca/services/registries` — LOADED-OK; `https://windsorpolice.ca/services/reporting/vulnerablepersonsregistry` — **LOADED-OK, independently re-fetched and body-text re-extracted by me** (11,309 b; every quoted clause above reconfirmed verbatim); portal `https://vulnerablepersons.citywindsor.ca/` — LOADED-OK but is a bare MyWindsor SSO login screen, no public program text on that host (the content lives on windsorpolice.ca).
- **Contact:** (519) 255-6700 ext. 4151 (24/7); non-emergency 519-258-6111 to report wandering.
- **Currency evidence:** page's own CMS "Modified" timestamp 2025-11-03; registries index page
  modified 2026-05-28; both current relative to today (2026-09-14).
- **Confidence:** high — independently re-verified by me, not just taken from the sub-agent.
- **Modality + provenance:** sub-agent 1, via citywindsor.ca's E-Services nav → the portal → a
  search for the real content host, which turned out to be windsorpolice.ca; re-verified by me.
- **Already carried?:** `grep -i "vulnerable persons registry" data/*.csv` combined with
  "windsor"/"amherstburg" → no joint hit. New.

### Windsor Police Service Autism Registry

- **What it is:** A voluntary police-held registry, separate from the general Vulnerable
  Persons Registry, specifically for people with Autism Spectrum Disorder (ASD) — photo,
  physical description, routines, favourite attractions, emergency contacts, plus an optional
  static-cling window/vehicle decal signalling an ASD occupant who may not respond to verbal
  commands.
- **Who runs it:** Windsor Police Service, in partnership with Autism Services Inc.
- **Which municipality/municipalities:** City of Windsor and Town of Amherstburg only.
- **Catchment, quoted:** "At this time, the Autism Registry is only accessible to those
  residents who reside with[in] the City of Windsor or Town of Amherstburg on a voluntary
  basis."
- **Disability hook, quoted:** "gives police quick access to critical information about a
  registered person with autism... an individual with Autism Spectrum Disorder (ASD)."
  Explicitly ASD-specific, no age exclusion stated.
- **Ages:** Not age-gated.
- **Cost / value:** Free; optional window/vehicle decal supplied by Autism Services Inc.
- **How to apply:** Online registration form (linked from the page), or telephone via the
  Telephone Reporting Centre, (519) 255-6700 ext. 4151, 24/7/365, "ALL languages through
  translation services." Annual re-registration required.
- **URLs:** `https://windsorpolice.ca/services/registries` — LOADED-OK; `https://windsorpolice.ca/services/reporting/autismregistry` — **LOADED-OK, independently re-verified by me** (10,311 b, matches sub-agent 1's report).
- **Contact:** (519) 255-6700 ext. 4151.
- **Currency evidence:** CMS "Modified" timestamp 2025-10-30, current.
- **Confidence:** high — same verification chain as the Vulnerable Persons Registry, re-checked
  by me; ASD-specificity removes any exclusion ambiguity.
- **Modality + provenance:** sub-agent 1, found via the windsorpolice.ca Registries index nav.
- **Already carried?:** `grep -i "autism registry" data/*.csv` combined with "windsor" → no
  joint hit. New.

### LaSalle Police Service Vulnerable Persons Registry

- **What it is:** A voluntary registry letting a caregiver submit a vulnerable person's name,
  physical description, photo, medical conditions and emergency contacts to a database used by
  LaSalle police and other emergency services during a crisis.
- **Who runs it:** LaSalle Police Service — LaSalle is the one Essex County lower-tier town
  with its own municipal police service (not OPP, not the Windsor contract).
- **Which municipality/municipalities:** Town of LaSalle only.
- **Catchment:** LaSalle Police Service's own jurisdiction (the Town of LaSalle).
- **Disability hook, quoted:** "Vulnerable persons are defined as individuals who, due to a
  medical, mental health, cognitive, or physical condition, may display behaviours that put
  them at risk, including wandering, inability to communicate, or fear of strangers" — broader
  than Windsor's registry, explicitly including cognitive/physical conditions, no age
  exclusion.
- **Ages:** Not age-gated.
- **Cost / value:** Free.
- **How to apply:** Online form at `https://forms.lasalle.ca/LaSalle-Police-Service/Vulnerable-Persons-Registry`, or contact the Community Resource Officer for help filling it out.
- **URLs:** `https://www.lasalle.ca/living-in-lasalle/lasalle-police-service/vulnerable-persons-registry/` — **LOADED-OK, independently re-fetched by me** (94,459 b, exact match to sub-agent 1's byte count); form URL — LOADED-OK (per sub-agent 1, not independently re-opened by me).
- **Contact:** LaSalle Police Department (519) 969-5210 ext 2031; clo@lasallepolice.ca
  (Community Resource Officer).
- **Currency evidence:** the live, working online submission form is itself currency evidence
  (a defunct program would not maintain a working intake form); no separate dated news artifact
  found — flagged by the sub-agent as the one thing keeping this at medium-high, not high.
- **Confidence:** medium-high (per sub-agent 1's own reasoning, which I accept — parent page
  breadcrumb was not separately re-fetched, and there is no explicit dated currency artifact
  beyond the live form).
- **Modality + provenance:** sub-agent 1.
- **Already carried?:** `grep -i "vulnerable persons registry" data/*.csv` combined with
  "lasalle" → no joint hit. New.

### Windsor-Essex Project Lifesaver

- **What it is:** A radio-frequency tracking bracelet (or, alternatively, a Theora Connect GPS
  watch) program for people prone to wandering; caregivers register a loved one, who wears a
  personalized transmitter, and trained police locate them quickly if they go missing.
- **Who runs it:** Windsor-Essex Project Lifesaver, an independent non-profit chapter of the
  international Project Lifesaver program, operating jointly with Windsor Police Service and
  the Essex County OPP detachment (two listed operating addresses — one c/o OPP, Essex; one c/o
  Windsor Police Association, Windsor).
- **Which municipality/municipalities:** Windsor-Essex region-wide by structural evidence (dual
  OPP + Windsor Police Association operating addresses), not a quoted municipality list — treat
  the "all nine" claim as inferred, not stated.
- **Catchment:** Not an explicit list; self-described as serving "the Windsor-Essex community"
  through both regional police services.
- **Disability hook, quoted:** "Our Values — To provide aid to those afflicted with Alzheimer's,
  Autism, Down's syndrome and dementia disorders." A distinct "Autism and Other Related
  Conditions Clients" eligibility track exists (case-by-case) alongside Alzheimer's/Dementia, no
  age floor stated for that track.
- **Ages:** Not age-gated; the Alzheimer's/Dementia criteria read adult-coded ("does not operate
  a motor vehicle," "24 hour supervised care") but the Autism/Other-Conditions track does not.
- **Cost / value:** Tracking bracelet nominally free, but **"due to increased and unprecedented
  demand... we are currently unable to provide tracking bracelets at this time... placed on the
  waiting list."** The Theora Connect GPS watch alternative has a monthly subscription (~$35),
  "the responsibility of the caregiver."
- **How to apply:** "All referrals for Project Lifesaver must come from the police or the
  family following a significant wandering incident."
- **URLs:** `https://www.windsor-essexprojectlifesaver.com/` — LOADED-OK (5,112 b); `/eligibility_criteria.php` — LOADED-OK (4,345 b); also linked and corroborated from `https://windsorpolice.ca/services/project-lifesaver` — LOADED-OK. `/contact_us.php` returned HTTP 409 on two attempts — logged as a real block, not silently skipped; contact recovered from the eligibility page's footer instead.
- **Contact:** OPP side: Jacqueline Winand-Bacon, (519) 723-2491; Windsor Police Association
  side: (519) 969-0510.
- **Currency evidence:** the live waitlist notice is itself evidence of current operation (a
  defunct program would not post an active waitlist), and it is actively linked from
  windsorpolice.ca's current site.
- **Confidence:** medium — real and well-sourced, but the region-wide catchment is inferred
  rather than quoted, and the program is materially constrained (new bracelets on a waitlist) —
  a caveat a family needs.
- **Modality + provenance:** sub-agent 1, found via windsorpolice.ca's Project Lifesaver nav
  link (after a first guessed URL 404'd) plus the org's own site.
- **Already carried?:** `grep -i "project lifesaver" data/*.csv` → no hits. New.

### Town of Essex C.A.R.E. Program — see the corrected block above

Sub-agent 1 independently found and wrote up the same Essex C.A.R.E. Program that I corrected
above with sub-agent 2's fee/exclusion enrichment. Sub-agent 1's own version still asserts "The
support person/facilitator will not be charged any additional fees" for BOTH the Town facilitator
and a family's own support person — **this is the same first-pass error I made myself**, made
independently by both of us from the summary web page alone, and it is corrected by the
Program Guide PDF (the $350/week Town-facilitator fee), which I personally re-verified. Not
duplicated as a second candidate block; recorded here so the register does not silently carry
the uncorrected framing from a second source.

### City of Windsor Inclusive Recreation Programming

- **What it is:** A membership-gated stream of the City's recreation programming built for
  participants with disabilities ("exceptionalities") — smaller group sizes, adapted
  activities, grouping by similar interests/abilities/needs; requires an approved "Inclusive
  Recreation Programming Membership" before registering, separate from ordinary registration.
- **Who runs it:** City of Windsor, Recreation & Culture (Inclusive Programming team).
- **Which municipality/municipalities:** City of Windsor only.
- **Catchment:** City of Windsor recreation system (ActiveWindsor.ca; Centralized Registration
  and Booking Centre; in person at a community centre).
- **Disability hook, quoted:** "The Recreation Department offers inclusive program options for
  individuals with disabilities who want to be involved in recreational programming... an
  opportunity for participants with exceptionalities to socialize and enjoy recreation
  programming." **Exclusion, read on purpose:** not open-enrollment — a participant must first
  be assessed for the Inclusive Membership ("The application will be approved or denied");
  approval is not guaranteed.
- **Ages:** Not age-gated in the source text.
- **Cost / value:** Not stated as a separate membership fee; standard program fees presumably
  apply per program.
- **How to apply:** Complete the "Inclusive Recreation Membership Application Survey"; once
  approved, register for specific Inclusive Programs online, by phone (519-255-1161), or at a
  community centre.
- **URLs:** `https://www.citywindsor.ca/residents/recreation/community-programming/inclusive-recreation-programming` — **LOADED-OK, independently re-fetched by me** (17,521 b, matches sub-agent 1's 17,516 b within normal variance).
- **Contact:** Centralized Registration and Booking Centre, 519-255-1161.
- **Currency evidence:** sibling Day Camps page: "Registration for all school year camps (P.A.
  Day, December Holiday Break and March Break Camps) is now open" — live, current.
- **Confidence:** high — re-verified by me directly.
- **Modality + provenance:** sub-agent 1; found via `citywindsor.ca/sitemap.xml` (this page is
  not reachable from top-level nav crawling — a method note worth carrying forward for future
  Windsor sweeps).
- **Already carried?:** `grep -i "inclusive recreation" data/*.csv` → no hits. New.

### City of Windsor On-Street Residential Accessible Parking Space

- **What it is:** An application-based program reserving a specific on-street parking spot near
  a qualifying resident's home for accessible parking use, for residents with no off-street
  parking option.
- **Who runs it:** City of Windsor, Transportation Planning Division, under Council Resolution
  185/2013.
- **Which municipality/municipalities:** City of Windsor only.
- **Catchment:** City of Windsor streets.
- **Disability hook:** Gated on a valid Ontario accessible parking permit ("The permanent
  Ontario accessible parking permit should be valid for at least six (6) months. No temporary
  accessible parking permits will be accepted.") **Exclusion, read on purpose:** only available
  where "the applicant's property has no off-street parking provided" — and once granted, "the
  space is not reserved specifically for the resident making the application but can be used by
  anyone with a valid MTO Ontario Accessible Parking Permit."
- **Ages:** Not age-gated; follows the provincial permit's own eligibility.
- **Cost / value:** No fee stated; "processing time... is approximately 120 business days,"
  with a follow-up review in 2 years or at the permit's expiry.
- **How to apply:** In person at Transportation Planning, 1266 McDougall Avenue, with a
  completed application, the original MTO permit, proof of residency, and vehicle ownership —
  "do not mail or fax."
- **URLs:** `https://www.citywindsor.ca/residents/traffic-and-parking/on-off-street-parking/accessible-parking` — **LOADED-OK, independently re-fetched by me** (15,806 b, matches sub-agent 1's 15,800 b).
- **Contact:** Traffic Operations Division, 1266 McDougall Street; 311 general, (519) 255-6248
  ext. 0 detailed.
- **Currency evidence:** a named, dated attachment "On-Street Accessible Parking Application
  2025.pdf."
- **Confidence:** high — re-verified by me directly.
- **Modality + provenance:** sub-agent 1, via `citywindsor.ca/sitemap.xml`.
- **Already carried?:** `grep -i "on-street accessible" data/*.csv` combined with "windsor" →
  no joint hit (a Hamilton row, `prog_hamilton_accessible_parking_permit`, exists but is a
  different municipality). New.

### City of Windsor Accessible Parking Permit Privileges (free/discounted municipal parking)

- **What it is:** Citywide privileges for any holder of a valid Ontario accessible parking
  permit: free parking in City-owned paid surface lots regardless of stall used, and meter-free
  on-street "Accessible Permit Parking" at signed locations.
- **Who runs it:** City of Windsor, Traffic Operations / Parking Enforcement.
- **Which municipality/municipalities:** City of Windsor only — the page explicitly warns
  "these privileges may vary for each municipality... you risk receiving a penalty notice" if
  unaware of local by-laws elsewhere.
- **Catchment:** City-owned municipal parking lots and signed on-street locations within
  Windsor; explicitly does NOT extend to municipal parking garages, standard on-street meters,
  or most private lots (still require payment even with a valid permit).
- **Disability hook:** Built on holding a valid Ontario Accessible Parking Permit or veteran
  (poppy) plate.
- **Ages:** Not age-gated; follows the provincial permit.
- **Cost / value:** Free parking (time limits apply, e.g. 3 hours) in City-owned paid surface
  lots and free use of signed commercial loading zones; garages/meters/private lots still cost
  money even with a permit.
- **How to apply:** No application — automatic privilege on displaying a valid permit or plate.
- **URLs:** `https://www.citywindsor.ca/residents/traffic-and-parking/parking-enforcement/accessible-parking-permits-and-veteran-plates` — LOADED-OK per sub-agent 1 (16,284 b), not independently re-opened by me (time budget) but consistent with the sibling on-street page I did re-verify.
- **Contact:** 311 general; (519) 255-6248 ext. 0 (Traffic Operations, per the sibling page).
- **Currency evidence:** references the currently-operating "Passport Parking Canada app" as
  the City's live payment method — a specific, checkable, currently-branded integration.
- **Confidence:** high (per sub-agent 1; not independently re-opened by me, one level removed
  from my own direct verification, flagged for the record).
- **Modality + provenance:** sub-agent 1, via `citywindsor.ca/sitemap.xml`.
- **Already carried?:** `grep -i "accessible parking" data/*.csv` combined with "windsor" → no
  joint hit. New.

### Municipality of Lakeshore Inclusive/Integrated Recreation Services (camp support persons)

- **What it is:** A camp inclusion-support route — Lakeshore Recreation partners with two named
  community organizations to provide a support person for a child with a disability attending a
  Lakeshore day camp at the Atlas Tube Recreation Centre, at no extra charge for the support
  person.
- **Who runs it:** Municipality of Lakeshore Recreation Services, with Windsor-Essex Children's
  Aid Society and Family Respite Services Windsor-Essex.
- **Which municipality/municipalities:** Municipality of Lakeshore only (Atlas Tube Recreation
  Centre).
- **Catchment, quoted:** "Lakeshore Recreation partners with Windsor-Essex Children's Aid
  Society and Family Respite Services to provide support persons available to assist children
  in day camp programs at the Atlas Tube Recreation Centre."
- **Disability hook:** "People with disabilities are encouraged to participate in their choice
  of recreational activity, at a level of participation suitable to their ability" — the
  support-person route is the concrete mechanism.
- **Ages:** Framed as children/day-camp age band; not stated as extending to adult programming.
- **Cost / value:** "Regular registration fees apply to all participants; support staff are not
  charged to attend" — the child's own camp fee is not waived by this route (a separate,
  non-disability-hooked P2P subsidy exists on the same page for that, correctly NOT written up
  here per the inclusion rule).
- **How to apply:** Call Windsor-Essex Children's Aid Society 519-252-1171 or Family Respite
  Services Windsor-Essex 519-972-9688; once approved, that organization contacts Lakeshore
  Recreation to arrange the support person's attendance.
- **URLs:** `https://www.lakeshore.ca/explore-and-play/activity-guide/accessible-recreation/` — LOADED-OK per sub-agent 1 (103,124 b — matches the byte count I independently captured earlier in this same session for the same URL under a different research thread, a coincidental cross-check I'm noting rather than claiming as a deliberate re-verification).
- **Contact:** Windsor-Essex Children's Aid Society 519-252-1171; Family Respite Services
  Windsor-Essex 519-972-9688; recinfo@lakeshore.ca.
- **Currency evidence:** no explicit "last updated" date visible; page is live and
  nav-consistent with the rest of the current site — sub-agent 1 recommends a follow-up phone
  check before this is fully golden-gated, which I accept.
- **Confidence:** medium-high (per sub-agent 1's own downgrade for the missing dated-currency
  artifact).
- **Modality + provenance:** sub-agent 1, via `lakeshore.ca/sitemap.xml`.
- **Already carried?:** `grep -i "atlas tube\|accessible recreation" data/*.csv` combined with
  "lakeshore" → no joint hit. New.

### Town of Kingsville Sensory Pad at Lakeside Park

- **What it is:** A permanent accessible outdoor play/sensory installation in a public park —
  two accessible chess picnic tables plus educational activity stencils.
- **Who runs it:** Town of Kingsville, with the Rotary Club of Kingsville Southshore.
- **Which municipality/municipalities:** Town of Kingsville only (Lakeside Park).
- **Catchment:** A single physical site, not a townwide program.
- **Disability hook, quoted:** "two accessible chess picnic tables and educational activity
  stencils that help promote physical, mental and social wellness," installed as part of a
  playground-equipment upgrade.
- **Ages:** Not age-gated — an open public park feature.
- **Cost / value:** Free, public amenity.
- **How to apply:** No application — open public access.
- **URLs:** `https://www.kingsville.ca/news/posts/kingsville-opens-new-sensory-pad-at-lakeside-park-this-saturday/` — LOADED-OK per sub-agent 1 (70,045 b, dated "Oct 08, 2025"), not independently re-opened by me.
- **Contact:** Municipal Office, (519) 733-2305, requests@kingsville.ca.
- **Currency evidence:** explicitly dated news article (Oct 08, 2025) describing a permanent
  installation, within the last year of today's date.
- **Confidence:** medium (per sub-agent 1 — this is a NEWS ARTICLE about the opening, not a
  standing amenity page, and the parent Recreation/parks page was not independently fetched to
  confirm the feature is still maintained).
- **Modality + provenance:** sub-agent 1, via `kingsville.ca/sitemap.xml`.
- **Already carried?:** `grep -i "sensory pad\|lakeside park" data/*.csv` → no hits. New.

### Town of Amherstburg Day Camp inclusion accommodation (Recreation Services)

- **What it is:** The Town's own camp inclusion policy — campers with a disability are welcomed
  with accommodations "where/when applicable," and families may bring their own Family Respite
  worker or a social worker to attend camp with the child; the Town does NOT itself provide
  1:1 staffing (unlike Essex's C.A.R.E. program or Windsor's Inclusive Recreation Programming).
- **Who runs it:** Town of Amherstburg, Recreation Services Division (support worker itself
  arranged externally by the family).
- **Which municipality/municipalities:** Town of Amherstburg only (Libro Credit Union Centre).
- **Catchment:** Town of Amherstburg's own Day Camp program (March Break and Summer).
- **Disability hook, quoted:** "The Town of Amherstburg's Recreation Services Division takes
  pride in providing an inclusive programming experience. Every possible effort is made to
  ensure your child is given equal opportunities and accommodations where/when applicable."
  **Exclusion, quoted directly:** "That being said, we cannot provide one-on-one care to
  campers. We do allow for the use of Family Respite and/or a social worker when attending
  camp."
- **Ages:** Camp age band 4–11 years.
- **Cost / value:** Summer Day Camp 2026: "$40/day + $22 Fun Friday fee on Fridays only." No fee
  stated for a family's own support worker attending.
- **How to apply:** "If your child requires assistance during programming, you will need to
  contact the Recreation Supervisor to discuss prior to the first day" — no direct phone/email
  for that specific role was found on this page.
- **URLs:** `https://www.amherstburg.ca/recreation-and-culture/recreation-and-activities/day-camps/` — LOADED-OK per sub-agent 1 (109,674 b), not independently re-opened by me.
- **Contact:** "the Recreation Supervisor" — not resolved to a direct phone/email in this pass;
  the general Recreation line (519-736-5712, confirmed elsewhere in this file for the P2P
  program) is a reasonable fallback but was not confirmed as this specific contact.
- **Currency evidence:** a live, dated "Summer Day Camp 2026" schedule with specific weekly
  themes and dates through mid-August.
- **Confidence:** medium (per sub-agent 1 — the contact channel was not resolved to a
  verifiable phone/email).
- **Modality + provenance:** sub-agent 1, via `amherstburg.ca/sitemap.xml`.
- **Already carried?:** `grep -i "day camp" data/*.csv` combined with "amherstburg" → no joint
  hit. New.

## Sub-agent 1 — verified absences and unresolved leads (not written as candidates)

Carried forward into the hunt record verbatim (see `01_municipal_hunt.md`); summarized here for
the register:

- **Verified absences, grain + method stated per municipality:** Windsor's and Essex's own
  dedicated "accessibility" pages are AODA-compliance-only (the real family-facing services sit
  elsewhere, under Recreation — already captured above); Essex's Emergency Planning page has no
  vulnerable-person/registry content; Kingsville and LaSalle have no accessible-parking
  enhancement beyond a townwide free-parking policy that already covers everyone; LaSalle's and
  Tecumseh's own day-camps pages have no disability-specific inclusion content beyond generic
  staff training; Tecumseh's and Leamington's own "accessibility" pages are AODA-only; Tecumseh
  and Leamington have no discoverable accessible-parking program page at all (sitemap-verified);
  **Pelee: all four axes absent, confirmed via a full 91-page WordPress sitemap enumeration plus
  a full-text keyword sweep of the four most topically relevant pages** — consistent with, and
  independently corroborating, sub-agent 2's separate by-law-register-level Pelee sweep above.
- **Leads that did NOT clear the evidence bar (handed off, not written as candidates):**
  (1) **Lakeshore Sensory Friendly Skates** at the Atlas Tube Recreation Centre — a real 2023
  program (Belle River District Minor Hockey Association) with no corroboration on the current
  activity-guide page; needs a phone check before it's golden-gate-ready. (2) Leamington's camp
  readiness language implies family-arranged 1:1 support is accepted, but no dedicated
  application route or contact was found. (3) **Town of Essex vulnerable-persons registry** — a
  May 2024 CTV News story reported council "moving toward establishing" one (framed around
  power-outage emergency preparedness, not clearly disability-specific); the current Essex
  Emergency Planning page shows no trace of it today — status genuinely unresolved (stalled,
  renamed, or absorbed elsewhere), not a confirmed absence. (4) City of Windsor's "Children
  First" Resource Consultant program (0–6 special needs via licensed child care) and the CMSM
  "Inclusion Network" advisory committee — found but not fully investigated; may already exist
  in Layer 1 as a CMSM/regional row and should be checked there before being re-added.
  (5) **Not swept, explicitly time-boxed rather than silently skipped:** Lakeshore's own
  accessible-parking and vulnerable-persons-registry pages; a full keyword sweep of Kingsville's
  camps page (only partially read); five more citywindsor.ca sitemap hits
  (`accessible-playgrounds`, aquatics-centre accessibility, special-needs housing, Transit
  Windsor's own accessible-service page, and an emergency-preparedness "consider special needs"
  page) were identified but not fetched.
- **"I ran out of search":** sub-agent 1 used 6 WebSearch calls (VPR/LaSalle/OPP-detachment
  disambiguation) before hitting the same tree-wide "200 of 200" exhaustion sub-agent 2 hit; all
  work after that point (the bulk of the sweep — 6 more municipal hosts plus all of Pelee) used
  direct curl + sitemap enumeration only, which it reports as being at least as effective for
  small municipal sites.

---

## Notes for the verifier / register

- Every candidate above is genuinely new for this area (no existing Windsor-area row in
  `data/local_resources.csv` or `data/programs.csv`); this is an onboarding sweep, so that is
  expected, not a finding in itself.
- **Sub-agent 2 (Pelee deep-dive + application-form leg, declared model claude-sonnet-5) is
  COMPLETE and folded in above** — its Pelee absences, the Windsor tax-deferral-form
  enrichment, the Kingsville-form correction, the Amherstburg/Tecumseh verdict, and the Essex
  C.A.R.E. fee correction have all been merged into the relevant candidate blocks and
  independently spot-checked by me (I personally re-opened the C.A.R.E. Program Guide PDF and
  confirmed the $350/week figure and the exclusion clauses verbatim). Its own two files remain
  at `scratchpad/w2_01_municipal/subagent2_findings.md` and `…_subagent2_hunt.md` for the
  record. **Sub-agent 2 reported the shared WebSearch budget as exhausted ("200 of 200") partway
  through Part 2** — it had already finished the search-free bulk of its work by then and
  explicitly flagged "I ran out of search" for the two remaining disambiguation queries
  (confirming the Amherstburg/Tecumseh eSCRIBE host names); this did not block its Pelee or
  form-reading work, which used zero WebSearch throughout.
- **Sub-agent 1 (accessibility/camps/parking/vulnerable-person-registry sweep across all nine
  municipalities, declared model claude-sonnet-5) is COMPLETE and folded in above** (11
  candidates). I independently re-fetched five of its highest-stakes URLs myself (both Windsor
  Police registry pages — re-extracting and reconfirming the body text verbatim, not just the
  byte count — plus the Windsor inclusive-recreation page, the Windsor on-street
  accessible-parking page, and the LaSalle VPR page); the rest I accepted on sub-agent 1's own
  report, one level removed from my own direct verification, and flagged as such per candidate.
  It also independently rediscovered the Essex C.A.R.E. Program and made the same "no fee"
  first-pass error I made myself before sub-agent 2's correction — noted rather than duplicated.
  **Both sub-agents confirm the same tree-wide WebSearch exhaustion** ("200 of 200"); sub-agent
  1 had already used 6 of its own WebSearch calls before hitting it and completed the rest of
  its sweep (6 more municipalities plus all of Pelee) via direct curl/sitemap enumeration alone,
  which it reports as at least as effective for small municipal sites. This modality is now
  complete: 22 total candidates (11 mine, 11 from sub-agent 1, with sub-agent 2's corrections
  folded into 3 of mine), plus the Pelee, Amherstburg and Tecumseh verified absences, plus a
  short list of unresolved leads for a future pass.
