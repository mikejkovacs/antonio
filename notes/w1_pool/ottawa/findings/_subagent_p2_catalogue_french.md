# Ottawa pass-2 sub-agent A — Angle 3 (ottawa.ca catalogue as an ENUMERATION) + Angle 6 (French as primary route)
Written early per the brief; re-saved as work proceeded. 2026-08-21. Model on spawn: opus. Sub-agents: NONE.
Every block below was checked against the 396 FROZEN pass-1 candidate names in `ottawa_pool.csv`. NEW only.

---

## A. The seam Angle 3 was built to find

Pass 1 recorded **O053 "No literal /a-z-services page on ottawa.ca"** and fell back to keyword search.
Two enumerations pass 1 never ran both exist:

1. **`https://ottawa.ca/en/sitemap.xml` — LOADED-OK 200, 78,029 bytes, 1,906 `<loc>` entries, one chunk (`?page=2` 404s).** A machine-readable enumeration of the whole English site. Client: `curl --compressed` + desktop Chrome UA. (`/en/sitemap` HTML is a 212-byte Incapsula stub; `/jsonapi` likewise. The XML is not.)
2. **The City's OWN curated special-needs resource list** at `/en/family-and-social-services/childrens-services/special-needs-child-care/resources-families-children-special-needs` — a hand-written directory of ~30 named local disability services for children. **Pass 1 never opened it** (no pool candidate cites it). It is the single highest-yield page on ottawa.ca for this project and it produced most of section B.

Why pass 1 missed it: this whole 6-page `special-needs-child-care` section returns the **Incapsula "Pardon Our Interruption" blocked-200 through BOTH plain `curl` AND `r.jina.ai`, and an EMPTY body through WebFetch.** It only yields to a real logged-in browser (Chrome MCP). A finder that trusted any of the first three clients would record it as unreachable or thin.

---

## B. NEW candidates — City of Ottawa children's-services tree (Angle 3)

### Inclusion Pedagogist (IP) Program — City of Ottawa
- **What it is:** A City-funded program placing "Inclusion Pedagogists" inside selected licensed child care programs to build inclusive practice for children with special needs.
- **Who runs it:** City of Ottawa Children's Services (municipal), delivered at named partner agencies.
- **Which municipality:** City of Ottawa (single-tier).
- **Catchment:** City of Ottawa licensed child care.
- **Disability hook (quoted):** "The City partners with several community organizations to support the inclusion of children with special needs in licensed child care **at no additional cost to families**. This includes Children's Inclusion Support Services (CISS), **the Inclusion Pedagogist (IP) Program (for select child care agencies)**, and health care partners such as the Children's Hospital of Eastern Ontario (CHEO)."
- **Ages:** licensed child care ages (0–12).
- **Cost:** free to families — "at no additional cost to families".
- **How to apply:** not family-applied; reached through the child care program. Named IP sites (quoted list): Centre éducatif La Clémentine · Children's Village of Ottawa-Carleton · City of Ottawa Municipal Child Care Centres · Inuuqatigiit Centre for Inuit Children, Youth and Families · Makonsag Aboriginal Head Start · Services à l'enfance et à la famille La Coccinelle · YMCA of the National Capital Region.
- **URLs:** parent `/en/family-and-social-services/childrens-services/special-needs-child-care` LOADED-OK (browser) · child `/…/inclusion-support-children-special-needs` **LOADED-OK in Chrome only** (blocked-200 via curl AND r.jina.ai; EMPTY via WebFetch).
- **Contact:** 3-1-1 / City Children's Services.
- **Currency evidence:** page live 2026-08-21 and names Inuuqatigiit under its post-2020 name.
- **Confidence:** high (existence + hook). Medium on operational detail — no dedicated IP page exists.
- **Modality:** Angle 3 nav-tree walk → `special-needs-child-care` section.
- **Already carried?** `grep -i` on `data/local_resources.csv data/programs.csv` — no hit. Pool carries CISS (O046) but **not** the IP program.

### Enhanced support staff funding (child care program assistant) — City of Ottawa
- **What it is:** City funding that pays a licensed child care program to hire a program assistant when a child with special needs needs that level of support.
- **Who runs it:** City of Ottawa Children's Services (municipal), via the CISS route.
- **Disability hook (quoted):** "**Enhanced support staff funding is also available to eligible child care programs to hire a program assistant if a child with special needs meets the needs for this level of support.** The funding helps the child care program support a positive inclusion experience."
- **Ages:** licensed child care ages.
- **Cost/value:** amount not published; free to the family.
- **How to apply:** the child care program applies, not the family — an important routing fact for a caregiver told to "ask the City".
- **URLs:** `/…/special-needs-child-care/inclusion-support-children-special-needs` LOADED-OK (Chrome only).
- **Confidence:** medium-high — eligibility prose is quoted and first-party, but no dollar value, form or deadline is published.
- **Already carried?** grep clean. Distinct from CISS (O046): CISS is consultation/equipment, this is staffing dollars.

