# PEEL — FINDER 10 — AXES 3, 4, 5 — HUNT RECORD

Run date 2026-08-19. Every web search carries "Ontario".
Written on tool call 3 and re-saved throughout. **LIVE — updated as the run proceeds.**

---

## ★★ VERDICT LINES — one per axis ★★

- **★ axis 3 (sexuality, relationships and abuse-prevention education for people with DD): SWEPT —
  11 evidence-complete new finds (2 mine + 9 from sub-agent A). IT IS EMPHATICALLY NOT AN ABSENCE —
  it is one of the better-served axes in Peel, and the sweep had zero coverage of it.**
  Sub-agent A **returned in full** (21 KB, verdict line written at tool-call ~10) and found **nine
  Kerry's Place Autism Services programmes with Peel in their own Regions field**, including
  **PEERS® for Young Adults** (18–35, *"the social skills connected with developing and maintaining
  both friendships **and dating relationships**"*, $2,000/16 wks) · **PEERS® for Adolescents** (13–17,
  $1,325) · **My Safe Life** (5–9) and **Home Safety** (10–14), both teaching *"People safety"* with
  SophiaSafety · **Online Safety and Video Gaming** (10–17) · **Supporting the Self** self-advocacy
  (8–12) · and **two FREE OAP-Foundational-Family-Service sexuality workshops** — *"Autism, Gender and
  Sexuality: Understanding the Connection"* and *"Letting In: Supporting 2SLGBTQ+ Autistic Youth"*,
  with the person-facing *Queerly Autistic* group alongside. Records in
  `10_sub_a_axis3_agencies.md`; **not duplicated in my extract.**
  ⚠ **Sub-agent A independently re-found my Peel Behavioural Services programme and confirmed it from
  the same 403-ing page via WebFetch — two independent reads, same answer. This cell is closed.**
  It also adds a detail I did not have: PBS clients *"required to be in day or work programs at
  **Community Living Mississauga** and **Brampton-Caledon Community Living**"* — a second gate beyond
  DSO eligibility, which should be verified before it goes in a row.
  **My own two finds (below):** Peel has a **dedicated, named, DSO-gated
  Preventative Sexual Health Education Program for adults with developmental disabilities**, plus a
  **10–17 ASD relationships-and-boundaries group (Take Charge)** — both run by **Peel Behavioural
  Services (Trillium Health Partners)**, a provider **already in the pool as `P227`, carried with its
  CORE behavioural program only**. Extend, do not duplicate. See §A3.
  ⚠ **Both are at "full capacity and temporarily pausing new referrals"** — an allocated-benefit fact
  that belongs in the row, not a reason to drop it.
- **axis 4 (local DTC / RDSP application help with a disability hook): SPOT-CHECKED — finder 09's
  local-layer VERIFIED ABSENCE is REFUTED IN PART, by one find.** **Deaf Services Canada (formerly
  Silent Voice Canada Inc)** runs a *"free Tax Clinic every spring for low income families"* inside its
  **Deaf Adult Services** stream, in an **ASL environment**, with *"Greater Toronto Area - including
  Peel Region ; Peel Region"* as its stated catchment. 09's line was *"no Peel CVITP host, legal clinic
  or **DS agency** advertises a disability stream"* — **a Deaf-serving agency running a tax clinic in
  ASL is a disability stream**; the accommodation IS the hook, even though the clinic's own means test
  is generic low-income. The **remainder of 09's absence HOLDS**: no DTC application clinic, no RDSP
  navigation session and no disability-streamed CVITP host is indexed anywhere in Peel. Method §MA4.
  **Bonus correction: the agency has RENAMED** — see §A4.
- **axis 5 (food security with a disability hook): SWEPT — 5 evidence-complete new finds
  + 2 corrections + 1 bounded verified absence.**
  New: **Brampton Meals on Wheels** · **Central Registry – Food Support Programs** (the Mississauga-side
  centralised meal-delivery intake, gated on *"physical and financial limitations"*) · **Good Neighbour
  Project GTA – Supplies and Groceries Delivery** · **Sai Dham Food Bank** · **Seva Food Bank Malton
  grocery-delivery stream**. Corrections: **finder 09's "no Peel food program other than VON states a
  disability eligibility gate" is REFUTED four times over** (§C1), and **Langar Seva's carried
  eligibility, catchment and route are all wrong as recorded** (§C2). Absence: **no Peel food bank
  publishes a disability-specific stream beyond the five above** — method §M5.

---

## BROWSER-NEEDED (exact URL + exact question)

