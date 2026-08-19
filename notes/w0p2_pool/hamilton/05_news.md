# Hamilton — FINDER 05 (local news + council/staff reports) — findings

STATUS: COMPLETE (2026-08-19).

**Companion files:** `05_news_hunt.md` (hunt record, method, verified absences) ·
`05_news_extract.md` (27 structured records) · **`05_sub_news_outlets.md`** (my sub-agent's
press sweep — a separate 685-line file with its own findings, including a **correction to the
inventory's Standing Facts**: United Way Halton & Hamilton **merged** into United Way Golden
Horseshoe on 2026-04-01, it did not dissolve; and a **Passport rate change to $5,665 effective
2026-08-17**. Read it — its findings are not duplicated here.)

Ordering: the ENDED / CHANGED items first (this modality's reason to exist), then new
candidates, then softer leads.

---

## ⚠ ENDED / CHANGED — programmes that are not what a live-looking page implies

### CORRECTION — HSR Fare Assist: the discount is 50%, not 30%, and it is no longer a pilot
- **What we appear to carry:** `prog_hsr_fare_assist`. Any figure sourced before
  2025-12-11 will say **30%**, and any note on its status will say **pilot**.
- **What the source says:** two independent, dated sources agree.
  1. **Staff memo PW25020**, Accessibility Committee for Persons with Disabilities,
     **2025-04-08**: "The Fare Assist Program is a **Council-approved 36-month pilot program
     for the period of January 1, 2024 to June 30, 2026**. The program offers a **30% Fare
     Assist discount on single-ride PRESTO fares** for individuals and their family."
  2. **City media release, published 2025-12-11**, "Hamilton makes Fare Assist program
     permanent": "the City of Hamilton is making the HSR's Fare Assist program **permanent
     effective January 1, 2026**, providing a **50% discount** on transit fares for residents
     at or below the Low-Income Measure (LIM)." Confirmed on the live programme page today.
- **How confident I am that it applies to US: HIGH.** The pilot's stated end date
  (2026-06-30) is in the past as of today, so a stored "pilot to June 2026" is now
  actively misleading in the other direction too. Phrasing that is true in both windows:
  *the pilot ran to 2026-06-30 and was made permanent effective 2026-01-01, with the
  discount raised from 30% to 50%.*
- **Operational facts worth carrying** (all quoted from the live page):
  - "**The discount applies to both conventional and accessible transit. This means it also
    applies to trips taken on DARTS vehicles.**" ← load-bearing for our population; it links
    `prog_hsr_fare_assist` to `prog_hamilton_ats_darts`.
  - "The discount does **not** apply to monthly or annual passes."
  - "**Eligibility is based on Total Household Income, regardless of income source.**"
    PW25020 exists specifically to correct a public misstatement that CPP/WSIB/CNIB
    recipients were excluded — they are not.
  - One year per approval; "Applicants can re-apply each year."
  - Fare capping: "riders will not be charged an additional fare after **11 paid PRESTO trips
    in the same week** (Monday 12:01 AM to Sunday 11:59 PM)."
  - Household coverage: "spouse and children ages 13-17. Children 12-and-under ride free."
  - Uptake, from the release: "More than **14,000 residents** have been approved"; "almost
    1 million transit trips"; 89% satisfaction; "approximately **88,000 Hamiltonians**"
    estimated eligible.
  - Funding: "the Provincial Gas Tax Reserve in 2026."
- **URLs:** `https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist` LOADED-OK ·
  `https://www.hamilton.ca/city-council/news-notices/news-releases/hamilton-makes-fare-assist-program-permanent`
  LOADED-OK (date modified 2025-12-11) · PW25020 PDF
  `https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=443647` LOADED-OK.
- **Contact:** 905-528-4200 · HSR Customer Service (from the Fare Assist page).
- **Modality + provenance:** hamilton.ca sitemap enumeration surfaced the news-release URL
  slug `hamilton-makes-fare-assist-program-permanent`; the memo came from the eScribe
  attachment index.

### ENDED — Temporary Transit Fare Special Program (personal mobility device / CNIB cardholders)
- **What it was:** an HSR fare programme **specifically for disabled riders** — "persons who
  use a **personal mobility device (PMD)**, such as a wheelchair, scooter, walker, and **CNIB
  cardholders**."
- **Status:** **suspended effective 2026-01-01**, absorbed into Fare Assist. Verbatim from the
  live Fare Assist page: "The Fare Assist program will be permanent effective January 1, 2026,
  and **two other programs will be suspended**: the Affordable Transit Pass for Ontario Works
  recipients and the **Temporary Transit Fare Special Program for persons who use a personal
  mobility device (PMD), such as a wheelchair, scooter, walker, and CNIB cardholders**."
  The media release words it as "replaces".
- **Why it matters:** this was a **disability-status** door (no income test on its face); the
  replacement is an **income-tested** door. A disabled Hamilton rider above the LIM who used
  to ride discounted has, as of 2026-01-01, **no** fare programme. That is a real loss a
  family will hit, and it is the kind of thing that never reaches a benefits list.
- **Confidence:** HIGH — stated by the City on the programme's own current page and in the
  media release.
- **New?** Not in the inventory. Correct disposition is an **ABSENCE-with-history**, not a row.

### ENDED — Affordable Transit Pass (Ontario Works recipients)
- Same source and same date: suspended **2026-01-01**, replaced by Fare Assist. Income-tested
  either way, so the loss is smaller than the PMD programme's, but a stored reference to an
  "Affordable Transit Pass" for OW recipients is now wrong. **Confidence: HIGH.**

### ENDED — Hamilton Public Health **Dental Health Bus** (adult emergency dental), and the live alert page that still implies otherwise
- **What it was:** a 100% municipally-levy-funded mobile clinic providing "emergency dental
  services for residents of Hamilton who have no other form of dental insurance and cannot
  afford dental care in the community." It parked at five named community sites weekly:
  Norman Pinky Lewis (192 Wentworth St N) · Neighbour to Neighbour Centre (28 Athens St) ·
  Kiwanis Boys and Girls Club (45 Ellis Ave) · Dominic Agostino Riverdale Community Centre
  (150 Violet Ave) · Central Memorial (93 West Ave S). 2024 budget **$428,126**, 2.8 FTE.
- **What ended it:** "In August 2023, earlier than anticipated, Fleet Services determined that
  the Dental Health Bus was **no longer fit to drive due to structural deficiencies**."
  Report **BOH24020**, Public Health Committee **2024-07-10**, recommended "(a) That staff be
  directed to work with Public Works, Fleet Services to **dispose of the levy funded Dental
  Health Bus** and to transfer any net revenue from sale to the Hamilton Public Health,
  Dental Health Bus Program". Replacement: **one new dental operatory** at the downtown clinic
  (capital up to **$188,600**), plus two unused operatory days at the "newly renovated Upper
  James clinic", plus the **Seniors** Dental Health Bus one day per month at Dominic Agostino
  Riverdale.
- **⚠ THE LIVE-LOOKING PAGE:** `https://www.hamilton.ca/alert/dental-health-bus-closed-due-ongoing-mechanical-issues`
  is **still published on hamilton.ca today** (LOADED-OK), dated **2023-04-14**, and reads:
  "The Dental Health Bus is **closed due to ongoing mechanical issues** … Please call the
  Dental Clinic at 905-546-2489". It says *closed*, implying *temporarily*. The vehicle was
  approved for **disposal** fifteen months later. Anyone reading only that alert would wait
  for a bus that no longer exists.
- **Confidence:** HIGH on the disposal decision (a Council-directed recommendation in a
  numbered staff report). MEDIUM that no successor mobile service exists — I could not find a
  later report reversing it, and my method for that absence is named in the hunt record.
- **How it bears on `prog_hamilton_adult_dental_clinic`:** the Adult Dental programme itself
  **survives** — but the report is explicit that it was under review: "the program will report
  back through the **2025 and possibly 2026 budget process to determine the future of the levy
  dental programs**." No such report appears in Public Health Committee / Board of Health
  2025–2026. Treat the Adult Dental row as live, and treat the Dominic Agostino monthly bus
  (which correction C6 attaches to the adult row) as the **Seniors** Oral Health Bus — a
  different vehicle, seniors-scoped.
- **Also load-bearing:** BOH24020 names the eligibility basis as the "**2022 Low Income
  Measure** (adjusted after tax dollars and household size)" — which corroborates the year
  ambiguity flagged in correction C3/C6 rather than resolving it.
- **URLs:** report PDF `https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=413570`
  LOADED-OK (10pp) · Appendix A "City of Hamilton Dental Support Programs" DocumentId=413571
  LOADED-OK (3pp) · alert page LOADED-OK.

### COLLAPSING — Accessible Taxi Financial Incentive Program (City of Hamilton)
- **What it is:** a City financial-incentive programme that underwrote wheelchair-accessible
  taxicabs. It is the supply side of the on-demand accessible-ride market that
  `prog_hamilton_taxi_scrip` coupons are spent in.
- **What the source says** — ACPD motion 9.4 and its Appendix "A" letter to the Mayor and
  Council, **Accessibility Committee for Persons with Disabilities, 2025-12-09**:
  - "On Demand Accessible Taxis are in a **desperate crisis** and **the program is likely to
    fail completely within the next year**."
  - "At the height of the program before the Pandemic, availability of accessible taxis had
    reached its peak of approximately **45 on the road** with over a hundred drivers."
  - "When ACPD's Transportation Working Group last spoke with the Taxi Brokers in **September
    2025**, we were informed they each had 7 operable accessible taxis making the total **14**.
    Since that time, it has been reported they have lost an additional 2 taxis potentially
    leaving the total at **12**."
  - "**By 2027, all accessible taxis currently on the road will have aged out of service.**"
  - "Having the licenses held by the **operators** and not the Taxi Brokers means there is
    **no way to mandate their operation**."
  - Ride-share: "Personal Transportation Providers (PTP) are allowed to **not** provide
    accessible transit with an **in-lieu fee of .06 cents per fare**" — described as
    "woefully inadequate".
  - Cost to operate one: "upwards of **$100,000 per vehicle**."
  - Pending City action: Licensing and Bylaw staff "assured us that they are taking all
    possible options into consideration for a **report back with the full City Licensing Code,
    Schedule 25 review in Q2 2026**."
- **⚠ Phrased true in both windows:** as at 2025-12-09 the committee reported ~12 operable
  accessible taxis and a promised Schedule 25 review in Q2 2026; **I found no Schedule 25
  report in any 2026 agenda I pulled** (method in the hunt record), so as of today the review
  is either outstanding or was handled somewhere I did not reach.
- **Confidence in the facts: HIGH** (a formally-moved committee communication with counts and
  dates). **Confidence that the programme is already dead: LOW — do not say it has ended.**
  The defensible statement is that its supply has fallen from ~45 vehicles to ~12 and the
  City's own advisory committee has told Council it is close to failing.
- **How it bears on us:** this is a **caveat on `prog_hamilton_taxi_scrip`**, not a new row —
  scrip is only as useful as the accessible vehicles it can be spent on, and there are ~12.
- **URLs:** motion DocumentId=478153 LOADED-OK · letter/Appendix A DocumentId=478154 LOADED-OK.

### RENAMED — Advisory Committee for Persons with Disabilities → **Accessibility** Committee for Persons with Disabilities (ACPD)
- The acronym ACPD is unchanged, which is exactly why this is easy to miss.
- **Evidence:** an agenda item titled "**Changing the Name of the Advisory Committee for
  Persons with Disabilities (ACPD) to Accessibility Committee for Persons with Disabilities
  (ACPD)**"; and the eScribe API's own meeting counts, which are a clean before/after:
  *Advisory* Committee — **1** meeting in 2024 (**2024-01-09**), 0 in 2025, 0 in 2026;
  *Accessibility* Committee — 11 in 2024 (first **2024-02-13**), 12 in 2025, 8 in 2026.
- **Confidence: HIGH.** Both names still appear in the City's meeting-portal dropdown, so a
  future finder will keep tripping over the pair. **Current body = Accessibility Committee
  for Persons with Disabilities.**

### RENAMED — Public Health Committee → **Board of Health (Hamilton)**
- Same method: *Public Health Committee* — 12 meetings in 2024, 0 in 2025, 0 in 2026;
  *Board of Health (Hamilton)* — 0 in 2024, 6 in 2025, 7 in 2026. The bare name "Board of
  Health" is a third dropdown entry with **0 meetings in all three years**.
- Corroborating agenda items: "Invitation to Dr. Richardson to Discuss **Board of Health
  Changes** and the Needs of Persons with Disabilities in Hamilton"; "Board of Health
  Governance and the Needs of Persons with Disabilities in Hamilton".
- **Confidence: HIGH** for the change-over; **MEDIUM** on its legal character (a renaming vs a
  governance restructure) — I did not read the governance report itself.
- **Why it matters to us:** it is the routing fact for anyone chasing a Hamilton public-health
  decision — BOH-numbered reports before 2025 sit under *Public Health Committee*.

---

*(more to follow — file re-saved as findings land)*

---

## NEW CANDIDATES — surfaced by the City Enrichment Fund grant register

The service manager's grant-recipient list is itself a programme index, and the 2026 round is
the freshest dated evidence of current operation available for a small charity. Source for all
of these: **REVISED Appendix "A" to GRA26003, 2026 City Enrichment Fund Recommendations**,
Grants Sub-Committee **2026-05-20**, 47pp
(`https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=492572` LOADED-OK), read
alongside **REVISED Appendix "F" to GRA26003, 2026 CEF Program Area Details** (DocumentId=492576
LOADED-OK).

**Structural find worth carrying on its own:** the CEF's Sport & Active Living program area has a
dedicated **"SAL - E Accessibility"** stream — 2026 budget **$28,500**, 4 applications, all 4
funded, **$19,497** recommended. There is also a **"SAL - D Sport Development/Inclusion"** stream
(2026 budget $281,175, 40 applications, $153,181 recommended). The Community Services program
area (2026 budget **$3,032,564**, 167 applications) states its adjudicators "bring lived
experience and subject matter expertise in the areas of homelessness, children, youth, seniors,
community capacity building, intimate partner violence, and **persons with disabilities**
sectors." **This is how Hamilton funds adapted recreation, and the four SAL-E grantees are the
answer to "what adapted sport exists in Hamilton" — a question our inventory currently answers
only with Special Olympics Hamilton and the City's own Adapted and Inclusive Recreation.**

### TEAD Therapeutic Riding Centre — including a participant SUBSIDY
- **What it is:** a therapeutic riding centre on a 98-acre farm in Mount Hope (Hamilton) that
  also delivers regulated clinical services, and which runs its own fee subsidy.
- **Who runs it:** TEAD Therapeutic Riding Centre, a registered charity founded 1978 (charity).
- **Catchment:** not stated on the programs page — **this is a gap in the evidence, not a
  finding**. Mount Hope is within the City of Hamilton.
- **Disability hook (quoted):** "Therapeutic riding lessons are offered morning, afternoons and
  evenings, 6 days a week to support more than **120 riders with a disability**." Summer camp is
  "fully integrated" for "children with or without disabilities."
- **Programmes:** Therapeutic Riding Lessons · Summer Camp · **Equine-Assisted Psychotherapy** ·
  **Occupational Therapy Services** · **Hippotherapy** · Equine Assisted Learning ·
  **Speech Language Pathology Services** · unmounted grooming.
- **Ages:** not published on the programs page.
- **Cost / value — the subsidy (quoted):** "Occasionally, TEAD is able to offer subsidies to
  participants in need. **Our ability to do this depends on any grants given to us, therefore
  subsidies are not always available.**" And: "TEAD does not keep subsidy submissions on file;
  **new forms must be submitted before each session** to be considered."
- **How to apply:** submit the TEAD Subsidy Request Form + TEAD Subsidy Policy (both PDFs on
  the page) to **troton@tead.on.ca** *before registration begins*. New riders start with a
  "New Rider Application".
- **URLs:** `https://www.tead.on.ca/subsidies` LOADED-OK · `https://tead.on.ca/programs`
  LOADED-OK · `https://tead.ca/` **does not resolve (curl exit 6, DNS)** — the live domain is
  **tead.on.ca**, not tead.ca.
- **Contact:** troton@tead.on.ca (programs, EAL, camp, subsidies) · clinical@tead.on.ca
  (clinical services) — both from tead.on.ca/programs. No phone or address published on the
  pages I loaded.
- **Currency evidence:** CEF 2026 award — "SAL - E4 · TEAD Therapeutic Riding Centre ·
  Subsidies · rating B · 2025 CEF funding $3,750 · request $7,500 · **2026 recommended
  $3,750**", in a report dated **2026-05-20**. Site footer "Copyright © 2026".
- **Confidence:** **HIGH** that the organisation and its clinical/riding programmes are running
  — the City funded its *subsidy line specifically* in both 2025 and 2026. **MEDIUM** on the
  subsidy as a dependable benefit, because TEAD itself says it is not always available. That
  caveat must be carried if this ships.
- **Modality + provenance:** CEF 2026 grantee register (SAL-E Accessibility stream) → web
  search to find the live domain → the org's own subsidies page.
- **New?** **Yes — not in the inventory.**

### Royal Hamilton Yacht Club — RHYC Able Sail  ✅ VERIFIED after this block was first written
- **What it is:** an adaptive sailing programme, running at RHYC since 2001.
- **Who runs it:** The Royal Hamilton Yacht Club (Established 1888) Inc. (charity / club).
- **Catchment:** Hamilton area; the club is at 555 Bay Street North, Hamilton.
- **Disability hook (quoted, from Parasport Ontario — i.e. a source that is not the club
  itself, satisfying test 1):** "**Royal Hamilton Able Sail is a sailing program for individuals
  with a physical or developmental disability, age 8 and up.**"
- **Ages (quoted):** "**age 8 and up**".
- **Access detail:** the facility is wheelchair accessible with **lifts for transferring
  participants to and from the boats**; adapted boats named as Access 2.3, Access 303, Dinghies
  and Martin 16s. Participation ranges from recreational sailing to racing; instruction is
  informal or formal-with-certification, to **Sail Canada** standards.
- **Cost:** **not published** on the pages loaded — a gap before this can be described.
- **URLs:** `https://www.rhyc.ca/able-sail-` LOADED-OK (contact block and "© 2026 Royal Hamilton
  Yacht Club" footer confirmed; the programme body was truncated in the fetch) ·
  `https://parasportontario.ca/clubs/the-royal-hamilton-yacht-club` LOADED-OK (source of the
  eligibility prose).
- **Contact:** **905-528-8464 · sail@rhyc.ca · 555 Bay Street North, Hamilton, Ontario,
  L8L 1H1** — from rhyc.ca/able-sail-.
- **Currency evidence:** "SAL - E2 · Royal Hamilton Yacht Club · RHYC Able Sail · rating A ·
  2025 CEF funding $5,753 · request $6,000 · **2026 recommended $5,753**" (2026-05-20), plus the
  "© 2026" site footer.
- **Confidence: HIGH** — explicit disability eligibility prose on an independent source, a
  verifiable phone/email/address, and two consecutive years of City funding in the
  Accessibility stream.
- **New?** **Yes — not in the inventory.**

### Hamilton Aquatic Club — HAC Para Ready Program  ⚠ CHECKED AND NOT CONFIRMED
- **What it is:** described by the City's grant register as a para-swimming programme.
- **Disability hook:** **NO ELIGIBILITY PROSE FOUND, AND THE CLUB'S OWN MATERIAL DOES NOT
  MENTION IT.** A targeted search of Hamilton Aquatic Club's public description returns a
  1932-founded non-profit **competitive** club running "HAC Swim School for ages 4-11 and Junior
  Competitive for ages 7-14" — no para stream surfaced. The City placed the grant in its
  Accessibility stream; that is the only disability signal.
- **Currency evidence:** "SAL - E3 · Hamilton Aquatic Club · HAC Para Ready Program · rating B ·
  2025 CEF funding $4,200 · request $7,500 · **2026 recommended $4,200**" (2026-05-20).
- **Confidence: LOW-MEDIUM. Deliberately NOT upgraded** — this is exactly the measured trap
  where a title does not survive its eligibility prose. **NEEDS-VERIFICATION.**
- **New?** Yes.

### S.W.A.M. Hamilton — 1-on-1 swimming lessons for children with disabilities  ⭐ SURFACED WHILE CHECKING THE ABOVE
- **What it is:** one-to-one adapted swimming instruction for disabled children.
- **Who runs it:** S.W.A.M. Canada (charity), Hamilton chapter; the programme is associated with
  McMaster University students.
- **Catchment:** delivered in Hamilton — "**Boys and Girls Club Hamilton-Halton Pool, located at
  45 Ellis Avenue, Hamilton, ON**". (Note: the same Ellis Avenue site the disposed Dental Health
  Bus used to serve — a useful cross-check that the venue is a live community hub.)
- **Disability hook (quoted):** "**Affordable and inclusive 1-on-1 swimming lessons for children
  with disabilities**."
- **Ages:** "children" — **no numeric band published. Unverified.**
- **Cost:** **not published**; the programme describes itself as "affordable".
- **How to apply (quoted):** "**Registration is done on a first come, first serve basis**" via
  the "**S.W.A.M. Hamilton Winter 2026 Registration Link**" (a Google Form on the page).
- **URLs:** `https://www.swamcanada.ca/swam-hamilton` LOADED-OK.
- **Contact:** hamilton@swamcanada.ca · Instagram @swamhamilton · Facebook "SWAM Hamilton".
  No phone published.
- **Currency evidence:** **Winter 2026 registration is open on the page as at 2026-08-19.**
- **Confidence: MEDIUM-HIGH** — explicit disability eligibility, a named venue, and an open
  current-season intake; but no fee, no age band and no phone. **NEEDS-VERIFICATION.**
- **Modality + provenance:** found while trying to verify the Hamilton Aquatic Club lead — i.e.
  a failed verification produced a better candidate than the thing being verified.
- **New?** **Yes — not in the inventory.** 1-on-1 adapted swim instruction is a high-demand,
  thinly-supplied service we carry nothing like for Hamilton.

### Saltfleet Stoney Creek Soccer Club — "SSC - Special Needs & All Abilities Program"
- **What it is:** a disability/all-abilities stream inside a community soccer club in Stoney
  Creek (a former municipality now within Hamilton).
- **Disability hook:** the programme's own registered title names special needs; **eligibility
  prose not loaded. NEEDS-VERIFICATION.**
- **Currency evidence:** "SAL - D27 · Saltfleet Stoney Creek Soccer Club Inc · rating A · 2025
  CEF funding $5,794 · request $7,500 · **2026 recommended $5,794**" (2026-05-20).
- **Confidence:** MEDIUM.
- **New?** Yes.

### Flamborough Dundas Soccer Club — "Sport & Active Lifestyles"
- Funded in the CEF **Accessibility** stream: "SAL - E1 · rating A · 2025 $5,794 · request
  $27,900 · **2026 recommended $5,794**" (2026-05-20). The application title is generic and
  gives no disability prose at all. **Confidence: LOW that this is in-scope** — the stream
  placement is the only disability signal. **NEEDS-VERIFICATION.** Flagged rather than claimed.

### Hamilton Brain Injury Association (HBIA)
- **What it is:** a community non-profit providing free peer support, drop-in groups and
  education for adults living with an acquired brain injury, and for their families.
- **Who runs it:** Hamilton Brain Injury Association, founded 1986 (charity).
- **Catchment:** "persons with acquired brain injuries **in Hamilton**"; 211 records it as
  serving the Hamilton area.
- **Disability hook (quoted):** "Dedicated to improving the lives of **persons with acquired
  brain injuries** in Hamilton." Services are open to people in Hamilton "who have an acquired
  brain injury, and their friends and families."
- **Ages:** adults. Not published as a numeric band on the site — **unverified**.
- **Cost:** "free drop-in groups and clubs".
- **Programmes:** Support Groups · Groups/Clubs (free drop-in) · **Peer Support Program**
  (telephone-based mentoring) · Family Support · Spouse Support · Bikes, Blades & Boards
  (helmet/injury prevention education).
- **How to apply:** a **Participant Referral Form** on the site; programme calendar published.
- **URLs:** `https://www.hbia.ca/` LOADED-OK · `https://www.hamiltonbraininjury.org/` **does not
  resolve (curl exit 6, DNS)** — hbia.ca is the live domain.
- **Contact:** **B-20 King St W, Stoney Creek · 289-442-4023** — ⚠ this address and phone come
  from search-result summaries of 211/Red Book, **not** from a page I loaded myself. Must be
  confirmed on hbia.ca before it ships.
- **Currency evidence:** CEF **multi-year** grantee — "MYF - CS - F4 · Hamilton Brain Injury
  Association · Community Services - Community Capacity Grows · rating A · 2025 CEF funding
  $18,800 · **2026 recommended $18,800**" (2026-05-20). Multi-year status is stronger evidence
  of a going concern than a single-year award.
- **Confidence:** **HIGH** on existence and current operation; **MEDIUM** on the published
  contact details for the reason given.
- **New?** **Yes — not in the inventory.** Acquired brain injury is a population our 27 carried
  organisations do not cover at all.

### Down Syndrome Association of Hamilton (DSAH) — including O.W.L.S. and Owlets
- **What it is:** a family association for people with Down syndrome running free literacy and
  speech groups, plus adult programming.
- **Who runs it:** Down Syndrome Association of Hamilton (charity).
- **Catchment:** serves individuals with Down syndrome "and their families in the Hamilton and
  surrounding areas."
- **Disability hook (quoted):** O.W.L.S. is "a literacy and SLP led speech program for
  **individuals with Down syndrome of all ages**."
- **Ages (quoted):** **Owlets "Ages 0-8 are welcome"; O.W.L.S. "ages 8 and older"** — squarely
  in our 0–65 band.
- **Cost (quoted):** "Thanks to our generous donors, we provide this program **free to our
  members**." Membership: free for adults with Down syndrome; **$25/year for families**.
- **How to apply:** waitlist registration on the OWLS page; "We encourage you to email
  **contactus@dsah.ca** if you haven't attended before."
- **⚠ Current state (quoted):** O.W.L.S. groups meet "Thursday evenings" and are "**Currently
  Waitlisted**." Carry the waitlist, not just the programme.
- **URLs:** `https://dsah.ca/owls/` LOADED-OK · `https://dsah.ca/` LOADED-OK ·
  `https://dsahamilton.ca/` **does not resolve (curl exit 6, DNS)**.
- **Contact:** contactus@dsah.ca (from the OWLS page). No phone or address on the pages loaded.
- **Currency evidence:** two-sided, and the second half matters. **The 2026 CEF application was
  NOT funded**: "CS - H26 · The Down Syndrome Association of Hamilton · O.W.L.S. (Opportunities
  with Literacy and Speech) · **rating D** · 2025 CEF funding **$0** · request $11,000 ·
  **2026 recommended $0**" (2026-05-20). The programme page is live and the association plainly
  operates, but it is running OWLS **without** City money and with a waitlist.
