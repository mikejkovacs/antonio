# Ottawa — pass 3, named-gap closure (NEW candidates only)

**Model: Opus (claude-opus-5).** 2026-08-21. Written early, re-saved as work proceeds.

Pass 1 (396 register rows) + pass 2 (~124) read first. Everything below was checked against
`ottawa_pool.csv`, every `findings/*.md`, `00_phase_a.md`, and `data/local_resources.csv` +
`data/programs.csv` before being written down.

**Headline, stated plainly because it is the convergence evidence this area needs:
the named gaps I closed myself produced FEW new candidates. Their value this pass is mostly
METHOD and one CORRECTION, not volume.** Details in `14_pass3_named_gaps_hunt.md`.

## Bottom line

**15 NEW candidates across the whole agent tree — 5 mine, 10 from sub-agent A, 0 from sub-agent B.**
Plus **2 corrections** and **3 register dispositions that should change**.

**Say the thin part plainly, because it is the convergence evidence this area needs.** Of the six
named gaps, the two biggest index gaps — the 211 disability taxonomy (gap 1) and `cneo-nceo.ca`
(gap 2) — between them produced **four** candidates out of **2,309 index records pulled and
geo-filtered**. Sub-agent B's entire EarlyON sweep produced **zero**: every disability hook it hit
was already carried (Makonsag = O261, CISS = O046, CHEO playgroups = O283, First Words = O139). A
never-swept, *disability-named* node (211north 155, Vulnerable Persons Registries) yielded exactly
one Ottawa record and **we already hold it**. **The Ottawa index layer is converged.**

**Where pass 3 actually paid was NOT the indexes.** It was (a) the seven hosts that had **blocked**
pass 2 — all seven cracked, and two register absences (O250, O251) turn out to rest on a page
nobody had read; and (b) two branches of `ottawa.ca` that **no service-directory modality reaches**
— `living-ottawa/rental-housing/` and `living-ottawa/laws-licences-and-permits/laws/laws-z/`.
**The lesson for pass 4: the remaining Ottawa gaps are behind CLIENTS and in NON-SERVICE BRANCHES,
not in directories.**

### Gap-by-gap
| # | gap | verdict |
|---|---|---|
| 1 | `211ontario.ca`'s 12 disability taxonomy nodes | **CLOSED** — all 12 enumerated (ids 16–26, 311), plus an 11-node French tree; records left unswept behind Turnstile, deliberately |
| 2 | `cneo-nceo.ca` — third index or skin? | **CLOSED — it is a SKIN**, but the skins publish **different subsets**; hunt §2.3 |
| 3 | `find-earlyon-centre` | **CLOSED** (sub-agent B) — and the live path is not the one in the brief |
| 4 | the half-done nav crawl | **ADVANCED, NOT CLOSED — and it cannot be closed this way.** Queue went 276 → 63 → **1,235**; verdict and replacement method in hunt §4.4 |
| 5 | six blocked EarlyON operators + `raredisorders.ca` | **CLOSED — 7 of 7** (sub-agent A) |
| 6 | `eSanteMentale.ca` | **CLOSED as UNSWEPT-NOT-EMPTY.** CAPTCHA **plus** a `robots.txt` `Disallow` for ClaudeBot; both honoured, no bypass attempted. Needs a human |

### The three best finds
1. **The O060 upgrade — Ottawa's accessible-taxi mandate, read for the first time.** A LEAD carrying
   *"none stated — not read by finder"* against every field turns out to be an enforceable rights
   set: **priority dispatch at the metered fare** for anyone registered with Para Transpo, a duty to
   come to the accessible entrance and wait three minutes, mandatory mobility-aid securement, a
   scent ban, guaranteed return-trip booking, and **a 24-hour reporting duty to the Chief License
   Inspector when a driver refuses**. Zero hits in `data/`.
2. **Two register ABSENCES built on a page nobody had loaded** (sub-agent A). O250 (Somerset West
   CHC) and O251 (Centretown CHC) are recorded `absence` at **confidence high**; both are Wix and
   both publish their catalogues in a dynamic collection visible **only in the sitemap** — **64 and
   48 programmes**, all 112 read.
3. **Ontario's own EarlyON feature service, `lastEditDate` TODAY** (sub-agent B) — 95 Ottawa sites,
   25 operators, addresses, phones and hours; the only list in play that postdates the May 2026 EOI.
   It should replace the undated uOttawa ArcGIS layer as the site-level source of record.

### Dispositions that should change
- **O226** — Huntington Society, marked OUT-OF-SCOPE for *"no independently confirmed local Ottawa"*
  delivery. There **is** an Ottawa & Area Chapter, on the Society's own site, with a named volunteer
  president and a local phone. **Re-open.** (§B)
- **O250 / O251** — downgrade both from `absence` / confidence **high**. (§E)
- **O060** — upgrade from LEAD to a candidate row. (§A, "UPGRADE of register O060")

---

## A. NEW candidates from the 211 taxonomy enumeration (gaps 1 + 2)

### QuickStart — Early Intervention for Autism
- **What it is:** A charity that PAYS for private autism diagnostic assessments for babies aged
  12–24 months, to get them past the public wait-list and into early intervention sooner.
