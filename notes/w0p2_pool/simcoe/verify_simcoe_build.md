# Simcoe build verification — the six-test pass (W0 Part 2)

**Verified live 2026-08-20.** Every URL status recorded below is today's status, not the sweep's.
Where a fact moved, the move is stated, not smoothed over. **No `data/` edits, no prompt edits, no
script edits were made by this session** — this file is the build spec a later gated session applies.

**Inputs.** `notes/w0p2_pool/simcoe/simcoe_pool.csv` (348 candidates, S001–S348) ·
`notes/dossiers/simcoe.md` (incl. §9h the coordinator's ruling and the enumerated residue, and §4b
the two structural findings) · `notes/w0p2_pool/simcoe/00_corrections.md` ·
the ADJ rulings in `00_orchestrator_adjudications.md` — **ADJ-13** (hospice scope: illness alone is
not a disability hook), **ADJ-15** (Chigamik ships, *with a condition that is actioned in §3 below*),
**ADJ-16** (Matthews House resolves IN; tally corrected at close-out to **1 SHIP · 3 OUT · 1 PHONE**
— Hospice Huronia was never OUT).

**Scope of this pass.**
1. Six-test verification of every proposed SHIP, in four clusters (§1).
2. **The 17-row catchment fix** — a per-row edit spec, both sides quoted, tiered by how settled it is (§2).
   **It is 16 after verification, and 15 of the 16 are now settled rather than open.**
3. The Empower Simcoe `supportyourway.ca` stale-route correction (§3), and the Chigamik spec that
   discharges ADJ-15's condition (§3b).
4. Simcoe's five grid disposition lines (§4).
5. The phone ledger — **PHONE stays PHONE** (§5): the close-out's ranked four, plus 38 cluster
   additions, each an exact question with a number. **Nothing on it was allowed to hedge a row.**
6. What this pass changes about the sweep's own conclusions (§6) and the method findings it produced
   for the runbook (§7).

**The bar.** Six tests, each one quoted from the source: **entity · URLs loaded today · catchment at
the right grain · in-population match with quoted eligibility prose · contact · current operation.**
A title is not eligibility. A directory listing is not currency. **Low confidence is not a ship.**

**The rules this wave measured and enforces here.** Quote both sides · timestamp every negative disk
claim · registries ≠ currency · a 200 counts only when verified by body (proxies serve fake-200
Cloudflare interstitials) · **name the grain of every absence** — the `nsmhealthline.ca` Central-side
exclusion is live, so any "county-wide" claim must name its source's grain · strikes never hedge rows
(omit the fact, do not write "may" into a row) · future-dated facts must be phrased true in **both**
windows · low ≠ ship.

---

# §0. Verdict summary

**165 records carried a SHIP disposition into this pass** (the dossier's headline count is 158; the
difference is the qualified SHIPs — *"SHIP (as a correction)"*, *"SHIP + PHONE"* and so on — which are
verified here rather than dropped on a formatting technicality). **Every one got all six tests.**

**Movement: 106 of 165 = 64%.** The brief expected ~25%. **The expectation was low by a factor of
two and a half**, and the reason is visible in the per-cluster split: the two clusters built mostly on
**operator pages** (municipal, 35%) moved least, and the two built substantially on **directory
records** (providers 66%, county 61%) moved most. Cluster C states it outright: *"Not one candidate
arrived with all six tests already met from an operator source; 12 rested on directory-only
eligibility, cost or contact."* **Registries ≠ currency is not a style rule — it is the single
largest source of movement in this wave.**

| cluster | scope | n | status |
|---|---|---:|---|
| A | County / CMSM + council layer, SMDHU, meals axis, Indigenous block | 38 | ✅ **15 BUILD-PROGRAM · 8 BUILD-PROVIDER · 12 DEPTH-EDIT · 1 REJECT · 1 PHONE · 1 OPEN — 23 moved (61%)** |
| B | Municipal layer — 18 municipalities incl. Barrie and Orillia | 40 | ✅ **32 BUILD-PROGRAM · 4 DEPTH-EDIT · 3 REJECT (duplicates) · 1 ALREADY-SHIPPED · 6 PHONE · 1 OPEN — 14 moved (35%)** |
| C | Providers and agencies | 50 | ✅ **11 BUILD-PROVIDER · 21 BUILD-PROGRAM · 4 DEPTH-EDIT · 5 REJECT · 3 PHONE · 4 OPEN · 2 ALREADY-SHIPPED — 33 moved (66%)** |
| D | Francophone + SEAC + institutions-as-providers + the library axis | 37 | ✅ **28 BUILD-PROGRAM · 5 BUILD-PROVIDER · 3 DEPTH-EDIT · 1 PHONE · 0 REJECT — 36 moves across 22 candidates (59%)** |

---

# §1. Six-test verification, by cluster

Each cluster's verification is reproduced in full below, as its verifier wrote it — the evidence is
the deliverable, and summarising it would lose the quotes the build session needs.

## §1A. Cluster A — County / CMSM + council layer · SMDHU · provincial-local corrections · meals axis · Indigenous block

### VERIFIER A — Simcoe build verification: the County / CMSM + council layer, SMDHU, provincial-local corrections, meals axis, Indigenous block

**Verified 2026-08-20.** 38 candidates, all proposed SHIP by the register. Every URL below was loaded by me on 2026-08-20 and the **body** was read (no status is recorded from a HEAD or a proxy). Method for HTML: `curl --http1.1 --compressed -L` with a desktop UA, body extracted locally; PDFs extracted with `pypdf`; bot-blocked hosts retried in a real browser (Chrome).

---

#### 1. Verdict summary

| Verdict | n | Items |
|---|---|---|
| **BUILD-PROGRAM** | 15 | S023 · S072 · S073 · S074 · S075 · S084 · S087 · S088 · S095 · S137 · S138 · S243 · S244 · S245 · S246 |
| **BUILD-PROVIDER** | 8 | S091 · S092 · S093 · S122 · S123 · S126 · S136 · S247 |
| **DEPTH-EDIT** | 12 | S082 · S083 · S085 · S086 · S094 · S128 · S131 · S133 · S139 · S140 · S160 · S169 |
| **REJECT** | 1 | S265 (CT Link — funding ended 2026-04-01) |
| **PHONE** | 1 | S242 (BNFC Life Long Care — no dated evidence of current operation) |
| **OPEN** | 1 | S099 (COHB — the County page and the June-2026 council report disagree) |
| **Total** | **38** | |

**Twelve of the 38 moved on verification.** The register proposed 38 SHIPs; 1 is dead, 1 is unsettled, 1 needs a call, and 12 that it filed as new BUILDs are edits to rows we already carry.

---

#### 2. URL load status — all dated 2026-08-20

##### 2a. County of Simcoe (simcoe.ca)

| URL | Status today |
|---|---|
| `https://simcoe.ca/residents/housing/housing-retention-program/` | **200 LOADED-OK** (body read) |
| `https://simcoe.ca/residents/ontario-works/programs/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/ontario-works/benefits/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/ontario-works/financial-assistance/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/ontario-works/contact/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/ontario-works/apply/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/housing/access-to-housing/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/housing/affordable-housing-programs/` | **200 LOADED-OK** (needs `--compressed`; a plain fetch returns an undeclared-brotli body that reads as binary) |
| `https://simcoe.ca/ontariorenovates` | **301 → `/residents/housing/affordable-housing-programs/#OntarioRenovates`**, then 200 |
| `https://simcoe.ca/wp-content/uploads/2025/07/Application-Package-Ontario-Renovates-Repairs-2025-2026-fillable.pdf` | **200 LOADED-OK** (application/pdf, 1,131,418 bytes, 13pp, extracted) |
| `https://simcoe.ca/childcare/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/children-services/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/children-services/early-intervention/` | **200 LOADED-OK** (**not in the register — this is where the "Services are free" sentence lives**) |
| `https://simcoe.ca/residents/children-services/early-intervention/contacts/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/children-services/early-intervention/services/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/seniors/adult-day-programs/` | **200 LOADED-OK** |
| `https://simcoe.ca/simcoe-county-coordinated-access/` | **200 LOADED-OK** |
| `https://simcoe.ca/residents/social-services/about/` | **200 LOADED-OK** (carried `loc_county_simcoe_social.overview_url` — still live) |
| `https://simcoe.ca/government/clk/municipal-partners/` | **200 LOADED-OK** — **the catchment statement is here** |
| `https://simcoe.ca/a-z-services/` | **200 LOADED-OK** — **no "Ontario Renovates" entry in the A–Z index** |
| `https://simcoe.ca/government/commonly-requested-bylaws/` | **200 LOADED-OK** — no tax-relief by-law listed |
| `https://simcoe.ca/residents/housing/ontario-renovates/` | **404** (a guessed path; the real one is the `#OntarioRenovates` anchor above) |
| `https://simcoe.ca/government/clk/bylaw/` | **404** |
| `https://service.simcoe.ca/communityhousing/s` | **200 LOADED-OK** (Salesforce SPA; no service-area text in the served HTML) |
| `https://simcoe.civicweb.net/document/161054/CCW%202026-182…pdf` | **200 LOADED-OK** (application/pdf, 62,856 bytes, 6pp, extracted) |

##### 2b. Health unit, provincial-local, employment

| URL | Status today |
|---|---|
| `https://www.simcoemuskokahealth.org/HealthUnit/About/Contact/Locations-and-Hours` | **200 LOADED-OK** |
| `https://www.simcoemuskokahealth.org/HealthUnit/About/Contact.aspx` | **200 LOADED-OK** |
| `https://www.simcoemuskokahealth.org/HealthUnit/About/HealthUnitProfile` | **301 → `/HealthUnit/About/Profile`**, 200 LOADED-OK |
| `https://www.simcoemuskokahealth.org/HealthUnit/Services/HealthyBabiesHealthyChildren.aspx` | **200 LOADED-OK** (footer "Updated: August 5, 2026") |
| `https://www.simcoemuskokahealth.org/Topics/Dental/Dental-Clinics` | **200 LOADED-OK** |
| `https://www.simcoemuskokahealth.org/Topics/Dental/FinancialHelp.aspx` | **200 LOADED-OK** |
| `https://www.simcoemuskokahealth.org/Newsroom` · `/BoardofHealth/BoardMeetings/BoardMeetingSchedule` | **404** (guessed paths; the live nav labels exist but under different slugs) |
| `https://ontariohealthathome.ca/community-care/school-supports/school-support-services/` | **200 LOADED-OK** |
| `https://ontariohealthathome.ca/services/school-health-support-services/` | **301 → `/document/school-health-support-services-fact-sheet/`**, 200 |
| `https://ontariohealthathome.ca/region/central/` · `/region/north-simcoe-muskoka/` | **200 LOADED-OK** |
| `https://www.nsmhealthline.ca/displayService.aspx?id=203498` | **200 LOADED-OK** ("last completely updated on July 24, 2026") |
| `https://www.nsmhealthline.ca/displayservice.aspx?id=206467` | **200 LOADED-OK** (OSMH Children's Therapy; "updated on June 2, 2026") |
| `https://www.ontario.ca/page/ontario-autism-program-entry-school-program` | **200 LOADED-OK** ("Updated: May 08, 2026") |
| `https://www.ontario.ca/page/ontario-autism-program-caregiver-mediated-early-years-programs` | **200 LOADED-OK** ("Updated: May 08, 2026") |
| `https://www.ontario.ca/page/ontario-autism-program-foundational-family-services` | **200 LOADED-OK** ("Updated: April 02, 2026") |
| `https://www.ontario.ca/page/infant-child-development-program` | **200 LOADED-OK** ("Updated: April 15, 2026") |
| `https://www.ysanetwork.ca/entry-to-school/` · `/caregiver-mediated-early-years-services/` | **301 → `ysanetwork.ca` (no `www`)**, 200 LOADED-OK |
| `https://www.oaicd.ca/memberdirectory/simcoecountyinfantandchilddevelopmentprogram` | **200 LOADED-OK** |
| `https://web.cepp.org/wp-content/uploads/2024/09/AAC-Clinic-Mandates-as-of-September-2024.pdf` | **200 LOADED-OK** (application/pdf, 274,601 bytes, 14pp, extracted) |
| `https://www.ctnsy.ca/Program-Services/Augmentative-Communication-Consultation-Services.aspx` | **200 LOADED-OK** — **the register recorded this as NOT FETCHED; it loads fine and it changes the row** |
| `https://kwb.employnext.ca/` · `/about-us/` · `/service-providers/` | **200 LOADED-OK** (the provider cards on `/service-providers/` are injected by the `locatoraid-pro` plugin and are **absent from the served HTML and from the WP REST content**, which is empty — page `modified` 2023-09-22) |
| `https://employnext.ca/` | **200 LOADED-OK** |
| `https://www.deafaccess.ca/` · `/employment-services/` | **200 LOADED-OK** (`https://deafaccess.ca/` 301s to `www`) |
| `https://211north.ca/record/71090671/?alt=1` | **200 LOADED-OK** (Deaf Access employment record, "Last Verified On November 19, 2025") |
| `https://www.osgbehaviour.ca/` · `/contact` | **200 LOADED-OK** |
| `https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences` | **200 LOADED-OK** (the register's `/en/our-services/…aspx` form is a **404**) |
| `https://kerrysplace.org/about-us/contact-kerrys-place/` | **200 LOADED-OK** |
| `https://www.clhmidland.on.ca/` | **200 LOADED-OK** |
| `https://www.osmh.on.ca/` · `/rehabilitation/` · `/paediatrics/` | **200 LOADED-OK**; `/programs-services/childrens-therapy-services/` and `/childrens-therapy-services/` both **404** |
| `https://www.canada.ca/en/services/benefits/dental/dental-care-plan/qualify.html` and `/providers/fact-sheet-on.html` | **UNREACHABLE from this session** — curl HTTP/2 `INTERNAL_ERROR`, curl HTTP/1.1 timeout at 45 s, WebFetch **403**, real-browser load hung past 45 s on two attempts each. Not a 404; treat as bot-block/transport failure, not death. |

##### 2c. Meals axis, Indigenous block, transport

| URL | Status today |
|---|---|
| `https://cc.search211.ca/record/71092693/` (Red Cross MOW) | **200 LOADED-OK** |
| `https://cc.search211.ca/record/97640197/` (Helping Hands MOW) | **200 LOADED-OK** |
| `https://cc.search211.ca/record/97587388/` (CHATS MOW) | **200 LOADED-OK** |
| `https://cc.search211.ca/record/71102791/` (Wheels 4 Wheels) | **200 LOADED-OK** |
| `https://www.redcross.ca/in-your-community/ontario/community-health-services-in-ontario/meals-on-wheels` | **404** — and it is a *real* 404: curl returns 403 (bot-block) but a real browser renders Red Cross's own "Page Not Found" template. **This URL does not exist.** |
| `https://www.redcross.ca/in-your-community/ontario/find-a-branch/simcoe-muskoka-branch/simcoe-muskoka-branch-meals-on-wheels` | **200 LOADED-OK in a real browser** — **the working first-party URL, found this session; not in the register** |
| `https://www.helpinghandsorillia.ca/` | **200 LOADED-OK** (posts dated August 7, 2026) |
| `https://www.chats.on.ca` → `http://chats.on.ca/in-home-services/meals-on-wheels/` | **200 LOADED-OK** |
| `https://www.huroniaseniors.ca/` | **DNS does not resolve** (curl exit 6). The operator's real site is `https://wheels4wheels5566.wixsite.com/hsvct` — **200 LOADED-OK**, footer "© 2026 by HSVCT" |
| `https://www.barrienfc.ca/program/life-long-care/` | **200 LOADED-OK** (undated; site's newest page `modified` 2024-07-08, newest post 2022-09-12) |
| `https://www.binnoojiiyag.ca/service/education-liason/` · `/service/jordans-principle-and-post-majority-care/` · `/contact/local-offices/` · `/about/communities/` | **200 LOADED-OK** (WP REST: `/careers/` `modified` 2026-08-17) |
| `https://www.chimnissing.ca/jp.html` | **200 LOADED-OK** (page footer "© 2024"; parent site carries notices dated **August 11 and August 19, 2026**) |
| `https://www.metisnation.org/programs-and-services/healing-wellness/community-support-services-program/` | **200 LOADED-OK** (footer "© 2026") |
| `https://mamaway.ca/clinic-information/` · `/mental-health-services/` | **200 LOADED-OK** (WP REST `modified` **2026-08-07**) |
| `https://www.empowersimcoe.ca/accommodations/` | **403 to curl. `r.jina.ai` on the HTML page ALSO fails today — it returns a Cloudflare "Just a moment…" challenge (403).** The productive route is **`r.jina.ai` over the WP REST API**, which succeeded: page `modified` 2026-02-06; posts to 2026-08-12. |
| `https://www.ctlink.ca/about-us` | **301 → `https://www.ctlink.ca/`** |
| `https://www.ctlink.ca/request-transportation` | **301 → `https://www.ctlink.ca/`** |
| `https://www.ctlink.ca/ct-link-ended` | **200 LOADED-OK — "CT Link has Ended"** |
| `https://www.midland.ca/living-here/…/tax-relief-rebate-programs/` · `/media-manager/…/tax-relief-application…/` | **200 LOADED-OK** |
| `https://media-003-ca.cdn.govstack.com/midland-ca/media/rffp04md/low-income-seniors-and-persons-with-disabilities.pdf` | **200 LOADED-OK** (application/pdf, 1,417,204 bytes, 3pp, extracted) |
| `https://www.innisfil.ca/resident-services/property-taxes` | **200 LOADED-OK** — **names By-Law 7071-24 explicitly** |
| `https://www.barrie.ca/services-payments/permits-licences-applications/property-tax-deferral-application` | **200 LOADED-OK** |

---

#### 3. ⚑ THE CATCHMENT PROBE (Named probe 4)

**Answer: simcoe.ca DOES publish a catchment statement that names Barrie and Orillia — and the register missed it. It is on the Municipal Partners page, not on any programme page.**

##### 3a. The statement

`https://simcoe.ca/government/clk/municipal-partners/` — **200 LOADED-OK 2026-08-20**:

> "The County of Simcoe is composed of 16 member municipalities and, as an upper tier municipality, provides a wide-range of crucial public services to County residents in addition to providing paramedic and **social and community services to the separated cities of Barrie and Orillia**."

The County repeats it as standing boilerplate at the foot of its own news releases (`simcoe.ca/news-releases/housing/homelessness-news-releases/hart-hub/…`, LOADED-OK today):

> "County of Simcoe is composed of sixteen member municipalities and provides crucial public services to County residents in addition to providing paramedic and **social services to the separated cities of Barrie and Orillia**."

The same page enumerates exactly the 16 members, and they match the four rows' `serves_municipalities` string character-for-character in membership: Adjala-Tosorontio, Bradford West Gwillimbury, Clearview, Collingwood, Essa, Innisfil, Midland, New Tecumseth, Oro-Medonte, Penetanguishene, Ramara, Severn, Springwater, Tay, Tiny, Wasaga Beach. **Barrie and Orillia are not members.** So the register's field is not *wrong* as a member list — it is wrong as a *service area*.

##### 3b. Per-row answer

| Row | Does a County source name Barrie/Orillia for THIS programme? | The grain of what it does say |
|---|---|---|
| `loc_county_simcoe_social` | **YES — directly.** The Municipal Partners statement is about "social and community services", which is this body's own name. Its `service_system_region` field ("incl. Barrie & Orillia for social services") is now **corroborated by the County's own words**, and the internal contradiction resolves in favour of the field, against `serves_municipalities`. | Named cities. |
| `prog_simcoe_discretionary_benefits` (OW) | **YES — twice over.** (i) It is "social and community services". (ii) The OW Contact page lists **County-operated OW offices inside both cities**: "Barrie Ontario Works Office, 136 Bayfield Street, 4th Floor" and "Orillia Ontario Works Office, 250 West Street N, Unit#6". (iii) The OW Programs page's table of "Women and Children's Crisis Centres **located within the County of Simcoe**" lists shelters in **Barrie** (705-728-2544) and **Orillia** (705-325-0686). | Named cities + physical County offices in them. |
| `prog_simcoe_subsidized_housing` | **Indirectly, and consistently.** The Access to Housing page publishes **no service-area statement at all**. Its only geographic naming is the County-funded Housing Resource Centres: "Empower Simcoe **(Barrie, Orillia, Collingwood, and Midland)** (705) 739-0485" and "CONTACT Community Services (Alliston, Bradford, and South Simcoe area)". Housing sits inside Social & Community Services, which the Municipal Partners statement covers. | County-wide, undifferentiated, plus a named-city service-point list. |
| `prog_simcoe_ontario_renovates` | **No programme-level statement.** The only service-area line anywhere in the Ontario Renovates material is in the application package PDF: **"Property must be your sole and principal residence and located in Simcoe County."** No grain break, no mention of the separated cities. The adjacent evidence is indirect but real: council report CCW 2026-182 spends the same OPHI/COCHI Service-Manager envelope on **"Blake St., Barrie Conversion for supportive housing" ($891,527)** and **"Lillian Crescent, Barrie, family rapid rehousing project" ($182,610)**. | "Simcoe County", undifferentiated. |

##### 3c. Timestamped negatives (this is a result, not a failure)

- **No catchment or service-area statement is published on the Housing Retention Program page, the Access to Housing page, the Affordable Housing Programs page, or the Ontario Renovates application package, other than the "resident of Simcoe County" / "located in Simcoe County" lines quoted above.** Method: full-text search of the fetched bodies of all four, 2026-08-20.
- **The social-housing waitlist application (`service.simcoe.ca/communityhousing/s`) publishes no service-area line in its served HTML** — it is a Salesforce single-page app; the text is client-rendered. Method: fetched 200, 405,432 bytes, grepped for Barrie/Orillia/Simcoe/service area — zero hits. 2026-08-20.
- **simcoe.ca publishes no Housing Services Act "Service Manager" designation statement** that I could find. Method: site search `simcoe.ca/?s="Service Manager"` returns only asset-management and HIFIS documents; no housing Service-Manager page. 2026-08-20. The **child-care** equivalent *is* published — `simcoe.ca/childcare/`: *"The County of Simcoe is the designated Child Care Service System Manager (CMSM) responsible for planning and managing the early years services at the local level"* — but it states **no geography**.

##### 3d. What this means for the build spec

The four rows should carry Barrie and Orillia. The load-bearing quote is the Municipal Partners sentence, and it is strongest for `loc_county_simcoe_social` and OW, weaker (inherited, not stated) for subsidized housing, and **weakest for Ontario Renovates**, whose own application says only "located in Simcoe County". If the build wants a per-row quote rather than an inherited one, Ontario Renovates is the row that does not have one — the honest options are to inherit the department-level statement, or to make the call on the phone ledger below.

---

#### 4. Named probes 1, 2, 3, 5, 6, 7

##### Probe 1 — Housing Retention Fund (S082): **live, and the register's figures are exact**

`simcoe.ca/residents/housing/housing-retention-program/` — 200 LOADED-OK 2026-08-20:

> "Singles or couples may be eligible for up to $1,500 within a 24-month period pending eligibility criteria is met"
> "Families may be eligible for up to $3,500 within a 24-month period pending eligibility criteria is met"
> "First Month's Rent (FMR) – **issued only to ODSP recipients receiving basic needs.**"
> "Must be a current resident of Simcoe County."
> "Call 705-722-3132 ext. 1833 to complete an application over the phone."

Both documentary prerequisites confirmed verbatim: utility arrears need "A disconnection notice in the applicant's name" **and** "An application to LEAP must be submitted"; rental arrears need "An N4 notice". Also: "Utilities/rental arrears assistance is only issued once per address" and "HRF does not reimburse expenses already paid."

**One thing to quote both ways.** The OW Programs page describes the same fund without the ODSP restriction: *"A combined maximum of $1500.00 for singles/couples and $3500.00 for families in a 24-month period may be available for one or more of the interventions – **First or Last Month's Rent**, Moving Expenses, Rental/Utility Arrears."* The ODSP-only limit on First Month's Rent appears **only** on the dedicated HRF page. Carry the HRF page's wording; do not present the OW page's looser wording as the rule.

##### Probe 2 — By-law 7071-24 (S023): **the number checks out; the by-law document does not exist on any County page I can find**

**It checks out.** Town of Innisfil, `innisfil.ca/resident-services/property-taxes`, 200 LOADED-OK 2026-08-20:

> "We administer the **County of Simcoe's property tax relief program (By-Law 7071-24)** for low-income seniors and low-income persons with disabilities in Innisfil. This program provides for the cancellation of tax increases up to $250 annually to help those experiencing financial hardship. To qualify, you must:
> be or be the spouse of: A low-income senior who receives payments under the Guaranteed Income Supplement (GIS) or Ontario Works Act; or
> **A low-income person with disabilities who receives financial assistance under the Ontario Disability Support Program Act**
> be the property owner and **have owned the property for at least 12 consecutive months before the application**
> You can apply annually **between June 1 and December 31**. Applications cannot be made for prior years."

**Timestamped negative on the instrument itself:** the by-law text is not published anywhere I could reach. Method, all 2026-08-20 — (a) `simcoe.ca/?s=7071-24` returns no by-law (the search engine breaks the number apart and returns map books); (b) `simcoe.ca/government/commonly-requested-bylaws/` (200) lists no tax-relief by-law; (c) `simcoe.ca/government/clk/bylaw/` is a **404**; (d) I probed the County's own by-law PDF URL convention `simcoe.ca/wp-content/uploads/{2024..2026}/{01..12}/By-law-No.-7071-24.pdf` across all 36 month paths — **zero 200s**; (e) two web searches surfaced other County by-laws by that exact URL pattern (7000-23, 7068-24, 7098-24, 7176-26) but never 7071-24. **The by-law number is real and County-attributed by a member municipality; the document is not on the open web as of 2026-08-20.**

**Movement on the deadline.** Innisfil publishes a **June 1 – December 31 application window** and a **12-consecutive-months ownership** requirement. The register's Midland-sourced record has neither — Midland says only *"Applications may be made once final tax bills have been issued and must be received by December 31st of the year for which relief is being requested."* Both quoted, both real; the lower tiers publish different amounts of the same by-law.

##### Probe 3 — Ontario Renovates is ALIVE in Simcoe (S160): **confirmed, from both sides**

**Council report.** CCW 2026-182, PDF LOADED-OK and extracted 2026-08-20:

> "**Meeting Date: June 23, 2026**"
> "In a letter dated **May 25, 2026**, the Province confirmed an allocation to the County of **$6,578,600 under COCHI and $1,826,100 under OPHI** for the fiscal year **April 1, 2026 to March 31, 2027**."
> OPHI table row: "**Ontario Renovates | Urgent homeowner/multi-unit repairs | $250,000**"
> "That the Warden and County Clerk be authorized to enter into any agreements … and, in the case of **Ontario Renovates**, Homeownership, and Rent Supplement agreements, that the General Manager of Social and Community Services … be authorized to sign"
> "This year's allocation is the **penultimate year of a nine-year cycle of funding**."

Every figure the register quoted is verbatim correct.

**The County's own page — the stronger evidence.** `simcoe.ca/residents/housing/affordable-housing-programs/`, LOADED-OK 2026-08-20:

> "The Ontario Renovates Program includes funding for urgent repairs, renovations, and **accessibility modifications** for low to moderate income homeowners. Funding of up to $15,000 per unit is available. Accessibility modifications are particularly beneficial for seniors to allow them to 'age in place' and **persons with disabilities who require unit modifications**."
> "**Application intake for urgent home repairs and accessibility modifications is year round**; however, as funding is limited, applicants may be placed on a waitlist. Applications are reviewed in the order they are received."

**The decisive contrast is on the same page.** The Affordable Homeownership Program directly above it carries a live closure notice — *"IMPORTANT NOTICE: There is currently a waiting list for the Affordable Homeownership Program. Due to the size of the waitlist and current funding available, **we are not taking further applications at this time**"* — and the Rent Supplement section says *"Applications are currently closed."* **The County demonstrably publishes closure notices when a programme is closed. Ontario Renovates carries none, and affirmatively says intake is year-round.** This is not a Toronto-style zombie page.

**Two things moved.**
1. **The published application package is still the 2025-2026 edition** — `Application-Package-Ontario-Renovates-Repairs-2025-2026-fillable.pdf`, header on every page "2025 - 2026", and it asks for "a copy of your **2024** Notice of Assessment". The linked fact sheet is older still (`Fact-Sheet-Ontario-Renovates-Repairs-**2023-2024**.pdf`). So the *money* is confirmed for 2026-04-01 → 2027-03-31 while the *paperwork on the page* is a year behind. Frame it as: intake is open year-round and the package on the page is the one to use; do not tell a family the form is out of date.
2. **"Ontario Renovates" is absent from the County's A–Z Services index** (200 LOADED-OK 2026-08-20; the O and R sections carry "Official Plan / Ontario Works / open.simcoe.ca / Organics" and "Reaching Home / Recycling / Rent Supplements / Rental Developments Incentives / Roundabouts"). A family browsing the index will not find it. The `simcoe.ca/ontariorenovates` shortcut **does** work (301 to the anchor) — keep it as the action URL.

Income/asset gates re-verified verbatim from the application: **"Maximum GROSS Household Income $91,000 · Maximum House Value $799,000 · Maximum Liquid Assets (excluding locked in RRSPs) $20,000"**, with the standing caveat *"Maximum income and house value is subject to change from time to time at the discretion of the County of Simcoe."*

**Frame it honestly:** the envelope is proven funded and intake is proven open. What the report does **not** do is split the $250,000 by stream — the budget descriptor is "Urgent homeowner/multi-unit repairs" and never says "accessibility". The *page* is what proves the accessibility stream takes applications, not the report. Say the accessibility stream is open because the County says so, not because council funded it.

##### Probe 5 — COHB Simcoe (S099): **⚠ MOVED. The County's page and the County's own June-2026 council report contradict each other.**

**What the County website says** (`/residents/housing/access-to-housing/`, COHB tab, LOADED-OK 2026-08-20 — unchanged wording from the register):

> "The program started its fifth year in October 2024. The County of Simcoe's current **COHB allocation for Year 5 has been fully allocated and the program is currently closed to new applications.**"

**What the County's council report says**, CCW 2026-182, dated **2026-06-23** — three years newer than "Year 5":

> "The Province also provided an allocation of **$1,345,000 to assist 160 households under year seven of the Canada-Ontario Housing Benefit (COHB) program.**"
> "The Province required staff to submit a Take-Up Plan by June 10, 2026, which was completed. … Currently, across the County of Simcoe, there are **over 823 households that are in receipt of the COHB benefit.**"
> "The **2026-2027 COHB allocation will be used to support eligible households requiring rental affordability assistance, with a focus on households experiencing homelessness or at risk of homelessness, households transitioning from time-limited rent supports, and other priority households identified through local housing and homelessness service pathways.**"

**Both are true and neither is the whole answer.** There is no open public COHB application in Simcoe — the County publishes none and its page says it is closed. But the money is not gone: a Year-7 allocation exists and it is being spent through County-identified priority pathways, i.e. by referral, not by application. **Shipping the register's row ("CLOSED") would tell a Simcoe family the door is bricked up when in fact the door is staffed and you have to be walked through it.** That is why this is OPEN, not SHIP.

The phrasing that would be true today and after the page is eventually refreshed: *"The County does not run an open COHB application. Its Access to Housing page says the programme is closed to new applications. In June 2026 County Council recorded a Year-7 COHB allocation of $1,345,000 for 160 households, to be directed to households experiencing or at risk of homelessness and other priority households identified through County housing and homelessness services — so the route in is a County housing or homelessness worker, not a form. If you already receive COHB, the Ontario Ministry of Finance handles your benefit: 1-888-544-5101, TTY 1-800-263-7776."* Both numbers verified on the page today.

##### Probe 6 — SMDHU (S136–S139): **still an independent health unit under that name; eight offices; and yes, it still treats ODSP adults**

**The body.** `simcoemuskokahealth.org/HealthUnit/About/Profile`, LOADED-OK 2026-08-20:

> "The **Simcoe Muskoka District Health Unit (SMDHU)** delivers local public health programs and services that protect and improve health, promote well-being, and reduce health inequities across Simcoe Muskoka. Our mandate is established through Ontario's **Health Protection and Promotion Act (HPPA)** … The health unit is governed by the **Board of Health** and is funded municipally and provincially."

No merger has taken effect: the site runs under its own name, with its own Board of Health, a "Board Orientation Manual **2026**", an open tender "**RFP26-07** After Hours On Call Support", and a 2026–2029 strategic plan. Ontario's voluntary-merger programme has been running since 2023 and a Simcoe/York + Muskoka/northeast split has been floated publicly — **I found no evidence any of it has happened, and the health unit's own site as of 2026-08-20 is that of an independent body.** Set a re-verify trigger.

**Eight offices, verbatim:** *"The Simcoe Muskoka District Health Unit has eight office locations across Simcoe County and the District of Muskoka."* All eight re-verified with current phones and the per-office lunch closures: Barrie main 15 Sperling Dr (705-721-7520); Barrie Clinic 403-80 Bradford St, appointment only; Collingwood 280 Pretty River Pkwy (705-445-0804); Cookstown 2-25 King St S (705-458-1103); Midland A-925 Hugel Ave (705-526-9324); Orillia 120-169 Front St S (705-325-9565); Gravenhurst 2-5 Pineridge Gate (705-684-9090); Huntsville 34 Chaffey St (705-789-8813). **Six are in Simcoe County, two in Muskoka. There is still no Alliston/New Tecumseth office — south Simcoe is served from Cookstown.**

**The dental clinic still treats ODSP adults**, verbatim from `/Topics/Dental/Dental-Clinics`:

> "We provide emergency, essential and preventive dental care to eligible children, adults and seniors based on services covered under publicly funded dental programs (OW, ODSP, NIHB, OSDCP and HSO). Services are offered at our clinics in **Barrie and Gravenhurst**, and an appointment is required. To book an appointment please contact the clinic at **1-877-721-7520, ext.8818**."
> "**Ontario Disability Support Program (ODSP) – if you are on ODSP you are covered for basic dental care.**"

**Movement:** the register said "SMDHU treats ODSP/OW adults". The two streams are **not** the same size and the page says so: ODSP gets **"basic dental care"**; OW gets only *"you may be eligible for the **Adult Emergency Dental Program** which covers **emergency** dental procedures."* Carry the difference — it is exactly the kind of thing a family plans around.

The register's dead-link note is confirmed: `simcoemuskokahealth.org/Home/About/Contact/OfficeLocations` still returns a 200 that serves the homepage rather than the locations page — a dead link inside SMDHU's own footer. Do not use it.

##### Probe 7 — S131 / S133 / S128 / S140, carried row by carried row

Handled in full in §5 under each candidate. In one line each:

| Item | Carried row | What it says | What the source says today |
|---|---|---|---|
| **S131** | `loc_oh_athome_nsm` | summary: "arranges in-home nursing, personal support, **therapies, school-based services**, long-term-care placement…" | "**Therapy services are not offered through Ontario Health atHome.** If you are looking for school-based therapy services in **public** schools, you can find the information through the provincial Children's Treatment Centres." OT/PT/SLP appear **only** under Private School and Home Schooling. |
| **S133** | `loc_ysan` (empty phone/address/intake_url), `loc_empower_simcoe`, `loc_ctn_simcoe_york` | none of them names an OAP stream | ontario.ca ETS: YSAN "Partnered with: Kinark Child and Family Services, Children's Treatment Network, CLH Developmental Support Services, Empower Simcoe, Kerry's Place Autism Services, Mackenzie Health". YSAN's own page adds an **invitation gate the register missed** (below). |
| **S128** | `loc_empower_simcoe` (`administers_programs` empty) | no ICDP designation | OAICD directory: "Sponsoring Agency: **Empower Simcoe**" for the Simcoe County Infant and Child Development Program, at Empower's exact carried address and phone. |
| **S140** | `loc_ctn_simcoe_york` | no ADP designation | CTNSY's own page: "As an **Assistive Devices Program (ADP) accredited General Level One AAC Clinic**…" — **and it contradicts the register on self-referral** (below). |

---

#### 5. Candidate by candidate

##### S023. Property Tax Relief for Low-Income Seniors and Low-Income Disabled Persons (County of Simcoe framework) — **BUILD-PROGRAM**

1. **Entity** — Two independent legs. Town of Midland (its own tax-relief page + a 3-page application PDF hosted on its CDN) and Town of Innisfil (its own property-tax page). Innisfil attributes it upward: "the County of Simcoe's property tax relief program (By-Law 7071-24)". The instrument is a real Municipal Act device — the PDF cites it.
2. **URLs, loaded today** — All three register URLs **200 LOADED-OK** (the PDF extracted locally, 3pp). Innisfil **200 LOADED-OK**, new. The by-law document itself: **not found, 2026-08-20, by five methods** (see Probe 2).
3. **Catchment** — Grain named. The eligibility text is County-wide: *"Low-income homeowners in the **County of Simcoe** who meet certain criteria…"* — but the *intake* is lower-tier, and I have it published by two different member municipalities with different administrative detail. **The boundary the register flagged holds: this does not reach Barrie or Orillia**, which levy their own tax; Barrie's own instrument is S088.
4. **In-population match, quoted** — Midland PDF, verbatim:
   > "This program has been established under **Section 319 of the Municipal Act, 2001** and is open to residential property owners who are, or whose spouse is: 65 years of age or older and eligible for support under the Federal Guaranteed Income Supplement (GIS) program or Ontario Works; or **A disabled person of any age who is eligible for benefits under the Ontario Disability Support Program (ODSP).**"

   And the primary-residence exclusion: *"No relief can be granted for properties used on a seasonal or occasional basis, that are tenanted or are otherwise used for a purpose other than the owner's primary residence."*
5. **Contact** — Midland: 575 Dominion Ave, Midland ON L4R 1R2, **705-526-4275 ext. 2226** (the PDF's own help line). Innisfil: finance@innisfil.ca, Town of Innisfil, Attn: Financial Services, 2101 Innisfil Beach Road, Innisfil ON L9S 1A1.
6. **Current operation** — Midland form carries a live "Taxation Year:" field and a December-31 deadline tied to the year sought; Innisfil publishes **2026 tax rates** on the same page it describes the programme.

**Frame it honestly.** The two lower tiers publish different rules for the same by-law. Innisfil adds *"be the property owner and have owned the property for at least **12 consecutive months** before the application"* and a **June 1 – December 31** window; Midland publishes neither, only the December 31 deadline. Tell a family the deadline is December 31 and to ask their own town's tax office what else it asks for — do not present one town's form as the County's rule. And the relief is small and conditional: it cancels a **year-over-year increase, to a maximum of $250**, and pays **nothing** if taxes went down. The PDF's own worked example is the clearest thing to carry: increase $200 → $200; increase $600 → $250; decrease → $0.

---

##### S072. Canadian Red Cross — Simcoe Muskoka — Meals on Wheels — **BUILD-PROGRAM**

1. **Entity** — Two legs. The 211/Community Connection record, and **Red Cross's own branch page, which I located this session**: `redcross.ca/in-your-community/ontario/find-a-branch/simcoe-muskoka-branch/simcoe-muskoka-branch-meals-on-wheels` — loaded in a real browser 2026-08-20, same address, same phone.
2. **URLs, loaded today** — 211 record **200 LOADED-OK**. **The register's Red Cross URL is a real 404**, not a bot-block: curl returns 403, but a real browser renders Red Cross's own "Page Not Found" template. Replace it with the branch URL above.
3. **Catchment** — Two grains, both quoted, and they are not the same. The **eligibility** prose gives a rule: *"Residency Requirements: **must live north of Hwy 89 for all programs**, consistent with the Ontario Health atHome boundary."* The directory's **Service Area(s)** field gives a list: Angus, Barrie, Borden CFB, Bracebridge, Clearview (Simcoe County), Collingwood, Essa, Gravenhurst, Innisfil, Midland, Muskoka District, Penetanguishene, Wasaga Beach. Carry the rule, not the list — the list omits Tay, Tiny, Springwater, Oro-Medonte, Ramara, Severn and Orillia, all of which are north of 89.
4. **In-population match, quoted** — verbatim: *"Age Requirements: Individuals 65 years and older OR a person convalescing from hospital OR terminally or chronically ill **OR Mental health or developmental disability** OR Indigenous Individuals 55 years and older."* Five alternative routes, and the disability route carries no age floor.
5. **Contact** — 65 Cedar Pointe Dr, Unit 809B, Barrie ON L4N 5R7 · **705-721-3313 ext 2 hot meals, ext 3 frozen** · toll-free 1-800-387-2251 · fax 705-739-9916. Two named coordinators split the county: **Arona Misra-Naidu (Barrie & South Simcoe) ext 5** and **Tara Bone (Midland, Collingwood, Muskoka) ext 4** — both new, both useful.
6. **Current operation** — Red Cross's first-party branch page is live today on a demonstrably maintained site (its Ontario hub carries a "2026 Ottawa Floods" response dated to July 1, 2026). The 211 record's "Last Updated On December 16, 2025" is a **registry stamp and is not currency evidence**.

**Frame it honestly.** The load-bearing facts — the no-age-floor disability route and the Hwy-89 rule — exist **only in the 211 record**. Red Cross's own page publishes no eligibility and no catchment at all. Say the eligibility comes from the 211 listing, and price is not published anywhere ("Price varies depending on area"). Phone ledger below.

---

##### S073. Helping Hands — Meals on Wheels — **BUILD-PROGRAM**

1. **Entity** — Two legs: 211 record + `helpinghandsorillia.ca` (200 LOADED-OK).
2. **URLs** — both **200 LOADED-OK** 2026-08-20.
3. **Catchment** — Two grains. 211 Service Area: Orillia | Oro-Medonte | Rama | Ramara | Severn. The operator's own words are vaguer: *"We service the **Orillia and surrounding area**."* Carry the municipality list and attribute it to the directory.
4. **In-population match, quoted** — 211: *"**Seniors or individuals living with physical disabilities.**"* Corroborated first-party: *"We provide services that help keep **seniors and adults with physical disabilities** healthy and independent at home."* **Note the gate is physical disability — not cognitive, not developmental.** The register did not say so.
5. **Contact** — 575 West St S, Unit 13A, Orillia ON L3V 7N6 · 705-325-7861 · fax 705-325-8212 · payments@hhorillia.ca. Office Mon–Fri 8:30–4:30, *"However, we accept phone calls 24/7, 365 days a year."* Online application via `search.caredove.com` (separate links for frozen and hot meals).
6. **Current operation** — **first-party and dated: posts on the operator's own site dated August 7, 2026**, footer "© 2026". This is the only meals record with genuine non-registry currency.

**Frame it honestly.** Fees are not published ("Service"); the site says only *"Our services are subsidized by government funding."* Don't imply free.

---

##### S074. CHATS — Meals on Wheels — **BUILD-PROGRAM**

1. **Entity** — Two legs: 211 record + `chats.on.ca/in-home-services/meals-on-wheels/` (200 LOADED-OK).
2. **URLs** — both **200 LOADED-OK**. `chats.on.ca/about-us/service-area/` is a **404** (guessed).
3. **Catchment** — **⚠ the source contradicts itself and the register only carried one side.** The eligibility prose says *"Residency Requirements: **York Region and South Simcoe**"*; the same record's Service Area(s) field says *"**Simcoe County**; York Region"* — the whole county. CHATS' own Meals on Wheels page publishes **no service area at all**. Carry "South Simcoe" (the narrower, prose-level claim) and name the contradiction.
4. **In-population match, quoted** — *"**Older adults 55 years and older and adults with disabilities.**"* The disability limb carries no age floor. **CHATS' own page publishes no eligibility gate whatsoever** — this quote is directory-only.
5. **Contact** — 240 Edward St, Suite 1, Aurora ON L4G 3S9 · 905-713-6596 · toll-free 1-877-452-4287. Ordering (first-party, new): mealsonwheels@chats.on.ca or voicemail **905-713-3373 ext 7021**.
6. **Current operation** — CHATS' own page is live with a working registration flow and hard operational rules (*"All orders must be received by 12:00 noon Monday to be delivered the following week"*, *"Someone must be at home to receive meals"*). 211 stamp June 23, 2026 is a registry stamp, not currency.

**Frame it honestly.** *"Subsidies may be available based on a fee assessment and availability of funds"* is directory prose; CHATS' own page says only *"Applicable fees will be quoted during client registration process."* Say fees are quoted at registration and a subsidy may be assessed — don't promise one. Worth carrying for caregivers: **"Often caregivers/family members enter orders on behalf of clients."**

---

##### S075. Huronia Seniors' Volunteer Care Team — Wheels 4 Wheels — **BUILD-PROGRAM**

1. **Entity** — Two legs: 211 record + the operator's own site. Registered charity, first-party: *"Ontario Corporation 1193640; BN 88971 1966 RR0001"*, founded 1996 by volunteers of The Villa Care Centre, Midland.
2. **URLs** — 211 record **200 LOADED-OK**. **`huroniaseniors.ca` does not resolve (DNS failure).** The live site is `wheels4wheels5566.wixsite.com/hsvct` — **200 LOADED-OK**.
3. **Catchment** — quoted: *"Pickup includes Penetanguishene, Midland, Townships of Tay, Tiny, and Springwater. **Destinations outside North Simcoe will be considered on a case by case basis depending on availability of drivers.**"* First-party corroboration: *"wheelchair accessible transportation in **North Simcoe**."*
4. **In-population match, quoted** — *"Clients must be **reliant on a wheelchair or scooter for mobility** (unable to transfer to seat of regular transportation)."* Indexed under "Disabilities – Disability Related Transportation". No age floor despite "Seniors" in the operator's name.
5. **Contact** — 658 King St, Midland ON L4R 0H7 · **(705) 526-5566** · **w4wdispatch@gmail.com** (new) · online booking (new) · donations by e-transfer to wheels4wheels.5566@gmail.com. Dispatcher: Jeff Fillingham.
6. **Current operation** — first-party site, footer "© 2026 by HSVCT", live booking link and a current mask/reschedule advisory.

**⚑ The register is wrong on the escort rule and it matters.** The register wrote it as absolute: *"every client must travel with a responsible escort."* The operator's own site says there is a way out: *"For the safety of our clients and drivers, all clients must travel with an escort who is capable of meeting the needs of the client during the trip and at the destination. **To be considered for exemption from this policy, please contact our dispatcher well in advance of your travel date.**"* **Frame it honestly** — an escort is required, and a client without one should ask the dispatcher about an exemption rather than being told the door is shut. Also carry the booking reality: *"We require at least a few days to arrange a volunteer driver, and our service operates on a first come, first served basis."* Cost: *"Donations accepted but not required."*

---

##### S082. Housing Retention Fund — County of Simcoe — **DEPTH-EDIT** (`prog_simcoe_discretionary_benefits`)

**Moved: this is not a new programme, we already carry it.** `prog_simcoe_discretionary_benefits.notes` reads *"Housing Retention Program (first/last/arrears/moving, **$1,500/$3,500 per 24mo**)"* and its `typical_annual_value_notes` reads *"Housing Retention: max $1,500 (singles/couples) or $3,500 (families) per 24-month period."* Same programme, same figures. The register filed it as `already_carried: no`.

1–6. All six tests pass on the dedicated HRF page — see Probe 1 for the full quotes (entity: County of Simcoe, Housing; URL 200 LOADED-OK; catchment *"Must be a current resident of Simcoe County"*; eligibility quoted incl. the ODSP-only First Month's Rent; contact 705-722-3132 ext. 1833; currency = a live page publishing LEAP/N4 prerequisites and an ext-specific intake, plus a "Housing Retention Fund" entry in the current A–Z index).

**What the edit adds** that the carried row does not have: the **ODSP-only First Month's Rent stream**; the **LEAP application** and **N4 notice** prerequisites; *"Funds are issued directly to third parties (e.g., landlord, moving company)"*; *"Utilities/rental arrears assistance is only issued once per address"*; *"HRF does not reimburse expenses already paid"*; *"Total housing costs must be sustainable compared to monthly income"*; the third-party-with-consent route; and *"For non-social assistance applications, additional information will be required after the phone application is completed."*

**Frame it honestly.** Phone-only intake, and a caseworker calls back to decide — there is no form to fill in and no same-day answer.

---

##### S083. Domiciliary Care Assistance — County of Simcoe — **DEPTH-EDIT** (`prog_simcoe_discretionary_benefits`)

**Moved: already carried.** The carried row's notes already name *"Domiciliary Care Assistance (special-needs/seniors)"* and its `diagnosis_gate_notes` already say *"Domiciliary Care Assistance is explicitly for low-income seniors and persons with special needs unable to live fully independently (a direct disability hook)."*

1. **Entity** — County of Simcoe, Ontario Works. First-party.
2. **URLs** — `/residents/ontario-works/programs/` **200 LOADED-OK**; `/simcoe-county-coordinated-access/` **200 LOADED-OK**.
3. **Catchment** — quoted: *"Contracted domiciliary care providers are located **throughout Simcoe County**."* County-wide grain, undifferentiated; the separated cities are covered by the department-level statement in §3.
4. **In-population match, quoted** — verbatim today: *"Domiciliary Care Facilities are privately owned residential facilities that provide shelter, food and supervision to vulnerable seniors and **persons with special needs**. The County of Simcoe funds beds in approved Domiciliary Care facilities within the County in order to cover the costs of shelter and personal needs for **low-income individuals who cannot live on their own but do not qualify for long term care**."*
5. **Contact** — County of Simcoe Ontario Works, 705-722-3132.
6. **Current operation** — on the live OW Programs page; also listed as a "Dedicated Resource" under Barrie and Area on the live Coordinated Access page.

**Frame it honestly.** **No per-diem or rate is published on any County page** — I checked the OW Programs, OW Benefits, OW Financial Assistance and Coordinated Access pages, 2026-08-20, zero hits. Write the row without a dollar figure. Phone ledger below.

---

##### S084. Extended Health Benefits (on leaving Ontario Works) — County of Simcoe — **BUILD-PROGRAM**

1. **Entity** — County of Simcoe, Ontario Works. First-party. Only Toronto's equivalent (`prog_toronto_extended_health_benefit`) is carried; there is no Simcoe row.
2. **URLs** — `/residents/ontario-works/benefits/` **200 LOADED-OK**.
3. **Catchment** — County OW service area. No programme-level statement; the department-level statement in §3 covers Barrie and Orillia, and the County operates OW offices in both.
4. **In-population match, quoted** — verbatim today:
   > "People who have high prescription drug or other health-related costs and who are no longer eligible for assistance due to the amount of their income may be eligible to receive Extended Health Benefits. People are required to continue to meet the prescribed asset limits to be eligible and **must have been in receipt of Ontario Works assistance in the month immediately before the month in which they became ineligible.**"

   The two disability items, verbatim from the benefit list: **"consumer contribution for an assistive device and eligibility assessment under the Assistive Devices Program (ADP)"** and **"batteries and necessary repairs for mobility devices"**. Also covered: prescription drugs, vision care for dependent children, diabetic/surgical supplies and dressings, "medical transportation costs over $15 per month per benefit unit", routine eye exams once per 24 months.
5. **Contact** — 705-722-3132, any County OW office (Alliston, Barrie, Bradford, Collingwood, Orillia, Midland, Angus by appointment — all re-verified today with addresses, faxes and per-office emails).
6. **Current operation** — live County page. **Movement: the register said "alongside the current 2026 rate table" — there is no rate table on this page.** Method: full-text search of the fetched body, 2026-08-20, zero hits for rate/effective/amount figures. The currency evidence is the maintained page (site footer "© 2026") plus dated operational content elsewhere in the OW set (the 2023-05-01 paper-dental-card change, the EFT overpayment instructions).

**Frame it honestly.** The month-immediately-before rule is the trap: it is not "you used to be on OW", it is "you were on OW last month". And **duration is not published** — *"How long a person can receive these benefits for will depend upon the type of income they are receiving."* Don't invent a window. The ADP interaction is the real prize: ADP requires a 25% consumer contribution and this benefit pays it — worth a `program_interaction` against `prog_adp`.

---

##### S085. Child Care Fee Subsidy — special-needs eligibility route — **DEPTH-EDIT** (`prog_child_care_fee_subsidy`)

**Moved: the provincial row is carried; this is the Simcoe delivery + the disability door.**

1. **Entity** — County of Simcoe as CMSM. First-party, and the page says so: *"The County of Simcoe is the designated **Child Care Service System Manager (CMSM)** responsible for planning and managing the early years services at the local level."*
2. **URLs** — `simcoe.ca/childcare/` **200 LOADED-OK**.
3. **Catchment** — quoted: *"Financial assistance for child care fees is available to eligible families **within Simcoe County**"* and *"**County of Simcoe residents**"*. County-wide grain; the CMSM statement names no geography (see §3c).
4. **In-population match, quoted** — verbatim today, the qualifying-route list:
   > "In order to apply, Parents/Guardians must be: working · attending school · fulfilling a participation agreement with Ontario Works or **in need of developmental programming for a child with special needs** · in receipt of Ontario Works Temporary Care Assistance · Children's Aid Society Referrals"

   And the corroborating form: **"Recognized Need for Child Care Fee Subsidy – Early Intervention"** (alongside SMFC, Medical Professional and Dnaagdawenmag Biinoojiiyag variants). A **Child Care Fee Subsidy Appeal Form** is published.
5. **Contact** — **Sharon Barnes, Program Supervisor, 705-722-3132 ext. 1144, sharon.barnes@simcoe.ca**; general 705-722-3132 **or 905-729-4514**, press 2.
6. **Current operation** — the page carries the "Early Learning and Child Care Service System Plan 2025 – 2029", "County of Simcoe Cost Based Funding Guidelines (June-2026)" and "2026 County of Simcoe Local Priorities Guidelines (June)" — dated 2026 documents.

**⚑ Frame it honestly — the intake is gated right now.** The page carries a live notice:
> "**Fee Subsidy Waitlist Opening Soon.** The County of Simcoe will soon be opening a **limited number** of fee subsidy applications for families who meet specific eligibility criteria. These criteria include: Household income · Family size · Demonstrated need. To determine if a family meets the eligibility requirements, a member of our team will be **reaching out to applicants on the waiting list directly**."

**No date is published.** Phrase the row so it stays true before and after whenever that happens: *the County runs a waiting list, applications open in limited batches, and the County contacts people already on the list.* Two other operational facts worth carrying: *"applicants… should have their childcare arrangement in place prior to scheduling an appointment"*, and *"If we are in a waitlist situation, your application will be placed on a first come, first served waiting list with a priority ranking based on income level."*

---

##### S086. Special Needs Resourcing Collaborative (SNRC) — **DEPTH-EDIT** (`prog_special_needs_resourcing`)

**Moved: the provincial row is carried; this attaches the Simcoe delivery agent.**

1. **Entity** — Two legs. County page (SNRC) + **CLH Developmental Support Services' own site**, which confirms the contract in its own words: *"Supporting infants, toddlers, and children up to the age of 12 through **Simcoe County Resource Consultation Services**, Ontario Autism Programs, and Quality Inclusive Support Services."*
2. **URLs** — `simcoe.ca/childcare/` and the two Early Intervention pages **200 LOADED-OK**; `clhmidland.on.ca` **200 LOADED-OK**.
3. **Catchment** — quoted: *"in partnership with **ELCC programs across Simcoe County**"*. County-wide; the Early Intervention landing page adds the age/geography gate: *"…infants and young children with special needs **up to six (6) years old**, or those who may be at risk of experiencing barriers to development, **who live in Simcoe County**."*
4. **In-population match, quoted** — verbatim today:
   > "Together, in partnership with ELCC programs across Simcoe County, the Special Needs Resourcing Collaborative (SNRC) foster inclusive environments, promote safe participation and ensure equitable access to programming for all children. … SNRC Consists of **Resource Consultants, Speech & Language Therapists, and Occupational Therapists.**"

   And the service description from the Early Intervention services page: *"Resource Consultants assist children from 0 to school entry who attend **licensed Early Learning environments** and whose parents are concerned about their child's physical, social, emotional or communication development."*
5. **Contact** — **CLH Developmental Support Services, 1-888-399-8394**, clhmid@clhmidland.on.ca, named on the County's live table as the "Simcoe County Resource Consultation Services" provider.
6. **Current operation** — CLH's own live site names the contract; the County hub carries June-2026 funding guidelines.

**Frame it honestly.** *"Services are free and funded through the County of Simcoe, Ministry of Education, Children's Treatment Network, Ministry of Children and Youth Services, Ministry of Community and Social Services, Ministry of Health and Long-Term Care"* — **verified verbatim today, but not where the register said it is.** It is on `/early-intervention/` (the landing page), not on `/services/` or `/contacts/`. Note also that it names **two ministries that ceased to exist in 2018–19** (MCYS and MCSS, merged into MCCSS) — the sentence is the County's current publication but its text is old. The **entry point is the child's licensed ELCC programme**, not the family: a child not in licensed care is not in this door.

---

##### S087. Adult Day Program — County of Simcoe (Georgian Village Penetanguishene + Elmvale) — **BUILD-PROGRAM**

**Every word of the register's record verified verbatim today. This is the cleanest find in the cluster.**

1. **Entity** — County of Simcoe, Seniors Services, operating two County sites. First-party.
2. **URLs** — `/residents/seniors/adult-day-programs/` **200 LOADED-OK**.
3. **Catchment** — County of Simcoe; two named sites, Penetanguishene (Georgian Village campus) and Elmvale (Springwater Township, *"since 1991"*). No wider catchment statement is published; the referral gate is the real boundary (below).
4. **In-population match, quoted** — the full eligibility list, verbatim:
   > "Live at home and are having difficulty with daily living activities · Would benefit from a small group, social, recreational and supportive atmosphere · **Have a cognitive disability and are able to cope within a more generic programs** · **Require services related to physical disability, chronic illness or condition, diminished functional and/or physical impairment, communication disability and social isolation** · **18 years of age or older** · Have a valid health card · Do not pose a risk to self or others"

   And: *"Adult day programs offer supervised programming in a community setting for adults, including those with **Dementia and physical disabilities**."*
5. **Contact** — Georgian Village, 101 Thompsons Road, Penetanguishene L9M 0V3, **(705) 549-6277**, Mon–Fri 9 a.m.–4 p.m. · 17 Allenwood Drive, Elmvale L0L 1P0, **(705) 322-4786**, Mon–Thu 9 a.m.–3 p.m. Referral/waitlist: **310-2222 (no area code) / 1-888-721-2222**.
6. **Current operation** — live per-day fee, live per-site activity calendars, current per-site hours, and a funding statement: *"The Adult Day Program is funded in part by the Ontario Ministry of Long-Term Care."*

**Frame it honestly.** Three things a family needs before they get their hopes up. **(a) You cannot self-refer** — *"**Ontario Health at Home manages the wait list and referral process for Adult Day Programs**"*, so the door is a care coordinator and there is a waitlist. **(b) It costs money** — **"$26.50 + HST per person, per day"**, lunch and afternoon snack included, bathing/shower on a fee-for-service basis. **(c) The missed-day rule bites**: *"required to notify the program 48 hours in advance or will be charged 1/2 program attendance fee for the missed day. No Shows will incur full program costs for missed day."* And **transport is on you** — *"Transportation to the program is the responsibility of the attendee"*, with the page suggesting Red Cross Transportation 705-721-3313 and Community Reach Transportation 705-528-6999.

This row is simultaneously a respite entry — the page's own stated goal is *"to provide daytime respite, support and education for families and caregivers"* — and it sits under a `/residents/seniors/` URL where nothing disability-shaped would ever look.

---

##### S088. Property Tax Deferral Program — City of Barrie — **BUILD-PROGRAM**

1. **Entity** — City of Barrie, Service Barrie. First-party.
2. **URLs** — the deferral application page **200 LOADED-OK**; `barrie.ca/services-payments/property-taxes` **200 LOADED-OK** (the register had not loaded this one).
3. **Catchment** — City of Barrie. Separated city, levies its own tax, so this is Barrie's own instrument and does not overlap S023.
4. **In-population match, quoted** — verbatim today:
   > "The Property Tax Deferral Program is available to any property owner aged 65 or older **and/or any individual who is currently receiving benefits under the Ontario Disability Support Program**. All property taxes must be paid up to date in order to apply for the program."
   > "Eligible property owners will have their property taxes 'frozen' at their base year amount (the year prior to the application.) … The tax deferrals are **interest free**, however, the total deferral amount must be **re-paid in full when the property is sold.**"
   > "A new application must be completed each year **by August 31** to confirm continued eligibility in the program."
5. **Contact** — Service Barrie, **70 Collier Street, Barrie ON L4M 4T5**, **705-726-4242**, ServiceBarrie@barrie.ca. Apply via Service Barrie Online → Property Tax Rebates, Deferrals & Adjustments.
6. **Current operation** — site footer "© 2026 City of Barrie"; live site-wide alert.

**Movement on the currency claim.** The register cited a *"page banner 'Updated: February 12, 2026'"*. That date belongs to the **site-wide emergency alert** ("State of Emergency to Address Encampments"), which sits above every page on barrie.ca — **the deferral page itself carries no date**. Its worked example still says *"if applying in 2022"*. Don't cite Feb 12 2026 as this page's freshness.

**Frame it honestly.** This is a **deferral, not a rebate** — the money is owed and comes due in full when the house is sold. And it must be re-applied for **every year by August 31**; phrase it as a standing annual deadline so the row reads correctly both before and after any given year's date.

---

##### S091. Kerry's Place Autism Services — Simcoe County Autism Consultation — **BUILD-PROVIDER**

1. **Entity** — Real and independently verified. Kerry's Place Autism Services is a live Ontario autism provider; its own site (`kerrysplace.org`, 200 LOADED-OK) carries news dated **August 12, 2026**, and its own contact directory places Simcoe in its Central Region: *"Central Region consists of seven different geographical areas including, Dufferin, Halton, Peel, **Simcoe County**, Waterloo, Wellington, and York Region."*
2. **URLs** — `kerrysplace.org` and `/about-us/contact-kerrys-place/` **200 LOADED-OK**. The County's Early Intervention contacts and services pages **200 LOADED-OK**. `kerrysplace.org/locations/` and `/services/` are **404** (guessed).
3. **Catchment** — County's own words: *"The following service agencies and providers serve children and families **in Simcoe County**."* Early Intervention is bounded by the landing page: *"up to six (6) years old … who live in Simcoe County."*
4. **In-population match, quoted** — from the County's Early Intervention services page, verbatim today:
   > "Autism Consultants have in-depth knowledge of the challenges facing families and children **diagnosed with Autism Spectrum Disorders**. They are also an expert source of information and can help families link to the various services and supports available. An Autism Consultant can meet with your child and family to help you identify and connect with programs, services, educational workshops and parent supports that are best suited to your individual needs."
5. **Contact** — **⚑ the register's number does not match Kerry's Place's own directory.** The County table says **705**-713-6808 ext. 350. Kerry's Place's own contact page gives, for the region that covers Simcoe: **17345 Leslie Street, Suite 200, Newmarket ON L3Y 0A4 · Toll Free 1-833-77-KERRY (1-833-775-3779) · (905) 713-6808**. Same seven digits, different area code. Build the row on **1-833-775-3779**, which is first-party and current, and treat the County's 705 + ext. 350 as unverified.
6. **Current operation** — first-party, dated 2026-08-12.

**⚑ Frame it honestly — and this applies to S086, S091, S092 and S093 alike.** The County's Early Intervention contacts table is the single source for these designations, **and that table is demonstrably stale in other rows**: it names *"The North Simcoe Muskoka **Local Health Integration Network (NSM LHIN)**"* and *"healthcareathome.ca"* for Nursing (LHINs were dissolved in 2021 and the successor is Ontario Health atHome), and it points to *"ctn-simcoeyork.ca"* for CTN (whose live domain is ctnsy.ca). So "named in the County's live table" is **not** by itself currency evidence for any provider designation. Each one needs its own leg — S093 has a strong one, S091 has a partial one, S092 has none first-party.

---

##### S092. Children's Therapy Services — Orillia Soldiers' Memorial Hospital — **BUILD-PROVIDER**

1. **Entity** — OSMH is real and current (`osmh.on.ca` 200 LOADED-OK; "2026-2031 Strategic Plan", "2025-2026 Annual Report to the Community", footer "© 2026 Soldiers' Memorial Hospital").
2. **URLs** — `osmh.on.ca`, `/rehabilitation/`, `/paediatrics/` all **200 LOADED-OK**. `/programs-services/childrens-therapy-services/` and `/childrens-therapy-services/` both **404**. The County EI contacts page **200 LOADED-OK**. New leg: `nsmhealthline.ca/displayservice.aspx?id=206467` **200 LOADED-OK**.
3. **Catchment** — **⚑ moved.** The register wrote "children and families in Simcoe County… Orillia and area". The healthline record's Area Served field says **"Simcoe North"** — not the county. Carry Simcoe North.
4. **In-population match, quoted** — the County's page gives the two service descriptions: Psychological Assessment — *"Assessment and diagnosis for children – up to school entry or age five (5) – **with developmental challenges**"*; Social Work — *"short-term counselling for **parents of children with special needs** who are having trouble coping with their situation."* The healthline record gives a tighter gate: **"Children from birth to school entry or 6 years of age who have functional limitations"**, and the service description *"Assessment, treatment and consultation for children with symptoms of **developmental, neurological and/or orthopedic** conditions * assessments on site, at home or pre-school."*
5. **Contact** — 170 Colborne Street West, Orillia ON L3V 2Z3 · **705-325-2201 ext 6753** · fax 249-888-9688 (County table) / 705-330-3229 (healthline) · Mon–Fri 8 a.m.–4 p.m. · Regional Program Manager, Children's Services: **Michelle Misener, 705-325-2201 ext 3752**. **Intake is not this number** — *"For all Intakes, contact Children's Treatment Network 1-866-377-0286."*
6. **Current operation** — healthline record *"last completely updated on **June 2, 2026**"* with a named current manager. **But this is a directory.**

**⚑ Frame it honestly. OSMH does not publish this service on its own website.** Method, 2026-08-20: fetched `osmh.on.ca` root, `/rehabilitation/` and `/paediatrics/`; the paediatric outpatient list (Outpatient Clinic, Oncology, Diabetic Education, Neonatal Follow Up, Complex Care, CHAT, Eating Disorder, Asthma) contains **no children's therapy / OT / PT / SLP line**, and the Rehabilitation page describes a general inpatient/outpatient service requiring a physician referral. Two guessed paths 404. So the provider name and the direct number rest on two directories plus a County table with known stale rows. **The safe way to ship this is by its intake route, which is first-party-confirmed**: send families to CTN Intake 1-866-377-0286. Also **do not write "free"** — the healthline says **"Fees: Covered by OHIP"**, which is a different statement.

The register's other movement: it noted two published numbers (705-558-2260 and 705-325-2201 ext. 6753) "both from the same County page". Confirmed — 705-558-2260 is the top-line "Children's Therapy Services, OSMH" entry point and ext. 6753 is the by-service number. OSMH's own site gives 705-325-2201 as the Paediatric Department main line. Phone ledger below.

---

##### S093. Centre for Behaviour Health Sciences — Mackenzie Health — **BUILD-PROVIDER**

**Fully verified first-party. The strongest provider find in this modality, and the register understated it.**

1. **Entity** — Mackenzie Health, a public hospital. First-party page located and loaded today (the register's `/en/our-services/…aspx` URL form is a 404; the live one is `mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences`, **200 LOADED-OK**).
2. **URLs** — first-party page 200 LOADED-OK; County EI services page 200 LOADED-OK. Two independent publications of the same eligibility prose, near word-for-word.
3. **Catchment** — quoted first-party: *"Services are offered in **York Region and Simcoe County**."* And it has a physical Simcoe presence: **"Community-based location (Barrie), 570 Bryne Drive Unit H, Barrie, ON L4N 9P6."**
4. **In-population match, quoted** — first-party, verbatim today:
   > "Mackenzie Health's Centre for Behaviour Health Sciences provides care for individuals who have a **developmental disability with a significant cognitive delay, autism or are living with the effects of an acquired brain injury**. Services are offered in York Region and Simcoe County."
   > "The type of service offered is determined by evaluation of needs and may be provided through individual and/or group support. **Behaviour intervention is provided to children and adults** through a comprehensive assessment followed by positive-based teaching and programming. A full range of challenging needs are addressed and include general management issues, aggression, self injury, skill promotion and social problem solving."
5. **Contact** — Barrie: **705-728-9143 or 1-888-577-6955**, fax 705-728-7456 (the toll-free is new — the register had only the local number). Richmond Hill: Pateras Plaza, 13311 Yonge Street, Richmond Hill ON L4E 3L6, 905-773-2362 / 1-888-557-5550. French on request: *"Les services sont disponibles en français sur demande… York Region 1-888-557-5550 **Simcoe County 1-888-577-6955**."*
6. **Current operation** — live hospital programme page carrying a current A–Z listing, sibling programmes (Autism Services, ABI Adult Day Program, York-Simcoe Brain Injury Services) and current contact blocks.

**Frame it honestly.** Cost is not published on either page — don't assert free. For **adults**, the route in is Developmental Services Ontario (**1-855-277-2121**), not the clinic; for **children in York** it is 905-773-2362. The adult DSO gate is the part that decides whether a Simcoe family gets in at all.

---

##### S094. Barrier-Free / Modified Units — Simcoe County Housing Corporation — **DEPTH-EDIT** (`prog_simcoe_subsidized_housing`)

**Moved: already carried, more than the register realised.** `prog_simcoe_subsidized_housing.diagnosis_gate_notes` already says *"The accessible/modified-unit stream is the disability hook — it requires a physician's written verification of disability plus a Housing Preference Availability Form"*, and its notes already carry *"contact 705-725-7215 press 3"*.

1. **Entity** — County of Simcoe / Simcoe County Housing Corporation. First-party.
2. **URLs** — `/residents/housing/access-to-housing/` **200 LOADED-OK**.
3. **Catchment** — County social housing stock. **No service-area statement is published on this page** (see §3c). The only geographic naming is the Housing Resource Centres list, which names Barrie and Orillia.
4. **In-population match, quoted** — verbatim today:
   > "The County of Simcoe offers **modified or Barrier-Free (BF) units, which are identified on housing applications.** All new County-owned affordable housing builds include barrier-free units. … **If you or someone you are assisting requires a modified or barrier-free unit, please contact Simcoe County Housing Corporation at 705-725-7215, then press 3.**"

   The underlying RGI gate, also verbatim today: *"at least one member in your household must be **16 years or older** … You may not have assets worth more than **$50,000**."*
5. **Contact** — Simcoe County Housing Corporation, **705-725-7215, press 3**.
6. **Current operation** — live page with current stock figures: *"currently owns and operates **1,292 RGI units, and 360 affordable units**, countywide."*

**⚑ One carried claim I could not verify today.** The carried row says the accessible stream *"requires a physician's written verification of disability plus a Housing Preference Availability Form."* **The Access to Housing page says no such thing as of 2026-08-20** — it says only that BF units "are identified on housing applications" and to call and press 3. Method: full-text search of the fetched body; zero hits for physician / verification / Housing Preference. Either re-source that requirement or drop it — do not leave an unsourced documentary hurdle in a row a family plans around.

**Frame it honestly.** Carry the caregiver clause verbatim — *"if you **or someone you are assisting**"* — it is one of the very few places a County page addresses the caregiver directly. And carry the wait: the County publishes no wait time on this page.

---

##### S095. Temporary Care Assistance — County of Simcoe — **BUILD-PROGRAM**

1. **Entity** — County of Simcoe, Ontario Works. First-party. Not carried anywhere in `programs.csv`.
2. **URLs** — `/residents/ontario-works/financial-assistance/` **200 LOADED-OK**.
3. **Catchment** — County OW service area; department-level statement covers Barrie and Orillia.
4. **In-population match, quoted** — verbatim today, and the register's figures are exact:
   > "Temporary Care Assistance refers to assistance that is available to an adult who is caring for a child who is **not their natural or adopted child** and they are not receiving money to provide for the child's basic needs from another agency such as the Children's Aid Society. **The income and assets of the adult applying for Temporary Care Assistance is not taken into consideration** when determining eligibility for Temporary Care Assistance. The maximum amount of assistance that may be issued for a child in temporary care is **$274 for the first child and $224 for each additional child**. The maximum amount of assets a child in temporary care can have is **$500 per child**."
5. **Contact** — 705-722-3132, any County OW office.
6. **Current operation** — live page; the same page publishes current EFT overpayment-repayment instructions (owpayments@simcoe.ca) and the current Advanced Age Allowance figure.

**Frame it honestly.** This is a **disability-adjacent** row, not a disability row — there is **no disability eligibility prose here at all**. The register was right to say the hook is caregiving. What makes it belong in the landscape is the carer-income exemption combined with the child-care door: the child care page independently names *"in receipt of Ontario Works Temporary Care Assistance"* as a qualifying route into fee subsidy. A grandparent raising a disabled grandchild qualifies on the **child's** means, not their own. Don't dress it up as a disability benefit.

---

##### S099. Canada-Ontario Housing Benefit — Simcoe allocation — **OPEN**

Full evidence in **Probe 5**. Six tests: entity ✓ (County of Simcoe as Service Manager, plus the Ontario Ministry of Finance); URLs ✓ (both 200 LOADED-OK); catchment ✓ (County of Simcoe, undifferentiated); eligibility — **not stated at the local level on either source**; contact ✓ (Ministry of Finance 1-888-544-5101, TTY 1-800-263-7776, verified on the page today); current operation — **contradictory**.

**Why OPEN and not SHIP:** the register's proposition is "CLOSED, and here is the Ministry number". The County's own council report from **two months before this sweep** records a **Year-7 allocation of $1,345,000 for 160 households** and a Take-Up Plan submitted 2026-06-10, targeting *"households experiencing homelessness or at risk of homelessness, households transitioning from time-limited rent supports, and other priority households identified through local housing and homelessness service pathways."* Meanwhile the public page still describes **Year 5** and October 2024. Shipping "closed" would be a wrong answer to a Simcoe family; shipping "open" would be a different wrong answer. The wording that is true either way is in Probe 5.

**What would settle it:** one call to County Housing (705-725-7215) asking whether there is any way for a household to be considered for COHB today and, if so, which County service makes the referral. Phone ledger below.

---

##### S122. EmployNext (powered by Serco) — Employment Ontario SSM, Kitchener-Waterloo-Barrie — **BUILD-PROVIDER**

1. **Entity** — Two legs: `employnext.ca` and `kwb.employnext.ca` (both 200 LOADED-OK), plus the County of Simcoe's own 2026-04-21 news release naming EmployNext as SSM. Self-described: *"**EmployNext, powered by Serco** is a partner of the Government of Ontario and combines the latest job search tools with effective community resources and partners to provide employment services for both jobseekers and employers in Kitchener – Waterloo – Barrie."*
2. **URLs** — `/`, `/about-us/`, `/service-providers/` all **200 LOADED-OK**. `serco.com/na/employnext` 403; `employnext.ca/kitchener-waterloo-barrie/` 404 (both guessed, both as the register recorded).
3. **Catchment** — quoted verbatim from its own About page, and the omission is real: "Penetanguishene, Midland, Tay, Tiny, Gravenhurst, Severn, Oro-Medonte, Orillia, Ramara, Wasaga Beach, Collingwood, Springwater, Clearview, Essa, Innisfil, East Gwillimbury, Adjala-Tosorontio, New Tecumseth, Bradford West Gwillimbury, Shelburne, Mono, Orangeville, Minto, Wellington North, Erin, Mapleton, Centre Wellington, Woolwich, Wellesley, Perth East, Wilmot, North Dumfries, Cambridge, Puslinch, Guelph/Eramosa, Guelph." **15 of the 16 Simcoe members plus Orillia. Barrie is absent from the list of a catchment named after it.** Say so plainly rather than papering over it.
4. **In-population match** — **NO-ELIGIBILITY-PROSE, correctly.** This is a system manager, not a programme; the disability hook lives in the providers it contracts. Ship it as routing infrastructure, not as a service.
5. **Contact** — **⚑ resolved, and it moves the register.** The register logged *"no public SSM phone published — contact form only"* and put it on the phone ledger. `kwb.employnext.ca` publishes one today: **+1-888-319-7197**. Jobseeker registration: `kwb.employnext.ca/jobseekers/`.
6. **Current operation** — live site; the County's April-2026 news release is the independent dated leg.

**Frame it honestly.** A family never contacts the SSM — they contact a contracted provider. **And I could not re-verify the contracted-provider directory today.** The cards on `/service-providers/` are injected client-side by the `locatoraid-pro` plugin; they are absent from the served HTML and the page's WP REST content field is empty (page `modified` 2023-09-22). Method: fetched the page (200, 145,508 bytes), searched for provider names — zero; pulled `wp-json/wp/v2/pages/68` — content empty; the browser extension lacks host permission for this domain. **The provider list exists but is not machine-readable from here as of 2026-08-20.**

---

##### S123. Deaf Access Simcoe Muskoka — **BUILD-PROVIDER**

1. **Entity** — Two independent legs beyond the SSM directory: **`deafaccess.ca` itself** (200 LOADED-OK, with a `/employment-services/` page) and the **211 employment record** (200 LOADED-OK, "Last Verified On November 19, 2025").
2. **URLs** — `deafaccess.ca` 301s to `www`, then **200 LOADED-OK**; `/employment-services/` **200 LOADED-OK**; `211north.ca/record/71090671/?alt=1` **200 LOADED-OK**. The SSM directory card itself could not be re-read (see S122).
3. **Catchment** — Simcoe and Muskoka, office in Barrie. First-party framing: *"…their families, and the community **from across the region**."*
4. **In-population match, quoted — ⚑ and the register has the gate wrong.** The register wrote the eligibility as the org's Deaf/HoH description, implying a Deaf-only service. The actual eligibility statements are broader:
   > 211: "Eligibility: **Individuals of legal working age must be resident of Ontario and eligible to work in Canada.** … Services at this site are **open to all client groups** but have a **special focus on Deaf, deafened and hard of hearing people as well as those living with other barriers to using spoken communication**."

   First-party service description: *"Our Employment Services consultants specialize in working with individuals who have identified **hearing loss as a barrier** to finding or maintaining employment. Staff is fluent in **American Sign Language, English and French**, and work alongside individuals in their preferred language or mode of communication (speech reading, sign supported speech, text)."*

   **This is a general Employment Ontario site with a Deaf/HoH specialism, not a Deaf-only service.** That is a materially more useful fact.
5. **Contact** — **11 Victoria St, Unit 214, Barrie ON L4N 6T3** · **(705) 728-3577** · **TTY (705) 728-3599** · **toll-free 1-844-728-3511** (new) · fax 705-728-7613 · info@deafaccess.ca. Named staff from the 211 record: Employment Specialist **Yolanda Soos Anglin**; Executive Director **Sari Russell**.
6. **Current operation** — first-party site carries a "Community Picnic – Saturday, June 6, **2026**" and a March 2026 dated item; the 211 record verified Nov 19, 2025.

**Frame it honestly.** The Employment-Ontario funding is corroborated indirectly, not directly: the 211 record lists **Better Jobs Ontario** and the **Canada-Ontario Job Grant** — both Employment Ontario programmes — under this site, and 211 gives **"Fees: None"**. Deaf Access's own employment page says neither "free" nor "Employment Ontario", and it does flag one paid item: *"Sign language CLASSES for employees working alongside culturally deaf staff or consumers (**fee for service**)."* Say the employment services are Employment Ontario–funded and free, sourced to 211, and note the sign-language classes are charged.

---

##### S126. On Solid Ground Inc. — OAP Caregiver-Mediated Early Years provider (Project ImPACT), Barrie — **BUILD-PROVIDER**

1. **Entity** — Two legs: named on a ministry page and its own site. Ontario's CMEY page, verbatim: *"**On Solid Ground Inc.** · Program offered: **Project ImPACT** · Local areas served: **York and Simcoe** · info@osgbehaviour.ca · **705-984-4441** · http://www.osgbehaviour.ca"*.
2. **URLs** — ontario.ca CMEY **200 LOADED-OK** ("Updated: May 08, 2026"); `osgbehaviour.ca` and `/contact` **200 LOADED-OK**.
3. **Catchment** — two grains, quoted. Ministry: **"York and Simcoe"**. Its own site: *"Serving Barrie - Simcoe County, York Region, Peterborough and The Kawartha's"* and *"Serving Simcoe County, York Region, Peterborough & Kawartha's"*. Use the ministry grain for the OAP stream — that is the one that binds.
4. **In-population match, quoted** — *"Most children who are **12 to 48 months old** and **registered in the Ontario Autism Program** are eligible to receive caregiver-mediated early years programs."* And per-programme: *"For: children 12 to 48 months (4 years) at start of intervention."* OAP registration is the diagnosis gate.
5. **Contact** — **89 Edgehill Drive, Barrie ON** · **(705) 984-4441** · info@osgbehaviour.ca. Second site: 354 Charlotte St, Peterborough ON. The phone matches the ministry table exactly.
6. **Current operation** — ministry page "Updated: May 08, 2026"; its own site carries a live "OAP Caregiver Program" section.

**Frame it honestly.** The clinic is a mixed public/private operation — its site sells Eating & Feeding Intervention and ABA alongside the funded OAP stream, and its page title is literally "OAP Provider — Autism Services Barrie Peterborough ABA". **The ministry-funded, no-fee part is Project ImPACT under CMEY, and access is via AccessOAP/the CMEY selection process, not by walking in.** Say that, or a family books a fee-for-service assessment thinking it is covered. Also worth carrying: *"Online/virtual programs: yes, for families located anywhere in Ontario as space allows"* — so geography is not an absolute bar.

---

##### S128. Simcoe County Infant and Child Development Program — sponsoring agency Empower Simcoe — **DEPTH-EDIT** (`loc_empower_simcoe`)

1. **Entity** — Two legs: the OAICD provincial member directory and the County's own Early Intervention contacts table, both naming Empower Simcoe, at Empower's exact carried address and phone.
2. **URLs** — `ontario.ca/page/infant-child-development-program` **200 LOADED-OK** ("Updated: April 15, 2026"); `oaicd.ca/memberdirectory/simcoecountyinfantandchilddevelopmentprogram` **200 LOADED-OK**; `simcoe.ca/…/early-intervention/contacts/` **200 LOADED-OK**. The register's note stands: the `oaicd.ca/wp-content/uploads/2017/06/OAICD-Directory-2022-January-2022-no-appendix.pdf` path **redirects to the live HTML directory — it is not a 2022 PDF and must not be cited as one**. `oaicd.ca/find-a-program/` 404.
3. **Catchment** — directory fields, verbatim: **`Area: Simcoe County`** · **`Includes: Alliston, Barrie, Bradford, Collingwood, Innisfil, Midland, Orillia, Penetanguishene`**. Note that "Includes" names **Barrie and Orillia** — an independent corroboration of the catchment probe from a provincial association's directory. The County's own EI landing page bounds it: *"up to six (6) years old … who live in Simcoe County."*
4. **In-population match, quoted** — ontario.ca: *"Your child is eligible for the program: if you have concerns about your child's development · from birth until they start school. **No medical diagnosis is required.**"* County description: *"Infant and Child Development Workers who are specialists in infant and child development and early years mental health provide **in-home services** to families with children birth to school entry who have a **developmental disability and/or risk of developmental delay**."*
5. **Contact** — **39 Fraser Court, Barrie ON L4N 5J5** · **705-726-9082 ext. 2281** · fax 705-720-1083 · Manager **Michele Kapteyn ext. 2377**, mkapteyn@empowersimcoe.ca · Supervisor **Corrie Patton ext. 2292**, cpatton@empowersimcoe.ca. **"Sponsoring Agency: Empower Simcoe"** verified verbatim in the directory markup.
6. **Current operation** — Empower Simcoe is demonstrably operating (posts to 2026-08-12, see S169); ontario.ca ICDP page updated 2026-04-15.

**The edit.** `loc_empower_simcoe.administers_programs` is **empty**; `prog_icdp` is a carried provincial row with **no Simcoe delivery agent attached**. Attach it, with the extension and both named staff. In practice the front door is the SmartStart Hub, 1-866-377-0286.

**Frame it honestly.** *"No medical diagnosis is required"* is the sentence that matters to a worried parent — carry it verbatim. It is the lowest-threshold developmental door in the county.

---

##### S131. Ontario Health atHome School Health Support Services — the public-school therapy carve-out — **DEPTH-EDIT** (`loc_oh_athome_nsm`)

**This is the most consequential correction in the cluster and it verifies exactly.**

1. **Entity** — Ontario Health atHome. First-party.
2. **URLs** — `/community-care/school-supports/school-support-services/` **200 LOADED-OK**; `/services/school-health-support-services/` **301 → /document/school-health-support-services-fact-sheet/**, 200; `/region/central/` and `/region/north-simcoe-muskoka/` **200 LOADED-OK**; `nsmhealthline.ca/displayService.aspx?id=203498` **200 LOADED-OK**, "last completely updated on July 24, 2026".
3. **Catchment** — the healthline record's Area Served field reads **"North Simcoe; Muskoka"**. The three southern municipalities (Bradford West Gwillimbury, New Tecumseth, Adjala-Tosorontio) fall to Central; that split is settled and I did not re-derive it.
4. **In-population match, quoted** — the carve-out, verbatim today:
   > "**Please note: Therapy services are not offered through Ontario Health atHome.** If you are looking for school-based therapy services in public schools, you can find the information through the provincial **Children's Treatment Centres**."

   The public-school service list is only: **Nursing · Diet and nutrition counseling · Information and referral services · Coordination of services.** OT, PT and SLP appear **only** under Private School and Home Schooling. Eligibility, identical across public and private: *"Has a valid Ontario health card · Is registered as a student at a school as defined under the Education Act · **Would experience a significant disruption in school attendance, instruction or participation without the support of this program**."* Home schooling swaps the third for *"Has a valid letter of satisfactory instruction from their local school or local school board."* And the rationing rule: *"These supports are provided on a **priority-needs basis** and children with complex needs requiring assistance in order to safely attend school are the top priority."*
5. **Contact** — OH atHome NSM, 15 Sperling Dr Suite 100, Barrie ON L4M 6K9, **705-721-8010**, toll-free 1-888-721-2222, NSM.Patient.Relations@ontariohealthathome.ca. **Home-schooling self-referral: 1-833-515-1234.** Public and private school: *"A referral from the student's **school principal or special education representative is required**. … Eligible services will not be initiated until a referral is received from the school and an assessment and care plan have been completed by a care coordinator."*
6. **Current operation** — live programme page with current referral wording; healthline record updated 2026-07-24.

**The edit.** `loc_oh_athome_nsm.plain_language_summary` currently reads *"It arranges in-home nursing, personal support, **therapies, school-based services**, long-term-care placement and help finding community services."* Read by a parent asking who provides school OT, that sentence sends them to the wrong door. Split it: OH atHome for **school nursing and coordination** in public schools, **CTNSY/CTN (1-866-377-0286)** for school-based therapy.

**⚑ Movement — one register claim does not hold.** The register wrote that this page *"independently corroborates"* the Highway-89 boundary. **It does not.** Method, 2026-08-20: full-text search for "highway 89 / hwy 89 / hwy. 89" across the fetched bodies of the OH atHome school-support page, the fact-sheet page, `/region/central/`, `/region/north-simcoe-muskoka/` and the nsmhealthline record — **zero hits in all five.** The healthline says only "North Simcoe; Muskoka". **The only place I found the Highway-89 line anywhere this session is the 211 Red Cross Meals on Wheels record (S072).** Do not present it as an OH atHome-published boundary.

---

##### S133. Which OAP streams our carried Simcoe agencies actually deliver — **DEPTH-EDIT** (`loc_ysan`, `loc_empower_simcoe`, `loc_ctn_simcoe_york`)

1. **Entity** — ministry pages + YSAN's own site. Both first-party.
2. **URLs** — ETS **200 LOADED-OK** ("Updated: May 08, 2026"); CMEY **200 LOADED-OK** ("Updated: May 08, 2026"); FFS **200 LOADED-OK** ("Updated: April 02, 2026"); `ysanetwork.ca/entry-to-school/` and `/caregiver-mediated-early-years-services/` **200 LOADED-OK** (the `www` forms 301).
3. **Catchment** — ETS: *"Local areas served: **York, Simcoe**"*. CMEY: *"Local areas served: **York Region and Simcoe County**"*.
4. **In-population match, quoted** — ETS: *"registered in the Ontario Autism Program · **between three to six years old as of December 31 in the year they are starting school** · starting kindergarten or Grade 1 for the first time."* CMEY: *"Most children who are **12 to 48 months old** and registered in the Ontario Autism Program are eligible."* FFS: *"**Everyone registered in the Ontario Autism Program is eligible** to receive foundational family services."*
5. **Contact** — **OAPintake@ctnsy.ca · 1-866-377-0286 ext. 200** — the extension is new and it fills `loc_ysan`'s empty phone field.
6. **Current operation** — ministry pages dated April/May 2026; YSAN's own pages live.

**The edit.** The ministry's own ETS table names the delivery partners verbatim: *"York Simcoe Autism Network (YSAN) · **Partnered with: Kinark Child and Family Services, Children's Treatment Network, CLH Developmental Support Services, Empower Simcoe, Kerry's Place Autism Services, Mackenzie Health**."* Four of those six are carried Simcoe rows that say nothing about delivering an OAP stream. YSAN's CMEY streams are **PRT and PLAY Project**; On Solid Ground's is **Project ImPACT** (S126). `loc_ysan` has empty phone, address and intake_url — fill the phone.

**⚑ Frame it honestly — the register missed the gate that decides everything.** YSAN's own Entry to School page says:
> "The ETS program is available at no cost to families registered in the Ontario Autism Program (OAP) **and who have received an invitation from the Ministry of Children, Community and Social Services to participate.** … **If you have received your invitation to register** for the Entry to School program and your child will be enrolled in a school in York Region or Simcoe County in the upcoming school year, you can register by phone at 1-866-377-0286 ext. 200."

A family cannot apply for Entry to School. **They must be invited by MCCSS.** Ontario's own ETS page states the three eligibility criteria without mentioning the invitation. If we ship the ministry's three criteria alone, we tell a parent they qualify for something they cannot ask for. Carry the invitation gate.

---

##### S136. Simcoe Muskoka District Health Unit — the body, eight offices — **BUILD-PROVIDER**

All six tests pass; full evidence in **Probe 6**. Entity ✓ (HPPA-mandated, own Board of Health, live under its own name); URLs ✓ (locations, contact, profile all 200 LOADED-OK; the register's known dead footer link re-confirmed dead; `sitemap.xml` 404); catchment ✓ (*"eight office locations across Simcoe County and the District of Muskoka"*, with Barrie and Orillia each having their own office); eligibility — **NO-ELIGIBILITY-PROSE at the organisation level, correctly** (the hooks are S137 and S138); contact ✓ (Health Connection **705-721-7520 / 1-877-721-7520**, Mon–Fri 8:30–4:30, *"Interpretation is available in over 200 languages"*, after-hours public health emergencies 1-888-225-7851); current operation ✓ (per-office lunch closures, a 2026 Board Orientation Manual, an open tender RFP26-07, a 2026–2029 strategic plan).

**Frame it honestly.** An entire tier is missing from Layer 1 — `local_resources.csv` carries **no public-health-unit row for Simcoe at all**. This one body is the enrolment point for a carried provincial row (`prog_healthy_smiles`) that currently has no Simcoe agent, and the delivery agent for HBHC and for publicly funded dental treatment. Also carry the geographic hole: **no Alliston/New Tecumseth office — south Simcoe is served from Cookstown.**

---

##### S137. Healthy Babies Healthy Children — SMDHU — **BUILD-PROGRAM**

1. **Entity** — SMDHU, delivering a provincial programme. First-party.
2. **URLs** — `/HealthUnit/Services/HealthyBabiesHealthyChildren.aspx` **200 LOADED-OK**.
3. **Catchment** — SMDHU's whole catchment, Simcoe + Muskoka, Barrie and Orillia included. **No narrower statement is published on the page** — method: full-text search, 2026-08-20.
4. **In-population match, quoted** — the developmental hook, verbatim:
   > "The HBHC Program may be for you if you are pregnant, have an infant or a pre-school child, and • **have concerns about your child's growth and development and need support with how you help your child reach their milestones** • would like support with building and maintaining a strong bond and connection with your child • are interested in support with adjusting to postpartum changes and parenthood • need support with understanding your new baby and how to respond to them • would like support meeting your parenting goals • have other needs that make pregnancy and parenting challenging like housing, finances, your own health, being new to Canada"

   Scope: *"a **voluntary** program for families who may benefit from additional support **during pregnancy or any time up until children begin school**"*, and *"provides **free** home visiting services."*
5. **Contact** — **705-721-7520 ext. 6850** · fax 705-734-9265 · toll-free 1-877-721-7520 · 15 Sperling Dr, Barrie. Online HBHC Referral Form.
6. **Current operation** — page footer **"Updated: August 5, 2026"** — fifteen days before this sweep. First-party and dated.

**Frame it honestly.** Carry the gate with the offer so the row does not over-promise:
> "**Please Note: Referral to the Program does not guarantee Home Visiting Service for Clients.** Eligibility for the Home Visiting Program is based on assessments completed by a Public Health Nurse at the time of referral."

**Bonus find — and it is a second, dated, government leg under the Indigenous block.** The same page names the Indigenous/Métis HBHC providers in Simcoe: **Métis Nation of Ontario, offices in Barrie and Midland, servicing Simcoe County and Muskoka, OneMNO 1-800-263-4889 ext. 7**; **Barrie Native Friendship Centre, 705-619-4311**; **Georgian Bay Native Friendship Centre, 705-526-5589 ext. 260.** That is a health-unit page dated 2026-08-05 confirming BNFC and MNO-Midland are currently delivering — which is the only dated evidence I have that BNFC operates at all (see S242).

---

##### S138. SMDHU Dental Clinics (Barrie + Gravenhurst) — **BUILD-PROGRAM**

All six tests pass; full quotes in **Probe 6**. Entity ✓; URL ✓ (**200 LOADED-OK**, 322,691 bytes, body read); catchment ✓ (SMDHU catchment, but **only two treating sites — Barrie and Gravenhurst**, so a family in Midland or Alliston travels); eligibility ✓ (quoted, with the ODSP "basic dental care" / OW "emergency" distinction); contact ✓ (**Barrie — 80 Bradford Street, Suite 403, L4N 6S7, "Enter building via door #5"**; **Gravenhurst — 2-5 Pineridge Gate, P1P 1Z3**; booking **1-877-721-7520 ext. 8818**; Oral Health fax 705-734-9369); current operation ✓ (live tele-dentistry and waitlist process).

**Frame it honestly.** *"Some appointment requests will be added to a waitlist"* and you may be offered *"a **tele-dentistry consultation appointment** with a dentist"* rather than a chair — say so. Bring *"proof of your valid coverage and identification"*. And carry the caregiver accommodation verbatim, because it reads as a restriction until you read it properly: *"You will be asked to attend your appointment alone when possible or **limit your visit to one caregiver if you are a parent of a young child or a substitute decision maker for a client**."*

The decisive fact for the landscape: an **ODSP recipient aged 18–64 can be treated at the health unit clinic**. That is a local delivery agent for the ODSP dental benefit we do not carry, and the direct analogue of `prog_toronto_public_health_dental` which we do.

---

##### S139. The CDCP × Healthy Smiles Ontario interaction — **DEPTH-EDIT** (`int_healthy_smiles_excludes_cdcp_under_18`) — **⚑ and it contradicts a carried row**

1. **Entity** — SMDHU. First-party.
2. **URLs** — `/Topics/Dental/FinancialHelp.aspx` **200 LOADED-OK**. **canada.ca was unreachable from this session** (see §2b) — I could not read the CDCP's own wording today and I am not going to assert it.
3. **Catchment** — SMDHU states it for Simcoe + Muskoka; the underlying interaction is province-wide.
4. **In-population match** — NO-ELIGIBILITY-PROSE; this is a programme-interaction fact.
5. **Contact** — HSO help line **705-721-7520 / 1-877-721-7520 ext. 8804**.
6. **Current operation** — live page reflecting the current expanded-CDCP position.

**All three of the register's statements verified verbatim today:**
> Children: "**Families may apply for both the Healthy Smiles Ontario program and the Canadian Dental Care Plan if eligible and benefits can be coordinated.**"
> Adults: "Canadian Dental Care Plan – Eligibility for adults continues to expand - visit CDCP for updates and the most current information. **SMDHU does not provide services under this plan.** Please visit the Sunlife website for a list of dental providers that accept CDCP."
> And a fourth the register missed, for seniors: "Individuals may enroll in both programs, but **coordination of benefits is not supported**" (OSDCP × CDCP — 65+, out of V1 scope).

**⚑ The find that matters, and it is a conflict with our own data.** We carry `int_healthy_smiles_excludes_cdcp_under_18`, whose description reads:

> "CDCP eligibility requires no other dental coverage. Enrolment in Healthy Smiles Ontario counts as other dental coverage. Therefore for under-18 Care Receivers in low-income Ontario families, **Healthy Smiles is the dental-coverage route, not CDCP**." Consequence: "**CDCP not available while Healthy Smiles is active.**"

SMDHU says the opposite, in its own words, on a page I loaded today. Two further signals point the same way as SMDHU: a Canada.ca page titled **"Coordination of benefits between the CDCP and Ontario's provincial dental programs"** exists (surfaced by search on canada.ca, though I could not load it), and provincial/territorial **social** dental programmes are treated as coordinable rather than disqualifying — the CDCP's exclusion is aimed at private insurance.

**I am not resolving this from a health unit's summary alone, and canada.ca would not load.** But the carried row must not be shipped as it stands: **as written it tells an Ontario family with a disabled child in Healthy Smiles not to apply for CDCP, and a first-party public-health source says they may apply for both.** Flag it for the build with the canada.ca Ontario coordination fact sheet as the source to read: `https://www.canada.ca/en/services/benefits/dental/dental-care-plan/providers/fact-sheet-on.html`.

**Frame it honestly (adults).** The live routing trap is clean and shippable regardless: **a CDCP-only adult cannot be seen at the SMDHU clinic** and must find a Sun Life participating dentist.

---

##### S140. CTNSY Augmentative Communication Consultation Service — **DEPTH-EDIT** (`loc_ctn_simcoe_york`) — **⚑ the register's key operational fact is refuted**

1. **Entity** — Two legs, and one of them is now first-party. The CEPP ADP clinic-mandate list (PDF, 14pp, extracted today) **and CTNSY's own programme page**, which the register recorded as *"printed in the PDF, NOT FETCHED"* — **it loads: 200 LOADED-OK 2026-08-20.**
2. **URLs** — CEPP PDF **200 LOADED-OK**; `ctnsy.ca/Program-Services/Augmentative-Communication-Consultation-Services.aspx` **200 LOADED-OK**; the parallel September-2025 CEPP path 404 (as the register found).
3. **Catchment** — first-party and unambiguous: eligibility includes *"**Live in Simcoe County or York Region**"*. The CEPP list agrees: *"Simcoe County and York Region."*
4. **In-population match, quoted — the first-party list is far richer than the register's.** CTNSY's own page:
   > "ACCS is available to kids and youth who: **Are up to the age of 19 years** · Live in Simcoe County or York Region · Have a primary need for use of an AAC system at home along with other settings such as preschool, school, and community · **Are direct accessors (able to point directly to items)** · **Are intentional symbolic communicators (use symbols to represent people, places or things) with picture discrimination** · Use both core and fringe vocabulary · **Have more than one communication function beyond requesting** · **Have receptive language significantly better than expressive language**"

   And the designation, first-party: *"As an **Assistive Devices Program (ADP) accredited General Level One AAC Clinic**, CTN's ACCS prescribes high technology communication systems for eligible kids and youth, who are unable to communicate effectively through speech."*
5. **Contact** — Simcoe Resource Centre, **165 Ferris Lane, Barrie ON L4M 2Y1** · **1-877-719-4795 x2222** · fax 705-719-2405 · referrals via **CTN Access 1-866-377-0286** · an **Online Referral Form**. Second site: Oak Ridges Centre, 13175 Yonge St, Richmond Hill L4E 0G6.
6. **Current operation** — CTNSY's own live page beats the CEPP list's September-2024 stamp, which self-flags drift: *"The service mandates of the AAC clinics listed are updated occasionally. Please call the clinic directly to ensure there are no changes."*

**⚑ Register said: "FAMILIES CANNOT SELF-REFER". CTNSY's own page says they can.**
> "Kids and youth can be referred by the Child and Family Team SLP (preschool speech and language program SLP, a school board SLP or a private SLP). … **If there is no SLP involved with the child, families can access ACCS by contacting CTN Intake Services at 1-866-377-0286.**"

That is the exact fact the register called "the operational fact that decides whether a family gets in the door" — and it had it backwards. **Frame it honestly:** the normal route is an SLP referral; a family with no SLP calls CTN Intake themselves. Do not tell them they need a professional first.

**Second movement.** The register claimed CTNSY is *"the ONLY ADP-designated clinic physically located in Simcoe County, **any device class**"*. The CEPP list is an **AAC-only** document — it proves nothing about other device classes, and I did not verify that broader claim. Narrow it to AAC. Also carry the referral fork CTNSY publishes itself: *"For kids and youth who use **indirect or alternate access methods** (unable to point directly to items), **Holland Bloorview Kids Rehabilitation Hospital's Communication and Writing Aids Service (CWAS)** provides specialty AAC consultation and support"* — and CWAS's own CEPP entry lists its area as *"Toronto, Durham, York and **Simcoe**"*. So there are two AAC doors for a Simcoe family, split by how the child accesses the device.

**Cost, quoted from ADP rules rather than the clinic:** ADP pays 75% of the approved price; OW, ODSP and ACSD recipients may receive up to 100% for some devices. The clinic page does not state cost — attribute it to ADP, not to CTNSY.

---

##### S160. Ontario Renovates (County of Simcoe) — funded for 2026-2027 — **DEPTH-EDIT** (`prog_simcoe_ontario_renovates`)

Full evidence in **Probe 3**. Entity ✓; URLs ✓ (council PDF, County page, application PDF, `simcoe.ca/ontariorenovates` shortcut — all resolved and read today); catchment — see §3b, "located in Simcoe County", no grain break; eligibility ✓ (quoted income/asset/value gates from the application, plus the accessibility framing from the page); contact ✓ (**705-725-7215 ext. 1119, iah@simcoe.ca**, County of Simcoe Housing Programs, 1110 Highway 26, Midhurst); current operation ✓✓ (council-approved funding for 2026-04-01 → 2027-03-31 **and** a live page saying intake is year-round while its neighbours say they are closed).

**The edits.** Refresh `last_verified_date`. Add the 2026-2027 funding confirmation and the council reference. Add the two caveats the register correctly identified — the budget descriptor is "Urgent homeowner/multi-unit repairs" and never says "accessibility", and 2026-2027 is *"the penultimate year of a nine-year cycle of funding"*, so set a **re-verify trigger for mid-2027**. Add the two things I found: **the published application package is still the 2025-2026 edition (asking for a 2024 Notice of Assessment) and the linked fact sheet is the 2023-2024 one**, and **"Ontario Renovates" is absent from the County's A–Z index** while the `/ontariorenovates` shortcut works.

**Frame it honestly.** This is the row that stops us telling a Simcoe family the wrong thing. Toronto's equivalent is dead; **Simcoe's is open, year-round, and waitlisted when funds run out** — *"as funding is limited, applicants may be placed on a waitlist. Applications are reviewed in the order they are received."* Say "open with a waitlist", not "open".

---

##### S169. Empower Simcoe group-home closures — the death hypothesis is refuted — **DEPTH-EDIT** (`loc_empower_simcoe`)

1. **Entity** — carried row, verified alive.
2. **URLs** — **`empowersimcoe.ca` 403s curl. `r.jina.ai` over the HTML page now ALSO fails — it returns a Cloudflare "Just a moment…" interstitial (403).** The route that works is **`r.jina.ai` over the WP REST API**, which the register also recommended and which I confirm: `r.jina.ai/https://www.empowersimcoe.ca/wp-json/wp/v2/posts?…` and `…/pages?slug=accommodations&_fields=modified,title,content` both returned clean JSON. **Method note for the runbook: the register's finding that jina "cleared" the HTML page no longer holds; proxy the REST API, not the page.**
3. **Catchment** — verbatim, and it names both separated cities: *"Group Living and Supported Independent Living supports are located in **both the cities of Orillia and Barrie** as well as in surrounding areas."*
4. **In-population match, quoted** — *"These services are designed for individuals **over 18 with intellectual and possible physical disabilities**"*; and the children's stream: *"Empower Simcoe offers comprehensive, around-the-clock support for **children with intellectual and physical disabilities**."*
5. **Contact** — Barrie 39 Fraser Court, 705-726-9082; Orillia 35 West Street N., 705-327-5391. **Adult access is via Developmental Services Ontario, 1-855-277-2121** — not via Empower.
6. **Current operation** — **verified today: posts dated 2026-08-12, 2026-07-20, 2026-07-17, 2026-07-16 ×3; the Accommodations page `modified` 2026-02-06; a 2026 AGM advertised.**

**The refutation holds, verbatim.** *"Empower Simcoe provides support to **165 adults across 36 locations in Barrie and Orillia**, offering round-the-clock staff assistance."* The 2024 headline "closing group homes in Barrie, Orillia" describes two homes inside a housing strategy, not the end of a residential service.

**The edit** (the register filed this ALREADY-SHIPPED; there is a real refresh here): `last_verified_date`; the **DSO 1-855-277-2121** access route, which is missing from a carried row about a service you cannot access directly; the scale figures; and the five accommodation streams the page names — Supported Living, Supported Independent Living, **Clinical Services (Treatment Homes for complex disabilities)**, Retirement Living, **Residential Respite**. The respite stream in particular is a caregiver-facing service the carried summary mentions only in passing.

**Frame it honestly.** Do not re-chase the two red herrings the register logged: the "Statement re: Lakeshore Ridge Home, Oro-Medonte" is dated **2021-06-25** and predates that home opening, and "Shifting from Building-Based Supports to Direct Community Participation" is dated **2022-04-01** and concerns day programmes, not housing.

---

##### S242. Barrie Native Friendship Centre — Life Long Care — **PHONE**

1. **Entity** — Real and currently operating **as an agency**: SMDHU's Healthy Babies Healthy Children page, footer **"Updated: August 5, 2026"**, names *"Barrie Native Friendship Centre 705-619-4311 www.barrienfc.ca"* as a current Indigenous HBHC provider. That is dated, independent, government-published evidence that BNFC is running.
2. **URLs** — `barrienfc.ca/program/life-long-care/`, `/about/`, `/` all **200 LOADED-OK**.
3. **Catchment** — urban Barrie; BNFC serves *"all Indigenous / Métis people in the area, regardless of legal definition"*. No residency test published.
4. **In-population match, quoted** — and it is the cleanest sentence on this axis:
   > "The Life Long Care program provides care and services to **all ages** with **physical disabilities, health issues, developmental disabilities**, and who are frail and/or elderly. This program assists participants in stabilizing well-being through wholistic short or long term approach; incorporating the physical, mental, emotional, and spiritual aspects of life."
5. **Contact** — **Evelyn Schleihauf, Life Long Care Program Coordinator, (249) 288-9012, evelyn@bnfc.ca**. Centre: 175 Bayfield Street, Barrie ON L4M 3B4 · 705-721-7689 · fax 705-721-7418.
6. **Current operation — this is why it is PHONE, not SHIP.** The programme page is **undated**, and BNFC's own site is stale by a wide margin. Method, 2026-08-20, WP REST API: the **newest page** on the whole site was `modified` **2024-07-08**; the **newest post** is dated **2022-09-12**; the site has three posts in total. The agency is provably alive; **the Life Long Care programme has no dated evidence that it is running now, and no published cost.**

**Frame it honestly.** Do not assert this is free — the page says nothing about cost, and the register correctly flagged that. And do not tell a family a programme runs on the strength of a named coordinator on a page last touched two years ago. One call settles it and then it ships cleanly; the eligibility sentence is worth the call.

---

##### S243. Dnaagdawenmag Binnoojiiyag Child & Family Services — Education Liaison — **BUILD-PROGRAM**

1. **Entity** — an Indigenous child-well-being agency, first-party site, live. Member communities verified on its own page: **Beausoleil First Nation** and **Chippewas of Rama First Nation** (alongside Hiawatha and Alderville).
2. **URLs** — `/service/education-liason/` (note the misspelled slug), `/about/communities/`, `/contact/local-offices/`, `/contact/` all **200 LOADED-OK**. `dnaagdawenmag.ca` and `dbcfs.ca` — dead domains, as the register found.
3. **Catchment** — **five offices inside the target geography, all verified verbatim today**: Barrie, **64 Cedar Pointe Drive, Unit 1405, L4N 5R7** · Midland, **175 Yonge St., L4R 2A7** · Beausoleil First Nation, **9 Zhingwak Miikan, Christian Island L9M 0A9** · Cedar Point, **3 Dock Lane, Christian Island (Cedar Point) L9M 0W5** · Rama First Nation, **6036 Rama Road, Suite 300, L3V 6H6**. The brief's open question — does this agency cover Simcoe — is answered: emphatically yes.
4. **In-population match, quoted** — verbatim:
   > "We advocate in **specialized classroom placements**, alternative learning opportunities, increasing or decreasing **modified days**, visuals, data tracking, **modifications, understanding an Individual Education Plan (IEP)**, relationship building, educating the school on the barriers our youth may be facing, **transition planning, attending school meetings**, and ensuring the youth and family understand the information given by school board professionals."
5. **Contact** — **1-844-523-2237** · info@binnoojiiyag.ca · Mon–Fri 8:30 a.m.–4:30 p.m. · head office 517 Hiawatha Line, Hiawatha ON K9J 0E6.
6. **Current operation** — **strong and first-party**: WP REST `modified` dates of **2026-08-17** (`/careers/`), 2026-07-16, 2026-07-08; footer "© 2026".

**Frame it honestly.** Cost is not published — say so rather than assuming a funded agency means free. And the service is for the agency's member communities' families; a non-Indigenous family in Barrie is not the audience. This is verbatim IEP and special-education-placement advocacy delivered from five Simcoe addresses, and nothing else in our data does it.

---

##### S244. Dnaagdawenmag Binnoojiiyag — Jordan's Principle and Post-Majority Care — **BUILD-PROGRAM**

1. **Entity** — as S243; same agency, same five in-geography offices.
2. **URLs** — `/service/jordans-principle-and-post-majority-care/` **200 LOADED-OK**.
3. **Catchment** — as S243. Jordan's Principle itself *"applies to all First Nations children whether they live on or off-reserve"*.
4. **In-population match, quoted** — verbatim:
   > "Our **Opportunities & Funding Specialists can act as authorized representatives** to help in the following ways: Research applicable funding for First nations, Inuit and Métis children, youth and families; Prepare and submit requests; Access approved products, services and supports; and **Submit appeals when requests are denied.**"

   The page's own framing of the disability origin: *"Jordan River Anderson was born in 1999 **with multiple disabilities** and stayed in the hospital from birth."*
5. **Contact** — **1-844-523-2237** · info@binnoojiiyag.ca.
6. **Current operation** — as S243: `/careers/` `modified` 2026-08-17, "© 2026".

**Frame it honestly.** The appeals function is genuinely unmatched — **nothing in our data covers appeals-filing on behalf of a family for any programme**. Carry it precisely: they act as *authorized representative*, prepare and submit, and appeal denials. And this is the **second** independent Jordan's Principle route into Simcoe (S245 is the first, community-based one). Model two front doors, not one.

---

##### S245. Beausoleil First Nation — Jordan's Principle Navigator — **BUILD-PROGRAM**

1. **Entity** — Beausoleil First Nation, on Christian Island / Chimnissing, in the Township of Tiny, County of Simcoe. Corroborated independently: BFN is named as a member community by Dnaagdawenmag Binnoojiiyag (S243), which also runs two offices on Christian Island.
2. **URLs** — `chimnissing.ca/jp.html` and `chimnissing.ca/` both **200 LOADED-OK**.
3. **Catchment** — quoted: *"it applies to **all First Nations children whether they live on or off-reserve**"*, and the post is *"Beausoleil First Nation's Jordan's Principle Navigator"*.
4. **In-population match, quoted** — verbatim:
   > "The Navigators' role is to help identify barriers and bridge any gaps when it comes to accessing services, supports, and acquiring products that meet the needs of our younger generations. I work with individuals and/or families who have Education, Health and Social related requests… **Areas covered include: Mental Health · Cultural products, supports and services · Special Education · Recreational therapy · Medical equipment · and more…**"
5. **Contact** — **Rebecca Monague, Jordan's Principle Navigator, Christian Island ON · rebecca.monague@bfhc.ca · 705-247-2955.** Federal backstop published on the same page: **Jordan's Principle Call Centre 1-855-JP-CHILD (1-855-572-4453).**
6. **Current operation** — **the band's site is demonstrably current**: notices dated **August 11, 2026** and **August 19, 2026** (one day before this sweep), a 2026 ferry schedule, a July-2026 dunes notice. **But the Jordan's Principle page itself carries "© 2024" and the line "More information coming soon!"** — the band administration is unquestionably operating; the JP page is not independently dated.

**Frame it honestly.** Two things. First, the outcome is not the Navigator's to give: *"Every situation is different, and **all requests are evaluated by Indigenous Services Canada on a case-by-case basis**."* The Navigator prepares and submits — she does not approve. Second, name what she does do, which is a lot: *"explain the application process, compile supporting information, submit applications, connect families with appropriate service providers."* The named incumbent should be confirmed before this goes in front of a family — phone ledger below.

---

##### S246. Métis Nation of Ontario — Community Support Services Program (Midland site) — **BUILD-PROGRAM**

1. **Entity** — MNO, provincially funded. First-party. **Independently corroborated by SMDHU's HBHC page dated 2026-08-05**, which names *"Metis Nation of Ontario Offices in Barrie and Midland, servicing Simcoe County and Muskoka, OneMNO: 1-800-263-4889 ext. 7"*.
2. **URLs** — the CSS programme page and `/community-councils/council-contacts/` **200 LOADED-OK**; the register's note that `/community-council-contacts/` is a 404 stands.
3. **Catchment** — quoted, and it is wider than "Métis": *"**The CSS Program is available to all Indigenous people who wish to access our services.**"* Delivered from a list of Métis communities that includes **Midland**. Locally anchored by the Georgian Bay Métis Council, 845 King Street Unit 10, Midland ON L4R 0B7.
4. **In-population match, quoted** — the wedge-relevant sentence, verbatim:
   > "CSS Coordinators can also provide support with **filling out forms**, applying for Old Age Security, the Guarantee Income Supplement, **ODSP Forms**, and other such needs. **CSS Coordinators are there to advocate on their client's behalf** to help get them the services they need."

   Programme focus: *"to help people who are **elderly and/or chronically ill** and who may be experiencing isolation or are having difficulty managing their disease or dealing with a terminal illness."* Caregiver stream: *"we provide **referrals for respite care** and friendly visits to help reduce isolation for both clients and caregivers"*, plus bereavement supports and help with death-benefit applications.
5. **Contact** — **Caitlyn Morris, Community Support Services Supervisor, 437-449-3112, caitlynm@metisnation.org** · MNO 1-800-263-4889 · Georgian Bay Métis Council: Ron Lepage, President, 845 King Street Unit 10, Midland ON L4R 0B7.
6. **Current operation** — MNO site footer "© 2026", named incumbent with a direct dial; **and the SMDHU page dated 2026-08-05** independently confirms the Midland office is delivering.

**Frame it honestly.** The under-65 route into this programme is the **"and/or chronically ill"** limb — the programme's stated focus is elderly and/or chronically ill people, and MNO runs a separate Aging at Home programme for the 65+ stream. Don't oversell it as a general disability service. Fees are not published. And carry the medical-transport documentation rule, because it will otherwise fail a family at the door: *"clients will need to provide **proof of appointment and attendance** in the form of a prescription copy, stamped appointment card, doctor's note, discharge papers, or admittance bracelet."*

---

##### S247. Mamaway Wiidokdaadwin Indigenous Interprofessional Primary Care Team (BANAC) — **BUILD-PROVIDER**

1. **Entity** — first-party site, live and busy. The register's note stands: `mamawaywiidokdaadwin.ca/.com` are not the org's domains.
2. **URLs** — `/`, `/clinic-information/`, `/mental-health-services/`, `/services-overview/`, `/contact-us/` all **200 LOADED-OK**.
3. **Catchment** — **two clinics inside the target geography, one in each separated city**: Barrie, 125 Bell Farm Rd Suite 200; Orillia, 210 Memorial Ave Unit 112A&B. Published partnership reach into both Simcoe First Nations: **Rama Health Centre** and **Beausoleil Family Health Centre**.
4. **In-population match, quoted** — verbatim:
   > "**Free**, culturally based, face-to-face **cognitive behavioural therapy for Indigenous adults** experiencing depression, anxiety, and the effects of trauma. **Potential clients are assessed for readiness to participate in a CBT program.**"
   > "**Chronic Conditions Support** — We offer chronic disease prevention and management support for conditions such as diabetes, high blood pressure, respiratory conditions and much more."
5. **Contact** — Barrie **(705) 721-9554**, Orillia **(705) 259-9520**, both 8:00 a.m.–4:00 p.m. CBT self-referral or provider referral: **1-877-341-4729 ext. 2883**.
6. **Current operation** — **the strongest currency evidence in the whole cluster**: WP REST `modified` **2026-08-07** on `/clinic-information/`, whose page title is literally **"Accepting New Indigenous Patients"**, and which publishes a live operational figure: *"**We are currently experiencing a wait time of 2-3 months.**"*

**Frame it honestly.** Carry the wait time — it is the single most useful thing on the page and it is the kind of fact that stops a family from expecting an appointment next week. Phrase it as "the clinic publishes a current wait time" so the row does not go stale the day it changes. And carry the honest limit on the non-patient route: *"you may still be access counselling through external mental health partners of our clinic… **Please note that this service cannot be guaranteed.**"*

---

##### S265. CT Link — Simcoe County medical transportation partnership — **REJECT**

**CT Link has ended. The register verified the homepage and missed the notice.**

`https://www.ctlink.ca/ct-link-ended` — **200 LOADED-OK 2026-08-20**, verbatim:

> "**CT Link has Ended.** CT Link was created to make it easier for residents of Simcoe County to find and request transportation services across multiple agencies in one place. **As of April 1, 2026, funding for the CT Link coordination initiative has ended and this website is no longer accepting service requests.** Transportation services in the community continue to exist. **What has changed is that there is no longer a shared access point for County residents.** To find transportation services now, contact participating agencies directly."

**How it was missed, and how I caught it.** A curl of `ctlink.ca` returns the old marketing homepage in full — the register's finder loaded exactly that and recorded "live site with an operating request portal". But the site's own HTML contains `href="/ct-link-ended"` alongside `/about-us-old`, `/accessibility-old` and `/privacy-old`, and `/about-us` and `/request-transportation` both now **301 to the root**. **Loaded in a real browser, `ctlink.ca` renders the "CT Link has Ended" panel on the homepage itself** — it is a client-rendered overlay that a fetch does not show. Confirmed visually 2026-08-20.

**What replaces it, from the ended page's own links:** contact the five agencies directly — **BANAC** (banac.on.ca), **CHATS** (chats.on.ca), **Helping Hands Orillia** (helpinghandsorillia.ca), **Community Reach** (communityreach.ca), **Canadian Red Cross** (redcross.ca find-a-branch).

**Frame it honestly, because this is the point of the whole verification wave.** Shipping this row would have told a Simcoe family to call 2-1-1 for a coordinated medical-ride service that stopped taking requests four and a half months ago. The transport still exists — the single front door does not. Three of the five successor agencies are already in this cluster (Red Cross S072, CHATS S074, BANAC via S247), and one, Community Reach, is already carried. **The right response to this REJECT is to make sure those agency rows carry their own transport services**, since the layer that used to join them is gone.

Two other things the register had that are now moot or wrong: the eligibility prose is still on the (stale) homepage and includes a gate the register omitted — *"Are **not eligible for other assisted transportation programs**"* — and the homepage's health-and-safety section is still COVID-era ("masks and gloves", "physical distancing"), which is itself a sign of an unmaintained page.

---

#### 6. Items that MOVED on verification

| Item | Register said | Verified today (2026-08-20) |
|---|---|---|
| **S265** | "SHIP · confidence high (was medium) · I loaded it · live site with an operating request portal" | **CT Link ENDED 2026-04-01.** `ctlink.ca/ct-link-ended`: *"funding for the CT Link coordination initiative has ended and this website is no longer accepting service requests."* Confirmed in a real browser on the homepage itself. **REJECT.** |
| **S099** | "SHIP as a status fact — Simcoe's COHB allocation is fully spent and intake is shut" | The page still says Year 5 / closed. **Council report CCW 2026-182 (2026-06-23) records a Year-7 allocation of $1,345,000 for 160 households**, Take-Up Plan filed 2026-06-10, spent via County referral pathways. **OPEN.** |
| **S140** | "**FAMILIES CANNOT SELF-REFER** … the operational fact that decides whether a family gets in the door"; CTNSY page "NOT FETCHED" | CTNSY's page loads (200) and says: *"**If there is no SLP involved with the child, families can access ACCS by contacting CTN Intake Services at 1-866-377-0286.**"* Also: 8 quoted eligibility gates the register lacked, first-party ADP "General Level One" designation, and a Holland Bloorview referral fork. |
| **S133** | ETS eligibility = the ministry's three criteria | YSAN's own page adds a gate the ministry page omits: *"…**and who have received an invitation from the Ministry of Children, Community and Social Services to participate**."* A family cannot apply for ETS. Also new: intake **ext. 200**. |
| **S139** | "SHIP — three quoted statements settle a question families actually ask" | Statements verified — **and the first one contradicts our carried `int_healthy_smiles_excludes_cdcp_under_18`**, which says "CDCP not available while Healthy Smiles is active". canada.ca unreachable today; flagged for the build. |
| **S131** | The OH atHome page "independently corroborates" the north-of-Hwy-89 boundary | **It does not.** Zero hits for "Highway 89" across five OH atHome / healthline sources. The only source for that line this session is the 211 Red Cross record. The therapy carve-out itself verifies perfectly. |
| **S091 / S092 / S086 (currency basis)** | "named in the County's live service-to-agency table" treated as currency evidence | The County's Early Intervention contacts table is **stale in other rows** — it names the *"North Simcoe Muskoka **Local Health Integration Network**"* (dissolved 2021), `healthcareathome.ca`, and `ctn-simcoeyork.ca`. A County-table listing is not currency evidence on its own. |
| **S091 (contact)** | "705-713-6808 ext. 350" | Kerry's Place's own directory gives, for the region covering Simcoe: **(905) 713-6808 / toll-free 1-833-775-3779**, Newmarket. Same digits, different area code. |
| **S092** | "children and families in Simcoe County" · "COST: free (County/ministry funded)" | Healthline (updated 2026-06-02): **Area Served "Simcoe North"**; **"Fees: Covered by OHIP"**. And **OSMH's own website does not publish this service at all** (root + /rehabilitation/ + /paediatrics/ checked; two paths 404). |
| **S075** | "every client **must** travel with a responsible escort" | Operator's own site: *"**To be considered for exemption from this policy, please contact our dispatcher well in advance of your travel date.**"* Also: `huroniaseniors.ca` **does not resolve**; the live site is the wixsite address. |
| **S072** | Red Cross URL "LOADED-OK" (the 211 record); currency = the 211 stamp | The register's redcross.ca path is a **real 404** (browser-confirmed). Working first-party URL found: `/find-a-branch/simcoe-muskoka-branch/simcoe-muskoka-branch-meals-on-wheels`. Red Cross publishes **no eligibility and no catchment** — both live only in 211. |
| **S123** | Eligibility = the Deaf/HoH org description; "free — Employment Ontario funded" | 211 (verified 2025-11-19): *"Services at this site are **open to all client groups** but have a special focus on Deaf, deafened and hard of hearing people."* Not Deaf-only. Deaf Access's own page says neither "free" nor "Employment Ontario", and flags sign-language classes as **fee for service**. New: toll-free **1-844-728-3511**. |
| **S122** | "no public SSM phone published — contact form only (logged to the phone ledger)" | **`kwb.employnext.ca` publishes +1-888-319-7197.** Ledger item closed. Separately: the contracted-provider cards on `/service-providers/` are **not machine-readable** (locatoraid-pro client-render; WP REST content empty, page `modified` 2023-09-22). |
| **S082 · S083 · S085 · S086 · S094** | filed as new BUILDs (`already_carried: no`) | **All five are already carried** — HRF and Domiciliary Care are named with the same figures inside `prog_simcoe_discretionary_benefits`; the fee-subsidy and SNRC provincial rows exist; the barrier-free stream is already in `prog_simcoe_subsidized_housing`'s notes **including the press-3 number**. **DEPTH-EDIT, not BUILD.** |
| **S094 (carried claim)** | — | The carried row asserts the modified-unit stream *"requires a physician's written verification of disability plus a Housing Preference Availability Form."* **The Access to Housing page says no such thing today.** Re-source or drop. |
| **S160** | "confirmed funded" | Confirmed, and strengthened by the page saying intake is **year-round** while two sibling programmes on the same page say they are **closed**. But: **the published application package is the 2025-2026 edition** (asks for a 2024 NOA), the linked fact sheet is 2023-2024, and **"Ontario Renovates" is missing from the County's A–Z index**. |
| **S084 / S095** | "published alongside the current 2026 rate table" | **There is no rate table on either OW page.** Currency rests on the maintained site and dated operational content, not a rate table. |
| **S086 / S091 / S092 ("free")** | "Services are free and funded through the County of Simcoe, Ministry of Education…" cited to `/early-intervention/services/` and `/contacts/` | Sentence is **verbatim true but on a third page** — `/early-intervention/` (the landing page). Note it names two ministries abolished in 2018–19 (MCYS, MCSS). |
| **S023** | Deadline = December 31 (Midland) | Innisfil publishes the **same by-law** with a **June 1 – December 31 window** and a **12-consecutive-months ownership** requirement Midland does not mention. Both quoted. |
| **S088** | "page banner 'Updated: February 12, 2026'" | That date belongs to barrie.ca's **site-wide encampment alert**, not to the deferral page, which carries **no date** (and still uses a 2022 worked example). |
| **S138** | "SMDHU treats ODSP/OW adults" | Not equivalent streams: **ODSP = "basic dental care"; OW = "Adult Emergency Dental Program… emergency dental procedures"** only. |
| **S169** (method) | "empowersimcoe.ca 403s curl; **r.jina.ai cleared both**" | **jina no longer clears the HTML page** — it returns a Cloudflare "Just a moment…" challenge (403). **Only the REST-API-over-jina route works.** Runbook-relevant. |
| **S128** | — | Confirms the catchment probe from a third party: the OAICD directory's `Includes:` field names **Barrie and Orillia** among the Simcoe County ICDP area. |

---

#### 7. PHONE ledger

Ranked by how much a wrong answer would cost a family.

| # | Who | Number | The exact question |
|---|---|---|---|
| 1 | **County of Simcoe — Housing** | **705-725-7215** | "Your Access to Housing page says the Canada-Ontario Housing Benefit is closed to new applications and describes Year 5. Council report CCW 2026-182 from June 23, 2026 records a Year-7 COHB allocation of $1,345,000 for 160 households. **Today, is there any route by which a Simcoe household can be considered for COHB — and if so, which County service makes the referral?**" |
| 2 | **County of Simcoe — Ontario Works** | **705-722-3132** | "For **Domiciliary Care Assistance**: what is the current per-diem rate the County pays for an approved Domiciliary Care bed, what does the resident pay out of the personal-needs allowance, and how does an adult under 65 with a developmental disability or mental illness get assessed for a bed?" |
| 3 | **County of Simcoe — Housing Programs (Ontario Renovates)** | **705-725-7215 ext. 1119** (iah@simcoe.ca) | Two parts. (a) "**Does Ontario Renovates serve homeowners in the cities of Barrie and Orillia**, or only the 16 member municipalities? Your application says only 'located in Simcoe County'." (b) "The application package on the site is the **2025-2026** edition and asks for a **2024** Notice of Assessment. **Is that the form to use for the 2026-2027 year, and what tax year's NOA do you want?**" |
| 4 | **Kerry's Place Autism Services** | **1-833-775-3779** (toll-free) | "The County of Simcoe's Early Intervention contacts page lists Autism Consultation at **705-713-6808 ext. 350**. Your own contact page gives **(905) 713-6808** for the Central Region that covers Simcoe. **Which number reaches an Autism Consultant for a Simcoe County family, and does Kerry's Place still hold the County's Autism Consultation contract under Early Intervention?**" |
| 5 | **Orillia Soldiers' Memorial Hospital — Children's Therapy Services** | **705-325-2201 ext 6753** (alt. 705-558-2260) | "Two numbers are published for Children's Therapy Services and the service does not appear on osmh.on.ca. **Which number is current, is the service still running, and is the area served Simcoe North or all of Simcoe County?**" |
| 6 | **Barrie Native Friendship Centre — Life Long Care** | **(249) 288-9012** (Evelyn Schleihauf) / centre 705-721-7689 | "**Is the Life Long Care program currently running, is there any cost to the participant, and is there a wait?** Your programme page is undated and the site has not been updated since 2024." |
| 7 | **Canadian Red Cross — Simcoe Muskoka Meals on Wheels** | **705-721-3313** (ext 2 hot, ext 3 frozen) | "**Is the 'north of Highway 89' residency rule still in force**, does the eligibility route for a person with a mental health or developmental disability still have no minimum age, and **what does a meal cost** in [caller's town]?" |
| 8 | **CHATS — Meals on Wheels** | **905-713-6596** / 1-877-452-4287 | "Your 211 listing says the residency requirement is 'York Region and South Simcoe' but its service-area field says all of Simcoe County. **Which Simcoe municipalities do you actually deliver to**, and is the fee subsidy currently open?" |
| 9 | **Beausoleil First Nation — Jordan's Principle** | **705-247-2955** (rebecca.monague@bfhc.ca) | "**Is Rebecca Monague still the Jordan's Principle Navigator**, and is the Navigator currently taking new education, health and social requests from BFN families?" (The page carries "© 2024" and "More information coming soon!") |
| 10 | **EmployNext KWB (Employment Ontario SSM)** | **+1-888-319-7197** | "**Which contracted Employment Ontario providers serve Barrie**, given that Barrie is not in the published municipality list for the Kitchener-Waterloo-Barrie catchment — and **is Deaf Access Simcoe Muskoka currently one of your contracted providers?**" |

---

#### 8. Two things the build needs to know that are not per-candidate

1. **The County's Early Intervention contacts table cannot carry a provider designation on its own.** It names a body dissolved in 2021 (NSM LHIN) and two dead domains. Four of my candidates (S086, S091, S092, S093) source their designation there. Two now have independent first-party legs (CLH for S086, Mackenzie Health for S093); one has a partial leg (S091); one has none (S092). Treat "the County lists them" as an attribution, not as verification.

2. **`int_healthy_smiles_excludes_cdcp_under_18` needs re-verification before anything else in the dental set ships.** It is the only case in this cluster where our own carried data and a live first-party government source say opposite things, and the direction of the error is the harmful one — it would tell a family not to apply for a benefit they may be entitled to. canada.ca would not load from this session (four methods, all failed); the page to read is `canada.ca/en/services/benefits/dental/dental-care-plan/providers/fact-sheet-on.html`.

---

## §1B. Cluster B — Municipal layer — all 18 municipalities

### VERIFIER B — Municipal layer, Simcoe service area (18 municipalities)

**Verification date: 2026-08-20.** Method for every URL below: `curl -sSL` with a desktop Chrome UA, **body written to disk and grepped for the quoted prose** — no proxy, no fake-200 acceptance. A status of LOADED-OK below means the body was read and the claim was found in it. Where a claim was NOT found in the body, it is recorded as movement, not as a pass.

Candidates: 40, all proposed SHIP.

---

#### 1. Verdict summary

| Verdict | n | Items |
|---|---|---|
| **BUILD-PROGRAM** | 32 | S001 S002 S003 S004 S005 S006 S007 S008 S009 S010 S011 S012 S021 S024 S025 S029 S030 S034 S035 S036 S037 S038 S039 S040 S041 S042 S044 S045 S046 S047 S267 S311 |
| **DEPTH-EDIT** | 4 | S026 (`prog_oro_medonte_rec_assist`) · S027 (`prog_tiny_affordable_rec`) · S048 (`prog_innisfil_fair`) · S049 (`prog_collingwood_affordable_rec`) |
| **REJECT — duplicate** | 3 | S156 (= S007) · S157 (= S008) · S158 (= S009) |
| **ALREADY-SHIPPED — confirmed** | 1 | S154 (`prog_sgb_transitplus`) |
| **PHONE** (rides on a SHIP, does not block it) | 5 | S001 · S010 · S030 · S045 · S267 |
| **OPEN** | 1 | LINX Support Person Card residency question (see §7) |

No candidate was downgraded to REJECT-on-evidence. Every one of the 32 BUILD-PROGRAM items passed all six tests with quoted eligibility prose found in the live body today.

---

#### 2. URL load-status table — all statuses dated 2026-08-20

| # | URL | Status today |
|---|---|---|
| 1 | barrie.ca/…/recreation-programs/inclusion-programs-services | 200 LOADED-OK (254,650 B) |
| 2 | barrie.ca/…/inclusion-programs-services/inclusion | 200 LOADED-OK (303,670 B) |
| 3 | barrie.ca/…/accessibility-inclusivity | 200 LOADED-OK (269,040 B) |
| 4 | barrie.ca/…/barrie-transit/specialized-transit | 200 LOADED-OK (269,307 B) |
| 5 | barrie.ca/…/barrie-transit/fares-passes | 200 LOADED-OK (261,235 B) |
| 6 | barrie.ca/…/property-tax-deferral-application | 200 LOADED-OK (145,873 B) |
| 7 | barrie.ca/…/transportation-parking/parking | 200 LOADED-OK (273,556 B) |
| 8 | barrie.ca/…/barrie-transit-attendant-card | 200 LOADED-OK (147,014 B) |
| 9 | orillia.ca/…/transit/accessible-transportation/ | 200 LOADED-OK (82,101 B) |
| 10 | orillia.ca/…/transit/transit-schedule-and-fares/ | 200 LOADED-OK (76,310 B) |
| 11 | orillia.ca/roads-and-environment/parking/ | 200 LOADED-OK (68,352 B) |
| 12 | orillia.ca/roads-and-environment/parking/parking-permits/ | 200 LOADED-OK (67,882 B) — carries NO accessible provision, confirming S021's placement |
| 13 | orilliarec.ca/…/camps/ | 200 LOADED-OK (73,124 B) |
| 14 | orilliarec.ca/…/orillia-recreation-centre/ | 200 LOADED-OK (140,058 B) |
| 15 | midland.ca/…/mid-pen-transit/accessible-transit/ | 200 LOADED-OK (58,772 B) |
| 16 | midland.ca/…/mid-pen-transit-fares-rates/ | 200 LOADED-OK (72,501 B) |
| 17 | springwater.ca/recreation-culture/camps/ | 200 LOADED-OK (91,287 B) |
| 18 | oro-medonte.ca/…/recreation-fee-assistance-program/ | 200 LOADED-OK (70,982 B) |
| 19 | oro-medonte.ca/playing-here/recreational-programs/ | 200 LOADED-OK (104,661 B) |
| 20 | tiny.ca/…/**programs-and-registration**/affordable-recreation-program | 200 LOADED-OK (170,226 B) |
| 21 | tiny.ca/…/**programs-registration**/affordable-recreation-program (carried row's URL) | **301 → row 20**, then 200 |
| 22 | penetanguishene.ca/…/access-to-affordable-recreation/ | 200 LOADED-OK (58,094 B) |
| 23 | penetanguishene.ca/media/cofc3ehp/…-fillable.pdf | 200 LOADED-OK (114,895 B, application/pdf, 1 page, text extracted) |
| 24 | townofbwg.com/…/accessibility-inclusion-and-adapted-programs/ | 200 LOADED-OK (96,210 B) |
| 25 | townofbwg.com/…/inclusion-and-support-services/ | 200 LOADED-OK (101,597 B) |
| 26 | townofbwg.com/…/transit/accessibility/ | 200 LOADED-OK (123,415 B) |
| 27 | innisfil.ca/…/recreation-wellness-programs/camps | 200 LOADED-OK (120,647 B) |
| 28 | innisfil.ca/resident-services/transportation-parking/transit | 200 LOADED-OK (134,564 B) |
| 29 | innisfil.ca/…/registered-programs/fee-assistance-program | 200 LOADED-OK (97,922 B) |
| 30 | innisfil.ca/resident-services/transportation-parking/parking | 200 LOADED-OK (119,998 B) |
| 31 | innisfil.ca/en/living-here/transit.aspx (S267's URL) | **301 ×2 → row 28**, then 200 |
| 32 | innisfil.ca/en/recreation-parks-and-culture/fee-assistance-program.aspx (**carried row's URL**) | **301 ×2 → /resident-services/permits-applications-licences/recreation-fee-assistance-program**, 200 — a **stub**, not the content page (see S048) |
| 33 | **online.innisfil.ca/Transit** (Fair Transit application) | **200 LOADED-OK (16,688 B, server-rendered HTML, full text read)** |
| 34 | collingwood.ca/community-access-mobility/public-transit | 200 LOADED-OK (190,557 B) |
| 35 | collingwood.ca/parking/waterfront-parking | 200 LOADED-OK (194,946 B) |
| 36 | collingwood.ca/parking | 200 LOADED-OK (195,253 B) |
| 37 | collingwood.ca/recreation/aquatics | 200 LOADED-OK (238,709 B) |
| 38 | collingwood.ca/recreation | 200 LOADED-OK (173,314 B) |
| 39 | collingwood.ca/media/file/recreation-assistance-overview-0 | **200 LOADED-OK (134,601 B, PDF, 3 pp, text extracted)** — first load of this file in the sweep |
| 40 | collingwood.ca/media/file/access-recreation-application-formaug2025-1fillablepdf | **200 LOADED-OK (139,340 B, PDF, 2 pp, text extracted)** — first load in the sweep |
| 41 | newtecumseth.ca/…/registered-programs/inclusion-services/ | 200 LOADED-OK (178,319 B) |
| 42 | newtecumseth.ca/…/registered-programs/camps/ | 200 LOADED-OK (250,171 B) |
| 43 | wasagabeach.com/our-organization/accessibility/ | 200 LOADED-OK (98,191 B) |
| 44 | wasagabeach.com/programs-services/beaches/ | 200 LOADED-OK (104,204 B) |
| 45 | wasagabeach.com/news/posts/…-more-accessible/ | 200 LOADED-OK (72,607 B) |
| 46 | wasagabeach.com/programs-services/transit/ | 200 LOADED-OK (105,983 B) |
| 47 | simcoe.ca/residents/linx-transit/accessible-transit/ | 200 LOADED-OK (171,741 B) |
| 48 | simcoe.ca/residents/linx-transit/accessible-transit/support-persons-linx/ | 200 LOADED-OK (167,986 B) |
| 49 | simcoe.ca/residents/linx-transit/ | 200 LOADED-OK (42,484 B) |
| 50 | simcoe.ca/residents/linx-transit/routes-schedules/ | 200 LOADED-OK (147,137 B) |
| 51 | simcoe.ca/residents/linx-transit/routes-schedules/route-3/ | 200 LOADED-OK (201,789 B) |
| 52 | simcoe.ca/residents/linx-transit/fares/ | **404** (137 KB soft-404 body) — there is no standalone LINX fares page; fares live per-route (row 51) |
| 53 | tay.ca/AFNR | **301 → forms.tay.ca/Fire-Department/FNR-Form**, 200 LOADED-OK (102,871 B), live submit form |
| 54 | tay.ca/living-here/seniors/ | 200 LOADED-OK (82,325 B) |
| 55 | tay.ca/news/…-accessibility-and-functional-needs-registry/ | 200 LOADED-OK (47,734 B) |

**No host in this cluster bot-blocked.** All 55 loads succeeded on a plain desktop UA. The single 404 (row 52) is a genuine absence of that page, not a block — the LINX site is otherwise fully readable.

---

#### 3. Per-candidate verification

##### S001. Barrie Inclusion Services / Inclusive Recreation — **BUILD-PROGRAM**
1. **Entity** — City of Barrie, Community & Recreation. Real; two named serving staff with direct extensions.
2. **URLs** — rows 1–3, all 200 LOADED-OK today.
3. **Catchment** — City of Barrie; the operative scope is quoted as *"all City recreation programs"*. Municipality-scoped, correct grain.
4. **Eligibility, quoted** —
   > "The City is dedicated to providing meaningful recreation opportunities for participants experiencing disability through both adapted and integrated program options."

   and the published support-need test, found verbatim:
   > "A participant usually benefits from one-to-one support in a recreation program if they: Need or currently have additional support in a school setting · Have a safety plan in place at their school setting · Engage in behaviours often that could affect their safety or the safety of others · Need extra support at home for personal care such as feeding or toileting · Are currently using services from a disability or mental health agency"

   Age scope confirmed verbatim: *"Inclusive camp experiences are provided for kinder-age, school-age and youth campers (i.e. campers 4–21 years old). Adult camp programming is offered in the summer."*
5. **Contact** — inclusion.services@barrie.ca · 705-739-4220 x4773 (both found in body); Megan.Peever@barrie.ca and Katherine.BolandJanke@barrie.ca present on page.
6. **Currency** — Winter 2026 named as the live worked session; live play.barrie.ca portal; two current named staff.

**Honest phrasing.** The 1:1 support is **not free**: *"There is an additional cost and separate registration required for inclusion one-to-one support staff."* And it is **not guaranteed**: *"it is not guaranteed that Inclusion One-to-One Support Staff will be available for the date(s) and time(s) requested."* Both must travel with the row. The *"Summer camp one-to-one support subsidy"* is named but unpriced → PHONE.

##### S002. Partners in Recreation (Barrie support-person free admission) — **BUILD-PROGRAM**
1. **Entity** — City of Barrie. 2. **URLs** — row 1, 200 LOADED-OK. 3. **Catchment** — City of Barrie recreation programs.
4. **Eligibility, quoted** —
   > "The City of Barrie welcomes support persons in our programs at no additional cost. Support persons can include parents, caregivers, family members, friends, or hired support workers. Their role is to assist participants in fully engaging in our programs."

   Gate quoted: *"Must be at least 16 years of age"*.
5. **Contact** — Inclusion.Services@barrie.ca. 6. **Currency** — the registration worked example names the **Winter 2026** session verbatim.

**Honest phrasing.** Distinct from `prog_barrie_attendant_card`, which is transit-only. The support person must be **separately registered** into "Partners in Recreation" for the applicable session and named to Inclusion Services before the program starts — a discrete act a caregiver will otherwise miss.

##### S003. Barrie Specialized Transit — **BUILD-PROGRAM**
1. **Entity** — City of Barrie (Barrie Transit). 2. **URLs** — rows 4–5, 200 LOADED-OK.
3. **Catchment, quoted** — *"within the City of Barrie limits"*. Barrie only; does **not** stand for the county.
4. **Eligibility, quoted** —
   > "Specialized Transit is a door-to-door shared ride accessible public transit service intended for persons unable to use Barrie Transit's conventional accessible fixed-route system due to a disability."
   > "Specialized Transit is available on an unconditional (permanent), temporary or conditional basis, depending on eligibility."
5. **Contact** — 705-792-5033 press 1; IVR 705-737-6949; ServiceBarrie@barrie.ca; 705-726-4242. All in body.
6. **Currency** — the linked fare table carries current 2026 prices and cites a **June 10, 2026** Council decision; live online booking portal.

**Operational rules captured verbatim** (test 4 of the second finding):
> "An Attendant must be 12 years of age or older and capable to meeting all your needs. A registered client cannot act as an Attendant for another registered client. One Attendant is permitted to travel at no cost."
> "the combined weight of the passenger and their assistive device must not exceed **800 lbs**."

Device-limit divergence is real and material: **Barrie 800 lbs, LINX PLUS+ 600 lbs** (both confirmed in live bodies today). A family whose combined weight is between the two figures can use Barrie's service and not the County's.

##### S004. Barrie Transit — free fare for CNIB cardholders — **BUILD-PROGRAM**
1–3. City of Barrie; row 5 200 LOADED-OK; applies to fixed routes, Transit ON Demand and Specialized Transit (*"The below fares, passes and ride cards apply to fixed routes, Transit ON Demand, and Specialized Transit services."*).
4. **Eligibility, quoted** — fare table row: **"Visually impaired (valid CNIB card required) | FREE"**. Credential gate, no application.
5. **Contact** — ServiceBarrie@barrie.ca · 705-726-4242. 6. **Currency** — same table carries 2026 prices and the June 10, 2026 Council motion.

##### S005. Barrie Property Tax Deferral Program — **BUILD-PROGRAM** ⚑ deadline verified
1. **Entity** — City of Barrie, Service Barrie. 2. **URL** — row 6, 200 LOADED-OK.
3. **Catchment** — City of Barrie property owners (single-tier).
4. **Eligibility, quoted verbatim from the live page today** —
   > "The Property Tax Deferral Program is available to any property owner aged 65 or older and/or any individual who is currently receiving benefits under the Ontario Disability Support Program. All property taxes must be paid up to date in order to apply for the program."

   **The ODSP route is confirmed and carries no age floor** — the 65+ clause is a parallel route joined by "and/or", not a gate on the ODSP route.
5. **Contact** — ServiceBarrie@barrie.ca · 705-726-4242. 6. **Currency** — live online application; annual deadline published.

**⚑ Deadline verified on the live page today:**
> "A new application must be completed each year by August 31 to confirm continued eligibility in the program."

**Phrasing that is true in both windows** (today, and after 2026-08-31):

> Barrie defers property tax for any owner receiving ODSP, at any age, or aged 65+. Taxes are frozen at the prior year's amount, interest free, and the deferred total is repaid when the property is sold. **The application must be re-filed every year by August 31**, and all property taxes must be paid up to date at the time of applying.

That sentence states the rule, not this year's countdown, so it does not expire on 2026-08-31. If a row wants to carry urgency, it must be computed from the recurring rule, not written into the text. Do not write "apply by August 31, 2026".

**Value not published.** The page gives no dollar figure — the benefit is the deferral of whatever the year's increase is. Omit an amount rather than estimate one.

##### S006. Barrie — free municipal parking for accessible parking permit holders — **BUILD-PROGRAM**
1–2. City of Barrie; row 7, 200 LOADED-OK.
3. **Catchment, quoted** — *"all municipal paid parking locations"*, City of Barrie. **Barrie-only. Do not generalise (see §5).**
4. **Eligibility, quoted verbatim** —
   > "Individuals displaying a valid provincially-issued accessible parking permit can park for free in all municipal paid parking locations (in any of the parking spots, not just the designated accessible parking spots), but are required to abide by any time limits that may apply to that location. A waterfront parking permit is required to park in waterfront spillover areas."
5. **Contact** — ServiceBarrie@barrie.ca · 705-726-4242. 6. **Currency** — current 2026 rate schedule on the same page; HotSpot named as the live payment app.

**Honest phrasing.** Two conditionals must survive into the row: **the exemption is from payment, not from time limits** (*"Most on-street downtown parking has a two-hour maximum time limit"*), and **waterfront spillover still requires a separate waterfront permit**. Confirmed the provision sits in a collapsed FAQ block, not on any accessibility-titled page.

##### S007. OWLS — Orillia Wheelchair Limousine Service — **BUILD-PROGRAM**
1. **Entity** — City of Orillia Transit Division; contract operator **TOK Transit** named in body. 2. **URLs** — rows 9–10, 200 LOADED-OK.
3. **Catchment** — City of Orillia. Orillia-only; it is not a county service.
4. **Eligibility, quoted** —
   > "Accessible transportation in Orillia is provided through the City's Orillia Wheelchair Limousine Service (OWLS). Residents can apply for this application-based, curb-to-curb service if they are unable to use conventional public transit and need the assistance of a wheelchair-accessible vehicle."
5. **Contact** — booking **705-327-0411**; transit division **705-325-3975**; service@orillia.ca; 50 Andrew St. S.
6. **Currency** — published operating hours by day with last-booking times; live fare commitment dated to 2027-03-31; named current operator.

**Operational rules captured verbatim** — *"Request your trip at least 24 hours ahead. Trips may be booked up to one month in advance. All trips are scheduled on a first-come, first-served basis."* · *"Children under 13 travelling without an attendant must be met by an adult at their destination."* · companions: *"Companions must pay the fares they would pay if they were travelling on conventional transit."* · a written appeal route to the Transit Division exists.

**⚑ Fare phrasing that is true in both windows.** The live page says, on both the fares page and the accessible-transportation page:
> "Through the affordable transit initiative, reduced fares are currently in place until March 31, 2027."

This is a **universal** reduction. It is **not** income-tested and must never be written as a low-income fare. The sentence a row should carry, still true after 2027-03-31:

> Orillia Transit and OWLS charge a single fare of $2.00 for all adults and seniors alike, with a $10.00 7-day pass and a $30.00 30-day pass. **These are reduced rates set under the City's affordable transit initiative, which applies to every rider regardless of income and which the City has committed to through March 31, 2027; the rates after that date are set by Council and are not yet published.**

That is true today and remains true the day the initiative lapses, because it says who set the rates and how long the commitment runs rather than asserting the price is permanent.

##### S008. Orillia Transit — support person rides free — **BUILD-PROGRAM**
1–3. City of Orillia; rows 9–10 200 LOADED-OK; catchment quoted: *"Support Persons apply to both conventional and specialized transportation services"* — broader than Barrie's card, which is transit-conventional only.
4. **Eligibility, quoted verbatim** —
   > "Support persons ride free of charge. Riders who require a support person must show a need for assistance with mobility, communication, accessibility, or personal or medical care. A support person may be a personal support worker, volunteer, family member, or friend."
   > "Neither service can charge fares to support persons. People who need assistance from a support person when travelling must demonstrate this need."

   Constraint quoted: *"A registered OWLS client cannot act as an attendant."*
5. **Contact** — 705-325-3975 · service@orillia.ca. 6. **Currency** — live fare page carrying the 2027-03-31 commitment.
**Route** — *"please have the support person fill out 'Section E: Support Person Application' of the ridership application."*

##### S009. Orillia Transit — free fare for CNIB cardholders — **BUILD-PROGRAM**
4. **Eligibility, quoted** — **"Those with a valid CNIB card may ride Orillia Transit for free."** Row 10, 200 LOADED-OK. Contact 705-325-3975. Currency: current fare table. All six met.

##### S010. Orillia Day Camp Buddy Program — **BUILD-PROGRAM** + **PHONE**
1. **Entity** — City of Orillia Parks and Recreation. 2. **URL** — row 13, 200 LOADED-OK.
3. **Catchment** — City of Orillia day camps.
4. **Eligibility, quoted verbatim** —
   > "The Day Camp Buddy Program provides one-on-one support to children who may need extra assistance in our day camps, enabling and aiding them in the participation of our day camp program."
   > "A child may benefit from a Buddy if they: Have physical, visual, hearing, developmental, or intellectual challenges. Require extra support to participate in group activities. Receive assistance at school or from a community agency. Experience anxiety or social challenges in new environments. Need help staying engaged, following instructions, or managing emotions in a group setting. Have never attended a structured program and need extra guidance."
5. **Contact** — camps@orillia.ca · recreation@orillia.ca · 705-325-4386 · 255 West Street South.
6. **Currency** — *"Parent Handbook - Camp 2026"* linked with a first-day sign-off requirement; live Participant Intake Form.

**Honest phrasing.** No family fee is published. Ship the eligibility test and the route; **omit cost entirely** until the phone item resolves. The sponsorship line (*"Every $400 given directly sponsors one child at camp"*) implies donation-funded capacity but does **not** establish a family fee — do not infer one.

##### S011. Orillia — External Support Persons attend free — **BUILD-PROGRAM**
4. **Eligibility, quoted verbatim** —
   > "Individuals may attend any of our programs or facilities with their own external support person or personal mediator that is arranged by the participant. The City of Orillia does not arrange external support workers. The support person/facilitator will not be charged any additional fees."

   Gate quoted: *"A recent Police Record Check with Vulnerable Sector Screening (within 12 months of attending the program) if they are directly working with vulnerable populations other than the person they are there to support."* and *"The Mediator Support Form must be completed prior to the participant starting the program."*
Row 13, 200 LOADED-OK; contact 705-325-4386 / recreation@orillia.ca; currency = Camp 2026 handbook.

**Honest phrasing.** The asymmetry is real and should be stated plainly: **Orillia will not arrange a support worker; Barrie employs 1:1 staff for a fee.** In Orillia the free-admission policy only helps a family that already has a worker — the Buddy Program (S010) is the route for one that does not.

##### S012. Orillia Recreation Financial Assistance Program — **BUILD-PROGRAM**
1–2. City of Orillia; row 14, 200 LOADED-OK.
3. **Catchment, quoted** — *"Eligible Orillia residents"*.
4. **Eligibility, quoted verbatim** —
   > "Eligible Orillia residents receive a 70% discount on monthly FUN Pass Memberships."
   > "Applications are accepted year-round, with one submission per household, and eligibility is based on Statistics Canada low-income thresholds."

   **No disability eligibility prose exists on this page.** Recorded as such, not dressed up. Ships on the precedent established for the four carried income-only Simcoe recreation rows.
5. **Contact** — 705-325-4386 · recreation@orillia.ca · 255 West Street South.
6. **Currency** — **"Rates listed below are effective as of May 1, 2026."** Dated fee schedule; strongest currency form.
Agency stream verified verbatim: *"Agencies may request a maximum of 50 day passes per request, and a minimum of 14 business days must pass between requests."*

##### S021. Orillia — free parking in marked accessible spaces — **BUILD-PROGRAM**
1–2. City of Orillia; rows 11–12, both 200 LOADED-OK.
3. **Catchment, quoted** — downtown Orillia on-street and municipal lots, *"Parking is enforced Monday to Saturday from 9:00 a.m. to 5:30 p.m."*
4. **Eligibility, quoted verbatim** —
   > "Marked accessible spaces are free for vehicles displaying a valid accessible parking permit."
5. **Contact** — 705-325-1311 · service@orillia.ca. 6. **Currency** — current posted hourly rates ($3.00 / $1.75 on-street, $1.00–$1.25 in lots); Passport Parking named as the live payment app.

**⚑ Must ship as a SEPARATE row from Barrie's (S006). The scopes genuinely differ and a family gets ticketed on the difference.** Orillia's exemption applies **only in marked accessible spaces**; Barrie's applies in **any** paid space citywide. Confirmed today that `/parking/parking-permits/` carries **no** accessible provision — a reader who lands there sees nothing.
Also verified: *"Parking at Couchiching Beach Park, Centennial Park, and Veterans' Memorial Park is free for everyone with the exception of boat trailer parking."*

##### S024. Mid-Pen Transit — Support Person Travels Free — **BUILD-PROGRAM**
1. **Entity** — Town of Midland, operating Mid-Pen Transit with Penetanguishene. 2. **URLs** — rows 15–16, 200 LOADED-OK.
3. **Catchment** — the Mid-Pen conventional network serving **Midland and Penetanguishene**. Two municipalities, named.
4. **Eligibility, quoted verbatim** —
   > "One support person can travel free on Mid-Pen Transit and must be able to assist with boarding and exiting, as well as manage the client's medical, behavioral, and personal needs."
   > "When is a support person required? If the passenger is prone to seizures or other medical conditions that require support · If the passenger needs physical assistance with mobility · If the passenger cannot travel alone · If the passenger poses a flight risk when left alone on the transit system · If the passenger displays unsafe or unacceptable behaviour that threatens safety"
5. **Contact** — 575 Dominion Avenue · service@midland.ca · 705-526-4275 ext. 2255.
6. **Currency** — fares page carries current 2026 rates (adult cash $3.25, student $2.75) and the live midland.usetransit.com Smart Card portal.

**Honest phrasing.** **No card and no application are published** for the Mid-Pen support-person provision — unlike Barrie's Attendant Card, the LINX Support Person Card and BWG's Pass. Write it as an at-the-farebox policy and do not invent an application step. Timestamped negative: **no application route for the Mid-Pen support-person provision is published as of 2026-08-20; method: full-body read of both Mid-Pen pages (rows 15–16).**

**Same page, new find not in the candidate set** — the Town also names *"Accessible Transit (AT), a service operated by **Community Reach** for residents who are unable to use public transit due to a physical, cognitive, visual, or sensory disability"*, plus a *"Transportation Linking Communities Program"* door-to-door for Midland and Penetanguishene, requiring an Online Registration Form and a Medical Assessment Form. **This is the specialized-transit answer for Midland/Penetanguishene and it is absent from both the candidate set and (on the evidence I have) the carried set.** Flagged for the residue list.

##### S025. Springwater — Camp & Recreation Inclusion Services — **BUILD-PROGRAM**
1–2. Township of Springwater; row 17, 200 LOADED-OK.
3. **Catchment** — Township of Springwater camps and recreation programs (Elmvale, Minesing, Midhurst).
4. **Eligibility, quoted verbatim** —
   > "How do I know if my child requires additional support? Additional support is required, if: Extra support is required at school · A disability exists that could affect the safety of the participant or other participants in the camp · Extra support is required at home for basic care · Participant is associated with a support agency and/or program · Participant has a safety plan with their educational institution · There are behaviours to be managed i.e.: biting, scratching, pinching, eloping etc."
   > "Yes, you may provide your own support worker. We require that they provide us with a Vulnerable Sector Screening and sign a release of liability prior to attending a program with a participant."
5. **Contact** — 705-728-4784 x2053 · recreation@springwater.ca. 6. **Currency** — 2026-dated age rule (*"turning the minimum age by September 4, 2026"*); footer *"© 2026 Township of Springwater"*.

**⚑ The caveat MUST travel with the row.** Both hard limits confirmed verbatim on the live page:
> "participation in camps requires all campers be fully potty trained and washroom independent (no pull-ups)… Campers who are unable to be fully independent may result in the camper's removal from the program."
> "The Township of Springwater reserves the right to re-evaluate a participant's registration if: The participant's needs cannot be safely met · The participant poses a danger to themselves or others · Staff are unable to meet the care level necessary… · The participant's medical, physical or behavioural condition is significantly different to what was disclosed."

This is the title-vs-prose trap live: the section is called "Inclusion Services" but **the Township supplies no worker** — *"A family member, friend, trained support person or social worker, at least 16 years of age, or older, can provide support."* A caregiver told only "Springwater has inclusion services" is misled on both counts.
**Currency caveat:** a stale line survives beside the current content — *"Registration is now open for 2025 Springwater Summer Camps"* — on a page that elsewhere carries 2026 dates. Confirmed still present today.

##### S026. Oro-Medonte Recreation Fee Assistance — intake body — **DEPTH-EDIT** → `prog_oro_medonte_rec_assist`
**Carried row says:** `apply_url` = `https://watvnew.com/contact-us/support-application/`; notes = "administered via We Are The Villagers (Policy POL-PR-014)"; `program_mechanics` = "Apply to We Are The Villagers with residency + ID + income/need documentation".
**Source says today (row 18, 200 LOADED-OK), verbatim:**
> "The Township of Oro-Medonte, in partnership with We Are The Villagers, is committed to making recreation accessible to all residents."
> "Program Overview: We Are The Villagers will manage and distribute the recreation fee assistance funds on behalf of the Township."
> "How to Apply — Residents can apply directly through the We Are The Villagers website. Application for Funding – We Are The Villagers"

**Finding: our carried row is already correct on the route.** `apply_url` already points at We Are The Villagers, and the mechanics field already describes the partner-administered flow. **This is a confirmation, not a correction** — the feared failure moment (sending a family to the Township) does not exist in our data.
What the edit is actually worth: the Township now states the delivery-agent change **twice, verbatim**, which lifts `confidence` from `medium`. Requirements confirmed verbatim: *"Proof of residency in Oro-Medonte · Identification for each household member applying · Documentation of household income or financial need"*.
**Dollar figure: still not published.** Timestamped negative — **no subsidy amount, cap or percentage is published on the Township page as of 2026-08-20; method: full-body read of rows 18–19.** Our row correctly carries no amount. Keep it that way.
No disability eligibility prose on the page. Contact: Township admin 705-487-2171.

##### S027. Tiny Affordable Recreation Program — **DEPTH-EDIT** → `prog_tiny_affordable_rec`
**Carried row says:** $500/family/yr tiered, first-come first-served, We Are The Villagers + Jumpstart + Youth Reach. **All confirmed verbatim today.**
**URL movement:** the carried row's four URLs use `/recreation-community/programs-registration/…`; that path **301-redirects** to `/recreation-community/programs-and-registration/…` (rows 20–21). Repoint.
**Genuinely new, quoted verbatim from row 20:**
> "Through the Affordable Recreation Program, you can delay payment of registration fees until three weeks before your program starts. If financial assistance would help, apply for a subsidy anytime before the application deadline (at least 2 weeks before payments are due)."
> "Application Deadline: Apply for funding at least 2 weeks before your program's start date to be eligible for funding."
> "Note: The credit must be used before December 31 of the current year."
> "There is a maximum funding allocation of $500 per family per year."

Tier table confirmed: 100% / 75% / 50% / 25% of registration fee for the 1st / 2nd / 3rd / 4th registrant, *"1 Activity"* each.
**The fee-deferral limb is the caregiver-relevant addition** and is operationally distinct from a discount: it lets a family hold a spot before money is available. Our row does not carry it. Also add the 2-week deadline and the December 31 credit expiry.
No disability eligibility prose. Route: Play Portal account → register → complete the We Are The Villagers application from the confirmation email → credit lands on the Play Portal account.

##### S029. Tay Township Accessibility and Functional Needs Registry — **BUILD-PROGRAM**
1. **Entity — confirmed live, and the data holder is named.** Township of Tay **Fire and Emergency Services**. The form is served from `forms.tay.ca/**Fire-Department**/FNR-Form` and its own submission text names the holder:
   > "By submitting this completed form, I am requesting this information be entered into the database for the Tay Township Functional Needs Registry. The information in this registry will be used to alert public safety responders (police, fire and EMS) that an individual residing at this address has a disability that may hinder evacuation or transport. This will also notify them of premise information such as lock boxes, hidden keys etc. This information is confidential and will only be used in the event of an emergency."

   **Answer to the probe: the Township of Tay holds the data, through its Fire Department, and discloses it to police, fire and EMS.** The registry is voluntary and confidential.
2. **URLs** — row 53 (`tay.ca/AFNR` **301 → forms.tay.ca/Fire-Department/FNR-Form**, 200, **live submit form with a working field set including "Home Oxygen System"**), rows 54–55 both 200 LOADED-OK.
3. **Catchment** — Township of Tay residents; paper pick-up at *"the Municipal Office located at 450 Park Street, Victoria Harbour"*. One municipality, correctly scoped.
4. **Eligibility, quoted verbatim** —
   > "Do you or a loved one have medical, access, or functional needs that would place you at higher risk during an emergency event? … If you are on oxygen, have a physical disability that would make it difficult to evacuate or have other medical needs, you are strongly encouraged to fill out the Tay Township Accessibility and Functional Needs Registry as part of your Emergency Preparedness Plan."

   Not age-gated, despite living under a `/living-here/seniors/` path. Free.
5. **Contact** — Jenny, jduffy@tay.ca, 705-534-7248 x262; programme owner Shawn Aymer (GM Protective & Development Services / Fire Chief / CEMC), 705-534-7248 x253, saymer@tay.ca.
6. **Currency — and a correction to the register's evidence.** The register cited a *"dedicated launch release"* as currency. **The release is dated June 19, 2023** (verbatim: *"Date: June 19, 2023"*). A three-year-old launch release is provenance, not currency. **What actually carries currency here is stronger than a release: the submit form at `forms.tay.ca/Fire-Department/FNR-Form` returns 200 with a live field set today, and the description is on the current `/living-here/seniors/` page.** A live form endpoint is an operating service; a registry listing would not have been. Recorded per the registries-≠-currency rule.

**Category note.** Antonio carries no emergency/functional-needs registry for any area. Worth flagging to the census skill as a possibly missing **category**, not just a missing row.

##### S030. Penetanguishene Access to Affordable Recreation — **BUILD-PROGRAM** + **PHONE**
1–2. Town of Penetanguishene; rows 22–23, both 200 LOADED-OK (the PDF text extracted, 1 page).
3. **Catchment, quoted** — *"The Access to Affordable Recreation Policy, extends to residents of Penetanguishene, regardless of age"* and *"Anyone who resides within the Town of Penetanguishene can apply."*
4. **Eligibility, quoted from the application PDF** —
   > "Household income will be determined using the Notice of Assessment document from the CRA. A Notice of Assessment must be provided by all adults and household members with income. The Notice of Assessment(s) must be from within 12 months of the date of application. The Notice of Assessment(s) will be compared to Statistics Canada Low Income Measure to confirm eligibility."

   **Purely income-tested. No ODSP route, no disability stream, no support-person provision.** Recorded plainly.
5. **Contact — the conflict is real and live today, and here is the resolution.** The web page's contact block names *Danielle Torrie, 705-549-7453 ext. 231, dtorrie@penetanguishene.ca*. The fillable PDF, same extension, gives *dbrown@penetanguishene.ca*. **Both are live today; they disagree.** But the page's own instruction does not use either:
   > "Complete an application form, in person at Townhall or by emailing recreation@penetanguishene.ca"

   **Ship the department mailbox `recreation@penetanguishene.ca` and the phone 705-549-7453 ext. 231. Ship neither personal mailbox.** That is the honest resolution — the route the Town itself publishes — and it removes the need to guess which staffer is current. PHONE item retained only to confirm the named holder.
6. **Currency** — live fillable application PDF; page in current sitemap.
**Coverage quoted verbatim:** *"Recreation programs directly delivered by the Recreation & Community Services Department · Annual Membership Fee for the Penetanguishene 55+ Centre · Annual Membership Fee for the Penetanguishene Centennial Museum · Registration in a Day Camp hosted by BGC North Simcoe · Registration in recreation programs offered by third-party organizations as approved by the town of Penetanguishene."* Plus *"Some registration restrictions apply."* **No percentage or dollar cap is published** — timestamped negative: **no subsidy rate or cap published as of 2026-08-20; method: full-body read of the page and full text extraction of the 1-page application PDF.**

##### S034. BWG Leisure Centre — Inclusion and Support Services — **BUILD-PROGRAM** ⚑ **MOVED ON COST**
1–2. Town of Bradford West Gwillimbury; rows 24–25, 200 LOADED-OK.
3. **Catchment** — Town of BWG programs and camps at the BWG Leisure Centre.
4. **Eligibility, quoted verbatim** —
   > "The Town of Bradford West Gwillimbury promotes and encourages people with any exceptionalities and/or disabilities to participate in a wide variety of activities offered by the Community Services Department."
   > "If the participant needs aligns with one or more of the statements above, please contact Natalie Coutts Inclusion Coordinator 905-775-7529 Ext 8307"
5. **Contact** — **Natalie Coutts, Inclusion Coordinator, 905-775-7529 ext. 8307** — confirmed present in the live body three times.
6. **Currency** — active Winter Break / March Break / Summer cycle described with a named serving coordinator.

**⚑ MOVEMENT — the register's cost field is wrong.** The register states *"COST: free, but rationed"*. The live page says:
> "Additional one-to-one Inclusion fees are added on top of the general registration fees."

**The 1:1 support is a paid add-on, not free.** Ship it as a fee, with the amount unpublished (timestamped negative: **no 1:1 inclusion fee amount is published as of 2026-08-20; method: full-body read of rows 24–25**). Shipping "free" here would be a direct failure moment at the point of registration.

**Rationing confirmed verbatim:** *"The inclusion one-to-one support is a limited resource and is available on a first come, first serve basis and is available for a maximum of 1 week per child."*

**Both gates confirmed verbatim and must travel with the row:**
> "To be program ready, participants must: … Interact and participate within the program environment based on the participants abilities and needs; However, it is asked that participants show the ability to participate in 50% of the programs."
> "Should behaviour occur that presents potential harm to self, others, or property, the participant may be denied access to the program. The Town of Bradford West Gwillimbury refund policy will apply."
> "Town of Bradford West Gwillimbury staff do not provide any ongoing medical interventions or support therapies (i.e. injections, g-tube feeding, administering medication etc.)."

**Newly captured operational layer** — registration is **not self-serve**: *"Registration must be completed by the Inclusion Coordinator."* Families must also *"schedule and attend an in-person 'Get to Know You' meeting with the Inclusion Coordinator"* and complete *"A mandatory Camper Profile Package that includes an All About Me package, Independent Education Plan, and a Safety Plan"* beforehand. That is a multi-week lead time a caregiver cannot guess.

**Second BWG programme found on the same page, not in the candidate set — Sidekick Volunteer Program:**
> "The Town of Bradford West Gwillimbury obtains and trains volunteers to support children with disabilities to participate in our general registered programming. A Sidekick Volunteer is offered at no additional cost (program fees still apply). Support is available for children 3-13 in any active, arts, or education program based on the resources available."
> "sidekick volunteers cannot be guaranteed and are based on a first-come, first-serve basis."

**This is the free tier that S034 is not.** It belongs in the residue list as a distinct row: paid 1:1 Inclusion Facilitator (capped at one week) versus free but unguaranteed Sidekick Volunteer (ages 3–13).

##### S035. BWG Leisure Centre — Support Person Pass — **BUILD-PROGRAM**
4. **Eligibility, quoted verbatim** (row 24, 200 LOADED-OK) —
   > "Support Person Pass — Individuals in need of support to participate in a drop in program may attend with a support person to assist him/her. If the support person's sole purpose for attending is to support and integrate an individual with special needs, access for the support person is free. For regular customers attending with a support person, a support person pass can be obtained free of charge. Present the card upon arrival and the support person will enter at no charge. Forms are available at the customer service desk."
3. Catchment: BWG Leisure Centre drop-in programs. 5. Contact: 905-775-7529 ext 8100. 6. Currency: live 2026-build Town site. All six met.

##### S036. BWG — Adapted / Special Needs Swimming Lessons — **BUILD-PROGRAM**
4. **Eligibility, quoted verbatim** —
   > "Swimming Adapted Programs — Specialized instructional programs are available in Aquatics that promote the dignity, independence and potential of persons with disabilities. The special needs swim lessons strive to meet the swimming goals of individuals with identified special needs. All participants are required to complete a Participants with Special Needs form prior to his/her first lesson."

**Adapted infrastructure confirmed verbatim** and worth carrying because it answers what caregivers actually ask:
> "The leisure pool is heated to approximately 86°F and the relaxation pool to approximately 90°F, which can accommodate those with muscular, circulatory or neurological impairment who require warmer temperatures. The aquatic centre also includes ramp entry into the leisure pool and chair lift entry to both the lap pool and the relaxation pool. A water wheelchair is available for clients to use between the change room and the pool itself. The family change room also includes a Hoyer lift and an adult change table to assist persons requiring transfer."
Row 24, 200 LOADED-OK. Contact 905-775-7529 ext 8100. Lesson fees apply.

##### S037. BWG Transit — Support Person Pass — **BUILD-PROGRAM**
4. **Eligibility, quoted verbatim** (row 26, 200 LOADED-OK) —
   > "Support Person Program — If you require a support person to accompany you on BWG Transit, complete a Support Person Pass application. Support Persons travel for free to assist you throughout your journey."
   > "Argo buses include both a Priority Seating area for people with disabilities and a Courtesy Seating area for passengers who may benefit from a seat but do not have a disability, such as support persons, expectant mothers, or people with small children in strollers."
3. Catchment: BWG Transit service area (on-demand, operated through Argo). 5. Contact: return address and email are on the fillable PDF (not loaded — the page states *"The address and e-mail to return it to are included on the form"*). 6. Currency: current Argo on-demand operator named; site build current.
**Honest phrasing.** A support-person provision, **not** a low-income fare. The application PDF itself was not loaded, so the return address is carried as "on the form", not asserted.

##### S038. Innisfil A.I.R. — Inclusion Counsellors at Town camps — **BUILD-PROGRAM**
4. **Eligibility, quoted verbatim** (row 27, 200 LOADED-OK) —
   > "Town of Innisfil camps provide an integrated and inclusive space for all participants. If your child requires assistance, we have inclusion counsellors available to offer support. Please make sure to register early, as we have limited space. In the event that there is not an Inclusion Facilitator available to support a camper, then the camper does have the option to provide their own qualified mediator or support worker."
   > "Please contact us at activeinnisfil@innisfil.ca and we will send you a copy of our Accessible Inclusive Recreation (AIR) Information Packages and add you to our mailing list. If you attended camp in the past, you will receive the AIR Information Package in the mail."
3. Catchment: Town of Innisfil municipal camps. 5. Contact: activeinnisfil@innisfil.ca · 705-436-3710. 6. Currency: *"Explore our 2026 summer camp options. Spots fill quickly!"* plus dated 2026 sessions (*"July 27, 2026 to July 30, 2026"*) and *"© Town of Innisfil 2026"*.
**Honest phrasing.** The support is **not guaranteed** — the fallback is the family's own worker. Say so.

##### S039. Innisfil Transit — Personal Support Worker rides free — **BUILD-PROGRAM**
4. **Eligibility, quoted verbatim** (row 28, 200 LOADED-OK) —
   > "Riding with a Personal Support Worker — Personal Support Workers (PSW) are not counted as additional passengers while working. If you require a PSW to accompany you, please contact our Customer Service department at 705-436-3710 or inquiry@innisfil.ca to ensure your Innisfil Transit fare is being charged accordingly."
3. Catchment: Innisfil's geographic borders plus trips to/from Barrie South GO and Bradford GO.
5. Contact: 705-436-3710 · inquiry@innisfil.ca.
6. **Currency** — the page documents a fare change **effective July 1, 2026** and a Teen Transit Pilot running *"until December 31, 2026"*. Current fare mechanics confirmed verbatim: *"A minimum flat fee of $3.25 will be automatically applied to your trip"* (single passenger), *"The minimum flat fee for UberX trips is $6.50, regardless of the number of passengers"*, *"the Town will cover up to $10 of your trip fare for up to 50 trips per month"*.
**Honest phrasing.** The benefit is precise: the PSW does not trigger the multi-passenger flat fee, so the rider pays $3.25 rather than $6.50. It is not a free ride for the rider.

##### S040. Innisfil Transit — Wheelchair Accessible Vehicle service — **BUILD-PROGRAM**
4. **Quoted verbatim** —
   > "Wheelchair accessible vehicles — If you need a wheelchair accessible vehicle, you can call Barrie-Innisfil Taxi at 705-721-7777 or use the Barrie-Innisfil taxi mobile app. Please give a minimum of 24 hours of notice—additional notice if possible—and indicate you are booking for 'Innisfil Transit' to get the same Innisfil Transit services and fares."
Row 28, 200 LOADED-OK. Contact: Barrie-Innisfil Taxi 705-721-7777; Town 705-436-3710.
**This is the highest-value operational conditional in my cluster.** A wheelchair user who books the same taxi without saying "Innisfil Transit" pays taxi rates; saying it converts the trip to the subsidised transit fare. Unguessable, and it should be stated as an instruction, not a description.

##### S041. Innisfil — free parking with an Accessible Parking Permit — **BUILD-PROGRAM**
1–2. Town of Innisfil; row 30, 200 LOADED-OK (URL resolved from `01_sub_southwest.md`).
3. **Catchment, quoted** — *"Town-owned lots"*; named lots verified: Innisfil Beach Park, Guest Road Lot, Shore Acres (Neilly Road Lot).
4. **Eligibility, quoted verbatim** —
   > "Parking is free in Town-owned lots with a valid accessible parking permit."

   and repeated per lot: **"Accessible parking spots are free if you have an Accessible Parking Permit"** (found twice in the live body, under Innisfil Beach Park and under the Shore Acres/Guest Road block).
5. **Contact** — By-law Enforcement, 705-436-3710 ext. 5 · inquiry@innisfil.ca.
6. **Currency** — 2026 fee-schedule figures on the page, confirmed verbatim: *"Cars, boat trailers, and vehicles cost $10.60 per hour up to a maximum of $53.10"* (Innisfil Beach Park); *"Cars, boat trailers and vehicles cost $6.20 per hour up to a maximum of $39.80"* (Shore Acres / Guest Road); *"The penalty for parking in an accessible space without a proper permit is $310."*

**⚑ Scope nuance that separates this from Barrie's row.** The Town-wide sentence says free *"in Town-owned lots"*; the per-lot sentences say free *"Accessible parking spots"*. The two are not identical in scope. Ship the Town-wide sentence as the rule and the per-lot sentence alongside it; **do not** write "free in any space" (that is Barrie's rule, not Innisfil's).

##### S042. Colltrans — Support Person free fare — **BUILD-PROGRAM**
4. **Eligibility, quoted verbatim** (row 34, 200 LOADED-OK) —
   > "A support person will not be charged while assisting a rider*"
   > "*A support person is defined as a person who assists the rider with communication, mobility or medical needs."
3. **Catchment, quoted** — *"Within Collingwood, three transit routes operate, including a connection to the Town of The Blue Mountains."* Terminal at 28 Second Street.
5. Contact: Service Collingwood 705-445-1030 · service@collingwood.ca.
6. **Currency** — current fares confirmed verbatim: Adults $2.25, Seniors (60+)/Students $1.75, monthly Adult $41.00 / Seniors $31.00 / BLINK $41.00.
**Route** — no application described; at-the-farebox.
**Currency caveat, timestamped.** The same live page still carries stale TransitPLUS text: *"Accepting applications as of Friday October 21st 2022, service is expected to start in November 2022."* Present today, 2026-08-20. The Colltrans fare table is current; the TransitPLUS block on this page is not maintained. Do not source TransitPLUS currency from it.

##### S044. New Tecumseth — Inclusion Support Services — **BUILD-PROGRAM**
4. **Eligibility, quoted verbatim** (row 41, 200 LOADED-OK) —
   > "Inclusion Support Services provides: 1:1 and 1:2 Inclusion Facilitator's in our Summer Day Camps, consultation, planning, accommodation strategies, community development and outreach, and support for participants attending with their own support person."
   > "During the summer months, the Town provides residents who require Inclusion Support with a dedicated 1:1 or 1:2 Inclusion Facilitator for a maximum of two weeks. This service fills quickly. Resident families requiring 1:1 or 1:2 support are encouraged to express their interest through the 'Inclusion Camp Care – 1:1 Support Request' form, which opens alongside camp registration."
   > "External Support Persons – Camps and Registered Programs — When an Inclusion Facilitator cannot be provided, families may choose to bring their own dedicated External Support Person."
3. Catchment: Town of New Tecumseth recreation programs and day camps; the facilitator is for **"residents"**.
5. Contact: **inclusionsupportservices@newtecumseth.ca** · 24 Tupper St. W., Alliston · 705-435-3900 / 905-729-0057.
6. **Currency** — camps page publishes dated 2026 registration windows verbatim: *"Take a Sneak Peek on February 3 at 7AM or Register March 3 at 7AM"* (row 42, 200 LOADED-OK).
**The operative facts are the cap and the queue** — two weeks maximum, *"This service fills quickly"*, and residents only. A family that registers late gets the external-support-person route instead. The row must say so.
**Newly captured:** *"Participants may request an internally issued Support Person Card to support ongoing ease of entry"* for general facility access and drop-in programs — a distinct sub-provision; and External Support Persons must complete *"An External Support Person Agreement"*.

##### S045. Wasaga Beach — Mobi-Mats, Mobi-Decks, Mobi-Chairs — **BUILD-PROGRAM (existence)** + **PHONE (the route)**
1–2. Town of Wasaga Beach; rows 43–45, all 200 LOADED-OK.
3. **Catchment — verified at the beach-area grain.** Mobi-mats are named on the live Beaches page at **Beach Area 2**, **Beach Area 4** and **Beach Area 5** (quoted: *"an accessible mobi-mat"* / *"an accessible Mobi-Mat"*), out of eight beach areas. Beach Areas 1, 3 and 6 carry amenity lists with **no** mobi-mat named. Register's claim of 2/4/5 confirmed exactly.
4. **Disability relevance** — a beach-access device, quantified by Council action:
   > "Since 2015, the Town, in collaboration with Ontario Parks, has purchased and installed 14 Mobi-mats, two Mobi-decks and four Mobi-chairs."
   > "In 2024, the Town's Accessibility Committee received Council approval to invest $7500 to purchase two Mobi-Wings and two Mobi-Decks, which can connect to existing Mobi-Mats. This will give visitors and residents the ability to maneuver mobility devices off Mobi-Mats and onto Mobi-Decks, to allow for extended periods of stay."
   > "In 2025, the Town's Accessibility Committee received Council approval to invest $10,000 in an additional 25-foot Mobi-Mat and six additional Mobi-Decks."
5. **Contact** — Town of Wasaga Beach, 30 Lewis Street, **705.429.3844**.
6. **Currency** — news release **dated Feb 27, 2025**; Beaches page carries live beach-water-testing status and a current site build.

**⚑ Ownership nuance found today that the register does not carry.** On the Town's accessibility page, *"Beachfront Mobi-Mats & Mobi-Chairs"* is a **bare link label with no body text**; the substantive prose sits under a heading reading **"Provincial Park Beach Accessibility"**:
> "Wasaga Beach Provincial Park offers a range of accessible features to help visitors of all abilities enjoy the shoreline. Select beach areas include mobi-mats, accessible washrooms, and nearby parking to make it easier to experience the sand, water, and scenic views of Georgian Bay."

So the devices are Town-purchased but deployed on **provincial-park beachfront, in collaboration with Ontario Parks**. A caregiver planning a visit needs that, because it determines who to ask on site.

**⚑ The borrowing route is not published — do not invent one.** Timestamped negative: **no booking, borrowing or sign-out route for the four Mobi-chairs is published as of 2026-08-20; method: full-body reads of the Town accessibility page, the Beaches page and the accessibility news release (rows 43–45).** The Town itself acknowledges the gap verbatim: *"In 2025, funds have also been set aside to improve signage and communications at Ontario Parks, to better inform and educate people on how to access the Town's Mobi-mats during their visits."*
**Ship the existence and the three named beach areas. Omit the route.**

##### S046. Collingwood — free parking with an Accessible Parking Permit — **BUILD-PROGRAM**
4. **Eligibility, quoted verbatim** (row 35, 200 LOADED-OK) —
   > "Am I permitted to park for free if I have an Accessible Parking Permit? — Individuals displaying a valid Accessible Parking Permit are permitted to park for free in all municipal paid parking locations but are required to abide by any time limits or restrictions that may apply to that location."
3. Catchment: *"all municipal paid parking locations"*, Town of Collingwood — including the paid waterfront lots, since this is the waterfront-parking page.
5. Contact: Service Collingwood 705-445-1030 · service@collingwood.ca.
6. **Currency** — live seasonal schedule quoted: *"A resident/non-resident parking permit is valid for the current calendar year only (May to October) when paid parking is in effect."*
**Honest phrasing.** Exemption is from **payment only**, not from time limits. Wording is near-identical to Barrie's, but they are separate municipal rules and must be separate rows.

##### S047. Centennial Aquatic Centre — accessible/adapted aquatics — **BUILD-PROGRAM**
4. **Eligibility/accommodation, quoted verbatim** (row 37, 200 LOADED-OK) —
   > "Accessible Collingwood — The Town of Collingwood provides accessible and inclusive aquatic facilities. Features include accessible change rooms, showers, pool access supports such as ramp entry and lift equipment, and low sensory swim times when possible. Lesson accommodations are available upon request to support participation for all."

   Support-person provision: *"Family/Accessible Change Room - Intended for the following uses: … Individuals with special needs accompanied by an opposite gender support worker."*
**Adapted infrastructure verified verbatim:** *"Main Pool Temperature: 81 degrees F"* · *"Warm Water Pool Temperature: 91 degrees F"* · *"Main pool includes a 'lift chair' to assist transfer patrons transfer from the dect to the pool and from the pool to the deck"* [sic, Town's typo] · *"Universal changeroom with hydraulic adult bench as well as accessible cubicles with seating and shower area"*.
5. Contact: **705-445-1030 ext. 3382** · prc@collingwood.ca — quoted route: *"please call 705-445-1030 ext. 3382 or email prc@collingwood.ca in advance of your visit to make any additional arrangements."*
6. Currency: 2026 swim admission schedule live (*"Single Admission: $5.50"*, Frequent Swim Card $41.81).

**⚑ Do NOT state a low-sensory swim schedule.** The page hedges — *"when possible"* — and publishes no times. Timestamped negative: **no low-sensory swim schedule is published as of 2026-08-20; method: full-body read of row 37.** Telling a caregiver there are low-sensory swims when none are scheduled is precisely the failure this project exists to prevent. Carry the phrase with its hedge intact, or route the family to the ext. 3382 call instead.

##### S048. Innisfil F.A.I.R. — **DEPTH-EDIT** → `prog_innisfil_fair`
**Carried row says:** 25% off, max $200 per participant per year, need-based, no-refusal-for-inability-to-pay; all four URLs = `https://innisfil.ca/en/recreation-parks-and-culture/fee-assistance-program.aspx`.
**Source says today (row 29, 200 LOADED-OK), verbatim:**
> "Successful applicants may receive a discount of up to 25% toward Town program registration fees, with a total of $200 per year, per participant."
> "Applicants must be a resident of Innisfil to apply for the F.A.I.R. program. We strive to make our recreation programs accessible to all, and we do not turn down any applicants due to an inability to pay."

**Our figures are correct. No correction to the values.**

**⚑ URL movement — a real one.** The carried `.aspx` URL **301-redirects twice** and lands on `https://www.innisfil.ca/resident-services/permits-applications-licences/recreation-fee-assistance-program` (row 32), which is a **stub** carrying only the title and a link onward. The actual content page — with the 25%, the $200, the residency test, the deadline and the proof list — is at `https://www.innisfil.ca/community-recreation/recreation-wellness-programs/registered-programs/fee-assistance-program` (row 29). **Repoint all four URL fields to row 29.** A user who follows our current link reaches a page that answers nothing.
**Newly available and worth adding:** *"Please ensure your application is submitted to the Town at least two weeks before the beginning of your activity or program."* and *"our staff will contact you with a response within approximately 10 business days."*
Nearest disability adjacency, in the proofs list: *"Letter from a supporting agency, such as a respite worker, social services, etc."* — an accepted proof, not an eligibility route. Do not upgrade it into one.
**⚑ And a cross-programme link our data does not carry — see §8.**

##### S049. Collingwood Affordable Recreation — **DEPTH-EDIT** → `prog_collingwood_affordable_rec` ⚑ **VALUE MOVED**
**Carried row says:** `overview_url`/`eligibility_url`/`apply_url`/`contact_url` all = `https://www.collingwood.ca/` (site root); `typical_annual_value_high: 150`; notes = *"100% subsidy up to $150 per individual per 12 months; covers swim/skate passes, lessons, museum day-camps, minor sport registration"*; confidence `medium` pending an exact program-page URL.

**URL repoint confirmed.** `https://www.collingwood.ca/recreation` (row 38) is 200 LOADED-OK and carries the programme block verbatim:
> "The affordable recreation program is directed at individuals and households who face financial barriers to participating in sport and recreation programming providing fee assistance to Collingwood residents."
> "Eligible households can access financial credit which may be directed at subsidizing programs delivered by the Parks, Recreation & Culture Department including swim or public skate passes, swimming lessons, and Museum day-camps as well as community recreation or minor sports delivered in Collingwood recreation facilities."

**⚑ I loaded the two PDFs the register flagged as never-loaded (rows 39–40, both 200, text extracted). They move the value.** The policy overview PDF says:
> "12 Month Pass to Centennial Aquatic Centre and/or Public Skating Pass"
> "100% subsidization to a maximum of $150.00 per individual during a 12-month period for programs delivered by the Parks, Recreation & Culture Department (ex. swimming lesson, camps, skating) shared in the form of credits through our online registration platform, PerfectMind"
> "50% subsidy to a maximum of $100.00 per individual during a 12-month period to offset costs for registration fees for community recreation or minor sports that use Town of Collingwood Recreation facilities (ex. hockey, curling, baseball, soccer, swimming, rugby, tennis, pickle ball, lawn bowling) shared directly with the club or organization delivering the program."

**Our row conflates two limbs into one.** It says minor sport is covered under the 100%/$150 credit. **It is not — minor sport is a separate 50% limb capped at $100 and paid to the club, not to the family.** A family told "100% up to $150 covers hockey" will be wrong about both the rate and the payee. The true ceiling across both limbs is **$250 per individual per 12 months**, plus a 12-month aquatic and/or public-skating pass that our row does not carry at all.

**Also newly captured from the PDFs:** *"Primary applicant must be at least 18 years"* · decision *"within 7-10 days"* · *"You must reapply every 12 months and can begin your application process 30 days prior to the end of the current enrolment period"* · *"Each member of your family is allocated a specific amount which cannot be transferred to other family members"* · *"Applications must be received and approved prior to program registration"* — a sequencing rule a family will otherwise get wrong.

**Disability hook — settled, negatively but usefully.** Timestamped: **no disability eligibility prose exists in either PDF or on the web page as of 2026-08-20; method: full text extraction of both PDFs (3 pp + 2 pp) and full-body read of row 38.** The only disability-adjacent string in either document is in the list of agencies that can verify financial need — which includes **"Breaking Down Barriers"** (Collingwood's independent-living/disability agency) and **"Children's Treatment Network"**. That is a **routing** fact, not an eligibility route: a family already connected to Breaking Down Barriers or CTN can have their form signed there. Worth carrying as route detail; **do not** promote it to a disability gate.
Confidence on this row can now move off `medium` — the URL is stable and the values are sourced.

##### S154. South Georgian Bay TransitPLUS — **ALREADY-SHIPPED, confirmed**
Carried row `prog_sgb_transitplus` already stores catchment `Wasaga Beach|Collingwood|Clearview` and the Red-Cross-replacement history. Independently re-corroborated today from two live municipal bodies rather than the news source: the Collingwood transit page (row 34) describes TransitPLUS replacing the Red Cross service and the Town-subsidised accessible taxi, and the Wasaga Beach transit page (row 46) states the tri-municipal catchment verbatim:
> "Specialized Transit enable residents to stay active within the service areas of the Town of Wasaga Beach, Town of Collingwood and Township of Clearview."

**No correction.** Currency caveat recorded at S042: the Collingwood page's TransitPLUS block still carries 2022 launch text. The Wasaga page is the better currency source and adds an application route: sections A + B (health-care professional), submitted to **Landmark Bus Lines**, reserve.st@landmarkbus.com, **705-446-1196**.

##### S156 / S157 / S158. Orillia OWLS / support person / CNIB — **REJECT (duplicate)**
These are the same three facts as S007, S008 and S009, from the same two live URLs (rows 9–10), found by a second finder that flagged the overlap itself (*"Flagging as likely-duplicate with finder 01"*). Correctly flagged. **Merge into S007/S008/S009; do not build six rows where three exist.** The evidence in the duplicates is identical to the evidence I verified above and adds nothing new except a second confirmation that `https://www.orillia.ca/en/living-here/accessible-transit.aspx` is a dead legacy path — which I did not re-test, since the current paths resolve.

##### S267. Innisfil Transit — Fair Transit Program — **BUILD-PROGRAM** + **PHONE** — see §8 for the full probe

##### S311. Wasaga Beach Transit — free fare for CNIB cardholders — **BUILD-PROGRAM**
1–2. Town of Wasaga Beach; row 46, 200 LOADED-OK.
3. Catchment: Wasaga Beach Transit.
4. **Eligibility, quoted from the complete live fare tables — both of them:**
   > One-way Transit Fees: "Visually Impaired (CNIB Card) | FREE"
   > Monthly Transit Pass: "Visually Impaired (CNIB Card) | FREE"

   Confirmed against the full tables (Adult $2.00 / Senior 60+ $1.50 / Student $1.50 / Youth 6-19 $1.50 / Child under 5 FREE; monthly Adult $40 / Senior $30 / Student $30 / Youth $5).
5. Contact: Town of Wasaga Beach, transit line **705.429.7873**.
6. Currency: current published fare tables plus a live Route 1 extension notice.
**Third CNIB-free system in the service area**, matching S004 (Barrie) and S009 (Orillia). The register's note that this was an *extraction* miss rather than a search miss is correct — the page was already loaded by an earlier finder.

---

#### 4. Two axes that differ town by town

##### 4a. Accessible parking — free-parking rule, by municipality

The rule is genuinely different in every town that publishes one. There is **no county-wide answer** and this cannot be one row.

| Municipality | Rule today (2026-08-20) | Verified |
|---|---|---|
| **Barrie** | Free in **any** municipal paid space, not only marked accessible ones; time limits still apply; waterfront spillover needs a separate permit | ✅ live body, row 7 |
| **Orillia** | Free **only in marked accessible spaces**, downtown on-street and lots, enforced Mon–Sat 9:00–17:30 | ✅ live body, row 11 |
| **Collingwood** | Free in **all municipal paid parking locations**; time limits/restrictions still apply; paid season May–October | ✅ live body, row 35 |
| **Innisfil** | Free in **Town-owned lots**; per-lot text says accessible **spots** are free; $310 penalty for parking in an accessible space without a permit | ✅ live body, row 30 |
| **Oro-Medonte** | **No exemption** (ADJ-07) | ⚠️ carried forward from ADJ-07; **not re-verified today** |
| **Bradford West Gwillimbury** | **No exemption** (ADJ-07) | ⚠️ carried forward from ADJ-07; **not re-verified today** |
| Wasaga Beach · Clearview · Midland · Penetanguishene · Tiny · Tay · Springwater · New Tecumseth · Essa · Adjala-Tosorontio · Ramara · Severn | **Unknown** | ❌ **not in my candidate set and not swept today.** Naming the grain: twelve named municipalities, individually unverified — not "the rest of the county" |

**Four distinct published rules across four towns.** A caregiver told "an accessible permit parks free in Simcoe" is wrong in Orillia (marked spaces only), wrong in Oro-Medonte and BWG (no exemption at all), and only partly right in Barrie (time limits) and Collingwood (May–October season).

##### 4b. Support-person transit passes, by system

| System / municipality | Provision | Application route | Verified |
|---|---|---|---|
| **Barrie Transit** | Attendant Card; one attendant 12+ free | Attendant Card application form | ✅ carried row, page re-read live today (row 8) |
| **Orillia Transit + OWLS** | Support person free on **both** conventional and specialized | "Section E: Support Person Application" of the ridership application | ✅ S008, rows 9–10 |
| **County LINX (16 members)** | LINX Support Person Card, free on conventional **and** specialized | Application completed by a regulated health professional | ✅ carried row, page re-read live today (row 48) |
| **Mid-Pen (Midland + Penetanguishene)** | One support person free | **None published** — at-the-farebox | ✅ S024, row 15 |
| **BWG Transit (Argo)** | Support Persons travel free | Support Person Pass application (fillable PDF) | ✅ S037, row 26 |
| **Colltrans (Collingwood)** | Support person not charged | **None published** — at-the-farebox | ✅ S042, row 34 |
| **Innisfil Transit (Uber)** | PSW not counted as an additional passenger | Phone/email Customer Service to set the fare | ✅ S039, row 28 |
| **Wasaga Beach Transit + TransitPLUS** | *"A support person can travel for free with confirmed eligibility. Complete the application form and follow the submission instructions."* | Application form; TransitPLUS submissions to Landmark Bus Lines | ✅ **verified live today, row 46 — NOT IN THE CANDIDATE SET** |
| **SGB TransitPLUS (Wasaga/Collingwood/Clearview)** | via the Wasaga page above | Sections A+B, health professional, to Landmark | ✅ carried row confirmed |
| Clearview · Tiny · Tay · Springwater · New Tecumseth · Essa · Adjala-Tosorontio · Ramara · Severn · Oro-Medonte | No municipal conventional transit surfaced in this sweep; LINX is the service | — | ❌ **not independently verified, municipality by municipality** |

**Eight systems, eight support-person provisions, and the routes differ: three require an application, two are at-the-farebox, one is a phone call, one is a health-professional form.** The candidate set captured seven. **Wasaga Beach Transit's is the eighth and was missed** — see the movement table.

---

#### 5. Items that MOVED on verification

| Item | Register / carried row said | Verified today (2026-08-20) |
|---|---|---|
| **S034** BWG 1:1 inclusion | "COST: free, but rationed" | **Not free.** *"Additional one-to-one Inclusion fees are added on top of the general registration fees."* Fee amount unpublished. |
| **S049** / `prog_collingwood_affordable_rec` | "100% subsidy up to $150/person/12mo; covers … minor sport registration"; `typical_annual_value_high: 150` | **Two limbs, not one.** 100%/**$150** for Parks-Rec-delivered programs (PerfectMind credit) **plus a separate 50%/$100** limb for minor sport, **paid to the club not the family**. Plus an uncarried *"12 Month Pass to Centennial Aquatic Centre and/or Public Skating Pass"*. Real ceiling **$250**. |
| **S049** URLs | All four fields = `collingwood.ca/` site root | `https://www.collingwood.ca/recreation` 200 LOADED-OK; both policy PDFs 200 and text-extracted for the first time in this sweep. |
| **S048** / `prog_innisfil_fair` URLs | `innisfil.ca/en/recreation-parks-and-culture/fee-assistance-program.aspx` (×4) | **301 ×2 → a stub page** carrying no substance. Content page is `/community-recreation/recreation-wellness-programs/registered-programs/fee-assistance-program`. Repoint. |
| **S027** / `prog_tiny_affordable_rec` URLs | `tiny.ca/…/programs-registration/…` (×4) | **301 → `/programs-and-registration/…`**. Repoint. |
| **S029** Tay AFNR currency | "dedicated launch release" cited as currency evidence | Release is dated **June 19, 2023**. Currency instead rests on the **live submit form** at `forms.tay.ca/Fire-Department/FNR-Form` (200 today) and the current `/living-here/seniors/` page. |
| **S026** Oro-Medonte route | Register framed it as a live route failure ("if our row sends a family to the Township, the route is wrong") | **Our row is already correct** — `apply_url` already points to We Are The Villagers. Confirmation, not correction. |
| **S030** Penetanguishene contact | Two conflicting personal mailboxes, unresolved | **Resolved without a phone call:** the page's own instruction routes to `recreation@penetanguishene.ca`. Ship the department mailbox; ship neither personal address. |
| **S045** Wasaga Mobi | "Accessibility page publishes 'Beachfront Mobi-Mats & Mobi-Chairs' under Accessibility Accomplishments" | That string is a **bare link label with no body**. The substantive prose sits under **"Provincial Park Beach Accessibility"** and attributes the features to **Wasaga Beach Provincial Park**. Devices are Town-purchased, deployed with Ontario Parks. |
| **`prog_simcoe_linx_support_person`** contact | notes: "call 705-735-6901"; sibling row notes "1-866-893-9300 ext 1353" | Support-person page today gives **1-866-893-9300 ext. 1210**, fax **705-726-9832**, transit@simcoe.ca. |
| **LINX PLUS+ catchment** | Suspected error (16 members, omitting Barrie/Orillia) | **Not an error — corroborated verbatim.** See §7. |
| **Support-person coverage** | Seven systems enumerated across the sweep | **Eight.** Wasaga Beach Transit publishes one and it is in no candidate record. |
| **S267 ↔ `prog_innisfil_fair`** | Treated purely as a name collision to keep apart | They collide *and* connect: **Fair Transit approval auto-approves F.A.I.R.** See §8. |
| **Midland/Penetanguishene specialized transit** | Not represented in the candidate set | Midland's own page names **Community Reach** Accessible Transit + Transportation Linking Communities, with a Medical Assessment Form route. Absent from the sweep. |
| **BWG free inclusion tier** | Candidate set has only the paid 1:1 (S034) | **Sidekick Volunteer Program** — free, ages 3–13, unguaranteed — on the same page, in no candidate record. |

**Movement count: 14.**

---

#### 6. PHONE ledger

| # | Who | Number | Exact question |
|---|---|---|---|
| 1 | Barrie Inclusion Services (S001) | **705-739-4220 ext. 4773** | "What does Inclusion One-to-One Support cost per program, and what does the Summer camp one-to-one support subsidy cover — is it a percentage, a flat amount, or a full waiver, and is there an application separate from the Inclusion Participation Form?" |
| 2 | Orillia Recreation / camps (S010) | **705-325-4386** | "Is there any fee to a family for the Day Camp Buddy Program on top of the day-camp registration fee, or is the Buddy provided at no additional charge?" |
| 3 | Penetanguishene Recreation (S030) | **705-549-7453 ext. 231** | "Two published contacts for Access to Affordable Recreation disagree — the web page lists dtorrie@penetanguishene.ca and the application PDF lists dbrown@penetanguishene.ca, both at ext. 231. Which mailbox is current? And what subsidy rate or annual cap applies — the policy page publishes none." |
| 4 | Town of Wasaga Beach (S045) | **705-429-3844** | "How does a visitor borrow one of the Town's four Mobi-chairs — where are they kept, is there a booking or sign-out process, and which of Beach Areas 2, 4 and 5 has one available?" |
| 5 | Town of Innisfil Customer Service (S267) | **705-436-3710** | "What is the size of the Fair Transit Program discount under the distance-based pricing that started July 1, 2026 — a percentage off the flat fee, a reduced flat fee, or a larger Town subsidy than the standard $10 per trip?" |
| 6 | BWG Inclusion Coordinator (S034) | **905-775-7529 ext. 8307** | "What is the additional fee for one-to-one Inclusion support, on top of the general camp registration fee, for the one week per child that is available?" |

---

#### 7. ⚑ THE LINX CATCHMENT PROBE

**Both carried rows read live today: `simcoe.ca/residents/linx-transit/accessible-transit/` (row 47, 200, 171,741 B) and `…/support-persons-linx/` (row 48, 200, 167,986 B), plus the routes index (row 50) and Route 3 (row 51).**

##### 7a. `prog_simcoe_linx_plus` — **the 16-municipality list is CORRECT. Do not change it.**

**Does the County publish a service area? Yes, twice.**
> "LINX PLUS+ service currently operates within 1 kilometer of our existing routes"
> "We provide door-to-door service only within 1 kilometre of our LINX Conventional Transit routes."

**Does it name Barrie or Orillia? Yes — and decisively.** Under a heading "CROSS-BOUNDARY TRAVEL":
> "**Note: Residents of the City of Barrie and City of Orillia are considered outside Simcoe County's service area, and must complete a cross-boundary application to use LINX Specialized Transit services.**"

That is the County stating in its own words that the two separated cities are outside the LINX PLUS+ service area. **Our `serves_municipalities` value — the 16 lower-tier members, omitting Barrie and Orillia — is corroborated verbatim. The brief's caution was right: this was never an error.**

The reason is exactly the one hypothesised: the two cities run their own. The County names them:
> "If you're already registered with a specialized transit service in your home municipality, such as: Barrie (BACTS) · Orillia (OWLS) · TTC Wheel-Trans · YRT Mobility Plus · Peel TransHelp — You are automatically eligible for equivalent specialized transit services when visiting other regions in the Greater Toronto and Hamilton Area (GTHA)."

**DEPTH-EDIT to `prog_simcoe_linx_plus` — the cross-boundary route, which our row does not carry.** "Outside the service area" is not the same as "cannot use it", and the difference matters to a Barrie or Orillia family:
> "GTHA specialized transit providers have a mutual agreement to recognize each other's eligibility determinations. There is no need to reapply or undergo a separate assessment when travelling between service areas."
> "Contact your home transit agency (e.g., BACTS, OWLS). Request that a cross-boundary application be submitted to Simcoe County LINX Specialized Transit… Please allow at least one week's notice."

Named transfer hubs, quoted: **City of Barrie** — *"Royal Victoria Hospital – 201 Georgian Dr. (Main Entrance)"*, *"Allandale GO Station – 24 Essa Rd."*; **City of Orillia** — *"West Orillia Sports Complex (Rotary Place Arena) – 100 University Ave."*, *"Georgian College – 825 Memorial Ave."*, *"Lakehead University – 500 University Ave."*; **York Region Transit** — *"Bradford GO Station – 251 Holland St. E"*.
So: a Barrie or Orillia resident reaches LINX PLUS+ **through their own agency, via a cross-boundary application, with a week's notice, meeting at a named hub** — not by applying to the County directly. That is a routing fact our row is silent on.

Other depth worth carrying, all verbatim: no-show fee **$5.00**, late-cancellation fee **$3.00**, *"A LINX Smartcard cannot be used to pay the no show/late cancellation fee"*, *"A maximum of four No Shows and/or late cancellations in one calendar month… will result in a five-day suspension of service"*, ride time *"up to 80 minutes"*, ramp capacity **600 lbs**, and the disqualifier *"LINX PLUS+ is not an attendant care service."*

##### 7b. `prog_simcoe_linx_support_person` — **the County publishes NO service area for the card. The 16-municipality list understates it.**

**Does the County publish a service area for the support-person card? No.** Full-body read of the dedicated page (row 48) today: it contains **no service-area statement, no municipality list, and no mention of Barrie or Orillia.** Timestamped negative: **no geographic restriction on the LINX Support Person Card is published as of 2026-08-20; method: full-body read of `simcoe.ca/residents/linx-transit/accessible-transit/support-persons-linx/` and of the parent accessible-transit page.**

**What it does say, verbatim:**
> "The program allows a customer's support person to travel for free on Simcoe County LINX Transit conventional or specialized services."
> "The program is open to anyone who, due to a disability, cannot travel independently on conventional or specialized transit service."

**Does the card apply on routes serving Barrie and Orillia? On the published evidence, yes.** The card covers LINX **conventional**, and LINX conventional plainly serves both cities — the County's own route index names them as endpoints:
> "Route 1 – Penetanguishene/Midland to Barrie · Route 2 – Wasaga Beach to Barrie · Route 3 – Orillia to Barrie · Route 6 – Midland to Orillia"

And Route 3's live fare table (row 51) treats them as **fare zones**: *"Zone1 | Barrie"*, *"Zone2 | Orillia"*, with named stops *"Barrie Georgian College – 110"*, *"RVH, Barrie – 106"*, *"Memorial Avenue at OPP, Orillia – 380"*.

**So the two rows are not the same shape, and copying one row's catchment onto the other was the actual error:**
- **LINX PLUS+** is genuinely limited to the 16 members — the County says so.
- **The Support Person Card** rides on conventional LINX, which stops in Barrie and Orillia, and the County publishes **no** geographic limit on the card at all. A rider using Route 3 between Orillia and Barrie with a valid card travels with a free support person across both cities.

**⚑ OPEN — the residency question, which the County does not settle.** The card's eligibility sentence is *"open to anyone who, due to a disability, cannot travel independently"* — it states a functional test and **no residency test**. But the County elsewhere calls Barrie and Orillia residents "outside Simcoe County's service area" for the specialized service. **Whether a Barrie or Orillia resident may hold a LINX Support Person Card, as opposed to merely benefiting from one on a LINX route, is not published as of 2026-08-20; method: full-body reads of rows 47, 48, 50 and 51.** That is the expected and acceptable outcome — leave it OPEN, do not resolve it by inference.

**Recommended dispositions:**
- `prog_simcoe_linx_plus` — **keep** the 16-municipality catchment; **DEPTH-EDIT** to add the cross-boundary route, the named hubs, the fee/suspension rules and the 600 lb limit.
- `prog_simcoe_linx_support_person` — **DEPTH-EDIT** the catchment. The card's benefit is not confined to the 16 members; it travels with the conventional network, which serves Barrie and Orillia. Carry the eligibility sentence as published, note that the County publishes no service-area limit for the card, and leave the applicant-residency question OPEN. Also update the contact to **1-866-893-9300 ext. 1210** / fax 705-726-9832 / transit@simcoe.ca.

---

#### 8. ⚑ THE INNISFIL FAIR TRANSIT ANSWER (S267)

**`https://online.innisfil.ca/Transit` — 200 LOADED-OK, 16,688 B, server-rendered HTML, full text read today. It is not a JS wall and it is not a PDF; the eligibility test is in the page source.**

##### Eligibility — in the source's own words
> "The purpose of this application form is to assess the eligibility of your household to receive discounts on Innisfil Transit fares. **Only Innisfil residents in households below the 'Low Income Cut-Off' established by Statistics Canada or currently receiving Ontario Works or Ontario Disability Support Program payments will be eligible.**"

**ODSP receipt is a categorical eligibility route**, parallel to the income test — the same "and/or" structure as Barrie's tax deferral (S005). This is the **only income-tested transit fare in the service area** and it carries an explicit ODSP door, which puts it on firmer in-scope footing than the four income-only recreation rows.

The full after-tax LICO table is published on the form, verbatim:
> "Family size 1 with Income after tax below $21,637 · Family size 2 … $26,336 · Family size 3 … $32,793 · Family size 4 … $40,913 · Family size 5 … $46,588 · Family size 6 … $51,668 · Family size 7+ … $56,746"
> "Family size includes you, your spouse or partner and dependents under 18 living in your home."

Proof list includes *"Statement of Ontario Disability Support benefits (if applicable)"* alongside Notice of Assessment, proof of residence, Child Tax Benefit and HST Notice.
Decision time: *"the Town will make best efforts to provide a written response to the Applicant within 5 business days."*
Privacy note worth carrying: *"Information may be disclosed to Uber for the purpose of implementing the program, if approved."*

##### Discount size — still unpublished. Do not carry 50%.
The live Town transit page (row 28) says only:
> "If the cost of Innisfil Transit is a financial barrier, you may be eligible for our Fair Transit Program. This program supports low-income residents with access to transit by **providing a discount on all rides** to eligible passengers."

And the application form itself — now fully read — **states no discount figure anywhere.** Timestamped negative: **the size of the Fair Transit discount is not published as of 2026-08-20; method: full-body reads of `innisfil.ca/resident-services/transportation-parking/transit` and the complete application at `online.innisfil.ca/Transit`.** The critic's refutation of the 2019-era "50%" figure is confirmed — it appears on neither live source. **Ship the row with the discount unquantified** and route the amount to the phone ledger (item 5). Omit rather than hedge.

**The 30-ride cap is genuinely gone**, as the critic found. Live text: *"The monthly trip-cap increased from 30 to 50 subsidized trips per month"* and *"the Town will cover up to $10 of your trip fare for up to 50 trips per month"*, under the *"distance-based pricing structure"* introduced **July 1, 2026**.

**The food-bank benefit is confirmed verbatim** on the live page:
> "Once you're enrolled in the program, you'll also get two free return trips to the Innisfil Food Bank each month."

##### ⚑ The name collision resolves into a real link — and our data carries neither side
The two programmes are indeed different (transit fare vs recreation fee subsidy, two departments). **But the Fair Transit application connects them**, verbatim:
> "**Fee Assistance in Recreation Program** — If eligible for the Fair Transit program, you will also be **automatically approved** for the Town's Fee Assistance in Recreation program where you may receive up to 25% off of a program registration fee to a maximum of $200 per year/ per participant. This assistance will only apply to Town of Innisfil programs and shinny/ skating passes."
> "Would you also like to participate in the Fee Assistance in Recreation program  Yes  No"

**A family that qualifies for Fair Transit gets F.A.I.R. without a second application — by ticking one box.** We carry `prog_innisfil_fair` and do not carry Fair Transit at all, so today we would send that family through a separate F.A.I.R. application they do not need to file. **Build S267 as a program row and add a program interaction to `prog_innisfil_fair` recording the auto-approval.** Note the scope limit in the same breath: the auto-approved F.A.I.R. *"will only apply to Town of Innisfil programs and shinny/ skating passes"*.

##### The absence side of the `low_income_transit_fare` cell — re-confirmed on live fare tables
Method for each: full fare table read in the live page body on **2026-08-20**.

| System | Complete fare table read today | Income-tested fare? | Disability provisions present |
|---|---|---|---|
| **Barrie Transit** (row 5) | Single-ride, day/monthly pass and ride-card tables in full | **None** | CNIB free (S004); Attendant Card free |
| **Orillia Transit / OWLS** (row 10) | Full fare list: $2.00 single, $10 7-day, $30 30-day, Teen free | **None** | CNIB free (S009); support person free (S008) |
| **County LINX** (row 51; no standalone fares page — row 52 is a genuine 404) | Zone matrix $2.00/$4.00 plus LINX Card tiers, per route | **None** | LINX Support Person Card free |
| **Mid-Pen Transit** (row 16) | Adult $3.25, Senior 65+ $2.75, Student $2.75, card tiers | **None** | Support person free (S024) |
| **Colltrans** (row 34) | Adult $2.25, Senior/Student $1.75, monthly $41/$31/$15 | **None** | Support person free (S042) |
| **Wasaga Beach Transit** (row 46) | One-way and monthly tables in full | **None** | CNIB free (S311); support person free with confirmed eligibility |
| **Innisfil Transit** (rows 28, 33) | Distance-based, $3.25/$6.50 flat minimums, $10 subsidy, 50 trips/mo | **YES — Fair Transit** | PSW not counted as extra passenger (S039); WAV route (S040) |

**Confirmed as instructed: "no income-tested fare" is not "no disability fare."** Six of the seven systems publish no income-tested fare and every one of them publishes a disability provision — CNIB exemptions on three, support-person free travel on all seven. The area-level absence claim was wrong only because Innisfil runs a seventh system; the Barrie/Orillia/LINX enumeration itself was accurate and remains so.

---

#### 9. Residue — verified live today, in no candidate record

Named at municipality grain, not rolled up:

1. **Wasaga Beach Transit — support person free travel** (row 46, verbatim: *"A support person can travel for free with confirmed eligibility. Complete the application form and follow the submission instructions."*). The eighth support-person provision.
2. **Midland + Penetanguishene — Community Reach Accessible Transit** and the **Transportation Linking Communities Program**, door-to-door, requiring an Online Registration Form plus a Medical Assessment Form by a healthcare professional (row 15). The specialized-transit answer for the two north towns.
3. **BWG — Sidekick Volunteer Program**, free, ages 3–13, unguaranteed (row 25). The free counterpart to S034's paid 1:1.
4. **New Tecumseth — internally issued Support Person Card** for general facility access and drop-in programs (row 41), distinct from the camp facilitator in S044.
5. **Barrie — Transit Field Trip Pass Program** (row 5), free transit passes to Barrie schools; adjacent, low priority.
6. **Collingwood — "Breaking Down Barriers" and "Children's Treatment Network"** named as agencies that can verify financial need for Affordable Recreation (row 39 PDF). A disability-agency routing path into an income-tested program.

---

## §1C. Cluster C — Providers and agencies

### VERIFIER C — Providers and Agencies (Simcoe W0P2)

Verified live 2026-08-20 (UTC stamps recorded where a negative claim is made). 50 candidates, all proposed SHIP by the finders. Methods: `curl` with a desktop Chrome UA and **body inspection on every 200** (no fake-200 accepted); a driven Chrome tab for `empowersimcoe.ca`, which Cloudflare-403s every robot fetch.

---

#### 1. Verdict summary

| Verdict | n | Items |
|---|---|---|
| **BUILD-PROVIDER** | 11 | S033, S052, S053, S062, S063, S178, S203, S223, S258, S344, S346 |
| **BUILD-PROGRAM** | 21 | S054, S056, S058, S065, S171, S172, S173, S174, S175, S179, S180, S182, S186, S187, S188, S189, S224, S230, S232, S233, S256 |
| **DEPTH-EDIT** | 4 | S196 (`loc_dso_central_east`), S197 (`loc_cnsc_central_east`), S214 (`loc_empower_simcoe`), S217 (`loc_rvh_childrens`) |
| **REJECT** | 5 | S057 (dup of S171), S059 (dup of S178), S060 (dup of S203), S061 (rationale refuted by its own quote), S181 (dup of S224, and its office list is wrong) |
| **PHONE** | 3 | S064, S215, S234 |
| **OPEN** | 4 | S055, S176, S190, S218 |
| **ALREADY-SHIPPED (no action)** | 2 | S210, S211 |

11 + 21 + 4 + 5 + 3 + 4 + 2 = **50**. **33 items moved on verification** (§7).

**Nine candidates ship with a correction attached** (S058 price, S065 waitlist + framing, S172 second host agency, S186 season, S196 TTY, S203 address, S214 address, S223 phone, S344 cost). Five ship only after a field is dropped.

---

#### 2. URL load-status, all measured 2026-08-20

| URL | Status today | Note |
|---|---|---|
| `https://breakingdownbarriers.ca/` | **200 LOADED-OK** (345,272 B) | real body |
| `https://breakingdownbarriers.ca/programs-and-services/direct-funding/` | **200 LOADED-OK** | real body |
| `https://cc.search211.ca/` · `https://communityconnection.ca/` | **200 LOADED-OK** | real bodies |
| `https://ilssimcoe.ca/` | **200 LOADED-OK** | |
| `https://www.ilssimcoe.ca/programs` | **301 → `http://ilssimcoe.ca/programs/`** | drops `www` **and drops to http** |
| `https://ilssimcoe.ca/programs/homemaking-services/` · `/personal-support-services/` · `/contact/` | **200 LOADED-OK** | |
| `https://ilssimcoe.ca/programs/assisted-living-services/` | **404** | no such page; see S055 |
| `https://www.catulpa.on.ca/programs/childrens-respite-services` · `/family-resource-services` · `/adult-protective-service-worker-program` · `/passport-program` · `/about-us` | **200 LOADED-OK** | Webflow stamp **Wed Aug 19 2026 20:18:19 GMT** (register recorded Aug 05) |
| `https://www.catulpa.on.ca/contact-us` | **404** | register did not claim it; recorded for the builder |
| Catulpa Children's Services Guide PDF (`cdn.prod.website-files.com/…MAY 26…`) | **200, `application/pdf`, 8,583,659 B** | loads; contents not re-extracted (see S176) |
| `https://e3.ca/` | **200 LOADED-OK** | |
| `https://e3.ca/childrens-services/respite-services/` · `/adult-services/respite-services/` | **200 → both redirect to `https://e3.ca/services/respite-services/`** | **one page, not two** |
| `https://www.deafaccess.ca/` · `/community-support-services/` · `/employment-services/` · `/interpreting-notetaking/` · `/contact/` | **200 LOADED-OK** | |
| `https://braininjuryservices.ca/` · `/apply-for-services/` · `/contact-us/` · `/faq/` | **200 LOADED-OK** | footer reads **© 2024** |
| `https://kerrysplace.org/` | **200 LOADED-OK** | |
| `https://kerrysplace.org/contact-kerrys-place/` | **301 → `/about-us/contact-kerrys-place/`** | |
| `https://kerrysplace.org/locations/barrie/` · `/about-us/service-regions/` | **404** | no Barrie page; see S062 |
| `https://sciontario.org/` | **301 → `https://www.sciontario.org/`** | |
| `https://www.sciontario.org/contact-us/` | **200 LOADED-OK** | |
| `http://www.allistonlions.ca/` | **200 LOADED-OK** | footer **© 2019** |
| `http://www.allistonlions.ca/category/health-welfare/` | **200 LOADED-OK** | this, not the homepage, is where the loan service lives |
| `https://cadsontario.ca/` | **200 LOADED-OK** | |
| `https://cadsontario.ca/programs/snow-valley/` | **301 → `https://cadsontario.ca/snow-valley/`** | |
| `https://www.clhmidland.on.ca/lcc/` | **301 → `https://www.clhmidland.on.ca/lcc-2`** | register recorded `/lcc/` as terminal |
| `https://www.clhmidland.on.ca/adult-services/supported-employment-program-sep` · `/youth-services/teen-camp` | **200 LOADED-OK** | |
| `https://www.scrcs.ca/` and `https://scrcs.ca/` | **TLS CONNECT FAILURE** — `Failed to connect … port 443` | measured **2026-08-20T13:09:06Z** |
| `http://www.scrcs.ca/` | **302 → `https://www.clhmidland.on.ca/scrcs/`** | **the brand domain is alive on http and forwards to CLH** — the register recorded only the https failure |
| `https://www.class.on.ca/services/fee-for-service` | **200 LOADED-OK** | |
| `https://www.ctnsy.ca/` · `/About-Us/Who-We-Serve.aspx` · `/About-Us/Locations.aspx` · `/About-Us/CTN-Family-Fund.aspx` · `/Program-Services/Equipment-Loan-Program.aspx` | **200 LOADED-OK** | site footer **© 2025** |
| `https://ysanetwork.ca/` · `/providers/` · `/contact-us/` | **200 LOADED-OK** | footer **© 2022** (template artefact — content is current) |
| `https://www.dsontario.ca/agencies/dso-central-east` | **200 LOADED-OK** | |
| `https://www.community-networks.ca/about-us/` | **301 → `/about-us-2/`** | register recorded `/about-us/` as terminal |
| `https://www.community-networks.ca/network-regions/` | **200 LOADED-OK** | |
| `https://karis.org/find-services/community/` | **200 → `/find-services/community`** | |
| `https://www.communitylegalclinic.ca/about-us/` | **301 → `/about-us/about-the-clinic/`** | © 2026 |
| `https://www.communitylegalclinic.ca/about-us/office-locations/` | **200 LOADED-OK** | |
| `https://www.kinark.on.ca/` · `/contact-us/` | **200 LOADED-OK** | |
| `https://www.kinark.on.ca/locations/` · `/about-us/locations/` | **404** | Barrie address still unpublished |
| `https://www.rvh.on.ca/areas-of-care/paediatrics/children-development-services/` | **200 LOADED-OK** | |
| `https://www.rvh.on.ca/areas-of-care/rehabilitation/rehabilitation-day-program/` | **301 → `/areas-of-care/rehabilitation-day-program/`, 200** | see S218 |
| `https://www.osmh.on.ca/` | **200 LOADED-OK** | |
| `https://www.osmh.on.ca/programs-services/childrens-therapy-services/` | **404** | see S223 |
| `https://www.osmh.on.ca/programs-services/rehab/` | **301 → `/rehabilitation/`, 200** | adult-only content |
| `https://simcoe.ca/residents/children-services/early-intervention/contacts/` | **200 LOADED-OK** | |
| `https://www.waypointcentre.ca/services/community-consultation-service-dual-diagnosis` | **200 LOADED-OK** | |
| `https://www.enaahtig.ca/locations` | **200 LOADED-OK** | |
| `https://copedogs.org/` and `/programs/apply-for-a-dog/` | **301 → `www.copedogs.org`, 200 LOADED-OK** | page stamp **2026-07-18T11:27:25-04:00** |
| `https://cfmws.ca/borden/borden-family-resource-centre` | **200 LOADED-OK** | |
| `https://www.nsmhealthline.ca/displayService.aspx?id=204476` | **200 LOADED-OK** | "last completely updated on **May 15, 2026**" |
| `https://www.nsmhealthline.ca/displayService.aspx?id=206467` | **200 LOADED-OK** | "last completely updated on **June 2, 2026**" |
| `https://www.mackenziehealth.ca/en/services/autism-services.aspx` | **404** | guessed path; see S190 |
| `https://www.empowersimcoe.ca/` · `/family-services/` · `/purchased-services/` · `/community-support/` | **403 to curl** (Cloudflare "Just a moment…", 5,688–5,757 B) → **200 LOADED-OK in a driven Chrome tab** | a blocked fetch, not a dead site |
| `https://supportyourway.ca` | **TLS HANDSHAKE FAILURE** | see §3 |
| `http://supportyourway.ca` | **302 → `https://www.respiteservices.com/` → 301 → `/index.html` → 200** | see §3 |

---

#### 3. ⚑ THE EMPOWER SIMCOE STALE-ROUTE CORRECTION — build-ready

**Row affected:** `loc_empower_simcoe` (and the new S230 Family Relief row). **Class:** live page routing families to a dead destination.

##### (a) The routing sentences on Empower Simcoe's live page

Source: `https://www.empowersimcoe.ca/family-services/`, read in a driven Chrome tab **2026-08-20** (curl gets a Cloudflare 403, not a page). Two occurrences, both verbatim:

> "The program's three main components—Family Relief funding, **supportyourway.ca**, and Residential Respite—strive to create greater opportunities for all family members to live actively and participate in community activities while giving parents and guardians time for themselves."

> "How to Access Services: … **Respite Information and Options: Visit supportyourway.ca to connect with a screened respite provider (Community Helper for Active Participation).**"

The second is the operative one: it is an instruction in a numbered how-to-access list, sitting directly beside three live routes (the children's online application, DSO at 1‑855‑277‑2121, and the Respite Coordinator at 705‑726‑9082 ext. 2259).

##### (b) My own measurement of the destination, 2026-08-20T12:57:33Z

```
https://supportyourway.ca
  → LibreSSL/3.3.6: error:1404B438:SSL routines:ST_CONNECT:tlsv1 alert internal error
  → curl: (35)   [TLS handshake fails; host resolves to 74.208.236.157 / 2607:f1c0:100f:f000::200]

http://supportyourway.ca
  → HTTP/1.1 302 Found      Location: https://www.respiteservices.com/
  → HTTP/2   301            location: https://www.respiteservices.com/index.html
  → HTTP/2   200            last-modified: Wed, 25 Jun 2025 14:14:31 GMT
```

A family that types the address as published (`supportyourway.ca`, which every modern browser tries over https first) gets a TLS error page. A family that reaches it over plain http lands on a closure notice.

##### (c) What the destination says, verbatim, today

> "Thank you for your involvement with RespiteServices.com / SupportYourWay.ca … Unfortunately, effective April 1, 2025, this site no longer operational. The Geneva Centre in Toronto, which has hosted the site since its launch, has made the difficult decision to end their role as owner and host of this site. Please contact your local host agency for further information regarding supports in your community."

##### (d) The correct current route — and a correction to the finder's version

The brief's premise was "Catulpa is the correct current route." **That is half right.** The dead site's own successor list names **two** Simcoe host agencies, not one:

> "Community **Simcoe** — Host Agency **Empower Simcoe · Catulpa Community Support Services** — Contact: **Empower Simcoe - Family Relief Program `familyreliefadmin@empowersimcoe.ca`** · **Catulpa Community Support Services `catulparespite@catulpa.on.ca`**"

Catulpa's own words, `https://www.catulpa.on.ca/programs/childrens-respite-services`, republished **Wed Aug 19 2026 20:18:19 GMT**, read today:

> "As of April 1st, 2025, this site will no longer be operational. The Geneva Centre for Autism, which has hosted the site since its launch, has made the difficult decision to conclude its role in maintaining this service … If you are currently using this service through Catulpa, please reach out directly to the appropriate contact listed below … **Children's Services** Whitney Moore, Children's Services Intake, Respite and Program Assistant `wmoore@catulpa.on.ca` | (705) 733‑3227 Ext. 2335 · **Adult Services** Angie Bridekirk, Direct Support Facilitator in Adult Services `abridekirk@catulpa.on.ca` | (705) 733‑3227 Ext. 2235"

Note the two closure notices are **differently worded** — Catulpa paraphrases ("conclude its role in maintaining this service", "efforts are underway to identify an alternative solution") where respiteservices.com says "end their role as owner and host" and "alternative solutions are being explored". Quote whichever you cite to its own source; do not blend them.

##### (e) Build spec

1. **Do not store `supportyourway.ca` as a URL on any row.** If it is already stored anywhere, remove it.
2. On `loc_empower_simcoe` and the S230 Family Relief row, record the fact plainly: *Empower Simcoe's Family Services page still tells families to "Visit supportyourway.ca"; that site stopped operating 1 April 2025 and now redirects to a closure notice. Verified 2026-08-20.*
3. **Give both live routes**, because the closure notice itself names both: Empower Simcoe Family Relief — `familyreliefadmin@empowersimcoe.ca`, 705‑726‑9082 ext. 2259 (Residential Respite / Respite Coordinator); Catulpa — `catulparespite@catulpa.on.ca`, children's Whitney Moore (705) 733‑3227 ext. 2335, adults Angie Bridekirk (705) 733‑3227 ext. 2235.
4. **Do not claim a province-wide replacement exists.** Catulpa's published position is that one is being sought, not that one is in place.
5. Honest phrasing for a family: *"The respite-provider matching website Empower Simcoe's page points you to has been shut down since April 2025. Two Simcoe agencies took over that function — Empower Simcoe and Catulpa — and both publish a direct human contact. Call or email one of them rather than the website."*

---

#### 4. ⚑ THE REGIONAL-BODY CATCHMENT PROBE

All ten carried rows omit Barrie and Orillia from `serves_municipalities` (each carries some subset of the 16 lower-tier members). All ten sources read live 2026-08-20.

| Body | Row id | What we carry | The body's own published words today | Barrie? | Orillia? | Verdict |
|---|---|---|---|---|---|---|
| Karis Disability Services | `loc_karis` | 16 Simcoe members, no Barrie/Orillia | `karis.org/find-services/community` — Central District: "**Toronto, Simcoe & York**" (Woodbridge office, 416‑630‑3646, cdo@karis.org). North District: "Algoma & Sudbury, Nipissing, Almaguin, Muskoka, **& Orillia**" (North Bay office, 705‑789‑1725, ndo@karis.org) | ✅ inclusive ("Simcoe", no carve-out) | ✅ **named explicitly** | **SETTLED-ADD** — ⚠ but Orillia is in Karis's **North** district, a different office and phone from the rest of Simcoe. An Orillia family routed to the Central number is routed wrong. |
| DSO Central East | `loc_dso_central_east` | 16 members, no Barrie/Orillia | `dsontario.ca/agencies/dso-central-east` — "**We serve** Port Severn · York · Kawartha Lakes · **Simcoe** · Peterborough · Northumberland · Haliburton · Durham" | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** (inclusive; neither city named, neither excluded) |
| Children's Treatment Network of Simcoe York | `loc_ctn_simcoe_york` | 16 members, no Barrie/Orillia | `ctnsy.ca/About-Us/Locations.aspx` — "**Barrie Site – The Common Roof, 165 Ferris Lane, Barrie**" and "**Orillia Site – The Common Roof, 169 Front Street South, Orillia**" (2 of 10 sites). Catchment (CTN's own text on ysanetwork.ca/providers): "primarily in York Region and Simcoe County, as well as Central and West Toronto, Dufferin, Halton, Peel, Waterloo and Wellington" | ✅ **explicit site** | ✅ **explicit site** | **SETTLED-ADD** — and CTN's own catchment is **wider** than we carry (adds Toronto, Dufferin, Halton, Peel, Waterloo, Wellington) |
| York Simcoe Autism Network | `loc_ysan` | 16 members, no Barrie/Orillia; **phone field empty** | `ysanetwork.ca/contact-us/` — "Services through YSAN are available to families in **York Region and Simcoe County** who have a child with a diagnosis of Autism Spectrum Disorder (ASD) and are registered in the Ontario Autism Program (OAP)." | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** — see the refresh-flag resolution below |
| Catulpa (Simcoe Passport agency) | `loc_catulpa_passport` | 16 members, no Barrie/Orillia | `catulpa.on.ca/programs/passport-program` — "Passport Program support through Catulpa … is available to **Simcoe County adults (18 years of age and older)** who have been successfully referred through Developmental Services Ontario (DSO), Central East Region." APSW page: "**Offices are located in Midland, Collingwood, Orillia, Barrie, and Alliston/Bradford**" | ✅ **office named** | ✅ **office + service area** | **SETTLED-ADD** — ⚠ Catulpa's *respite* and *Family Resource* service areas are narrower and name Orillia but **not** Barrie (see S171/S173); scope the **Passport** row county-wide, not the respite rows |
| Empower Simcoe | `loc_empower_simcoe` | 16 members, no Barrie/Orillia | `/community-support/` — "Empower Simcoe has 2 day service sites, **40 Fraser Court in Barrie** and **35 West Street in Orillia**". `/family-services/` — Family Support Program "**Geographic Area: Barrie, Bradford, Innisfil, Angus, and Base Borden**"; Family Home Program children "**reside in Simcoe County**" | ✅ **named ×2** | ✅ **day site named** | **SETTLED-ADD** — ⚠ **program-level narrowness**: Family Support is 5 places only and Family Relief is a metes-and-bounds box (§6). Widening the org row must not imply county-wide access to those programs. |
| Community Legal Clinic — Simcoe/Haliburton/Kawartha Lakes | `loc_simcoe_legal_clinic` | 16 members, no Barrie/Orillia | `communitylegalclinic.ca/about-us/about-the-clinic/` — "The Clinic has been proud to serve **the counties of Simcoe and Haliburton and the City of Kawartha Lakes** for over 43 years." Office Locations: "**Main Office: 71 Colborne St. E., Orillia, ON L3V 6J6**" · "**BARRIE – Every Monday → Drop-in from 2pm to 4 pm, 80 Bradford Street, Suite WW18**" | ✅ **explicit, with drop-in hours** | ✅ **the main office is in Orillia** | **SETTLED-ADD** — the strongest of the ten. Omitting Orillia excluded the city the clinic is headquartered in. |
| Networks of Specialized Care — Central East | `loc_cnsc_central_east` | 16 members, no Barrie/Orillia | `community-networks.ca/network-regions/` — "**Central East Region covers the districts of Durham, Haliburton, Kawartha and Pine Ridge, Northumberland, Peterborough, Simcoe and York.** Accountability Agency: CLH Developmental Support Services" | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** (inclusive) — ⚠ no dated content anywhere on the site; newest artefact is "Annual Report 2020-21" |
| Kinark Child and Family Services | `loc_kinark_central_east` | 16 members, no Barrie/Orillia | `kinark.on.ca/contact-us/` — "Kinark's Crisis Services across **Durham, Northumberland and Simcoe County**"; "**Simcoe County Child and Youth Crisis Services at 1‑844‑417‑1945** (Monday to Friday 9 a.m. – 9 p.m., Saturday and Sunday 9 a.m. – 5 p.m.)"; also a "**Simcoe/Muskoka Supervised Access**" service | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** (inclusive) — Barrie street address still unpublished (`/locations/` 404 as of 2026-08-20); the row's existing flag stands |
| RVH Children's Development Services | `loc_rvh_childrens` | 16 members, no Barrie/Orillia | RVH is **in Barrie**. `/children-development-services/` lists satellites incl. "**Orillia — The Orillia Common Roof, 169 Front St. S., Orillia**", Midland (One Roof, 230 Aberdeen Blvd) and Innisfil (Rizzardo Health & Wellness Centre) | ✅ (the hospital's own city) | ✅ **satellite named** | **SETTLED-ADD** |

**Tally: 10 of 10 SETTLED-ADD. 0 OPEN. 0 NARROWER-THAN-CARRIED at the organisation level.** Six settle on explicitly named Barrie/Orillia sites or offices; four settle on inclusive "Simcoe / Simcoe County" language with no separated-city carve-out. Two carry a routing caveat (Karis's Orillia→North district; Empower's sub-county programs) and one body's catchment turns out **wider** than we carry (CTN).

**Grain note, applied throughout.** As a municipal corporation the County of Simcoe excludes Barrie and Orillia, so "the County of Simcoe" read strictly would *not* settle them. None of these ten uses that strict formulation about its own service area — nine say "Simcoe" or "Simcoe County" in the ordinary census-division sense, and the tenth (the legal clinic) says "the counties of Simcoe and Haliburton" while operating out of Orillia, which settles the question by conduct. The one place the strict corporate phrase does appear is YSAN's provider blurb for Catulpa ("The County of Simcoe, York Region, Durham Region…"), immediately followed by Catulpa's office list naming Barrie and Orillia — so even there the strict reading is contradicted in the next sentence.

##### ⚠ `loc_ysan` refresh flag — RESOLVED, and it is a DEPTH-EDIT

The flag was "no published contact and a © 2022 footer; check whether YSAN is still operating at all." Both halves resolve:

- **It publishes a contact.** `ysanetwork.ca/contact-us/`, read 2026-08-20: *"Looking to register for a program? Contact the intake team through email at **OAPintake@ctnsy.ca**, call us at **1‑866‑377‑0286 ext. 200**, or Fill out the form."* Media: `communications@kinark.on.ca`. **Our `loc_ysan.phone` is empty — fill it.**
- **It is operating.** The providers page carries current agency descriptions and its own OAP service lines; the © 2022 in the footer is a theme string, not a content date.
- One clause worth carrying verbatim, because it prevents a wasted call: *"Please note that the network connects families to services through our providers and **does not deliver services directly**."*

---

#### 5. Catulpa / Empower respite split — both sides verbatim

A Simcoe family needs to know which agency is theirs. Neither agency states the other's boundary, so the two must be carried side by side.

**Empower Simcoe — Family Relief Program** (`/family-services/`, driven Chrome, 2026-08-20):
> "CRITERIA FOR SERVICE: Children (under 18 years old) diagnosed with an Intellectual Disability and Adults who are deemed eligible and referred through Developmental Services Ontario and are living at home with their parent/guardian.
> **Geographic Area: The area bounded by Elmvale with Horseshoe Valley Road to the north, 9th line of Oro to the east, Simcoe County boundary to the south, Highway 27 up to Thornton and Base Borden from Highway 27 to 90 on the west.**"

**Catulpa — Children's Respite Services** (`/programs/childrens-respite-services`, 2026-08-20):
> "Catulpa Community Support Services' Children's Respite Services are available to **families residing in Orillia, Midland, Collingwood, Alliston, and surrounding areas** who have a school-age child (up to 18 years of age) with a confirmed diagnosis of a developmental disability (IQ below 70)."

Read together: Empower holds a metes-and-bounds box centred on **Barrie–Innisfil–Base Borden**; Catulpa holds the four outlying towns — **Orillia, Midland, Collingwood, Alliston** — "and surrounding areas". They are complementary, not overlapping, and **neither one covers the whole county**. Honest phrasing: *"Which agency handles your child's respite depends on where you live. Empower Simcoe covers the Barrie–Innisfil–Base Borden area, described by a boundary line rather than by municipality. Catulpa covers Orillia, Midland, Collingwood and Alliston and their surrounding areas. If you are near the edge, call either one and ask — they will tell you which is yours."* Do not paraphrase Empower's boundary into a municipality list; it does not map cleanly onto one.

---

#### 6. Candidate-by-candidate

##### S033. Breaking Down Barriers — Independent Living Resource Centre (Collingwood) — **BUILD-PROVIDER**
1. **Entity** — Two legs. Own site + published **Charitable Registration # 11881 7246 RR 0001** in the footer of every page. Accredited member of Independent Living Canada.
2. **URLs** — `breakingdownbarriers.ca/` **200 LOADED-OK**, 345,272 B real body; `/programs-and-services/direct-funding/` **200 LOADED-OK**.
3. **Catchment**, verbatim, homepage 2026-08-20: > "Located in Collingwood, ON, we are an accredited member of Independent Living Canada and provide a wide range of independent living skills programs, peer support activities, services and supports, resources and referrals **across Simcoe, Grey and Bruce Counties**." Grain: tri-county, stated by the agency itself. Covers Collingwood, Wasaga Beach and Clearview, which returned almost nothing elsewhere in the sweep.
4. **Eligibility**, verbatim: > "Breaking Down Barriers is a registered charity and **inclusive agency serving individuals with visible and invisible disabilities. These diverse disabilities include physical, sensory, emotional and intellectual.**" Disability-gated in the agency's own words. ✅
5. **Contact** — 234 Ste. Marie St., Collingwood ON L9Y 3K5 · (705) 445‑1543 ext 301 · fax (705) 445‑1656 · toll free 1‑800‑843‑6943. Verified in the site footer today.
6. **Current operation** — Strong and dated: **"2026-2031 Strategic Plan"**, **"2025-2026 Annual General Report"**, and a live calendar with three events **this week** (Aug 25 "Sleep Well: Tips for Better Rest", Aug 26 "Connecting With Seniors", Aug 28 "The Social Circle: Summer Trivia Games"). ✅

⚠ **The finder's rationale does not survive its own quote.** S033's rationale calls BDB "the local delivery agent for Ontario's Direct Funding self-managed attendant services." BDB's own words say otherwise — see S061. Ship the provider; do **not** ship that sentence.

Honest phrasing: *"Breaking Down Barriers in Collingwood is the independent-living centre for South Georgian Bay. It runs peer support, independent-living skills and a disability resource guide across Simcoe, Grey and Bruce, and it will sit with you and help you fill in a Direct Funding application — though the funding itself is decided provincially, not by them."*

##### S052. Community Connection (211 Central East Ontario) — **BUILD-PROVIDER**
1. **Entity** — `communityconnection.ca` and `cc.search211.ca` both **200 LOADED-OK** with real bodies today; the operator of 211 for Central East Ontario.
2. **URLs** — both above LOADED-OK. Register's claim that `simcoecounty.cioc.ca` is a relaunch stub was not independently re-tested today; not load-bearing.
3. **Catchment** — Central East Ontario, Simcoe among the areas its records serve. Grain: this is a **directory operator**, so "catchment" means "the geography its index covers", not a service boundary.
4. **Eligibility** — **NO ELIGIBILITY PROSE, and that is correct for this class.** 211 is an information-and-referral body, not a disability program; the project already carries the equivalent body in five of six other areas. I am recording the exception explicitly rather than letting it pass silently: *this row ships as a routing surface under the same class rule as the other carried 211 bodies, not as a disability program.* It must never be rendered as though it had a disability gate.
5. **Contact** — 199 Campbell Street, Collingwood ON L9Y 4J9 · 705‑444‑0040 · **2‑1‑1** (call or text, 24/7) · alternate **1‑877‑330‑3213** for prepaid/VoIP lines that cannot dial three digits.
6. **Current operation** — "Copyright © 2026 Community Connection" in the live footer. ✅

Honest phrasing: *"Dialling 2‑1‑1 reaches Community Connection, the local 211 operator, any hour of the day. If your phone can't dial three digits, use 1‑877‑330‑3213."*

##### S053. Independent Living Services Simcoe County (ILS) — organisation — **BUILD-PROVIDER**
1. **Entity** — `ilssimcoe.ca` **200 LOADED-OK**; **CARF-accredited** (its own "CARF Accreditation" page); publishes a Service Accountability Agreement, Strategic Plan 2024‑2027 and Annual Reports.
2. **URLs** — root **200**; note `https://www.ilssimcoe.ca/programs` **301s to `http://ilssimcoe.ca/programs/`** — record the canonical `https://ilssimcoe.ca/programs/`.
3. **Catchment** — "Simcoe County" (org level). Its own contact page lists **seven** locations: Central Office 15 Cedar Pointe Dr Unit 10 Barrie; 20 Bell Farm Rd Unit 10 Barrie; 64 Cedar Pointe Dr Units 1412 and 1413 Barrie; 199 Campbell St Collingwood; 727 William St Unit 7 Midland; **125 Fittons Rd Orillia**.
4. **Eligibility**, verbatim, `/programs/`: > "We are here to support the independence of **adults with permanent physical disabilities** and seniors…" ✅ disability-gated in its own words.
5. **Contact** — Tel **705‑737‑3263** · **TTY 705‑737‑3242** · Fax 705‑737‑1874 · Toll-free 1‑800‑465‑1133. The **TTY number is new** — the register did not carry it.
6. **Current operation** — wp-json `modified` stamps: homepage **2025‑07‑14**, Team & Board **2026‑08‑12**, Contact **2025‑08‑12**. ✅

⚠ **The intake number 705‑817‑8300 that all four ILS records route through is not published anywhere on ilssimcoe.ca** (method: full-text search of `/programs/`, `/contact/`, `/programs/homemaking-services/`, `/programs/personal-support-services/`, 2026-08-20). It comes only from the cc.search211.ca records. Carry 705‑737‑3263 as the verified number and 705‑817‑8300 as directory-sourced, or confirm by phone.

##### S054. ILS Simcoe County — Homemaking Program — **BUILD-PROGRAM**
1–2. `https://ilssimcoe.ca/programs/homemaking-services/` **200 LOADED-OK**.
3. **Catchment**, verbatim: > "**This program is available in Barrie & area only at this time.**" ⚠ **Grain matters here in the opposite direction from the rest of the sweep: Barrie is a separated city, so this program does *not* serve the County's 16 member municipalities.** A Midland or Alliston family must not be routed to it.
4. **Eligibility**, verbatim: > "To be eligible for homemaking services you must meet the following requirements: **Be an adult with a physical disability or a senior 55 years or older** · Be able to direct your own care · Have a safe home environment · **Live within the Barrie and Area region** · Be able to provide the cleaning equipment and products required"
   **Plus an exclusion the register missed**: > "**Homemaking services are not available to individuals already receiving government-funded support services that include a homemaking service.**"
   Dose, verbatim: > "If eligible, you will receive a **minimum one-hour visit up to a maximum of four hours per month**. We are available to schedule homemaking services **Monday through Friday from 8:00 a.m. to 5:00 p.m.**"
5. **Contact** — as S053.
6. **Current operation** — wp-json `modified` **2025‑07‑09**. ✅

✔ **Cost confirmed from ILS's own words**, which the register had only from the 211 record: > "**The ILS homemaking service is a fee-for-service program that is subsidized by Ontario Health with a subsidized rate based on your income.**"

Honest phrasing: *"ILS's homemaking help — light housekeeping, laundry, meals, shopping — is Barrie-and-area only, up to four hours a month, and you pay a rate scaled to your income. If you already get government-funded homemaking through another program, you're not eligible for this one."*

##### S055. ILS Simcoe County — Assisted Living for Adults with Disabilities — **OPEN**
**What would settle it:** ILS publishing an Assisted Living page, or a phone confirmation of the program and its eligibility.

1. **Entity** — the org is verified (S053).
2. **URLs** — `https://ilssimcoe.ca/programs/assisted-living-services/` **404 as of 2026-08-20**. "Assisted Living Services" appears in the site navigation on every page but **has no page behind it**; it is absent from the site's own `wp-json/wp/v2/pages` index (method: enumerated all 41 pages, 2026-08-20). The only source is `cc.search211.ca/record/97656727/`.
3. **Catchment** — "Barrie | Collingwood | Midland | Orillia" — **directory-only**.
4. **Eligibility** — the 16+/permanent-physical-disability list is **directory-only**, and it is **word-for-word identical to the S056 Personal Support list** in the same directory, which is itself a signal that the two records were cloned. ILS's own Personal Support page says: > "We will assess your needs and offer **either assisted living support or personal support** depending on your needs" — i.e. ILS treats assisted living as an outcome of one assessment, not a separately-gated program.
5–6. **Contact** verified; **currency fails** — a 211 record is not currency evidence, and there is no operator page to date.

**Do not ship a separate Assisted Living row.** Carry the S056 Personal Support row and record ILS's own sentence that the assessment may lead to assisted-living support. Shipping two rows with identical eligibility would tell a family there are two doors when ILS says there is one.

##### S056. ILS Simcoe County — Personal Support Services — **BUILD-PROGRAM**
1–2. `https://ilssimcoe.ca/programs/personal-support-services/` **200 LOADED-OK**.
3. **Catchment** — not restated on the page; the org's seven locations (S053) span Barrie, Collingwood, Midland and Orillia.
4. **Eligibility**, verbatim and **richer than the register's directory version — nine clauses, not five**:
   > "To be eligible for Personal Support Services you must meet the following requirements: **Be 16 years of age or older. Be insured under the Health Insurance Act of Ontario. Have a permanent physical disability. Require assistance with activities of daily living, such as bathing, dressing, toileting and transferring. Be able to direct your own care. Be able to live safely unattended and manage their own affairs to living independently. Have your medical needs met by an existing community health networks. The home has the physical features necessary to enable services to be provided safely.**"
   **Two exclusions the register did not carry, both decisive for a family:**
   > "We offer care in your home, workplace or adult education facility. **We do not provide support in long-term care, hospitals or other care settings.**"
   > "**If you are receiving insurance benefits for Attendant Care Services that meet your assessed care needs you will not be eligible for ILS personal support services.**"
   Hours, verbatim: > "We will pre-schedule services from **6:00 a.m. – 12:00 a.m. Monday to Sunday**, depending on your needs."
5. **Contact** — as S053.
6. **Current operation** — wp-json `modified` **2025‑06‑17**. ✅
   ⚠ **Cost is not published on ILS's own page.** The "None" in the register is directory-only. Do not state a price; say the cost is not published and give the number.

Honest phrasing: *"ILS can send a personal support worker to your home, workplace or school, any day, between 6 a.m. and midnight — but only if you have a permanent physical disability, can direct your own care, and can be safely alone between visits. If a car-accident or workplace insurer already pays for your attendant care, ILS can't. They don't post a price; ask when you call."*

##### S057. Catulpa Community Support Services — Children's Respite Services — **REJECT (duplicate of S171)**
Same program, same agency, same eligibility sentence. S057 sources it from `cc.search211.ca/record/97665872/` (Last Updated May 27, 2026 — a registry, not currency); **S171 sources the identical prose from Catulpa's own page**, republished **2026-08-19**, which I read verbatim today. Ship S171 and drop S057. Nothing is lost: every field in S057 is present and better-sourced in S171.

##### S058. E3 Community Services — Respite Care — **BUILD-PROGRAM, price corrected 3×**
1. **Entity** — `e3.ca` **200 LOADED-OK**, 446,509 B real body. Collingwood-based.
2. **URLs** — both register-implied paths (`/childrens-services/respite-services/` and `/adult-services/respite-services/`) **redirect to a single page, `https://e3.ca/services/respite-services/`, 200 LOADED-OK.** There is one respite page, not two.
3. **Catchment**, verbatim: > "**The location is in Collingwood, Ontario and is fully accessible.**" That is the only geography E3 publishes on the page. The register's "Clearview | Collingwood | Wasaga Beach" is directory-derived.
4. **Eligibility** — ⚠ **the brief's suspicion is confirmed and then some. E3 publishes no disability gate and no age split.** Verbatim, in full: > "**Eligibility is determined through an application process.**" And the route: > "**Register via Developmental Services Ontario to start.**"
   Under "no quoted gate = not a ship" this would fail — **except that the route itself is the gate**: DSO's statutory function is adults 18+ with a developmental disability, and we carry that gate on `loc_dso_central_east`. So the row ships **with the gate stated as the DSO gate, in DSO's words, not E3's**, and with the register's children's/adult age split **removed** — E3's own page does not publish one, and the 211 record's version ("must be under 18 years of age for children's respite and over 18 for adult respite") is a bare age statement with no disability content.
5. **Contact** — (705) 445‑6351; 100 Pretty River Pkwy N, Collingwood ON L9Y 4X2. Register's ext. 328 is directory-only.
6. **Current operation** — live site with a current "We're Hiring" banner and a working fee-for-service cart. ✅

🔴 **The single most consequential correction in this batch.**
> Register (from cc.search211.ca, Last Updated **January 9, 2026**): *"Fees are **$50** per day and **$50** per overnight stay."*
> E3's own page, read **2026-08-20**: *"Families can arrange respite care for a fee of **$150 per day or $150 per overnight stay**."*

**Three times the price.** Shipping the directory figure would have quoted a family $50 for a service E3 charges $150 for — a $100-a-night error on the exact number a caregiver budgets against. Use $150/$150, sourced to E3.

Honest phrasing: *"E3 in Collingwood runs paid respite — $150 for a day, $150 for an overnight, at a fully accessible Collingwood site. You register through Developmental Services Ontario rather than with E3 directly."*

##### S059. Deaf Access Simcoe Muskoka (211 org record) — **REJECT (duplicate of S178)**
Same organisation. S059 rests on two `cc.search211.ca` records (Last Updated November 19, 2025 — the oldest registry stamp in this batch); S178 rests on Deaf Access's own pages, all **200 LOADED-OK** today. Ship S178 and fold S059's two useful extras into it: the all-ages framing (*"Supporting individuals of all ages with all degrees of hearing loss or other barriers to using spoken communication"* — broader than S178's "teens and adults") and the toll-free **1‑844‑728‑3511**, which is not in the site footer. Flag both as directory-sourced.

##### S060. Brain Injury Services Muskoka Simcoe (211 record) — **REJECT (duplicate of S203)**
Same organisation, found twice. S203 is the better-sourced record. See S203.

##### S061. Breaking Down Barriers — Direct Funding / Self-Managed Attendant Services — **REJECT as a program row → DEPTH-EDIT on `prog_direct_funding`**
This is the measured drift the brief warned about, appearing exactly where it was predicted.

**BDB's own words, `/programs-and-services/direct-funding/`, read verbatim 2026-08-20:**
> "This innovative government program enables adults with physical disabilities to become employers of their own attendants, assisting with routine activities of living such as dressing, grooming and bathing. **BDB supports the Direct Funding Program for Simcoe, Grey and Bruce Counties. We work with individuals through the qualifying process** and help them manage their care and elevate their independence under the program. **Learn more about the Direct Funding Program by visiting their website here.**"

Three things in that paragraph refute the finder's framing. BDB says **"supports"**, not administers or delivers. It says it works with people **"through the qualifying process"** — i.e. it helps with the application, and someone else qualifies them. And it **links out to the program's own website** for the program itself, which an administering agency would not do.

**Against the register:**
> S033 rationale said: *"the **local delivery agent** for Ontario's Direct Funding self-managed attendant services across Simcoe, Grey and Bruce."*
> S061 rationale said: *"The **LOCAL DELIVERY** / application-support agent for the provincial Direct Funding program."*
> The source says: *"BDB **supports** the Direct Funding Program … We work with individuals **through the qualifying process**."*

The "delivery agent" half is unsupported. `prog_direct_funding` is administered by CILT with a province-wide waitlist, and nothing on BDB's page contradicts that.

**Build spec:** do not create a Simcoe Direct Funding program row. Add to `prog_direct_funding` a local **application-support** contact — Breaking Down Barriers, 234 Ste. Marie St. Collingwood, (705) 445‑1543 ext 301, serving Simcoe, Grey and Bruce — phrased as *helps you apply and helps you manage the funding once you have it*, never as *delivers* or *administers*. The 16+/permanent-physical-disability eligibility in the register is the **provincial** program's gate, from the 211 record; it belongs to CILT's row, not to BDB.

Honest phrasing: *"Direct Funding lets you hire and manage your own attendants. It's a provincial program run by CILT with a waitlist, and applying is the hard part — Breaking Down Barriers in Collingwood will help you through the application and, once you're in, help you manage it."*

##### S062. Kerry's Place Autism Services — Simcoe County — **BUILD-PROVIDER, catchment and contact corrected**
1. **Entity** — `kerrysplace.org` **200 LOADED-OK**. Province-wide autism agency.
2. **URLs** — root 200. `/contact-kerrys-place/` **301 → `/about-us/contact-kerrys-place/`, 200**. **`/locations/barrie/` and `/about-us/service-regions/` both 404 as of 2026-08-20.**
3. **Catchment**, verbatim from Kerry's own Regional Directory: > "**Central Region consists of seven different geographical areas including, Dufferin, Halton, Peel, Simcoe County, Waterloo, Wellington, and York Region.** 17345 Leslie Street, Suite 200, Newmarket, ON L3Y 0A4 · Toll Free: 1‑833‑77‑KERRY (1‑833‑775‑3779) · **(905) 713‑6808**"
4. **Eligibility** — the site's own service framing is autism-gated throughout ("Autism Services through the Ontario Autism Program", "Services and Supports for Autistic Adults"). The register's crisp gate — *"Children, youth, adults, diagnosed Autism Spectrum Disorder and their families"* — is from the 211 record; flag as directory-sourced.
5. **Contact** — ⚠ **three corrections.** (a) **Kerry's Place does not publish a Barrie office on its own site.** "Barrie" returns zero hits on the homepage, the About page and the Regional Directory as of 2026-08-20. The Central Region address it publishes is **Newmarket**. The register's "80 Bradford St Unit 119, Barrie" is 211-only. (b) The Central Region direct number is **(905) 713‑6808**. (c) The County of Simcoe's own Early Intervention contacts page publishes, today, *"Autism Consultation — Kerry's Place Autism Services — **705‑713‑6808 ext. 350**"*. **905 and 705 with identical seven digits** — one of the two is a transposition. Do not pick one; carry **1‑833‑775‑3779** (published in both places) and flag the local number as unresolved.
6. **Current operation** — CTN's live events panel lists *"Kerry's Place — First Steps: A New Diagnosis of Autism — Online, **August 25, 2026**"*. ✅ dated, third-party, this week.

Honest phrasing: *"Kerry's Place covers Simcoe as part of its Central Region, which is run out of Newmarket. Call 1‑833‑775‑3779 to get connected with an autism consultant. It may have a Barrie office — that's listed in directories but not on their own site — so ask where you'd be seen."*

##### S063. Spinal Cord Injury Ontario — Barrie Regional Office — **BUILD-PROVIDER**
1. **Entity** — `sciontario.org` **301 → `www.sciontario.org`, 200 LOADED-OK** (938,840 B).
2. **URLs** — `/contact-us/` **200 LOADED-OK**; `/regional-offices/` **404**.
3. **Catchment**, verbatim: > "Regional Offices — Region: **Barrie** · Hamilton & Region · Kingston · London · Mississauga Halton · Ottawa · Peel Dufferin · Peterborough · Sault Ste. Marie · Sudbury · Thunder Bay · Toronto · Waterloo · York Region"; and > "**We serve all of Ontario.** If you are unsure which region you fall under and would like to tap into our services, please contact referrals@sciontario.org or complete this online form." **Barrie is a named region on SCI Ontario's own site.** ✅
4. **Eligibility** — ⚠ the useful clause is that eligibility is **broader than the name**: the register's quote *"People who have a physical disability that affects their mobility and their families"* is directory-sourced. Carry it flagged; the point that you need not have a spinal cord injury is worth having, but attribute it.
5. **Contact** — Provincial Office 520 Sutherland Drive, Toronto ON M4G 3V9 · 416‑422‑5644 · **1‑877‑422‑1112** · info@sciontario.org · referrals@sciontario.org · **Services en français: 1‑877‑422‑1112, appuyer sur 1**. The Barrie street address (80 Bradford St Suite 202) is 211-only.
6. **Current operation** — live site, working referral form and regional selector. ✅

Honest phrasing: *"Spinal Cord Injury Ontario has a Barrie region and serves all of Ontario. You don't necessarily need a spinal cord injury — their support reaches people whose physical disability affects mobility. Call 1‑877‑422‑1112, or press 1 for service in French."*

##### S064. Alliston Lions Club — Loan Cupboard — **PHONE**
> **Exact question:** *"Does the Health and Welfare Committee still lend wheelchairs, walkers and bathroom equipment? What deposit do you take, and how do I book an appointment?"*
> **Number:** **705‑435‑4012, press 2** (the club's own published route to the committee chair).

1. **Entity** — real; `allistonlions.ca` **200 LOADED-OK**.
2. **URLs** — homepage 200 (footer **© 2019**). The loan service is **not on the homepage**: "loan", "cupboard" and "wheelchair" each return **zero hits** there as of 2026-08-20 (method: full-text search of the fetched page, plus the site's own `?s=` search for all three terms). It lives under `/category/health-welfare/`, **200 LOADED-OK**.
3. **Catchment** — none published by the club. The register's "Baxter | Cookstown | Everett | New Tecumseth" is directory-only.
4. **Eligibility** — the club publishes no gate. Its own words, verbatim: > "If you are in need of our support to provide **loan of wheelchairs, walkers and personal aid**, please feel free to call […]" and > "The Health and Welfare Committee currently has a surplus in inventory of Walker (Mobility Aids) and is looking to sell them to a good home! If interested, please contact our committee chair by **calling the club @ (705) 435-4012 and press "2"**." The register's *"Eligibility: No restrictions"* and the **deposit** are both 211-only and appear nowhere on the club's site.
5. **Contact** — ✔ **705‑435‑4012 press 2 is confirmed in the club's own words** — the register got the extension right.
6. **Current operation** — ❌ **fails.** No dated evidence the loan cupboard runs now. Site footer © 2019; the "HEALTH AND WELFARE RE-OPENING AUGUST 14TH" post is undated on the page and is COVID-reopening language; the newest dated club news is a **May 24, 2025** dog-guide walk. The cc.search211.ca record's "Last Updated April 22, 2026" is a **registry stamp, not currency evidence** — the standing rule applies and this is exactly the case it exists for.

**Do not ship on registry currency.** This is a volunteer committee with a five-year-old website; a family sent there on a stale record arrives at a locked door. One phone call converts it.

##### S065. Canadian Adaptive Snowsports (CADS) Ontario — Simcoe programs — **BUILD-PROGRAM, framing and waitlist corrected**
1. **Entity** — `cadsontario.ca` **200 LOADED-OK**.
2. **URLs** — root 200; `/programs/snow-valley/` **301 → `/snow-valley/`, 200 LOADED-OK**; `/find-a-program/` **404**.
3. **Catchment** — ⚠ **the register's name is not CADS's framing.** CADS Ontario publishes no "Huronia Region"; that label is the 211 record's. Its own Programs menu lists eight named sites, three of them in Simcoe: **Snow Valley · The Heights · Horseshoe** (plus Sir Sam's, Searchmont, Brimacombe, AADS–Mansfield, and the Performance Development Program). Snow Valley's own words: > "This CADS program operates out of **Snow Valley Resort near Barrie**."
4. **Eligibility**, verbatim: > "Our students have a range of challenges – **paraplegia, neurodiversity, amputation and others** – and are of **all ages**. Each student is screened to determine his or her equipment and instructional needs, and then matched with trained volunteer instructors and assistants."
5. **Contact** — per-site Program Director email; Snow Valley: **Ian Duff, snowvalley@cadsontario.ca**. No public telephone — confirmed, still true.
6. **Current operation** — ⚠ **the published season is the one just past, not the one coming.** Verbatim: > "Our program will begin on either **Tuesday January 06, 2026**, or the weekend of **January 10/11, 2026**, depending on availability … The **seven-week** program of lessons…" **The 2026/27 season is not evidenced as of 2026-08-20.** Site is maintained (blog "2025 President's Report, October 18, 2025").

🔴 **Two corrections that change what a family should do.**
> **Waitlist — absent from the register entirely.** Verbatim: *"**CADS Snow Valley has an on-going waitlist, as do all programs.** Please contact the Program Director if you or a family member is interested in being part of our program, **and before purchasing a membership to ensure availability**."*
> **The $50 is stated on the page as the *volunteer* requirement**, not a student fee: *"**Volunteers** are required to become a member of the CADS organization to participate – a **$50 fee** provides you with membership and insurance."* Student fees are not published. Do not tell a family the cost is $50 and go.

Honest phrasing: *"Adaptive ski and snowboard programs run at three Simcoe hills — Snow Valley, Horseshoe and The Heights — for all ages and a wide range of disabilities. Every program has a waiting list, and CADS asks you to contact the program director before you buy a membership, so you don't pay for a spot that isn't there. Season dates are published in the autumn."*

##### S171. Catulpa Children's Respite Services — **BUILD-PROGRAM**
1–2. `https://www.catulpa.on.ca/programs/childrens-respite-services` **200 LOADED-OK**, Webflow stamp **Wed Aug 19 2026 20:18:19 GMT** — republished **the day before this verification**. (Register recorded Aug 05; it has been republished since.)
3. **Catchment**, verbatim: > "available to **families residing in Orillia, Midland, Collingwood, Alliston, and surrounding areas**". ⚠ Not county-wide, and **Barrie is not named** — see §5.
4. **Eligibility**, verbatim: > "…who have a **school-age child (up to 18 years of age) with a confirmed diagnosis of a developmental disability (IQ below 70)**." ✅
5. **Contact** — Whitney Moore, `wmoore@catulpa.on.ca`, **(705) 733‑3227 ext. 2335**; 165 Ferris Lane, Barrie ON L4M 2Y1.
6. **Current operation** — republished 2026-08-19; ongoing intake. ✅

Cost and waitlist, verbatim: > "Funding is provided by the Ministry of Children, Community, and Social Services. **There is no fee for this service.** The program will take into consideration other funds your family receives for respite when developing the plan. **In some cases, funding may not be immediately available, and it may be necessary for you to be placed on a waitlist for services.** We will notify you if this is the case." Renewal: > "**A Renewal Application and Family Respite Plan must be completed each year** by families receiving funding."

Honest phrasing: *"Catulpa gives respite funding for a school-aged child with a developmental disability (IQ below 70) if you live in or near Orillia, Midland, Collingwood or Alliston. It's free, applications are open year-round, and you re-apply each year. There may be a wait — they'll tell you."*

##### S172. respiteservices.com closure — the named successor route — **BUILD-PROGRAM (routing fact), one material correction**
Verified in full at §3. **Correction to the register:** it records Catulpa alone as the Simcoe successor. The dead site's own host-agency list names **two**: *"Community **Simcoe** — Host Agency **Empower Simcoe · Catulpa Community Support Services**"*, with `familyreliefadmin@empowersimcoe.ca` and `catulparespite@catulpa.on.ca`. A family sent only to Catulpa may be sent to the wrong one of the two — the geographic split at §5 decides which.
Also verbatim, and worth carrying so we do not over-promise: > "Recognizing the importance of this service to families across the province, **alternative solutions are being explored**."

##### S173. Catulpa Family Resource Program (incl. Brief Resource Service + enhanced respite funding) — **BUILD-PROGRAM**
1–2. `/programs/family-resource-services` **200 LOADED-OK**, stamped 2026-08-19.
3. **Catchment**, verbatim: > "**Designated service areas: Alliston, Orillia, Midland, Collingwood, and surrounding areas**" — same footprint as S171, again **without Barrie**.
4. **Eligibility**, verbatim: > "The child/youth must have an **intellectual disability** and may or may not accompany another diagnosis, such as Autism Spectrum Disorder, Fetal Alcohol Spectrum Disorder · **Eligibility is based on a psychological assessment with a full-scale IQ of 70 or below** · Provides service from school-age children and youth (up to 18 years of age)" ✅
5. **Contact** — (705) 733‑3227 · toll-free 1‑877‑803‑3227 · fax (705) 735‑6826 · 165 Ferris Lane, Barrie ON L4M 2Y1. Note the page gives **705‑735‑6826** for enhanced-respite assistance and the same number as the fax — carry the toll-free.
6. **Current operation** — republished 2026-08-19. ✅

The second respite money stream, verbatim: > "**Administers enhanced respite funding for children/youth who qualify for the Family Resource Program**, as well as a respite need and a plan to use the funding."
Brief Resource Service, verbatim: > "**BRS can support families who have one to two goals, and are short term** · BRS may be used to assist children or youth with developmental needs and their families **to access funding, camps, respite and other services** · **BRS is usually one to three sessions** with a Family Resource Worker"

Honest phrasing: *"If you don't need ongoing case management but you're stuck on one or two things — finding a camp, getting respite money, figuring out what you qualify for — Catulpa's Brief Resource Service is one to three sessions with a worker who knows the system."*

##### S174. Catulpa Adult Protective Service Worker (APSW) Program — **BUILD-PROGRAM**
1–2. `/programs/adult-protective-service-worker-program` **200 LOADED-OK**, stamped 2026-08-19.
3. **Catchment**, verbatim: > "**Offices are located in Midland, Collingwood, Orillia, Barrie, and Alliston/Bradford.**" — names both Barrie and Orillia.
4. **Eligibility**, verbatim: > "**Adults (18 years of age and older) who have a developmental disability, are living independently or have an immediate goal to live independently and have been deemed eligible by Developmental Services of Ontario** may be referred to the Adult Protective Servies Worker program." (*sic* — "Servies" is the site's typo.) ✅
5. **Route and cost**, verbatim: > "Funding for this service is provided by the Ministry of Children, Community, and Social Services. **There is no fee for this service.** Referral for this service is facilitated through Developmental Services Ontario (DSO). **An individual, family, or support person working with the individual (with consent) may contact DSO to inquire about support.**" DSO CE: (905) 953‑0796 / 1‑855‑277‑2121 / dsocentraleast@yssn.ca.
6. **Current operation** — republished 2026-08-19. ✅

Honest phrasing: *"If your adult child has a developmental disability and lives on their own — or wants to — an Adult Protective Service Worker helps with housing, budgeting and getting around. It's free, and you or they can start it by calling DSO on 1‑855‑277‑2121."*

##### S175. Catulpa APSW Resource Days — **BUILD-PROGRAM**
Same page, same load, same stamp.
**Eligibility**, verbatim, and the unusual clause is real: > "Adult Protective Service Worker Resource Days are available to individuals who have been deemed eligible by Developmental Services Ontario **or have formerly received service from the Adult Protective Service Worker Program**." Cadence and places, verbatim: > "Catulpa Community Support Services currently hosts Adult Protective Service Worker Resource Days **once per month in Barrie, Alliston, Collingwood, Orillia, and Midland**." Who may attend, verbatim: > "**Adults (18 years of age and older), family members, and allies are welcome to attend. Please note that sessions are by appointment only.**"
**Contact** — Nina Page, `npage@catulpa.on.ca`, (705) 733‑3227 x2232 (from the register; the page directs to the Events Calendar for dates).

Honest phrasing: *"Once a month in five towns, Catulpa holds an appointment-only drop-in where you can ask questions about adult developmental services — and you can go even if you're a family member rather than the person served, or if you used to be a client and aren't now."*

##### S176. Catulpa "Navigating Children's Services" guide (six programmes) — **OPEN**
**What would settle it:** re-extracting the PDF and confirming each of the six programmes' eligibility text against the current file, then splitting into six rows.

The PDF **loads**: 200, `application/pdf`, **8,583,659 bytes**, measured 2026-08-20. But the register proposes **six programme rows** (CSP, FASD Key Services, OAP Foundational Family Services, OAP Urgent Response, Intensive Service Coordination, WrapAround) sourced from one 16-page document whose only date is a footer reading "Updated May 2026" — and I did not re-extract it, so I cannot confirm today that the quoted eligibility for each of the six is in the current file. Two of its claims are individually high-value and individually checkable (OAP-URS "Timeline for service is 12 weeks with no waitlist" plus a hard 14-day-onset gate; WrapAround's Indigenous self-referral bypass around the child-protection gatekeeper) — **both are exactly the kind of claim that must not ship unverified**, because "no waitlist" and "you can self-refer" are promises. Hold the six rows; verify the PDF, then build.

##### S178. Deaf Access Simcoe Muskoka — Community Support Services — **BUILD-PROVIDER (address omitted)**
1. **Entity** — two legs: own site + **Charitable No: 11896 5771 RR0001** published in the footer.
2. **URLs** — `/`, `/community-support-services/`, `/employment-services/`, `/interpreting-notetaking/`, `/contact/` all **200 LOADED-OK**.
3. **Catchment**, verbatim: > "Our Community Support Services counsellors support **teens and adults living with hearing loss, and their families in Simcoe County and Muskoka**." (S059's 211 record says "all ages"; the site says teens and adults. Carry the site's.)
4. **Eligibility**, verbatim: > "Our community is made up of those who are **culturally Deaf, deaf or hard of hearing, those experiencing sudden or progressive loss of hearing or speech, individuals with adaptive communication needs, and their families**." And the dual-disability clause, which is the reason this row matters: > "**Specialized services can be made available to meet the needs of individuals with hearing loss and additional considerations (developmental, behavioural, adaptive communication)**, including support to their families and/or caregivers." ✅
5. **Contact** — 🔴 **the address conflict is live and unresolved as of 2026-08-20.** On every page, in the same footer block, the **English** column reads "**11 Victoria Street, Suite 214, Barrie, Ontario L4N 6T3**" and the **French** column reads "**20 Anne St. South, Unit 9, Barrie, Ontario L4N 2C6**" — with **identical** phone, TTY and fax. The `/contact/` page adds nothing: it carries only the same two footers. **Omit the street address.** Ship the phones, which agree across both columns and with the 211 record: **T (705) 728‑3577 · TTY (705) 728‑3599 · F (705) 728‑7613 · info@deafaccess.ca**. Victoria St has two legs (English footer + 211 record) against Anne St's one, but that is a lean, not a verification.
6. **Current operation** — homepage news item by "Sari Russell, 31 March, 2026"; sitemap `lastmod` 2026‑03‑31. ✅

This closes the standing cross-area gap: **no Deaf-serving organisation is carried for any of the six areas.**

Honest phrasing: *"Deaf Access covers Simcoe and Muskoka for people who are Deaf, deaf or hard of hearing — including people who also have a developmental or behavioural disability, which most services won't take on. Phone (705) 728‑3577, TTY (705) 728‑3599. Their website lists two different Barrie addresses, so confirm where to go before you travel."*

##### S179. Deaf Access — Employment Services (incl. assistive-device funding) — **BUILD-PROGRAM**
1–2. `/employment-services/` **200 LOADED-OK**.
3. **Catchment** — Simcoe County and Muskoka (agency-wide).
4. **Eligibility**, verbatim: > "Our Employment Services consultants specialize in working with **individuals who have identified hearing loss as a barrier to finding or maintaining employment**." ✅
5. **Contact** — as S178; address omitted.
6. **Current operation** — sitemap `lastmod` 2026‑03‑31. ✅

The buried device-funding function, verbatim: > "Obtain **FUNDING to purchase necessary assistive hearing and/or visual alerting devices (including hearing aids and cochlear implant processors), interpreting or notetaking services**."
Cost: not published for job-seekers; employer sign-language classes are marked "(fee for service)". Do not state a price.

Honest phrasing: *"This is filed under 'employment services', but it's also one of the only local routes to money for hearing aids, cochlear implant processors and alerting devices — as long as hearing loss is affecting your work. Worth asking about even if you're not job-hunting today."*

##### S180. Deaf Access — ASL–English Interpreting incl. Emergency Interpreting — **BUILD-PROGRAM**
1–2. `/interpreting-notetaking/` **200 LOADED-OK**.
3. **Catchment**, verbatim: > "provide communication access in a variety of settings **throughout Simcoe County and Muskoka**."
4. **Eligibility**, verbatim: > "American Sign Language (ASL) – English Interpreters provide **deaf and hard of hearing people, and those using spoken English in our community**, with mutual access to clear communication with one another." ✅
5. **Contact** — as S178.
6. **Current operation** — sitemap `lastmod` 2026‑03‑31; live "Request an Interpreter" route. ✅
Cost: **not published.** Do not invent one.

Honest phrasing: *"Medical interpreting is available for hospitals, clinics and in-home care across Simcoe and Muskoka, and you can ask for a male or female interpreter and for the same interpreter each time. There's a separate emergency stream covering ER visits, after-hours urgent care, crisis centres, shelters and police/fire/ambulance."*

##### S181. Simcoe County Resource Consultation Services (SCRCS) — **REJECT (duplicate of S224, and its office list is wrong)**
S181 and S224 are the **same service found by two modalities**. S224 is correct and S181 is not:

| | S181 says | S224 says | CLH's own page today |
|---|---|---|---|
| Offices | Midland · Alliston · Barrie · Bradford (**four**) | Midland · Alliston · Barrie · Bradford · Collingwood · Orillia (**six**) | > "**Offices: Midland Alliston Barrie Bradford Collingwood Orillia**" — **six** |
| Source page | `/scrcs` | `/lcc/` | `/lcc/` **301 → `/lcc-2`**, 200 LOADED-OK |

Ship S224. Drop S181 — a four-office list would silently tell a Collingwood or Orillia family the service is not near them.

**`scrcs.ca` re-measured 2026-08-20T13:09:06Z**, and the register is half right: `https://www.scrcs.ca/` and `https://scrcs.ca/` **both fail to connect on port 443** (`Failed to connect … Couldn't connect to server`) — confirming the register. But **`http://www.scrcs.ca/` returns 302 → `https://www.clhmidland.on.ca/scrcs/`**. The brand domain is not dead; it is an http-only forwarder into CLH. Still: **do not store `scrcs.ca` as a URL** — a browser will try https first and fail. Store the CLH path.

##### S182. CLH Supported Employment Program (SEP) — **BUILD-PROGRAM**
1–2. `/adult-services/supported-employment-program-sep` **200 LOADED-OK**.
3. **Catchment** — ✔ **the register's claim is correct**: the page states no catchment. "Simcoe" and "catchment" both return **zero hits** on it as of 2026-08-20. Scope to `loc_clh_dss`'s north-Simcoe footprint and say the agency does not restate it.
4. **Eligibility**, verbatim: > "Supported Employment Program (SEP) assists **individuals 18 years of age and older who have developmental support needs** to explore different careers and develop the necessary skills to be successfully employed." ✅
5. **Route**, verbatim: > "**These services are accessed through Developmental Services Ontario (1‑855‑277‑2121).**" Contact: CLH DSS, 339 Olive Street, Midland ON L4R 2R4 · (705) 526‑4253.
6. **Current operation** — CLH site current (homepage wp-json `modified` 2026‑08‑12). ✅
Cost: **not published on the page.** Do not assert free.
Content, verbatim: > "One-on-one job site co-ops with one of our job coaches to assess skills … Certificate training in **WHIMIS**, Worker Health and Safety, and Accessibility for Ontarians with Disabilities Act." (*sic* — the site spells it WHIMIS; the register normalised it to WHMIS. Quote the site.)

##### S186. CLH Summer TAY Camp — **BUILD-PROGRAM, without dates**
1–2. `/youth-services/teen-camp` **200 LOADED-OK**.
3. **Catchment** — not restated (confirmed).
4. **Eligibility**, verbatim: > "**Summer TAY Camp is run during the months of July and August for teens with developmental support needs between the ages of 14-25.**" ✅ The 14–25 band straddling age 18 is real and unusual.
5. **Contact** — "contact the general mailbox"; CLH DSS (705) 526‑4253.
6. **Current operation** — ⚠ **not evidenced for 2026.** "2026" returns **zero hits** on the page as of 2026-08-20; wp-json `modified` **2025‑05‑27**. Ship the program with its age band and its cost structure; **do not state that it runs this summer**, and do not imply dates.
Cost, verbatim: > "fully funded by CLH Foundation through '**camp card**' donations" — i.e. free to the family, which is a cost structure worth stating plainly.

Honest phrasing: *"CLH runs a summer camp for teens and young adults with developmental support needs, ages 14 to 25 — an age range that deliberately carries past 18, when most youth programs stop. It's paid for by donations, not by families. Their page hasn't been updated for this year's season, so call to check it's running."*

##### S187. CLASS "Passages" fee-for-service programme — **BUILD-PROGRAM**
1. **Entity** — page title confirms the current name: **"Community Living Association for South Simcoe"**.
2. **URLs** — `class.on.ca/services/fee-for-service` **200 LOADED-OK**.
3. **Catchment** — not restated on the page (confirmed); scope to the carried south-Simcoe footprint.
4. **Eligibility**, verbatim: > "**Passages Program is a fee for service program that supports people with an intellectual disability** to build on strengths and interests by exploring meaningful opportunities in the community. It focuses on independence, social skills, employment, volunteering and recreational activities." And: > "Passages (Fee for service programs) are offered for **both adults and youth**." ✅
5. **Contact** — CLASS, 233 Church Street, Alliston ON L9R 2B7 · **705.435.4792** · info@class.on.ca (in the site header).
6. **Current operation** — live Program Calendar and News. ✅

✔ **The absence is the fact, and it is confirmed verbatim.** > "Fees an Agency charges will vary based on the needs of people supported **at the time of their intake meeting** with a specific Agency. Rates with a Non-Profit Agency can vary depending on the needs of people supported and group sizes. Staff ratios can vary greatly for each person and will also have a bearing on cost." And: > "**Fees are based on level of support required.**" **No price is published. Do not invent one.**
Named courses, verbatim: Facilitating Youth Involvement (FYI) · Relationship group · Internet safety · Home alone course · Ethics of touch workshop · Connections (youth transitions) · Behaviour management.

Honest phrasing: *"If your adult child has no allocated funding, or you want to spend Passport money on something structured, CLASS sells day programming in south Simcoe — courses on relationships, internet safety, staying home alone. They don't publish prices, because the price depends on how much support your child needs and how big the group is. You find out at the intake meeting."*

##### S188. Children's Treatment Network — Equipment Loan Program — **BUILD-PROGRAM**
1–2. `ctnsy.ca/Program-Services/Equipment-Loan-Program.aspx` **200 LOADED-OK**.
3. **Catchment**, verbatim: > "families living in **Simcoe County or York Region**" — inclusive, no separated-city carve-out.
4. **Eligibility** — three tiers, three gates, all verbatim:
   > "**Recreation equipment can be borrowed for two weeks by families living in Simcoe County or York Region who have kids and youth with disabilities or developmental needs, regardless of CTN status.** To request recreation equipment, please email equipment@ctnsy.ca or speak to your OT/PT."
   > "**Therapy equipment can be borrowed for up to 12 weeks by families who are actively receiving OT/PT services through CTN.**"
   > "**Complex clinical equipment can be borrowed for long periods of time (up to one year) by families of kids and youth who receive OT/PT services through CTN.**"
   ✅ "regardless of CTN status" is confirmed exactly as the register read it — the one clause that opens the door to non-clients.
5. **Contact** — `equipment@ctnsy.ca`; > "Recreation equipment is stored and may be picked up at our **Barrie and Richmond Hill sites**." (Barrie site = The Common Roof, 165 Ferris Lane.)
6. **Current operation** — live events panel carries dated **August 22 and August 24, 2026** sessions. ✅
Named inventory, verbatim: Hippocampe · Snow Coach · Sledges for Adapted Skating and Hockey · Polar Ski Sets · Adapted Bikes and Adult Trikes · Stab Fixe Bike Wheel Stabilizer · Freewheel for Manual Wheelchairs · We Carry Kevan Backpack · The Overcomer · GRIT Freedom Chair · Mobi-Chair Floating wheelchair.

Honest phrasing: *"You can borrow adapted recreation equipment — a beach wheelchair, a sledge, an adapted bike — for two weeks, and you do **not** need to be a CTN client. Email equipment@ctnsy.ca and pick it up in Barrie. Therapy and wheelchair-type equipment is a longer loan but only if your child is already getting OT or PT through CTN."*

##### S189. CTN Family Fund — **BUILD-PROGRAM**
1–2. `ctnsy.ca/About-Us/CTN-Family-Fund.aspx` **200 LOADED-OK**.
3. **Catchment** — CTN's (Simcoe County and York Region).
4. **Eligibility and scope**, verbatim: > "Families of kids and youth with disabilities and developmental needs often face additional costs that can add to the challenges of daily life. The CTN Family Fund helps address some of these pressures by providing **modest, financial support for essential needs not fully funded through other sources.** Support may be used for items such as **transportation to appointments, therapeutic or safety equipment and some medications.** **While limited**, this support can make a meaningful difference for families facing immediate financial barriers." ✅
5. **Contact** — `CTNfamilyfund@ctnsy.ca`; Children's Treatment Network, 13175 Yonge St., Richmond Hill ON L4E 0G6 (Attn: Finance Department, Family Fund). **Charitable Registration Number 830649141RR001** = independent leg.
6. **Current operation** — dated Aug 2026 events on the page. ✅

🔴 **The route is the whole point, and it is confirmed verbatim:**
> "**If you are a family that would like to apply for support from the CTN Family Fund, please talk with one of your current service providers.** If you are a service provider and would like to apply to the fund on behalf of a family, please review the Family Fund Policy and complete the Family Fund Application Form available on the Network Hub."

**A family cannot self-apply.** Amount is undefined beyond "modest" and "limited" — **do not invent a figure.**

Honest phrasing: *"CTN has a small hardship fund for things nothing else covers — getting to appointments, safety equipment, some medications. You can't apply yourself: ask a service provider you already work with to apply on your behalf. They don't publish an amount."*

##### S190. Mackenzie Health / Centre for Behaviour Health Sciences — **OPEN**
**What would settle it:** a page on `mackenziehealth.ca` naming Simcoe County and a Simcoe intake number.

1. **Entity** — real; CBHS is resolved as part of Mackenzie Health via CTN's partner list.
2. **URLs** — ⚠ `https://www.mackenziehealth.ca/en/services/autism-services.aspx` **404 as of 2026-08-20** (a guessed path — the register never claimed it). `ysanetwork.ca/providers/` **200 LOADED-OK**. Register's DNS finding re-noted, not re-measured: `cbhs.ca` / `cbhsbarrie.ca` were reported failing.
3. **Catchment** — second-hand. YSAN publishes Mackenzie Health under "York Region and Simcoe County".
4. **Eligibility** — YSAN's network-wide gate, verbatim: > "**Services are available to all children and youth with Autism Spectrum Disorder (ASD) registered in the Ontario Autism Program (OAP) at no cost.**" That is YSAN's sentence about the network, not Mackenzie Health's about itself.
5. **Contact** — ✅ **a new, better independent leg.** The **County of Simcoe's own** Early Intervention contacts page, live 2026-08-20, publishes: > "**Behaviour Management Services — Centre for Behaviour Health Sciences, Mackenzie Health — 705‑728‑9143 — mackenziehealth.ca**". That is a municipal source giving a **705 (Barrie-area) number**, which is stronger than the register's 1‑888‑577‑6955 from YSAN.
6. **Current operation** — ysanetwork.ca/providers wp-json `modified` 2026‑06‑30; simcoe.ca page live. ✅ for the fact that it serves Simcoe; ✗ for which OAP streams it runs here.

**Verdict stays OPEN as the register itself proposed (NEEDS-VERIFICATION), but it is closer.** If the builder wants to ship something now, ship the narrow fact only: *the Centre for Behaviour Health Sciences (part of Mackenzie Health) provides behaviour management services into Simcoe; the County publishes 705‑728‑9143.* Do **not** ship a stream list.

##### S196. DSO Central East — TTY, office hours, full catchment — **DEPTH-EDIT on `loc_dso_central_east`, one claim refuted**
1–2. `dsontario.ca/agencies/dso-central-east` **200 LOADED-OK**.
3. **Catchment**, verbatim: > "**We serve** Port Severn · York · Kawartha Lakes · **Simcoe** · Peterborough · Northumberland · Haliburton · Durham" — direct evidence for the Barrie/Orillia correction at §4.
4. **Eligibility** — DSO's statutory function under SIPDDA, adults 18+ with a developmental disability.
5. **Contact**, verbatim: > "240 Edward St., Unit 3, Aurora, ON L4G 3S9 · Phone **1‑855‑277‑2121** / **905‑953‑0796** · Fax 905‑952‑2077 · **TTY 905‑898‑1609** · Office hours **Monday - Friday 8:30 a.m. to 4:30 p.m.**"
6. **Current operation** — MCCSS compliance statement with a linked compliance letter. ✅

🔴 **One register claim is refuted by our own data.** S196 asserts our row carries neither the TTY number nor the office hours. **The TTY number is already carried**: `loc_dso_central_east.notes` reads *"Local phone 905-953-0796 / toll-free 1-855-277-2121 / **TTY 905-898-1609**."* Only the **office hours (Mon–Fri 8:30–4:30)** are genuinely new. Add the hours; leave the TTY alone.

##### S197. Networks of Specialized Care — Central East: the two named functions — **DEPTH-EDIT on `loc_cnsc_central_east`, currency flagged**
1–2. `community-networks.ca/about-us/` **301 → `/about-us-2/`, 200 LOADED-OK** (the register recorded `/about-us/` as terminal). `/network-regions/` **200 LOADED-OK**.
3. **Catchment**, verbatim: > "**Central East Region covers the districts of Durham, Haliburton, Kawartha and Pine Ridge, Northumberland, Peterborough, Simcoe and York.** Accountability Agency: **CLH Developmental Support Services**" — confirms the host-agency note already on our row.
4. **Eligibility**, verbatim: > "The mandate of the Community Networks of Specialized Care (CNSC) is to provide direct complex coordination to **adults with developmental disabilities with high supports and complex care needs, or who require appropriate diversion from the Justice System**." ✅
   The two formal functions, verbatim and confirmed exactly as the register read them:
   > "**Complex Support Coordination and Health Care Facilitation**: … To provide direct case management support for adults with developmental disabilities who have high-support and complex care needs that exceed the available transitional supports and services, and/or require coordination with inter-ministry service providers / partners"
   > "**Dual Diagnosis Justice Case Management**: Cross-sector coordination support to **divert people with a developmental disability or dual diagnosis in conflict with the law**, where appropriate, **through securing appropriate services or treatment in place of the usual criminal justice proceedings of trial and/or incarceration.**"
5. **Route**, verbatim: > "**All our services are provided based on a referral from Developmental Services Ontario (DSO).**"
6. **Current operation** — ❌ **fails on dated evidence.** No date appears anywhere on the mandate page; the newest dated artefact on the whole site is a nav item reading **"Annual Report 2020-21"**. Confirmed 2026-08-20, method: full-text search of `/about-us-2/` and `/network-regions/`.

**Ship the two function names as a field-level enrichment — being able to tell a family there is a justice-diversion route for a dually-diagnosed adult is high-stakes and the prose is unambiguous — but record the currency weakness on the row and re-verify at the next refresh.** The row's live anchor is the DSO referral route, which is independently current.

##### S203. Brain Injury Services Muskoka Simcoe — **BUILD-PROVIDER (street address omitted)**
1. **Entity** — `braininjuryservices.ca` **200 LOADED-OK** (316,570 B).
2. **URLs** — `/`, `/apply-for-services/`, `/contact-us/`, `/faq/` all **200 LOADED-OK**. `/adult-day-programs/` and `/download-calendars/` **404 as of 2026-08-20** (paths inferred from nav labels, not from the register).
3. **Catchment**, verbatim: > "**Services are available in Simcoe County and the District of Muskoka.**" Inclusive.
4. **Eligibility**, verbatim, and **richer than the register**: > "**Who is eligible for services? Between 16 and 65 years of age (persons 65 years and older are evaluated for services on an individual basis) · Valid Ontario Health Card · Have a diagnosed acquired brain injury**" ✅ — the **valid Ontario Health Card requirement is new**; the register did not carry it, and it is a hard gate.
   Referral, verbatim: > "**Referrals can be initialed by the applicant, health care providers, community members and family members/caregivers with the applicants consent**" (*sic*, "initialed"). Self-referral confirmed.
   Exclusion worth carrying, from the FAQ: > "**We do not have clinical services to assess, diagnose or treat concussion.** Individuals experiencing persistent symptoms should be referred by their treating [physician]…"
5. **Contact** — 🔴 **the address conflict is live and unresolved as of 2026-08-20**, on two pages of the same site: `/contact-us/` says "**Main Office 121 Wellington Street West**"; `/faq/` says "**BIS Main Office in Barrie: 21 Essa Rd. Barrie, ON L4N 3K4**". **Omit the street.** Ship: **705‑734‑2178 · 1‑877‑320‑1950 · fax 705‑734‑1598 · bis@braininjuryservices.ca**, and the **NSM ABI System Navigator at 705‑734‑2178 ext 228**.
6. **Current operation** — ⚠ weak. Cost/funder statement is current in substance — > "**No.** Brain Injury Services Muskoka Simcoe is funded through **Ontario Health Central Region** and provides services to individuals with a valid OHIP card" — but the site footer reads **© 2024** and nothing on it is dated 2025 or 2026. The register offered "MOH-funded since 1992; current funder named as Ontario Health Central Region" as currency evidence; that is a *statement*, not *dated* evidence. Treat currency as MEDIUM and re-verify at refresh.

The single-door route, verbatim: > "The NSM ABI Collaborative is a partnership between **Ontario Health at Home, York Simcoe Brain Injury Services (YSBIS) — a partnership of Mackenzie Health and March of Dimes Canada — Brain Injury Services Muskoka Simcoe (BIS) and March of Dimes Canada (MODC)**. The purpose of the NSM ABI Collaborative is to work as a single system…"

This fills a category carried for **zero** of the six areas. Honest phrasing: *"If someone in your family has a diagnosed acquired brain injury, is between 16 and 65 and has a valid Ontario health card, Brain Injury Services covers Simcoe and Muskoka at no cost, and you can refer yourself. They don't assess or treat concussion — that goes through your doctor. Their website lists two different Barrie addresses, so confirm before you travel."*

##### S210. Simcoe Community Services = Empower Simcoe — **ALREADY-SHIPPED, no action**
Correct as filed. `loc_empower_simcoe`'s prose already records "(formerly Simcoe Community Services)". The finder corrected the world, not us. No row, no edit.

##### S211. Community Living Huronia = CLH DSS — **ALREADY-SHIPPED, no action**
Correct as filed. An apparently-missing organisation that had renamed into a live successor we already hold, still at 339 Olive St, Midland. No row, no edit. Recorded so it is not re-hunted.

##### S214. Empower Simcoe CSS Day Services + fee schedule — **DEPTH-EDIT on `loc_empower_simcoe`**
1–2. `empowersimcoe.ca/community-support/` — **403 to curl (Cloudflare), 200 LOADED-OK in a driven Chrome tab**, 2026-08-20.
3. **Catchment / locations** — 🔴 **the Orillia address conflict is confirmed live, and it is on the *same page*, two paragraphs apart:**
   > "Empower Simcoe has 2 day service sites, **40 Fraser Court in Barrie** and **35 West Street in Orillia**. The sites are open Monday to Friday 8:30‑4:30pm."
   > "Empower Simcoe has 2 day service sites, **40 Fraser Court in Barrie** and **4 King Street in Orillia**. The sites are open Monday to Friday 8:30‑4:30pm."
   **Ship Barrie (40 Fraser Court — consistent in both). Omit the Orillia street.** Say there is an Orillia day site and give the phone.
4. **Eligibility** — the register's three-clause gate ("Must be 18 years or older / Must have an intellectual disability / Must be referred by Developmental Services Ontario") was not located on the pages I read today; what the live page publishes for the adjacent Transition Services is > "**CRITERIA FOR SERVICE: Person has been diagnosed with an intellectual disability · High-School Aged Youth**". Carry the DSO-referral route, which is unambiguous across Empower's pages, and quote only what you can source.
5. **Contact** — (705) 726‑9082, Mon–Fri 8:30–4:30 (site header). Orillia office 705‑327‑5391 per the existing row.
6. **Current operation** — live site; day sites' hours published. ✅

⚠ **The fee schedule the register attached to this record is not on this page.** See S234 — the prices came from a marketplace API and third-party listings, and are no longer visible on Empower's own service pages. Do not attach them to this row.

##### S215. Empower Simcoe residential — Supported Living · SIL · Lakeshore Ridge · Residential Respite · O'Brien House — **PHONE**
> **Exact question:** *"For Residential Respite — what is the current daily rate, and what area does it cover? And for Supported Living versus SIL, what is the minimum and maximum support a person can get?"*
> **Number:** **705‑726‑9082 ext. 2259** (Respite Coordinator, published).

1–2. Read in a driven Chrome tab, 2026-08-20; `empowersimcoe.ca` 403s every robot fetch.
3–4. The one clause I could verify verbatim today is the Residential Respite access-and-cost sentence: > "**Services are available on a fee-for-service basis, with fees due after booking and prior to service commencement.** For detailed information about accessing our Residential Respite services, or to discuss the suitability of this option for your loved one, please contact our **Respite Coordinator at 705‑726‑9082 ext. 2259**. This contact point will also guide you through any additional assessments required to tailor the respite experience to your specific needs."
5. **Contact** — as above. ✅
6. The register's programme statistics (165 adults across 36 locations; SIL 147 adults, "minimum of 4 hours per week and no overnight support"; Lakeshore Ridge opened 2022; O'Brien House "Designed for Adults 55+") and the Residential Respite costing **I could not re-verify today**. Register itself recorded "CONTACT: not captured" and "COST: … a costing published" without the figure.

**Do not ship numbers I could not re-read.** Ship one thing now — that Residential Respite exists, is fee-for-service with fees due before the stay, and has a named coordinator and extension — and put the rest on the phone. The register's own O'Brien House flag (55+ is inside our ≤65 bound but near its edge) is correctly raised and should stay raised.

##### S217. RVH Children's Development Services — five sub-programmes — **DEPTH-EDIT on `loc_rvh_childrens`**
1–2. `rvh.on.ca/areas-of-care/paediatrics/children-development-services/` **200 LOADED-OK** (237,682 B).
3. **Catchment / sites**, verbatim: satellite offices include **"Orillia — The Orillia Common Roof, 169 Front St. S., Orillia, ON, L3V 4S8"**, **"Midland — One Roof, 230 Aberdeen Blvd."** and **"Innisfil — Rizzardo Health & Wellness Centre, 7325 Yonge Street, Suite 1600"**. RVH itself is in Barrie. Feeds §4.
4. **Eligibility** — the clause the register singled out is confirmed, and the exact wording matters: > "**Blind-Low Vision Program — This program supports infants and preschool children who are diagnosed with, or suspected of having blindness or low vision.**" "**or suspected of having**" is the operative phrase — a family need not wait for a confirmed diagnosis. Programme list, verbatim: > "Children's Development Services Programs include **Preschool Speech and Language · Occupational Therapy · Infant Hearing · Blind-Low Vision · Feeding Clinic · Neonatal Follow Up Clinic**"
5. **Contact** — 705‑739‑5696 / 1‑800‑675‑1979 (per our row, and independently republished on the County of Simcoe's Early Intervention contacts page today).
6. **Current operation** — RVH site current; the County's page names RVH against four separate early-intervention services today. ✅

**Cost, verbatim** — worth carrying with its funders because it explains why: > "**Our services are free and funded through the County of Simcoe, Ministry of Education, Children's Treatment Network, Ministry of Children and Youth Services, Ministry of Community and Social Services, Ministry of Health and Long-Term Care.**"
⚠ **Occupational Therapy publishes no eligibility** — the register's own low-confidence flag stands. Ship the other sub-programmes; leave OT as a name with a phone number, not a gate.
⚠ **Infant Hearing's catchment is wider than the county** — the County's page names it "**Simcoe Muskoka Parry Sound** Infant Hearing Programs". A Simcoe-scoped row would understate it.

Honest phrasing: *"If you think your baby or preschooler may have a vision problem, RVH's Blind-Low Vision program takes referrals for children who are only *suspected* of having vision loss — you don't need a diagnosis first. Everything in Children's Development Services is free."*

##### S218. RVH Rehabilitation Day Program — **OPEN**
**What would settle it:** loading brochure RVH-1894 and quoting the ten admission criteria from it.

1–2. `rvh.on.ca/areas-of-care/rehabilitation/rehabilitation-day-program/` **301 → `/areas-of-care/rehabilitation-day-program/`, 200 LOADED-OK**.
3–4. ⚠ **The admission criteria are not on the live web page.** "mechanical lift" returns **zero hits** on it as of 2026-08-20 (method: full-text search of the fetched page). The register sourced them from **brochure RVH-1894**, which I did not load. The exclusion the register rightly calls as valuable as the inclusion — *"persons requiring the use of a mechanical lift are not eligible"* — is therefore **unverified today**.

**Never hedge a row on an unresolved fact.** An exclusion is precisely the kind of claim that must be quoted from a source read today: telling a family with a high-support-needs relative "you are not eligible" on an unverified brochure quote is worse than saying nothing. Load the brochure, then build.

##### S223. Children's Therapy Services — Orillia Soldiers' Memorial Hospital — **BUILD-PROVIDER, with a phone conflict**
1. **Entity** — real, two independent legs, both live today: `nsmhealthline.ca/displayService.aspx?id=206467` and the **County of Simcoe's own** Early Intervention contacts page.
2. **URLs** — nsmhealthline record **200 LOADED-OK**; simcoe.ca contacts page **200 LOADED-OK**. ⚠ **`osmh.on.ca` does not publish this service.** `/programs-services/childrens-therapy-services/` **404 as of 2026-08-20**; the site's own navigation has no Children's Therapy entry (Birthing and Paediatric Services → Regional Birthing Program · Paediatrics · Genetics); the Rehab page redirects to `/rehabilitation/` and is adult-only ("Children" → zero hits). Method: full-text search of both pages, 2026-08-20.
3. **Catchment**, verbatim from nsmhealthline: > "**Area Served: Simcoe North**". ⚠ **Grain: not Simcoe County.** And nsmhealthline enumerates *North Simcoe Muskoka* — so this record is silent about the Central-side third (Bradford West Gwillimbury, New Tecumseth, Adjala-Tosorontio) by construction, not by evidence.
4. **Eligibility**, verbatim: > "**Eligibility / Target Population: Children from birth to school entry or 6 years of age who have functional limitations**" ✅. Cost: > "**Fees: Covered by OHIP**". Route: > "**Application: For all Intakes, contact Children's Treatment Network 1-866-377-0286**".
5. **Contact** — 🔴 **two different numbers, both published by the County today, in the same document:** > "Children's Therapy Services, Orillia Soldiers' Memorial Hospital — **705‑325‑2201 ext. 6753**" and, in the at-a-glance block, > "Children's Therapy Services, OSMH — **705‑558‑2260**". Address 170 Colbourne St W, Orillia ON L3V 2Z3 (nsmhealthline). **Carry the CTN intake line 1‑866‑377‑0286 as the primary route** — it is the one the County states for all intakes and it is independent of the conflict — and both OSMH numbers as alternates, flagged.
6. **Current operation** — nsmhealthline "last completely updated on **June 2, 2026**" is a **registry stamp, not currency evidence**. The County of Simcoe's live Early Intervention page naming the service **is** a non-registry corroboration, though undated. Currency: MEDIUM.

**Ship it.** Simcoe has two children's-therapy hospital services and we carry only RVH in Barrie; an Orillia or Midland family routed to the Barrie row is sent to the wrong hospital. Honest phrasing: *"For a child under six in the Orillia area, Orillia Soldiers' Memorial has its own children's therapy service, covered by OHIP. All intakes go through the Children's Treatment Network on 1‑866‑377‑0286."*

##### S224. Simcoe County Resource Consultation Services (SCRCS) — **BUILD-PROGRAM**
1. **Entity** — real; delivered by CLH Developmental Support Services; independently corroborated by the County of Simcoe's own Early Intervention page (> "Simcoe County Resource Consultation Services — CLH Developmental Support Services — **1‑888‑399‑8394**").
2. **URLs** — `clhmidland.on.ca/lcc/` **301 → `/lcc-2`, 200 LOADED-OK**. `scrcs.ca` https fails, http 302s into CLH (§S181). **Store the CLH path, not the brand domain.**
3. **Catchment**, verbatim: > "**Offices: Midland · Alliston · Barrie · Bradford · Collingwood · Orillia**" — six, county-wide, naming both separated cities. Contact block: 230 Aberdeen Blvd, Unit 9, Midland, Ontario L4R 5N4.
4. **Eligibility**, verbatim: > "Resource Consultants are a dedicated team of **child developmental specialists who work alongside educators to support the inclusion of children with special needs in licensed child care settings, including home child care, camps and approved children's recreation programs**." ✅
5. **Contact** — **705‑302‑0078 · 1‑888‑399‑8394 · info@scrcs.ca**. Live Formstack childcare consent form linked from the page.
6. **Current operation** — live intake form; six current offices; the same toll-free is published on simcoe.ca today. ✅

⚠ **One honest-phrasing point the register does not make.** The live page opens: > "**This webpage is created to provide Licensed Childcare Centres with information on CLH DSS offered services**…" — it is written for *centres*, not families. Family phrasing: *"If your child has extra needs at daycare, before-and-after-school care, or a licensed camp, a resource consultant can come in and work with the educators — at no cost to you. Ask your childcare centre to bring them in, or call 1‑888‑399‑8394 yourself."*

##### S230. Empower Simcoe — Family Relief Program — **BUILD-PROGRAM**
1–2. `empowersimcoe.ca/family-services/` — **403 to curl, 200 LOADED-OK in a driven Chrome tab**, 2026-08-20. All quotes below read today.
3. **Catchment**, verbatim: > "**Geographic Area: The area bounded by Elmvale with Horseshoe Valley Road to the north, 9th line of Oro to the east, Simcoe County boundary to the south, Highway 27 up to Thornton and Base Borden from Highway 27 to 90 on the west.**" See §5 — do not translate this into a municipality list.
4. **Eligibility**, verbatim: > "**CRITERIA FOR SERVICE: Children (under 18 years old) diagnosed with an Intellectual Disability and Adults who are deemed eligible and referred through Developmental Services Ontario and are living at home with their parent/guardian.**" ✅
5. **Route**, verbatim: > "**Children's Family Relief Program:** Complete the online application form (below) and upload the supporting diagnostic documentation · **Adult Funding:** Apply through Developmental Services Ontario at 1‑855‑277‑2121, dsocentraleast@yssn.ca … · **Residential Respite:** Contact the Respite Coordinator at 705‑726‑9082 ext. 2259."
   ⚠ The fourth route on that list is the dead `supportyourway.ca` — §3.
6. **Current operation** — live application forms; funder block naming the **Social Inclusion Act** and the **Child and Family Services Act**. ✅

Respitality, verbatim, and it is a programme type nothing in our data resembles: > "The goal is for Caregivers to experience a well-deserved break in a welcoming and comfortable environment through **overnight stays at Hotels and Resorts, dinners out, memberships, and attractions in their community.**"

Honest phrasing: *"Family Relief reimburses respite costs for a child with an intellectual disability living at home, in the Barrie–Innisfil–Base Borden area. There's also 'Respitality' — a hotel night, a dinner out, a membership — aimed at the caregiver rather than the child."*

##### S232. Empower Simcoe — Family Support Program (incl. Sibshops, youth Let's Socialize) — **BUILD-PROGRAM**
1–2. As S230; read in Chrome 2026-08-20.
3. **Catchment**, verbatim: > "**Geographic Area: Barrie, Bradford, Innisfil, Angus, and Base Borden**" — five places, **not** all of Simcoe. Names Barrie explicitly (§4).
4. **Eligibility**, verbatim: > "**ELIGIBILITY CRITERIA: Children (under 18 years old) diagnosed with an Intellectual Disability who are living within the family home.**" ✅
5. **Route**, verbatim: > "To refer to the Family Support Program, please fill out the Referral form linked below." Register's `familyservicesintake@empowersimcoe.ca` / fax 705‑720‑1083 / ext. 2281.
6. **Current operation** — live referral form; current funder/legislation block. ✅

Sibshops, verbatim: > "**Sibshops are designed just for siblings of kids/youth with disabilities or developmental needs. It's a chance to make new friends and talk about what it's like to have a sibling with a disability or developmental need.**"
Youth Let's Socialize, verbatim: > "**A social skills program for neurodiverse youth aged 12-16, offering sessions on social skills and healthy sexuality, with parallel support for parents to enhance ongoing development.**"
⚠ The register's warning holds: this funded youth "Let's Socialize" is **a different programme** from the adult fee-for-service one. Do not merge.
Cost: **not published.** Do not assert free.

Honest phrasing: *"Sibshops is for the sibling who doesn't have a disability — a group where kids can talk about what it's actually like at home. Empower runs it in Barrie, Bradford, Innisfil, Angus and Base Borden."*

##### S233. Empower Simcoe — Family Home Program — **BUILD-PROGRAM**
1–2. As S230; read in Chrome 2026-08-20.
3–4. **Eligibility and catchment in one block**, verbatim: > "**CRITERIA FOR SERVICE: Children and Youth: Must be under 18 years old, have a primary diagnosis of an intellectual disability, and reside in Simcoe County. Adults: Must be 18 years or older with a primary diagnosis of an intellectual disability.**" ✅ ⚠ Note this catchment is **wider** than the same agency's Family Support Program (five places) and Family Relief Program (a boundary box) — three programmes, three different footprints, on one page.
5. **Route**, verbatim: > "**Children's Family Home Program: Referrals are made through Chi[ldren's Case Coordination]**…"; adults via DSO.
6. **Current operation** — live page, current funder block. ✅
What it is, verbatim: > "The Family Home Program offers **an alternative living option for children and adults with intellectual disabilities who cannot or choose not to live with their family.** This program supports individuals to live as integral members of an alternative family setting, under the care of an approved Family Home Provider. **Maintaining relationships with natural families is encouraged, and placements are monitored by a social worker** to ensure all needs are met."
Cost: **not published.** MCCSS-funded.

##### S234. Empower Simcoe — Purchased Services / fee-for-service catalogue — **PHONE**
> **Exact question:** *"What does each Purchased Services programme cost now, and can I pay with Passport or Special Services at Home? The website lists the programmes but no longer shows prices."*
> **Number:** **705‑726‑9082** (or `feeforservice@empowersimcoe.ca`).

1–2. `empowersimcoe.ca/purchased-services/` — **403 to curl, 200 LOADED-OK in a driven Chrome tab**, 2026-08-20.
3. **Locations** — the live catalogue names Barrie and Orillia repeatedly: Youth Link "Location: **Barrie / Orillia**"; Summer Adventures Camp "Location: **Orillia, Barrie and Innisfil**"; Experience, Socialize & Connect "Where: **Barrie**".
4. **Eligibility** — catalogue framing only, as the register said. The routing sentence is the valuable part and it is confirmed verbatim: > "**Empower Simcoe is pleased to begin offering Purchased Services to our community. This means that people supported can access valuable learning and recreational opportunities with the direct funding they receive, which can include either the Ministry of Community and Social Services (Passport) or the Ministry of Child and Youth Services (Special Services At Home).**" ✅ — that sentence alone is shippable, and it is the answer to "what can I actually spend Passport money on".
5. **Contact** — `feeforservice@empowersimcoe.ca`; 40 Fraser Court, Barrie.
6. **Current operation** — live catalogue with a marketplace link. ✅

🔴 **The prices are gone.** The page carries **zero dollar amounts** as of 2026-08-20 (method: regex scan for `$` over the full 5,238-character rendered text in a driven Chrome tab — **0 matches**). The register's figures (Cooking Up Capability $600 · Skills to Thrive $400 · Grow Your Own Way $400 · Ex-Press Yourself $300 · Let's Socialize $150) came from third-party `connectability.ca` listings and a marketplace REST endpoint, **not** from this page — and the register already flagged the third-party dates as possibly stale.
**Also the programme list has changed.** Today's catalogue leads with **CIRCLES PROGRAM** ("A 6-week social skills program that teaches youth about personal boundaries and healthy relationships … Dates: TBA"), which is not in the register at all; and Youth Link now reads "Dates: September – June, Ages: 14‑18 (High School aged)".

**Ship the routing sentence and the programme names with their locations and ages. Do not ship prices from a third-party listing when the operator has stopped publishing them.** One call fixes it.

##### S256. Waypoint Centre for Mental Health Care — Community Consultation Service, Dual Diagnosis — **BUILD-PROGRAM**
1–2. `waypointcentre.ca/services/community-consultation-service-dual-diagnosis` **200 LOADED-OK**.
3. **Catchment** — ⚠ **the programme page publishes no catchment.** The register recorded "North Simcoe Muskoka; based in Midland"; what the page states is the **location**: > "The hours of operation are **Monday to Friday from 8 a.m. to 4 p.m.** at the **Community Health Hub (287 Bayshore Dr., Midland)**. Services are also available virtually or by telephone." Waypoint's own service list elsewhere is NSM-framed ("North Simcoe Youth Wellness Hub", "North Simcoe Muskoka Specialized Geriatric Services"). **Grain warning for a family in Bradford, Alliston or Tottenham: North Simcoe Muskoka does not include them** — they sit on the Central side of the Hwy-89 line. State the location and the virtual option; do not assert a county-wide catchment the source does not give.
4. **Eligibility**, verbatim: > "**Program Eligibility — Individuals who are 16 years of age and older who have a mental health diagnosis, in addition to a diagnosis of intellectual/developmental disability and/or Autism Spectrum Disorder and who are experiencing significant adaptive/behavioural challenges. This program is specifically for individuals with an identified dual diagnosis.**" ✅ unusually precise.
5. **Route and contact**, verbatim: > "**Referrals to CCS-DD must be completed by a primary care provider using the Waypoint Referral Form.** Completed referral forms need to be submitted to Waypoint's Central Intake department … or contact Central Intake at **705‑549‑3181 ext. 2308**." Programme: **705‑549‑3181 ext. 2442**, fax **705‑526‑2426**.
6. **Current operation** — published current hours and a live central-intake route; the register's flag (no explicit date stamp) stands. Currency: MEDIUM-HIGH.

**A safety clause the register did not carry**, verbatim: > "**Please Note: CCS-DD is not a crisis service.** If an individual is in need of immediate assistance, please access the following crisis supports: **Canadian Mental Health Association Crisis Line: 705‑728‑5044** · Call or text **9‑8‑8** for the Suicide Crisis Helpline · 9‑1‑1 · Visit the nearest emergency department."

Honest phrasing: *"For someone 16 or over who has both a mental health diagnosis and a developmental disability or autism, Waypoint runs a specialist consultation service out of Midland. **You can't refer yourself** — it has to come from your family doctor or nurse practitioner on Waypoint's referral form. And it isn't a crisis service; in a crisis call 705‑728‑5044 or 9‑8‑8."*

##### S258. Enaahtig Healing Lodge — Simcoe County office contact — **BUILD-PROVIDER**
⚠ **A wording clarification first, because the record's title misleads.** S258 is titled "Simcoe County office — contact **CLOSED**". That reads as though the office had shut. It has not. The register's own rationale makes clear that "closed" means *the open question about the missing contact is now closed*. **Verified today: the office is open and publishing.**

1–2. `enaahtig.ca/locations` **200 LOADED-OK**, 2026-08-20.
3. **Catchment** — the operator's own label, verbatim: > "**Community Mental Health and Addictions Outreach Services - Simcoe County**".
4. **Eligibility** — as the parent record (concurrent disorders, child/youth mental health case management). Not restated on the locations page.
5. **Contact**, verbatim and complete: > "Community Mental Health and Addictions Outreach Services - Simcoe County · **334 West Street North, Orillia, ON L3V 5E3** · Office: **(705) 330‑4059** · Fax: (705) 330‑4067 · **Intake Coordinator 705‑330‑4059 ext. 130** · Email: **outreachintake@enaahtig.ca** · Program Manager Phone: 705‑330‑4049 ext. 124 · Email: outreachpm@enaahtig.ca" Also live on the same page: **Miikanaake Justice Program**, Community Justice Centre, 184 Pillsbury Dr, Midland ON L4R 2S7, 249‑388‑2990, justicepm@enaahtig.ca.
6. **Current operation** — Wix pages-sitemap `lastmod` **2026‑08‑18**, two days before this verification. ✅ Strongest currency stamp in the batch.

**No live alternative is needed — nothing is closed.** Ship the Orillia office with its direct intake extension and email.

##### S344. COPE Service Dogs (Barrie) — **BUILD-PROVIDER, with a major cost correction**
1. **Entity** — a registered charity, not a private trainer. `copedogs.org` **301 → `www.copedogs.org`, 200 LOADED-OK**.
2. **URLs** — `/` and `/programs/apply-for-a-dog/` both **200 LOADED-OK**; the apply page carries a machine stamp **2026‑07‑18T11:27:25‑04:00**.
3. **Catchment**, verbatim: > "**Geographic Eligibility: COPE serves applicants within a three-hour drive of our Barrie, Ontario office, and within Canada. We prioritize placements in Simcoe County and our operating areas.**"
4. **Eligibility and — the finding — the exclusions**, verbatim in full:
   > "**✅ What we provide** — Mobility Service dogs for people with physical disabilities · Facility dogs for teachers, counsellors, health & social care workers · Dogs trained to open doors, turn on lights, retrieve items, assist with dressing and more · Approximately 90 trained commands before placement · Ongoing support and a formal Partner Agreement"
   > "**❌ What we do not provide** — **Guide dogs for people who are blind or visually impaired** · **Hearing dogs for people who are deaf or hard of hearing** · **Seizure alert or response dogs** · **Diabetic alert dogs** · **Autism assistance dogs** · **Psychiatric service dogs (PTSD, depression, anxiety, etc.)**"
   > "Ideal for people who: **Use a wheelchair or have limited mobility** • Live within 3 hours of Barrie, Ontario • **Can commit to a two-week team training camp** • **Are applying personally, not through a family member**"
   The exclusion list is confirmed exactly as the register read it, and it is the more useful half — it tells everyone else to look elsewhere.
5. **Contact** — **705‑734‑COPE (705‑734‑2673)** · info@copedogs.org · PO Box 20035, Barrie ON L4M 6E9. Verified: > "Email info@copedogs.org or **call 705-734-2673** to request an application form."
6. **Current operation** — > "**Service Dog Applications — Now Open**"; page stamp 2026‑07‑18. ✅

🔴 **Cost: the register says "not captured". COPE now publishes a complete fee schedule, and it is substantial.** Verbatim:
> "Application fee **$100** — Non-refundable. Due with the completed application form.
> Interview fee **$100 + mileage** — Non-refundable. Due with the completed pre-interview form.
> Team Training deposit **$800** — Non-refundable. Due prior to attending Team Training.
> Team Training balance **$2,500** — Non-refundable. Due during Team Training."
> "The Team Training Fee is **$3,300 total** … **Applicants are responsible for their own travel and accommodation.**"

**That is $3,500 plus mileage plus two weeks of travel and accommodation, every dollar of it non-refundable.** Shipping this row with "cost: not captured" would have introduced a family to a service-dog route without telling them the price — the single fact most likely to determine whether they can use it.

**Waitlist**, verbatim: > "Please be aware that **wait lists can be significant, and we occasionally close our waiting list due to high application volumes.**"
**Training camp timing**, verbatim: > "the mandatory **two-week Client Training Camp**, held in **mid September**."

Honest phrasing: *"COPE in Barrie places mobility service dogs — for people who use a wheelchair or have limited mobility, within a three-hour drive. They do **not** place guide, hearing, seizure-alert, diabetic-alert, autism or psychiatric service dogs. The person who needs the dog has to apply themselves, not a family member. Budget for it: $100 to apply, $100 for the home interview plus mileage, and $3,300 for the mandatory two-week training camp, all non-refundable, plus your own travel and accommodation. The wait can be long and they sometimes close the list."*

##### S346. Borden Family Resource Centre (MFRC, CFB Borden) — **BUILD-PROVIDER, eligibility re-sourced**
1. **Entity** — real; CFMWS-operated MFRC at CFB Borden (Essa).
2. **URLs** — `cfmws.ca/borden/borden-family-resource-centre` **200 LOADED-OK**; `nsmhealthline.ca/…id=204476` **200 LOADED-OK**.
3. **Catchment** — nsmhealthline: > "**Area Served: Simcoe**". ⚠ Grain: nsmhealthline enumerates North Simcoe Muskoka. CFB Borden sits in **Essa**, which is on the NSM side; but the directory's "Simcoe" here should not be read as the whole county. The MFRC's own page publishes no geographic catchment.
4. **Eligibility** — 🔴 **the quote the brief asked me to verify is not on the MFRC's own page.** Method, 2026-08-20: full-text search of `cfmws.ca/borden/borden-family-resource-centre` returned **"immediate famil" → 0 hits** and **"eligible" → 0 hits**. The page's own framing is "**military connected families**" (5 occurrences). The eligibility sentence comes from the **nsmhealthline directory record**, last completely updated **May 15, 2026**, and in full it reads:
   > "**Eligibility / Target Population: Canadian Armed Forces members and their immediate families * DND civilian employees and their immediate families * others who provide direct support to the CAF and other consumers on a space availability basis**"
   **Answering the brief's question directly: neither veterans nor reservists are named.** Reservists are CAF members and so are arguably inside the first clause; **veterans are not mentioned anywhere in the published eligibility**, and the third clause ("others … on a space availability basis") is discretionary, not a right. Do not state that veterans are covered. → PHONE.
   The disability hook **is** on the MFRC's own page, verbatim, and it is confirmed: > "**Special Needs & Inclusion Support — Recognizing that the challenges of the military lifestyle can be amplified for families with individuals with special needs, the Centre offers information, support and referrals to assist families.**" ✅
5. **Contact**, verbatim from the page: > "Borden Family Resource Centre · **56 Gibraltar Road, Bldgs. E-123, PO Box 1000 Station Main, CFB Borden, Ontario, L0M 1C0** · **705‑424‑1200 ext. 3994** · **Monday to Friday 8:00 am to 4:30 pm**" · `bordenfamilyresourcecentre@gmail.com`. Named staff for the relevant functions: **Hilary Doner, Information Services Facilitator, 705‑424‑1200 x 270‑3994**; **Maude Jean Workman** and **Darby Briggs, Family Navigators**, 705‑424‑1200 ext. 270‑1304 / 270‑2046, `maude.jeanworkman@forces.gc.ca` / `darby.briggs@forces.gc.ca`. All confirmed today; the register's number and hours are right.
6. **Current operation** — live hiring notice on the page ("The Borden Family Resource Centre's Child Care Program is currently seeking…"); directory refresh 2026‑05‑15. ✅

This opens the military-family axis, structurally invisible to every prior area because none had a base. Honest phrasing: *"If you're a serving member's family posted to Borden and someone in the family has a disability, the Family Resource Centre is the body built for exactly that situation — information, support and referrals, at 705‑424‑1200 ext. 3994. Published eligibility covers CAF members and their immediate families and DND civilian employees and theirs; veterans aren't named, so ask."*

---

#### 7. Items that MOVED on verification

| Item | Register said | Verified today (2026-08-20) |
|---|---|---|
| **S058 E3 respite price** | "Fees are **$50** per day and **$50** per overnight stay" (cc.search211.ca, upd. Jan 9 2026) | E3's own page: "**$150 per day or $150 per overnight stay**" — **3× the register's figure** |
| **S344 COPE cost** | "COST: not captured" | Full published schedule: **$100 + $100 + mileage + $800 + $2,500 = $3,500**, all non-refundable, plus own travel and accommodation |
| **S033 / S061 BDB role** | "the **local delivery agent** for Ontario's Direct Funding" | BDB's own words: "**BDB supports** the Direct Funding Program … We work with individuals **through the qualifying process**", and it links out to the program's own site. Application support, **not** delivery |
| **S172 respite successor** | Catulpa is the successor route | The dead site's own host list names **two** Simcoe host agencies: "**Empower Simcoe · Catulpa Community Support Services**", with `familyreliefadmin@empowersimcoe.ca` and `catulparespite@catulpa.on.ca` |
| **S196 DSO TTY** | "our row carries … **NOT** the TTY number" | `loc_dso_central_east.notes` **already carries "TTY 905-898-1609"**. Only the office hours (Mon–Fri 8:30–4:30) are new |
| **S234 Empower prices** | Five programmes with published prices ($600/$400/$400/$300/$150) | **Zero dollar amounts on `/purchased-services/` today** (regex scan of the full rendered text). Prices were third-party/marketplace-sourced. Programme list has also changed — CIRCLES PROGRAM is new |
| **S181 vs S224 SCRCS offices** | S181: four offices (Midland, Alliston, Barrie, Bradford) | CLH's own page: "**Offices: Midland Alliston Barrie Bradford Collingwood Orillia**" — **six**. S224 is right, S181 is wrong |
| **S181/S224 `scrcs.ca`** | "CONNECT-FAILURE / ECONNREFUSED" | https confirmed dead both hosts (13:09:06Z), **but `http://www.scrcs.ca/` 302s to `https://www.clhmidland.on.ca/scrcs/`** — an http-only forwarder, not a dead domain |
| **S064 Alliston Lions** | Six tests HIGH, SHIP | Loan service **absent from the homepage** (0 hits for loan/cupboard/wheelchair); lives under `/category/health-welfare/`. Site © 2019, newest dated news May 2025. **No dated currency evidence.** Deposit and "no restrictions" are directory-only |
| **S062 Kerry's Place office** | "Barrie office — 80 Bradford St Unit 119" | **"Barrie" returns 0 hits on kerrysplace.org**; `/locations/barrie/` 404. Own Regional Directory gives **Newmarket** for Central Region. simcoe.ca gives **705**‑713‑6808; Kerry's own site gives **905**‑713‑6808 — one is a transposition |
| **S223 OSMH** | Two independent sources agree on phone | The County publishes **two different numbers** in one document: 705‑325‑2201 ext. 6753 **and** 705‑558‑2260. And **osmh.on.ca does not publish the service at all** (404 + absent from nav) |
| **S203 BISMS eligibility** | 16–65, ABI diagnosis, resident | Adds a hard gate the register missed: "**Valid Ontario Health Card**". Plus an exclusion: "**We do not have clinical services to assess, diagnose or treat concussion**" |
| **S203 BISMS address** | Conflict flagged (121 Wellington / 21 Essa) | **Conflict confirmed live on two pages today** — `/contact-us/` "121 Wellington Street West", `/faq/` "21 Essa Rd. Barrie, ON L4N 3K4". Still unresolved |
| **S203 BISMS currency** | "MOH-funded since 1992; current funder Ontario Health Central Region" | That is a statement, not dated evidence. Site footer reads **© 2024**; nothing on it is dated 2025 or 2026 |
| **S214 Empower Orillia address** | "given as BOTH 35 West Street and 4 King Street" | **Confirmed live, on the same page, two paragraphs apart.** Still unresolved — omit the Orillia street |
| **S178 Deaf Access address** | "one is stale" | **Both still live today** in the English and French footers of every page, with identical phones. Omit the street |
| **S186 CLH TAY Camp** | wp-json modified 2025-05-27, "maintained for the most recent camp season" | **"2026" returns 0 hits on the page.** The 2026 season is not evidenced. Ship without dates |
| **S065 CADS** | "Huronia Region Programs"; "$50 CADS membership" to participate | CADS publishes **no "Huronia Region"** — three named Simcoe sites. **$50 is stated as the *volunteer* membership fee.** And a waitlist the register omitted: "**on-going waitlist, as do all programs** … contact the Program Director **before purchasing a membership**" |
| **S065 CADS season** | n/a | Published season is **January 2026** — the one just past. 2026/27 not evidenced |
| **S054/S056 ILS** | eligibility from cc.search211.ca | **Both confirmed from ILS's own pages, and richer** — S056 has nine clauses, not five, plus two exclusions (no LTC/hospital settings; not eligible if an insurer already funds attendant care). S054 adds "not available to individuals already receiving government-funded … homemaking" |
| **S055 ILS Assisted Living** | separate program, six tests HIGH | **No page exists** — `/programs/assisted-living-services/` 404, absent from the site's 41-page wp-json index. ILS's own words: the assessment offers "**either** assisted living support **or** personal support" — one door, not two |
| **S053 ILS contact** | intake 705-817-8300 | **Not published anywhere on ilssimcoe.ca.** Own site gives 705‑737‑3263 and a **TTY 705‑737‑3242** the register did not carry, plus seven locations incl. **125 Fittons Rd, Orillia** |
| **S190 CBHS** | Simcoe line 1-888-577-6955 (from ysanetwork.ca) | **New independent municipal leg**: the County of Simcoe publishes "Centre for Behaviour Health Sciences, Mackenzie Health — **705‑728‑9143**" |
| **S256 Waypoint** | "North Simcoe Muskoka; based in Midland" | The programme page publishes **no catchment**, only a location (287 Bayshore Dr., Midland) plus virtual/telephone. Adds: Central Intake **ext. 2308**, and "**CCS-DD is not a crisis service**" with named crisis alternatives |
| **S258 Enaahtig** | title reads "contact **CLOSED**" | **The office is open.** 334 West Street North, Orillia; (705) 330‑4059; intake ext. 130. Wix sitemap `lastmod` **2026‑08‑18** |
| **S197 CNSC currency** | "none dated on the page — flagged" | Confirmed and worse: newest dated artefact on the entire site is "**Annual Report 2020-21**". Also `/about-us/` **301s to `/about-us-2/`** |
| **S171–S175 Catulpa** | Webflow "Last Published: Wed Aug 05 2026" | **Republished Wed Aug 19 2026 20:18:19 GMT** — one day before verification. All quotes re-confirmed verbatim |
| **S346 Borden MFRC eligibility** | quoted as if from cfmws.ca | **Not on the MFRC page** ("immediate famil" and "eligible" → 0 hits). It is the **nsmhealthline** record (upd. May 15 2026). Full text adds DND civilian employees and a discretionary space-available clause. **Veterans are not named** |
| **`loc_ysan` refresh flag** | "no published contact; © 2022 footer; still operating?" | **Operating.** Publishes `OAPintake@ctnsy.ca`, **1‑866‑377‑0286 ext. 200** and a form. Our row's `phone` field is empty — fill it |
| **`loc_karis` Orillia** | n/a | Orillia is served by Karis's **North** district (North Bay office, 705‑789‑1725), not the Central district that covers the rest of Simcoe |
| **`loc_ctn_simcoe_york` catchment** | 16 Simcoe members + 9 York | CTN's own text is **wider**: "York Region and Simcoe County, **as well as Central and West Toronto, Dufferin, Halton, Peel, Waterloo and Wellington**" |
| **`loc_kinark_central_east`** | phone 1-800-283-3377 | Kinark publishes a **Simcoe-specific crisis line: 1‑844‑417‑1945** (Mon–Fri 9–9, Sat/Sun 9–5), plus CYMH intake 1‑888‑454‑6275. Barrie street address **still unpublished** (`/locations/` 404) |
| **`loc_catulpa_passport`** | n/a | New operational deadline on Catulpa's Passport page: "**All claims up to and including March 31, 2026 must be submitted by March 31, 2027!**" |

---

#### 8. PHONE ledger

| # | Who | Number | Exact question |
|---|---|---|---|
| 1 | **Alliston Lions Club** — Health & Welfare Committee | **705‑435‑4012, press 2** | *"Does the Health and Welfare Committee still lend wheelchairs, walkers and bathroom equipment? What deposit do you take, and how do I book an appointment?"* |
| 2 | **Deaf Access Simcoe Muskoka** | **(705) 728‑3577** (TTY 705‑728‑3599) | *"Your website shows two Barrie addresses — 11 Victoria Street Suite 214 and 20 Anne St. South Unit 9. Which one do people come to?"* |
| 3 | **Brain Injury Services Muskoka Simcoe** | **705‑734‑2178** | *"Your contact page says 121 Wellington Street West and your FAQ says 21 Essa Rd. Which is the main office?"* |
| 4 | **Empower Simcoe** — Respite Coordinator | **705‑726‑9082 ext. 2259** | *"What is the current daily rate for Residential Respite and what area does it cover? And is your Orillia day site at 35 West Street or 4 King Street — your website says both."* |
| 5 | **Empower Simcoe** — Purchased Services | **705‑726‑9082** / `feeforservice@empowersimcoe.ca` | *"What does each Purchased Services programme cost now, and can I pay with Passport or Special Services at Home? Your site lists the programmes but no longer shows prices."* |
| 6 | **Orillia Soldiers' Memorial Hospital** — Children's Therapy | **705‑325‑2201 ext. 6753** (alt. **705‑558‑2260**) | *"The County lists two numbers for Children's Therapy Services — 705‑325‑2201 ext. 6753 and 705‑558‑2260. Which one do families call, and do all intakes still go through CTN on 1‑866‑377‑0286?"* |
| 7 | **Borden Family Resource Centre** | **705‑424‑1200 ext. 3994** | *"Can a veteran's family or a reservist's family use Special Needs & Inclusion Support? And when a family is posted in, does the Centre help with the fact that provincial waitlist positions don't transfer between provinces — do you hold that knowledge or refer it out?"* — the second half is the depth question flagged for the ledger. |
| 8 | **Kerry's Place Autism Services** | **1‑833‑775‑3779** | *"Do you have a Simcoe office, and where? And is the local number 905‑713‑6808 or 705‑713‑6808 — the County lists one and your site lists the other."* |
| 9 | **Independent Living Services Simcoe County** | **705‑737‑3263** (TTY 705‑737‑3242) | *"Is 705‑817‑8300 still the intake line? Is there a fee for Personal Support Services? And is Assisted Living a separate program from Personal Support, or one assessment?"* |
| 10 | **CADS Snow Valley** — Ian Duff | `snowvalley@cadsontario.ca` (no public phone) | *"Are the Simcoe programmes running for the 2026/27 season, what does a student pay, and how long is the wait?"* |

---

## §1D. Cluster D — Francophone · SEAC/associations · institutions-as-providers · the library axis

### VERIFIER D — Francophone · SEAC/association · institution-as-provider · library axes

**Verified 2026-08-20.** 37 candidates, all proposed SHIP. Every URL below was loaded on 2026-08-20 and its **body inspected** (no status was taken from a header alone). Method per URL is named where it mattered.

---

#### 1. Verdict summary

| Verdict | n | Items |
|---|---|---|
| **BUILD-PROGRAM** | 28 | S252, S253, S278, S260, S261, S292, S293, S295, S296, S309, S310, S312, S316, S317, S318, S319, S320, S321, S322, S323, S324, S325, S326, S328, S329, S331, S332, S333 |
| **BUILD-PROVIDER** | 5 | S277, S259, S262, S264, S297 |
| **DEPTH-EDIT** | 3 | S283 (→ `loc_autism_ontario`), S284 (→ `loc_oh_athome_nsm`), S289 (→ the carried/pooled Simcoe early-intervention rows) |
| **PHONE** (ships the moment the call lands; route not statable today) | 1 | S345 |
| REJECT | 0 | — |
| OPEN | 0 | — |

**Sub-claims rejected inside otherwise-shipping rows:** 4 (S296 operator, S296 ongoing cost, S323 digital-membership framing, S292/S293 "8 years of age or older" as quoted eligibility). Detailed in §4 and §7.

---

#### 2. URL load-status table — all statuses as at 2026-08-20

**Blocked ≠ dead.** Every 403/interstitial below is bot-blocking with a working route named; none is a dead service.

| # | URL | Status 2026-08-20 | Method / note |
|---|---|---|---|
| S252a | `https://lacle.ca/enfance-famille/sej/` | **200 LOADED-OK** | curl-UA, body read |
| S252b | `https://lacle.ca/enfance-famille/sej/services-offerts/` | **200 LOADED-OK** | curl-UA — **not previously cited; carries the real eligibility prose** |
| S252c | `https://lacle.ca/enfance-famille/sej/comment-sinscrire/` | **200 LOADED-OK** | curl-UA |
| S252d | `https://lacle.ca/enfance-famille/sej/faq/` | **200 LOADED-OK** | curl-UA |
| S253a | `https://lacle.ca/enfance-famille/onyva/sante-mentale-infantile/` | **200 LOADED-OK** | curl-UA |
| S253b | `https://lacle.ca/wp-content/uploads/2025/05/Guide-de-lutilisateur.pdf` | **200 LOADED-OK** (1,228,798 B, 24 pp) | pypdf — **names the owning committee** |
| S253c | `https://lacle.ca/wp-content/uploads/2025/05/Parcours-en-sante-mentale.pdf` | **200 LOADED-OK** (772,959 B, 1 p) | pypdf |
| REG | `https://www.ontario.ca/laws/regulation/930398` | **200 via r.jina.ai — body verified**; **direct curl-UA = 200 but JS-shell only (1,681 chars of text, no Schedule)**; WebFetch returns no document | e-Laws requires JS; jina is the working route. **Not a fake-200: the Schedule text is present and ¶35.0.2 read in full.** |
| S277a | `https://www.chigamik.ca/fr/a-notre-sujet/devenez-client` | **200 LOADED-OK** | curl-UA |
| S277b | `https://www.chigamik.ca/fr/a-notre-sujet/accreditations-certifications` | **200 LOADED-OK** | curl-UA (WP `modified` 2023-03-25) |
| S278a | `https://www.chigamik.ca/fr/services/allied-health/navigation-du-systeme-en-francais` | **200 LOADED-OK** | curl-UA |
| S278b | `https://www.chigamik.ca/wp-content/uploads/French-Language-System-external-referral-form-final-_ENG.pdf` | **200 LOADED-OK** (94,215 B) | pypdf — **resolves the name drift AND the extension** |
| — | `…French-Language-System-external-referral-form-final-_FR.pdf` | **404** | probed; **no French version of the French-service referral form exists at the obvious path** |
| S259a | `https://ldays.org/about-us/` | **200 LOADED-OK** | curl-UA |
| S259b | `https://ldays.org/programs/` | **200 LOADED-OK** | curl-UA |
| S259c | `https://ldays.org/psyched-assesments/` | **200 LOADED-OK** | curl-UA — **the assessment-funding answer** |
| S259d | `https://ldays.org/resources/` | **200 LOADED-OK** | curl-UA — bursary landing |
| S259e | `https://ldays.org/bursary-2025-open/` | **200 LOADED-OK** | curl-UA — **full published bursary mechanics** |
| S259f | `https://form-can.keela.co/dr-beverley-lee-foundation-bursary-application-form` | **200 but BODY EMPTY to a fetcher** (1,765 B JS SPA) | not a citation; the mechanics live on S259e |
| S259g | `https://www.ementalhealth.ca/index.php?m=record&ID=103171` | **200 via r.jina.ai** | **registry, self-updatable ("Update Your Listing") — not currency evidence** |
| S260a | `https://www.dsasc.ca/bursaries.html` | **200 LOADED-OK** | curl-UA |
| S262a | `https://www.dsasc.ca/` | **200 LOADED-OK** | curl-UA |
| S262b | `https://www.dsasc.ca/join-us.html` | **200 LOADED-OK** | curl-UA — **membership fee + waiver** |
| S262c | `https://www.dsasc.ca/contact-us.html` | **200 LOADED-OK** | curl-UA — **address moved** |
| S262d | `https://www.dsasc.ca/young-adults-day-program.html` | **200 LOADED-OK** | curl-UA |
| S262e | `https://www.dsasc.ca/about-us.html` | **200 LOADED-OK** | curl-UA |
| S264a | `https://www.nsmhealthline.ca/displayservice.aspx?id=205171` | **200 LOADED-OK** | curl-UA — **registry; "last completely updated October 2, 2025" is a registry maintenance date, not currency** |
| S264b | `https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences-for-adults/york-simcoe-brain-injury-services/york-simcoe-brain-injury-services` | **200 LOADED-OK** | curl-UA — **the operator's own page; corrects the catchment** |
| — | `https://www.mackenziehealth.ca/en/our-services/york-simcoe-brain-injury-services.aspx` | **404** | old `/en/*.aspx` path family retired (site relaunch), **not a discontinued service** |
| S292a | `https://southsimcoe.specialolympicsontario.ca/` | **200 LOADED-OK** | curl-UA |
| S293a | `https://orillia.specialolympicsontario.ca/` | **200 LOADED-OK** | curl-UA |
| S293b | `https://orillia.specialolympicsontario.ca/registration` | **200 LOADED-OK** | curl-UA |
| — | `https://orillia.specialolympicsontario.ca/contact-us` | **404** | linked from the site's own nav |
| S292/3c | `https://www1.specialolympicsontario.com/districts/central-ontario/` | **200 LOADED-OK** | curl-UA — **operator's own site, news-fresh to 2026-08-15** |
| S295a | `https://barriepolice.ca/safety/vulnerable-person-registry/` | **200 LOADED-OK, 301 → `https://www.barriepolice.ca/…`** | curl-UA. **The register's "403 to WebFetch" no longer reproduces with a browser UA — bot-block, confirmed not death.** |
| S296a | `https://alzheimer.ca/simcoecounty/en/node/3783` | **200 LOADED-OK** | curl-UA |
| S296b | `https://barriepolice.ca/safety/project-lifesaver/` | **200 LOADED-OK, 301 → `www.`** | curl-UA |
| S296c | `http://www.projectlifesaversimcoe.ca` | **301 → `https://assc.akaraisin.com/ui/plssimcoe`; that page returns 200 (248,751 B) but renders NO text to a fetcher** | JS SPA. **Domain alive, unusable as a citation.** |
| S297a | `https://cmhastarttalking.ca/adult-services/court-support-and-diversion/` | **200 LOADED-OK** | curl-UA |
| S297b | `https://cmhastarttalking.ca/adult-services/` | **200 LOADED-OK** | curl-UA |
| S309a | `https://barriebaseball.com/challenger-baseball-2/` | **200 LOADED-OK** | curl-UA |
| S310a | `https://www.georgiancollege.ca/academics/full-time-programs/community-integration-through-co-operative-education-cice/` | **200 LOADED-OK** | curl-UA |
| S312a | `https://matthewshospice.ca/` | **DEAD — NXDOMAIN** (`dig` status NXDOMAIN, 0 answers; curl exit code 000) | **NOT a 301. See §5.** |
| S312b | `https://matthews.house/` | **200 LOADED-OK, 301 → `https://www.matthews.house/`** | curl-UA |
| S312c | `https://www.matthews.house/memory-care-dementia-day-program` | **200 LOADED-OK** | curl-UA |
| S345a | `https://scdsb.on.ca/inclusiverecreationprograms` | **404** (301s to `www.scdsb.on.ca/cms/one.aspx?pageId=12878907`, which serves a 404 body) | **confirmed dead today; this is the URL printed on all three seasonal pages** |
| S345b | `https://www.scdsb.on.ca/elementary/special_education` | **200 LOADED-OK** | curl-UA — **contains no link to the inclusive-recreation programme** |
| S345c | `https://www.scdsb.on.ca/news/current_news/2026_summer_social_skills_programs` | **200 LOADED-OK** (posted 06/05/2026) | curl-UA |
| S345d | `https://www.scdsb.on.ca/news/current_news/inclusive_recreation_-_spring_2026` | **200 LOADED-OK** (posted 03/13/2026) | curl-UA |
| S345e | `https://www.scdsb.on.ca/news/current_news/fall_2025_inclusive_recreation_programs` | **200 LOADED-OK** (posted 09/29/2025) | curl-UA |
| S289a | `https://www.clhmidland.on.ca/wp-content/uploads/Guide-des-parents-…-de-Simcoe.pdf` | **200 LOADED-OK** (1,128,488 B, 32 pp) | pypdf |
| S316a | `https://www.barrielibrary.ca/services/visiting-library-service` | **200 LOADED-OK** | curl-UA |
| S316b | `https://www.barrielibrary.ca/get-a-card` | **200, 301 → `/about-bpl/get-a-card`** | canonical path changed |
| S317a | `https://www.barrielibrary.ca/borrow/library-of-things/sensory-support-kits` | **200 LOADED-OK** | curl-UA |
| S318a | `https://www.barrielibrary.ca/about-bpl/accessibility` | **200 LOADED-OK** | curl-UA |
| S319a/S320a/S321a | `https://midlandlibrary.com/*` | **403 BLOCKED to curl-UA (Cloudflare "Just a moment…", 5,642 B); `wp-json` also 403; r.jina.ai returns a FAKE 200 carrying the interstitial** | **UNBLOCKED in a real browser (Chrome MCP) on the second navigation — no CAPTCHA was presented or solved. Full body read.** Blocked, **not dead**. |
| S319b | `https://midlandlibrary.com/membership/` | **301 → `/memberships-general-services/`**, then browser-LOADED-OK | catchment page moved |
| S322a | `https://www.orilliapubliclibrary.ca/services/visiting-library-service/` | **200 LOADED-OK** | curl-UA |
| S323a | `https://www.orilliapubliclibrary.ca/about-us/accessibility/` | **200 LOADED-OK** | curl-UA |
| S323b | `https://www.orilliapubliclibrary.ca/about-us/digital-memberships/` | **200 LOADED-OK — but the page has been REWRITTEN** | see §7 |
| S322b | `https://www.orilliapubliclibrary.ca/about-us/library-memberships/` | **200 LOADED-OK** | curl-UA |
| S324a | `https://www.innisfilidealab.ca/sensory-room/` | **200 LOADED-OK** | curl-UA |
| S325a | `https://www.innisfilidealab.ca/accessibility-at-the-library/` | **200 LOADED-OK** | curl-UA |
| S326a | `https://www.innisfilidealab.ca/cela/` | **200 LOADED-OK** | curl-UA |
| S328a | `https://bradford.library.on.ca/iguana/www.main.cls?p=da956636-…&v=f5741f77-…` | **200 LOADED-OK to curl-UA** (67,791 B) | **register said browser-only; it is fetchable today** |
| S329a | `https://bradford.library.on.ca/iguana/www.main.cls?surl=accessibility` | **200 LOADED-OK to curl-UA** (55,147 B) | same |
| S331a | `https://collingwoodpubliclibrary.ca/about/accessibility` | **200 LOADED-OK** | curl-UA |
| S332a | `https://wasagabeachpubliclibrary.ca/accessibility/` | **200 LOADED-OK** | curl-UA |
| S332b | `https://wasagabeachpubliclibrary.ca/contact-us/` | **200 LOADED-OK** | curl-UA — **closes the contact gap** |
| S333a | `https://ntpl.ca/your-library/accessibility/` | **200 LOADED-OK** | curl-UA (an "enable JavaScript" string trips a naive interstitial grep; the real body is present) |
| S333b | `https://ntpl.ca/your-library/library-services/` | **200 LOADED-OK** | curl-UA |

---

#### 3. ⚑ THE CHIGAMIK SPEC — the ADJ-15 condition, actioned

**The condition:** the regulation paragraph must be quoted in the build spec so a later session can re-judge the scope call without leaving the record. It is now quoted, and it was **re-confirmed against the live consolidated regulation on 2026-08-20.**

##### 3a. The regulation, confirmed live

Source: **O. Reg. 398/93, DESIGNATION OF PUBLIC SERVICE AGENCIES**, made under the *French Language Services Act*, at `https://www.ontario.ca/laws/regulation/930398`.

**Method, stated because it matters:** a direct curl with a browser user-agent returns HTTP 200 but only a **JavaScript shell** — 1,681 characters of text reading *"e-Laws needs JavaScript to function properly"*, with **no Schedule content at all**. WebFetch returns no document. The **working route is `r.jina.ai`**, which returned the full 64,914-byte consolidated Schedule; "Chigamik" appears exactly once, and the surrounding paragraphs (¶35, ¶35.0.1, ¶35.1, ¶36) were read to confirm the paragraph is in situ and not an artefact. **This is a real body read, not a fake 200.**

**¶35.0.2, verbatim:**

> **35.0.2** Centre de santé communautaire Chigamik Community Health Centre in respect of the following programs carried out on behalf of the Ministry of Health:
>
> i. Primary Care Services.
>
> ii. Community Outreach, French Language System Navigation, Mental Health and Addictions Counselling, Physiotherapy and Nutrition Services.
>
> iii. Administration and Management.

**Currency of the consolidation:** the amending-instrument citations in the consolidated text run to **O. Reg. 181/25 and O. Reg. 332/25** — i.e. the consolidation is amended through 2025, matching the register's claim. (The e-Laws "currency date" banner is rendered client-side and does not survive the jina route; the 2025 citations inside the text are the evidence I can stand behind.)

**Scope note for a later re-judge — the whole point of the condition.** The designation is *programme-scoped, not organisation-scoped*: it names five clinical/community programme families plus administration. **French Language System Navigation is designated in its own right.** So the row's hook is statutory, not inferred: navigation is the designated service; the disability hook is the population navigated for, on the same footing as the carried 211 bodies (ADJ-15's class rule). A session that wants to narrow the scope call can do so against the paragraph above without re-fetching anything.

##### 3b. The catchment rule that carries the row — confirmed in Chigamik's own French

`https://www.chigamik.ca/fr/a-notre-sujet/devenez-client`, loaded 2026-08-20, under *"Critères d'admissibilité aux services de soins primaires — Pour être admissible aux services de soins primaires chez CHIGAMIK, vous devez :"*

> Habiter dans la zone de service qui comprend Midland, Penetanguishene, le canton de Tiny ou le canton de Tay.

> **Si vous préférez recevoir les services en français ou que vous en avez besoin, vous devez habiter dans la zone de service ou dans la plus vaste région de Simcoe Muskoka.**

A third line, **not in the register and worth carrying**, applies the same widening to Indigenous residents:

> Si vous vous identifiez en tant que personne des Premières nations, Métis, Inuit, ou autochtone urbain, vous devez habiter dans la zone de service ou dans la plus vaste région de Simcoe Muskoka.

**Grain, stated:** the anglophone catchment is four north-Simcoe municipalities. The francophone (and Indigenous) catchment is **the whole of Simcoe Muskoka**. **A Barrie or Orillia francophone family IS in catchment.** The spec must carry this as a routing fact — it is the single thing a caregiver cannot get anywhere else, and it is invisible on any finder or directory.

⚠ **Boundary the build must not blur:** the quoted criteria are headed *"soins de santé primaires"* (primary care). The widened francophone catchment is stated inside the primary-care eligibility block. The *community programmes* are separately and unconditionally open — `"Nul besoin d'être client inscrit de Chigamik pour participer aux programmes gratuits — tous sont les bienvenus!"` — and the *navigation service* states its own geography (§3c). Do not paste the Simcoe-Muskoka widening onto every Chigamik service without saying which one it governs.

##### 3c. Designation corroborated by the agency itself

`…/accreditations-certifications`, loaded 2026-08-20:

> Chigamik est un organisme désigné pour les services en français

> Chigamik est heureux d'annoncer qu'il a reçu la désignation des services en français du gouvernement de l'Ontario. Grâce à la désignation, les francophones de Simcoe Nord Muskoka ont accès aux services et aux programmes de soins de santé de qualité à Chigamik, dans la langue de leur choix.

The agency's own designated-service list (7 items) is **not identical to the regulation's list** — quote both sides:

| O. Reg. 398/93 ¶35.0.2 (ii) | Chigamik's own page |
|---|---|
| Community Outreach · French Language System Navigation · Mental Health and Addictions Counselling · Physiotherapy · Nutrition Services (+ (i) Primary Care, (iii) Administration and Management) | Soins de santé primaires · Services de diététiste · **Programmes d'éducation sur le diabète** · Services de santé mentale · Physiothérapie · **Navigation des services de santé en français** · **Programmes de promotion de la santé** |

The agency's list adds diabetes education and health promotion and drops Community Outreach/Administration. **The regulation governs.** Carry the regulation's list; note the agency's wording is looser.

⚠ This page's WP `modified` is **2023-03-25** — not fresh. Currency for the organisation comes from elsewhere on the same site (below).

##### 3d. Currency (test 6) — dated 2026-08-20

WP `modified` timestamps pulled live from `chigamik.ca/fr/wp-json/wp/v2/pages` (39 pages), freshest first: **`carrefour-sante-communautaire-2` 2026-08-18**, `conseil-dadministration` 2026-08-12, `experience-des-clients-et-des-visiteurs` 2026-08-10, `bulletins-de-nouvelles` 2026-07-31, `carrieres` 2026-07-30. The organisation is unambiguously operating. **The FLSA designation is a statutory fact and does not depend on page freshness.**

##### 3e. Contact (test 5)

287, promenade Bayshore, Midland ON L4R 0H1 · **705-527-4154** · fax 705.526.2870. Hours published on the FR site: Mon 8h30–16h, Tue–Thu 8h30–19h30, Fri 8h30–16h, closed 12h–13h daily, closed Sat/Sun.

---

#### 4. Per-candidate findings

##### S252. La Clé — Service d'aide pour les enfants et les jeunes (SEJ) — **BUILD-PROGRAM**

1. **Entity** — real. La Clé d'la Baie en Huronie, the francophone community body for Simcoe, head office Penetanguishene, satellite Barrie. Independently corroborated as a named referral point in the County's own French early-intervention guide (S289) and in the SickKids-edited pathway map (S253).
2. **URLs, 2026-08-20** — S252a/b/c/d all **200 LOADED-OK**, bodies read.
3. **Catchment** — confirmed verbatim, at county grain:
   > La Clé offre des services de santé mentale aux enfants et aux jeunes **du comté de Simcoe** jusqu'à l'âge de 18 ans.

   Plus a delivery fact **not in the register**:
   > Nous offrons des services dans **toutes les écoles francophones du comté de Simcoe**.

   Offices: Penetanguishene (63, rue Main) and Barrie (2, promenade Marsellus).
4. **In-population, quoted** — the register's hook was the generic landing sentence. **The real eligibility prose is on `/services-offerts/`, which the register did not cite**, and it is far stronger — it names ADHD:
   > Notre service francophone travaille en étroite collaboration avec les parents, les écoles et les organismes communautaires pour soutenir les enfants et les jeunes qui présentent des **difficultés légères ou modérées en santé mentale** tel que : Estime de soi · Gestion des émotions · Problèmes de comportement · Problèmes d'habileté sociale · Dépression · Anxiété · **TDA/H** · Stress

   ⚠ **The gate is "légères ou modérées" — mild-to-moderate only.** That exclusion must ship with the row; a family in crisis is not the population.
5. **Contact/route** — `serviceenfance@lacle.ca`; head office 705 549-3116; Barrie 705 725-9755. Route, verbatim:
   > Si tu es âgé de **16 ans ou plus**, tu peux communiquer directement avec nous au **705 549-3116, poste 7162**. Un intervenant te contactera pour faire l'évaluation initiale des besoins.

   Under 16 → the downloadable *"Formulaire de référence"*. Toll-free **1 877 316-6449** confirmed in S289's PDF.
6. **Currency** — sibling pages carry WP `modified` 2026-08-06 / 08-11 / 08-14; site footer © 2026.

**Cost — MOVED.** Register: *"the stress workshops are stated 'gratuits' (free); the rest is not priced."* Today the whole service is priced, twice:
> Ce service est **gratuit et confidentiel**.
> Doit-on payer pour obtenir les services de santé mentale jeunesse de La Clé ? **Non, nos services sont entièrement gratuits.**

**Operational layer worth carrying** (all from the live FAQ): year-round, no summer break; sessions need not happen at school (*"notre bureau, des centres communautaires, dans les bibliothèques, les bureaux de New Path"*); the child may request the worker's gender, at the cost of a longer wait; parent support exists **only** where the child is already a client, and otherwise *"Nous pourrons référer les parents … vers une ressource appropriée du comté de Simcoe."* Funder: MCCSS.

---

##### S253. Parcours en santé mentale des nourrissons et des jeunes enfants du comté de Simcoe — **BUILD-PROGRAM** (probe: **upgraded, not downgraded**)

The probe asked: verify it is a live pathway with a **named lead organisation**, or downgrade it. **It is live and the owner is named** — not on the web page, but in the pathway's own published guide, which I loaded today.

1. **Entity** — real, dated, and owned. From `Guide-de-lutilisateur.pdf` (24 pp, loaded 2026-08-20, **"VERSION : MARS 2025"**), the implementation table names the owner:
   > **Comité de la mise en œuvre du comté de Simcoe (SCIC)** : Groupe de base de dirigeants de partenaires communautaires … • **Diriger la planification, l'élaboration et la mise en œuvre des parcours en santé mentale des nourrissons et des jeunes enfants.**

   And the guide's *Coordonnées* page names two co-chairs with their agencies:
   > **Kristina Polson** … Coprésidente du comité de mise en œuvre du comté de Simcoe · Gestionnaire des services aux enfants et aux jeunes · **Connexions familiales de Simcoe Muskoka**
   > **Christine VanderByl** … Coprésidente … Directrice générale · **EarlyON Child and Family Centre – Simcoe North**

   The pathway map PDF is stamped **"Édité par SickKids : Février 2025"**.
   ⚠ **Recommendation:** carry the two **organisations** (Family Connexions of Simcoe Muskoka; EarlyON Simcoe North) as the owners. Do not publish the two personal names — the guide is 17 months old and staff move; the names are recorded here so a later session need not re-derive them.
2. **URLs** — S253a/b/c all **200 LOADED-OK** 2026-08-20.
3. **Catchment** — County of Simcoe. Verbatim: *"Les principaux organismes **du comté de Simcoe** … se sont associés au programme de promotion de la santé mentale des nourrissons et des jeunes enfants du **SickKids** afin de créer un parcours des soins pour les nourrissons et les jeunes enfants de **0 à 3,8 ans**."*
4. **In-population, quoted** — confirmed verbatim: *"les problèmes de santé mentale ou les troubles du développement socio-affectif chez les nourrissons et les tout-petits peuvent augmenter leur risque…"*; domain defined as *"exprimer et réguler ses émotions; nouer des relations étroites et sécurisantes; explorer son environnement."* Screening instrument named on the map: **ASQ-3 / ASQ:SE-2**, plus a *Plan de soutien au développement (PSD)*.
5. **Contact / two-language route** — confirmed verbatim on the live page and again on the map:
   > Pour obtenir un aiguillage vers un service **en français**, appelez **La Clé** au **705 549-3116, poste 7162**.
   > Pour obtenir un aiguillage vers un service **en anglais**, appelez le programme « Bébés en santé, enfants en santé » au **705 721-7520, poste 6850**.

   The map adds a third named entry point: **Connexions familiales de Simcoe Muskoka**, which completes the ASQ/PSD in-house or refers.
6. **Currency** — page WP `modified` 2025-10-07; guide version March 2025; map edited Feb 2025; both PDFs live today. A second pathway (ages 3.9–6) is stated as in development.

**Why this is not only a francophone row:** the English referral line is **Healthy Babies Healthy Children (SMDHU)**, published on a francophone agency's page and on a SickKids-edited map — and it appears nowhere in the County's own early-intervention delivery map. That is the finding.

---

##### S277. Centre de santé communautaire CHIGAMIK Community Health Centre (Midland) — **BUILD-PROVIDER**

Full six-test evidence is in **§3** above (it is the ADJ-15 deliverable). Summary: entity real and statutorily named; three agency URLs + the regulation all loaded 2026-08-20; catchment quoted at municipality grain with the francophone/Indigenous widening to Simcoe Muskoka; org-level in-population prose is **absent by design** (the hooks sit at programme level, S278) and the statutory hook is the designated French Language System Navigation service; contact confirmed; currency 2026-08-18.

**One caveat the build must keep:** primary-care intake is waitlisted with the wait stated and the queue position withheld — *"Formulaire d'admission aux soins primaires"*, 12 months–2 years. Community programmes are open with no enrolment.

---

##### S278. Chigamik — Navigation du système en français — **BUILD-PROGRAM**

1. **Entity** — a statutorily designated service (O. Reg. 398/93 ¶35.0.2 (ii), §3a).
2. **URLs** — S278a **200 LOADED-OK**; the linked referral form S278b **200 LOADED-OK**.
3. **Catchment** — quoted, with a stale body name that is **live on the page today**:
   > Les services de navigation du système en français sont offerts aux résidents qui habitent dans la zone de service du **RLISS de Simcoe Nord Muskoka**.

   ⚠ The LHIN/RLISS was dissolved in 2021. **Carry the geography (North Simcoe Muskoka), flag the body name as stale, and do not repeat "RLISS" to a caregiver.**
4. **In-population, quoted** — functional-and-linguistic, **not diagnostic**; flagged rather than asserted:
   > Si vous éprouvez des difficultés dans les domaines de la santé, de l'alimentation, des finances, du logement, de l'éducation, de l'emploi, de la santé mentale et plus, et que vous êtes à la recherche d'autres personnes qui parlent le français, veuillez communiquer avec la navigatrice du système en français.

   The words *handicap / incapacité / besoins particuliers* do **not** appear. The referral form's own reason-for-referral checklist is broader still and names *"Mental Health (coping skills, psychological assessments)"*, *"Income and Social Status"*, *"Housing"*, *"Justice or Legal"*, *"Healthy Child Development"*, *"Services via OTN"*.
5. **Contact / NAME DRIFT — RESOLVED. See "Items that MOVED".** The register flagged two different navigator names in two sources and instructed: do not publish a person's name that is not confirmed on the agency's own live page. **The web page names no person at all** — only the role, *"la navigatrice du système en français."* But the referral form **hosted on the agency's own domain and linked from that page**, loaded 2026-08-20, states:
   > Complete this form and return it to **celeste.lalonde@chigamik.ca** or by fax **705.526.2870**
   > For more information, call **Céleste** at **705.527.4154 ext. 258** or visit www.chigamik.ca

   So: **Céleste Lalonde** is corroborated on the agency's own domain (La Clé's directory agrees); the ONFR "Anne Gamble" attribution is third-party media and is **not** corroborated anywhere on chigamik.ca. **The extension is `258`, not `7258`** — the register's number is wrong.
   ⚠ The form carries **no date**. **Recommendation: ship the ROLE plus `705-527-4154 ext. 258` and the referral email; treat the personal name as medium-confidence and do not lead with it.**
6. **Currency** — statutory designation (2025 consolidation) + a live, agency-hosted referral form + the site's 2026-08-18 freshness.

⚠ **Routing hazard, verified today and worth a line in the row.** On the **French** page, the link labelled *"Formulaire des services de navigation du système en français **(FR)**"* resolves to `…-final-**_ENG**.pdf` — an **English-only** form. Probes for `_FR.pdf` and `_FRE.pdf` both returned **404**. A francophone family asking for service in French is handed an English form.

**Escalation route worth carrying:** *"S'il nous est impossible de trouver les services dont vous avez besoin dans votre collectivité, nous vous mettront en contact avec des professionnels qui parlent le français par le biais des services du Réseau Télémédecine Ontario."*

---

##### S283. Autism Society Ontario — FLSA-designated for OAP navigation — **DEPTH-EDIT → `loc_autism_ontario`**

1–2. **Entity + URL** — O. Reg. 398/93, **body verified 2026-08-20** via the route named in §3a.
3. **Catchment** — **province-wide; the paragraph carries no geographic qualifier**, therefore it reaches Simcoe. Grain: provincial.
4. **In-population, quoted verbatim:**
   > **16.** Autism Society Ontario in respect of the Ontario Autism Service Navigation Program carried out on behalf of the Ministry of Children, Community and Social Services.

   Autism, unambiguously in-population. Note the designation is **programme-scoped** — it attaches to the OAP Service Navigation Program only, not to everything Autism Ontario does.
5. **Contact** — n/a (statutory fact); routes via existing AccessOAP / Autism Ontario rows.
6. **Currency** — consolidation amended through O. Reg. 181/25 and O. Reg. 332/25.

**What our row should say, precisely:** `loc_autism_ontario` should gain a French-language fact reading, in substance: *"The Ontario Autism Service Navigation Program is designated under the French Language Services Act (O. Reg. 398/93, para. 16), so you have a statutory right to receive that navigation in French anywhere in Ontario, including Simcoe. The designation covers the navigation programme specifically, not every Autism Ontario service."*

---

##### S284. Ontario Health atHome is FLSA-designated, unqualified — **DEPTH-EDIT → `loc_oh_athome_nsm`**

1–2. **Entity + URL** — same source, **body verified 2026-08-20**.
3. **Catchment** — province-wide, unqualified.
4. **In-population** — **NO-ELIGIBILITY-PROSE**, honestly. The designation attaches to the organisation, not to an eligibility test. Quoted verbatim, and the brevity is the point:
   > **158.** Ontario Health atHome.

   I read ¶157 and ¶159 on either side to confirm the entry really is bare: ¶157 and ¶159 both carry *"in respect of…"* / *"but only in respect of…"* qualifiers. **¶158 has none.** That contrast is the evidence.
5. **Contact** — n/a.
6. **Currency** — same 2025-amended consolidation.

**What our row should say, precisely:** `loc_oh_athome_nsm` should gain: *"Ontario Health atHome is designated under the French Language Services Act (O. Reg. 398/93, para. 158) with no programme or geographic restriction — you can request home and community care service in French anywhere in Ontario."* Do **not** phrase this as an eligibility rule; it is a service-language right.

---

##### S289. French-capability statements on Simcoe early-intervention services — **DEPTH-EDIT** (attach to the pooled/carried early-intervention rows)

1. **Entity** — the County's own French parent guide, hosted on CLH Midland's current site.
2. **URL** — **200 LOADED-OK**, 1,128,488 B, 32 pp, extracted with pypdf, 2026-08-20. (The `interventio%CC%81n` accent variant remains a 404 — a URL-encoding artefact, not a dead document.)
3. **Catchment** — County of Simcoe.
4. **Quotes — all four verified verbatim today:**
   > Les services sont **gratuits et financés par le comté de Simcoe**, le ministère de l'Éducation, le ministère des Services à l'enfance et des Services sociaux et communautaires, le ministère de la Santé et des Soins de longue durée.
   > **Des services en français sont disponibles.**
   > [Empower Simcoe ICDP] Des bureaux satellites se situent dans tout le comté de Simcoe. **Les services sont offerts en français et en anglais.**
   > [CLH / SCRCS] Des services de soutien sont offerts **dans les deux langues** par les services de conseillers en ressources du comté de Simcoe…

   And the honest limit, verified verbatim and **must not be read as designation**:
   > **Certains services peuvent être offerts en français.**
5. **Contacts** — Empower Simcoe 705 726-9082 poste 2281 · CLH/SCRCS 1 888 399-8394 · **La Clé 705 725-9755 and toll-free 1 877 316-6449** (both verified in the PDF; the toll-free line is uncarried). Also surfaced: an FSD/FASD project coordinator line **1 877 803-3227 poste 3106**, and a Simcoe-Muskoka-Parry Sound neonatal hearing screening programme — both unenumerated tails.
6. **Currency** — the County's live French parent guide on CLH's current site.

⚠ **One register quote did not verify and must not be pasted.** The register attributed to SCRCS/CLH: *"Les enfants qui ont besoin d'une aide au développement et qui fréquentent un programme de garderie agréé jusqu'à l'entrée à l'école sont admissibles à ce service."* The exact sentence is **not** in the PDF; the string `admissibles à ce service` occurs but in different surrounding prose. **Re-derive that eligibility sentence from the PDF before shipping it.**

---

##### S259. Learning Disabilities Association of York-Simcoe (LDAYS) — **BUILD-PROVIDER**

Bursary mechanics are the ask and get their own section (**§6**). Six tests here.

1. **Entity** — real, charitable, est. 1976, turning 50 in 2026. Two SEAC seats across both Simcoe boards (SCDSB contact sheet revised 2026-07-08; SMCDSB vice-chair).
2. **URLs** — S259a–e all **200 LOADED-OK** 2026-08-20; full 55-page sitemap crawled.
3. **Catchment — MOVED. The register's quote is a registry's words, not the association's.** The sentence *"In 2023 the LDAYR expanded their geographical scope of services to bring support to the families in Simcoe County…"* appears **only on the eMentalHealth directory record** (ID 103171, a listing carrying its own *"Update Your Listing"* link — self-submitted, and a registry, therefore not currency evidence). I crawled all 55 LDAYS pages: the sentence is **not on ldays.org**.

   **The association's own words that do carry the catchment**, all verified today:
   > The Learning Disabilities Association of York-Simcoe (LDAYS), **formally known as Learning Disabilities Association of York Region (LDAYR)** …
   > Positioning ourselves as a leader and advocate for all individuals with Learning Disabilities and/or ADHD as well as their families **across York-Simcoe**.
   > **Candiates must reside in York Region or Simcoe County** *(bursary conditions — the only hard catchment rule LDAYS publishes; sic on the typo)*

   **And — the strongest leg, which the register did not have — dated Simcoe DELIVERY:** the live LDAYS events calendar lists **"August 20, 2026 9:00 am – 4:00 pm Summer Camp (Innisfil)"** — running today, in Simcoe County — alongside Newmarket dates on Aug 24–25. The site's registered locations include **"Essa Public Library (Angus)"**. That answers the register's own "medium confidence on where in Simcoe it delivers."
4. **In-population, quoted** — verified verbatim on ldays.org:
   > Learning Disabilities are specific impairments and thus are **distinct from intellectual disabilities**.
   > …all individuals with **Learning Disabilities and/or ADHD** as well as their families…
5. **Contact** — 9030 Leslie Street, Unit 216, Richmond Hill, ON L4B 1G2 · (905) 884-7933 · toll-free 1-866-705-3297 · fax (905) 770-9377 · info@ldays.org. Programme-specific: assessments **madison.alexandra@ldays.org / (905) 884-7933 x 8**; outreach **nina.shwaizer@ldays.org / x 5**. Delivery is Richmond Hill + rotating Simcoe/York venues; there is **no Simcoe office**.
6. **Currency** — live 2026 event calendar (today's Innisfil camp), a 50th-anniversary event dated **August 26, 2026**, an August-2026 news archive, seven 2026 monthly archives. Unambiguous. (Page footers still read "© 2022" — a template artefact, not a currency signal.)

**⚠ COST — the register's "Fees: None" is REJECTED.** That claim came from the eMentalHealth registry. LDAYS's own pages price nearly everything and publish subsidy language on eight separate programme pages, e.g.:
> **LDAYS will not let fees act as a barrier to anyone registering for our programs.** Please contact our Program Coordinator to inquire about subsidized rates or to organize a payment plan.
> Subsidies and sliding scale rates may be available. **Proof of income is required if applying for financial assistance.**
> …this program will be offered at a **partially subsidized fee of $15 per session** for children who have a diagnosis of a Learning Disability

**Ship: "fees apply, with subsidies and payment plans on request and an explicit no-barrier policy." Do not ship "free."**

---

##### S260. DSASC — Children's Recreation & Therapy Bursary — **BUILD-PROGRAM**

1. **Entity** — real; two SEAC seats confirmed on DSASC's own About page (Amanda Burton, SCDSB; Stephanie Saunders, SMCDSB).
2. **URL** — S260a **200 LOADED-OK** 2026-08-20.
3. **Catchment** — see S262: the register's quoted catchment sentence is **not on dsasc.ca today**. The hard rule that survives is the bursary's own membership gate plus the organisation's name and stated aim (*"in different areas of Simcoe County"*).
4. **In-population, quoted verbatim today:**
   > We invite all DSASC members **under the age of 21** who are **living with Down syndrome** to apply… Funding will be divided evenly among eligible applicants, with a **maximum of $500 per individual**.
   > **Applicants must hold a current DSASC membership.**

   **New and important — the eligible-expense rule, not in the register:**
   > Eligible expenses include recreation and therapy programs, as well as assistive devices and equipment (e.g., bikes, tablets) **following the guidelines of the Provincial SSAH program**.

   That ties a local bursary to a programme Antonio already carries, and it is the sharpest thing on the page.
5. **Contact** — **705.817.1019**; email obfuscated on the Weebly page as `[email protected]` (resolves to info@dsasc.ca per the register). **Address MOVED — see §8.**
6. **Currency** — a full dated cycle, plus a live 2026 membership year and a live Fall-2026 day-programme registration.

**⚠ STATUS AS AT 2026-08-20: "Applications now closed."** — printed on the page today, for both bursaries. The published cycle (opens Sept 1, deadline Oct 5, notified Nov 1, receipts by June 1, reimbursed within 30 days) is the **2025-26** cycle. **Phrase the row true in both windows:** "the bursary runs an annual cycle that has opened around September 1 with an early-October deadline; applications were closed when last checked on 2026-08-20 — confirm the current cycle before applying."

⚠ **Two mechanics that decide whether the row helps or misleads, both confirmed today:** (a) it is a **reimbursement**, not an up-front grant — *"Bursary funds will be reimbursed to parents within 30 days of submission"* — a family that cannot front the money cannot use it; (b) the application form carries a **required volunteer/fundraising commitment field**: *"Please list specific ways you can volunteer, and/or which fundraiser you are your family plan to participate in"*.

⚠ **Internal inconsistency, live today, flag it:** the form is headed *"Children's and Young Adults Independence Bursary Application, **2026**"* but asks *"I have paid my membership fees for the **2024** year."* Do not silently normalise this.

---

##### S261. DSASC — Young Adults Independence Bursary — **BUILD-PROGRAM**

1–2. As S260; same page, **200 LOADED-OK** 2026-08-20.
3. **Catchment** — as S260/S262.
4. **In-population, quoted verbatim:**
   > We also invite all DSASC **young adult members with Down syndrome, who have completed school**, to apply… **maximum of $600 per individual**… Eligible expenses include programs and supports that encourage independence, as well as assistive devices and equipment (e.g., bikes, tablets) **following the guidelines of the Provincial SSAH program**.
   > **Applicants must hold a current DSASC membership.**
5. **Contact** — as S260.
6. **Currency** — as S260. **Same "Applications now closed." status today**; same reimbursement mechanic; same required volunteer field.

**Ship as a sibling stream, not merged** — the age gate ("completed school" vs "under 21") and the amount ($600 vs $500) differ, and the register is right that merging them would mislead.

---

##### S262. Down Syndrome Association of Simcoe County (organisation) — **BUILD-PROVIDER**

1. **Entity** — real; charitable; two SEAC seats named on its own About page.
2. **URLs** — S262a–e all **200 LOADED-OK** 2026-08-20.
3. **Catchment — MOVED.** Both org-level sentences the register quoted are **absent from dsasc.ca today** (home, about, join, contact all read): *"serves the geographical area known as Simcoe County - north of Toronto in Southern Ontario"* and *"a charitable organization providing support and information to families with a Down syndrome member."* I could not locate the source of either sentence on 2026-08-20 (211 Ontario record fetches returned no body). **What the home page says today:**
   > This is the community website for the Down Syndrome Association of Simcoe County, a group offering support to those with a family member living with Down syndrome.

   And the About page's stated aim:
   > increase ease of access to services for families by aiming to provide programs virtually and/or **in different areas of Simcoe County**

   **Ship the catchment as Simcoe County on the strength of the organisation's name, its stated aim, and the bursary rule ("York Region or Simcoe County" is LDAYS; DSASC's own gate is membership) — and do not paste the register's two quotes.**
4. **In-population** — Down syndrome, unambiguous throughout.
5. **Contact — MOVED. See §8.** Today: **DSASC, 170 Steel St, Barrie, ON L4M 2G4 · 705.817.1019**, plus a text-message opt-in consent form.
6. **Currency** — live 2026 membership year; Fall-2026 day-programme registration; live 2026 dinner-and-dance date.

**⚠ The membership gate — the register said the amount was "not published on the bursary page." It IS published, on `/join-us.html`, and it comes with a waiver.** Verified verbatim 2026-08-20:
> **2026 Membership: January 2026-December 2026** · **Full Membership $25/year** — Members receive monthly e-newsletters and are eligible for all subsidized or free programs and events, as well as bursaries.
> **Adults (18+) living with Down syndrome can apply for a free full membership as a self-advocate** and are entitled to 1 vote.
> **Associate Membership $25/year** … **Bursaries are not open to associate members.**
> **If the $25 fee is a barrier to membership, please email … to have this fee waived.**

That fee waiver is the single most useful sentence on the site and belongs in the row.

**Young Adults Day Program — pin it correctly.** Verified today: *"This program is for individuals with Down syndrome who are **20+**"*, ratio *"approximately 3 participants to 1 staff member"*, *"It's important that attendees can participate independently in a group environment"*, invoice payable before the first class, program dates **Tuesday September 8th, 2026 – Friday, October 30th**. ⚠ **Fall-2026 registration is published as closing Friday August 21 at 4PM — the day after this verification.** Phrase in both windows: "registration for the Fall 2026 session was published as closing 2026-08-21 at 4 pm; sessions run on a term cycle, so ask about the next intake."

---

##### S264. York-Simcoe Brain Injury Services — Barrie — **BUILD-PROVIDER**

1. **Entity** — real. A partnership between **Mackenzie Health's Centre for Behaviour Health Sciences and March of Dimes Canada**, confirmed on Mackenzie Health's own live page.
2. **URLs** — nsmhealthline **200 LOADED-OK**; **Mackenzie Health's own service page found and loaded 200 today** (the register had no agency leg). The old `/en/our-services/*.aspx` paths **404** — relaunch, not death.
3. **Catchment — MOVED, and this is the biggest correction in the cluster.** The register carried *"Area Served: **Barrie**"* — which is the **directory's geo-tag**, not the catchment. The operator's own page, loaded 2026-08-20:
   > To be eligible, patients must be 16 years and older living with an acquired brain injury. **Service is available to individuals living within York Region, Simcoe County and Muskoka.**

   **Grain: the whole of Simcoe County, not the city of Barrie.** Barrie is the office location.
4. **In-population, quoted** — *"patients must be **16 years and older** living with an **acquired brain injury**."* ⚠ **Ship the 16+ floor prominently**: both Barrie ABI doors exclude children, and a family with an injured child must be told so rather than discovering it.
5. **Contact / route — MOVED, and the route is SPLIT.** The register carried only the Barrie office number. Mackenzie Health publishes a **two-branch referral rule**:
   > For clients residing in **York Region and South Simcoe Region**, please complete this referral form.
   > For clients residing in the **North Simcoe Muskoka Region**, please find and complete the referral form on the **North Simcoe Muskoka Acquired Brain Injury Collaborative** website.
   > For more information or help with referrals, please contact **905-773-3038 or 1-800-362-7793**.

   Barrie office (from the directory, still current): 570 Bryne Dr, Unit H, Barrie L4N 9P6 · 705-728-9143 · toll-free 1-877-557-6955 · fax 705-728-7456 · Mon–Fri 8:30–4:30. **Languages: English · French** — a francophone-relevant fact the register did not carry.
6. **Currency — grain named.** The nsmhealthline record's *"last completely updated on October 2, 2025"* is a **registry maintenance date and is not currency evidence**. Currency comes from the **operator's own live service page**, loaded today, plus the SCDSB SEAC contact sheet revised 2026-07-08.

**Unread tail:** Mackenzie Health lists a sibling **"Acquired Brain Injury (ABI) Adult Day Program"** under the same Centre. Not assessed.

---

##### S292. Special Olympics South Simcoe — **BUILD-PROGRAM**

1. **Entity** — real; a District Community of Special Olympics Ontario, listed as current on SOO's own district page.
2. **URLs** — community site **200 LOADED-OK**; SOO Central Ontario district page **200 LOADED-OK**, news-fresh to **2026-08-15**.
3. **Catchment — confirmed verbatim, at municipality grain:**
   > South Simcoe District Community of Special Olympics has a very broad service area which includes: **The Township of Adjala-Tosorontio · The Township of Essa · The Town of New Tecumseth · Cookstown (Town of Innisfill) · and CFB Borden.**

   Plus a second, looser statement on the same page: *"The above includes the Angus, Borden, Alliston, Beeton, Tottenham, & South Simcoe areas, as well as other places not specifically listed here."* CFB Borden reaches a military-family population nothing else in Layer 1 reaches.
4. **In-population — quoted, but NOT the register's quote.** The register attributed *"be eight years of age or older"* and *"have an intellectual disability"* to this page as SOO athlete criteria. **Neither sentence is on the community page, and I could not locate the "eight years of age or older" criterion anywhere on Special Olympics Ontario's live site on 2026-08-20** (`/get-involved/become-an-athlete/` redirects to a registration portal that states no age rule; `/athlete-registration/` and `/about-us/faq/` both 404). **What the page does say, verbatim:**
   > Dedicated to enriching the lives of individuals in South Simcoe **with intellectual disabilities** through the power of sport
   > The South Simcoe District Community … offers sports activities for **children, youth, and adults with intellectual disabilities**.
   > Athletes range in age from **2 - 80** and have the opportunity to train in 18 core sports. *(provincial, not local)*

   **Ship "intellectual disability" as the gate. Do NOT ship "8 years or older" as quoted eligibility — it is unverified today.**
5. **Contact** — Hellaina Rothenburg, **1-888-333-5515 ext. 276**, HellainaR@specialolympicsontario.com; bocce southsimcoe.bocce@specialolympicsontario.ca. Corroborated on the district page as *"South Simcoe · Hellaina Rothenburg · Program Consultant."*
6. **Currency — dated and current:** *"2026 Softball Season … Season starts May 21 2026. We play at Alliston Union Public School, 211 Church Street North, Alliston on Thursday evenings from 6:30 pm - 8 pm"*; *"2026 Bocce Season … Season starts May 26 2026 … Nottawasaga Inn in Alliston."* ⚠ The winter entries on the same page are stale at **2024-2025** — carry the summer sports as current and do not restate the winter schedule as live.

**Cost** — not published anywhere on the community page. Ship as "not published; ask."

---

##### S293. Special Olympics Orillia — **BUILD-PROGRAM** (currency grain named)

1. **Entity** — real; listed as a current community with a Community Coordinator on SOO's own district page.
2. **URLs** — home **200 LOADED-OK**; registration **200 LOADED-OK**; ⚠ the site's own nav link `/contact-us` **404s**.
3. **Catchment** — Orillia. The page states scale, not a residency rule: *"Special Olympics Orillia has **129 registered community based athletes and 58 registered school based athletes**."* Grain: community-scoped, no published residency gate.
4. **In-population, quoted verbatim:**
   > Special Olympics Orillia (SOO) is dedicated for people with **an intellectual disability**
   > We accommodate athletes **ages 8 to 65 + years**. … In Orillia we have **12 sports** to offer

   ⚠ "ages 8 to 65+" is an **accommodation statement, not a gate** — read it as "who we serve," not "who is excluded." Squarely in Antonio's population across its whole range.
5. **Contact — MOVED.** The register carried `orillia.coordinator@specialolympicsontario.ca`. That address **is** on SOO's district page today (as the generic Community Coordinator address; **no person is named for Orillia**, unlike Barrie's Dawn Windross and South Simcoe's Hellaina Rothenburg). The community site publishes a **different, more specific** address: *"Contact our registrar at: **orillia.registrar@specialolympicsontario.ca**."* Ship both; lead with the registrar.
6. **Currency — the register's claim does not hold, and the grain must be named.** The register said "live registration, cancellation and news pages." Loaded today: the Orillia site's **newest dated content is from 2020**; the announcements, gallery and banquet pages are all 2019–2020; `/cancellations` 404s. **The registration page carries no date** — its only currency signal is *"We welcome new Athletes and Volunteers anytime during the session."*

   **The currency that does hold is at the DISTRICT grain:** SOO's own Central Ontario district page, loaded 2026-08-20, lists Orillia as a current community with a live coordinator seat, and the page's own news items run to **2026-08-15**. That is the operator's own site, not a registry, so it is admissible — **but it evidences that the Orillia community exists and is staffed, not that any particular Orillia sport is running this season.** Ship on that basis and say so. A confirmation call is on the ledger.

---

##### S295. Barrie Police Service — Vulnerable Person Registry — **BUILD-PROGRAM**

1. **Entity** — real; operated directly by Barrie Police Service, Crime Prevention Unit.
2. **URL** — **200 LOADED-OK 2026-08-20** with a browser UA (301 to `www.`). **The register's "403 to WebFetch" no longer reproduces — bot-block confirmed, not death.**
3. **Catchment — confirmed verbatim, and the boundary is stated by the source itself:**
   > To use the registry the vulnerable person **must live in Barrie**. If they do not live within Barrie, check with other surrounding police services to see if they have a similar registry.

   Grain: **police-jurisdiction-scoped** (City of Barrie).
4. **In-population, quoted verbatim:**
   > A Vulnerable Person is defined as a person who due to a **medical, mental health or physical condition** may exhibit patterns of behaviour that may pose a danger to that person
   > Alzheimer's Disease · **Autism Spectrum Disorder** · an **Acquired Brain Injury** · a Mental Health condition that causes a person to exhibit the behaviours above

   **No diagnosis is required to enrol.** The registration asks for name, DOB, physical descriptors, contact information, *"Special needs, Methods of approach, Objects of attraction"* and a JPEG photo — descriptive, not diagnostic. **No documentation, no assessment, no fee.**
5. **Contact** — Crime Prevention Unit, 110 Fairview Road, Barrie ON **L4N 8X8** · **705-725-7025**; **updates line 705-725-7025 ext. 2919** (new — not in the register).
6. **Currency** — live online registration portal + printable form; live annual re-registration cycle; live FAQ.

**Operational facts a family loses — all verified verbatim today:**
> ***Please note that it is the responsibility of the caregiver or vulnerable person to update the registration annually (including a new photo) to keep the registration active.***
> The renewals are the **sole responsibility of the parent/guardian**. It is recommended that you renew the registration **during the month of the registrant's birthday**.
> Online registration is preferable as **you will receive a yearly email reminder** to update information.

Register online, not on paper — the paper route has no reminder. Cross-police sharing needs consent: *"The consent of the individual involved, or their parent/guardian, is required before any information is shared among police agencies."*

---

##### S296. Project Lifesaver Simcoe — **BUILD-PROGRAM**, with the title corrected and the ongoing cost sent to the phone ledger

1. **Entity** — real, and running. But **the register's title over-claims the operator.**
2. **URLs** — Alzheimer Society page **200 LOADED-OK**; Barrie Police page **200 LOADED-OK**; `projectlifesaversimcoe.ca` **301 → `assc.akaraisin.com/ui/plssimcoe`, which returns 200 but renders no text to a fetcher** (JS SPA). Alive, unusable as a citation — flag in the row exactly that way.
3. **Catchment — two live sources, and they reconcile once the grain is named.** Quote both:
   > *(Alzheimer Society of Simcoe County, 2026-08-20)* The program is available to vulnerable residents of **Simcoe County of all ages**. … Project Lifesaver is looking to expand throughout Simcoe County. **Currently, it is available through the Barrie Police, South Simcoe Police, and the Collingwood and Blue Mountains O.P.P.**
   > *(Barrie Police Service, 2026-08-20, eligibility list)* **Reside in the city of Barrie**

   **Grain: police-jurisdiction-scoped, not a municipality list.** Barrie Police's "reside in Barrie" is its own jurisdictional gate, correct for its detachment. ⚠ The register's *"Currently serving Barrie, Innisfil, and Bradford"* is **not on the ASSC page today** — today's page names police services, not municipalities. Do not ship the municipality list.
4. **In-population, quoted, and it is NOT dementia-only:**
   > Individuals with conditions such as Alzheimer's Disease, Dementia, **Autism Spectrum Disorder, acquired Brain Injuries, or Mental Health challenges**
   > *(Barrie Police)* Be living with a cognitive impairment such as Alzheimer's, dementia, **autism**, or another condition that may place them at risk of wandering · **Reside with a caregiver** or in the non-secure section of a facility · **Be registered with the Barrie Police Vulnerable Persons Registry**

   **Prerequisite confirmed:** VPR enrolment first, then Project Lifesaver. Squarely our population despite the Alzheimer Society's involvement.
5. **Contact** — ASSC, **20 Anne Street South, Unit 3, Barrie ON L4N 2C6** · **705-722-1066 ext. 234** · toll-free 1-800-265-5391 · Mon–Fri 8:30–4:30, closed 12–1. Device booking via **Senior Helpers, 1-249-888-0249**.
6. **Currency** — live police partnerships, live fee statements on both sites, live booking line. ⚠ **Observed today, grain named so it is not over-read:** a form embedded on the ASSC Project Lifesaver page returns *"Sorry… This form is closed to new submissions."* **The page does not say the programme is closed** — only that one embedded form is not accepting entries. Do not report the programme as closed.

**⚠ TWO SUB-CLAIMS REJECTED — both were in the register, both are contradicted by a live source today.**

**(a) Operator.** The register's title says *"(operated by Alzheimer Society of Simcoe County)."* ASSC's own words scope its role far more narrowly, and Barrie Police names a different body for the physical service:
> *(ASSC)* **ASSC handles the administrative registration process**, including setting up the initial bracelet and assisting with questions or updates related to client profiles. However, if an individual enrolled in the PLS program goes missing, **do not contact ASSC**. Instead, immediately report the situation to police services.
> *(Barrie Police)* **Senior Helpers**, a Barrie business that specializes in the needs of seniors, **will meet with potential participants and their caregivers to provide the bracelets and transmitters.** Call 1-249-888-0249 to book an appointment.
> *(Barrie Police, partner list)* Project Lifesaver is also **supported by** Alzheimer Society Simcoe County, Autism Ontario, Barrie Chamber of Commerce and the city of Barrie.

**Correct the row title to: "Project Lifesaver Simcoe — administered by the Alzheimer Society of Simcoe County, devices fitted by Senior Helpers, response by the participating police service."**

**(b) Ongoing cost — CONTESTED between two live sources; do NOT hedge it into the row.**
> *(ASSC, 2026-08-20)* The cost for the transmitter (tracking device), bracelet, and batteries is **$500, with no additional fees at this time**. Upon registration … ASSC will mail a **yearly supply** of all necessary items (bracelet, batteries, O-ring, and instruction booklet). This will be provided **annually for as long as you registered** with PLS.
> *(Barrie Police Service, 2026-08-20)* The transmitter, bracelets and batteries are **$500 for one year**. After the first year, batteries, bracelets and administration fees are **$120 annually or $10 per month**.

**Ship only the agreed fact — $500 to enrol — and route the ongoing cost to the phone ledger.** The register's *"annual battery/band supply free"* takes one side of a live disagreement and is not shippable as stated.

**Caregiver burden fact worth carrying:** *"Batteries and bracelets are changed **every 60 days** by client's caregiver"* and *"Caregivers are responsible for **daily battery checks**."* This is not a set-and-forget device.

---

##### S297. CMHA Simcoe County Branch — justice-facing streams — **BUILD-PROVIDER**

1. **Entity** — real; CMHA Simcoe County Branch, head office 128 Anne St South, Barrie L4N 6A2.
2. **URLs** — both **200 LOADED-OK** 2026-08-20.
3. **Catchment — confirmed verbatim, at multiple grains:** *"residents of **Simcoe County**"*; youth stream *"attending Court in **Barrie, Orillia, Midland and Collingwood**"*; Release from Custody covers inmates at *"**Central North Correctional Centre (CNCC) Penetanguishene**"* plus persons out of custody *"residing in **North Simcoe Muskoka**."*
4. **In-population, quoted verbatim — and the developmental-disability naming is explicit:**
   > **Court Support and Diversion — Eligibility:** Individuals, **16 years of age and older**, residents of Simcoe County, with a **mental health problem** who become involved with the criminal justice system. Young individuals, **12 to 17 years of age**…
   > **Release from Custody — Eligibility:** …**16 years of age or older** and have a mental illness/mental disorder (e.g. psychiatric illness, **intellectual disability, acquired brain injury, FASD**, etc.)
5. **Contact** — Court office **(705) 739-6577**; Release from Custody **(705) 733-2113**; TRHP/FSHP **(705) 528-1206**; head office (705) 726-5033 / 1-800-461-4319; Mon–Fri 9–5. Self-referral accepted: *"Referrals can be made by anyone, including self-referrals."* Free.
6. **Currency** — page WP `modified` 2026-08-12, eight days before this sweep — the freshest source in the cluster.

**The register's "unread tail" is now READ — three further streams enumerated today:**
- **Transitional Rehabilitation Housing Program (TRHP)** — adults from the Waypoint Regional Forensics Unit under an Ontario Review Board order. ⚠ *"Referrals to the TRHP program **can only be made by the Director** of Waypoint Center for Mental Health Care, Regional Forensics Unit."* A family cannot self-refer.
- **Forensic Supportive Housing Program (FSHP)** — TRHP graduates; *"clients must be under an Ontario Review Board (ORB) disposition."*
- **Adult Pre-Charge Diversion Program** — ⚠ *"the **investigating Officer** will complete the referral form"* — police-only route.

**"Dual Diagnosis Case Management" confirmed to exist** as a separate item on the CMHA adult-services roster (verified today), but it has its own page which I did not open. Not blocking S297; flag as a one-page deep-dive.

---

##### S309. Challenger Baseball — Barrie Minor Baseball — **BUILD-PROGRAM**

1. **Entity** — real; Barrie Minor Baseball Association, part of the Jays Care Challenger network.
2. **URL** — **200 LOADED-OK** 2026-08-20 (curl-UA).
3. **Catchment** — grain named honestly: **no residency rule is published.** The page says *"offer Challenger Baseball again **in Barrie** this summer"* and the venue is **Painswick C, off Ashford Drive, Barrie** (next to Saint John Paul School / St. Peter's SS; bus stop Yonge St. @ Ashford Dr., ID 784). **Venue-scoped, not residency-scoped.**
4. **In-population, quoted verbatim:**
   > Challenger Baseball is an adaptive baseball program specifically designed to empower **children, youth and adults living with physical and/or cognitive disabilities**.

   Ages **5 – 18** (stated); *"Space is limited."*
5. **Contact** — Barrie Minor Baseball, PO Box 28074, Barrie · info@barriebaseball.com · on-page "Register Now!"
6. **Currency — dated and running today:** *"**July 8 - August 26, 2026**, Wednesdays at 5:30pm OR 7:00pm at Painswick C."* Footer © 2026.

**Cost, verbatim:** *"There is **no cost to players in 2026** thanks to the Jays Care Foundation."* ⚠ Phrase true in both windows: the fee waiver is stated **for 2026 specifically** — do not ship "free" without the year.

**⚠ DEDUP — carry the register's warning unchanged. This is NOT S066.** S066 is the **Barrie Integrated Baseball Association** (adults 18+, $100/season, barrieintegratedbaseball.com). Two different organisations at the same Painswick diamonds with complementary bands: **5–18 free** vs **18+ paid**. Ship both; do not merge.

---

##### S310. Georgian College CICE (Barrie campus) — **BUILD-PROGRAM**

1. **Entity** — real; a two-year Ontario College certificate.
2. **URL** — **200 LOADED-OK** 2026-08-20.
3. **Catchment — verified, and the register's claim holds exactly.** The live intake table reads **"Start date: Fall 2026 · Campus: Barrie, Owen Sound."** Owen Sound is outside Simcoe. **Within Simcoe, CICE is Barrie-only.** ⏰ The dated fact is corroborated by absence: Georgian's own site footer lists its campuses today as **"Barrie · Midland · Orangeville · Owen Sound"** — **no Orillia**. Phrase true in both windows: *"CICE is offered at Georgian's Barrie campus (and Owen Sound, outside Simcoe); Georgian no longer lists an Orillia campus."*
4. **In-population, quoted verbatim:**
   > This program is designed for **students with diverse learning challenges who require academic accommodations and modifications**.
   > Applicants must … **demonstrate academic needs which require curriculum modification, accommodation, and learning facilitator support in order to succeed** · **demonstrate a level of independence that does not require constant supervision**

   ⚠ **Test-4 caveat, stated not glossed:** the gate is **functional** (accommodation/modification need), not a named diagnosis. It is the college pathway built for students with intellectual/developmental disability and the gate is disability-instrument-based. **Flag if the owner reads test 4 more strictly.**
5. **Contact / route** — **CICE@georgiancollege.ca**. Selection process, verbatim: *"have a third party complete an **Advocate Reference Form**; book and attend a program admissions interview where they will be asked to complete comprehension exercises and answer questions about themselves."* Entry: **OSSD/OSSC, or be at least 19 years of age on the first day of classes.** Two gates the register missed: *"**first-year enrolment is limited**; satisfying minimum entrance requirements does not guarantee admission"*, and *"Students may be required to obtain a **criminal reference/vulnerable sector check** for their CICE field placements."* Three field placements; a Bring-Your-Own-Device requirement.
   ⚠ The register's phone **705-722-1563 is not on the programme page today**; the page's only number is Georgian's general line 705.728.1968. Ship the email.
6. **Currency** — live Fall 2026 intake; © 2026.

**Cost** — not published on the programme page (it links to a general tuition page). Ship as "see Georgian's tuition and fees page"; the page does point to OSAP and to *"awards, scholarships and bursaries."*

**Graduate caveat worth carrying:** *"Students may choose to apply to other college programs after completing the program provided admission requirements are met. **All other college programs are completed without modification or Learning Facilitator support.**"*

---

##### S312. Matthews House — Memory Care & Dementia Day Program — **BUILD-PROGRAM** (resolves the ADJ-13 owner flag)

1. **Entity** — real; Matthews House Hospice, Alliston.
2. **URLs — ⚠ THE CANONICAL DOMAIN MOVED FURTHER THAN THE REGISTER SAID. See §8.** `matthewshospice.ca` is **NXDOMAIN today** (`dig` returns status NXDOMAIN, 0 answer records; curl exits 000 on both http and https). It is **not a 301**. The live domain is `matthews.house` (200, 301 → `www.matthews.house`), and the programme page `https://www.matthews.house/memory-care-dementia-day-program` is **200 LOADED-OK**. **Store `www.matthews.house`; do not store a redirect from a domain that no longer resolves.**
3. **Catchment — grain named.** The programme page publishes **no catchment at all**. The organisation-level statement, on the same site today: *"…must fundraise over $2 million to continue to **serve South Simcoe County**."* Address: 131 Wellington Street East, Alliston, ON L9R 1G7. **Ship the catchment as "South Simcoe / Alliston-area" on the organisation's words, and state that the programme page sets no geographic rule** — do not invent "New Tecumseth" as a published gate.
4. **In-population — confirmed verbatim, exactly as the register recorded it:**
   > **Eligibility Criteria:** **Mild-Moderate dementia or cognitive impairment (open to those with Parkinson's Disease, Stroke, etc. with cognitive changes)** · **Requires assistance with Instrumental Activities of Daily Living (IADLs), cueing for ADLs** · Requires no more than one person assistance for transfers and mobility · … · **Responsive behaviours need to have a management plan**

   **NO AGE GATE IS PUBLISHED — confirmed by reading the whole page.** The four eligibility bullets contain no age term.

   **This is why it clears ADJ-13 where the four hospices do not:** it is in on two independent legs of the ruling's own text — a **disability-shaped population** (Parkinson's, stroke named) and a **stated functional-impairment requirement** (IADL assistance, ADL cueing). **Matthews House enters Layer 1 through this door, not its hospice door.** An under-65 stroke or Parkinson's family in South Simcoe currently gets silence from us.
   ⚠ **Fourth eligibility bullet, not in the register, and it is a real gate:** *"Responsive behaviours need to have a management plan."* A family whose relative has unmanaged responsive behaviours is not yet eligible. Ship it.
5. **Contact / route** — *"Contact us to speak with a **Hospice Care Coordinator**."* **(705) 435-7218** · fax (705) 435-2755 · communications@matthews.house · 131 Wellington Street East, Alliston ON L9R 1G7. A *"Health care Provider Referral Form"* is published site-wide.
6. **Currency** — live programme page with the current fee and schedule; the site carries 2025 financials and a June 2026 event.

**Cost and schedule — confirmed verbatim:** *"Monday to Friday, 9:30am to 3pm, **$30 per day** · Lunch & snacks are provided · Facilitated by a **Recreational Therapist, PSW, and trained volunteers**."* Two staffing facts the register missed and a family will want: *"We will provide **assistance with toileting** and will have a PSW on site to assist with toileting routines. We also have an **RPN on site to assist with administering medications**."* Stated purpose includes caregiver respite: *"to provide respite for caregivers to reduce burnout."*

---

##### S345. SCDSB — ASD After-School Social Skills / Inclusive Recreation Programs — **PHONE** (everything verifies except the route)

Per the brief: **do not ship a route we cannot state.** Five of six tests pass cleanly. Test 5's application route does not. Everything below is recorded so a build session can ship the moment the call lands.

1. **Entity** — real and board-run. Three seasonal announcement pages live on the board's own site today: **Fall 2025** (posted 09/29/2025), **Spring 2026** (posted 03/13/2026), **Summer 2026** (posted 06/05/2026).
2. **URLs, 2026-08-20** — the three seasonal pages **200 LOADED-OK**. ⚠ **`scdsb.on.ca/inclusiverecreationprograms` — the URL printed on all three pages — 404s today** (it 301s to `www.scdsb.on.ca/cms/one.aspx?pageId=12878907`, which serves a 404 body). I also loaded the board's **Special Education section (200)** and confirmed it contains **no link to the programme**. **This is a verified negative, dated 2026-08-20: there is no reachable application page on the board's site.**
3. **Catchment** — the board's own area (Simcoe County + Barrie + Orillia). **Definitional, not a quoted sentence** — stated as a soft leg, as the register did.
4. **In-population, quoted verbatim:**
   > programs serve **students with a developmental profile consistent with autism spectrum disorder (ASD), as well as siblings of children with disabilities** or developmental needs

   Free; school-age; SCDSB students. *"Parents/guardians are an important part of the programs and may be required to attend."*
5. **Contact — ⚠ the mechanism is a CMS email obfuscator, not Cloudflare. Name it correctly.** The coordinator's **name renders fine** to a fetcher on all three pages — *"**Crystal Gronc**, ASD After School Social Skills Program Coordinator"* — but the address immediately below it renders as the literal string `[email protected]`, and there is **no `mailto:` link and no `@scdsb.on.ca` address anywhere in the HTML**. This is **SchoolMessenger Presence email masking**, applied server-side. One browser click resolves it.
6. **Currency** — dated, per-term, and current: Fall 2025 (deadline Oct. 20), Spring 2026 (deadline March 31), Summer 2026 (deadline June 19). All three deadlines are past; the series runs per term. Independent leg: OrilliaMatters and four other Village Media outlets, 2026-03-16.

**Programme slate, from the live pages:** Recreation Social Skills (8 weeks, in person) · Coding and Robotics Club / Coding and Robotics Social Skills (5 weeks/5 days, virtual) · Journey to Success Social Skills (10 days) · Music Social Skills · **SIBSHOPs Workshops for Siblings of Children with Special Education Needs** (4 weeks, in person). *"Limited spaces are available… This does not guarantee enrolment into the program. You may be contacted for a telephone interview or screening session."*

**Why this matters (unchanged from the register, and now verified):** free, board-run, ASD-specific after-school programming with a **sibling-caregiver stream** is a better first answer to "what is there after school for my autistic child" in any SCDSB municipality than municipal recreation. **It changes an answer.** It ships as soon as the phone call returns a working application route.

---

#### 5. LDAYS bursary mechanics — the labelled deliverable

**Headline, and it is the opposite of the hoped-for find: LDAYS does NOT fund or subsidise psychoeducational assessments. It REQUIRES one.**

##### 5a. Assessment funding — the direct answer

`https://ldays.org/psyched-assesments/`, **200 LOADED-OK 2026-08-20**. Three separate statements on one page:

> Please note that at this time **there are no available subsidies for this service**, but many insurances cover a portion; you can check with your provider.
> Please note: These services are **not provided by the Learning Disabilities Association of York-Simcoe staff**. The assessments are conducted by qualified psychologists from **Psychology Matters**, and as such, **there are no current subsidies available for this service**. *(printed twice — once under the psychoeducational stream, once under the adult-ADHD stream)*

Two streams are offered **in partnership with Psychology Matters**, not by LDAYS: **Psychoeducational Assessments for Children and Adults** (DSM-5-TR-anchored; cognitive, academic achievement, attention/executive function, learning disorders — dyslexia/dysgraphia/dyscalculia — and emotional/behavioural screening; deliverable is *"A comprehensive written report · Clear diagnostic conclusions · Documentation suitable for schools, testing agencies, and employers"*) and **Adult ADHD Psychological Assessments**. ⚠ *"Testing for an **Autism Spectrum Disorder (ASD)** is offered through Psychology Matters in their **Barrie office only** and involves an **additional fee**."*

**Pricing is not published.** Route: Intake Form on the page, or **madison.alexandra@ldays.org / (905) 884-7933 x 8** — *"For more information on the process or pricing."* **→ Phone ledger.**

Contextual note for the assessment wedge: LDAYS's board includes **Ilicia Simons**, described as *"a clinical psychologist at **Psychology Matters in Barrie ON**"* — i.e. the assessment provider is board-connected and Barrie-based, which is why a Simcoe family can reach it at all.

##### 5b. What LDAYS DOES fund — two post-secondary bursaries, mechanics fully published

Landing page `https://ldays.org/resources/` (200, 2026-08-20) plus `https://ldays.org/bursary-2025-open/` (200), which carries the full published rules. The Keela application forms are JS-only shells and yielded nothing; **the mechanics live on the news post.**

| | **Dr. Beverley Lee Foundation Bursary** | **Renée (Rotfarb) Flannery Endowment** |
|---|---|---|
| Established | 2021 | 2022 |
| **Who is eligible** | (a) **3** York Region and/or **Simcoe** *high school* students; (b) **2** *post-secondary* students *"who normally reside in York-Simcoe"* | **1** *mature student* **aged 25 and up** |
| **Amount** | **$1,000** each | **$1,000** |
| **What it pays for** | Post-secondary study. HS stream requires a confirmation letter *"in a **bachelor's degree** program at an accredited institution"* ⚠ — a college diploma may not satisfy that stream | Post-secondary study for adults *"enrolled in post-secondary education"* |
| **Catchment** | *"**Candiates must reside in York Region or Simcoe County**"* (sic) | same |
| **Deadline** | 2025 cycle: **July 30, 2025 at 3:00 pm**. **2026 cycle (live on the resources page today): "Applications for 2026 Open!! Apply before August 7th at 3pm"** — **that date is past as of 2026-08-20** | same cycle |
| **Who applies** | **The student self-applies** (the forms ask for the student's documents and references) | same |
| **Repeatable?** | **No** — *"Those who have previously registered are not eligible to apply again"* | same |

**Diagnosis gate — the sharpest exclusion, quoted verbatim (sic throughout):**
> a) **LEARNING DISABILITIES DOCUMENTATION**: All candidates must have a **primary diagnosis of a learning disability**. LD combine with ADHD will also be accapeted. We require proof that this diagnosis has been made in the form of a **psychological assessment report, or a doctor's letter**. Please note: **We are not able to accept primary diagnoses of ASD, MID, or other. ADHD combine any other diagnosis other than LD will also not qualify.**

**→ ADHD alone does not qualify. ASD does not qualify. Mild intellectual disability does not qualify.** This must ship with the row or it will send the wrong families.

**Is an assessment required or funded? Required, not funded.** *"a psychological assessment report, or a doctor's letter"* is mandatory proof — and LDAYS explicitly does not subsidise the assessment (§5a). A doctor's letter is the cheaper accepted alternative and is worth surfacing to families.

**Financial-need gate, verbatim:**
> b) **PROOF OF INCOME**: The bursary will be offered to students who Indicate financial need on their application. We will need **household income documentation** to be provided with your application.

**Other required documents:** high-school stream — a **teacher or workplace reference letter**, a **photocopy of the high school diploma** (current academic year), and a **college/university registration confirmation letter** (*"An acceptance letter is not enough"*); post-secondary/mature stream — proof of enrolment showing the applicant's name and a **character reference letter from a community agency or employer**; out-of-province students must add proof of residency. *"Late or incomplete applications will not be considered."*

**Scale, from the association's own words:** *"Since its launch, it has supported **more than 30 students** in pursuing their post-secondary goals."* Corroborated by two named recipients' testimonials on the site.

**Application forms (live, JS-only):**
`https://form-can.keela.co/dr-beverley-lee-foundation-bursary-application-form` · `https://form-can.keela.co/renee-flannery-endowment-bursary-application-form`

**Related route worth carrying:** LDAYS also promotes LDAO's **Roy V. Cooper Memorial Scholarship** ($1,000, Ontario-wide) — ⚠ narrowly scoped: *"pursuing a **bachelor of engineering or a bachelor of science in a physical sciences** discipline (please note: physical sciences do not include social sciences or technology majors)."*

**Programme subsidies — separate from the bursaries, and broader.** Verified on eight LDAYS programme pages today: *"Subsidies and payment plans are available for qualified individuals"*; *"Subsidies and sliding scale rates may be available. **Proof of income is required** if applying for financial assistance"*; *"**LDAYS will not let fees act as a barrier to anyone registering for our programs.**"* And one hard number: specialized tutoring *"will be offered at a **partially subsidized fee of $15 per session** for children who have a diagnosis of a Learning Disability."*

---

#### 6. Library-axis summary

16 candidate records across **9 library systems**. All eligibility prose verified verbatim unless noted.

| Library | Record | Service | Eligibility quoted? | Verdict |
|---|---|---|---|---|
| **Barrie PL** | S316 | Visiting Library Service (home delivery) | **YES — all six conditions verified verbatim, incl. the caregiver clause** | BUILD-PROGRAM |
| Barrie PL | S317 | Sensory Support Kits (Library of Things) | YES — Autism Canada kit text + contents + loan rules verbatim | BUILD-PROGRAM |
| Barrie PL | S318 | CELA route + assistive technology | YES — CELA sentence verbatim; DAISY sentence verbatim with one trivial variance (page says *"register with Centre for Equitable Library Access (CELA)"*, register paraphrased *"register with CELA"*) | BUILD-PROGRAM |
| **Midland PL** | S319 | **KultureCity sensory-inclusive certification** | **YES — full paragraph verified verbatim in a browser after a Cloudflare block** | BUILD-PROGRAM |
| Midland PL | S320 | Books on Wheels | YES — verbatim (page renders it title-cased) | BUILD-PROGRAM |
| Midland PL | S321 | C-Pen · reading bars · Cognitive Care Kits · DAISY · CELA | YES — all five verbatim, incl. *"or other cognitive disabilities"* | BUILD-PROGRAM |
| **Orillia PL** | S322 | Visiting Library Service | YES — four-condition list verbatim; catchment verbatim | BUILD-PROGRAM |
| Orillia PL | S323 | CELA · DAISY · assistive tech · Digital Membership | **PARTLY — CELA/DAISY/AT verbatim; the Digital Membership disability framing NO LONGER EXISTS** | BUILD-PROGRAM, **sub-claim rejected** |
| **Innisfil ideaLAB** | S324 | Sensory Room (bookable) | YES — purpose, therapist caveat, days, slot length, supervision rule all verbatim | BUILD-PROGRAM |
| Innisfil ideaLAB | S325 | Home Library Service | YES — verbatim; **contact gap CLOSED** | BUILD-PROGRAM |
| Innisfil ideaLAB | S326 | CELA registration route | YES — print-disability explainer + Copyright-Act exclusion verbatim | BUILD-PROGRAM |
| **Bradford WG PL** | S328 | Sensory Support Kit · Reader Pens · Light Therapy Lamps | YES — incl. *"Does not make medical claims. Consult a physician…"* verbatim | BUILD-PROGRAM |
| Bradford WG PL | S329 | CELA deposit collection + VictorReader DAISY | YES — loan periods and hold behaviour verbatim | BUILD-PROGRAM |
| **Collingwood PL** | S331 | CELA **and NNELS** · 7 DAISY players · magnifiers · infrared listening | YES — all four verbatim | BUILD-PROGRAM |
| **Wasaga Beach PL** | S332 | Books on Wheels · CELA · decodable dyslexia collection | YES — all three verbatim; **contact gap CLOSED** | BUILD-PROGRAM |
| **New Tecumseth PL** | S333 | CELA · Victor Reader DAISY · BrowseAloud · Virtual Membership | YES — all verbatim (Virtual Membership prose is on `/library-services/`, not the accessibility page) | BUILD-PROGRAM |

##### 6a. The three priorities the brief named

**Barrie PL Visiting Library Service — the caregiver clause, verified verbatim 2026-08-20.** This is the rare service *for the caregiver*:

> A person may be eligible for VLS if they meet one or more of the following conditions:
> They are not able to leave their home address or senior's residence without assistance
> They are confined to their home due to temporary immobilization because of accident, illness, or surgery
> They are confined to their home seasonally (winter conditions)
> They are the parents of multiples (eligible for up to one year of service)
> **They are the primary caregiver of a disabled or a critically ill individual, and are therefore unable to leave their home**
> They are physically unable to choose and/or transport library materials
> Applications will be reviewed by library staff. VLS Patrons must have a Barrie Public Library Membership.

**No age condition appears anywhere in the list** — the age-gate trap the brief flagged is answered by the source. Two of six conditions are explicitly disability/caregiver. ⚠ **A caveat the register missed and the row should carry verbatim:** *"The Library reserves the right to discontinue VLS at any time for any reason. **VLS deliveries are always contingent on the availability of volunteers.**"* Contact: **705-728-1010 · vls@barrielibrary.ca** (a dedicated mailbox). Non-resident membership **$100/yr**, verified.

**Midland PL KultureCity — a venue certification, not a borrowable kit; nothing of this class exists anywhere in Antonio's data. Partnership confirmed active, verbatim:**

> We've partnered with **KultureCity®** to help assist and accommodate patrons with sensory needs. Sensory bags from KultureCity, equipped with **noise cancelling headphones (provided by Puro Sound Labs), fidget tools, verbal cue cards, and weighted lap pads**, will be available at either service desk to patrons at MPL who may feel overwhelmed by the environment. **MPL staff will be trained annually.**
> Prior to visiting the library, families can download the free KultureCity App where they can view what sensory features are available and where they can access them. Also on the App is our **Social Story**, which will provide a preview of what to expect while visiting MPL.

**New today:** the funder is named — *"We gratefully acknowledge the financial support of **Huronia Community Foundation**, a public foundation serving the people of Huronia, in providing this service."* And the Cognitive Care Kits are *"Thanks to funding from the **Government of Ontario**… one of our **nine** themed cognitive care kits."* No fee is published for any of it; ask at either service desk, no application.

**CELA / NNELS routes.** CELA is a registration route at **six** of the nine systems (Barrie, Midland, Orillia, Innisfil, Bradford WG, Collingwood, Wasaga, New Tecumseth — eight, in fact). **Collingwood is the only NNELS route found anywhere in the area** and the quote is verified: *"Collingwood Public Library offers access to both Centre for Equitable Library Access (CELA) **and the National Network for Equitable Library Service (NNELS)**."* The most useful eligibility explainer for a caregiver deciding whether their family member qualifies is **Innisfil's**, verified verbatim including the boundary that prevents a wrong recommendation: *"A print disability, as defined in the Canadian Copyright Act, **does not include reading difficulties that result from low literacy levels**."* **Orillia** is the only source that settles the age question from the source: *"**Eligible patrons of all ages** will find a broad range of choices."*

##### 6b. ⚠ The Oro-Medonte / Tiny Township home-delivery reach — LEFT STRIPPED, deliberately

**I did not verify, restate, or reconstruct whether Barrie PL's Visiting Library Service delivers to Oro-Medonte addresses. The claim remains stripped, pending the #1 open phone call.**

To be precise about what I *did* record, because the two are easy to conflate: Barrie PL's **membership** page states that *"Barrie and Oro-Medonte Residents"* qualify for a free card, and I verified that sentence. **A membership rule is not a delivery rule.** Nothing in this document should be read as evidence about delivery reach into Oro-Medonte or Tiny.

Likewise for Tiny Township: I recorded Midland's and Wasaga's **membership** arrangements for Tiny residents (below) and nothing about delivery reach.

##### 6c. Library membership rules — municipality-scoped, reciprocal arrangements are ROUTING KNOWLEDGE

Recorded at the right grain, not shipped as services:

- **Barrie PL** — free to Barrie and Oro-Medonte residents, plus those who *"Work in Barrie · Attend school in Barrie (Kindergarten to post-secondary) · Own property or a business in Barrie · **Belong to Midland or Orillia Public Library AND live in Midland or Orillia** · **Live on a First Nations Reserve** · **Are Military personnel stationed at CFB Borden**"*; otherwise **$100/yr**. All verified verbatim.
- **Midland PL — MOVED, and improved.** The register's quote carried a year-scoped qualifier: *"**For 2024**, Tiny Township has made arrangements with MPL for the payment of non-resident membership fees."* **Today's page (browser-read) drops the year:** *"**Tiny Township has made arrangements with MPL for the payment of non-resident membership fees.**"* Also verified today and **new**: *"Students living in other communities but going to **high school in Midland** are also eligible for free MPL membership"*; non-resident fees **$200/yr household, $150/yr individual, $35 for 1 month**; renewal *"every 2 years for residents of Midland, and **annually** for all other memberships"*; replacement card $3. Free to *"all residents of Midland… those living on **Christian Island** or in Oro-Medonte"*; reciprocal with **Barrie, Orillia, Penetanguishene, Tay**. **Christian Island = Beausoleil First Nation.**
- **Orillia PL** — *"available at no charge to you if you live or own property in the **City of Orillia, Township of Oro-Medonte or Township of Severn**. **Chippewas of Rama First Nation** are also eligible… (By mutual agreement, OPL invoices each township directly for its residents' memberships.)"* Reciprocal free membership both ways with **Barrie and Midland**; **Georgian College and Lakehead University** students/faculty/staff also free. Paid: $15/1-month individual, $80/6-month family.
- **Innisfil ideaLAB** — Town of Innisfil.
- **Bradford WG PL / New Tecumseth PL** — NTPL states the shared rule: free to New Tecumseth plus the contracting municipalities of **Adjala-Tosorontio, Mono and Mulmur**, and free-and-reciprocal with **Bradford West Gwillimbury, Caledon, Essa, Innisfil and King Township**; non-resident $30/yr. *"We have gone fine free! Inter-Library Loans will continue to have an overdue fee of $1.00/day."*
- **Wasaga Beach PL** — Town of Wasaga Beach; also serves Tiny Township residents via a township-reimbursed non-resident membership.

##### 6d. Library-axis items that need a build-time note

- **S323 Orillia Digital Membership — the disability framing is GONE.** See §7.
- **S325 Innisfil Home Library — the contact gap is CLOSED.** The register said *"CONTACT: NOT PUBLISHED on either page — this is the gap."* The accessibility page today publishes **705-431-7410** and **accessibility@innisfilidealab.ca** (under "Feedback may be directed to"), at 967 Innisfil Beach Road. Ship the route as "contact the library" on those coordinates; the dedicated Home Library Service Coordinator line remains unpublished.
- **S332 Wasaga contact — CLOSED.** From the site's Contact Us page, loaded today: **544 River Road West, Wasaga Beach · 705-429-5481 · info.wbpl@wasagabeach.com**.
- **S333 NTPL branch contacts — now on NTPL's own page** (the register sourced them from the Adjala-Tosorontio township site): Memorial Branch (Alliston) 17 Victoria St. E., **L9R 1T3**, 705-435-5651 · D A Jones Branch (Beeton) 42 Main St. W., L0G 1A0, 905-729-3726 · Pam Kirkpatrick Branch (Tottenham) 139 Queen St. N., L0G 1W0, 905-936-2291. ⚠ The register's postal code for the Memorial Branch (L9R 1T3 vs the township page's value) should be taken from NTPL. **The self-contradiction is confirmed live**: the same page says *"both library branches"* in one place and *"all three branches"* in another. **There are three.**
- **S328/S329 Bradford WG — fetchability improved.** Both Iguana URLs are reachable by curl-UA today; the register recorded them as browser-only.
- **S331 Collingwood** — one dated detail to strip if carried: the page still says the public computers run **Windows 10**.

---

#### 7. Items that MOVED on verification

| Item | Register said | Verified today, 2026-08-20 |
|---|---|---|
| **S312 canonical domain** | *"`matthewshospice.ca` **301s to** `matthews.house` — store the canonical"* | **`matthewshospice.ca` is NXDOMAIN.** `dig` returns status NXDOMAIN with 0 answer records on A, ANY and NS; curl exits 000 on http and https; `www.` likewise. **It is not a redirect — the domain no longer resolves.** Canonical = **`https://www.matthews.house`**; programme page `…/memory-care-dementia-day-program` (200). |
| **S278 navigator extension** | *"705-527-4154 **poste 7258**"* | **ext. 258.** The agency-hosted referral form: *"call Céleste at **705.527.4154 ext. 258**."* No extension appears on the web page at all. |
| **S278 navigator NAME DRIFT** | Two names in two sources (Céleste Lalonde via La Clé's directory; Anne Gamble via ONFR); *"verify before publishing a person's name"* | **The web page names no person.** The referral form **on chigamik.ca**, linked from that page, names **Céleste Lalonde / celeste.lalonde@chigamik.ca**. ONFR's "Anne Gamble" is uncorroborated on the agency's own domain. **Form is undated → ship the role + ext. 258 + the email; treat the name as medium-confidence.** |
| **S278 French referral form** | *"published referral form ('Formulaire des services de navigation du système en français (FR)')"* | The link labelled **(FR)** on the **French** page resolves to `…_**ENG**.pdf` — an **English-only** form. `_FR.pdf` and `_FRE.pdf` both **404**. |
| **S264 catchment** | *"Area Served: **Barrie**"* (from nsmhealthline) | **Mackenzie Health's own page:** *"Service is available to individuals living within **York Region, Simcoe County and Muskoka**."* Barrie is the office, not the catchment. |
| **S264 referral route** | *"Contact for information"* / one Barrie number | **Split by region:** York + **South Simcoe** → Mackenzie Health's form; **North Simcoe Muskoka** → the NSM ABI Collaborative's form. Referral help **905-773-3038 / 1-800-362-7793**. Also: languages **English · French**. |
| **S296 operator** | Title: *"(**operated by** Alzheimer Society of Simcoe County)"* | **ASSC administers registration only** — *"ASSC handles the administrative registration process"*, and *"if an individual … goes missing, **do not contact ASSC**."* Barrie Police names **Senior Helpers** as the body that fits the devices, and lists ASSC among *"supported by"*. |
| **S296 ongoing cost** | *"**$500 one-time** including the transmitter; **annual battery/band supply free**"* | **CONTESTED between two live sources.** ASSC: *"$500, with **no additional fees at this time**… a **yearly supply**… annually for as long as you registered."* Barrie Police: *"**$500 for one year**. After the first year… **$120 annually or $10 per month**."* Ship $500 to enrol; **route the ongoing cost to the phone ledger.** |
| **S296 catchment** | *"Currently serving **Barrie, Innisfil, and Bradford**"* | Not on the ASSC page today. Today it names **police services**, not municipalities: *"available through the **Barrie Police, South Simcoe Police, and the Collingwood and Blue Mountains O.P.P.**"* Grain = police-jurisdiction, not municipality list. |
| **S259 catchment quote** | *"In 2023 the LDAYR expanded their geographical scope of services… **Simcoe County**"* attributed to the association | The sentence is **only on the eMentalHealth registry record** (self-updatable). **Absent from all 55 LDAYS pages.** Association's own hard rule: *"Candiates must reside in **York Region or Simcoe County**."* |
| **S259 delivery in Simcoe** | *"medium (where in Simcoe it delivers)"* | **Resolved.** Live LDAYS calendar: *"**August 20, 2026** 9:00 am – 4:00 pm **Summer Camp (Innisfil)**"* — today, in Simcoe. Registered venue list includes **Essa Public Library (Angus)**. |
| **S259 cost** | *"Fees: None (directory). ⚠ CONTESTED"* | **REJECTED.** Fees apply across the programme set; eight pages publish subsidy/payment-plan language; tutoring at *"$15 per session"* for children with an LD diagnosis; *"LDAYS will not let fees act as a barrier."* |
| **S259 assessments** | (the open question) | **LDAYS does not subsidise assessments** — *"there are **no current subsidies available for this service**"*, stated twice. Delivered by **Psychology Matters**, ASD testing **Barrie office only, additional fee**. Pricing unpublished. |
| **S260/S261 status** | full cycle stated, no status | **"Applications now closed."** printed today for both bursaries. |
| **S260/S261 eligible expenses** | *"recreation, therapy programmes and 'assistive devices and equipment'"* | **New rule, verbatim:** *"assistive devices and equipment (e.g., bikes, tablets) **following the guidelines of the Provincial SSAH program**."* |
| **S262 membership fee** | *"membership fee required to be eligible (**amount not published** on the bursary page)"* | **Published on `/join-us.html`: $25/year** (full or associate), Jan–Dec. **Adults 18+ with Down syndrome: free self-advocate membership.** *"Bursaries are not open to associate members."* **And a waiver: *"If the $25 fee is a barrier to membership, please email … to have this fee waived."*** |
| **S262 address** | *"PO Box 35086, Barrie, ON **L4N 5Z2**"* | Contact page today: *"DSASC **170 Steel St, Barrie, ON L4M 2G4** 705.817.1019."* |
| **S262 catchment quotes** | *"serves the geographical area known as Simcoe County - north of Toronto in Southern Ontario"*; *"a charitable organization providing support and information to families with a Down syndrome member"* | **Neither sentence is on dsasc.ca today** (home, about, join, contact all read). Source not located on 2026-08-20. Today: *"a group offering support to those with a family member living with Down syndrome."* |
| **S262 YADP ages** | *"all ages (Young Adults Day Program; …)"* | YADP is **20+**: *"Participants must be **20 years of age or older**."* Ratio 3:1; independent group participation required. |
| **S292 age gate** | *"'be **eight years of age or older**' and 'have an intellectual disability' (Special Olympics Ontario athlete criteria, quoted)"* | **The "8 years" criterion is not on the community page and I could not locate it anywhere on SOO's live site today** (`/get-involved/become-an-athlete/` redirects to a portal with no age rule; two other candidate paths 404). Ship **"intellectual disability"** only. |
| **S293 contact** | *"orillia.**coordinator**@specialolympicsontario.ca"* | Still valid (it is on SOO's district page as the generic coordinator seat, **with no person named for Orillia**), but the community site publishes a more specific address: **orillia.registrar@specialolympicsontario.ca**. |
| **S293 currency** | *"live registration, cancellation and news pages"* | **The Orillia site's newest dated content is 2020**; `/cancellations` and `/contact-us` **404**. Currency holds only at the **district grain** (SOO's own Central Ontario page, news-fresh to 2026-08-15, lists Orillia as a current staffed community). |
| **S297 "unread tail"** | *"Two further streams… unenumerated (Community Justice Program; Dual Diagnosis Case Management), plus a Transitional Rehabilitation Housing Program"* | **Enumerated:** TRHP (**Waypoint Director referral only**), **Forensic Supportive Housing Program** (ORB disposition required), **Adult Pre-Charge Diversion** (**investigating officer referral only**). *Dual Diagnosis Case Management* confirmed to exist on the adult-services roster; its own page not opened. |
| **S310 campus** | *"Barrie campus only within Simcoe"* | **Confirmed exactly.** Live intake table: *"Fall 2026 · **Barrie, Owen Sound**."* Georgian's footer campus list today: **Barrie · Midland · Orangeville · Owen Sound** — no Orillia. |
| **S312 eligibility** | three criteria | **Four.** The fourth is a real gate: *"**Responsive behaviours need to have a management plan.**"* Plus staffing not in the register: PSW toileting assistance, **RPN on site for medications**. |
| **S312 catchment** | *"Alliston / New Tecumseth area"* | **No catchment is published on the programme page.** Org-level: *"…to continue to **serve South Simcoe County**."* |
| **S345 email masking** | *"Cloudflare-masked to every fetcher"* | **Not Cloudflare — SchoolMessenger Presence CMS email obfuscation.** The **name** (Crystal Gronc) renders fine to a fetcher; the address renders as the literal `[email protected]` with no `mailto:` and no `@scdsb.on.ca` string in the HTML. |
| **S345 registration URL** | *"the board's own registration landing URL 404s"* | **Confirmed 2026-08-20** — 301s to `cms/one.aspx?pageId=12878907`, 404 body. **And the board's Special Education section (200) contains no link to the programme.** No reachable application route exists on the site today. |
| **S323 Digital Membership** | *"'If you are currently unable to visit the Library and want to access our Digital Library, you may be eligible for a Digital Membership' … a distinct, **disability-relevant** access route"* | **The page has been rewritten. That sentence is gone.** Today's eligibility is purely geographic: *"You are eligible to apply for a free Digital Membership **if you live or own property in the City of Orillia, Township of Oro-Medonte, or Township of Severn**, or if you are a member of the Chippewas of Rama First Nation."* Plus: *"if you **already have a Library card, you do not need to sign up** for a Digital Membership."* **The disability/homebound framing no longer exists — drop that sub-claim.** |
| **S319 Tiny Township arrangement** | *"**For 2024**, Tiny Township has made arrangements with MPL…"* | Year qualifier **removed** on the live page: *"Tiny Township has made arrangements with MPL for the payment of non-resident membership fees."* |
| **S325 contact** | *"NOT PUBLISHED on either page — **this is the gap**"* | **Gap closed:** 705-431-7410 and **accessibility@innisfilidealab.ca**, published on the accessibility page. |
| **S332 contact** | *"not published on the accessibility page"* | **Closed:** 544 River Road West, Wasaga Beach · **705-429-5481** · **info.wbpl@wasagabeach.com**. |
| **S252 cost** | *"the stress workshops are stated 'gratuits'; **the rest is not priced**"* | **The whole service is priced free, twice:** *"Ce service est **gratuit et confidentiel**"* and *"**Non, nos services sont entièrement gratuits.**"* |
| **S252 eligibility** | landing-page generic sentence | **A far stronger quote exists on `/services-offerts/`, uncited by the register**, naming **TDA/H (ADHD)** and gating on *"difficultés **légères ou modérées**."* |
| **S253 owner** | *"a county-wide multi-agency initiative"*, no lead named | **Owner named:** *"Comité de la mise en œuvre du comté de Simcoe (SCIC)"*, co-chaired from **Family Connexions of Simcoe Muskoka** and **EarlyON Simcoe North**; guide *"VERSION : MARS 2025"*; map *"Édité par SickKids : Février 2025."* |
| **S289 one quote** | SCRCS/CLH eligibility sentence attributed verbatim | **Not found in the PDF as written.** Re-derive before shipping. (All four French-capability quotes and the *"Certains services peuvent être offerts en français"* caveat **did** verify verbatim.) |
| **S295 fetch status** | *"403 to WebFetch, 200 to curl-with-UA and to jina"* | **200 LOADED-OK to curl-UA today**, 301 to `www.`. Bot-block confirmed, **not death**. New: updates line **705-725-7025 ext. 2919**. |
| **S328/S329 fetchability** | *"browser only"* / *"reachable only by browser"* | **Both 200 LOADED-OK to curl-UA today.** |
| **S316b URL** | `/get-a-card` | **301 → `/about-bpl/get-a-card`.** |
| **S319b URL** | `/membership/` | **301 → `/memberships-general-services/`.** |
| **S262/S260 SEAC seats** | listed | **Corroborated on DSASC's own About page today:** Amanda Burton (SCDSB), Stephanie Saunders (SMCDSB). |

**Movement count: 36 discrete items moved, split across 22 candidates.**

---

#### 8. PHONE ledger

Ranked. Each is an exact question with a number. Nothing below is a "call and see."

| # | Item | Number | Exact question |
|---|---|---|---|
| **1** | **S259 LDAYS — assessment pricing (the wedge)** | **(905) 884-7933 ext. 8** (Madison) or madison.alexandra@ldays.org | *"What does a psychoeducational assessment through your Psychology Matters partnership cost, all-in, for a child and for an adult; what does the ASD assessment in the Barrie office cost on top; how long is the current wait; and is any payment plan available given that you state there are no subsidies?"* |
| **2** | **S296 Project Lifesaver — ongoing cost, two live sources disagree** | **705-722-1066 ext. 234** (ASSC) — cross-check with Barrie Police **705-725-7025** | *"After the first $500 year, is there any further charge? Your page says '$500 with no additional fees at this time' and Barrie Police's page says '$120 annually or $10 per month' — which is correct as of today?"* |
| **3** | **S345 SCDSB — the application route** | **705-728-7570** (SCDSB, Midhurst), ask for **Crystal Gronc, ASD After School Social Skills Program Coordinator** | *"scdsb.on.ca/inclusiverecreationprograms 404s and Special Education doesn't link to it — what is the working URL or address for the initial application form, what is the coordinator's email, and when does Fall 2026 registration open?"* |
| **4** | **S259 LDAYS — 2026 bursary cycle** | **(905) 884-7933** / info@ldays.org | *"Your resources page says applications for 2026 closed August 7 at 3 pm — has the 2026 cycle been awarded, and when does the next cycle open? Are the amounts still $1,000 across the three streams?"* |
| **5** | **S260/S261 DSASC — current cycle + fee waiver** | **705-817-1019** / info@dsasc.ca | *"Both bursaries read 'Applications now closed' — is the 2026-27 cycle opening September 1 with an early-October deadline as before? And confirm the $25 membership fee waiver process for a family for whom the fee is a barrier."* |
| **6** | **S278 Chigamik — navigator identity and route** | **705-527-4154 ext. 258** | *"Is Céleste Lalonde still the French Language System Navigator, is ext. 258 still correct, and is there a French-language version of the referral form? The link on your French page labelled '(FR)' serves the English PDF."* |
| **7** | **S293 Special Olympics Orillia — currency** | orillia.registrar@specialolympicsontario.ca / orillia.coordinator@specialolympicsontario.ca | *"Which of your 12 sports are running in the 2026-27 season, on what days, and what does an athlete pay? Your website's most recent dated content is from 2020."* |
| **8** | **S292 Special Olympics South Simcoe — cost + age floor** | **1-888-333-5515 ext. 276** (Hellaina Rothenburg) | *"What does an athlete pay per season, and is there a minimum age to register?"* |
| **9** | **S262 DSASC — Young Adults Day Program next intake** | **705-817-1019** | *"Fall 2026 registration was published as closing August 21 at 4 pm — is there a waiting list, and when does the winter session open?"* |
| **10** | **S264 York-Simcoe Brain Injury Services — which form for which address** | **705-728-9143** or **1-800-362-7793** | *"For a family in [municipality], is the referral the Mackenzie Health form or the North Simcoe Muskoka ABI Collaborative form? Where exactly is the South Simcoe / North Simcoe line drawn?"* |
| **11** | **S297 CMHA — Dual Diagnosis Case Management** | **(705) 726-5033** | *"What are the eligibility criteria, catchment and referral route for Dual Diagnosis Case Management, and is it self-referral like the court streams?"* |

**Not on this ledger, deliberately:** the Barrie PL → Oro-Medonte / Tiny Township **home-delivery reach**. It is the pool's own #1 open call and belongs to whoever holds that item; I left the claim stripped and did not touch it.

---

#### 9. Named absences, with the grain of each stated

- **A Simcoe office for LDAYS** — absent. Verified by crawling all 55 pages plus the events calendar on 2026-08-20. LDAYS has one address (Richmond Hill) and delivers into Simcoe at **rotating venues** (Innisfil camp today; Essa Public Library, Angus). Grain: **no fixed Simcoe premises**, not "no Simcoe service."
- **An SOO athlete age floor** — absent from every Special Olympics Ontario page I could load on 2026-08-20. Grain: **absent from the operator's live web estate**, not "does not exist" — it may live in the registration portal behind a login.
- **A working SCDSB inclusive-recreation application page** — absent. Grain: **absent from the board's live site** (printed URL 404s; Special Education section carries no link), not "programme discontinued" — three dated seasonal pages prove it runs.
- **A French-language version of Chigamik's French-service referral form** — absent at the two obvious paths (both 404). Grain: **absent at the linked location and at conventional filename variants**; it may exist elsewhere unlinked.
- **A published catchment on the Matthews House Memory Care page** — absent. Grain: **absent at the programme page**; the organisation states "South Simcoe County" elsewhere on the same site.
- **A named Orillia Special Olympics coordinator** — absent from SOO's district roster (Barrie and South Simcoe both name a person; Orillia shows the seat only). Grain: **absent from the operator's public roster**, not "the seat is vacant."
- **A single named lead organisation for the S253 pathway** — absent as such; what exists instead is a **named committee (SCIC) with two named co-chair agencies**. Grain: **no single owner by design** — it is a multi-agency pathway with an owner for every step.
- **Cost for S292 (South Simcoe Special Olympics)** — absent from the community page. Grain: **not published**, not "free."

---

#### 10. Standing-rule compliance

- **Quoted both sides** on every correction: S296 cost and operator, S259 catchment and fees, S262 catchment and address, S264 catchment, S323 digital membership, S319 Tiny arrangement, S292 age gate, S289's one unverified sentence, and the Chigamik regulation-vs-agency service lists.
- **Every negative claim is timestamped 2026-08-20** and names its method (curl-UA / r.jina.ai / pypdf / browser / `dig`).
- **Registries were never used as currency.** nsmhealthline's "last completely updated October 2, 2025" and eMentalHealth's record are both marked as registry artefacts; agency legs were fetched for S264 and LDAYS instead.
- **Every absence names its grain** — §9.
- **No row is hedged on an unresolved fact.** S296's ongoing cost, S345's route, and S259's assessment pricing are *removed from their rows and sent to the ledger*, not softened inside them.
- **Future-dated facts are phrased true in both windows** — S260/S261 cycle, S262 YADP registration (closing the day after verification), S309's "no cost to players **in 2026**", S310's Fall 2026 intake and the Orillia campus closure, S345's per-term deadlines.
- **Bot-blocks distinguished from death throughout** — Midland (Cloudflare, browser-resolved, no CAPTCHA solved), Barrie Police (UA-dependent), e-Laws (JS-shell), Keela and akaraisin (JS SPAs, alive but uncitable), Mackenzie Health and Orillia PL 404s (site relaunches). The **one genuine death** is `matthewshospice.ca` (NXDOMAIN) — and it kills a domain, not a service.
- **No person's name is published that is not confirmed on the agency's own domain.** Céleste Lalonde is corroborated on chigamik.ca (undated document → medium confidence, role recommended for the row); Anne Gamble is not carried; the two S253 co-chairs are recorded here but recommended as **organisations** in the row.

---

---

# §2. ⚑ THE 17-ROW CATCHMENT FIX — per-row edit spec

**The defect, restated in one line.** Seventeen served rows write their catchment from *the area being
onboarded* rather than from *the body's own published reach*, and so omit **Barrie and Orillia** — the
service area's two largest cities, and the two that reach the Simcoe slice today
(`areas_in_text("I live in Barrie")` → `['simcoe']`, measured). This is the Karis lesson in reverse
(runbook item 6): there, a body serving eleven areas was scoped to one; here, bodies serving eighteen
municipalities are scoped to sixteen.

**Why it is individual edits and not one sweep: five more rows are genuinely sub-county and a blanket
pass would corrupt all five.** They are listed first, before anything else, so the build cannot sweep
them.

**⚑ AND THE COUNT ITSELF MOVED. 17 suspected → 16 candidate edits.** `prog_simcoe_linx_plus` is
**refuted by its own source**: the County publishes, in its own words, that *"Residents of the City of
Barrie and City of Orillia are considered outside Simcoe County's service area"* for LINX Specialized
Transit. That row's 16-municipality list is **correct** and must not be touched — §2.3. A refuted
suspicion is a result, and it is the sixth row this fix must not sweep.

## 2.0 ⛔ THE FIVE DO-NOT-TOUCH ROWS — these are CORRECT as they stand

| row id | `serves_municipalities` as carried — **do not change** | why it is right |
|---|---|---|
| `loc_class_south_simcoe` | `New Tecumseth\|Bradford West Gwillimbury\|Adjala-Tosorontio\|Essa\|Innisfil` | Community Living Association for **South Simcoe** — a south-Simcoe association, not a county body |
| `loc_clh_dss` | `Midland\|Penetanguishene\|Tiny\|Tay\|Springwater\|Severn\|Oro-Medonte` | CLH Developmental Support Services is the **north Simcoe** association |
| `loc_e3_community` | `Collingwood\|Wasaga Beach\|Clearview` | E3 is the **South Georgian Bay** association |
| `loc_community_reach` | `Midland\|Penetanguishene\|Tiny\|Tay` | North Simcoe accessible transit — a four-municipality operator |
| `prog_sgb_transitplus` | `Wasaga Beach\|Collingwood\|Clearview` | South Georgian Bay TransitPLUS is a three-municipality specialized service |

**Rule for the build session: any edit that adds `Barrie` or `Orillia` to one of these five is a
regression, not a fix.**

## 2.1 TIER 1 — SETTLED. Ship the edit.

### `loc_oh_athome_nsm` — Ontario Health atHome, North Simcoe Muskoka

**What we carry (verbatim):**
> `serves_municipalities` = `Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn` — **13 members, Barrie and Orillia absent.**

The row's own `address` field is **15 Sperling Drive, Suite 100, Barrie**. The row is headquartered in
a city it does not claim to serve.

**What the body itself says.** Ontario Health atHome's own postal-code region lookup — the API behind
`https://ontariohealthathome.ca/find-my-local-office/`, read off the page body in a real browser
because the page is JS-only, then queried directly — returns **North Simcoe Muskoka** for the Barrie
(L4M, L4N) and Orillia (L3V) forward sortation areas. **21 postal codes were tested.**

**Corroborated from a second, independent direction:** a Canadian Red Cross record states its
catchment as *"north of Hwy 89"* — which describes exactly the same set, and is also how a family in
Alliston will recognise which side of the line they are on.

**⚠ AND THE CORROBORATION IS WEAKER THAN THE SWEEP WROTE IT — corrected here rather than inherited.**
The sweep's S131 record claims the Ontario Health atHome page *"independently corroborates"* the
north-of-Hwy-89 line. **It does not.** Method, 2026-08-20: zero hits for "Highway 89" across five
OH atHome / healthline sources. **The only source for that phrasing is the 211 Red Cross record — a
registry.** The *boundary itself* stands on the body's own postal-code API, which is first-party and
strong; the *memorable phrasing* stands on one directory record. **Ship the boundary; attribute the
Highway-89 wording to the Red Cross rather than to Ontario Health atHome.**

**One noisy data point deliberately NOT written as a correction:** `L9R 1V1` (Alliston) returned
*Central West* while four other L9R codes returned *Central*. One disagreeing LDU against four is a
boundary artefact. **New Tecumseth stays Central.**

**THE EDIT:**
```
loc_oh_athome_nsm.serves_municipalities
  FROM: Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn
  TO:   Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn
  (13 → 15)
```
**Do not add** Bradford West Gwillimbury, New Tecumseth or Adjala-Tosorontio — they are **Central**,
not North Simcoe Muskoka, and that is the Hwy-89 line the row exists to encode.
`last_verified_date` → 2026-08-20.

## 2.2 TIER 2 — the four County-delivered rows: **SETTLED, and better than expected**

**The tiering rule was stated before the evidence landed so it could not be bent afterwards:** if
simcoe.ca published no catchment statement at all — the expected outcome — the edit would be specified
on the **CMSM-jurisdiction basis** with a confirming phone call marked.

**⚑ It did not come to that. simcoe.ca DOES publish a catchment statement that names Barrie and
Orillia, and the whole sweep missed it — because it is on the Municipal Partners page, not on any
programme page.**

`https://simcoe.ca/government/clk/municipal-partners/` — **200 LOADED-OK 2026-08-20**:
> "The County of Simcoe is composed of 16 member municipalities and, as an upper tier municipality,
> provides a wide-range of crucial public services to County residents in addition to providing
> paramedic and **social and community services to the separated cities of Barrie and Orillia**."

The County repeats it as standing boilerplate at the foot of its own news releases:
> "…provides crucial public services to County residents in addition to providing paramedic and
> **social services to the separated cities of Barrie and Orillia**."

**And this reframes the defect precisely.** The same page enumerates exactly the 16 members, and they
match our four rows' `serves_municipalities` string character-for-character. **Barrie and Orillia are
not members.** So the field is not wrong as a *member list* — **it is wrong as a *service area*, and
we stored the one where the other was needed.** That is the defect in one sentence, and it is a
cleaner statement of it than the sweep managed.

**Two of the four rows already say so in their own prose while their structured field denies it:**
- `loc_county_simcoe_social.service_system_region` = *"County of Simcoe (incl. Barrie & Orillia for
  social services)"*
- `prog_simcoe_subsidized_housing.plain_language_summary` = *"The County of Simcoe runs the
  rent-geared-to-income (RGI) housing waiting list **for all of Simcoe County plus Barrie and
  Orillia**"*

**The prose is right and the field is wrong, in the same row, in both cases.** A reader is told one
thing and the structure encodes another.

### Per-row: how strong is the evidence, row by row

| row | does a County source name Barrie/Orillia **for this programme**? | strength |
|---|---|---|
| `loc_county_simcoe_social` | **YES, directly.** The Municipal Partners sentence is about *"social and community services"* — this body's own name | **strongest** |
| `prog_simcoe_discretionary_benefits` (OW) | **YES, three ways.** (i) it is "social and community services"; (ii) the OW Contact page lists **County-operated OW offices inside both cities** — *"Barrie Ontario Works Office, 136 Bayfield Street, 4th Floor"* and *"Orillia Ontario Works Office, 250 West Street N, Unit#6"*; (iii) the OW Programs page's table of crisis centres *"located within the County of Simcoe"* lists shelters in **Barrie** and **Orillia** | **strongest** |
| `prog_simcoe_subsidized_housing` | **Indirectly but consistently.** The Access to Housing page publishes **no service-area statement at all**; its only geographic naming is the County-funded Housing Resource Centres — *"Empower Simcoe **(Barrie, Orillia, Collingwood, and Midland)**"*. Housing sits inside Social & Community Services, which the Municipal Partners sentence covers. Our own row's prose already says Barrie and Orillia | **inherited + corroborated** |
| `prog_simcoe_ontario_renovates` | **NO programme-level statement.** The only service-area line anywhere in the Ontario Renovates material is in the application package: *"Property must be your sole and principal residence and located in Simcoe County."* No grain break, no mention of the separated cities. Indirect but real: council report CCW 2026-182 spends the same OPHI/COCHI Service-Manager envelope on *"Blake St., **Barrie** Conversion for supportive housing" ($891,527)* and *"Lillian Crescent, **Barrie**, family rapid rehousing project" ($182,610)* | **weakest — inherited only** |

### Timestamped negatives (results, not failures) — all 2026-08-20

- **No catchment or service-area statement is published on the Housing Retention Program page, the
  Access to Housing page, the Affordable Housing Programs page, or the Ontario Renovates application
  package**, beyond the *"resident of Simcoe County"* / *"located in Simcoe County"* lines quoted
  above. Method: full-text search of the fetched bodies of all four.
- **The social-housing waitlist application publishes no service-area line in its served HTML** —
  Salesforce SPA, text client-rendered. Method: fetched 200, 405,432 bytes, grepped for
  Barrie/Orillia/Simcoe/"service area" → zero hits.
- **simcoe.ca publishes no Housing Services Act "Service Manager" designation statement** that could
  be found. Method: `simcoe.ca/?s="Service Manager"` returns only asset-management and HIFIS
  documents. The **child-care** equivalent *is* published (*"The County of Simcoe is the designated
  Child Care Service System Manager (CMSM)…"*) — **but it states no geography.**

### THE EDITS

```
loc_county_simcoe_social.serves_municipalities        + Barrie|Orillia   (16 → 18)
prog_simcoe_discretionary_benefits.serves_municipalities + Barrie|Orillia   (16 → 18)
prog_simcoe_subsidized_housing.serves_municipalities  + Barrie|Orillia   (16 → 18)
prog_simcoe_ontario_renovates.serves_municipalities   + Barrie|Orillia   (16 → 18)  ⚠ see below
last_verified_date → 2026-08-20 on all four
```

**⚠ Ontario Renovates is the one row that does not have its own quote**, and the honest options are
named rather than blurred: **inherit the department-level statement, or settle it on the phone.**
**The confirming call is marked** — County of Simcoe Housing Programs, **705-725-7215 ext. 1119** /
iah@simcoe.ca: *"Does Ontario Renovates serve homeowners in the cities of Barrie and Orillia, or only
the 16 member municipalities? Your application says only 'located in Simcoe County'."*
**Third-party corroboration that the pattern holds:** the OAICD directory's `Includes:` field for the
Simcoe County Infant and Child Development Program names **Barrie and Orillia** — an independent body
using "Simcoe County" in exactly the inclusive sense.

## 2.3 TIER 3 — OPEN unless a source settled it today

### The two LINX rows — **PROBE CLOSED 2026-08-20. They are not the same shape, and copying one row's catchment onto the other was the actual error.**

Both carried rows read live today: `simcoe.ca/residents/linx-transit/accessible-transit/`
(200, 171,741 B) · `…/support-persons-linx/` (200, 167,986 B) · the routes index (200) · Route 3 (200).

#### `prog_simcoe_linx_plus` — ⛔ **THE 16-MUNICIPALITY LIST IS CORRECT. DO NOT CHANGE IT.**

The County publishes a service area, and it names both cities, under its own heading
"CROSS-BOUNDARY TRAVEL":
> "**Note: Residents of the City of Barrie and City of Orillia are considered outside Simcoe County's
> service area, and must complete a cross-boundary application to use LINX Specialized Transit
> services.**"

and the scope rule twice over:
> "LINX PLUS+ service currently operates within 1 kilometer of our existing routes"
> "We provide door-to-door service only within 1 kilometre of our LINX Conventional Transit routes."

**The caution was right and this row was never part of the defect.** The reason is exactly the one
hypothesised — the two cities run their own, and the County names them:
> "If you're already registered with a specialized transit service in your home municipality, such as:
> Barrie (BACTS) · Orillia (OWLS) · TTC Wheel-Trans · YRT Mobility Plus · Peel TransHelp — You are
> automatically eligible for equivalent specialized transit services when visiting other regions in
> the Greater Toronto and Hamilton Area (GTHA)."

**→ the count moves: 17 rows suspected, 16 candidate edits. The seventeenth is refuted by its own
source, and that refutation is a result.**

**But "outside the service area" is not "cannot use it", and the difference is a route a Barrie or
Orillia family cannot get anywhere else. DEPTH-EDIT `prog_simcoe_linx_plus`** to add it, verbatim:
> "GTHA specialized transit providers have a mutual agreement to recognize each other's eligibility
> determinations. There is no need to reapply or undergo a separate assessment when travelling
> between service areas."
> "Contact your home transit agency (e.g., BACTS, OWLS). Request that a cross-boundary application be
> submitted to Simcoe County LINX Specialized Transit… Please allow at least one week's notice."

Named transfer hubs, quoted: **Barrie** — *"Royal Victoria Hospital – 201 Georgian Dr. (Main
Entrance)"*, *"Allandale GO Station – 24 Essa Rd."*; **Orillia** — *"West Orillia Sports Complex
(Rotary Place Arena) – 100 University Ave."*, *"Georgian College – 825 Memorial Ave."*, *"Lakehead
University – 500 University Ave."*; **York** — *"Bradford GO Station – 251 Holland St. E"*.
Also uncarried and worth the row: no-show fee **$5.00**, late-cancellation **$3.00**, *"A LINX
Smartcard cannot be used to pay the no show/late cancellation fee"*, *"A maximum of four No Shows
and/or late cancellations in one calendar month… will result in a five-day suspension of service"*,
ride time *"up to 80 minutes"*, ramp capacity **600 lbs**, and the disqualifier *"LINX PLUS+ is not
an attendant care service."*

#### `prog_simcoe_linx_support_person` — **DEPTH-EDIT the catchment. The 16-list UNDERSTATES it.**

**Does the County publish a service area for the card? No.**
**Timestamped negative: no geographic restriction on the LINX Support Person Card is published as of
2026-08-20; method: full-body read of `…/accessible-transit/support-persons-linx/` and of the parent
accessible-transit page.**

What it does say, verbatim:
> "The program allows a customer's support person to travel for free on Simcoe County LINX Transit
> conventional or specialized services."
> "The program is open to anyone who, due to a disability, cannot travel independently on conventional
> or specialized transit service."

The card covers LINX **conventional**, and conventional LINX plainly serves both cities — the County's
own route index names them as endpoints (*"Route 1 – Penetanguishene/Midland to Barrie · Route 2 –
Wasaga Beach to Barrie · Route 3 – Orillia to Barrie · Route 6 – Midland to Orillia"*), and Route 3's
live fare table treats them as **fare zones**: *"Zone1 | Barrie"*, *"Zone2 | Orillia"*, with stops
*"RVH, Barrie – 106"* and *"Memorial Avenue at OPP, Orillia – 380"*.

**THE EDIT:** carry the eligibility sentence as published, record that **the County publishes no
service-area limit for the card**, and do not confine the card's benefit to the 16 members.
Contact also moves: **1-866-893-9300 ext. 1210** · fax 705-726-9832 · transit@simcoe.ca (the row's
`notes` currently say "call 705-735-6901", and a sibling row says ext. 1353).

**⚑ OPEN, and it stays open.** The card's eligibility sentence states a **functional** test and **no
residency test** — but the County elsewhere calls Barrie and Orillia residents "outside Simcoe
County's service area" for the specialized service. **Whether a Barrie or Orillia resident may HOLD a
card, as opposed to benefiting from one on a LINX route, is not published as of 2026-08-20; method:
full-body reads of all four pages above.** Do not resolve it by inference. → phone ledger.

### The ten regional bodies — **PROBE CLOSED 2026-08-20. 10 of 10 SETTLED-ADD. 0 OPEN.**

They were briefed to stay OPEN unless a source settled them today. **Every one was settled by its own
published words**, so they move out of Tier 3 and into the shippable set. All ten sources read live
2026-08-20; each row currently carries some subset of the 16 lower-tier members with Barrie and
Orillia absent.

| body | row id | the body's own published words today | Barrie | Orillia | verdict |
|---|---|---|:--:|:--:|---|
| Karis Disability Services | `loc_karis` | Central District: *"Toronto, **Simcoe** & York"*. North District: *"Algoma & Sudbury, Nipissing, Almaguin, Muskoka, **& Orillia**"* | ✅ inclusive | ✅ **named** | **SETTLED-ADD** |
| DSO Central East | `loc_dso_central_east` | *"**We serve** Port Severn · York · Kawartha Lakes · **Simcoe** · Peterborough · Northumberland · Haliburton · Durham"* | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** |
| Children's Treatment Network | `loc_ctn_simcoe_york` | *"**Barrie Site – The Common Roof, 165 Ferris Lane, Barrie**"* and *"**Orillia Site – The Common Roof, 169 Front Street South, Orillia**"* | ✅ **site** | ✅ **site** | **SETTLED-ADD** |
| York Simcoe Autism Network | `loc_ysan` | *"Services through YSAN are available to families in **York Region and Simcoe County** who have a child with a diagnosis of Autism Spectrum Disorder (ASD) and are registered in the Ontario Autism Program"* | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** |
| Catulpa (Passport agency) | `loc_catulpa_passport` | *"available to **Simcoe County adults (18 years of age and older)**…"*; APSW: *"**Offices are located in Midland, Collingwood, Orillia, Barrie, and Alliston/Bradford**"* | ✅ **office** | ✅ **office** | **SETTLED-ADD** |
| Empower Simcoe | `loc_empower_simcoe` | *"Empower Simcoe has 2 day service sites, **40 Fraser Court in Barrie** and **35 West Street in Orillia**"* | ✅ **named ×2** | ✅ **day site** | **SETTLED-ADD** |
| Community Legal Clinic | `loc_simcoe_legal_clinic` | *"**Main Office: 71 Colborne St. E., Orillia**"* · *"**BARRIE – Every Monday → Drop-in from 2pm to 4 pm, 80 Bradford Street, Suite WW18**"* | ✅ **drop-in** | ✅ **HQ** | **SETTLED-ADD** |
| Networks of Specialized Care CE | `loc_cnsc_central_east` | *"**Central East Region covers the districts of Durham, Haliburton, Kawartha and Pine Ridge, Northumberland, Peterborough, Simcoe and York.**"* | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** |
| Kinark | `loc_kinark_central_east` | *"Kinark's Crisis Services across **Durham, Northumberland and Simcoe County**"*; *"**Simcoe County Child and Youth Crisis Services at 1-844-417-1945**"* | ✅ inclusive | ✅ inclusive | **SETTLED-ADD** |
| RVH Children's Development Services | `loc_rvh_childrens` | RVH **is in Barrie**; satellites include *"**Orillia — The Orillia Common Roof, 169 Front St. S.**"* | ✅ own city | ✅ **satellite** | **SETTLED-ADD** |

**The grain question, answered rather than assumed.** As a *municipal corporation* the County of Simcoe
excludes Barrie and Orillia, so "the County of Simcoe" read strictly would **not** settle them.
**None of these ten uses that strict formulation about its own service area** — nine say "Simcoe" or
"Simcoe County" in the ordinary census-division sense with no separated-city carve-out, and the tenth
(the legal clinic) says *"the counties of Simcoe and Haliburton"* while operating **out of Orillia**,
which settles it by conduct. The one place the strict corporate phrase does appear is YSAN's provider
blurb for Catulpa — immediately followed by Catulpa's office list naming Barrie and Orillia.

**⚠ Three caveats that must travel with the edits, or widening the rows creates a new error:**
1. **Karis — Orillia is served by the NORTH district**, a different office and phone (North Bay,
   705-789-1725, ndo@karis.org) from the Central district that covers the rest of Simcoe. An Orillia
   family routed to the Central number is routed wrong. Widen the catchment **and** carry the split.
2. **Empower Simcoe — widening the ORG row must not imply county-wide access to its PROGRAMS.**
   Family Support is *"Barrie, Bradford, Innisfil, Angus, and Base Borden"* only; Family Relief is a
   metes-and-bounds box. The org serves the county; several of its programmes do not.
3. **Catulpa — scope the PASSPORT row county-wide, not the respite rows.** Catulpa's respite and
   Family Resource service areas are narrower and name Orillia but **not** Barrie.

**And one row is NARROWER than the world, the opposite error:** **CTN's own catchment is wider than we
carry** — *"York Region and Simcoe County, as well as Central and West Toronto, Dufferin, Halton,
Peel, Waterloo and Wellington"*. Flagged, not silently widened: that is a cross-area change and it
belongs to whichever session owns those areas.

---

# §3. The Empower Simcoe `supportyourway.ca` stale-route correction — build-ready

**Rows affected:** `loc_empower_simcoe`, and the new S230 Family Relief row.
**Class:** *a live partner page routing families to a dead destination.* This is the second measured
instance in two areas (Surrey Place in Toronto was the first), and it is the pattern worth naming:
**we check OUR URLs for rot; we do not check whether a live partner page routes families somewhere
dead. A 200 on a partner's page is not evidence the route behind it works.** Both instances were
caught only because a verifier *followed the link* rather than confirming the page loaded.

### (a) The routing sentences on Empower Simcoe's own live page

Source: `https://www.empowersimcoe.ca/family-services/`, read in a driven Chrome tab **2026-08-20**
(curl gets a Cloudflare 403, not a page — a fetch failure here is a block, not a death). Two
occurrences, both verbatim:

> "The program's three main components—Family Relief funding, **supportyourway.ca**, and Residential
> Respite—strive to create greater opportunities for all family members to live actively and
> participate in community activities while giving parents and guardians time for themselves."

> "How to Access Services: … **Respite Information and Options: Visit supportyourway.ca to connect
> with a screened respite provider (Community Helper for Active Participation).**"

The second is the operative one: it is an instruction in a numbered how-to-access list, sitting
directly beside three live routes.

### (b) The destination, measured **2026-08-20T12:57:33Z**

```
https://supportyourway.ca
  → LibreSSL/3.3.6: error:1404B438:SSL routines:ST_CONNECT:tlsv1 alert internal error
  → curl: (35)   [TLS handshake fails; host resolves to 74.208.236.157 / 2607:f1c0:100f:f000::200]

http://supportyourway.ca
  → HTTP/1.1 302 Found   Location: https://www.respiteservices.com/
  → HTTP/2   301         location: https://www.respiteservices.com/index.html
  → HTTP/2   200         last-modified: Wed, 25 Jun 2025 14:14:31 GMT
```

**A family that types the address as published gets a TLS error page** — every modern browser tries
https first. A family that reaches it over plain http lands on a closure notice.

### (c) What the destination says, verbatim, today

> "Thank you for your involvement with RespiteServices.com / SupportYourWay.ca … Unfortunately,
> effective April 1, 2025, this site no longer operational. The Geneva Centre in Toronto, which has
> hosted the site since its launch, has made the difficult decision to end their role as owner and
> host of this site. Please contact your local host agency for further information regarding supports
> in your community."

### (d) The correct current route — and a correction to the sweep's own version

The sweep's premise was *"Catulpa is the correct current route."* **That is half right.** The dead
site's own successor list names **two** Simcoe host agencies:

> "Community **Simcoe** — Host Agency **Empower Simcoe · Catulpa Community Support Services** —
> Contact: **Empower Simcoe - Family Relief Program `familyreliefadmin@empowersimcoe.ca`** ·
> **Catulpa Community Support Services `catulparespite@catulpa.on.ca`**"

Catulpa's own words (`/programs/childrens-respite-services`, republished **Wed Aug 19 2026 20:18:19
GMT** — one day before verification):

> "As of April 1st, 2025, this site will no longer be operational… If you are currently using this
> service through Catulpa, please reach out directly to the appropriate contact listed below …
> **Children's Services** Whitney Moore … `wmoore@catulpa.on.ca` | (705) 733-3227 Ext. 2335 ·
> **Adult Services** Angie Bridekirk … `abridekirk@catulpa.on.ca` | (705) 733-3227 Ext. 2235"

⚠ **The two closure notices are differently worded** — Catulpa paraphrases (*"conclude its role in
maintaining this service"*) where respiteservices.com says *"end their role as owner and host"*.
**Quote whichever you cite to its own source; do not blend them.**

### (e) Build spec

1. **Do not store `supportyourway.ca` as a URL on any row.** If it is stored anywhere, remove it.
2. On `loc_empower_simcoe` and the S230 Family Relief row, record the fact plainly: *Empower Simcoe's
   Family Services page still tells families to "Visit supportyourway.ca"; that site stopped operating
   1 April 2025 and now redirects to a closure notice. Verified 2026-08-20.*
3. **Give BOTH live routes**, because the closure notice itself names both — Empower Simcoe Family
   Relief `familyreliefadmin@empowersimcoe.ca` / 705-726-9082 ext. 2259; Catulpa
   `catulparespite@catulpa.on.ca`, children's ext. 2335, adults ext. 2235.
4. **Do not claim a province-wide replacement exists.** Catulpa's published position is that one is
   being *sought*, not that one is in place.
5. Honest phrasing: *"The respite-provider matching website Empower Simcoe's page points you to has
   been shut down since April 2025. Two Simcoe agencies took over that function — Empower Simcoe and
   Catulpa — and both publish a direct human contact. Call or email one of them rather than the
   website."*

### (f) And the split behind it, both sides verbatim — because a family must know which agency is theirs

**Empower Simcoe — Family Relief Program:**
> "**Geographic Area: The area bounded by Elmvale with Horseshoe Valley Road to the north, 9th line of
> Oro to the east, Simcoe County boundary to the south, Highway 27 up to Thornton and Base Borden
> from Highway 27 to 90 on the west.**"

**Catulpa — Children's Respite Services:**
> "available to **families residing in Orillia, Midland, Collingwood, Alliston, and surrounding
> areas** who have a school-age child (up to 18 years of age) with a confirmed diagnosis of a
> developmental disability (IQ below 70)."

They are complementary, not overlapping, and **neither covers the whole county.** Empower holds a
metes-and-bounds box centred on Barrie–Innisfil–Base Borden; Catulpa holds the four outlying towns.
**Do not paraphrase Empower's boundary into a municipality list — it does not map cleanly onto one.**

---

# §3b. ⚑ THE CHIGAMIK SPEC — ADJ-15's condition, ACTIONED

**The condition, and why it is here.** ADJ-15 ruled S277 ships, *"with a condition attached to the
ruling, and it is not optional: the regulation paragraph must be quoted in the record's rationale so
a build session can re-judge it."* That condition was ratified at close-out and had **no owner** —
the close-out's own diagnosis of why it nearly went unactioned. It is discharged here, and
**re-confirmed against the live consolidated regulation on 2026-08-20.**

### The regulation, confirmed live today

Source: **O. Reg. 398/93, DESIGNATION OF PUBLIC SERVICE AGENCIES**, made under the *French Language
Services Act*, `https://www.ontario.ca/laws/regulation/930398`.

**Method, stated because it is exactly the trap this wave keeps measuring:** a direct curl with a
browser UA returns **HTTP 200 — and a JavaScript shell**, 1,681 characters reading *"e-Laws needs
JavaScript to function properly"*, with **no Schedule content at all**. That is a 200 that is not a
read. The working route was `r.jina.ai`, which returned the full 64,914-byte consolidated Schedule;
"Chigamik" appears exactly once, and ¶35, ¶35.0.1, ¶35.1 and ¶36 were read around it to confirm the
paragraph sits in situ. **Verified by body, not by status code.**

**¶35.0.2, verbatim:**
> **35.0.2** Centre de santé communautaire Chigamik Community Health Centre in respect of the
> following programs carried out on behalf of the Ministry of Health:
>
> i. Primary Care Services.
>
> ii. Community Outreach, **French Language System Navigation**, Mental Health and Addictions
> Counselling, Physiotherapy and Nutrition Services.
>
> iii. Administration and Management.

**Currency of the consolidation:** the amending-instrument citations inside the consolidated text run
to **O. Reg. 181/25 and O. Reg. 332/25** — amended through 2025. (The e-Laws currency banner renders
client-side and does not survive the jina route; the 2025 citations *inside the text* are the evidence
that can be stood behind, and that distinction is the honest one.)

**The scope note a later re-judge needs — the whole point of the condition.** The designation is
**programme-scoped, not organisation-scoped**, and **French Language System Navigation is designated
in its own right**. So the row's hook is statutory rather than inferred: navigation is the designated
service, the disability hook is the population navigated *for*, on the same footing as the 211 bodies
we already carry. **A session that wants to narrow the scope call can do it against the paragraph
above without re-fetching anything.** That is what the condition was for.

### The catchment rule that carries the row — in Chigamik's own French

`chigamik.ca/fr/a-notre-sujet/devenez-client`, loaded 2026-08-20:
> Habiter dans la zone de service qui comprend Midland, Penetanguishene, le canton de Tiny ou le
> canton de Tay.
> **Si vous préférez recevoir les services en français ou que vous en avez besoin, vous devez habiter
> dans la zone de service ou dans la plus vaste région de Simcoe Muskoka.**

And a third line **not in the register**, applying the same widening to Indigenous residents:
> Si vous vous identifiez en tant que personne des Premières nations, Métis, Inuit, ou autochtone
> urbain, vous devez habiter dans la zone de service ou dans la plus vaste région de Simcoe Muskoka.

**Grain, stated:** the anglophone catchment is four north-Simcoe municipalities; the francophone **and
Indigenous** catchment is the whole of Simcoe Muskoka. **A Barrie or Orillia francophone family IS in
catchment.** Carry it as a routing fact — it is the single thing a caregiver cannot get anywhere else,
and it is invisible on every finder and directory.

⚠ **A boundary the build must not blur.** The quoted criteria are headed *"soins de santé primaires"*.
The widening is stated **inside the primary-care eligibility block**. The community programmes are
separately and unconditionally open (*"Nul besoin d'être client inscrit de Chigamik pour participer
aux programmes gratuits — tous sont les bienvenus!"*) and the navigation service states its own
geography. **Do not paste the Simcoe-Muskoka widening onto every Chigamik service without saying
which one it governs.**

### Both sides quoted — the agency's list is not the regulation's list

| O. Reg. 398/93 ¶35.0.2 | Chigamik's own accreditations page |
|---|---|
| Primary Care · Community Outreach · **French Language System Navigation** · Mental Health and Addictions Counselling · Physiotherapy · Nutrition Services · Administration and Management | Soins de santé primaires · Services de diététiste · **Programmes d'éducation sur le diabète** · Services de santé mentale · Physiothérapie · **Navigation des services de santé en français** · **Programmes de promotion de la santé** |

The agency adds diabetes education and health promotion and drops Community Outreach and
Administration. **The regulation governs.** Carry the regulation's list and note the agency's wording
is looser. (That page's WP `modified` is **2023-03-25** — not fresh; currency for the organisation
comes from elsewhere on the same site: `carrefour-sante-communautaire-2` modified **2026-08-18**,
board page 2026-08-12, four more pages inside the last month. **The FLSA designation is a statutory
fact and does not depend on page freshness.**)

**Contact:** 287, promenade Bayshore, Midland ON L4R 0H1 · **705-527-4154** · fax 705-526-2870 ·
Mon 8h30–16h, Tue–Thu 8h30–19h30, Fri 8h30–16h, closed 12h–13h daily.

**⚠ The NAME DRIFT resolved, and the rule that comes out of it.** The register flagged two different
personal names for the French-language navigator. The agency-hosted referral form names **Céleste
Lalonde** and gives **ext. 258 — not the ext. 7258 the register carried**. The web page names no
person. **Ship the ROLE and the extension from the form; do not publish a person's name that the
agency's own live page does not carry.**
*(Incidental find worth a line in the row: the French page's "(FR)" form link serves an
English-only PDF.)*

---

# §4. Simcoe's grid disposition lines — drafted, for `notes/coverage_grid_dispositions.csv`

`audit_coverage_symmetry.py` reports **exactly five UNDISPOSITIONED cells for simcoe** today
(run 2026-08-20):

```
  simcoe
    ** UNDISPOSITIONED housing_stability_fund         filled in 5/6 areas · cmsm
    ** UNDISPOSITIONED property_tax_relief_disability filled in 5/6 areas · cmsm
    ** UNDISPOSITIONED low_income_transit_fare        filled in 5/6 areas · either
    ** UNDISPOSITIONED adapted_inclusive_recreation   filled in 5/6 areas · municipal
    ** UNDISPOSITIONED homemaking_support             filled in 4/6 areas · cmsm
```

That is the same five the dossier's §4a handoff table holds, and the count is correct rather than a
defect: **writing a disposition is a build action, and the sweep was research + critic.** This section
is the build action, specified.

**⚠ Two of the five answer at a DIFFERENT TIER than the grid predicts, and the grid's tier is a
hypothesis about how the landscape is organised, not a description of what is there** (dossier §5).
`homemaking_support` is flagged `cmsm`; in Simcoe it is delivered by a community agency scoped to one
municipality, and the County does not deliver it at all. `property_tax_relief_disability` is flagged
`cmsm`; Simcoe needs **up to three instruments** because two of its eighteen municipalities are
separated cities with their own tax base. Neither is a miss. **Read the landscape, not the label —
including when the label is ours.**

**Valid dispositions are `row` · `verified-absence` · `not-applicable` · `phone-pending`.** A `row`
disposition must name row ids that resolve, or the audit rejects it — so every line below is
conditional on its rows actually being built in the same session.

## The five lines, CSV-ready

**All five are verified as of 2026-08-20 — none is provisional.** Two carry a build dependency rather
than an evidence gap: line 2's rows do not exist yet, and line 3's row id is new. The audit rejects a
`row` disposition whose ids do not resolve, so **write each line in the same session that builds its
rows.**

### 1. `housing_stability_fund` → **row** — and the row already exists
**⚠ The sweep filed the Housing Retention Fund as a NEW build. It is already carried**, with the same
figures, inside `prog_simcoe_discretionary_benefits` (*"Housing Retention Program (first/last/arrears/
moving, $1,500/$3,500 per 24mo)"*). **DEPTH-EDIT, not BUILD** — and the disposition points at the
existing row so the audit's id check resolves.
```csv
simcoe,housing_stability_fund,row,prog_simcoe_discretionary_benefits,https://simcoe.ca/residents/housing/housing-retention-program/,2026-08-20,"County of Simcoe Housing Retention Fund, verified live on the County's own page 2026-08-20; the register's figures are exact. Verbatim: 'Singles or couples may be eligible for up to $1,500 within a 24-month period'; 'Families may be eligible for up to $3,500 within a 24-month period'; 'Must be a current resident of Simcoe County'; apply by phone, 705-722-3132 ext. 1833. THE DISABILITY HOOK IS THE ODSP-ONLY STREAM and it is the depth this cell was missing: 'First Month's Rent (FMR) - issued only to ODSP recipients receiving basic needs.' Documentary prerequisites verbatim: utility arrears need 'A disconnection notice in the applicant's name' AND 'An application to LEAP must be submitted'; rental arrears need 'An N4 notice'. Also 'Utilities/rental arrears assistance is only issued once per address' and 'HRF does not reimburse expenses already paid.' QUOTE BOTH WAYS: the County's OW Programs page describes the same fund WITHOUT the ODSP restriction ('First or Last Month's Rent, Moving Expenses, Rental/Utility Arrears') - the ODSP-only limit on First Month's Rent appears ONLY on the dedicated HRF page. Carry the HRF page's wording; do not present the OW page's looser wording as the rule. ALREADY CARRIED inside prog_simcoe_discretionary_benefits with the same dollar figures - the work here is the depth-edit (the ODSP-only FMR stream, the LEAP and N4 prerequisites, the once-per-address rule), not a new row. Catchment: the County delivers this to Barrie and Orillia as well as the 16 members - see the Municipal Partners statement in the catchment fix."
```

### 2. `property_tax_relief_disability` → **row** — three instruments, one of them unlocated
**The shape was settled before the checks and the checks confirmed it:** the area needs **up to three
instruments** — the County (upper tier, 16 members), **Barrie** and **Orillia** (single tiers).
⚠ **This line only validates once the rows are built** — neither `prog_simcoe_property_tax_relief`
nor `prog_barrie_property_tax_deferral` exists in `data/` today, and the audit rejects a `row`
disposition whose ids do not resolve. Build the rows in the same session as the line.
```csv
simcoe,property_tax_relief_disability,row,prog_simcoe_property_tax_relief|prog_barrie_property_tax_deferral,https://innisfil.ca/resident-services/property-taxes,2026-08-20,"THREE INSTRUMENTS, NOT ONE - the grid's cmsm tier is a hypothesis and Simcoe answers at two tiers because two of its eighteen municipalities are separated cities with their own tax base. (1) THE COUNTY, By-law 7071-24, administered by the lower tiers and verified 2026-08-20 in the Town of Innisfil's words: 'We administer the County of Simcoe's property tax relief program (By-Law 7071-24) for low-income seniors and low-income persons with disabilities... cancellation of tax increases up to $250 annually', qualifying as 'A low-income person with disabilities who receives financial assistance under the Ontario Disability Support Program Act', 'have owned the property for at least 12 consecutive months before the application', apply 'annually between June 1 and December 31'. THE BY-LAW NUMBER IS REAL AND COUNTY-ATTRIBUTED BY A MEMBER MUNICIPALITY, BUT THE DOCUMENT IS ON NO COUNTY PAGE as of 2026-08-20, method: simcoe.ca site search returns no by-law; the commonly-requested-bylaws page lists no tax-relief by-law; simcoe.ca/government/clk/bylaw/ is a 404; the County's own by-law PDF URL convention was probed across all 36 month paths from 2024 to 2026 with zero 200s; two web searches surfaced other County by-laws by that exact pattern but never 7071-24. THE LOWER TIERS PUBLISH DIFFERENT AMOUNTS OF THE SAME BY-LAW - Midland publishes only a December 31 deadline and no ownership rule; Innisfil publishes the June 1 window and the 12-month rule. Quote the municipality the family lives in. (2) BARRIE's deferral, ODSP route with NO AGE FLOOR: 'available to any property owner aged 65 or older and/or any individual who is currently receiving benefits under the Ontario Disability Support Program', and 'A new application must be completed each year by August 31.' PHRASE IT TRUE IN BOTH WINDOWS: 'Barrie's deferral must be re-applied for every year, by August 31' - never 'the deadline is August 31, 2026'. CURRENCY CORRECTION: the 'Updated: February 12, 2026' stamp the sweep recorded belongs to barrie.ca's site-wide encampment alert, not to the deferral page, which carries no date and still uses a 2022 worked example. (3) ORILLIA'S s.319 BY-LAW IS UNLOCATED. THAT IS NOT AN ABSENCE - the Municipal Act obliges it. The answer to an Orillia family must be 'the City runs one, ask for it', NEVER 'there is none'."
```

### 3. `low_income_transit_fare` → **row** — the Innisfil row, with the absences named at their grain
**This is the disposition most likely to be quietly dropped** (an absence takes work and produces no
row) **and it is the one where dropping it lets the model invent a programme.** The cell is filled in
5 of our 6 areas, so a model reasoning by analogy from Toronto's Fair Pass will manufacture a Simcoe
equivalent unless the absences are written down.

```csv
simcoe,low_income_transit_fare,row,prog_innisfil_fair_transit,https://online.innisfil.ca/Transit,2026-08-20,"FILLED IN ONE MUNICIPALITY ONLY. Innisfil's Fair Transit Program is the area's only income-tested fare product, and its eligibility was read at source on 2026-08-20 (online.innisfil.ca/Transit is server-rendered HTML, 16688 B, not a JS wall and not a PDF): 'Only Innisfil residents in households below the Low Income Cut-Off established by Statistics Canada or currently receiving Ontario Works or Ontario Disability Support Program payments will be eligible.' ODSP receipt is a CATEGORICAL route parallel to the income test, which puts this row on firmer in-scope footing than the four income-only recreation rows. Full after-tax LICO table published on the form (family of 1 $21,637 through 7+ $56,746). Confirmed live: two free return trips to the Innisfil Food Bank each month; the monthly cap moved from 30 to 50 subsidized trips and the Town covers up to $10 of a trip fare, under a distance-based pricing structure introduced 2026-07-01. THE DISCOUNT SIZE IS NOT PUBLISHED as of 2026-08-20 (method: full-body reads of the Town transit page and of the complete application) - the 2019-era '50 percent' figure appears on neither live source; the row ships with the discount unquantified and the amount goes to the phone ledger. Omit rather than hedge. VERIFIED ABSENCE of an income-tested fare on SIX other systems, method = complete published fare table read in the live page body on 2026-08-20: Barrie Transit, Orillia Transit/OWLS, County LINX (per-route zone matrix; there is no standalone LINX fares page - that URL is a genuine 404), Mid-Pen Transit, Colltrans, Wasaga Beach Transit. GRAIN: the service area runs SEVEN separately-governed transit systems, not three - the sweep's area-wide absence was an accurate enumeration attached to a false conclusion, and the four previously-unswept systems are now swept and absent rather than unknown. Orillia's affordable transit initiative reduced fares are a UNIVERSAL reduction with a published end date, NOT income-tested; it does not fill this cell and must never be presented as though it does. DO NOT read the absence as 'no disability fare': all seven systems publish a disability provision - CNIB free fare on Barrie, Orillia and Wasaga Beach, and support-person free travel on all seven (Wasaga Beach's is the eighth such provision and was in no candidate record). NAME COLLISION, the reason this find was lost once already: prog_innisfil_fair is Fee Assistance In Recreation, a different department's recreation subsidy - the two rows must carry disambiguating names. AND THE COLLISION HIDES A REAL LINK: 'If eligible for the Fair Transit program, you will also be automatically approved for the Town's Fee Assistance in Recreation program' - one tick-box, no second application, so a program_interaction must record the auto-approval or we send that family to file a form they do not need."
```

### 4. `adapted_inclusive_recreation` → **row**
```csv
simcoe,adapted_inclusive_recreation,row,prog_barrie_inclusion_services,https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services,2026-08-20,"City of Barrie Inclusion Programs & Services, verified live 2026-08-20 with the eligibility prose found in the page body. Quoted gate: 'The City is dedicated to providing meaningful recreation opportunities for participants experiencing disability through both adapted and integrated program options', plus a published support-need test ('Need or currently have additional support in a school setting; Have a safety plan in place at their school setting; Engage in behaviours often that could affect their safety or the safety of others; Need extra support at home for personal care such as feeding or toileting; Are currently using services from a disability or mental health agency'). Ages 4-21 for camps with adult camp programming in summer. TWO THINGS THE ROW MUST CARRY OR IT MISLEADS: the one-to-one support is NOT free ('There is an additional cost and separate registration required for inclusion one-to-one support staff') and it is NOT guaranteed ('it is not guaranteed that Inclusion One-to-One Support Staff will be available for the date(s) and time(s) requested'). The Summer camp one-to-one support subsidy is named but unpriced - phone ledger, not a guess. GRAIN: this cell is filled MUNICIPALLY, not county-wide; Barrie is one of at least eight municipalities in the service area publishing an inclusion or support-person recreation provision and the others are separate rows."
```

### 5. `homemaking_support` → **row + qualifier**
```csv
simcoe,homemaking_support,row,prog_ils_simcoe_homemaking,https://ilssimcoe.ca/programs/homemaking-services/,2026-08-20,"Independent Living Services Simcoe County's Homemaking Program, verified on ILS's own page 2026-08-20 (wp-json modified 2025-07-09). THE QUALIFIER IS THE CONTENT OF THIS LINE and the cell is NOT filled county-wide: 'This program is available in Barrie & area only at this time.' Eligibility verbatim: 'Be an adult with a physical disability or a senior 55 years or older; Be able to direct your own care; Have a safe home environment; Live within the Barrie and Area region; Be able to provide the cleaning equipment and products required.' Exclusion the sweep missed, also verbatim: 'Homemaking services are not available to individuals already receiving government-funded support services that include a homemaking service.' Dose: 'a minimum one-hour visit up to a maximum of four hours per month', Mon-Fri 8-5. Cost from ILS's own words rather than the 211 record: 'The ILS homemaking service is a fee-for-service program that is subsidized by Ontario Health with a subsidized rate based on your income.' GRAIN, and it runs the OPPOSITE way to the rest of this area's catchment work: Barrie is a SEPARATED CITY, so this programme does NOT serve the County's 16 member municipalities - a Midland or Alliston family must not be routed to it, and everywhere outside Barrie and area the honest route is Ontario Health atHome. THE COUNTY DOES NOT DELIVER HOMEMAKING AT ALL, method named: the simcoe.ca WordPress REST API, which indexes full page BODY text, returned zero hits across all 466 pages and 667 posts, and the County's own division page enumerates its five departments exhaustively. TIER CORRECTION: the grid flags this cell 'cmsm'; in Simcoe it is answered by a community agency scoped to one municipality. Finder 02 said FILLED and finder 03 said VERIFIED ABSENCE and both were right - what was wrong was the tier (ADJ-01)."
```
**Not an absence** — but the qualifier is the whole content of
the line: ILS Simcoe's Homemaking Program serves *"the Barrie and Area region"* only, and **the County
does not deliver homemaking at all** (method: the simcoe.ca WordPress REST API, which indexes full
page *body* text, returned zero hits across all 466 pages and 667 posts, and the County's own division
page enumerates its five departments exhaustively). Everywhere outside Barrie and area the honest
route is **Ontario Health atHome**. Finder 02 said FILLED and finder 03 said VERIFIED ABSENCE, and
**both were right** — what was wrong was the grid's `cmsm` tier for the cell (ADJ-01).

---

# §5. PHONE ledger — PHONE stays PHONE

**Ranked as the close-out ranked them (dossier §9h / §9i), by what it costs a family. None of these is
a row-hedge: where a fact is unresolved the row omits it.**

1. **[TOP] Barrie Public Library — Visiting Library Service: does delivery reach ORO-MEDONTE
   addresses?** `vls@barrielibrary.ca` / Barrie PL main line. **The site self-contradicts.** Bundle
   two standing questions into the same call round: the Wasaga Beach / Tiny "Books on Wheels"
   delivery area, and Midland's BoW delivery area (its page is silent).
   *Cost if wrong: a homebound family in a no-library township is promised a delivery that never
   comes — and it sits directly on the Tiny Township reimbursed-membership choice (dossier §4c),
   where we are otherwise telling a family which library to pick.*
   **Blocks the home-delivery claim on S342 (Oro-Medonte), which stays STRIPPED pending this call.**
2. **Hospice Huronia — admission criteria. 705-549-1034.** The question ADJ-16's "4 OUT" tally
   silently absorbed: its criteria were never read (the only source was an unread referral PDF).
   **Corrected: it is a PHONE item, not an OUT.** Ask whether admission names disability, medical
   fragility or a disability-shaped population (ADJ-13's test), or prognosis alone.
   *Cost if wrong: an under-65 palliative family in Penetanguishene gets an answer built on a
   document nobody read.*
3. **SCDSB — ASD After-School Social Skills: the coordinator email + the live registration URL.**
   Crystal Gronc, ASD After School Social Skills Program Coordinator. The email is printed on the
   page but Cloudflare-masks to every fetcher; the board's own registration landing URL 404s.
   *Cost if wrong: we name a free board-run programme and cannot tell a family how to apply.*
   **Unblocks S345's route.**
4. **Borden Family Resource Centre — Special Needs & Inclusion Support depth. 705-424-1200 x3994.**
   What do "information, support and referrals" actually reach, and **do they hold waitlist-portability
   knowledge for posted families?** A posted military family's provincial waitlist positions do not
   travel — that is the whole reason this body matters to us.

**RETIRED (mis-premised, do not call):** the two library-contact items superseded by contacts found on
the pages themselves — Innisfil Home Library **705-431-7410**, Wasaga Beach **705-429-5481 x2260**.

## Cluster B additions (municipal), 2026-08-20 — each rides on a SHIP and blocks nothing

| # | Who | Number | Exact question |
|---|---|---|---|
| B1 | Barrie Inclusion Services (S001) | **705-739-4220 ext. 4773** | "What does Inclusion One-to-One Support cost per program, and what does the Summer camp one-to-one support subsidy cover — a percentage, a flat amount, or a full waiver — and is there an application separate from the Inclusion Participation Form?" |
| B2 | Orillia Recreation / camps (S010) | **705-325-4386** | "Is there any fee to a family for the Day Camp Buddy Program on top of the day-camp registration fee, or is the Buddy provided at no additional charge?" |
| B3 | Penetanguishene Recreation (S030) | **705-549-7453 ext. 231** | "Two published contacts for Access to Affordable Recreation disagree — the web page lists one mailbox and the application PDF another, both at ext. 231. Which is current? And what subsidy rate or annual cap applies — the policy page publishes none." |
| B4 | Town of Wasaga Beach (S045) | **705-429-3844** | "How does a visitor borrow one of the Town's four Mobi-chairs — where are they kept, is there a booking or sign-out process, and which of Beach Areas 2, 4 and 5 has one available?" |
| B5 | Town of Innisfil Customer Service (S267) | **705-436-3710** | "What is the size of the Fair Transit discount under the distance-based pricing that started 2026-07-01 — a percentage off the flat fee, a reduced flat fee, or a larger Town subsidy than the standard $10 per trip?" |
| B6 | BWG Inclusion Coordinator (S034) | **905-775-7529 ext. 8307** | "What is the additional fee for one-to-one Inclusion support, on top of the general camp registration fee, for the one week per child that is available?" |
| B7 | County of Simcoe LINX | **1-866-893-9300 ext. 1210** | "May a City of Barrie or City of Orillia resident **hold** a LINX Support Person Card, or is the card only issued to residents of the sixteen member municipalities? The eligibility sentence states a functional test and no residency test, but Barrie and Orillia residents are called 'outside the service area' for LINX Specialized Transit." |

## Cluster C additions (providers), 2026-08-20

| # | Who | Number | Exact question |
|---|---|---|---|
| C1 | **Alliston Lions Club** — Health & Welfare Committee | **705-435-4012, press 2** | "Does the Health and Welfare Committee still lend wheelchairs, walkers and bathroom equipment? What deposit do you take, and how do I book an appointment?" *(the loan service is absent from the homepage; the site's newest dated item is May 2025 — no dated currency evidence)* |
| C2 | **Deaf Access Simcoe Muskoka** | **705-728-3577** (TTY 705-728-3599) | "Your website shows two Barrie addresses — 11 Victoria Street Suite 214 and 20 Anne St. South Unit 9. Which one do people come to?" *(both live today in the EN and FR footers, identical phones — omit the street until settled)* |
| C3 | **Brain Injury Services Muskoka Simcoe** | **705-734-2178** | "Your contact page says 121 Wellington Street West and your FAQ says 21 Essa Rd. Which is the main office?" *(conflict confirmed live on two pages today)* |
| C4 | **Empower Simcoe** — Respite Coordinator | **705-726-9082 ext. 2259** | "What is the current daily rate for Residential Respite and what area does it cover? And is your Orillia day site at 35 West Street or 4 King Street — your website says both, two paragraphs apart." |
| C5 | **Empower Simcoe** — Purchased Services | **705-726-9082** / feeforservice@empowersimcoe.ca | "What does each Purchased Services programme cost now, and can I pay with Passport or Special Services at Home? Your site lists the programmes but no longer shows prices." *(the register's five prices are gone from the live page — they were third-party sourced)* |
| C6 | **Orillia Soldiers' Memorial Hospital** — Children's Therapy | **705-325-2201 ext. 6753** (alt. **705-558-2260**) | "The County lists two numbers for Children's Therapy Services. Which do families call, and do all intakes still go through CTN on 1-866-377-0286?" |
| C7 | **Borden Family Resource Centre** | **705-424-1200 ext. 3994** | "Can a veteran's family or a reservist's family use Special Needs & Inclusion Support? And when a family is posted in, does the Centre help with the fact that provincial waitlist positions don't transfer — do you hold that knowledge or refer it out?" *(this is close-out phone call #4, now with the eligibility half attached: veterans are NOT named in the published eligibility)* |
| C8 | **Kerry's Place Autism Services** | **1-833-775-3779** | "Do you have a Simcoe office, and where? And is the local number 905-713-6808 or 705-713-6808 — the County lists one and your site lists the other." |
| C9 | **Independent Living Services Simcoe County** | **705-737-3263** (TTY 705-737-3242) | "Is 705-817-8300 still the intake line? Is there a fee for Personal Support Services? And is Assisted Living a separate program from Personal Support, or one assessment?" |
| C10 | **CADS Snow Valley** — Ian Duff | snowvalley@cadsontario.ca | "Are the Simcoe programmes running for the 2026/27 season, what does a student pay, and how long is the wait?" |

## Cluster D additions (francophone · SEAC · institutions · library), 2026-08-20

| # | Who | Number | Exact question |
|---|---|---|---|
| D1 | **LDAYS — assessment pricing** ⭐ | **905-884-7933 ext. 8** (Madison) / madison.alexandra@ldays.org | "What does a psychoeducational assessment through your Psychology Matters partnership cost, all-in, for a child and for an adult; what does the ASD assessment in the Barrie office cost on top; how long is the current wait; and is any payment plan available given that you state there are no subsidies?" |
| D2 | **Project Lifesaver — ongoing cost, two live sources disagree** | **705-722-1066 ext. 234** (Alzheimer Society) — cross-check Barrie Police **705-725-7025** | "After the first $500 year, is there any further charge? Your page says '$500 with no additional fees at this time' and Barrie Police's page says '$120 annually or $10 per month' — which is correct today?" |
| D3 | **SCDSB — the application route** | **705-728-7570**, ask for **Crystal Gronc** | "scdsb.on.ca/inclusiverecreationprograms 404s and Special Education doesn't link to it — what is the working URL or address for the application form, what is the coordinator's email, and when does Fall 2026 registration open?" *(= close-out phone call #3)* |
| D4 | **LDAYS — 2026 bursary cycle** | **905-884-7933** / info@ldays.org | "Your resources page says applications for 2026 closed August 7 at 3 pm — has the 2026 cycle been awarded, and when does the next open? Are the amounts still $1,000 across the three streams?" |
| D5 | **Down Syndrome Association of Simcoe County** | **705-817-1019** / info@dsasc.ca | "Both bursaries read 'Applications now closed' — is the 2026-27 cycle opening September 1 with an early-October deadline as before? And confirm the $25 membership-fee waiver process for a family for whom the fee is a barrier." |
| D6 | **Chigamik — navigator identity and route** | **705-527-4154 ext. 258** | "Is Céleste Lalonde still the French Language System Navigator, is ext. 258 still correct, and is there a French version of the referral form? The link on your French page labelled '(FR)' serves the English PDF." |
| D7 | **Special Olympics Orillia — currency** | orillia.registrar@specialolympicsontario.ca | "Which of your 12 sports are running in the 2026-27 season, on what days, and what does an athlete pay? Your site's most recent dated content is from 2020." |
| D8 | **Special Olympics South Simcoe — cost + age floor** | **1-888-333-5515 ext. 276** | "What does an athlete pay per season, and is there a minimum age to register?" |
| D9 | **DSASC — Young Adults Day Program intake** | **705-817-1019** | "Fall 2026 registration was published as closing August 21 at 4 pm — is there a waiting list, and when does the winter session open?" |
| D10 | **York-Simcoe Brain Injury Services — which form for which address** | **705-728-9143** / 1-800-362-7793 | "For a family in [municipality], is the referral the Mackenzie Health form or the North Simcoe Muskoka ABI Collaborative form? Where exactly is the South Simcoe / North Simcoe line drawn?" |
| D11 | **CMHA Simcoe County — Dual Diagnosis Case Management** | **705-726-5033** | "What are the eligibility criteria, catchment and referral route, and is it self-referral like the court streams?" |

## Cluster A additions (county · CMSM · health unit · meals · Indigenous), 2026-08-20

| # | Who | Number | Exact question |
|---|---|---|---|
| A1 ⭐ | **County of Simcoe — Housing** | **705-725-7215** | "Your Access to Housing page says COHB is closed to new applications and describes Year 5. Council report CCW 2026-182 from June 23, 2026 records a **Year-7 allocation of $1,345,000 for 160 households**. **Today, is there any route by which a Simcoe household can be considered for COHB — and if so, which County service makes the referral?**" |
| A2 | **County of Simcoe — Ontario Works** | **705-722-3132** | "For **Domiciliary Care Assistance**: what per-diem does the County pay for an approved bed, what does the resident pay out of the personal-needs allowance, and how does an adult under 65 with a developmental disability or mental illness get assessed for one?" |
| A3 | **County of Simcoe — Housing Programs** | **705-725-7215 ext. 1119** / iah@simcoe.ca | Two parts. (a) **"Does Ontario Renovates serve homeowners in the cities of Barrie and Orillia, or only the 16 member municipalities?"** — this is the confirming call marked in §2.2. (b) "The application package on the site is the **2025-2026** edition and asks for a **2024** Notice of Assessment. Is that the form to use for 2026-2027, and what tax year's NOA do you want?" |
| A4 | **Kerry's Place Autism Services** | **1-833-775-3779** | "The County lists Autism Consultation at 705-713-6808 ext. 350; your own page gives (905) 713-6808 for the Central Region. Which reaches an Autism Consultant for a Simcoe family, and does Kerry's Place still hold the County's Autism Consultation contract?" *(same digits, different area code — one is a transposition)* |
| A5 | **Orillia Soldiers' Memorial Hospital — Children's Therapy** | **705-325-2201 ext. 6753** (alt. 705-558-2260) | "Two numbers are published and the service does not appear on osmh.on.ca at all. Which is current, is the service still running, and is the area served **Simcoe North** or all of Simcoe County?" *(merges with C6 — one call)* |
| A6 | **Barrie Native Friendship Centre — Life Long Care** | **249-288-9012** / centre 705-721-7689 | "Is the Life Long Care program currently running, is there any cost, and is there a wait?" *(the programme page is undated and the site has not been updated since 2024 — no dated evidence of current operation, which is why this is PHONE and not SHIP)* |
| A7 | **Canadian Red Cross — Simcoe Muskoka Meals on Wheels** | **705-721-3313** (ext 2 hot, ext 3 frozen) | "Is the **'north of Highway 89'** residency rule still in force, does the eligibility route for a person with a mental-health or developmental disability still have no minimum age, and what does a meal cost in [town]?" *(Red Cross publishes no eligibility and no catchment first-party — both live only in 211)* |
| A8 | **CHATS — Meals on Wheels** | **905-713-6596** / 1-877-452-4287 | "Your 211 listing says the residency requirement is 'York Region and South Simcoe' but its service-area field says all of Simcoe County. Which Simcoe municipalities do you actually deliver to, and is the fee subsidy currently open?" |
| A9 | **Beausoleil First Nation — Jordan's Principle** | **705-247-2955** | "Is Rebecca Monague still the Jordan's Principle Navigator, and is the Navigator currently taking new education, health and social requests from BFN families?" *(page carries "© 2024" and "More information coming soon!")* |
| A10 | **EmployNext KWB (Employment Ontario SSM)** | **1-888-319-7197** | "Which contracted Employment Ontario providers serve **Barrie**, given Barrie is not in the published municipality list for the Kitchener-Waterloo-Barrie catchment — and is Deaf Access Simcoe Muskoka currently one of your contracted providers?" |

**One ledger item CLOSED by verification rather than by a call:** the sweep logged *"no public SSM
phone published — contact form only"* for EmployNext. **`kwb.employnext.ca` publishes
+1-888-319-7197.** Retired as mis-premised.

---

---

# §6. What this pass changes about the sweep's own conclusions

Recorded because a refutation is a result, and because the dossier will otherwise be read as settled.

| the sweep said | verified 2026-08-20 |
|---|---|
| **17 rows under-claim their catchment** | **16.** `prog_simcoe_linx_plus` is refuted by the County's own words — Barrie and Orillia residents are *"outside Simcoe County's service area"* for LINX Specialized Transit. It joins the do-not-touch list, which is now **six** rows, not five |
| The four County rows would need the **CMSM-jurisdiction basis** because simcoe.ca publishes no catchment | **simcoe.ca publishes one and every finder missed it** — on the Municipal Partners page, not on any programme page: *"…social and community services to the separated cities of Barrie and Orillia."* Three of the four settle on it directly or by inheritance; **Ontario Renovates is the one row with no quote of its own** |
| The ten regional bodies stay **OPEN** unless a source settles them | **10 of 10 SETTLED-ADD, 0 OPEN.** Six on explicitly named Barrie/Orillia sites; four on inclusive "Simcoe" language. The legal clinic's **main office is in Orillia** — a city our row said it did not serve |
| **Catulpa** is the successor route for respite | **Half right.** The dead site names **two** Simcoe host agencies, and a metes-and-bounds line decides which is yours |
| `low_income_transit_fare`: four systems **unswept** | **All four swept and absent.** Seven systems enumerated, one filled (Innisfil), six verified-absent on complete live fare tables |
| Fair Transit gives **50% off all rides** | **Not published anywhere**, including inside the application. The row ships unquantified |
| **S265 CT Link** — SHIP, confidence high, *"live site with an operating request portal"* | **DEAD.** *"funding for the CT Link coordination initiative has ended and this website is no longer accepting service requests"* — and a curl of the homepage still serves the old marketing page. Only a real browser showed it |
| **S140** — *"FAMILIES CANNOT SELF-REFER"*, called "the operational fact that decides whether a family gets in the door" | **Backwards.** CTNSY's own page: *"If there is no SLP involved with the child, **families can access ACCS by contacting CTN Intake Services** at 1-866-377-0286."* The page the register recorded as unfetched loads fine |
| **S058** E3 respite — *"$50 per day"* (from a 211 record) | **$150 per day** on E3's own page. **3×** |
| **S344** COPE — *"cost not captured"* | **$3,500**, every dollar non-refundable ($100 + $100 + mileage + $800 + $2,500), plus the family's own travel and accommodation |
| **S033 / S061** — Breaking Down Barriers is *"the local delivery agent"* for Direct Funding | **Refuted by its own quote**, exactly as ADJ-10 predicted: *"BDB **supports** the Direct Funding Program… We work with individuals **through the qualifying process**."* Application support, not delivery |
| **S259 LDAYS** — assessment funding hoped for | **The inverse.** LDAYS **requires** a psychological assessment or doctor's letter and states twice that *"there are no current subsidies available for this service."* And the diagnosis gate excludes the families most likely to ask: *"We are not able to accept primary diagnoses of ASD, MID, or other"*, and ADHD alone does not qualify |
| **S099** COHB — SHIP as *"closed"* | **OPEN.** The page says Year 5 / closed; the County's own June-2026 council report records a **Year-7 allocation of $1,345,000 for 160 households** spent by referral. Shipping "closed" would tell a family the door is bricked up when it is staffed |
| Five candidates filed as **new BUILDs** (S082 S083 S085 S086 S094) | **All five already carried.** DEPTH-EDIT, not BUILD |
| **`loc_ysan`** refresh flag — *"no published contact; © 2022; still operating?"* | **Operating**, and it publishes `OAPintake@ctnsy.ca` / 1-866-377-0286 ext. 200. Our `phone` field is empty. The © 2022 is a theme string |

**And one live contradiction inside our own data, flagged rather than resolved:**
`int_healthy_smiles_excludes_cdcp_under_18` says *"CDCP not available while Healthy Smiles is
active"*; SMDHU says *"Families may apply for **both** the Healthy Smiles Ontario program and the
Canadian Dental Care Plan if eligible and benefits can be coordinated."* canada.ca would not load
from the verifying session by four methods, so **it is flagged, not upgraded** — but note the
direction of the error is the harmful one: ours would tell a family **not to apply** for a benefit
they may be entitled to. **Read `canada.ca/en/services/benefits/dental/dental-care-plan/providers/
fact-sheet-on.html` before anything else in the dental set ships.**

---

# §7. Method findings this pass produced (for the runbook)

1. **A 200 is not a read, and this pass hit three distinct shapes of it.** e-Laws serves a 200 whose
   body is a JavaScript shell (*"e-Laws needs JavaScript to function properly"*); `ctlink.ca` serves a
   200 whose body is the old marketing page with the closure notice painted on client-side; and the
   County's own `simcoe.ca/.../linx-transit/fares/` serves a 137 KB **soft-404**. **Body-read every
   status, and use a real browser when the claim is "this service is still running."**
2. **jina rot is real and directional.** The sweep recorded *"r.jina.ai cleared both"* for
   empowersimcoe.ca. **It no longer clears the HTML page** — it returns a Cloudflare challenge. Only
   the REST-API-over-jina route still works. A working method is not a permanent method.
3. **Registries ≠ currency, now quantified.** 64% movement overall, and the split tracks the source
   type: operator-page clusters moved 35%, directory-backed clusters 61–66%.
4. **A County/agency "contacts table" is an attribution, not a verification.** The County's Early
   Intervention table names a body dissolved in 2021 (NSM LHIN) and two dead domains, and four
   candidates sourced their designation there.
5. **Follow the link, don't just load the page.** Two areas, two instances (Surrey Place in Toronto,
   supportyourway.ca here). **A 200 on a partner's page is not evidence the route behind it works.**

---

*Written by the build-verification orchestrator, 2026-08-20. Four verifier clusters, 165 records, all
six tests each. No `data/` files, prompts or scripts were edited by this session.*