- **Confidence:** **HIGH** that the association and OWLS exist and are family-facing;
  **MEDIUM** on capacity, given rating D, $0 in both years, and an open waitlist.
- **New?** **Yes — not in the inventory.**

### Canada Disability Benefit Outreach in Hamilton — Hamilton Roundtable for Poverty Reduction, delivered through the Hamilton Community Legal Clinic
- **What it is:** a City-funded local outreach project to help Hamilton residents access the
  **Canada Disability Benefit** — i.e. navigation help for a federal benefit, delivered locally.
- **Who runs it:** Hamilton Roundtable for Poverty Reduction; the CEF register gives its legal
  name as **(Hamilton Community Legal Clinic)** — the clinic is the legal entity, and the
  clinic **is** already in our inventory as `loc_hamilton_legal_clinic`. So this is a **new
  programme attaching to a carried organisation**, not a new organisation.
- **Disability hook:** the Canada Disability Benefit is by definition disability-scoped; the
  application title is "Canada Disability Benefit Outreach in Hamilton". **No eligibility prose
  from the deliverer loaded — NEEDS-VERIFICATION** before it can be described to a family.
- **Cost / value:** free to residents (it is outreach). City award: request $14,500,
  **2026 recommended $5,408**, rating A, 2025 CEF funding **$0** (i.e. **new in 2026**).
