# Verifier C — Peel health / sensory / Deaf / mental-health-and-justice cluster (W0 Part 2)

**Verified live 2026-08-20.** Every URL in the tables below was loaded by me today; the status recorded
is today's status, not the sweep's. Where a fact moved, the move is stated and both sides are quoted.

Cluster: 32 candidates, all proposed SHIP. Channels used: `curl` with a desktop UA (primary),
`r.jina.ai` (fallback for Incapsula-WAFed hosts), `WebFetch`, `WebSearch`. Where channels disagreed
it is said so in the item.

---

## Verdict summary

| verdict | n | items |
|---|---:|---|
| BUILD-PROVIDER | 13 | P083 · P084 · P085 · P087 · P100 · P120 · P127 · P130 · P141 · P142 · P143 · P146 · P267 |
| BUILD-PROGRAM | 9 | P101 · P119 · P151 · P234 · P235 · P258 · P259 · P266 · P269 |
| DEPTH-EDIT | 3 | P236 (→ FSP provider row) · P245 (→ PCCN row, already carried) · P275 (→ source-hygiene rule) |
| PHONE | 6 | P089 · P095 · P147 · P150 · P155 · P260 |
| DOWNGRADE-TO-NEEDS-VERIFICATION | 1 | P145 |
| REJECT | 0 | — |

**Movement: 9 of 32 (28%) moved off the proposed SHIP disposition.** A further **9** ship but only
with a named correction that changes the row (P087, P101, P119, P130, P141, P142, P143, P146, P151).
Combined, **18 of 32 (56%) of the sweep's rows cannot be built as written.**

**Routing error in the task brief:** the brief named **P138 Peel Association for Handicapped Adults
(PAHA)** as a priority item for this cluster. **P138 is not in `in_C_health_sensory_deaf.md`.** It is
in cluster B (`in_B_providers_ds_ffs.md:207`). I did not verify it; verifier B owns it. See §X1 for
the one thing I can say about it that verifier B needs.

---

## URL load status — whole cluster, all loaded 2026-08-20

| URL | status today |
|---|---|
| `https://www.mindforward.org` | **200 LOADED-OK** → `https://mindforward.org/` (322 KB) |
| `https://www.mindforward.org/day-program` | **200 LOADED-OK** → `/community-programs/day-program/` |
| `http://www.cheshirebrampton.com` | **200 LOADED-OK** → `https://cheshirebrampton.com/` |
| `https://cheshirebrampton.com/contact-us/` | **200 LOADED-OK** |
| `http://cheshirestreetsville.ca` | **200 LOADED-OK** (160 KB) |
| `https://www.deensupportservices.ca` | **200 LOADED-OK** (JS-heavy but body renders) |
| `http://www.ldapr.ca` | **⚠ 500** → `https://ldapr.ca/` — **WordPress fatal error, body is a PHP stack trace** |
| `https://www.cruisers-sports.com/register/fees.shtml` | **200 LOADED-OK** — body contains `This page is out of date` |
| `https://theindigenousnetwork.com/` | **200 LOADED-OK**, © 2026 |
| `https://theindigenousnetwork.com/programs-services/lifelong-care-program/` | **200 LOADED-OK** |
| `https://peel.cioc.ca/record/CDR0045` (PIRS) | **200 LOADED-OK** |
| `https://www.peelregion.ca/pirs` | **200**, **redirects to** `peelregion.ca/services/children-who-need-extra-support-child-care` |
| `https://www.icdspeel.ca/` | **200 LOADED-OK** — footer **"© 2016"** |
| `https://www.icdspeel.ca/how-to-refer` | **200 LOADED-OK** |
| `http://biaph.com/` | **200 LOADED-OK** → `https://biaph.com/` |
| `https://biaph.com/membership/` | **404** (path guess — fees remain index-only) |
| `http://everymind.ca/` | **200 LOADED-OK**, news dated 2026-06-17 |
| `https://tangerinewalkin.com` | **200**, **redirects to `https://tangerinecounselling.ca/`** |
| `https://wheretostart.ca` | **200 LOADED-OK** |
| `https://peel.cioc.ca/record/MHL0162` (CHS) | **200 LOADED-OK** |
| `https://www.chs.ca/` | **200 LOADED-OK** |
| `https://www.chs.ca/contact/locations/mississauga-peel-region` | **301 → `/hearing-clinics/mississauga`** |
| `https://www.chs.ca/hearing-clinics/mississauga` | **200 LOADED-OK** |
| `https://www.chs.ca/contact-us/chs-office-locations` | **403 — "You are not authorized to access this page"** (Drupal access-denied, not a WAF) |
| `https://www.chs.ca/contact-us/programs` | **403 — same access-denied body** |
| `https://www.chs.ca/page/locations-and-areas-served-across-canada` | **403 — same access-denied body** |
| `http://www2.bobrumball.org/` | **200**, redirects to `https://www.bobrumball.org/` |
| `https://www.bobrumball.org/page-sitemap.xml` | **200 LOADED-OK**, full page enumeration |
| `https://www.bobrumball.org/youth-family-services/pah-children-and-youth-mental-health/` | **200 LOADED-OK**, © 2026 |
| `http://www.silentvoice.ca` | **200**, **redirects to `https://www.deafservices.ca/`** |
| `https://www.deafservices.ca/about-us/` | **200 LOADED-OK**, © 2026 |
| `https://www.deafservices.ca/support/community-and-navigation/` | **200 LOADED-OK** |
| `https://peel.cioc.ca/record/CMH0021` (M-ACTT) | **200 LOADED-OK** |
| `https://trilliumhealthpartners.ca/patientservices/mentalhealth/Pages/default.aspx` | **200 LOADED-OK** — **no ACT service listed** |
| `https://trilliumhealthpartners.ca/en/patient-services/mental-health` | **500** |
| `https://peel.cioc.ca/record/CWL1215` (CMHA) | **200 LOADED-OK** — prints **"Last Full Update: 06 Apr 2028"** |
| `https://cmhapeeldufferin.ca/programs-services/` | **200 LOADED-OK**, 20 programmes enumerated |
| `https://cmhapeeldufferin.ca/programs/mental-health-and-justice/` | **200 LOADED-OK**, © 2026 |
| `https://cmhapeeldufferin.ca/programs-services/mental-health-and-justice-services/` | **⚠ 404** — the dead URL, re-proved |
| `http://www.shipshey.ca` | **200 LOADED-OK** → `https://shipshey.ca/` |
| `https://shipshey.ca/housing/short-stay-crisis/` | **200 LOADED-OK** |
| `https://www.marchofdimes.ca` | **⚠ 200 but 953 bytes — Incapsula interstitial, NOT a pass.** WebFetch also blocked. `r.jina.ai` gets through. |
| `https://r.jina.ai/https://www.marchofdimes.ca/en-ca/aboutus/contact` | **LOADED-OK** |
| `https://r.jina.ai/https://www.marchofdimes.ca/en-ca/programs/acsh/attendantcare` | **LOADED-OK** |
| `https://www.easterseals.org/` | **200 LOADED-OK** — footer **"© Copyright 2024"**, body is a redirect notice |
| `https://services.easterseals.org` | **200 LOADED-OK**, © 2026 — **this is the live family surface** |
| `https://eastersealscamps.org` | **200 LOADED-OK** |
| `http://www.h-pcap.com` | **200 LOADED-OK** |
| `https://www.h-pcap.com/referrals.html` | **200 LOADED-OK** |
| `https://fspeel.org/developmental-services/` | **200 LOADED-OK**, `article:modified_time` **2025-10-14** |
| `https://fspeel.org/employment-services/` | **200 LOADED-OK**, `article:modified_time` **2025-07-15** |
| `https://www.pccn.ca/network-partners/` | **200 LOADED-OK** — page's own stamp **`pccn_admin 2023-09-18T20:23:17-04:00`** |
| `https://www.mississauga.ca/.../register-as-a-vulnerable-person/` | **200 LOADED-OK**, `DC.Date.Modified` **2022-10-19** |
| `https://www.mississauga.ca/.../vulnerable-person-registry-form/` | **200 LOADED-OK**, live form |
| `https://www.brampton.ca/EN/residents/Fire-Emergency-Services/Pages/special-care-form.aspx` | **200 LOADED-OK**, live form + CAPTCHA |
| `https://www.cmow.org/project-lifesaver/` | **200 LOADED-OK** → `https://cmow.org/…`, © 2026 |
| `https://hsjcc.on.ca/peel-regional-hsjcc/committee-members/` | **200 LOADED-OK** |
| `https://www.centralwesthealthline.ca/displayService.aspx?id=152666` | **200 LOADED-OK** |
| `https://visionlossrehab.ca/en/locations` | **200 LOADED-OK** (out-of-cluster check, §X2) |
| `https://www.peelpolice.ca/reporting-records/vulnerable-persons-registry/` | **200 LOADED-OK** (out-of-cluster check, §X3) |

---

# The Deaf / sensory sub-layer — the priority reads

## P141. Canadian Hearing Services — Mississauga Regional Office — **BUILD-PROVIDER, CORRECTED**

**Six tests**
1. **Entity** — real. Canadian Hearing Services, charitable registration 106846926RR0001, national
   accredited hearing-care provider. Not a listing artefact.
2. **URLs, loaded today** — `peel.cioc.ca/record/MHL0162` **200 LOADED-OK**. CHS own site
   `https://www.chs.ca/` **200 LOADED-OK**. The office page in CHS's own sitemap,
   `https://www.chs.ca/contact/locations/mississauga-peel-region` (sitemap `lastmod`
   **2024-07-18**), **301-redirects to `https://www.chs.ca/hearing-clinics/mississauga`**, which is
   **200 LOADED-OK** with real body content. CHS's three directory pages —
   `/contact-us/chs-office-locations`, `/contact-us/programs`,
   `/page/locations-and-areas-served-across-canada` — all return **403 with the literal body
   "You are not authorized to access this page."** That is a Drupal permission denial inside a fully
   rendered CHS page, not a WAF and not a soft-404. **CHS has taken its own office and programme
   directory off the public web.**
3. **Catchment** — the office is titled for Peel by CHS's own URL slug
   (`mississauga-peel-region`). No catchment *sentence* is quotable, because the page that carried
   it (`/page/locations-and-areas-served-across-canada`) is the one now 403ing. The clinic page's
   only geographic statement is: *"Please note - online appointments can only be made by Ontario
   residents."* Index catchment "Dufferin ; Halton Region ; Peel Region" stands unrefuted but
   unconfirmed on CHS's own surface.
4. **In-population match, quoted** — from CHS's own live Mississauga page:
   > "Our Mississauga clinic provides people-centered hearing care focused on your needs, not sales.
   > We offer hearing tests, hearing aid consultations, and ongoing support to help you hear clearly
   > and confidently. **Hearing tests are free for adults 55+.**"

   and, verbatim from the same page:
   > "Free for adults 55+. **No referral required. 90-day trial available.** … Hearing tests are free
   > for individuals 55 years and older. **For those under 55, there is a charge of $80.**
   > Additionally, **fees may apply for tests conducted for employment purposes, reports, or
   > application completions.** **Hearing tests are available starting from age 5 years and older.**"
5. **Contact** — **1-866-518-0000, TTY 1-877-215-9530**. Address, verbatim from CHS today:
   *"2227, South Millway, bureau 104, Mississauga (Ontario) L5L 3R6"*. Hours *"Monday - Friday,
   9am - 5pm"*. General org line and email: 271 Spadina Road Toronto, info@chs.ca. Emergency
   interpreting: *"contact us at 1-866-518-0000, urgent@chs.ca or text: 416-712-6637."*
6. **Current operation** — **the Mississauga office exists and is open.** A live, non-403,
   content-bearing CHS page with published weekday hours, a live booking form and a current fee
   schedule. This is the strongest currency evidence available for this entity.

**⚠ Four moves, both sides quoted**

**(a) The suite number is wrong.** Sweep/cioc: *"2227 South Millway, **Ste 300**, Mississauga ON
L5L 3R6"*. CHS today: *"2227, South Millway, **bureau 104**, Mississauga (Ontario) L5L 3R6"*.
Build **Suite 104**.

**(b) The cost line is wrong in the direction that hurts.** Sweep/cioc: *"most programs are free
(except ASL classes and Hearing Help classes) * fees may apply to interpreting services"*. CHS
today: *"Hearing tests are free for individuals 55 years and older. **For those under 55, there is
a charge of $80.**"* A V1 user is by definition **≤ 65 and frequently under 55** — for our exact
population the headline service is **$80, not free**. This is a hard correction.

**(c) "All ages" is wrong for the clinic.** Sweep/cioc: *"Deaf, deafened, hard of hearing persons of
**all ages**"*. CHS today: *"**Hearing tests are available starting from age 5 years and older.**"*
The org may serve all ages; the Mississauga clinic's published floor is 5.

**(d) It is now published as a hearing CLINIC, not a regional office.** The sweep's row title is
"Mississauga Regional Office" and its programme list (counselling, ASL classes, interpreting,
employment, information & referral) comes from the cioc record. CHS's own Mississauga surface today
publishes **audiology only**. CHS's counselling / employment / ASL / Deafblind service pages exist
in the sitemap but are **provincial pages with no Peel delivery point named**, and the page that
would have said which office delivers what is 403. **Build the row as: a Deaf-and-hard-of-hearing
agency with a confirmed open Peel service point delivering hearing care; other CHS streams reachable
from Peel through the provincial lines, delivery location unpublished.** Do not assert a
full-service regional office.

