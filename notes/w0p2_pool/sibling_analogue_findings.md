# Sibling-analogue wave pass — verification findings

Verifier pass over the 14 candidates handed off from `scripts/audit_sibling_analogues.py --k 4`
(snapshot at k=3 committed at `notes/w0p2_pool/sibling_analogue_diff_2026-08-20.txt`).

**All web loads in this document were performed 2026-08-20.** Channel is recorded per item:
`WebFetch` = markdown fetch; `browser` = Chrome MCP real browser load, page body read;
`search` = WebSearch/Google result listing (used only for *finding*, never as the sole evidence
for a verdict).

**Scope discipline.** Only the 14 assigned candidates are covered. No `data/` file, no
`scripts/` file, and no artifact was touched by this pass.

## Verdict summary

| # | area | concept | verdict |
|---|---|---|---|
| 1 | hamilton | recreation fee assistance | **MATCHER PROBLEM** — area carries it (`prog_hamilton_rap`) |
| 2 | hamilton | rent bank / housing stability | **MATCHER PROBLEM** — area carries it (`prog_hamilton_housing_emergency_fund`) |
| 3 | hamilton | vulnerable person registry | **SHAPE DIFFERENCE** — HPS delegates to MedicAlert Connect Protect (paid) |
| 4 | toronto | property tax relief for PWD | **MATCHER PROBLEM** — area carries it (`prog_toronto_property_tax_relief`) |
| 5 | toronto | snow clearing / windrow | **SHAPE DIFFERENCE + no disability hook** — not a row |
| 6 | toronto | vulnerable person registry | **REAL GAP** — Toronto Police Service VPR, verified in browser |
| 7 | peel | public / community dental | **REAL GAP** — Peel Public Health preventive dental + HSO, children ≤17 |
| 8 | peel | recreation fee assistance | **MATCHER PROBLEM** (Mississauga + Brampton) · **VERIFIED ABSENCE** (Caledon) |
| 9 | halton | property tax relief for PWD | **MATCHER PROBLEM** — area carries TWO (`prog_burlington_low_income_property_tax`, `prog_halton_property_tax_increase_deferral_pwd`) |
| 10 | york | accessible parking | **REAL GAP** — Richmond Hill + East Gwillimbury verified; Vaughan verified absence; 6 municipalities unresolved |
| 11 | york | hearing services | **REAL GAP** — Canadian Hearing Services Newmarket (York Region) service point |
| 12 | simcoe | snow clearing / windrow | **REAL GAP** (Wasaga Beach) · **VERIFIED ABSENCE** (Barrie) · rest unresolved |
| 13 | simcoe | rent bank / housing stability | **REAL GAP** — County of Simcoe Housing Retention Program |
| 14 | hamilton/toronto/peel/halton — see the matcher section | — | 5 rows the instrument should have seen |

Net: **5 real gaps** (one of which, York accessible parking, is partly unresolved by grain),
**2 shape differences**, **2 verified absences at named grain**, **5 matcher problems**.

---

# 1. hamilton · recreation fee assistance — MATCHER PROBLEM

**Hamilton already carries this concept.** `prog_hamilton_rap` — "Recreation Assistance Program"
(City of Hamilton Recreation): 50% off affiliated minor-sport league fees (capped $100
baseball/soccer/lacrosse, $150 aquatics/hockey/skating/ringette), 65% off year-round Camp Kidaca
up to 15 days, LIM-AT income test, children under 18. `last_verified_date 2026-08-20`. Hamilton
also carries `prog_hamilton_camp_kidaca_support`, the disability-specific companion.

The matcher missed it because `(recreation|rec).{0,30}(fee assist|subsid|bursary|financial assist)`
requires the literal token "fee assist"/"financial assist"; Hamilton names its programme
"Recreation **Assistance** Program". Verified by re-running the concept regex against the row name
— it does not match; with the proposed added alternative it does. See §Matcher.

**Disability hook check (for completeness, since the flag would otherwise route here):** RAP has
*no* disability hook — pure LIM income test, no ODSP auto-qualify published, and the row already
records that. Its disability relevance is carried by the sibling row `prog_hamilton_camp_kidaca_support`.
Nothing new to author.

# 2. hamilton · rent bank / housing stability — MATCHER PROBLEM

**Hamilton already carries this concept.** `prog_hamilton_housing_emergency_fund` — "Hamilton
Housing Emergency Fund", City of Hamilton Social Services with intake via Hamilton Housing Help
Centre. One-time payment for rent arrears, utility arrears, and last month's rent; accommodation
costs must be ≤ 95% of household income; maximum set by household size over a rolling 24-month
period; ODSP recipients are an explicitly named eligible stream. `last_verified_date 2026-08-20`.
`loc_hamilton_housing_help_centre` is the carried intake body.

Matcher miss: `emergency (rent|housing) (fund|assist)` requires the words in that order; Hamilton
names it "**Housing Emergency** Fund". Confirmed by regex re-run. See §Matcher.

**Disability hook:** present and already recorded on the row — ODSP is a named eligible stream, and
the ODSP/OW route has a different intake door (OW office) than the low-income/ODSP route (Housing
Help Centre). Nothing new to author.

# 3. hamilton · vulnerable person registry — SHAPE DIFFERENCE

**The service exists in Hamilton, but not as a police-run free registry.** Hamilton Police Service
publishes a "Vulnerable Persons Registry" that is a *delegation*, not a registry of its own.

Evidence (channel: **browser**, hamiltonpolice.on.ca is a JS accordion — the panel text is not in
the plain-text extraction and only appeared in the accessibility tree):

- https://hamiltonpolice.on.ca/prevention/protecting-yourself-and-your-property — the
  "Vulnerable Persons Registry" tab panel reads verbatim: *"Hamilton Police have partnered with
  MedicAlert Foundation Canada to better assist officers with thei[r]…"*, *"Hamilton Police
  dispatchers have access to the national database of registered subscribers. Resident[s]…"*,
  and *"Register at [MedicAlert Connect Protect]"* linking `http://notifications.medicalert.ca/`.
  Page footer: **"Date modified: 2020-11-19"**.
- The direct child URL `…/protecting-yourself-and-your-property/vulnerable-persons-registry`
  **soft-404s** — it returns HTTP 200 with the generic "Crime Prevention" index body. Flagged here
  because a status-code-only check would have recorded it as a live page.
- https://www.medicalert.ca/connect-protect (**browser**, real content page): Connect Protect is a
  partnership between MedicAlert and PSAPs/police/fire/paramedics giving responders 24/7 access to
  *MedicAlert subscriber* health information — conditions, medications, wandering history and risk
  factors, behavioural triggers and de-escalation techniques, physical description, emergency
  contacts.
- https://www.medicalert.ca/subscription-plans (**search** result text): *"When you initially
  subscribe to MedicAlert there is a one-time activation fee of…"*

**What the real shape is, and why it matters to a caregiver.** In Halton, Barrie, Mississauga,
Brampton, Peel Regional Police and York Regional Police the registry is a **free** government
service you fill in a form for. In Hamilton there is no such form: the only route HPS offers is a
**paid MedicAlert subscription** (one-time activation fee plus an ongoing plan). The information a
Hamilton family would put in a Halton-style registry only reaches Hamilton dispatchers if the family
is paying MedicAlert. That is a materially different answer, and the correct analogue row for
Hamilton is a MedicAlert-Connect-Protect row, not a police-registry row.

**Not authored here** (out of scope for this pass, and the currency is weak): the HPS page's last
modification is 2020-11-19 and MedicAlert's own Connect Protect page does not list Hamilton among
its named partner services. Before a row ships, someone should confirm with HPS that the
partnership is still live — see §Unresolved.

# 4. toronto · property tax relief for people with disabilities — MATCHER PROBLEM

**Toronto already carries this.** `prog_toronto_property_tax_relief` — "Property Tax, Water and
Solid Waste Relief Program" (City of Toronto Revenue Services). Cancellation or deferral of the
property-tax increase plus a water and solid-waste rebate; combined household income ≤ ~$62,000;
own and occupy 1+ year; disability gate met by ODSP, CPP-D, WSIB, EI sickness or comparable
disability insurance. `last_verified_date 2026-08-18`.

