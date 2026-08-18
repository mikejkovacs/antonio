# 211 Central index — independent verification against each organisation's OWN live website

Verifier sub-agent. Method: `curl` with a desktop UA, HTML tag-stripped to text, then literal quoting.
All fetches performed 2026-08-18. No WebSearch used. No page required the `r.jina.ai` fallback —
every site returned HTTP 200 with server-rendered content (no JS-only empty shells).

**Global load summary**

| # | Org | URL fetched | Result |
|---|-----|-------------|--------|
| 1 | Cota | https://www.cotainspires.ca → redirects to https://cotainspires.ca/ | LOADED-OK (200) |
| 2 | PACE Independent Living | https://www.pace-il.ca/ | LOADED-OK (200) |
| 3 | Variety Village | https://www.varietyvillage.ca/ | LOADED-OK (200) |
| 4 | DANI | https://www.dani-toronto.com/ | LOADED-OK (200) |
| 5 | SAAAC | https://saaac.org/ | LOADED-OK (200) |
| 6 | SMILE Canada | https://www.smilecan.org/ | LOADED-OK (200) |
| 7 | Community Access Learning Centre | http://www.calcentre.ca → https://www.calcentre.ca/ | LOADED-OK (200) |
| 8 | Canadian Helen Keller Centre | http://www.chkc.org → https://www.chkc.org/ | LOADED-OK (200) |
| 9 | Catching Stars Social Club | https://www.catchingstarssocialclub.ca/ | LOADED-OK (200) |
| 10 | Salvation Army Broadview Village | https://www.broadviewvillage.ca/ → https://broadviewvillage.ca/ | **LOADED-OK but TLS certificate has EXPIRED** — plain `curl` fails with "SSL certificate problem: certificate has expired"; content retrieved with `curl -k`. A caregiver in a normal browser will hit a full-page security interstitial. |

---

## 1. Cota — https://cotainspires.ca

**(a) Site loads:** LOADED-OK. `www.cotainspires.ca` 301s to the apex `cotainspires.ca`.

**(b) Program still present and described as currently running:** CONFIRMED, on
https://cotainspires.ca/developmental-services/ — both halves of the 211 record.

Dual diagnosis case management, exact words:
> "Dual Diagnosis Case Managers provide individualized support to adults (16+ years) living with a co-occurring developmental disability and a diagnosis of serious mental illness and live in the City of Toronto."
> "A dedicated portion of our Dual Diagnosis Case Management service reserved for people living with a dual diagnosis who are involved with the justice system."
> "This service accepts both self-referrals and referrals from other agencies/organziations." (typo in original)

Supportive housing, exact words:
> "Dual Possibilities is a 24/7 supportive housing program for 10 individuals with a dual diagnosis (a developmental disability and co-occurring mental illness). The program, which is offered in partnership with Vita Community Living Services, provides a wide range of supports to the residents including rent subsidized accommodation, assistance with meal preparation, medication management and skill-building activities…"
> "Madison is a 24/7 supportive housing program for eight (8) individuals with a dual diagnosis (a developmental disability and co-occurring mental illness)."

Also present on the same page (beyond the 211 record, worth carrying): **Adult Protective Services Worker (APSW) Program**, **Specialized Care Program**, **Transitional Aged Youth (TAY) Program**, and **Modular Housing** (44-unit Mid-Toronto / Dufferin-College and 56-unit Southwest Scarborough sites, "six (6) such units at each site" for people with developmental disabilities).

**(c) DATED evidence of current operation:** WEAK / MIXED.
- Footer stamp: "COTA Health © 2025" — a 2025 stamp, not 2026.
- News items on the homepage are undated in the rendered text ("A New Anchor Support Program Takes Root"; "June is Brain Injury Awareness Month: Community, Creativity & Connection"; "A Place to Call Home: Reflections on National Housing Day"). One link slug carries a year: `https://cotainspires.ca/biam2025/` → Brain Injury Awareness Month **2025**.
- No 2026 date found anywhere I fetched. No online intake form with a current date; referral is by downloadable application form / phone.
- The contact page still carries a COVID-era label: "Administrative Office - Restricted Access - COVID-19".
- **Conclusion: I could not confirm a 2026 date on Cota's site.** The programs are described in the present tense with live referral routes, but the freshest dated artefact is 2025.

**(d) Published catchment / service area:**
> "Cota provides a variety of Developmental Services across the City of Toronto and the GTA/Southern Ontario."

Dual Diagnosis Case Management is Toronto-only ("live in the City of Toronto"), delivered through Integrated Service Teams aligned to Ontario Health Teams:
> "Cota's North York IST is aligned with both the North Western Toronto OHT and North York Health Partners OHT · Cota's Scarborough IST is aligned with the Scarborough OHT · Cota's Toronto West IST is aligned with both the Toronto West OHT and Toronto Mid-West OHT · Cota's Toronto East IST is aligned with the Downtown East OHT and East Toronto Health Partners OHT"

APSW: "Cota's APSW program eligibility requires that the referred person currently resides within the City of Toronto borders."

**(e) Eligibility prose establishing disability relevance (exact words):**
> "adults (16+ years) living with a co-occurring developmental disability and a diagnosis of serious mental illness"
> APSW: "adults with developmental disabilities who have lower support needs (based on their Support Intensity Scale assessment); and who are living with a caregiver(s) 50+ years of age; and want to live more independently in the community"

**(f) Published phone / address:**
- Main: **416 785 9230** (referrals: "call: 416 785 9230 extension 8793")
- Administrative Office: 550 Queen Street East, Suite 201, Toronto, Ontario, M5A 1V2
- Satellite offices: 219 Dufferin St., Unit 1B, Toronto, ON M6K 3J1 · 50 Fairfax Crescent, Toronto, ON M1M 1R4
- Email: info@cotainspires.ca · feedback@cotainspires.ca
- Charitable Tax Number: 12196-9661-RR0001

**(g) Fees/costs published:** NO. No fee is stated for any developmental service. Referral routing for most programs is via **Developmental Services Ontario – Toronto Region, 1 (855) 372-3858** (stated for APSW, Dual Possibilities, Madison, and TAY), which implies MCCSS-funded/no-fee, but the site does not say so.

---

## 2. PACE Independent Living — https://www.pace-il.ca

**(a) Site loads:** LOADED-OK.

**(b) Programs still present and currently running:** CONFIRMED — all three elements of the 211 record.

