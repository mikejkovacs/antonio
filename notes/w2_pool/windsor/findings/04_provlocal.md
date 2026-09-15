# Windsor — modality 04_provlocal — FINDINGS

Lead agent: claude-sonnet-5, named explicitly. Modality: provincial/federal programme → its
LOCAL DELIVERY AGENT in the City of Windsor service area (Windsor + Essex County + Pelee).
Two sub-agents used (both claude-sonnet-5, declared at the bottom); their raw output is at
`04_provlocal_sub_a.md` / `04_provlocal_sub_a_hunt.md` and `04_provlocal_sub_b.md` /
`04_provlocal_sub_b_hunt.md` — I read both back and merged/spot-checked before reporting.

Pre-flight greps against `data/` (done before flagging anything): ODSP/OW/Passport/SSAH/ACSD/
OAP/AccessOAP/DSO/Family-Managed Home Care/atHome/Enhanced Respite/MFTD/ADP/Healthy Smiles are
all ALREADY CARRIED as `prog_*` rows (provincial rows — not this batch's to author, per the W2
addendum). CHPI returns 0 hits anywhere in `data/programs.csv` (not yet carried at all — flagged
for the program-row track, out of scope for a local_resources finder but noted). CNIB (11),
Canadian Hearing Services (8), March of Dimes (10), Easter Seals (3), Kerry's Place (5), Bob
Rumball (4), CSCN (9) are all carried **under other areas** — see the catchment checks below.
Family Respite Services / Community Living Essex County / Community Living Windsor / Windsor
Essex Brokerage / Family Services Windsor-Essex / Autism Services Inc. / the Windsor DSO office
→ **0 hits, all NEW.**

---

## A. CORRECTION — Phase A's "No DSO office in Windsor-Essex" is WRONG; there is one, in Windsor

### DSO South West Region — Windsor office
- **What it is:** Developmental Services Ontario (DSO) South West Region's physical office
  serving Windsor-Essex directly — the access point for ADULT developmental-disability services
  (eligibility determination, Passport routing) for this area.
- **Who runs it:** Community Services Coordination Network (CSCN), the same body that holds the
  DSO SWR mandate and the Passport-agency mandate for the whole South West region.
- **Which municipalities:** all nine (DSO SWR's stated territory includes "Windsor" and "Essex").
- **Catchment, in its own words (cscn.ca, `/developmental-services-ontario-1`):** the page
  enumerates FOUR DSO SWR offices — London (main, 171 Queens Ave Suite 750), **Windsor (Unit
  309, 3200 Deziel Drive, Windsor ON N8W 5K8, 519-945-3797)**, Owen Sound, and Stratford.
- **⚠ This directly contradicts Phase A's `00_phase_a.md` §"The Passport agency" and its
  Bottom-line item 1, which state: "No DSO office in Windsor-Essex" / "No Windsor office of
  CSCN is listed; the London address is the only one." Both sides, quoted:**
  - **Phase A (from `passportfunding.ca/agencies/dso-south-western-ontario-region` via
    r.jina.ai):** "No Windsor office of CSCN is listed; the London address is the only one."
  - **This finding (from `cscn.ca/developmental-services-ontario-1`, fetched directly, live):**
    "Windsor — Address: Unit 309, 3200 Deziel Drive, Windsor ON, N8W 5K8 — Phone: 519-945-3797."
  - **Reconciliation:** `passportfunding.ca`'s agency page is thinner than CSCN's own site — a
    provincial aggregator page under-listing a member agency's own office roster, not a
    dissolved office. **CSCN's own site is the fresher, first-party source and wins.**
- **Disability hook:** developmental disability, adult (18+) DSO eligibility determination.
- **Cost / value:** the DSO gateway itself is free; it routes to Passport (see the CSCN
  catchment-edit below for the Passport fund-administration side).
- **How to apply:** the Windsor number, 519-945-3797, or the toll-free DSO SWR line
  1-855-437-6797 / 519-963-1891 ext. 3.
- **URLs:** `https://www.cscn.ca/developmental-services-ontario-1` — LOADED-OK, confirmed TWICE:
  once via WebFetch, once via a raw `curl --compressed` fetch with a browser UA (740,502 bytes)
  that I grepped myself for "Deziel" to rule out an AI-summary artifact. **Verbatim from the raw
  HTML, immediately under the sentence defining the region's catchment:** "DSO South West Region
  includes London/Middlesex, Windsor/Essex, Chatham/Kent, Sarnia/Lambton, Elgin, Oxford, Huron,
  Perth, Grey and Bruce Counties. Service Area South West Region 171 Queens Avenue, Suite 750,
  London, Ontario, N6A 5J7 Phone: 519-963-1891 Toll-free Phone: 1-855-437-6797 … **Windsor Unit
  309, 3200 Deziel Drive Windsor ON, N8W 5K8 Phone: 519-945-3797** Owen Sound … Stratford …" —
  i.e. Windsor is listed as one of the DSO South West Region's own service-area offices, on the
  same page and directly under the paragraph naming the region's catchment. Not an artifact of
  WebFetch's summarization.
  ⚠ **A THIRD source disagrees: `dsontario.ca/agencies/dso-southwest` (also fetched this
  session) lists only ONE office ("Main Office — 171 Queens Ave") with no Windsor entry.**
  Reading: `dsontario.ca`'s per-region agency page appears to be a thinner, templated summary
  (the equivalent Durham page in this same repo's W1 pool also showed exactly one "Main Office"
  entry for DSO Central East, and that WAS accurate for that region) — it may simply not render
  satellite offices for every region. **CSCN's own site is the more complete, first-party
  authority on CSCN's own office footprint; `dsontario.ca` under-lists rather than
  contradicts.** Flagging the disagreement rather than silently picking a side, per the
  addendum's "well-formed empty answer is the hardest absence to doubt" rule — a verifier should
  phone 519-945-3797 to settle it before shipping if in doubt.
- **Independently corroborated by sub-agent A (claude-sonnet-5, declared):** working from
  `cscn.ca/contact` (a different CSCN page than the one I used, `cscn.ca/developmental-services-
  ontario-1`), sub-agent A found the identical address/phone — "Developmental Services Ontario -
  Windsor: Unit 309, 3200 Deziel Drive Windsor ON, N8W 5K8. Phone: 519.945.3797" — among five
  CSCN office listings. **Two agents, two different CSCN pages, same Windsor office, same
  address, same phone — this raises confidence from a single-page finding to a
  cross-page-corroborated one.** Confidence stays **high**.
- **Contact:** Unit 309, 3200 Deziel Drive, Windsor ON N8W 5K8 · 519-945-3797.
- **Currency evidence:** live page, current office roster (four offices, consistent numbering
  with London/Owen Sound/Stratford entries Phase A already sourced independently).
- **Confidence: high** — first-party CSCN page, directly contradicts and corrects Phase A.
- **Modality + provenance:** correction surfaced while verifying the CSCN/DSO/Passport cluster
  for the catchment-edit check below; `cscn.ca` fetched directly (not via r.jina.ai this time).
- **Already carried?** `loc_cscn` exists (London-scoped). This is new information about an
  EXISTING carried body's office roster — feeds the catchment-edit below, not a new row by
  itself. **Flag for the verifier: `loc_cscn`'s `address` field currently reads only the London
  address; a Windsor-Essex family should be told about the Windsor office too.**

---

## B. `loc_cscn` — CATCHMENT EDIT (both sides quoted, per the correction rule)

- **What we carry:** `loc_cscn.serves_municipalities` = `London|Adelaide-Metcalfe|Lucan
  Biddulph|Middlesex Centre|Newbury|North Middlesex|Southwest Middlesex|Strathroy-Caradoc|Thames
  Centre|Chippewas of the Thames First Nation|Munsee-Delaware Nation|Oneida Nation of the
  Thames` — **zero Windsor-Essex municipalities**, even though the row's own
  `service_system_region` field already says (verbatim) "DSO South West Region (London/
  Middlesex, **Windsor/Essex**, Chatham/Kent, Sarnia/Lambton, Elgin, Oxford, Huron, Perth, Grey
  and Bruce)". The catchment column and the region-description column disagree with each other
  inside the SAME row.
- **What the source says (CSCN's own site, `passportfunding.ca/agencies/dso-south-western-
  ontario-region`, both quoted by Phase A and independently re-confirmed here):** "CSCN is the
  Passport agency in the South West portion of the Ministry of Children, Community and Social
  Services, West Region. As the Passport Agency, we work with recipients and families in the
  following counties: London-Middlesex, Elgin, Oxford, Huron, Perth, Chatham-Kent,
  Sarnia-Lambton, **Windsor-Essex**, Grey and Bruce." Header line: "Serving: Bruce,
  Chatham-Kent, Elgin, **Essex**, Grey, Huron, Lambton, Middlesex, Oxford, Perth."
- **Verdict: yes, the catchment stops short — EDIT `loc_cscn`.** Add the nine Windsor-Essex
  spine municipalities (Windsor, Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington,
  Tecumseh, Pelee) to `serves_municipalities`, and add the Windsor office (§A above) to the
  `address`/`notes` fields so a Windsor-Essex family isn't told to drive to London.
- **Confidence: high** on the catchment gap (both sides are first-party CSCN text); **high** on
  the fix (CSCN's own enumeration explicitly names Essex/Windsor-Essex twice, independently).
- **Independently found by sub-agent A too**, at pre-flight (before either of us compared
  notes) — its hunt record: "CATCHMENT STOPS SHORT confirmed at pre-flight — candidate EDIT of
  loc_cscn to extend DSO South West Region service... into Windsor/Essex with the Windsor office
  detail." Two independent agents converging on the identical edit from different entry points
  (I started from the row dump; sub-agent A started from its own pre-flight grep) is a strong
  signal this is a real gap, not a misreading.

---

## C. SSAH + ACSD — Family Respite Services is the Windsor-Essex fund-management agency (NEW)

### Family Respite Services (FRS)
- **What it is:** the MCCSS-designated local administrator of **both** Special Services at Home
  (SSAH) and Assistance for Children with Severe Disabilities (ACSD) for Windsor-Essex, plus a
  respite-service charity in its own right (Community Respite, Enhanced Respite, Fantastic
  Fridays, Super Saturdays, Summer Support, Weekend with Friends & Spago Respite Home, Mental
  Health Therapeutic Respite).
- **Who runs it:** Family Respite Services, a Windsor-Essex charity — the fund-management
  agency designated by MCCSS for this area, comparable to ErinoakKids (Peel), Community Living
  Hamilton, VON Middlesex-Elgin and Niagara Children's Centre in other already-carried SSAH rows.
- **Which municipality/municipalities:** all nine (Windsor/Essex County, own words).
- **Catchment (own words):** "Windsor/Essex County."
- **Disability hook (quoted, SSAH page):** "children with a developmental disability or physical
  disability who are residents of Ontario," up to age 18; the ministry "determine[s] individual
  funding amounts" and confirms "there is currently a waiting list for this program." (ACSD
  page, quoted): "The child must have a severe disability that results in a functional loss";
  "Extraordinary costs must be present which are incurred directly as a result of the
  disability."
- **Ages:** SSAH and ACSD both to age 18 (own pages).
- **Cost / value:** ACSD "Financial assistance ranges from $25 to $460 per month depending on
  the family's gross annual income and the number of other children in the family" (own page).
  SSAH: "Funding is provided to families on an annual contractual basis," amount set by MCCSS.
  ⚠ **No fee to FAMILIES is disclosed on either page for FRS's own administration cut — see the
  hunt record; this is the addendum's flagged "fee published nowhere the family looks" pattern,
  confirmed absent from FRS's own pages specifically (not resolved elsewhere either — see §E).**
- **How to apply:** SSAH — contact Paola Francis, 519-972-9688 ext. 135,
  pfrancis@familyrespite.org; ACSD — apply online at
  `app.grants.gov.on.ca/indiv/#/acsd`, with FRS/Christine Shanahan (519-972-9688 ext. 132,
  cshanahan@familyrespite.org) as the local help point.