- **Who runs it:** QuickStart Autism, a registered Canadian charity (charity #**81455 1669 RR0001**),
  founded and run by **Suzanne Jacobson**. Tier: charity, Ottawa-based, no government funding.
- **Which municipality:** Ottawa.
- **Catchment:** 211 record Service Area(s): *"Ottawa"*; Location: *"Ottawa"*. Own site:
  *"QuickStart Autism is a registered Canadian Charity … located in Ottawa, Ontario"*.
- **Disability hook (eligibility prose, quoted):** *"Parents/caregivers of children aged 12-24 months
  who have concerns about their child's communication and/or social delays."*
- **Ages:** children **12–24 months** (the assessment funding). Care receiver age 0–65 ✅.
- **Cost / value:** **"Fees: None"** to the family — the charity funds the assessment.
  *"full assessment consists of 3 appointments, taking, on average, 3 months to complete"*.
- **How to apply:** *"Fill in the online request form"* at quickstartautism.ca.
- **URLs:** `https://cneo-nceo.ca/record/94639806/` — **LOADED-OK** (200, 9,896 b, header-curl).
  `https://quickstartautism.ca/` — **LOADED-OK** (200, 23,584 b, 885 chars of real article text
  read, not a nav-only render).
- **Contact:** **613-407-3747**; c/o Suzanne Jacobson, 23 Evanshen Cres, Ottawa, ON K2K 2Z6;
  hours Mon–Fri 9–5. Source: the 211 record above.
- **Currency evidence:** the 211 record's own **"Last Verified On July 15, 2026"** (five weeks old),
  plus a live own site carrying the current charity number.
- **Confidence:** **HIGH.** Two independent surfaces, a dated verification, live own site,
  eligibility prose that states the disability hook explicitly.
- **Modality + provenance:** `cneo-nceo.ca` taxonomy node **34 (Services for People with
  Developmental Disabilities)**, both `sa=in` and `sa=area`, via the `dataportal` AJAX recipe in
  the hunt record. Not reachable by keyword search on "autism" alone.
- **Already carried?** **No.** `grep -i quickstart data/` = 0. ⚠ **Do not merge with register
  O067.** O067 is *"Emerging Minds — Behaviour Support, Assessment Services, Quickstart Early
  Intervention"*, a clinical practice with a service line of that name. **This is a different
  body**: a charity at its own domain with its own charity number, its own founder and its own
  phone, whose product is *funding*, not therapy. Both sides quoted so the verifier can rule.

### AIDS Committee of Ottawa (ACO / CSO)
- **What it is:** HIV/AIDS support, prevention and outreach agency running one-to-one support,
  support and social groups, a **food bank**, complementary therapies, immigration support,
  advocacy, and a low-barrier Sexual Health/PrEP clinic.
- **Who runs it:** The AIDS Committee of Ottawa, a charity, serving since 1985. Tier: charity.
- **Which municipality:** Ottawa (19 Main St, Old Ottawa East).
- **Catchment:** own site: *"those living with, affected by, impacted by and at risk of HIV/AIDS
  **in Ottawa**"*. 211 record Location: Ottawa.
- **Disability hook (quoted):** the 211 eligibility field is *"No restrictions"* — **the hook is the
  service definition, not the eligibility line**: *"Support services for people living with HIV …
  complementary therapies, food bank, one-to-one support, support and social groups."* HIV is an
  ODSP-qualifying condition and this is the local disability-relevant support agency for it.
  ⚠ Flagged for the verifier as a **borderline** in-population call rather than asserted.
- **Ages:** not published as an age-gated service.
- **Cost / value:** **"Fees: None"**.
- **How to apply:** *"Call for more information * Appointment is strongly encouraged"*.
- **URLs:** `https://cneo-nceo.ca/record/68968946/` — **LOADED-OK** (200, 11,890 b).
  `https://aco-cso.ca/` — **LOADED-OK** (200, 80,552 b, real article prose read).
  `https://aco-cso.ca/support/` — **LOADED-OK** (200, 15,099 b), the own-site leg on the actual
  service, quoted: *"**Advocacy** — We can provide assistance of an advocate to communicate on your
  behalf and/or to support you"*; *"**Practical Assistance** — printing / faxing / photocopying ·
  internet access · telephone access · **bus tickets** (subject to availability)"*;
  *"**One-to-one Support** … Support staff can provide **referrals to other medical professionals
  and available social supports** … **Intake assessments** … **Counselling for newly diagnosed
  individuals**"*; plus monthly **foot care**, Reiki and haircuts in The Living Room, with a named
  booking contact (**Kirk, 613-238-5014 ext 242**). **This is the operational layer, and it reads
  as a disability-support agency rather than a health-promotion charity** — which is what moves the
  in-scope call from "inferred from the condition" toward "stated in the service".
- **Contact:** **613-238-5014**, toll-free **1-800-461-2182**, fax 613-238-3425;
  19 Main St, Ottawa, ON K1S 1A9; named staff contact **Cory Wong, Manager of Support Services**,
  613-238-5014 ext 227. Languages Arabic, English, French, Mandarin. Accessibility, verbatim:
  *"Partially Accessible: Parking - Not Accessible; Entrance - ramp access but no push button"*.
- **Currency evidence:** 211 record **"Last Verified On May 25, 2026"**; own site carries a 2025
  Annual Report and a World AIDS Day 2025 item.
- **Confidence:** **MEDIUM-HIGH** on existence/contact/catchment; **MEDIUM** on in-scope, because
  the disability hook is inferred from the condition rather than stated as a disability criterion.
- **Modality + provenance:** `cneo-nceo.ca` nodes **37 (Disability Associations)** and **40
  (Physical Disabilities)**, `sa=in` and `sa=area`.
- **Already carried?** **No** — 0 hits in `data/local_resources.csv`, `data/programs.csv`, the
  register, and every pass-1/pass-2 findings file.

### Family Alliance Ontario — serving Ottawa from outside it
- **What it is:** A province-wide, family-led alliance for people with disabilities and their
  families: mutual-support networks, public awareness of family disability issues, education,
  coalition work and research.
- **Who runs it:** Family Alliance Ontario, hosted at **Durham Family Network**, Oshawa. Tier:
  charity / provincial family network. **Based outside Ottawa; catchment includes Ottawa — in scope
  per the brief, and flagged as such explicitly.**
- **Catchment (source's words):** Service Area(s) list, verbatim: *"Frontenac County, Hastings
  County, Lanark County, Leeds and Grenville United Counties, Lennox and Addington County,
  **Ontario**, **Ottawa**, Prescott and Russell United Counties, Prince Edward County, Renfrew
  County, Stormont, Dundas and Glengarry United Counties."*
- **Disability hook (quoted):** *"Individuals with a disability, their families, their friends,
  their allies."*
- **Ages:** not age-gated.
- **Cost / value:** *"Fees: Membership"*.
- **How to apply:** *"Membership brochures and form available on the website."*
- **URLs:** `https://cneo-nceo.ca/record/68968635/` — **LOADED-OK** (200, 9,556 b).
  ⚠ `https://family-alliance.com/` — **HTTP 500**, body is *"WordPress › Error — There has been a
  critical error on this website."* (1,173 b).
- **Contact:** **905-723-8111**; Durham Family Network, 20-850 King St W, Oshawa, ON L1J 8N5.
- **Currency evidence — MIXED, and this is the point:** the 211 record says **"Last Verified On
  September 23, 2025"**, but the org's own site is **down today**. Wayback CDX shows healthy 200s
  at 2025-12-04, 2025-12-06, 2026-03-09 and **2026-05-15**, then nothing — **the site broke between
  May and August 2026.** Per the brief, a domain probe does not settle liveness: this is recorded
  as a **broken web presence, NOT a dissolution**, and needs a registry/phone check.
- **Confidence:** **MEDIUM** — existence and catchment are strong; **current operation is
  unresolved** and says so.
- **Modality + provenance:** `cneo-nceo.ca` node **37 (Disability Associations)**, `sa=area` ONLY.
  ⚠ **It is invisible to `sa=in`** — this record exists only on the areas-served leg, which no
  previous pass ran. It is the clearest single justification for that leg.
- **Already carried?** **No** — 0 hits anywhere in `data/`, the register, or any findings file.

### Ottawa-Carleton Headstart Association for Preschools (OCHAP) — an 8-site operator with an explicit developmental-identification stream
- **What it is:** A licensed preschool Head Start operator running **eight Ottawa sites**, whose
  published service list includes early identification of developmental needs and in-house
  speech-and-language assessment.
- **Who runs it:** Ottawa-Carleton Headstart Association for Preschools (OCHAP), a non-profit.
  Tier: charity / non-profit, municipally subsidised.
- **Which municipality:** Ottawa — all eight addresses in-city: 755 Somerset St W · 429 Parkdale
  Ave · 250 Anna Ave · 1550 Caldwell Ave · 2330 Don Reid Dr Suite 102 · 2244 Russell Rd ·
  2860 Ahearn Ave · 1065 Ramsey Cres.
- **Catchment:** Ottawa (each record is a city site; Location field "Ottawa").
- **Disability hook (quoted, and it is in the SERVICE list, not the title):** *"Services for
  Children: **early identification for children with developmental needs**; **visits and
  assessments through OCHAP's Speech and Language Pathologist**; … **First Words program**"*.
  ⚠ This is the brief's 37% case exactly — **the record carries no disability keyword in its name
  or its classification** (it is filed under `Family services – School Readiness Programs`), and is
  unreachable by any disability-term search. It was found only by driving the taxonomy.
- **Ages:** *"Children from 18 months to 4 years old."*
- **Cost / value:** *"Each licensed Headstart program has full or partial subsidies for families
  who qualify * Parents may apply for a subsidy through the City of Ottawa Childcare Registry and
  Waitlist * For help applying for a subsidy call the program."*
- **How to apply:** *"Parents may make self-referrals or children may be referred by social service
  agencies."* Documents: immunization record + proof of subsidies if applicable.
- **URLs (own site now loaded — this block was upgraded after first writing):**
  `https://cneo-nceo.ca/record/70076793/` — **LOADED-OK** (200, 11,304 b).
  ⚠ `https://ochap.ca/` and `http://ochap.ca/` — **403** (both redirect to `/web/`).
  **`https://ochap.ca/nanny-goat-hill-nursery/` — LOADED-OK (200, 7,517 b)**;
  **`https://ochap.ca/web/about/member-agencies/` — LOADED-OK (200, 5,739 b)**;
  **`https://ochap.ca/web/headstart-program/special-services-of-headstart-programs/` —
  LOADED-OK (200, 5,677 b)**. *A 403 at the apex with live child pages — do not read the apex 403
  as a dead site.*
- **Contact:** **613-235-7561**, fax 613-288-2436; named manager **Cori Thompson-Smith**;
  755 Somerset St W, Ottawa K1R 6R1.
- **Currency evidence:** **"Last Verified On July 24, 2026"** — four weeks old.
- **First-party confirmation of BOTH the operator set and the disability stream (added after the
  own-site leg):**
  - The **member-agencies page names all eight sites with their own phone/fax**, grouped by
    quadrant: *Ottawa Central* — Nanny Goat Hill Nursery School (755 Somerset St W, 613-235-7561) ·
    Queensway Preschool (429 Parkdale Ave, 613-728-8055); *Ottawa Southeast* — Cornerstone
    Children's Centre (2330 Don Reid Dr Suite 102, 613-731-2440) · Hawthorne Meadows Nursery School
    (2244 Russell Rd, 613-731-1507) · Heatherington Nursery School (2330 Don Reid Dr Suite 102);
    *Ottawa West End* — Annavale Nursery School (250 Anna Ave, 613-798-5689) · Esther By Day Care
    (1550 Caldwell Ave, 613-729-3242) · Foster Farm Child Care Centre (1065 Ramsey Cres,
    613-829-8939) · Pinecrest Queensway Child Care Centre (2860 Ahearn Ave, 613-829-1125).
    **These are the same eight addresses the 211 records carry — two independent surfaces agreeing.**
  - The **"Special Services of Headstart Programs"** page states the disability stream first-party,
    verbatim: *"Headstart programs in Ottawa are partnering with **First Words**, the preschool
    speech and language program of Ottawa and Renfrew County. This collaboration will provide
    families who have been referred to First Words, **the opportunity to access a speech and
    language assessment onsite at the school if there are barriers to accessing this service at a
    First Words location.** … First Words services are offered in both English and French."*
    **That is a named access-barrier remedy, not a generic mention** — and it is the operational
    detail a caregiver actually needs.
- **⚠ The duplicate flag RESOLVES, and here is the resolution.** OCHAP is an **association of eight
  member agencies**, not an operator. Nanny Goat Hill's own OCHAP page gives the contact email as
  **`cthompso@swchc.on.ca`** — i.e. Nanny Goat Hill and Queensway Preschool are **run by Somerset
  West CHC as OCHAP members**, which is exactly what my sub-agent found from the SWCHC side. So
  `_subagent_p3a`'s "SWCHC Headstart Programs" and this OCHAP entry are **the same two sites seen
  from the two ends of one relationship** — and the other six sites belong to other agencies.
  **The verifier should author OCHAP as the association plus the First Words on-site stream, and
  attribute the individual sites to their member agencies.** Caught before a duplicate row existed.
- **Currency evidence (upgraded):** the 211 record's **"Last Verified On July 24, 2026"**, plus the
  OCHAP site's own **"Copyright © 2026"** footer on the special-services page.
- **Confidence:** **HIGH.** Two independent surfaces agreeing on all eight addresses, a dated index
  verification, a live own site, and the disability hook quoted from first-party prose.
- **Modality + provenance:** `cneo-nceo.ca` taxonomy leaf **361 (Family services → School Readiness
  Programs)** at `sa=in&sd=25` — a leaf **outside** the Disabilities category that no prior pass
  swept.
- **Already carried?** **No.** `grep -i 'headstart\|head start' data/` = 0/0. The register's one
  hit is **O261 Makonsag Aboriginal Head Start**, a different (Indigenous) operator.
  ⚠ **Overlap to reconcile, flagged rather than hidden:** my sub-agent `_subagent_p3a_blocked_hosts`
  independently cracked `swchc.on.ca` and filed *"SWCHC Headstart Programs — Nanny Goat Hill
  Nursery School & Queensway Preschool"* at **the same 755 Somerset St W site**. So OCHAP and
  Somerset West CHC both publish the Nanny Goat Hill programme. The verifier must decide which is
  the operating body before authoring a row — **this is precisely the ~18% duplicate-provider
  defect the brief warns about, caught before it was written.**


---

## A2. NEW candidate from the ottawa.ca nav-crawl (gap 4) — the one the sitemap could not reach

### City of Ottawa **Tenant Support Registry** — Rental Housing Property Management By-law 2020-255
- **What it is:** A municipal by-law requirement that **every licensed landlord in Ottawa maintain
  a registry of tenants who ask for support because of a disability** — and the City enforces it.
  A tenant puts their name on it voluntarily and names what they need.
- **Who runs it:** City of Ottawa, By-law and Regulatory Services, under **Rental Housing Property
  Management By-law (2020-255)**. Tier: **municipal**, and it is a *regulatory* entitlement rather
  than a service — which is why every service-directory modality missed it.
- **Which municipality:** Ottawa (single-tier).
- **Catchment (source's words):** tenants in rental housing covered by the by-law, city-wide.
- **Disability hook — quoted, and it is the whole point of the page:** *"Under the Ontario Human
  Rights Code, landlords may be required to provide additional supports for **tenants living with a
  disability**, unless doing so would create undue hardship. The City of Ottawa has also included
  requirements in the Rental Housing Property Management By-law (2020-255) for **landlords to
  maintain a registry for tenants who request support**."*
- **What a tenant can actually ask for (verbatim list):** *"evacuation from the building in case of
  an emergency · preparing their unit for pest treatment · explaining complex rental documents ·
  any other accommodations that may be required under the Ontario Human Rights Code, Accessibility
  for Ontarians with Disabilities Act, 2005 or Residential Tenancies Act, 2006."*
  **The emergency-evacuation line is the load-bearing one** for a family with a member who cannot
  self-evacuate, and no other Ottawa source in this pool carries it.
- **Ages:** not age-gated.
- **Cost / value:** free; it is a by-law right, not a program.
- **How to apply:** *"The tenant support registry is **voluntary** for tenants and you can request
  to have your name added or removed at any time."* Ask the landlord to add you. Enforcement route,
  quoted: *"Information provided for the tenant support registry may be collected by the City of
  Ottawa for the purpose of **investigating and enforcing landlord compliance** with the Rental
  Housing Property Management By-law (2020-255)"* — **so a landlord who refuses is a 3-1-1
  complaint**, which is a materially different answer from "ask nicely".
- **URLs:** parent `https://ottawa.ca/en/living-ottawa/rental-housing/tenants-rights-and-responsibilities`
  — LOADED-OK; child
  `https://ottawa.ca/en/living-ottawa/rental-housing/tenants-rights-and-responsibilities/requesting-support-due-disability`
  — **LOADED-OK via `r.jina.ai`, 497 words of real article prose** (⚠ direct `curl` on this host
  returns the Incapsula blocked-200; see the hunt record's client table).
- **Contact:** **3-1-1** (the page's own stated route), City of Ottawa.
- **Currency evidence:** the by-law number and the live City page are the artefact; the section sits
  inside the current "Tenants - rights and responsibilities" guide with an "Accessible formats"
  sibling. ⚠ **No date is printed on the page** — recorded as a gap rather than glossed.
- **Confidence:** **MEDIUM-HIGH.** First-party municipal page, quoted by-law number, explicit
  disability eligibility prose and a named enforcement route. Held below HIGH only because the page
  carries no date and I have not read by-law 2020-255 itself.
- **Modality + provenance:** the **resumed `ottawa.ca` nav crawl** — this URL is in the
  `living-ottawa/rental-housing` tree, not in `family-and-social-services`, and **no pass-1 or
  pass-2 finder reached it**. It is the concrete payoff for finishing the queue, and the concrete
  argument for *sitemap ∪ nav-crawl*.
- **Already carried?** **No.** `grep -i '2020-255\|Rental Housing Property Management\|tenant support
  registry'` → **0 hits** in `data/local_resources.csv`, `data/programs.csv`, `ottawa_pool.csv` and
  every pass-1/pass-2 findings file.

**Checked from the same tree and NOT new:** the City's **full and partial property tax deferral
programs for low-income people with disabilities** (`…/tax-adjustments-rebates-and-deferrals?page=2237006`,
a query-string node absent from `sitemap.xml`) — already held at 4 register hits and 5 findings
files. A `?page=` node that the sitemap cannot see but the register already covers is itself
useful: it says the sitemap gap has been partly compensated by other modalities.


### UPGRADE of register **O060** — the accessible-taxi mandate, now READ. A bare LEAD becomes a fully-evidenced entitlement set.

**What we carry (O060, verbatim):** *"Taxi, Limousine and Private Transportation Companies
(wheelchair-accessible-taxi mandate) … kind: **lead** … disability_hook: **none stated — not read by
finder**; described only as 'licensing regime, not a disability program on its face' … urls: **not
stated** … route: **not stated** … confidence: **low** … rationale: **Not read this pass**."*

**What the source says.** I read it. **`ottawa.ca/en/living-ottawa/laws-licences-and-permits/laws/laws-z/vehicle-hire-law-no-2016-272`
— LOADED-OK via `r.jina.ai`, 21,201 words of by-law text** (the full consolidated
Vehicle-for-Hire By-law 2016-272, as amended by 2018-162). It is not merely a licensing regime; it
is a **set of enforceable, family-facing rights for a disabled passenger**, and the operational
detail is exactly the layer this project keeps finding missing. Quoted:

- **Priority dispatch and NO SURCHARGE — s.45.** *"No licensed accessible taxicab driver shall fail
  to provide accessible taxicab service **on a priority basis** to any person with a disability who
  requests such service, provided that: 1. the person … **is registered with Para Transpo or with a
  community support agency** and provides proof of such registration; and, 2. **the fare for the
  trip shall be the amount shown on the taxi meter.**"* — a **named eligibility credential** (the
  Para Transpo registration the family may already hold) and a **fare guarantee**.
- **What the driver must actually do — s.41.** *"bring the accessible taxicab as close as lawfully
  possible to the **building's accessible entrance** … notify the person of the arrival including
  **ringing a residence and waiting at least three (3) minutes** … support and carry items …
  carefully fasten the passenger seat belt … **secure the person's mobility aids** … politely
  inquire and address the person's needs … **request and wait for paramedic services** if the person
  develops a need for medical attention during the trip if a friend or family member is not present."*
- **Scent accommodation — s.42.** *"No licensed accessible taxicab driver shall **wear or use
  artificial scents** in the accessible taxicab whether or not the accessible taxicab is in service."*
- **Return trips — s.43.** Must *"pre-arrange or pre-book return trips … when so requested"*, and
  **"failure … shall be deemed as a refusal to provide accessible taxicab service."**
- **Wheelchair fit — s.46.** The vehicle must be *"configured at all times to transport a minimum of
  one standard motorized wheelchair or scooter **without having to reconfigure vehicle equipment or
  remove passenger seats**."*
- **Service animals — s.47(7) and s.49(9).** No driver may *"refuse to provide taxicab service … to
  … a person with a disability **when accompanied by a service animal**"*; the by-law's own passenger
  charter lists the right to *"**Be accompanied by a service animal**"*. s.49 permits refusal only
  where the animal *"is not a service animal"*.
- **Minimum supply — s.72.** Brokers with fleets over 250 taxicabs must keep *"a minimum of **three
  (3) on-demand accessible taxicabs** … in service at all times"* (two, for smaller fleets), and
  **trips run under a service agreement do not count toward that minimum** — i.e. Para Transpo
  contract work cannot be used to satisfy the on-demand floor.
- **THE COMPLAINT ROUTE, which is the part a caregiver can act on — s.74 and s.75.** *"No licensed
  taxicab broker shall fail to notify the **Chief License Inspector, within twenty-four (24) hours**,
  of any incident where there is reasonable cause to believe that a licensed accessible taxicab
  driver **has refused to provide accessible taxicab service**"*; and s.61 deems a plate holder to
  have failed *"when one or more of the … drivers … fails to provide accessible taxicab service on
  **more than one occasion within a six (6) month period**."*

- **Disability hook:** the whole of Part I s.41–47 and s.61/72/74/75 is keyed to *"a person with a
  disability"* and to the defined terms *"accessible taxicab"*, *"request for accessible taxicab
  service"* and *"Accessible Priority List"* (*"the list of eligible persons maintained by the Chief
  License Inspector"*).
- **Ages:** not age-gated.
- **Cost:** metered fare only — the by-law forbids a premium (s.45(2)).
- **How to apply / use:** be registered with **Para Transpo or a community support agency**, carry
  proof, request accessible service from a licensed broker; escalate a refusal to the **Chief
  License Inspector** via **3-1-1**.
- **Currency evidence:** the consolidated by-law page carries its amending by-law inline
  (**"(By-law No. 2018-162)"** against the service-animal definition), and the by-law number/date
  are the artefact. ⚠ No "last consolidated" date is printed — recorded as a gap.
- **Confidence:** **HIGH** on the provisions (primary legal text, quoted); **MEDIUM** on
  currency, because the page prints no consolidation date and the register's own O040/O114/O115
  work shows the Para Transpo taxi contract expired **31 January 2026** with no published successor.
- **Modality + provenance:** the resumed `ottawa.ca` nav crawl —
  `living-ottawa/laws-licences-and-permits/laws/laws-z/…`, a branch **no service-directory modality
  would ever reach**, and one the disability-keyword density flagged (31 hits in 21,201 words).
- **Already carried?** **No.** `grep -i 'accessible taxi\|2016-272\|vehicle.for.hire' data/` → **0
  in both CSVs.** In the register it is **O060 and only as an unread LEAD**; the one findings-file
  mention (`12_pass2_angles.md`) is about the *Para Transpo taxi contractor*, a different question.
  **Recommend O060 be upgraded from LEAD to a candidate row with the sections above.**

**Two more by-law pages from the same branch, flagged not worked:**
`…/laws-z/rental-housing-property-management-law-law-no` (2,907 w — the primary text behind §A2's
Tenant Support Registry, useful as its second witness) and `…/laws-z/animal-care-and-control-law-no-2003-077`
(8,904 w — carries service-animal provisions). Neither is in the pass-1+2 corpus.


---

## B. CORRECTION — register **O226** rules out a Huntington chapter that demonstrably operates in Ottawa

**Both sides, as the rule requires.**

- **What we carry (O226, verbatim from `ottawa_pool.csv`):** *"Huntington Society of Canada …
  catchment: not stated (Waterloo-headquartered national body); disability_hook: **none stated for
  local Ottawa delivery** … proposed_disposition: **OUT-OF-SCOPE** … Named on the Ottawa Disability
  Coalition list but is a Waterloo-headquartered national body with **no independently confirmed
  local Ottawa** [delivery]."*
- **What the sources say, two of them, both loaded today:**
  1. **The Society's own chapters page**, `https://www.huntingtonsociety.ca/chapters-near-you/`
     → 301 → `https://www.huntingtonsociety.ca/chapters/` — **LOADED-OK, 206,185 b**. Under
     Ontario it lists **"Ottawa & Area Chapter — Volunteer · Email · Facebook."**
  2. **211 record `https://cneo-nceo.ca/record/68969182/`** — **LOADED-OK, 10,074 b**. It carries a
     **named local officer and a local phone**: *"Contact **Sharon Haig**, Volunteer President,
     **Ottawa Chapter** … Phone: **613-739-4446**"*, service description *"Activities are provided
     in collaboration with the **Ottawa Volunteer Chapter** of the Society"*, a local Facebook page
     `facebook.com/HSCOttawa/`, Service Area(s) including **Ottawa**, Fees **None**, and
     **"Last Verified On December 30, 2025"**.

**The difference:** the register's claim is that no local Ottawa delivery is *confirmed*. It is
confirmed — by the national body's own site and by a dated index record with a named local
president and a local number. The Waterloo HQ fact is correct; the OUT-OF-SCOPE inference drawn
from it is not. **Recommend O226 be re-opened as an Ottawa chapter candidate** (support groups,
counselling advice, resource materials, education sessions — all family-facing, all free).
`grep -i huntington data/` = 0 in `local_resources.csv`, 1 in `programs.csv` (a condition mention,
not this body).

---

## C. Ruled OUT after reading, recorded so pass 4 does not re-chase them

From the same enumeration, **not** flagged as candidates, each with the reason:

- **Health-condition peer-support groups with no disability eligibility prose** — Lymphoma Support
  Group of Ottawa (68978829) · Breast Cancer Action of Ottawa (68974626) · Prostate Cancer Support
  Ottawa (68975018) · The Ottawa Cancer Foundation (68974802) · Colorectal Cancer Canada (68973538)
  · Crohn's and Colitis Canada (76703093). All are real, Ottawa-present and index-classified under
  "Disability Associations" — but the eligibility prose is a **diagnosis**, not a disability
  criterion, and the brief's test is the eligibility prose, not the classification. **Left for a
  verifier's judgement rather than silently dropped.**
- **Private clinics and retail vendors** (out of scope per the brief): Anatomy Physiotherapy ×4 ·
  Apollo Physical Therapy · Appletree Medical · BioPed Foot Care · Canaven Medical Supplies ·
  House of Kraft Orthopedics · Kent Chiro-Med · Ottawa Physiotherapy and Sport Clinics ·
  Ottawa-Carleton Physiotherapy · Pro Physio · ProResp (Ottawa + Kanata) · ReVive Health Solutions
  · Affinity Health · Houle Healthcare · Cappelli & Associates · Ottawa Institute of CBT ·
  Ottawa Centre for Cognitive Therapy.
- **Outside Ottawa** — pulled in only because `sd=0` widens the radius: Almonte General Hospital ·
  Arnprior-Braeside-McNab Seniors at Home · Carebridge · Carleton Place & District Memorial ·
  Community Living Association Lanark County · Community Living North Grenville · Community Living
  Renfrew County South · ConnectWell Community Health · Developmental Services of Leeds and
  Grenville · Hawkesbury & District General · J.W. MacIntosh CSS · Lanark County Support Services ·
  Lanark (County of) · Orchard View Gardens (Mississippi Mills) · "Human Services Department"
  (= **Cornwall/North Dundas Ontario Works**, mis-titled in the index — worth knowing, since the
  record's title gives no clue it is Cornwall's).
- **Already carried federal/provincial bodies**: CMHC · Natural Resources Canada · MCCSS Eastern
  Ontario Region (4 records) · Ontario Health atHome – Champlain Area (3 office records —
  Labelle St, Moodie Dr, Winchester; the **Winchester** one is outside Ottawa).
- **Node 155 (Missing Persons / Vulnerable Persons Registries), never swept by any prior pass —
  yields exactly ONE Ottawa record and we already hold it**: *Ottawa Police Service — MedicAlert
  Connect Protect* (68973295). The other 20 records in the node are North Bay, Durham, York,
  Toronto, Peel, Halton, Sudbury, West Grey, Waterloo, Brantford, Saugeen Shores and Huron Perth.
  **A never-swept node that came back empty of anything new is convergence evidence, and it is
  recorded as such rather than left unsaid.**
- **The 9 records `211north` holds that `cneo-nceo` does not** (see hunt record §2.3) turned out to
  be **already captured by pass 2's own 211north diff** — Ottawa-Carleton Wheelchair Sports
  Association · Proset Autism Inclusive Tennis · Catch A Smile! FISF · Sledge Hockey of Eastern
  Ontario · Abilities Centre Ottawa · Rideau Canoe Club · YMCA-NCR · Special Olympics Ontario ·
  the City's Shared Care Program. **Pass 2's 211north leg holds up under an independent re-run.**

---

## D. Sub-agent output (gaps 3, 5, 6)
Two sub-agents, both **Opus (claude-opus-5) named explicitly on the spawn**, one level deep:
`_subagent_p3a_blocked_hosts.md` (gap 5 — seven blocked hosts) and
`_subagent_p3b_earlyon_esante.md` (gap 3 — the EarlyON operator list; gap 6 — eSanteMentale,
under an explicit instruction **not** to attempt the CAPTCHA). Their candidates live in their own
files; the roll-up is at the end of the hunt record.

---

## E. Sub-agent roll-up — what they returned, in one place

Both **Opus (claude-opus-5), named explicitly on the spawn**, one level deep, neither permitted to
spawn its own. Full candidate blocks live in their own files; this is the index.

### `_subagent_p3a_blocked_hosts` — GAP 5. **7 of 7 hosts resolved. No real browser needed.**
| host | verdict | the client that worked |
|---|---|---|
| `nrocrc.org` | **CRACKED** | **`r.jina.ai`** — including its `wp-json`. Browser-header curl still 403s (Cloudflare JS interstitial) |
| `swchc.on.ca` | **CRACKED** | **browser-header curl on `www.`** (200 / 211,607 b). The apex is a dead vhost; **`-k` was never the fix** |
| `grandirensemble.ca` | **CRACKED** | browser-header curl **+ a cookie jar (`-c/-b`)** — the >50 loop was a `PHPSESSID` the client wasn't carrying |
| `globalchildcare.org` | **NOT A BLOCK — WRONG DOMAIN** | parked/for-sale on GoDaddy; last real Wayback capture 2021 and of an unrelated charity. **The real operator is `gccs.ca`** |
| Centrepointe | **RESOLVED** | `centrepointechildcareservices.com`, then `wp-json` (6 domain guesses failed first) |
| `centretownchc.org` | **CRACKED** | browser-header curl, then **`/sitemap.xml` → `dynamic-programs_…-sitemap.xml`** for the JS-walled catalogue |
| `raredisorders.ca` affiliate list | **CRACKED** | **`r.jina.ai`** — 1,148 b of extractable text becomes 16,703 b carrying all 66 member links |

**Its headline correction — two register absences built on a page nobody had actually read.**
O250 (Somerset West CHC) and O251 (Centretown CHC) are recorded as `absence` at **confidence
high**. Both are Wix; both publish their programme catalogues in a **dynamic collection that
appears only in the sitemap** — **SWCHC 64 programmes, Centretown 48**. It fetched and read all
112. **Both rows should be downgraded.**

**10 new candidates + 1 corroboration.** Best three: **Complex Respiratory Care Program (SWCHC)** —
*"medically stable clients with tracheostomy or ventilator-assisted individuals and their
families"*, Champlain-wide, OHIP-covered, `Status: Active`; **Ottawa Regional Adult Bleeding
Disorders Program (TOH) + the CHEO MDU Hematology Clinic**, found inside **collapsed modals** on
Bleeding Disorders Canada's page, with named directors and nurse coordinators; **HAE Canada**,
343 Preston St — the **only** Ottawa-headquartered body among all 65 CORD affiliates, established
by probing every affiliate rather than reading the list text.

**Four verified absences**, incl. **A4, which runs the opposite way to the usual pattern:
NROCRC's relaunched site DROPPED EarlyON from its menu while the playgroup still runs on its
calendar** — a live programme behind a dead-looking navigation, the mirror image of the
dead programme behind a live-looking page.

**Method it measured for the wave:** the **nav-only partial render fired on `nrocrc.org` and was
SIZE-INVERTED** — `/children/`, `/youth/`, `/adult/`, `/seniors-services/` were **7.7–8.0 KB**
(nav first, article ~2,600 chars down) while the genuinely content-rich pages were **1.8–2.7 KB**.
A byte-floor check would have kept the empty ones and dropped the full ones. **And the obvious
fallback is a second trap: `wp/v2/pages?_fields=content` returns length 0 for all four**
(block-theme templates), so REST was the wrong instrument and the proxy the right one.
`wp/v2/types`-before-`pages` earned its keep three times — `grandirensemble` hid **42
`nos_emplacements` + 23 `ressources`** behind an `x-wp-total: 44`.

⚠ Unresolved and handed on: whether NROCRC is still a *funded* EarlyON operator; whether the City
funds an inclusion resource consultant into GCCS/Centrepointe sites (**a different grain — its
absences A1/A2 must not be read wider than they are**); `diabetesottawa.ca/foot-care` never loaded.

### `_subagent_p3b_earlyon_esante` — GAPS 3 and 6. **Both closed. ZERO new candidates, stated plainly.**

**GAP 3 — the EarlyON list: ENUMERATED, and the prize was one link further on.**
⚠ **The path named in my own task and in pass 2 is STALE** — the live one is
`/childrens-services/earlyon/find-earlyon-centre`. An agent handed the old URL 404s and may write
a manufactured absence.
The City's page turns out to be an **operator** list — 20 operators × 7 service areas (+5
Indigenous on the sibling page = 25) — with **no addresses, no site names, no programme text and
no date**. For sites it says only "use this map". **Chasing that map link produced the find:** it
goes to the **Province**, not the City and not the uOttawa ArcGIS layer — through `ontario.ca` to
**Ontario Treasury Board Secretariat's own feature service** (`services8.arcgis.com/xAjAvcVLYynnNcQ7/…EDU_EarlyON…/FeatureServer/0`):
**95 Ottawa sites, 25 operators**, with operator, address, postcode, phone + extension, 13 day-slots
of hours, and francophone/Indigenous flags — **`lastEditDate` 2026-08-21, today.** Plain curl,
complete, uncapped, zero search budget. **It is the only EarlyON list in play that postdates the
May 2026 EOI, and it should replace the uOttawa layer as the site-level source of record.**
Against ArcGIS (24 operators / 104 sites): **one operator added — Makonsag — and none dropped, so
the closures were SITE-level, not operator-level.** 22 ArcGIS addresses have no live match;
17 live addresses are absent from ArcGIS. **The two closed centres are NOT settled** — leading
hypothesis (medium confidence) is OCSB's 8100 Jeanne D'Arc Blvd N and 750 Charlemagne Blvd, both
Orléans, both `No Change` in ArcGIS and both gone today, with OCSB dropping 6 sites → 3.

**GAP 6 — eSanteMentale: GENUINELY CLOSED TO US, and it stopped.** Beyond the CAPTCHA, the site's
`robots.txt` (byte-identical on all four hostnames) carries a literal **`User-agent: ClaudeBot` /
`Disallow: /`**. **Two publisher instructions in agreement.** It honoured both — never pointed a
browser at the site, and **deliberately did not probe the sitemap / REST / export / Wayback
routes**, because the `Disallow` resolved the question ahead of them. **UNSWEPT, not empty. Needs
a human.** Taxonomy node ID=81 preserved for whoever gets consent.

**Its three best returns, none of them a new entity:**
1. **Ontario's official EarlyON map publishes a DEAD URL for Inuuqatigiit** — `/ilagiinut-kativvik/`
   → **404**; the live page is `/ilagiinut-kativvik-earlyon-program`. Both sides quoted.
2. **The City's own "Support your child's development" page omits the City's OWN disability
   routes** — six generic destinations linked, and neither CISS nor First Words among them.
3. **O205 / CRCOC upgraded** — corroborated as a currently contracted operator across two live sites.

**And a trap it caught rather than fell into:** its disability-keyword scan of the 95 provincial
records returned **0 hits** — a clean-looking absence. It checked field entropy before writing it:
**only 2 distinct `Description` values across all 95 records, 83 of them boilerplate.** The zero
was a property of the dataset, not of Ottawa. It also caught its own address normaliser scoring a
false 101-of-104 "changed".

**Its de-dup result is the convergence signal:** every disability hook it hit was already carried —
Makonsag = **O261**, CISS = **O046**, CHEO playgroups = **O283**, First Words = **O139**.