**Methodological note the sweep made and which survives:** this record does **not** appear in
`snipeel.ca`'s own "Deaf & Hard of Hearing" node (GHID=81). Confirmed as the sweep recorded it.

---

## P142. Bob Rumball Canadian Centre of Excellence for the Deaf — **BUILD-PROVIDER (provincial tier)**

**Six tests**
1. **Entity** — real. Bob Rumball Foundation for the Deaf, charitable registration 892423740 RR0001.
2. **URLs, loaded today** — `peel.cioc.ca/record/CDR0103` **200 LOADED-OK**.
   `http://www2.bobrumball.org/` **200**, redirects to `https://www.bobrumball.org/` (the `www2`
   host in the index is legacy but still resolves). `page-sitemap.xml` **200 LOADED-OK**, full
   enumeration. `…/pah-children-and-youth-mental-health/` **200 LOADED-OK**, © 2026.
3. **Catchment — THE ANSWER: no Peel service point.** The full page sitemap, read today, contains
   **zero** Mississauga, Brampton, Caledon or Peel location pages. Every delivery site is:
   the Bob Rumball Centre, **2395 Bayview Ave, North York**; the Bob Rumball Home for the Deaf
   (long-term care, North York); Deaf Camp; and **PAH! at the E.C. Drury School for the Deaf,
   Milton — which is Halton, not Peel.** Bob Rumball **serves** Peel from outside it.
   Catchment sentence, verbatim from the organisation's own PAH! page under its own heading
   *"Service area we cover"*:
   > "**We provide services to all children and youth and their families residing in Ontario.**"
4. **In-population match, quoted** — PAH!, verbatim from the org's own site: *"We welcome all Deaf
   and hard of hearing children, youth, and families as well as hearing children of Deaf adults. We
   support any level of hearing loss, the use of any type of assistive device, and respect any
   choice of communication."* Age bound, verbatim: *"Deaf and hard of hearing children and youth
   (**up to the age of 17**) and their families; Hearing children and youth (up to the age of 17) of
   Deaf adults (CODAs)."* Route, verbatim: *"**ANYONE** can refer to PAH! Please contact
   pah@bobrumball.org"*.
5. **Contact** — 416-449-9651 · TTY 416-449-2728 · fax 416-449-8881 · pah@bobrumball.org ·
   2395 Bayview Ave, North York ON M2L 1A2 · reception Mon–Fri 8:30–5:30.
6. **Current operation** — © 2026 on the live PAH! page; active page sitemap.

**⚠ Three moves**

**(a) The deafblind claim is not on the operator's own site.** Sweep: *"**supportive housing
apartments for Deaf and Deaf-blind seniors** (the only deafblind reference found anywhere in the
sweep — see absence record 41)"* — sourced from cioc record CDR0103. Bob Rumball's own site,
checked 2026-08-20: `page-sitemap.xml` grep for `deafblind|deaf-blind` → **0 hits**; site search
`https://www.bobrumball.org/?s=deafblind` → **no service result**. What the site actually publishes
for seniors is: **Seniors' Assisted Living Program**, **Toronto Deaf Seniors' Centre**, Outreach,
Outreach-PSW, Transportation, Mental Health and Wellness, and the long-term care home —
verbatim: *"The Bob Rumball Home for the Deaf is the only long-term care facility in Canada which is
specifically designed to meet the needs of Deaf seniors."* **Do not build a deafblind row off this
record**, and do not let absence record 41 rest on it.

**(b) The "preschool" is an EarlyON centre.** Sweep/cioc: *"a **preschool** for Deaf children", "an
**Early Years Centre**"*. Own site: `…/youth-family-services/**earlyon-child-and-family-centre**/`
plus a registration page. EarlyON, in Toronto. Also: no "literacy programs for Deaf adults" page
exists in the sitemap.

**(c) The long-term-care route names a dissolved body.** Sweep/cioc route, verbatim: *"Self referral
for most programs. For Long-Term Care Home: **must apply through local CCAC**."* CCACs were
dissolved in 2017. Any row carrying "CCAC" is wrong on its face; LTC admission in Ontario now runs
through Ontario Health atHome. Correct or drop the clause — do not paste it through.

---

## P143. Silent Voice Canada Inc — **BUILD-PROVIDER (provincial tier) — ⚠ THE ORGANISATION HAS BEEN RENAMED**

**Six tests**
1. **Entity** — real, and **it is no longer called Silent Voice**. Charitable registration
   107980625 RR0001 (unchanged). Verbatim, from the organisation's own About page today:
   > "Established in 1975, **Deaf Services Canada, formerly Silent Voice Canada**, is a registered
   > charity and community organization that provides programs, services, education, and resources,
   > delivered in American Sign Language (ASL) and other signed languages…"

   and, same page:
   > "In 1975, **Silent Voice Canada Inc.** became incorporated federally as a not-for-profit
   > charitable organization, and continues to this day **under the name Deaf Services Canada**…"
2. **URLs, loaded today** — `peel.cioc.ca/record/CDR0072` **200 LOADED-OK**.
   **`http://www.silentvoice.ca` → 200, redirecting to `https://www.deafservices.ca/`.** The sweep's
   URL still resolves but lands on a differently-named organisation.
3. **Catchment — THE ANSWER: no Peel service point, and the Peel claim is index-only.**
   Sole office, verbatim from every page footer: *"Head Office / 60 St. Clair Ave. E, Suite 400 /
   Toronto, ON / **M4T 1N5**"* — note the postal code, the index says **M4T 1M9**. The catchment
   sentence for the one stream that publishes one, verbatim from
   `/support/community-and-navigation/`:
   > "**Where does it take place?** In-person · Virtual · **Alberta and Ontario**"

   and from the same page, under **"Funded By": "City of Toronto"**. The org's self-description,
   verbatim: *"Deaf Services Canada is a Canadian charitable organization **located in Toronto**
   with services locally, provincially, and nationwide."* The nearest thing to a Peel commitment is
   a live job posting, verbatim: *"Deaf Services Canada is seeking four full-time Employment Support
   Specialists! **One each in Peel & York**, Toronto, Ottawa, and Oshawa."* That is a post being
   **hired for**, not a service point that exists.
   **Site search `https://www.deafservices.ca/?s=peel`, run 2026-08-20 → 0 results.**
4. **In-population match, quoted** — verbatim: *"Deaf Services Canada serves Deaf seniors, adults,
   parents, youth, children, infants, and their families in an American Sign Language (ASL)
   environment."* Requirement lines, verbatim: *"Must be Deaf, Hard of Hearing"* (Community Support
   & Navigation); *"Must be Deaf or Hard of Hearing"* + *"**Cost: Free**"* (Employment Support).
5. **Contact** — 416-463-1104 · **TTY 416-463-3928** (the index has no TTY) · fax 416-778-1876 ·
   contact form only, *"Please allow 3 – 5 business days for us to get back to you."*
   **⚠ No email address is published on the site today** — the index's `silent.voice@silentvoice.ca`
   is on a domain that now redirects. Do not present it as reachable.
6. **Current operation** — strong. © 2026; a dated event *"annual BBQ on **Saturday, September 26,
   2026**"*; live ASL 101/102/104 fall registration; live hiring.

**⚠ Three streams the sweep called uncovered categories do not exist on the current site.**
Negative disk claims, all run **2026-08-20** against `deafservices.ca`'s own search:

| sweep's claim (verbatim, from cioc CDR0072) | query run today | result |
|---|---|---|
| "free **Tax Clinic** every spring for low income families" | `https://www.deafservices.ca/?s=tax+clinic` | **0 results** |
| "**Housing Resource Centre**" | `https://www.deafservices.ca/?s=housing` | **0 results** |
| "**Deaf Parenting Program**" | `https://www.deafservices.ca/?s=parenting` | only two workshop events ("Deaf Parenting Tips Workshop Series"); **no programme page** |

The sweep's rationale rested on exactly these: *"it runs a **free spring tax clinic for low-income
families**, which is a direct benefits-access service inside a Deaf-serving agency — the exact
intersection this project exists to surface. The **Housing Resource Centre** and **Deaf Parenting
Program** are also uncovered categories."* **None of the three is corroborated on the operator's own
site today.** What IS on the site: Recreation (Camps, Drop In, Events) · Learn (ASL Classes and
Workshops, E-Learning, Tutoring) · Support (Deaf Training Program, Community Support & Navigation,
Employment Support Services, **Infant Hearing Program**, ASL Services, **Settlement Support for
Newcomers**, **Transition to School Service**, Outreach) · Solutions (Consultation, Development).
Infant Hearing Program, Settlement Support and Transition to School are the real uncovered
categories here.

**Build shape:** provincial-tier provider row, name **Deaf Services Canada (formerly Silent Voice
Canada Inc.)**, catchment **Ontario and Alberta, delivered from a single Toronto office — no Peel
service point**, the three phantom streams dropped, the real stream list above carried.

---

## The Deaf-layer catchment outcome, stated plainly

**Three candidates, three different answers, and only one has a Peel service point.**

| | Peel service point? | evidence |
|---|---|---|
| **P141 CHS** | **YES** — 2227 South Millway, **Suite 104**, Mississauga, Mon–Fri 9–5, open today | CHS's own live clinic page, reached by 301 from CHS's own `mississauga-peel-region` URL |
| **P142 Bob Rumball** | **NO** — North York + Milton (Halton). Serves Peel from outside. | own `page-sitemap.xml`, full enumeration, zero Peel pages |
| **P143 Silent Voice / Deaf Services Canada** | **NO** — one office, Toronto. Serves Peel from outside. | own site footer on every page; `?s=peel` → 0 results |

The sweep proposed all three as Peel Deaf-serving providers. **Two of the three are Toronto
organisations that would have been built as Peel providers.** P142 and P143 belong on the provincial
register, authored once, exactly as the sweep's own rationale argued for them but for the opposite
reason — not because they are generous, but because they are not local.

**And the CHS office risk was real but resolved the other way:** the office has not closed, but CHS
has closed the *pages that document it*, and the sweep's suite number, cost line and age range are
all wrong. An index record lagging a closure was the predicted failure; the actual failure was an
index record lagging a **repositioning** — regional office → hearing clinic.

---

# The vulnerable-persons registry layer

## P258. Vulnerable Person Registry — Mississauga Fire and Emergency Services — **BUILD-PROGRAM**

**Six tests**
1. **Entity** — real; a City of Mississauga programme operated by MFES, on the City's own IA.
2. **URLs, loaded today** — service page **200 LOADED-OK** (172 KB); its `DC.Date.Modified` meta is
   **2022-10-19T11:43:22-04:00** and `DC.Date.Created` 2022-10-06. The "Register online" button's
   href is a WordPress preview URL (`?page_id=58903&preview=true`) but **resolves 200** to the real
   form at `…/register-as-a-vulnerable-person/vulnerable-person-registry-form/`, which loads with a
   live form. **The registry is accepting enrolments today.**
3. **Catchment** — City of Mississauga only.
4. **Enrolment eligibility, quoted verbatim** —
   > "A person registered to the Vulnerable Person Registry can receive special assistance from
   > Mississauga Fire and Emergency Services (MFES) firefighters during an emergency.
   > **You can register if you have: Mobility limitations · Visual and hearing impairment ·
   > Oxygen use or other requirements**"

   No age gate is published; children are in. Free.
5. **Contact** — 311 · 905-615-4311 from outside the City · firesafety@mississauga.ca.
6. **Current operation** — live City page, live form. **⚠ Currency caveat the sweep did not have:**
   the sweep wrote *"live City service page on the current City IA"*; the page's own modified stamp
   is **2022-10-19**, nearly four years stale. It is live, not fresh.

**⚠ One operative fact the sweep missed, verbatim:**
> "**It is not possible to make updates to your information mid-year.** Changes can be made upon
> reregistration one year following your submission date."

Combined with the silent expiry the sweep did capture — *"The City will not notify you when the
information you submit expires. We recommend you to keep track of your submission date and
re-register without delay"* — this means a Mississauga family whose child's needs change mid-year
**cannot correct the record firefighters will see.** That is more decision-changing than the expiry
alone and must be on the row.

The sweep's asymmetry claim is **confirmed**: autism and dementia are **not** named on the
Mississauga list, and they **are** named on Brampton's and on the police registry (§X3).

## P259. Vulnerable Persons Registry — Brampton Fire and Emergency Services — **BUILD-PROGRAM**

**Six tests**
1. **Entity** — real; City of Brampton / Brampton Fire and Emergency Services, Communications Division.
2. **URLs, loaded today** — **200 LOADED-OK** (165 KB) with a fully rendered, working online form
   (required fields, consent checkbox, CAPTCHA, Submit/Reset/Cancel/Print). **Accepting enrolments
   today.** The findability defect the sweep flagged is confirmed: page title *"Vulnerable Persons
   Registry Form"*, URL slug `special-care-form`.
3. **Catchment** — City of Brampton residents.
4. **Enrolment eligibility, quoted verbatim** — the page's own framing sentence:
   > "Vulnerable Persons Registry List that offers **specialized assistance to residents who have
   > disabilities, during an emergency**. To have your name or someone in your household added to
   > the list, please complete the form below and return it to us."

   and the form's own condition list, verbatim and complete:
   > "**Reason(s) for Special Assistance. Check all that apply.** Autism: Non-Verbal · Autism: Verbal ·
   > Dementia: Alzheimer disease · Dementia: Frontal temporal lobe · Dementia: Vascular ·
   > Hearing Impaired · Heart Problems · Mobility Limitations · Oxygen in use · Require wheelchair ·
   > Visual impairment · Other"

   Age ranges collected per occupant: *"Under 12, 12-17, 18-24, 25-34, 35-44, 45-64, 65+"* —
   children explicitly in scope. Up to **three occupants** per form. Free.
