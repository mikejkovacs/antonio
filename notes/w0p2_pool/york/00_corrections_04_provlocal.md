# York W0P2 — CORRECTIONS proposed by finder 04 (provincial program → local delivery agent)

**Scope note:** I have edited NOTHING under `data/`. These are proposals with the evidence attached,
for the orchestrator/verifier to apply. Each names the row, what is wrong or thin, the corrected
statement, and the source that settles it.

---

## C1 — `loc_ctn_simcoe_york` is carried as an intake body; it holds at least SIX provincial designations for York
**Severity: HIGH (under-modelling, not error).** The row types CTNSY as `intake_routing`. That is
true and radically incomplete. Established this run, each first-party:

1. **York's SmartStart Hub.** *"a one-stop point of entry to help families in Simcoe and York find
   the help their child or youth may require"*; birth–19; *"There is no cost for SmartStart Hub
   services"*; *"No diagnosis is needed"*; 1-866-377-0286.
   → `https://www.ctnsy.ca/Program-Services/SmartStart-Hub.aspx` — LOADED-OK
2. **ADP-accredited General Level One AAC Clinic** — the ADP authorizer for communication aids:
   *"An AAC user must be assessed and prescribed a high tech communication system through an ADP
   Accredited AAC Clinic in order to access government funding."*
   → `https://www.ctnsy.ca/Program-Services/Augmentative-Communication-Consultation-Services.aspx` — LOADED-OK
3. **OAP Urgent Response Service for York** — 1-866-377-0286 **ext. 215**, `urs@ctnsy.ca`, response
   within two business days.
   → `https://www.ctnsy.ca/Program-Services/URS.aspx` — LOADED-OK
4. **OAP centralized regional intake for YSAN** — `OAPintake@ctnsy.ca`, 1-866-377-0286 **ext. 200**.
   ⚠ **This is a genuine caregiver trap and belongs in the row:** AccessOAP registers you in the OAP
   province-wide; **CTN registers you into York/Simcoe's delivered services**. Two intakes, two
   numbers.
5. **Ontario Autism Diagnostic Hub — Central Region lead** (with ErinoakKids and KidsAbility);
   physician referral required; serves those *"up to their 18th birthday"*.
6. **Funder of record for the birth-to-school-entry OT/PT stream** that York Region EIS staff
   deliver — york.ca: therapy services *"are funded by York Region and by the Children's Treatment
   Network (CTN)"*.
