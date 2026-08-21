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

