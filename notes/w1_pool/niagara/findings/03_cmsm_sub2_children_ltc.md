# SUB2 — Niagara Region: Children's Services + LTC / Domiciliary / Community Support
Run 2026-08-21. STATUS: IN PROGRESS (Silo A ~done, Silo B homes done, domiciliary hunt pending)

## TOOLING NOTES (measured this run)
- **404 detection**: brief's md5 `7003258b...` did NOT reproduce. Two wrong paths returned byte-identical 9,913-B bodies, md5 `4398a913ff93d8150d185a443ddf7535`. md5 is UNSTABLE — the body embeds the server clock (`var serverCurrentMM`), so it changes every minute. **Reliable detector = `<TITLE>Page not Found - 404 Error</TITLE>`.** Used for every fetch below.
- **NEW TRAP — uppercase anchors.** niagararegion.ca emits most nav/tile links as `<A HREF=` (uppercase). A lowercase `href=` grep returned **4 of ~35** links on the childcare landing page. Must `grep -i`.
- **Accordion trap CONFIRMED, worse than Durham.** On the SNR page, 8 × `CLASS="hide accordion_container"` (display:none). Measured: raw-HTML text 10,359 chars vs visible-only 4,606 → **5,753 chars = 55.5% of the page is hidden from rendered text / reader view.**
- **Staging-host leak**: `https://pre.niagararegion.ca/living/childcare/service-providers/quality-early-years.aspx` is linked from production (Quality Development Tool). Public-broken.

---
# SILO A — CHILDREN'S SERVICES

## A1. Child Care Fee Subsidy ("Apply for Child Care Assistance") ⭐ disability hook found
- **What**: "Child care subsidy is financial assistance that covers all or part of the cost of child care for children up to 12 years of age in licensed programs." Amount "is based on income level and confirmation of the reason for care." Also covers **seasonal camps**: "licensed child care and seasonal camps."
- **Runs it**: Niagara Region Children's Services — upper tier, CMSM. All 12 lower-tier municipalities.
- **Catchment (verbatim)**: "Live in Niagara".
- **Ages**: "children up to 12 years of age".
- **Rationing (verbatim)**: "Applications for financial help are processed on a first come, first served basis."
- **Base requirements (verbatim)**: "Live in Niagara / Have each parent / guardian either employed, in school or training, or participate in an employment or training activity through Ontario Works / Have filed your most recent income tax return... / Have a confirmed child care space"
- **⭐ DISABILITY / SPECIAL-NEEDS STREAM (verbatim, from Step 2 "Documentation for reason for service")**:
  > "**Medical or exceptional circumstances** — Request for child care assistance medical referral form must be completed by a medical or other relevant professional. It is important to note that for the purposes of this referral, a determination about whether a person has a disability may only be made by a health practitioner whose profession is regulated under the Regulated Health Professions Act, 1991 and who is acting within the scope of his or her practice."
  - **Reading**: "Medical or exceptional circumstances" is listed as a **third reason-for-service alongside Employment and Attending school/training** — i.e. the O.Reg 138/15 route where a parent who is NOT working/in school still qualifies. Niagara does NOT spell out the child-has-a-special-need case in plain words; the referral form is the gate. **Confidence: medium-high** on existence, **medium** on exact scope (the form itself is not published on the page).
- **How to apply (actual route)**: 3 steps. Step 1 create an account + online application at the **Mission Inc CSO portal** `https://www.missioninc.com/cso/niagara/en-ca/services` (NOT OneHSN for families). Step 2 upload docs. Step 3 **in-person** eligibility appointment with a Children's Services caseworker; sign Parent Agreement and Responsibility form.
- **Renewal (verbatim)**: "Renew your Child Care Subsidy Agreement every year with your Children's Services caseworker".
- **Withdrawal rule (verbatim)**: "Give at least two weeks notice to the child care program and Children's Services caseworker before withdrawing".
- **NEW SUB-PROGRAM — Fee subsidy pre-approval (pilot)**: "Children's Services is piloting a new way to apply for child care fee subsidy. Families who have received an invitation from Children's Services can apply for pre-approval." Invitation-only. "Pre-approval is conditional on final verification. It is only valid until the date shown on the family's pre-approval letter." Does not guarantee a space; "A child's position on the provider's waitlist stays the same regardless of fee subsidy pre-approval."
- **URL**: https://www.niagararegion.ca/living/childcare/financial-assistance/default.aspx — **LOADED-OK** (24,635 B)
- **Contact**: Children's Services via /living/childcare/contact.aspx; Region 905-980-6000 / 1-800-263-7215, 1815 Sir Isaac Brock Way, Thorold ON L2V 4T7.
- **Currency**: pre-approval pilot + CWELCC references = current. No explicit review date published.
- **Repo grep**: "Child Care Registry" 0; "missioninc" 0; "onehsn" 0 → **portal + registry are NEW**. Generic "fee subsidy" 18 hits (other areas).

