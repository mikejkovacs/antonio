# Modality 08_axes_a — assigned axis sweep (Windsor / Essex County / Pelee)

Candidates below, grouped by axis. In progress — re-saved as the sweep continues.

## Axis 1 — Indigenous-specific services

### Caldwell First Nation Employment & Training (ISETP)
- **What it is:** Indigenous Skills & Employment Training Program (ISETP) plus free job-search/resume/interview/employment-counselling services.
- **Who runs it:** Caldwell First Nation, Employment & Training department.
- **Which municipality/municipalities:** Leamington (band office); serves Caldwell members and — explicitly — the general public.
- **Catchment:** Quote: "Caldwell First Nation offers Employment and Training services to the general public that can be accessed for free." Streams (Indigenous Skills Training/Employee Skills Enhancement, Job Creation Partnership, Labour Force Skills Promotion, New Start Program, Business Incentive, Summer Student Incentive) are funding programs limited to members ("Members can increase current skills..."); the free job-search/resume/interview help is open to everyone.
- **Disability hook:** none stated on the page itself — this is a general employment-support program, not disability-specific. Flagging per the axis brief's instruction to enumerate Caldwell's employment services; verifier should judge in/out of scope (routing knowledge vs. row) absent a disability hook.
- **Ages:** not stated (adult employment program).
- **Cost / value:** free.
- **How to apply:** contact Molly Jakob, Employment & Training Education Outreach, (C) 519-329-2416 / (O) 519-322-1766, via the office; web contact form on the page.
- **URLs:** `https://www.caldwellfirstnation.ca/employment--training.html` — LOADED-OK (200, 16,666 b).
- **Contact:** 519-322-1766 (office), 1-800-206-7522 toll-free; 14 Orange Street, Leamington, ON N8H 1P5.
- **Currency evidence:** live page names a current staff person (Molly Jakob) with a direct phone; consistent with the staff-contact-list page (see hunt record).
- **Confidence:** medium (real, live, named contact — but no disability hook on the page; scope call for verifier).
- **Modality + provenance:** Phase A named this department; I fetched the page directly (`/employment--training.html`) to evidence it as its own candidate.
- **Already carried?** `grep -i "Caldwell" data/local_resources.csv data/programs.csv` → 0 hits. New.

### Caldwell First Nation Housing Department
- **What it is:** On-reserve rental housing application/intake run by the Nation's own Housing Coordinator.
- **Who runs it:** Caldwell First Nation, Housing Department.
- **Which municipality/municipalities:** Leamington.
- **Catchment:** Caldwell First Nation members (rental application form; contact for "rental inquiries processes").
- **Disability hook:** none stated on the public page — generic rental housing. No accessible-unit or disability-priority language found. Flagged per the axis instruction to enumerate Caldwell's housing services; likely a scope-out (no disability hook) unless a verifier finds one in the (unread) rental application form itself.
- **Ages:** not stated.
- **Cost / value:** not stated (rental housing; no rent figures published).
- **How to apply:** "Caldwell First Nation Rental Application Form" (linked, PDF, not opened) or the web contact form to Heather Gilliland, Housing Coordinator.
- **URLs:** `https://www.caldwellfirstnation.ca/housing-department.html` — LOADED-OK (200, 10,052 b).
- **Contact:** Heather Gilliland, Housing Coordinator, (226) 936-1047; 14 Orange Street, Leamington, ON N8H 1P5.
- **Currency evidence:** named current staff person with a direct phone number.
- **Confidence:** medium (real and live; disability hook not established).
- **Modality + provenance:** Phase A named this department; I fetched the page directly.
- **Already carried?** 0 hits. New (and likely out-of-scope absent a disability hook — flagged, not shipped as a row candidate).

### Caldwell First Nation Health Department gated programmes (Medical Transportation, Meals On Moccasins, Foot Care Clinics, Healthy Babies Healthy Children, Circle of Care, Early Learning & Child Care/IELCC)
- **What it is:** Six named health/child programmes on the Nation's own site nav and confirmed by staffed roles (Circle of Care Worker ext 1237, Circle of Care Assistant ext 1231, Healthy Minds & Outreach Worker ext 1259, Medical Transport Driver/Health Aide, Community Wellness Worker ext 1260, Jordan's Principle Coordinator ext 1234 — all named individuals with direct extensions/emails on the staff contact list).
- **Who runs it:** Caldwell First Nation, Health Department.
- **Which municipality/municipalities:** Leamington (band office; medical transportation implies wider reach — content not readable, see below).
- **Catchment:** not readable — see below.
- **Disability hook:** Circle of Care (a developmental/family-support program model used across Ontario First Nations) and Healthy Babies Healthy Children both typically carry a disability/developmental-delay hook, but the CONTENT PAGES ARE GATED — see Currency evidence.
- **Ages:** not readable (gated).
- **Cost / value:** not readable (gated).
- **How to apply:** not readable (gated); general office line 519-322-1766 / 1-800-206-7522.
- **URLs:** `https://www.caldwellfirstnation.ca/medical-transportation.html`, `/meals-on-moccasins.html`, `/foot-care-clinics.html`, `/healthy-babies-healthy-children.html`, `/early-learning--child-care-ielcc.html` — each returns **HTTP 302 to `/apps/member/login`** (Weebly members-only portal; confirmed by `curl -D -` showing `location: /apps/member/login` and a `_redirectLocation` cookie echoing the original path back). `/health-department.html` itself LOADED-OK (200) but its programme descriptions are literally "CLICK HERE" stubs pointing at the gated pages. Circle of Care has NO separate nav slug — it appears only as a nav label, not a distinct URL, and is not evidenced beyond the staff role title.
- **Contact:** 14 Orange Street, Leamington, ON N8H 1P5 · 1-800-206-7522 · 519-322-1766 · fax 519-322-1533.
- **Currency evidence:** the STAFF CONTACT LIST (`/staff-contact-list.html`, 200, 15,845 b, fetched 2026-09-14) names a live person, direct extension and direct email for each role tied to these programmes — this is my currency evidence, not the programme pages themselves, which are unreadable.
- **Confidence:** low-medium — existence is well evidenced (named staffed roles), but eligibility, ages, catchment and application route are NOT evidenceable from the public site. This is a "programme is real, operational details are members-portal-gated" finding, not a full six-test pass.
- **Modality + provenance:** Phase A flagged `/medical-transportation.html` as a members-portal stub; I confirmed via `curl -D -` that FIVE health/child pages (not just one) all redirect the same way, and pulled the staff-contact-list corroboration myself.
- **Already carried?** 0 hits for "Caldwell". New — but ships (if at all) as a thin/low-confidence row per addendum's "accepted as proof" caution; a verifier should try phoning before authoring a full row.

