# 05_news — City of Windsor area — findings

Modality: local news + council/staff reports (the "what's NEW/ENDING/JUST CHANGED" sweep).
Lead: me (claude-sonnet-5). Two sub-agents spawned (claude-sonnet-5 each, declared below), one
level deep, neither spawned children. Coverage window target: ~March 2025 – 2026-09-14 (18
months). Status: being written EARLY and re-saved as research continues.

---

### Vulnerable Persons Registry (Windsor Police Service)

- **What it is:** A free police registry for people who may wander from their place of safety
  (dementia, an infirmity that causes wandering, or incapacity to recognize danger). Caregivers
  register the person's description, routines and special needs so officers can respond faster
  in an emergency; registrants renew annually (no reminder sent).
- **Who runs it:** Windsor Police Service, in partnership with the Alzheimer Society of
  Windsor-Essex County.
- **Which municipality/municipalities:** Windsor and Amherstburg only ("the vulnerable
  individual must be a resident of Windsor or Amherstburg" — explicit exclusion of the other
  seven municipalities, which are OPP- or other-service-policed).
- **Catchment:** "resident of Windsor or Amherstburg" (source's own words).
- **Disability hook:** "Any person with a form of dementia. Any person with an infirmity that
  causes them to wander... Any person incapable of understanding their surroundings and
  recognizing danger" — this is broader than seniors/dementia-only; an infirmity causing
  wandering or incapacity to recognize danger covers acquired brain injury and some
  intellectual/developmental disabilities in the 0–65 population, not only 65+ dementia.
- **Ages:** not age-restricted in the eligibility text; defined by condition, not age.
- **Cost / value:** Free ("No. Registration is free.")
- **How to apply:** Online via "Register Now" (`vulnerablepersons.citywindsor.ca`), or call
  (519) 255-6700 ext. 4151 for registration assistance.
- **URLs:** `https://www.windsorpolice.ca/services/registries/vulnerable` — LOADED-OK (200,
  9,348 b, plain curl, full first-party content quoted above). Registration portal
  `https://vulnerablepersons.citywindsor.ca/MyApplications` — LOADED-OK (200, login page only,
  no description content — the WPS page above is the evidence source).
- **Contact:** (519) 255-6700 ext. 4151; emergency 9-1-1; non-emergency 519-258-6111 (page
  header).
- **Currency evidence:** Live, functional first-party page with a working registration link;
  no dated news item found, but the WPS site's own nav actively surfaces it as a current
  service (2026-09-14 fetch).
- **Confidence:** high — first-party WPS page, explicit catchment, explicit eligibility.
- **Modality + provenance:** found by direct navigation from `citywindsor.ca`'s E-Services nav
  link ("Vulnerable Persons Registry" → resolved to `windsorpolice.ca`), not a search hit.
- **Already carried?** `grep -i "vulnerable persons registry" data/local_resources.csv
  data/programs.csv` → 3 hits in local_resources.csv, 5 in programs.csv, but ALL for other
  police services (York Regional Police, Brampton Fire, Peel Regional Police, Toronto Police
  Service, Niagara Regional Police / MedicAlert, Waterloo Region) — **no Windsor Police Service
  entry exists.** NEW for this area.

---

### Autism Registry (Windsor Police Service)

- **What it is:** A free police registry, structurally identical to the Vulnerable Persons
  Registry but specifically for autistic individuals — physical description, routines, special
  needs on file so officers can respond faster if the person wanders. Registrants can also get
  a house/vehicle decal noting an occupant with ASD who may not respond to verbal commands.
- **Who runs it:** Windsor Police Service, in partnership with **Autism Services Inc.**
  (decals are Autism Services Inc.'s; support referral is to Autism Services Inc.).
- **Which municipality/municipalities:** Windsor and Amherstburg only (identical eligibility
  clause to the VPR above: "the autistic individual must be a resident of Windsor or
  Amherstburg").
- **Catchment:** "resident of Windsor or Amherstburg" (source's own words).
- **Disability hook:** explicitly for autistic individuals; direct disability hook, no inference
  needed.
- **Ages:** not age-restricted in the eligibility text — covers the full 0–65 autism population.
- **Cost / value:** Free.
- **How to apply:** Online via "Register Now"; same phone line, (519) 255-6700 ext. 4151.
- **URLs:** `https://www.windsorpolice.ca/services/registries/autism` — LOADED-OK (200, 9,274 b,
  plain curl, full first-party content quoted above).
- **Contact:** (519) 255-6700 ext. 4151.
- **Currency evidence:** Live first-party page, working registration link, sits in WPS's own
  "Registries" nav alongside the VPR and Project Lifesaver (2026-09-14 fetch).
- **Confidence:** high.
- **Modality + provenance:** found via the Windsor Police Service sitemap.xml
  (`windsorpolice.ca/sitemap.xml`), enumerated after finding the VPR page (the sitemap listed a
  sibling `/services/registries/autism` URL) — zero WebSearch cost.
- **Already carried?** `grep -i "autism registry" data/local_resources.csv data/programs.csv` →
  0 hits. **Autism Services Inc.** (the partner org) was independently flagged as not-yet-carried
  by sub-agent 2 (media sweep) via its Bruce Awad Summer Program finding — confirms this is a
  net-new provider organisation with (at least) two local programme touchpoints now surfaced.
  NEW for this area.

---

### Windsor-Essex Project Lifesaver — currently on a WAITLIST for new bracelet clients

- **What it is:** A non-profit wandering-response programme: registered clients wear a
  battery-powered radio wrist transmitter; trained police/first-responders use a receiver to
  locate the person quickly if they wander. Also offers a GPS-watch alternative (Theora
  Connect) for a caregiver-paid ~$35/month cellular subscription. ⚠ **Currently NOT accepting
  new bracelet clients** — the org's own home page states: *"Windsor-Essex Project Lifesaver
  wishes to inform you that due to increased and unprecedented demand for our tracking
  bracelets, we are currently unable to provide tracking bracelets at this time. If you are
  interested in obtaining a tracking bracelet, please be assured that you will be placed on the
  waiting list and contacted when new bracelets arrive."* This is exactly the
  "closed-to-new-requests" pattern this modality is built to catch — a family calling in cold
  would otherwise not know to ask about the wait.
- **Who runs it:** Windsor-Essex Project Lifesaver (independent non-profit; program cost is
  covered by the Alzheimer Society of Windsor & Essex County and private donors — "no cost for
  clients enrolled in our Program"). Operates in partnership with Windsor Police Service, the
  OPP (Essex detachment), and the Windsor Police Association.
- **Which municipality/municipalities:** all nine — region-wide. Three listed operating
  addresses: Windsor (4363 Ashfield Crescent), OPP Essex detachment (1219 Hicks Rd., Essex —
  covering the OPP-policed county municipalities), and the Windsor Police Association (548
  Windsor Ave.).
- **Catchment:** not spelled out as a residency rule the way the WPS registries are, but the
  three physical/partner addresses (Windsor city police, OPP Essex, Windsor police association)
  indicate county-wide reach, unlike the WPS-only VPR/Autism registries above which are
  Windsor+Amherstburg-only. "All referrals for Project Lifesaver must come from the police or
  the family following a significant wandering incident."
- **Disability hook:** eligibility prose (quoted): "to provide aid to those afflicted with
  Alzheimer's, Autism, Down's syndrome and dementia disorders" and, separately, "Autism and
  Other Related Conditions Clients — Cases are evaluated for eligibility on a case-by-case
  basis. Key requirements include prior history of wandering, level of supervised care and
  caregiver commitment." **⚠⚠ READ FOR EXCLUSION, per the brief's own trap**: the
  Alzheimer's/dementia eligibility list requires the client "does not operate a motor vehicle,"
  "does not have a history of violence or extremely aggressive behaviour," and — the load-bearing
  clause — **"is under 24 hour supervised care. If not, what is the maximum amount of time the
  client is left alone unsupervised"** — the page states plainly "Most often, it is the 24-hour
  supervision criteria that eliminates clients from participating in the Program." This is a
  materially narrower eligibility bar than the name suggests, and should be carried in
  `diagnosis_gate_notes` if this becomes a row.
- **Ages:** not age-gated by the criteria text — Autism and "other special needs requirements"
  clients are explicitly in scope regardless of age (0–65 relevant).
- **Cost / value:** Free for the bracelet programme (Alzheimer Society + donor funded); GPS-watch
  alternative is free hardware but the caregiver pays the ~$35/month cellular subscription.
- **How to apply:** Referral only, "from the police or the family following a significant
  wandering incident" — no self-serve intake form; contact via the org's Contact Us page/phone.
- **URLs:** `https://www.windsor-essexprojectlifesaver.com/index.php` — LOADED-OK (200,
  5,112 b, plain curl; the waitlist banner is live text on the homepage, not a hidden/commented
  element — confirmed by reading the raw fetched body, not a rendered screenshot, so this is
  the strongest form of "renders" confirmation available from a non-JS fetch).
  `.../eligibility_criteria.php` — LOADED-OK (200, 4,345 b). `.../program_cost.php` —
  LOADED-OK (200, 3,622 b). `.../contact_us.php` — **409** (blocked; contact details were
  instead taken from the footer present on every other page of the site, which repeats the
  same three addresses/phones/emails). Linked from `windsorpolice.ca/services/project-lifesaver`
  (200, 8,356 b) as "the Windsor-Essex Project Lifesaver webpage."
- **Contact:** Windsor: 4363 Ashfield Crescent, Windsor, ON N9G 2G8. OPP Essex: c/o Ontario
  Provincial Police, 1219 Hicks Rd., Essex, ON N0R 1K0, Jacqueline.winand-bacon@opp.ca,
  (519) 723-2491. Windsor Police Association: 548 Windsor Ave., Windsor, ON N9A 1J5,
  rderus@windsorpoliceassociation.ca. Also richard.derus@gmail.com, (519) 969-0510.
- **Currency evidence:** the waitlist banner is itself dated-in-spirit operational evidence (an
  org that has stopped fulfilling new requests due to "increased and unprecedented demand" is
  self-evidently currently operating, just constrained) — but it carries NO date/timestamp, so
  the finder cannot say how long the waitlist has been in effect. **This is a gap**: Phase B/a
  verifier should try to date this banner (Wayback CDX on this URL) before writing a
  `funding_period_rules`/`typical_annual_value_notes` claim that could go stale.
  `windsorpolice.ca/services/project-lifesaver` corroborates the org still exists and is
  the WPS-endorsed referral target as of 2026-09-14.
- **Confidence:** high on existence/catchment/eligibility; **medium on currency of the
  waitlist claim specifically** (undated banner) — flag both.
- **Modality + provenance:** found via `windsorpolice.ca`'s "Registries" nav (Project Lifesaver
  sibling link to the VPR/Autism registries above), zero WebSearch cost.
- **Already carried?** `grep -i "project lifesaver" data/local_resources.csv data/programs.csv`
  → 1 hit, `prog_project_lifesaver_simcoe` (Simcoe County) — a **different, separate chapter**.
  No Windsor-Essex Project Lifesaver entry exists. NEW for this area.

---

### Bruce Awad Summer Program (Autism Services Inc. of Windsor and Essex County)

- **What it is:** A day program for children/youth with Autism Spectrum Disorder, running
  Monday–Friday, 9am–3pm, for a 6-week summer session (2026 dates: July 6 – August 14). Highly
  structured, mostly one-to-one staffing; activities include fitness, arts/crafts, music, daily
  living skills, and community outings (swimming, gymnastics, splash pads, parks). Named for
  Bruce Awad, the program's creator, since 2010; running since 1984.
- **Who runs it:** Autism Services Incorporated (ASI) of Windsor and Essex County.
- **Which municipality/municipalities:** Windsor & Essex — locations are school sites decided
  each April by the Windsor-Essex Catholic District School Board; historically Our Lady Of
  Perpetual Help Catholic Elementary (Windsor) and Holy Name Catholic Elementary (Essex).
- **Catchment:** not stated as a residency rule; the org is "of Windsor and Essex County" and
  runs the program at sites in both.
- **Disability hook:** direct — "a psychiatric diagnosis of autism," APA-consistent diagnosis
  required, first-time applicants must submit an assessment & diagnosis report.
- **Ages:** "children between 6 to 17 years" — updated eligibility (as of 2025-02-06): "Students
  must be 6 years of age by June 30th and under 18 years of age by July 15th."
  ⚠⚠ **Exclusions, quoted directly (read past the headline eligibility)**: "Students MUST NOT
  live in a residential setting." "The program supports students with a maximum one student to
  one support worker ratio. Students requiring more than 1:1 support on a continuous basis are
  not eligible." "Students must be exempt from any extreme health care conditions or needs."
  "Autism Services Inc. reserves the right to refuse to provide services to any student when
  the program staff determines that the student cannot be provided with adequate support."
- **Cost / value:** $3,000 for the 6-week session (updated 2025-10-20, i.e. this is the current
  live price, not a stale figure). A non-refundable $250 deposit is required with the
  application (refundable only if not accepted, or if withdrawn in writing by April 30).
  ⚠ **"Under current Ontario Autism Program rules, OAP funding cannot be applied to cover the
  cost of program fees"** — an explicit, quotable exclusion a family needs to know before
  assuming their OAP core-services budget covers this.
- **How to apply:** Annual application window; **for 2026 it closed 2025-12-01, 4:00pm sharp**
  ("Applications received after this deadline will not be accepted for the 2026 program"),
  $250 deposit due with the application. "There is often a waiting list." The 2027 window opens
  "at the beginning of November 2026" — request the package via an online form.
- **URLs:** `https://autismservicesinc.com/bruce-awad-summer-program/` — LOADED-OK (200,
  56,437 b, plain curl, full admissions criteria and 2026 particulars quoted above).
  `https://autismservicesinc.com/2025/11/18/the-application-window-for-the-2026-summer-program-is-open-until-december-1st-2025/`
  — LOADED-OK (200, 58,795 b) — the deadline announcement post.
- **Contact:** 519-966-7283 (also serves French-language callers at the same number); mail
  Autism Services Incorporated, 3640 Wells Street, Windsor, Ontario N9C 1T9.
- **Currency evidence:** two dated updates within the 18-month window — the age-cutoff rule
  "(UPDATED, February 6, 2025)" and the fee "(Updated October 20, 2025)" — plus the live 2026
  program dates and a "now closed" banner on the program page itself (fetched 2026-09-14),
  confirming the page is actively maintained, not a stale artifact.
- **Confidence:** high — first-party org page, explicit dates, explicit eligibility including
  exclusions, deadline independently corroborated by sub-agent 2's news-post find.
- **Modality + provenance:** originally surfaced by sub-agent 2 (media sweep) via WebSearch/
  WebFetch on the December-deadline announcement post; I (lead) independently re-fetched both
  that post and the program's own permanent page (found via a nav link on the post, zero
  additional WebSearch) to verify and extract the full admissions/fee/exclusion detail above.
- **Already carried?** `grep -i "bruce awad\|autism services inc" data/local_resources.csv
  data/programs.csv` → 0 hits. NEW for this area. (Autism Services Inc. is also the partner
  organisation behind the Windsor Police Service "Autism Registry" above — two independent
  programme touchpoints for the same net-new provider.)
- ⚠ **Site-integrity note (not part of the evidence, flagged for awareness):** a guessed
  `/contact-us/` path on this WordPress site returned a 404 page whose body was polluted with
  unrelated injected spam-link content (classic compromised-WordPress-404 pattern) — the
  contact details above came from the working nav/footer content on 200-status pages instead,
  not from that 404 body, and that 404 content was not used for anything. Worth a security
  heads-up for whoever handles this provider relationship going forward.

---

### Mental Health and Addictions Urgent Crisis Centre (MHAUCC), Hôtel-Dieu Grace Healthcare — expanded to 24/7 (context on a 2025 change, offered as a candidate)

- **What it is:** A walk-in and phone crisis service for mental health and addictions crises,
  serving as one of HDGH's entry points into the Ministry of Health's treatment system for
  Windsor-Essex residents. Also runs the Community Crisis Centre in partnership with community
  social agencies. **Change in the window:** addictions services from HDGH's former Addiction
  Assessment and Referral program were absorbed into MHAUCC effective **2025-05-01**; per
  sub-agent 2's independently-sourced primary release, police access was expanded to 24/7 with
  4 new stabilization beds effective **2025-02-11**.
- **Who runs it:** Hôtel-Dieu Grace Healthcare (HDGH), Windsor-Essex's regional
  mental-health/addictions hospital.
- **Which municipality/municipalities:** City of Windsor (single site), serving all of
  Windsor-Essex as a regional draw.
- **Catchment:** "Windsor-Essex residents" (source's own words).
- **Disability hook:** direct — mental illness and addictions crisis; "intended for those
  individuals aged 16 years or older who are experiencing a mental health or addictions crisis
  who cannot safely wait for community mental health and addiction support."
- **Ages:** 16+ (not the full 0–65 window; 0–15 excluded by the service's own eligibility text
  — quote it as such if authored).
- **Cost / value:** not stated as a fee-for-service; a hospital-delivered walk-in/crisis service
  (implicitly OHIP-covered, not confirmed explicitly on the page).
- **How to apply:** "Self-referral, physician and healthcare provider referrals accepted.
  Walk-in during hours of operation."
- **URLs:** `https://www.hdgh.org/mhaucc` — LOADED-OK (200, 33,606 b, plain curl, full service
  description, hours, referral and location text quoted above). Sub-agent 2 additionally
  WebFetched `https://windsoressex.cmha.ca/hotel-dieu-grace-healthcare-announces-expansion-of-mental-health-and-addictions-urgent-crisis-centre-mhaucc-to-support-policing-partners/`
  (the 2025-02-11 joint CMHA/HDGH release, quote confirmed: *"This expansion means policing
  partners will now have access 24 hours a day, seven days a week..."*) — I did not
  independently re-fetch this one; treat that specific quote as sub-agent-sourced, one level of
  removal from my own verification, though the underlying service page I fetched myself
  corroborates the 24/7-current-state facts (addictions absorption date, walk-in 24/7 crisis
  line) directly.
- **Contact:** Crisis line 519-973-4435 (24/7); program questions 519-257-5111 ext. 72612;
  1030 Ouellette Ave., Windsor (adjacent to Windsor Regional Hospital Ouellette Campus ED).
- **Currency evidence:** the 2025-05-01 addictions-absorption date and 2025-02-11 police-access
  expansion date both sit inside the 18-month window; page fetched live 2026-09-14.
- **Confidence:** high on the service's current existence, hours, referral route and the
  2025-05-01 addictions-absorption fact (all from my own first-party fetch); medium on the
  exact "24/7 for the general public since [date]" framing and 2025-07–2026-05 visit-count
  figures sub-agent 2 cites from a WebSearch-summarized CBC anniversary piece it did not
  independently WebFetch — a verifier should re-pull that CBC URL before using those numbers.
- **Modality + provenance:** surfaced by sub-agent 2 via WebSearch/WebFetch on the CMHA
  release; I (lead) independently fetched HDGH's own first-party service page to verify.
- **Already carried?** `grep -i "MHAUCC\|Hotel-Dieu\|Hôtel-Dieu\|hdgh\|mental health.*addictions.*urgent"
  data/local_resources.csv data/programs.csv` → 0 hits. NEW for this area.

---

### Out-of-scope items tripped over (one line each, per brief)

- **P2P Neighbourhoods Program expansion to Amherstburg and Leamington** (citywindsor.ca
  newsroom, published 2025-08-26; new neighbourhood leads United Way/Centraide Windsor-Essex in
  Leamington, Amherstburg Community Services in Amherstburg) — a general poverty-reduction
  community-organizing program, no disability hook stated; out of scope, not written as a
  candidate.
- **"Outreach Winter Expansion to Support Vulnerable and Homeless Community Members"**
  (citywindsor.ca newsroom, published 2026-03-02; MOST van hours expanded through
  2026-03-31 via HDGH/CMHA-WECB/FSWE) — homelessness outreach, not disability-keyed; out of
  scope.
- **City of Windsor "School Extras Transition Plan"** and the paired "students... to benefit
  from expanded public transit access" release (2025-06-02 and 2025-08-27) — mainstream student
  transit routing change (four high schools moved from dedicated school buses onto Transit
  Windsor's regular network); no accessibility/disability angle stated in either release; out
  of scope, though it is CONTEXT worth a verifier's eye if a future disability-transit answer
  ever needs to know Transit Windsor's general route history changed materially in Sept 2025.

### Context (not a candidate, but corrects/extends a Phase A open item)

- **Transit Windsor becomes a City of Windsor department, effective 2026-10-18** (council
  decision announced 2026-04-13, citywindsor.ca newsroom): the Transit Windsor Board of
  Directors will be discontinued; Transit Windsor staff become City employees; ATU Local 616's
  collective agreement continues; the department will sit under Economic Development. Quoted:
  *"Effective October 18, 2026, the Transit Windsor Board of Directors will be discontinued, and
  all aspects of Transit Windsor's operations will be governed by City Council as a whole."*
  This is worth flagging for Phase B/verification because **Handi-Transit is "a non-profit
  organization contracted BY THE CITY"** (per Phase A) — a governance change to the City side of
  that contracting relationship is exactly the kind of structural shift that could (but is not
  yet shown to) affect Handi-Transit's own contract terms. No direct evidence either way was
  found; flagging as a watch item, not a claim.
- **Affordable Pass Program (APP) in Leamington — the "50%" figure is CURRENT, not stale.**
  Phase A flagged Leamington's APP page as showing "50%" (vs Windsor/LaSalle's 49%) and
  suspected staleness because the same page still sold LTW passes after that route ended.
  citywindsor.ca's own newsroom (published 2025-01-14): *"The APP subsidizes residents living in
  low-income households at a discounted rate of 50% before taxes"* for Leamington's LT-Go
  On-Demand Transit specifically — confirming 50% is Leamington's actual, current, City-stated
  rate (not a copy-paste error), while the LTW-pass mention on Leamington's own page remains
  separately stale (that part of Phase A's flag stands). Useful correction for whoever authors
  the APP row: the rate genuinely differs by municipality, it is not one number with a typo.
- **Handi-Transit funding was a live 2026-budget fight, not cut** (sub-agent 2, MEDIUM
  confidence — WebSearch-summarized, not independently WebFetched by either of us): Council
  reportedly found ~$300,000 elsewhere in the 2026 budget specifically to protect Handi-Transit
  (plus Artcite, Life After Fifty, the Windsor Symphony Orchestra) from proposed cuts. No
  eligibility/re-certification change found either way. Worth a verifier re-pull of
  `cbc.ca/news/canada/windsor/windsor-budget-approved-user-fees-cap-school-extras-9.7061938`
  before citing the dollar figure.
- **Sun Parlor Home (County-owned 206-bed LTC, Leamington) — a "Comprehensive Analysis and
  Feasibility Study" plus a new "Service Delivery Review"** were discussed/expanded at County
  of Essex Council on 2025-05-07 (sub-agent 2, LOW-MEDIUM confidence — the only news-media link
  found redirected to a dead target and could not be independently verified; named consultant
  Bessant Pelech Associates Inc.). This is exactly the kind of language that can precede a
  service-model or bed-count change at a facility families may be relying on — **flagged for
  whoever reviews sub-agent 1's County of Essex eSCRIBE sweep to pull the 2025-05-07 agenda
  package directly**, since the council-business channel is the authoritative one here and the
  news-media channel came up empty.
- **Caldwell First Nation got its first LT-Go (Leamington local transit) stop, on reserve
  land**, alongside Phase 2 of an on-reserve housing expansion (16 more homes started
  construction Jan 2026; 27 planned total) — reported 2025-11-21 (sub-agent 2, MEDIUM
  confidence, two independent outlets, neither independently WebFetched). No disability hook
  stated; out of scope as a candidate, but useful confirmation that Leamington's LOCAL transit
  (LT-Go, distinct from the discontinued regional LTW) now reaches Caldwell, and that Caldwell's
  housing programme is actively expanding — context for anyone modelling Caldwell's own
  services per the Phase A First Nations item.
- **Community Living Windsor** surfaced repeatedly (sub-agent 2) as an active, currently
  operating provider with no Layer 1 row (`grep -i "community living windsor"
  data/local_resources.csv data/programs.csv` → 0 hits, confirmed independently by me).
  Not chased to a specific programme/news item in this sweep — flagged as a provider-coverage
  gap for whoever owns provider onboarding, same as Autism Services Inc. above.

### WECF / United Way — grant-recipient sweep: a verified absence, not a find

- Checked `wecf.ca` (WindsorEssex Community Foundation) `/agency-funds/` (a generic
  fund-structure page, no named funds listed) and the 2025 Annual Meeting & Grant Awards
  Ceremony post (`wecf.ca/2025-annual-meeting-grant-awards-ceremony/`, published 2025-11-05):
  **none of the 7 named 2025 Community Impact Grant recipients had a disability hook**
  (Arts Council Windsor and Region, Town of Tecumseh election turnout, Downtown Windsor BIA,
  Essex Centre BIA, Kiwanis Music Festival, Windsor Jewish Community Centre, YMCA of
  Southwestern Ontario). **Verified absence, grain: the foundation's own award-announcement
  post for its 2025 grant cycle, LC_ALL=C grep for disab/accessib/autis = 0 hits.** The
  2026-2027 cycle was open for applications at fetch time (2026-09-14) with no recipients yet
  named.
  Checked United Way Windsor-Essex Chatham-Kent (`weareunited.com/gethelp/`): the site is
  fundraising/advocacy-oriented and routes residents to 211 for services; it publishes no
  funded-agency directory page I could locate without WebSearch (budget exhausted by this
  point — see hunt record). **Not a verified absence** of a funded-agency list, just an
  unresolved gap — a verifier with search budget should check for a dedicated "Community
  Investment" or "funded partners" page.
- **Tecumseh's "Snow Angels" transition to the Community Support Centre of Essex County (CSC)
  is now COUNCIL-CONFIRMED and dated** (sub-agent 1, HIGH confidence — I independently
  re-fetched `tecumseh.ca/news-notices/posts/council-connect-july-28-2026/` myself and the
  quote below matches verbatim): Tecumseh Council, 2026-07-28, *"Volunteer recruitment and
  retention have steadily declined... Council received the report, approved transferring the
  responsibility and delivery of the program to the CSC, and authorized Administration to
  prepare and execute a Letter of Understanding with the CSC."* This confirms and dates what
  Phase A already flagged as in-progress ("Tecumseh: Snow Angels... transitioning to CSC...
  details will be available as details are finalized") — not a new candidate (Snow Angels is
  already a known three-of-nine-municipality programme per Phase A §6), but useful dated
  confirmation for Phase B: **CSC now administers or will administer Snow Angels in Essex,
  Lakeshore AND Tecumseh** (the council item states CSC "already operates successful Snow
  Angels programs in Essex and Lakeshore").
- **Two open items surfaced by sub-agent 1's council-business sweep, not yet resolved into
  candidates:** (a) a County of Essex report **"Update-City of Windsor 2026 Budget-Residential
  Services Homes (RSH) Per Diem Rate"** (2026-03-04, `coe-pub.escribemeetings.com`
  `FileStream.ashx?DocumentId=28388`) — the PDF was not opened; "Residential Services Homes"
  plausibly ties to the County's own Residential Services Homes Program (11 homes, 200+
  low-income adults needing help with daily living, per Phase A) and a rate change there would
  matter, but this is unverified and needs a follow-up read. (b) LaSalle's own council budget
  package names a **"Handi-Transit"** funding line (`pub-lasalle.escribemeetings.com`
  `FileStream.ashx?DocumentId=26354`, April 2025) — not disambiguated from Windsor's
  Handi-Transit (same regional contractor, or a separate LaSalle-specific service); flagged,
  not written as a candidate, pending disambiguation.

---

## Sub-agent 1 (council/eSCRIBE) — merged after independent review

Sub-agent 1 (claude-sonnet-5, declared, one level deep, spawned no children) completed its
council-business sweep after my first report to the orchestrator. I read its file
(`scratchpad/w2_05_news/subagent1_council.md`) back in full as its first verifier. Below are
the survivors — genuinely new candidates and corrections — folded in at fixed-field headings
where they clear the evidence bar as programmes, or as prose where they are context/updates to
items already in this file or elsewhere in the pool.

### ⚠ CRITICAL CORRECTION to the LTW/LTGO context note above: LTGO does NOT cover the Windsor trip

Sub-agent 1 independently re-confirmed the LTW discontinuation (same primary source, same
quote) and added the one fact neither Phase A nor my first pass had: **Leamington's own local
LTGO on-demand service, which some readers might assume "replaced" LTW, explicitly does not
serve the Windsor leg.** Leamington's own transit page (reached via the municipality's
site-AI-search tool, "municiPal AI," which cited this back to a primary URL) states: *"LTGO
operates within Leamington's service zone and does not provide the former regional connection
to Windsor... A Windsor trip can no longer be booked through the Municipality's former LTW
regional service."* LTGO does carry "a reduced-mobility booking option in the app," fare $3
adult / $2.50 seniors 60+ / free under-12 with adult, Mon–Fri 6:00am–9:30pm (shorter on
weekends). **This means a Leamington/Kingsville/Essex resident who needs to reach Windsor for a
DSO appointment, Passport-funded programme, ODSP office, or medical care has NO local-transit
path to Windsor as of 2026-04-30** — this is a stronger, more actionable version of the gap
Phase A and my first pass both flagged more softly. Corroborating council record (County of
Essex, 2025-10-01, item 12.3, Report 2025-1001-IPS-R21-AB): Council approved "up to $130,000...
toward funding the Leamington to Windsor Transit operating deficit" as a ONE-TIME bridge to wind
down the service through the end of the 2025–26 school year, not ongoing support — reconciling
exactly with Leamington's own "the County of Essex's decision not to provide ongoing financial
support" framing. Confidence: HIGH (primary-source municipal release plus a corroborating
council record from the funder's own side, both independently read by sub-agent 1; the LTGO
non-coverage quote came via the municipality's own AI search tool citing a primary URL, one
step more removed — a verifier should load that Leamington transit page directly to pin the
exact URL, which sub-agent 1 did not capture).

### County of Essex Residential Services Homes Program — NOT a new candidate, but a needed cross-reference (per coordinator instruction)

**Grep result confirming the coordinator's framing:** `grep -i "residential services homes"
data/programs.csv` → `prog_ottawa_residential_services_homes` ("Residential Services Homes
subsidy (City of Ottawa; formerly Domiciliary Hostels)" — a City-funded board-and-lodging
subsidy for adults needing supervision who have a psychiatric, developmental or physical
disability; OW/ODSP-eligible residents deemed automatically financially eligible). This
confirms "Residential Services Homes" is a real, already-modelled Ontario CMSM programme
CLASS, not a one-off Windsor-Essex quirk — the coordinator's instinct is right.

**BUT: I checked the pool, not only `data/`, per the brief's own instruction ("grep... AND
`notes/w2_pool/windsor/*pool*`" / "check a carried body's catchment, not only its existence"),
and found sub-agent 1's finding is already independently candidated** — modality file
`03_cmsm.md` (this same area's pool) carries a full, well-evidenced
`### County of Essex Residential Services Homes Program` block: County-administered, "Nine
homes provide housing to more than 200 people in need" (a correction to Phase A's "11 homes"),
eligibility "Be over 18 · Have limited assets · Agree to the placement · Have a documented
medical need," max monthly income $1,854.00, sourced to
`countyofessex.ca/en/resident-services/community-and-social-housing.aspx`. That file's own
"Already carried?" line explicitly says: *"hits exist ONLY for Ottawa's unrelated,
differently-scoped program. No Windsor-Essex or County-of-Essex row exists; do not merge with
the Ottawa row."* **Writing a second, duplicate `### <Name>` block for the same programme here
would itself be the ~18%-measured duplicate-row defect the brief warns about** — so I am not
doing that. Instead, here is sub-agent 1's genuinely NEW contribution, which `03_cmsm.md`'s
version does not have:

- **NEW FACT for whoever merges these two files' candidates into one row:** a County of Essex
  council report, **2026-03-04, item 11.1 (agenda #24), Report 2026-0304-FIN-R07-MR, titled
  "Update-City of Windsor 2026 Budget-Residential Services Homes (RSH) Per Diem Rate,"** from
  Melissa Ryan, Director, Financial Services/Treasurer
  (`coe-pub.escribemeetings.com/FileStream.ashx?DocumentId=28388`, PDF, **not yet opened by
  either sub-agent 1 or me — no WebSearch budget remains to chase this further this session**).
  This establishes that the per-diem rate paid for County Residential Services Homes beds is
  set/updated through a **City of Windsor budget process**, not a purely County one — a
  funding-mechanics detail (relevant to `funding_period_rules`) that `03_cmsm.md`'s version does
  not carry. **Confidence: medium** — the report's existence and title are confirmed (primary
  source, eSCRIBE agenda item), but the actual rate figure and any eligibility change are inside
  an unopened PDF. **Flagged for the register-merge step and for Phase B: open DocumentId=28388
  before finalizing the RSH row's funding mechanics.**

### Leamington — Accessible Customer Service Policy updated (2026-06-23) — context, not a standalone candidate

Council meeting 2026-06-23 ("Council Matters"): *"Updated the Accessible Customer Service
Policy which emphasizes the Municipality's aim to meet and exceed AODA requirements, focusing
on respect, equal opportunity and service integration"* and amended the Accessibility Award
Framework to exclude sitting Accessibility Advisory Committee-appointed Council members from
winning their own committee's award. URL: `leamington.ca/news/posts/council-matters-june-23-2026/`.
Confidence: high on quote/date, low-medium relevance — internal AODA-compliance/governance
housekeeping, not a concrete program a caregiver would act on differently because of it. Not
written as a candidate; noted in case a future Leamington-specific AODA-complaint-process
answer needs the policy's update date.

### Out-of-scope, tripped over: Leamington/County 2026 Pathway to Potential (P2P) service-agreement renewal

Same 2026-06-23 Leamington council meeting: *"Authorized the 2026 Service Agreement between the
County of Essex and The Municipality of Leamington for the delivery of the Pathway to Potential
(P2P) poverty reduction programs."* General poverty-reduction administrative renewal, no
disability hook stated — consistent with the other P2P items already logged as out-of-scope
above. One line, per the brief.

### Essex Recreation Complex — two new accessible pool lifts installed (2026-03-24)

- **What it is:** Two new accessible pool lifts installed at the Essex Recreation Complex pool,
  funded by the Province of Ontario's "Enhancing Access to Spaces for Everyone" grant. Quoted:
  *"The newly installed lifts will help remove barriers for residents of all ages and abilities,
  making it easier to participate in swim programs, fitness activities, rehabilitation, and
  social recreation... The accessible lifts are now available for use at the Essex Recreation
  Complex pool."*
- **Who runs it:** Town of Essex (Culture & Recreation), provincially grant-funded.
- **Which municipality/municipalities:** Essex only (one facility).
- **Catchment:** the Essex Recreation Complex specifically; not stated as Essex-residents-only.
- **Disability hook:** "residents of all ages and abilities... rehabilitation" — physical
  accessibility infrastructure at an existing public pool.
- **Ages:** not age-gated — "residents of all ages and abilities."
- **Cost / value:** not a separate fee; an amenity at the existing Essex Recreation Complex pool
  (already the site of Essex's C.A.R.E. recreation-support programme per Phase A).
- **How to apply:** no separate application — use is bundled into normal pool access/programme
  registration at the facility.
- **URLs:** `https://www.essex.ca/news/posts/new-accessible-pool-lifts/` — LOADED-OK by
  sub-agent 1 (not independently re-fetched by me — no WebSearch/fetch budget spent verifying,
  noting the one-remove status honestly).
- **Contact:** not captured in this pass; likely Essex Culture & Recreation, 519-776-7336 x1052
  (per Phase A's existing contact for the same department).
- **Currency evidence:** dated ribbon-cutting/news post, 2026-03-24, within the 18-month window;
  "now available for use" (present-tense, current).
- **Confidence:** high on the fact/date (primary source, direct quote per sub-agent 1); I have
  not independently re-verified this one myself, so treat it as sub-agent-1-sourced pending a
  lead/verifier re-fetch.
- **Modality + provenance:** sub-agent 1, browsing essex.ca's "Community Services" news category
  directly (essex.ca's own site search did not cooperate with browser automation — see hunt
  record).
- **Already carried?** Not separately checked against `data/` as a standalone row (this is more
  an amenity-level fact about the Essex Recreation Complex, which is already referenced under
  Essex's Phase A recreation-subsidy delivery body) — flagged as context/an amenity update
  rather than pushed as its own program row; a verifier should decide whether this belongs as a
  detail inside Essex's existing recreation-programme row rather than a new one.

### Township of Pelee — accessible-entrance grant declined two years running (2024 AND 2025) — a genuine unmet need, not a program

Pelee's own annual "Year in Review" documents, two consecutive years: *"2024 Ontario Trillium
Foundation-Resource Room and Accessible Entrance – Not Funded"*
(`pelee.org/wp-content/uploads/2025/03/Year-in-Review-2024.pdf`) and *"2025 Ontario Trillium
Foundation-Resource Room and Accessible Entrance – Not Funded"*
(`pelee.org/wp-content/uploads/2026/02/5.B-Year-in-Review-2025.pdf`). Not a program — a
**verified, dated absence of physical accessibility infrastructure** on Pelee Island (which
building this was for is not stated in either document). Sub-agent 1's own method note: Pelee's
council portal is an unsearchable WordPress PDF archive (438 files, 2014–2026-09); it sampled
only the two Year-in-Review summaries, not the ~90 individual agenda/minutes PDFs in-window —
**treat Pelee's council-business coverage as PARTIAL, not exhaustive.** Confidence: medium (the
quoted fact itself is solid; the underlying building/location context is not captured).

### Additional context: Sun Parlor Home council business — routine, no disability-navigation change found

Sub-agent 1 catalogued five separate Sun Parlor Home items across the window (Strategic
Initiatives Update and Compliance Declaration, May 2025; 2026 Budget, Dec 2025; LSAA Compliance
Declaration, May 2026; Annual Departmental Review, June 2026; Committee-of-Management
composition, Sept 2026) — all routine post-election governance/compliance/budget items, none
reading as a service-model or bed-count change a caregiver would need to know about. This adds
council-business confirmation alongside sub-agent 2's LOW-MEDIUM-confidence, unverifiable
"Comprehensive Analysis and Feasibility Study" news claim — **the council record does not
corroborate a major service-delivery review being underway** (the closest is the routine June
2026 "Annual Departmental Review"), which somewhat undercuts sub-agent 2's claim without fully
refuting it (sub-agent 1's search terms may not have caught the exact report sub-agent 2's dead
news link referred to). Net: Sun Parlor Home is NOT currently showing a "new/ending/changed"
signal a family needs to act on, via either channel.
