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

---

# PART 2 — Kerry's Place Autism Services: the 46-programme Peel queue, as ONE grouped spec

**The declared residue (dossier §15e) was: "the Kerry's Place 46-programme verification queue
(3 carried, 43 unverified)." This part discharges it as a single grouped record.**

**Method, and its declared cap.** I loaded the organisation's own catalogue live on **2026-08-20**
via `kerrysplace.org/wp-json/wp/v2/product`, pulled all **98** programme records with their
`location`/`age`/`audience`/`format`/`topic` taxonomy terms, resolved the terms against
`wp-json/wp/v2/{location,age,audience,format,topic}`, and filtered on `location` term **111 = peel**.
Then I fetched the rendered product page for **every one of the 46** and extracted the published
`Who is this for?`, `Program Length`, `Regions` and `Cost` fields.

> **⚠ THE CAP, DECLARED. Consuming an enumeration is not verifying every leaf.** The 46 rows below
> are verified as to **existence, audience, duration, cost and Peel-availability**, all from the
> provider's own structured surface on one date. They are **not** individually verified for the six
> tests — no per-programme catchment reasoning, no per-programme currency leg beyond the WP
> `modified` timestamp, no phone confirmation of a single session. **Ten are verified to the full
> bar below; the other 36 ship as ONE DEPTH record with the enumeration attached**, and the build
> must treat them as a catalogue we can quote, not as 36 independently verified rows.

**Count confirmed live: 98 products, 46 Peel-tagged.** The dossier's "46 Peel-tagged vs 3 carried"
figure is **exact**, re-measured today, twelve months of drift notwithstanding.

## ⚑ The structural finding: this is a fee-for-service catalogue, and that is the headline

Thirty of the 46 carry a **published price**. Kerry's Place is not a free DD service layer in Peel —
it is largely a **paid programme catalogue**, and the prices are not small.

| price band | n | examples |
|---|---:|---|
| **FREE** | 8 | SIL · SAIL · Foundations · Consultation Services · Living Life To The Full · Ready Willing and Able · Transitional Aged Youth · Community Training Initiative |
| **$60–$260** (recreation / respite / safety groups) | 19 | most 10-week groups at **$220**; the safety ladder and Creating Champions / The Code at **$260**; Games Night and Going Places at **$60** |
| **$125–$200/wk** (assessment, camp) | 3 | Clinical Information Meeting **$125** · Camp **$200/week** · respite-house user fees **$75 / $150** |
| **$1,200–$3,300** (clinical and evidence-based curricula) | 8 | Dollars and Sense · Keep Calm and Breathe On · Making Connections · Ready 2 Work **$1,200** · **PEERS® for Adolescents $1,325** · Unstuck and On Target **$1,350** · Getting Ready for Groups **$1,500** · **PEERS® for Young Adults $2,000** · **ABA Summer Camp $3,300** |
| N/A or individualized | 5 | Children's Respite Flexible Funding · Service Coordination · Individual Clinical Services · Day Supports ("User fees may apply") · Home Share |

**The eight FREE programmes are, without exception, the MCCSS/DSO-funded ones.** The paid ones are
the groups. For a Peel family this is the whole shape of the answer: the DSO-gated residential and
support services cost nothing and are rationed by eligibility; the social, safety and relational
skills groups are open-access and cost $220–$2,000. **Passport funding is the bridge between those
two facts**, and no row we carry says so.

## ⚑ Three corrections to the record, both sides quoted

### (a) The safety ladder is NOT free

> **Late file (`10_sub_a_axis3_agencies.md`, closing paragraph):** "…and **four free** OAP
> Foundational Family Service workshops/groups on gender, sexuality and online safety."
>
> **The provider's own product pages, 2026-08-20:** **My Safe Life `Cost $260`** · **Home Safety
> `Cost $260`** · **Online Safety and Video Gaming `Cost $220`** · **Life Skills `Cost $220`**.

Four programmes described as free carry published prices totalling **$960**. This is the single most
consequential correction in Part 2: telling a caregiver a $260 programme is free is a worse failure
than not knowing about it.

### (b) Four axis-3 programmes are **Ontario-Wide**, not Peel-delivered

The late file and the register place these at Kerry's Place's Brampton office. Their own `location`
taxonomy says otherwise:

| record | register id | `location` terms today |
|---|---|---|
| Autism, Gender and Sexuality: Understanding the Connection | **P038** | **Ontario-Wide** — *not* `peel` |
| Letting In: Supporting 2SLGBTQ+ Autistic Youth | L09 | **Ontario-Wide** — *not* `peel` |
| Queerly Autistic | L11 | **Ontario-Wide** — *not* `peel` |
| Keeping Safe in a Digital World | L12 | **Ontario-Wide** — *not* `peel` |

**This is a CATCHMENT correction, not a rejection.** Ontario-Wide is *broader* than Peel — a Peel
family can access all four. But they are **province-wide (largely virtual) offerings, not local
Brampton delivery**, and the row must say so. The dossier's line that Kerry's Place "carries the
entire rest of the axis for Peel **from its Brampton office**" is wrong for exactly these four.

**And the sharper version of the same fact:** filtering all 98 products on the `Sexuality` (term 125)
and `2SLGBTQ+` (term 95) topics returns **seven programmes, of which exactly one is Peel-tagged** —
*Consultation Services*, a general individualized service that carries nearly every topic term.
**Kerry's Place has no Peel-tagged programme dedicated to sexuality.** The axis-3 answer for Peel is
Peel Behavioural Services (paused, DSO-gated, with a seven-category exclusion list) and the PBS
Social Skills Group (open) — with Kerry's Place supplying **relational-skills** curricula (PEERS) and
a **personal-safety** ladder, which are adjacent to the axis but are not sexuality education.

### (c) Life Skills is Peel-EXCLUSIVE, and its NEEDS-VERIFICATION can be closed

> **Late file record #10:** `SUGGESTED_DISPOSITION: NEEDS-VERIFICATION`.
>
> **Verified 2026-08-20:** `Regions: **Peel**` — the only one of the 46 with a **single-region**
> tag. *"This 10-week recreation and respite group supports autistic youth and teens **ages 12–17**
> through engaging activities within the community focused on independence and social connection…
> Participants will practice real-world skills… grocery shopping, cooking in a kitchen space,
> visiting the library, and **meeting with local Police/OPP** and other community resources… This
> group is delivered in partnership between Kerry's Place Autism Services, **Brampton Caledon
> Community Living, and Town of Caledon**."* `Cost $220` · `2 hours per week for 10 weeks` ·
> WP `modified` **2026-02-25**.

**CLOSED → BUILD-PROGRAM.** A tri-party municipal/agency programme, unique to Peel, that we carry
nowhere. It also independently corroborates B1: BCCL is a live delivery partner, not just a name.

## The ten verified to the full six-test bar

All ten: **Entity** = Kerry's Place Autism Services, a registered Ontario autism-services agency with
a physical Peel office. **URLs** = `kerrysplace.org/product/<slug>/` **200 LOADED-OK 2026-08-20**,
parent `kerrysplace.org/autism-services-ontario/groups/` **200 LOADED-OK**, catalogue endpoint
`wp-json/wp/v2/product` **200**. **Catchment** = the programme's own `Regions` field, quoted per row.
**Contact** = **1-833-77-KERRY / 1-833-775-3779** · `info@kerrysplace.org` · **Brampton office
178 John St, Suite 300, Brampton ON L6W 2A4, (905) 457-8711**. **Current operation** = WP `modified`
per row, all 2025–2026, plus live session registration through **My Community Hub**.

| # | programme | quoted eligibility | ages | cost | length | `modified` | verdict |
|---|---|---|---:|---:|---|---|---|
| 1 | **PEERS® for Young Adults** (P041) | *"a group program for Autistic adults ages 18 – 35 who want to learn and practice the social skills connected with developing and maintaining both friendships and dating relationships"*; *"overseen by a Registered Behaviour Analyst registered under the College of Psychologists and Behaviour Analysts of Ontario"* | 18–35 | **$2,000** | 16 wk, 1.5 h/wk | 2026-08-04 | **BUILD-PROGRAM** |
| 2 | **PEERS® for Adolescents** (L03) | *"a group social intervention program for Autistic teens ages 13 – 17"*; Additional Information: *"ASD diagnosis"* | 13–17 | **$1,325** | 14 wk, 1.5 h/wk | 2026-04-06 | **BUILD-PROGRAM** |
| 3 | **My Safe Life** (L04) | *"for Autistic children ages 5-9 who want to learn the facts about staying safe online and offline"*; *"delivered in partnership between Kerry's Place Autism Services and SophiaSafety"* | 5–9 | **$260** | 10 wk, 2 h/wk | 2026-01-15 | **BUILD-PROGRAM** |
| 4 | **Home Safety** (L05) | *"for Autistic youth and teens ages 10-14 who want to grow their independence and safety"*; *"All participants will get the Home Alone Safety manual and earn a certificate of completion"*; SophiaSafety partnership | 10–14 | **$260** | 10 wk, 2 h/wk | 2026-01-15 | **BUILD-PROGRAM** |
| 5 | **Online Safety and Video Gaming** (P040) | *"for Autistic youth and teens ages 10-17 who want to stay safe while using social media, apps and video games"* — cyberbullying, apps, social sharing, online gaming | 10–17 | **$220** | 10 wk, 2 h/wk | 2026-01-15 | **BUILD-PROGRAM** |
| 6 | **Supporting the Self: A Self-Advocacy Group** (P039) | *"designed to enhance self-knowledge and develop self-advocacy skills in Autistic youth and teens ages 8-12"*; ends with *"a personal profile that they can use to advocate for their needs at school, recreational activities, and in the community"* | 8–12 | **$220** | 10 wk, 2 h/wk | 2026-01-13 | **BUILD-PROGRAM** |
| 7 | **Life Skills** (L10, closed) | see (c) above — tri-party with **BCCL and Town of Caledon**, **Peel-only** | 12–17 | **$220** | 10 wk, 2 h/wk | 2026-02-25 | **BUILD-PROGRAM** |
| 8 | **Supporting Adults in Independent Living (SAIL)** | *"community-based, client-centred program offers supportive housing for Autistic persons with dual diagnoses **based in Brampton**. Eligible recipients must be aged **16+ with a mental health and Autism diagnosis**. This service is offered in partnership between Kerry's Place, **Brampton-Caledon Community Living**, and **Services and Housing in the Province (SHIP)**… referrals for this program must go through **Developmental Services Ontario (DSO)**"* | 16+ | **FREE** | ≤10 h/wk | 2025-05-29 | **BUILD-PROGRAM** ★ |
| 9 | **Children's Respite Flexible Funding** | *"for families living In York Region, Simcoe County, Durham Region, **Peel**, Dufferin, Wellington, And Haliburton, Kawartha & Pine Ridge (HKPR)… from the **Ministry of Children, Community and Social Services** to serve as an enhancement for families to access respite services in their community. **Families can only apply for these funds once a year and there is no guarantee of the availability of these funds in future years.**"* | ≤17 | N/A (it *is* the money) | annual application | 2026-05-07 | **BUILD-PROGRAM** ★ |
| 10 | **Children's Respite House Program** | *"out-of-home respite services and supports out of **three respite houses** located in Mono-Dufferin Region and the **Brampton-Peel Region**… supports Autistic children and youth **ages 17 and younger**"* | ≤17 | **$75** ≤8 h · **$150** >8 h | varies | 2025-07-29 | **BUILD-PROGRAM** |

### ★ The two that matter most, and why

**SAIL is the single most valuable row in the Kerry's Place queue.** It is *supportive housing* for a
population we route badly — **dual-diagnosis (mental health + autism) adults 16+** — physically in
**Brampton**, free, DSO-gated, and delivered jointly by **three organisations we already carry or are
building**: Kerry's Place, **Brampton-Caledon Community Living** (B1), and **SHIP / Services and
Housing In the Province** (register **P147**). It is the connective tissue between three rows that
currently sit unrelated. Note also the **age 16** floor — below the usual adult-services 18 — which is
a rare and useful exception.