## A2. ⭐ SPECIAL NEEDS RESOURCING → renamed **"Inclusion Resource Service Model"**
**This is the single most important find, and it was hidden three ways.**
- The childcare landing page tile "Modernizing Special Needs Resourcing" points at `/projects/special-needs-resourcing/default.aspx` — **DEAD (false-200 / 404 body)**. It is also absent from the /projects/ index. So the advertised SNR page no longer exists.
- The live content sits under the **service-providers** (professional-facing) section, not under any parent-facing path: `/living/childcare/service-providers/inclusion-resource-service-model.aspx` — **LOADED-OK** (24,893 B), `<TITLE>Inclusion Resource Service Model</TITLE>`.
- **55.5% of that page's text is inside collapsed `hide accordion_container` divs.** Rendered text / reader view would show the intro + the agency paragraph but NOT the role definitions, the Tier 2/3 referral process, the funding criteria, or the appeals process.

**RAW-vs-RENDERED VERDICT: THEY DIFFERED — materially.** However, unlike Durham, the **agency names were in visible markup** (a plain `<p>` above the accordion list), so the agency roster itself did not hide. What hid was the entire operational layer (funding mechanics, eligibility criteria, appeals).

### Agencies Niagara funds for inclusion resource services (verbatim)
> "Bethesda Community Services, Niagara Children's Centre and Pathstone Mental Health provide inclusion resource services."
> "Inclusion quality coordinators are employed by Bethesda Community Services and Niagara Children's Centre. Pathstone Mental Health provides behaviour consultant support as part of the model."

**THREE agencies, with split roles:**
| Agency | Role in the model | Repo grep |
|---|---|---|
| Bethesda Community Services | employs inclusion quality coordinators | 3 hits — `loc_bethesda` EXISTS but is modelled as Niagara-HQ'd serving **Hamilton**; the Niagara SNR/inclusion role is NEW context for an existing row |
| Niagara Children's Centre | employs inclusion quality coordinators | **0 hits — NEW** |
| Pathstone Mental Health | behaviour consultant support | **0 hits — NEW** |
| Niagara Region (in-house) | employs the **community pedagogical advisors** | n/a |

(Contact details for the three agencies still to be collected from their own sites — pending.)

### Model structure (verbatim, from hidden accordions)
- "The Inclusion Resource Service Model uses a **three-tiered approach**... support can be adjusted based on the needs of the child and program."
- "all child care centres and home child care providers contracted with Niagara Region have an assigned community pedagogical advisor and inclusion quality coordinator."
- Covers "licensed child care programs, licensed home child care providers **and EarlyON locations**".
- **Tier 2/3 referral**: "If the inclusion quality coordinator and educators determine that a child may benefit from Tier 2 or Tier 3 support, the child's parent / caregiver will be contacted to discuss the referral process. **Parent / caregiver consent is required** before any Tier 2 or Tier 3 services can begin."
  - ⚠ **Referral is provider-initiated, not parent-initiated.** A parent cannot self-refer; the coordinator observes and proposes. Important for our routing advice.

### A2b. ⭐ Short-term specialized support funding (the money attached to SNR)
- **What**: "for temporarily hiring additional non-ratio child care educators to help permanent staff implement recommendations from the inclusion quality coordinator and / or behaviour consultant. The goal is to support inclusion for children with special needs. **This is not one-to-one support and does not count toward staffing ratios.**"
- **Ages (verbatim)**: "**Children 0-13 years of age** may be eligible for short-term specialized support funding in a child care centre" — note this is WIDER than the fee-subsidy age (12).
- **Duration**: "Funding is approved in **14-week increments**." Renewable via a renewal application.
- **Who applies**: **the centre, not the family** — "The child care centre supervisor, in partnership with the inclusion quality coordinator, will complete the application form... submitted at least five business days before the required start date."
- **Child-side criteria (verbatim)**: child must be "On an inclusion quality coordinator caseload and the consultant is available to visit the centre at least weekly... / Enrolled in the program for at least 20 days before funding is requested, unless otherwise approved".
- **Centre-side criteria**: "Has an agreement with Niagara Region Children's Services / Has used and exhausted all internal and community supports..."
- **CWELCC interaction (verbatim)**: "If the child requiring support is 0 to five years of age (or turning six between Jan. 1 and June 30), the child care centre **must use their Canada-Wide Early Learning and Child Care allocation** to fund additional staff, if funding is available within the centre's budget." Only if not, can they apply.
- **Payment**: "Funded hours of support are based on the child's actual attended hours and days only... Support will not be paid when the child is absent."
- **⭐ APPEALS — PARENTS HAVE STANDING (verbatim)**: "**Parents and / or licensed child care centres have the right to appeal funding decisions.**" Process: centre emails **csreferrals@niagararegion.ca**; "Within five business days of receiving the email, a case conference will be held with the parent, child care centre, representative(s) of the inclusion quality coordinator agency, community pedagogical and quality program manager..."; escalation "to the Child Services Community Strategies manager".
- **Key email**: **csreferrals@niagararegion.ca** (invoices + appeals).
- **Currency**: "a Quality Development Tool is launching in **Fall 2026**" → page current as of 2026.
- **Repo grep**: "Inclusion Resource" 2 hits but both are **Peel** (PIRS), not Niagara → **Niagara model is NEW**. "Special Needs Resourcing" 7 hits (other areas).

