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

### Niagara Children's Centre — Services disponibles en français — a HONEST partial French-service claim, and the exact case the "French referral notice vs French service" trap is about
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
