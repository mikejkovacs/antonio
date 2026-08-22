# Niagara — pass 2, the nine thin axes (2026-08-21)

Targeted drill on nine axes that pass 1 discussed but which produced zero or one candidate.
Order worked: francophone · earlyon-dev · sexuality · justice · dtc/rdsp · food-security ·
service-dogs · military/mfrc · meals.

Hunt record + verified absences: `15_pass2_thin_axes_hunt.md`.

---
## AXIS 1 — FRANCOPHONE

### O. Reg. 272/25 (French Language Services Act) — Port Colborne and Welland are Niagara's designated areas — the legal status, read off the regulation, not inferred from a French web page
- **What it is:** The regulation that designates areas under s. 5 (1) (b) of the French Language Services Act. In Niagara it designates exactly two municipalities, which means a person has the RIGHT to receive available services in French from any government-agency office located in or serving them.
- **Who runs it:** Province of Ontario (Ministry of Francophone Affairs); binds every provincial office and every designated public service agency.
- **Which municipality:** **City of Port Colborne and City of Welland.** The other ten Niagara municipalities are NOT in a designated area.
- **Catchment:** verbatim from the regulation's table, item 4: "Regional Municipality of Niagara — Cities of: Port Colborne and Welland"
- **Disability hook:** Not disability-specific; it is the STATUS TEST that decides whether a Niagara family's French-language claim on a service is a legal entitlement or a courtesy. It is the answer to "can I get this in French" for every other row in the area, including ODSP/OW offices.
- **Ages:** all
- **Cost:** free (a right, not a program)
- **How to apply:** no application; the right attaches to the office. Complaints go to the French Language Services Commissioner (Ombudsman Ontario).
- **URLs:** e-Laws REST `https://www.ontario.ca/laws/api/v2/legislation/en/doc-search/regulation/250272` — LOADED-OK (HTTP 200, 2,307 bytes, full text of O. Reg. 272/25); statute `.../statute/90f32` — LOADED-OK (HTTP 200, 14,071 bytes)
- **Contact:** Ministry of Francophone Affairs / Ombudsman Ontario French Language Services Unit
- **Currency evidence:** The Act's own Schedule of designated areas was **repealed effective 01/01/2026** (2021, c. 40, Sched. 13, s. 16) and replaced by this regulation — i.e. the current consolidation is the 2026 one, and a source that cites "the Schedule to the Act" is now out of date.
- **Confidence:** high
- **Modality + provenance:** e-Laws REST endpoint (zero WebSearch cost) per the finder brief; regulation number found by one WebSearch.
- **Already carried?** `grep -i 'French Language Services\|272/25' data/local_resources.csv data/programs.csv` → 0 / 0. NOT carried.

### Centre de santé communautaire Hamilton/Niagara — Welland site — the francophone CHC's NIAGARA clinic; we carry the Hamilton site only, so Niagara families currently get a Hamilton address
- **What it is:** The French-language community health centre for Niagara: primary care, occupational therapy, dietetics, diabetes education, COPD, mental health and addictions, plus a large social-services arm — all delivered in French.
- **Who runs it:** Centre de santé communautaire Hamilton/Niagara (CSCHN), a **designated public service agency under O. Reg. 398/93, item 38** — "Centre de santé communautaire Hamilton/Niagara in respect of the programs carried out on behalf of the Ministry of Health." Charity/non-profit CHC tier.
- **Which municipality:** **Welland** (main Niagara site, 810 rue East Main) and a second Welland location for the COPD clinic (1 promenade Vanier). Serves all twelve.
- **Catchment:** the org's own name and the designation both scope it Hamilton + Niagara; the ON y va page states "Nous avons un site ON y va dans la région du Niagara et deux sites pour la région de Hamilton."
- **Disability hook:** Its occupational-therapy service (already carried for Hamilton as `prog_cschn_ergotherapie`) is the disability limb — home safety and mobility assessment, help getting canes/walkers/wheelchairs funded, cognitive assessment. The Welland site runs the same service list; the violence program states service "sans égard à … ses limitations fonctionnelles."
- **Ages:** all ages across the site; individual programs vary (OT 18+, ON y va 0–6, violence program 16+)
- **Cost:** free, no referral
- **How to apply:** "Formulaire de demande de service" on the site, or phone the Welland reception
- **URLs:** `https://www.cschn.ca/` — LOADED-OK (200, 273,481 bytes). ⚠ **`https://cschn.ca/` 301s to `www.cschn.ca` and a non-following client gets a zero-byte body** — our carried Hamilton row stores the bare host. `https://www.cschn.ca/contactez-nous/` — LOADED-OK (200, 179,088 bytes)
- **Contact:** **810 rue East Main, Welland, ON L3B 3Y4 · Tél 905-734-1141 · sans frais 1-866-885-5947 · fax confidentiel 905-734-1017.** Hours: Mon/Wed 8:30–17:00, Tue/Thu 8:30–20:00, Fri 8:30–16:30. COPD clinic: **1 promenade Vanier, Welland, ON L3B 1A1 · 905-714-9935.** All from `/contactez-nous/`.
- **Currency evidence:** WordPress `wp-json/wp/v2/pages` gives per-page `modified` dates — `contactez-nous` **2026-04-17**, `apercu-des-services` **2026-07-21**, `soins-interdisciplinaires-en-sante-mentale-et-dependances` **2026-08-21** (today).
- **Confidence:** high
- **Modality + provenance:** O. Reg. 398/93 enumeration via e-Laws REST → own-site read of cschn.ca → wp-json page index.
- **Already carried?** `grep -i cschn data/local_resources.csv data/programs.csv` → **2 / 1**: `loc_cschn_hamilton` and `prog_cschn_ergotherapie`, both scoped `Hamilton`. **The ORGANISATION is carried; the NIAGARA SITE is not.** This is an area-scope gap, not a duplicate — do not author a second CSCHN org row, add the Welland site/area.

