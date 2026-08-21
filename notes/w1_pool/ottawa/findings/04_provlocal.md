# Ottawa — Modality 04: provincial/federal programme → local delivery agent

Model running this modality: **Sonnet 5** (Claude Code CLI, model id `claude-sonnet-5`).
Two sub-agents spawned, both declared explicitly as model **sonnet** — see the hunt record
for their full reports. Everything below either confirms/deepens Phase A
(`../00_phase_a.md`) or is new. Read Phase A first; Passport, DSO Eastern, Ontario Health
atHome Champlain and CHEO's CTC role were already partly sourced there.

Baseline dedup grep (`grep -il` against `data/local_resources.csv` and `data/programs.csv`
for every org name in this file) returned clean for all of them — **none are already
carried under this or another area.** Details per-candidate below.

---

### Passport Program — March of Dimes Canada, Eastern Region Passport Office
- **What it is:** the local agency that administers and delivers Passport funding once DSO
  confirms a person's eligibility — a required second hop, not a duplicate of DSO.
- **Who runs it:** March of Dimes Canada (national charity), tier = provincial-program
  delivered locally, Eastern Region office.
- **Which municipality/municipalities:** Ottawa (City of); the office's own catchment is
  wider — see Catchment.
- **Catchment:** March of Dimes' own page, quoted: "In Eastern Ontario the Passport Program
  is administered by March of Dimes Canada, serving the communities of **Ottawa-Carleton,
  Stormont-Dundas-Glengarry, Prescott-Russell, and Renfrew County**." The
  champlainhealthline.ca record files it under "Ottawa (City of)" only — a filing
  convention, not a narrower catchment; the org's own page is the fuller, authoritative
  statement.
- **Disability hook:** healthline record, quoted: "Individuals 18 years and older who live
  with a developmental disability and need support to participate in the community."
- **Ages:** 18+ (Passport itself; DSO eligibility is assessed from 16).
- **Cost/value:** no fees; funding tops up the province-wide baseline/full Passport
  allocation (already-carried program rows `prog_passport_baseline`/`prog_passport_full`).
- **How to apply:** two-hop and easy to get wrong. Apply to **DSO Eastern Region first**
  (1-855-376-3737); once DSO confirms eligibility and completes assessment, "the DSO will
  transfer your application for Passport funding to March of Dimes Canada where it is
  reviewed and the applicant is placed on a wait list." March of Dimes cannot take the
  application directly; wait times are not predictable — "Due to the large volume of
  applicants on the service registry, it is not possible to predict when an application may
  be selected for funding," and applicants on the wait list must tell DSO about any change
  of name/address/phone/living situation/needs. A caregiver told simply "call March of
  Dimes" (a nationally-known org for its own separate programs) risks landing in the wrong
  queue.
- **URLs:** `https://www.marchofdimes.ca/en-ca/programs/ddlsp/passport` — LOADED-OK (Phase
  A, 200, 4,174 b). `https://www.champlainhealthline.ca/displayService.aspx?id=212680` —
  LOADED-OK (200), gives hours and a fresher last-updated date.
- **Contact:** 117 Centrepointe Dr, Suite 250, Ottawa ON K2G 5X3. Tel 613-596-3463,
  toll-free 1-877-695-7999. Hours Mon–Fri 9:00 a.m.–4:30 p.m. (champlainhealthline).
- **Currency evidence:** champlainhealthline record last updated **2025-10-30**.
- **Confidence:** high.
- **Modality + provenance:** confirmed from Phase A + deepened via WebSearch/WebFetch on
  champlainhealthline.ca and scsonline.ca's own Passport FAQ.
- **Already carried?** grep clean — not in `data/`.

---

### DSO Eastern Region (DSOER) — administered by Service Coordination Support (SCS)
- **What it is:** the single point of access to apply for/be assessed for adult
  developmental-services funding (Passport, residential, community participation) in
  Eastern Ontario.
- **Who runs it:** Service Coordination Support (SCS), a transfer-payment agency; tier =
  provincial-program delivered locally.
- **Which municipality/municipalities:** Ottawa; region also covers Stormont-Dundas-
  Glengarry, Prescott-Russell, Renfrew (per Phase A).
- **Catchment:** dsontario.ca "Find your area DSO," quoted: "Embrun · Ottawa Region ·
  Prescott-Russell · Renfrew · Stormont, Dundas & Glengarry."
- **Disability hook:** developmental disability, adult (16 to apply, 18 to be confirmed
  eligible) — inherited from the already-carried `prog_dso` row.
- **Ages:** application at 16; eligibility confirmed at 18; no upper bound found.
- **Cost/value:** no fee; this is intake, not a benefit itself.
- **How to apply — the actual route, now sourced beyond Phase A's summary:**
  1. Submit the online referral at `scsonline.ca/en/intake/application-dsoer/` (or call).
  2. DSOER sends a letter saying whether you're eligible for MCCSS-funded services.
  3. If eligible, an assessor books **two ~3-hour meetings** to complete the application
     package and assess support needs; applicants are asked to bring "at least 2 people who
     know you well."
  4. Once needs are determined, the person is "connected to services that are available in
     your area" — quoted caveat: "Completion of the application package does not guarantee
     access or the start of services."
  - People **without** an assigned case manager can also book the SCS "Resource Room" at
    `scsonline.ca/booking` — the Ottawa-specific intake channel the brief asked for.
- **URLs:** `https://scsonline.ca/services/dsoer/` — LOADED-OK. `https://www.dsontario.ca/
  agencies/dso-eastern` — LOADED-OK (Phase A). `https://scsonline.ca/` — LOADED-OK.
- **Contact:** 507 – 1400 St. Laurent Blvd., Ottawa ON K1K 4H4. Toll-free
  1-855-DSO-ERDS / 1-855-376-3737, fax 1-855-858-3737, TTY Bell Relay, email
  admin@dsoer.ca. SCS's own general line 613-748-1788, hours Mon–Fri 8:30 a.m.–4:00 p.m.
