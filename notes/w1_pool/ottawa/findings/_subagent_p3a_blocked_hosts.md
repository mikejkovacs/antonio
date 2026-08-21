# P3A — Blocked-host crack: candidates

Agent: `_subagent_p3a_blocked_hosts` (Opus, claude-opus-5), sub-agent of `14_pass3_named_gaps`.
Date 2026-08-21. Sub-agents spawned: NONE (forbidden by task).
Scope: seven Ottawa hosts that blocked a previous pass. All candidates below are NEW —
de-duplicated against `data/local_resources.csv`, `data/programs.csv`,
`notes/w1_pool/ottawa/ottawa_pool.csv` and `notes/w1_pool/ottawa/findings/*.md`.

> **HEADLINE CORRECTION.** Pool rows **O250 (Somerset West CHC)** and **O251 (Centretown CHC)**
> are both recorded as `absence` / confidence **high**, rationale *"no disability-specific program
> found on this org's own listed program pages … THE METHOD: fetched directly (200), pages
> reviewed this pass."* **Both sides quoted:**
> - What we carry (O250/O251): "none stated — no disability-specific program found on this org's
>   own listed program pages".
> - What the source says: both sites are Wix, and their program catalogues live in a **dynamic
>   collection that does not render into the HTML the earlier pass fetched**. The catalogue is
>   published at `/sitemap.xml` → `dynamic-programs_p_<guid>_0_5000-sitemap.xml`:
>   **SWCHC has 64 program pages, Centretown CHC has 48.** I fetched and read all 112.
>   SWCHC's own page for its Complex Respiratory Care Program says it serves *"medically stable
>   clients with tracheostomy or ventilator-assisted individuals and their families"*.
> The earlier "200" was the measured **nav-only partial render** — the page returned, the
> catalogue did not. The two absences should be **downgraded**; specific finds follow.

---

## Candidates

### Complex Respiratory Care Program (Somerset West CHC)
- **What it is:** A community-based respiratory-therapy outreach program that supports people living at home on a ventilator or with a tracheostomy, plus their families.
- **Who runs it:** Somerset West Community Health Centre (charity / CHC; provincially funded, delivered locally)
- **Which municipality:** City of Ottawa (single-tier)
- **Catchment:** in the source's words — "Service Area: SWCHC Service Area, Champlain Region Area"; and "The cost of the service is covered for clients with a valid Ontario Health Insurance Plan (OHIP) card living within the Champlain LHIN." **Serves well beyond the CHC's own downtown catchment.**
- **Disability hook (quoted):** "provides in-home assessment, trach tube changes, training, and education to medically stable clients with **tracheostomy or ventilator-assisted individuals and their families**". Eligibility list includes "Invasively/Non-invasively ventilated at home or community living", "Tracheostomy tube and routine trach tube changes", "Use of Cough Assist device".
- **Ages:** "Adult population" (as published). In-scope for 18–65.
- **Cost / value:** free — "The cost of the service is covered for clients with a valid Ontario Health Insurance Plan (OHIP) card living within the Champlain LHIN."
- **How to apply:** downloadable referral form linked from the page ("You can download the Complex Respiratory Care Program referral form HERE!"); phone 613-288-0163.
- **URLs:** parent `https://www.swchc.on.ca/` LOADED-OK (200, 211,607 b, **`www` only** — apex is a cert mismatch and 404s); child `https://www.swchc.on.ca/programs/complex-respiratory-care-program` LOADED-OK (200, 61,210 b, prose read and quoted above). Catalogue `https://www.swchc.on.ca/dynamic-programs_p_7106f1f4_66eb_4fad_8707_fc5d49184f35_0_5000-sitemap.xml` LOADED-OK (64 entries).
- **Contact:** 613-288-0163; 2249 Carling Ave, Suite 200, Ottawa — from the program page itself.
- **Currency evidence:** page carries `Status: Active` and `Schedule: Monday - Friday 8:30 a.m. to 4:30 p.m.`; the site's programs sitemap `lastmod` is **2026-07-24**.
- **Confidence:** HIGH — first-party page, explicit population, explicit catchment, explicit route, status field.
- **Modality + provenance:** blocked-host crack. Wix `sitemap.xml` → `dynamic-programs` collection sitemap; no WebSearch used.
- **Already carried?** NO. `grep -ic "Complex Respiratory"` = 0 in both `data/local_resources.csv` and `data/programs.csv`; 0 in `ottawa_pool.csv`; 0 in `findings/*.md`.

