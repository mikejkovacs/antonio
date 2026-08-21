# Durham Region — CMSM social-services money layer
### (A) OW/ODSP discretionary + mandatory special supports · (B) the residential-care / domiciliary-hostel class

Finder: **03_cmsm_sub_ow** (Opus, named by parent). Date: **2026-08-21**. Area: Regional Municipality
of Durham — Service System Manager for **Ajax, Brock, Clarington, Oshawa, Pickering, Scugog, Uxbridge,
Whitby**. Hunt record: `03_cmsm_sub_ow_hunt.md`.

**Headline: the Region publishes NO dollar figures and NO eligibility thresholds for any discretionary
benefit on its public website. The dollar layer exists only inside council budget books, and even there
it is a BUDGET LINE, not a rate schedule.** What I did recover is (a) the Region's own named program
lines and their one-sentence definitions out of the Social Services Business Plan and Budget, (b) a
hard eligibility sentence on the public page, and (c) a first-party, archived Region page establishing
the domiciliary-hostel programme, its disability gate, its operator and its bed count.

---

## (A) THE DISCRETIONARY / SPECIAL-SUPPORTS LAYER

### A1. Ontario Works "Additional Benefits" (Durham Region)

- **What it is:** The bundle of health/other benefits Durham, as the OW delivery agent, adds on top of
  basic financial assistance — dental, drugs, vision, diabetic and surgical supplies, education costs,
  recreation cards, medical transportation, and extended health benefits.
- **Who runs it:** The Regional Municipality of Durham, Social Services Department, Income and
  Employment Supports Division (IESD) — **regional / CMSM**, delivering a provincial programme.
- **Which municipalities:** All eight — Ajax, Brock, Clarington, Oshawa, Pickering, Scugog, Uxbridge,
  Whitby (Durham is the single Service System Manager for social assistance).
- **Catchment, in the source's words:** the page is Durham-wide; the Region describes itself in Report
  2023-SS-5 as *"the Service System Manager (SSM) for Durham region, as selected by the Ontario
  government … responsible for responding to local needs and building system capacity within Early
  Learning and Child Care, Housing and Homelessness, Social Assistance and Employment Services."*
- **Disability hook — THE LOAD-BEARING SENTENCE, quoted verbatim from the page body:**
  > "Depending on your situation, you may be eligible for more benefits through Ontario Works.
  > **To receive additional benefits, you must already be an Ontario Works client.**"
  and, on vision:
  > "Eye examinations: The Ontario Health Insurance Program (OHIP) covers eye examinations for people
  > who are under 20 years of age, or who are 65 years of age or older. **If you are between the ages
  > of 20 to 64, Ontario Works will cover the costs for routine eye examinations once every 24
  > months.**"
  and on medical transport:
  > "If you need transportation funds to attend appointments for medical reasons, such as
  > rehabilitation, routine medical appointments, counselling, etc., you may qualify for additional
  > support with these expenses."
  and on supplies:
  > "If you have a prescription for these items and do not have any other coverage (e.g. from the
  > Canadian Diabetes Association), you may qualify to receive assistance with these costs under
  > Ontario Works."
  and on extended health:
  > "If you no longer qualify for Ontario Works, but you require financial support with medical
  > expenses, extended health benefits may be available for you."
  **This is a NEED/COVERAGE hook, not a disability hook.** Nothing on the page is keyed to disability,
  and nothing on it is keyed to ODSP. See A4 — that is the finding, not a gap in my sweep.
- **Ages:** children 17 and under are auto-enrolled in **Healthy Smiles Ontario** for dental; adults
  "more than 18 years of age … may qualify for assistance with dental coverage"; the vision-exam
  carve-out is explicitly the **20–64** band.
- **Cost / value:** **NOT PUBLISHED. Zero dollar figures on the page.** Every one of the eight panels
  ends in the same sentence — "Contact your Ontario Works Caseworker to learn more about the
  … benefits available to you."
- **How to apply:** you cannot apply for these directly. Route = become an OW client first
  (apply online at ontario.ca, or the provincial OW Intake Unit **1-888-999-1142**, Mon–Fri 8:30–5:00),
  then ask your assigned Durham caseworker.
- **URLs:**
  - `https://www.durham.ca/living-here/ontario-works-social-assistance/additional-benefits/` — **LOADED-OK** (200, 24,967 bytes; all 8 accordion panels present in raw HTML)
  - `https://www.durham.ca/living-here/ontario-works-social-assistance/` — **LOADED-OK** (200, 34,854 bytes)
  - `https://www.durham.ca/living-here/ontario-works-social-assistance/income-and-employment-supports-division-programming/` — **LOADED-OK** (200)
  - `https://www.durham.ca/living-here/ontario-works-social-assistance/supports-in-the-community/` — **LOADED-OK** (200)
  - Broken link ON the Region's own OW page: it points to `https://www.durham.ca/en/living-here/housing-supports.aspx#Program-Eligibility` for the Housing Stability Program — a **legacy `/en/…aspx` path from the pre-Umbraco site**. Live equivalent is `/living-here/housing-and-homelessness/housing-supports/`. Worth carrying so we never store the `/en/` form.
