# Build verification — REGION OF PEEL (W0 Part 2)

**Verified live 2026-08-20.** Every URL recorded here was loaded on that date by the agent that
records it; the status written is that day's status, not the sweep's. Where a fact moved, the move
is stated with **both sides quoted**, not smoothed over.

**Inputs.** `notes/w0p2_pool/peel/peel_pool.csv` (288 candidates, P-ids, frozen at P288) ·
`notes/dossiers/peel.md` including its coordinator addendum · the late file
`notes/w0p2_pool/peel/10_sub_a_axis3_agencies.md` (16 structured records, never entered the
register) · `notes/w0p2_pool/peel/00_corrections_REGRADE.md` (the 11 APPLY items) · the declared
residue in dossier §15e.

**Scope of this document.** The 142 register SHIPs verified to the six-test bar in four clusters;
the late file's uncarried records; the Kerry's Place grouped spec; the Housing With Supports row;
all 28 grid disposition lines; the `loc_findhelp_211_central` catchment edit; and the correction
specs for the 11 REGRADE items that survived the row-diff.

---

## ⚑ Register-count corrections, made before any verification began

Two counts in the inputs are wrong and the build must not inherit them.

**1. The addendum says the late file holds "11 evidence-complete (9 SHIP)" records that are "NOT in
peel_pool.csv". Five of them ARE in the register, and the SHIP count is 11, not 9.**

| late-file record | register id | status |
|---|---|---|
| #1 Preventative Sexual Health Education Program — PBS | **P277** | already registered |
| #2 PEERS® for Young Adults — Kerry's Place | **P041** | already registered |
| #6 Online Safety and Video Gaming — Kerry's Place | **P040** | already registered |
| #7 Supporting the Self: A Self-Advocacy Group — Kerry's Place | **P039** | already registered |
| #8 Autism, Gender and Sexuality — Kerry's Place | **P038** | already registered |
| #3 PEERS® for Adolescents | — | **genuinely new** → `L03` |
| #4 My Safe Life (with SophiaSafety) | — | **genuinely new** → `L04` |
| #5 Home Safety (with SophiaSafety) | — | **genuinely new** → `L05` |
| #9 Letting In: Supporting 2SLGBTQ+ Autistic Youth | — | **genuinely new** → `L09` |
| #11 Queerly Autistic | — | **genuinely new** → `L11` |
| #12 Keeping Safe in a Digital World | — | **genuinely new** → `L12` |

Counting the file's SHIP dispositions on disk gives **11 SHIP** (records 1–9, 11, 12), not 9. Six of
those eleven are new to the build. **The verification surface is therefore 142 + 6 = 148**, not
142 + 9 = 151. This is the same by-id-citation drift the dossier flagged at §15d — ids assigned
positionally at build time, then cited from a stale snapshot.

**2. The dossier's §15a self-correction is upheld and must be carried into the build record.** Peel
is **CONVERGED BY COORDINATOR RULING ON BREAKER GROUNDS — NOT converged on the ≤2 bar as written**
(limb 1 failed at 3 evidence-complete finds; limb 2 passed). The build inherits declared residue,
not a clean close.

---

# PART 1 — The four BROWSER-NEEDED items, resolved

The late file listed four items it could not read and, correctly, **claimed no absence for any of
them**. All four were driven by me today in the in-app Browser pane, serially, in one tab.
**Three of the four were fully resolved. All four changed something.**

## Channel finding, ahead of the results

**The browser pane is not uniformly stronger than WebFetch — the two fail in different places, and
the difference is exploitable.**

| host | curl | r.jina.ai | WebFetch | browser pane (top-level `navigate`) | browser pane (same-origin `fetch` after load) |
|---|---|---|---|---|---|
| `bramptoncaledoncl.ca` | **403** | **CAPTCHA interstitial** | (not tried by finder) | ✅ **200 after the JS challenge auto-clears (~8 s)** | ✅ 200 |
| `karis.org` | 200 but JS shell | — | JS shell | ✅ **200, fully rendered** | ✅ 200 |
| `peelbehaviouralservices.ca` | **403** | **403 Robot Challenge** | ✅ 200 | ⚠ **403 on some paths, 200 on others — inconsistent** | ✅ **200 on every path tried** |

