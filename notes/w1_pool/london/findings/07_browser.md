# London / Middlesex — 07_browser findings
Modality: `07_browser` (real browser, Opus). **Only browser finder in this area.**
Status: IN PROGRESS — written early per brief rule, re-saved as work proceeds.

## KEY METHOD RESULT (closes a deferred item)
**`london.ca` 403 is USER-AGENT GATED, CONFIRMED — and it is now fully open to us.**
Loaded `https://london.ca` in a real browser: HTTP 200, title `Home | City of London`, full body.
The whole of london.ca is therefore reachable. Better still, **same-origin `fetch()` executed from
inside the london.ca page clears the Akamai edge WAF on every path** (the WAF filters on client
fingerprint, not path), so the site is enumerable at near-zero cost.
- Platform: **Drupal** (`Simple XML Sitemap` module).
- `/sitemap.xml` = a sitemap INDEX with 2 pages -> **3,568 URLs enumerated** (brief predicted ~3,570 ✅).
- `/robots.txt` 200, 2,515 bytes.
- `/wp-json/` **403** (Akamai "Access Denied", 375 bytes) — expected, it is not WordPress.
- `/media/1/download` **404 carrying 198,514 bytes of Drupal chrome** — a live instance of the
  brief's "true 404 with 34–157 KB of chrome" trap. A byte-floor check would have passed it.

---

## Candidates