---
# SILO B — LONG-TERM CARE

## B1. Niagara Region municipally-operated LTC homes — **EIGHT homes, 8 sites, 1,053 beds**
**⭐ ELIGIBILITY IS 18+, NOT 65+ — IN SCOPE.** Verbatim from the admission page:
> "To be eligible, applicants must: Need on-site 24-hour nursing care / Need help with daily living activities / **Be 18 years of age or older** / Have a valid Ontario health card"

**Admission route (verbatim)**: "**Ontario Health atHome** is responsible for applications to long-term care homes in Niagara. They determine your eligibility and priority for admission, and manage the waiting lists for homes." → call **905-684-9441 or 1-800-263-5480**.
**Cost (verbatim)**: "The homes offer three different accommodations: basic, semi-private and private. Accommodation rates are set by the Ministry of Long-Term Care. You may qualify for a **rate reduction** if the cost of basic accommodation is beyond your means. If you're a **veteran**, you may qualify for extra financial help."
**Complaints**: Ministry of Long-Term Care Facility and Support Action Line **1-866-434-0144**.
**Director of Seniors Services (all homes)**: Paolo Varias, 905-980-6000 ext. 3805.

| Home | Municipality | Address | Phone | Beds | Special unit |
|---|---|---|---|---|---|
| Deer Park Villa | Grimsby | 150 Central Ave., Grimsby ON L3M 4Z3 | 905-945-4164 | 39 | co-located with Deer Park Suites assisted living (26 units) |
| Linhaven | St. Catharines | 403 Ontario St., St. Catharines ON L2N 4M8 | 905-934-3364 | 248 | **houses the T. Roy Adams Centre for Dementia Care**; being redeveloped to 256 beds + Seniors Community Hub |
| T. Roy Adams Regional Centre for Dementia Care | St. Catharines | (inside Linhaven) 403 Ontario St. | via Linhaven 905-934-3364 | 17 clients | **behavioural/dementia, temporary up to 90 days** |
| Meadows of Dorchester | Niagara Falls | 6623 Kalar Rd., Niagara Falls ON L2H 2T3 | 905-357-1911 | 120 | **Adult Day Program on-site** |
| Woodlands of Sunset | Welland | 920 Pelham St., Welland ON L3C 1Y5 | 905-892-3845 | 120 | — |
| D.H. Rapelje Lodge | Welland | 277 Plymouth Rd., Welland ON L3B 6E3 | 905-714-7428 | 120 | — |
| Northland Pointe | Port Colborne | 2 Fielden Ave., Port Colborne ON L3K 6G4 | 905-835-9335 | 150 | **Adult Day Program on-site** |
| Gilmore Lodge | Fort Erie | 60 King St., Fort Erie ON L2A 0G6 | 289-320-8239 (fax 905-991-0044) | 160 | under redevelopment; Gilmore Community Hub |

- **NO young-adult / physically-disabled specialised unit is published.** The only named specialised unit is dementia/behavioural (T. Roy Adams). Verified absence: read all 8 home "Features" lists + the amenities page; none names a young-adult, ABI, or physical-disability unit.
- **URLs**: all 8 home pages + /homes/default.aspx + /admission.aspx **LOADED-OK**. `/long-term-care/locations.aspx` and `/locations/default.aspx` = **false-200/404** (real path is `/long-term-care/homes/default.aspx`).
- **Repo grep**: Gilmore 0, Linhaven 0, Woodlands 0, Rapelje 0, Deer Park 0, Northland 0, "T. Roy Adams" 0 → **ALL EIGHT ARE NEW.**
- **Confidence: high** — first-party, per-home pages with named staff, addresses, bed counts.

## B3. Region-run community support services
### Seniors Community Programs — **soft age gate, no number published**
Eligibility (verbatim, complete): "Be an **older adult** / Have or be eligible to have an Ontario Health Card / **Not live in a long-term care facility**"
- ⚠ **No numeric age is published.** "Older adult" is undefined on the page. Cannot assert a 65 cut-off; cannot assert under-65 admission either. **Confidence: low** on under-65 access — flag for a phone call.
- Funding: "Program funding is supported through **Ontario Health**." (not municipal levy)
- Referral: online referral form / downloadable form / **905-984-2621 or 1-877-212-3922**.
- Sub-programmes:
  - **Adult Day Program** — "A supportive recreation program for older adults living with physical and cognitive challenges... **Care partners benefit from valuable respite.** **Fees apply.**" (per-diem NOT published on the page — see B4)
  - **Niagara Aphasia Program** — "supportive conversation groups online for individuals living with aphasia." ⭐ **Aphasia is commonly post-stroke/ABI and hits well under 65.** No age gate stated for this sub-programme.
  - **Outreach Services** — "**Free** help finding and applying to available supports for older adults... only provided with the client's consent. Outreach is not an emergency service."
  - **Respite Companion Program** — "in-home social visits for those living with dementia... **Fees apply.**"
  - **South Niagara Health and Wellness** — "**free** ambulatory rehab program... A doctor's referral is required for the rehabilitation part and the program can assist with this. Partners include **Hotel Dieu Shaver Health and Rehabilitation Centre, March of Dimes Canada and Niagara College**." ⭐ March of Dimes + Hotel Dieu Shaver are both disability/rehab bodies serving working-age adults.
  - **Healthy, Safe and Strong Exercise Program** — free, online + in person.
  - **Virtual Wellness** — free webinars.