- **Corroborating item:** an ACPD agenda item records "**Tom Cooper, Hamilton Roundtable for
  Poverty Reduction, respecting a potential partnership with ACPD to develop outreach and
  education material to inform about the upcoming Canada Disability Benefit**".
- **Currency evidence:** funded in the 2026 round, report dated **2026-05-20**; the ACPD
  delegation is independent corroboration from a different committee.
- **Confidence:** **HIGH** that the project is funded and new in 2026; **MEDIUM** on what a
  family can actually walk in and get, and through which door.
- **New?** The **programme** is new to us; its host organisation is already carried.
- **Why this is worth chasing:** the Canada Disability Benefit is the single newest thing our
  whole population is trying to navigate, and this is a funded Hamilton-specific helper for it.

### Lower-priority CEF leads (recorded so a later pass need not re-find them)
- **Sai Dham Food Bank — "Seniors & Disabled Grocery Delivery Program"** — rating C, **2026
  recommended $0**, 2025 $0. Named for our population but unfunded by the City two years
  running; national organisation. **NEEDS-VERIFICATION / likely OUT-OF-SCOPE.**
- **Best Buddies Canada — "The Friendship Program"** — rating C, **2026 recommended $0**. A
  national programme, not Hamilton-specific. Noted, not pursued.