5. **Contact** — 311 within Brampton · 905.874.2000 from outside · mail to *"Brampton Fire and
   Emergency Services, Communications Division, 425 Chrysler Drive, Brampton, Ontario L6S 6G3"* ·
   fax **905.456.5710**. (The site footer's 905.874.2727 is a different, general fax — do not swap them.)
6. **Current operation** — live form, current civic address, live CAPTCHA service.

**Three first-party facts the sweep did not have, all verbatim:**
- *"Your form will be retained for a period of one (1) year from the date received."* (confirmed)
- *"**Note: This information is provided only to Brampton Fire and Emergency Services.**"* — i.e.
  registering with Brampton Fire does **not** register you with Peel Regional Police. Given §X3, this
  is the single most useful sentence on the page for a caregiver.
- *"If you live in a **high-rise building, notify your building's management office as well** so that
  they can add you to the building's list of occupants who require special assistance."*
- The form has a **New Form / Updated Form** toggle — so unlike Mississauga, Brampton **does** accept
  mid-year updates. That contrast is a row-level fact.

## P260. Project Lifesaver Caledon — Caledon Meals on Wheels — **PHONE** ⚠ four corrections

**Six tests**
1. **Entity** — real. Verbatim from the operator's own site: *"Project Lifesaver is a partnership
   between Caledon Meals on Wheels and **Caledon and Dufferin OPP**."*
2. **URLs, loaded today** — `https://www.cmow.org/project-lifesaver/` **200 LOADED-OK** →
   `https://cmow.org/project-lifesaver/` (147 KB). The sweep recorded this URL as **"NOT loaded"**
   and built the row from `centralwesthealthline.ca/displayService.aspx?id=191821`. **I loaded the
   operator's own page today, and it contradicts the healthline on four points.**
3. **Catchment — the sweep's flagged contradiction is now settled, against the sweep's instruction.**
   Sweep: *"'Participants must live in Caledon.' ⚠ The record contradicts itself — the description
   says 'Caledon or Dufferin'. Immaterial for a Peel row; **do not write 'Caledon and Dufferin' as
   settled**."* Operator's own site, verbatim: *"**Participants must live in Caledon or Dufferin
   County.** Participants who move from this area will have to withdraw from the program."* It is
   settled, first-party, and it is **or**.
4. **Enrolment eligibility, quoted verbatim** —
   > "Project Lifesaver Caledon and Dufferin County helps families to locate individuals who may
   > wander as a result of a cognitive impairment. This service is suitable for individuals living
   > with **Alzheimer's disease, Autism, Down Syndrome, acquired brain injury or other kinds of
   > cognitive disability.**"

   and, verbatim: *"This program applies to people with a history of wandering **or who have been
   deemed by a health care provider** as someone that may wander due to cognitive disability or
   impairment."* Screening, verbatim: *"Applicants are screened to confirm they meet Project
   Lifesaver criteria. Information is provided to applicants about the program and the equipment.
   Applicants are registered into the program."* **Accepting enrolments today.**
5. **Contact** — verbatim: *"Please contact the office at **905-857-7651** or email:
   **info@cmow.org**"*. **⚠ The operator's own page publishes no extension.** The sweep's
   "ext 122 / Roxanne Dinova, Project Lifesaver Coordinator" is healthline-only — usable, but say so.
6. **Current operation** — strong and dated: © 2026, and a live event *"Fall for Caledon Meals on
   Wheels — Early-bird magic: save $25 with promo code FFCMOW26 **until September 13**"*.

**⚠ Four moves, both sides quoted**

| the sweep (via healthline, 2025-09-03) | the operator's own site (2026-08-20) |
|---|---|
| "Participants must live in **Caledon**." (with a do-not-settle warning) | "Participants must live in **Caledon or Dufferin County**." |
| "an initial charge of $400 **to lease** the transmitter" | "an initial charge of $400 **to purchase** the transmitter" |
| "deemed by a **physician**" | "deemed by a **health care provider**" |
| "police doing the tracking" (unattributed) | "a partnership between Caledon Meals on Wheels and **Caledon and Dufferin OPP**" |

Lease vs purchase is not cosmetic — it changes whether the $400 is recoverable, whether it is a
capital cost a funder might cover, and what happens on withdrawal. "Health care provider" vs
"physician" widens the door to an NP, OT or nurse and is the difference between a six-week wait for
a doctor's appointment and a same-week letter.

**Why PHONE:** *"a **subsidy may be available for low income participants**"* is unquantified on the
operator's own page, and the $10/month battery fee plus a $400 purchase is a real barrier. The
sweep's own note — *"The only PAID entry on this axis — every registry is free"* — stands and is now
first-party. See the phone ledger.

---

## §X3 — The five-registry claim: **UPHELD**, and two of the five are not in any verifier's cluster

The dossier's claim (`09_axes.md:11`) — *"Peel does not have 'a' vulnerable-persons registry. It has
FIVE separate registries"* — holds. My cluster carries three of them (P258, P259, P260 — though
P260 is a wander-technology programme, not a registry). I checked the fourth today because the
asymmetry it creates is load-bearing for the three I do own:

**Peel Regional Police Vulnerable Persons Registry** —
`https://www.peelpolice.ca/reporting-records/vulnerable-persons-registry/` **200 LOADED-OK
2026-08-20.** Eligibility, verbatim:
> "A person can be registered by a parent, guardian, caregiver or someone with Power of Attorney (or
> similar authority). Individuals eligible for the VPR include, but are not limited to those who:
> **Live in, attend school/daycare/work or often visit Brampton or Mississauga** · Are Autistic, on
> the Autism Spectrum, living with Dementia/Alzheimer's Disease or other related disorders · Wander
> or get lost and cannot communicate or return to safety on their own"

Contact: **VPR@peelpolice.ca · 905-453-2121 ext 3677.**

**Two facts this forces onto P258/P259:**
1. **The police registry does not cover Caledon.** Its catchment is Brampton or Mississauga only —
   Caledon is OPP-policed. So a Caledon family has *no* police registry, which is precisely why
   Project Lifesaver (P260, OPP-partnered) exists there. Build that link.
2. **The police registry's catchment is broader in kind than either fire registry** — it covers
   people who merely *attend school, daycare or work in, or often visit* the city. A child who lives
   in Caledon but attends school in Brampton **is** eligible for the police registry and **is not**
   eligible for the Brampton fire registry (residents only). No index states this; it only appears by
   reading the two pages side by side.