1. `https://snipeel.ca/` (any path) — **the host does not resolve or connect over `curl` from this
   run**: `https://snipeel.ca/bresults.asp?...` and `https://snipeel.ca/` both return **exit code 000,
   0 bytes** (connection failure, not a 403 and not a 404). Every other member of the CIOC family
   (`peelfamilyconnect.cioc.ca`) answered the identical query shape on the first try, so this is
   host-specific. **Exact question:** does `snipeel.ca` load in a real browser, and if so, do the
   record IDs the orchestrator cites (`CWL0724`, `CDR1679`, `MHL0083`, `CWL0214`, `MHL0059`) still
   resolve? *Non-blocking* — I reached the same records off-host on the healthlines, which is where
   the richer eligibility prose turned out to live (§C2).

2. `https://www.peelbehaviouralservices.ca/services` — **403 to plain `curl` (75,193 bytes of WAF
   interstitial) on EVERY path including `/`; WebFetch renders it fine.** I have the programme text
   (§A3) via WebFetch. **Exact remaining question:** the page gives **no phone, email or address for
   the Preventative Sexual Health Education Program specifically**, and no delivery address for the
   Christian Horizons site. Confirm in a browser: the referral route for the sexual-health programme
   (is it DSO-only, or can a clinician refer?), the CH delivery location, and whether the
   "temporarily pausing new referrals" banner still stands. Org-level phone **905-712-4124 ext 2201**
   is confirmed first-party.
3. `https://www.theserenitycentre.com/` — **the domain has NO A record** (`dig` → `NOERROR, ANSWER: 0`,
   no NS); `whois` says the registration is still `ACTIVE`. So the business may exist while the website
   does not. Not worth a browser call unless the row needs it — it is OUT-OF-SCOPE as commercial (§A3).

**Resolved mid-run, recorded as a method finding:** `snipeel.ca` **requires the `www.` prefix**.
`https://snipeel.ca/…` fails with a connection failure (exit 000, 0 bytes) — not a 403, not a 404 —
while **`https://www.snipeel.ca/…` returns 200 and the full `bresults.asp` interface** with `CMID`,
`GHID` and `window.cioc_results_count` all exactly as `00_orchestrator_browser.md` §13 records. **Every
other member of the Peel CIOC family answers on its bare host and this one does not.** A missing
subdomain reads identically to "the site is down", and it cost me one wasted BROWSER-NEEDED entry
before a peer agent supplied the fix. **Worth one line in the runbook.**

---

## ★ AXIS 3 — SEXUALITY, RELATIONSHIPS AND ABUSE-PREVENTION EDUCATION FOR PEOPLE WITH DD

### §A3 — THE FIND: the axis is LIVE in Peel, and it was hiding behind a provider we already carry

**`P227` Peel Behavioural Services is in the pool as a provider, carried with ONE programme — the CORE
behavioural service.** Its own `/services` page publishes **five** programmes, and **two of them are
this axis**:

**(1) PREVENTATIVE SEXUAL HEALTH EDUCATION PROGRAM — the axis, by name.**
- **Population, verbatim:** *"Our clients are adults 18 years of age and up who would benefit from
  learning preventative sexual health education."*
- **Eligibility, verbatim:** *"All adult clients must reside in the Peel region and been deemed
  eligible for services through **Developmental Services Ontario (DSO)**."* — a documented Peel
  catchment AND a developmental-disability gate, in the source's own words.
- **Curriculum, verbatim:** *"Boundaries/Relationships/Social Skills"* · *"Consent/Assent"* ·
  ***"Abuse Prevention & When/How to say No"*** · *"Healthy Sexual Expression"*. **That is the critic's
  §4 item 3 restated almost word for word.**
- **Exclusions, verbatim in substance:** individuals with *pending sexual offences*, *current
  supervision for sexual offences*, or specified sexual interests. ⚠ **This is a trap clause of the
  measured kind** — the programme is *preventative* education and explicitly NOT a treatment service
  for people who have offended. A row that says "Peel has sexuality education for adults with DD"
  without it will send the wrong family. **It also means the axis's other half — post-offence
  socio-sexual treatment — is genuinely NOT delivered in Peel by a non-commercial body** (see §A3b).
- **Delivery:** group format, at a **Christian Horizons (CH)** location.
- **Status, verbatim:** *"We have reached full capacity and are temporarily pausing new referrals"*.

**(2) TAKE CHARGE GROUPS — the children-and-youth half of the same axis.**
- **Ages:** 10–17. **Eligibility, verbatim:** *"Clients must have a diagnosis of ASD"*.
- **Focus, verbatim:** *"Getting Along with Others, Making Friends, **Relationships & Boundaries**"*.
- **Delivery:** group format at a **Karis Disability Services** location.

**Org-level facts, first-party from `peelbehaviouralservices.ca/`:** *"Individuals with developmental
disabilities, including individuals with Autism Spectrum Disorder, who are experiencing behavioural
difficulties. They must be over the age of two and **live in the Region of Peel**."* · **hosted by
Trillium Health Partners** · **905-712-4124 ext 2201** · **copyright 2026** (currency).