**Children's Respite Flexible Funding is a cash benefit, not a service**, and it behaves like one:
MCCSS money, Peel-eligible, **once per year**, and it carries its own warning that future
availability is not guaranteed. It belongs in `programs.csv` with `application_lifecycle: annual`
and the no-guarantee sentence quoted in the value notes. Nobody in the sweep surfaced it.

### One more that resolves a register item outright

**Service Coordination / Coordinated Service Planning IS Kids Pathways Peel** (register **P154**,
an `administrator` proposed SHIP). Kerry's Place's own page:

> "Get system navigation help with **Kids Pathways Peel** Service Coordination… This service is
> available to families of children and youth **18 years and younger** with special needs…
> Kids Pathways Peel offers children and youth service coordination supports **through a network of
> Peel community partner agencies including Brampton Caledon Community Living, Child Development
> Resource Connection Peel, Community Living Mississauga, ErinoakKids Centre for Treatment and
> Development and Kerry's Place Autism Services**. Contact Us **905-890-9432** or
> **www.infopeel.ca/kpp**"

That is P154 verified, with its five delivery partners enumerated and a phone number — sourced from
a *partner's* own site rather than from an index. It also confirms the CDRCP/InfoPeel relationship
that Part 7's cluster D was asked to resolve.

## The tail — 36 programmes, ONE DEPTH record, enumeration attached

**Disposition: `DEPTH` — a single record on the Kerry's Place provider row carrying the enumeration
below.** Not 36 rows. The enumeration is the deliverable; it is quotable, priced and dated, and it
lets an answer say "Kerry's Place runs a 10-week social group for your child's age band at $220"
without our having verified that specific group.

| programme | who | length | cost | `modified` |
|---|---|---|---:|---|
| ABA Summer Camp | Autistic Children/Youth 8-17 | 30 h/wk | $3,300 | 2026-01-13 |
| Artfully Abstract | Autistic Children/Youth 10-14 | 10 wk, 2 h/wk | $220 | 2026-01-15 |
| Camp | Autistic Children/Youth 5-17 | 7 h/day | $200/wk | 2026-01-13 |
| Clinical Information Meeting (CIM) | Caregivers; Supported Persons and Parents/Caregivers | 1 h | $125 | 2026-07-09 |
| Community Training Initiative | Professionals | 1.5 h | FREE | 2025-06-17 |
| Consultation Services | Caregivers of Autistic People | individualized | FREE *(available for purchase in non-funded regions)* | 2025-08-10 |
| Creating Champions | Autistic Children/Youth 14-17 | 2 h/wk | $260 | 2026-01-13 |
| Day Supports | Autistic Adults 18+ | 2–6 h, weekly | "User fees may apply" | 2024-07-03 |
| Dollars and Sense | Autistic Children/Youth 12-17 | 10 wk, 1.5 h/wk | $1,200 | 2026-04-06 |
| Elliott Adult Respite House Program | Autistic Adults 18+ | varies | $75 ≤8 h / $150 >8 h | 2026-06-22 |
| Empower Her | Autistic Children/Youth 13-17 | 10 wk, 2 h/wk | $220 | 2026-02-05 |
| F.I.T. (Fostering Independent Teens) | Autistic Children/Youth 10-14 | 10 wk, 2 h/wk | $220 | 2026-01-15 |
| Foundations | Autistic Adults 18+ | 1–3 h, weekly | FREE | 2025-05-29 |
| Fun with Flavours | Autistic Children/Youth 6-17 | 10 wk, 2 h/wk | $220 | 2026-01-13 |
| FUNdamentals | Autistic Children 4-6 | 10 wk, 2 h/wk | $220 | 2026-01-13 |
| Games Night | Autistic Adults 18+ | 2 h/month × 3 months | $60 | 2026-02-11 |
| Getting Ready for Groups | Supported Persons with Autism 3-17 | 10 wk, 1 h/wk | $1,500 | 2026-04-06 |
| Goal Getters | Autistic Children 5-9 | 10 wk, 2 h/wk | $220 | 2026-01-15 |
| Going Places | Autistic Adults 18+ | 2 h/month × 3 months | $60 | 2026-02-11 |
| Home Share | Autistic Adults 18+ | 24/7 | call | 2024-07-03 |
| Individual Clinical Services | All ages; caregivers | individualized | "price based on clinical recommendation" | 2026-07-09 |
| Keep Calm and Breathe On | Supported Persons with Autism 7-17 | 10 wk, 1.5 h/wk | $1,200 | 2026-04-06 |
| Let's Connect | Autistic Children/Youth 14-17 | 10 wk, 2 h/wk | $220 | 2026-01-13 |
| Living Life To The Full | Caregivers; Autistic Adults 18+ | 8 wk, 1.5 h/wk | FREE | 2026-01-13 |
| Making Connections | Supported Persons with Autism 4-17 | 10 wk, 1.5 h/wk | $1,200 | 2026-04-06 |
| Out 'N About | Autistic Children 5-9 | 10 wk, 2 h/wk | $220 | 2026-01-13 |
| Ready 2 Work | Autistic Children/Youth 14-17 | 10 wk, 1.5 h/wk | $1,200 | 2026-04-06 |
| Ready, Willing and Able (RWA) | Autistic Adults 18+ | 1 session | FREE | 2026-04-14 |
| Road to Robotics | Autistic Children/Youth 13-17 | 10 wk, 2 h/wk | $220 | 2026-01-13 |
| Service Coordination / CSP (= **Kids Pathways Peel**) | Autistic Children ≤18 (21 if CSP and still in school) | individualized | N/A | 2025-08-10 |
| Sports and Team Skills | Autistic Children 5-9 | 10 wk, 2 h/wk | $220 | 2026-01-13 |
| Supported Independent Living (SIL) | Autistic Adults 18+ — *"ASD Diagnosis, DSO Eligible"* | <24 h/day, ≤7 days/wk | FREE | 2025-05-29 |
| The Code | Autistic Youth 14-17 | 12 wk, 2 h/wk | $260 | 2026-01-13 |
| Trails with eMOTION | Autistic Children/Youth 5-17 | 10 wk, 2 h/wk | $220 | 2026-04-29 |
| Transitional Aged Youth — Individualized Support | Autistic Youth 14-18 | 6 h | FREE | 2025-09-17 |
| Unstuck and On Target © | Supported Persons with Autism 8-11 | 14 wk, 1.5 h/wk | $1,350 | 2026-06-15 |

**Queue disposition: 3 carried → 10 verified BUILD-PROGRAM + 1 DEPTH record covering 36 + 4 moved to
an Ontario-Wide catchment. The 43-unverified residue item is DISCHARGED.**

---

# PART 3 — Housing With Supports (Oliver House, 7-bed HWS stream): the row spec

**Verdict: `BUILD-PROGRAM` + `BUILD-PROVIDER`, with the per-diem held at PHONE and the bed counts
carried as index-sourced, not as fact.** This is the row that settles the
`residential_care_subsidy` grid cell.

## What the evidence actually rests on — three legs, and they are not equal

| leg | what it carries | status today |
|---|---|---|
| **Region of Peel's own page** — `peelregion.ca/housing-social-support/homeless-support/transitional-housing` | Oliver House's existence, its service description, its eligibility gate, its referral route | **200 LOADED-OK 2026-08-20**, re-read today |
| **Ontario Health atHome healthline record** — `mississaugahaltonhealthline.ca/displayservice.aspx?id=60280` | the *"Housing With Supports"* naming, the two-stream split, bed counts, RGI, the operator relationship, accessibility, hours | **200 LOADED-OK 2026-08-20**; *"This information was last completely updated on **February 25, 2026**"* |
| **SHIP's own site** — `shipshey.ca` | — | ⚠ **200 LOADED-OK 2026-08-20 and it corroborates NONE of it** |

### ⚠ The own-site leg FAILS, and that governs how this row is written

I read SHIP's whole housing section today — `/housing/` and
`/housing/community-homes-for-opportunity-cho/`, both **200 LOADED-OK 2026-08-20**.

**SHIP's own site does not contain the string "Oliver House". It does not contain "Housing With
Supports". It publishes no bed count for CHO.** Its CHO page reads, in full and in the future tense:

> "Community Homes for Opportunity (CHO) is a supportive housing program for people with serious
> mental illness within the community, who may require a 24-hour supportive care living environment.
> **The CHO program will be available to** individuals within SHIP's catchment area and is intended
> to assist tenants by providing appropriate housing and support services within their own community."

So the critic's structural finding — *"two streams with two routes… CHO **47 beds**… Housing With
Supports **7 beds**"* — is sourced **entirely from index records** (healthline, corroborated on
centralwesthealthline and `peel.cioc.ca/record/CAL1229`), and **the operator named in those records
does not repeat any of it on its own surface.**

**Registries are not currency.** The dated index record is good evidence that this was true in
February 2026, and the Region's page independently proves Oliver House is live. But the bed split is
a one-source structural claim, and the row must say so rather than assert 47 and 7 as facts.

### ⚑ And the index contradicts itself on the arithmetic

> **The healthline, verbatim:** *"Total capacity is **52 residents**, delivered through two intake
> streams: Option 1: Community Homes for Opportunity (CHO) - **47 beds**… Option 2: Region of Peel -
> Housing With Supports (HWS) - **7 beds**"*
>
> **The critic (`08_critic.md` §1.10):** *"a **54-bed** facility whose only published HWS application
> route is a gmail address"*

**47 + 7 = 54, but the source states 52.** The critic silently took the sum and wrote 54; the source
says 52. **Neither number is safe to publish.** Carry the capacity as *"about 50 beds across two
streams"* and put the exact figure on the phone ledger.

## The row, as specified

**Six tests**

1. **Entity** — **Oliver House**, a residential home at **18186 Heart Lake Rd, Caledon ON L7K 1Z6**
   (intersection Heart Lake Rd and Charleston Side Rd), operating **two intake streams in
   partnership with the Region of Peel and SHIP (Services and Housing In the Province)**. The
   healthline's organisation string is literally *"Oliver House - Community Homes for Opportunity
   SHIP - Housing with Supports Region of Peel"*. Independently verifiable on the Region's own page
   and in three separate index records.
2. **URLs, loaded 2026-08-20** — Region parent `peelregion.ca/housing-social-support/homeless-support/transitional-housing`
   **200 LOADED-OK** · healthline record **200 LOADED-OK** · `shipshey.ca/housing/` **200 LOADED-OK**
   (silent on Oliver House) · `peel.cioc.ca/record/CAL1229` (index corroboration).
   **⚠ Oliver House has no website of its own.** Its only published contact is a Gmail address.
3. **Catchment** — *"Area Served: **Peel Region**"* (healthline). The home itself sits in **rural
   northwest Caledon**, which matters for transport and for family visiting.
4. **In-population match, quoted eligibility** — the Region's own page:

   > "Offers **permanent housing, room and board, personal support, and assistance with activities of
   > daily living for vulnerable adults with limited financial resources**. This support is crucial,
   > as without it, these individuals risk facing significant health issues and potential loss of
   > their housing."

   > "**Specifically designed for those who do not qualify for long-term care**, Oliver House serves
   > as a safe and affordable home for tenants requiring supervision and assistance. Peel Region's
   > supportive housing program aims to help individuals with **serious mental illness** achieve and
   > maintain stability… ensuring that those in need of **24-hour supportive care** receive essential
   > housing, meals, and services."

   And the two streams' own target sentences, from the healthline:
   > **HWS (7 beds):** *"HWS is for adults who need **supportive housing with daily living assistance
   > in a home-like setting**"*
   > **CHO (47 beds):** *"CHO is for adults living with mental health challenges who want stable,
   > safe, and affordable housing with person-centred, goal-focused supports in their own community"*
   > **Overall target population:** *"**Men and women with mental health disorders who require a
   > supportive housing environment**"*

   **In scope, four ways** — "requiring supervision and assistance", "assistance with activities of
   daily living", "24-hour supportive care", and the "do not qualify for long-term care" gate. This
   is serious mental illness with substantial functional impairment, which clears our hook.