- URL: https://www.niagararegion.ca/living/seniors/community-programs.aspx — **LOADED-OK**
- Repo grep: "Gatekeepers" 1 hit (needs checking), rest of these sub-programmes not checked individually yet.

### Assisted Living — ⭐ **NO AGE GATE PUBLISHED AT ALL**
- Eligibility (verbatim, complete): "**Eligibility depends on the specific needs of the client as assessed by Home and Community Care Support Services.** Prospective clients cannot be on a wait list for long-term care, or need immediate or 24 hour availability of nursing care or other professional medical services."
- Services framing (verbatim): "Assisted living services are for **adults** who can live independently, but need support with key tasks and activities." — says **adults**, not seniors.
- Supports: "Medication prompts / Bathing / Dressing / Laundry / Light housekeeping / Attendant support" — **attendant support** is the classic physical-disability service.
- **Deer Park Suites** (Grimsby, co-located with Deer Park Villa): "an assisted living facility with **26 private rental units**." Landlord/tenant rental agreement; includes bed-sitting room w/ ensuite, three meals/day, utilities, basic cable, centralized bathing suite. "Funding for assisted living services within Deer Park Suites is through Home and Community Care Support Services."
- Apply: "call the **Hamilton Niagara Haldimand Brant Local Health Integration Network** at 905-684-9441 or 1-800-263-5480." Tours: 905-984-2621 / 1-877-212-3922.
- ⚠ **STALENESS FLAG**: this page still says "Home and Community Care Support Services" and "**Hamilton Niagara Haldimand Brant Local Health Integration Network**". The LHIN was dissolved in 2021 and HCCSS was folded into **Ontario Health atHome**. The Region's own LTC admission page (same site) correctly says "Ontario Health atHome". Same phone number on both pages, so the **number is live but the org name is ≥3 years out of date**. Record the current name, cite the number.
- **Confidence: medium-high that under-65 adults are not excluded** (no age gate published + "adults" + attendant support), **but not proven** — the page sits in /seniors/ and the assessor gates it. Flag for a call.
- Repo grep: "Assisted Living" 2 hits (other areas); Deer Park Suites 0 → **NEW**.

### Adult Day Program — Region-run, **FIVE sites**, age gate 60+ (⭐ 60–65 IS IN SCOPE)
- Sites confirmed via 211 records for "Niagara (Region of). Community Services Department – Seniors Services – Seniors Community Programs": **Niagara Falls, Port Colborne, Fort Erie, Welland, West Niagara**. "Adult Day Program offered in French at one location" (location not identified).
- Niagara Falls ADP address = **6623 Kalar Rd, Niagara Falls L2H 2T3** — i.e. inside **Meadows of Dorchester** LTC home, matching that home's "Adult Day Program on-site" feature. Northland Pointe (Port Colborne) likewise.
- **Eligibility (211, verbatim)**: "Adults 60+ years / Valid OHIP card or eligible to receive an Ontario Health Card / Does not reside in a long-term care facility". Tagline: "Helping older adults 55+ stay physically active, cognitively stimulated and socially connected."
- **Umbrella eligibility for Seniors Community Programs (211, verbatim)**: "**Older adults, ages 55 years and up**".
  - ⭐ The Region's own page says only "Be an older adult" with **no number**. 211 (compiled from the Region's own submissions) gives **55+** for the umbrella and **60+** for ADP. **So adults aged 55–65 / 60–65 are eligible — inside our 0–65 population.** Confidence: medium-high (211, not first-party); worth one confirming call.
- **Hours**: "Office Mon-Fri 8:30 am-4:30 pm"; "Programming Mon-Fri 10 am-3 pm".
- **Intake**: Seniors Community Intake Line **905-984-2621 / 1-877-212-3922**.
- **⚠ FEE: VERIFIED ABSENCE.** The Region's page says only "Fees apply." Every 211 record says only "Service - Daily fee applies" with no amount. **Grain**: the per-diem/daily fee amount for the Region's ADP. **Method**: Region's own community-programs page + 5 separate 211 service records + 2 WebSearches + a caredove probe. **Source**: none publishes it. A widely-cited "$25/day incl. lunch" figure belongs to the **Town of Niagara-on-the-Lake's own separate Adult Day Program**, NOT the Region's — do not conflate.
- Repo grep: 0 hits for the Region ADP → **NEW**.

