# Ottawa — 08_axes_a: assigned six-axis sweep

Status: IN PROGRESS — writing early per brief, re-saving as I go.
Model: Sonnet 5 (claude-sonnet-5). Sub-agents: none spawned yet (may spawn up to 2, one level
deep, declared explicitly with model if used).
Area: Ottawa (single-tier City, slug `ottawa`). Read starting 2026-08-21.

Cross-referenced against sibling finder files already on disk in this directory
(01_municipal.md, 02_211index.md, 03_cmsm.md, 04_provlocal.md, 05_news.md, 06_snowball.md,
07_browser.md, _subagent_french_tree.md, _subagent_az_sweep.md) to avoid duplicate discovery.
Notably: 06_snowball.md already carries a strong Meals-on-Wheels/physical-disability bundle
(axis 6) via SEOCHC/WOCRC/ROSSS/Good Companions; 04_provlocal.md already carries the
respiteservices.com closure (axis 4) and sample OAP/ABA clinics. This file extends and
verifies rather than re-finding those from scratch, and cites them by cross-reference where
relevant. Axes 1 (Indigenous), 2 (francophone-designated agencies), 3 (EarlyON), 5 (epilepsy/
condition associations) had zero hits in the sibling files and are fresh work here.

---

## Axis 1 — Indigenous-specific services

**Trap check performed first:** no First Nation reserve sits within City of Ottawa boundaries.
Ottawa is unceded Algonquin territory (City of Ottawa's own "Recognition of territory" page)
but the nearest federally recognized reserve, Algonquins of Pikwakanagan First Nation, is
~1.5 hrs west in Renfrew County, outside city limits (confirmed via Ontario GeoHub's First
Nation Reserve layer + the City's own Indigenous-relations page + Pikwakanagan's own site).
**So the brief's "a First Nation may administer its own social assistance" trap does not bite
Ottawa's own service-area boundary directly** — there is no on-reserve population inside the
area whose social assistance is delivered by a Nation rather than the City. Noting this
explicitly rather than silently skipping the check.

Provider set enumerated via the **Ottawa Aboriginal Coalition (OAC)**, ottawaaboriginalcoalition.ca
— "established in 2001... members are Indigenous service organizations that deliver essential
front-line programs and services to urban Indigenous people living in Ottawa," 8 members:
Gignul Non-profit Housing, Inuit Non-Profit Housing, Inuuqatigiit Centre, Kagita Mikam,
Makonsag Aboriginal Head Start, Minwaashin Lodge, Odawa Native Friendship Centre, Tewegan
Aboriginal Youth Housing — "together... annually serve 20,000 of the 44,000 Indigenous
community members who call Ottawa home." Swept every member's own site plus the four
plausible-starting-point orgs named in the brief (Odawa, Wabano, Tungasuvvingat Inuit,
Minwaashin Lodge) plus Akausivik Inuit Family Health Team.

### Odawa Native Friendship Centre — Life Long Care (LLC) program
- **What it is:** a multi-service support program — Adult Day (social/recreational/physical
  activities and meals), Congregate Dining, Transportation to medical appointments,
  Home Maintenance and Repair (arranged, paid by client), Friendly Visits, Security Checks,
  Caregiver Volunteer matching, Hospice/palliative + bereavement support, and general
  Indigenous Support Services (referrals, advocacy, information).
- **Who runs it:** Odawa Native Friendship Centre, a charity — tier: community/charity.
- **Which municipality/municipalities:** Ottawa (single office, city-wide reach; Odawa's
  general catchment is described elsewhere as "Ottawa-Carleton Region of Eastern Ontario and
  surrounding communities").
- **Catchment:** not restated on the LLC page itself beyond Odawa's general urban-Indigenous
  catchment; the LLC page gives one Ottawa office address only.
- **Disability hook — quoted verbatim, "TARGET GROUP":** "Chronically ill, cognitively
  impaired, physically disabled, frail and elderly urban Indigenous people of all ages."
  ⚠ **Internal tension worth flagging for the verifier:** the target-group line explicitly says
  "of all ages," clearing the 0–65 bound, but several of the individual service bullets repeat
  narrower language — Adult Day, Congregate Dining and Transportation are each described as
  "for the frail elderly" in their own bullet text, while Home Maintenance, Friendly Visits,
  Security Checks and Hospice are age-neutral. So the program as a WHOLE is disability-
  eligible at any age per its own stated target group, but three of its nine component
  services may in practice skew toward seniors — the eligibility PROSE, not the title, still
  puts the whole program in scope per the brief's rule, but a caregiver of a working-age adult
  should be told which specific services (Home Maintenance, Friendly Visits, Security Checks,
  Hospice, general Indigenous Support Services) are least likely to be gated by age in
  practice.
- **Ages:** "of all ages" per the target-group statement.
- **Cost / value:** free except Home Maintenance and Repair, which is "arranging for heavy
  housekeeping... paid service assumed by clients" (Odawa arranges it; the client pays the
  contractor).
- **How to apply:** phone.
- **URLs:** `https://odawa.ca/programs/` — LOADED-OK (200, curl --compressed, 57,328 b).
  `https://odawa.ca/programs/xxxlife-long-care2/` — LOADED-OK (200, curl --compressed,
  33,645 b) — the full program detail page, reached via the "Learn More" button on the
  programs page (not guessed).
- **Contact:** Tina Ohlman, LLC Administrator. 815 St. Laurent Blvd., Ottawa, ON K1K 3A7.
  Phone (613) 722-3811 ext. 301, fax (613) 722-4667, email tohlman@odawa.on.ca. Hours Mon–Fri
  9:00 am–5:00 pm.
- **Currency evidence:** live program detail page with named current staff contact, direct
  extension and hours table; read 2026-08-21. No dated news item found beyond the page itself.
- **Confidence:** high on existence/catchment/contact (own-site, both parent and child page
  loaded and quoted); medium on whether the full service bundle is practically available to a
  working-age (non-senior) adult, given the "frail elderly" language embedded in three of the
  nine service bullets — flagged above, not hidden.
- **Modality + provenance:** WebSearch → odawa.ca own-site (programs index page → "Learn More"
  child page).
- **Already carried?** `grep -i "odawa" data/local_resources.csv data/programs.csv` — no hits.
  New.

### Makonsag Aboriginal Head Start — special-needs inclusion (Aboriginal Head Start stream)
- **What it is:** a federally funded (Public Health Agency of Canada Aboriginal Head Start
  Initiative), Day-Nurseries-Act-licensed preschool program for Indigenous children, run under
  what began as an Odawa Friendship Centre project (opened 1997, independently incorporated
  2005). Distinct from the separately run "Indigenous Led Child Care" stream at the same
  organisation (0–6, open to all with priority to Indigenous families, fee-charging).
- **Who runs it:** Makonsag Aboriginal Head Start Inc., a charity — tier: community/charity,
  federally funded.
- **Which municipality/municipalities:** Ottawa (Head Start site: 297 Olmstead St, Vanier;
  separate Child Care site: 1770 Courtwood Crescent, Ottawa).
- **Catchment:** city-wide within Ottawa (no narrower zone stated); "available to all
  Indigenous (First Nation, Métis & Inuit) children and their families."
- **Disability hook — quoted verbatim (FAQ and "How to Register" pages, identical wording on
  both):** "Children with special needs will be encouraged to participate in the program and
  will do our best to accommodate these children if appropriate resources can be secured." A
  softer restatement on the FAQ page: "Makonsag believes in and supports the inclusion of all
  children. We do our best to accommodate all families but due to limited staff and resources
  – some circumstances may be out of our capacity."
- **Ages:** Aboriginal Head Start stream 2.5–6 years old (the separate fee-based Child Care
  stream is 0–6, not disability-specific).
- **Cost / value:** "No program fees" for the Head Start stream (children/families must
  identify as First Nations, Inuit, or Métis).
- **How to apply:** online registration portal; waitlist "prioritized by need (not
  first-come, first-served)."
- **URLs:** `https://www.makonsag.ca/programs/aboriginal-head-start/` — LOADED-OK (200).
  `https://www.makonsag.ca/about/faq/` — LOADED-OK (200), special-needs Q&A quoted verbatim.
  `https://www.makonsag.ca/about/how-to-register/` — LOADED-OK (200), same quote repeated.
  `https://www.makonsag.ca/contact/` — LOADED-OK (200), addresses/phone.