- **Lynwood Charlton Centre** (already carried) appears twice, including "2026 OASIS
  Application", rating A, **2026 recommended $22,666** — useful dated confirmation that a
  carried organisation is a going concern.
- **Banyan Community Services** and **Salvation Army Lawson Ministries** (both already carried)
  also appear in the 2026 register — same value: currency confirmation, not new rows.

---

## DEPTH / OPERATING CHANGES on carried rows — from staff reports, not public pages

### `prog_hamilton_ats_darts` — a NEW Late Cancellation and No-Show policy replaced the 2005 one, and it can suspend service
- **What we appear to carry:** an ATS/DARTS row. Correction C8 already captures eligibility
  mechanics. **Nothing in C8 covers the no-show regime**, which is the rule most likely to cost
  a family its transport.
- **What the source says** — memo **PW25049**, Accessibility Committee for Persons with
  Disabilities, **2025-07-08**:
  - "The policy was written to address customer late cancellations and trip no shows and was
    **first posted in 2005**." Its origin: "a **2004 Human Rights Tribunal of Ontario
    settlement eliminated financial penalties** for this type of policy."
  - Purpose: "to remind customers of their responsibility to cancel trips in a timely manner
    and to address patterns of misuse through **escalating consequences up to and including
    suspension of service**."
  - The change: "to move to a **points-based system from a frequency-based system**, and to
    remove any penalty for excessive cancellations (i.e., frequent cancellations even if the
    trips were cancelled **on time**)." The points system is now "embedded in [the software's]
    functionality".
  - Discretion: "The software also provides ATS staff flexibility to manage **extenuating
    circumstances, such as customer illness, contractor issues like late service, and inclement
    weather events**."
  - Timing: "Accessible Transportation Services staff are now targeting the **beginning of Q3
    2025** to begin policy enforcement."
  - Appeals: "Our next steps will include drafting a **terms of reference document for the
    appeal panel** to apply the appeal process in the event of a suspension from service."
  - Attached as appendices: the 2005 policy (Appendix A) and the **2025** policy (Appendix B).
- **⚠ Phrased true in both windows:** the memo states a *target* of Q3 2025 for enforcement. I
  did **not** find a later report confirming enforcement actually began. Say: *a points-based
  no-show policy replacing the 2005 frequency-based one was approved in 2025 with enforcement
  targeted from Q3 2025, and repeated infractions can lead to suspension of service, with an
  appeal panel.* Do not assert a live enforcement date.
- **How confident I am that it applies to US: HIGH** that the policy exists and is a genuine
  gap in what we carry. The two facts a family needs are (1) cancelling **on time**, however
  often, is no longer penalised, and (2) no-shows can end in suspension.
- **URLs:** `https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=457898`
  LOADED-OK.
- **Contact / owner:** Michelle Martin, Manager, Public Works, Transit / Accessible
  Transportation Services (named as author and submitter).

### `prog_hamilton_ats_darts` — the ATS Eligibility **Appeal** policy has formal document numbers
- ACPD **2024-04-09** carried two numbered City policy documents as attachments:
  **"ATS Eligibility Appeal Policy (PW-TR-ATS-Y-002-006)"** (DocumentId=403074 LOADED-OK, 2pp)
  and **"ATS Eligibility Appeal Procedure (PW-TR-ATS-P-006-006)"** (DocumentId=403075).
- Correction C8 already notes "a published appeals route"; the **policy and procedure numbers**
  are the citable handle for it. Useful when a family is told there is no appeal.
- **Confidence: HIGH** (the documents are the source).

### `prog_hamilton_snow_clearing_subsidy` — the $450 figure CONFIRMED at 2026-05-07
- Citizen Committee Report **CCR SAC 26-001**, Seniors Advisory Committee to Emergency &
  Community Services Committee, **2026-05-07**: "the City offers a **$450 Snow Clearing
  Subsidy** for low-income seniors and residents with disabilities to hire help with snow
  removal, but demand after storms makes meeting the **24-hour by-law requirement** difficult."
- This **confirms** correction C5's amount from an independent, more recent City document.
  Per the standing fact about frozen figures, expect confirmation — and this is it.
- Also useful, quoted: Snow Removal **By-law 03-296** requires "every occupant or owner shall,
  **within 24 hours** of the cessation of a Winter Storm Event … remove and clear all snow and
  ice from sidewalks abutting the highways". The by-law number is the citable handle for the
  duty the subsidy exists to help discharge (C5 names the by-law but not its number).
- Population figures the City itself uses, worth knowing: "the City of Hamilton is home to
  104,290 seniors aged 65 and older and approximately **155,850 people aged 15 and over
  identify as living with disabilities**."
- **Confidence: HIGH.** This is a **confirmation, not a correction.**
- **URL:** DocumentId=491140 LOADED-OK (6pp).

### `prog_hamilton_taxi_scrip` — the City is actively researching a replacement/complement
- Memo **PW25093**, ACPD **2025-11-11**: in March 2025 ATS "issued a **request for information
  ("RFI")** … to gather information from possible transportation network companies regarding
  their interest in and ability to provide **door-to-door transportation options for persons
  with disabilities**. The City received **eighteen submissions**." Explicitly: "**It is
  important to note that the RFI process is a market research exercise and not a competitive
  procurement process.**"
- Purpose, quoted: to "complement services currently provided, namely, **the shared-ride
  door-to-door service and the Taxi Scrip program**", and to "explore opportunities to align
  specialized transit with the **expansion of HSR's MyRide on-demand service**."
- **Confidence: HIGH** on the facts; **this changes nothing a family can use today.** Record as
  a forward-looking caveat on Taxi Scrip and ATS, not as a programme.
- **URL:** DocumentId=473058 LOADED-OK.

### HSR **myRide** on-demand transit — expansion, and a voluntary co-mingled option for disabled riders
- **What it is:** HSR's on-demand (book-a-ride) transit service, already running in Waterdown.
- **What the source says** — "Expanding MyRide: Pathway to an Integrated Transit Pilot Project",
  HSR presentation to ACPD, **2026-05-12** (DocumentId=491526 LOADED-OK, 14pp):
  - RFI results: "18 submissions · 100% currently providing paratransit services · 89% …
    on-demand transit · 61% identified ability to integrate with current software (**Trapeze**)".
  - **New myRide zones — 2027: Mount Hope · Stoney Creek.**
  - The recommendation, quoted: "A **voluntary co-mingled option** for the duration of HSR Next
    implementation · Start with one zone and gradually expand as appropriate · Customers with
    disabilities are invited to try the service and provide feedback · **NO trips will be
    mandatory during this period**."
  - Next steps: "Consultation on on-demand service design (**Summer 2026**) · **Recommendation
    Report to Public Works Committee (July 2026)** · … Operator training · Travel Training ·
    Partnership with **McMaster University** to support this work and evaluation."
- **⚠ Future-dated — phrase true in both windows:** *as of 2026-05-12 the City had committed to
  a voluntary, non-mandatory co-mingled option and a recommendation report to Public Works in
  July 2026, with new myRide zones planned for Mount Hope and Stoney Creek in 2027.* I did not
  locate the July 2026 recommendation report.
- **Why it matters to us:** the reassurance "NO trips will be mandatory" is the answer to the
  fear a DARTS-dependent family will have when they hear "integration".
- **Existing myRide pages found via the sitemap (not yet loaded by me):**
  `https://www.hamilton.ca/home-neighbourhood/hsr/schedule-route-tools/hsr-myride-demand` ·
  two news releases about myRide arriving in Waterdown. **NEEDS-VERIFICATION** for whether
  myRide itself belongs in Layer 1 as a transit option.
- **Confidence:** HIGH on the report contents; LOW that anything is usable by a family today.

### Discretionary Benefits System Replacement — a contract extension on the system behind Special Supports
- Agenda item, Emergency and Community Services Committee: "**Purchase Order Increase and
  Service Contract Extension: Discretionary Benefits System Replacement (City Wide)**".
- **Confidence:** HIGH that the item exists; I did **not** read the report. Recorded because it
  is the administrative plumbing under `prog_hamilton_special_supports`, and a system
  replacement is a plausible future cause of intake changes. **Lead only — no claim made.**

---

## GOVERNANCE — context that changes where to look, not what a family gets

### Hamilton is dissolving its citizen advisory committees into "Community Liaison Groups" — and ACPD has NOT been dissolved
- Reports found: "**Transforming Civic Engagement - Community Liaison Groups**"; and specific
  transitions for the **Seniors Advisory Committee** (HSC26017), the **Hamilton Veterans
  Committee** (PED25215), the **Committee Against Racism** → Anti-Racism Community Liaison
  Group, the **LGBTQ Advisory Committee** → 2SLGBTQIA+ Community Liaison Group, and the **Food
  Advisory Committee** (BOH26011).
- **The Accessibility Committee for Persons with Disabilities does not appear on that list**,
  and it met **8 times in 2026**, most recently **2026-08-11** (eScribe API). So as of today the
  disability advisory route into Hamilton council **survives** while several peer committees
  did not.
- **Confidence: HIGH** on the meeting counts and on ACPD's absence from the transition reports
  I found; **MEDIUM** that ACPD is not slated for a future transition — I did not read the
  "Transforming Civic Engagement" report itself.
- **Why record it:** ACPD is the single most useful public venue in Hamilton for disability
  service facts — nearly every finding in this file came through it. If it goes, so does the
  route.

### Community Paramedicine Long-Term Care programme — made PERMANENT effective 2026-04-01
- Report **HSC26057**, Emergency and Community Services Committee, **2026-07-09**
  (DocumentId=499769 LOADED-OK, 7pp): "the community paramedic long term care program,
  delivered continuously by Hamilton Paramedic Service since January 2020, has **transitioned
  from a series of time-limited provincial grants to a permanent provincial program effective
  April 1, 2026**." Ontario announced "**$89 million in ongoing annual funding**" on
  2025-08-05, "making community care long term care program a permanent service across **all 56
  municipal paramedic services** and seven Indigenous communities in Ontario." Hamilton's
  permanent annual allocation: **$1,994,350**, 100% Ministry of Health, **12 FTEs** (1 Program
  Manager, 1 Operational Supervisor, **9 Community Paramedics**, 1 admin). Funding moved from
  the Ministry of Long-Term Care to the **Ministry of Health** in Q1 2026.
- **⚠ DISABILITY HOOK: NO-ELIGIBILITY-PROSE.** The report is a funding-and-staffing report; it
  states no resident-facing eligibility criteria at all, and the only population wording is
  "Hamilton **seniors** and vulnerable populations". The programme's name scopes it to
  long-term care. **I am NOT claiming this is in-scope** — per the brief's test 4 the title is
  not the filter. Likely **OUT-OF-SCOPE (65+)**; recorded so a later pass does not re-find it
  and so the "is it in scope?" question is asked from evidence rather than from the name.

---

## LEADS I COULD NOT SETTLE (recorded honestly, not as findings)

### CNIB Hamilton Mobile Hub — funded by the City in 2025, ABSENT from the 2026 register
- 2025 CEF: "CS - G10 · **Canadian National Institute for the Blind** · **CNIB Hamilton Mobile
  Hub** · rating C · request $10,000 · **2025 recommended $7,883**."
- 2026 CEF: I searched the full 47-page 2026 register for "CNIB" and "National Institute for
  the Blind" — **no match**.
- **⚠ WHY THIS IS A LEAD AND NOT A FINDING:** absence from a grant register means the
  organisation did not apply, or applied under another name, or was not listed — it does **not**
  mean the programme ended. This is exactly the false-correction shape the Toronto run measured.
  **Do not record the Mobile Hub as ended on this evidence.** CNIB Hamilton is already carried
  (`04_provlocal` #36); the Mobile Hub as a distinct programme needs a direct check with CNIB.
- **Disposition: NEEDS-VERIFICATION / PHONE.**

### The Schedule 25 accessible-taxi review promised for Q2 2026
- ACPD was told in Q4 2025 that Licensing and By-law staff would "report back with the full
  **City Licensing Code, Schedule 25 review in Q2 2026**". Q2 2026 has passed. I found **no
  Schedule 25 report** in any 2024–2026 agenda across the 12 committees I pulled, including
  Planning Committee (26 meetings) and General Issues Committee (26 meetings). Either it slipped,
  or it went to a committee/venue I did not sweep. **Unsettled. Disposition: NEEDS-VERIFICATION.**

### The July 2026 myRide recommendation report to Public Works Committee
- Promised in the 2026-05-12 ACPD presentation. Not located in the Public Works Committee
  agendas I pulled (10 meetings in 2026). **Unsettled.**

### Whether ATS no-show enforcement actually began in Q3 2025
- PW25049 states a target, not a commencement. No later confirming report found. **Unsettled.**

---

## ⭐ LATE ADDITION — the strongest correction in this file, found by fixing a gap in my own sweep

*(Method note, recorded honestly: my first pass fetched agendas for only 8 of the 12 committees
I had listed — Public Works, General Issues, Council and Planning were enumerated but never
fetched. The sub-agent's press finding about residential care pointed at a General Issues
Committee report I therefore did not have. I fetched the missing 101 agendas, rebuilt the
attachment index from 1,811 to **7,380** entries, and found the reports below. The four
verified absences in the hunt record were re-run against the complete set.)*

### `prog_hamilton_rcf_subsidy` — Council approved a REPLACEMENT model in Dec 2025; the current programme runs until **April 2028**
- **What we appear to carry:** `prog_hamilton_rcf_subsidy`, with correction C10 describing the
  order of operations (find a facility → operator refers → City income-tests) and "over 40" of
  70+ facilities in the subsidy programme.
- **What the sources say** — two numbered staff reports to General Issues Committee:
  **HSC25022(a)** (**2025-12-03**, 8pp, DocumentId=477310 LOADED-OK) and **HSC25022(b)**
  (**2026-07-29**, 12pp, DocumentId=503340 LOADED-OK).

  **The decision:** "That the **Housing with Related Supports Funding Care Model**, a tiered
  service funding model with staffing and supports aligned to resident needs, **BE APPROVED in
  principle**". Developed by **KPMG**. Council approved it in **December 2025**.

  **⚠ THE FACT THAT MUST BE PHRASED TRUE IN BOTH WINDOWS** — recommendation (c) of HSC25022(a):
  "That staff BE DIRECTED to **continue the current Residential Care Facility Subsidy Program
  until Council approves its replacement** with the Housing with Related Supports and Care
  Model." And HSC25022(b), three weeks ago: "the official launch for early onboarded operators
  is **targeted for April 2028**"; "a multi-year, multi-phased process, with the new model
  taking effect for early adopters in **April 2028**."
  **So: the programme a family applies to today is the CURRENT one, and it is expected to run
  in its current form until at least April 2028. A replacement is approved but not in force.**
  Saying "Hamilton has replaced its RCF subsidy" would be wrong for the next eighteen months.

- **The disability hook — explicit, and better than anything on the public page (quoted):**
  "Current residents include people with **mental health and addiction challenges,
  developmental disabilities, acquired brain injuries**, histories of homelessness and senior
  adults." This is the first source in this sweep to state the RCF population in disability
  terms, and it squarely covers our population.

- **Hard numbers that correct or sharpen correction C10:**
  - "The City of Hamilton pays the contracted Owner/Operator … on a per diem basis of **$65 a
    day**."
  - Residents "are able to keep a **personal use allowance of $150 per month** (to help with
    items not covered by their stay), and their remaining income is paid to the
    Owner/Operator." ← **This is the single most consequential fact for a family**: a resident
    on ODSP keeps $150/month and nothing else. C10 does not carry it.
  - "the City of Hamilton has contractual agreements with **45 Residential Care Facilities,
    with a total of 803 contracted beds**." (C10 says "over 40 … part of the subsidy program"
    and the City publishes 44 — this dates the figure precisely at 2025-12-03.)
  - "The **Provincial Homelessness Prevention Program funds 100%** of the Residential Care
    Facility Subsidy Program. The funding allocation to support Residential Care Facilities is
    **$8.7M**." ← the programme is provincially funded, not municipally, and its continued
    funding is explicitly conditional: "program alignment with the Provincial Homelessness
    Prevention Program criteria is **necessary to ensure continued funding**."
  - "**Only two facilities in the subsidy program are non-profit**" — the rest are private
    businesses.