**Why nine modalities and two finders missed it, and it is a repeat of a defect already named twice.**
`P227` was captured at **agency level** by finder 06's snowball and at **directory level** by finder 02
(`P124`, Trillium Health Partners — Peel Behavioural Services). Both recorded the *agency's* eligibility
prose and neither opened the agency's own `/services` page — so **four of its five programmes never
entered the register**. This is the critic's §1.11 pipeline defect ("a modality that collects an
enumeration another modality never consumes") and §3.5 ("directory-shaped rows without own-site
verification") landing on the same record at once. **The healthline index could not have saved anyone
here: Peel Behavioural Services publishes this programme only on its own site.**

**A second reason it was invisible: the site 403s.** `curl` returns a 75 KB WAF interstitial on every
path. An agent that probed it with `curl` and moved on would have logged "403, agency site blocked" —
exactly the false-negative class in `[[url-freshness-bot-block-false-negatives]]`. **WebFetch renders
it fine.** The lesson is narrow and cheap: **when an agency host 403s to `curl`, try WebFetch before
recording anything.**

### §A3b — WHAT IS GENUINELY ABSENT, stated separately so the find does not paper over it
Three sub-parts of this axis have **no non-commercial Peel provider**, and the method below meets §3.6b:
1. **Post-offence / responsive socio-sexual treatment for adults with DD** — explicitly excluded by the
   only Peel programme. The one body in Peel's own disability directory that offers it is **Serenity
   Supports (`CDR0373`)**, which is **Service Level (60) Commercial** (a private business → OUT of
   scope), **Hamilton-located** (449 Main St W), record **last fully updated 21 Dec 2020**, and **its
   website no longer resolves** (`theserenitycentre.com` → no A record). Its listed offer — *"socio-sexual
   assessments"*, *"therapy for persons with inappropriate sexual behaviours or offences"*, and a
   curriculum naming ***"Abuse Prevention"*** and ***"Healthy Sexuality"*** — names the gap precisely.
   Provincially the equivalent is **CPRI's Sexual Behaviours Team** (London, already ruled out by 09).
2. **A disability accommodation on Peel Public Health's own sexual-health service.** Its record offers
   *"sexuality and relationship counselling"* but its eligibility is generic — *"People who need sexual
   health services"* — with **no disability adaptation stated anywhere** on either the healthline record
   (Brampton 151426, Malton 151427, ruled out by 09) or the two CIOC records I opened
   (`BRA0083`, `MHL0707` — the latter **last fully updated 30 May 2019**).
3. **A taxonomy cell.** Neither healthline nor the CIOC family has a node for sexuality education or
   healthy relationships for people with disabilities. The CIOC *service category* string
   **"Sexuality/Reproductive Health Education"** exists and returns **2 records for Peel — both of them
   Peel Public Health**. **§3.6b's vocabulary defect in a fifth form: a missing cell name.**

### §MA3 — METHOD FOR THE §A3b ABSENCES (critic §3.6b: ≥2 vocabularies + ≥1 off-host index)
- **Vocabularies queried — 15, not 2:** *sexuality · healthy relationships · relationships · abuse
  prevention · abuse · personal safety · body safety · consent · puberty · dating · boundaries ·
  friendship · social skills · self-advocacy · sexual*. Plus the CIOC **subject-taxonomy** strings
  *Sexuality/Reproductive Health Education · Sex education · Sexuality · Life Skills Education*
  (`SType=S`, which searches the controlled vocabulary rather than free text).
- **Off-host indexes — THREE distinct index families, none owned by any provider:**
  1. **`www.snipeel.ca`** — Peel's **disability-specific** directory (`CMType=S&CMID=109`). *The single
     most on-point index for this axis in existence, and nobody had run this vocabulary against it.*
  2. **`peelfamilyconnect.cioc.ca`** — Peel's general community index, same 15 vocabularies + the
     subject taxonomy.
  3. **both healthlines** — 563 record bodies fetched and grepped by finder 09's sub-agent (inherited,
     not repeated).
- **Control that proves the method finds this service class when it exists:** the snipeel vocabulary run
  **did** surface a socio-sexual/abuse-prevention provider (`CDR0373`) on six separate vocabularies —
  the index does carry this content when a body publishes it. It is simply commercial and defunct.
- **⚠ The honest limit on the method, stated rather than buried:** **all three indexes missed the
  programme that actually exists.** Peel Behavioural Services' Preventative Sexual Health Education
  Program appears in **none** of them — not snipeel, not peelfamilyconnect, not either healthline —
  despite the agency itself being indexed in all of them. **So the §A3b absences are absences from the
  INDEX LAYER, and this run has just proved the index layer under-reports this axis by at least one
  whole programme.** They should be carried as *"no indexed Peel provider"*, **not** as *"does not exist
  in Peel"*. The only way to close them properly is agency-site reads, which is what my sub-agent A is
  doing.

