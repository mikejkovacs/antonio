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
