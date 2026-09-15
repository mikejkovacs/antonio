# 17_axis_language — non-official-language communities (Windsor-Essex)

Modality 17, a critic-proposed axis (structural addenda item 12 / critic §S6), swept for the
first time this wave: Low German-speaking Mennonite and Spanish-speaking migrant-worker
populations in Leamington/Kingsville, and Arabic/other newcomer-language communities region-wide.
Model: claude-sonnet-5. No sub-agents used (solo sweep; the target list was small and enumerable
directly — see hunt record for the reasoning).

---

### CMHA Focused Recovery Program (Low German-speaking Mennonite Program)

- **What it is:** A dedicated outreach, referral-assistance and case-management program for
  adults with mental illness who belong to the Low German-speaking Mennonite community. Support
  is delivered IN Low German and is described as "culturally-specific to this community."
  Services: assertive outreach, family support and education, information and education,
  supports and links to community resources, supportive counselling, person-centred planning,
  medication support, crisis planning/intervention/prevention, skill development, advocacy.
- **Who runs it:** Canadian Mental Health Association, Windsor-Essex County Branch (charity) —
  the SAME organisation already carried as candidate **W141** in `windsor_pool_v2.csv` (its
  Justice Support Services cluster: Court Support, Release From Custody, Justice Case
  Management, Homelessness Initiative Program). This is a DIFFERENT programme of that same body
  — per addendum rule 7 ("we carry this body is not we carry what it does"), it is a genuinely
  new candidate, not a duplicate.
- **Which municipality/municipalities:** Not stated by municipality; the program's own text says
  "Windsor-Essex County," which per structural-addenda rule 2 does not, on its own, include
  Pelee — write without Pelee.
- **Catchment:** "Individuals residing in Windsor-Essex County" (own page, quoted below).
- **Disability hook:** Eligibility, quoted verbatim: "Individuals residing in Windsor-Essex
  County, over 16 years of age, who have been diagnosed with mental illness and who belong to the
  Low German Speaking Mennonite community." Mental illness is an in-scope disability category for
  this project.
- **Ages:** Over 16 years of age (no upper bound stated — within the project's 0–65 population
  bound).
- **Cost / value:** Free — funded by the Ministry of Health and Long-Term Care (per the page).
- **How to apply:** "Referrals come from a variety of sources including doctors, hospitals,
  family members, other community agencies and self-referrals." Contact CMHA-WECB at
  (519) 255-7440.
- **URLs:** `https://windsoressex.cmha.ca/programs/focused-recovery-program-low-german-speaking-mennonite-program/`
  — LOADED-OK (fetched via the CMHA site's own `wp-json/wp/v2/program/26367` endpoint, found
  through `sitemap_index.xml` → `program-sitemap.xml`, then confirmed via the WP REST `program`
  post type; full body read, not a fragment).
- **Contact:** (519) 255-7440 (CMHA-WECB), from the program page itself.
- **Currency evidence:** WordPress `modified` date on the record: 2024-04-02 (published
  2021-11-02). Program-type post, not a stale blog entry — reasonably current for a standing
  clinical program.
- **Confidence:** high — first-party org page, explicit eligibility quote, explicit funder,
  explicit contact, independently corroborated by the eriestclairhealthline.ca listing for the
  same program (id=40241/40242, same phone number, same eligibility text) found via a separate
  search leg.
- **Modality + provenance:** 17_axis_language — direct WordPress sitemap/REST enumeration of
  `windsoressex.cmha.ca` (no WebSearch used for this find).
- **Already carried?** `grep -i "CMHA Windsor"` → no hit in `data/`. CMHA Windsor-Essex is
  candidate W141 in the pool register (its Justice Support Services), which does NOT cover this
  program — confirmed by reading W141's full row, which names only Court Support Services,
  Release From Custody, Justice Case Management and a Homelessness Initiative Program.

---

### Migrant Worker Community Program (MWCP)

- **What it is:** A charity (established 2002, "more than 20 years" per its own site) that helps
  temporary foreign/migrant agricultural workers integrate into the community and access
  services. Standing services (own "Who We Are" page): mental health support, connecting workers
  to health services, legal services, insurance, translation and interpretation services,
  navigation/system-orientation, help booking and attending doctor's appointments (with
  interpretation), CPP application support, and an annual multi-agency Health & Information Fair
  (mental health support, dental/hygiene services, blood pressure/glucose checks, infection
  prevention info, 20+ service providers).