### Foyer Richelieu Welland — the francophone long-term care home, designated — recorded as OUT OF SCOPE with the reason, so it is not re-swept
- **What it is:** A French-language long-term care home in Welland.
- **Who runs it:** Foyer Richelieu Welland; **designated public service agency, O. Reg. 398/93 item 105** — "in respect of the programs carried out on behalf of the Ministry of Long-Term Care."
- **Which municipality:** Welland
- **Catchment:** francophone LTC for the Niagara region (per the designation and NOHT's French-services page)
- **Disability hook:** none published that reaches V1's population.
- **Ages:** LTC admission in Ontario is 18+, but the resident population is overwhelmingly 65+.
- **Cost:** provincial LTC co-payment
- **How to apply:** Ontario Health atHome (HNHB)
- **URLs:** identified from the regulation; own site not read (deprioritised once scope failed)
- **Contact:** not collected
- **Currency evidence:** current designation in the consolidated O. Reg. 398/93
- **Confidence:** low
- **Modality + provenance:** O. Reg. 398/93 enumeration
- **Already carried?** `grep -i Richelieu data/` → 0 / 0. **Recorded as a deliberate scope exclusion (65+ / LTC), not as a find.**

### Programme luttant contre la violence faite aux femmes et les agressions à caractère sexuel (CSCHN Welland) — the ONLY French-language sexual-violence service in Niagara, and its eligibility prose names functional limitations
- **What it is:** A French-language women's-violence and sexual-assault program — individual confidential counselling by appointment, women's support groups, community prevention and awareness, a human-trafficking program, school workshops, and an anonymous-reporting route for Niagara.
- **Who runs it:** Centre de santé communautaire Hamilton/Niagara (designated agency, O. Reg. 398/93 item 38); funded by the Government of Ontario — the page's own footer: "Ce programme bénéficie du soutien financier du Gouvernement de l'Ontario."
- **Which municipality:** Delivered from the **Welland** site (810 rue East Main); francophone Niagara-wide.
- **Catchment:** francophone Hamilton + Niagara
- **Disability hook:** verbatim — "offert à toute femme francophone âgée de **16 ans et plus** … sans égard à sa race, son origine, sa culture, sa religion, son orientation sexuelle, son âge, son statut socio-économique ou **ses limitations fonctionnelles**." ⚠ This is a non-exclusion clause naming functional limitation, not a disability-specific stream — say so when phrasing eligibility.
- **Ages:** 16+
- **Cost:** free
- **How to apply:** all individual services are by appointment — "Formulaire de demande de service" or phone 905-734-1141
- **URLs:** `https://www.cschn.ca/programme-luttant-contre-la-violence-faite-aux-femmes-et-les-agressions-a-caractere-sexuel/` — LOADED-OK (200, 178,543 bytes)
- **Contact:** 810 rue East Main, Welland ON L3B 3Y4 · 905-734-1141 · 1-866-885-5947. Provincial French crisis line named on the page: **Fem'aide 1-877-336-2433**.
- **Currency evidence:** wp-json `modified` = **2025-01-10** for this page; the site's contact page 2026-04-17 and the mental-health page 2026-08-21.
- **Confidence:** medium-high
- **Modality + provenance:** own-site read of cschn.ca reached from the O. Reg. 398/93 designation list; corroborated by healthline node 10669 which lists Fem'aide for Niagara.
- **Already carried?** `grep -i 'violence faite aux femmes\|Fem.aide' data/` → 0 / 0. NOT carried.

### CSCHN Sécurité alimentaire (Welland) — Good Food Box, collective kitchen and a monthly pop-up market, in French, in Welland
- **What it is:** A four-part food-security program at the Welland francophone health centre: Good Food Box (affordable fresh produce), a community garden, a monthly discounted pop-up market, and a monthly collective kitchen producing cheap freezable meals.
- **Who runs it:** Centre de santé communautaire Hamilton/Niagara — charity/CHC tier
- **Which municipality:** **Welland** (the pop-up market runs at the Welland and Hamilton sites)
- **Catchment:** CSCHN clients and the francophone community; Good Food Box explicitly "Offert à Welland"
- **Disability hook:** ⚠ **NONE published.** The page states no disability eligibility and no delivery-to-the-door option — the Good Food Box is pickup at CSCHN Welland or a partner site. Logged as an honest partial for the food-security axis, not as a disability program.
- **Ages:** not stated
- **Cost:** "produits frais et abordables"; pop-up market "à prix réduits"; collective kitchen "à petits prix"
- **How to apply:** Good Food Box — Kristopher, **905-734-1141 ext. 2323**, or order online (the ordering site is English-only, which the page says outright: "en anglais seulement"). Collective kitchen — Rachel, **905-734-1141 ext. 2219**.
- **URLs:** `https://www.cschn.ca/securite-alimentaire/` — LOADED-OK (200, 178,591 bytes)
- **Contact:** 905-734-1141, 810 rue East Main, Welland
- **Currency evidence:** the page publishes **dated 2026 pop-up market dates** — 23–24 April, 28–29 May, 25–26 June, 23–24 July, **27–28 August 2026**, 22–23 October, 26–27 November 2026. wp-json `modified` 2026-03-10.
- **Confidence:** medium (real and current; the disability hook is absent)
- **Modality + provenance:** own-site read of cschn.ca
- **Already carried?** `grep -i 'Good Food Box' data/local_resources.csv data/programs.csv` → checked, see hunt record. NOT carried for Niagara.

### ON y va — Centre pour l'enfant et la famille, site de Welland (CSCHN) — the only FRENCH-language EarlyON in Niagara, and the whole region's francophone 0–6 door
- **What it is:** The French-language EarlyON Child and Family Centre for Niagara — free drop-in programs, early-development professional advice, early literacy programs, and parent workshops, all in French.
- **Who runs it:** CSCHN, as the licensed EarlyON (CPEO) operator; provincially funded, delivered locally
- **Which municipality:** **Welland** — "Nous avons un site ON y va dans la région du Niagara et deux sites pour la région de Hamilton." The Niagara site is the Welland one.
- **Catchment:** francophone families across the Niagara region; the Niagara site is single
- **Disability hook:** ⚠ **Partial and honest.** The page's own offer includes "d'obtenir les **conseils de professionnels du développement de la petite enfance**" and "de découvrir les autres services à la famille offerts dans votre collectivité" — i.e. developmental advice and onward referral, which is the EarlyON developmental-screening function. It does **not** publish a specialized developmental / infant-development / preschool-speech stream. See the earlyon-dev axis section for what does.
- **Ages:** "enfants de la naissance à six ans et à leurs familles"; "Le CPEO est destiné aux parents, tuteurs/tutrices ayant des enfants de 0 à 6 ans."
- **Cost:** free — "offrent gratuitement des programmes de haute qualité"
- **How to apply:** drop in; calendars published monthly
- **URLs:** `https://www.cschn.ca/on-y-va-centre-pour-enfant-et-la-famille/` — LOADED-OK (200, 197,109 bytes). ⚠ The slug on the nav differs from the slug that resolves: `/on-y-va-centre-pour-**lenfant**-et-la-famille/` returns **404** (162,178-byte body with full chrome — another false-look-alike); the live slug is `/on-y-va-centre-pour-enfant-et-la-famille/`.
- **Contact:** **Welland: 905-734-1141 poste 2234 ou 2125.** (Hamilton Barton: 905-528-0163 poste 3297/3228.)
- **Currency evidence:** wp-json `modified` **2026-08-19** (two days before this pass), an **August 2026** activity calendar, and a live service notice — "ANNONCE IMPORTANTE : le site ON y va de Notre-Dame sera fermé jusqu'à nouvel ordre" (a Hamilton site, not the Niagara one).
- **Confidence:** high (existence + currency), medium-low on disability specificity
- **Modality + provenance:** own-site read of cschn.ca; the working slug found via `wp-json/wp/v2/pages`
- **Already carried?** `grep -i 'ON y va\|EarlyON' data/` → see hunt record; NOT carried for Niagara.

## AXIS 2 — EARLYON / SPECIALIZED DEVELOPMENTAL STREAMS

### Infant & Child Development Program (ICDP) — Niagara Children's Centre — Niagara's birth-to-school-entry home-visiting developmental program, and it MOVED TO A NEW OPERATOR ON 2025-04-01
- **What it is:** A free, voluntary, primarily **home-visiting** program in which an infant development consultant partners with the family — developmental screening and assessment, an individual Family Service Plan, monitoring, and help getting into other services.
- **Who runs it:** **Niagara Children's Centre**, funded by MCCSS; member of the Ontario Association for Infant and Child Development (OAICD). Provincial program, locally delivered.
- **Which municipality:** all twelve — "children who live in the Niagara Region"
- **Catchment:** verbatim — "supports children who live in the **Niagara Region** from birth to school entry"
- **Disability hook:** verbatim — "aims to support the growth and development of children who either **have a developmental disability or are at risk for developmental delays**." Eligibility list: born prematurely · "have a diagnosis that could impact their child's development" · multiple births · "experienced challenges at birth or early in life" · "Are experiencing developmental differences".
- **Ages:** birth to school entry
- **Cost:** free — "a voluntary, free program funded by the Province of Ontario"
- **How to apply:** self-referral by parents or legal guardians (no physician needed), or by a health professional/community partner, via the **online ICDP Referral Portal**; or phone an Intake Coordinator on **905-688-1890 ext. 110**
- **URLs:** `https://www.niagarachildrenscentre.com/infant-child-development` — LOADED-OK (200, 28,680 bytes); `https://www.niagarachildrenscentre.com/early-years` — LOADED-OK (200, 28,696 bytes)
- **Contact:** 905-688-1890 ext. 110; Niagara Children's Centre, 567 Glenridge Ave, St. Catharines ON L2T 4C2
- **Currency evidence:** the page's own banner — **"Starting April 1, 2025!"** — i.e. a dated operator transition. ⚠ **This is a "what changed" fact: ICDP in Niagara was NOT run by Niagara Children's Centre before 2025-04-01.** Any older source naming a different Niagara ICDP operator is stale. I did not establish the predecessor; flagged for the verifier.
- **Confidence:** high
- **Modality + provenance:** `sitemap.xml` enumeration of niagarachildrenscentre.com (the path is not in any prior Niagara file)
- **Already carried?** `grep -iE 'Infant.{0,3}Child Development' data/` → 0 local_resources / 1 programs (a non-Niagara row). NOT carried for Niagara.

### Inclusion Resource Services Model (IRSM) — Niagara Children's Centre — the special-needs resourcing that sits INSIDE licensed child care AND EarlyON sites, which is exactly what a generic EarlyON sweep walks past
- **What it is:** Niagara's child-care inclusion-support service: Registered Early Childhood Educators working as **Inclusion Quality Coordinators (IQCs)** embedded in the child's own child-care or EarlyON setting, with goals set jointly by family, child-care staff and the therapy team.
- **Who runs it:** Niagara Children's Centre (the CTC), delivering the CMSM-funded special-needs-resourcing function
- **Which municipality:** all twelve (region-wide CTC catchment)
- **Catchment:** children attending licensed childcare and EarlyON sites in Niagara
- **Disability hook:** verbatim — "provides specialized support to help children succeed in a fully integrated early years environment," in "Social Skills · Cognition · Gross Motor · Fine Motor · Speech and Language · Behavioural · Emotional"; "Their support ensures that all children are safely able to participate in activities at the childcare."
- **Ages:** licensed child care / EarlyON age band (0–school age)
- **Cost:** not stated on the page — this is the provincially funded SNR stream, normally free to the family. ⚠ Verify before publishing a cost.
- **How to apply:** ⚠ **NOT parent-initiated.** Verbatim: "IRSM services are available to children who are **referred and meet criteria through their Licensed Childcare or EarlyON setting**." The parent's route is to ask their child-care operator or EarlyON, not to phone the Centre. That is the operational fact a landing page never gives.
- **URLs:** `https://www.niagarachildrenscentre.com/preschool-resource` — LOADED-OK (200, 26,869 bytes). ⚠ The URL slug says "preschool-resource" and the page title says "Inclusion Resource Services Model" — a search on either name alone misses it.
- **Contact:** Niagara Children's Centre, 905-688-3550 / intake 905-688-1890 ext. 110
- **Currency evidence:** live page inside a sitemap whose sibling pages carry 2025–2026 program changes
- **Confidence:** medium-high (the cost line is unstated)
- **Modality + provenance:** sitemap.xml enumeration; the slug/title mismatch is why keyword sweeps missed it
- **Already carried?** `grep -i 'Inclusion Resource' data/` → 1 / 1, both **Peel** (`prog_pirs`) and a Brampton row. NOT carried for Niagara.

### Preschool Speech and Language Program — Niagara Children's Centre is the LEAD AGENCY — the Niagara equivalent of Hamilton's Early Words, and we carry Hamilton's but not Niagara's
- **What it is:** Ontario's Preschool Speech and Language Program for Niagara — assessment and intervention for speech and language delay, plus healthy speech/language/literacy promotion.
- **Who runs it:** **Niagara Children's Centre** — verbatim: "Niagara Children's Centre is the **lead agency in Niagara** for Ontario's Preschool Speech and Language Program."
- **Which municipality:** all twelve
- **Catchment:** Niagara Region
- **Disability hook:** "assist with the prevention, identification, assessment and treatment of **communication delays and disorders** in children and youth"; includes augmentative and alternative communication (AAC) prescription.
- **Ages:** **0–4 — "until August 31 of the year the child turns 4"** (the exact cut-off, quoted)
- **Cost:** free (provincial PSL program)
- **How to apply:** **parents/legal guardians can self-refer** for 0–4; school-age routes are separate (School-Age Active Rehabilitation for parents/primary care; School-Based Rehabilitation Services referred by school board administrative staff)
- **URLs:** `https://www.niagarachildrenscentre.com/speech-language-therapy` — LOADED-OK (200, 28,335 bytes)
- **Contact:** 905-688-1890 ext. 110 (intake); referrals page `/referrals`
- **Currency evidence:** the page carries the current three-stream referral split (0–4 / school-age active rehab / school-based), which matches the Centre's live referrals page read in Phase A on 2026-08-21
- **Confidence:** high
- **Modality + provenance:** sitemap enumeration + own-site read
- **Already carried?** `grep -i 'Preschool Speech' data/` → 6 / 5, none Niagara (`prog_early_words` is **Hamilton's**). NOT carried for Niagara — and note the two areas share a DSO but NOT a preschool speech lead agency.

### Infant Hearing Program — Language Services (Niagara Children's Centre, under ASCY) — the local delivery agent for a program we already carry at region level
- **What it is:** Speech-language pathology for children with permanent hearing loss identified by the Central South Infant Hearing Program, including **auditory verbal therapy (AVT)**, with progress monitoring roughly every 6 months.
- **Who runs it:** **Niagara Children's Centre** delivers the LANGUAGE services; the **lead agency is Affiliated Services for Children and Youth (ASCY), Hamilton**, which "services the communities of Niagara, Brant, Haldimand-Norfolk and Hamilton." MCCSS-funded.
- **Which municipality:** all twelve
- **Catchment:** verbatim — "IHP Language services are provided for children in the **Niagara Region** who have a hearing issue recognized by the Central South Hearing Program"
- **Disability hook:** permanent hearing loss, identified through universal newborn hearing screening
- **Ages:** "from infancy until the child transitions to school"; verbatim edge case — "If a family chooses not to send their child to school once they are eligible for their first year of kindergarten, **limited services will be available until the child reaches second-year kindergarten age**."
- **Cost:** free
- **How to apply:** ⚠ **no self-referral** — "Referrals come to Niagara Children's Centre **directly from the Central South Infant Hearing Program**"; a worried parent's route is their family doctor.
- **URLs:** `https://www.niagarachildrenscentre.com/infant-hearing-program` — LOADED-OK (200, 28,228 bytes)
- **Contact:** Niagara Children's Centre 905-688-3550 / 905-688-1890 ext. 110
- **Currency evidence:** live page naming the current lead-agency partnership
- **Confidence:** high
- **Modality + provenance:** sitemap enumeration
- **Already carried?** `grep -i 'Infant Hearing' data/` → 5 / 8; `prog_central_south_infant_hearing` (ASCY) already names Niagara in its catchment. **The PROGRAM is carried; the Niagara delivery agent for language services is not.** Do not author a duplicate program row — attach the local delivery detail.

### Services disponibles en français (Niagara Children's Centre) — an honest partial French-service claim, and the exact case the "French referral notice vs French service" trap is about
- **What it is:** The CTC's published French-language service position: **speech-language therapy IS delivered in French**; all other therapies are offered with **interpreters**; the Centre states it is still building capacity.
- **Who runs it:** Niagara Children's Centre
- **Which municipality:** all twelve
- **Catchment:** verbatim — "Les enfants habitant dans **la région du Niagara** sont admissibles."
- **Disability hook:** verbatim — "Nous offrons des services de réadaptation et de soutien pour les enfants et les jeunes ayant des **délais et des troubles physiques, de développement et de communication**."
- **Ages:** 0–21 depending on program
- **Cost:** free
- **How to apply:** "Les parents, les guardiens et les médecins peuvent référer un enfant en appelant au **905 688 1890, poste 110**… Veuillez nous indiquer si vous avez besoin de nos services en français."
- **URLs:** `https://www.niagarachildrenscentre.com/servicesavailableinfrench` — LOADED-OK (200, 27,775 bytes). A parallel French site tree exists at `/fr/…` (`fr/accueil`, `fr/early-years`, `fr/contactus`, `fr/notre-histoire` — 17 slugs in the sitemap).
- **Contact:** 905-688-1890 ext. 110
- **Currency evidence:** the page is in the live sitemap alongside 2025–2026 program pages
- **Confidence:** medium-high
- **Modality + provenance:** sitemap enumeration
- **Already carried?** 0 / 0 for Niagara Children's Centre entirely.
- **⚠ Why this block exists:** the page states plainly — "Il faudra encore **quelques années** pour atteindre cet objectif" — i.e. French capacity is a multi-year build, not a current full service. Only **orthophonie** is a real French service today; everything else is interpreted. **That distinction is the francophone trap in this task, resolved in the source's own words, and it must survive into any row we write.**

## AXIS 4 — JUSTICE INVOLVEMENT (stigmatised class — own-site provider-set read done)

### Dual Diagnosis Justice Case Management (Southern Network of Specialized Care, hosted by Bethesda, Thorold) — THE developmental-disability diversion program, with a direct 1-800 line, and we carry only the Central East network
- **What it is:** Cross-sector case management that **diverts a person with a developmental disability or dual diagnosis out of the criminal justice process** into services or treatment instead of trial and/or incarceration.
- **Who runs it:** **Southern Network of Specialized Care (SNSC)**, part of the provincial Community Networks of Specialized Care (CNSC), hosted by **Bethesda** (a Niagara-based MCCSS-funded developmental services agency). Provincial program, locally hosted.
- **Which municipality:** hosted in **Thorold**; the network covers all twelve and beyond
- **Catchment:** the SNSC region of the provincial CNSC collaboration; routed through DSO Hamilton-Niagara for Niagara residents
- **Disability hook:** verbatim — "Cross-sector coordination support to **divert people with a developmental disability or dual diagnosis in conflict with the law**, where appropriate, through securing services or treatment in place of the usual criminal justice proceedings of the trial and/or incarceration."
- **Ages:** adults ("adults who have developmental disabilities with high support and complex needs")
- **Cost:** free (MCCSS-funded)
- **How to apply:** ⭐ verbatim, and this is the operationally valuable bit — "**You may access the Dual Diagnosis Justice Case Management program DIRECTLY at 1.800.789.1773** or through the DSO at 1.877.376.4674." A family does **not** have to go through DSO first for this one, which is the opposite of the Passport routing.
- **URLs:** `https://www.bethesdaservices.com/en/adult/southern-network-of-specialized-care` — LOADED-OK (200, 35,899 bytes). ⚠ **The `/en/` prefix is mandatory** — `/adult/southern-network-of-specialized-care` returns a 404 carrying a 32,313-byte full-chrome body (another false-look-alike; every wrong path on this Wix host returns the same byte count).
- **Contact:** Bethesda, **3280 Schmon Parkway, Thorold, ON L2V 4Y6 · 905.684.6918 · adultserviceinfo@bethesdaservices.com**; DDJCM direct **1-800-789-1773**
- **Currency evidence:** live page inside the site's current sitemap (280 URLs), alongside `youth/service-guide-summer-2026` and `youth/march-break-mini-guide-2026`
- **Confidence:** high
- **Modality + provenance:** own-site read of the obvious DD provider (Bethesda) → `sitemap.xml` enumeration surfaced the justice slugs, which no keyword sweep for "court diversion Niagara" would reach
- **Already carried?** `grep -i 'Southern Network of Specialized Care' data/` → **0 / 0**; `grep -i 'Community Networks of Specialized' data/` → 2 / 0, but the carried row is **`loc_cnsc_central_east` — the wrong network for Niagara.** New.

### Court Diversion & Support — CMHA Niagara — the mental-illness limb of the same axis, four offices across the region
- **What it is:** Community Support Workers assist people living with a mental illness who are charged with minor offences — at court, in detention centres, and on release from custody — to transition back into the community.
- **Who runs it:** Canadian Mental Health Association, Niagara Branch — charity, Ontario Health/MOH-funded
- **Which municipality:** offices in **St. Catharines, Niagara Falls, Fort Erie and Welland**; region-wide service
- **Catchment:** Niagara region — "the Niagara region's leading provider of adult mental health services (16 years and older)"
- **Disability hook:** verbatim — "**Individuals living with a mental illness who are charged with minor offences** are assisted by Community Support Workers at court, detention centres and upon release from custody, to help them transition back into the community."
- **Ages:** 16 and older
- **Cost:** free — "CMHA Niagara offers **free** programs, services, consultations and resources"
- **How to apply:** general line **905-641-5222**; the Mental Health & Addictions **ACCESS LINE** matches callers across "over 100 services across Niagara"
- **URLs:** `https://niagara.cmha.ca/what-we-do/` — LOADED-OK (200, 15,347 bytes), names the program in the service list; `https://niagara.cmha.ca/wp-content/uploads/2022/09/PS-August2022.pdf` — LOADED-OK (200), the Programs & Services brochure carrying the full description and the four addresses. ⚠ `cmhaniagara.ca` 301s to `niagara.cmha.ca`.
- **Contact:** St. Catharines **264 Welland Ave., Suite 103** (enter from Tasker St.) L2R 2P8 · Niagara Falls **6760 Morrison St.** L2E 6Z8 · Fort Erie **20 Jarvis St.** L2A 2S3 · Welland **570 King St.** L3B 3L1 · general 905-641-5222 · COAST crisis 1-866-550-5205 ext. 1 (24/7)
- **Currency evidence:** the `what-we-do` page is live and lists the program (wp-json `modified` 2023-08-22); the branch posted **"Accreditation Canada awards CMHA Niagara Exemplary Standing" dated 2025-12-05**. ⚠ The brochure PDF itself is dated **August 2022** — treat the addresses as needing a phone confirm.
- **Confidence:** medium-high
- **Modality + provenance:** own-site read; the program appears **only** in a prose sentence on `/what-we-do/` and in a PDF — it is on **no** program page, which is exactly why an index or a site-search sweep misses it.
- **Already carried?** `grep -i 'John Howard\|CMHA Niagara\|Court Diversion' data/` → 0 / 0. NOT carried.

### Victim Services Niagara — Victim Crisis Assistance Ontario (VCAO) — the on-scene victim response, co-located with Niagara Regional Police
- **What it is:** Ontario's Victim Crisis Assistance (VCAO) program for Niagara — immediate on-scene and short-term crisis response to victims of crime and sudden tragedy.
- **Who runs it:** Victim Services Niagara, provincially funded (MAG), **co-located at Niagara Regional Police Services HQ**
- **Which municipality:** based in **Niagara Falls**; region-wide
- **Catchment:** Niagara (healthline files it under "These services are **located in** Niagara")
- **Disability hook:** ⚠ **Not published on the index record.** The VCAO axis matters here because a victim with a disability is the hardest case, but I did **not** find a published disability stream. Logged honestly — see the hunt record's absence note.
- **Ages:** all
- **Cost:** free
- **How to apply:** referred by police at the scene, or phone
- **URLs:** healthline node 10464 `https://www.hnhbhealthline.ca/listServices.aspx?id=10464&region=Niagara` — LOADED-OK
- **Contact:** Niagara Regional Police Services, **5700 Valley Way, Niagara Falls, ON L2E 1X8 · 905-688-4111 ext. 5084**
- **Currency evidence:** healthline record with a © 2026 footer; the phone is NRPS's main line plus an extension
- **Confidence:** medium (index-sourced; I did not reach a first-party Victim Services Niagara site)
- **Modality + provenance:** healthline taxonomy node 10464, both region parameters
- **Already carried?** `grep -i 'Victim Services Niagara' data/` → 0 / 0.

### Victim/Witness Assistance Program (V/WAP) — St. Catharines and Welland courthouses — the two court doors, and NiagaraNorthWest has neither
- **What it is:** The Ministry of the Attorney General's court-based support for victims and witnesses through the criminal court process.
- **Who runs it:** Ontario Ministry of the Attorney General — provincial, delivered locally at the courthouse
- **Which municipality:** **St. Catharines** (Robert S.K. Welch Courthouse) and **Welland** (Welland Courthouse) — the only two
- **Catchment:** the two Niagara court jurisdictions
- **Disability hook:** ⚠ not stated on the index record; V/WAP's provincial mandate prioritises vulnerable victims but I did not read that on a first-party page in this pass. Do not publish a disability priority without it.
- **Ages:** all
- **Cost:** free
- **How to apply:** referral after charges are laid; Victim Support Line 416-314-2447
- **URLs:** healthline node 10464 — LOADED-OK
- **Contact:** St. Catharines — **59 Church St, L2R 7N8, 905-685-2671**; Welland — **102 East Main St, L3B 3W6** (Victim Support Line 416-314-2447)
- **Currency evidence:** healthline © 2026 record
- **Confidence:** medium
- **Modality + provenance:** healthline node 10464
- **Already carried?** `grep -i 'Victim/Witness' data/` → 0 / 0.
- **⭐ The per-municipality fact worth carrying:** running node 10464 with `region=NiagaraNorthWest` returns **NO located-in records at all** — Grimsby, Lincoln and West Lincoln have no victim-services or court-support office in them; both courthouses are at the eastern/central end. This is the same west-Niagara access pattern Phase A found for OW counters.

## AXIS 3 — SEXUALITY AND RELATIONSHIPS (stigmatised class — own-site provider-set read completed)

### Community Mental Wellness Clinic (Specializing in Sexuality), Community Living Welland Pelham — a named clinical sexuality service for people with intellectual and developmental disabilities, found on the one provider pass 1 never reached
- **What it is:** A specialized clinical assessment-and-treatment service for people with an intellectual or developmental disability who have had difficulties related to sexuality — including where those difficulties have brought them into contact with the criminal justice system.
- **Who runs it:** **Community Living Welland Pelham** (MCCSS-funded developmental services agency), with a clinical team including a consultant who is an **Adjunct Assistant Professor, Department of Psychiatry & Behavioural Neurosciences, McMaster University** (Michael G. DeGroote School of Medicine) and in private practice in **Fonthill**.
- **Which municipality:** **Welland and Pelham** (head office Welland; the clinical consultant's practice is in Fonthill, Pelham). Access is via DSO, which is region-wide, so the practical catchment is likely wider than the two towns — ⚠ the page does not say, so do not widen it without checking.
- **Catchment:** not stated on the page beyond the agency's own Welland–Pelham mandate and the DSO referral gate
- **Disability hook:** verbatim — "The community clinic is a specialized service that supports **individuals with intellectual/developmental disabilities who have experienced challenges related to sexuality, sometimes resulting in intersections with the criminal justice system.** Assessment and treatment is based on a Biological, Psychological and Socio-environmental Model of Care."
- **Ages:** adults (it sits under "Services → For Adults")
- **Cost:** not published
- **How to apply:** ⚠ **a two-stage gate, quoted:** "Requirements for clinical services: **Referral from Developmental Services Ontario** · **Referral from family physician and/or psychiatrist (once admission into the clinic has been confirmed)**." Access route: DSO **1-877-376-4674** (Niagara direct 289-477-5305). "Please note there is a referral process for all of the listed services."
- **URLs:** `https://clwp.ca/services/for-adults/` — LOADED-OK (200, 26,510 bytes); `https://clwp.ca/contact/` — LOADED-OK (200, 29,959 bytes). ⚠ **`http://www.cl-wellandpelham.ca/` 301s to `https://clwp.ca/`** — both live, `clwp.ca` canonical.
- **Contact:** Head Office **535 Sutherland Avenue, Welland, ON L3B 5A4 · 905-735-0081 · fax 905-735-9431 · communityliving@cl-wellandpelham.ca**. Employment Services: Seaway Mall, 800 Niagara Street Suite RR1, Welland L3C 5Z4, 905-732-1023.
- **Currency evidence:** page footer "**© Copyright 2026 Community Living Welland Pelham**"
- **Confidence:** high on existence and eligibility prose; medium on catchment and cost (unpublished)
- **Modality + provenance:** ⭐ **The registry route pass 1 named but did not run.** `dsontario.ca/funded-services` → the DSO Hamilton-Niagara "Niagara:" block gives the ten MCCSS-funded agencies **with their canonical URLs** → own-site read of each. The clinic appears on **one services page, inside a long list, with no matching sitemap slug** — the exact London pattern.
- **Already carried?** `grep -i 'Community Living Welland\|Community Mental Wellness Clinic' data/local_resources.csv data/programs.csv` → 0 / 0. NOT carried.
- **⚠ This also SETTLES a pass-1 open question.** `08_axes_subD_daily2.md` recorded a conflict: NOHT gives `clwp.ca`, DSO's link was `cl-wellandpelham.ca`. **Both resolve; `cl-wellandpelham.ca` 301s to `clwp.ca`, and the email address on the contact page is still `@cl-wellandpelham.ca`.** No correction is due to either side.

### Socio-Sexual Education and Consultation, and Sex Therapy (Bethesda Adult Clinical Services) — re-emitted in parseable form; pass 1 found this and the register never saw it
- **What it is:** Two named, clinician-delivered sexuality services for adults with developmental disabilities, inside Bethesda's Adult Clinical Services (Mental Health and Wellness list).
- **Who runs it:** **Bethesda**, the region's largest developmental-services agency, headquartered in Niagara
- **Which municipality:** **Thorold** (3280 Schmon Parkway; Niagara Family Centre at 3310 Schmon Parkway)
- **Catchment:** verbatim — "In **Hamilton, Niagara, Brant, Haldimand and Norfolk Regions**, Bethesda's Adult Clinical Services provides comprehensive person-centred assessments, treatments, consults, and educational and training opportunities."
- **Disability hook:** the whole Adult Clinical Services stream is for adults with developmental disabilities; the service list carries "**Sex Therapy**" and "**Socio-Sexual Education and Consultation**" as named items, alongside two body/identity therapy groups — "**MAP (Mapping My Body and Emotions)**" and "**Wonder of Me**".
- **Ages:** adults
- **Cost:** not published
- **How to apply:** ⚠ a gate, not a phone number — "You can access these services through **Developmental Services Ontario (DSO)**": Hamilton-Niagara Region **1-877-376-4674**, Niagara direct **289-477-5305**. A person must already be DSO-eligible. Documented exception: Occupational Therapy is "**Not accessed through DSO**".
- **URLs:** `https://www.bethesdaservices.com/en/adult/clinical-services` — LOADED-OK (200, 213,669 bytes, read in pass 1 and re-confirmed live this pass via the site's 280-URL sitemap)
- **Contact:** **905.684.6918 · adultserviceinfo@bethesdaservices.com · 3280 Schmon Parkway, Thorold, ON L2V 4Y6**
- **Currency evidence:** site footer "Copyright 2026"; sitemap carries `youth/service-guide-summer-2026`, `youth/march-break-mini-guide-2026`, `adult/adult-resources-winter-service-guide-2026`
- **Confidence:** high on existence and the DSO gate; medium on what Sex Therapy consists of (it is a list entry, not a described program)
- **Modality + provenance:** pass 1 `08_axes.md` axis 11, own-site read; **re-emitted here because pass 1's heading was `## ⭐⭐ Bethesda — …`, which `w1_extract_pool_candidates.py` does not match (it needs `### <Name>`).** This is the same "invisible findings" failure the pass-2 brief was written about, and it is why the sexuality axis measured 0 rows despite pass 1 having done the work.
- **Already carried?** `grep -i 'Socio-Sexual\|Sex Therapy' data/` → 0 / 0. `loc_bethesda` exists but describes only the CHILDREN'S/autism stream — Bethesda's entire adult half is absent from our data.

### Community Living Port Colborne–Wainfleet — Youth Program (13–21) with healthy-relationships life-skills training — the only relationships content found in the two smallest municipalities
- **What it is:** A Friday-night social program for young people with developmental disabilities, community- and centre-based (movies, bowling, mall, video games, concerts, eating out), **with life-skills training attached**.
- **Who runs it:** Community Living Port Colborne–Wainfleet (CLPCW), MCCSS-funded agency; the children/youth programs are **grant-funded**, not core-funded
- **Which municipality:** **Port Colborne and Wainfleet** — the source is explicit: "Providing services and support coordination to families in the **Port Colborne and Wainfleet area**."
- **Catchment:** Port Colborne and Wainfleet
- **Disability hook:** the agency's whole mandate is developmental disability; the SSAH text on the same page confirms it — "helps families who are caring for a child with **developmental and/or physical disabilities**."
- **Ages:** **13–21**
- **Cost:** not published. Funding stated: "Children/Youth programs are funded by grants provided to CLPCW from the **United Way, Niagara Community Foundation, Canada Summer Jobs and the City of Port Colborne**." ⚠ Grant-funded youth programs are the most likely in the area to lapse — treat currency as needing a phone confirm.
- **How to apply:** "PLEASE CONTACT **905-835-8941 EXT 136 or 124**"
- **URLs:** `https://www.portcolbornecommunityliving.com/wp-json/wp/v2/pages` — LOADED-OK (200, 505,776 bytes, 33 pages). ⚠ **The rendered site is a JS shell** — the home page's only links are `javascript:void(0)` and `/sitemap.xml` 404s with a 56,834-byte chrome body. The `wp-json` REST route is the only way in, exactly as the finder brief predicts.
- **Contact:** 905-835-8941 ext. 136 / 124; self-advocate group line 905-835-8941 ext. 175
- **Currency evidence:** live wp-json content; the page names Canada Summer Jobs as a current funder
- **Confidence:** medium-low on the sexuality axis specifically — "healthy relationships" is **one clause inside a life-skills list**, not a described program. Logged because a one-clause mention is precisely what this axis exists to catch, and because it is the only such mention in Port Colborne or Wainfleet.
- **Modality + provenance:** DSO funded-services register → canonical URL → wp-json content scan for sexuality/relationship terms across all 33 pages
- **Already carried?** `grep -i 'Port Colborne' data/local_resources.csv data/programs.csv` → 0 / 0.
- **Also on the same page, worth a separate look:** "**Contact CLPCW for assistance in completing the SSAH application**" — a named agency that will help fill in a provincial application form, which is the same shape as the DTC/RDSP axis.

## AXIS 5 — DTC / RDSP (and it answers the service-dog and military axes too)

### NCIL Advocacy Services (Niagara Centre for Independent Living) — the one body in Niagara that will actually help you fill in a Disability Tax Credit form and open an RDSP, and it also does service-dog and Veterans Affairs applications
- **What it is:** NCIL's Individual & System Advocacy program — hands-on help applying for and navigating disability benefits, transport, housing and health systems. It is the only Niagara body I found that names the DTC and the RDSP as things it helps with.
- **Who runs it:** **Niagara Centre for Independent Living**, an accredited member of Independent Living Canada ("one of 24 centres"). Charity. "This program is funded in part by **United Way Niagara**" and "in part by the **Ontario Ministry of Children, Community & Social Services**."
- **Which municipality:** office in **St. Catharines**; serves all twelve — "individuals who live with a disability, **living in the Niagara Region**"
- **Catchment:** Niagara Region (the Direct Funding limb extends to "the **Niagara and Brantford** areas")
- **Disability hook:** ⭐ verbatim, the line the whole axis was looking for — "**Financial stability** — Assistance with **ODSP applications, discretionary benefits, CPP disability applications, LTD applications, Veteran's Affairs Canada, disability tax credit, RDSPs and related advocacy.**" And, for the service-dog axis — "**Transportation/Mobility** — Applications for **Niagara Specialized Transit, Paratransit systems, service dogs, accessing ADP for assistive devices, OMOD transportation, home modification programs.**" And — "**Supporting Seniors** with disabilities, **education & prevention of elder abuse**."
- **Ages:** adults; the Direct Funding limb is **16 and over**
- **Cost:** free
- **How to apply:** ⭐ **Advocacy: 905-684-7111 ext. 222.** (Direct Funding: ext. 231. Community Participation/peer supports: ext. 225, and that one is **DSO-referred only**.) The advocacy line is **not** DSO-gated — that matters, because almost everything else on this axis in Niagara is.
- **URLs:** `https://www.ncil.ca/wp-json/wp/v2/pages?per_page=100` — LOADED-OK (200, 34,779 bytes, 4 pages, full content). `https://www.ncil.ca/` — LOADED-OK (200, 29,247 bytes). ⚠ The site has **only four pages**; the entire service catalogue is on one of them, which is why a sitemap or a search sweep reads it as thin.
- **Contact:** **122 Queenston St, St. Catharines, ON L2R 2Z3 · 905-684-7111** (ext. 222 advocacy / 231 Direct Funding / 225 community participation)
- **Currency evidence:** the page carries a live job posting — "**Direct Funding Community Facilitator(s), TWO positions**" — a hiring notice is first-party evidence the program is running; and the About page says "Celebrating **35 Years** serving Niagara."
- **Confidence:** high
- **Modality + provenance:** healthline node 10448 ("Financial Assistance for People with Disabilities", `region=Niagara`) surfaced NCIL's **Direct Funding** record only; the DTC/RDSP advocacy is invisible to the index and lives in a paragraph on NCIL's own `services-support` page, reached via `wp-json`.
- **Already carried?** `grep -i 'Niagara Centre for Independent Living' data/local_resources.csv data/programs.csv` → **0 / 0.** NOT carried.

### Healthline node 10448 "Financial Assistance for People with Disabilities" (Niagara) — the enumeration behind the DTC/RDSP absence, recorded so nobody re-runs it
- **What it is:** The regional health index's whole financial-assistance-for-disability category for Niagara. Included here as the evidence artifact for the absence, not as a candidate.
- **Who runs it:** thehealthline.ca / Ontario Health atHome
- **Which municipality:** region query
- **Catchment:** "These services are located in Niagara"
- **Disability hook:** the node's own definition — "Programs that provide financial assistance for people with physical and developmental disabilities."
- **Ages:** n/a
- **Cost:** n/a
- **How to apply:** n/a
- **URLs:** `https://www.hnhbhealthline.ca/listServices.aspx?id=10448&region=Niagara` — LOADED-OK (200, 26,347 bytes)
- **Contact:** n/a
- **Currency evidence:** © 2026 footer
- **Confidence:** high (as an enumeration artifact)
- **Modality + provenance:** taxonomy node handed over by pass 1's `08_axes_subD_daily2.md` as unswept; swept here
- **Already carried?** n/a
- **⚠ THE RESULT, which is the finding:** the node returns **exactly THREE located-in-Niagara records** — NCIL Direct Funding (122 Queenston St, 905-684-7111 ext. 231) · **Niagara Regional Housing — Niagara Renovates Program** (1815 Sir Isaac Brock Way, Thorold, 905-980-6000 ext. 3954) · ODSP St. Catharines Office (Garden City Tower, 301 St Paul St, Mezzanine Fl, 905-688-3022). **Everything else in the category is national or Toronto-based.** There is **no local DTC-clinic and no local RDSP-opening service listed** — the DTC/RDSP help that does exist in Niagara (NCIL advocacy) is not in the index at all, which is precisely the blind-spot case this pass was written to distinguish from an absence.

### Niagara Community Legal Clinic — ODSP / CPP-Disability representation, French-language services, and SEVEN satellite offices reaching the small municipalities
- **What it is:** Niagara's community legal clinic — free representation before boards and tribunals, and free summary legal advice with **no financial test** for advice.
- **Who runs it:** Niagara Community Legal Clinic, Legal Aid Ontario–funded (staff email domain is `lao.on.ca`)
- **Which municipality:** main offices **Welland** (15 Burgar Street, Suite 100) and **St. Catharines** (8 Church Street, 2nd Floor, L2R 3B3), plus satellite appointment locations in **Niagara Falls, Beamsville (Lincoln), Grimsby, Port Colborne, Thorold, Crystal Beach and Fort Erie** — quoted: "Appointments are available at our main Welland & St. Catharines location, and at satellite offices in Niagara Falls, Beamsville, Grimsby, Port Colborne, Thorold, Crystal Beach, and Fort Erie."
- **Catchment:** "low-income residents of the Niagara region"
- **Disability hook:** the practice-area list names "**Ontario Disability Support Program**" and "**Canada Pension Plan-Disability/Income Security Programs**" as areas it represents in — i.e. this is where an ODSP denial or a CPP-D denial gets appealed. It also lists "**French Language Services**" as a practice area, and "Wills and Powers of Attorney – **Temporarily Suspended**".
- **Ages:** all
- **Cost:** free; representation is financially tested, **summary advice is not** — "There are no financial eligibility restrictions when asking for summary advice."
- **How to apply:** **905-682-6635**, Mon–Thu 8:30–12:00 and 1:00–4:00; **Friday offices closed** (appointments booked by phone 8:30–noon). Fax 905-732-6133.
- **URLs:** `https://www.niagaracommunitylegalclinic.com/wp-json/wp/v2/pages?per_page=100` — LOADED-OK (200, 12,123 bytes, 19 pages). ⚠ **`niagaralegal.ca` 301s to `hooshmand.legal` — an unrelated private firm.** Do not publish that domain.
- **Contact:** as above
- **Currency evidence:** wp-json `modified` — `satellite-offices` **2025-06-09**, `community-justice` 2024-06-04. ⚠ The `shiw` page describes federal funding "**to March 31, 2024**" — that project has likely ended; do not publish SHIW as current.
- **Confidence:** high
- **Modality + provenance:** healthline node 10459 gave the two main offices; the **seven satellites are invisible to the index** and came from the clinic's own `get-legal-help` page via wp-json.
- **Already carried?** `grep -i 'Niagara Community Legal' data/` → 0 / 0.
- **⭐ Why this matters for the small municipalities:** it is the **only** body in this pass with a physical appointment location in **Grimsby, Beamsville (Lincoln), Port Colborne and Crystal Beach**. Every other service on these nine axes is St. Catharines / Welland / Niagara Falls.

### Queer Justice Project — Niagara Community Legal Clinic — 2SLGBTQ+ legal service including gender-ID-change affidavits, with staff trained in Safer Space practice
- **What it is:** The clinic's dedicated Two Spirit and LGBTQ+ service — human rights in employment and housing, the rights of trans and queer sex workers, and **free affidavit help for a gender identity change**.
- **Who runs it:** Niagara Community Legal Clinic, partnered with **OutNiagara**
- **Which municipality:** Welland and St. Catharines plus the seven satellites
- **Catchment:** "Niagara's diverse Two Spirit and LGBTQ+ communities" / Niagara peninsula
- **Disability hook:** ⚠ **none published.** This is on the sexuality axis as an identity-and-sexuality service, not a disability-keyed one. Recorded honestly: a disabled 2SLGBTQ+ resident reaches it through the same door as everyone else.
- **Ages:** all
- **Cost:** free — "We offer affidavit help for gender I.D. change, **to all members of the trans community** who need assistance in this area."
- **How to apply:** "Call **(905) 682-6635**, our main clinic intake number"
- **URLs:** `https://www.niagaracommunitylegalclinic.com/queer-justice-project-niagara/` (via wp-json) — LOADED-OK; the page also cites `https://queerjustice.ca/en/about-niagara/`
- **Contact:** 905-682-6635
- **Currency evidence:** ⚠ **weak — wp-json `modified` is 2021-11-24**, and the page describes a WGEC grant application as "recent". The clinic's main intake number is current (satellite page modified 2025-06-09), but **the project's current status needs a phone confirm.**
- **Confidence:** medium-low (currency)
- **Modality + provenance:** wp-json page enumeration of the legal clinic
- **Already carried?** `grep -i 'Queer Justice\|OutNiagara' data/` → 0 / 0.
- **⭐ Lead for whoever finishes this axis:** **OutNiagara** — described first-party as "the intersectional community organization for LGBTQ+ citizens on Niagara peninsula", running "the annual rainbow flag raising at the seats of government of Niagara's thirteen municipalities" and a WGEC-funded needs consultation. ⚠ Note the source says **thirteen** municipalities where Niagara has twelve lower-tier plus the Region — probably Region + 12. Not chased in this pass.

## AXIS 9 — MEALS (and the food-security limb)

### Meals on Wheels Niagara-wide routing table (Community Support Services of Niagara / Happy in my Home) — six operators mapped to all twelve municipalities, with an explicit disability (not seniors-only) eligibility line
- **What it is:** Hot and frozen meals delivered Monday to Friday, 11 a.m.–1 p.m., with a rotating seasonal menu and dietary restrictions accommodated. CSSN runs two of the six local operations itself and **publishes the phone number for the other four**, which is the artifact that makes this axis answerable for all twelve municipalities.
- **Who runs it:** **Community Support Services of Niagara, trading as "Happy in my Home"** — a volunteer-based not-for-profit — plus four partner operators. Charity tier.
- **Which municipality:** ⭐ the complete table, quoted from CSSN's own page:
  - **Lincoln / West Lincoln / Grimsby** — CSSN **Beamsville** office, 905-682-3800 **ext. 752**
  - **Welland / Pelham** — CSSN **Welland** office (Seaway Mall), 905-682-3800 **ext. 771**
  - **Fort Erie & Greater Fort Erie area** — **905-871-9366**
  - **Niagara Falls / Niagara-on-the-Lake** — **905-356-7548**
  - **St. Catharines / Thorold** — **905-682-0333**
  - **Port Colborne / Wainfleet** — **905-835-1581**
  That is **twelve of twelve municipalities covered by six operators**, and it is the only place I found the mapping written down.
- **Catchment:** CSSN's own service — "Our Meals on Wheels program services the **Welland/Pelham and Grimsby/Lincoln and West Lincoln** areas"; the partner list covers the rest of the region.
- **Disability hook:** ⭐ verbatim — "Are you an older adult (65+), **or an adult living with a disability**, that requires nutritiously balanced meals?" The agency describes itself throughout as serving "older adults and **adults living with disabilities**". **This is a seniors-titled service with a first-class, separately stated disability route — it is NOT seniors-only**, which is the exact distinction the meals axis asked for.
- **Ages:** 65+ **or** an adult of any age living with a disability
- **Cost:** "at a **nominal fee**"; "invoices are sent monthly and billed via **Direct Debit**; other payment plans may be available, please inquire". ⚠ No dollar figure is published.
- **How to apply:** phone the number for your municipality above, or complete the online **Client Interest Form** — "a member of our team will contact you in **2-3 business days**". Also bookable online ("Book Rides & Meals Online"). ⚠ Operational constraint worth carrying: "Choose the frequency of meals being delivered; **must be home to receive your meal**", and the program can be paused "for planned and unplanned absences".
- **URLs:** `https://happyinmyhome.ca/wp-json/wp/v2/pages?per_page=100` — LOADED-OK (200, 83,456 bytes, 25 pages, full content). ⚠ **`cssniagara.ca` and `communitysupportservicesofniagara.ca` both return curl exit 000** — the live domain is `happyinmyhome.ca`, the trading name, not the corporate name.
- **Contact:** main **905-682-3800**. Offices: **St. Catharines 320 Vansickle Rd., Unit 3** · **Beamsville 5046 Valleyview Rd.** · **Welland 800 Niagara St. (in the Seaway Mall)**. Email `cssn@cssn.ca`.
- **Currency evidence:** wp-json `modified` = **2026-07-15** for the Meals on Wheels page — five weeks before this pass.
- **Confidence:** high
- **Modality + provenance:** healthline node 10107 run over **both** `region=Niagara` and `region=NiagaraNorthWest` (the Beamsville office appears **only** in the NorthWest run) → own-site read via wp-json.
- **Already carried?** `grep -i 'Happy in my Home\|Community Support Services of Niagara' data/` → **0 / 0.** `Meals on Wheels` → 4 / 11, none Niagara.
- **⚠ One address discrepancy, both sides quoted:** CSSN's own page says "Beamsville Office: **5046** Valleyview Rd."; healthline node 10107 (`region=NiagaraNorthWest`) says "**5045** Valleyview Rd, Beamsville, ON L3J 1W7". One digit apart. Confirm before publishing.

### Snow Buddies (Community Support Services of Niagara / Happy in my Home) — region-wide volunteer snow clearing for adults with a disability, and it answers a question no municipal page in Niagara answers
- **What it is:** Volunteers (mostly high-school students earning community hours) clear snow from a client's **porch, stairs, walkway AND driveway** — a fall-prevention measure attached to the Safety at Home program.
- **Who runs it:** Community Support Services of Niagara ("Happy in my Home"), charity, with high schools across the region as partners
- **Which municipality:** **Niagara Region–wide** — the eligibility line says "within the Niagara Region", subject to "if a Snow Buddie is available in your neighbourhood"
- **Catchment:** Niagara Region
- **Disability hook:** verbatim — "Are you an older adult (65+) **or an adult living with a disability** within the Niagara Region that requires support with snow removal?"
- **Ages:** 65+ or an adult of any age with a disability
- **Cost:** volunteer-delivered; no fee stated (contrast the agency's explicitly fee-based Homemaking / Grocery Delivery / Transportation programs, and its **free** Safety at Home program)
- **How to apply:** Client Interest Form on the page; volunteer enquiries 905-682-3800 ext. 706, `cssn@cssn.ca`
- **URLs:** `https://happyinmyhome.ca/leaf-snow-buddies/` (read via wp-json) — LOADED-OK
- **Contact:** **905-682-3800 ext. 706 · cssn@cssn.ca**; St. Catharines 320 Vansickle Rd. Unit 3 · Beamsville 5046 Valleyview Rd. · Welland 800 Niagara St. (Seaway Mall)
- **Currency evidence:** wp-json `modified` **2026-01-22**, and a dated seasonal notice — "**Client registration for the 2025/26 winter season is now closed. Enrollment will re-open in July 2026.**" ⚠ **Today is 2026-08-21, so that notice is itself now stale** — enrollment should have reopened. Phone before telling a family it is closed.
- **Confidence:** medium-high
- **Modality + provenance:** wp-json page enumeration of happyinmyhome.ca, reached from the meals axis
- **Already carried?** `grep -i 'Snow Buddies' data/` → 0 / 0.
- **⭐ Why this matters:** Phase A established that **only four of twelve municipalities offer any snow assistance**, that **Grimsby explicitly refuses** ("please contact family, neighbours, or contractors"), and that **St. Catharines clears the sidewalk but NOT the driveway or the windrow**. Snow Buddies is a **region-wide charity service that clears the driveway** — it is the actual answer to the question the municipal pages cannot answer, and it is invisible from every municipal site.

### Grocery Delivery — Community Support Services of Niagara — the food-security limb the axis asked for: getting food to someone who cannot get to it
- **What it is:** A team member takes the client's grocery order by phone (identifying sales and discounts, prompting for non-consumables like toilet paper), and volunteers deliver it.
- **Who runs it:** Community Support Services of Niagara ("Happy in my Home"), charity
- **Which municipality:** Niagara Region, from the three offices (St. Catharines, Beamsville, Welland)
- **Catchment:** Niagara Region
- **Disability hook:** verbatim — "Are you an older adult (65+) **or an adult living with a disability** that is requiring support with placing your grocery order?"
- **Ages:** 65+ or an adult of any age with a disability
- **Cost:** ⚠ **fee-based** — "This is a fee-based service that is billed monthly via Direct Debit; other payment plans may be available, please inquire for details." No figure published.
- **How to apply:** **905-682-3800 ext. 718**, or the Client Interest Form
- **URLs:** `https://happyinmyhome.ca/grocery-delivery/` (via wp-json) — LOADED-OK
- **Contact:** **905-682-3800 ext. 718 · cssn@cssn.ca**; St. Catharines 320 Vansickle Rd. Unit 3 · Beamsville 5046 Valleyview Rd. · Welland 800 Niagara St. (Seaway Mall)
- **Currency evidence:** wp-json `modified` **2025-01-15**; the agency's meals page (same site) modified 2026-07-15
- **Confidence:** medium-high
- **Modality + provenance:** wp-json enumeration
- **Already carried?** 0 / 0.
- **⚠ The honest limit for the food-security axis:** this is a **paid** delivery service, not a food bank with delivery. See the hunt record for the food-bank-delivery absence.

## AXIS 8 — MILITARY / MFRC — NOT an absence: Niagara has a named MFRC of record

### Southwestern Ontario Military Family Resource Centre (SWOMFRC) — Hamilton satellite — Niagara IS inside a named MFRC's area of responsibility, so the axis is answered, not empty
- **What it is:** The Military Family Resource Centre whose formal area of responsibility includes the Niagara Region — community engagement and orientation, education and employment services, family separation and reunion, crisis and intervention, positive parenting and caregiving, and the Veteran Family Program.
- **Who runs it:** Canadian Forces Morale and Welfare Services (CFMWS) / SWOMFRC — federal, delivered locally
- **Which municipality:** ⚠ **no office inside Niagara.** The nearest is the **Hamilton satellite** at HMCS Star, and the centre's main body is in Southwestern Ontario. All twelve Niagara municipalities are served from outside the region.
- **Catchment:** verbatim from the centre's own page — "Our centre's area of responsibility covers **Southwestern Ontario from Windsor to Hamilton and the Niagara Region** including all of the following counties: Essex · Oxford · Kent · Wellington · Lambton · Waterloo · Huron · Brant · Middlesex · Haldimand-Norfolk · Elgin · **Hamilton-Wentworth** · Perth · **Niagara**." **"Niagara" is a named county in the list** — this is the documented catchment the axis needed.
- **Disability hook:** the family-support mandate is general, but CFMWS runs a **disability-specific** benefit for these families — see the next block. Serving members, **reserve** members and **veterans** and their families are all in scope, which matters in Niagara because the local units are reserve.
- **Ages:** families; the disability reimbursement limb is school-aged children and youth
- **Cost:** free
- **How to apply:** Hamilton satellite **905-972-4000 ext. 6623**; portal `cafconnection.ca`
- **URLs:** `https://cfmws.ca/southwestern-ontario/military-family-resource-centre` — LOADED-OK (200, 36,770 bytes, catchment quoted from the body); `https://www.hnhbhealthline.ca/displayservice.aspx?id=181341` — LOADED-OK (200, 17,654 bytes, the Hamilton satellite record); `https://www.cafconnection.ca/Southwestern-Ontario/Home.aspx` — LOADED-OK (200, 35,861 bytes)
- **Contact:** **MFRC, Bldg 1, 650 Catharine St N, Hamilton, ON L8L 4V7 · 905-972-4000 ext. 6623** (intersection Catharine St N and Guise St E — this is HMCS Star, Hamilton North End)
- **Currency evidence:** the CFMWS site publishes **dated 2026–2027 application windows** for its disability program (see next block) — a first-party dated artifact
- **Confidence:** high on catchment; medium on the Hamilton satellite's contact details (healthline-sourced)
- **Modality + provenance:** healthline node 10448's out-of-area section named **Veterans Affairs Canada — Hamilton District Office** as serving Niagara, which prompted the MFRC question; one WebSearch found SWOMFRC; the catchment was then read on cfmws.ca itself.
- **Already carried?** `grep -i 'Military Family Resource' data/local_resources.csv` → **1 / 0 — `loc_borden_mfrc`, the CFB BORDEN MFRC (Simcoe).** Wrong MFRC for Niagara. New.
- **⭐ THE FINDING FOR THE TASK:** the task asked me to establish whether a base or MFRC serves Niagara residents, and "if none does, that is a verified absence to write up." **It is NOT an absence.** Niagara is a named county in SWOMFRC's published area of responsibility. What IS true, and is the useful qualification, is that **there is no MFRC office located in Niagara** — the nearest door is Hamilton.

### Support Our Troops — National Child and Youth Disability Reimbursement Program — up to $2,500 a year for a military family's disabled child, with hard-dated 2026–27 application windows
- **What it is:** Financial reimbursement for **assessments/therapies and/or equipment** to help a dependent school-aged child with a disability access their education.
- **Who runs it:** Support Our Troops (the CAF charity arm of CFMWS) — "This program is **entirely funded by charitable donations**, submissions are accepted only while funding is available."
- **Which municipality:** national; reaches all twelve Niagara municipalities through SWOMFRC
- **Catchment:** Canadian Armed Forces families (the SWOMFRC catchment above is the local route in)
- **Disability hook:** verbatim — "Financial support for **school-aged children and youth with disabilities** to access their education curriculum… provides financial reimbursement (**up to a total of $2,500 per applicant per fiscal year**) for assessments/therapies and/or equipment to assist dependent school-aged children with disabilities access their education."
- **Ages:** school-aged dependent children and youth
- **Cost / value:** **up to $2,500 per applicant per fiscal year**, reimbursement
- **How to apply:** ⭐ **within a designated application window, and the windows are published** — verbatim: "**Application Window 1: 15 June 2026 – 3 July 2026 · Application Window 2: 15 October 2026 – 5 November 2026 · Application Window 3: 15 February 2027 – 5 March 2027.** Each application window accepts receipts dated at any time during the fiscal year, starting **1 April 2026**." Also: "Reimbursement requests will be accepted within designated application windows **or until the maximum funding amount for the application window is reached, whichever comes first**" — i.e. it can close early.
- **URLs:** `https://cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-reimbursement-program` — LOADED-OK (200, 28,414 bytes). ⚠ **The path with `/families/` in it (as linked from a sibling page) 404s** — the working path has no `/families/` segment.
- **Contact:** via SWOMFRC / Support Our Troops
- **Currency evidence:** ⭐ the three dated FY2026–27 application windows and the 1 April 2026 receipt start date — as current as evidence gets
- **Confidence:** high
- **Modality + provenance:** found in the CFMWS site's own navigation tree while reading the SWOMFRC catchment page — not searchable by any Niagara term
- **Already carried?** `grep -i 'Support Our Troops' data/` → **0 / 0.** NOT carried.
- **⚠ Deadline discipline:** Window 2 (15 Oct – 5 Nov 2026) is the next one open as of this pass. A family that misses a window waits four months.

## AXIS 7 — SERVICE DOGS

### Guide dog benefit — Ontario Works and ODSP — $84 a month, MANDATORY under the regulation, paid by Niagara Region OW and the ODSP St. Catharines office
- **What it is:** A monthly benefit for the care of a guide dog, payable to anyone on Ontario Works or ODSP who has one. It is not discretionary — the regulation says the benefit "**shall be paid**".
- **Who runs it:** Delivered by **Niagara Region (Ontario Works)** for OW recipients and by the **ODSP St. Catharines office** for ODSP recipients. Provincial rule, local administrator.
- **Which municipality:** all twelve — the OW administrator is the Region; the counters are the five Community Service Offices (Thorold admin, Fort Erie, Niagara Falls, Port Colborne, St. Catharines, Welland)
- **Catchment:** Ontario-wide entitlement; Niagara Region is the OW delivery agent for all twelve municipalities
- **Disability hook:** verbatim from both regulations — "**guide dog** — 5. If a member of the benefit unit has a guide dog, an amount **not exceeding $84 for the care of the guide dog**."
- **Ages:** any age within the benefit unit
- **Cost / value:** **$84 per month**
- **How to apply:** tell your OW or ODSP caseworker. Niagara Region social assistance **905-984-6900**; ODSP St. Catharines **905-688-3022** (Garden City Tower, 301 St Paul St, Mezzanine Fl, L2R 7R4).
- **URLs:** e-Laws REST `https://www.ontario.ca/laws/api/v2/legislation/en/doc-search/regulation/980134` — LOADED-OK (200, 76,601 bytes, **O. Reg. 134/98 s. 55 (1) para. 5** under PART VII OTHER BASIC FINANCIAL ASSISTANCE); `.../regulation/980222` — LOADED-OK (200, 69,843 bytes, **O. Reg. 222/98 s. 44 (1) para. 5**). Both enumerated, not grepped for a place name.
- **Contact:** as above
- **Currency evidence:** current e-Laws consolidation of both regulations, read 2026-08-21
- **Confidence:** high
- **Modality + provenance:** we already carry `prog_toronto_guide_dog_benefit` as a **Toronto** row describing it as a mandatory benefit; I checked the regulation to establish whether the same entitlement exists in Niagara. **It does, identically, in both the OW and the ODSP regulations.** The framing word is the regulation's own: s. 55 (1) — "The following benefits **shall be paid**."
- **Already carried?** `grep -i 'Guide Dog' data/` → 1 / 2, and the OW one is **`prog_toronto_guide_dog_benefit` — Toronto-scoped.** The Niagara equivalent is not carried, and the **ODSP** limb is not carried anywhere.
- **⭐ Why this matters:** it is the only service-dog MONEY that reaches a Niagara family, and it is invisible from every Niagara page. Nothing on `niagararegion.ca` mentions it.

### Lions Foundation of Canada Dog Guides — Oakville — the in-scope out-of-area provider: seven dog-guide programs, at NO COST, serving Niagara
- **What it is:** A national charity that breeds, trains and places dog guides across seven program areas, at no cost to the recipient.
- **Who runs it:** Lions Foundation of Canada Dog Guides — charity, Oakville
- **Which municipality:** based outside Niagara; **serves all twelve** (healthline files it as "located outside of Niagara, but **provide service to Niagara**", and the same for Niagara North West)
- **Catchment:** Canada-wide — every program description says "Canadians"
- **Disability hook:** ⭐ the seven programs, each with its own age gate, quoted:
  - **Canine Vision** — "Canadians (**14+ years**) who are blind or visually impaired"
  - **Hearing** — "Canadians (**16+ years**) who are deaf or hard of hearing"
  - **Service** — "Canadians (**14+ years**) who have a **physical or medical disability**… retrieve objects, open and close doors and appliances, and get help by barking or activating an alert system"
  - **Seizure Response** — "Canadians (**14 years or older**) diagnosed with **intractable epilepsy**"
  - **Autism Assistance** — "children (**ages 3-12**) on the autism spectrum"
  - **Diabetes Alert** — "Canadians (**14+ years**) who have **type 1 diabetes**"
  - **Facility Support** — for professional agencies, not individuals
- **Ages:** 3–12 (autism) / 14+ (vision, service, seizure, diabetes) / 16+ (hearing) — **the age gates differ per program and that is the operational fact a family needs**
- **Cost:** **free** — verbatim, "empower a Canadian living with a disability with a Dog Guide **at no cost to them**"
- **How to apply:** per-program application process at `/get-a-dog-guide/`; there is a published **applicant and client appeals** route
- **URLs:** `https://www.dogguides.com/get-a-dog-guide/` — LOADED-OK (200, 44,431 bytes); `https://www.dogguides.com/contact/` — LOADED-OK (200); `https://www.dogguides.com/applicant-and-client-appeals/` — enumerated from the link tree, not read
- **Contact:** **152 Wilson Street, Oakville, ON L6K 0G6 · (905) 842-2891 · TTY (905) 842-1585 · fax (905) 842-3373 · info@dogguides.com**. ⚠ healthline publishes the address as "**152 Wilson St**" and the org's own contact page says "**152 Wilson Street**" — consistent; an earlier note in this pass's raw index output showed "152 Wilson St, Oakville, ON L6K 0G6", same.
- **Currency evidence:** live site with a current gift shop, day-school program and events calendar; the org also runs a French mirror at `/fr/`
- **Confidence:** high
- **Modality + provenance:** healthline node **10977 "Service Animals"** (the node pass 1 handed over as unswept), run over both region parameters → own-site read
- **Already carried?** `grep -i 'Lions Foundation' data/` → **0 / 0.** We carry `loc_cope_service_dogs` (COPE, Barrie) which explicitly does **not** place guide, hearing, seizure-alert, diabetic-alert, autism or psychiatric dogs — i.e. **the carried row covers none of the six programs above.** New, and it fills a real hole.

### National Service Dogs — Cambridge — autism and PTSD service dogs, serving Niagara from outside it
- **What it is:** A charity training service dogs for autism and PTSD.
- **Who runs it:** National Service Dogs, Cambridge — charity
- **Which municipality:** outside Niagara; serves all twelve per healthline
- **Catchment:** "These services are located outside of Niagara, but provide service to Niagara" — and the same record appears under `region=NiagaraNorthWest`
- **Disability hook:** the organisation's published focus is autism and PTSD assistance dogs. ⚠ **I did not do the own-site read on this one** — the hook here is the index's classification plus the org's own strapline, not eligibility prose I read.
- **Ages:** not established in this pass
- **Cost:** not established in this pass
- **How to apply:** not established in this pass
- **URLs:** healthline node 10977 — LOADED-OK; the org's own site `nsd.on.ca` — **NOT loaded**
- **Contact:** **1286 Cedar Creek Rd, Cambridge, ON N1R 5S5 · 519-623-4188** (healthline record)
- **Currency evidence:** healthline © 2026 record only
- **Confidence:** medium-low — enumerated, not verified first-party
- **Modality + provenance:** healthline node 10977, both regions
- **Already carried?** `grep -i 'National Service Dogs' data/` → 0 / 0.

## AXIS 6 — FOOD SECURITY (with the small municipalities covered)

### GBF Community Services (Grimsby) — Transportation Program and Medical & Dental Assistance — the food bank that pays for a TAXI when you cannot get there, in a town with no in-town specialized transit
- **What it is:** GBF is Grimsby's food bank and community services agency. Two of its programs are in scope: a **Transportation Program** that pays for taxis to and from the food bank, and **Medical and Dental Programs** covering vision, foot care, oral health, medications and "health maintenance needs".
- **Who runs it:** GBF Community Services — registered charity
- **Which municipality:** **Grimsby** (40 Elm St)
- **Catchment:** Grimsby and area (healthline files it under `region=NiagaraNorthWest`, "located in Niagara North West")
- **Disability hook:** ⚠ **the hook is circumstantial, not eligibility-stated, and I will not overstate it.** Verbatim on transport — "**Small towns offer many benefits to their citizens but often lack public transportation. GBF recognizes that not all clients have their own transportation, and we are able to help clients with taxis for their grocery trips to and from the food bank.**" Verbatim on health — "Gaps exist in access to extended medical and dental needs. Many in our community struggle with the costs associated with **vision care, foot care, oral health care, medications, and health maintenance needs**."
- **Ages:** not stated
- **Cost:** free to the client
- **How to apply:** phone GBF; "Clients experiencing difficulties related to health are encouraged to speak to us about how we can help"
- **URLs:** `https://gbfgrimsby.com/health/` — LOADED-OK (200, 18,097 bytes); `https://gbfgrimsby.com/food/` — LOADED-OK (200, 18,426 bytes); `https://gbfgrimsby.com/page-sitemap.xml` — LOADED-OK (21 pages)
- **Contact:** **40 Elm St, Grimsby, ON L3M 4G3 · 905-309-5664 ext. 21** (food bank) · **ext. 25** (wellness/GWRx) · info@gbfgrimsby.com
- **Currency evidence:** the site's wellness page describes an active **"GWRx pilot project"** recruiting service-delivery partners and participants
- **Confidence:** medium (real and current; disability eligibility not stated)
- **Modality + provenance:** healthline node 10572 run over `region=NiagaraNorthWest` → the `displayService.aspx?id=194564` detail record, which is where the **correct domain** came from
- **Already carried?** `grep -i 'GBF\|Grimsby Benevolent' data/` → 0 / 0.
- **⭐ Why this matters for the task's small-municipality mandate:** Phase A established Grimsby "**cannot travel within Grimsby**" on specialized transit and that the Town **refuses** windrow clearing for medical need. GBF's taxi-to-the-food-bank is a concrete local workaround in exactly that town.

### West Lincoln Community Care (WLCC) — Smithville — Medical and Dental Assistance plus a wheelchair-accessible food bank, in the township with the fewest services in the region
- **What it is:** West Lincoln's food bank and community assistance agency; the in-scope limb is **Medical and Dental Assistance** — "Helping with costs associated with **vision care, foot care, dental care and medications**."
- **Who runs it:** West Lincoln Community Care — registered charity ("WLCC issues charitable tax receipts for donations $10 and over")
- **Which municipality:** **West Lincoln** (Smithville)
- **Catchment:** West Lincoln / South Grimsby (healthline's own Location field: "West Lincoln (South Grimsby)")
- **Disability hook:** ⚠ none stated as eligibility. Healthline's eligibility field reads "People experiencing poverty, homelessness, or **barriers in the community**", and the site's own medical/dental page is health-cost based. **Accessibility is stated: "Wheelchair Accessible."**
- **Ages:** not stated
- **Cost:** free
- **How to apply:** healthline's application field, verbatim — "**Call or visit * bring one piece of ID, proof of residence**"
- **URLs:** `http://westlincolncc.com/medical-dental-assistance/` — LOADED-OK (200, 35,877 bytes); `http://westlincolncc.com/sitemap.xml` — LOADED-OK (36 URLs); `https://www.hnhbhealthline.ca/displayService.aspx?id=182129` — LOADED-OK
- **Contact:** **2660 Industrial Park Rd, Smithville, ON L0R 2A0 · 905-957-5882 · wlcc@bellnet.ca**. Hours: **Tue, Thu 9:30am–4pm · Wed 2pm–6pm**; donations Mon–Sat 10am–4pm.
- **Currency evidence:** live site with a current calendar of events; healthline record © 2026
- **Confidence:** medium
- **Modality + provenance:** healthline node 10572 `region=NiagaraNorthWest` → `displayService.aspx` detail record for the correct domain
- **Already carried?** `grep -i 'West Lincoln Community Care' data/` → 0 / 0.
- **⚠⚠ A DOMAIN TRAP, and it is the dangerous kind:** the obvious guess **`wlcc.ca` resolves at HTTP 200 to `lubbersconstruction.com` — a construction company in Smithers, BRITISH COLUMBIA.** A 200 with a plausible body and a same-looking town name ("Smithville" vs "Smithers"). The real domain is **`westlincolncc.com`**, recovered from healthline's detail record. `westlincolncommunitycare.ca`, `.com` and `wlcommunitycare.ca` all return curl exit 000.

### Community Care of West Niagara — Beamsville — the Lincoln food bank, with a points-plus-perishables model
- **What it is:** Lincoln's food bank — "Supply of perishable and non-perishable food items for people and families in need * clients who are registered can access the food bank on a **monthly basis to use their points** and on a **weekly basis to access perishables and the free shelf**."
- **Who runs it:** Community Care of West Niagara — charity
- **Which municipality:** **Lincoln** (Beamsville); healthline Location field "Lincoln (North Beamsville)"
- **Catchment:** West Niagara
- **Disability hook:** ⚠ **none stated.** Accessibility is stated — "**Wheelchair Accessible**". Recorded for completeness of the small-municipality sweep, not as a disability program.
- **Ages:** not stated
- **Cost:** **Free**
- **How to apply:** register; Client Food Room **Tue–Thu 9am–3pm, Fri 9am–12 noon**
- **URLs:** `https://www.communitycarewn.ca/site/home` — LOADED-OK (200, 6,751 bytes — a thin Wix-style shell); `https://www.hnhbhealthline.ca/displayService.aspx?id=187209` — LOADED-OK
- **Contact:** **4309 Central Ave, Beamsville (PO Box 171, Beamsville L0R 1B0) · 905-563-5822 ext. 1**
- **Currency evidence:** the site publishes dated 2026 events — "**SEPT. 19, 2026 – Lions Food Drive**", "**DEC. 11, 2026 – The Great Holiday Food Drive**"
- **Confidence:** medium
- **Modality + provenance:** healthline node 10572, `region=NiagaraNorthWest`
- **Already carried?** 0 / 0.

### Village of Hope Niagara Food Bank (Jordan Station, Lincoln) — the fourth west-Niagara food bank, listed with contact but not taken to depth
- **What it is:** A food bank in Jordan Station.
- **Who runs it:** Village of Hope Niagara — charity
- **Which municipality:** **Lincoln** (Jordan Station)
- **Catchment:** Niagara North West per the index
- **Disability hook:** ⚠ not established — I did not reach a first-party site (`villageofhopeniagara.com` returns curl exit 000).
- **Ages:** not established
- **Cost:** not established
- **How to apply:** phone
- **URLs:** healthline node 10572 `region=NiagaraNorthWest` — LOADED-OK; own site NOT found
- **Contact:** **2540 South Service Rd, Jordan Station, ON L0R 1S0 · 905-562-3113**
- **Currency evidence:** healthline © 2026 record only
- **Confidence:** low — enumerated only. **Logged rather than omitted**, per the brief.
- **Modality + provenance:** healthline node 10572
- **Already carried?** 0 / 0.