7. Plus an uncarried service list enumerated from the site's own link graph: Equipment Loan Program ·
   ASD Diagnostic Hub · School-Based Rehabilitation Services · Feeding Assessment and Consultation
   Services · Developmental Medical Clinic · Medical Behavioural Clinic · Neuromotor Clinic ·
   Spasticity Management Clinic · Community and Family Participation Program · Psychology Services ·
   **Brief Resource Service** (a waitlist-bridging service: *"may be used to assist children or
   youth with special needs and their families access funding, camps, respite and other services"*).

**Proposed:** expand the row's service list and add the SmartStart + ADP-AAC designations. **And add
the negative, because it is what stops a wrong inference: CTNSY does NOT hold ICDS, YRPSLP,
Blind-Low Vision, Infant Hearing, HBHC or Inclusion Support in York.** In most Ontario CTC areas it
would.

---

## C2 — the YSSN rows carry ONE intake line; York has at least three, for different populations
**Severity: HIGH (a family sent to the wrong line is a failure moment).**
The orchestrator's browser pass recorded DS Access **905-953-8354**. Two further, distinct York
intakes were established this run:

| Line | Population | Source |
|---|---|---|
| DS Access **905-953-8354** / `DSAccess@yssn.ca` | developmental services, respite eligibility | orchestrator browser pass B1/B2 |
| **Children's Case Coordination / Intensive Service Coordination — 905-898-1171 or 1-866-257-9776, `ccc@yssn.ca`** | *"children and youth (between birth and 19 years of age) and families who live in York Region… The child or youth has complex social, emotional, developmental and/or physical service needs"* | **Catulpa's Regional Service Resolution page publishes York's route in a per-region contact table** (`https://www.catulpa.on.ca/programs/regional-service-resolution-process` — LOADED-OK); independently corroborated by York Region's own Early Years registry |
| Streamlined Access **289-340-0348** / 1-844-660-6602 | mental health, addiction, dual diagnosis, supportive housing, 16+ | orchestrator browser pass B5 |

**Proposed:** split the YSSN routing prose by population, and add **Children's Case Coordination** as
a named service. A caregiver of a disabled child who calls DS Access is in the wrong queue.

---

## C3 — the inventory header "OH atHome: Central" is CONFIRMED CORRECT, with one edge flag
**Severity: LOW as a correction, HIGH as a confirmation. Revised after reconciling my finding with
sub-agent B's stronger evidence — see the RECONCILIATION section of `04_provlocal.md`.**

**CONFIRMED:** York Region's home-and-community-care branch is **Ontario Health atHome — Central**.
The organisation's own dated directory record states *"Areas Served: York Region, South Simcoe
County, and parts of North Toronto and Etobicoke"* (last updated **2 Sept 2025**), naming York
entire with no municipal carve-out in a sentence that demonstrably knows how to say "part of".
Corroborated negatively: the Central East branch claims no York municipality.

**CORRECTION TO THE ORGANISATION NAME, though:** the row must read **"Ontario Health atHome"** — not
"Home and Community Care Support Services Central", not "Central LHIN", not "Central CCAC". Rename
proof: `https://www.healthcareathome.ca/` returns **HTTP 301 Moved Permanently** to
`https://ontariohealthathome.ca/`. **The old domain is moved, not dead** — the brief's rename rule in
its literal form.

**THE NORTHERN SPLIT DOES NOT RECUR.** Georgina and East Gwillimbury are inside Central. The
Simcoe-style NSM/Central split has no York analogue.

**ONE REAL EDGE, flag it rather than assert it: WEST WOODBRIDGE (in Vaughan).** Three independent
sources place it in the Central West footprint — the Central West healthline's own region facet
"North Etobicoke, Malton, **West Woodbridge**" (which returns the Brampton office, 199 County Court
Blvd, 905-796-0040); the **Central West OHT** geography on Ontario Health atHome's own site
(*"Brampton, Bramalea, North Etobicoke, Malton and Woodbridge"*); and the legacy phrasing that the
Central LHIN served *"York Region excluding west Woodbridge"*. Meanwhile the Central directory claims
"York Region" without carve-out. **The two directories disagree at this one edge.**

**Proposed:** keep "Central" as the branch. Carry the published routing rule — **1-833-515-1234,
"seven days a week, 365 days a year", automatically directed to the nearest office from the calling
location** — rather than a municipality→branch table, and flag West Woodbridge. Phone-ledger line
already open.

⚠ Three honesty flags for whoever writes the row:
(a) The **corporate** site publishes **no catchment prose at all** for any area (verified by loading
`/region/central/`, `/region/central-west/` and `/find-my-local-office/`); the catchment lives in the
operator-linked **regional healthline directory records, which carry last-updated dates**. That is
the source to use for any Ontario Health atHome branch.
(b) *Central ≠ York.* Central also covers **South Simcoe County** and **parts of North Toronto and
Etobicoke**, and its **North York office (45 Sheppard Ave E) is in Toronto but explicitly serves York
Region**. A York-only mental model is wrong in the other direction.
(c) The site's "Eastern York Region and North Durham OHT — *providers in East York and North Durham*"
wording is almost certainly eastern York **Region**, not the Toronto neighbourhood. **Do not copy
that phrase verbatim into a row.**

**Method lesson worth carrying to W1/W2:** I initially concluded from the OHT map that Woodbridge sat
outside Central. **Ontario Health Teams are a different structure from Ontario Health atHome service
areas** and must not be read as one. Checking BOTH neighbouring branches — not just the one that
happens to be adjacent to the part of the region you are thinking about — is what turned a confident
wrong answer into a correctly flagged one.

---

## C4 — do NOT attribute the Preschool Speech and Language Program to York Region
**Severity: MEDIUM — this is a trap the project would have walked into.**
`york.ca/support/childrens-services/children-special-needs` lists "Preschool Speech and Language
Program" among York Region's own services, which reads as Region-held. **The lead agency is Oak
Valley Health**, via its Child Development Programs portfolio — stated on Oak Valley Health's own
site and on `childdevelopmentprograms.ca`, both LOADED-OK.

The confusion has a physical cause worth carrying: **YRPSLP's six service sites are co-located
inside York Region's own EIS offices**, and **one phone number (1-888-703-KIDS) fronts both
corporations**. So the Region and the hospital share buildings and a phone line while being separate
bodies. Related rename: **Markham Stouffville Hospital → Oak Valley Health** is a rename, not a
closure; york.ca's registry still uses both names on different pages.

---

## C5 — `loc_ysan` (York Simcoe Autism Network): the delivery roles are not carried, and one contact is misleading
**Severity: MEDIUM.** YSAN is carried as a `community_hub`. Established this run: it is the delivery
vehicle for **Caregiver-Mediated Early Years (CMEY)**, **Entry to School (ETS)**, **Foundational
Family Services**, **OAP Core Clinical Services** and **Urgent Response**.

⚠ **The contact trap:** YSAN's published CMEY phone **1-800-283-3377 is Kinark Child and Family
Services' number** — so CMEY registration lands at Kinark, an agency the inventory does not carry at
all. A row that prints the number without naming Kinark will confuse a caller.

⚠ **Do NOT ship the Entry to School partner roster yet** — two sources disagree on the six names.
Phone-ledger line opened.

---

## C6 — Catulpa is carried as Simcoe's Passport agency; it holds three York-catchment designations
**Severity: MEDIUM (geography crosswalk).** Catulpa Community Support Services delivers into York
Region for **FASD Key Services and Support**, **Regional Complex Care Services** and the **Regional
Service Resolution Process** — all three catchments naming York explicitly, all three pages
LOADED-OK, site build-stamped 05 Aug 2026.

**And the matching negative, which is what prevents an over-extension:** Catulpa does **NOT** serve
York for **Coordinated Service Planning**, **Intensive Service Coordination**, or **OAP Urgent
Response** — each of those pages states Simcoe County only, and the OAP URS page says *"Designated
service areas: Simcoe County"*. **The York equivalents are CTNSY and YSSN.** Per-program catchment,
not per-agency.

---

## C7 — freshness caveat on york.ca as a source: it carries two-renames-stale provider names
**Severity: LOW, but it is a method fact worth recording.** York Region's own Early Years Support
Services Registry — a live, professional-facing referral index — still names **"LHIN Home and
Community Care"** and **"The Central Local Health Integration Network (LHIN)"** as the provider of
paediatric nursing. LHIN → HCCSS → **Ontario Health atHome** is two renames old. The service is
live; the label is not.

**Proposed:** treat york.ca registry *provider attributions* as leads, not designations. **This is
exactly what went wrong once already in this run** — the registry implies York Region holds YRPSLP;
Oak Valley Health actually does (C4).

---

## C8 — cross-area note for the Toronto dossier §3.2 (flag only; do not edit the Toronto row from here)
Catulpa's news item (`https://www.catulpa.on.ca/news/important-update-on-respiteservices-com-supportyourway-ca-website`
— LOADED-OK, dated **2 July 2025**) adds two facts Toronto does not record: (a) the closed service
ran under a **second domain, `supportyourway.ca`**, which a family may still be searching for; (b) as
of that notice *"efforts are underway to identify an alternative solution"* with **no successor
named**. This does not contradict the orchestrator's browser finding (B2) that Respite Now is live
and YSSN uses it for York — **it dates the gap** between closure and successor.

