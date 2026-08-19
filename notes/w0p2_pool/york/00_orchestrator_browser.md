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