### Ottawa Community Lung Health Program (OCLHP) — incl. community pulmonary rehab
- **What it is:** Assessment, spirometry, education, action plan and an 8-week community pulmonary-rehabilitation program for people living with COPD.
- **Who runs it:** Somerset West Community Health Centre (charity / CHC)
- **Which municipality:** City of Ottawa
- **Catchment:** "Service Area: Greater Ottawa Region, Ottawa-wide, SWCHC Service Area"; and on the sister page — "This program is available for any client living with COPD in the Champlain Region."
- **Disability hook (quoted):** "For who: **People with COPD**" … "designed for people with COPD to decrease symptoms and **improve their ability to function in daily life**". A named chronic respiratory condition with a function-restoration stream, not a generic clinic.
- **Ages:** not stated (adult framing).
- **Cost:** not stated on the page; referral-based within Champlain.
- **How to apply:** "We accept referrals from any primary care provider or specialist."; 613-288-0163.
- **URLs:** `https://www.swchc.on.ca/programs/ottawa-community-lung-health-program` LOADED-OK; `https://www.swchc.on.ca/programs/lung-health` LOADED-OK (the umbrella page; adds asthma + "those with complex respiratory care needs" + smoking cessation).
- **Contact:** 613-288-0163; 2249 Carling Ave, Suite 200.
- **Currency evidence:** `Status: Active`, `Schedule: Monday to Friday, 8:30 a.m. - 4:30 p.m.`; catalogue `lastmod` 2026-07-24.
- **Confidence:** MEDIUM-HIGH — clearly running; disability framing is chronic-condition rather than "disability", so a verifier should apply the disability-relevance rule.
- **Modality + provenance:** as above.
- **Already carried?** NO. `grep -ic "Lung Health"` = 0 across `data/`, pool and findings.

### Champlain Diabetes Chiropody Program (Centretown CHC as a delivery site)
- **What it is:** Chiropody (foot and ankle) assessment and treatment for adults with diabetes and open foot wounds — i.e. limb-preservation care.
- **Who runs it:** Centretown Community Health Centre, as one site of a Champlain-region program delivered with an external partner (`www.diabetesottawa.ca/foot-care`).
- **Which municipality:** City of Ottawa, plus surrounding Champlain municipalities.
- **Catchment (quoted):** "Our services are available in **many sites across the Champlain region**." Page title itself reads "/ Ottawa and Surrounding Areas".
- **Disability hook (quoted):** "We offer services to **people 18 years and older with diabetes and open foot wounds**."
- **Ages:** 18+ (in-scope to 65).
- **Cost:** not stated on the page.
- **How to apply:** "You will need a referral from a healthcare provider." Phone 613-783-7760 or toll-free 1-888-220-8010.
- **URLs:** `https://www.centretownchc.org/programs/champlain-diabetes-chiropody-program-%2F-ottawa-and-surrounding-areas` LOADED-OK; partner `www.diabetesottawa.ca/foot-care` NOT YET LOADED (out of my host list — flagged for the verifier).
- **Contact:** 1-888-220-8010 / 613-783-7760, from the program page.
- **Currency evidence:** `Status: Open`; the Centretown programs sitemap `lastmod` is **2026-08-18** (three days before this pass).
- **Confidence:** MEDIUM — first-party page and explicit eligibility; the operating partner still needs its own check.
- **Modality + provenance:** blocked-host crack, Wix dynamic-programs sitemap.
- **Already carried?** NO. `grep -ic "Chiropody"` = 0 in `data/`; not in `ottawa_pool.csv`. (The string appears only inside `_subagent_p2_registers_institutions*.md` prose, not as a candidate.)

### SWCHC Headstart Programs — Nanny Goat Hill Nursery School & Queensway Preschool (speech-and-language assessment stream)
- **What it is:** Two licensed full-day preschools run by the CHC whose published program content includes **speech and language assessments** and parenting support.
- **Who runs it:** Somerset West Community Health Centre (charity / CHC)
- **Which municipality:** City of Ottawa
- **Catchment:** "Service Area: Ottawa-wide, SWCHC Service Area"
- **Disability hook (quoted):** "Programs include enriched early childhood education, parenting support, and **speech and language assessments**." — i.e. an embedded developmental-screening stream inside a child-care setting. **Per the task rule, the child care itself is NOT the candidate; this assessment stream is.**
- **Ages:** "Children aged 15 months to 5 years"
- **Cost:** not stated; "Free transportation is available within our service area!"
- **How to apply:** Call 613-235-7561.
- **URLs:** `https://www.swchc.on.ca/programs/headstart-programs` LOADED-OK.
- **Contact:** 613-235-7561; Nanny Goat Hill Nursery School, 755 Somerset St. W; Queensway Preschool, 429 Parkdale Ave.
- **Currency evidence:** `Status: Active` with current daily hours listed per site.
- **Confidence:** MEDIUM-LOW — the hook is one clause and does not state a disability eligibility; a verifier should confirm whether the assessments are an in-house stream or a First Words referral point before shipping.
- **Modality + provenance:** blocked-host crack.
- **Already carried?** NO. `grep -ic "Nanny Goat"` / `"Queensway Preschool"` = 0 everywhere.