### Southwestern Ontario Aboriginal Health Access Centre (SOAHAC) — Windsor Primary Care Clinic
- **What it is:** An Aboriginal Health Access Centre primary-care clinic site serving Windsor, with on-site Child & Youth Outreach, Diabetes Education, Fetal Alcohol Spectrum Disorder (FASD) navigation, Mental Health & Addiction Services, Primary Care, Supporting Aboriginal Seniors at Home (SASH), Tele-Mental Health for Children and Youth, Traditional Healing, and Jordan's Principle.
- **Who runs it:** SOAHAC (Southwestern Ontario Aboriginal Health Access Centre), a registered Aboriginal Health Access Centre; charity.
- **Which municipality/municipalities:** Windsor (clinic address); quote: "We also provide outreach services to the communities of Caldwell First Nation, Eelũnaapéewi Lahkéewiit (Delaware Nation at Moraviantown), and Aamjiwnaang First Nation (Sarnia)" — i.e. explicit outreach into this area's Caldwell First Nation.
- **Catchment:** First Nations, Inuit and Métis people and their families, on- and off-reserve, urban Indigenous community in Windsor (per the org's general "who we serve" language and the Windsor location page).
- **Disability hook:** Fetal Alcohol Spectrum Disorder (FASD) identification/diagnosis/support/education ("First Nations, Inuit and Métis people of all ages, from infant to adult... living with FASD – diagnosed or undiagnosed"); Child & Youth Outreach explicitly does mental-health/addictions and systems navigation for children/youth; Jordan's Principle (children with status/entitled-to-status needing public services, incl. disability-related) is offered at the Windsor site.
- **Ages:** FASD "all ages, from infant to adult"; Child & Youth Outreach = children/youth; Jordan's Principle = children.
- **Cost / value:** not stated as fee-based; health-centre model (free).
- **How to apply:** FASD — email FASD@soahac.on.ca or call 1-877-454-0753 x2125; Jordan's Principle — email JordansPrinciple@soahac.on.ca; general clinic — 519-916-1755.
- **URLs:** `https://www.soahac.on.ca/locations/windsor` — LOADED-OK (200, 10,908 b); `/services/jordans-principle` — LOADED-OK (200, 10,188 b); `/services/fetal-alcohol-spectrum-disorder-services` — LOADED-OK (200, 9,981 b); `/services/child-youth-outreach` — LOADED-OK (200, 9,740 b).
- **Contact:** 1405 Tecumseh Road West, Unit 2, Windsor, ON N9B 1T7 · Tel 519-916-1755 · Fax 519-253-6567.
- **Currency evidence:** live Webflow site (`Last Published: Wed Jul 08 2026`, visible in page source comment), current hours of operation published, direct clinic phone/fax.
- **Confidence:** high for existence/catchment/Jordan's Principle-at-Windsor and FASD-navigation-at-Windsor; **verified absence, narrow grain: full FASD ASSESSMENT/DIAGNOSTIC clinic is NOT yet at Windsor** — quote: "Plans are underway to expand FASD services to Windsor and Waterloo Wellington (Cambridge) sites," and the FASD page's own "Location Availability" list names only Chippewa of the Thames, London, Owen Sound — Windsor is absent from that list despite being named on the Windsor location page's service list. State BOTH: Windsor offers FASD navigation/support (per the Windsor location page) but not yet the diagnostic clinic (per the FASD page itself) — a real internal inconsistency, quoted from both sides per the addendum's correction rule.
- **Modality + provenance:** WebSearch "Indigenous health access centre Windsor Essex Ontario" → eriestclairhealthline.ca listing → first-party soahac.on.ca confirmed directly (healthline record not used as the stored source, per the six-test bar).
- **Already carried?** `grep -i soahac data/local_resources.csv data/programs.csv` → the ORG is already carried as `loc_soahac_waterloo_wellington` / `prog_soahac_jordans_principle`, but that row is the **Waterloo Wellington (Cambridge) site only**. Per the addendum's rule 7 ("a two-region NAME is a claim about the organisation, not any stream it runs" / "check a carried body's CATCHMENT, not only its existence"), **the Windsor site is a NEW site/catchment, not a duplicate** — same org, different location, different municipality served, needs its own row(s) for Windsor's Jordan's Principle + FASD navigation + Child & Youth Outreach.

### Can-Am Indian Friendship Centre of Windsor (CAIFC)
- **What it is:** An Ontario Federation of Indigenous Friendship Centres (OFIFC) member friendship centre, running a broad slate of family/health/housing/employment/justice programmes for the urban Indigenous population of Windsor and Essex County.
- **Who runs it:** Can-Am Indian Friendship Centre (independent charity; OFIFC member since 1981).
- **Which municipality/municipalities:** Windsor (office); catchment stated as "Windsor and Essex County".
- **Catchment:** quote (own site, `/our-history/` and programme pages): "a community driven organization intended to serve the urban Indigenous population within the areas of Windsor and Essex County."
- **Disability hook:** varies by programme (see individual program candidates below); the umbrella organization itself is a general Indigenous family-services agency.
- **Ages:** all ages across its full programme list (children's programmes through elder/senior programmes).
- **Cost / value:** free (community-service agency; no fees found).
- **How to apply:** per-programme; online intake forms at `caifc.ca/intake-form/` and per-programme "Online intake forms" links.
- **URLs:** `https://caifc.ca/` — LOADED-OK (200, 19,185 b); `https://caifc.ca/contact/` — LOADED-OK (200, 15,729 b); full page list enumerated via `https://caifc.ca/wp-json/wp/v2/pages?per_page=100` — LOADED-OK (200), 18 programme pages plus Board/History/Contact/Careers.
- **Contact:** 519-253-3243 · fax 519-253-7876 · admin@caifc.ca · 2929 Howard Ave, Windsor, ON N8X 4W4 · Mon–Fri 9:00 AM – 4:30 PM (contact page) / 9am-5pm (footer — minor drift, both quoted).
- **Currency evidence:** WordPress site with per-page `modified` timestamps via wp-json (most recent programme edits 2021–2023; the intake-forms system is live and linked from every programme page).
- **Confidence:** high (independently verifiable, live, documented catchment, verifiable contact).
- **Modality + provenance:** WebSearch "Can-Am Indian Friendship Centre Windsor Ontario" (Ontario appended) → first-party `caifc.ca` confirmed directly; full page inventory via its own wp-json REST endpoint (no WebSearch cost).
- **Already carried?** `grep -i "Can-Am"` and `grep -i CAIFC` → 0 hits. New.

### CAIFC Life Long Care Program
- **What it is:** A community-support program for off-reserve Indigenous Elders/seniors **and disabled or chronically ill people of all ages** — transportation to medical appointments, a diner's club, friendly visiting, security checks, advocacy with health-care professionals, referrals.
- **Who runs it:** Can-Am Indian Friendship Centre of Windsor.
- **Which municipality/municipalities:** Windsor (office); serves "off-reserve" Indigenous people — reads as Windsor-Essex-wide per the umbrella catchment.
- **Catchment:** quote: "We provide community support services to off-reserve Indigenous Elders/Seniors as well as disabled or chronically ill people of all ages."
- **Disability hook:** explicit — "disabled or chronically ill people of all ages" is named alongside seniors, not folded into a seniors-only frame. In scope for Care Receivers <65 with a disability/chronic illness.
- **Ages:** "of all ages" for the disabled/chronically-ill stream (seniors stream is separate and out of this project's scope).
- **Cost / value:** not stated as fee-based (community support services).
- **How to apply:** "LLC Online intake forms" (linked from the page).
- **URLs:** `https://caifc.ca/life-long-care-program/` — LOADED-OK (200, 16,771 b).
- **Contact:** 519-253-3243 · admin@caifc.ca · 2929 Howard Avenue, Windsor, ON N8X 4W4.
- **Currency evidence:** live page, dated `2021-04-27` modified (wp-json); active volunteer recruitment section on the same page ("If you would like to volunteer your time we would love to hear from you") — suggests an operating, not defunct, program.
- **Confidence:** high.
- **Modality + provenance:** found via CAIFC's own wp-json page list, read in full.
- **Already carried?** `grep -i "Life Long Care"` → 0 hits. New. **Also relevant to the volunteer-transport axis**: this program provides "transportation assistance to medical appointments, errands & shopping" for disabled/chronically-ill clients of all ages — no explicit mobility-aid (wheelchair) statement found on the page; flagged as unconfirmed for wheelchair accessibility.

### CAIFC Indigenous Child & Youth Mental Health and Addictions Program (AYCMHA)
- **What it is:** Confidential mental-health and addictions support for children and youth up to 18, accessible regardless of formal diagnosis.
- **Who runs it:** Can-Am Indian Friendship Centre of Windsor.
- **Which municipality/municipalities:** Windsor (office).
- **Catchment:** quote (page subtitle): "Serving ages 0-18, including their families, in Windsor-Essex County."
- **Disability hook:** mental-health/addictions support explicitly "accessible regardless of a formal diagnosis"; individual & family counselling (with an online option "for County residents"), group programs for children who are "anxious, fearful and having trouble with anger."
- **Ages:** 0–18.
- **Cost / value:** not stated as fee-based.
- **How to apply:** "AYCMHA Online intake forms" (linked).
- **URLs:** `https://caifc.ca/indigenous-child-youth-mental-health-and-addictions-program/` — LOADED-OK (200, 17,011 b).
- **Contact:** 519-253-3243 · admin@caifc.ca · 2929 Howard Avenue, Windsor, ON N8X 4W4.
- **Currency evidence:** live page, `modified 2021-04-29` (wp-json); explicit online-counselling option for "County residents" implies active, area-wide delivery.
- **Confidence:** high (explicit age range + explicit Windsor-Essex County catchment stated in the source's own words).
- **Modality + provenance:** CAIFC wp-json page list.
- **Already carried?** `grep -i "AYCMHA"` and `grep -i "Child.*Youth Mental Health.*Addictions"` → 0 hits. New.

### CAIFC Indigenous Healthy Babies Healthy Children (IHBHC)
- **What it is:** Home-visiting and family-support program to assist Indigenous families with healthy child development up to age 6, with priority access for children at risk.
- **Who runs it:** Can-Am Indian Friendship Centre of Windsor.
- **Which municipality/municipalities:** Windsor (office); serves Indigenous families in the umbrella catchment (Windsor and Essex County).
- **Catchment:** "any Indigenous family that requests the service"; notes families may alternatively access the provincial HBHC program via the local public health unit (WECHU) — i.e. this is the Indigenous-specific parallel stream, not a duplicate of the mainstream program.
- **Disability hook:** quote: "A second important goal is to ensure that children at risk have access to services and support that will address their needs" — developmental-risk screening/referral function; service coordination examples list connecting families to "CAPC, CPNP, Indigenous Headstart, Nurses, Elders" etc.
- **Ages:** up to 6 years (prenatal through age 6).
- **Cost / value:** free; voluntary program.
- **How to apply:** contact the Program Coordinator at ihbhc@caifc.ca.
- **URLs:** `https://caifc.ca/indigenous-healthy-babies-healthy-children/` — LOADED-OK (200, 17,931 b).
- **Contact:** ihbhc@caifc.ca · 519-253-3243 · 2929 Howard Avenue, Windsor, ON N8X 4W4.
- **Currency evidence:** live page, `modified 2023-01-12` (most recently edited page in the whole site per wp-json — recent relative to the rest of the corpus).
- **Confidence:** high.
- **Modality + provenance:** CAIFC wp-json page list.
- **Already carried?** `grep -i IHBHC` and `grep -i "Healthy Babies Healthy Children"` → 0 hits for the Indigenous stream specifically. New.

## Axis 2 — The francophone axis

### Legal finding — O. Reg. 272/25 (French Language Services Act): the CURRENTLY IN-FORCE designated area for County of Essex uses OLD township names, and covers six of nine municipalities
- **What it is:** Not a provider — a regulatory-scope finding that decides which of the nine spine municipalities are legally "designated areas" under s.5(1)(b) of the French Language Services Act, i.e. where provincial government offices/services are LEGALLY REQUIRED to be available in French.
- **Source:** e-Laws REST endpoint `https://www.ontario.ca/laws/api/v2/legislation/en/doc-search/regulation/r25272` — LOADED-OK (200), fetched directly, full text extracted.
- **The finding, quoted, both the currently-effective text AND the future amendment (per the addendum's "quote both sides" rule):**
  - Section 1's Table (in force now — its commencement clause, s.4(1), ties it to a Build Ontario Act trigger already in force plus the regulation's filing date of 2025-11-28): *"9. County of Essex — City of Windsor / Towns of: Belle River and Tecumseh / Townships of: Anderdon, Colchester North, Maidstone, Rochester, Sandwich South, Sandwich West, Tilbury North and Tilbury West."* — this uses PRE-AMALGAMATION (pre-1998/99) place names.
  - Section 2(1) revokes and substitutes a modernized version, but **s.4(2) delays section 2's commencement to "the later of January 1, 2029 and the day this Regulation is filed"** — i.e. **NOT YET IN FORCE as of today (2026-09-14).** The future (2029) text: *"9. County of Essex — City of Windsor / Municipality of Lakeshore / Towns of: Amherstburg, Essex, LaSalle and Tecumseh."*
- **Mapped onto the current nine-municipality spine using Phase A's own alias crosswalk** (Anderdon→Amherstburg; Colchester North→Essex; Maidstone township/Rochester/Tilbury North/Tilbury West/Belle River→Lakeshore; Sandwich West→LaSalle; Sandwich South→Tecumseh; Tecumseh→Tecumseh): **both the current (old-names) and future (2029, modern-names) versions of the regulation designate the SAME SIX of nine municipalities — Windsor, Amherstburg, Essex, LaSalle, Lakeshore, Tecumseh.** **Kingsville, Leamington and Pelee are NOT designated areas under either version** — the 2029 amendment modernizes terminology only, it does not add or drop territory.
- **Disability hook:** none directly — this is a legal-scope finding, not a service, but it directly informs whether "your municipal/provincial office must serve you in French" is TRUE for a Windsor-Essex family, and it is municipality-specific in a way no other source states.
- **Confidence:** high (primary legislative source, both effective and future text read and quoted; my own alias mapping onto Phase A's crosswalk is clearly labelled as inference, not sourced from the regulation itself).
- **Modality + provenance:** e-Laws REST endpoint per the brief's tooling note; zero WebSearch cost.
- **Already carried?** N/A — not a resource/program row; a scope fact for the verifier/author to use when writing `notes` or eligibility language touching French-language service guarantees. Not previously in `data/`.

### O. Reg. 398/93 (French Language Services Act) — designated PUBLIC SERVICE AGENCIES with a Windsor-Essex entry
- **What it is:** The regulation's enumerated list (not a keyword search — the brief requires enumeration) of agencies designated to provide specific programs in French on behalf of named ministries. Two Windsor-Essex entries found by reading the FULL list (`https://www.ontario.ca/laws/api/v2/legislation/en/doc-search/regulation/930398`, LOADED-OK 200, ~66,000-character body parsed in full):
  1. *"75. Clinique juridique bilingue Windsor-Essex/Windsor-Essex Bilingual Legal Clinic in respect of the programs carried out on behalf of the Ministry of the Attorney General."*
  2. *"88.1 Community Support Centre of Essex County in respect of the North Shore meals on wheels and North Shore friendly visiting programs, switchboard, reception and administration carried out on behalf of the Ministry of Health."*
- **Disability hook / importance for item 2:** Community Support Centre of Essex County is the SAME agency Phase A already found running the CareLink medical-transport ride service for Lakeshore/Tecumseh/Essex (§7 of Phase A). **This designation does NOT cover CareLink** — it names only "North Shore meals on wheels and North Shore friendly visiting programs, switchboard, reception and administration." A verifier authoring CSC's row should NOT assume the whole agency is French-designated; only these specific named programs are, per the regulation's own "but only in respect of" pattern used throughout (see e.g. item 86 in the same regulation, a different agency, same pattern).
- **Confidence:** high (primary source, full-text enumeration, not a place-name grep).
- **Already carried?** `grep -i "Community Support Centre of Essex"` → 0 hits in `data/` (CSC Essex is a Phase A lead for another finder to author, per Phase A's bottom line; this FLSA designation is additional evidence for that future row, not a new row of its own).

### Windsor-Essex Bilingual Legal Clinic / Clinique juridique bilingue Windsor-Essex
- **What it is:** A non-profit community legal clinic funded by Legal Aid Ontario, serving low-income individuals in French and English, with an explicit Ontario Disability Support Program (ODSP) and CPP-Disability practice area.
- **Who runs it:** Windsor-Essex Bilingual Legal Clinic (independent non-profit; FLSA-designated per O.Reg 398/93 item 75, above).
- **Which municipality/municipalities:** Windsor (office); catchment "Windsor and Essex County Region" (own site, quoted below) — reads as area-wide, all nine.
- **Catchment:** quote (own site, blc-cjb.com): "We serve individuals with low-income, living in the Windsor and Essex County Region."
- **Disability hook:** explicit. Legal Aid Ontario's own clinic record lists "Ontario Disability Support Program" among its practice areas; the clinic's own site: "We can assist with OW, ODSP, CPP-D, Tenants Rights (Eviction only), Immigration, Affidavits and Notary and some employment law matters."
- **Ages:** not age-restricted (adult legal services; financial-eligibility gated, income disclosure required).
- **Cost / value:** free (Legal Aid Ontario-funded clinic; financial eligibility required — OW/ODSP recipients qualify on income).
- **How to apply:** call 519-253-3526 to explain the issue and determine area of law; walk-ins for intake only Mon/Fri 10am–2pm.
- **URLs:** `https://www.legalaid.on.ca/legal-clinics/windsor-essex-bilingual-legal-clinic/` — LOADED-OK via r.jina.ai (plain curl returned nav-only JS shell; r.jina.ai rendered the full listing — client rotation applied per the brief); `https://www.blc-cjb.com/` — LOADED-OK (200, 9,644 b, plain curl).
- **Contact:** 1770 Langlois Avenue, Windsor, ON N8X 4M5 · Tel (519) 253-3526 · Toll-free (855) 650-9716 · Fax (519) 253-7874 · blc-cjb.com.
- **Currency evidence:** LAO's own clinic-record page (a provincial funder's live directory) plus the clinic's own live site with current-year (2026) C.A.R.E. information-session pages and an active feedback-survey banner.
- **Confidence:** high — independently verifiable on TWO first-party-adjacent sources (LAO funder record + the clinic's own site), documented catchment, explicit disability hook (ODSP/CPP-D), verifiable contact, current operation.
- **Accessibility (from the LAO clinic record, own-source):** "Motor/mobility: Yes · Visual: Yes · Auditory: Yes · A support person: Yes" — the clinic itself states accessibility accommodations, relevant given the population this project serves.
- **Modality + provenance:** found via the O.Reg 398/93 enumeration (item 75) — NOT via WebSearch (budget was exhausted at this point in the run, see hunt record) — then followed to Legal Aid Ontario's own clinic pages (`/more/corporate/contact-legal-aid-ontario/francophone-legal-advice-lines/` → clinic record) and the clinic's own domain.
- **Already carried?** `grep -i "bilingual legal clinic\|blc-cjb\|Windsor-Essex Bilingual"` → 0 hits. New.

### Absence, narrow grain — no "Centre de santé communautaire" (francophone Community Health Centre) physically located in Windsor-Essex
- **Grain:** the healthline's own alphabetical enumeration under "C" for the WindsorEssex region (`alphaListing.aspx?filter=C&region=WindsorEssex`, LOADED-OK 200, 35,416 b) contains no "Centre de santé" entry; O.Reg 398/93's full-text enumeration (read above) lists nine "Centre de santé communautaire..." entries province-wide, none in Essex/Windsor; Csc Providence's and Viamonde's own family-support pages (below) name no health centre either.
- **Method:** enumeration (not keyword search) of the healthline's alphabetical index under C, cross-checked against the regulation's full-text list of designated Centres de santé communautaire, and both French school boards' own "community partners"/family-assistance nav.
- **What this means:** unlike several other Ontario regions (e.g. Ottawa, Sudbury, Hamilton/Niagara — all listed in O.Reg 398/93), Windsor-Essex has **no dedicated francophone Community Health Centre**. Francophone health access in this area runs through mainstream providers (WECHU, hospitals) plus the French-language-designated agencies named above, not a CHC.
- ⚠ **Limitation, not a full verified absence:** the healthline's advancedSearch.aspx page (`https://www.eriestclairhealthline.ca/advancedSearch.aspx?region=WindsorEssex`, LOADED-OK 200) exposes no language-filter parameter in its static HTML — any such filter may be ASP.NET-postback-driven and invisible to a plain GET. I could not run "French as a dimension" as a structured filter over the whole healthline as instructed; I substituted the alphabetical-C enumeration instead and flag the gap rather than absorb it.
- **Confidence:** medium (two independent negative checks — a provincial designation list and a regional directory's own alphabetical index — but the structured French-filter leg was not completed).

### Csc Providence & Viamonde — "Bureau d'assistance aux élèves et aux familles" (Student & Family Assistance Office)
- **What it is:** Each French Catholic and French public board runs its own escalation-path family-support office for parents whose concerns aren't resolved at the teacher/principal level — described as able to connect families "to the right person" and provide "resources and advice," reached after the school and principal.
- **Who runs it:** Csc Providence and CS Viamonde, each independently (board-wide office, not Windsor-Essex-specific — these boards span seven+ service areas).
- **Which municipality/municipalities:** board-wide (Windsor-Essex is one of the areas each board serves, per Phase A's crosswalk).
- **Catchment:** board-wide, not area-specific.
- **Disability hook:** indirect — Viamonde's equivalent page sits directly beside "Besoins particuliers en éducation spécialisée" (special-needs/special-education) in its own nav (`https://csviamonde.ca/services/enfance-en-difficulte`), i.e. special education is a distinct, adjacent service stream, not folded into this generic escalation office. Not evidenced as its own row here — flagged as a Phase B lead for whichever finder covers special-education services.
- **Ages:** K-12 students.
- **Cost / value:** free (board service).
- **How to apply:** contact form / office contact page.
- **URLs:** Csc Providence — `https://www.cscprovidence.ca/apps/pages/Assistance_aux_eleves_et_aux_familles1` — LOADED-OK via r.jina.ai (plain curl gave a nav-only render — JS-driven CMS, same as Phase A found for this host). Viamonde — `https://csviamonde.ca/contact-2-1/bureau-dassistance-aux-eleves-et-aux-familles` — link found, page itself not separately fetched (time-boxed); `https://csviamonde.ca/services/enfance-en-difficulte` — LOADED-OK via r.jina.ai (200, 21,451 b) but its content is board-wide special-education policy prose, not a Windsor-Essex-specific service description.
- **Contact:** not extracted (time-boxed; both are contact-form pages, not phone/address pages).
- **Currency evidence:** live board sites, current nav structure.
- **Confidence:** low — real and board-wide, but thin: no municipality-specific catchment, no direct disability hook on the page itself, contact details not pulled. Flagged as a board-level lead, likely NOT a standalone row (it's routing knowledge for a French-language family with a school-based concern, closer to "how the board works" than a program).
- **Modality + provenance:** found via each board's own home-page nav (r.jina.ai render), reached from Phase A's already-confirmed board URLs.
- **Already carried?** `grep -i "Bureau d'assistance\|assistance aux eleves"` → 0 hits. Likely not worth a row given the thinness above; recorded for completeness of the axis sweep.

## Axis 3 — Emergency-services registries and PSAP accessible-communication status

### Windsor Police Service — Autism Registry
- **What it is:** A voluntary police registry (partnership with Autism Services Inc.) giving officers advance access to emergency contact info, physical description, known routines, and favourite attractions/special needs for a registered person with Autism Spectrum Disorder, plus an optional static-cling window/vehicle decal.
- **Who runs it:** Windsor Police Service, in partnership with Autism Services Inc.
- **Which municipality/municipalities:** quote: "the Autism Registry is only accessible to those residents who reside with the City of Windsor or Town of Amherstburg on a voluntary basis." **Municipal grain, NOT area-wide** — 2 of 9 municipalities only.
- **Catchment:** City of Windsor and Town of Amherstburg residents only.
- **Disability hook:** explicit — Autism Spectrum Disorder (ASD), named in the program's own description.
- **Ages:** not age-restricted on the page (any registered person with ASD).
- **Cost / value:** free; annual re-registration required ("recommended... on the registrant's birthday").
- **How to apply:** online report form (linked button) or Telephone Reporting Centre, (519) 255-6700 ext. 41.
- **URLs:** `https://www.windsorpolice.ca/services/reporting/autismregistry` — LOADED-OK (200, 10,311 b).
- **Contact:** (519) 255-6700 ext. 41 (Telephone Reporting Centre); non-emergency (519) 258-6111.
- **Currency evidence:** live page with a working online-registration flow described step by step; annual re-registration requirement implies active maintenance.
- **Confidence:** high.
- **Modality + provenance:** found via `windsorpolice.ca` home-page nav grep for "registry"/"autism" (no WebSearch — budget exhausted, see hunt record).
- **Already carried?** `grep -i "Autism Registry\|Windsor Police"` → 0 hits. New. **Absence flag, narrow grain:** the other seven municipalities (Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee) are NOT covered by this registry — see the OPP note below for whether an equivalent exists there (unsettled).

### Windsor-Essex Project Lifesaver
- **What it is:** A non-profit that equips at-risk wandering individuals (Alzheimer's, dementia, Autism, Down syndrome, "other special needs requirements") with a personalized radio-tracking wrist transmitter and trains/equips law-enforcement to locate them.
- **Who runs it:** Windsor-Essex Project Lifesaver (independent non-profit), operating jointly through the Windsor Police Association and the Ontario Provincial Police (Essex County detachment) — i.e. area-wide, unlike the Autism Registry above.
- **Which municipality/municipalities:** area-wide — quote: contact addresses given for BOTH "c/o Ontario Provincial Police, 1219 Hicks Rd., Essex, ON" and "c/o Windsor Police Association, 548 Windsor Ave., Windsor, ON" — the two bodies together cover all nine municipalities' policing.
- **Catchment:** "dedicated to assisting and responding to the challenge to caregivers of finding wandering or bolting loved ones."
- **Disability hook:** explicit — quote: "to provide aid to those afflicted with Alzheimer's, Autism, Down's syndrome and dementia disorders" (Our Values); eligibility form asks for medical-doctor confirmation of "Alzheimer's, dementia or another condition that may place them at risk from wandering," no operating a motor vehicle, prior wandering history, no history of violence, acceptance of the wrist transmitter, and level of supervision.
- **Ages:** not age-restricted (any age; eligibility is diagnosis + wandering-risk based, not age based) — in scope for Care Receivers <65 with Autism or another wandering-risk condition, not only Alzheimer's/dementia.
- **Cost / value:** **free** — quote: "Currently, thanks to the generosity of the Alzheimer Society of Windsor & Essex County and private donors, there is no cost for clients enrolled in our Program." Equipment must be returned when no longer needed.
- **How to apply:** Client Registration page (linked); caregiver logs daily battery checks and monthly battery changes once enrolled.
- **URLs:** `https://www.windsor-essexprojectlifesaver.com/index.php` — LOADED-OK (200, 5,112 b); `/program_cost.php` — LOADED-OK (200, 3,622 b); `/eligibility_criteria.php` — LOADED-OK (200, 4,345 b).
- **Contact:** Windsor Police Association c/o 548 Windsor Ave, Windsor, ON N9A 1J5, rderus@windsorpoliceassociation.ca, (519) 969-0510; OPP c/o 1219 Hicks Rd., Essex, ON N0R 1K0, Jacqueline.winand-bacon@opp.ca, (519) 723-2491.
- **Currency evidence:** live current-operations banner on the home page — quote: "due to increased and unprecedented demand for our tracking bracelets, we are currently unable to provide tracking bracelets at this time. If you are interested... you will be placed on the waiting list" — **this is a verified, dated operational constraint (waitlist), not just a static "program exists" page.**
- **Confidence:** high.
- **Modality + provenance:** linked directly from Windsor Police's own Project Lifesaver page (`/services/project-lifesaver`), confirming both the police-service framing and the independent non-profit's own richer site.
- **Already carried?** `grep -i "Project Lifesaver"` → 0 hits. New.

### PSAP's own statement — Text-with-9-1-1, and a municipal-grain PSAP split most families won't expect
- **What it is:** Not a provider — the PSAP's (Public Safety Answering Point's) own first-party statement on 9-1-1 dispatch coverage and Text-with-9-1-1 (T911) availability, per the axis's explicit instruction to use the PSAP's own statement, not a national rollout page.
- **Quote (Windsor Police Service, `/services/reporting/E911`):** "The Windsor Police Service Emergency Communications Centre handles all calls for service in **Windsor and Amherstburg**." — i.e. **Windsor's own PSAP dispatches for only 2 of the 9 municipalities.** "TEXT With 9-1-1 is available for members of the deaf, deafened, hard of hearing, or speech impaired (DHHSI) community. These individuals can register their cellphones with their wireless service providers. If you are not registered for this program, you must contact 9-1-1 via voice call."
- **The other seven municipalities (Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee):** policed by the OPP (per Project Lifesaver's own OPP-Essex-County contact address, above, and general knowledge of Essex County policing), whose 9-1-1 calls are answered by OPP Provincial Communications Centres. The OPP's own home page (`opp.ca`, LOADED-OK 200) states generally: "Our Provincial Communications Centres operate 24/7, answering emergency and non-emergency calls for service" — but **I could not find an OPP Essex-County-DETACHMENT-specific page stating T911 availability** (self-imposed cap — `opp.ca`'s detachment pages are not indexed by a working sitemap/search I could reach without WebSearch, which was exhausted; `/detachments/essex-county` 301-redirects to the OPP home page, not a detachment page). T911 is a Canada-wide CRTC-mandated wireless-carrier service, so it almost certainly works province-wide including on OPP-dispatched calls — but this is inference, not the PSAP's own statement, and the axis specifically asked for the latter. **Flagged as unsettled for the seven non-Windsor/Amherstburg municipalities.**
- **Confidence:** high for Windsor/Amherstburg (PSAP's own page, directly quoted); unresolved for the other seven (no first-party OPP-Essex-County statement found).
- **Modality + provenance:** `windsorpolice.ca/services/reporting/E911` (redirect-followed from `/services/reporting/Pages/E911.aspx`).
- **Already carried?** N/A — a scope/geography fact, not a resource row (relevant to any answer this project gives about how to reach 911 with a speech/hearing disability in each of the nine municipalities).

## Axis 7 — Fiscal intermediaries / funding brokerage

### Windsor Essex Brokerage for Personal Supports (webps.ca) — Independent Facilitation / Person-Directed Planning
- **What it is:** An independent (non-agency) planning and facilitation service for people with developmental disabilities — MCCSS calls the underlying model "Person-Directed Planning (PDP)"; Brokerage calls its version "Independent Facilitation" because the facilitator "works for YOU and takes direction from YOU," distinct from PDP delivered by a traditional service agency.
- **Who runs it:** Windsor Essex Brokerage for Personal Supports (independent non-profit; member of the Ontario Independent Facilitation Network, OIFN).
- **Which municipality/municipalities:** quote: "available in Windsor and Essex County" — area-wide.
- **Catchment:** people with developmental disabilities and their families in Windsor and Essex County.
- **Disability hook:** explicit — developmental disabilities.
- **Ages:** includes a distinct "Youth Transition Planning and Facilitation" stream; not age-capped otherwise.
- **Cost / value:** no fee stated anywhere on the site (Who We Are / What We Do / Our Commitment / FAQs nav all checked) — reads as a funded, free-to-families service, unlike the fee-for-service pattern found elsewhere in this axis (below).
- **How to apply:** Contact Us page; phone/email below.
- **URLs:** **`windsoressexbrokerage.com` is DEAD — now a parked/squatted domain serving an unrelated Chinese industrial-compressor company's page (clean 200, not a block).** The org's LIVE, CURRENT site is **`https://webps.ca/`** — LOADED-OK (200, 15,324 b, footer copyright "©2026"). Confirmed as the same organization via the Wayback Machine's 2024 capture of the old `.com` domain (`https://web.archive.org/web/2024/http://www.windsoressexbrokerage.com/`, LOADED-OK 200, 17,370 b) — identical name, identical address, identical phone number, identical `info@webps.ca` email already present in the 2024 capture, confirming `webps.ca` is the live successor, not a different org.
- **Contact:** 3357 Walker Road, Unit #2, Windsor, ON N8W 5J7 · Phone 519-966-8094 · Toll-free 1-855-377-8094 · info@webps.ca.
- **Currency evidence:** live 2026-copyrighted site, active "Join Our Team" and "Community Job Board" pages (added since the 2024 capture — the org is growing, not winding down).
- **Confidence:** high for the live org at `webps.ca`; **important currency/link-rot finding** — the `dsontario.ca` funded-services register (an authoritative provincial source Phase A and this axis both used) STILL LINKS THE DEAD `.com` DOMAIN. Any family or caseworker following that provincial link today lands on a Chinese compressor company's site, not Brokerage. This is exactly the "registries settle liveness; domain probes don't... look for a live successor" trap from the brief, caught in the wild.
- **Modality + provenance:** found via `dsontario.ca/funded-services` (Windsor-Essex county block), which Phase A had already identified as a source but had not yet enumerated for this axis; the dead-domain-to-live-successor chase was mine.
- **Already carried?** `grep -i "Brokerage for Personal Supports\|webps.ca\|windsoressexbrokerage"` → 0 hits. New.

### Community Living Essex County — Passport/SSAH fiscal-administration ("small fee," unquantified)
- **What it is:** For families who already hold Passport (or, by clear implication, SSAH/other individualized) funding, Community Living Essex County offers to handle "time-consuming administrative tasks such as coordinating supports, recruiting and hiring workers, managing funds and understanding Passport and Ministry of Community and Social Services guidelines" — the classic fiscal-intermediary function.
- **Who runs it:** Community Living Essex County (charity; DSO SWR's own "My Community Hub" link for Windsor-Essex, per Phase A).
- **Which municipality/municipalities:** "With program locations throughout Essex County" — the org's core catchment is Essex County (the seven lower-tier towns + Pelee), a DIFFERENT emphasis from Community Living Windsor's city-focused catchment (below) — together the two orgs read as covering the whole area, though neither states "and Windsor"/"and Essex County" explicitly on this specific page.
- **Catchment:** Passport/SSAH recipients in (at least) Essex County.
- **Disability hook:** explicit — developmental disability funding administration (Passport, MCCSS).
- **Ages:** not stated (adult Passport recipients typically).
- **Cost / value:** quote: **"for a small fee we help families..."** — **the fee is NOT quantified anywhere on the page** (no percentage, no dollar figure). This exactly matches the axis brief's own trap: "no index lists 'we will do your paperwork' as a service" and the fee is "published nowhere the family looks." A family must call to learn the actual cost.
- **How to apply:** contact Shelbey Pillon, Manager, Planning and Technology Supports, 519-776-6483 ext 276, spillon@communitylivingessex.org.
- **URLs:** `https://www.communitylivingessex.org/resources/passport-information/` — LOADED-OK (200, 66,290 b).
- **Contact:** Shelbey Pillon, 519-776-6483 ext 276, spillon@communitylivingessex.org.
- **Currency evidence:** live, current staff name with direct extension; page sits under an active "Resources" nav alongside a currently-updated financial-statements section.
- **Confidence:** high for existence/disability-hook/contact; **medium for the fee** — genuinely unpublished, not merely unfound by me.
- **Modality + provenance:** found via `communitylivingessex.org`'s own home-page nav (href grep for "passport"), reached after Phase A's mention of DSO SWR's "My Community Hub" link pointing at this org.
- **Already carried?** `grep -i "Community Living Essex"` → 0 hits. New (Phase A flagged this org as a Phase B lead generally; this candidate is specifically its fiscal-administration service).

### Contrast — Community Living Windsor offers the SAME navigation function FREE
- **What it is:** Not a separate candidate row, a documented CONTRAST worth flagging for whoever authors these two rows: Community Living Windsor's own Financial Planning page states: **"Get funding or support. Learn how to apply for funding and support through DSO. You can do it yourself or we can help you for free. Free service navigation — Get FREE service navigation to help at any stage of your journey from getting connected with DSO to customizing your services."** Separately, CLW also runs an explicit **"Fee-for-Service ($)"** stream for direct 1:1 or group support purchased with Passport/SSAH funds — a DIFFERENT thing from the free navigation/paperwork help.
- **Disability hook:** developmental disability funding (DSO, Passport, SSAH context).
- **URLs:** `https://www.clwindsor.org/financialplanning` — LOADED-OK (200, 221,052 b; a large Wix page).
- **Confidence:** high (explicit "for free" language, directly contrasting with Community Living Essex County's "small fee" language two paragraphs above — a genuine local variation in whether this administrative help costs anything, worth stating explicitly in any answer this project gives about fiscal-intermediary costs).
- **Already carried?** `grep -i "Community Living Windsor"` → 0 hits. New (also a general Phase B lead per Phase A/institutions sub-agent; this note is specifically about the funding-navigation contrast).

### Lead, not evidenced as a fee-for-service FI — Karis Disability Services (Windsor-Essex County)
- **What it is:** A Passport-funding-eligible service-purchase provider (own page: "Passport Funding in Ontario — Services I can purchase with Passport") — i.e. a vendor families can spend Passport money WITH, not (on the evidence read) itself a fiscal intermediary that administers OTHER agencies' paperwork for a fee. Also carries its own French Language Services Act active-referral statement: "Karis Disability Services, in line with the French Language Services Act (FLSA) in Ontario, offers active referral for French-speaking services in most designated French-speaking communities across Ontario" (relevant cross-reference to Axis 2).
- **URLs:** `https://karis.org/our-services` — LOADED-OK (200, 45,842 b).
- **Confidence:** low as an axis-7 candidate specifically (did not find fee-for-paperwork language); flagged for a future finder rather than written as a full candidate — time-boxed.
- **Already carried?** `grep -i Karis` → 0 hits.

### Confirmed, not re-evidenced here — CSCN is the ONLY named Passport agency
Phase A already fully evidenced Community Services Coordination Network (CSCN) as the sole Passport agency for Windsor-Essex (via DSO SWR), with NO Windsor-Essex office of its own (London address only) and the Passport line 1-519-438-4783 ext 1. This axis did not find a second, competing Passport administrator — CSCN appears to be the only body FAMILIES MUST route Passport applications THROUGH, while Community Living Essex County / Windsor and Windsor Essex Brokerage are the LOCAL bodies families can hire/engage AFTER approval to help spend and administer that funding. This is the distinction the axis brief draws between "who administers Passport" (CSCN, gatekeeping/eligibility) and "who does your paperwork once you have it" (the three local orgs above) — worth stating explicitly since the two roles are easy to conflate.

## Axis 5 — SEAC rosters (all four school boards)

**Sub-agent declaration:** spawned as "SEAC rosters + volunteer transport axes" (model claude-sonnet-5, declared on spawn), one level deep, no children. Full hunt record in its own file: `scratchpad/w2_08_axes_a/subagent_seac_transport_findings.md`. **Independent cross-validation:** a concurrently-running SIBLING agent tree (modality 06_snowball's own sub-agent, `06_snowball_sub_seac`) reached the WECDSB roster via a DIFFERENT source document (an official "SEAC Members 2022-2026.pdf" the sub-agent never found) and got the SAME six names — genuine convergent validation from an independent path, not a duplicate of the same source. **I (lead) spot-checked** the VON verified-absence claim directly (`von.ca/en/von-care/transportation`, re-fetched, confirmed the service-locations list names Hamilton and Middlesex-Elgin but no Windsor-Essex/Erie St. Clair/Chatham-Kent/Sarnia-Lambton entry).

### Windsor-Essex Down Syndrome Association ("Up About Down")
- **What it is:** A charity providing resources, activities and family support for people with Down syndrome and their families; public-facing brand "Up About Down" (confirmed as the SAME org as "Windsor-Essex Down Syndrome Association" via the org's own schema.org data).
- **Who runs it:** independent local charity.
- **Which municipality/municipalities:** Windsor and Essex County.
- **Catchment:** "Windsor and Essex County" (healthline record).
- **Disability hook:** "an organization of people committed to enhancing the quality of life for individuals with Down syndrome and their families" (own site); "Provide resources and activities for individuals of all ages with Down syndrome and parents/caregivers" (healthline).
- **Ages:** "Children, youth, adults and aging adults with Down syndrome" (healthline).
- **Cost / value:** "No fees" (healthline).
- **How to apply:** contact form/email.
- **URLs:** `https://www.upaboutdown.org/` — LOADED-OK (200, 55,222 b); `/about/` — LOADED-OK (200); `/contact/` — LOADED-OK (200); `https://eriestclairhealthline.ca/displayservice.aspx?id=178035` — LOADED-OK (200, 17,237 b, updated 2026-08-19).
- **Contact:** 5060 Tecumseh Road East, Suite/PO Box 206, Windsor, ON N8T 1C1; info@upaboutdown.org.
- **Currency evidence:** GECDSB SEAC minutes June 10 2026 name "Joanna Conrad, Windsor-Essex Down Syndrome Association" as a sitting member giving a live report; healthline record updated 2026-08-19.
- **Confidence:** high.
- **Modality + provenance:** GECDSB SEAC minutes cross-referenced against WECDSB's "Up About Down" rep, resolved as one org.
- **Already carried?** `grep -i "upaboutdown\|Up About Down\|Windsor-Essex Down Syndrome"` → 0 hits. New.

### Learning Disabilities Association of Windsor-Essex County (LDAWE)
- **What it is:** Local chapter (LDAO-affiliated) providing support, resources, coaching and a parent support group for people with learning disabilities and ADHD.
- **Who runs it:** independent local charity.
- **Which municipality/municipalities:** Windsor-Essex (not enumerated by town).
- **Disability hook:** "Information, support and programs to help children, youth and adults with learning disabilities"; programs include Parent Support Group, "Thrive Coaching," ADHD/ADHDe resources.
- **Ages:** children, youth, adults.
- **Cost / value:** not published.
- **How to apply:** phone/email; per-program.
- **URLs:** `https://www.ldawe.ca/` — LOADED-OK (200); `/contact/` — LOADED-OK (200, 24,005 b); `/about-us/` — 404 (wrong guessed slug).
- **Contact:** Cottage 6, 3640 Wells St., Maryvale Campus, Windsor, ON N9C 1T9; (519) 252-7889; info@ldawe.ca; Mon–Thu 9am–4pm.
- **Currency evidence:** GECDSB SEAC minutes name "Mary-Ann Fuduric, Learning Disabilities Association Windsor-Essex County" as a sitting member across Nov 2025/Jan 2026/May 2026/June 2026 meetings, with a live June 2026 report on summer programs.
- **Confidence:** high.
- **Modality + provenance:** GECDSB SEAC meeting minutes roster.
- **Already carried?** `grep -i "ldawe\|Learning Disability Association of Windsor"` → 0 hits. New.

### Community Living Essex County (SEAC-roster corroboration)
Same organization as Axis 7's fiscal-administration candidate above — corroborated independently via WECDSB SEAC minutes (April 28 2025 AND Feb 26 2026, ~10 months apart) naming "Sharon O'Hagan-Wong – Community Living-Essex County, Community Living-Windsor" as a sitting Association Representative, and GECDSB's Nov 2025 minutes naming "Martha Vukov, Community Living Essex County" — confirming CLEC (not CLW) holds GECDSB's seat, while WECDSB's seat is a JOINT CLW/CLEC representative. Own-site catchment quote (verbatim): "assisting people of all ages who have an intellectual disability and their families throughout Essex County." Contact: Essex Centre office, 372 Talbot Street North, Essex, ON N8M 2W4; 519-776-6483; info@communitylivingessex.org.

### Community Living Windsor
- **What it is:** Charity supporting people with an intellectual disability and their families in Windsor, operating since 1952.
- **Who runs it:** independent local Community Living affiliate (distinct from Community Living Essex County, though the two currently share one joint WECDSB SEAC seat).
- **Which municipality/municipalities:** Windsor.
- **Disability hook:** "We support people with an intellectual disability, and their families, as they pursue possibilities, make choices, and achieve the life they want."
- **Ages:** not stated as a limit; references Passport/SSAH-style "Apply for Support and Funding."
- **Cost / value:** not published.
- **How to apply:** "Apply for Support and Funding" pathway; phone/online form.
- **URLs:** `https://www.clwindsor.org/` — LOADED-OK (200, large Wix bundle).
- **Contact:** 7025 Enterprise Way, Windsor, ON N8T 3N6; 519-974-4221; Mon–Fri 8:30am–4:30pm.
- **Currency evidence:** same WECDSB SEAC minutes (April 2025 and Feb 2026) naming the joint CLW/CLEC representative as a sitting member.
- **Confidence:** high.
- **Already carried?** `grep -i "Community Living Windsor"` → 0 hits. New.

### Parents for Children's Mental Health — Windsor-Essex chapter (medium confidence, thin web evidence)
- **What it is:** A local chapter of the province-wide parent-run peer-support/advocacy organisation for families of children/youth with mental-health difficulties.
- **Who runs it:** volunteer parent chapter; province-wide umbrella PCMH.
- **Which municipality/municipalities:** Windsor-Essex (inferred from the SEAC rep's affiliation and a historical HDGH-hosted flyer — no dedicated chapter page found).
- **Disability hook:** province-wide site: "Are you and your family dealing with a child experiencing emotional, behavioural, psychological or social problems?"
- **Cost / value:** free peer support.
- **How to apply:** no working Windsor-Essex-specific contact page found.
- **URLs:** `https://parentsforchildrensmentalhealth.org/index.htm` — LOADED-OK (200, thin, 1,018 chars, legacy site); a 2018-2019 HDGH-hosted flyer PDF was found via search but NOT fetched.
- **Contact:** none confirmed current.
- **Currency evidence:** WECDSB SEAC minutes Feb 26 2026 name "Melinda Meunier-Bishop - Parents for Children's Mental Health" as a sitting Association Representative (regrets that meeting, but listed as current).
- **Confidence:** medium — dated SEAC evidence is strong, but no live Windsor-Essex chapter contact point independently verified (six-test item 5 unmet). Project already carries a Hamilton PCMH chapter (`prog_pcmh_hamilton_peer_support`) — this establishes the org-type as row-worthy once evidenced; a verifier should try reaching the chapter via HDGH's Regional Children's Centre before shipping.
- **Already carried?** `grep -i "Parents for Children"` → 1 hit, the Hamilton chapter (different area). Windsor-Essex chapter NOT carried. New but weakly evidenced — flag for follow-up.

### Verified absence — CS Viamonde's SEAC (CCED) has no Windsor-Essex-specific member association
**Grain:** the whole CS Viamonde board's own CCED (SEAC) committee, read from two dated meeting-package PDFs three years apart (`Rencontre_no_5_-_CCED.pdf`, meeting 2020-01-14; `Documents_CCED_9_mai_2023_SW.pdf`, meeting 2023-05-09), both fetched directly from `csviamonde.ca/fileadmin/...`. **Method:** direct fetch, full read of both rosters. **Finding:** the committee meets at Viamonde's Toronto head office; both rosters list only Toronto/Niagara-area chapters (Centre francophone de Toronto, Autism Ontario – Metro Toronto Chapter, Aide à l'enfance de Toronto in 2020; CAMH, Autism Ontario – Metro Toronto Chapter, Epilepsy Southwestern Ontario, Boomerang Health, Centre francophone de Grand Toronto, Contact Niagara in 2023) — **no Windsor-Essex association sits on it in either dated snapshot.** A structural fact about how Viamonde runs this committee (board-wide, Toronto-centred), not a one-off gap. A Windsor-Essex family needing Viamonde's special-education contact should be routed to the board's Windsor school/head office, not this committee.

### Unresolved (not a verified absence) — CSC Providence's CCED/SEAC roster could not be located
CSC Providence publishes a CCED nomination form (`cscprovidence.ca/apps/form/candidatureCCED`, LOADED-OK 200) confirming the committee exists and recruits local-association members, but no page naming CURRENT members was found — the site was recently rebuilt (Edlio platform) and every old `/apps/pages/index.jsp?uREC_ID=…` URL now 404s/403s (matched CMS not-found page text, not a real block). A Wayback capture of a 2020 CCED agenda (`web.archive.org/web/20210228005404/.../odj_runion_cced_du_24_novembre_2020.pdf`, LOADED-OK) contains no membership list, only an agenda template. **Explicitly flagged as a sweep gap, not a claim of non-existence** — WebSearch budget for the agent-tree was exhausted mid-sweep on this board. A Phase B follow-up should phone the board (519-948-9227) or find a board-meeting-minutes PDF (the same embedding pattern WECDSB uses).

## Axis 4 — Volunteer transport, with mobility-aid position stated

### Re-check of the three CareLink agencies — mobility-aid position in each source's own words
- **Amherstburg Community Services – CareLink** (Amherstburg, LaSalle, +Windsor): `amherstburg-cs.com/carelink-health-transit/` — 403 on plain curl, **LOADED-OK (200) only after rotating to a full browser-header curl client.** Verbatim: **"CareLink transportation can be used by any adults over the age of 55. Adults of all ages who use aids such as a wheelchair, a walker or a cane, residents who have a demonstrated inability to walk 175 yards/158 meters without assistance can also use the service."** **Explicitly wheelchair/walker/cane accessible.** Note: the sub-agent could NOT re-confirm Phase A's "lift van" phrase on the current page — flagged, not re-asserted.
- **Community Support Centre of Essex County – CareLink** (Lakeshore, Tecumseh, Essex, county-wide): own site still in maintenance mode (per Phase A); evidence from `eriestclairhealthline.ca/displayservice.aspx?id=40491` — LOADED-OK (200, 19,593 b, last updated 2026-04-08). Verbatim: **"Wheelchair Accessible"** (also under the healthline's "Transportation - Accessible" category). "Non-emergency transportation to local and long-distance medical appointments"; "Set fee"; eligibility "Adults 17 years and older travelling for a medical appointment or for social activity."
- **South Essex Community Council – Erie Shore Community Transit** (Leamington, Kingsville, Wheatley, +Windsor Tue/Thu): `secc.on.ca/get-help/seniors/` — LOADED-OK (200, full text read). **The word "wheelchair" (or any mobility-aid term) does NOT appear anywhere on this page.** Per the brief's rule that "transportation exists" and "exists for a wheelchair user" are different facts: **SECC's own site states no mobility-aid position either way** — a genuine gap in SECC's own public disclosure, not confirmed inaccessibility. A family should phone SECC directly to confirm vehicle type before assuming accessibility.

### Note — Canadian Cancer Society "Wheels of Hope" is ALREADY CARRIED; confirmed active in Windsor-Essex, NOT wheelchair accessible
Confirmed Windsor-Essex volunteers are actively recruited (`volunteercancer.ca` posting "Wheels of Hope Drive Windsor/Essex"; a *Windsor Star* article on a Windsor-Essex volunteer-driver shortage). This program is already carried province-wide as `prog_ccs_transportation_ontario` in `data/programs.csv`, which already quotes the same "unable to transport wheelchairs"/"must be able to get in and out of a vehicle without assistance" language independently re-confirmed here — **not written up as a new candidate**; flagged only so a verifier can confirm Windsor-Essex is explicit in that row's `serves_municipalities`.

### Verified absence — VON (Victorian Order of Nurses) does not run its "Transportation" service in Windsor-Essex, despite having a local office
**Grain:** VON's own national "Transportation" service-locations list (`https://von.ca/en/von-care/transportation`, LOADED-OK 200, 13,481 b — **re-fetched and confirmed directly by the lead**) plus VON's Windsor-Essex office's two healthline service records. **Method:** direct fetch, full read. **Finding:** the service-locations list names ~20 areas including Hamilton and Middlesex-Elgin (both already-carried VON-transportation rows for this project) but **Windsor-Essex, Erie St. Clair, Chatham-Kent and Sarnia-Lambton are ALL absent.** VON DOES have a Windsor-Essex office (`von.ca/en/locations/windsor-essex`, LOADED-OK 200: 4520 Rhodes Drive, Suite 400, Windsor, ON N8W 5C2, 519-254-4866) — confirmed by two Windsor-Essex healthline service records (id 41261, in-home nursing; id 41255, older-adult/disability supports: Adult Day Program, Home Help, Meals on Wheels, etc.) — **neither lists transportation as a service line.** A family should NOT be told "VON can drive you to appointments" the way a Hamilton or Middlesex-Elgin caregiver could.

### Verified absence — Windsor-Essex's three general hospitals' "volunteer" programs contain no community/patient-transport-to-appointments role
**Grain:** each hospital's own published volunteer-role page. **Method:** direct fetch, full-text keyword search for "driver"/"transport." **Finding:** Erie Shores HealthCare (`erieshoreshealthcare.ca/volunteer`, LOADED-OK 200, via its own sitemap.xml) — zero "driver" hits, all in-building roles. Windsor Regional Hospital (`wrh.on.ca/VolunteerServices`, LOADED-OK 200) — zero "driver" hits; "transport" appears only as "transport patients" WITHIN the hospital. Hôtel-Dieu Grace Healthcare (`hdgh.org/volunteers`, LOADED-OK 200) — zero "driver" hits; "transport" appears only in a rehab-placement role wheeling patients between rooms inside the building. **None of the three hospitals runs a ride-to-your-appointment volunteer program** — a caregiver needs the CareLink network or Wheels of Hope (cancer-specific), not a hospital's own volunteer department.

### Unswept, not absent — church ride ministries, individual service-club (Lions/Rotary/Optimist) sites, Red Cross Windsor-Essex branch's own transportation offering
The sub-agent explicitly could NOT complete these legs before its search capacity ran out (DuckDuckGo HTML, its zero-budget WebSearch substitute, began bot-challenging mid-sweep, and Marginalia/Startpage were also blocked within the same window). Genuine gaps, flagged as such, not folded into a false absence.

## Axis 6 — Institutions as provider surfaces

**Sub-agent declaration:** spawned as "Institutions-as-providers axis" (model claude-sonnet-5 explicitly named on spawn), one level deep, no children of its own. *Asked:* read University of Windsor, St. Clair College, Windsor Regional Hospital, Hôtel-Dieu Grace Healthcare, WECHU and County of Essex's own sites as provider surfaces for disability-relevant community programmes not in any directory, per this axis's brief. *Came back:* full findings file at `scratchpad/w2_08_axes_a/subagent_institutions_findings.md` (~55 tool calls: 17 WebSearch — ran out of search at 200/200 shared budget — plus ~30 curl and ~8 browser-tool calls), 7 candidates (5 high, 1 medium-high, 1 medium) and 5 verified absences, all with first-party quotes and URLs. **I (lead) spot-checked its highest-value claim myself** — the HDGH RCC redirect (`hdgh.org/regionalchildrenscentre` → `rcc.hdgh.org/`, re-fetched directly, 200) and its Developmental Services page's catchment quote ("Bruce-Grey, Chatham-Kent...") and intake line ("519-257-KIDS") — both confirmed verbatim on a fresh fetch. The full write-ups below are reproduced from the sub-agent's file, lightly re-formatted to this file's heading style; I did not re-verify every individual claim myself (declared, not hidden).

### Psychological Services and Research Centre (PSRC) — University of Windsor
- **What it is:** A low-cost psychological/psychoeducational/neuropsychological assessment and (student-only) psychotherapy clinic run as the clinical-training facility for UWindsor's CPA-accredited Clinical Psychology graduate program — directly analogous to the already-carried `loc_cpsr_uottawa` row (University of Ottawa's equivalent clinic).
- **Who runs it:** University of Windsor, Department of Psychology — institution-run community clinic.
- **Which municipality/municipalities:** Windsor (site); serves Windsor and Essex County residents per its own FAQ.
- **Catchment:** own FAQ, verbatim: "Approximately 70% of PSRC clients are adults and children (ages 6 and up) from Windsor and Essex county, including refugees and victims of human trafficking" (the other 30% are UWindsor students).
- **Disability hook:** own site, verbatim — Adults (18+): "comprehensive psychological and neuropsychological assessments... testing for learning disabilities, and/or attention-deficit/hyperactivity disorder (ADHD)"; Children/Adolescents (6–17): "comprehensive psychological, psychoeducational, and neuropsychological assessments... ranging from Learning Disorders, and Attention Deficit & Hyperactivity Disorder (ADHD) evaluations... also provide assessments for mood and anxiety disorders." ⚠⚠ **Exclusion, stated twice on the site: "We do not offer assessments for Autisim [sic] Spectrum Disorder (ASD)."** A second exclusion: psychotherapy is UWindsor-students-only; only the assessment service is open to the general community.
- **Ages:** 6+ (children/adolescents 6–17; adults 18+).
- **Cost / value:** fee-for-service to community members; $10 no-show fee (<24h notice). ⚠ A secondary/search-engine summary claims a sliding fee scale by family income — NOT found on the live pages fetched; flagged unconfirmed, not shipped as fact.
- **How to apply:** referral by schools, community agencies, or professionals (psychologists, social workers, counsellors, physicians); self-referral not explicitly ruled in/out.
- **URLs:** `https://www.uwindsor.ca/psychological-services-and-research-centre/` — LOADED-OK (200, 8,979 b); `/309/community-members` — LOADED-OK (200, 9,618 b); `/305/faq` — LOADED-OK (200, 12,954 b); `/299/appointments` — LOADED-OK (200, 8,098 b).
- **Contact:** The House on Riverside, 2629 Riverside Drive West, Windsor, ON N9B 1B4 · 519-253-3000 ext. 7012 / 519-973-7012 · fax 519-561-1408 · psrc@uwindsor.ca · Office Coordinator Carolin Lekic (clekic@uwindsor.ca) · Mon–Fri 8:30–12:00, 1:00–4:30.
- **Currency evidence:** live Drupal page under the current uwindsor.ca theme; FAQ cites live client-volume figures (~250 clients/year).
- **Confidence:** high on existence/catchment/eligibility/exclusions (first-party, quoted); medium on the fee/sliding-scale detail.
- **Modality + provenance:** sub-agent WebSearch "University of Windsor psychology clinic community services Ontario".
- **Already carried?** `grep -i "Psychological Services and Research"` → 0 hits. New (structurally identical to the already-carried Ottawa row, not a duplicate of it).

### APEX — Adaptive Physical Exercise Program (University of Windsor / Community Living Windsor-Essex)
- **What it is:** A twice-weekly, ~12-week adapted/inclusive exercise program for adults with intellectual and developmental disabilities (ASD-ID), run inside UWindsor's own athletic facility with student volunteers, plus a newer "APEX in the Community" arm expanding into GECDSB schools.
- **Who runs it:** UWindsor Department of Kinesiology / Centre for Human Performance and Health (CHPH), with Community Living Windsor-Essex (also called Community Living Essex County in 2025 coverage — same partner, two names used across its own materials).
- **Which municipality/municipalities:** Windsor (Toldo Lancer Centre, main campus); "APEX in the Community" expanding into GECDSB schools county-wide.
- **Catchment:** not a published boundary — gated by being a supported client of the DD agency partner, not municipal residency.
- **Disability hook:** UWindsor News (2025-05-30), verbatim: "a partnership... that connects student volunteers with individuals with intellectual and developmental disabilities." CHPH's own page: "supports healthy living of people with disabilities (autism spectrum and intellectual disability (ASD-ID)) through physical activity."
- **Ages:** adults (news examples); youth via the school-based expansion.
- **Cost / value:** not published as a fee; access via the Community Living partnership, not direct registration.
- **How to apply:** through Community Living Windsor-Essex support; contact CHPH to ask about current intake.
- **URLs:** `https://www.uwindsor.ca/news/2025-05-30/program-breaking-down-barriers-through-inclusive-fitness` — LOADED-OK (200, 14,580 b); `https://www.chphuwindsorkin.com/community-programs` — LOADED-OK (200, 30,830 b); `https://www.chphuwindsorkin.com/apex` — LOADED-OK (200, 34,558 b, thin).
- **Contact:** Chad Sutherland, chph@uwindsor.ca, (519) 253-3000 ext. 4050; Toldo Lancer Centre, Room 9, 2555 College Ave, Windsor, ON N9B 2Z5; Mon–Fri 8:00am–5:00pm.
- **Currency evidence:** UWindsor News article dated 2026-05-30 [site's own dating]; program running continuously since 2010 (~300 alumni/students); CHPH's own separately-hosted site actively maintained.
- **Confidence:** high on existence/partnership/disability hook; medium on exact intake mechanics.
- **Modality + provenance:** sub-agent WebSearch '"Centre for Human Performance and Health" University of Windsor community program disability'.
- **Already carried?** `grep -i APEX` → one unrelated hit (generic word in an unrelated row). `grep -i "Community Living Essex\|Community Living Windsor"` → 0 hits. New.

### Project SEARCH at St. Clair College (GECDSB / Community Living Windsor / St. Clair College)
- **What it is:** A one-year transition-to-work internship program for young adults with disabilities in their final year of high-school eligibility — the same program type already carried for Halton (`prog_halton_project_search`) and York (`prog_york_project_search`) — now confirmed running at St. Clair College's Main Windsor Campus for 2025/2026.
- **Who runs it:** GECDSB (its "STEPS program" feeds it) + Community Living Windsor + St. Clair College (host site).
- **Which municipality/municipalities:** Windsor (host); students drawn from GECDSB high schools across the board's area (all nine spine municipalities + Pelee Island).
- **Catchment:** not a formally stated boundary; first-cohort students named came from North Star HS, Vincent Massey SS, Westview Freedom Academy and Belle River DHS — spanning Windsor and Lakeshore.
- **Disability hook:** St. Clair College News (2025-06-30), verbatim: "eight young adults with disabilities were installed as the first cohort of interns... an internationally recognized transition-to-work program." GECDSB Director Vicki Houston: "empowering students with developmental disabilities to gain real-world experience." GECDSB superintendent Chris Mills: "These are students in our STEPS program" (GECDSB's special-education transition program — not itself independently verified on publicboard.ca; noted as a lead. **The sub-agent separately confirmed GECDSB's own published special-education-programs page does NOT name "STEPS" or "Project SEARCH" anywhere** — the identical navigation gap already documented for the York precedent row.)
- **Ages:** final-year secondary students (Halton/York precedent carries 18–21; not independently confirmed here).
- **Cost / value:** not published; presumed unpaid internship with skills training by the precedent pattern.
- **How to apply:** not published; by the Halton/York pattern, route via GECDSB Special Education / STEPS, not open application.
- **URLs:** `https://www.stclaircollege.ca/news/2025/st-clair-teams-community-partners-deliver-transition-work-program-young-adults` — LOADED-OK (200, 22,859 b); tag page `https://www.stclaircollege.ca/news/tags/community-living-windsor` — LOADED-OK (200, 18,816 b) — confirms this is the ONLY article under that tag (a single recent finding, not a long-documented program).
- **Contact:** none programme-specific published; GECDSB main line (519) 255-3200 / 1-888-779-7735.
- **Currency evidence:** dated article (signing ceremony 2025-06-24), explicitly "during the 2025/2026 academic year."
- **Confidence:** medium-high (rich first-party quotes from St. Clair + corroborating GECDSB quotes, but only one dated article exists — no standing program page — and no application contact found).
- **Modality + provenance:** sub-agent WebSearch 'St. Clair College "Community Living" OR "inclusive fitness" OR "adapted" program Windsor Essex'.
- **Already carried?** `grep -i "Project SEARCH"` → 2 hits, both OTHER areas (Halton, York). New area instance, not a duplicate.

### Hôtel-Dieu Grace Healthcare — Regional Children's Centre, Developmental Services
- **What it is:** HDGH's Regional Children's Centre (RCC) — an accredited children's mental-health centre AND the region's coordinated-service-planning/developmental-disability body for children and youth. **Settles Phase A's open question ("which hospital runs the RCC" — Phase A did not settle this): it is HDGH, not Windsor Regional Hospital.** Its Developmental Services stream: Coordinated Service Planning (CSP), FASD services, developmental-disability services, ASD services, Ontario Autism Program Urgent Response Services (OAP URS).
- **Who runs it:** Hôtel-Dieu Grace Healthcare, Regional Children's Centre division.
- **Which municipality/municipalities:** Windsor (site, 3901 Connaught Ave); Developmental Services stream's own catchment is WIDER than Windsor-Essex alone (below).
- **Catchment:** own site, verbatim: "We provide support services in the following communities: Bruce-Grey, Chatham-Kent, London-Middlesex, Huron-Perth, Oxford-Elgin, Sarnia-Lambton and Windsor-Essex" — a seven-sub-region SW-Ontario catchment for Developmental Services specifically. **(Lead re-verified this quote directly, 2026-09-14.)**
- **Disability hook:** own site, program-by-program, verbatim: CSP "Ages 0-18, or 19-21 in school... complex special needs"; FASD Services "Ages 0-18, or 19-21 in school"; Assessment and Consultation "Ages 6-17... may be eligible for a psychological assessment" (existing clients only); Developmental Services "Ages 6-17... developmental disability and behavioural or mental health concerns"; ASD Services "Ages 6-17"; OAP URS "Families registered with the Ontario Autism Program who qualify can receive up to 12 weeks of support... focuses on specific high-risk behaviours."
- **Ages:** 0–21 across the suite.
- **Cost / value:** not stated on the page; funding disclaimer footer implies MCCSS funding.
- **How to apply:** central intake "519-257-KIDS (5437)" — branded "WE Connect Kids," the same front door Phase A already found referenced from JMCC's home page and WEOHT's resources page, now confirmed as HDGH RCC's own line. **(Lead re-verified this number directly, 2026-09-14.)**
- **URLs:** parent `https://www.hdgh.org/regionalchildrenscentre` — 301-redirects to `https://rcc.hdgh.org/` (LOADED-OK, 200, 48,511 b; **lead re-confirmed this redirect directly**). Children (all at the `rcc.hdgh.org` host): `/about-us` (200, 49,422 b); `/departments` (200, 50,656 b); `/developmental-services` (200, 52,445 b); `/intake-services` (200, 46,521 b). ⚠ Relative links off `hdgh.org/regionalchildrenscentre` resolve against `rcc.hdgh.org`, not `www.hdgh.org` — a plain concatenation 404s.
- **Contact:** 519-257-KIDS (5437); 3901 Connaught Ave, Windsor; Mon–Thu 8:00am–8:00pm, Fri 8:00am–4:30pm; Walk-in Counselling Clinic Mon–Thu 8:00am–6:30pm (last appt), Fri 8:00am–3:00pm.
- **Currency evidence:** site footer copyright "© 2024" (slightly stale) but the micro-site is actively structured with working nav and live-looking testimonials; fetched live 2026-09-14.
- **Confidence:** high — every quoted fact first-party and verbatim, and it directly resolves a question Phase A left open.
- **Modality + provenance:** sub-agent WebSearch "Windsor Regional Hospital paediatric developmental clinic rehabilitation children Ontario" (one of its last searches before the shared budget ran out).
- **Already carried?** `grep -i "Regional Children\|Hotel-Dieu\|Hôtel-Dieu\|HDGH"` → 0 hits. New.

### Sickle Cell Disease (SCD) Program — Windsor Regional Hospital
- **What it is:** A dedicated multidisciplinary program (hematologists, nurses, social workers) diagnosing/treating/managing sickle cell disease and thalassemia, with separate Adult and Pediatric streams and its own Patient Assistance Fund.
- **Who runs it:** Windsor Regional Hospital, Windsor Regional Cancer Program building.
- **Which municipality/municipalities:** Windsor (site, 1995 Lens Avenue, Met Campus); no formal catchment boundary published (hospital-referral norms imply area-wide — inference, not quoted).
- **Disability hook:** own site, verbatim: a chronic genetic condition causing "shortness of breath, fatigue, and delayed growth and development in children," painful vaso-occlusive episodes, organ damage; "Pulmonary hypertension affects about one-third of adults with sickle cell disease and can lead to heart failure."
- **Ages:** both Pediatric and Adult streams named — birth through adult.
- **Cost / value:** hospital program (presumed OHIP, not stated); separately runs a "Patient Assistance Fund" — verbatim: "provides financial support to patients in need... medications, treatments, and transportation to appointments... our clinic can guide you through the application process."
- **How to apply:** not explicit self-referral vs. physician-referral; page reads existing-patient-oriented.
- **URLs:** `https://www.wrh.on.ca/AdultSickleCellDiseaseProgram` — LOADED-OK (200, 62,590 b; carries BOTH streams' content despite the "Adult" slug); `https://www.wrh.on.ca/PediatricSickleCellDiseaseProgram` — LOADED-OK (200, 45,170 b) but thin (staff names only); `https://www.wrh.on.ca/SickleCellDiseaseSCDProgram` — 404 (wrong slug).
- **Contact:** Call Centre 519-253-5253; scdteam@wrh.on.ca; 1995 Lens Avenue, Windsor, ON N8W 1L9; Mon–Fri 8:30am–4:00pm.
- **Currency evidence:** live events list with dated 2026 items ("Bake Sale – September 30, 2026," "GANSID Congress – October 23–25, 2026").
- **Confidence:** high on existence/contact/currency; medium on catchment/eligibility/how-to-apply.
- **Modality + provenance:** sub-agent WebSearch "Windsor Regional Hospital paediatric developmental clinic rehabilitation children Ontario," followed via WRH's own left-nav.
- **Already carried?** `grep -i "sickle cell"` → 0 hits anywhere in the project — a genuinely new program TYPE for Layer 1, not just new to Windsor.

### Neonatal Developmental & High-Risk Growth/Nutrition Follow-Up Clinics — Windsor Regional Hospital
- **What it is:** Post-NICU-discharge follow-up clinics tracking development, growth and feeding for at-risk infants, using standardized tools (Bayley Scales, Alberta Infant Motor Scales, Peabody Developmental Motor Scales).
- **Who runs it:** Windsor Regional Hospital, Paediatric Program.
- **Disability hook:** own site, verbatim, Target Population: infants "born prematurely," with "fetal growth restriction," "prolonged NICU stays or respiratory support," "neurological or congenital conditions," or "feeding difficulties... or growth faltering."
- **Ages:** infants/young children post-NICU.
- **Cost / value:** not stated (presumed OHIP).
- **How to apply:** verbatim, "Referral Process": "Automatic referral from NICU prior to discharge / Community pediatricians may refer / Scheduling based on clinical need" — **NOT self-referral**, matching the already-carried `prog_york_neonatal_followup` row's shape exactly.
- **URLs:** `https://www.wrh.on.ca/NeonatalFollowUpClinics` — LOADED-OK (200, 46,256 b).
- **Contact:** no clinic-specific number published; general WRH switchboard (519) 254-5577.
- **Currency evidence:** no explicit date; page theme matches the currently-live wrh.on.ca site.
- **Confidence:** medium (rich first-party content but no dedicated contact/date; referral-only so mainly background/routing knowledge for a NICU family).
- **Modality + provenance:** same WRH nav sweep as the Sickle Cell find.
- **Already carried?** `grep -i "neonatal follow"` → hits only for York and Simcoe. New for Windsor-Essex.

### Essex County Library — Accessibility Services (incl. CELA partnership)
- **What it is:** The County's library system's accessibility-services program: a CELA (Centre for Equitable Library Access) partnership for print-disabled patrons (300,000+ items in audio/braille/e-text), large-print/DAISY/closed-caption collections, sign-language interpreters on request, and program-fee waivers for Personal Support Assistants. Matches an already-shipped pattern (Hamilton's `prog_hpl_cela`, Mississauga's library-CELA rows).
- **Who runs it:** Essex County Library (14 branches, per Phase A), with the national CELA body.
- **Which municipality/municipalities:** the seven lower-tier County of Essex municipalities (Windsor and Pelee run separate library systems).
- **Disability hook:** own site (Accessibility page), verbatim: "Through our partnership with CELA... the Essex County Library can facilitate or provide access to over 300,000 items in accessible formats including audio, braille, and electronic text." Plus large-print/CD/Playaway/Tumblebooks, expandable-text databases, closed-caption DVDs; "Sign Language Interpreters may be available upon request... If a program has a registration fee, the fee will be waived for Personal Support Assistants." Service animals "welcome at all branches and at all programmes."
- **Ages:** any (library membership, no age gate).
- **Cost / value:** free with (free) library membership; program fees waived for a Personal Support Assistant.
- **How to apply:** self-serve for the collection; email customerservice@essexcountylibrary.ca in advance for program accommodations; CELA itself requires separate self-registration (per the Hamilton pattern, not independently re-confirmed here).
- **URLs:** ⚠ **`essexcountylibrary.ca` is BLOCKED to every non-browser client** — full required rotation completed: plain curl → 403 (1,601 b); curl with Chrome UA → 403 (identical body); curl --http1.1 → 403 (identical); `r.jina.ai` → 200 but only 276 b (effectively empty). **A real browser (Claude Browser MCP) succeeded** — home page, "Using the Library," and "Accessibility" pages all LOADED-OK with full prose extracted (content sits behind a SirsiDynix `/client/en_US/home/?rm=ACCESSIBILITY...` query-string path, not a static URL). **This completes Phase A's open item #11** ("essexcountylibrary.ca... rotation NOT completed there") — the host is genuinely bot-blocked (not merely UA-gated — even a full Chrome UA string on curl failed identically), and only an interactive browser clears it.
- **Contact:** customerservice@essexcountylibrary.ca; branch phone 226-946-1529 (from countyofessex.ca, corroborating); County of Essex Administration Building, 360 Fairview Avenue West, Essex.
- **Currency evidence:** live dated operational notices at browse time (2026-09-14) — extended-hours notices, a branch closure notice, a Teen Advisory Group meeting date.
- **Confidence:** high (first-party, verbatim, reached only via a real browser after confirming the host blocks every scripted client).
- **Modality + provenance:** the sub-agent followed up Phase A's own flagged gap (item 11) using the Claude Browser MCP per the W2 addendum's mandatory client-rotation rule.
- **Already carried?** `grep -i "CELA\|Centre for Equitable Library Access"` → hits only for Hamilton and an unrelated Tiny Township comparison row. `grep -i "Essex County Library"` → 0 hits. New.

### Axis 6 — verified absences (sub-agent's, each with grain + method + source)
1. **University of Windsor — no speech-language pathology or audiology community clinic.** Grain: UWindsor's whole academic-program list (no Communication Sciences and Disorders program exists there — confirmed by its own faculty list, which includes Psychology, Human Kinetics, Law, Nursing, Education, Engineering, Business but not Communication Sciences). Method: WebSearch + own-site faculty-list check. "No programme keyed to disability because the underlying academic program does not exist" — a structural absence, not a search failure.
2. **University of Windsor — Community Legal Aid (Faculty of Law) has no disability-specific stream.** Own-site practice-area list: "summary conviction criminal matters, provincial offenses, housing law for tenants, small claims..., wills and powers of attorney, small estates, limited family law, academic integrity matters" — no ODSP appeals. Out of scope per the generic-low-income rule. (Two OTHER, non-university Windsor legal clinics DO handle ODSP appeals — named for another modality to pick up: Legal Assistance of Windsor, and the Windsor-Essex Bilingual Legal Clinic already carried under Axis 2 above.)
3. **St. Clair College — the Dental Clinic and Athletic Therapy/Massage Clinic have no disability-specific hook or discount.** Own-site: general low-cost community clinics (dental "$25 all-inclusive," ages 13+/18+) with no disability eligibility gate. Out of scope.
4. **WECHU — Healthy Babies Healthy Children (HBHC) is universal, not disability-hooked.** Own site (`wechu.org/healthy-families/healthy-babies-healthy-children-hbhc-program`, LOADED-OK 200, 15,342 b): "a free, voluntary home visiting program... for pregnant individuals and families with children from birth until entry to school" — no disability-specific eligibility gate. Correctly excluded, not silently dropped.
5. **County of Essex as a direct clinical provider — no additional services beyond what Phase A already found.** Grain: the County's own `resident-services/health-care-services/`, `/accessibility/` and `/library/` pages, each fetched in full (200: 73,690 b / 71,275 b / 69,251 b). Method: own-site read of the County's complete self-description. The health-care-services page REFERS OUT for everything except Sun Parlor Home, Residential Services Homes, Essex-Windsor EMS (already in Phase A) — naming Ontario Health atHome, ALSO, Community Living Essex County, retirement homes, 211, WECHU, the three hospitals and WECOSS as EXTERNAL bodies, not direct County services. The accessibility page is AODA governance/committee content only. **The one true addition (library accessibility/CELA) is carried above as its own row** — this absence is narrower than "nothing more," it is "no additional DIRECT clinical service beyond Sun Parlor/EMS/Residential Services Homes, beyond the library finding already carried."

### Verified absence — Walpole Island First Nation's own services do NOT reach into the Windsor service area
- **Grain:** Walpole Island First Nation's own Ontario Works page (`https://www.walpoleislandfirstnation.ca/ontario-works`, 200, 25,342 b) and Home & Community Care page (`/home-community-care`, 200, 26,354 b), read in full by me directly (not only via Phase A's summary).
- **Method:** own-site read of both pages, keyword search for catchment language ("community members," "off-reserve," "eligib[ility]").
- **Finding:** Both pages describe services for Walpole Island's own "community members" (OW: "quality service to community members experiencing financial difficulty," office at 115 Tahgahoning Rd, on-reserve; Home & Community Care: services "based on client assessments... aiming to help community members remain independent," office at 118 Tahgahoning Rd) — **neither page makes any claim to serve Windsor, Essex County, or any of the nine spine municipalities.** Walpole Island (Bkejwanong) sits in Lambton/Chatham-Kent, outside this area's nine municipalities. This confirms and independently re-verifies Phase A's W2-item-2 conclusion ("Walpole Island... sits OUTSIDE this area... a routing note for a border family, not a spine row for Windsor").
- **Confirms Phase A also on Caldwell:** re-confirmed (via my own fetch of `/departmental-services.html`, `/health-department.html`, and the staff contact list) that Caldwell First Nation runs no Ontario Works / social-assistance role — the staff directory's only "welfare" hit is the unrelated "Child Welfare Services" nav item. **Caldwell does NOT administer Ontario Works.**