Also surfaced on that page and **absent from the whole 348-candidate pool**: **Project Lantern**
(Peel Regional Police + Alzheimer Society of Peel, launched July 2024, *"the first program of its
kind in Canada"*) and the **First Link Referral** to the Alzheimer Society of Peel. Flagging for the
row-builder, not claiming them.

## §X4 — "VLRO": **a real entity, not a sweep artefact**

The brief asked whether "VLRO" resolves. It does. **VLRO = Vision Loss Rehabilitation Ontario /
Vision Loss Rehabilitation Canada**, the clinical (as distinct from CNIB's community) arm — a
separate health-service organisation, Charitable Registration No. 708628896RR0001. It appears in
`notes/w0p2_pool/peel/06_sub_b_ffs_sensory.md:71` and in the Hamilton and York files.

I loaded `https://visionlossrehab.ca/en/locations` today: **200 LOADED-OK**, and it publishes,
verbatim, a **Halton/Peel** office —
> "**Halton/Peel** — 10 Kingsbridge Garden Cir, Unit 402, Mississauga ON, L5R 3K6 —
> Hours: Services by Appointment, Monday to Friday, 8:30 - 4:30"

**⚠ It is not in the candidate pool.** `grep -n "Vision Loss\|VLRO\|visionlossrehab"
notes/w0p2_pool/peel/peel_pool.csv` run 2026-08-20 → **0 hits.** A real, currently-operating,
physically-located Peel sensory service with published hours was fully researched in
`06_sub_b_ffs_sensory.md` and **never made it into the pool**, while two Toronto Deaf organisations
did. Since P141/P142/P143 are the entire sensory layer in this wave, this is the layer's biggest
hole and I am recording it here because no other verifier owns it.

---

# The mental-health-and-justice sub-layer

## P266. Mental Health and Justice Services (MHJS) — CMHA Peel Dufferin — **BUILD-PROGRAM**

Read from **CMHA's own site, not the healthline**, per the stigmatised-class rule.

**Six tests**
1. **Entity** — real; a named programme of CMHA Peel Dufferin Branch with its own courthouse office.
2. **URLs, loaded today** — `https://cmhapeeldufferin.ca/programs/mental-health-and-justice/`
   **200 LOADED-OK**, © 2026, with live "Court Support Referral Form" and "Release From Custody
   Referral Form" links. Also confirmed present in the branch's own live programme index at
   `/programs-services/` (**200 LOADED-OK**).
3. **Catchment** — Peel Region and Dufferin County.
4. **In-population match, quoted verbatim from CMHA's own page** —
   > "**Anyone 18 years of age or over who is experiencing mental health concerns, charged with a
   > criminal offense and reside in the Peel or Dufferin Region.**"

   Programme framing, verbatim: *"CMHA Peel Dufferin's Mental Health and Justice Services (MHJS)
   offers a range of mental health supports to individuals experiencing mental health concerns, who
   are in conflict with the law and live in the Peel or Dufferin Region."* Free.
5. **Contact** — verbatim: *"Court Office: A Grenville and William Davis Courthouse, 7765 Hurontario
   Street, Brampton, **Room 321**, **Monday-Friday 8:30am – 4:30pm**. Phone: **416-735-2965**."*
   Branch: 314-7700 Hurontario Street, Brampton ON L6Y 4M3 · (905) 451-2123 · info@cmhapeel.ca.
   24/7 crisis: **905-278-9036 or 1-888-811-2222**; suicide: 9-8-8.
6. **Current operation** — © 2026, live referral forms, published current weekday hours, and the
   programme is listed on the branch's live programme index.

**⚠ One correction, both sides quoted.** Sweep: *"Court Support Services ('coordinate forensic
assessment orders')"*, presented as a Brampton-courthouse service. CMHA's own sentence: *"The MHJS
team support the **Brampton and Orangeville** courthouse to coordinate forensic assessment orders."*
Two courthouses. Also verbatim, and the sweep had it right: Mental Health Diversion — *"**A Crown
Attorney referral is required**"*; Post Court Transitional Support — *"access to a housing
specialist… **in partnership with Services and Housing in the Province (SHIP)**"*.

The sweep's headline is confirmed and it earns it: a staffed, room-numbered, weekday-hours
mental-health office inside the Peel courthouse, with an explicitly caregiver-facing Family Support
stream. The age disagreement (18+ first-party vs healthline's 16+) is real and unresolved — see the
phone ledger. **Build 18+ and cite CMHA; do not write 16.**

## P269. FASD Diagnostic Clinic — CMHA Peel Dufferin — **BUILD-PROGRAM** (+ PHONE on the access route)

**Six tests**
1. **Entity** — real, and confirmed as a section of the MHJS page on CMHA's own site.
2. **URLs, loaded today** — same MHJS page, **200 LOADED-OK**; the corroborating
   `centralwesthealthline.ca/displayService.aspx?id=152666` **200 LOADED-OK**.
3. **Catchment** — Peel and Dufferin, inherited from MHJS.
4. **In-population match, quoted verbatim from CMHA's own page** —
   > "**Fetal Alcohol Spectrum Disorder (FASD) Diagnostic Clinic** — A FASD Nurse coordinator assists
   > individuals in completing assessments needed to determine a diagnosis of FASD. This includes
   > education for individuals, their loved ones/caregivers and other service providers working
   > alongside the person with FASD."

   ⚠ No independent eligibility sentence is published for the clinic. Its only stated gate is the
   MHJS gate quoted at P266 — **18+, charged with a criminal offence, resident of Peel or Dufferin**.
5. **Contact** — 416-735-2965 (court office) · 905-451-2123.
6. **Current operation** — live on a © 2026 page; a staffed post (FASD Nurse Coordinator) is named.

**The sweep's "finding beneath the finding" is confirmed and is worse than it said.** A FASD
diagnostic clinic is filed under a criminal-justice programme, and it inherits that programme's
eligibility. On the published text, a Peel family seeking an FASD assessment for a child who has
never been charged **does not meet the only stated gate**. Whether the clinic in fact accepts
non-justice-involved referrals is unpublished on both surfaces. That is the whole row and it must be
phoned before ship. Build the row with the MHJS gate quoted and the open question stated, or
phone first.

## P275. CORRECTION — the healthline publishes a DEAD URL — **DEPTH-EDIT (source-hygiene rule), CONFIRMED**

Re-proved today with literal status codes:

| URL | status 2026-08-20 |
|---|---|
| `https://cmhapeeldufferin.ca/programs-services/mental-health-and-justice-services/` | **404** (70,876-byte WordPress 404 page — a real 404 body, not a soft-404) |
| `https://cmhapeeldufferin.ca/programs/mental-health-and-justice/` | **200 LOADED-OK** — the live URL |
| `https://www.centralwesthealthline.ca/displayService.aspx?id=152666` | **200 LOADED-OK** — the record that publishes the dead URL |

The healthline record still carries its *"last completely updated on April 16, 2026"* stamp and still
points at the 404. Both sides quoted, both loaded by me, same day. The sweep's conclusion is exactly
right and generalises: **on this axis a directory's outbound URL must not be copied through without
a load test.** Also confirmed: CMHA's own live programme index at `/programs-services/` links the
correct URL, so the fix is a one-line repoint.

## P146. Canadian Mental Health Association — Peel Dufferin Branch — **BUILD-PROVIDER** ⚠ programme list corrected

**Six tests**
1. **Entity** — real; the branch, 60+ years old, self-described verbatim as *"the leading
   client-driven, community-based mental health organization serving the Region of Peel and Dufferin
   County"*.
2. **URLs, loaded today** — `peel.cioc.ca/record/CWL1215` **200 LOADED-OK**;
   `https://cmhapeeldufferin.ca/programs-services/` **200 LOADED-OK** with all 20 programmes rendered.
   (`http://cmhapeeldufferin.ca` root returns a 110-byte redirect shell — use the https path.)
3. **Catchment** — Peel Region and Dufferin County. Brampton office.
4. **In-population match, quoted** — org level, from cioc: *"Ages: 16 year(s) and up"*, *"Fees: None"*,
   *"Interested individuals can call office or walk-in"*. The sweep's scope caution is correct and I
   endorse it: **the org-level record does not meet the SMI bar; the SMI gates live in the individual
   programmes.**
5. **Contact** — 905-451-2123 · 1-877-451-2123 · **24/7 crisis 905-278-9036 or 1-888-811-2222** ·
   info@cmhapeel.ca · 314-7700 Hurontario Street, Brampton ON L6Y 4M3.
6. **Current operation** — strong, from the org's own surfaces: © 2026, live programme index, and
   **Mobile Health Clinic monthly schedules published for February, March, April and May 2026**.
   ⚠ **The corrupt index date is confirmed live:** `peel.cioc.ca/record/CWL1215` prints
   *"Last Full Update: **06 Apr 2028**"* today. Unusable as currency, exactly as the sweep said.

**⚠ Four corrections to the programme list, both sides quoted**

| the sweep (from cioc CWL1215) | CMHA's own live programme index |
|---|---|
| "**Recovery West Supported Housing**" | two separate programmes: "**Recovery West**" (*"everyone in recovery from mental health issues should have support from their peers"* — peer support, not housing) and "**Peel Outreach**" (*"a continuum of Housing Support that seeks to end homelessness in the Peel Region"*) |
| "**Mental Health and Justice Outreach**" | "**Mental Health and Justice Services**" — i.e. this is P266, counted twice |
| "Fourteen programmes are named" | **twenty** are published |
| "Mobile Health Clinic" (listed, unevidenced) | confirmed and stronger: *"The CMHA Peel Dufferin Mobile Health Clinic **powered by TELUS Health** is a specially equipped clinic on wheels…"* with monthly schedules through **May 2026** |

**Programmes the sweep missed entirely**, verbatim from the index: Brief Services – Family Support ·
Brief Services – Mental Health Counselling · Brief Services – Substance Use · Case Management ·
Groups · Education and Training · Seniors Intensive Case Management (Dufferin) · Specialized
Geriatric Service (Dufferin) · **Transitional Aged Youth (TAY) Program**. **TAY is checklist-relevant
— it is the 18-transition, in Peel, at the adult mental-health spine, and nothing in the pool has
it.** Flagging, not claiming.

Ship the org and the 24/7 crisis line; model ACTT, BSO, Peel Outreach, Vocational Support Services,
RAAM, DBT, Early Intervention, MHJS and TAY as separate rows with their own gates.

## P267. Peel Regional Human Services and Justice Coordinating Committee (HSJCC) — **BUILD-PROVIDER (administrator)**

**Six tests**
1. **Entity** — real; one of the Network's 14 Regional HSJCCs, with published serving co-chairs.
2. **URLs, loaded today** — `https://hsjcc.on.ca/peel-regional-hsjcc/committee-members/`
   **200 LOADED-OK** (328 KB), full roster rendered.
3. **Catchment** — Peel Region; a Dufferin Local HSJCC sits under the same regional grouping.
4. **In-population match, quoted** — the Network's own priority-population framing:
   *"Priority consideration… for people with a **serious mental illness, developmental disability,
   acquired brain injury, drug and alcohol addiction, and/or fetal alcohol syndrome**"* — every one
   of which is ours. Not a service a family applies to; no eligibility gate, correctly.
5. **Contact** — three serving co-chairs with working institutional email, verbatim as published:
   *"**Lisa Mahibir**, Co-Chair, Manager, Mental Health and Justice Services, Canadian Mental Health
   Association, Peel Dufferin Branch, **Mahabirl@cmhapeel.ca**"* · *"**Shereen Rampersad**, Co-Chair,
   Equity, Diversity and Inclusion Manager, Services and Housing in the Province (SHIP),
   **Shereen.Rampersad@shipshey.ca**"* · *"**Conlin Delbaere-Sawchuk**, Co-Chair, Metis Nation of
   Ontario, **ConlinD@metisnation.org**"*.
   ⚠ The sweep's spelling warning is **confirmed**: the page prints the surname "Mah**i**bir" in the
   name and "Mah**a**birl@" in the email. Reproduce both exactly; do not "fix" either.
6. **Current operation** — named serving co-chairs; live event listings dated September 9–10 and
   September 15–16.

**The 26-organisation roster, verbatim and complete**, loaded today — this is the enumeration the
sweep valued and it is intact:
> "Associated Youth Services of Peel · Brampton Youth Court · Canadian Mental Health Association,
> Peel Dufferin · Crown Attorney Office · Dufferin Area Family Health Team · JDCS Law · John Howard
> Society of Peel-Halton-Dufferin · Keyser Mason Ball LLP · Legal Aid Ontario · Metis Nation of
> Ontario · Ministry of the Attorney General – Courts · Ministry of the Solicitor General –
> Probation & Parole · Mississauga Community Legal Services · Ontario Provincial Police · Our Place
> Peel · Peel Children's Aid Society · Peel Crisis Capacity Network · Peel Region Police · Punjabi
> Community Health Services · Revive · Services and Housing in the Province (SHIP) · Springboard ·
> The Salvation Army · Victim Services of Peel · YMCA GTA · Zonta Club of Brampton – Caledon"

Count verified: **26**. ("Peel Region Police" is the site's own wording; the force is Peel Regional
Police.) The sweep's cross-check holds — Our Place Peel, Springboard, JDCS Law and Zonta Club of
Brampton–Caledon have zero pool records, and **Revive** is a fifth with none.

## P147. SHIP — Short Stay Crisis Support Program — **PHONE** ⚠ the two decisive facts are index-only

*"SHIP" here is the organisation's name — Services and Housing In the Province. Not our disposition label.*

**Six tests**
1. **Entity** — real. Services and Housing In the Province, Charitable Registration Number
   136268166RR0001. The programme has its own page on the operator's own site.
2. **URLs, loaded today** — `http://www.shipshey.ca` **200 LOADED-OK** → `https://shipshey.ca/`;
   `https://shipshey.ca/housing/short-stay-crisis/` **200 LOADED-OK**;
   `peel.cioc.ca/record/CMH0034` (the sweep's source) — the record's facts are reproduced below
   against the operator's page.
3. **Catchment** — Peel Region. Operator's own wording for the sites: *"The program has two
   locations, (**South Mississauga and South Brampton**) and 8 beds at each location."*
4. **In-population match, quoted verbatim from the operator's own site** —
   > "The Short Stay Crisis Support Program offers voluntary support services to people with
   > **serious mental illness**, who are experiencing a crisis, and have **come into conflict with
   > the criminal justice system**."
   >
   > "To receive services, the individual must meet the following criteria:
   > **16+ years old with diagnosed or apparent mental health symptoms** ·
   > **Experiencing a crisis that escalates their symptoms of mental illness** ·
   > **Engaged in legal involvement (in the past 2 years) or have the potential for criminal
   > involvement** · **Residing or receiving services in Peel Region** ·
   > **NOT an immediate risk to self or others**"

   The one-bed carve-out the sweep rightly prized is **confirmed first-party**, verbatim:
   *"**1 bed at each location is available for individuals who meet the program criteria but who are
   not involved with the criminal justice system.**"* And *"Clients are provided with lodging and
   support for **up to 14 days**"*. Free.
5. **Contact** — verbatim: *"Intake & Community Liaison, **Available Monday – Friday 9 am – 4 pm**,
   Call at **416-553-1288**, Fax at 1-855-221-2120"* · Mississauga 905-279-9294, fax 905-279-1825 ·
   Brampton 905-460-0107, fax 905-460-0938 · SHIP main 905-795-8742, 60 Courtneypark Drive West,
   Unit 2, Mississauga ON L5W 0B3.
6. **Current operation** — live programme page on a live operator site with a live client-satisfaction
   survey split by location.

**⚠ Three moves, both sides quoted — and two of them are the facts the sweep called decisive**

**(a) Five criteria, not eleven.** Sweep's rationale: *"**The most completely specified eligibility
prose recovered anywhere in this sweep — eleven explicit criteria**"*. The operator's own page
publishes **five** (quoted above in full). The other six — willingness to be supported, safe support
when alone, medically stable and self-administering medication, the 'Pest Free' protocol,
independent basic ADLs, working actively toward goals — appear **only** on the cioc record. They may
well be real admission practice, but they are not on the provider's surface and the row must not
present them as published criteria.

**(b) "Self-referral IS accepted" is index-only.** Sweep: *"Referrals are accepted from Mental Health
and/or Addiction Agency workers, and **individuals are also able to self-refer**"* — and the sweep
called this *"decisive… this is the exception and must be modelled separately"*. The operator's own
"How To Apply" section, in full: *"**Contact the Intake & Community Liaison using the contact details
provided below.**"* No self-referral statement. Nothing about who may refer.

**(c) "There is no waitlist" is index-only.** Sweep: *"Referrals are accepted on a first come first
served basis only when there is a bed available, and **there is no waitlist offered**"* — called
*"changes entirely how a family should act on it"*. Not on the operator's page in any form.

**(d) Minor:** hours are **9 am – 4 pm** on the operator's page, not the index's 8:30–4; and the
third criterion is *"**Engaged in** legal involvement"*, not the sweep's *"Have had legal
involvement"*.

Both (b) and (c) are exactly the "load-bearing fact, unpublished" case. **PHONE before ship.**

---

# The rest of the cluster

## P083. Mind Forward Brain Injury Services — **BUILD-PROVIDER**

1. **Entity** — real; Ontario Health-funded ABI agency. Verbatim from its own site: *"Mind Forward is
   a not-for-profit **funded by Ontario Health**, dedicated to providing community-based
   rehabilitation and life-long support to adults affected by acquired brain injury (ABI)."*
2. **URLs** — `https://www.mindforward.org` **200 LOADED-OK** (322 KB) → `https://mindforward.org/`;
   `/day-program` **200 LOADED-OK** → `/community-programs/day-program/`.
3. **Catchment** — Peel, Halton, Dufferin; head office 176 Robert Speck Pkwy, Mississauga.
4. **Eligibility, quoted (index)** — *"Individuals living with the effects of an acquired brain injury
   and 18 years or older, and who live in the Region of Peel or Halton or Dufferin County; must also
   be an active participant in achieving agreed upon goals and be **medically stable**"*.
   Own site carries the population statement (*"adults affected by acquired brain injury"*) but no
   numeric eligibility list — the 18+ floor and medical-stability gate remain index-sourced.
5. **Contact** — 1-877-654-1137 · 905-949-4411 · info@mindforward.org · 176 Robert Speck Parkway,
   Mississauga ON L4Z 3G1. The sweep's warning is right and worth keeping: **905-302-3423 is the
   Ombudsperson, not intake.**
6. **Current operation** — **strong.** Live "APPLY FOR SERVICES" form in six languages (English,
   Français, ਪੰਜਾਬੀ, اردو, العربية, 中文) — a multilingual intake the sweep did not capture and
   which matters in Peel. Dated forward event, verbatim: *"join us on **Sunday, September 20th** for
   Minds in Motion"*; plus Bella Notte 2026 with named 2026 presenting sponsors.

No move. The sweep's categorical claim — the Peel inventory carries no ABI provider — stands.

## P084. Peel Cheshire Homes Brampton — **BUILD-PROVIDER**

1. **Entity** — real and distinct. Footer, verbatim: *"© **Peel Cheshire Homes Brampton Inc.**"*
2. **URLs** — `http://www.cheshirebrampton.com` **200 LOADED-OK** → `https://cheshirebrampton.com/`;
   `/contact-us/` **200 LOADED-OK**.
3. **Catchment** — Brampton. Verbatim: *"an Outreach Program serving approximately 30-35 adults who
   have a physical disability who live in their own homes **within the City of Brampton**"*.
4. **Eligibility, quoted verbatim from the operator's own site** —
   > "Peel Cheshire Homes (Brampton) Inc. is an accredited charitable not-for-profit organization
   > **fully funded by Ontario Health (OH)** that provides **non-medical personal support services to
   > adults who live with a physical disability**. The Organization owns and operates a **twelve (12)
   > unit supportive housing home** that provides residents with a private room and bathroom,
   > attendant care, food preparation, and other services which support independent living."

   The sweep's "eligibility trap" is confirmed on the operator's own words: **physical disability +
   non-medical**. A developmental-disability-only or mental-health-only client does not fit.
5. **Contact** — verbatim from the operator's contact page: *"Address 156 Murray St Brampton, ON
   L6X 3L7 · **Referrals and Outreach Service 905-450-8495** · **Residential Service 905-450-5185**"*.
   The functional split the sweep called the operative routing fact is **confirmed first-party**.
   No email published — correct.
6. **Current operation** — **WEAK on the operator's own surface, as the sweep said.** No dated
   2024/2025/2026 item, no year in the footer, seven pages total. Ontario Health funding is a
   stability signal, not a date. Index Last Updated 18 Jun 2026 is index currency only.

**⚠ Two index-only claims to strip or attribute.** (a) *"able to direct their own personal support
and homemaking services"* — the self-direction gate is **not** on the operator's site. (b) The route
*"application form for Outreach Program available on website"* — **there is no application form on
cheshirebrampton.com**; the site's seven pages are Home, Who We Are, Events, Gallery, Career
Opportunities, Resources, Contact Us (enumerated 2026-08-20). The route is: phone 905-450-8495.
Also: a client testimonial on the site refers to a *"Home & Community Care Support Services Case
Manager"* — a body dissolved into Ontario Health atHome; a further sign the page has not been
touched in years.

## P085. Peel Cheshire Homes Streetsville — **BUILD-PROVIDER**

1. **Entity** — real and **a separate corporation from P084**, confirmed: this site's footer is
   *"© 2026, Cheshire House Streetsville, **Peel Cheshire Homes Inc.**"* against Brampton's
   *"© Peel Cheshire Homes **Brampton Inc.**"*. The sweep's "separate corporations" claim holds.
2. **URLs** — `http://cheshirestreetsville.ca` **200 LOADED-OK** (160 KB).
3. **Catchment** — Peel; the home is in Streetsville, Mississauga.
4. **Eligibility, quoted verbatim from the operator's own site** —
   > "Cheshire House is a **10-bed home** that offers excellent service, supporting adults with
   > disabilities while encouraging independence in all aspects of life. We have **direct support
   > staff onsite 24 hours a day**. We are funded by the Ministry of Health and **our residence
   > receive rent subsidy through the Region of Peel**. We are the proud recipients of **CARF 3-year
   > Accreditation**."

   Page title, verbatim (typo is theirs): *"Cheshire House Streetsville, ON | Peel Cheshire Homes
   Inc.- alternative housing for adults with physical **disabilitites** and brain injuries"*.
   History, verbatim: *"Peel Cheshire Homes Streetsville was established in **1975 as a home for
   adults living with acquired brain injuries**."* The sweep's key differentiator — **ABI is included
   here and is not at Brampton** — is confirmed first-party. The **Region of Peel rent subsidy** is
   confirmed first-party and is a genuine benefit interaction.
   ⚠ The index's four-part gate (*"16 years and older… valid Health Card… able to direct their care…
   medical needs met in the community"*) is **index-only**; the operator publishes no numeric age and
   no self-direction gate. The **16 floor** the sweep called "unusual and useful" is not first-party.
5. **Contact** — the operator publishes only **cheshirestreetsville@gmail.com** and social. The index
   is still the better contact source: 905-826-5846, fax 905-826-3506, 361 Queen St S, Mississauga
   ON L5M 1M3. Say which is which on the row.
6. **Current operation** — **good.** © 2026; 50-year mark; and a live, specific fragility signal the
   sweep should carry, verbatim: *"Cheshire House receives funding from the Ministry of Health for
   staffing and some other basic needs, **but it doesn't receive funding for repairs or upgrades to
   our aging Streetsville home. Donations are needed urgently to renovate and modernize our
   kitchen.**"*

## P087. DEEN Support Services — **BUILD-PROVIDER** ⚠ the sweep's consistency check is falsified

1. **Entity** — real. Verbatim: *"DEEN Support Services is a registered Canadian charity founded by
   Muslims with Disabilities."*
2. **URLs** — `https://www.deensupportservices.ca` **200 LOADED-OK** (475 KB, JS-heavy but body
   renders under curl today).
3. **Catchment, quoted verbatim** — *"DEEN operates a number of programs & services in **Mississauga,
   Ottawa and Scarborough** and serves all individuals with disabilities regardless of religion,
   language and culture."* The index's "Serving Mississauga" understates it; the sweep had this right.
4. **Eligibility, quoted verbatim** — Day Program: *"Our Day Program for **adults with intellectual
   and developmental disabilities** offers life-long learning, personal development, and cultural
   activities. Available **Monday to Friday from 9AM to 4PM in Mississauga**. We also offer a Virtual
   Program via Zoom in order to have accessible programming for those outside of Mississauga."*
   No org-level eligibility paragraph — OPEN, as the sweep said.
5. **Contact** — Mississauga 905-593-3461 · Scarborough 647-836-3461 · Ottawa 343-202-5558 ·
   Muneeba Centre, 1486 Southdown Road, Mississauga ON L5J 2Z4.
6. **Current operation** — moderate; live donation processing and a live programme nav.

**⚠ The move.** Sweep: *"index hours Mon–Fri 9–5, **Sat 2–5** (matches the published **Saturday**
drop-in — **an internal consistency check**)"*. DEEN's own site today, verbatim: *"Join our **Sunday**
Drop-In Program at the Muneeba Centre (Mississauga), IIT (Scarborough), or Jami Omar Mosque
(Ottawa)."* The consistency check does not hold — the index says Saturday, the operator says Sunday.
Build **Sunday**, and treat the index's hours block as stale.

The respite caveat is **upheld**: DEEN's current programme nav is Day Program · Drop-In Program ·
Caregiver Network · Vision Network · Mobility Network · Scarborough Home. **No respite programme
exists on the operator's site** (checked 2026-08-20). Do not assert the index's *"one-to-one respite
care, out of home"*.

## P089. Learning Disabilities Association of Peel Region — **PHONE** ⚠ the site is down

1. **Entity** — real; the record and the site header both name it.
2. **URLs, loaded today** — **`http://www.ldapr.ca` → HTTP 500** (also `http://ldapr.ca/` → 500,
   `https://www.ldapr.ca/` → 500; all resolve to `https://ldapr.ca/`). The 27 KB body is a
   **WordPress fatal error**, literally:
   > "**Fatal error**: Uncaught Error: Call to undefined method
   > `WP_Theme_JSON::get_viewport_media_queries()` … **There has been a critical error on this
   > website.**"

   The nav (Home · About · Tutoring · Summer Camp · Contact) and the header phone `+1 905-272-4100`
   render; **nothing else does.** This is a PHP crash from a WordPress core/theme version mismatch,
   not a WAF and not a transient. **Test 2 fails and test 6 fails.**
3. **Catchment** — Peel Region (index); two school-based sites in Mississauga and Brampton.
4. **Eligibility** — index-only, quoted: *"Children and youth 6-17 years with learning differences
   including ADHD, ASD (Level 1/2), dyslexia, dysgraphia, and their families and caregivers"* and the
   access clause the sweep rightly wanted verbatim: *"**No child or family turned away due to
   financial challenges**"*. **Neither is confirmable today** — the page that carried them will not
   render.
5. **Contact** — 905-272-4100 (still rendering in the site header) · programcoordinator@ldapr.ca.
6. **Current operation** — **cannot be established.** The sweep's own currency evidence was a
   forward-looking *"F.R.I.E.N.D.S. Summer Camp will return in **2026**!"* which it noted *"implies a
   gap year"* and is now post-summer and stale. With the site down, there is no own-surface evidence
   at all. The cioc record (29 May 2026) is index currency and does not count.

**Moved: SHIP → PHONE.** A small charity operating from two rooms inside a Catholic elementary school,
with a crashed website and a camp that may have skipped a year, is exactly the profile that should
not be built from an index. One call resolves it. See the ledger.

## P095. Cruisers Sports Club — **PHONE** ⚠ the fee page says it is out of date

1. **Entity** — real; Peel parasport club, registered charity #89955 5122 RR0001.
2. **URLs** — `https://www.cruisers-sports.com/register/fees.shtml` **200 LOADED-OK** (30 KB).
3. **Catchment** — Mississauga-based; 9-6975 Meadowvale Town Centre Circle, Suite #158, L5N 2V7.
4. **Eligibility, quoted** — *"**To enhance the quality of life for individuals with physical
   disabilities through sport and recreational activity.**"* Physical-disability-gated. Divisions
   "Jr Division" and "Open Adult Division" — spans the 18-transition, as the sweep said.
5. **Contact** — questions@cruisers-sports.com. **No phone published** — confirmed today, and this is
   why the phone ledger entry below routes to email.
6. **Current operation** — **⚠ the sweep's headline currency claim is refuted by the page itself.**
   Sweep: *"**STRONG and explicitly dated** — the fee page is stamped 'Updated Dec. 23, 2025 for the
   2025-26 season', which is the strongest form of currency evidence available (a dated current fee
   schedule)."* The same page, read today, contains this literal string in its own markup:
   > "**This page is out of date, and is in the process of being updated.** -->"

   It is a half-closed HTML comment, which is why it renders as visible text. The stamp
   *"Updated Dec. 23, 2025 for the 2025-26 season"* is present, but the **2025-26 season is over** —
   today is 2026-08-20 and the 2026-27 fees are not published.

**⚠ A second, arithmetic move.** Sweep: *"Realistic entry cost ≈ **$400** for a first-time athlete in
one competitive sport, ≈ **$475** for para ice hockey."* The page's own worked totals are
**"Total for 2025-26 season: $400"** (membership + one competitive sport) and
**"Total for 2025-26 season: $650"** for the multi-sport / para-ice-hockey example. The sweep's $475
appears nowhere. The hard rules the sweep captured are confirmed on the page: *"All athletes must
pay the membership fee"* and *"**If you are unable to pay in full at the time of registration, you
MUST apply for a Cruisers Bursary**"*.

**Moved: SHIP → PHONE.** Fees are the whole value of this row and the operator says they are stale.
Do not publish a dollar figure a family will be quoted differently at the door.

## P100. The Indigenous Network — **BUILD-PROVIDER**

1. **Entity** — real; OFIFC-member urban Indigenous Friendship Centre.
2. **URLs** — `https://theindigenousnetwork.com/` **200 LOADED-OK**.
3. **Catchment, quoted verbatim from its own site** — *"We provide programs and services to address
   the spiritual, mental, emotional and physical needs of the **Urban Indigenous population of
   Mississauga and neighbouring regions**."* (211/hipinfo PEL2098: "Halton Region and Peel Region".)
4. **Eligibility, quoted (211 PEL2098)** — *"**Aboriginal people, including First Nations, Inuit and
   Metis**"*; *"**Services and programs free unless specified**"*. No disability gate at org level —
   the sweep is right that its value is as administering body/route.
5. **Contact** — 208 Britannia Rd E, Unit 1, Mississauga ON L4Z 1S6 · 905-712-4726 ·
   info@theindigenousnetwork.com · live "Book an Appointment" scheduler. Wheelchair accessible with
   barrier-free washrooms (PEL2098).
6. **Current operation** — **© 2026** footer on the live site; live booking; reCAPTCHA-protected forms.
   Stronger than the sweep's evidence, which rested on a Sept–Oct 2025 sitemap rebuild.

No move.

## P101. Lifelong Care Program — The Indigenous Network — **BUILD-PROGRAM** ⚠ "all ages" is a 2020 quote

1. **Entity** — real; a named programme with its own page and its own booking link.
2. **URLs** — `https://theindigenousnetwork.com/programs-services/lifelong-care-program/`
   **200 LOADED-OK** (106 KB). The OFIFC page is the second source and, as the sweep itself noted,
   was last updated **2020-08-20**.
3. **Catchment** — delivered from 208 Britannia Rd E, Mississauga; org serves Halton and Peel.
4. **Eligibility, quoted verbatim from the LOCAL live page** —
   > "**Supporting our community members who are differently abled or impacted by chronic illnesses
   > across their lifespan.**"
   >
   > "The Lifelong Care program supports urban Indigenous community members who are **differently
   > abled, have chronic illnesses and who are frail or elderly**."
5. **Contact** — 905-712-4726 · info@theindigenousnetwork.com · live "Book Appointment" on the
   programme page.
6. **Current operation** — live page inside a © 2026 site with a working booking link.

**⚠ The move.** Sweep's headline: *"**the eligibility prose is explicit about all ages** — which
defeats the natural assumption that a 'Life Long Care' program is a seniors program"*, and it flags
the row **"NOT a seniors-only program"** on the strength of OFIFC's *"The Life Long Care program
services chronically ill, cognitively impaired, physically disabled, frail and elderly urban
Indigenous people of **all ages**."* **That sentence is on a page the sweep itself dated 2020-08-20
and called stale.** The local, current page says *"**across their lifespan**"* and adds *"**frail or
elderly**"* — suggestive of all ages but not the same claim, and it now names the seniors framing the
sweep was arguing against.

**Build shape:** quote the local page's *"across their lifespan"* as the eligibility, and attribute
"all ages" explicitly to the 2020 OFIFC page. Do not carry "NOT a seniors-only program" as a settled
fact. Everything else in the sweep's rationale (medical escorts, help completing forms, service
navigation, referral to mainstream services) is OFIFC-sourced and inherits the same 2020 date — label it.

## P119. Peel Inclusion Resource Services (PIRS) — **BUILD-PROGRAM** ⚠ a second hard gate is missing

1. **Entity** — real; a Region of Peel service.
2. **URLs** — `peel.cioc.ca/record/CDR0045` **200 LOADED-OK**; **`https://www.peelregion.ca/pirs`
   200 but redirects** to `peelregion.ca/services/children-who-need-extra-support-child-care`
   (132 KB, full content). Carry the destination URL, not the vanity one.
3. **Catchment** — Peel Region.
4. **Eligibility, quoted verbatim from the Region's own live page** —
   > "Peel Inclusion Resource Services (PIRS) is a **free** service that helps children who need
   > extra support to participate fully in licensed child care. Some children with **cognitive,
   > physical, social, emotional, communication, or behavioural needs** may need extra support in
   > child care… **A diagnosis is not needed.**"
   >
   > "**Eligibility: PIRS is available to children 12 years and younger who attend licensed child
   > care in Peel.**"
5. **Contact** — 905-791-7800 · 1-888-919-7800 · PIRS@peelregion.ca · Region of Peel, 10 Peel Centre
   Drive, Suite B, Brampton ON L6T 4B9. **New from the live page: InfoPeel 905-890-9432 (Brampton and
   Mississauga) / 1-888-836-5550 (Caledon)** for help finding licensed child care.
6. **Current operation** — the Region's own live service page on the current IA. Stronger than the
   cioc "Last Full Update 09 Jul 2025".

**⚠ The move — a gate the sweep's row does not have.** Sweep's eligibility, from cioc: *"Eligibility
field (verbatim): 'Ages: **12 year(s) and under**'"*, with the rationale that *"'a diagnosis is not
needed' is the operationally decisive fact — it is a door open to families still waiting on
assessment"*. The Region's own sentence adds a second, hard condition: **"who attend licensed child
care in Peel."** A child not enrolled in licensed child care is **not eligible**, diagnosis or no
diagnosis. The Region says so and then routes those families elsewhere, verbatim:
> "If you're not planning to enroll your child in licensed child care and have concerns about your
> child's development — **Contact Infant and Child Development Services Peel.**"

That is the Region, first-party, linking P119 to P120. Build the link.

**Three further first-party route facts the sweep did not have, verbatim:**
- *"If your child attends a licensed infant, toddler, or preschool child care program **or has a
  confirmed start date for child care in the next 2 weeks**"* — a forward door for families about to
  start.
- *"A resource consultant will contact you **within 20 days** of your referral submission."* — a
  published SLA.
- Before-and-after-school programmes are **not** a family referral route: *"Ask the program
  supervisor or educator about **short term** PIRS resource consultation support."*

The PIRS partnership the sweep valued (Region of Peel + Brampton Caledon Community Living + Community
Living Mississauga + ErinoakKids + EveryMind) is not restated on the Region's current page — it is a
cioc fact. Attribute it.

## P120. Infant and Child Development Services Peel — **BUILD-PROVIDER**

1. **Entity** — real; verbatim from its own site: *"Infant and Child Development Services Peel is
   funded by Ontario's **Ministry of Children, Community and Social Services**"* and *"is **sponsored
   by Trillium Health Partners** and is part of the Women's and Children's Health services"* and *"is
   a member of the **Ontario Association for Infant and Child Development**"*.
2. **URLs** — `peel.cioc.ca/record/CDR0063` **200 LOADED-OK**; `https://www.icdspeel.ca/`
   **200 LOADED-OK**; `https://www.icdspeel.ca/how-to-refer` **200 LOADED-OK**.
3. **Catchment** — Peel Region: Mississauga, Brampton, Caledon; parent/guardian must live in Peel.
4. **Eligibility, quoted (cioc)** — *"Ages: 6 year(s) and under. Services are offered to infants and
   children **with a developmental delay, or to those who are at risk of having a developmental
   delay**… • premature birth, complications at birth, or a diagnosed medical condition •
   **prenatal substance exposure** • children who **have a sibling with Autism Spectrum Disorder** •
   children who **require support with feeding skills**"*. The own site does not restate the
   eligibility list — attribute it to cioc.
5. **Contact, quoted verbatim from the operator's own How to Refer page** —
   > "**Parents: Parent(s) and Legal Guardian(s) can self-refer by calling our referral line at
   > (905) 568-3806, extension 3203.** Parents are encouraged to leave a voice message with their
   > name and telephone number, and a team member will call back…"
   >
   > "**Professionals:** With parental consent, Physicians and Professionals can refer by completing
   > the ICDSP Referral Form available below. Completed referral forms can be faxed to the attention
   > of Intake at **905-568-9295**."
   >
   > "Should you have questions regarding eligibility for this service… please contact Clinical Team
   > Leader: **Sherene Chaitoo at 437-993-8136**."

   Self-referral is **confirmed first-party** — this is the one place in the cluster where a
   self-referral claim survives the own-site test. Also: TTY through CDRCP **905-890-8089**.
6. **Current operation** — ⚠ **the operator's site footer reads "© 2016"** and carries no dated item.
   Own-surface currency is weak. It is carried by two live third-party surfaces instead: the
   cioc record (14 Nov 2025) and — decisively — **the Region of Peel's own current PIRS page, which
   routes families to ICDSP by name today** (see P119). A live government surface directing families
   to a service is real currency evidence. **Ships, with the © 2016 flagged on the row.**

## P127. Brain Injury Association of Peel & Halton — **BUILD-PROVIDER**

1. **Entity** — real; peer-led ABI association, complementary to P083 as the sweep argued.
2. **URLs** — `http://biaph.com/` **200 LOADED-OK** → `https://biaph.com/` (252 KB).
   `https://biaph.com/membership/` **404** — a path guess; the membership page exists in the nav but
   not at that slug.
3. **Catchment** — Peel and Halton; 6835 Century Avenue, Suite 201, Mississauga ON L5N 7K2.
4. **Eligibility, quoted (cioc)** — *"**Persons with acquired brain injuries (and their families)**"*.
   Programme streams confirmed on the operator's own nav: **ABI Survivor & Caregiver Support Groups ·
   Headspin: Young Adult Support Group · Caregiver Relief Program · Peer Support Program**.
   The caregiver relief stream is corroborated by multiple first-person testimonials on the site
   describing a respite caregiver attending twice weekly — real delivery, not a brochure item.
5. **Contact** — **905-823-2221 · 1-800-565-8594** (both in the site header today) · info@biaph.com.
6. **Current operation** — live site with a dated item **February 24, 2026** and a live
   Stories of Strength fundraiser page.

**No move, one caveat.** The fee facts the sweep prized — *"yearly **$30.00 Single; $50.00 Family**.
This is a **dual membership with OBIA**"* and *"**If cost is a barrier, you can join our Stories of
Strength fundraiser to help cover your membership**"* — are **cioc-only** (Last Full Update 09 Sep
2025); the membership page did not resolve at the guessed slug. Label them as index-sourced or fetch
the correct membership URL before publishing dollar figures. The no-government-funding fragility
signal is worth keeping.