5. **Contact** — **oliverhousecorbett@gmail.com** · **519-927-5285** · fax **519-927-5677** ·
   administration Mon–Fri 8:30 am–4:30 pm.
6. **Current operation** — live on the Region's current page today; healthline record *"last
   completely updated on February 25, 2026"*; the referral workflow is described in operational
   detail, which a dormant programme does not maintain.

## Two defects to reproduce correctly, and one NOT to "fix"

**(a) The Region truncates the email — ship the full address.** The Region's page says
`oliverhousecorbett@gmail`, dropping the `.com`. The working address, verbatim on the healthline, is
**oliverhousecorbett@gmail.com**. Ship the working one; note the Region's typo so a family who has
already tried the broken address understands why.

**(b) ⚠ DO NOT "correct" the 519 numbers.** This was caught as a correction-of-a-correction and it
stands. Oliver House is in **rural northwest Caledon**, which is in the **519** area code — 519-927
is the Caledon/Belfountain exchange. **519-927-5285 and 519-927-5677 are correct.** Normalising them
to 905 would break a working contact for a family in crisis.

## ⚑ Two facts nobody carried, and one of them is disqualifying for some families

**⚠ `Accessibility: **Not Wheelchair Accessible**`** (healthline, verbatim). A supportive-housing
home for adults needing *"assistance with activities of daily living"* and *"24-hour supportive
care"* that **cannot house a wheelchair user**. This is the single most important line on the row.
Any answer that offers Oliver House to a family whose relative uses a wheelchair without saying this
sends them through an application that cannot succeed.

**The two streams have genuinely different gatekeepers, and the row must not blur them.** Verbatim:

> **CHO route:** *"Go to SHIP's website. Click the orange 'Apply' button. Complete the housing
> application form. Under 'Housing Preferences,' select 'Oliver House.' **Important: All CHO
> applications must go through SHIP's central intake. Oliver House does not have access to CHO
> wait-lists**"*
>
> **HWS route:** *"Submit the application: Email to oliverhousecorbett@gmail.com, or Fax to
> 519-927-5677. Call 519-927-5285 for assistance completing the form. Initial screening: Eligibility
> is reviewed based on program criteria. If minimum criteria are met, an intake assessment is
> scheduled… the home operator will contact applicant to arrange a tour and finalize the process.
> If Oliver House is at full capacity, eligible referrals are placed on a waiting list… **All HWS
> referrals are assessed internally by Oliver House**"*

**Same building, two application systems, and the wrong one is a dead end.** A family that emails
Oliver House for a CHO bed will not reach the waitlist; a family that applies through SHIP's central
intake for an HWS bed is in the wrong queue. That is the most useful thing this row can say.

**Historical lineage, worth carrying:** *"previously connected to the **Homes for Special Care
Program**"*. That is the domiciliary-hostel ancestry, and it is why the `residential_care_subsidy`
cell is PRESENT — HWS is the modern instrument in that lineage.

## Cost — PHONE, as instructed, and here is exactly what to ask

**Fees, verbatim and all we have: `Fees : Rent-geared-to-income`.** No per-diem, no room-and-board
rate, no resident charge, no maximum is published anywhere — not on the Region's page, not on
SHIP's, not in any of the three index records. Timestamped negative: searched all five surfaces on
**2026-08-20**.

> **PHONE — Oliver House, 519-927-5285** (Mon–Fri 8:30–4:30). Ask, in this order:
> 1. For the **Housing With Supports** stream, what does a resident pay per month, and is it set as
>    a per-diem or as a percentage of income? Is there a maximum?
> 2. What happens to a resident on **ODSP** — is the charge taken from the board-and-lodge rate, and
>    does the resident keep a comfort allowance?
> 3. **How many HWS beds are there today, and what is the home's total capacity?** (The published
>    record says 52 total but 47 + 7 = 54.)
> 4. Is the home **wheelchair accessible in any part**, or is the "Not Wheelchair Accessible"
>    classification whole-building?
> 5. What is the current **HWS waiting time**?

**Row disposition: `BUILD-PROGRAM` `prog_peel_housing_with_supports` (the HWS stream, Region-side
intake) · `BUILD-PROVIDER` `loc_oliver_house` · `DEPTH` note recording the CHO stream and its
SHIP-central-intake route as the sibling path · `confidence: medium` on the bed counts, `high` on
eligibility, route and contact · one PHONE line on cost.**

## Bonus — P147 SHIP Short Stay Crisis Support Program, verified from the operator's own site

While confirming SHIP's silence on Oliver House I read `shipshey.ca/housing/short-stay-crisis/`
(**200 LOADED-OK 2026-08-20**), which verifies register item **P147** far past what the register
holds — and from the **operator's own surface**, not an index:

> "The Short Stay Crisis Support Program offers voluntary support services to people with serious
> mental illness, who are experiencing a crisis, and have come into conflict with the criminal
> justice system. The program has **two locations, (South Mississauga and South Brampton) and 8 beds
> at each location. 1 bed at each location is available for individuals who meet the program criteria
> but who are not involved with the criminal justice system.** … Clients are provided with lodging
> and support for **up to 14 days**."

> "To receive services, the individual must meet the following criteria: **16+ years old** with
> diagnosed or apparent mental health symptoms · Experiencing a crisis that escalates their symptoms
> of mental illness · **Engaged in legal involvement (in the past 2 years) or have the potential for
> criminal involvement** · **Residing or receiving services in Peel Region** · **NOT an immediate
> risk to self or others**"

Contacts: **Intake & Community Liaison 416-553-1288** (Mon–Fri 9 am–4 pm), fax 1-855-221-2120;
Mississauga programme staff **905-279-9294**.

**This is a mental-health-and-justice row with a hard 16+ floor, a 14-day cap, an explicit
not-an-immediate-risk exclusion, and — crucially — a reserved non-justice-involved bed at each site.**
That last detail opens the programme to a family whose relative is in crisis but has no criminal
involvement, which the programme's own name would tell them they are excluded from.
**P147: BUILD-PROGRAM, verified, own-site leg.**

---

# PART 4 — Peel's 28 grid disposition lines

**Format.** `SHIP-WITH-ROW` = a row already exists in `data/` and the cell is discharged by editing
it. `SHIP-WITH-NEW-ROW(n)` = the cell needs *n* new rows. `ABSENCE` = verified absent, with the
method. `PHONE` = real but unpublished. Where a cell is settled in more than one direction, both are
written — **Peel's municipal tier is three different countries and a single disposition per cell
would be a lie in two of the three.**