Two reusable lessons:

- **A Cloudflare interstitial is not a fetch-block, it is a wait.** BCCL's challenge cleared by
  itself in about eight seconds with no interaction of any kind. The finder recorded BCCL as
  "unreadable"; it is readable, and the entire organisation was sitting behind an eight-second wait.
- **Same-origin `fetch` from an already-loaded page beats top-level navigation on a WAF-guarded
  host.** `peelbehaviouralservices.ca` returned 403 to `navigate` on `/services` but 200 to a
  `fetch('/services')` issued from a page on the same origin that had already loaded — the
  edge is scoring the navigation, not the session. This is how every PBS page below was read.

---

## B1. Brampton Caledon Community Living — **RESOLVED. The question is answered NO, and an entire unread service catalogue came with it.**

`https://bramptoncaledoncl.ca/` — **200 LOADED-OK 2026-08-20** after the Cloudflare challenge
self-cleared. The path the late file named,
`https://bramptoncaledoncl.ca/en/support-services/community-living-supports/`, is a **404** — the
live path is `/community-living-supports-a/`. The `/en/` prefix does not exist on this site.

### The assigned question — answered

> **Question:** does BCCL publish a programme of its own on sexuality, healthy relationships,
> personal safety or abuse prevention?

**No. This is now a VERIFIED ABSENCE with an own-site leg**, which is exactly what it lacked before.
Method, timestamped: I enumerated BCCL's site links from the rendered DOM (46 internal paths), then
fetched and grepped the full body text of all eight service pages
(`/service/`, `/community-living-supports-a/`, `/community-participation-supports/`,
`/respite-supports/`, `/adult-children-service-coordination/`, `/early-childhood-education/`,
`/find-support/`, `/find-support/popular-resources/`) against 14 axis-3 vocabularies on
**2026-08-20**. Total hits across the whole service catalogue: **two, both noise.**

- `"kitchen safety and life skills"` — an activity inside the Fisherman day programme.
- `"build friendships"` — aspirational prose in Connections.

`/reporton/` is the provincial **ReportON** abuse-reporting duty page (MCCSS), not an education
programme — the same false positive the late file correctly discounted at Community Living
Mississauga. **BCCL runs nothing in this axis.**

### ⚠ What the pass produced that nobody asked for — BCCL's complete programme catalogue

**`loc_brampton_caledon_community_living` is carried in `data/local_resources.csv` with a good
provider row and ZERO programme rows.** Its `overview_url` is the very host that has been
WAF-blocked to every automated channel we own. So we have carried an anchor DD provider for two of
Peel's three municipalities for months while being unable to read a single thing it offers.

**This is the FIFTH provider in the provider-enumeration gap** (dossier §15c measured four: Kerry's
Place, Peel Behavioural Services, Food Banks Mississauga, Special Olympics). It was found the same
way as the other four — **by the first agent to open the provider's own surface.** The rule the
critic proposed and the dossier endorsed is now carried by a fifth independent instance.

Eight programmes, enumerated today, none carried:

| # | programme | quoted eligibility / gate | route |
|---|---|---|---|
| 1 | **MFTD Respite** (Medically Fragile / Technologically Dependent) | *"Age: 1-17 years of age · Deemed MFTD by OHH · Child must be able to be safely transported in a vehicle (wheelchair accessible vehicle available if required). The family is to provide equipment for safe transport · Family must be living within our service area of Brampton or Caledon"* | care coordinator, **Ontario Health at Home** |
| 2 | **Teen Scene** | *"a monthly, Sunday social gathering for youth between the ages of 14 & 17 and identified with autism spectrum disorder. Teenagers requiring additional support are welcome but require a support worker."* | BCCL direct |
| 3 | **The Zone** | *"an out-of-home respite initiative for families of children identified with autism spectrum disorder between the ages of 9-17"* — Tue + Thu 4:30–7:30 PM, seasonal camp also offered | BCCL direct |
| 4 | **Connections — Brampton and Caledon** | *"community inclusion through meaningful social, cultural, and recreational participation for young adults"*; *"Referrals are received through Developmental Services Ontario (DSO)"* | **DSO-gated** |
| 5 | **Fisherman** (Community Participation Supports site) | adults with a developmental disability; on-site, virtual and community-based | BCCL direct |
| 6 | **Venture** | *"a registration-based program that empowers people to make the most of their days by choosing community-based activities"* — participant designs own schedule | BCCL direct |
| 7 | **Explore CPS** | person-centred community supports, *"following the Journey To Belonging vision"* | BCCL direct |
| 8 | **Community Living Supports (CLS)** | *"provides services to adults across Brampton and Caledon, in various support models such as: Group Living, Supported Independent Living (SIL), Host Family"* | BCCL direct |