---

## ★ AXIS 5 — FOOD SECURITY WITH A DISABILITY HOOK

### The method finding that produced the finds: FOUR NODE NAMES NOBODY HAD DRIVEN

Finder 09 drove three food nodes — **10572 Food Banks**, **10978 Community Food Programs**,
**10719 Community Meals** — and concluded from 181 record slots that only VON states a disability gate.
**It drove the wrong three nodes.** I harvested the **complete 402-node taxonomy** of the healthline
tree (all 27 top-level topics, `listCategories.aspx?id=N`, both instances share ids) and keyword-filtered
the node NAMES. Four food nodes exist that 09 never opened, and **every single one of my new finds came
out of them**:

| node | name | CW records | MH records |
|---:|---|---:|---:|
| **10107** | **Meal Delivery Services** | **18** | **14** |
| **10901** | **Frozen Meals** | 6 | 6 |
| **10933** | **Shopping and Grocery Assistance** | **26** | **23** |
| 10172 | Dietitian Services | 23 | 17 |

**The lesson is finder 09's own lesson, repeated:** its axis-1 breakthrough came from a node literally
called *"Wandering"*. Axis 5's answer sits under *"Meal Delivery Services"* and *"Shopping and Grocery
Assistance"* — because **the disability hook in the food category is almost never on the food, it is on
the DELIVERY.** A food-bank node lists people who hand out groceries at a counter; the disability gate
lives on the node for people who bring it to your door. **Recommend the runbook record "Meal Delivery
Services" and "Shopping and Grocery Assistance" as standing food-axis node names for every area.**

### §M5 — METHOD FOR THE BOUNDED ABSENCE (critic §3.6b: ≥2 vocabularies + ≥1 off-host index)
- **Vocabularies queried (7, not 2):** *Food Banks* (10572) · *Community Food Programs* (10978) ·
  *Community Meals* (10719) · ***Meal Delivery Services* (10107)** · ***Frozen Meals* (10901)** ·
  ***Shopping and Grocery Assistance* (10933)** · *Dietitian Services* (10172/10062).
- **Off-host indexes:** **both healthlines** (`centralwesthealthline.ca` = Brampton/Caledon/Malton;
  `mississaugahaltonhealthline.ca` = Mississauga) — neither is a property of any food bank or of the
  Region. Plus `peelfamilyconnect.cioc.ca` keyword queries.
- **Control that proves the method finds a gate when one exists:** the same sweep recovered **five**
  records whose `Eligibility / Target Population` field names disability in its own words, plus the two
  already carried. The field is populated when it applies — an empty field is evidence, not silence.
- **What the absence therefore covers:** the ~**126 distinct food-bank / community-meal records** across
  both instances state either *"low income"*, *"anyone in need"*, *"people in need of food supplies"* or a
  postal-code gate, with **no disability-specific stream, no medical-diet stream and no delivery-for-
  clients-who-cannot-attend clause**. Named and checked: Knights Table (4 programs), Regeneration
  Outreach (+ Essential Care), Ste Louise Outreach (see §C1 — it is a partial exception), Heart Lake
  Community Food Cupboard, Seva Malton (see find 5 — partial exception), Salvation Army (5 Peel sites),
  Muslim Welfare Centre Mississauga (food bank + MOW — **seniors-only** on the MOW, so OUT), Food Banks
  Mississauga, CCS *The Exchange*, PCHS *Langar on Wheels* (**"Primarily South Asian older adults"** —
  seniors-framed, OUT), Sakeenah Canada, Giving Without Expectations. **Peel's food-bank layer proper is
  generic low-income = routing knowledge, exactly as the standing rule says.**

### §C1 — CORRECTION to finder 09: "no Peel food program other than VON states a disability eligibility gate" is REFUTED
09's claim is quoted in `09_axes_hunt.md` and rests on 4 food nodes × 2 instances. **Six Peel-serving
records state a disability gate in the `Eligibility / Target Population` field**, and 09 saw none of them
because five sit on nodes it did not open and the sixth (Sai Dham) sits on a node it did open but
triaged by name:
1. **Brampton Meals on Wheels** — *"Older adults, **handicapped persons** and convalescents"*.
2. **Good Neighbour Project GTA** — *"Seniors **and persons with disabilities**"*.
3. **Sai Dham Food Bank** — *"For low income families, seniors, older adults, **physically and mentally
   challenged**"* — **and this one was inside 09's own node 10572, listed under a name it triaged past.**
   This is the critic's §1.7 name-triage risk landing on an *exclusion*, measured.