- **Contact:** 613-724-5844; 297 Olmstead St, Vanier, ON K1L 7J9 (Head Start site).
- **Currency evidence:** live registration portal and current FAQ; read 2026-08-21. No dated
  artefact beyond page currency.
- **Confidence:** medium-high — this is an inclusion/best-effort accommodation policy, not a
  dedicated disability program, and the org is explicit that capacity to accommodate is
  resource-limited ("some circumstances may be out of our capacity"). Ship as "a mainstream
  Indigenous preschool program with a stated but resource-limited special-needs
  accommodation," not as a disability-dedicated program — accurately distinguishing "will try
  to include" from "runs a disability service."
- **Modality + provenance:** WebSearch → makonsag.ca own-site (FAQ, registration, contact
  pages).
- **Already carried?** `grep -i "makonsag" data/local_resources.csv data/programs.csv` — no
  hits. New.

### Checked, no disability-specific program found (own-site legs, not candidates)
- **Wabano Centre for Aboriginal Health** (wabano.com) — full nav walk (About, Programs &
  Events, Health & Wellness, Advocacy & Support, Education/Training/Culture) plus a WordPress
  `wp-json` page-title dump (accessed `/wp-json/wp/v2/pages?per_page=100`, 293,154 b, ~100
  page titles). No dedicated disability/developmental program exists. Three near-misses,
  checked and ruled out: (1) **Bernard Grandmaître Respite Centre** (309 McArthur Rd) — despite
  the name, this is a homelessness/street-outreach day centre "for residents in need in
  Overbrook and Vanier" offering showers, washrooms and referrals — **not** disability
  caregiver respite; no disability hook on the page. (2) **Wabano Clinic** family-practice page
  invites families of "a child on the autism spectrum" to become patients, but this is a
  general statement of welcome on a mainstream family-medicine clinic page, not a distinct
  program — the clinic requires Ottawa residency + status (First Nations/Inuit/Métis) + OHIP,
  same as any Wabano clinical service. (3) **Eye Clinic / Dental Clinic** — open to Indigenous
  people on OW/ODSP/NIHB, i.e. an ODSP-recipient discount-style eligibility, not a
  disability-specific clinical stream (parallel to other income-based-with-ODSP-hook programs
  seen elsewhere, but not disability-programmatic on its own). None of the three rises to a
  candidate. Wabano's own Accessibility Policy page exists (AODA-compliance policy, not a
  service) and was read — standard public-facility accessibility commitments, not a program.
- **Tungasuvvingat Inuit (TI)** (tiontario.ca) — full programs page read; strong service list
  (EarlyON Child and Family Centre, Family Well-Being, Health & Wellness incl. Mamisarvik
  Healing Centre, Youth Life Promotion, Justice programs, Violence-prevention programs) but
  **no program keyed to physical/developmental disability** anywhere in the list. TI's
  EarlyON entry ("Illipalialisaaqtilugu EarlyON Child and Family Centre") is a generic
  Inuit-specific EarlyON site, not a specialized developmental stream — carried forward as a
  negative data point for axis 3, not axis 1.
- **Inuuqatigiit Centre for Inuit Children, Youth and Families** (inuuqatigiit.ca) — Early
  Years programs described only in general "learning, development, health, and well-being"
  terms; two child-care sites (Tumiralaat, Pirurviapik). No developmental-screening or
  disability-specific stream surfaced in search or on the org's own description.