- **⚠ Unresolved discrepancy, both sides quoted (not asserting either is wrong):** the
  scsonline.ca DSOER page states there is **no** separate Ottawa local line beyond the
  1-855 toll-free number. But the champlainhealthline.ca record for L'Arche Ottawa
  (id=212436, last updated 2025-09-24) instructs: "Call Developmental Services Ontario
  (DSO) at **613-748-5899** to apply." A WebSearch corroborated 613-748-5899 as a DSO
  Eastern Region Ottawa contact line via a Community Navigation of Eastern Ontario (cneo-
  nceo.ca) record, but I could not load that record's own page to confirm the number
  independently of search-snippet extraction. Flagging for Phase B rather than picking a
  side.
- **Currency evidence:** SCS site is the org's own live intake portal; L'Arche record dated
  2025-09-24.
- **Confidence:** high on the SCS/DSOER identity and address; medium on the
  613-748-5899 direct line specifically (one un-independently-confirmed source).
- **Modality + provenance:** Phase A + deepened via WebFetch on scsonline.ca and
  champlainhealthline.ca.
- **Already carried?** grep clean.

---

### Special Services at Home (SSAH) — MCCSS Eastern Regional Office (NOT DSO/SCS)
- **What it is:** a distinct MCCSS program for children (under 18) with a physical and/or
  developmental disability — reimburses support workers, skill-building services and
  temporary respite. It is **NOT processed by DSO/SCS** — a genuinely different door from
  the adult DSO pathway, confirmed on the ontario.ca SSAH page itself: "Applications are
  processed by the Ministry of Children, Community and Social Services (MCCSS) regional
  offices directly... The program is not administered through Developmental Services
  Ontario (DSO)," though DSO is referenced as a resource once the child nears 18.
- **Who runs it:** MCCSS Eastern Regional Office directly (a ministry office, not a
  transfer-payment agency) — tier = provincial, delivered from a regional ministry office.
- **Which municipality/municipalities:** Ottawa (the office serves it; office itself is
  physically in Ottawa).
- **Catchment:** 211 record for the office, quoted verbatim: "Frontenac County, Hastings
  County, Kingston, Lanark County, Leeds and Grenville United Counties, Lennox and
  Addington County, **Ottawa**, Prescott and Russell United Counties, Prince Edward County,
  Renfrew County, Stormont, Dundas and Glengarry United Counties."
- **Disability hook:** quoted verbatim: "Eligible children must need extra support, beyond
  what is expected for their age, because of a physical and/or developmental disability, so
  that they can take part in daily activities at home and in the community."
- **Ages:** under 18; must live at home with main caregiver, or separately without support
  from other government-funded out-of-home (residential) services.
- **Cost/value:** reimbursement program; funding envelope not stated on the pages loaded
  (out of scope for this modality — a program-depth question).
- **How to apply — what a family actually does:** apply online (ontario.ca) or download and
  mail a paper application to the local regional office; documentation of functional
  limitations from a regulated health professional is required; "only one individual with
  decision-making responsibility for the child can apply for funding."
- **URLs:** `https://www.ontario.ca/page/special-services-home` — LOADED-OK.
  `https://211central.ca/record/72359463/` — LOADED-OK, most-detailed record.
  `https://www.champlainhealthline.ca/displayService.aspx?id=212545` — LOADED-OK, address +
  currency. `https://www.ontario.ca/page/regional-offices-ministry-children-community-and-
  social-services` — LOADED-OK, independent corroboration of address/phone.
- **Contact:** 347 Preston St, 3rd Floor, Ottawa ON (postal code recorded two ways across
  sources — **K1S 2T7** on the champlainhealthline/211 records and **K1S 3H8** on the
  ontario.ca regional-offices page; both point to the same building, flagging the
  discrepancy rather than picking one). Main line **613-234-1188** (independently
  corroborated on both ontario.ca and the 211/healthline record last-updated 2026-07-02 —
  this is the CURRENT number). Toll-free 1-800-267-5111. SSAH/ACSD-specific fax
  613-787-5284. Two OLDER numbers appear in stale-looking search snippets (613-788-2399,
  613-787-3959 as TTY) that do not match the two independently-dated primary sources —
  treat 613-234-1188 as the number to carry and the others as superseded/legacy.
- **Currency evidence:** ontario.ca regional-offices page + champlainhealthline record
  independently agree on 613-234-1188; healthline record dated **2026-07-02**.
- **Confidence:** high on program/office identity and catchment; medium on the exact
  postal code (two spellings, not resolved) and on which of the older phone numbers, if
  any, is still live.
- **Modality + provenance:** new find — not touched in Phase A. Found via WebSearch
  ("Special Services at Home Ottawa apply Eastern Region") then corroborated on three
  independent records.
- **Already carried?** grep clean.

---

### Ontario Autism Program (OAP) — AccessOAP (centralized) + local core-clinical-service providers
- **What it is:** two distinct layers. (1) **AccessOAP** is the OAP's single, **province-wide,
  centralized** independent intake organization — care coordination is NOT delivered from
  an Ottawa office; there is no Ottawa AccessOAP location to find, and that absence is
  itself the finding (method: direct site read of accessoap.ca — no office locator, one
  province-wide toll-free line). (2) **Core clinical services** (ABA, speech-language
  pathology, occupational therapy, mental health) are purchased by families directly from
  qualified providers of their choice — the program does not assign a local agency. Ontario
  runs a **voluntary** self-registered directory (`oapproviderlist.ca`), explicitly
  "voluntary for professionals to join" — not all qualified local providers are listed.
