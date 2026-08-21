# Ottawa — housing silo — findings (subagent)

All read 2026-08-21. Ottawa is a single-tier City acting as its own CMSM (O.Reg 367/11
Sch. 2 item 24) — see Phase A. Housing Services sits inside Community and Social Services.

---

### The Social Housing Registry of Ottawa (Centralized Wait List / RGI intake)
- **What it is:** The single centralized waiting list for rent-geared-to-income (RGI) social
  housing across the whole city — the front door a family must go through before they can
  receive RGI housing, the Portable Housing Benefit, or a supportive-housing unit offered by
  a Registry-member provider.
- **Who runs it:** **NOT the City directly and NOT Ottawa Community Housing Corporation** —
  it is run by **The Social Housing Registry of Ottawa ("The Registry")**, an independent
  non-profit "operating per the Ontario Housing Services Act, 2011," whose board is drawn from
  the "constellation of community housing organizations in Ottawa." Quoted from its own site:
  "While The Registry supports applicants, it does not operate or offer affordable housing
  itself." The City's Housing Services Branch funds/administers the overall program (per
  ottawa.ca: "The City's Housing Services Branch administers and funds social housing in
  Ottawa") but the intake/waitlist function itself is delegated to this arm's-length body —
  this is the specific "who runs it" trap the brief flagged for Ottawa.
- **Which municipality:** Ottawa (city-wide; the Registry's member list covers all 51
  independent non-profit housing organizations operating social housing across the city).
- **Catchment:** City of Ottawa, in the Registry's own words: "our role within the
  constellation of community housing organizations is to maintain a centralized list of people
  awaiting subsidized housing in Ottawa."
- **Disability hook:** TWO distinct, separately-documented mechanisms — do not collapse them:
  1. **Local Priority Access Status (LPAS) – Life-Threatening Medical**, a queue-jump priority:
     "if you or someone in your household has a terminal illness or life-threatening medical
     condition that is made worse by your current housing situation. A licensed physician will
     need to complete a special form to outline how the life-threatening aspect of your
     condition would be improved if you change housing." (Priority holders select from 30% of
     available RGI units in year 1, 50% after.)
  2. **Accessible/Modified Unit form** — a unit-*matching* mechanism, separate from priority
     status: "If any member of your household has specific housing needs, please make sure
     these are clearly indicated on your application. To support your request, an
     Accessible/Modified Unit form may be completed by a qualified health professional."
- **Ages:** Household application; no stated age floor/ceiling on the applicant beyond normal
  tenancy law. In scope for our 0–65 population as the family's housing intake channel.
- **Cost / value:** Free to apply. RGI rent thereafter capped at 30% of household income
  (AFNI, Notice of Assessment line 23600). Asset limits (new since 2023-07-01): $50,000
  single-person household / $75,000 for 2+ people. Household Income Limits (HIL) by bedroom
  count: 1-bed $50,000, 2-bed $60,000, 3-bed $72,000, 4+-bed $92,500.
- **How to apply:** Fill out "Application for Rent-Geared-to-Income Housing in Ottawa" via The
  Registry; mail or drop off to Suite 110, 240 Catherine Street, Ottawa ON K2P 2G8 (open Mon,
  Wed, Thu, Fri 8:30am–4:30pm; Tue 1–4:30pm; arrive before 4pm). **Not accepted by fax or
  email.** ~10,000 households on the list; wait times "up to five (5) years or more."
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing` — parent, LOADED-OK (browser + r.jina.ai)
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/rent-geared-income-assistance` — LOADED-OK (r.jina.ai, full eligibility/apply/contact text)
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/facts-glance` — LOADED-OK (browser)
  - `https://housingregistry.ca/` — LOADED-OK (curl direct, 45KB)
  - `https://housingregistry.ca/the-process/` — LOADED-OK (r.jina.ai, priorities + Accessible/Modified Unit form detail)