- **Contact:** OW Intake (provincial) toll-free **1-888-999-1142**; Durham Application Centre
  **905-666-6239**, toll-free **1-877-678-6333**, Bell Relay **1-800-855-0511** — all from the
  Ontario Works page body. Regional HQ 605 Rossland Rd. E., Whitby ON L1N 6A3.
- **Currency evidence:** the page carries a live 2025-dated Microsoft-Teams client guide link
  (`/media/dbwpelkd/using-microsoft-teams-for-virtual-meetings-client-guide-accessible.pdf`) and an
  Outlook safelink stamped **2025** in its `data=` parameter, i.e. edited within the last year. The
  programme itself is corroborated as running by the 2024 Business Plan budget line (A3).
- **Confidence:** **HIGH** for existence, categories, routing and the "must already be an OW client"
  gate. **LOW→NONE** for amounts — they are genuinely unpublished.
- **Modality + provenance:** durham.ca sitemap enumeration → raw-HTML accordion extraction.
- **Already carried?** `grep -i durham data/programs.csv data/local_resources.csv` → **no Durham
  program_id or resource_id of any kind.** Comparable rows exist for other areas only
  (`prog_simcoe_discretionary_benefits`, `prog_hamilton_discretionary_emergency_dental`,
  `prog_hamilton_discretionary_denture`). **NEW.**

### A2. Funerals and Burials — Region of Durham

- **What it is:** The Region pays for a basic funeral, burial or cremation for a Durham resident whose
  estate cannot cover it.
- **Who runs it:** Region of Durham, Social Services Department — Social Assistance division.
  **Regional / CMSM.** It is a **named line in the Region's own budget**, not merely a caseworker
  practice.