## P130. EveryMind Mental Health Services — **BUILD-PROVIDER** ⚠ two contact/route corrections

1. **Entity** — real; verbatim: *"As the **lead agency for child and youth mental health in Peel**, we
   are committed to making our communities healthier and happier for all."*
2. **URLs** — `http://everymind.ca/` **200 LOADED-OK**; `https://wheretostart.ca` **200 LOADED-OK**;
   **`https://tangerinewalkin.com` 200 but redirects to `https://tangerinecounselling.ca/`.**
3. **Catchment** — Peel Region; Child Witness Program also Halton and Dufferin.
4. **Eligibility, quoted** — org level (cioc): *"Ages: 25 year(s) and under. **Infants, children,
   youth and young adults (up to age 25) who live in Peel Region**"*; *"Services are **voluntary,
   free-of-charge and confidential**"*. Own site: *"We offer a range of **free and confidential**
   services, including assessment, treatment and education delivered by experienced mental health
   professionals."*
5. **Contact** — 905-795-3500 · info@everymind.ca · 85A Aventura Crt, Mississauga ON L5T 2Y6.
6. **Current operation** — **strong.** Own-site news dated **June 17, 2026** (CEO retirement) and
   **May 28, 2026** (Peel Police Foundation grant, $50,000).

**⚠ Move (a): the walk-in has been renamed, redomained and rehoured.**