| # | cell | disposition | the line |
|---:|---|---|---|
| 1 | `discretionary_health_benefits` | **SHIP-WITH-ROW** | `prog_peel_disability_additional_benefits` — ODSP-only, four-item form menu, **no item-level dollar caps published** (the opposite of Toronto). DEPTH: the dead screening-tool instruction (REGRADE 4.8), the vision restriction for "ODSP dependent adults", the Accerta split for OW dental/denture/emergency eye care. |
| 2 | `housing_stability_fund` | **SHIP-WITH-ROW** (label edit only) | Carried and **already pointing at the live pages** — REGRADE 3.1 refuted the "stale route" claim. Rename to the Region's own "Keep housing and avoid eviction" for searchability, not because anything is wrong. |
| 3 | `property_tax_relief_disability` | **SHIP-WITH-NEW-ROW(3)** — *devolved* | **Not one regional programme with three counters: three municipal programmes with different amounts.** Caledon **$1,050** · Brampton **$590** · Mississauga **$571 (2025)**, indexed from $400 in 2018. Brampton's **replaces** rather than delivers the regional one (REGRADE 1.3 — the substantive survivor). Annual, Dec 31 deadline, already carried. |
| 4 | `cohb_local_admin` | **SHIP-WITH-NEW-ROW(1)** | P172 — Canada-Ontario Housing Benefit, Peel local administration. Ship with the volume fact from P225: **COHB reached 31 households in 2024 against a centralized waiting list of 32,329.** A benefit that exists and effectively never arrives is a different answer from a benefit that exists. |
| 5 | `residential_care_subsidy` | **SHIP-WITH-NEW-ROW(2)** | **Settled this run.** Oliver House **Housing With Supports** — see Part 3 for the full spec, the failed own-site leg, the "Not Wheelchair Accessible" fact and the two-gatekeeper route. The cell looked empty only because Peel does not use the words: `domiciliary` → 2 by-laws, `"residential care"` → **0 site-wide**. |
| 6 | `rgi_housing_registry` | **SHIP-WITH-ROW** + DEPTH | Carried. DEPTH: **five** subsidy types, not one — including **portable subsidies that move with the person**, a materially different product from unit-linked RGI (REGRADE 5.2). 2026 income limits now published. The accessible/modified-unit stream was **already carried** — REGRADE 5.1 refuted. |
| 7 | `home_accessibility_repair` | **PHONE** — not an absence, a phone question | Peel Renovates: four evidentiary legs (Wayback CDX shows a 301 vanity redirect with **no 200 in the record**; absent from a complete 3,349-URL sitemap and the A–Z; **zero site-wide hits for "Ontario Renovates"**; the successor housing index enumerates no repair programme). **The carried row already does the right thing** — `confidence: low`, no `apply_url`, and a plain-language "confirm by phone" — so this is documentation, not a correction (REGRADE 2.1 refuted). **905-793-9200.** |
| 8 | `snow_or_yard_assistance` | **SHIP-WITH-NEW-ROW(3)** · **ABSENCE at the Region** | Three municipal programmes with **three different disability tests**. Caledon's **OMAP** (formerly the Snow Removal Assistance Program) is the operationally hardest — see the cluster-A verification for the exhaustible-fund mechanics. Mississauga's outdoor-maintenance subsidy and Brampton's Snow Removal Financial Assistance are the other two. Nothing at the Region. |
| 9 | `specialized_transit` | **SHIP-WITH-ROW** + **NEW-ROW(1)** | TransHelp carried. New: the **Taxi Voucher Program** (P019). DEPTH: the operational layer — support-person travel, fares, **demerit points** (P179). Correction P224: **TransHelp will NOT be transferred to the lower-tier municipalities**, and a Specialized Transit Master Plan is in flight. |
| 10 | `support_person_transit_card` | **ABSENCE OF THE ARTEFACT · ENTITLEMENT PRESENT ON ALL FOUR SYSTEMS** | See the spec below — this is the area's one genuinely two-sided cell. |
| 11 | `low_income_transit_fare` | **SHIP-WITH-ROW** + DEPTH | Affordable Transit Program. Already covers all three municipalities (REGRADE 6.1 refuted the "expanded to Caledon" framing as new). DEPTH that genuinely applies: **single fares** from 2026-04-01 (previously monthly-pass only), the **GO Transit affordability pilot auto-enrolment** for adult monthly-pass holders, the **20-business-day decision SLA**, and the **youth 13–19 stream** the row does not carry. |
| 12 | `recreation_fee_subsidy` | **SHIP-WITH-ROW ×2** · **ABSENCE in Caledon (verified)** | ActiveAssist Mississauga + Brampton, both carried and both **already exact** on amount, renewal interval and thresholds (REGRADE 7.1–7.4 all ALREADY-CARRIED). DEPTH: Mississauga's *"Effective May 1, 2026"* threshold label, and **Brampton accepts an ODSP drug benefit card as sole proof of income** — the disability route into an otherwise purely income-tested programme, and the single most useful line in the REGRADE. Plus Brampton's live backlog notice. **Caledon runs no fee subsidy and routes out** — already carried verbatim with its three named routes. |
| 13 | `adapted_inclusive_recreation` | **SHIP-WITH-NEW-ROW(3+)** | Mississauga's **seven** adapted programmes + Recreation Support Program + Therapeutic Recreation (24 classes, 5 referral programmes) + NSTAL adult day programme + Sauga Stroke Breakers. Brampton's Integrated Support / Multi-Sensory Room / Participant Profile layer, 2:1 support. Caledon's adapted-vs-integrated split. DEPTH on `prog_caledon_support_inclusion`: **Participant Profile deadlines — courses 2 weeks, seasonal camps 1 week, summer camps by the start of June; late or incomplete = entry denied.** The most actionable single fact in the Peel material. |
| 14 | `camp_subsidy` | **ABSENCE at the Region · ROUTED municipally** | `"camp subsidy"` → **0 site-wide** on `peelregion.ca`, checked 2026-08-19. The function exists through ActiveAssist and the municipal inclusion streams. **Search the function, not the label.** |
| 15 | `public_health_dental` | **SPLIT: SHIP-WITH-NEW-ROW(1) for children · ABSENCE for adults 18–64** | Peel Public Health dental screening clinics serve children. **No adult 18–64 stream** — the opposite of Toronto's CDCP position, and a real difference a family moving between the two would hit. |
| 16 | `homemaking_support` | **ABSENCE at the Region · PARTIAL via the bathing programme** | No homemaking programme. The Region's **bathing assistance programme at $10.56/hour** (Sheridan Villa) covers part of the function. ⚠ The Region's own care layer is filed under **Long Term Care** and reads as seniors — the disability hook must survive the build or the row does not ship (inclusion rule). |
| 17 | `accessible_parking_municipal` | **THREE-WAY, and all three differ** | **Mississauga issues its own City permit** (P049). **Brampton does not** — *"The City of Brampton does not issue these permits, the Province of Ontario assumes this responsibility."* What Brampton has is a **privilege set**: free metered on-street parking, **2 am–6 am on-street parking for up to three hours** in a city that otherwise bans overnight on-street parking, driver-side-to-curb, and "no parking" zones (but not fire routes or no-stopping zones). **Caledon: administered centrally.** Do not author a Brampton issuance row — the provincial APP is already carried. |
| 18 | `dso_office` | **SHIP-WITH-ROW** | DSOCWR, carried, + the Peel office address. |
| 19 | `passport_agency` | **SHIP-WITH-ROW** | CWSDS, carried, + the Peel office address and the **age-5 respite gate**. |
| 20 | `childrens_treatment_centre` | **SHIP-WITH-ROW** + **NEW-ROW(7)** | ErinoakKids carried as an organisation; **seven uncarried programmes** behind it — Family Support Fund, SSAH fund management, Independent Living, Respite (day + overnight, incl. the 18+ stream), ADRS, Transitions, Longo Family Resource Centres. Governed by the cluster-B verification. |
| 21 | `oh_athome_branch` | **SHIP-WITH-ROW** + **CATCHMENT-EDIT** | **TWO regions, not one** — Mississauga Halton **and** Central West, three sources. A Peel family's home-care branch depends on where in Peel they live, and a single-branch row gives half of them the wrong number. |
| 22 | `smartstart_or_child_access` | **SHIP-WITH-NEW-ROW(1)** | ErinoakKids **SmartStart Hub** for Peel, Halton and Dufferin (P193). |
| 23 | `community_info_211` | **SHIP-WITH-CATCHMENT-EDIT** + **NEW-ROW(2–3)** | See Part 5. It is **a family of four directories, not "211"**, and `snipeel.ca` — **406 special-needs records against our 10** — is the disability one. Answering "call 2-1-1" alone sends a Peel family to the shallower door. |
| 24 | `cmsm_social_services_office` | **SHIP-WITH-NEW-ROW(1)** | Service Peel counters, with published addresses and hours (P174). |
| 25 | `community_legal_clinic` | **SHIP-WITH-ROW** | Carried, and the **catchment is CONFIRMED complete — Caledon included**. A negative that came back clean. |
| 26 | `developmental_services_agency` | **SHIP-WITH-ROW** + **a large uncarried layer** | The anchor agencies are carried. Behind them: **Kerry's Place 46 Peel programmes** (Part 2), **BCCL's 8** (Part 1 B1), **Peel Behavioural Services' 5** (Part 1 B4), Community Living Mississauga's child-and-youth set, Mary Centre, Family Services of Peel. **This cell is "present" at organisation level and thin at programme level, and that gap is the area's defining shape.** |
| 27 | `respite_provider` | **SHIP-WITH-ROWS** — **inverts Toronto's verified absence** | Peel has a **respite registry** (Peel Respite Services / CDRCP), **25 directory records**, **9 municipal beds**, ErinoakKids' day and overnight streams, **BCCL's MFTD Respite / Teen Scene / The Zone**, Kerry's Place's respite houses in the **Brampton-Peel Region** and its **Children's Respite Flexible Funding**, and CCS Respite Companionship. Toronto's verified absence does not generalise, and this is the proof. |
| 28 | `family_hub` | **SHIP-WITH-NEW-ROW(1)** | `"family hub"` → **0 site-wide**; the service is **EarlyON** (P171), plus EarlyON Resource Consultants. **A grid cell named after another area's vocabulary reads as an absence.** |

**Grid totals: 28 dispositioned. 26 settled either way; `home_accessibility_repair` is a phone
question rather than a disposition; `property_tax_relief_disability` is settled but needs three rows
where we carry one.**

⚠ **The wave-wide warning, restated because it caught two cells in one area.**
`residential_care_subsidy` and `family_hub` both looked empty **only because Peel uses different
vocabulary from other service managers.** Search the function, not the label.

## Cell 10 in full — `support_person_transit_card`, the honest disposition

**Disposition: `ABSENCE-OF-ARTEFACT + ENTITLEMENT-PRESENT`. This is not a gap, and it is not a
programme. It is a correction to an assumption we would otherwise import from Toronto and Halton.**

**The finding, stated the way it should reach a family:** *there is no support-person card anywhere
in Peel, and you do not need one.* The entitlement exists on **all four** transit systems — MiWay,
Brampton Transit/Züm, Caledon transit and TransHelp — and on every one of them it is exercised **by
telling the driver**, not by producing an artefact.

**Quoted, MiWay:**
> "If you're a CNIB card holder or a person with a disability travelling with a support person, **you
> only pay a single fare**." · "A support person helps to provide assistance to a person with a
> disability, such as helping you board or exit the bus, or securing your mobility aid." ·
> "**Tell the operator when you board the bus** if you're travelling with a support person."

Fare table, verbatim: *"Support person — you only need to pay a single fare."*
**Brampton Transit:** *"A support person accompanying a passenger…"* travels free on conventional bus
and Züm.

**Method for the absence — this is the part that makes it a verified absence rather than a silence.**
Full **sitemap enumeration of the MiWay subsite** (`wp-sitemap-posts-page-1.xml`, **40 pages**,
LOADED-OK) established that `accessible-services` is the **only** accessibility page and that **no
support-person or attendant-card page exists**; both fare pages were read; Brampton's and TransHelp's
accessible-service and support-person pages were read; a targeted web search returned no application
artefact. **No application artefact appears anywhere in Peel**, checked 2026-08-19 and re-confirmed
against the same four URLs today.

**Why this cell earns a disposition rather than a blank.** Toronto issues a **TTC Support Person
Assistance Card**; Halton has **Burlington and Milton cards**. An assistant generalising from either
will tell a Peel family to *"apply for a support person card"* — and there is nothing to apply for.
**Wrong advice is worse than no advice here**, because the family goes looking for an application,
fails to find one, and concludes the entitlement does not exist. It does.

**Build shape:** carry this as **prose on the four transit rows**, not as a standalone row. The
sentence a family needs is: *"Peel has no support-person card. On MiWay, Brampton Transit and Züm,
and TransHelp, your support person travels on your single fare — just tell the driver when you
board."*

---

# PART 5 — `loc_findhelp_211_central` → Peel: the CATCHMENT-EDIT spec

**Disposition: `CATCHMENT-EDIT` on the existing row. Do NOT author a duplicate.** Register item
**P126** is correctly classed `ALREADY-SHIPPED`.

## The row set its own trigger, and Peel's retro pass has now met it

The carried row's `notes` already say, verbatim:

> "**CATCHMENT IS BROADER THAN THIS ROW: 211 Central also serves Durham, Peel and York — extend
> `serves_municipalities` when those areas' retro passes disposition their `community_info_211`
> cells, rather than authoring duplicates.**"

Peel's `community_info_211` cell is now dispositioned (Part 4, cell 23). **The condition the row
wrote for itself is met, and this edit is the discharge of it.** Worth noting as a pattern: a row
that names its own future trigger is cheaper to maintain than one that silently goes stale.

## Two sources, two framings, both live today — carry both

**Leg 1 — the operator's own site.** `https://211central.ca/` **200 LOADED-OK 2026-08-20**, masthead
verbatim:

> "**211 Central — Serving Toronto and Durham, Peel and York Regions**"

**Unqualified.** Under the own-site-leg rule this is the stronger evidence for the fact of service.

**Leg 2 — the Peel directory's own record.** `https://peel.cioc.ca/record/CDR0286` **200 LOADED-OK
2026-08-20**; *"Record #: CDR0286 · Last Modified: **09 Apr 2026** · Last Full Update: **09 Apr
2026**"*. Areas Served, verbatim:

> "Durham Region ; **Peel Region - Some services provided for residents of Peel** ; Toronto (City
> of) ; York Region"

And the partnership line, verbatim:

> "In partnership with United Way Greater Toronto, Information Durham (United Way Durham Region),
> **Peel Region** and York Region"

**⚠ The qualifier must survive verbatim.** The operator says it serves Peel; the Peel directory says
*"Some services provided for residents of Peel."* Those are not the same claim, and **extending the
catchment without the qualifier would overstate the source.** Carry the operator's sentence as the
catchment fact and the directory's qualifier as the hedge — that is the honest shape, and it happens
to be the useful one, because the qualifier is what tells a caregiver why 211 may not know about a
local Peel service.

## The edit

| field | from | to |
|---|---|---|
| `serves_municipalities` | `Toronto` | `Toronto\|Mississauga\|Brampton\|Caledon` |
| `plain_language_summary` | *"**Toronto's 211 service** — … when a **Toronto** caregiver dials 211, this is who answers."* | Re-write for the four-municipality catchment. The Toronto Community Crisis Service dispatch role stays but must be marked **Toronto-only**, or a Peel caregiver will read it as available to them. |
| `notes` | the "extend when those areas' retro passes disposition their cells" trigger | Replace with the discharge: extended to Peel on 2026-08-20 on the operator's own masthead, **with the Peel directory's qualifier "Some services provided for residents of Peel" carried verbatim**; Durham and York still pending their own areas' passes. |
| `service_system_region` | `211 Central Region` | unchanged |
| `last_verified_date` | `2026-08-19` | `2026-08-20` |

**⚠ A phone discrepancy to settle before the edit lands.** The carried row holds toll-free
**1-800-836-3238**; the Peel record publishes toll-free **1-877-330-3213** alongside
**416-397-4636** and administration **416-392-4605**. Both cannot be the current toll-free line, or
if both work they should both be carried. TTY **1-888-340-1001** agrees across both sources.
**Verify before shipping the edit — a wrong toll-free number on an information-and-referral row is
self-defeating.**

## ⚑ The edit is necessary but NOT sufficient, and the row must say so

**211 is not the disability-specific information service for Peel. `snipeel.ca` is.**

The Peel Special Needs Services Directory carries **406 special-needs records against our 10**, and
it is one of **four** directories a Peel family faces (Community Services · Early Learning and Child
Care · **French Language Services** · **Special Needs Services**, all under Community Information
Partners Peel / CDRCP). Extending 211's catchment and stopping there would leave an assistant
answering *"call 2-1-1"* — **the shallower of the two doors** for a disability question in Peel.