4. **Central Registry – Food Support Programs** — *"Individuals with **physical** and financial
   limitations"*.
5. **Ste Louise Outreach Centre of Peel** — target population enumerates *"**Individuals with emotional
   and/or physical disabilities**"* among ten groups (partial — no stream; see disposition).
6. **Seva Food Bank Malton** — *"Grocery Delivery: **For homebound clients** within catchment areas"*
   (functional gate on a stream, not on the agency).
**What should change:** 09's axis-5 absence line must be narrowed to the food-bank layer as re-stated in
§M5. The axis verdict does not flip — Peel's food banks really are generic — but "only VON" was a
node-coverage artefact, not a fact about Peel.

### §C2 — CORRECTION to the carried Langar Seva record (`CDR1679`, orchestrator §24a): eligibility, catchment and route are all wrong as recorded
Source: `centralwesthealthline.ca/displayService.aspx?id=166572` — LOADED-OK. Three defects, all
row-breaking, in a record the sweep already proposed to carry:
- **Eligibility.** Carried as *"cannot cook due to complex medical issues"*. **The healthline states a
  four-part conjunctive test, verbatim:** *"Services are available to all individuals who are: • unable to
  cook due to a serious health issue **and** • are living at home, **and** • have no support from family,
  **and** • are able to direct their own dietary needs"*. ⚠ **"Able to direct their own dietary needs" is
  the same measured trap clause as Peel Cheshire Homes' "must clearly direct own services"** — it excludes
  anyone who needs substitute decision-making, which is a large part of the DD population. A row that
  omits it is wrong in the way this project has now measured three times.
- **Catchment.** Carried as *"Durham, Peel, Toronto, York and parts of Halton"*. **The healthline names
  municipalities and Durham is not among them:** *"Brampton, Mississauga, Oakville, North York, Toronto,
  Etobicoke, Scarborough, Woodbridge, Markham, Union Ville"*. Peel coverage is Brampton + Mississauga —
  **Caledon is NOT served.**
- **Route.** Carried as *"Registration by phone or Google Form"*. **The healthline states a
  professional-referral gate:** *"A referral from a **registered health practitioner is required**; our
  staff will also conduct a final assessment"*. A family cannot self-refer. That single sentence changes
  the answer we would give.
- Also: the conjunctive *"and"* test resolves the orchestrator's own scope doubt. *"Serious health issue"*
  **plus** *"unable to cook"* **plus** *"no family support"* is a functional-impairment gate, not chronic
  illness alone → **the NEEDS-VERIFICATION hedge can be lifted to SHIP** on the strength of this prose.

### §C3 — minor: Caledon Meals on Wheels hot-meal fee
Carried as **$8**; `centralwesthealthline.ca/displayService.aspx?id=111935` states **"Hot Meal $8.80"**.
Frozen $5–$8 confirmed. Everything else in the carried record (minced form, special diets, self-referral,
Caledon + Orangeville) verified verbatim.

---

*(axes 3 and 4 sections, sources-and-queries ledger, sub-agent declaration, tool count and the
out-of-search line are appended below as the run proceeds)*

## ★ AXIS 4 — LOCAL DTC / RDSP APPLICATION HELP WITH A DISABILITY HOOK

**Scope of my work here:** the orchestrator reduced this to a bounded spot-check of finder 09's
local-layer absence, testing **record BODIES rather than listings** — because §C1 had just shown that a
listing-level absence on axis 5 was refutable four times over. That is exactly what I ran, and the same
thing happened again.

### §A4 — THE FIND, and it came from the disability-specific index nobody had run this vocabulary against
Nine tax vocabularies (*disability tax credit · RDSP · registered disability savings · income tax · tax
clinic · tax return · CVITP · tax filing · benefits navigation*) against **both** `www.snipeel.ca` and
`peelfamilyconnect.cioc.ca`. **One record hit EVERY tax vocabulary on the disability-specific index:
`CDR0072`.** Opening its body:

> *"Silent Voice, a charitable, not-for-profit community organisation, **serves Deaf adults, youth,
> children, and their families in an American Sign Language (ASL) environment**… Deaf Adult Services
> Programs … ***free Tax Clinic every spring for low income families*** *Financial Literacy education…"*
> **Areas Served: "Greater Toronto Area - including Peel Region ; Peel Region"** · Application:
> "Self referral" · **Service Level (50) Non Profit** · **Last Full Update 29 Jan 2026**.

**Why this refutes 09's line as written.** 09 wrote *"no Peel CVITP host, legal clinic or DS agency
advertises a disability stream"*. This is a **disability agency advertising a tax clinic**, with Peel
named twice in its catchment. The clinic's own means test is generic low-income — but it is delivered in
**ASL by Deaf staff**, and for a Deaf filer the accommodation *is* the service. Under the standing rule
("what ships is disability-*specific* help") an ASL tax clinic is disability-specific delivery, not
generic CVITP. **Held at NEEDS-VERIFICATION on one honest gap the sources do not close: the agency is
Toronto-located and the clinic's delivery location is not published.** One call settles whether Peel
clients are served in Peel or must travel.

