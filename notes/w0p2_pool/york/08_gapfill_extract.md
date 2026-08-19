# York W0P2 — STRUCTURED EXTRACT of the 08-GAPFILL file family
Source files: `08_gapfill.md` · `08_gapfill_hunt.md` · `08_sub_a_grants.md` (sub-agent A).
Shape copied from `notes/w0p2_pool/01_municipal_extract.md`.
Judged ALREADY_CARRIED against `00_inventory_york.md`. No cross-family dedup attempted — several
records deliberately overlap finder 05 and the orchestrator's browser pass and say so.

---

### 1. York Region Adult Day Programs (ABI · Aphasia · The Meeting Place · The Club · Keswick)
KIND: program
CATCHMENT: York Region; two sites only — Maple Health Centre, 10424 Keele Street, City of Vaughan, and 43 The Queensway North, Keswick, Town of Georgina. Nothing in Markham, Richmond Hill, Newmarket or Aurora.
DISABILITY_HOOK: "York Region's Adult Day Programs are for individuals who are 18 years or older"; ABI Program — "For adults 18 years and older, living with the effects of an acquired brain injury."; Aphasia Program — "For adults 18 years and older living with aphasia or related communication disorders."; The Club — "For adults over the age of 18 who live with enhanced cognitive impairments and physical disabilities, socially isolated"; The Meeting Place — "For adults over the age of 18 with (including Alzheimer's disease) and other cognitive impairments." Framed as caregiver respite: "offer caregivers support and respite."
AGES: 18+, no published ceiling
COST: "Each program has a daily fee for service. Subsidies are available for qualified participants upon intake to the program." — NO fee amount and NO subsidy criteria published (NO-ELIGIBILITY-PROSE on the subsidy)
ROUTE: referral ONLY, via Ontario Health atHome Support Services 1-888-470-2222 — a family cannot self-refer. Full test: referred by OH atHome · valid Ontario health card · "Live in a community setting" · "Can adhere to our procedures for medication reminders" · "Would benefit from socially interacting with others". NAMED EXCLUSIONS: not eligible if requiring "Two-person transfers"; "Extensive assistance with personal care (e.g., changing incontinence products, personal cleansing during toileting, consistent one-on-one support requirements, assistance with eating etc.)"; "Management of severe disinhibited behaviours or disruptive agitation"; behaviours "threatening to other clients or staff". "The use of restraints and isolation are not allowed within the Adult Day Programs."
URLS: https://www.york.ca/health/seniors-services/adult-day-programs — LOADED-OK (curl + browser UA; reached by enumerating york.ca's sitemap, not by search)
CONTACT: Christina Burns, 1-877-464-9675 ext. 76079, Mon–Fri 8:30–4:30; referrals 1-888-470-2222
CURRENCY_EVIDENCE: live per-stream weekday schedules; named current staff contact; linked "Adult Day Programs – Bill of Rights" and "Adult Day Programs – Brochure"; corroborated by the Council report title "Keswick Adult Day Program Landscaping Renewal" in the enumerated 2024–2026 agenda index
FINDER_CONFIDENCE: high (fee and subsidy figures: absent)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A Region-operated 18+ day program with dedicated ACQUIRED BRAIN INJURY and APHASIA streams — two categories with zero York coverage in Antonio — filed under a `/seniors-services/` URL that both a seniors filter and a disability filter would drop. Waitlist has a published virtual fallback. Fee/subsidy → PHONE.
SOURCE_SECTION: 08_gapfill.md — "BONUS FINDS FROM THE SITEMAP ENUMERATION"