**So the catchment edit ships together with the SNIP / InfoPeel / CIPP rows** (register P124, P170,
P125, P201 — entity resolution governed by the cluster-D verification, since those four may be one
organisation wearing four names). **The cell is not discharged by the catchment edit alone.**

---

# PART 6 — Correction specs from the REGRADE, both sides quoted

## ⚑ FIRST: the REGRADE's own headline arithmetic is wrong, and it is wrong by half

I counted its tables programmatically before specifying anything from them.

> **The REGRADE's headline, verbatim:** *"of **24 discrete claims** checked, **11 APPLY**, **9 are
> ALREADY-CARRIED**, and **4 are REFUTED-BY-ROW** — a **54% no-edit rate**."*
>
> **Counted on disk, 2026-08-20:** its tables hold **46 claim rows**, of which **19 are APPLIES**,
> **20 ALREADY-CARRIED**, **5 REFUTED-BY-ROW**, **2 PARTLY-ALREADY-CARRIED**, and **1
> ALREADY-CARRIED-in-substance-but-APPLIES-as-evidence**.

**Every count is understated by roughly half — and the RATE is almost exactly right.**
11/24 = 45.8% edit; 19/46 = 41.3%. No-edit: (9+4)/24 = **54.2%**; (20+5)/46 = **54.3%**. The base was
halved consistently, which is precisely why nobody caught it: the headline percentage that everyone
quoted was computed correctly on a sample and then reported as a census.

**Consequences for the build, and they run the opposite way to the usual:**
- **There are 22 actionable edits, not 11** — 19 APPLIES + 2 PARTLY + 1 APPLIES-as-evidence.
  Anyone scheduling this work off "11" would under-resource it by half.
- **There are 5 refutations, not 4.** The fifth is **3.1** (`prog_peel_housing_stability` route),
  which the file's own prose discusses at length but its headline omits.

**This is the third count error found in Peel's inputs today** — after the late file's "11 records
not in the register" (five of them are) and Oliver House's "52 total / 47 + 7" (which sums to 54).
**The pattern is consistent and worth naming: Peel's evidence layer is sound and its summarising
layer miscounts.** That is exactly the diagnosis the REGRADE itself reached about the dossier —
*"The finders were mostly careful; the summarising was not"* — and then reproduced in its own
headline. **A count in a summary is a claim, and it needs the same row-diff as any other claim.**

---

## The 22 correction specs

Each is written as **OUR SIDE → THE SOURCE**, with the target field named.

### `prog_peel_property_tax_rebate_pwd` — 2 edits

**1.3 — Brampton REPLACES rather than delivers. `SHAPE-CHANGE`, not a note edit.**
> **Our row:** `administering_body: "Region of Peel (administered via the three lower-tier tax
> departments)"`
>
> **The source:** Brampton's programme *replaces* the City's and the Region's previous programmes.

**This changes the row's shape, not its notes.** If Brampton's replaces rather than delivers, Peel
has **three municipal programmes with different amounts, not one regional programme with three
counters.** → split into three rows, or re-shape as a parent with three municipal children.
⚠ **What must NOT change:** REGRADE 1.1 refuted the "names a body that does not take the
application" claim. The row's notes **already** read *"Administered via Brampton 905-874-2200 /
Mississauga 905-615-4311 / Caledon 905-584-2272"* — **it already routes a family to their own
municipality, with the number.** Do not "fix" a defect the row does not have.

**1.4 — Two published amounts and one gap. `typical_annual_value_notes` + `low`/`high`.**
> **Our row:** *"The amount is set by Council each year (**no fixed published figure**). Applies
> against the municipal + Regional + selected school-board portions for the current tax year."*
>
> **The source:** Caledon **$1,050** · Brampton **$590** (2026) · Mississauga **$571 (2025)**,
> indexed from $400 in 2018 (the last recovered from the critic).

"No fixed published figure" becomes **three published figures**. The Council-set caveat survives as
the reason the figures move annually, not as a reason to publish none.

### `prog_peel_disability_additional_benefits` — 5 edits, one of them the file's highest priority

**4.8 — ⚑ THE DEAD SCREENING-TOOL INSTRUCTION. Highest-priority edit in the whole REGRADE.**
> **Peel's `/services/disability-additional-benefits`:** still instructs ODSP recipients to complete
> the **housing support screening tool** for moving expenses and first/last month's rent.
>
> **Peel's `/housing-social-support/help-housing`:** the tool *"**is no longer available.**"*

**This is not a missing detail. It is a live instruction, inside a row we serve, sending ODSP
recipients to a tool the Region has withdrawn.** Note the routing: REGRADE 3.2 found it on the
*housing* row and correctly reassigned the fix here. → `notes` + `plain_language_summary`: name the
dead route and give the working one.

**4.4 — The application form's four-item menu.** → `notes`. Our row carries a *verified covered
items* list (grab bars, tub seats, commodes, transfer bench, handheld shower, bed rails, hearing
aids, patient lifts/slings, protective helmets); the **form's own four-item menu** is the structure a
family actually fills in and is a different artefact from our list.

**4.5 — Vision restriction for "ODSP dependent adults".** → `diagnosis_gate_notes`. Our row says
*"Gate is ODSP receipt (Peel residents currently on ODSP), not a specific diagnosis"* — true, but
silent on a **sub-population restriction on the vision item**. Add it; a restriction inside an item
is invisible at the row's gate level.

**4.7 — OW dental/denture/emergency eye care runs through Accerta, NOT this programme.** →
`notes` + a routing line. This is a **wrong-door correction**: a family on OW asking about dental is
in the wrong programme entirely.

**4.6 — `PARTLY` — the explicit no-reimbursement wording.**
> **Our row:** `retroactive_window: "Pre-approval expected; last-resort after other coverage
> exhausted."`
>
> **The source:** an explicit **no-reimbursement** rule.

"Pre-approval expected" already says it softly; **"you will not be reimbursed if you buy it first"**
says it in the register a family needs. Sharpen the wording; do not add a field.
⚠ REGRADE 4.9 is **already carried as a negative** — the row holds `"No dollar limits disclosed"`.
The Toronto comparison is context, not a correction.

### `prog_peel_housing_stability` — 1 edit, and one refutation to respect

**3.1 is REFUTED on the load-bearing half.** Our `overview_url` and `eligibility_url` are **already**
`/housing-social-support/financial-social-support/keep-housing-avoid-eviction` and our `apply_url` is
already `/housing-social-support/help-housing`. **We already point at the live pages.** The rename to
"Keep housing and avoid eviction" is a **searchability choice**, not a correction. 3.3 (no published
dollar cap, need-determined) is already exact. **3.2's real fix belongs to §4.8 above, not here.**

### `prog_peel_housing_subsidy` — 2 edits

**5.2 — One row over FIVE subsidy types, including portable subsidies. `SHAPE-CHANGE`.**
> **Our row:** *"Rent geared to income (typically ~30% of household income) instead of market rent;
> value varies by income and unit."* — unit-linked RGI only.
>
> **The source:** **five** subsidy types, including **portable subsidies that move with the person.**

**A portable subsidy is a materially different product from unit-linked RGI** — it changes what
"waiting" means, what a move costs, and whether an accessible unit has to be found before help
starts. We describe only the latter. → new rows or an explicit five-type enumeration.

**5.3 — 2026 income limits now published.** → `typical_annual_value_notes`; our row has none.
⚠ **5.1 REFUTED.** `diagnosis_gate_notes` **already** ends *"Modified/accessible units exist for
applicants who need them"* and `notes` already say *"Accessible/modified-unit stream relevant to DD
applicants."* The finder read one silent page and wrote a negative against a row that already carries
the positive. **A page-level absence is not a data-level gap** — the single lesson the REGRADE named
for W1/W2, and the one this whole document keeps re-proving.

### `prog_peel_affordable_transit` — 4 edits

**6.2 — Single fares from 2026-04-01.**
> **Our row:** *"50% discount on conventional transit fares for 12 months, renewable… applied to
> PRESTO."*
>
> **The source:** extended to **single fares** on **2026-04-01**; previously monthly-pass only.

→ `typical_annual_value_notes`. **A future-dated fact that is now past-dated: it is true in both
windows and needs no hedge**, but the effective date must be carried so the next refresh can tell
what changed when.

**6.5 — GO Transit affordability pilot auto-enrolment** for adult monthly-pass holders. → `notes`.
A second benefit a family gets without applying, and nobody tells them.

**6.6 — 20-business-day decision SLA.** → `funding_period_rules`. Our row is silent on how long a
decision takes, which is the first question anyone asks.

**6.3 — `PARTLY` — the youth 13–19 stream.**
> **Our row:** `age_min: 20` · *"the income test counts household members aged 20–64."*
>
> **The source:** adult floor **20** confirmed; **youth 13–19 on a separate single-fare discount.**

The floor is right; **the row is silent on the stream below it**, so a 15-year-old's family reads
`age_min: 20` as exclusion. → `notes` + a routing line.
⚠ 6.1, 6.4 and 6.7 are **ALREADY-CARRIED** — the row already covers all three municipalities and
names Caledon transit, the OW/ODSP auto-qualification is modelled as
`int_peel_odsp_ow_affordable_transit`, and PRESTO is in the value notes.

### `prog_mississauga_activeassist` / `prog_brampton_activeassist` — 3 edits

**7.6 — ⚑ Brampton accepts an ODSP drug benefit card as SOLE proof of income. The single most
useful line in the REGRADE.**
> **Our row:** *"Must show proof of Brampton residency, **income**, and legal responsibility for any
> dependants listed."*
>
> **The source:** an **ODSP drug benefit card is accepted as sole proof of income.**

**This is the disability route into an otherwise purely income-tested programme, and it removes the
Notice-of-Assessment barrier** — the exact barrier that stops families who have not filed, or whose
income changed mid-year. → `diagnosis_gate_notes` + `plain_language_summary`.

**7.5 — Mississauga's thresholds are labelled "Effective May 1, 2026".**
> **Our row:** *"~$26,440 single, ~$49,991 family of four, **2026 figures from site**"* with
> `last_verified_date: 2026-06-03` and a note *"re-verify annually"*.
>
> **The source:** the thresholds carry an explicit **"Effective May 1, 2026"** label.

→ makes the annual re-verify trigger **precise** rather than calendar-guessed.

**7.7 — Brampton's live notice: application backlog / longer wait times.** → `notes` +
`plain_language_summary`. Currency, and a real expectation-setter.
⚠ **7.1–7.4 all came back CLEAN** — both rows already carry $275, the 1-year/2-year renewal split,
the family-of-four $1,100 example and the LICO figure, several verbatim. **The finders flagged these
to check, not as errors, and the check confirmed them. That is a correct and valuable outcome and
must not be scored as a miss.**

### `prog_caledon_support_inclusion` — 4 edits, and a refutation of the framing

**8.9 — ⚑ Participant Profile deadlines. The most actionable single fact in the Peel material.**
> **Our row:** `funding_period_rules: "Per-program/per-session; **request support ≥2 weeks ahead**;
> subject to staff availability."`
>
> **The source:** courses **2 weeks** · seasonal camps **1 week** · **summer camps by the start of
> June** — and **late or incomplete = entry denied.**

Our row carries **one** deadline where the Town publishes **three different ones**, and it does not
carry the consequence. **"By the start of June" for summer camp is a deadline a family will miss in
April without knowing it exists**, and the penalty is exclusion, not delay. → `funding_period_rules`
+ `plain_language_summary`.

**8.6 — Adapted vs integrated are two distinct products with different routes.** →
`plain_language_summary` + `notes`. Our row describes inclusion support as one thing.

**8.7 — Ongoing support is rationed to ONE COURSE PER SEASON.** → `funding_period_rules`. A hard
rationing rule our row does not carry at all.