- **Contact:** The Social Housing Registry of Ottawa, 613-526-2088 (status of application), Suite 110, 240 Catherine St, Ottawa ON K2P 2G8. Page it came from: rent-geared-income-assistance page + housingregistry.ca.
- **Currency evidence:** The 2023-07-01 Asset Limit/HIL rule change is dated and specific; the
  Accessible/Modified Unit form PDF is dated 2025-07 in its own filename
  (`Modified-Accessible-Questionnaire-EN-07-2025.pdf`); the Life-Threatening Medical form PDF
  is dated 2025-06 in its filename.
- **Confidence:** HIGH — first-party City + Registry sources, eligibility prose read (not
  titles), both disability mechanisms independently documented with dated forms.
- **Modality + provenance:** Direct URL probing from Phase A's known ottawa.ca structure
  (`family-and-social-services/housing-and-homelessness`), then WebSearch to find
  housingregistry.ca and confirm the delegated-body structure.
- **Already carried?** `grep -i "ottawa community housing\|centralized waiting list\|social housing registry" data/programs.csv data/local_resources.csv` — no hits. Genuinely new (other areas carry their own RGI-class rows: Hamilton's Access to Housing, Peel's Housing Subsidy, Toronto's Access to Housing, Halton's HATCH, York's Subsidized Housing, Simcoe's Subsidized Housing — none is Ottawa).

---

### Canada-Ontario Housing Benefit — Ottawa local administration (COHB)
- **What it is:** A portable monthly rental subsidy for the private market, distinct from RGI
  (subsidy follows the household, not the unit). Administered locally as part of Ottawa's Rent
  Supplement Program.
- **Who runs it:** City of Ottawa, Housing & Homelessness Services (part of Community and
  Social Services). Per a dated council report: "the Director, Housing & Homelessness Services
  continue[s] to administer the Canada-Ontario Housing Benefit Program in accordance with the
  provincial guidelines" (staff report ACS2024-CSS-GEN-014, to Community Services Committee
  22 Oct 2024 / Council 30 Oct 2024). Program design is provincial (COHB established 2019
  under the National Housing Strategy); Ottawa is the local delivery agent.
- **Which municipality:** Ottawa (city-wide).
- **Catchment:** Ottawa allocation administered locally; benefit itself is portable "anywhere
  in Ontario" once approved, per ottawa.ca's own comparison table.
- **Disability hook:** Quoted verbatim from ottawa.ca's Rent Supplement Program page: priority
  groups include **"Seniors Aged 60+ and People with Disabilities."** The council report
  (2024-2025 cycle) restates this as a sub-bullet under the broader "Households Experiencing
  or At-Risk of Homelessness" heading for 2025-26 onward:
  "Households Experiencing or At-Risk of Homelessness, including: Seniors Aged 60+ and People
  with Disabilities; Indigenous Persons; Young Adults; Newcomers." ⚠ **Ambiguity I could not
  settle:** the source phrasing joins "Seniors Aged 60+" and "People with Disabilities" with
  "and" inside one bullet in some renderings, which could be read either as one combined
  60+-disabled category or two independent qualifying groups (age 60+ OR has a disability, any
  age). I did not find a sentence that resolves this explicitly either way — flagging for the
  verifier rather than asserting a reading. If the disjunctive reading holds, this covers our
  0–65 population directly; if conjunctive, it does not.
- **Ages:** Not independently age-gated beyond the ambiguity above; the report separately lists
  "Young Adults" as its own priority group (age band undefined in what I read).