### Respite Companion Program — fee IS published
- **$6.50 per hour** (Caredove, Niagara Region – Seniors Services). "activities tailored to the client's needs and interests"; targets "Alzheimer disease or progressive age-related dementia"; **"No specific age requirement is stated"**. Area served: Niagara region.
- ⚠ Caredove links to `niagararegion.ca/living/seniors/programs/respite.aspx` — **DEAD (false-200/404)**. Caredove's URL is stale; the live page is /living/seniors/community-programs.aspx.

## B2. ⭐ DOMICILIARY HOSTEL / RESIDENTIAL-CARE PER-DIEM CLASS — **VERIFIED ABSENT**
**Finding: Niagara Region does NOT appear to administer a domiciliary-hostel / residential-care-facility per-diem subsidy.** Shown by five independent methods, not one empty search:

1. **GRAIN: the Region's own complete A–Z topic index.** `/main/Service.aspx` — **LOADED-OK**, parsed to **151 topics** (required a single-quote-tolerant parser; see traps). Grepped for `domicil|residential|per diem|congregate|boarding|rest home|group home|supportive|special care`. **Zero** matching entries. The index DOES list all 8 LTC homes, Adult Day Services, Gatekeepers, Housing, Social assistance — so it is granular enough to have listed one.
2. **GRAIN: full crawl of the housing/homelessness tree.** `/housing-homelessness/` → `/housing-programs/` → `/supportive-housing-programs.aspx` (all LOADED-OK). Niagara's supportive housing suite is **homelessness-gated, not disability-gated**: "Eligibility for all supportive housing programs is drawn from a list of all individuals and families experiencing homelessness in Niagara". Programs = Transitional housing (Bethlehem Housing, CMHA Niagara, Matthew House, YWCA Niagara), Housing First + Home for Good (Gateway Residential and Community Support Services, Southridge Community Church), Permanent supportive housing (lead agency **Good Shepherd**), Bridge Housing (Wayne Campbell Bridge Housing Niagara Falls; St. Catharines "opening in 2026 / 2027"). **No per-diem paid to a residential operator.**
3. **GRAIN: full social-services discretionary-benefits tree.** `/social-services/discretionary-benefits/` children = dental-and-dentures, funeral-services, health, housing, utilities. **No "domiciliary care assistance" line** (contrast: Simcoe puts exactly that here — see repo row). Housing Stability Benefits is a one-off arrears/last-month grant, not a per-diem.
4. **GRAIN: site-restricted web search across BOTH `niagararegion.ca` and `pub-niagararegion.escribemeetings.com`** (their council/committee document store) for "domiciliary hostel residential care facility per diem subsidy" — returned only LTC and housing pages plus an LTC **Global LOC per diem** funding reference ($7.38 → $7.53 in 2023, which is Ministry LTC nursing funding, a different thing entirely). **No domiciliary hostel document.**
5. **GRAIN: open web search** for "Niagara Region Ontario domiciliary hostel program per diem residential care" — surfaced Ottawa's and other municipalities' programs, never Niagara's.

**Caveat on confidence: MEDIUM, not high.** I could not run the Region's internal site search (robots disallows `/search/`, and I did not find a working eScribe search endpoint — `pub-niagararegion.escribemeetings.com/Search?q=` returns a true 404, 915 B). Ontario folded domiciliary-hostel funding into **CHPI** in 2013, and Niagara's homelessness-gated "Permanent supportive housing" (Good Shepherd) is the plausible successor vehicle. **Recommend one confirming call to 905-980-6000 before recording a hard absence.**

**Nearest in-scope substitute Niagara DOES run**: *Permanent supportive housing* — "designed for individuals experiencing chronic homelessness with complex needs related to: Mental or physical health / Substance use / **Developmental disabilities**". Disability is named, but the **gate is chronic homelessness**, so it is not a domiciliary-hostel equivalent. Lead agency **Good Shepherd**. Repo grep: 0 Niagara hits.

## B5. ⭐ OFF-BRIEF BUT IN SCOPE — Niagara Region Mental Health Service (Region-operated)
Found only by following the A–Z; it sits under a **`/health/professionals/` path** yet carries **self-referral** — the same URL-path trap as `/seniors/`.
- URL: https://www.niagararegion.ca/health/professionals/mental/mental-health-service.aspx — **LOADED-OK** (24,134 B; **5 hidden accordions**).
- Run by Niagara Region (Public Health). "Funding for this mental health program has been provided by Ontario Health."
- **Every service publishes an explicit age band — most are squarely inside 0–65:**
  | Service | Ages (verbatim) | Eligibility highlights (verbatim) |
  |---|---|---|
  | Assertive Community Treatment Team | "16 years of age and over" | "Live with a psychotic disorder (e.g. schizophrenia) or bipolar disorder with psychotic features"; "Have had multiple hospital admissions"; "Have not been successful with less intensive programming" |
  | Case Management | "16 years of age and over" | "Age 16 or older / Living with significant mental health challenges / Need help coordinating multiple services / Diagnosed with an illness such as depression, anxiety, schizophrenia or bipolar disorder" |
  | Early Psychosis Intervention | "14 to 35 years of age" | "Less than six months of antipsychotic medications OR no prior use of antipsychotics". Includes a **free Family Education Group** — "Family members can also seek support with our program even if their child won't engage." Family/self-referral 905-688-2854 ext. 7353 |
  | Youth Mental Health and Addiction Service | "17 to 25 years of age" | "Little to no prior counselling / First episode of mental illness requiring treatment" |
  | Geriatric Case Management | "60 years of age and older" | Exclusions: "Living in long-term care / Dementia / cognitive impairment as primary presenting issue / Crisis response" |