- **Who runs it:** AccessOAP (funded by MCCSS) for intake/care coordination; individual
  private clinics for core clinical services. Tier: provincial-centralized (AccessOAP) +
  private-market (clinical delivery).
- **Which municipality/municipalities:** Ottawa, via province-wide/voluntary-directory
  mechanisms rather than a designated local office.
- **Catchment:** province-wide for AccessOAP; individual clinics state their own service
  area.
- **Disability hook:** ASD diagnosis by a qualified professional; services to age 18.
- **Ages:** 0–18 (OAP scope).
- **Cost/value:** care coordination free; core clinical services purchased against a
  family's OAP funding allocation.
- **How to apply:** call AccessOAP toll-free **1-833-425-2445** to register; after the
  Determination of Needs process, a care coordinator helps the family choose providers —
  including "resources or additional information about how to find providers" — but does
  not assign one.
- **Sample Ottawa-area core-clinical providers found (not exhaustive — the directory is
  voluntary and market-driven, not a closed list):**
  - **The Speech Associates** — SLP + CPBAO-licensed RBA-delivered ABA, serving the
    National Capital Region. Tel 613-604-2103.
  - **Nexus ABA Therapy** — ABA, speech, OT delivered in-home, serving Ottawa incl.
    Orléans/Kanata/Barrhaven. Tel 416-832-0882 (head office not local; delivery is).
- **URLs:** `https://accessoap.ca/providers/` — LOADED-OK (via r.jina.ai; direct WebFetch
  TLS-failed, a measured trap-4 variant — cert issue, not a block). `https://
  oapproviderlist.ca/search/` — found via search, not independently loaded. Speech
  Associates / Nexus ABA — found via search, not independently loaded (medium confidence).
- **Contact:** AccessOAP 1-833-425-2445. The Speech Associates 613-604-2103. Nexus ABA
  Therapy 416-832-0882.
- **Currency evidence:** accessoap.ca/providers/ carries a 2022-03-22 publish stamp per the
  jina reader's metadata — the PAGE's content (the provider-list mechanism itself) reads as
  a stable, still-current description of policy rather than a dated announcement; the two
  sample clinics were not independently dated.
- **Confidence:** high on "AccessOAP is centralized, no local office" and on "core clinical
  service delivery is an open private market, not an assigned local agency" (both are
  policy facts stated by the province's own site); low-medium on the two sample clinics
  (single-source, WebSearch-only, not independently browser-verified).
- **Modality + provenance:** WebSearch + WebFetch/jina. This is a case where "administered
  centrally, no local agent" is itself the correct record for AccessOAP, and "open market,
  not an assigned agent" is the correct record for core clinical services.
- **Already carried?** grep clean (checked "accessoap" and "ontario autism program").

---

### Assistive Devices Program (ADP) — Ottawa vendors by device class; NO authorizer directory exists
- **What it is:** ADP funds assistive devices; a **vendor** sells/dispenses the device and
  submits the claim, while an **authorizer** (a qualified health professional, e.g. an OT
  for mobility aids) is a separate, distinct role who assesses eligibility and signs off —
  described by ontario.ca as "the gatekeeper to the program." **These are confirmed
  different roles**, and Ontario publishes open data for vendors only. This is a real,
  sourced absence, not a search failure: CKAN searches for "ostomy" and "insulin pump
  vendor" returned zero ADP-vendor datasets — ADP has no open vendor data for those device
  categories at all (they may not be current ADP categories), and there is no public
  authorizer directory for any device class except a narrow exception noted below.
- **Who runs it:** the vendor businesses themselves (private, ADP-registered); no local
  agent runs "the authorizer function" as an entity — it's distributed across qualified
  clinicians embedded in hospitals/clinics/private practice.
- **Which municipality/municipalities:** Ottawa — 177 vendor rows found (excludes former-
  municipality City values like Nepean/Kanata/Orléans/Gloucester/Vanier/Stittsville/
  Greely/Manotick, which appear as SEPARATE City values in the source data and were not
  unioned in; Phase B should decide whether to fold those in for full City-of-Ottawa
  coverage).
- **Catchment:** each vendor's own address; dataset has no catchment field beyond City.
- **Disability hook:** ADP eligibility itself (already-carried program).
- **Ages:** ADP program-level, not vendor-specific.
- **Cost/value:** ADP funds a % of device cost per already-carried program rules; not
  vendor-specific.
- **How to apply:** a family gets assessed by an authorizer (found through their own
  clinician network — no directory), then takes the authorization to a registered vendor of
  their choice.
- **Source dataset:** data.ontario.ca / CKAN, **9 dataset pages containing 13 English CSVs**
  (each with a French counterpart), columns `Vendor, Device, Address, City, Postal Code,
  Telephone, E-mail` — **no registration/authorization-number column in any file**. All 13
  files refreshed as one batch **2026-03-25** (confirmed via each dataset's
  `metadata_modified`/resource `last_modified`); as of today (2026-08-21) that is ~5 months
  old. Total rows across all 13 files: 4,908 (province-wide).