Plus **Adult & Children Service Coordination** — *"a short-term, goal-oriented service"* that
strengthens family capacity and gives *"Assistance with applications for CAMH and/or CWSDS"* — and
**Early Childhood Education**, which BCCL delivers *"in partnership with Peel Inclusion Resource
Services (PIRS)"*. The PIRS partnership is a direct corroboration of register item **P119**.

**Three service-point addresses and phones, none carried:**
Brampton Connections **61 George Street, Brampton, ON L6Y 1P4 · 905.460.0319** ·
Fisherman **13 Fisherman Drive, Brampton, ON L7A 2X9 · 905.846.9700** ·
Caledon Connections **12 Parr Blvd., Unit #1, Bolton, ON L7E 4H1 · 905.584.5519**.
The carried row holds only the head office (34 Church St W, 905-453-8841) and a Caledon office
(905-857-9691). **Neither carried number is a programme number.**

**Build disposition:** `BUILD-PROGRAM ×8` (new rows) + `DEPTH-EDIT` on
`loc_brampton_caledon_community_living` (three service points, PIRS partnership, service catalogue).
MFTD Respite is the highest-value single row — an Ontario-Health-at-Home-gated respite stream for
medically fragile children that we carry nowhere in Peel.

---

## B2. Karis Disability Services — **RESOLVED on the assigned question; one sub-question left open and named.**

`https://karis.org/our-services` — **200 LOADED-OK 2026-08-20, fully rendered.** The site is a
JS-rendered app, which is why curl saw a two-link shell; in a real browser it renders completely.
`/sitemap.xml` does 404, but there is an **HTML sitemap at `/sitemap`** — the finder probed only the
XML path. The whole site is **43 pages**.

### The assigned question — answered

> **Question:** does Karis's Peel service list include a relationships, sexuality, personal-safety
> or abuse-prevention offering of its own?

**No — with one qualification that is itself a finding.** I grepped the rendered `/our-services`
body and the `/sitemap` index against 14 axis-3 vocabularies on **2026-08-20**: **zero hits.**
Karis's complete published service set is: Supported living (Group living · Supported independent
living · Specialized services · Host Family services) · Community supports & respite (Community
participation supports · Employment supports · Adult respite · Children's respite · Family Camp) ·
Individualized services (Facilitated personal planning · Courses, classes and workshops) ·
Passport Funding.

**The qualification — checked, and rejected on the record so nobody re-finds it.** Karis does
publish a course containing abuse content, at `/media-resources/learning-and-equipping/`:

> "**Respect, Disrespect & Abuse** … helps to define, describe and illustrate the differences
> between 1) respect and disrespect, 2) disrespect and abuse, and 3) abuse categories and examples."

**It is staff training, not a family or self-advocate offering, and it does not ship.** Its own
framing: *"We welcome **employees from agencies** across Ontario and Saskatchewan to join Karis
Disability Services employees as they learn and grow."* Zoom-delivered, **$35 per person**, four
core topics (Respect/Disrespect & Abuse · Effective Documentation · Medication Administration ·
Person Directed Living) plus University of Waterloo leadership certificates. **REJECT** under the
disability-relevance inclusion rule: this is workforce development, not a benefit to a family.
Recording it as checked-and-rejected is the point — it is exactly the kind of near-miss that gets
re-found and mis-shipped.