### Ontario Renovates — Home Repair & Accessibility Funding (City of London)
- **What it is:** A forgivable loan of up to $25,000 for home repairs and/or accessibility modifications for low-to-moderate-income homeowners who are seniors 60+ **or persons with disabilities**; if approved for accessibility modifications **the first $5,000 is an outright grant**.
- **Who runs it:** City of London (Housing Services) — the Service Manager; federal/provincially funded. Tier: municipal / provincially-funded-locally-delivered.
- **Which municipality/municipalities:** City of London **AND all of Middlesex County** — this single row covers both halves of the service area.
- **Catchment (source's words):** "The property must be the sole and principal residence located **within London or Middlesex County**."
- **Disability hook (quoted):** "provide financial assistance to low-to-moderate income seniors aged 60 or older **and individuals with disabilities** to increase accessibility and/or complete essential repairs in their home." Eligibility criteria: "Seniors aged 60 or older **and/or persons with disabilities**." Eligible accessibility modifications: "Ramps, Fire alarms, Chair and bath lifts, Handrails, Grab bars, Raised toilets, Levered handles, Accessible shower stalls, Personal emergency response systems, Height adjustable countertops." Note: "Additional documentation, such as a **medical form**, may be requested for accessibility modification eligibility assessment."
- **Ages:** No lower age bound on the disability stream (the 60+ bound applies to the SENIORS stream only — a disabled homeowner of any adult age qualifies). In scope 0–65.
- **Cost / value:** "A one-time 10-year forgivable loan up to $25,000 for home repairs and/or accessibility modifications. If approved for accessibility modifications, the first $5,000 is a one-time grant."
- **⚠ READ FOR EXCLUSIONS (per brief test 4).** Verbatim ineligible list includes: work started or completed before approval; construction without permits; cosmetic renovations; landscaping/maintenance/solar; central air conditioning; **"Accessibility modifications to commercial or non-residential properties"**; **"Supportive care, nursing care or therapeutic equipment"**; **"Projects receiving funding from the Ministry of Health, Ministry of Community and Social Services, or other capital support programs"** (⚠ this is a real interaction — an ADP- or MCCSS-funded item is EXCLUDED here); "Community or Social Housing as defined under the Housing Services Act 2011"; previous Ontario Renovates recipients; prior Affordable Housing Program / Off-Reserve Aboriginal Housing (Trust) recipients.
- **Other hard gates:** "Annual gross household income at or below $95,000 (based on previous year Notice of Assessment line 15000)"; "Total household liquid assets at or below $30,000 (including TFSA's, GIC's, bonds, mutual funds, savings accounts)"; "**Property tax assessment value at or below $320,000** (not fair market value/resale value)"; mortgage and property taxes up to date; insurance in place for the full value.
- **How to apply:** 2026 Application Package (a "2026 Homeowner Application" document is linked on the page). Requires 3 estimates, photos, 2025 CRA Notice of Assessment, property tax assessment, photo ID for all homeowners, liquid-asset list for household members 18+. "Applications are processed on a first-come, first-served basis until funds are depleted."
- **URLs:** parent `https://london.ca/living-london/building-renovating/home-repair-accessibility-funding` — **LOADED-OK (200, full body read in-browser)**. Child: "2026 Homeowner Application" document link on the same page (Drupal media node) — to pin.
- **Contact:** `housingprograms@london.ca`, **519-661-2489 x 7831** — both taken from the page above.
- **Currency evidence:** the page's own live banner "**Ontario Renovates Now accepting applications for 2026!**", and it asks for a **2025** CRA Notice of Assessment. Corroborated by a second, independent london.ca page in the sitemap: `/newsroom/applications-now-open-2026-ontario-renovates-home-repair-accessibility-funding`.
- **Confidence:** HIGH — six tests all met, dated, first-party, disability hook explicit, exclusions read.
- **Modality + provenance:** `07_browser`. Found by enumerating london.ca's Drupal sitemap (3,568 URLs) from inside the page, keyword-filtering, then in-page `fetch()` of the page body.
- **Already carried?** `grep -i 'renovates' data/local_resources.csv data/programs.csv` → **5 rows, NONE of them London/Middlesex**: `prog_hamilton_ontario_renovates_pwd`, `prog_peel_renovates`, `prog_york_home_repair_program`, `prog_simcoe_ontario_renovates`, and a mention in `loc_county_simcoe_social`. **NEW — and note it is a DIFFERENT Service Manager, not a catchment extension of a carried row.**

### Financial Assistance for Program Activity Fees — City of London recreation (Council Policy CPOL.-140(b)-200)
- **What it is:** A council-policy fee-assistance system that pays up to $300 per person per 12 months toward City of London recreation and sport registration fees, memberships, pass plans and admissions — and explicitly toward **assistive devices and related supports**.
- **Who runs it:** City of London — Service Area Lead: **Director, Recreation and Sport**. Tier: municipal.
- **Which municipality:** City of London.
- **Catchment (source's words):** "London residents who consider themselves or their families unable to pay the full registration fee can apply for financial assistance (self-declaration)."
- **Disability hook (quoted):** the applicability clause — "This policy provides financial assistance with the cost of registration fees, identified program materials, supplies and equipment costs, **assistive devices and related supports**." Plus clause 4.11, which begins "Applicants currently receiving Ontario Works (OW) or **Ontario Disability Support Program (ODSP)** benefits are …" (⏳ TAIL TRUNCATED IN MY FIRST READ — being resolved; this is almost certainly an auto-qualification and is the strongest hook on the row).
- **Ages:** not age-gated in the policy text.
- **Cost / value:** "Financial assistance is limited to a maximum value of **$300 per individual per 12 month period** (from date of approval)." Amount is scaled by "a policy fee schedule based on Statistics Canada's Low-Income Cut Offs (LICO)".
- **How to apply:** "Requests to determine eligibility for financial assistance can be made in person, by telephone, mail or email. In person requests can be made at **any Recreation Customer Service counter** during regular business hours." Documents: ID for each eligible family member, proof of family income, proof of residency. Note the privacy line: "No supporting documentation is copied or retained, and application documents are maintained securely for 1 year after which point they are destroyed."
- **⭐ APPEAL RIGHT (rare and answer-changing):** "4.10 All applicants are to be advised at the time of the request that **an appeal process exists** and of the terms of the process (see Appeal Process)." ⏳ Appeal terms being extracted.
- **URLs:** `https://london.ca/council-policies/financial-assistance-program-activity-fees` — **LOADED-OK (200, in-browser)**. Applies to programs booked through "PlayYourWay Online".
- **Currency evidence:** dated legislative history on the page — "Enacted September 19, 2017 (By-law No. CPOL.-140-392); Amended June 26, 2018 (CPOL.-291-282); Amended August 10, 2021 (CPOL.-140(a)-250); Amended By-law CPOL.-140(b)-200. **Last Review Date: July 25, 2023**."
- **Confidence:** HIGH on existence/terms; MEDIUM pending the 4.11 tail + appeal terms.
- **Modality + provenance:** `07_browser`, via the london.ca Drupal sitemap enumeration.
- **Already carried?** `grep` → no London recreation fee-assistance row. **NEW.**

### Income Related Transit Pass Program (City of London)
- **What it is:** A subsidised monthly London Transit bus pass at a flat $72/month for low-income London residents 18+.
- **Who runs it:** City of London — Social Services / **Discretionary Benefits**. Tier: municipal.
- **Which municipality:** City of London (London Transit Commission service area).
- **Catchment (source's words):** must "Be a resident of London".
- **Disability hook:** ⚠ MEDIUM AND HONEST — the eligibility prose is **income-only** ("Have a current income below the 'Low Income Cut Off After Tax'"). The disability door is indirect: accepted income verification is listed as "**Statement of Assistance**" (the OW/ODSP document), and the program is administered by the same **Discretionary Benefits** desk at 519-661-5910 that serves ODSP/OW recipients. ⏳ Whether ODSP receipt auto-qualifies is NOT stated on this page and is unresolved.
- **Ages:** "Be 18 years of age of older. Seniors with low-income will be eligible to purchase a subsidized transit pass through this program." (18+ — in scope to 65.)
- **Cost / value:** "If you are eligible for the program, your monthly bus pass will be **$72 per month**."
- **How to apply:** online (encouraged, with a login to review an existing application); or printable application mailed/delivered to Social Services drop boxes. "If you would like an application mailed to you or need assistance filling out your application, please call **519-661-5910**."
- **Contact + addresses (all from the page):** Discretionary Benefits **519-661-5910**. Drop boxes: Citi Plaza, 355 Wellington St Suite 248, 2nd Floor South Wing, N6A 3N7 · Social Services London East, 1835 Dundas St Unit 1, tel 519-661-4520 · Social Services Northland Mall, 1275 Highbury Ave N (at Huron St), N5Y 1A8, tel 519-661-4520 · Social Services Westmount Shopping Centre, 785 Wonderland Rd S, N6K 1M6, tel 519-661-4520 · South London Community Centre, 1119 Jalna Blvd, N6E 3B3.
- **Purchase locations + hours (from the page):** City Hall, 300 Dufferin Ave, Mon–Fri 8:30–4:30 · Citi Plaza, Mon–Fri 8:30–4:30 · Canada Games Aquatic Centre, 1045 Wonderland Rd N, Mon–Fri 8–8, Sat/Sun 12–5 · East Lions Community Centre, 1731 Churchill Ave, daily 8–8 · South London Community Centre, 1119 Jalna Blvd, Mon–Fri 8:30–4:30 · North London Optimist Community Centre, 1345 Cheapside St, daily 8–9.
- **Currency evidence:** live application portal with login; a companion live application node at `london.ca/application/transit-subsidy`.
- **Confidence:** HIGH on the program; **MEDIUM on in-scope status** pending the ODSP-auto-qualification question.
- **Modality + provenance:** `07_browser`, london.ca sitemap enumeration.
- **Already carried?** `grep -i 'income related transit'` → 0 hits. **NEW.**

## Also surfaced from the sitemap, pending read
- `/living-london/community-services/homeless-prevention-housing/directory-affordable-supportive` — a City directory of **affordable + supportive** housing.
- `/living-london/community-services/homeless-prevention-housing/community-housing` + `/community-housing/frequently-asked` — where "special needs housing" eligibility should sit.
- `/living-london/community-services/homeless-prevention-housing/coordinated-access` and `/coordinated-informed-response`.
- `/living-london/community-services/homeless-prevention-housing/canada-ontario-housing-benefit-cohb`.
- `/stoptolerhating/experienced-hate/resources-londoners-disabilities` — the ONLY url in 3,568 containing "disab".
- `/living-london/parking/accessible-veterans-parking`; `/accessibility`; `/council-policies/accessibility-policy`.
- `/living-london/community-services/city-london-community-grants-program` (+ 3 child nodes).
- `/living-london/community-services/child-care-early-learning-programs/child-care-fee-subsidy-program`.
- `/living-london/community-services/ontario-works` + `/ontario-works-application-support-drop`.

---
---

# ══ FINISHER ADDENDUM (Opus, 2026-08-21) — three of this file's own ⏳ items CLOSED ══

## ⚠⚠ FIRST, A CORRECTION TO THE METHOD CLAIM — BOTH SIDES QUOTED
**This file says:** *"`london.ca` 403 is USER-AGENT GATED, CONFIRMED… The whole of london.ca is
therefore reachable"* via *"a real browser"* and same-origin `fetch()`, and my task brief hardened
that into *"**so london.ca is effectively browser-only**."*
**What I measured:** a **plain `curl` with a desktop browser User-Agent string clears it outright.**
`curl -sS --compressed -A '<Chrome UA>' -L https://london.ca/council-policies/financial-assistance-program-activity-fees`
→ **HTTP 200, 37,558 bytes, 20,921 characters of real policy text.**
**Both halves stand and the emphasis was wrong:** the gate is real and it *is* on the client
fingerprint — but it is satisfied by a **UA header**, not by a browser engine. **london.ca is NOT
browser-only; it is UA-gated**, which is a far cheaper problem, and the distinction matters for
every remaining area whose municipal host 403s a shell.

## ⭐⭐ ITEM 1 CLOSED — clause 4.11 is an **ODSP AUTO-QUALIFICATION**, and it is the strongest hook on that row
This file recorded 4.11 as *"⏳ TAIL TRUNCATED IN MY FIRST READ… almost certainly an
auto-qualification and is the strongest hook on the row."* **It is.** Verbatim and complete:

> **"4.11 Applicants currently receiving Ontario Works (OW) or Ontario Disability Support Program
> (ODSP) benefits are automatically eligible for financial assistance."**

That converts *Financial Assistance for Program Activity Fees* from an income-tested municipal
subsidy into an **income-based programme with an explicit ODSP auto-qualification** — precisely
the category the finder brief puts IN scope. **An ODSP family in London does not have to prove
income for City recreation fee assistance; receipt of ODSP is the proof.**

## ⭐ ITEM 2 CLOSED — the appeal process, in full, including the sentence that limits it
This file recorded *"⏳ Appeal terms being extracted."* Verbatim, 4.18–4.19:

> "**4.18** At the time of application, each customer will be notified of the ability to appeal…
> Customers requesting a reconsideration of their eligibility **or their rate of financial
> assistance** are required to submit a **letter or email to the Supervisor, Recreation Customer
> Service**, indicating the following: a) Full name, address, telephone number, **date of initial
> application** for financial assistance; b) **Reason for request for reconsideration (e.g.,
> extraordinary expenses)**; and c) All supporting documents (**e.g. receipts, medical notes**, etc.)."
> "**4.19** Requests will be forwarded to the Supervisor, Recreation Customer Service, **within 5
> days of receipt** of the appeal. All requests for reconsideration will be examined by the
> Supervisor, Customer Service (or designate) **in consultation with the customer**. **Appeal
> decisions will be considered final.**"