- **URLs:** `https://www.familyrespite.org/special-services-home` — LOADED-OK ·
  `https://www.familyrespite.org/assistance-children-severe-disabilities` — LOADED-OK ·
  `https://familyrespite.org/` — LOADED-OK (full program list).
- **Contact:** 2565 Ouellette Ave. Suite 150, Windsor, Ontario N8X 1L9 · 519-972-9688.
- **Currency evidence:** live first-party pages with named current staff and direct-dial
  extensions (a stale page would not carry an individual's working extension).
- **Confidence: high.**
- **Modality + provenance:** WebSearch "Special Services at Home Windsor Essex fund management
  agency" → familyrespite.org → cross-confirmed via the ACSD search and via Community Living
  Windsor's own page (§D) independently naming FRS as SSAH administrator.
- **Already carried?** `grep -i "Family Respite" data/local_resources.csv data/programs.csv` →
  0 hits. **NEW.** (`prog_ssah` and `prog_acsd` exist as the provincial programme rows already;
  this is the missing local-delivery-agent row, matching the pattern of
  `prog_erinoak_ssah_fund_management` / `prog_ncc_ssah_fund_management` elsewhere in the repo —
  flag for the verifier whether this ships as a `local_resources` row, a `prog_*` fund-management
  row, or both.)

⚠ **"We carry the body, not what it does" check:** FRS's own site lists SSAH delivery as a
THREE-agency arrangement — "Services are delivered through three agencies: Family Respite
Services, Community Living Essex County, and Community Living Windsor" (quoted on FRS's SSAH
page). The other two are below.

**FRS is ALSO the local agent for Enhanced Respite Funding (MFTD) — a THIRD provincial funding
programme, not just SSAH+ACSD.** From `familyrespite.org/enhanced-respite` (LOADED-OK): "Enhanced
Respite Funding" for children who are "medically fragile and technologically dependent," who
must "be 18 years of age and under" and "live at home." "Families may be eligible for up to
$3,500 per child, per year." ⚠ **The page names the eligibility-determination body as the
"Community Care Access Center (CCAC)"** and gives the phone numbers "519-258-8211 or
1-888-447-4468" — CCAC is the PRE-2017 name for what is now Ontario Health atHome (matching
`prog_enhanced_respite`'s carried `administering_body`, "Ontario Health atHome + MCCSS," and
1-888-447-4468 matches the Erie St. Clair atHome toll-free number Phase A already sourced). **The
page uses stale terminology (CCAC) for a program that still appears to be live under its new
name** — treat the eligibility/dollar-amount facts as current but flag the CCAC/LHIN language as
a currency question for a verifier (the page was not independently dated). FRS's role: fund
administration and respite-service delivery once eligibility is determined by atHome.
Confidence: medium (clear first-party statement, but terminology suggests the page may not have
been updated since the CCAC→atHome rename).

---

## D. The other two SSAH delivery partners, and Community Living Windsor's Passport role (NEW)

### Community Living Essex County
- **What it is:** a developmental-disability service agency, one of FRS's two named SSAH
  delivery partners, with THREE physical locations across the area (unusual — most Windsor-Essex
  DD agencies have one).
- **Who runs it:** Community Living Essex County (charity, est. 1961 per its own history page).
- **Which municipalities:** Essex County generally; three offices place it concretely in Essex,
  Windsor and Leamington.
- **Catchment (own words):** "assisting people of all ages who have an intellectual disability
  and their families throughout Essex County since 1961."
- **Disability hook:** intellectual disability, own words.
- **Contact / offices:** Main — 372 Talbot Street North, Essex, ON N8M 2W4, 519-776-6483 ·
  Windsor — 1005 Ouellette Ave., Windsor, ON N9A 4J8, 519-258-2146 · **Leamington — 33 Princess
  St., Leamington, ON N8H 5C5, 519-326-5716** (⚠ the same street the City's second Ontario Works
  office sits on — 33 Princess Street, Unit 130 — worth noting as a co-location for a Leamington
  family, though the unit numbers were not both confirmed on one page).
- **Independently corroborated as a Windsor-Essex DSO-funded agency**: sub-agent A read
  `dsontario.ca/funded-services` directly (raw HTML via curl, the "Windsor – Essex:" county
  block specifically) and found Community Living Essex County named as one of eight funded
  agencies for this county — a genuinely different, stronger source type (a provincial
  enumeration) than my own WebSearch-derived discovery of the same org via its SSAH role.
- **Full programme list, directly confirmed** (LOADED-OK, second fetch of
  `communitylivingessex.org/`): Community Participation Supports · Accommodation Supports ·
  Supported Independent Living · Virtual Supports · **Select-a-Break Respite** · Family Home
  Program · Personal Outcomes Planning · Enhanced Specialized Services · Access Services ·
  Career Compass – Employment Services. Passport is referenced only as an informational
  resource link ("Passport Information") on this page, consistent with its SSAH-delivery-partner
  role rather than a Passport-fund-management role (that stays with CSCN). **SSAH is not named
  on the home page itself** — its SSAH-delivery-partner role rests on FRS's own page (§C), not
  yet corroborated on Community Living Essex County's own site — a real gap, not a contradiction.
- **URLs:** `https://www.communitylivingessex.org/` — **LOADED-OK** (home page, full programme
  list above). The Contact page (which would carry the office addresses used above) was NOT
  independently fetched — addresses remain sourced from a search-engine snippet, corroborated
  once by a WECHU institution-page title, not directly loaded.
- **Confidence: medium** — mandate, catchment and full programme list now first-party confirmed
  (home page); the three office addresses and the SSAH-delivery role specifically are still
  NOT independently confirmed on this org's own site — **do not ship the addresses above medium
  without a direct fetch of the Contact page.**
- **Already carried?** 0 hits. **NEW**, pending the address verification above.