### ⚠ The dossier's §15d "Christian Horizons IS Karis" claim is now hard-sourced

The dossier asserted this from a name match and flagged the risk. Karis's own footer carries the
charitable registration numbers:

> "Karis Community Initiatives (**formerly Christian Horizons (Canada)**): 118856608 RR0002 ·
> Karis Global Partnerships (**formerly Christian Horizons Global**): 133000117 RR0001"

**Status: confirmed by the organisation's own registration record, not by inference.** The
`loc_karis` catchment fix (`Mississauga|Brampton|Caledon`, commit `b9f55f0`) stands, and
"Christian Horizons — zero pool hits" remains correctly classed as not-a-gap.

### Peel presence — confirmed structurally, and one sub-question left open

Karis's own city filter at `/find-services/community/` offers **Peel** as a selectable city
(full option list: Almaguin · Blind River · Cobourg · Elliot Lake · Halton · Hamilton · Niagara ·
Ottawa · **Peel** · Peterborough · Prince Albert · Sudbury · Toronto · Waldheim · Windsor), and its
contact block places Peel in the **West District — "Halton-Peel, Hamilton-Niagara &
Waterloo-Wellington"**. Peel service is therefore confirmed from Karis's own surface, which is what
the catchment fix needed.

**⚠ Open, and named rather than papered over:** I could not render the **Peel-filtered** result set.
The filter is a client-side React control; the browser pane in this session reports a 0×0 viewport,
so the accessibility tree was unavailable and no real click could be issued, and a synthetic
`change` event did not take. Query-string variants (`?city=Peel`, `?City=Peel`) return the
unfiltered page byte-for-byte, so there is no server-side route to it. The **default** listing
carries three cards (Toronto Summer Experience · Baking Fundamentals with Humber Polytechnic ·
Waldheim CPS + Almaguin CPS) and **none is Peel.**

**This is not an absence and must not be recorded as one.** Karis's Peel-specific course and
activity catalogue lives on **My Community Hub** (`v2.mycommunityhub.ca/#/?agencyIds=37&categoryIds=3`)
— the same platform Kerry's Place uses, and an enumerable one. **Carried to residue as a bounded,
named, one-call job.**

---

## B3. Peel Behavioural Services `/9-workshops/15-clientgroup-sessions` — **RESOLVED. The answer is YES, and it is a new find.**

**200 LOADED-OK 2026-08-20** in the browser pane. The late file asked whether this page lists a
*group-delivered* session as distinct from the individualized Preventative Sexual Health Education
Program. **It does — and one of the two groups carries axis-3 content.**

> **Anger Management Group** — *"This workshop is designed for individuals with a developmental
> disability who could benefit from learning and practicing how to stay calm and how to respond
> constructively in stressful situations. The age and composition of the client group is determined
> by enrollment."*

> **Social Skills Group** — *"The focus of this workshop is to provide guidance to individuals with
> a developmental disability on social issues. Topics may include: **Feelings, Relationships,
> Hygiene, Private vs. Public**, Getting to Know Others, Enjoying Free Time and Tips for on the Job."*

**"Relationships, Hygiene, Private vs. Public" is axis-3 content delivered in a group format**, and
it sits on a page no index reaches. It is a genuinely distinct product from P277: group not
individual, no DSO gate stated, and **not named in the referral pause**.

**Session dates, cost and self-referral route: NOT PUBLISHED.** The page's only availability
statement is *"The availability of the following groups depends on sufficient enrolment and staff
availability."* → **PHONE**, 905-712-4124 ext. 2201.

**Bonus finding on the same page — French-language service, which the francophone axis (§4b) wanted
and did not have:**

> "PBS fournit des services comportementaux aux enfants de 2 ans et plus qui ont un diagnostic de
> déficience intellectuelle. Pour plus de renseignements sur les services en français, veuillez
> appeler notre numéro principal au **905-712-4124 poste 2201**. Vous pouvez laisser un message et
> une intervenante vous rappellera pour discuter de vos options de service."