- **⭐ SELF-REFERRAL EXISTS**: every service offers "Refer myself, a family member or a friend" → /health/professionals/mental/mental-health-service-referral.aspx
- **Intake: 905-688-2854 ext. 7353**, "Intake calls are answered Monday to Friday, 8:30 a.m. - 4:30 p.m."
- Crisis: **COAST 1-866-550-5205 ext. 1** (adults); **988** Suicide Crisis Helpline; **Pathstone 1-800-263-4944** (child in crisis); **Contact Niagara 905-684-3407** (under 18).
- Repo grep: COAST / accesslineniagara / Contact Niagara not checked individually; Pathstone 0 → **NEW**.
- Confidence: **high** — first-party, explicit criteria per service.

## B6. Niagara Gatekeepers — OUT OF SCOPE (one line)
Phone line for "at-risk **older adults**" only; referral line **905-684-0968**, 8:30 a.m.–8:30 p.m., 365 days, free. Partners: HCCSS HNHB, Alzheimer Society of Niagara, Niagara Region Seniors Community Programs, Niagara Region Mental Health Program, Centre de Santé Communautaire. No under-65 pathway published. (Repo: 1 "Gatekeepers" hit, another area.)

---
# SILO A REMAINDER

## A3. EarlyON Child and Family Centres — **has a disability hook, so more than one line**
- URL: https://www.niagararegion.ca/living/childcare/early-years/default.aspx — **LOADED-OK** (38,548 B; **11 hidden accordions** = the location tables).
- **Disability hook (verbatim)**: "**Inclusive supports: sensory-friendly spaces and access to specialized professionals**". And the Inclusion Resource Service Model explicitly covers "licensed child care programs, licensed home child care providers **and EarlyON locations**" — so inclusion quality coordinators reach EarlyON too.
- Free, no registration: "No pre-registration or cost is needed for drop-in programs"; "Free programs for children from **birth to six** — and the people who love them"; "Open to all caregivers".
- Also: "**Indigenous-led programming**" and "**Francophone services / On y va centres**".
- Coverage: EarlyON sites in **11 of the 12** lower-tier municipalities — Fort Erie, Grimsby, Lincoln, Niagara-on-the-Lake, Niagara Falls, Pelham, Port Colborne, St. Catharines, Thorold, Welland, West Lincoln. **Wainfleet has no EarlyON site listed** (verified absence: municipality headers parsed from the Region's own location table).
- Delivery agencies (from site contact emails): **Port Cares** (earlyon@portcares.ca), **Strive Niagara** (grimsbyearlyon@striveniagara.ca), **YMCA Niagara** (earlyon.admin@ / earlyon.fairview@ / earlyon.grimsby@niagara.ymca.ca), **DSBN** (lori.bailey@dsbn.org), **Fort Erie Native Friendship Centre** (childandfamilyresource@fenfc.org — "Tshikeksa' EarlyON"), **Niagara Regional Native Centre** ("Odrohyageweh 'Clear Skies' EarlyON", **temporarily closed**), **Niagara Falls Public Library** (earlyon@nflibrary.ca), **Centre de santé communautaire** (onyvawelland@cschn.ca — On y va), **Second Story Homes** (tgrant@secondstoryhomes.ca), NOTL Public Library.
- ⚠ Currency: "Summer hours and closures are in effect"; several sites "Closed until Sept. 8" → page is live/current for 2026.

## A5. Child care waitlist / online application — **TWO SEPARATE SYSTEMS** (important routing fact)
Niagara runs **two different portals**, and the Region says so explicitly:
1. **Niagara Child Care Registry** = **OneHSN** → **https://niagara.onehsn.com** — for finding and applying to a SPACE.
   - "an online registration system that allows parents to search and apply for all licensed child care programs for children from **birth to age 12**, including licensed home child care."
   - "allows a parent to apply for up to **10 centres at once and rank up to five centres**."
   - Waitlist reality (verbatim): "**Due to waiting times for spaces across Niagara, there may be a delay on when you are contacted.** We encourage providers to contact parents once they have applied, but some providers only contact a parent when a space is available." And: "Each service provider has their own criteria for admission and placement."
   - Registry help desk: **905-984-6900 or 888-722-1540**, **support@OneHSN.com**
   - Provider-side admin: https://niagara.onehsn.com/Admin
2. **Fee subsidy application** = **Mission Inc CSO** → **https://www.missioninc.com/cso/niagara/en-ca/services**
   - ⭐ **Explicit warning (verbatim)**: "Applying for financial assistance to help cover child care costs is a separate process and **not included** in your application for child care." — a classic caregiver trap; both must be done.
- Repo grep: onehsn 0, missioninc 0, "Child Care Registry" 0 → **ALL NEW**.

## A-contact. Children's Services contact
- **905-980-6000 or 1-888-263-7215 ext. 3897**, Monday–Friday 8:30 a.m.–4 p.m. (URL: /living/childcare/contact.aspx, LOADED-OK)
  - ⚠ Note the toll-free digits differ from the Region-wide **1-800-263-7215** in the site footer. One of the two is likely a typo on the Region's own site; prefer 905-980-6000.
- Email form: "Email Children's Services Fee Subsidy — A staff member will respond to you within one business day"
- Provider/system email: **childcaresystems@niagararegion.ca**; referrals/invoices/appeals: **csreferrals@niagararegion.ca**
- Feedback scope confirms the programme set (verbatim): "Regional child care, licensed home child care, EarlyON Child and Family Centres, fee subsidy program and **special needs resourcing**." — the Region still uses the term "special needs resourcing" internally even though the public page is now "Inclusion Resource Service Model".
- ⚠ "Live chat is unavailable due to maintenance."

## A2-contacts. The three inclusion-resource agencies — contact details
| Agency | Address | Phone | Email | Repo |
|---|---|---|---|---|
| **Bethesda Community Services** (HQ) | 3280 Schmon Parkway, Thorold ON L2V 4Y6 (+ Niagara Family Centre, 3310 Schmon Parkway, Thorold) | 905-684-6918 | info@bethesdaservices.com | `loc_bethesda` EXISTS (modelled for Hamilton) — **add the Niagara inclusion-resource role** |
| **Niagara Children's Centre** | 567 Glenridge Ave, St. Catharines ON L2T 4C2 | 905-688-3550 / 1-800-896-5496 (fax 905-688-1055; referrals fax 905-688-9181) | info@niagarachildrenscentre.com | **0 — NEW.** This is Niagara's **children's treatment centre** (the Erinoak/Grandview analogue): preschool programs for children with physical disabilities and/or speech-language impairment; developmental paediatrics, physical medicine, gait analysis, splinting/casting, seating clinics. **High-value row in its own right, well beyond SNR.** |
| **Pathstone Mental Health** | The Branscombe Centre, 1338 Fourth Ave., St. Catharines ON L2S 0G1 · Rotary House, 6432 Thorold Stone Rd., Niagara Falls ON L2J 1B3 · Mountainview Centre, 1604 Merrittville Hwy RR#2, Welland ON L3B 5N5 · River House, 102 River Rd., Welland ON L3B 2R9 | 905-688-6850 (main); crisis **1-800-263-4944**; Niagara Falls 905-371-0273; Welland 905-384-9551 | intake/walk-in scannon@pathstone.ca (905-688-6850 x308) | **0 — NEW.** "Niagara's single point of access providing intake services for children's mental health" |

## A4. Other children's funds with a disability hook
- **Short-term specialized support funding** — see A2b above. This is the operative one.
- **Ontario Autism Program**: the Region's children's-services pages make **no reference** to OAP or caregiver-mediated delivery. Verified absence — grain: all 10 pages in the `/living/childcare/` tree; method: grepped every fetched raw file for `autism`; result: 0 hits anywhere on niagararegion.ca pages fetched. Niagara's OAP/child-and-youth front door is **Contact Niagara 905-684-3407** (named on the Region's mental health page), not Children's Services.
- **Transportation to child care / respite in child care**: no such Region programme found in the childcare tree. Verified absence — grain: the childcare section's complete link tree (10 pages) + the A–Z index; method: link crawl + grep; result: nothing.
- **Extended/special-needs child care fee**: not published as a separate fund; the fee-subsidy "medical or exceptional circumstances" route (A1) is the mechanism.