### Centretown CHC — Preventative Care Services
- **What it is:** Free one-to-one chronic-disease-prevention coaching, risk screening and system navigation for adults, with people with disabilities named in the served population.
- **Who runs it:** Centretown Community Health Centre (charity / CHC)
- **Which municipality:** City of Ottawa
- **Catchment:** location 420 Cooper St; catchment not stated in geographic terms on the page (a gap the verifier must close).
- **Disability hook (quoted):** "Who we serve: Adults 18+ from equity-deserving communities, including people without a family doctor, newcomers and refugees, Black, Indigenous and racialized communities, 2SLGBTQIA+ community members, people facing mental health or substance use challenges, street-involved people, **people with disabilities**, and low-income residents."
- **Ages:** "Adults 18+"
- **Cost:** "Free, one-on-one support"
- **How to apply:** (343) 451-6656 / RLherisse@centretownchc.org
- **URLs:** `https://www.centretownchc.org/programs/preventative-care-services` LOADED-OK.
- **Contact:** as above, from the program page.
- **Currency evidence:** `Status: Open`; programs sitemap `lastmod` 2026-08-18.
- **Confidence:** LOW-MEDIUM — disability is named but as one of ten equity groups, so the hook is an inclusion statement rather than an eligibility filter. Flagged, not asserted.
- **Modality + provenance:** blocked-host crack.
- **Already carried?** NO — 0 hits everywhere.

### Grandir ensemble — Centre pour l'enfant et la famille ON y va (francophone EarlyON, Ottawa)
- **What it is:** The francophone EarlyON Child and Family Centre network run by Les services à l'enfance Grandir ensemble, at named school sites across Ottawa.
- **Who runs it:** Les services à l'enfance Grandir ensemble (francophone charity; EarlyON is provincially funded, municipally managed by the City of Ottawa)
- **Which municipality:** City of Ottawa
- **Catchment:** francophone families in Ottawa; the operator publishes a **per-ward** location set (`nos_emplacements`, 42 records covering Quartiers 1–23 plus named centres).
- **Disability hook:** **NOT ESTABLISHED on the operator's own pages.** Its `ressources` collection carries First Words / Premiers Mots referral content (below) but I found no special-needs-resourcing or inclusion-support stream in its own eligibility prose. **Recorded as a LEAD, not a find.**
- **Ages:** birth to 12 (child care); ON y va birth–6.
- **URLs:** `https://grandirensemble.ca/` LOADED-OK **only with a cookie jar**; `https://grandirensemble.ca/services-a-la-petite-enfance-et-a-la-famille/centre-on-y-va-grandir-ensemble/` (in `wp/v2/pages`, `modified` 2026-08-04); `https://grandirensemble.ca/wp-json/` LOADED-OK.
- **Currency evidence:** WordPress `modified` dates — home page 2026-08-07, ON y va page 2026-08-04, "Système pancanadien d'apprentissage et de garde des jeunes enfants" 2026-08-04.
- **Confidence:** LEAD only — real, live, francophone, Ottawa-wide, but **no disability eligibility prose found**. Do not ship as a disability row without one.
- **Already carried?** NO in `data/`; "Grandir" appears in four findings files from pass 2 but not in `ottawa_pool.csv`.

### Premiers Mots / First Words — francophone service description (CORROBORATION of pool O139, not a new candidate)
- Grandir ensemble's resource page quotes the program directly: "Premiers Mots offre des services d'orthophonie (parole et langage) **gratuits** aux enfants des familles **d'Ottawa et du Comté de Renfrew, de la naissance jusqu'à l'entrée à la maternelle**." Screening tool: "Bilan de la communication", `www.premiersmots.ca`.
- **Already carried?** YES — `ottawa_pool.csv` row **O139** "First Words — Ottawa & Renfrew County Preschool Speech and Language Program". Logged here as independent French-language corroboration of catchment + cost + the online screener route, and as a French-language URL (`premiersmots.ca`) the verifier may want alongside `firstwords.ca`.
- URL: `https://grandirensemble.ca/ressources/les-services-de-premiers-mots-pour-aider-le-developpement-de-la-communication-de-votre-enfant/` LOADED-OK (`modified` 2023-09-20).