Matcher miss: `property tax (deferral|relief|rebate|credit|assistance)` needs the qualifier
immediately after "property tax". Toronto's name interposes ", Water and Solid Waste". Confirmed
by regex re-run. This is the single cleanest false flag in the whole diff — the row is not merely
present, it is one of Toronto's best-modelled rows. See §Matcher.

# 5. toronto · snow clearing / windrow assistance — SHAPE DIFFERENCE, and not row-eligible

**There is no disability-gated snow assistance programme in the City of Toronto.** The sibling
shape (Hamilton's Snow Clearing Subsidy, Brampton's Snow Removal Financial Assistance, Milton /
Oakville / Burlington windrow programmes) is a *targeted* benefit for people who cannot clear snow.
Toronto's answer is structural instead: the City clears the sidewalks itself.

Evidence (channel: **WebFetch**, both pages returned real bodies):

- https://www.toronto.ca/services-payments/streets-parking-transportation/road-maintenance/winter-maintenance/clearing-snow-and-ice-from-your-property/
  — *"The City of Toronto now clears approximately 98% of all sidewalks across the city as part of
  its winter maintenance program"*; for private property, *"If you or your neighbours need
  assistance, contact 211 Ontario for community supports."*
- https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001UtYzCAK
  (311 knowledge article, "Private Property Maintenance for Seniors or Disabled Persons") — no
  City-run programme; *"This expanded city-wide service means residents, including seniors and
  persons with disabilities, receive sidewalk snow-clearing directly through City operations"*, and
  private-property help is a 211 referral.
- Driveway windrow clearing does exist in Toronto but is **geographic, not disability-gated**:
  ~262,000 households in North York, Scarborough and Etobicoke, clearing a 3 m driveway opening on
  eligible collector/arterial roads when the windrow exceeds 25 cm (channel: **search**, City of
  Toronto winter-maintenance pages + CP24 2026-01-30). It has been repeatedly proposed for budget
  elimination (CBC 1.7086676; Global 10222150).

**Verdict and grain.** SHAPE DIFFERENCE at the grain "City of Toronto, single-tier": the service
exists, delivered universally by the roads/sidewalk operation rather than as an application-gated
benefit. Applying the **disability-relevance rule**: the windrow service has *no* disability gate,
no ODSP route, no disability stream, no exemption — it is pure geography. **It is routing
knowledge, not a row.** The honest caregiver answer for Toronto is "the City clears your sidewalk;
for your driveway or your walkway, 211", and that answer needs no new Layer 1 row.

# 6. toronto · vulnerable person registry — REAL GAP

**Toronto Police Service runs a Vulnerable Persons Registry and we do not carry it.**

Channel note: `www.tps.ca` returns **HTTP 403 to WebFetch**, and `r.jina.ai` also returned a 403 /
"enable JavaScript and cookies" challenge page. Both were disbelieved as bot-blocking rather than
absence, per the URL-freshness rule, and the page was loaded and read in a **real browser (Chrome
MCP)** — where it renders as a full content page.

### Six-test table

| test | result |
|---|---|
| independently verifiable entity | ✅ Toronto Police Service, a statutory police service. Corroborated by the Globe and Mail launch report (2019-12-04) and by the Toronto Ombudsman's 2024 investigation report (toronto.ca legdocs backgroundfile-249190.pdf). |
| every typed URL live, parent AND child | ✅ parent https://www.tps.ca/services/vulnerable-persons-registry/ loaded in browser, real body. ✅ child (online application) https://core.tps.ca/dors/startreport/100001500/101865500 loaded and redirected to a live LexisNexis-hosted intake form headed "Vulnerable Person Registry" with a working privacy gate. ⚠ paper form PDF https://www.tps.ca/files/download/1652719895/43120/ found in search results but **not loaded** — see §Unresolved. |
| documented catchment | ✅ City of Toronto (single-tier), the TPS jurisdiction; registration verification is done at "your local Police Division". |
| in-population service match | ✅ named conditions on the live intake form: *"Alheimer's Disease, Dementia, Parkinson, Autism Spectrum Disorder, Acquired Brain Injury etc."* — squarely V1 population, no age floor published. |
| verifiable contact | ✅ `VPR@tps.ca` (published on the registry page); TPS non-emergency 416-808-2222. |
| evidence of current operation | ✅ the online intake form is live and issues a session (session timer running), 2026-08-20. Copyright line "© 2026". |

### Field-ready facts

- **Name:** Vulnerable Persons Registry (Toronto Police Service). Short name: TPS VPR.
- **Administering body:** Toronto Police Service.
- **Plain-language summary:** You can give Toronto police, in advance and for free, the things an
  officer would need to know if they ever meet the person you care for in a crisis — what
  behaviours to expect, what de-escalates them, and who to call. Dispatchers and officers see it
  when they are sent to that person. Two things Toronto does differently from every neighbouring
  registry, and both will catch you out: **you cannot finish the registration online** — after you
  submit, TPS emails you to come **in person to your local police Division** with government photo
  ID and proof you have guardianship, and the record is not on the registry until you do; and the
  entry is **deleted after two years** if it is not updated.
- **Gates:** no diagnosis requirement and no income test. Verbatim from the live form: *"Not all
  persons living with these conditions need be registered - only if the individual, their family
  member or their support person believes that their condition affects their cognitive ability,
  their behaviour could be perceived as violent, they may pose a danger to themselves or others or
  are likely to be reported missing."* Who may submit, verbatim from the page: *"The information
  will only be accepted if it is entered by the vulnerable person named in the record, their parent
  or guardian or a person with power of attorney or similar authority over the individual."*
- **Money:** free.
- **Deadlines / renewal:** *"Entries on the Vulnerable Person Registry are set to expire 2 years
  after a person has been entered onto the system."* TPS says it *will attempt* to contact you when
  an entry is about to expire; the live form's own privacy text is blunter — *"If no update to the
  record has been submitted within two years the record will be deleted from the system."*
- **The actual door:** online application https://core.tps.ca/dors/startreport/100001500/101865500
  (reached from the "Submit to Registry" button). Paper alternative: "Vulnerable Persons Registry
  Occurrence Form" PDF, taken to a Division in person.
- **Operational facts a caregiver would be hurt not to know:**
  1. **The in-person step is mandatory and is where registrations die.** Submitting online is step
     one of three; the record only lands after a Division visit with photo ID plus a birth
     certificate / power of attorney.
  2. **You cannot edit online.** Verbatim: *"If you wish to change the information or want to
     remove the entry from the registry, please visit the police station to file a supplemental
     report."* Same failure mode already documented on `prog_mississauga_vulnerable_person_registry`.
  3. **Data sharing is wider than the family may expect** — verbatim from the form's privacy
     policy: the information *"may be accessible to other police agencies upon request"*, may be
     shared with *"Toronto Fire Services, Toronto Paramedic Services or other police
     organizations"*, and *"may also be shared with organizations such as media and public transit
     organizations in cases where a Vulnerable Person has been reported missing."*
  4. **Uptake is documented as very low.** Toronto's Ombudsman investigated in 2024 and found the
     registry had *"failed to do its job"*, with only ~305 people registered four years after
     launch, because TPS did not promote it and no one owned it (CBC 1.7314809; the Ombudsman
     report is on toronto.ca). This does not make the registry unreal — it is live and accepting
     applications today — but a caregiver should not assume front-line awareness of it, and should
     be prepared to name it when speaking to officers.
- **Sibling contrast worth carrying:** Halton (`prog_hrps_vulnerable_person_registry`) and Barrie
  (`prog_barrie_vulnerable_person_registry`) are online-only, free, annual renewal, no in-person
  step. Toronto is free but demands a Division visit and runs on a **two-year**, not annual, cycle.

# 7. peel · public / community dental — REAL GAP

**Peel Public Health runs its own free clinical dental service for children and we carry no row for
it.** The direct sibling is `prog_york_public_health_dental_clinics` (children 0–17). Peel's
adult-facing dental rows we do carry are only the OW emergency streams; the public-health
children's service is missing entirely.

Channel: **browser**, three peelregion.ca pages loaded with real bodies (one candidate child URL
returned a genuine, honest "Page or file not found" — recorded below rather than hidden).

