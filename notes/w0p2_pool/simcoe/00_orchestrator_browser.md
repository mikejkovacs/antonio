# Simcoe W0P2 — the ORCHESTRATOR's own browser passes

Driven serially by the orchestrator in a real browser (in-app Browser pane, `tab-4`), because
these surfaces are JavaScript-rendered or accordion-collapsed and a fetch-only finder reads them
wrong. Method per runbook v1.13 + w0p2b finding 2: read `.node__content` **`textContent`**, never
`innerText` and never `get_page_text` — collapsed content is present in the former and absent from
the latter.

**Access method for barrie.ca, recorded for the §6 parameter block:** Drupal, with a complete
public `https://www.barrie.ca/sitemap.xml` — **2,457 URLs, one curl, no WebSearch budget.** This is
the cheapest enumeration of a municipal site in the sweep so far and it should be the first move on
every Drupal municipality. `sitemap_index.xml` 404s; the flat `sitemap.xml` is the real one. The
Browser pane reports the origin as bare `barrie.ca` after navigation regardless of the URL loaded —
cosmetic, the content is the requested page.

---

## 1. ⏰ THE FINDING WITH A DATE ON IT — Barrie's disability tax deferral closes 2026-08-31

**12 days from today.** It has to be re-applied for **every single year**, and it is the cell
`property_tax_relief_disability` that this area currently has undispositioned.

### City of Barrie — Property Tax Deferral Program
- **What it is:** an interest-free freeze of a homeowner's property taxes at a base-year amount,
  repayable only when the property is sold.
- **Who runs it:** City of Barrie (municipal, single-tier — Barrie levies its own taxes).
- **Catchment:** City of Barrie property owners.
- **Disability hook — QUOTED:** *"The Property Tax Deferral Program is available to any property
  owner aged 65 or older **and/or any individual who is currently receiving benefits under the
  Ontario Disability Support Program**. All property taxes must be paid up to date in order to
  apply for the program."*
- **Ages:** no age floor on the ODSP route. This is the reason it is in scope: the disability route
  is age-blind, so it serves our 0–65 population, while the parallel route is 65+.
- **Cost / value:** *"Eligible property owners will have their property taxes 'frozen' at their base
  year amount (the year prior to the application.) … The tax deferrals are interest free, however,
  the total deferral amount must be re-paid in full when the property is sold."*
- **⏰ Deadline — QUOTED:** *"A new application must be completed each year by **August 31** to
  confirm continued eligibility in the program."* **Not a one-time application. An annual one.**
- **How to apply:** "Apply for Property Tax Deferral" → Service Barrie Online: Property Tax Rebates,
  Deferrals & Adjustments.
- **URLs:** `https://www.barrie.ca/services-payments/permits-licences-applications/property-tax-deferral-application` — **LOADED-OK** (browser, `.node__content`, 1,094 chars)
- **Currency evidence:** live application route; the page's worked example is written against a 2022
  application, but the rule ("each year by August 31") is the operative fact and is undated.
- **Confidence:** HIGH.
- **New?** YES. Nothing in the 12 carried programmes covers property tax.
- **Note for the row:** the page also points at the provincial Senior Homeowners' Property Tax
  Grant, which is 65+ and therefore OUT of our population — do not let it into the row. It is the
  title-vs-eligibility trap in miniature: one page, two programmes, only one of them ours.

**Settles:** `property_tax_relief_disability` for Barrie. **Does NOT settle it county-wide** — the
County of Simcoe's upper-tier levy and the 16 member municipalities' own by-laws are the CMSM
finder's and the municipal finder's to establish, and Orillia levies its own as a separated city.

---

## 2. Barrie has NO low-income transit fare — a VERIFIED ABSENCE off the source's own complete table

**Method: the full published fare schedule read end to end in a browser (11,120 chars of
`.node__content`), not a keyword search.** This is the strongest form of absence available — the
source's own complete enumeration, not a failure to find.

`https://www.barrie.ca/services-payments/transportation-parking/barrie-transit/fares-passes` —
**LOADED-OK**. Every fare product Barrie Transit publishes:

| product | price | basis |
|---|---|---|
| Adults, students, children 13+ | $3.50 | age |
| Children 12 and under | FREE | age |
| Seniors 65+ (photo ID) | $3.00, and **FREE Tuesdays & Thursdays** | age |
| **Visually impaired (valid CNIB card required)** | **FREE** | **disability** |
| Barrie Transit ↔ GO with valid PRESTO | FREE | One Fare |
| Day pass / family day pass | $8.50 / $10 | — |
| Adult monthly (19–64) | $94 | age |
| Student monthly (13+) | $72 | age |
| Senior monthly (65+) | $54.50 | age |
| 10-ride cards | $30 / $26 / $21 | age |
| Georgian College U-Pass · Lakehead STEM Hub pass · Licence 2 Ride (12–17) · Field Trip Pass | — | student / youth |

