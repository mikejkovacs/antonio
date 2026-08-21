# Ottawa — modality 09_axes_b (standing category-axis sweep, assigned axes B)

Status: COMPLETE. All six assigned axes produced candidates (axes 1-4, run directly) or
candidates plus a partial/thin absence (axes 5-6, stigmatised class, run by declared
sub-agents). No axis returned a blank. Written early and re-saved throughout per the brief.
Area: Ottawa (single-tier City, pop. 1,017,449). Read/written 2026-08-21.

**Total new candidates surfaced across all six axes: ~28**, plus several flagged leads/
lower-confidence items and cross-checks explicitly left for a verifier (see each axis section
and the companion hunt file for exact caveats — several candidates are HIGH confidence and
ready to move toward a row; several are MEDIUM/LOW and explicitly flagged as needing one more
verification step before shipping). Two organisations recur across axes and are flagged for a
verifier to treat as a single follow-up: **OCAPDD** (axis 1 developmental-services agency;
axis 6 unresolved justice-program lead on the same org) and **DSANCR/Down Syndrome Association**
(confirmed the SAME bilingual org across four separate SEAC rosters, not four different ones).

Six assigned axes: (1) SEAC rosters, (2) volunteer transport, (3) adapted sport/recreation,
(4) hospice-palliative under 65, (5) sexuality & relationships [stigmatised class],
(6) justice involvement [stigmatised class].

---

## Axis 1 — SEAC rosters (OCDSB, OCSB, CEPEO, CECCE)

Method: fetched each board's own SEAC/committee page and, where the page did not itself
publish a roster, the board's own posted meeting minutes (PDF) and/or its published family
guide's community-resource annex. All four boards run, all four checked. English boards
(OCDSB, OCSB) publish a standing roster directly on their SEAC page. The French boards
(CEPEO, CECCE) do not publish a standing roster page but their public meeting minutes name
the same member associations repeatedly across meetings, and CECCE's own parent guide carries
a full addressed community-resource annex — the exact "transition/guide names local agencies
with addresses" pattern the brief predicted, found here at the French Catholic board rather
than the English one.