### Six-test table

| test | result |
|---|---|
| independently verifiable entity | ✅ Peel Public Health (Peel Region Health Services Department). Independently listed by 211 Central (record 69806615) and centralwesthealthline (id 176096). |
| every typed URL live, parent AND child | ✅ parent https://peelregion.ca/children-parenting/childrens-dental-health · ✅ child https://peelregion.ca/children-parenting/childrens-dental-health/preventive-dental-services · ✅ child https://peelregion.ca/children-parenting/childrens-dental-health/healthy-smiles-ontario-parent-notification-form (note: the older `/children-parenting/dental/healthy-smiles/` path **redirects** to this one — record the destination, not the old path). ⚠ `…/dental-screening-clinics` **404s** — do not type that URL. |
| documented catchment | ✅ "They live in Peel" — Mississauga, Brampton, Caledon. |
| in-population service match | ✅ children and youth 17 and younger; V1 population. (The 65+ OSDCP stream is out of V1 scope and is deliberately not modelled here.) |
| verifiable contact | ✅ Peel Public Health 905-799-7700, toll-free 1-888-919-7800; two named clinic addresses. |
| evidence of current operation | ✅ live service pages with current process detail (20-business-day return window, prepaid envelope, CDCP interaction). |

### Field-ready facts

- **Name:** Peel Public Health preventive dental services for children (and the Healthy Smiles
  Ontario enrolment door Peel operates alongside it).
- **Administering body:** Peel Region — Peel Public Health (Health Services Department).
- **Plain-language summary:** If the child you care for is 17 or under, lives in Peel, and the
  dentist is simply out of reach financially, Peel Public Health's own dental staff will clean their
  teeth, seal the molars and apply fluoride, free — you do not need to be on any programme first,
  and there is no diagnosis test. Separately, Peel is the place that enrols your child in Healthy
  Smiles Ontario, the provincial card that pays a regular dentist for fillings and emergencies.
- **Gates, verbatim:** *"Children may qualify for preventive dental services if: They live in Peel.
  They are 17 years and younger. The cost of going to the dentist is too expensive for the
  family."* No income document threshold is published — it is a stated-affordability screen.
  For Healthy Smiles Ontario: *"a government funded dental program that provides free dental
  services for eligible children 17 years and younger."*
- **What you get:** *"Dental cleaning · Pit and fissure sealants · Professionally applied topical
  fluoride"*, plus oral-health education. Delivered by Peel Public Health dental staff, *"free of
  charge"*.
- **Clinic locations (verbatim from the page):** Brampton East Dental Clinic, 10 Peel Centre Drive,
  Suite A, Suite 101, Brampton ON L6T 4B9 · Fairview clinic, Parkways West Plaza, 325 Central
  Parkway W., Unit 21, Mississauga.
- **The actual door:** call 905-799-7700 / 1-888-919-7800; page
  https://peelregion.ca/children-parenting/childrens-dental-health/preventive-dental-services
- **Operational facts a caregiver would be hurt not to know:**
  1. **The Emergency and Essential Services stream of Healthy Smiles is rationed, and the page says
     so plainly:** *"Children enrolled in this stream are covered for 6 months"* and *"Each child
     can enroll up to a maximum of 3 times in their lifetime."* Three uses, ever.
  2. **There is a hard 20-business-day clock** on returning the Parent Notification Form after a
     school screening flags urgent need.
  3. **Having insurance or the Canadian Dental Care Plan does not disqualify you** — verbatim:
     *"Households with dental insurance or the Canadian Dental Care Plan can still enroll in Healthy
     Smiles Ontario."* This is the opposite of what most families assume and is the single most
     useful sentence on the page.
  4. **Nothing is retroactive:** *"Dental services received before approval will not be
     reimbursed."*
  5. **Not every dentist takes the card** — *"Ask your dentist if they accept Healthy Smiles
     Ontario"*; Peel Public Health will help find one by phone.
- **Disability-relevance:** this is an income/affordability-gated service with **no disability
  gate**. It clears the disability-relevance bar the same way `prog_hamilton_adult_dental_clinic`
  and `prog_toronto_public_health_dental` already do in the carried set — dental is a named,
  chronically unmet need for the V1 population, ODSP dental coverage for dependants is thin, and
  the sibling rows are carried on exactly this reasoning. If the coordinator wants strict parity,
  note that Peel *does* carry `prog_peel_disability_additional_benefits`, and the interaction
  between that and this belongs on the row.

# 8. peel · recreation fee assistance — MATCHER PROBLEM (Mississauga, Brampton) + VERIFIED ABSENCE (Caledon)

**Two of Peel's three municipalities already carry this.**

- `prog_mississauga_activeassist` — ActiveAssist (City of Mississauga): $275 credit per eligible
  family member per year, LICO-tested, reapply annually, apply at
  https://forms.mississauga.ca/activeassist. `last_verified 2026-08-20`.
- `prog_brampton_activeassist` — ActiveAssist (City of Brampton): $275 credit per member,
  **two-year** enrolment, LICO-tested. Its row already records the disability hook: *Brampton
  accepts an ODSP drug benefit card as sole proof of income*, which removes the
  Notice-of-Assessment barrier. `last_verified 2026-08-20`.

The matcher missed both because the programme is branded "ActiveAssist" and none of the four
`recreation_fee_assistance` patterns match that string. Confirmed by regex re-run. See §Matcher.
Peel also carries `prog_brampton_accessibility_support_discount` and
`prog_caledon_support_inclusion`, the disability-specific recreation rows.

**Caledon — VERIFIED ABSENCE at the grain "Town of Caledon municipal recreation fee subsidy".**
Channel: **WebFetch**, real body. https://www.caledon.ca/en/living-here/recreation-programs.aspx
states verbatim: *"We partner with various community organizations, including the Region of Peel,
Brampton Caledon Community Living (BCCL), and Caledon Community Services (CCS), to offer subsidized
rates for programs and memberships"*, and directs residents to contact those organisations
directly. The Town operates **no fee-subsidy programme of its own**; the recreation-cost answer for
a Caledon family is a referral to BCCL (`loc_bccl…` rows already carried), CCS, or Peel's child-care
subsidy. Source and date: caledon.ca recreation-programs page, loaded 2026-08-20. Nothing to author.

# 9. halton · property tax relief for people with disabilities — MATCHER PROBLEM

**Halton carries not one but two rows for this concept, and they are among the better-modelled
rows in the area:**

- `prog_burlington_low_income_property_tax` — "Low-Income Property Tax **Reduction** for Persons
  with Disabilities (City of Burlington)": $575 reduction, gate is ODSP **income support monthly
  payments only** — Burlington states explicitly that CPP-D or the DTC alone do not qualify.
  Apply by December 31 with the T5007. `last_verified 2026-08-17`.
- `prog_halton_property_tax_increase_deferral_pwd` — "Halton Property Tax **Increase** Deferral
  (Low-Income Persons with Disabilities)": interest-free deferral of the year-over-year increase,
  gate is ODSP **or** CPP-D **or** private disability insurance **or** DTC eligibility, combined
  family income ≤ $69,500, apply within 45 days of the final tax bill through the lower-tier tax
  office. `last_verified 2026-06-23`.

Two matcher misses, both from the same defect: `property tax (deferral|relief|rebate|credit|assistance)`
requires the qualifier adjacent to "property tax", and (a) Burlington's uses "**Reduction**", which
is not in the alternation at all, and (b) Halton's interposes the word "Increase". Confirmed by
regex re-run. See §Matcher.

This is the highest-cost false flag in the set: the two rows encode a genuinely dangerous divergence
(the two Halton instruments have **different disability gates** — Burlington ODSP-only, Region
accepts CPP-D/DTC), and a diff that reports "Halton has no property tax relief" invites an agent to
author a third, worse row over the top of them.

# 10. york · accessible parking — REAL GAP (partial by grain)

**At least two of York's nine municipalities publish a municipal accessible-parking privilege on
their own surface, and York carries no accessible-parking row of any kind.** The sibling shapes are
`prog_toronto_accessible_parking`, `prog_hamilton_accessible_parking_permit` +
`prog_hamilton_mto_parking_exemptions`, `prog_burlington_accessible_parking_free`,
`prog_mississauga_city_accessible_parking_permit`, and four Simcoe rows.