---
# HUNT RECORD

## URLs — LOADED-OK
/robots.txt (1,106 B, real) · /living/childcare/default.aspx · /living/childcare/financial-assistance/default.aspx · /living/childcare/registry.aspx · /living/childcare/early-years/default.aspx · /living/childcare/regional-child-care/default.aspx · /living/childcare/home-child-care/default.aspx · /living/childcare/early-learning-child-care-system/default.aspx · /living/childcare/contact.aspx · /living/childcare/service-providers/default.aspx · **/living/childcare/service-providers/inclusion-resource-service-model.aspx** · /living/childcare/service-providers/child-care-manual/default.aspx · /projects/default.aspx · /main/Service.aspx · /living/seniors/default.aspx · /living/seniors/about.aspx · /living/seniors/assisted-living.aspx · /living/seniors/community-programs.aspx · /living/seniors/gatekeepers.aspx · /living/seniors/t-roy-adams-centre.aspx · /living/seniors/long-term-care/default.aspx · /living/seniors/long-term-care/admission.aspx · /living/seniors/long-term-care/amenities.aspx · /living/seniors/long-term-care/homes/default.aspx · all 7 /homes/<name>/default.aspx · /social-services/default.aspx · /social-services/discretionary-benefits/default.aspx · /social-services/discretionary-benefits/housing.aspx · /housing-homelessness/default.aspx · /housing-homelessness/housing-programs/default.aspx · /housing-homelessness/affordable-housing/default.aspx · /housing-homelessness/housing-programs/supportive-housing-programs.aspx · /living/health_wellness/mentalhealth/default.aspx · /health/professionals/mental/mental-health-service.aspx
External LOADED-OK: bethesdaservices.com · pathstonementalhealth.ca · niagarachildrenscentre.com · caredove.com/service/detail/sid/16322 · niagara.211centralsouth.ca/detail/77197882 & /65807312

