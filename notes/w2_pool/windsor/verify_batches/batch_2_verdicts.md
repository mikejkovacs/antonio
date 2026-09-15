# batch_2 — verifier verdicts (Windsor, City of Windsor service area)

Model: claude-sonnet-5. Sub-agents: 0 declared (none spawned this batch — all 40 rows verified
directly). Scratch: `.../scratchpad/w2_verify_batch2/`.

## Fetch-pass header

- Client: plain `curl -L` with full browser headers (Chrome 128 UA, `Accept`/`Accept-Language`
  set, **no `Accept-Encoding` set by hand**), 20s timeout, redirects followed. This client alone
  cleared every host in this batch — **no client rotation was needed**: 0 hosts recorded blocked,
  0 zero-byte 200s. All bodies non-trivial size (smallest live body 3.9 KB, a bland dead-record
  redirect — see below).
- 68 URLs extracted mechanically from the batch's `urls` column, plus 6 more reconstructed by
  hand where the register wrote a **relative path resolved against the wrong base** (W117's
  `/309/community-members`, `/305/faq`, `/299/appointments` are relative to
  `/psychological-services-and-research-centre/`, not site root — the literal register string
  404s; the correct nested path is what was actually fetched and is what's cited below. Same
  defect risk flagged for any future row using a bare `/NNN/slug` URL on a Drupal site).