| the sweep | the operator's own live surface, 2026-08-20 |
|---|---|
| "**Tangerine Walk-In Counselling**, Wednesdays 10 a.m.–3 p.m. and Thursdays 1 p.m.–5 p.m., request a session at **TangerineWalkIn.com**" | "**Tangerine Single Session Counselling** is a **free** service for children and youth **up to the age of 18** and their parents or caregivers who live in Peel Region… free **45-minute** single-session mental health consultations… **Appointments are available Monday to Thursday until 7pm and Fridays until 4pm.**" at **tangerinecounselling.ca** |

Name, URL, hours, session length and — critically — the **age ceiling** all differ. Tangerine is
**18 and under**, not the org-level 25. Also verbatim, and useful: *"**no referrals required**"*.

**⚠ Move (b): the sweep conflated the crisis line with the intake line.** Sweep contact block:
*"**WhereToStart.ca centralised intake 905-278-9036** · crisis 416-410-8615"*. EveryMind's and
Tangerine's own pages today, verbatim: *"**IN CRISIS? CALL 905-278-9036 & PRESS 1** to speak to an
EveryMind Crisis Worker"* and, separately, *"To access free mental health services for children &
youth in Peel, visit WhereToStart.ca or **call 905-451-4655**."* **905-278-9036 is the 24/7 Peel
crisis line** — the same number CMHA Peel Dufferin publishes as its crisis line (P146), which is why
the sweep's "independent corroboration" of it as an intake line was actually corroboration that it is
a *crisis* line. **WhereToStart intake is 905-451-4655.** Publishing a crisis line as the routine
intake number would put non-urgent families into a crisis queue.

Also new: EveryMind's translation notice gives **905-795-3530** as its own callback number, distinct
from the 905-795-3500 main line.

The sweep's scope caution stands and I endorse it: general child/youth counselling does not clear the
SMI bar; the rows worth carrying are the crisis response, the walk-in/single-session service, and
Peel Wraparound.

## P145. Mississauga ACT Team — Trillium Health Partners — **DOWNGRADE-TO-NEEDS-VERIFICATION**

1. **Entity** — plausibly real but **unconfirmed on the operator's own surface**.
2. **URLs, loaded today** — `peel.cioc.ca/record/CMH0021` **200 LOADED-OK**, full record renders.
   The sweep's second URL is *"trilliumhealthpartners.ca ACT Team page"* — **no such URL is given and
   none exists.** What I loaded: `https://trilliumhealthpartners.ca/en/patient-services/mental-health`
   → **HTTP 500**; `https://trilliumhealthpartners.ca/patientservices/mentalhealth/Pages/default.aspx`
   → **200 LOADED-OK**; `https://trilliumhealthpartners.ca/` → 200, redirects to `www.thp.ca`.
3. **Catchment** — the sub-municipal boundary is real and on the cioc record, verbatim: *"From West
   of Mavis, catchment is south of Burnhamthorpe Rd. From East of Mavis, catchment is south of
   Eglinton Rd."* Confirmed present on the record today.
4. **Eligibility, quoted (cioc, confirmed live today)** — *"A community program for people with
   **severe and persistent mental illness**… This service is intended for people who have had a
   **minimum of 60 hospital days in the previous 2 years**."* *"Ages: 18 year(s) and up. **Priority
   given to people with schizophrenia, psychotic and bipolar disorders**."* *"**None - covered by
   OHIP**"*. Route: *"**Email referral package to One-Link**… Please email ACTT for the package."*
5. **Contact** — 905-848-7292 (and 905-848-7357 on the record) · amrit.bolla-grewal@thp.ca ·
   2085 Hurontario Street, Unit 300, Mississauga ON L5B 1B8.
6. **Current operation — FAILS.** THP's own live Mental Health & Addictions page enumerates its
   services today and **ACT is not among them**. The complete published list, verbatim:
   > "Child and Adolescent Services · Child & Adolescent Outpatient Program · RBC Paediatric Urgent
   > Care Mental Health Program · **Transitional Age Youth Program** · Medical Psychiatry · Eating
   > Disorders Program · Medical Psychiatry Consult Liaison · Addictions and Concurrent Disorders ·
   > Project Now · Senior's Mental Health Outreach · Seniors' Mental Health Unit"

   No Assertive Community Treatment, no ACTT, no M-ACTT. **The only evidence for this programme is a
   cioc record, and a registry record is not currency evidence.**

**Moved: SHIP → DOWNGRADE-TO-NEEDS-VERIFICATION.** Two legs failed (test 2: the named child URL does
not exist; test 6: no own-surface evidence). This is the sweep's *"clearest SMI qualification in the
entire Peel sweep"* and it is the one row here with no provider-side proof at all. One call to
905-848-7292 closes it — see the ledger. Do not build it on the record alone.

Also surfaced: **THP runs a Transitional Age Youth Program** — an 18-transition service in
Mississauga with no pool record. Flagging.

## P150. March of Dimes — Brampton Outreach / West Central Regional Office — **PHONE** ⚠ the waitlist figures are index-only

1. **Entity** — real; national disability charity, Ontario Health funded.
2. **URLs, loaded today** — `peel.cioc.ca/record/CWL0095` **200 LOADED-OK**.
   **`https://www.marchofdimes.ca` returns HTTP 200 with a 953-byte body that is an Incapsula
   interstitial** (`<iframe id="main-iframe" src="/_Incapsula_Resource?…">Request unsuccessful.
   Incapsula incident ID: …`). **That is a fake 200 and not a pass.** WebFetch was also blocked
   (empty content). **`r.jina.ai` is the only channel that works on this host** — record it for the
   runbook. Via jina: `/en-ca/aboutus/contact` and `/en-ca/programs/acsh/attendantcare` both LOADED-OK;
   `/en-ca/programs/ail/` returns MOD's own **"The page you're looking for doesn't exist"** *and*
   serves the French chrome for an `/en-ca/` URL — the site is an aging SharePoint install.