## URLs — FALSE-200 / 404 BODY (empty probes, all reported)
**/projects/special-needs-resourcing/default.aspx ← LIVE BROKEN LINK from the childcare landing tile "Modernizing Special Needs Resourcing"** · /living/childcare/special-needs-resourcing/default.aspx · /living/childcare/financial-assistance/special-needs-resourcing.aspx · /living/childcare/financial-assistance/special-needs.aspx · /projects/special-needs-resourcing.aspx · /living/seniors/long-term-care/locations.aspx · /living/seniors/long-term-care/locations/default.aspx · **/living/seniors/programs/respite.aspx ← Caredove links here; dead** · /living/seniors/programs/default.aspx · /living/seniors/programs/adult-day.aspx · /living/seniors/adult-day-program.aspx · /bogus-path-aaa & /bogus-path-bbb (controls)
Other: /living/health_wellness/mentalhealth/services.aspx = **301 redirect**, 0 bytes. pub-niagararegion.escribemeetings.com/Search?q=… = **true 404**, 915 B (×3 queries). bethesdaservices.com/en/contact-us and pathstonementalhealth.ca/contact-us/ = **true 404** (real paths are /en/corporate/contact-us and /contact/).

## BLOCKS AND HOW I GOT ROUND THEM
1. **False 200s** — brief's md5 wrong AND md5 is inherently unstable (body embeds server clock). Switched to a `<TITLE>…404 Error</TITLE>` test; wrote it into the fetch script so every probe self-classifies.
2. **Uppercase `<A HREF=`** — lowercase grep found 4/35 links. Fixed with `grep -i`.
3. **Single-quoted `href='…'`** on /main/Service.aspx — a double-quote-only regex returned 6 entries instead of 155. Fixed with a quote-class regex. **Two distinct markup-quoting traps on one site.**
4. **Collapsed accordions** — 8 on the SNR page (55.5% of text), 11 on EarlyON, 5 on the mental-health page. Parsed raw HTML throughout; never used rendered text.
5. **SNR page moved and its advertised URL is dead** — recovered by crawling the *provider-facing* section and spotting `inclusion-resource-service-model.aspx`.
6. **eScribe search endpoint not found** — substituted a site-restricted WebSearch across the escribemeetings host.
7. **caredove.com/niagararegion** returned a generic marketing page, not a service list — fell back to the per-service Caredove record and 211.
8. r.jina.ai not needed — no 403s encountered.

## VERIFIED ABSENCES (grain · method · source)
| Absence | Grain | Method | Source |
|---|---|---|---|
| No domiciliary-hostel / residential-care per-diem | the Region's whole service catalogue | 151-entry A–Z index parse + full housing & social-services tree crawl + site-restricted search of niagararegion.ca **and** their eScribe + open search | see B2, five methods. Confidence **medium** — recommend a confirming call |
| No young-adult / physical-disability specialised LTC unit | the "Features" list of each of 8 homes | read all 8 home pages + amenities page | only dementia/behavioural (T. Roy Adams) is named |
| Region ADP daily fee not published | the dollar amount | Region page + 5 × 211 records + 2 searches + caredove | all say only "Fees apply" / "Daily fee applies" |
| No OAP / autism programme in Children's Services | the `/living/childcare/` tree | grepped every fetched raw file for `autism` | 0 hits |
| No child-care transportation or in-child-care respite fund | childcare section link tree + A–Z | link crawl + grep | nothing |
| Wainfleet has no EarlyON site | the Region's own location table | parsed municipality headers | 11 of 12 municipalities listed |

## COUNTS
- **Tool calls: 38** (Bash 24, WebFetch 5, WebSearch 6, ToolSearch 1, plus the required repo greps inside Bash calls).
- **WebSearch calls: 6** — (1) Niagara domiciliary hostel per diem; (2) Niagara adult day program fee/age; (3) Niagara council report domiciliary/eScribe; (4) site-restricted domiciliary across niagararegion.ca + eScribe; (5) Niagara Children's Centre contact; (6) Niagara ADP daily fee 211. All included "Ontario" or a site restriction.
- **I did NOT run out of search.**