### 2. Funerals, Burials and Cremations — York Region (Ontario Works discretionary benefit)
KIND: program
CATCHMENT: York Region residents; burial outside York is paid only "within a neighbouring municipality (Peel, Durham, Simcoe, and City of Toronto)"
DISABILITY_HOOK: "This benefit is available for those who pass away while receiving assistance from Ontario Works (OW), Ontario Disability Support Program (ODSP) or/and Assistance for Children with Severe Disabilities (ACSD), as well as for deceased York Region residents who do not have enough money in their estate to cover funeral expenses and are determined eligible for assistance."
AGES: all ages — child and stillborn rates are separately published
COST: free to the family within caps. Basic/direct-disposition funeral up to $1,770 · Traditional funeral up to $4,270 · Burial up to $1,300 · Cremation up to $620 (all plus applicable taxes). Child: 5–10 yrs $2,120 · 3–4 yrs $1,505 · 1–2 yrs $1,095 · 1–11 months $720 · stillborn $170. Extras: death registration at actual cost · clergy honorarium up to $100 · coroner's cremation authorization at actual cost · transportation $1.20/km beyond 40 km · oversize casket up to $100 · Bereavement Authority of Ontario Consumer Protection Fee $30 (raised to $30 on 2023-07-01).
ROUTE: next of kin calls Access York 1-877-464-9675 BEFORE signing anything → assessed "within 24 business hours" → caseworker sends a Funeral Vendor Approval Form direct to the funeral home/cemetery. "York Region will not assist with the cost if a contract has been signed or service has been provided prior to approval." Exceptional circumstances: "York Region may consider assisting with the cost of the funeral up to 15 days after the service". MAID: "York Region may also assist with the cost of pre-arranged funeral services for Medical Assistance in Dying (MAID) customers if they meet the eligibility requirements."
URLS: https://www.york.ca/resource/funerals-burials-and-cremations-policy — LOADED-OK, 302 → https://www.york.ca/media/96421/download — HTTP 200, application/pdf, 376,916 bytes, 11 pages, extracted with pypdf · https://www.york.ca/support/ontario-works/ontario-works-resources — LOADED-OK (the index page that names it)
CONTACT: York Region 1-877-464-9675, TTY 1-866-512-6228
CURRENCY_EVIDENCE: handbook dated MAY 2025; carries the 2023-07-01 BAO fee change
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills a named gap in the discretionary-benefit menu a prior finder could find no York source for. Explicitly DISCRETIONARY — "The provision of this discretionary benefit… is regulated by the Ontario Works Act" — and therefore, per York's own appeals page, NOT appealable to the Social Benefits Tribunal. Two counter-intuitive traps worth carrying: signing a contract first voids it, and claiming the CPP death benefit delays or reduces it ("York Region is entitled to recover any money paid… from assets/income of the deceased person. For example, bank accounts, Canada Pension Death Benefit or Life Insurance"). Fourth York program keyed on ACSD.
SOURCE_SECTION: 08_gapfill.md — ITEM 3C