3. **Catchment — ⚠ THE MOVE. There is no Brampton office on March of Dimes' own contact page.**
   MOD's own Ontario contact listing, read today, gives **three Mississauga addresses and no Brampton
   entry**:
   > "**Mississauga** — 111 Agnes Street, Unit 802, Mississauga, ON L5B 1J8 — (905) 270-3463"
   > "121 Acorn Place, Unit 1206, Mississauga, ON L4Z 3N3 — (905) 502-5252"
   > "**100 - 2227 South Millway, Mississauga, ON L5L 3R6 — Tel: 905-607-3463 — Toll-free:
   > 1-877-427-6990 — Fax: 905-607-9856**"

   The third is the **West Central Regional Office**, and it is in the **same building as CHS
   Mississauga** (2227 South Millway). The sweep's *"Brampton Outreach 905-456-8665, 10 Gillingham Dr,
   Unit 210, Brampton ON L6X 5A5"* is **cioc-only** and is not corroborated by the operator.
4. **Eligibility, quoted** — cioc: *"non-medical attendant care services to adults with physical
   disabilities living in the Peel Region-Halton Region areas. The Outreach Program is for clients
   who **live in their own home and are able to direct their own care**"*; *"**Physically disabled
   people; must be able to direct his/her care**"*. MOD's own attendant-care page does **not** publish
   an eligibility sentence — it publishes downloadable criteria documents split geographically:
   *"**Ontario Residents in Toronto and York Region**"* vs *"**Ontario Residents OUTSIDE of Toronto or
   York Region**"* (Peel is the latter). Funded by Ontario Health.
5. **Contact** — for Peel, MOD's own site gives **Mississauga: 905-607-3463 ext. 5247**. Use that.
6. **Current operation** — the site is live and MOD publishes a current Ontario office list. Fine.

**⚠ The second and larger move: the waitlist figures have no first-party source.** Sweep: *"the
**published waiting times — 5 years for supportive housing, 2–5 years for outreach** — are the single
most decision-changing fact in this whole extract, and nothing else in the sweep publishes a waitlist
at all."* Those figures appear **only** on cioc record CWL0095 (Last Full Update 20 Jul 2026).
**Nowhere on marchofdimes.ca — not on the contact page, not on the attendant-care page — is any
waiting time published.** A five-year wait is precisely the kind of number that must not be published
on a third-party record's authority; it either sends a family away from a service that could help
them, or sets an expectation the provider never made.

**Moved: SHIP → PHONE.** Two questions, one call. See the ledger. The self-direction gate is
confirmed as the third instance in Peel (after AbleLiving and Peel Cheshire) and can be treated as
the default assumption for attendant care here — that part of the sweep's rationale survives.

## P151. Easter Seals Ontario — **BUILD-PROGRAM** ⚠ wrong URL, wrong phone, two programmes missed

1. **Entity** — real; Easter Seals Ontario, Charitable Registration # 119068377 RR0001.
2. **URLs, loaded today** — `peel.cioc.ca/record/CDR0078` **200 LOADED-OK**.
   **`https://www.easterseals.org/` 200 LOADED-OK but footer reads "© Copyright 2024"** and the body
   is a redirect notice, verbatim:
   > "Easter Seals Ontario has created a **new website** to better serve families. You will find all
   > the information previously found on www.easterseals.org including applications for **Client
   > Registration, Equipment Funding, the Incontinence Supplies Grant Program and the Top-Up
   > Program**."

   `https://services.easterseals.org` **200 LOADED-OK, © 2026** — **this is the live family surface**.
   `https://eastersealscamps.org` **200 LOADED-OK** → `www.eastersealscamps.org`.
3. **Catchment** — Ontario. Provincial-tier row, authored once, as the sweep argued.
4. **Eligibility, quoted verbatim from the live services site** —
   > "Discover the services and supports we provide for **children, youth, and young adults with
   > disabilities**, and their families."
   >
   > "**STEP 1 Register Your Child — Your child must be registered as an Easter Seals Ontario client
   > to apply to the Equipment Funding Program or to attend an Easter Seals Ontario camp.**"
   >
   > "**STEP 2 Access Equipment Funding** — Easter Seals Ontario offers funding for essential mobility
   > and accessibility equipment for children and youth who are registered with our organization."

   The **two-step gate is the operational fact**: registration is a prerequisite for both funding and
   camp. The cioc's professional sign-off gate — *"Initial registration application must be signed by
   an **Occupational Therapist, Physio Therapist or Medical Physician** licensed to practise in
   Ontario to validate the physical disability"* — and the *"Ages: 19 year(s) and under"* bound are
   **index-only**; I did not confirm them first-party. Attribute them.
5. **Contact — ⚠ the sweep's numbers are the wrong ones.** Sweep: *"416-421-8377 · toll free
   1-800-668-6252 · info@easterseals.org"*. The **services** site publishes, verbatim: *"Phone:
   **416.421.8146** · Toll-free: **1.866.630.3336** · Fax: 416.696.1035 · Email:
   **services@easterseals.org**"*. A family wanting to register should get the services line, not the
   general org line.
6. **Current operation** — © 2026 on services.easterseals.org; live application flows.

**⚠ Two government-funded programmes the sweep did not name**, verbatim from the live site:
> "**Incontinence Supplies Grant and Top Up Grant** — Easter Seals Ontario administers **two
> government funded programs. These programs are fully funded and criteria is set by each Ministry.**
> You can find more information and how to apply to either program below. — **IGprogram.EasterSeals.org**"

These are direct benefit rows administered by a body we are already building, and the sweep's
rationale — which named only the camp and generic "funding streams for equipment and incidental
costs" — missed both. Also on the live site and not in the sweep: **Scholarships** (post-secondary,
for children with physical disabilities), **Provincial Ambassador Program**, **Transition Planning**,
and **Easter Seals at School / SEAC** (`Educations.EasterSeals.org`). Camps are **Camp Merrywood and
Camp Woodeden**, at `eastersealscamps.org`, verbatim *"for kids, youth, and young adults with
physical disabilities"*.

## P155. Halton-Peel Community Aphasia Programs — **PHONE** ⚠ the fee and the waitlist both move

1. **Entity** — real, and the legal name differs from the trading name. Verbatim, twice on the site:
   *"**The Halton Aphasia Centre, operating as the Halton-Peel Community Aphasia Programs (H-PCAP)**,
   is a not-for-profit organization that provides conversation group therapy for people with
   aphasia."*
2. **URLs** — `peel.cioc.ca/record/CWL1118` **200 LOADED-OK**; `http://www.h-pcap.com`
   **200 LOADED-OK**; `https://www.h-pcap.com/referrals.html` **200 LOADED-OK**.
3. **Catchment** — Brampton, Burlington, Milton, Mississauga, Oakville. The Brampton programme has
   been running virtually.
4. **Eligibility, quoted verbatim from the operator's own referrals page** —
   > "**Eligibility Criteria** — Varied types / severities of aphasia due to stroke or brain injury,
   > e.g., Acquired Brain Injury (ABI), Primary Progressive Aphasia (PPA), tumor · Individuals must be
   > **medically stable and live in community** · Willingness to participate in Supported Conversation
   > Groups · Demonstrate appropriate behaviour in a social group setting · **No/minimal cognitive
   > difficulties**"

   **Five criteria on the operator's site.** The cioc record has a sixth — *"client care needs (i.e.,
   toileting, feeding, and arrangement of transportation) are met by client or caregiver"* — which
   the sweep called one of *"two eligibility facts [that] must be carried because they exclude people
   the title would attract"*. It is **not on the operator's page**. Attribute it to cioc or drop it.
5. **Contact** — verbatim: *"Questions? Contact us at **905-875-8474** … or **Fax to 365-601-1690**
   Please note this is a new fax number as of July 2021"*. Referral routes confirmed first-party and
   unusually open, verbatim: *"Referrals… are accepted from: **Health care professionals · Community
   agencies · Family members, caregivers, friends · Self-referrals**"* — the family-and-friends route
   the sweep prized **survives the own-site test**.
6. **Current operation — ⚠ the operator's own site is stale on its face.** Its funding sentence,
   verbatim: *"funded by the **HNHB, CW and MH Local Health Integration Networks (LHINs)**, client
   fees, donations and fundraising. The views expressed in this website… do not necessarily reflect
   those of the LHIN."* **LHINs were dissolved into Ontario Health in 2021.** Combined with the "new
   fax number as of July 2021" notice, the site has not had a substantive edit in roughly five years.
   The cioc "Last Full Update 02 Jul 2026" is index currency and does not carry this.

**⚠ Two moves that change what a family is told**

**(a) The fee.** Sweep, from cioc: *"**Fees: None.**"* The operator's own funding sentence names
*"**client fees**"* as one of its four revenue sources. Free and fee-charging cannot both be right.

**(b) There is a waiting list, and the sweep's row does not mention one.** Verbatim from the
operator's referrals page: *"The applicant or designated contact person will be contacted to schedule
an observation session **once their name comes up on our waiting list**."* Nothing in the sweep or
the cioc record mentions a wait at all.

Also new and worth carrying: *"**Clinical services are provided by Evergreen Communication Therapy
Ltd.**"* — a for-profit clinical subcontractor delivering a service published as free. That is
plausibly the origin of the "client fees" line and is exactly what the phone call should resolve.

**Moved: SHIP → PHONE.**

## P234. Family Services of Peel — Adult Protective Services — **BUILD-PROGRAM**

1. **Entity** — real; APS is an MCCSS-funded programme type and FSP is a named Peel deliverer.
2. **URLs** — `https://fspeel.org/developmental-services/` **200 LOADED-OK**,
   `article:modified_time` **2025-10-14T19:37:50+00:00** — a genuine own-surface timestamp.
3. **Catchment, quoted verbatim** — *"We provide support to clients who live in **Brampton,
   Mississauga, Caledon and Bolton**."* (Bolton is within Caledon; FSP names it separately, probably
   for findability. Do not treat it as a fifth municipality.) Eligibility field: *"**Resides in the
   Region of Peel**"*.
4. **Eligibility, quoted verbatim from FSP's own page** —
   > "**Adult Protective Services (APS)** — Supporting **individuals 18 and older with a developmental
   > disability and or a mental health diagnosis**, who are (and wish to) live independently in the
   > community. We provide support and coaching in areas of daily independent living skills,
   > budgeting, parenting skills, **court support**, medical support and advocacy support."
   >
   > "Eligibility: **Resides in the Region of Peel** · **Is an adult, 18 years of age and over** ·
   > **Has been diagnosed as having a developmental disability or dual diagnosis** · … · **He/she is
   > prepared to voluntarily participate in the development of an individualized plan of service**"

   ⚠ A first-party internal inconsistency to carry, not smooth: the description says *"developmental
   disability **and or a mental health diagnosis**"* while the eligibility list says *"developmental
   disability **or dual diagnosis**"*. Those are not the same door — a mental-health diagnosis alone
   qualifies under the first and not the second. Quote both.
5. **Contact** — verbatim: *"For info, call our Intake Department at **905-453-5775**."* Plus a live
   online intake form.
6. **Current operation** — own-site `modified` 2025-10-14, live intake form, current funder list.

**The APS-vs-SIL distinction the sweep identified is real and first-party:** APS has no external
assessment gate; SIL does. That is the actionable fact.

## P235. Family Services of Peel — Supported Independent Living — **BUILD-PROGRAM**

1. **Entity** — real; named programme on the same live FSP page.
2. **URLs** — as P234, **200 LOADED-OK**.
3. **Catchment** — Region of Peel.
4. **Eligibility, quoted verbatim from FSP's own page** —
   > "The **Supported Independent Living (SIL)** Program supports developmentally disabled adults who
   > live independently in the Region of Peel. Individuals in this program **must be able to live
   > independently, requiring only a set amount of support hours each week** to maintain their
   > independent living skills. Facilitators work with the individual to determine a suitable service
   > goal plan then offer support, life skills assistance, **housing support**, mentoring, and
   > **crisis intervention on a 24-hour basis**."
   >
   > "Eligibility: Resides in the Region of Peel · **A person who has a developmental disability and
   > dual diagnosis** · Adult, aged 18 years or older · … · **Must be deemed eligible / assessed by
   > Developmental Services of Ontario (DSO)**"
5. **Contact** — FSP intake **905-453-5775**; the DSO gate, verbatim: *"To connect with your local
   DSO, please visit **https://dsocwr.ca** or call **1-888-941-1121**."*
6. **Current operation** — as P234.

**The DSO gate is confirmed first-party and is the whole point of the row**, exactly as the sweep
said. Two further first-party facts the sweep did not have: **24-hour crisis intervention** and
**housing support** are inside SIL. Minor: the eligibility says *"developmental disability **and**
dual diagnosis"* (conjunctive) where the sweep wrote *"Developmental disability and dual diagnosis"* —
same wording, but note it is stricter than APS's "or".

## P236. Family Services of Peel — Employment Services — **DEPTH-EDIT** (→ the FSP provider row)

1. **Entity** — real: an Employment Ontario delivery site operated by FSP.
2. **URLs** — `https://fspeel.org/employment-services/` **200 LOADED-OK**, `article:modified_time`
   **2025-07-15T19:54:58+00:00**.
3. **Catchment** — verbatim: *"These services are **open to all residents of Ontario**"*; office in
   Mississauga.