York's is a nine-municipality patchwork, so the correct row shape is a **roll-up like the carried
`prog_york_windrow_snow_clearing`**, not a single-municipality row. That row cannot be written
honestly until all nine are read. Here is what was actually verified.

**Grain by municipality (all channel: browser, own-surface pages):**

| municipality | finding | evidence |
|---|---|---|
| **Richmond Hill** | ✅ **exemption exists, published verbatim** | https://www.richmondhill.ca/en/learn-more/Find-or-Learn-About-Parking.aspx |
| **East Gwillimbury** | ✅ **exemption exists** (town-wide, inside a one-year pilot from 2026-05-01) | https://www.eastgwillimbury.ca/en/government/parking-and-idling-control.aspx |
| **Vaughan** | ❌ **verified absence** — no free parking, no exemption, no municipal permit, no designated on-street space | https://www.vaughan.ca/news/everything-you-need-know-about-accessible-parking (dated Aug. 9, 2024) |
| Markham | ⚠ unresolved — the City's plain-language parking page describes $1/hr Pay & Display and overnight bans and says nothing about an accessible exemption; By-law 2005-188 defines the permit but was not read | https://www.markham.ca/about-city-markham/city-hall/bylaw/parking |
| Newmarket, Aurora, Georgina, King, Whitchurch-Stouffville | ⚠ unresolved — see §Unresolved | — |

### Six-test table (for the two confirmed municipalities)

| test | Richmond Hill | East Gwillimbury |
|---|---|---|
| independently verifiable entity | ✅ City of Richmond Hill, lower-tier municipality | ✅ Town of East Gwillimbury |
| typed URL live, parent AND child | ✅ parent page loaded in browser, full body; contact block present | ✅ parent page loaded in browser, full body; links out to permit application pages |
| documented catchment | ✅ "in the City of Richmond Hill" | ✅ "Town-wide" (explicitly listed under "The following strategies will be piloted Town-wide") |
| in-population service match | ✅ gated only on a valid Ontario Accessible Parking Permit — no age floor | ✅ same |
| verifiable contact | ✅ Parking Control, 1200 Elgin Mills Road East, T. 905-771-8860 | ✅ 905-478-4282, 19000 Leslie Street, Sharon ON L0G 1V0 |
| evidence of current operation | ✅ current fee schedule and by-law table on the page | ⚠ **live but time-boxed** — it is a one-year pilot that began 2026-05-01 and has no published permanent status |

### Field-ready facts

**Richmond Hill — accessible parking privileges.** Administering body: City of Richmond Hill
(Parking Control). Gate: hold a valid Ontario Accessible Parking Permit — *"A permit holder or
driver (operating a vehicle for the purpose of transporting an accessible permit holder) who
displays a valid accessible parking permit is entitled to park in the City of Richmond Hill:"*

- *"In an accessible parking spot"*
- *"In a 'No Parking' zone (except between the hours of 3 a.m. - 6 a.m.)"*
- *"In any three-hour parking limit spaces"*

**And the exclusions, which are the part that gets people ticketed** — verbatim: *"Persons with a
valid accessible parking permit are not exempted from: Paying for parking at Lake Wilcox Park pay
parking machines · Parking in a 'No Stopping' zone · Parking on the street during a declared winter
event · Parking on the street during the hours of 3 a.m. - 6 a.m. · Interfering with winter
operation, fire route, fire hydrant too close to intersections, park on boulevard, obstructing
sidewalk and any other parking violations."* Money: no fee for the privilege; the provincial permit
itself is free from ServiceOntario. Fine for misuse of an accessible space in Richmond Hill: $350.
Contact: 905-771-8860.

**East Gwillimbury — Accessible Parking Exemption (town-wide).** Administering body: Town of East
Gwillimbury, By-law Enforcement Services. Verbatim: *"Residents or visitors with a valid Accessible
Parking Permit may park in some no-parking areas. Before you park, please ensure: Your vehicle does
not obstruct traffic · You do not block intersections, fire hydrants or park in fire routes · Your
vehicle is parked facing the correct direction · You do not leave your parked vehicle on the road
between 2 and 6 a.m., unless you have an on-street overnight parking permit · Your Accessible
Parking Permit is visible."* Money: free. **The fact a caregiver would be hurt not to know: this is
a one-year PILOT that started May 1, 2026** — the Town says it will "review how the program is
working" and may change it before recommending anything permanent to Council. Anyone relying on it
should re-check before the pilot year ends. Note also that the accessible exemption does **not**
cover the 2–6 a.m. ban; for overnight you still need East Gwillimbury's separate on-street overnight
permit (15 free per plate per year, then $14/day). Contact 905-478-4282.

**Vaughan — verified absence, named grain.** "No municipal accessible-parking benefit in the City of
Vaughan." The City's own accessibility explainer covers only where you may park (in accessible
spaces), permit misuse penalties (up to $5,000, permit seized), display rules, and directs permit
applications to ServiceOntario. It publishes no free-parking privilege, no time-limit exemption, and
no designated-space-near-your-home programme. Source: vaughan.ca "Everything you need to know about
accessible parking", dated Aug. 9, 2024, loaded 2026-08-20 in browser.

# 10b. york · accessible parking — GRAIN CLOSED (2026-08-20)

All nine of York's lower-tier municipalities have now been read. **Three grant a municipal
accessible-parking privilege; six grant none.** The six unresolved towns from §10 (Markham,
Newmarket, Aurora, Georgina, King, Whitchurch-Stouffville) were closed in this pass, five of them
by reading the town's own parking by-law end to end rather than by failing to find a webpage.
This closes Unresolved item 3.

**The load-bearing method note:** in five of the six towns the *webpage* says nothing about an
accessible privilege, and in five of the six the *by-law* affirmatively shows there is none — the
"Disabled Parking" part of each by-law is purely restrictive (designate spaces, display the permit,
don't obstruct, don't overcharge). That is a positive finding, not a failed search. Aurora is the
one town where the by-law says more than the website does, which is exactly why the by-law had to
be read: Aurora's website publishes no privilege at all, and its Schedule VI designates five
on-street accessible spaces with no time limit.

### The nine verdicts