Attendant Outreach (https://www.pace-il.ca/attendant-outreach-new):
> "Attendant Outreach services are provided on a pre-booked basis. These services are provided between the hours of 6:00 a.m. to midnight, seven-days a week and can be offered in the individual's home, school or workplace."

Supportive Housing (https://www.pace-il.ca/supportive-housing):
> "PACE provides support services 24-hours a day seven-days a week for pre-booked daily services as well as urgent and unscheduled services, in nine supportive housing sites in approximately 100 units."

Acquired brain injury: a dedicated ABI supportive-housing site plus an ABI day program.
> Edwards Manor "(ABI services)" — "Our Edwards Manor program provides support to individuals living with the effects of an acquired brain injury (ABI) in their own studio apartment."

**(c) DATED evidence of current operation:** STRONG.
- Footer: "©2026 Copyright PACE Independent Living".
- News post: "Acquired Brain Injury Day Programming - Summer — Summer programs have started at our ABI Day Program. View the full calendar here" linking to a file dated in its path: `/sites/default/files/2026-07/PACE Summer Programs 2026 - Calendar Only.pdf` — a **2026** summer program calendar.
- News post: "PACE Welcomes New Board Members" naming "Rory Burke, Greg Kaplan, Margaret Nott, and Harriet Thornhill" and departing members.
- Live staff directory with current vacancies marked ("Vacant — Manager, Finance"), which reads as maintained.

**(d) Published catchment / service area:** Toronto.
> "PACE is one of nine service providers that work together to assess applicants applying for attendant outreach personal support services who live in the city of Toronto."
> "Funding for PACE is provided by Ontario Health Toronto Region"

All nine supportive housing sites are Toronto addresses (listed under (f)).

**(e) Eligibility prose establishing disability relevance (exact words):**
> "To be eligible applicants must: Be insured under the health Insurance Act of Ontario (i.e. possess a valid Ontario Health Card) · Be at least 16 years of age or older · **Have a permanent physical disability and require physical assistance with activities of daily living such as bathing, dressing, transferring and toileting. We provide services to individuals with a variety of disabilities including, but, not limited to multiple sclerosis, cerebral palsy, spinal cord injuries, acquired brain injuries, muscular dystrophy and Huntington disease.** · Be able to direct their own services. This means communicating and training the staff about what you want done, when you want it done and how. Be able to have any medical/professional needs met in the community"

> "Applicants must require assistance with activities of daily living in order to be considered eligible for attendant outreach services, (i.e. bathing, meal preparation), and applicants who require homemaking assistance only are not eligible to receive attendant outreach services."

Service cap, exact words:
> "Approved applicants are eligible to receive up to 21 hours of personal support/week maximum unless PACE approval has been given."

Waitlist priority, exact words:
> "Priority is currently being given to applicants who: are in, attempting to leave, or have left an abusive situation; are being discharged from a hospital or another health service facility, or are at risk of being admitted to a facility if the applicant does not have attendant outreach services; have a failing or absent personal support system…; are in a situation where their safety is at risk due to lack of services."

Intake route (important routing fact — PACE is **not** the front door):
> "Interested individuals need to complete and submit the Attendant Service application. The completed application is sent directly to the Attendant Service Application Centre (ASAC) at the Centre for Independent Living in Toronto (CILT) for processing. The ASAC manages the application process and the waiting list on behalf of the five participating agencies."
> "Call 416-599-2458 and they will assist you with the application process"

*(Note an internal inconsistency in PACE's own copy: "nine service providers" on the Attendant Outreach page vs "the five participating agencies" on the same page. Reporting as found, not resolving it.)*

**(f) Published phone / address:**
- Head office: **970 Lawrence Ave. West, Suite 210, Toronto, ON M6A 3B6 · Tel. 416-789-7806 · Fax 416-789-7807 · pace@pace-il.ca**
- Centralized Scheduling: **416-789-4689**
- ASAC/CILT intake: **416-599-2458**
- Supportive housing sites (units): Bathurst/Prince Charles, 3270 Bathurst St., Unit 1A, M6A 3A8 (14) · Broadway, 12 Broadway Ave., Unit 107, M4P 3G9 (19) · Caboto Terrace, 3050 Dufferin St., Suite 107, M6B 4G3 (12) · Henry Lane, 25 Henry Lane Terrace, Unit 442, M5A 4B6 (18) · The Joanne Wilson Program, 310–20 Palace Street, M5A 0J4 (10) · Windward Cooperative, 34 Little Norway Cres., Suite 310, M5V 3A3 (10) · Yonge Street, 877 Yonge St., M4W 3M2 (12) · Edwards Manor (ABI services), 340 Royal York Rd., Unit 317, M8Y 2P9 (10). Also listed: The Paula Cassin Learning Centre, 300 New Toronto Street, Unit 1, M8V 2E8.
- Charitable # 107820441-RR0001

**(g) Fees/costs published:** NO fee is published for attendant outreach or supportive housing. PACE is funded by Ontario Health Toronto Region. Rent is explicitly separate from PACE:
> "Clients live in their own apartments and hold the necessary lease which is not connected to PACE."
> "Do you also require subsidy? If so, please visit the rent geared to income housing page on the City of Toronto website."

---

## 3. Variety Village — https://www.varietyvillage.ca

**(a) Site loads:** LOADED-OK.

**(b) Programs still present and currently running:** ALL CONFIRMED.
- Adapted sport/fitness facility: "Discover 168,000 square feet of fully accessible space built for fitness, fun, and community." "Variety Village is Toronto's leading inclusive community hub for fitness, recreation, and adaptive sports."
- Integrated camps: dedicated Camp section, running year-round (Summer, PA Day, Holiday Break).
- Adult Day Program: dedicated page, **actively recruiting**.
- **Membership financial subsidy: CONFIRMED** (full terms below).

**(c) DATED evidence of current operation:** STRONG — the strongest of the ten.
- Site-wide banner: **"DISCOVER WHAT'S NEW THIS FALL. VIEW OUR 2026 FALL PROGRAM GUIDE."**
- Adult Day Program page: **"September 2026 Intake Now Open"** with a live "Adult Day Application Form".
- Membership fee table: **"Prices in effect as of October 1, 2025."**
- Camp registration open dates: "Wednesday, February 4, 2026 - Registration Opens for Members"; "Wednesday, February 11, 2026 - Registration Opens for Members".
- Linked live documents: `Pool-schedule-Jun-29-Aug-30-2026-revised.pdf` (uploads/2026/07/), `Donor-Impact-Report-2026-1.pdf` (uploads/2026/04/), "Impact Report 2026", `Strategic-Plan-2025-Final.pdf` (uploads/2025/11/).
- Footer: "All rights reserved - 2026".
- Live commerce portal: `varietythechildrenscharityontario.my.site.com/s/membership` and `/s/registration`.

**(d) Published catchment / service area:** No restrictive catchment. The facility is a single Scarborough site open to all; the charity also states partner delivery across Ontario:
> "We work with community leaders like MLSE, regional municipalities, and the YMCA to offer our programming through partner facilities across Ontario."

**(e) Eligibility prose establishing disability relevance (exact words):**

Adult Day Program eligibility — this is the load-bearing quote:
> "Program Eligibility: **18 years of age or older. Identify as a person with a disability.** Be able to participate in a group setting with appropriate support. Have personal care needs that can be managed independently or with a support worker provided by the participant/family. Demonstrate interest in developing life skills, building friendships, and engaging in community-based activities."

Camps with explicit disability targeting:
> Camp Explorers (ages 4-10, 1:3 ratio): "supports campers with disabilities in developing emotional regulation and positive play behaviours…"
> Community Explorers (6-12, 1:3): "helps campers with disabilities learn about the world around them…"
> Trip Explorers (8-14, 1:3): "is for campers with disabilities to all about learning to explore the community with confidence." (grammar as in original)
> Sport & Social Camp (15+, 1:5): "is geared towards campers with a disability… **This camp runs from 1:00 p.m. to 8:00 p.m. and qualifies as a respite program.** Dinner is provided… 1:1 support is limited for this camp, and extended care is not available."
> Autism-specific: "In partnership with Autism Ontario, we offer a dedicated camp experience for children and youth with autism. This program is tailored to meet the unique needs of each camper, with trained staff, thoughtful programming, and a strong focus on inclusion and success."
> Camp Connect: Teens (10-17, 1:5) and Camp Connect: Adults (18+, 1:5).
> Note: Camp Explorers / Community Explorers / Trip Explorers each require "An intake meeting… before finalizing registration, to schedule an intake, please email programs@varietyontario.ca."

**(f) Published phone / address:**
- **3701 Danforth Avenue, Scarborough, Ontario M1N 2G2 · Phone (416) 699-7167 · Fax (416) 699-3926 · info@varietyontario.ca**
- Membership: (416) 699-7167 · membership@varietyontario.ca
- Adult Day Program: dayprograms@varietyontario.ca · Camp intake: programs@varietyontario.ca
- Hours: "Monday to Friday: 6:00am – 10:00pm · Saturday: 8:00am-5:00pm · Sunday: 8:00am-5:00pm"
- Transit: "Our Wheel-Trans accessible facility has free parking, its own TTC stop, and can be reached by several bus routes." (12A from Victoria Park or Kennedy Station stops at 3701 Danforth; 20 from Main Street Station; 69B Warden South from Warden Station)
- Charitable Registration 12362 5618 RR0001 (Variety – the Children's Charity of Ontario)

**(g) Fees/costs published:** YES, extensively.

**★ THE MEMBERSHIP SUBSIDY — CONFIRMED, with terms. Exact words, from https://www.varietyvillage.ca/membership/ under the heading "Does Variety Village offer financial assistance for memberships?":**
> "Variety Village is committed to making fitness, recreation, and wellness accessible for all. **Membership subsidies are available for individuals and families who may need financial assistance, through Variety – the Children's Charity of Ontario (Foundation).**
> **Financial assistance is determined based on total household income. To apply, you must complete a financial assistance application and provide documentation to verify your household income.**
> Family memberships cover parents/guardians and children under 21 years living at the same address. **Applicants are also required to speak with one of our Membership Services Representatives and provide medical and financial information.**
> For more information or to start your application, email membership@varietyontario.ca or call 416-699-7167."

Also listed as a member perk: "**Financial Support Options for Eligible Participants**".

Subsidy terms NOT published (I could not confirm these — do not guess): the income threshold or cut-off, the percentage or dollar amount of the subsidy, the duration of an award, whether it renews, whether it extends to camp or programs as opposed to membership only, and turnaround time. The page states only that eligibility is income-tested and that a written application plus income documentation plus a phone conversation are required.

**Published membership fees (all include HST; "Prices in effect as of October 1, 2025. All fees subject to change."):**
- Annual (monthly for 12 consecutive months; "All annual memberships paid monthly include an administration fee"): Adult 21-64 **$67.48/mo** · Infant/Toddler 0-23 mos **$19.99** · Child 2-13 **$36.28** · Youth 14-20 **$42.90** · Senior 65+ **$41.92** · Family **$136.28** · Veteran (Individual) "*contact Membership"
- Four-Month (one-time payment due on start date): Adult **$375.10** · Infant/Toddler **$106.60** · Child **$194.75** · Youth **$231.54** · Senior **$225.65** · Family **$750.20**
- Cancellation: "Annual memberships cancelled before the end of the contracted period are subject to a cancellation fee ($50 for a single, $100 for a family)."
- Payment: "We accept credit cards including MasterCard, Visa, and American Express." (No cash/debit mentioned.)

**Camp cost facts:**
> "You don't need a Variety Village membership to attend camp. Our programs are open to everyone, with registration options available for both members and non-members."
> "Variety Village members receive discounted camp rates and early access to registration."
> **1:1 support: "1:1 support costs $690.00/week, prorated for short weeks and is in addition to the camp fee."** — "We require campers to have 1:1 support if the individual: Requires assistance with personal care, for example transferring, toileting, feeding, and personal hygiene." "Please note that 1:1 campers will be waitlisted until their intake with the 1:1 Supervisor has been completed."

Adult Day Program fee: **NOT published.** The page gives structure and intake but no price. Two streams:
> "2-Day Stream / 5-Year Program … Tuesdays and Thursdays from 9:00–3:30pm"
> "3-Day Stream / 3-Year Program … Mondays, Wednesdays, and Fridays from 9:00–3:30pm"

---

## 4. DANI (Developing And Nurturing Independence) — https://www.dani-toronto.com

**(a) Site loads:** LOADED-OK.

**(b) Programs still present and currently running:** CONFIRMED — all four named in the 211 record have live dedicated pages: **ACE (Abilities Community Empowerment)**, **WorkWise Supported Employment**, **Residential**, plus **Skills Training Employment Program (STEP)**, Recreational, and Social Enterprises.

ACE, exact words:
> "DANI's responsive programming utilizes dynamic group sizes, small and large, in our activities. These activities support our participants to achieve the objectives laid out in their person-directed Goal Action Plan."
Five pillars: "Life Skills and Personal Development · Volunteering and Vocational Skills · STEM (Science, Technology, Engineering, Mathematics) · Health and Physical Wellness · Creative Arts and Expression".

WorkWise, exact words:
> "WorkWise addresses the critical employment gap facing neurodiverse adults through an evidence-based supported employment model combining comprehensive assessment, on-site workplace coaching, and sustained long-term support."
> "The combination of wage reimbursement and free comprehensive services removes traditional barriers to inclusive hiring…"
(Note: the WorkWise page is written to *employers*, not to families. The "no cost" language — "all with no cost, no additional liability, and full support" — is addressed to the employer.)

Residential, exact words:
> "Cost effective, high-quality, fully accessible housing, community spaces, and person-directed programming for adults who can not live independently and need extra support."
> "We uniquely employ live-in directors, who act as 'house parents', fostering family-like environments…"
> "We employ a unique triage system operated by a third party to review potential residents…"

**(c) DATED evidence of current operation:** STRONG.
- Transparency page: "**2025 ANNUAL REPORT** — This year's report highlights our growth to a nearly $3M organization and the expanding services we provide to neurodiverse adults." Downloadable Annual Reports for 2025, 2024, 2023; Financials for DANI and DANI's Place 2023/2024/2025; Curriculum Reviews 2025 and 2024 with "**Coming Soon 2026**".
- Published current metrics: "420+ Individuals Served Annually · 90% ACE Goal Success Rate · 90% Certification Rate In STEP · 55+ Job-ready positions supported · 180+ Volunteer Positions Created · 87% of donations go towards our initiatives".
- Public T3010 links published for both DANI and DPRS.
- One stale item: the ACE page still offers "the 2024-2025 Curriculum Review" for download.

**(d) Published catchment / service area:** No catchment statement. **Three campuses are published, and two of the three are in Vaughan, not Toronto** — worth flagging against a Toronto-only index entry:
> "Clark Campus — 501 Clark Avenue West, Vaughan, ON, L4J 4E5"
> "Magnetic Campus — 401 Magnetic Drive, Toronto, ON, M3J 3H9"
> "DANI's Place — 174 Crestwood Road, Vaughan, ON, L4J 1A6"

**(e) Eligibility prose establishing disability relevance (exact words):**
> Homepage: "We empower every adult with developmental disabilities to grow and thrive through personal development, community integration, and a focus on individual strengths."
> Site title: "DANI | A Full Continuum of Services for Neurodivergent Adults"
> "Providing Life-Changing Opportunities for Individuals with Developmental Disabilities"
> WorkWise: "As the population of adults with autism and intellectual disabilities continues to grow…"
> Residential: "for adults who can not live independently and need extra support"

**No formal eligibility criteria list (age floor, diagnosis requirement, funding requirement, DSO route) is published anywhere I fetched.** This is a real gap — I could not confirm how a family qualifies or applies.

**(f) Published phone / address:**
- **(905) 889-3264 · info@dani-toronto.com**
- Three campuses as listed in (d).
- Charity Number 836163329RR0001

**(g) Fees/costs published:** NO. No fee, no funding-source guidance, no Passport/MCCSS mention for families anywhere I fetched. The only cost language is the employer-facing "no cost" for WorkWise and an operational claim on the residential page: "reduces operational costs by up to 50%".

---

## 5. South Asian Autism Awareness Centre (SAAAC) — https://saaac.org

**(a) Site loads:** LOADED-OK.

**(b) Programs still present and currently running:** CONFIRMED, with a full live catalogue at https://saaac.org/programs/, filterable by age (Preschool 1.5-6 / Primary-Junior 7-12 / Teens 13-20 / Adults 21+) and topic (Core Clinical Services / Ontario Autism Program (OAP) / Free Services / Fee for Service / Arts Programs / Camps & Recreation / Caregivers).

Fourteen live program pages: ABA Therapy Services · Speech-Language Therapy · Occupational Therapy (OT) · Entry to School · Visual Arts – Adult Foundations · Visual Arts – Advanced Program · Visual Arts – Youth Foundations · Visual Arts – Children's Foundations Program · Case Management · Urgent Response Services · SAAAC CARES · Healthy Living Program · Fit & Fun · Living'N'Learning Adult Day Program.

**(c) DATED evidence of current operation:** VERY STRONG — a dated news feed running to within two weeks of this check.
- "Making Every Step Count — News / Events — **August 6, 2026** — A Community Showed Up: **2026 Walk-A-Thon Raises Over $143,000**"
- "Teaching Daily Living Skills Using ABA Strategies — Caregivers — **July 23, 2026**"
- "Keeping Critical Supports Free — Caregivers — **June 24, 2026**"
- "SAAAC's 2026 Walk-A-Thon Raffle — **June 8, 2026**"
- "From Awareness to Acceptance — **April 1, 2026**"; "Unlock Creativity with Spring Visual Arts — **March 23, 2026**"; "Spring Movement Program Registration Open — **March 6, 2026**"; "Now Enrolling: Project ImPACT — **January 27, 2026**"
- Live intake: "New to SAAAC? Register now"; ABA page says "**Now booking for ages 2-17. Secure your spot today!**"
- Footer: "© SAAAC Autism Centre 2026."

**(d) Published catchment / service area:** No catchment restriction is published. Both Scarborough sites in the 211 record are confirmed. Note the site labels 705 Progress Ave as **Head Office** and 1870 Birchmount Rd as **Birchmount Campus**.
The contact page carries an access constraint worth recording: "**By Appointment Only**" and "our team will aim to respond to your inquiry within 24-48 hours."

**(e) Eligibility prose establishing disability relevance (exact words):**
> "At SAAAC Autism Centre, we have been igniting hope and empowering families with our evidence-based and culturally responsive support since 2008."
> ABA: "Applied Behaviour Analysis (ABA) is one of the most effective evidence-based interventions for Autism Spectrum Disorder (ASD)." "All programs are eligible or already funded by Ontario Autism Program (OAP) or other sources and meet every requirement of the College of Psychologist and Behaviour Analysts of Ontario (CPBAO)."
> Living'N'Learning eligibility, verbatim: "**21 years of age or older, or have completed high school · Able to eat independently and use the washroom independently · Able to participate comfortably in a busy group environment · Able to participate with a staff-to-participant ratio of 1:4 or 1:2**"
> Living'N'Learning: "The Living'N'Learning program supports young adults living with autism by helping them learn new and meaningful skills that encourage independent living." "In-person · Group program (up to 8 clients per classroom) · Mon-Fri: 9 AM – 3 PM"
> Registration route: "For inquiries, please reach out directly to our Intake Team at 416-289-0100, ext 107. **If eligible, you will be placed on the program waitlist.**"
> Cultural scope beyond South Asian: "Empowering professionals to assist Cantonese, Mandarin, Tagalog-speaking autism caregivers"

**(f) Published phone / address:**
- **Head Office: 705 Progress Ave Unit 63, Scarborough, Ontario M1H 2X1**
- **Birchmount Campus: 1870 Birchmount Road, Scarborough, Ontario M1P 2J7**
- **Call 416-289-0100** (Intake Team at **ext 107**)
- info@saaac.org · Charity #822333829RR0001

**(g) Fees/costs published:** YES, partially — the programs index has an explicit "Free Services" vs "Fee for Service" filter, and at least one program publishes a hard price:
> **Living'N'Learning Adult Day Program — "Fees & Funding: $120/day · Passport funding applicable"**

ABA is described as "eligible or already funded by Ontario Autism Program (OAP) or other sources"; no dollar figure is given for it.

> ⚠️ **FLAG for the 211 record reconciliation:** SAAAC's Living'N'Learning adult day program publishes **$120/day**, which is the exact figure the 211 record attributes to *Community Access Learning Centre* (item 7), whose own site publishes no fee at all. Both are Scarborough/Toronto adult day programs. This may be coincidence — $120/day is a plausible market rate — but given CALC does not publish it and SAAAC does, the 211 CALC fee should be treated as **unverified and possibly transposed**. I am not asserting a transposition, only that the CALC figure has no independent corroboration and an identical figure exists on a neighbouring record.

---

## 6. SMILE Canada — https://www.smilecan.org

**(a) Site loads:** LOADED-OK.

**(b) Both named programs still present and currently running:** CONFIRMED — dedicated pages at `/accessibility-fund` and `/hospital-support`, both listed in the primary nav under "Critical Services".

**(c) DATED evidence of current operation:** STRONG for the Accessibility Fund.
> "SMILE Canada gratefully recognizes the generous support of Islamic Relief Canada for helping make our **2025/26 Accessibility Fund** possible. Helping remove financial barriers so children and youth with disabilities can access the supports they need."
- Live event: "**RECFEST IS BACK!** This year, we celebrate **10 years of RECFEST**, SMILE Canada's largest annual celebration of inclusion and one of the biggest accessible sports and recreation events for children and youth with disabilities!"
- Published scale: "**1,400+ Families of kids with disabilities are registered with SMILE Canada.** Supporting families in 10+ languages."
- One internal staleness: the covered-items FAQ still reads "The following items are eligible to be covered by the **2024** SMILE Accessibility Fund" even though the funder credit says 2025/26. Flagging as-is — the covered-items list may be a year out of date.
- Live policy doc dated by path: `.../68d2fe550089baff427eecc7_SMILE Canada Zakat Policy.pdf`.

**(d) Published catchment / service area:** No geographic catchment is published for the Accessibility Fund. The Hospital Support Program names specific hospital sites:
> "**We currently serve families at SickKids, Holland Bloorview, and are working to expand our support to London Children's Hospital.**"
Office is in Scarborough. Racialized/newcomer focus is stated as: "Supporting refugee & evacuee families from; Palestine, Afghanistan, Syria, & Sudan." and "Our programs and services are designed to be culturally responsive, inclusive, and tailored to the unique needs of each family, so no one is left behind."

**(e) Eligibility prose establishing disability relevance (exact words):**

**Accessibility Fund** — this is the load-bearing quote and it carries a hard income test:
> "The Accessibility Fund assists families with costs associated with the child and/or youth's disability such as therapies, adaptive equipment and respite services. To access the program, families must be registered with SMILE Canada, be 30 years of age or younger and be in financial need."
> "In order to be eligible for the SMILE Accessibility Fund, children and/or youth must be: a) **Registered with SMILE Canada (A needs assessment must be on file with SMILE).** b) **30 years of age or younger.** c) **In financial need - as determined by a total combined annual household income of $70,000 or under** *Exception to income will only be considered if a family is applying for more than one child that qualifies under our guidelines"

Covered, verbatim:
> "a) Therapeutic Activities i) This includes speech and language therapy, behavioural therapy, occupational therapy, physiotherapy, etc. ii) Aquatic therapy, music therapy iii) Counselling and or mental health services for the child/youth b) Respite Services c) Parent Coaching d) Assistive technology and adaptive equipment i) Wheelchairs, walkers, standers, bath seats, hospital beds and mattress, etc. ii) Ceiling track/lifts"

NOT covered, verbatim:
> "a) Non-adaptive Strollers b) iPads (with or without doctor recommendation), or any other electronic devices c) Medications, dental care or prescription glasses d) Household items (including furniture or appliances) e) Food and drink items such milk, or groceries etc. f) Accessibility vehicles and modifications (accessibility van and repairs/modifications related to it) g) Tutoring, educational classes"

**Hospital Support Program**, exact words:
> "The Hospital Support Program provides comprehensive care for children and youth facing long-term or frequent hospital stays, offering a range of services including support groups, counseling, parent/caregiver toolkits, and financial assistance for subsidized parking."
Components: "Parent & Caregiver Wellness Packages · Child & Youth Wellness Packages · **Parking reimbursement** · Parent Support Groups · **Respite Services Funding** — Families who require assistance with aftercare for their child will receive funding towards respite services."
Process, verbatim: "**Families can ask their Service Navigator for help completing the intake form. Once the form is submitted, the family's eligibility is reviewed. If approved, the family receives funding for the requested supports and has up to three months to use the funds.**"

**(f) Published phone / address:**
- **2075 Kennedy Rd, Unit 709, Scarborough ON, M1T 3V3**
- **1-888-959-8344**
- Info@smilecan.org ("for family support, contact us directly at Info@smilecan.org")
- Registered charity CRA no. 846663623 RR 0001

**(g) Fees/costs published:** N/A in the fee sense — these are funds paid *to* families, not services charged *to* them. The **income ceiling of $70,000 combined annual household income** and the **age ceiling of 30 or younger** are published. **The maximum award amount / cap per family per year is NOT published** for either program — I could not confirm it. Hospital Support has a published **three-month use-it-or-lose-it window** on approved funds.

---

## 7. Community Access Learning Centre — https://www.calcentre.ca

**(a) Site loads:** LOADED-OK (`http://www.calcentre.ca` redirects to `https://`). Weebly-built, small (7 pages).

**(b) Programs still present and currently running:** PARTIALLY CONFIRMED.
- Day program: CONFIRMED as a category. Services page, exact words: "**Day Program** — Multi-level programs to develop your vocational, social, and life skills." A dedicated "ADULT DAY PROGRAM REGISTRATION" page exists with a live "Adult Day Program Registration Link".
- Weekend respite: CONFIRMED and dated. "**SATURDAY RESPITE HANGOUT**" page: "Ready to get started? Fill in our registration form below to register for our **2026 Saturday FASD Respite Hangout!**" — note this specifies **FASD**, narrower than a general respite description.
- After-school respite: **NOT CONFIRMED as after-school.** The Services page lists "**Weekday respite** — Gain confidence in social situations and learn valuable skills." It does not say after-school, and no hours are published. There is also a separate "MARCH BREAK RESPITE PROGRAM REGISTRATION" page.
- Vocational: confirmed only as a phrase inside the Day Program blurb ("vocational, social, and life skills") plus the mission line "Provide volunteer opportunities and career development while building job experience to achieve realistic goals". There is no standalone vocational program page.

**(c) DATED evidence of current operation:** WEAK BUT PRESENT.
- "**2026 Saturday FASD Respite Hangout**" — the only 2026 reference on the site, and it is on a live registration page.
- News and Events page lists three dated posts and nothing since: "September 19th, 2025 — 19/9/2025"; "October 04th, 2024 — 4/10/2024"; "September 24th, 2024 — 24/9/2024". **The newest news post is ~11 months old.**
- No copyright year is published. No annual report, no current fee schedule.

**(d) Published catchment / service area:** **NOT PUBLISHED.** No geography, no municipality, no catchment statement anywhere on the site.

**(e) Eligibility prose establishing disability relevance (exact words):**
> "Community Access Learning Centre is a non-for-profit organization that provides a structured learning environment to **children, youth and adults with special needs/ exceptional challenges**. Our ultimate goal is to develop individual interests and skills."
> "Are you looking for a structured learning environment and fun, interactive program for a **child, youth, or adult with exceptional needs**?"
> Plus the 2026 respite page naming **FASD** specifically.

That is the whole of it. **There is no formal eligibility list** — no age ranges, no diagnosis requirement, no funding requirement, no intake criteria. "Special needs / exceptional challenges" is the only disability hook and it is non-specific.

**(f) Published phone / address:**
- **Office: (416) 745-9633 · Cell: (905) 265-9633**
- Email: obfuscated on the page as "[email protected]" (Weebly anti-spam) — **the email address is not readable from the served HTML.**
- **NO STREET ADDRESS IS PUBLISHED ANYWHERE ON THE SITE.** I grepped all seven pages' raw HTML (including alt text and link targets) for "4301", "Weston", and "M9L" — **zero hits**. The 211 record's address of 4301 Weston Rd is **NOT corroborated by the organisation's own website**. The contact page instead says: "Call or email us to book an in-person tour of our facility."

**(g) Fees/costs published:** **NO — and this directly contradicts the 211 record.**
I grepped every page of the site's raw HTML for `$`, any 2-4 digit dollar figure, "per day", "/day", and "fee". **The only match across the entire site was the string `-9999`, which is part of a Weebly template artefact, not a price.** There is no fee schedule, no rate, no funding guidance (no Passport, no SSAH, no MCCSS mention) anywhere.

> ⚠️ **The 211 claim of "$120/day" for the CALC day program is NOT confirmed by CALC's own site.** CALC publishes no price at all. See the flag under SAAAC (item 5), which publishes exactly $120/day for its own adult day program.

**Overall for CALC: this is the thinnest of the ten sites.** The organisation appears to be operating (2026 respite registration is live), but address, catchment, eligibility criteria, and fees are all absent from the source of truth.

---

## 8. Canadian Helen Keller Centre — https://www.chkc.org

**(a) Site loads:** LOADED-OK.

**(b) Programs still present and currently running:** CONFIRMED, both halves of the 211 record.

Deafblind intervenor services, exact words:
> "Canadian Helen Keller Centre (CHKC) provides affordable housing, training and intervenor services to persons who are deafblind. For over 30 years, Canadians who are deafblind are more independent because of CHKC."
> "An intervenor is professionally trained to provide auditory and visual information to persons who are deafblind. Acting as the eyes and ears, the intervenor provides information about the environment and surrounding circumstances to the person who is deafblind who is unable to access this information for him/herself because of the dual sensory loss."
> "**RCA Intervenor Services** — Consumers who live at RCA have access to one-to-one Intervenor Services. In addition, an On-Duty Intervenor is on-site 24 hours a day to provide access to information, and safety and security for the building."
> "**Outreach Intervenor Services** — Intervenors are also available to individuals who are deafblind who live in the community."
> "**Consumer Support Specialist** … The CSS, can assist consumers in accessing community resources: ODSP, ADP, long-term care, power of attorney, wills, employment, etc. … **There are currently three full-time CSSs.**"
Plus a live "Apply for Intervenor Services" link and a separate "Emergency Intervenor Services" page.

**Rotary Cheshire Apartments — CONFIRMED, but note the naming.** The current site calls the building "Canadian Helen Keller Centre at 422 Willowdale Ave." and refers to it operationally as **RCA**. The name "Rotary Cheshire Apartments" survives on the History page:
> "In 1992, Rotary (Don Valley) Cheshire Homes Inc. (RCH), with transfer payment agency status from the Ministry of Community and Social Services, began offering unprecedented levels of intervenor services to the 16 residents of 422 Willowdale Avenue who have the dual disability of deafblindness. **RCH, otherwise known as Rotary Cheshire Apartments (RCA) became North America's first barrier-free independent living residence with intervenor services for people who are deafblind.**"
> "…names retained to be used under the CHKC umbrella to pay tribute to the history of the agencies… These include: **Rotary Cheshire Apartments** · Outreach Intervenor Services · Rehab Training · Senior Services"

So "Rotary Cheshire Apartments" is a **retained legacy name for the 422 Willowdale Ave building**, not a separate current program brand. A 211 record listing it as a distinct entity is defensible but should be cross-linked to CHKC / 422 Willowdale.

**(c) DATED evidence of current operation:** STRONG, with one caveat.
- Live monthly training-centre calendars published as posts with dated URLs: `/2026/07/chkc-training-centre-calendar-september-2026/`, `/2026/07/chkc-training-centre-calendar-august-2026/`, `/2026/07/chkc-training-centre-calendar-july-2026/`, `/2026/05/chkc-training-centre-calendar-june-2026/`. **A September 2026 calendar already posted is the freshest artefact of the ten.**
- "In **2026** we will open another 56-unit apartment building for people with dual sensory loss and other general disabilities at 150 Eighth Street." / "**due to open in Spring 2026**" — with a separate live site at https://www.150eighthstreet.ca/ and a named waitlist contact.
- Caveat: the footer still reads "**Copyright © 2019 Canadian Helen Keller Centre**". Stale footer, live content — do not read the footer as evidence of staleness.
- ⚠️ Note the 150 Eighth Street language says "due to open in **Spring 2026**" and it is now August 2026 — the site has not been updated to say whether it opened. **I cannot confirm whether 150 Eighth Street is open.** Treat 422 Willowdale (16 units) as the confirmed operating housing and 150 Eighth (56 units) as announced-but-unconfirmed.

**(d) Published catchment / service area:** National in framing, Toronto in delivery.
> "Programs and services for **Canadians** who are deafblind" (page title)
> Fees page implies out-of-province service: "Residential Training at the training centre (**for residents living outside of Ontario**)"
Both physical sites are in the Willowdale/North York area of Toronto; the new building is "located in the Etobicoke-Lakeshore region of Toronto."

**(e) Eligibility prose establishing disability relevance (exact words):**
> "provides affordable housing, training and intervenor services to **persons who are deafblind**"
> "a barrier-free building with **16 one bedroom apartments for individuals who are deafblind**. Those who live at this location have access to intervenor services through the Canadian Helen Keller Centre."
> "the 16 residents of 422 Willowdale Avenue who have **the dual disability of deafblindness**"
> 150 Eighth St: "for people with **dual sensory loss and other general disabilities**" — note this is a **broader** eligibility than 422 Willowdale.

Accessibility features published for 422 Willowdale, verbatim: "High contrast walls, doors, flooring, and hardware to support low vision navigation · Tactile surface indicators for orientation and safety · Tactile signage with raised print and Braille · Strategically placed lighting… · Matte, low glare finishes… · Accessible emergency alerting systems featuring loud audible alarms and flashing strobes · AODA compliant kitchen appliances · Accessible enterphone system · Common room, public washroom · Ground floor patio and rooftop terrace · Accessible gardens".

Application routes: "422 Willowdale Ave. Housing Application with Intervenor Services" (downloadable PDF). For 150 Eighth St: "For more information about 150 Eighth St. or to inquire about the waiting list, email cgregorio@chkc.org or lmorales@chkc.org".

**(f) Published phone / address:**
- **Canadian Helen Keller Centre, 101-422 Willowdale Ave., Toronto, ON M2N 5B1 · TEL: 416-730-9501 · TOLL-FREE: 1-877-748-6964 · info@chkc.org**
- **Training Centre: 210 Empress Avenue, Toronto, ON M2N 3T9 · TEL: 416-730-9501** ("The Training Centre is expected to move to the new building at 150 Eighth Street when it is completed.")
- Full extension directory published (On-Duty ext. 22; CEO ext. 23; Director of Intervenor Services ext. 24; Consumer Support Specialists ext. 40/41/42; etc.)
- Registered Charitable # 86423 9082 RR0001

**(g) Fees/costs published:** PARTIALLY — and only for ancillary services, not for intervenor services or housing.
> Fees For Service page: "CHKC offers many different services. Please **call for quote**."
> Only two hard prices published, both for Braille equipment: "**Perkins Braille Repair — Basic Cleaning $100 · Repairs $75/hour plus parts**"
> Quote-only items listed: "Residential Training at the training centre (for residents living outside of Ontario) · Assessments (Orientation and Mobility Assessment, Independent Living Assessment) · Custom Braille Transcription, Printing and Embossing Services · Workshops (Mental Health Workshop, Using Your Intervenor Workshop, History of Deafblindness in Canada)"

**No rent figure, no intervenor-service fee, and no income test are published.** Housing is described as "affordable and accessible" but the site does not say whether it is RGI or what a tenant pays. I could not confirm this.

---

## 9. Catching Stars Social Club — https://www.catchingstarssocialclub.ca

**(a) Site loads:** LOADED-OK.

**(b) Program still present and currently running:** CONFIRMED, with published schedules for three distinct offerings:
> "**Social Club** — Friendship, creativity, teamwork, familiar structure, and real choices throughout the day. **Monday to Friday, 11:00 a.m. to 4:00 p.m.** — Arts and crafts · Board games · Trivia"
> "**Friends Dinner** — A shared evening shaped by conversation, cooperation, life skills, games, and laughter. **Friday and Saturday evenings, 4:00 p.m. to 8:00 p.m.** — Shared dinner · Meal preparation · Games around the table"
> "**Saturday Activities** — Outings and themed experiences that bring social and life skills into the wider community. **Saturday daytime, 11:00 a.m. to 4:00 p.m.** — Community outings · Local experiences · Themed activities"

Five Pillars: "Confidence · Friendship · Independence · Joy · Growth".

**(c) DATED evidence of current operation:** WEAK.
- Footer: "**© 2026 Catching Stars Social Club. All rights reserved.**" — a 2026 copyright, and the site is clearly recently written.
- A live inquiry form with routing options ("I want to learn more / I'd like to visit / I have a question") and a named person: "Cindy or someone from the Catching Stars team will respond personally".
- A parent testimonial marked "**Verified public parent review**" with "Read more five-star reviews on Google".
- A "Family Login" / family portal exists but is explicitly **not yet live**: "Returning families will use Family Login when the portal is ready for families."
- **There is no dated news post, no dated intake window, no dated fee schedule, and no annual report.** The 2026 copyright is the only date. Availability is hedged: "Current availability can change, so the final fit always begins with a conversation and a confirmed plan for the person."

**(d) Published catchment / service area:** Stated loosely, not as a formal catchment.
> "Families across **Scarborough, Toronto, and the GTA** often find Catching Stars while looking for special needs programs for adults, adult social programs, or inclusive programs for people with varying abilities."
> Footer location: "**Guildwood, Scarborough, ON**"
Note: much of the catchment prose reads as SEO keyword-stuffing rather than a policy statement (e.g. a paragraph listing "special needs programs, developmental disability programs, intellectual disability supports, autism-friendly community programs…"). Treat it as marketing copy, not an eligibility boundary.

**(e) Eligibility prose establishing disability relevance (exact words):**
> "A warm social club for **teens and adults with diverse abilities**, built around friendship, confidence, independence, joy, and the kind of growth that begins when people are truly seen."
> "**Catching Stars supports teens and adults with diverse abilities.** The right fit starts with a conversation about personality, comfort, interests, support needs, family hopes, meaningful participation, relationships, and what would help the participant feel welcomed."
> "This is the heart of our adult social programs: familiar structure, real choice, friendship, and life-skills practice for **people with special needs, developmental disabilities, intellectual disabilities, diverse abilities, and varying abilities**."

Intake, exact words:
> "**Intake helps us understand what supports comfort, communication, safety, participation, and trust.**" Domains collected: "Communication · Mobility · Medical information · Comfort and routines · Interests · Support needs · Things that help · Things that may feel difficult"
> "Yes. A trial visit gives your family a gentle way to meet the team, experience the space, and see whether Catching Stars feels like a good fit."

**No age floor, no diagnosis requirement, and no support-level ceiling are published.** Eligibility is explicitly conversational rather than criteria-based. There is no published statement about whether personal care / 1:1 support can be accommodated.

**(f) Published phone / address:**
- **647-308-1402 · info@catchingstarssocialclub.ca**
- Location published as neighbourhood only: "**Guildwood, Scarborough, ON**"
- **No street address in the page text.** However, a Google Maps link in the page source resolves the address: `https://maps.google.com/?q=454+Guildwood+Parkway+Scarborough+Ontario+M1E+1R5` → **454 Guildwood Parkway, Scarborough, Ontario M1E 1R5**. This is from the site's own markup, so I treat it as published-by-the-org, but note it is not stated in visible prose.

**(g) Fees/costs published:** **NO price is published.** Funding guidance is, and it is the useful fact:
> "**Funding and billing** — Funding questions should feel clear, not overwhelming. **Many families use Passport funding for community participation and social programs. Catching Stars provides invoices and receipts for their records.**"
> FAQ: "**Do you accept Passport funding?** Many families use Passport funding for community participation and social programs. Catching Stars can provide invoices and receipts for your records."

So: fee-for-service, Passport-fundable, invoices/receipts provided — **but the rate is not published**. I could not confirm the cost.

---

## 10. Salvation Army Broadview Village — https://www.broadviewvillage.ca

**(a) Site loads:** **LOADED-OK ONLY WITH CERTIFICATE VALIDATION DISABLED.**
Plain `curl -L https://www.broadviewvillage.ca/` fails: `curl: (60) SSL certificate problem: certificate has expired`. With `-k` the site returns 200 and full content at `https://broadviewvillage.ca/`. **A caregiver using Chrome/Safari/Edge will hit a full-page "Your connection is not private" interstitial and must click through a warning to reach this site.** This is a real, current accessibility defect worth recording against the record, independent of the strike question.

**(b) Programs still present and currently running:** CONFIRMED — both halves of the 211 record, plus more.

Residential (https://broadviewvillage.ca/housing-and-residential/), exact words:
> "The Salvation Army Broadview Village supports people with a developmental disability in established communities within the Greater Toronto Area. … **With 14 Homes (and growing!)** residents live life and participate in house routines and activities. Each person is supported through an Individual Support Plan (ISP) that articulates personal goals and maximizing opportunities for personal growth."
Also: **Booth Supportive Services (BSS)** and **Concurrent Disorders Supportive Housing Program (CDSH)** for chronic homelessness + mental health/addictions, and **Supported Independent Living (SIL)** — "Broadview Village currently supports two SIL programs/sites… ideal for adults with an intellectual disability that require minimal and individualized support… Staff supports are usually minimal (4-6 hours a week)".

**Broadview Village Enrichment Program (BVEP)** (https://broadviewvillage.ca/day-programs/), exact words:
> "The Broadview Village Enrichment Program (BVEP) provides access to community participation supports for individuals with a developmental disability in a day program setting."
> "**The Broadview Village Enrichment Program has two sites** that provide access to community participation supports and Respite for families, in a day program setting. … **The Program runs Monday-Friday, but also offers After Hours Respite and Summer Respite.**"
> Activity streams verbatim: "Arts and Crafts · Physical Fitness · Music · Life Skills · Literacy · Community Involvement" — "Twice a week, we deliver Meals on Wheels. Outings include trips to Variety Village, the Library, the Mall, and the Community Centre."
> Respite: "As resources are available, and pending community needs/enrollment, BVEP offers Saturday programs as well as Summer Respite."

Also running: **CEPE (Community Engagement and Pre-Employment)** — "The Pre-Employment Program is a 12-week program that focuses on developing soft-skills, interview skills, and resume building"; **TEP (Transitional Employment Program)**; **P.L.U.S. (People Learning Useful Skills)**; **Affirmative Business**; **SPARC (Spiritual and Religious Care)**.

**(c) DATED evidence of current operation:** MIXED — current footer, badly stale content.
- Footer: "Copyright © **2026** Broadview Village - The Salvation Army". Careers page is live ("To see current job postings click here").
- Linked document: `Letter-of-Compliance-for-Salvation-Army-Toronto_February-28-2025.pdf`, labelled "**Compliance Letter 2025**" — dated evidence of an MCCSS compliance review through **February 28, 2025**.
- ⚠️ **The "Update Notices" page — the site's own channel for service-status news — is over three years stale. Its "Latest Update" is dated March 1, 2023**, with archived updates from September 22, 2022 and January 24, 2022. Its content is entirely COVID-era ("Broadview Village will now move to mandatory indoor-only masking"; a Compliance Inspection "from Jan 09 to Jan 20"; an Easter service on "Saturday, April 1, 2023"), signed "Arthur (Art) W. Mathews, Executive Director".
- The Housing and Residential page still opens with COVID-era framing: "In response to the shifting routines in our community and world-wide prompted by the COVID-19 pandemic, there has been a temporary suspension of some of our supports and a gradual reopening of others."
- The "What's New" page renders with **no content** beyond navigation and a link to "Annual Days of Interest".

**★ (STRIKE CHECK) — the 211 note "Services may be affected by OPSEU strike action as of May 23, 2026":**

**NOT CORROBORATED. The website says nothing about a strike, job action, or service disruption.**

I searched the rendered text of the homepage, `/whats-new/`, `/update-notices/`, `/day-programs/`, `/housing-and-residential/`, `/admission-information/`, `/contact-us/`, `/locations/`, and `/supports/` for the case-insensitive terms: **strike · OPSEU · labour · labor disput · job action · disruption · picket · work stoppage · union**. **Zero matches on any page.**

There is no banner, no alert, no notice, and no dated post referencing labour action anywhere on the site.

**Important interpretive caution — this is an absence of evidence, not evidence of absence.** The org's own service-status channel ("Update Notices") has not been touched since March 2023, so it would not carry a May 2026 notice even if a strike were live. A silent website here is weak evidence in *both* directions. **I cannot confirm or refute the strike from the organisation's own site.** The 211 note should be treated as unverified-by-source and, given the operational stakes for a family relying on residential or day supports, resolved by phone (416-425-1052) rather than by web check.

**(d) Published catchment / service area:**
> Residential: "supports people with a developmental disability in established communities within the **Greater Toronto Area**."
Four office campuses published — note one is **well outside the GTA**:
> "Main Campus — 1132 Broadview Avenue, Toronto, ON M4K 2S5 · Railside Campus — 150 Railside Road, North York, ON M3A 1A3 · Tycos Campus — 150 Tycos Drive, North York, ON M6B 1V9 · **Broadview Village Glencairn Campus — 998614 Mulmur – Tosorontio Town Line, Glencairn, ON L0M 1K0**"
Also note: the Executive Director's title on the update page is "Executive Director, The Salvation Army – **Broadview Village and London Village**" — the entity spans beyond Toronto.

**(e) Eligibility prose establishing disability relevance (exact words), from https://broadviewvillage.ca/admission-information/:**

> **Residential & SIL Supports** — "Individuals eligible for admission: ◾ **Have a developmental disability** ◾ **Are over 18 years old and receiving ODSP**. Funded Vacancies – **Application for admission must be made through the DSO process**: Link to DSO"
> **Respite Supports** — "Individuals eligible for admission: ◾ Have a developmental disability ◾ Are over 18 years old and receiving ODSP. Application for **Fee for Service** admission is made by calling the Sr. Day Program Manager…"
> **CEPE Program** — "Individuals eligible for admission: ◾ Have a developmental disability ◾ Are over 18 years old and receiving ODSP. Application for **Fee for Service** admission is made by calling…"
> **Booth Supportive Services** — "◾ Have a mental health diagnosis provided by a medical practitioner or a clinical psychologist. For the Concurrent Disorders Supportive Housing Program (CDSH), must have Mental Health diagnosis and struggling with Addictions ◾ Have experienced homelessness and have recently been housed, or you are in the process of being housed ◾ Be willing to work with a Caseworker / Counsellor… ◾ Are 18 years of age or older"
> **TEP / P.L.U.S.** — "◾ Have a mental health diagnosis provided by a medical practitioner or a clinical psychologist. ◾ Are 18 years of age or older"
> **Affirmative Business** — "Eligible for people who are referred by one of Broadview Village's Day Support Programs and who are job ready and want to do light assembly packaging work. Are 18 years of age or older"
> CEPE population: "serves individuals with developmental disabilities and those with co-existing mental health challenges who have higher learning needs. Often, these individuals are not work ready but would like to participate in their community and develop their social and life skills."

**Note the ODSP requirement.** "Are over 18 years old and receiving ODSP" is stated as an eligibility condition for Residential, SIL, Respite and CEPE — a hard gate worth carrying, since it excludes people with a developmental disability who are not on ODSP.

**(f) Published phone / address:**
- **416-425-1052 · 1132 Broadview Avenue, Toronto, ON M4K 2S5**
- Referral contact, named and published: "**Sr. Day Program Manager: Séamus Harraher — Phone: 416-693-2116 ext: 214 — Email: seamus.harraher@salvationarmy.ca**" (for BSS, TEP, P.L.U.S., Affirmative Business); and for Respite/CEPE fee-for-service: "**phone 416-425-1052 ext. 277**" — same person, different number/extension on different program lines. Reporting both as published.
- Four campuses as listed in (d). Instagram: @salvationarmybroadviewvillage. French page exists: /en-francais/
- Charitable Registration number: 10795 1618 RR0014

**(g) Fees/costs published:** **Fee-for-service is explicitly named, but no dollar amount is published anywhere.** The mechanism is described verbatim:
> "This program is partially funded by **MCCSS Government funding** as well as revenues generated from the **Fee for Service Program (a purchase of service option where Individuals may use their Passport Funding, ODSP, Respite or other appropriate funding to access services)**."
Funded (no-fee) vacancies go through DSO; fee-for-service vacancies are arranged by phone. **The rate is not published — I could not confirm it.**
Also published on the admission page, useful routing for families of minors:
> "Effective April 29, 2022, families can apply online for two direct funding programs that provide support for families of children and youth with special needs: the **Assistance for Children with Severe Disabilities (ACSD)** and **Special Services at Home (SSAH)** programs."
CDSH housing includes: "**Rent subsidy (if spot is available)**".

---

# Cross-cutting findings worth acting on

1. **Broadview Village's TLS certificate has expired.** Every browser will block the site behind a security interstitial. This is a live defect as of 2026-08-18 and affects whether a caregiver can reach the source at all.

2. **The OPSEU strike note on the Broadview record is unverifiable from the source.** Zero mentions of strike/OPSEU/labour/disruption across nine pages. But Broadview's own "Update Notices" channel last published **March 1, 2023**, so silence proves nothing. Resolve by phone, not by web.

3. **The "$120/day" CALC fee in the 211 record has no support on CALC's own site** — CALC publishes no price, no address, and no catchment at all. The identical figure **is** published by SAAAC for its Living'N'Learning adult day program. Treat the CALC fee as unverified; consider whether the records were crossed.

4. **CALC's 4301 Weston Rd address is not on CALC's website.** Zero hits for "4301", "Weston", or "M9L" in the raw HTML of all seven pages.

5. **Variety Village's membership subsidy is real and confirmed, but its terms are only half-published.** Confirmed: income-tested, administered through Variety – the Children's Charity of Ontario (Foundation), requires a written application + income documentation + a phone conversation with Membership Services, and requires "medical and financial information". Not published, and not to be guessed: the income threshold, the award amount or percentage, the term/renewal, and whether it extends beyond membership to camp or programs. Separately, **camp 1:1 support is $690.00/week on top of the camp fee** and is *mandatory* for campers needing personal care — a large, concrete, easy-to-miss cost.

6. **Freshness spread across the ten is wide.** Freshest: CHKC (September 2026 calendar already posted), SAAAC (news through Aug 6 2026), Variety Village (Fall 2026 guide, Sept 2026 intake open), PACE (2026 summer calendar), DANI (2025 annual report + 2026 curriculum "coming soon"). Weakest: Cota (nothing newer than 2025; COVID-era office notice still up), CALC (newest news post Sept 2025), Catching Stars (2026 copyright only, no dated content), Broadview (2026 footer over 2023-era content).

7. **DANI is substantially a Vaughan organisation.** Two of its three campuses (Clark Campus and DANI's Place) are in Vaughan; only the Magnetic Campus is in Toronto. Its phone is a 905 number. Worth checking against a Toronto-scoped record.

8. **"Rotary Cheshire Apartments" is a retained legacy name**, not a separate current entity — it is CHKC's 16-unit building at 422 Willowdale Ave, referred to operationally as RCA. Also: CHKC's 150 Eighth St (56 units) is described as "due to open in Spring 2026" and the site has not been updated to confirm it opened; do not record it as operating.

9. **Broadview gates Residential/SIL/Respite/CEPE on "receiving ODSP"** in addition to having a developmental disability — a hard eligibility condition that is easy to miss and materially narrows access.

10. **Where fees exist, most are quote-only.** Only three of the ten publish a hard price for the disability program in question: Variety Village (membership tables + $690/wk 1:1), SAAAC ($120/day Living'N'Learning), and CHKC (Braille repair only — $100 basic clean, $75/hr repairs; everything else "call for quote"). Cota, PACE, DANI, CALC, Catching Stars and Broadview publish no price for the named program.