⚠ **"Appeal decisions will be considered final" is the half that must ship with the good news.**
There is one internal reconsideration and no external recourse — unlike the Housing Division's
reviewable-decision route that `05_news.md` recovered, which does have a further step.
⚠ Also newly captured from the same read, and worth carrying: **4.14** — *"The fund can be accessed
prior to the start of each session on a **'first-come, first-served basis' until it is exhausted**.
Once the fund is exhausted, applicants may have to **wait until the following budget year and
reapply** when funding permits."* **Currency: "Last modified: Tuesday, April 09, 2024."**

## ⭐ ITEM 3 — the one URL in 3,568 containing "disab", READ
`https://london.ca/stoptolerhating/experienced-hate/resources-londoners-disabilities` —
**LOADED-OK (200, 37,626 b). Last modified: Wednesday, June 11, 2025.**
- ⭐ **A CITY-PUBLISHED, DATED AREA STATISTIC worth carrying verbatim:** *"According to the 2017
  Canadian Census, **102,650 residents of London identified as having a disability, which
  represents approximately one in four people (26.8%) over the age of 15** in the city."*
  ⚠ **The City's own citation is wrong on its face** — there is no "2017 Canadian Census"; this is
  almost certainly the **2017 Canadian Survey on Disability**. **Quote the number, correct the
  source, and do not repeat "2017 Canadian Census."**