| municipality | verdict | the privilege in one line | source URL | channel that worked |
|---|---|---|---|---|
| **Richmond Hill** | ✅ **EXISTS** | Permit holder may park in any three-hour-limit space and in a "No Parking" zone anywhere in the city (not 3–6 a.m., not "No Stopping", not during a declared winter event, not free at Lake Wilcox pay machines) | https://www.richmondhill.ca/en/learn-more/Find-or-Learn-About-Parking.aspx | browser (§10) |
| **East Gwillimbury** | ✅ **EXISTS — time-boxed** | Permit holder "may park in some no-parking areas" town-wide; introduced as a one-year pilot beginning 2026-05-01, with no published permanent status as at 2026-08-20 | https://www.eastgwillimbury.ca/en/government/parking-and-idling-control.aspx | browser (§10) |
| **Aurora** | ✅ **EXISTS — narrow, five spaces** | By-law Schedule VI designates five on-street accessible spaces (Mosley St ×3, Victoria St, Wells St) at "No Maximum" duration, permitted "Anytime"; no free parking, no town-wide time-limit or winter-ban exemption | https://records.aurora.ca/WebLink/edoc/15461/By-law%20-%20Parking%20Control%20By%20law%20-%2020040928%20-%20457404T.pdf?dbid=0&repo=Public (linked as current from https://www.aurora.ca/your-government/by-laws/frequently-requested-bylaws/) | curl → PDF text; town pages browser-verified |
| **Vaughan** | ❌ **VERIFIED ABSENCE** | No free parking, no exemption, no municipal permit, no designated on-street space | https://www.vaughan.ca/news/everything-you-need-know-about-accessible-parking | browser only — vaughan.ca 403s every fetch lane (§10) |
| **Markham** | ❌ **VERIFIED ABSENCE** | By-law 2005-188 §11 is restrictive only, and §11(3) explicitly contemplates a *fee* for accessible spaces ("not… in excess of that fee charged to other members of the general public"). Overnight exemptions exist but only for driveway repairs and out-of-town guests | https://www.markham.ca/sites/default/files/2005-188-Consolidated%20-%20Updated%20Dec%204,%202024.pdf · https://www.markham.ca/about-city-markham/city-hall/bylaw/parking · https://www.markham.ca/permits-licences-taxes/parking/overnight-parking-request | curl (by-law PDF, 121 pp.) + browser (three city pages) |
| **Newmarket** | ❌ **VERIFIED ABSENCE** | By-law 2019-63 §14 is restrictive only; §4 exemptions are emergency/Town/transit/school-bus vehicles, and the paid overnight exemption programme has no accessible route. (All Newmarket municipal lots are free to everyone, so "free parking" does not arise) | https://www.newmarket.ca/media/file/parking-by-law-2019-63-consolidation · https://www.newmarket.ca/roads-transportation/parking | curl (by-law PDF) + browser (parking page) |
| **Georgina** | ❌ **VERIFIED ABSENCE** | By-law 2023-0087 recites the Municipal Act *power* to exempt permit holders but never exercises it; the operative text is restrictive only, and the 3-hour limit and the Nov 15–Apr 15 2 a.m.–7 a.m. ban are published with no accessible carve-out | https://www.georgina.ca/sites/default/files/2024-07/bylaw-2023-0087-tr-1-to-regulate-traffic-and-to-govern-and-control-the-parking-of-vehicles-in-the.pdf · https://www.georgina.ca/living-here/parking | curl (by-law PDF + `/living-here/parking` HTTP 200 body); browser confirmed `/living-here/parking/parking-regulations` is **Access denied** in the browser too, i.e. an unpublished page, not a fetcher block |
| **King** | ❌ **VERIFIED ABSENCE** | By-law 2005-36 Part 31 is restrictive only, **and Schedule "A" Part 9 "Disabled Persons Parking – Designated Areas" is an empty table** — the Township has designated no on-street accessible space at all | https://www.king.ca/sites/default/files/uploads/bylaws/2005-36%20-%20Parking%20By-law%20(Office%20Consolidation).pdf · https://www.king.ca/parkingFAQ | curl (by-law PDF) + browser (FAQ + by-law page) |
| **Whitchurch-Stouffville** | ❌ **VERIFIED ABSENCE** | By-law 2008-114-PR §20 is restrictive only; §20(c) is the standard "no fee… in excess of that fee charged to other members of the general public", **not** free parking. Winter ban §17(a) exempts two named streets, no permit class | https://whitchurch.civicweb.net/document/109578/ · https://www.townofws.ca/live/roads-parking-and-traffic/parking/parking-permits/ | curl (by-law PDF + town pages); browser loaded the parking pages (the town site's `<article>` element carries only a banner — read the full body, not the article node) |

**A trap this pass nearly fell into.** Search-result snippets for both Whitchurch-Stouffville and
Markham surface the by-law phrase *"No fee shall be charged for the use of a designated accessible
parking space"* with the qualifier **"in excess of that fee charged to other members of the general
public"** cut off. Read whole, the clause is an anti-gouging rule that *presumes* the permit holder
pays the normal fee. Quoting the truncated half would have produced two false EXISTS verdicts.