- **Akausivik Inuit Family Health Team** — primary care + mental health (MD, psychiatry,
  psychology, neuropsychology, psychotherapy) "for Inuit of all ages," Inuktitut + English,
  free. General primary/mental-health care, not a disability-dedicated program; not chased
  further as a candidate (mental-health primary care access is not itself a disability
  program by the brief's rubric, though families may value knowing it exists).
- **Minwaashin Lodge** — Indigenous Women's Support Centre; core service is domestic-violence
  shelter/counselling (Oshki Kizis, 25-bed shelter) for women/children survivors of violence.
  Falls under the brief's stigmatised-class carve-out (abuse prevention/justice) which belongs
  to sibling agent `09_axes_b`, not this axis — noted here for completeness, not claimed as
  an axis-1 disability candidate. One service line ("Sacred Child Program... respite care")
  was checked; it is childcare support for mothers using the shelter's other services, not a
  disability-hook respite program.
- **Gignul Non-Profit Housing, Inuit Non-Profit Housing, Kagita Mikam, Tewegan Aboriginal
  Youth Housing** (remaining OAC members) — housing and employment-training orgs; no
  disability-specific unit type, fund, or program surfaced in search. Not chased to full
  own-site depth (housing-unit accessibility features, if any, would be a property-management
  detail rather than a programmatic candidate) — flagged as a residual gap, not a verified
  absence at the full own-site-leg bar.
- **DSO Eastern Region / SCS** — no Indigenous-specific intake stream, culturally-specific
  program, or parallel pathway surfaced (distinct from the mainstream DSO/Passport route
  already carried in Phase A/04_provlocal.md). Not chased to a phone call.

**Verified absence, stated at its grain:** among the eight Ottawa Aboriginal Coalition member
organisations plus the four brief-named starting points plus Akausivik, **no dedicated
disability/developmental-disability program exists at Wabano, TI, Inuuqatigiit, Akausivik, or
the four non-Head-Start/non-LLC OAC housing/employment members**, checked via each
organisation's own site (nav walk + wp-json where available + targeted site: search).
Method: own-site leg over an enumerated provider set (the OAC's own member list), not a
fetch-only negative. Grain: the disability-programmatic layer specifically — general
health/mental-health/cultural/housing/employment services at these orgs are real and were not
mistaken for an overall absence of Indigenous services in Ottawa (which would be false).

## Axis 2 — The francophone axis (FLSA-designated disability agencies)

**This directly resolves Phase A's open flag #2** ("the exact FLSA designation instrument for
Ottawa... I did not load the FLSA Schedule itself, because e-Laws kept failing me"). The
instrument is not the FLSA itself but its regulation, **O. Reg. 398/93 — Designation of Public
Service Agencies**, s.1, which lists every agency designated as a "public service agency" under
the Act and (critically, per the brief's warning that designation is a legal status) the
**specific ministry programs each is designated for** — several Ottawa agencies are designated
for only SOME of their programs, not a blanket designation. English e-Laws was a JS-chrome-only
200 for Phase A; **the FRENCH e-Laws page rendered as real static content** —
`https://www.ontario.ca/fr/lois/reglement/930398/v39` returned HTTP 200, 21,897 bytes of actual
regulatory text via curl --compressed (no browser needed) — a useful tooling note for later
agents hitting the same English-SPA wall. Read in full 2026-08-21; all Ottawa-area items below
are quoted verbatim from this source.

### Association pour l'intégration sociale d'Ottawa (AISO) — FLSA-designated, item 14
- **What it is:** the only organization in the province offering French-exclusive services to
  adults with intellectual disabilities — residential services, adult support services,
  respite services, community-participation support, employment support, and Passport
  program administration/support.
- **Who runs it:** AISO, a charity/transfer-payment agency — tier: community, provincial
  program delivery.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** Ottawa (the org's own site states Ottawa; the regulation names it
  "L'Association pour l'intégration sociale d'Ottawa-Carleton", the pre-amalgamation name).
- **Disability hook — quoted first-party, aiso.org:** "Désignée sous la Loi sur les services
  en français de l'Ontario, l'AISO est la seule organisation dans toute la province à offrir
  une gamme de services diversifiés exclusivement en français" — serving adults with
  intellectual disabilities.
- **Legal instrument, quoted verbatim, O. Reg. 398/93 s.1, item 14:** "L'Association pour
  l'intégration sociale d'Ottawa-Carleton à l'égard des programmes exécutés pour le compte du
  ministère des Services sociaux et communautaires et du ministère des Services à l'enfance et
  à la jeunesse." (Designated for MCSS- and children/youth-ministry-funded programs — a
  BLANKET designation across those two ministries' programs, unlike several other Ottawa
  entries below which are scoped to named programs only.)
- **Ages:** adults (per the org's own self-description); the regulation's second designating
  ministry, Services à l'enfance et à la jeunesse, suggests a children's-program dimension too
  — not independently itemised on the org's own site as read.
- **Cost / value:** not itemised this pass (program-depth question).
- **How to apply:** `/services/comment-avoir-acces-a-nos-services/`.
- **URLs:** `https://www.aiso.org/` — LOADED-OK (200). `https://www.ontario.ca/fr/lois/
  reglement/930398/v39` — LOADED-OK (200, curl --compressed, 21,897 b), item 14 quoted above.
- **Contact:** 235, rue Donald, bureau 150, Ottawa, ON K1K 1N1. 613-744-2241. info@aiso.org.
- **Currency evidence:** live org site with current program menu; regulation is the current
  in-force consolidation (`/v39`).
- **Confidence:** high — both the org's own designation claim AND the regulatory instrument
  itself independently confirmed, word for word.
- **Modality + provenance:** WebSearch → aiso.org own-site → O. Reg. 398/93 direct read.
- **Already carried?** `grep -i "aiso\|intégration sociale d'ottawa"
  data/local_resources.csv data/programs.csv` — no hits. New.

### Service Coordination Support (SCS) / DSO Eastern Region's administrator — FLSA-designated, item 183
- **What it is:** confirms and sources Phase A's inference (which rested only on a
  "French Language Services Complaint Form" page as a signal). SCS — the org that
  administers DSOER and is our existing Passport/DSO routing record — **is itself the
  regulation-named designated agency**, under a legacy corporate name.
- **Legal instrument, quoted verbatim, O. Reg. 398/93 s.1, item 183:** "Service Coordination
  for Persons with Special Needs/Coordination des services pour personnes ayant des besoins
  spéciaux à Ottawa à l'égard des programmes exécutés pour le compte du ministère des Services
  sociaux et communautaires et du ministère des Services à l'enfance et à la jeunesse."
  ⚠ **Name-history nuance, same shape as the Chigamik precedent already carried in
  data/local_resources.csv:** the regulation still uses the corporation's pre-rebrand legal
  name ("Service Coordination for Persons with Special Needs"); the org's current public
  brand is "Service Coordination Support (SCS)," scsonline.ca. Address match confirms
  identity: the regulation names an Ottawa entity; SCS's own site gives 1400 St. Laurent Blvd,
  Suite 507 — the same building as DSOER's office already carried in Phase A/04_provlocal.md.
  **Not asserting the designation lapsed on rebrand** — Ontario regulations routinely lag a
  corporate rename (same pattern as Chigamik's own agency wording vs. the regulation's) — but
  flagging that a future FLSA-compliance question about "Service Coordination Support" should
  cite this item under the OLD name, not search for the new one.
- **Already carried?** SCS/DSOER is already a candidate in 04_provlocal.md (this axis adds
  ONLY the FLSA-designation sourcing, not a new organisation).

### L'Arche Ottawa — FLSA-designated, item 8
- **Legal instrument, quoted verbatim, O. Reg. 398/93 s.1, item 8:** "L'Arche-Ottawa à
  l'égard des programmes exécutés pour le compte du ministère des Services sociaux et
  communautaires." Blanket designation across all MCSS-funded programs the org runs.
- **Already carried?** L'Arche Ottawa is already a candidate in 04_provlocal.md; this axis
  adds only the designation sourcing.

### Ottawa-Carleton Association for Persons with Developmental Disabilities (OCAPDD) — FLSA-designated, SCOPED, item 160
- **Legal instrument, quoted verbatim, O. Reg. 398/93 s.1, item 160:** "Ottawa-Carleton
  Association for Persons with Developmental Disabilities mais seulement à l'égard du Centre
  de transition communautaire et des services de soutien à l'emploi et de support
  communautaire et du service résidentiel aux adultes Maryland exécutés pour le compte du
  ministère des Services sociaux et communautaires." ⚠ **This is the "designation is
  programme-scoped, not blanket" trap the brief warns about, in its clearest Ottawa form**:
  OCAPDD is French-designated ONLY for its Community Transition Centre, its employment-support
  and community-support services, and its "Maryland" adult residential program — NOT for every
  program OCAPDD runs. OCAPDD's own current site (ocapdd.on.ca, LOADED-OK 200) lists
  Residential Services, Employment Services, Recreation Programs, Community Support
  Services/SIL, Homeshare/Lifeshare, Silver Spring Farm, and Passport/Fee-for-Service — a
  French-language toggle exists site-wide, but the REGULATION's designation covers a named
  subset, and a caregiver should not assume every OCAPDD program (e.g. Silver Spring Farm,
  Homeshare/Lifeshare) carries the same statutory French-service guarantee as the three named
  ones.
- **Already carried?** OCAPDD is already a candidate in 04_provlocal.md; this axis adds the
  designation sourcing and the scope caveat.

### Ottawa Children's Treatment Centre (legacy name; function now inside CHEO) — FLSA-designated, item 162
- **Legal instrument, quoted verbatim, O. Reg. 398/93 s.1, item 162:** "Ottawa Children's
  Treatment Centre à l'égard des programmes exécutés pour le compte du ministère des Services
  à l'enfance et à la jeunesse et le ministère des Services sociaux et communautaires."
- ⚠ **Genuinely unresolved, not asserting an answer:** Phase A already established that OCTC
  amalgamated into CHEO on 2016-10-01 and recommended `ctc_name` = CHEO with OCTC as a legacy
  alias. This regulation item is written against the OLD corporate name, pre-dating the 2016
  amalgamation by years. **Whether the FLSA designation transferred to CHEO by operation of
  the amalgamation, or whether it technically lapsed with OCTC's dissolution and needs a fresh
  designation for CHEO, is a legal question this sweep cannot settle** — flagging it as a real
  open question (same class as Phase A's flag #2, now one level deeper) rather than assuming
  either continuity or lapse.
- **Already carried?** CHEO/CTC already carried in Phase A; this is a new, unresolved legal
  nuance to attach to it, not a new organisation.

### Centre psychosocial / now "CAP – Centre d'appui et de prévention" — FLSA-designated, item 61
- **What it is:** a francophone children/youth mental-health and family-therapy organization;
  per a WebSearch summary (not yet independently loaded on the org's own current site —
  flagged), amalgamated with Maison Fraternité in 2020 to form "CAP." Runs four "educational
  centres" serving infants through children, explicitly including — quoted from the search
  summary, NOT yet first-party-verified — "children with special needs," plus "early
  screening" (dépistage précoce).
- **Legal instrument, quoted verbatim, O. Reg. 398/93 s.1, item 61:** "Centre psychosocial à
  Ottawa à l'égard des programmes exécutés pour le compte du ministère des Services à
  l'enfance et à la jeunesse." Blanket designation for children/youth-ministry programs, under
  the pre-2020-merger name.
- **Contact (from the search summary, not independently confirmed on-site):** 150 ch.
  Montréal, Bureau 300, Ottawa, ON K1L 8H2. 613-789-2240 / 1-855-789-2244.
- **Confidence:** medium — the FLSA designation is confirmed at the regulation level (high
  confidence on that fact alone); the "special needs" service claim rests on a WebSearch
  summary, not an independently loaded and quoted CAP/centrepsychosocial.ca page — **flagged
  for a direct load before shipping**, since the org's post-2020 name and current program
  structure were not independently verified this pass.
- **Already carried?** `grep -i "centre psychosocial\|CAP.*prévention"
  data/local_resources.csv data/programs.csv` — no hits. New (pending verification above).

### Checked in the regulation, ruled OUT or lower-priority (own-instrument leg, not a fetch-only skip)
- **Item 32, Centre de jour polyvalent des aînés francophones d'Ottawa-Carleton** — a
  francophone seniors' day centre, designated re: Health Ministry programs. Name states
  "aînés" (seniors); no disability-specific (non-senior) hook found. **Out of scope per the
  age bound** unless a future pass finds an under-65 disability stream — not chased further.
- **Item 66, Child and Community Resources / Ressources pour l'enfance et la communauté** —
  the richest-looking autism/disability entry in the whole regulation (scoped items include
  "Services cliniques en autisme," "Programme régional d'intervention en autisme," an
  out-of-home respite funding program, and a school-based ASD support program) — **but this
  is a North Bay/Nipissing-area organisation, not Ottawa-serving.** Confirmed via
  northeasthealthline.ca search results (the Northeast LHIN/Health Line region, not
  Champlain) and its neighbouring regulation items (Timiskaming, Nipissing). Reading the
  eligibility/catchment rather than the keyword match, per the brief's own rule, correctly
  excludes this one — recorded here so a later agent does not re-find and misattribute it to
  Ottawa on keyword strength alone.
- **Item 165, Ottawa Salus Corporation** (community support, institutional rehab, community
  development, re: Health) and **item 180, Royal Ottawa Health Care Group** (rehabilitation
  centre, geriatric psychiatry, psychiatric rehabilitation program, plus a youth day-treatment
  program "St-Bonaventure," re: Health and MCSS) — both FLSA-designated, both serve people
  with serious mental illness, which is disability-adjacent but broader mental-health-system
  territory rather than a disability-specific program in the brief's narrower sense. Flagged
  as leads for a mental-health-focused pass, not claimed as candidates here.
- **Item 61.1, Centretown Community Health Centre** — FLSA-designated (re: Health Ministry
  programs) but a general-purpose CHC, no disability-specific stream surfaced. Noted for
  completeness (a francophone-designated primary-care option exists downtown) rather than
  claimed as a disability candidate.

**Verified absence, stated at its grain:** having read the FULL text of O. Reg. 398/93 s.1
(all ~215 numbered items, not a place-name grep — per the brief's "enumerate a register; never
grep it for the area name" rule), **the complete set of Ottawa-area FLSA-designated agencies
with a disability-programmatic hook is: L'Arche Ottawa, AISO, OCAPDD (scoped), the historic
OCTC entry (now CHEO, designation-continuity unresolved), Service Coordination Support (under
its legacy name), and Centre psychosocial/CAP (children's mental health, special-needs
inclusion claimed but not yet first-party-verified).** No additional Ottawa disability agency
appears in the regulation beyond these six. Method: full-document read, not a keyword search
of the regulation.

## Axis 3 — EarlyON specialized developmental streams

City of Ottawa's own EarlyON hub page (`ottawa.ca/.../earlyon`, loaded via r.jina.ai since
ottawa.ca direct-curl Incapsula-blocks per Phase A — 200, 7,762 b) lists only "EarlyON child
and family centres," "Find an EarlyON centre," "Indigenous-led EarlyON child and family
programs" and "Support your child's development" — the last of these (loaded, 200, 3,906 b) is
a plain external-links page (Parenting in Ottawa, Growing Up Great, CMHO) with **no mention of
First Words, ICDP, or any CHEO partnership** — confirming the brief's framing that the
specialized streams live at the OPERATOR level, invisible from the City's own top-level page.

### First Words — the Preschool Speech and Language Program for Ottawa + Renfrew County
- **What it is:** the province's Preschool Speech and Language Program (PSLP) as delivered
  locally — free speech-and-language screening, assessment and intervention for young
  children, plus a partnership role for the Infant Hearing Program and the Blind-Low Vision
  Early Intervention Program.
- **Who runs it:** **Pinecrest-Queensway Community Health Centre (PQCHC)** is the lead agency
  — not CHEO directly, though CHEO's own Access Team also handles First Words referrals in
  parallel (see below). Tier: community health centre, MCCSS-funded.
- **Which municipality/municipalities:** Ottawa and Renfrew County (both named explicitly).
- **Catchment:** "Children ages 0 to school eligibility living in Ottawa and Renfrew County."
- **Disability hook:** communication/speech-language delay or disorder — a developmental
  disability-adjacent program serving the population before a formal diagnosis is necessarily
  in hand, which is exactly the "specialized stream a parent reaches early" shape the axis
  asks for.
- **Ages:** birth to school eligibility (Junior Kindergarten entry).
- **Cost / value:** free.
- **How to apply — what a parent actually does:** an online self-directed "Communication
  Checkup" screening tool at firstwords.ca (no physician referral required); alternatively via
  the CHEO Access Team, 613-737-2757 (toll-free 1-800-565-4839), paper form fax
  613-738-4841 or mail to 395 Smyth Road, Ottawa ON K1H 8L1. Most children get an assessment
  within six months per the CHEO-side search summary (not independently re-quoted from a
  first-party wait-time page this pass — flagged as medium confidence on the wait-time figure
  specifically).
- **URLs:** `https://www.firstwords.ca/about` — LOADED-OK (200). `https://www.firstwords.ca/`
  and `/contact` and `/speech-and-language` — found via search, not all individually
  browser-verified this pass.
- **Contact:** 613-688-3979, first.words@pqchc.com (PQCHC's own First Words line); CHEO Access
  Team 613-737-2757 as the alternate/parallel referral route.
- **Currency evidence:** live program site, current program structure; page footer copyright
  year current per the fetch tool's summary (not independently re-verified as a dated
  artefact).
- **Confidence:** high on program identity/lead-agency/catchment/ages/cost (first-party page,
  quoted); medium on the exact application mechanics and wait time (partially from a fetch-tool
  summary rather than an independently re-quoted page section — flagged for a direct re-load
  before shipping).
- **Modality + provenance:** WebSearch → firstwords.ca own-site.
- **Already carried?** `grep -i "first words\|pinecrest-queensway\|PQCHC" data/
  local_resources.csv data/programs.csv` — no hits. New.

### Infant and Child Development Program (ICDP) — via CHEO's Children's Treatment Centre
- **What it is:** the province's Infant Development Program, delivered locally as part of
  CHEO's Children's Treatment Centre function — prevention/early-intervention home- and
  centre-based support for infants and young children with a physical and/or developmental
  disability, or at risk of developmental delay.
- **Who runs it:** CHEO (via the CTC/Access Team, which Phase A already established runs the
  CTC function under the "SmartStart Hub" provincial branding — CHEO's own Access Team page is
  literally titled "Access Team — delivering SmartStart Hub services").
- **Which municipality/municipalities:** Ottawa, with additional CTC-affiliated sites at
  Kanata (the WOCRC-hosted CTC-West site already carried in Phase A), East Ottawa, plus
  Renfrew and Cornwall (outside this area's boundary but relevant to the same regional
  intake).
- **Catchment:** Champlain-region children's-treatment-centre catchment (same as the CTC
  entries already carried from Phase A).
- **Disability hook:** "physical and/or developmental disability, or at risk of a
  developmental delay," birth to school entry (per the general provincial ICDP description;
  not yet independently re-quoted from CHEO's own Ottawa-specific page this pass).
- **Ages:** birth to school entry.
- **How to apply:** the same CHEO Access Team referral form (395 Smyth Road, Ottawa ON
  K1H 5B3) already carried for other CTC-routed services in Phase A/04_provlocal.md — parents,
  physicians and community agencies can all refer.
- **URLs:** CHEO's Children's Treatment Centre page (already loaded in Phase A) + 211
  North/champlainhealthline records for the ICDP-specific listing, found via search — **not
  independently browser-loaded this pass**, flagged for direct verification before shipping.
- **Confidence:** medium — the program's existence, delivery agent (CHEO/CTC) and general
  eligibility shape are well corroborated across multiple independent listings, but the
  Ottawa-specific ICDP page itself was not independently fetched and quoted this pass.
- **Modality + provenance:** WebSearch, cross-referenced against Phase A's existing CTC/Access
  Team material.
- **Already carried?** The CTC/Access Team routing is already carried from Phase A; ICDP as a
  **named, distinct program** under that routing is new — `grep -i "infant.*child
  development\|ICDP" data/local_resources.csv data/programs.csv` — no hits.

### CHEO-embedded playgroups inside EarlyON sites — the clearest "inside/alongside" match
- **What it is:** CHEO runs (or co-runs with the EarlyON operator) developmental playgroups
  physically embedded inside at least two separate EarlyON sites in Ottawa, explicitly
  distinct from the generic drop-in: **"CHEO Play and Learn"** at Western Ottawa Community
  Resource Centre's EarlyON (2 MacNeil Court, Kanata), Tuesdays, quoted first-party from
  wocrc.ca: "In partnership with CHEO, specialized playgroups are offered on Tuesdays"; and a
  second, separately named **CHEO drop-in playgroup at Mothercraft Ottawa's EarlyON**,
  Thursdays 10:00–11:30am, described (via a Macaroni Kid Ottawa listing, not yet
  independently re-confirmed on mothercraftottawa.ca itself) as "for clients of CHEO, families
  waiting for CHEO services or families who have concerns about their child's development,"
  with a CHEO staff member present.
- **Who runs it:** CHEO in partnership with the local EarlyON operator (WOCRC; Mothercraft
  Ottawa) at each site — a genuinely distributed model, not one central CHEO drop-in.
- **Which municipality/municipalities:** Ottawa (Kanata site + a second, Ottawa-proper
  Mothercraft site).
- **Disability hook:** explicitly "families waiting for CHEO services or families who have
  concerns about their child's development" — a pre-diagnosis developmental-concern pathway,
  the textbook shape of the axis's ask.
- **Ages:** preschool-age (EarlyON's general 0–6 band; not separately stated for the CHEO
  sessions).
- **Cost / value:** free (EarlyON's standard no-cost drop-in model).
- **How to apply:** drop-in, no registration stated; contact CHEO directly at 613-831-5112 for
  more information per the WOCRC page.
- **URLs:** `https://wocrc.ca/program/earlyon-cfc-programs-and-workshops/` — LOADED-OK (200),
  CHEO Play and Learn quoted first-party. The Mothercraft/Macaroni Kid listing —
  **`ottawacapitalregion.macaronikid.com/events/...`** returned **403 to WebFetch**; the
  program's existence and schedule come from the WebSearch summary of that page, not an
  independently loaded quote — **flagged for a direct browser re-load before shipping.**
- **Confidence:** high on the WOCRC/CHEO Play and Learn instance (first-party, directly
  quoted); medium on the Mothercraft instance (third-party listing summary only, not yet
  independently re-verified) — but together they establish the PATTERN (CHEO embeds
  developmental playgroups in EarlyON sites across multiple operators, not just one) with
  reasonable confidence even before the second site is individually re-confirmed.
- **Modality + provenance:** WebSearch ("EarlyON Ottawa specialized developmental stream CHEO
  speech"; "CHEO Play and Learn EarlyON Ottawa locations schedule") → wocrc.ca own-site.
- **Already carried?** `grep -i "play and learn\|mothercraft" data/local_resources.csv data/
  programs.csv` — no hits. New. **Likely worth a program-depth pass to enumerate every EarlyON
  site running a CHEO-partnered stream**, since only 2 of Ottawa's many EarlyON operators were
  checked this pass — flagged as a residual gap, not a completed enumeration.

### Related but distinct — not an EarlyON stream, noted for completeness
- **CHEO Social ABCs Program** — a caregiver-mediated early-intervention program for children
  "42 months of age or younger with an Autism Spectrum Disorder (ASD) diagnosis," registered
  with the Ontario Autism Program, delivered by ABA-trained staff, six weeks, 1:1 coaching +
  caregiver group sessions. Covers Eastern Ontario (Ottawa, Cornwall, SDG, Prescott-Russell,
  Renfrew) and part of Central Ontario. Contact: Neurodevelopmental Health Intake Team,
  613-737-7600 ext. 7770, neurodevelopmentalhealth@cheo.on.ca. **This is a real, disability-
  specific CHEO program requiring a prior ASD diagnosis and OAP registration — genuinely
  valuable, but it is a clinical CHEO program, not an EarlyON-embedded stream**, so it is
  recorded here as adjacent colour rather than claimed as an axis-3 candidate. A future
  program-depth pass on OAP/CHEO's neurodevelopmental services should pick it up properly.

## Axis 4 — The fee-for-service agency layer

Builds directly on 04_provlocal.md's existing respiteservices.com-closure finding (verified
absence: no single clean successor registry) and its two sample OAP/ABA clinics. This axis
extends that with the actual businesses/charities Ottawa families use to spend Passport/SSAH
money privately — the load-bearing layer the brief says appears in no government index.

### Spark Lifecare — multi-service fee-for-service agency (respite, ABA/behavioural, attendant care)
- **What it is:** a private home-health/therapeutic-services company offering personal
  support, companion care, attendant care, respite care, nursing (RN/RPN, specialized foot
  care), occupational therapy, physiotherapy, rehabilitation therapy, kinesiology, speech
  therapy, **behavioural therapy (ABA)**, psychotherapy, social work and case management — the
  exact "families spend Passport/SSAH money here" shape the axis describes, in one agency.
- **Who runs it:** Spark Lifecare, a private company — tier: private/fee-for-service, explicit
  SSAH funding-support page on its own site (`sparkcares.ca/funding-source/
  special-services-at-home/`).
- **Which municipality/municipalities:** Ottawa (own location page); wider catchment "Ottawa,
  Ottawa Valley, Lanark County, Brockville, Cornwall and other surrounding areas" per a search
  summary of its general site (not independently re-quoted from the catchment-specific page
  this pass).
- **Disability hook:** "disability support services... developmental and disability support"
  named explicitly as a service line, alongside respite and rehabilitation support.
- **Ages:** "youths, adults, and seniors," with "some programs specifically for children and
  youths" — spans the full 0–65 band.
- **Cost / value:** private-pay/fee-for-service; the Ottawa location page itself does not
  publish rates, referencing "Service Packages" and a downloadable brochure instead — **no
  rate card confirmed this pass, flag rather than assume a figure.**
- **How to apply:** "Complete our referral form" or "schedule a call... for a general
  consultation."
- **URLs:** `https://sparkcares.ca/locations/ottawa/` — LOADED-OK (200). `https://
  sparkcares.ca/funding-source/special-services-at-home/` — found via search, not
  independently loaded this pass.
- **Contact:** 613-290-9709 (Ottawa office; the earlier community-networks search additionally
  surfaced a Director of Community Engagement extension 17, referral@sparkcares.ca), toll-free
  1-888-201-0250, hello@sparkcares.ca. Address (from an independent record found via search,
  not the location page itself): 10 Florence St, Ottawa.
- **Currency evidence:** live company site with an active Ottawa-specific location page and
  Behavioural Supports Ontario / regional health-network listing corroboration.
- **Confidence:** high on existence/service breadth/Ottawa presence (own-site, quoted);
  medium on catchment specifics, address, and SSAH-page content (partly from search summaries,
  not all independently re-loaded).
- **Modality + provenance:** WebSearch → sparkcares.ca own-site.
- **Already carried?** `grep -i "spark lifecare\|sparkcares" data/local_resources.csv data/
  programs.csv` — no hits. New. Note: Spark Lifecare was already NAMED (not verified) in
  04_provlocal.md's respiteservices.com-absence writeup as a low-confidence third-party lead;
  **this pass upgrades it to a directly-loaded, first-party-quoted candidate.**

### Ottawa West Community Support (OWCS) — private-pay Home Support/PSW respite, 24/7/365
- **What it is:** Home Support Worker and Personal Support Worker respite in a client's own
  home — personal care, meal prep, supervision/companionship — explicitly available as
  **paid, private-pay respite** (a deposit is required over 15 hrs/week, with online PayPal
  payment), not solely a charitable/subsidized program.
- **Who runs it:** OWCS, a community non-profit — tier: charity, but this specific service
  line is fee-for-service to the client/family. **Also one of Ottawa's nine Snow Go zone
  agencies from Phase A** (Ottawa River to Baseline, E of Woodroffe, W of Preston,
  FSAs K1Y/K1Z/K2A/K2C-part) — another confirmation of the 04_provlocal.md pattern that each
  Snow Go agency "almost certainly runs other programmes."
- **Which municipality/municipalities:** Ottawa (west-central zone, matching its Snow Go
  catchment).
- **Catchment:** page references a separate "Service Boundaries" page, not itself loaded this
  pass — flagged, not resolved.
- **Disability hook:** the page's own framing supports "caregivers as well as clients living
  alone, recovering from health-related issues, or living with chronic illness" — a
  disability/chronic-illness hook stated by the org, though not phrased with a specific
  diagnosis-based eligibility test; age restriction not stated.
- **Cost / value:** private pay, no published rate; a deposit required above 15 hrs/week.
- **How to apply:** "Book an intake call with OWCS."
- **URLs:** `https://owcs.ca/services/respite-care` — LOADED-OK (200).
- **Contact:** 1137 Wellington St W, Ottawa, ON K1Y 2Y8. 613-728-6016. Hours: "24 hours a
  day, 365 days a year."
- **Currency evidence:** live own-site service page with an active online-payment mechanism.
- **Confidence:** high on existence/service model/contact (first-party, quoted); medium on
  exact disability-eligibility wording (broad, not a narrow diagnosis-gated test) and on
  catchment boundary (referenced but not independently loaded).
- **Modality + provenance:** WebSearch → owcs.ca own-site.
- **Already carried?** `grep -i "ottawa west community support\|OWCS" data/local_resources.csv
  data/programs.csv` — no hits. New.

### Partners in Parenting — Respite 'n' Recreation program
- **What it is:** an after-school and Saturday respite/recreation program — "a stimulating and
  fun environment" — plus short-term and long-term respite care, vacation stays, group games
  and individual activities, delivered in foster homes or supported-living settings.
- **Who runs it:** Partners in Parenting, a charity/community agency.
- **Which municipality/municipalities:** Ottawa (own address) "and surrounding areas" per its
  own site.
- **Disability hook:** serves "children, youth, and adults with special needs" — quoted
  first-party framing, though the page does not give a diagnosis-specific eligibility test.
- **Ages:** children through adults (no numeric floor/ceiling stated).
- **Cost / value:** not published on the page loaded — an "R & R Application Form" gates
  access, funding model (fee-for-service vs. subsidized vs. Passport-billed) not established
  this pass.
- **How to apply:** complete the "R & R Application Form" or contact directly.
- **URLs:** `https://www.partnersinparenting.ca/respiteandrecreation` — LOADED-OK (200).
- **Contact:** 102-2525 St. Laurent Blvd, Ottawa, ON. 613-824-4200. info@partnersinparenting.ca.
  Hours: "3-6pm Monday to Friday and Saturdays from 9-4pm" (program operating hours, not
  office hours).
- **Currency evidence:** live own-site program page.
- **Confidence:** medium-high — real, own-site-confirmed, disability-relevant program; cost
  model and precise eligibility test not established, and it may sit closer to the charitable/
  subsidized end of this axis than the pure private-market end — flagged rather than assumed.
- **Modality + provenance:** WebSearch → partnersinparenting.ca own-site.
- **Already carried?** `grep -i "partners in parenting" data/local_resources.csv data/
  programs.csv` — no hits. New.

### Private ABA/behavioural-therapy clinics — OAP-registered, fee-for-service, sample not exhaustive
Extends 04_provlocal.md's existing two-clinic sample (The Speech Associates, Nexus ABA
Therapy) with three more found this pass, **none independently browser-loaded — WebSearch
summary level only, flagged for verification before shipping**:
- **MC Behavioural Services** — OAP-registered, in-home/virtual/in-centre ABA. 613-920-1651.
- **Applied Behaviour Consulting** — OAP-approved core-clinical-funding provider, in-home/
  clinic/community delivery.
- **ABA Services Ottawa** (sole practitioner, Anita Stapert) — 8 years' experience, ages 2–18.
  613-218-7225.
- **Confidence:** low-medium on all three (existence corroborated by multiple search results
  each, but none independently loaded/quoted this pass) — same caveat 04_provlocal.md already
  applied to its own two samples. **The general finding — that Ottawa has an open, private,
  fee-charging ABA-clinic market layered on top of OAP core-clinical funding, matching the
  AccessOAP model 04_provlocal.md already established — is high confidence; the specific
  clinic list is a non-exhaustive, low-verified sample.**
- **Already carried?** `grep -i "MC Behavioural\|Applied Behaviour Consulting\|ABA Services
  Ottawa"` — no hits. New (pending verification).

### Recreational Respite (recrespite.com) — cross-reference, Ottawa presence NOT independently confirmed
- Already named in 04_provlocal.md's respiteservices.com-absence writeup as one of SCS's six
  listed alternatives, there at low confidence (name/existence via search only). This pass
  independently loaded the org's own root page (200): it states SSAH/Passport-recognized
  funding, "children, youth, adults, and older adults," "people of all abilities," 1:1
  in-person/virtual support — **but its own site states its service area as "Ontario &
  British Columbia" generically, without naming Ottawa specifically**, and the
  `/ontario/`-suffixed page a search result pointed to **404'd**. **Not upgraded to a
  confirmed Ottawa candidate this pass** — the org is real and province-wide, but an
  Ottawa-specific service claim was not independently verified. Flagged for a direct
  "Request Services" contact check before shipping.

### Answering the brief's specific question: what do Ottawa families use NOW, post-respiteservices.com?
Combining this axis with 04_provlocal.md's existing closure finding: there is **still no
single centralized public registry**, but the practical private-market layer families are
actually using is now legible as: **Spark Lifecare and OWCS for hourly personal-support/
respite/attendant-care workers; Partners in Parenting for structured after-school/Saturday
respite; the open ABA-clinic market (MC Behavioural, Applied Behaviour Consulting, ABA
Services Ottawa, The Speech Associates, Nexus ABA) for OAP/Passport-billable behavioural
therapy; and SCS's own six-name informal list (Ottawa Respite Connection Facebook group,
Recreational Respite, Bartimaeus, Care.com, Dynamite Respite and Community Services — already
carried in 04_provlocal.md) as the closest thing to an official current pointer.** This is a
genuinely fragmented, agency-by-agency market — exactly the "appears in no government index"
shape the axis brief predicts — rather than a single successor worth shipping as if it were
one row.

## Axis 5 — Epilepsy and other condition associations

Per the axis's own instruction, stating which run real family services and which do not is
itself the deliverable — both are recorded below, not just the positives.

### Epilepsy Ottawa — runs real family services
- **What it is:** local epilepsy association running social/support groups, a monthly
  parent-and-caregiver group ("for parents and caregivers of young or grown children with
  epilepsy"), a one-on-one peer-mentor program for adults with epilepsy or their parents, and
  a mindfulness-based cognitive behavioural therapy program for depression/anxiety among
  people with epilepsy or their parents/guardians.
- **Who runs it:** Epilepsy Ottawa, a charity.
- **Which municipality/municipalities:** Ottawa.
- **Disability hook:** epilepsy/seizure disorders, explicitly including a family/caregiver
  stream, not just the person diagnosed.
- **Ages:** spans child and adult (parent groups for "young or grown children").
- **How to apply:** contact directly; programs page lists specific groups.
- **URLs:** `https://www.epilepsyottawa.ca/` and `/programs/support-social-groups` — found via
  search, summarized but **not independently browser-loaded and directly quoted this pass** —
  flagged for verification before shipping, though corroborated across three independent
  sources (own site, epilepsyontario.org's own agency page, eMentalHealth.ca).
- **Contact:** 211 Bronson Avenue, Suite 207, Ottawa, ON K1R 6H5. 613-594-9255.
- **Confidence:** medium-high — real, multi-program organisation, corroborated across
  independent sources, but not independently browser-quoted this pass.
- **Already carried?** `grep -i "epilepsy" data/local_resources.csv data/programs.csv` — no
  hits. New.

### Down Syndrome Association National Capital Region (DSANCR) — runs real family services
- **What it is:** hospital visits for families of a newborn diagnosed with Down syndrome,
  links to other special-needs community groups, and information on inclusive recreation
  (via the City of Ottawa), therapeutic riding, Special Olympics, camps, music education, and
  supported living. ⚠ **Distinct from "Down Syndrome Association of Ontario" (dsao.ca)**, a
  separate province-wide organisation — do not conflate the two names.
- **Who runs it:** DSANCR, a charity.
- **Which municipality/municipalities:** Ottawa (National Capital Region).
- **Disability hook:** Down syndrome, all ages ("individuals... at every stage of life").
- **Cost / value:** membership free for the first year, then $20/year (as of 2024, per a
  search summary — not independently re-verified as current).
- **URLs:** `https://dsancr.com/` and `/informationandresources` — found via search, not
  independently browser-loaded this pass.
- **Contact:** 613-737-0658, fax 343-688-0688, info@dsancr.com.
- **Confidence:** medium-high — real, active, multi-service organisation with a specific
  concrete new-diagnosis service (hospital visits), corroborated across independent listings;
  not independently browser-quoted this pass.
- **Already carried?** `grep -i "down syndrome" data/local_resources.csv data/programs.csv` —
  no hits. New.

### Muscular Dystrophy Canada — Ottawa Chapter — runs real family services
- **What it is:** local chapter of the national neuromuscular-disorder charity — one-on-one
  local support, funding for equipment/assistive technology, family and caregiver retreats,
  and a **Community Connection Fund** offering grants up to $500 for community-led inclusive
  events.
- **Who runs it:** Muscular Dystrophy Canada (national charity), Ottawa Chapter.
- **Which municipality/municipalities:** Ottawa — chapter meets at Sandy Hill Community
  Center, 250 Somerset St E.
- **Disability hook:** neuromuscular disorders, all ages, families/caregivers included
  explicitly.
- **Cost / value:** free; Community Connection Fund grants up to $500.
- **How to apply:** 1-800-567-2873, info@muscle.ca.
- **URLs:** `muscle.ca/support-services/`, `muscle.ca/events/`, 211ontario.ca chapter record —
  found via search, chapter meeting location corroborated across two independent listings;
  **not independently browser-loaded this pass.**
- **Contact:** Sandy Hill Community Center, 250 Somerset St E, Ottawa. 1-800-567-2873,
  info@muscle.ca.
- **Confidence:** medium — real chapter with a real meeting location and a concrete funding
  mechanism, corroborated across sources, but not independently quoted from a first-party
  page this pass, and current meeting-schedule details were not found.
- **Already carried?** `grep -i "muscular dystrophy" data/local_resources.csv data/
  programs.csv` — no hits. New.

### Tourette Canada — Ottawa Chapter, and a separate newer local org, Tourette Ottawa Connection
- **What it is:** TWO distinct organisations serving the same population: (1) the Ottawa
  Chapter of Tourette Canada (national body), described as holding "regular meetings and
  events in the Ottawa area"; (2) **Tourette Ottawa Connection**, founded 2023, an
  independent local organisation "dedicated to serving the community... to heighten awareness
  and offer continuous support to individuals and families."
- **URLs attempted:** `tsottawa.com` (Tourette Ottawa Connection) — **failed twice**: WebFetch
  returned HTTP 502; a `curl --compressed -sL` through `r.jina.ai` returned a 422
  "AssertionFailureError: Unexpected empty file" — a genuinely dead or empty-body site as read
  this pass, not merely blocked (the jina proxy explicitly reports an empty file, a different
  failure signature than the Incapsula/chrome-only patterns logged elsewhere in this wave).
  `champlainhealthline.ca/displayService.aspx?id=211555` (Tourette Canada Ottawa Chapter) —
  found via search, not independently loaded this pass.
- **Confidence:** low-medium — existence of both organisations is corroborated across
  independent listings (eMentalHealth.ca, champlainhealthline.ca, 211ontario.ca, an X/Twitter
  account for the chapter), but **neither org's own current service list was successfully
  loaded this pass** — Tourette Ottawa Connection's own site appears to be down or empty as
  tested. Flagged for a direct re-check before shipping, including whether tsottawa.com is
  still the live site for the 2023 organisation or a stale domain.
- **Already carried?** `grep -i "tourette" data/local_resources.csv data/programs.csv` — no
  hits. New (pending verification).

### Checked, run services only at the PROVINCIAL/NATIONAL level — no distinct Ottawa chapter confirmed with its own services
- **Ontario Federation for Cerebral Palsy (OFCP)** — a province-wide federation, not itself a
  local direct-service provider: "funds assistance for member groups that provide services,
  programs, and housing in all parts of Ontario," and provides system-navigation support
  centrally. Ottawa appears in its list of member/presence locations (alongside Toronto,
  Windsor, North Bay, Thunder Bay, Timmins, Sudbury), but **no distinctly-named Ottawa member
  group or local chapter running its own programs was found this pass** — OFCP's Ottawa
  presence reads as a directory/health-line listing (Champlain Healthline id=14005) rather
  than a locally-staffed office. **Not claiming a full verified absence** (an own-site leg
  through OFCP's member-group list specifically for an Ottawa entry was not completed — flagged
  as a residual gap), but recording explicitly that this is "awareness/coordination present,
  distinct local family-service chapter NOT confirmed," per the axis's own instruction to
  distinguish the two.
- **Spina Bifida and Hydrocephalus** — CHEO's own resources-and-support page for spina
  bifida/hydrocephalus (LOADED-OK, cheo.on.ca) names only **Hydrocephalus Canada**, with an
  Ottawa-area phone contact (613-841-8173 / 613-248-3619 / 613-698-8173) and the national line
  (1-800-387-1575) — a CONTACT NUMBER, not a described local program or service list. The
  province-wide "Spina Bifida and Hydrocephalus Association of Ontario" (416-214-1056,
  1-800-387-1575) likewise reads as a provincial body in search results, with **no distinct
  Ottawa chapter or local service surfaced**. Recording this as the axis's "awareness
  contact only, not a confirmed family service" category, at the grain of "what this pass
  could find" — not a full own-site-leg verified absence.
- **FASD (fetal alcohol spectrum disorder)** — no dedicated Ottawa-specific FASD network or
  association surfaced in this pass's searches. **This is a genuine residual gap, not a
  verified absence** — no own-site leg over an enumerated provider set (e.g., checking CHEO's
  own FASD diagnostic clinic, if any, or the Ontario FASD Network's own site for an
  Ottawa-area listing) was completed. Flagged explicitly rather than silently dropped.
- **Rare disease** — Ottawa is home to the Canadian Organization for Rare Disorders (CORD)'s
  national office, but CORD is a national policy/advocacy body, not a local family-service
  provider — not chased as a candidate; no Ottawa-specific rare-disease family-service
  organisation was searched for or found this pass. **Residual gap, not a verified absence.**

## Axis 6 — Home-delivered meals with a disability (not seniors-only) stream

**Builds on 06_snowball.md's existing find, verified and extended here.** 06_snowball.md
already established the structural pattern — "six different community agencies run a
near-identical bundle... gated on 'seniors OR adults with a physical disability'" — with
four agencies quoted first-party: **South-East Ottawa CHC (SEOCHC)** ("Seniors aged 60+ or
adults aged 18+ with a physical disability"), **Western Ottawa Community Resource Centre
(WOCRC)** ("whether you're a senior or an adult living with a physical disability"), **Rural
Ottawa South Support Services (ROSSS)** (search-summary level, "55+ or a government
recognition of a disability," flagged pending first-party confirmation), and **The Good
Companions** (search-summary level, "adults 55 years and up and adults with physical
disabilities," flagged pending). This axis independently re-applies the age-bound test to the
CITYWIDE flagship org, finds a fifth CRC-bundle instance, and adds a culturally-specific
option — all clearing the "eligibility, not branding" bar explicitly.

### Meals on Wheels Ottawa / La Popote roulante Ottawa — citywide, explicit no-age-floor disability stream
- **What it is:** Ottawa's original, citywide Meals on Wheels charity (founded 1968 by the
  Ottawa City Union of The King's Daughters and Sons), delivering hot and frozen meals —
  **distinct from the neighbourhood-CRC-bundle pattern** above; this is a single citywide
  organisation, not one of the nine geographically-zoned agencies.
- **Who runs it:** Meals on Wheels Ottawa, a bilingual charitable not-for-profit.
- **Which municipality/municipalities:** Ottawa, citywide (frozen-meal delivery further
  divided into west-of-Rideau-Canal / east-of-Rideau-Canal logistics zones, not an
  eligibility boundary).
- **Catchment:** citywide; the org's own "Service Area Map" gates delivery-address
  eligibility (not independently loaded this pass).
- **Disability hook — quoted verbatim, first-party, mealsonwheels-ottawa.org's own eligibility
  list (both the FAQ and meal-program pages, worded slightly differently but substantively
  matching):** "Seniors (60+)... Adults who are chronically ill... **Adults living with a
  physical or mental disability**... Adults convalescing from surgery or illness... Adults
  undergoing medical treatment." ✅ **Clears the axis's age-bound test explicitly: the
  "adults living with a physical or mental disability" category carries no stated age floor**
  — a working-age adult with a disability qualifies on that clause alone, independent of the
  60+ seniors clause.
- **Ages:** no age floor for the disability-eligibility clauses; 60+ is only one of five
  qualifying categories.
- **Cost / value:** hot meals $8.60 each; frozen meals $53.12 for seven entrées (or a mixed
  five-entrée-plus-soups/desserts option); individual frozen items $3.65–$9.30.
- **How to apply:** phone 613-233-2424 or an online application form
  (`mealsonwheels-ottawa.org/application-form/` / `/meal-program/application-form/`).
- **URLs:** `https://mealsonwheels-ottawa.org/faq/` — LOADED-OK. `https://mealsonwheels-
  ottawa.org/meal-program/` — LOADED-OK. Both quoted first-party above.
- **Contact:** 613-233-2424. Hours Mon–Thu 8:30am–3:30pm, Fri 8:30am–2:30pm.
- **Currency evidence:** live own-site with current pricing and an active online application
  form.
- **Confidence:** high — first-party, directly quoted, explicit disability-inclusive
  eligibility language with no age floor on that clause, citywide reach.
- **Modality + provenance:** WebSearch → mealsonwheels-ottawa.org own-site (both FAQ and
  meal-program pages independently loaded and cross-checked against each other).
- **Already carried?** `grep -i "meals on wheels\|popote roulante" data/local_resources.csv
  data/programs.csv` — no hits. New. **This should likely be the PRIMARY citywide Meals-on-
  Wheels record**, with the neighbourhood CRC-bundle programs (SEOCHC/WOCRC/ROSSS/Good
  Companions/EORC below) noted as parallel/overlapping zone-based alternatives rather than
  the family's only door.

### Eastern Ottawa Resource Centre (EORC) — fifth instance of the CRC-bundle pattern
- **What it is:** Meals on Wheels for Eastern Ottawa (Orléans etc.) — extends 06_snowball.md's
  four-agency bundle finding to a fifth agency, and **the fifth of Ottawa's nine Snow Go zone
  agencies from Phase A to be confirmed running a parallel disability-hooked program**,
  further corroborating that pattern.
- **Disability hook (search-summary level, not yet independently browser-quoted — flagged):**
  "seniors and adults with a physical disability"; a related EORC page is explicitly titled
  "Services For Seniors & Adults With A Physical Disability."
- **Which municipality/municipalities:** Eastern Ottawa (matches EORC's Phase A Snow Go zone:
  Cumberland, Gloucester, FSAs K1B(part)/K1C/K1E/K1J/K1T/K1W/K2G/K4A/K4B/K4C/K4R/K0A(part)).
- **Cost / value:** "$8.25 per meal," hot meals, delivery Monday–Friday.
- **Contact:** 613-741-6025 ext. +300. Hours Mon–Fri 8:30am–4:30pm (4:00pm June–August).
- **URLs:** `https://eorc-creo.ca/portfolio-items/services-for-seniors-adults-with-a-physical-
  disability/` — found via search, **not independently browser-loaded this pass** — flagged
  for verification.
- **Confidence:** medium — disability hook and cost corroborated across two independent
  listings (a 211/CIOC-style record and the org's own apparent page title), but the org's own
  page was not directly loaded and quoted.
- **Already carried?** `grep -i "eastern ottawa resource centre\|EORC" data/
  local_resources.csv data/programs.csv` — no hits. New (pending verification).

### Jewish Family Services of Ottawa — Kosher Meals on Wheels
- **What it is:** a culturally/dietarily-specific meal-delivery option — Kosher meals, fresh
  (Wed/Fri) and frozen, with accommodation for "most special dietary needs including no-salt
  added, diabetic-friendly, vegetarian, and pureed/minced options."
- **Disability hook (search-summary level, flagged):** "seniors and adults with disabilities
  and convalescents" — again no stated age floor for the disability clause; a summarized
  source states "no restrictions on eligibility."
- **Cost / value:** fresh meals $9.00 (Wed) / $11.00 (Fri); frozen $8.50.
- **How to apply:** call to apply, "no documents required" — 613-722-2225 ext 315,
  gcohen@jfsottawa.com (Gilda Cohen).
- **URLs:** found via search across 211ontario.ca, champlainhealthline.ca and caredove.com
  records — **not independently browser-loaded on a jfsottawa.com/jewishottawa.com first-party
  page this pass**, flagged for verification.
- **Confidence:** medium — real, multiply-corroborated program with a genuine disability hook
  and no evident age floor, but not first-party-quoted this pass.
- **Already carried?** `grep -i "jewish family services\|kosher meals" data/
  local_resources.csv data/programs.csv` — no hits. New (pending verification).

**Verified absence check performed:** no home-delivered-meal provider found this pass or in
06_snowball.md restricts its disability-eligible clause to 65+ specifically — every program
identified either states a lower senior threshold (55 or 60) as ONE of several qualifying
categories, or states the disability clause with no age floor at all. **No seniors-only-65+
meal program was mistakenly included; the age-bound test was applied to each program's
eligibility PROSE, not its "Meals on Wheels" or "seniors" branding**, per the brief's rule.

---

## Summary count by confidence

**High confidence, first-party quoted (11):** Odawa Life Long Care (axis 1); Makonsag
Aboriginal Head Start special-needs inclusion (axis 1, medium-high); AISO + its FLSA
designation (axis 2); the O. Reg. 398/93 designation facts for L'Arche Ottawa, OCAPDD
(scoped), Service Coordination Support, and Centre psychosocial's designation-only fact (axis
2 — designation sourcing is high confidence even where the org's current program list is
lower); First Words (axis 3); CHEO Play and Learn at WOCRC (axis 3); Meals on Wheels Ottawa
(axis 6).

**Medium / medium-high confidence, corroborated across sources but not fully first-party
re-quoted (approx. 14):** ICDP via CHEO, Mothercraft CHEO playgroup (axis 3); Spark Lifecare,
Ottawa West Community Support, Partners in Parenting (axis 4, all three actually first-party
loaded — high on existence, medium on some details); Epilepsy Ottawa, DSANCR, Muscular
Dystrophy Canada Ottawa Chapter (axis 5); EORC Meals on Wheels, JFS Kosher Meals on Wheels
(axis 6); OCTC/CHEO designation-continuity question, Centre psychosocial/CAP's current
special-needs claim (axis 2).

**Low / medium-low confidence, flagged for direct verification before shipping (approx. 6):**
three ABA clinics + Recreational Respite's Ottawa presence (axis 4); Tourette Canada Ottawa
Chapter + Tourette Ottawa Connection (axis 5, site load failed).

**Verified absences / "checked, ruled out" (not candidates, own-site or full-instrument
method):** Wabano/TI/Inuuqatigiit/Akausivik/4 OAC members with no dedicated disability program
(axis 1); "Child and Community Resources" correctly excluded as North Bay not Ottawa despite
being the richest autism-keyword hit in the FLSA regulation (axis 2); Centre de jour
polyvalent des aînés (seniors-only, axis 2); Ottawa Salus/Royal Ottawa/Centretown CHC
(broader-than-disability, axis 2); OFCP and spina bifida/hydrocephalus (provincial contact
only, no confirmed distinct Ottawa service chapter, axis 5).

**Open gaps, explicitly not claimed as absences:** 4 OAC housing/employment orgs' own-site
depth (axis 1); full EarlyON-operator enumeration for CHEO-embedded streams (axis 3); FASD and
rare disease in Ottawa (axis 5).

## Three most valuable finds
1. **The O. Reg. 398/93 full-document read (axis 2)** — resolves Phase A's open FLSA-
   designation-instrument flag outright, with a working tooling fix (the French e-Laws URL
   renders as static HTML where the English one is chrome-only), and surfaces a programme-
   scoped-not-blanket designation trap in its clearest form yet (OCAPDD, item 160) plus a
   genuinely unresolved legal question (does OCTC's 2016 amalgamation into CHEO carry its FLSA
   designation forward?).
2. **CHEO Play and Learn embedded inside EarlyON sites (axis 3)** — the single clearest
   instance in this sweep of "a specialized stream running alongside a generic centre,
   findable only by reading the operator's own program schedule," exactly the axis's stated
   goal, corroborated at two independent EarlyON sites (WOCRC, Mothercraft).
3. **Meals on Wheels Ottawa's explicit no-age-floor disability clause (axis 6)** — a citywide
   flagship organisation, independently discoverable from the neighbourhood-CRC-bundle pattern
   06_snowball.md already found, with first-party-quoted eligibility language that clears the
   axis's age-bound test in the org's own words rather than by inference.

## Tool-call count, sub-agents, search budget
See the hunt file for the full tally (~115 tool calls total: ~55 WebSearch, ~30 WebFetch, ~15
Bash/curl, plus file writes). **Zero sub-agents spawned** — all six axes were swept first-hand.
**Did not run out of WebSearch** — well under half the shared ~200-call per-agent-tree ceiling
was used.