- **Cost / value:** Monthly benefit = the gap between (30% of household AFNI ÷ 12) and (80% of
  Ottawa's average market rent). Program-wide figures from the dated council report: City of
  Ottawa allocated **$11.8M total since the 2020-21 launch**; **$2.2M for 2024-25**, estimated
  to assist **~247 households** at an **average monthly subsidy of $954**. An additional $1.8M
  was allocated 2023-24 specifically for asylum claimants.
- **How to apply:** No separate application — a household must already be on The Social
  Housing Registry of Ottawa's Centralized Wait List; COHB is **"by invitation only"** to
  households in the priority groups, oldest application dates considered first, "limited funds
  – first-received-first-served." Applicant is removed from the RGI wait list once approved.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/rent-supplement-program` — parent, redirects to `.../rent-supplement-program-tenants`, LOADED-OK (browser, full comparison table read)
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/portable-housing-benefit` — child (same program under a different label — City's own site names the benefit both ways), LOADED-OK (browser)
  - `https://pub-ottawa.escribemeetings.com/filestream.ashx?DocumentId=208197` — council staff report PDF, LOADED-OK (curl, extracted with pypdf, bilingual, 11 pages)
- **Contact:** Kale Brown, Acting Director, Housing & Homelessness Services, 613-580-2424 ext. 33014, kale.brown@ottawa.ca (from the council report's contact line — a named staff contact, not a public intake line, so treat as escalation/verification contact rather than an applicant-facing number; applicant-facing contact is the Registry at 613-526-2088, since that's the only door in).
- **Currency evidence:** The council report is dated, sequential (2020, 2022, 2023, 2024
  amendments each cited with their own date), and gives the most recent allocation year
  (2024-25) with dollar figures — as strong as currency evidence gets for a funding program.
- **Confidence:** HIGH on existence/administration/priority-groups/funding figures; MEDIUM on
  the exact disability-eligibility boundary (the ambiguity noted above).
- **Modality + provenance:** WebSearch found the ottawa.ca Rent Supplement Program page and
  the eScribe council report directly; both corroborate each other.
- **Already carried?** `grep -i "COHB\|Canada-Ontario Housing Benefit" data/programs.csv` —
  hits for Toronto (`prog_toronto_cohb`), Peel (`prog_peel_cohb`), Hamilton
  (`prog_hamilton_cohb`) only. No Ottawa row — COHB is delivered per-CMSM as the brief states,
  so this is a genuinely new row, same program class as the three already carried.

---

### Essential Health and Social Supports (EHSS) — City of Ottawa's rent-arrears / eviction-prevention + health-items fund
- **What it is:** Ottawa's single fund covering both rent-arrears/eviction-prevention AND
  health/disability-adjacent items — **this is Ottawa's structural equivalent of the
  Toronto Housing Stabilization Fund / Rent Bank split, but Ottawa runs ONE program instead of
  two**, and that one program explicitly serves OW/ODSP recipients alongside other low-income
  applicants (unlike a generic fund that would exclude them).
- **Who runs it:** City of Ottawa, Employment and Social Services (Community and Social
  Services).
- **Which municipality:** Ottawa (city-wide; call 3-1-1).
- **Catchment:** City of Ottawa residents.
- **Disability hook — the load-bearing quote:** "EHSS may help to pay for things like: …
  **Assistive Devices Program (ADP) 25% consumer contribution** … **Bathroom aids** … Surgical
  and diabetic supplies …" — this is a genuine disability hook (the ADP co-pay item is
  disability-specific by definition), not an inferred one. And critically: **"If you are
  receiving Ontario Works or ODSP, talk to your case worker. A case worker must first approve
  your application."** — ODSP recipients are explicitly IN, not excluded, which is exactly the
  brief's ships/doesn't-ship test for this class of program.
- **Ages:** Not age-gated in what I read (household/family-size based).
- **Cost / value:** Covers (non-exhaustive, as published): urgent dental care and dentures, eye
  exams and glasses, fuel/gas/hydro arrears/deposits/reconnection fees, **rent arrears and
  deposits**, ADP 25% consumer contribution, bathroom aids, surgical and diabetic supplies,
  cremations and burials, extreme-heat-related supports. Financial eligibility: assets under
  $5,000 (single applicant, 0 dependants) rising to $8,500 (7 dependants), or $7,500/$11,000
  with a spouse; income capped at LICO thresholds — 1 person $25,909/yr ($2,159.08/mo) up to
  7+ persons $67,944/yr ($5,662/mo). (LICO figures use the "2022 threshold," per the page's own
  text — worth re-checking at Phase B for drift.)
  Note the source is explicit that these thresholds are the program's own, separate from OW/ODSP entitlement rules.