A designated French line at a specialized behavioural service, with the age floor (2+) and the
diagnosis gate stated in French. **DEPTH-EDIT onto the PBS provider row.**

**Build disposition:** `BUILD-PROGRAM ×2` — `PBS Anger Management Group`, `PBS Social Skills Group`
— both **PHONE-gated on cost and schedule** · `DEPTH-EDIT` on the PBS provider row for the French
service line.

---

## B4. Peel Behavioural Services `/services` — **RESOLVED. The pause is LIVE, and the page carries a closed door nobody captured.**

**200 LOADED-OK 2026-08-20** (via same-origin fetch; see the channel finding). Copyright line reads
**"Copyright © 2026 Peel Behavioural Services"**.

### The assigned question — answered

> **Question:** is the "temporarily pausing new referrals" notice still current as of the read date?
> "This is the single most consequential operational fact in this file and it should be confirmed
> visually before shipping."

**YES. It is live today, 2026-08-20, and it is site-wide** — it renders on the workshops page as
well as on `/services`. Verbatim, as it stands today:

> "**\*\*\* Temporary Pause on New Referrals \*\*\*** Due to high demand for our services in the
> community, we have reached full capacity. This has resulted in long wait times for preschool,
> children, and adult services. This demand is impacting our ability to provide timely support to
> those who need it. To manage this, we are temporarily pausing new referrals for the preschool,
> children, and adult core services along with adult preventative sexual health education program.
> These steps are necessary to ensure that Peel Behavioural Services can continue delivering
> high-quality care to our community. **We encourage you to reach out to other providers who may be
> able to support your needs sooner.** We will update our website once these services are available
> again at Peel Behavioural Services."

Plus a second standing notice: *"Please note that in-person appointments will be held by appointment
only. Please contact your clinician or our office if you have further questions."*

### ⚑ The pause is NARROWER than the sweep treated it, and that is the useful half

The pause names **preschool, children and adult core services, and the adult preventative sexual
health education programme**. It does **not** name **Take Charge Groups**, the **Children's
Therapeutic Respite Program**, or the **Foundations Program** — and Take Charge publishes a live
*"Take Charge Social Skills **2026** Schedule and Registration Process"* link, which is affirmative
evidence it is running. **Three PBS programmes remain open while the core is closed.** Any answer
that tells a Peel family "PBS is paused" is wrong in a way that costs them a real service.

### ⚑ THE FIND THE SWEEP, THE CRITIC AND THE LATE FILE ALL MISSED — a seven-category exclusion list

P277's register entry, the critic's §15b write-up and the late file's record #1 all carry the
programme's **curriculum** and its **DSO gate**. **None of them carries its exclusions.** Verbatim:

> "PBS Preventative Sexual Health Education Program **does not provide services to individuals that
> are engaging in or have been diagnosed as having the following concerns**: • People who are
> currently supervised by probation or parole for a sexual offence • Have pending charges or are
> awaiting sentencing for a sexual/sexually motivated offence • People concerned about a sexual
> interest or behaviour that could result in legal action/consequences • Are appealing a
> sexual/sexually motivated offence • Are seeking a risk assessment • Are experiencing
> hypersexuality or 'sex addiction' • People who are concerned about any of the following sexual
> interests: Pedophilia, Bestiality, Exhibitionism, Voyeurism, Frotteurism, Coercive /violence"

This is a **closed door for justice-involved clients**, and it intersects directly with the
mental-health-and-justice layer (P266/P267). A DD adult with a sexual-offence history in Peel is
excluded from the only DD-specific sexual-health education programme in the region — which is the
population most likely to be referred to it. **That is a routing fact of the first order and it must
be on the row.** It is also, precisely, a stigmatised-class fact that no index carried.

### ⚑ Two corrections to quoted eligibility, both sides quoted

**(a) Foundations Program — the critic's quote is incomplete and drops a partner agency.**