### <Down Syndrome Association — National Capital Region (DSANCR)>
- **What it is:** A Down syndrome family-support and advocacy association for the Ottawa area,
  bilingual (English "DSANCR" / French "Association Syndrome de Down – Région de la Capitale
  Nationale").
- **Who runs it:** Independent registered charity; a Canadian Down Syndrome Society (CDSS) and
  Down Syndrome Association of Ontario (DSAO) affiliate.
- **Which municipality/municipalities:** Ottawa (National Capital Region, incl. Gatineau QC
  side, out of our scope).
- **Catchment:** Own site: "raise awareness about Down syndrome in the National Capital
  Region"; serves "the Down syndrome community" of the NCR.
- **Disability hook:** Own site, verbatim: "Be the first point of contact for information and
  support for the Down syndrome community... To provide support for people with Down syndrome
  and their families."
- **Ages:** Not age-restricted — "at every stage of life" (site language).
- **Cost / value:** Not published on the fetched pages; has a Membership section (not read).
- **How to apply:** Contact via email/phone; has an active events calendar (AGM 2026-09-23).
- **URLs:** Parent `https://dsancr.com/` — LOADED-OK (84,783 b direct curl; also confirmed via
  r.jina.ai, 11,566 b). Child `https://dsancr.com/about` — LOADED-OK, mission text quoted
  above.
- **Contact:** Phone 613-737-0658; email info@dsancr.com; mailing address PO Box 8025 Stn T,
  Ottawa ON K1G 3H6. Source: dsancr.com/about, read 2026-08-21.
- **Currency evidence:** Live events calendar shows an AGM dated 2026-09-23 at a named venue
  (Andrew Fleck Child Care Services, 700 Industrial Ave, Ottawa) — a forward-dated, specific
  event, not a static page.
- **Confidence:** HIGH. All six evidence tests met from the org's own site.
- **Modality + provenance:** Named as a member association on BOTH the OCDSB SEAC page
  ("Down Syndrome Association", dsancr.com link) and the OCSB SEAC roster ("Down Syndrome
  Association – NCR", Laura Haller rep). Also named (as "Association du syndrome de Down") on
  the CEPEO CCES minutes (S. Timezouert, Apr 2026) and the CECCE CCES minutes (G. Doucet) —
  confirmed to be the SAME bilingual org, not four separate ones, via cross-check against its
  own site's bilingual branding. This is the exact "Down syndrome association the community
  index said did not exist" pattern the brief flagged.
- **Already carried?** `grep -i "Down Syndrome" data/local_resources.csv data/programs.csv` —
  found Hamilton, Halton and Simcoe Down syndrome associations; **no NCR/Ottawa row exists.**
  NEW.

### <Association pour l'intégration sociale d'Ottawa (AISO)>
- **What it is:** A francophone-only developmental-services agency for people with an
  intellectual disability living in Ottawa — the only FLSA-designated org offering a full
  range of such services in French, per its own site.
- **Who runs it:** Independent charity, founded 1991.
- **Which municipality/municipalities:** Ottawa (city-wide, francophone residents).
- **Catchment:** Own site, verbatim (French): "Offrir aux personnes ayant une déficience
  intellectuelle et vivant à Ottawa, des services en français favorisant leur épanouissement et
  leur inclusion au sein de la communauté."
- **Disability hook:** Stated directly — "personnes ayant une déficience intellectuelle"
  (people with an intellectual disability).
- **Ages:** Not stated in what was read; likely all-ages given "vivant à Ottawa" framing —
  UNSETTLED, flag for a verifier.
- **Cost / value:** Not read.
- **How to apply:** Not read — contact info only.
- **URLs:** Parent `https://aiso.org` — LOADED-OK (WebFetch render; a raw browser/curl render
  returned only a cookie-consent shell, so the WebFetch tool's render is the working access
  path — note for the next agent hitting this JS-heavy site). Child page not separately
  identified.
- **Contact:** 235 rue Donald, bureau 150, Ottawa ON K1K 1N1; 613-744-2241; info@aiso.org.
  Cross-confirmed identically on both aiso.org and the CECCE guide annex.
- **Currency evidence:** Own-site mission statement is current (WebFetch read 2026-08-21); not
  independently dated beyond that.
- **Confidence:** MEDIUM-HIGH — the FLSA-designation claim and mission are stated by the org
  itself but I did not independently corroborate the FLSA designation instrument (matches the
  Phase A file's own unresolved FLSA caveat), and could not confirm currency with a dated
  artefact beyond the live mission page.
- **Modality + provenance:** Sourced from the CECCE parent guide's Annexe B
  ("HANDICAP DE DÉVELOPPEMENT — Région d'Ottawa"), corroborated on the org's own site.
- **Already carried?** `grep -i "AISO\|intégration sociale d'Ottawa"` — no hits. NEW.

### <Épilepsie Ottawa / Epilepsy Ottawa>
- **What it is:** A charity providing support, education, advocacy and public-awareness
  services for people with epilepsy/seizure disorders and their families.
- **Who runs it:** Independent registered charity (BN 14075 5869 RR0001).
- **Which municipality/municipalities:** Ottawa (bilingual site).
- **Catchment:** Not explicitly geo-scoped beyond the org's name and Ottawa office address;
  runs a "Clinique à Communauté" program suggesting local clinical-community bridging.
- **Disability hook:** Own site (French mission page), verbatim: "Ottawa Épilepsie est un
  organisme de bienfaisance sans but lucratif qui se consacre à l'amélioration de la qualité de
  vie des personnes atteintes d'épilepsie ou de troubles épileptiques et de leurs proches."
- **Ages:** Not stated in pages read — UNSETTLED.
- **Cost / value:** Not read.
- **How to apply:** Contact form / phone / email; hours 9am-5pm Mon-Fri per the contact page.
- **URLs:** Parent `https://www.epilepsyottawa.ca` — LOADED-OK (526,805 b direct curl). Child
  `/vision-et-mission` — LOADED-OK, mission quoted above. Child `/contact` — LOADED-OK,
  address/phone confirmed.
- **Contact:** The Bronson Centre, 211 Bronson Ave, Suite 207, Ottawa ON K1R 6H5; phone
  613-594-9255; toll-free 1-866-EPILEPSY; email info@epilepsyottawa.ca.
- **Currency evidence:** Active event pages (Ottawa Race Weekend, Ottawa Fire Truck Pull,
  #Iam1in100 campaign) linked live from the site footer.
- **Confidence:** HIGH. All six tests met.
- **Modality + provenance:** Named as a (then-vacant) SEAC seat on the OCSB roster
  ("Epilepsy Ottawa" — Vacant/Vacant). This is exactly the category-axis "epilepsy and other
  condition associations" axis inherited from Hamilton, cross-confirmed here via the SEAC
  route.
- **Already carried?** `grep -i "Epilepsy Ottawa"` — no hits. NEW.

### <Ontario Parents of Visually Impaired Children (OPVIC)>
- **What it is:** A province-wide, all-volunteer parent advocacy and peer-support association
  for parents/guardians of children and youth with vision loss (blind, low vision, deafblind,
  or vision loss plus another disability).
- **Who runs it:** Volunteer non-profit, no office or paid staff.
- **Which municipality/municipalities:** PROVINCE-WIDE — not Ottawa-specific — but holds a
  standing seat on multiple Ontario SEACs including OCSB's, which is the local point of
  contact.
- **Catchment:** Own site, verbatim: "provincially recognized as the organized non-profit,
  non-partisan advocacy voice of parents and guardians of children with vision loss in
  Ontario... OPVIC has representatives on several Special Education Advisory Committees around
  Ontario. It is entitled to be represented on those committees as the grassroots voice
  advocating for the needs of children with vision loss."
- **Disability hook:** Explicit — vision loss, low vision, deafblindness, or vision loss
  combined with another disability, in children/youth (and referenced as "adults" once too).
- **Ages:** Children and youth are the primary framing; one line also says "children, youth and
  adults with vision loss" — inconsistent on the same page, not resolved.
- **Cost / value:** Free peer support / advocacy; no service fee model found.
- **How to apply:** Email only (no office, all volunteer): contact via the site's encoded
  email form.
- **URLs:** Parent `https://opvic.ca` — LOADED-OK. Child `/about` — LOADED-OK, quoted above.
- **Contact:** Email only, via the site's contact-encoding widget (no direct address printed
  in what was read).
- **Currency evidence:** OCSB's live 2022-2026 SEAC roster names a current rep (Dawn Pickering,
  alternate Helen McRobbie) for OPVIC as of the 2025-05-01-published page.
- **Confidence:** MEDIUM — the org itself is province-wide, not an Ottawa-local body, so it is
  carried here as a flag rather than a firm local candidate: whether it belongs as a Layer-1
  ROW (vs. a province-wide entity already meant to be modelled once, centrally) is a judgement
  call for the verifier, not this finder. Noting it because it is a REAL, ACTIVE, currently-
  staffed Ottawa SEAC seat that a family could actually reach.
- **Modality + provenance:** Named on the OCSB SEAC roster.
- **Already carried?** `grep -i "OPVIC\|Visually Impaired Children"` — no hits. Flag for
  verifier: is this meant to be a single province-wide row, not an Ottawa-specific one?

### <Learning Disabilities Association of Ottawa-Carleton (LDAO-C)>
- **What it is:** A local chapter of the Learning Disabilities Association of Ontario, running
  tutoring, information/counselling, professional/parent training and a children's day camp.
- **Who runs it:** Independent non-profit, local chapter (CRN 119010304RR0001).
- **Which municipality/municipalities:** Ottawa-Carleton (name itself is the catchment
  statement).
- **Catchment:** Name + "By the Numbers" section frames itself as serving the
  Ottawa/Ottawa-Carleton community specifically (distinct legal entity from provincial LDAO).
- **Disability hook:** Own site, verbatim: "dedicated to promoting increased awareness and
  respect for persons with learning disabilities... helping diverse learners achieve their full
  potential" — explicitly learning disabilities and ADHD.
- **Ages:** Serves "children, families and professionals"; runs "Sunshine Day Camps" (implies
  school-age children) plus adult-facing training for parents/teachers/practitioners.
- **Cost / value:** Not published on pages read (tutoring appears fee-based; "no French-language
  tutoring program" noted on the FAQ, i.e. English-only tutoring).
- **How to apply:** Phone/email/contact form.
- **URLs:** Parent `https://www.ldaottawa.com` — LOADED-OK (307,391 b). Child `/about` —
  LOADED-OK, mission + stats quoted above. Child `/contact` — LOADED-OK, phone/email confirmed.
- **Contact:** Phone (613) 621-3043; email info@ldaottawa.com.
- **Currency evidence:** "By the Numbers (Annually)" stats page is actively maintained
  (700+ parents/teachers trained/yr, 600+ students tutored/yr, 90 children in day camps/yr).
- **Confidence:** HIGH.
- **Modality + provenance:** Named on the OCDSB SEAC roster ("Learning Disabilities Association
  of Ottawa-Carleton", Mike Marta) and the OCSB SEAC roster ("Learning Disabilities Association
  of Ontario, Ottawa Chapter (LDAO-OC)", vacant seat) — same org, two boards.
- **Already carried?** `grep -i "Learning Disabilities Association"` — no hits for Ottawa (only
  unrelated other-area rows in the broader search space checked). NEW.

### <VOICE for Children Who Are Deaf and Hard of Hearing — Ottawa chapter>
- **What it is:** A parent-run, chapter-based support and advocacy organisation for families of
  children who are deaf or hard of hearing.
- **Who runs it:** Province-wide charity organised into volunteer-led local chapters; Ottawa
  has an active, named chapter coordinator (not vacant).
- **Which municipality/municipalities:** Ottawa chapter — confirmed on the org's own
  chapters listing.
- **Catchment:** Chapter-based; "Don't live in one of the above regions? Consider starting your
  own chapter!" implies chapters are the geographic delivery unit.
- **Disability hook:** Deaf/hard-of-hearing children — explicit in the org name and its
  Educators/Alumni, Early Years, and SEAC-specific program pages.
- **Ages:** Early years through teens (site sections: Early Years, Children/Youth, Teens,
  Educators/Alumni).
- **Cost / value:** Not read.
- **How to apply:** Direct email to the chapter coordinator.
- **URLs:** Parent `https://www.voicefordeafkids.com` — LOADED-OK. Child `/Chapters` —
  LOADED-OK, Ottawa entry confirmed with a named coordinator and email.
- **Contact:** Ottawa chapter coordinator Julia Johnson, julia.lv.johnson@gmail.com (personal
  email — typical for an all-volunteer chapter structure; verifier should treat as the current
  live contact, not necessarily stable long-term).
- **Currency evidence:** The chapters list carries several explicitly "Vacant" chapters
  (Near North, Thunder Bay, Waterloo/Wellington) alongside Ottawa's staffed one — an actively
  maintained roster, not a stale copy-paste list.
- **Confidence:** HIGH.
- **Modality + provenance:** Named on the OCDSB SEAC roster ("VOICE for Deaf and Hard of
  Hearing Children", Lindsay Copland).
- **Already carried?** `grep -i "VOICE for"` — no hits. NEW.

### <Société franco-ontarienne de l'autisme (SFOA) — Ottawa/Orléans>
- **What it is:** A francophone autism family-support organisation, running programs such as
  "Samedi ensemble" (Saturday socialization/motor-skills sessions for children with ASD).
- **Who runs it:** Independent charity, based in Orléans (Ottawa).
- **Which municipality/municipalities:** Ottawa (Orléans), with province-wide francophone
  reach implied by the org name.
- **Catchment:** Not independently confirmed on the org's own site — **its own site
  (sfoautisme.org) returned an HTTP 503 "Service Unavailable" (Apache) on the day read**, so
  this candidate rests on THIRD-PARTY sources: a 211Ontario/eMentalHealth/Champlain Healthline
  listing plus the CECCE guide's addressed annex entry plus CECCE's own board minutes
  describing an active partnership (director Andreas Trau and president Carol Jolin presenting
  to the CECCE board, 2025-26 school year).
- **Disability hook:** Explicit — autism, francophone families specifically (eMentalHealth
  summary: "help to francophone individuals diagnosed with autism and their families").
- **Ages:** "Samedi ensemble" is child-focused (motor-skills/socialization); broader age range
  not confirmed.
- **Cost / value:** Not confirmed.
- **How to apply:** Phone/email per the CECCE guide.
- **URLs:** Parent `https://sfoautisme.org` — **503, Apache maintenance/capacity message, read
  2026-08-21 — NOT independently verified live.** This is a live-operation gap, not a proof of
  absence: CECCE's own board minutes describe an active, current (2025-26) financial/venue
  partnership with SFOA, which is stronger currency evidence than a static page would be.
- **Contact:** 105-240 Boul. Centrum, Ottawa ON K1E 3J4 (per CECCE guide); phone 613-830-4357
  ext. 300 or 343-996-2818; email sfoautisme@gmail.com.
- **Currency evidence:** CECCE board minutes (school year 2025-26) describe a LIVE annual
  awareness/fundraising campaign each April (Autism Awareness Month) and ongoing school-access
  partnership — dated, current, first-party evidence despite the dead website.
- **Confidence:** MEDIUM — real and clearly active per board minutes, but the org's own web
  presence could not be independently loaded the day of this sweep. A verifier should re-try
  sfoautisme.org before shipping, or use the CECCE guide + minutes as the standing source.
- **Modality + provenance:** Named on the CEPEO CCES minutes ("Société franco-ontarienne de
  l'autisme", R. Goldfinger) AND independently in the CECCE board minutes (a presentation from
  its director and president) AND in the CECCE parent guide's annex. Triple-sourced across two
  boards' own governance documents — this is a strong signal despite the dead .org.
- **Already carried?** `grep -i "franco-ontarienne de l'autisme\|SFOA"` — no hits. NEW.

### <RESO — Regroupement des parents et amis des enfants sourds et malentendants franco-ontariens>
- **What it is:** A francophone parent-support and resource organisation for families of deaf
  or hard-of-hearing children, teaching LSQ (Quebec Sign Language) alongside French.
- **Who runs it:** Independent non-profit, funded in part by Canadian Heritage and the Trillium
  Foundation (logos on its own site).
- **Which municipality/municipalities:** Named explicitly in a current (undated but recent)
  video project as an "Ottawa en toute Inclusivité" (Assemblée de la francophonie de l'Ontario)
  partner — an Ottawa-specific inclusion initiative.
- **Catchment:** Own site: "Avec la LSQ et le français, tout enfant sourd peut communiquer,
  réussir et s'épanouir" (with LSQ and French, every deaf child can communicate, succeed and
  flourish) — francophone Ontario-wide framing, with an Ottawa-specific project tie confirmed.
- **Disability hook:** Explicit — deaf/hard-of-hearing children.
- **Ages:** Children (parent-support framing; "vous venez d'apprendre que votre enfant est
  sourd?" — new-diagnosis parents).
- **Cost / value:** Has a "Devenir membre" (become a member) page; fee not read.
- **How to apply:** Phone/email/website contact form.
- **URLs:** Parent `https://www.resosurdite.com` — LOADED-OK (104,248 b).
- **Contact:** Phone 613-722-3336; email resosurdite@gmail.com; mailing address C.P. 175,
  Clarence Creek ON K0A 1N0 (per the CECCE guide — Clarence Creek is just east of Ottawa's
  border in The Nation municipality, so note this for the verifier: the ORGANISATION's mailing
  address is technically outside the City of Ottawa boundary even though its documented
  activity and partnership are Ottawa-based — catchment, not headquarters location, should
  govern inclusion).
- **Currency evidence:** A dated 2026 video/documentary project (Ottawa en toute Inclusivité)
  is live on the org's own homepage.
- **Confidence:** MEDIUM-HIGH — real, active, Ottawa-tied, but the mailing-address-outside-city
  nuance needs a verifier's judgement call on how to record catchment.
- **Modality + provenance:** Named on the CECCE board minutes ("l'Association ontarienne des
  Sourd(e)s francophones (AOSF) et le Regroupement des parents et amis des enfants sourds et
  malentendants franco-ontariens organisent une sortie en famille..."), and independently in
  the CECCE parent guide's annex under "HANDICAP PHYSIQUE."
- **Already carried?** `grep -i "RESO\|sourds et malentendants franco"` — no hits. NEW.

### <AFPED+ — Association francophone des troubles d'apprentissage>
- **What it is:** A francophone learning-disabilities family-support association running
  conferences, "soirées d'appui" (support evenings) and other parent programming.
- **Who runs it:** Independent non-profit.
- **Which municipality/municipalities:** Orléans (Ottawa).
- **Catchment:** Not independently read on a dedicated "who we serve" page (the `/qui-sommes-
  nous` URL 404s — a guessed path, not a confirmed dead org; the site's own nav links to
  "Nous joindre" via a different anchor). Address confirms an Ottawa (Orléans) base.
- **Disability hook:** Name itself — troubles d'apprentissage (learning disabilities).
- **Ages:** Not confirmed.
- **Cost / value:** Membership-based (site nav shows "Devenir membre" / member login).
- **How to apply:** Membership signup online; email dg@afped.ca.
- **URLs:** Parent `https://afped.ca` — LOADED-OK (43,652 b direct). Child `/qui-sommes-nous` —
  **404** (guessed path; correct contact anchor is `/qui-sommes-nous#contact` per the site's own
  nav, not independently reloaded).
- **Contact:** 240 boulevard Centrum, Unité 105, Orléans ON K1E 3J4; email dg@afped.ca.
- **Currency evidence:** Site references a live "Programmation 2025-2026" (conferences, soirées
  d'appui) — current school-year programming.
- **Confidence:** MEDIUM — org and address confirmed live and current-year-dated, but I did not
  load a working "who we serve"/eligibility page, so the disability-hook quote rests on the org
  name and CECCE minutes rather than the org's own eligibility prose.
- **Modality + provenance:** Named on the CEPEO CCES minutes ("Association francophone de
  parents d'enfants dyslexique ou ayant tout autre trouble d'apprentissage", L. Carter) and
  independently on the CECCE board minutes under the same near-identical name, and in the CECCE
  guide annex as "AFPED+ – Association francophone des troubles d'apprentissage."
- **Already carried?** `grep -i "AFPED"` — no hits. NEW.

### <Ottawa-Carleton Association for Persons with Developmental Disabilities (OCAPDD) / Open Hands>
- **What it is:** A large, multi-service developmental-disability agency running residential
  services, employment services, recreation, Passport fee-for-service, homeshare/lifeshare and
  community support/SIL.
- **Who runs it:** Independent charity ("OCAPDD/Open Hands").
- **Which municipality/municipalities:** Ottawa-Carleton (name itself states catchment; also
  runs Silver Spring Farm as a named program site).
- **Catchment:** Own site, verbatim: "provides support to hundreds of persons with
  developmental disabilities, in every aspect of life."
- **Disability hook:** Explicit — developmental disabilities; "fully a third of the people
  supported by OCAPDD are also affected by physical disabilities and other medical
  considerations."
- **Ages:** Not confirmed on the page read (residential/employment framing suggests
  predominantly adult, but the site was not fully explored — deep-dive territory, not this
  sweep's job).
- **Cost / value:** Passport fee-for-service program named on the nav; amounts not read.
- **How to apply:** "Eligibility and Access" page exists (not read); Contact Us page exists.
- **URLs:** Parent `https://ocapdd.on.ca` — LOADED-OK via direct curl (200, 20,695 b); **r.jina.ai
  repeatedly timed out on this domain (422 TimeoutError, both root and `/about-us/`) — flag for
  future agents: use direct curl, not r.jina.ai, for ocapdd.on.ca.**
- **Contact:** Not independently extracted in this pass (page nav confirms a Contact Us page
  exists; address/phone not captured — a verifier's next step, not done here).
- **Currency evidence:** Live news references on the fetched page (a CTV segment and a CBC
  reference about supportive-housing advocacy) — not independently dated in the excerpt
  captured.
- **Confidence:** MEDIUM — real and clearly substantial (this reads like the anchor
  developmental-services agency for Ottawa-Carleton, comparable to a "Community Living X" in
  other areas), but contact/ages/cost were not fully extracted this pass; **this is exactly the
  kind of large agency the finder brief warns is often already carried under a different modality
  file for this same area — check the other Ottawa 01-07 finder files before treating as new.**
- **Modality + provenance:** Named on the CECCE parent guide annex ("Association d'Ottawa-
  Carleton pour personnes ayant une déficience intellectuelle (AOCPDI)" — the French name for
  the same English-named org) under "HANDICAP DE DÉVELOPPEMENT."
- **Already carried?** `grep -i "OCAPDD\|Ottawa-Carleton Association for Persons"` — no hits in
  `data/`. Flag: **check sibling Ottawa modality files (01-07) for this org before treating as
  a clean new find** — I did not have visibility into their contents.

### École Le Transit (CEPEO) — special-education day-treatment school partnership
- **What it is:** Not a SEAC member association but an institution-as-provider-surface find
  reached via CEPEO's own "Éducation spécialisée" nav link: a CEPEO school that delivers
  francophone education INSIDE day-treatment/residential-care institutions, in partnership with
  four named treatment providers.
- **Who runs it:** CEPEO, in partnership with CHEO, Youth Services Bureau (YSB), Le Royal
  (Royal Ottawa), and Centre le CAP.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** Own site, verbatim: "L'école Le Transit regroupe des centres de jour et offre
  un enseignement aux élèves francophones de 4 à 18 ans placés dans des établissements de soins
  et ou de traitement de jour."
- **Disability hook:** Explicit — "le comportement et les besoins particuliers de certains
  élèves exigent une aide plus intensive que celle offerte dans un milieu régulier" (behavioural
  and special needs requiring more intensive support than a regular setting).
- **Ages:** 4-18.
- **Cost / value:** Public education — no fee (standard school board program).
- **How to apply:** Placement-driven (via the treatment institution, not direct registration) —
  not fully traced.
- **URLs:** Parent `https://letransit.cepeo.on.ca/` — LOADED-OK (5,765 b via r.jina.ai).
- **Contact:** Not separately captured; reached via CEPEO's general line (613-742-8960).
- **Currency evidence:** Live 2025-2026 blog/news posts on the site.
- **Confidence:** MEDIUM — real and clearly operating, but this is a school PROGRAM, not an
  independent service body, so how it should be modelled (row type) is a judgement call for
  whoever ships it, not this finder.
- **Modality + provenance:** Found by following CEPEO's own "Éducation spécialisée" nav link
  (which unexpectedly resolves to a whole separate school site, not a program description page)
  while sourcing the CCES committee content.
- **Already carried?** `grep -i "Le Transit\|letransit"` — no hits. NEW, flagged as a
  program/institution rather than a standard local body.

### Lower-confidence / flagged-not-fully-verified leads from the same SEAC sweep
- **Ottawa-Carleton Assembly of School Councils (OCASC)** — SEAC member (OCDSB) but NOT
  disability-specific (a general parent-council federation) — OUT of scope per the brief, noted
  only in case a future agent re-trips over it.
- **Inclusion Action in Ontario (IAO)** — named on BOTH OCDSB and OCSB SEAC rosters (Traci
  Clarke chairs OCSB's committee AND reps IAO), own site confirms mission ("leading voice in
  Ontario for the inclusion of students with disabilities"), but it is explicitly PROVINCE-WIDE
  advocacy, not an Ottawa-local service body. Flag for verifier judgement, not written as a
  full candidate.
- **Fetal Alcohol Spectrum Disorder / Ontario Network of Expertise (FASD/ONE)** — named on both
  OCDSB and OCSB rosters, but is a province-wide knowledge/referral network ("Create a
  sustainable, provincial organization that connects the FASD landscape"), not an Ottawa-local
  direct-service body. Not written up as a full candidate for the same reason as IAO.
- **Ontario Timbre de Pâques / Easter Seals Ontario** — named as a SEAC member on both OCSB
  (vacant seat) and CECCE ("Association Timbre de Pâques Ontario", M. Vautour, later resigned
  per Nov 2025 CECCE minutes) — this is the PROVINCIAL Easter Seals org, already very likely
  carried centrally; not written up as new.
- **Association ontarienne des Sourd(e)s francophones (AOSF)** — named once in CECCE minutes
  co-organising an event with RESO; province-wide francophone Deaf association, not confirmed
  Ottawa-specific — flagged, not written up.
- **OCSB's own "Guide to Special Education for Families"**
  (`sites.google.com/ocsb.ca/guide-to-special-education/home`) was NOT fetched this pass — the
  brief's "Catholic board's transition guide with addresses" pattern was already fully
  satisfied by CECCE's guide (found first, richer), so OCSB's guide was deprioritised under
  the time budget. **Flag for a follow-up pass**, since it may carry an independent, English-
  language addressed community list that duplicates or extends the CECCE one.
- **CEPEO's own "Guide de transition"** — per its 2026-04-07 CCES minutes, this guide is STILL
  IN DEVELOPMENT ("les avancées du Guide de transition... les membres peuvent faire part de
  leurs commentaires tout au long de la création"). **Not yet published — this is current,
  dated, first-party evidence that CEPEO does not yet have a finished transition guide**, as
  distinct from CECCE which already has one. Worth tracking for a future refresh pass, not a
  finding to ship now.

## Axis 2 — Volunteer transport

Method: since Phase A already identified the nine community agencies that deliver the City's
Snow Go program on a postal-code zone map (the "Ottawa analogue of the Peel/Halton trap" —
see `00_phase_a.md`), I treated that zone map as the PROVIDER SET for volunteer transportation
too — these are exactly the kind of neighbourhood non-profit that also runs a volunteer-driver
program, funded outside the Snow Go line — and checked each one's own site for a
transportation program, prioritising the three that own the brief's named rural fringe zones
(West Carleton via WOCRC, Cumberland via EORC, Osgoode/Rideau via ROSSS).

### <Western Ottawa Community Resource Centre (WOCRC) — Transportation>
- **What it is:** Door-through-door accessible rides for medical appointments, grocery
  shopping and community-service visits, with wheelchair-accessible vehicles on request.
- **Who runs it:** Western Ottawa Community Resource Centre, a City-funded community non-profit
  (also the Snow Go agency for the same zone).
- **Which municipality/municipalities:** West Ottawa incl. **Bells Corners, Barrhaven, Kanata,
  Carp, West Carleton, Goulbourn** (same zone as WOCRC's Snow Go territory, per Phase A).
- **Catchment:** Own site publishes two explicit postal-code bands — "Suburban Postal Codes"
  (K2B, K2C, K2E, K2G, K2M, K2H, K2J, K2K except K2K 1X7, K2L, K2R, K2S, K2T, K2V) and "Rural
  Postal Codes" (K0A, K2K 1X7, K2W, K7S) — with DIFFERENT pricing for each, which is itself the
  rural-vs-urban evidence the brief is looking for.
- **Disability hook:** Own site, verbatim: "accessible transportation for seniors and adults
  living with physical disabilities... This service is available to individuals who are able
  to transfer safely and independently into a vehicle." No minimum age stated on this page
  (contrast ROSSS below, where a minimum age is asserted by a third party but not by ROSSS's
  own site).
- **Ages:** Not explicitly gated by age in the text read — "seniors and adults" framing, no
  numeric floor found.
- **Cost / value:** Fully published fee table. Suburban: $12 (1-10km) / $17 (11-30km) / $22
  (31-50km) / $32 (51-70km) / $42 (71-90km) / $0.50/km over 91km. Rural: $11 return (0-30km) /
  $19.50 return (31+km) / $10 return for grocery trips. Parking extra; 24-hr cancellation
  policy.
- **How to apply:** Phone 613-591-3686, option 3, to book (advance scheduling required).
- **URLs:** Parent `https://wocrc.ca/program/transportation/` — LOADED-OK (21,727 b via
  r.jina.ai). Also cross-linked from `https://wocrc.ca/program/west-carleton-community-support-
  services/` (not separately loaded — the rural sub-brand of the same program).
- **Contact:** 613-591-3686 (option 3); site also lists a French-language mirror at
  `wocrc.ca/fr/program/transport/` (not loaded).
- **Currency evidence:** Live fee table with 2025-dated image asset filenames
  (`wheelchair-van-image-wesbite-2025-08...jpg`) and a note that WOCRC "also collaborates with
  OC Transpo to provide rural partner routes" — a live cross-link to octranspo.com's own rural-
  transportation page.
- **Confidence:** HIGH. All six tests met; this is the strongest single find on this axis
  because of the published, dual-tier (urban/rural), disability-explicit fee table.
- **Modality + provenance:** Found by checking the Phase A Snow Go zone agencies' own sites for
  a parallel transportation program, per this axis's assigned focus on the rural fringe.
- **Already carried?** `grep -i "Western Ottawa Community Resource\|WOCRC"` — no hits. NEW.

### <Eastern Ottawa Resource Centre (EORC) — Transportation Services>
- **What it is:** Rides to non-urgent medical appointments, essential services and grocery
  stores.
- **Who runs it:** Eastern Ottawa Resource Centre, a City-funded community non-profit (also the
  Snow Go agency for eastern Ottawa incl. Cumberland and Gloucester, per Phase A).
- **Which municipality/municipalities:** "Ottawa's east end communities" — same Snow Go zone as
  EORC (K1B part, K1C, K1E, K1J, K1T, K1W, K2G, K4A, K4B, K4C, K4R, K0A part), which covers
  **Cumberland**, the brief's named rural fringe area.
- **Catchment:** Own site, verbatim: "to older adults and adults with physical disabilities
  residing in Ottawa's east end communities."
- **Disability hook:** Explicit — "adults with physical disabilities," not seniors-only.
- **Ages:** Not numerically gated in what was read; "older adults AND adults with physical
  disabilities" is the framing (the "and" distinguishing the two populations is itself the
  evidence this is not seniors-only).
- **Cost / value:** Not published on the summary page read (a "Learn more" child link exists,
  not separately followed — time-budget cut).
- **How to apply:** Not captured this pass (contact page exists at eorc-creo.ca/contact-us/,
  not separately loaded).
- **URLs:** Parent `https://eorc-creo.ca/programs/seniors-and-adults-with-physical-
  disabilities-support-services/` — LOADED-OK (2,687 b). The GUESSED URL
  `.../programs-services/transportation/` **404s** — the correct live path is the one above;
  recorded so a future agent doesn't waste a call re-discovering it.
- **Contact:** Not captured this pass — flag for the verifier to pull phone/address from
  `eorc-creo.ca/contact-us/`.
- **Currency evidence:** Not independently dated this pass.
- **Confidence:** MEDIUM — real and clearly disability-inclusive by its own wording, but
  contact/cost/currency were not fully chased under the time budget; the six-test bar is only
  PARTIALLY met (catchment, disability hook and URL liveness yes; contact and currency no).
- **Modality + provenance:** Same Snow Go-zone-agency method as WOCRC above.
- **Already carried?** `grep -i "Eastern Ottawa Resource Centre\|EORC"` — no hits. NEW
  (incomplete record — needs a follow-up pass before shipping).

### <Rural Ottawa South Support Services (ROSSS) — Transportation>
- **What it is:** Door-through-door non-urgent transportation to medical/dental appointments,
  banking, grocery shopping and social visits, using screened volunteer drivers and agency
  vans.
- **Who runs it:** Rural Ottawa South Support Services, a City-funded community non-profit
  (also the Snow Go agency for **Osgoode and Rideau-Goulbourn wards**, per Phase A — the exact
  rural fringe area the brief names).
- **Which municipality/municipalities:** Osgoode, Rideau-Goulbourn wards, incl. Manotick, North
  Gower, Richmond (per Phase A's ROSSS Snow Go zone; the transportation program's own zone was
  not independently re-confirmed as identical, but ROSSS is a single rural-south agency with
  one office).
- **Catchment:** ROSSS's own site (home page, since the guessed `/services/transportation/`
  page did not resolve to a dedicated page — see below): "our rural seniors and adults with
  disabilities."
- **Disability hook:** "seniors and adults with disabilities" language on the org's own site
  (home page); a third-party listing (211Ontario, via WebSearch summary) additionally states
  eligibility as "Seniors and adults with disabilities living independently... minimum age 65
  years" — **this is an internal contradiction I could NOT resolve this pass**: ROSSS's own
  general framing does not gate on age, but the 211 record's stated eligibility text does. A
  verifier MUST phone ROSSS or pull the referral/registration form before shipping an age floor
  either way — do not assume 65+ from the third-party listing alone, and do not assume no floor
  from the home-page framing alone.
- **Ages:** UNRESOLVED — see above. This is exactly the kind of ambiguity the brief's
  eligibility-reading rule is aimed at.
- **Cost / value:** "Cost is based on mileage travelled" (per the 211Ontario record); ROSSS's
  own page did not surface a fee table in what was read.
- **How to apply:** Named staff contact: Jennifer Baxter, Team Lead, Transportation and
  Operations Support — jennifer.baxter@rosss.ca, 613-692-4697 ext. 230 (per the 211Ontario
  record, not independently re-confirmed on rosss.ca).
- **URLs:** Parent `https://rosss.ca/` — LOADED-OK, but the guessed child URL
  `rosss.ca/services/transportation/` redirected to (or rendered as) the general home page, not
  a dedicated transportation page — **the correct URL was not found this pass**; flag for a
  verifier to locate ROSSS's actual transportation program page via its own site nav or
  sitemap.
- **Contact:** Main office 1096 Bridge St, Ottawa ON K4M 1J2; 613-692-4697 (per 211Ontario,
  third-party — not independently re-confirmed on rosss.ca this pass).
- **Currency evidence:** Home page shows a live "Winter 2025/2026" newsletter graphic and a
  "Gateway to Care" program stat ("1383 hours of services to over 80 clients") — current, but
  not transportation-specific.
- **Confidence:** MEDIUM-LOW — real organisation, clearly serving the right rural fringe
  wards, but the age-eligibility contradiction and the missing dedicated program URL mean this
  does NOT fully clear the six-test bar as written. Ship only after a verifier resolves the
  age question directly with ROSSS.
- **Modality + provenance:** Same Snow Go-zone-agency method; corroborated via a 211Ontario
  WebSearch summary (not independently reloaded from 211Ontario's own page — a further gap to
  flag).
- **Already carried?** `grep -i "Rural Ottawa South Support\|ROSSS"` — no hits. NEW (but see
  the confidence caveat above before treating as ready to ship).

### Not pursued further (out of scope or lower priority under the time budget)
- **The Good Companions — Transportation** and **Ottawa West Community Support — Medical
  Appointments**: both surfaced in the search, both serve "seniors" primarily; Good Companions'
  own eligibility line (per search snippet) does read "adults with physical disabilities" in
  addition to 55+, so it may clear the bar, but neither was independently fetched this pass —
  flagged as unswept leads, not absences.
- **Volunteer Ottawa "Medical Appointment Drivers"** — the search result itself is titled
  "INACTIVE," i.e. Volunteer Ottawa's own listing marks this volunteer-recruitment posting as
  no longer active. Not a program absence (the underlying agency programs above are active),
  just a dead recruitment ad — noted so a future agent doesn't re-surface it as new.
- **South East Ottawa Community Health Centre** — actively recruiting volunteer drivers per a
  Volunteer Ottawa posting; not independently fetched for a program-eligibility page this pass.
- No absence is claimed for this axis — three live, disability-hooked, rural-fringe-specific
  candidates were found, meeting the "candidates" bar rather than the "verified absence" bar.

## Axis 3 — Adapted sport and recreation

Method: web search across parasport, therapeutic riding, and inclusive swim/skate, then
own-site verification of each hit, applying the brief's warning to distinguish a club that
genuinely runs a disability-specific program from one that merely says it welcomes everyone.
The City of Ottawa's own Inclusive Recreation page turned out to publish exactly the kind of
disability-by-program grid needed to make that distinction directly from a primary source.

### <City of Ottawa — Inclusive Recreation (specialized programs and services)>
- **What it is:** The City's own disability-adapted recreation unit, running a portfolio of
  named programs plus two support services (Shared Care one-to-one camp integration; Inclusive
  Mentor support for existing program staff).
- **Who runs it:** City of Ottawa, Recreation, Cultural and Facility Services — Inclusive
  Recreation unit (municipal, direct delivery).
- **Which municipality/municipalities:** Ottawa (city-wide; programs at named facilities across
  the city, via Register Ottawa).
- **Catchment:** City-wide; some programs are age/need-gated per the City's own published grid.
- **Disability hook:** Explicit and GRANULAR — the City's own page publishes a needs-type grid
  (Developmental / Cognitive / Therapeutic / Medically fragile or technology dependent) crossed
  against named programs for three age bands (Adult 18+, Youth ~13-17, Child 5-12). Named
  programs include: Variety Adult Day Program, Acquired Brain Injury program, Summer Plus camp,
  Rock, Rattle and Roll, Inclusive swim colours yellow/coral, "Spirit" (child/youth, referral
  required BY CHEO specifically), and general "other inclusive recreation and cultural."
- **Ages:** Per program — the City's own three age bands (18+, ~13-17, 5-12); private swim
  lessons available at any age via neighbourhood facilities.
- **Cost / value:** Not published on this page (fees set per Register Ottawa listing per
  program; some are contact/assessment-gated rather than open registration).
- **How to apply:** Two tracks — most programs via Register Ottawa (`register.ottawa.ca`);
  some ("Spirit", Acquired Brain Injury, Variety Adult Day Program) require contacting the
  Inclusive Recreation coordinators directly or a third-party referral (CHEO, for "Spirit").
  Shared Care requires an intake assessment BEFORE camp start, first-come-first-served.
- **URLs:** Parent `https://ottawa.ca/en/recreation-and-parks/inclusive-recreation-and-
  accessible-places/specialized-programs-and-services` — LOADED-OK via r.jina.ai (9,413 b; a
  direct curl would likely hit the Incapsula stub per Phase A's tooling note, not tested
  directly since jina worked). Child `staff-roles-and-contact-information` (the "Contact us"
  link) — NOT independently loaded this pass; flag for verifier to pull named
  coordinator/phone.
- **Contact:** Not independently extracted — see above.
- **Currency evidence:** This is a live, structured program-eligibility GRID rather than
  marketing prose — the kind of first-party artefact the brief treats as strong evidence, though
  it does not itself carry a visible "last updated" date.
- **Confidence:** HIGH on existence/disability-hook/catchment; MEDIUM on
  contact/cost/currency-date (not independently chased this pass).
- **Modality + provenance:** WebSearch "inclusive swim skate program disability Ottawa
  Ontario" → City's own inclusive-recreation page.
- **Already carried?** `grep -iE "Inclusive Recreation.*Ottawa|Ottawa.*Inclusive Recreation"`
  — no hits (only other-area rows like Hamilton/Toronto's equivalent programs exist). NEW.

### <Therapeutic Riding Association of Ottawa-Carleton (TROtt)>
- **What it is:** The only CanTRA (Canadian Therapeutic Riding Association)-accredited
  therapeutic riding centre in the Ottawa area — mounted adaptive riding (therapeutic riding,
  para-dressage, Special Olympics equestrian) plus ground-based Equine Assisted Learning.
- **Who runs it:** Independent registered charity, 50+ years operating.
- **Which municipality/municipalities:** Ottawa — facility at 6362 Bank Street (rural south
  Ottawa, near the ROSSS/Greely zone from axis 2).
- **Catchment:** Ottawa-Carleton (name and facility location).
- **Disability hook:** Own site, verbatim: "our mission is to provide accredited therapeutic
  horseback riding and other equine-assisted programs that enhance the quality of life for
  persons with disabilities... individuals with physical, mental, or developmental
  disabilities."
- **Ages:** Not numerically gated in what was read — "children and adults" per a
  cross-corroborating search snippet.
- **Cost / value:** Not published on the pages read.
- **How to apply:** Phone 613-821-1844 or email eal@ottawatherapeuticriding.ca for Equine
  Assisted Learning / Horse Powered Reading specifically; general "Book a Visit" line invites a
  phone call.
- **URLs:** Parent `https://www.ottawatherapeuticriding.ca/` — LOADED-OK (4,892 b via
  r.jina.ai).
- **Contact:** 613-821-1844; eal@ottawatherapeuticriding.ca; 6362 Bank Street, Ottawa (per
  search-result corroboration, not independently reloaded from a contact page).
- **Currency evidence:** Not independently dated this pass (no event calendar or dated post
  captured in the fetch).
- **Confidence:** HIGH on identity/mission/disability-hook; MEDIUM on currency (no dated
  artefact captured).
- **Modality + provenance:** WebSearch "therapeutic riding disability Ottawa Ontario."
- **Already carried?** `grep -iE "TROtt|Therapeutic Riding"` — no hits. NEW.

### <SWAM Ottawa>
- **What it is:** One-on-one volunteer-instructor swimming lessons for children with
  disabilities, at a warm therapeutic pool with full accessibility features.
- **Who runs it:** SWAM (a national volunteer-run chapter network; this is the Ottawa chapter,
  distinct from the City of Ottawa's own "Swim City" program).
- **Which municipality/municipalities:** Ottawa — Jack Purcell Pool, 320 Jack Purcell Lane,
  Centretown.
- **Catchment:** Local to the Jack Purcell Pool site.
- **Disability hook:** Own site, verbatim: "SWAM runs one-on-one swimming lessons for kids aged
  3-16 years with a wide variety of special needs."
- **Ages:** 3-16.
- **Cost / value:** Framed as "affordable" in the search summary; not independently confirmed
  from the fetched page (which did not show a price).
- **How to apply:** Not captured on the fetched home page (a registration path was not
  followed this pass).
- **URLs:** Parent `https://www.swamottawa.ca/` — LOADED-OK (1,610 b via r.jina.ai — a short
  but complete single-page site).
- **Contact:** Not independently captured (home page did not show phone/email; explicitly
  warns "do not call the pool, SWAM is not a City of Ottawa program").
- **Currency evidence:** Not independently dated.
- **Confidence:** HIGH on identity/eligibility/ages (verbatim quoted); MEDIUM overall pending
  contact/cost.
- **Modality + provenance:** WebSearch "inclusive swim skate program disability Ottawa
  Ontario"; cross-corroborated by a second snippet describing a Special Olympics/SWAM
  partnership.
- **Already carried?** `grep -i "SWAM Ottawa"` — no hits (Hamilton's S.W.A.M. chapter IS
  carried, at `prog_swam_hamilton` — confirms this is a real national chapter network with an
  established Layer-1 pattern to follow; Ottawa's chapter itself is NOT yet carried). NEW.

### <Special Olympics Ontario — Greater Ottawa>
- **What it is:** The Ottawa chapter of Special Olympics Ontario — year-round sport training
  and competition for people with an intellectual disability.
- **Who runs it:** Special Olympics Ontario, local chapter ("Special Olympics Ottawa").
- **Which municipality/municipalities:** Ottawa (city-wide; programs run "in schools, community
  centres, parks, and sports facilities throughout the city").
- **Catchment:** Own site, verbatim: "In the Ottawa area, programs run year-round... Special
  Olympics Ottawa is a community of over 500 athletes and more than 300 volunteers, offering
  more than 30 programs across 25 sports."
- **Disability hook:** "enriching the lives of people with intellectual disabilities through
  sport."
- **Ages:** Explicit age bands — Active Start 2-6, FUNdamentals 7-12, Youth Multisport 13-21,
  core sport programs 13+.
- **Cost / value:** Fee-based (registration lottery for high-demand sports); own site notes
  Passport Ontario funding may be claimable against registration fees, though "Special Olympics
  Ottawa does not facilitate funding or claims."
- **How to apply:** Online via a linked CrowdChange registration portal, or mail-in
  form+waiver+cheque; registration deadline for the Fall/Winter 2026-27 lottery was 2026-08-31.
- **URLs:** Parent `https://ottawa.specialolympicsontario.ca/` — LOADED-OK (6,919 b via
  r.jina.ai).
- **Contact:** Mailing address: Special Olympics Ontario – Greater Ottawa, P.O. Box 23119,
  Ottawa (matches the CECCE guide's independently-sourced address for "Ottawa Special Olympics
  Ontario," cross-confirming both sources).
- **Currency evidence:** Live, forward-dated registration deadline (2026-08-31 for Fall/Winter
  2026-27) and a specific lottery mechanism description — strong currency evidence.
- **Confidence:** HIGH. All six tests substantially met.
- **Modality + provenance:** WebSearch "inclusive swim skate program disability Ottawa
  Ontario" AND independently named in the CECCE guide annex under "LOISIRS ET PARRAINAGE" —
  two independent routes to the same org, addresses matching.
- **Already carried?** `grep -iE "Special Olympics Ottawa|Greater Ottawa"` — no hits (only the
  province-wide `loc_special_olympics_on` row and other-area chapter rows like Hamilton/Halton/
  York/Simcoe exist). NEW — Ottawa's chapter is the gap.

### <Ottawa Wheelchair Basketball (Ottawa-Carleton Wheelchair Sports Association)>
- **What it is:** A wheelchair basketball club offering both recreational and competitive
  play.
- **Who runs it:** Independent club, hosted/listed within the ParaSport Ontario club directory.
- **Which municipality/municipalities:** Ottawa (name states catchment; est. 1976 per the
  WebSearch summary).
- **Catchment:** ParaSport Ontario listing, verbatim: "Ottawa Wheelchair Basketball is the
  largest and longest-running wheelchair basketball program in Ottawa. We offer recreational
  and competitive opportunities to people of all ages, genders, abilities and experience
  levels."
- **Disability hook:** Wheelchair basketball — inherently physical-disability-hooked by sport
  type, though the "all... abilities" phrasing on its own is the exact trap the brief warns
  about (a program that says it welcomes everyone). The org's identity as a PARASPORT club
  (listed under ParaSport Ontario, wheelchair-specific sport) is the actual evidence of a
  disability-specific program, not the "all abilities" marketing line alone.
- **Ages:** "People of all ages."
- **Cost / value:** Not published on the page read.
- **How to apply:** The listing references "visiting us at our website" for more information
  but the club's own independent URL was not captured in this pass — only its ParaSport Ontario
  hosted profile page was read.
- **URLs:** Parent `https://parasportontario.ca/clubs/ottawa-carleton-wheelchair-sports-
  association` — LOADED-OK (16,372 b via r.jina.ai) — **this is a THIRD-PARTY directory page
  hosting the club's own description, not the club's own site; the club's independent URL was
  not found this pass.**
- **Contact:** Not captured — flag for verifier.
- **Currency evidence:** The directory page shows a live August 2026 events calendar, but the
  dated events shown (Variety Village Weekly Boccia Program) belong to a DIFFERENT club also
  hosted on the same ParaSport Ontario template — do not attribute that currency evidence to
  OCWSA itself.
- **Confidence:** MEDIUM-LOW — real and named, but sourced entirely through a third-party
  directory rather than the club's own site, with no independent contact or currency
  confirmation. A verifier should find the club's own site/Facebook before shipping.
- **Modality + provenance:** WebSearch "adapted sports disability Ottawa Ontario parasport
  club."
- **Already carried?** `grep -iE "Wheelchair Basketball|OCWSA"` — no hits. NEW (needs
  independent-source follow-up before shipping).

### Blocked / not fully pursued
- **Abilities Centre Ottawa** (`abilitiescentreottawa.org/programs-and-services/`) — the site
  returned a bot-check/CAPTCHA interstitial via r.jina.ai ("This page maybe requiring CAPTCHA").
  Per the brief's tooling rule, this is bot-blocking, not evidence of anything about the
  program. WebSearch summary describes "ASAD programming dedicated to para athletes striving to
  compete at the provincial, national and international level" — high-performance-focused, so
  may be a narrower fit than a general community program. **Not written up as a full candidate
  — flag for a verifier with browser access to re-attempt.**
- **ParaSport Ontario's own "Find a Club" Ottawa results** were not exhaustively enumerated —
  the OCWSA/wheelchair-basketball hit was the clearest single result; a fuller pass through
  `parasportontario.ca/clubs/alphaindex/o` and a filtered Ottawa search was not done under the
  time budget. Flag as an incomplete enumeration, not a converged one.
- No absence is claimed for this axis — five solid candidates plus one flagged-incomplete one
  were found; the bar for "candidates" was clearly met.

## Axis 4 — Hospice-palliative under 65

Method: verified the Phase A-flagged Roger Neilson House as the paediatric anchor, then swept
beyond it for a working-age-adult equivalent, applying the illness-vs-disability scope test
throughout (a hospice serving a child or working-age adult with a life-limiting condition is
IN scope; a seniors-only palliative programme is not).

### <Roger Neilson Children's Hospice (Roger Neilson House)>
- **What it is:** A ten-bed paediatric hospice — the paediatric palliative-care anchor for
  Eastern Ontario, Western Québec and Nunavut.
- **Who runs it:** Independent not-for-profit, in partnership with the Ottawa Senators Hockey
  Club, CHEO, and the CHEO Foundation; located on CHEO's grounds.
- **Which municipality/municipalities:** Ottawa (399 Smyth Road), serving a much wider
  catchment.
- **Catchment:** Own site, verbatim: "For children experiencing a progressive, life-limiting
  illness and for their immediate and extended families, there is no other place in Ottawa,
  Eastern Ontario, Western Québec and Nunavut like Roger Neilson Children's Hospice."
- **Disability hook:** Life-limiting illness in children/youth — explicit and squarely the
  in-scope illness-vs-disability test case named in the task brief.
- **Ages:** "Newborns, children, youth" per its own mission statement; a Young Grievers Camp
  story additionally confirms bereavement support extends to siblings. Explicit adult (65+? or
  any adult) ceiling not stated in what was read — flag as an open question for a verifier,
  though "children, youth" framing strongly implies a paediatric-only ceiling (consistent with
  "one of only six" paediatric hospices in Canada).
- **Cost / value:** Not published on the pages read (charitable hospice model; typically
  no-charge — not independently confirmed here).
- **How to apply:** Not captured this pass — referral pathway not independently traced.
- **URLs:** Parent `https://www.rogerneilsonchildrenshospice.ca/` — LOADED-OK. Child `/about/`
  — LOADED-OK (5,287 b), full mission/vision/values quoted above.
- **Contact:** 399 Smyth Road, Ottawa (per WebSearch corroboration; not independently reloaded
  from a dedicated contact page this pass).
- **Currency evidence:** Live "Our Stories" section with recent-dated content (a federal
  funding announcement for a "palliative care resource hub" surfaced in the search results,
  suggesting active/current programming) and membership in current active networks (Kids Come
  First Health Team, Champlain Regional Palliative Care Network).
- **Confidence:** HIGH on identity/mission/catchment/disability-hook; MEDIUM on cost/contact/
  application-route (not independently chased).
- **Modality + provenance:** Phase A file flagged this as a "plausible anchor... verify it and
  hunt beyond it" — verified directly from the org's own site.
- **Already carried?** `grep -i "Roger Neilson"` — no hits. NEW.

### <Hospice Care Ottawa — residential hospice care (May Court Hospice, Ruddy-Shenkman
  Hospice "Hein House", Maison de l'Est)>
- **What it is:** Free, 24-hour residential end-of-life hospice care across three (soon four)
  sites in Ottawa, plus in-home volunteer support, day hospice, and caregiver/bereavement
  support — explicitly NOT age-gated to seniors.
- **Who runs it:** Hospice Care Ottawa, a community-based charitable non-profit.
- **Which municipality/municipalities:** Ottawa — May Court Hospice (banks of the Rideau
  River), Ruddy-Shenkman Hospice/"Hein House" (Kanata, 110 McCurdy Drive), and Maison de l'Est
  (a francophone site, 380 Le Boutillier Ave, third floor of Résidence Cité Parkway).
- **Catchment:** City-wide across the three/four sites.
- **Disability hook:** Own site, verbatim: "Do you have a patient with a diagnosis of a
  life-limiting illness, is within the last days to weeks of life and requires 24-hour care?"
  — **no age qualifier anywhere in the admission language read.** This is the exact positive
  case the illness-vs-disability scope test is looking for: a genuinely all-ages hospice, not a
  seniors program, serving anyone (including a working-age adult 18-65) with a life-limiting
  illness.
- **Ages:** Not gated — "individuals with life-limiting illnesses" (verbatim, from the closing
  cost-disclosure line) with no numeric floor or ceiling found.
- **Cost / value:** Own site, verbatim: "There is no charge to the individuals with
  life-limiting illnesses and their families we serve." FREE.
- **How to apply:** "Admission to Residence Hospice Care is made through your health care
  provider" — a referral-based model, with a downloadable admission-criteria PDF and a
  downloadable "smart referral" form linked directly from the page.
- **URLs:** Parent `https://www.hospicecareottawa.ca/` — LOADED-OK. Child
  `/services/residential-hospice-care/` — LOADED-OK (4,140 b), **carries an explicit
  `Published Time: Fri, 21 Aug 2026` HTTP header** — read the same day as this sweep, about as
  fresh as evidence gets.
- **Contact:** Admissions Coordinator, 613-796-6555.
- **Currency evidence:** The page's own HTTP `Published Time` header is dated the day of this
  sweep (2026-08-21); also documents a specific 2020-05-26 board policy decision on MAiD,
  showing active, maintained governance-level content, not a static brochure page.
- **Confidence:** HIGH. All six tests substantially met, with an unusually strong currency
  signal (a same-day HTTP-header publish timestamp).
- **Modality + provenance:** WebSearch "hospice palliative care young adults life-limiting
  illness Ottawa Ontario."
- **Already carried?** `grep -iE "Hospice Care Ottawa|May Court Hospice|Ruddy-Shenkman|Maison
  de l'Est"` — no hits. NEW.

### Checked, not written up (private commercial or out-of-scope)
- **Ottawa Neuromuscular Centre's "Palliative Care" page**
  (ottawaneuromuscularcentre.com/copy-of-adaptive-living) turned out to be a link-out resource
  page pointing to PRIVATE commercial home-care companies (Ottawa Homecare, Qualicare Ottawa,
  Assurance Homecare) plus the Champlain Hospice Palliative Care Program — the private
  businesses are OUT of scope per the brief; the Champlain program is a regional coordination
  body, already effectively represented via Hospice Care Ottawa/Roger Neilson above, so not
  separately written up.
- **The Ottawa Hospital's Supportive and Palliative Care** and **Bruyère Health's Palliative
  Care** — both are large institutional programs "accessible at any age or stage of illness"
  per their own marketing language, but neither is a dedicated under-65 or disability-specific
  body — they are the general hospital-based palliative pathway, not a distinct local
  entity distinguishable from standard hospital care. Not written up as candidates; noted so a
  future agent does not need to re-check them from scratch.

No absence is claimed for this axis — the paediatric anchor was confirmed and a genuine
all-ages (non-seniors-gated) adult hospice body was additionally found, satisfying the axis's
scope test on both sides (child and working-age adult).

## Axis 5 — Sexuality and relationships [STIGMATISED CLASS]

Run by a sub-agent (Sonnet, one level deep, no further sub-agents permitted) under the same
evidence/absence bar as the rest of this file. Full detail, including the complete own-site
sweep of the enumerated provider set, lives in
`findings/09_axes_b_axis5_sexuality.md` and `findings/09_axes_b_axis5_sexuality_hunt.md`
(both already written and committed alongside this file). Summary below; do not treat this
summary as a substitute for the full file when shipping.

**One candidate, MEDIUM confidence:**

### <OILRC "Healthy Relationships I/II" workshop (Ottawa Independent Living Resource Centre)>
- A recurring workshop inside OILRC's Peer Support Program "Skills & Workshops" track, alongside
  goal-setting, employment skills and financial literacy.
- Disability hook is CROSS-DISABILITY, not developmental/intellectual-disability-specific —
  OILRC's own mission is "all persons with any disability," which is in-scope generically but a
  narrower fit than the axis's developmental/intellectual-disability framing.
- Live, dated: September 16 & 30, 2026 sessions on OILRC's own Peer Support calendar page.
- Free; register by visiting in person or emailing peersupport@oilrc.com.
- Parent `https://oilrc.com/` and child `https://oilrc.com/peer-support` both LOADED-OK
  (direct curl). **Note: WebSearch-indexed URLs for this org
  (`oilrc.com/our-programs/`, `oilrc.com/workshops-and-community-programs/`) are STALE and
  404 — use `/programs` and `/peer-support` instead.**
- Contact: 613-236-2558 (peer support ext. 222); 103A-1400 St. Laurent Blvd, Ottawa K1K 4H4.
- `grep -i "oilrc\|Independent Living Resource Centre"` — no hits (a DIFFERENT org,
  "Breaking Down Barriers Independent Living Resource Centre," serving Simcoe/Grey/Bruce, IS
  carried — not a duplicate). NEW.

**The strongest finding on this axis is a documented, NAMED, historically-identified gap, not
a program:** Planned Parenthood Ottawa's own "Past Programs" page states, verbatim, that PPO
ran a "Disability and Sexuality Program" from 2016-2018 because "we have heard from the Ottawa
community that a program on the topic of Disability and sexuality is in high demand... but have
yet to establish consistent funding for this work." This is first-party evidence that the
community need is real, named, and specifically documented as UNFUNDED — not simply
undiscovered. PPO's general Educational Workshops program is separately, currently suspended
site-wide ("no longer accepting workshop requests... due to financial constraints").

**Own-site read completed (LOADED-OK, full crawl) for:** OCAPDD, Service Coordination
Support/DSO Eastern Region, Ottawa Public Health, Planned Parenthood Ottawa, OILRC, Sexual
Assault Support Centre of Ottawa — six of the ten enumerated providers, satisfying the axis's
required own-site leg for the bulk of the provider set. **Search-snippet-only (thinner,
flagged as such, not treated as confirmed absences) for:** CHEO, Ottawa's CHRCs, L'Arche
Ottawa, Montfort Renaissance, and the four school boards.

No program combining a stated developmental/intellectual-disability hook with sexuality/
relationships/consent content was found anywhere in Ottawa's own service landscape — this is
recorded as a THIN absence for the ID/DD-specific slice (six of ten providers fully crawled,
four snippet-only) rather than a hard verified absence at full-grain, per the sub-agent's own
honest accounting. A francophone-specific leg mostly surfaced Quebec clinical literature rather
than Ottawa providers — genuinely thin, not confirmed absent.

## Axis 6 — Justice involvement [STIGMATISED CLASS]

Run by a second sub-agent (Sonnet, one level deep, no further sub-agents permitted), same bar.
Full detail lives in `findings/09_axes_b_axis6_justice.md` and
`findings/09_axes_b_axis6_justice_hunt.md`. Summary below.

**Seven candidates found:**

- **HIGH:** **Integrated Forensic Program / FITT-DD (The Royal / Royal Ottawa Health Care
  Group)** — explicit developmental-disability eligibility stream ("FITT-DD," DSO-confirmed
  eligibility) inside a forensic mental-health treatment/court-support program, Ottawa +
  Brockville, referral-only via Crown/courts/Ontario Review Board.
  `theroyal.ca/programs-clinics-services-directory/integrated-forensic-program/` LOADED-OK.
- **HIGH:** **Youth Mental Health Court Worker Program (Youth Services Bureau of Ottawa)** —
  ages 12-17, explicit "developmental needs (incl. Acquired Brain Injury)" eligibility, named
  current staff contact (Michelle Pasztor), dated Feb-2025 referral form.
  `ysb.ca/services/youth-justice-services/youth-mental-health-court-worker/` LOADED-OK.
- **MEDIUM:** **Connect Protect (Ottawa Police Service / MedicAlert)** — the functional Ottawa
  equivalent of a vulnerable-persons registry (autism, dementia, FASD, epilepsy, etc. named
  explicitly); NOT free ($129.99/yr MedicAlert subscription); registration child URL
  (medicalert.ca) not independently loaded, so scored medium not high.
  `ottawapolice.ca/.../community-safety-and-well-being/connect-protect/` LOADED-OK; the OLD
  bookmarked OPS URL 404s post-relaunch.
- **MEDIUM:** **Red Maple Supportive Residence / Justice Transition Home (John Howard Society
  Ottawa)** — transitional housing for people with developmental disabilities + complex needs
  releasing from institutions/corrections; explicit disability quote but thin on catchment,
  cost and process. `johnhoward.on.ca/ottawa/services/residences/` LOADED-OK.
- **MEDIUM:** **Court Outreach / Justice Brokerage (Service Coordination Support — DSO Eastern
  Region)** — a named DSOER service diverting people with a developmental disability toward
  mental health court; real but documented in a single terse sentence.
  `scsonline.ca/intake/application-dsoer/service-definitions-dso/` LOADED-OK.
- **LOW:** **JHS Ottawa Mental Health Court reintegration support** — disability hook is
  structural (placement at the Mental Health Court), not quoted on JHS's own page; also
  explicitly male-only.
- **LOW:** **OPS Mental Health Unit / Mobile Crisis Response Teams** — borderline fit for
  "justice involvement" (it's crisis response, not court/charge/victim-specific); disability
  hook is implicit, not stated.

**Checked and explicitly EXCLUDED (own-site-confirmed, no disability hook stated):** Ottawa
Victim Services/VCARS, OPS Victim Support/V-WAP (only a generic non-discrimination clause, not
an eligibility hook), Elizabeth Fry Society Ottawa, OPS Adult Pre-Charge Diversion, ARCH
Disability Law Centre (confirmed it does NOT offer any criminal-justice service, province-wide
or local), Clinique Juridique Francophone d'Ottawa, LaRessource (professional-facing capacity-
building only, not a direct service to individuals).

**Verified absence:** No Ottawa "Blue Envelope"-style police communication-card program for
autistic/DD drivers — WebSearch found only U.S. jurisdictions, and OPS's own Community Safety
and Well-Being page (own-site, LOADED-OK) lists its full vulnerable-persons support set
(Connect Protect + Operation Access) with no separate card/envelope program. Connect Protect
is the functional substitute OPS has chosen instead — "no program keyed to this specific
modality," not "no help available." Similarly: no evidence of a SEPARATE francophone-specific
police justice-liaison program beyond OPS's general bilingual delivery (French-language
WebSearch returned only non-Ottawa results).

**Unresolved leads (own-site check NOT completed — flagged as gaps, not claimed as
absences):** ocapdd.on.ca (justice/dual-diagnosis program page not directly navigated),
bgcottawa.org (disability stream within its youth diversion program not checked), and
medicalert.ca/subscription-plans (Connect Protect's own registration child URL).