- **It is a curated referral list, not a programme**, and the bodies it names are: Canadian
  Disability Resources Society (Resource Directory) · **Community Living, London** · **Southwest
  Healthline** (specifically *"respite care services for children with disabilities in the London
  and Middlesex regions"*) · **211 Ontario** · **ARCH Disability Law Centre** (its students'-rights
  advocacy toolkit) · Rick Hansen Foundation · **ATN** (*"employment opportunities… pre-employment
  training workshops… as well as **temporary paid employment opportunities**"* in London) ·
  **Hutton House Association for Adults with Disabilities** · **AboutFace** (*"children, youth, and
  adults with **facial differences**… peer support… **micro-retreats**… training workshops"*) ·
  **Independent Living, London & Area.**
- ⭐ **AboutFace is genuinely new to this entire sweep** — a condition-specific charity in no other
  file here, and it is an **axis-5 (condition associations)** entry. ⚠ **National, not local** — the
  City names it as a resource; I did **not** do the own-site leg or establish a London catchment.
  **Lead, not a candidate.**
- ⚠ **The City itself routes to `211 Ontario`.** Recorded because it is a fact about the City's page,
  not an instruction: ⛔ **we do not enumerate that host** (owner decision), and this is a concrete
  instance of what the ban costs — the municipality's own disability resource page treats it as the
  transportation index.
- ⚠ **This page is NOT a benefits page.** It sits under an anti-hate campaign, which is why it is
  the only "disab" URL in 3,568 and why a family would never find it. Its value to us is the
  statistic and the ATN/AboutFace names, not the routing.

## ⚠ EMPTY PROBE, recorded per the brief
`https://london.ca/living-london/transportation/transit-subsidy-program` → **404 carrying 198,711
bytes of Drupal chrome** (*"Oops! We can't find any results"*, with a misleading
*"Last modified: Tuesday, October 06, 2020"* stamped on the 404 template itself). ⚠⚠ **The 404
template carries its own Last-modified date** — a scraper reading dates off london.ca would record
2020-10-06 for every dead URL. The live path is the one already in this file,
`/living-london/community-services/...`, reached from the sitemap.
⏳ **STILL OPEN:** whether **ODSP receipt auto-qualifies for the Income Related Transit Pass**. The
recreation policy (4.11) does auto-qualify, and both are administered by the same Discretionary
Benefits desk at **519-661-5910** — but **the two are different instruments and I will not
generalise one policy's clause onto the other.** Named gap.

---
---

# ⭐⭐⭐ THE AREA'S SINGLE HIGHEST-VALUE OPEN ITEM IS CLOSED — WHAT RUNS AT TVCC STRATHROY, 114 ALBERT ST
*(Sub-agent A, Opus, declared. Full evidence and every probe in `07_browser_sub_tvcc2.md`.
Summarised here because this is the modality file that owned the question.)*

Three independent agents had failed on this: unpublished on TVCC's live site, absent from its
sitemap (**zero of 1,632 `<loc>`s contain "strathroy"**), absent from its own site search, and
absent from the healthline index. **The predecessor died holding the right lead — the document
layer — and executing it worked.**

## THE ANSWER

| Service | Runs at 114 Albert St? | Evidence | Confidence |
|---|---|---|---|
| **tykeTALK — Preschool Speech & Language** | ⭐ **YES** | Two independent first-party sources, below | **HIGH** |
| **Early Years Occupational Therapy + Physiotherapy** | ⭐ **YES as a Strathroy service line** | TVCC's **June 2026 org chart** | **HIGH** that it is a Strathroy line; **MEDIUM** that it is at this building |
| **School Therapy Services (OT/PT into schools)** | ⚠ **In Strathroy, but NOT at 114 Albert St** | Accreditation Canada surveyed **"Strathroy School"** as a location in its own right | HIGH |
| **Autism & Behavioural Services — incl. every OAP stream** | ⛔ **NO** | The recovered ABS locations page enumerates **9 sites and Strathroy is not one** | HIGH |

### ⭐ tykeTALK — confirmed twice, and the second source is a full service record
**(a) A live first-party TVCC flyer**, `/sites/default/files/COMMUNICATION MILESTONES (Flyer) tT version.pdf`,
p2, verbatim: *"TVCC coordinates tykeTALK services in Elgin, Oxford, and Middlesex counties.
**Locations include TVCC London, St. Thomas and Strathroy**, Western University, and Woodstock
Hospital."* ⚠ Note it also **corroborates the three-way delivery split** `04_provlocal_sub_children.md`
flagged as unsettled.
**(b) ⭐⭐ A DELETED healthline record, recovered from Wayback** — *"tykeTALK (Thames Valley
Preschool Speech and Language Program) > **TVCC Strathroy Satellite Site**, TVCC, **114 Albert St,
Strathroy, ON N7G 1V5, 519-245-0999**"*, and it carries everything the six-test bar wants:
- *"For new referrals: **519-663-0273** · Toll-Free: **1-877-818-8255** · Fax: 519-245-9737"*
- *"**Administration: Mon-Fri 8am-5pm * TykeTalk sessions by appointment**"*
- Eligibility: *"**Children from birth to school entry**"*
- Fees: *"**Free** * services are covered by the Ministry of Children, Community and Social Services"*
- **Area Served: "Middlesex County"** · Accessibility: *"Wheelchair Accessible"*
- ⭐ Languages: *"English ; French"* — *"**French speech-language pathologist** * French resources
  through the office and website * French link on website called '**petitsPARLEURS**' *
  Interpretation available upon request"* ⚠⚠ **A French-language SLP at the Strathroy site is an
  AXIS-2 find that the francophone sweep could never have reached** — and note it sits **outside**
  the FLSA designated area (which is the City of London only, per O. Reg. 272/25). **Availability
  without designation, which is exactly the distinction axis 2 insisted on.**
- Services: *"**Early childhood speech, language and feeding/swallowing assessment and therapy
  services**"* — ⭐ **feeding/swallowing is not obvious from the programme name.**
⚠⚠ **TWO CAUTIONS THE SUB-AGENT RECORDED RATHER THAN SMOOTHING, AND THEY MUST SHIP:** (1) **the
record is DELETED from the live index** (`Display/172662` now 404s on both `familyinfo.ca` and
`southwesthealthline.ca`) — **it is evidence of what ran, not proof of what runs today**; (2) its
*"Last Updated: Feb 2, 2024"* stamp is a **content-review date, not a per-field date** — an older
capture of the same record still showed the **old** address. **The address is independently
confirmed current by TVCC's own live `/maps-and-directions`.**

### ⭐ Early Years OT + PT — from the most current dated artifact found anywhere in this sweep
`/sites/default/files/TVCC Organizational Chart - June 2026.pdf` — **dated June 2026**. Under
**Karen Faragher, Early Childhood Services Manager**, verbatim: *"…Blind Low Vision · Paediatric
Acquired Brain Injury Community Outreach · **Early Years - Occupational therapy and Physiotherapy
— Middlesex, Elgin, Strathroy, Huron, Perth, Grey and Bruce Counties** · Pool - Clinical."*
⚠ **Strathroy is named as a distinct unit alongside counties** — so it is a service line, but the
chart names service areas, not buildings.

### ⛔ THE NEGATIVE, AND IT IS AS USEFUL AS THE POSITIVES
`/resource/abs-locations` — **a live Drupal 403 (unpublished node), recovered from Wayback
`20250906032657id_`.** TVCC's **Autism & Behavioural Services** locations page, complete: Chatham-Kent ·
London-North · London-South · Owen Sound · Sarnia · St. Thomas · Stratford (×2, incl. Falstaff
Family Centre) · Windsor. **Nine sites. Strathroy is not among them.**
Corroborated by the June-2026 org chart, whose four Autism Managers are scoped by **county**
("Elgin, London, Middlesex Counties" ×2, "Huron, Perth, Grey, Bruce", "Lambton, Chatham-Kent,
Windsor-Essex") with no Strathroy site.
**➡ A Strathroy-Caradoc family needing ABS — including every OAP stream — travels to London
(either site) or St. Thomas.** ⚠ **That is a real answer, and it is the opposite of what a family
would assume from "TVCC has a Strathroy site."** Named contact from the same recovered page:
**Shellee Hamilton, Autism Family Liaison, abs@tvcc.on.ca, 1-866-590-8822 Ext 53746.**

## ⭐ CURRENCY — settled from an AUDITED first-party document, which is the six-test bar's weakest leg
`/sites/default/files/Accountability/Annual-Report 2024-25.pdf`, p4 and p10: *"TVCC also **enhanced
its regional presence by relocating to a new office in Strathroy**"* / *"TVCC **relocated to its new
regional office space in Strathroy**, strengthening its ability to support the community."*
**TVCC's own annual report calls 114 Albert St a "regional office," in FY2024-25.**
Supporting scale, same accountability set: **4,681 referrals in 2024-25, "Referrals by County …
Middlesex 49%"**, and *"Visits by Location: School or Daycare 26% · 779 Base Line Rd 23% ·
**Regional 21%** · Home 5% · Community 4% · Virtual 20%"* — ⭐ **the Regional (satellite) share
jumped from 8% to 21% in the year the new Strathroy office opened.**
TVCC is **"Accredited with Exemplary Standing"**, *"All sites and services"* included.

## ⭐ THE ADDRESS CHAIN IS NOW COMPLETE — and the START was missing until now
From the **Accreditation Canada Qmentum Executive Summary** (on-site survey **May 7–11, 2023**),
Appendix A "Locations surveyed": *"…**5 Strathroy - 82 Frank Street** · **6 Strathroy School**."*
**Full chain: 82 Frank Street (to Feb 2024) → 51 Front Street East, inside the Middlesex-London
Health Unit office in The Sydenham Shops (temporary, from 2024-02-26) → 114 Albert Street
(permanent, 2024-25).** The predecessor had the middle and the end; this supplies the start.
⚠ **Phrasing that survives its date:** *"TVCC's Strathroy regional office is at 114 Albert St. It
moved there in 2024-25 from 82 Frank Street, by way of a temporary space in the Middlesex-London
Health Unit office at 51 Front Street East from 2024-02-26."* **A row shipped last year would have
sent a family to a building TVCC was not in, and nothing on TVCC's site now records any of it.**
⚠ Also: *"Strathroy School"* was surveyed as a location in its own right — **School Therapy
Services (Randy McGivern, TVDSB/LDCSB) is delivered in Strathroy schools**, which is a different
delivery mode from the office and must not be merged into it.
⚠ Historic footprint, from an archived 2015 fact sheet: *"Regional offices in Kincardine, Stratford,
Windsor, Sarnia, **Strathroy**, Owen Sound, St. Thomas and Woodstock"* — **Strathroy has been a TVCC
regional office since at least 2015** (the predecessor's Wayback note said "since 2005").

## ⚠ WHAT REMAINS UNSETTLED, STATED PLAINLY
The **full clinic schedule** for 114 Albert St is still unpublished anywhere. **TVCC names Strathroy
as a site and gives it a phone number and publishes no per-site service list** — now confirmed
across **four** independent surfaces (its sitemap, its own site search, the healthline family, and
its careers postings, of which all seven current openings state *"The designated office for this
position is/will be **London**"*). **The closing move is a call to 519-245-0999.** Not made.