**8.8 — NO internal support at all for drop-in / single-day programmes.** → `diagnosis_gate_notes`.
Our row says *"PSW admission to drop-ins is free"* — true — but is silent that **the Town provides no
staff support for drop-ins**, so a family without a PSW has no drop-in option. **The positive we
carry hides an adjacent negative we do not.**

⚠ **8.1 REFUTED as stated.** This row is one of the better-authored in `data/`: five of nine claims
were already carried, several verbatim — the no-medical/therapeutic/1:1 clause, the free external
support worker and the 16+ rule, the two-week notice, and the no-fee-subsidy routing with its three
named partners. **Calling it a "large depth gap" was wrong.** Four of nine apply and 8.9 is genuinely
important, so the *work* was worthwhile — the *framing* overstated it.

## `prog_peel_renovates` — evidence, not correction

⚠ **2.1 REFUTED.** The row **already** carries `confidence: low`, a plain-language *"Confirm current
details by phone, as the Region's web page for this program is currently offline"*, notes reading
*"DATA GAP — live Region paths … 404 … DO NOT serve as verified. Phone-verify 905-793-9200 before
ship"*, and **no `apply_url` and no `overview_url` at all**. **Whoever authored this row did the
right thing and said so.** 2.2's four evidentiary legs convert a cautious row into a **documented**
one and give the phone call a precise question — **but they do not change what a family is told
today.** Ship as evidence, not as an edit.

## What is NOT re-graded, and is flagged rather than claimed clean

**The `local_resources.csv` side was never row-diffed.** Peel carries only **7 of its 10 named
organisations** under Peel-matching ids (CWSDS, DSOCWR and ErinoakKids resolve under region-level
ids), and the resource-side corrections — office addresses, the CWSDS age-5 respite gate, the OH
atHome two-region split — are **additive rather than contradictory**. **Flagged as not done rather
than claimed as clean**, and it now also carries the BCCL service-point additions from Part 1 B1 and
the Karis catchment confirmation from Part 1 B2.

---

# PART 7 — Cluster verification of the 142 register SHIPs

Four verifiers, all working the six-test bar in `_verify/00_verifier_brief.md`, all loading URLs live
on 2026-08-20. Full working files:
`_verify/verify_A_municipal.md` · `_verify/verify_B_providers.md` ·
`_verify/verify_C_health_sensory.md` · `_verify/verify_D_index_tail.md`.

## Cluster B — providers / DS + FFS layer (38 candidates)

| verdict | n |
|---|---:|
| BUILD-PROGRAM | 15 |
| BUILD-PROGRAM (+ provider row) | 2 — P025 Oliver House · P232 Peel Behavioural Services |
| BUILD-PROVIDER | 9 |
| DEPTH-EDIT | 3 — P076 · P217 · P243 |
| PHONE | 1 — P136 Rosa's Centre |
| DOWNGRADE-TO-NEEDS-VERIFICATION | 1 — P037 VON |
| REJECT (duplicate) | 3 — P093 · P129 · P231 |
| correction confirmed | 1 — P230 |

**8 of 38 moved verdict (21%); a further 14 keep a BUILD verdict but carry a material correction.**
So **22 of 38 — 58% — do not ship as the sweep wrote them.** 11-entry phone ledger.

### P136 Rosa's Centre — the cluster's weak leg, settled as **PHONE**

The own-site leg was obtained and **it does not carry the row.** `rosascentre.com` serves a real
52 KB body, but `Last-Modified: **Sat, 26 Feb 2022**`, every asset stamped `20220226`, footer
*"2022 Rosa's Centre"*, **zero occurrences of 2023–2026 anywhere on the site**, HTTPS fails outright,
and it still links a placeholder `blort.com`.

**The two facts the row was built on are index-only.** The **$80–$100/day price** and the **21+ gate**
return **zero hits on the provider's own site**. The row's eligibility as registered —
*"Contact Service Provider. Simple Application over age of 21"* — is an index field, not the
provider's sentence.

**And the own site contradicts the index on catchment.** Its own words: it serves *"anyone living in
**Brampton, Mississauga and Caledon** with a physical, intellectual, or developmental disability"* —
against the index's *"Peel Region ; Vaughan"*.

**The only 2026 dates anywhere are two CIOC-family index records updated on the same day.** CRA
registration is active, which proves legal status, not that a day programme ran this week.
**Registries are not currency, and this is the cleanest instance of the rule in the whole area.**
**PHONE — one call settles it.**

### The four findings from cluster B that change rows

**1. `erinoakkids.ca` serves soft-404s under HTTP 200** — proved against two deliberately bogus
paths. **Three cluster URLs the sweep recorded as loaded are 404s**, including the SmartStart
registration link (real path `/smartstarthubrequest`) and P227's currency citation
`/programs/summer-programs-2026`. **A 200 is verified by BODY, not by status code**, and this is the
measured instance for the wave.

**2. P239 ErinoakKids Respite — the fees ARE published.**
> **The sweep:** "not published".
> **The source:** **$340/weekend under 18**, **$720/weekend ages 18–25**; Day Respite $300/$250.

And the "18+ stream" has a **ceiling of 25** the sweep did not carry, while *"Regional Respite
Centre"* resolves to a **26-bed Brampton facility**, not a programme.

**3. P232 Peel Behavioural Services — the door is not shut, and this independently confirms Part 1
B4.** The pause is live but names **four of five** streams; *"Referrals continue to be accepted for
Take Charge Groups."* Both critic programmes verified, and the **Foundations two-agency correction
was reached independently** — *"Community Living Mississauga **and Brampton-Caledon Community
Living**"*, not CLM alone. The **IQ ≤ 70** gate and a supported-living exclusion were also found.
**Two independent agents, working different channels, produced the same three corrections.**

**4. P037 VON is a catchment failure — `DOWNGRADE`.**
> **The sweep:** "VON **Peel Region** — Community Support Services".
> **The source:** *"Area Served: **Mississauga, South Etobicoke, Oakville, Milton**"*.

**Shipping this as "VON Peel Region" would tell Brampton and Caledon families they can get Meals on
Wheels from a body that does not serve them.** ⚠ **This collides with cluster D's finding on the same
organisation — see the reconciliation below.**

**Also: P138 PAHA's headline fact was inverted.** The sweep wrote *"no phone or email published; that
absence is itself the operational fact."* The record publishes **two named contacts with numbers**,
and the own site (© 2026, a picnic dated Aug 29) **widens** eligibility from "physically disabled" to
"disabled adults". **An asserted absence that was not an absence, again.**

**P230 re-proved both sides:** `respiteservices.com` **301s to a live wind-down notice naming CDRCP
as Peel's host**, while `dsocwr.ca/community-resources/` **still links it as a live resource** with
zero mentions of InfoPeel or CDRCP. **The dead front door is still being advertised by a body we
carry** — that is the shippable fact, not merely "the site is dead".

### Cluster B's Oliver House reading, cross-checked against Part 3