- **Which municipalities:** all eight.
- **Catchment / eligibility — quoted verbatim from the Region's Proposed 2024 Business Plan and Budget,
  "Major Programs and Services", page 9 of 79:**
  > "**Funerals and Burials** — Assist with the cost of funerals and burials for low-income residents
  > of Durham Region **who are not in receipt of Ontario Works or Ontario Disability Support Program
  > Assistance.**"
  **This is the most useful single sentence I recovered.** It means Durham runs a *separate*
  funeral/burial stream for the NON-recipient low-income population; OW and ODSP recipients are covered
  through the assistance stream instead (see A3 — "Ontario Works Client Benefits … mandatory/
  discretionary supports"). A family answering "is my parent on ODSP covered?" needs both halves.
- **Disability hook:** indirect but real — the eligibility sentence is defined *by reference to* ODSP
  receipt, so a caregiver of an ODSP recipient must be told which of the two doors applies.
- **Ages:** none published.
- **Cost / value:** budget scale only, from the same document's "Financial Details: Summary by
  Program ($,000's)" table for Social Assistance: the Funerals & Burials line runs **~$275K gross
  expense, ~$(101)K other funding, ~$174K net** in both the 2023 approved and 2024 proposed columns.
  **The per-funeral MAXIMUM is not published anywhere I could reach** — not on durham.ca, not in the
  budget book, not in any HSSC agenda item 2022-12→2026-06.
- **How to apply:** **before the funeral takes place**, through Durham Social Services; the funeral
  home normally coordinates. A third-party funeral-director page (Sensible Choice Cremation) states:
  > "Durham Region offers funeral, burial, and cremation assistance through Ontario Works for residents
  > in financial need … **applications must be made before the funeral. Durham assesses the estate
  > before approving coverage.**"
  and gives **1-800-372-1102 or 905-666-6240** as the route. **Treat the phone numbers as MEDIUM** —
  1-800-372-1102 is the Region's own switchboard (confirmed on the archived Region page in B1), but
  905-666-6240 is corroborated only by the funeral home.
- **URLs:**
  - `https://pub-durhamregion.escribemeetings.com/FileStream.ashx?DocumentId=3421` — **LOADED-OK**
    (200, 4,046,774 bytes, 141pp; "Agenda Package - Health and Social Services Committee_Mar07_2024.pdf";
    the Proposed 2024 Business Plan and Budget begins ~p.63, the quoted line is on package p.71)
  - `https://pub-durhamregion.escribemeetings.com/FileStream.ashx?DocumentId=1004` — **LOADED-OK**
    (200, 5,738,345 bytes, 141pp; HSSC Mar 09 2023 package; the same two lines appear on package
    pp.78 and 88 in the **2023** Business Plan — i.e. the wording is stable across two budget years)
  - `https://www.sensiblechoice.ca/social-services` — **LOADED-OK** (200, 41,242 bytes) — third-party
  - `https://www.durham.ca/health-and-wellness/deceased-management/` — **LOADED-OK** (200) but
    **NOT this programme**: it is Health Department regulatory content (disinterment notification,
    corpses with named communicable diseases). Recorded so it is not mistaken for a benefit page.
- **Contact:** Region switchboard **905-668-7711 / 1-800-372-1102**; 605 Rossland Rd. E., Whitby.
- **Currency evidence:** the line appears in the **2023** budget book AND the **2024** budget book,
  both council-tabled and dated. `funeral` returns 25 documents and `burial` 30 in the eSCRIBE
  corpus, the most recent being the **11 December 2025** Special Committee of the Whole (the 2026
  budget meeting) — so the line survives into the 2026 budget.
- **Confidence:** **HIGH** that the programme exists and that the quoted eligibility sentence is the
  Region's own words. **LOW** on the rate table (unpublished) and MEDIUM on the intake phone.
- **Modality + provenance:** eSCRIBE `GetSearchData.asmx` single-token search (`funeral`) → HSSC
  agenda packages → local pypdf extraction.
- **Already carried?** No Durham row. Sibling rows exist for other areas: `prog_halton_funeral_burial`,
  `prog_toronto_funeral_burial`, `prog_york_funeral_burial`, `prog_hamilton_funerals`. **NEW.**

### A3. "Ontario Works Client Benefits" — the budget line that IS the discretionary layer

- **What it is:** the Region's own budget name for the money that flows to OW clients, and the only
  place the Region uses the word "discretionary" about client benefits.
- **Quoted verbatim, Proposed 2024 Business Plan and Budget, "Major Programs and Services", p.9 of 79:**
  > "**Ontario Works Client Benefits** — Provide basic financial assistance which includes basic needs,
  > shelter allowance, **mandatory/discretionary supports** and employment benefits to eligible
  > residents in Durham Region."
  and immediately above it:
  > "**Ontario Works Program Delivery** — Deliver Ontario Works and related programs, in a fiscally
  > efficient, effective and ethically responsible fashion, in accordance with the Ontario Works Act."
- **Cost / value:** in the same Summary-by-Program table the OW Client Benefits line is by far the
  largest Social Assistance item — **~$34.7M gross / ~$(18.6)M subsidy / ~$16.2M net approved 2023**,
  **~$34.1M gross / ~$(14.1)M subsidy / ~$20.1M net proposed 2024.** ⚠ These are read off a
  machine-extracted table whose row labels and numeric columns are stored in separate text runs; I am
  **MEDIUM** on the row-to-label mapping and a verifier should re-read package p.82 of DocumentId 3421
  visually before any figure is carried. The *descriptive* quotes above are HIGH — they are flowing
  prose, not table cells.
- **Confidence:** **HIGH** on the quoted definitions, **MEDIUM** on the dollars.
- **Modality + provenance:** eSCRIBE single-token search `discretionary` (41 documents) → HSSC packages.
- **Already carried?** No Durham row. **NEW (as evidence, not as a shippable row on its own).**

### A4. ⚠ THE ODSP QUESTION — the single most valuable eligibility fact, and it points the OTHER way

My task framed this as "the Region funds discretionary benefits under O. Reg. 134/98 s.59 for BOTH OW
and ODSP recipients … find the exact route." **What Durham actually publishes contradicts that framing,
and the contradiction is itself the finding:**

1. The public page says, unqualified: **"To receive additional benefits, you must already be an Ontario
   Works client."** No ODSP door is offered anywhere on durham.ca.
2. The Region's own budget book defines the funeral/burial line as being **for people "who are not in
   receipt of Ontario Works or Ontario Disability Support Program Assistance"** — i.e. the Region
   explicitly carves ODSP recipients *out* of that line, on the basis that ODSP recipients are served
   through their own programme.
3. `ODSP` appears in **48** eSCRIBE documents but never in an item titled for a benefit schedule; the
   substantive treatment (Report 2023-SS-5, *Basic Income to Support the Economy*) discusses ODSP only
   as a provincial rate, e.g.:
   > "Social assistance recipients also qualify for various benefits that can include basic dental and
   > health benefits, such as prescription eyeglasses, prescription drugs, and medical transportation."
   > "…they will become ineligible for dental and health benefits once their employment earnings exceed
   > their OW or ODSP entitlements."
   That sentence covers recipients of BOTH programmes but does not say who pays or how to ask.
4. Durham DOES serve ODSP recipients in a *different* money line — the **Housing Stability Program**
   says explicitly: *"For recipients of OW/ODSP the HSP Program Assistants will obtain this consent to
   connect with your OW or ODSP caseworker."* So the Region is capable of naming ODSP when it means it,
   which makes its silence on the Additional Benefits page more meaningful, not less.

**DISPOSITION: NOT SETTLED, and it must not be asserted either way from what I have.** The honest
answer for a caregiver today is: *Durham publishes no ODSP route to these benefits; an ODSP recipient
should ask their ODSP caseworker (the provincial office), not Durham's OW line.* Settling it properly
needs a phone call to Durham Social Services — that is a named next step, not a fetch.

### A5. Categories my task expected that Durham does NOT publish — a real, grain-named absence

**Not present anywhere on durham.ca, in the 2,407-URL sitemap, or in any HSSC agenda item 2022-12 →
2026-06:** prosthetics/orthotics (`prosthetic`/`prosthetics`/`orthotic`/`orthotics` = **0 documents each**
in eSCRIBE), ADP co-payment top-ups, hearing aids, moving costs, wheelchair batteries/repairs
(`wheelchair` = 31 documents, all long-term-care equipment procurement, none a client benefit).
Grain: durham.ca content pages + the eSCRIBE agenda corpus. **This is not evidence the benefits are
unavailable** — s.59 discretionary benefits are administered case-by-case and Durham publishes nothing
about them. It is evidence that **the answer for a Durham family is "ask your caseworker", and Antonio
should say exactly that rather than quote another region's rate table.**

---

## (B) THE RESIDENTIAL-CARE / DOMICILIARY-HOSTEL CLASS

### B1. Domiciliary Hostels — Region of Durham (FIRST-PARTY EVIDENCE, but ARCHIVED)

- **What it is:** a per-resident subsidy the Region pays so an adult with a psychiatric or related
  disability can afford room and board in a long-term supervised residence.
- **Who runs it:** the Region of Durham funds it; **Durham Mental Health Services (DMHS)** operated the
  beds. Regional / CMSM funding to a charity operator.
- **Which municipalities:** two locations in Durham Region; the Region's page does not name the towns.
- **Disability hook — quoted verbatim from the Region's own page:**
  > "**Domiciliary hostels provide long-term, supervised shelter for adults with psychiatric or related
  > disabilities, who require supervision of their daily living activities. Residents must be able to
  > live co-operatively with others.**"
- **Scale, quoted verbatim:**
  > "**Funding is provided to Durham Mental Health Services, which operates 13 domiciliary hostel beds
  > at two locations in Durham Region.**"
- **Cost / value, quoted verbatim:**
  > "**The Region of Durham provides financial assistance for hostel residents who are unable to afford
  > room and board costs.**"
  **No per-diem rate and no comfort/personal-needs allowance is stated.** I could not find either.
- **Ages:** "adults". Not further specified.
- **How to apply:** *"For further information about the program, contact Durham Mental Health Services
  at 905-666-0831 or visit their website."*
- **URLs:**
  - `https://web.archive.org/web/20120730112407/http://www.durham.ca/social.asp?nr=/departments/social/housing/emerg/domiciliary_hostels.htm&setFooter=includes/socialHousingFooter.inc`
    — **LOADED-OK** (200, 39,235 chars; the Region's own page, captured **30 July 2012**)
  - The live-site equivalent **does not exist**: no `domicil*` or `hostel*` URL in the current
    2,407-URL durham.ca sitemap.
- **Contact:** DMHS **905-666-0831** (as published by the Region).
- **Currency evidence:** **THIS IS THE WEAK POINT AND I AM NOT PAPERING OVER IT.** The only first-party
  Region source is a **2012** capture. The most recent independent mention is a **24 September 2014**
  blog post by Frontenac Youth Services. **DMHS itself no longer exists as an independent agency — it
  is now "Lakeridge Health, Durham Mental Health Services"** (it appears under exactly that name in the
  live 211 Central Durham index). So the operator survived by merger; whether the funded beds did is
  the open question.
- **Confidence:** **HIGH that the programme existed and that the quoted disability gate is the Region's
  own wording. LOW/UNSETTLED on whether it runs today under any name.**
- **Modality + provenance:** WebSearch (query with "Ontario" appended) surfaced the 2014 Frontenac blog
  → Wayback CDX (`url=durham.ca*&filter=urlkey:.*hostel.*`) surfaced the Region's own archived page →
  Wayback replay read in full.
- **⚠ CORRECTION, both sides quoted.** The Frontenac Youth Services page (2014) states:
  > "There are two domiciliary hostels in Durham Region and **there are 13 hostel beds in each
  > location.**"
  The Region's own page states:
  > "**13 domiciliary hostel beds at two locations**"
  i.e. **13 TOTAL, not 13 each / 26 total.** The third-party page misread the Region. Do not carry 26.
- **Already carried?** No Durham row. Sibling rows in other areas: `prog_hamilton_rcf_subsidy`
  ("Residential Care Facilities Subsidy"), `prog_peel_housing_with_supports`,
  `prog_york_housing_with_supports`. **NEW — but NOT SHIPPABLE until currency is settled.**

### B2. Status today — WHAT I COULD NOT SETTLE, stated at its grain

**I did not settle whether Durham runs a domiciliary-hostel-class programme in 2026.** What I can state,
each with its grain and method:

- **Grain: the live durham.ca content tree (2,407-URL sitemap, enumerated, not searched).**
  No page for domiciliary hostels, residential care, rest homes, room-and-board subsidy or housing with
  supports. Method: sitemap enumeration + keyword scan. **VERIFIED ABSENCE AT THAT GRAIN.**
- **Grain: the Durham Region council/committee agenda corpus, ~2021 (sparse) / Dec 2022 (dense) →
  21 Aug 2026, full text, via the eSCRIBE `GetSearchData.asmx` endpoint.**
  `domiciliary` = **0 documents**. `hostel` = **0**. `hostels` = **0**. Method: single-token full-text
  search, after empirically establishing that the index does NOT support quoted phrases, is OR-matched
  on multi-word queries, and does NOT stem (so both singular and plural were probed).
  **VERIFIED ABSENCE AT THAT GRAIN** — meaning: in four years of council business the Region has not
  used the word "domiciliary" or "hostel" once. That is a strong signal the *name* is retired. It is
  **NOT** proof the *money* is gone: the province folded domiciliary-hostel funding into the Community
  Homelessness Prevention Initiative, and Durham's live budget carries **"Homelessness Prevention
  Program (HPP)"** and **"Regional Investment in Homelessness Supports"** lines that could contain it.
- **Grain: 211 Central's Durham index (`211central.ca/durham-region-search-results/`), keyword search.**
  A `domiciliary` query returns 20 records, none of them a domiciliary hostel — the index is fuzzy and
  the query fell through to home-care agencies. **NOT an absence** — 211central's keyword search
  visibly OR-matches and caps at 20 per page, exactly the documented trap. A proper taxonomy-driven
  enumeration of that index is 02_211index's beat, and **this cell should be handed to that finder.**
- **Successor operator traced and READ — see B4.** The programme did not vanish; it changed hands and
  changed name. What I could NOT settle is **who pays the subsidy today** (Region vs. Ontario Health)
  and whether any Region per-diem survives. That needs a phone call, not a fetch.

### B3. Adjacent lines in the SAME budget table that a residential subsidy could now live inside

From the same "Major Programs and Services" section (Proposed 2024 Business Plan and Budget, pp.8–9),
quoted verbatim — these are the candidate homes for the retired hostel money and each is a real lead:
> "**Regional Investment in Homelessness Supports** — Provide dedicated Regional funding for programs
> focused on assisting people experiencing homelessness, or at risk of becoming homeless."
> "**Homelessness Prevention Program (HPP)** — Manage specific programs designed to assist people
> experiencing homelessness, or at risk of becoming homeless."
> "**Social Investment Fund** — Prevent and reduce the depth of child poverty, support attachment to
> the workforce, provide a means of social inclusion for families and individuals and provide targeted
> community initiatives to enhance social infrastructure."
Neither HPP nor the Regional Investment line is disability-keyed on its face, so neither is shippable
as a disability row without the eligibility prose. Flagged for the verifier.

---

## CROSS-REFERENCES — real Region money-layer programmes I tripped over, on other finders' beats

Recording these so they are not lost; each is HIGH-confidence and read from a live durham.ca body, but
none is my assignment.

- **Housing Stability Program (HSP)** — Region of Durham. Last month's rent deposit + up to two months
  rent/utility arrears. **Published thresholds** (net annual household income): 1 person **< $31,317**,
  2 persons **< $43,149**, 3 persons **< $52,847**, 4 persons **< $61,023**. *"You may only access HSP
  assistance once in a 3-year period for the application you have been approved for."* *"The HSP is
  only available to residents of Durham Region who have lived here for 3 or more months."* Explicitly
  names OW/ODSP recipients: *"For recipients of OW/ODSP the HSP Program Assistants will obtain this
  consent to connect with your OW or ODSP caseworker."* Apply:
  `https://forms.durham.ca/IEHSD/Homelessness/Housing-Stability-Program-Application` or
  **905-666-6239 ext. 3474**. Source `https://www.durham.ca/living-here/housing-and-homelessness/housing-supports/` — **LOADED-OK**.
- **Housing outreach / eviction prevention workers, by municipality** (same page, accordion):
  Ajax-Pickering → **Community Development Council Durham** 905-686-2661 / 1-866-746-3696 ·
  Clarington → **John Howard Society** 905-623-6814 · Oshawa-Whitby → **John Howard Society**
  905-579-8482 · **Scugog, Uxbridge and Brock → Community Living Durham North 905-852-5919** and
  **North House** 705-432-8654 / 1-877-406-8723. The Community Living Durham North entry is a
  developmental-disability agency delivering a *housing* function — a disability-hook record that a
  keyword sweep for "housing" would miss.
- **Supports in the Community** — Region staff physically stationed in five communities:
  **Ajax HUB**, 158 Harwood Ave S. Suite 203, Tue 1:30–4:30 · **Oshawa, Back Door Mission**,
  66 Simcoe St S., Mon–Fri 10–3 · **Uxbridge & Brock, The Nourish and Develop Foundation**,
  16 York St, Cannington, 2nd/4th and 2nd/last Monday 9–4 · **Scugog Memorial Public Library**,
  231 Water St, Port Perry, Tuesdays 10–4. Source `.../supports-in-the-community/` — **LOADED-OK**.
  Note the rural pattern: Brock and Uxbridge are both served out of **Cannington**, not from their own
  town.
- **Homelessness Support line:** `Homelesshelp@Durham.ca`, **905-668-4113 ext. 5510**, toll-free
  **1-800-372-1102 ext. 5510**, or 311 ext. 5510. Regional Street Outreach Team operates **24/7**.
  Mental Health Outreach Program (MHOP, two Social Workers) and Primary Care Outreach Program (PCOP,
  Advanced Care Paramedic + Social Worker) both named. Source `.../homelessness-support-services/` —
  **LOADED-OK**.
- **Community Support Programs (Social Services Dept):** Seniors' Safety Advisor (with DRPS OASIS),
  **Homemakers Program**, and **Adult Day Programs** — the last described as *"supervised social and
  recreational group programming to adults over 18 years with Alzheimer's and related dementia …
  provides respite and information for caregivers."* 18+ and caregiver-facing, so **in scope**, but on
  the main CMSM finder's beat. Source: eSCRIBE DocumentId **4298** ("5.3 Community Supports.pdf",
  HSSC 3 Oct 2024) — **LOADED-OK**, 18pp. The Homemakers eligibility/funding slide is a
  headings-only deck page; the substance is not in the text layer.
- **Broader context worth carrying:** Report **2023-SS-5** *Basic Income to Support the Economy*
  (HSSC 4 May 2023, package DocumentId **1422**, LOADED-OK, 80pp) states the Durham caseloads as of
  Jan 2023: **OW 7,358 cases / 12,835 beneficiaries; ODSP 14,769 cases / 19,952 beneficiaries.**
  ODSP is roughly **twice** the OW caseload in Durham — which is exactly why A4 matters.

### B4. ✅ SUCCESSOR TRACED — Lakeridge Health, Durham Mental Health Services: Residential / Supportive Housing Programs

**This is the live thing a Durham family would actually be sent to, and the lineage back to the 2012
domiciliary hostels is evidenced, not assumed.**

- **What it is:** a tiered set of staffed group homes plus a rent supplement, for adults with serious
  long-standing mental illness who want to live in the community.
- **Who runs it:** **Lakeridge Health, Durham Mental Health Services** — a hospital-integrated
  community mental health service (DMHS merged into Lakeridge Health; `dmhs.ca` now resolves into the
  Lakeridge Health site). **Charity/hospital tier, not municipal.**
- **THE LINEAGE EVIDENCE — three independent joins, all first-party:**
  1. **Same phone number.** The Region's 2012 page gave **905-666-0831** for the domiciliary hostel
     programme. The live 211 Central record for Lakeridge Health DMHS Supportive Housing Services gives
     **"Office 905-666-0831 – General Inquiries."** Same number, fourteen years apart.
  2. **Same eligibility wording.** Region 2012: *"Residents must be able to live co-operatively with
     others."* Lakeridge Health 2026: *"Those who are willing and able to live cooperatively with
     others."*
  3. **Same population and structure.** Region 2012: *"long-term, supervised shelter for adults with
     psychiatric or related disabilities, who require supervision of their daily living activities"*
     … *"13 domiciliary hostel beds at two locations."* Lakeridge Health 2026: staffed congregate
     houses for *"people with serious mental health problems who wish to live in the community."*
- **Which municipalities:** **McKay House is in Whitby** (the only house whose town the page names).
  The others are named but not located: **Scott, Skene, Sims, Ballantyne** (medium support) and
  **Smith, Barlow** (low support). Catchment is Durham Region.
- **Disability hook — quoted verbatim from `lh.ca`, "Residential Programs → Eligibility (Supportive
  Housing)":**
  > "Individuals between the ages of **16 and up** with a **serious, long-standing mental illness**"
  > "Those who are willing and able to live cooperatively with others"
  > "Those who want and need the services we offer"
  > "**The program cannot accommodate individuals who have a significant cognitive/intellectual
  > impairment as a primary diagnosis or who are in need of ongoing medical services**"
  ⚠ **THAT LAST LINE IS THE TRAP THE BRIEF WARNS ABOUT AND IT MUST BE CARRIED.** A programme that looks
  like general disability supportive housing **excludes developmental/intellectual disability as a
  primary diagnosis, and excludes people needing ongoing medical care.** A caregiver of an adult with a
  developmental disability sent here would be turned away. The eligibility prose is the filter, not the
  title.
- **Levels of support — quoted verbatim:**
  > "**High Support** — McKay House, in Whitby, offers the highest level of support. Clients in this
  > program often require help in areas such as daily living skills, problem solving or coping skills,
  > and in accessing needed services. **This home for 15 residents is double staffed 24 hours per day.**"
  > "**Medium Support** — Scott, Skene, Sims and Ballantyne. Next level of the supportive housing
  > program. Clients actively participate in household management and have an increased level of
  > responsibility."
  > "**Low Support** — Smith and Barlow. … clients have the ability to live independently with minimal
  > support. Limited assistance with life skills, household management and crisis management is
  > provided by on site staff during specific hours. After hours emergency support is provided through
  > staffing in our other programs."
  > "**Rent Supplement Program** — The goal of this program is to assist people with mental health
  > challenges to secure housing that is safe and affordable. **A rent supplement, plus housing support,
  > is available.**"
- **Ages:** **16 and up** (per the Lakeridge Health eligibility list; 211 records it as "16 years and
  older"). Squarely inside our 0–65 window.
- **Cost / value — THE CLOSEST THING TO A PER-DIEM ANSWER THAT EXISTS, and it is not a per diem.**
  211 Central's Fees field for this service, quoted verbatim:
  > "Case management and staff support - none; **Complex Care Residential Program and Transitional
  > Supportive Housing rents aligned with social housing rates**, contact for information"
  So the resident pays a **rent geared to social-housing rates**, not room-and-board against a Region
  per-diem. **No comfort / personal-needs allowance is published anywhere.** ⚠ Read this as *the
  charging model has changed*, not as proof the Region stopped contributing — I have no document either
  way.
- **How to apply:** **Central Connect Intake** — **905-440-7534**, toll-free **1-833-392-7363**,
  fax 905-440-7560, email **CentralConnectMHA@lh.ca**; patient self-referral form and health-care
  provider e-referral form both on the page. 211 adds: *"Housing First referrals received through
  Durham Region By-Name List"*, and *"Referral for Complex Care Residential Program and Transitional
  Rehabilitation Housing Program through Ontario Shores Centre for Mental Health Sciences."*
- **URLs:**
  - `https://www.lh.ca/our-services/mental-health-and-addictions/durham-mental-health-services/` — **LOADED-OK** (200, 155,235 bytes; carries the full Residential Programs text above)
  - `https://www.lh.ca/our-services/mental-health-and-addictions/supportive-housing-programs/` — **LOADED-OK** (200, 54,791 bytes) — but it is a **tile page whose panels are EMPTY in the served HTML**; the tiles link onward to the DMHS page anchor. Do not store this URL as the content page.
  - `https://dmhs.ca/` — **LOADED-OK** (200, 155,235 bytes) — resolves to the same Lakeridge Health DMHS body. The legacy domain survives; safe to carry as an alias.
  - `https://211central.ca/record/91355822/` — **LOADED-OK** (200, 14,387 bytes) — full record renders server-side at the `/record/<id>/` path.
  - ⚠ `https://211ontario.ca/...` — **403-equivalent BLOCKED-200**: bare curl returns a 757-byte Cloudflare "Verification" shell, and `r.jina.ai` returns an outright **403** Cloudflare interstitial. **211ontario.ca is unreadable from here; 211central.ca is the readable mirror for Durham.**
  - ⚠ The Supportive Housing tiles link to **`https://lh-016-ca.govstack.com/...`** — a **staging/CMS origin host**. Never store a `govstack.com` URL; the live equivalent is `www.lh.ca`.
- **Contact:** Office **905-666-0831**; Central Connect **905-440-7534 / 1-833-392-7363**;
  mailing address **519 Brock St S, Whitby, ON L1N 4K8**; Director, Community Mental Health &
  Addictions **Sheila Gallagher**, 905-444-3222. Hours Mon–Fri 8:30–4:30. (Address, director and hours
  from the 211 Central record; phones corroborated on both `lh.ca` and 211.)
- **Currency evidence:** 211 Central record **"Last Updated On September 5, 2024"**; the `lh.ca` page is
  on the current Lakeridge Health site with a **© 2026** footer; the Lakeridge Health sitemap carries a
  news post *"Five years, one vision: Lakeridge Health and Durham Mental Health Services mark milestone
  in transforming mental health and addictions care in Durham Region."* **⚠ Per the brief, a 211
  registry is STRONG for existence and catchment but WEAK for currency — the `lh.ca` first-party page
  is what carries currency here, and it does.**
- **Confidence:** **HIGH** for the programme, its houses, its eligibility gate and its intake route.
  **MEDIUM** for the fees line (211-sourced, not first-party). **LOW / UNSETTLED** for whether the
  Region of Durham still funds any part of it.
- **Modality + provenance:** archived Region page (B1) → operator name → Lakeridge Health sitemap
  enumeration (`lakeridgehealth.on.ca/sitemap.xml`, 144KB, redirects to `www.lh.ca` paths) → the DMHS
  service page; cross-read against the 211 Central record found by WebSearch.
- **Already carried?** `grep -i` for Lakeridge / DMHS / Durham Mental Health across
  `data/programs.csv` + `data/local_resources.csv` → **nothing.** **NEW.**

### B5. Also surfaced in the same 211 record — two more residential programmes, both partnered

Recorded because they are the same class and a verifier will want them together. Both quoted from the
211 Central record for Lakeridge Health DMHS Supportive Housing Services:
> "**Complex Care Residential Program** — High support transitional residential program for clients
> reintegrating into the community from the hospital; supports transition to long term care,
> independent living or permanent group living placement · **capacity 12 beds in 3 residential
> locations** · multi-disciplinary complex care support team · hospital support through Transitional
> Case Manager · **in partnership with Ontario Shores Centre for Mental Health Sciences**"
> "**Transitional Rehabilitation Housing Program (TRHP)** — High and medium support, affordable housing
> options for individuals **with low to high risk offences**, who are experiencing significant mental,
> emotional or behavioural challenges … **for patients of Ontario Shores Centre's forensic inpatient
> units** · independent units with intermittent staff support from 2-3 hours daily · congregate
> dwellings with 24/7 housing support and forensic transitional case management · in partnership with
> **Ontario Shores Centre for Mental Health Sciences** and **Canadian Mental Health Association, Durham
> Branch**"
> "**Housing First** — Multidisciplinary team provides intensive case management under housing first
> principles for individuals living with homelessness for **6 months or longer** and experiencing
> mental health issue; contact for information on **VI-SPDAT** assessment and **regional By-Name List**"
Note the gate on TRHP: it is **forensic** — restricted to Ontario Shores forensic inpatients. Another
title-vs-eligibility trap. **Ontario Shores Centre for Mental Health Sciences (Whitby)** and **CMHA
Durham** are both separate in-area bodies a verifier should expect to see again.

---

## FINAL DISPOSITION ON THE TWO ASSIGNED QUESTIONS

**(A) Discretionary / mandatory special supports.** Durham runs them — the Region's own budget book
names *"mandatory/discretionary supports"* inside the **Ontario Works Client Benefits** line and carries
a separate **Funerals and Burials** line. **No amounts, no thresholds and no rate schedule are published
in any surface I could reach**: not on durham.ca (2,407-URL sitemap enumerated), not in any Health and
Social Services Committee agenda item Dec 2022 → Jun 2026 (30 meetings, 147 attachments, 180 items
enumerated), not in the 2023 or 2024 Business Plan and Budget beyond aggregate dollars, and not on any
funeral-industry page. **The correct answer for a Durham family is the routing answer — "ask your
caseworker" — plus the funeral-specific rule that you must apply BEFORE the funeral.**

**(B) Residential-care / domiciliary-hostel class. SETTLED ENOUGH TO ACT ON, WITH ONE OPEN QUESTION.**
Durham **did** run a domiciliary-hostel programme — 13 beds at two locations, funded by the Region,
operated by Durham Mental Health Services, gated on *"psychiatric or related disabilities"* — evidenced
from the Region's **own** archived page. The **name is dead** (zero occurrences of `domiciliary`,
`hostel` or `hostels` in four years of council business, and no such page on the live site). The
**service is alive** under a different owner and a different charging model: **Lakeridge Health, Durham
Mental Health Services Residential Programs** — McKay House (15, Whitby, 24h double-staffed), Scott /
Skene / Sims / Ballantyne (medium), Smith / Barlow (low), plus a Rent Supplement Program, reachable on
the **same 1990s-era phone number**. **OPEN: whether the Region of Durham still pays any part of the
subsidy.** Do not write a `prog_durham_*` municipal per-diem row on this evidence. Do write the
Lakeridge Health DMHS residential programmes as a local provider/programme — with the
developmental-disability exclusion carried verbatim.

---

## CROSS-REFERENCE, added late: the one page that answers recreation fee assistance for all eight towns

`https://www.durham.ca/health-and-wellness/healthy-living/low-cost-and-subsidized-recreation-programs/`
— **LOADED-OK** (200, 29,031 bytes). Linked FROM the OW Additional Benefits recreation panel, so it is
the destination of the Region's own recreation benefit. Its collapsed "Municipal programs" accordion
carries, in the Region's words, the route for **every one of the eight municipalities** — this is
01_municipal's beat but I have it, so it should not be re-walked:
> "**Ontario Works clients can talk to their caseworker to ask about assistance with costs of
> participating in municipal recreation programs.**"
- **Ajax** — "A variety of fee assistance options are based on eligibility and applicants must be Ajax
  residents." Ajax CC 905-427-8811 · Audley RC 905-427-2468 · McLean CC 905-428-7711.
- **Brock** — ⚠ **"No municipal program currently in place. Other partners' subsidy programs are
  available."** Alicia Bagshaw, **705-432-2355 ext. 243**, Alicia.Bagshaw@brock.ca. *This is a
  first-party verified absence WITH a named workaround — exactly the "a universal service is not an
  absence" distinction, in reverse.*
- **Clarington** — **"Residents with a permanent disability who meet the age criteria for a fitness
  facility membership are eligible."** ← an explicit disability hook. 905-623-3379 ext. 2552 ·
  subsidy@clarington.net.
- **Oshawa** — "applicants must have a **net family income no greater than 25 per cent above the low
  income cut off (LICO)**." Service Oshawa 905-436-3311.
- **Pickering** — Amanda Rose, 905-420-4620 ext. 2080 · arose@pickering.ca.
- **Scugog** — partners with many organizations; Community Services 905-985-8698 · recreation@scugog.ca.
- **Uxbridge** — "Funding … available upon request." Amanda Ferraro, 905-852-9181 ext. 400 ·
  aferraro@town.uxbridge.on.ca.
- **Whitby** — "**The Access Program** provides funding for Town of Whitby recreation programs …
  Participants ages 55 and up will have the 55+ Recreation Services Membership included when approved."
Also on that page: **AAARD (Advancing Access to Affordable Recreation in Durham)** — a standing
multi-agency table; and the **Durham Region Child Care Fee Subsidy** →
`/living-here/child-care-and-early-years/child-care-fee-help-subsidy/`.

## Funeral intake numbers — three published, all different, none from durham.ca

| number | published by | note |
|---|---|---|
| **1-800-372-1102** | Region of Durham (own archived page + live homelessness page) | Region switchboard. HIGH. |
| **905-666-6240** | Sensible Choice Cremation | funeral-director page. MEDIUM. |
| **905-428-8982** + toll-free **1-877-678-6333**, Mon–Fri 8am–4pm ("Central Intake") | eco Cremation & Burial (`https://ecofuneral.ca/82/Municipal-Funding.html`, LOADED-OK 200) | the toll-free MATCHES the Region's own OW Application Centre toll-free, which corroborates the local number. MEDIUM-HIGH. |

A verifier should ring one and record the answer; **do not ship three numbers.** Useful process detail
from Basic Funerals (`https://www.basicfunerals.ca/social-services`, LOADED-OK 200), generic to Ontario
municipalities but true of Durham per the "estate is assessed" rule:
> "When a municipality pays for funeral expenses, they receive the Proof of Death Certificates and begin
> their process of recouping losses from the deceased's accounts and/or the CPP Death Benefits. …
> **The funeral home will be unable to provide Proof of Death Certificates to anyone without the
> municipality's permission.**"
That is a real, unpleasant operational consequence a caregiver will hit and nobody tells them.
