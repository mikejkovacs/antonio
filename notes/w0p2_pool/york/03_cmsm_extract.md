# York W0P2 — STRUCTURED EXTRACT of the 03-CMSM file family
Source files: `york/03_cmsm.md` · `york/03_cmsm_hunt.md` · `york/03_sub_ow_benefits.md` · `york/03_sub_housing.md`
Judged ALREADY_CARRIED against `00_inventory_york.md`. No cross-family dedup attempted (finders 01/02/04/06 may
have hit some of the same agencies). Every record either QUOTES eligibility prose or is flagged NO-ELIGIBILITY-PROSE.

### 1. York Region Ontario Works Adult Dental Program
KIND: program
CATCHMENT: York Region residents — OW adults, ODSP dependent adults, and eligible non-social-assistance recipients
DISABILITY_HOOK: "The York Region Ontario Works (OW) Adult Dental Program provides dental benefits for the following clients: • Ontario Works adult participants (18 and over) • Ontario Disability Support Program (ODSP) dependent adults (18 and over) • Eligible non-Social Assistance recipients (Non-SARS)" AND the open door: "Low-income residents not receiving social assistance who are ineligible or waiting to be deemed eligible for CDCP may apply for coverage through the York Region Ontario Works Adult Dental Program." Linked Dental Special Care Plan is "limited to Ontario Disability Support Program (ODSP) and Assistance for Children with Severe Disabilities (ACSD) clients"
AGES: 18+ for dental; DENTURES reach further — "OW adults (18 and over) and dependent children • ODSP recipients (including spouse, dependent adults (18 and over) and dependent children) • Eligible Non-SARS and dependent children"
COST: free to client; "Balance billing is not permitted for services covered under York Region's fee schedules"; capped by York's own fee schedule; lab fees "maximum allowable fee of $250.00 per new denture", "$150.00" repairs/relines/rebase, "$30.00" polishing; dentures once every five years
ROUTE: client calls Access York 1-877-464-9675 → approval letter sent to the dental office → "treatment must begin within 60 days of the date of the approval letter"; provider verifies on AccertaWorX, group code YOR
URLS: https://www.york.ca/health/dental/information-dental-and-other-health-professionals-and-educators — LOADED-OK · https://www.york.ca/health/dental — LOADED-OK · https://www.york.ca/media/83246/download?attachment — PDF-extracted (pypdf) · https://www.york.ca/media/83256/download?attachment — denture replacement form, not opened · https://accertaworx.accerta.ca — provider portal, not opened
CONTACT: Access York 1-877-464-9675; Accerta provider line 1-800-505-7430; short URL york.ca/dental
CURRENCY_EVIDENCE: handbook PDF `content-disposition: filename=CHS-SS-SD-York-Region-Dental-Handbook-December-2025.pdf`, HTTP `last-modified: Wed, 03 Dec 2025`; page states "Effective October 1, 2024, the dental office is responsible for confirming eligibility … via AccertaWorX"; links the 2025-07-24 HSO fee schedule
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the adult half of `public_health_dental` and a large slice of `discretionary_health_benefits`, with a governing eligibility sentence that is the OPPOSITE of Toronto's closed door. Found on a professionals page, not a client page.
SOURCE_SECTION: 03_cmsm.md — "York Region Ontario Works Adult Dental Program" + "DEPTH — the operational layer"

### 2. York Region Public Health Dental Clinics (children)
KIND: program
CATCHMENT: "children living in York Region, 17 years of age or under"
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (income/age program, no disability gate). In scope only as the child half of the `public_health_dental` cell and as the referral spine into Healthy Smiles Ontario, whose Dental Special Care Plan IS disability-gated
AGES: 17 and under. "First Dental Visit and routine Dental Screening are available to: Children 17 years of age or younger"; preventive services add "The cost of dental services is difficult to pay"
COST: "There is no cost for eligible children."
ROUTE: call 1-877-464-9675 ext. 74388; "Parental consent and a medical history are needed. Youth who come to a dental clinic without a parent have to complete a medical history and may be able to consent for themselves." By appointment only, Mon–Fri 8:30–4:30
URLS: https://www.york.ca/health/dental/dental-care-clinics-children — LOADED-OK · https://www.york.ca/yorkregion/facilities/{newmarket,richmond-hill,markham,vaughan}-dental-clinic — in sitemap, not individually loaded
CONTACT: 1-877-464-9675 ext. 74388. Sites: Newmarket 17150 Yonge St L3Y 8V3 · Richmond Hill 50 High Tech Rd L4B 4N7 · Markham 4261 Hwy 7 E, Unionville L3R 9W6 · Vaughan 9060 Jane St L4K 0G5
CURRENCY_EVIDENCE: current CDCP banner linking canada.ca; four live facility records in the Region's directory
FINDER_CONFIDENCE: high on the program; MEDIUM on the clinic COUNT — the page says "one of our five dental clinics" but lists four, its map widget says 4, and the facility directory holds four
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP (with the count carried as four and the fifth-clinic question on the phone ledger)
RATIONALE: Settles the CLINIC shape of `public_health_dental` as CHILD-ONLY. There is no public-health dental clinic for adults in York — adults are served by a benefit, not a clinic, and conflating the two sends an adult to a door that will not open.
SOURCE_SECTION: 03_cmsm.md — "York Region Public Health Dental Clinics"; 03_cmsm_hunt.md §6