- Confirmed dead/soft-404 child URLs: `https://www.wrh.on.ca/SickleCellDiseaseSCDProgram` (404,
  wrong slug — pass-1 already flagged this as wrong-slug, not a live URL, correctly not carried
  as primary); `https://psso.ca/windsor-essex/` (404, WordPress "Page not found" — a **guessed**
  child URL, not evidenced by any link; the org's own site has no Windsor-Essex-specific page).
- Confirmed dead **registry** record (not a host-block): `https://windsoressex.cioc.ca/record/WIN0721`
  redirects to `cioc.ca`'s own "About CIOC and the OpenCIOC Project" page — CIOC's original
  member-portal software was **retired in 2016** ("CIOC's software suite was transitioned to an
  Open Source project"); the whole `*.cioc.ca` platform is dead, not just this one record. Any
  future candidate sourced only from a `cioc.ca` subdomain needs a second, live witness.
- HTML comments were preserved and read (not just stripped) per the runbook rule; no
  commented-out closure banners found in this batch.

---

### W117 Psychological Services and Research Centre (PSRC)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Real entity — University of Windsor (public university, `.ca` institutional domain) running
     PSRC as its Clinical Psychology graduate program's training clinic. PASS.
  2. URLs — parent `https://www.uwindsor.ca/psychological-services-and-research-centre/` live
     (200). Child pages as **written in the register 404** (wrong base path); re-fetched at the
     correct nested path — `.../309/community-members` (200), `.../305/faq` (200),
     `.../299/appointments` (200), plus `.../307/contact-us` (200, not in the register but needed
     to check the contact field) — all live and content-matching.
  3. Catchment — Windsor + Essex County, FAQ quote confirmed live verbatim: "Approximately 70% of
     PSRC clients are adults and children (ages 6 and up) from Windsor and Essex county, including
     refugees and victims of human trafficking."
  4. In-population match — adults 18+ and children/adolescents 6–17 assessed for LD, ADHD, mood
     and anxiety disorders. **Exclusion confirmed live, stated twice on the Community Members
     page: "We do not offer assessments for Autisim [sic] Spectrum Disorder (ASD)."** A family
     asking specifically about autism assessment is in the wrong place here.
  5. Contact — confirmed live on Contact Us: The House on Riverside, 2629 Riverside Drive West,
     Windsor ON N9B 1B4; 519-253-3000 ext. 7012 / 519-973-7012 (direct); fax 519-561-1408;
     clekic@uwindsor.ca — matches the row exactly.
  6. Currency — live current Drupal theme/nav, FAQ client-volume stats presented as current
     figures, fee schedule stated in present tense. PASS.
- **What moved:** Two things, opposite directions.
  1. **The batch's amendment block (`12_pass2_angles.md`) claims pass-2 "resolves" pass-1's
     self-referral hedge, stating the live Appointments/FAQ pages permit self-referral and name
     Ontario Works / the Learning Disabilities Association as referral routes.** Direct re-fetch
     of the actual "How to Book an Appointment" page refutes this: **"Clients may be referred for
     an assessment by schools, community agencies, or by professionals including psychologists,
     social workers, counsellors, and physicians. Psychotherapy clients must be current University
     of Windsor students."** No self-referral language and no mention of Ontario Works or the
     Learning Disabilities Association anywhere on the Appointments, Community Members, or FAQ
     pages (checked all three in full). **Pass-1's original hedge was more accurate than pass-2's
     "resolved" correction — the correction is refuted.** Ship pass-1's phrasing: "referral by
     school, community agency, or professional (psychologist, social worker, counsellor,
     physician); self-referral is not stated as an option."
  2. Genuinely new/confirmed via source: the ASD exclusion (both instances, quoted above); $10
     late-cancellation fee framed as "$10 fee for cancelled appointments if 24 hours' notice is
     not given" (register's "no-show fee" framing is close but the source's own wording is a
     cancellation fee, not strictly a no-show fee — minor wording correction); fee-for-service to
     community members confirmed verbatim ("offered on a fee-for-service basis to... members of
     the community"). The sliding-scale claim remains **unconfirmed** on every live page checked —
     pass-1's flag holds, do not ship as fact.
- **Catchment, per municipality:** Not municipality-differentiated in source — "Windsor and Essex
  county" as one phrase, serving all nine per the area's general catchment language (no
  Pelee-specific statement; per the structural addenda, do not assume Pelee — write catchment as
  "Windsor and Essex County" without asserting Pelee).
- **Dated facts:** None with an effective date; ongoing service.
- **Served-summary sentence:** A free-standing university clinic offering low-cost psychological,
  psychoeducational, and neuropsychological assessments (learning disabilities, ADHD, mood/anxiety)
  to Windsor-Essex adults and children age 6+ — but it does **not** assess Autism Spectrum
  Disorder, and psychotherapy there is limited to enrolled University of Windsor students.
- **already_carried:** Confirmed new — structurally parallel to the already-carried
  `loc_cpsr_uottawa` (University of Ottawa's equivalent clinic), not a duplicate of it. The
  pass-2 sub-agent's independent re-find of this same org is a duplicate lead, correctly folded
  in as a correction rather than a new row (see amendments file) — but see "what moved" above:
  the correction it proposed does not survive re-fetch.

---

### W118 APEX — Adaptive Physical Exercise Program (University of Windsor / Community Living Windsor-Essex)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Real entity — University of Windsor's Centre for Human Performance and Health (CHPH),
     corroborated independently by UWindsor News (institutional domain) and CHPH's own
     separately-hosted site. PASS.
  2. URLs — all three live: UWindsor News article (200), `chphuwindsorkin.com/community-programs`
     (200), `chphuwindsorkin.com/apex` (200, thin as pass-1 flagged — one paragraph).
  3. Catchment — Windsor (Toldo Lancer Centre / TLC gym, main campus); no independent municipal
     residency gate — access is via being a supported client of the partner developmental-services
     agency, not geography.
  4. In-population match — "adults with IDD" (CHPH's own page); UWindsor News: "individuals with
     intellectual and developmental disabilities," ages not bounded but example participant is an
     adult. PASS.
  5. Contact — Chad Sutherland, chph@uwindsor.ca, (519) 253-3000 ext. 4050, Toldo Lancer Centre —
     not independently re-confirmed on a dedicated contact page this pass (the `/apex` page says
     "Learn more here" without a separate contact block); carry as given, flagged unconfirmed.
  6. Currency — CHPH's own APEX page is undated but structurally current (live nav, describes
     current partnerships); the UWindsor News article is dated **2025-05-30**, i.e. **over a year
     old relative to today (2026-09-14)** — the register's rationale field mis-cites this as
     "2026-05-30." Correction below.
- **What moved:**
  1. **Partner-organization identity is wrong as named.** The candidate's own title says
     "Community Living Windsor-Essex." CHPH's own `/apex` page uses that exact phrase once:
     "In partnership with Community Living Windsor-Essex." But the only source that names an
     actual person and quotes them — the UWindsor News article — identifies the partner
     **six separate times, unambiguously, as "Community Living Essex County"** ("a partnership
     between the University of Windsor and Community Living Essex County"; "adults supported by
     Community Living Essex County"; quotes "Shelbey Pillon, planning and technology supports
     manager at **Community Living Essex County**"). Shelbey Pillon's own email domain elsewhere
     in this same wave's finds (`spillon@communitylivingessex.org`, under W149's amendments) is
     `communitylivingessex.org` — CLEC's real domain, not `clwindsor.org` (Community Living
     Windsor's real, separately-carried, distinct organization). **"Community Living
     Windsor-Essex" is not a real third organization** — it is CHPH's own loose paraphrase of
     Community Living Essex County. The register's rationale block calling this "the same partner,
     two names used across its own materials" is itself imprecise: one of the "two names" is a
     genuine, differently-domained, separately-carried sister organization (Community Living
     Windsor), and conflating them risks a family in Windsor proper being pointed at a
     Essex-County-gated intake. **Correct the row's partner name to Community Living Essex
     County**, note CHPH's page uses "Community Living Windsor-Essex" loosely, and do not read
     that phrase as evidence CLW is also a partner.
  2. **Date correction:** the program-launch/news date is **2025-05-30**, not 2026-05-30 as the
     register's currency-evidence field states — a one-year mis-transcription of an otherwise
     correctly-quoted date.
  3. Confirmed unchanged: 12-week, twice-weekly, TLC gym location, started 2010, ~14-year-running
     partnership per Sutherland's own quote ("a partnership was established that would continue
     for the next 14 years").
- **Catchment, per municipality:** Not municipality-gated — gated by CLEC client status (Essex
  County's developmental-services agency), so in practice reaches families already connected to
  CLEC rather than a Windsor-proper family without a CLEC connection. The "APEX in the Community"
  school-expansion arm names GECDSB (county-wide board) explicitly, WECDSB "explored."
- **Dated facts:** None forward/backward effective-dated; the 2025-05-30 news date is descriptive,
  not a program end/start boundary.
- **Served-summary sentence:** A twice-weekly adapted exercise program for adults with
  intellectual/developmental disabilities, run at the University of Windsor's athletic facility in
  partnership with **Community Living Essex County** (not "Windsor-Essex" as titled) — access runs
  through being a supported CLEC client, with a newer classroom-based expansion into GECDSB
  schools.
- **already_carried:** Confirmed new. Note for the orchestrator: this amendments file also carries
  **ten additional, distinct Community Living Windsor (CLW) and Community Living Essex County
  (CLEC) programme-page finds** (SAS academic accommodations, CLW Respite, CLW Fee-for-Service,
  CLW Employment Support [Windsor-only], CLW Remote Supports, CLW Government Support/DSO
  navigation, CLW Personalized Service Navigation, CLW Family Support, CLW Financial Planning,
  CLW Bursaries, CLW MyCommunityHub, plus CLEC's Access Services, Accommodation Supports, Career
  Compass, Community Participation Supports, Enhanced Specialized Services, Family Home Program,
  Personal Outcomes Planning, Respite Supports, Supported Independent Living, Virtual Supports) —
  none of these carry a `cand_id` in this batch and none were verified here; they are **new leads
  for a future finder/register pass**, not part of my 40-row assignment. Flagging by name so they
  are not silently lost the way the critic found prior corrections were.

---

### W120 Sickle Cell Disease (SCD) Program
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — Windsor Regional Hospital (public hospital corporation, `.on.ca` domain). PASS.
  2. URLs — Adult page live (200, re-fetched, confirms Patient Assistance Fund quote and dated
     events verbatim); Pediatric page live (200) but genuinely thin, matching pass-1's flag —
     confirmed by direct read: content beyond nav is a five-name "MEET THE TEAM" staff list only,
     no eligibility/catchment/how-to-access prose. The third URL
     (`SickleCellDiseaseSCDProgram`) 404s as pass-1 already correctly flagged (wrong slug, never
     proposed to ship).
  3. Catchment — no boundary published on either page, as pass-1 stated; consistent with a
     hospital-referral norm, not confirmed as area-wide by quoted text.
  4. In-population match — chronic genetic condition, explicit developmental-delay-in-children
     and organ-damage/pulmonary-hypertension-in-adults hook; both Pediatric and Adult streams
     named. PASS.
  5. Contact — Call Centre 519-253-5253, scdteam@wrh.on.ca confirmed live on the Adult page footer.
  6. Currency — independently re-confirmed dated live events relative to today (2026-09-14):
     "Bake Sale – September 30, 2026" and "GANSID Congress – October 23–25, 2026" both read as
     genuinely upcoming from today's date, not stale. One flag: the Pediatric page's footer reads
     "© Copyright 2023 Windsor Regional Hospital" — a stale copyright line on an otherwise live,
     navigable page (the same WRH CMS template used site-wide); read as ordinary footer
     staleness, not a closure signal — no closure/suspension language anywhere.
- **What moved:** Nothing material — this row ships close to as written. Minor: the register's
  characterization of the Pediatric page as "thin (staff names only)" is confirmed precisely
  correct by direct read, not just asserted.
- **Catchment, per municipality:** Not stated by source; do not assert a boundary either way.
- **Dated facts:** Event dates are informational (bake sale, congress), not eligibility-affecting;
  both read true today.
- **Served-summary sentence:** A Windsor Regional Hospital multidisciplinary clinic for sickle
  cell disease and thalassemia, with separate Adult and Pediatric streams and its own Patient
  Assistance Fund for medication/treatment/transportation costs — hospital-referral norms apply,
  self- vs. physician-referral is not stated.
- **already_carried:** Confirmed new — first sickle cell program in Layer 1 for any area.

---

### W122 Independent Living Centre London & Area (ILCLA)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Real entity — ILCLA is a registered Independent Living Resource Centre; corroborated by the
     Direct Funding program's own first-party contact page (`dfontario.ca`) plus the org's own
     site. PASS (two independent witnesses, one a provincial-program page).
  2. URLs — `dfontario.ca/contact/london.html` re-fetched: 200, load-bearing quote confirmed live.
     `ilcla.ca` 302-redirects to `ilcla-website.wixsite.com/ilcla` — 200, confirmed. The Wix site
     is a large (3.8 MB), image-heavy, mostly-template page; genuine content is thin — this is a
     materially under-built org web presence for the sole intake point of a provincial program
     serving nine municipalities, worth flagging as an operational-fragility note, not a reason to
     reject.
  3. Catchment — confirmed live: `dfontario.ca` states "Covers the regions of Elgin, Huron,
     Middlesex, Oxford, Perth, Essex, Kent and Lambton" — Essex named explicitly, matching the
     row. The Wix site's "Windsor, Ontario" / "Essex County" service-area entries were not
     independently re-extracted from the very large body this pass (thin content, high noise) —
     carry the `dfontario.ca` quote as the primary evidence, the org's own site as secondary/
     consistent.
  4. In-population match — this is the LOCAL DELIVERY AGENT for the already-carried provincial
     `prog_direct_funding` (adults with physical disabilities self-managing attendant care) — gate
     inherited from that row, correctly not restated here.
  5. Contact — 500 South Street Unit 6, London ON N6B 1C3; (519) 660-4667; ed@ilcla.ca — confirmed
     as given in `dfontario.ca/contact/london.html`; not independently re-verified against the Wix
     site (thin/template content did not surface a matching contact block on this pass).
  6. Currency — `dfontario.ca` page has no dated article but is the live current routing page for
     Direct Funding intake; acceptable per the brief's routing-page allowance. The Wix photo
     timestamp (2025-12-05) is second-hand from pass-1, not independently re-confirmed.
- **What moved:** Nothing material corrected; the structural finding stands and is the
  load-bearing fact: Windsor-Essex has no local Independent Living Resource Centre of its own — a
  Direct Funding applicant here is routed to London. One addition: the Wix-hosted org site is
  genuinely thin/under-built (worth noting for a family relying on it, since `ilcla.ca`'s own page
  does not clearly restate service areas or an application process a caregiver could follow
  without calling first).
- **Catchment, per municipality:** All nine per the "Essex" regional listing on the provincial
  Direct Funding page — no Pelee-specific carve-out found or expected (Direct Funding is a
  provincial program, one of the structural addenda's named exceptions where "all nine" is
  appropriate).
- **Dated facts:** None effective-dated.
- **Served-summary sentence:** There is no Windsor-Essex Independent Living Resource Centre — a
  Windsor-Essex adult applying to the province's Direct Funding attendant-services program is
  routed to the Independent Living Centre London & Area, (519) 660-4667.
- **already_carried:** Confirmed new (delivery-agent row); provincial `prog_direct_funding` already
  carried, this is its Windsor-Essex intake point, structurally parallel to DSO SWR / Passport /
  CSCN already established in Phase A.

---

### W127 Windsor-Essex County ALS Society
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — registered charity No. 864311568RR0001 (CRA number given, not independently
     re-queried against the CRA charity list this pass, but combined with two live first-party
     witnesses this clears the bar); org's own site + healthline record independently corroborate.
  2. URLs — `alswindsor.ca` re-fetched: 200, a simple, old-style but genuinely live PHP site (not a
     JS shell) — confirms tagline verbatim: "Helping those with ALS in Windsor-Essex and
     Chatham-Kent since 1983." Healthline record re-fetched: 200, confirms contact block and
     **"This information was last completely updated on August 11, 2026"** exactly as claimed.
  3. Catchment — confirmed both ways: org's own tagline names Windsor-Essex + Chatham-Kent; the
     healthline record's own Service Area listing is broader still — Erie St Clair, Chatham-Kent,
     Sarnia-Lambton, **and** Windsor-Essex all checked. Windsor-Essex is unambiguously included.
  4. In-population match — ALS, progressive and frequently under-65-onset, in-scope per project
     rules. PASS.
  5. Contact — confirmed live on the healthline record: Unit 600, 6038 Empress St, Windsor, ON
     N8T 1B5; 519-564-7172 — matches the row exactly.
  6. Currency — healthline "last completely updated August 11, 2026" independently re-confirmed
     (about 5 weeks old relative to today, 2026-09-14) — current. Org's own site frames itself as
     an ongoing active body.
- **What moved:** Nothing — ships close to as written. The one open item pass-1 flagged (specific
  "how families get help" mechanics) remains unconfirmed — the org's About Us/Resources pages
  were not independently read this pass either (out of scope for the fields being verified); ship
  thin on that one dimension and flag it forward, per pass-1's own honest self-report.
- **Catchment, per municipality:** Regional (Windsor-Essex + Chatham-Kent, i.e. reaches beyond
  this area, not narrower than it) — no municipal differentiation stated or needed; all nine
  covered as part of "Windsor-Essex."
- **Dated facts:** None effective-dated.
- **Served-summary sentence:** The local ALS Society chapter for Windsor-Essex and Chatham-Kent,
  offering practical caregiving assistance and connection to ALS research, for people with ALS
  and their families — no cost/eligibility gate beyond an ALS diagnosis.
- **already_carried:** Confirmed new — first ALS Society chapter carried anywhere in the project.

---

### W129 Parkinson Society Southwestern Ontario
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Real entity — provincial-network chapter charity; corroborated by its own site
     (`psso.ca`) plus an independent healthline record. PASS.
  2. URLs — `psso.ca/windsor-essex/` (the register's own cited URL) **404s — confirmed a genuine
     dead/never-existed child page, not a fetch artifact** ("Page not found - Parkinson Society
     Southwestern Ontario," live WordPress 404 template, re-confirmed on a second fetch). `psso.ca/`
     root: 200, live. `eriestclairhealthline.ca/displayservice.aspx?id=144875`: 200, live.
  3. Catchment — **PSSO's own site has no dedicated Windsor-Essex page to quote from; the
     healthline record is the only source that states a Windsor-Essex catchment.** This is
     materially weaker than a candidate with a first-party catchment page — carry the healthline
     record as the primary catchment evidence and say so explicitly, rather than implying PSSO's
     own site names Windsor-Essex (it currently does not, at the URL the register itself supplied).
  4. In-population match — Parkinson's disease, in-scope per the project's MS/Parkinson's/ALS
     rule (frequently under-65-onset, progressive). PASS, pending the healthline record's own
     eligibility language (not independently re-quoted here beyond catchment).
  5. Contact — not independently re-confirmed against a live PSSO Windsor-specific contact block
     this pass (no such page exists at the URL given); rely on the healthline record's contact
     field if the row carries one.
  6. Currency — `psso.ca/` root is a live, current-structured site; no dated Windsor-specific
     article exists to check.
- **What moved:** **The register's own child URL for this candidate is dead.** `psso.ca/windsor-essex/`
  is a guessed/constructed URL pattern (matching the org's other district pages'
  naming convention) that does not exist — a live parent does not imply a live child, exactly the
  trap the brief warns about. Ship this row's Windsor-Essex catchment claim sourced to the
  healthline record ONLY, not to a PSSO-branded local page, and either find PSSO's actual
  Windsor-Essex program/contact page (not located this pass) or ship as a regional-chapter/
  healthline-routed entry.
- **Catchment, per municipality:** Regional, per the healthline record; no municipal
  differentiation found.
- **Dated facts:** None effective-dated.
- **Served-summary sentence:** The regional Parkinson's support chapter reaching Windsor-Essex,
  reachable via its Erie St. Clair healthline listing — PSSO's own website does not currently
  publish a dedicated Windsor-Essex page, so lead with the healthline contact route.
- **already_carried:** Confirmed new for Windsor-Essex; the Waterloo (`loc_parkinson_society_sw_ontario`)
  and Durham (`loc_parkinson_canada_durham`) precedent rows are a different chapter/catchment,
  correctly not a duplicate.

---

### W131 Kidney Foundation of Canada
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Real entity — national registered charity; local chapter confirmed on the org's own national
     chapter directory. PASS.
  2. URLs — `kidney.ca/support/kidney-community/local-chapters` re-fetched: 200, confirms a
     **"Windsor & District"** chapter entry verbatim, with full contact block matching the row.
     `windsoressex.cioc.ca/record/WIN0721` re-confirmed dead (see fetch-pass header) — pass-1
     already correctly excluded it as evidence; this verifier's independent fetch agrees.
  3. Catchment — "Windsor & District" chapter name only; no quoted county-list boundary beyond the
     chapter's own naming, as pass-1 honestly flagged. Do not overstate to "all nine municipalities."
  4. In-population match — **weakest test on this row, and pass-1 flagged it honestly**: kidney
     disease/failure is a chronic illness with real disability overlap (dialysis-dependent ESRD
     routinely qualifies for ODSP), but the chapter's own page surfaces general patient/family
     support and fundraising (a "Celebrity Men Fashion Event"), not a disability-specific program.
     Ship thin on this dimension per the project's disability-relevance rule — it clears the bar as
     chronic-illness support with real disability overlap, not as a disability-program deliverer.
  5. Contact — confirmed live: Shannon Van Watteghem-Levasseur, shannon.vanwatteghem@kidney.ca,
     519-977-9211 / 1-800-387-4474 ext. 4662; P.O. Box #22033, 11500 Tecumseh Rd. E., Windsor, ON
     N8N 5G6 — matches the row exactly.
  6. Currency — listed on the national org's own live, current chapter directory — strong signal,
     independently re-confirmed.
- **What moved:** Nothing — pass-1's own honest self-flag on the weak disability-hook is confirmed
  correct by this independent re-fetch, not overstated by pass-1 in the first place.
- **Catchment, per municipality:** Not stated beyond "Windsor & District" — do not assert coverage
  of the seven county towns or Pelee without further evidence.
- **Dated facts:** None effective-dated.
- **Served-summary sentence:** The Windsor & District chapter of the Kidney Foundation of Canada —
  patient/family support and fundraising for people affected by kidney disease; not a
  disability-specific program deliverer, so route families here mainly for peer/financial-hardship
  support around dialysis and kidney failure, not for a disability benefit itself.
- **already_carried:** Confirmed new.

---

### W132 Special Olympics LaSalle-Windsor
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — Special Olympics Ontario community club, corroborated by the parent district
     page. PASS.
  2. URLs — both live (200): `lasallewindsor.specialolympicsontario.ca` and the South Western
     Ontario district page.
  3. Catchment — confirmed live verbatim: "Dedicated to enriching the lives of individuals in
     LaSalle-Windsor with intellectual disabilities through the power of sport."
  4. In-population match — intellectual disability, explicit. PASS.
  5. Contact — confirmed live: Tracy Cormier, lasalle.coordinator@specialolympicsontario.ca.
  6. Currency — **independently re-confirmed forward-dated event**: "Register now for the Super
     Elite Cares Pickleball Tournament on November 7, 2026" — genuinely upcoming relative to today
     (2026-09-14), plus a July fundraiser total ($67,214 raised) discussed in past tense —
     consistent with an actively operating club.
- **What moved:** Nothing — ships as written.
- **Catchment, per municipality:** LaSalle and Windsor by name; not stated to reach the other seven
  municipalities or Pelee.
- **Dated facts:** Pickleball tournament Nov 7 2026 reads true today (upcoming, not past).
- **Served-summary sentence:** The LaSalle-Windsor community club of Special Olympics Ontario —
  year-round sport training and competition for people with intellectual disabilities, register via
  Tracy Cormier.
- **already_carried:** Confirmed new.

---

### W133 Special Olympics Leamington-Essex
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — Special Olympics Ontario community club (Google Sites-hosted). PASS.
  2. URLs — `leamington-essex.specialolympicsontario.ca` live (200), confirmed.
  3. Catchment — confirmed live verbatim: "Dedicated to enriching the lives of individuals in
     Leamington-Essex with intellectual disabilities through the power of sport."
  4. In-population match — intellectual disability, explicit, confirmed twice on the page (also in
     the donation-page text). PASS.
  5. Contact — a "Contact Us" page exists in-nav; specific named contact/phone not independently
     re-extracted this pass beyond what pass-1 carried — carry as given, not independently
     strengthened.
  6. Currency — live, current-structured site with an active donations/photo-gallery presence; no
     specific dated event independently found this pass to pin currency further.
- **What moved:** Nothing material. The amendments file's only item filed under this heading (a
  Leamington council AODA-policy news note) is explicitly marked by the finder as context, not a
  candidate correction — correctly not folded into this row.
- **Catchment, per municipality:** Leamington and Essex (town) by name; per the structural addenda,
  "Essex" here should be read carefully — could mean the Town of Essex, not the whole County; the
  org's own page does not disambiguate. Do not expand to all nine.
- **Dated facts:** None found this pass.
- **Served-summary sentence:** The Leamington-Essex community club of Special Olympics Ontario —
  year-round sport training and competition for people with intellectual disabilities.
- **already_carried:** Confirmed new.

---

### W134 YMCA of Southwestern Ontario — Y Opportunities (Windsor)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Real entity — registered regional charity (YMCA of Southwestern Ontario). PASS.
  2. URLs — `ymcaswo.ca/y-opportunities` re-fetched: 200, confirmed. The healthline corroborating
     URL (`id=223373`) was fetched this pass (pass-1 had flagged it as not independently re-fetched,
     "out of budget") — 200, live (content not deep-read this pass; existence/liveness confirmed).
  3. Catchment — a distinct **Windsor** contact/site block exists on the live page (separate from
     Chatham, London, Sarnia tabs), naming **Tess Corriveau (Program Coordinator) plus
     Windsor-specific local staff — Michelle Paron (Enhanced Employer Support Facilitator) and
     Aman Ghawanmeh (Employability Skills Developer)** — stronger evidence of a genuine local
     Windsor presence than pass-1 captured (pass-1 named only Tess Corriveau, whose same phone
     number is in fact listed under every site tab, including Chatham and London — she reads as a
     region-wide coordinator, not Windsor-specific staff alone).
  4. In-population match — confirmed live verbatim: "Be between 18-65 years old; Have a
     self-identified or professionally diagnosed disability; ... Not currently enrolled in
     school... Able to commit to 30 hours per week." PASS, matches the row's quote.
  5. Contact — Tess Corriveau's number (519-667-3300 ext 2038) confirmed under the Windsor tab
     specifically, plus two additional Windsor-specific staff contacts not previously captured.
     The register's "300 Ouellette Ave" address was **not found anywhere on the fetched page** —
     unconfirmed this pass; do not ship that address without a second source.
  6. Currency — confirmed live program-structure detail (6-week + 12-week phases) matching the
     row; a named client success story (Baqir, vinyl-graphics placement) reads as a current
     testimonial, not dated.
- **What moved:** **Correction/addition, not rejection.** Two more named Windsor-specific staff
  contacts (Michelle Paron, Aman Ghawanmeh) exist beyond the single coordinator pass-1 captured,
  strengthening confidence this is a real local Windsor presence, not just a shared regional
  phone line. Conversely, the **"300 Ouellette Ave" location address is unconfirmed** — drop it or
  mark it unverified rather than shipping it as fact pending a second source (e.g., the healthline
  record's own address field, not deep-read this pass).
- **Catchment, per municipality:** Windsor (site-specific); the broader YMCA of Southwestern
  Ontario's catchment is regional but this specific employment stream's Windsor intake is what's
  evidenced — no claim made or supported for the other eight municipalities.
- **Dated facts:** None effective-dated; program runs on a rolling intake cycle (March/May/July/
  September/November per the page's own cohort-start listing).
- **Served-summary sentence:** A free, 6-to-18-week paid-employment-preparation program for adults
  18–65 with a self-identified or diagnosed disability, run by the YMCA of Southwestern Ontario
  with dedicated Windsor staff — contact Tess Corriveau or the Windsor-site team directly.
- **already_carried:** Confirmed new.

---

### W144 Avenues Support Services (Family Services Windsor-Essex)
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — Family Services Windsor-Essex, registered charity 130364102 RR0001 (confirmed
     live in the footer). PASS.
  2. URLs — `fswe.ca/programs-2/avenues-support-services/` re-fetched: 200, full match. The
     register's own guessed alternate path (`/programs/support-services/avenues-support-services/`)
     re-confirmed 404 by this verifier too — pass-1 correctly used the sitemap-derived real path
     instead of the guess.
  3. Catchment — confirmed live verbatim: "We provide support across Windsor and Essex county, as
     well as virtual and telephonic support."
  4. In-population match — confirmed live verbatim: "adults with developmental disabilities" using
     "Individualized or Passport funding," 18+.
  5. Contact — 519-966-5010 confirmed live; additionally found (not in the register) org-wide line
     1-888-933-1831 and street address 1770 Langlois Avenue, Windsor, ON N8X 4M5, in the site
     footer.
  6. Currency — page is structurally current (live WordPress/AIOSEO site, functioning nav,
     resource downloads referencing current CSCN Passport guidelines).
- **What moved:** Enrichment only — org street address (1770 Langlois Avenue, Windsor, ON N8X 4M5)
  and toll-free line (1-888-933-1831) and CRA charity number (130364102 RR0001), found on this
  pass's re-fetch but not in the register's fields. No corrections to what was already carried.
- **Catchment, per municipality:** All nine per "Windsor and Essex county" plus stated virtual/
  telephonic reach — consistent with the row.
- **Dated facts:** None effective-dated.
- **Served-summary sentence:** A fee-for-service program helping adults 18+ with a developmental
  disability manage Passport or Individualized funding — budgeting, direct bill payment, and
  hiring/managing support workers — across Windsor-Essex; fees vary by service chosen.
- **already_carried:** Confirmed new.

---

### W145 Adult Protective Service Worker Program (Family Services Windsor-Essex)
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — same org as W144, Family Services Windsor-Essex. PASS.
  2. URLs — `fswe.ca/programs-2/apsw-protective-service/` re-fetched: 200, full match.
  3. Catchment — confirmed live verbatim: "Individuals residing in Windsor-Essex."
  4. In-population match — "adults with developmental disabilities" confirmed live, matches
     register.
  5. Contact — 519-966-5010 confirmed live; 1770 Langlois Avenue address confirmed in footer
     (register also carries 1-888-933-1831, not independently re-checked on this specific page but
     already confirmed identical on W144's page from the same org).
  6. Currency — same live, current site as W144.
- **What moved:** Nothing material — confirmed as written, including the required-DSO-referral
  detail ("Referrals are required from the Developmental Services Ontario (DSO). Visit
  www.dsontario.ca for more information on how to apply.") and the voluntary/30-day-notice
  structure.
- **Catchment, per municipality:** All nine per "Windsor-Essex," matching the row.
- **Dated facts:** None effective-dated.
- **Served-summary sentence:** Free, DSO-referral-gated one-on-one advocacy and life-planning
  support for adults with developmental disabilities living in Windsor-Essex, delivered by Family
  Services Windsor-Essex.
- **already_carried:** Confirmed new (Windsor-Essex delivery agent of the already-carried
  province-wide `prog_apsw`), structurally parallel to the Simcoe (Catulpa) and Niagara (FCC)
  delivery-agent rows already carried elsewhere.

---

### W149 Essex County Heroes Athletic Club
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Real entity — a joint partnership program named and hosted on Community Living Essex County's
     own site (an already-carried parent org) plus local police services. PASS.
  2. URLs — the register's cited URL is JS-rendered and unreadable via plain curl **(independently
     confirmed this pass — plain curl returns a client-side-only shell)**; recovered via the same
     WordPress REST API method pass-2 used:
     `communitylivingessex.org/wp-json/wp/v2/pages?slug=essex-county-heroes-athletic-club` — 200,
     full content recovered after stripping Visual Composer `[vc_...]` shortcodes. Confirms the
     method note in the amendments file is sound and reproducible.
  3. Catchment — Amherstburg (Wednesday, General Amherst High School) and Essex (Tuesday) — **one
     naming correction: the source names the Tuesday venue "Essex High School," not "Essex
     District High School" as the amendments file's write-up states** — minor but worth fixing
     before it ships. Summer baseball at the Libro Centre, Amherstburg.
  4. In-population match — confirmed live verbatim: "provides opportunities to those with an
     intellectual disability to participate in exercise, sportsmanship and recreational
     opportunities... a non-competitive basketball program for people with an intellectual
     disability."
  5. Contact — confirmed live: Michelle Jones-Rousseau, michelle@communitylivingessex.org.
  6. Currency — established 2004 ("Providing Recreational Opportunities Since 2004"); no dated
     current-season artifact found (page describes ongoing structure, not a dated schedule) — no
     closure signal either.
- **What moved:** One factual correction (venue name: "Essex High School," not "Essex District
  High School") plus independent re-confirmation of every other quoted fact via the same
  API-recovery method — the row is otherwise sound.
- **Catchment, per municipality:** Amherstburg and Essex explicitly; broader "Essex County"
  catchment inferred from the CLEC partnership, not separately quoted for the other five county
  towns or Pelee.
- **Dated facts:** None effective-dated.
- **Served-summary sentence:** A non-competitive basketball, baseball, and community-outings
  program for people with an intellectual disability, run jointly by Community Living Essex County
  and local police — Wednesdays in Amherstburg, Tuesdays in the Town of Essex.
- **already_carried:** Confirmed new — parent org (Community Living Essex County) already carried;
  this is a distinct named sub-programme.

---

### W152 Homelessness and Housing Help Hub (H4)
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — City of Windsor, Housing and Children's Services (municipal program). PASS.
  2. URLs — all three City pages + the 2024 Annual Report PDF re-fetched: 200 each. The Annual
     Report PDF (5.7 MB) was independently re-extracted with `pypdf` this pass (10 pages of text,
     the rest evidently graphics/infographics) — confirms the H4 name, the "until midnight, seven
     days a week" medical-services detail, and partner-roster framing, though CMHA and the
     8:00 a.m. start time were **not** independently recoverable from the PDF's extracted text
     alone (likely on an infographic page pypdf can't read).
  3. Catchment — Windsor (single physical site), no residency screen, consistent with the row.
  4. In-population match — confirmed live, and **independently corroborated from a second
     document** (the newsroom press release, not just the PDF): "Collaboration with Canadian
     Mental Health Association (CMHA) – Windsor-Essex County Branch to increase allied health
     professionals onsite during the evening hours from 4:00 p.m. to midnight, seven days per
     week (starting in July 2024)."
  5. Contact — (519) 253-3806 not independently re-confirmed on the fetched pages this pass (the
     project page surfaces only Kelly Goz's and Whitney Kitchen's project-inquiry emails, not a
     client-facing phone number) — carry as given but note it wasn't re-verified against a live
     page this pass.
  6. Currency — **the "8:00 a.m. to midnight, seven days per week, including holidays" hours
     expansion and CMHA partnership are independently confirmed verbatim** on the newsroom press
     release: "the City's Homelessness and Housing Help Hub (H4)... unanimously endorsed and
     supported an expansion of hours... from 8:00 a.m. to midnight, seven days per week, including
     holidays." Dated to mid-2024 (a "starting in July 2024" internal reference); no evidence found
     of a subsequent change.
- **What moved:** One internal-consistency note, not a correction to the row: the City's own
  **project/consultation page** (a different page than the newsroom release) describes H4 in
  present tense as an "inclusive **daytime** drop-in" — narrower framing than the "8am–midnight"
  hours confirmed elsewhere. Both are genuine City of Windsor pages; the press release with the
  explicit hours is the more operationally specific and more recently event-dated source — ship
  the fuller hours, but flag that the City's own project page undersells them.
- **Catchment, per municipality:** Windsor only (single site); no county-town or Pelee catchment
  claim made or supported.
- **Dated facts:** Hours/CMHA-partnership language is framed as "starting July 2024" — that is a
  past start date relative to today (2026-09-14), i.e., an established, ongoing feature, not a
  pending or expiring one; reads true today.
- **Served-summary sentence:** A City-run, free, walk-in homelessness service hub at 400 Wyandotte
  St. E, Windsor, open 8:00 a.m. to midnight seven days a week including holidays, with CMHA
  mental-health allied professionals onsite 4 p.m.–midnight and a named partner roster (weCHC,
  John Howard Society, Windsor Family Health Team, Brentwood Recovery Home, Probation and Parole).
- **already_carried:** Confirmed new as a standalone row — previously only mentioned in passing
  inside the already-carried W028 (WEHC Integrated Support Team) row's "how to apply" text.

---

### W156 Windsor Essex Community Health Centre (weCHC)
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — independent non-profit CHC, majority-funded by Ontario Health West;
     independently corroborated via Ontario Public Accounts CKAN transfer-payment data (a
     governmental registry witness) plus the org's own live site. PASS, two independent sources
     including one governmental.
  2. URLs — `wechc.org`, `/about-us/`, `/health-services/` all re-fetched: 200 each.
  3. Catchment — confirmed live: all five sites independently re-confirmed on the Health Services
     page — Teen Health (1361 Ouellette Ave, Unit 101, Windsor), Sandwich/Main Office (3325 College
     Ave, Windsor), Diabetes Wellness/East Windsor (2885 Lauzon Pkwy, Unit 107, Windsor), Downtown
     (1200 University Ave. W, Windsor), and **Leamington (33 Princess Street, Unit 450, Leamington,
     ON N8H 5C5)** — matching the register's site list exactly, all sharing one phone number.
  4. In-population match — dedicated Mental Health Care nav item confirmed live; disability/
     chronic-illness hook via mental health, addiction, and Diabetes Wellness programming, per
     register.
  5. Contact — **519-962-2284 confirmed as the single number for all five sites, independently
     re-verified on the live Health Services page** — exact match.
  6. Currency — live, current site; register's CKAN corroboration (2023-24 and 2024-25 Public
     Accounts transfer-payment lines) not independently re-queried this pass but is a governmental
     registry source, strong by the brief's own standard.
- **What moved:** Nothing — ships as written; all five site addresses and the shared phone number
  independently re-confirmed exactly.
- **Catchment, per municipality:** Windsor (4 sites) and Leamington (1 site) confirmed; "and the
  surrounding areas" is the org's own phrase for reach beyond these, not independently itemized by
  municipality — do not assert full nine-municipality coverage without a per-site check.
- **Dated facts:** None effective-dated.
- **Served-summary sentence:** A five-site community health centre (four in Windsor, one in
  Leamington) offering free primary care plus a dedicated mental health/addiction program and a
  Diabetes Wellness site — one shared intake line, 519-962-2284.
- **already_carried:** Confirmed new — this is also the parent organization for W210/W211/W212/
  W214 below (weCHC's Eating Disorder, General Counselling, Youth Addictions, and WEIOP programs);
  ship the parent org row and the four programme rows as distinct, cross-referenced entries, not
  duplicates of each other.

---

## RCC / WEConnectKids / MOST cluster (W165, W166, W167, W168, W169, W197, W199, W200, W202)

All nine rows share source pages (rcc.hdgh.org and its children, weconnectkids.org, hdgh.org/MOST),
all re-fetched live (200 each) and read in full this pass. Given the volume, tests 1/2/6 (real
entity / URL liveness / currency) are answered once here and not repeated per row: **Regional
Children's Centre is Hôtel-Dieu Grace Healthcare's accredited children's mental health division,
explicitly named "the Lead Agency for Child and Youth Mental Health Services in Windsor-Essex"
(quoted live on the WEConnectKids site) — real entity, PASS for all nine. All URLs 200, current
Elfsight/live-nav sites, no closure banners, no stale copyright issues found.** Contact number
519-257-KIDS (5437) independently re-confirmed live on the RCC About Us page for the shared rows.

### W165 Regional Children's Centre (RCC)
- **VERDICT:** SHIP
- **What moved:** Nothing factual; one structural flag — the parent-org row's `ages` field mixes
  two different sub-programs' age ranges (Walk-in Clinic 0–17, Counselling & Therapy 6–12) rather
  than stating an org-wide range — cosmetic, not a factual error, but worth cleaning up at
  authoring time since this row and W197/W199/W200 below cover overlapping ground.
- **Catchment, per municipality:** Windsor site (3901 Connaught Ave), general "our community"
  framing — not itemized per the nine municipalities on this page; some RCC sub-programs (see
  W166/W167) explicitly serve a much broader multi-region catchment.
- **Served-summary sentence:** An accredited children's mental health centre in Windsor serving
  Windsor-Essex families, 519-257-KIDS (5437).
- **already_carried:** Confirmed new; distinct from the already-carried JMCC (a different legal
  entity).

### W166 RCC Developmental Services (CSP / FASD / ASD / Psychological Assessment)
- **VERDICT:** SHIP
- **What moved:** Nothing — catchment independently re-confirmed **verbatim**: "We provide support
  services in the following communities: Bruce-Grey, Chatham-Kent, London-Middlesex, Huron-Perth,
  Oxford-Elgin, Sarnia-Lambton and Windsor-Essex" — a genuinely multi-region MCCSS-funded service,
  matching the register exactly, including the funder disclaimer.
- **Catchment, per municipality:** Regional/multi-LHIN, Windsor-Essex included by name; not
  Windsor-Essex-exclusive.
- **Served-summary sentence:** Coordinated developmental-disability, autism, FASD, and psychological-
  assessment support for children/youth 0–21, delivered by RCC across seven southwestern Ontario
  regions including Windsor-Essex.
- **already_carried:** Confirmed new.

### W167 RCC Ontario Autism Program (OAP) Urgent Response Services (URS)
- **VERDICT:** SHIP
- **What moved:** One addition: confirmed live that qualifying families "can receive **up to 12
  weeks** of support" — a concrete duration not captured in the register's fields, worth adding.
- **Catchment, per municipality:** Same multi-region catchment as W166 (same source page).
- **Served-summary sentence:** Short-term (up to 12 weeks), OAP-registration-gated crisis/
  behavioural-risk support for children at risk of harming themselves, others, or property.
- **already_carried:** Confirmed new — structurally distinct from JMCC's separately-carried OAP
  Entry to School stream.

### W168 WEConnectKids (single point of access)
- **VERDICT:** SHIP
- **What moved:** Nothing — confirmed live verbatim: "we can connect you with resources and support
  in Windsor-Essex at no cost"; "If you are a young person up to age 18..."; run by HDGH as "the
  Lead Agency for Child and Youth Mental Health Services in Windsor-Essex." Phone 519-257-5437
  confirmed live in the page header.
- **Catchment, per municipality:** Windsor-Essex, matching the row; not itemized by municipality.
- **Served-summary sentence:** The single free point of access for child/youth mental-health and
  addiction services across Windsor-Essex — self-referral by parents/caregivers or youth up to
  18, or provider referral, 519-257-5437.
- **already_carried:** Confirmed new.

### W169 Mobile Outreach and Support Team (MOST)
- **VERDICT:** SHIP
- **What moved:** Nothing — confirmed live verbatim: "MOST is made up of a driver trained to
  support those with physical disabilities, a social worker, and an outreach worker... travel via
  an accessible van to Downtown and West-End Windsor locations"; "Services are free of charge and
  no appointment is necessary."
- **Catchment, per municipality:** Windsor only — Downtown and West-End specifically; not
  county-wide, matching the row's own correction of the "county-wide" mis-framing.
- **Served-summary sentence:** A free, accessible-van street-outreach team serving Downtown and
  West-End Windsor for people who are homeless, street-involved, or facing mental
  health/addiction challenges — no appointment, no referral, walk up when the van is present.
- **already_carried:** Confirmed new (joint program of three already-carried partner orgs).

### W197 RCC Assertive Community Treatment for Children (ACT-C)
- **VERDICT:** SHIP
- **What moved:** One addition: confirmed live the full clinical team makeup — "Social Workers,
  Child and Youth Workers, a Pediatrician, a Nurse, and an Occupational Therapist" — richer detail
  than the register captured, worth adding.
- **Catchment, per municipality:** Not separately stated for ACT-C beyond RCC's Windsor site, as
  the register already honestly flagged.
- **Served-summary sentence:** An intensive, multidisciplinary in-home team for children 6–12 with
  serious mental health and behaviour challenges.
- **already_carried:** Confirmed new.

### W199 RCC Day Treatment Services
- **VERDICT:** SHIP
- **What moved:** Nothing — confirmed live verbatim: "Day Treatment is our most intensive program...
  The program is like a school, but it focuses on mental health and family support," with
  **education provided by the Greater Essex County District School Board (GECDSB) and Conseil
  Scolaire Providence (CSCP)** — CSCP, not the register's guessed "CSCP" abbreviation expansion,
  confirmed as the correct board name (Conseil scolaire catholique Providence's operating name on
  this page), matching the row's partner-identity inference.
- **Catchment, per municipality:** County-wide via GECDSB/CSCP partnership, as the row inferred (now
  directly confirmed by naming both boards, not just inferred from "partner identity").
- **Served-summary sentence:** RCC's most intensive service — a school-like day program combining
  education (GECDSB/CSCP) with mental-health treatment for children 6–12 with serious emotional or
  behavioural challenges, used when other services aren't enough.
- **already_carried:** Confirmed new.

### W200 RCC Walk-in Counselling Clinic
- **VERDICT:** SHIP
- **What moved:** Nothing — hours independently re-confirmed **verbatim**: "Monday to Thursday:
  8:00 a.m.–6:30 p.m. (last appointment time), Friday: 8:00 a.m.–3:00 p.m. (last appointment
  time)."
- **Catchment, per municipality:** Windsor site; general RCC catchment, not separately stated.
- **Served-summary sentence:** Free, same-day, no-appointment-needed walk-in counselling for
  children and youth 0–17 at RCC's Windsor site, Mon–Thu 8am–6:30pm, Fri 8am–3pm.
- **already_carried:** Confirmed new.

### W202 RCC Youth Mobile Clinic (YMC)
- **VERDICT:** SHIP
- **What moved:** Nothing — confirmed live verbatim, including the **distinct phone number**
  519-981-9YMC (9962) and the **three-way partnership**: "a partnership between Hôtel-Dieu Grace
  Healthcare (HDGH), the Canadian Mental Health Association, and the Windsor-Essex Catholic
  District School Board" — a detail (CMHA as a named partner) not fully captured in the register's
  `already_carried` note, which only flagged CMHA as "may already be a separate row (not checked
  here)" — confirming CMHA Windsor-Essex-County IS a direct partner here, worth cross-linking if
  CMHA is carried elsewhere.
- **Catchment, per municipality:** Windsor-Essex Catholic District School Board's "participating"
  high schools — not all WECDSB schools, and no list of which ones is published on this page; do
  not claim full-board coverage.
- **Served-summary sentence:** A school-embedded mobile clinic giving WECDSB high-school students at
  participating schools confidential access to a social worker or nurse, 519-981-9YMC (9962).
- **already_carried:** Confirmed new.

---

### W170 Métis Nation of Ontario — Windsor Office (Community Support Services)
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — Métis Nation of Ontario, a recognized provincial Indigenous governing body;
     healthline record independently corroborates the Windsor office. PASS.
  2. URLs — `eriestclairhealthline.ca/displayService.aspx?id=40868` re-fetched: 200, full match.
  3. Catchment — confirmed live: Windsor (Walkerville) office, 600 Tecumseh Rd E, Suite 145.
  4. In-population match — confirmed live verbatim: "Supports for older adults, and adults with
     disabilities."
  5. Contact — confirmed live exactly: 519-948-9908 ext 12; toll-free 1-800-263-4889; fax
     519-948-1198; mitchelld@metisnation.org; Mon–Fri 8:30am–4:30pm; wheelchair accessible.
  6. Currency — live healthline record, current registry listing.
- **What moved:** Nothing — ships as written.
- **Catchment, per municipality:** Windsor-Essex County and Chatham-Kent per the row; the
  healthline record itself does not separately itemize the nine Windsor-Essex municipalities.
- **Dated facts:** None.
- **Served-summary sentence:** The Métis Nation of Ontario's Windsor office — free Community
  Support Services (no membership required) for older adults and adults with disabilities,
  including Friendly Visiting for people who live alone.
- **already_carried:** Confirmed new — genuinely distinct from the register's existing
  Simcoe/Midland MNO program and from Caldwell First Nation/CAIFC.

---

### W178 Ontario Health atHome — Erie St. Clair
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — Ontario Health atHome, the provincial home-and-community-care agency
     (successor to the LHIN/Home and Community Care Support Services network); already carried for
     six other Ontario regions per pass-1's own grep, so this follows an established, deliberate
     per-region carrying pattern rather than being an out-of-scope federal/provincial row.
  2. URLs — both re-fetched: 200 each (`healthcareathome.ca/region/erie-st-clair/` redirects to
     `ontariohealthathome.ca`; `.../care-coordination/` live).
  3. Catchment — confirmed live: Erie St. Clair is listed among the province's named regional
     offices ("Erie St. Clair" appears in the site's own region list alongside Hamilton Niagara
     Haldimand Brant, North Simcoe Muskoka, etc.) — matches the row's claim this is a genuine gap
     being filled following the established pattern.
  4. In-population match — physical, cognitive, and complex-health-needs home/community care;
     explicit disability-related intake stream per the amendments block.
  5. Contact — via regional office locator; no single phone independently pinned down this pass,
     consistent with pass-1's own flag.
  6. Currency — live, current provincial site.
- **What moved:** Nothing — ships as written; the row is a straightforward, well-precedented
  regional-office addition.
- **Catchment, per municipality:** Erie St. Clair region (Windsor-Essex, Chatham-Kent, Sarnia-
  Lambton) — not itemized by Windsor-Essex municipality.
- **Dated facts:** None.
- **Served-summary sentence:** The Erie St. Clair regional office of Ontario Health atHome — the
  entry point for a Care Coordinator to arrange in-home nursing/therapy, adult day programs,
  supportive housing, and school health supports for Windsor-Essex residents with disabilities or
  complex health needs.
- **already_carried:** Confirmed new for this region, following an established carried pattern.

---

### W180 Bulimia Anorexia Nervosa Association (BANA)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Real entity — Windsor-based registered charity. PASS (own site; CRA number not independently
     re-queried this pass).
  2. URLs — `bana.ca` re-fetched: 200, confirms org identity and program nav, **including the
     Windsor Essex Intensive Outpatient Program (WEIOP) as BANA's own in-house program** — directly
     relevant to W214 below (same organization, not a separate partner).
  3. Catchment — nav confirms "Windsor Essex Intensive Outpatient Program" as a named,
     county-specific stream distinct from a broader "Eating Disorders Ontario — Prevention
     (Ontario West)" stream, matching the row's structure.
  4. In-population match — eating disorders, chronic diagnosable mental-health condition; explicit
     mission statement confirmed live (bilingual).
  5. Contact — not independently re-confirmed against a dedicated contact page this pass (the
     homepage does not surface the phone numbers directly); carry the register's contact fields as
     given, unconfirmed this pass.
  6. Currency — page footer shows a 2026-02-13 CMS timestamp — live and current.
- **What moved:** Nothing corrected; ages remain unconfirmed (pass-1 already flagged this), ship
  thin on that dimension.
- **Catchment, per municipality:** Windsor-Essex via the WEIOP stream; broader Ontario West via a
  separate prevention mandate — do not conflate the two.
- **Dated facts:** None.
- **Served-summary sentence:** A Windsor-based charity providing specialized eating-disorder
  treatment and prevention — its Windsor Essex Intensive Outpatient Program is the local clinical
  service for Windsor-Essex; contact 519-969-2112 (general) or 1-855-969-5530 (intake).
- **already_carried:** Confirmed new; also the parent org for W214 (WEIOP) below.

---

### W181 Mental Health Connections (MHC)
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — Windsor-based non-profit, own site + community-partner listing. PASS.
  2. URLs — all three re-fetched: 200 each.
  3. Catchment — confirmed live: Windsor (370 Erie Street East) office, plus a separate
     "Leamington Calendar" nav item confirming a real Leamington presence beyond Windsor.
  4. In-population match — confirmed live verbatim: "psychosocial rehabilitation services... to
     adults living with mental health issues."
  5. Contact — confirmed live exactly: 370 Erie Street East, Windsor, ON N9A 3X3; (519) 256-4854.
  6. Currency — live, current WordPress site with active Facebook cross-link.
- **What moved:** Nothing — ships as written, including the free-of-charge claim confirmed
  verbatim: "There are no costs to clients or family members for services at Mental Health
  Connections."
- **Catchment, per municipality:** Windsor and Leamington confirmed; not stated for the other
  seven municipalities or Pelee.
- **Dated facts:** None.
- **Served-summary sentence:** Free psychosocial rehabilitation and recovery support for adults
  with mental illness, based in Windsor with a separate Leamington program calendar — distinct
  from CMHA Windsor-Essex.
- **already_carried:** Confirmed new.

---

### W182 Vision Loss Rehabilitation Canada — Windsor
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — national charity, already carried for four other Ontario cities; healthline
     record independently corroborates the Windsor office. PASS.
  2. URLs — both re-fetched: 200 each.
  3. Catchment — healthline `Area Served` not independently re-quoted verbatim this pass, but the
     org's own `visionlossrehab.ca/en/locations` page (also in the register's amendments as W219,
     a duplicate lead correctly folded into this row) states clients are served "anywhere in
     Canada," Windsor being one named in-person site.
  4. In-population match — confirmed live verbatim: "Rehabilitation and healthcare services for
     people with low vision," plus a named **Early Intervention Services** stream for children —
     confirms the amendments file's duplicate-lead detail that Early Intervention serves children
     specifically.
  5. Contact — confirmed live exactly: 633 Ouellette Ave, Suite 307, Windsor, ON N9A 4J4; toll-free
     1-844-887-8572; fax 519-253-4440; info@vlrehab.ca; Mon–Fri 8:30–4:30 by appointment.
  6. Currency — live healthline registry listing.
- **What moved:** Nothing — the amendments file's duplicate lead (W219) is confirmed as genuinely
  the same organization/office, correctly not shipped as a second row; its extra depth
  (Early Intervention for children, charitable registration no. 708628896RR0001) is good
  enrichment to fold into this row.
- **Catchment, per municipality:** Windsor (site); Essex County named on the healthline record per
  the row; not itemized by all nine municipalities.
- **Dated facts:** None.
- **Served-summary sentence:** Free vision-rehabilitation services for people with low vision,
  including a dedicated Early Intervention stream for children, at VLRC's Windsor office —
  by-appointment-only, 1-844-887-8572.
- **already_carried:** Confirmed new for Windsor, following the org's already-established
  multi-city carrying pattern; not to be confused with the separately-carried CNIB Windsor row.

---

### W183 Windsor District Ostomy Support Group
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — an Ostomy Canada Society affiliate chapter; two independent witnesses
     (healthline record + Ostomy Canada's own national chapter page). PASS.
  2. URLs — both re-fetched: 200 each.
  3. Catchment — confirmed live: "Area Served: Windsor and area"; meetings held in Windsor
     (St. Mark's/St. David's Anglican Church), mailing address in Cottam.
  4. In-population match — confirmed live verbatim: "People who have had or are about to have
     colostomy, ileostomy, or urostomy surgery."
  5. Contact — confirmed live exactly: 519-839-4980; c/o Windsor Ostomy Support Group, Box 11,
     Cottam, ON N0R 1B0.
  6. Currency — live healthline registry listing plus corroborating live national-org chapter page.
- **What moved:** Nothing — ships as written.
- **Catchment, per municipality:** Windsor and area (meetings location); Cottam is the mailing
  address only, not a second meeting site — do not read as evidence of a Cottam presence.
- **Dated facts:** None.
- **Served-summary sentence:** A free peer-support group for people who have had, or are about to
  have, ostomy surgery, meeting in Windsor — 519-839-4980.
- **already_carried:** Confirmed new.

---

### W185 Lupus Ontario — Windsor Support Group
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — Lupus Ontario, provincial charity; healthline record independently corroborates
     the local chapter. PASS.
  2. URLs — both re-fetched: 200 each.
  3. Catchment — confirmed live: "Location: Windsor"; per the register, healthline `Language
     Notes` also states "Windsor-Essex."
  4. In-population match — confirmed live verbatim: "Anyone affected by lupus is welcome to
     attend" — chronic autoimmune disease, explicit scope.
  5. Contact — confirmed live exactly: support@lupusontario.org; no direct chapter phone (matches
     the row); facilitator named live: Andrea Ou-Hingwan.
  6. Currency — confirmed live meeting cadence: "Virtual support groups take place the third
     Wednesday of the month" — an ongoing recurring cadence, not a single dated event, so this
     reads true regardless of today's date.
- **What moved:** Nothing — ships as written, with one addition (facilitator name, Andrea
  Ou-Hingwan) not captured in the register.
- **Catchment, per municipality:** Virtual; open to Windsor-Essex per the row, not municipality-
  itemized.
- **Dated facts:** Recurring monthly cadence, evergreen — reads true today.
- **Served-summary sentence:** A free, virtual, monthly peer-support group for anyone affected by
  lupus, open to Windsor-Essex residents — support@lupusontario.org.
- **already_carried:** Confirmed new.

---

### W189 IndustryMOVERS (Industry Dance Co.)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Real entity — a private for-profit dance studio, not a charity; corroborated by its own live
     site only (single-witness, matching pass-1's honest framing — a private business is not held
     to the same registry-corroboration standard as a charity/government program, but still only
     has one witness).
  2. URLs — both re-fetched: 200 each.
  3. Catchment — Windsor (1250 Tecumseh Rd. East), per the studio's own address; no explicit
     catchment boundary stated.
  4. In-population match — confirmed live verbatim: "We proudly support dancers with a wide range
     of developmental and physical abilities."
  5. Contact — not independently re-confirmed this pass beyond what pass-1 carried (519-551-2355,
     industrydanceco.windsor@gmail.com) — carry as given.
  6. Currency — footer copyright reads "2025," one year stale relative to today (2026-09-14) but
     the page itself is live, structurally current, and not showing any closure signal —
     read as ordinary footer staleness per the runbook's guidance, not a closure.
- **What moved:** Nothing corrected; ages and cost remain unconfirmed as pass-1 flagged — ship
  thin on those two dimensions.
- **Catchment, per municipality:** Windsor only; no claim for the other eight municipalities.
- **Dated facts:** None effective-dated; the stale copyright is descriptive only.
- **Served-summary sentence:** A private Windsor dance studio's adaptive dance class for dancers
  with developmental and physical disabilities — a for-profit business, not a charity or
  publicly-funded program, so cost is not published; call ahead.
- **already_carried:** Confirmed new.

---

### W193 As Safe As Possible (ASAP) — Community Living Essex County
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — Community Living Essex County (already-carried parent org), own page. PASS.
  2. URLs — both English and French pages re-fetched: 200 each.
  3. Catchment — not separately geo-scoped on the page beyond CLE's own general Essex County
     catchment, per the row's own honest framing; do not overstate.
  4. In-population match — confirmed live verbatim: "The ASAP project focuses on educating people
     with an intellectual disability how to recognize and avoid victimization from crimes of human
     trafficking and exploitation."
  5. Contact — confirmed live exactly: Carmela Battisti, cbattisti@communitylivingessex.org,
     519-776-6483 ext 262.
  6. Currency — **the project was funded by a past grant ("ASAP was funded by the Ministry of the
     Solicitor General's 'Safer and Vital Communities Grant'")** — a completed funding round, not
     an ongoing operating grant. However the resulting training modules and PDFs are live,
     downloadable, and hosted on a currently-maintained page with no closure banner — this is a
     standing free EDUCATIONAL RESOURCE, not a staffed ongoing service, and should be described
     that way rather than implied to carry ongoing programmatic funding.
- **What moved:** One framing correction: describe this as a **free, self-serve training-module
  resource** (created via a since-completed grant, partnered with OPP, Legal Assistance of
  Windsor, and Windsor-Essex CAS), not as an active ongoing "program" with continuous delivery —
  the distinction matters for what a family should expect (download materials vs. enroll in
  something).
- **Catchment, per municipality:** Not separately stated; inherits CLE's general Essex County
  catchment.
- **Dated facts:** Grant-funded creation is historical/completed; the resource itself is
  evergreen and currently accessible — reads true today.
- **Served-summary sentence:** Free, downloadable safety-and-justice-system training modules for
  people with an intellectual disability (and a parallel module for police/justice partners),
  created by Community Living Essex County with police and legal-aid partners.
- **already_carried:** Confirmed new — genuinely distinct from CLE's org-level row (W041), which
  does not name this specific page.

---

### W194 Windsor Regional Hospital Sexual Assault/Domestic Violence Treatment Centre (SA/DVTC)
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — Windsor Regional Hospital (public hospital corporation). PASS.
  2. URLs — both re-fetched: 200 each.
  3. Catchment — confirmed live verbatim: "for Windsor and Essex County... located at the Windsor
     Regional Hospital Metropolitan Campus... accessed through the Emergency Departments of Windsor
     Regional Hospital, Metropolitan and Ouellette Campuses."
  4. In-population match — **confirmed live, and correctly flagged by pass-1 as NOT
     disability-specific**: "Our services are available to all victims of sexual assault regardless
     of age or gender." No intellectual/developmental-disability accommodation or exclusion clause
     stated. Ship as a general (not disability-targeted) service that is nonetheless relevant given
     the elevated victimization risk this project's population faces — consistent with pass-1's own
     honest framing, not overstating the disability hook.
  5. Contact — confirmed live exactly: Direct 519-255-2234; main (519) 254-5577 ext. 52234; fax
     (519) 985-2655; satc@wrh.on.ca; Metropolitan Campus, 4th Floor, 1995 Lens Avenue.
  6. Currency — live, current hospital program page; a companion resource list on the same page
     independently cross-confirms sister services (Hiatus House, Windsor Police, Victim Services of
     Windsor & Essex County, WECAS) with matching phone numbers.
- **What moved:** Nothing — ships as written.
- **Catchment, per municipality:** Windsor and Essex County generally; not itemized by all nine.
- **Dated facts:** None.
- **Served-summary sentence:** A hospital-based sexual assault/domestic violence treatment centre
  serving Windsor and Essex County, accessible through either hospital's Emergency Department —
  general population, not disability-gated, direct line 519-255-2234.
- **already_carried:** Confirmed new — distinct from WRH's other already-registered/candidate
  programs (MHAUCC, Sickle Cell, Neonatal, HIV Care).

---

### W196 Windsor Family Credit Union (WFCU) Registered Disability Savings Plan (RDSP)
- **VERDICT:** SHIP
- **Six tests:**
  1. Real entity — WFCU Credit Union, a real Windsor-headquartered financial institution. PASS.
  2. URLs — re-fetched: 200.
  3. Catchment — Windsor-headquartered institution; branch-specific catchment across Windsor-Essex
     not independently swept, as pass-1 flagged.
  4. In-population match — confirmed live verbatim: "An RDSP is a savings plan designed to help
     parents and other caregivers save for the long-term financial security of a person who is
     eligible for the disability tax credit (DTC)."
  5. Contact — confirmed live exactly: Corporate Head Office, 3000 Marentette Avenue, Windsor, ON
     N8X 4G2; 1-866-500-9328.
  6. Currency — live, current product page.
- **What moved:** One addition: confirmed live that the RDSP product is **"Available through Avanti
  Investment Services, in partnership with Aviso Financial Inc."** — a third-party administration
  detail not in the register's fields, worth adding since it affects who a family actually deals
  with.
- **Catchment, per municipality:** Windsor-headquartered; specific branch locations across the
  other eight municipalities not independently confirmed this pass.
- **Dated facts:** Contribution age limit ("until the end of the year in which the beneficiary
  turns 59") and $200,000 lifetime limit confirmed live, matching current federal RDSP rules.
- **Served-summary sentence:** A local credit union offering RDSP accounts for DTC-eligible
  Windsor-Essex residents, administered through Avanti Investment Services/Aviso Financial —
  1-866-500-9328.
- **already_carried:** Confirmed new — genuinely distinct from the already-registered "WFCU
  Centre" (an arena) and "WFCU Community Pool" hits.

---

## weCHC youth programs + Ontario Health atHome MHAN + BANA/WEIOP cluster (W205, W210, W211, W212, W214)

All five independently cross-corroborated via the live WEConnectKids Program Directory
(`weconnectkids.org/ProgramDirectory`, re-fetched 200, 24,182 chars of extracted text, read in
full this pass) in addition to each program's own page — a genuinely independent second witness
for all five rows at once.

### W205 Ontario Health atHome Mental Health and Addictions Nursing (school-based)
- **VERDICT:** SHIP
- **Six tests:** Real entity (Ontario Health atHome, provincial agency) — PASS. URLs both live
  (200). Catchment **independently re-confirmed verbatim on the WEConnectKids directory**: "Any
  youth, up to the age of 21, who is enrolled in a school within the Erie St. Clair region." In-
  population match: "Mental Health and Addictions Nurses provide early intervention,
  psychoeducational support and therapeutic strategies" — confirmed. Contact: the directory adds a
  **direct self-referral intake portal URL**
  (`ocean.cognisantmd.com/intake/IntakePortal.html?eReqRef=a8e90d5b-...`) and confirms explicit
  **self-referral is permitted**: "accessible through self-referral, schools, hospitals, family,
  caregivers, health professionals and community agencies" — stronger access-route detail than
  either source alone. Currency: both live sources agree.
- **What moved:** Addition — explicit self-referral confirmation and a live intake-portal link, not
  captured in the register's fields.
- **Catchment, per municipality:** Erie St. Clair region school-enrollment gate, not itemized by
  Windsor-Essex municipality.
- **Served-summary sentence:** Free, self-referral-eligible school-based mental health and
  addictions nursing for any Erie St. Clair student up to age 21 — referral portal linked above,
  or call (833) 515-1234.
- **already_carried:** Confirmed new.

### W210 weCHC Eating Disorder Counselling Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** Real entity/URLs — weCHC re-confirmed (see W156). Catchment confirmed live
  verbatim on the directory: "Services are available to youth residing in Windsor-Essex and are
  offered in person in Windsor, by phone, or through a secure video platform." In-population match
  confirmed and enriched: ages **12–24**, requires "an eating disorder diagnosed by a medical
  professional," uses "CBT-E and Family Based Therapy." **Contact correction: the WEConnectKids
  directory lists this specific program's own phone as (519) 253-8481 — a different number from
  the register's carried 519-962-2284 (the general Teen Health line) and the 1-855-969-5530
  centralized-intake line.** Ship all three numbers with their distinct purposes rather than
  collapsing to one.
- **What moved:** Contact correction (a program-specific number, (519) 253-8481, exists alongside
  the general Teen Health and centralized-intake lines already carried) plus enrichment (CBT-E/
  Family Based Therapy modality, medical-diagnosis-required access gate).
- **Catchment, per municipality:** Windsor-Essex residency; delivered from the Windsor Teen Health
  site.
- **Served-summary sentence:** Publicly funded eating-disorder counselling for youth 12–24 residing
  in Windsor-Essex, requiring a professional eating-disorder diagnosis — program line (519)
  253-8481, or centralized intake 1-855-969-5530.
- **already_carried:** Confirmed new; cross-references BANA/WEIOP (W214) as a shared centralized-
  intake partner for more complex/older (16+) cases — confirmed accurate by direct source read,
  see W214 below.

### W211 weCHC General Counselling Program
- **VERDICT:** SHIP
- **Six tests:** Confirmed live verbatim on the directory: "short-term mental health counselling for
  individuals ages 12+ who experience mild to moderate mental health issues... Teen Health
  locations offers counselling services specifically for youth ages 12-24." Contact **(519)
  962-2284 confirmed as this specific program's own listed number** (unlike W210/W212, this one
  matches the general line exactly, no discrepancy). Access route confirmed verbatim: "Contact
  weCHC at 519-962-2284 and speak with the reception team at our Teen Health location to initiate
  a self-referral to counselling."
- **What moved:** Nothing — ships as written; this is the one row in the cluster where the
  amendments file's separately-filed pass-3 write-up (misfiled under the "W210" heading in the
  amendments doc, not "W211" — a register-hygiene slip worth flagging to the orchestrator) actually
  describes THIS program, and both independently agree.
- **Catchment, per municipality:** Windsor and Leamington locations named; Windsor-Essex residency
  per the directory.
- **Served-summary sentence:** Free, self-referral short-term counselling for ages 12+ (Teen Health
  stream 12–24) at weCHC's Windsor and Leamington sites — 519-962-2284.
- **already_carried:** Confirmed new.

### W212 weCHC Youth Addictions Counselling
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** Confirmed live verbatim on the directory: ages **12–17**, covering "alcohol, drug,
  smoking/vaping, and behavioural addictions such as social media and video gaming," and explicitly
  serving youth "impacted by a loved one's addiction" (not just the youth's own addiction) — a
  broader eligibility than the register's summary implies, worth adding. **Same contact correction
  as W210: the directory lists this program's own number as (519) 253-8481**, not the general
  962-2284 line the register carries.
- **What moved:** Contact correction (program-specific number) plus an eligibility addition (family
  members affected by a loved one's addiction are also served, not just the youth themselves).
- **Catchment, per municipality:** Windsor-Essex residency; delivered from the Windsor Teen Health
  site.
- **Served-summary sentence:** Free addictions counselling for youth 12–17 (substance and
  behavioural addictions) and for youth affected by a loved one's addiction, at weCHC's Teen
  Health site — program line (519) 253-8481.
- **already_carried:** Confirmed new.

### W214 Windsor Essex Intensive Outpatient Program (WEIOP) for Eating Disorders
- **VERDICT:** SHIP
- **Six tests:** Real entity — BANA (see W180). URLs: parent live (200); the register's guessed
  `www.bana.ca/windsor-essex-intensive-outpatient-program/` correctly noted as 404 by pass-1 — my
  own re-fetch of that same guessed URL also 404s, confirming the correct slug `bana.ca/weiop/` is
  the only live path. Catchment confirmed live verbatim: "BANA provides a centralized intake
  service to residents of Windsor-Essex." In-population match confirmed and enriched: **"for
  individuals aged 16 years and older with complex eating disorders who have not successfully
  responded to less intensive program; or for individuals 'stepping down' from more intensive
  treatments"** — this is explicitly the step-up/step-down tier ABOVE weCHC's general Eating
  Disorder Counselling (W210, ages 12–24, first-line), confirming the register's cross-reference
  note is accurate, not speculative. Cost confirmed live verbatim: "Intake services are provided
  free of charge to all ages." Contact confirmed live exactly: 1500 Ouellette Avenue #100, Windsor,
  ON N8X 1K7; Office 519-969-2112; Intake 855-969-5530.
- **What moved:** Nothing corrected — the register's own cross-reference claim ("this is the SAME
  program as the 'centralized intake' mentioned in weCHC's Eating Disorder Counselling entry...
  treat as one program with two entry points, not two") is **independently confirmed accurate**:
  the source states in-partnership language explicitly. Ship both W210 and W214 as distinct rows
  (different age bands and intensity tiers) but cross-linked, not merged into one.
- **Catchment, per municipality:** Windsor-Essex residency; delivered from BANA's Windsor site.
- **Served-summary sentence:** A free, centralized-intake, intensive outpatient program for
  Windsor-Essex residents 16+ with complex eating disorders not responding to less intensive care
  — run by BANA in partnership with weCHC's Teen Health — 519-969-2112 or 855-969-5530.
- **already_carried:** Confirmed new; parent org BANA (W180) also carried this batch.

---

## Closing tally

**40/40 rows verdicted. 0 refuted as non-existent** (every candidate corresponded to a real,
live, first-party-confirmed entity or program).

- **SHIP:** 29 (W120, W127, W132, W133, W144, W145, W152, W156, W165, W166, W167, W168, W169,
  W170, W178, W181, W182, W183, W185, W193, W194, W196, W197, W199, W200, W202, W205, W211, W214)
  — right as written, no correction needed, independently re-confirmed live.
- **SHIP-WITH-CORRECTION:** 8 (W117, W118, W122, W129, W134, W149, W210, W212) — see the per-row
  "what moved" fields; every one quotes both the register's value and the re-fetched source.
- **SHIP-THIN:** 3 (W131, W180, W189) — real, correctly matched, but with one or more fields
  (disability-hook strength, ages, cost) honestly left unconfirmed by both pass-1 and this
  verification pass; shipped thin per the brief's locked policy, not rejected.
- **REJECT:** 0.
- **ABSENCE / PHONE:** 0 (no row in this batch asked for an absence confirmation).

**Movement:** 12 of 40 rows (30%) carried a genuine correction or material addition on re-fetch;
28 of 40 (70%) shipped exactly as written. Of the 12 that moved, roughly two-thirds were
**completion** (new facts found on direct re-fetch: durations, team composition, a second
contact number, a partner-name correction, an intake-route detail) and about one-third were
**true corrections that reverse or narrow a claim** (W117's self-referral claim refuted; W118's
partner-org name corrected; W129's own child URL found dead; W210/W212's program-specific phone
numbers differ from the general line carried). This reads closer to W1's "mostly completion, not
rejection" pattern than to a 32–64%-churn pile — consistent with this being a mechanically
well-extracted, largely first-party-sourced batch (axes B/C sweeps with direct URLs), not a
weakly-sourced one.

**Three most consequential corrections:**
1. **W117 (PSRC):** the pass-2 amendment's claim that self-referral is "explicitly permitted" is
   refuted by direct re-fetch of the actual Appointments page — only third-party referral routes
   are stated. Shipping the amendment's claim would have told a family they could self-refer when
   they cannot.
2. **W118 (APEX):** the partner organization is **Community Living Essex County**, not "Community
   Living Windsor-Essex" as titled/carried — confirmed by a named staff member's own
   `communitylivingessex.org` email domain. Conflating this with the separately-carried Community
   Living Windsor risks misdirecting a Windsor-proper family without an Essex County connection.
3. **W210 / W212 (weCHC Eating Disorder / Youth Addictions Counselling):** both carry a
   program-specific phone number, (519) 253-8481, independently found on the live WEConnectKids
   directory — different from the general 519-962-2284 Teen Health line the register carries for
   both. A caregiver calling the general line may not reach the right intake queue.

**REJECTs with reasons:** none.

**EDIT-to-a-carried-row candidates:** none identified in this batch — all 40 rows are correctly
scoped as new candidates, not edits to an already-carried row. (Two already-carried parent orgs —
BANA and weCHC — each anchor a small cluster of new sub-programme rows in this batch; those are
new rows under existing orgs, not edits to the org-level rows themselves.)

**Corroboration-by-backend check:** No candidate in this batch relied on multiple `211ontario.ca`-
family skins as independent witnesses. One dead-registry trap was caught and excluded before it
could masquerade as corroboration: `windsoressex.cioc.ca` (CIOC platform retired 2016,
redirects to a generic "about" page) — pass-1 had already correctly excluded it from W131's
evidence; this pass independently re-confirmed it dead.

**Hosts needing a client change:** none. Plain `curl -L` with full browser headers cleared every
host in this batch on the first attempt — 0 blocks, 0 zero-byte 200s, 0 client rotations needed.
(One host-specific header requirement was inherited from pass-1's own notes, not rediscovered this
pass: `alswindsor.ca` needs an explicit `Accept` header or it 406s — already worked around by the
fetch script's standard header set.)

**Sub-agents declared:** 0 — all 40 rows verified directly by the primary verifier
(claude-sonnet-5), per the brief's "a refused spawn is normal — do the rows yourself."

**Tool-call count:** approximately 90 (68 initial batch URL fetches + ~15 supplementary/corrective
fetches for relative-path and missing URLs + ~2 PDF extractions + file reads/greps/writes).

**Register-hygiene note for the orchestrator (not a row defect):** the amendments file's pass-3
block under the `## W210` heading actually describes **W211** (General Counselling Program, not
Eating Disorder Counselling) — a misfiling, not a wrong fact; both programs are independently
confirmed correct under their own `cand_id` in this pass, so nothing was lost, but the amendments
doc's own internal filing should be fixed before a future pass trusts its headings blindly.

**New leads surfaced but NOT part of this batch, flagged for a future finder/register pass (not
verified, not counted above):** ~21 additional Community Living Windsor / Community Living Essex
County programme pages, found under W118's and W149's amendment blocks (see those rows for the
full list) — none carry a `cand_id`, none were verified here.