### Parent Resource Centre (Ottawa) — Parent Support Line
- **What it is:** Free, confidential non-medical parenting support: a Parent Support Line, workshops and support groups.
- **Who runs it:** Parent Resource Centre (charity).
- **Disability hook (quoted, City's words):** "offers free and confidential non-medical services including a Parent Support Line, parenting workshops and support groups for **families experiencing challenges related to child development and behaviour**." Listed by the City under "Child development and health" on its **special needs** resource page.
- **Cost:** free.
- **URLs:** named + linked from `/…/resources-families-children-special-needs` LOADED-OK (Chrome). Own site NOT independently loaded this pass — **verifier must load it**.
- **Confidence:** medium — City-listed with a development/behaviour hook; own-site leg outstanding.
- **Already carried?** grep clean.

### Crossroads Children's Mental Health Centre
- **What it is:** Free specialised children's mental health services, plus a summer camp.
- **Disability hook (quoted):** "provides personalized and **free** mental health services for **children under 12 years old**"; camp entry: "offers a summer camp for children six to 12 years old that focuses on building resiliency and self-esteem and enhancing self-confidence."
- **Ages:** under 12 (camp 6–12).
- **Cost:** free (services).
- **URLs:** City page LOADED-OK; own site not loaded this pass.
- **Confidence:** medium-high (City-listed, twice, with ages and cost).
- **Already carried?** grep clean.

### Dovercourt Recreation — program inclusion for camps
- **What it is:** A community recreation association whose camps carry a named inclusion support for children with special needs.
- **Disability hook (quoted):** "offers **program inclusion to support the inclusion of children four to 13 years old with special needs** during summer, winter, and march break camps."
- **Ages:** 4–13.
- **Confidence:** medium-high.
- **Why it matters:** this is exactly the MEASURED Niagara pattern — the help is a SENTENCE inside a camp offering, not a named programme. Pass 1's recreation sweep (O009 Hand in Hand, O029, O032, O193) covered City programmes only; **Ottawa's non-City recreation inclusion supports were not swept.**
- **Already carried?** grep clean.

### YMCA of the National Capital Region — camp inclusion supports
- **Disability hook (quoted):** "offers several camps for children 4 to 13 years old **with inclusion supports for children with special needs and special requirements**."
- Also named as an **Inclusion Pedagogist site** by the City — two independent City mentions.
- **Confidence:** medium-high. **Already carried?** grep clean.

### Ravens Adapted Multisport Camp / Adaptive Sport for Children and Youth — Carleton University Athletics
- **Disability hook (quoted):** "offers an **adaptive multisport camp for children and youth aged eight to 18 years old with physical disabilities**"; and separately "Adaptive Sport for Children and Youth – Carleton Athletics – offers adaptive sports and recreations programs for children and youth in Ottawa."
- **Ages:** 8–18. In scope.
- **⚠ This CORRECTS pool item O380.** O380 asserts: "Other Carleton community-facing checks — nothing beyond what the pool already carries." The City of Ottawa's own page names **two** Carleton community-facing disability programmes. Both sides quoted: our pool says "nothing beyond"; ottawa.ca says "Ravens Adapted Multisport Camp – Carleton University … adaptive multisport camp … with physical disabilities". The absence was fetch-scoped, not enumerated.
- **Confidence:** high on existence (first-party municipal listing); own-site leg outstanding.
- **Already carried?** grep clean.

### Main Street Community Services — march break and summer camp
- **Disability hook (quoted):** "offers a march break and summer camp for **full time clients and families in the community**" — listed by the City under Camps on its special-needs page; the hook is the client base, so a verifier MUST read Main Street's own eligibility prose (the MEASURED "Independent Living"/title-vs-eligibility trap applies).
- **Confidence:** low-medium — City-listed, hook inferred from context not from quoted eligibility. **Lead-plus, not a finished find.**
- **Already carried?** grep clean.

### ACT Learning Centre — school readiness program for children with autism
- **Disability hook (quoted):** "offers a **school readiness program for children between three and six years old with autism**."
- **Ages:** 3–6. **Confidence:** medium-high. **Already carried?** grep clean.

### Sensory Storytime — Ottawa Public Library
- **Disability hook (quoted):** "provides a welcoming environment and respects the needs of **children from 18 months to six years who live with developmental disabilities and/or autism, or who show signs of a developmental delay**."
- **Ages:** 18 months – 6 years. **Cost:** free (OPL).
- **Note:** pool carries OPL only as **O059 Homebound Services**. This is a second, distinct OPL disability service, and the City's page also states OPL "offers a series of educational resources for families of children with special needs."
- **Confidence:** medium-high. **Already carried?** grep clean.

### Support School Readiness Program — Ottawa Catholic School Board (with the Licensed Home Child Care Network of Ottawa)
- **Disability hook:** universal-not-disability-keyed on its face — "offers home visits and support during the first weeks of school **to all children entering kindergarten for the first time in the OCSB**" — but the City lists it under **School readiness programs on its special-needs page**. Per the brief, a universal service is not an absence; record it as the universal transition support a family of a child with special needs is actually pointed to.
- **Confidence:** medium (existence high, disability hook weak/absent by design).
- **Already carried?** grep clean.

### Centre éducatif La Clémentine · Services à l'enfance et à la famille La Coccinelle · Children's Village of Ottawa-Carleton
- **What they are:** three of the seven named **Inclusion Pedagogist** sites; the first two are FRANCOPHONE licensed child care operators — the Angle 3 × Angle 6 intersection.
- **Disability hook:** by City designation — "The IP program is available at select licensed child care programs, including: Centre éducatif La Clémentine … Services à l'enfance et à la famille La Coccinelle …".
- **Confidence:** medium — designation is first-party and quoted; each operator's own surface not loaded this pass.
- **Already carried?** grep clean for all three.

### Route correction — the Child Care Registry and Waitlist (CCRAW) special-needs section
- **Quoted:** "Families can complete an application on the **Child Care Registry and Waitlist (CCRAW)** … Included in this application is **a section about special needs**. Families can complete the special needs section of the application if their child has additional needs. **This section is not mandatory** but helps child care service providers prepare to support the child."
- **Why it is a row-level fact:** a caregiver who skips the optional section gets no inclusion preparation. Pool O056 carries only the fee-subsidy delivery fact.
- **URL:** `/…/applying-child-care-child-special-needs` LOADED-OK (Chrome only — blocked-200 elsewhere).
- **Already carried?** grep clean.

---

## C. THE BIGGEST FIND OF THIS PASS — `search.scsonline.ca`, an Ottawa disability index pass 1 never enumerated

**What it is:** Service Coordination Support (SCS — the DSO Eastern Region host, pool O002) runs a **separate, public, taxonomy-driven Ottawa resource database** at `https://search.scsonline.ca/`. It is scoped to Ottawa by default (`default_location_name = "Ottawa"`, bounds 45.11–45.69 N / 76.28–75.16 W) and it carries a **French language filter** and an age filter.

**Why pass 1 missed it:** the pool's index work (O128 `easternontario.cioc.ca` "liveness unresolved", O206 "211ontario.ca is behind a CAPTCHA", O356 "cneo-nceo.ca mis-scoped") never reached this host. The City of Ottawa's own special-needs resource page links it **four separate times** — as the community-services list, the camp list, the respite list and the "special support care" list.

**How to drive it (for the verifier — costs zero WebSearch budget):**
- Platform: a WordPress plugin, `dataportal` v2.3.991. Site search UI is JS-only, but the backend is plain GET.
- Taxonomy: `POST https://search.scsonline.ca/wp-content/plugins/dataportal/ajax-topics.php` with `id=<topicId>&dpid=0&lang=en` → returns subtopics as `searchByTopic('<subId>','<name>')`.
- **11 topics / 44 subtopics**: Education 23 · Employment/Volunteering 35 · Financial/Funding 19 · Health 3 · Housing 29 · Legal and Advocacy 5 · Recreation/Camps/Social 37 · Respite 26 · Special Support Care 54 · Transition Life Phase 47 · Transportation 45.
- Results: `GET .../dataportal/ajax-results.php?searchTerms=&topicPath=<subId>&searchLocation=Ottawa,+ON&latitude=45.4205765&longitude=-75.7020266&searchDistance=100&searchLanguage=&searchAge=&searchSort=Name&sa=area&exct=0&lang=en&dpid=0&p=<page>` — paginate `p` until no new records.
- **`searchLanguage=French` is the Angle 6 route into this index.** `searchAge` filters by age — the tool for the 0–65 scope rule.
- Per-record page: `https://search.scsonline.ca/record/?id=<recordId>`.

**MEASURED — no result cap observed.** I paginated every node to exhaustion. Node sizes were 4, 5, 7, 9, 11, 12, 14, 16, 16, 18, 18, 19, 25, 26, 27, 27, 29, 33, 36, 40, 42, 46, 86, 95, 108 … — **no round number repeats**, so unlike Halton's CIOC (cap 145) and Toronto's index (cap 500), this instance did not cap on any query I ran. Per the brief I say what I measured, not that a cap cannot exist.

**Result: 229 distinct organisations across the full 44-node taxonomy. 116 of them do not match any of the 396 frozen pool names.**

### Evidence grade (stated honestly)
A provider registry is **STRONG for existence and catchment, WEAK for currency** (finder brief). These 116 are at index grade. I deep-verified only the handful in section D. **The rest are enumerated leads with a known per-record evidence URL, not finished finds** — but they are a named, checked, exhaustively-enumerated provider set, which is exactly what the brief requires before any absence over Ottawa disability services can be asserted.

### The 116 — full list, triaged
**Francophone (Angle 6 × Angle 3 convergence — none of these are on the pass-1 francophone list):**
Coeur Ouvert Pour L'intégration Sociale d'Ottawa · Service d'Aide à Domicile pour Jeunes Autistes · Ottawa Foyers Partage · Au Gré du Vent · SOS Garde · Family Harmonies Familiales · Hôpital Montfort · Mira Foundation (service dogs)

**Disability-specific, in-scope, high priority:**
Roberts/Smart Centre · The Child, Adolescent and Family Centre of Ottawa (CAFCO) · Upstream Ottawa Community Mental Health Support · Belong Ottawa · BEING Studio · Camp Misquah · Samaritan Support Services of Ottawa Carleton · Carefor Health & Community Services · Connecting Ottawa · Advantage Advocacy Inc. · P4P Planning Network · Parents for Diversity · Social Network for Youth of Ottawa-Carleton · Fostering Forever Friendships · Highjinx · CCI Ottawa · iSisters Technology Mentoring Inc. · Waupoos Foundation · Snowsuit Fund · Queensway Carleton Hospital · Independent Living Canada / Vie Autonome Canada · Ontario Caregiver Organization

**Adaptive sport / recreation (the whole class is absent from the pool):**
SkiAbility Ottawa · Boxing Without Barriers · Wheelchair Rugby Canada · Canadian Cerebral Palsy Sports Association · Kanata GymnoSphere · Nepean Corona School of Gymnastics · Starr Gymnastics & Parkour · Tumblers Gymnastics Centre · Tae E. Lee Taekwondo · The School of Dance · Ottawa River Canoe Club · Petrie Island Canoe Club · Rideau Canoe Club · Experience Unik · Beyond Your Limits · Wild About Walking · Walk In My Shoes · Steps and Strides

**Equine / animal-assisted:** Happy Trails Riding Stables Recreation Program · Horses of the Sun · Stable Foundations Equine Assisted Therapy

**Residential / supported living (DD):** Aspen Inc. · Action Housing · Mary Homes Inc · Merited Favor Residential Services · Country Haven Acres Residential · Destiny's Way · Genesis Residential Treatment Program · Sonshine Associated Companies · Walk of Grace · Homegrown Connections · Second Nature Family · Charlene Wolff Support Services

**Clinical / ABA / assessment:** ABC Pediatric Therapies · ACB Learning · ASD Central · Building Blocks · Spectrum Intervention Group · Spectrum Insights · Kathleen Rooney Therapeutic Education · Patchwork Child Psychology · Lighthouse Child & Adolescent Psychology & Associates · Kanata Psychology and Counselling Centre · Dr Julia Ryan Psychology · Dr. Martine Roberge · The Counselling Group · MindSpa · theSpace

**Condition-specific provincial/national bodies (check we don't already carry, then check Ottawa presence):** Ontario Prader-Willi Syndrome Association · Ontario Rett Syndrome Association · Canadian Down Syndrome Society · Rick Hansen Foundation · Inclusive Education Canada · LD@school · Military Police Fund for Blind Children

**Home care / private (likely OUT of scope — private businesses):** Champ Health Care Services · Jemasen Homecare · Spectrum Health Care – Eastern Ontario Region · Home Instead Senior Care · KidsKare Agency · Agilec

**Newcomer / faith / general (disability hook must be read per record):** Ottawa Community Immigrant Services Organization · Somali Centre for Family Services · Soloway Jewish Community Centre · Shepherds of Good Hope · Salvation Army

**Already carried or already pooled under another name (do NOT re-report):** Developmental Services Ontario Eastern Region (O002) · Service Coordination Support (O002) · Le CAP (O276) · Bartimaeus Rehabilitation Services Inc (O180) · Pinecrest-Queensway CHC (O249) · Somerset West CHC (O250) · Rideau-Rockcliffe CRC (O252) · Swimming With A Mission (O321) · Crossroads / Dovercourt / Main Street (section B — **independently cross-confirmed by this index**)

**Not entities:** Canada Revenue Agency · ConnexOntario · Meetup · The Co-Operators · School Speciality · OttawaSeniors.com · Seniors on Site (65+, out of scope)

---

## D. Deep-verified candidates from the SCS index (contact + currency attached)

### Ottawa Foyers Partage (OFP)
- **What it is:** A ~40-year-old Ottawa disability agency: supportive housing, flexible community programming, **respite**, and **Passport administration**.
- **Tier:** charity / MCCSS transfer-payment agency. **Municipality:** City of Ottawa.
- **Catchment (source's words):** SCS index record — "Community Programs **Serving Ottawa**".
- **Disability hook (quoted, own site):** "OFP provides support to **empower people with disabilities** to engage with the world." Service list: "Supportive Housing · Flexible Community Programming · Respite · **Passport Administration**".
- **Ages:** not published on the landing page — verifier must read the service pages.
- **How to apply:** 613-744-3562; 764 Belfast Rd, Ottawa ON K1G 0Z5.
- **URLs:** `https://ottawafoyerspartage.org/` **LOADED-OK 200, 231,598 bytes** · `https://ottawafoyerspartage.org/outreach/` **404** (the URL the SCS index publishes — a stale child link, parent is fine) · `https://ottawafoyerspartage.org/en/` **404** (site is French-first).
- **Currency evidence:** own-site news item — "**MCCSS Compliance Inspection (2026)** … we have successfully completed our annual compliance inspection with the Ministry of Children, Community and Social Services (MCCSS), and have been found to be in compliance." A dated first-party artifact, not a registry record.
- **⚠ Interacts with pool O001.** O001 records March of Dimes Canada as the Eastern Region **Passport agency**. OFP advertises "**Passport Administration**" — almost certainly the *paid administrator* role (managing an individual's allocation) rather than the funding agency. Two different jobs with one word. A verifier must not collapse them, and a caregiver told only "March of Dimes does Passport" will not learn that a local agency can administer the money.
- **Confidence:** high. **Already carried?** grep clean.

### Coeur Ouvert Pour L'intégration Sociale d'Ottawa (COPISO)
- **What it is:** Francophone agency for adults with an intellectual or autistic disability — residential, personal support, **respite**, planning, accompaniment, navigation.
- **Disability hook (quoted, SCS record):** "Support services for **adults with an intellectual or autistic disability** in order to help them maintain their full personal and social potential. Services include: residential services · personal support services · **respite services** · planning services surrounding the individual · accompaniment and necessary support · orientation and facilitation to help accessing community resources and services."
- **Ages:** adults. **Contact:** Office **343-262-2502**.
- **Ranked "Recommended"** — the top result in the index's Respite/In-Home node.
- **⚠ URL PROBLEM, honestly stated:** `https://copiso.org/` **fails to resolve from two independent clients** — plain curl returns `000`, and `r.jina.ai` returns `422 … "Could not resolve hostname"`. **This is a DNS failure, not a 403 bot-block, so the brief's "gov host blocks datacentre egress" escape does not apply.** Per the registry rule I did NOT record a dissolution and checked Wayback CDX instead: `copiso.org` returned **200 on 2026-01-16**, and repeatedly through 2023–2025. **Conclusion: the org is real and was live seven months ago; its domain is currently unresolvable. Verify by PHONE (343-262-2502), not by another domain probe.**
- **Confidence:** medium-high on existence, **unresolved on current operation**.
- **Already carried?** grep clean for both "Coeur Ouvert" and "COPISO".
- **Note:** this is a *different* organisation from Association pour l'intégration sociale d'Ottawa (AISO), which pass 1 already carries (O275). Similar names, different bodies — a dedup trap.

### Service d'Aide à Domicile pour Jeunes Autistes (ADJA)
- **What it is:** Francophone **in-home respite and support for autistic young people**.
- **Disability hook (quoted):** "Home respite and support services · caregivers visit homes, neighborhoods, or can transport clients to a designated location · services can be tailored · caregivers have experience and/or education related to **neurodivergent individuals and those with special needs**."
- **Catchment:** "Serving Ottawa". **Contact:** 613-424-0668.
- **URL:** `https://sites.google.com/view/lesadja/services` **LOADED-OK 200, 35,223 bytes**.
- **Confidence:** medium-high (index + live own surface); a Google Sites presence is thin currency — verifier should date it.
- **Already carried?** grep clean.

### Au Gré du Vent — camps
- **Disability hook:** listed in the SCS **disability** index under Day Camps; "Various day, summer, and March Break camps across Ottawa region". **The hook is the index's classification, not quoted eligibility prose — a verifier MUST read the operator's own eligibility** (the measured title-vs-eligibility trap).
- **Contact:** 343-262-3496. **URL:** `https://augreduvent.ca/services-jeunesse/club/` **LOADED-OK 200, 118,701 bytes**. Francophone.
- **Confidence:** medium. **Already carried?** grep clean.

### Camp Misquah
- **Disability hook (quoted):** "Non-profit summer camp that provides a residential camping experience for **adults and children with special needs** · quiet lakeside setting · high camper-to-counsellor ratio."
- **Catchment (quoted):** "**Serving Ontario**". **⚠ Located at 218 Parker Rd, Gracefield, QC** — a Quebec site serving Ontario campers. In scope per the brief's "bodies serving it from outside it" rule; flag the out-of-province location explicitly.
- **URL:** `https://www.campmisquah.com/` **LOADED-OK 200, 25,218 bytes**.
- **Confidence:** medium-high. **Already carried?** grep clean.

### Roberts/Smart Centre
- **What it is:** A 24-bed children's mental health centre — residential treatment, secure treatment, day treatment.
- **Disability hook (quoted):** "24-bed integrated children's mental health centre providing residential treatment for high-risk adolescents · **Live-in Treatment Program**: 16 residential placements for adolescents with emotional and behavioural difficulties … · **Secure Treatment**: 8 beds for adolescents with a severe mental health disorder whose behaviours place them at imminent risk … · **Day Treatment**: special education treatment program, in conjunction with local board".
- **Ages:** adolescents. **Contact:** 613-728-1946; **Crisis 1-800-279-9941**; 1737 Woodward Dr Suite 104, Ottawa ON K2C 0P9.
- **URL:** `https://www.robertssmartcentre.com/` **LOADED-OK 200, 29,118 bytes**.
- **Confidence:** high. **Already carried?** grep clean. **A significant omission from a 396-item pool.**

### BEING Studio
- **Disability hook (quoted):** "Offers both in-studio and online art programs for **adults with developmental and intellectual disabilities**. BEING artists are free to pursue their own creative interests… Provides: creative support and guidance in media such as drawing, painting, sculpture, fibre art, printmaking and creative writing · space · tools · **representation for artists to create and commercialize their art** · exhibition opportunities · guest artists · **daytime programming** · online, evening and weekend participation options."
- **Contact:** 613-234-8497; 211 Bronson Ave Room 304, Ottawa ON K1R 6H5. **URL:** `https://www.beingstudio.ca/` **LOADED-OK 200**.
- **Why it matters:** a **day programme** for adults with DD — the class pass 1 covered only via O054/O055/O142. **Confidence:** high. **Already carried?** grep clean.

### SkiAbility Ottawa
- **Disability hook (quoted):** "**Towed water sports for people with a disability** offered by trained, professional instructors and coaches. Primary activities are: sit-skiing · stand-up (two skis or one) · wakeboarding · wakesurf · barefoot."
- **Contact:** 613-692-4898; 3230 River Rd, Ottawa ON K0A 2W0. **URL:** `http://SkiAbilityOttawa.ca` LOADED-OK 200 (4,236 b — thin; verify season dates). **Confidence:** medium-high. **Already carried?** grep clean.

### Connecting Ottawa
- **Disability hook (quoted):** "Support services to improve **access to justice** for people who do not speak English or French **or who face a barrier to communication due to a disability, a sensory impairment or another condition** · … · **website directory of legal, social and communication services** · public and staff legal education workshops."
- **Address:** 1355 Bank St Unit 406, Ottawa ON K1H 8K7. **URL:** `https://connectingottawa.com` LOADED-OK 200.
- **Note:** it publishes its own directory — **another un-swept provider list** for a verifier.
- **Confidence:** medium-high. **Already carried?** grep clean. Distinct from pool's legal clinics (O108/O109/O173/O174).

### Upstream Ottawa Community Mental Health Support
- **Disability hook (quoted):** "**Long-term support for individuals living with severe and persistent mental illness** · mental health case management · women's group · … · back to school back to work program · psychiatric assessment".
- **Contact:** 613-248-3330; 100 Craig Henry Dr Suite 204, Ottawa ON K2G 5W3. **URL:** `https://www.upstreamottawa.ca/` LOADED-OK 200.
- **Confidence:** high. **Already carried?** grep clean.

### Belong Ottawa (Centre 454)
- **Disability hook:** a drop-in with crisis intervention, advocacy and addictions referrals, and **named in-reach by the Royal Ottawa Hospital Outreach Teams and the University of Ottawa Community Legal Clinic** (pool O173). Hook is service-mix, not stated disability eligibility — **borderline**; record as routing knowledge unless the verifier finds explicit disability prose.
- **Contact:** 613-235-4351; 454 King Edward Ave. **Confidence:** low-medium (scope, not existence).

### Samaritan Support Services of Ottawa Carleton
- **Out of scope as described** — "Seasonal food assistance (hampers or vouchers) for low and fixed income families" is generic low-income with no disability hook. Listed for completeness so it is not re-found.

---

## E. Angle 6 — French as a primary route: what it actually measured

### The headline measurement
The SCS index carries a real French-service flag (form field `l`, values `English`/`French`). Sweeping the **whole 44-node taxonomy twice**:
- **229 distinct organisations total**
- **147 of them (64%) declare French-language service**
- **68 of those 147 do not match any of the 396 frozen pool names**

**This is the quantified case for Angle 6.** An English-only sweep of Ottawa does not merely miss "the francophone agencies" as a small tail — **nearly two-thirds of the Ottawa disability provider set serves in French**, and the French-serving set is *not* the same as the French-*named* set. Bodies with entirely English names that serve in French include Carefor Health & Community Services, Roberts/Smart Centre, Upstream Ottawa, Camp Misquah, SkiAbility Ottawa, Connecting Ottawa, Belong Ottawa, Waupoos Foundation, Wheelchair Rugby Canada, Advantage Advocacy, Action Housing, Mary Homes, Country Haven Acres, Military Police Fund for Blind Children, Social Network for Youth of Ottawa-Carleton, iSisters Technology Mentoring. **None of these would be reached by any francophone-keyword search**, which is precisely the failure mode the "37% measurement" in the brief describes.

**⚠ Methodological correction I had to make mid-run, recorded because it would otherwise have produced a false result:** my first French sweep passed `searchLanguage=French` (the element's `id`) and returned **counts identical to the unfiltered sweep** — i.e. a silent no-op that would have read as "the French filter changes nothing." The real form field is `name="l"`. Verified: Respite/In-Home returns **30 unfiltered · 17 with `l=French` · 29 with `l=English`**. Anyone re-running this must use `l`, not `searchLanguage`.

### New francophone bodies (past the pass-1 list, as instructed)
From the **RSSFE corporate member directory** (`rssfe.on.ca/a-notre-sujet/membres-info/repertoire-des-membres-corporatifs/`, LOADED-OK 200 32,010 b) and **LaRessource's "Agences et services"** directory (below) — none of these are on the do-not-report list:

- **Centre des services communautaires Vanier (CSC Vanier)** — `https://cscvanier.com/` LOADED-OK 200. Enumerated its **31 pages via `wp-json/wp/v2/pages`** (200, no WebSearch cost). Carries **"Pédiatrie sociale de Vanier"** — a social-paediatrics hub with "Évaluations médicales et sociales complètes par une équipe multidisciplinaire" and "Navigation sociale et médicale pour accompagner l'enfant et la famille", plus Canada's first youth social-prescribing programme. **Honest scope call: the eligibility prose says "en situation de vulnérabilité", NOT disability** — it is a developmental-assessment and navigation door for francophone children without a stated disability hook. Medium confidence, flagged for a scope judgment. `Clinique Bien grandir` (0–5 growth/development follow-up for children with no family doctor) is **out of scope** — generic primary care, no disability hook.
- **Centre de ressources communautaires de la Basse-Ville (Lowertown CRC)** — `https://crcbv.ca/` LOADED-OK 200; **56 pages enumerated via wp-json.** Francophone CRC not in the pool's CRC set (which has Olde Forge, EORC, WOCRC, ROSSS, Rideau-Rockcliffe, Orléans-Cumberland, Overbrook-Forbes). Camps + after-school + "Soutien et services aux résidents". **No disability-keyed page found in the 56-page enumeration** — record as a CRC to check, not as a disability find.
- **Patro d'Ottawa** · **Regroupement des partenaires francophones** · **Résidence Cartier Inc** · **Résidence Paquette** · **Résidence Springfield** · **Kinsmen Community Residence** · **Solution-s** · **Famille SKR Family** · **Heartfit Farm Holidays** — all from LaRessource's Est region; francophone specialised-DD agencies/residences, **none in the pool**.
- **Maison de la francophonie d'Ottawa (CMFO)** · **Service familial et counseling Ottawa / Family Services Ottawa** (`familyservicesottawa.org` LOADED-OK 200, 47 pages enumerated via wp-json — **no disability-keyed page found**; record as swept-not-found) · **Centre médical Sainte-Anne** · **Équipe de santé familiale communautaire de l'Est d'Ottawa** · **CALACS francophone d'Ottawa** · **Tel-Aide Outaouais** · **Société Alzheimer d'Ottawa et du comté de Renfrew** (grep clean; young-onset dementia is <65 so worth a scope check) — all RSSFE members, none in the pool.
- **Innovative Community Support Services (ICSS) — French Language Services stream** (`icss.ca/how-we-help/french-language-services/`, **403 Cloudflare from curl, not re-tried**). Pool O095 carries only ICSS *Employment Solutions*. Lead.
- **Centre de santé communautaire de l'Estrie** — RSSFE member; catchment likely Cornwall/SDG rather than Ottawa. **Verify catchment before treating as Ottawa.**

### LaRessource "Agences et services" — a francophone provider list, enumerated
`https://laressource.ca/fr/ressources/agences-et-services` — a province-wide searchable directory of francophone specialised DD agencies, filterable by region and by expertise (Autisme · Déficience intellectuelle · Double diagnostic · ETCAF · Problèmes concomitants · TED).
Pool O345 carries LaRessource as an *organisation* but **never enumerated its directory**.
- **Server-side POST does not work** (returns the unfiltered 97 KB shell, 0 items); it is a Joomla ZOO AJAX filter. **Method that worked: drive the form in a real browser and read the DOM** — select `Est` in the `Région` multiselect, submit `#zoo-filter-form-121`, then harvest `a[href*="/item/"]`.
- **Région = Est returns 37 agencies.** In-area new ones listed above; the rest are Kingston / SDG / Renfrew / Prescott-Russell / North Frontenac / Glengarry / Upper Ottawa Valley / Simcoe-North-Muskoka (out of area).
- **⚠ Currency caveat, measured:** the directory still lists four **"Centre d'accès aux soins communautaires" (CCAC)** entities — a body dissolved in 2017 (CCAC → LHIN → Ontario Health atHome). **This directory is STRONG for existence, demonstrably STALE for currency.** Do not take a LaRessource record as evidence a service runs.

---

## F. Corrections to FROZEN pool items (both sides quoted, per the brief)

### O178 — "respiteservices.com ceased operating 2025-04-01 with no clean single successor in Ottawa" → **the successor IS named, by the dead site itself**
- **What we carry (O178):** "…with **no clean single successor in Ottawa**."
- **What the source says:** `https://respiteservices.com/index.html` (LOADED-OK 200, 5,357 b) confirms the shutdown — "effective April 1, 2025, this site no longer operational. The Geneva Centre in Toronto … has made the difficult decision to end their role as owner and host" — and then publishes a **16-community host-agency table**, whose Ottawa row reads:
  > **Community: Ottawa · Host Agency: Service Coordination Support · Contact: Respiteservices@scsonline.ca**
- **Disposition:** the absence is refuted. Ottawa's respite door after the shutdown is **SCS at a dedicated address, `Respiteservices@scsonline.ca`** — an email we do not carry anywhere. **Method:** loaded the defunct site's own body rather than treating its status as settled.
- **Bonus:** the same table gives host agencies for **Halton (CWSDS), Peel (CDRCP, `infopeel.ca/respite`), Hamilton (Rygiel), Simcoe (Empower Simcoe / Catulpa), York, Durham** — six areas this project already covers. Worth a cross-area check.

### O128 — "easternontario.cioc.ca — liveness unresolved" → **RESOLVED: dead**
- `https://easternontario.cioc.ca/` and a deep record URL `.../record/OCR3638?Ln=fr-CA` both **302 → `https://www.cioc.ca/`**, the vendor's "OpenCIOC project" page. Same for `ottawa.cioc.ca` and `ottawa.cioc.ca/record/OCR2207?Ln=fr-CA`.
- **Grain + method:** host-level, two distinct hosts × two URL depths each, plain curl with a desktop UA, following redirects. Google still serves indexed record URLs for both hosts, which is what made them look alive. **Both Ottawa/Eastern-Ontario CIOC instances are retired.**
- **This makes `search.scsonline.ca` (section C) the live replacement seam.**

### O380 — "Other Carleton community-facing checks — nothing beyond what the pool already carries" → **REFUTED**
- **What we carry:** "nothing beyond what the pool already carries."
- **What the source says (ottawa.ca, first-party):** "**Ravens Adapted Multisport Camp – Carleton University** – offers an adaptive multisport camp for children and youth aged eight to 18 years old with physical disabilities" and "**Adaptive Sport for Children and Youth – Carleton Athletics** – offers adaptive sports and recreations programs for children and youth in Ottawa." Both link `athletics.carleton.ca` (LOADED-OK 200).
- **Why the absence failed:** it was fetch-scoped over Carleton's own surface, not enumerated against a third-party index that names Carleton programmes.

### O053 — "No literal /a-z-services page on ottawa.ca" → **true as written, but the conclusion drawn from it was wrong**
- The statement is accurate. What followed it — falling back to keyword search — was not necessary: **`https://ottawa.ca/en/sitemap.xml` is a 1,906-URL machine-readable enumeration** and was never tried. Recommend the pool note be amended so the next area does not repeat the fallback.

### O057 — "ottawa.ca French tree carries no content absent from the English tree" → **NOT SETTLED by my evidence, and the method that would settle it does not exist**
- Measured: `https://ottawa.ca/fr/sitemap.xml` returns **200 but 0 `<loc>` entries** — there is **no French sitemap**. French URLs exist only as `hreflang="fr"` alternates inside the EN sitemap (1,877 of 1,906 EN URLs have one; 29 do not).
- **Therefore a French-only node would be invisible to both the EN sitemap and the FR one.** O057's claim cannot be verified by any enumeration I could run. I am **not** asserting it is wrong — I am recording that its grain is unsupported. Downgrade it from a verified absence to an unverified claim.

---

## G. Verified absences and blocks (grain + method stated)

- **`ottawa.ca` Drupal JSONAPI is closed.** `https://ottawa.ca/jsonapi` → 200 / **212-byte Incapsula stub**. Grain: the single documented Drupal REST root. Method: curl `--compressed`, desktop UA. Not retried through a proxy because the stub is a WAF response, not a 404.
- **`ottawa.ca/en/sitemap` (HTML) is not usable** — same 212-byte stub. The **XML** at `/en/sitemap.xml` is. A finder testing only the HTML path would wrongly conclude no sitemap exists.
- **`https://www.esantementale.ca` / eMentalHealth.ca (CHEO's own Ottawa-Carleton mental-health directory, French + English, with a "Garde répit et services de garde d'enfants" taxonomy node, heading ID=81) is CAPTCHA-GATED.** Curl is redirected to `index.php?m=captcha`; a real browser shows "Due to increased bot activity, please complete the simple captcha below to proceed." **I did not complete it — solving CAPTCHAs / bot-detection is out of bounds for me.** This index is therefore **UNSWEPT, not empty.** It is CHEO-run, Ottawa-scoped and bilingual, so it is likely a high-yield seam — **it needs a human, or an explicit human-in-the-loop decision, to open.** Flagging rather than working around it.
- **`icss.ca` 403s** (JS/cookie challenge) — ICSS French Language Services page not read. One client only; not retried.
- **`laressource.ca` server-side search returns nothing**; only the browser-driven DOM route works (documented in E).
- **`copiso.org` does not resolve** from two independent clients (curl `000`; r.jina.ai `422 Could not resolve hostname`). **Not recorded as dissolved** — Wayback CDX shows 200 on 2026-01-16. Registry, not another domain probe, per the brief.
- **`lephenix.ca` — Le Phénix has PERMANENTLY CLOSED.** Own site, quoted: "**Le Phénix est présentement fermé. Aucune mise à jour du contenu n'a été effectuée depuis 2021**" and "Veuillez noter que l'organisation Le Phénix a fermé ses portes de façon permanente. Les ressources sur le site Web demeurent toutefois disponibles jusqu'à nouvel ordre." It was an **Ontario-wide francophone disability organisation founded 1986** ("Un organisme de bienfaisance francophone qui dessert l'Ontario depuis 1986", promoting "l'intégration sociale des personnes francophones vivant une situation de handicap"). **The site is fully live and looks operational** — exactly the brief's "quietly ended but still has a live-looking page" pattern. **Record as CLOSED so we never route a family to it.** (Not in the pool; grep clean.)
- **`ottawa.ca` still routes families to the DEAD respiteservices.com.** The City's special-needs resources page links `respiteservices.com` under Respite — "Respite Services – offers respite services for children and adults with developmental disabilities and/or autism" — sixteen months after the service shut down. A live municipal page carrying a dead referral. Worth carrying as a caveat on any Ottawa respite answer.
- **No result cap observed on `search.scsonline.ca`** across 44 nodes paginated to exhaustion (sizes 0,1,4,5,6,7,8,9,11,12,14,16,17,18,19,25,26,27,29,30,31,33,36,40,42,46,48,86,95,108,174). No round number repeated across unrelated queries. Stated as measured, not as proof no cap exists.
- **Two taxonomy nodes are genuinely EMPTY** in the SCS index: `Legal and Advocacy|Guardianship and Power of Attorney` = **0 records** and `Legal and Advocacy|Public Guardian and Trustee` = **0 records**. Grain: this index, Ottawa, 100 km, both languages. **This is a real gap in Ottawa's own routing infrastructure** — the two nodes a family faces at the age-18 capacity transition are the two with nothing behind them. Not an absence of the service (the OPGT is provincial and already carried); an absence of any *local* referral, which is itself the finding.
---

## H. POST-WRITEUP CORRECTIONS (the nav crawl finished after sections A–G were written)

**Read this section before trusting the method claims in A–G.** The background nav-tree crawl completed after I had already written up, and it invalidated three things I asserted. Recording them against myself.

### H1. My Angle 3 nav-tree enumeration did NOT converge
The crawler stopped because it hit **my own cap of 260 visits, with 276 URLs still queued** — not because the tree was exhausted. **The sitemap enumeration (1,906 URLs) IS complete; the nav-tree walk that supplements it is roughly half-done.** Anyone continuing should re-run `crawl.py` with a higher cap; it caches to disk and resumes.

### H2. The client-failure rate on ottawa.ca is far worse than I reported — 55%, not 5%
I originally wrote "6 of 126 blocked". Final measured state of 286 crawled pages:

| Outcome | Count | Share |
|---|---|---|
| **Real article content** | **128** | **45%** |
| Nav-only partial render (full nav, **no article body**) | 35 | 12% |
| Incapsula "Pardon Our Interruption" blocked-200 | 30 | 10% |
| Tiny / empty body (<900 b) | 93 | 33% |

**The nav-only class is the dangerous one and I missed it initially.** `…/earlyon/support-your-childs-development` came back as 3,906 bytes of perfectly-formed navigation with the article silently absent — it passes a byte-size check, passes a blocked-string check, and reads like a thin page. It is exactly the brief's first measured blocked-200 variant ("a proxy 200 carrying only navigation chrome"). The browser returned the real body. **Screening a crawl for the interstitial string and a byte floor is NOT sufficient for this host; you must check for article prose.**

### H3. ⚠ My `wp-json` enumerations were NOT enumerations — and one of my absences was wrong
I wrote that `familyservicesottawa.org` was swept at "47 pages … no disability-keyed page found." **That was not a valid sweep.**
- `wp/v2/pages` returns `x-wp-total: 47`, and the header confirms 47 is *all* of that post type — so the endpoint looked authoritative.
- But `https://familyservicesottawa.org/services/financial-empowerment-program/` is **LIVE (200, 28,302 b)**, linked from ottawa.ca, and **is not among the 47**.
- Cause: `wp/v2/types` shows the site registers a **custom post type `services`**. The entire service catalogue lives there. Re-enumerated: **`wp/v2/services` returns 31 services** — the real catalogue, invisible to the pages endpoint.
- **Corrected finding for FSO:** 31 services enumerated (Counselling streams, Parenting programs, Around the Rainbow 2SLGBTQI+ streams, Supervised Access, Transitional Support, Anti-Violence, **Financial Empowerment Program**). **No disability-specific stream** — that absence now stands, but on the right post type.
- **Bounded, not universal:** I re-checked the other two. `cscvanier.com` and `crcbv.ca` register no service-like custom post type (their services genuinely are `page`s), so the 31-page and 56-page sweeps in section E stand. Only the FSO claim was defective.
- **Generalisable lesson for the brief:** "WordPress `wp-json` REST beats site search" is true, but `wp/v2/pages` **is not an enumeration of a site** — and `x-wp-total` will confirm a complete count *of the wrong set*. **Always call `wp/v2/types` first, then enumerate every content-bearing type.**

### H4. ottawa.ca hides whole sections behind `?page=NNNNNNN` query-string URLs
The nav links section landing pages as e.g. `…/financial-and-social-assistance?page=1014471` ("Help paying for health services"), `?page=1014473` ("Other supports and community resources"), `?page=1014105`, `?page=3036440`. **These query-string nodes are absent from `sitemap.xml` entirely** — which is exactly why the sitemap showed only 23 URLs under `family-and-social-services`. Sitemap ∪ nav-crawl is mandatory here; neither alone reaches the tree.

### H5. Additional NEW City of Ottawa candidates surfaced by the completed crawl
All grep-clean against `data/local_resources.csv` + `data/programs.csv`, none among the 396 pool names:
- **Outreach and Mobile Services Team** — City of Ottawa, `…/financial-and-social-assistance/outreach-and-mobile-services-team`. Mobile delivery of social assistance. Disability hook to be read.
- **Catherine Street Community Service Hub** — City of Ottawa, `…/financial-and-social-assistance/catherine-street-community-service-hub`.
- **Employment and Social Service Centres** — City of Ottawa; the physical intake network behind OW/EHSS. A routing fact the pool lacks.
- **Food programs** — City of Ottawa, `…/financial-and-social-assistance/food-programs` (pool has O367–O369 on food, but not the City's own page).
- **Financial empowerment** — City of Ottawa page, `…/financial-and-social-assistance/financial-empowerment`. It names three external doors we do not carry:
  - **EBO Financial Education Centre** (`centre-ebo.com/our-services/?lang=en` **LOADED-OK 200, 275,942 b**) — *Entraide Budgétaire Ottawa*, a **francophone-origin** financial-counselling body. **Angle 6 × Angle 3 convergence, found through the English tree.**
  - **Family Services Ottawa — Financial Empowerment Program** (see H3).
  - **Benefits wayfinder** (Prosper Canada) and **Making the most of your money** (`yourtrove.org/courses/`) — free benefits-screening tools. **Directly adjacent to this project's own job**; worth a look by the owner independent of Layer 1.
- **Ottawa Child and Youth Initiative — "Growing Up Great"** — named on the City's EarlyON `support-your-childs-development` page (browser-read). Local coalition; not disability-specific.
- **EarlyON structure (partially closes pool O304's residual gap):** the City's EarlyON section has four children — `find-earlyon-centre` (**the operator list**), `indigenous-led-earlyon-child-and-family-programs`, `support-your-childs-development`, `contact-us`. I confirmed the section shape but **did not enumerate the operator list itself** — `find-earlyon-centre` is still un-read. **O304 remains open; the path to close it is now known.**
- **Ottawa Paramedic Service — Request for non-emergency transfer** — a real City intake form, but screening questions route every urgent/mental-health case to CACC at 613-739-1918. **Out of scope** as a family-facing disability service (facility-to-facility, staff-initiated); recorded so it is not re-found.