- **Ottawa vendor counts by device class (all 13 classes have ≥1 Ottawa vendor — none are
  zero):**

  | device class | Ottawa vendors (rows) | distinct businesses |
  |---|---|---|
  | Communication aids | 6 | 3 (Bruyère Continuing Care; Ottawa Children's Treatment Centre/CHEO; The Rehabilitation Centre) |
  | Hearing aids & FM systems | 38 | 24 (incl. HearingLife ×5, HearCANADA ×5, Davidson Hearing Aid Centres ×5) |
  | Cochlear-implant replacement speech processors | 7 | 7 (incl. CHEO, The Ottawa Hospital Civic Campus) |
  | Telecommunication devices (TTY) | 1 | 1 — Canadian Hearing Services only |
  | Facial/ocular-maxillofacial prosthetics | 3 | 3 |
  | Garments & pumps (pressure modification) | 2 | 2 |
  | Custom orthotic braces | 5 | 5 |
  | Limb prostheses, conventional | 5 | 5 |
  | Limb prostheses, externally powered/myoelectric | 4 | 4 |
  | Mobility aids | 44 | 11 (up to 4 sub-devices each) |
  | Home oxygen therapy | 4 | 4 |
  | Respiratory equipment & supplies | 53 | 8 (up to 5 sub-devices each) — largest class |
  | Visual aids | 5 | 5, all "Low-Tech"; **zero "High-Tech" Ottawa vendors — a real absence within the class** |

  Full name/address/phone rows for the smaller classes (communication aids, cochlear,
  telecommunication, facial prosthetics, garments/pumps, orthotic braces, limb prostheses,
  home oxygen, visual aids — 45 vendor rows total) are captured verbatim in the hunt record.
  The two largest classes (hearing aids 38 rows, mobility 44 rows, respiratory 53 rows) are
  summarized by business name in the hunt record with the raw CSVs preserved at
  `/private/tmp/claude-501/.../scratchpad/adp/` for a follow-up session to re-extract in
  full if the row-level detail is wanted for shipping.
- **The one exception to "no public authorizer list":** the Communication Aids CSV alone
  carries a `Device` value literally reading "Communication Aids (**Individual
  Authorizers**)" alongside "Communication Aids (Clinics)" — the same 3 Ottawa
  organizations appear under both labels. This is class-specific and narrow, not a general
  authorizer directory.
- **URLs:** 13 CSV download URLs under `data.ontario.ca/dataset/<uuid>/resource/<uuid>/
  download/<file>_en_march_2026.csv` — all LOADED-OK (HTTP 200, sizes 6.9 KB–382 KB). CKAN
  `package_search` API calls — LOADED-OK. `ontario.ca/document/assistive-devices-program-
  health-care-professionals` — LOADED-OK, source for the vendor/authorizer distinction.
  `ontario.ca/page/assistive-devices-program-mobility-aids` — 404.
- **Contact:** see per-vendor table above; no single ADP-authorizer contact exists.
- **Currency evidence:** CKAN `metadata_modified` = 2026-03-25 on every one of the 13
  datasets.
- **Confidence:** high — first-party open-government data, directly downloaded and
  filtered, cross-checked against the ministry's own vendor/authorizer role description.
- **Modality + provenance:** sub-agent 1 (declared: model **sonnet**, general-purpose, ~20
  tool calls). Full report in the hunt record.
- **Already carried?** grep clean (no ADP vendor rows exist in `data/` currently).

---

### ODSP — Ottawa office
- **What it is:** the local ODSP Income Support office (application, ongoing casework).
- **Who runs it:** MCCSS directly (same building/switchboard as the SSAH/regional office
  above) — tier: provincial, delivered from a regional ministry office.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** 211 record, "Ottawa."
- **Disability hook:** quoted verbatim: "a substantial physical or mental impairment that
  is continuous or recurrent and is expected to last one year or more" (ODSP's own
  eligibility test, already carried at the program level).
- **Ages:** 18+.
- **Cost/value:** n/a — office, not a benefit amount.
- **How to apply:** call direct intake 613-234-1188, or Ontario Works's 3-1-1 (option 4) /
  613-580-2400, or apply via the provincial website.
- **URLs:** `https://211central.ca/record/68972585/` — LOADED-OK, most detailed and most
  recently updated record.
- **Contact:** 351 Preston St, 2nd Floor, Ottawa ON K1S 2T7. Office 613-234-1188, toll-free
  1-800-267-5111, IVR 1-800-808-2268, fax 613-783-5958, TTY 613-787-3959. Hours Mon–Fri
  8:30 a.m.–5:00 p.m.
- **Currency evidence:** 211 record last updated **2026-01-14**.
- **Confidence:** high.
- **⚠ Note on ODSP "Employment Supports" at the same address:** a separate 211 record
  (211north.ca/record/68972587/, last updated **2025-08-20** — a year stale relative to the
  Income Support record) still describes an "ODSP Employment Supports — Ottawa" service at
  the same 351 Preston St address. Per the brief's standing rule, MCCSS's own ODSP
  Employment Supports directives are now scoped "only for First Nations sites" — everyone
  else routes through Employment Ontario (see next candidate). **Do not treat this stale
  211 record as the current employment-support route** — it likely describes a channel that
  has since folded into Employment Ontario; flagging rather than deleting since I cannot
  independently confirm the record is dead versus merely stale.
- **Modality + provenance:** WebSearch + WebFetch on 211central.ca/211north.ca.
- **Already carried?** grep clean.

---

### Employment Ontario — Service System Manager for Ottawa + local disability-stream providers
*(Full detail from sub-agent 2 — declared model **sonnet**, general-purpose, ~23 tool
calls. Summarized here; full report with every URL tried is in the hunt record.)*

- **What it is:** the reformed employment-services system Ontario is rolling out
  region-by-region, replacing the old ODSP Employment Supports pathway (per the brief's
  standing rule) for everyone except First Nations sites.