- **How to apply:** Call 3-1-1 (language, then select 4 for Community and Social Services).
  Both spouses/partners must attend the intake appointment. OW/ODSP recipients apply through
  their case worker, who must approve first; others use the eligibility estimator then apply
  directly. City will not pay for an item/service already purchased (explicit banner warning).
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/essential-health-and-social-supports-ehss` — LOADED-OK (browser, full eligibility/contact text through all wizard tabs)
  - `https://ottawa.ca/en/family-and-social-services/employment-and-financial-assistance/help-people-not-receiving-financial-assistance` — old/guessed URL, **redirected** to `apply-financial-assistance?page=1014104` (site relaunch URL drift, consistent with Phase A's warning) — not treated as a 404/dead link, just superseded
- **Contact:** 3-1-1, Mon–Fri 8:30am–4pm; D/deaf, hard of hearing and people with speech
  disabilities: Bell Relay 7-1-1 or Canada Video Relay Service. Page it came from: the EHSS
  page's own Contact tab.
- **Currency evidence:** Live intake wizard with current dollar thresholds; the "will not pay
  for already-purchased items" banner is a live operational notice, not boilerplate.
- **Confidence:** HIGH.
- **Modality + provenance:** WebSearch ("Ottawa rent bank emergency fund arrears eviction
  prevention Ontario city funded") surfaced the correct program name and a working URL after a
  guessed URL redirected.
- **Already carried?** `grep -i "rent bank\|housing stabilization" data/programs.csv` — hits
  for Toronto (HSF + Rent Bank, split by assistance status), York (Housing Stability Program),
  Simcoe (Housing Retention Program) — no Ottawa row, and Ottawa's actual structure (one
  combined fund, not a split) is itself a finding worth flagging to the verifier as a
  cross-area structural difference.

---

### Residential Services Homes (domiciliary hostels) — City-funded supportive housing subsidy
- **What it is:** City-funded board-and-lodging subsidy for long-term supportive housing in
  private or non-profit "domiciliary hostel" residences for adults who need some supervision
  to live independently.
- **Who runs it:** City of Ottawa (Community Supports) sets standards and provides the
  subsidy; homes themselves are privately or non-profit operated per City-set "Residential
  Service Homes Standards."
- **Which municipality:** Ottawa (city-wide).
- **Catchment:** "Be a resident of the City of Ottawa" is an explicit admission-assessment
  criterion.
- **Disability hook — quoted verbatim:** "Residents are typically living with a psychiatric,
  developmental or physical illness and/or disability." Full admission-assessment eligibility
  quoted: "Be a person living with psychiatric, developmental, physical illness and/or
  disability or frailty." This is squarely our population's disability categories
  (developmental, physical, psychiatric), distinct from a generic seniors' home.
- **Ages:** "Be 18 years of age, or older" — floor at 18, no stated ceiling (in scope for our
  18–65 sub-population; the brief's 0–65 window covers this program from 18 up).
- **Cost / value:** Residents who qualify for the subsidy "contribute their monthly income to
  board and lodging costs less $149 for personal needs" — i.e., income above a $149/month
  personal-needs exemption goes to the residence. Persons on OW or ODSP are **"deemed
  financially eligible for the subsidy"** automatically (another explicit ODSP-inclusion
  signal). Others qualify if assets < $40,000 and net monthly income < $2,101.07 (subject to
  change).
- **How to apply:** Read the Instruction Guide first (linked, not separately loaded); admission
  and financial assessment process; applicant must be willing to share a room with one or more
  adults (most accommodation is shared).
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/residential-services-homes` — LOADED-OK (browser, all 7 wizard tabs read: Before you begin / Eligibility / What you need / Cost / Apply / What's next / Contact)
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/supportive-housing-program` — related, thinner City page on "Supportive Housing" generally, LOADED-OK (browser) — this page is generic/descriptive only ("Supportive housing is a community-based, person-centred model…") and routes applicants to The Social Housing Registry of Ottawa rather than running its own intake; carried as corroboration, not a separate row, since it has no independent eligibility/application process of its own.
- **Contact:** 613-580-2424 ext. 26586; CommunitySupports@ottawa.ca. Page it came from: the
  Residential Services Homes page's own Contact tab.