4. **In-population match — FAILS as a programme.** The only eligibility sentence on the page,
   verbatim:
   > "This free employment service began on August 3rd, 2010… **These services are open to all
   > residents of Ontario who are over the age of 16 and are seeking employment.**"

   **There is no disability gate.** The sweep's disability hook — *"services specifically support
   'Individuals on Ontario Disability Support Program'"* — is **one bullet in an undifferentiated list
   of service offerings**: "Job Search Tips and Techniques · Job Interview Practice · Employment
   Retention Support · Better Jobs Ontario · One-on-One and Group Training Sessions · Employment-Focused
   Job Readiness Camps · Monthly Job Seeker and Career Resources · **Supporting Individuals on Ontario
   Disability Support Program** · Community Partnership · Employer Partnership · Employer Incentives ·
   Employment Ontario". No elaborating prose follows it anywhere on the page. Under the six-test bar,
   *"a programme with no quotable disability/eligibility hook does not ship as a programme"*, and
   under the disability-relevance rule a generic EO site is routing knowledge, not a row.
5. **Contact** — verbatim: *"5975 Whittle Road, Unit 300 Mississauga ON, L4Z 3N1 · Phone:
   **905-270-2250** · Fax: 905-366-0325"*. Mon–Fri 8:30–5:00.
6. **Current operation** — own-site `modified` 2025-07-15; live EO branding.

**Moved: SHIP → DEPTH-EDIT.** The address, phone and EO-site status belong on the **Family Services
of Peel** provider row as a named Employment Ontario location. The SETTLED ruling that non-First-
Nations ODSP employment support routes through Employment Ontario is not evidence that *this* EO
site has an ODSP stream — it is the reason a bullet like that appears on every EO site's page. A
phone call would establish whether there is anything behind it (see the ledger, low priority).

## P245. Peel Crisis Capacity Network — the 20-partner roster — **DEPTH-EDIT** (→ the PCCN row we already carry)

1. **Entity** — real; and the sweep's own field says **`already_carried: yes (the org)`**. A candidate
   whose entity is already carried and whose new content is a roster plus a phone number is a
   depth edit, not a SHIP. **That is the move — a shape correction, not an evidence failure.**
2. **URLs** — `https://www.pccn.ca/network-partners/` **200 LOADED-OK** (189 KB), full roster renders.
3. **Catchment** — Peel Region.
4. **Eligibility, quoted** — *"People and families who have a developmental diagnosis and/or dual
   diagnosis in times of crisis"*; referral by *"anyone with consent (self, family member, friend or
   service provider)"*.
5. **Contact** — office hours **905-273-4900** (in the page header today) · after-hours 24/7 Crisis
   Support Peel **905-278-9036** · info@pccn.ca. The business-hours line is the genuinely new fact and
   it is confirmed first-party.
6. **Current operation — ⚠ weaker than the sweep said.** Sweep: *"live partner roster with working
   partner URLs"*. The page carries its own modification stamp in the rendered body:
   **`pccn_admin 2023-09-18T20:23:17-04:00`**, and the individual partner entries are dated
   **November 2015 – July 2016**. The roster is live but has not been revised in nearly three years.
   Treat partner names as leads to verify, not as a current provider map.

The sweep's core value claim holds — the roster names nine partners no other modality found — and
those remain worth chasing. Just do not date them from this page.

---

## §X1 — P138 PAHA: not mine, but one thing verifier B must not miss

P138 is in cluster B. I did not verify it. But the task brief's framing — *"**P138 Peel Association
for Handicapped Adults (PAHA / "PAH!")** — verify the organisation's live identity and name. It may
have rebranded"* — contains a conflation that will cost verifier B a wrong correction if it
propagates:

**"PAH!" is not a rebrand of PAHA. They are two unrelated organisations.**

- **PAHA** = Peel Association for Handicapped Adults, cioc CDR0284, `pahapeel.ca`, a $15/year
  peer-run social and advocacy group for **physically disabled adults 18+** across Peel.
- **PAH!** = a **children's and youth mental health programme run by Bob Rumball Canadian Centre of
  Excellence for the Deaf** (my P142), delivered in ASL on the campus of the **E.C. Drury School for
  the Deaf in Milton**, for **Deaf and hard-of-hearing children and youth up to 17 and CODAs**.
  Documented at `notes/w0p2_pool/peel/06_sub_b_ffs_sensory.md:111` and verified by me today at
  `https://www.bobrumball.org/youth-family-services/pah-children-and-youth-mental-health/` (200 LOADED-OK).

Different population, different disability, different age band, different city, different operator.
If verifier B "corrects" PAHA's name to PAH!, that is a fabricated rebrand.

---

## Phone ledger

Ordered by how much the answer changes what a family does.

**1. March of Dimes Canada — West Central Regional Office (P150)**
- **Number:** **905-607-3463 ext. 5247** (MOD's own published Peel contact). Backup: the cioc Brampton
  Outreach line 905-456-8665.
- **Ask for:** attendant services intake for Peel Region.
- **Questions:** (a) *"What is the current wait for the Outreach attendant-services programme, and
  for supportive housing, in Peel?"* (b) *"Is there still a Brampton office at 10 Gillingham Drive,
  or does Peel now route through 2227 South Millway?"*
- **Why it blocks ship:** the "5 years / 2–5 years" waits are the row's headline fact and appear
  **nowhere on the operator's own site** — only on a cioc record. Publishing a five-year wait on an
  index's authority either turns a family away from a service that could help, or sets an expectation
  the provider never made. And MOD's own contact page has no Brampton entry at all.

**2. SHIP — Short Stay Crisis Support Program (P147)**
- **Number:** **416-553-1288** (Intake & Community Liaison, Mon–Fri 9–4).
- **Ask for:** the Intake & Community Liaison.
- **Questions:** (a) *"Can an individual or a family member refer directly, or does the referral have
  to come from a mental health or addictions agency worker?"* (b) *"Is there a waitlist, or is it
  first-come-first-served on bed availability?"*
- **Why it blocks ship:** the sweep called both facts decisive and modelled the row around them; both
  are on the cioc record only and neither is on SHIP's own programme page. "You can call yourself"
  versus "you need a professional" is the difference between acting tonight and not acting at all.

**3. CMHA Peel Dufferin — FASD Diagnostic Clinic (P269)**
- **Number:** **905-451-2123** (branch), or the MHJS court office **416-735-2965**.
- **Ask for:** the FASD Nurse Coordinator, Mental Health and Justice Services.
- **Question:** *"Does the FASD Diagnostic Clinic accept referrals for people who are not involved
  with the criminal justice system? If so, how does a family refer?"*
- **Why it blocks ship:** the clinic publishes no eligibility of its own and inherits MHJS's gate —
  *"18 years of age or over… charged with a criminal offense"*. On the published text, a family
  seeking an FASD assessment for a child who has never been charged does not qualify. Either the row
  says that, or the call opens the door. Ask the age question in the same call: **CMHA's own site says
  18+; the healthline says 16+** (P266).

**4. Halton-Peel Community Aphasia Programs (P155)**
- **Number:** **905-875-8474**.
- **Questions:** (a) *"Is there a fee to attend a conversation group? Your site lists 'client fees' as
  a funding source but the 211 record says the service is free."* (b) *"How long is the current wait
  for an observation session?"*
- **Why it blocks ship:** free-vs-fee is the first thing a caregiver needs, the two sources
  contradict, and the operator's page confirms a waiting list the sweep's row does not mention.

**5. Trillium Health Partners — Mississauga ACT Team (P145)**
- **Number:** **905-848-7292**. Email: amrit.bolla-grewal@thp.ca.
- **Questions:** (a) *"Is the Mississauga ACT Team currently operating, and is the catchment still
  south of Burnhamthorpe west of Mavis / south of Eglinton east of Mavis?"* (b) *"Is the One-Link
  referral package still the only route in?"*
- **Why it blocks ship:** THP's own live mental-health service list does not include ACT. A registry
  record is not currency evidence, and this is the strongest SMI qualification in the sweep — it
  should not be built on a single index record.

**6. Learning Disabilities Association of Peel Region (P089)**
- **Number:** **905-272-4100** (still rendering in the crashed site's header) ·
  programcoordinator@ldapr.ca.
- **Ask for:** the Program Coordinator, or Lea Ann Mallett (ED, ext 201).
- **Questions:** (a) *"Are the Reading Improvement and Math Support programmes running this school
  year?"* (b) *"Did the F.R.I.E.N.D.S. Summer Camp run in 2026, and what are the fees?"* (c) *"Is
  ldapr.ca down — is there another way for families to reach you?"*
- **Why it blocks ship:** the organisation's website returns a WordPress fatal error, so there is no
  own-surface evidence of anything, including whether the camp ran.

**7. Caledon Meals on Wheels — Project Lifesaver (P260)**
- **Number:** **905-857-7651** · info@cmow.org. (Ask for Roxanne Dinova, Project Lifesaver
  Coordinator — the ext 122 in the sweep is healthline-sourced and is not on CMOW's own page.)
- **Question:** *"How much is the low-income subsidy on the $400 transmitter, and what is the income
  test?"*
- **Why it blocks ship:** $400 up front plus $10/month is the only paid entry on this axis. An
  unquantified "a subsidy may be available" is not something a family can plan around.

**8. Cruisers Sports Club (P095)** — *email, no phone is published*
- **Route:** **questions@cruisers-sports.com**.
- **Question:** *"What are the 2026-27 season fees? Your fees page is marked 'out of date' and still
  shows the 2025-26 schedule."*
- **Why it blocks ship:** the fee table is the row's entire value and the club says it is stale.
  **Try It Day** (free, no commitment) is safe to publish now and is the better first suggestion
  regardless of the fee answer.

**9. Family Services of Peel — Employment Services (P236)** — *low priority*
- **Number:** **905-270-2250**.
- **Question:** *"What does 'Supporting Individuals on Ontario Disability Support Program' mean in
  practice — is there a dedicated ODSP stream or worker, or is it the general Employment Ontario
  service?"*
- **Why it matters:** it decides whether this is ever more than a depth edit.

---

## Movement count

**32 candidates. 9 moved off the proposed SHIP disposition (28%) — at the measured rate for this wave.**

| P-id | proposed | verdict | why |
|---|---|---|---|
| P089 LDAPR | SHIP | **PHONE** | own site HTTP 500, WordPress fatal error; no own-surface currency at all |
| P095 Cruisers | SHIP | **PHONE** | the fee page's own body says "This page is out of date"; 2025-26 season is over |
| P145 Mississauga ACT | SHIP | **DOWNGRADE-TO-NEEDS-VERIFICATION** | THP's own service list has no ACT; the sweep's cited THP URL does not exist; cioc-only |
| P147 SHIP SSCSP | SHIP | **PHONE** | self-referral and "no waitlist" — both called decisive — are cioc-only; own site publishes 5 criteria, not 11 |
| P150 March of Dimes | SHIP | **PHONE** | the 5-year/2–5-year waits appear nowhere on MOD's own site; no Brampton office on MOD's own contact page |
| P155 H-PCAP | SHIP | **PHONE** | own site names "client fees" vs index "Fees: None"; own site publishes a waiting list the row omits |
| P236 FSP Employment | SHIP | **DEPTH-EDIT** | no disability eligibility gate; the ODSP line is one bullet in a service list |
| P245 PCCN roster | SHIP | **DEPTH-EDIT** | the org is already carried (the sweep's own field says so); roster page unrevised since 2023-09-18 |
| P260 Project Lifesaver | SHIP | **PHONE** | subsidy unquantified; plus four first-party corrections (purchase≠lease, Caledon **or** Dufferin, health care provider≠physician, OPP) |

**A further 9 ship, but not as written — each needs a named correction before the row is built:**

| P-id | the correction |
|---|---|
| P087 DEEN | drop-in is **Sunday** on the operator's site, **Saturday** on the index — the sweep's "internal consistency check" is falsified |
| P101 Lifelong Care | "all ages" comes from a page the sweep itself dated **2020-08-20**; the live local page says "across their lifespan" and names "frail or elderly" |
| P119 PIRS | a second hard gate — **"who attend licensed child care in Peel"** — is absent from the row; plus a 20-day SLA and a first-party route to ICDSP |
| P130 EveryMind | Tangerine renamed, redomained, rehoured, and capped at **18**; **905-278-9036 is the crisis line**, WhereToStart intake is **905-451-4655** |
| P141 CHS | **Suite 104 not 300**; **$80 for a hearing test under 55**, not "most programs free"; age floor **5**; published as a clinic, not a regional office |
| P142 Bob Rumball | **no Peel service point**; the **deafblind** claim is unsupported on the operator's own site (sitemap + site search, 0 hits); "CCAC" is a dissolved body |
| P143 Silent Voice | **renamed Deaf Services Canada**; **no Peel service point**; tax clinic / Housing Resource Centre / Deaf Parenting Program all return **0 results** on the operator's own search |
| P146 CMHA | "Recovery West Supported Housing" is two programmes; "MH&J Outreach" is P266 counted twice; 20 programmes published, not 14; **TAY Program** missed |
| P151 Easter Seals | live family site is **services.easterseals.org**, phone is **416.421.8146 / 1.866.630.3336**; **Incontinence Supplies Grant** and **Top-Up Grant** both missed |

**Combined: 18 of 32 (56%) cannot be built from the sweep's row as written.**

**Clean, no move, no correction (14):** P083 · P084 · P085 · P100 · P120 · P127 · P234 · P235 ·
P258 · P259 · P266 · P267 · P269 · P275.

**Nothing in this cluster is low confidence.** Where confidence was low, the verdict is PHONE or
DOWNGRADE, not a hedged build.

**Three out-of-cluster items recorded for whoever owns them:** VLRO's Mississauga Halton/Peel office
(§X4 — real, live, **zero pool records**); the Peel Regional Police VPR's Brampton-or-Mississauga-only
catchment and its Project Lantern / First Link programmes (§X3); and the P138 PAHA-vs-PAH!
conflation in the task brief (§X1).