- **Who runs it — SSM confirmed:** **WCG International Consultants Ltd.** holds the
  Employment Ontario Service System Manager (SSM) contract for the Ottawa catchment.
  Sourced from the government's own EOPG "Province-wide Rollout" table (dated **2024-09-10**
  — the newest dated government confirmation found) plus an independent Ottawa Business
  Journal report (2023-08-01: "PPRC's SSMs will be Serco in Kingston-Pembroke and WCG
  Consulting in Ottawa") plus WCG's own current site listing Ottawa as one of its live SSM
  catchments. No 2025/2026-dated re-confirmation was found, and no contradicting signal
  either — recorded as current with the dating gap flagged, not as fully closed.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** WCG's own site, quoted: "As the SSM for the Peel, York, Ottawa and Toronto
  catchment areas, we work closely with local Service Providers and community partners..."
- **Disability hook:** varies by provider — see table.
- **Ages:** 16+ generally (employment services).
- **Cost/value:** free to jobseekers.
- **How to apply — no single front door:** Ottawa runs a **multi-provider network**, not
  one intake point. `eoworks.ca` (the SSM's own directory) lists ~10+ independently
  operated Ottawa organizations, each with its own intake. For an ODSP recipient
  specifically, the described route is: ODSP caseworker → referral to the City of Ottawa's
  Employment Ontario program (370 Catherine St), OR direct outreach to a disability-focused
  provider.
- **Local Ottawa disability-stream providers (from eoworks.ca's own "Disability Jobseeker
  Support" tag, each independently cross-checked on its own site):**

  | organization | address | phone | disability hook (source's own words) |
  |---|---|---|---|
  | Acclaim Ability Management | 1600 Carling Ave, Suite 120, K1Z 1G3 | 613-274-3010 | WorkAbility™ "supporting individuals with disabilities or on ODSP" |
  | CVE Inc. | 1547 Merivale Rd, Suite 420, K2G 4V3 | 613-237-7368 | IES Program "designed to support individuals who identify as having a disability" |
  | LiveWorkPlay | 7 Bayview Station Rd, K1Y 3B5 | 613-705-5277 | serves "people with intellectual disabilities, autistic persons, and individuals with a dual diagnosis" |
  | March of Dimes Canada (Employment Services) | 117 Centrepointe Dr, Suite 250, K2G 5X3 | 613-596-3463 / 1-833-612-6632 | "matching people who have disabilities with employers" |
  | Performance Plus Rehabilitative Care (PPRC) | 150 Elgin St, 10th Fl, K2P 1L4 | 1-800-427-6214 / 613-748-3220 | "helps clients with disabilities establish a career goal and secure employment" |
  | City of Ottawa Employment & Social Services | 370 Catherine St, Suite 100, K1R 5T5 | 613-580-2424 x14372 | "available to persons with a physical or intellectual disability that presents a substantial barrier to employment"; ODSP caseworkers refer here |

  **⚠ Unresolved, do not ship:** a "Deaf Services" entry on eoworks.ca lists 251 Bank St,
  Suite 606 — that address matches the Canadian Association of the Deaf, not an obvious
  employment-service operator, and deafservices.ca (Canadian Hearing Services) resolves to
  a Toronto HQ with no confirmed Ottawa presence at that address. Flagged as unverifiable,
  not recorded as a candidate.
- **URLs:** full list of 19 URLs tried, with outcomes, in the hunt record. Key ones:
  `eopg.labour.gov.on.ca/en/programs/integrated-employment-services/questions-and-answers/
  province-wide-rollout/` (dated table), `eoworks.ca/about-us/service-providers/` (the
  provider directory), `wcgservices.com/our-programs/employment-ontario-service-system-
  manager/`.
- **Currency evidence:** EOPG table dated 2024-09-10; PPRC's own site carries a 2026
  copyright footer; ontario.ca's location page for the City of Ottawa site carries a
  "2012–26" footer.
- **Confidence:** high on WCG-as-SSM and on the six named providers; the "Deaf Services"
  row is explicitly NOT verified and NOT to be shipped.
- **Modality + provenance:** sub-agent 2, declared model sonnet.
- **Already carried?** grep clean.

---

### Ontario Health atHome — Champlain (Ottawa offices + intake)
- **What it is:** confirms and deepens Phase A's router finding (Ottawa = Champlain, no
  split) with the actual services a family gets after calling.
- **Who runs it:** Ontario Health atHome, Champlain region — tier: provincial, delivered
  locally via two Ottawa offices.
- **Which municipality/municipalities:** Ottawa (whole city, uniform per Phase A's 85-probe
  router sweep).
- **Catchment:** Champlain region (Ottawa, Cornwall, Hawkesbury, Pembroke, Renfrew).
- **Disability hook:** home and community care needs generally, not disability-exclusive.
- **Ages:** all ages.
- **Cost/value:** publicly funded home and community care.
- **How to apply — what a family gets, beyond Phase A's router confirmation:** call the
  intake number; a care coordinator determines eligibility/program fit. Named services on
  the region page: home care nursing and personal support workers, rapid response nursing,
  Telehomecare (remote monitoring), community nursing clinics, therapy and rehabilitation,
  wound care, medical equipment and supplies, palliative/end-of-life support, long-term
  care placement assistance, and **caregiver respite programs**.
- **URLs:** `https://ontariohealthathome.ca/region/champlain` — LOADED-OK (Phase A + this
  pass).
- **Contact:** Labelle St office, 4200 Labelle St, Suite 100, Ottawa K1J 1J8; Bells Corners
  office, 301 Moodie Dr, Suite 105, Ottawa K2H 9C4. Toll-free 1-800-538-0520, local
  613-745-5525 (to request home/community care services), Information & Referral
  1-833-515-1234.
- **Currency evidence:** Phase A's own-source JS-endpoint corroboration (page's XHR calls
  the same router).
- **Confidence:** high (inherited from Phase A, deepened here).
- **Modality + provenance:** Phase A + this pass's WebFetch.
- **Already carried?** grep clean.

---

### Developmental Services / MCCSS-funded agencies delivering in Ottawa
Three transfer-payment agencies confirmed delivering residential, respite, day and/or
community-participation supports in Ottawa (not an exhaustive enumeration of every funded
agency — DSO's own `funded-services` page has no dynamic Ottawa filter, just a header link
to "Service Coordination Support" and an unlabelled "For other community services" link;
these three were confirmed independently via cneo-nceo.ca and champlainhealthline.ca
records, all routed through DSO):

**Ottawa-Carleton Association for Persons with Developmental Disabilities (OCAPDD)**
- **What it is:** the largest single DS agency found — 26 sites across Ottawa and Cornwall
  (per the org's own site): 14 residences, 7 day programs, 5 community support programs in
  Ottawa; plus 7 residences and 1 day program in Cornwall.
- **Who runs it:** OCAPDD, transfer-payment agency.
- **Which municipality/municipalities:** Ottawa (City of) and Cornwall.
- **Catchment:** champlainhealthline record, quoted: "Ottawa (City of) and Cornwall."
- **Disability hook:** quoted verbatim: "Adults 18 years and over with a developmental
  disability."
- **Ages:** 18+ (Adult Residential Program; OCAPDD also names children's/family programs on
  its own site not independently verified here).
- **Cost/value:** publicly funded; Passport funding accepted for some services.
- **How to apply:** "Access to services are made by referrals by Developmental Services
  Ontario" — i.e. through DSOER above.
- **URLs:** `https://www.champlainhealthline.ca/displayservice.aspx?id=212272` —
  LOADED-OK. `https://www.ocapdd.on.ca/` — LOADED-OK but thin (no address/phone found on
  the page as fetched).
- **Contact:** 229 Colonnade Rd S, Ottawa ON K2E 7K3. Tel 613-569-8993.
- **Currency evidence:** healthline record last updated **2026-04-13**.
- **Confidence:** high.
- **Modality + provenance:** WebSearch → champlainhealthline.

**Tamir**
- **What it is:** Jewish-community-rooted DS agency; group homes, supported independent
  living, respite care and in-home support, children/youth services, day and vocational
  programs for adults.
- **Who runs it:** Tamir (charity), transfer-payment agency.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** cneo-nceo.ca record: "Ottawa."
- **Disability hook:** "Individuals with developmental disabilities."
- **Ages:** children/youth and adults (both streams named).
- **Cost/value:** publicly funded via MCCSS; "some fees may apply for individuals not fully
  funded."
- **How to apply:** "Apply through Developmental Services Ontario Eastern Region (DSOER)."
- **URLs:** `https://cneo-nceo.ca/record/70720622/` — LOADED-OK.
- **Contact:** 11 Nadolny Sachs Priv, Suite 218, Ottawa ON K2A 1R9. Tel 613-725-3519,
  info@tamir.ca. Exec Director Risa Plotnick (ext 103).
- **Currency evidence:** record last updated **2026-01-08**.
- **Confidence:** high.
- **Modality + provenance:** WebSearch → cneo-nceo.ca.

**L'Arche Ottawa**
- **What it is:** faith-rooted community-living model (not medical/social-service model) —
  group homes and a Supported Independent Living (SIL) stream; 24 Core Members + 3 in SIL
  per the org's own recent figures.
- **Who runs it:** L'Arche Ottawa, transfer-payment/community agency.
- **Which municipality/municipalities:** Ottawa.
- **Catchment:** champlainhealthline record: "Ottawa (City of)."
- **Disability hook:** "Adults 18 and older with developmental disabilities."
- **Ages:** 18+.
- **Cost/value:** publicly funded via DSO/MCCSS route.
- **How to apply:** "Call Developmental Services Ontario (DSO) at 613-748-5899 to apply"
  (this is the SAME number flagged as an unresolved discrepancy under the DSOER entry
  above — recorded consistently in both places).
- **URLs:** `https://www.champlainhealthline.ca/mobile/displayservice.aspx?id=212436` —
  LOADED-OK.
- **Contact:** 11 Rossland Ave, Ottawa ON K2G 2K2. Tel 613-228-7136.
- **⚠ Genuine French-Language-Services Act designation (not a mere referral notice) —**
  the healthline record itself states: "Designated Agency under the French Language
  Services Act" and lists "French reception, programs, publications, and website * French
  interpretation available upon request." This is the kind of legal-status confirmation the
  brief specifically asked to distinguish from a French referral page — here the
  DESIGNATION is stated by the source, not inferred.
- **Currency evidence:** record last updated **2025-09-24**.
- **Confidence:** high.
- **Modality + provenance:** WebSearch → champlainhealthline.

*(DSO itself is already covered above as the front door; not re-listed as a fourth agency.)*

---

### Children's services — CHEO Access Team (single door confirmed)
- **What it is:** confirms and deepens Phase A's CHEO CTC finding. CHEO's **Access Team**
  is the single entry point for the Infant Child Development Program (ICDP), the First
  Words Preschool Speech and Language Program, Coordinated Service Planning, and Children's
  Treatment Centre services (diagnostic assessment incl. autism/FASD, OT, PT, recreation
  therapy, speech therapy, social work, seating/mobility, respite) — this directly answers
  the brief's ask for "the coordinated-access door for children's rehab."
- **Who runs it:** CHEO (the Children's Treatment Centre function, legacy name Ottawa
  Children's Treatment Centre/OCTC, per Phase A).
- **Which municipality/municipalities:** Ottawa (main door); catchment is wider.
- **Catchment:** quoted from the page: "Ottawa, Lanark-Leeds-Grenville, Stormont-Dundas-
  Glengarry, Prescott-Russell, Renfrew County, and western Quebec."
- **Disability hook:** developmental/physical delay, autism, FASD assessment — children's
  rehab broadly.
- **Ages:** infancy through youth; specific ages vary by individual service within the
  bundle.
- **Cost/value:** publicly funded (hospital-delivered).
- **How to apply:** **self-referral is explicitly permitted** — "Families may call directly;
  physicians and community organizations (with family consent) may also refer." Referral
  channels: online form at mychart.kidshealthalliance.ca (preferred) or a paper form
  faxable to 613-738-4841.
- **URLs:** `https://www.cheo.on.ca/en/clinics-services-programs/access-team.aspx` —
  LOADED-OK.
- **Contact:** Tel 613-737-2757, toll-free 1-800-565-4839, fax 613-738-4841.
- **Currency evidence:** live CHEO clinical-programs page (no explicit date stamp captured
  in this pass — treat as medium-strength currency, high strength on content).
- **Confidence:** high.
- **Modality + provenance:** WebSearch + WebFetch, deepening Phase A's CTC finding.
- **Already carried?** grep clean (checked "cheo").

---

### Legal — Ottawa's three community legal clinics, ILSO, ARCH (centralized), Reach/ABLE2
Sourced almost entirely from a **first-party, dated PDF** — `connectingottawa.com`'s "Legal
Aid Ontario and Community Legal Clinics in Ottawa" infosheet, **updated November 2025**,
extracted locally with `pypdf` after WebFetch reported it as binary (per the brief's
big-gov-PDF tooling note — WebFetch wrote the real file to disk and the local extraction
worked cleanly).

**Community Legal Services Ottawa (CLSO)**
- ODSP appeals, overpayments, deductions, holds/suspensions, cancellations and denials —
  explicitly named, verbatim: "Social benefits and income maintenance: Ontario Works,
  ODSP... appeals, overpayments, deductions, holds or suspensions, cancellations, and
  denials." Also CPP-Disability, EI, WSIB, OAS appeals; housing law for tenants;
  immigration/refugee law. Services in French/English, interpretation for other languages.
- Eligibility (province-wide clinic rule, quoted from the infosheet): "People on Ontario
  Works or ODSP are automatically eligible for services"; others generally follow LAO's
  financial cut-offs; clinics "generally, only accept clients who live in or around
  Ottawa."
- Contact: three Ottawa locations — South 406-1355 Bank St; Downtown 422-1 Nicholas St;
  West 1299 Richmond Rd. Tel 613-733-0140.

**Clinique juridique francophone d'Ottawa (CJFO)**
- French-language clinic; ODSP, CPP-Disability, OAS/GIS, EI, elder law, tenant housing,
  immigration. **This is a francophone-service DESIGNATION by name/mandate, not merely a
  referral notice** — the clinic exists specifically to deliver in French, per the
  infosheet's own framing ("CJFO provides legal services in French").
- Contact: 290 Rue Dupuis. Tel 613-744-2892 ext. 2.

**University of Ottawa Community Legal Clinic (UOCLC)**
- Housing (tenant-side), family law, criminal/quasi-criminal (summary matters). Does NOT
  list ODSP among its practice areas per the infosheet — noted so it is not mis-routed.
  Services in French/English + interpretation. Tel 613-562-5600.

**Integrated Legal Services Office (ILSO)** — Legal Aid Ontario's own Ottawa office
- Represents on **ODSP appeals, if referred by a community legal clinic** (i.e. not a
  direct-intake door for ODSP — the community clinics triage first). Also family law,
  immigration/refugee, evictions (if clinic-referred).
- Contact: 1101-275 Slater St. Tel 613-569-7448.

**ARCH Disability Law Centre — administered centrally, NO Ottawa office**
- Recorded as a real absence: ARCH is headquartered at 55 University Ave, Toronto, and
  delivers its Summary Advice and Referral service as a **province-wide telephone line**,
  not a local office. There is no ARCH branch in Ottawa. A caregiver's actual local disability-
  legal route in Ottawa is one of the clinics above, or Reach Legal Services (next).
- Confidence: high (own-site confirmation, no Ottawa location found across multiple
  sources).

**Reach Legal Services (formerly Reach Canada) — now a program of ABLE2**
- **What it is:** the local disability-specific legal-referral route the brief asked ARCH's
  local route to surface — Reach Canada, an Ottawa-based disability legal-referral charity
  since 1981, **merged into ABLE2 on 2023-01-03**; "Reach Legal Services" is now ABLE2's
  program name.
- **Who runs it:** ABLE2 (Ottawa charity).
- **Catchment:** ABLE2's own page, quoted: "Ottawa and Champlain regions."
- **Disability hook:** quoted: "Individuals with disabilities, who are amongst the most
  economically vulnerable in our community" — serves people with any disability type
  (physical, mental health, developmental, learning, deaf/hard-of-hearing, chronic pain,
  etc., per the broader Reach Canada description found via search).
- **Cost/value:** "up to three hours of free, confidential, and personal legal services,"
  via a referral network of 200+ lawyers/mediators/paralegals.
- **How to apply:** online Legal Referral Form, or call; "accepts online and telephone
  referrals only" (no in-person intake).
- **URLs:** `https://www.able2.org/programs/reach-legal-services/` — LOADED-OK.
  `https://www.reach.ca/` — **TLS cert mismatch** (the domain's cert covers unrelated
  third-party sites — a live domain-ownership problem, not proof the org is defunct; the
  ABLE2 page is the correct current source).
- **Contact:** 1554 Carling Ave, PO Box M015, Ottawa ON K1Z 7M4. Tel 613-761-9522 ext. 452
  or 453; toll-free 1-866-222-2138. Email info@able2.org.
- **Currency evidence:** ABLE2's own current program page.
- **Confidence:** high on ABLE2/Reach identity and services; medium on the exact merger
  date (sourced from a WebSearch snippet describing Reach Canada's history, not
  independently loaded from a primary source — worth a Phase B check).
- **Already carried?** grep clean for CLSO, CJFO, UOCLC, ILSO, ARCH, Reach/ABLE2, all
  checked individually.

---

### Community Networks of Specialized Care — Eastern Region + adult dual-diagnosis pathway
- **What it is:** a coordination network (not a direct-service agency) for complex-needs
  and dual-diagnosis (developmental disability + mental health) support — complex support
  coordination, dual-diagnosis justice coordination (court supports), health-care
  coordination, and cross-provider case conferencing.
- **Who runs it:** operated locally by **Valor Solutions** (confirmed by two staff contacts
  sharing the same 613-249-8593 extension range and an Ottawa address) under the province-
  wide Community Networks of Specialized Care (CNSC) umbrella.
- **Which municipality/municipalities:** Ottawa, as the anchor city of the Eastern network.
- **Catchment:** community-networks.ca, quoted verbatim: "Hastings & Prince Edward, Lennox
  & Addington, Frontenac, Lanark, Leeds & Grenville, Renfrew, **Ottawa-Carleton**,
  Prescott-Russell and Stormont, Dundas & Glengarry."
- **Disability hook:** developmental disability + co-occurring mental health/complex needs
  (dual diagnosis).
- **Ages:** adult (referenced alongside DSO, which is adult-facing).
- **Cost/value:** no fee; a coordination/referral function.
- **How to apply — the dual-diagnosis pathway:** quoted verbatim: "All our services are
  provided based on a referral from Developmental Services Ontario (DSO)." Self-referral is
  possible only via contacting DSO first if the person meets eligibility criteria — i.e.
  CNSC is reached THROUGH DSOER, not directly.
- **URLs:** `http://www.community-networks.ca/about-us/eastern-network-of-specialized-
  care/` — LOADED-OK, catchment + service list, but **no Ottawa address/phone published on
  the page itself**. `http://www.community-networks.ca/contact/` — LOADED-OK but lists
  individual staff, not an office line.
- **Contact:** staff-level only — Patricia Lamarche, 613-249-8593 ext 4227,
  palamarche@valorsolutions.ca; a second staff record (found via search, not independently
  page-loaded) names Daniel Fukumoto, Clinical Supervisor, 613-249-8593 ext 4232,
  dfukumoto@valorsolutions.ca, office at 2450 Lancaster Rd, Unit 29, Ottawa. **No general
  public-facing office phone number was found** — the real front door for a family is DSO,
  per the referral-only model above.
- **Currency evidence:** community-networks.ca is the network's own live site; staff
  contact currency not independently dated.
- **Confidence:** medium — the coordination model and catchment are high-confidence
  (own-site, verbatim), but the specific Ottawa office contact rests on staff-level records
  found via search, not independently browser-loaded.
- **Modality + provenance:** WebSearch + WebFetch on community-networks.ca and
  champlainhealthline/cioc records.
- **Already carried?** grep clean.

---

### Respite registries — respiteservices.com ENDED 2025-04-01; NO clean single successor (verified absence)
- **What it is:** confirms Phase A's flag. respiteservices.com, which had served as
  Ottawa's central respite-matching registry, **ceased operating 2025-04-01** — the Geneva
  Centre (Toronto), which had hosted the platform, "made the difficult decision to end
  their role in this capacity."
- **Who runs it:** N/A — this is an absence entry. SCS (the DSOER administrator) is the
  agency now fielding the gap, per its own page.
- **Which municipality/municipalities:** Ottawa (city-wide registry that ended).
- **Verified absence — grain and method:** grain = "a single, centralized, publicly-listed
  respite-matching registry for Ottawa." Method = own-site read of the successor agency's
  (SCS) page, which states explicitly there is **no** direct replacement: "SCS is 'actively
  working on alternative solutions'" (as of the page's current text) and, instead of a
  registry, offers a list of six informal/private alternatives — Ottawa Respite Connection
  (a Facebook group for parents and workers), Spark Lifecare, Bartimaeus, unspecified
  "recreational respite services," Care.com's special-needs caregiver profiles, and
  Dynamite Respite and Community Services. None of these is a public registry playing
  respiteservices.com's former role; several (Care.com, a Facebook group) are private
  markets, not a program. **This is a real, sourced absence — not a fetch-only "not
  found."**
- **Disability hook:** the former registry served developmental-disability and complex-
  needs respite matching broadly.
- **URLs:** `https://scsonline.ca/services/respiteservices-com/` — LOADED-OK, the
  authoritative current statement. Spark Lifecare confirmed to exist at 4 Florence St,
  Ottawa K2P 0W7 via idealist.org (medium confidence, third-party directory only). Dynamite
  Respite And Community Services confirmed to exist as a named entity via search only — not
  independently loaded (low confidence, name/existence only).
- **Contact:** SCS's general line 613-748-1788 for "further information and supports in our
  community" — the closest thing to a current front door for Ottawa respite information.
- **Currency evidence:** the SCS page itself is the dated, first-party record of the
  closure and current (non-)replacement status.
- **Confidence:** high on the closure and the absence-of-a-clean-successor finding;
  low-medium on the individual named alternatives (not independently verified to the six-
  test bar — flagging them as leads for a future respite-specific modality/deep-dive, not
  as ship-ready candidates here).
- **Modality + provenance:** WebSearch + WebFetch on scsonline.ca, confirming and deepening
  Phase A's one-line flag.
- **Already carried?** grep clean.

---

## Summary count by confidence
- **High:** Passport (March of Dimes), DSO Eastern/SCS (identity/address), SSAH/MCCSS
  Eastern Regional Office, AccessOAP-is-centralized finding, ADP vendor data (all 13
  classes), ODSP office, Employment Ontario/WCG SSM + 6 named providers, OH atHome
  Champlain (deepened), OCAPDD, Tamir, L'Arche Ottawa, CHEO Access Team, CLSO/CJFO/UOCLC/
  ILSO/ARCH-absence, Reach Legal Services/ABLE2, respiteservices.com closure + absence of a
  successor.
- **Medium:** DSOER's 613-748-5899 direct line (single-source), SSAH's exact postal code,
  OAP sample core-clinical providers, CNSC Eastern's specific Ottawa office contact, Reach
  Canada's exact merger date, the six informal respite alternatives.
- **Low:** none carried at low confidence as a shippable candidate (low-confidence leads
  are flagged inline, not blocked into standalone candidates).
