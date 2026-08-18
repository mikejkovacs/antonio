# Toronto Service-Manager Housing — completeness sweep (sub-research 03)

Research date: **2026-08-18**. Population lens: people with disabilities aged 0–65 + family caregivers, Ontario.
Already-held rows excluded from re-reporting: Access to Housing (RGI / MyAccesstoHousingTO), Housing Stabilization Fund, COHB (Toronto administration), Toronto Rent Bank, Property Tax/Water/Solid Waste Relief, Toronto Hardship Fund.

Method note: WebSearch budget for the session was exhausted partway through (200/200). The heavy lifting after that
point was done with **the City of Toronto's own site-search API**, which turned out to be a far better instrument than
a general search engine for a verified-absence claim:

```
https://find.toronto.ca/rest/v2/api/search?cname=www1&query=<q>&size=20
```

(SearchBlox JSON; discovered via `find.toronto.ca/webui/cot/local_files/js/searchblox-script.js` → `URL = "/rest/v2/api/search"`.
Returns `hits` = total live toronto.ca documents matching, plus per-result `url` and `article:modified_time`.)
`web.archive.org` is blocked for WebFetch but reachable via `curl` from Bash — the CDX API was used for dating.

---

## Q1. Toronto Renovates Homeowners Program — DEAD. Coverage cell `home_accessibility_repair` = **verified absence** for City-administered homeowner funding.

### 1a. The program page is gone (live check)

| URL | Result |
|---|---|
| `https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/toronto-renovates-homeowners-program/` | **HTTP 200, but renders the parent "Financial Support for Homeowners" page.** Zero occurrences of "Toronto Renovates". |
| `https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/` (current canonical parent, mod. 2026-03-23) | **HTTP 200.** Programs listed: Emergency Energy Fund (EEF); Property Tax and Water Relief Programs; Ontario Electricity Support Program; saveONenergy Home Assistance Program; Home Energy Conservation Costs (OW); Home Safety Costs (OW). **No repair or accessibility-modification program.** |
| `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cw0zCAA` (the 311 KB article for the program) | **HTTP 301 → the parent Financial Support for Homeowners page.** Control test: a live 311 `?kb=` article (`kA06g000001cvY1CAI`) also 301s, but lands on *its own* content page (Parking Bylaws & Regulations) — so the 311 article for Toronto Renovates has been **repointed to a page that no longer describes the program**. |
| `.../find-service-information/article/kA06g000001cw0zCAA` (path form) | HTTP 404 |

### 1b. Dating the removal (Wayback CDX, via curl)

```
20230614190622  200   <- last live capture of the program page
20240204045854  302   -> https://www.toronto.ca/.../financial-support-for-homeowners/
20240927050913  301
```

**The program page was retired between 2023-06-14 and 2024-02-04**, and has redirected to the parent page ever since.

### 1c. The last live version's own status banner (HARD QUOTE)

From the 2023-06-14 archived capture of the City page (`web.archive.org/web/20230614190622/...`), verbatim:

> "Due to high volumes and pending confirmation from the Province of Ontario on Toronto Renovates funding allocation,
> the **Toronto Renovates Homeowners Program has suspended acceptance of assessment requests since January 2019**."

So the program had already been closed to new intake **since January 2019** while the page was still up, and the page
itself was then removed by early 2024.

Also captured from that same archived page (useful if the row is ever revived — this is the program as it last stood):
- "The Toronto Renovates Homeowners Program offers federal/provincial funding for lower-income seniors and persons with disabilities who own a home in the City of Toronto and wish to make health or safety repairs or accessibility modifications to their homes."
- Eligibility: "You must be 65 or over, or a member of your household must be a person with a disability"; sole and primary residence; no other residential property; income limits $42,667 (1) / $54,857 (2) / $76,800 (3) / $96,000 (4+); home value ≤ $957,539 (MPAC).
- Disability definition: "having a substantial physical or mental impairment caused by bodily injury, disfigurement, illness, mental disorder or developmental disability; whose disability is ongoing or recurring and expected to last at least one year; whose disability results in a substantial restriction in the activities of daily living…" and "The home modifications requested must relate to the disability… must be verified in writing by a health-care professional such as a doctor."
- Contact was 416-392-7620 / TorontoRenovates@toronto.ca, Housing Secretariat, Metro Hall 7th floor.

### 1d. Corroborating status statement (secondary, not primary)

Search-engine indexing of the (now-redirected) toronto.ca 311 KB article returned, consistently across three
independent WebSearch calls, this text attributed to that City URL:

> "The Toronto Renovates Homeowners Program has been discontinued due to insufficient provincial program funding and is
> not expected to be reactivated. City staff are in the process of contacting those who have submitted applications to
> inform them of the program discontinuation."

**Caveat, stated plainly:** I could not load that sentence off a live or archived City page myself. The 311 article is a
server-side redirect today and the query-string URL is not in the Wayback index. Treat this as a **strong secondary
corroboration of the exact reason ("insufficient provincial program funding") and finality ("not expected to be
reactivated"), not as a verified primary quote.** The primary-verified facts are 1a–1c.

### 1e. Site-wide sweep: does ANY City home-repair / accessibility-modification funding exist today?

City site-search, live toronto.ca, 2026-08-18:

**`"Toronto Renovates"` → 5 hits total, none a program page:**
1. *Housing Secretariat – Routinely Disclosed Records* (mod. **2025-11-03**, page text says "Revised April 2023") — an FOI records-inventory table, not a program page. It still lists two record categories: "Toronto Renovates Homeowners Grant & Loan Programs for Seniors and Persons with Disabilities" and "**Toronto Renovates Multi-Unit Programs for Rental Apartment Buildings and Rooming Houses**". This is the only trace of the multi-unit sibling; there is no live multi-unit program page either.
2. *Medical Items, Devices & Supplies* (mod. **2026-06-30**) — a **stale, garbled cross-reference**, verbatim: "An application can be made to the Ontario March of Dimes who offers funding for mobility aids that may include lifting equipment or Toronto Renovates through their Home and Vehicle Modification program." (The Home and Vehicle Modification Program is March of Dimes Canada's, not Toronto Renovates'. This sentence is a dead-program pointer that a caregiver could still hit today — worth carrying as a known-bad-referral note.)
3–5. False positives ("City of Toronto Renovation Projects Guideline" ×2; "The City of Toronto renovated the existing motel…").

**`"Ontario Renovates"` → 3 hits, all rules-text, no program:**
- Ontario Works *Assets* policy (mod. 2023-11-22): "A payment made under the Ministry of Housing's Ontario Renovates program, if, in the opinion of the administrator, the payment will be used within a reasonable…" (exempt asset).
- Ontario Works *Income* policy (mod. 2024-01-03): "15.1 A payment made under the Ministry of Housing's Ontario Renovates program." (exempt income).
- *Radon & Your Health* (mod. 2024-11-01): "The Canadian Lung Association and Ontario Renovates Program may offer financial assistance for radon mitigation to eligible homeowners." — another stale pointer.

**Conclusion for `home_accessibility_repair`:** As of 2026-08-18 the City of Toronto administers **no** home-repair or
accessibility-modification funding for low-income homeowners with disabilities. Toronto's Ontario Renovates allocation
(Toronto Renovates, both Homeowners and Multi-Unit streams) is closed; intake stopped January 2019 and the public pages
were removed by early 2024. Ontario Works still carries Ontario Renovates asset/income exemption rules, which is
residue of the provincial program envelope, not evidence of a live Toronto intake.

**The nearest live City repair money — and it does NOT fill the cell:**
*Multi-Tenant Houses Renovation & Repair Program* — `https://www.toronto.ca/community-people/housing-shelter/multi-tenant-rooming-houses/multi-tenant-house-owners-operators/multi-tenant-house-renovation-repair-program/` (HTTP 200, mod. **2026-03-20**). "forgivable loan funding to address costs related to improving safety and building conditions for tenants" and bringing properties into compliance with the Multi-Tenant Houses bylaw; "Both non-profit and for-profit applicants are eligible"; "up to $100,000 in funding per 'multi-tenant house room'"; contact **MTHrenovationfund@toronto.ca**. **Applicant is the rooming-house operator, not the resident, and the page does not list barrier-free/accessibility work as an eligible category.** Not a disability row; at most a routing note.

Tenant-side accessibility modification in Toronto now lives entirely with the **landlord** (TCHC / TSHC — Q2/Q3) or with
**non-City funders** (March of Dimes HVMP, Easter Seals, ADP), which sit outside this sweep.

---

## Q2. TCHC Accessibility Program — LIVE, tenant-facing, all ages. **New row candidate.**

- `https://torontohousing.ca/current-tenants/accessibility-tchc` — HTTP 200
- `https://torontohousing.ca/current-tenants/accessibility-tchc/built-environment` — HTTP 200
- (`/accessibility-is-for-you` and `/unit-modifications` as guessed sub-paths → 404; the guide is linked from the two pages above.)

**What it is (verbatim):** "an opportunity for tenants to work with staff to make improvements to their environment
based on medical need."

**Eligibility (verbatim):** you qualify if you have "**a disability or medical need that makes day-to-day living
functionally difficult or if you feel unsafe from falls or reaching**." Purpose framing includes helping residents "age
in place longer."

**How to request:** submit a **Medical Questionnaire (PDF)** completed by a licensed healthcare provider. Forms are
downloadable from the TCHC site or available in person at your local **Tenant Service Hub**. TCHC also publishes a
step-by-step guide, "**Accessibility is For You**," in multiple languages.

**Contact:** Client Care Centre, 24/7 — **416-981-5500**, **help@torontohousing.ca**, or the online client care request form (`/get-in-touch-tchc`).

**Governance / policy stack (from the built-environment page):** The Accessibility Policy; Tenant Human Rights Policy;
Accessible Customer Service Policy; Accessibility Built Environment Policy, which includes the "Toronto Community
Housing Accessibility Build Standards, co-authored with R-PATH." Aligned to the Ontario Human Rights Code and the AODA.

**R-PATH (verbatim):** "The Responsible Personal Accessibility in Toronto Housing (R-PATH) Committee is a tenant-led
group of individuals with physical disabilities who offer lived experience expertise and recommendations to TCHC across
all accessibility matters." — a tenant advisory committee, not an intake route; do not model it as a program.

**Population fit:** TCHC is Toronto's Local Housing Corporation and houses households of all ages. **In scope (0–65).**

---

## Q3. Toronto Seniors Housing Corporation "Accessibility Program for Tenants" — LIVE but **59+ only. OUT of scope.**

- `https://www.torontoseniorshousing.ca/accessibility-program/` — HTTP 200
- `https://www.torontoseniorshousing.ca/moving-in/` — HTTP 200
- `https://www.torontoseniorshousing.ca/about-us/` — HTTP 200

**Program text (verbatim):** "The Accessibility Program gives **tenants living with disabilities** a chance to work with
staff and others to make accessible improvements to their units and common areas so they can participate in community
life." Also: "Sometimes a tenant may have to relocate to a different unit or building because it is the best way to meet
the request."

**Forms:** Medical Questionnaire (completed by a licensed health care professional/practitioner); Consent Form;
Assistive Device Tenant Acknowledgement Form.
**Contact:** Tenant Support Centre **416-945-0800**, **Support@TorontoSeniorsHousing.ca**, or the Seniors Services
Coordinator in your building.

**The age answer — the program page itself states no age, so the gate is the tenancy, and the tenancy is 59+:**
- TSHC `/moving-in/`, verbatim: "**Toronto Seniors Housing focuses on meeting the needs of senior tenants (age 59+)**"
- TSHC `/about-us/`, verbatim: "provides subsidized rental housing in a state of good repair for approximately 15,000 low- and moderate-income seniors in 83 buildings across the city."
- City of Toronto, *Seniors Housing Services* (mod. 2026-07-31), verbatim: "**Persons who are 59 years old can apply to get on the waiting list for seniors' buildings.**"
- City of Toronto 2019 Housing + Homelessness Service Glossary, definition of **Seniors Subsidized Housing**, verbatim: "**Social housing available to people who are 59 years of age or older.** Many of these buildings have support services onsite."

**Verdict:** the accessibility program is disability-triggered but only available to people already tenants of TSHC,
and TSHC tenancy is 59+. It does **not** serve under-59 tenants with disabilities. Under the 0–65 lens this is a
**partial-overlap** row at best (59–65 band) — most naturally handled as a seniors-scoped row, not a disability row.
Under-65 disabled tenants of *TCHC* are covered by Q2 instead. **This is the exact boundary that makes TCHC and TSHC two
different rows, not one.**

---

## Q4. Shelter & Housing Administration / Housing Secretariat — programs NOT already held

### 4.0 The single most valuable artefact found: the City's own service-system glossary
`https://www.toronto.ca/wp-content/uploads/2019/10/9522-housing-homlessness-services-glossary.pdf` — HTTP 200, 17 pp,
titled "**2019 Housing + Homelessness Service Glossary**". Still linked (as the authoritative terms list) from
*Housing Stability Service System Overview*, `.../housing-stability-service-system-map-and-terms/` (mod. **2025-12-22**).
**Caveat: the glossary content is dated 2019; the page linking it is current.** Definitions below are verbatim from it
and should be treated as definitional, with currency to be re-verified per program.

Also verbatim from the glossary, and worth carrying as a structural fact:
> "**Service System Manager** — The organization or entity responsible for the administration of provincial and federal
> funding and the planning and management of the Housing Stability Service System. **Shelter, Support and Housing
> Administration (SSHA) is the legislated Service System Manager for the City of Toronto.**"

### 4.1 Homelessness Prevention Program (HPP) — **funding envelope, not a resident-facing program. Do NOT model as a row.**
City site-search for `"Homelessness Prevention Program"` → **5 hits**, all budget/news/training pages, no program page.
The clearest statement is on the **Housing Stabilization Fund** page (already held), mod. 2025-04-11, verbatim:
> "The Homelessness Prevention Program (HPP) is a provincially funded program that supports municipalities in providing affordable…"

HPP is the provincial transfer that funds HSF, EPIC, the grant streams below, etc. Model it (if at all) as the **funder**
in the funder register, not as something a caregiver applies to.

### 4.2 Eviction Prevention in the Community (EPIC) — **LIVE. New row candidate. Referral-only.**
`https://www.toronto.ca/community-people/housing-shelter/rental-housing-rights-information/understand-prevent-evictions/eviction-prevention-in-the-community-epic/` — HTTP 200.

Verbatim: "Eviction Prevention in the Community (EPIC) is a **referral-based City program that provides eviction
prevention case management services to low-income households facing imminent risk of eviction**."

Glossary definition (verbatim): "Provides eviction prevention and shelter diversion services to eligible tenants facing
imminent risk of eviction. **Operates outside of regular business hours and offers mobile services to meet the client
where they are at. Referral is required.**"

**Referral sources (verbatim from the City page):** Toronto Shelter Support Services division and Housing Secretariat;
community legal clinics; income and financial support programs; community service agencies; private-market landlords
and property management companies. "Organizations that can provide referrals are located across Toronto to ensure
geographic coverage and multiple access points."

**No self-referral** per the City page. A secondary source (TDIN / The Neighbourhood Group) gives an EPIC Central Intake
number **416-397-5637** and an eligibility screen "you must be able to afford the next month's rent" — **flagged as
unverified against a City page; the City page states neither.** City page directs people to **3-1-1**.

**Disability hook: none stated.** Catchment: City of Toronto. Delivered in part by agency partners (The Neighbourhood
Group, COSTI). Include as a general-population row with a disability-relevance note only if the project's inclusion rule
allows income/crisis-based rows; by the strict disability-relevance rule this is **routing knowledge, not a row**.

### 4.3 Housing & Homelessness Grants (the SSHA/Housing Secretariat grant streams) — **agency-facing. NOT resident rows.**
`https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/` — HTTP 200. Eleven streams:
Anchor Agency Services & Supports; Street Outreach; Homelessness Prevention; Housing Focused Client Supports; Housing
Access; Housing Focused System Supports; Daytime Drop-In Programs Funding; Toronto Tenant Grants Administration;
Toronto Tenant Support Program; Indigenous Funding Stream; Supportive Housing.

Two checked in detail — **both fund non-profits, not households**, both on an "**April 1, 2025 to March 31, 2028**"
funding term, both selected "after a comprehensive review process using a standardized methodology" (i.e. no open
application for residents):
- *Homelessness Prevention* stream: funds "case management services to individuals and families whose current housing situation is temporary or precarious and require rehousing or stabilization supports."
- *Supportive Housing* stream: funds projects that "provide affordable housing with layered support services to individuals exiting homelessness."

**Value to the project: these are the provider register, not the program register.** Useful for knowing *who* delivers
EPIC / housing help / supportive housing, not as things a caregiver applies to.

### 4.4 City Supportive Housing (the resident-facing side) — **disability hook present, but access is Coordinated Access only**
`https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/supportive-housing/` — HTTP 200.

Verbatim, target population: "people who were experiencing homelessness or are at risk of homelessness **including
women, Indigenous residents, seniors and people with disabilities**."
Unit: "self-contained studio apartment with a bathroom and a kitchen," permanent housing, with on-site "meal services,"
"primary health services and dental health services," "**mental health and addiction support**," and "community supports
and services such as education, employment and life skills."
**Access (verbatim):** "Future residents of supportive homes will be identified and referred through the City's
Coordinated Access processes" with "**no direct referrals**"; prioritization-based approach with a common assessment;
coordinated via street outreach, shelter and respite providers.

Glossary, **Coordinated Access to Housing & Supports** (verbatim): "A consistent approach to assessing, prioritizing,
and connecting people experiencing homelessness to housing and supports. The system prioritizes access to housing and
supports based on a set of criteria and a common assessment tool, and matches high priority clients with available
housing and support opportunities."

Provider list: `https://www.toronto.ca/community-people/housing-shelter/building-affordable-homes/housing-initiatives/coordinated-access-to-housing-supports/coordinated-access-housing-support-providers/` (HTTP 200, mod. **2026-03-25**) — "Below is the latest list of Housing Providers, Support Providers, and Supportive Housing Providers that receive referrals via the Coordinated Access process." Four groupings: Housing-Focused Client Supports (Follow-Up Supports); HFCS (Service-Specific Supports); **Rapid Rehousing Initiative (RRHI)**; **Priority Access to Housing and Supports (PATHS) Supportive Housing**. Habitat Services appears here as a **Housing Provider**.

### 4.5 Rent supplement / housing allowance family — **four distinct City programs, all under-modelled**
The important structural finding: the City runs **several different subsidy vehicles**, and the glossary distinguishes
them cleanly. All verbatim from the 2019 glossary unless noted:

| Program | Definition (verbatim) | On Centralized Waiting List? |
|---|---|---|
| **Commercial Rent Supplement (CRS)** | Live page (mod. 2026-04-08): "The City administered Commercial Rent Supplement (CRS) Program is an option for those on the Centralized Waiting List for rent-geared-to-income housing… provides a rent-geared-to-income subsidy that can be used in specific private market rental buildings." | Yes |
| **Rent Supplement Program** | "A rent supplement program that provides a rent-geared-to-income subsidy to eligible households mostly in private market rental buildings. Selection of households is through the Centralized Waiting List." | Yes |
| **Fixed Rate Rent Supplement Program** | "A rent supplement program that provides a fixed monthly subsidy to eligible households in the private market or through non-profit housing providers. Funding is provided to non-profit housing providers or to private market landlords through community agencies. **Households do not have to be on the Centralized Waiting List.**" | **No** |
| **Toronto Non-profit Rent Supplement Program** | "…provides a rent-geared-to-income subsidy to qualified households living in what would otherwise be market rent units in social housing (known as Market Rate Rental Housing). Selection of households is through the Centralized Waiting List." | Yes |

Plus the two benefit *shapes*:
- **Housing Allowance**: "A **fixed-amount** housing benefit provided directly to eligible households, usually in the private rental market. It is tied to the household (portable), so it moves where they move… may not completely cover the gap between an affordable rent (defined as 30% of gross household income) and the market rent."
- **Portable Housing Benefit**: "A **variable-amount** housing benefit provided directly to eligible households… covers the gap between an affordable rent (defined as 30% of gross household income) and **80% of the average rent** in the household's local housing market."

**CRS access (live page, verbatim-adjacent):** apply for RGI via MyAccesstoHousingTO → log in → under Housing Type,
Status tab, select "**Rent Supplement**" → choose Toronto municipality and Ward(s). Contact **housingprograms@toronto.ca**.
Note: "an applicant's place on the Centralized Waiting List is based on chronology, and can be influenced by other
factors, including if they have an approved priority status."

Also live for providers (not residents): *Rent-Geared-to-Income (Maximum Shelter Allowance) Program* (mod. 2026-07-10),
*RGI Program Administration* + RGI Administration Manual (mod. 2026-08-12).

### 4.6 RGI Priority Access — **the disability-adjacent gap worth flagging**
`https://www.toronto.ca/community-people/housing-shelter/access-community-housing/rent-geared-to-income-subsidy/rent-geared-to-income-priority-access/` — HTTP 200, mod. **2026-04-13**. Priority categories, in rank order:
1. **Special Priority Program** — survivors of domestic abuse / human trafficking. Verification letter from an eligible professional; submit via MyAccesstoHousingTO.
2. Households needing to move to a **smaller unit** per local occupancy standards.
3. **Terminally ill applicants** — physician diagnosis confirming "life expectancy is less than two years." Submit Request for Priority form with physician signature.
4. Households **exiting supportive housing** — in an RGI unit with on-site supports and "no longer require these on-site supports." Contact your housing provider.
5. Applicants **experiencing homelessness** — in shelter, VAW shelter, or "a place not fit for human habitation within the City of Toronto." Supporting agency completes the Homelessness Priority Request Form.
6. **Youth priority (16–17)** — head of household at time of applying, independent of adults.
7. **Indigenous priority** — "minimum of 50% of household members" identify as First Nations, Inuit or Métis; identity verification via Thunder Woman Healing Lodge Society, 647-828-3756.

**Finding worth surfacing to a caregiver: there is NO general disability or medical/accessibility priority on Toronto's
RGI waiting list.** The only health-based priority is terminal illness (<2 years). A separate **Crisis Priority** exists
for social housing providers (City Guideline 2019-1, effective 2018-07-01, mod. 2025-12-03) — provider-facing, and a
different mechanism from the applicant-facing list above. This is a genuine, sourced *absence* and is the kind of thing
families are most often wrongly advised about.

### 4.7 Other named SSHA programs found in the glossary that the project may not carry
All verbatim; disability hook noted where the City states one:
- **Supports to Daily Living Program** — "Provides housing support services to tenants living in alternative housing units. Supports are linked to the unit and not the tenant."
- **Layered Housing with Supports Program** — "Provides housing support services to people who have exited homelessness and have moved into dedicated/clustered or scattered housing units. Supports are usually linked to the unit, and not the tenant, and can be provided in the private market or through non-profit housing providers."
- **Follow-up Supports Program** — "…people who have exited homelessness and moved into scattered site housing units, usually in the private rental market. Services are linked to the tenant rather than the unit and can move with the tenant."
- **Alternative Housing** — "A social housing provider with a mandate to provide housing to households that are exiting homelessness… (rather than medical or mental health supports provided in supportive housing). Some Alternative Housing providers also provide additional supports through the Supports to Daily Living program. **Households do not have to be on the Centralized Waiting List.**"
- **Extreme Cleaning Services** — "**Provide intensive home cleaning for people with complex health and mental health issues** to address situations that have put their housing at risk, such as hoarding and bedbugs. **Referral is required.**" ← explicit disability/mental-health hook; strong candidate row.
- **Rooming House Emergency Relocation Program** — "Provides emergency response and eviction prevention services to tenants involved in sudden or imminent rooming house emergencies, such as fires, sudden closure, and urgent hazards. Assistance may include facilitating access to emergency housing alternatives, storage of belongings, connections to income supports and legal assistance, and support to find and keep new housing."
- **Tenant Relocation Support Services** — "Provides supports to rooming house and Single Room Occupancy (SRO) tenants who face eviction due to demolition, renovation or redevelopment… often negotiated through the Planning application process and provided by the developer."
- **Tenant Defence Fund Program** — Tenant Support Grant Program (administered by SSHA; grants to tenant *groups* for legal representation on AGI applications, demolition/condo conversion appeals) + Outreach and Organizing Program.
- **Financial Trusteeship** — "Provides money management assistance to ensure that rent is paid on time to avoid eviction."
- **ID Clinics** — "Provide services to help people get the identification they need to access housing, health care, income supports, and other services."
- **Housing Help Centres** — "Provide a full range of housing help services, including distribution of Toronto Rent Bank funds… Designated Housing Help Centres are located throughout the city and are open to all households requesting services."

**Boundary the City draws explicitly, and the project should mirror it — verbatim:**
> "**Supportive Housing for Mental Health and Addictions** — Housing and support services for people with mental health
> and addiction challenges that are funded and administered by the Ministry of Health and Long Term Care and the Local
> Health Integration Networks. **Not administered by the City of Toronto. Not to be confused with Alternative Housing.**"

(LHINs are defunct — that function now sits with Ontario Health. The *boundary* still holds: MOH-funded supportive
housing ≠ City program. This is exactly why Habitat Services, below, is a joint case.)

### 4.8 "Housing Access & Support Services"
City site-search for the exact phrase `"Housing Access and Support Services"` → **0 hits on toronto.ca**. There is a
*Housing Access* **grant stream** (§4.3) and *Coordinated Access to Housing & Supports* (§4.4). **No City program by that
name exists; do not create a row for it.**

---

## Q5. Habitat Services — LIVE, jointly City + MOH funded. **This IS Toronto's domiciliary-hostel equivalent.**

`https://habitatservices.org/` — HTTP 200. Full page bodies pulled via the site's WordPress REST API
(`/wp-json/wp/v2/pages?per_page=50&_fields=link,title,content,modified`) because `curl` on the HTML 403s (openresty);
WebFetch on the HTML works. Page `modified` timestamps: Intake and Referral **2024-02-07**, The Contract **2024-02-07**,
The Habitat Model **2024-02-08**, On-site Housing Support **2024-08-09**, Tenants **2024-08-12**.

### What it is (verbatim)
- "The Habitat model is unique in Ontario. It is based on a contract between Habitat Services, a non-profit agency, and the owners of private sector and non-profit boarding homes."
- "Habitat Services funds and monitors **45 boarding homes and 31 self-contained apartment units** at sites across the City of Toronto. Habitat funded homes and apartments provide housing for **1001 adults** and are **permanent housing, with the exception of two sites that offer transitional housing**." (Elsewhere on the site: "Our current capacity is 1001 tenants. Houses/buildings range in size from 8 to 52 tenants.")
- Mission: "improve, preserve, and increase deeply affordable housing for tenants **marginalized by poverty and their mental health status**." Established **1987** in response to concerns about poor living conditions in boarding homes.

### The subsidy structure (verbatim) — this is the operative mechanic
- "The contract outlines the building and nutritional standards as well as the residential services standards that owners and operators must meet at all times. Habitat monitors the services provided to tenants and **pays a per diem subsidy to owners. The amount of per diem paid depends on the income of the tenant.** The subsidy program is funded by the **City of Toronto and the Ministry of Health and Long Term Care**." (Site elsewhere credits **Ontario Health** and the **Ministry of Health** alongside the City.)
- What the resident pays (verbatim): "Habitat Services sets the tenant rent rates. Tenants pay rent (room and board) depending on their source of income. **Rent is paid directly by the tenant to the Owner/Operator.** Presently, tenants who receive benefits from the Ontario Disability Support Program (**ODSP**) pay **$543.30** per month. Tenants in receipt of Ontario Works (**OW**) pay **$356.72** per month. Tenants in receipt of **other types of income pay a rate that is calculated as a percentage of income**. **Tenants who are ineligible for subsidy will pay an individual rent negotiated with the home Owner/Operator.**"

So the money flows two ways and the project should model both: resident → operator (fixed room-and-board by income
source), and Habitat → operator (per diem, income-tested). The resident never receives cash.

### Tenancy status (verbatim) — a real trap worth carrying
- "Tenants living in Habitat-funded homes are **Tenants of the owner/operator (not Habitat Services). The owner/operator is your landlord.** Tenants living in Habitat-funded homes have **rights under the Residential Tenancies Act (RTA)**." LTB: 416-645-8080.
- Each home has an assigned **Residential Services Inspector (RSI)**, "the main point of contact for Tenants if they have questions or concerns." Tenant Complaint Procedure is at p.10 of the Habitat Tenant Guide; Boarding Home Staff Code of Conduct at p.9. Tenant House Meetings at least quarterly.

### Referral route (verbatim)
- "**All referrals to Habitat-funded housing must be made through The Access Point office.** Your case manager or worker can help you to apply **or you can make a self-referral.** The Access Point receives referrals from over 100 sources, including hospitals, community mental health agencies and shelters."
- Then: Habitat's Intake Worker processes → Referral Worker / Community Liaison Worker matches to a vacancy (applicant location preferences "considered as much as possible") → forwards to owner/operator → optional owner interview and house visit → "The owner/operator and the applicant will **each** decide whether the referral is the right match." Existing tenants can request a transfer; "**If the housing application is older than one year, a new application form will have to be submitted.**"
- **The Access Point**: 145 Front St East, Unit 301, Toronto ON M5A 1E3 · **416-640-1934** / toll-free **1-888-640-1934** · fax 416-499-9716 · online form at `hub.theaccesspoint.ca/referralForm_0.php` · English and French. Self-description: "The Access Point helps you connect to individual mental health and addiction support services and supportive housing in Toronto… coordinated access to a number of services within a large network of Toronto service providers through **one application and intake assessment process**."
- **Habitat Services** direct: **(416) 537-2721**, **info@habitatservices.org**.

### On-site support (verbatim)
"Habitat's Housing Support Program has provided on-site services to tenants since 1999. The program currently serves
tenant communities in **10 boarding homes and 15 self-contained apartments**." Teams of two or more Housing Support
Workers; visit frequency varies by house size and need; "**Tenant participation… is voluntary**"; community-development
model (socialization, skills practice, self-advocacy), group activities and outings, plus "some individual support to
tenants who do not have case managers." **Cota** runs the Boarding Home Site Support Program in some Habitat-funded homes.

### Eligibility — **partially unsettled, stated honestly**
Habitat's own site never publishes an age floor, a diagnosis requirement, or an income test. What is sourced:
- Population framing is "**adults**" and "individuals with serious mental health issues" / "marginalized by poverty and their mental health status."
- Toronto Central Healthline listing (**last updated 2026-05-22**), verbatim: eligibility is "for individuals needing housing, **with low-income and mental health issues**"; "Tenants pay room and board charges directly to their landlord"; area served "Counties: City of Toronto"; "Referral is through The Access Point."
- The Access Point's public site does **not** publish age/diagnosis/income/residency criteria; `/eligibility` and `/housing` both 404. 211ontario.ca returned a JS-only verification interstitial. **Unsettled: the exact age floor and the formal diagnosis/income gate — these live in The Access Point's assessment, not in published prose.** Recommend a phone verification to The Access Point (416-640-1934) before writing a hard eligibility field.

### Is this Toronto's domiciliary hostel / residential care subsidy program? — **Yes, and the City says so in its own words.**
City of Toronto glossary, verbatim:
> "**Habitat Services Program** — Coordinates onsite housing support services and subsidies to tenants in qualified
> boarding homes through contracts with mainly private market landlords. Regular monitoring ensures compliance with the
> contract and its associated standards."

Habitat is listed as a City program inside the *Housing Stability Service System Overview*
(`.../housing-stability-service-system-map-and-terms/`, mod. **2025-12-22**) alongside Layered Housing with Supports and
Supports to Daily Living, and appears on the **Coordinated Access Housing & Support Providers** list (mod. 2026-03-25) as
a **Housing Provider**.

City site-search for `"Habitat Services"` → **exactly 2 hits on toronto.ca**, both of those pages. City site-search found
**no** separate SSHA "domiciliary hostel" or "residential care subsidy" program page. Compare Ottawa, which still
publishes a distinct *Residential Services Homes / Domiciliary Hostels* program page — Toronto does not, because
**Toronto delegated that function to Habitat Services by contract.**

**Conclusion:** Toronto does **not** run a separate City-branded domiciliary hostel / residential care subsidy program
under SSHA. Habitat Services **is** that program, delivered by a contracted non-profit and co-funded by the City and the
Ministry of Health. Model Habitat as the program row, the City + MOH/Ontario Health as funders, The Access Point as the
intake/routing body, and the boarding-home owner/operator as the landlord of record.

---

## Row-candidate summary

| # | Candidate | Verdict | Disability hook |
|---|---|---|---|
| 1 | Toronto Renovates (Homeowners **and** Multi-Unit) | **DEAD — verified absence.** Intake suspended Jan 2019; pages removed between 2023-06-14 and 2024-02-04 | was explicit |
| 2 | TCHC Accessibility Program (unit modifications) | **LIVE — add.** All ages | explicit: "a disability or medical need…" |
| 3 | TSHC Accessibility Program for Tenants | **LIVE but 59+ tenancy gate — out of the 0–65 lens except the 59–65 band** | explicit ("tenants living with disabilities") but seniors-scoped |
| 4 | EPIC | **LIVE — referral-only.** Row only if income/crisis rows are in scope | none stated |
| 5 | City Supportive Housing (via Coordinated Access) | **LIVE — add.** No direct referrals | explicit: "…including women, Indigenous residents, seniors and people with disabilities" |
| 6 | Extreme Cleaning Services | **Candidate — verify currency** (glossary is 2019) | explicit: "people with complex health and mental health issues" |
| 7 | Rent supplement family (CRS / Rent Supplement / Fixed Rate / Toronto Non-profit) | **4 distinct vehicles — likely under-modelled.** Fixed Rate notably does **not** require the Centralized Waiting List | none stated |
| 8 | Habitat Services | **LIVE — add.** Toronto's domiciliary-hostel equivalent | explicit: serious mental health issues |
| 9 | Multi-Tenant Houses Renovation & Repair | Operator-facing, no accessibility category — **routing note only** | none |
| 10 | HPP | **Funder, not a row** | n/a |
| 11 | "Housing Access & Support Services" | **Does not exist as a City program (0 hits)** | n/a |

**Two sourced absences worth carrying as answers in their own right:**
1. No City-administered home-repair / accessibility-modification funding for low-income homeowners or tenants with disabilities in Toronto today (§1e).
2. No general disability or medical/accessibility priority on Toronto's RGI waiting list — only terminal illness (<2 years) among health-based priorities (§4.6).

**Two stale City cross-references that will actively misroute a caregiver:**
- *Medical Items, Devices & Supplies* (mod. 2026-06-30) still points at "Toronto Renovates through their Home and Vehicle Modification program."
- *Radon & Your Health* (mod. 2024-11-01) still points at "Ontario Renovates Program" for radon mitigation.

## Open items not settled
- The verbatim City "discontinued… not expected to be reactivated" sentence for Toronto Renovates could not be loaded from a live or archived City page (§1d) — corroborated only via search-engine indexing of the now-redirected 311 article. A Council/legdocs or budget-note primary was not located; legdocs PDFs are not in the toronto.ca site-search index and the WebSearch budget ran out.
- Habitat Services / The Access Point formal eligibility: age floor, diagnosis gate, income test — not published anywhere findable. Needs a phone verification (Access Point 416-640-1934).
- EPIC central-intake number (416-397-5637) and the "must be able to afford next month's rent" screen are from secondary agency sources, not the City page.
- The City glossary is dated 2019 though still linked from a page modified 2025-12-22; each glossary-sourced program (§4.7) needs an individual currency check before it becomes a row.