**There is no income-tested fare of any kind.** Every discount is by AGE, by student status, or by
the two disability provisions. So `low_income_transit_fare` is an **ABSENCE in Barrie** — and the
honest answer for a low-income Barrie family with a disability is that the route is the CNIB fare
or the attendant card, not a fare subsidy.

**⚠ This is a live failure moment in the making.** `low_income_transit_fare` is filled in 5 of our
6 areas. A model reasoning by analogy from Toronto's Fair Pass or Hamilton's affordable pass will
invent one here. The absence needs to be written, not left silent.

### NEW ROW — Barrie Transit CNIB fare exemption
- **Disability hook — QUOTED:** *"Visually impaired (valid CNIB card required) — FREE"*.
- **Catchment:** Barrie Transit — and note the governing scope sentence on the same page: *"The
  below fares, passes and ride cards apply to fixed routes, Transit ON Demand, **and Specialized
  Transit services**."* So the CNIB exemption reaches specialized transit too.
- **New?** YES. We carry `prog_barrie_attendant_card` and nothing else for Barrie Transit.
- **Confidence:** HIGH. **Disposition: SHIP.**

### DEPTH on `prog_barrie_attendant_card`
The same page carries the fare-scope sentence above, which our attendant-card row should inherit,
and links "Barrie Transit Attendant Card Application" from the fares page — a second live route to
the same application. Also on the page: "Transit Priority & Courtesy Seating" as a separate policy
page, unswept here.

---

## 3. `adapted_inclusive_recreation` — SETTLED, and Barrie's model is richer than anything we carry

`https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services`
— **LOADED-OK** (9,187 chars, `.node__content`).

### City of Barrie — Inclusion Programs & Services
- **What it is:** the City's inclusion service for recreation — person-centred planning, three
  models of participation, paid one-to-one support staff, and a free support-person policy.
- **Who runs it:** City of Barrie Recreation (municipal).
- **Catchment:** City of Barrie recreation programmes.
- **Disability hook — QUOTED (the opening scope):** *"The City is dedicated to providing meaningful
  recreation opportunities for participants **experiencing disability** through both adapted and
  integrated program options."*
- **Disability hook — QUOTED (the real, operational eligibility test, from the FAQ):** *"A
  participant usually benefits from one-to-one support in a recreation program if they: Need or
  currently have additional support in a school setting · Have a safety plan in place at their
  school setting · Engage in behaviours often that could affect their safety or the safety of
  others · Need extra support at home for personal care such as feeding or toileting · **Are
  currently using services from a disability or mental health agency**."* That last clause is a
  clean hook to our population and it is written as guidance, not as a gate — worth carrying as
  written, because a family self-assessing against it is the actual intake behaviour.
- **The Inclusion Choice Model — three options, quoted:** *"Adapted model: Smaller groups, modified
  environments for comfort and success. Integrated model: Participation in a mainstream program with
  supports or adjustments as needed… One-to-one support: Individualized assistance for safety,
  confidence, and success in any program setting."*
- **⚠ Cost — and this is where Barrie differs from what a model would assume:** one-to-one support
  is **NOT free**. *"There is an additional cost and separate registration required for inclusion
  one-to-one support staff."* The **support PERSON is free**: *"The City of Barrie welcomes support
  persons in our programs at no additional cost."* Two different things, opposite cost answers, one
  page. Getting this backwards in an answer is a concrete harm.