### 3. Ontario Works Vision Care Benefit — York Region
KIND: program
CATCHMENT: York Region OW caseload (schedule is the Region's implementation of the MCSS 2014 schedule)
DISABILITY_HOOK: NO EXPLICIT DISABILITY GATE — it is an Ontario Works benefit, in scope on the income-based-with-a-disability-hook route (ODSP recipients are separately covered by ODSP's own vision benefit; York's page names Vision care alongside Dental care, Special diet allowance and the Breast Pump Discretionary Benefit Program). Population hook is functional-vision need: high-index lenses "for those with high refractive corrections (having a dioptric value of 8 dioptres or higher)"; tints "only… when they are prescribed by an Optometrist or Ophthalmologist for medically necessary eye or vision conditions."
AGES: all; children treated differently — "Children may receive new lenses anytime there is a change in prescription."
COST: free within caps. Frame $42.20 · case $2.00 · single-vision CR39 $68.50 / polycarbonate $76.50 · bifocal $94.50 / $123.00 · PALs $205.50 / $243.00 · trifocal $132.00 / $171.00 · prism $27.50 · photochromic $105.00 · re-edging own lenses $20.00 · high-index 1.67 single vision $300.50 / bifocal $388.50 / PALs $461.00. "A client may choose a more expensive frame and pay the difference in cost directly to the supplier." Frequency: "All eligible beneficiaries may receive new lenses and frames every 3 years, when necessary."
ROUTE: "Speak to your Ontario Works team to see if you qualify" (york.ca/support/ontario-works/financial-assistance-and-other-benefits). Early adult replacement requires prescriber attestation or a Significant Change Vision Care Form; the published test is "a change in refractive error of not less than 0.5 diopter to the sphere or cylinder power, or a change in axis equal to or greater than: 20 degrees for a cylinder power of 0.50 diopters or less; 10 degrees for a cylinder power of more than 0.50 diopters but not more than 1.0 diopter; 5 degrees for a cylinder power of more than 1.0 diopter."
URLS: https://www.york.ca/resource/vision-care-fee-schedule-0 — LOADED-OK, 302 → https://www.york.ca/media/108786/download — HTTP 200, application/pdf, 352,659 bytes, 3 pages, pypdf · https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits — LOADED-OK
CONTACT: Access York 1-877-464-9675
CURRENCY_EVIDENCE: currently published in the Region's live Ontario Works Resources index; the fee schedule itself is the MCSS 2014 schedule and is the operative one
FINDER_CONFIDENCE: high on caps, frequency and rules; the MANDATORY-vs-DISCRETIONARY classification is NOT stated by York
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Real dollar caps and a checkable early-replacement test for a benefit a prior finder recorded as "no York source found". The mandatory/discretionary classification → NEEDS-VERIFICATION; do not assert it from O. Reg. 134/98 without a York source.
SOURCE_SECTION: 08_gapfill.md — ITEM 3D

### 4. Breast Pump Discretionary Benefit Program — York Region Ontario Works
KIND: program
CATCHMENT: York Region OW caseload
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the program is named on the Region's own OW benefits page and nowhere else. No criteria, cap, form or child page exists anywhere on york.ca (checked against the complete 3,292-URL sitemap and the 582-item /resource/ index).
AGES: not published
COST: not published
ROUTE: "Speak to your Ontario Works team to see if you qualify"
URLS: https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits — LOADED-OK
CONTACT: Access York 1-877-464-9675
CURRENCY_EVIDENCE: on the Region's live Ontario Works page 2026-08-19
FINDER_CONFIDENCE: high that it exists and this is its source; nothing else established
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: PHONE
RATIONALE: Runs down a phrase that surfaced in a prior finder's search snippet and was never sourced. Named "Discretionary" in its own title, so per York's appeals page it is not appealable. Everything else is phone-only.
SOURCE_SECTION: 08_gapfill.md — ITEM 3A

### 5. Snow Removal Financial Assistance Program — Town of East Gwillimbury
KIND: program
CATCHMENT: Town of East Gwillimbury; owner or primary renter must occupy the property; condominium dwellings excluded where snow removal is the corporation's responsibility; one application per municipal address
DISABILITY_HOOK: "Be 65 years of age or older at the date of application or be an applicant with a permanent physical disability." Proof for under-65s: "Proof of disability (for residents 64 years and younger) such as a provincial disability permit or a note from a doctor (on doctor letterhead)". ⚠ Gate is a PERMANENT PHYSICAL disability — a developmental disability or serious mental illness does not obviously qualify.
AGES: no floor published on the disability route; 65+ on the senior route
COST: pays the resident a $150 grant — "Eligible residents who hire a service provider to remove snow from their driveways and/or walkways over the winter season can apply for a $150 financial grant. 75 grants are available." REIMBURSEMENT, not a service: "Once residents have hired and paid for a snow-clearing service provider, they may submit their application with proof". Payment "within four to six weeks".
ROUTE: IN PERSON ONLY, at the Civic Centre (19000 Leslie Street), Sports Complex (1914B Mount Albert Road) or Health and Active Living Plaza (160 Jim Mortson Drive). Bring: completed application form, proof of age or proof of disability, proof of payment to a service provider, proof of residence (tax roll number or water bill).
URLS: https://www.eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx — LOADED-OK (found by dumping eastgwillimbury.ca/sitemap.xml)
CONTACT: Customer Service 905-478-4282
CURRENCY_EVIDENCE: "Only 75 grants are available for the 2025/2026 winter season."
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills `snow_or_yard_assistance` for a third York municipality, and it is the ONLY one of the five that is a cash reimbursement rather than a service — telling an EG family "the Town will clear your driveway" is wrong. Hard cap of 75 grants makes it first-come.
SOURCE_SECTION: 08_gapfill.md — ITEM 6

### 6. Senior Snow Removal Assistance Program — Township of King
KIND: program
CATCHMENT: Township of King residential driveways
DISABILITY_HOOK: "The Township of King can assist by providing services to senior citizens and persons with disabilities." The 2024 news release adds: "seniors aged 65 and older and individuals with disabilities who live alone". ⚠ NO published disability test or proof requirement — only "valid photo identification" to verify eligibility.
AGES: 65+ on the senior route; no floor published on the disability route
COST: no fee published
ROUTE: apply in person, by mail, or online at king.ca/SnowRemoval. ⏰ "The application period for the 2025–2026 Senior Snow Removal Program is now closed. Applications were accepted from Monday, August 25 to Friday, October 24." 2024/25 deadline was Oct 18 and "Late applications will not be accepted." Returning applicants do not re-submit ID — phone 905-833-5321 or email ServiceKING to be re-added.
SERVICE SHAPE: "This service is completed Monday to Friday only (excluding statutory holidays), within 24 hours after the completion of snow plowing of roads/sidewalks only when a minimum of 10 centimetres of snow has fallen. Clearing of snow is provided (one car-width only) for what is deposited by the street plow at the base of residential driveways (windrow)." Driveway must be free of obstructions and the house number visible.
URLS: https://www.king.ca/SnowRemoval — LOADED-OK · http://www.king.ca/your-local-government/news-and-notices/news-releases/senior-snow-removal-assistance-program — LOADED-OK (dated 2024-08-29)
CONTACT: ServiceKING 905-833-5321
CURRENCY_EVIDENCE: page carries the 2025–2026 application window and its closure
FINDER_CONFIDENCE: high on the program, route and service rules; NO-ELIGIBILITY-PROSE on the disability gate
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Second-cheapest gate of the five (photo ID only) and the widest-open disability wording, but a hard closed annual window. King's own page also names a volunteer route — "community resources (volunteer groups like the Snow Angels, neighbourhood kids, or a private contractor)".
SOURCE_SECTION: 08_gapfill.md — ITEM 6

### 7. Snow Windrow Removal Assistance Program — City of Markham
KIND: program
CATCHMENT: City of Markham residential driveways, "on all roads"
DISABILITY_HOOK: "The City of Markham's Snow Windrow Removal Assistance Program is designed to help disabled and older adults (60 years or older)…"; the test: "To qualify for this program, all individual(s) residing in the household must be 60 years or older (proof of age is required). If any members of the household are between the ages of 12 years and 60 years, a current and valid doctor's certificate confirming they are physically unable to clear snow must be provided."
AGES: age floor is 60 (not 65 — the only York municipality using 60); the disability route covers ages 12–60
COST: no fee published
ROUTE: submit the "Snow Windrow Removal Assistance Form for New Applicant(s)" (PDF) with documentation. RENEWAL: "Seniors and applicants who are under 60 years of age with a permanent medical condition are automatically renewed every Winter season. For applicants who are under 60 years of age with a temporary medical condition, please provide supporting medical documentation to the Contact Centre annually."
SERVICE SHAPE: "clear one side portion of snow windrows when facing the road (one car width only) on all roads following a 7.5 centimetres (3 inches) snow fall… within four (4) hours of the street snowplow passing"; "the windrow left from the sidewalk plow is not included in this service."
URLS: https://www.markham.ca/neighbourhood-services/roads-sidewalks/winter-road-services — LOADED-OK ⚠ the program sits in a COLLAPSED ACCORDION on that page; the visible text only says "refer to the Snow Windrow Removal Assistance Program accordion below"
CONTACT: Markham Contact Centre (number not captured on this page)
CURRENCY_EVIDENCE: live application form and current service standard on the City's winter services page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills `snow_or_yard_assistance` for York's largest municipality, and it is the accordion case the brief warns about. Note the whole-household test — one able-bodied adult under 60 in the house disqualifies unless they too have a doctor's certificate.
SOURCE_SECTION: 08_gapfill.md — ITEM 6

### 8. York Region Public Health Dental Clinics
KIND: program
CATCHMENT: York Region; four clinic addresses published — Newmarket 17150 Yonge Street · Richmond Hill 50 High Tech Road · Markham 4261 Highway 7 East, Unionville · Vaughan 9060 Jane Street. ⚠ The page says "one of our five dental clinics" and lists four; do not publish "five".
DISABILITY_HOOK: no disability gate — the gate is age plus a self-declared affordability test: "They are 17 years of age or younger" and "The cost of dental services is difficult to pay". In scope as the child-side counterpart of the OW Adult Dental Program and as the delivery point for Healthy Smiles Ontario, into which ODSP and ACSD families are auto-enrolled (finder 05's block).
AGES: 17 and under
COST: "There is no cost for eligible children."
ROUTE: call 1-877-464-9675 ext. 74388. "Parental consent and a medical history are needed. Youth who come to a dental clinic without a parent have to complete a medical history and may be able to consent for themselves." Screening also happens in elementary schools and online.
SERVICES: "Cleaning (scaling and polishing) · Dental health and oral hygiene instruction · Professionally applied topical fluoride · Sealants"
URLS: https://www.york.ca/health/dental/dental-care-clinics-children — LOADED-OK
CONTACT: 1-877-464-9675 ext. 74388; Mon–Fri 8:30 a.m.–4:30 p.m., by appointment only
CURRENCY_EVIDENCE: live booking line and current CDCP cross-reference on the page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Closes the open question the orchestrator's §B10 explicitly left for another finder — "establish separately whether York Region Public Health operates actual dental clinic sites". It does, and `public_health_dental` is therefore filled by TWO different shapes of answer (a clinic network for children; an Accerta-administered benefit through private dentists for adults). The row must say which.
SOURCE_SECTION: 08_gapfill.md — "BONUS FINDS"

### 9. York Region Community Paramedicine Program (five named streams)
KIND: program
CATCHMENT: York Region — "clinical support to patients in their homes, long-term care homes and community-based clinics in community and transitional housing locations"; the Georgina Island stream is on-reserve at Chippewas of Georgina Island First Nation
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. Appendix A is service description, not an eligibility gate, and no age or disability test is published for any stream. Nearest hooks: Emergency and Transitional Housing Program — "regular clinic hours at emergency housing (homeless shelter) locations and/or homeless drop-in centers… primary health assessments, health coaching and education, health care system navigation, influenza vaccination and human service referrals"; Community Paramedicine for Long-Term Care — "people who are currently on the long-term care waitlist, as well as individuals who are eligible or soon to be eligible for placement on the long-term care waitlist, to remain safe and stable in their own homes".
AGES: not published. Two of five streams are seniors-shaped (CP@Clinic in seniors' housing; both LTC streams); the age-neutral, in-population streams are Emergency and Transitional Housing, and Georgina Island.
COST: free to the patient
ROUTE: not published. There is no public referral route, phone number or intake page.
URLS: https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=48012 — 403 to WebFetch; HTTP 200 / 235,663 bytes / 7 pages to curl with a browser UA, extracted with pypdf · https://www.york.ca/health/paramedic-services — LOADED-OK but names NO community-paramedicine service
CONTACT: Chris Spearen, Chief, Paramedic Services, 1-877-464-9675 ext. 74709 (a staff contact from the memo, NOT a client line)
CURRENCY_EVIDENCE: memo dated 2025-09-25 to Committee of the Whole 2025-10-09; "the Community Paramedicine for Long-Term Care program… the Province made permanent in August 2025"; all other streams on "time-limited funding agreements"
FINDER_CONFIDENCE: medium — the program is certain and its streams are quoted from the Region's own memo, but there is no published eligibility, no route and no client phone number
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION → PHONE
RATIONALE: Obtains the service prose finder 05 flagged as blocking. It still cannot ship as a row: no eligibility gate, no intake route, and York Region publishes NO public page for it at all (verified against the complete 3,292-URL sitemap). Carry the five stream names and the LTC-permanent-since-August-2025 distinction as depth.
SOURCE_SECTION: 08_gapfill.md — ITEM 5

### 10. Community Paramedicine Program for Georgina Island First Nations
KIND: program
CATCHMENT: Chippewas of Georgina Island First Nation, on-reserve, inside the Town of Georgina
DISABILITY_HOOK: chronic-condition management only — "Provides community-based clinic to support Georgina Island residents managing chronic health [conditions]… primary health assessments, health coaching and education and health care system navigation". No disability or age gate published.
AGES: not published
COST: free
ROUTE: weekly on-Island clinic — "The clinic currently operates one day a week for eight hours"; paramedic mobile clinics run Mondays, the Health Centre's own clinic runs Thursdays
URLS: https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=48012 — LOADED-OK via curl+UA · https://www.york.ca/newsroom/media-release/york-region-strengthening-health-care-support-chippewas-georgina-island — LOADED-OK (orchestrator §B9; banner reads "You are viewing archived content")
CONTACT: Chris Spearen, Chief, Paramedic Services, 1-877-464-9675 ext. 74709; Connie Foster, Health and Wellness Director / Nurse Practitioner Lead, CGIFN
CURRENCY_EVIDENCE: launched June 2025; "there have been 22 service visits supporting 14 unique clients" as of the 2025-09-25 memo; $50,000 for June–December 2025, ~$168,000 estimated annual
FINDER_CONFIDENCE: high on the program's existence, operation and cost; no eligibility prose
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The Indigenous axis the orchestrator identified as a zero-coverage category, with a Region-operated service on it. The FUNDING OUTCOME is settled as far as the record allows: the proposal is for $1 MILLION to Ontario Health (NOT the $60,181,585 land-ambulance or $2,779,840 offload-nursing envelopes), and "As of September 19, 2025, there has been no official response"; Council's own Subject Index for Nov 2022 – Jun 2026 carries no later item. "If the application is unsuccessful… current services will remain status quo."
SOURCE_SECTION: 08_gapfill.md — ITEM 5

### 11. Bridging Gaps — Biindigen Wellness Centre, Chippewas of Georgina Island First Nation
KIND: program
CATCHMENT: Chippewas of Georgina Island First Nation
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. Described as "a culturally grounded and trauma-informed wellness initiative integrating traditional healing practices with Western approaches" — mental-wellness framing, no disability gate stated.
AGES: not published
COST: not published; funded, not fee-charged
ROUTE: through Biindigen Wellness Centre, Root Road (beside the Health Centre), Sutton West, ON L0E 1R0
URLS: https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=48012 — LOADED-OK (the funding and description) · https://georginaisland.com/cgifn-services/health-wellness/biindigen-wellness-centre — LOADED-OK (orchestrator §B9)
CONTACT: (905) 657-6510 · biindigenwellnesscenter@georginaisland.com
CURRENCY_EVIDENCE: "Since 2023, York Region's Community Safety and Well-being Plan has funded the community led Bridging Gaps program"; "Between April and July 2025, over 75 individuals on Georgina Island have been engaged." ⚠ "Discussions about ongoing funding for this and other Community Safety and Well-being initiatives are underway" — not secured.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Gives the orchestrator's Biindigen block the named, funded program it lacked, funded through the Building Safer Communities Fund via York's CSWB Plan. Still no disability eligibility prose, so not a SHIP.
SOURCE_SECTION: 08_gapfill.md — ITEM 5

### 12. York Region Community Investment Fund (CIF)
KIND: program (a funder, and a program index)
CATCHMENT: "all nine local municipalities"; funds not-for-profit agencies serving York Region residents
DISABILITY_HOOK: NO — disability is not one of its priority areas. Priorities, quoted: "Housing stability · Mental well-being · Diversity, equity, and inclusion · Food security system development · Organizational development · Other critical service and emergency needs". Disability-serving projects enter through housing stability and mental well-being.
AGES: n/a
COST: 2025 budget $7.7M ($5.8M tax levy + $1.9M Pandemic Management and Recovery Reserve); 2026 budget $8.0M ($6.1M + $1.9M); 2025 funded 114 projects by 59 community agencies serving 40,000+ residents against $15M requested
ROUTE: open competitive calls; "As authorized by Council, the Commissioner of Community and Health Services approves all projects and allocations."
URLS: https://www.york.ca/business/assistance-non-profits/community-investment-fund — landing page (sub-agent A) · 2025 activity report https://www.york.ca/media/129011/download?attachment= · 2024 https://www.york.ca/media/124291/download?attachment= · 2023 https://www.york.ca/media/122031/download?attachment= · Council report https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=49390 — 403 WebFetch, 200 to curl+UA, 8 pages, pypdf · Framework attachment DocumentId 49391
CONTACT: Monica Bryce, Director, 1-877-464-9675 ext. 72096
CURRENCY_EVIDENCE: Committee of the Whole 2026-04-09; approved for submission 2026-03-24
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH (on `loc_york_community_health_services`) — not a family-facing row
RATIONALE: The mechanism, not the money, is the row-relevant fact: York's community-agency funding is a COMMISSIONER'S decision with no public Council report, so services appear and disappear without a traceable decision. And it carries a dated cliff — "Current funding contracts will end by December 31, 2026" — that applies to every agency service in record 13 below.
SOURCE_SECTION: 08_gapfill.md — ITEM 1A / ITEM 2

### 13. CIF-funded disability-serving agencies (a recipient index, ~40 agencies over three years)
KIND: provider (bulk lead list)
CATCHMENT: York Region
DISABILITY_HOOK: per-project, quoted in the source. Strongest: Lance Krasman Memorial Centre — "Application Support Worker: Case management to guide residents through Ontario Disability Support Program application process." ($139,620, 2024) · VHA Home HealthCare — "Rebound and Reclaim: Comprehensive cleaning services and ongoing support to individuals with serious mental illness and/or physical disabilities, at-risk of eviction." ($314,738, 2025) · Learning Disabilities Association of York-Simcoe — "Strategies for Life: Counselling program for young people aged 19 to 29 to build life skills and enhance well-being of individuals with diagnosed learning disabilities and/or ADHD." ($64,159, 2025) · CHATS — "Hoarding/Tenancy Risk Reduction: Support to low-income adults living with mental illness, specifically hoarding disorder" ($94,060, 2025) · LOFT — "Crosslinks Supported Eviction Prevention Pilot… tenants in social housing experiencing complex mental health and addiction challenges" ($383,696, 2025) · YSSN — "Outreach Mobile Support Team: Mental health crisis worker… follow-up support to individuals and families who have contacted police services for a non-urgent mental health reason." ($70,434, 2025) · CMHA York Region and South Simcoe — "Gender Affirming Health Clinic" ($59,570, 2025) · Chippewas of Georgina Island First Nation — "Circle of Care Team: A mobile, Indigenous led wellness team will provide holistic mental health, addictions, and aftercare support across York Region" ($100,000, 2025) · Community Legal Clinic of York Region — "Eviction Prevention Project: Legal supports for tenants with mental health challenges who were at risk of eviction." ($378,464, 2024)
AGES: per project
COST: free to the resident (agency-delivered, Region-funded)
ROUTE: direct to each agency
URLS: see record 12; full tables in notes/w0p2_pool/york/08_sub_a_grants.md
CONTACT: per agency; most not yet collected (sub-agent A was killed before its contact section)
CURRENCY_EVIDENCE: dated annual activity reports 2023, 2024, 2025; multi-year recurring project names indicate standing service contracts, not one-off grants
FINDER_CONFIDENCE: high on the funding record; medium on current operation of any individual service
ALREADY_CARRIED: no — none of Krasman, VHA, LDA York-Simcoe, CHATS, Midaynta, 360 Kids, Blue Door, Inn From the Cold, DeafBlind Ontario, Hong Fook, Cornerstone to Recovery or Home Now is in the York inventory
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION (a lead list, not worked to the six-test bar)
RATIONALE: A service-manager grant list is a program index, and this one had never been swept. ⚠ EVERY service here is contracted only to 2026-12-31 (record 12). ⚠ The Krasman ODSP Application Support Worker appears in 2023 and 2024 and NOT in 2025 — the single most on-topic item in the sweep and its current status is unknown.
SOURCE_SECTION: 08_sub_a_grants.md §1–2; 08_gapfill.md — ITEM 2

### 14. LOFT Crosslinks Street Outreach Van (York Region)
KIND: program
CATCHMENT: "various locations throughout York Region"; mobile
DISABILITY_HOOK: "Mental health and addiction resources · Crisis support, intervention and prevention"; staff "can include: mental health workers, harm reduction and outreach workers, peer support workers, housing outreach workers". Population: "people who are street involved, homeless and at risk of being homeless".
AGES: not published
COST: "Services and supplies are provided at no cost to eligible clients."
ROUTE: "To schedule a meeting place and time with the Street Outreach Van, call 1-866-553-4053 or text 416-274-4972." Seven days a week, 2 p.m.–9 p.m., excluding statutory holidays.
URLS: https://www.york.ca/support/street-outreach — LOADED-OK
CONTACT: 1-866-553-4053 · text 416-274-4972
CURRENCY_EVIDENCE: live Region page with current hours and dispatch numbers
FINDER_CONFIDENCE: medium — see the currency conflict below
ALREADY_CARRIED: no (LOFT itself is carried as `loc_loft_community_services`; this service is not)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION → then DEPTH on `loc_loft_community_services`
RATIONALE: A textable dispatch number for a mobile mental-health/harm-reduction service is a directly usable answer. ⚠ But "Crosslinks Street Outreach" ($410,751) appears in York's 2024 CIF recipient table and NOT in the 2025 table while this page stays live — resolve before publishing the number.
SOURCE_SECTION: 08_gapfill.md — "BONUS FINDS"

### 15. York Region Home Repair Program — NO LONGER LIVE
KIND: absence
CATCHMENT: (was) York Region, all nine municipalities
DISABILITY_HOOK: (as carried) "Names people with disabilities (with seniors and low-income homeowners) as an eligible group."
AGES: (as carried) age_max 65
COST: (as carried) grants up to $5,000
ROUTE: gone. No page, no form, no Council item.
URLS: https://www.york.ca/support/housing/ — LOADED-OK but names 16 programs, none of them home repair (all four of the row's stored URLs point here) · https://www.york.ca/sitemap.xml?page=1 and ?page=2 — LOADED-OK, lastmod 2026-08-19T10:00:11-04:00, 3,292 URLs, ZERO home-repair pages · https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=51290 ("H" Subject Index, Nov. 17 2022 – Jun. 25 2026, 29 pages) — LOADED-OK via curl+UA, no "Home Repair Program" entry · https://www.york.ca/media/67956/download (2014-11-13 Council report, finder 05) — the last report that names it
CONTACT: Access York 1-877-464-9675
CURRENCY_EVIDENCE: three complete Region-published indexes (site sitemap dated today, the 582-item /resource/ library, and Council's own term Subject Index) all return nothing; eSCRIBE full-text search for the exact phrase "Home Repair Program" across the whole portal returns exactly ONE record, the Committee of the Whole agenda package of 2023-04-13, and nothing after it; finder 05's Wayback CDX showed both captures of york.ca/homerepair (2024-05-18) were already 404
FINDER_CONFIDENCE: high that it is not live; NO termination date and NO Region statement that it ended
ALREADY_CARRIED: yes — `prog_york_home_repair_program`, presented as LIVE with year-round intake
SUGGESTED_DISPOSITION: ABSENCE (row correction) + PHONE
RATIONALE: We currently tell a York homeowner they can get a $5,000 accessibility grant and send them to a page that does not mention it. Settled by enumeration rather than by 404s on guessed URLs, which is what the task required. See `00_corrections_08_gapfill.md` C1.
SOURCE_SECTION: 08_gapfill.md — ITEM 4

### 16. York Region discretionary benefits beyond dental, vision, special diet and breast pump — VERIFIED ABSENCE
KIND: absence
CATCHMENT: York Region
DISABILITY_HOOK: n/a
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits — LOADED-OK; the complete published list is "Dental care · Vision care · Special diet allowance · Breast Pump Discretionary Benefit Program" · https://www.york.ca/support/ontario-works/ontario-works-resources — LOADED-OK; the whole Ontario Works document library is three items: "Agreement to Rent", "Funerals, Burials and Cremations Policy", "Vision Care Fee Schedule" · https://www.york.ca/sitemap.xml (3,292 URLs, lastmod 2026-08-19) and its 582-item /resource/ index — LOADED-OK
CONTACT: Access York 1-877-464-9675
CURRENCY_EVIDENCE: sitemap lastmod 2026-08-19T10:00:11-04:00
FINDER_CONFIDENCE: high (that York publishes nothing); the underlying entitlements are NOT ruled out
SUGGESTED_DISPOSITION: ABSENCE (of publication) → PHONE
RATIONALE: METHOD NAMED — three complete enumerations of Region-published indexes, not a fetch-only miss. York Region publishes NO page and NO document for hearing aids, prosthetics and orthotics, the ADP 25% consumer share, medical transportation, a guide-dog benefit, or employment-related expenses. Special diet is NAMED but with no York prose, form or amount (it is a provincially-set mandatory benefit administered by the caseworker). ⚠ This is an absence of PUBLICATION, not proof the benefits are unavailable — do not tell a family York does not fund them.
SOURCE_SECTION: 08_gapfill.md — ITEM 3E

### 17. York Region publishes no public Community Paramedicine page — VERIFIED ABSENCE
KIND: absence
CATCHMENT: York Region
URLS: https://www.york.ca/health/paramedic-services — LOADED-OK; its five children are ambulance patient record release, CPR and AEDs, personal medical information kits, request paramedics for your event, when to call 911 · https://www.york.ca/sitemap.xml — no URL anywhere on york.ca contains "community paramedic"
CURRENCY_EVIDENCE: sitemap lastmod 2026-08-19T10:00:11-04:00
FINDER_CONFIDENCE: high
SUGGESTED_DISPOSITION: ABSENCE → PHONE
RATIONALE: The program is real and Region-operated but a family cannot find it, and there is no published referral route or client phone number. The only public description is Appendix A of a council memo.
SOURCE_SECTION: 08_gapfill.md — ITEM 5

### 18. Richmond Hill and Whitchurch-Stouffville windrow clearing — UNIVERSAL, not disability-gated
KIND: absence (of a disability-gated program)
CATCHMENT: City of Richmond Hill; Town of Whitchurch-Stouffville
DISABILITY_HOOK: none — Richmond Hill: "The City provides snow windrow clearing service for 50,000+ local, residential driveways"; the only action available to a resident is opting OUT (annual deadline November 15, and "Once you have opted out for the season, you cannot opt back in"). Whitchurch-Stouffville runs "road, sidewalk, and windrow plows" with no application and no gate.
URLS: https://www.richmondhill.ca/en/living-here/windrow-clearing-program.aspx — LOADED-OK · https://www.townofws.ca/live/roads-parking-and-traffic/winter-roads/snow-plowing/ — LOADED-OK (both found by dumping each municipality's sitemap.xml)
CONTACT: Access Richmond Hill 905-771-8800 · access@richmondhill.ca
FINDER_CONFIDENCE: high
SUGGESTED_DISPOSITION: ABSENCE (useful negative — no row)
RATIONALE: Confirms finder 05's sub-agent independently. Worth carrying as a fact: in these two municipalities a family does not need to apply, and in Richmond Hill the risk is the opposite — having opted out and being unable to opt back in.
SOURCE_SECTION: 08_gapfill.md — ITEM 6

### 19. Leads from the enumerated 2024–2026 Council agenda index (NOT worked)
KIND: leads
DISABILITY_HOOK: per item; none worked to the six-test bar
URLS: agenda index built from https://yorkpublishing.escribemeetings.com/MeetingsCalendarView.aspx/PastMeetings and /Meeting.aspx?Id=<GUID>&Tab=agenda (follow the 302) — 87 meetings, 1,186 report and attachment titles
SUGGESTED_DISPOSITION: DEPTH / next-pass queue
ITEMS: "Integrated Living and Participation Model for Adults with Developmental Disabilities" (City of Richmond Hill communication dated 2026-05-14) · "Provincial Homelessness and Addiction Recovery and Treatment (HART) Hubs" · "Capital Contribution for Mental Health Community Care Hub as a Funding Grant" · "Family Alliance on Severe Mental Illnesses — Letter to York Region Housing and Homelessness Committee" · "Disability in York Region — Results from 2022 Canadian Survey on Disability" (also published at york.ca/resource/2022-disability-york-region) · "Transporting Patients' Assistive Devices" · "Trail Accessibility in the York Regional Forest" · "York Region's Proposed 2026 to 2035 Housing and Homelessness Plan" · "Clovis Grant — 360kids"
RATIONALE: Each has a dated committee provenance and a recoverable DocumentId; none has been read. The HART Hub and the Mental Health Community Care Hub are the two most likely to be shippable rows.
SOURCE_SECTION: 08_gapfill.md — ITEM 1C