**A real but off-grain accommodation worth carrying somewhere else.** Georgina's resident
waterfront parking passes are normally plate-locked and non-transferable, but: *"Residents in
possession of an Accessible Parking Permit can use it in multiple vehicles (displayed along with
your resident parking pass) in order to accommodate accessible needs."*
(https://www.georgina.ca/living-here/parking/resident-parking-passes). That is a genuine
disability-tied accommodation — it is just not one of the four privileges this grain asks about, so
Georgina still verdicts as an absence for the grain.

### Six-test table — the three EXISTS municipalities

| test | Richmond Hill | East Gwillimbury | Aurora |
|---|---|---|---|
| independently verifiable entity | ✅ City of Richmond Hill (Parking Control) | ✅ Town of East Gwillimbury (By-law Enforcement Services) | ✅ Town of Aurora (By-law Services) |
| typed URL live, parent AND child | ✅ parent page, full body, browser | ✅ parent page, full body, browser; links out to permit pages | ✅ by-law PDF loaded and read in full (100 pp.); parent `aurora.ca/town-services/parking/` and the by-law index page both browser-loaded |
| documented catchment | ✅ "in the City of Richmond Hill" | ✅ "Town-wide" | ⚠ **five named on-street locations only** — Mosley St (3 segments), Victoria St, Wells St, all in the Town Park / downtown block. Not town-wide |
| in-population service match | ✅ gated only on a valid Ontario Accessible Parking Permit — no age floor | ✅ same | ✅ same |
| verifiable contact | ✅ Parking Control, 1200 Elgin Mills Rd E, 905-771-8860 | ✅ 905-478-4282, 19000 Leslie St, Sharon ON L0G 1V0 | ✅ By-law Services, 100 John West Way, Aurora ON L4G 6J1, 905-727-1375 |
| evidence of current operation | ✅ current fee schedule and by-law table on the page | ⚠ **live but time-boxed** — introduced as a one-year pilot beginning 2026-05-01, with no published permanent status as at 2026-08-20 | ⚠ **published as current, consolidation date not verifiable** — the Town's own "Frequently Requested Bylaws" page links this document as "Parking – By-law No. 4574-04.T, as amended", but the PDF itself carries no consolidation date and every internal reference is to the 2004 by-law; later amendments (e.g. 6667-25) are published as separate documents |

### Field-ready spec — ONE roll-up row

Shape follows the carried `prog_york_windrow_snow_clearing`: one row that is the index across the
nine, carrying the differences rather than flattening them. Unlike the windrow set there are **no
per-town child rows** to point at, so this row has to be self-sufficient.

- **`program_id`** — `prog_york_accessible_parking` (coordinator's call)
- **`name`** — `Which York town gives an accessible parking permit extra privileges on the street, and which does not`
- **`short_name`** — `York accessible parking — which town does what`
- **`plain_language_summary`** (1,172 characters):

> Three of York's nine towns give a person with an Ontario accessible parking permit something extra on the street, and six give nothing beyond the marked accessible space that any permit holder can already use. Richmond Hill is the broadest: a valid permit lets you park in any three-hour-limit space and in a "No Parking" zone anywhere in the city — but not in a "No Stopping" zone, not on the street between 3 and 6 a.m., not during a declared winter event, and not free at the Lake Wilcox Park pay machines. East Gwillimbury lets a permit holder park in some no-parking areas across the whole town; the Town introduced this as a one-year pilot beginning May 1, 2026, so call 905-478-4282 and confirm it is still in place before you rely on it. Aurora's is only five marked on-street spaces downtown, on Mosley, Victoria and Wells streets, where a permit holder may stay with no time limit. In Markham, Newmarket, Vaughan, Georgina, King and Whitchurch-Stouffville there is no municipal privilege at all — the time limits, the overnight bans and the winter bans apply to a permit holder exactly as to everyone else. Nowhere in York does the permit make paid parking free.

- **`jurisdiction`** — `local_on`
- **`serves_municipalities`** — `Richmond Hill|East Gwillimbury|Aurora`
  (only the three where the privilege EXISTS; the six absences live in the summary and the notes,
  where they answer the caregiver's real question, which is "does this work in my town?")
- **`administering_tier`** — `city`
- **`administering_body`** — `Each lower-tier municipality separately (there is no York Region accessible-parking programme)`
- **`program_type`** — `discount_access` · **`acquisition_model`** — `universal_entitlement`
- **`is_means_tested`** — `false` · **`age_min` / `age_max`** — blank
- **`diagnosis_gate_notes`**:

> The gate is not a diagnosis and not an age — it is holding a valid Ontario Accessible Parking Permit, which is issued by the Ministry of Transportation through ServiceOntario on a physician's, nurse practitioner's, occupational therapist's, physiotherapist's or chiropractor's certification. No York municipality issues its own permit, and none of the three privileges asks for anything beyond the provincial permit — no residency test, no application, no registration with the town. ⚠ The permit is the gate for the PRIVILEGE, and the privilege stops at the town line: the same permit that exempts a driver from a three-hour limit in Richmond Hill exempts them from nothing in Markham, Newmarket, Vaughan, Georgina, King or Whitchurch-Stouffville. ⚠ Aurora's is a place, not a rule — five marked spaces downtown, so it does not help a family anywhere else in Aurora.

- **`typical_annual_value_low` / `_high`** — `0` / blank
- **`typical_annual_value_notes`**:

> No town charges for the privilege and the provincial permit itself is free from ServiceOntario, so the dollar value is entirely in fines not paid and in trips that become possible — nowhere in York is paid parking waived for permit holders. The downside risk is large and worth naming: misuse or a missing permit draws $350 in Richmond Hill, a $425 administrative penalty in Aurora, $300 in Georgina, and up to $5,000 in Markham and Vaughan under the Highway Traffic Act, with the permit seized.

- **URLs** —
  - `overview_url`: https://www.richmondhill.ca/en/learn-more/Find-or-Learn-About-Parking.aspx
  - `alt_action_urls`: https://www.eastgwillimbury.ca/en/government/parking-and-idling-control.aspx | https://www.aurora.ca/town-services/parking/ | https://www.vaughan.ca/news/everything-you-need-know-about-accessible-parking | https://www.markham.ca/about-city-markham/city-hall/bylaw/parking | https://www.newmarket.ca/roads-transportation/parking | https://www.georgina.ca/living-here/parking | https://www.king.ca/parkingFAQ | https://www.townofws.ca/live/roads-parking-and-traffic/parking/
  - `legislation_reference`: Richmond Hill parking by-law · East Gwillimbury parking pilot · Aurora By-law 4574-04.T Sch. VI · Markham By-law 2005-188 §11 · Newmarket By-law 2019-63 §14 · Georgina By-law 2023-0087 §5.7 · King By-law 2005-36 Part 31 + Sch. A Part 9 · Whitchurch-Stouffville By-law 2008-114-PR §20
- **`last_verified_date`** — `2026-08-20` · **`confidence`** — `high` for the six absences and for Richmond Hill; `medium` for Aurora's currency (see unresolved 2 below)
- **`notes`** — must carry: (a) the six named absences, because "no row" and "no programme" read the
  same to a model and only one of them is an answer; (b) the tense-safe East Gwillimbury sentence
  above, which reads true whether the pilot ends, continues or is made permanent; (c) the
  anti-gouging trap — the by-law phrase "no fee shall be charged… in excess of that fee charged to
  other members of the general public" appears in Markham, King and Whitchurch-Stouffville and is
  **not** free parking; (d) `vaughan.ca` is browser-lane-only (403 to every fetch lane), and
  `georgina.ca/living-here/parking/parking-regulations` returns **Access denied** in a real browser
  too — an unpublished page, not a bot block, and the live page is `/living-here/parking`.

### Unresolved

1. **East Gwillimbury's pilot status after 2027-05-01.** The Town published a one-year pilot from
   2026-05-01 and no permanent decision. *Closes with:* one call to 905-478-4282, or a re-read of
   the parking-and-idling page after the Council report lands. Until then the row's wording must
   stay true in both windows — the sentence above does that by naming the start date and telling the
   reader to confirm, never by asserting the pilot "is running" or "has ended".
2. **Aurora Schedule VI currency (medium confidence).** The five designated on-street accessible
   spaces are read from the document the Town itself links as its current parking by-law, but that
   PDF has no consolidation date and its amendments are published separately, so a later amendment
   could have moved or removed a space. Aurora's own website publishes no list of accessible
   on-street spaces. *Closes with:* one call to Aurora By-law Services, 905-727-1375, asking whether
   Schedule VI of By-law 4574-04.T still designates accessible spaces on Mosley, Victoria and Wells
   streets and what the current consolidation date is.
3. **Aurora's winter overnight ban versus Schedule VI.** Schedule VI lists these spaces as
   "Anytime / PROHIBITED TIMES OR DAYS: None", while §5.2 bans on-street parking town-wide from
   2 a.m. to 6 a.m., November 15 to April 15, with no permit-class exemption. The two are not
   reconciled in the document and the conservative reading — the winter ban still applies — is the
   one written above. *Closes with:* the same call as unresolved 2, asking specifically whether a
   permit holder may remain in a Schedule VI space overnight in winter.
4. **Set-fine amounts for accessible misuse in Newmarket, King and Whitchurch-Stouffville.** Not
   published on the pages read; each town's AMPS schedule would carry them. Not blocking — the row
   quotes the four amounts that are published (Richmond Hill $350, Aurora $425, Georgina $300,
   Markham/Vaughan up to $5,000 under the HTA).

# 11. york · hearing services — REAL GAP

**Canadian Hearing Services operates a York Region service point in Newmarket and York carries no
hearing/Deaf-serving row at all.** Direct sibling: `loc_chs_mississauga` (Peel), plus
`loc_bob_rumball_toronto`, `loc_bob_rumball_milton` and `loc_deaf_access` (Simcoe).

### Six-test table

| test | result |
|---|---|
| independently verifiable entity | ✅ Canadian Hearing Services, a national registered charity (charitable registration 106846926RR0001 as already recorded on `loc_chs_mississauga`). |
| every typed URL live, parent AND child | ✅ operator's own location page https://www.chs.ca/contact/locations/newmarket-york-region loaded (WebFetch, real body with booking affordance). ✅ parent https://www.chs.ca/. ⚠ 211 Ontario record 69794506 exists but was used only as existence/catchment evidence. |
| documented catchment | ✅ CHS names it the "Newmarket / York Region" clinic and the page states it serves "surrounding York Region communities"; 211 Ontario indexes it as "Canadian Hearing Services – Toronto and York Region". |
| in-population service match | ✅ hearing tests from **age 5** upward — covers the V1 population, though see the cost trap below. |
| verifiable contact | ✅ 16635 Yonge St., Unit 9, Newmarket, ON L3X 1V6 · 1-866-518-0000 · TTY 1-877-215-9530 · Mon–Fri 9 a.m.–5 p.m. |
| evidence of current operation | ✅ published hours, address and live appointment booking on the operator's own page, 2026-08-20. |

### Field-ready facts

- **Name:** Canadian Hearing Services — Newmarket (York Region) service point.
- **Administering body:** Canadian Hearing Services (charity; province-wide organisation).
- **Plain-language summary:** CHS has a clinic on Yonge Street in Newmarket, open Monday to Friday,
  9 to 5, for hearing tests, hearing-aid consultations and follow-up. Two things the page does not
  say loudly enough and that decide whether this is affordable for your family: **the hearing test
  is free only at 55 and over — under 55 it costs $80**, which is most of the people we serve; and
  **testing starts at age 5**, not at any age. CHS's wider services — counselling, ASL classes,
  interpreting, employment support — are organisational, not necessarily delivered from this room,
  so ask when you book.
- **Gates:** no referral needed; no diagnosis gate; age 5 and up for testing.
- **Money:** hearing test free at 55+, **$80 under 55**. Devices, sign-language classes and
  interpreting carry set fees. Extra fees for employment-related tests, reports or applications.
- **The actual door:** https://www.chs.ca/contact/locations/newmarket-york-region · 1-866-518-0000 ·
  TTY 1-877-215-9530.
- **Operational facts:** the Peel sibling row `loc_chs_mississauga` already carries four corrections
  against its directory record (suite number, "most programs are free", "all ages", catchment) — the
  same four traps apply here and the Newmarket row should be written from the operator's page, not
  from 211. Emergency interpreting is org-level: urgent@chs.ca or text 416-712-6637.
- **Confidence:** `medium`, matching the Peel sibling — the page publishes services and price but no
  eligibility document, and the relationship between the clinic and CHS's non-clinical programmes in
  York is not stated on the operator's surface.

# 12. simcoe · snow clearing / windrow assistance — REAL GAP (Wasaga Beach) + VERIFIED ABSENCE (Barrie)

**Wasaga Beach runs a disability-gated snow-removal grant — the exact Brampton shape — and Simcoe
carries no snow row of any kind.**

### Six-test table (Wasaga Beach)

| test | result |
|---|---|
| independently verifiable entity | ✅ Town of Wasaga Beach (lower-tier municipality, County of Simcoe). |
| every typed URL live, parent AND child | ✅ parent https://www.wasagabeach.com/programs-services/roads loaded in **browser**, real body (the FAQ answers are collapsed accordions — read from the accessibility tree, not the plain-text extract). ✅ child (application PDF) `https://media-001-ca.cdn.govstack.com/wasagabeach-006-ca/media/q14kvy3c/fillable-snow-removal-financial-assistance-program-application-updated-september-2025.pdf` — link present and resolvable on the CDN; **PDF body not opened** (see §Unresolved). |
| documented catchment | ✅ own and occupy a Wasaga Beach property "with direct driveway access to a municipally assumed road". |
| in-population service match | ⚠ **narrow** — physical-mobility disability only; see the gate below. No age floor on the disability route. |
| verifiable contact | ✅ Finance Manager, 705-429-3844 · financemanager@wasagabeach.com · Town Hall Treasury Department, Attention: Finance Manager, 30 Lewis Street, Wasaga Beach. |
| evidence of current operation | ✅ current-season dates on the live page (apply by January 23, 2026; reimbursement by July 23, 2026); application form file dated September 2025; a March 24 2026 Town news post lists it as implemented. |

### Field-ready facts

- **Name:** Snow Removal Financial Assistance Program — Town of Wasaga Beach.
- **Administering body:** Town of Wasaga Beach (Treasury / Finance).
- **Plain-language summary:** If you own and live in your Wasaga Beach home and cannot clear your
  own driveway because of a permanent mobility disability — or you are 65+ on the Guaranteed Income
  Supplement — the Town will pay you back up to $400 for hiring someone to do it. You pay first and
  claim after, so plan the cash flow. Two dates decide everything: the application closes in
  **January**, and the receipts have to be in by **July**.
- **The disability gate, verbatim:** *"eligible low-income older adults (65+ years of age) OR a
  person who have been permanently confined to a wheelchair, restricted to the permanent use of
  crutches or braces, or otherwise be permanently disabled in such a way as to restrict physical
  mobility"*. ⚠ **This is a mobility gate, not a disability gate.** Developmental disability,
  autism, mental-health disability and episodic conditions are outside it — the same trap already
  documented on `prog_brampton_snow_removal_assistance`, and worth carrying as the same warning.
- **The other conditions, verbatim:** *"Own and occupy the property on which the application is
  made, with direct driveway access to a municipally assumed road · Not have claimed a credit on any
  other property for the same winter season · Not live in a condominium dwelling whereby all snow
  removal is the direct responsibility of the condominium corporation · Not have an able-bodied
  person capable of removing snow from the property residing at the address"*.
- **The 65+ route (out of V1 population, recorded for completeness):** *"Be 65 years of age by the
  date of the application; and Be in receipt of the monthly qualified Guaranteed Income Supplement
  (GIS)"*.
- **Money:** *"Qualifying applicants will receive a grant of up to $400."*
- **Deadlines:** applications *"up to January 23, 2026"*; *"Reimbursement forms must be submitted by
  July 23, 2026 in order to process reimbursement."* If your provider demands payment up front you
  may submit the reimbursement form early. Funding is conditional — the Town's own wording is
  *"available while program funding remains in place."*
- **The actual door:** application PDF linked from
  https://www.wasagabeach.com/programs-services/roads ; return by mail, in person at 30 Lewis
  Street, or scanned to financemanager@wasagabeach.com. Inquiries: Finance Manager 705-429-3844.
- **Operational fact:** the Town funds the grant but **does not arrange the contractor** — verbatim,
  *"The Town of Wasaga Beach only provides the financial assistance for clearing snow from
  driveways, not the service."* A cash receipt per occurrence is preferred as proof.

### Verified absence, named grain: City of Barrie

**"The City of Barrie clears no driveway windrows and runs no municipal snow-clearing subsidy."**
Barrie's own winter-maintenance page states all residents are responsible for their own driveway
windrows and costs the alternative at >$12M/yr plus $8.5M of equipment; the City's answer for
seniors and people with disabilities is to point at **Snow Angels Canada**, a third-party volunteer
matching platform, and at Nextdoor. Source: https://www.barrie.ca/services-payments/road-sidewalk-maintenance/winter-maintenance
(channel: **search** result text with direct quotation of the page; the page itself was **not**
loaded in a browser — see §Unresolved, this absence is therefore stated at *medium* confidence).

**Township of Tiny** likewise promotes Snow Angels Canada rather than running a programme, and is
explicit that *"the Township of Tiny does not own or operate the online platform"* (source:
https://www.tiny.ca/recreation-community/volunteer-opportunities/snow-angels, channel: **search**).
That is the same shape as the carried Hamilton row `prog_flamborough_snow_angels`, except that
Flamborough Connects actually *runs* the service locally; Tiny only advertises the national platform,
which is weaker and probably not row-worthy on its own.

The other 14 Simcoe municipalities are unresolved — see §Unresolved.

# 13. simcoe · rent bank / housing stability — REAL GAP

**The County of Simcoe runs a Housing Retention Program that is the direct analogue of Toronto Rent
Bank / Peel Housing Stability / Halton Housing Stability Fund / York Housing Stability Program, and
Simcoe carries no row for it.**

### Six-test table

| test | result |
|---|---|
| independently verifiable entity | ✅ Corporation of the County of Simcoe, Social Housing — the CMSM for Simcoe (and for the separated cities Barrie and Orillia). |
| every typed URL live, parent AND child | ✅ parent https://simcoe.ca/residents/housing/housing-retention-program/ (channel: **WebFetch**, real content page confirmed). ⚠ delivery-partner child https://www.empowersimcoe.ca/hrf-housing-retention-fund/ found in search but **not loaded** — see §Unresolved. |
| documented catchment | ✅ County of Simcoe service-system area. |
| in-population service match | ✅ ODSP recipients are an explicitly named eligible stream. |
| verifiable contact | ✅ County of Simcoe 705-722-3132 ext. 1833 (phone intake) · Empower Simcoe 705-739-0485 · housingcalls@empowersimcoe.ca. |
| evidence of current operation | ✅ live County page with current amounts and process; independently indexed by 211 Ontario (service 83323620) and settlement.org. |

### Field-ready facts

- **Name:** Housing Retention Program (County of Simcoe). Also seen as the Housing Retention Fund
  (HRF) on the delivery partner's site.
- **Administering body:** County of Simcoe — Social Housing, funded through the provincial
  Homelessness Prevention Program; **Empower Simcoe is a named intake partner**, which matters here
  because Empower Simcoe is a developmental-services agency that families in our population already
  know.
- **Plain-language summary:** If you are behind on rent, mortgage or utilities in Simcoe County — or
  you have found somewhere affordable and cannot cover first or last month's rent, or the move
  itself — the County can pay it, once, directly to the landlord or the moving company. It is not a
  loan. You do it by phone, not online: a caseworker takes the application and decides eligibility
  on the call.
- **Gates:** no diagnosis. Need- and income-based. Recipients of social assistance qualify, and
  **ODSP recipients on basic needs are explicitly named** (for the First Month's Rent stream); the
  programme also serves *"individuals and families with low-income (non-social application)"*.
  Rental/mortgage arrears assistance is aimed at people who have been **issued an N4 and are facing
  eviction**, and total housing costs must be sustainable against monthly income.
- **What it covers:** First Month's Rent, Last Month's Rent, rental/mortgage arrears, utility
  arrears, moving and storage costs.
- **Money:** *"up to $1,500 within a 24-month period"* for singles and couples; *"up to $3,500
  within a 24-month period"* for families. **Combined across all the interventions**, not per
  intervention.
- **The actual door:** *"Call 705-722-3132 ext. 1833 to complete an application over the phone."*
  Alternative route for people who cannot apply online/by that line: Empower Simcoe, 705-739-0485,
  housingcalls@empowersimcoe.ca.
- **Operational facts a caregiver would be hurt not to know:**
  1. **Funds are issued to third parties, never to you** — landlord, utility, moving company. Do not
     plan on cash.
  2. **The 24-month cap is a rolling lifetime-ish window**, so using $1,500 on arrears this winter
     means nothing is left for a move next year. Same structural trap as
     `prog_hamilton_housing_emergency_fund`'s rolling 24-month table.
  3. **Intake is a phone assessment**, so the person who calls needs the N4, the income figures and
     the landlord's details to hand before dialling.
- **Interaction to carry:** the Toronto sibling pair is instructive — Toronto splits OW/ODSP
  recipients (Housing Stabilization Fund) from everyone else (Rent Bank). Simcoe does **not** split;
  one programme serves both, with ODSP named. That difference is the answer to "which door do I
  use", and belongs on the row.

---

# Unresolved — what is missing and exactly what would close it

1. **Hamilton VPR currency (candidate 3).** The HPS page carrying the MedicAlert partnership was
   last modified **2020-11-19**, and MedicAlert's own Connect Protect page does not name Hamilton
   among its partner services (it names Gananoque, Barrie Fire, Ottawa Police). *Closes with:* one
   phone call to HPS Crime Prevention, 905-546-4900 / crimeprevention@hamiltonpolice.on.ca, asking
   whether the Connect Protect partnership is still active and whether dispatch still has SHID
   access. Until then a Hamilton row should not assert current operation.
2. **Toronto VPR paper form (candidate 6).** `https://www.tps.ca/files/download/1652719895/43120/`
   (Vulnerable Persons Registry Occurrence Form PDF) was found in search but never loaded. *Closes
   with:* a browser load of that URL (tps.ca 403s WebFetch and r.jina.ai) confirming the PDF opens
   and its revision date.
3. **York accessible parking — six of nine municipalities (candidate 10).** Newmarket, Aurora,
   Georgina, King, Whitchurch-Stouffville and Markham are unverified. Two leads exist and neither
   was run to ground: Aurora's site carries a phrase about *"exemption for the prohibitions of
   parking longer than 24 hours"* on its Town Services > Parking page, and Georgina's Resident
   Parking Passes page says *"Residents in possession of an Accessible Parking Permit can use it in
   multiple vehicles"*. Markham's plain-language parking page is silent, but **By-law 2005-188**
   (consolidated to Dec 4 2024, PDF on markham.ca) defines "Accessible Parking Permit" and was not
   read. *Closes with:* a browser load of each town's parking page plus a text search of Markham
   By-law 2005-188 for the exemption clause. **Do not author the York roll-up row until all nine are
   read** — the carried `prog_york_windrow_snow_clearing` shows how much of the answer lives in the
   per-town differences.
4. **Simcoe snow — 14 of 16 municipalities plus Orillia (candidate 12).** Verified: Wasaga Beach
   (real programme), Barrie (absence, medium confidence), Tiny (platform referral only). Unverified:
   Orillia, Midland, Penetanguishene, Collingwood, Innisfil, Bradford West Gwillimbury,
   New Tecumseth, Springwater, Oro-Medonte, Essa, Clearview, Severn, Ramara, Adjala-Tosorontio, Tay.
   Two live leads: New Tecumseth's roads page carries an FAQ literally headed *"What if I am unable
   to clear the snow from my property because of age or disability?"* (the page 404s at the URL
   Google reports — the correct path was not found), and Bradford West Gwillimbury's site has a
   "Snow Clearing → Snow Angels" navigation toggle. *Closes with:* a browser sweep of the winter-
   maintenance page of each municipality, and locating New Tecumseth's actual roads/parking URL via
   its own site search.
5. **Barrie snow absence is at medium confidence (candidate 12).** The quotations come from search
   result text, not a browser load of barrie.ca. *Closes with:* one browser load of
   https://www.barrie.ca/services-payments/road-sidewalk-maintenance/winter-maintenance to confirm
   the "no windrow clearing" statement is on the City's own current page.
6. **Wasaga Beach application PDF (candidate 12).** The form link resolves on the govstack CDN but
   the PDF body was not opened, so the *income* threshold for the disability route (the page says
   "low-income" for the 65+ route via GIS but publishes no income test for the disability route) is
   unknown. *Closes with:* opening
   `fillable-snow-removal-financial-assistance-program-application-updated-september-2025.pdf` and
   reading its eligibility section — or a call to the Finance Manager, 705-429-3844.
7. **Empower Simcoe's role in the Housing Retention Program (candidate 13).** The County page names
   County caseworkers; the search result text names Empower Simcoe as an alternative intake. Which
   door a family should actually use is not settled. *Closes with:* loading
   https://www.empowersimcoe.ca/hrf-housing-retention-fund/ and reconciling it against the County
   page.
8. **Peel dental — the adult/CDCP question (candidate 7).** Peel Public Health's own preventive
   service stops at 17. Whether Peel Public Health delivers anything clinical for uninsured adults
   18–64 (as Hamilton and Toronto do) was **not** established — the region's adult page is written
   around the 65+ OSDCP. *Closes with:* a call to Peel Public Health 905-799-7700 asking whether
   there is any adult under-65 clinical dental stream, or a read of the CDCP page linked from
   peelregion.ca. This does not block the children's row.

---

# Matcher problems — cheap, durable fixes to `scripts/audit_sibling_analogues.py`

Five of the fourteen candidates are instrument defects, not data gaps. In each case the row exists,
is well-modelled, and has a recent `last_verified_date` — the concept regex simply does not
recognise the name. All five were confirmed by re-running the exact `CONCEPTS` patterns against the
row's `name` field, and all five are fixed by the additions below (also verified by re-run).

**No script was edited by this pass.** These are proposals for the owner of the instrument.

| # | concept | row id the matcher should have seen | row name | why it missed | pattern to add |
|---|---|---|---|---|---|
| 1 | `recreation_fee_assistance` | `prog_hamilton_rap` | Recreation Assistance Program | needs literal "fee assist"/"financial assist" | `r"recreation assistance"` |
| 2 | `recreation_fee_assistance` | `prog_mississauga_activeassist`, `prog_brampton_activeassist` | ActiveAssist (City of Mississauga / Brampton) | brand name matches nothing | `r"\bActive ?Assist\b"` |
| 3 | `rent_bank_housing_stability` | `prog_hamilton_housing_emergency_fund` | Hamilton Housing Emergency Fund | `emergency (rent\|housing) (fund\|assist)` is word-order-locked | `r"housing emergency (fund\|assist)"` |
| 4 | `property_tax_relief` | `prog_toronto_property_tax_relief` | Property Tax, Water and Solid Waste Relief Program | qualifier must be adjacent to "property tax" | `r"property tax\b.{0,40}\b(deferral\|relief\|rebate\|reduction\|credit\|assistance)"` |
| 5 | `property_tax_relief` | `prog_burlington_low_income_property_tax`, `prog_halton_property_tax_increase_deferral_pwd` | Low-Income Property Tax **Reduction** … / Halton Property Tax **Increase** Deferral | "reduction" absent from the alternation; "Increase" interposed | same as #4 (it fixes all three at once) |

**Two more the same audit surfaced in passing** (not among the 14, but the same one-line class of
fix, and both would otherwise generate future false flags):

| concept | rows | pattern to add |
|---|---|---|
| `recreation_fee_assistance` | `prog_collingwood_affordable_rec`, `prog_tiny_affordable_rec` — "Affordable Recreation Program" | `r"affordable recreation"` |
| `vulnerable_person_registry` | `prog_tay_functional_needs_registry` — "Accessibility and Functional Needs Registry (Township of Tay)" | `r"functional needs registry"` |

One combined regex closes #4 and #5 and both Halton rows; the rest are single alternatives. Verified
locally: with these six additions every one of the seven rows above matches its concept, and no new
row in the six areas matches spuriously.

**A note on the instrument's own thesis.** The script's docstring says its second contribution is
provenance — *"a filled cell can be disbelieved by looking rather than by trusting"*. This pass found
the mirror-image failure: **an EMPTY cell was believed**. Five of fourteen flags were the matcher's
blind spot, and one of them (Toronto property tax) pointed at one of the best rows in the corpus.
A `--show-covered`-style provenance print helps with false positives; it does nothing for false
negatives. The cheapest guard would be a mode that prints, for each flagged area×concept, the three
rows in that area whose names are *closest* to the sibling exemplar's name — so a human sees
"Recreation **Assistance** Program" sitting right next to the flag "hamilton lacks recreation fee
assistance" and disbelieves the flag in one glance.
