# York — orchestrator browser passes (in-app Browser pane, serial, 2026-08-19)

The orchestrator owns the browser lane. These are pages that fetch-only finders cannot read
(Cloudflare challenges, JS-rendered lists) or that settle a cross-area fact the finders were
told not to re-discover.

---

## B1. respiteservices.com — the closure page, read in a browser. YORK'S HOST IS YSSN.

**URL:** `https://respiteservices.com/` — LOADED-OK (browser). Footer: "Copyright © 2025
respiteservices.com."

The notice, quoted: *"effective April 1, 2025, this site no longer operational. The Geneva
Centre in Toronto, which has hosted the site since its launch, has made the difficult decision
to end their role as owner and host of this site."* … *"Recognizing the importance of this
service to families across the province, alternative solutions are being explored."*

**The host-site table names York:**

| Community | Host Agency | Contact |
|---|---|---|
| **York** | **Your Support Services Network** | Developmental Services Access Department, `DSAccess@yssn.ca` |

Also confirms, for cross-area consistency: Hamilton → Rygiel Supports (matches our corrected
`loc_rygiel_supports` note); Halton → CWSDS; Peel → Child Development Resource Connection Peel
(`infopeel.ca/respite`); Simcoe → Empower Simcoe **and** Catulpa. **Toronto appears nowhere in
the table** — the Toronto dossier §3.2 absence stands.

**Consequence for York:** the `respite_provider` coverage cell is FILLED, not absent. York
families have a live route where Toronto families do not. It is a DEPTH addition to the row we
already carry (`loc_yssn_passport` — Your Support Services Network), not a new organisation.

---

## B2. ⭐ The successor Toronto could not find — RESPITE NOW — is live and YSSN uses it for York

**This is the single most valuable thing in this browser pass.** The Toronto sweep recorded
respiteservices.com's closure with *"alternative solutions are being explored"* and could name
no successor. A successor exists, it is operating, and York is inside it.

### YSSN — Respite for Families
- **URL parent:** `https://yssn.ca/coordination-services/peer-and-caregiver/respite-for-families/` — **LOADED-OK** (browser, 2026-08-19)
- **What it is:** YSSN's respite access service for York Region — a Respite Access Facilitator
  plus a matching app.
- **Disability hook, quoted:** *"YSSN's respite services helps adults and families caring for a
  loved one with developmental disabilities get support in their home or out in their community."*
  Eligibility is gated: *"Connect with DS Access at 905-953-8354 or email DSAccess@yssn.ca to see
  if you are eligible."*
- **The app, quoted:** *"Register with Respite Now, a free app that connects people looking for
  respite with local workers who match their needs. You can choose a worker based on their skills,
  experience, and availability, then pay them directly."* … *"Services are flexible and inclusive."*
- **Cost:** the app is free; **workers are paid directly by the family** — i.e. this is the
  spend-side route for Passport / SSAH dollars, which is exactly why it matters to us.
- **Contacts (from that page):** Respite Access Facilitator — DS Access, **905-953-8354**;
  Respite Access Facilitator — Respite Now, **Natalia Annenkova, 905-898-6455 ext. 2265,
  `NAnnenkova@yssn.ca`**.
- **Currency evidence:** page live and rendering 2026-08-19; site footer "© 2026 YSSN".

### Respite Now (the platform itself)
- **URL:** `https://respite-now.com/` — **LOADED-OK** (browser; the front page is JS-rendered and
  returns an almost-empty `<article>` to a text extractor — a fetch-only agent reading this site
  would report it as blank. Method: `javascript_tool` on `document.body.innerText`.)
- **Who runs it:** **Community Living Trent Highlands**, 223 Aylmer Street North, Peterborough,
  ON K9J 3K3, (705) 743-2411, `info@respite-now.com`. Second contact: Community Living & Respite
  Northumberland, 275 Cottesmore Ave., Cobourg, ON K9A 4E3, (905) 372-4455.
- **What it is, quoted:** *"Respite Now connects caregivers and families with independent support
  workers in their community—making care meaningful, flexible, and reliable."* Mission: *"Respite
  Now supports families to gain access to respite opportunities."*
- **Partner logos on the front page** (several of them former respiteservices.com host agencies,
  which is the evidence that this is the successor and not a parallel product): Community Services
  Belleville and District · Inclusion Northumberland · **Family Respite Services Windsor-Essex** ·
  Community Living and Respite Northumberland · **THRIVE Child Development Centre** · PH Durham ·
  Community Living Prince Edward · **Wesway**.
- **Currency evidence (dated):** a posted caregiver information session, *"Date: May 22 2026,
  Location: 12 Moira St. Belleville"*; iOS and Android app listings linked (`id1473623410`).
- ⚠ **YSSN is not visible in the partner carousel** (it rotates; only 8 logos were captured). The
  York link is established from **YSSN's own page**, which is the stronger source anyway.

**Proposed disposition:** SHIP as depth on the YSSN row + a candidate row for Respite Now as the
respite-matching registry serving York. **And a cross-area note for the Toronto dossier §3.2 and
for W1/W2:** "no successor host as of 2026-08" is now too strong province-wide — the correct
statement is that a successor platform (Respite Now) exists and is in use in several regions,
**and Toronto is still not one of them**. Do not edit the Toronto row from here; flag it.

---

## B3. YSSN — the organisation, re-read (corrections to `loc_yssn_passport` / `loc_yssn_crisis`)

**URL:** `https://yssn.ca/` — LOADED-OK (browser).

- **Address:** 240 Edward Street, Unit 3, Aurora, ON L4G 3S9. **Tel: 905-898-6455 · Toll free:
  1-866-257-9776 · `helloyssn@yssn.ca`.**
- **Crisis:** *"In Crisis? Call 1-855-310 COPE (2673)"* — plus a **Crisis Live Chat** on every page.
- Quoted history: *"In July 2011, YSSN was designated as Developmental Services Ontario for the
  Central East Region. Most recently, in 2023 YSSN became founding partner in Canada's 9-8-8
  Suicide Crisis Helpline."*