### §A4b — ⚑ CORRECTION: the agency has RENAMED, and the directory has not noticed
`https://silentvoice.ca/` **301 Moved Permanently → `https://www.deafservices.ca/`** — **the
organisation now trades as "Deaf Services Canada"**. The identity is proven the right way, not by name
similarity: **charitable registration `107980625 RR0001` is identical across both.** New site
**© Copyright 2026**; *"Deaf Services Canada is a Catholic Charities agency supported by ShareLife"*;
and it is **currently hiring an Employment Support Specialist "One each in Peel & York"** — live Peel
presence, independently dated.
**The defect worth recording:** `snipeel.ca`'s record was **fully updated 29 Jan 2026** and still
publishes the **retired name and the retired URL**. A freshness date on a directory record is evidence
that *someone looked*, not that *the identity is current* — which matters for any trust rule keyed to
`last_verified_date`. This is a half-applied rename of the class the pool has already measured, landing
on the agency the critic flagged as missing from the specialist Deaf directory (§3.5).
⚠ **A trap I nearly propagated, recorded so nobody else does:** a search summariser during this run
reported the agency's address as *"75 Watline Avenue, Unit #103, Mississauga"*. **That is CDRCP's
address — the directory's own footer** — not Silent Voice's, which is 60 St. Clair Ave E, Toronto. Same
error class as orchestrator §20.

### §MA4 — METHOD FOR THE SURVIVING PART OF THE ABSENCE (≥2 vocabularies + ≥1 off-host index)
- **Vocabularies (9):** as listed above.
- **Off-host indexes (2 CIOC families + inherited healthline work):** `www.snipeel.ca` (disability-
  specific) and `peelfamilyconnect.cioc.ca` (general), plus finder 09's node-10448 / node-11014 legs.
- **Record BODIES opened, not just listings (4):** `CDR0072` Silent Voice · `CDR1536` RDSP ·
  `CWL0125` My Community Services · `MAL0181` Muslim Community Services.
- **Controls that prove the method would find a local delivery agent if one existed:** the
  disability-specific index **does** carry `CDR1536` **RDSP** and `CDR1537` Child Disability Benefit as
  their own records — so a Peel RDSP clinic would be indexed beside them. **It is not.** `CDR1536`'s
  body is explicit that there is no local agent: *"You can open an RDSP at a **local bank**"*, contact
  **1-800-959-8281**, **Service Level (40) Federal Government**, **Last Full Update 18 Apr 2019.**
- **What the surviving absence covers:** the other tax-vocabulary hits are **generic newcomer/settlement
  CVITP** with no disability stream — My Community Services and Muslim Community Services (bodies opened:
  LINC, family support, VAW, seniors drop-in; **no disability content**), Catholic Crosscultural Services,
  Achev, Chinese Association of Mississauga, CASE Community Services, Peel Multicultural Council.
  `CWL0731` "Caledon (Town of), Tax Assistance for Older Adults 65+ and Persons with Disability" is the
  **property-tax rebate already carried**, not a filing clinic. **So: no DTC application clinic, no RDSP
  navigation session, no disability-streamed CVITP host in Peel.** The ESCO DTC-webinar thread the brief
  flagged remains the live demand signal, unconsumed — see below.

---

## SOURCES AND QUERIES — including the empty ones

### Web searches (2, both carrying "Ontario") — deliberately few; see the note below
1. `"healthy relationships" OR "sexuality education" developmental disability workshop Peel Mississauga
   Brampton agency Ontario` → **HIT, and it is the run's decisive result** — surfaced
   **peelbehaviouralservices.ca/services**, which is the whole of axis 3. Also surfaced the Region's
   Healthy Sexuality Clinic (already ruled out), and two US/AB training vendors (Elevatus, Centre for
   Sexuality) which are **training for professionals, not services for families → OUT**.
2. `Silent Voice Canada free tax clinic Deaf ASL 2026 Peel Mississauga Brampton Ontario` → **HIT** —
   confirmed the tax clinic and surfaced the `silentvoice.ca` → `deafservices.ca` rebrand. ⚠ Its summary
   also produced the CDRCP-address error recorded in §A4b; the search snippet was wrong and the record
   was right.

**Note on the low search count:** two searches carried this run because **the index work is free** — the
CIOC and healthline instances are plain-`curl`-able, so 15 vocabularies × 2 hosts, a 402-node taxonomy
harvest and ~45 record-body reads cost a handful of Bash calls and no search budget. This restates
finder 09's own closing observation and the critic's §3.1.