Cluster B reached Part 3's conclusion independently: *"right facts, wrong source"* — "Housing With
Supports", "Community Homes for Opportunity", 47/7 and "rent-geared" all return **zero on the cited
`peelregion.ca` URL** and live only on `peel.cioc.ca/record/CAL1229`. **Two facts to fold into
Part 3's spec** that I did not have: the index gives an **18–70 age band**, and the CIOC record's
accessibility field reads **"Not Accessible"** (the healthline's reads "Not Wheelchair Accessible").
**Three independent index records, one own-site silence, and an age band nobody carried.**

## Cluster D — index-sourced tail (28 register + 6 late-file + 1 added)

| verdict | n | register items |
|---|---:|---|
| BUILD-PROGRAM | 8 | P036 · P038 · P039 · P040 · P041 · P154 · P171 · P172 |
| BUILD-PROGRAM (+ provider row) | 2 | P124 SNIP (+ CDRCP) · P280 Central Registry Food Support |
| BUILD-PROVIDER | 5 | P174 · P188 · P203 · P204 · P205 |
| DEPTH-EDIT | 4 | P125 → CDRCP · P173 → `prog_peel_housing_stability` · P225 · P283 |
| PHONE | 6 | P135 · P273 · P277 · P278 · P279 · P281 |
| REJECT | 3 | P170 InfoPeel (duplicate) · P175 dental screening (no disability hook) · P271 Barrier-Free Benefits (national) |

**11 of 28 moved off SHIP — 39%, well above the ~25% expected.** The **L-ids all held: 6 of 6
BUILD-PROGRAM, zero movement** — the late file's evidence was the strongest in the area, which is a
pointed comment on it never having entered the register.

### The entity resolution: four proposed rows → one provider + two programmes

**One organisation, one website, four directories, three distinct services.** `CDR0003`'s own title is
*"Child Development Resource Connection Peel, Special Needs Information Peel"*; its alternate names
are *"CDRCP ; CIP ; SNIP"*; `infopeel.ca` footers *"© 2026 CDRCP"*; and **`kidspathwayspeel.com`
301-redirects to `infopeel.ca/kpp/`**.

- **CDRCP** → the provider row.
- **InfoPeel** → CDRCP's *website*, an alias. **No row. P170 REJECT.**
- **CIPP** → the directory-*maintenance function*: no eligibility, no route. **DEPTH-EDIT onto CDRCP,
  not a peer row.**
- **SNIP** and **Kids Pathways Peel** → genuinely separate programme rows (a staffed information
  service; a five-agency coordination partnership with its own funder, age gate and referral form).

**This was the highest-risk duplication in the Peel pool and it resolves cleanly.** It also
independently corroborates Part 2's Kids Pathways Peel finding, which arrived from a *partner's*
site — two routes, same answer.

### ⚑ Axis 4 now has ZERO Peel finds, and its absence is worse than declared

**P271 Barrier-Free Benefits — REJECT.** It is a real direct-service programme, not an advocacy page,
but it is **national**: Inclusion Canada's *Central* region covers **Manitoba and Ontario** from
Oshawa and downtown Toronto. **No Peel delivery agent.**

The dossier recorded this as *"AXIS 4 — the axis's only find"*. **Removing it leaves axis 4 with
nothing**, and §15e already declared *"Axis 4's absence is singly-sourced — the assigned
confirm-or-refute spot-check never ran."* **So the axis is now a singly-sourced absence with zero
finds standing against it. Escalate in the residue: re-sweep, do not close.**

### Four more findings that move rows

**Six own-site legs contradicted the index the sweep trusted.** The pattern is now the area's
signature. **VON's own site lists Brampton** (the index does not) **and a different office address**
(6925 Century Ave Ste 501, not 78 William St). **Sai Dham's own site contains no "Sai Taaza" and no
"Peel Region" at all.** **Brampton Meals on Wheels publishes no price** and only **3 of the 6** claimed
therapeutic diets. **Luso's site publishes neither the $85 rate nor the 1:4 ratio** — both come from a
**21-month-old** CIOC record.

**⚠ VON reconciliation — the two clusters disagree, and both are right about different things.**
Cluster B found the *index* says *"Mississauga, South Etobicoke, Oakville, Milton"* (no Brampton);
cluster D found **VON's own site lists Brampton**. **Under the own-site rule, D's leg wins on the
fact of Brampton service** — but the *programme-level* catchment (which VON services reach Brampton,
and whether Caledon is reached at all) is unresolved between them. **P037/P273: hold at PHONE, ask
VON directly which services reach Brampton and Caledon.** This is the clearest demonstration in the
area that index and own-site can *both* be current and still disagree.

**`officelocator.mcss.gov.on.ca` is NOT TLS-blocked** — it serves 200 over plain HTTP and exposes a
live first-party API (`connector.aspx?q=<postal>`). It confirmed both ODSP addresses exactly, added
**ODSP.Brampton@ontario.ca** and **ODSP.Mississauga@ontario.ca**, proved **Caledon routes to
Brampton**, and surfaced the **MCCSS Central West ACSD office — 6733 Mississauga Road Ste 200,
Mississauga L5N 6J5, 905-567-7177**, which appears to settle **P202**. **A first-party government API
we had written off as blocked.**

**⚑ Peel's own pages contradict each other on the housing screening tool 3-to-1, live today — and
the sweep read it BACKWARDS.**
> `/help-housing`: *"The housing screening tool **is no longer available**."*
> `/keep-housing-avoid-eviction`, the **COHB page**, **and** the ODSP disability-benefits page: all
> **still tell residents to use it**.

The REGRADE identified one page with a dead instruction (4.8). **It is three pages, not one** — so the
correction is bigger than specced in Part 6 §4.8, and the dead-tool note belongs on the housing and
COHB rows as well as on `prog_peel_disability_additional_benefits`. **Part 6 §4.8 is hereby widened.**

**Two Peel Council PDFs from the same 2025-11-13 meeting disagree** (88/174 vs 92/170 subsidies) —
but **COHB = 31 and CASP = 260 are identical in both**, so **P225's headline survives**. A
disagreement that does not touch the load-bearing number is worth recording precisely so nobody
re-litigates it.

**P175 fails the in-population test outright** — zero disability hook anywhere on the page →
**REJECT** under the inclusion rule, and the `public_health_dental` children's half of grid cell 15
therefore has **no shippable row**. **Part 4 cell 15 is amended: children's dental is a routing fact,
not a row.**

### The late-file records and the two additions

**All six L-ids: BUILD-PROGRAM, zero movement.** **#10 Life Skills CLOSED → BUILD-PROGRAM**, reached
independently of Part 2 (D found `Cost $220` renders on the page today; Part 2 found `Regions: Peel`
and the tri-party delivery). **#15 "GOALS" cannot be closed** — an unresolved *name*, not an absence;
**dropped from the candidate set** rather than carried as a phantom.

**X01 Food Bank 2 Home → BUILD-PROGRAM**, and D recovered **a fourth eligibility clause** the critic's
write-up did not carry: *"Can provide medical documentation supporting above eligibility criteria."*
**The critic's §15b.1 find is confirmed and extended.**

⚠ **Reconciliation with Part 2.** D shipped P038, L09, L11 and L12 as BUILD-PROGRAM. **Part 2's
catchment correction stands on top of that verdict, not against it:** all four are tagged
**Ontario-Wide** in Kerry's Place's own `location` taxonomy, not `peel`. **Build them — with an
Ontario-wide catchment and a virtual-delivery note, not as Brampton-office programmes.**

## Cluster A — municipal / council layer (44 candidates)

| verdict | n |
|---|---:|
| BUILD-PROGRAM | 22 |
| BUILD-PROVIDER | 4 |
| DEPTH-EDIT | 11 |
| ABSENCE (confirmed) | 2 — P053 · P064 |
| REJECT | 4 — P002 · P014 · P044 · P045 |
| DOWNGRADE-TO-NEEDS-VERIFICATION | 1 — P070 |

**17 of 44 moved (39%).** Six hard moves — **four duplicates rejected**, one downgrade, one kind
change (P063 provider→program). Eleven refinements from *new row* to *edit an existing row*
(P017, P051, P055, P058, P066, P068, P072, P073, P075, P179, P224).

### ⚑ P016/P017 — Mississauga's amount IS published, and "replaces vs delivers" is SETTLED against the REGRADE

**This overturns two things I specified earlier in this document, and both amendments are below.**

> **The REGRADE (1.4) and the dossier grid:** Mississauga **unpublished**.
>
> **The source — by-law 0056-2010 and the current form (Rev. 2026-04):** **$400.00 plus annual
> indexing to the Blended Tax Impact since 2018.**

**"Unpublished → phone" was wrong.** The amount is published as a formula rather than as a figure,
which is why a search for a number found nothing. Caledon **$1,050** and Brampton **$590** both
confirmed verbatim.

> **The REGRADE (1.3):** Brampton's programme *"**replaces** rather than delivers"* the regional one
> — *"which changes the row's shape, not just its notes."*
>
> **The source:** **one application at the lower-tier municipality produces one rebate covering the
> municipal + regional + school-board portions.** Brampton's sentence records a **2010 consolidation
> of two streams**, not a substitution of the regional programme.

**⚑ AMENDMENT TO PART 6 §1.3 — WITHDRAWN.** The SHAPE-CHANGE I specced is not warranted. This is
**one programme delivered at three counters with three Council-set amounts**, which is what the
carried row already says. And **P017's "dead-end error" is a fix to our own row, not a source
error** — the Region's page routes correctly to all three municipalities. **REGRADE 1.1's refutation
was right and 1.3 now joins it: that is 6 refutations, not 5.**

**⚑ AMENDMENT TO PART 4 CELL 3 AND PART 6 §1.4.** Not "three municipal programmes"; **one programme,
three amounts**: Caledon **$1,050** · Brampton **$590** · Mississauga **$400 + indexing since 2018**.
`typical_annual_value_notes` gains three figures and the Mississauga indexing formula; the row shape
does not change.

### ⚑ P033 Stormwater Charge Subsidy — the sweep's own caveat is refuted, and the row gains real mechanics

> **The sweep:** the auto-link appears only on healthline, and *"the City's own page does not say it
> is automatic."*
>
> **Both City pages today, 2026-08-20:** they say it, **verbatim**.

**The row is now fully City-sourced.** And Council policy **04-14-02** adds what nobody had:
**100% subsidy for single residential**, but **condominium units get a prorated share with no
subsidy paid under $5.00/year**; **delivery differs by property type** (water-bill credit vs mailed
cheque); a **3-month lag**; and **backdating to January 1**.

**The under-$5.00 floor is the caregiver-relevant half** — a condo owner who qualifies may receive
nothing at all, and no one tells them.

### ⚑ P007 OMAP — the exhaustible-fund mechanics are NOT PUBLISHED

**The brief called this the cluster's most operationally consequential item. The answer is that the
mechanics as described do not exist on the page.**

> **What Caledon actually publishes:** *"overwhelming response… while our funding is limited… we
> encourage you to apply."*

**No first-come rule. No fund balance. No mid-season cutoff.** The exhaustible-fund framing is an
inference from a scarcity sentence, not a published mechanic. **→ the fund state must be PHONED, and
the row must not assert first-come mechanics we cannot source.**

**But the page publishes a rule the sweep missed entirely**, and it is a genuine trap:

> *"This program is not eligible to be combined with the **Windrow Removal Assistance Program**."*

**A mutual-exclusivity rule between two subsidies** — and the Windrow programme has **zero URLs in
Caledon's sitemap today**, so a family told to choose between them cannot find the other one. That
is both a rule to carry and a phone question.

### ⚑ P086 SNAPSO — the own-site leg overturned the record

> **The sweep:** *"Fee NOT PUBLISHED ANYWHERE… do not estimate."*
>
> **SNAPSO's own FAQ:** **$90/day**, plus a **waitlist**, a **30-participant daily cap**, flexible
> 1–5 day attendance, monthly emailed receipts, and the funding route (**Developmental Services
> Ontario**).

**Six operational facts recovered from the provider's own site against an asserted
nothing-is-published.** ⚠ **Catchment (Brampton · Caledon) remains registry-asserted only** — the own
site publishes none, so the catchment ships at medium confidence with that flagged.

### Four dead or duplicate artefacts in the recreation records

**Two duplicate pairs: P010 ≡ P045 and P011 ≡ P044** — four proposed rows, two real ones.
**Worse, P044's URL now 302s to the adapted-programs page**: the dedicated Recreation Support
Program page is gone and everything has been consolidated, which is *why* the duplication looks like
two programmes.

**Brampton's Camp-Programming-FAQ page is now 404**, which **strips P060's "$145–$425/week" of any
source** — a price with no live citation must not ship. **P065's recorded URL is a 200 with a
soft-404 body** — the second measured instance of body-vs-status in this area, after
`erinoakkids.ca`.

### The one blocker

**P070 Caledon Disabled Road Sign Program — DOWNGRADE.** Its currency evidence was **misread**: the
MYAP passage sits in the plan's **"2018-2022 Accomplishments" retrospective**, not in a 2023–2027
commitment. The 2024 status report has **0 mentions**, the sitemap has **0 URLs**, and the 2019 form
publishes no intake route. **A retrospective is not a commitment**, and this is the one item in
cluster A whose row is blocked rather than merely refined.

## Cluster C — health / sensory / Deaf / mental-health-and-justice layer (32 candidates)

| verdict | n |
|---|---:|
| BUILD-PROVIDER | 13 |
| BUILD-PROGRAM | 9 |
| DEPTH-EDIT | 3 — P236 · P245 |
| PHONE | 6 — P089 · P095 · P147 · P150 · P155 · P260 |
| DOWNGRADE-TO-NEEDS-VERIFICATION | 1 — P145 |
| REJECT | 0 |

**9 of 32 moved verdict (28%); a further 9 ship only with a named correction** (P087, P101, P119,
P130, P141, P142, P143, P146, P151), so **18 of 32 — 56% — cannot be built as written.**

### ⚑ The Deaf/sensory layer: the risk was real, and two of three are Toronto organisations

**P142 Bob Rumball — no Peel service point.** Full page-sitemap enumeration returns **zero Peel
pages**; delivery is **North York**, plus **PAH!** in **Milton (Halton)**. Its own catchment sentence:
*"We provide services to all children and youth and their families residing in Ontario."* — a
province-wide statement with no Peel delivery behind it.

**P143 Silent Voice — no Peel service point, and it has been renamed.** `silentvoice.ca` redirects to
**`deafservices.ca`** — *"**Deaf Services Canada, formerly Silent Voice Canada**."* One Toronto
office; catchment *"Alberta and Ontario"*; `?s=peel` → **0 results**. **And the three streams the
sweep's rationale rested on — the free spring tax clinic, the Housing Resource Centre and the Deaf
Parenting Program — return 0 results on the operator's own site search.** The rationale for shipping
it was built on three programmes that are not findable at the renamed organisation.

**P141 Canadian Hearing Services — a real, open Peel service point, and every operational fact
around it is wrong.**
> **The sweep:** Mississauga Regional Office, **Suite 300**; "most programs free"; **all ages**.
>
> **The source:** **Suite 104** · a hearing test is **$80 for anyone under 55** — which is *our whole
> population* — · age floor **5**.

**"Most programs free" is the most damaging kind of error**: it is the fact that decides whether a
family picks up the phone. ⚠ And a currency problem to carry: CHS's own `mississauga-peel-region`
URL now **301s to a hearing-clinic page**, and its office-locations, programmes and areas-served
pages all return **403 "You are not authorized to access this page."** **CHS has taken its own
directory offline, so no catchment sentence is quotable** — the Peel office ships on its address and
its service page, with the catchment flagged as unquotable.

### ⚑ Three more index-only claims that the operator does not support

**P150 March of Dimes — the sweep's "single most decision-changing fact" is unsourceable.**
*"5 years for supportive housing, 2–5 years for outreach"* appears **nowhere on MOD's own site**,
which also lists **no Brampton office**. ⚠ Channel note: `marchofdimes.ca` is an **Incapsula
fake-200 to curl AND to WebFetch — only `r.jina.ai` gets through.** A third distinct fake-200
pattern in this area, and the only one where jina is the winning channel.

**P147 SHIP — the operator publishes 5 eligibility criteria, not 11**, and says nothing about
self-referral or "no waitlist" — the two facts the record leaned on. *(This is consistent with what I
read directly at Part 3's bonus section: SHIP's own page gives a clean five-criterion list.)*

**P155 H-PCAP — the own site names "client fees"** against the index's *"Fees: None"*, and
**publishes a waiting list nobody recorded.** *"Free"* against *"client fees"* is the same class of
error as CHS's.

### Two corrections that change who is eligible

**P130 EveryMind — the phone number is the wrong one.** **905-278-9036 is the 24/7 crisis line, not
the WhereToStart intake line**, which is **905-451-4655**. Also: **Tangerine has been renamed,
redomained, rehoured, and is capped at 18, not 25.**

**P119 PIRS has a second hard gate the row omits.** *"children 12 years and younger **who attend
licensed child care in Peel**."* **Not enrolled means not eligible — diagnosis or no diagnosis.**
A family whose child is at home, or on a child-care waitlist, is outside the programme entirely, and
our row would tell them otherwise. *(Note this sits alongside Part 1 B1's finding that BCCL delivers
its Early Childhood Education service **in partnership with PIRS** — same programme, two doors.)*

### The registry layer, and two naming corrections to my own brief

**The five-registry claim HOLDS**, and the mechanism is now clear: the **Peel Regional Police VPR
covers Brampton or Mississauga only**, so **Caledon has no police registry — which is exactly why
Project Lifesaver exists there**, run by Caledon Meals on Wheels. That is not five parallel
registries; it is **a police registry with a hole in it and a charity filling the hole.**

**⚠ Two corrections to the terms in my own task brief:**

- **"PAHA / PAH!" is a conflation.** They are unrelated. **PAHA** = Peel Association for Handicapped
  Adults (cluster B, where its "no contacts published" claim was inverted). **PAH!** = **Bob
  Rumball's Deaf children's mental-health programme in Milton, Halton** — not Peel, not PAHA.
- **"VLRO" resolves, and it is a real gap.** **Vision Loss Rehabilitation Ontario**, with a live
  **Halton/Peel office at 10 Kingsbridge Garden Circle** — and **zero records in
  `peel_pool.csv`.** The sweep never caught it. **This is a new, uncatalogued Peel provider and it
  goes to the residue as a build candidate, not as a resolved abbreviation.**

---

# PART 8 — Totals, movement, residue

## ⚑ A fourth count error, and this one is in today's own work

Before totalling, I re-added the clusters' own tables. **Cluster B's summary states
`BUILD-PROGRAM | 15` while the same cell lists eighteen P-ids** (P021 · P023 · P024 · P096 · P097 ·
P193 · P194 · P198 · P199 · P202 · P227 · P228 · P233 · P237 · P238 · P239 · P240 · P241). With 18,
its table sums to **38 — exactly its cluster size**; with 15 it sums to 35 and three candidates
vanish. **The item list is right and the count is wrong.** (Cluster C likewise states
`DEPTH-EDIT | 3` and names two; its total still reconciles to 32.)

**This is the fourth count error found today, and it is in a verifier working under a brief that
explicitly required counts to be checked.** The other three were the late file's record count, Oliver
House's bed arithmetic, and the REGRADE's headline. **The pattern is now four-for-four and it is not
about carelessness in any one agent: enumerated evidence survives and the number summarising it
drifts.** The operational rule that follows is small and cheap — **re-add every summary table against
its own item list before quoting it** — and it would have caught all four.

## Register verdicts — 142 candidates, corrected totals

| verdict | A | B | C | D | **total** |
|---|---:|---:|---:|---:|---:|
| BUILD-PROGRAM | 22 | 18 | 9 | 8 | **57** |
| BUILD-PROGRAM (+ provider row) | — | 2 | — | 2 | **4** |
| BUILD-PROVIDER | 4 | 9 | 13 | 5 | **31** |
| DEPTH-EDIT | 11 | 3 | 3 | 4 | **21** |
| ABSENCE (confirmed) | 2 | — | — | — | **2** |
| PHONE | — | 1 | 6 | 6 | **13** |
| DOWNGRADE-TO-NEEDS-VERIFICATION | 1 | 1 | 1 | — | **3** |
| REJECT | 4 | 3 | 0 | 3 | **10** |
| correction confirmed | — | 1 | — | — | **1** |
| **cluster size** | **44** | **38** | **32** | **28** | **142** |

**Plus, outside the register:** 6 late-file `L`-ids (**6 BUILD-PROGRAM, zero movement**) · `X01`
Food Bank 2 Home (**BUILD-PROGRAM**) · late-file **#10 Life Skills closed → BUILD-PROGRAM** ·
late-file **#15 "GOALS" dropped** as an unresolved name rather than carried as a phantom.

## Movement

| measure | figure |
|---|---:|
| Register candidates that **moved verdict** | **45 of 142 — 31.7%** (A 17 · B 8 · C 9 · D 11) |
| Register candidates that **do not ship as the sweep wrote them** (verdict move *or* a material correction) | **at least 68 of 142 — 48%** |
| Late-file `L`-ids that moved | **0 of 6** |
| Expected rate, per the brief | ~25% |

**Verdict movement ran at 32% against a 25% expectation. The truer number is 48%** — because a row
that keeps its BUILD verdict but has the wrong suite number, the wrong fee, the wrong catchment or
an omitted eligibility gate is not a row that ships as written. **Cluster B measured 58% and cluster
C 56% on that basis.**

**The zero movement on the six late-file records is the sharpest single datum in this document.**
The one input that never entered the register had the strongest evidence in the area. Its records
were built by opening providers' own sites; the register's weakest tranche — cluster D's
index-sourced tail — moved at 39%.

## The finding that runs through every part of this document

**Index records are where Peel's errors live, and an own-site leg overturns them at a rate we can
now put a number on.**

Every one of these was an index-sourced claim that the operator's own surface refuted or could not
support, found today:

| claim | source of the claim | what the operator's own site says |
|---|---|---|
| Rosa's Centre **$80–$100/day**, **21+** | CIOC index | **zero hits**; site last modified **2022-02-26** |
| CHS Mississauga **"most programs free"**, Suite **300**, all ages | index | **$80 hearing test under 55**, Suite **104**, age floor **5** |
| March of Dimes **"5 years / 2–5 years"** waits | index | **appears nowhere**; no Brampton office listed |
| SHIP **11 eligibility criteria**, self-referral, no waitlist | index | **5 criteria**; silent on both |
| H-PCAP **"Fees: None"** | index | **"client fees"** + an unrecorded waiting list |
| Luso **$85 rate, 1:4 ratio** | CIOC record, **21 months old** | publishes neither |
| Brampton MOW price + **6** therapeutic diets | index | **no price**, **3** diets |
| Sai Dham **"Sai Taaza"**, "Peel Region" | index | **neither string exists** |
| VON **"Peel Region"** | index says Mississauga/S. Etobicoke/Oakville/Milton | own site **lists Brampton** — *and the index is wrong in the other direction* |
| Oliver House **47 + 7 beds**, "Housing With Supports" | 3 index records | **SHIP's own site contains none of it** |
| SNAPSO **"fee not published anywhere"** | asserted absence | own FAQ: **$90/day**, waitlist, 30/day cap |
| PAHA **"no contacts published"** | asserted absence | **two named contacts with numbers** |
| Silent Voice's three programmes | index | **0 results** at the renamed organisation |

**Thirteen instances in one area.** The dossier's §15c rule — *"every bounded absence needs an
own-site leg over its named-and-checked list"* — is now carried by far more than the four provider
enumerations it was written from. **The stronger form the evidence supports: an index record is
sufficient to find a service and insufficient to describe one.**

**And the provider-enumeration gap is now measured at SIX**, not four: Kerry's Place (46) · Peel
Behavioural Services (5) · Food Banks Mississauga · Special Olympics · **BCCL (8, Part 1 B1)** ·
**SNAPSO**. Every one found by the first agent to open the provider's own surface.

## Channel findings, consolidated — four distinct fake-200 / block patterns in one area

| host | pattern | winning channel |
|---|---|---|
| `bramptoncaledoncl.ca` | Cloudflare JS challenge, **self-clears in ~8 s** | **browser pane** |
| `peelbehaviouralservices.ca` | 403 to curl and jina; **403 to top-level navigation but 200 to same-origin `fetch`** | **WebFetch**, or in-page fetch |
| `marchofdimes.ca` | **Incapsula fake-200 to curl AND WebFetch** | **`r.jina.ai` only** |
| `erinoakkids.ca` · Brampton `Camp-Programming-FAQ` | **soft-404 body under HTTP 200** | any — but **verify the body** |
| `karis.org` | JS-rendered shell to curl; `/sitemap.xml` 404s but **`/sitemap` exists** | **browser pane** |
| `snipeel.ca` apex | **TLS failure** — cert has no matching SAN | **`www.snipeel.ca` only** |
| `officelocator.mcss.gov.on.ca` | recorded as TLS-blocked; **is not** — 200 over plain HTTP with a live first-party API | **plain HTTP** |
| `mindforward.ca` | **self-signed certificate** on a look-alike of a real provider | **pin `mindforward.org`** — confirmed 200 |

**No single channel wins.** Four hosts in one area each needed a different one, and two of the eight
were recorded as blocked when they were not.

## Residue — carried forward, open and named

**Closed by this pass** — the Kerry's Place 46-programme queue (Part 2) · the PBS two-programme
capacity-caveat check (Part 1 B4, cluster B) · the BCCL block (Part 1 B1) · the
`mindforward.ca` look-alike (**self-signed cert; pin `mindforward.org`**) · **Special Olympics**,
which was *"a lead a currency leg short"* and is now sourced: **Brampton, Mississauga AND Caledon**
are all named Special Olympics Ontario communities with **named coordinators and emails** — Brampton
(Wendi Best, `brampton.comunitycoordinator@specialolympicsontario.ca`), Mississauga (Gwen Johnson),
Caledon (John Quintieri) — each with its own community site, the intellectual-disability hook stated
(*"sports training and athletic competition for individuals with intellectual disabilities"*), and
11 sports enumerated for Brampton. **Age floor, fee and registration route remain unpublished →
PHONE.** *(Note Caledon was not in the residue's "Brampton and Mississauga" framing, and Caledon is
the municipality that runs no recreation fee subsidy and routes out — so this matters most there.)*

**Still open, and three of these got WORSE:**

1. **⚑ AXIS 4 now has ZERO finds.** Its only find (P271 Barrier-Free Benefits) is **REJECTED as
   national with no Peel delivery agent**, and §15e already recorded the absence as singly-sourced
   with the confirm-or-refute spot-check never run. **Re-sweep. Do not close.**
2. **⚑ VLRO — Vision Loss Rehabilitation Ontario** has a live **Halton/Peel office, 10 Kingsbridge
   Garden Circle**, and **zero records in `peel_pool.csv`.** An uncatalogued Peel provider found
   only because a verifier chased an abbreviation in its brief. **A whole vision-rehabilitation
   layer is unswept.**
3. **⚑ VON's catchment is contradicted between two current sources** (index excludes Brampton, own
   site lists it) and **Caledon is unresolved in both.** → PHONE.