- **Who runs it:** Migrant Worker Community Program — independent charity, community-based
  ("bridge between the migrant worker population and the community").
- **Which municipality/municipalities:** Leamington (office); own text: "Kingsville, Leamington,
  and surrounding areas"; events page also names Kingsville, Wheatley, Essex.
- **Catchment:** "Approximately 6000 migrant workers are attracted to this area" (own site);
  serves Kingsville/Leamington/surrounding — not stated to reach Windsor city proper.
- **Disability hook:** Explicit, standing, own-site: "mental health support" is listed as a core
  service on both the Who We Are page ("providing various services such as mental health
  support...") and the Services page ("Mental health support" under Health and Information).
  Mental illness/mental health is an in-scope disability category. Interpretation & translation
  (English–Spanish, English–Tagalog) and appointment-booking-with-interpretation are the doors a
  Spanish-speaking migrant worker with a mental-health or medical need actually uses.
- **Ages:** Not age-gated in the eligibility sense — the population is adult temporary foreign
  workers (typically 18–65, the SAWP/TFWP-eligible range); no stated upper bound.
- **Cost / value:** Not stated to be fee-based; the site solicits donations for the organisation,
  not client fees. Services described as free support.
- **How to apply:** "Contact us" / phone / in-person at the office; no formal referral gate
  described.
- **URLs:** `https://www.mwcp.ca/` (redirect target of `migrantworkercommunicationprogram.com` —
  wait: of `migrantworkercommunityprogram.com`) — LOADED-OK via browser (Wix site, JS-rendered;
  `curl` alone returns only a JS shell, so this one required the browser leg).
  `https://www.mwcp.ca/services` — LOADED-OK (browser). `https://www.mwcp.ca/who-we-are` —
  LOADED-OK (browser). `https://www.mwcp.ca/contact-4` — LOADED-OK (browser, address/phone).
- **Contact:** 75 Erie St. South, Unit #102, Leamington, ON N8H 3B2. (519) 992-1677 /
  (519) 999-6277. Hours: Mon–Wed/Fri 9:00am–5:30pm, Thu 9:00am–7:00pm (extended), closed
  Sat/Sun (per the Contact Us page).
- **Currency evidence:** Live event listing for "WELCOME CENTER, March 1st, 4pm–6pm, St Michael's
  Parish" and a "Recent Events" section describing 2026-dated activity (International Women's
  Day, Mother's Day, Carousel of Nations, Salu-Salo, a Health Fair, a Niagara Falls trip) — this
  reads as an ongoing-year account, current at sweep date 2026-09-14.
- **Confidence:** high for existence/catchment/mental-health-service claim (first-party, several
  independent pages agree); medium for how CLINICALLY substantial the "mental health support" is
  — it is not described as a licensed clinical service, more a facilitation/navigation and
  event-based support. A verifier should phone to confirm whether this is direct counselling or
  warm hand-off to a clinical provider.
- **Modality + provenance:** 17_axis_language — domain found via a Bing search in the browser
  pane (`migrantworkercommunityprogram.com`, a 301 to the live `mwcp.ca`); content read directly
  on `mwcp.ca` (Wix; no WordPress/REST surface — `wp-json/` 404s, confirming it is not WordPress).
- **Already carried?** `grep -i "migrant worker\|mwcp"` → no hit in `data/local_resources.csv`,
  `data/programs.csv`, or the pool register.

---

### Multicultural Council of Windsor and Essex County (MCC) — Language Services (Interpretation & Translation)

- **What it is:** MCC's standing interpretation and translation service — "MCC Language
  Services" — providing professional interpretation and translation across Windsor-Essex AND
  Chatham-Kent, in over 75 languages, 24/7, in-person/phone/video. Domains named explicitly:
  medical appointments, police matters, legal proceedings, social work, education and
  information sessions, parenting sessions, community programs, domestic violence, victim
  services, banking. A SEPARATE funded stream — Violence Against Women Prevention (VAWP)
  Interpreting Services — is described as: "The Multicultural Council of Windsor and Essex
  County is the only organization in Windsor and Essex County funded by the Ministry of
  Immigration Refugees and Citizenship Canada to provide free interpretation for service
  providers working with victims of domestic violence, sexual violence and human trafficking,
  **and deaf victims**" (quoted verbatim).
- **Who runs it:** The Multicultural Council of Windsor and Essex County — charity, region-wide
  settlement/language-access agency (not government-delivered).
- **Which municipality/municipalities:** Own text: "Windsor-Essex and Chatham-Kent" — no
  per-municipality breakdown given; read as area-wide (Chatham-Kent is outside this spine — note,
  do not ship as an in-spine claim).
- **Catchment:** "Windsor-Essex and Chatham-Kent" (own page, general interpretation/translation);
  VAWP stream: "Windsor and Essex County" (own page, exact quote above).
- **Disability hook:** Two distinct hooks. (1) The VAWP stream explicitly names "deaf victims" —
  Deaf/hard-of-hearing is squarely an in-scope disability category, and this is language/ASL
  access to a violence-support system. (2) The general service is the actual DOOR — quoting the
  page — through which "individuals... enjoy equitable access to opportunities and services in
  the community," explicitly including "Medical appointments," "Social work," and "Education and
  information sessions": this is the mechanism by which an Arabic-, Spanish-, Portuguese- or
  German-speaking family with a disabled member accesses JMCC, WECHU, RCC or a school-board
  meeting when the family's own language is not English/French. Unlike CMHA's and MWCP's
  programs, this service is NOT gated to newcomer/IRCC status — it is offered to "individuals,
  organizations and businesses" broadly, which matters because the Leamington/Kingsville Low
  German Mennonite population is often Canadian-citizen or long-settled, not IRCC-newcomer-coded.
- **Ages:** Not age-gated; serves "newcomers, at-risk individuals, international students, women,
  youth, seniors, ethnic communities, individuals, organizations, and businesses" (own text) —
  reads as all ages.
- **Cost / value:** For-fee for general translation/interpretation ("rates may vary depending on
  the assignment" — call for consultation and quote); the VAWP stream is explicitly FREE (funded
  by IRCC).
- **How to apply:** Phone (519) 255-1127; Translation ext #140 (mbuttice@themcc.com);
  Interpretation ext #135 (lgurbouzov@themcc.com); After-Hours Emergency Line 1-866-518-9289; VAWP
  stream contact: Language Services Coordinator Svetlana (Lana) Gurbouzov, same phone.
- **URLs:** `https://www.themcc.com/translation-and-interpretation/` — LOADED-OK (curl
  --compressed with a browser UA; full body text read via `wp-json/wp/v2/pages` content field,
  page `modified` 2025-07-28).
- **Contact:** As above, all sourced from the page itself.
- **Currency evidence:** `modified: 2025-07-28T15:39:56` on the WordPress record — well within
  the freshness window at sweep date 2026-09-14.
- **Confidence:** high — first-party, explicit eligibility/scope language, explicit contacts,
  recently modified, and the deaf-victims clause is an unambiguous, quoted disability hook.
- **Modality + provenance:** 17_axis_language — found via WordPress REST search on
  `www.themcc.com/wp-json/wp/v2/pages?search=interpretation` after confirming the live domain
  (`themcc.com` → `www.themcc.com`, 200) by direct probe; no WebSearch used for this specific
  find (the org's existence was already implied by the task brief).
- **Already carried?** `grep -i "themcc\|multicultural council"` → no hit anywhere in `data/` or
  the pool register.

---

### New Canadians' Centre of Excellence Inc. (NCCE) — Translation & Interpretation

- **What it is:** NCCE's translation service (document translation: academic transcripts,
  driving records/licences, birth/marriage certificates, degrees, diplomas, letters) plus
  "Out-of-Office Appointments" accompaniment/interpretation support for clients with little
  English attending: IRCC's local office, the Language Assessment and Resource Centre, Service
  Canada, the Central Housing Registry, **Hiatus House** (the region's violence-against-women
  shelter), **Children's Aid Society**, **Doctor's Offices**, and City of Windsor Social
  Services (own text, quoted).
- **Who runs it:** New Canadians' Centre of Excellence Inc. — charity, IRCC-funded
  settlement-service-provider organisation (SPO), Leamington-based with a Windsor office.
- **Which municipality/municipalities:** Own text mentions a Leamington office (24 Oak St E,
  found via the Bing business listing, not yet independently confirmed on-site) and a Windsor
  main office (660 Ouellette Avenue, from the site's live Facebook-embed event listings). Not
  independently confirmed for the other seven municipalities.
- **Catchment:** Not stated as a defined geography on the Translation & Interpretation page
  itself; NCCE's Leamington Resettlement Assistance Program page (not read in full this pass)
  implies a Leamington-specific mandate alongside the Windsor-wide settlement mandate.
- **Disability hook:** WEAK/THIN as stated. The "Out-of-Office Appointments" list names
  Doctor's Offices and Children's Aid Society — plausible doors for a disabled family member —
  but the page itself states no disability-specific eligibility or example, unlike MCC's explicit
  "deaf victims" clause. Eligibility throughout the site is gated to "Newcomers" (own text:
  "Newcomers are provided with translation services...", "Newcomers that speak very little
  English...") — this is IRCC-newcomer-coded (Permanent Residents / Convention Refugees /
  eligible temporary residents per NCCE's other pages), which likely EXCLUDES long-settled Low
  German Mennonite families (many are Canadian citizens who repatriated from Mexico/Bolivia, not
  IRCC-tracked newcomers) and may exclude undocumented or SAWP migrant workers.
- **Ages:** Not stated; newcomer population generally, all ages within a family unit.
- **Cost / value:** Not stated on this page; NCCE's IRCC-funded settlement services are
  conventionally free to eligible newcomers.
- **How to apply:** Not stated on this specific page (no phone/contact repeated here beyond the
  site's global contact channel).
- **URLs:** `https://www.ncceinc.org/translation-interpretation/` — LOADED-OK (browser DOM read;
  the WordPress REST `content.rendered` field for this page returns only Visual-Composer
  shortcode soup with the actual prose absent — DOM/browser text was required to get the real
  copy; a text-only fetch of this page would have under-read it, matching the brief's warning
  that "a nav-only partial render... clears a byte floor... never verified by size").
- **Contact:** Not found on this page; general site line `https://www.ncceinc.org/contact-us/`
  not separately fetched this pass.
- **Currency evidence:** WordPress `modified` date on the record: 2019-09-03 — over six years
  stale by the sweep date. A LIVE Facebook-embed on the site shows September 2026 events, so the
  organisation is clearly operating; the specific Translation & Interpretation PAGE's content
  currency is unconfirmed. Flag for the verifier.
- **Confidence:** low-medium — real org, real page, but (a) a stale page-modified date, (b) no
  stated disability hook (inferred from "Doctor's Offices"/"Children's Aid Society" in a generic
  service list, not asserted), and (c) an eligibility gate ("Newcomers") that likely excludes
  the specific communities this axis targets (settled Mennonites, migrant workers). Ship this
  as a candidate but flag the eligibility-gate concern explicitly for the verifier — it may be
  routing knowledge rather than a row for THIS axis, even though NCCE itself is real and serves
  Windsor-Essex newcomers broadly.
- **Modality + provenance:** 17_axis_language — domain found via Bing search in the browser
  pane; content read via browser DOM (`document.body.innerText`) on `ncceinc.org` after the
  WordPress REST content field proved unusable (shortcode-only).
- **Already carried?** `grep -i "new canadians\|ncceinc"` → no hit in `data/` or the pool
  register.

---

### Windsor Women Working With Immigrant Women (W5) — Mental Wellness Program

- **What it is:** A standing "Settlement Services – Mental Wellness" program: nine staff,
  training/consultation for hospitals, law enforcement and mainstream mental health agencies,
  ongoing consultation with local community health centres and health units, and peer-based
  "mental wellness groups... across areas of diversity." Own text: "Programming and services are
  delivered in partnership with other departments and agencies in the region," addressing
  "challenges of integration with an understanding of the inextricable role(s) of shifting
  identities, migration, family and community on mental wellness."
- **Who runs it:** The Windsor Women Working With Immigrant Women (branded "W5") — charity,
  women's immigrant-serving agency.
- **Which municipality/municipalities:** Windsor (address: 1368 Ouellette Ave); catchment beyond
  Windsor city not stated on this page.
- **Catchment:** Not explicitly bounded on the Mental Wellness page; W5's other pages (Seniors)
  claim to "serve the Windsor-Essex community" — not independently confirmed for Mental Wellness
  specifically.
- **Disability hook:** Explicit — this is a standing mental-health support/counselling and
  community-mental-health-liaison program. Mental illness is an in-scope disability category.
  Not language-specific to the three named communities, but W5 is an immigrant-serving
  organisation whose client base includes non-official-language speakers broadly (the page
  itself carries a machine-translation widget listing 70+ languages, which is a UI feature, not
  evidence of staffed language capacity — do not ship the language list as a service claim).
- **Ages:** Not explicitly stated; "women" focus, family-inclusive settlement organisation —
  read as adult, no stated upper bound.
- **Cost / value:** Not stated (funded program — funder logos present but not read as text by
  this fetch).
- **How to apply:** Email Mentalwellness@wwwwiw.org or call 519-915-5588 ext. 701.
- **URLs:** `https://www.wwwwiw.org/mental-wellness/` — LOADED-OK (browser DOM read; same
  Visual-Composer-shortcode-soup problem as NCCE — the WP REST content field is unusable and the
  browser leg was required).
- **Contact:** As above; 1368 Ouellette Ave, Windsor, ON N8X 1J9; general line 519-915-5588.
- **Currency evidence:** WordPress `modified` date 2023-03-24 — over three years old. The
  organisation is confirmed currently operating (its "Crisis Counselling" sibling page was
  modified 2025-12-18), but this specific program page's currency is unconfirmed. Flag for
  verifier.
- **Confidence:** medium — real, funded, clearly-described program with an explicit eligibility
  clause (Permanent Resident / Convention Refugee), but (a) not specific to the three named
  language communities, (b) currency of the page itself is stale relative to the org's other
  pages, and (c) the eligibility gate again likely excludes migrant workers on temporary status.
- **Modality + provenance:** 17_axis_language — domain found via Bing search in the browser
  pane; content read via browser DOM.
- **Already carried?** `grep -i "wwwwiw\|women working with immigrant"` → no hit in `data/` or
  the pool register.

---

## Amendment note (not a new candidate) — SECC (already-carried candidate W231)

South Essex Community Council is already a pool candidate (**W231**, meals/day-programme/rides
for seniors and persons with disabilities in Leamington/Kingsville — a disability-hooked row).
This axis adds ONE fact that belongs on that row, not a new row: SECC's own healthline listing
gives its Executive Director's languages as **"English, French, Arabic, German, Portuguese,
Spanish"** (quoted, from the Contact field already captured in W231's own row text) — i.e. SECC
staff cover several of this axis's target languages at the point of intake for the ALREADY-HOOKED
meals/day-programme service. SECC's own site (`secc.on.ca`) was checked for a distinct,
disability-hooked language-access programme beyond the day-programme/meals row and found NONE —
its "New to Canada" page (`https://secc.on.ca/get-help/new-to-canada/`, LOADED-OK,
modified 2026-04-14) is a generic settlement offering (English classes, employment assistance,
settlement support) with NO disability hook stated anywhere in its content — this is routing
knowledge for this axis, not a row, and is already out of scope by the inclusion rule.

## Verified absence — the healthline's "Ethnocultural Groups and Services" taxonomy

`eriestclairhealthline.ca`'s own taxonomy node "Ethnocultural Groups and Services" (reached via
`listServices.aspx?id=10423`, a genuine taxonomy leaf, not a keyword search), filtered to Erie St
Clair, lists ZERO Windsor-Essex-based ethnocultural/language organisations — only two Sarnia
francophone centres as in-region, and five out-of-region bodies (including a Toronto Spanish
settlement program and a London Indigenous-alliance body) as "serve from outside." **This means
none of CMHA's Low German programme, MCC's Language Services, SECC, MWCP, NCCE, or W5 are
indexed under this taxonomy node** — they sit (if indexed at all) under other topics
("Community Mental Health Programs," "Immigrant, Newcomer, and Refugee Services," etc.), which
this pass did not fully enumerate (see hunt record). This is a genuine, taxonomy-grain absence
(not a fetch-only "not found") for the specific "Ethnocultural Groups and Services" leaf — it is
NOT a claim that the healthline lacks these organisations altogether, since a free-text search for
"Low German speaking Mennonite" DID surface CMHA's program (id=40242) and several Mennonite
community records under a different, uninspected topic/keyword path.