### Community Living Windsor
- **What it is:** a developmental-disability service agency; FRS's second named SSAH delivery
  partner, and separately a **free Passport application-help service** ("Personal Service
  Navigator").
- **Who runs it:** Community Living Windsor.
- **Which municipalities:** Windsor (name), practically city-of-Windsor-based; catchment beyond
  the city not stated on the pages fetched.
- **Disability hook:** intellectual disability (Passport eligibility, own words: "Eligible
  adults with developmental disabilities in Ontario receive a minimum of $5,500 in Passport
  funding").
- **Cost / value:** Passport application help is stated as **"a FREE service"** (own words,
  `government-support` page). No fee disclosed for any fund-administration role (Community
  Living Windsor's role here reads as application-help/navigation, not fund management — unlike
  FRS's role for SSAH; do not conflate the two).
- **How to apply:** for Passport, own page directs to DSO SWR (519-945-3797, per §A's corrected
  Windsor number — Community Living Windsor's own page cites only the toll-free 1-855-437-6797)
  and then to CSCN (519-438-4783, 1-877-480-2726, passport@cscn.on.ca) as fund administrator.
- **URLs:** `https://www.clwindsor.org/government-support` — LOADED-OK ·
  `https://www.clwindsor.org/funding-supports/passport-funding/` — search-engine summary only,
  not independently fetched by me this session (flag for verifier) ·
  `https://www.clwindsor.org/administration-of-passport-funds/` — **404** (this exact path,
  which appeared as a search result title, did not resolve when fetched directly — the page may
  have moved or the indexed title is stale; the fee question this page's title implies remains
  **UNRESOLVED**, see §E).
- **Independently corroborated as a Windsor-Essex DSO-funded agency** by sub-agent A via the
  same `dsontario.ca/funded-services` enumeration (see Community Living Essex County, above).
- **Contact:** 7025 Enterprise Way, Windsor, ON N8T 3N6 · 519-974-4221.
- **Currency evidence:** live page, current Passport minimum-funding figure ($5,500) matching
  the current provincial rate.
- **Confidence: medium** — one page (`government-support`) directly fetched and confirmed; the
  Passport-specific page and the "administration of Passport funds" page (which likely holds the
  fee answer) were not successfully loaded. **Flag for a verifier: retry
  `clwindsor.org/funding-supports/passport-funding/` and search the site nav for the
  administration/fee page — my 404 may be a stale/guessed path, not a dead page (per the tooling
  rule: after a redesign, a 404 means "URL moved," not "page gone.")**
- **Already carried?** 0 hits. **NEW**, with the caveat above.

---

## E. Family Services Windsor-Essex — "Avenues" Passport/SSAH budgeting support, and the FEE is confirmed to exist but confirmed UNPUBLISHED (NEW)

### Family Services Windsor-Essex (FSWE)

- **What it is:** a THIRD Passport/individualized-funding support service, distinct from CSCN
  (fund administrator), FRS (SSAH/ACSD fund manager) and Community Living Windsor (free
  application help) — FSWE's "Avenues" program does the ongoing bookkeeping/HR work of running a
  self-directed funding package.
- **Who runs it:** Family Services Windsor-Essex (FSWE), a counselling/social-services charity.
- **Which municipalities:** "main or satellite offices across Windsor-Essex" (own words) — exact
  satellite addresses not enumerated on the pages I read.
- **Disability hook:** "adults (18 years and older) with a developmental disability that have
  been allocated individualized or Passport funding from the Ministry of Children, Community and
  Social Services (MCSS)" (own words).
- **What it does (quoted):** "budgeting — helping decide how to best use individualized or
  Passport funding; finances — direct payment of bills to other services and agency supports and
  reimbursement of invoiced expenses; staffing — support with recruiting, training, monitoring of
  independent contractors/employees and support with administering their contracts and annual
  reviews."
- **⚠ Cost — the addendum's flagged fee pattern, CONFIRMED to exist and CONFIRMED unpublished as
  a number:** "The cost of this service varies depending on the services chosen, and you can
  contact FSWE to discuss potential fees and payment details" (own program page). This is a
  first-party admission that a fee is charged, with no rate disclosed anywhere on the site I
  could load — the strongest direct confirmation this wave of the addendum's warning that
  "third-party administration of Passport/SSAH money carries a fee published nowhere the family
  looks."
- **Ages:** 18+ for the Avenues program specifically (own words).
- **How to apply:** main line 1-888-933-1831.
- **URLs:** `https://fswe.ca/` — LOADED-OK (WebFetch; program list) · `https://fswe.ca/programs/
  support-services/avenues-support-services/` — content reached via search-engine summary
  (WebSearch), **not independently WebFetched by me this session — flag for a verifier to load
  the page directly** before shipping above medium confidence.
- **Independently corroborated as a Windsor-Essex DSO-funded agency**: sub-agent A's
  `dsontario.ca/funded-services` enumeration names "Family Service Windsor-Essex County -
  Citizen Advocacy Windsor-Essex County" (fswe.ca) under the Windsor-Essex county block —
  confirming FSWE from a second, independent, provincial-enumeration source.
- **Contact:** 1770 Langlois Avenue, Windsor, ON N8X 4M5 · 1-888-933-1831.
- **Currency evidence:** current program structure matches other current Passport-support
  services (FRS, CLW) describing the same MCCSS programme in consistent terms.
- **Confidence: medium** (home page directly fetched; the specific Avenues page was not).
- **Modality + provenance:** WebSearch "Family Services Windsor-Essex Passport SSAH" →
  fswe.ca → Avenues program page (search summary).
- **Already carried?** `grep -i "Family Services Windsor\|FSWE" data/` → 0 hits. **NEW.**

---

## F. Windsor Essex Brokerage for Personal Supports — Independent Facilitation (NEW)

### Windsor Essex Brokerage for Personal Supports

- **What it is:** an Independent Facilitation service for people with developmental
  disabilities and their families — a different model from case management or fund
  administration (member of the Ontario Independent Facilitation Network's Community of
  Practice).
- **Who runs it:** Windsor Essex Brokerage for Personal Supports ("Brokerage").
- **Which municipalities:** "Windsor and Essex County" (own words).
- **Disability hook:** developmental disability, "life goals"-oriented planning support (own
  words); exact eligibility gate not stated on the page fetched.
- **Cost / value / ages:** ⚠ **not stated on the page fetched — open item, not a verified
  absence** (only the home page was loaded; a dedicated services/eligibility page may exist and
  was not checked this session).
- **How to apply:** phone or email below.
- **URLs:** `https://webps.ca/` — LOADED-OK (WebFetch). ⚠ Two other domains appear in search
  results for this org — `webps.org` and a `.wordpress.com` mirror — **not probed; `webps.ca` is
  the one that answered and is treated as canonical.**
- **Independently corroborated as a Windsor-Essex DSO-funded agency**: sub-agent A's
  `dsontario.ca/funded-services` enumeration also names "Windsor-Essex Brokerage for Personal
  Supports" (windsoressexbrokerage.com — a different domain than `webps.ca`, which I fetched;
  treat as the same org under two live domains, not two bodies, pending a verifier's check that
  both resolve to the same organisation).
- **Contact:** 3357 Walker Road, Unit #2, Windsor, ON N8W 5J7 · 519-966-8094 · toll-free
  1-855-377-8094 · info@webps.ca.
- **Currency evidence:** live page, current address/phone.
- **Confidence: medium** — existence, address and mandate are first-party confirmed; fees,
  ages and the exact eligibility gate are NOT — flag for a verifier to load a deeper page.
- **Modality + provenance:** WebSearch "Windsor Essex Brokerage for Personal Supports."
- **Already carried?** 0 hits. **NEW.**

---

## G. Autism Services Inc. of Windsor and Essex County (NEW)

### Autism Services Inc. of Windsor and Essex County

- **What it is:** a charity running autism-spectrum-specific programming — most notably a
  6-week, one-to-one summer day program at two sites (Windsor and the Town of Essex), a lending
  library, and an "Autism Registry."
- **Who runs it:** Autism Services Incorporated of Windsor and Essex County (registered charity
  since February 1991; "helping individuals with Autism and their families since 1984").
- **Which municipalities:** Windsor and Essex County; the summer program specifically runs "at
  two school locations — one in the city of Windsor and one in the town of Essex" (own words).
- **Catchment:** "Windsor and Essex County" (own words).
- **Disability hook:** Autism Spectrum Disorder, explicitly.
- **Ages:** summer program is "school aged children and youth (6-17 yrs)"; the lending
  library/registry/community-resources arm is not age-limited on the pages read.
- **Cost / value:** not disclosed on the home page fetched — open item.
- **How to apply:** "click the link below for admission criteria and how to apply" (summer
  program registration page, not independently loaded this session).
- **URLs:** `https://autismservicesinc.com/` — LOADED-OK (WebFetch).
- **Contact:** 3640 Wells Street, Windsor, Ontario N9C 1T9 · 519-966-7283 ·
  info@autismservicesinc.com.
- **Currency evidence:** references the "2027 Summer Program" registration — forward-dated,
  strong currency signal for a page read in September 2026.
- **Confidence: high** on existence/contact/mandate; **medium** on cost and detailed
  eligibility (not independently confirmed).
- **Modality + provenance:** surfaced while researching OAP local delivery ("Autism Services
  Inc — Autism Services of Windsor and Essex County" appeared as a healthline-cross-referenced
  result; confirmed first-party on `autismservicesinc.com`, not sourced from the healthline or
  211 records themselves).
- **Already carried?** 0 hits. **NEW.**

---

## H. John McGivney Children's Centre (JMCC) — Windsor-Essex's CTC, and its OAP Entry to School role (merged: lead + sub-agent A)

### John McGivney Children's Centre (JMCC)

- **What it is:** the Children's Treatment Centre (CTC) for Windsor-Essex — core rehab therapies
  (PT/OT/SLT), autism services (including OAP **Entry to School**, detailed below), audiology
  (as the clinical service provider for the Infant Hearing Program — see Connections, §K, for
  the lead-agency role), augmentative communication, seating/mobility, service coordination/
  counselling, specialized clinics, therapeutic recreation and transition services. **JMCC also
  operates the SmartStart Hub** — Windsor-Essex's single point of access for any developmental
  concern, birth–19, explicitly "no diagnosis or referral required," fanning out to Children
  First, Connections Early Years Family Centre, Hôtel-Dieu Grace Healthcare and the Windsor-
  Essex County Health Unit depending on need (per JMCC's own SmartStart Hub page). This directly
  answers the brief's question of what JMCC delivers directly vs. elsewhere: **JMCC = PT/OT/SLT,
  autism services (incl. Entry to School), audiology-as-service-provider, augmentative
  communication, seating/mobility, therapeutic recreation, transition, service coordination, AND
  the SmartStart Hub intake function; PSL/IHP-lead/BLV sit at Connections (§K); ICDP/SNR sit at
  Children First (§L).**
- **Who runs it:** John McGivney Children's Centre, an independent non-profit CTC.
- **Which municipalities:** all nine — main site in Windsor; SmartStart Hub and outreach
  explicitly cover all of Windsor-Essex. A possible recurring outreach presence at the
  "Leamington Lebanese Club" appears in JMCC's own locations sitemap alongside several
  plainly one-off community/event venues (Crock-a-Doodle, WFCU Centre, a splash pad) — **not
  independently confirmed as a standing clinical satellite; flag for a phone check**, do not
  ship as a second physical site without more.
- **Catchment:** Windsor-Essex; birth–21 for core rehab clients (per Phase A's earlier finding,
  citing JMCC's own FAQ), birth–19 for the SmartStart Hub specifically (own words) — **two
  different age ceilings on the same organisation for two different functions; do not collapse
  them into one "ages" figure.**
- **Disability hook:** direct — physical, neurological and developmental disabilities, autism.
- **Ages:** birth–21 (core rehab); birth–19 (SmartStart Hub); **3–6 specifically for Entry to
  School** (below).
- **Cost / value:** publicly funded (MCCSS); free.
- **How to apply:** "Request a Service" form (`jmccentre.ca/request-a-service/`) or contact the
  SmartStart Hub directly — no diagnosis or referral required for first contact.
- **URLs:** `https://jmccentre.ca/` — LOADED-OK · `/get-help/` — LOADED-OK · `/contact-us/` —
  LOADED-OK · `/get-help/audiology-services/` — LOADED-OK (confirms JMCC's audiology role under
  the Connections-led Infant Hearing Program) · `/get-help/speech-language-therapy/` —
  LOADED-OK (no PSL branding here — PSL sits at Connections, not JMCC) · `/get-help/
  smartstart-hub/` — LOADED-OK · `/who-we-are/about-jmcc/` — LOADED-OK (thin) ·
  `/locations/` — **404** (no browsable index; individual location pages exist only inside the
  sitemap, not linked from a hub page) · `/sitemap_index.xml`, `/page-sitemap.xml`,
  `/mc-locations-sitemap.xml` — all LOADED-OK via curl (`page-sitemap.xml` `lastmod`
  2026-09-14 — same day as this research).
- **Contact:** 3945 Matchett Road, Windsor, ON N9C 4C2 · 519-252-7281 · toll-free
  1-800-976-5622 · fax 519-252-5873.
- **Currency evidence:** sitemap `lastmod` 2026-09-14 (today); contact details consistent
  across every independently-fetched page.
- **Confidence: high** on the core CTC identity, address, contact, SmartStart Hub and service
  boundaries (multi-page first-party, cross-corroborated by two independent agents); **medium**
  on the Leamington outreach-satellite claim.
- **Modality + provenance:** lead's own WebSearch/WebFetch (Entry to School specifically) +
  sub-agent A (claude-sonnet-5, declared) via direct WebFetch of `jmccentre.ca` pages and curl
  of its sitemap XML.
- **Already carried?** `grep -i "jmcc\|mcgivney\|matchett" data/local_resources.csv
  data/programs.csv` → **0 hits (confirmed twice, independently, by both the lead and
  sub-agent A). NEW row.**

#### JMCC's Entry to School (Ontario Autism Program)
- **What it is:** the OAP "Entry to School" (ETS) stream, delivered locally at JMCC — the
  local-delivery-agent answer for this specific OAP stream, distinct from AccessOAP's
  centralized intake role.
- **Who runs it:** John McGivney Children's Centre, under contract to MCCSS/OAP; intake/
  registration for OAP overall stays with AccessOAP (centrally administered, no local agent for
  THAT function — a genuine, verified "administered centrally" answer for the intake leg).
- **Catchment:** confirmed directly on the program's own page: "Families living in
  **Windsor-Essex County** who want support in preparing their child for a successful school
  experience."
- **Disability hook:** "children with Autism Spectrum Disorder (ASD)," "registered with the
  Ontario Autism Program (OAP)."
- **Ages:** 3–6, "entering school for the first time in kindergarten or Grade 1." Runs "Six
  Months of Focused Learning" plus "up to six additional months of consultation."
- **Cost / value:** free ("is a Ministry-funded Ontario Autism Program (OAP), and is free of
  charge").
- **How to apply:** Entry to School team, 519-252-7281 ext. 593, EntrytoSchool@jmccentre.ca.
- **URLs:** `https://jmccentre.ca/get-help/autism-services/entry-to-school/` — LOADED-OK.
- **Currency evidence:** recurring seasonal "Accepting Registrations" news posts.
- **Confidence: high.**
- **Already carried?** Part of the same JMCC row above, not a separate body — carry as a
  programme on JMCC's row, per the addendum's "we carry the body, not what it does" rule.

---

## I. Ontario Works — the City of Windsor's own counter (formalizing Phase A geography into a candidate)

### City of Windsor Employment and Social Services — Ontario Works

- **What it is:** Ontario Works (OW) income support, delivered directly by the municipality
  rather than a third party — already fully sourced by Phase A; written here as a `04_provlocal`
  candidate block per the extractor's requirement that Phase A geography does not itself
  register as a candidate.
- **Who runs it:** City of Windsor, Employment and Social Services department — municipal
  (CMSM), not a delegated agency.
- **Which municipalities:** all nine, from TWO physical offices.
- **Catchment (own words, citywindsor.ca):** "The City of Windsor's Employment and Social
  Services department delivers Ontario Works to residents of Windsor and Essex County."
- **Disability hook:** OW itself is income-based, not disability-specific, but is the required
  gateway/interaction point for ODSP transitions and several disability-hooked local subsidies
  (P2P transit/rec discounts, the County property-tax-relief by-law) that key off OW/ODSP proof
  of income — carried here as the local counter a disability-affected family actually walks into.
- **Ages:** adult program; under-18/trustee cases handled locally per Phase A.
- **Cost / value:** N/A (income support program, not a fee).
- **How to apply:** centralized provincial intake 1-888-999-1142 (since 2021-06-21 for Windsor);
  local office 519-255-5200 for emergencies, under-18s, trustee cases, TCA and discretionary
  benefits.
- **URLs:** `https://www.citywindsor.ca/residents/social-services/ontario-works` — LOADED-OK
  (Phase A, re-cited here) · `.../ontario-works/about-ontario-works/applying-for-ontario-works`
  — LOADED-OK (Phase A).
- **Contact:** Windsor — 400 City Hall Square East, 311 / 519-255-5200 / 1-866-925-2022,
  socserv@citywindsor.ca. Leamington — 33 Princess Street, Unit 130, 519-946-9988. Mail (both):
  Employment & Social Services, P.O. Box 150, Station A, N9A 6K1.
- **Currency evidence:** Phase A's own live fetch (200, 15,670 bytes) quoting current office
  hours and the 2021-06-21 centralized-intake start date.
- **Confidence: high** (fully sourced by Phase A; reformatted here as a candidate block per the
  extractor rule that Phase A prose does not register).
- **Modality + provenance:** Phase A geography (`00_phase_a.md`, item 1), reformatted.
- **Already carried?** `grep -i "Ontario Works" data/local_resources.csv` — several hits for
  OTHER areas' municipal OW offices (existing pattern in the repo); no Windsor-specific row
  exists yet. **NEW row for this area**, matching the existing pattern elsewhere.

---

## J. Verified absences — Kerry's Place and Bob Rumball genuinely stop short of Windsor-Essex

Both already carried under other areas (`loc_kerrys_place` Toronto-scoped,
`loc_bob_rumball_milton`/`loc_bob_rumball_toronto` Halton/Toronto-scoped). Checked directly
against each org's OWN enumeration of its offices, per the brief's "own-site leg over the
named-and-checked list" rule:
- **Kerry's Place Autism Services — verified absence.** `kerrysplace.org/contact-us/`
  (LOADED-OK) enumerates exactly three regions with offices: Central Region (Newmarket, covering
  Dufferin/Halton/Peel/Simcoe/Waterloo/Wellington/York), Toronto Region (222 Lesmill Rd), East
  Region (Durham/Tweed/Belleville, covering Durham/Northumberland/HKPR/Southeast). **No
  Windsor/Essex office and no Windsor/Essex county named in any region's coverage list.** Grain:
  the organisation's own complete regional-office enumeration, 2026-09-14. Method: direct
  WebFetch. **No EDIT needed to the carried Toronto row — its catchment does NOT stop short in a
  way that omits a real Windsor-Essex presence; there appears to be none to add.**
- **Bob Rumball Canadian Centre of Excellence for the Deaf — verified absence.** Home page
  (`bobrumball.org/`, LOADED-OK) enumerates three facilities: Bob Rumball Centre (2395 Bayview
  Ave, North York), Deaf Camp (Parry Sound), Bob Rumball Home for the Deaf (Barrie). **No
  Windsor/Essex facility named**, and the page frames the org's reach as "the Greater Toronto
  Area (GTA) and beyond," not province-wide. Grain: the organisation's own home-page facility
  list, 2026-09-14. Method: direct WebFetch (the `/locations` path 404'd; the home page carries
  the same information). **No EDIT needed** to the carried Halton/Toronto rows for the same
  reason as Kerry's Place.
- **Both are DIFFERENT from the CSCN case:** CSCN's own site explicitly claims Windsor/Essex as
  IN its service area (the catchment stops short only in what the REPO carries, not in what the
  org itself claims) — that is a genuine EDIT case. Kerry's Place and Bob Rumball's own sites do
  NOT claim Windsor-Essex at all — that is a genuine absence, not a repo gap. This distinction
  matters for how a verifier should act on each.
- ⚠ **WebSearch was unavailable for this check** (session-wide budget exhausted — see hunt
  record); both findings rest on a single direct WebFetch each rather than a WebSearch-then-
  WebFetch pattern. Confidence: **high** on both absences given each org's own complete,
  first-party office enumeration was read directly (not a search summary).

## K. Connections Early Years Family Centre — PSL/Talk 2 Me, IHP lead agency, Blind-Low Vision (sub-agent A, verified)

### Connections Early Years Family Centre

- **What it is:** the Windsor-Essex **lead agency** for three provincial early-childhood
  programmes: **Preschool Speech and Language, locally branded "Talk 2 Me"**; the **Infant
  Hearing Program (IHP)**, as lead/registry/family-support-worker (JMCC is the clinical
  audiology service provider under Connections' lead — see §H); and the **Blind-Low Vision
  Early Intervention Program**. Also runs EarlyON, "Be Back Soon" respite/temp support, OAP
  Caregiver-Mediated Early Years, and educator mentorship (adjacent, not part of this brief's
  five named programmes).
- **Who runs it:** Connections Early Years Family Centre (non-profit, serving since 1974).
- **Which municipalities:** single Windsor site delivering to all of Windsor-Essex; IHP and
  Blind-Low Vision additionally reach Chatham-Kent.
- **Catchment (own words):** Talk 2 Me and IHP explicitly state Windsor-Essex (IHP: "screens
  Windsor-Essex AND Chatham-Kent newborns, 4,000–5,000 kids per community"); Blind-Low Vision
  states "Windsor-Essex and Chatham-Kent."
- **Disability hook:** direct — speech/language delay, hearing loss, blindness/low vision.
- **Ages:** 0–6 general; Talk 2 Me birth–kindergarten entry; IHP birth–6; Blind-Low Vision ages
  not explicitly stated (provincial standard is birth to school entry).
- **Cost / value:** free (publicly funded, MCCSS/Ministry of Health).
- **How to apply:** Talk 2 Me — referral form; IHP — automatic newborn-screening referral or
  call; Blind-Low Vision — call 519-252-0636 or physician/optometrist referral.
- **URLs:** `https://www.connectwithus.ca/` — LOADED-OK · `/infant-hearing-program/` —
  LOADED-OK · `/blind-low-vision-early-intervention-program/` — LOADED-OK · `/contact/` — 404
  (guessed path; address instead corroborated across the homepage and both programme pages).
- **Contact:** 795 Giles Blvd. E., Windsor, ON N9A 4E5 · main 519-252-9696 ·
  info@connectwithus.ca · IHP/BLV referral line 519-252-0636 · hours Mon–Fri 8:30am–4:00pm.
- **Currency evidence:** three independent first-party pages agree on address/phone; a news
  piece ("Connections Early Years Family Centre marks 50 years of service") corroborates the
  1974 founding and a recent $2.9M capital renovation.
- **Confidence: high** for lead-agency status and contact details; **medium** on exact Blind-Low
  Vision ages (not stated on the page).
- **Modality + provenance:** sub-agent A (claude-sonnet-5, declared), WebFetch of
  `connectwithus.ca` (first-party) + WebSearch corroboration (AM800 CKLW news,
  eriestclairhealthline "Talk 2 Me" listing).
- **Already carried?** `grep -i "connect with us\|connections early years" data/` → 0 hits.
  **NEW.**

---

## L. Children First in Essex County — Infant & Child Development + Special Needs Resourcing (sub-agent A, verified)

### Children First in Essex County

- **What it is:** the Windsor-Essex delivery agent for **Infant and Child Development (ICDP)**
  ("for children from birth to six years showing developmental needs," independently named as
  the Windsor-Essex ICDP member agency by the Ontario Association for Infant and Child
  Development's own directory) and **Special Needs Resourcing (SNR)**, administered by the
  **City of Windsor under the name "Inclusion Services"** with Children First as the ground-
  level Resource Consultant. Also runs Mental Health Services (0–6, plus One Stop Talk for
  under-18s), Autism Services, and parenting workshops (adjacent, noted for completeness).
- **Who runs it:** Children First in Essex County (non-profit).
- **Which municipalities:** office in Windsor; Resource Consultant reaches "every licensed
  early learning and child care program in Windsor-Essex" (City of Windsor's own quote) — all
  nine via outreach from one physical office. ⚠ A passing "Windsor and Kingsville" reference on
  the org's own About page is **UNCONFIRMED** — the org's own Contact page lists only the
  Windsor address; treat the Kingsville second-office claim as an open item, not a fact.
- **Catchment:** Windsor and Essex County, birth–6 core; One Stop Talk extends to under-18.
- **Disability hook:** direct — developmental delay/disability; SNR is the inclusion-support
  mechanism for children with disabilities in licensed child care.
- **Ages:** birth–6 core; One Stop Talk under 18.
- **Cost / value:** free; funders named on site as City of Windsor and Province of Ontario.
- **How to apply:** phone 519-250-1850 or online referral; accepted from caregivers, child care
  centres, community providers, physicians.
- **URLs:** `https://www.children-first.ca/` — LOADED-OK · `/about/` — LOADED-OK ·
  `/contact/` — LOADED-OK (single Windsor address only) ·
  `https://www.eriestclairhealthline.ca/displayService.aspx?id=40409` — LOADED-OK (independent
  corroboration, catchment "Windsor and Essex County," last updated 2026-09-14, same day) ·
  `/services-for-child-care-centres/` — LOADED-OK (describes Inclusion Services/Program Support
  Funding, but the "every licensed" quote actually comes from the City's own page below) ·
  `https://www.citywindsor.ca/residents/social-services/childrens-services/connecting-families-
  to-the-community/Inclusion` — LOADED-OK, **first-party program-owner source**, carries the
  "every licensed early learning and child care program in Windsor-Essex has access to a
  Resource Consultant... through Children First" quote verbatim · `oaicd.ca/infant-child-
  development-program` — LOADED-OK (names Children First as the Windsor-Essex ICDP agency).
- **Contact:** 105-2565 Ouellette Ave, Windsor, ON N8X 1L9 · 519-250-1850 · fax 519-250-1477 ·
  info@children-first.ca.
- **Currency evidence:** eriestclairhealthline record "Last Updated: September 14, 2026" (same
  day); OAICD directory listing independently corroborates the ICDP designation.
- **Confidence: high** for both the ICDP and SNR/Inclusion-Services designations (multi-source
  first-party, including the programme-owner's own page); **medium** on the Kingsville
  second-office claim only.
- **Modality + provenance:** sub-agent A (claude-sonnet-5, declared), WebFetch of
  `children-first.ca`, `eriestclairhealthline.ca`, `oaicd.ca`, `citywindsor.ca` — all directly
  fetched.
- **Already carried?** `grep -i "children first" data/` → 0 hits. **NEW.**

---

## M. Jordan's Principle — SOAHAC's Windsor site, and a MAJOR catchment-edit find (sub-agent A, verified)

### Southwest Ontario Aboriginal Health Access Centre (SOAHAC) — Windsor site

- **What it is:** beyond Caldwell First Nation's own internal Jordan's Principle Coordinator
  (already documented in Phase A), the broader regional Jordan's Principle coordination point
  for Windsor-Essex is **SOAHAC's Jordan's Principle Team**, with a standing Windsor clinical
  site. SOAHAC's own programme page names Windsor as one of four JP delivery sites (London,
  Waterloo Wellington, Owen Sound, Windsor).
- **Who runs it:** Southwest Ontario Aboriginal Health Access Centre (SOAHAC), Indigenous-
  governed; Jordan's Principle Team at JordansPrinciple@soahac.on.ca.
- **Which municipalities:** Windsor (site address); serves families anywhere in Southwest
  Ontario "living off reserve," including all of Windsor-Essex.
- **Catchment (independently confirmed, southwesthealthline.ca record id=12158):** "Windsor,
  Essex County, Aamjiwnaang First Nation, Caldwell First Nation, and Delaware Nation at
  Moraviantown" — explicitly names both Windsor and Essex County and this area's own Caldwell
  First Nation.
- **Disability hook:** broad — Jordan's Principle covers health/social/educational needs
  including disability-related products, services and supports; eligibility gate is First
  Nations status (entitled-to-status or band-recognized child, or a parent/guardian with
  status), not disability-exclusive but highly relevant in practice.
- **Ages:** children/youth, standard Jordan's Principle birth–18, sometimes extended.
- **Cost / value:** no direct cost; SOAHAC helps with the ISC application and, once approved,
  helps set up/purchase the approved service or product.
- **How to apply:** JordansPrinciple@soahac.on.ca.
- **URLs:** `https://www.soahac.on.ca/services/jordans-principle` — LOADED-OK ·
  `https://www.southwesthealthline.ca/displayservice.aspx?id=12158` — LOADED-OK, last updated
  2026-06-15.
- **Contact:** SOAHAC Windsor site (general clinical site, not a JP-specific line) — 1405
  Tecumseh Rd W, Unit 2, Windsor, ON N9B 1T7 · 519-916-1755 · fax 519-253-6567 ·
  info@soahac.on.ca · Mon–Fri 8:30am–4:30pm.
- **Currency evidence:** SOAHAC's own service page (directly fetched) + a southwesthealthline
  record dated 3 months before this research.
- **Confidence: high.**
- **Modality + provenance:** sub-agent A (claude-sonnet-5, declared), WebFetch (soahac.on.ca
  first-party; southwesthealthline.ca second-party healthline).
- **⚠ MAJOR FINDING — this is a CATCHMENT-STOPS-SHORT EDIT, not just a new location row.** A
  follow-up grep found `prog_soahac_jordans_principle` already carried (W1 Waterloo pass,
  last_verified 2026-08-22). **That row's own `notes` already quote the exact catchment
  sentence this session independently re-found — verbatim: "Jordan's Principle Location
  Availability: London - WATERLOO WELLINGTON - Owen Sound - Windsor."** The W1 author reasoned
  through the Waterloo-side implication of that sentence but never extended
  `serves_municipalities` (currently `Kitchener|Waterloo|Cambridge|North Dumfries|Wellesley|
  Wilmot|Woolwich` — **zero Windsor-Essex municipalities**) to cover the Windsor-Essex
  municipalities the SAME source sentence names. **Recommend: extend
  `prog_soahac_jordans_principle`'s `serves_municipalities` to add the nine Windsor-Essex
  municipalities, AND add this Windsor site as a companion location row** (`loc_cscn`'s sibling
  pattern — the project already carries `loc_soahac_waterloo_wellington`, 745 Coronation Blvd,
  Unit #102, Cambridge, as a separate physical-site row for the same programme, suggesting
  "one location row per SOAHAC site" is this project's convention) — a modelling-convention call
  for a verifier, not settled here. **Do not author a brand-new "SOAHAC Jordan's Principle"
  program row from scratch — edit the existing one, and add this as its Windsor companion site.**

---

## N. Four more DSO South West Region-funded agencies for Essex County (sub-agent A, from `dsontario.ca/funded-services`)

Sub-agent A read `dsontario.ca/funded-services` directly (raw HTML via curl, not grepped for the
area name) and found the "Windsor – Essex:" county block naming **eight funded agencies**. Four
are already covered above with independent corroboration (Community Living Essex County,
Community Living Windsor, Family Services Windsor-Essex, Windsor Essex Brokerage for Personal
Supports). The remaining four:

### Assisted Living Southwestern Ontario (A.L.S.O.)
- **What it is:** an MCCSS-funded developmental-disability service agency named in the DSO
  South West Region's Windsor-Essex funded-agency list. Also independently surfaced by
  sub-agent B as a disability-employment "Day Programs" provider under the Erie St. Clair
  Health Line's "Employment Assistance for People with Disabilities" category — **two
  independent research tracks converging on the same org, suggesting it runs more than one
  programme line (residential/day supports AND some employment-adjacent day programming).**
- **Who runs it:** Assisted Living Southwestern Ontario (alsogroup.org).
- **Which municipalities:** Windsor-Essex county block (DSO listing); a specific address
  surfaced by sub-agent B — 1100 University Ave W, Unit A, Windsor, ON N9A 5A7,
  519-969-8188 ext 229 — for its Day Programs specifically.
- **Catchment:** Windsor-Essex (DSO funded-services county grouping).
- **Disability hook:** direct — developmental disability (DSO-funded).
- **Confidence: medium** — existence and the DSO designation are first-party (dsontario.ca
  enumeration); the org's own site (alsogroup.org) was NOT independently fetched by either
  sub-agent this session — flag for a verifier to load it directly before shipping above medium.
- **Modality + provenance:** sub-agent A (dsontario.ca/funded-services) + sub-agent B
  (eriestclairhealthline employment-category listing) — both claude-sonnet-5, declared.
- **Already carried?** `grep -i "Assisted Living Southwestern\|ALSO" data/` → not checked by
  either sub-agent against the full carried set this session; flag for the verifier.

### Harmony in Action
- **What it is:** an MCCSS-funded developmental-disability service agency named in the DSO
  South West Region's Windsor-Essex funded-agency list (harmonyinaction.com).
- **Which municipalities:** Windsor-Essex county block (DSO listing).
- **Confidence: low** — name, DSO designation and domain only; NOT independently fetched by
  either sub-agent. Genuinely new territory, not modelled to depth — flag for the lead's own
  onboarding pass.
- **Modality + provenance:** sub-agent A, `dsontario.ca/funded-services`.
- **Already carried?** Not checked this session.

### St. Francis Advocates Windsor-Essex County
- **What it is:** an MCCSS-funded developmental-disability service agency named in the DSO
  South West Region's Windsor-Essex funded-agency list (mysfa.org).
- **Which municipalities:** Windsor-Essex county block (DSO listing).
- **Confidence: low** — name, DSO designation and domain only; NOT independently fetched.
  Flag for the lead's own onboarding pass.
- **Modality + provenance:** sub-agent A, `dsontario.ca/funded-services`.
- **Already carried?** Not checked this session.

### Karis Disability Services Windsor-Essex County — CATCHMENT-STOPS-SHORT EDIT candidate
- **What it is:** the DSO South West Region's Windsor-Essex funded-agency list names "Karis
  Disability Services Windsor-Essex County" (karis.org) — the SAME national organisation as the
  already-carried `loc_karis` row (2972 Islington Ave, Toronto, `serves_municipalities` = GTA/
  Simcoe/Halton-Peel municipalities, **zero overlap with Windsor-Essex**), but under a
  Windsor-Essex-specific regional-programme label.
- **Verdict: yes, but this needs a first-party check before it can be called either an edit or
  a new row — karis.org itself was NOT fetched by either sub-agent this session** (out of
  budget). Two possibilities, unresolved: (a) Karis operates ONE national intake behind
  karis.org and Windsor-Essex is genuinely served by the same body → EDIT `loc_karis`'s
  `serves_municipalities` to add the nine; or (b) Karis runs Windsor-Essex as a distinct
  regional programme with its own address/contact, deserving its own row (matching the pattern
  used elsewhere in this file for national orgs with genuinely separate regional offices, e.g.
  Canadian Hearing Services). **Recommend a direct fetch of karis.org before either action.**
- **Confidence: medium** on the catchment-gap FACT (a Windsor-Essex-labelled Karis programme is
  named on a provincial funded-agency register); **unresolved** on which fix applies.
- **Modality + provenance:** sub-agent A, `dsontario.ca/funded-services`.
- **Already carried?** `loc_karis` exists (Toronto/GTA-scoped) — this is a candidate for either
  an EDIT or a companion NEW row, pending the karis.org fetch above.

---

## O. CNIB — Windsor community service point (sub-agent A, medium confidence — phone-verify before shipping)

### CNIB — Windsor

- **What it is:** a CNIB community service point in Windsor (Blind/Low Vision Rehabilitation,
  Friendly Visiting, Support Group) — **not** surfaced by CNIB's own "office-locations" finder
  page (likely a JS-driven filter tool that didn't render fully), but corroborated by a Caredove
  booking-platform listing (CNIB's own scheduling backend, first-party-adjacent) naming the same
  address and three service lines.
- **Who runs it:** CNIB (Canadian National Institute for the Blind) / CNIB Foundation.
- **Which municipalities:** Windsor (single confirmed service point); likely Windsor-Essex-wide
  on an outreach basis by analogy to CNIB's model elsewhere in the project (Ottawa Hub, VLRC
  London), but NOT independently confirmed for Windsor specifically.
- **Disability hook:** direct — blindness/low vision.
- **Cost / value:** free ("Free programs and services; retail products sold at cost" — CNIB's
  general national statement).
- **URLs:** `https://www.cnib.ca/en/office-locations` — LOADED-OK but inconclusive (no Windsor
  entry surfaced in the extracted content) · `https://www.cnib.ca/en/event/cnib-mobile-hub-
  windsor-ontario` — **403** direct; via r.jina.ai, 200-but-body-reads-"Access denied" (an
  EXPIRED calendar event, not evidence of an ongoing presence — do not conflate with the
  standing service point below) · `https://www.caredove.com/cnibwindsor` — LOADED-OK,
  first-party-adjacent.
- **Contact:** 4900 Wyandotte Street East, Windsor (a "Suite 200" and phone 519-253-1900
  appeared in WebSearch aggregation only, **not independently corroborated by a directly-
  fetched first-party page — phone-verify before shipping**). National line 1-800-563-2642.
- **Confidence: medium** — two source types converge on the same street address and service
  list, but neither is a clean cnib.ca page, and the suite/phone are single-sourced.
- **Modality + provenance:** sub-agent A (claude-sonnet-5, declared).
- **Already carried?** 11 CNIB rows exist, none in Windsor-Essex (confirmed by both this
  session's pre-flight grep and sub-agent A's). Genuinely new geography for CNIB. **NEW,
  medium confidence.**

---

## P. Canadian Hearing Services (CHS) — Windsor (sub-agent A, high confidence)

### Canadian Hearing Services — Windsor

- **What it is:** a CHS Windsor Hearing Clinic, and — per its own healthline record — the same
  broader "General Support Services" (form-filling/system-navigation help for Deaf/hard-of-
  hearing people) already flagged as valuable on the carried `loc_chs_london` row. **Do not
  model this as a device-store-only clinic.**
- **Who runs it:** Canadian Hearing Services (CHS, national, chs.ca).
- **Which municipalities:** Windsor (single office; explicit catchment below).
- **Catchment (quoted verbatim, eriestclairhealthline id=40196):** "Chatham-Kent, Windsor, and
  Essex County" — a genuinely different, non-overlapping catchment from `loc_chs_london`'s own
  "London Region (London, Middlesex, Bruce, Elgin, Grey, Huron, Lambton, Oxford and Perth)" —
  **confirms Windsor needs its own row, not an edit to `loc_chs_london`.**
- **Disability hook:** direct — deaf/hard-of-hearing.
- **Cost / value:** "Support services are free * set fees for devices and sign language
  interpreting services * membership available"; hearing tests free for 55+, $80 under 55.
- **How to apply:** call or email; no referral required.
- **URLs:** `https://www.chs.ca/windsor` — LOADED-OK (thin) · `https://www.chs.ca/locations/
  windsor` — LOADED-OK (fuller — address, hours, pricing) ·
  `https://www.eriestclairhealthline.ca/displayService.aspx?id=40196` — LOADED-OK, last updated
  2026-07-21 (within 2 months of this research).
- **Contact:** 300 Giles Blvd. E., Unit A3, Windsor, ON N9A 4C4 · toll-free 1-866-518-0000 ·
  TTY 1-877-215-9530 · fax 1-855-259-8152 · info@chs.ca / audiology@chs.ca · Mon–Fri 9am–5pm.
- **Confidence: high** — three independent sources converge on address/phone/catchment/
  services.
- **Modality + provenance:** sub-agent A (claude-sonnet-5, declared).
- **Already carried?** `loc_chs_london`'s catchment explicitly stops short of Windsor-Essex
  (no overlap) — this is a genuinely new geography, not an edit. **NEW.**

---

## Q. March of Dimes Canada — verified absence of a physical office, plus a thin peer-group row (sub-agent A)

### March of Dimes Canada — Windsor After Stroke

- **What it is:** MoDC has **no physical office in Windsor-Essex** — its Southwest Regional
  Office (920 Commissioners Rd E, London) explicitly states its own catchment as
  "London and Middlesex, Oxford and Norfolk, Elgin, Huron and Perth, and Grey and Bruce" and a
  direct fetch of that record states plainly: **"Windsor-Essex is not included in this office's
  service territory."** This is a **verified absence** (grain: MoDC's own Southwest Regional
  Office record; method: direct WebFetch, southwesthealthline.ca id=14012, last updated
  2026-02-09).
- **What DOES have a Windsor-Essex footprint:** the **Windsor After Stroke** peer support group
  under MoDC's After Stroke program — "anyone living in Windsor Essex and the surrounding area
  who has been impacted by stroke," monthly, volunteer-led.
- **⚠ A schedule-day conflict, not silently resolved:** the directly-fetched `afterstroke.ca`
  page states "**Second Tuesday** of each month, from 2 pm – 4 pm"; an earlier WebSearch-engine
  paraphrase said "second **Thursday**." Sub-agent A treated the directly-fetched Tuesday figure
  as authoritative but flagged both for a human glance before shipping a schedule.
- **Which municipalities:** "Windsor Essex and the surrounding area"; no fixed venue address
  published.
- **Disability hook:** direct for the After Stroke group (stroke survivors/caregivers); no
  disability-specific local presence otherwise confirmed. **March of Dimes' employment-
  services, assistive-devices and home/vehicle-modification presence in Windsor-Essex
  specifically was NOT confirmed either way — treat as an unresolved gap, not a verified
  absence** (WebSearch budget ran out before this could be chased — see hunt record; the HVMP
  candidate below (§W) separately confirms no local HVMP office was found either, consistent
  with but not proof of a total absence).
- **Cost / value:** free.
- **How to apply:** 1-888-540-6666 or afterstroke@marchofdimes.ca.
- **URLs:** `https://www.southwesthealthline.ca/displayservice.aspx?id=14012` — LOADED-OK
  (verified-absence quote) · `https://www.afterstroke.ca/supportgroups/windsor-after-stroke/`
  — LOADED-OK.
- **Confidence: high** for the verified absence of a physical MoDC office; **medium** for the
  After Stroke group (schedule conflict unresolved, no venue address).
- **Modality + provenance:** sub-agent A (claude-sonnet-5, declared).
- **Already carried?** `loc_modc_employment` (Hamilton), `loc_mod_york` (York/South Simcoe),
  `loc_modc_after_stroke_niagara` (Niagara), `loc_modc_passport_eastern` (Ottawa) — none cover
  Windsor-Essex; no catchment-stops-short situation for an existing row (genuinely new
  geography). The Niagara After Stroke row is a useful thin-row MODELLING PATTERN to copy.
  **NEW row candidate for Windsor After Stroke; the MoDC-office absence is a negative finding,
  not a row.**

---

## R. Easter Seals Ontario — verified absence, no Windsor-Essex office (sub-agent A)

**Verified absence, high confidence, not a row.** Easter Seals Ontario's own Contact Us page
(`easterseals.org/contact-us/`, LOADED-OK) enumerates NINE regional offices (Toronto/GTA,
Barrie, Kingston, Burlington ×2, Guelph, London, Sudbury, Thunder Bay) — **no Windsor entry
anywhere.** Camps are at Perth (Merrywood) and London (Woodeden), neither in Windsor-Essex.
Marketing copy calling Easter Seals "a champion for children and youth... within the
communities of Windsor-Essex" is general province-wide-mission language, not evidence of a
local office, and should not be read as one; a 1922 Rotary-meeting founding connection to
Windsor is historical trivia, not a current service point. Grain: the organisation's own
complete 9-office contact list, 2026-09-14. Method: direct WebFetch.
**Already carried?** No Easter Seals Ontario row exists (three false-positive text matches on
unrelated orgs, checked by both this session and sub-agent A independently). **No row to
create.**

---

## S. Assistive Devices Program (ADP) — vendor registry census for Essex County, plus the authorizer gap (sub-agent B)

### Assistive Devices Program — Essex County vendor registry

- **What it is:** ADP itself is province-run (Ministry of Health), but devices are supplied by
  registered VENDORS, published as open data on data.ontario.ca CKAN — 13 device-class CSVs.
  Sub-agent B downloaded and parsed all 13 directly (not WebSearch/WebFetch — curl + CKAN API),
  filtered the City column for the nine Windsor-Essex municipalities, and cross-checked the two
  zero-result municipalities by raw substring grep to rule out false negatives (confirmed every
  "Lakeshore" hit is a street name in a DIFFERENT city, never City=Lakeshore; "Pelee" had zero
  raw hits anywhere).
- **⭐ The headline finding the modality brief specifically asked for — "which device classes
  have zero vendor here":**
  - **Windsor carries every one of the 13 device classes.**
  - **Town of Lakeshore and Pelee Island have ZERO vendors for EVERY device class** — a family
    there must travel for ANY ADP device, not just the thin ones.
  - **LaSalle and the Town of Essex each have only 2 vendors total (both hearing-aid
    clinics)** — every other device class (mobility, respiratory, oxygen, prosthetics,
    orthotics, communication aids) must be sourced in Windsor for these two municipalities.
  - **Facial/ocular-maxillofacial prosthetics: ZERO vendors anywhere in Essex County** — the
    province-wide dataset has 35 vendors and none sit in the nine municipalities. The single
    biggest gap of the 13 classes.
  - Amherstburg, Kingsville, Leamington, Tecumseh each have thin-but-real coverage (1–6
    vendors), concentrated in mobility aids, hearing aids and visual aids.
  - Full per-device-class table (12 vendor counts, 1 verified-zero class) is in the source file,
    reproduced in the merge below for the verifier's reference:

  | Device class | Essex-Co. unique vendors | Present in | Zero in |
  |---|---|---|---|
  | Mobility aids | 12 | Windsor(8), Amherstburg(1), Kingsville(1), Leamington(2), Tecumseh(1) | Essex, LaSalle, Lakeshore, Pelee |
  | Hearing aids | 29 | Windsor(17), Tecumseh(6), Amherstburg(3), Kingsville(3), Leamington(3), Essex(2), LaSalle(2) | Lakeshore, Pelee |
  | Visual aids | 10 | Windsor(7), Amherstburg(1), Kingsville(1), Tecumseh(1) | Essex, LaSalle, Lakeshore, Leamington, Pelee |
  | Respiratory equipment & supplies | 8 | Windsor(7), Amherstburg(1) | Essex, Kingsville, LaSalle, Lakeshore, Leamington, Tecumseh, Pelee |
  | Garments/pumps/lymphedema | 6 | Windsor(3), Kingsville(1), Leamington(1), Tecumseh(1) | Amherstburg, Essex, LaSalle, Lakeshore, Pelee |
  | Home oxygen therapy | 5 | Windsor(5) only | all other 8 |
  | Communication aids | 2 | Windsor(2) only | all other 8 |
  | Hearing implants (cochlear) | 2 | Windsor(2) only | all other 8 |
  | Limb prostheses (conventional) | 2 | Windsor(2) only | all other 8 |
  | Orthotic devices | 2 | Windsor(2) only | all other 8 |
  | Telecommunication devices (TTY) | 2 | Windsor(1), Tecumseh(1) | other 7 |
  | Limb prostheses (myoelectric) | 1 | Windsor(1) only | all other 8 |
  | **Facial/ocular-maxillofacial prosthetics** | **0** | **none** | **ALL NINE** |

- **Cost / value:** n/a (locator, not a benefit); ADP typically covers 75% of device cost.
- **URLs:** `data.ontario.ca/api/3/action/package_search?q=assistive+devices` — LOADED-OK
  (JSON, 12 packages) · all 13 child CSVs — every one LOADED-OK (200, valid CSV).
- **Currency evidence:** CKAN `current_as_of` = 2026-03-25 (all filenames `..._en_march_2026.
  csv`) — six months old as of this research; phrase as "as of March 2026."
- **Confidence: high** (province-published open data, downloaded and parsed directly, verified
  absences cross-checked by raw grep against false negatives).
- **Modality + provenance:** sub-agent B (claude-sonnet-5, declared), curl + CKAN API + Python
  csv.DictReader analysis — zero WebSearch used for this specific candidate.
- **Already carried?** `loc_adp_vendor_registry_niagara` is the template row pattern (one
  ship-thin row, not N vendor rows) — no Windsor-Essex equivalent exists. **NEW**, following the
  exact established pattern.

### ADP local authorizers — genuine open question, not a verified absence
Before a vendor can be used, an ADP-registered "authorizer" (OT/PT/audiologist or other
regulated professional) must assess and sign the application. **Ontario does not publish a
consolidated local authorizer directory** — sub-agent B confirmed the eriestclairhealthline
"ADP Authorizers for Mobility" listing for the Windsor-Essex region returns a genuine empty
result ("there are currently no service records for the category selected" — a working
directory tool's empty answer, not a fetch failure); `ontario.ca/page/assistive-devices-
program` doesn't publish one either; Hôtel-Dieu Grace Healthcare's and Windsor Regional
Hospital's (`wrh.on.ca`, NOT `windsorregionalhospital.org`, which doesn't resolve) own pages
were fetched but neither named ADP authorization explicitly on the specific pages read.
**Confidence: low / open question — a genuine research gap the province itself doesn't
document publicly, not a fabricated absence.** Practical family-facing answer: call ADP
centrally (1-800-268-6021) and ask for a local referral, or ask a treating OT/PT/audiologist
directly. Not a row; flag as an open item for the verifier.

---

## T. Healthy Smiles Ontario — Windsor-Essex County Health Unit (WECHU) (sub-agent B, high confidence)

### Windsor-Essex County Health Unit — Healthy Smiles Ontario

- **What it is:** free preventive, routine and emergency dental care for children/youth 17 and
  under in low-income households, with **automatic enrollment for households on OW, Temporary
  Care Assistance, Assistance for Children with Severe Disabilities (ACSD), or ODSP** — a direct
  disability hook via the ACSD/ODSP auto-enrollment.
- **Who runs it:** Windsor-Essex County Health Unit (WECHU) — the mandatory local delivery agent
  for this 100% provincially-funded program.
- **Which municipalities:** all nine (WECHU's full jurisdiction = City of Windsor + County of
  Essex, including Pelee).
- **Ages:** 0–17 (a child benefit; falls inside 0–65 scope for the child's own disability — note
  it does not itself serve adults 18–64, a real gap the modality brief flagged but that was not
  separately researched this session).
- **Cost / value:** free; covers checkups, x-rays, cleaning, sealants, fillings, extractions,
  emergency care, fluoride; excludes cosmetic care.
- **How to apply:** online at `ontario.ca/healthysmiles`, ServiceOntario INFOline
  1-844-296-6306 (TTY 1-800-387-5559), or WECHU's own Oral Health Hotline 519-258-2146 ext.
  1199.
- **URLs:** `https://www.wechu.org/dental/healthy-smiles-ontario` — LOADED-OK.
- **Contact:** WECHU Oral Health Hotline 519-258-2146 ext. 1199. Two clinics: Windsor — 1005
  Ouellette Avenue, N9A 4J8; Leamington — 33 Princess Street, N8H 5C5. ⚠ **The Leamington
  address is the same street block as the City of Windsor's Leamington OW office** (33 Princess
  Street, Unit 130, per Phase A) — WECHU's own page gives no unit number, so whether it's the
  same building/different unit is unconfirmed; worth a co-location note for a family either way.
- **Confidence: high** (first-party health-unit page, full programme description, two named
  addressed clinics, working hotline).
- **Modality + provenance:** sub-agent B (claude-sonnet-5, declared).
- **Already carried?** `grep -i "Healthy Smiles" data/` → only the provincial programme row
  itself, no local-agent row for any area yet. **NEW** for Windsor-Essex.

---

## U. Community Homelessness Prevention Initiative (CHPI) — City of Windsor (sub-agent B, medium confidence)

### City of Windsor — Community Homelessness Prevention Initiative

- **What it is:** provincial funding (consolidated from five former homelessness programs)
  flowed to the municipal Service Manager, covering rent/utility-arrears assistance, emergency
  shelter, Housing First programs and a By-Names Prioritized List.
- **Who runs it:** City of Windsor, as the CMSM for the full Windsor-Essex service-system area —
  consistent with the already-established OW/childcare/housing pattern.
- **Which municipalities:** all nine.
- **Disability hook:** indirect — available to OW and ODSP recipients and other low-income
  persons; not disability-gated on its own, ODSP recipients are an explicitly named eligible
  group. Borderline "routing knowledge" per the project's disability-relevance rule — flag as
  such rather than shipping as a clean disability row.
- **Cost / value:** historical CBC reporting cites ~$10M/year in provincial CHPI funding to
  Windsor (2018-19) and an old per-household rent-arrears cap of up to $900/24 months — **both
  figures are stale (2012–2019 sourcing) and should NOT be treated as current 2026 amounts.**
- **How to apply:** no single standalone "apply for CHPI" form found — CHPI funds several
  programs administered together under the City's broader housing/homelessness umbrella.
- **URLs:** `https://citywindsor.ca/residents/housing/housing-with-supports-and-homelessness-
  prevention` — **JS-only via raw curl** (script/boilerplate only); **LOADED-OK via WebFetch's
  own rendering** (real content: "Rent, Utilities and Other Housing Assistance," "Emergency
  Response," "Housing First Programs," "By-Names Prioritized List").
- **Contact:** not directly surfaced; City of Windsor general line 311 (untested for this
  specific program).
- **Confidence: medium** — delivery agent well-supported; application mechanics and current
  dollar caps not confirmed first-party this session.
- **Modality + provenance:** sub-agent B (claude-sonnet-5, declared).
- **Already carried?** `grep -i "Homelessness Prevention\|CHPI" data/` → existing rows for
  London/Middlesex and West Niagara only; none reach Windsor-Essex. **NEW.**

---

## V. Canada-Ontario Housing Benefit (COHB) — Windsor Essex Community Housing Corporation (sub-agent B, high confidence)

### Windsor Essex Community Housing Corporation — Housing Benefit Team (COHB)

- **What it is:** a federal-provincial, income-tested, PORTABLE housing benefit paid directly to
  eligible households — they do NOT need to live in social/community housing to receive it.
- **Who runs it:** the Housing Benefit Team at Windsor Essex Community Housing Corporation
  (WECHC/CHC), working with the Central Housing Registry – Windsor Essex County (CHR), which
  does the eligibility verification/referral step.
- **Which municipalities:** all nine (CHR/WECHC is the already-established region-wide
  social-housing waitlist delegate).
- **Catchment (own words):** "Windsor and Essex County."
- **⚠ The trade-off a family needs told:** households cannot receive both rent-geared-to-income
  (RGI) housing and COHB simultaneously; approved COHB applicants must consent to be REMOVED
  from the social housing wait list.
- **How to apply:** must first have an eligible application on file with CHR and indicate
  interest in COHB on that application; CHR refers qualifying applicants to CHC's Housing
  Benefit Team, who complete the COHB application.
- **URLs:** `https://www.chrwec.com/cohb.php` — LOADED-OK (full administration structure,
  eligibility, catchment, address, phone, email, hours) · `https://www.wechc.com/windsor-essex-
  housing-benefit` — seen in search results, not separately fetched, same org's own page.
- **Contact:** CHR Windsor Office — 2470 Dougall Avenue, Unit 6, Windsor, ON N8X 1T2 ·
  519-254-6994 · chrwec@wechc.com · Mon–Fri 8:30am–4pm (closed noon–1pm). CHC Housing Benefit
  Team — 519-776-4631 x4005 · housingbenefit@wechc.com.
- **Confidence: high** (first-party org page, specific address + two contact points, consistent
  with the already-established Phase A CHR/WECHC addresses).
- **Modality + provenance:** sub-agent B (claude-sonnet-5, declared).
- **Already carried?** `grep -i "COHB\|Canada-Ontario Housing Benefit" data/` → existing rows
  for Simcoe, Niagara, Ottawa, Waterloo, Toronto; none reach Windsor-Essex. **Note for the
  verifier:** CHR/WECHC may already be captured as a `local_resources` row from Phase A-adjacent
  work under a different program — reconcile before authoring, this may be an
  `administers_programs` addition to an existing row rather than a brand-new one.

---

## W. Ontario Renovates and the Home and Vehicle Modification Program — two DIFFERENT programs, two different confidence levels (sub-agent B)

### City of Windsor Housing Services — Ontario Renovates
- **What it is:** a one-time forgivable home-repair loan; for the **accessibility-modification**
  stream specifically, the first $5,000 is a straight GRANT, not a loan — a meaningful
  disability-relevant distinction from the general repair stream.
- **Who runs it:** City of Windsor Housing Services (Community Development and Health Services
  division), as CMSM.
- **Which municipalities:** all nine.
- **Disability hook:** direct — the accessibility stream is explicitly named with its own
  $5,000-grant structure.
- **Cost / value:** ⚠ **the "$25,000 forgivable loan / $5,000 accessibility grant / apply
  before Dec 1" figures came from a general cross-CMSM search summary (blending in other
  regions' current-year pages, e.g. London's), NOT a Windsor-specific first-party fetch — treat
  as PROVINCIAL-PATTERN, not Windsor-confirmed, until a verifier loads citywindsor.ca's own
  Ontario Renovates page directly** (attempted once, `ECONNREFUSED`, not retried within budget).
- **How to apply:** completed applications return to City of Windsor, 400 City Hall Square East,
  3rd Floor Suite 301, Windsor, ON N9A 6L7, Attention: Ontario Renovates — **the same building
  as the City's main OW office**, worth telling a family.
- **Confidence: medium** — delivery agent and mailing address well-grounded; dollar figures and
  deadline unconfirmed for Windsor specifically.
- **Already carried?** `grep -i "Ontario Renovates" data/` → Simcoe and Waterloo only. **NEW.**

### Home and Vehicle Modification Program (HVMP) — March of Dimes Canada, centrally administered
- **What it is:** a DISTINCT program from Ontario Renovates — funded by the Ministry for Seniors
  and Accessibility, delivered by March of Dimes Canada province-wide, for home/vehicle
  modifications removing physical barriers for people with a recurring/lifelong disability
  significantly impairing mobility/daily living. Home mods up to $15,000 LIFETIME; vehicle mods
  up to $15,000 every 10 years.
- **Who runs it:** March of Dimes Canada, centrally via its London and North York regional
  offices — **NOT independently confirmed first-party** (the London/North York claim came from
  a WebSearch AI-summary, not a directly-read contact page) — treat the office locations as
  UNVERIFIED, though the "no Windsor-Essex local office" framing is consistent with §Q's
  independently-verified finding that MoDC has no Windsor-Essex physical office at all.
- **URLs:** `marchofdimes.ca/en-ca/programs/am/hvmp` — **blocked (Incapsula bot-wall) via raw
  curl** (200 status, challenge-iframe body, no real content); **LOADED-OK via WebFetch**
  (got past the bot-wall, real programme text); cross-confirmed via `r.jina.ai` proxy (same
  content, rules out a WebFetch hallucination). No Windsor-Essex-specific contact found on the
  page itself.
- **Confidence: low-medium.** "Administered centrally, no Windsor-Essex local agent" is
  plausible and consistent with the evidence but is a genuine research gap, not a fully
  verified absence — a local March of Dimes Employment Services presence (which DOES exist per
  §X below) might also handle HVMP intake locally; this was not checked either way.
- **Already carried?** `grep -i "Home and Vehicle Modification\|HVMP" data/` → an MCCSS East
  regional office (Ottawa) mention is unrelated to this program. Genuinely new for
  Windsor-Essex, low-medium confidence.

---

## X. Employment Ontario — disability-keyed providers in Windsor-Essex (sub-agent B, medium confidence)

Six organisations surfaced under the Erie St. Clair Health Line's own "Employment Assistance
for People with Disabilities" category filter for Windsor-Essex (LOADED-OK,
`listservices.aspx?id=10707&region=WindsorEssex`) — a curated regional directory, not itself a
government source, treated as medium-confidence sourcing:

### Windsor Essex Employment Group (WEEG)
- **What it is:** per WebSearch-summary only (the org's own site was **unreachable by every
  method tried** — WebFetch `ECONNREFUSED`, curl HTTP 000 with and without a browser
  User-Agent, `r.jina.ai` 15-second TimeoutError reaching the origin itself): a coordinating/
  network body "to maximize local employment services through networking by identifying,
  creating and promoting accessible employment pathways for persons with disabilities in
  Windsor/Essex."
- **Confidence: low** — genuinely unverified first-party; `weeg.ca` is down or blocking every
  fetch path tried this session. Flag for a manual browser check or later retry.

### Other disability-employment-category entries (all from the same healthline listing, medium confidence, addresses/phones as published)
- **Community Living Windsor — Employment Supports** (intellectual/developmental disability
  focus).
- **Mental Health Consumer Survivor Employment Association of Essex County — Ten Friends
  Diner**, 1412 Wyandotte St E, Windsor, ON N9A 3K9, 519-254-3000 (mental-health consumer/
  survivor employment).
- **Assisted Living Southwestern Ontario — Day Programs**, 1100 University Ave W, Unit A,
  Windsor, ON N9A 5A7, 519-969-8188 ext 229 (see also §N — DSO-funded agency; day-program
  framing here suggests broader developmental/physical disability support, not pure job
  placement).
- **Family Services Windsor-Essex — Avenues**, 519-966-5010 (see also §E — this is the SAME
  FSWE/Avenues org already written up in this file for its Passport/SSAH budgeting role;
  its appearance in the disability-employment category suggests Avenues may ALSO carry an
  employment-support angle — not independently confirmed, flag for a verifier rather than
  splitting into two rows).
- **Mental Health Connections**, 370 Erie St E, Windsor, ON N9A 3X3, 519-256-4854.
- **South Essex Community Council — Leamington Office — Career Hub**, 215 Talbot St E,
  Leamington, ON N8H 3X5, 519-326-8629 — **the only entry in this category located outside
  Windsor proper**, confirming county-side reach for this specific service.
- **Confidence: medium** for these six (real, disability-category-filtered addresses/phones on
  a live directory); **low** for WEEG specifically.
- **Modality + provenance:** sub-agent B (claude-sonnet-5, declared).
- **Already carried?** `grep -i "Employment Ontario\|ODEN" data/` → Toronto, York, Simcoe/
  Barrie, Durham, London/Middlesex, Ottawa, Waterloo; none reach Windsor-Essex. **NEW**
  territory for this area.

---

## Y. Ontario Electricity Support Program (OESP) — centrally administered; the local-utility map is the real local-agent finding (sub-agent B, high confidence except one gap)

**OESP itself is a genuine, verified "administered centrally, no local agent" case** — an
ongoing bill credit run province-wide by the Ontario Energy Board via a central application.
The practical local touchpoint (where the credit lands, and the number a family calls) is their
own electricity DISTRIBUTOR, which varies materially by municipality:

| Municipality | Utility (local distributor) | Confidence |
|---|---|---|
| Windsor | **EnWin Utilities Ltd.** (519-255-2727) | high |
| Amherstburg, LaSalle, Leamington, Tecumseh | **Essex Powerlines Corporation** (municipally owned; ~30,000 customers) | medium-high (two independent pages agree) |
| Kingsville; Essex (town, incl. Harrow, Cottam); Belle River & Comber (within Lakeshore) | **E.L.K. Energy Inc.** (municipally owned by the Town of Essex; ~12,600 customers) | **high — directly confirmed on elkenergy.com/about-us/about-us, LOADED-OK, verbatim: "Belle River, Comber, Cottam, Essex, Harrow and Kingsville"** |
| Pelee (Island) | **Hydro One Networks Inc.** (submarine cable from Leamington; ~500 residents; confirmed via CBC reporting on a 2019 multi-week outage) | high |
| Rest of Lakeshore (Puce, Stoney Point, Staples, Woodslee, etc.) | **UNRESOLVED** — not confirmed (`lakeshore.ca/en/living-here/utilities.aspx` 404'd; the homepage carries no substantive content). Plausibly Hydro One by default-rural-distributor pattern, but **explicitly not asserted as fact.** | none — open item |
- ⚠ **Recent structural change, unverified first-party:** a WebSearch summary claimed E.L.K.
  Energy was "acquired by the ENWIN Group in late 2025" — not independently confirmed on a
  first-party page; if true, EnWin and E.L.K. Energy may share ownership while remaining
  today distinct utilities with distinct territories per elkenergy.com's own current text. Flag
  for a freshness re-check.
- **Disability hook:** indirect (income-based, not disability-gated) — genuine routing
  knowledge per the project's rule, valuable as the practical local contact for a family
  managing a disabled household member's higher energy costs (medical equipment, heating/
  cooling).
- **Confidence: high** for four of the five resolved mappings (each independently corroborated
  by at least one first-party page or credible news source); **unresolved** for the remainder of
  Lakeshore township.
- **Modality + provenance:** sub-agent B (claude-sonnet-5, declared).
- **Already carried?** `grep -i "Ontario Electricity Support\|EnWin\|Essex Powerlines" data/` →
  existing OESP-related rows are Hamilton and Durham; none of the three Windsor-Essex utility
  names appear anywhere. **NEW.**

---

## Z. Ontario Disability Support Program (ODSP) — Windsor local office (sub-agent B + lead corroboration)

### ODSP Office — Windsor
- **What it is:** the PROVINCIAL income-support office (MCCSS), distinct from the City of
  Windsor's municipal Ontario Works office (§I) — where a Windsor-Essex resident's ODSP Income
  Support CASE is actually held.
- **Who runs it:** Ministry of Children, Community and Social Services (MCCSS), provincial —
  NOT the City of Windsor.
- **Which municipalities:** Windsor-Essex broadly (single provincial office, assignment by
  postal code, consistent with the pattern elsewhere in the carried dataset).
- **⚠ Cross-source corroboration worth noting:** sub-agent B found **270 Erie St E, Windsor, ON
  N9A 7E3** (phone 519-254-1651 / 1-800-387-7327 / 519-254-4850 for hours) converging across
  FOUR independent secondary-listing sources (eriestclairhealthline, 211North, Canpages, Yellow
  Pages) — **and this is the SAME ADDRESS my own earlier research surfaced independently**, from
  a different search entirely, while investigating ACSD: a WebSearch result paraphrased Family
  Respite Services' ACSD page as giving "c/o Ministry of Community and Social Services, P.O. Box
  1810 Station A, 270 Erie St. E, Windsor, ON, N9A 7E3" as ACSD's own government office address.
  **Two independent research tracks (mine on ACSD, sub-agent B's on ODSP) converged on 270 Erie
  St E as an MCCSS regional office address — this is now a five-source convergence (4 secondary
  listings + my own independent ACSD-search finding), though STILL no single first-party
  ministry page has been directly fetched by anyone this session.**
- **How to apply:** in person/phone/mail at the office above, or online via the provincial ODSP
  portal.
- **URLs:** none directly fetched first-party this session by either agent —
  `officelocator.mcss.gov.on.ca` was identified as the authoritative next step but not queried.
  **Flag for a verifier: confirm 270 Erie St E first-party before shipping above medium.**
- **Confidence: medium-high** given the five-source convergence, but capped below high pending
  a first-party ministry fetch.
- **Modality + provenance:** sub-agent B (claude-sonnet-5, declared) + lead's own independent
  earlier finding (§C, ACSD research) — merged here as cross-corroboration.
- **Already carried?** `grep -i "ODSP" data/` → extensive coverage for Halton/Burlington,
  Niagara/St. Catharines, Ottawa, Waterloo-Kitchener, Waterloo-Cambridge, all following the same
  "ODSP Office — [City]" row pattern; **no Windsor-Essex row exists.** **NEW**, following the
  established pattern.

---

## Sub-agents declared

**Sub-agent A — children's/health/vision/hearing cluster.** Model: **claude-sonnet-5**,
explicitly named on the spawn. Asked to research Preschool Speech and Language, Infant and
Child Development, Blind-Low Vision, Infant Hearing, Special Needs Resourcing, the children's
coordinated-access door, JMCC's satellite sites, Jordan's Principle's regional focal point, DSO
SWR's funded-agency list for Essex County, and CNIB/Canadian Hearing Services/March of Dimes/
Easter Seals local presence. Came back with: JMCC (full CTC row + Entry to School + SmartStart
Hub), Connections Early Years Family Centre (PSL/IHP-lead/BLV), Children First in Essex County
(ICDP/SNR), a MAJOR SOAHAC/Jordan's Principle catchment-edit find, four more DSO-funded
agencies (one itself a second catchment-edit candidate — Karis), CNIB Windsor, Canadian Hearing
Services Windsor, a verified MoDC-office absence plus a thin After Stroke row, and a verified
Easter Seals absence. ~65–70 tool calls, ~22 WebSearch (1 rejected on the shared budget cap),
~30 WebFetch, ~9 curl/Bash. Files read back by me in full: `subagent_a_children_health.md`
(416 lines) and `subagent_a_hunt.md` (116 lines). I independently corroborated its DSO-Windsor-
office finding (I found the same office via a different CSCN page) and its `loc_cscn`
catchment-edit finding (I found the same gap independently, from a different starting point) —
both now cross-agent-corroborated, raising my confidence in each.

**Sub-agent B — income/housing/employment cluster.** Model: **claude-sonnet-5**, explicitly
named on the spawn. Asked to research ADP vendor gaps for Essex County (by device class),
Healthy Smiles Ontario, CHPI, COHB, Ontario Renovates/HVMP, Employment Ontario disability-keyed
providers, OESP's local-utility angle, and the ODSP income-support local office. Came back
with: a full 13-device-class ADP vendor census for Essex County (Lakeshore/Pelee = zero
vendors for every class; facial/ocular-maxillofacial prosthetics = zero vendors anywhere), the
ADP-authorizer gap logged honestly as unresolved (not a fabricated absence), Healthy Smiles
Ontario/WECHU, CHPI, COHB, Ontario Renovates, HVMP (low-medium, MoDC bot-walled but got past
via WebFetch/r.jina.ai), six Employment Ontario disability-keyed providers (WEEG itself
unreachable by every method tried), a five-municipality OESP/local-utility map (one gap
unresolved, honestly), and the ODSP Windsor office address — which I was able to independently
corroborate against my own earlier ACSD research, raising it to a five-source convergence.
~55–60 tool calls, ~18 WebSearch (2 rejected on the shared budget cap), ~9 WebFetch, ~24
curl/Bash, 2 r.jina.ai. Files read back by me in full: `subagent_b_income_housing.md`
(720 lines) and `subagent_b_hunt.md` (249 lines).

**Both sub-agents independently hit and correctly reported the same session-wide WebSearch
ceiling I hit myself later in my own research** — this is the brief's "per agent-tree" budget
rule playing out exactly as documented: three agents sharing one 200-call pool, each logging
"I ran out of search" honestly rather than silently degrading quality.
