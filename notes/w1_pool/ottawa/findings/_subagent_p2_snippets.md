# 11_pass2_gapfill — snippet-resolution findings (sub-agent, Opus)

STATUS: **COMPLETE** 2026-08-21. All 9 assigned items resolved (7 RESOLVED · 1 PARTIAL/phone ·
1 DOWNGRADED-as-unquotable). Written early and re-saved throughout, per the brief.
Scope: resolve named pool rows resting on search snippets, by LOADING pages.
Browser MCP NOT used (parent owns it). No sub-agents spawned.

---

## O018 / O300 — Eastern Ottawa Resource Centre (EORC) — **RESOLVED**

**Verdict: the "older adults and adults with a physical disability" framing is CURRENT.
The "Adults 55+ and caregivers" framing is DEAD — its page no longer exists.**

- **Method:** `eorc-creo.ca/wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified`
  (HTTP 200, 1,038b, curl `--compressed` + browser UA) returned the full 26-page site tree.
  No WebSearch spent.
- **The register's second URL is GONE:**
  `https://eorc-creo.ca/portfolio-items/services-for-seniors-adults-with-a-physical-disability/`
  now returns **HTTP 301 → `https://eorc-creo.ca/programs/`**. It is not in the wp-json page
  list at all. That is a legacy `portfolio-items` CPT retired in the site rebuild — which is
  exactly why pass 1 saw two disagreeing pages. **One of the two was stale.**
- **The live parent page** — `https://eorc-creo.ca/programs/seniors-and-adults-with-physical-disabilities-support-services/`
  (LOADED-OK, HTTP 200, 22,055b; wp-json `modified` **2026-05-08T14:23:09**), verbatim:

  > "EORC's Community Support Services (CSS) are committed to supporting **older adults and
  > adults with a physical disability** live independent, active, and meaningful lives in their
  > community."

- **The decisive line — the eligibility block, repeated verbatim on EVERY child programme page:**

  > **"Eligibility Requirements — Seniors (60+) and adults with a physical disability"**

  **The disability clause carries NO age gate.** The `60+` binds only the "Seniors" limb. A
  40-year-old with a physical disability IS eligible. This settles the question the task posed.
  Note it is **60+**, not 55+ — neither page pass 1 saw said 55.