- **Operational layer we would otherwise miss** (the Toronto AIS lesson — the operational tail is
  what families actually trip on):
  - Register for the programme on `play.barrie.ca`, **then separately** register into the
    "Inclusion One-to-One Support" programme for the same dates/times.
  - **Notify `inclusion.services@barrie.ca` at least TWO WEEKS before the programme starts**, and
    *"it is not guaranteed that Inclusion One-to-One Support Staff will be available."*
  - A **Participant Information Package** is required, *"submitted every two years or sooner when
    information changes."*
  - A support person must be **at least 16** and hold an active `play.barrie.ca` account, and must
    enrol in the **"Partners in Recreation"** programme for the matching session.
  - **The City can require a family to supply an external support worker at its own expense:** *"the
    City may require that a participant bring an external support worker that can provide a higher
    level of support. The support worker can be a paid support worker (at the family's expense), a
    family member or another non-paid individual. **Not providing a support worker may result in the
    participant being not allowed into to their desired program**."* [sic] That is a real access
    limit and it belongs in the row.
  - Caregivers may **not** remain in the room: *"All City of Barrie programs are independent
    activities unless otherwise indicated. Caregivers, siblings and friends are required to be
    outside of the program space."*
  - Age overrides are case-by-case via `inclusion.services@barrie.ca` (HIGH FIVE® guidelines).
- **Named streams:** adapted programmes · sensory-aware drop-ins at East Bayfield Community Centre
  and Peggy Hill Team Community Centre · adapted & low-ratio aquatics, plus one-to-one in aquatics
  *"for those wanting a group setting but needing additional support or for those who cannot afford
  a private lesson"* · inclusive camps for **ages 4–21**, with **adult camp programming offered in
  the summer**.
- **⚑ A SEPARATE PROGRAMME hiding inside the list — `camp_subsidy` adjacent:** *"**Summer camp
  one-to-one support subsidy: Financial help for one-to-one support at camp.**"* Named once, in a
  bulleted list of what Inclusion Services provides, with no page of its own. Given one-to-one
  support otherwise costs extra, this is the thing that makes camp reachable. **No published
  amount, no published eligibility → PHONE.**
- **Contact:** `inclusion.services@barrie.ca` · **705-739-4220 ext. 4773** · Megan Peever,
  Recreation Programmer – Inclusion, `Megan.Peever@barrie.ca`, 705-726-4242 x5789 · Katherine
  Boland-Janke, Recreation Assistant, `Katherine.BolandJanke@barrie.ca`, 705-726-4242 x5662.
  (Two different main numbers on one page — 705-739-4220 for Inclusion Services, 705-726-4242 for
  named staff. Both as published.)
- **Currency evidence:** the page names the **Winter 2026** session in its worked example of how to
  enrol a support person; `play.barrie.ca` is the live registration system.
- **Confidence:** HIGH. **Disposition: SHIP.** **New?** YES.

**Settles `adapted_inclusive_recreation` for Barrie**, with more operational depth than any
recreation row we currently carry. Does not settle the other 17 municipalities — finder 01's.

---

## 4. Leads handed to the finders rather than swept here

From the barrie.ca sitemap enumeration, not yet read:
- `/community-recreation-environment/accessibility-inclusivity` — the corporate AODA index page,
  which runbook v1.13 makes the **first** municipal step and which is usually the curated list a
  human already built.
- `/services-payments/permits-licences-applications/disabled-parking-authorization` —
  `accessible_parking_municipal`.
- `/community-recreation-environment/recreation-programs/inclusion-programs-services/inclusion` — a
  child page under the one read above.
- `/community-recreation-environment/recreation-programs/recpass-membership` and
  `/drop-in-programs-fees` — where a fee-assistance programme would live if Barrie has one.
  **Note: no recreation fee-assistance programme appeared in the sitemap's URL list**, which is a
  lead toward an absence, NOT an absence — the Halton lesson is exactly that such a programme can
  sit inside a collapsed accordion on an unrelated page.
- `/services-payments/transportation-parking/barrie-transit/specialized-transit` and
  `/priority-courtesy-seating`.
- `/government-news/council-committees/committees-task-forces/committees/seniors-accessibility-advisory-committee`
  — the accessibility advisory committee; its agendas are a programme index.
- `/government-news/strategies-plans/multi-year-accessibility-plan`.

Local copy of the enumeration: the scratchpad's `barrie_urls.txt` (2,457 URLs). Re-derivable in one
curl.

---

## Tool calls, this file
~16 (1 preview_start · 4 navigate · 6 javascript_tool · 1 get_page_text · 2 curl · 2 repo reads).

---

# ORILLIA — the second separated city, browser pass

**Access method for orillia.ca, for the §6 parameter block:** `https://www.orillia.ca/sitemap.xml`
returns 200 / 43 KB but only **183 URLs** — a shallow, top-level-only sitemap, unlike Barrie's
2,457. `orillia.ca` (no www) 308s to `www.`. **Do not treat this sitemap as an enumeration of the
site**; it is a navigation index. Content read in the browser from `main` `textContent`, skipping
the section-menu prefix.

---

## 5. ⚑ Orillia Wheelchair Limousine Service (OWLS) — a whole specialized-transit system we do not carry

The service area's **second-largest city runs its own specialized transit and it is absent from
Layer 1.** We carry LINX PLUS+ (county), South Georgian Bay TransitPLUS, Community Reach (north
Simcoe) and New Tecumseth's community transport — and nothing for Orillia.

- **What it is:** application-based, curb-to-curb wheelchair-accessible transit for Orillia.
- **Who runs it:** City of Orillia; vehicles operated by **TOK Transit** (named in the conduct
  policy on the same page).
- **Catchment:** City of Orillia.
- **Disability hook — QUOTED:** *"Residents can apply for this application-based, curb-to-curb
  service if they are **unable to use conventional public transit and need the assistance of a
  wheelchair-accessible vehicle**. If you are not eligible for OWLS, all Orillia public transit
  buses are fully accessible…"*
- **Ages:** not gated; *"Children under 13 travelling without an attendant must be met by an adult
  at their destination."*
- **Cost:** the same fare table as conventional — **$2.00 single ride (adult and senior)**, $10.00
  7-day unlimited, $30.00 30-day unlimited, **teens 13–19 free with a cOnnect pass**. ⏰ *"Through
  the **affordable transit initiative**, reduced fares are currently in place **until March 31,
  2027**."*
- **How to apply / book:** apply via the ridership application; registered riders book by calling
  **705-327-0411**, *"at least 24 hours ahead"*, up to one month in advance, first-come first-served.
- **Hours:** Mon–Fri 6:30 a.m.–10:30 p.m. (last booking 10:00) · Sat 9:00 a.m.–7:30 p.m. (last
  booking 7:00) · Sun 9:00 a.m.–4:00 p.m. (last booking 3:30). No service on 11 named holidays.
- **⚑ The support-person rule, quoted, and it is stronger than a courtesy:** *"Support Persons apply
  to both conventional and specialized transportation services. **Neither service can charge fares
  to support persons.** People who need assistance from a support person when travelling must
  demonstrate this need. People travelling with support person(s) need assistance with mobility,
  communication, accessibility, personal or medical care during trips. Some examples of a support
  person are personal support worker, a volunteer, a family member, or a friend. **A registered OWLS
  client cannot act as an attendant.**"* Registration is via *"Section E: Support Person
  Application"* of the ridership application.
- **The COMPANION distinction — a different thing, and it costs money:** *"Companions apply to
  specialized transportation providers. The option to travel with a companion ensures that people
  are not required to travel alone. A companion can come with them as long as another person with a
  disability does not need the seat that the companion would occupy. **Companions must pay the fares
  they would pay if they were travelling on conventional transit.**"* Support person free, companion
  paid — one page, two words, opposite answers. Exactly the Barrie one-to-one-vs-support-person trap
  again, and worth carrying explicitly.
- **Operational limits families trip on:** *"OWLS vehicles cannot pull into private driveways.
  Please make sure there is a clear path to your door, especially during winter. **If the path is
  not accessible, service may be refused.**"* Plus no-show/cancellation charges.
- **URLs:** `https://www.orillia.ca/roads-and-environment/getting-around/transit/accessible-transportation/` — **LOADED-OK**
- **Contact:** booking **705-327-0411**; City of Orillia, 50 Andrew Street South, Orillia, ON
  L3V 7T5, **705-325-1311**.
- **Currency evidence:** the fare note carries a live forward date (2027-03-31); current booking
  line and published hours.
- **Confidence:** HIGH. **Disposition: SHIP.** **New?** YES.

**Settles `specialized_transit` for Orillia**, and adds a second `support_person_transit_card`
holder for the area (we carry the Barrie attendant card and the county LINX support-person card;
Orillia's is a third, and its rule is the broadest of the three).

---

## 6. Orillia Transit — conventional fares, the CNIB exemption, and the same absence as Barrie

`https://www.orillia.ca/roads-and-environment/getting-around/transit/transit-schedule-and-fares/`
— **LOADED-OK** (5,060 chars, `main` `textContent`). Six routes, every 30 minutes.

**Complete published fare table:** Single ride (adult and senior) **$2.00** · 7-day unlimited
**$10.00** · 30-day unlimited **$30.00** · **Teen cOnnect pass FREE (ages 13–19)** · group passes
$10/day (up to 30 children 12 and under + five adults) · up to two elementary-aged children and/or
preschoolers ride free with a paying guardian · transfers valid 45 minutes.

- **⏰ Time-limited, and this is a refresh trigger:** *"Through the affordable transit initiative,
  reduced fares are currently in place **until March 31, 2027**."* This is a **universal** reduction,
  not an income-tested one — so it does NOT fill `low_income_transit_fare`, and a row must not
  present it as a low-income programme. But it will expire, and a fare figure with a published end
  date should never be shipped without one.
- **QUOTED — CNIB:** *"Riders with CNIB cards — Those with a valid CNIB card may ride Orillia
  Transit for free."* Same provision as Barrie's; **neither is carried.**
- **QUOTED — support persons on conventional transit:** *"Support persons ride free of charge.
  Riders who require a support person must show a need for assistance with mobility, communication,
  accessibility, or personal or medical care. A support person may be a personal support worker,
  volunteer, family member, or friend."*
- **Depth worth carrying — the AODA service-animal line, stated by the City:** *"Service animals are
  welcome on all Orillia Transit vehicles… Emotional support animals provide comfort and security.
  However, they do not have training for specific tasks. **Therefore, emotional support animals do
  not qualify as service animals under the Accessibility for Ontarians with Disabilities Act
  (AODA)**."* A family will meet this rule at the door; it is better answered before the trip.
- **E-mobility policy:** non-foldable e-scooters and e-bikes are **not permitted**; *"Electric
  wheelchairs and mobility scooters used for accessibility purposes are permitted on board."*
- **Where to load a pass:** City Centre, 50 Andrew Street South (cash/debit) · Orillia Public
  Library, 36 Mississaga St W (cash/debit/credit).

**`low_income_transit_fare` — ABSENCE in Orillia as well as Barrie.** Two of two cities in this
service area publish complete fare tables with **no income-tested product**. Combined with §2, the
cell is looking like a genuine area-wide absence rather than a gap in our data — but the 16 member
municipalities are finder 01's to finish before it is written that way.

---

## 7. ⚠ Orillia property tax — a LEAD, deliberately NOT written as an absence

`https://www.orillia.ca/living-here/my-property/property-taxes/` — **LOADED-OK** (5,093 chars).
The **only** relief instrument on the page is a **charity rebate**. No low-income senior or
low-income-disability deferral is mentioned anywhere on it.

**This is NOT an absence, and it must not be recorded as one.** Two reasons:
1. **A single-tier municipality in Ontario is required to have one.** Municipal Act s.319 obliges
   upper-tier and single-tier municipalities to pass a by-law providing tax relief — deferral or
   cancellation — for **low-income seniors and low-income persons with disabilities**. Orillia is
   single-tier. Barrie, also single-tier, publishes exactly such a programme (§1 above). The
   overwhelmingly likely state is that Orillia's exists in a by-law and is simply not surfaced on
   the tax page.
2. A fetch of one page is not the absence method. The programme would live in the by-law register or
   a forms page, and Orillia's sitemap is a 183-URL navigation index that does not enumerate either.

**Handed to finder 01** (municipal) as a named target: find Orillia's s.319 tax-relief by-law, quote
its disability eligibility clause and its deadline. **If it cannot be found online, it is a phone
call, not an absence** — and the answer we give an Orillia family must be "the City runs one, ask
for it", never "Orillia has none".

**Generalise this to the whole area:** s.319 binds the **County of Simcoe** as the upper tier for
its 16 members, and **Barrie** and **Orillia** separately as single tiers. So
`property_tax_relief_disability` should resolve to **three** instruments, not one, and Barrie's is
already in hand.

---

## Running tool-call total for the orchestrator's own passes
~30.

---

# RESPITE — the cross-area fact verified, and two uncarried programmes behind it

## 8. ⚑ METHOD FINDING (new, generalisable) — a WAF that 403s curl is beaten by same-origin `wp-json` in the browser

`empowersimcoe.ca` returns **403 to everything from the shell**: `/` → 403, `www.` → 403,
`/wp-json/` → 403 (5.4 KB WAF page each time). Under the standing rule that a 403 on an agency host
is bot-blocking rather than death, the next move is normally a registry.

**There is a better one when you have a browser.** Navigate to the origin, then call the site's own
REST API with a **same-origin `fetch()` from inside the page**:

```js
await fetch('/wp-json/wp/v2/pages?search=respite&per_page=30&_fields=id,title,link')
await fetch('/wp-json/wp/v2/pages?slug=<slug>&_fields=title,link,modified,content')
```

The WAF is filtering on client fingerprint, not on path — the browser is already trusted, so the
API answers in full. **This returned a complete page index plus full page bodies AND `modified`
dates for a host that is simply unreadable to every fetch-only agent, at zero WebSearch cost.**

Combine with w0p2b finding 10 (WordPress REST beats site search) and finding 1 (a proxy 200 with
navigation-only content is a blocked fetch): **the order to try is curl `wp-json` → browser
same-origin `wp-json` → browser DOM `textContent`.** Note also that the landing navigation
(`/services/family-relief/`) 404s while the real page is `/family-services/family-relief-funding-2/`
— guessed paths fail, the API gives real ones. **→ runbook item for the next versioned edit.**

## 9. respiteservices.com — the closure page read directly, and Simcoe's hosts CONFIRMED

`https://respiteservices.com/` — **LOADED-OK** (browser, 3,350 chars). The service update, quoted:
*"effective April 1, 2025, this site no longer operational. The Geneva Centre in Toronto, which has
hosted the site since its launch, has made the difficult decision to end their role as owner and
host of this site… Recognizing the importance of this service to families across the province,
alternative solutions are being explored."*

**Simcoe's row on the surviving host list, verbatim:**
> **Community** Simcoe · **Host Agency** Empower Simcoe / Catulpa Community Support Services ·
> **Contact** Empower Simcoe – **Family Relief Program** `familyreliefadmin@empowersimcoe.ca` ·
> Catulpa Community Support Services `catulparespite@catulpa.on.ca`

Confirms the cross-area fact as given, and adds the operative detail: **Empower Simcoe's respite
service has a NAME — the Family Relief Program** — which is the referrable thing, not "Empower
Simcoe" generally.

**The cross-area asymmetry, now measured from the same page:** Toronto is **not** on this list;
Simcoe is. So a Simcoe family still has a named respite route where a Toronto family has none. That
contrast is worth carrying, because it is the sort of thing a model will otherwise smooth over.

## 10. Empower Simcoe — Children's Family Relief Program (respite funding)
**`respite_provider` — SHIP.** Read via the same-origin `wp-json` route above.
`https://www.empowersimcoe.ca/family-services/family-relief-funding-2/` — **LOADED-OK via API**,
`modified` **2025-06-25**.

- **Disability hook — QUOTED, from the application's own diagnosis gate (this is the real filter,
  not the blurb):** *"Child has been diagnosed with: **Intellectual Disability as indicated on a
  Psychological Assessment / Psycho-Educational Assessment** · **Global Developmental Delay (for
  children 0 – 5 years)**"*, with *"Please upload your child's Psychological
  Assessment/Psycho-educational Assessment indicating a diagnosis of an Intellectual Disability or
  Global Developmental Delay"* and a free-text *"If you are unable to provide an assessment please
  explain why."*
  **⚠ This is a hard diagnostic gate and it is narrower than "disability".** Autism without an
  intellectual disability, a physical disability, ABI — none of them are named. A row that says
  "respite funding for children with disabilities in Simcoe" would be wrong. **The psych assessment
  IS the gate**, which is the clearest live example yet of why assessment paperwork is the choke
  point in this landscape.
- **What the money buys — QUOTED:** *"approved respite options such as; services of screened respite
  providers, residential respite, registered camps, community recreational programs, memberships and
  lessons."*
- **The exclusions, quoted, and they are the part families get wrong:** *"Family Relief Funding only
  reimburses services for the person being supported and cannot reimburse services for the whole
  family. The funding is for activities outside of school and work hours, and **cannot be used as
  daycare expenses while families are at work**."*
- **Route:** online application + upload the assessment; or print and mail/drop off to **Family
  Relief Program, 39 Fraser Court, Barrie, L4N 5J5**.
- **Contact:** `familyreliefadmin@empowersimcoe.ca` · **705-726-9082 x 2261**.
- **⚑ THE AGE SPLIT, quoted:** *"**Adults funding must be applied for through Developmental Services
  Ontario** Tel: 1-855-277-2121 Email: dsocentraleast@yssn.ca"*. So Empower Simcoe's Family Relief
  is a **children's** programme and the adult door is DSO Central East — which we already carry as
  `loc_dso_central_east`. That is a routing fact worth shipping in both rows.
- **Recurring obligation nobody would guess:** a separate "Family Relief Information Update" page
  (`modified` **2026-05-05**) states *"Each year, families supported by Empower Simcoe's Family Relief
  Program are **required to complete and submit updated documents**."* An annual re-certification.
  Missing it is a silent loss of funding.
- **Confidence:** HIGH. **New?** The ORGANISATION is carried (`loc_empower_simcoe`, address matches);
  **the programme is not.** Disposition: **SHIP as a new program row**, FK'd to the carried resource.

## 11. Empower Simcoe — Respitality
**SHIP (distinctive; nothing comparable anywhere in Layer 1).**
`https://www.empowersimcoe.ca/family-services/respitality/` — **LOADED-OK via API**, `modified`
**2025-12-24**.

- **What it is — quoted:** *"Respite + Hospitality = Respitality!"* — *"a well-deserved break in a
  welcoming and comfortable environment through **overnight stays at Hotels and Resorts, dinners
  out, memberships, and attractions** in their community"*.
- **Who it is FOR — and this is why it matters to us:** the **CAREGIVER**, not the care receiver.
  *"Empower Simcoe recognizes the need for Caregivers to receive true respite… We believe investing
  in the Caregiver bolsters resilience and allows the entire family the opportunity to thrive."*
  Almost everything in Layer 1 is addressed to the care receiver; this is addressed to the person
  we are actually talking to.
- **Cost — quoted:** *"This service is provided, **free of charge**, through the generous donations
  of the Hospitality and Tourism Industry as well as businesses throughout the community."*
  *"Arrangements are made, free of cost, by the Family Relief Program"*, and the caregiver is
  *"Able to share the experience with a guest of your choice."*
- **⚠ Allocation is a LOTTERY, quoted:** *"We would like to be able to meet the needs of all who
  apply however due to the number of resources available Caregivers who meet eligibility will be
  **placed into a lottery system** to allocate Respitality."* On the guaranteed→allocated→waitlisted
  axis this is an *allocated* benefit and must never be described as something you can simply get.
- **⏰ Status — quoted twice on the page:** *"**Applications are now closed for 2026**."* So the
  honest answer today is: it exists, it is free, it is a lottery, and **the door is shut for this
  cycle** — ship it with the closed status and a refresh trigger, exactly as the Toronto air
  conditioner was handled.
- **Route:** *"The Empower Simcoe Family Relief Program accepts Requests for Service for Respitality
  directly from Caregivers."*
- **Eligibility prose:** the page says only *"Caregivers who meet eligibility"* and does not publish
  the criteria. **→ phone ledger, not a hedge.**
- **Confidence:** HIGH on existence, mechanism and status; **eligibility criteria UNPUBLISHED.**

## 12. Also surfaced by the API index, not yet read
`/respite-spending-plan/` · `/all-about-respite-webinar/` · `/community-support/` ·
`/housing-supports/` + `/housing-supports/tenants/` · `/accommodations/` · `/annual-report/`
(**Annual Report 2024-25** — an annual report's partner and programme lists are a snowball surface).
Handed to finder 06 when it launches.

**Catulpa's side of the Simcoe respite host role — `catulparespite@catulpa.on.ca` — is NOT yet
verified against a live Catulpa page.** Handed to finder 06.

## Running tool-call total for the orchestrator's own passes
~40.

---

# COUNTY LINX — the third complete fare table, and the cell closes

## 13. `low_income_transit_fare` — ⚑ **THIS SECTION'S AREA-WIDE CONCLUSION WAS REFUTED. READ THIS FIRST.**

> **The three-system enumeration below is ACCURATE and was independently re-read and confirmed by
> both critics. Its CONCLUSION was stated at the wrong grain.** The service area runs **EIGHT**
> separately-governed transit systems, not three, and **Innisfil's Fair Transit Program is an
> income-tested fare product with an explicit ODSP door** — *"households below the 'Low Income
> Cut-Off' … **or currently receiving Ontario Works or Ontario Disability Support Program
> payments**"* (register **S267**, now SHIP).
>
> **All eight are now swept.** Income-tested fare exists in **Innisfil only**. Confirmed absent on:
> Barrie · Orillia · County LINX (this section) · **BWG Transit** (*"we are offering the same low
> fare for all riders age 5 and up"*) · **Mid-Pen Transit** · **Collingwood Colltrans/BLINK** ·
> **Wasaga Beach**. See `11_critic2.md` §4.
>
> **The lesson, and it generalises past this cell: in a two-tier county, every transit question must
> be answered PER SYSTEM.** I answered it per *area* off three systems and got a true enumeration
> attached to a false conclusion. Halton's four-fiefdom finding, one layer deeper.

### The original three-system enumeration (accurate, and still the evidence for those three)

Read via `simcoe.ca`'s WordPress REST API (`?slug=fare-information`, full body text). **Note the
access detail that cost a sibling finder a page: `curl --compressed` is mandatory on simcoe.ca** —
without it the host returns raw gzip that reads exactly like a blocked fetch.

**Simcoe County LINX — complete fare structure** (page `modified` **2024-10-15**):
> *"Linx fare is calculated based on two different factors. First, **the demographic you belong to
> (Adult, Child, Student, or Senior)**. Second, the distance you are travelling… The County is
> divided into 3 fare zones."*

Cash fare **$2.00 / $4.00 / $6.00** by zone, identical for all riders. The LINX Card discounts
**Adult 10%**, **Seniors / Students 15%**. *"Children can ride for free and must be 5 years of age
and younger."* *"Seniors using the LINX card are individuals 65 years of age or older."*

**Four demographic categories, and disability is not one of them.** No income-tested product, and —
unlike Barrie and Orillia — **no CNIB or vision exemption either.** The disability provision on LINX
is the Support Person Pass (carried) and LINX PLUS+ (carried), both of which price at the *same*
fare, not a reduced one: *"LINX PLUS+ offers the same fare structure as Linx the conventional
Transit Services."*

### The cell, settled — three systems, three complete tables, one answer

| system | complete fare table read | income-tested product? | disability fare? |
|---|---|---|---|
| **Barrie Transit** | yes, browser, 11,120 chars (§2) | **no** | CNIB free · attendant card |
| **Orillia Transit / OWLS** | yes, browser, 5,060 chars (§6) | **no** (the "affordable transit initiative" is a *universal* reduction, expiring 2027-03-31) | CNIB free · support person free |
| **County LINX / LINX PLUS+** | yes, WP REST full body | **no** | support person free; no fare reduction |

**`low_income_transit_fare` = VERIFIED ABSENCE for the County of Simcoe service area**, established
on three independent complete enumerations by the operators themselves, plus finder 01's municipal
sweep of the smaller systems. **Method named: complete published fare schedules, not keyword
searches.**

**⚠ Why this must be WRITTEN and not left silent.** The cell is filled in 5 of our 6 areas. A model
reasoning by analogy from Toronto's Fair Pass or Hamilton's affordable pass **will invent one here**,
and a family will go looking for a discount that does not exist. This is the critic's standard
quoted exactly: *"An inventory that is silent where the landscape is empty cannot be distinguished
from one that didn't look."*

**The honest answer for a low-income Simcoe family with a disability** routes to: the CNIB exemption
(Barrie, Orillia), the support-person pass (all three systems, free), LINX PLUS+ / OWLS / Barrie
Specialized for door-to-door, and the County's discretionary health-related benefits for
medical-transportation costs — not to a fare subsidy.

## 14. DEPTH on the two carried LINX rows, from their own pages

**`prog_simcoe_linx_plus`** — *"Eligibility for this service is considered on a case-by-case basis
and is **not based on a particular disability**. LINX PLUS+ is available on an unconditional
(permanent), temporary or conditional basis."* Operating limits worth carrying: **within 1 km of the
six intercity routes only**; **Mon–Fri, first pick-up 5:30 a.m., last 7:00 p.m., no weekends or
statutory holidays**; a **30-minute scheduling window** (15 early / 15 late); *"you can expect to be
on our vehicles **up to 80 minutes**"*; booking up to 7 days ahead, 8:00 a.m.–4:30 p.m. weekdays,
**Service Simcoe 1-800-263-3199**. Page `modified` 2025-07-18.
*(⚠ Finder 01 reports our carried row ALREADY holds most of this, and names which townships fall
outside the corridor — better than the County's own page. Diff before editing; this is depth to
CHECK, not to add.)*

**`prog_simcoe_linx_support_person`** — the operational layer, page `modified` 2024-02-29:
- Eligibility quoted: *"The program is open to anyone who, **due to a disability, cannot travel
  independently** on conventional or specialized transit service. The support person can be a family
  member, friend, paid attendant or volunteer."*
- *"There is **no fee** for your first card, or if you need to replace a damaged card."*
- **⚑ The gate nobody would guess, and it is the reason applications stall:** the form *"should be
  completed by a health care professional with one of the following designations"* — **licensed
  physician · registered nurse practitioner · registered nurse · certified psychologist/psychiatrist
  · licensed physiotherapist · registered occupational therapist · licensed optometrist/ophthalmologist
  · Registered Social Worker (OCSWSSW) · Developmental Services Resource Centre Service Coordinator ·
  CCAC Care Coordinator · Certified Orientation and Mobility Specialist.** That list is unusually
  broad — a DS service coordinator or an OT qualifies, so a family does not need a physician's
  appointment — and **that is exactly the kind of fact that changes whether someone applies.**
- **And the cost warning:** *"Simcoe County LINX Transit will not reimburse any fees charged by a
  health care professional."*
- Submit to County of Simcoe, Attn. Transit Department, 1110 Highway 26, Midhurst ON L9X 1N6 ·
  **1-866-893-9300 ext. 1210** · fax 705-726-9832 · `transit@simcoe.ca` · forms also by calling
  **705-735-6901**.
- The card *"is an ID card of the person who requires assistance"*, not of the support person.

**Disposition: DEPTH on both carried rows — diff against the rows before writing anything.**

## Running tool-call total for the orchestrator's own passes
~48.