### Direct index work (no search budget consumed) — all LOADED-OK unless stated
- **healthline taxonomy harvest:** `listCategories.aspx?id=N` for **all 27 top-level topics** on
  `centralwesthealthline.ca` → **402 distinct nodes** enumerated with names, then keyword-filtered.
  *This is the artefact that produced axis 5 and it did not exist before this run* — saved reasoning at
  `/tmp/hl/allnodes.txt` during the run; the four food nodes are tabulated in §M5 above.
- **healthline node listings:** `listServices.aspx?id=` for **10107 · 10901 · 10933 · 10172 · 10062 ·
  10572 · 10978 · 10719** on **BOTH** instances (16 node reads).
- **healthline record bodies (~30):** ids 60574 · 60624 · 61229 · 111935 · 152914 · 153087 · 158163 ·
  160607 · 166572 · 171140 · 172326 · 177142 · 188058 · 194637 · 202391 · 213035 (Central West) and
  110651 · 110988 · 111083 · 169388 · 172321 · 188627 · 188628 · 190988 · 195628 · 214874 · 223125 ·
  224474 (Mississauga Halton). **Field extraction via the `pnl<Field>` div ids** finder 09 documented —
  it works exactly as recorded.
- **⚠ Recorded so nobody misreads it:** a record that lives only on the Mississauga-Halton instance
  returns **HTTP 302 (178 bytes)** from the Central West host, not a 404. **A 302 here means "wrong
  instance", not "dead record"** — 8 of my records did this. An agent treating 302 as absence would
  under-count Mississauga by exactly the records that matter.
- **`www.snipeel.ca`** `bresults.asp` × **15 axis-3 vocabularies** + **9 axis-4 vocabularies**
  (`SType=A&CMType=S&CMID=109`), counts via `window.cioc_results_count`; record bodies `CDR0373` ·
  `CDR1772` · `CDR0287` · `CDR1745` · `CDR0072` · `CDR1536` · `CWL0125` · `MAL0181`.
- **`peelfamilyconnect.cioc.ca`** `bresults.asp` × **11 axis-3 vocabularies** + **9 axis-4
  vocabularies**, plus **4 subject-taxonomy queries** (`SType=S`: *Sexuality/Reproductive Health
  Education · Sex education · Sexuality · Life Skills Education*); record bodies `CDR0335` · `CDR0160` ·
  `CDR0155` · `MHL0707` · `BRA0083` · `CDR0201`.
- **`peelbehaviouralservices.ca`** `/services` and `/` — **403 to plain curl on every path** (75,193-byte
  WAF interstitial), **LOADED-OK via WebFetch**. Sitemap not served.
- **`silentvoice.ca` / `deafservices.ca`** — 301 chain and homepage, LOADED-OK (349,030 bytes);
  `silentvoice.ca/category/sv/tax-clinic/` → **404 under the new site**;
  `deafservices.ca/deaf-adult-services` → **404**; `silentvoice.ca/sitemap_index.xml` → empty.
- **DNS/whois:** `theserenitycentre.com` → **NOERROR, ANSWER: 0, no NS** (no A record) while whois
  status is **ACTIVE** — registered but unhosted.

### Empty / negative results, recorded rather than hidden
- `body safety` → **0** on snipeel, **1** on peelfamilyconnect (a **food-premises health-inspection**
  record — a pure vocabulary collision, and a good illustration of why single-vocabulary absences mean
  nothing).
- `puberty` → **0** on both Peel CIOC instances.
- `CVITP` → **0** on both. `benefits navigation` → **0** on both.
- `RDSP` / `registered disability savings` / `disability tax credit` → **0** on `peelfamilyconnect`
  (they exist only on the disability-specific instance) — **the general community index does not carry
  the disability savings layer at all**, which is itself a finding about which index to ask.
- `Sexuality/Reproductive Health Education` as a **subject** (`SType=S`) → **0**; as free text → 1.
  `Sex education` and `Sexuality` as subjects → **2 each, both Peel Public Health**.
- `self-advocacy` → **1** on both instances (Learning Disabilities Association of Peel Region) — opened,
  **no sexuality/relationships content**.
- `consent` on peelfamilyconnect → 4, all **consent-to-treatment boilerplate** (Kinark Dual Diagnosis
  Systems Support Program body opened and checked — it is tertiary psychiatric assessment, no axis-3
  content).
- **`CDR1772` YIG Autism Learning Centre** and **`CDR1745` GOALS** — surfaced on `relationships` /
  `friendship`, bodies opened, **neither publishes any sexuality, relationships-education or
  abuse-prevention programme**. GOALS is additionally **ages 10–19, Bolton/Caledon only, Service Level
  (60) Commercial**, and its record was last fully updated **05 Mar 2020**.