---

## C9 — a York-shaped fact the coverage checklist cannot currently express
Three York-serving bodies have catchments that **cross the CMSM boundary**, and a municipality list
cannot represent any of them:
- **Streamlined Access (YSSN)** — *"York Region or South Simcoe"* (orchestrator B5)
- **Ontario Structured Psychotherapy (CMHA York Region and South Simcoe)** — *"York Region, South
  Simcoe, North York, North Etobicoke, and Malton"* — crosses into **Toronto and Peel**
- **Oak Valley Health's two Tri-Regional programs** — *"York and Durham Regions, Peterborough,
  Northumberland, Haliburton Counties and City of Kawartha Lakes"*
- and the reverse direction: **Surrey Place** (a Toronto agency) supplies the Early Childhood Vision
  Consultants who deliver Blind-Low Vision **into York**.

**Proposed:** flag to whoever owns the geography crosswalk (region-structure audit R6 was deferred).
This is not a York-only quirk — it is the same shape as Simcoe's NSM/Central split, and it will
recur in W1/W2.

---

## C10 — York's child and youth mental health LEAD AGENCY is Kinark, not York Hills
**Severity: MEDIUM-HIGH (a wrong lead-agency attribution mis-routes every children's mental health
answer for York).**

Third-party sources describe **York Hills** as "the largest children and youth mental health agency
in York Region", which reads as the lead. **It is not the Lead Agency.** The MCCSS *Roadmap to
Wellness* appointment for the **"York, Durham, and Haliburton/Kawartha Lakes/Peterborough service
areas"** is held by **Kinark Child and Family Services** — stated on Kinark's own Lead Agency page
(`https://www.kinark.on.ca/about-us/lead-agency/` — LOADED-OK), which also publishes the appointing
ministry and central intake **1-888-454-6275**.