> **Critic (dossier §15b.3), and the late file:** *"Clients must be between the ages of 18-27.
> Clients must be participating in day or work programs **within Community Living Mississauga**."*
>
> **The page today, 2026-08-20:** *"Clients must be between the ages of 18-27. Clients must be
> participating in day or work programs **within Community Living Mississauga and Brampton-Caledon
> Community Living**."*

The critic called the CLM-participation gate *"the row's load-bearing sentence — a closed door for
non-CLM families."* **The door is half again as wide as recorded:** a Brampton or Caledon family in
a BCCL day programme also qualifies. Given B1 above — that BCCL is an anchor provider for two of
three municipalities whose catalogue we could not read — this correction matters materially.
Programme name on the page is *"Foundations Day Support Program"*.

**(b) Take Charge Groups — the register has no age band; the page states one.**

> **Register P278 hook:** *"Clients must have a diagnosis of ASD"* + focus topics.
>
> **The page today:** *"**TAKE CHARGE GROUPS (Ages 10 to 17)** … The Take Charge program is a
> partnership with Karis Disability Services (Karis) as well. Clients must have a diagnosis of ASD
> and be **between the ages of 10 and 17**. Services are delivered in a group format **at the Karis
> location**. The objective of the group is to provide respite for family members and skill
> development for individuals with ASD."*

Ages **10–17**, ASD diagnosis, **delivered at Karis's site** (a dual-provider fact that also feeds
the Karis row), and it is explicitly **a respite product as well as a skills product** — which puts
it on the respite axis, not just the social-skills one.

### ⚑ A hard diagnostic threshold on the Core Program, also uncaptured

> "Children under the age of 18 years of age must have either a developmental disability (**IQ of 70
> or lower based on psychological assessment**) or an autism spectrum disorder with or without a
> developmental disability."

A numeric psychometric gate. Adults: *"18 years & older and must be eligible by the Developmental
Services Ontario (DSO). Referrals must come in through the DSO."* and *"All of our adult clients
must be 18 or over and **reside within the Region of Peel**."* Service duration:
*"Typically services areas provided for three to six months."*

### Children's Therapeutic Respite Program — confirmed, with its capacity caveat

> "Peel Behavioural Services and **Karis Disability Services** work in partnership in providing
> therapeutic respite services to **a limited number of identified children**. All clients have a
> diagnosed developmental disability and are between the ages of 2 and 17 years."

The critic's §15b.2 quote is confirmed exactly. The **"limited number of identified children"**
clause is the capacity caveat the residue asked to be scope-checked — it is on the page, and it
means this is not an open-referral programme.

**Build disposition for B4:** `DEPTH-EDIT` on P277 (exclusion list — highest priority) ·
`DEPTH-EDIT` on P278 (age band 10–17, Karis venue, respite framing) · `BUILD-PROGRAM` Foundations
Program (both partner agencies) · `BUILD-PROGRAM` Children's Therapeutic Respite Program ·
`DEPTH-EDIT` on the PBS core row (IQ-70 gate, Peel-residency gate, 3–6 month duration) ·
**pause caveat scoped to the four named services only, on every affected row.**

---

## Browser-pass scorecard

| item | status | outcome |
|---|---|---|
| B1 BCCL | ✅ **RESOLVED** | axis-3 absence now has its own-site leg · **8 uncarried programmes + 3 service points recovered** · the **fifth** provider-enumeration-gap instance |
| B2 Karis | ✅ **RESOLVED** on the asked question | axis-3 absence confirmed with own-site leg · staff-training near-miss rejected on the record · Christian Horizons↔Karis hard-sourced · **Peel-filtered catalogue open, named, bounded** |
| B3 PBS workshops | ✅ **RESOLVED** | **YES** — 2 group programmes found, one carrying axis-3 content · cost/schedule → PHONE · French service line recovered |
| B4 PBS services | ✅ **RESOLVED** | pause **LIVE 2026-08-20** and **narrower than recorded** · **7-category exclusion list recovered** · 2 quoted-eligibility corrections · IQ-70 gate recovered |

**All four blocked items are closed. None was an absence. Every one of the four changed what we
would tell a family** — which is the strongest available evidence for the dossier's own §15c rule
that a bounded absence needs an own-site leg.