- **Currency evidence:** Live dollar figures ($149 personal-needs allowance, $40,000 asset
  ceiling, $2,101.07 monthly income ceiling marked "subject to change") on a live intake
  wizard.
- **Confidence:** HIGH.
- **Modality + provenance:** WebSearch ("City of Ottawa supportive housing developmental
  disabilities mental health funded program Ontario") surfaced this URL directly; confirmed by
  browsing every tab of the intake wizard.
- **Already carried?** `grep -i "supportive housing" data/programs.csv data/local_resources.csv`
  — hits are charity-run programs in other areas (AbleLiving, Good Shepherd Hamilton, CMHA
  Baldwin Hamilton, etc.) — no Ottawa row, and none of those charities operate Ottawa's
  domiciliary-hostel subsidy (which is a distinct City program, not a charity program).

**Lower-confidence adjacent lead, not written up as a full candidate — flagged for the
verifier:** **Red Maple Supportive Residence / Justice Transition Home (JTH)**, operated by
the **John Howard Society of Ottawa**, is a transitional (not permanent) supportive-housing
program for adults with developmental disabilities and complex needs (dual diagnosis,
concurrent disorders, behavioural challenges) being released from provincial institutions or
correctional facilities. Quoted from the operator's own page: "The JTH bridges a gap in
service by providing immediate housing, support and service to eligible individuals being
released from correctional facilities without any other accommodation options and in need of
intensive supports." I could **not** establish whether this is City-funded/administered (the
brief's bar for this section) versus funded through a separate provincial/justice-system
transfer-payment agreement to John Howard Society — the operator's page names no funder.
Contact: Shayan Shafique, Residential Coordinator, 613-421-7770 ext. 600; Tina
Matchett-Bianco, Director of Reintegrative Housing, 613-789-7418. URL:
`https://johnhoward.on.ca/ottawa/services/residences/` — LOADED-OK (r.jina.ai). Do not ship
without settling the funding-source question.

**Explicitly checked and excluded as OUT OF SCOPE for this section:** **Ottawa Salus
Corporation** supportive housing (shared living, apartments, partner housing for adults with
"severe and persistent mental illness") — read from `salusottawa.org/supportive-housing/` —
operates under the Residential Tenancy Act with no stated City funding/administration link on
its own site; this reads as Ministry-of-Health/Ontario-Health-funded mental-health-system
housing, not a City program, so it fails the brief's City-funded-or-administered bar for this
section. Not chased further — flagging the distinction rather than recommending it as a
candidate.

---

### Ontario Renovates program — Homeowner stream (City of Ottawa)
- **What it is:** A home-repair/accessibility-modification forgivable-loan-and-grant program,
  the exact "Ontario Renovates-class" program the brief asked about. **Ottawa HAS one** —
  this resolves the coverage-grid cell.
- **Who runs it:** City of Ottawa — **Housing Solutions, Real Estate and Investments
  Services** (a specific City branch name, useful for routing/contact purposes), delivering
  provincial COCHI/OPHI funding locally, exactly the mechanism described in the brief.
- **Which municipality:** Ottawa (city-wide).
- **Catchment:** "You own a home in the City of Ottawa as your sole and principal residence."
- **Disability hook — quoted verbatim:** "The Ontario Renovates homeowner program provides
  financial assistance to low-income seniors and to persons with disabilities for essential
  repairs and accessibility modifications to support independent living." Eligibility is
  **not** age-gated alone — quoted list: "You are 65 years of age or older / **You have a
  disability** / **You live with a senior or a person with a disability**" are three
  independent qualifying routes (any one suffices, alongside the income/asset/home-value
  tests) — so a family with a disabled member under 65 qualifies on the disability route
  without needing to hit 65.
- **Ages:** No age floor for the disability-route applicant; 65+ is one alternate qualifying
  route, not the only one.
- **Cost / value:** Up to $20,000 total: a 10-year forgivable loan of $15,000 for essential
  repairs and/or accessibility modifications, PLUS a $5,000 grant for accessibility
  modifications only. Eligible accessibility modifications named: ramps, handrails, chair and
  bath lifts, height-adjusted countertops. Home value ceiling: $670,908 (MPAC-assessed).
  Household income ceiling by family size: 1 person $40,000, 2 $53,400, 3 $65,400, 4 $78,400,
  5 $88,400, 6 $99,350, 7+ $109,000. **Funding is first-come-first-served and explicitly
  time-limited: "available … until March 31, 2027."**
- **How to apply:** Verified project quotes required before loan/grant approval; work done
  before approval is not eligible; applicant must own and live in the home for the full 10-year
  forgiveness period.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/ontario-renovates-program` — parent, LOADED-OK (r.jina.ai, full text with sub-nav)
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/ontario-renovates-program/homeowner` — child, LOADED-OK (browser, all 6 wizard tabs: Before you begin / What you need / Eligibility / Apply / What's next / Contact)
  - Two sibling streams exist but are not family-facing (not chased to full depth — out of the
    "family applies directly" scope): "Private rental units"
    (`ontario-renovates-program?page=3013181`, landlord-facing) and "Not-for-profit rental
    units" (`ontario-renovates-program?page=3013211`, provider-facing).
- **Contact:** 613-580-2424 ext. 12300 (Mon–Fri 8:30am–4:30pm), TTY 613-580-2401,
  ontariorenovates@ottawa.ca. Page it came from: the Homeowner page's own Contact tab.
- **Currency evidence:** The explicit funding sunset date (March 31, 2027) and the specific
  MPAC home-value ceiling ($670,908) are both live, dated operational parameters, not
  boilerplate.
- **Confidence:** HIGH.
- **Modality + provenance:** Found directly from the Housing and Homelessness landing page's
  own navigation list (`ottawa.ca/en/family-and-social-services/housing-and-homelessness`) —
  no search needed, listed right alongside Subsidized Housing.
- **Already carried?** `grep -i "ontario renovates\|home accessibility\|accessibility
  renovation" data/programs.csv` — hits for Hamilton (`prog_hamilton_ontario_renovates_pwd`),
  Peel (`prog_peel_renovates`), York (`prog_york_home_repair_program`), Simcoe
  (`prog_simcoe_ontario_renovates`) — no Ottawa row. Genuinely new, same class.

---

## Summary of the five target questions

1. **RGI/social housing registry:** The Social Housing Registry of Ottawa — independent
   non-profit, not the City, not OCH. Two distinct disability mechanisms (medical priority +
   accessible/modified unit form). SETTLED.
2. **COHB local administration:** Confirmed, City-administered, dated funding figures, priority
   group includes disability — with one genuine ambiguity flagged (60+ AND/OR disability
   reading). SETTLED with one open question for the verifier.
3. **Rent-bank/housing-stability fund:** EHSS — one combined fund (not Toronto's two-fund
   split), explicitly ODSP-inclusive, genuine ADP-co-pay disability hook. SHIPS. SETTLED.
4. **Supportive housing streams:** Residential Services Homes is the clean City-funded find
   (explicit psychiatric/developmental/physical disability eligibility, 18+). Red Maple/JTH is
   a promising but funding-source-unconfirmed lead. Ottawa Salus explicitly excluded
   (Ministry-funded, not City). SETTLED for the City-funded bar; one lead flagged, not shipped.
5. **Home-accessibility renovation grant:** Ontario Renovates homeowner stream — Ottawa HAS
   one, disability route independent of the 65+ route, time-bounded funding. SETTLED — this is
   a "yes" answer to the coverage-grid cell, not an absence.