**And the same page publishes the designated "York Core Service Providers" roster** — six agencies,
from the accountable body rather than a directory: **Cedar Centre · Family Services York Region ·
Kinark · Mackenzie Health · Southlake Regional Health Centre · York Hills Centre for Children, Youth
and Families**. **None of the six is in the York inventory.**

**Proposed:** add Kinark with the Lead Agency designation and the central intake line; record York
Hills as a **Core Service Provider**, not the lead; hand the roster to finder 06.

⚠ **Currency caveat, stated plainly:** the most recent date on Kinark's page is **2023/24**. The
designation is an MCCSS appointment and does not churn, but the page is not freshly dated and the
verifier should know that.

---

## C11 — the ADP row needs the ODSP/ACSD 100% uplift and the Ontario Health atHome oxygen link
**Severity: MEDIUM (a missing cross-reference that changes the dollar answer for exactly our users).**
Established by sub-agent B from ontario.ca's ADP device pages (all LOADED-OK):
- General ADP share is **75% covered / client pays 25%**.
- **100% covered** if the person receives **Ontario Works, ODSP, or Assistance for Children with
  Severe Disabilities (ACSD)** — i.e. for most of our users the 25% co-pay does not apply, and that
  is not obvious from the ADP landing page.
- **Home oxygen is 100%** if you are 65+, in long-term care, on social assistance, **or receive
  Ontario Health atHome services** — so the `oh_athome_branch` row (C3) *unlocks* full oxygen
  coverage. A genuine program interaction.
- Hearing maxima: hearing aids **$500 per side**; FM systems **$1,350**; cochlear implants **$5,444**.
- Duration test: the disability must require the device **6 months or longer**.
- Income is **not** a factor in basic ADP eligibility — only in the 75%→100% uplift.

**Proposed:** carry these as interactions on the existing ADP rows, and note the finder-method trap
alongside: a community index titled **"ADP Authorizers"** may in fact list **vendors**
(`centralhealthline.ca/listservices.aspx?id=11231` does exactly this — every York entry is a retail
dealer). **Authorizer ≠ vendor**, and Ontario publishes **no public authorizer directory at all**;
the ministry's own published method is to email **adp@ontario.ca**.