- **Catchment, in the source's own words** (identical on all child pages):
  > "The program serves older adults and adults with physical disabilities residing in Ottawa's
  > east end communities such as Beacon Hill, Blackburn Hamlet, Carlsbad Springs, Cumberland,
  > Gloucester, Gloucester South, Orleans, Navan, Riverside South, Sarsfield and Vars."

  ⚠ **CORRECTION to O018 (both sides quoted).** Register `catchment` = "Eastern Ottawa incl.
  Cumberland and Gloucester — K1B(part), K1C, K1E, K1J, K1T, K1W, K2G, K4A, K4B, K4C, K4R,
  K0A(part)" (an FSA list inherited from the City's Snow Go table). EORC's own words are a
  **named-community** list, and it adds **Riverside South** and **Gloucester South**, which the
  FSA framing does not make legible. Keep the FSAs (they are the City's routing key) but the
  community list is the family-facing answer.

- **Nine CSS programmes, all live children of that parent** (each its own `/program/` URL):
  Transportation Services · Exercise and Movement Classes · Friendly Visiting and Telephone
  Assurance · Foot Care · Meals On Wheels · Home Help Programs · Client Intervention &
  Assistance · Caregiver Support · Adult Day Program.

- **O300 Meals on Wheels — RESOLVED and enriched.**
  `https://eorc-creo.ca/program/meals-on-wheels-program/` (LOADED-OK, HTTP 200, 18,579b).
  ⚠ **CORRECTION (both sides quoted).** Register `cost` = "**$8.25 per meal, hot meals,
  delivery Monday–Friday**". Source now says there are **three** meal streams, verbatim:
  > "Frozen Meal: Soups $3.33ea., Entrees $7.00ea., Dessert $3.33ea., 7 Entrées $47.00.
  > Bi-weekly delivery.
  > Indian Meal: $10.00 per vegetarian meal and 12.00$ per non-vegetarian meal, taxes and
  > delivery are included. delivered on Fridays
  > Hot Meal: 8.25 per meal, Delivery available Monday through Friday during the noon hour"

  The register's value is the **hot-meal** line only. The Indian-meal stream is described on the
  page as "**newly added**" — a halal/South-Asian dietary option a family would never guess
  from an MOW row. Frozen is Apetito.

- **Home Help / Snow Go is EORC's own page, not just the City's table** —
  `https://eorc-creo.ca/program/home-help-programs/` (LOADED-OK, 18,537b), verbatim:
  > "The Snow Go Program helps older adults and adults with physical disabilities find reliable
  > snow removal services. The Snow Go Assist Program supports approved, low-income seniors and
  > adults with physical disabilities who may be reimbursed a percentage of snow removal cost."

  Same page also carries **Respite Services** ("referrals to professional services to offer
  relief for primary caregivers") and Home Help / Home Maintenance. Note Snow Go **Assist**
  (the subsidy) explicitly includes "adults with physical disabilities", not seniors only.

- **Transportation fee schedule** (`/program/transportation-services/`, LOADED-OK, 18,664b) —
  distance-banded $13.00 (1-10km) → $0.68/km (91+km), with a **cheaper rural table for K4A,
  K4B, K4C, K0A** ($12.10 / $21.50). Grocery Bus flat $11.00. Eligibility line identical:
  "Seniors (60+) and adults with a physical disability".

- **Contact (from the site footer, all pages):** (613) 741-6025 · info@eorc-creo.ca ·
  CSS line **613-741-6025 ext. 300**, css@eorc-creo.ca ·
  **215-1980 Ogilvie Rd, Gloucester, ON K1J 9L3** and **2225 Mer-Bleue Rd, Wing G, Orléans, ON
  K4A 5M3** (TWO offices — the register carries neither address).
  Walk-in hours: Sept–May 8:30–4:30, June–Aug 8:30–4:00, closed 12:00–1:00 daily.
- **Currency evidence:** wp-json `modified` dates — the CSS parent 2026-05-08, Resource/Referral
  2026-08-18, About Us 2026-08-18, and a published **"Annual Report of EORC 2025–2026"** page
  modified **2026-08-19** (two days ago). This is a first-party dated artifact, not a registry.
- **French mirror exists:** `https://eorc-creo.ca/fr/programmes/services-de-soutien-aux-aines-et-aux-adultes-avec-incapacites-physiques/`
- **Confidence: HIGH.** **Already carried?** No — `grep -ic 'eastern ottawa resource'` = 0 in
  both `data/local_resources.csv` and `data/programs.csv`.

---

## O013 — The Glebe Centre, Community Support Services — **RESOLVED**

**The page pass 1 could not reach exists. Pass 1 guessed the wrong path.**

- ⚠ **CORRECTION (both sides quoted).** Register `urls` records
  "`https://glebecentre.ca/community-support-services/` (real 404)". The real path is
  **`https://glebecentre.ca/programs/community-support-services/`** — it is under `/programs/`.
  The 404 was a wrong guess, **not** a missing programme.
- **Method that worked — name it:** `curl --compressed` with a browser UA still gets the
  Cloudflare **"Checking your browser before accessing. Just a moment..."** interstitial
  (HTTP 403, 2,983b) on `/wp-json/…`, `/sitemap.xml` AND `/sitemap_index.xml` — so the block is
  not path-specific and a browser UA alone does NOT clear it. **`https://r.jina.ai/https://…`
  cleared it every time** (HTTP 200, real body). The site is **Craft CMS, not WordPress** —
  `wp-json` was never going to work.
- **The sitemap route:** `r.jina.ai/https://glebecentre.ca/sitemap.xml` → a sitemap **index**;
  the useful child is `sitemaps-2-section-menuPages-2-sitemap.xml`, which enumerated 30 pages
  including `/programs/community-support-services/`, `/programs/snow-removal-program/`,
  `/programs/adult-day-programs/`, `/programs/member-health-services/`,
  `/programs/member-recreation-programs/`, `/programs/how-to-become-a-member/`.
  **`modified` on the menuPages sitemap: 2026-08-21T13:21:30-04:00 — today.**
- **Disability hook, verbatim** (LOADED-OK via r.jina.ai, 5,100b):
  > "The Glebe Centre Community Programs staff arrange many essential services to make living at
  > home a little easier for **older adults and adults with disabilities**."

  and, on catchment:
  > "These community programs are available to **older adults and adults with physical
  > disabilities** in the following neighbourhoods: The Glebe · Old Ottawa South · Ottawa East ·
  > Heron Park · Riverside Park · Hunt Club (west of Bank Street) · Carleton Heights.
  > **If you live outside these areas we provide assistance to locate the appropriate Community
  > Support Service agency for your particular area.**"

  Note the page uses the WIDER phrase ("adults with disabilities") in the lede and the NARROWER
  one ("adults with physical disabilities") in the eligibility/catchment sentence. Per the
  brief's rule — eligibility prose, not the title — **the operative filter is PHYSICAL
  disability.** The register's `disability_hook` currently says "adults with disabilities"
  unqualified; that is the lede, not the gate.
- **Register catchment vs source (both sides):** register = "Glebe, Old Ottawa East/South,
  Carleton Heights, Heron Park, Riverside Park, West Hunt Club — K1G(part), K1H(part), K1S,
  K1V(part), K2C(part)". Source = the seven neighbourhoods above. **They agree**; the source
  makes "West Hunt Club" precise as "**Hunt Club (west of Bank Street)**". No correction needed,
  but the source's own wording is better copy.
- **What the service actually IS (this matters — it is not a direct-service row):**
  > "Staff manage a directory of businesses and individuals who provide services within the
  > home. Staff screen all the home support workers and businesses to ensure they are insured &
  > have a Police Reference Check for Working with Vulnerable Sector. Staff assess the clients'
  > needs and provide a list of workers or businesses. **All the work is supervised by the
  > client or their family and the worker or business is paid directly by the client or their
  > family.**"

  Services brokered: "light housekeeping, respite, meal preparations, companionship,
  supervision, yard work minor repairs, and snow removal". **It is a screened-broker /
  matching service the family pays privately — NOT a subsidised service.** A family told
  "the Glebe Centre provides respite" would be misled.
- **Also on the page:** Transportation to medical appointments (paid driver in a community van
  or volunteer's own car; "Our community vans are equipped with some accessibility features for
  those with mobility challenges"); Friendly Visiting ("socially isolated, **cognitively
  intact** seniors" — an explicit exclusion); two Adult Day Programs, one for "those who are
  frail, at risk of isolation or need extra support to socialize" and one for "those who are
  living with early to middle stages of dementia or other cognitive challenges"; and **Cycling
  Without Age** (Trishaw rides).
- **Snow Go child page** `https://glebecentre.ca/programs/snow-removal-program/` (LOADED-OK via
  r.jina.ai, 1,312b), verbatim:
  > "The Snow Go Program provides a matching service for **seniors and people with disabilities**
  > looking to hire an individual or contractor to clear snow from private driveways and
  > walkways. **Snow Go Assist is a financial assistance program for low income seniors** to
  > cover partial costs of snow removal."

  ⚠ Note the asymmetry the Glebe page states and EORC's does NOT: on **Glebe's** wording Snow Go
  Assist (the money) is "for low income **seniors**", where **EORC's** page says Snow Go Assist
  "supports approved, low-income **seniors and adults with physical disabilities**". Two Snow Go
  delivery agencies describe the same City subsidy's eligibility differently. **The City page is
  the authority; flag for the verifier — do not resolve from an agency page.**
- **Contact:** volunteer coordinator 613-238-2727 ext 353 (from the CSS page). The register's
  Kirsten O'Brien / KOBrien@glebecentre.ca / 613-230-5730 ext 327 came from the City's Snow Go
  tab and is NOT restated on this page — both are plausible (613-230-5730 is the LTC main line).
- **Confidence: HIGH.** **Already carried?** No — `grep -ic glebe` = 0 in both data files.

### NEW CANDIDATE surfaced here — `accesscss.ca` (Access CSS)
The Glebe CSS page routes referrals for transportation, friendly visiting AND adult day
programs to a single external portal — **"find services" → `https://www.accesscss.ca/`** — three
separate times. That looks like a **shared Ottawa-area central intake/referral portal for
Community Support Services agencies**, i.e. the routing layer above the nine Snow Go agencies,
which the pool does not appear to hold. **NOT yet loaded by me** (out of budget order). Flagged
for the parent: worth one load — if it is a multi-agency intake front door it is a higher-value
row than any single CSS agency.

---

## O205 — Orléans-Cumberland CRC (crcoc.ca / OCCRC) — **RESOLVED, and it REFUTES the pass-1 hypothesis**

**OCCRC does NOT run the "seniors + adults with a physical disability" bundle. It refers that
work to EORC.** Pass 1's stated expectation was the opposite.

- ⚠ **CORRECTION (both sides quoted).** Pass-1 rationale for O205: "It is one of the community
  resource centres in the CHRC bundle pattern, so **it plausibly runs the same 'seniors + adults
  with a physical disability' offer the other CHRCs do** — which is exactly why leaving it
  unchecked is a gap." The source says otherwise. `https://www.crcoc.ca/en/adults/home-support-services/`
  (LOADED-OK, HTTP 200, 19,900b) is a **referral card pointing at another agency**, verbatim in
  full:
  > "**Home Support Services** — Visit website — **The Eastern Ottawa Resource Centre (EORC):**
  > EORC satellite office is located at **1515 Tenth Line Road** · Offers Community and social
  > services for **seniors and younger adults with physical disabilities** · To be eligible, you
  > must be a resident of Blackburn Hamlet, Beacon Hill, Carlsbad Springs, Gloucester South,
  > Orléans, Cumberland, Navan, Vars or Sarsfield · For more information: 613 741-6025"

  The same block repeats under `https://www.crcoc.ca/en/adults/seniors/` (LOADED-OK, 21,949b).
  **So the CSS-bundle answer for Orléans/Cumberland is EORC (O018), not a new agency.** That is
  the family-facing answer and it removes a would-be duplicate row.
- Note "**younger adults** with physical disabilities" — a third independent restatement that
  EORC's disability stream is not age-gated upward. Good corroboration for O018.
- ⚠ **Address conflict, flagged not resolved.** OCCRC says EORC's satellite is at **1515 Tenth
  Line Road**; **EORC's own current footer** says **2225 Mer-Bleue Rd, Wing G, Orléans K4A 5M3**
  (plus HQ 215-1980 Ogilvie Rd). Both sides quoted. EORC's own site is the fresher source
  (footer on pages modified 2026-08-18); OCCRC's referral card is undated. **Treat 1515 Tenth
  Line as possibly stale.**
- **Method / how the pass-1 block was cleared:** pass 1 recorded "crcoc.ca/en/ … JS/WordPress
  boilerplate, no usable text extracted" and "crcoc.ca/en/programs-services/ (404)". Both are
  artefacts of guessing paths. **`crcoc.ca/wp-json/wp/v2/pages` (HTTP 200) and
  `https://www.crcoc.ca/sitemap_index.xml` → `page-sitemap.xml` (HTTP 200, 11,911b) both
  worked first try** and enumerated **~180 URLs** (EN+FR pairs). The site is bilingual with
  `/en/` and `/fr/` trees; the real programme paths are `/en/adults/<topic>/`,
  `/en/children-youth/<topic>/`, `/en/early-on/<topic>/`. `page-sitemap.xml` `lastmod`
  **2026-08-20** — live and maintained.
- **Catchment, in the source's own words** (`https://www.crcoc.ca/en/about-us/our-communities/`,
  LOADED-OK, 22,046b):
  > "OUR COMMUNITIES — Orléans · Cumberland · Sarsfield · Navan · Vars · Carlsbad Springs.
  > Using the locator tool, you can find out if you reside in the Orléans-Cumberland Community
  > Resource Centre's catchment area."
- **Contact:** 240 boul Centrum Blvd., Unit (unité) 105, Orléans, ON K1E 3J4 · **613 830-4357** ·
  CRA charity registration **13091 7552 RR0001** (an independently verifiable registry key —
  test 1 satisfied from the org's own footer).
- **What OCCRC's disability-relevant surface actually is:** a curated **bilingual referral
  directory** under `/en/adults/` and `/en/early-on/`, each entry a named partner agency +
  eligibility + phone. Disability-hooked nodes found in the sitemap:
  `/en/adults/home-support-services/` (EORC, above), `/en/adults/seniors/`,
  `/en/early-on/autism/`, `/en/adults/health-resources/`, `/en/adults/health-services/`,
  `/en/adults/financial-support/`, `/en/adults/legal/`, `/en/adults/smart-recovery/`,
  `/en/adults/counselling/`, `/en/adults/military-family-resource-centre/`,
  `/en/adults/type-2-diabetes/`, `/en/children-youth/resources-youth/`.
  **The value of OCCRC to this project is as a ROUTING body + food bank + EarlyON, not as a
  disability service provider.** Proposed: a `local_resources.csv` row of kind `resource`
  (routing), **not** a programme row.
- **Confidence: HIGH** on the negative finding (own-site leg, sitemap-complete, both EN pages
  quoting the same EORC referral).
- **Already carried?** No — `grep -ic crcoc` and `orl.ans-cumberland` = 0 in both data files.

### NEW CANDIDATE surfaced here — Société franco-ontarienne de l'autisme (SFOA)
`https://www.crcoc.ca/en/early-on/autism/` (LOADED-OK, 20,460b), verbatim:
> "**Société franco-ontarienne de l'autisme (SFOA):** Provides support in French to individuals
> with autism spectrum disorder and their families · Various programs and activities as well as
> summer camps · **School support in Ottawa and in the Prescott-Russell county** · For more
> information, call the OCCRC at: 613 830-4357, ext. 300"

A **French-language autism** body with an Ottawa + Prescott-Russell catchment, named on a
third-party agency's own referral page (test 1 satisfied). `grep -ic tourette`-style check not
yet run for SFOA. **Flagged for the parent / the French-catalogue sibling** — this is exactly
the kind of body the French tree should hold.

---

## O301 — Jewish Family Services of Ottawa, Kosher Meals on Wheels — **PARTIALLY RESOLVED (see caveat)**

- **Method:** `www.jfsottawa.com/wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified`
  (HTTP 200) enumerated 62 pages. The live parent is
  **`https://www.jfsottawa.com/community-support-services-2/`** (LOADED-OK, HTTP 200, 35,106b;
  wp-json `modified` **2026-07-29T12:15:46**) — note the `-2` suffix: the un-suffixed
  `/community-support-services/` also 200s but is older (`modified` 2026-03-12) and does **not**
  contain the KMOW section at all. **The `-2` page is the current one.**
- **KMOW section, verbatim and complete:**
  > "Our Kosher Meals on Wheels program offers a wide variety of fresh and frozen Kosher food
  > options. Some things to know: We deliver meals on Wednesdays and Fridays. Friday meals
  > include soup, challah and dessert. **Meals can be tailored to accommodate most special
  > dietary needs: no-salt added, diabetic-friendly, vegetarian, pureed/minced.** Ordering can be
  > done weekly or monthly. Meals are available in individual or family size portions. Our food
  > is prepared at Hillel Lodge under the Ottawa Vaad Hakashrut supervision."

  ⚠ **THE ELIGIBILITY CLAUSE IS NOT ON THE PAGE.** There is **no** age gate, **no** "seniors",
  **no** disability clause and **no** eligibility statement of any kind in the KMOW section.
  The register's `disability_hook` — "'Seniors and adults with disabilities and convalescents'
  (search-summary level)" — is **NOT corroborated by JFS's own current page**, in either
  direction. Both sides quoted: the register asserts a hook; the source asserts nothing.
- ⚠ **CORRECTION to `cost` (both sides quoted).** Register: "Fresh meals $9.00 (Wed) / $11.00
  (Fri); frozen $8.50". JFS's own page states **no prices at all** and instead says
  "**Prices are subject to change**" and "call Gilda to help complete your order… with any
  questions, **including pricing**". The register's figures are search-snippet-aged and the
  source explicitly disclaims them. **Do not ship those prices.**
- ⚠ **CORRECTION to `contact` (both sides quoted).** Register: "613-722-2225 ext 315,
  gcohen@jfsottawa.com (Gilda Cohen)". Source: "Please contact **Gilda Cohen**,
  gcohen@jfsottawa.com Kosher Meals on Wheels Coordinator at **613-608-9891**". Same person and
  email, **different phone** — a direct line, not the ext-315 switchboard route.
- **Currency evidence — first-party and dated:** the page links a live menu PDF
  `…/wp-content/uploads/**2026/07**/KMOW-MENU-FALL-2026-1.pdf.pdf` ("Fall 2026") and an order
  sheet `…/uploads/2025/10/KMOW-Order-Sheet-Summer-Fall-2025.pdf`. A Fall-2026 menu published in
  July 2026 is strong currency evidence.
- **Scope call — READ THIS BEFORE SHIPPING.** Everything else in JFS's Community Support
  Services block is explicitly **seniors**-framed: "SOCIAL PROGRAMMING FOR SENIORS", "Adult Day
  Program … supports **Jewish seniors** dealing with mild to moderate cognitive impairment",
  "RUSSIAN SPEAKING SENIORS", "Kol B'Yachad … Jewish **seniors'** community choir", a men's
  group whose own graphic is titled "A Jewish Mens **65** Social Group", and the org's
  "Thelma Steinman **Seniors** Support Services" brand. KMOW is the one item with **no** stated
  gate. So: **it is not provably 65+-only (which would put it OUT of scope), and it is not
  provably disability-hooked either.** My read: **DOWNGRADE from the register's "medium" to
  LOW-MEDIUM**, disposition **VERIFY-BY-PHONE** — the one question is "is KMOW open to a
  non-senior adult with a disability?", and it is a phone call to 613-608-9891, not a web fact.
  I did **not** phone.
- **Adjacent JFS items worth the parent's eye (all on the same LOADED-OK page):**
  - **Adult Day Program** — "supports Jewish seniors dealing with mild to moderate cognitive
    impairment", at 2255 Carling Ave Suite 301, **"Cost: starting at $150 per month"**,
    Wednesdays 10:30–3:00 incl. kosher lunch; George Sladowski 613-668-1987. Seniors-framed →
    likely OUT on age, but it is a dated, priced, running programme.
  - **J-CART** grocery shopping + delivery, "costs start at $18", transpo@jfsottawa.com
    613-722-2225 ext. 411.
  - **Transportation** — "to medical appointments and non-medical appointments such as adult day
    programs and banking appointments", JFS runs "a medical van and a Jewish Community Van";
    **"Our catchment area is Orleans-Barrhaven-Kanata"**; "costs start at $14"; a short intake
    with the Transportation coordinator is required. That is a documented catchment in the
    source's own words for a JFS row.
  - **Kol B'Yachad choir** — "**opportunities for participants of all abilities** to sing…",
    "**Subsidies are available to help ensure that cost is not a barrier**"; Iris Beer, Clinical
    Manager, 613-722-2225 ext. 314. An explicit all-abilities + fee-subsidy hook.
- **Already carried?** No — `grep -ic 'jewish family'` = 0 in both data files.

---

---

## THE STRUCTURAL FINDING behind O287 / O288 / O289 — read this before the three clinics

Pass 1 asked whether each clinic is "OAP-registered / AccessOAP-listed". **That question is
mis-shaped, and the mis-shape is the finding.**

- The registry exists and it is public and searchable **without login**:
  **`https://oapproviderlist.ca`** — "OAP Provider List | Find Qualified Autism Professionals in
  Ontario". Named for us by Applied Behaviour Consulting's own funding page, then confirmed by
  AccessOAP itself. **103 pages of results.** This is an independent second source (test 1) for
  every private ABA clinic in the pool, at zero WebSearch cost.
- **It registers INDIVIDUAL CLINICIANS, not organisations.** Every record is a person
  (role: "Clinical Supervisor of Behaviour Services" / "Occupational Therapist" /
  "Speech-Language Pathologist") with one or more *affiliations* attached. So "**is this clinic
  OAP-registered?**" has no answer. The answerable question is "**does this clinic have a
  listed clinical supervisor?**" — and the pool's `disability_hook` wording ("OAP-registered",
  "OAP-approved provider") should be reworded accordingly on all three rows.
- **Absence from the list is NOT disqualifying**, and AccessOAP says so in terms —
  `https://www.accessoap.ca/providers/` (LOADED-OK, HTTP 200, 30,638b), verbatim:
  > "It is important to note that the **Provider List is voluntary for professionals to join**,
  > so not all professionals who are qualified to deliver core clinical services through the OAP
  > are included. Families can also work with other experienced and trained professionals who
  > choose not to join the list, as long as they meet the qualification requirements…"

  So the registry is **STRONG evidence for** a listing and **WEAK evidence against** an absence —
  the brief's registry rule, in this exact shape.
- **How to drive it (no browser, no search budget):** it is server-rendered WordPress. Results
  paginate at `https://oapproviderlist.ca/search/?pg=N`; the useful filter params are
  `service_provider=`, `description=`, `address=` + `distance=` (10/25/50/150 km),
  `services=`, `languages=`, `indigenous=`, `features=` (accepting new clients / offers virtual
  services / travels to remote areas). Matching is **fuzzy/OR**, not exact — a query returns the
  best matches first and then unrelated records, so read the FIRST record and ignore the tail.
- **AccessOAP ≠ the provider list.** `https://www.accessoap.ca/service-provider-list` **404s**
  (redirects to `/page-not-found`). AccessOAP (1-833-425-2445) is the care-coordination front
  door; the searchable directory is the separate `oapproviderlist.ca` site. Worth carrying both.
- **The registry's own qualification statement**, verbatim:
  > "It is recommended that families who use OAP funding, work with regulated and experienced
  > professionals who are listed on the OAP Provider List as they have met the OAP Provider List
  > qualifications as set by the Ministry of Children, Community and Social Services."

---

## O288 — Applied Behaviour Consulting — **RESOLVED, PROMOTE (highest confidence of the three)**

- **Site LOADED-OK:** `https://www.appliedbehaviourconsulting.com/` (HTTP 200, 216,918b), plus
  children `/autism-services` (200, 176,258b), `/funding` (200, 175,201b), `/faq` (200,
  174,077b), `/contact` (200, 179,195b). Plain `curl --compressed` + browser UA; no block.
  (`/our-team` **404s** — the nav item exists but the page does not.) Wix site, footer
  "**©2026 by Applied Behaviour Consulting**".
- **INDEPENDENT REGISTRY CONFIRMATION (test 1) —** `oapproviderlist.ca/search/?service_provider=Applied+Behaviour+Consulting`
  returns as its first record, verbatim:
  > "**Nicole Jacobs** — Accepting new clients — … Clinical Supervisor of Behaviour Services —
  > **Applied Behaviour Consulting** — **38 Auriga drive, Suite 218, Ottawa, ON, K2E 7Y8** —
  > appliedbehaviourconsulting.com/ — **+16135197533** — Languages: en"

  ⚠ **NEW FACTS the register lacks:** a named clinician (**Nicole Jacobs**), a **street address**,
  a **postal code**, and a live **"Accepting new clients"** flag. Register `contact` = "not
  stated", `urls` = "not stated". All now filled.
- **Disability hook / OAP posture, first-party verbatim** (`/funding`, LOADED-OK):
  > "Applied Behaviour Consulting is able to provide services using **Ontario Autism Program
  > (OAP) Funds for those who qualify**. Our Registered Behaviour Analysts are approved OAP
  > Providers. Check us out by searching Applied Behaviour Consulting at
  > https://www.oapproviderlist.ca"

  and, more precisely, on `/autism-services`:
  > "Applied Behaviour Consulting has **clinical supervisors on the OAP Provider list who are
  > qualified to supervise programming using core clinical OAP funding**."

  Note the careful wording — the *supervisors* are listed, and they *supervise* programming paid
  from core clinical OAP funding. That is the accurate framing for all three rows.
- **Regulatory hook:** "Applied Behaviour Consulting's Registered Behaviour Analysts are
  regulated by the **College of Psychologists and Behaviour Analysts of Ontario**" (cpbao.ca) —
  an independently checkable regulator, and a second registry route for any RBA in the pool.
- ⭐ **A GENUINELY NEW, CROSS-PROGRAM FACT worth escalating past this row** (`/funding`, verbatim):
  > "We're pleased to share that the **Canada Revenue Agency (CRA) now recognizes services
  > provided by Registered Behaviour Analysts (R.B.A.) as eligible medical expenses.** This means
  > that if you receive services directly from one of our R.B.A.s, you may be able to claim these
  > costs on your tax return… To qualify, your total eligible medical expenses for the year must
  > be above a certain threshold. We highly recommend keeping all your receipts…"

  The page cites the CRA "authorized medical practitioners for purposes of the medical expense
  tax credit" list. **This is a Layer 1 fact about the METC, not about this clinic** — every
  Ontario family paying privately for ABA is affected. Flagged for the parent: it belongs on the
  medical-expense / DTC programme rows, and it needs verifying against the CRA page itself (I did
  not load canada.ca — per memory it 403s WebFetch and needs the browser).
- **Catchment, in the source's own words** (`/contact`, LOADED-OK):
  > "**In center ABA Services available at 38 Auriga Drive, Nepean.** In home ABA Services
  > available in Ottawa and surrounding regions, including — **Gloucester, Vanier, Greely,
  > Metcalfe, Leitrim, Manotick, Nepean, Barrhaven, Kanata, Stittsville, The Glebe, Westboro,
  > Centrepoint, Bayshore, and more.** We also provide remote virtual services to **all of
  > Ontario**."
- **Ages: NOT PUBLISHED.** No age range appears on any of the five pages I loaded. The site says
  only "your child" / "individuals diagnosed with autism spectrum disorder". Register says "not
  stated" — **correct as-is, do not invent one.**
- **Fees: NOT PUBLISHED, and deliberately so** (`/faq`, verbatim):
  > "How much will it cost? **Costs will vary depending on the services and intensity required.
  > Please contact us for pricing inquiries.**"
- **Service posture worth a row's `route` field** (`/faq`, verbatim):
  > "The initial phone call will just take a few minutes. We will describe services, collect some
  > basic information and **send our waitlist application form**. When an appointment time
  > becomes available that matches your availability and preferred location we reach out to
  > schedule the initial assessment."
  > "Wait times… **for day time appointments are typically shorter with after school appointments
  > typically taking longer.**"
  > "Are parents required to participate? **In short, yes.** Parents are an integral part of
  > services and their involvement in sessions is essential to success."
  > "**No minimum number of service hours**" (homepage) — relevant to a family with a small
  > remaining OAP budget.
  Services listed: Autism · Executive Functioning · Communication Training · Feeding Support ·
  Sleep Training · Challenging Behaviour · Skill Building · Toilet Training · Remote Video.
- **Contact:** info@appliedbehaviourconsulting.com · **(613)-519-7533** ·
  **38 Auriga Drive, Suite 218, Nepean/Ottawa, ON K2E 7Y8**
- **Currency evidence:** "©2026" footer + a LIVE registry record flagged "Accepting new clients".
- **Confidence: HIGH** (was low-medium). **Already carried?** No — grep = 0.

---

## O289 — ABA Services Ottawa (Anita Stapert) — **RESOLVED, with a MATERIAL AGE CORRECTION**

- ⚠⚠ **CORRECTION — BOTH SIDES QUOTED. This is the most consequential single correction I found.**
  - **Register `ages`:** "**2–18**" (and `disability_hook`: "Sole-practitioner ABA services,
    8 years' experience, **ages 2–18**").
  - **The Ontario OAP Provider List record, verbatim:** "**Anita Stapert** — Accepting new
    clients — '**Working with children aged 2-7 in the Ottawa area primarily in home-based
    services.**' — Clinical Supervisor of Behaviour Services — Travels to Remote Areas — **ABA
    Services Ottawa**, Ottawa, Ontario — abaservicesottawa.com — **+16132187225**"

  **2–7, not 2–18.** A family with a 12-year-old routed here on the register's value would be
  turned away. The registry text is Stapert's own self-written provider blurb, so this is her
  claim about her own practice, not a third-party summary.
- **Independent registry confirmation (test 1):** the OAP Provider List record above — a
  Ministry-run directory, not the practice's own site. Phone matches the register's 613-218-7225
  exactly. **Also reveals a second affiliation the register lacks: "ABA Toronto,
  190 Shorting Rd, Toronto, Ontario, M1S 4A4, abatoronto.com, +14166131922"** — she practises
  under two banners. Flag: **do not author an "ABA Toronto" Ottawa row.**
- **Own site LOADED-OK:** `https://abaservicesottawa.com/` (HTTP 200, 18,980b — note
  `www.abaservicesottawa.com` **redirects** to the bare host; `abaservicesottawa.**ca**` does not
  resolve at all). Child `/service-locations` (200, 19,180b) and `/contact-us` (200, 19,707b)
  both LOADED-OK. ⚠ `/meet-the-team` and `/services` return **HTTP 404 with a 126KB / 19KB body**
  — a Squarespace 404 that renders like a page. **Byte-size is not proof of a page; I read the
  status AND the body.**
- **Catchment, in the source's own words** (`/service-locations`, verbatim):
  > "We service both the **Ottawa** community, as well as the **Cornwall** community with
  > **in-home services only. We do not offer centre-based services at this time.** Several
  > therapists are available with the potential of immediate service, pending availability."
  > "Please contact us if you'd like to discuss whether your area falls in our service catchment."

  Headings: "Ottawa and Surrounding Communities" · "Cornwall and Surrounding Communities".
  ⚠ Register `catchment` = "Ottawa" only. **Cornwall is missing** — and Cornwall is outside the
  12-area W1 scope, which is itself worth knowing.
- **Currency evidence — a first-party, hand-edited, dated-in-substance banner** appearing on
  every page, verbatim:
  > "**I have a little bit of availability in Ottawa South and Orleans only!** Sessions to be
  > discussed."

  That is a sole practitioner updating her own capacity notice — strong evidence of current
  operation, and operationally the most useful line on the site (the practical catchment right
  now is **Ottawa South and Orléans**, narrower than "Ottawa"). Corroborated by the registry's
  "Accepting new clients" flag.
- **Service model, verbatim** (homepage): "A **Board Certified Behaviour Analyst (BCBA)** provides
  behavioural support services using the principles of Applied Behaviour Analysis (ABA)… ABA
  therapists will work with your child one-on-one and program oversight will be provided by a
  qualified and experienced Senior Therapist. **Contact us today to set up a free of charge
  appointment** to get help for your child with Autism."
  `/contact-us`: "**CONTACT US TO SET UP YOUR FREE INITIAL CONSULTATION TODAY!**"
- **Contact:** **anita@abaservicesottawa.com** · **1 613 218 7225** (register had the phone only;
  the email is new).
- ⚠ **NO OAP claim appears anywhere on her own site.** I grepped all three loaded pages for
  "OAP" — zero hits. The OAP link is established **only** by the Ministry's registry, not by the
  practice. Worth stating plainly on the row rather than implying she advertises it.
- **Fees: NOT PUBLISHED.**
- **Confidence: HIGH** on identity/catchment/ages; **MEDIUM** on fee posture (unpublished).
  **Already carried?** No — grep `Stapert` = 0.

---

## O287 — MC Behavioural Services — **RESOLVED, and the register's implied domain was WRONG**

- ⚠ **The reason pass 1 could not load it: the spelling.** The org calls itself "MC
  **Behavioural** Services" but its domain drops the *a*: **`mcbehaviourservices.com`**
  ("behaviour", not "behavioural"). I burned four DNS failures on the intuitive guesses —
  `mcbehavioural.ca`, `mcbehaviouralservices.com`, `www.mcbehavioural.ca` and
  `appliedbehaviourconsulting.ca` **all fail to resolve**. Its *email* uses the long spelling
  (`mcbehaviouralservices@gmail.com`), which is what makes the guess so tempting. **This is the
  one item on my list where a WebSearch was genuinely load-bearing** — the domain is not
  derivable from the name.
- **Site LOADED-OK, plain curl, no block:** `https://mcbehaviourservices.com/` (HTTP 200,
  208,242b) plus `/about-us/` (200), `/contact-us/` (200), `/faqs/` (200, 186,948b),
  `/our-team/` (200, 188,209b), `/respite-services-ottawa/` (200, 197,211b).
  **`wp-json/wp/v2/pages` (HTTP 200) enumerated all 23 pages with `modified` dates** — the newest
  substantive edits are **2026-05-06** (`/aba-autism-therapy-ottawa/`) and **2026-05-02**
  (`/our-team/`). Footer "**© 2026 MC Behavioural Services**".
- **Contact — register's phone CONFIRMED, everything else NEW:**
  **+1 (613) 920 1651** ✓ (register: 613-920-1651 — matches exactly) ·
  **900 Greenbank Rd, Nepean, ON K2J 4P6** · mcbehaviouralservices@gmail.com ·
  info@mcbehaviouralservices.com ·
  **Business hours: Mon–Fri 09:00–19:00, Sat 09:00–16:00, Sun closed.**
  Register had `urls: not stated`, and only the bare phone.
- ⚠ **CORRECTION to `ages` (both sides quoted).** Register: "**not stated**". The site's own H1
  and lede, verbatim:
  > "MC Behavioural Services | Autism Services Ottawa — Expert Applied Behaviour Analysis (ABA)
  > Therapy Ottawa **for Children, Youth & Adults**"
  > "We provide compassionate, evidence-based autism services ottawa for individuals with
  > **Autism Spectrum Disorder (ASD), ADHD, and developmental challenges.**"

  **Children, youth AND adults** — materially wider than the other two, both of which are
  child-only. That matters: OAP funding stops at 18, so an adult-serving ABA provider is a
  distinct and scarce thing in the landscape. It also widens the *condition* hook beyond autism
  to **ADHD**.
- **OAP posture — first-party claim, verbatim** (homepage and `/faqs/`):
  > "**As registered OAP (Ontario Autism Program) approved services providers**, we help Ottawa
  > families access the support and funding they need…"
  > "At MC Behaviour Services, we **help families apply for and navigate the Ontario Autism
  > Program (OAP)**. Our team supports you through each step — from understanding eligibility to
  > completing the required forms — so you can access the funding your child needs."
  > (FAQ) "Who are the supervisors? Our clinical team includes **Dr. Jeff Sherman and
  > Dr. Munazza** as supervisors. **Rafia Irum serves as the Clinical Director.** All team
  > members are OAP-approved. **Both supervisors are OAP providers and have signed the necessary
  > insurance documentation.**"
  > "Are the services covered by OAP funding? **Yes**, our services are covered by OAP funding."
- **INDEPENDENT REGISTRY CHECK (test 1) — partially confirms, with an important nuance.**
  Querying `oapproviderlist.ca` for the **organisation** "MC Behavioural Services" returns
  **nothing matching** (the fuzzy search returns unrelated Oshawa/Mississauga records). Querying
  the two named supervisors returns both, verbatim:
  > "**Jeff Sherman** — Accepting new clients — Clinical Supervisor of Behaviour Services —
  > **Self Employed** — **290 Picton Ave, Ottawa, ON, K1Z 8P8** — **+16137910280** — Languages: en"
  > "**Munazza Tahir** — **Not accepting new clients** — Clinical Supervisor of Behaviour
  > Services — **Self Employed** — Ottawa, Ontario — **+16138830613** — Languages: **ur**, en"

  **So the clinic's claim is true at the clinician level and unverifiable at the org level** —
  both supervisors are on the Ministry's list, but registered as **"Self Employed"**, with their
  own addresses and phones, **not affiliated to MC Behavioural Services in the registry**. Given
  AccessOAP's "voluntary to join" statement, that is **not** evidence against the clinic; it is
  evidence that the affiliation field was left unfilled. **Record it as: two OAP-listed clinical
  supervisors, listed independently.** Do not write "MC Behavioural Services is OAP-registered".
  ⚠ Also note Munazza Tahir is flagged **"Not accepting new clients"** on the registry while the
  clinic's site advertises openly — a real intake risk for a family.
- **Team, named** (`/our-team/`, LOADED-OK): Rafia Irum (Clinical Director) · **Jeff Sherman**
  (Clinical Supervisor | OAP Provider, BSc MA PhD – Clinical Psychologist, RBA) · **Munazza
  Tahir** (Clinical Supervisor | OAP Provider, PhD, BCBA, **RBA (Ont.)**) · Lubna Shezad and
  Johna Magno (Senior Therapists) · Samya Khurram and Chantal Woodcock (Behaviour Therapists,
  RBT 40-hr) · **Samantha Berardesca, Speech-Language Pathologist (SLP)** · Mariceli Castaño
  (Coordinator). An in-house SLP means **two** of the three OAP core-clinical disciplines under
  one roof — genuinely useful to a family spending an OAP budget.
- **Services, as published:** One-on-One ABA (in-home, in-centre, virtual) · **Respite Services**
  (in-centre, in-community, in-home) · Social Skills Group Therapy · **Art Therapy** ·
  Counselling (individual + family; "mental health services for all ages", "trauma-informed
  care") · Parent Training & Coaching · **Comprehensive Autism Assessments** ·
  **Summer Camp** and **March Break Camp** (dedicated pages, `/summer-camp-ottawa/` modified
  2026-04-22, `/march-break-camp-ottawa/` modified 2026-04-13).
  ⭐ **Respite + camps + art therapy is not what the pool has this row down as.** The register's
  `disability_hook` says only "OAP-registered, in-home/virtual/in-centre ABA". **Respite care and
  school-break camps for autistic children are a caregiver-facing offer a family would search
  for by name**, and they are the highest-value part of this row.
- ⚠ **A published EXCLUSION worth carrying** (`/faqs/`, verbatim):
  > "Who can attend the social skills group? Our social skills groups are designed for
  > **high-functioning children who can maintain conversations, follow group instructions, and do
  > not exhibit significant behavioral concerns.**"

  Exactly the brief's measured trap — the title says "social skills", the eligibility prose
  excludes the children most families are asking about.
- **Bilingual:** English and French.
- **Fees: NOT PUBLISHED** on any loaded page.
- **Currency evidence:** wp-json `modified` dates clustering Mar–May 2026, a "🎉 Summer Camp
  Ottawa – Sign Up Today!" banner, © 2026 footer, and two LIVE Ministry registry records for its
  supervisors.
- **Confidence: HIGH** on existence/contact/services; **MEDIUM** on the org-level OAP claim
  (clinician-level only). **Already carried?** No — grep `MC Behavioural` = 0.

---

## O293 / O294 — Tourette — **BOTH RESOLVED. They are NOT the same body, and one of them is dead.**

### O293 "Tourette Canada — Ottawa Chapter" — **DOWNGRADE TO ABSENCE. The chapter no longer exists.**

- ⚠ **CORRECTION (both sides quoted).** Register `disability_hook`: "**National body's local
  chapter, holds 'regular meetings and events in the Ottawa area'**", sourced from
  eMentalHealth.ca / champlainhealthline.ca / 211ontario.ca / an X account. **Tourette Canada's
  own live site has no chapters at all.**
- **Method — own-site leg, complete, plus a registry.** `https://tourette.ca/` LOADED-OK
  (HTTP 200, 259,381b; `www.tourette.ca` 301s to the bare host).
  **`tourette.ca/wp-json/wp/v2/pages?per_page=100` (HTTP 200) returned the ENTIRE 36-page site.**
  There is **no chapters page, no Ottawa page, and no chapter directory** in those 36 pages.
  `https://tourette.ca/chapters/` returns **HTTP 404**.
- **Registry corroboration of WHEN it went:** Wayback CDX on `tourette.ca/chapters*` shows
  `chapters.php` returning **HTTP 200 from 2007 through 2009-03**, then **HTTP 404 from
  2011-07 onward** (and a typo'd `chapters.ph` 404ing through 2013). **The chapter model was
  retired between 2009 and 2011.** The third-party listings pass 1 relied on are ~15 years stale.
  This is the brief's "a live-looking page for a programme that quietly ended", inverted — here
  it is live-looking *index records* for a body that ended.
- **What Tourette Canada actually offers now** — `https://tourette.ca/programs-services/support-groups/`
  (LOADED-OK, HTTP 200, 196,045b; wp-json `modified` **2026-08-13**, eight days ago). It is
  **four national VIRTUAL groups run from a Brampton head office**, verbatim:
  > "**Moms of Children with Tourette Syndrome** — …for moms who have children, **of any age**,
  > living with Tourette Syndrome… every Monday at … 8pm EST"
  > "**Adults with Tourette Syndrome** — …any adult living with Tourette Syndrome… every Tuesday
  > night at … 8pm EST… connect with other adults **throughout Canada**"
  > "**Youth Hangout (13-18)** — a safe, encouraging, fun and educational group for youth
  > **between the ages of 13 and 18**… every Wednesday night at … 8pm EST"
  > "**General Tourette Support Group** — **Anyone and everyone across Canada is welcome (people
  > with tourette, caregivers, parents, any age)** — Every third Tuesday of the month (**without
  > fail for more than 25 years**) at … 7:30pm EST — Email Tourette Canada Administration at
  > admin@tourette.ca for the Zoom link"

  **Head Office: Tourette Canada, 5 Nevets Road, Brampton, Ontario L6T 5T · 905-673-2255 ·
  1-800-361-3120 · admin@tourette.ca · 9am–5pm EST. "Copyright © 2026 Tourette Canada".**
- **PROPOSED DISPOSITION CHANGE:** O293 should stop being "Ottawa Chapter" (a body that does not
  exist) and become, if anything, a **province-wide/national virtual-support row** — which per
  the brief is a federal/provincial body already-carried question, not a local Ottawa row. The
  **Ottawa-specific** claim is a **verified absence**: grain = *a Tourette Canada chapter in
  Ottawa*; method = the org's own complete wp-json page enumeration + a 404 on `/chapters/` +
  Wayback CDX dating the disappearance to 2009–2011; source = tourette.ca itself.
  Two other pages have real Ottawa-relevant content and are dated: `/camp-stic-together/`
  (modified 2026-04-23) and `/fundraise/trek-for-tourette/` (2026-05-06) — **not checked for an
  Ottawa location; flagged.**

### O294 "Tourette Ottawa Connection" — **REAL, ACTIVE, and it is the successor. Its site is TEMPORARILY DOWN, not dead.**

- **`tsottawa.com` is Tourette Ottawa Connection's domain.** This settles the register's open
  question ("whether tsottawa.com is still the live site for the 2023 organisation or a stale
  domain"). **Both**, in a sense: the domain dates to **2006** (it was the old chapter's) and now
  carries the 2023 organisation. Same domain, different body.
- ⚠ **The site is DOWN RIGHT NOW, and that is a CLIENT-INDEPENDENT ORIGIN FAILURE, not a block
  and not a dissolution.** Three different clients, all failing the same way:
  `curl --compressed` + browser UA → **HTTP 502, 0 bytes**; a second bare curl → 502;
  `r.jina.ai` → **HTTP 422, "AssertionFailureError: Unexpected empty file"**. A zero-byte 502 is
  a broken origin. **Per the brief, the next step is a registry, not another domain probe.**
- **REGISTRY VERDICT — Wayback CDX (`web.archive.org/cdx/search/cdx?url=tsottawa.com*`): the site
  was serving HTTP 200 as recently as `20260518190000` (11,267 bytes), with 200s also at
  2026-04-17 (10,610b) and 2026-02-12 (8,133b) — and the byte count is GROWING, i.e. it was being
  actively developed.** Pass 1's "site is down" is therefore **a transient outage of a live
  organisation's site, not evidence of anything**. I loaded the 2026-05-18 capture in full
  (`https://web.archive.org/web/20260518190000id_/https://tsottawa.com/`, HTTP 200, 12,696b).
- **Identity + the decisive claim, verbatim from that capture:**
  > "**Established in 2023**, the **Tourette Ottawa Connection stands as the sole local
  > organization dedicated to serving the community.** Our commitment is to heighten awareness
  > and offer continuous support to individuals and families affected by **Tourette Syndrome and
  > Tic Disorders**."
  > "Tourette Ottawa Connection is a **non-profit organization** dedicated to offering assistance
  > and inspiration to individuals impacted by **Tourette Syndrome, Tic Disorders, and related
  > conditions**… through initiatives focused on **Awareness and Support**."

  **"the sole local organization"** is TOC's own claim that no Tourette Canada Ottawa chapter is
  operating — independently consistent with what I found on tourette.ca. **O293 and O294 are
  two different bodies, and O294 is the live one.** Not a merger, not a rename: an independent
  successor that filled the gap left when the chapter model was retired.
- **Ages: ALL AGES, stated indirectly** — "support groups **for all ages**", and the support
  meeting is "**open to all**". Not a numeric range, but an explicit non-restriction.
- **Disability hook + what it actually does**, verbatim (its four numbered initiatives):
  > "01 Raise Awareness and Cultivate Social Acceptance… 500+ People Reached
  > 02 **Educate Professionals** for Comprehensive Support — 'We equip professionals… Our
  > training sessions reach **healthcare providers, educators, and community members**' — 50+
  > Professionals Trained
  > 03 **Provide Support, Hope, and Resources Locally** — 'we offer **virtual and in-person
  > discovery sessions, support groups for all ages, and maintain a multilingual resource
  > library**' — 100+ Families Supported
  > 04 Empower the Community through Advocacy — 25+ Advocacy Campaigns"

  ⭐ "**Educate Professionals**… reach healthcare providers, **educators**" — a school-facing
  in-service offer, which is what an Ottawa parent fighting a school accommodation actually
  needs. The register has none of this (`disability_hook` was one generic sentence).
- **CURRENCY EVIDENCE — two dated, located, in-person events**, verbatim:
  > "**Support Meeting** — Support Group — **Free** — 'The session is **free of charge and open
  > to all**. It offers a welcoming space to connect with others who share similar experiences…'
  > — **Date: Tuesday, March 24, 2026, 7:00 – 8:30 PM** — **Location: Royal Ottawa Hospital,
  > 1145 Carling Ave, Room 1425**"
  > "**Tic Toc Walk** — Community Event — Free — **Date: May 16th, 2026, 10:00 AM – 1:00 PM** —
  > **Location: Andrew Haydon Park, 3127 Carling Ave, Ottawa, ON**"
  > "Walk with us on **May 16th, 2026** to help raise funds to send children with Tourette
  > Syndrome to **Camp Maple Leaf** this summer… **Every $1,200 we raise sends a child with
  > Tourette syndrome to camp. So far we've raised: $11,703.**"

  ⭐ **The Camp Maple Leaf sponsorship is a real, named, dollar-denominated benefit** — TOC pays
  ~$1,200 per child to send an Ottawa child with Tourette's to a specialised summer camp
  (`campmapleleaf.ca`, linked). **That is a fundable place at a camp, i.e. exactly the kind of
  charity/non-cash disability benefit the census memo says gov maps miss.** Not in the register.
  There is also a live Stripe donation link (`donate.stripe.com/…`), a further liveness signal.
- **People + independent corroboration:** founding member **Jill Bobula**, who published a public
  LinkedIn commentary on the **BAFTA** Tourette controversy dated in the site's news block
  **February 24, 2026** — and **Tourette Canada published its own statement on the same
  controversy on 2026-02-24** (`tourette.ca/tourette-canada-bafta-statement/`, wp-json modified
  **2026-02-24T14:51:40**). Two independent bodies reacting the same week; that dates TOC's
  activity against a third party.
  Named sponsors on the page: **Larry O'Brien** (former Mayor of Ottawa), Deanna & Ken Fleck,
  Desjardins, Lowe-Martin, Myers Cadillac, Penney Reid, Heidelberg, Water Inspection.
- ⚠⚠ **DO NOT SHIP THE PHONE NUMBER ON THAT PAGE.** The contact block reads
  "**Phone: (613) 555-0123**". **555-01xx is the reserved fictional-number block** — it is
  unreplaced template placeholder text, not a real line. The only real contact on the page is
  **info@tsottawa.com**, plus "Location: Ottawa, Ontario". A row shipping (613) 555-0123 would
  hand a caregiver a dead number and burn the trust the whole product runs on.
- **Confidence: HIGH** on existence, mission, ages, currency and the O293/O294 distinction;
  **MEDIUM** on present-day reachability (site 502 today; email unverified).
  **Proposed disposition: PROMOTE from LEAD to VERIFY-FIRST**, with two named checks for the
  parent — (a) does `tsottawa.com` come back, and (b) a real phone number.
- **Already carried?** No — grep `tourette` = 0 in both data files.

---

## O046 — CISS age ceiling — **DOWNGRADED. The "0 to 12" is UNQUOTABLE on any page I could load.**

**Verdict: the ceiling is a search-engine summary artefact. Five candidate pages loaded; not one
of them states an age.**

- ⚠ **CORRECTION (both sides quoted).** Register `ages`: "**City's search-indexed description
  says '0 to 12 years of age'**; own-site text does not restate an age cap explicitly beyond
  'licensed child care programs'." I re-ran that WebSearch and got the same summary sentence back
  ("CISS can help all licensed child care programs in Ottawa for children **0 to 12 years of
  age**") — **and then failed to find it on any of the pages the search returned.** A search
  summary that reproduces itself is not a second source.
- **What I loaded, and what each actually says:**
  1. `https://www.afchildrensservices.ca/childrens-inclusion-support-services/` — **LOADED-OK**
     (HTTP 200, 22,933b). **No age.** Scope sentence, verbatim: "Children's Inclusion Support
     Services (CISS) provides support, **in English and in French**, to licensed child care
     programs (nursery schools, child care centres and home child care agencies) to promote the
     inclusion of children with special needs **within the City of Ottawa**."
  2. **`https://www.afchildrensservices.ca/childrens-inclusion-support-services/eligibility-criteria/`
     — LOADED-OK (HTTP 200, 19,003b). THE ELIGIBILITY PAGE. NO AGE ANYWHERE.** This is the page
     that would carry a ceiling if one existed. Verbatim, in full:
     > "In order to gain access to CISS services, **a child must be attending licensed child care
     > and have demonstrated at least one of the following**: a significant generalized cognitive
     > delay · a physical condition which carries substantial risk for prolonged delays in
     > development · a significant developmental delay in **at least two** of the following areas
     > of development: expressive speech/communication, receptive language, social/emotional,
     > self-help, fine motor, gross motor · an identifiable syndrome which is likely to have a
     > significant detrimental effect on development and which carries a risk for later delays.
     > **Eligibility for CISS services is dependent upon verification from objective
     > psychological and/or medical findings. The allocation of all CISS services is based on
     > availability of funds** and is provided in licensed child care programs."
  3. `…/referral-process-and-forms/` — **LOADED-OK** (HTTP 200, 19,791b). **No age.**
  4. `https://ottawa.ca/…/special-needs-child-care/inclusion-support-children-special-needs` —
     **LOADED-OK via `r.jina.ai`** (HTTP 200). **No age.**
  5. `https://ottawa.ca/…/child-care-service-providers/inclusion-support-children-special-needs`
     — **LOADED-OK via `r.jina.ai`** (HTTP 200). **No age.**
- **What the pages DO say in place of an age — and it is BETTER than an age**, because it is the
  actual gate:
  - **The gate is enrolment, not birthday:** "a child must be **attending licensed child care**".
  - **The CCEYA definition, quoted by BOTH the City and Andrew Fleck**, verbatim from ottawa.ca:
    > "The Child Care and Early Years Act, 2014 defines a child with special needs as: A child
    > whose cognitive, physical, social, emotional or communicative needs, or whose needs relating
    > to overall development, are of such a nature that additional supports are required for the
    > child."
  - ⭐ **The no-diagnosis rule, verbatim from ottawa.ca — the single most useful sentence here:**
    > "**A child does not require a diagnosis to be considered a child with special needs or to
    > receive inclusion support in a licensed child care program.**"

    Note this sits in tension with Andrew Fleck's own eligibility page, which says eligibility
    "is dependent upon **verification from objective psychological and/or medical findings**".
    **Both sides quoted.** The funder says no diagnosis needed; the operator says objective
    findings required. Most likely the City's line covers *inclusion support generally* and
    Fleck's covers *CISS's own funded allocation* — but I did not settle it and I am not going to
    assert a reconciliation. **Flagged: this is a real, family-facing contradiction between funder
    and operator, and it is the kind of thing a caregiver gets wrong-footed by.**
  - **Cost, verbatim (ottawa.ca):** "The City partners with several community organizations to
    support the inclusion of children with special needs in licensed child care **at no
    additional cost to families**."
  - **Route, verbatim (ottawa.ca):** "Families are invited to share information about their
    child's special needs when they apply for child care by filling out the **special needs
    section of their child's Child Care Registry and Waitlist (CCRAW) application.**"
    And (Andrew Fleck): "**Referrals can be made to CISS by families, referring agencies or
    licensed child care programs, with written parental consent.**" ⚠ The register's `route` says
    "**not a family application**" — the operator's own page says **families CAN refer directly.**
    Correction, both sides quoted.
  - **Funding source, verbatim (ottawa.ca):** "The **Ministry of Education** provides **Special
    Needs Resource funding** to the City. This funding helps support the inclusion of children
    with special needs in licensed **CWELCC-enrolled** child care programs."
- **RECOMMENDATION:** set `ages` to what is provable — **"no age range published; the gate is
  enrolment in a licensed child care programme in Ottawa"** — and drop "0 to 12". (An inference
  that licensed child care in Ontario runs to about 12 is available, but the brief forbids
  inferring an eligibility fact from a URL path or a category, and this is the same move.)
- **NEW contacts + surfaces found while resolving this** (register has none of these):
  - **`cissintake@afchildrensservices.ca`** (the referral-forms page) AND
    **`intake-ciss@afchildrensservices.ca`** (the landing page) — **two different intake
    addresses on two pages of the same site.** Register carries only `ciss@afchildrensservices.ca`.
  - `ciss-sije@afchildrensservices.ca` (Meghan Scott) · `tmatte@afchildrensservices.ca`
  - **Ginette Bédard — Intake Coordinator**, 613-736-1913 ext. 231, 700 Industrial Ave., Suite
    600, Ottawa K1G 0Y9 (register spells her "Ginette Bedard"; the site uses **Bédard**).
  - **A public newsletter at `www.cissnewletter.ca`** (sic — the site's own typo, "newletter"),
    the **"ACCESS Inclusion" website**, and **"Inclusion Ottawa" on Facebook and Instagram.**
  - A **lending library**: "Access to a comprehensive **Resource Library** which includes
    materials, books, **book kits, disability awareness kits** as well as **toys, equipment** and
    other resources are available to child care programs **and parents/guardians**." ⭐ Explicitly
    open to parents — a free equipment-and-materials loan a family can use directly.
  - The three CISS roles, named: **Resource Consultants · Behaviour Consultants · Inclusion
    Facilitators**, plus **Enhanced Staff Support Funding** to the programme (not the family).
  - ⚠ **A naming discrepancy worth one line:** ottawa.ca says inclusion staff develop an
    "**Individual Support Plan**" AND that Resource Consultants develop a "**Program Inclusion
    Plan**"; Andrew Fleck's page says the Resource Consultant "facilitates the development of a
    functional **Collaborative Inclusion Plan**". Three plan names across two sites.
- **The other two City inclusion partners (from ottawa.ca, LOADED-OK) — worth pool rows:**
  - **Inclusion Pedagogist (IP) Program**, available at **Centre éducatif La Clémentine ·
    Children's Village of Ottawa-Carleton · City of Ottawa Municipal Child Care Centres ·
    Inuuqatigiit Centre for Inuit Children, Youth and Families · Makonsag Aboriginal Head Start ·
    Services à l'enfance et à la famille La Coccinelle · YMCA of the National Capital Region.**
  - ⭐ **CHEO Access Team** — verbatim: "The Access Team at CHEO acts as a **central point of entry
    for families**. As an **Ontario SmartStart Hub**, the team helps connect children and youth
    with the right developmental, rehabilitation and complex health services in their community.
    Families can **self-refer online**."
    (`https://www.cheo.on.ca/en/clinics-services-programs/access-team.aspx`, linked from
    ottawa.ca; **NOT loaded by me**.) **A self-referable SmartStart Hub is a top-tier routing row
    for Ottawa** — flagged for the parent.
- **Confidence: HIGH** that the ceiling is unquotable (five pages, two independent domains, the
  dedicated eligibility page among them). **Already carried?** No — grep `andrew fleck` = 0.