- **YSSN is one organisation doing far more than the two rows we carry suggest.** Its own service
  tree (enumerated from the site's link graph, so it is a complete list, not a sample):
  - **Access Services:** Streamlined Access · **DSO CER** · Developmental Services Access
  - **Coordination Services — Mental Health:** Case Management · **Dual Diagnosis Services** ·
    Flexible Support Service · Groups and Workshops · Individualized Supports
  - **Coordination Services — Developmental Services:** Case Management · **Children's Case
    Coordination** · Dual Diagnosis · Facilitation Services · **Foundational Family Services** ·
    Groups and Workshops · **Passport Program**
  - **Peer and Caregiver:** **Family Peer Mentors** · Peer Support · **Respite for Families**
  - **Crisis Services:** 310-COPE · **Crisis Beds** · Mobile Crisis Response Teams · Call
    Diversion Unit · 9-8-8 partnership
- **Named event with a date:** *"DS Resource Days 2026 — Need help understanding the developmental
  services system? Book a free 1-hour session"* (event page `/event/ds-resource-days-2026/2026-08-20/`).
  A free 1:1 navigation session run by the DSO operator is directly product-relevant.

**Disposition:** DEPTH on `loc_yssn_passport` and `loc_yssn_crisis` — several of these streams
(Crisis Beds, Dual Diagnosis, Foundational Family Services, Family Peer Mentors, Children's Case
Coordination, Respite) are separately answerable services we do not currently name. Finder 06 owns
the agency snowball; this is the anchor-org enumeration handed to it.

---

## B4. ⭐ CORRECTION to `loc_loft_community_services` — York does NOT route via The Access Point

**URLs:** `https://loftcs.org/housing/` — **LOADED-OK in the browser** (Cloudflare challenge blocks
curl and r.jina.ai, as our row already notes; `read_page` returns an empty tree on this site, so the
working method is `javascript_tool` on `document.body.innerText`).

**LOFT's own catchment prose, quoted:** *"Our services can be accessed through a referral system,
based on location. If you are in Toronto or **York Region**, apply using the buttons below. The
application form is available online or on paper. Our Simcoe/Muskoka Region services are available
by referral only through our hospital and shelter partners."*

**The two buttons resolve to different bodies** (hrefs read off the DOM):
- `ACCESS TORONTO SERVICES` → **theaccesspoint.ca**
- `ACCESS YORK REGION SERVICES` → **yssn.ca/access-services/**

⚠ **Our row's note currently says "Toronto/York applications route via The Access Point." That is
WRONG for York.** York's route is YSSN Streamlined Access. Two consequences: (1) the catchment
extension to York is confirmed by LOFT's own prose — extend `loc_loft_community_services`, do not
duplicate it; (2) the routing sentence in that row must be split by area or a York family is sent
to a Toronto intake that will not take them.

Also confirmed on the same page: charity registration **13058 6605 RR0001**, footer "© 2026 LOFT
Community Services", and the High Support eligibility we already quote (*"individuals whose serious
mental health issues or other complex challenges prevent them from living independently"*).

---

## B5. ⭐ STREAMLINED ACCESS (YSSN) — York's single access point for mental health, addiction, dual diagnosis AND supportive housing

**Not in the inventory. This is the biggest structural gap the browser pass found.** It is York's
equivalent of Toronto's The Access Point, and every mental-health supportive-housing answer for a
York family runs through it.

- **URL:** `https://yssn.ca/access-services/streamlined-access/` — **LOADED-OK** (browser, 2026-08-19).
  Parent `https://yssn.ca/access-services/` LOADED-OK.
- **What it is:** a single coordinated-access service that assesses eligibility once and refers into
  mental-health, addiction, dual-diagnosis and supportive-housing programs across York.
- **Catchment, quoted:** *"If you are 16 years and older living in **York Region or South Simcoe**
  and need help with your mental health and/or addiction, we can connect you to resources and
  housing supports in your community."* ⚠ **A catchment shape a municipality list cannot express** —
  it spans a second CMSM (South Simcoe), and the FAQ adds: *"If you live outside of the service
  Regions, you may apply for services if you are planning on moving to the area within the next 3
  months. However, you will not receive service until you are living within York Region or South
  Simcoe."*
- **Disability hook — the eligibility prose, and it was inside a COLLAPSED ACCORDION** (invisible to
  `get_page_text` and to every fetch-only agent; recovered by walking the DOM):
  > *"To apply for services and supports through Streamlined Access, you must: Have a serious mental
  > health concern, and/or addiction, and/or **dual diagnosis (mental illness and developmental
  > disability)**; Are 16 years of age or older and live in York Region or South Simcoe.
  > Additionally, if you are applying for any of the housing supports programs you must be: willing
  > to accept some level of support from the housing provider."*

  This clears the project's serious-mental-illness scope test (README §"two scope questions"): the
  gate is *serious* mental health concern, and dual diagnosis is named explicitly. The service page
  also states it will *"Give support for people with developmental disabilities who also have mental
  health and/or addiction concerns."*
- **Ages:** 16+. (ACTT 16+; PACTT 55+ — the PACTT stream is out of our 0–65 frame only at its upper end.)
- **Cost, quoted:** *"There are no fees for our services."*
- **Programs you can be referred into, quoted:** Intensive Case Management · *"Assertive Community
  Treatment Teams (ACTT) and Psychogeriatric Community Treatment Teams (PACTT) — If you have a
  serious mental illness, are experiencing the effects of psychosis, and have a history of
  hospitalizations, ACTT (for people 16 years and older) … can help you with your recovery by
  providing you with psychiatric treatment, rehabilitation, and support"* · Supportive Housing for
  People with Mental Health Needs.
- **The housing itself, quoted:** *"Housing is for individuals with a mental illness and/or
  addictions who need support to live independently. Units are shared accommodation, are found
  throughout York Region, and are staff supported. The intensity of support may vary depending on
  your needs."*
- **Waitlist reality, quoted (operational layer, worth carrying):** *"We are unable to provide exact
  wait times as they are based on programs and their availability. Once you are confirmed eligible
  you will be placed on a wait list for the services you have applied for."*
- **Crisis boundary, quoted:** *"If you need immediate mental health support, please call
  1.855.310.COPE (2673) or your local emergency services… If you are already receiving services
  through Streamlined Access, you may be eligible for short-term support (30-90 days)."*
- **How to apply:** online application form on the page (or by phone).
- **Contact:** **Tel 289-340-0348 · Toll-free 1-844-660-6602 · Fax 905-898-6457 · open Monday to
  Friday 8:30 a.m.–8:30 p.m.** Office: 240 Edward Street, Unit 3, Aurora, ON L4G 3S9.
- **Currency evidence:** page live 2026-08-19; site footer "© 2026 YSSN".
- **Confidence:** HIGH — six tests all met from the responsible body's own site.

### The partner list is itself an agency index — four bodies we do not carry
Quoted: *"Streamlined Access is a partnership made up of YSSN, **Canadian Mental Health Association
(CMHA)—York and South Simcoe**, LOFT Community Services, **Addiction Services Central Ontario**,
**Krasman Centre**, and **Southlake Regional Health Centre (SRHC)**."*

Of those, **CMHA York and South Simcoe · Addiction Services Central Ontario · Krasman Centre** are
not in the York inventory. Krasman Centre in particular is a peer-run consumer/survivor organisation
— a category with zero coverage in York. **Handed to finder 06 (agency snowball) to work up to the
six-test bar; do not assume they ship on this mention alone.**

**Proposed disposition:** SHIP (Streamlined Access as an `intake_routing` row for York) + a
correction to `loc_loft_community_services` + three NEEDS-VERIFICATION agency leads.

---

## B6. ⛔ THE FRANCOPHONE LEAD IS REFUTED — New Leaf is NOT a designated French-language provider

**This is a correction to a correction.** The W0 Part 2 York task brief carried, as a *"VERIFIED
LEAD"*, that *"New Leaf: Living and Learning Together (Queensville, 905-478-1418) is a DESIGNATED
French-language developmental-services provider serving York Region (found + verified by the Toronto
V2 pass 2026-08-19)."* **It is not.** The claim fails on two independent legs.

**Leg 1 — New Leaf's own site says the opposite of what the lead says it says.** newleaf.ca carries a
header button reading *"Parlez-vous français ?"*. It is not a language toggle and not a service
claim: it opens a hidden popup (`#mfn-popup-template-579` — a JS popup template, invisible to
`get_page_text` and to every fetch-only agent; recovered by reading the node's `textContent`). Its
complete text, verbatim:

> *"Bonjour, bienvenue a New Leaf. Pour obtenir des renseignements sur les services en francais
> offerts aux adultes ayant une deficience intellectuelle **a Toronto**, veuillez communiquer avec:
> Services de l'Ontario pour les personnes ayant une deficience intellectuelle — Sans Frais:
> 1-855-372-3858 · Appel local: 416-925-4930 · ATS: 416-925-0295 · Telecopieur: 416-925-3402 ·
> Courriel: dsotr@surreyplace.on.ca · Site Web: www.dsotoronto.ca · Addresse postale: 2 Surrey Place,
> Toronto, Ontario M5S 2C2"*

That is a **referral away from New Leaf**, to **DSO Toronto Region**, and it is scoped to **Toronto**,
not York. Reading it as evidence that New Leaf provides French-language services in York inverts it.
(⚠ The block is also probably stale on its own terms: per the Toronto dossier, `dsotoronto.ca` 303s
into a Surrey Place 404 and Surrey Place relaunched onto `surreyplace.ca`. Not our row, but flag it.)

**Leg 2 — the independent directory record says English.** `centralhealthline.ca/displayservice.aspx?id=131216`
— LOADED-OK, record **last updated 2025-12-16** — lists **"Languages: English"** for New Leaf, and
"Area Served: East Gwillimbury and surrounding area".

**Method note for the runbook:** this is the third instance in this project of a prior pass's
*correction* being wrong, and it has a shape worth naming — **a French-language REFERRAL NOTICE on an
agency's site reads, to a keyword sweep, exactly like a French-language SERVICE claim.** Designation
is a legal status; check it against the regulation, never against the presence of French on the page.

---

## B7. ⭐ WHAT THE FRANCOPHONE AXIS FOR YORK ACTUALLY IS — read off the regulation

**Source: O. Reg. 272/25 (Designation of Areas), made under the French Language Services Act.
Made 2025-11-27 · Filed 2025-11-28 · Published on e-Laws 2025-11-28 · published in The Ontario
Gazette 2025-12-13.** URL `https://www.ontario.ca/laws/regulation/r25272` — **LOADED-OK in the
browser** (e-Laws is a JS app; WebFetch on `ontario.ca/laws/regulation/900398` returned a bare
"e-Laws | Ontario.ca" shell with none of the schedule — a fetch-only agent gets nothing here).

**The Table, item 6, verbatim:**

| Item | Column 1 — Municipality or district | Column 2 — Area |
|---|---|---|
| **6.** | **Regional Municipality of York** | **City of Markham** |

**So: the ONLY designated area in York Region under the French Language Services Act is the City of
Markham.** Provincial services must be available in French in Markham; the other eight York
municipalities are not designated areas. (For comparison, the same Table gives item 3 "City of
Toronto — All", item 5 "Regional Municipality of Peel — Cities of: Brampton and Mississauga", and
item 16 "County of Simcoe — Town of Penetanguishene, Townships of: Essa and Tiny".)

**Two more facts off the same regulation, both dated and both phrased to stay true in either window:**
- **O. Reg. 407/94 (Designation of Additional Areas) is REVOKED** by s. 3 of this regulation. Any
  source still citing 407/94 for designated areas is out of date. Separately, the FLSA's own
  **Schedule was repealed by 2021, c. 40, Sched. 13, s. 16, in force 2026-01-01** — read directly off
  `ontario.ca/laws/statute/90f32`.
- Section 2 of O. Reg. 272/25 makes a further round of amendments that **come into force on the later
  of January 1, 2029 and the day the regulation was filed** — i.e. 2029-01-01. **Item 6 (York /
  Markham) is neither amended nor revoked by section 2**, so the statement "Markham is York Region's
  only FLSA-designated area" is true today and remains true after 2029-01-01.

**Why this matters to us, concretely:** a francophone caregiver in Vaughan or Newmarket has no
statutory French-service right from provincial offices, and one in Markham does. That is a real,
checkable asymmetry inside a single region and exactly the kind of thing our answers should not
flatten. **It also redirects finder 06's francophone sweep**: the productive question is not "which
York agency is designated" — the designated-agency list is the separate O. Reg. 398/93 instrument —
but "what serves francophone families in Markham, and where does everyone else in York get sent."

---

## B8. New Leaf: Living and Learning Together — a real, uncarried York DS agency (fee-for-service axis)

The francophone claim is refuted, but **the agency itself is a genuine find** and it lands on the
"fee-for-service developmental-services agencies" axis that the Toronto sweep measured at ZERO coverage.

- **What it is:** a rural residential and day-support agency for adults with developmental
  disabilities and dual diagnosis, on a 112-acre working farm.
- **Who runs it:** New Leaf: Living and Learning Together Inc. — charity / DS transfer-payment agency.
- **Catchment, quoted from newleaf.ca:** *"We own 11 properties across the northeast part of York
  Region that span over 200 acres of land."* It names its partners as *"the Lake Simcoe Conservation
  Authority and the Town of East Gwillimbury and Town of Georgina."* Healthline record: *"Area Served:
  East Gwillimbury and surrounding area."* **In-catchment for York** — and it sits in the two
  northern municipalities most likely to be thin in any York sweep.
- **Disability hook — the eligibility prose, quoted from the healthline record (2025-12-16):**
  *"Adults aged 18 and older with a dual diagnosis of developmental disability and emotional/behavioral
  problems. Applicants must contact Developmental Services Ontario (DSO) for evaluation of medical and
  psychological history."* And from newleaf.ca: *"individuals with developmental disabilities and/or
  other complex needs"*, *"Typically, people in supported living require some level of support at all
  times. New Leaf's homes are staffed on a 24-hour, 7-days-a-week basis."*
- **Ages:** 18+. In our 0–65 band for the adult population.
- **Services published on its own site:** Our Environment · Supported Living · Community Participation
  Supports · **Fee For Service** · Service Enquiries. Named settings: woodshop, recreation and
  expressive arts centre, greenhouses, cafe/industrial kitchen, indoor pool. Healthline adds
  *"a supported living program offering 24-hour support across 13 homes."*
  ⚠ **The "Fee For Service" line is the one to work up** — that is the Passport/OAP spend route and
  it is the axis with zero coverage. Its terms are not published on the About page.
- **How to apply:** through **DSO Central East Region** (adult DS is DSO-gated), plus a direct
  "Service Enquiries" route on the site.
- **URLs:** `https://newleaf.ca/about/` — **LOADED-OK** (browser; note `newleaf-livinglearning.com`
  is NOT the domain — that guess was denied/failed, the live domain is `newleaf.ca`) ·
  `https://www.centralhealthline.ca/displayservice.aspx?id=131216` — LOADED-OK (WebFetch).
- **Contact (from newleaf.ca's own contact block):** 19601 Leslie Street, P.O. Box 230, Queensville,
  ON L0G 1R0 · **(905) 478-1418** · fax (905) 478-8102 · `contactus@newleaf.ca`.
- **Currency evidence:** healthline record updated **2025-12-16**; the site publishes a current
  Strategic Plan, Executive Team, Board of Directors, Annual Reports and Broader Public Sector
  Accountability pages — a live transfer-payment agency's reporting furniture.
- **Confidence:** HIGH on the entity, catchment, eligibility and contact. Unsettled: the fee-for-service
  terms and rates.
- **New?** NOT in the York inventory.
- **Proposed disposition:** SHIP as a `service_provider` local resource for York; the fee-for-service
  terms → NEEDS-VERIFICATION (and probably the phone ledger).

---

## B9. ⭐ THE INDIGENOUS AXIS — Chippewas of Georgina Island First Nation is INSIDE York Region and delivers its own Ontario Works

Indigenous-specific services were one of four categories the Toronto sweep measured at **zero
coverage**. York has an unambiguous, in-boundary case and Antonio carries nothing for it.

### The structural fact that changes how York must be answered
**Georgina Island is a reserve inside the Town of Georgina, and its Ontario Works is administered by
the First Nation, not by York Region's CMSM.** From the Nation's own Social Services page:

| Role | Person | Contact |
|---|---|---|
| **Ontario Works Administrator** | Amanda McCue | **(705) 437-1581** · fax (705) 437-4597 · `amanda.mccue@georginaisland.com` |
| Band Representative / Family Support | Julie Virgoe | (905) 955-9568 |
| Band Representative | Meghan Milson | (705) 930-4622 |
| Child and Family Service Program Manager | Shannon Crate | (905) 960-9133 |
| Prevention Program Coordinator | Sydney Erwood | `sydney.erwood@georginaisland.com` |

**Why this is load-bearing for us, and not just colour:** the inventory's Standing facts record that
the **MCCSS ODSP Employment Supports directives are scoped to First Nations delivery sites ONLY**
(everyone else routes to Employment Ontario). That settled fact was written as a *closing* of a
question in Toronto. **In York it re-opens as a live one**, because York contains a First Nation with
its own OW administration. A York answer that says "social assistance in York Region is administered
by York Region Community and Health Services" is wrong for Georgina Island residents. ⚠ **Handed to
the critic and to the row build as a scope question, not asserted as a row:** whether Georgina Island
is itself an ODSP-ES delivery site is NOT established here and must not be assumed from the general rule.

- **URL:** `https://georginaisland.com/cgifn-services/health-wellness/social-services` — **LOADED-OK**
  (browser). Site link graph enumerated from the DOM, so the service list below is complete, not a sample.
- **Services published, quoted:**
  - *Band Representative* — *"The role of the First Nation Band Representative is to act on behalf of
    our children and our community with regards to child welfare matters… The Band Representative is
    the point of contact that any Child and Family Well-Being Agency within Canada must notify with
    concerns or involvement with any Georgina Island community member."*
  - *Family Support* — *"works directly with children, youth, parents, families, and community…
    home visits, one-on-one work, group work, community programs, workshops, advocacy, or connecting
    community members with additional resources."*
  - *Prevention Program* — *"provides children, youth, and adults with community based programs to
    enhance the physical, emotional, mental, and spiritual well-being of our community members."*
- **Currency evidence:** the page carries the 2022 Devon Freeman inquest verdict and its 75 jury
  recommendations; the site's news index runs to **2026-08-18**.

### Biindigen Wellness Centre (Chippewas of Georgina Island First Nation)
- **URL:** `https://georginaisland.com/cgifn-services/health-wellness/biindigen-wellness-centre` — **LOADED-OK**.
- **What it is, quoted:** *"a welcoming space where community members can access a range of programs
  and services to help navigate and bridge the gaps between health, wellness, healing and recovery…
  delivered through a holistic and cultural approach."*
- **Currency evidence, quoted:** *"The Biindigen Wellness Centre opened in 2024 with the support of
  many community members as well as external funding. The building is open daily."*
- **Address:** Root Road (beside the Health Centre), Sutton West, Ontario L0E 1R0 ·
  **(905) 657-6510** · fax (705) 481-2237 · `biindigenwellnesscenter@georginaisland.com`.
- **Staff roster as published** — three of these are directly relevant to us:
  Program Manager / **Mental Health and Addictions Worker** (Pamela Johnston) · Community Wellness
  Worker (Tammy Charles) · **Nurse Practitioner** Connie Foster *"(Specializes in addiction/mental
  wellness, virtual and in-person)"* · **Mental Wellness Nurse** Rebecca Bozzer (two days a week) ·
  Traditional Knowledge/Healer Robert Keshane (twice a month) · Truth and Reconciliation Engagement
  Support · **HBHC — Healthy Babies, Healthy Children Worker (Leanne Charles)** · Resource
  Administrative Peer Support Worker · Circle of Care Worker · nutrition support.
- ⚠ **The HBHC worker is a direct hit on finder 04's assignment**: Healthy Babies Healthy Children is
  delivered ON-RESERVE by the Nation's own worker, not only by York Region Public Health.
- **Disability hook — state it honestly:** the Centre's published prose is health-and-wellness
  framing, and **it does not name disability**. The in-population hooks that ARE stated are mental
  health and addictions (which clears our bar only at the functional-impairment level our own model
  requires) and HBHC (a developmental-screening pathway). **Disposition: NEEDS-VERIFICATION, not
  SHIP.** The OW Administrator contact is the high-confidence part.

### York Region Community Paramedicine Program — expanded to Georgina Island (June 2025)
- **URL:** `https://www.york.ca/newsroom/media-release/york-region-strengthening-health-care-support-chippewas-georgina-island`
  — **LOADED-OK**, dated **October 29, 2025**. ⚠ The page banner reads *"You are viewing archived
  content"* — cite it as a dated release, not as a current service page.
- **Quoted:** *"In June 2025, York Region's Community Paramedicine Program expanded services to
  Georgina Island First Nation."* The program *"operates a weekly, community-based clinic that supports
  residents in managing chronic health conditions and works to establish referral pathways to community
  health care providers"* and *"provid[es] clinical support to patients in their homes, long-term care
  homes and community-based clinics, transitional housing locations and underserved rural areas."*
- **A catchment barrier worth carrying in prose, quoted:** *"The island is serviced by a ferry that
  operates from 6:30 a.m. to 11:30 p.m… In the winter, the ferry often cannot operate due to ice
  buildup on Lake Simcoe, further restricting travel options and limiting access to health care and
  emergency services."* Population *"231 year-round residents. The population triples during the
  summer months."* **Any answer that hands a Georgina Island family an appointment on the mainland
  without naming the ferry is not a usable answer.**
- **Named local contact:** Connie Foster, Health and Wellness Director / Nurse Practitioner Lead,
  Chippewas of Georgina Island First Nation (same person on the Biindigen roster — two independent
  sources agree).
- ⚠ **Future-dated, phrased to stay true in both windows:** as of that release York Region *"submitted
  a funding proposal to Ontario Health"* for an ambulance, on-island staffing, ice-water rescue
  equipment and satellite technology — **proposed, not approved**. Do not write it as delivered.
- **York Region Community Paramedicine is itself not in the inventory.** Handed to finder 03 as a
  regional-tier candidate; its disability hook is chronic-condition management, which needs the
  eligibility prose read before it can ship.

---

## B10. ⭐ THE DENTAL HANDBOOK — the document that settles `public_health_dental`, and it inverts Toronto's rule

**Source: "YORK REGION ONTARIO WORKS ADULT DENTAL PROGRAM HANDBOOK, December 2025", 15 pages.**
`https://www.york.ca/media/83246/download?attachment=` — **HTTP 200, `application/pdf`, 478,390 bytes.**
**Method (the local-PDF recipe, and it was needed):** `curl` with a browser UA to disk, then extracted
with `pypdf`. This is a practitioner handbook, not a resident page — no benefits-shaped crawl of
york.ca reaches it, and its dollar caps and deadlines appear nowhere on the public pages.

### ⭐ The headline: York's door is OPEN where Toronto's is CLOSED
Quoted, p.3:
> *"Low-income residents not receiving social assistance who are ineligible or waiting to be deemed
> eligible for CDCP may apply for coverage through the York Region Ontario Works Adult Dental Program."*

**In Toronto the equivalent governing sentence was a closed door** — the Toronto row build established
that discretionary benefits *"can only be granted to persons in receipt of OW or ODSP"*, with
non-recipients routed to the Hardship Fund. **York admits non-recipients directly.** That is a real
cross-jurisdiction asymmetry and "you must be on OW or ODSP to get municipal dental help" is **wrong
in York**. Carry it explicitly.

### Who is covered (quoted, p.3)
> *"The York Region Ontario Works (OW) Adult Dental Program provides dental benefits for the following
> clients: • Ontario Works adult participants (18 and over) • **Ontario Disability Support Program
> (ODSP) dependent adults (18 and over)** • Eligible non-Social Assistance recipients (Non-SARS)"*

- **Children 17 and under → Healthy Smiles Ontario**, quoted: *"provides free dental care for children
  and youth 17 years of age or under."* ⚠ But note p.5: *"Denture treatment for OW and ODSP dependent
  children and non-SARS children may not [be] covered by Healthy Smiles Ontario (HSO). Requests for
  dentures for children may be considered through York Region's OW Adult Dental Program."* — a real
  gap-filling route for a child, filed inside an *adult* program.
- **65+ → Ontario Seniors Dental Care Program** (outside our 0–65 band).
- **CDCP interacts** — see the coordination rules below.

### The operational layer — deadlines and caps that exist nowhere on the public site
- **⏰ *"treatment must begin within 60 days of the date of the approval letter"*** (p.5, stated twice —
  for ODSP recipients and for Non-SARS). A missed 60-day window means starting the approval again.
- **Denture replacement: once every five years.** *"York Region Ontario Works will not reimburse for
  dentures replaced within the five-year period without prior approval."* Early replacement needs an
  **OW Denture Replacement Form** submitted *before* treatment.
- **Laboratory fee caps:** *"a maximum allowable fee of $250.00 per new denture for both in-house and
  commercial laboratory costs combined"* · *"Maximum fee for denture repairs, relines, and rebase is
  $150.00"* · *"Maximum fee for denture polishing is $30.00"*.
- **Cast partial dentures are not covered** — *"Dental practitioners who choose to provide cast partial
  dentures to clients eligible for denture services may only bill at the cost of acrylic partials."*
- **Named exclusions (Appendix 1):** polishing (11107); plastic resin restorations in permanent molars
  and premolars are paid only at the cost of silver amalgams; posterior endodontic treatment approved
  only for anterior and premolar teeth; **general anaesthetic, deep sedation and IV sedation
  (92232–92238…) are on the not-covered list.** ⚠ That last one matters directly to our population —
  sedation is often the only way a person with a developmental disability can receive dental care.
  The Toronto sweep recorded "sedation dentistry" as an absence *in the index*; here it is an explicit
  **exclusion in the fee schedule**, which is a stronger and more useful fact.
- **⚠ *"Balance billing is not permitted for services covered under York Region's fee schedules
  including when coordinating benefits."*** — a client-protective rule a caregiver can cite.

### Coordination with the Canadian Dental Care Plan (quoted, p.8)
> *"If a client has dental benefits under the Canadian Dental Care Plan (CDCP), claims must always be
> submitted to that plan (the primary payor) first. The York Region OW Adult Dental Program is always
> the secondary payor to the CDCP."* … *"providers may seek additional reimbursement for the portion
> of their fees that is not covered by the CDCP, up to the maximum allowable amount listed in this
> schedule."* … *"Benefits will not be coordinated with other dental insurance plans."* … *"To
> coordinate benefits with CDCP, the procedure code must be covered under the York Region OW Adult
> Dental Program. If a claim is submitted for a procedure code not listed in this schedule, no payment
> will be made, regardless of coverage under the CDCP."*

**This is a genuine program_interaction row**: CDCP primary → York OW Adult Dental secondary, top-up
only, only on codes York covers.

### Route and contacts (all from the handbook)
- **Plan administrator: AccertaClaim ServiCorp Inc. ("Accerta").** Portal `https://accertaworx.accerta.ca`
  (eligibility verification mandatory for providers **effective October 1, 2024**). Policy/plan code
  **YOR**; carrier BIN **311140** on the TELUS Health Network.
- **The family-facing route is York Region Access York, 1-877-464-9675** — this is the number for an
  ODSP recipient or a non-recipient to get the approval letter, and the number to obtain a denture
  authorization number. Accerta customer relations: 416-922-6565 / 1-800-505-7430 (that is the
  *provider* line, not the family line — do not publish it as a client contact).
- Mail: Accerta Claims, Station "P", P.O. Box 310, Toronto, ON M5S 2S8.
- Public landing page: **york.ca/dental** (also hosts the OW Dental Claim Form).
- **Currency evidence:** handbook dated **December 2025**; fees *"established by the Ministry of
  Children, Community and Social Services"* per the **October 2024** schedule; portal requirement
  effective **2024-10-01**.

### How this should land on the grid — a caution for finder 03 and the row build
The grid cell is `public_health_dental`, described as a *"Public-health dental clinic (adult and/or
child)"*. **What this handbook establishes is a Region-administered dental BENEFIT delivered through a
third-party claims administrator and a private practitioner network — not a clinic.** Those are
different shapes of answer for a caregiver ("go to this clinic" vs "call Access York for a letter,
then take it to any participating dentist").

### ✅ SETTLED, on the third pass — Sutton IS a children's clinic, and the registry was right all along

**This cell went registry-says-yes → critic #1 accepts → critic #2 breaks it → critic #3 settles it FOR
the registry. Read this line before the two below it; they are kept for provenance.**

Critic #3 found the Region's own children's publication: `york.ca/media/97741/download` —
**"ORAL HEALTH FOR BABIES AND CHILDREN"**, York Region Public Health, document code **26-PH2-060**
(the `26-` prefix is the Region's 2026 print code), 4 pp, fetched with a browser UA and extracted with
`pypdf`. Its "WHERE TO GET HELP" section, verbatim:

> *"If you cannot afford to take your child to the dentist, make a screening appointment for your child
> at a York Region Public Health dental clinic. **Clinic locations include Markham, Newmarket, Richmond
> Hill, Sutton and Vaughan.** Your child may qualify … through the Healthy Smiles Ontario (HSO) program
> … they are 17 years of age or under."*

**That is the Region itself, in a children's dental document, naming Sutton among the five clinics where
a child 0–17 is screened.** The 211 record (92990103, "Children and Youth Dental 0–17", updated
2025-11-24) was correct.

⚠ **The lesson is sharper than the fact.** Critic #2's "contradicted by silence" ruling rested on two
*web* pages — and **the corroboration lived in the `/media/<id>/download` space that critic #2 itself
named as a blind spot in its own S2-4, and then did not apply to its own resolution.** A critic named the
gap and fell into it in the same report. That space has now produced the Funerals and Burials handbook,
the Vision Care fee schedule, the OW Adult Dental handbook and this — **it is the single richest source
in the sweep, and york.ca's sitemap does not cover it.**

**Build: the five-clinic row with Sutton included for children 0–17.** york.ca's two web pages still list
only four (re-read 21:26) — that is the Region's own internal inconsistency to report, not a reason to
withhold the row. The phone item drops from an open question to an optional availability confirm.

---

### ~~⛔ THIS "RESOLUTION" DID NOT SURVIVE AUDIT — read the correction below it (critic #2, C2-1)~~ (now itself superseded — see above)

**I propagated critic #1's C-CRIT-6 as settled. Critic #2 checked it first-party and it fails on the one
fact a V1 family needs.** The site COUNT of five may be right; the claim that the fifth site serves
**children 0–17** rests on a single 211 registry record and is **contradicted by silence on both of the
Region's own pages**:
- `york.ca/health/dental/preventive-dental-clinics` (the children's 0–17 page) — LOADED-OK. It says
  *"…book an appointment in one of our **five dental clinics**"* and then **lists four** (Newmarket,
  Richmond Hill, Markham/Unionville, Vaughan). **Sutton / Georgina / The Link appear nowhere on it.**
- `york.ca/newsroom/campaigns-projects/york-region-services-link-community-hub-town-georgina` (the
  Region's own page for The Link, 20849 Dalton Rd) — LOADED-OK. Among dental offerings it names **only
  the Ontario Seniors Dental Care Program**. No children's clinic, no Healthy Smiles.

**So the phone item is OPEN, not confirmatory.** Do not build "five children's clinics including Sutton"
without the call (Access York 1-877-464-9675 ext. 74388). ⚠ Also note the Region publishes two different
postal codes for 20849 Dalton Rd (L0E 1R0 on the Link page, L4P 3E9 elsewhere).

**This is our own Y080 registry-currency lesson reaching a critic's resolution** — the registry record was
the only leg under an in-population claim, and I repeated it because it *resolved* a contradiction rather
than because it was independently sound. **A resolution that makes a contradiction go away is exactly the
kind you should check hardest.** The text below is retained for provenance; treat its confident framing as
superseded.

### ~~RESOLVED 2026-08-19 — York has BOTH, and there are FIVE clinics, not four~~ (SUPERSEDED — see above)
The open question above ("does York Region Public Health operate actual clinic sites?") is now closed
from two directions:
- **The gap-filler established that it does** — York Region Public Health operates dental clinics, with
  four addresses published on york.ca while the page's own prose says **five**. Finder 03 had flagged
  exactly that contradiction and left it for a phone call.
- **The critic resolved the contradiction without a call**: the fifth clinic is real and sits in a
  registry rather than on the Region's Locations block — `211central.ca/record/92990103/`, **"Dental
  Clinics - Sutton", 20849 Dalton Rd, Georgina**, operated by York Region Community & Health Services
  (Public Health), Children and Youth Dental 0–17 plus a seniors stream, **Fees: None**, Health
  Connection 1-800-361-5653, **record last updated 2025-11-24**.

**So "five" is the correct count and the defect is york.ca's own Locations block, not its prose** — the
opposite of the tentative reading. And it inverts finder 03's provisional conclusion that *"Georgina /
northern York has no listed clinic"*: **northern York does have one.** The residual phone item survives
but is now a confirm-a-known-site call, not an open hunt.

⚠ Note 20849 Dalton Rd is a **shared community building** — Community Living Georgina and Routes
Connecting Communities publish the same street address. Do not treat co-located addresses as a data error.

**Cell disposition: `public_health_dental` is filled on BOTH shapes** — a Region-administered benefit
(this handbook) *and* five public-health clinic sites. The row must carry both, because they answer
different questions.

**Local copy retained** at the session scratchpad as `york_ow_dental.pdf` (not committed — it is a
478 KB third-party PDF; the URL plus this extract is the durable record).

---

## B11. The two priority municipal cells, settled in a browser — WHITCHURCH-STOUFFVILLE and GEORGINA

The inventory carries a recreation fee-assistance program for six of York's nine municipalities.
**Markham, Whitchurch-Stouffville and Georgina had none.** Markham was settled by finder 01
(present-but-unpublished, criteria by phone only). The orchestrator took the other two in a browser
because finder 01 was killed by an API limit before reaching them, and because a fetch-only "not
found" is not a verified absence.

### WHITCHURCH-STOUFFVILLE — `recreation_fee_subsidy` is a VERIFIED ABSENCE

- **Method named:** driven in a real browser. `townofws.ca` is a JS site whose `main` element renders
  a waste-collection promo — a text extractor pointed at `main` returns *"Waste Collection — Check
  your waste collection calendar here"* and nothing else. The page body had to be read off
  `document.body.textContent`. ⚠ **A fetch-only agent reading this page would have reported it empty.**
  The old `.aspx` URL pattern 404s; the live path has no extension.
- **URL:** `https://www.townofws.ca/town-hall/accessibility/financial-assistance/` — **LOADED-OK**.
  (Note the path: the Town files recreation financial assistance under **`/town-hall/accessibility/`**,
  not under recreation. This is the v1.13 "start at the municipality's own accessibility index" rule
  paying off literally.)
- **The Town's complete published offer, quoted:**
  > *"The Town of Stouffville believes that everyone should be able to participate in recreation
  > programs, which helps develop important skills, self-esteem and confidence. View available funding
  > options and learn how to apply."*
  followed by exactly two options, **both external to the Town**:
  > *"**York Region Recreation Subsidies** — York Region offers a variety of recreation subsidies for
  > recreation programs, day camps and overnight camps for families that qualify."*
  > *"**Canadian Tire Jumpstart** Resources — Explore the programs, resources and subsidies available
  > through Canadian Tire Jumpstart to help kids play…"*
- **Disposition: VERIFIED ABSENCE.** Whitchurch-Stouffville runs **no municipal recreation
  fee-assistance program of its own**; it routes to York Region PLAY (which we already carry as
  `prog_york_play`) and to Jumpstart. The absence is stated by the responsible body's own page, read
  in a browser. **This is a useful negative fact**: "your town has a rec subsidy" is wrong here, and
  the correct answer is the regional one.
- **Contact:** `customer.service@townofws.ca` · **(905) 640-1900** · 111 Sandiford Drive, Stouffville,
  ON L4A 0Z8. Recreation: `leisure.services@townofws.ca` · 905-642-PLAY (7529). **Inclusion:
  `inclusion@townofws.ca`.** Site footer "© 2024 Town of Whitchurch-Stouffville".

**What the same accessibility index DID produce — two new candidates for `adapted_inclusive_recreation`:**

**Play Buddies — Adapted Aquatics (Town of Whitchurch-Stouffville)**
- URL `https://www.townofws.ca/town-hall/accessibility/special-needs-adapted-recreation/` — LOADED-OK.
- Quoted: *"Our **Play Buddies** program offers **one on one support in swim classes for those who
  qualify**. Volunteers help individuals build their swimming and water safety skills while working on
  personal bests and socializing with other classmates."* Framing: *"The Town of Stouffville is
  committed to offering inclusive recreation programs that everyone can participate in. Explore the
  adapted recreation programs available with special accommodations and assistive devices."*
- ⚠ **NO-ELIGIBILITY-PROSE on the "for those who qualify" gate** — the qualifying criteria are not
  published. Contact `inclusion@townofws.ca`. → NEEDS-VERIFICATION / phone.

**Assistive devices at Town facilities (Town of Whitchurch-Stouffville)** — an unusual municipal
offering and a genuinely useful, concrete answer:
- URL `https://www.townofws.ca/town-hall/accessibility/assistive-devices/` — LOADED-OK.
- Quoted: *"We also have several assistive devices available at our facilities to help remove barriers
  for people with disabilities… please contact each facility directly: **Leisure Centre** – for access
  to **aqua wheelchairs and Hoyer lifts**; **Library** – for access to accessible computer stations with
  scanners, zoom text and voice assistive technology. We also offer large print books, audiobooks and
  e-books; **Museum** – for magnification sheets; **Town offices** – vote tabulators and assistive
  hearing devices during elections or for interpretive service, large format print items and other
  alternative formats."*
- Service animals, quoted: *"Guide dogs and other service animals are welcome in all Town facilities
  except where excluded by law. In places where service animals aren't allowed by law, we will take
  other measures to make sure everyone can still access our programs and services."*
- A **Hoyer lift and an aqua wheelchair at the municipal pool** is exactly the kind of fact that
  decides whether a family can use a public facility at all. Disposition: SHIP (depth or a small row).

### GEORGINA — `recreation_fee_subsidy` is a VERIFIED ABSENCE, and `adapted_inclusive_recreation` is RICH

- **Method named:** driven in a real browser across three of the Town's own pages.
- **The absence, on three legs:**
  1. The Town's **Camps** page states the funding position in the Town's own words:
     *"**Financial assistance and subsidy funding through third-party providers** may be available for
     qualifying families. To learn more about funding sources and eligibility, visit georgina.ca/inclusion."*
     — *third-party*, not municipal.
  2. `https://www.georgina.ca/inclusion` — **LOADED-OK**, read in full: it carries the whole inclusion
     offer and **contains no municipal fee subsidy at all** (and, incidentally, no funding section — the
     Camps page's pointer to it for "funding sources" is a broken internal reference).
  3. `https://www.georgina.ca/things-do/recreation/recreation-general-information` — **LOADED-OK**; a
     regex over the rendered text for *financial / subsid / assistance / Jumpstart* returns **no match**.
- **Disposition: VERIFIED ABSENCE** for a Georgina-run fee subsidy; the route is York Region PLAY plus
  Jumpstart. Same shape as Whitchurch-Stouffville — **two of York's nine municipalities have no rec
  subsidy of their own, and both are among the least affluent. Worth carrying as a fact, not a silence.**

**Georgina's inclusion offer — several NEW candidates, none in the inventory.**
URL `https://www.georgina.ca/inclusion` — LOADED-OK. Contact throughout: **`inclusion@georgina.ca`**,
905-476-4301 / 705-437-2210, 26557 Civic Centre Rd, Keswick, ON L4P 3G1.

- **Partnership fact worth carrying:** *"In partnership with the **York Support Services Network** and
  **Children's Treatment Network**, the Town strives to make all of its programs as inclusive as
  possible to better serve children, youth, adults and seniors with special needs."* — both are bodies
  we already carry (`loc_yssn_passport`, `loc_ctn_simcoe_york`); this is a municipal-level FK worth noting.
- **B.A.S.E. Camp** (Belonging, Accessibility, Support, Engagement) — *"a specialized summer camp
  program for children with special needs and disabilities, made possible through funding support from
  Canadian Tire Jumpstart Charities… Each participant is paired with dedicated one-on-one inclusion
  staff."* **Ages 6–13. $125 per two-day session, $250 for the four-day.** ⏰ **Application window is
  brutally short and it is a hard trap: *"Applications will be accepted from Wednesday, May 27 at 8:30
  a.m. to Sunday, May 31 at 11:59 p.m."*** — five days. Apply by emailing `inclusion@georgina.ca` with
  a completed Inclusion Support Intake Application Form plus an IEP or safety plan.
  ⚠ **Named exclusions, quoted:** *"staff are unable to assist with toileting, medication administration
  or feeding."* That is the eligibility-prose-not-the-title rule in action — a "specialized camp for
  children with disabilities" that cannot serve a child needing personal care.
  *"Submitting an application does not guarantee placement"*; placement depends on staff availability,
  program capacity and each child's support needs.
- **Inclusion Support for Day Camps** — *"families may provide their own independent worker or request
  a Georgina Camp Inclusion Counsellor. All attempts will be made to accommodate requests… however…
  support cannot be guaranteed; we ask that you submit your request no later than **May 1**."*
  Requires an inclusion and integration package plus an IEP and Safety Plan, and a pre-camp meeting.
- **General inclusion support, quoted:** *"If an individual requires support to participate in
  recreation activities, **a caregiver or volunteer is admitted to the program at no charge.**"*
- **Adaptics** — *"a sensory drop-in program for school-aged children (4 - 14yrs) - no music and minimal
  noise levels. Adapted equipment will be available… **Participants must come accompanied by their own
  support worker (one support worker per participant.)** … capped at 10 participants."*
- **Accessibility swim** — *"All pools. For individuals with accessibility needs."*
- **The Lifesaving Swim – Integrated Adapted** and **– Sensory Adapted**, both *"(with 1:1 support)"*,
  *"Swim-for-life for swimmers with disabilities"*, ages 3+. **An "Adapted Membership" is required —
  contact the pool at 905-722-1429 for an application.** (A separate membership gate that appears
  nowhere else; a caregiver would not guess it.)
- **Drum Circle** — *"All ages and abilities are welcome."* (Weak hook; likely OUT as a row.)
- Accessible facilities include *"the beach wheelchair and swings and playgrounds"*; the Town has a
  **Georgina Accessibility Advisory Committee**.
- ⚠ **Georgina contains the Chippewas of Georgina Island First Nation** (see §B9). **Nothing on the
  Town's inclusion pages mentions island residents or the ferry constraint** — so the Town's programs
  are, in practice, mainland programs. Recorded as an observed gap, not asserted as a Town policy.

---

## B12. KING · AURORA · EAST GWILLIMBURY — the last three unswept municipalities, taken in a browser

Finder 01 was killed by API limits before reaching these, and its replacement could not launch against
the session's concurrency ceiling. The orchestrator took them so that all nine municipalities are
covered. **Every item below is NEW against the inventory** — the inventory carries only a fee-assistance
program for each of these three towns and nothing about inclusion or adapted recreation.

### ⭐ KING TOWNSHIP — a brand-new program, eight months old

**Inclusion Membership — Township of King. Launched 2026-01-05.**
- **URL:** `https://www.king.ca/Inclusion` — **LOADED-OK** (browser; the site's nav swamps a naive text
  extract — the content is in `.layout-content`, and a `main`/`body` grab returns 5,000 characters of
  menu before reaching a word of it).
- **Quoted, with its own launch date:** *"King Township introduces new Inclusion Membership, available
  starting January 5, 2026"* … *"Introducing King Township's Inclusion Membership – **a free membership
  that makes it easier for families and individuals with a disability to access the one-on-one support
  they need**. Available starting January 5, this membership is designed to streamline the process for
  parents and guardians of children who require inclusion support to participate in Township recreation
  programs. This includes aquatic programs, camps, sports, and other recreational activities. **The
  membership is now required for signing up for one-to-one support in a Township program.**"*
- **Cost:** *"Free for residents and non-residents."* (A rare non-resident-inclusive municipal benefit.)
- **Renewal trap:** *"Annual completion and renewal of the Participant Intake Form."*
- **Disability hook — the published support test, quoted in full:** *"Extra support may be required if:
  Extra support is required at school; Additional support or assistance is required at home for basic
  personal care needs such as eating, dressing or toileting; An exceptionality exists that affects
  mobility, communication, comprehension, social interaction and/or behaviour; **The child is currently
  diagnosed with a disability**; The participant requires support participating independently in a group
  setting; There are behaviours that need to be managed that could affect the safety of the participant
  or other participants, such as biting, pinching, slapping, or running."*
- **⚠ THE ORDERING TRAP — the single most useful operational fact on the page, quoted:** *"**Do not
  register for the camp that you requested support for until support has been confirmed by the
  Township.**"* Register for the membership → complete the Inclusion Participant Intake Form → browse
  programs → register for the **1:1 inclusion support session** at `townshipofking.perfectmind.com`
  → wait for confirmation from the Lead Hand, Aquatics and Inclusion Services → **only then** register
  for the program itself. A family that books the camp first can lose the fee.
- **1:1 support:** *"Inclusion support staff for children with disabilities is provided **free of charge
  to Township of King residents**, pending availability… support cannot be guaranteed."*
- **External support workers:** free, but gated — *"Be 16 years or older, Be able to support the
  participant integrating into the activity, **Completing a Vulnerable Sector Check (VSC)**, and
  Complete an external support person contract."*
- **Adaptive equipment, free to registered participants:** *"A **Hippocampe All-terrain Wheelchair** is
  available for use on the trails at **Cold Creek Conservation Area**. Note: [it] must be booked for use
  prior to your visit. To book, email **coldcreek@king.ca**"* · *"Rental equipment for **Para Ice Hockey
  (Sledges/sticks)**"* · *"Wheelchair Basketball coming soon!"* · *"**Snoozelen Room – Coming Soon!**"*
  ⚠ Two of those are "coming soon" — phrase them as announced, not available. (Note the Town's own
  spelling "Snoozelen"; the standard term is Snoezelen.)
- **Skating aids** welcome at Parent & Tot, 55+ Skate and Public Skates.
- **⭐ A precise routing fact worth carrying verbatim:** *"The Township of King is affiliated with both
  the PLAY and Summer Camp subsidy programs. If families wish to seek more avenues to receive funding
  for 1:1 support, they are welcome to contact **York Region's Access York at 1-877-464-9675 (Press 5
  for Summer Camp and 6 for PLAY)**."* — an IVR menu position, which is exactly the kind of detail that
  turns a phone number into an answer.
- **Contact:** `inclusion@king.ca`; ServiceKING **905-833-5321** / `serviceking@king.ca`.
- **Confidence:** HIGH. **Disposition: SHIP** (and it is a genuinely new program, not a backfill).

### AURORA — three distinct supports, none carried

**URL:** `https://www.aurora.ca/recreation-arts-and-culture/recreation-programs-and-drop-in-activities/inclusion-services/` — **LOADED-OK**.
- **Scope, quoted:** *"The Town of Aurora welcomes and encourages residents of all abilities to have
  equitable and meaningful access to recreation opportunities. This is accomplished through specialized
  programming, individualized support options and accessible facilities for patrons with disabilities
  or unique needs."*
- **⭐ Mediator Passes** — Aurora's name for free companion admission, and the name is why nobody finds
  it: *"Mediator Passes are available to allow the individual requiring support to be accompanied by a
  Mediator into our Aquatics, Fitness, Gymnasium drop-in programs and pay as you go activities **without
  additional cost to the Mediator**."* Obtained from a coordinator or Customer Service. **No caregiver
  searching "support person" finds the word "Mediator."**
- **Participant Intake Form** — required for anyone needing support; *"This form should be completed at
  minimum **every 2 years**"* (Aurora's renewal cycle is 2 years; King's is annual — a real divergence).
- **Support test, quoted:** *"They have extra support at school or at home; A physical, medical, or
  developmental/learning disability exists that affects the safety of others; Extra support is required
  at home for basic care such as dressing and toileting; The individual is currently associated with a
  support agency or program; or There are challenging behaviours to be managed."*
- **1:1 staff:** *"Town of Aurora Inclusion Staff are available to support participants in a 1:1 capacity
  to be integrated into a mainstream recreational program. In most cases, 1:1 support can be arranged,
  however we ask families to provide **at least two weeks notice** prior to the start of a program."*
- **External support:** allowed; *"External Support Persons must provide a recent Police Vulnerable
  Sector Screening to Inclusion Services prior to the start of the program."*
- **Adapted programs:** *"specialized programs specifically designed for participants with special needs.
  These adapted programs have smaller staff to participant ratios, modified instruction, and an overall
  more sensory aware environment."* Locations A.C.C. / A.F.L.C. / A.R.C. **plus Zoom — Aurora runs
  VIRTUAL adapted programs**, and its FAQ answers two questions that matter to us:
  - *"My participant does not have a formalized disability, can they still participate? **Participants of
    any and all abilities are welcome to participate in this program, regardless of formal disability or
    not.**"* — a rare no-diagnosis-required door.
  - *"My participant does not fit in the age range of this program – are they still eligible… **Age
    exemptions will be made**"* (text truncates on the page).
  - Non-residents may participate.
- **Currency evidence:** the page lists *"Inclusion Programs - Spring & Summer 2026"* and *"Inclusion
  Programs - Fall 2026"* guides, both as interactive and PDF files.
- ⚠ **A dated negative, phrased to stay true in both windows:** *"Inclusion March Break Camps will be
  returning in **March 2027** - see you then!"* Read literally, Aurora is not running an inclusion March
  Break camp before March 2027. State it as "next scheduled for March 2027", not as "runs every March".
- **Confidence:** HIGH on all of the above. **Disposition: SHIP.**

### EAST GWILLIMBURY — ⚠ a live failure moment on the Town's own site

**The Town's Camps page links to an Inclusion Services page that no longer exists.**
- `https://www.eastgwillimbury.ca/en/living-in-eg/camps.aspx` — **LOADED-OK**; its body text reads
  *"Our camps are committed to creating a welcoming and inclusive environment for all children.
  **Inclusion Services**"* and that phrase links to `/en/living-in-eg/recreation-inclusion-services.aspx`.
- That target: **302 → `/Common/PageNotFound.aspx?aspxerrorpath=/en/living-in-eg/recreation-inclusion-services.aspx` → 404.**
  Confirmed by curl (`%{redirect_url}` captured) **and** in a real browser, which renders "Page Not
  Found - The Town of East Gwillimbury". So it is not bot-blocking.
- **The content is not elsewhere in the recreation tree either.** The Recreation and Leisure index
  (`/en/living-in-eg/activities_and_recreation.aspx`, LOADED-OK) enumerates 17 sections — Aquatic,
  Adult, Camp, Children's, Drop-In, Facility Bookings, **Fee Assistance Programs**, Older Adult,
  Preschool, Youth, EGPL and so on — **and has no inclusion or accessibility entry at all**. A regex for
  inclusion / one-on-one across the rendered Camps page returns no match.
- **What we know the page used to say** (recovered from search-engine snippets, **not** from a page we
  loaded — labelled as such deliberately): that *"EG inclusion one-on-one support is not a camp, it is a
  support service for campers who may need additional assistance"*, that support *"cannot be guaranteed"*,
  and that *"the town may only be able to provide support for up to two weeks at this time."*
- ⚠ **Wayback could not be used to date the disappearance** — `web.archive.org/cdx/search/cdx` returned
  *"Internet Archive services are temporarily offline"* at the time of this pass. **The CDX leg of the
  verified-absence method was unavailable; re-run it before anyone writes this as a dated absence.**
- **DISPOSITION: PHONE, not ABSENCE.** The rule is that after a site change a 404 means "URL moved"
  until proven otherwise, and the two-week cap and the service's existence are corroborated by cached
  text. What is *established* is that **a family clicking "Inclusion Services" from East Gwillimbury's
  camps page today lands on an error** — that is worth carrying on its own. → phone ledger: Recreation
  Services **905-478-3826** (Customer Service 905-478-4282, `leisure1@eastgwillimbury.ca`): does EG
  inclusion 1:1 support still run, what is the current two-week cap, and where does it live on the site?
- Also captured from the Camps page, useful and non-obvious: **resident registration opens a week before
  non-resident**, and *"The system will not recognize Sharon, Mount Albert, Queensville, etc. as
  residential addresses"* — a family in a hamlet must set their ActiveNet city to "East Gwillimbury" or
  lose resident priority. That is a real, checkable trap for exactly the rural households in this town.

### The cross-municipal picture this produces
**All nine municipalities now have an inclusion/adapted-recreation answer, and they diverge on every
axis that matters** — who pays for 1:1 (King and Newmarket free; **Vaughan charges the family**),
the notice period (Aurora two weeks, Georgina May 1 for camps, Markham May 19, King "before you
register"), the intake renewal (King annual, Aurora biennial), whether a membership is required (King
yes since 2026-01-05, Richmond Hill yes, others no), and what the free companion is called (Aurora
"Mediator Pass", Vaughan "Support Person Access", Markham/King "external support person", Georgina
"caregiver or volunteer"). **One regional answer would be wrong in at least six of the nine towns.**

---

## B13. ⭐ O. REG. 398/93 — the francophone axis CLOSED. No designated agency in York Region.

Finder 06 reported this as **BLOCKED, not absent** — e-Laws served it a 54 KB HTML shell with 1,681
characters of text and zero hits for "Schedule", CanLII 403'd, and the jina proxy was WAF'd. It was
right to refuse to call that an absence. **In the browser the regulation renders in full**, and the
answer is clean.

- **URL:** `https://www.ontario.ca/laws/regulation/930398` — **LOADED-OK in the in-app browser.**
  `document.body.textContent` returns **68,382 characters** against the 1,681 a fetch-only agent saw.
  **Method note for the runbook: e-Laws is a JavaScript application. Every regulation on it is a
  browser-lane job, and a fetch of one returns a shell that looks like a thin page rather than a block.**
- **Currency, quoted from the page header:** *"ONTARIO REGULATION 398/93 — DESIGNATION OF PUBLIC SERVICE
  AGENCIES. **Current.** Consolidation period: **January 1, 2026 – e-Laws currency date (August 14,
  2026)**. Last amendment: 332/25."* That is five days before this read — as current as the instrument gets.

### The finding
A scan of the full consolidated text for `York · Markham · Vaughan · Richmond Hill · Newmarket · Aurora ·
Georgina · Stouffville · Gwillimbury · King` returns **three hits, and none of them is in York Region**:

| hit | what it actually is |
|---|---|
| item 113, *Garderie La Joie de **North York** Inc.* | **North York is in Toronto**, not York Region |
| item 116, *Garderie Rayon de Soleil de **North York** Inc.* | same |
| s. 4(1), ***York University*** (Glendon College) | a university, and its campuses are in Toronto |

`Markham`, `Vaughan` and `Regional Municipality of York` return **zero** hits.

**VERIFIED ABSENCE: no agency in York Region is designated under the French Language Services Act's
public-service-agency regulation.** Method: the consolidated regulation itself, read in a browser,
scanned in full.

### ⛔ CORRECTION TO THIS SECTION — the scan is right, my INFERENCE from it was wrong (critic C-CRIT-1)

**The Fable critic broke this finding and it was my error, not the finders'.** What I ran was a
**PLACE-NAME scan** — `York|Markham|Vaughan|…` over the regulation. That answers *"is any York-NAMED
agency designated?"* It cannot answer *"does any designated agency SERVE York?"* — **and the second is
the question a family actually asks.** A designation names the agency, not its service area, so a
province-wide or Toronto-named designated body serving York is invisible to my grep **by construction**.

Enumerating all 216 schedule items instead, the critic found **three designated agencies that deliver
into York**:
- **Item 158 — "Ontario Health atHome", designated with NO scoping clause at all** (its neighbours carry
  "but only in respect of…" limits). ⚠ This is the same body we are shipping for York's
  `oh_athome_branch` cell.
- **Item 49 — "Centre francophone du Grand Toronto"**, designated *"in respect of the programs carried
  out on behalf of the Ministry of the Attorney General, the Ministry of Children, Community and Social
  Services, the Ministry of Health and the Ministry of Labour, Immigration, Training and Skills
  Development."* CFGT operates York's two French EarlyON sites (finder 06). ⚠ The critic's own honest
  caveat, which must survive into any row: **EarlyON is Ministry of *Education* funded and Education is
  NOT in item 49's ministry list**, so the "On y va" provision may sit *outside* the designation even
  though CFGT's MCCSS and MOH services sit inside it.
- **Item 16 — "Autism Society Ontario"**, designated *"in respect of the Ontario Autism Service
  Navigation Program"*. Autism Ontario's Central East office in Richmond Hill is its local delivery
  presence for that function.

**What survives of my finding:** the scan itself. The critic re-ran it against agency *names* rather than
place names — Blue Hills, New Leaf, Kinark, Kerry's Place, YSSN, the three Community Livings, Cedar
Centre, Krasman, Reena, Southlake, Mackenzie, Oak Valley — **all zero hits**. So *"no York-headquartered
agency is designated"* holds.

**What does not survive:** the sentence *"there is no locally-designated agency a francophone family can
be routed to as of right"*, and the description of CFGT as non-designated. Both are struck. **Read the
corrected version in §B7's replacement below, not the original text above.**

### What this means, read together with §B7 — CORRECTED
York's francophone picture is a two-part answer:
1. **The City of Markham is York Region's only designated AREA** (O. Reg. 272/25, item 6) — so provincial
   government services must be offered in French there, and nowhere else in the region.
2. **No York-HEADQUARTERED agency carries a designation** (O. Reg. 398/93, verified against agency names
   as well as place names) — **but three designated agencies deliver into York**: Ontario Health atHome
   (unscoped), the Centre francophone du Grand Toronto (four ministries), and Autism Society Ontario
   (autism service navigation).

Together: **a francophone caregiver in York has an area right in Markham, no designated agency based in
the region, and three designated agencies that serve into it.** That is a materially better answer than
the one I first wrote, and the difference is the whole point of the critic phase. Plus the non-designated
local routes finder 06 found (AFRY) and DSO Central East.

**This still retires the task brief's original francophone lead completely** — see §B6, where New Leaf
was refuted. The axis is settled from the regulations rather than from any agency's self-description.

⚠ **Method rule earned here, and it generalises beyond francophone work:** when a register lists
**entities** and you need **coverage**, a place-name grep cannot answer the coverage question. Enumerate
the register and test each entity's catchment. My scan was sound and my inference from it was not — and
"I searched for York and found nothing" is exactly the shape of a silent failure this project keeps
paying for.

### ⚠ And it confirms finder 06's namesake rule, which should go to the runbook
06 hit this trap on NCFST, whose "York, ON" sites are in the **former City of York, Toronto**. The same
trap is sitting in this regulation twice, in the two North York garderies — both of which a keyword sweep
for "York" would report as York Region francophone childcare designations. **06's proposed rule holds and
should be adopted: for York Region work, an `M` postal code disqualifies the address.** York Region is
`L`; Toronto is `M`.

---

## B14. Southlake Health — the site is ALIVE (06's "unreachable" was a fetch block), and it carries an Indigenous Patient Navigator

Finder 06 could not reach Southlake's community resource guide by three methods and — correctly, per the
relaunch rule — recorded it as **URL MOVED, not ended**. In the browser the site loads fine. **It has
been rebranded "Southlake Health" and its information architecture is new**, which is why stored paths
fail. `https://southlake.ca/` — **LOADED-OK**.

⚠ **Method note, third instance today:** on this site `document.body.textContent` returns navigation
chrome only and buries the article. The content came from the browser's `get_page_text`, which targets
the article container. **On JS sites, try both extraction routes before concluding a page is empty** —
§B11 needed `body.textContent` because `main` was wrong, and here the opposite was true.

### Indigenous Patient Navigator (IPN) — Southlake Health
- **URL:** `https://southlake.ca/about-southlake/office-of-patient-experience/indigenous-patient-navigator-services/` — **LOADED-OK**
- **What it is, quoted:** *"The Indigenous Patient Navigator (IPN) offers support to Indigenous patients,
  families, and caregivers throughout their health journey. IPN services are available to those who
  identify as First Nations, Inuit, or Métis to bridge the gap between Indigenous communities and
  healthcare providers. IPN services also include cultural supports for individuals who want a
  traditional healing journey."*
- **Catchment, in the hospital's own words, and it ties directly to §B9:** *"We would also like to
  acknowledge the Chippewa's of Georgina Island First Nation as **our closest First Nation community**."*
  Southlake is the Newmarket hospital serving northern York.
- **What the navigator actually does, quoted in full** — several of these are the caregiver-facing acts
  our product exists to surface: *"Advocate for Indigenous patients and their family members · Coordinate
  community resources and healing supports · Provide counselling · Accommodate requests for spiritual
  ceremonies and traditional medicines (such as smudging, cedar baths and more) · Assist with care and
  discharge planning · Advocate for respectful end-of-life care · Help explain what to expect during a
  patient's healthcare journey · Act as a resource for a patient's care team and advise staff on
  Indigenous cultural safety."*
- **Route, quoted:** *"As part of Southlake Health's registration process, all patients are asked if they
  would like to self-identify as Indigenous… Once a patient self-identifies, they have the option to be
  connected with the IPN."* … *"Patients can also ask a member of their healthcare team to connect them
  with the IPN."* Self-identification *"is added to their electronic health record"* and *"they can
  change their answer at any time."*
- **⚠ Disability hook: NO-ELIGIBILITY-PROSE.** The gate is Indigenous identity plus being a Southlake
  patient — **disability is nowhere in the eligibility**. It is a navigation and advocacy service that a
  disabled Indigenous person in York would benefit from, which is not the same thing as a disability
  service. **Disposition: NEEDS-VERIFICATION**, and the honest framing for a row is "how an Indigenous
  family gets navigation support at the hospital", not "a disability service".
- **Contact:** no direct phone published on the page — access is by self-identification at registration or
  through the care team. → phone ledger if a direct line is wanted.
- **Currency evidence:** live page on the current "Southlake Health" brand; the page also advertises
  *"Smudging at Southlake Health"* and *"Local Indigenous items now available in the gift shop"*.

**Handed on rather than finished:** Southlake's other high-yield surfaces remain unswept by me —
`/patient-care-program/mental-health/`, `/about-southlake/accessibility/`, and the resource guide 06 was
chasing. In Toronto a single hospital family-resource guide produced three shippable benefit rows and was
named the highest-yield remaining surface, so **this is the strongest known remaining lead in York** and
should be stated as such in the dossier rather than quietly dropped.

⚠ **Not added to `york_pool.csv` by me:** the pool consolidator is appending from Y025 right now and
concurrent writes would collide. These records fold in after it finishes.

---

## B15. ⭐⭐ MACKENZIE HEALTH — the hospital surface pays off exactly as Toronto predicted

The Toronto dossier named hospital family-resource surfaces as *"the highest-yield remaining surface"*
after a single hospital guide produced three shippable rows. **York's second hospital confirms it.**
Everything below is NEW against the inventory, from two pages.

- **URLs:** `https://www.mackenziehealth.ca/programs-services/mental-health/mackenzie-health-autism-services` — **LOADED-OK** · `.../mackenzie-health-foundational-family-services` — **LOADED-OK** · site index `/programs-services/a-to-z-listing` present.
  ⚠ `mackenziehealth.ca/en/services/community-based-services.aspx` **404s** — the `/en/…aspx` pattern is retired; the live paths carry no extension. Another site-relaunch trap.

### ⭐ Mackenzie Health delivers FIVE named Ontario Autism Program streams
Quoted: *"Mackenzie Health has been delivering autism services in Ontario for **more than 40 years**. We work
directly with children and youth who have been diagnosed with autism spectrum disorder (ASD) and their
families… Using the principles of Applied Behaviour Analysis (ABA), each of our service options is
designed to meet the strengths and goals of children and youth with ASD and their families."*

The five streams, each with its own page: **Caregiver-Mediated Early Years (CMEY) · Core Behaviour
Clinical Services (CCS) · Entry to School (ETS) · Foundational Family Services (FFS) · Urgent Response
Services (URS)**.

- **The gate, quoted:** *"To access autism services at Mackenzie Health, please register with the Ontario
  Autism Program (OAP)… contact the program directly at 1-888-444-4530 (toll-free) or oap@ontario.ca."*
- **Cost, quoted:** *"YSAN services are available to all children and youth registered in the Ontario
  Autism Program (OAP) **at no cost**."*
- **Team, quoted:** *"Registered Behaviour Analysts, program coordinators, consultants/senior therapists,
  and instructor therapists"*, working *"in homes, clinics, and community settings"*.

**This is the OAP delivery-agent layer for York** — the "who actually provides the service I have OAP
funding for" answer, which is a live failure moment we currently cannot answer.

### Foundational Family Services — the workshop catalogue, and it is unusually good
`.../mackenzie-health-foundational-family-services` — LOADED-OK. Quoted: *"The Foundational Family
Services program is designed to provide caregivers and their support teams with knowledge about Autism
Spectrum Disorder (ASD)… delivered through a series of workshops and short term consultations."*

**Ten workshops, named** — several of them address exactly the questions caregivers ask us and almost
nobody publishes: *The relationship between ASD and mental health · Assessing and treating challenges with
sleep · Factors that influence my child's behaviour · **Supporting individuals through the criminal
justice system** · Measuring success · **Grief** · Understanding and identifying functions and prevention
strategies for problem behaviours · **Importance of teaching healthy sexuality and boundaries** ·
Trauma-informed supports · Applied Behaviour Analysis (ABA) Overview.*
Plus two consultation formats: **Behaviour Resource Day** and **Brief Targeted Consultation**.
- **Route:** *"call **1-888-557-5550 ext. 2221** or register online."*
- ⚠ The workshop descriptions sit in collapsed accordions (rendered as `^`) — the titles above are
  complete but the per-workshop eligibility and age bands were not opened. **NO-ELIGIBILITY-PROSE at the
  workshop level**; the program-level gate is OAP registration.

### The Centre for Behaviour Health Sciences tree — a whole uncarried service family
Enumerated from the site's own section navigation, so this is a complete list rather than a sample:
**Acquired Brain Injury (ABI) · Adult Day Program · Behavioural Services · Behavioural Supports Ontario
(BSO) · Fetal Alcohol Spectrum Disorder (FASD) Assessment and Diagnostic Collaborative · Program for
Assessment and Treatment for Healthy Sexuality (PATHS) · Tools for the Assessment of Levels of Knowledge
(TALK) · York-Simcoe Brain Injury Services · Mental Health Outpatient Services for Adults · Mental Health
Inpatient Unit for Adults · Mental Health Services for Children and Families.**

Three of these are rare enough to be worth naming individually: an **adult day program**, a **FASD
assessment and diagnostic collaborative**, and **PATHS** — a healthy-sexuality assessment and treatment
program for this population, which almost no jurisdiction publishes.
✅ **This corroborates finder 06's correction C4**: *York-Simcoe Brain Injury Services* is a **stream inside
CBHS**, not a separate agency. Two independent sources now agree — de-duplicate at row build.

### ⚑ CORRECTION to a carried row — `loc_ysan` says 10 agencies; Mackenzie Health says 11
Our `loc_ysan` notes read: *"10-agency ASD coordinated-access network (Catulpa, CTN, CLH Developmental
Support, Empower Simcoe, Kerry's Place, Kinark, Mackenzie Health, Oak Valley Health, Royal Victoria RHC,
YSSN)."* Mackenzie Health's own page, as a member, states: *"the York Simcoe Autism Network (YSAN), a
group of **11 organizations** providing autism services within York Region and Simcoe County."*

**Verdict: APPLY (verify the eleventh).** One member's count against another's is not decisive on its own,
but the discrepancy is exactly the kind that quietly ages a network row. The missing eleventh should be
identified from YSAN's own membership page before the count is edited. Note the row's substantive claim —
that CTN is the OAP centralized-intake lead — is **not** in question.

**Still unswept on this surface and worth saying so:** the five OAP stream pages individually, the CBHS
programme pages, `/programs-services/family-health-navigation-clinic`, and `/programs-services/a-to-z-listing`.
Together with Southlake (§B14) this remains **the strongest known remaining lead in York**.