### 3. Housing with Supports (formerly domiciliary hostels) — York Region
KIND: program
CATCHMENT: York Region; 21 licensed homes, all in Aurora / East Gwillimbury / Georgina / Newmarket — NONE in Markham, Vaughan, Richmond Hill, King or Whitchurch-Stouffville
DISABILITY_HOOK: "To qualify for assistance, individuals must: Be at least 18 years of age; Require supervision in activities of daily living; Not be eligible for long-term care, and Require financial help*. They also must either: Be the recipient of mental health services or have a mental health diagnosis; Have a physical and/or developmental disability verified by a medical doctor, hospital or referral source, or Be a frail, elderly person"
AGES: 18+, no upper limit stated
COST: subsidy amount NOT PUBLISHED. Covers "The cost to stay at the home; A monthly allowance to cover personal needs expenses; The cost of special services offered at the home"
ROUTE: operator-first — "Contact the home you are interested in and make an appointment to visit… When you choose a home, the home staff will contact York Region and set up an appointment for you. You will meet with York Region staff to talk about your finances"
URLS: https://www.york.ca/support/housing/housing-supports — LOADED-OK · https://www.york.ca/support/housing/housing-with-supports — 404 (legacy A–Z label) · https://www.york.ca/fr/support/housing/logements-avec-services-de-soutien — linked, not loaded · https://www.york.ca/media/107191/download?attachment — PDF-extracted, Lodging Bylaw 2014-71, last-modified 2022-07-07
CONTACT: each home's published phone (21 numbers); Region assessment via Access York 1-877-464-9675
CURRENCY_EVIDENCE: live roster of 21 homes with current phone numbers; Lodging Bylaw file re-served 2022-07-07; "formerly domiciliary hostels" matches post-2013 CHPI terminology; sub-agent B adds 650+ licensed beds and ~400 funded residents from the 2014 10-Year Plan
FINDER_CONFIDENCE: high (found independently by this finder via the legacy A–Z and by sub-agent B via the housing hub's raw-HTML accordion)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Settles `residential_care_subsidy` as a PROGRAM, not an absence. Two of the three qualifying limbs are a mental-health diagnosis and a physical/developmental disability. The Peel "Housing With Supports" naming lead is what made it findable and should become a standing cross-area fact.
SOURCE_SECTION: 03_cmsm.md — "`residential_care_subsidy` — SETTLED AS A PROGRAM"; 03_sub_housing.md

### 4. Halsey Lodge (Housing with Supports home, Jackson's Point)
KIND: provider
CATCHMENT: York Region placement
DISABILITY_HOOK: "a home for residents with mental health illnesses who cannot function independently. It also provides short-term respite care."
AGES: 18+ (via the program gate)
COST: via the Housing with Supports subsidy; not separately published
ROUTE: contact the home directly, then York Region assessment
URLS: https://www.york.ca/support/housing/housing-supports — LOADED-OK (names it)
CONTACT: 875 Lake Drive East, Jackson's Point L0E 1L0 — 905-722-8001
CURRENCY_EVIDENCE: listed on the live Region page with a current phone number
FINDER_CONFIDENCE: medium (the Region's description is the only source; the home has no page loaded)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The ONLY published short-term respite BED for an adult with mental illness found anywhere in the York sweep. Worth its own verification because `respite_provider` for adults is otherwise Passport-only in York.
SOURCE_SECTION: 03_cmsm.md — the Housing with Supports home roster

### 5. Heritage Lodge York Region · Hillcrest Residential Home (mental-health-mandate homes)
KIND: provider
CATCHMENT: York Region placement, both in Newmarket
DISABILITY_HOOK: both described identically by the Region — "a home for residents with mental health illnesses who cannot function independently"
AGES: 18+ via the program gate
COST: via the Housing with Supports subsidy
ROUTE: contact the home directly
URLS: https://www.york.ca/support/housing/housing-supports — LOADED-OK
CONTACT: Heritage Lodge, 508 College St, Newmarket L3Y 6M5 — 905-853-1587 · Hillcrest, 208 Prospect St, Newmarket L3Y 3T3 — 905-895-3231
CURRENCY_EVIDENCE: live Region roster
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Mental-health-specific residential placements named by the service manager; the row shape is a provider under the Housing with Supports program rather than standalone.
SOURCE_SECTION: 03_cmsm.md — the Housing with Supports home roster

### 6. York Region Early Intervention Services (EIS) — the umbrella
KIND: program
CATCHMENT: "families who have children with special needs in their homes or licensed child care settings" in York Region; six offices (Georgina, Markham, Newmarket, Richmond Hill ×2, Vaughan)
DISABILITY_HOOK: "York Region Early Intervention Services (EIS) delivers programs that support families who have children with special needs"
AGES: birth to 13 depending on the stream
COST: "All early intervention services are provided at no cost. Minimal cost for materials may apply."
ROUTE: KIDS Line 1-888-703-KIDS (5437); professional referral by ERIK screen + form to fax 905-762-2115
URLS: https://www.york.ca/support/childrens-services/children-special-needs — LOADED-OK
CONTACT: 1-888-703-KIDS (5437); fax 905-762-2115. Offices: Georgina 24262 Woodbine Ave L4P 3E9 · Markham 9275 Markham Rd Unit 15 L6E 1A2 · Newmarket 17150 Yonge St L3Y 8V3 · Richmond Hill 50 High Tech Rd 4th Fl L4B 4N7 · Richmond Hill 13175 Yonge St L4E 0G6 · Vaughan 9060 Jane St 2nd Fl L4K 0G5
CURRENCY_EVIDENCE: on-page dated notice "Beginning early 2025, Inclusion Support Services (ISS) is enhancing our existing Consultation Request Form"; live online referral form
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The Region delivers children's disability service DIRECTLY, with its own staff and six offices, and we carry none of it — only CTNSY and YSAN. This is the front door for a York family worried about a young child's development.
SOURCE_SECTION: 03_cmsm.md — "THE BIGGEST GAP THIS FINDER FOUND"

### 7. Infant and Child Development Services (ICDS) — York Region
KIND: program
CATCHMENT: "children from birth to school entry who live in York Region"
DISABILITY_HOOK: "An established risk: A diagnosed developmental disability, disorder or medical condition; A biological risk: Events that occurred prior to, during, or soon after a child's birth that may impact a child's development; Delays in development: Child demonstrates delays in developmental functioning including signs/red flags for Autism Spectrum Disorder (ASD)" — "For children under 12 months, delays in development in one or more areas… For children 12 months and older, delays in development in two or more areas"
AGES: birth to school entry
COST: no cost
ROUTE: KIDS Line 1-888-703-KIDS (5437)
URLS: https://www.york.ca/support/childrens-services/children-special-needs — LOADED-OK · https://www.york.ca/media/74796/download — program sheet, not opened
CONTACT: 1-888-703-KIDS (5437)
CURRENCY_EVIDENCE: same page; hybrid in-person/virtual delivery model described as current
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Genuinely regional, not provincial-delivered-locally — "It is primarily funded by York Region, and in part by the Ontario Ministry of Children, Community and Social Services." Three-limb eligibility including a no-diagnosis-required delay route.
SOURCE_SECTION: 03_cmsm.md — EIS §1

### 8. Inclusion Support Services (ISS) — York Region
KIND: program
CATCHMENT: "licensed child care, home care and after-school programs in York Region"
DISABILITY_HOOK: "supports early learning and child care programs who care for children with special needs from birth to age 13 in licensed child care, home care and after-school programs in York Region" and "supports the active and meaningful participation of children with special needs in licensed child care programs"
AGES: birth to 13
COST: free to the family (attached to the child care program)
ROUTE: THE CHILD CARE PROGRAM REFERS, NOT THE PARENT — "If your child is attending a licensed child care program, please discuss your concerns with your childcare team to determine if a referral to Inclusion Support Services is appropriate." Form: https://www.york.ca/form/online-referral-iss
URLS: https://www.york.ca/support/childrens-services/children-special-needs — LOADED-OK · https://www.york.ca/form/online-referral-iss — not loaded · https://www.york.ca/media/74811/download — program sheet, not opened
CONTACT: KIDS Line 1-888-703-KIDS (5437)
CURRENCY_EVIDENCE: dated on-page notice "Beginning early 2025, Inclusion Support Services (ISS) is enhancing our existing Consultation Request Form"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: York's analogue of Toronto's Every Child Belongs, which the Toronto sweep shipped. The referral-is-made-by-the-centre trap is the operational fact a parent needs.
SOURCE_SECTION: 03_cmsm.md — EIS §2

### 9. Neonatal Follow-up Program — York Region ICDS + three hospitals
KIND: program
CATCHMENT: York Region; clinics at Mackenzie Richmond Hill, Oak Valley Health (Markham), Southlake (Newmarket)
DISABILITY_HOOK: "infants/children who were cared for in the NICU or are at high risk of developmental delays because of complications experienced during birth, will be referred to the neonatal follow up program by the hospital team"
AGES: to 36 months corrected age — "The first appointment is four-to-six weeks after discharge from the hospital. The next appointments are at four, eight, 12, 18, 24, 30 and 36 months corrected age"
COST: not stated (part of the no-cost EIS suite)
ROUTE: hospital NICU team referral, not self-referral. "The clinic is not intended for primary medical care."
URLS: https://www.york.ca/support/childrens-services/children-special-needs — LOADED-OK
CONTACT: Mackenzie Richmond Hill Hospital, 10 Trench St, Richmond Hill L4C 4Z3 — 905-883-1212 ext. 7576 · Oak Valley Health, 381 Church St, Markham L3P 7P3 — 905-472-7534 · Southlake, 596 Davis Dr, Newmarket L3Y 2P9 — 905-895-4521 ext. 2288
CURRENCY_EVIDENCE: current hospital names (Oak Valley Health is the post-2022 rebrand of Markham Stouffville) and current booking extensions
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A multi-disciplinary developmental clinic with a fixed appointment schedule, at three named sites, that we carry nowhere.
SOURCE_SECTION: 03_cmsm.md — EIS §3

### 10. Autism Sibling Monitoring — York Region ICDS
KIND: program
CATCHMENT: York Region
DISABILITY_HOOK: "Children who: Are between birth and 36 months of age; Live in York Region; Have a sibling with a suspicion of or diagnosis of Autism"
AGES: birth to 36 months; appointments "at six, 12, 18, 24, 30 and 36 months of age"
COST: no cost (EIS suite)
ROUTE: "Parents may call the KIDS Line at 1-888-703-KIDS (5437) … and will be directed to an intake worker who will confirm eligibility." Professional referral by ERIK + form, fax 905-762-2115
URLS: https://www.york.ca/support/childrens-services/children-special-needs — LOADED-OK
CONTACT: 1-888-703-KIDS (5437); fax 905-762-2115
CURRENCY_EVIDENCE: same page as the dated 2025 ISS notice
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A sibling-of eligibility gate — a shape our data has almost nowhere, and precisely the kind of entitlement a family never learns exists.
SOURCE_SECTION: 03_cmsm.md — EIS §4

### 11. KIDS Line — 1-888-703-KIDS (5437)
KIND: intake_routing
CATCHMENT: York Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE as such — it is a routing line, but its stated function is disability intake: "Parents may call the KIDS Line … to be directed to an intake worker who will: Explain programs and services; Ask questions about the child's development; Suggest resources for the child and family to access; Refer to other services in the community"
AGES: children's services (0–13)
COST: free
ROUTE: phone, Mon–Fri 8:30 a.m.–4:30 p.m.
URLS: https://www.york.ca/support/childrens-services/kids-line — in sitemap, NOT individually loaded (named and quoted from three other York pages)
CONTACT: 1-888-703-KIDS (5437)
CURRENCY_EVIDENCE: cited as the live route on the children-special-needs page and the child-care fee subsidy page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: York's equivalent of a SmartStart Hub number and the single front door to ICDS, ISS, Autism Sibling Monitoring, CTN Therapy Services and the Preschool Speech and Language Program. Fills `smartstart_or_child_access` for York.
SOURCE_SECTION: 03_cmsm.md — EIS §5

### 12. York Region Child Care Fee Subsidy (special-needs stream)
KIND: program
CATCHMENT: "Live in York Region"; children under 13
DISABILITY_HOOK: "Parents/caregivers must have a need during child care hours due to: Being employed; Attending an educational or training program; Having an exceptional circumstance (in child or parent) such as a physical or social/emotional need that requires the child to be in child care" — corroborated by the Region's own "Form CCS 6: Verification for Need for Child Care – Special Needs, Significant Risk or Exceptional Circumstances". Priority: "Families who meet priority consideration criteria such as when the health and well-being of a child is at risk"
AGES: under 13; school-age stream "ages 3.8 to 12"
COST: income-tested. Limits: 2 persons $43,000 · 3 $53,000 · 4 $61,000 · 5 $68,000 · 6 $74,500 · 7 $80,500. Daily parent fee: $20,000 income → $0.00; $30,000 → $4.00; $40,000 → $8.00; $50,000 → $19.00; $60,000 → $31.00; $70,000 → $42.00
ROUTE: Children's Services Portal https://www.missioninc.com/cso/york/en-ca/ or KIDS Line 1-888-703-KIDS; OW recipients via caseworker or Access York. Waitlisted, first-come-first-served. "upload your most recent Notice of Assessment or Canada Child Benefit Notice to the portal within 60 days or the application will be declined". APPEAL: "Submit the review appeal request form within 15 business days of receiving the decision"
URLS: https://www.york.ca/support/financial-assistance/child-care-fee-subsidy — LOADED-OK · https://www.york.ca/form/child-care-fee-subsidy (calculator) — not loaded · https://www.york.ca/media/100431/download (Form CCS 6) — not opened
CONTACT: Access York 1-877-464-9675, TTY 711, Mon–Fri 8:30–4:30; KIDS Line 1-888-703-KIDS
CURRENCY_EVIDENCE: live calculator and portal; published current income-limit and fee tables; current numbered form set (CCS 6/15B/17/18/21/24)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: No York child-care-subsidy row exists at all, and the disability door (a non-working parent qualifying on the child's OR the parent's disability) plus the 15-business-day appeal clock are exactly the facts that change an outcome.
SOURCE_SECTION: 03_cmsm.md — "York Region Child Care Fee Subsidy"

### 13. Early Years Support Services Registry (51 records) — York Region
KIND: resource / program index
CATCHMENT: York Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (it is an index, not a program). Its themes include "Child Development", "Child Mental Health" and "Funding Supports"; its records are individually disability-gated
AGES: early years
COST: n/a
ROUTE: professional-facing referral resource: "This is a resource for health, early learning and child care professionals in York Region who wish to refer a young child or their family for support services"
URLS: https://www.york.ca/support/childrens-services/early-years-support-services-registry — **JS-only** (zero records in the HTML) · https://www.york.ca/views/ajax?page=0…10 — LOADED-OK (POST, 11 pages, 51 records recovered)
CONTACT: n/a
CURRENCY_EVIDENCE: MIXED and this is important — the registry still names the DISSOLVED "Central Local Health Integration Network (LHIN)" as the provider of children's nursing, so parts of it are stale
FINDER_CONFIDENCE: high that the index exists and holds 51 records; LOW on the currency of individual records
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH (as a source, not a row) + the agency leads below
RATIONALE: A service manager's own program index, invisible to every fetch-only agent. It produced 12 agency leads and 3 program-level depth items. Not itself a family-facing row.
SOURCE_SECTION: 03_cmsm.md — "THE HIDDEN INDEX"; 03_cmsm_hunt.md §2

### 14. Mackenzie Health — Centre for Behaviour Health Science
KIND: provider
CATCHMENT: "individuals living in York Region or Simcoe County"
DISABILITY_HOOK: "Provides care for individuals living in York Region or Simcoe County who have a developmental disability with a significant cognitive delay, autism or are living with the effects of an acquired brain injury. Service is determined by evaluation of needs and may be provided through individual and/or group support. Behaviour intervention is provided to children and adults through a comprehensive assessment followed by positive-based teaching and programming. A full range of challenging needs are addressed and include general management issues, aggression, self injury, skill promotion, and social problem solving."
AGES: children AND adults — spans the whole 0–65 frame
COST: not stated
ROUTE: not stated in the Region's entry
URLS: https://www.york.ca/support/childrens-services/early-years-support-services-registry (via views/ajax) — LOADED-OK. Own org page NOT loaded
CONTACT: not published in the registry entry
CURRENCY_EVIDENCE: named on the Region's own registry; no dated evidence of its own
FINDER_CONFIDENCE: high that the Region names it; MEDIUM that it operates as described
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The most valuable agency lead in the sweep — a specialised behaviour service covering developmental disability, autism AND acquired brain injury, for children and adults, across two regions. Needs its own six-test pass (finder 06).
SOURCE_SECTION: 03_cmsm.md — registry agency list §7

### 15. York Hills Centre for Children, Youth and Families · Kinark Child and Family Services · Family Services York Region
KIND: provider
CATCHMENT: York Region
DISABILITY_HOOK: named by the Region as providers of "Mental Health Services" — "Specialized mental health services are available to families who have children under seven years old with moderate to severe emotional or behavioural problems, mental health concerns that might be observable as hyperactivity, anxiety, mood regulation, defiance, disrupted or challenging relationships and attachment struggles, trauma and aggression."
AGES: 0–6 for that stream; counselling stream broader
COST: not stated
ROUTE: central intake (the registry says child care supervisors "must call central intake"; the family route is not stated)
URLS: registry via https://www.york.ca/views/ajax — LOADED-OK. No org pages loaded
CONTACT: not published in the registry entry
CURRENCY_EVIDENCE: on the Region's live registry; Family Services York Region ALSO appears on the Region's 2026 Community Investment Fund roster with a live URL (https://fsyr.ca) — two independent Region sources
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: York Hills and Kinark are York's lead children's mental health agencies and we carry nothing for either. Two Region sources for Family Services York Region raises it above the others.
SOURCE_SECTION: 03_cmsm.md — registry agency list §1–3

### 16. Learning Disabilities Association of York Region (LDAYR)
KIND: provider / advocacy
CATCHMENT: York Region
DISABILITY_HOOK: "Provides leadership in Learning Disabilities advocacy, research, education and services and strives to advance the full participation of children, youth and adults with Learning Disabilities (LD) in society."
AGES: children, youth and adults
COST: not stated
ROUTE: not stated
URLS: registry via https://www.york.ca/views/ajax — LOADED-OK. Own site not loaded
CONTACT: not published in the registry entry
CURRENCY_EVIDENCE: named on the Region's live registry
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: An LD-specific body for York; we carry no LD-specific organisation for any York municipality, and LD is a high-volume, low-coverage category.
SOURCE_SECTION: 03_cmsm.md — registry agency list §6

### 17. Tri-Regional Blind or Low Vision Program · Tri-Regional Infant Hearing Program
KIND: program (out-of-area host serving York — explicitly in scope per the brief)
CATCHMENT: "children residing in the York and Durham Regions, Peterborough, Northumberland, Haliburton Counties and City of Kawartha Lakes"
DISABILITY_HOOK: Blind-Low Vision — "children from birth to school entry who are blind or have vision loss". Infant Hearing — "monitoring babies who are at risk for hearing loss, audiology services, family support services with social workers and communication development services"
AGES: birth to school entry / infancy
COST: not stated in the Region's entry (a phone-ledger line already exists for this from another finder)
ROUTE: not stated in the Region's entry
URLS: registry via https://www.york.ca/views/ajax — LOADED-OK
CONTACT: not published in the registry entry
CURRENCY_EVIDENCE: named on the Region's live registry
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Two sensory-impairment early-intervention programs with a documented multi-region catchment that includes York. Note another finder has already opened a phone-ledger line on their cost — corroborating, not duplicating.
SOURCE_SECTION: 03_cmsm.md — registry agency list §8–9

### 18. Jennifer Ashley Children's Charity (JACC)
KIND: funder
CATCHMENT: not stated in the Region's entry
DISABILITY_HOOK: "They only provide funding for children who have one or more of the following diagnosis: Physical disability; Severe medical issue that cannot be controlled by medication and disrupts the life of the child and family; Mental health disorders." Scope: "funding for hospital and household costs, specialized care, medical treatments and therapies"
AGES: children
COST: n/a (it gives money)
ROUTE: not stated
URLS: registry via https://www.york.ca/views/ajax — LOADED-OK
CONTACT: not published in the registry entry
CURRENCY_EVIDENCE: named on the Region's live registry; "has helped almost 14,000 seriously ill children"
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: unknown — MUST be checked against notes/provincial_funder_register.md before treating as new
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A diagnosis-gated family fund named by a service manager. The standing fact says do not sweep funders, but a Region naming one specifically is a different signal from an aggregator listing.
SOURCE_SECTION: 03_cmsm.md — registry agency list §10

### 19. Children's Respite Flexible Funding (delivered in York by Kerry's Place)
KIND: program
CATCHMENT: York Region families
DISABILITY_HOOK: "to serve as an enhancement for families to access respite services in their community" — the disability gate is Kerry's Place's own developmental-disability mandate; the registry entry itself does not restate it → partial NO-ELIGIBILITY-PROSE on the disability condition
AGES: children
COST: n/a (it pays out)
ROUTE: "Families can only apply for these funds once a year (between January and mid-February) and there is no guarantee of the availability of these funds in future years."
URLS: registry via https://www.york.ca/views/ajax — LOADED-OK
CONTACT: via Kerry's Place (already carried as `loc_kerrys_place`)
CURRENCY_EVIDENCE: named on the Region's live registry
FINDER_CONFIDENCE: medium-high on the deadline, medium on the eligibility detail
ALREADY_CARRIED: the AGENCY yes (`loc_kerrys_place`); the FUNDING PROGRAM and its deadline, no
SUGGESTED_DISPOSITION: SHIP as DEPTH on `loc_kerrys_place`
RATIONALE: A hard annual application window (January to mid-February) that we carry nowhere. A family that misses it waits twelve months. Deadlines are the highest-value class of operational fact.
SOURCE_SECTION: 03_cmsm.md — registry program finds

### 20. Children's Treatment Network Brief Resource Service (BRS)
KIND: program
CATCHMENT: CTN families in York/Simcoe
DISABILITY_HOOK: "BRS may be used to assist children or youth with special needs and their families access funding, camps, respite and other services" — for families "who are waiting for service coordination, or are preparing for a transition"
AGES: CTN's range
COST: not stated
ROUTE: via CTN — CTN ACCESS 1-866-377-0286
URLS: registry via https://www.york.ca/views/ajax — LOADED-OK
CONTACT: CTN ACCESS 1-866-377-0286 (from the york.ca children-special-needs page)
CURRENCY_EVIDENCE: named on the Region's live registry
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no (the parent `loc_ctn_simcoe_york` yes)
SUGGESTED_DISPOSITION: SHIP as DEPTH on `loc_ctn_simcoe_york`
RATIONALE: It is the answer to "what do I do while I'm on the CTN waitlist" — a question our data currently cannot answer.
SOURCE_SECTION: 03_cmsm.md — registry program finds

### 21. Housing Support Services (HSS) — Social Worker for Housing York Inc. residents
KIND: program
CATCHMENT: "Households must: Reside in a Housing York Inc. building"
DISABILITY_HOOK: "Provides households with Social Worker supports that offer psycho-social assessments, case management, supportive counselling, referrals, and advocacy when managing situations, such as: Mental health concerns; Complex family dynamics; Tenant conflict; System navigation; Eviction prevention; Hoarding, clutter, housekeeping" and "Advocating for client needs, including for physical and mental health supports". Boundary the Region states itself: "People with severe primary mental health diagnosis may be better served by a mental health case manager or healthcare provider."
AGES: NO AGE GATE
COST: free
ROUTE: Community Support Services Intake Form (23-2056) → CISS.Intake@york.ca or fax 905-830-5023. Referral sources accepted include "Self · Family Member · Caregiver"
URLS: https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents — LOADED-OK · https://www.york.ca/media/101391/download?attachment — PDF-extracted (intake form 23-2056) · https://www.york.ca/media/121771/download?attachment — PDF-extracted (brochure, last-modified 2025-03-03)
CONTACT: 1-877-464-9675 ext. 73433 · CISS.Intake@york.ca · fax 905-830-5023
CURRENCY_EVIDENCE: brochure HTTP last-modified 2025-03-03, doc code 24-HS4-243
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A no-age-gate social work service for community-housing tenants with mental health concerns and hoarding, filed under a /seniors-services/ path. A caregiver can refer directly. The stated boundary (severe primary MH → case manager) is what stops a wrong referral.
SOURCE_SECTION: 03_cmsm.md — "COMMUNITY PARTNERSHIPS AND SUPPORT SERVICES" §1

### 22. Community Housing Family Support Worker (FSW)
KIND: program
CATCHMENT: DISPUTED — web page "individuals and families who live in community housing across York Region"; intake form 23-2056 "Live in York Region" only
DISABILITY_HOOK: **NO-ELIGIBILITY-PROSE.** No disability condition is stated anywhere. The hook is functional only — "income benefits system navigation", "Applying for tax credits, filing taxes and applying for income supports, such as Canada Pension Plan (CPP), Old Age Security (OAS) and Guaranteed Income Supplement (GIS)", "Keeping individuals and families in their homes and eviction prevention". Note ODSP and the DTC are NOT among the named supports
AGES: no age gate
COST: free
ROUTE: same intake form; "Households must: Live in York Region; Not receive Ontario Works; Have financial or program navigation concerns; Consent to service"
URLS: https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents — LOADED-OK · https://www.york.ca/media/121776/download?attachment — PDF-extracted, last-modified 2024-10-18 · https://www.york.ca/media/101391/download?attachment — PDF-extracted
CONTACT: 1-877-464-9675 ext. 73433 · CISS.Intake@york.ca
CURRENCY_EVIDENCE: brochure HTTP last-modified 2024-10-18
FINDER_CONFIDENCE: medium — real and current, but no disability prose and an unresolved catchment contradiction
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION (phone-ledger line opened)
RATIONALE: Free benefits-navigation help is directly useful to a disabled household, but two Region sources disagree on who can get it and the "Not receive Ontario Works" exclusion is unusual enough to need confirming.
SOURCE_SECTION: 03_cmsm.md — "COMMUNITY PARTNERSHIPS AND SUPPORT SERVICES" §2

### 23. Client Intervention and Support Services (CISS)
KIND: program
CATCHMENT: "Households must: Live in York Region; Not live in long-term care; Be 60 years of age or over; Consent to service"
DISABILITY_HOOK: not a disability gate — an age gate. But its functional assessment IS a disability assessment: ADLs "Bathing / Dressing / Eating / Toileting / Foot Care / Mobility … If yes, list the aids used"; IADLs including "Managing Money/Finances" and "Medication Management"; conditions including "Memory Problems · Parkinson's · Stroke · Mental Health"; and "8. Does the client have any of the following impairments?: Visual · Hearing · Speech". Areas of assistance include "Support for family members/caregivers"
AGES: 60+ — so only the 60–65 sliver falls inside the project's 0–65 frame
COST: free
ROUTE: intake form 23-2056 → CISS.Intake@york.ca / 1-877-464-9675 ext. 73433
URLS: https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents — LOADED-OK · https://www.york.ca/media/104416/download?attachment — PDF-extracted, last-modified 2025-01-08
CONTACT: 1-877-464-9675 ext. 73433 · CISS.Intake@york.ca · fax 905-830-5023
CURRENCY_EVIDENCE: brochure HTTP last-modified 2025-01-08
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP with the 60+ gate carried explicitly (or record as a boundary)
RATIONALE: Purpose is "help older adults delay or avoid placement in long-term care" — in frame at 60–65 only. Ship thin with the age gate stated, or the row will over-promise.
SOURCE_SECTION: 03_cmsm.md — "COMMUNITY PARTNERSHIPS AND SUPPORT SERVICES" §3

### 24. LOFT Crosslinks Street Outreach Van — York Region
KIND: program
CATCHMENT: "for people who are street involved, homeless and at risk of being homeless at various locations throughout York Region"
DISABILITY_HOOK: "Services include: Mental health and addiction resources; Crisis support, intervention and prevention…"; staffing "can include: mental health workers; harm reduction and outreach workers; peer support workers; housing outreach workers"
AGES: not stated
COST: "Services and supplies are provided at no cost to eligible clients."
ROUTE: "To schedule a meeting place and time with the Street Outreach Van, call 1-866-553-4053 or text 416-274-4972." Hours "Seven days a week from 2 p.m. to 9 p.m. excluding STAT holidays."
URLS: https://www.york.ca/support/street-outreach — LOADED-OK
CONTACT: 1-866-553-4053 · text 416-274-4972
CURRENCY_EVIDENCE: current published hours and two live contact channels on the Region's own page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (parent org `loc_loft_community_services` yes)
SUGGESTED_DISPOSITION: SHIP + DEPTH on `loc_loft_community_services`
RATIONALE: A text-first mobile mental-health outreach service — the text channel matters for someone who will not phone. Our LOFT row has no York street-outreach arm and no York-facing contact.
SOURCE_SECTION: 03_cmsm.md — "LOFT Crosslinks Street Outreach Van"

### 25. York Region Adult Day Programs
KIND: program
CATCHMENT: York Region; referred by Ontario Health atHome
DISABILITY_HOOK: "For adults over the age of 18 who live with enhanced cognitive impairments and physical disabilities, socially isolated…"; "For adults over the age of 18 who are frail, socially isolated, or diagnosed with dementia (including Alzheimer's disease), an acquired brain injury or aphasia…". EXCLUSIONS: "Individuals are not eligible if they require the following: Management of severe disinhibited behaviours or disruptive agitation; Management of any behaviours that are threatening to other clients or staff"
AGES: "18 years or older"
COST: "Each program has a daily fee for service. Subsidies are available for qualified participants upon intake to the program." NO FIGURE PUBLISHED → phone-ledger line opened
ROUTE: "To be referred to our Adult Day Programs, contact Ontario Health atHome Support Services at 1-888-470-2222." Waitlisted, with virtual programs offered while waiting
URLS: https://www.york.ca/health/seniors-services/adult-day-programs — LOADED-OK
CONTACT: Christina Burns, 1-877-464-9675 ext. 76079, Mon–Fri 8:30–4:30
CURRENCY_EVIDENCE: page uses current "Ontario Health atHome" naming (not the dissolved LHIN) and a live named staff contact
FINDER_CONFIDENCE: high on the program; the fee and the program LOCATIONS are unpublished
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP (thin — fee and locations to the phone ledger)
RATIONALE: An 18+ day program that names ABI and aphasia explicitly and offers caregiver respite. Filed under /seniors-services/, which is why it was missed. Also links directly to Mobility On-Request.
SOURCE_SECTION: 03_cmsm.md — "The /health/seniors-services/ silo"

### 26. York Region Short Stay Respite Program
KIND: program
CATCHMENT: York Region; beds at Newmarket Health Centre and Maple Health Centre
DISABILITY_HOOK: "Short stay beds are available for seniors and adults with disabilities to use while their regular caregivers are on vacation or need a rest. The Short Stay/Respite program offers family members relief from the physical, mental and emotional demands of caring for their loved ones."
AGES: 18+ (the homes are stated as "eligible adults 18 years and older")
COST: not stated
ROUTE: "For adults who require complex or secured care, contact Central Ontario Health atHome to request a Short Stay/Respite bed in a long-term care home. Telephone: 1-888-470-2222." Warning: "if you wish to use these services during the peak holiday season you are encouraged to book well in advance"
URLS: https://www.york.ca/health/seniors-services/long-term-care-homes — LOADED-OK · https://ontariohealthathome.ca/long-term-care/short-stay/ — linked, not loaded
CONTACT: Ontario Health atHome 1-888-470-2222; homes 1-866-967-5582
CURRENCY_EVIDENCE: current Ontario Health atHome naming and links; a live operational notice about driveway repairs at Newmarket Health Centre
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Bed-based respite for a disabled adult — a category York families otherwise reach only through Passport/SSAH dollars. Fills part of `respite_provider` for adults.
SOURCE_SECTION: 03_cmsm.md — "The /health/seniors-services/ silo"

### 27. York Region Convalescent Care Program
KIND: program
CATCHMENT: "available to York Region residents while they recover from an accident or illness"; beds at Newmarket Health Centre and Maple Health Centre
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE on disability specifically — the gate is post-hospital recovery. In scope as a discharge-crisis answer for a newly disabled adult
AGES: adults 18+ (via the homes' stated eligibility)
COST: "This service is provided at no cost. Costs such as a telephone are extra."
ROUTE: "Contact the Ontario Health atHome Support Services to request a convalescent care bed. Telephone: 310-2222 (no area code required)". Cap: "Residents are entitled to a maximum of 90 days of convalescent care."
URLS: https://www.york.ca/health/seniors-services/long-term-care-homes — LOADED-OK
CONTACT: 310-2222; homes 1-866-967-5582
CURRENCY_EVIDENCE: current OH atHome naming; live operational notice on the page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP (thin)
RATIONALE: A free, time-boxed post-hospital bed with a hard 90-day cap. A family in a discharge crisis needs to know it exists and that it ends.
SOURCE_SECTION: 03_cmsm.md — "The /health/seniors-services/ silo"

### 28. York Region Community Investment Fund — 2026 funded projects
KIND: resource / grant index
CATCHMENT: York Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (it is a funder programme for agencies, not a family benefit). Individual funded projects are disability-gated — see records 29–31
AGES: n/a
COST: n/a
ROUTE: agency-facing. Open call: "Deadline to Apply: Tuesday, September 1, 2026 at 4:30 pm"
URLS: https://www.york.ca/business/assistance-non-profits/community-investment-fund — LOADED-OK · https://www.york.ca/business/assistance-non-profits — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: an open application deadline of 2026-09-01 and an information session dated 2026-08-14 — current to this month
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE as a row; DEPTH as a source
RATIONALE: The brief's "a service manager's grant list is itself a program index" pattern. Produced 18 agency leads. Filed under /business/, which is why no disability-shaped crawl reaches it. Not itself a family benefit.
SOURCE_SECTION: 03_cmsm.md — "THE SERVICE MANAGER'S GRANT LIST"

### 29. VHA Home Healthcare — "Rebound and Reclaim" (York Region)
KIND: program
CATCHMENT: York Region (Region-funded 2026)
DISABILITY_HOOK: "Comprehensive cleaning services and ongoing support to individuals with serious mental illness and/or physical disabilities, at-risk of eviction."
AGES: not stated
COST: not stated (Region-funded)
ROUTE: not stated in the Region's entry
URLS: https://www.york.ca/business/assistance-non-profits/community-investment-fund — LOADED-OK · https://www.vha.ca/ — linked, not loaded
CONTACT: not published in the grant entry
CURRENCY_EVIDENCE: on the Region's 2026 funded-projects roster
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The most explicitly disability-gated grant on the roster, and a service category — heavy-clean eviction prevention for disabled tenants — we carry nowhere in Ontario.
SOURCE_SECTION: 03_cmsm.md — CIF §1

### 30. CHATS — "Hoarding/Tenancy Risk Reduction Services" (York Region)
KIND: program
CATCHMENT: York Region (Region-funded 2026)
DISABILITY_HOOK: "Support to low-income adults living with mental illness, specifically hoarding disorder, to achieve sustainable and positive behaviour change that reduces risk of housing loss."
AGES: adults — NOT seniors-only despite the agency's name (Community and Home Assistance to Seniors)
COST: not stated
ROUTE: not stated in the Region's entry
URLS: https://www.york.ca/business/assistance-non-profits/community-investment-fund — LOADED-OK · https://chats.on.ca/ — linked, not loaded
CONTACT: not published in the grant entry
CURRENCY_EVIDENCE: on the Region's 2026 funded-projects roster, twice (a service grant and an org-development grant)
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A hoarding-disorder-specific tenancy service for ADULTS. The trap is the agency name — a seniors-filtered sweep would drop it, and the eligibility prose says adults.
SOURCE_SECTION: 03_cmsm.md — CIF §2

### 31. Krasman Centre (Lance Krasman Memorial Centre for Community Mental Health)
KIND: provider
CATCHMENT: York Region; the food programme is "northern Georgina and Georgina Island First Nation"
DISABILITY_HOOK: "Peer Support Pathways to Well-being — Peer-based recovery education group services that will provide access to immediate support and mental health resources."
AGES: not stated
COST: not stated
ROUTE: not stated in the Region's entry
URLS: https://www.york.ca/business/assistance-non-profits/community-investment-fund — LOADED-OK · https://krasmancentre.com — linked, not loaded
CONTACT: not published in the grant entry
CURRENCY_EVIDENCE: on the Region's 2026 funded-projects roster with two named current projects; independently named by YSSN as a Streamlined Access partner (orchestrator §B5)
FINDER_CONFIDENCE: medium-high (two independent sources)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Peer-run consumer/survivor organisation — a category with zero York coverage. Two independent Region-adjacent sources now name it, which lifts it above the other grant leads.
SOURCE_SECTION: 03_cmsm.md — CIF §4

### 32. Chippewas of Georgina Island — "Circle of Care Team"
KIND: program
CATCHMENT: "for both on- and off-Georgina Island Reserve Indigenous residents across York Region"
DISABILITY_HOOK: "Culturally grounded mobile wellness team that provides wraparound mental health and addictions support, including aftercare"
AGES: not stated
COST: not stated
ROUTE: not stated in the Region's entry
URLS: https://www.york.ca/business/assistance-non-profits/community-investment-fund — LOADED-OK · https://georginaisland.com/ — linked, not loaded
CONTACT: not published in the grant entry
CURRENCY_EVIDENCE: on the Region's 2026 funded-projects roster
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: An Indigenous-specific mental-health and addictions service with a REGION-WIDE catchment. York has zero Indigenous-service coverage in the inventory.
SOURCE_SECTION: 03_cmsm.md — CIF §11

### 33. Homelessness Prevention Program (HPP) — York Region
KIND: program
CATCHMENT: York Region households NOT receiving OW/ODSP
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE on disability — it is an income-tested program. IN SCOPE by the brief's income-with-a-disability-hook test only indirectly: it is the ONLY door for a disabled adult on CPP-D alone or with an ODSP application pending, who is excluded from the Housing Stability Program we already carry
AGES: not stated
COST: income-tested; published table 1 person $47,952 → 7+ $126,870
ROUTE: covers first AND last month's rent, mortgage arrears, landlord-tenant mediation
URLS: https://www.york.ca/support/housing/rent-and-utility-assistance — LOADED-OK by sub-agent B
CONTACT: see 03_sub_housing.md
CURRENCY_EVIDENCE: published current income table
FINDER_CONFIDENCE: high (sub-agent B)
ALREADY_CARRIED: no — we carry only its OW/ODSP-only sibling `prog_york_housing_stability`
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fixes a live wrong answer: our current row would tell a disabled non-recipient to apply to a program that will refuse them.
SOURCE_SECTION: 03_sub_housing.md; 00_corrections_03_cmsm.md §2

### 34. Request for Modified Accessible Unit + the accessible building-selection catalogue (Housing York Inc.)
KIND: program (an access route inside a program we carry)
CATCHMENT: York Region subsidized-housing applicants and Housing York Inc. tenants
DISABILITY_HOOK: physician-completed form 22-2077, with the stated gate "the use of a scooter or walker does not necessarily qualify"
AGES: not stated
COST: n/a
ROUTE: three doors — (1) Request for Modified Accessible Unit at application; (2) approval switches you to a parallel ACCESSIBLE building-selection catalogue, under a one-offer-only rule since 2021-01-01; (3) sitting tenants use HYI's Request for Internal Transfer + Medical Verification Form and do NOT restart on the wait list
URLS: https://www.york.ca/resource/request-modified-accessible-unit · /resource/applicant-accessible-building-selection-form · /resource/applicant-non-accessible-building-selection-form — all in sitemap, loaded by sub-agent B
CONTACT: see 03_sub_housing.md
CURRENCY_EVIDENCE: form number 22-2077; the 2021-01-01 one-offer rule
FINDER_CONFIDENCE: high (sub-agent B)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP as DEPTH on `prog_york_housing_subsidy`
RATIONALE: The disability access route into York's subsidized housing, in three parts, none of which our row currently describes.
SOURCE_SECTION: 03_sub_housing.md; 00_corrections_03_cmsm.md §3

### 35. York Region OW discretionary/mandatory special-supports layer
KIND: program (the local layer on rows we carry provincially)
CATCHMENT: York Region
DISABILITY_HOOK: the door is OPEN — no York equivalent of Toronto's "can only be granted to persons in receipt of OW or ODSP". Two published gate sentences both admit non-recipients: the dental one (record 1) and the Funerals Handbook, May 2025 — "This benefit is available for those who pass away while receiving assistance from Ontario Works (OW), Ontario Disability Support Program (ODSP) or/and Assistance for Children with Severe Disabilities (ACSD), as well as for deceased York Region residents who do not have enough money in their estate to cover funeral expenses and are determined eligible for assistance."
AGES: n/a
COST: Vision — frame $42.20, case $2.00, SV CR39 $68.50 … PALs 1.67 $461.00, new lenses+frames every 3 years. Funerals — Basic $1,770 / Traditional $4,270 / Burial $1,300 / Cremation $620, $1.20/km over 40km, $100 clergy, $30 BAO
ROUTE: Access York 1-877-464-9675; Housing Stability Program has its own line 1-888-256-1112
URLS: see 03_sub_ow_benefits.md for the full URL table
CONTACT: Access York 1-877-464-9675
CURRENCY_EVIDENCE: Funerals Handbook May 2025; Dental Handbook December 2025
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partially (provincial rows only; no local layer)
SUGGESTED_DISPOSITION: SHIP the caps + the appealability split; ABSENCE for a consolidated schedule
RATIONALE: MANDATORY (SBT-appealable): guide dog, medical transportation ≥$15/mo, diabetic supplies, surgical supplies, drug coverage, children's vision, assistive-device contribution — York publishes no local figures for any. DISCRETIONARY (not appealable): adult dental/dentures, adult vision, prosthetics/orthotics, funerals, employment-related expenses, moving costs. Established from York's own appeals page ("You cannot appeal an eligibility decision for a benefit that is discretionary") + OW Directive 7.1. The funeral trap — York pays nothing if a contract is signed before approval — is the highest-consequence single fact.
SOURCE_SECTION: 03_sub_ow_benefits.md

### 36. ABSENCE — York publishes no consolidated discretionary-benefits schedule
KIND: absence
CATCHMENT: York Region
DISABILITY_HOOK: n/a
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: all nine /support/ontario-works/ pages — LOADED-OK and raw-HTML grepped; York's OW Resources library — exactly three documents; three eScribe council PDFs — PDF-extracted
CONTACT: n/a
CURRENCY_EVIDENCE: 3,292-URL sitemap sweep, `discretion` = 0 hits
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Unlike peer CMSMs (Bruce, Peterborough, DNSSAB) York publishes no allowable-expenses chart. Method is named and multi-modal (sitemap + raw-HTML accordion grep + resource library + on-site Solr + council PDFs), not fetch-only. ⚠ Sub-agent A's caution: york.ca's `?search_api_fulltext=` form is INERT and returns "Enter a search query" — never record an absence off it.
SOURCE_SECTION: 03_sub_ow_benefits.md; 03_cmsm_hunt.md §5

### 37. VERIFY-OR-REMOVE — `prog_york_home_repair_program`
KIND: absence (contested)
CATCHMENT: York Region
DISABILITY_HOOK: n/a — the concern is that the row may describe a program that does not exist for homeowners
AGES: n/a
COST: York's Ontario Renovates is OPHI capital repair for HOUSING PROVIDERS, $50K/unit forgivable loan
ROUTE: applications closed 4:30 p.m. February 28, 2020
URLS: five direct homeowner-program URL probes — all 404; no sitemap match
CONTACT: n/a
CURRENCY_EVIDENCE: absent from the 2024 Housing Solutions Progress Report; the only homeowner trace is a *planned* 2014 pilot
FINDER_CONFIDENCE: medium-high (sub-agent B explicitly declined to treat york.ca's JS-only site search as evidence)
ALREADY_CARRIED: YES — this is a row we ship today
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION → likely ABSENCE
RATIONALE: The most serious item in this file family. If confirmed, we are telling disabled York homeowners to apply for something that ended — the same failure mode the Toronto sweep found with Toronto Renovates. Must be settled before the next release.
SOURCE_SECTION: 03_sub_housing.md; 00_corrections_03_cmsm.md §1