- **The change most likely to alter the front door:** intake is to be integrated into
  Hamilton's **Coordinated Access** system using **VI-SPDAT / SPDAT** acuity assessment and
  By-Name Data. Quoted on why: "The current intake assessment form offers **limited insight**
  into residents' needs or available supports, relying mainly on **yes/no questions focused on
  flight risk, personal hygiene, emergency transfer ability, and incontinence**."
  **If this lands, correction C10's order of operations changes** — referral would come through
  Coordinated Access rather than operator-first. **Not yet in force. Do not pre-empt it.**

- **Other named context:** the **2024 Coroner's Inquest** recommendations are an input
  (Appendix B to HSC25022(a), DocumentId=477311); so is the **Juravinski Research Institute —
  Integrated Residential Care Initiative** report "Reframing Housing with Related Supports — A
  Current Status on Hamilton's Residential Care Facilities and a Roadmap for Change".
  Stakeholders named **Schedule 20** compliance as a difficulty — the same Schedule 20
  assessment C10 identifies as the admission gate.

- **How confident I am that it applies to US: HIGH.** Two numbered City reports, the second
  dated three weeks before this sweep. **The correction is not "the programme changed" — it is
  that a change is COMING and has a date, while the current rules stand.** That distinction is
  the whole value here, and it is exactly the shape that a page-only sweep cannot see.
- **Confidence:** HIGH.
- **Modality + provenance:** my sub-agent's press sweep found a CBC Hamilton piece (2026-01-20)
  reporting a tiered funding model; that pointed me at the General Issues Committee, which my
  first pass had not fetched. The press gave the lead; the staff reports gave the evidence.
  Recorded because it is a clean argument for running the press and the council record together.

### Implementation phases as published (HSC25022(b), 2026-07-29)
- **Phase 1 — completed December 2025:** KPMG model developed and approved by Council.
- **Phase 2 — underway:** implementation planning; consultations with Housing Services,
  Licensing and Bylaw Services, Planning, Hamilton Public Health Services, Public Engagement,
  Procurement and IT.
- **Phase 3 — July to December 2026:** "detailed program design, including **referral
  pathways**, case management expectations, service standards, funding administration
  processes, performance measures, transition processes, and operator working group
  engagement," plus targeted public engagement.
- **Launch for early-adopter operators: April 2028.**
- Participation is **operator-elective**: the model "will transform the funding model for
  subsidized Residential Care Facilities **that choose to participate**", with operators
  "having the ability to **select their Tier of focus**". So even after April 2028 the landscape
  may be mixed.