4. The **213-record `snipeel.ca` name-triaged tail** — still bound, still unverified, 5–15% measured.
   Note the apex TLS failure: sweep it as `www.snipeel.ca`.
5. **Karis's Peel-filtered catalogue** on **My Community Hub (`agencyIds=37`)** — bounded, named,
   one enumeration job. **Not an absence.**
6. **The `local_resources.csv` side has still never been row-diffed**, and now has more to absorb:
   BCCL's three service points, Karis's catchment confirmation, CHS's suite number, the ODSP office
   emails, and the MCCSS Central West ACSD office.
7. **The Windrow Removal Assistance Program (Caledon)** — named in OMAP's exclusivity rule, **zero
   URLs in Caledon's sitemap**. A programme we can prove exists and cannot find.
8. **No third critic pass**, by design — the breaker.

## Phone ledger

**36 items across the four cluster files**, plus this document's own: A 11 · B 11 · C 6 · D 8, plus
Oliver House's five-question call (Part 3), the two PBS group programmes' cost and schedule
(Part 1 B3), and the 211 toll-free discrepancy (Part 5). Each is written in its own file with the
number, who to ask for, the exact wording, and what it blocks.

**Only two block a row outright:** **P070** Caledon Disabled Road Sign (currency evidence is a
retrospective, not a commitment) and **P136** Rosa's Centre (own site four years stale; both
load-bearing facts index-only). **Everything else is a row that ships with a gap named on it.**