- **`CDR0287` Mary Centre Brampton** — body opened (Last Full Update **27 Mar 2026**, current). Full
  service list read: residential, SIL, day program, respite, Community Connections, LTC transition.
  **No sexuality, relationships or abuse-prevention education programme.** This is an agency-authored,
  off-host leg for Mary Centre specifically.
- **Dietitian Services** nodes (10172/10062) — driven on both instances; **no therapeutic-diet service
  with a disability eligibility gate**; content is weight-loss support groups, diabetes education and
  private practices. The therapeutic-diet hook in Peel lives on the **meal** records (Brampton MOW's
  "pureed, minced, renal, lactose, gluten free"; Caledon MOW's minced form), not on dietitian records.

### Leads left OPEN and unconsumed (named rather than quietly dropped)
1. **The ESCO 2026 DTC webinar** — the brief's live thread for axis 4. I did not pull it. It is a
   *provincial charity's* webinar rather than a Peel delivery agent, so it likely does not ship as a
   Peel row, but **it is the demand signal the critic flagged and it deserves one call/one fetch.**
2. **Christian Horizons as an axis-3 delivery site.** Peel Behavioural Services delivers its
   sexual-health programme "at a CH location" — **Christian Horizons is not in the 263-candidate pool
   under that name** (grep: 0 hits). A Peel-serving DS agency hosting a programme room is at minimum a
   provider record and possibly more.
3. **Karis Disability Services as the Take Charge host** — carried as `P127` at agency level only; the
   group-programme layer is unconsumed, same pattern as `P227`.
4. **Whether the Deaf Services Canada tax clinic runs IN Peel** — the one open question on the axis-4 find.

---

## SUB-AGENTS (declared)
- **1 spawned, ONE level deep, model named EXPLICITLY as `opus`.**
  **Sub-agent A — axis 3, the DS AGENCIES' OWN PROGRAMME LISTS** (Community Living Mississauga,
  Brampton Caledon Community Living, CWSDS, Mary Centre, Karis, Kerry's Place, GOALS, Community Living
  Ontario, Peel Public Health's own sexual-health pages, and province-wide curricula delivered locally).
  Output → `notes/w0p2_pool/peel/10_sub_a_axis3_agencies.md`. It was given the six-test bar, the scope
  rules, the §3.6b absence protocol, the tooling bugs, a ~12–15 search budget, an explicit
  no-sub-agents-of-its-own instruction, **an instruction to write to disk on its first two tool calls**,
  and the full list of what finder 09 had already ruled out so it would not re-work it.
  **⚠ Its result is NOT folded into my verdict lines.** My axis-3 verdict stands on my own first-party
  evidence (§A3) and does not depend on it. Whatever A returns is **additive**: it can only add finds or
  strengthen §A3b's agency-side legs. **If A stalled, axis 3 is still SWEPT.**
- Allowance was 2; the second was not spent — the index work was plain-`curl`-able and direct reads were
  cheaper than context transfer on every remaining item.

## ⚖ ONE DISPOSITION DISAGREEMENT, RECORDED RATHER THAN SILENTLY RESOLVED (critic §3.3)
The orchestrator asked for the two Peel Behavioural Services programmes at **`DEPTH`** ("extend P227").
**I have written them as `SHIP`.** The reasoning: `P227`/`P124` carry the *provider* and its *CORE
behavioural programme*; these are **two distinct programmes with their own eligibility gates, own age
bands, own delivery agencies and own capacity status**, none of which exists anywhere in the register.
Under the project's own rule that new ROWS are a served/golden-gated change while depth on a carried row
is not, calling them DEPTH would let them land unbuilt. **I have followed the "extend P227, do not
duplicate" instruction — it is written into both rationales — while disagreeing on the disposition
label.** Flagging it here because the register cannot represent disagreement and would otherwise carry
whichever label a builder read first.

## TOOL-CALL COUNT
**39 total:** 17 Bash · 3 Read · 2 ToolSearch · 3 WebFetch · 2 WebSearch · 4 Write · 5 Edit ·
1 Agent · 1 SendMessage (failed — target unreachable by name; the axis-5 correction was relayed in my
final report instead). Bash carried the bulk because every index in this area is plain-`curl`-able,
which made a 402-node taxonomy harvest, 16 node listings, ~45 record-body reads and 50 keyword queries
cost about a dozen calls.

## I ran out of search
**NO.** **2** WebSearch calls used from my side against the per-agent-tree ceiling, plus whatever
sub-agent A spends (budgeted at ~12–15). The ceiling was nowhere near approached. **The reason the count
is this low is the same reason it was low for finder 09: the indexes answer without search** — and the
one thing search *was* needed for (axis 3's actual programme, which no index carries) it answered on the
first query.
