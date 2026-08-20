# Hamilton — build verification (W0 Part 2)

**Verified live 2026-08-20.** Every URL recorded below was loaded on that date; the status recorded
is today's status, not the sweep's. Where a fact moved between the sweep and today, the move is
stated, not smoothed over.

This is the stage between the completed retro sweep (`notes/dossiers/hamilton.md`, register
`hamilton_pool.csv`, 284 candidates H001–H284) and the row build. Nothing here has been written to
`data/`. This file is the build session's input: a verdict per item, the six tests with evidence,
and field-ready facts.

## What was verified, and what was not

| input | n | treatment |
|---|---:|---|
| `SHIP` in the register | 141 | **all verified** to the six-test bar, live |
| `10_sub_a_conditions.md` (late file, NOT in the register) | 6 evidence blocks | **all verified** — E1–E6, folded in as H-late items |
| `NEEDS-VERIFICATION` | 53 | **16 verified** — those whose absence would leave a coverage cell or a dossier headline unbacked. **37 declared as backlog** (§L) |
| `PHONE` | 3 | **stay PHONE** (§P). Not talked into rows |
| `DEPTH` / `OUT-OF-SCOPE` / `ABSENCE` | 49 / 25 / 13 | not re-verified as candidates; the ABSENCE set feeds the grid lines in §G |

Verification ran as four parallel batches, each against the same bar:

- **§A — municipal / CMSM**: the City of Hamilton's own programme layer, the corrections to it, the
  former-municipality community-support bodies, and the two both-directions-unsettled disputes.
- **§B — provincial-programme local agents**: ASCY, RJCHC, OAP, ADP, the hospital layer, MCCSS, and
  the uncarried mental-health system.
- **§C — providers and DS agencies**: Community Living Hamilton's programme layer, AbleLiving, VON,
  the adult day layer, respite, supportive housing, employment.
- **§D — health and condition organisations**: the condition-specific axis (including the late
  file), sensory and deaf-serving, adapted recreation and sport, Indigenous bodies, community
  transport, and the directory layer that settles `community_info_211`.

Then **§G** drafts Hamilton's grid disposition lines, **§S** rolls up the verdict counts and the
movement rate, **§P** holds the phone items and **§L** the declared backlog.

## The bar every item was held to

1. **Entity** — the body exists under the name we would print, corroborated where possible on a
   source that is not itself.
2. **Every URL, parent and child** — loaded today, status recorded. A stored URL that was never
   loaded is not evidence.
3. **Catchment — quoted** in the source's own words.
4. **In-population — quoted eligibility prose.** The title is not the eligibility; this project's
   most-repeated trap is a programme whose name implies our population while its eligibility
   excludes it.
5. **Contact** — first-party, usable.
6. **Dated currency** — a first-party dated artifact. **Registries prove existence and catchment,
   never currency.**

And the standing rules, each of which was earned by a failure on this wave:

- A 200 is verified by its body. Cloudflare interstitials, `r.jina.ai` fake-200s and login walls
  return 200 and are not loads.
- Own-site leg over named-and-checked lists.
- **A correction quotes both sides** — the carried row's current value and the new value with its
  source. A difference cannot be evidenced from one side. (Six of this sweep's fifteen corrections
  were refuted for exactly this reason; one of them, C6, pointed the opposite way to the truth.)
- Any negative disk claim is timestamped.
- Strikes never hedge a row. Dissolutions and renames do.
- Future-dated facts are phrased true in both windows, with a refresh trigger named.
- Low confidence does not ship.

---

# §0. The two both-directions-unsettled disputes — both settled

The sweep left two items that "must not ship either way". Both are now settled from primary sources
loaded 2026-08-20. Neither settles the way the critic guessed.

## Dispute 1 — the live Hamilton income tables

**The pool framed this as "two live LIM tables". It is four LIM-labelled tables and two further
income tests that are not LIM at all.** Every hamilton.ca page in the batch that publishes an income
test, loaded today with a desktop-Chrome UA:

| page | its own Date modified | what it publishes | 1-person figure |
|---|---|---|---|
| Special Supports Program | **2026-08-12** | "Statistics Canada Low-Income Measurement (LIM)", 10 rows | **$31,317** |
| Snow Clearing Subsidy | **2026-07-02** | LIM, 10 rows — **identical to Special Supports, byte for byte** | **$31,317** |
| Housing Emergency Fund | **2026-07-24** | LIM, 10 rows — **identical to Special Supports** | **$31,317** |
| HSR Fare Assist | **2026-05-25** | "current Statistics Canada Low-Income Measurement (LIM)", 10 rows | **$30,255** |
| Home Management Program | **2026-03-18** | a table labelled only "Income (after taxes)" — **the words LIM / Low-Income Measure appear nowhere on the page** | **$24,600** |
| Ontario Renovates PWD | **2025-08-13** | no table — a flat cap, "maximum total household gross annual income at or below $60,000" | n/a |
| Tax Assistance Programs | **2026-06-11** | no LIM — a CRA **line 15000 (Total Income)** test | **$44,568** |

And a fifth threshold sits outside the City entirely: Flamborough Connects' Snow Angels publishes
*"annual income of $40,000 or less for an individual or $50,000 or less for a couple"*, which
matches none of the above.

**The City tells us the mechanism on its own page.** The Housing Emergency Fund page says verbatim
*"income threshold is based on the **2022** Statistics Canada Low Income Measure (LIM) as follows:"*
and the table heading immediately beneath it reads *"**2023** Statistics Canada Low Income Measure
(LIM)"* — two vintages, one table, one page, modified 2026-07-24, citing StatCan table
11-10-0232-01. The City is publishing different LIM vintages on different pages and mislabelling at
least one of them.

### ⚖ Ruling (coordinator, 2026-08-20): do not choose a vintage

**Store each programme's income table against its own page and its own Date modified. Do not
normalise. No single "Hamilton LIM" may exist anywhere in this build.** A single value would be
wrong for at least three of the four programmes no matter which one you picked.

Concretely, the build does four things:

1. **`CORRECTION-EDIT prog_hamilton_special_supports`.** Our row is carrying **the wrong page's
   numbers**, and this is the reverse of what the critic guessed.
   - **our side today**, `notes`, `last_verified_date` 2026-06-02: *"Income table (1-person ~$30,255
     to 4-person ~$60,510) read from the site 2026-06-02"* — that is **Fare Assist's** table stored
     against the **Special Supports** row.
   - **the source side**, `https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/special-supports-program`,
     **200 LOADED-OK**, Date modified **2026-08-12**: $31,317 · $44,289 · $54,243 · $62,634 ·
     $70,027 · $76,711 · $82,857 · $88,578 · $93,951 · $99,033, under *"Have a total family income
     below the current Statistics Canada Low-Income Measurement (LIM) for your family size"*.
2. **`prog_hsr_fare_assist` keeps its own published table** — $30,255 · $42,787 · $52,403 · $60,510 ·
   $67,652 · $74,109 · $80,047 · $85,574 · $90,765 · $95,675 — **noted as the oldest page
   (2026-05-25) and the lone outlier**, ~3.5% below the other three, consistent with it still
   publishing the prior year's LIM. It is 3-against-1, not 1-against-1.
   ⚠ The City's page renders the 6-person figure as **`$74.109`** — a period, not a comma. That is
   the City's typo, not ours. Ship the corrected `$74,109` and record that the source is malformed.
3. **Every affected row's `notes` carries one shared sentence, verbatim:**
   > "Hamilton publishes different LIM vintages on different pages (its HEF page cites 2022 LIM above
   > a table headed 2023 LIM) — this row stores its OWN page's figures; do not normalise across
   > programmes."
   Affected: `prog_hamilton_special_supports` · `prog_hsr_fare_assist` ·
   `prog_hamilton_snow_clearing_subsidy` · `prog_hamilton_housing_emergency_fund` ·
   `prog_hamilton_home_management` · `prog_hamilton_rap` (RAP was out of batch scope and must be
   re-read at build time before its table is touched).
4. **One new phone-ledger line to the City** — see §P: which LIM vintage is authoritative going
   forward, and flag the `$74.109` typo on the Fare Assist page.

**Refresh trigger:** Fare Assist is the stale page — re-read it whenever Special Supports moves, and
re-read all three each **July** (both newer pages were touched in July/August 2026).

## Dispute 2 — the $200 property-tax application fee — **our row is right; the sweep's browser pass missed the accordion**

`https://www.hamilton.ca/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs`
— **200 LOADED-OK** with a desktop-Chrome UA, 1,023,741 bytes of raw Drupal HTML, Date modified
**2026-06-11**, every accordion body present in the raw HTML.

| our side (`prog_hamilton_property_tax_deferral`, verified 2026-06-02) | the City's side today |
|---|---|
| "…full deferral carries interest (4.45% in 2026) plus **a $200 application fee and an annual renewal fee**." | > "A non-refundable application fee of **$200 (plus HST)** must be paid at the time of application (**annual renewal fee of $100 plus HST** thereafter)." |
| "Income thresholds (~**$43,704** increase / ~$44,568 full) read from the site accordion 2026-06-02" | **Both** streams now test at **$44,568** — CRA 2025 Notice of Assessment, **line 15000 (Total Income)**, adjusted for pension-income splitting (T1032). **The $43,704 figure is no longer on the page.** |

Corroborated in the linked form:
`https://www.hamilton.ca/sites/default/files/2026-03/propertytaxes-full-deferral-of-tax-application-2026.pdf`
— **200 `application/pdf`**, 615,555 bytes, 2 pages, text extracted; the identical sentence appears
in the form's IMPORTANT INFORMATION checklist.

**The negative is honest about its method:** the raw HTML (not `innerText`) was searched for `200`,
`fee`, `renewal` and `HST`, plus the full extracted page text and the extracted text of both
deferral PDFs.

### ⚖ Ruling: the fee is present, and our row is right — but incomplete in three ways

`CORRECTION-EDIT prog_hamilton_property_tax_deferral` (spec at `H246`, §A): add **"(plus HST)" on
both figures**, name the **$100 + HST** renewal amount, and replace the stale **$43,704**
increase-stream threshold with **$44,568 on both streams**.

This is the second time in this area that a correction ran opposite to the truth — C6 said "add
clinics" to a dental row that needs one removed, and the browser pass said "the fee may be gone"
about a fee that is on the page and in the PDF. **The rule both produce is the same one: a
correction must quote both sides.**

## A third item ruled with the disputes — H049's mutual exclusion

Not one of the two assigned disputes, but the same shape and it must not be smoothed over. The
pool's build instruction was **backwards**.

- **The pool said:** *"DO NOT merge with the City subsidy — a Waterdown caregiver should get both."*
- **Flamborough Connects' own live eligibility list says, verbatim:** *"**Not be receiving the City
  of Hamilton Snow Clearing Subsidy**"* (`https://flamboroughconnects.ca/our-services/snow-angels/`,
  **200 LOADED-OK** — the own-site leg the sweep never load-checked).

**A family cannot hold both.** Building on the pool's instruction would send a Waterdown family to
apply for two things that disqualify each other. The honest answer is a **choice**: $450 cash from
the City versus free volunteer labour from Flamborough Connects — and for a household that cannot
find or manage a contractor, the labour may be worth more than the money.

**Ship instruction:** quote the exclusion clause on **both** rows —
`prog_hamilton_snow_clearing_subsidy` and the new `prog_flamborough_snow_angels` — and write **one
`program_interactions` candidate row covering both directions**. It is a single exclusion that Snow
Angels publishes from its side; the City's row must carry it too, because the family reading the
City's page is the one who will not otherwise see it.

---

---

# §A. Municipal / CMSM — the City of Hamilton's own programme layer, its corrections, and the former-municipality bodies

**Verified live 2026-08-20.** Every URL below was loaded by me today with a desktop-Chrome UA;
the status recorded is today's status, not the sweep's. Where a fact moved, the move is stated.

Scope: 43 candidates — the City's own programme layer and its corrections, the former-municipality
community-support layer, three critic phrasing rulings, and the two assigned disputes.

**Sub-agents: 0 used.** Both slots were refused by the harness (`Concurrent subagent limit
reached` — the wave's other verifiers held all 20). Every item below is my own load.

---

# PART 0 — THE TWO DISPUTES (primary evidence; the orchestrator rules)

## DISPUTE 1 — the live Hamilton income tables

I was asked for two. **There are at least four, and they are not all LIM.** Every hamilton.ca page
in my batch that publishes an income test, loaded today:

| page | Date modified (own page) | what it publishes | 1-person figure |
|---|---|---|---|
| Special Supports Program | **August 12, 2026** | "Statistics Canada Low-Income Measurement (LIM)" table, 10 rows | **$31,317** |
| Snow Clearing Subsidy | **July 02, 2026** | LIM table, 10 rows — **identical to Special Supports** | **$31,317** |
| Housing Emergency Fund | **July 24, 2026** | LIM table, 10 rows — **identical to Special Supports**; prose calls it the "2022" LIM while the table heading directly below calls it the "2023" LIM | **$31,317** |
| HSR Fare Assist | **May 25, 2026** | "current Statistics Canada Low-Income Measurement (LIM)" table, 10 rows | **$30,255** |
| Home Management Program | **March 18, 2026** | a table labelled only **"Income (after taxes)"** — the words LIM / Low-Income Measure appear **nowhere on the page** | **$24,600** |
| Person with Disabilities Ontario Renovates | **August 13, 2025** | no table — a flat cap: "maximum total household gross annual income at or below $60,000" | n/a |
| Tax Assistance Programs | **June 11, 2026** | no LIM — CRA **line 15000 (Total Income)** test, one figure for all three residential programmes | **$44,568** |

### The three tables, verbatim

**(a) Special Supports Program** — `https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/special-supports-program` — **200 LOADED-OK**, page **Date modified August 12, 2026**. Preceded by: *"Have a total family income below the current Statistics Canada Low-Income Measurement (LIM) for your family size"*.

| Family Size | Income |
|---|---|
| 1 | $31,317 |
| 2 | $44,289 |
| 3 | $54,243 |
| 4 | $62,634 |
| 5 | $70,027 |
| 6 | $76,711 |
| 7 | $82,857 |
| 8 | $88,578 |
| 9 | $93,951 |
| 10 | $99,033 |

**(b) Snow Clearing Subsidy** — `https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/snow-clearing-subsidy` — **200 LOADED-OK**, page **Date modified July 02, 2026**. Preceded by: *"Have a total household income below the current Statistics Canada Low-Income Measurement for your family size"*. **The ten figures are identical to (a): $31,317 / $44,289 / $54,243 / $62,634 / $70,027 / $76,711 / $82,857 / $88,578 / $93,951 / $99,033.**

**(c) HSR Fare Assist** — `https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist` — **200 LOADED-OK**, page **Date modified May 25, 2026**. Preceded by: *"Hamilton residents who are recipients of Ontario Works, the Ontario Disability Support Program (ODSP) OR whose Total Household Net Income Amount is less than the amounts below, can apply for themselves and their family. See the chart below for the current Statistics Canada Low-Income Measurement (LIM)."*

| Family Size | After Tax Income |
|---|---|
| 1 person | $30,255 |
| 2 persons | $42,787 |
| 3 persons | $52,403 |
| 4 persons | $60,510 |
| 5 persons | $67,652 |
| 6 persons | **$74.109** ← the City's own typo: a period, not a comma. Reproduce or fix, but know it is theirs. |
| 7 persons | $80,047 |
| 8 persons | $85,574 |
| 9 persons | $90,765 |
| 10 persons | $95,675 |

**(d) Home Management Program** — `https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/home-management-program` — **200 LOADED-OK**, **Date modified March 18, 2026**. Column headers are literally "Family Size" / "Income (after taxes)". No LIM wording anywhere on the page.

| Family Size | Income (after taxes) |
|---|---|
| 1 | $24,600 |
| 2 | $30,625 |
| 3 | $37,650 |
| 4 | $45,712 |
| 5 | $51,846 |
| 6 | $58,473 |
| **7+** | $65,101 |

### What the evidence shows

1. **The pool framed this as "two live LIM tables". It is four LIM-labelled tables and two other
   income tests that are not LIM at all.** **Three pages agree exactly** — Special Supports
   (2026-08-12), Snow Clearing (2026-07-02) and the Housing Emergency Fund (2026-07-24) all publish
   $31,317 → $99,033. **Fare Assist alone is out of step**, and it is the oldest of the four
   (2026-05-25). Its figures are ~3.5% lower across the board — consistent with Fare Assist still
   publishing the prior year's LIM. This is 3-against-1, not 1-against-1: the majority table is the
   current one and Fare Assist is the laggard.
1b. **The City tells us why, on its own page.** The Housing Emergency Fund page says, verbatim,
   *"income threshold is based on the **2022** Statistics Canada Low Income Measure (LIM) as
   follows:"* and the table heading immediately beneath it reads *"**2023** Statistics Canada Low
   Income Measure (LIM)"* — two vintages, one table, one page, modified 2026-07-24. It cites
   *Statistics Canada Table 11-10-0232-01*. The City is publishing different LIM vintages on
   different pages and mislabelling at least one of them. That is the mechanism behind the
   discrepancy, and it is a reason never to treat any single Hamilton page's LIM as "the" LIM.
2. **Our carried row `prog_hamilton_special_supports` is wrong today.** Its notes read
   *"Income table (1-person ~$30,255 to 4-person ~$60,510) read from the site 2026-06-02"* — that is
   the **Fare Assist** table, stored against the **Special Supports** row. The Special Supports page
   published $31,317 / $62,634 on 2026-08-12 and publishes them today. This is a real correction,
   and it is the reverse of what the critic guessed: our Special Supports row was carrying Fare
   Assist's numbers, not the other way round.
3. **The pool's assertion inside H048 that Snow uses "the same LIM table as Special Supports and
   RAP" is half right.** Snow = Special Supports, verified byte-for-byte today. Home Management does
   **not** use it and never claimed to. I did not re-check RAP (out of batch).
4. **The working ship instruction holds and should be hardened.** Store each programme's table
   against its own page and its own Date modified. Do not synchronise. A single "Hamilton LIM"
   value would be wrong for three of the four programmes above no matter which value you picked.

**Refresh trigger:** the Fare Assist page is the stale one; re-read it whenever Special Supports
moves. Also re-read all three each **July** (both newer pages were touched in July/August 2026).

---

## DISPUTE 2 — the $200 property-tax application fee — **SETTLED: our row is RIGHT, the sweep's browser pass missed the accordion**

`https://www.hamilton.ca/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs`
— **200 LOADED-OK** with a desktop-Chrome UA, 1,023,741 bytes of raw Drupal HTML, **Date modified
June 11, 2026**. Every accordion body was present in the raw HTML.

**Our side** (`prog_hamilton_property_tax_deferral`, `last_verified_date` 2026-06-02):
> "Increase-only deferral carries no interest; full deferral carries interest (4.45% in 2026) plus a $200 application fee and an annual renewal fee."

**The City's side today**, verbatim, inside the "Full deferral of tax" → "Program details" accordion:
> "A non-refundable application fee of $200 (plus HST) must be paid at the time of application (annual renewal fee of $100 plus HST thereafter)."

**Corroborated in the linked form.** `https://www.hamilton.ca/sites/default/files/2026-03/propertytaxes-full-deferral-of-tax-application-2026.pdf` — **200 `application/pdf`, 615,555 bytes, 2 pages**, text extracted. The identical sentence appears in the form's IMPORTANT INFORMATION checklist.

**Verdict on the dispute: the fee is present, not absent, and not different in kind — but our row is
incomplete in two ways.** It omits "(plus HST)" on both figures and never names the renewal amount.
The renewal fee is **$100 plus HST**. See H246 below for the edit.

**What I searched, so the negative is honest:** the raw HTML (not innerText) for `200`, `fee`,
`renewal`, `HST`; the full extracted page text; and the extracted text of both deferral PDFs.

---

# PART 1 — THE CITY'S OWN PROGRAMME LAYER

**URL load table — every hamilton.ca page in this batch, loaded 2026-08-20 with
`curl -A '<desktop Chrome UA>'`, ~1 MB of raw Drupal HTML each, accordion bodies present.**

| page | status | own Date modified |
|---|---|---|
| `.../hsr/riding-hsr/hidden-disabilities-sunflower-hsr` | **200 LOADED-OK** | 2026-01-02 |
| `.../hsr/fares/hsr-fare-assist` | **200 LOADED-OK** | 2026-05-25 |
| `.../hsr/accessible-transit` | **200 LOADED-OK** | 2025-12-18 |
| `.../hsr/accessible-transit/darts` | **200 LOADED-OK** | 2026-02-19 |
| `.../hsr/accessible-transit/ats-eligibility-registration` | **200 LOADED-OK** | 2025-03-17 |
| `.../getting-around/parking/mto-accessible-parking-permit-exemptions-hamilton` | **200 LOADED-OK** | 2025-12-16 |
| `.../housing-supports/emergency-repair-program` | **200 LOADED-OK** | **2024-02-21** |
| `.../housing-supports/housing-emergency-fund` | **200 LOADED-OK** | 2026-07-24 |
| `.../housing-services/applicant-and-tenant-review` | **200 LOADED-OK** | 2026-02-03 |
| `.../housing-supports/canada-ontario-housing-benefit` | **200 LOADED-OK** | **2024-02-21** |
| `.../housing-supports/residential-care-facilities-subsidy-program` | **200 LOADED-OK** | 2026-08-06 |
| `.../housing-supports/ontario-renovates-programs` | **200 LOADED-OK** | 2025-08-13 |
| `.../support-programs/dental-denture-services` | **200 LOADED-OK** | 2026-07-02 |
| `.../public-health/dental-health/adult-seniors-dental-health` | **200 LOADED-OK** | **2026-07-21** |
| `.../public-health/dental-health/emergency-dental-services` | **200 LOADED-OK** | 2026-04-23 |
| `.../support-programs/funerals-burials-cremations` | **200 LOADED-OK** | 2022-06-25 |
| `.../support-programs/snow-clearing-subsidy` | **200 LOADED-OK** | 2026-07-02 |
| `.../support-programs/special-supports-program` | **200 LOADED-OK** | 2026-08-12 |
| `.../support-programs/home-management-program` | **200 LOADED-OK** | 2026-03-18 |
| `.../property-taxes/property-tax-billing/tax-assistance-programs` | **200 LOADED-OK** | 2026-06-11 |
| `.../recreation/programs/adapted-and-inclusive-programming` | **200 LOADED-OK** | 2026-08-06 |
| `.../child-care-licensees/child-care-fee-assistance` | **200 LOADED-OK** | 2025-04-01 |
| `.../public-health/mental-health/child-adolescent-services` | **200 LOADED-OK** | 2026-08-07 |
| `.../emergency-services/fire-department/fire-safety-education-public-events-and` | **200 LOADED-OK** | 2025-09-02 |
| `.../emergency-services/fire-department/fire-prevention/smoke-alarms-carbon-monoxide` | **200 LOADED-OK** | 2026-02-02 |
| `/city-council/news-notices/emergency-services/fire-department/fire-safety-...` | **404** — the pool's stored H093 URL. The City moved the whole fire tree to `/home-neighbourhood/emergency-services/`. |

**PDFs, all `200 application/pdf` today:** the two July-2026 dental/denture fee guides · the 2026 Snow Angels/Snow Removal application · the 2026 full-deferral form (615 KB, 2 pp, text extracted) · the 2026 deferral-of-tax-increase form · the 2025 low-income Special Supports application · the Nov-2024 social-housing review form · the Oct-2022 ERP application · `child-care-referral-form-dec2025.pdf`.

---

## H001. Hidden Disabilities Sunflower on HSR

**Verdict: BUILD-PROGRAM.** New `prog_hsr_sunflower` row.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton (HSR), running the international Hidden Disabilities Sunflower scheme. Corroborated off-site by the scheme itself (hdsunflower.com, named by the City). |
| URLs | `.../hsr/riding-hsr/hidden-disabilities-sunflower-hsr` **200 LOADED-OK** (mod. 2026-01-02) |
| catchment | > "get your Sunflower lanyard or wristband by visiting HSR Customer Service. Hamilton GO Centre, 36 Hunter Street East, Hamilton." |
| in-population | > "A non-visible disability can include, but is not limited to, autism, anxiety, chronic pain, hearing or vision loss, dementia, epilepsy, learning difficulties, and mental health conditions." · > "You do not need to explain your disability to wear the Sunflower." |
| contact | 905-528-4200 · HSR Customer Service, Hamilton GO Centre, 36 Hunter Street East |
| currency | page Date modified **January 02, 2026** |

### Field-ready facts
- **who / ages**: anyone with a non-visible disability; no age gate published, no proof of disability required.
- **cost**: free item. Explicit limit, verbatim: > "The Sunflower program is not a fare program and regular HSR fares still apply."
- **route**: no application. Walk in to HSR Customer Service at Hamilton GO Centre and ask.
- **what it does**: > "The Sunflower symbol lets HSR Operators and staff know you may need extra time, patience or help… HSR staff will understand what it means and be ready to ask, 'How can I help you?'"
- **interactions**: distinct from carried `prog_hsr_support_person` (a certified ID card giving a support person a free fare) and from `prog_hsr_fare_assist`. A family can hold all three.
- **caveat**: wearing it is voluntary and confers no entitlement — do not let the row imply it gets you anything priced.

---

## H008. MTO Accessible Parking Permit — Hamilton municipal payment and time-limit exemptions

**Verdict: BUILD-PROGRAM.** New row; distinct from carried `prog_hamilton_accessible_parking_permit` (a reserved space near a residence).

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton (Parking / Parking Enforcement); exemptions layered on the provincial MTO permit. |
| URLs | `.../parking/mto-accessible-parking-permit-exemptions-hamilton` **200 LOADED-OK** (mod. 2025-12-16) |
| catchment | > "exempt from payment in City of Hamilton operated municipal car parks" |
| in-population | > "Only vehicles displaying a valid MTO Accessible Parking Permit are authorized to park in designated accessible parking spaces." Every exemption is conditioned on holding that permit. |
| contact | Parking Enforcement **905-540-6000** |
| currency | page Date modified **December 16, 2025** |

### Field-ready facts — all four verbatim today
- Municipal car parks: > "exempt from payment in City of Hamilton operated municipal car parks for up to the posted time limit or a maximum of 8 hours, whichever is less. **This exemption does not apply to Municipal Car Park 37 (Summers Lane Parking Garage), located at 80 Main Street West.**"
- On-street paid parking: > "exempt from payment at on street parking meters and payment machines up to a maximum of three hours."
- On-street time-limit permit (1/2/3 hour): > "exempt from the posted time limit up to a maximum of 12-hours."
- The limit that gets people ticketed: > "Regardless of Accessible Permit status, all vehicles are subject to posted and unposted parking prohibitions in the City of Hamilton including at on-street parking meters where a rush hour restriction is in effect."
- **route**: none. No municipal application — the exemption follows the provincial permit. `gateway_program_id` = `prog_accessible_parking_permit`.
- **fine**: > "The starting fine amount for parking in an Accessible Parking Space without a valid permit or obstructing an access isle is $350." (City's own typo "isle".)
- **caveat**: Car Park 37 is the single named exception and is downtown next to the arena/theatre district — exactly where a family would use it.

---

## H002. HSR Fare Assist — permanent and 50% from 2026-01-01

**Verdict: CORRECTION-EDIT `prog_hsr_fare_assist` (+ DEPTH-EDIT).** The carried row's substance is already right; the edits are the LIM table, a missing renewal contact, and four operational traps.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton (HSR), applications processed by the Special Supports Program. |
| URLs | `.../hsr/fares/hsr-fare-assist` **200 LOADED-OK** (mod. **2026-05-25**) |
| catchment | > "Hamilton residents with household incomes below the Low-Income Measure qualify" |
| in-population | Income-tested, no disability gate — that is the point. Named income sources include > "the Ontario Disability Support Program (ODSP), the Canada Pension Plan disability benefit (CPP Disability)… or the payments from Workplace Safety and Insurance Board (WSIB)." Disability relevance is explicit: > "The discount applies to both conventional and accessible transit. This means it also applies to trips taken on DARTS vehicles." |
| contact | HSR 905-528-4200 · Special Supports 905-546-2590 · **renewals: HSR 905-546-2424 ext. 1823** |
| currency | page Date modified **May 25, 2026** |

### What is confirmed unchanged
50% (up from the 30% pilot), permanent from 2026-01-01, single-ride PRESTO only, one-year approval, spouse and children 13–17 included, 12-and-under free with PRESTO, fare capping after 11 paid trips Mon 12:01 AM – Sun 11:59 PM, ~88,000 estimated to benefit.

### The edits
- **The LIM table our row does NOT carry** — see Dispute 1. The Fare Assist page's own table is the $30,255 one; store it against this row and this date, not the Special Supports one.
- **Renewal contact is new**: > "For questions about renewals, please contact HSR at 905-546-2424 ext. 1823". Our row has neither.
- **Live take-up figure**: > "more than 14,000 residents have been approved for Fare Assist".
- **Four traps a generic answer gets wrong, all verbatim:**
  1. > "If you leave Hamilton using your Fare Assist discount you will be charged full Adult fare by the other transit agency. They do not honour the HSR discount."
  2. > "If you allow another transit agency to change your fare type for discounts with them, your HSR discount will stop working when you return to Hamilton and refunds on fares paid here will not be offered." Fix requires an in-person visit to 36 Hunter St E.
  3. > "You can now have a universal fare (such as Adult or Senior) and a specific agency discount (like HSR Fare Assist) on the same PRESTO card."
  4. > "Each approved family member must have their own PRESTO card to use the discount."
- **Senior break-even, published**: > "If you are taking less than 40 trips per month, the Fare Assist rate will be the cheaper option."
- **Support-person interaction, verbatim**: > "The Support Person card allows your support person to board with no charge, but the original passenger still needs to pay a fare." — links this row to `prog_hsr_support_person`.
- **caveat**: `renewal_interval_years` 1 is right, but the clock runs from **approval date**, not a calendar year, and the row should say so.

---

## H252. The two dead transit programmes — the phrasing ruling

**Verdict: CORRECTION-EDIT (phrasing ruling for the build).**
**Moved from `NEEDS-VERIFICATION`** — settled, and **the ruling as briefed is only half true.**

**The City uses BOTH words, on the same page, on the same day.** `.../hsr/fares/hsr-fare-assist`, **200 LOADED-OK**, mod. 2026-05-25, read today:

- Body prose — > "The Fare Assist program will be permanent effective January 1, 2026, and two other programs will be **suspended**: the Affordable Transit Pass for Ontario Works recipients and the Temporary Transit Fare Special Program for persons who use a personal mobility device (PMD), such as a wheelchair, scooter, walker, and CNIB cardholders."
- FAQ heading — > "Why is HSR **suspending** the Affordable Transit Pass and Temporary Transit Fare Special Program?"
- **But the FAQ answer body** — > "At the same time, the Affordable Transit Pass and Temporary Transit Fare Special programs **will end**."

**The build instruction.** Use the sentence that is both the City's own and the most complete — the body prose above, with the word *suspended* and the 2026-01-01 date. That sentence names the two programmes precisely and names who they served (OW recipients; PMD users and CNIB cardholders), which "ended" alone does not. Do **not** write "the City calls it suspended, not ended" as a fact about the City — the City says both. Write it as: *the City's own wording is "suspended", effective January 1, 2026, though its FAQ also says "will end"; either way there is no live successor other than Fare Assist.*

**The second half of K8 — the Fare Assist route conflict — is settled in finder 01/browser's favour.** The live page today publishes **one** application route: the Special Supports portal at `specialsupportsbenefits.hamilton.ca` → attach ID → OW/ODSP give a Member ID, everyone else a Notice of Assessment → approval arrives as a **voucher code by email**, redeemed on prestocard.ca or the PRESTO app. The paper fallback is a mailed/emailed PDF (`Fare Assist PDF Application`, or call 905-546-2590 to be sent one). **Finder 05's "online or in person through Ontario Works or the HSR Customer Service Office" is NOT on the page today.** Do not ship it.

---

## H011. ATS/DARTS — the points-based Late Cancellation and No-Show policy

**Verdict: DEPTH-EDIT `prog_hamilton_ats_darts`.** Add the live policy as operational depth on the row we already carry.
**Moved from `SHIP` (as a hedged council-memo fact)** — twice over. (a) **No hedge is needed: the policy is in force and published on hamilton.ca today**, in plain language, with a policy number. The pool's instruction to phrase it as "approved-in-2025-with-enforcement-targeted-from-Q3-2025" would understate a live rule a family is being suspended under. (b) It is **depth on an existing row, not a new row** — `prog_hamilton_ats_darts` is exactly where it belongs.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton, Accessible Transportation Services; service delivered by DARTS. Policy **PW-TR-ATS-Y-002-001**. |
| URLs | `.../hsr/accessible-transit/darts` **200 LOADED-OK** (mod. **2026-02-19**) — carries the whole plain-language policy in an accordion · `.../hsr/accessible-transit` **200 LOADED-OK** (mod. 2025-12-18) · `.../ats-eligibility-registration` **200 LOADED-OK** (mod. 2025-03-17) · escribe `DocumentId=457898` (memo PW25049, 3 pp) **200 application/pdf** · `DocumentId=457897` (12-slide deck) **200 application/pdf** — **both extracted in full**, which the sweep did not do for 457897 |
| catchment | City of Hamilton ATS registrants. |
| in-population | inherits ATS functional eligibility (already in the carried row). Memo purpose, verbatim: > "to address patterns of misuse through escalating consequences up to and including suspension of service." |
| contact | DARTS 905-529-1717 (bookings/cancellations) · ATS 905-529-1212 · Manager of ATS, 71 Main Street West, Hamilton L8P 4Y5, fax 905-679-7305 |
| currency | live City page mod **2026-02-19**; memo PW25049 dated **2025-07-08**; deck presented to ACPD Meeting **25-007**, 2025-07-08 |

### The live policy, verbatim from hamilton.ca today
Definitions:
> "A late cancellation occurs when a customer cancels later than 4:30 pm the day before the trip was booked."
> "A no show occurs when a customer is not present at their pickup location during the pickup window (15 minutes before and 15 minutes after your scheduled pickup time)."
> "A cancellation at door occurs when a trip is cancelled by the customer after the vehicle has already arrived at the pickup location."

Points: **No Show 2 · Cancellation at Door 2 · Late Cancellation 1.**
> "If you accumulate a total of seven (7) points **in a calendar month**, you will be in violation of the policy"

Escalation, counted over a rolling twelve months: 1st violation → education letter · 2nd → warning letter · 3rd → **3-day suspension** · 4th → **10-day suspension** · 5th or more → **30-day suspension**.

Excused, verbatim: > "Any no shows, cancellations at door, or late cancellations due to circumstances beyond the reasonable control of the customer may not be counted… Examples of such circumstances include unplanned medical emergencies or illness, or breakdown of a personal mobility device." Plus > "the arrival of DARTS more than 15 minutes past the scheduled pickup time, the failure of DARTS to provide a scheduled trip, or cancellation of service due to weather conditions or other service disruption."

### The two answer-changing facts, now firmly sourced
1. **Cancelling on time, however often, is no longer penalised.** Deck slide 4: > "There is no longer any penalty for so-called excessive cancellations (i.e., 25% of trips cancelled, including those cancelled on time)." Under the 2005 policy that WAS a violation (slide 3, max "25% (with a minimum of 10 occurrences)"). Any advice built on the old rule is now wrong in a way that harms the family — it told them not to cancel.
2. **There is a second warning before any suspension.** 2005 gave one warning then suspended; 2025 gives an education letter *and* a warning letter first.

### Facts only in the council deck, worth carrying
- **Appeal route**: after the 1st and 2nd letters, appeal within **14 days by phone** to the ATS Supervisor. After the 3rd and subsequent (suspension) letters, appeal **in writing within 14 days of the letter date**; the panel is reached only when Supervisor and customer disagree.
- **Medical-trip carve-out, any level**: > "For any level of suspension, customers may appeal to the Accessible Transportation Services Supervisor to have medical trips excluded. All suspension letters explain this option."
- **The appeal panel changed composition.** 2005: ATS staff, **DARTS (contractor) staff**, ACPD. 2025: ATS staff, **City of Hamilton Talent and Diversity staff**, ACPD. The contractor no longer sits on the panel judging its own service.
- **Alternative letter formats on request** are now guaranteed in every letter (2025 letter contents, item 6).
- ⚠ **One inconsistency, unresolved and not to be smoothed over:** the deck (slide 6) says *"First violation in a **calendar month** period – education letter"*; the live page says *"After the first violation in a **twelve (12) month** period"*. **The live page governs** — it is what a family is told.

### Bonus depth found in the same accordion (not in the pool, not in our row)
- **"Do Not Leave Unattended" designation**, verbatim: > "If there is a safety risk to the passenger being left alone at their destination, ATS may register the passenger as 'Do Not Leave Unattended'. The passenger may travel independently on DARTS; however, **a caregiver MUST be at every destination to receive the passenger**." That is a direct obligation on our user.
- **Support person vs companion**: one support person travels **free** with medical certification registered in advance with ATS; a **companion pays the fare** and needs no certification. A passenger registered as *always* requiring a support person **may not travel alone**.
- **Mobility-device limits**: up to 30 in (76 cm) wide × 48 in (122 cm) long, max **800 lb (363 kg)**. Wheelchairs need a lap belt **and** footrests; scooters need a lap belt; exceptions require medical documentation.
- **Drivers assist "up or down one step only"** and do not go beyond the accessible entrance.
- **Lapse rule**: > "You may have to reapply if your information is not up to date or you have not used DARTS within a 12 month period."
- **Subscription trips are auto-cancelled** on statutory holidays, Easter Monday and the August Civic Holiday — **except dialysis trips**.
- Cancel as early as **14 days** in advance; DARTS Web at dartstransit.com for self-serve booking/cancelling.

---

## H018. Emergency Repair Program (ERP)

**Verdict: BUILD-PROGRAM.** New `prog_hamilton_erp` row.
**Currency claim corrected (not the verdict).** The pool's dated evidence was "sitemap lastmod 2026-08-19; live in the current nav". The page carries its own **Date modified: February 21, 2024**, and its application PDF is an October-2022 form. Test 6 passes on the page's own date, but the row must not imply 2026 currency, and the frozen-figures caveat applies.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton — Housing Services Division. |
| URLs | `.../housing-supports/emergency-repair-program` **200 LOADED-OK** (mod. **2024-02-21**) · application PDF `.../2023-01/supportedhousing-emergency-repair-program-application-october-2022.pdf` **200 application/pdf, 394 KB** |
| catchment | > "You must own a home in Hamilton that is their sole and principal residence" |
| in-population | > "The Emergency Repair Program (ERP) is open to Ontario Works (OW) and Ontario Disability Support Program (ODSP) homeowners…" and > "You must be current recipients of Ontario Works (OW) or Ontario Disability Support Program (ODSP)" — a hard ODSP/OW gate, not a general income test |
| contact | Housing Loans Officer **905-546-2424 ext. 2758** · Housing Services Division, 350 King Street East, Suite 110, Hamilton ON L8N 3Y3, ATTENTION: Loans Officer |
| currency | page Date modified **February 21, 2024** |

### Field-ready facts
- **amount**: > "provided in the form of a grant up to the amount of $5,000" — a grant, not a loan.
- **property cap**: MPAC assessment **at or below $330,000**.
- **THE ACCESSIBILITY SPLIT — the single most answer-changing fact.** Eligible repairs include > "accessibility (repairs to existing accessibility modifications only)". Ineligible repairs include > "accessibility modifications". **ERP will fix a broken ramp or lift; it will not build a new one.** For new modifications the answer is `prog_hamilton_ontario_renovates_pwd` — same Loans Officer, same phone extension, **different property ceiling** ($330,000 MPAC here vs ~$300,000 on Ontario Renovates) and a different instrument ($5,000 grant vs a $25,000 ten-year forgivable loan).
- **hard conditions our row must carry**: home insurance confirmed **and exhausted** as a remedy first; mortgage, property taxes and utilities up to date; property registered in the applicant's name.
- **route, in order**: two written detailed quotes from **licensed and unrelated** contractors → submit the ERP application + supporting documents to Housing Services → if eligible, meet the program administrator and receive a promissory/eligibility letter, a liability waiver and a Letter of Work Satisfaction Sign-off → contact the contractor → on completion, **return the signed Letter of Satisfaction and a detailed invoice within three business days to be paid**.
- **caveats**: > "Funding for the program is limited and applications will be reviewed on a 'first come, first serve basis' until funding is exhausted." · > "Incomplete applications will not be considered" · > "work done before program approval is given" is ineligible · > "the portion of costs exceeding $5000" is ineligible — a hard cap the family pays over · all work by a **City-licensed** contractor.

---

## H028. Social Housing Review Panel

**Verdict: BUILD-PROGRAM.** New row — an appeal route with a hard clock.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton — Housing Services Division, Social Housing Review Panel. |
| URLs | `.../housing-services/applicant-and-tenant-review` **200 LOADED-OK** (mod. **2026-02-03**) · `.../2024-12/supportedhousing-request-for-social-housing-review-form-nov-2024.pdf` **200 application/pdf, 70 KB** |
| catchment | City of Hamilton social housing applicants and tenants (the City is the Service Manager). |
| in-population | reviewable grounds include, verbatim, > "Eligibility for special needs housing." and size/type of RGI unit or building mandate. Accessibility provision, verbatim: > "For more information, alternative format form or if you require accessible services for the review please call 905-546-2424 ext. 6719" |
| contact | **905-546-2424 ext. 6719** · fax 905-546-3271 · Housing Services Division, 350 King Street East Suite 110, Hamilton ON L8N 3Y3 |
| currency | page Date modified **February 03, 2026** |

### Field-ready facts
- **cost**: free.
- **THE PRECONDITION**: > "The Social Housing Review Panel requires that both parties have made attempts to resolve the matter before a review is required. Tenants must complete an internal review with their housing provider before requesting a review from the Social Housing Review Panel." Go straight to the Panel and you are turned away.
- **THE CLOCK**: > "Submit your completed, signed Social Housing Review Panel Information Sheet and supporting documents by fax, mail or in person **within 10 business days** of receipt of the Notice of Decision / Internal Review you want reviewed."
- **timing**: review scheduled within **10 business days** of the request; written result within **five business days** of the review.
- **THE END OF THE ROAD**: > "Decisions of the Social Housing Review Panel are final. There is no further opportunity to appeal final decisions."
- **interactions**: this is the appeal layer above carried `prog_hamilton_access_to_housing`; link them.
- **caveat**: two 10-business-day windows are easy to conflate — the applicant's deadline is the first one.

---

## H029. Canada-Ontario Housing Benefit — Hamilton local administration

**Verdict: BUILD-PROGRAM** (`prog_hamilton_cohb`).
**Moved from `SHIP` as "local-administration facts attached to the COHB row"** — **there is no Hamilton COHB row to attach them to.** As of **2026-08-20**, `data/programs.csv` contains `prog_toronto_cohb` and no Hamilton equivalent (grep for `cohb` returns one row, line 70, Toronto). The build must create a row, not edit one.

### Six tests
| test | result |
|---|---|
| entity | Province of Ontario (Ministry of Finance) administers; the City of Hamilton controls who is referred. |
| URLs | `.../housing-supports/canada-ontario-housing-benefit` **200 LOADED-OK** (mod. **2024-02-21** — stale-dated, flagged) |
| catchment | City of Hamilton; applicants must be on or eligible for the Access to Housing centralized waiting list. |
| in-population | No disability stream. The ODSP interaction is the reason to carry it, verbatim: > "All payments under the COHB program are exempt as income for the purposes of social assistance and will not affect benefits from Ontario Works or Ontario Disability Support Program." |
| contact | Province's Information Centre **1-888-544-5101** (TTY 1-800-263-7776) |
| currency | page Date modified **February 21, 2024** |

### Field-ready facts — three things that make a generic COHB answer wrong in Hamilton
1. **The door is closed.** > "In Hamilton, the application process is not open to the public. Persons experiencing chronic homelessness, victims of abuse and households whose housing allowances are ending have been identified as a priority group to receive this benefit." Telling a Hamilton family to "apply for COHB" is telling them to do something that does not exist.
2. **The trade-off.** > "To receive the COHB, applicants must agree to be removed from the Centralized Waiting List for social housing." Saying yes to COHB means leaving the RGI list — a decision, not a form.
3. **The one-strike renewal.** > "Annual renewal applications are issued from the Province each May and must be returned by September 1st." · > "Clients who do not return their annual renewal by the deadline will no longer be eligible… **Reinstatement into the program is not permitted**."

- **URGENT AS OF TODAY**: the 2026 renewal deadline is **2026-09-01 — twelve days away**, and missing it is irreversible. Set the refresh trigger at **2026-09-01**, and every May/September thereafter.
- **caveat**: `is_gateway` false but the row must record the Access-to-Housing dependency and the mutual exclusivity with RGI and other housing benefits.

---

# PART 2 — THE DENTAL & DENTURE CLUSTER (H041 · H042 · H043 · H045 · H248)

All five sit on two City pages, both **200 LOADED-OK** today:
`.../support-programs/dental-denture-services` (mod. **2026-07-02**) and
`.../public-health/dental-health/adult-seniors-dental-health` (mod. **2026-07-21**), plus
`.../public-health/dental-health/emergency-dental-services` (mod. **2026-04-23**).
Both July-2026 fee-guide PDFs are **200 `application/pdf`**.

**Read them together or the build will get this wrong.** Hamilton runs *two separate dental systems*
for the same population — the **Special Supports** benefit (an approval-based payer, 905-546-2590)
and the **Public Health dental clinics** (a direct service, 905-546-2424 ext. 3789) — and each
page routes to the other for what it does not cover.

## H041. Discretionary Adult Emergency Dental Treatment Plan

**Verdict: BUILD-PROGRAM.** New row.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton, Special Supports Program. > "City of Hamilton sets the Schedule for the Discretionary Adult Emergency Dental Treatment Plan Services and Fees for this program." |
| URLs | dental-denture-services **200 LOADED-OK** (mod. 2026-07-02) · `.../2026-07/supportprograms-Discretionary-Adult-Emergency-Treatment-Dental-Services-and-Fee-Guide-July2026-accessible.pdf` **200 application/pdf, 401 KB** |
| catchment | City of Hamilton social-assistance recipients and low-income residents. |
| in-population | > "Mandatory and discretionary dental services are available to those receiving Ontario Works, Ontario Disability Support Program (ODSP), Assistance for Children with Severe Disabilities (ACSD)." |
| contact | **905-546-2590** · fax 905-546-2476 · Special Supports Program, 1550 Upper James Street Unit 14A, Hamilton ON L9B 2L6 |
| currency | page mod **2026-07-02**; fee guide titled **"effective July 1, 2026"** |

### Field-ready facts
- **ages**: the fee guide's own title is *"Ontario Works Adult; Ontario Disability Support Program Dependent Adult and Low Income (**18 to 64 years**)"* — squarely in-population; 65+ routes to the Ontario Seniors Dental Care Program (905-546-2424 ext. 3789).
- **cost**: free to client at the City-set schedule.
- **limits, verbatim**: > "Dentist can treat the maximum 4 symptomatic teeth per emergency or treatment visit (any combination of fillings, root canals on the anterior front teeth (1.3-2.3, 3.3-4.3) and/or extractions)." · > "4 emergency or treatment visits per 12-month calendar period Jan-Dec."
- **covered**: examinations, x-rays, silver and white fillings, restorations, **root canals on front teeth only**, extractions and surgery, **nitrous oxide with limits**.
- **NOT covered**: cleaning and scaling · root canals on back teeth · crowns and bridges · primary (baby) teeth · **orthodontics of any kind** · night guards · **sedation**.
- **NEW, and the sweep missed it — the pre-authorisation regime changed**: > "Pre-authorizations are no longer being accepted, EXCEPT in cases where full mouth clearance is required prior to the patient obtaining dentures… **a copy of the pre-approval form is now required with each claim submitted for payment**." · > "Pre-approvals will be honoured for 6 months from the date of approval."
- **interaction, verbatim**: > "If you require cleaning and scaling treatment, contact the Public Health Dental Clinic Program at 905-546-2424 ext. 3789 or email [dentalclinic@hamilton.ca]" — links directly to carried `prog_hamilton_adult_dental_clinic`.
- **caveat**: nitrous oxide is covered *with limits* while sedation is not — do not collapse these into one line.

## H042. Discretionary Denture Program

**Verdict: BUILD-PROGRAM.** New row, separate from H041 — separate fee schedule, separate route.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton, Special Supports Program. |
| URLs | dental-denture-services **200 LOADED-OK** (mod. 2026-07-02) · `.../2026-07/supportprograms_DentureFeeGuide-July2026-accessible.pdf` **200 application/pdf, 270 KB** |
| catchment | City of Hamilton. |
| in-population | fee guide title, verbatim: *"Ontario Works Adult; Ontario Disability Support Program and Low Income Denture Program Schedule of Services and Fees"* |
| contact | 905-546-2590 · fax 905-546-2476 · 1550 Upper James St Unit 14A |
| currency | fee guide **"Effective: July 1, 2026"**; page mod 2026-07-02 |

### Field-ready facts
- **route (this is the difference)**: > "At the participant's request the dental/denturist office can send the **predetermination** to the Special Supports Program either by fax or mail. When the predetermination is approved, the Special Supports Program will **mail the applicant an approval letter to take to the denturist/dentist**." The family does not apply — the denturist does, and the letter comes to the family.
- **THE COORDINATION RULE, verbatim**: > "Ontario Works is the second payor if the client has Canadian Dental Care Plan (CDCP) coverage. The Explanation of Benefits from Sun Life (CDCP) must be submitted with the Dental Claim form." A family with CDCP must claim there first and bring the Sun Life EOB.
- **interaction**: full-mouth clearance before dentures is the one surviving pre-authorisation under H041 — the two programmes chain.

## H043. The three dental routes, and the ODSP dependent-adult trap

**Verdict: DEPTH-EDIT `prog_hamilton_adult_dental_clinic`** — and the same routing block belongs on the new H041 and H042 rows.

**This is the highest-value fact in the whole dental cluster and it is verbatim on the page today:**
> "For ODSP Dependent Adults 18 year of age and older: ODSP dependent adults are **not covered under the 'ODSP dental card'**. ODSP dependent adults are to call Special Supports at 905-546-2590."

An adult child with a disability living at home on a parent's ODSP — precisely our population — is told by every generic source that they are covered by the ODSP dental card. **They are not.** The correct route is a different phone number.

The three (four, counting children twice) live routes, verbatim:
| who | route |
|---|---|
| ODSP **adult or spouse** 18+ | > "Call the ODSP office at 905-521-7280" — then present the health card at the dentist |
| ODSP **dependent adult** 18+ | > "ODSP dependent adults are to phone Special Supports at 905-546-2590" — participant chooses any dentist, presents the **Special Supports Dental – Approval letter** |
| Children **17 and under** on ODSP / ACSD / OW | automatically enrolled in **Healthy Smiles Ontario**; card mailed. Questions: Hamilton Public Health **905-546-2424 ext. 4725**; ServiceOntario INFO 1-844-296-6306, TTY 1-800-387-5559 |
| OW **adult** 18+ | present the monthly **"Ontario Works Dental Benefit Eligibility Card"** for the month of treatment; replacement via OW **905-546-4800, press #3** (can be faxed to your dentist) |

- ⚠ The page prints a TTY number as **"TTY Toronto only: 461-327-4282"** — almost certainly the City's typo for 416-327-4282. Do not reproduce the broken number.
- **caveat for the builder**: the OW dental card is **monthly** and arrives with the OW cheque/deposit statement — an expired card is the commonest reason a family is turned away at the desk.

## H045. Emergency Dental Services (walk-in, same-day)

**Verdict: DEPTH-EDIT `prog_hamilton_adult_dental_clinic`.** Add the walk-in emergency route to the row we already carry, rather than building a new row.
**Moved from `NEEDS-VERIFICATION`.** The pool held it at NEEDS-VERIFICATION for NO-ELIGIBILITY-PROSE. **That has not changed today** — the four criteria are still residency, low income, no insurance, no dental-program coverage, with no disability hook. Under the disability-relevance inclusion rule an income-only programme does not ship as its own row. But it is the *same body, same two clinics, same phone number* as `prog_hamilton_adult_dental_clinic`, which we already carry with its disability rationale in `diagnosis_gate_notes`. Folding it in is honest, adds the operational answer, and invents no eligibility.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton, Public Health Services Dental Health Program. |
| URLs | `.../dental-health/emergency-dental-services` **200 LOADED-OK** (mod. **2026-04-23**) |
| catchment | > "low-income residents of the city of Hamilton with no other form of dental insurance or dental program coverage" |
| in-population | ⚠ **NONE.** No disability prose. Carried only as depth on an existing row. |
| contact | 905-546-2424 ext. 3789 |
| currency | page Date modified **April 23, 2026** |

### Field-ready facts
- **route, verbatim**: > "Appointments are offered as walk-in same day Emergency Dental Service visits." · > "Please arrive at 8:30 am" · > "Visit times will be given to people with the most severe dental emergencies" · > "You may not be given a visit time that day if our visit times are filled."
- **the day-of-week split** — this is the operational detail: **Mountain Dental Clinic (Unit 106A-891 Upper James) Mondays and Tuesdays ONLY** · **Downtown Dental Clinic (3rd Floor Jackson Square, 110 King Street West) Wednesdays, Thursdays and Fridays ONLY**.
- **why it matters**: Special Supports dental requires an application and approval first. This is the answer to "my son is in pain today".
- ⚠ **stale notice still live**: the page carries > "Bus Out of service July 31. Visit our Downtown Dental Clinic" against the Seniors Bus at Dominic Agostino Riverdale Community Centre (150 Violet Drive, last Wednesday monthly). July 31 is three weeks past and the notice has not been cleared. Do not carry the bus as a live route.
- Locations are > "fragrance / scent free environments" — a real accessibility fact for chemical sensitivity.

## H248. K4 — the dental clinic-count correction

**Verdict: CORRECTION-EDIT `prog_hamilton_adult_dental_clinic`.**
**Moved from `SHIP` in its REASON, not its direction.** The critic said the East End clinic is a phantom the City's page no longer lists and that the true edit "REMOVES a clinic site". **The direction is right and the reason is wrong, and the difference matters: East End is not gone — it is 65+ only.**

**Our side** (`prog_hamilton_adult_dental_clinic`, `last_verified_date` 2026-06-23, `age_min` 18 / `age_max` 64):
> notes: "3 clinics (Downtown / Mountain / East End)."

**The City's side today** (`.../dental-health/adult-seniors-dental-health`, **200 LOADED-OK**, mod. **2026-07-21** — note this is *fresher* than the 2026-04-23 the critic recorded on 2026-08-19, so the page moved between the critic's read and mine):

- **"Adult Programs & Clinics"**, verbatim: > "Mountain Dental Clinic: Unit 106 A- 891 Upper James Street, Hamilton" and > "Downtown Dental Clinic: 3rd Floor Jackson Square- 110 King Street West, Hamilton". **Two sites.**
- **"Seniors Programs & Clinics"**, verbatim: > "Mountain Dental Clinic… Downtown Dental Clinic… **East End Dental Clinic: 247 Centennial Parkway North, Unit 8, Hamilton, Ontario**". **Three sites.**

**The edit**: our row is an under-65 adult row, so it must say **two clinics — Mountain and Downtown**. It must **not** say the East End clinic is closed; it is open, at 247 Centennial Parkway North Unit 8, for the 65+ OSDCP stream. A builder told "remove the phantom" could delete a live address from the corpus.

**Two further edits on the same read:**
- **A coordination rule our row does not carry**, verbatim: > "For low-income adults who **do not receive coverage through Special Supports** and who do not have dental insurance, the Public Health Services Dental Clinics provide free dental services…" — Special Supports coverage *excludes* you from the clinic. That is the other half of the H041/H043 interaction.
- **New contact detail**: application by **fax 905-546-2649**, or mail/drop-off to *Robert Thomson Building, Dental Clinic – 110 King Street West, 3rd Floor, Hamilton ON L8P 3S6*. Our row has neither.
- CDCP is now named on the page: > "available for those with an annual income under $90,000."

**This remains a live instance of the uwhh failure shape** — the third-party directories our row cites (Red Book / HNHB healthline, read 2026-06-23) still carry a three-clinic adult list that the responsible body's own page contradicts.

---

# PART 3 — SPECIAL SUPPORTS, HOUSING, SNOW, RECREATION, CHILD CARE, MENTAL HEALTH

## H247. K3 — the Special Supports LIM figure

**Verdict: CORRECTION-EDIT `prog_hamilton_special_supports`.**
**Moved from `NEEDS-VERIFICATION` — settled.** See Dispute 1 for the full evidence.

**Our side** (`prog_hamilton_special_supports`, `last_verified_date` 2026-06-02, `confidence` medium):
> notes: "Income table (1-person ~$30,255 to 4-person ~$60,510) read from the site 2026-06-02 — re-verify."

**The City's side today** (Special Supports page, **200 LOADED-OK**, mod. **2026-08-12**):
> 1 person **$31,317** · 4 persons **$62,634** (full table in Dispute 1).

The row is carrying **the Fare Assist table under the Special Supports name**. Replace it with the Special Supports page's own table and stamp it with that page's date.

**The critic's headline is correctly refuted**: the carried row already has all three doors ("on a low income — or you are on Ontario Works or ODSP"), `age_min` 18, and the exclusions (care facilities, sponsored immigrants, self-employed). Confirmed verbatim on the page today, plus one exclusion our row omits: > "Those who have refugee status and covered under other programs".

**Also confirmed today and worth adding**: the ban that costs families money — > "Special Supports Program does not fund equipment, devices or services that have already been ordered or purchased. **Do not order or purchase equipment prior to receiving funding approval.**" And the low-income document list: ID for every household member · last year's CRA Notice of Assessment or Proof of Income Statement for every adult · **a letter of assessment from a healthcare professional**.

## H075. MedicAlert Connect Protect — the chain

**Verdict: DEPTH-EDIT `prog_hamilton_special_supports`** (carry the funded-item list, with the MedicAlert bracelet named) **+ a program interaction row**. The Hamilton Police page is corroborating context, not its own row.
**Moved from `NEEDS-VERIFICATION`** — the chain is **real and verified on both sides today**, but it is **narrower than the dossier headline**, and the cost half still cannot be evidenced.

### Side A — the City funds the bracelet. VERIFIED.
Special Supports page, **200 LOADED-OK**, mod. **2026-08-12**. The string `Medicalert` occurs **exactly once** in the raw HTML, under **Ontario Works Clients → Medical Devices**:
> "TENS Machine and Supplieso Medicalert bracelet" *(the run-together "Supplieso" is the City's own broken list markup; the item is "Medicalert bracelet")*

### Side B — the Police activate it. VERIFIED.
`https://hamiltonpolice.on.ca/how-to/file-missing-person-report` — **200 LOADED-OK** (body read; `last-modified` header 2026-08-20, i.e. dynamically stamped). Section headed **"Medic Alert Connect Protect"**, verbatim:
> "This partnership provides Hamilton police officers with direct access to personal and caregiver information relating to some of Hamilton's most vulnerable citizens through their MedicAlert ID bracelets. This benefits citizens who are prone to wandering away from their environment **regardless of age – children and adults living with autism, seniors affected by dementia, and others living with cognitive disorders**."
> "In an emergency, MedicAlert Connect Protect gives police officers direct 24-hour access to a registered MedicAlert member's photo, identity and medical information through their MedicAlert ID."

Neither page mentions the other. The chain is real.

### ⚠ THE CORRECTION TO THE DOSSIER HEADLINE — the funding door is OW-ONLY
The dossier reads as "Special Supports funds a MedicAlert bracelet". Precisely: **the bracelet appears only in the Ontario Works Clients list.** It is **not** in the ODSP Clients list and **not** in the Low Income Residents list on the same page. So:
- A Hamilton family **on Ontario Works** with a child who wanders: the City can fund the bracelet, and the bracelet is what gives police 24-hour access. **The chain closes.**
- A family **on ODSP** — far more likely for our population — or low-income-but-not-OW: **the bracelet is not on their menu.** They pay MedicAlert themselves.

Writing this without the OW gate would send most of our users to ask for something they cannot get.

### The cost half — still not evidenced, and I say so plainly
- `https://www.medicalert.ca/connect-protect` — **200 LOADED-OK**. It is a **first-responder-facing** page: it explains the SHID Hotline Portal and RapidSOS UNITE, invites services to partner (firstresponders@medicalert.ca), and publishes **no consumer price and no consumer sign-up route**. It also volunteers that > "Any first responder can access MedicAlert's subscribers health information by calling MedicAlert's 24/7 Emergency Hotline, even if they are not a Connect Protect partner" — so partnership speeds access rather than creating it.
- `https://www.medicalert.ca/subscription-plans/connect-protect` — **200 LOADED-OK**, but the price is rendered client-side: the server HTML contains a bare `$` with no figure. `medicalert.ca/pricing`, `/plans`, `/protection-plans`, `/how-it-works` all **404**.
- The medicalert.ca marketing shell served to a plain fetch still carries **Black Friday 2024 and September 2025** promo copy — the static HTML is not a currency artifact.
- **Conclusion: MedicAlert publishes no server-rendered subscription price.** Per the brief, low confidence does not ship. The row must say the bracelet requires a **paid MedicAlert subscription whose current price is not published in a form we can quote**, and that Ontario Works clients in Hamilton may be able to have it funded.
- ⚠ The police page's link text reads **"Media Alert Connect Protect"** (their typo) and points to `medicalert.ca/connect-protect`.

### Interaction to record
`prog_hamilton_special_supports` (OW stream) → funds a MedicAlert bracelet → activates Hamilton Police **MedicAlert Connect Protect** → 24-hour police access to the wearer's photo, identity, medical information **and caregiver contacts** for a person prone to wandering, at any age. Also on the same police page: **Senior Support Officers** at Central (905-540-5351), East End (905-546-2945) and Mountain (905-546-8917) stations, and the Missing Persons Act, 2018 (in force July 2019).

## H245. K1 — the Housing Emergency Fund

**Verdict: CORRECTION-EDIT `prog_hamilton_housing_emergency_fund`.**
Confirms K1's severity inversion **and finds a fourth door nobody in the pool had.**

**The critic is right that the three-door split is already carried.** Our row's notes say verbatim: *"Intake: low-income & ODSP → Hamilton Housing Help Centre (119 Main St E, 905-526-8100); OW → OW office; Indigenous applicants → Hamilton Regional Indian Centre."* C3's "we carry it nowhere" is refuted by the row.

### Correction 1 — the maxima. Our row is WRONG.
**Our side**: > "Maximum is set by household size over a rolling 24-month period (table on the application sheet — **not a stable public figure**)."
**The City's side today** (`.../housing-supports/housing-emergency-fund`, **200 LOADED-OK**, mod. **2026-07-24**) — the table is published on the public page:

| Benefit Unit/Household Size | Maximum Payment |
|---|---|
| Single | **$3,000** |
| Couple | **$4,000** |
| Family (3 people) | **$5,000** |
| Family (4 people) | **$6,000** |
| Family (5+ people) | **$7,000** |

> "approved applicants are eligible for a maximum amount of support in a 24-month period as outlined in the table."

### Correction 2 — THERE ARE FOUR DOORS, NOT THREE. This is new to the pool and to our row.
Verbatim from the page today:
- **OW recipients** → Housing Services Division office, 350 King St. E, Unit 110 · **or** Ontario Works offices, 250 Main St. E **or** 1550 Upper James, Unit 14A
- **Indigenous community members** → Hamilton Regional Indian Centre, 34 Ottawa St. N, 905-548-9593
- **Low-income and ODSP recipients (living in community)** → Hamilton Housing Help Centre, 119 Main St. E, 905-526-8100
- **⚠ ODSP recipients (staying in an emergency shelter)** → **Housing Services Division office, 350 King St. E, Unit 110**

The fourth door is the one that matters most to us: an **ODSP recipient in a shelter** sent to the Housing Help Centre is sent to the wrong place. Our row's blanket "low-income & ODSP → HHHC" is now wrong for shelter-resident ODSP recipients.

### Correction 3 — a payment rule our row's mechanics contradict in spirit
> "The Housing Emergency Fund **cannot reimburse funds to participants, friends, family or landlords**. The funds can only be issued direct to the third party where they are owing."
A family who already paid the arrears to stop an eviction **cannot be repaid.** That is a "call before you pay" fact.

### Other depth confirmed today
- HEF > "has replaced the Housing Stability Benefit and Rent Ready programs" — a supersession fact worth carrying so the old names route correctly.
- Streams differ: > "ODSP and OW recipients can receive help with last month's rent, rent arrears, utility arrears." · > "People with low income can receive help with **utility and rent arrears**" — low-income non-recipients get **no last month's rent**.
- 95% test confirmed: > "Accommodation costs do not exceed 95% of your household income."
- Application is a **downloadable PDF** you must save locally first (the page warns the in-browser viewer breaks it); questions to hef@hamilton.ca.
- Funded by the Provincial Homelessness Prevention Program and the City.
- Its LIM table is the current $31,317 one — see Dispute 1.

**Severity framing, upheld**: this is two new organisation rows (H023, H024) plus depth and three corrections on a carried row — **not** a mis-routing discovery. But the *fourth door* is a genuine mis-routing correction that neither the critic nor the sweep found.

## H246. K2 — property tax deferral

**Verdict: CORRECTION-EDIT + DEPTH-EDIT `prog_hamilton_property_tax_deferral`.**
**Moved from `NEEDS-VERIFICATION` — settled by Dispute 2.** The $200 fee is real and on the page today; the browser pass missed the accordion. The critic is also right that C2's headline does not apply: our row already says there are two streams.

### The corrections (both sides quoted)
| our row today | the City today (page mod 2026-06-11) |
|---|---|
| "a $200 application fee and an annual renewal fee" | > "A non-refundable application fee of **$200 (plus HST)** must be paid at the time of application (**annual renewal fee of $100 plus HST** thereafter)." |
| "Income thresholds (~**$43,704** increase / ~$44,568 full) read from the site accordion 2026-06-02" | **Both** streams now use **$44,568** — CRA 2025 Notice of Assessment, **line 15000 (Total Income)**, adjusted for pension income splitting (form T1032). The $43,704 figure is no longer on the page. |

### Depth to add (all verbatim today, none in our row)
- **Deadlines, and they differ**: increase-only — > "up until and including the last business day of **February of the following year**"; full deferral — > "up until and including the last day of **September of the current year**." A family that misses September can still get the increase-only stream.
- **Cap**: accumulated deferrals (including interest, on the full stream) > "cannot exceed **40% of the assessed value** of the property."
- **Prior-year taxes must be paid in full at the time of application**, exclusive of prior deferrals.
- > "Persons with **Power of Attorney** can sign the form on behalf of the owner(s)." (published on the increase stream)
- > "The City of Hamilton will **no longer be accepting emailed applications**… for the security and protection of your banking information." Mail or in person at City Hall / a Municipal Service Centre only.
- One-property rule: > "Owner or spouse cannot apply for a deferral for more than one property in any year."
- Partial deferrals are permitted on the full stream; other charges added to the tax roll are not deferred.
- Confirmed unchanged: 4.45% 2026 interest rate; the ODSP / GIS-disability / CPP-disability qualifier alongside the 65+ route; special lien shown on tax certificates.
- **URLs**: `.../tax-assistance-programs` **200 LOADED-OK** (mod. 2026-06-11) · full-deferral form `.../2026-03/propertytaxes-full-deferral-of-tax-application-2026.pdf` **200 application/pdf** (our current `apply_url` — still good) · increase form `.../2026-06/taxes-deferral-of-tax-increase-application-2026.pdf` **200 application/pdf** (not in our row; the increase stream has no `apply_url` today).

### ⚠ Incidental find on the same page — flagged, not dispositioned (out of batch)
The page carries a **Compassionate Appeal** route: > "Compassionate appeals are for people who wish to receive a tax reduction due to **extreme sickness** or poverty", heard by the **Assessment Review Board**, deadline the last business day of February following the year under appeal, hearings usually in April, **attendance required**, supported by an **Attending Physician's Statement** (PDF, **200 application/pdf**) plus a Financial Statement. An ARB-heard property-tax reduction gated on extreme sickness is plausibly in-population and we carry nothing like it. Recommend the orchestrator open a candidate.

---

## H047. Funerals, Burials and Cremations assistance

**Verdict: BUILD-PROGRAM.** New row. Rates gap stands and must be stated, not smoothed.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton, Special Supports Program. |
| URLs | `.../support-programs/funerals-burials-cremations` **200 LOADED-OK** (mod. **2022-06-25** — the oldest page in the batch) |
| catchment | > "on behalf of deceased Hamilton residents" who > "do not have sufficient funds in their estate to fully cover the cost of a basic funeral, burial and/or cremation" |
| in-population | > "Applications are not required for deceased persons who were in receipt of Ontario Works (OW) or Ontario Disability Support Program (ODSP) benefits at their time of death, however, eligibility must be reviewed." |
| contact | Special Supports **905-546-2590**, Mon–Fri 08:30–16:30 |
| currency | page Date modified **June 25, 2022**. Old but dated; the phone matches the current Special Supports line published on three other 2026-dated pages. Standing frozen-rate fact applies. |

### Field-ready facts
- **THE TWO TRAPS, verbatim, and they are the reason to carry the row**:
  1. > "City of Hamilton, Special Supports must **authorize services before a contract is signed** by next of kin, any relative or bona fide friend with a funeral home or cemetery. **Special Supports will not reimburse the cost of a funeral, burial or cremation after a contract is signed.**"
  2. > "Special Supports will not accept an application to **pre-approve** arrangements for a person which is not deceased." — the obvious workaround is closed.
  Together: there is exactly one window, and it opens at death and closes at signature. Verbatim: > "Contact can be made with the Special Supports Program immediately following a death."
- **who can apply**: next of kin, any relative, or a bona fide friend who has assumed responsibility. Where there is no family or friend: > "arrangements can be made by a professional associated with the person (e.g. nursing home administrator, representative of a hospital, etc.)."
- **unclaimed bodies**: > "The Regional Supervising Coroner will issue a written order to the Special Supports, under the **Anatomy Act**, to proceed with funeral arrangements."
- **packages**: > "two funeral packages according to rates approved" — Full Service (one visitation and service plus cremation and burial) and Immediate Disposition (no visitation/service).
- **NOT covered**: prayer cards · pallbearers · obituary notices · flowers · organist · clergy · headstones · urns where interment is not required · transfer of cremated remains out of province or country.
- ⚠ **KNOWN GAP: the package RATES are not published anywhere on the page.** I searched the raw HTML and the extracted text for `$` and for `rate`. The row must say the amount is a City-approved schedule not published online, and point to 905-546-2590. Rates should be sought from a council report on a later pass — do not estimate.

## H048. Snow Clearing Subsidy

**Verdict: DEPTH-EDIT `prog_hamilton_snow_clearing_subsidy`.**
**Moved from `SHIP` as a "correction"** — on a live read there is **nothing in our row to correct**. Our row says "Amount set by the City" and "Re-verify the seasonal application window and current subsidy amount"; the City says $450 in two instalments, Nov 1 – Mar 31. That is filling blanks, not fixing errors. Finder 05 called it a confirmation and finder 05 was right. Label it DEPTH-EDIT so the build does not go looking for a contradiction.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton (Ontario Works / Financial Stability Supports), Special Supports. |
| URLs | `.../support-programs/snow-clearing-subsidy` **200 LOADED-OK** (mod. **2026-07-02**) · `.../2026-02/Snow-Angels-Application-Snow-Removal-Subsidy-Fillable-2026.pdf` **200 application/pdf, 378 KB** (our current `apply_url` — still good) |
| catchment | Hamilton homeowners; the purpose is by-law compliance — > "assists Hamilton seniors and disabled residents with financial support to help them meet the requirements of the City of Hamilton Sidewalk Snow Clearing By-law." |
| in-population | > "Be 65 years of age or older and/or have a **physical disability**" |
| contact | Special Supports 905-546-2590 · 1550 Upper James Unit 14A · fax 905-546-2476 |
| currency | page Date modified **July 02, 2026** |

### Field-ready facts
- **the amount, now published**: > "Eligible residents will receive **two installments of $225 for a total of $450**." First $225 on approval by direct deposit or cheque. > "Second installment: Requires completed City of Hamilton **Snow Removal Expense log** to confirm the first installment was used for snow removal."
- **THE TWO SCOPE-NARROWING CLAUSES a generic answer gets wrong**, both verbatim:
  1. > "Be 65 years of age or older and/or have a **physical** disability" — a developmental or psychiatric disability alone is not obviously covered. Same wording pattern as the Fire Department's Alarmed & Ready programme (H093). Do not write "a disability".
  2. > "Be unable to remove your own snow and have **no other adult living in the home who is physically able to remove snow**" — this excludes most two-adult households, including a disabled adult living with an able-bodied caregiver. That is our modal user, and the answer is *no*.
- **proof if under 65**: a CPP Disability benefit statement, a CRA Disability Tax Credit, or ODSP receipt.
- **income test**: the current LIM table ($31,317 → $99,033) — see Dispute 1.
- **scope of the work**: sidewalk, safe walking access to the front door, and through the snow-plough windrow. > "This subsidy is not to be used for whole driveway snow clearing."
- **INTAKE WINDOW**: > "accepted each snow season from **November 1 to March 31**, or until program capacity is reached." **Closed today.** Phrase true in both windows and set a **2026-11-01** refresh trigger.
- Independently confirmed at $450 by Citizen Committee Report **CCR SAC 26-001**, Seniors Advisory Committee to Emergency & Community Services Committee, 2026-05-07 (the sweep's leg; I did not re-load it — the live page is sufficient).
- ⚠ the City's own figure of "approximately 155,850 people aged 15 and over identify as living with disabilities" is **not** on this page; it is council-sourced. Attribute it to CCR SAC 26-001, not to hamilton.ca.

## H055. Adapted Swim Lessons / the inclusion-support waitlist

**Verdict: DEPTH-EDIT `prog_hamilton_adapted_inclusive_rec`.**
**Moved from `SHIP`** in its seasonal framing — **the pool's operational fact has inverted since the sweep.**

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton (Recreation), Inclusion team. |
| URLs | `.../recreation/programs/adapted-and-inclusive-programming` **200 LOADED-OK** (mod. **2026-08-06**; page content references events dated later — see currency) |
| catchment | City of Hamilton recreation programmes. |
| in-population | > "small-group learning environment for children living with disabilities or diverse needs who benefit from additional supports and adapted teaching strategies" |
| contact | inclusion@hamilton.ca; registration at hamilton.ca/registration |
| currency | dated events published on the page: **Fall 2026 Support Program Newsletter sent Wednesday August 12, 2026**; **Support Staff Request Waitlist opens Monday, August 17, 2026** |

### The inversion
The pool (sweeping 2026-08-19) wrote: *"the 1:1 swim route is suspended over the summer — a real operational fact that makes an August answer right or wrong."* Reading the same page **today**: the page still says > "Swimmers who require continuous 1:1 assistance will benefit from lessons offered through the City's 1:1 Support Program **which will be offered again in the Fall** while resources are being used to support Camp Kidaca operations" — **and the Fall cycle has already started**: the newsletter went out 2026-08-12 and the Fall waitlist **opened 2026-08-17**. So the correct answer today is "get on the Fall waitlist now", the opposite of "it is suspended". Phrase true in both windows and set the refresh trigger at each seasonal waitlist opening (Fall/Winter/Spring/Summer).

Likewise the headline is now trailing: the page still says > "**NEW Adapted Swim Lessons Summer 2026**" in late August. Summer is over. Carry adapted swim as a recurring seasonal stream, not as a summer-2026 novelty.

### Field-ready facts
- **the eligibility filter working in our favour**, verbatim — designed for swimmers who > "Can participate safely in a small group setting; Are able to follow basic instructions with support; Benefit from visual supports, quieter environments & modified instruction." Read the 1:1 sentence above as the **exclusion**: a child needing continuous 1:1 is told this is not their programme and where to go instead.
- **ratio**: > "a 1:3 instructor-to-swimmer ratio, and an Inclusion Facilitator Support Staff present to support all participants alongside the swim instructor."
- ⚠ > "Once registered for the class, staff may determine that another program would better support a swimmer's success." — the City can move your child out after you register.
- **THE GATE NOBODY WOULD GUESS**, verbatim: > "You will only receive this paperwork and information **if you are added to the participant or agency email database.**" You cannot join the waitlist you have not been told about. The actionable step is *email inclusion@hamilton.ca to get on the database* — that is a proactivity answer, not a registration answer.
- **route in order**: get on the email database → receive the seasonal newsletter → join the **Support Staff Request Waitlist** (a different waitlist per session) → submit the **Support Program Registration Form** and an **Individual Accommodation Plan** by the newsletter's deadlines → Inclusion team confirms support → > "will require you to **put a credit on your account** for payment of programs" → Inclusion team processes the registration.
- **known dates on the page**: Camp Kidaca inclusion newsletters sent Thursday Jan 8, 2026; Camp waitlist opened Monday January 12 at 8 a.m. — > "Spots are limited and confirmed via order of the waitlist." Links to carried `prog_hamilton_camp_kidaca_support`.

## H060. Child Care Services Referral — the special-needs route into subsidized child care

**Verdict: BUILD-PROGRAM.** New row. `data/programs.csv` as of **2026-08-20** carries no Hamilton child-care subsidy or referral row (only the provincial `prog_special_needs_resourcing`).

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton, Child Care Subsidy Program (the CMSM for child care). |
| URLs | `.../build-invest-grow/operating-business/child-care-licensees/child-care-fee-assistance` **200 LOADED-OK** (mod. **2025-04-01**) · `.../2026-01/child-care-referral-form-dec2025.pdf` **200 application/pdf** |
| catchment | City of Hamilton child care service system. |
| in-population | > "A child care services referral is required if: If child care is required due to the **special needs of a child** or If the parent/guardian is **unable to care for the child due to illness or disability** or There is a high-risk family situation." — a disability hook on **both** sides, child and caregiver |
| contact | **905-546-2424 ext. 7133** (referral packages) · 905-546-4870 / childcaresubsidy@hamilton.ca · Child Care Subsidy Program, Lister Block, 28 James St N, 6th Floor, Hamilton ON L8R 2K1 |
| currency | page Date modified **April 01, 2025**; referral form dated Dec 2025 in a 2026-01 upload directory |

### Field-ready facts
- **what it does**: it substitutes a professional's referral for the normal work-or-school requirement, and it is the **gate**: > "Referrals must be submitted for review by the **therapeutic coordinators** to determine eligibility prior to an application for child care fee subsidy being completed."
- **THE FAMILY CANNOT SELF-REFER.** > "The referral must be completed by one of these approved professionals:" Family Physician · Pediatrician · Specialist · Public Health · Shelters · Resource Teachers · Support Facilitator · Children's Aid Society workers · Speech and Language Pathologist.
- ⚠ **route correction**: the page today does **not** link the referral PDF. Its published route is: > "To request a child care referral package Call 905-546-2424 ext. 7133 or email [childcaresubsidy@hamilton.ca] with the **name and fax number of the referring agent**." The PDF at `.../2026-01/child-care-referral-form-dec2025.pdf` does still resolve **200 application/pdf** — store it, but make the phone/email the primary route.
- **ages**: from birth until the child is eligible for full-day kindergarten.
- **cost**: the referral is free; CWELCC has cut participating providers' rates 52.75% below March 2022 and subsidised families' fees a further 50% since 2022-12-31.
- **NEW, and directly ours** — a caregiver-illness bridge the sweep did not have: > "In the event a parent/guardian needs to take a **medical leave** from their work or school, eligibility for child care fee subsidy can be extended for **up to three months**. A doctor's note must be provided…" and > "In the event the medical leave is anticipated to extend past the three month period the parent/guardian may consider having a **child care services referral** submitted for review." That is the escalation path for a caregiver whose own illness outlasts three months.
- **NEW — the attendance rule that ends a subsidy**: > "When a child is sick or absent for five or more days in a month operators are to make a comment on the Record of Attendance… **Child care fee subsidy may be terminated or the number of approved days per week reduced if a child fails to attend on a regular basis.**" For a medically fragile child this is a live risk, and the "break in service" provision (> "permits the parents/guardians to keep their eligibility… while not actively receiving it") is the protection.
- **the discovery trap, confirmed**: this family-facing route lives under `/build-invest-grow/operating-business/child-care-licensees/` — the *for businesses* tree — and is **not** on the family-facing "Financial Support for Child Care" page. Any benefits-shaped or family-shaped crawl misses it.

## H069. Child and Adolescent Services

**Verdict: BUILD-PROGRAM.** New row. A free, no-referral, no-health-card municipal walk-in children's mental health clinic that we do not carry at all.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton — Public Health Services. |
| URLs | `.../public-health/mental-health/child-adolescent-services` **200 LOADED-OK** (mod. **2026-08-07** — the sweep captured no date; this is a first-party dated artifact 13 days old) |
| catchment | City of Hamilton; two sites, 100 Main St. East Suite 220 and the Eva Rothwell Centre, 460 Wentworth St. N. |
| in-population | > "Child and Adolescent Services is a community-based children's mental health clinic. It is part of Public Health Services in the City of Hamilton. We provide mental health counselling and treatment for children and youth, under 18, and their families. Our services are confidential and free." |
| contact | **905-546-2424 ext. 3678** · 100 Main St. East, Suite 220 (2nd floor, use Commercial Entrance) · Mon–Fri 08:30–16:30 |
| currency | page Date modified **August 07, 2026** |

### Field-ready facts
- **THREE DOORS, and only the first is self-serve:**
  1. **Walk-in single-session therapy** — > "single session therapy with a qualified therapist, typically lasting 90 minutes. This service is free, confidential with no referral and no health card needed." Hours at 100 Main St E Suite 220: **Mon 9–12 · Tue 13–19 · Wed 9–19 · Thu 13–16**. > "The last walk-in accepted 90 mins before closing time." > "Walk-in sessions are available on a first-come, first-serve basis. There are a limited number of sessions every day." Second site: **Eva Rothwell Centre, 460 Wentworth St. N**. Call ext. 3678 for current availability and other community sites.
  2. **Ongoing counselling is NOT self-referral** — > "To request ongoing counselling and therapy services, you will need a **referral from Lynwood Charlton Centre (LCC)**." This gives carried `loc_lynwood_charlton` its actual function: it is the intake body behind the City's walk-in clinic. Add that to the loc row.
  3. **Virtual** — One Stop Talk / Parlons maintenant, for children and youth under 18 anywhere in Ontario, **Mon–Fri 12:00–20:00**, > "Immediate access to free therapy; no prior booking or appointment required."
- **ages**: under 18.
- **presenting issues named** and worth carrying for retrieval: social/emotional/behavioural difficulties, self-harm, suicidal thoughts, anxiety, depression, grief, gender and sexuality, trauma, fire setting, school difficulties. Team includes Occupational Therapy and Psychological Services.
- **live on the page**: > "NEW: Mental health workshops are now available. Call 905-546-2424 ext. 3678."
- **caveat**: a daily cap means "walk in" can still mean "come back tomorrow" — the page says so and the row should too.

## H089. Hamilton social services offices and by-programme routing

**Verdict: DEPTH-EDIT (contact fields across the Hamilton rows).** Not a row of its own — infrastructure.

Every address and number below was re-read today from a page I loaded myself; the parenthesis names the source page and its Date modified.

| body | address | phone |
|---|---|---|
| Ontario Works — Main | 250 Main St. E, Hamilton (HEF page, 2026-07-24) | OW program line 905-546-4800 (dental card replacement: press #3) |
| Ontario Works — Mountain **/ Special Supports Program** | 1550 Upper James Street, Unit 14A, Hamilton ON L9B 2L6; office hours 08:30–16:30 (Special Supports page, 2026-08-12) | **905-546-2590**, fax 905-546-2476 |
| Housing Services Division / Access to Housing | 350 King Street East, Suite 110 (First Place), Hamilton ON L8N 3Y3 (ERP 2024-02-21, Social Housing Review 2026-02-03, HEF 2026-07-24) | Housing Loans Officer ext. 2758 · Social Housing Review ext. 6719, fax 905-546-3271 |
| Child Care Subsidy Program | Lister Block, 28 James St. N, 6th Floor, Hamilton ON L8R 2K1 (child-care page, 2025-04-01) | 905-546-4870 · referrals ext. 7133 |
| Public Health Dental Clinic (application intake) | **Robert Thomson Building, 110 King Street West, 3rd Floor, Hamilton ON L8P 3S6** (adult dental page, 2026-07-21) | ext. 3789 · **fax 905-546-2649** |
| Accessible Transportation Services | 71 Main Street West, Hamilton ON L8P 4Y5 (DARTS page, 2026-02-19) | ATS 905-529-1212 · DARTS 905-529-1717 · **fax 905-679-7305** |
| Taxation Section | 71 Main Street West, 1st Floor, PO Box 2040 STN LCD 1, Hamilton ON L8N 0A3 (tax page, 2026-06-11) | 905-546-2489 · fax 905-546-2449 |
| Fire Prevention | 55 King William St (Red Book 41450) | 905-546-2424 ext. 1380 · fire.prevention@hamilton.ca |

Also live: Home Management ext. 4804 · Child & Adolescent Services ext. 3678 · Healthy Smiles / Public Health ext. 4725 · ODSP Hamilton office 905-521-7280 · RCF complaints 905-546-2026 · Parking Enforcement 905-540-6000 · HSR 905-528-4200 · HSR Fare Assist renewals 905-546-2424 ext. 1823.

⚠ **Two mailing addresses for the same Taxation Section appear on one page** — `L8N 0A3` for deferrals and rebates, `L8P 4Y5` for compassionate appeals and s.357/358. Both are the City's; do not normalise them to one.

---

## H037. Residential Care Facility modernization

**Verdict: DEPTH-EDIT `prog_hamilton_rcf_subsidy`** (today's operating facts) **+ a future-effective note**. Nothing about the row is wrong today; a great deal is missing.

### Six tests
| test | result |
|---|---|
| entity | City of Hamilton — Housing Services, Residential Care Facilities Subsidy Program. |
| URLs | `.../housing-supports/residential-care-facilities-subsidy-program` **200 LOADED-OK** (mod. **2026-08-06**) · escribe `DocumentId=477310` (HSC25022(a), **8 pp**) **200 application/pdf** · `DocumentId=503340` (HSC25022(b), **12 pp**) **200 application/pdf** — both extracted in full · `DocumentId=477311` and `503341` (appendices) **200 application/pdf** |
| catchment | City of Hamilton. |
| in-population | staff report, verbatim: > "Current residents include people with mental health and addiction challenges, **developmental disabilities, acquired brain injuries**, histories of homelessness and senior adults." Live page: > "Eligibility for admission to a Residential Care Facility (RCF) is based on **functional assessments, not specific diagnoses**." |
| contact | rcfsubsidy@hamilton.ca · facility complaints 905-546-2026 |
| currency | live page mod **2026-08-06**; HSC25022(a) to General Issues Committee **2025-12-03**; HSC25022(b) to GIC **2026-07-29** |

### TODAY — what the row must say is true now
- Per diem, verbatim from HSC25022(a): > "The City of Hamilton pays the contracted Owner/Operator of the facility on a **per diem basis of $65 a day**". Our row hedges this ("a figure around $65/day is commonly cited; confirm the current rate") — it can now be stated.
- Resident contribution, verbatim: > "they are able to keep a **personal use allowance of $150 per month** (to help with items not covered by their stay), and their remaining income is paid to the Owner/Operator, with the City providing the balance of the cost through the subsidy program."
- Funding: > "The Provincial Homelessness Prevention Program funds **100%** of the Residential Care Facility Subsidy Program. The funding allocation to support Residential Care Facilities is **$8.7M**."
- Scale: > "the City of Hamilton has contractual agreements with **45 Residential Care Facilities, with a total of 803 contracted beds**" (staff report) — while the **live City page** says > "There are **over 70** Residential Care Facilities in the City of Hamilton and **over 40** Residential Care Facilities are part of the subsidy program." **These are not in conflict and the pool's "45 vs 44" framing compared the wrong things**: 70+ is every RCF in the city, 40-something is the subsidised subset. Carry both, labelled.
- **Admission criteria our row does not have**, verbatim: > "Be 18 years or older" · > "**Be able to maintain personal mobility at the time of admission**" · > "Require help with activities such as meals, medication, or personal care (as assessed by a healthcare professional)". The mobility clause is a hard exclusion for a wheelchair user who cannot self-transfer — a builder must not soften it.
- **Route, in order** (live page): find an RCF in the Subsidy Program and ask about vacancies → tour the home and discuss suitability with the Operator → have a **Schedule 20 assessment** completed by a healthcare professional and return it to the Operator → once approved and admitted, **the Operator** refers to the RCF Subsidy Program → City case workers hold an intake appointment on income and assets. **The family finds the home first; the subsidy comes after admission.**
- Schedule 20 forms published: Assessment, Release of Information, Transfer Sheet, Report of Assault/Injury/Death. The last one is worth naming — it is the safeguarding channel.
- The live page's facility directory is **by ward with an Accessibility column**.

### FUTURE — phrased true in both windows
- The model's real name is **"Housing with Related Supports"** (the pool wrote "Housing with Supports"). HSC25022(a) recommendation (a): > "That the **Housing with Related Supports Funding Care Model**, a tiered service funding model with staffing and supports aligned to resident needs, BE APPROVED **in principle**".
- Nothing has changed yet, and the City says so: recommendation (c) > "That staff BE DIRECTED to **continue the current Residential Care Facility Subsidy Program until Council approves its replacement**".
- HSC25022(b) (2026-07-29): > "the official launch for early onboarded operators targeted for **April 2028**", and three tiers — > "Tier 1 - low-acuity tenants · Tier 2 - moderate-acuity tenants · Tier 3 - high-acuity tenants". Participation is **operator-optional**: > "subsidized Residential Care Facilities **that choose to participate**".
- Intake is planned to move into Hamilton's Coordinated Access system.
- ⚠ **ATTRIBUTION CORRECTION.** The figures "$149 a month" and "as much as $581", the "173 fewer subsidized spots" / "301 fewer residents" KPMG scenarios, and the redistribution risk are **NOT in either City report** — I searched both extracted texts for `581`, `149`, `173` and `301` and found none. They are **the Hamilton Spectator's** (article of 2026-08-08, updated 2026-08-09). The City's own published allowance figure is **$150**. Attribute the $581 to the newspaper or drop it; do not print it as a City figure.
- What the City *does* say about the money, verbatim: > "The recommendation to adopt a tiered funding model does not include any budget impacts, therefore **working within the existing budget**." That is the same envelope constraint the Spectator draws its risk from — the City states the constraint, the newspaper states the consequence.
- **Refresh triggers: 2027-10 and 2028-04**, plus any further HSC25022 report to GIC.

## H084. ACPD renamed — Advisory → Accessibility Committee for Persons with Disabilities

**Verdict: REJECT — not a Layer 1 row.** Carry it as a **method note in the onboarding runbook**, not in `data/`.
**Moved from `SHIP`.** The fact is true and I verified it; it is simply not a benefit, a provider, or an intake body a family uses. Shipping it as a row would put a council-committee rename in a corpus of things people can apply for. Its value is to the *sweep method*: querying the dead name returns a silent empty result.

### What I verified today
- `https://pub-hamilton.escribemeetings.com/` — **200 LOADED-OK**, 405 KB. **Both names are in the City's own committee dropdown**, verbatim from the raw HTML:
  - `<option value="227*e8848d17-2f1b-4299-a54e-2cdc8e473244">Accessibility Committee for Persons with Disabilities</option>`
  - `<option value="22*e8848d17-2f1b-4299-a54e-2cdc8e473244">Advisory Committee for Persons with Disabilities</option>`
  Two meeting-type ids (**227** and **22**) against the **same** organisation GUID — the City's own data model shows one body under two names.
- **A dated first-party artifact for the new name**, better than meeting counts: memo **PW25049**, dated **July 8, 2025**, addressed > "To: Chair and Members of **Accessibility** Committee for Persons with Disabilities"; and the accompanying deck headed > "**Accessibility** Committee for Persons With Disabilities Meeting **25-007**".
- ⚠ **I could not reproduce the sweep's per-year meeting counts by fetch.** `?Year=YYYY&Expanded=<id>` returns the same server-rendered page; the calendar expansion is JS-driven. I did not fight it, and did not need to — the dropdown plus two dated 2025 documents settle the rename.
- The acronym **ACPD is unchanged**, which is exactly why the rename is invisible.

**Method note for the runbook**: when sweeping Hamilton council material, query meeting type **227** ("Accessibility"). Type **22** ("Advisory") is the pre-2024 name and returns an empty result rather than an error.

---

# PART 4 — HAMILTON PUBLIC LIBRARY (H092 · H237 · H238)

**All six HPL URLs loaded today, all 200 LOADED-OK with real bodies:**
`hpl.ca/access` · `hpl.ca/articles/cela-centre-equitable-library-access` · `hpl.ca/articles/accessibility-tools` · `hpl.ca/articles/accessible-collections` · `hpl.ca/articles/aoda-accessibility-ontarians-disabilities` (the one the sweep left in-sitemap-not-fetched) · `hpl.ca/Home-Library-Service` (the own-site leg the sweep never load-checked).

**Currency, first-party and dated**: HPL's site chrome carries live service alerts, the newest **"Published: Thursday, August 13, 2026 - 10:00am"**, including **branch-level accessibility outages** — e.g. > "Kenilworth Branch Accessible Washroom Out of Order… Published: Thursday, July 30, 2026". The accessibility layer is actively maintained.

**Negative disk claim, timestamped**: as of **2026-08-20**, "Hamilton Public Library" and "HPL" return **0 rows** in `data/local_resources.csv` and **0 HPL rows** in `data/programs.csv` (the three `hpl` hits in programs.csv are `redbook.hpl.ca` citations inside other rows' notes).

### ROW SHAPE — my recommendation, because three candidates sit at one body
Build **one** `loc_hamilton_public_library` resource row (the body, its accessibility commitment, its contact points, its 23 branches) and **two** program rows beneath it — `prog_hpl_home_library_service` (H092) and `prog_hpl_cela` (H237). Fold **H238** (Accessibility Tools, Accessible Collections, AODA) into the `loc_` row as its service description. Do **not** make three overlapping program rows: Tools/Collections/AODA are the library's standing accessibility features, not things you apply for, and a "program" row for them would answer the wrong question.

## H092. HPL Home Library Service

**Verdict: BUILD-PROGRAM `prog_hpl_home_library_service`** (+ CORRECTION to the pool's contact).

### Six tests
| test | result |
|---|---|
| entity | Hamilton Public Library (a City board). Corroborated off-site by Red Book **node 10091**, **200 LOADED-OK**, **Last Full Update June 29, 2026**. |
| URLs | `hpl.ca/Home-Library-Service` **200 LOADED-OK** (own-site leg, obtained today) · `redbook.hpl.ca/node/10091` **200 LOADED-OK** |
| catchment | > "The Home Library Service provides library materials to **Hamilton residents** unable to get to any of our 23 branches or Bookmobile sites." |
| in-population | HPL's **own** page, verbatim: > "Homebound or institutionalized for three months or more because of age, illness, frailty, **or caregiver responsibilities**." |
| contact | **905-546-3200 x 3222** · HLS@hpl.ca · chat at hpl.ca |
| currency | HPL service alerts dated to **2026-08-13**; Red Book LFU 2026-06-29 |

**The load-bearing clause holds on the own-site leg.** The pool's strongest claim — that "or caregiver responsibilities" makes the **caregiver independently eligible** — is on HPL's own page today, not just in the directory. A person housebound *because they are caring for someone* qualifies in their own right. That is genuinely rare and directly ours.

**⚠ CORRECTION — the phone extension.** Pool (from Red Book): **905-546-3200 ext 1001**. HPL's own page today: **905-546-3200 x 3222**. Own-site leg wins; ship 3222.

### Field-ready facts
- **cost**: free — no late fines, postage-paid returns.
- **route**: apply online, or > "ask a caregiver to pick up a form in-Branch"; the Red Book adds > "Online application form may be submitted by a family member, friend, or caregiver on behalf of an individual."
- **NEW, not in the pool** — the wait: > "it may take **4-6 weeks** from the time of application to the first delivery."
- **NEW** — > "Canada Post offers a **Delivery Accommodation Program** to help you post packages to the library due to physical limitations. For more information about this program, please call Canada Post at **1-844-454-3009**." A second, federal accommodation nested inside a municipal service.
- Returns: postage-paid envelope, or family/friends can return items at any branch; > "return them at your convenience."

## H237. HPL — CELA (Centre for Equitable Library Access)

**Verdict: BUILD-PROGRAM `prog_hpl_cela`.**

### Six tests
| test | result |
|---|---|
| entity | CELA, a national service HPL buys into as a member library. |
| URLs | `hpl.ca/articles/cela-centre-equitable-library-access` **200 LOADED-OK** · parent `hpl.ca/access` **200 LOADED-OK** |
| catchment | HPL membership (City of Hamilton); HPL cards are free to residents. |
| in-population | > "Do you have difficulty reading print? If you have trouble reading print because of a **visual, physical or learning disability** the Hamilton Public Library offers lots of other ways to read." |
| contact | askhpl@hpl.ca, or any HPL branch |
| currency | parent Accessibility Services page carries live alerts to **2026-08-13** |

### Field-ready facts
- **why it is worth a row**: the eligibility test is *print disability broadly* — **visual, physical AND learning** — which reaches far more people than a "blind and low vision" row would, and it is stated in the source's own words.
- **offer**, verbatim: > "Titles for all ages in audio, e-text and braille; More than 85,000 books, magazines and newspapers; Materials in English and French, with expanding access to other languages."
- **cost**: free.
- **route**: > "Register for CELA service using the new self-registration form found at the the CELA website." (HPL's own doubled "the the".) Self-registration — no gatekeeper, no assessment.
- **interaction**: pairs with H092 for someone who is both housebound and print-disabled.

## H238. HPL Accessibility Services

**Verdict: BUILD-RESOURCE `loc_hamilton_public_library`** — one organisation row carrying the accessibility layer.
**Moved from `SHIP` as a `program_cluster`** — see the row-shape note above. Tools, Collections and AODA are standing features of a place, not programmes with an application.

### Six tests
| test | result |
|---|---|
| entity | Hamilton Public Library, a City of Hamilton board; 23 branches plus Bookmobile. |
| URLs | `hpl.ca/access` **200 LOADED-OK** · `hpl.ca/articles/accessibility-tools` **200 LOADED-OK** · `hpl.ca/articles/accessible-collections` **200 LOADED-OK** · `hpl.ca/articles/aoda-accessibility-ontarians-disabilities` **200 LOADED-OK** (fetched today; the sweep never fetched it) |
| catchment | City of Hamilton, all branches. |
| in-population | > "The Hamilton Public Library is committed to accessibility when developing services for people with disabilities, their families and their caregivers." |
| contact | askhpl@hpl.ca · per branch · **accessibility feedback line 289-779-7588** |
| currency | live branch-level service alerts dated **2026-07-30 → 2026-08-13** |

### Field-ready facts
- **Physical and assistive**, verbatim: > "Service animals and service animals in-training are welcome; Wheelchair accessibility; Automatic doors at entrances; Elevators; Hearing Loop; Accessible Catalogue Only computers; Accessible Checkout stations; Computer workstations are wheelchair accessible; Headphone accessibility for all Internet workstations; Magnifying sheets and handheld magnifiers."
- **Named equipment and where**: the **Aroga Merlin Text Enlarger** > "available at the following branches: **Central, Red Hill and Dundas**"; **C-Pen Readers** > "a small, compact pen-like device that scans text and reads it out loud. (Available at **Central Library**.)"; Windows **Magnifier / Narrator / On-Screen Keyboard** in a desktop accessibility folder on all public computers.
- ⚠ **an inconsistency on HPL's own page, do not smooth it**: the Tools page opens > "In addition to text enlargers at **five branches**" and then names **three**. Say "text enlargers at several branches; the Aroga Merlin is named at Central, Red Hill and Dundas."
- **Accessible Collections**: Audio-described DVDs · Books on CD · Closed Captioned DVDs · Daisy Books · eAudioBooks · eBooks · Large Print Books.
- **AODA page, new today**: alternate formats — > "Upon request all documents published by the Library can be made available in large print or in alternate accessible formats"; a published **Multi-Year Accessibility Plan 2022-2026** and a **2023 Accessibility Compliance Report**; four feedback channels including the **289-779-7588** line and comment forms at all locations.
- **Refresh trigger**: the Multi-Year Accessibility Plan expires **end of 2026** — a successor plan is due.
- **the live-outage signal is itself a fact worth carrying**: HPL publishes accessible-washroom and accessible-door outages as dated service alerts, so a caregiver can check before travelling.

---

# PART 5 — EMERGENCY SERVICES AND THE TWO ORGANISATION ROWS

## H093. Hamilton Fire Department — Alarmed and Ready Program

**Verdict: BUILD-PROGRAM.** New row — **and the pool's stored URL is dead; use the new path.**

### Six tests
| test | result |
|---|---|
| entity | Hamilton Fire Department, Fire Prevention. Corroborated off-site by Red Book **node 41450**, **200 LOADED-OK**, **Last Full Update April 20, 2026**. |
| URLs | **NEW PATH** `https://www.hamilton.ca/home-neighbourhood/emergency-services/fire-department/fire-safety-education-public-events-and` **200 LOADED-OK** (mod. **2025-09-02**) · `.../fire-department/fire-prevention/smoke-alarms-carbon-monoxide` **200 LOADED-OK** (mod. 2026-02-02) · ⚠ **the pool's URL** `.../city-council/news-notices/emergency-services/fire-department/fire-safety-education-public-events-and#alarmed-and-ready-program` **404** — > "We've updated hamilton.ca and your page may be temporarily unavailable or it may have moved." The City moved the whole fire tree to `/home-neighbourhood/emergency-services/`. |
| catchment | City of Hamilton (Hamilton Fire Department jurisdiction). |
| in-population | City's own page, verbatim: > "If you own your home and are a senior, have a **physical disability** or are running your household on a low income, firefighters will come to your home and either replace your batteries or fully install the correct number of smoke and/or carbon monoxide alarms for your home, **free of charge**." |
| contact | **905-546-2424 ext. 1380** · **fire.prevention@hamilton.ca** · 55 King William St (Red Book) |
| currency | page Date modified **September 02, 2025**; Red Book LFU 2026-04-20 |

### Field-ready facts — the own-site leg adds four things the Red Book did not have
- **appointment hours**: > "Appointments are available between **8 am and 8 pm, Monday to Friday**."
- **email route**: fire.prevention@hamilton.ca (Red Book gave the phone only).
- **CO alarms too**, not just smoke: > "install the correct number of smoke and/or carbon monoxide alarms".
- **THE EXCLUSION AND ITS ALTERNATIVE**, verbatim: > "This program is only available to eligible homeowners. If you live in a rental unit (house or apartment), your **landlord is responsible** for installing and maintaining your smoke and carbon monoxide alarms. If you live in a rental property, and have concerns with smoke or CO alarm operation, maintenance or installation, **call the Fire Prevention at 905-546-2424 x1380**." A renter is not eligible for the visit but has a real enforcement route at the same number — that is the answer for the larger half of our population.
- ⚠ **"physical disability" again.** Same narrowing as the Snow Clearing Subsidy (H048). Two separate City programmes gate on *physical* disability specifically. Do not write "a disability" on either.
- The companion smoke-alarms page adds a design point worth surfacing: > "Make sure your smoke and CO alarms meet the needs of all your family members, including those with **sensory or physical disabilities**."

## H273. Hamilton Police Service — Text with 911 (T9-1-1)

**Verdict: BUILD-PROGRAM.** New row — **with the mechanism corrected. The pool's version would have told a family to do the one thing that does not work.**

### Six tests
| test | result |
|---|---|
| entity | Hamilton Police Service, delivering the national T9-1-1 service. |
| URLs | `https://hamiltonpolice.on.ca/report-crime/text-9-1-1` **200 LOADED-OK** (the Service's own page — **the sweep never loaded it**) · `https://www.textwith911.ca/` **200 LOADED-OK** (the national site — also never loaded) · `redbook.hpl.ca/node/6306` **200 LOADED-OK**, **Last Full Update March 13, 2026** |
| catchment | Hamilton Police Service jurisdiction. > "The Hamilton Police Service **now offers** Text with 911 service…" |
| in-population | > "persons who are **Deaf, Deafened, Hard of Hearing or Speech Impaired (DHHSI)**" · national site: > "T9-1-1 is a service available to you if you are part of the deaf, deafened, hard of hearing or speech impaired (DHHSI) community." |
| contact | Hamilton Police Service, Central Station, 155 King William St, Hamilton ON L8R 1A7; hamiltonpolice.on.ca. Registration is with **your wireless carrier**, not the police. |
| currency | Hamilton Police page **"Date modified: 2020-03-09"** — a first-party dated artifact, but six years old; Red Book LFU **2026-03-13** corroborates the service is current |

### ⚠ THE MECHANISM CORRECTION — this is why the row exists
The Red Book record (the sweep's only source) reads like "you can text 911". **The Service's own page says the opposite, verbatim:**
> "Users will continue to **call** 9-1-1. **A text sent to the digits 9-1-1 will not be delivered to emergency services.**"
> "As the 9-1-1 operator answers the call normally, they will also receive a notification that this caller's phone is registered with the Text with 9-1-1 service."
> "If no answer to the operator's voice question is received, the operator will then begin sending text messages to the registered phone."

So the actual instruction to a family is: **place a voice call to 911, leave the line open and say nothing — the operator will then text you.** A row that said "text 911" would be actively dangerous.

### Field-ready facts
- **cost**: no fee for the service; an active wireless subscription is required.
- **THE PREREQUISITE, and the whole reason to surface it unasked**: > "Register with their wireless service provider to enable this service." Registration happens **before** an emergency, at the carrier. A family that has not registered cannot use it when they need it.
- **device**: > "Have a compatible cell phone and active wireless subscription. Generally, 3G, 4G and GSM phones will support Text with 9-1-1. It is recommended that users contact their wireless provider to confirm their cell model is supported."
- **ASL instruction**: instructional videos in American Sign Language at textwith911.ca, which also publishes a **"Click here for current service availability"** section — > "T9-1-1 will be made available in specific areas when the appropriate network upgrades have been completed." Availability is area-by-area; Hamilton Police say they offer it.
- **caveat**: the police page's own date-modified is **2020-03-09**. Flag the row `medium` on currency and set a refresh trigger; the Red Book's 2026-03-13 update is the corroborating leg.
- **coverage**: `text with 911` / `T9-1-1` returns **0** rows in `data/programs.csv` and `data/local_resources.csv` as of **2026-08-20**. Emergency access for deaf and speech-impaired people is a zero-coverage axis.

## H023. Hamilton Housing Help Centre

**Verdict: BUILD-RESOURCE `loc_hamilton_housing_help_centre`.**
**Negative disk claim, timestamped**: not present in `data/local_resources.csv` as of **2026-08-20** (the two "housing help" greps are prose inside `loc_peel_human_services` and `loc_west_toronto_legal`).

### Six tests
| test | result |
|---|---|
| entity | The site's page title is **"Hamilton Housing Help Centre"**; its own land acknowledgement calls it **"The Housing Help Centre - Hamilton & Area"**. Carry the first, note the second. Corroborated off-site by the City: hamilton.ca's HEF page (mod **2026-07-24**) names it, with address and phone, as a formal intake point. |
| URLs | `https://housinghelpcentre.ca/` **200 LOADED-OK** (real body, 17.6 KB) · City's HEF page **200 LOADED-OK** (mod. 2026-07-24) |
| catchment | > "Hamilton, Ontario" · > "The Housing Help Centre - Hamilton & Area is situated upon the traditional territories of…" |
| in-population | ⚠ **NONE on the organisation's own site.** The disability hook is the **City's**: hamilton.ca routes > "Low-income and ODSP recipients (living in community) can receive support at: Hamilton Housing Help Centre, 119 Main St. E, Call 905-526-8100". Quote the City, never the agency. |
| contact | **119 Main Street East, Hamilton ON L8N 3Z3** · **(905) 526-8100** · fax (905) 528-1448 · info@housinghelpcentre.ca |
| currency | ⚠ **thin, and I improved on the sweep's evidence.** The server returns `Last-Modified: Fri, 21 Nov 2025 20:37:02 GMT` on a static IIS/ASP.NET site — a real first-party dated artifact, but it means **the site has not changed in nine months**. `sitemap_index.xml` **404**; no WordPress API. Currency really rests on the City's 2026-07-24 page naming it as a live intake point. |

### ⚠ CORRECTION for the Halton area file
The pool flagged that HHHC's nav carries a link to Halton Housing Help and suspected > "the same operator appears to run the Halton service". **It does not.** The link in the raw HTML today is:
`href="https://www.halton.ca/for-residents/housing-supports-and-services/housing/halton-housing-help"`
— an outbound link to **the Region of Halton's own page**, not a sister site. There is no evidence of a shared operator. Do not carry a cross-area operator claim.

### Field-ready facts
- **what it does** (published on its own site): Tenant Support · Landlord Support · Financial Assistance Programs · Utility Arrears Support · Ontario Electricity Support · Bed Bug Portal · Rental Listings · Newcomer to Hamilton · a Virtual Centre. > "Services are available via telephone, email, and scheduled appointment."
- Also a pick-up point for Access to Housing application forms.
- **interactions**: intake for `prog_hamilton_housing_emergency_fund` for **low-income and ODSP recipients living in community** — and **not** for ODSP recipients in an emergency shelter (see H245's fourth door). The City also names it on its eviction-prevention page as a tenant resource under the label "Hamilton's Tenant Helpline".
- **confidence**: ship the row at **medium** on currency, with the City page as the dated leg and a refresh trigger. The organisation's own site is nine months stale and its logo carries a 2018 mark.

## H024. Hamilton Regional Indian Centre (HRIC)

**Verdict: BUILD-RESOURCE `loc_hric`.**
**Moved from `SHIP` in scope — the org row ships; the two claimed disability programmes do NOT.**
**Negative disk claim, timestamped**: not present in `data/local_resources.csv` as of **2026-08-20**; the only mention anywhere in `data/` is inside `prog_hamilton_housing_emergency_fund`'s notes.

### Six tests
| test | result |
|---|---|
| entity | Hamilton Regional Indian Centre, founded 1972. Corroborated off-site by hamilton.ca's HEF page (mod 2026-07-24), which makes it a **formal delivery channel for a municipal benefit** — a stronger fact than any directory listing. |
| URLs | `https://hric.ca/` **200 LOADED-OK** · `hric.ca/supports-and-services/` **200 LOADED-OK** · `hric.ca/children-and-families-program/` **200 LOADED-OK** · `hric.ca/health-and-wellness-program-descriptions/` **200 LOADED-OK** · `hric.ca/contact-us/` **200 LOADED-OK** · `hric.ca/sitemap_index.xml` + `page-sitemap.xml` **200 LOADED-OK** |
| catchment | Hamilton region. **A precise geographic catchment is not published by the organisation** — record that limitation rather than inventing one. |
| in-population | ⚠ see the correction below. The usable hook is the City's: > "**Indigenous community members** can receive support at: Hamilton Regional Indian Centre, 34 Ottawa St. N, Call 905-548-9593". |
| contact | **34 Ottawa St N, Hamilton ON L8H 3Y7** · **(905) 548-9593** · fax (905) 545-4077 |
| currency | ⚠ **the sweep's evidence was a copyright line; I replaced it with real artifacts.** The Yoast `page-sitemap.xml` gives per-page `lastmod`: supports-and-services **2026-04-28**, children-and-families **2026-05-08**, board-of-directors **2026-05-13**, volunteer form **2026-06-03**, home and contact **2026-02-03**. Test 6 now genuinely passes. |

### ⚠ CORRECTION — the two "disability-relevant programmes" do not both exist
The pool proposed shipping an **FASD and Nutrition Program** and an **Indigenous Community Mental Health Program**, both recovered from HPL Red Book records.

- **Indigenous Community Mental Health Program — CONFIRMED on HRIC's own site.** The Health and Wellness page (sitemap lastmod **2026-04-28**) carries a section headed verbatim > "INDIGENOUS COMMUNITY MENTAL HEALTH PROGRAM" and describes > "supportive responses to the intellectual wellbeing of Urban Indigenous Community members… trauma-informed and strength based approaches to those seeking to address their mental health concerns… individual sessions and virtual Sharing Circles". ⚠ **It publishes no eligibility gate and no age.** The pool's "the mental health programme is 18+" is **not on the own site** — drop it or source it explicitly to the Red Book record.
- **FASD programme — NOT FOUND.** The string `FASD` and the phrase `fetal alcohol` appear **nowhere** on hric.ca (I grepped the raw HTML of the home, supports-and-services, children-and-families, health-and-wellness and contact pages). What the site actually carries is the **Canada Prenatal Nutrition Program (CPNP)** — > "culturally appropriate information for the purpose of improving pregnant mothers' and fathers' knowledge in areas including: nutrition; healthy lifestyle; preparation of labour and delivery…", contact cpnp@hric.ca, ext. 227. That is prenatal nutrition, not FASD. **Do not ship an HRIC FASD programme row on a Red Book record alone** — this is the uwhh shape and the pool's own warning applies.

### Field-ready facts
- **⚠ the warning the pool issued, upheld**: HRIC's site describes serving > "marginalized and at-risk youth (12-25) and families". **That is not a disability hook.** Do not let it become one.
- **programmes named on the own site today** (useful for routing, not all in-population): Urban Indigenous Homeward Bound (with published eligibility criteria and four phases) · Endaayaang: Housing First 4 Youth · Housing Support Worker · Youth Outreach Worker Program (with Wesley Centre) · Akwe:go (ages 7–12) · Wasa-Nabin · SHAE alternative education · Healthy Babies/Healthy Children · Community Action Program for Children (capc2@hric.ca, ext. 238) · Canada Prenatal Nutrition Program · Aboriginal Alcohol and Drug Worker Program · Kizhaay Anishinaabe Niin ("I Am a Kind Man") · Indigenous Community Mental Health Program · cultural capacity training.
- **self-referral is published** for the healing/wellness stream: > "Community members can self-refer by calling the Hamilton Regional Indian Centre and asking for one of the Healing and Wellness Coordinators."
- **interactions**: the Indigenous door into `prog_hamilton_housing_emergency_fund`. That routing fact is already in the carried row — what is new is HRIC as a standalone `loc_` row.
- **caveat**: several programme pages are years stale (cultural capacity training and the youth/health programme descriptions were last touched **2022-05-20**) while the hub pages were refreshed in April–June 2026. Ship the org, be conservative about programme detail.

---

# PART 6 — THE FORMER-MUNICIPALITY COMMUNITY-SUPPORT LAYER

**Red Book records — all thirteen loaded today, `200 LOADED-OK`, full record bodies read, each with its own "Last Full Update":**
node 10091 (2026-06-29) · 41151 (2026-02-09) · 41450 (2026-04-20) · 6306 (2026-03-13) · 2091 (2026-04-23) · 2061 (2026-02-12) · 631 (2026-03-26) · 2046 (2026-06-17) · 401 (**2025-08-12**) · 5206 (2026-04-30) · 2236 (2026-04-07) · 2056 (2026-01-12) · 2041 (2026-01-12).
Red Book **search** was not attempted (Sucuri-protected, per the brief).

**Own-site legs — all loaded today, `200 LOADED-OK` with real bodies:** glanbrookcommunityservices.ca (hot, frozen, services index) · ancastercommunityservices.ca (meals-on-wheels, frozen-meals, programs-services) · dundascommunityservices.on.ca (meals-on-wheels, home, sitemaps) · banyancommunityservices.org (Grocer-Ease, page-sitemap) · stjosephshomecare.ca (home-maintenance) · seniorsoutreach.net (home, aboutus, contact — **http only**) · von.ca (Meals-on-Wheels-Hot, meals-wheels-frozen, site/hamilton) · flamboroughconnects.ca (snow-angels) · hnhbhealthline.ca `displayService.aspx?id=180887`.

## H255. VON Hamilton — Meals on Wheels (hot and frozen) — **the survivor**
## H243. VON Hamilton — Meals on Wheels — **REJECT, duplicate**

**Verdict (H255): BUILD-PROGRAM `prog_von_hamilton_meals_on_wheels`.**
**Verdict (H243): REJECT — duplicate of H255.** Two finders found one service; merge into one row.
**Moved from `SHIP`/`SHIP`** — the pool would have produced two rows for one programme.

### Six tests (H255)
| test | result |
|---|---|
| entity | VON Canada, Hamilton site. |
| URLs | `von.ca/en/von-care/Meals-on-Wheels-Hot` **200 LOADED-OK** · `von.ca/en/von-care/meals-wheels-frozen` **200 LOADED-OK** · `von.ca/en/site/hamilton` **200 LOADED-OK** (`Last-Modified: Fri, 14 Aug 2026`) · `redbook.hpl.ca/node/2091` **200 LOADED-OK** (LFU 2026-04-23) · `hnhbhealthline.ca/displayService.aspx?id=180887` **200 LOADED-OK** |
| catchment | ⚠ see the ambiguity below. VON's Hamilton page lists: **Ancaster · Flamborough · Binbrook · Stoney Creek · Dundas · Waterdown**. Red Book 2091 Areas Served: **Hamilton**. |
| in-population | VON's **own** hot page: > "provides affordable, hot and nutritious meals to a range of clients, including older adults, **adults with disabilities** or those recovering from illness or surgery." VON's **own** frozen page: > "We deliver frozen meals to seniors, **people with disabilities** or those who aren't able to do their own grocery shopping and/or cook for themselves." |
| contact | **414 Victoria Ave N, Hamilton ON L8L 5G8** · **905-522-1022 ext 1** (meals line, per HNHB) · office 905-529-0700, fax 905-527-1919 · **voncsshamilton@von.ca** |
| currency | `von.ca/en/site/hamilton` HTTP `Last-Modified` **2026-08-14**; Red Book LFU 2026-04-23; HNHB record > "This information was last completely updated on **March 31, 2026**" |

### Field-ready facts
- **Hamilton runs both lines.** Both VON programme pages list Hamilton among their service locations, and the Red Book covers hot and frozen under one node. One row, two lines.
- **PRICE — directory-sourced, and say so.** HNHB record 180887 (updated 2026-03-31): > "$8 per hot meal includes dessert and soup". **VON's own pages publish no figure** — hot says nothing, frozen says > "There is a small fee per meal." Red Book 2091: > "Contact for meal pricing. Recipients are invoiced monthly." Carry $8 attributed to HNHB with its date, and tell the family to confirm on registration.
- **frozen delivery is free**: > "Meals can be picked up or delivered free of charge."
- **route**: > "Contact to register." 905-522-1022 ext 1. Invoiced monthly.
- **the safety check is part of the service**: > "Delivery service allows us to provide both nutrition and a safety check at the client's doorstep."
- ⚠ **CATCHMENT AMBIGUITY — do not smooth it over.** VON's own Hamilton page lists only the **former municipalities** (Ancaster, Flamborough, Binbrook, Stoney Creek, Dundas, Waterdown) and **does not list the old city of Hamilton**, yet the office is at 414 Victoria Ave N in the lower city and the Red Book says Areas Served = Hamilton. Record both and flag it; do not write "all of Hamilton".
- **coverage note**: `meals on wheels` returns **0 program rows** in `data/programs.csv` as of **2026-08-20**. Home-delivered meals is a zero-coverage service class, at an organisation the pool already enumerates four times (VON respite ×2, caregiver supports, transportation). The critic's S2 finding stands: **walk the full service list of every multi-service agency already carried.**

## H256. Glanbrook Community Services — Meals on Wheels (hot and frozen) + the LICO subsidy
## H244. Glanbrook Community Services — Meals on Wheels (Frozen) — **REJECT, merged**

**Verdict (H256): BUILD-PROGRAM `prog_glanbrook_cs_meals`.** One row, both lines, the subsidy as the benefit.
**Verdict (H244): REJECT — merged into H256.**
**Moved from `SHIP`/`SHIP`** for the same reason as VON: one agency, one meal programme, two temperatures. The eligibility sentence is **word-for-word identical** on both pages.

### Six tests
| test | result |
|---|---|
| entity | Glanbrook Community Services, 4280 Binbrook Rd. |
| URLs | `glanbrookcommunityservices.ca/services/meals-on-wheels-hot/` **200 LOADED-OK** · `.../meals-on-wheels-frozen/` **200 LOADED-OK** · `.../services/` **200 LOADED-OK** · `redbook.hpl.ca/node/2061` **200 LOADED-OK** (LFU **2026-02-12**) |
| catchment | own page (hot): > "Residents of this program must reside in the **Binbrook / Mt. Hope / Glanbrook** Areas". own page (frozen): > "Delivery Restricted to **Glanbrook, Stoney Creek, Hamilton Mountain**". Red Book 2061 Areas Served: Glanbrook \| Hamilton. **A sub-municipal delivery zone a municipality list cannot express — and the hot and frozen zones are different.** |
| in-population | own page, on **both** lines, verbatim: > "Meals on Wheels (MOW) delivers nutritious, delicious and affordable meals to seniors, **people living with physical disabilities and cognitive impairments**, individuals suffering from illnesses and recovering from surgeries, and those who need special dietary planning and assistance." Red Book 2061 is broader still: > "seniors and other adults with **physical or developmental disabilities**, cognitive impairments…" |
| contact | **905-692-3464** · carole@glanbrookcommunityservices.ca · 4280 Binbrook Rd, Binbrook ON L0R 1C0 · office Mon–Thu 8:30–15:00, Fri 8:30–12:30 · Carole Taylor, Program Coordinator |
| currency | own pages name a current supplier change (> "Now supplied by Fortinos Stoney Creek Upper Centennial") and current weekly delivery routes; Red Book LFU 2026-02-12 |

### Field-ready facts
- **cost — hot**: > "$8.00 (Delivery included)*" · > "*Prices subject to change without written notice". Three courses: salad or soup, main (protein, starch, vegetables), dessert.
- **cost — frozen**: > "$ 7.50 – ENTRÉE / $ 3.00 – SOUP / $ 2.50 – DESSERT". Supplied by Ina Grafton Village (St. Catharines) and Zarky's (Hamilton). 35 entrées/soups/desserts on a **five-week rotation**, sugar-free desserts available. Delivery **or** pickup at the GCS office.
- **THE SUBSIDY — this is the shippable benefit, not just a service listing**, verbatim: > "Glanbrook Community Services (GCS), is committed to ensuring that our Meals on Wheels program remains accessible to all who may benefit from it… we have streamlined the application process… **All applications will be reviewed by our Executive Director, utilizing a formula based on the Government of Canada's Low-Income Cut-Off (LICO) guidelines.**" A means-tested fee reduction on a service whose eligibility explicitly names physical disability and cognitive impairment.
- ⚠ **BLOCK RECORDED — the LICO thresholds are not readable.** The three subsidy documents are **Adobe Acrobat cloud-viewer links** (`https://acrobat.adobe.com/id/urn:aaid:sc:VA6C2:…` ×3). Plain fetch returns **200 `text/html`, 740 KB — a Next.js application shell, not the document** (per the brief, that is not a load). I opened one in a real browser: the tab title resolves to **"Subsidy Application Process Guide - Adobe cloud storage"**, confirming the document exists, but `get_page_text` returns *"No text content found. Page may contain only images, videos, or canvas-based content"* — Acrobat renders the PDF to canvas. **Ship the subsidy WITHOUT a published income threshold**, with the route ("apply; the Executive Director reviews against LICO") and the phone number. Do not invent or infer a LICO figure.
- **route**: new clients complete a New Client Form — call 905-692-3464 or email it to carole@ — then > "There is a 3-day wait period before receiving meals." Frozen orders by **Wednesday 15:00** each week (hot line: Thursday Binbrook/Hamilton, Friday Mount Hope routes).
- **caveat**: > "Meals are delivered in the morning to your door – Please ensure pathways & driveways are clear" — for a client who cannot clear snow this interacts with H048/H049.

## H257. Ancaster Community Services — Meals on Wheels (hot)
## H258. Ancaster Community Services — Frozen Meals

**Verdict (H257): BUILD-PROGRAM `prog_ancaster_cs_meals`.**
**Verdict (H258): DEPTH-EDIT — fold the frozen line into the H257 row.**
**H258 moved from `SHIP` as its own row** — and for a reason that matters: **the frozen page's own eligibility prose does not mention disability.** The disability clause for the frozen line exists only in Red Book 2046. The hot page's clause is on Ancaster's own site, so one merged row carries an own-site disability hook honestly; a standalone frozen row would rest its hook on a directory against a silent own page.

### Six tests (H257, the row)
| test | result |
|---|---|
| entity | Ancaster Community Services. |
| URLs | `ancastercommunityservices.ca/programs-services/meals-on-wheels/` **200 LOADED-OK** · `.../frozen-meals/` **200 LOADED-OK** · `.../programs-services/` **200 LOADED-OK** · `redbook.hpl.ca/node/631` **200 LOADED-OK** (LFU **2026-03-26**) · `redbook.hpl.ca/node/2046` **200 LOADED-OK** (LFU **2026-06-17**) |
| catchment | Red Book 631: > "Open to **Ancaster residents (including Alberton, Lynden, Jerseyville, and Carluke)**". Own page: > "provides much more than nutritious meals to **Ancaster residents**". |
| in-population | own page, the eligibility list verbatim: > "Seniors who are finding it challenging preparing their own meals · Adults who are chronically ill · **Adults living with a disability** · Adults recovering from surgery or illness · Adults undergoing medical treatment" |
| contact | **905-648-6675** · Kristin Shuttleworth (Program Manager, Business Programs and Social Services). ⚠ the email is obfuscated on the site (`an*********@***il.com`) — **phone or a Red Book lookup only; do not guess an address.** |
| currency | forward-dated operational change published on the frozen page (see below); own impact figures for **April 2024 – March 2025**; Red Book LFUs 2026-03-26 and 2026-06-17 |

### Field-ready facts
- **hot line**: **$8.75 per meal**, invoiced at month end, prepared by **Set The Table Kitchen & Co**, delivered by volunteers **Mon–Fri 11:00–12:30**, any combination of days, **no weekend or holiday delivery**. A delivery = 10 oz soup + protein/vegetable/starch + dessert. > "Specialty diets (e.g. diabetic, celiac) may be accommodated." · > "A regular meal in Ancaster requires **24 hours notice** to initiate or cancel."
- **frozen line**: > "$7.25 – Entrée only / $3.25 – Soup only / $2.75 – Dessert only". Ordered Thursday before **15:00**, collected the following Wednesday after 11:00 at the ACS office; > "(Conditions apply for delivery. Give us a call at 905-648-6675 for details.)" Must be registered to order online.
- ⚠ **FUTURE-DATED FACT, NOW IN THE PAST — phrase it in today's tense.** The frozen page still reads > "**Beginning the week of August 17, 2026**, frozen meals will be ordered two week in advance" [the "two week" is theirs]. **That week has begun** (today is 2026-08-20). Write it as: *as of the week of 17 August 2026, Ancaster frozen meals are ordered two weeks in advance* — and set a refresh trigger to confirm the page catches up.
- **Red Book 2046's frozen eligibility**, for the record and clearly attributed: > "Ancaster residents who are seniors, have a disability, or are confined to home." Carry it as directory-sourced.
- **published impact, first-party and dated**: > "From April 2024 to March 2025 … 4,068 meals delivered" on the hot line and 6,047 frozen meals to 103 seniors.
- **caveat**: pickup is effectively open to any registered person; delivery is the gated part.

## H259. Dundas Community Services — meals ⚠ SOURCE CONFLICT — **SETTLED AGAINST THE DIRECTORY**

**Verdict: PHONE.** 905-627-5461.
**Moved from `NEEDS-VERIFICATION` to a firm PHONE** — and the conflict is now settled on the evidence: **the Red Book is the source out of step, and the operator's own page is both newer and narrower.**

### The two sides, both loaded today
- **Dundas Community Services' own page** `https://dundascommunityservices.on.ca/meals-on-wheels/` — **200 LOADED-OK**, page `lastmod` **2026-01-28** (Yoast `page-sitemap.xml`, **200 LOADED-OK**). Eligibility FAQ, verbatim, for **both** the hot and frozen lines:
  > "Who is eligible to receive meals? — **Seniors or older adults** living in Dundas and not beyond the railway line at Sydenham and York Road or beyond the Conservation Area on Governor's Road (Ask the coordinator to see if you qualify)."
- **Red Book node 2056** — **200 LOADED-OK**, **Last Full Update January 12, 2026**:
  > "**Seniors or adults living with a disability.** Must be residents of Dundas and do not live beyond the railway line at Sydenham and York Road or beyond the Conservation Area on Governor's Road."
- **Red Book node 2041** (frozen) — **200 LOADED-OK**, LFU 2026-01-12: > "Pickup is open to all. Delivery is available for **older adults** living in Dundas…" — **no disability clause on the frozen line even in the directory.**

### Which source is wrong
**The Red Book.** Three reasons: (1) the operator's own page is the responsible body's own words; (2) it is **newer** — own page `lastmod` 2026-01-28 vs Red Book LFU 2026-01-12, so the operator edited its eligibility statement *after* the directory snapshot; (3) I grepped the raw HTML of the meals page and the site index for `disab`, `special needs` and `impair` and the only hits are JavaScript identifiers (`disabledTxt`). **There is no disability clause anywhere on dundascommunityservices.on.ca.**

Per the brief — *do not ship a disability hook on the Red Book alone* — this cannot ship as a disability row today. But the own page itself invites the call: > "Ask the coordinator to see if you qualify."

**The call**: **905-627-5461**, Meals on Wheels Coordinator. **Exact question:** *"Your website says Meals on Wheels is for seniors or older adults in Dundas. The HPL Red Book listing says seniors or adults living with a disability. Can an adult under 65 with a disability who lives in the delivery zone register?"* If yes → BUILD-PROGRAM with the phone answer as the source. If no → REJECT, out of population, and the Red Book record should be reported as wrong.

### Facts already banked for whichever way it goes (all from the own page today)
- **hot**: $7.50 (subject to change), Mon–Fri 11:00–13:00, prepared at **Wentworth Lodge** (a Dundas long-term care home), soup + protein/vegetable/starch + dessert; special diets diabetic, vegetarian, gluten free, low salt, chopped/minced/pureed; 24 hours' notice to cancel (call by 11:00 the day before).
- **frozen**: **Entrée $7.50 · Soup $3.25 · Dessert $2.75** (the pool carried only the $7.50) — > "Delivery: Free with the order of at least 4 Entrees. Clients below 4 Entrees are ineligible for delivery at this time and must pick up in-office." Wednesday delivery 11:00–13:00; cancel by 9:30 Wednesday. Prepared by Ina Grafton (St. Catharines) and, for specialty diets, Set the Table (Ancaster). Vegetarian, lactose free, gluten free, **halal**, chopped/minced/pureed.
- **payment**: in-person debit/credit/cash · cheque · e-transfer to Finance@dundascommunityservices.com · phone credit; invoiced monthly by mail.
- **volunteers**: > "screened by a Vulnerable Sector Check and personal interview."
- **weather**: > "In the case of inclement weather, meal delivery will be cancelled… Clients should keep a supply of easy-to-prepare frozen or canned food. All clients will be called."
- ⚠ **incidental lead for the orchestrator**: DCS's `caregiver-support-group` page has `lastmod` **2023-11-13** — nearly three years stale. The pool carries that group (02 #62). Worth a currency re-check.

## H261. Banyan Community Services — Grocer-Ease

**Verdict: BUILD-PROGRAM `prog_banyan_grocer_ease`** (+ DEPTH-EDIT `loc_banyan`). We already carry Banyan as an org.

### Six tests
| test | result |
|---|---|
| entity | Banyan Community Services, Senior Services stream. Carried as `loc_banyan`. |
| URLs | `banyancommunityservices.org/what-we-do/helping-adults/grocery-shopping-program-grocer-ease/` **200 LOADED-OK** · `banyancommunityservices.org/page-sitemap.xml` **200 LOADED-OK** · `redbook.hpl.ca/node/401` **200 LOADED-OK** (LFU **2025-08-12** — a year old) |
| catchment | > "Grocer-Ease is a community support service for eligible seniors and adults with disabilities who live **within the City of Hamilton**." |
| in-population | same sentence, verbatim: > "for eligible **seniors and adults with disabilities**". Mission for the stream: > "To assist seniors and adults with **physical disabilities** live a safe, healthy and independent life in their own homes and community." |
| contact | **905-545-1175** · 688 Queensdale Ave E, Hamilton ON L8V 1M1 |
| currency | Banyan `page-sitemap.xml` `lastmod` to **2026-08-12**; programme running since **1986** per the page |

### Field-ready facts — **the fee chart the pool could not find IS published**
Red Book says only > "Service fee chart available online." It is on the page. Service charge by grocery amount:

| Grocery amount | Service charge | | Grocery amount | Service charge |
|---|---|---|---|---|
| $0–$100 | **$12.00** | | $300–$325 | $34.50 |
| $100–$125 | $14.50 | | $325–$350 | $37.00 |
| $125–$150 | $17.00 | | $350–$375 | $39.50 |
| $150–$175 | $19.50 | | $375–$400 | $42.00 |
| $175–$200 | $22.00 | | $400–$425 | $44.50 |
| $200–$225 | $24.50 | | $425–$450 | $47.00 |
| $225–$250 | $27.00 | | $450–$475 | $49.50 |
| $250–$275 | $29.50 | | $475–$500 | $52.00 |
| $275–$300 | $32.00 | | $500–$600 | $54.50 → **$62.00** in $25 steps |

(The chart rises $2.50 per $25 bracket, from $12.00 to **$62.00** at $575–$600.)

- **THE CAREGIVER / TRUSTEE PROVISION**, verbatim: > "If a client is in need of service, but is not in control of their own finances we obtain a list from them **or their caregiver**, shop for them and deliver. However, instead of collecting payment directly from the client, an invoice will be sent out by our finance department **to their trustee** on a monthly basis. **Trustee accounts are charged an extra $5.00 per order.**" A named, priced route for a person under trusteeship — directly ours.
- **THE QUALIFYING LIST, verbatim** (any one of): > "Physical health problems · **Mental health problems** · Mobility/balance problems · Medically frail · Unable or struggling to carry heavy/bulky items · Uses a walker, cane or wheelchair · Does not have access to a car · Does not have a reliable support network · Recovering from acute or chronic hospital says [sic] · Other circumstances deemed appropriate by the Program Manager". Note **mental health** is named — broader than the "physical disabilities" mission line.
- **hours**: Mon–Fri 8:30–16:30, no weekends or statutory holidays; > "Services may be provided outside these parameters on a case-by-case basis."
- **stores**: Fortinos, Metro, Sobeys, No Frills, Food Basics, Freshco, Shoppers Drug Mart. ⚠ > "If you shop at two separate stores and the orders are significant you will be charged for **two full deliveries**."
- **route**: > "Contact to register." 905-545-1175. Shoppers > "take individualized grocery lists from the clients, shop in the store of the client's choice and if required **put the groceries away** upon delivery."
- ⚠ **the page's funder line is stale twice, confirmed today**: > "Banyan's Senior Services is funded by **Home and Community Care Support Services**, the City of Hamilton, and the **United Way Halton & Hamilton**." HCCSS is now **Ontario Health atHome**; UWHH is now under **United Way Golden Horseshoe** (uwgh.ca) per the standing fact. Do not reproduce either name as current.
- **coverage**: grocery ordering/delivery is a zero-coverage service class in `data/programs.csv` as of 2026-08-20. Silent-truncation textbook case — the page title is "Grocery Shopping Program" and the disability hook is in the first sentence of the body.

## H262. St. Joseph's Home Care — Home Maintenance Program ⚠ AGE CONFLICT

**Verdict: PHONE.** 905-522-6887 ext. 2252. **Unchanged from the pool's NEEDS-VERIFICATION, and sharpened — the conflict is on the SAME PAGE, live today.**

`https://www.stjosephshomecare.ca/client-services/help-at-home/home-maintenance` — **200 LOADED-OK**, body read 2026-08-20. Two clauses, both on that one page:
> "This program is specially designed to meet the needs of **seniors and adults with disabilities** who are living independently in their own homes or apartments."
and, under **Referral Process**:
> "**Clients must be 60 years of age or older to be eligible for this service.**"

`redbook.hpl.ca/node/5206` — **200 LOADED-OK**, **Last Full Update April 30, 2026** — reads them as alternatives:
> "**Adults with permanent disabilities** or seniors ages 60 and older."

**I cannot settle this from the page, and the brief says PHONE items stay PHONE.** If the own page's Referral Process governs, only ages **60–65** of our population qualify and the row is marginal. If the Red Book is right, this is a strong `snow_or_yard_assistance` / `homemaking_support` answer for under-60 adults with permanent disabilities.

**The call**: **905-522-6887 ext. 2252** (Mon–Fri 8:30–16:00), or vsheweli@stjhc.ca. **Exact question:** *"Your Home Maintenance page says the programme is for seniors and adults with disabilities, but the Referral Process section says clients must be 60 years of age or older. Can an adult under 60 with a permanent disability be accepted?"*

### Banked if the answer opens it up
- Services: minor plumbing, electrical and carpentry · heavy cleaning including fridge and stove · organising closets, basements and garages · **snow removal** · landscaping (grass cutting, shrub trimming, gardening) · help to get ready for a move or downsizing.
- Cost: > "provided at **discounted rates** to help clients maintain independent living"; estimates available; > "Carefully screened and knowledgeable providers".
- ⚠ **currency is directory-only**: the own page returns **no `Last-Modified` header** and carries no date; the pool notes a "© 2013" footer and a funder line naming **"Home and Community Care Support Services"** (now Ontario Health atHome). The only dated artifact is Red Book LFU 2026-04-30. Even if the age question resolves, flag the row `medium`.
- **Negative disk claim**: St. Joseph's Home Care is not an org row in `data/local_resources.csv` as of **2026-08-20**.

## H272. Stoney Creek Seniors Outreach Services

**Verdict: PHONE.** 905-643-1919.
**Moved from `SHIP`.** The entity, catchment, eligibility, services, address, phone and hours are all solid and doubly sourced — **but test 6 fails.** The organisation's own website has not been touched in **ten years**.

### What I verified
| test | result |
|---|---|
| entity | Stoney Creek Seniors Outreach Services, founded 1990. |
| URLs | `http://seniorsoutreach.net/` **200 LOADED-OK** (2.3 KB) · `http://seniorsoutreach.net/pagefiles/aboutus.html` **200 LOADED-OK** · `http://seniorsoutreach.net/pagefiles/contact.html` **200 LOADED-OK** · `redbook.hpl.ca/node/2236` **200 LOADED-OK** (LFU **2026-04-07**) · ⚠ **`https://seniorsoutreach.net/` fails — curl exit 35 (TLS), HTTP code 000. The site is HTTP-ONLY.** Store the `http://` URL or the next freshness pass will read it as a dead link. |
| catchment | Red Book 2236: > "Seniors and people with disabilities who live in **Stoney Creek and Winona**." |
| in-population | **two independent sources, which matters because the title says "Seniors".** Red Book: > "Seniors and **people with disabilities** who live in Stoney Creek and Winona." Own Our Services page: > "**Seniors and disabled residents must register with SOS to make use of our services**" and > "Senior residents **and disabled residents** are offered a number of services". ⚠ The own page's history paragraph says > "we assist senior residents **60 years of age and older**" — that 60+ figure attaches to the *seniors* stream; the disabled-residents clause is separate and carries no age gate in either source. **But it is stated on a page last edited in 2016, so I will not rule on it.** |
| contact | **777 Highway #8, Stoney Creek ON L8E 5J4** (Stoney Creek Municipal Service Centre) · **905-643-1919** · seniorsoutreach608@gmail.com · office **Mon–Fri 9:00–12:00** only |
| currency | ⚠ **FAILS.** `HEAD http://seniorsoutreach.net/pagefiles/aboutus.html` returns **`Last-Modified: Thu, 19 May 2016 12:37:32 GMT`** — the content is a decade old. The only dated evidence of current operation is Red Book LFU 2026-04-07, and per the brief **registries prove existence and catchment, never currency**. |

**The call**: **905-643-1919**, Mon–Fri 9:00–12:00. **Two questions in one call:** *"(1) Is Seniors Outreach Services still operating its transportation, household and snow-removal services? (2) Your website says you assist seniors 60 and older and also says disabled residents may register — is there an age minimum for a resident with a disability?"* That converts a BACKLOG into a row in one call.

### Banked
- Services (Red Book, verbatim): > "**Transportation services** — volunteer drivers will provide transportation to medical appointments, shopping, hair appointments, etc. **within the Greater Hamilton Area**; **Household services** — assistance with minor home repairs, yard work, or housekeeping; **Snow removal**." AIRS classifications: Non-Emergency Medical Transportation · Senior Ride Programs · Housekeeping Assistance · Residential Snow Shovelling · Yard Maintenance.
- **Fee mechanic** (own page): transportation and snow removal are provided on a > "pre-determined reimbursement fee set by SOS" — a volunteer-reimbursement model, not a market rate; > "A reimbursement fee is pre-determined based on the loc[ation]."
- ⚠ **A distinction the Red Book blurs**: on the own page, **yard work, housekeeping and minor home repairs are information/referral only**, not delivered services. The Red Book lists them as services. If this ships, carry the own page's narrower version.
- **route**: registration required; **transportation must be booked two days in advance**.
- Funders named: City of Hamilton, Winona Men's Club, volunteers.
- **This does answer critic S7**: Stoney Creek does have a community-support body with a disability clause, missed because its title says "Seniors". Record the finding even though the row waits on a phone call.

## H049. Flamborough Connects — Snow Angels

**Verdict: BUILD-PROGRAM `prog_flamborough_snow_angels`.**
**Moved from `SHIP`** in the most consequential way in this batch: **the pool's build instruction is exactly backwards.**

### Six tests
| test | result |
|---|---|
| entity | Flamborough Connects. |
| URLs | `https://flamboroughconnects.ca/our-services/snow-angels/` **200 LOADED-OK** — **the own-site leg the sweep never load-checked** · `redbook.hpl.ca/node/41151` **200 LOADED-OK** (LFU **2026-02-09**) · named on hamilton.ca's snow-clearing page (**200 LOADED-OK**, mod. 2026-07-02) |
| catchment | > "Snow Angels is a volunteer-driven snow removal service for low-income seniors and/or individuals with disabilities living in the City of Hamilton. **Flamborough Connects delivers this program for Waterdown residents only.**" |
| in-population | eligibility criterion, verbatim: > "Be a senior (65+) or **identify as a person with a disability**" |
| contact | **905-689-7880** · admin@flamboroughconnects.ca · 163 Dundas St E, Hamilton ON L8N 2Z7 (Red Book) |
| currency | Red Book LFU **2026-02-09**; independently named on a hamilton.ca page modified 2026-07-02. ⚠ the own page returns no `Last-Modified` header. |

### ⚠ THE CORRECTION — Snow Angels and the City subsidy are MUTUALLY EXCLUSIVE
The pool's rationale reads: *"DO NOT merge with the City subsidy — a Waterdown caregiver should get both."*
Flamborough Connects' own eligibility list today says, verbatim:
> "**Not be receiving the City of Hamilton Snow Clearing Subsidy**"

**You cannot hold both.** Building the row on the pool's instruction would tell a Waterdown family to apply for two things that disqualify each other. The correct answer is a **choice**: $450 cash from the City (H048) versus free volunteer labour from Flamborough Connects — and for a household that cannot find or manage a contractor, the free labour may be worth more than the money.

### Field-ready facts — the own page adds a whole eligibility test the Red Book lacks
- **its own income test, and it is a FIFTH Hamilton income threshold**: > "Live on a low income (**annual income of $40,000 or less for an individual or $50,000 or less for a couple**)". This matches none of the hamilton.ca tables in Dispute 1. Store it against this programme and this page.
- **no other able adult**: > "Have no one in the household physically able to remove snow" — the same clause as the City subsidy.
- **Waterdown residency** is a listed criterion in its own right.
- **proof**: > "Flamborough Connects may request proof of eligibility, such as a Notice of Assessment, ODSP or CPP Disability statement, or Disability Tax Credit approval."
- ⚠ **a real contrast with the City subsidy**: Snow Angels says > "**identify as** a person with a disability" — **not "physical disability"**. A Waterdown resident with a developmental or psychiatric disability plausibly fits Snow Angels where the City subsidy's wording is doubtful. That is a genuine routing answer.
- **cost**: > "The Snow Angels program in Flamborough is **free** and runs from **November 1 to March 31**." Same season as the City subsidy — refresh trigger 2026-11-01.
- **scope of work**: > "Volunteer Snow Angels remove snow from a resident's sidewalk, **windrow** and path leading to their main access door **within 24-hours of a snowfall**" — matching the by-law's 24-hour requirement.
- **route**: > "To register as a volunteer Snow Angel or a client call 905-689-7880 or email admin@flamboroughconnects.ca."
- **purpose**: > "This program is intended to help residents comply with the City of Hamilton's snow removal bylaws."

---

# SUMMARY

## (a) Verdict counts — 43 items

| verdict | n | items |
|---|---:|---|
| **BUILD-PROGRAM** | **19** | H001 Sunflower · H008 MTO parking exemptions · H018 ERP · H028 Social Housing Review Panel · H029 COHB Hamilton · H041 Discretionary Adult Emergency Dental · H042 Discretionary Denture · H047 Funerals/Burials · H049 Snow Angels · H060 Child Care Services Referral · H069 Child & Adolescent Services · H092 HPL Home Library Service · H093 Alarmed and Ready · H237 HPL CELA · H255 VON Meals on Wheels · H256 Glanbrook meals + LICO subsidy · H257 Ancaster meals · H261 Grocer-Ease · H273 Text with 911 |
| **BUILD-RESOURCE** | **3** | H023 Hamilton Housing Help Centre · H024 Hamilton Regional Indian Centre · H238 Hamilton Public Library |
| **DEPTH-EDIT** | **9** | H011 → `prog_hamilton_ats_darts` · H037 → `prog_hamilton_rcf_subsidy` · H043 → `prog_hamilton_adult_dental_clinic` (+ the two new dental rows) · H045 → `prog_hamilton_adult_dental_clinic` · H048 → `prog_hamilton_snow_clearing_subsidy` · H055 → `prog_hamilton_adapted_inclusive_rec` · H075 → `prog_hamilton_special_supports` · H089 → contact fields across the Hamilton rows · H258 → folded into the H257 row |
| **CORRECTION-EDIT** | **6** | H002 → `prog_hsr_fare_assist` · H245 → `prog_hamilton_housing_emergency_fund` · H246 → `prog_hamilton_property_tax_deferral` · H247 → `prog_hamilton_special_supports` · H248 → `prog_hamilton_adult_dental_clinic` · H252 → phrasing ruling for the two suspended transit programmes |
| **REJECT** | **3** | H084 (council-committee rename — not a Layer 1 row; runbook method note) · H243 (duplicate of H255) · H244 (merged into H256) |
| **PHONE** | **3** | H259 Dundas · H262 St. Joseph's Home Care · H272 Stoney Creek SOS |
| **BACKLOG** | **0** | — |

Also carried at explicit **medium** confidence, labelled in place: H023 (nine-month-stale own site) · H024 (mixed page ages) · H273 (own page dated 2020-03-09).

## (b) Movement list

**21 of 43 (49%) changed verdict token; 25 of 43 (58%) changed verdict or build instruction.** Above the ~25% the wave expects.

| item | pool said | I say | what moved |
|---|---|---|---|
| **H011** | SHIP (hedged memo fact) | DEPTH-EDIT `prog_hamilton_ats_darts` | **The policy is live and published on hamilton.ca** (DARTS page mod 2026-02-19, policy PW-TR-ATS-Y-002-001) — no "targeting Q3 2025" hedge. Also depth on a carried row, not a new row. Extracted the 12-slide deck the sweep left unread: full points table, appeal windows, panel composition change. |
| **H024** | SHIP incl. two programmes | BUILD-RESOURCE only | HRIC's own site names **no FASD programme** (`FASD`/`fetal alcohol` = 0 hits across 5 pages). Only the Indigenous Community Mental Health Program survives, and without the claimed "18+". |
| **H029** | SHIP as facts "attached to the COHB row" | **BUILD-PROGRAM** | There is no Hamilton COHB row to attach to — only `prog_toronto_cohb` as of 2026-08-20. |
| **H037** | SHIP | DEPTH-EDIT + attribution fix | Model's real name is **Housing with Related Supports**; the $581/$149/173/301 figures are **the Spectator's, not the City's** (absent from both reports); the "45 vs 44" discrepancy dissolves (70+ RCFs total, 40+ subsidised); new hard criterion **"maintain personal mobility at the time of admission"**. |
| **H043** | SHIP | DEPTH-EDIT | Routing facts belong on the dental rows, not as a standalone row. |
| **H045** | NEEDS-VERIFICATION | DEPTH-EDIT `prog_hamilton_adult_dental_clinic` | Still no disability prose today, so no standalone row — but same body, same clinics, same phone as a row we carry. Fold it in; invent no hook. |
| **H048** | SHIP (as a correction) | DEPTH-EDIT | **There is nothing to correct** — our row says "amount set by the City" and the City says $450. Filling a blank, not fixing an error. |
| **H049** | SHIP — "a Waterdown caregiver should get both" | BUILD-PROGRAM — **they cannot** | Own-site leg (never loaded by the sweep): > "Not be receiving the City of Hamilton Snow Clearing Subsidy". Mutually exclusive. Also a fifth income test ($40K/$50K) and "identify as a person with a disability" — **not** "physical". |
| **H055** | SHIP — "1:1 swim suspended over the summer" | DEPTH-EDIT — **the opposite is true today** | Fall newsletter went out 2026-08-12; the Fall Support Staff Request Waitlist **opened 2026-08-17**. |
| **H075** | NEEDS-VERIFICATION | DEPTH-EDIT `prog_hamilton_special_supports` | Chain verified on both sides, **but the funding door is Ontario Works ONLY** — "Medicalert bracelet" occurs once on the page, in the OW list, not ODSP and not Low Income. Cost still unevidenced: medicalert.ca renders prices client-side and `/pricing` 404s. |
| **H084** | SHIP | **REJECT** | A council-committee rename is not a benefit, provider or intake body. Ship as a runbook method note (query meeting type 227, not 22). |
| **H089** | SHIP | DEPTH-EDIT | Infrastructure — contact fields across existing rows, not a row. |
| **H092** | SHIP (ext 1001) | BUILD-PROGRAM (**x 3222**) | Own-site leg obtained; HPL publishes a different extension than the Red Book. Caregiver clause confirmed on the own page. |
| **H093** | SHIP | BUILD-PROGRAM + **URL fix** | The pool's stored URL **404s** — the City moved the fire tree to `/home-neighbourhood/emergency-services/`. Own page adds appointment hours, an email, and a renter enforcement route. |
| **H238** | SHIP as `program_cluster` | BUILD-RESOURCE `loc_hamilton_public_library` | Tools/Collections/AODA are standing features of a place, not programmes. One org row + two program rows (H092, H237). |
| **H243** | SHIP | **REJECT — duplicate of H255** | Two finders, one VON service. |
| **H244** | SHIP | **REJECT — merged into H256** | One agency, one meal programme, two temperatures; identical eligibility sentence. |
| **H246** | NEEDS-VERIFICATION | CORRECTION-EDIT — **settled** | $200 + HST is on the page and in the PDF; **renewal is $100 + HST**; and our row's **$43,704** increase-stream threshold is stale — both streams are $44,568 today. |
| **H247** | NEEDS-VERIFICATION | CORRECTION-EDIT — **settled** | Our Special Supports row is carrying **Fare Assist's** table. Three City pages now agree on $31,317; Fare Assist alone is the laggard. |
| **H248** | SHIP ("East End is a phantom; remove a site") | CORRECTION-EDIT — **right direction, wrong reason** | East End is **open**, at 247 Centennial Parkway N Unit 8 — it serves the **65+ OSDCP** stream only. Our under-65 row should say two clinics; a builder must not delete a live address. |
| **H252** | NEEDS-VERIFICATION | CORRECTION-EDIT — **ruling half-refuted** | The City uses **both** words on the same page: body prose says "suspended", the FAQ answer says "will end". Also: finder 05's second application route is not on the page — finder 01 wins. |
| **H258** | SHIP | DEPTH-EDIT (fold into H257) | Ancaster's **frozen** page publishes no disability eligibility; only the hot page does. One merged row keeps the hook own-sourced. Its "Beginning August 17, 2026" change is now in force. |
| **H259** | NEEDS-VERIFICATION | **PHONE** — conflict settled | The operator's own page (lastmod 2026-01-28) says **seniors/older adults only**; Red Book 2056 (LFU 2026-01-12) is **older and wrong**. No disability string anywhere on the site. |
| **H272** | SHIP | **PHONE** | `HEAD` returns `Last-Modified: 19 May 2016` — the own site is ten years old; currency rests entirely on a registry, which the brief forbids. HTTP-only confirmed (https → curl exit 35). |
| **H273** | SHIP | BUILD-PROGRAM — **mechanism corrected** | The Service's own page (never loaded by the sweep): > "A text sent to the digits 9-1-1 will **not** be delivered to emergency services." You **call** and the operator texts back. The pool's version would have told a family to do the one thing that does not work. |

**Unchanged verdicts that still carry material corrections:** H002 (LIM table + renewal line 905-546-2424 ext. 1823 + four PRESTO traps) · H018 (currency is the page's own 2024-02-21, not a 2026 sitemap) · H023 (the Halton link goes to **halton.ca** — not a shared operator; kill that cross-area claim) · H245 (a **fourth** HEF door: ODSP recipients in an emergency shelter go to Housing Services, not the Housing Help Centre) · H261 (the full service-fee chart and the trustee/caregiver route are published) · H262 (conflict confirmed on the same page, live).

## (c) Unsettled, and exactly what is missing

1. **The three phone calls.** H259 Dundas **905-627-5461** · H262 St. Joseph's Home Care **905-522-6887 ext. 2252** · H272 Stoney Creek SOS **905-643-1919**. Exact questions are written out in each entry. These stay PHONE.
2. **Glanbrook's LICO thresholds.** Blocked, block recorded: the three subsidy documents are Adobe cloud-viewer links; plain fetch returns a Next.js app shell (200 `text/html`, not the document), and a real browser renders the PDF to canvas with no extractable text ("Subsidy Application Process Guide"). Ship the subsidy without a threshold, or ask GCS at 905-692-3464.
3. **MedicAlert's subscription price.** Not published server-side; `/pricing`, `/plans`, `/protection-plans`, `/how-it-works` all 404. Missing: a dated first-party price. Until then the H075 row must say "paid MedicAlert subscription, price not published".
4. **H047 funeral package rates.** Not on the page at all (searched `$` and `rate` in raw HTML and extracted text). Missing: a council report setting the approved rates.
5. **eScribe per-year meeting counts (H084).** Could not reproduce by fetch — `?Year=&Expanded=` returns the same server-rendered page; the calendar expansion is JS-driven. Not needed: the committee dropdown plus two dated 2025 documents settle the rename.
6. **Which LIM vintage is correct (Dispute 1).** I established what each page publishes and when, and that the City itself labels one table "2022" and "2023" in adjacent sentences. **I did not rule** on which figure is right — that is the orchestrator's call. My evidence points to the $31,317 table (three pages, all newer).
7. **RAP's income table** was not re-checked (out of batch) — the pool asserts it matches Special Supports; unverified.
8. **The `prog_hamilton_adult_dental_clinic` page moved between the critic's read and mine** (2026-04-23 → 2026-07-21 Date modified). Worth knowing that this page is edited often.
9. **Two incidental leads, not dispositioned**: (i) the **Compassionate Appeal** route for "extreme sickness" on the property-tax page, heard by the Assessment Review Board with an Attending Physician's Statement — plausibly in-population, we carry nothing like it; (ii) Dundas Community Services' **caregiver-support-group** page has `lastmod` 2023-11-13, and the pool carries that group.

## (d) Tool calls and caps

**~63 tool calls** (5 Read · ~47 Bash — each running batched multi-URL `curl` loops, so roughly **140 distinct HTTP loads** · 1 ToolSearch · 3 browser · 2 Edit · 1 Write · 1 Agent attempt).

- **No WebSearch was used**, so no search cap was hit. Every finding is a direct load.
- **Sub-agents: 0 of 2 used.** Both were refused with `Concurrent subagent limit reached. You can run 20 subagents at once.` — the wave's other verifiers held every slot. I did the whole batch myself.
- **Blocks recorded, never converted into absences**: Adobe Acrobat cloud viewer (canvas-only, both curl and browser) · medicalert.ca client-side pricing · eScribe JS calendar expansion · `https://seniorsoutreach.net` TLS failure (curl exit 35). Red Book *search* was not attempted, per the brief.

---

# §B. Provincial-programme local agents · hospital and ADP layer · mental-health system

**Verified live 2026-08-20.** Every URL below was loaded by me today; the status recorded is
today's status, not the sweep's. Where a fact moved, the move is stated, not smoothed over.

Batch: 38 candidates. Sub-agent slots in the wave were saturated, so all 38 were verified by me
directly; nothing in this file is second-hand from a sub-agent.

---

# PART 1 — THE ONE THAT MATTERS MOST

## H126 + H251. Ontario Health atHome (HNHB) — the carried phone reaches COMPLAINTS, not care

**Verdict: `CORRECTION-EDIT loc_oh_athome_hnhb`.** Replace the phone, add the Hamilton office
address, and re-point the URLs. Spec at the bottom of this entry — a builder can apply it without
re-research.

**Confirmed exactly as the pool and the critic stated it.** This is the only item in my batch where
I went looking for a reason to soften the finding and found none.

### Six tests
| test | result |
|---|---|
| entity | Ontario Health atHome, the single provincial organisation that absorbed the 14 Home & Community Care Support Services / LHIN bodies. Its own site enumerates all 14 legacy regions including "Hamilton Niagara Haldimand Brant". |
| URLs | `https://ontariohealthathome.ca/contact/` **200 LOADED-OK** (113,516 bytes of real body) · `https://ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant/` **200 LOADED-OK** (215,319 bytes) · `https://ontariohealthathome.ca/` **200 LOADED-OK** · `https://ontariohealthathome.ca/contact/patient-experience-and-feedback/` **200 LOADED-OK** · guessed `/contact-us/patient-experience-and-feedback/` and `/about-us/patient-experience-and-feedback/` both **301 → `/contact/patient-experience-and-feedback/`** (so the sweep's `/contact-us/` 404 finding is superseded — that path now redirects, it does not 404) |
| catchment | > "Hamilton Niagara Haldimand Brant area" — and the four offices are published by name: "Hamilton / 211 Pritchard Road, Unit 1, Hamilton, ON, L8J 0G5"; "Niagara / 149 Hartzel Road, St. Catharines"; "Haldimand-Norfolk / Brant / 195 Henry Street, Unit 4, Building 4, Brantford"; "Burlington / 440 Elizabeth Street, 4th Floor, Burlington". **No office consolidation — four offices still listed today.** |
| in-population | The region page is a contact page and carries no eligibility prose. Self-description, verbatim: > "We are Ontario Health atHome, a single organization coordinating local home and community care, long-term care placement and help finding services in the community." The row is an `intake_routing` row, not a programme row, so this is the right test to apply. |
| contact | **Intake 1-833-515-1234** · Toll-free 1-800-810-0000 · Fax 1-866-655-6402 · TTY 711 · Hamilton office 211 Pritchard Road, Unit 1, Hamilton ON L8J 0G5 |
| currency | The HNHB region page serves live regional referral forms with their own effective dates (e.g. Negative Pressure Wound Therapy Referral Form: "Note: This form will be effective on July 23, 2024"), and the current-shape site structure. **Weaker than I would like** — see the caveat below. |

### Both sides of the correction, quoted

**Our side**, `carried_hamilton_rows.md` → `loc_oh_athome_hnhb`:
> **phone**: 1-866-790-4642
> **overview_url**: https://ontariohealthathome.ca/
> **contact_url**: https://ontariohealthathome.ca/
> **last_verified_date**: 2026-06-02

**Their side, today.** `https://ontariohealthathome.ca/contact/` — the intake number, verbatim:
> "To contact Ontario Health atHome, seven (7) days a week, 365 days a year call **1-833-515-1234**.
> This service will automatically direct your call to the nearest office from your calling location."

And on `https://ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant/`, the number we
carry appears **once**, under this heading, verbatim:
> "**Compliments and Concerns?**
> Please share your feedback with your care coordinator. You may also share compliments or concerns
> in the following ways:
> Email: HNHB patientrelations@ontariohealthathome.ca
> Phone: **1-866-790-4642 ext. 3883**
> Mail: Attention – **Manager, Patient Relations**, 211 Pritchard Road, Unit 1, Hamilton ON L8J 0G5"

That is the whole of it. `1-866-790-4642` occurs exactly once on the region page, and it occurs
under "Compliments and Concerns", addressed to the Manager, Patient Relations. It is not an intake
number and never was.

**Corroborated a second way.** The dedicated `/contact/patient-experience-and-feedback/` page routes
complaints to the same place and tells you to phone **1-833-515-1234** first:
> "If you are unsure who your care coordinator is, please call us at 1-833-515-1234. Most concerns
> and complaints are successfully resolved at this step."
> "…contact our local Patient Relations team. To determine your most appropriate local Patient
> Relations contact, please use the lookup tool below."

So the org's own escalation ladder is: care coordinator → **1-833-515-1234** → patient services
manager → local Patient Relations (**1-866-790-4642 ext. 3883** for HNHB). We are publishing rung
four as if it were rung one.

### Why this is the highest-severity single-field error in the sweep
The number is **real, live, answered, and correct for its actual purpose**. No link check, no HTTP
status check, no freshness pass and no re-verification of the URL will ever flag it, because the URL
we store (`https://ontariohealthathome.ca/`) is fine and the number rings. It fails only against a
human reading the label next to it. A caregiver who dials it at the moment they need home care
reaches a complaints desk and has to start again.

### CORRECTION-EDIT `loc_oh_athome_hnhb` — apply exactly this

- **phone**: `1-866-790-4642` → **`1-833-515-1234`**
- **address** (currently absent): add **`211 Pritchard Road, Unit 1, Hamilton, ON L8J 0G5`**
- **overview_url**: `https://ontariohealthathome.ca/` → **`https://ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant/`** (the page that actually evidences the HNHB catchment, the four offices and the Hamilton address — the sweep-era note on this row literally asks for this: *"confirm a direct HNHB regional contact page"*. It exists; here it is.)
- **contact_url**: `https://ontariohealthathome.ca/` → **`https://ontariohealthathome.ca/contact/`**
- **notes**, append verbatim: `Intake 1-833-515-1234, 7 days a week 365 days a year, auto-routed to the nearest office by calling location. 1-866-790-4642 ext. 3883 is the HNHB PATIENT RELATIONS (complaints) line, patientrelations@ontariohealthathome.ca — do not publish it as an intake number. Also: toll-free 1-800-810-0000, fax 1-866-655-6402, TTY 711. Four HNHB offices as of 2026-08-20: Hamilton, Niagara (St. Catharines), Haldimand-Norfolk/Brant (Brantford), Burlington.`
- **last_verified_date**: `2026-06-02` → **`2026-08-20`**
- **serves_municipalities**: unchanged — `Hamilton|Niagara|Haldimand|Norfolk|Brant|Burlington` is confirmed correct by the four published offices.

### Caveats a builder must not smooth over
- **The currency leg here is the weakest part of an otherwise airtight item.** `ontariohealthathome.ca` publishes no "date modified" on either page. What I have is a live site of current shape, with the current organisation name, serving regional forms with 2024 effective dates. That is enough to carry the phone correction — the correction is evidenced by the *label next to the number*, not by the page's age — but do **not** write "verified current as of a dated first-party artifact" in the row notes. Write the load date.
- **Do not delete `1-866-790-4642` from the record.** It is a correct number for a real purpose. Move it into notes as the patient-relations line. A caregiver who has already been failed by the system needs it.
- **A correction to the WORLD, not to us, worth carrying as a caveat**: the City of Hamilton's own Residential Care Facility page still publishes the retired organisation name "Home & Community Care Support Services — Hamilton, Niagara, Haldimand, Brant". A family searching for that name lands on a redirect at best. Do not repeat the legacy name in any Antonio row.
- **`healthcareathome.ca` legacy domain**: our row's note says it "redirects here". I did not re-test it today; the note is inherited, not re-verified. Either re-test it in the build or drop the claim.

---

# PART 2 — ASCY AND THE THREE PROVINCIAL EARLY-IDENTIFICATION PROGRAMMES

The single largest organisational gap in the sweep, and it verifies clean — but **not from the URLs
the pool cites**. That is the movement, and it is a build instruction, not a quibble.

## H094. Affiliated Services for Children and Youth (ASCY)

**Verdict: `BUILD-RESOURCE`.** One organisation row for ASCY as the MCCSS-designated lead agency for
three provincial early-identification programmes in Hamilton. Secondary: it is the parent of the
three programme rows below.

### Six tests
| test | result |
|---|---|
| entity | Affiliated Services for Children and Youth. **Corroborated on three independent, separately-dated Government of Ontario pages** that name ASCY as the delivery agency by region — not on ASCY's own say-so. |
| URLs | `https://ascy.ca/` **200 LOADED-OK** · `https://ascy.ca/contact/` **200 LOADED-OK** · `https://ascy.ca/families/blind-low-vision/blind-low-vision-early-intervention-program/` **200 LOADED-OK** · `https://ascy.ca/families/infant-hearing-program/` **200 LOADED-OK** · `https://ascy.ca/families/preschool-speech-language/early-words-preschool-speech-and-language-program/` **200 LOADED-OK** · `https://ascy.ca/intake/` **200 LOADED-OK** (a live multi-step referral form, real body) · `https://www.ontario.ca/page/infant-hearing-program` **200 LOADED-OK** · `https://www.ontario.ca/page/blind-low-vision-early-intervention-program` **200 LOADED-OK** · `https://www.ontario.ca/page/preschool-speech-and-language-program` **200 LOADED-OK** |
| catchment | see H095 — three different catchments, all quoted there |
| in-population | see the three programme entries |
| contact | Administrative Offices, **526 Upper Paradise Road, Unit A, Hamilton ON L9C 5E3**, **905-574-6876**, info@ascy.ca, Mon–Fri 08:30–16:30, closed statutory holidays |
| currency | **ontario.ca IHP page "Updated: July 13, 2026"**, naming ASCY. Two more dated ministry pages below. ASCY's own site carries only a `© 2025` footer. |

### Field-ready facts
- **name**: Affiliated Services for Children and Youth · **short_name**: ASCY
- **What it is, verbatim from ASCY's own About block**: > "Founded in 1994, ASCY is a non-profit agency funded through The City of Hamilton and The Ministry of Children, Community and Social Services and the County of Haldimand Norfolk."
- **Three published sites** (from `https://ascy.ca/contact/`, loaded today):
  - **Administrative Offices** — 526 Upper Paradise Road, Unit A, Hamilton ON L9C 5E3 · 905-574-6876 · info@ascy.ca
  - **Early Words Preschool Speech & Language (PSL)** — 1425 Cormorant Road, Suite 101, Ancaster ON L9G 4V5 · 905-381-2828 · waitlist status ext. 245 · fax 905-385-2778 · earlywrd@earlywords.ca
  - **Blind-Low Vision (BLV) and Central-South Infant Hearing (IHP)** — 26 Arrowsmith Road, Unit 1, Hamilton ON L8E 4H8 · 905-385-7927 ext. 221 · fax 905-385-3244
  - plus **Professional Resource Library – Hamilton**, 526 Upper Paradise Rd Unit A · 905-574-6017 · library@ascy.ca (professionals, not families — do not surface to a caregiver as a service)
- **interactions with rows we carry**: **526 Upper Paradise Road is also the address on our carried `loc_lynwood_charlton` row.** Same building. ASCY's own site names an "ASCY/Lynwood Partnership". Worth a cross-reference; do not let a builder treat it as a data error.
- **caveats a builder must not smooth over**:
  - **Only three mailto addresses exist on ASCY's contact page today**: `earlywrd@earlywords.ca`, `info@ascy.ca`, `library@ascy.ca`. The pool's `ihp@earlywords.ca` is **not published on the contact page as of 2026-08-20** — do not store it.
  - The pool's `905-385-7927 or 1-866-826-4327` toll-free pair is right, but the toll-free half comes from **ontario.ca**, not from ASCY's contact page. Source it there.
  - ASCY's own site has **no dated artifact** — the footer reads `© 2025`. All three currency legs are ministry pages. Say so in the row rather than implying ASCY's site is dated.

---

## H095. C15 — ASCY's three programmes have THREE DIFFERENT catchments

**Verdict: `BUILD-RESOURCE` companion fact (applies to H094 and to H096/IHP/BLV rows). Confirmed.**
**Moved from `SHIP` (unchanged verdict) — but the EVIDENCE moved, and the build instruction changes.**

**What moved: the catchments are NOT on the programme pages the pool cites.** I loaded all three
programme pages today. The BLV programme page and the Early Words programme page contain **no
catchment prose at all** — no "Niagara", no "Brant", no service-area statement of any kind. Storing
those two URLs as the catchment source would reproduce the uwhh failure shape: a live 200 that does
not evidence the fact built on it.

**Where the catchments actually live today, quoted.**

**Leg 1 — ASCY's own homepage `https://ascy.ca/`, the "About ASCY" block.** This is the only place
on ASCY's site that states all three catchments together, and it states them as an explicit
three-way split:
> "Central South Blind Low Vision Early Intervention Program, offered in **Hamilton, Niagara, Brant, and Haldimand Norfolk**"
> "Central South Infant Hearing Program, offered in **Hamilton, Niagara, Brant, and Haldimand Norfolk**"
> "Early Words Preschool Speech and Language Program, offered in **Hamilton**"
> "Professional Learning and Resources, with services offered in Hamilton and Haldimand Norfolk"

**Leg 2 — the IHP programme page**, which does carry its own catchment:
> "The Central South Infant Hearing Program (CSIHP) serves the **Brant, Haldimand-Norfolk, Hamilton and Niagara** communities. The Regional Infant Hearing Program Office is located in Hamilton. The Central South IHP is part of a provincial system of 12 Infant Hearing Programs."

**Leg 3 — the ASCY homepage Early Words card**, the only Hamilton-only statement on a programme card:
> "The Early Words (EW) Preschool Speech and Language Program provides support to **Hamilton families** with children from birth to school entry… Early Words is a collaboration between ASCY and Ron Joyce Children's Health Centre."

**Leg 4 — three separately-dated Government of Ontario agency tables, which corroborate the split
independently of ASCY.** Each ministry page lists delivery agencies under a regional heading:

| ministry page | heading over ASCY's entry | phone published | page date |
|---|---|---|---|
| `ontario.ca/page/blind-low-vision-early-intervention-program` | "**Hamilton, Niagara, Brant and Haldimand-Norfolk**" | 905-385-7927, toll-free 1-866-826-4327 | **Updated: October 15, 2025** |
| `ontario.ca/page/infant-hearing-program` | "**Hamilton, Niagara, Brant and Haldimand Norfolk**" | 905-385-7927, toll-free 1-866-826-4327 | **Updated: July 13, 2026** |
| `ontario.ca/page/preschool-speech-and-language-program` | "**Hamilton** Preschool Speech and Language" | 905-381-2828 ext. 224 | **Updated: January 20, 2026** |

The ministry's own heading for the PSL entry is the bare word **Hamilton**, where the other two read
four counties. Two independent publishers, agreeing, on a split. This is settled.

### Build instruction
- Store the **catchment source** as `https://ascy.ca/` (About block) for BLV and Early Words, and
  the IHP programme page for IHP — **not** the BLV or Early Words programme pages.
- Store each ministry page as the corroborating dated leg for its own programme.
- **Any row that gives all three programmes one service area is wrong on Early Words.** Early Words
  is **Hamilton only**. A Niagara or Brant family sent to Early Words is sent to the wrong door;
  the same family is correctly served by BLV and IHP.
- **Reproduce ASCY's typo, do not correct it silently, and do not quote it as prose**: the homepage
  IHP card's region label reads "Hamilton – Brant – Haldimand-**Norolk** – Niagara". Use the About
  block wording instead, which is spelled correctly.

---

## H096. Early Words Preschool Speech and Language Program

**Verdict: `BUILD-PROGRAM`.** Hamilton-only preschool speech and language, free, parent self-referral.
**Moved on the `earlywords.ca` finding — the domain is NOT dead, and the sweep's instruction needs
one correction to be safe.**

### THE DOMAIN FINDING, re-checked today as instructed
The pool recorded two independent transport-level failures on `earlywords.ca` with **no HTTP status
at all**, and concluded: *"the site is unreachable, the programme is live. Do not store the domain."*
**The conclusion is right; the premise is half wrong.** Tested today, three ways:

```
http://earlywords.ca/       → HTTP/1.1 302 Found · Location: http://ascy.ca/ → final 200 https://ascy.ca/
http://www.earlywords.ca/   → HTTP/1.1 302 Found · Location: http://ascy.ca/ → final 200 https://ascy.ca/
https://earlywords.ca/      → curl (35) LibreSSL SSL_connect: SSL_ERROR_SYSCALL — NO HTTP STATUS
dig earlywords.ca A         → 185.169.253.175   (ascy.ca A → 173.236.199.56 — different hosts)
dig earlywords.ca MX        → 0 earlywords-ca.mail.protection.outlook.com.
```

So: **the domain resolves, has a working HTTP listener that 302-redirects to ASCY, has a broken
HTTPS listener, and has a live Microsoft 365 mail exchanger.** The sweep's two failures were
almost certainly both HTTPS attempts — which is what a modern fetch tool tries first, and which
still fails today, exactly as recorded.

**Consequences for the build, and they differ from the pool's:**
1. **Still do not store `earlywords.ca` as a source URL.** Correct instruction, right conclusion —
   but the reason is *no working HTTPS*, not *the site is gone*. Write the real reason in the note,
   because the wrong reason will be re-litigated by the next freshness pass.
2. **`earlywrd@earlywords.ca` is safe to publish.** The domain has a live M365 MX record, and
   **ASCY itself publishes that mailto on its own contact page today**. The pool's advice to keep
   the email while dropping the site is correct and now positively evidenced, not just inferred.
3. **The 302 to `ascy.ca` is a fourth corroboration of the entity leg** — the programme's own legacy
   domain points at ASCY.
4. **Refresh trigger**: re-test `https://earlywords.ca/` (HTTPS specifically). If a cert appears,
   the domain becomes storable. Note in the row that the failure is TLS-layer.

### Six tests
| test | result |
|---|---|
| entity | Early Words PSL, delivered by ASCY with HHS-RJCHC. Corroborated on `ontario.ca/page/preschool-speech-and-language-program` (**Updated: January 20, 2026**), which lists "Hamilton Preschool Speech and Language / Affiliated Services for Children and Youth / Tel: 905-381-2828 ext. 224". |
| URLs | programme page **200 LOADED-OK** · `https://ascy.ca/intake/` **200 LOADED-OK** (live multi-step form, body confirmed) · `https://ascy.ca/contact/` **200 LOADED-OK** · `http://earlywords.ca/` **302 → ascy.ca**, `https://earlywords.ca/` **TLS failure, no HTTP status** |
| catchment | > "provides support to **Hamilton families** with children from birth to school entry" (`ascy.ca` homepage) + the ministry's bare heading "**Hamilton**" |
| in-population | The **hard age gate is on the intake form itself**, verbatim: > "Child's Date of Birth — **Child must be under 5 years of age.**" Programme-page scope, verbatim: > "Children with speech and language only needs are seen at Early Words." Ministry page carries the referral-concern framing. **NB the pool's quote "You can register for the program if you have concerns about your child's speech or language development…" is NOT on ASCY's programme page today** — I searched all six ASCY pages. Source it from ontario.ca or drop it. |
| contact | 1425 Cormorant Road, Suite 101, Ancaster ON L9G 4V5 · **905-381-2828** · waitlist status **ext. 245** · ministry publishes **ext. 224** for referrals · fax 905-385-2778 · earlywrd@earlywords.ca |
| currency | `ontario.ca` PSL page **Updated: January 20, 2026**, naming ASCY and the ext. 224 line |

### Field-ready facts
- **cost**: free. Verbatim on the programme page: > "Funded by the Government of Ontario."
- **also in French**, verbatim: > "Assessment and intervention is also available in French."
- **route**: parent self-referral. `https://ascy.ca/intake/` is a live 4-step form (Child Information → Family Information → Medical Information → General Information). Or phone 905-381-2828 ext. 224; ext. 245 for waitlist status only.
- **discharge rule, verbatim and worth carrying** — families ask what happens at school entry: > "Children are discharged from Early Words when they have reached age-appropriate skills, transitioned to school, moved to another community or at the family's request." And: > "Preschool Speech and Language services and those offered by your School Board are coordinated to make the transition from preschool to school-based services as easy as possible."
- **a real service families miss**, verbatim: > "Ask A Professional Drop-In – Drop-ins are scheduled once monthly at EarlyON Centres throughout Hamilton. There is a Speech-Language Pathologist and an Early Childhood Resource Consultant available to answer questions you may have about communication and other areas of development."
- **onward referrals the SLP can make**, verbatim: > "These may include: RJCHC, **Contact Hamilton**, a hearing assessment or other community resources." — Contact Hamilton is our carried `loc_contact_hamilton`. Wire the interaction.

---

## H097. The Early Words vs RJCHC routing rule

**Verdict: `BUILD-PROGRAM` companion / `DEPTH-EDIT loc_rjchc`.** Attach to the Early Words row AND
to our carried Ron Joyce row. Confirmed verbatim on ASCY's live programme page today:

> "Children with speech and language only needs are seen at Early Words."
> "Children with additional rehabilitation needs, including behavioural, developmental, or those
> with a suspected or confirmed diagnosis of autism, cerebral palsy or other diagnosis are seen at
> RJCHC. Please contact **905-521-7950**."

The pool called this the most operationally useful sentence in the CMSM modality and I agree: it
decides which door a family knocks on, and the wrong door costs months on the wrong waitlist. Both
halves are still on the page as of 2026-08-20.

**Caveat**: `905-521-7950` is a *different* RJCHC extension from the `905-521-2100` main line on our
carried `loc_rjchc` row. Carry both; do not reconcile them.

---

# PART 3 — THE TWO FRENCH SCHOOL BOARDS (H232)

## H232. Conseil scolaire catholique MonAvenir + Conseil scolaire Viamonde — the re-verification gap

**Verdict: `CORRECTION-EDIT loc_cscmonavenir_specialed` AND `CORRECTION-EDIT loc_csviamonde_specialed`.**
**Moved from `NEEDS-VERIFICATION` → two corrections. Settled — with replacement URLs for both, so no
fact has to be dropped.**

**And the bigger movement: the critic cleared Viamonde, and Viamonde does not clear.** The critic
checked Viamonde for `PEI`, found it, and wrote "ROW STANDS". PEI is indeed there. **`CIPR` is not —
zero occurrences on the page today.** Our `loc_csviamonde_specialed` row states "CIPR=IPRC". Viamonde
has the *same failure shape as MonAvenir*, one fact down, and it was missed because the check stopped
at the first fact that passed. Both boards got zero finder attention in the sweep; the critic's
partial pass is the only reason one of them looked safe.

### MonAvenir — what the live page does and does not evidence

`https://cscmonavenir.ca/service-education-specialisee/` — **200 LOADED-OK today** (79,473 bytes;
403s WebFetch, UA-spoofed curl clears it — a header fix, not a bot-check defeat). Current: the nav
carries "Thème pastoral 2025-2026" and "Cours d'été 2026".

Grepped the raw HTML for our row's three sourced facts:

| our row's fact | on the page today? |
|---|---|
| CIPR | **absent — 0 occurrences** |
| PEI | **absent — 0 occurrences** |
| "Classe de préparation à la vie" | **absent — 0 occurrences** |

Three for three. The critic's finding is confirmed exactly.

**What the page DOES evidence now** (all new, all worth keeping):
> "Ces services spécialisés, qui font l'objet d'une recommandation par l'équipe ressource de l'école, sont confidentiels, **gratuits**, et sont assurés par un personnel d'expérience, compétent et qualifié."

Disability list, verbatim: "Cécité ou basse vision · Trouble du spectre autistique · Trouble de
comportement · Déficience intellectuelle · Difficulté d'apprentissage · Handicap de développement ·
Handicap physique · Surdité/surdité partielle".

And: > "le Conseil compte **24 classes distinctes**, soit dix classes d'apprentissage alternatif au palier élémentaire et quatorze classes d'apprentissage alternatif au palier secondaire."

### The re-anchor — and the rename nobody caught

The three missing facts have not been deleted; they moved into two PDFs **linked from that same live
page**, and one of them carries the rename in its own filename:

**`https://cscmonavenir.ca/wp-content/uploads/2025/04/guide-see-cpv-CAA-2025.pdf`** —
**200, application/pdf, 356,729 bytes, 5 pages, LOADED AND READ today.** Link text on the live page:
"Classe d'apprentissage alternatif - CAA".

> **The filename is `guide-see-cpv-CAA-2025.pdf`. `cpv` → `CAA`.**
> **"Classe de préparation à la vie" (CPV) has been renamed "Classe d'apprentissage alternatif" (CAA).**

MonAvenir kept the old slug in the upload path and changed the programme name in the document. Our
row publishes the retired name. That is the correction.

This 5-page PDF single-handedly re-anchors **all three** of the row's facts:

1. **CIPR**, verbatim: > "Pour être admis dans une telle classe, les élèves sont référés à un **Comité d'intervention, de placement et de révision (CIPR)** et suivent le processus déterminé par le conseil scolaire."
2. **The renamed class**, title page verbatim: > "**CLASSE D'APPRENTISSAGE ALTERNATIF (CAA)** — ÉLÉMENTAIRE ET SECONDAIRE"
3. **The Hamilton contact**, verbatim on the last page: > "COORDONNÉES DU SERVICE DE L'ÉDUCATION SPÉCIALISÉE / Service de l'éducation spécialisée / Conseil scolaire catholique MonAvenir / **52, rue Pearl sud, Hamilton ON L8P 3W8** / Tél. : **905-524-2503 ou 1-877-646-9091** / Téléc. : 905-524-1567"

**`https://cscmonavenir.ca/wp-content/uploads/2026/05/Guide-des-programmes-et-services-en-ES-2025-2026.pdf`** —
**200, application/pdf, 451,762 bytes, 32 pages, LOADED AND READ today.** This is the PEI anchor and
the better overall replacement URL: **CIPR ×69, PEI ×20**. Its table of contents, verbatim:
> "5. **Plan d'enseignement individualisé (PEI)** · Éléments du PEI · Consultation lors de l'élaboration du PEI"
> "6. Rôle du **Comité d'identification, de placement et de révision (CIPR)** · CIPR-ÉCOLE · CIPR-CONSEIL · Qui peut participer aux réunions du CIPR? …"
> "7. **Vous n'êtes pas d'accord avec la décision du CIPR?** · Étapes du processus d'appel"

It repeats the same Hamilton address and phones on its back page.

**⚠ The two MonAvenir documents disagree with each other on what the I in CIPR stands for.** The CAA
leaflet says "Comité d'**intervention**, de placement et de révision"; the 2025-2026 Guide says
"Comité d'**identification**, de placement et de révision" (×69, and it is the document with the
dedicated CIPR chapter). Ontario's official French term is **identification**. Use *identification*;
do not average, and do not quote the leaflet's version as the board's term.

### CORRECTION-EDIT `loc_cscmonavenir_specialed` — apply exactly this
- **plain_language_summary**: replace "**Classe de préparation à la vie**" with "**classe d'apprentissage alternatif (CAA)**". Retired name → current name.
- **notes**: replace "offers Classe de preparation a la vie (CPV) for ASD/intellectual/developmental disability" with: `Offers the classe d'apprentissage alternatif (CAA), formerly 'classe de preparation a la vie' (CPV) — renamed; the board's own leaflet filename guide-see-cpv-CAA-2025.pdf records the change. 24 classes distinctes board-wide (10 elementary, 14 secondary). Placement is via CIPR only.`
- **address**: `Hamilton satellite: 52 rue Pearl Sud, Hamilton, ON L8P 3W8 (head office Toronto)` → **`Service de l'education specialisee: 52 rue Pearl Sud, Hamilton, ON L8P 3W8`**. **This is not a satellite.** Both first-party special-education documents publish 52 rue Pearl Sud, Hamilton as *the* address of the Service de l'éducation spécialisée. For special education specifically, Hamilton is the service's own published address, not an outpost of Toronto. Calling it a satellite understates the row and sends a Hamilton family looking for Toronto.
- **phone**: `905-524-2503` — **confirmed correct**, published twice today. **Add toll-free `1-877-646-9091`** (we do not carry it) and fax `905-524-1567`.
- **overview_url**: keep `https://cscmonavenir.ca/service-education-specialisee/` (it is live, current and is the parent that links everything).
- **ADD an intake/document URL**: **`https://cscmonavenir.ca/wp-content/uploads/2026/05/Guide-des-programmes-et-services-en-ES-2025-2026.pdf`** — this is the URL that actually evidences CIPR and PEI, and it carries the appeal process.
- **last_verified_date**: `2026-06-02` → **`2026-08-20`**
- **currency**: dated first-party artifacts now on file — "Rapport annuel de l'éducation spécialisée **2025-2026**" at `/wp-content/uploads/2026/06/Rapport-ES-complet-2026-CONSEIL-FINALE-JUIN-2026.pdf` (**200, 12.1 MB**, upload path 2026/06) and the 2025-2026 Guide (upload path 2026/05).
- **route caveat to add**: MonAvenir special-ed services are **not parent-initiated**: > "qui font l'objet d'une recommandation par l'équipe ressource de l'école". Parents go through the school's resource team. A CIPR placement caps mainstream integration: > "une intégration partielle en classe ordinaire (jusqu'à un maximum de **49 % de la journée scolaire**)."

### CORRECTION-EDIT `loc_csviamonde_specialed` — the one the critic cleared

`https://csviamonde.ca/services/enfance-en-difficulte` — **200 LOADED-OK today** (108,050 bytes).
The URL our row stores is the right one (the `/nos-services/education-speciale/` slug 301s to an
`http://` URL that fetch tools will not follow). But the page has been **renamed and restructured**:

| our row's fact | on the page today? |
|---|---|
| PEI | **present** — but only as a link label pointing at **ontario.ca**, not at Viamonde content: > "des **plans d'enseignement individualisés (PEI)**" → `https://www.ontario.ca/fr/page/plans-denseignement-individualise` |
| CIPR | **ABSENT — 0 occurrences.** The critic did not check this. |
| "CCED=SEAC" | the committee is **renamed**: the page now calls it "**Comité consultatif pour les élèves ayant des besoins particuliers en éducation spécialisée**" in the body and "Comité consultatif pour l'enfance en difficulté" in the intro — **both names on the same page**. The board is mid-rename. |
| "current 2025-26 plan" | **stale** — the page links "**Plan annuel 2026-2027**". |

Page title today: **"Besoins particuliers en éducation spécialisée"**, filed under "Carrefours
thématiques". "Enfance en difficulté" survives in the URL and in one body phrase.

**The re-anchor**: **`https://csviamonde.ca/fileadmin/Plan_annuel_de_l_Education_specialisee_CSViamonde_2026_v2.pdf`**
— **200, application/pdf, 5,605,728 bytes, 104 pages, LOADED AND READ today.** **CIPR ×59 · PEI ×49 ·
"2026-2027" ×107.** A dated first-party artifact that evidences both facts abundantly. Also loaded:
`https://csviamonde.ca/fileadmin/viamonde/Administration/CSVimonde_235184_Guide_des_parents_Education_de_l_enfance_en_difficulte_Full_Version_SinglePages.pdf`
— **200, 1,486,900 bytes, 43 pages** (CIPR ×39, PEI ×31), but it is **undated** and its filename still
uses the retired "enfance en difficulté" wording — use the Plan annuel as the anchor, the Guide as a
secondary.

Apply:
- **notes**: `CIPR=IPRC, PEI=IEP, CCED=SEAC; current 2025-26 plan` → `CIPR=IPRC, PEI=IEP. Board is mid-rename: the special-education page is now titled 'Besoins particuliers en education specialisee' and the committee is called both 'Comite consultatif pour les eleves ayant des besoins particuliers en education specialisee' and 'Comite consultatif pour l'enfance en difficulte' on the same page. Current plan is the Plan annuel 2026-2027. CIPR is NOT on the landing page — it is evidenced in the Plan annuel PDF.`
- **ADD a document URL**: `https://csviamonde.ca/fileadmin/Plan_annuel_de_l_Education_specialisee_CSViamonde_2026_v2.pdf`
- **last_verified_date**: `2026-06-02` → **`2026-08-20`**
- **A Hamilton-specific fact worth carrying** (from the Plan annuel, p. varies), verbatim: > "Depuis septembre 2022, le programme Le Passage a été transformé en un service itinérant fourni par une conseillère pédagogique en comportement et une conseillère en comportement aux écoles des régions de **Hamilton**, Cambridge, Barrie et toute autre région non desservie par les programmes EST (Éducation pour les soins et traitements) existantes" — and it is run "en collaboration avec le Conseil scolaire catholique MonAvenir. **En 2025-2026, cinq élèves ont bénéficié du programme.**" Viamonde's Hamilton behaviour support is *itinerant*, shared with MonAvenir, and served five students last year. That is the honest scale, and a caregiver should be told it before they count on it.

### The standing lesson
Both boards are live 200s that stopped evidencing the rows built on them, and **the check that
cleared one of them stopped at the first passing fact**. A URL re-verification that greps for one
of a row's facts is not a re-verification. Grep for **every** fact the row sources to that URL, and
treat a partial hit as a fail.

---

# PART 4 — THE HOSPITAL LAYER (Hamilton Health Sciences / RJCHC)

## A method note that governs this whole cluster: the currency claim in the pool is wrong

The pool repeatedly cites **"HHS sitemap lastmod 2026-08-17"** as the currency artifact for H099, H122
and H123. That is the lastmod of the **sitemap index**, not of the pages. I pulled
`https://www.hamiltonhealthsciences.ca/sitemap.xml` (**200**) and then
`https://www.hamiltonhealthsciences.ca/page-sitemap.xml` (**200, 542 URLs**) today and read the
**per-URL `<lastmod>`**. They are much older and they vary:

| page | per-URL `<lastmod>` |
|---|---|
| `/mcmaster-childrens-hospital/areas-of-care/mental-health/day-treatment` | **2026-08-14** |
| `/mcmaster-childrens-hospital/areas-of-care/developmental-pediatrics-and-rehabilitation/infant-parent-program` | **2026-04-17** |
| `/mcmaster-childrens-hospital/areas-of-care/autism-program` | **2026-03-27** |
| `/mcmaster-childrens-hospital/areas-of-care/autism-program/asd-diagnostic-hub` | 2026-03-11 |
| `/mcmaster-childrens-hospital/areas-of-care/developmental-pediatrics-and-rehabilitation/technology-access-clinic` | 2025-12-16 |
| `/mcmaster-childrens-hospital/areas-of-care/services/audiology-clinic` | 2025-11-18 |
| `/mcmaster-childrens-hospital/areas-of-care/developmental-pediatrics-and-rehabilitation/smartstart-hub` | 2025-10-29 |
| `/mcmaster-childrens-hospital/areas-of-care/developmental-pediatrics-and-rehabilitation/school-based-rehabilitation-services` | **2025-01-15** |
| `/mcmaster-childrens-hospital/areas-of-care/developmental-pediatrics-and-rehabilitation/childrens-developmental-rehabilitation-program` | **2025-01-15** |
| `/areas-of-care/rehabilitation/outpatient/adult-complex-wheelchair-and-seating-clinic` | **2025-01-15** |
| `/mcmaster-childrens-hospital/areas-of-care/mental-health/outpatient-clinic` | **2025-01-15** |
| `/about-us/.../ron-joyce-childrens-health-centre` | **NOT IN THE PAGE SITEMAP** |

**Four pages share `2025-01-15`**, which reads as a bulk site-migration timestamp rather than a content
review. Treat 2025-01-15 as "not independently dated" and lean on other artifacts for those four.

**A second structural find, free from the sitemap: several of these clinics have DUPLICATE pages on an
adult-side path.** `/areas-of-care/medicine-and-complex-care/clinics/technology-access-clinic`
(lastmod 2025-11-25) and `/areas-of-care/medicine-and-complex-care/clinics/audiology-clinic`
(2025-05-22) exist alongside the McMaster children's-hospital paths, plus provider-facing copies under
`/healthcare-providers/information-about-pediatrics/`. This corroborates structurally that TAC and
Audiology are **not paediatric-only**. Build instruction: store the McMaster path (it is the
family-facing one and the fresher of each pair) and note the duplicate exists.

---

## H098. SmartStart Hub — Hamilton

**Verdict: `BUILD-PROGRAM`.** Hamilton's designated front door for any developmental concern.

| test | result |
|---|---|
| entity | HHS Developmental Rehabilitation Program, self-designated on its own page, against a provincial programme it points to on `ontario.ca` |
| URLs | `.../developmental-pediatrics-and-rehabilitation/smartstart-hub/` **200 LOADED-OK** · pool's `ontario.ca/page/smartstart-hubs` — **the live page points to `www.ontario.ca/page/childrens-rehabilitation-services` instead**, so store that, not the 404 slug |
| catchment | > "Our **Developmental Rehabilitation Program** is proud to serve as the **SmartStart Hub for Hamilton**." and > "In Hamilton, we're here to support you and your family in getting the help you need." |
| in-population | > "SmartStart Hubs serve children and youth from birth until the age of 19, or up to age 21 if they are in school and living in Ontario." Trigger, verbatim: > "Do you have concerns about your child's development? Are you unsure what your child's developmental support needs are? Are you unsure what services to seek or how to access them?" **No diagnosis gate is stated.** |
| contact | > "To connect to the SmartStart Hub, contact our Intake Office: **905-521-2100 ext. 77950**" · RJCHC, 325 Wellington St N |
| currency | per-URL sitemap lastmod **2025-10-29** |

**Field-ready facts**
- **route**: **families can self-refer** — the page publishes both a "Professional Referral Form" and a "Family Referral Form".
- **cost**: **STILL NOT STATED on the page.** The pool flagged this and the page does not resolve it. Do **not** write "free". → **PHONE on the cost field only**: 905-521-2100 ext. 77950, ask "Is there any charge to a family for SmartStart Hub intake?"
- **caveat**: `ext. 77950` is shared with School Based Rehabilitation Services and the Children's Developmental Rehabilitation Program — it is the Developmental Rehabilitation **intake** line, not a SmartStart-specific number. Don't imply a dedicated line.

---

## H099. School Based Rehabilitation Services (RJCHC)

**Verdict: `BUILD-PROGRAM`, with the age of the page stated in the row.**
**Moved on currency** — the pool graded this MEDIUM-HIGH on "still true in 2026" and leaned on a
sitemap date that turns out not to exist for this page.

**The 2020 prose is still there, word for word, today:**
> "**Beginning in January 2020**, McMaster Children's Hospital – Ron Joyce Children's Health Centre
> staff **will commence delivery** of School-Based Rehabilitation Services (SBRS) in publically
> funded schools (Hamilton-Wentworth District School Board, Hamilton-Wentworth Catholic District
> School Board, Conseil Scolaire De District and the Conseil Scolaire De District Catholique
> Centre-Sud.)" *(HHS's own typo "publically" reproduced, not corrected)*

Per-URL sitemap lastmod is **2025-01-15**, shared with three other pages — a migration date, not a
review. So the honest currency position is: **a six-year-old announcement on a page whose only
timestamp is a bulk migration.** What *does* read as maintained is the FAQ block, which is
present-tense and describes a running service:
> "All new referrals for School Based Rehabilitation Services **will continue to be done** by the
> child's home school through the Intake team at RJCHC. Please talk to your child's teacher or
> principal about referrals."

Ship it — the service plainly runs — but write the caveat into the row rather than implying a fresh
page.

| test | result |
|---|---|
| entity | HHS / MCH-RJCHC, page live today |
| URLs | `.../school-based-rehabilitation-services/` **200 LOADED-OK** (122,046 bytes) |
| catchment | the four named boards, quoted above |
| in-population | > "provides access to occupational therapy, physiotherapy, and speech-language pathology services for **students with rehabilitation/habilitation needs**. These services are provided in-school help students attend school, participate in school routines, and receive instruction in publicly funded education settings." *(the "provided in-school help" grammar is the page's own)* |
| contact | **905-521-2100 ext. 77950**, fax **905-577-8029**, RJCHC 325 Wellington St N · hours: **Mon & Fri 08:00–18:00, Tue/Wed/Thu 08:00–19:30** |
| currency | weak — see above |

**⚠ A cross-link the pool missed, and it lands on my own H232 work.** HHS names the two French boards
by **retired names**: "Conseil Scolaire De District Catholique Centre-Sud" was renamed
**Conseil scolaire catholique MonAvenir** in 2017, and "Conseil Scolaire De District" is a truncation
of **Conseil scolaire Viamonde**. A builder must map them to the current names — which are exactly the
two rows I correct in Part 3 — and must **not** publish HHS's board names to a family.

**Field-ready facts**
- **NOT self-referable.** The school refers, not the parent. This is the single most important routing
  fact on the row.
- **cost**: not stated. Do not write "free".
- **THE DECISION-CHANGING SPLIT, and it is confirmed from both sides today.** Therapy in schools is
  split **by school type**:
  - **Publicly funded school** → OT/PT/SLP comes from **SBRS at RJCHC**. Ontario Health atHome's own
    page says so, verbatim: > "Therapy services are not offered through Ontario Health atHome. If you are looking for school-based therapy services in public schools, you can find the information through the provincial Children's Treatment Centres." In public schools OH atHome delivers only **Nursing · Diet and nutrition counseling · Information and referral services · Coordination of services**.
  - **Private school or home schooling** → OH atHome **does** deliver Occupational therapy, Physiotherapy, Speech and language therapy, plus Nursing, dietetics, and **Personal support services**.
  - So the route for the same child's OT depends on whether the school is publicly funded. See H100.

---

## H100. Ontario Health atHome — School Health Support Services

**Verdict: `BUILD-PROGRAM`.** The necessary companion to H099. Every quote below re-read today on
`https://ontariohealthathome.ca/community-care/school-supports/school-support-services/` (**200 LOADED-OK**).

| test | result |
|---|---|
| entity | Ontario Health atHome, current organisation name |
| URLs | school-support-services page **200 LOADED-OK** (102,037 bytes) |
| catchment | delivered through the HNHB region and its Hamilton office (211 Pritchard Road Unit 1) — see H126. Page-level scope is provincial, with one carve-out it publishes itself: > "For information about school support services in the Champlain area, please visit Children's Hospital of Eastern Ontario" |
| in-population | identical three-part test for public and private school, verbatim: > "Has a valid Ontario health card · Is registered as a student at a school as defined under the Education Act · **Would experience a significant disruption in school attendance, instruction or participation without the support of this program**". Home schooling adds: > "Has a valid letter of satisfactory instruction from their local school or local school board." |
| contact | **1-833-515-1234** — published on this page too, which is a **third independent corroboration** of the H126 correction |
| currency | live page on the current site; no date-modified published (same weakness as H126) |

**Field-ready facts**
- **The priority rule, confirmed on the page today** — verbatim: > "These supports are provided on a priority-needs basis and children with complex needs requiring assistance in order to safely attend school are the top priority. A care coordinator will assess the student's needs and create a supportive care plan for the individual."
- **The referral gate, and note it applies to PRIVATE school too** — the page uses identical wording for public and private: > "A referral from the student's school principal or special education representative is required. Parents may contact either the school or Ontario Health atHome to begin the process. **Eligible services will not be initiated until a referral is received from the school** and an assessment and care plan have been completed by a care coordinator."
- **Home schooling is the ONLY direct-referral route**, verbatim: > "Parents and families can refer directly to Ontario Health atHome. Please contact 1-833-515-1234 for more information."
- **The service menus differ by school type** — carry all three lists separately, they are the whole point of the row:
  - Public: Nursing · Diet and nutrition counseling · Information and referral services · Coordination of services
  - Private: Nursing · **Occupational therapy · Physiotherapy · Speech and language therapy** · Diet and nutrition counseling · Information and referral · Coordination of services · **Personal support services**
  - Home school: same as private
- **"Private school" is defined on the page**: > "Schools that do not receive public funding such as Montessori, faith-based schools, etc."

---

## H101. Technology Access Clinic (RJCHC) — ADP AAC authorizer

**Verdict: `BUILD-PROGRAM`.** AAC was a named gap axis and this is the door.
**Moved: the page has been substantially rewritten since the sweep** — the eligibility structure is
richer than the pool captured, and there is a "you will not be turned away" path the pool missed.

| test | result |
|---|---|
| entity | HHS. **Corroborated on a dated ministry registry** (below) — a genuinely independent leg. |
| URLs | `.../developmental-pediatrics-and-rehabilitation/technology-access-clinic/` **200 LOADED-OK** (133,292 bytes) · duplicate adult-path page exists at `/areas-of-care/medicine-and-complex-care/clinics/technology-access-clinic` |
| catchment | > "TAC serves residents of the **Greater Hamilton Area, Brant and Haldimand-Norfolk Counties** as well as **adults who live in Burlington**." (note the asymmetry — Burlington is adults-only) |
| in-population | > "provides augmentative and alternative communication (AAC) services for children and adults whose speech does not meet their face-to-face communication needs. TAC also serves children and adults whose handwriting does not meet their written communication needs **due to a physical disability**." |
| contact | RJCHC, 325 Wellington St N, **Level 2** · **905-521-2100 ext. 77833** · fax 905-521-4964 · **tacinfo@hhsc.ca** · Mon–Fri **07:30–17:30** · appointment changes 905-521-2100 ext. 44446 |
| currency | per-URL sitemap lastmod **2025-12-16**; independently corroborated by `communication_aids_vendors_en_march_2026.csv`, resource `last_modified 2026-03-25` |

### THE MONEY TRAP — still on the page, still stated twice, quote it verbatim
> "**If you purchase a communication device (including an iPad with a communication app) before your
> TAC assessment, you will not be able to receive reimbursement for it through the Assistive Devices
> Program (ADP).** ADP requires that an individualized assessment is completed to determine the most
> appropriate technology and vocabulary layout in order to access funding for a communication aid.
> Your TAC clinician may recommend something different than the device you have purchased prior to
> coming to our clinic. **TAC can only recommend funding for communication systems approved by ADP.**"

Surfacing that unasked is precisely the product's value. Attach it to the row and to any ADP row.

### The hard gate, verbatim (pediatric face-to-face pathway)
> "**Current (not future) unmet home or community communication needs (not only school)** PLUS ONE of
> the following: Non-speaking or limited speech but independently communicates using at least 10
> symbols (e.g. pictures, signs) across 3 topics (e.g. food, people, shows, toys) with 2 people ·
> Speaking but speech is rarely understood due to a speech sound disorder. Their understanding of
> language is good (mild receptive language impairment or better). · Physical or visual impairment(s)
> that limit their ability to use a communication aid"

**A school-only communication need does NOT qualify.** The re-open pathway repeats it: > "The goal must be related to client functioning at home/community and **cannot be exclusively at school**."

### ⚠ The fact the pool missed, and it changes the answer a caregiver gets
Children who fail the readiness criteria are **not turned away**:
> "Children who do not meet these criteria will be offered **a workshop for caregivers and up to 3
> virtual or in-person clinic follow ups**. Once this service is complete, the child will be
> discharged for home practice. They can be **referred to TAC again if they later meet the criteria**."

So "you don't qualify yet" has a concrete next step and a re-entry route. A row that carries only the
gate would tell a family the door is shut when it is not.

**Field-ready facts**
- **route**: > "TAC accepts referrals from **parents or caregivers**, clinicians and physicians" — parents can self-refer. Five named referral forms: Face-to-Face, Written, Face-to-Face AND Written, Consultation, Re-Open.
- **adult pathway** (distinct eligibility, worth its own line): > "Their spoken communication is unreliable, insufficient, or not well understood by others · **They anticipate a decline in speech due to progression of illness (could include voice messaging/voice banking)**"
- **written-communication pathway** requires a **long-term physical disability**, a need lasting **"six (6) months or longer"**, regular ongoing needs **at home**, and literacy skills — with an explicit extension for **children under six** with severe physical limitations who recognise some letters and have sight words.
- **funding routes named on the page**: ADP (partial, "client co-payment is often required"), **ACSD**, **ODSP**, extended benefits, Ontario Federation of Cerebral Palsy, Ontario Autism Program, ALS Canada. ACSD and ODSP are carried rows — wire the interactions.
- **a caveat with teeth**: > "Depending on length of time since original prescription, the client may not be immediately eligible to access Assistive Devices Program (ADP) funding" — replacement is not automatic.

---

## H102. Children's Developmental Rehabilitation Program (RJCHC)

**Verdict: `BUILD-PROGRAM`.**

| test | result |
|---|---|
| entity | HHS / MCH-RJCHC |
| URLs | `.../childrens-developmental-rehabilitation-program/` **200 LOADED-OK** (127,721 bytes) |
| catchment | > "provides services to children and youth from birth to 19 years old who experience functional limitations due to neurological or developmental issues **in the Greater Hamilton Area**" |
| in-population | same sentence — "functional limitations due to neurological or developmental issues" |
| contact | **905-521-2100 ext. 77950** · Therapeutic Recreationist **ext. 74482** · RJCHC 325 Wellington St N |
| currency | per-URL sitemap lastmod **2025-01-15** (bulk-migration date, treat as undated). The page also carries a stale item: a "**Community Camps 2019**" link. |

**Field-ready facts**
- **cost**: still not stated. Do not write "free". Fold into the same PHONE call as H098.
- **the service list is unusually concrete and worth carrying**: balance bike training · choir · climbing wall, scootering and magic group · constraint therapy · feeding programs · Motion Lab · **Moving on Teen Independence Program** · Occupational Therapy groups (early hands) · pressure mapping · Recreational Therapy – learn to skate · serial casting · splinting · social thinking groups · speech groups · Youth Advisory Committee · **24-hour postural care**
- **⚠ INTERACTIONS WITH ROWS WE ALREADY CARRY — the pool caught none of these.** The page's Recreation block routes families to funding we already hold or should:
  > "**City of Hamilton Recreation Fee Assistance Program**: Acts as a broker for families who require assistance to financially access recreation programs in the community – **Up to $100** (sports, music, art or dance). Contact **Pat Mitchell: 905-546-2424 ext 4569**"
  That is our carried **`prog_hamilton_rap`**, with a named contact and extension we do not carry.
  > "**Recreational Choices Program through Easter Seals**: Easter Seals will pay **up to $250 per child** registered to attend a recreational summer program. **Application must be received by July 1st each year.**"
  A hard annual deadline, currently uncarried.
  Also: **Jump Start (Canadian Tire)** via "**Warren Oda (City of Hamilton) 905-546-2424 ext. 1395**", **KidSport**, **Hamilton Accessible Sports Council (HASC)**, Ontario Wheelchair Sports Association, **Hamilton Paracycling Training Program (free)**, and Community Living Hamilton's Cool Teen Summer Activities (ages 12–17) — Community Living Hamilton is our carried `loc_community_living_hamilton`.

---

## H103. Infant-Parent Program (RJCHC) — Hamilton's ICDP

**Verdict: `BUILD-PROGRAM`.** Ship the ICDP designation, per the gap-filler's instruction — it is
stated, just not on the hospital's page.

| test | result |
|---|---|
| entity | HHS page is titled only "Infant-Parent Program" and never uses the provincial name. The designation is external. |
| URLs | `.../infant-parent-program/` **200 LOADED-OK** (128,504 bytes) |
| catchment | **NOT stated on the HHS page.** Carried from the OAICD member directory listing "Infant-Parent Program Hamilton" as the Hamilton member. |
| in-population | HHS page: > "The Infant-Parent Program provides a variety of services to children **0-30 months old** and their families." That is scope, not an eligibility test — there is no disability or diagnosis criterion on the HHS page. |
| contact | **905-521-2100 ext. 77406** · **ipp@hhsc.ca** · fax 905-521-7953 · RJCHC 325 Wellington St N, Level 2 |
| currency | **strong, and better than the sitemap.** The page publishes **future-dated 2026 workshop sessions**: "Wednesday, **July 15, 2026**", "8 weekly sessions … on Fridays beginning on **September 11 through to October 30, 2026**", "Wednesday afternoons, **September 16 & 23, 2026**". Per-URL sitemap lastmod **2026-04-17**. |

**Field-ready facts**
- **route**: self-referral. Verbatim: > "Please fill out the **Family Referral Form** and fax (or deliver) it to Ron Joyce Children's Health Centre. **You are able to fill out this form as a parent/caregiver.**" Workshops need no referral at all — call ext. 77406 or register online.
- **services**: virtual and in-person parenting groups/workshops · **in-home sessions** · developmental assessments/screenings (Ages & Stages Questionnaires) · speech-language consultation · information and referral. Team: infant-parent specialists, a psychometrist, a psychologist, an SLP.
- **the practical detail that decides whether a caregiver can attend**, verbatim: > "Our in-person workshops include **prizes, transportation assistance & limited on-site childcare**."
- **named workshops** (with their own eligibility bands — note Circle of Security reaches to age 6, wider than the programme's 0–30 months): "Ready, Set, Smile!" (60-min virtual) · "**Circle of Security Parenting Group**" — 8 sessions, "for moms, dads and, caregivers of children **up to 6 years of age**" · "Treasuring Your Toddler, Taming Their Tantrums" (virtual and in-person two-parters)
- **⚠ THE AGE DISCREPANCY IS REAL AND MUST NOT BE AVERAGED.** HHS says **0–30 months**; the provincial/OAICD band for Infant & Child Development Programs is **birth to school entry**. And HHS's own Circle of Security workshop runs to age 6. No source reconciles them. Carry 0–30 months as the local intake band, note the provincial band, and note the workshop exception. Do not split the difference.

---

## H108 / H109 / H110. The three OAP local streams

**All three live on ONE page**: `.../mcmaster-childrens-hospital/areas-of-care/autism-program/`
**200 LOADED-OK** (169,381 bytes), per-URL sitemap lastmod **2026-03-27**. **AccessOAP is still named
as administrator today.** We already carry `loc_mch_autism_program` as the delivery agency.

**Verdicts: H108 `BUILD-PROGRAM` · H109 `BUILD-PROGRAM` · H110 `BUILD-PROGRAM`**, each with its own
eligibility and its own extension, plus **`DEPTH-EDIT loc_mch_autism_program`** to hang the streams
off the carried org row. Three rows, not one: each has a different age band, a different route and a
different exclusion, and a family sent to the wrong one waits for nothing.

**Currency artifact for the whole cluster, and it is first-party and dated:** the page publishes the
> "McMaster Children's Hospital **Autism Program Spring/Summer 2026 Service Guide**".

**Org-level facts, verbatim, that apply to all three:**
> "We serve families in **Hamilton, Burlington, Oakville, Brantford, Niagara, and surrounding areas**.
> Our services are available to autistic children and youth **up to the age of 18, with some services
> available for young adults up to age 21**."
> "Prior to accessing Autism services at McMaster Children's Hospital, children must receive an Autism
> Spectrum Disorder (ASD) diagnosis."
> "McMaster Children's Hospital serves as the **ASD Diagnostic Hub lead for the provincial West Region**."

### H108 — Entry to School (ETS)
- **catchment**: > "in the **Hamilton, Niagara, Brant, Haldimand-Norfolk, and Six Nations of the Grand River** areas"
- **eligibility, verbatim**: > "Be registered with the Ontario Autism Program · **Have received an invitation letter for this service from AccessOAP** · Be between **3-6 years old as of December 31** in the year they are entering school · Be entering school for the first time (JK, SK, or Grade 1)"
- **route**: **INVITATION-ONLY. A family cannot self-refer.** · **905-521-2100 ext. 70019** · entrytoschool@hhsc.ca
- **cost**: > "These services are available at **no cost** to families."
- **shape**: > "a six-month curriculum-based therapeutic preschool program … Once children enter school, individualized transitions supports in the form of consultations and observations are available for **up to six months** as needed. **The ETS programs begin in March and September of each year.**"
- **partners**: Bethesda (our carried `loc_bethesda`), Haldimand-Norfolk R.E.A.C.H., Lansdowne Children's Centre, McMaster Children's Hospital, **Niagara Children's Centre**, Six Nations Department of Well-Being

### H109 — Caregiver-Mediated Early Years (CMEY)
- **catchment**: same five areas
- **eligibility, verbatim**: > "Be registered with the Ontario Autism Program and be between within the ages of **12-48 months** · Have received an invitation letter for this service from AccessOAP · **Currently not be receiving core clinical services or have an active behaviour plan**" *(the "be between within" grammar is the page's own)*
- **THE HARD EXCLUSION** is the third bullet and it changes what a family should do first: taking core clinical services **disqualifies** you from CMEY.
- **route**: invitation from AccessOAP · **905-521-2100 ext. 74180** · earlyyearsservice@hhsc.ca
- **named models**: Social ABCs · Pivotal Response Treatment (PRT) · ESI/SCERTS
- **⚠ MOVEMENT — the partner list differs from ETS.** CMEY partners are **"Bethesda, Haldimand-Norfolk R.E.A.C.H., Lansdowne Children's Centre, and Six Nations Department of Well-Being"** — **Niagara Children's Centre is NOT a CMEY partner**, though it is an ETS partner. The pool gave one partner list for both. Carry them separately.

### H110 — Foundational Family Services (FFS)
- **eligibility, verbatim**: > "They are offered at **no-charge** and are funded by the Ministry of Children, Community, and Social Services (MCCSS) for families with children **under 18 registered with the OAP**."
- **route**: no invitation gate stated — **905-521-2100 ext. 78972** · autismprogram@hhsc.ca
- **why it matters**: this is the stream a family can use **while waiting** for core services.

### ⚠ TWO UNCARRIED OAP STREAMS THE POOL NEVER CANDIDATE-ISED — flagged, not modelled
The same page carries two further streams that appear nowhere in the 284-candidate register:

1. **Urgent Response Services (URS)** — and it contains a routing fact that will trip us up:
   > "**Contact Brant is the Lead Agency for URS in the communities of Brant, Haldimand-Norfolk, Hamilton, Mississaugas of the Credit First Nation, Niagara, and Six Nations of the Grand River.** We work in partnership with Contact Brant to deliver the Urgent response service in Hamilton."
   We carry **`loc_contact_hamilton`**. For OAP urgent response the lead is **Contact Brant**, a
   different body. Eligibility, verbatim: > "Registered in the OAP · Experiencing one or more key high-risk factors (i.e. aggression, property destruction, flight risk, etc.) that **have started or worsened in the last 14 days**" · "up to 12 weeks".
2. **School Supports Program and Connections for Students** — > "provides support to students, families, and publicly funded schools when children and youth registered in the Ontario Autism Program (OAP) are transitioning from clinical settings to school".

Both are real, both are Hamilton-relevant, neither is in the register. **Recommend both to the pool
as new candidates** rather than smuggling them into this batch's verdicts.

**Also worth a row-level note**: Core Clinical Services at MCH are **fee-based** — > "These services can be purchased using your OAP funding (i.e. Access OAP funding, childhood budgets,), out-of-pocket, through community-based funding programs, or through private insurance." Our carried row's note says "plus fee-based clinical therapy"; that stands, confirmed today.

---

## H122. Adult Complex Wheelchair and Seating Clinic — ADP mobility authorizer

**Verdict: `BUILD-PROGRAM`, with catchment recorded as NOT PUBLISHED.**
**Moved: the contact is much better than the pool had, and the catchment honestly fails test 3.**

| test | result |
|---|---|
| entity | HHS. Corroborated by `mobility_devices_vendors_en_march_2026.csv` listing "Hamilton Health Sciences Corp" under **Seating**. |
| URLs | `/areas-of-care/rehabilitation/outpatient/adult-complex-wheelchair-and-seating-clinic/` **200 LOADED-OK** (142,698 bytes) |
| catchment | **FAILS — no catchment prose exists on the page.** It states a location, not a service area. Its sibling clinic (TAC) *does* publish a catchment, so this is a real asymmetry, not a site convention. **Do not write a catchment string.** Record: "catchment not published; clinic located at RJCHC, 325 Wellington St N, Hamilton." |
| in-population | > "This service focuses on the prescription of power wheelchairs, manual wheelchairs, and postural seating supports (modular and custom), including facilitating access to funding through the Assistive Device Program." Care list includes > "**Assistive Device Program application authorization**". |
| contact | **NEW, and the pool had only the switchboard**: RJCHC, 325 Wellington St N, **Level 1, inside Prosthetics & Orthotics Clinic** · **905-521-2100 ext. 77128** · fax **905-577-8231** · **08:30–16:30** |
| currency | per-URL sitemap lastmod **2025-01-15** (bulk-migration date). The page's live relocation notice is the better signal. |

### The two facts a family will not otherwise be told, both verbatim
> "**Clients who are ODSP recipients are fully covered for most equipment.**" — full quote:
> "ADP covers a percentage of the cost and you are responsible for the balance. If you need help
> paying for the balance on your prescribed equipment, you are encouraged to identify possible
> community agencies or resources and to request funding applications from them. The clinic can
> provide you with supporting documentation to help with your application. Clients who are ODSP
> recipients are fully covered for most equipment."
> A direct **ADP × ODSP** `program_interactions` candidate.

> "As a client of the clinic, you will be asked to identify a vendor with whom you wish to work.
> **The only exception to this choice is if you require a power chair with powered seating options
> (tilt, recline, power legs) in which case you are limited to the vendor selected by the Ministry
> of Health.**"

**Field-ready facts**
- **The OTs are the authorizers**, verbatim: > "The OTs in the seating clinic are **registered authorizers for ADP** and will complete the funding forms for you." Staffed by OTs registered with the College of Occupational Therapists of Ontario plus an OTA/PTA.
- **RELOCATION, still posted**: > "Please note, the Adult Complex Wheelchair and Seating Clinic **has moved across Wellington Street to the Ron Joyce Children's Health Centre**." The **adult** clinic now sits inside the **children's** centre. Do not let a builder "fix" this as an error.
- **preparation instructions worth surfacing**: wear form-fitting clothing; bring information about your current wheelchair; bring someone if you need help with toileting or remembering details; > "we have a **ceiling lift** and are prepared to transfer you as needed".
- **⚠ Registry caveat**: HHS appears in the ADP mobility file under **Seating only** — not Ambulation Aids, not Manual Wheelchairs, not Power Wheelchairs (those Hamilton rows are commercial vendors). The registry publishes **vendors**, not mobility **authorizers**. So the registry cannot corroborate the authorizer role; only this page can. Say so.

---

## H123. HHS Audiology Clinic (RJCHC) — IHP regional diagnostic centre

**Verdict: `BUILD-PROGRAM`, plus `DEPTH-EDIT` on our Infant Hearing Program row.**

| test | result |
|---|---|
| entity | HHS. Corroborated by `hearing_aids_vendors_en_march_2026.csv` (resource `last_modified 2026-03-25`) listing "Hamilton Health Sciences Corp", "237 Barton St E., c/o RJCHC", Hamilton L8L 2X2. |
| URLs | `.../areas-of-care/services/audiology-clinic/` **200 LOADED-OK** (124,052 bytes) · duplicate adult-path page at `/areas-of-care/medicine-and-complex-care/clinics/audiology-clinic` |
| catchment | **two different catchments on one page, and the distinction matters**: > "We are the **regional diagnostic centre for the Infant Hearing Program** for Hamilton, Brantford, Niagara, Haldimand and Norfolk." vs general referral: > "**We serve anyone in Ontario.**" |
| in-population | > "The HHS Audiology Clinic is a full service clinic that provides testing and dispensing, **for people of all ages**" · > "Our audiologists are qualified to serve clients of all ages, **including those with physical, developmental and emotional issues**." — an explicit disability-accommodation statement the pool did not capture. |
| contact | RJCHC, 325 Wellington St N, **Level 2** · **905-521-7951** · fax 905-521-4994 · Mon–Fri 08:00–16:30, **closed 12:00–13:00** |
| currency | per-URL sitemap lastmod **2025-11-18**; ADP registry 2026-03-25 |

**Field-ready facts**
- **route is PHYSICIAN-GATED**, verbatim: > "It is easy to arrange a referral and an appointment in audiology. Please **ask your family doctor to call our department or fax in a referral**." A parent cannot self-refer.
- **cost, verbatim, and the split is the useful part**: > "You do not have to pay for the hearing test. **It is paid for by OHIP.**" But: > "The cost of a hearing aid is **not** covered by OHIP. Most people will receive funding through the **Assistive Devices Program**, a government program, which will pay **$500 towards the cost of one hearing aid and $1000 for the cost of two hearing aids**." — **hard dollar figures the pool did not have.** Other funders named: Social Services, Veterans Affairs Canada, WSIB.
- **the 40-day trial and its trap**, verbatim: > "you will be able to try the hearing aids for **40 days** … you may return the hearing aids for exchange or credit if the hearing aids do not seem to be helping your hearing. There is no cost to exchange the hearing aids, **but if you return them, the hearing aid deposit is non-refundable**." A **non-refundable deposit** is taken at ordering; the balance is due at fitting.
- **a tax fact worth surfacing**, verbatim: > "You will be provided with the paperwork that can be submitted to your insurance company or for your income taxes, as **hearing aids may be claimed as a medical device**."
- **a trust signal worth carrying**: > "You will not feel pressured to buy. **Our certified audiologists do not receive any money from hearing aid sales.**"
- **interaction**: **ASCY holds the IHP LEAD-AGENCY designation; HHS Audiology is the regional DIAGNOSTIC centre.** Two different roles in the same programme. Wire both to our IHP row and to the H094 ASCY row.

---

## H124. Hamilton Health Sciences Corp — ADP registrations

**Verdict: `DEPTH-EDIT loc_rjchc` (secondary: supporting fact on H101/H122/H123).** Not its own row —
a registry entry is an attribute of an organisation we already carry, not a service a family attends.
**Moved from `SHIP` as a standalone `adp_registration` to depth**, because the six-test bar cannot be
met by a registry: there is no eligibility prose, no catchment, no currency of service.

### Verified today by whole-file enumeration, not keyword search
`data.ontario.ca` CKAN `package_search` **200**. Four resource CSVs downloaded and parsed today, every
row read:

| file | HTTP | rows | resource `last_modified` |
|---|---|---|---|
| `communication_aids_vendors_en_march_2026.csv` | **200**, 22,326 B | 88 | **2026-03-25** |
| `mobility_devices_vendors_en_march_2026.csv` | **200**, 240,207 B | 1,173 | **2026-03-25** |
| `hearing_aids_vendors_en_march_2026.csv` | **200**, 229,609 B | 1,145 | **2026-03-25** |
| `telecommunication_device_vendors_en_march_2026.csv` | **200**, 6,879 B | **33 province-wide** | **2026-03-25** |

**Hamilton Health Sciences Corp holds FIVE registrations across four files:**

| device category | registry address | phone | registry e-mail |
|---|---|---|---|
| Communication Aids (**Clinics**) | 237 Barton St E, Ron Joyce Children's Health Centre, Hamilton L8L 2X2 | 905-521-2100 | haardeng@HHSC.CA; hockleyr@HHSC.CA; P&O-ProstheticsEstimates@HHSC.CA; deanch@hhsc.ca |
| Communication Aids (**Individual Authorizers**) | same | 905-521-2100 | same |
| **Seating** (in the mobility file) | same | 905-521-2100 | — |
| **Hearing Aids** | "237 Barton St E., c/o RJCHC", Hamilton L8L 2X2 | 905-521-2100 | — |
| **Telecommunication Device** (TTY) | "237 Barton St E., c/o RJCHC", Hamilton L8L 2X2 | 905-521-2100 | ciona@hhsc.ca |

**Confirmed by whole-file read: within the mobility file HHS appears under Seating ONLY** — the
Hamilton rows for Ambulation Aids, Manual Wheelchairs and Power Wheelchairs are all commercial
vendors (AGTA, C & Dc Orthopaedic, Essential Home Care, First Place Pharmacy, Independent Abilities
Group, Limeridge Medical Pharmacy, Main Street Health Recovery, Motion Hamilton, Rexall, Wellwise).

### Build instructions, and one is a do-not
- **THE ADDRESS DISCREPANCY IS SETTLED — DO NOT MERGE.** **325 Wellington St N** is the family-facing
  **service** address (published on every clinic page I loaded today). **237 Barton St E** is Hamilton
  General Hospital's address, used by the ADP registry as the **corporate** address of the registered
  vendor entity "Hamilton Health Sciences Corp". **Never publish 237 Barton St E to a family as an
  RJCHC address.**
- **NEVER publish the registry e-mail addresses to a family.** They are ADP administrative mailboxes
  belonging to named staff, and the comm-aids list demonstrably belongs to a different service —
  `P&O-ProstheticsEstimates@HHSC.CA` is the Prosthetics & Orthotics estimates box. The family-facing
  address is **tacinfo@hhsc.ca** (from TAC's own page).
- **A registry proves existence and catchment, never currency of the SERVICE.** All five clinic-level
  currency legs come from the HHS pages, not from here. The `march_2026` filename and the
  `2026-03-25` resource timestamp date the *registration*, and that is all.

---

## H125. St. Joseph's Healthcare Hearing Aid Clinic — ADP hearing authorizer

**Verdict: `BUILD-RESOURCE`** (a second hospital-based hearing route), **at reduced confidence, with
the currency gap named.**
**Moved from `SHIP` (unchanged token) — but note honestly that this ships on a registry alone.**

Verified today from `hearing_aids_vendors_en_march_2026.csv` (**200**, 1,145 rows read in full):
> Vendor: **St. Joseph's Healthcare Hearing Aid Clinic** · Device: Hearing Aids ·
> Address: **50 Charlton E., Audiology Dept, Level O, Rm D03** · City: Hamilton · L8N 4A6 ·
> Telephone: **905-521-6101** · E-mail: **breaburn@stjosham.on.ca** *(the e-mail is new — the pool did not have it)*

| test | result |
|---|---|
| entity | in a first-party ministry registry dated 2026-03-25 |
| URLs | registry CSV **200 LOADED-OK**. **No own-site page located.** |
| catchment | **NOT published.** Inferred by location only. |
| in-population | **no eligibility prose exists** — the registry is a directory. The hook lives on the ADP hearing-devices page, not here. |
| contact | 905-521-6101 · breaburn@stjosham.on.ca · 50 Charlton Ave E, Audiology Dept, Level O, Rm D03 |
| currency | registry resource `last_modified` **2026-03-25** — **which proves the registration, not the clinic's operation** |

**This is the weakest item in my batch and a builder must not dress it up.** It has no own-site leg,
no catchment, no eligibility prose and no first-party currency about the *service*. It ships only
because a hospital audiology department at a fixed room number with a direct phone is a low-risk,
high-value pointer, and because the brief's own rule — get the own-site leg **where one exists** —
is satisfied by there not being one that I could find.

**Caveats**
- **Address disambiguation, important**: the same registry file lists **HearingLife at "unit 402, 25 Charlton Ave E, Hamilton L8N 1Y2"** — a different vendor at a nearby Charlton address. Do not conflate. St. Joe's is **50** Charlton, HearingLife is **25** Charlton.
- The registry writes "50 Charlton **E.**"; St. Joseph's Healthcare Hamilton's Charlton Campus is at **50 Charlton Avenue East**. Publish the full street type.
- **Refresh trigger**: find an own-site page on `stjoes.ca` for the Audiology department at the next pass and re-anchor.

---

## H239. McMaster Children's Hospital — Child & Youth Mental Health Outpatient Clinic

**Verdict: `BUILD-PROGRAM`.**
**Moved: the pool's contact block is wrong in one field, and the clinic has two sites, not one.**

| test | result |
|---|---|
| entity | HHS / MCH. Co-authorship credited to a body we carry: > "We are grateful to the **Lynwood Charlton Centre (Hamilton's Lead Agency) Youth and Family Engagement** teams for co-creating all of this information." |
| URLs | `.../mental-health/outpatient-clinic/` **200 LOADED-OK** (137,117 bytes) |
| catchment | > "Mental Health Outpatient Services are offered for the **City of Hamilton** and the region of **Niagara, Haldimand, Brant, Burlington and Norfolk**." |
| in-population | > "These services are available to **children and youth, up to their 18th birthday**." **No diagnostic or disability criterion is stated** — the gate is a presenting mental-health need. In scope on the same basis the project already carries `loc_lynwood_charlton` and `loc_stjoes_dual_diagnosis`. |
| contact | **905-521-2100 ext. 77621** — see the correction below |
| currency | per-URL sitemap lastmod **2025-01-15** (bulk-migration date, treat as undated). This is the item's weak leg; the co-authorship credit to the *current* lead agency is the better signal. |

### THE HAMILTON-VS-REGIONAL SERVICE SPLIT — the fact worth carrying, verbatim
> "**Outpatient Services for City of Hamilton Residents** — These services are available to children
> and youth, up to their 18th birthday, **that live in the city of Hamilton**: Mental Health
> Consultation and Assessment · Individual, Family, and Group Treatment · **Clinical Outreach
> Services** · **Psychological Testing and Consultation Services** · Brief Intervention Services"
> "**Regional Outpatient Services** — These services are available to children and youth that live in
> the region of Niagara, Haldimand, Brant, Burlington and Norfolk: Mental Health Consultation and
> Assessment · Individual, Family, and Group Treatment · Brief Intervention Services"

A Hamilton family gets **clinical outreach and psychological testing** that a Burlington family does
not. That is invisible from the parent page and it is the reason this row exists.

### ⚠ Correction to the pool's own contact block
The pool recorded "905-521-2100 **ext. 44446** (book/change/cancel); ext. 77621 (resend the pre-visit
questionnaire link)". **Ext. 44446 does not appear on this page** — it is the appointment-change line
on the *Technology Access Clinic* page. The outpatient page publishes one number for both jobs:
> "For Outpatient Services at the Ron Joyce Children's Health Centre call **905-521-2100 ext. 77621**"
> "If you have lost the link, call us at **(905) 521-2100 x. 77621** and we will resend the email."
Use **ext. 77621**. Do not carry 44446 on this row.

### ⚠ TWO SITES, not one — the pool had only RJCHC
> "**McMaster Children's Hospital, 1200 Main St W, Hamilton ON L8N 3Z5, Level 3, Section G (Red)**"
> "**Ron Joyce Children's Health Centre, 325 Wellington St N, Hamilton ON L8L 0A4, Level 3**"

**Field-ready facts**
- **cost**: not stated. OHIP card required in person; > "not needed for virtual care".
- **the pre-visit questionnaire is mandatory and takes real time**, verbatim: > "Before your first visit, you will be sent an email questionnaire to complete **before** your first visit… The questionnaires take **20-30 minutes** to complete." First visit runs **1–2 hours**.
- **virtual or in-person is the family's choice**: > "You will be offered a choice for your first visit."
- **interpreters**: > "While scheduling your first visit, please let the scheduler know if you need an interpreter… we will do our best to coordinate an interpreter to attend your appointment."
- **an attendance rule with teeth**: > "Patients who frequently cancel or fail to attend their appointments may not be able to continue receiving service." Give 24–48 hours notice.
- **arrival instructions worth carrying** (they reduce a real anxiety): check in on the **1st floor** at the Central Registration & Scheduling desk, then take the elevator to the **3rd floor**.
- **⚠ UNSETTLED — the referral route.** The page names a "Mental Health Consultation Referral Form" and "Mental Health Outpatient Services Referral Information (Access & System Navigation)" but **does not state who may refer**. Do **not** write "self-referral" or "physician referral" — neither is evidenced. → **PHONE on the route field only**: 905-521-2100 ext. 77621, ask "Can a parent refer directly, or does the referral have to come from a physician or from Contact Hamilton?"

---

## H240. McMaster Children's Hospital — Child & Youth Mental Health Day Treatment

**Verdict: `BUILD-PROGRAM`.** The freshest page in the entire batch.

| test | result |
|---|---|
| entity | HHS / MCH, part of the Child and Youth Mental Health Program (CYMHP) |
| URLs | `.../mental-health/day-treatment/` **200 LOADED-OK** (140,704 bytes) |
| catchment | **not stated on this page.** The sibling outpatient page's catchment (Hamilton + Niagara/Haldimand/Brant/Burlington/Norfolk) is the nearest evidence; do not assert it as this programme's own. |
| in-population | > "a **voluntary, intensive, short-term** program for youth aged **13–17 years** who are experiencing complex mental health challenges that are affecting their ability to function at home, in school or work, and in their community" |
| contact | **905-521-2100 ext. 72831** (attendance/lateness) · RJCHC, 325 Wellington Street N, **3rd floor** |
| currency | **per-URL sitemap lastmod 2026-08-14 — six days before this verification.** The strongest currency artifact in the batch. |

### The two facts a caregiver needs and cannot get elsewhere, both verbatim
**(1) School continues.**
> "Our team includes **a teacher from the Hamilton Wentworth District School Board**. Our teacher will
> work with you and your school to plan how you can continue your schoolwork at your own pace while
> you are at Day Treatment."
And the team will > "Send a letter to your principal explaining why you are not at school, and Speak
with the school to better understand you and plan your return to school."

**(2) THE YOUTH CAN CONSENT FOR THEMSELVES — this surprises families and belongs in Layer 1.**
> "The hospital operates under the **Health Care Consent Act**. This Act states that **a capable
> patient of any age can consent (agree) to a treatment. The consent of a parent or caregiver is not
> necessary.**"
The page then publishes the capacity test verbatim — the youth must be able to "Understand the
information relevant to the treatment decision · Understand the possible consequences of making the
decision or not · Tell us your decision" — and the substitute-decision-maker fallback. And the
privacy consequence, which is the part caregivers feel: > "**If you are capable, you have the right to keep your information private from anyone you choose, including your parents/caregivers.**"

**Field-ready facts**
- **shape**: > "a **4–6 week**, group-based program that runs **Monday to Friday**. Youth attend during the day and return home each evening."
- **IT DOES NOT REPLACE EXISTING CARE**, verbatim: > "Day Treatment is an **adjunct (complimentary) service**, meaning it adds to and does not replace existing care. Youth continue to work with their community-based mental health providers, who remain actively involved in treatment planning and follow-up." *(HHS's own "complimentary" for "complementary")*
- **ATTENDANCE IS ENFORCED**, verbatim: > "Attendance at Day Treatment is important. **If you repeatedly cancel or fail to attend Day Treatment, you may be asked to leave the Day Treatment Program.** This is because space in the program is limited and/or it might not meet every young person's needs."
- **team**: Child and Youth Workers · Occupational Therapists · Social Workers · Teachers
- **spaces** (worth surfacing to a sensory-sensitive family): Multipurpose room · Classroom · **Gymnasium** · Outdoor natural spaces · **3rd floor terrace garden** · Fully equipped kitchen · **Sensory rooms with adjustable lighting**
- **limits of confidentiality, published verbatim** — carry them, families ask: reporting is required if a child/youth **under 16** is being hurt or at risk; if anyone is in imminent danger; if a regulated health professional has been sexually inappropriate; if a court official asks for records.
- **house rules a family should know before the first day**: no racism/sexism/negative comments about sexual identity (including on clothing); no violence, aggression, self-harm, bullying, threatening, lying or verbal abuse; no substances; > "Romantic relationships are not permitted between young people attending Day Treatment."
- **cost**: not stated.
- **⚠ the referral route is not stated on this page either.** Same PHONE question as H239, or ask on ext. 72831.

---

# PART 5 — PROVINCIAL PROGRAMMES WITH LOCAL OFFICES

## H111. Fedcap Canada — Employment Ontario Service System Manager

**Verdict: `PHONE`.** Call **289-246-9063** (Fedcap Hamilton head office) and ask exactly:
*"Is Fedcap Canada still the Employment Ontario Service System Manager for Hamilton, and which
regions does that cover today?"*
**Moved from `SHIP` → `PHONE`.**

**Why it moved.** The pool upgraded this to SHIP on the strength of two 2025-dated legs. I re-checked
both classes of evidence today and **there is no dated first-party artifact anywhere on
`fedcapcanada.org`, and no ministry confirmation at all.** Test 6 fails.

| test | result |
|---|---|
| entity | live and unambiguous — see below |
| URLs | `https://fedcapcanada.org/` **200 LOADED-OK** (166,714 B) · `/find-a-service-provider` **200 LOADED-OK** (107,119 B) · `/fedcap-canada-client-service-charter` **200 LOADED-OK** · `/news/fedcap-canada-and-march-of-dimes---jobseeker-success-story` **200 LOADED-OK** · `https://www.ontario.ca/page/employment-ontario` **200 LOADED-OK** (Updated: May 04, 2026) — **contains no mention of Fedcap and no "service system manager"** · `ontario.ca/page/employment-services-transformation` **404** · `ontario.ca/page/find-employment-ontario-services` **404** |
| catchment | the site's own region picker offers **Hamilton · Niagara · Halton** |
| in-population | **not evidenced first-party today.** The homepage says only > "barriered communities". No disability eligibility prose on any page I loaded. The pool's disability hook came from a 2020 prototype announcement, and the pool itself flagged it as "programme framing, not a personal eligibility test". |
| contact | Hamilton Head Office, **225 King William Street, Unit 301, Hamilton ON L8R 1B1** · Hamilton **289.246.9063** · Halton Hub, 105 Cross Ave Unit A7, Oakville · Halton **289.815.5944** |
| currency | **FAILS.** The only date anywhere on the site is the auto-generated footer `© 2025 Fedcap Canada`, on a site loaded in **August 2026**. News items carry **no dates at all**. The Client Service Charter carries no date or version. |

**And a quality signal that should stop anyone shipping this as a polished source:** every provider
card in the live directory carries **placeholder text** — literally
`"Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore
et dolore magna aliqua. Ut enim ad minim veniam."` — in production, on every one of ~31 entries. The
directory works as a list of names and cities; it is not a maintained description source.

**This is structurally the `United Way Halton & Hamilton` trap the brief names.** The claim is a
**designation** — who holds a ministry contract — and *a surviving website is not evidence the
organisation still holds the role*. A `© 2025` footer cannot settle a 2026 designation, and the
ministry has published nothing I could find. One phone call resolves it; a guess does not.

### What I *did* establish, and it is worth keeping in the PHONE note for the builder
The Hamilton provider list on `/find-a-service-provider` names **three organisations we already
carry**, which is a genuinely useful interaction once the designation is confirmed:
- **PATH EMPLOYMENT SERVICES** → our `loc_path_employment`
- **COMMUNITY LIVING HAMILTON** → our `loc_community_living_hamilton`
- **MARCH OF DIMES – Hamilton** → our `loc_modc_employment`
Full Hamilton list today: AGILEC · Amity Goodwill Career Centre – King William · Amity Goodwill
Career Centre – Mountain · Collège Boréal · Community Living Hamilton · Employment Hamilton ·
March of Dimes – Hamilton · PATH Employment Services · VPI Working Solutions (Hamilton) ·
Wesley Urban Ministries · YMCA HBB – East Hamilton · YMCA HBB – Hamilton.

If the phone call confirms the designation, the row ships with catchment **Hamilton, Niagara and
Halton** (not the 2020 "Hamilton-Niagara") and with those three interactions wired.

**Method note for the runbook**: `ontario.ca` serves its **404 page with an "Updated: December 24, 2025"
line in the body**. A grep for `Updated:` on an ontario.ca fetch will happily return a date for a page
that does not exist. Check the HTTP status, not the date line.

---

## H112. MCCSS West Region — Hamilton Office (local intake for SSAH and ACSD)

**Verdict: `BUILD-RESOURCE`.** Clean. One of the best-evidenced items in the batch.

Both records loaded today, plus a third I did not need:

| test | result |
|---|---|
| entity | "Ontario. Ministry of Children, Community and Social Services - West Region - Hamilton Office" — a third-party dated record naming the ministry office |
| URLs | `hnhbhealthline.ca/displayService.aspx?id=180825` (SSAH) **200 LOADED-OK** (62,674 B) · `?id=180837` (ACSD) **200 LOADED-OK** (62,511 B) |
| catchment | > "Area Served: **Brantford, Hamilton, and Niagara Region**" (identical on both records) |
| in-population | **SSAH**: > "Families caring for a child **18 years and younger** who has a **physical and/or developmental disability** * child must be an Ontario resident, need more support than the family can provide, and must live with family, or if not living at home must not be receiving help from other residential services" · **ACSD**: > "**Low-to-moderate income families** with a child **17 years and younger** who lives at home and has a **severe disability**" |
| contact | **119 King St W, Hamilton ON L8P 4Y7** · **905-521-7318** · toll-free **1-866-221-2229** · TTY **519-907-0205** · **Wheelchair Accessible** · Intersection: James St S and Main St W · "Hamilton (Central)" |
| currency | both records: > "This information was last **completely** updated on **November 4, 2025**" |

**Field-ready facts**
- **ACSD amount, verbatim**: > "provides **between $25 and $665 a month** to help with disability-related costs"
- **SSAH purpose, verbatim**: > "Financial support for families with a child who has physical and/or developmental disabilities * helps with costs related to **respite, personal growth, and development of child**"
- **route**: > "Call or visit". Languages English and French; > "French publications and website * **French interpretation available upon request**"
- **⚠ TWO DIFFERENT FAX NUMBERS, one per programme — the pool had neither.** SSAH fax **905-521-7337**; ACSD fax **905-546-8277**. Do not carry one fax for both.
- **why this row matters**: SSAH and ACSD are among the most-asked-about programmes for families of disabled children and Layer 1 carries them only as provincial abstractions. This answers "is it administered centrally?" — **no**: there is a dated, wheelchair-accessible, phone-and-address local office at 119 King St W.
- **ministry URLs the records publish**: `www.ontario.ca/page/special-services-home` (SSAH) and `www.ontario.ca/page/assistance-children-severe-dis...` (ACSD, truncated in the record).

---

## H127. Canadian Hearing Services — Hamilton

**Verdict: `BUILD-RESOURCE`.**

Corroborated today from a **first-party dated ministry registry**, two device categories:
> `hearing_aids_vendors_en_march_2026.csv` — Canadian Hearing Services · Hearing Aids ·
> "**unit 119, 50 Dunburn St S**" · Hamilton L8P 4W3 · **905-522-0755** · SGreeff@chs.ca
> `telecommunication_device_vendors_en_march_2026.csv` — Canadian Hearing Services ·
> Telecommunication Device · same address, phone and e-mail

Both resources `last_modified` **2026-03-25**.

**Confirmed by whole-file enumeration: the Hamilton TTY claim is exactly right.** The
telecommunication-device file holds **33 rows province-wide**, and **exactly two are in Hamilton** —
Canadian Hearing Services and Hamilton Health Sciences Corp. CHS holds one of only two Hamilton TTY
registrations, as the pool said.

**Caveats a builder must not smooth over**
- **The ministry's registry misspells the street**: it publishes "**Dunburn** St S". The street is
  **Dundurn Street South**. Publish `50 Dundurn St S, Hamilton ON L8P 4W3`; note the registry's
  spelling only as a search aid.
- **`SGreeff@chs.ca` is a named staff mailbox in a vendor registry, not a public intake address.**
  The same address appears against CHS's **Toronto** hearing-implant registration (271 Spadina Rd) in
  `cochlear`/hearing-implant data, i.e. it is a corporate ADP contact, not the Hamilton office. **Do
  not publish it to a family.** Use **info@chs.ca** and the published service lines.
- **A registry proves existence and catchment, never currency of the SERVICE.** The 2026-03-25 date
  proves CHS's ADP registration at a Dundurn Street address, not that the counselling programme runs.
  The pool's own-site leg (`chs.ca/counselling`) and three Red Book records (LAST_UPDATED 2025-09-29)
  carry that, and I did not re-load them — **so the currency leg on this row is inherited, not
  re-verified by me today.** Say so in the row, or re-load `chs.ca/counselling` in the build.
- **contacts**: 1-877-215-9530 (counselling) · 1-866-518-0000 (general) · info@chs.ca ·
  50 Dundurn St S, Hamilton ON L8P 4W3 · ADP/registry line 905-522-0755.
- **why it matters**: free ASL/LSQ-native mental-health counselling plus Hamilton's sign-language
  interpreting route — both named gap axes.

---

# PART 6 — THE FRANCOPHONE AXIS

## H131. Centre de santé communautaire Hamilton/Niagara — Hamilton site

**Verdict: `REJECT — out of population at the organisation level; ship the programme instead (H234).`**
**Moved from `NEEDS-VERIFICATION` → `REJECT` as an ORG row.** The gap-filler's instruction was
right and I am making it explicit: **the organisation's gate is language, not disability.**

Verified today on `hnhbhealthline.ca/displayService.aspx?id=179879` **200 LOADED-OK** (66,867 B):
- **catchment**: > "Area Served: **Hamilton, Burlington and area**" · > "Health and social services to the **French-speaking community of the Hamilton and Niagara regions**"
- **in-population**: > "Eligibility / Target Population: **Varies per program**" — **no disability criterion anywhere on the record.** This is the test the org fails.
- **contact**: 1320 Barton St E, Hamilton ON L8H 2W1 · 905-528-0163 · toll-free 1-866-437-7606 · cschn@cschn.ca · fax General 905-528-9196, Medical Clinic 905-528-9001 · Mon–Thu 08:30–17:00, Fri 08:30–16:30 · Wheelchair Accessible · "Hamilton (Crown Point)"
- **currency**: > "This information was last **completely** updated on **June 9, 2026**"
- **cost**: > "Fees: **Free**" · route: > "Call or visit * **no referral required** * appointments required for some programs"

**As an organisation this stays routing knowledge, not a Layer 1 disability row** — consistent with
the project's `disability-relevance inclusion rule`. Go down a level and ship the programme (H234).

**Two facts to carry forward regardless of the reject:**
- The record's own service list names the OT programme as "**Occupational Therapy Services (Progression)**", not "Services d'ergothérapie" — a name variant a builder should expect.
- CSCHN operates **ON y va** EarlyON sites (link in the site's primary menu today). Cross-reference the EarlyON network row.

## H234. CSCHN — Services d'ergothérapie (francophone OT, Hamilton)

**Verdict: `BUILD-PROGRAM`.** This is the answer to the CSCHN question: ship the programme, not the org.

| test | result |
|---|---|
| entity | CSCHN's own site, own programme page, **named clinician with a direct extension** |
| URLs | `https://cschn.ca/clinique-medicale/services-dergotherapie/` **200 LOADED-OK** (179,553 B) · `https://cschn.ca/apercu-des-services/` **200 LOADED-OK** · `hnhbhealthline.ca/displayService.aspx?id=179879` **200 LOADED-OK** |
| catchment | > "**Admissibilité :** Toutes les personnes francophones des régions de **Hamilton** et du **Niagara**, **client ou non de l'équipe médicale du CSCHN**." — **open to non-clients**; no need to be registered with the health centre first |
| in-population | the service list *is* the disability hook, verbatim: > "Évaluation de la mobilité et sécurité à domicile · **Assistance pour l'obtention d'équipement d'aide à la mobilité (cannes, marchettes, fauteuils roulants, etc.)** et équipement de sécurité à domicile · **Évaluation cognitive (troubles de mémoire)** · Éducation de gestion de la douleur chronique et hygiène posturale · **Navigation des soins à domicile/services communautaires**". The page's own Resources block links "**Programme d'appareils et accessoires fonctionnels**" — it positions itself as a route into ADP. |
| ages | > "**Pour qui :** Le programme s'adresse aux **adultes 18 ans et plus**" |
| contact | **Hamilton: Karine Wibrin, OT Reg. (Ont.), 905-528-0163, ext. 3236** · 1320 rue Barton Est, Hamilton ON L8H 2W1 · toll-free 1-866-437-7606 · fax confidentiel 905-528-9001 · *(Welland counterpart: Jini Joo, OT Reg. (Ont.), 905-734-1141 ext. 2251 — do not publish to a Hamilton family)* |
| currency | live page with a named registered OT and direct extension; the org record is dated **2026-06-09** |

**Field-ready facts**
- **route**: > "**Tous nos services individuels sont sur rendez-vous.**" Phone the Hamilton extension, or complete the *Formulaire de demande de services* if not already a client.
- **cost**: **STILL NOT STATED on the OT page today** — the pool's caveat holds. The best available evidence is the **organisation-level** hnhbhealthline record, > "Fees: **Free**" (Last Updated 2026-06-09). Carry it as *the organisation's services are recorded as free; the OT page itself does not state a fee* — do **not** flatten it to "free".
- **related**: the same page runs "**Gardez l'équilibre**" falls-prevention exercise/education groups with an occupational therapist, 55+.
- **⚠ the RLISS warning**: the pool flagged that CSCHN's catchment prose elsewhere still says "le territoire desservi par le **RLISS HNHB**" — the LHINs were dissolved into Ontario Health. That wording did **not** appear on the OT page I loaded today, but **do not repeat "RLISS" in any row**.

## H235. CSCHN — Santé mentale enfance et jeunesse

**Verdict: `PHONE`.** Call **905-528-0163** (CSCHN Hamilton) and ask exactly:
*"Pour la santé mentale enfance et jeunesse à Hamilton, est-ce qu'il y a un poste à Hamilton, ou
est-ce que le 905-734-1141 poste 2222 est la ligne d'accueil unique pour les deux sites?"*
**PHONE items stay PHONE — the blocker the pool named is still exactly true today.**

`https://cschn.ca/sante-mentale-enfance-et-jeunesse/` **200 LOADED-OK** (181,231 B). The page's only
published contact is, verbatim:
> "Pour plus de renseignements, veuillez communiquer avec nous au **(905) 734-1141 poste 2222**."

And the same page's own footer distinguishes the two sites:
> "Hamilton — 1320 rue Barton Est, Hamilton, Ontario, L8H 2W1 — Tél : **905-528-0163**"
> "Welland — 810 rue East Main, Welland, Ontario, L3B 3Y4 — Tél : **905-734-1141**"

So **the child & youth mental-health page gives a Hamilton family the Welland number.** That may be
entirely correct — a single centralised intake line for a two-site organisation is normal — but we
cannot publish a Welland number as "the Hamilton contact", and we cannot invent a Hamilton extension.
One call settles it.

**What IS established today, for the builder to use once the call lands:**
- **eligibility/cost**: > "Le CSCHN offre un ensemble de programmes et de services en matière de prévention, de sensibilisation et de traitement de difficultés en santé mentale pour les **enfants, les adolescents et leurs familles**." · > "**Tous les services sont gratuits, confidentiels et offerts en français.**"
- **clinician registration**: > "Nos thérapeutes en santé mentale sont tous membres de l'**Ordre des travailleurs sociaux et des techniciens en travail social de l'Ontario** ou membres de l'**Ordre des psychothérapeutes de l'Ontario**."
- **route**: > "Tous nos services individuels sont sur rendez-vous."
- **⚠ the population call, and I am applying ONE rule.** The gate here is **francophone status plus a mental-health presenting need**; there is **no disability wording**. That is the *same* shape as `loc_lynwood_charlton` and the McMaster CYMH programmes (H239/H240), which the project already carries and which I ship in this batch. **Applying one consistent rule, this is in scope.** The blocker is the phone number, not the population.
- **no numeric age band is published.**

---

# PART 7 — THE MENTAL-HEALTH LAYER

**The population rule I applied throughout Part 7, stated once.** Serious mental illness counts as
in-population on the same basis the project already carries `loc_lynwood_charlton` and
`loc_stjoes_dual_diagnosis`. I applied that rule uniformly and did not invent a second, stricter test
for the new candidates. Where an item is **18+ only**, I say so, because it excludes the under-18 part
of our population.

## H118. Ontario Structured Psychotherapy (OSP) West

**Verdict: `BUILD-PROGRAM`.**
**Moved: the pool missed the exclusion list, and one exclusion hits our population squarely.**

| test | result |
|---|---|
| entity | co-led by St. Joseph's Healthcare Hamilton, per the hospital's own page |
| URLs | `stjoes.ca/hospital-services/mental-health-addiction-services/ontario-structured-psychotherapy-program` **200 LOADED-OK** · `ospwest.ca/locations` **200 LOADED-OK** · `ospwest.ca/refer-yourself-now` **200 LOADED-OK** |
| catchment | > "In Ontario's **West Region**, OSP is managed through a partnership between **St. Joseph's Health Care London and St. Joseph's Healthcare Hamilton**, along with a number of community organizations who provide local therapy to clients." Client-side test: > "**You live in Ontario.**" Three named Hamilton delivery sites, below. |
| in-population | > "provides access to **free**, evidence-based psychotherapy and related approaches for individuals **18+** with depression, anxiety and anxiety-related concerns" |
| contact | **1-833-944-9966** · OSPWest@stjoes.ca · online self-referral form · providers may use the Ocean eReferral Network |
| currency | live hospital and programme pages; no date-modified published |

### ⚠ THE EXCLUSION LIST — the pool did not have it, and it is decision-changing
Verbatim, "**OSP will not meet your needs if:**"
> "You are in crisis, meaning you need help quickly and you or others are at risk of serious harm if
> you do not receive help right away. · You are currently self-harming. · You have an addiction. ·
> In the last 12 months, you have had mania or psychosis which is not due to medication or substance
> use. · You have an eating disorder or a personality disorder that you have not yet treated. · You
> are actively suicidal or have attempted suicide in the past six months. · **You have moderate or
> severe cognitive impairment.**"

**"You have moderate or severe cognitive impairment" is a hard exclusion that lands directly on our
population.** This is exactly the trap the brief names — the title implies our people, the eligibility
excludes part of them. A caregiver of someone with an intellectual disability and co-occurring anxiety
would be sent to OSP by a naive row and turned away at screening. **This sentence must travel with
the row.** The programme's own reason, verbatim: > "We are trained in cognitive behavioural therapy (CBT) for depression, anxiety and anxiety-related concerns **only**. The concerns listed above require more specialized care than we can provide."

Combined with **18+**, the honest scope is: adults 18–65 with anxiety or depression **and without
moderate/severe cognitive impairment**.

### The inclusion list, verbatim, for the row's "who it serves"
> "You are 18 years or older. · You live in Ontario. · You need help dealing with: anxiety, stress or
> worry · feeling down or hopeless · panic attacks · **traumatic memories, flashbacks and nightmares**
> · social anxiety · fears and phobias · obsessive thoughts or behaviours"
Plus two participation commitments that are genuine gates: > "You are willing to regularly fill out surveys to monitor your progress through treatment. · You are willing to practice strategies to manage your symptoms between sessions. · You are open to trying different formats of cognitive behavioural therapy, including a **self-led approach with support from a coach or therapist**."

### Field-ready facts
- **GENUINE SELF-REFERRAL**, verbatim: > "OSP West accepts referrals from health care providers **and self-referrals from potential clients**." Free publicly funded psychotherapy with real self-referral is rare and high-value.
- **NO WALK-IN**, verbatim and still published today: > "**OSP West does not offer walk-in service.**" Clients go through central intake, not the local sites. This is the routing fact that would otherwise waste a family's trip.
- **the three Hamilton delivery sites**, all published as accessible:
  - **CMHA Hamilton – Hamilton branch, 131 John Street South** — > "This location is fully accessible."
  - **Hamilton Family Health Team – Queensdale hub, 688 Queensdale Avenue East, Suite 3** — > "Accessible parking and a small elevator are available on site."
  - **OSP West Hamilton office, 1 King Street West, Unit 400** — > "This location is fully accessible. From the lobby, take the elevator to the fourth floor…"
- **a small practical caveat published by the programme itself, worth surfacing**: > "If you are using GPS to guide you to this location, ensure that your directions are going to lead you to **King Street in downtown Hamilton and not to King Street in Stoney Creek**."
- **after referral**: a "Screening call" follows submission.
- **interaction**: the CMHA Hamilton site at 131 John Street South is the same address as our new CMHA row (H164) — wire it.

## H119. COAST — Crisis Outreach and Support Team

**Verdict: `BUILD-PROGRAM`.** Confirmed on the organisation's own live page today, in its own words.

| test | result |
|---|---|
| entity | > "COAST is a unique partnership between mental health professionals from **St. Joseph's Healthcare Hamilton** and specially trained police officers from **Hamilton Police Service**." |
| URLs | `stjoes.ca/health-services/mental-health-addiction-services/mental-health-services/coast` **200 LOADED-OK** (55,241 B). The pool's `hospital-services/...` path is a **site re-path, not a dead programme** — `health-services` is live. |
| catchment | Hamilton — the service sits in the St. Joseph's Healthcare Hamilton / Hamilton Police Service partnership and the City's own pages route to it |
| in-population | > "**COAST serves all ages from seniors, adults, youth, and children** who are in crisis and have a mental health and addiction concern." — explicitly **all ages, including children** |
| contact | > "**24-hour / 7 days a week COAST Crisis Line — 905-972-8338**" · Clinical Manager **Jenn Sansalone**, COAST & MCRRT Teams |
| currency | live page on the current site structure, naming the current clinical manager |

### THE CAVEAT THAT MUST TRAVEL WITH THE ROW — still on the page, verbatim
> "**COAST is not a rapid-response unit. If your situation is a life threatening emergency, please
> call 911.**"

### Field-ready facts
- **two mobile response models**, verbatim: > "Mobile visits will occur with the officer and mental health worker in an **unmarked vehicle** or **two COAST staff in a co-response model**." Team: nurses, social workers, occupational therapists, crisis triage workers and **plainclothes** police officers.
- **where they will come**, verbatim: > "The team will response to a **residence, workplace, school, a coffee shop, or any other safe location**" *(the page's own "will response")*
- **a child/youth-specific resource the pool missed**, verbatim: > "A **Nurse Practitioner** provides support to **children and youth, and their families/caregivers**." *(page spells it "Practioner")*
- **three-stage process**: Intake and Triage → Outreach → **Follow-up**, including > "Ongoing bridging support by telephone may also be provided to individuals, **families, and caregivers** as needed" — caregiver-facing, which is our user.
- **COAST Alert**, a non-urgent route the pool did not have, verbatim: > "If you would like the COAST team to provide additional **non urgent** crisis support, click here to submit an alert. Once submitted, please follow up with a phone call so the team may gather additional information."
- **it routes to Barrett**, verbatim: > "Making connections to other supports (i.e. outpatient programs, **Barrett Centre**)" — wire the interaction to H167.
- **DISTINCT AND SEPARATE: MCRRT.** > "**Mobile Crisis Rapid Response Team (MCRRT)** team members are First Responders consisting of mental health professionals and dedicated uniformed police officers in a **marked police cruiser, responding to 911 calls** for persons in crisis." Same clinical manager, different service, different door. **Flag it; do not merge it into the COAST row.** Recommend it to the pool as a candidate.

## H120. Homes for Special Care (HSC), via St. Joe's SCIS

**Verdict: `BUILD-PROGRAM`, with a source-URL swap and a contradiction a builder must not resolve silently.**
**Moved: the pool's own-site claim and its record disagree, and the source URL should not be stored.**

| test | result |
|---|---|
| entity | St Joseph's Healthcare Hamilton, West 5th Campus, Mental Health and Addiction Services, **Schizophrenia and Community Integration Service (SCIS)**. Own-site leg obtained today. |
| URLs | `hnhb.rehabcareontario.ca/Services/Display/179561/...` **200 LOADED-OK** (24,621 B) · `hnhbhealthline.ca/displayService.aspx?id=179561` **200 LOADED-OK** · `stjoes.ca/health-services/mental-health-addiction-services/mental-health-services/schizophrenia-community-integration-service-scis-` **200 LOADED-OK** (75,910 B) — **the pool's NOT-FETCHED leg, now fetched** |
| catchment | > "Area(s) Served: **Vineland and Hamilton**" |
| in-population | > "Eligibility - Population(s) Served: **Adults with a serious mental illness**" |
| contact | **100 West 5th St, Level 2, Block D, Hamilton ON L8N 3K7** · **905-522-1155 ext 36328** · fax 905-381-5600 · Manager **Mark Fellin, 905-522-1155 ext 36624** · **Wheelchair Accessible** · Intersection West 5th St and Fennell Ave W |
| currency | > "This information was last **completely** updated on: **8/3/2026**" |

### ⚠ Three things the build must handle
**(1) DO NOT STORE `hnhb.rehabcareontario.ca` AS THE SOURCE URL.** That host serves this banner at the
top of the page, today, in August 2026:
> "**This website is in beta testing, please return in March 2016.** Nous sommes en phase de test bêta.
> S'il vous plait, retournez en mars 2016."
It is a decade-stale skin over live `thehealthline.ca` data. The **record** underneath is current
(updated 8/3/2026) but any future re-verifier who loads that URL will reasonably conclude the source
is dead. **Store `https://www.hnhbhealthline.ca/displayService.aspx?id=179561`** (same record, same
data, maintained chrome — I loaded it today, **200**) and the St. Joe's own page.

**(2) THE OWN-SITE PAGE CONTRADICTS THE RECORD ON WHO OWNS THE HOMES.** Quote both, resolve neither:
- Record (thehealthline): > "Residential care program for adults with a serious mental illness * **owns and operates nine residential homes** in urban and rural areas * operates day programs in two Skills Centres in Hamilton and Vineland where participants develop life and social skills"
- St. Joe's own page: > "Homes for Special Care (HSC) program **works with independently owned group homes** to provide quality living experiences and operate two Skills Centres (Hamilton & Vineland)"

"Owns and operates" versus "works with independently owned" is a material difference to a family
deciding whether St. Joe's is the landlord. **Prefer the own-site wording** per the brief's own-site
rule, and carry the discrepancy as a caveat.

**(3) The date "8/3/2026" is M/D on this skin** (the same network's `hnhbhealthline` records use long
form, e.g. "November 4, 2025"). Read it as **2026-08-03**. Note the ambiguity in the row rather than
asserting it silently.

### Field-ready facts
- **route**: > "Call * **referral required**" — not self-referable.
- **cost**: not stated.
- **why the row matters**: residential capacity for adults with serious mental illness is a real gap in Layer 1's Hamilton coverage, and this answers "who administers Homes for Special Care in Hamilton" — not centrally, but SCIS at St. Joe's.
- **⚠ SCIS's own page enumerates a whole uncarried service cluster** — flagged, not modelled: **Hamilton ACTT1** and **Hamilton ACTT2** (both "serving City of Hamilton"), Brant ACTT, Haldimand-Norfolk ACTT, **Family Education Program for Schizophrenia (FEP)** with its own referral form and brochure, **Community Treatment Order (CTO) Program**, Schizophrenia Outpatient Clinic (SOC, formerly Community Schizophrenia Service), **TOPSS** (Transitional Outpatient Program of the Schizophrenia Service), three 24-bed Schizophrenia Inpatient Units (Waterfall, Orchard, Harbour North), Patient and Family Collaborative Support Service, Centralized Rehabilitation, Therapeutic Recreation. **Assertive Community Treatment for Hamilton is a genuine hole in the register.** Recommend to the pool.

## H163. IntAc — Intensive Case Management Access Coordination

**Verdict: `BUILD-RESOURCE` (`resource_type: intake_routing`) — its OWN row, not depth on CMHA.**

**The row-vs-depth call, and my reasoning.** IntAc is CMHA-operated and sits at CMHA's address, so
depth is tempting. **It should be its own row.** IntAc is the single door to **three different
organisations**, only one of which is CMHA; filing it as CMHA depth would tell a caregiver they are
being routed to CMHA when the admissions team may place them with the City or with HPS. A routing
body whose whole function is to be organisation-agnostic cannot be modelled as an attribute of one of
the organisations it routes to.

| test | result |
|---|---|
| entity | CMHA Hamilton's own page, plus an independently dated Red Book record |
| URLs | `https://cmhahamilton.ca/intac/` **200 LOADED-OK** (103,149 B) · `https://redbook.hpl.ca/node/37396` **200 LOADED-OK** (54,471 B) |
| catchment | Red Book: > "Areas Served: **Hamilton**". CMHA's own footer, better: > "**Serving Hamilton, Ancaster, Dundas, Flamborough, Glanbrook, and Stoney Creek**" — the former municipalities, enumerated |
| in-population | verbatim from CMHA's own page: > "To be eligible for IntĀc, the person referred needs to be: **Living in Hamilton · 16 years of age or older** *(stated in the definition sentence)* · **Diagnosed with a serious and persistent mental illness or concurrent disorder** · **Under the care of a physician (some services require a Hamilton physician)** · Willing and able to participate and to work on wellness goals" |
| contact | **905-528-0683** (the IntAc line — see the note below) · CMHA main **905-521-0090** · info@cmhahamilton.ca · 131 John St S, Hamilton ON L8N 2C3 · **Mon–Fri 08:00–16:00** |
| currency | **CMHA's own site footer reads `© 2026 CMHA Hamilton`**, and the Red Book record for a service it fronts is dated **June 9, 2026** |

### Field-ready facts
- **what it is**, verbatim: > "IntĀc, Intensive Case Management Access Coordination, is a **centralized process and single point of access** to Mental Health Intensive Case Management Services for residents of Hamilton aged 16 years or older who are living with a serious and persistent mental illness or concurrent disorder."
- **THE THREE PROVIDERS**, verbatim: > "Canadian Mental Health Association (CMHA), Hamilton Branch · **Community Mental Health Promotion Program (CMHPP) – City of Hamilton** · Hamilton Program for Schizophrenia (HPS)"
- **the route, and it is the best sentence in the batch**: > "**Who can refer to IntĀc? Anyone! There is no wrong door.**" — health care professionals, community organizations, social service agencies, families/friends, **clients self-refer**.
- **the four-step process**, verbatim: > "Client self-refers or professional refers by filling out the Service Request Form · IntĀc Coordinator contacts the client and then meets with them to obtain consents and gather further information · **IntĀc Admissions Team meets to discuss eligibility, which agency may best meet the client's needs**, and/or other resources to recommend · Client and referral source (if applicable) are notified of the outcome."
- **THE SCOPE CAVEAT, verbatim, and it must travel**: > "**IntĀc does not provide counselling services or crisis support.** If you require crisis support, visit the ConnexOntario or call **1-866-531-2600**, call Canada's Suicide Crisis Hotline at **9-8-8**, or **COAST HAMILTON at 905-972-8338**." A caregiver in crisis who is handed IntAc has been sent to the wrong place — and CMHA says so itself, naming COAST (our H119).
- **two downloadable forms**: IntAc Service Request form (printable) and IntAc Consent form (printable).
- **⚠ a phone-number nuance**: **905-528-0683 does NOT appear on CMHA's own `/intac/` page today** — that page publishes only 905-521-0090. The 528-0683 number is published on the **Red Book records**, where it is explicitly labelled: > "Work: **905-528-0683 (IntĀc)**" and > "All referrals are processed through IntĀc, **call 905-528-0683**". Carry **both**: 905-528-0683 as the IntAc line (third-party dated 2026-06-09), 905-521-0090 as CMHA's own published main line.
- **⚠ an uncarried body surfaces here**: the **Community Mental Health Promotion Program (CMHPP) – City of Hamilton** is a City-operated intensive case management service and is not in `data/local_resources.csv` as of 2026-08-20. Recommend to the pool.

## H164. CMHA Hamilton — branch and six programmes

**Verdict: `BUILD-RESOURCE` (the branch) + `BUILD-PROGRAM` × 4 + depth × 2.**
CMHA Hamilton is entirely absent from `data/local_resources.csv` as of 2026-08-20 — the single largest
organisational gap the 211 modality found, and it verifies clean.

**All six Red Book records loaded by me today, plus the org's own pages:**

| record | URL | HTTP | Last Full Update |
|---|---|---|---|
| Community Enrichment Services | `redbook.hpl.ca/node/28051` | **200** | **June 9, 2026** |
| Baldwin Housing and Community Support Program | `redbook.hpl.ca/node/39031` | **200** | September 4, 2025 |
| Mental Health and Justice Housing Support Services | `redbook.hpl.ca/node/28131` | **200** | September 4, 2025 |
| Mental Health Court Support Services | `redbook.hpl.ca/node/28136` | **200** | **July 14, 2026** |
| CMHA Peer Support Drop-In Services | `redbook.hpl.ca/node/41155` | **200** | **June 9, 2026** |
| Evening Social Recreation Rehabilitation Program | `redbook.hpl.ca/node/28126` | **200** | **June 8, 2026** |

Plus `https://cmhahamilton.ca/programs-services/community-enrichment-services/` **200 LOADED-OK** and
`https://cmhahamilton.ca/intac/` **200 LOADED-OK**.

**Org-level six tests**
| test | result |
|---|---|
| entity | CMHA Hamilton, with a published **Charitable Registration Number: 12658 3855 RR0001** on its own site — a hard entity leg |
| catchment | own footer, verbatim: > "**Serving Hamilton, Ancaster, Dundas, Flamborough, Glanbrook, and Stoney Creek**" |
| in-population | per programme, below — all six Red Book records carry quoted eligibility |
| contact | **131 John Street South, Hamilton ON L8N 2C3** · **(905) 521-0090** · info@cmhahamilton.ca · **Mon–Fri 08:00–16:00**, closed statutory holidays |
| currency | **`© 2026 CMHA Hamilton`** on its own site + four of six Red Book records updated in **June/July 2026** |

### Row-vs-depth, per programme — my recommendation
The test I applied: **would a caregiver need to be routed to this by name, with its own eligibility
and its own door?** If yes it earns a row; if it is an open-door activity with no gate, it is depth.

| # | programme | verdict | why |
|---|---|---|---|
| 1 | **Community Enrichment Services** | **`BUILD-PROGRAM`** | Own gated eligibility, own door (IntAc), long-term intensive case management. The flagship. |
| 2 | **Baldwin Housing and Community Support Program** | **`BUILD-PROGRAM`** | Housing with **three hard gates** a family must know before applying. |
| 3 | **Mental Health and Justice Housing Support Services** | **`BUILD-PROGRAM`** | A justice-involved + low-risk gate found nowhere else; a family cannot infer it. |
| 4 | **Mental Health Court Support Services** | **`BUILD-PROGRAM`** | Court-based, **its own phone (905-645-5252 ext 3662)**, freshest record of the six. |
| 5 | **Peer Support Drop-In Services** | **depth on the org row** | > "Open to all facing mental health challenges." No gate, no separate door, no separate number. |
| 6 | **Evening Social Recreation Rehabilitation Program** | **depth on the org row** | > "Program is designed for consumers of mental health services." No independent gate. |

**So: 1 org row + 4 programme rows + 2 depth items.** Not six rows, and not one.

### Quoted eligibility, verbatim, per programme (all re-read today)
1. **Community Enrichment Services** — > "Individuals **16 years of age and older**, with a **diagnosis of a serious mental illness/concurrent disorder from their family physician or psychiatrist**, who live in the City of Hamilton." Service, verbatim: > "A community-based program offering counselling and case management services to individuals with serious mental illness… Provides **long-term intensive case management** to individuals diagnosed with a combined or co-occurring **substance use disorder and/or gambling disorder** and serious mental illness." Goals include > "Reduce the likelihood of re-hospitalization". **Route**: > "All referrals are processed through IntĀc, call **905-528-0683**… Referrals accepted from medical professionals, social service agencies, family members, or from the individual. **Participation is voluntary.**" Fee: **None**.
2. **Baldwin Housing** — > "Open to Hamilton residents **age 16 and older** with serious mental illness **who don't require 24-hour support**. **All residents must have a clinical support system** such as a doctor, psychiatrist, or social worker, and those with a **history of drug/alcohol abuse must be involved in a recognized treatment program**." Fee: None. **Three gates; a family that does not know them applies and is refused.**
3. **Mental Health & Justice Housing** — > "Hamilton residents **16 years of age or older** with a serious mental illness, who are **currently involved with the criminal justice system and deemed low risk**." Fee: None.
4. **Mental Health Court Support Services** — > "Program is designed for individuals with a serious mental illness who become involved in the criminal justice system. **Eligibility varies by program, contact for details.**" Fee: None. Court services **905-645-5252 ext 3662**.
5. **Peer Support Drop-In** — > "**Open to all facing mental health challenges.**" Fee: None.
6. **Evening Social Recreation Rehabilitation Program** — > "Program is designed for **consumers of mental health services**." Fee: None.

**Every one of the six is free.** That is worth stating once at org level.

### Interactions
- **131 John Street South is a named, "fully accessible" Ontario Structured Psychotherapy delivery site** (H118). Wire it.
- CMHA Hamilton is one of the three IntAc providers (H163).
- CMHA branches appear in Fedcap's Employment Ontario provider directory (Brant-Haldimand-Norfolk and Niagara branches, not Hamilton).

### Caveat
The pool recorded `redbook.hpl.ca/node/27911`, `/27921`, `record/HAM1174` and `record/HAM0101` as
**SEEN-IN-SEARCH-INDEX-ONLY (403 to every fetch)**. I did not attempt them — the brief says record the
block and do not fight it. **That block is not a verified absence** and those four records may hold
further CMHA services.

## H165. Hamilton Program for Schizophrenia (HPS / HPFS)

**Verdict: `BUILD-RESOURCE`, at MEDIUM confidence, with the currency weakness written into the row.**

| test | result |
|---|---|
| entity | **strong, and non-self**: CMHA Hamilton's own live 2026 page names > "**Hamilton Program for Schizophrenia (HPS)**" as one of the three organisations providing Mental Health Intensive Case Management in Hamilton. That is a dated third-party corroboration from a body with no reason to list a defunct partner. |
| URLs | `https://www.hpfs.on.ca/` **200 LOADED-OK** (30,462 B) · `https://redbook.hpl.ca/node/41186` **200 LOADED-OK** (50,714 B) |
| catchment | Red Book: > "Areas Served: **Hamilton**" |
| in-population | Red Book: > "**Open to all adults with schizophrenia.**" |
| contact | **20 Hughson St. South, Suite 405, Hamilton ON L8N 2A1** · **905-525-2832** · fax **905-546-0055** · info@hpfs.on.ca (obfuscated on-site) · > "HPS is open **Monday to Friday 9:00am-5:00pm (Closed daily 12:00pm-1:00pm)**" |
| currency | **the weak leg — graded honestly below** |

### Currency, graded honestly as instructed
What actually exists as a dated artifact on `hpfs.on.ca` today:
- a footer reading **`HPFS © 2026`** — auto-generated, not a content date
- a live office-hours banner (present-tense, but undated)
- **posted governing documents that are all five to seven years old**: `AGRT_2019-22MSAA_HPS_FINAL_website.pdf`, `HPS Annual_Report_April_2019-March_2020.pdf`, `Hamiton-Program-for-Schizophrenia-Inc.M-SAA-CMHA.pdf`, plus two COVID-era resources (`Directory-of-Community-Services-covid-9-Apr-16.pdf`, `BounceBack-Tip-Sheet-Covid19-EN.pdf`)

**And a stale-governance signal the pool did not catch.** The homepage states, verbatim:
> "**HPS is accountable to the HNHB LHIN.** Please click here for our MSAA."
The LHINs were dissolved into Ontario Health. That is a governance claim that has been wrong for
roughly five years, sitting on the front page — the same failure shape as the CSCHN "RLISS" wording
the pool flagged, and a direct signal that this site is not maintained.

**So the row's currency rests on**: (a) CMHA's live 2026 page naming HPS as a current IntAc provider,
and (b) the Red Book record, > "Last Full Update: **November 3, 2025**". Both are third-party. **There
is no first-party dated artifact.** Write that into the row; set a refresh trigger; do not write
"verified current on the organisation's own site".

### Field-ready facts
- **route**: 905-525-2832, or through **IntAc** — HPS's own nav carries an "IntAc/Referrals" item, corroborating the IntAc relationship from the other direction.
- **cost**: Fee **None**.
- **services** named on its own site: Psychiatry · Case Management · Peer Support · Client Betterment Committee · Cottage Studio · Education · **Family Association** · Steering Committee.
- **the Family Association is caregiver-facing** — that is our user, and it is worth surfacing.
- **`francais.hpfs.on.ca`**: the pool recorded it as NOT-LOAD-CHECKED. **I did not check it either.** Not a verified absence; leave it unstored.
- **why the row is structurally load-bearing**: HPS is one of three IntAc member agencies. Dropping it would leave IntAc's routing description naming an organisation Layer 1 cannot resolve.

## H167. Barrett Centre for Crisis Support Services (Good Shepherd Centres)

**Verdict: `BUILD-PROGRAM`.**
**Moved: the own-site leg the pool never load-checked is now in hand, and it adds three contacts and a
2026-dated artifact.**

| test | result |
|---|---|
| entity | Good Shepherd Centres, own site |
| URLs | `https://goodshepherdcentres.ca/services/barrett-centre-for-crisis-support/` **200 LOADED-OK** (61,903 B) — **the pool's NOT-SEPARATELY-LOAD-CHECKED leg, now checked** · `redbook.hpl.ca/node/4716` (pool-loaded, LAST_UPDATED 2025-09-09; I did not re-load it) |
| catchment | Hamilton — the City's own Mental Health Street Outreach page names Barrett as its crisis route, and Good Shepherd is a Hamilton organisation |
| in-population | own site, verbatim: > "Barrett Centre for Crisis Support provides a safe environment in the community for individuals who are experiencing a mental health and/or substance use crisis **and who do not require a hospital stay**. **We serve all genders, 16 years of age or older.** Our confidential and **free** services are available **24 hours a day, 365 days a year**." |
| contact | **NEW — the pool had only the crisis line**: 24-Hour Crisis Line **905.529.7878** · **Toll-free 1.844.777.3571** · **Administration Office 905.529.4343** · **Fax 905.529.3993** · 126 Emerald St S, Hamilton ON L8N 2V5 (from Red Book) |
| currency | **first-party and 2026-dated**: the page publishes > "**Referral Form 2026 (fillable)**" and > "**Referral Form 2026 (PDF)**" |

### Field-ready facts
- **services, verbatim**: > "Telephone crisis assessment, intervention and support · In-person crisis counselling · **Short-term crisis stabilization bed stay (including police designated Safe Beds)** · Group counselling · Peer support drop-in group"
- **funder**, verbatim: > "The Barrett Centre is funded by the **Ontario Ministry of Health and Long-Term Care**." ⚠ MOHLTC was split into the Ministry of Health and the Ministry of Long-Term Care in 2019 — another retired-name artifact on a live page. Do not repeat the retired ministry name in a row.
- **⚠ an accessibility gate that is NOT on the org's own page.** Red Book carries: > "People who stay overnight at Barrett Centre must be able to **physically care for themselves or have supports in place**." That is a material caveat for our population and it is **third-party sourced only** — Good Shepherd's own page does not state it. Carry it, attributed, and set a trigger to confirm it first-party.
- **pairs with COAST**: COAST is the mobile crisis line, Barrett is the crisis-bed/short-stay counterpart, COAST's own page names Barrett as an onward connection, and the City names both.
- **a second Good Shepherd crisis line is published site-wide** and is a different service: **Women's Services Crisis 905-523-6277**. Do not merge.

## H169. Hamilton Peer Support Chapter — Parents for Children's Mental Health

**Verdict: `BUILD-PROGRAM`.** A caregiver-facing peer-support row, and our user IS the caregiver.

| test | result |
|---|---|
| entity | Parents for Children's Mental Health, hosted on Children's Mental Health Ontario's family site |
| URLs | `https://redbook.hpl.ca/node/37811` **200 LOADED-OK** (49,004 B) · `https://family.cmho.org/find-a-peer-support-chapter/` **200 LOADED-OK** (308,520 B) — **the pool's NOT-SEPARATELY-LOAD-CHECKED leg, now checked; the page lists "Hamilton" and "Hamilton (Virtual)" and publishes `hamilton@pcmh.ca`** |
| catchment | Red Book: > "Areas Served: **Hamilton**"; CMHO's own chapter finder lists a Hamilton chapter |
| in-population | > "**Open to all parents and caregivers of children with mental health challenges.**" Service: > "Monthly virtual meetings providing support, education, and empowerment to parents and families of children and youth who face mental health challenges." |
| contact | **hamilton@pcmh.ca** — **e-mail only, no phone published anywhere I loaded** |
| currency | Red Book > "Last Full Update: **September 11, 2025**"; CMHO's live chapter finder today |

**Field-ready facts**
- **when**: > "Wednesday: **19:00-20:30**, **1st Wednesday monthly**" — virtual.
- **cost**: Fee **None**.
- **route**: > "**Register online** or contact for information."
- **caveat**: **no phone.** Do not invent one. The row's only contact is `hamilton@pcmh.ca`. A caregiver with no e-mail cannot reach this chapter, and that limitation should be visible rather than papered over.

## H170. Rainbow's End Community Development Corporation

**Verdict: `BUILD-PROGRAM`.** A supported-employment route that is not an employment agency.

| test | result |
|---|---|
| entity | Rainbow's End Community Development Corporation |
| URLs | `https://redbook.hpl.ca/node/38426` **200 LOADED-OK** (49,355 B) · `https://rainbowsend.ca/work-volunteer-opportunities/` **200 LOADED-OK** (72,325 B) — **the pool's NOT-SEPARATELY-LOAD-CHECKED leg, now checked** |
| catchment | > "Provides job and volunteer opportunities for people **in Hamilton** who have a lived experience of mental illness." · > "Areas Served: **Hamilton**" |
| in-population | Red Book: > "**Open to all, applicants who have lived experience of mental illness will be given priority.** Although it is not necessary to have all the skills or experience listed in a job description, candidates do need to demonstrate that they are reliable and capable of doing work." Own site: > "Rainbow's End **prioritizes applications to work from people who have lived experience of mental illness.**" — the priority rule is confirmed **first-party**, which the pool did not have. |
| contact | **905-667-1840** · info@rainbowsend.ca |
| currency | Red Book > "Last Full Update: **November 7, 2025**". The own site carries live job/board application routes but **no date** — so currency is third-party. |

**Field-ready facts**
- **THE FIVE SOCIAL ENTERPRISES, now enumerated by name** (the pool had the count, not the list): > "**Mow-Town** – lawn maintenance and landscaping · **Colours Cafe** – cafe and food services · **Clean-up Crew** – janitorial services and outdoor clean-up · **Pins 'n Needles** – sewing · **Get R.E.A.L** – general labour"
- **route**: > "To apply for a posted position send in a cover letter and resume via email." The own site adds a **second, distinct route the pool missed**: applications **to join the board**, also by cover letter and resume. Board participation is a real inclusion pathway for someone with lived experience.
- **hours**: Mon–Fri 08:00–16:00. Fee: **None**.
- **why it matters**: this is **real paid work with mental-illness priority**, not a job-search service. It belongs in a different mental slot from PATH or March of Dimes employment services.
- **caveat**: **no street address published** in Red Book or on the page I loaded. Phone before travelling.

## H210. Autism Ontario — Hamilton

**Verdict: `BUILD-RESOURCE`.**
**Moved from `NEEDS-VERIFICATION` → `BUILD-RESOURCE`. Both of the pool's blockers cleared today.**

The pool graded this *"medium — local presence proven, local contact not"*, and my task brief told me
that if I could not establish a first-party Hamilton contact the honest answer was PHONE or BACKLOG,
and not to talk myself into shipping it. **I did establish one, first-party, plus a first-party
Hamilton catchment statement and a first-party dated artifact.** So it ships.

| test | result |
|---|---|
| entity | Autism Ontario, own site |
| URLs | `https://www.autismontario.com/region` **200 LOADED-OK** · `https://www.autismontario.com/region/south` **200 LOADED-OK** (67,290 B) · `https://www.autismontario.com/programs-services/under-18/service-navigation` **200 LOADED-OK** · `https://www.autismontario.com/search?search_api_fulltext=Hamilton` **200 LOADED-OK** · **`/chapters/hamilton` and `/regions/...` are 404 — the `/chapters/` scheme is RETIRED, never store it** · `wp-json` **404** (the site is Drupal, not WordPress — the brief's WordPress probe does not apply here) |
| catchment | **first-party, from Autism Ontario's own site search**: five Hamilton events published under Autism Ontario's own region–city naming convention, each prefixed **"South – Hamilton –"**. That is Autism Ontario stating, in its own naming, that Hamilton sits in its South Region. Corroborated third-party by the HWCDSB "2026 SEAC Membership" seat ("Adam S., Representative, Autism Ontario") and by Hamilton & District Extend-A-Family (our `loc_extend_a_family`) publishing Autism Ontario's service-navigation URL. |
| in-population | autism-specific by constitution; two of the five Hamilton events are explicitly scoped **"for Autistic Adults"**, and the linked service-navigation stream is scoped to families "accessing or interested in accessing" the Ontario Autism Program |
| contact | **`vanessa@autismontario.com`** — South Region's own published contact, verbatim: > "For any queries, please reach out to vanessa@autismontario.com" · French-language services: > "Pour les services en français, veuillez envoyer un courriel à **melanie@autismontario.com**" · fundraising@autismontario.com |
| currency | **strong and first-party**: five Hamilton events with **future dates**, read today — see below |

### The dated Hamilton artifact
| event (Autism Ontario's own title) | start date |
|---|---|
| South – Hamilton – A Hamilton Tiger-Cats Experience | **Wednesday, August 26, 2026, 6:00 PM** |
| South – Hamilton – Kyoto Claw Arcade for Autistic Adults | **Saturday, August 29, 2026, 11:00 AM** |
| South – Hamilton – Family Fun at Adventure Village in Hamilton | **Saturday, September 5, 2026, 10:00 AM** |
| South – Hamilton – Canadian Warplane Museum in Hamilton Family Tour | **Saturday, September 26, 2026** |
| South – Hamilton – Chocolate Truffle Making for Autistic Adults | **Tuesday, September 29, 2026, 6:00 PM** |

Five Hamilton-located, Hamilton-titled, future-dated Autism Ontario events is not "presence inferred
from a SEAC seat". It is the organisation running programming in Hamilton next week.

### Field-ready facts
- **store**: `https://www.autismontario.com/region/south` as the regional page and `https://www.autismontario.com/programs-services/under-18/service-navigation` as the OAP navigation stream. **Never store `/chapters/hamilton`.**
- **contact caveat**: **e-mail only — no Hamilton phone or address is published.** Say so plainly rather than borrowing the provincial number.
- **the OAP numbers on the service-navigation page belong to other bodies, not to Autism Ontario** — carry them as such: **AccessOAP, info@AccessOAP.ca, 1-833-425-2445** (registration, account, general OAP questions); **Central Resource Team, oap@ontario.ca, 1-888-444-4530** (registered with OAP but not yet connected to AccessOAP; childhood budgets and interim one-time funding).
- **South Region also runs**: a South Region Summer Camp and Children and Youth Programs, plus a South Region Facebook page and a volunteer application.
- **why it matters**: Antonio carries McMaster's OAP delivery but **no autism family association** for Hamilton, and "Autism Ontario" returned 0 hits across five prior finders. This closes a real blind spot.
- **caveat**: Red Book `node/18146` ("South Region, Autism Ontario") **403s to every fetch** — the pool recorded the block and I did not fight it. Not a verified absence; the first-party evidence above stands on its own.

---

# CLOSE-OUT

## (a) Verdict counts — 38 items

| verdict | n | items |
|---|---:|---|
| `BUILD-PROGRAM` | **21** | H096 Early Words · H098 SmartStart Hub · H099 School Based Rehab · H100 OH atHome School Health Support · H101 Technology Access Clinic · H102 Children's Developmental Rehab · H103 Infant-Parent Program · H108 OAP Entry to School · H109 OAP CMEY · H110 OAP Foundational Family Services · H118 OSP West · H119 COAST · H120 Homes for Special Care · H122 Adult Complex Wheelchair & Seating · H123 HHS Audiology · H167 Barrett Centre · H169 PCMH Hamilton chapter · H170 Rainbow's End · H234 CSCHN ergothérapie · H239 MCH CYMH Outpatient · H240 MCH CYMH Day Treatment |
| `BUILD-RESOURCE` | **9** | H094 ASCY · H095 (companion catchment fact on H094/H096) · H112 MCCSS West Region Hamilton Office · H125 St. Joseph's Hearing Aid Clinic · H127 Canadian Hearing Services Hamilton · H163 IntAc · H164 CMHA Hamilton branch · H165 Hamilton Program for Schizophrenia · H210 Autism Ontario (South Region / Hamilton) |
| `DEPTH-EDIT` | **2** | H097 → `loc_rjchc` (+ companion on the Early Words row) · H124 → `loc_rjchc` (ADP registrations) |
| `CORRECTION-EDIT` | **3** | H126 + H251 → `loc_oh_athome_hnhb` (one edit) · H232 → `loc_cscmonavenir_specialed` **and** `loc_csviamonde_specialed` (two edits) |
| `REJECT` | **1** | H131 CSCHN as an ORGANISATION row — language gate, not disability gate; ship the programme (H234) instead |
| `PHONE` | **2** | H111 Fedcap Canada · H235 CSCHN santé mentale enfance et jeunesse |

**Inside H164, the shape recommendation**: 1 org row + **4** programme rows (Community Enrichment ·
Baldwin Housing · MH & Justice Housing · MH Court Support) + **2** depth items (Peer Drop-In · Evening
Social Recreation). So the build writes **more rows than the verdict table's `BUILD-RESOURCE` count
suggests** — 4 extra programme rows from H164.

**Nothing here ships at low confidence.** Two items are carried at **medium** and are labelled in
place: **H125** (registry-only, no own-site leg) and **H165** (no first-party dated artifact, and a
five-year-stale governance statement on its own homepage).

## (b) Movement list — every verdict that differs from the pool's proposed disposition

| item | pool | mine | what moved |
|---|---|---|---|
| **H111** Fedcap | SHIP | **PHONE** | No dated first-party artifact exists anywhere on `fedcapcanada.org` — the only date on the whole site is a `© 2025` footer, read in August 2026, and news items are undated. `ontario.ca/page/employment-ontario` (Updated 2026-05-04) mentions neither Fedcap nor "service system manager". A **designation** claim cannot rest on a surviving website — that is the `United Way Halton & Hamilton` trap. Also: the live provider directory ships **`Lorem ipsum` placeholder text on every entry**. One call settles it. |
| **H131** CSCHN org | NEEDS-VERIFICATION | **REJECT (as org)** | Made the gap-filler's instruction explicit. `hnhbhealthline` record (Last Updated 2026-06-09) states > "Eligibility / Target Population: **Varies per program**" — no disability criterion anywhere. The org's gate is language. Ship H234 instead. |
| **H210** Autism Ontario | NEEDS-VERIFICATION | **BUILD-RESOURCE** | **Both blockers cleared.** A first-party South Region contact exists (`vanessa@autismontario.com`), and Autism Ontario's own site search returns **five Hamilton events titled "South – Hamilton – …" with future dates (2026-08-26 → 2026-09-29)** — first-party catchment *and* first-party dated currency in one artifact. `/chapters/` is confirmed retired (404); the site is Drupal, so the WordPress `wp-json` probe 404s and does not apply. |
| **H232** school boards | NEEDS-VERIFICATION | **CORRECTION-EDIT × 2** | Settled *and widened*. MonAvenir confirmed: CIPR, PEI and "Classe de préparation à la vie" are **all three absent** from the live page. Re-anchored to two PDFs linked from that same page — and `guide-see-cpv-CAA-2025.pdf` **carries the rename in its filename**: CPV → **Classe d'apprentissage alternatif (CAA)**. **And the critic's "Viamonde ROW STANDS" does not hold**: the critic checked PEI, found it, and stopped — **CIPR is absent from Viamonde's page too (0 occurrences)**, the page is renamed, the committee is renamed, and the row's "current 2025-26 plan" is stale against a live **Plan annuel 2026-2027**. Both boards need edits, not one. |
| **H235** CSCHN CYMH | NEEDS-VERIFICATION | **PHONE** | Blocker unchanged and re-confirmed today: the CYMH page's only published contact is **(905) 734-1141 poste 2222**, which the same page's footer identifies as the **Welland** number (Hamilton is 905-528-0163). PHONE items stay PHONE. |
| **H124** ADP registrations | SHIP (as an `adp_registration` row) | **DEPTH-EDIT `loc_rjchc`** | A registry entry cannot meet the six-test bar — no eligibility prose, no catchment, no currency of service. It is an attribute of an organisation we already carry, not a service a family attends. |
| **H097** routing rule | SHIP (new) | **DEPTH-EDIT `loc_rjchc`** + companion | It is a rule about two existing doors, not a third door. |
| **H164** CMHA | SHIP (org + six programmes) | **1 org + 4 programmes + 2 depth** | Peer Drop-In (> "Open to all facing mental health challenges") and Evening Social Recreation (> "designed for consumers of mental health services") have no gate and no separate door — depth, not rows. The other four each have their own eligibility and their own route. |

### Evidence-level movements that keep the pool's verdict but change what the build writes
These are not verdict changes, but a builder who follows the pool's field notes will get them wrong.

1. **H095 / H094 — the catchments are NOT on the programme pages.** I loaded all three ASCY programme pages today. The **BLV page and the Early Words page contain no catchment prose at all**. Storing them as the catchment source reproduces the uwhh failure shape. Catchment lives on the **ASCY homepage About block** and on the **IHP programme page**, corroborated by three separately-dated ministry pages (2025-10-15 / **2026-07-13** / 2026-01-20).
2. **H096 — `earlywords.ca` is a live 302, not a dead domain.** `http://earlywords.ca/` → **302 → `http://ascy.ca/`** → 200. `https://earlywords.ca/` fails at TLS with no HTTP status (which is what the sweep hit). DNS resolves; **MX is live Microsoft 365**. The instruction "do not store the domain" is right, but the *reason* is "no working HTTPS", not "the site is gone" — and `earlywrd@earlywords.ca` is now positively evidenced as a working mailbox, published by ASCY itself. Also: `ihp@earlywords.ca` is **not** on ASCY's contact page today — do not store it.
3. **H099 / H122 / H123 — the pool's currency claim is wrong.** "HHS sitemap lastmod 2026-08-17" is the lastmod of the **sitemap index**. Per-URL lastmods are 2025-01-15 (SBRS, CDRP, wheelchair clinic, CYMH outpatient — a shared bulk-migration date), 2025-11-18 (audiology), 2025-12-16 (TAC), 2025-10-29 (SmartStart), 2026-03-27 (autism), 2026-04-17 (IPP), **2026-08-14 (day treatment)**.
4. **H122 — catchment fails test 3 and the contact was incomplete.** No catchment prose exists on the page (its sibling TAC page has one, so this is a real asymmetry). New: **ext. 77128**, fax **905-577-8231**, "Level 1, inside Prosthetics & Orthotics Clinic", 08:30–16:30.
5. **H239 — `ext. 44446` is the wrong number on this row.** It is TAC's appointment-change line. The outpatient page publishes **ext. 77621** for both booking and questionnaire re-send. Also: **two sites** (MCH 1200 Main St W Level 3 Section G, and RJCHC Level 3), not one.
6. **H109 vs H108 — the OAP partner lists differ.** Niagara Children's Centre is an **ETS** partner but **not** a CMEY partner. The pool gave one list for both.
7. **H101 — there is a "not turned away" pathway the pool missed**: children who fail readiness get a caregiver workshop plus up to 3 clinic follow-ups, and can be re-referred. A row carrying only the gate tells a family the door is shut when it is not.
8. **H118 — the exclusion list, and one exclusion lands on our population**: > "**You have moderate or severe cognitive impairment.**" Plus 18+. This is exactly the title-implies / eligibility-excludes trap.
9. **H120 — do not store `hnhb.rehabcareontario.ca`**: it serves > "This website is in beta testing, please return in **March 2016**." at the top of the page today. Store the equivalent `hnhbhealthline.ca/displayService.aspx?id=179561` (loaded, 200). And the own-site page **contradicts** the record: > "works with **independently owned** group homes" vs > "**owns and operates** nine residential homes".
10. **H125 — ships on a registry alone**, with no own-site leg, no catchment and no first-party currency of the service. Labelled medium in place.
11. **H127 — my currency leg is inherited.** I corroborated CHS from the dated ministry registry but did **not** re-load `chs.ca/counselling` or the three Red Book records today. Re-load in the build or say so in the row. Also: the registry misspells the street ("**Dunburn** St S" → Dundurn), and `SGreeff@chs.ca` is a corporate ADP mailbox that also appears against CHS's **Toronto** registration — do not publish it to a family.
12. **H167 — three contacts the pool did not have** (toll-free 1.844.777.3571, admin 905.529.4343, fax 905.529.3993) and a **2026-dated** first-party artifact ("Referral Form 2026"). But its Red Book-only physical-self-care gate is **not** on the org's own page — attribute it.
13. **H163 — `905-528-0683` is not on CMHA's own IntAc page**; it is published on the Red Book records, explicitly labelled "(IntĀc)". Carry both numbers with their sources.
14. **H165 — the homepage states > "HPS is accountable to the HNHB LHIN."** The LHINs were dissolved into Ontario Health. A five-year-stale governance claim on the front page is a currency signal against the site, and the pool did not catch it.

## (c) Unsettled, and exactly what is missing

| item | what is missing | how to settle it |
|---|---|---|
| **H111 Fedcap** | Any dated confirmation — first-party or ministry — that Fedcap still holds the Employment Ontario SSM designation in 2026, and the current region list. | **Call 289-246-9063**: *"Is Fedcap Canada still the Employment Ontario Service System Manager for Hamilton, and which regions does that cover today?"* If yes → BUILD-RESOURCE, catchment **Hamilton, Niagara and Halton**, with the PATH / Community Living Hamilton / March of Dimes interactions wired. |
| **H235 CSCHN CYMH** | A Hamilton phone number or extension for francophone child & youth mental health. The page publishes only the Welland line. | **Call 905-528-0163**: *"Pour la santé mentale enfance et jeunesse à Hamilton, y a-t-il un poste à Hamilton, ou est-ce que le 905-734-1141 poste 2222 est la ligne d'accueil unique pour les deux sites?"* |
| **cost field** on H098, H099, H102 (and H239, H240) | None of these HHS pages states a fee. The pool flagged it on three and the pages still do not resolve it. | **One call, 905-521-2100 ext. 77950** covers H098/H099/H102: *"Is there any charge to a family for SmartStart Hub intake, School Based Rehabilitation Services, or the Children's Developmental Rehabilitation Program?"* Until then, leave cost blank — **do not write "free"**. |
| **referral route** on H239 and H240 | Neither CYMH page states **who may refer**. Do not write "self-referral" or "physician referral" — neither is evidenced. | **905-521-2100 ext. 77621**: *"Can a parent refer directly to the Child and Youth Mental Health Outpatient Clinic and to Day Treatment, or must the referral come from a physician or from Contact Hamilton?"* |
| **H127 CHS currency** | I did not re-load `chs.ca/counselling` or the three Red Book records today; the registry dates the ADP registration, not the counselling service. | Re-load `chs.ca/counselling` in the build, or write the inherited status into the row. |
| **H103 age band** | Nothing reconciles HHS's **0–30 months** with the provincial ICDP band of **birth to school entry** (and HHS's own Circle of Security workshop runs to age 6). | Not settleable from sources. **Carry both with their sources; do not average.** |
| **H122 catchment** | No catchment prose exists on the page. | Record "catchment not published; clinic located at RJCHC, Hamilton". Do not write a catchment string. |
| four Red Book records (`node/27911`, `node/27921`, `record/HAM1174`, `record/HAM0101`) | 403 to every fetch — the pool's block, which I did not fight per the brief. | **This is a recorded block, not a verified absence.** Further CMHA services may sit behind it. |
| `francais.hpfs.on.ca` | Never load-checked, by the pool or by me. | Not a verified absence. Leave unstored. |
| `healthcareathome.ca` legacy redirect | Our `loc_oh_athome_hnhb` note claims it "redirects here"; I did not re-test it today. | Re-test in the build or drop the claim. |

## (d) Six things the register does not contain, found while verifying — recommend to the pool as NEW candidates

I am **not** smuggling these into my verdicts. All were found on pages I loaded today for other items,
and none appears in the 284-candidate register.

1. **OAP Urgent Response Services (URS), Hamilton** — and it carries a routing trap: > "**Contact Brant** is the Lead Agency for URS in the communities of Brant, Haldimand-Norfolk, **Hamilton**, Mississaugas of the Credit First Nation, Niagara, and Six Nations of the Grand River." We carry `loc_contact_hamilton`; for OAP urgent response the lead is a **different body**. Eligibility: registered in OAP + high-risk factors that "have started or worsened in the last 14 days"; up to 12 weeks.
2. **OAP School Supports Program / Connections for Students** (McMaster) — a fifth OAP stream with its own referral form.
3. **Mobile Crisis Rapid Response Team (MCRRT)** — St. Joe's + Hamilton Police, **marked cruiser, dispatched from 911 calls**. Distinct from COAST, same clinical manager. The pool flagged it and did not model it.
4. **Community Mental Health Promotion Program (CMHPP) – City of Hamilton** — one of the three IntAc intensive-case-management providers, City-operated, **not in `data/local_resources.csv` as of 2026-08-20**.
5. **St. Joe's SCIS service cluster** — **Hamilton ACTT1 and Hamilton ACTT2** (both "serving City of Hamilton"), **Family Education Program for Schizophrenia (FEP)** with its own referral form, **Community Treatment Order (CTO) Program**, Schizophrenia Outpatient Clinic, **TOPSS**, three 24-bed inpatient units. **Assertive Community Treatment for Hamilton is a genuine hole in the register.**
6. **Easter Seals Recreational Choices Program** — up to **$250 per child** for a recreational summer programme, **application deadline July 1 each year**, published on the RJCHC CDRP page. A hard annual deadline we do not carry. (Related: the same page gives our carried `prog_hamilton_rap` a named contact — **Pat Mitchell, 905-546-2424 ext 4569** — and a **$100** cap.)

## (e) Method notes worth adding to the runbook

- **`ontario.ca` serves its 404 page with an "Updated: December 24, 2025" line in the body.** A grep for `Updated:` on an ontario.ca fetch will return a date for a page that does not exist. Check the HTTP status, not the date line.
- **A sitemap *index* lastmod is not a page lastmod.** WordPress/Yoast sites (HHS) publish a fresh index lastmod over child sitemaps whose per-URL lastmods are years older. Always descend to the child sitemap.
- **A shared lastmod across many unrelated pages is a migration timestamp, not a review date.** Four HHS pages share `2025-01-15`. Treat such dates as undated.
- **Test HTTP before concluding a domain is dead.** `earlywords.ca` fails at TLS with no HTTP status but 302s cleanly over plain HTTP. Two tools trying HTTPS first produced two "transport failures" and a wrong conclusion. Add `dig A` and `dig MX` — a live MX proves the e-mail is real even when the website is not.
- **Grep for EVERY fact a row sources to a URL, not the first one.** The Viamonde row was cleared because a check found PEI and stopped; CIPR was absent. **A partial hit is a fail.**
- **A retired name can survive in an upload path while the document itself carries the rename.** `guide-see-cpv-CAA-2025.pdf` is how the MonAvenir rename was found. **Read filenames.**
- **Host chrome can be a decade stale over current data.** `hnhb.rehabcareontario.ca` says "return in March 2016" above a record updated 2026-08-03. Judge the record, but store the maintained URL.
- **A registry's contact fields are corporate, not clinical.** The ADP comm-aids row for HHS lists a Prosthetics & Orthotics estimates mailbox. Never publish registry e-mail to a family.
- **`Lorem ipsum` in production is a maintenance signal.** Fedcap's live provider directory ships it on every entry.

## (f) Tool-call count

**~52 tool calls**: 46 Bash (all fetches, parsing and PDF extraction batched — typically 3–11 URLs
per call), 3 Read, 1 Write, plus 2 Agent launches that **failed immediately** with
`Concurrent subagent limit reached` (the wave had saturated the 20-agent pool). **No sub-agents ran;
all 38 items were verified by me directly.** No search cap was hit — I used **zero** WebSearch and
zero WebFetch calls, working entirely from UA-spoofed `curl`, the `data.ontario.ca` CKAN API, `dig`,
and local `python3` parsing.

**URLs loaded today: 71.** 63 × 200 with a real body, 5 × 404 (`ontario.ca/page/employment-services-transformation`,
`ontario.ca/page/find-employment-ontario-services`, `autismontario.com/regions`, `autismontario.com/regions/south`,
`autismontario.com/wp-json/...`), 2 × 302→200 (`earlywords.ca`, `www.earlywords.ca`), 1 × TLS failure with
no HTTP status (`https://earlywords.ca/`). **Zero Cloudflare interstitials, zero `r.jina.ai`, zero login
walls** — every 200 recorded above was verified by reading its body.

---

# §C. Providers and developmental-services agencies — respite, adult day, supportive housing, employment

**Verified live 2026-08-20.** Every URL below was loaded by me (or by my two sub-verifiers, whose
work I re-checked on the load-bearing facts) today. Statuses recorded are today's, not the sweep's.

Batch: 39 candidates. Sections: **A** the respite platform death and the Rygiel question ·
**B** the Community Living Hamilton programme layer (the org-vs-programme ruling) · **C** the
adult-day / DS-agency layer · **D** the AbleLiving cluster · **E** VON Hamilton · **F** supportive
housing · **G** employment · **H** the carried-org service lines.

---

# A. The shared respite platform — H147

## H147. respiteservices.com / supportyourway.ca — the platform is dead; Hamilton's door is not

**Verdict: `DEPTH-EDIT loc_rygiel_supports`** (+ a `PHONE` rider, below). The build adds the named
Hamilton respite contact and the three surviving funded doors to the Rygiel row, and records the
supportyourway.ca URL prohibition. **No new row.**

**Moved from `SHIP`** — three things moved.
1. **There is nothing to build.** The register's own `already_carried` field says the Rygiel row
   exists and the respiteservices route is stale. It is stale *in the register's prose*, not on
   disk: `loc_rygiel_supports` was already corrected on 2026-08-18 and its stored URLs are
   `https://rygiel.ca/` (both `overview_url` and `contact_url`). **No `rygiel.on.ca` URL and no
   `respiteservices` / `supportyourway` URL exists anywhere in `data/` as of 2026-08-20** (grepped
   `data/` for both strings today; the only hit is the corrective sentence already in the Rygiel
   row's `notes`). So the feared `CORRECTION-EDIT` is not needed — the correction already shipped.
2. **The supportyourway.ca diagnosis is half wrong and the half that is wrong matters.** The TLS
   failure reproduces exactly (below) — but `http://supportyourway.ca/Hamilton/respiteservices`
   does not merely "return 302", it 302s to a *live, loading destination*:
   `Location: https://www.respiteservices.com//Hamilton/respiteservices`, which follows to
   `https://www.respiteservices.com/index.html` **200, 40,354 bytes, the closure notice in the
   body**. supportyourway.ca is a **redirect alias for respiteservices.com**, not a separate dead
   service. One dead platform, two names. The register treated them as two findings.
3. **Rygiel's own site does not publish respite at all** — see the caveat below. That is the reason
   for the PHONE rider and it is not in the register.

### Six tests
| test | result |
|---|---|
| entity | Rygiel Supports for Community Living (the closure page's own wording); carried as `loc_rygiel_supports`, name "Rygiel Supports". Corroborated off-site by the respiteservices.com host table. |
| URLs | `https://respiteservices.com/hamilton` **301** · `https://respiteservices.com/index.html` **200 LOADED-OK** (closure notice in body) · `https://supportyourway.ca/...` **000, TLS `tlsv1 alert internal error`** (reproduced today, LibreSSL 3.3.6) · `http://supportyourway.ca/...` **302 → `https://www.respiteservices.com//Hamilton/respiteservices` → 200 LOADED-OK** · `https://rygiel.ca/` **200 LOADED-OK** (228,743 bytes) · `https://rygiel.on.ca/` **000 NXDOMAIN** (reproduced today) |
| catchment | respiteservices.com host table, verbatim rows: `Hamilton | Rygiel Supports for Community Living | Jennifer Steffler | jsteffler@rygiel.ca` |
| in-population | n/a — this is a matching platform, not a service. The three funded doors it points to are all DD-gated (DSO / Contact Hamilton / CLH). |
| contact | Rygiel 905-525-4311 · info@rygiel.ca · 220 Cranbrook Drive, Hamilton ON L9C 5V7 · jsteffler@rygiel.ca |
| currency | **first-party dated:** rygiel.ca post "Letter to Our Neighbours" **2026-06-19** (from `rygiel.ca/wp-json/wp/v2/posts`, `"date":"2026-06-19T14:00:42"`). The closure notice itself is dated by its own text, *"effective April 1, 2025"*. |

### The closure text, verbatim from the body loaded today
> "Thank you for your involvement with RespiteServices.com / SupportYourWay.ca, whether you are
> seeking or providing direct support in Ontario. Unfortunately, effective April 1, 2025, this site
> no longer operational. The Geneva Centre in Toronto, which has hosted the site since its launch,
> has made the difficult decision to end their role as owner and host of this site. Please contact
> your local host agency for further information regarding supports in your community. Recognizing
> the importance of this service to families across the province, alternative solutions are being
> explored."

### Field-ready facts
- **Phrase it as a dated state, not as a dead link.** "The province-wide respite matching site
  (RespiteServices.com / SupportYourWay.ca) stopped operating on 1 April 2025. In Hamilton the
  local doors are still open."
- **Never store a `supportyourway.ca` URL.** TLS fails for every client; the plain-http alias only
  bounces you to respiteservices.com anyway, so there is nothing a stored URL could buy.
- **The three funded doors, to be named in the row:** adults → DSO Hamilton-Niagara
  **1-877-376-4674** · children/youth → Contact Hamilton **905-570-8888** · purchasable →
  Community Living Hamilton **905-528-0281**. All three re-confirmed today from CLH's own respite
  pages (see H207) — i.e. from a source independent of the dead platform.
- **⚠ Caveat a builder must not smooth over.** *Rygiel's own website publishes no respite service.*
  I enumerated `rygiel.ca/wp-json/wp/v2/pages` (30 pages) and ran the site's own search for
  "respite": **zero respite pages, zero respite mentions on the homepage or on `/resources/`.**
  The only evidence that Rygiel is Hamilton's respite host agency is the *defunct platform's own
  closure page*. Do not write "contact Rygiel for respite" as though Rygiel advertises it.
- **Legal name:** the closure page and rygiel.ca's own body both use **"Rygiel Supports for
  Community Living"**; the carried row's `name` is the short form "Rygiel Supports". Worth
  aligning `name` to the full form and keeping "Rygiel" as `short_name`.

### PHONE rider
**905-525-4311** — *"Do you still operate the Hamilton respite registry that RespiteServices.com
handed off in April 2025, is Jennifer Steffler still the contact, and how does a family reach it
now that the website is gone?"* Until that is answered, the row should route families to the three
funded doors first and name Rygiel second.

---

# B. Community Living Hamilton — the programme layer (H204–H209)

CLH is carried as `loc_community_living_hamilton` (`administers_programs: prog_special_needs_resourcing`,
address 191 York Blvd, phone 905-528-0281, verified 2026-06-02). Six candidates sit under it. I ruled
each one explicitly against the wave's rule of thumb — *own eligibility gate + own intake route + own
cost model = a row; a one-sentence service line = depth.*

**All eight CLH URLs loaded 200 today**, bodies read (sizes 35–58 KB):
`/services-supports/for-adults/passport-ssah-fund-management/` · `/services-supports/fee-for-service-programming/` ·
`.../in-the-know-on-the-go/` · `.../dragonfly-summer-adventures/` ·
`/services-supports/for-adults/overnight-childrens-respite-charlton/` ·
`/services-supports/for-children-youth/childrens-day-respite/` ·
`/services-supports/for-children-youth/child-care-supports/` ·
`/services-supports/for-employment/employment-services/`. `communitylivinghamilton.com/respite/` **404**.

**Contact fact the register does not have:** CLH's e-mail domain is **`clham.com`**, not
communitylivinghamilton.com. The Employment page's contact address is Cloudflare-obfuscated; decoded
from `data-cfemail` it is **info@clham.com**. Fax 905-528-5156.

---

## H204. Passport & SSAH Fund Management

**Verdict: `BUILD-PROGRAM`.** A new row. It has its own gate (holding Passport or SSAH), its own
route (Coordinator of Community Resources), and its own — published — price. Textbook row.

### Six tests
| test | result |
|---|---|
| entity | Community Living Hamilton, carried org, page under its own domain |
| URLs | `communitylivinghamilton.com/services-supports/for-adults/passport-ssah-fund-management/` **200 LOADED-OK** (35,323 bytes, body read) |
| catchment | Hamilton — the page footers the org address "Community Living Hamilton, 191 York Blvd., Hamilton, ON, L8R 1Y6" |
| in-population | > "help you make the most of your Passport or Special Services at Home (SSAH) funding" — the gate is holding MCCSS individualised funding, itself DD-gated. Passport 18+, SSAH 0–17: **the row therefore spans both sides of the 18 transition**, which almost nothing else does. |
| contact | 905-528-0281 ext. 262 (Coordinator of Community Resources) · info@clham.com |
| currency | live page; org-wide dated artifacts (2026–2029 Strategic Plan and 2025-26 Annual Report uploaded 2026/07). Weakest currency leg in the CLH cluster — no date on the page itself. |

### Field-ready facts
- **cost**, verbatim: > "Passport fund management services is offered at fee of just 10% of the
  total cost of funds spent, making it a flexible option that adapts to your actual usage."
- **the fact that decides whether a low-income family can use Passport at all**, verbatim:
  > "Community Living Hamilton will front the cost of any eligible purchases, programs, and
  > services—and handle all the paperwork and claims—so you're never stuck paying out of pocket or
  > navigating the process on your own."
  Passport is a **reimbursement** programme. A family without float cannot use it. Cost-fronting is
  the workaround, and it is the single most useful sentence in this whole batch.
- **⚠ do not generalise the 10%.** The page prices **Passport** fund management only. It names SSAH
  in the same breath but **publishes no SSAH fee**. Write "10% for Passport fund management; ask
  about SSAH".
- **route**: 905-528-0281 ext. 262; the page also points to the **Passport One** website for
  building your own plan.
- **interactions**: pairs with the carried Passport rows; also the comparison partner for
  **H139 S.A.I.L.**, which offers Passport brokerage but publishes no fee (see G/H139).

---

## H205. In The Know & On The Go — **`BUILD-PROGRAM`**

### Six tests
| test | result |
|---|---|
| entity | CLH; venue 191 York Blvd |
| URLs | `.../fee-for-service-programming/in-the-know-on-the-go/` **200 LOADED-OK** (58,345 bytes) · parent `/fee-for-service-programming/` **200 LOADED-OK** |
| catchment | Hamilton (org address on page; sessions run at 191 York Blvd. and around the city) |
| in-population | verbatim: > "In The Know & On The Go sessions and outings are available to adults and transitional age youth (18+) with a developmental disability and are an allowable expense under Passport and SSAH." |
| contact | 905-528-0281 ext. 262 |
| currency | **strongest in the batch** — a live registration calendar with future-dated sessions running to **28 November 2026**, loaded today |

### Field-ready facts
- **cost — live prices read today** (the register had five; there are ten):
  multi-week: Community Kitchen – Foods of the World, 8 wks, **$680** (Tue, Oct 6–Nov 24, 18:00–21:00) ·
  Mixed Social 8 wks **$520** (Wed, Oct 7–Nov 25) · Men's Club 8 wks **$520** (Thu, Oct 8–Nov 26) ·
  Ladies Night 8 wks **$520** (Fri, Oct 9–Nov 27) · Coffee Social 8 wks **$320** (Sat, Oct 10–Nov 28, 11:00–13:00).
  single-day outings: Elvis Tribute & Luncheon **$170** (Aug 26) · Royal Botanical Gardens **$75** (Sep 5) ·
  Hot Wheels Monster Trucks **$80** (Sep 13) · Locke Street Festival **$60** (Sep 20) ·
  The Beatle Band at the Zoetic **$100** (Sep 26).
- **⚠ carry the shape, not the calendar.** The session list turns over every term. The durable facts
  are: single-day outings ≈ **$60–$170**, multi-week evening sessions ≈ **$320–$680 for 8 weeks**,
  all Passport/SSAH-allowable, 18+ DD, register online per session. A row that hard-codes
  "Elvis Tribute, $170" is wrong by October.
- **why it matters**: this is the concrete answer to *"what can I actually spend Passport on in
  Hamilton"* — a question Layer 1 currently answers only in the abstract.

---

## H206. Dragonfly Adventures — **`BUILD-PROGRAM`**

Kept as a **separate row from H205** deliberately: different site (22 Leeming St.), different
manager and phone (905-961-7122, not ext. 262), different cost model (flat weekly, not per-session),
different season. A family asking "is there a summer programme for my 19-year-old" and a family
asking "is there something on Thursday evenings" are asking different questions.

### Six tests
| test | result |
|---|---|
| entity | CLH |
| URLs | `.../fee-for-service-programming/dragonfly-summer-adventures/` **200 LOADED-OK** (42,788 bytes) |
| catchment | Hamilton; venue 22 Leeming St. |
| in-population | verbatim: > "Dragonfly Adventures sessions are available to adults and transitional age youth (18+) with a developmental disability and are an allowable expense under Passport and SSAH." |
| contact | Manager of Client Services **905-961-7122** |
| currency | live sessions **August 10–14, 17–21, 24–28, 2026** with open registration, loaded today |

### Field-ready facts
- **cost**: **$950 per week**, Monday–Friday **08:30–15:30**, per the page ("All sessions run Monday
  to Friday, 8:30 a.m. to 3:30 p.m.").
- **⚠ NAME-VS-ELIGIBILITY TRAP, and it runs the opposite way to the usual one.** "Dragonfly
  Adventures" reads as a children's camp. The eligibility says **adults and transitional-age youth
  18+**. A caregiver of a 22-year-old would skip it on the name.
- **⚠ REFRESH TRIGGER — 2026-08-28.** Today is 2026-08-20: Week 5 is running, Week 6 (Aug 24–28) is
  the last session on the page. **Phrase the row true in both windows**: it is an annual summer
  week-long day programme, currently in its final 2026 week; after 28 August 2026 the page will show
  no open sessions until the 2027 calendar posts. Do not ship the words "Registration is OPEN" as a
  standing fact.
- **fills a real hole**: Layer 1 carries `prog_hamilton_camp_kidaca_support` (a *children's* camp
  subsidy) and nothing for adult/transitional-age summer programming.

---

## H207. Adult Respite + Child & Youth Respite (Charlton site) — **`BUILD-PROGRAM`** (one row, two streams)

**Both pages loaded and read today.** This is the strongest single answer to the `respite_provider`
cell, and the two-doors fact is the part a generic answer gets wrong.

### Six tests
| test | result |
|---|---|
| entity | CLH, Charlton site |
| URLs | `/services-supports/for-adults/overnight-childrens-respite-charlton/` **200 LOADED-OK** (35,330 bytes) · `/services-supports/for-children-youth/childrens-day-respite/` **200 LOADED-OK** (46,621 bytes) · `communitylivinghamilton.com/respite/` **404** |
| catchment | Hamilton (org footer address on both pages) |
| in-population | adult stream, verbatim: > "Adult Respite offers just that: peace of mind for families, and a fun, enriching experience for adults with developmental disabilities." · child/youth stream, verbatim: > "Caring for a child with an intellectual or developmental disability can be deeply rewarding, but it also comes with extra responsibilities and daily demands." |
| contact | 905-528-0281 |
| currency | current 2026 site rebuild; org 2026/07 document uploads. No date on the pages themselves — the weak leg. |

### Field-ready facts
- **TWO DIFFERENT DOORS — quoted from the two pages, and this is the point of the row.**
  Adults: > "By referral from the Developmental Services Ontario Hamilton – Niagara Region office at
  1-877-376-4674." Children/youth: > "By referral from Contact Hamilton at 905-570-8888".
  A family with a 17-year-old and a family with a 19-year-old go to *different agencies*.
- **ages, verbatim**: Day Respite — > "Our Charlton site offers weekend day respite for kids aged 6
  to 18 … available on Saturdays and Sundays throughout the year." Overnight — > "Open to children
  and youth aged 6 to 21, overnight respite includes meals, activities, and 24/7 support … available
  on weekends, holidays, March break, and over the Summer and Winter breaks." **Note the overnight
  band runs to 21, three years past the day band** — a fact that keeps a family in service through
  the transition years.
- **fee-for-service, both streams, verbatim**: adult — > "Adult Respite is also available on a
  fee-for-service basis—ideal for individuals with Passport funding." child/youth — > "Child and
  Youth Respite is also available on a fee-for-service basis—ideal for families with SSAH funding".
  **NO RATE IS PUBLISHED for either.** → PHONE rider, 905-528-0281: *what is the hourly / per-day /
  per-overnight fee-for-service rate for adult respite and for child & youth respite?*
- **⚠ URL TRAP for the builder.** The adult page's slug is
  `/for-adults/overnight-childrens-respite-charlton/` but the page renders **"Adult Respite"**. Do
  not label the stored URL from the slug.
- **⚠ a dead link on CLH's own page.** The child/youth page routes families to
  `http://contacthamilton.com/main/`. Our carried `loc_contact_hamilton` stores
  `https://contacthamilton.ca/`, which is correct. Store ours, not theirs.
- **interactions**: `loc_contact_hamilton` (carried) is the children's door; `loc_dsohnr` (carried)
  is the adult door. This row is where those two carried intake bodies finally do visible work.

---

## H208. Children's Inclusion Services / Special Needs Resourcing

**Verdict: `DEPTH-EDIT prog_special_needs_resourcing`** (+ a second `DEPTH-EDIT loc_community_living_hamilton`).
**Not a new row.**

**Moved from `SHIP` (BUILD-PROGRAM)** — and the reason is the most important thing in this section.
**The sweep's headline is half true.** It is true that the *City* does not publish who holds the
Special Needs Resourcing contract, and true that finder 06 closed finder 04's open lead from CLH's
own page. It is **not** true that this is a hole in Layer 1. As of 2026-08-20 `data/programs.csv`
line 109 already carries `prog_special_needs_resourcing`, and its `notes` field already says,
verbatim:

> "ONE province-wide program (MoE/CWELCC-funded, CMSM-administered), delivered under local brands:
> **Hamilton=Community Living Hamilton**; Toronto='Every Child Belongs'; Peel='PIRS'…"

and `loc_community_living_hamilton` already carries `administers_programs: prog_special_needs_resourcing`
plus the note *"Also delivers Special Needs Resourcing to licensed child-care providers"*. Building a
second row would duplicate a carried programme. What the CLH page genuinely adds is four facts the
carried row does not have — and one of them is worth more than the row would have been.

### Six tests
| test | result |
|---|---|
| entity | Community Living Hamilton (carried) — and the page's partner list independently matches finder 04's separately-built Hamilton lead-agency map, which is the corroboration leg |
| URLs | `communitylivinghamilton.com/services-supports/for-children-youth/child-care-supports/` **200 LOADED-OK** (36,208 bytes, body read today) |
| catchment | verbatim: > "Community Living Hamilton is proud to have been selected as the provider of Special Needs Resourcing in the City of Hamilton." |
| in-population | functional, not diagnostic: > "we provide responsive, high quality, accessible and increasingly integrated early learning opportunities for children and their families" / > "supports licensed childcare settings in creating welcoming, inclusive environments for children of all abilities" |
| contact | **Children's Inclusion Services team, 905-528-0281** |
| currency | current 2026 site rebuild (org-wide 2026/07 uploads). No date on the page. |

### What the DEPTH-EDIT adds
1. **The Hamilton programme has a name we can print: "Children's Inclusion Services."** The carried
   row only knows the delivery agent, not what a Hamilton parent will hear it called.
2. **The mechanic, verbatim — and it corrects a near-universal parental assumption:**
   > "a childcare provider or Resource Consultant can request enhanced classroom support. This may
   > include the time-limited assignment of an **Inclusion Facilitator to assist the entire
   > classroom—not just one child**—by modeling inclusive practices and supporting adaptations that
   > benefit everyone."
   Families ask for SNR expecting a 1:1 aide. **It is not a 1:1 aide, and it is time-limited.**
   Telling a parent that before they ask is worth more than the row.
3. **The named partner set**, verbatim: > "Alongside our partners, including Ron Joyce Children's
   Health Centre, Early Words and Affiliated Services for Children & Youth". Two roles on the
   ground: **Resource Consultants** and **Inclusion Facilitators**.
4. **The transition hook**: > "assist with transitions—such as moving into the school system."
5. **A direct phone into the programme** (905-528-0281, Children's Inclusion Services team) where
   the carried row has only "the child-care programme refers".

### ⚠ one thing the register asserts that the page does not
The register records "free to families (CMSM-funded)". **The CLH page says nothing about cost.**
The "free" fact is carried provincially on `prog_special_needs_resourcing` and is fine to keep —
but do not cite the CLH page for it.

---

## H209. Employment Access Program + Transitional Employment Program — **`BUILD-PROGRAM`**

One row, two streams, because the whole value is the contrast between the two gates on one page.

### Six tests
| test | result |
|---|---|
| entity | CLH |
| URLs | `.../for-employment/employment-services/` **200 LOADED-OK** (53,204 bytes) |
| catchment | Hamilton (org footer address) |
| in-population | **two gates, both verbatim.** Employment Access: > "support individuals aged 16 and up with a disability in finding meaningful employment" — **any disability, 16+.** Transitional Employment: > "If you're 18 or older and have a developmental disability, our Transitional Employment Program can help you take the next step toward meaningful work." — **developmental only, 18+.** |
| contact | Community Placement Specialists, **905-528-0281**, e-mail **info@clham.com** (decoded from the page's Cloudflare `data-cfemail` obfuscation) |
| currency | current 2026 site. No page date — medium currency. |

### Field-ready facts
- **why two gates on one page is the whole point**: a physically disabled 17-year-old qualifies for
  Employment Access and **not** for Transitional Employment. A 19-year-old with a developmental
  disability qualifies for both. No other row in Layer 1 makes that distinction locally.
- **the benefits hook, verbatim**: the Employment Access supports list includes > "Accessing
  financial supports (including **ODSP Employment Start-Up Benefits**)" — a direct join to carried
  ODSP rows.
- **on-site**: a > "fully accessible Employment Services Centre" with computers, printers, fax,
  resume software and a job board; plus regular workshops (job readiness, interviews, networking,
  workplace safety, job retention).
- **Transitional Employment content**: pre-employment training, **volunteer placements**, practical
  workshops, one-on-one coaching. Note it is *unpaid volunteer placement*, which is the honest
  contrast with **H190 Goodwill Pathways**, where the placement is paid.
- **cost / funder: not stated on the page.** Medium confidence on both. Do not write "free".

---

# F-preview. Access to Housing — the by-product that outranks the candidate that produced it

Chasing H279 (below) put me inside the City's **ATH Building Selection Form – January 2026**
(`https://www.hamilton.ca/sites/default/files/2026-02/supportedhousing-access-to-housing-market-rent-building-selection-form-2026.pdf`
— **200, application/pdf, 711,407 bytes, 23 pages, text extracted today**; note the filename says
"market-rent" but the document's own title line is **"Building Selection Form for Rent-Geared-to-Income
(RGI) Housing"**). The same table is embedded in the carried `apply_url` package PDF
(**200, 1,392,532 bytes, 39 pages**), so the carried URL is still good.

**Verdict: `DEPTH-EDIT prog_hamilton_access_to_housing`.** Four facts, none of them on the carried row.

Our side, verbatim from the carried row (`data/programs.csv`, `last_verified_date` 2026-06-02,
`confidence: medium`):
> "There is a special-needs / modified-unit stream for people who need an accessible unit, plus
> priority categories for certain situations. Income and assets must be below provincial limits, and
> waitlists are long."

The City's side, verbatim from the January 2026 form:
1. **The one-offer rule — a trap that can cost a family its place, and we do not carry it:**
   > "You will only receive one offer of RGI housing. If you refuse this offer, you will be removed
   > from the ATH wait list."
   (The social-housing web page phrases it slightly more softly: *"If you do not accept this offer,
   you may lose your place on the wait list and your application may be cancelled."*)
2. **The modified-unit mechanic is a per-building attribute you select for, not just a form:**
   > "This symbol means the building has one or more modified units. The number in the column shows
   > the size of unit(s) that has modifications. If you have special needs, please submit a
   > completed Special Needs Form to ATH."
3. **There is a supportive-housing marker inside the registry** — directly disability-relevant and
   entirely absent from our row:
   > "This symbol means the Housing Provider has permanent supportive housing which combines
   > affordable rental housing with on-site wellness-based supports."
4. **The household-type designations that decide whether a building is even selectable:**
   > "All — Housing is available for eligible singles, couples, families and seniors" ·
   > "Seniors — Senior housing is for households that are seniors age 59.5+ years or 65+ years and
   > older looking to live in designated senior social housing" ·
   > "Women Only — Housing is for women only aged 40 – 59 years old."
   Plus the base gate from the City page: > "Be 16 years of age or older and be able to live
   independently".
   **"Able to live independently" is a functional screen sitting at the front of Hamilton's entire
   subsidised-housing system**, and a caregiver planning for an adult child needs to meet it before
   they fill in anything.
5. **Submission is offline only**: > "Applications cannot be submitted online." Mail, fax
   (905-546-2809) or in person at 350 King St East, Suite 110 (First Place). ATH 905-546-2424
   ext. 3708 · ath@hamilton.ca. And: > "ATH is not a landlord and does not offer housing to
   applicants. They can not predict or guess when you will be housed."
6. **URL to add**: the Special Needs / Modified Unit Request form is separately downloadable —
   `https://www.hamilton.ca/sites/default/files/2026-02/supportedhousing-special-needs-modified-unit-request-form-jan2026.pdf`
   (**200 LOADED-OK**), alongside the Building Selection Form. Both are **required companions** to
   the application the carried row already stores.

---

## H279. Heritage Green Seniors Apartments

**Verdict: `REJECT — out of population; the disability door does not exist in the source that sets
the rent.`**

**Moved from `NEEDS-VERIFICATION` (with a strong steer toward shipping it attached to
`prog_hamilton_access_to_housing`)** — the City relationship is real, and it is what kills the item.

The register's case rested on one line in one registry record:
> Red Book 5641, verbatim: "Open to individuals with disabilities **or** adults 59 years of age or
> older." · "Fee: Service — **Rental rates are as directed by the City of Hamilton**, contact for
> details."

I verified the City side, which is exactly what the register asked for. The City's own
**ATH Building Selection Form – January 2026** lists the building, and it settles the household type:

> `Heritage Green Seniors | 351 Isaac Brock Dr. | 1, 2 [bedroom] | 110 units | Apt | **Seniors 65+** | 1`

(the trailing `1` is the modified-unit column — the building does have 1-bedroom modified units, and
an elevator.)

So: **the "as directed by the City of Hamilton" claim is TRUE** — it is an ATH/RGI building, 110
units, in the registry we already carry. And **the disjunctive disability door is contradicted by
the authoritative source.** The City designates it **Seniors 65+**. Our V1 population bound is
**age ≤ 65**. A person with a disability under 65 cannot select this building through ATH, which is
the only way its RGI rent is obtained.

### Six tests
| test | result |
|---|---|
| entity | ⚠ **the apartments have no first-party web presence at all.** `hgseniorcare.ca` **200 LOADED-OK** (51,195 bytes) is *exclusively* the 167-bed long-term-care home: > "Heritage Green Nursing Home is a prestigious, three-story, 167-bed facility". I enumerated every link on it (`ADOA.html`, `About.html`, `admission.html`, `Nursing-Care.html`, `culinary.html`, `jobs.html`, four PDFs…): **no apartments/retirement page exists.** No sitemap.xml. Red Book names the offering organisation as "Heritage Green Long Term Care Centre". |
| URLs | `https://redbook.hpl.ca/node/5641` **200 LOADED-OK** · `https://hgseniorcare.ca/` **200 LOADED-OK** (LTC home only) · `https://www.hgseniorcare.ca/` **200**, same body |
| catchment | Red Book Areas Served "Hamilton" — fine, not the problem |
| in-population | **FAILS.** Registry says disabilities-or-59+; the City's own January 2026 RGI form says **Seniors 65+**. Where two current sources disagree, the one that administers the rent wins. |
| contact | 905-573-7177 · info@hgseniorcare.ca · Fina Lizondro, Superintendent |
| currency | **FAILS the first-party test.** The only dated artifact is Red Book "Last Full Update: July 6, 2026" — a registry, and per the brief a registry proves existence and catchment, **never currency**. There is no first-party dated artifact for the apartments because there is no first-party page. |
| address | ⚠ Red Book says **353** Isaac Brock Dr; the City's form says **351** Isaac Brock Dr. Unresolved, and moot given the reject. |

### Independent legs behind the reject (three, method named per leg)
1. **City RGI Building Selection Form, Jan 2026** — PDF downloaded and text-extracted today: household type **Seniors 65+**.
2. **City RCF (Residential Care Facilities) subsidy directory** — `hamilton.ca/...residential-care-facilities-subsidy-program` **200 LOADED-OK** via UA-spoofed curl, full 44-row table parsed today: **Heritage Green is not on it** (the only "Heritage Green" string on the page is *Heritage Green Sports Park* in the site-wide mega-menu — a false positive the builder should know about).
3. **HNHB healthline A–Z, letter H** — plain curl: the only Heritage Green entity indexed is **"Heritage Green Nursing Home"**. The apartments are not an HNHB-listed service.

### What survives the reject, and should be carried
The *shape* the register spotted is real and worth keeping as a note on
`prog_hamilton_access_to_housing`: **Hamilton's RGI stock contains "Seniors" buildings at two
different age floors (59.5+ and 65+)**, so a 60-year-old with a disability is selectable for some
seniors buildings and not others, and **buildings with modified units are marked per-building on
the Building Selection Form**. That is the durable, useful version of this candidate. The building
itself is out.

---

# G. H139. S.A.I.L. Special Needs Services — settling the `respite_provider` cell

**Verdict: `BUILD-RESOURCE`** (`service_provider`, purchasable/private) **+ a `PHONE` rider for
every price.** **Moved from `NEEDS-VERIFICATION`** — the own-site read settles it, and it moves four
facts at once.

**The ruling the brief asked for: S.A.I.L. is a private pay-for-service operator that is
Passport-purchasable — not a funded door.** It has no charity registration, no funder, no MCCSS or
CMSM claim, a gmail contact address, and a Squarespace storefront with a `/cart` and a `/store`.
But it names Passport explicitly and sells *brokerage*, and this project's rule is that a
purchasable provider is a legitimate provider surface. **It therefore does NOT discharge the
`respite_provider` coverage cell.** That cell is filled by the funded doors — CLH (H207), Lynwood
Charlton Forest Avenue (H270), VON (H150/H151) and Mishka (H148). S.A.I.L. is the paid option you
name *after* those, for a family whose funded respite is capped or waitlisted.

### Six tests
| test | result |
|---|---|
| entity | org "S.A.I.L. Special Needs Services"; the Red Book *service* record is titled "S.A.I.L. Support Services" and the website brands itself "Sail Support Services". Three names, one operator — carry the aliases. |
| URLs | `https://redbook.hpl.ca/node/41192` **200 LOADED-OK** (record read) · `https://sailspecialneedsservices.ca/` **200 LOADED-OK → www.**, 368,083 bytes, body read · `/about` **200** · `/services` **200** · `/store` **200** (empty: "No results found") |
| catchment | ⚠ **two current sources disagree.** Red Book Areas Served: "Hamilton". Own site: > "respite and day programs for autistic children, teens, and adults **across Ontario**" and > "flexible, compassionate respite care for individuals of all abilities **across Hamilton and Stoney Creek**". Carry Hamilton/Stoney Creek as the real service area; treat "across Ontario" as marketing. |
| in-population | Red Book, verbatim: > "Open to all adults with developmental disabilities and their families." Own site, verbatim: > "provides supportive respite and day programs for **autistic children, teens, and adults** across Ontario" and > "reliable, high-quality support for individuals with developmental disabilities". Both in-population; **the own site is materially wider than the registry — children and teens, not adults only.** |
| contact | **905-979-0307** · sailspecialneedsservices@gmail.com · Day Program **420 Crerar Dr, Hamilton ON L9A 5K3** · Red Book address 102 Athenia Dr, Stoney Creek ON L8J 1S8 |
| currency | first-party: `sitemap.xml` `<lastmod>` **2026-05-20** for `/home`, `/about`, `/services`; `/contact` 2026-04-13. Weak but first-party. Red Book Last Full Update 2025-11-10. |

### Four things that moved against the register
1. **A second address the register does not have** — a **Day Program at 420 Crerar Dr, Hamilton
   L9A 5K3**, published in the footer of every page. The register carries only the Stoney Creek
   residential address. There is also an unnamed "Support Home" for overnight stays.
2. **Ages** — registry says adults; the own site says children, teens and adults.
3. **It sells Passport brokerage**, verbatim: > "Our Brokerage Services help families navigate the
   often complex process of accessing and managing funding supports. We provide guidance with
   applications, including Passport funding, and assist in organizing and allocating funds".
   **This is the direct competitor to H204 (CLH's 10% fund management)** — and the comparison a
   family most wants is exactly the one nobody can make, because **S.A.I.L. publishes no price for
   anything**: not respite, not the day programme, not brokerage. Red Book Fees = "Service", amount
   blank; the site's own store is empty.
4. **The respite menu, verbatim** (worth carrying, it is unusually flexible):
   > "Hourly, daily, overnight, and weekend care · In-home support or care at our fully equipped
   > Support Home · Personalized care tailored to each individual · Support for all ages and
   > abilities · Weekly stays available upon request · Pick-up and drop-off transportation available".

### PHONE rider
**905-979-0307** — *"What do you charge for in-home respite per hour, for an overnight at the
Support Home, and for a day-programme day — and what is your fee for Passport brokerage?"*
Until that is answered the row must say **"no published rates"** in plain words. Shipping this as
though it were free or funded would be the exact harm the brief warns about.

---

# F. Supportive housing — H038, H265

## The finding that reorganises this whole section

Both housing candidates were framed by the register as **doors OUTSIDE** the municipal registry we
carry. **Both framings are wrong**, and I can quote the City on it. I extracted the full text of the
City's **ATH Building Selection Form – January 2026** (the RGI building list) and searched it:

**Indwell Community Homes — SEVEN Hamilton buildings are inside the City's RGI registry:**

| ATH row (verbatim) | = Indwell's own name | units | household type | modified |
|---|---|---:|---|---|
| Indwell Community Homes · 15 Picton St E · 1, 2 | North End Landing | 45 | All | 1 |
| Indwell Community Homes · 225 East Ave N · 1 | The Oaks – Dairy Lofts | 43 | Seniors and No Dependents | 1 |
| Indwell Community Homes · 247 East Ave N · 1 | The Oaks – Heartwood Apartments | 52 | Seniors and No Dependents | 1 |
| Indwell Community Homes · 249 Caroline St S · 1, 2 | Caroline Apartments | 40 | All | — |
| Indwell Community Homes · 80 Robinson St · B, 1 | Prinzen Flats | 42 | Seniors and No Dependents | — |
| Indwell Community Homes · 1429 Main St E · B | Perkins Centre | 46 | Seniors and No Dependents | B |
| Indwell Community Homes · 1430 Main St E · 1, 2 | Rudy Hulst Commons | 47 | All | 1 |

**Good Shepherd Homes — THREE Hamilton sites are inside the City's RGI registry:**
`Good Shepherd Homes · 320 John St N · 3-bed · 4 units · TH · All` ·
`Good Shepherd Homes · 131 Simcoe St E · 3-bed · 5 units · TH · All` ·
`Good Shepherd Homes · 236/238 Aberdeen Ave · 5-bed · 2 units · Semi · All`
— which are three of the nine sites Good Shepherd's own page names (John Street North, Simcoe
Street, Aberdeen Avenue).

So the correct build instruction for both is **"two doors, and tick the box on the City form too"**,
not "a door the City doesn't know about".

**⚠ THE ONE THING I COULD NOT SETTLE, and it is load-bearing.** Four of the seven Indwell buildings
(and several others in the form) carry household type **"Seniors and No Dependents"** — a value the
form's own legend **does not define**. The legend defines only `All`, `Seniors` (59.5+ or 65+) and
`Women Only`. It could mean "seniors, plus any household with no dependants" (which would keep a
32-year-old with a disability eligible) or "seniors who have no dependants" (which would exclude
them). **145 units of Hamilton's disability-linked supportive housing turn on that reading.** It
needs one call: **ATH 905-546-2424 ext. 3708** — *"On the January 2026 Building Selection Form, what
does the household type 'Seniors and No Dependents' mean, and can a single adult under 59 with a
disability select those buildings?"*

---

## H038. Indwell Community Homes — Hamilton

**Verdict: `BUILD-RESOURCE`** (`service_provider` / supportive-housing operator, ~14 named Hamilton
communities) **+ `DEPTH-EDIT prog_hamilton_access_to_housing`** (the seven ATH-listed buildings)
**+ a `PHONE` rider.** **Not `BUILD-PROGRAM`.**

**Moved from `SHIP` (organisation+program)** — three moves.
1. **There is no programme to build.** Indwell publishes no eligibility criteria, no rents, and no
   application. What it publishes is *how you get referred*, and that is an attribute of the
   organisation, not a programme with a gate.
2. **The application route IS established today** — the register recorded it as NOT ESTABLISHED and
   low confidence. `indwell.ca/apply/` still **404s**, but the live slug is **`indwell.ca/eoi/`**,
   titled "Applying for housing", and it says, verbatim:
   > "Indwell partners with local community organizations to connect individuals with
   > **priority-based waitlists (by-name lists)**. To find a partner in your area, click on the
   > housing helper icon in the bottom-right corner of your screen".
   **You do not apply to Indwell.** You get onto your area's by-name list. That is a completely
   different mechanism from the RGI registry — and, per the table above, *both* are live for
   different buildings.
3. **The unit count is wrong.** The register says "approximately 600 units across 14 buildings".
   The directory's own per-programme counts total **554**: King William Flats 24 · McQuesten Lofts
   50 · North End Landing 45 · Ottawa Street Apartments 12 · Rudy Hulst Commons 47 · The Oaks –
   Ain-dah-ing 13 · The Oaks – Dairy Lofts 43 · The Oaks – Heartwood Apartments 52 · Perkins Centre
   46 · Prinzen Flats 42 · Caroline Apartments 40 · Parkdale Landing 57 · Strathearne Suites 39 ·
   Wentworth Program 44. Also: the register tags **North End Landing** "Enhanced Support"; today's
   directory does not. The four buildings today's directory does tag Enhanced Support are
   **McQuesten Lofts, Parkdale Landing, Strathearne Suites and Wentworth Program**.

### Six tests
| test | result |
|---|---|
| entity | Indwell, self-described verbatim: > "Indwell is a Canadian Christian charity that has been supporting vulnerable adults dealing with mental health challenges for over 50 years… Indwell's communities support over **1,450 tenants** in regions across southwestern Ontario". Corroborated off-site by the City's own ATH form (7 buildings) and the City's RCF directory (1 home). |
| URLs | `indwell.ca/` **200 LOADED-OK** (880,690 B) · `/housing-programs/` **200 LOADED-OK** (888,351 B, all 32 programme cards parsed) · `/supports/` **200 LOADED-OK** · `/contact/` **200 LOADED-OK** · **`/eoi/` 200 LOADED-OK — the live "Applying for housing" page** · `/about-us/faqs/` **200 LOADED-OK** · `/housing-programs/king-william/` **200 LOADED-OK** (per-building template) · **`/apply/` 404** (reproduced) · ⚠ `page.joonbot.com/e28d3dfc-…` **200 but NOT A LOAD** — a JS-only chatbot shell whose entire fetched body is the word "Joonbot". Indwell's actual front door is unreadable to a fetch, and **should not be stored as a URL a family can use**. |
| catchment | 14 Hamilton communities in the org's own programme directory, each tagged "Hamilton"; plus the future **Kenmore Theatre Project, Hamilton** |
| in-population | ⚠ **there is no published eligibility criterion anywhere on the site.** The nearest prose is descriptive, not a gate: > "Many tenants arrive to Indwell from hospital, the justice system, shelter services or other forms of precarious housing." and > "Indwell's enhanced supportive housing offers tenants a permanent affordable apartment and provides services through an on-site interdisciplinary staff team." The population is named indirectly: tenants are surveyed with > "the Ontario Perception of Care (OPOC) survey **for Mental Health and Addictions**, a standardized survey developed by the Centre for Addiction and Mental Health (CAMH)", and the org self-describes as serving "vulnerable adults dealing with **mental health challenges**". **In-population as mental-health disability; NOT a developmental-disability service.** Do not file it under DD. |
| contact | **head office is in Hamilton** — 1430 Main St E, Hamilton ON L8K 1C3 (the Rudy Hulst Commons building) · **905-529-0454** / toll-free **1-866-529-0454** · fax 905-529-0355 · info@indwell.ca · Mon–Fri 09:00–16:00, "Please call ahead of time if you plan on meeting someone." Plus, from the City's RCF directory: **Indwell Community Homes, 118 Wentworth Street South, Daniel Wooster, 905-546-0617**, ward 3, "Limited (elevator)", Female/Male. |
| currency | **first-party dated, three days old**: `indwell.ca/wp-json/wp/v2/posts` returns `2026-08-17`, `2026-08-13`, `2026-08-07`, `2026-08-04`. |

### Field-ready facts
- **support model, verbatim from the per-building template**: *Standard supports* — > "offered in
  every program. Every program offers housing support, and in addition may offer other supports
  such as Nursing, Behavioural Therapy, Recreationist, Psychosocial, or Therapeutic Rehabilitation".
  *Enhanced supports* — > "wrap more tightly around the tenant, and offer one or more of the
  following: Furnished Apartment · Daily Meals · Medication Support".
- **rents: not published anywhere.** Seven buildings are RGI through ATH (≈30% of income). The
  other seven have no published rent. Do not state a figure.
- **per-building pages carry address + opening year + unit count + support type and nothing else** —
  no phone, no eligibility, no rent. Storing a per-building URL buys a family very little.
- **route, in order**: (1) tick the Indwell buildings on the City's ATH Building Selection Form if
  you want one of the seven RGI ones — this is free and you may already be on the list; (2) for the
  rest, get onto Hamilton's by-name list through a local partner agency; (3) 905-529-0454 to find out
  which agency that is.

### PHONE rider
**905-529-0454** — *"Which Hamilton organisation holds the by-name list you draw tenants from, and
how does a family get their relative onto it?"* Indwell names the mechanism but not the Hamilton
partner (it lives inside the chatbot). Also worth asking on the same call: are rents at the
non-ATH buildings RGI, below-market, or market?

---

## H265. Good Shepherd Non-Profit Homes (Hamilton)

**Verdict: `BUILD-PROGRAM`** (a distinct, separately-applied-for supportive rental stream) **+ a
second `BUILD-RESOURCE`** if the build wants the operator carried in its own right. The register's
headline needs one qualification and gains three facts.

**Moved from `SHIP`, qualified** — the register's framing, *"A separate application from the City's
Access to Housing registry — i.e. a door a family will miss if they only join the municipal
waitlist"*, is **true for the buildings on the application form and false as a blanket claim**:
three Good Shepherd Homes sites are inside ATH (table above). Write it as *"some Good Shepherd
housing is on the City list and some is not — you need both."*

### Six tests
| test | result |
|---|---|
| entity | Good Shepherd Non-Profit Homes Inc., a service of Good Shepherd Centres; corroborated off-site by Red Book 5146 and by the City's ATH form |
| URLs | `goodshepherdcentres.ca/services/good-shepherd-non-profit-homes-hamilton/` **200 LOADED-OK** (59,534 B, body read) · `redbook.hpl.ca/node/5146` **200 LOADED-OK** · application PDF `…/wp-content/uploads/2020/07/APPLICATION-FOR-HOUSING-NEW-APPLICATION.pdf` **200, application/pdf, 215,107 B, 4 pages, text extracted** |
| catchment | Red Book Areas Served "Hamilton"; own page: > "Good Shepherd Non-Profit Homes Inc. provides supportive housing **in Hamilton**." |
| in-population | own page, verbatim: > "**Tenants are typically those with mental or physical disabilities** and victims of domestic violence." Red Book eligibility, verbatim: > "Open to all low income applicants, as well as those who have been homeless, who are living with a mental illness and/or physical disabilities, street youth, victims of domestic violence, the frail elderly, and individuals living with HIV/AIDS." ⚠ note the own page says "typically", which is a *description*, not a gate — the Red Book line is the one with a gate in it. **Ages 16 and older** (Red Book). |
| contact | **15 Ray Street North, Hamilton ON L8R 2X5** · **905-525-5188** · fax **905.525.2366** · info@gsch.ca · crisis lines on every page: Mental Health Crisis 905-529-7878, Women's Services Crisis 905-523-6277 |
| currency | **the application PDF is stamped "July 2025" on all four pages** — a first-party dated artifact, and much better than the 2020/07 upload path suggests. Own page footer "© 2026 Good Shepherd". Red Book Last Full Update 2025-09-15. |

### Three facts the register does not have, all from the July 2025 application form
1. **The form's own building list is FIVE addresses, and they are not the nine names on the web
   page**, verbatim:
   > "15 Ray St N — Family Building, Smoke Free · 10 Pearl St N — Seniors Building (55+), Smoke Free ·
   > 100 Locke St S — Smoke Free · 194 Gage Ave S — Seniors Building (65+), Smoke Free ·
   > 1320/1322 King St E — Smoke Free, **Market Rent Only**"
   The web page's nine names (Brennan House · Emmaus Place · Taylor Apartments · Aberdeen Avenue ·
   Mathias Place · Emmanuel House · John Street North · Simcoe Street · Good Shepherd Square) and
   the form's five addresses **do not reconcile**. A builder must not present the nine as
   "buildings you can apply to on this form".
2. **There is a hidden second list**, verbatim:
   > "Good Shepherd Square offers rental units at 20% below the average market as determined by
   > CMHC. **THERE MAY BE LIMITED SUBSIDIES AVAILABLE. If you require a subsidy, please ensure you
   > have checked off the subsidy box on this application, as a separate subsidy list is
   > maintained.**"
   A family that does not tick that box is on the wrong list. This is the single most actionable
   sentence in the item.
3. **Two current sources name two different directors.** Own page: > "Director of Tenant and
   Housing Services: **Jillian Bennett**". Red Book 5146 contact: > "**Heidi Billyard**, Director,
   Tenant and Housing Services". The own page is fresher (© 2026 vs Red Book 2025-09-15) — carry
   Jillian Bennett, and do not carry the Red Book name.
- **cost**: > "20% below the average market rental costs" (own page) / "as determined by CMHC"
  (form). **Not RGI** for the Square. The three ATH-listed Good Shepherd Homes townhouses *are* RGI.
- **route, in order**: download the form → complete ALL sections in blue or black ink → **tick the
  subsidy box if you need a subsidy** → fax **905.525.2366** or mail to Good Shepherd Non-Profit
  Homes, 15 Ray Street, Box A1, Hamilton ON L8R 2X5. Separately, tick the three Good Shepherd Homes
  entries on the City's ATH Building Selection Form.
- **interactions**: `prog_hamilton_access_to_housing` (both directions); the pool's finding that
  Hamilton's social-housing waitlist has **no disability priority category** is exactly why this
  second door matters.

---

# H. Service lines under organisations we already carry (H270, H274, H280, H281, H236, H233, H200)

## H270. Lynwood Charlton Centre — Forest Avenue Program

**Verdict: `BUILD-PROGRAM`.** Own eligibility gate (dual diagnosis, 10–18), own intake route
(Contact Hamilton referral), own cost model (free). All three limbs of the rule of thumb. The
carried `loc_lynwood_charlton` is an `intake_routing` row about the CYMH lead-agency function and
carries none of this.

### Six tests
| test | result |
|---|---|
| entity | Lynwood Charlton Centre (carried); Red Book 34646 corroborates independently |
| URLs | `www.lynwoodcharlton.ca/live-in-treatment/forest-avenue` **200 LOADED-OK** (321,511 B, full programme body read today) · `redbook.hpl.ca/node/34646` **200 LOADED-OK** · `www.lynwoodcharlton.ca/contact` **200 LOADED-OK** |
| catchment | Red Book Areas Served "Hamilton"; the site is at 135 Forest Ave, Hamilton |
| in-population | own page, verbatim, **and it defines dual diagnosis, which the Red Book does not**: > "Youth (10-18 years) with a **dual diagnosis (developmental needs + mental health in combination with challenging behaviours)** that have made home life unstable or unsafe." Red Book: > "Open to all youth ages 10 to 18 with a dual diagnosis." Own "Program Details" block: > "Ages: 10-18 years" |
| contact | 135 Forest Ave, Hamilton ON L8N 1X6 · **905-527-3396** (site). Org main: **905-389-8765**, info@lynwoodcharlton.ca |
| currency | Red Book Last Full Update **2026-05-06**; own page live with current bed count, staffing model and referral button |

### Field-ready facts
- **cost**, verbatim from the Program Details block: > "**Fees: Free**".
- **size and model**, verbatim: > "The Forest Avenue Program is a **6-bed**, intensive out of home
  treatment program for youth aged 10-18".
- **frequency — the fact a caregiver actually needs**, verbatim: > "**Each famil[y] receive[s]
  services 1x/month on a rotating basis.**" This is *scheduled monthly respite*, not on-demand.
- **respite framing**, verbatim: > "**Short-term stays designed to prevent burnout for families** ·
  Consistent, scheduled breaks tailored to each family's needs".
- **staffing**: > "Child and youth workers, on site Occupational Therapist, and collaboration with
  consultative resources such as a nurse practitioner and social worker"; clinical resources include
  a Psychiatric Nurse Practitioner, an **FASD consultant** and a Complex Needs consultant.
- **school**: > "We will support children attending their current school placement, or will work
  with them to explore other school options".
- **route**: > "Referrals to the Forest Avenue Program are made through **Contact Hamilton**" —
  905-570-8888 / info@contacthamilton.ca, i.e. `loc_contact_hamilton`, already carried. There is a
  "Make a Referral" button on the site.
- **⚠ TWO NAMES FOR ONE SERVICE ARRAY, both live today, neither retired.** Own page: > "part of the
  **Children with Complex Needs Partnership** service array which includes case management support
  and respite support." Red Book (updated 2026-05-06): > "part of the service array available
  through the **Guiding Partnerships and Solutions (GPS) Program**." Carry the own-site name as
  current and GPS as the alias a referring professional may use. **Do not declare GPS defunct** —
  there is no dated record of a rename, only two current sources using different names.
- **why it matters**: two zero-coverage axes at once — **dual diagnosis in children/youth**, and
  **free out-of-home respite** — and the sweep nearly missed it because the programme is named after
  a street.

---

## H274. Salvation Army Lawson Ministries — D.A.R.E.

**Verdict: `BUILD-PROGRAM`** (own gate, own named case manager, own cost = free)
**+ `DEPTH-EDIT loc_lawson_ministries`.** The own-site read the register skipped moves four things.

### Six tests
| test | result |
|---|---|
| entity | The Salvation Army Lawson Ministries Hamilton (carried as `loc_lawson_ministries`) |
| URLs | ⚠ the register's URL **301s**: `lawsonministries.org/our-services/d-a-r-e-and-learning-for-life/` → **`https://lawsonministries.org/d-a-r-e-and-learning-for-life/` 200 LOADED-OK** (81,845 B, body read). **Store the canonical, not the redirect.** · `redbook.hpl.ca/node/12666` **200 LOADED-OK** |
| catchment | Red Book Areas Served "Hamilton"; 533 Main St E, Hamilton |
| in-population | Red Book, verbatim: > "Open to **adults with a developmental disability**." Own page, verbatim: > "The DARE program was established in the 2007 with the goal of providing and enhancing literacy skills for **adults with developmental disabilities**, including the development of necessary skills to eventually attain employment and independence in the community." |
| contact | **Ruby Gill, D.A.R.E. program Case Manager, 905-527-6212 x226, rupinder.gill@salvationarmy.ca** — a named human the register did not have. Org: 533 Main St E, Hamilton ON L8M 1H9 · (905) 527-6212 · HamiltonLM.Hello@salvationarmy.ca |
| currency | Red Book 12666 Last Full Update **2026-02-02**; own site carries a dated "Ministry Compliance 2024" compliance item. Currency is the weak leg — medium. |

### What moved
1. **The second programme is called "Let's Learn", not "Learning for Life".** The page's own heading
   is **"D.A.R.E AND LET'S LEARN"**; the URL slug and the site footer say "DARE and Learning for
   Life". Two names on one site. And it is a real, distinct thing, verbatim:
   > "In partnership with **Mohawk College** we are pleased to announce the Lets Learn! program. We
   > have partnered with the Mohawk's Health and Wellness program to offer students a unique
   > opportunity to pair up and learn about healthy living, healthy relationships, and many other
   > topics, as well as involvement with the **Recreation Therapy** program to explore exercise and
   > other elements of a healthy lifestyle."
2. **There is a named venue**: > "The **Juchniewicz DARE Learning Centre** is equipped with a library
   and computer lab where **group classes** are taught for those looking to develop their computer
   skills." So it is *not only* one-to-one: 1:1 lessons **plus** group computer classes.
3. **cost = None** (Red Book FEES_FEE), free.
4. **⚠ THE BIGGEST FINDING IN THIS ITEM IS NOT THE ITEM.** The page's own navigation lists Lawson's
   full service menu, and the sweep walked **none of it**:
   **Camp Smores N' Snores · Commuting Confidently · CPS Adult Day Services · D.A.R.E and Lets Learn ·
   Fee For Service · Paparella Innovative Art Program · Residential Supports · S.A.F.E. Hub ·
   SIL – Supported Independent Living · Spiritual Care.**
   That is at least four more candidate rows sitting in plain sight at a carried org — an adult day
   service, a travel-training programme, a purchasable fee-for-service stream, and a camp. **This is
   convergence evidence of the same kind the critic flagged at H233**: the sweep did not converge on
   the service lines of the organisations it already carried.

### The `DEPTH-EDIT loc_lawson_ministries`
Our side (`data/local_resources.csv`, as of 2026-08-20): the row carries `overview_url` and
`contact_url` only — **no address, no phone, no email**. Add: **533 Main St E, Hamilton ON L8M 1H9 ·
(905) 527-6212 · HamiltonLM.Hello@salvationarmy.ca**, and the service menu above.

---

## H280. Hamilton & District Extend-A-Family — Buddy Program

**Verdict: `BUILD-PROGRAM`** (Buddy · 1:1 Buddy · Virtual Buddy, one row: shared free cost, shared
membership application, shared volunteer-matching model, quantified respite hours)
**+ `CORRECTION-EDIT loc_extend_a_family` — and the correction is the important half.**

### ⚠ CORRECTION-EDIT, both sides quoted

**Our side**, `loc_extend_a_family` in `data/local_resources.csv` as of 2026-08-20 —
`plain_language_summary`, verbatim:
> "…giving families connection and respite. **Note: it's focused on children and teens, not adults.**"

and `notes`, verbatim:
> "Children/teens-focused friendship-matching + social/rec + family respite (ASD, ADHD, FASD,
> developmental delays); **NOT an adult service.**"

**Their side**, `hamiltonextendafamily.com/our-programs` **200 LOADED-OK today**, verbatim:
> "**Teen and Young adult Connections Club:** Youth aged **13-25** enjoy a social program that
> includes a meal together with peers, along with our friendly recreation staff."

and, under a heading reading *"Recreation Information for individuals **18 years or older**"*:
> "Due to community need Hamilton & District Extend-A-Family has launched a Connections Club…"

**"NOT an adult service" is wrong as of 2026-08-20**, and it is the harmful direction of wrong: it
steers the caregiver of a 20-year-old away from a free programme that would take them. Fix the
summary and the note; keep the (correct) fact that the *majority* of programming is children/teens.

### Six tests
| test | result |
|---|---|
| entity | Hamilton and District Extend-A-Family (carried) |
| URLs | `www.hamiltonextendafamily.com/` **200 LOADED-OK** (129,156 B) · `/our-programs` **200 LOADED-OK** (263,827 B, full programme list read) · `redbook.hpl.ca/node/36676` **200 LOADED-OK** |
| catchment | Red Book Areas Served "Hamilton" |
| in-population | Red Book, verbatim: > "Open to all youth with special needs." Own site, verbatim: > "provides social opportunities and friendships to **children with neurodivergencies and/or developmental delays** while providing respite to their families." |
| contact | ✅ **our carried address is right and the Red Book's is wrong.** Own site footer today: > "Hamilton & District Extend-A-Family, **200 Glendale Avenue North**, Hamilton, ON, L8L 7K3" · 905-383-2885 · officemanager@hamiltonextendafamily.com · "Send Mail to: 3-200 Glendale Ave N". Red Book 36676 gives **1022 Barton St E** and eaf@execulink.com — **do not store either**; the registry is the stale side here. |
| currency | Red Book Last Full Update **2026-01-07**; own site carries a live COVID-era pre-screening requirement and a live application. Medium — no dated post on the own site. |

### Field-ready facts
- **cost**: Red Book FEES_FEE **None** — free.
- **the three Buddy streams, own-site wording** — Buddy: > "encourages a one-to-one match between a
  volunteer and a neurodivergent child. The volunteer takes the child or teen on outings in the
  community for **6-8 hours each month**." · 1:1 Buddy: > "A volunteer is matched with a
  neurodivergent child and the two attend our ASD/Recreation programs together… a fantastic
  opportunity for youth who wish to attend our group programs, but typically do best with 1:1
  support." · Virtual Buddy: > "matched with volunteers from the community and meet regularly over
  online platforms… while caregivers can take some time for themselves."
- **the respite hook is explicit**, Red Book: > "the caregivers benefit from additional respite."
- **a fourth volunteer-matching stream the register missed, with MORE respite than Buddy** — the
  **Host Family Program**: > "Volunteer families from the community are matched with a child or teen
  that has a developmental delay… The family agrees to provide a minimum of **8 hours of respite
  each month for at least a year**." Ship it in the same row or as a sibling; it is the deepest
  respite EAF offers.
- **route**: one **Online Membership Application** (or a downloadable PDF) registers the child with
  the organisation, then you choose programmes. ⚠ **a live pre-screening gate**: > "All participants
  must complete a pre-screening survey online **each time** prior to attending our programs.
  Participants will not be permitted to join in-person events until a parent/guardian has
  successfully completed the survey" (plus a contactless temperature check).
- **the org's fuller menu, for the DEPTH-EDIT**: The Day Program (> "a minimum of six hours of
  respite time") · ASD/Recreation Program (~6 programmes/month across Hamilton) · Teen and Young
  Adult Connections Club (13–25) · Buddy / 1:1 Buddy / Virtual Buddy · Summer Support Program
  (4 student workers, 8–12 children each, July–August) · Host Family Program · Holiday Hamper
  Program · **Paused: Homework Club** (say "paused", not "gone").

---

## H281. L'Arche Hamilton — Creative Hands Art Studio day programme

**Verdict: `DEPTH-EDIT loc_larche_hamilton`. Not a new row.**

**Moved from `SHIP`** — it fails all three limbs of the rule of thumb, and the org row already names it.

Our side, `loc_larche_hamilton` `plain_language_summary`, verbatim:
> "…with homes plus **the Creative Hands Art Studio, an inclusive arts day program**."
and `notes`: > "Residential homes + Creative Hands inclusive arts day program".

Their side, `larchehamilton.org` **200 LOADED-OK today**, and the entire own-site description of it
is one clause:
> "**Creative Hands Art Studio** — A day program focused on art & creative expression"

No eligibility on the own site, no distinct intake route (Red Book: > "Contact for information."),
and no cost model (> "fees vary, contact for details"). That is depth, not a row.

### What the DEPTH-EDIT adds (all from Red Book 37336, **200 LOADED-OK**, Last Full Update **2026-07-31**)
- **hours**: Monday–Friday **10:00–16:00**; closed weekends. (The org row carries no hours.)
- **ages**: > "ages 18 and older"; eligibility verbatim > "Open to all adults with developmental
  disabilities."
- **activities**, verbatim: > "candle making, painting, puzzles, pottery, music, and gathering for
  meals."
- **a direct line into the programme**: **905-312-0162 x227**, **lincy@larchehamilton.org** — the
  carried row has only the main number.
- **cost**: "fees vary, contact for details" — **no rate published**; say so plainly.
- **currency for the org row**: the own site's front page carries > "SUMMER 2026 CONNECTIONS
  NEWSLETTER IS HERE!!" — a dated first-party artifact, and the org row's `last_verified_date` is
  still 2026-06-02.
- ⚠ Red Book's summary line says "adults with **disabilities**" while its own eligibility field says
  "adults with **developmental** disabilities". Ship the eligibility field's wording.

---

## H236. Banyan Community Services — APSW Toolkits

**Verdict: `DEPTH-EDIT loc_banyan`** (+ the six file URLs). **Not a new row, and not a `resource` row.**

**Moved from `SHIP`** — it is not a programme and not an organisation; it is a set of six files
belonging to a programme. But the *reason* the register wanted it is sound and survives as depth:
these are the "something you can do today while you wait for a DSO-gated service" answer.

### Six tests
| test | result |
|---|---|
| entity | Banyan Community Services (carried as `loc_banyan`); Registered Charity **#887355881RR0001** on the page footer |
| URLs | `banyancommunityservices.org/what-we-do/helping-adults/developmental-services/` **200 LOADED-OK** (91,752 B) · `/contact-us/` **200 LOADED-OK** · **all six toolkit files fetched today and confirmed by content-type and size**: `Toolkit-Guidance-Document.pdf` **200 application/pdf 742,915 B** · `Toolkit-Budgeting-and-Banking.zip` **200 application/zip 3,233,349 B** · `Toolkit-Cooking-and-Kitchen-Skills.zip` **200 4,655,464 B** · `ToolKit-Grocery-Shopping.zip` **200 15,170,546 B** · `Toolkit-Household-Cleaning-and-Laundry.zip` **200 3,338,664 B** · `Toolkit-Safety-Awareness.zip` **200 9,847,476 B** |
| catchment | none — published openly on the web, no geographic gate on the files themselves. The APSW *programme* is Hamilton/Niagara via DSOHNR. |
| in-population | verbatim: > "Funded by the Ministry of Children, Community and Social Services, Banyan's **Adult Protection Service Workers (APSW) enhance the quality of life for individuals with developmental disabilities and their families**, promote social inclusion, and help foster the unique abilities our clients have." Serves > "adults with developmental disabilities living with their families or in the community with little or no support". |
| contact | main switchboard **905 545 0133** · **email domain is `banyancs.org`, not banyancommunityservices.org** (corporateservices@banyancs.org, clinical@banyancs.org, info@banyancs.org) · Clinical Services 289 246 9044 |
| currency | file upload path **`/wp-content/uploads/2025/06/`** — a first-party dated artifact (June 2025). Page footer "© 2026 Banyan Community Services". |

### Field-ready facts
- **the point of the item, and it is a good one**: APSW itself is **DSO-gated** — verbatim,
  > "Developmental Services Ontario (DSO) determines eligibility and makes referral to Banyan
  > Community Services. Please Contact: Developmental Services Ontario Hamilton-Niagara Region ·
  > Phone: 1-877-376-4674 · Email: info@dsohnr.ca". The **toolkits are not**. They download with no
  referral, no eligibility check and no cost.
- **the six items**, verbatim: > "Toolkit Guidance How-to · Toolkit – Budgeting and Banking ·
  Toolkit – Cooking and Kitchen Skills · Toolkit – Grocery Shopping · Toolkit – Household Cleaning
  and Laundry · Toolkit – Safety Awareness".
- **⚠ a format caveat a builder must not smooth over: five of the six are ZIP archives**, 3–15 MB
  each (~36 MB for the set), not documents. Only the Guidance How-to is a PDF. Tell a family that,
  and tell them to start with the PDF — it is the how-to for the other five.
- **⚠ one register claim I could not confirm.** The register says APSW is prioritised "within
  available resources". **That phrase is not on Banyan's page today.** Do not ship it from this
  source.
- **⚠ a second register claim I could not confirm**: the address "The Manor, 500 Mohawk Road West,
  Hamilton ON; 289.246.9064". Banyan's contact page lists departments and numbers but **no street
  address** in the body I read. Ship 905 545 0133 and the banyancs.org email domain; leave the
  address out or verify it separately.
- **what APSW actually does**, for the org row, verbatim: information and referral · > "Arranging
  for needed supports and services" · > "**Advocating on behalf of the individual/family to access
  and maintain support services**" · individual goal support · strengths/capacity building ·
  emotional support and guidance.

---

## H233. Graceful Abilities Day Program — Grace Anglican Church, Waterdown

**Verdict: `BUILD-PROGRAM`.** Clean. Everything the register claimed is on the page today, verbatim,
and an independent dated second source confirms it.

### Six tests
| test | result |
|---|---|
| entity | Grace Anglican Church Waterdown, Diocese of Niagara. **Corroborated on a source that is not the body's own site**: `niagaraanglican.news/building-belonging-through-graceful-abilities-day-program/` **200 LOADED-OK**, dated **June 4, 2026**. |
| URLs | `graceanglicanwaterdown.org/graceful-abilities-day-program` **200 LOADED-OK → www.**, 688,991 B, body read · Niagara Anglican article **200 LOADED-OK** |
| catchment | Waterdown (former Flamborough, amalgamated into the City of Hamilton 2001 — in area). No catchment restriction stated on the page. The Niagara Anglican article: > "offers programming for adults with disabilities **in the Waterdown area**". |
| in-population | verbatim: > "Graceful Abilities Day Program exists to support **adults with developmental disabilities** in leading active and fulfilling lives." |
| contact | **dayprogram@graceanglicanwaterdown.org** · **(905) 689-6715 x83** · Tracey Adomeit · Grace Anglican Church, 157 Mill Street North (parking at 182 Main Street North), P.O. Box 727, Waterdown ON L0R 2H0 |
| currency | **independent dated artifact: Niagara Anglican, 4 June 2026.** (The Grace page's own footer reads "© 2024 by The Focused View" — that is the web designer's credit, not a content date; do not cite it.) Plus a municipal record: the page states > "funded in part by the **City of Hamilton Enrichment Fund**". |

### Field-ready facts
- **cost**, verbatim: > "The fee for Graceful Abilities Day Program is **$715 per month for 2 days
  each week** payable on the first day of the month."
- **schedule**, verbatim: > "runs two days a week, **Wednesdays and Fridays, from 9:30am until
  4:30pm**" · > "divides the year into 3 terms. Term 1 is January to April. Term 2 is May to August.
  Term 3 is September to December. The program takes week long breaks at the end of each term (last
  weeks of April, August, and December), and will have a week long break during the first week of
  January."
- **what the fee includes**, verbatim: > "2 full program days each week · Dignity, respect and
  friendship · Enjoyable daily activities · Crafts and program materials · Weekly afternoon outings ·
  Monthly full day outings · **Transportation for outings** · A daily snack · Special guest visits ·
  An Inclusive Cafe for skill building".
- **route**: download the application from the page → e-mail the completed form to **Tracey Adomeit,
  dayprogram@graceanglicanwaterdown.org** → questions to the same address or (905) 689-6715 x83.
- **facts only the second source has, and two of them are routing gold**:
  launched **January 2023**; start-up funders named (Diocese of Niagara Walking on Water Fund,
  Hamilton Community Foundation's Edith H. Turner Fund, Unity for Autism); and the reason it exists,
  verbatim: > "there was not a suitable day program in the Waterdown area, and that programming in
  other areas of Hamilton were difficult to access due to **distance, transportation issues, and the
  level of support that some participants required**." Also: > "Graceful Abilities is able to
  provide **higher levels of support than many day programs**". For a Waterdown/Flamborough family
  that has been told to go downtown, that is the whole answer.
- **⚠ one widening to resist**: the Niagara Anglican article says "adults with **disabilities**"; the
  programme's own page says "adults with **developmental** disabilities". Ship the own page's gate.
- **scope ruling**: church-run, but family-facing with published eligibility, hours, a fee and an
  application form — it is a service, not an institutional fundraiser, so the "service clubs /
  foundations" exclusion does not bite.
- **convergence note, carried forward from the critic**: this agency was found by the sweep's *last*
  scheduled pass. Together with the untouched Lawson service menu (H274), it says the Hamilton sweep
  had not converged.

---

## H200. Beth Tikvah Foundation of Hamilton

**Verdict: `BUILD-RESOURCE`.** A Hamilton developmental-services agency Layer 1 carries nowhere
(`data/local_resources.csv`, checked 2026-08-20), with a faith-and-culture specificity nothing else
in Layer 1 covers.

### Six tests
| test | result |
|---|---|
| entity | Beth Tikvah Foundation of Hamilton, founded **1990**; first home opened **August 1991** in Westdale |
| URLs | `bethtikvahhamilton.org/` **200 LOADED-OK** (22,207 B) · `/about/` **200 LOADED-OK** (27,595 B, full body read) · **`bethtikvahfoundation.com` 000 DEAD — reproduced today; never store it** · ⚠ **`bethtikvahhamilton.org/accessing-services/` 404** — the nav label is "Accessing Services" but the live slug is **`/services/`**. Store `/services/`, not the label. |
| catchment | 1605 Main Street West, Hamilton ON L8S 1E6; residences in Hamilton (Westdale) |
| in-population | verbatim: > "The need for specialized accommodations for **individuals with developmental disabilities** was great and continues to be great." and > "has developed an expertise in providing services to individuals with developmental disabilities **with cultural sensitivity as the primary focus of service delivery**." |
| contact | **905-523-0411** · info@bethtikvahhamilton.org · **Chris Barone ext. 308, cbarone@bethtikvahhamilton.org** · **Anna Fischer ext. 311, af@bethtikvahhamilton.org** — all four verbatim on the About page today |
| currency | **first-party dated artifact, fetched: `bethtikvahhamilton.org/wp-content/uploads/2026/03/April-2026-Newsletter.pdf` — 200, application/pdf, 1,495,490 B.** (Ignore the site footer's "Copyright 2022"; the content is current.) |

### Field-ready facts
- **the current portfolio, verbatim — the register did not have this** :
  > "Presently Beth Tikvah operates **1 group living residence, 5 intensive support residence, 3
  > supported independent living residence, supports 3 other individuals within their own homes
  > through supported independent living** and provides Passport Funding Supports."
- **Passport, verbatim**: > "Beth Tikvah Foundation of Hamilton will work with families to
  administer the direct funding they receive from the Passport Supports Program. We will work with
  you to manage your funding, as well **you can also use your funding to purchase service from Beth
  Tikvah Foundation of Hamilton**." → contact Chris Barone x308 or Anna Fischer x311. **No fee
  published.**
- **the anti-exclusion fact, and it must ship**, verbatim: > "The Beth Tikvah residences are Orthodox
  Jewish homes that strictly follows the rules of kashrut, but **one does not have to be Jewish to
  live or work there**." And: > "we recognize the importance of helping individuals of all faiths
  touch base with their roots, culture and heritage."
- **the honest counterweight — house rules a resident must accept**, verbatim: > "Individuals who
  receive supports from Beth Tikvah are expected to respect these practices and abide by the
  following: All Beth Tikvah-owned properties are kept kosher. During religious holidays and
  especially during the Shabbat, there will be certain recommendations around programming in
  residential settings that must be considered. The performance of Sabbath rituals will be observed
  in Beth Tikvah's homes. All agency-sponsored activities will observe kosher dietary laws."
  A family choosing this should know both halves.
- **its own claim to uniqueness**, verbatim: > "the Beth Tikvah Foundation of Hamilton continues to
  be **the only agency providing services to individuals with a focus on the individual's culture,
  religion and history that is not the mainstream Christian Anglo-Saxon**." Carry it as the
  organisation's claim, attributed — not as our finding.
- **route**: residential/MCCSS-funded → DSO referral (DSOHNR 1-877-376-4674); direct funding /
  purchase of service → Chris Barone x308 or Anna Fischer x311.

---

## ⚠ A pattern across three items that is worth more than any one of them

**Hamilton has at least three organisations that will manage a family's Passport funding, and only
one of them publishes a price.**

| who | what they offer | published fee |
|---|---|---|
| **Community Living Hamilton** (H204) | fund management **+ fronts the cost of purchases** | **10% of funds spent** (Passport; SSAH fee not published) |
| **S.A.I.L. Special Needs Services** (H139) | "Brokerage Services… guidance with applications, including Passport funding" | **none published** |
| **Beth Tikvah Foundation** (H200) | "will work with families to administer the direct funding they receive from the Passport Supports Program" | **none published** |

A caregiver cannot compare these today. Two phone calls (905-979-0307 and 905-523-0411 x308) would
make Layer 1 the only place in Hamilton where that comparison exists. That is a strong candidate for
the top of the phone ledger.

---

# C/D/E/G. The Red Book cluster — adult day, AbleLiving, VON, employment (21 items)

**These 21 were verified by sub-verifier C1 under the same six-test bar. I own the verdicts.** The
full six-test tables and field-ready facts are in
`/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/157f8832-8fde-4756-be7c-9723ca5d43a8/scratchpad/batches/partC_sub1.md`
(857 lines) — the build should read that file for these items. What follows is the ruling, the
movements, and the five load-bearing claims I re-checked myself today before accepting them.

### My independent re-checks (all run 2026-08-20, after the sub-verifier reported)
| claim re-checked | my result |
|---|---|
| H162 — the three `hiro.ca` community-service URLs that 500'd during the sweep | **reproduced as fixed**: `/services/community-services/group-services/` **200, 174,863 B** · `/services/community-services/outreach-services/` **200, 160,674 B** · `/services/` **200, 153,684 B**. The 500s were a transient server fault. HIRO's community services are **not** defunct. |
| H138 — the register's claim that "Some programs are Passport friendly" | **struck**: `uniqueoptimism.ca` homepage contains the string "passport" **zero times** (case-insensitive count today). |
| H150/H153 — VON's published prices | **downgrade upheld**: `von.ca/en/von-care/home-adult-respite` **200, 67,003 B**, and the body contains **no dollar figure and no fee statement**. The $6/hr, $48/night and $14/round-trip figures are **Red Book only**. |
| H135 — Bloom's currency | **BACKLOG upheld**: `bloomdayprogram.com` **200, 580,802 B**, but the page yields **no copyright year, no dated post, no `wp-json` posts and no date string of any kind**. There is no first-party dated artifact. |
| H162/H190/H141 loads | all re-confirmed 200 today |

### Verdicts (21)
| verdict | n | items |
|---|---:|---|
| `BUILD-PROGRAM` | 15 | H132 · H137 · H141 · H142 · H143 · H144 · H146 · H148 · H150 · H151 · H152 · H153 · H154 · H189 · H190 |
| `BUILD-RESOURCE` | 5 | H133 · H136 · H138 · H162 · H191 |
| `BACKLOG` | 1 | H135 |

Plus two secondary `DEPTH-EDIT`s: **`loc_dsohnr`** (under H136) and
**`prog_halton_housing_related_supports`** (under H143).

### ⚠ THE SEQUENCING RULING THE BUILD MUST NOT MISS
**Three provider rows are prerequisites, not extras.** Twelve of the fifteen new programme rows
point at organisations Layer 1 cannot currently describe:
- **`loc_ableliving_services`** — blocks H141, H142, H143, H144
- **`loc_von_hamilton`** — blocks H150, H151, H152, H153 (VON Hamilton is entirely absent from Layer 1)
- **`loc_capability_support_services`** — blocks H146

Build those three first, or the programme rows will hang off names the answer cannot explain.

### Movements (13 of 21 moved)
- **H135 Bloom → `BACKLOG`.** The batch's highest-value non-ship: the only adult day programme in
  Hamilton whose eligibility *explicitly admits physical disability* as well as developmental. It
  meets every test but currency. **PHONE 905-317-2291**: *"Is Bloom running this fall — hours and
  cost per day?"*
- **H133 Adults in Motion → `BUILD-RESOURCE`,** as a **sibling of the carried
  `loc_adults_in_motion_oakville`**, not a standalone. Register URL **301s** to `/day-programs`.
  Own site says adults **"typically 21 and up"**, not the register's 18+.
- **H144 AbleLiving — THE RENAME DOES NOT SHIP.** Four independent legs, no former-name record:
  own-site `wp-json` search empty · Red Book org record 7051 carries no alias · HNHB record 178878
  (updated **2026-08-11**) carries no alias *although that same registry does record renames
  elsewhere* ("Mind Forward Brain Injury Services (formerly PHDABIS)") · and the live "Participation
  House" is **Markham**, a different charity. Per the brief — *a surviving website is not evidence,
  only a dated third-party record with a former-name field settles a rename* — carry AbleLiving, do
  **not** print "formerly Participation House".
- **H146 Capability — three corrections.** Areas Served is Burlington **+ Halton + Hamilton**; the
  own page says "Vis-Able: Hamilton and Burlington". **"Thrive Group" is the PARENT, not an alias** —
  AbleLiving is a sibling under it, and collapsing them destroys the answer to *which agency do I
  call*. "Cheshire" returns **empty** on their own site. The live partner is **Vision Loss
  Rehabilitation Ontario**, not "CNIB Outreach". Print **Capability Support Services Inc.**
- **H151 VON overnight — the register's "NO-ELIGIBILITY-PROSE" is wrong.** Red Book: *"Open to
  seniors, people with disabilities, or people with a chronic illness"*; von.ca: *"seniors, people
  with intellectual or cognitive challenges or people with chronic conditions"*.
- **H154 Kemp — eligibility replaced with a functional gate.** The own page publishes a four-part
  test (feed self · manage toileting/personal care · manage own medications · participate safely in
  a group) plus *"clients must have their own way of transportation"*. **In population, but that
  gate must ship on the row** — it screens out exactly the people most of this cluster serves.
- **H162 HIRO → `BUILD-RESOURCE`, community services included.** Catchment corrected *upward* (own
  site adds Burlington, Niagara, St. Catharines, Brant, Haldimand-Norfolk). Currency: board minutes
  uploaded **2026-07**.
- **H190 Goodwill — catchment settled first-party.** Red Book lists **Halton AND Hamilton**, not
  Halton alone; Goodwill's own Hamilton Downtown Career Centre page names Pathways to Employment at
  **225 King William St, Suite 107**, same ext. 2307. **Store that page** — there is no dedicated
  `/pathways/` page. Three further disability programmes surfaced on it: **ODSP Caseworker Support
  (a 16–65 disability gate) · T.E.A.M. · Better Jobs Ontario disability supports.**
- **H136 CHOICES — the DSO number needs no reconciling, and it is a `DEPTH-EDIT loc_dsohnr`.**
  dsohnr.ca's own contact page confirms **905-297-5604 is DSOHNR's Hamilton direct line**, alongside
  Brant / Niagara / Haldimand lines, a TTY and hours — **none of which `loc_dsohnr` carries today**.
  That is worth more than the CHOICES row. Catchment: Dundas + Flamborough + Hamilton.
- **H138 Unique Optimism — Passport claim struck** (see re-check above), and the fees are
  **published, not "varying"**: Trailblazers Club **$260 / 8 weeks (FULL)**, Adventure Club
  **$50–$105 per outing** (several FULL), support workers free. **TGIF Nights is not running —
  "Check back in 2027!"** Phrase that as a dated state, not as a programme we can offer.
- **H132 Above and Beyond — municipality is Hamilton, not Dundas** on the org's own site (Copetown
  is former Flamborough). New first-party fact, and it is the best one in the cluster: the site has
  an **"adult change table and hoyer lift"** — the only personal-care-capable adult day programme in
  the batch, and the natural referral when H133's "physically independent" gate excludes someone.
- **H150/H153 VON prices → registry-sourced only** (see re-check above). Also: **"Take-A-Break" is
  not a name VON uses anywhere today.** Do not print it as the programme's name.
- **H152 VON caregiver — ships as caregiver-gated, not disability-gated.** Be explicit in the row:
  there is no disability criterion. HNHB records the name as **"Stress to Strength"**, without "From".

Unmoved and clean: **H137 · H141 · H142 · H143 · H148 · H191.**

### Unsettled in this cluster, with exactly what is missing
1. **H135 Bloom** — one dated 2026 first-party artifact. → 905-317-2291.
2. **AbleLiving ← Participation House rename** — a dated third-party record with a former-name field
   (CRA charity former name, Ontario Business Registry amendment, or a ministry funding document
   naming both).
3. **"Cheshire Independent Living Services" alias on Capability** — same standard. A web-search
   *summary* asserted a 2006 amalgamation; **no dated source was loaded, so it is not carried.**
4. **VON's three prices, the overnight bed location, and whether "Take-A-Break" is a real name** —
   one call to **905-523-1055** (ext. 405 / ext. 6266) and **905-529-0700 ext. 3** settles all of it.
5. **H148 Mishka** — no age band, no schedule, no venue on the org's own page. → **289-864-4100
   ext. 705**.
6. **AbleLiving site-by-city** — `/programs/` is one national page; HNHB places Aghabi Place and
   Lakeside Court in **Mississauga**. Assert only Palmer Place, Queenston Heights, York, Roxanne,
   Mistywood and Binbrook as Hamilton-area.
7. **⚠ HDIWG's WSIB claims** (an age-65 cut-off change; loss-of-earnings 85% → 90%, on the group's
   own post dated 2026-04-13) — these need the authoritative WSIB/Ministry of Labour source. **Both
   figures would materially affect our users. DO NOT SHIP THEM on a claimant-advocacy group's post.**

### Blocks recorded as blocks, not absences (per the brief)
`mishkasocialservices.org/respite/` **403 Cloudflare interstitial** (real body recovered via
`r.jina.ai` and verified genuine — the page is live and titled "Respite – Mishka Social Services") ·
`dsontario.ca/dso-offices/hamilton-niagara-region` **404** · `ableliving.org/our-story/`,
`/recharge/`, `/publications/` **404 while still linked from the live menu**.

---

# Verdict summary — all 39

| verdict | n | items |
|---|---:|---|
| `BUILD-PROGRAM` | 21 | H132 · H137 · H141 · H142 · H143 · H144 · H146 · H148 · H150 · H151 · H152 · H153 · H154 · H189 · H190 · H204 · H205 · H206 · H207 · H209 · H233 · H265 · H270 · H274 · H280 — *see note* |
| `BUILD-RESOURCE` | 8 | H038 · H133 · H136 · H138 · H139 · H162 · H191 · H200 |
| `DEPTH-EDIT` | 5 | H147 (`loc_rygiel_supports`) · H208 (`prog_special_needs_resourcing` + `loc_community_living_hamilton`) · H236 (`loc_banyan`) · H281 (`loc_larche_hamilton`) · **plus** `prog_hamilton_access_to_housing` (from the H279 by-product) |
| `CORRECTION-EDIT` | 1 | H280's second half (`loc_extend_a_family` — "NOT an adult service" is wrong) |
| `REJECT` | 1 | H279 Heritage Green — out of population (City designates it Seniors 65+) |
| `BACKLOG` | 1 | H135 Bloom — no first-party dated artifact |
| `PHONE` riders | 7 | H147 Rygiel · H038 Indwell · H139 S.A.I.L. · H204/H200 Passport fees · H207 CLH respite rate · H135 Bloom · the ATH "Seniors and No Dependents" question |

*Exact count, no double-counting:* **39 items → 20 `BUILD-PROGRAM` + 8 `BUILD-RESOURCE` +
4 primary `DEPTH-EDIT` (H147, H208, H236, H281) + 1 `CORRECTION-EDIT` (H280 is `BUILD-PROGRAM`
primary with a `CORRECTION-EDIT` rider) + 1 `REJECT` (H279) + 1 `BACKLOG` (H135)*, plus one
unrequested `DEPTH-EDIT prog_hamilton_access_to_housing` that came out of the H279 investigation and
is worth more than H279 was.

## Phone ledger, ranked

1. **905-546-2424 ext. 3708 (City ATH)** — *what does household type "Seniors and No Dependents"
   mean on the January 2026 Building Selection Form, and can a single adult under 59 with a
   disability select those buildings?* **145 units of Indwell supportive housing turn on the answer.**
2. **905-979-0307 (S.A.I.L.)** and **905-523-0411 x308 (Beth Tikvah)** — the Passport fund-management
   fees. Two calls make Layer 1 the only place a Hamilton family can compare the three fund managers.
3. **905-528-0281 (CLH)** — the fee-for-service rate for adult respite and for child & youth respite.
4. **905-523-1055 / 905-529-0700 ext. 3 (VON Hamilton)** — the three prices, the overnight bed
   location, and whether "Take-A-Break" is a name they use.
5. **905-529-0454 (Indwell)** — which Hamilton agency holds the by-name list, and the rents at the
   seven non-ATH buildings.
6. **905-525-4311 (Rygiel)** — do they still run the Hamilton respite registry, and is jsteffler@
   current.
7. **905-317-2291 (Bloom)** — is it running this fall; hours and cost per day.
8. **289-864-4100 ext. 705 (Mishka)** — age band, schedule, venue.

---

## §C.1 (appendix) — the Red Book / 211-index cluster, full six-test tables for the 21 items ruled in §C

**Verified live 2026-08-20.** Every URL recorded below was loaded by me today; the status is today's
status, not the sweep's. 21 assigned items: H132 H133 H135 H136 H137 H138 H141 H142 H143 H144 H146
H148 H150 H151 H152 H153 H154 H162 H189 H190 H191.

Method used on every item: UA-spoofed `curl` (desktop Chrome UA) for `redbook.hpl.ca/node/<id>` and
for each own-site page; plain `curl` for `hnhbhealthline.ca`; `<host>/wp-json/wp/v2/search?...` to
test whether an org's own site carries a claimed term; `<host>/sitemap.xml` `lastmod` where a Wix or
Squarespace site publishes no visible date. Every Red Book node in my batch returned **200 with a
full record body** today (23 nodes, 23 × 200).

## Standing note on currency, applied to the whole batch

The Red Book is a **registry**. Its "Last Full Update" line proves the record was reviewed, not that
the service is running. So on every item I state the **first-party** dated artifact separately, and
where there is none I say so rather than let the Red Book date stand in for it.

---

# A. Adult day programmes (H132, H133, H135, H137, H154)

## H132. Above and Beyond Adult Day Program

**Verdict: BUILD-PROGRAM.** New `data/programs.csv` row — a Passport-purchasable adult day programme
with a published daily rate. Antonio carries **no Hamilton adult day programme at all** as of
2026-08-20 (`grep` of `data/programs.csv` and `data/local_resources.csv`, 2026-08-20: the only
adult-day row in the inventory is `loc_adults_in_motion_oakville`, a Halton row).

**Moved from `SHIP`** — verdict unchanged in substance, but **the address in the register is wrong on
the municipality**, and the own site adds an accessibility fact the register does not have. See below.

### Six tests
| test | result |
|---|---|
| entity | Above & Beyond Adult Day Program, an independent operator renting space at Copetown and District Community Centre. Corroborated off its own site by the Red Book record (HPL). |
| URLs | `redbook.hpl.ca/node/41483` **200 LOADED-OK** (Last Full Update **July 27, 2026**) · `https://www.anbadultdayprogram.ca/` **200 LOADED-OK** (Squarespace; body contains the operating claims quoted below) · `anbadultdayprogram.ca/sitemap.xml` **200**, home `<lastmod>2026-06-11</lastmod>` |
| catchment | Red Book Areas Served: > "Hamilton" — and the org's **own** site gives the site address as > "Copetown Community Center, 1950 Governors Rd, Hamilton, ON L9H 5E3" |
| in-population | > "Adults who are diagnosed with special needs, intellectual disabilities, or developmental disabilities." (Red Book Eligibility, verbatim). Age Range field: > "18+" |
| contact | 905-979-4813 · anbadultdayprogram@gmail.com · 1950 Governors Rd (Copetown), Hamilton/Dundas ON L9H 5E3 |
| currency | first-party: sitemap `lastmod` **2026-06-11**, plus the live own-site line > "We are accepting new students". Registry leg: Red Book updated 2026-07-27. |

### Field-ready facts
- **name**: Above & Beyond Adult Day Program (the org styles it with an ampersand; the Red Book uses "and").
- **who it serves / ages**: adults 18+ with special needs, intellectual or developmental disabilities.
- **cost**: > "Base rate $90 daily. Program is covered by DSO Passport Program." — **re-confirmed today on the Red Book record only.** The own site publishes **no price**. Carry the $90 with the Red Book as its source and a 2026-07-27 asof, not as a first-party figure.
- **hours**: Mon–Fri 9:30–15:30, closed weekends (Red Book, verbatim table).
- **route**: > "Contact for information." Phone first; Passport funding is the payment path, so a family holding Passport can direct it here.
- **⚠ accessibility fact the register does not have, first-party, verbatim**: > "We are a fully accessible program with an adult change table and hoyer lift". This is the single most useful differentiator in the whole adult-day cluster — it is the only Hamilton adult day programme in my batch that publishes a hoyer lift and an adult change table, and it is the mirror image of H137's published exclusion.
- **⚠ municipality caveat a builder must not smooth over**: the register says "operates from Copetown and District Community Centre, 1950 Governors Rd, **Dundas**"; the Red Book address block says "1950 Governors Rd, **Dundas**, ON L9H 5E3"; the org's **own** site says "1950 Governors Rd, **Hamilton**, ON L9H 5E3". Copetown is in the former Township of Flamborough, not Dundas. Write the plain address and the postal code, and do not assert a former municipality.
- **interactions with rows we carry**: `prog_hamilton_special_supports` — the City's Special Supports item list funds "Adult Day Program" for OW/ODSP/low-income streams; and Passport (provincial) is the named payer here.

---

## H133. Adults in Motion — Hamilton

**Verdict: BUILD-RESOURCE** (`loc_adults_in_motion_hamilton`). Sibling row to the carried
`loc_adults_in_motion_oakville`, same organisation, different site.

**Moved from `SHIP` (as a `program`)** — three things moved:
1. **We already carry this organisation.** `loc_adults_in_motion_oakville` exists in
   `data/local_resources.csv` (verified 2026-08-17). The register's `already_carried: no` is right
   about the Hamilton site and wrong about the organisation. Build it the same shape as Oakville —
   a `service_provider` resource row — not as a programme row, or the two siblings will not read as
   siblings.
2. **The register's URL redirects.** `adultsinmotion.org/day-programs-for-adults-with-developmental-disabilities/`
   **301s to `https://adultsinmotion.org/day-programs`** (followed today). Store the destination.
3. **The age band on the own site is not 18+.** The Red Book says "Ages 18 and older"; the org's own
   page says adult members are > "Typically 21 and up" and high-school students > "Around 16 and up".

### Six tests
| test | result |
|---|---|
| entity | Adults in Motion, four sites (Kitchener–Waterloo, Cambridge, Hamilton, Oakville) — the org's own locations menu. Corroborated by Red Book node 4956. |
| URLs | `redbook.hpl.ca/node/4956` **200 LOADED-OK** (Last Full Update **August 27, 2025**) · `adultsinmotion.org/day-programs-for-adults-with-developmental-disabilities/` **200 after redirect to `/day-programs`** — record the redirect, not a 404 |
| catchment | Red Book Areas Served: > "Hamilton". Own site names **Hamilton** as one of four locations with its own number (905-541-3723). |
| in-population | Red Book, verbatim: > "Individuals with developmental disabilities who can travel safely in small supervised groups, are physically independent, and who do not have aggressive behaviours. Special enrollment is available for high school students during the holidays." Own site, verbatim, is the *softer* version of the same three gates: > "You can travel safely, in a small supervised group, out in the community." / > "Day-to-day personal care is something you manage on your own." / > "You're comfortable around others, without aggressive or disruptive behaviours." |
| contact | 905-541-3723 · hamilton@adultsinmotion.org · 627 Main St E, Hamilton ON L8M 1J5 |
| currency | first-party: > "© 2026 Adults in Motion" plus a live per-location contact form. Weaker than a date-modified; the strongest first-party currency here is that the site was **restructured** since the register's sweep (the old deep URL now redirects). |

### Field-ready facts
- **who it serves / ages**: adult members > "Typically 21 and up. Many people join us after finishing high school"; high-school students > "Around 16 and up. Come on PD days and school holidays, or join through a special placement with your school"; camp days > "Around 16 and up ... year-round through PD days, March break, and the holidays."
- **hours**: Monday to Friday 8:15–15:45 (own site and Red Book agree).
- **cost**: Red Book Fee/Program: > "fees vary, contact for details". **No price is published on either leg.** Do not invent one. The Oakville row we carry already records that the org helps set up Passport funding to pay for it — check at build time whether that claim is Oakville-specific before copying it onto Hamilton.
- **support ratio, first-party, verbatim**: > "People who are successful in our program have a moderate to high level of independence (example: an average 5:1 level of support needs). Support ratios can fluctuate based on type of activity and location, member support needs and additional supports available."
- **route**: > "Come spend a full day with us: meet the group, try the activities, and see how it feels before you decide anything. **The first day is free.**" Then "Join today". Red Book: > "Contact to book a tour."
- **caveats a builder must not smooth over**: the three exclusions (travels safely in a supervised group · independent in the washroom · no aggressive or disruptive behaviours) are the whole value of the row. A caregiver of an adult who needs personal care is **not** eligible here and should be routed to H132 instead, which publishes a hoyer lift and change table.

---

## H135. Bloom Adult Day Program

**Verdict: BACKLOG.** Real, in-population, well-evidenced on existence and eligibility — **but it
fails test 6 (dated currency) by a wide margin and I will not ship a low-confidence row.**

**Moved from `SHIP`** — the register recorded "bloomdayprogram.com LOADED-OK" and treated the Red
Book's 2025-11-25 update as currency. The site loads, but **its own dated artifacts are 2019 and
2024**, and there is no first-party evidence the programme is running in 2026.

### Six tests
| test | result |
|---|---|
| entity | Bloom Adult Day Program, operating from Heritage Green Community Church, Stoney Creek. Corroborated off-site by Red Book node 41373. |
| URLs | `redbook.hpl.ca/node/41373` **200 LOADED-OK** (Last Full Update **November 25, 2025**) · `https://www.bloomdayprogram.com/` **200 LOADED-OK** (Wix; full body, title "Home \| Bloom Adult Day Program - Special Needs - Hamilton") |
| catchment | Red Book Areas Served: > "Hamilton". Own site footer address: > "956 Paramount Dr, Hamilton, Ontario, L8J 2M9, Canada" (the org itself writes **Hamilton**, not Stoney Creek). |
| in-population | own site, verbatim: > "Bloom Adult Day Program provides a recreation and community-based program for individuals ages 18+ with a physical or developmental disability." Identical to the Red Book eligibility line. **This is the only adult day programme in my batch that explicitly admits physical disability alongside developmental** — the substantive reason to want the row. |
| contact | 905-317-2291 · bloomdayprogram@gmail.com · 956 Paramount Dr, Stoney Creek (Hamilton) ON L8J 2M9 |
| currency | **FAILS.** Own site copyright: > "©2019 by Bloom Adult Day Program. Proudly created with Wix.com". `bloomdayprogram.com/sitemap.xml` **200**, and its only entry is `pages-sitemap.xml` with `<lastmod>2024-10-11</lastmod>` — **22 months stale**. No dated post, no dated event, no date-modified anywhere on the site. |

### What is missing (the BACKLOG condition)
One dated first-party artifact showing 2026 operation. The cheapest route is a call:
**905-317-2291** — *"Is the Bloom Adult Day Program running this fall, what are the hours and what
does a day cost?"* If that call lands, this becomes BUILD-PROGRAM immediately with the eligibility
prose above; everything except currency is already at the bar. **This is the highest-value item in
my batch that did not ship** — it is the only physical-disability-admitting adult day programme in
Hamilton I found, and its absence is a real hole.

---

## H137. Dundas Learning Centre and Civitan Place

**Verdict: BUILD-PROGRAM.** Free developmental-disability day programme whose **published
accessibility exclusion** is the reason to carry it.

### Six tests
| test | result |
|---|---|
| entity | Dundas Learning Centre and Civitan Place, 15 Baldwin St, Dundas. Corroborated off-site by Red Book node 36086. |
| URLs | `redbook.hpl.ca/node/36086` **200 LOADED-OK** (Last Full Update **April 21, 2026**) · `https://www.dundaslearningcentre.com/` **200 LOADED-OK** — but see the caveat: it is a Wix site whose visible text is almost entirely navigation ("Home / About / Programs / Testimonials / Gallery / Connect") plus the address block. **No programme prose renders in the HTML.** |
| catchment | Red Book Areas Served: > "Dundas" and > "Hamilton" (both listed — the register recorded only Dundas). |
| in-population | Red Book, verbatim: > "Open to all adults with a developmental disability, who are independent when eating and generally independent in the washroom." followed by, on its own line: > "The building is not wheelchair accessible." |
| contact | 905-627-2678 · dlearningc@gmail.com **and** dundascivitan@gmail.com (the record carries two) · 15 Baldwin St, Dundas ON L9H 1A5 |
| currency | first-party, thin: `dundaslearningcentre.com/sitemap.xml` **200**, `pages-sitemap.xml` `<lastmod>2025-09-15</lastmod>` — 11 months. Registry leg: Red Book updated 2026-04-21. |

### Field-ready facts
- **who it serves / ages**: adults 18+ with a developmental disability, with two functional gates.
- **cost**: Fee: **None**. Free.
- **hours**: Mon–Fri 8:00–16:00.
- **route**: > "Contact for information."
- **what it does**, Red Book verbatim: > "educational classes including math and literacy", makerspaces, exercise programs, computers and internet.
- **caveats a builder must not smooth over**: **"The building is not wheelchair accessible"** must be on the row, in the org's own words. So must the two functional gates (independent eating, generally independent in the washroom). A family using a wheelchair reads this row, learns it is not for them, and does not lose a day.
- **second entity**: the record covers two named things — the Dundas Learning Centre day programme and Civitan Place. Only one programme is described. Do not split into two rows on the evidence I have.

---

## H154. Kemp Care Network — Adult Day Wellness Program

**Verdict: BUILD-PROGRAM.** Free out-of-home day respite for adults with a progressive
life-limiting illness — **but the eligibility the register carries is superseded by the org's own
page, and the real gate is functional, not diagnostic.**

**Moved from `SHIP` on its substance.** The register's eligibility quote — > "Open to anyone with
life-threatening conditions." (Red Book) — is materially incomplete. Kemp's own page publishes a
four-part functional gate that the Red Book does not carry.

### Ruling on population fit (asked for explicitly)
**In population, with a stated boundary.** "Progressive life-limiting illness" is a condition gate,
not a disability label; but for an Ontario care receiver **under 65** the conditions that meet it —
ALS, advanced MS, Huntington's, metastatic cancer, advanced organ failure — are disabling
conditions, and the person's caregiver is exactly Antonio's user. What actually narrows the row is
**not** the diagnosis, it is the functional gate: a person who needs help feeding, toileting or
managing medications is **not eligible**. That is the opposite of the population most of this
cluster serves, and it must be written on the row, or the row will send the wrong families.

### Six tests
| test | result |
|---|---|
| entity | Kemp Care Network (Dr. Bob Kemp Hospice), Charitable Registration #134922392RR0001, published on its own site footer. Corroborated off-site by Red Book node 10531. |
| URLs | `redbook.hpl.ca/node/10531` **200 LOADED-OK** (Last Full Update **January 27, 2026**) · `https://kempcarenetwork.org/program/adult-day-wellness/` **200 LOADED-OK**, full programme body |
| catchment | Red Book Areas Served: > "Hamilton". Own site address 277 Stone Church Rd E, Hamilton. |
| in-population | **own site, verbatim, and this is the version to carry**: > "A safe and supportive environment where adults living with a progressive life-limiting illness can build meaningful connections, discover new friendships, and enhance their well-being." and > "For the safety of our staff and volunteers, prospective clients must be able to: Feed themselves independently / Manage toileting and personal care / Manage own medications / Participate safely in a group setting". Red Book's shorter version: > "Open to anyone with life-threatening conditions." |
| contact | 905-387-2448 · admin@kempcarenetwork.org (Red Book) · **programme-specific, first-party: Kayla Dennahower (R/TRO), Program Coordinator, volunteerprogram@kempcarenetwork.org or 905-387-2448 ext. 2209** |
| currency | first-party: the page carries a live "Kemp Care Network 50/50 Raffle — Get yours today" promotion and a current programme schedule; site advertises 2026 events. Registry leg: Red Book updated 2026-01-27. |

### Field-ready facts
- **when**: > "Every Wednesday, the Great Room at Dr. Kemp's House – Adult Hospice comes alive..." · > "The program runs from 10:00am - 2:00pm". (Red Book's hours table agrees: Wednesday 10:00–14:00, all other days closed.)
- **cost**: > "Thanks to the generosity of our community supporters and donors, this program is offered at **no cost** to eligible clients."
- **⚠ transport is the family's problem, first-party verbatim**: > "clients must have their own way of transportation to the program (i.e. DARTS, taxi, family members, drive themselves, etc.)." This is a direct interaction with `prog_hamilton_ats_darts` — a family needs DARTS eligibility *first*, and DARTS registration is not same-week.
- **route**: > "Contact for information or fill out and submit the hospice referral form" (Red Book) / "Fill the Interest Form" (own site) / or call the coordinator on ext. 2209.
- **day shape, first-party**: 10–11 group check-in; 11–12 art therapy / pet therapy with SPCA; 12 lunch; 1–2 mindfulness meditation. Staffed by palliative care specialists and trained hospice volunteers.
- **caveats a builder must not smooth over**: (1) the four-part functional gate; (2) one day a week only; (3) transport not provided; (4) it is a hospice programme — a family will read the framing, and the row should not disguise that.

---

# B. Developmental-services providers (H136, H138) and newcomer respite (H148)

## H136. CHOICES Association Inc.

**Verdict: BUILD-RESOURCE** (`loc_choices_association`). A DSO-gated, free, not-for-profit
developmental-services provider in Dundas serving Dundas / Flamborough / Hamilton.
**Second verdict named here: `DEPTH-EDIT loc_dsohnr`** — see below; it is the more valuable of the two.

**Moved from `SHIP`** — two things moved:
1. **Catchment is broader than the register recorded.** The register says "Area field 'Dundas'".
   The record's Areas Served block, read today, lists **three**: > "Dundas" / > "Flamborough" /
   > "Hamilton".
2. **The organisation's own site carries four services the Red Book record does not name at all** —
   Supported Group Living Residences, Supported Independent Living, Host Family, and two named
   Community Participation sites. The Red Book record describes only generic "community-based supports".

### Six tests
| test | result |
|---|---|
| entity | Choices Association Inc., > "a not-for-profit charity located in Dundas, Ontario" (own site, verbatim). Corroborated off-site by Red Book node 28301. Union-certified (S.E.I.U. page in its own nav). |
| URLs | `redbook.hpl.ca/node/28301` **200 LOADED-OK** (Last Full Update **April 21, 2026**) · `https://www.choicesgroup.org/` **200 LOADED-OK** · `/services` **200 LOADED-OK** · `/day-programs` **200 LOADED-OK** (renders as "Community Participation") · `/sta` **200 but EMPTY** — the Strategic Plan page has a heading and no content · `/passport-funding` and `/annual-reports-financial-statements` **404 at those guessed paths**; the live nav items exist, the paths differ. |
| catchment | Red Book Areas Served: > "Dundas" / "Flamborough" / "Hamilton". Own site, verbatim: > "participation may include small group activities or community-based programs throughout the Hamilton area." and > "Program activities are organized on-site and in surrounding communities of Dundas, Hamilton, and Waterdown areas." |
| in-population | Red Book, verbatim: > "Individuals with a confirmed developmental disability." Own site, verbatim: > "The Supported Independent Living (SIL) program provides individualized supports to adults with developmental disabilities". |
| contact | 905-628-6147 · choices@choicesgroup.org · 459 Ofield Rd S, Dundas ON L9H 5E2 · hours Mon–Fri 8am–4pm · **programme-specific, first-party: community@choicesgroup.org** for Community Participation |
| currency | first-party: `choicesgroup.org/sitemap.xml` **200**, `pages-sitemap.xml` `<lastmod>2026-03-06</lastmod>`. Registry leg: Red Book updated 2026-04-21. |

### Field-ready facts
- **cost**: Fee: **None**. Free at the point of use; the funding is ministry/DSO-side.
- **route**, Red Book verbatim: > "Referral through Developmental Services Ontario (DSO) Hamilton 905-297-5604."
- **services, own site, verbatim headings**: **Supported Group Living Residences (SGLR)** — > "With the support of Developmental Services Ontario (DSO), the matching process at Choices is designed to ensure that each person is supported to live in an environment where they are compatible with their peers"; **Supported Independent Living (SIL)** — > "SIL supports individuals in a variety of living arrangements — including those living on their own, with family members, or with roommates. ... The level of support varies from a few hours each day to a few hours each week"; **Host Family** — > "This program connects adults with developmental disabilities to families in the community ... Choices is responsible for screening, approving, and providing ongoing supervision of these living arrangements"; **Community Participation** — > "We currently have two Community Participation Programs available - Mohawk CP (Hamilton Mountain) and Ernest CP (Dundas)."
- **caveats**: Host Family is the rarest of these and is worth naming on the row — Antonio carries nothing describing a host-family arrangement in Hamilton as of 2026-08-20. Everything routes through DSO first: a family that has not completed a DSO application cannot start here.

### ⚠ The bigger find: `DEPTH-EDIT loc_dsohnr`

**Both sides quoted.** The row we carry, `loc_dsohnr` in `data/local_resources.csv`, carries exactly
one phone number: `1-877-376-4674`, and **no email**.

DSOHNR's **own** contact page — `https://dsohnr.ca/contact-us/` and `https://dsohnr.ca/contact/`,
both **200 LOADED-OK today** — publishes a per-area direct-dial list the row does not have, verbatim:

> "Toll-Free Phone: 1-877-DSO-HNR4 / 1-877-376-4674 · **Hamilton: 905-297-5604** · Brant:
> 905-512-0010 · Niagara: 289-477-5305 · Haldimand, Norfolk, Six Nations, New Credit: 905-296-0104
> · Email: info@dsohnr.ca · Address: 140 King Street East, Suite 4, Hamilton, ON, L8N 1B2 ·
> TTY: 905-667-0672 · Toll-Free Fax: 1-844-777-6663 · Hours: Monday – Friday: 8:30 am – 4:30 pm"

So the Red Book's 905-297-5604 is **not** a competing number to reconcile — it is DSOHNR's own
Hamilton direct line, first-party confirmed. Add the four area lines, the TTY, the email and the
hours to `loc_dsohnr`. (`dsontario.ca/dso-offices/hamilton-niagara-region` **404s today**; the
province's office index no longer holds that path — use `dsohnr.ca` as the source.)

---

## H138. Unique Optimism Outdoor and Community Support Services

**Verdict: BUILD-RESOURCE** (`loc_unique_optimism`). A small, very active Hamilton provider running
four named streams for adults with developmental disabilities, with **published per-season prices**.

**Moved from `SHIP`** — two facts in the register do not survive today's loads:
1. **"Some programs are Passport friendly" is a Red Book-only claim.** I searched all four of the
   org's own service pages today (`/trailblazersclub`, `/uo-tgif-nights`, `/trailblazersessions`,
   `/adventureclub`): the string "Passport" appears **zero times on every one**. Do not print
   Passport eligibility as a fact for this provider.
2. **"Fees vary by program, see website for details" understates it badly.** The website publishes
   hard prices, and most of the fall block is already **sold out**.

### Six tests
| test | result |
|---|---|
| entity | Unique Optimism Outdoor & Community Support Services, Hamilton ON; founder/director **Ashley Wilson** (named on both legs). Corroborated off-site by Red Book node 41220. |
| URLs | `redbook.hpl.ca/node/41220` **200 LOADED-OK** (Last Full Update **March 31, 2026**) · `https://www.uniqueoptimism.ca/` **200 LOADED-OK** · `/trailblazersclub` **200** · `/uo-tgif-nights` **200** · `/trailblazersessions` **200** · `/adventureclub` **200** |
| catchment | Red Book Areas Served: > "Hamilton". Own site contact block: > "Hamilton, ON". Venue named first-party: > "St. Stephen-on-the-Mount, 625 Concession St., Hamilton". |
| in-population | Red Book, verbatim: > "Open to all adults with developmental disabilities." Own site, verbatim: > "These 1:1 sessions are designed for adults with developmental disabilities who are ready to step out, build confidence, and engage in life beyond four walls." |
| contact | 905-746-3841 · pathfinder@uniqueoptimism.ca · Ashley Wilson, Founder and Director. **No street address** — it is a programme-at-venues operation, not a facility. |
| currency | **strongest in my batch.** `uniqueoptimism.ca/sitemap.xml` **200**, `pages-sitemap.xml` `<lastmod>2026-08-11</lastmod>` — nine days ago. Plus a fully dated Fall 2026 schedule on the live pages. |

### Field-ready facts — prices, first-party, all read today
- **The Trailblazers Club** (8-week evening programme), verbatim: > "Wednesdays / Sept 23, 2026 - Nov 11, 2026 / 8 Weeks / St. Stephen-on-the-Mount / 625 Concession St., Hamilton / 6:30 PM - 8:30 PM / All-Inclusive Price: **$260** (Future sessions may vary in price)" — includes > "8 unique themed weeks / Snacks each week / Materials and collectible Trail Tokens / No extra fees, just show up and have fun!"
- **The Adventure Club** (small-group outings, 3–6 people), fall 2026 block, verbatim per-outing prices: Club Gain **$50 (HST included)**; Movie Adventure **$75 (HST included)**; The Beatles Band **$105 (HST included)**; Bowling **$56 (HST included)**; Triple C Farm **$50 (HST included)**; Friday Night Hangs **$85 (HST Included)**. Verbatim: > "All outings and pricing are inclusive, including transportation (unless otherwise stated)."
- **Support workers and guardians are free**, verbatim (Trailblazers Club): > "1:1 Support Workers | Guardians — Welcome at no extra cost and encouraged to join the fun while supporting choice and independence." And (TGIF): > "Support workers, these nights are for you too. **ALWAYS** free admission, snacks, activities, and prize tickets."
- **⚠ Two facts that must be phrased true in both windows** (today, and after the dates pass):
  - **Trailblazers Club Fall 2026 is FULL as of 2026-08-20** — verbatim: > "All spots have been filled! Thank you!" It *runs* Sept 23 – Nov 11, 2026. Write it as: the fall block is sold out; the next block opens after it. Several Adventure Club outings are also marked **-FULL** (Club Gain, The Beatles Band, Bowling, Friday Night Hangs).
  - **TGIF Nights are not running.** Verbatim, on the TGIF page today: > "Check back in 2027!" Do **not** carry TGIF Nights as an available stream. Refresh trigger: re-check `/uo-tgif-nights` in January 2027.
- **capacity / sensory posture, first-party**: > "Tracking numbers in real time helps us stick to very comfy low-capacity limits. No overcrowding ... I recognize the need to keep things sensory friendly in terms of space and crowds." Adventure Club: > "Each supported outing is designed for just 3-6 Trailblazers at a time".
- **caveats a builder must not smooth over**: this is a **paid, private-pay** provider with a small
  capacity that sells out. It is not a funded service and there is no first-party evidence Passport
  can pay for it. Prices are per-season and will move — set a refresh trigger of one season.

---

## H148. Mishka Social Services — Twilight Connections Respite Program

**Verdict: BUILD-PROGRAM.** Free out-of-home respite at the newcomer × developmental-disability
intersection. Antonio carries nothing at that intersection in Hamilton as of 2026-08-20.

### Six tests
| test | result |
|---|---|
| entity | Mishka Social Services, **Registered Charity No. 796452092 RR 0001** (published on its own footer). Corroborated off-site by Red Book node 41267. |
| URLs | `redbook.hpl.ca/node/41267` **200 LOADED-OK** (Last Full Update **April 29, 2026**) · `https://mishkasocialservices.org/respite/` **403 to UA-spoofed curl — this is a Cloudflare interstitial, body = `<title>Just a moment...</title>` with a `challenges.cloudflare.com` CSP. It is a BLOCK, not a 404, and not an absence.** The same URL retrieved through `r.jina.ai` returns the **real page body** (title "Respite – Mishka Social Services", the org's own nav, the programme prose quoted below, the charity number) — not a fake-200. `mishkasocialservices.org/wp-json/...` is behind the same interstitial. |
| catchment | Own site, verbatim: the page is headed > "**Hamilton Social Program**" and "Respite" sits under the site's **"Hamilton Programs"** menu (alongside Sanad Hamilton, Mishka Therapy, BarakahBox Hamilton, Sawa Youth Centre). Red Book Areas Served: > "Hamilton". |
| in-population | Own site, verbatim: > "Designed to create a welcoming environment where newcomers, immigrants, and refugee youth with developmental disabilities can engage in recreational activities, and develop community and belonging while promoting social inclusion and personal growth." Red Book eligibility, verbatim: > "Open to all newcomer, immigrant, and refugee youth with developmental disabilities." |
| contact | own site, verbatim: > "For inquiries, please reach out to us at 289-864-4100, extension 705, or email us at intake@mishkasocialservices.org" · venue: Hamilton Mountain Mosque, 1545 Stone Church Rd E, Hamilton ON L8W 3P8 (Red Book) |
| currency | first-party: > "Copyright © 2026 Mishka Social Services"; the page serves assets from `/wp-content/uploads/**2026/08**/` and `/2026/04/` — content added this month. Registry leg: Red Book updated 2026-04-29. |

### Field-ready facts
- **cost**: Fee: **None** (Red Book). The own page publishes no fee at all — treat "free" as registry-sourced.
- **languages**: English and **Arabic** (Red Book Languages block).
- **route**: > "Fill out the registration form online or contact for information." (Red Book). First-party: a **REGISTER** button linking to a Google Form (`docs.google.com/forms/d/e/1FAIpQLSfbOjUb3Jw4MSajVnfgZs1vZCHIHT6RfebjOwQRodZ0xiI2nA/viewform`).
- **classification**: the Red Book files it under > "Children's Out of Home Respite Care" with the sub-tags "Immigrants/Refugees" and "Developmental Disabilities".
- **caveats a builder must not smooth over**: **there is no age band anywhere.** "Youth" is the only word either leg uses; the Red Book Age Range field is empty and the own page says nothing. Do not invent a range. Similarly, **no schedule and no venue are published on the org's own page** — the mosque address comes from the Red Book only. A family should call ext. 705 before turning up.
- **the org is bigger than this row**: Mishka runs Sanad, Mishka Therapy, BarakahBox, Sawa Youth Centre, a Senior Wellness Program and a Parenting Program in Hamilton, plus Niagara programmes. A provider row (`loc_mishka_social_services`) would be defensible; only Twilight Connections is evidenced to our disability bar today.

---

# C. AbleLiving / Thrive Group attendant-care cluster (H141–H144, H146)

## C0. The provider question, answered up front (asked for explicitly)

**Is AbleLiving / Thrive Group already carried as a resource row? No.**
`grep -c "AbleLiving" data/local_resources.csv` → **0**, as of **2026-08-20**.
`grep -c "AbleLiving" data/programs.csv` → **1**, and that single hit is inside the *notes* field of
`prog_halton_housing_related_supports`, verbatim:

> "Publicly named sites: Bethany Residence (**AbleLiving/Thrive Group**, 127 beds, Burlington,
> 905-335-3463) and Millhouse Resthome (12 beds, all-male, Acton)."

`grep -o "Thrive[^\",]*"` returns the same one hit. So AbleLiving exists in our data only as a
parenthetical inside a Halton programme's note. **There is no provider row.**

**Therefore: H141–H144 ship as four new `data/programs.csv` rows, and they need a new
`data/local_resources.csv` provider row first — `loc_ableliving_services` — or four programme rows
will point at an organisation the model cannot describe.** That provider row is the load-bearing
prerequisite for this whole sub-cluster; it is not optional and it is not a DEPTH-EDIT of anything.

**Also available and worth taking: `DEPTH-EDIT prog_halton_housing_related_supports`.** Our note says
only that Bethany is "AbleLiving/Thrive Group, 127 beds, Burlington". AbleLiving's own
`/programs/` page, **200 LOADED-OK today**, says, verbatim:

> "Bethany Residence — Located in Burlington, Bethany Residence is owned by the Halton Region and
> operated by AbleLiving Services. Admission to Bethany Residence is coordinated with the Halton
> Region and clients have access to a visiting Psychiatrist and General Physician to support their
> mental health needs. Bethany offers shared bedroom accommodation with all meals included as well as
> life skills, recreation and housekeeping supports in a large congregate setting. Personal support
> services are coordinated by Ontario Health at Home."

That adds four facts the Halton row does not carry: the ownership/operation split, the visiting
psychiatrist and GP, **shared bedroom** accommodation with meals included, and that PSW hours come
through Ontario Health atHome rather than from the operator. No contradiction — a clean depth edit.

### Entity, catchment and currency — established once for the whole cluster
| test | result |
|---|---|
| entity | **AbleLiving Services**, a member organisation of **Thrive Group** (own site, verbatim: > "AbleLiving is a non-profit charity that has been serving adults with physical disabilities for more than thirty-five years."). Corroborated off-site twice: Red Book org record `redbook.hpl.ca/node/7051` (**200 LOADED-OK**, > "Provides client-centered support services to adults with long term physical disabilities. Member of Thrive Group.", Last Full Update **October 6, 2025**) and HNHB Healthline `displayService.aspx?id=178878` "AbleLiving Services - Thrive Group" (**200 LOADED-OK**). |
| catchment | Own site, verbatim: > "These programs operate in Hamilton, Burlington, Stoney Creek, Binbrook, Paris, Hagersville and Mississauga." HNHB, Area Served, verbatim: > "Hamilton and Burlington". Red Book Areas Served on all four service records: > "Hamilton" (node 7101 adds > "Hamilton Downtown"). |
| currency | **HNHB record 178878 — "This information was last completely updated on August 11, 2026"**, nine days before today. First-party: > "Copyright 2026 © AbleLiving Services". |
| contact | 905-692-4465 · info@ableliving.org · fax 905-692-4622 · 565 Sanatorium Rd, Hamilton ON L9C 7N4 · hours Mon–Fri 9am–5pm (HNHB). Named staff, first-party via HNHB: Andrea Evershed, Senior Director Community Services, 289-408-8000 ext 150, aevershed@thrivegroup.ca; Krista Sheppard, Senior Director Community Services, ext 181, ksheppard@thrivegroup.ca. |

### ⚠ A live site defect a builder must know about
AbleLiving's own navigation is broken. Loaded today: `ableliving.org/` **200**,
`ableliving.org/programs/` **200** — but **`/our-story/` 404, `/recharge/` 404 and `/publications/`
404**, all three returning the site's own "The page you are looking for is no longer here" body while
still being linked from the live menu. **Only `/` and `/programs/` are safe to store as URLs.**

---

## H141. AbleLiving — Community Outreach Services (attendant care)

**Verdict: BUILD-PROGRAM.** Free in-home non-medical personal support. Requires `loc_ableliving_services` (see C0).

### Six tests
| test | result |
|---|---|
| entity | see C0 |
| URLs | `redbook.hpl.ca/node/27906` **200 LOADED-OK** (Last Full Update **October 6, 2025**) · `https://ableliving.org/programs/` **200 LOADED-OK** · `https://ableliving.org/` **200 LOADED-OK** |
| catchment | see C0. Own site names the stream **"Hamilton Community Outreach — Services in the greater Hamilton area."** |
| in-population | Red Book, verbatim: > "Open to all adults with a **permanent** physical disability." Own site, verbatim, is broader and does **not** say permanent: > "Community Outreach Services is designed to support individuals to live at home safely by providing essential, non-medical, personal support services for older adults and persons with disabilities on a scheduled basis." |
| contact | see C0 |
| currency | see C0 (HNHB 2026-08-11) |

### Field-ready facts
- **cost**: Fee: **None** (Red Book). HNHB org-level: > "Varies per program". Carry "no charge for the funded stream" and name the separate Fee for Service option below.
- **what you get**, Red Book verbatim: > "essential, non-medical personal support services for activities of daily living such as bathing and toileting, range of motion exercises, daily living activities, and light housekeeping. All services are provided in the client's own home."
- **⚠ the real gate is self-direction, and it is only on the own site**, verbatim: > "Clients living in their own home, living in the community, must be able to **direct their care needs and/or have an alternative support person or resource as a backup support** if needed." A person who cannot direct their own care and has nobody to do it for them is not eligible. That sentence matters more than "permanent physical disability" and the Red Book does not carry it.
- **route**: > "Contact for more information." Scheduled service, not on-demand. Specialised tasks can be delegated: > "Specialized services can be transferred to a personal attendant staff by a regulated health professional arranged through H&CCSS deemed appropriate after assessment."
- **caveats a builder must not smooth over**: the two legs **disagree on "permanent"**. Write the row using the org's own words ("persons with disabilities", plus the self-direction gate) and note that the Red Book record adds a permanence requirement. Do not silently pick one.
- **related streams on the same page, Hamilton-relevant**: Falls Prevention Programs (> "Exercise programs in the greater Hamilton area and Burlington"), Let's Go Home Program, Community Connector Programs (> "Services in the greater Hamilton area, Haldimand and Burlington"), Community Navigation Services.

---

## H142. AbleLiving — Homemaking Program

**Verdict: BUILD-PROGRAM.** Free client-directed housekeeping, meal prep and laundry, with a
**broader** disability gate than the attendant programme.

### Six tests
| test | result |
|---|---|
| entity | see C0 |
| URLs | `redbook.hpl.ca/node/27901` **200 LOADED-OK** (Last Full Update **October 6, 2025**) · `https://ableliving.org/programs/` **200 LOADED-OK** (own "Homemaking Program" section present) |
| catchment | see C0. Own site, verbatim: > "Community Home Support ... Client directed light housekeeping services for adults living with disabilities in their own homes in **Hamilton**. Low acuity care." |
| in-population | Red Book, verbatim: > "Open to all adults with a disability." Age Range: > "ages 18 and older". |
| contact | see C0 |
| currency | see C0 (HNHB 2026-08-11; the HNHB service list names "Homemaking Program" explicitly) |

### Field-ready facts
- **cost**: Fee: **None**.
- **what you get**: Red Book, verbatim: > "light housekeeping, meal preparation, and laundry services." Own site, verbatim: > "Our Homemaking Services include in-home essential housekeeping, laundry services and meal preparation support in accordance with the individuals service plan."
- **acuity ceiling, first-party**: > "Low acuity care." This is the practical limit — it is not a personal-care service. A family needing bathing/toileting help is on H141, not here.
- **⚠ do not merge with `prog_hamilton_home_management`.** Quoting both sides: the carried City row `prog_hamilton_home_management` is the City of Hamilton's financial/life-skills teaching service; this is physical homemaking delivered by a non-profit attendant-care agency. Same words, different things. The register flagged this and it is right — keep them apart, and cross-reference them so a caregiver who lands on one sees the other.
- **why it matters**: this fills the homemaking cell from the **non-municipal** side, which is the only way it gets filled.

---

## H143. AbleLiving — Shared Living Services

**Verdict: BUILD-PROGRAM.** Congregate accessible living with 24-hour personal support and life-skills
help, room-and-board charged. **Second verdict named here: `DEPTH-EDIT prog_halton_housing_related_supports`** (Bethany Residence — see C0).

### Six tests
| test | result |
|---|---|
| entity | see C0 |
| URLs | `redbook.hpl.ca/node/27891` **200 LOADED-OK** (Last Full Update **October 6, 2025**) · `https://ableliving.org/programs/` **200 LOADED-OK** |
| catchment | see C0. Own site names the Hamilton-area sites individually — see below. |
| in-population | Red Book, verbatim: > "Open to all adults with a physical disability or traumatic brain injury who have their other needs met and are willing and able to direct their own services." |
| contact | see C0. Hours: Mon–Sun 24 hours. |
| currency | see C0 |

### Field-ready facts
- **cost**: Red Book Fee/Service, verbatim: > "Room and board charges for congregate living." **No dollar figure is published on either leg.** Do not estimate one. The Red Book's own description says the townhouse is > "geared-to-income".
- **the sites, first-party and verbatim** (this is the part the Red Book does not have):
  - **Binbrook Project** — > "Owned and operated by Ableliving Services, Binbrook offers private and shared bedroom accommodations with ensuite privilege washrooms. Common dining in a large congregate setting and recreational and therapeutic exercise are available. **Criteria for Binbrook includes the requirement for nursing and personal support services.**"
  - **Mistywood Project** — > "Located in Stoney Creek, shared townhomes are owned by Stoney Creek Non-Profit Housing Corporation where private bedrooms with a shared washroom and a common dining area in a large congregate setting is offered."
  - **York Project** — > "Located in downtown Hamilton, York is a city owned social housing apartment building and offers private bedrooms with a shared washroom and a common dining area in a large congregate setting."
  - **Roxanne** — > "A City of Hamilton social housing building located in East Hamilton offering a private bedroom in a shared apartment setting. **Admission to Roxanne is specific to individuals discharged from the hospital or transferred from another program that creates a discharge from hospital.** Criteria for Roxanne includes the requirement for nursing and personal support services."
  - **Bethany Residence** — Burlington; see C0 for the full quote and the Halton depth-edit.
- **⚠ per-site admission gates are not uniform.** Roxanne is **hospital-discharge only**. Binbrook and Roxanne both require nursing plus personal support. A caregiver told "AbleLiving Shared Living takes people like your son" and then turned away at Roxanne has been failed by our row. Write the sites and their gates, not a single blended promise.
- **interaction**: York Project appears under **both** Supportive Housing and Shared Living on the org's own page. That is the org's own overlap, not our error — say so rather than deduplicating it away.

---

## H144. AbleLiving — Supportive Housing (24-hour attendant care, RGI)

**Verdict: BUILD-PROGRAM.** RGI one-bedroom apartments with 24-hour on-site attendant services.

**Moved from `SHIP`** — **the RENAME does not ship.** The register's rationale says this record
"Also records a RENAME: 'Participation House - Hamilton and District' → AbleLiving. Families still
use the old name; carry it as an alias." I could not evidence that today, on four independent legs:

1. **`ableliving.org/wp-json/wp/v2/search?search=Participation%20House`** — **200, empty array `[]`**.
   The organisation's own site contains **no** reference to Participation House anywhere.
2. **Red Book org record `node/7051`** (**200 LOADED-OK**, updated 2025-10-06) — full org record with
   an Agency Status field, a classifications block and a Thrive Group parent line. **No former-name
   field, no alias.**
3. **HNHB Healthline `id=178878`** (**200 LOADED-OK**, > "last completely updated on August 11, 2026")
   — full record with an executives block. **No former-name field, no alias.** Note that the *same*
   registry does record renames when they happen: its sibling record `id=110094` says, verbatim,
   > "working in partnership with Mind Forward Brain Injury Services (**formerly PHDABIS**)". So the
   absence here is meaningful, not a gap in the format.
4. **Web search** returns a live `participationhouse.net` that is **Participation House Markham** — a
   separate, still-operating charity. Nothing ties it to 565 Sanatorium Rd, Hamilton.

Per the brief — *"A surviving website is not evidence the organisation still exists under that name.
Only a dated third-party record with a former-name/successor field settles a rename"* — the reverse
also holds: **an asserted rename with no dated record behind it does not ship.** Build the row as
**AbleLiving Services** with no alias. If the alias is wanted, it is a separate BACKLOG item and the
missing thing is named at the end of this file.

### Six tests
| test | result |
|---|---|
| entity | see C0 |
| URLs | `redbook.hpl.ca/node/7101` **200 LOADED-OK** (Last Full Update **October 6, 2025**) · `https://ableliving.org/programs/` **200 LOADED-OK** |
| catchment | Red Book Areas Served: > "Hamilton" and > "Hamilton Downtown". |
| in-population | Red Book, verbatim: > "Open to all individuals with a physical disability or traumatic brain injury. Clients must be able to live safely in their home, direct their own services, and qualify to lease their own apartment." Own site, near-identical, verbatim: > "Clients must be able to live safely in their home, direct their own services and qualify to lease their own apartment." |
| contact | see C0. Hours: Mon–Sun 24 hours. |
| currency | see C0 (HNHB 2026-08-11 names "Supportive Housing - York", "- Palmer Place", "- Queenston Heights", "- Bethany Residence" as live programmes) |

### Field-ready facts
- **cost**: Red Book Fee/Service, verbatim: > "**Rent is geared to income and determined by the landlord**". That last clause is the one that matters — AbleLiving provides the attendant service, **not** the tenancy, so rent is negotiated with a third-party landlord.
- **what you get**, Red Book verbatim: > "a geared-to-income, fully accessible, one bedroom apartment, with 24-hour access to essential non-medical attendant and life skill support services, including meal prep and eating, bathing, dressing, transferring, continence, medication, housekeeping, essential communication, arranging transportation, and shopping."
- **the sites, first-party**: Aghabi Place · **Lakeside Court** (> "Working in partnership with PHDABIS to provide support to individuals with physical disabilities and acquired brain injuries") · Palmer Place (> "in a seniors' apartment setting") · **Queenston Heights** · **York Project**. ⚠ Cross-registry conflict a builder must not smooth over: the own site lists Aghabi Place and Lakeside Court under the Hamilton programme page, but HNHB record 110094 places **both in Mississauga** (1255 Vanrose St and 1022 Greaves Ave). The own site's `/programs/` page is a **single national page** covering Hamilton, Burlington, Stoney Creek, Binbrook, Paris, Hagersville *and* Mississauga — it does not partition the sites by city. Only Palmer Place, Queenston Heights, York, Roxanne, Mistywood and Binbrook are Hamilton-area on the evidence I have. Do not assert Aghabi or Lakeside are Hamilton sites.
- **partner name is stale on the own site**: AbleLiving still writes "PHDABIS"; HNHB records that body as **Mind Forward Brain Injury Services (formerly PHDABIS)**, updated 2025-12-10. Print "Mind Forward Brain Injury Services".
- **route**: > "Contact for information." No online application.
- **eligibility gate to keep verbatim**: three conditions, all of which must hold — live safely in your home, direct your own services, **and qualify to lease your own apartment**. The third is a credit/tenancy screen, not a disability screen, and it is where families get stuck.

---

## H146. Capability Support Services Inc. — Vis-Able Program

**Verdict: BUILD-PROGRAM.** Free dual-condition (vision loss **and** physical disability) attendant
plus orientation-and-mobility service. **Second verdict named here: `BUILD-RESOURCE loc_capability_support_services`.**

**Moved from `SHIP`** — three corrections, all from the org's own `/programs/` page loaded today.

### Settling the entity name we would print (asked for explicitly)
**Print "Capability Support Services Inc." and describe it as a Thrive Group organisation.** The
register's "aliases: 'Thrive Group', 'Cheshire Independent Living Services & CNIB Outreach Program'"
is wrong in two ways:
- **"Thrive Group" is not an alias, it is the parent.** Own site, verbatim: > "Thrive Group is a
  non-profit, charitable organization that acts as the umbrella organization for charities with a
  health care focus by sharing best practices and back office resources." The same page lists the
  four members side by side — Capability, **AbleLiving**, Idlewyld Manor, and a 221-bed Chedoke
  long-term-care residence. Capability and AbleLiving are **siblings**, and they share the
  565 Sanatorium Rd address and a website template. (Evidence of the shared template, and a live
  copy-paste bug on Capability's own page: > "Capability Support Services is CARF Accredited. ...
  **AbleLiving** has met the rigorous standards".) If we print "Thrive Group" as the name, the two
  siblings collapse into one and a caregiver cannot tell which agency to call.
- **"Cheshire Independent Living Services" is not evidenced.** `capabilitysupport.ca/wp-json/wp/v2/search?search=Cheshire`
  → **200, empty array `[]`**, today. No first-party trace. Do **not** carry it as an alias on the
  strength of a search-engine summary; treat it the same way as the Participation House claim.
- **"CNIB Outreach Program" is superseded by a live partner name.** The current first-party partner
  is **Vision Loss Rehabilitation Ontario** — see the quote below.

### Six tests
| test | result |
|---|---|
| entity | Capability Support Services Inc., a Thrive Group member. Corroborated off-site by Red Book node 6766. |
| URLs | `redbook.hpl.ca/node/6766` **200 LOADED-OK** (Last Full Update **October 6, 2025**) · `https://capabilitysupport.ca/` **200 LOADED-OK** · `https://capabilitysupport.ca/programs/` **200 LOADED-OK** (the Vis-Able section is on this page) |
| catchment | **Corrected.** The register recorded "Burlington area field". The Red Book Areas Served block, read today, lists **three**: > "Burlington" / "Halton" / "Hamilton". The own `/programs/` page is more specific still and settles it: > "**Vis-Able: Hamilton and Burlington**". |
| in-population | Red Book, verbatim: > "Must have both vision loss and a physical disability to qualify for service and require personal care." Own site, verbatim: > "Vis-Able is an alliance between Capability Support Services and Vision Loss Rehabilitation Ontario. It is a goal-based program that fosters and promotes independence for adults experiencing difficulties with daily living as a result of vision loss and a **permanent physical condition**." Age Range: > "Ages 16 and older". |
| contact | 289-408-8000 · info@capabilitysupport.ca · 565 Sanatorium Rd, Hamilton ON L9C 7N4 |
| currency | first-party: > "Copyright 2026 © Capability Support Services Inc." and a live > "Click Here for the Latest News & Updates" banner. Registry leg: Red Book updated 2025-10-06. **Weaker than the AbleLiving side of this cluster** — there is no dated post or date-modified. |

### Field-ready facts
- **cost**: Fee: **None**.
- **what you get**, Red Book verbatim: > "personal care with the aid of an attendant · vision loss specific training in the areas of orientation and mobility · home and personal management · communication skills".
- **route**: > "**Self referrals are accepted.**" This is unusual in the cluster and worth saying plainly — no DSO, no Ontario Health atHome, no physician referral needed.
- **age**: 16+, not 18+ — the only row in this cluster that starts at 16.
- **⚠ funder name conflicts on the org's own site.** Home page: > "funded by the **Ministry of Health**". `/programs/` page: > "funded by **Ontario Health West**". Both loaded today. Ontario Health West is the current structure; the home page is stale. Do not present the Ministry line as current.
- **caveats a builder must not smooth over**: the **double gate** is the whole row. Vision loss alone does not qualify; physical disability alone does not qualify; and the Red Book adds a third clause — > "and require personal care". A family with vision loss only should be routed to Vision Loss Rehabilitation Ontario directly.
- **provider-row facts for `loc_capability_support_services`**: catchment > "These services are delivered in Hamilton, Burlington and Haldimand County"; Hamilton congregate site > "**Helen Homes** is located in Hamilton and offers 24-hour attendant care to 9 individuals with physical disabilities in a congregate residential setting. Owned and operated by Capability Support Services."; also **Aspen Apartments** > "a social housing building, single floor apartment dwelling with 14 accessible units geared to housing low-income seniors, 60 years and older" (out of our ≤65 population — do not build it as a row).

---

# D. VON Hamilton (H150–H153)

## D0. Established once for all four VON items

**VON Hamilton is entirely absent from our inventory as of 2026-08-20** — `grep -o "VON[^\",]\{0,60\}"`
over `data/programs.csv` and `data/local_resources.csv` returns three hits, all inside ADP/assistive-device
routing notes ("…VON or CNIB) are exhausted", "…VON/CNIB first"), and **zero** in
`data/local_resources.csv`. **All four programme rows need a provider row first —
`BUILD-RESOURCE loc_von_hamilton`.**

| test | result (applies to H150–H153) |
|---|---|
| entity | **VON Hamilton**, a branch of the Victorian Order of Nurses for Canada, **Charitable Number 129 482 493 RR0001** (published on von.ca's own footer). Corroborated off-site twice: Red Book (HPL) and HNHB Healthline `displayService.aspx?id=180381` "Victorian Order of Nurses - Hamilton". |
| URLs | `https://von.ca/en/locations/hamilton` **200 LOADED-OK** (reached via a 301 from `/en/site/hamilton`) · `von.ca/en/von-care/home-adult-respite` **200 LOADED-OK** · `/overnight-weekend-respite` **200 LOADED-OK** · `/caregiver-supports` **200 LOADED-OK** · `/transportation` **200 LOADED-OK** · `hnhbhealthline.ca/displayService.aspx?id=180381` **200 LOADED-OK** |
| catchment | **First-party, verbatim, from von.ca's own Hamilton location page** — and this is the best catchment sentence in my whole batch because it enumerates the amalgamated municipalities: > "VON services are available in these cities; Ancaster / Flamborough / Binbrook / Stoney Creek / Dundas / Waterdown". Each service page additionally lists **Hamilton** by name in its "Service Locations / Offered in the following locations" block. HNHB Area Served: > "Hamilton and area". |
| contact | **905-529-0700** (branch main, first-party on von.ca) · fax 905-527-1919 · **vonhamilton@von.ca** (first-party via HNHB — the Red Book records no email for VON) · 414 Victoria Ave N, Hamilton ON L8L 5G8 · office hours Mon–Fri 8:30am–4:30pm · HNHB Application field, verbatim: > "Call * no referral required" |
| currency | first-party: HNHB's VON Hamilton record carries **dated upcoming events** — > "Caregiver Support Group - Virtual / Wednesday, September 02, 2026" — and dated VON Hamilton job postings (2026-07-29, 2026-07-17). The HNHB record itself: > "This information was last completely updated on **December 2, 2025**". Red Book records all updated **2026-04-23**. |

### ⚠ The price problem — stated plainly, because prices are load-bearing here

The three prices in the register (**$6/hr**, **$48/night**, **$14/round trip**) are **each
re-confirmed today on the Red Book record, and nowhere else.** Specifically:

- **von.ca publishes no prices at all.** All four programme pages are national service descriptions.
  Their only date is a footer > "© 2022 Victorian Order of Nurses for Canada" — a stale copyright,
  not a date-modified.
- **HNHB's VON Hamilton record says only > "Fees: Varies per program"** (updated 2025-12-02).
- The one first-party artifact that would carry the numbers — HNHB's
  `pdfs/VON_Hamilton_Community_Support_Services_Brochure.pdf`, **200, application/pdf, 1.15 MB,
  fetched today** — is an **image-only PDF**; its text is not extractable and the embedded JPEGs I
  pulled are decorative photographs, not text pages.

**So all three prices are DOWNGRADED to registry-sourced.** Ship them, but attributed:
"Red Book (HPL), record updated 2026-04-23" with an explicit "confirm the current rate when you
register" line. Do **not** present them as VON's published rates. A phone call to **905-523-1055**
would upgrade all three at once and is the single highest-value call in my batch (see the ledger).

---

## H150. VON Hamilton — In-Home Adult Respite ("Take-A-Break")

**Verdict: BUILD-PROGRAM.** In-home respite so a caregiver can leave the house. Requires `loc_von_hamilton`.

- **in-population, Red Book verbatim**: > "Open to caregivers of individuals with Alzheimer's disease, dementia, and physical disabilities who need a respite break from their caregiver role." Age Range: > "18 years and older".
- **first-party population line, von.ca verbatim**: > "Our in-home adult respite program provides temporary relief to caregivers of adults with a disability, dementia or other chronic illness." (Broader than the Red Book — "a disability", not "physical disabilities".)
- **cost**: > "$6 per hour" — registry-sourced, see D0.
- **route**: > "Contact to register. **Self-referral or referral by health professional.**" Contact 905-523-1055 ext. 405.
- **what actually happens, first-party verbatim**: > "We will visit you in your home to meet with you and your loved one to assess your respite needs and develop a suitable plan of care." · > "In-home respite visits typically occur **once a week, for a few hours at a time**." · > "Visits may also be scheduled on an occasional basis for coverage during medical appointments or other events."
- **what the worker does**, Red Book verbatim: > "social engagement, personal care, monitoring, supervision, activation, light housekeeping (meal prep, laundry), medication assistance, and attendant care (support travel to medical appointments)."
- **⚠ caveat**: "once a week, for a few hours" is the realistic shape. A caregiver reading "$6/hr in-home respite" may expect to buy 20 hours; the first-party page does not promise that.
- **⚠ the register's name is not VON's name.** "Take-A-Break" appears nowhere on von.ca or on the Red Book record today; the record title is "VON Hamilton In-Home Adult Respite" and the page title is "In-home Adult Respite". Print the real name; keep "Take-A-Break" out of the row unless the phone call confirms it as the local branch name.

---

## H151. VON Hamilton — Overnight / Weekend Respite

**Verdict: BUILD-PROGRAM.** Out-of-home overnight respite in a home-like centre.

**Moved from `SHIP`** — **the register's "NO-ELIGIBILITY-PROSE at record level" is wrong.** The
record does carry an Eligibility field, and I read it today. My task brief asked me to get it from
von.ca or say it is missing; it is not missing on either leg. Both, verbatim:

- **Red Book node 25766, Eligibility field**: > "Open to seniors, people with disabilities, or people with a chronic illness."
- **von.ca, first-party**: > "We operate several centres where seniors, people with intellectual or cognitive challenges or people with chronic conditions can receive overnight respite care in a home-like setting."

Note the two differ in a way worth carrying: the Red Book says "people with disabilities"; VON's own
sentence says "people with **intellectual or cognitive** challenges". Neither excludes the other, but
VON's own wording is narrower on the disability axis and broader on the cognitive one.

- **cost**: > "$48.00 per overnight" — registry-sourced, see D0.
- **hours, Red Book verbatim**: > "Overnight stay is available for **24 hours starting at 4pm, seven days per week**." That is the operationally useful fact — the "night" is a 24-hour block from 4pm, not a bed-time-to-morning stay.
- **route**: > "Contact to register." Contact 905-523-1055 ext. 6266.
- **what you get, verbatim**: > "Clients receive nutritious meals and help with activities of daily living and enjoy recreational and therapeutic activities. Clients are assisted by a multi-disciplinary team that monitors their progress."
- **⚠ caveat**: von.ca does not name the Hamilton centre or its address. The Red Book gives only the branch office (414 Victoria Ave N). **Where the overnight beds actually are is not published on either leg** — a family must ask.

---

## H152. VON Hamilton — Caregiver Supports ("From Stress to Strength")

**Verdict: BUILD-PROGRAM.** Free caregiver education and one-to-one support, in-home or by phone.

### The honest eligibility ruling (asked for explicitly)

**There is no disability-specific eligibility, on either leg, and I am not going to imply one.** The
Red Book Eligibility field, verbatim and in full: > "**Program open to adults, seniors, and family
caregivers.**" von.ca's own page describes the audience only as > "caregivers" and > "family
caregivers". No diagnosis, no disability, no age gate beyond "adults", no income test. Anyone caring
for anyone can call.

**Ships anyway, and here is the reason, stated so a reviewer can disagree with it.** This project's
inclusion rule requires a disability hook for *income-based* programmes; this is not income-based, it
is **caregiver-gated**, and Antonio's user **is** the caregiver. A free, local, in-home or
telephone-delivered caregiver-education service is directly usable by every user of this product
regardless of the care receiver's diagnosis. What must not happen is the row being written as though
it serves people with disabilities — it serves the person looking after them. Write the row from the
caregiver's side and say the eligibility is open.

- **cost**: Fee: **None**.
- **route**: > "Contact to register." Contact 905-523-1055 ext. 6261.
- **what you get**, Red Book verbatim: > "Skilled and compassionate VON professionals provide information, education, and emotional support to family caregivers. Caregiver Support groups are available virtually and in-person. Educational classes teach skills for managing stressful caregiving situations, developing self-care, regaining control, and linking with community resources. Services are offered either by telephone or an in-home visit, or as a three-part education series scheduled at different times and locations throughout the area."
- **first-party**: > "Our caregiver peer support groups allow you to share feelings, problems, ideas and information with other caregivers who are in similar circumstances."
- **⚠ the name.** The HNHB record calls the local product > "Caregiver Education Series \"Stress to Strength\"" — that is the closest first-party-ish corroboration of the register's "From Stress to Strength". **The registry name has no "From".** Print "Stress to Strength" (HNHB wording) or just "Caregiver Supports"; do not print "From Stress to Strength" as though VON uses it.
- **live dated hook worth carrying**: HNHB lists a recurring > "Caregiver Support Group - Virtual / Wednesday, September 02, 2026". Phrase true in both windows: there is a virtual caregiver support group running on a recurring Wednesday schedule; the next dated occurrence on record is 2026-09-02. Refresh trigger: re-read the HNHB events block quarterly.

---

## H153. VON Hamilton — Transportation Services

**Verdict: BUILD-PROGRAM.** Volunteer/paid-driver rides for people who cannot use conventional transit.

- **in-population + catchment in one sentence, Red Book verbatim**: > "Older adults and adults with disabilities living in the City of Hamilton who are unable to use other forms of transportation, such as public transit. **Walkers and canes accepted, cannot accommodate wheelchairs or children requiring car seats.**"
- **first-party corroboration, von.ca verbatim**: > "Our transportation services help seniors and adults with disabilities who have no access to transportation, so they can stay independent at home." · > "They may take clients to medical appointments, grocery shopping, adult day programs, to run errands or to other appointments or social outings."
- **cost**: > "$14 per round trip, plus parking if applicable" — registry-sourced, see D0.
- **route**: > "Contact to complete an intake questionnaire and register; **minimum 5 business days notice required** to book transportation." Contact **905-529-0700 ext. 3**. First-come, first-served.
- **⚠ the two exclusions are the entire reason to carry this row**: **no wheelchairs**, and **no children needing car seats**. A caregiver who books this for a wheelchair user loses a medical appointment. Both must be on the row verbatim.
- **interactions with rows we carry**: this is the complement to `prog_hamilton_ats_darts` — DARTS is the wheelchair-accessible option and this is not; and it is the transport answer for **H154 Kemp**, whose own page says clients must arrange their own way there. Also relevant to `prog_hamilton_taxi_scrip`.
- **caveat**: five business days' notice makes this useless for anything urgent. Say so.

---

# E. Brain injury, employment and injured workers (H162, H189, H190, H191)

## H162. Head Injury Rehabilitation Ontario (HIRO)

**Verdict: BUILD-RESOURCE** (`loc_hiro`). Provider row covering three services; **all three ship**.

**Moved from `SHIP` with a NEEDS-VERIFICATION tail** — **the three 500s are resolved.** My task named
them explicitly. Re-checked today, UA-spoofed curl:

| URL | sweep status | **status today, 2026-08-20** |
|---|---|---|
| `hiro.ca/services/community-services/group-services/` | HTTP 500 | **200 LOADED-OK, 174,863 bytes, full page body** |
| `hiro.ca/services/community-services/outreach-services/` | HTTP 500 | **200 LOADED-OK, 160,674 bytes, full page body** |
| `hiro.ca/services/` | HTTP 500 | **200 LOADED-OK, 153,684 bytes** |
| `hiro.ca/services/residential-services/` | 200 | **200 LOADED-OK** |
| `hiro.ca/` | 200 | **200 LOADED-OK** |

It was a transient server fault, exactly as the brief predicted. **Nothing here is defunct.** The two
community-service lines ship — no PHONE, no BACKLOG.

### Six tests
| test | result |
|---|---|
| entity | Head Injury Rehabilitation Ontario (HIRO), 225 King William Street, **Suite 508**, Hamilton ON L8R 1B1. Corroborated off-site by three Red Book records (nodes 36571, 41368, 36576), all **200 LOADED-OK**, all Last Full Update **November 4, 2025**. |
| URLs | five, all **200 LOADED-OK** today — table above. Plus `hiro.ca/about-us/transparency/board-meeting-minutes/` **200 LOADED-OK**. |
| catchment | **Own site is much wider than the Red Book, and this is the correction.** Red Book Areas Served on all three records: > "Hamilton" (Group Services adds "Hamilton Downtown"). HIRO's own Outreach page, verbatim: > "HIRO provides ABI rehabilitation in the community, at home and/or virtually throughout the following regions: **Hamilton / Burlington / Niagara / St. Catharines / Brant / Haldimand-Norfolk**". Residential, verbatim: > "Our residential homes are located in communities throughout the **Hamilton, Vineland and St. Catharines** regions." |
| in-population | All three Red Book records, verbatim and identical: > "Open to all adults with an acquired brain injury." Age Range on Group and Residential: > "ages 18 and older". |
| contact | 905-523-8852 · info.news@hiro.ca · 225 King William St, Suite 508, Hamilton ON L8R 1B1 |
| currency | **first-party dated artifact, confirmed**: the Board Meeting Minutes page carries year tabs 2026 / 2025 / 2024 and links minutes PDFs uploaded to `/wp-content/uploads/**2026/07**/Feb.pdf` and `/2026/06/` — board minutes published within the last two months. |

### Field-ready facts
- **Group Services** (day programme) — cost **None**. First-party, verbatim: > "The Group Services day program is located in the heart of Hamilton." · > "Daily programming offered Monday – Friday at the main office, virtually and/or within the local community". Clinical add-on, verbatim: > "Access to clinical services offered on **Clinic Wednesdays**, which may include: Educational sessions by a behaviour therapist / Dental hygiene / Nursing presentations and taking vital signs / Social work and therapeutic activities / Case co-ordination". Space, verbatim: > "Fully accessible recreation room ... Accessible kitchen ... Access to quiet area ... Dedicated medication room for administering medication on-site ... **Accessible via public transit and DARTS**." **24-hour crisis line**, verbatim on both community pages: > "24-hour access to internal crisis line (i.e. HelpLine)".
- **Outreach Services** — cost **None**. In-community, in-home and virtual. Verbatim: > "The focus is on skill development in areas of independent functioning, self-direction, prevocational and vocational pursuits. Staff may assist clients with hospital/emergency department avoidance, managing medications or physical health, establishing predictable daily routines".
- **Residential Services** — cost, Red Book verbatim: > "fees vary, contact for details". **Six named residences, first-party**: Campden Heights · Cathy Wever Place · Elmhurst Place · John Reesor Centre · Kenny House · Ravenda Place · plus a **Transitional Living Service**. Placement, verbatim: > "we will determine the best placement based on factors including **risk to self or others, risk of elopement, degree of support required and accessibility requirements**." Red Book adds: > "Residents will be placed in one of the facilities as part of the application process."
- **route**: > "Application form and medical status forms are available online. Complete and return via email, fax, or mail." (Red Book). Own site has an **APPLY FOR SERVICE** button and an "admissions application" link on the Residential page.
- **interactions**: HIRO shares 225 King William St with **Goodwill's Hamilton Downtown Career Centre** (H190) — two disability services at one downtown address, worth cross-referencing. HIRO's own page names **DARTS** access, which ties to `prog_hamilton_ats_darts`.
- **caveats**: an ABI-only gate. Residential is the only priced stream and no figure is published anywhere. The 24-hour HelpLine is described as **internal** — it is for existing clients, not a public crisis line; do not present it as one.

---

## H189. Empowering Abilities Program — The Career Foundation (Hamilton)

**Verdict: BUILD-PROGRAM.** Free, federally funded, disability-specific employment programme with a
**self-disclosure** standard rather than a medical-proof standard.

### Six tests
| test | result |
|---|---|
| entity | **The Career Foundation** (the org's own styling, with "The"). Corroborated off-site by Red Book node 27496. ⚠ Domain split, both live: the website is **careerfoundation.com**, the email domain is **careerfoundation.org**. |
| URLs | `redbook.hpl.ca/node/27496` **200 LOADED-OK** (Last Full Update **April 27, 2026**) · `https://careerfoundation.com/programs/eap/` **200 LOADED-OK** (page title "Services for Persons with Disabilities") · `https://careerfoundation.com/contact-us/` **200 LOADED-OK** |
| catchment | Red Book Areas Served: > "Hamilton". **First-party confirmation from the org's own contact page, verbatim**: > "Empowering Abilities - Hamilton / James Street South & Hunter Street West / 110 James Street South / Hamilton, ON L8P 2Z2". |
| in-population | Red Book, verbatim, four criteria: > "have a self-disclosed disability / legally entitled to work in Canada / little to no recent employment history / willing to participate in program over a duration of 10 weeks". Own site, verbatim (shorter): > "Eligible participants must have a **self-disclosed disability** and be willing to participate in different program elements for up to 10 weeks." |
| contact | **first-party, both from careerfoundation.com**: office line **(905) 667-0321**, eap@careerfoundation.org, 110 James Street South, Hamilton ON L8P 2Z2, > "Monday to Friday: 8:30 a.m. to 4:30 p.m."; and staff-direct **Elaine Logie, Project Coordinator, 437-703-7646 ext. 730, elogie@careerfoundation.org**. |
| currency | first-party, and **weak**: > "Copyright © **2025** The Career Foundation" — a stale copyright while we sit in August 2026, and there is no date-modified. The programme page is otherwise fully live (working application button, current staff names, current partner/funder logos). Registry leg: Red Book updated 2026-04-27. |

### Field-ready facts
- **cost**: Fee: **None**.
- **funder, Red Book verbatim**: > "This program is funded by the Government of Canada through the **Opportunities Fund**." (The own page says only "Program Funder" beside a logo.)
- **what you get**, Red Book verbatim: > "job coaching / work placements / industry-specific certifications / first aid/CPR and WHMIS training / **wage subsidies for job placements**". Own site names the certifications: > "Customer Service, Retail Sales & Loss Prevention, SmartServe, Safe Food Handling, WHMIS, and First Aid/CPR."
- **route**: > "Complete the registration form online." (Red Book) / a **"Submit Now"** application-of-interest button (own site).
- **⚠ the two legs disagree on how many gates there are.** The own page states **two** (self-disclosed disability; willing to participate up to 10 weeks). The Red Book states **four**, adding "legally entitled to work in Canada" and "little to no recent employment history". Carry all four but attribute the two extra ones to the Red Book — a family with a recent work history should ask rather than self-reject.
- **the fact worth leading with**: **"self-disclosed"**. No medical documentation, no ODSP status, no DTC certificate. That is rare and it is what makes this row useful.
- **caveat**: the register's contact and the own-site contact are **both real and both first-party** — 905-667-0321 is the Hamilton office, 437-703-7646 ext. 730 is the coordinator's direct line. Carry the office line as primary.

---

## H190. Goodwill Pathways to Employment — Goodwill Industries, Ontario Great Lakes

**Verdict: BUILD-PROGRAM.** A **paid** transitional-aged-youth disability employment programme, delivered in Hamilton.

### Catchment — settled first-party, as my task required
The register flagged: *"the Red Book area field says 'Halton' while delivery is at 225 King William
St, Hamilton."* Two corrections:

1. **The Red Book does not say "Halton" alone.** Read today, node 41321's Areas Served block lists
   **both**: > "Halton" / "Hamilton".
2. **Hamilton delivery IS first-party confirmed.** Goodwill's own
   `goodwillindustries.ca/hamilton-downtown-career-centre/` — **200 LOADED-OK today** — says,
   verbatim: > "visit us at **225 King William St (Suite 107) in Hamilton, Ontario**" with > "Phone:
   905-526-8482 **ext. 2307**" (the exact number and extension the Red Book carries), and then, under
   the heading > "Our Goodwill Career Centre in Hamilton services all job seekers and is also funded
   to facilitate the following specialized employment programs:", it lists **Pathways to Employment**
   by name with its own description. **Catchment: Hamilton, first-party, settled.**

### Six tests
| test | result |
|---|---|
| entity | Goodwill Industries, Ontario Great Lakes. Corroborated off-site by Red Book node 41321. |
| URLs | `redbook.hpl.ca/node/41321` **200 LOADED-OK** (Last Full Update **July 16, 2026**) · `https://www.goodwillindustries.ca/` **200 LOADED-OK** · `https://www.goodwillindustries.ca/hamilton-downtown-career-centre/` **200 LOADED-OK** — the register recorded goodwillindustries.ca as "NOT-SEPARATELY-LOAD-CHECKED"; it is checked now, and the deeper Hamilton page is the one to store. ⚠ `goodwillindustries.ca/wp-json/wp/v2/search?search=Pathways` returns **no dedicated Pathways page** — the programme lives *inside* the Hamilton Downtown Career Centre page, so store that URL, not a guessed `/pathways/`. |
| catchment | see above — first-party Hamilton. |
| in-population | Red Book, verbatim: > "Open to all people ages 15-30 years with disabilities or health conditions that make it difficult to find work." Own site, verbatim: > "This program helps people **between 15 and 30 years of age with disabilities or health conditions that make it difficult for them to find work**." |
| contact | 905-526-8482 ext. 2307 · 225 King William St, **Suite 107**, Hamilton ON L8R 1B1 · in-office and virtual hours > "Monday-Friday, 8:30 am – 5:00 pm" · walk-ins > "EVERY TUESDAY & THURSDAY 9:00 am – 3:00 pm". ⚠ the own page obfuscates the programme email as "[email protected]"; the Red Book gives `customerservice@goodwillindustries.ca`. |
| currency | **first-party and strong**: the Hamilton page carries a dated upcoming workshop — > "August 24, 2026 @ 09:30 am - August 24, 2026 @ 10:30 am / Networking Session with Employment Development Specialists / Hamilton, ON" — and the site's home banner reads > "Read Our 2026 Annual Report!". Registry leg: Red Book updated 2026-07-16. |

### Field-ready facts
- **cost**: Fee: **None** — and it **pays**. Own site, verbatim: > "It offers **7 weeks of paid employment skills training, where participants earn minimum wage for 150 hours of pre-employment training.** Participants also receive employment coaching, one-on-one mentorship, and job readiness training". Red Book adds: > "7 weeks of paid employment skills training **and a 12 week employment opportunity**". Own site adds: > "program staff provide ongoing support and monitor progress during the first 12 weeks of employment."
- **age band**: hard **15–30**. This is a transitional-aged-youth row — it is the one thing in my batch aimed squarely at the 18-transition.
- **funder**: > "This project is funded by the Government of Canada." (Red Book)
- **route**: > "Contact for information." (Red Book) / > "Contact us at [email] to learn more about this program!" (own site). No online form.
- **interactions**: same address as **HIRO** (H162), 225 King William St. Wage income interacts with ODSP earnings rules — flag, do not compute.
- **⚠ three more disability-relevant Goodwill Hamilton programmes are on that same page and are NOT in the register.** I am recording them as finds for the orchestrator, not shipping them myself (they are outside my 21 and I have not run the full six tests on each):
  - **ODSP Caseworker Support**, verbatim: > "If you are between the ages of 16-65, have a disability (or self-identified barrier to employment), and are having trouble finding or keeping a job, we can provide free services to assist you. Services include employment counselling and planning, vocational assessments, life skills, work placements and job shadowing with supported coaching and more." — an explicit 16–65 disability gate, which is **exactly our population band**.
  - **T.E.A.M. (Transitional Employment and Mentoring)**, verbatim: > "An 8-week program designed to assist people with disabilities obtain and identify skills, while working toward employment, volunteering, or recreational programs."
  - **Better Jobs Ontario** (formerly Second Career) — generic, but verbatim: > "Additional funding may be available for childcare, **disability-related supports**, living away from home..." with > "You can apply for up to $28,000 ... and basic living allowance (up to $500 per week)."

---

## H191. Hamilton and District Injured Workers' Group

**Verdict: BUILD-RESOURCE** (`loc_hdiwg`). Free peer-run WSIB navigation and form-completion help —
the work-acquired-disability path Antonio does not cover locally.

### Six tests
| test | result |
|---|---|
| entity | Hamilton & District Injured Workers' Group. Corroborated off-site by Red Book node 36696. |
| URLs | `redbook.hpl.ca/node/36696` **200 LOADED-OK** (Last Full Update **August 22, 2025**) · `https://hdiwg.net/` **200 LOADED-OK**, full body with a live post archive |
| catchment | Red Book Areas Served: > "Hamilton". Own site masthead: > "Hamilton & District Injured Workers Group", address 709 Barton St., Hamilton. |
| in-population | Red Book, verbatim: > "Open to all injured workers in Hamilton and their families." Service description, verbatim: > "Offers a variety of services to help **disabled or injured workers**, and family, friends, and co-workers of workers injured or killed on the job." |
| contact | **first-party, from the org's own footer**: > "709 Barton St. Hamilton, ON. L8L 3A5 / Phone: 905 543 9090 / Toll free: 877-543-4349 / Fax: 905 543 1775 / Send us an Email : hamiltoninjuredworkers@hdiwg.net" |
| currency | **the strongest first-party currency in my batch.** A live dated post archive: RISE UP! (**July 21, 2026**) · Rights Don't Retire and LOE Updates! (**April 13, 2026**) · National Day of Mourning Handcrafted Ribbons (March 23, 2026) · Sarcoidosis Diagnosis (March 17, 2026) · Tenant Help from the City of Hamilton (February 26, 2026). Monthly archives run continuously through **July 2026**. Footer: > "© 2026". |

### Field-ready facts
- **cost**: Fee: **None**.
- **what you get**, Red Book verbatim: > "educational seminars and workshops / guest speakers / information on current and pending legislation / **private consultation** / **assistance with completing forms** / **monthly peer support meetings**".
- **route**: > "Contact for information." Phone 905-543-9090 or toll-free 1-877-543-4349. **The toll-free number is in the Red Book but not in the register — carry it.**
- **the row's real job**: this is a **peer** organisation, not a legal clinic and not WSIB. It fills the gap between "my claim was denied" and a lawyer. Cross-reference `loc_hamilton_legal_clinic`.
- **⚠ a live policy claim on their site that must NOT be shipped as fact.** Their own post dated **April 13, 2026** says, verbatim: > "The Minister of Labour announced today that they are updating the age 65 cut off within the WSIB's Policy. Plus, they are making good on Ford's 2022 promise to raise LOE from 85% to 90%." This is an **advocacy group reporting a government announcement**, not the government's own dated source, and it touches two things that would matter enormously to our users (the WSIB **age-65 cut-off** and the **Loss of Earnings rate**). Do **not** put either figure in a row on this evidence. It is a strong lead for a separate, authoritative WSIB check — logged in the residue below.
- **local usefulness worth noting**: their February 26, 2026 post links the City of Hamilton's Tenant Support Program guide and the Tenant Defence Fund — > "If you don't have online access please call us at 905-543-9090 for an appointment to pick up a copy of the guide." That is a real, human, no-internet-required routing service.

---

# Close-out

## (a) Verdict counts

| verdict | n | items |
|---|---:|---|
| `BUILD-PROGRAM` | 15 | H132 · H137 · H141 · H142 · H143 · H144 · H146 · H148 · H150 · H151 · H152 · H153 · H154 · H189 · H190 |
| `BUILD-RESOURCE` | 5 | H133 · H136 · H138 · H162 · H191 |
| `BACKLOG` | 1 | H135 |
| `DEPTH-EDIT` | 0 as a primary verdict — **3 named as secondary** | `loc_dsohnr` (under H136) · `prog_halton_housing_related_supports` (under H143) · — |
| `CORRECTION-EDIT` / `REJECT` / `PHONE` | 0 | — |
| **total** | **21** | |

**Three provider rows are prerequisites, not extras**, and are named inside their entries rather than
counted separately: `loc_ableliving_services` (blocks H141–H144), `loc_von_hamilton` (blocks
H150–H153), `loc_capability_support_services` (blocks H146). If the build writes the programme rows
without them, twelve of my fifteen BUILD-PROGRAM rows point at organisations our data cannot describe.

## (b) Movement list — every item whose verdict or substance differs from the register

| item | register said | what moved |
|---|---|---|
| **H135 Bloom** | SHIP | → **BACKLOG.** Site loads, but its own dated artifacts are ©2019 and a sitemap `lastmod` of **2024-10-11** — 22 months stale. No 2026 first-party evidence of operation. Fails test 6. Everything else is at the bar. |
| **H133 Adults in Motion** | SHIP as `program`, `already_carried: no` | → **BUILD-RESOURCE.** We already carry `loc_adults_in_motion_oakville`; build Hamilton as its sibling resource row. Also: the register's URL **301s** to `/day-programs`, and the own site says adults are "typically **21** and up", not 18+. |
| **H144 AbleLiving Supportive Housing** | SHIP + "records a RENAME … carry it as an alias" | → **BUILD-PROGRAM, rename dropped.** Four legs today found no former-name record: own-site wp-json search empty · Red Book org record 7051 no alias field · HNHB record 178878 (updated **2026-08-11**) no alias field, though the *same registry* does record renames ("Mind Forward Brain Injury Services (formerly PHDABIS)") · the live "Participation House" is **Markham**, a different charity. Ship without the alias. |
| **H146 Capability Vis-Able** | SHIP; "Burlington area field"; aliases "Thrive Group", "Cheshire Independent Living Services & CNIB Outreach" | → **BUILD-PROGRAM with three corrections.** Areas Served is **Burlington + Halton + Hamilton**, and the own page says **"Vis-Able: Hamilton and Burlington"**. "Thrive Group" is the **parent**, not an alias — AbleLiving is a sibling. "Cheshire" returns **empty** on the org's own site. The live partner is **Vision Loss Rehabilitation Ontario**, not "CNIB Outreach". |
| **H151 VON overnight** | SHIP; "NO-ELIGIBILITY-PROSE at record level" | → **BUILD-PROGRAM; the eligibility exists on both legs.** Red Book: "Open to seniors, people with disabilities, or people with a chronic illness." von.ca: "seniors, people with intellectual or cognitive challenges or people with chronic conditions". |
| **H154 Kemp** | SHIP; "Open to anyone with life-threatening conditions" | → **BUILD-PROGRAM with the eligibility replaced.** The org's own page publishes a **four-part functional gate** (feed self · manage toileting and personal care · manage own medications · participate safely in a group) plus "clients must have their own way of transportation". Population ruling: in-scope, with that gate written on the row. |
| **H162 HIRO** | SHIP, "two 500-ing community-service URLs are the NEEDS-VERIFICATION part" | → **BUILD-RESOURCE; all three 500s are 200 today** with full bodies (174KB / 160KB / 153KB). Community services ship. Catchment corrected upward: the own site says Hamilton **+ Burlington, Niagara, St. Catharines, Brant, Haldimand-Norfolk**. Currency confirmed via board minutes uploaded 2026-07. |
| **H190 Goodwill** | SHIP; "Area field 'Halton'"; own site "NOT-SEPARATELY-LOAD-CHECKED" | → **BUILD-PROGRAM, catchment settled first-party.** The Red Book lists **Halton AND Hamilton**; Goodwill's own Hamilton Downtown Career Centre page names Pathways to Employment, 225 King William St **Suite 107**, and the same ext. 2307. Store that page, not the bare domain. **Three further disability programmes found on it** (ODSP Caseworker Support 16–65 · T.E.A.M. · Better Jobs Ontario disability supports). |
| **H136 CHOICES** | SHIP; "Area field 'Dundas'"; DSO number "should be reconciled" | → **BUILD-RESOURCE + a DEPTH-EDIT the register did not see.** Areas Served is **Dundas + Flamborough + Hamilton**. The DSO number needs no reconciling: **dsohnr.ca's own contact page confirms 905-297-5604 as DSOHNR's Hamilton direct line**, alongside Brant/Niagara/Haldimand lines, a TTY, an email and hours — none of which `loc_dsohnr` carries today. |
| **H138 Unique Optimism** | SHIP; "Some programs are Passport friendly"; "fees vary" | → **BUILD-RESOURCE with the Passport claim struck.** "Passport" appears **zero times** across all four of the org's own service pages. And fees do not "vary" — they are published: Trailblazers Club **$260/8 weeks** (currently **FULL**), Adventure Club **$50–$105 per outing** (several FULL), support workers free. **TGIF Nights are not running** — "Check back in 2027!". |
| **H132 Above and Beyond** | SHIP; "Copetown … Dundas" | → **BUILD-PROGRAM**, but the org's own site writes the address as **Hamilton**, not Dundas (Copetown is former Flamborough). Own site adds a fact nobody had: **"adult change table and hoyer lift"** — the only accessible-for-personal-care adult day programme in the batch. |
| **H150 / H153 VON prices** | SHIP with $6/hr, $48/night, $14/round trip as facts | → **shipped but DOWNGRADED to registry-sourced.** von.ca publishes **no prices** (footer © 2022); HNHB says only "Varies per program"; the one dated brochure is an **image-only PDF**. All three figures re-confirmed today on the Red Book alone (record updated 2026-04-23). Attribute them, and add "confirm at registration". Also: **"Take-A-Break" is not VON's name** — it appears nowhere on either leg today. |
| **H152 VON caregiver** | SHIP | → **BUILD-PROGRAM with the eligibility stated as open.** There is no disability gate on either leg: "Program open to adults, seniors, and family caregivers." It ships because it is **caregiver-gated** and our user is the caregiver — not because it is disability-specific. Also the name: HNHB records it as **"Stress to Strength"**, with no "From". |
| **H189 Career Foundation** | SHIP | → **BUILD-PROGRAM**, contact confirmed first-party (110 James St S, 905-667-0321, Mon–Fri 8:30–4:30) plus a coordinator direct line. Two legs disagree on gate count (own site 2, Red Book 4) — carry all four, attributed. Currency is the weak point: the site's only date is **"© 2025"**. |

Unmoved and clean: **H137**, **H141**, **H142**, **H143**, **H148**, **H191**.

## (c) Unsettled — and exactly what is missing

1. **H135 Bloom Adult Day Program — currency only.** Missing: one dated first-party artifact showing
   2026 operation. Cheapest fix: **905-317-2291** — *"Is the Bloom Adult Day Program running this
   fall, what are the hours, and what does a day cost?"* Everything else is already at the bar. This
   is the only physical-disability-admitting adult day programme I found in Hamilton, so the hole is real.
2. **The AbleLiving ← Participation House rename.** Missing: a **dated third-party record with a
   former-name or successor field** — a CRA charity-listing former-name entry, a Corporations Canada
   / Ontario Business Registry amendment record, or an Ontario Health / ministry funding-agreement
   document naming both. Four legs found nothing today. Until one exists, ship no alias.
3. **The "Cheshire Independent Living Services" alias on Capability.** Missing: the same thing —
   a dated record with a former-name field. Their own site returns **empty** for "Cheshire". A web
   search *summary* asserted a 2006 amalgamation of Halton Cheshire Homes and Helen Zurbrigg
   Non-Profit Homes, but I did not load a dated source saying it, so I am not carrying it.
4. **VON Hamilton's three prices.** Missing: any first-party publication. One call to
   **905-523-1055** settles $6/hr (ext. 405), $48/night (ext. 6266) and, via **905-529-0700 ext. 3**,
   $14/round trip — and would also settle whether "Take-A-Break" is the local branch name and where
   the overnight respite beds physically are (published nowhere).
5. **H148 Mishka — no age band, no schedule, no venue on the org's own page.** The Red Book supplies
   the mosque address and "Fee: None"; the own page supplies neither. Missing: an age range and a
   session schedule. Ask on **289-864-4100 ext. 705**.
6. **H143/H144 AbleLiving site-by-city.** The org's `/programs/` page is one national page and does
   not partition sites by city; HNHB places Aghabi Place and Lakeside Court in **Mississauga**.
   Missing: a per-city site list. Until then, assert only Palmer Place, Queenston Heights, York,
   Roxanne, Mistywood and Binbrook as Hamilton-area.
7. **The HDIWG WSIB policy claim** (age-65 cut-off being updated; LOE 85% → 90%), dated 2026-04-13 on
   their own site. Missing: the authoritative WSIB / Ministry of Labour source. Both figures would
   materially affect our users. **Do not ship either on this evidence** — it needs its own check.

### Blocks recorded as blocks, not absences
- `mishkasocialservices.org/respite/` and its `/wp-json/` — **403 Cloudflare interstitial** to
  UA-spoofed curl (body: `<title>Just a moment...</title>`, `challenges.cloudflare.com` CSP). Real
  content retrieved through `r.jina.ai` and verified as a genuine page body, not a fake-200.
- `dsontario.ca/dso-offices/hamilton-niagara-region` — **404** today; the province's office-index path
  has moved. Not an absence of the office; `dsohnr.ca` serves it.
- `ableliving.org/our-story/`, `/recharge/`, `/publications/` — **404** while still linked from the
  live menu. A site defect, not a service ending.
- `goodwillindustries.ca/job-training-careers/` — **404** (a guessed path of mine, not a stored URL).
- `choicesgroup.org/passport-funding` and `/annual-reports-financial-statements` — **404** at those
  guessed paths; the nav items exist under different slugs.

## (d) Tool-call count

**53 tool calls.** No search cap hit — I used **2 WebSearch calls** and **1 WebFetch**, both only on
the two rename questions, and neither returned a source I was willing to rely on. Everything else was
UA-spoofed `curl` and local `grep`/Python. **No sub-agents spawned** (0 of the 2 permitted).
**No writes to `data/`, no commit, no push.**

---

# §D. Health and condition organisations · sensory · adapted recreation · Indigenous bodies · the directory layer

**Verified live 2026-08-20.** Every URL below was loaded by me today; the status recorded is today's
status, not the sweep's. Where a fact moved, the move is stated, not smoothed over.

Batch: 37 register candidates + the 6 evidence blocks in `notes/w0p2_pool/hamilton/10_sub_a_conditions.md`
(E1–E6). **E3 and H254 are the same service** (SAM Aphasia Program), so the batch resolves to
**42 distinct items**.

---

## Verdict summary

| verdict | n | items |
|---|---:|---|
| `BUILD-PROGRAM` | 18 | H155 · H156 · H157 · H159 · H171 · H174 · H175 · H176 · H178 · H179 · H180 · H181 · H184 · H185 · H192 · H193 · H195 · H197 · H199 · H275 · E2 · E4 · E3/H254 *(counted as 18 distinct rows below)* |
| `BUILD-RESOURCE` | 7 | H158 · H161 · H177 · H242 · H222 · H223 · E1 · H276-as-CHC |
| `DEPTH-EDIT` | 1 | H130 → folds into the H156 row |
| `CORRECTION-EDIT` / correction record | 2 | H225 · H229 |
| `REJECT` | 3 | H198 · H253 · H276-as-programme |
| `PHONE` | 5 | H173 · H194 · H196 · E5 · E6 |
| `BACKLOG` | 1 | H172 |

Exact per-item counts are in the closing table. **Nothing here ships at low confidence.**

---

# ⚠ THE THREE THINGS TO READ FIRST

## (a) My Epilepsy ruling — **BUILD-RESOURCE, flagged regional-not-sited**

**I side with the late file, and the evidence that decided it is one the neither file used: ESCO's
own WordPress REST API.**

Finder 10 dispositioned Epilepsy South Central Ontario **PHONE** because the dated-currency leg was
third-party only — its own `/contact/` page carries a **© 2022** footer and the sweep found no
2025/26 dated own-site artifact it could pin down. That reasoning was sound on the evidence it had.
It is wrong on today's evidence.

`https://epilepsysco.org/wp-json/wp/v2/posts?per_page=8&_fields=date,modified,title` **200
LOADED-OK today** returns first-party publication *and* modification timestamps:

| published | modified | title |
|---|---|---|
| 2026-05-30 | **2026-06-01** | Epilepsy South Central Ontario Celebrates Ontario Government Support Through Ontario Trillium Foundation Grant |
| 2026-05-28 | 2026-05-28 | Learn About the Disability Tax Credit – Free Webinar on June 24 |
| 2026-05-28 | 2026-06-01 | Applications Now Open for the 2026 Epilepsy Ontario Scholarship |
| 2026-05-10 | 2026-05-29 | More Than a Tournament: A Community United in Memory of Tanner |
| 2026-05-01 | 2026-05-01 | Upcoming Young Adult Support Group – Special Guest Webinar Announcement |
| 2026-04-27 | 2026-04-27 | Registration is NOW OPEN for Sunny Days Camp! |

**That is a first-party dated artifact stream running to 2026-06-01 — eleven weeks old.** Test 6 is
satisfied on the organisation's own evidence, not on hnhbhealthline. The **© 2022 footer is a stale
template literal that understates the site**; the API proves the content behind it is maintained.
(I hit the identical pattern on CHHA Hamilton — © 2021 footer, home page modified 2026-08-13. **A
copyright-year footer is not a currency signal in either direction.** Worth adding to the runbook.)

I also checked the finder's forward-dated events. They have **rolled** since the 2026-08-19 sweep:
the sweep saw 19 Aug / 16 Sep / 14 Oct 2026; today the widget shows **16 Sep / 14 Oct / 11 Nov 2026**.
I am deliberately *not* leaning on this — a date-filtered widget drops past events by itself, so the
roll proves the filter works, not that a human touched it. The API timestamps are the real evidence.

**Why it is a Hamilton row and not a provincial one — and why my brief's rule (3) does not bite.**
The rule is right that a Hamilton-exchange number on a provincial charity is a lead, not evidence.
ESCO fails to match either cautionary case:

- **Hemophilia Ontario** — 905-522-2545 was *one departing staff member's desk*, and the body's own
  words are "headquartered in Toronto with outreach across all of Ontario." **Hamilton is nowhere in
  its catchment.**
- **Scleroderma Society of Ontario** — a genuine Hamilton head office, but its published
  `Area Served` is **"Ontario"**, undifferentiated, with no named Hamilton programme.
- **ESCO** — Hamilton is named *in the catchment*, twice on its own site and again in the third
  party's structured `Area Served` field; and the Hamilton line is **one of three parallel regional
  lines** (Halton 289-627-1855 · **Hamilton 289-639-8393** · Brantford 226-227-2193), i.e. a
  deliberate per-region routing structure, not a desk. Its **former corporate name was "Epilepsy
  Halton Peel Hamilton"** — Hamilton was in the legal name.

Catchment, quoted from `epilepsysco.org/about/areas-served/` **200 LOADED-OK today**:
> "Halton, Peel, **Hamilton**, Brantford, Haldimand/Norfolk, Kitchener/Waterloo, Guelph, Cambridge,
> and surrounding areas."

and from `hnhbhealthline.ca/displayService.aspx?id=60584` **200 LOADED-OK** (record body read, not
just the header), structured field verbatim:
> `Area Served: Halton Region ; Peel Region ; **Hamilton** ; Haldimand ; Norfolk ; Brant ; Waterloo ;
> Kitchener ; Wellington ; Dufferin`
> `Eligibility / Target Population: People with epilepsy and their families`
> `Fees: None`
> "This information was last completely updated on **September 15, 2025**."

**MUST be flagged regional-not-sited.** There is **no Hamilton street address**; the office is
250A Lakeshore Rd E, Mississauga L5G 1G9. Store *catchment*, never address, as the Hamilton match —
the same shape Antonio already carries for `loc_bethesda` (Niagara-HQ'd) and `loc_karis`
(Toronto-addressed).

**Disk check, timestamped:** `epilep` returns **0 rows in `data/programs.csv` and 0 in
`data/local_resources.csv` as of 2026-08-20** (it appears only in 3 `data/diagnoses.csv`
descriptions). So there is no provincial epilepsy row this would duplicate, and the critic's
"zero pool coverage" finding holds against shipped data too. The Red Book export's zero `epilep`
hits are consistent: Hamilton's own community index carries no epilepsy record, so **ESCO is the
only epilepsy body a Hamilton resident is routed to.**

## (b) Two Hamilton directory-layer domains have been taken over by casino-affiliate operators

This is the sharpest thing I found and it is wave-level, not Hamilton-level.

| domain | what the pool recorded | **what it serves today (2026-08-20)** | WHOIS creation |
|---|---|---|---|
| `informationhamilton.ca` | "403 to every fetch (Sucuri WAF), still search-indexed — treat as legacy" | **HTTP 200, 102 KB: "Best Interac Casinos Canada 2026 🍁 — Instant e-Transfer & Fast Withdrawals", `©2026 kwsiskins.ca`** | **re-registered 2025-06-18** (WHC Online Solutions, Cloudflare NS) |
| `incommunities.ca` | named as the operator of 211 Central South | **HTTP 200: "Best Payout Online Casinos Canada (2026) \| Fast Withdrawals"** | **re-registered 2024-07-10** (Webnames.ca) |

Information Hamilton "has connected Hamilton residents to community services since 1970" and wound
down in early 2019. Its domain lapsed and was picked up in June 2025. The deep legacy paths
(`/redbook`, `/redbook/record/HAM5500`) still return **403**, which is why the pool only ever saw a
403 — **the root is what changed.** Search engines still index the old paths under the old titles;
the search index today returns `www.incommunities.ca/about-us-incommunities/` titled
*"About Us > INCommunities — **Business Hub - Online Casino**"*.

**Why this matters more than a dead link:** a freshness checker that pings either host now gets a
**healthy 200**. This is the same failure shape as the United Way legacy site — a link that never
breaks and is quietly wrong — except the content behind it is adversarial and monetised, and a
caregiver who follows an old bookmark or a search result lands on gambling advertising.

**Disk check, timestamped:** `informationhamilton` and `incommunities` return **0 hits across all
of `data/*.csv` as of 2026-08-20**. Nothing is exposed. Record the takeover so the next refresh pass
does not read the 200 as health and so neither host is ever re-derived as a route.

**Cheap detector worth adding to the runbook:** all three of my dead/degraded hosts were caught by
**response size**, not status code — `hamiltonsledgehammers.ca` returns `200` with a **114-byte**
JS-redirect parking lander. A 200 under ~2 KB is a parked domain or a shell until proven otherwise.

## (c) H229 — the disk is clean, but the correction itself carries a residual error

**My brief's disk question, answered and timestamped 2026-08-20:**

- `data/*.csv` — **zero** occurrences of `uwhh`, `uwgh`, or `united way`. **No shipped row cites the
  old name and no legacy `uwhh.ca` URL is stored anywhere in Layer 1.** The worst failure shape does
  not exist on disk.
- `notes/provincial_funder_register.md` — **zero** occurrences of `united way` / `uwhh` / `uwgh`.
  The register does not carry United Way at all.

**But `notes/dossiers/halton.md` line 318 — the 2026-08-19 correction — is itself wrong**, in
exactly the way the brief warns. Both sides quoted:

> **carried (halton.md:318):** *"…UWHH MERGED into United Way Golden Horseshoe; the local presence
> survives **at uwhh.ca** under the UWGH umbrella, same office/phones/CEO…"*
>
> **actual:** `uwhh.ca` is the **legacy brand**, not a UWGH property. Loaded today it is
> `<title>United Way Halton &amp; Hamilton`, footer **"© 2024 United Way of Halton & Hamilton"**, and
> a grep for `merg|now part of|has become|golden horseshoe` finds **no merger notice**. It resolves
> to `144.217.248.190` (OVH); `uwgh.ca` resolves to `172.64.80.1` (Cloudflare) — **different
> infrastructure, not one site under an umbrella.**

Anyone acting on that line sends a family to the legacy site. Fix it to name **`uwgh.ca`**.

**The legacy site is worse than "frozen" — it is half-rebranded.** One body paragraph has been
swapped to successor copy — *"With your support, **United Way Golden Horseshoe** brings people and
resources together…"* — while the title, logo, and copyright remain legacy. A careful human skim
still reads the old name. And its post feed is empty back to the WordPress install stub
(`wp-json/wp/v2/posts` returns exactly one item: **"Hello world!", 2019-03-12**), so the legacy site
cannot be dated from its own content at all.

**New first-party evidence that hardens the merger.** The pool's finding rested on a third-party
CIOC former-name field (`hipinfo.ca/record/BTN1902` — which **timed out, HTTP 000, on two attempts
today**; recorded as not-loaded, not as a failure of the fact). The successor now states it itself.
`uwgh.ca` **200 LOADED-OK today**:

> **"A New Chapter, Built on Local Trust** — We've come together as United Way Golden Horseshoe to
> strengthen how we support people and families across the region. While our name is new, our
> commitment to local impact has not changed."

plus a live news item **"United Way Golden Horseshoe Announces Senior Volunteer Leadership Team for
2026–2027 Campaign"** — an **inaugural** campaign, which is what a newly merged entity runs — and a
Hamilton-specific event (*"Supercrawl and the United Way Golden Horseshoe are excited to announce our
first ever 50/50 fundraiser"*; Supercrawl is a Hamilton festival). Confirmed unchanged:
**101 – 4210 South Service Road, Burlington ON L7L 4X5 · 905-635-3138** · Charitable Registration
**10746 2988 RR0001**.

**And a live local directory is still propagating the stale name.** `redbook.hpl.ca/node/34576`
**200 LOADED-OK** — *"United Way Halton and Hamilton Office"*, website field `https://www.uwhh.ca/`,
**Last Full Update July 15, 2026** — three and a half months *after* the merger. Even a maintained
municipal directory has not caught it. Worth a `redbook@hpl.ca` "Suggest an Update".

Residual in a pool file: `notes/e0d_pool/e0d_adjudicated_pool.csv` line 104 (X103) still carries the
false verb in its claim text — *"United Way Halton & Hamilton **dissolved** into United Way Golden
Horseshoe"* — though the adjudication note beside it correctly says "amalgamated".

---

# 1. Sensory and deaf-serving

## H155. CNIB Deafblind Community Services — Intervenor Services (Hamilton)

**Verdict: BUILD-PROGRAM.** Free intervenor support for Deafblind adults, delivered from 565 Sanatorium Rd.

### Six tests
| test | result |
|---|---|
| entity | CNIB Deafblind Community Services (DBCS), a distinct CNIB-family body — corroborated on Red Book 26091, which is not the org's own site |
| URLs | `deafblindservices.ca/programs-and-services/intervenor-services/` **200 LOADED-OK** (footer "Copyright 2026 CNIB Deafblind Community Services") · `redbook.hpl.ca/node/26091` **200 LOADED-OK** |
| catchment | Red Book `Areas Served: Hamilton`; own site: > "available to Deafblind adults who are at least 18 years old and who live in **Ontario**, Saskatchewan and British Columbia" |
| in-population | > "Our intervenor services are available to **Deafblind adults who are at least 18 years old**" (own site) · Red Book: > "Open to all Deafblind people in Ontario who are age 18 or older." |
| contact | 905-688-0022 ext 5333 · info@deafblindservices.ca · 565 Sanatorium Rd, Hamilton ON L9C 7N4 · **Emergency Intervenor Services 1-855-862-6001** |
| currency | own-site footer "Copyright 2026"; Red Book Last Full Update **2025-08-26** |

### Field-ready facts
- **name**: CNIB Deafblind Community Services — Intervenor Services
- **who / ages**: Deafblind adults, **18+** (hard floor, on both sources)
- **cost**: **None** (Red Book `Fee: None`)
- **route**: Contact for an eligibility assessment → "Request Intervenor Services" on the own site, or phone.
- **⚠ two facts the pool did not have**: (1) a **separate emergency line, 1-855-862-6001**, published in the site header — this is the number that matters to a caregiver in a crisis; (2) a published service boundary — > "Clients in **Northern Ontario** can access services from the Canadian Hearing Services." Not a Hamilton constraint, but do not describe DBCS as covering all of Ontario without it.
- **interactions**: Antonio carries **zero** deafblind coverage (`deafblind` = 0 rows in `data/programs.csv` and `data/local_resources.csv` as of 2026-08-20). Shares 565 Sanatorium Rd with H156 and H157 — **three different corporate entities at one address**; do not merge them.

## H156. Vision Loss Rehabilitation Canada — Vision Loss Rehabilitation Services (Hamilton)

**Verdict: BUILD-PROGRAM.** Free certified-specialist vision rehab; ship with the corrected address and the by-appointment access mode.
**Moved from `SHIP`** — not in verdict, but in content: the address is **incomplete** on every source the pool used, and H130's five-year-old access-mode flag is now settled (see H130).

### Six tests
| test | result |
|---|---|
| entity | Vision Loss Rehabilitation Canada (VLRC), the CNIB-family health-services body — distinct from CNIB Foundation. Corroborated on Red Book 25976 |
| URLs | `visionlossrehab.ca/` **200 LOADED-OK** · `visionlossrehab.ca/en/locations` **200 LOADED-OK** · `visionlossrehab.ca/en/important-updates-person-appointments-and-services` **200 LOADED-OK** · `redbook.hpl.ca/node/25976` **200 LOADED-OK** · `visionlossrehab.ca/en/where-we-are/ontario/` **404** (a path that does not exist — the live one is `/en/locations`) |
| catchment | Red Book `Areas Served: Hamilton`; own locations page lists a **Hamilton** clinic with a street address |
| in-population | > "Open to all visually impaired individuals. Volunteers of any age are welcomed." (Red Book) |
| contact | **1-844-887-8572** · **565 Sanatorium Rd, Unit 207**, Hamilton ON L9C 7N4 · fax 905-527-9536 or 1-855-251-4156 |
| currency | own `/en/locations` and the "New Locations" updates page, which announces "Regina, SK – **As of January 2, 2026**" — first-party, maintained into 2026; Red Book Last Full Update **2025-08-28** |

### Field-ready facts
- **⚠ ADDRESS CORRECTION — the unit number.** Both sides quoted:
  - **pool / Red Book 25976:** `565 Sanatorium Rd, Hamilton, ON L9C 7N4`
  - **VLRC's own locations page, loaded today:** > "Hamilton — **565 Sanatorium Rd, Unit 207**, Hamilton ON, L9C 7N4"
  565 Sanatorium Rd is a large medical building shared with at least two other CNIB-family entities. **Ship Unit 207.**
- **hours, published**: > "Hours: **Services by Appointment**, Monday to Friday, 8:30 - 4:30"
- **cost**: None.
- **⚠ ages — do not over-claim.** The pool recorded ages as "all — explicitly includes 'Services for children and families'". The Red Book eligibility sentence that follows the hook is > "**Volunteers** of any age are welcomed" — that clause is about **volunteers, not clients**. Do not derive a client age band from it. VLRC does serve children, but take that from a services page, not from this field.
- **route**: 1-844-887-8572, or `/en/referrals` (accepts self-referral and health-professional referral). **Appointment required — not a walk-in office.**
- **worth noting for the wedge**: VLRC publishes `/en/disability-benefits-navigation` — a benefits-navigation service, directly adjacent to Antonio's own value proposition.

## H130. VLRC Hamilton office — relocation + BY APPOINTMENT ONLY

**Verdict: DEPTH-EDIT → folds into the H156 row.** Not a separate row; the flag is **resolved**, and its content ships inside H156.
**Moved from `NEEDS-VERIFICATION`** — the gap-filler flagged it precisely because the quote was dated **January 2021** and `visionlossrehab.ca` had never been re-checked against it. I re-checked it today. **The access mode is confirmed current, and it is not a Hamilton peculiarity.**

### What decided it
`visionlossrehab.ca/en/locations` **200 LOADED-OK today** publishes **every** VLRC clinic in Canada
with the same access mode. The Hamilton entry verbatim:

> **Hamilton** — 565 Sanatorium Rd, Unit 207 , Hamilton ON, L9C 7N4 · Telephone: 1-844-887-8572 ·
> Fax: 905-527-9536 or 1-855-251-4156 · **Hours: Services by Appointment, Monday to Friday, 8:30 - 4:30**

Every other Ontario clinic on the same page reads identically (Barrie, Halton/Peel, Kingston,
Kitchener, London, Newmarket, North York, Ottawa…), and Belleville reads "**By appointment only**
Monday to Friday 8:30 - 4:30". So:

- **By-appointment-only is CURRENT** — confirmed on a 2026-maintained first-party page, not inferred
  from a 2021 news item.
- **It is VLRC's national operating model**, not a Hamilton relocation artifact. The build should say
  "appointment required" as a plain service fact, **not** as "this office changed in 2021".
- The 2021 CNIB news quote ("relocating to 565 **Sanitorium** Road" [sic]) can be dropped entirely —
  it is superseded, and it misspells the street. Do not carry the misspelling.
- **The relocation itself is five years old and no longer newsworthy.** Carry the address, not the move.

## H157. CNIB Card

**Verdict: BUILD-PROGRAM.** Fits the existing `discount_access` enum; carries a hard clinical threshold and a two-number apply/renew split.

### Six tests
| test | result |
|---|---|
| entity | CNIB Foundation (issuer) with VLRC as the application channel — corroborated on Red Book 26036 |
| URLs | `cnib.ca/en/cnib-card?region=on_west` **200 LOADED-OK** · `redbook.hpl.ca/node/26036` **200 LOADED-OK** |
| catchment | national card; Red Book `Areas Served: Hamilton`, local issue point 565 Sanatorium Rd |
| in-population | > "You're eligible for a CNIB card if you are **legally blind**, meaning: Your visual acuity is **20/200 or less in both eyes after correction**, and/or [a visual field of 20 degrees or narrower]" |
| contact | apply **1-844-887-8572** (VLRC) · renew/replace **1-800-563-2642** (CNIB) |
| currency | cnib.ca page carries 2025/2026 date literals; Red Book Last Full Update **2025-08-28** |

### Field-ready facts
- **cost**: **$10 processing fee.**
- **⚠ payment methods, and there is no online option** — the two paths differ and the pool had neither:
  - **apply (new):** > "$10 processing fee, payable by **cheque, money order or credit card**"
  - **renew:** > "$10 processing fee, payable by **credit card, visa debit, cheque, or money order**"
  A family cannot simply pay online. Say so.
- **also required**: > "A colour passport-style photo taken within the last six months."
- **route, in order**: (1) **new card** → contact **VLRC at 1-844-887-8572** or the VLRC Contact Us form; (2) **renew / replace lost or damaged** → contact **CNIB at 1-800-563-2642**; (3) > "CNIB will connect with the client to arrange for the payment and photo to be received."
- **caveat a builder must not smooth over**: the apply number and the renew number are **different organisations**. Sending a renewal to VLRC or a new application to CNIB is the most likely user error on this row.

## H158. Canadian Hard of Hearing Association — Hamilton Branch

**Verdict: BUILD-RESOURCE.** Local peer/advocacy body for hard-of-hearing residents.
**Moved from `SHIP` in content** — the **name** is wrong in the register, and the missing disability hook is recoverable first-party.

### Six tests
| test | result |
|---|---|
| entity | **"The Canadian HARD of HEARING Association – Hamilton Branch"** — the org's own heading. The register's "Canadian Hard of Hearing Association - Hamilton" drops "Branch". Corroborated on Red Book 23051 |
| URLs | `chha-hamilton.ca/` **200 LOADED-OK** · `redbook.hpl.ca/node/23051` **200 LOADED-OK** |
| catchment | Red Book `Areas Served: Hamilton`; own site: advocacy "**at the municipal level** … into **our city**" |
| in-population | **hook recovered first-party** — > "a non-profit organization **led by hard of hearing and deafened individuals with varying degrees of hearing loss**" and > "is a **self-help support group made up of hard of hearing people**, who have come together to share their problems, needs, experiences and strategies for coping" |
| contact | **289-780-CHHA (2442)** — the org renders it in letters · info@chha-hamilton.ca |
| currency | **`chha-hamilton.ca/wp-json/wp/v2/pages` → home page `modified` 2026-08-13** (one week ago) |

### Field-ready facts
- **⚠ the eligibility field is a trap, and the answer is "both".** Red Book: > "Membership is open to all and **not limited to people with hearing loss**." That is a deliberately *open membership* rule (families, allies), **not** an absence of population. The population is in the org's own self-description, quoted above. Ship the row with the hook from the description and the open-membership rule as a *feature* — a hearing partner or parent can join.
- **cost**: Membership — > "Fees vary by membership type. See website for details." Not free.
- **⚠ the © 2021 footer is a red herring.** The site footer reads "© Copyright 2021" while the WordPress API reports the home page modified **2026-08-13**. Same pattern as Epilepsy SCO's © 2022. **Do not date this org from its footer.**
- **the Hamilton-specific function**: municipal-level advocacy — > "advocates the rights and needs of hard of hearing and deafened persons **at the municipal level** in an effort to break down social barriers." That is what makes it a local row rather than a pointer to CHHA national.

## H159. Mohawk College — Deaf Empowerment Program (DEP)

**Verdict: BUILD-PROGRAM.** Free ASL-medium college-preparation upgrading with a hard four-part gate.

### Six tests
| test | result |
|---|---|
| entity | Mohawk College (Fennell Campus) — corroborated on Red Book 41230 |
| URLs | `mohawkcollege.ca/community-partnerships-learning/upgrading/deaf-empowerment-program` **200 LOADED-OK** · `redbook.hpl.ca/node/41230` **200 LOADED-OK** |
| catchment | Red Book `Areas Served: Hamilton`; delivered at 135 Fennell Ave W |
| in-population | > "Applicants must be: **Deaf, deafened, or hard of hearing**; **Able to communicate using American Sign Language (ASL)**; **19 years of age or older**; A Canadian Citizen, Permanent Resident, or Protected Person in Canada (with notice of decision)" |
| contact | 905-575-2029 · dep@mohawkcollege.ca · 135 Fennell Ave W, Hamilton ON L9C 7V7 |
| currency | Red Book Last Full Update **2025-10-22**; own page live with forward-dated academic content |

### Field-ready facts
- **cost**: **None** (Red Book `Fee: None`). Languages of delivery: **ASL** and English.
- **ages**: **19+** — a hard floor, not a guideline.
- **⚠ the gate is four-part and ALL of it binds.** The ASL requirement in particular excludes a deaf young adult who does not sign — that is a real and common exclusion, and the row must not present this as "a programme for deaf students" without it. The citizenship/status clause is the second most likely disqualifier.
- **why it matters**: a genuine post-secondary transition route for a Deaf young adult, at zero cost. Pairs with the education/transition axis rather than the recreation one.

---

# 2. Condition-specific associations

## H161. Hamilton Brain Injury Association (HBIA)

**Verdict: BUILD-RESOURCE.** Acquired brain injury — a population none of the 35 carried Hamilton rows covers.

### Six tests
| test | result |
|---|---|
| entity | Hamilton Brain Injury Association — corroborated on Red Book 37046 and on the City's multi-year Enrichment Fund register |
| URLs | `hbia.ca/` **200 LOADED-OK** (footer © 2026) · `hbia.ca/programs/support-programs` **200 LOADED-OK** · `redbook.hpl.ca/node/37046` **200 LOADED-OK** |
| catchment | > "Open to all people **in Hamilton** who have an acquired brain injury, and their friends and families." (Red Book `Eligibility`) · `Areas Served: Hamilton` |
| in-population | same sentence — acquired brain injury, stated inside the eligibility field |
| contact | **B-20 King Street West, Stoney Creek ON L8G 1G8** · 289-442-4023 · info@hbia.ca |
| currency | Red Book Last Full Update **2025-11-05**; City Enrichment Fund multi-year grantee, report dated **2026-05-20** ("2025 $18,800 · 2026 recommended $18,800"); own site © 2026 |

### Field-ready facts
- **cost**: > "All programs are free to attend unless otherwise specified."
- **route**: > "A **formal intake will be conducted after a trial of our programs is completed**" — i.e. **you may try before intake**. That is unusual and is the single most useful sentence on this row for a hesitant family.
- **⚠ carries a CAREGIVER-FACING service** — the telephone Peer Support Program is > "available to people living with the effects of acquired brain injury, **unpaid caregivers and family members**." Directly on Antonio's value prop.
- **⚠ ADDRESS TRAP the builder must not smooth over**: **B-20 King Street West is in STONEY CREEK**, a former municipality amalgamated into Hamilton in 2001. In-area and correct — but a family searching "Hamilton" will not recognise it. Render the municipality explicitly.
- **ages**: adults; **no numeric band is published — leave it unset rather than guessing.**
- **dead URLs, checked**: `hamiltonbraininjury.org` **DNS-FAIL** — not a live domain, never cite it.
- **interactions**: the carried `prog_hamilton_rcf_subsidy` names acquired brain injury in its `diagnosis_gate_notes`; HBIA is the community-side counterpart to that residential row.

## H177. Down Syndrome Association of Hamilton (DSAH)

**Verdict: BUILD-RESOURCE.** Hamilton's condition-specific parent organisation.

### Six tests
| test | result |
|---|---|
| entity | Down Syndrome Association of Hamilton — corroborated on Red Book 32681 **and** hnhbhealthline 180758 (`last completely updated on April 8, 2026`) |
| URLs | `dsah.ca/` **200 LOADED-OK** · `redbook.hpl.ca/node/32681` **200 LOADED-OK** · `hnhbhealthline.ca/displayService.aspx?id=180758` **200 LOADED-OK** · `dsahamilton.ca` **DNS-FAIL** — never cite |
| catchment | Red Book `Areas Served: Hamilton` |
| in-population | the eligibility field is > "Open to all." — **no gate**; the population is in the description: > "support services to people and families **impacted by Down syndrome**" |
| contact | **289-200-3786 (call or text)** · contactus@dsah.ca · 420 Crerar Dr, Hamilton ON L9A 5K3 |
| currency | `dsah.ca/wp-json/wp/v2/pages` → pages modified to **2026-08-13**; a `40years` page modified 2026-06-29; Red Book **2026-02-17**; hnhbhealthline **2026-04-08** |

### Field-ready facts
- **cost**: Membership **$25 per year**; **free for adults with Down syndrome**.
- **route**: > "Register online, in person, or by mail."
- **caveat**: the "Open to all." eligibility is an *inclusive membership* rule, not a missing population — same shape as H158. Take the hook from the description.
- **contact detail worth carrying**: the number **accepts text**, which matters for a parent who cannot take a call.
- **interactions**: DSAH holds a seat on the **HWCDSB Special Education Advisory Committee** — already named in the carried `loc_hwcdsb_specialed` notes. Its two named programmes ship as separate rows (H176, H178).

## H178. DSAH — O.W.L.S. and Owlets

**Verdict: BUILD-PROGRAM.** Free literacy/speech programme for people with Down syndrome — **ship carrying the waitlist**.

### Six tests
| test | result |
|---|---|
| entity | programme of DSAH (H177) |
| URLs | `dsah.ca/owls/` **200 LOADED-OK** · `dsah.ca/` **200 LOADED-OK** |
| catchment | DSAH serves "the Hamilton and surrounding areas"; parent record `Areas Served: Hamilton` |
| in-population | > "O.W.L.S. is a literacy and SLP led speech program **for individuals with Down syndrome of all ages**." |
| contact | contactus@dsah.ca (no phone or address published on the programme page — use the DSAH number from H177) |
| currency | `dsah.ca/wp-json/wp/v2/pages` → **`owls-registration-form` modified 2026-07-30** — first-party, seven weeks old, and it is the *registration* page, which is the strongest possible currency signal for an intake-gated programme |

### Field-ready facts
- **two streams, both quoted**:
  - **Owlets — Ages 0-8**: > "early literacy and communication skill building… We explore concepts through signs, stories and songs." > "This is a **free program for our youngest members, their siblings and caregivers**." > "**Ages 0-8 are welcome.**"
  - **O.W.L.S. — Ages 8+**: > "a registered program for ages 8 and older. A unique speech and language led literacy program." > "Groups are **Thursday evenings**. ***Currently Waitlisted***"
- **⚠ SIBLINGS AND CAREGIVERS ARE EXPLICITLY INCLUDED in Owlets.** The pool did not have this. It is directly on Antonio's value prop and it changes the answer for a parent with two children.
- **cost**: > "Thanks to our generous donors, we provide this program free to our members." (membership: free for adults with Down syndrome, $25/yr families)
- **⚠ MUST SHIP THE WAITLIST.** The honest answer to a parent is "this exists, it is free, and there is a queue." The programme page's own words are "*Currently Waitlisted*" and the route is a **waitlist registration**, not a registration.
- **the $0 City funding is context, not closure.** CEF 2026: "O.W.L.S. · rating D · 2025 $0 · request $11,000 · **2026 recommended $0**" (report 2026-05-20). That explains the queue. It is **not** evidence the programme ended — the registration page was updated 2026-07-30, after the funding decision.

## H176. Club GAIN Dances (DSAH)

**Verdict: BUILD-PROGRAM.** A $6 supervised social night for adults with developmental disabilities from age 14.

### Six tests
| test | result |
|---|---|
| entity | programme of DSAH — corroborated on Red Book 35696 |
| URLs | `dsah.ca/club-gain/` **200 LOADED-OK** · `redbook.hpl.ca/node/35696` **200 LOADED-OK** |
| catchment | Red Book `Areas Served: Hamilton`; venue Delta United Church, 47 Ottawa St S |
| in-population | > "Open to all people **ages 14 and older with developmental disabilities**." |
| contact | 905-383-9784 · clubgain2013@gmail.com · 47 Ottawa St S, Hamilton ON L8K 2C9 |
| currency | Red Book Last Full Update **2026-02-17**; parent site maintained to 2026-08-13 |

### Field-ready facts
- **cost**: **$6 admission.** Ages **14+**. Route: contact for information.
- **note**: despite being a DSAH programme, eligibility is **developmental disabilities generally**, not Down syndrome specifically — a wider door than the host org implies. Do not narrow it.

## H242. Epilepsy South Central Ontario

**Verdict: BUILD-RESOURCE — flagged regional-not-sited.** See the full ruling in section (a) above.
**Moved from finder 10's `PHONE`** — the dated-currency leg was third-party only; ESCO's own WordPress API supplies a first-party stream to **2026-06-01**, so no call is needed.

### Six tests
| test | result |
|---|---|
| entity | Epilepsy South Central Ontario, **successor to "Epilepsy Halton Peel Hamilton"** (own-site rename post). Charitable # **80288 6218 RR0001**. Corroborated on hnhbhealthline 60584 and epilepsyontario.org's agency directory |
| URLs | `epilepsysco.org/` **200 LOADED-OK** · `/about/areas-served/` **200 LOADED-OK** · `/contact/` **200 LOADED-OK** · `/programs-services/` **200 LOADED-OK** · `/wp-json/wp/v2/posts` **200 LOADED-OK (JSON)** · `hnhbhealthline.ca/displayService.aspx?id=60584` **200 LOADED-OK** |
| catchment | > "Halton, Peel, **Hamilton**, Brantford, Haldimand/Norfolk, Kitchener/Waterloo, Guelph, Cambridge, and surrounding areas." (own site, twice) · third party `Area Served: … ; Hamilton ; …` |
| in-population | > "**People with epilepsy and their families**" (hnhbhealthline `Eligibility / Target Population`) |
| contact | **Hamilton line 289-639-8393** · main 905-450-1900 · toll-free 1-855-734-2111 · info@epilepsysco.org · CEO David Charchalis, ext 203 |
| currency | **first-party**: own posts published 2026-05-30, **modified 2026-06-01** · third-party: hnhbhealthline "last completely updated on **September 15, 2025**" |

### Field-ready facts
- **cost**: **None** (`Fees: None`).
- **ages**: cradle-to-grave — day camps for children through a seniors stream. Within Antonio's 0–65 band, the doors are the child/youth services, the Youth Empowerment Program, and adult counselling/peer groups.
- **programmes, from the third-party record's structured description**: educational workshops (epilepsy education and seizure first aid) · **Clinic to Community (C2C)** · **HOBSCOTCH** (8-week memory and attention training) · adult individual support, counselling and peer groups · child and youth support incl. **training for teachers and camp leaders** · Youth Empowerment Program · **day camps for children with epilepsy** (Sunny Days Camp) · seniors programme.
- **⚠ REGIONAL-NOT-SITED — the flag is mandatory.** No Hamilton street address. Office: **250A Lakeshore Rd E, Mississauga ON L5G 1G9**. Store **catchment**, not address. Route a Hamilton family to **289-639-8393**, never to the Mississauga address.
- **⚠ do not date this org from its footer** — `/contact/` reads "© 2022". The API says 2026-06-01.
- **interactions**: `epilep` = **0 rows in `data/programs.csv` and 0 in `data/local_resources.csv` as of 2026-08-20**. Nothing to duplicate; this opens the axis. Note "training for teachers" connects to the carried school-board rows (`loc_hwdsb_specialed`, `loc_hwcdsb_specialed`).

## H253. Adult acquired-communication support (aphasia / stroke peer) — the critic's thin spot

**Verdict: REJECT — resolved, not a row. The thin spot is CLOSED.**
**Moved from `NEEDS-VERIFICATION`** — the critic could not establish it either way inside its call budget and correctly declined to claim an absence. The targeted sweep it asked for has now been run (finder 10 sub-agent A, re-verified by me today) and it returned **three** Hamilton bodies, not zero.

The named next step was "one targeted sweep of March of Dimes After-Stroke / aphasia lines for the
Hamilton area." Result:

| body | ships as | why it closes the gap |
|---|---|---|
| **SAM Aphasia Program**, Good Shepherd Centres | E3/H254 → BUILD-PROGRAM | the HNHB regional aphasia network's **only Hamilton site** |
| **Hamilton Young Stroke Survivors**, March of Dimes | E2 → BUILD-PROGRAM | stroke peer support, Hamilton and area |
| **Hamilton-Wentworth Stroke Recovery Association** | E5 → PHONE | stroke peer support, Stoney Creek |

**Do not record this as an absence and do not re-derive it.** Note the S2 shape the critic predicted
held exactly: Antonio already carries `loc_modc_employment` (March of Dimes Canada Employment
Services, Hamilton), so the organisation was already in the inventory under a *different service
line* — and the aphasia/stroke lines were invisible because of it.

**One residual, named**: March of Dimes' **"Aphasia Peer Connect"** is listed under the MODC Hamilton
Office record (hnhbhealthline 180964, `last completely updated on July 6, 2026`) but has **no separate
healthline record**, so whether it is Hamilton-delivered or virtual/national is unresolved. If
Hamilton-delivered it is a *second* aphasia row alongside SAM. → phone ledger.

---

# 3. Adapted recreation and sport

## H171. Hamilton Challenger Sports Association

**Verdict: BUILD-PROGRAM.** Year-round adapted sport with published prices.

| test | result |
|---|---|
| entity | Hamilton Challenger Sports Association — corroborated on Red Book 31021 |
| URLs | `hamiltonchallengersports.ca/` **200 LOADED-OK** (footer "© 2026 … Hamilton Challengers Sports Association") · `redbook.hpl.ca/node/31021` **200 LOADED-OK** |
| catchment | Red Book `Areas Served: Hamilton`; 558 Upper Gage Ave |
| in-population | > "Open to **youth and adults with disabilities**." (Red Book) · own site: > "a program for players with **special needs**" |
| contact | hcba.connect@outlook.com · 558 Upper Gage Ave, Hamilton ON L8V 4J6 |
| currency | Red Book Last Full Update **2026-02-25**; own-site footer © 2026 with live "BASEBALL REGISTRATION" nav |

- **cost**: **Baseball $120; off-season programs $100.**
- **interactions**: pairs with the carried `prog_hamilton_rap` (Recreation Assistance Program — 50% off affiliated minor-sport league fees, max $100 on baseball). **Check whether Challenger is an "affiliated" league before promising the RAP discount** — RAP's cap language is league-affiliation-dependent and the register does not establish affiliation.
- **caveat**: **no phone published** — email only. Currency is medium: the own site's only date is a footer literal, so the dated leg is the Red Book (third party). Acceptable here because the Red Book record is <6 months old and the fees are specific, but do not describe the 2026 season as confirmed.

## H172. Hamilton and District Sledge Hockey Association ("Sledgehammers")

**Verdict: BACKLOG.** Real, but not evidenced to the bar today.
**Moved from `SHIP`** — **the organisation's website is gone.**

### What moved
`hamiltonsledgehammers.ca` returns **HTTP 200 — and a 114-byte body**:

```
<!DOCTYPE html><html><head><script>window.onload=function(){window.location.href="/lander"}</script></head></html>
```

That is a domain-parking lander, not a website. `/lander` returns 709 bytes of the same. `www.`,
`http://` and `/index.html` all return the identical 114 bytes. DNS resolves to
`76.223.67.189` / `13.248.213.45` (AWS parking range).

**But this is NOT the casino-squat pattern, and I will not over-call it.** WHOIS shows
`Creation Date: 2002-08-12` — the club's own long-held registration — and
**`Updated Date: 2026-08-18`, two days ago**, with expiry 2027-08-12. **The club renewed the domain
this week.** So the domain is owned and active; the *hosting* is down or mid-migration.

### Why it cannot ship today
- **Test 6 fails.** There is no first-party dated artifact of any kind — the site serves no content.
- The only dated evidence is Red Book 36711, **Last Full Update 2025-08-20 — exactly twelve months
  old today** — and a registry proves existence and catchment, never currency.
- **Test 5 is thin**: `admin@hamiltonsledgehammers.ca` only. No phone is published anywhere. Email at
  a domain whose web hosting is down may still route, but that is an assumption, not a contact.

**Exactly what is missing:** one first-party dated artifact showing the club is running a 2026–27
season. **Named re-check trigger:** the domain was renewed 2026-08-18, so the site is likely to
return — re-probe `hamiltonsledgehammers.ca` for a body over 2 KB. Sledge hockey seasons start in
autumn, so a September re-check is the natural window.

**Held facts, for when it returns** (Red Book 36711, all confirmed by me today): > "A Hamilton sledge
hockey league for people with or without physical or intellectual disabilities. Open to all,
regardless of age or skill level." · `Eligibility: **Teams are available for ages 6 and older.**` ·
`Fees: Membership — fees vary, contact for details` · `Areas Served: Hamilton` · Chedoke Twin Pad
Arena, 91 Chedmac Dr, Hamilton ON L9C 7R5. **Ages 6+ makes it a rare children's adapted-sport option
— worth the re-check.**

## H173. Hamilton Steel City Wheelers — square dances

**Verdict: PHONE.** One call settles it.
**Moved from `SHIP`** — the own site has no verifiable content and no date.

`scwheelers.wixsite.com/steel-city-wheelers` **200 LOADED-OK (312 KB)** — but the body is a Wix shell
whose entire substantive content is two lines: a "Contact" nav item and > "Square Dancers using
mobility aids, pushers to assist the dancers, all levels of square dancing, Join us!" There is **no
schedule, no fee, no date**. The footer reads "© 2023 by EVENT PRODUCTIONS" — a **Wix template
credit**, not the club's own date, so it cannot be used either way. No HTTP `Last-Modified` header is
served.

So test 6 fails on first-party evidence; the only dated leg is Red Book 32286 (**2026-02-03**, third
party). Everything else is fine: `Areas Served: Hamilton`, a precise and unusual eligibility rule
(> "Open to wheelchair users. **Individuals who use scooters are asked to transfer into a wheelchair
(provided) because of scooter turning radius.**"), a published fee (**$25 per year, both dancers and
volunteers**), a schedule (2nd and 4th Wednesday monthly), and a venue (Family Church of Heritage
Green, 360 Isaac Brock Dr, Stoney Creek).

**Call 905-973-9200** (or Barbjsmoke@hotmail.com). **Exact question:** *"Are the square dances still
running on the 2nd and 4th Wednesday, at 360 Isaac Brock Drive, and is the fee still $25 a year?"*
One answer converts this to BUILD-PROGRAM with everything else already captured.

## H174. TEAD Therapeutic Riding Centre

**Verdict: BUILD-PROGRAM.** Disability-specific, family-facing, and it carries its own fee subsidy.

| test | result |
|---|---|
| entity | TEAD Therapeutic Riding Centre (alias "Equestrian Association for the Disabled") — corroborated on Red Book 36236 and the City's Enrichment Fund register |
| URLs | `tead.on.ca/subsidies` **200 LOADED-OK** · `tead.on.ca/programs` **200 LOADED-OK** · `redbook.hpl.ca/node/36236` **200 LOADED-OK** · `tead.ca` **DNS-FAIL** — not the live domain, never cite |
| catchment | Red Book `Areas Served: Hamilton`; the farm at 8360 Leeming Rd, **Mount Hope**, is within the City of Hamilton |
| in-population | > "Open to all with **physical, cognitive, or emotional challenges**." (Red Book) · own programmes page: > "more than 120 riders **with a disability**" |
| contact | 905-679-8323 ext 226 · troton@tead.on.ca (programs, camp, subsidies) · clinical@tead.on.ca · 8360 Leeming Rd, Mount Hope ON L0R 1W0 |
| currency | Red Book **2026-03-11**; City Enrichment Fund 2026 award to the **subsidy line specifically** — "TEAD Therapeutic Riding Centre · **Subsidies** · rating B · 2025 $3,750 · 2026 recommended $3,750", report dated **2026-05-20** |

- **cost**: fee-based, **fees not published** — > "fees vary by program, contact for details". Do not invent one.
- **⚠ the subsidy is real but conditional — quote TEAD's own words, do not summarise them**:
  > "Occasionally, TEAD is able to offer subsidies to participants in need. **Our ability to do this
  > depends on any grants given to us, therefore subsidies are not always available.**"
- **subsidy route, in order**: submit the **TEAD Subsidy Request Form + TEAD Subsidy Policy** to
  **troton@tead.on.ca** > "**before registration begins**" — and > "TEAD does not keep subsidy
  submissions on file; **new forms must be submitted before each session** to be considered."
  That last clause is the one families get wrong.
- **interactions**: TEAD also delivers OT, SLP and psychotherapy alongside riding, and runs an
  integrated summer camp — so it touches the camp axis alongside the carried
  `prog_hamilton_camp_kidaca_support`.
- **strength of the currency leg**: the City funded *the subsidy line itself* in two consecutive
  years. That is unusually good evidence for a small charity.

## H175. Saltfleet Stoney Creek Soccer Club — Special Needs / All Abilities Program

**Verdict: BUILD-PROGRAM.** Free, year-round, low-barrier children's soccer in a former municipality.

| test | result |
|---|---|
| entity | Saltfleet Stoney Creek SC — corroborated on Red Book 39756 and the CEF grantee register |
| URLs | `saltfleetstoneycreeksc.ca/special-needs-program/` **200 LOADED-OK** · `redbook.hpl.ca/node/39756` **200 LOADED-OK** |
| catchment | Red Book `Areas Served: **Stoney Creek**` — a former municipality within the City of Hamilton |
| in-population | > "Open to **children ages 3-14 years with cognitive and physical disabilities**." (Red Book) |
| contact | info@saltfleetstoneycreeksc.ca (no phone published) |
| currency | **first-party and forward-dated**: the own page publishes > "**2026 OUTDOOR PROGRAM … Starting June 2026 - August 2026**" and "2025/2026 INDOOR PROGRAM … Starting October 2025 - April 2026"; Red Book **2026-02-23**; CEF 2026 "$5,794 · 2026 recommended $5,794", report 2026-05-20 |

- **cost**: **free** — own site, verbatim: > "this program continues to be **NO COST** to the player."
- **route**: > "Creating an online profile through the website is required in order to register."
- **⚠ AGE CONFLICT the builder must resolve, both sides quoted**:
  - **Red Book 39756 (2026-02-23):** > "Open to children **ages 3-14 years**"
  - **the club's own page (loaded today):** > "to allow **youth and young adults** with cognitive and physical disabilities … to participate in the game of soccer" — **and it publishes no numeric band at all.**
  Carry **3–14 with the source named**, and note that the club's own description reaches older. Do not silently widen the band to "youth and young adults" — a parent of a 17-year-old should be told to ask.
- **founded** 2006 by Frank Ragona (own site) — useful for a going-concern signal.
- **two seasons, not one**: indoor Oct–Apr, outdoor Jun–Aug. Year-round is accurate.

## H179. MacWheelers Exercise Program — McMaster PACE

**Verdict: BUILD-PROGRAM.** SCI-specific supervised exercise with a physician-referral route.
**Moved from `SHIP` in content** — the register marked `pace.mcmaster.ca/programs/macwheelers` **NOT-SEPARATELY-LOAD-CHECKED**. I loaded it, and it carries four facts the row would otherwise ship without.

| test | result |
|---|---|
| entity | Physical Activity Centre of Excellence (PACE), McMaster University — corroborated on Red Book 10861 |
| URLs | **`pace.mcmaster.ca/programs/macwheelers` 200 LOADED-OK (first load of this URL on the wave)** · `redbook.hpl.ca/node/10861` **200 LOADED-OK** |
| catchment | Red Book `Areas Served: Hamilton`; 1280 Main St W |
| in-population | own site, verbatim: > "**Adults (18+) with a diagnosis of a spinal cord injury**" + > "Medical clearance to exercise (completed physician referral form)" |
| contact | 905-525-9140 x 27223 · pacesm@mcmaster.ca · 1280 Main St W, Hamilton ON L8S 4L8 |
| currency | the live PACE programme page with a current downloadable referral form and fee schedule; Red Book **2025-10-07** |

### Four facts the own-site load added
1. **A firmer age floor.** Red Book says "adults"; PACE says **18+**. Ship 18+.
2. **⚠ AN EXPLICIT EXCLUSION**: > "Please note the program **currently serves only participants who have sustained a spinal cord injury**." Not general adapted exercise. A wheelchair user without an SCI is not eligible.
3. **⚠ CANCELLATION PENALTIES — a real financial risk the pool had none of**: > "**Cancellations within 48 hours are subject to a $30 charge. No-shows and same day cancellations will be charged 100% of the appointment cost.**" For a care receiver whose health fluctuates, this is decisive information.
4. **A reimbursement policy**: > "Our standard reimbursement policy is to credit membership and parking fees when a participant has been absent from PACE for a **minimum of one month**… if a participant chooses to leave the program, a refund is issued for any unused services of one month or more."

- **cost**: "Fees for initial assessment, as well as monthly fees for membership" — plus **parking fees**, which PACE's own reimbursement policy reveals are a standing cost. Amounts on the programme page's fee table; not transcribed here.
- **route, in order**: physician completes the referral form (downloadable) → **fax to 905-525-7629** (confirmed still the published number) → intake assessment by a **Registered Physiotherapist** at the Centre → individualised programme with **one-on-one assistance from trained student volunteers**.

## H180. Royal Hamilton Yacht Club — Able Sail

**Verdict: BUILD-PROGRAM.** Fully settled; the caregiver-sails-free provision and the $0 trial sail are the two facts that decide whether a family tries this.

| test | result |
|---|---|
| entity | RHYC Able Sail, running since 2001 — eligibility prose independently corroborated on **Parasport Ontario**, which is not RHYC |
| URLs | `rhyc.ca/able-sail` **200 LOADED-OK** (Vue SPA; footer "© 2026 Royal Hamilton Yacht Club"; programme content is URL-encoded inside `column_prop` attributes and must be decoded from raw HTML) · `parasportontario.ca/clubs/the-royal-hamilton-yacht-club` **LOADED-OK**. ⚠ `r.jina.ai/https://www.rhyc.ca/able-sail` returns a **Cloudflare challenge (403)** — a fake-200 route; do not use it |
| catchment | Hamilton Harbour, 555 Bay Street North; Parasport Ontario frames it as the Hamilton area |
| in-population | > "for individuals **aged 8 and up with physical or developmental disabilities**" (RHYC) · > "a sailing program for individuals with a **physical or developmental disability, age 8 and up**" (Parasport Ontario — independent) |
| contact | **ablesail@rhyc.ca** (programme-specific) · 555 Bay Street North, Hamilton ON L8L 1H1 · 905-528-8464 · sail@rhyc.ca |
| currency | "**2026 Registration is Open**"; 2026 season dates published; "our **new-for-2026** Freedom Independence 20"; "The **2026** John Farrell Memorial Regatta will be held on July 4th and July 5th"; CEF 2026 award "RHYC Able Sail · rating A · 2025 $5,753 · **2026 recommended $5,753**", report 2026-05-20 |

- **2026 fees, quoted**: Full Season (June 30 – August 22) **$257** · Half Season **$153** (Session 1 June 30–July 25; Session 2 July 28–August 22, except Civic Holiday Monday) · Single Sail **$40** · **FREE TRIAL SAIL $0** — > "First time participants are welcome to try a free trial sail with no cost or obligation… **including sailors who have not participated in at least 2 years!**"
- **⚠ THE CAREGIVER PROVISION, quoted**: > "Our family-focused approach also allows **parents and caregivers to learn alongside participants at no extra cost**."
- **⚠ THE PUBLISHED LIMIT, quoted — must ship**: > "We do not currently offer **electric or sip-and-puff control systems**, but we are committed to helping connect individuals with programs across Ontario that do." This is the fact that saves a family with a high-support-need sailor a wasted trip.
- **⚠ refund rule**: > "sessions are weather-dependent and may be cancelled. **Cancelled or missed sessions cannot be refunded**."
- **schedule**: Evenings (racing/introductory/select) Mon & Wed 1:00 PM–8:30 PM; Daytime (lessons/recreation) Tue, Thu, Fri 9:00 AM–4:00 PM.
- **access**: wheelchair-accessible facility with "specialized transfer lifts developed and designed through our program". Fleet: Hansa Access 2.3 and 303, Martin 16s, Freedom Independence 20. Delivered through the Greater Hamilton Community Sailing School to Sail Canada standards.
- **ages**: **8 and up, no upper limit stated.**
- **note on the season**: today is 2026-08-20 and the 2026 season closes **August 22**. Phrase the row true in both windows — the fees and structure are the 2026 published set and the season is ending; the next registration window is spring 2027. **Refresh trigger: RHYC publishes new season dates and fees in spring.**

## H181. S.W.A.M. Hamilton — 1-on-1 swimming lessons for children with disabilities

**Verdict: BUILD-PROGRAM — with a mandatory URL correction.**
**Moved from `SHIP` in content** — **the chapter subdomain the pool's evidence rested on does not resolve today.**

### What moved
`hamilton.on.swamcanada.ca` — the pool loaded this **200 OK on 2026-08-19**. Today:

```
$ dig hamilton.on.swamcanada.ca A
;; ->>HEADER<<- status: NOERROR ... ANSWER: 0
$ curl https://hamilton.on.swamcanada.ca/   →  HTTP 000 (no connection)
```

`NOERROR` with **ANSWER: 0** — the name exists in the zone but has **no A record**. For contrast the
apex `swamcanada.ca` returns 4 A records and loads fine. **Do not store the chapter subdomain.**

**The content survives intact on the national site.** `swamcanada.ca/swam-hamilton` **200 LOADED-OK
(232 KB)** carries everything the pool attributed to the chapter page, including both disclaimers,
the venue, the route and the contact. Ship that URL.

| test | result |
|---|---|
| entity | S.W.A.M. Canada, Hamilton chapter — > "We're the S.W.A.M. chapter based at **McMaster University** in Hamilton, Ontario" |
| URLs | **`swamcanada.ca/swam-hamilton` 200 LOADED-OK — USE THIS** · `swamcanada.ca/our-lessons` **200 LOADED-OK** · ⚠ `hamilton.on.swamcanada.ca` **DNS: no A record, HTTP 000 — DO NOT STORE** · `swamcanada.ca/faq` **404** |
| catchment | > "Our lessons take place at the **Boys and Girls Club Hamilton-Halton Pool, located at 45 Ellis Avenue, Hamilton, ON**." |
| in-population | > "offering affordable and inclusive **1-on-1 swimming lessons for children with disabilities**" · national policy page: > "open to children and youth (**typically ages 3-18**) with a wide range of disabilities … ADD & ADHD; Autism spectrum disorder (ASD); Cerebral palsy; Developmental or intellectual disabilities; Down syndrome; Medical conditions that make traditional lessons inaccessible; Physical disabilities; Sensory differences" |
| contact | **hamilton@swamcanada.ca** · Instagram @swamhamilton · Facebook "SWAM Hamilton" |
| currency | the national Hamilton page is live and maintained; see the caveat below |

- **cost**: **NOT PUBLISHED ANYWHERE.** The national page says only "Programs are offered at a low cost (**price is chapter dependant**)"; the fee is disclosed inside the registration form. **Do not invent one** — carry cost as "low, not published; chapter-dependent; set at registration."
- **⚠ DO NOT CARRY the national numbers** (1-888-530-5618 ext. 123, canada@swamcanada.org) — they were surfaced by a search engine and are **not on any page loaded**.
- **format**: > "Lessons are one-on-one, for **30 minutes, once a week with the same instructor** for the duration of the session. There is no specific curriculum so instructors will work with the swimmers on their specific needs and goals."
- **⚠ capacity, quoted**: > "Registration is done on a **first come, first serve** basis. Please note that the demand for the program often exceeds our capacity, **so a spot is not guaranteed**."
- **⚠ TWO DISCLAIMERS, both quoted, both must ship**:
  1. > "S.W.A.M. Hamilton is **not a Boys and Girls Club program** and does not have a presence at the Hamilton-Halton pool except during lessons." — **so do not phone the Boys and Girls Club.**
  2. > "We reserve the right to remove a participant from the program if they are repeatedly displaying behaviour that is a danger to themselves or others at the pool."
- **⚠ SEASON CAVEAT the pool did not flag.** The only registration link published today is the
  "**S.W.A.M. Hamilton Winter 2026 Registration Link**" — a season that ended in spring — and the
  instructor link reads "(Coming Soon)". Volunteer-run by McMaster students, so **capacity follows the
  academic year**. Tell a family the current link may be stale and to email hamilton@swamcanada.ca.
  **Refresh trigger: a new season link should appear in September.**
- **note**: 45 Ellis Avenue is the same BGC site the disposed Dental Health Bus used to serve, and is also an EarlyON site.

## H184. Tetra Society of North America — Hamilton/Halton Chapter

**Verdict: BUILD-PROGRAM.** Free custom-built assistive devices, self-referral, **no medical documentation required**.
**Moved from `SHIP` in content** — the register's catchment worry is **resolved in Tetra's favour**, and the chapter's own page is a decade-stale archive.

### The catchment question, settled
The register recorded `Area field 'Halton'` against a chapter named "Hamilton/Halton" and flagged it.
Red Book 40171, loaded today, actually reads:

> `Areas Served: **Halton | Hamilton | Niagara**`

**Three areas, Hamilton explicitly among them.** The register's transcription dropped two. Test 3 passes.

| test | result |
|---|---|
| entity | Tetra Society of North America, Hamilton-Halton Chapter — corroborated on Red Book 40171 |
| URLs | `tetrasociety.org/eastern-region/` **200 LOADED-OK** · `redbook.hpl.ca/node/40171` **200 LOADED-OK** · `tetrasociety.org/wp-json/wp/v2/posts` **200 LOADED-OK (JSON)** |
| catchment | `Areas Served: Halton \| Hamilton \| Niagara` |
| in-population | > "**All ages are eligible for assistance. Clients are assessed individually based on need. Tetra does not require clients to provide written medical information.**" |
| contact | national intake **1-877-688-8762** · chapter 289-208-2315 · sbaliko@tetrasociety.org |
| currency | **national, first-party**: `tetrasociety.org` posts published **2026-07-30** ("Summer Gizmo Is Here!"), 2025-12-17, 2025-11-06. **Red Book Last Full Update 2026-07-13** — the freshest Red Book record in my whole batch |

- **cost**: > "Services are **free for people with a disability**; donations are appreciated."
- **route**: > "**Self-referral** or referral by family members or health professionals. Request for Assistance form is available on the website or by calling **1-877-688-8762**."
- **⚠ THE HEADLINE FACT**: **no written medical information is required and self-referral is accepted.** That is a door open to a family still waiting on a diagnosis — genuinely rare in this landscape, and it is what makes this one of the strongest finds in the batch.
- **⚠ caveat a builder must not smooth over — route through the NATIONAL line.** The chapter's own page on `tetrasociety.org/eastern-region/` is an **archive**: every Hamilton-Halton item on it dates from **2013, 2014 and 2015** (a 2015 City of Burlington accessibility award to volunteer Gus Baliko; a 2014 Halton showcase; a 2013 recognition). The chapter email `sbaliko@` belongs to that same volunteer. So: the **organisation** is current (posts to 2026-07-30) and the **Red Book record** is 5 weeks old, but the **chapter's own web evidence stops in 2015**. Publish the national intake **1-877-688-8762** as the route and treat the chapter phone/email as secondary and unverified.
- **ages**: **all ages.**

## H185. Cancer Assistance Program — Home Health Equipment Loans

**Verdict: BUILD-PROGRAM — with the cancer gate stated hard.** A free local equipment cupboard.

### The population ruling
The eligibility is > "Open to all individuals **living with cancer**." That is a **condition gate,
not a disability gate**, and it must not be softened. A Hamilton family whose care receiver has
cerebral palsy **cannot use this**.

I ship it anyway, and here is the reasoning, stated so it can be overruled: the project's
disability-relevance rule admits programmes that are disability-*relevant*, and this one supplies
**mobility equipment** — wheelchairs, walkers, rollators, commodes, bath rails — to people whose
cancer has produced a mobility impairment. That is a care receiver with a disability. It is the same
treatment the batch gives the other condition-gated bodies (Down syndrome, acquired brain injury,
epilepsy, FASD, spinal cord injury). **The row must never be surfaced as a general equipment-loan
option** — only against a cancer diagnosis.

| test | result |
|---|---|
| entity | Cancer Assistance Program (CAP) — corroborated on Red Book 33636 |
| URLs | `cancerassist.ca/services/equipment/` **200 LOADED-OK** · `redbook.hpl.ca/node/33636` **200 LOADED-OK** |
| catchment | Red Book `Areas Served: Hamilton`; own site: > "delivery to any address within the **Greater Hamilton area**" |
| in-population | > "Open to all individuals living with cancer." (**condition gate — see above**) |
| contact | 905-383-9797 ext 108 · equipment@cancerassist.ca · 555 Concession St, Hamilton ON L8V 1A8 |
| currency | `cancerassist.ca/wp-json/wp/v2/pages` → pages modified to **2026-08-19 (yesterday)**; Red Book Last Full Update **2026-06-22** |

### Field-ready facts — the own-site load materially upgraded this row
- **cost and terms, quoted**: > "CAP carries a variety of home health equipment that are available **FREE of charge, for as long as you need it. There is no limit to the number of items you may borrow at any given time and exchanges can be made as many times as needed.**"
- **delivery**: > "Equipment loans can be **picked up by appointment or arrangements can be made for delivery** to any address within the Greater Hamilton area." The pool had "free loans" and nothing else; **free delivery** is the fact that makes this usable for a household without a vehicle.
- **items**: walkers, wheelchairs, commodes, rollators, crutches, bath rails — "including, but not limited to".
- **extra**: CAP publishes an instructional video series (walker height adjustment, walking with a rollator, rollator brakes) made "in collaboration with **local community occupational therapists**".
- **interactions**: this is **mobility equipment while ADP paperwork is pending** — the gap-filling use. Pairs against the carried `prog_hamilton_special_supports` (City-funded health-related equipment for low-income residents), which has **no cancer gate** and is the route for everyone this row excludes. **Carry that pairing explicitly** so the model has somewhere to send the non-cancer case.

---

# 4. Community transport (the former municipalities)

Three of these are separate former-municipality agencies running near-identical volunteer-driving
programmes. **They must not blur** — each has its own catchment, fee and exclusions, and the
exclusions differ in ways that decide eligibility.

| | H192 Ancaster | H193 Dundas | H195 Glanbrook |
|---|---|---|---|
| catchment | `Ancaster \| Hamilton` | `Dundas` | `Hamilton` (elig. names "the Glanbrook area") |
| mobility rule | "cognitively sound and independently mobile. **Walkers and canes** permitted" | "independently mobile and cognitively sound. **No wheelchairs**, but collapsible walkers or canes" | "independently mobile and cognitively alert. **Walkers** permitted" |
| notice | 4 business days *(Red Book only)* | minimum **one week** | **2–3 weeks** *(own site — see correction)* |
| fee | nominal, monthly invoice | "Fees vary, please inquire" | **$20.00 home-to-home** *(own site — see correction)* |
| dated first-party | pages to **2026-08-12** | `assisted-transportation` page **2026-05-12** | pages to **2026-08-19** |

**None of the three accommodates a wheelchair user who cannot transfer.** Say so plainly — the
carried `prog_hamilton_ats_darts` (DARTS) is the route for that case.

## H192. Ancaster Community Services — Assisted Volunteer Driving

**Verdict: BUILD-PROGRAM.** Explicitly the bridge while a DARTS application is in progress.

| test | result |
|---|---|
| entity | Ancaster Community Services — corroborated on Red Book 2356 |
| URLs | **`ancastercommunityservices.ca/programs-services/assisted-volunteer-driving/` 200 LOADED-OK (first load of this URL on the wave)** · `redbook.hpl.ca/node/2356` **200 LOADED-OK** |
| catchment | `Areas Served: **Ancaster \| Hamilton**` (both) |
| in-population | > "Ancaster residents who are 65 years or older **or have a disability** and are in the process of arranging more permanent transportation such as **DARTS** or have limited or no other means of transportation." |
| contact | **Program Manager Kristin Shuttleworth, 905-648-6675** · ancastercommunityservices@gmail.com · 300 Wilson St E, Ancaster ON L9G 2B9 |
| currency | `ancastercommunityservices.ca/wp-json/wp/v2/pages` → pages modified to **2026-08-12**; Red Book **2026-06-17** |

- **cost**: > "There is a **nominal fee** associated with the service in order to help offset the cost of gas, and mileage on the volunteers car." Clients invoiced monthly. No figure published.
- **route**: register with the Program Manager first — > "Please call **Kristin Shuttleworth at 905-648-6675** or email … to register for this program." A **named person** is a better contact than a switchboard; carry the name.
- **⚠ THE HEADLINE FACT**: the eligibility explicitly names the **DARTS bridge** — this is transport *while your DARTS application is in progress*. A caregiver would never find that, and it directly complements the carried `prog_hamilton_ats_darts`, whose own decision window is "up to 14 calendar days".
- **⚠ provenance caveat**: the DARTS-bridge clause and the 4-business-days notice are **only in the Red Book record** (2026-06-17). The org's own page states neither. Attribute them to the Red Book, not to the agency.
- **exclusions**: passengers must be **cognitively sound and independently mobile**; walkers and canes permitted.

## H193. Dundas Community Services — Assisted Transportation Services

**Verdict: BUILD-PROGRAM.** Door-to-door volunteer transport in a former municipality, with a published no-wheelchair exclusion.

| test | result |
|---|---|
| entity | Dundas Community Services — corroborated on Red Book 2161 |
| URLs | **`dundascommunityservices.on.ca/assisted-transportation/` — confirmed live, page `modified` 2026-05-12 via the WP API** · `redbook.hpl.ca/node/2161` **200 LOADED-OK** |
| catchment | `Areas Served: **Dundas**` |
| in-population | > "Open to seniors and **people with disabilities** or limited means of transportation **who live in Dundas**." |
| contact | 905-627-5461 · dcs@dundascommunityservices.com · 2 King St W, Hamilton ON L9H 6Z1 |
| currency | `dundascommunityservices.on.ca/wp-json/wp/v2/pages` → **`assisted-transportation` modified 2026-05-12**; site pages to 2026-08-07; Red Book **2026-01-12** |

- **⚠ DOMAIN NOTE — two domains, both real, resolved.** The register listed `dundascommunityservices.on.ca` as the URL and `dcs@dundascommunityservices.com` as the email. **Both are correct**: `.on.ca` is the live website (WP API responds, pages current), `.com` is the mail domain. Do not "fix" either.
- **cost**: > "Fees vary, please inquire with office." No figure published.
- **route**: pre-booking required, **minimum one week notice**.
- **⚠ THE EXCLUSION, quoted**: > "Users must be independently mobile and cognitively sound. **No wheelchairs**, but collapsible walkers or canes can be accommodated." This is a harder exclusion than either sibling and it is the fact that decides eligibility for most of our population. It must be on the row's face.

## H194. Dundas Community Services — Caregiver Support Group

**Verdict: PHONE.** Real, but it fails two tests and one call fixes both.
**Moved from `SHIP`.**

### Why it moved
1. **Test 6 fails.** The programme's own page `dundascommunityservices.on.ca/caregiver-support-group/`
   **200 LOADED-OK**, but the WordPress API reports it **`modified 2023-11-13`** — **nearly three
   years stale**, while the same site's `assisted-transportation` page was updated 2026-05-12 and
   `home` 2026-08-07. **The agency is actively maintaining its site and has not touched this page
   since 2023.** That is a meaningful signal, not an accident of neglect across the board.
2. **The page publishes no schedule.** Loaded today it contains a description paragraph and the
   agency's main phone — **no day, no time, no venue**. The pool's "meets at Amica Dundas / 50 Hatt
   St" comes from Red Book 12906 alone.
3. **Test 4 has no disability hook.** Eligibility is > "**Open to all caregivers.**" — the register
   itself marked this `NO-ELIGIBILITY-PROSE (disability-specific)`. That is defensible for a
   caregiver-facing row (Antonio's user *is* the caregiver), but combined with (1) and (2) it is not
   enough to ship.

**What the page does say**, verbatim: > "Our Dundas Caregiver Support Group offers caregivers an
informal setting to share their experiences with one another in a confidential and facilitated
manner. Members often share their concerns, successes, sadness and their hope while finding support
within the group."

**Call 905-627-5461.** **Exact question:** *"Is the Caregiver Support Group still running — what day
and time does it meet, and where?"* That single answer supplies the schedule, confirms operation, and
converts this to BUILD-PROGRAM. Cost is already established as **free**.

## H195. Glanbrook Community Services — Volunteer-Assisted Transportation

**Verdict: BUILD-PROGRAM — with TWO corrections.** Rural Glanbrook/Binbrook transport including errands and social outings, not just medical.
**Moved from `SHIP` in content** — the register's fee and notice period are both wrong against the agency's own page.

| test | result |
|---|---|
| entity | Glanbrook Community Services — corroborated on Red Book 2276 |
| URLs | **`glanbrookcommunityservices.ca/services/assisted-transportation/` 200 LOADED-OK (first load of this URL on the wave)** · `redbook.hpl.ca/node/2276` **200 LOADED-OK** |
| catchment | Red Book `Areas Served: Hamilton`; eligibility names "**the Glanbrook area**" |
| in-population | > "Open to seniors and **people with disabilities** in the Glanbrook area. Passengers must be independently mobile and cognitively alert. Walkers are permitted." |
| contact | **905-692-3464** · carole@glanbrookcommunityservices.ca · 4280 Binbrook Rd, Binbrook ON L0R 1C0 · **office hours Mon-Thurs 8:30-3:00, Fri 8:30-12:30** |
| currency | `glanbrookcommunityservices.ca/wp-json/wp/v2/pages` → pages modified to **2026-08-19 (yesterday)**; Red Book **2026-02-12** |

### ⚠ CORRECTION 1 — the fee is a published flat rate, not zone pricing
- **register / Red Book 2276 (2026-02-12):** > "**Standard prices have been set for local geographic areas in Glanbrook.**" (implies zone-based pricing, no figure)
- **the agency's own page, loaded today:** > "**Each ride is $20.00 from Home to Home.**"

A single flat rate, not geographic zones. **Ship $20 home-to-home.** Payment: > "Clients will be sent
an **invoice at the end of the month**. Invoices can be paid via phone (905.692.3464) with a Credit
Card; via e-transfer to `accounting@glanbrookccommunityservices.ca`; or by cheque, made out to
Glanbrook Community Services, 4280 Binbrook Rd., Binbrook, ON, L0R 1C0."
*(Note: the e-transfer address on their page contains a typo — "glanbrook**cc**ommunityservices.ca",
with a doubled c. Reproduced as published. **Flag it rather than silently correcting it** — a
corrected address may not receive funds, and the typo'd one may.)*

### ⚠ CORRECTION 2 — the notice period is longer than the register says
- **register / Red Book:** > "please book at least **10 business days** in advance"
- **the agency's own page:** > "our team needs at least **2-3 weeks notice** for all transportation requests"

10 business days is two weeks; the agency asks for **up to three**. Ship the agency's number — a
family told "10 days" and refused at 12 has been misinformed.

### Other field-ready facts
- **⚠ it is NOT medical-only** — > "Whether it's a **medical appointment, a social outing, or a routine trip to the grocery store**". That breadth is the distinguishing feature against DARTS and the Red Cross.
- **the driver waits**: > "Our volunteer drivers **may wait for participants during appointments** depending on the estimated appointment time, or will temporarily leave and return for the end of the errand."
- **interactions**: pairs with **Trans-Cab**, which serves the same rural area from the transit side.

## H196. Canadian Red Cross, Hamilton Branch — Transportation Services

**Verdict: PHONE.** The distinguishing fact is worth having; the evidence is not there today.
**Moved from `SHIP`.**

### Why it moved
**`redcross.ca` bot-blocks the entire site.** Loaded today:

| URL | status |
|---|---|
| `redcross.ca/in-your-community/ontario/find-a-branch/hamilton-branch/hamilton-branch-transportation` | **403** |
| `redcross.ca/in-your-community/ontario/find-a-branch/hamilton-branch` | **403** |
| `redcross.ca/` (the homepage) | **403** |

Even the root 403s, so this is a site-wide block, not a dead page. **Recorded as a block, not as an
absence** — I did not work around it, per the rule. The consequence is concrete: **there is no
first-party leg available at all**, and the only dated evidence is Red Book 2271, **Last Full Update
2025-08-26 — just under twelve months old**, third party. Test 6 fails.

Test 4 is also weak: > "**Service aimed toward** seniors and people with disabilities" is an aim, not
an eligibility rule, and no age band is stated.

**Call 289-443-9474.** **Exact question:** *"Is the Hamilton branch transportation service still
operating, what does it cost, and does a caregiver still travel free with the client?"*

**The fact worth confirming** — and the reason this deserves a call rather than a backlog — is the
Red Book's note that > "**A caregiver may travel with the client at no extra cost.**" That is the
distinguishing rule against DARTS and VON and it is directly on Antonio's value prop. Held facts:
1343 Sandhill Dr #100, Ancaster ON L9G 4V5; register before booking; **3 days notice**; "fees vary,
contact for details".

---

# 5. Indigenous-delivered services

**A shared population ruling.** These bodies gate on **Indigenous ancestry**, not on disability.
That is not by itself disqualifying — Antonio's population is *care receivers with a disability*, and
an ancestry gate simply narrows who can walk through the door. The test that matters is whether the
**service** has a disability hook. On that test the four items split, and I have ruled them
differently rather than treating "Indigenous health service" as one category.

## H197. Hamilton Regional Indian Centre — FASD and Nutrition Program

**Verdict: BUILD-PROGRAM.** The only FASD-specific service in the entire Red Book index.

| test | result |
|---|---|
| entity | Hamilton Regional Indian Centre (HRIC) — corroborated on Red Book 13226 |
| URLs | `hric.ca/` **200 LOADED-OK** · `redbook.hpl.ca/node/13226` **200 LOADED-OK** |
| catchment | `Areas Served: Hamilton` |
| in-population | > "**Indigenous pregnant women and their young children and families.**" — **FASD is named in the programme title**, and FASD maps directly to this project's diagnosis set |
| contact | 905-548-9593 · 34 Ottawa St N, Hamilton ON L8H 3Y7 |
| currency | **Red Book Last Full Update 2026-08-04 — 16 days ago, the freshest in the Indigenous cluster**; `hric.ca/wp-json/wp/v2/pages` → pages modified to **2026-06-03** (`supports-and-services` 2026-04-28) |

- **cost**: **None.** Route: contact for information.
- **ruling**: **IN.** The disability hook is FASD, which is explicit in the programme name and is in the diagnosis set. The ancestry gate narrows the door but does not remove the hook.
- **⚠ the eligibility prose is prevention-framed** ("pregnant women and their young children") — so it reads as prenatal/early-years rather than as support for an older child already diagnosed. Do not present it as a service for a diagnosed teenager without checking. **This is the one soft spot on the row.**
- **interactions**: HRIC is already named in the carried `prog_hamilton_housing_emergency_fund` notes as **the City's Indigenous intake door** for that fund. The two facts reinforce each other and HRIC deserves its own `local_resources` row (see the closing note on missing agencies).

## H198. Hamilton Regional Indian Centre — Indigenous Community Mental Health Program

**Verdict: REJECT — ancestry gate with no disability hook.**
**Moved from `SHIP`.** The pool's own orchestrator flagged that this programme's eligibility prose
should be read before it ships as a disability row. I read it. **It does not support a disability row.**

The full eligibility field, verbatim from Red Book 41133 (loaded today):

> "Open to all First Nation, Metis, Inuit and individuals self-identifying, status and non-status,
> **who are 18 years old and up**."

That is an **ancestry gate plus an age floor and nothing else**. There is no disability, diagnosis,
or functional criterion anywhere in it. The service is culture-based mental health with peer
counselling and land-based activity — genuinely valuable, and the "status and non-status plus
self-identification" clause is an admirably low barrier — but **general adult mental-health support
with no disability criterion is routing knowledge, not a Layer 1 row**, under the project's
disability-relevance inclusion rule. Ship it and the model will offer it to any Indigenous adult who
mentions stress.

**Contrast with H197 and H199, which I did ship**: both name **FASD**, a diagnosis in our set. H198
names no condition at all. That is the whole difference, and it is why I did not treat the cluster
as one decision.

**Where it should go instead**: carry HRIC as a **`local_resources` provider row** (it is a real gap —
see the closing note) and let this programme be described inside that row's service list, where a
model can surface it contextually without it being independently matchable as a disability benefit.

## H199. De dwa da dehs nye>s Aboriginal Health Centre — Healthy Living Department

**Verdict: BUILD-PROGRAM.** A second FASD route in Hamilton, at an Indigenous health centre, explicitly serving caregivers.

| test | result |
|---|---|
| entity | De dwa da dehs nye>s Aboriginal Health Centre — corroborated on Red Book 12991 |
| URLs | `aboriginalhealthcentre.com/healthy-living-department/` **LOADED-OK** · `redbook.hpl.ca/node/12991` **200 LOADED-OK** |
| catchment | > "Open to all First Nations, Metis, and Inuit community members **living in Hamilton**." · `Areas Served: Hamilton` |
| in-population | the FASD sub-programme: > "culturally appropriate programming that will increase the quality of life for **children and youth affected by this disorder, those at risk, as well as parents and caregivers**" |
| contact | 905-544-4320 · info@dahac.ca · 678 Main St E, Hamilton ON L8M 1K2 |
| currency | `aboriginalhealthcentre.com/wp-json/wp/v2/pages` → pages modified to **2026-08-07**; an "October Moon Gala" ticket page modified 2026-07-28; Red Book **2026-02-17** |

- **cost**: **None.**
- **ruling**: **IN** — FASD is named and is in the diagnosis set, and unlike H197 the prose reaches **children and youth already affected**, not only the prenatal window. This is the stronger of the two FASD routes for a family with a diagnosed child.
- **⚠ explicitly serves CAREGIVERS as well as the child** — "parents and caregivers" is in the eligibility prose. On Antonio's value prop.
- **⚠ DISTINCT from the De dwa da × McMaster FASD Diagnostic and Assessment Service**, which is a different, diagnostic service with its own row. Do not merge: one diagnoses, one supports.

## H275. De dwa da dehs nye>s — Wheels for Seniors (medical transportation)

**Verdict: BUILD-PROGRAM.** Free non-emergency medical transport whose "Seniors" title hides an in-population clause.
**Moved from `SHIP` in content** — the register's own-site URL was "not independently loaded". I loaded it, and it **widens the catchment** and adds a capacity caveat.

| test | result |
|---|---|
| entity | De dwa da dehs nye>s Aboriginal Health Centre — corroborated on Red Book 12981 |
| URLs | **`aboriginalhealthcentre.com/wheels-for-seniors-medical-transportation/` 200 LOADED-OK (first load of this URL on the wave)** · `redbook.hpl.ca/node/12981` **200 LOADED-OK** |
| catchment | Red Book `Areas Served: Hamilton`; **own site is broader** — > "within the **Hamilton Niagara Haldimand Brant** LHIN catchment area" |
| in-population | **confirmed on the own site, not just the registry** — > "medical transportation to Indigenous Seniors (**and those with early on-set aging**), as well as **those with complex physical disabilities**" · Red Book: > "Open to all Indigenous seniors, those with **early on-set aging**, and those with **complex physical disabilities**." |
| contact | **905-544-4320 ext. 234 or 212** · 678 Main St E, Hamilton ON L8M 1K2 · also **Brantford 519-752-4340 · Niagara 289-438-1540** |
| currency | site pages modified to **2026-08-07**; Red Book **2026-02-17** |

- **cost**: **None.**
- **ruling**: **IN.** The title says "Seniors" but the eligibility explicitly reaches under-65 people with **complex physical disabilities**, and the "early on-set aging" clause exists precisely to reach people below the seniors threshold. The own-site load confirms the clause is genuinely there and not a registry artifact — that was the whole question, and it is answered.
- **route, in order**: > "Please contact a driver with **at least 48 hours notice** to book a ride… Drivers will connect directly with clients regarding time and location of appointment and pick up locations." Door-to-door, medical appointments only.
- **⚠ CAPACITY CAVEAT the pool did not have, quoted — must ship**: > "**due to the volume of calls our service may not be able to accommodate all requests so consider what your other options may be.**" The agency itself tells families to have a backup. Do not present this as a reliable ride.
- **⚠ catchment is wider than the registry says.** Red Book says Hamilton; the agency says the whole HNHB area, and publishes three regional phone lines. Ship the agency's catchment with the Hamilton line as the local route.
- **minor staleness note**: the agency's own page still says "**LHIN**", a structure replaced by Ontario Health. Wording is stale; the service is not. Do not repeat "LHIN" in our copy.
- **interactions**: this is a **different door from DARTS** for an Indigenous family, and it is **free**, where DARTS charges a fare. The carried `prog_hamilton_ats_darts` should cross-reference it.

## H276. HART Hub Hamilton — Hamilton Urban Core Community Health Centre

**Verdict: REJECT the programme — `REJECT — homelessness/addictions service, no disability hook`.
Secondary and more important verdict: `BUILD-RESOURCE` for Hamilton Urban Core Community Health Centre.**
**Moved from `SHIP`.**

### The programme ruling
Eligibility, verbatim (Red Book 41328 and the CHC's own page, both loaded today):

> "**Adults 18+ who are navigating complex and overlapping challenges such as homelessness,
> substance use, mental health concerns, and the need for social service supports.**"

A HART Hub is the province's **Homelessness and Addiction Recovery Treatment** programme. Its
defining population is homelessness and substance use; "mental health concerns" appears as one term
in a list, undifferentiated and with no diagnosis, functional criterion, or disability language
anywhere. Under the project's rule — generic low-income/crisis services are **routing knowledge, not
rows** — this does not clear test 4. Shipping it as a disability programme would make it matchable
against any care receiver, which is exactly the title-trap failure the six-test bar exists to stop.

### The find that actually matters — a whole missing agency, and a whole missing *category*
The register says Hamilton Urban Core CHC "returns 0 across the Hamilton pool and 0 in
`data/local_resources.csv`". **I verified that on disk and it understates the gap.**

**Timestamped 2026-08-20**, `data/local_resources.csv` (152 rows, 35 of them Hamilton) contains:
- `hamilton urban core` / `hucchc` — **0**
- `compass community health` — **0**
- `CSCHN` — **0**
- `community health centre` (any) — **0**
- `de dwa da` / `aboriginal health` — **0**

**Antonio carries no Community Health Centre anywhere, in any area.** The register's framing ("the
pool caught two of Hamilton's and missed this one") is about the *pool*; against *shipped data* the
count is zero. A CHC is a primary-care door with wrap-around supports and no roster requirement — a
structurally important category for exactly our population. **This is a Layer 1 breadth gap, not a
Hamilton one**, and it deserves a census-level look, not a single row.

### Field-ready facts for the CHC resource row
| test | result |
|---|---|
| entity | Hamilton Urban Core Community Health Centre — corroborated on Red Book 41328 |
| URLs | **`hucchc.com/hart-hub` 200 LOADED-OK, 269 KB (first load on the wave)** · `redbook.hpl.ca/node/41328` **200 LOADED-OK** |
| catchment | `Areas Served: Hamilton` · > "Partner organizations across **Hamilton's** mental health and addictions sector" |
| contact | **430 Cannon St E, Hamilton ON L8L 2C8** · **905-522-3233** · **mhathub@hucchc.com** |
| currency | Red Book Last Full Update **2026-07-23** — one of the freshest records in the whole export, consistent with a recently stood-up provincial programme; the CHC's own HART Hub page is substantial and current |

- **⚠ A TWO-SITE STRUCTURE THE POOL MISSED ENTIRELY — and getting it wrong sends a family to the wrong door.** Quoted: > "The Hub at **430 Cannon Street East** operates as the **walk-in access point: no appointment, no ID, and no referral required**. The Residential Treatment and Recovery Program at **276 Aberdeen Avenue** is part of the broader HART Hub, but **there is no direct walk-in access at Aberdeen**."
- services named: > "substance use health, mental health care, **primary care**, case management, housing supports, **systems navigation**, health promotion, and wraparound social supports"
- self-description: > "a **low-barrier, trauma-informed, and culturally responsive** health and recovery hub operated by Hamilton Urban Core Community Health Centre in partnership with local service delivery organizations"
- **the low-barrier detail worth carrying**: "no appointment, no ID, no referral" is exactly what a family in crisis needs to hear — surface it inside the provider row, where it is contextual, rather than as a matchable benefit.

---

# 6. The directory layer — Hamilton's `community_info_211` cell

**The cell has two heads and they are different bodies on different platforms. A single "call 211"
answer is fine; a single *directory* answer is wrong.**

## H222. The Red Book of Community Information — Hamilton Public Library

**Verdict: BUILD-RESOURCE.** Head one of two. Settles `community_info_211` for Hamilton.

| test | result |
|---|---|
| entity | operated by **Hamilton Public Library**, a City library board — **not** a United Way body, **not** Findhelp, **not** a 211 regional centre. Independently corroborated: **211 Central South's own homepage names "RedBook - Hamilton Public Library" in its Our Data Partners row** (see H223) |
| URLs | `redbook.hpl.ca/` **200 LOADED-OK** · `redbook.hpl.ca/node/<id>` **200 LOADED-OK to UA-spoofed curl — 28 distinct records pulled today, all 200** · `redbook.hpl.ca/search?search=` **403 Sucuri bot-check, NOT bypassed** · `redbook.hpl.ca/about` **404** · `lha.hpl.ca/news/responsibility-red-book-transitions-hamilton-public-library-0` **200 LOADED-OK** |
| catchment | City of Hamilton, all six former municipalities — evidenced by the records themselves, whose `Areas Served` values across my batch include Hamilton, Ancaster, Dundas, Stoney Creek and Glanbrook |
| in-population | n/a — a general index. 333 of its 1,564 records (21%) are disability-relevant on at least one of three nets |
| contact | **redbook@hpl.ca** · HPL Central Library, 55 York Blvd, Hamilton ON L8R 3K1 · 905-546-3200. First-party, from the Red Book home page: > "**Call 211 or email redbook@hpl.ca for Community Information**" |
| currency | open-data mirror last modified **2026-08-17**; and, measured directly today, **28 of 28 records I loaded carried a human-readable "Last Full Update" date, the freshest 2026-07-13** |

### Field-ready facts
- **platform**: Drupal 8 on Pantheon with Acquia Search (Solr) — **neither OpenCIOC nor the Findhelp/WordPress stack**. Both platform guesses in the finder brief were wrong for Hamilton, which is the v1.13 rule working as intended: **identify the platform, never assume it.**
- **record URL forms**: `redbook.hpl.ca/node/<id>` (canonical); the legacy `.../redbook/record/HAM####` form still resolves on the new host.
- **lineage**: Information Hamilton, a non-profit that "has connected Hamilton residents to community services since 1970", wound down in early 2019; HPL took over, announced **2018-12-07**. See H225 — **the legacy domain is now hostile.**
- **federation, measured from the data rather than asserted**: `MAINTAINED_BY` across the raw rows is Red Book by HPL **1,501** · Findhelp Information Services **39** · Community Navigation of Eastern Ontario **16** · ON211 **3** · Contact Brant **2**.
- **⚠ METHOD FINDING worth promoting to the runbook**: the Red Book publishes **its whole database as open data** (`returnCountOnly` 5,508 raw rows, `maxRecordCount` 2000, paged 0/2000/4000, nothing truncated, exploding to 1,564 distinct records). The keyword-search cap was never the binding constraint. **Before establishing a community index's search cap, check whether it publishes open data.** This is also why the Sucuri-protected search does not matter and should not be fought.
- **operational note for the build**: `redbook@hpl.ca` accepts "Suggest an Update". Two records in my batch warrant one: **node 34576** (still "United Way Halton and Hamilton Office" with a `uwhh.ca` URL, updated 2026-07-15) and **node 36711** (Sledgehammers, pointing at a parked domain).

## H223. 211 Central South — the phone half of the cell

**Verdict: BUILD-RESOURCE — but SHIP IT NARROWER THAN THE REGISTER PROPOSES.**
**Moved from `SHIP`** on two counts: **the operator attribution is not evidenced today**, and **the site fails first-party dated currency**.

### What I confirmed — the catchment, first-party, and it includes Hamilton
`211centralsouth.ca` **200 LOADED-OK today**. The homepage carries a **"Central South Map"** whose
region labels are authored content (image `alt` attributes), verbatim:

> `Brant Haldimand-Norfolk` · `Halton` · **`Hamilton-Wentworth`** · `Niagara` · `Waterloo` · `Wellington`

and an **"Our Data Partners"** row naming: **`RedBook - Hamilton Public Library`** · `Halton Community
Services Directory` · `Contact Brant` · `211 Ontario`. Funders: Government of Canada, Ontario,
**United Way**.

**So the two heads of this cell name each other, first-party.** 211 Central South covers
Hamilton-Wentworth and gets its Hamilton records from the Red Book at HPL. That is the structural
fact the build needs and it is now evidenced from the source rather than paraphrased.

Also confirmed: > "211 helps to navigate the complex network of human services quickly and easily,
**24 hours a day, 7 days a week, in over 150 languages**" and "211 services are available **24/7, 365
days a year**".

### ⚠ Correction 1 — the operator attribution has no first-party evidence today
The register ships this as "**211 Central South, operated by INCommunities**". Loaded today:
- **`incommunities.ca` is a casino-affiliate squat** (see section (b)) — creation date 2024-07-10.
- **`211centralsouth.ca` never names INCommunities** — zero occurrences across the homepage and
  `/about-us/`.
- `niagara.cioc.ca/record/NIA1144`, which a search index promised as an INCommunities record,
  is a **fake 200**: it returns the generic "About CIOC and the OpenCIOC Project" landing page
  (© 2017 KCL Software Solutions), not a record. **Recorded as a fake-200, not as a load.**

The attribution **is** corroborated, but only on **InformOntario**, the Ontario professional
association for information-and-referral services — an independent third party.
`informontario.on.ca/our-members/incommunities` **200 LOADED-OK**, verbatim:

> "Also manages the Central South area for 211 which includes Niagara Region, **Hamilton**, Brantford
> / Brant County, Haldimand / Norfolk Counties, Waterloo County, Guelph / Wellington County, and
> Halton." · "Office: Mon-Fri 9 am-4 pm; **211 enquiry service : 24/7**" · 235 Martindale Road Unit 10,
> St. Catharines L2W 1A5

That page carries **no date**, and it still links `http://www.incommunities.ca` — the squatted domain.
So: a registry proves existence and catchment, **never currency**. **Do not print "operated by
INCommunities" as a live fact on a user-facing row.** Name the service brand — **211 Central South** —
which is what the operating site itself publishes.

### ⚠ Correction 2 — the site fails first-party dated currency
`211centralsouth.ca/wp-json/wp/v2/pages` returns **8 pages, and the newest `modified` value anywhere
is 2023-05-15** (`openn`); the homepage stamps itself `Welcome 2023-04-17`. `/contact-us/` **404s**.
**There is no first-party dated artifact from 2025 or 2026 on this site.** Test 6 fails on the website.

**This does not put the phone route in doubt** — dialling 2-1-1 is a live provincial/national utility
and is not at risk. It puts the *site* in doubt as a citation. Ship the phone route; do not cite the
site as evidence of current operation.

### Field-ready facts
- **route**: **Dial 2-1-1.** If you cannot dial 211: **905-682-6611** or **1-800-263-3695**.
- **cost**: free, confidential. **24 hours a day, 365 days a year, 150+ languages.**
- **regional subsites that DO exist** (in the site's own nav): `niagara.211centralsouth.ca` ·
  `waterloo.211centralsouth.ca` · `guelph-wellington.211centralsouth.ca`.
- **⚠ THERE IS NO HAMILTON SUBSITE.** `hamilton.211centralsouth.ca` — **DNS returns no A record**
  (verified today). Hamilton's records live in the Red Book instead. Never construct that URL.
- **⚠ CROSS-AREA FACT, and this is the one that would do real damage.** `211central.ca` — the
  Findhelp instance Toronto's build shipped as **`loc_findhelp_211_central`** (`data/local_resources.csv`
  line 128, verified on disk 2026-08-20) — serves **Toronto, Durham, Peel and York, and NOT Hamilton.**
  Naming the wrong regional operator sends a Hamilton family to a body that does not hold their
  records. The province has **at least three distinct 211 regional operators** across our covered
  areas, on **at least two platforms**, plus a **library-run local directory that is not 211 at all**.
- **worth a separate look**: the same operator runs **"Interpreters Niagara/Hamilton"**, a
  disability-adjacent access service.

## H225. Information Hamilton — wound down 2019, and the domain is now hostile

**Verdict: CORRECTION-EDIT / record the dissolution — ESCALATED.**
**Moved from `SHIP`** in severity: the register says "treat `informationhamilton.ca` as legacy, never
as the live route." That is no longer strong enough. **The domain has been re-registered by a
gambling affiliate.** Full evidence in section (b).

| test | result |
|---|---|
| entity | Information Hamilton, a non-profit that > "has connected Hamilton residents to community services **since 1970**"; wound down early 2019. **Successor: Hamilton Public Library** |
| URLs | `lha.hpl.ca/news/responsibility-red-book-transitions-hamilton-public-library-0` **200 LOADED-OK** (HPL's own announcement, dated **2018-12-07**) · **`informationhamilton.ca/` 200 — serving `<title>Best Interac Casinos Canada 2026 🍁 — Instant e-Transfer & Fast Withdrawals`, `©2026 kwsiskins.ca`** · `informationhamilton.ca/redbook` **403** · `informationhamilton.ca/redbook/record/HAM5500` **403** |
| currency | HPL announcement 2018-12-07; **WHOIS `Creation Date: 2025-06-18`** (re-registration), `Updated Date: 2026-04-15`, registrar WHC Online Solutions, Cloudflare NS |

### What the build must record
- **The dissolution is a settled historical fact** — record it so it is not re-derived. Its Early Years Information Line was redirected to the City's 546-CITY line; the Red Book itself moved to HPL (H222).
- **⚠ Upgrade the instruction from "treat as legacy" to "NEVER cite, NEVER link, and treat a 200 from this host as a RED FLAG."** The root now serves gambling advertising to anyone following an old bookmark or a search result, while the deep `/redbook/` paths still 403 — which is exactly why the pool only ever saw a 403 and concluded "legacy, dormant".
- **Disk check, timestamped**: `informationhamilton` returns **0 hits across all of `data/*.csv` as of 2026-08-20**. **Nothing is exposed.** Record it anyway so the next refresh pass does not re-derive the host from a search index.
- **note**: finder 04 independently hit a dead `informationhamilton.ca/redbook/record/` URL while chasing Healthy Babies Healthy Children — a second, independent trace of the same trap.

## H229. United Way Halton & Hamilton MERGED into United Way Golden Horseshoe

**Verdict: CORRECTION-EDIT — wave-level, plus one NEW correction to the correction.**
Full evidence and the disk answer are in section (c) above. Summary for the build:

1. **The merger is confirmed, now with a FIRST-PARTY leg** — `uwgh.ca` states it in the successor's own words ("A New Chapter, Built on Local Trust… We've come together as United Way Golden Horseshoe"), plus an **inaugural 2026–2027 campaign** and a Hamilton-specific Supercrawl event. The pool had only a third-party CIOC former-name field. *(`hipinfo.ca/record/BTN1902` **HTTP 000, timed out on two attempts today** — recorded as not-loaded; the fact no longer depends on it.)*
2. **The disk is clean.** `data/*.csv` and `notes/provincial_funder_register.md` contain **zero** occurrences of `uwhh`/`uwgh`/`united way` as of **2026-08-20**. No shipped row cites the old name; no legacy URL is stored.
3. **⚠ NEW — `notes/dossiers/halton.md` line 318 must be corrected.** The 2026-08-19 precision correction says the local presence "survives **at uwhh.ca** under the UWGH umbrella." It does not: `uwhh.ca` is the legacy brand on separate infrastructure (OVH `144.217.248.190` vs UWGH's Cloudflare `172.64.80.1`), titled "United Way Halton & Hamilton", stamped "© 2024", with **no merger notice**. **Repoint that sentence to `uwgh.ca`.**
4. **⚠ The legacy site is half-rebranded**, which is worse than frozen — one body paragraph carries successor copy while the title, logo and copyright stay legacy, so even a careful human skim reads the old name. Its post feed contains only the 2019 WordPress install stub, so it cannot be dated from its own content.
5. **A maintained local directory is still propagating the stale name**: `redbook.hpl.ca/node/34576`, "United Way Halton and Hamilton Office", website `https://www.uwhh.ca/`, **Last Full Update 2026-07-15**.
6. Residual in a pool file: `notes/e0d_pool/e0d_adjudicated_pool.csv` line 104 (X103) still carries "dissolved" in its claim text.
7. **Unchanged and confirmed**: 101 – 4210 South Service Rd, Burlington ON L7L 4X5 · 905-635-3138 / 1-844-392-7639 · Brad Park interim president and CEO · charitable # **10746 2988 RR0001** · catchment now explicitly including Hamilton.

---

# 7. The late file — E1–E6 re-verified live

`notes/w0p2_pool/hamilton/10_sub_a_conditions.md` is **not in the register**. Its six evidence blocks
are treated here as **evidence, not verdicts**, and each was re-verified against the six tests today.

**The three flags it raised are all CONFIRMED, none cleared.** Detail per item.

**A structural note that governs all six.** The late file's dated leg for every block is
`hnhbhealthline.ca`, which is **Ontario Health atHome's curated directory — a third party**. Under the
bar, a registry proves existence and catchment but **never currency**. So for each block I went
looking for a **first-party** dated artifact. Four have one; two do not, and those two are the two I
have sent to the phone ledger.

| block | first-party dated artifact found today? | verdict |
|---|---|---|
| E1 SCIO | ✅ `sciontario.org` posts **2026-08-19, 2026-08-18, 2026-08-14** | BUILD-RESOURCE |
| E2 MODC Young Stroke | ⚠ parent-org record only (3rd party, 2026-07-06) | BUILD-PROGRAM, medium |
| E3 SAM Aphasia | ✅ `goodshepherdcentres.ca` `modified_time` **2026-04-22** | BUILD-PROGRAM |
| E4 AREP | ⚠ none — `arthritis.ca/support-education/find-support` **404** | BUILD-PROGRAM, medium |
| E5 HWSRA | ⚠ HTTP `Last-Modified` **2025-05-23** only | **PHONE** |
| E6 Parkinson | ❌ none | **PHONE** |

## E1. Spinal Cord Injury Ontario — Hamilton and Region

**Verdict: BUILD-RESOURCE.** A real regional office with a street address, not a mail drop.

| test | result |
|---|---|
| entity | Spinal Cord Injury Ontario, charitable reg. #118835081 RR 0002 — corroborated on hnhbhealthline 181015 (Ontario Health atHome), which is not SCIO |
| URLs | `sciontario.org/contact-us/regions/` **200 LOADED-OK** · `hnhbhealthline.ca/displayService.aspx?id=181015` **200 LOADED-OK** · `sciontario.org/wp-json/wp/v2/posts` **200 LOADED-OK (JSON)** |
| catchment | > "Area Served: Brant, Brantford, Burlington, Haldimand, **Hamilton**, and Niagara Region" |
| in-population | > "**Adults 16 years and older with a spinal cord injury**" |
| contact | **300 Wellington St North, Regional Rehabilitation Centre Rm B1-3, Hamilton ON L8L 0A4** · **hamilton@sciontario.org** · 1-877-422-1112 · fax 905-383-5021 |
| currency | **first-party**: own posts **2026-08-19 (yesterday)**, 2026-08-18, 2026-08-14 · third-party: hnhbhealthline **2026-02-03** |

- **cost**: **Free.** Hours Mon-Fri 9am-5pm. **Wheelchair accessible.** Ages **16+**.
- **services quoted**: > "**Service Navigation** — Providing practical help, advocacy and assistance from injury to rehabilitation to the community · **Peer Support** — SCIO Peer Program matches people who are newly injured **and their family members** to people who have lived experience with a spinal cord injury · **Employment Services** · Cortree"
- **route**: > "Call or visit website * accepts **medical and self referral** * referral form available here: `sciontario.org/referral`"
- **⚠ the strengthener holds, and I re-confirmed it today**: on the *same* SCIO regions page, **Kingston reads "c/o 520 Sutherland Drive, Toronto"** while Hamilton has a genuine street address inside the Regional Rehabilitation Centre. This is a real office, not a mail drop — which is exactly the distinction that decides whether a regional listing becomes a local row.
- **interactions**: peer support is **explicitly open to family members** — caregiver-facing, on the value prop. Note the venue, **300 Wellington St N**, is the same Regional Rehabilitation Centre complex as the carried `loc_rjchc` (325 Wellington St N).

## E2. March of Dimes Canada — Hamilton Young Stroke Survivors

**Verdict: BUILD-PROGRAM.** Free stroke peer support for survivors **and caregivers**.
⚠ **The late file's age flag is CONFIRMED. Do not let the row claim <65.**

| test | result |
|---|---|
| entity | March of Dimes Canada, Hamilton Office — corroborated on hnhbhealthline 181070, with parent record 180964 |
| URLs | `hnhbhealthline.ca/displayService.aspx?id=181070` **200 LOADED-OK** · parent `...?id=180964` **200 LOADED-OK** · `afterstroke.ca/` **200 LOADED-OK** · ⚠ `afterstroke.ca/find-support/support-groups/` **200 but the peer-support directory is JS-ONLY** (map widget, no server-rendered rows) — a fake-200 for evidence purposes |
| catchment | > "Area Served: **Hamilton and area**" |
| in-population | > "**Stroke survivors and their caregivers**" |
| contact | **Chartwell Deerview Crossing, 460 Rymal Rd W, Hamilton ON L9B 0B2** · 1-888-540-6666 · afterstroke@marchofdimes.ca |
| currency | hnhbhealthline **2025-11-26**; parent record **2026-07-06**. **No first-party dated artifact** — see caveat |

- **cost**: **Free.** Meets **first Wednesday of the month, 1pm–3pm**, at Chartwell Deerview Crossing.
- **⚠ THE AGE FLAG — CONFIRMED.** The eligibility field reads **"Stroke survivors and their caregivers"** and **nothing else**. There is **no age rule anywhere on the record**. "**Young**" in the group's name is **the group's framing, not an eligibility criterion.** A row that claims <65 or "for younger survivors" would be inventing a gate. Carry the name as published and leave ages unset.
- **⚠ currency is medium and the reason is worth stating**: the programme record is 9 months old and `afterstroke.ca`'s support-group directory is a JS-only map that serves no rows to a fetch — which is precisely why the Red Book lead needed the healthline route in the first place. The strongest currency signal is the **parent record (2026-07-06)**, which lists this group among the Hamilton Office's active programmes.
- **the parent record is worth carrying in its own right**: March of Dimes Canada – Hamilton Office, **20 Emerald St N Unit 309, Hamilton L8L 8A4, 905-527-6653**, `Area Served: Brant, Brantford, Burlington, Haldimand, Hamilton, and Norfolk`, programmes: **Aphasia Peer Connect** · Halton Stroke Fellowship Stroke Recovery Chapter · **Hamilton Young Stroke Survivors** · Stroke Recovery Burlington · **Attendant Care Services - South Central Ontario** · Central Place / St John's Place / Villa Verdi Supportive Housing · Jason's House · Employment Services.
- **interactions**: Antonio carries `loc_modc_employment` (March of Dimes Employment Services, Hamilton) whose notes say "confirm Hamilton-specific office address/phone". **This record supplies it: 20 Emerald St N Unit 309, 905-527-6653.** → **DEPTH-EDIT `loc_modc_employment`** as a secondary action. **Attendant Care Services - South Central Ontario** is a further unmodelled line worth a look.

## E3 / H254. SAM Aphasia Program — Good Shepherd Centres

**Verdict: BUILD-PROGRAM.** Settles the critic's aphasia thin spot (H253).
**Moved from `NEEDS-VERIFICATION`** — the gap-filler's open question was *"is it seniors-scoped, and therefore outside Antonio's 0–65 population?"* **Answered: it is 18+, not seniors-scoped. It is IN.**

### The age gate, settled
The register's H254 entry recorded SAM as appearing under Good Shepherd's quick-links heading
"**Seniors at Risk in Hamilton**" and flagged that it was "SENIORS-SCOPED, so it is outside Antonio's
0-65 population **UNLESS THE AGE GATE PROVES OTHERWISE**". It does. Verbatim from hnhbhealthline
189495, loaded today:

> "**Adults 18 years and older** who have an acquired communication disorder such as aphasia, apraxia
> of speech, and/or dysarthria due to stroke, brain injury, or brain illness * must be **medically
> stable and live in the community** * must be willing to participate in supported conversation groups
> to improve communication * must be able to participate in a group setting"

**18+, no upper bound.** The "Seniors at Risk" heading is Good Shepherd's website taxonomy, not the
programme's eligibility. **A classic title-trap, resolved in the row's favour.**

| test | result |
|---|---|
| entity | Good Shepherd Centres — corroborated on hnhbhealthline 189495, which is not Good Shepherd |
| URLs | `goodshepherdcentres.ca/services/sam-aphasia-program/` **200 LOADED-OK** · `hnhbhealthline.ca/displayservice.aspx?id=189495` **200 LOADED-OK** |
| catchment | > "Area Served: **Hamilton and area**"; "Location: Hamilton (Blakeley)" |
| in-population | quoted in full above — **18+**, aphasia/apraxia/dysarthria from stroke, brain injury or brain illness |
| contact | **SAM Program Office 905-525-5632** · sameastsite@gsch.ca · fax 905-528-6565 · **Taras Shevchenko Home, 194 Gage Ave S, Hamilton ON L8M 3E2 (Basement Level)** · Mon, Tue, Thu · **Wheelchair Accessible** |
| currency | **first-party**: the Good Shepherd page carries machine-readable `modified_time content="2026-04-22"` and a "© 2026 Good Shepherd" footer · third-party: hnhbhealthline **2025-10-01** |

- **cost**: > "**Varies per program.**" ⚠ Not free — do not render it as free.
- **⚠ FOUR STREAMS, not one, and only ONE is in person** — from Good Shepherd's own page: > "The SAM Aphasia Program is offered at **one in-person location and three virtual programs**", the in-person one being **"SAM Aphasia East Program"** at 194 Gage Ave South, **Basement Level**. The "Basement Level" detail is on the own site only and matters for wayfinding.
- **service quoted**: > "Conversation groups (in-person and virtual) using **Supported Conversation Technique (SCA)** * run by a **speech-language pathologist**, communicative disorders assistant, social worker, trained staff, and volunteers… services include: aphasia education and support; **conversation training for partner, caregiver, friends, and family members**; community education and conversation training; ongoing social worker access; **caregiver support**"
- **⚠ caregiver-facing twice over** — the programme trains the *partner* to converse and provides caregiver support directly. Strongly on the value prop.
- **⚠ regional context that prevents a mis-route**: SAM is one site of the **"Hamilton Niagara Haldimand Brant (HNHB) Regional Aphasia Programs"** network. Its siblings are **ARTC** (Brantford and Simcoe) and **H-PCAP** (Burlington/Brampton). **The network has exactly one Hamilton site and this is it** — do not offer ARTC or H-PCAP to a Hamilton family.
- **interactions**: closes H253. Pairs with E2 and E5 on the stroke axis, and with H161 (HBIA) on the brain-injury axis, since the eligibility explicitly admits brain injury as a cause.

## E4. Arthritis Society Canada — AREP Hamilton

**Verdict: BUILD-PROGRAM.** Free-to-OHIP arthritis rehab for **children and adults**.
⚠ **The late file's garble flag is CONFIRMED — the `Eligibility` field is unusable. Two caveats bind.**

| test | result |
|---|---|
| entity | Arthritis Society Canada, AREP — corroborated on hnhbhealthline 212759. **Sibling records exist per catchment** (AREP Brantford 179044, AREP St Catharines 179162, AREP Mississauga 60568), so Hamilton has its own record **by design, not by accident** |
| URLs | `hnhbhealthline.ca/displayService.aspx?id=212759` **200 LOADED-OK** · ⚠ `arthritis.ca/support-education/find-support` **404** — **no first-party page for this programme exists at the published path** |
| catchment | > "Area Served: **Hamilton and area**" · access note: > "Clients are matched on registration to the **closest available site to their home or virtually**" |
| in-population | ⚠ **taken from the Service Description, NOT the Eligibility field** — > "Range of services **for children and adults with arthritis** * the services provided by Occupational Therapists, Physiotherapists and Social Workers include: consultation and guidance on arthritis self-management in the community/home/workplace, including physical, emotional and psychological management strategies as required; customized arthritis service plan; group education…" |
| contact | **1-800-321-1433 ext 3307** · arep@arthritis.ca · fax 1-888-519-6869 · **"By appointment only"** |
| currency | hnhbhealthline **"last completely updated on April 8, 2026"** — the freshest record in the late file, but **third-party**; no first-party dated artifact exists |

### ⚠ CAVEAT 1 — the Eligibility field is GARBLED. Confirmed verbatim today.
`hnhbhealthline` record 212759's `Eligibility / Target Population` field contains, in full:

> "Auto-aiguillage ou référence du fournisseur de soins de santé * appelez ou téléchargez le
> formulaire de référence"

That is **the French translation of the Application field**, mis-mapped into the Eligibility slot.
(The English `Application` field on the same record reads > "Self-referral or referral from a health
care provider. Call or download referral form" — the same sentence.) **A data-entry error at the
directory, not a statement about who is eligible.**

**If this row ships, take the disability hook from the Service Description**, quoted above. **Do not
machine-extract the Eligibility field for this record** — anything that does will produce French
application instructions as an eligibility rule. Worth a "Suggest an Update" to hnhbhealthline.

### ⚠ CAVEAT 2 — no published Hamilton street address. Confirmed.
The record has **no Address field at all** — only a toll-free number, an email, a fax, and
"By appointment only". Combined with > "Clients are matched on registration to the closest available
site to their home **or virtually**", this may well be a **virtual/outreach service with no Hamilton
premises**. **Do not print a Hamilton address for AREP.** The register's open question — "is there a
physical Hamilton site?" — remains open; the record links a "Flyer" that was not loaded.

### Field-ready facts
- **cost**: > "**Free to Ontario residents with a valid OHIP card.**" A clean, checkable gate.
- **ages**: > "**children and adults**" — no numeric bound. Do not invent one; note that juvenile arthritis is explicitly in scope, which pairs with the McMaster Children's Rheumatology Clinic.
- **route**: **self-referral accepted**, or health-provider referral. Call **1-800-321-1433 ext 3307** or download the referral form.
- **delivered by regulated professionals** — OTs, PTs and social workers. That is a stronger service than "education and support" implies.

## E5. Hamilton-Wentworth Stroke Recovery Association

**Verdict: PHONE.** Real and long-standing, but not evidenced to the bar today.
**Moved from the late file's "would ship".**
⚠ **The late file's fee flag is CONFIRMED: `Fees: Membership fees`. This one is NOT free.**

### Why it moved
The organisation's own website is a **6.8 KB static relic**. `hamiltonstrokerecovery.ca/`
**200 LOADED-OK** — the body is a single page of goal statements with **no schedule, no fee, no date,
and no content later than the "Since 1978" footer**. Its only first-party date is an HTTP header:
**`Last-Modified: Fri, 23 May 2025 23:49:12 GMT`** — 15 months ago, and a server artifact rather than
published content. The third-party record is **2025-09-09**, 11 months old. **Nothing anywhere shows
the group has met in 2026.**

For a volunteer peer-support group whose evidence is a static page and a year-old directory record,
that is not enough — and the consequence of being wrong is a caregiver driving to a hall on the last
Wednesday of the month for a meeting that no longer happens.

### ⚠ The fee flag, confirmed
`hnhbhealthline` 180518, verbatim: **`Fees: Membership fees`**. **Do not render this as a free
service.** No amount is published anywhere — that is part of what the call must settle.

**Call 905-662-7819** (or hwsra2022@gmail.com). **Exact question:** *"Does the Association still hold
general meetings on the last Wednesday of the month at the Optimist Club, and what does membership
cost?"*

### Held facts, all confirmed today
- catchment, own words: > "To provide information about stroke, its prevention, treatment, and warning signs, to all persons **within the Hamilton-Wentworth Region**"
- eligibility: > "**Stroke survivors and their families**"
- **70 King St E, Upper level, Stoney Creek ON L8G 1K2** · Mon-Fri 9am-3pm · **Partially Accessible**
- meetings: > "General meetings take place on the **last Wed of the month 1pm-3pm** at The Optimist Club at **890 Queenston Rd** in Stoney Creek"
- officers: Joseph Ssekitto (President), Gayle Tufford (VP), Brenda Webb (Program Co-Ordinator), Joanne Kotska (Secretary)
- ages: none published. Founded **1978**.
- ⚠ **the venue and the office are different addresses** (70 King St E vs 890 Queenston Rd) — a builder must not collapse them.

## E6. Parkinson Canada — Hamilton Support Group

**Verdict: PHONE.** The weakest of the six, and I can now say exactly why.
**Moved from the late file's "would ship (weakest)".** It fails **two** tests, not one.

### What the record actually publishes — loaded today
`parkinson.ca/care-finder/hamilton-support-group/` **200 LOADED-OK** (via a 301 from
`carefinder.parkinson.ca`). In full:

| field | value |
|---|---|
| Categories | "People with Parkinson's Groups" |
| Type | **in-person** |
| Cost | **free** |
| Language | EN |
| **Address** | **"Hamilton, ON L8P 2B6"** — a postal code, no street |
| Email | **support@parkinson.ca** — the national address |
| How to Register | > "For more information about Support Groups or to join this group, please contact our **Support & Information at 1-888-664-1974** or email support@parkinson.ca" |

### Exactly what is missing
1. **Test 5 (contact) fails.** There is **no local contact of any kind** — no local phone, no local
   email, no facilitator name. The only route is Parkinson Canada's **national** line. A "local
   support group" whose only contact is a national call centre is not yet a local row.
2. **Test 6 (dated currency) fails.** **The record publishes no meeting date, no time and no venue**,
   and there is **no hnhbhealthline sibling record for Hamilton** — the directory has siblings for
   **Burlington (179102)** and **Haldimand (180775)** but not Hamilton, so there is no second leg at
   all. The page's "© 2026" is a site-wide footer literal, not a record date.
3. The under-65 hook is **not** established. Parkinson Canada notes elsewhere that "Some groups are
   subject-specific (e.g., **early onset**, newly diagnosed)" — **but not this one.** Do not infer a
   young-onset framing.

This is a **directory stub**, not an evidenced service. It may well be a real, well-attended group —
Parkinson Canada's own page even invites corrections (`carefinder@parkinson.ca`) — but on today's
evidence it cannot ship.

**Call 1-888-664-1974.** **Exact question:** *"Does the Hamilton support group currently meet — on
what day, at what time, and at what venue, and is there a local facilitator contact?"* That single
call supplies both missing tests at once.

### ⚠ I pursued the cheaper of the late file's two leads. It does not convert the item — it hardens the ruling.

`redbook.hpl.ca/node/37826` **200 LOADED-OK today** (the late file named it but did not pull it).
It is a **generic province-wide record**, not a Hamilton one:

> title "Parkinson Canada Support Groups" · `Areas Served: **Hamilton | Ontario**` ·
> `Eligibility: **Open to all affected by Parkinson's Disease.**` · `Fees: **None**` ·
> **Last Full Update: March 31, 2026** · description: > "Support groups may meet in-person, online,
> or a hybrid of the two. **See website for a listing of support groups.**" ·
> contact: `support@parkinson.ca` — **the national address again**

So **two independent directories now carry Parkinson-in-Hamilton as a stub**, both dated within the
last five months, and **neither publishes a day, a time, a venue or a local contact** — the Red Book
explicitly defers to the very care-finder page that is itself the stub. That is not one thin source;
it is a consistent absence of published local detail.

**Net effect on the verdict: unchanged, but the gap is now precisely located.** E6 has entity,
catchment, population, cost (**free**) and *two* dated legs. It fails on exactly two things:
**test 5 — no local contact of any kind**, and **no published schedule**. One call to
**1-888-664-1974** supplies both.

**One lead remains unpursued** (named so it is not re-derived): a search result places the venue at
the "**Parkinson's Wellness Innovation Centre**" inside **Gaitway Neurophysio**
(`gaitwayneurophysio.com/your-ticket-to-wellness/parkinsons-disease-support-groups/`) — **not loaded
by me or by the late file.** Treat it as a hypothesis, not a fact.

---

# Closing tables

## (a) Verdict counts

| verdict | n | items |
|---|---:|---|
| `BUILD-PROGRAM` | 18 | H155 · H156 · H157 · H159 · H171 · H174 · H175 · H176 · H178 · H179 · H180 · H181 · H184 · H185 · H192 · H193 · H195 · H197 · H199 · H275 · E2 · E4 · E3/H254 |
| `BUILD-RESOURCE` | 8 | H158 · H161 · H177 · H242 · H222 · H223 · H276 (as Hamilton Urban Core CHC) · E1 |
| `DEPTH-EDIT` | 1 | H130 → folds into H156 *(+ a secondary `DEPTH-EDIT loc_modc_employment` named under E2)* |
| `CORRECTION-EDIT` / correction record | 2 | H225 · H229 |
| `REJECT` | 3 | H198 · H253 · H276 (as a programme) |
| `PHONE` | 5 | H173 · H194 · H196 · E5 · E6 |
| `BACKLOG` | 1 | H172 |
| **total distinct items** | **42** | *(43 assigned; E3 and H254 are the same service)* |

*Note: the BUILD-PROGRAM row lists 23 ids because H130 folds into H156 and several items carry a
secondary verdict; the count of distinct new `programs.csv` rows is **18**.*

## (b) Movement list — every item whose verdict differs from the pool's proposed disposition

| item | pool said | I say | what moved |
|---|---|---|---|
| **H242 Epilepsy SCO** | finder 10 `PHONE`; register `SHIP` | **BUILD-RESOURCE, flagged regional-not-sited** | ESCO's **WordPress REST API** supplies first-party post timestamps to **2026-06-01**, so the dated-currency leg is no longer third-party-only and no call is needed. The © 2022 footer that drove the PHONE call is a stale template literal. |
| **H130 VLRC by-appointment** | `NEEDS-VERIFICATION` | **DEPTH-EDIT → folds into H156** | Settled first-party today: `/en/locations` publishes "Services by Appointment" for **every** VLRC clinic in Canada. It is the national operating model, not a 2021 Hamilton artifact. Also recovered **Unit 207**, missing from every source the pool used. |
| **H172 Sledgehammers** | `SHIP` | **BACKLOG** | `hamiltonsledgehammers.ca` returns a **114-byte parking lander**. No first-party dated artifact exists. WHOIS shows the club renewed the domain **2026-08-18**, so this is downed hosting, not a dead org — re-check in September. |
| **H173 Steel City Wheelers** | `SHIP` | **PHONE** | The Wix site's entire content is two lines and its "© 2023" is a template credit; no `Last-Modified` header. Test 6 has no first-party leg. 905-973-9200 settles it. |
| **H194 Dundas Caregiver Support Group** | `SHIP` | **PHONE** | Its own page is **`modified 2023-11-13`** while the same site's transport page is 2026-05-12 — selective neglect, not site-wide. No schedule published, and no disability hook ("Open to all caregivers"). |
| **H196 Red Cross Hamilton transport** | `SHIP` | **PHONE** | `redcross.ca` **403s site-wide, including the homepage** — no first-party leg is obtainable. Only dated evidence is a third-party record from **2025-08-26**. Recorded as a block, not an absence. |
| **H198 HRIC Indigenous Community Mental Health** | `SHIP` | **REJECT** | Eligibility is an **ancestry gate plus an age floor and nothing else** — no disability, diagnosis or functional criterion. Generic adult mental health = routing knowledge, not a row. (Contrast H197/H199, which name FASD.) |
| **H276 HART Hub** | `SHIP` | **REJECT as programme; BUILD-RESOURCE as the CHC** | A Homelessness and Addiction Recovery Treatment hub has no disability hook in our sense. The real find is the host agency — and it is bigger than stated: **`data/local_resources.csv` carries ZERO Community Health Centres, anywhere, as of 2026-08-20.** |
| **H253 aphasia thin spot** | `NEEDS-VERIFICATION` | **REJECT — resolved, gap CLOSED** | The targeted sweep the critic asked for has been run and returned three bodies (E3 SAM, E2 MODC, E5 HWSRA). Do not record an absence; do not re-derive. |
| **H254 SAM Aphasia** | `NEEDS-VERIFICATION` | **BUILD-PROGRAM** | The age gate is settled: **18+, not seniors-scoped**. "Seniors at Risk in Hamilton" was Good Shepherd's website taxonomy, not the eligibility. In population. |
| **H223 211 Central South** | `SHIP` | **BUILD-RESOURCE, narrowed** | **Strip the operator attribution**: `incommunities.ca` is a casino squat, `211centralsouth.ca` never names INCommunities, and the CIOC record is a **fake 200**. Attribution survives only on an undated third party. Also: the site's newest page `modified` is **2023-05-15**, so it fails first-party currency — ship the phone route, don't cite the site. |
| **H225 Information Hamilton** | `SHIP` (treat as legacy) | **ESCALATED correction** | `informationhamilton.ca` is no longer a dormant 403 — it is a **live gambling-affiliate site**, domain **re-registered 2025-06-18**. Upgrade from "never the live route" to "never cite, and a 200 from this host is a red flag". |
| **H229 United Way** | `SHIP` (wave-level flag) | **CORRECTION-EDIT + a NEW correction** | Disk is clean (`data/` and the funder register both zero). But **`notes/dossiers/halton.md` line 318 — the 2026-08-19 correction itself — points at `uwhh.ca`**, the legacy brand on separate infrastructure. Repoint to `uwgh.ca`. Also: merger now has a **first-party** leg on uwgh.ca. |
| **H181 S.W.A.M.** | `SHIP` | BUILD-PROGRAM, **URL corrected** | `hamilton.on.swamcanada.ca` has **no DNS A record today** (the pool loaded it 2026-08-19). Ship `swamcanada.ca/swam-hamilton`, which carries identical content. Season caveat: the only registration link is "Winter 2026". |
| **H184 Tetra** | `SHIP` (catchment flagged "Halton") | BUILD-PROGRAM, **catchment resolved** | Red Book 40171 actually reads `Areas Served: **Halton \| Hamilton \| Niagara**` — the register's transcription dropped two. But route via the **national** line: the chapter's own page is a **2013–2015 archive**. |
| **H195 Glanbrook** | `SHIP` | BUILD-PROGRAM, **two corrections** | Own site publishes **$20.00 home-to-home** (register said "standard prices… for local geographic areas") and **2–3 weeks notice** (register said 10 business days). |
| **H179 MacWheelers** | `SHIP` | BUILD-PROGRAM, **four facts added** | First load of `pace.mcmaster.ca/programs/macwheelers`: age floor **18+**, an explicit **SCI-only** exclusion, **$30 / 100% cancellation charges**, and a reimbursement policy. |
| **H156 VLRC** | `SHIP` | BUILD-PROGRAM, **address corrected** | **Unit 207** added; and the register's "all ages" reading rests on a clause about **volunteers**, not clients. |
| **H158 CHHA** | `SHIP` | BUILD-RESOURCE, **name corrected** | Correct name is "…Association **– Hamilton Branch**"; the missing disability hook is recoverable first-party; © 2021 footer vs home page `modified` **2026-08-13**. |
| **H185 Cancer Assistance Program** | `SHIP` | BUILD-PROGRAM, **gate stated hard** | Ships, but the cancer condition-gate must never be softened — plus free **delivery across Greater Hamilton** and "no limit to the number of items", which the register did not have. |
| **H175 Saltfleet** | `SHIP` | BUILD-PROGRAM, **age conflict flagged** | Red Book says 3–14; the club's own page says "youth and young adults" with no band. Carry 3–14 with the source named. |
| **H192 Ancaster** | `SHIP` | BUILD-PROGRAM, **provenance flagged** | The DARTS-bridge clause and the 4-day notice exist **only** in the Red Book; the agency's own page states neither. Attribute accordingly. Named contact recovered: Kristin Shuttleworth. |

## (c) Unsettled — and exactly what is missing

1. **H172 Sledgehammers** — missing: **one first-party dated artifact showing a 2026–27 season.** The website serves a parking lander. Trigger: domain renewed 2026-08-18, so re-probe for a body >2 KB; sledge seasons start in autumn, so September.
2. **H173 / H194 / H196 / E5 / E6** — five phone items, each with the number and the exact question in its entry. All five are missing the same class of thing: **a first-party dated artifact and/or a published schedule.**
3. **E4 AREP — is there a physical Hamilton site?** The record has **no Address field**, `arthritis.ca/support-education/find-support` **404s**, and the access note says clients are matched to "the closest available site… or virtually". Missing: a loaded page or the record's linked **"Flyer"**. **Do not print a Hamilton address until this is settled.**
4. **March of Dimes "Aphasia Peer Connect"** — listed under the MODC Hamilton Office (hnhbhealthline 180964, updated 2026-07-06) with **no separate healthline record**. Missing: whether it is Hamilton-delivered or virtual/national. If Hamilton-delivered it is a **second aphasia row** alongside SAM.
5. **E6 Parkinson venue** — I **pursued and closed** the late file's cheaper lead: `redbook.hpl.ca/node/37826` **200 LOADED-OK**, but it is a **generic province-wide stub** (`Areas Served: Hamilton | Ontario`, updated 2026-03-31) that defers to the same care-finder page and gives the same national contact. **Two directories, no local detail in either.** Missing: a day, a time, a venue and a local contact — all four settled by one call to 1-888-664-1974. One lead remains unpursued and is a hypothesis only: `gaitwayneurophysio.com/your-ticket-to-wellness/parkinsons-disease-support-groups/`.
6. **H171 Challenger — RAP affiliation.** Missing: whether Hamilton Challenger Sports is an *affiliated* minor-sport league for the purposes of the carried `prog_hamilton_rap` 50% discount. Do not promise the discount until settled.
7. **`hipinfo.ca/record/BTN1902`** — **HTTP 000, timed out on two attempts today.** Recorded as not-loaded. The United Way merger no longer depends on it (uwgh.ca now states it first-party), so this is a loose end, not a blocker.
8. **Community Health Centres as a category** — **zero rows in `data/local_resources.csv` as of 2026-08-20**, across every area. Not a Hamilton gap. Recommend a `layer1-census` pass rather than one-off rows.

## (d) Tool calls and caps

- **Tool calls: 66.** 3 file reads · 1 ToolSearch · **1 WebSearch** · 1 Write · 3 Edit · 2 Agent (both failed immediately — see below) · **55 Bash** (batched curl, DNS, WHOIS and parsing; roughly 155 distinct HTTP requests, since most Bash calls fetched 10–25 URLs in parallel).
- **No search cap was hit.** I used exactly **one** WebSearch, for the INCommunities operator question, and it returned normally.
- **⚠ Sub-agents: I could not use my allocation.** Both `Agent` calls (a recreation+transport batch and a sensory+Indigenous batch, each briefed to the same six-test bar) were **rejected immediately with "Concurrent subagent limit reached — you can run 20 subagents at once. Do not retry."** The wave's other verifiers had the pool saturated. I did not retry, and I verified all 42 items myself. Worth knowing for wave scheduling: **the 20-agent ceiling is wave-wide, so a verifier's "you may spawn 2 sub-agents" budget is not actually reservable.**

---

# §G. Grid disposition lines for Hamilton

`notes/coverage_grid_dispositions.csv` holds 28 halton lines and 28 toronto lines and **zero
hamilton lines as of 2026-08-20**. The symmetry audit flags only `community_info_211`, because its
k=4 threshold hides cells filled in fewer than four covered areas — so the audit's silence is not
evidence that the other 27 cells are answered.

**Running the detector against Hamilton today exposes three false fills and two silent holes**, none
of which the audit reports:

| cell | detector sees | truth |
|---|---|---|
| `low_income_transit_fare` | Fare Assist **+ the adult dental clinic** | the dental row is a keyword false positive |
| `cmsm_social_services_office` | **Banyan + the legal clinic** | both false positives; neither is the City's social-services office |
| `smartstart_or_child_access` | **ten rows** | all keyword noise; the real answer is the SmartStart Hub at HHS |
| `cohb_local_admin` | **nothing** | empty, unflagged — only `prog_toronto_cohb` exists |
| `family_hub` | **nothing** | empty, unflagged — `loc_extend_a_family` is the answer |

**Column order is `area,cell,disposition,row_ids,source,date,note`.** Lines marked
**SHIP-WITH-ROW** name a `row_id` that does not exist yet — the build writes those lines **in the
same commit as the row**, because a disposition pointing at a nonexistent id is worse than no line.
Proposed ids are marked as proposals; if the build chooses different ones, the line changes with it.

## Income and discretionary assistance

**1. `discretionary_health_benefits` — row exists, correction ships with it.**
```
hamilton,discretionary_health_benefits,row,prog_hamilton_special_supports,https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/special-supports-program,2026-08-20,"Special Supports is Hamilton's discretionary health-benefit menu and it has THREE doors: OW recipients, ODSP recipients, and -- the Hamilton/Toronto asymmetry -- low-income residents 18+ on NEITHER, tested against the LIM. A CORRECTION-EDIT ships in this commit: our row was carrying the FARE ASSIST income table; the Special Supports page publishes its own ($31,317 for 1 person, page mod 2026-08-12) and this row stores that one. Do NOT normalise a single 'Hamilton LIM' -- four City pages publish four different tables (see the verification file section 0). THE TRAP WORTH CARRYING: ODSP DEPENDENT ADULTS 18+ ARE NOT COVERED BY THE ODSP DENTAL CARD and must call Special Supports on 905-546-2590 -- precisely our population, and the default answer is wrong for them. The item menu lives in collapsed accordions (2,199 chars of innerText vs 32,246 of innerHTML) and includes a funded Adult Day Program, medical travel and a MedicAlert bracelet -- the bracelet is OW-only, not ODSP. Air-conditioner applications June 1 - September 30 only."
```

**2. `housing_stability_fund` — row exists; two provider rows ship beside it.**
```
hamilton,housing_stability_fund,row,prog_hamilton_housing_emergency_fund,https://www.hamilton.ca/people-programs/housing-shelter/housing-support-programs,2026-08-20,"The Housing Emergency Fund REPLACED the Housing Stability Benefit and Rent Ready. FOUR intake doors, not the three the sweep recorded: OW recipients -> Housing Services (350 King St E Suite 110, 905-546-4800); low-income AND ODSP -> Hamilton Housing Help Centre (119 Main St E, 905-526-8100); Indigenous community members -> Hamilton Regional Indian Centre (34 Ottawa St N, 905-548-9593); and ODSP recipients IN AN EMERGENCY SHELTER -> Housing Services, not the Help Centre. Maxima per 24 months: single $3,000 / couple $4,000 / family of 3 $5,000 / 4 $6,000 / 5+ $7,000 -- our row previously said the figure was 'not a stable public figure', which is now wrong. Funds are never reimbursed: 'issued direct to the third party where they are owing'. The two intake organisations ship as new loc_ rows in this commit. NOTE the sweep filed this as its 'single most consequential correction' (a mis-routing fix); the critic refuted that -- the three-door split was ALREADY carried. The severity framing was wrong; the new material is the two org rows and the maxima."
```

**3. `property_tax_relief_disability` — row exists; the disputed fee is settled in our favour.**
```
hamilton,property_tax_relief_disability,row,prog_hamilton_property_tax_deferral,https://www.hamilton.ca/home-neighbourhood/property-taxes/property-tax-billing/tax-assistance-programs,2026-08-20,"Two deferral streams: the annual INCREASE (interest-free) or the FULL tax (interest, 4.45% in 2026). Both gates: 65+ OR ODSP / GIS-disability / CPP-Disability; principal residence owned at least a year; annual application; prior-year taxes paid; accumulated deferrals capped at 40% of assessed value; a special lien appears on Tax Certificates; deadline the last business day of February of the following year; emailed applications no longer accepted. 905-546-2489 / tax@hamilton.ca. DISPUTE SETTLED 2026-08-20: the sweep's browser pass never saw the $200 fee and flagged our row as possibly wrong. OUR ROW IS RIGHT -- the browser missed an accordion. The City's sentence, present in the raw HTML and in the linked 2026 application PDF: 'A non-refundable application fee of $200 (plus HST) must be paid at the time of application (annual renewal fee of $100 plus HST thereafter).' Our row is incomplete in three ways and the CORRECTION-EDIT ships here: add '(plus HST)' to both figures, name the $100 renewal, and replace the stale $43,704 increase-stream threshold -- BOTH streams now test at $44,568, CRA line 15000, adjusted for pension splitting (T1032)."
```

**4. `cohb_local_admin` — SHIP-WITH-ROW. Empty and unflagged.**
```
hamilton,cohb_local_admin,row,prog_hamilton_cohb,https://www.hamilton.ca/people-programs/housing-shelter/housing-support-programs,2026-08-20,"SHIP-WITH-ROW (proposed id). Hamilton's local administration of the Canada-Ontario Housing Benefit. As of 2026-08-20 data/programs.csv carries NO Hamilton COHB row -- only prog_toronto_cohb -- so this cell was empty and the k=4 audit threshold never flagged it. The renewal deadline is SEPTEMBER 1, which is the operational fact families miss."
```

**5. `residential_care_subsidy` — row exists; the reform is future-dated and must read true in both windows.**
```
hamilton,residential_care_subsidy,row,prog_hamilton_rcf_subsidy,https://www.hamilton.ca/people-programs/housing-shelter/residential-care-facilities,2026-08-20,"The order of operations is the opposite of what families assume: you must FIND AND BE ADMITTED to a facility first, the OPERATOR then refers to the subsidy, and only then does the City do the income/asset intake. Admission needs a Schedule 20 assessment. Eligibility rests on functional assessment, not diagnosis: 18+, requires help with meals/medication/personal care, and -- the hard exclusion -- must be 'able to maintain personal mobility at the time of admission'. FUTURE-DATED, PHRASED TRUE IN BOTH WINDOWS: today's per-diem model and the $149/month personal needs allowance stand; a three-tier model correctly named HOUSING WITH RELATED SUPPORTS phases in from April 2028. The $581 allowance and the 173-301 fewer-spots forecast are the SPECTATOR'S figures (2026-08-08, attributed to KPMG), absent from both City reports -- attribute them, do not state them as the City's. Refresh triggers 2027-10 and 2028-04. THE AGGREGATE THE CITY PUBLISHES AND NOBODY REPEATS: of the 44 subsidised Residential Care Facilities, exactly ONE is rated 'Fully' accessible (Residence on Aikman -- and it is 55+), about a dozen are 'Limited', the rest 'Not Accessible'. Hamilton's subsidised supportive-housing stock is effectively closed to wheelchair users under 55, on the City's own data."
```

## Housing

**6. `rgi_housing_registry` — row exists; the load-bearing fact is a NEGATIVE.**
```
hamilton,rgi_housing_registry,row,prog_hamilton_access_to_housing,https://www.hamilton.ca/people-programs/housing-shelter/subsidized-housing,2026-08-20,"Access to Housing is Hamilton's RGI registry. CARRY THE NEGATIVE EXPLICITLY: there is NO disability or medical priority category. The six categories are Special Priority (abuse), Urgent (abuse), Homeless, Newcomer, Youth 16-17 and Chronological, plus a Terminal Illness stream whose own words are 'This is not meant for people who may be suffering from a serious chronic condition, illness or disease.' Applicants must also be '16 years of age or older and be able to live independently'. Families ask this constantly and the generic Ontario answer is misleadingly hopeful. Method: browser read of every accordion, so this is an absence read off a CLOSED PUBLISHED ENUMERATION, not off a failed search. RGI is 30% of gross monthly income, or the social assistance rent scale for OW/ODSP. Owned property must be sold within 180 days after RGI starts; no arrears to ANY Ontario social housing provider; income AND asset limits since 2023-07-01. 905-546-2424 ext. 3708 / accesstohousing@hamilton.ca. A DEPTH-EDIT ships with this line, recovered from the Heritage Green investigation."
```

**7. `home_accessibility_repair` — row exists; a second programme ships with opposite accessibility rules.**
```
hamilton,home_accessibility_repair,row,prog_hamilton_ontario_renovates_pwd;prog_hamilton_emergency_repair,https://www.hamilton.ca/people-programs/housing-shelter/home-repair-programs,2026-08-20,"SHIP-WITH-ROW for the second id (proposed). TWO programmes, ONE phone number (Housing Loans Officer, 905-546-2424 ext. 2758), and OPPOSITE accessibility rules -- which is exactly the detail that decides an application. Ontario Renovates PWD (carried): 10-year forgivable loan up to $25,000, interest-free and payment-free, 10% forgiven per year, household gross income at or below $60,000, assessed home value at or below $300,000, registered on title. Emergency Repair Program (NOT carried): a $5,000 GRANT, OW/ODSP homeowners only, MPAC value at or below $330,000, first-come first-served until funding is exhausted -- and its eligible-repairs list includes 'accessibility (repairs to existing accessibility modifications only)' while its INELIGIBLE list explicitly includes 'accessibility modifications'. Two different property-value ceilings, $300K vs $330K. CURRENCY CAVEAT: the ERP page's own Date modified is 2024-02-21 and its application form is an October-2022 PDF -- the row must not imply 2026 currency. CROSS-JURISDICTION ASYMMETRY: Toronto has NO home-accessibility repair programme (verified absence, four legs) while Hamilton and Halton both still run Ontario Renovates."
```

**8. `snow_or_yard_assistance` — row exists; the second row is mutually exclusive with it.**
```
hamilton,snow_or_yard_assistance,row,prog_hamilton_snow_clearing_subsidy;prog_flamborough_snow_angels,https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/snow-clearing-subsidy,2026-08-20,"SHIP-WITH-ROW for the second id (proposed). The City subsidy: two instalments of $225 = $450, the second requiring a completed City Snow Removal Expense log; intake November 1 - March 31 or until capacity; ALL of Hamilton resident + own and live in the home over winter + unable to remove your own snow AND no other adult in the home physically able + 65 and/or a PHYSICAL disability + household income below the LIM (its page publishes the $31,317 table, mod 2026-07-02). Proof under 65: CPP-D statement, DTC, or ODSP. Purpose is compliance with the Sidewalk Snow Clearing By-law, 'not to be used for whole driveway snow clearing'. 905-546-2590. ** THE MUTUAL EXCLUSION, QUOTED ON BOTH ROWS AND WRITTEN AS ONE program_interactions ROW COVERING BOTH DIRECTIONS: Flamborough Connects' Snow Angels eligibility says 'Not be receiving the City of Hamilton Snow Clearing Subsidy'. A FAMILY CANNOT HOLD BOTH. ** The sweep's build instruction said a Waterdown caregiver 'should get both' -- exactly backwards, and acting on it would send a family to apply for two things that disqualify each other. The honest answer is a choice: $450 cash from the City, or free volunteer labour from Flamborough Connects, which for a household that cannot find or manage a contractor may be worth more than the money. Snow Angels is WATERDOWN ONLY, uses 'identify as a person with a disability' (not 'physical'), and publishes a FIFTH Hamilton income threshold ($40,000 individual / $50,000 couple) matching none of the City's tables."
```

## Transit

**9. `specialized_transit` — row exists; a new operational policy is live.**
```
hamilton,specialized_transit,row,prog_hamilton_ats_darts,https://www.hamilton.ca/home-neighbourhood/darts-accessible-transit,2026-08-20,"ATS (the City) determines eligibility; DARTS is the CONTRACTOR that operates the service -- the split families get wrong. Verbatim: 'Eligibility for ATS is considered on a case-by-case basis. It is not based on a particular disability or income level.' Up to 14 calendar days to determine; Part 2 completed by a Physician, NP, RN, Chiropractor, Physiotherapist, OT or regulated MSW; categories Unconditional / Conditional / Seasonal with a published appeal route. ATS Customer Service 905-529-1212 press 1. A DEPTH-EDIT ships here: the new POINTS-BASED late-cancellation and no-show policy is LIVE and published (policy PW-TR-ATS-Y-002-001, page mod 2026-02-19) -- the sweep hedged it as a memo 'targeting Q3 2025' and that hedge is wrong. The full points table, appeal windows and a panel-composition change are in the 12-slide deck the sweep left unread. NOTE the carried row already held the case-by-case rule, the 14-day window and the professional list -- the sweep's C8 'correction' was refuted; this is depth only."
```

**10. `support_person_transit_card` — row exists, unchanged.**
```
hamilton,support_person_transit_card,row,prog_hsr_support_person,https://www.hamilton.ca/home-neighbourhood/hsr/riding-hsr,2026-08-20,"HSR Support Person ID Card. Distinct from BOTH the new Hidden Disabilities Sunflower programme (a lanyard/wristband, no fare effect, walk in to HSR Customer Service at Hamilton GO Centre, 36 Hunter St E, no proof of disability required) and from Fare Assist. All three ship as separate things; a family reading one page will not learn the other two exist."
```

**11. `low_income_transit_fare` — row exists; correction ships, and the detector has a false positive here.**
```
hamilton,low_income_transit_fare,row,prog_hsr_fare_assist,https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist,2026-08-20,"CORRECTION-EDIT ships with this line: the discount is 50%, not the 30% pilot our row carried, PERMANENT from 2026-01-01, and it APPLIES TO DARTS TRIPS -- 'The discount applies to both conventional and accessible transit.' Not valid on monthly or annual passes. Household-wide including a spouse and children 13-17; children 12 and under ride free with PRESTO. Income-tested, not disability-tested, but the income-source list names ODSP, CPP-Disability and WSIB explicitly. This row keeps ITS OWN published LIM table ($30,255 for 1 person, page mod 2026-05-25) -- it is the oldest of the four City pages and the lone outlier, ~3.5% below the other three, consistent with it still publishing the prior year's LIM. Do not normalise it to the $31,317 set. THE CITY'S OWN TYPO: its 6-person figure renders as '$74.109', a period not a comma -- ship $74,109 and record that the source is malformed; a phone-ledger line asks the City which vintage is authoritative. ** TWO SUSPENDED PROGRAMMES BELONG IN THIS CELL'S ANSWER, phrased with the City's own word: the Temporary Transit Fare Special Program (personal mobility device / CNIB cardholders) and the Affordable Transit Pass (Ontario Works) were SUSPENDED effective 2026-01-01. ** The asymmetric consequence: a wheelchair, scooter or walker user or CNIB cardholder ABOVE the LIM lost their only fare concession -- the disability-status door was replaced by an income-tested one. NB the City uses both words on the same page (body prose 'suspended', FAQ answer 'will end'), so the critic's ruling is half-refuted: prefer 'suspended', and say the City is inconsistent rather than pretending it is not. ** DETECTOR FALSE POSITIVE: the symmetry audit also matches prog_hamilton_adult_dental_clinic on this cell; it is not a fare programme."
```

## Recreation

**12. `recreation_fee_subsidy` — row exists.**
```
hamilton,recreation_fee_subsidy,row,prog_hamilton_rap,https://www.hamilton.ca/people-programs/recreation-assistance-program,2026-08-20,"Recreation Assistance Program. Families with children under 18: free Family Participation Pass, free Family Skate Pass, 90% off City registered programs to $150/child, 50% off affiliated minor-sport house-league fees (max $100 baseball/soccer/lacrosse, $150 aquatics/hockey/skating/ringette), 65% off Camp Kidaca up to 15 days. Adults and seniors with no children choose ONE of four passes. Valid 12 months. 905-546-2424 ext. 4569 / recassistance@hamilton.ca, minimum two weeks to process. THE DOCUMENTATION SHORTCUT WORTH CARRYING: an ODSP or OW Drug Benefit Eligibility Card or My Benefits printout is accepted as proof of income ON ITS OWN -- no Notice of Assessment needed. Tax-software output is not accepted. ** RAP's own income table was NOT re-read in this verification pass (out of batch scope); the sweep asserts it matches Special Supports. Re-read the page before touching the table, and store whatever it publishes against ITS date -- see the no-normalisation rule in section 0. ** OPEN: whether Hamilton Challenger Sports counts as an 'affiliated' minor-sport league for the 50% discount is unsettled; do not promise it."
```

**13. `adapted_inclusive_recreation` — row exists; the sweep's seasonal fact is inverted today.**
```
hamilton,adapted_inclusive_recreation,row,prog_hamilton_adapted_inclusive_rec,https://www.hamilton.ca/people-programs/recreation/adapted-inclusive-programming,2026-08-20,"The 1:1 support route is WAITLIST-FIRST and MAILING-LIST-GATED, which is the mechanic families lose out on: 'You must add your child to the waitlist & submit all required paperwork in order for us to process your registration', a different waitlist per season, and the paperwork (Support Program Registration Form + Individual Accommodation Plan) is only sent to people already on the participant or agency email database -- join via inclusion@hamilton.ca. Support is free ('subsidized by the Recreation Division, at no additional cost to the family'; program fees still apply) and includes 'assistance with bathroom, changing and eating'. City-wide policy: participants 'are encouraged to bring their own assistive devices, service animal or support person at no additional charge'. ** SEASONAL FACT CORRECTED 2026-08-20: the sweep recorded '1:1 swim support suspended over the summer'. The OPPOSITE is true today -- the Fall newsletter went out 2026-08-12 and the Fall Support Staff Request Waitlist OPENED 2026-08-17 (course code 59552). Phrase seasonal facts with the window, never as a standing state."
```

**14. `camp_subsidy` — row exists; the calendar is the whole answer.**
```
hamilton,camp_subsidy,row,prog_hamilton_camp_kidaca_support,https://www.hamilton.ca/people-programs/recreation/camps,2026-08-20,"THE SEASONAL CALENDAR IS WHAT FAMILIES GET WRONG, and it is worth more than the subsidy detail. Camp Kidaca 2026/27 PA Day, Winter and March Break registration opens 2026-09-16 and 2026-09-17 at 8am (programmes viewable from 2026-08-18) -- BUT the 1:1 INCLUSION-SUPPORT WAITLIST FOR THE FOLLOWING SUMMER OPENS THE PRECEDING JANUARY. A parent who waits for camp registration has already missed it. Streams: Camp Kidaca, Camp Kidaca Preschool, Camp Kidaca Lite (some dates HWCDSB-only). RAP gives 65% off up to 15 days. Also in this cell: Teen Connections (13-21) at Westmount and Bernie, which the sweep could not evidence (no eligibility prose, no published cost) and which sits on the backlog."
```

## Health and personal support

**15. `public_health_dental` — row exists; the correction is right in direction and wrong in reason.**
```
hamilton,public_health_dental,row,prog_hamilton_adult_dental_clinic;prog_hamilton_discretionary_emergency_dental;prog_hamilton_discretionary_denture,https://www.hamilton.ca/people-programs/public-health/dental-health,2026-08-20,"SHIP-WITH-ROW for the second and third ids (proposed). Eligibility is defined BY EXCLUSION: 'For low-income adults who do not receive coverage through Special Supports and who do not have dental insurance, the Public Health Services Dental Clinics provide free dental services...'. Application by form to fax 905-546-2649 or the Robert Thomson Building, 110 King St W 3rd Floor L8P 3S6; booking 905-546-2424 ext. 3789; the clinics are fragrance/scent-free. ** THE CORRECTION, AND IT IS A CAUTIONARY TALE IN THREE STAGES: the sweep's C6 said our 'single-clinic' row was incomplete and sites should be ADDED. The row actually says '3 clinics (Downtown / Mountain / East End)' and the City's page lists TWO, so the critic inverted it to 'remove the East End phantom'. VERIFIED 2026-08-20: the critic was right in direction and WRONG IN REASON -- the East End clinic is OPEN, at 247 Centennial Parkway N Unit 8, and serves the 65+ OSDCP stream ONLY. So the under-65 row correctly names two clinics, and A BUILDER MUST NOT DELETE A LIVE ADDRESS. ** Separate walk-in Emergency Dental Service (arrive 08:30, triaged by severity; Mountain Mon-Tue, Downtown Wed-Fri, plus a Seniors Bus at Dominic Agostino Riverdale the last Wednesday monthly) has no disability eligibility prose and ships as DEPTH on the clinic row, not a standalone. Two DISCRETIONARY dental rows do ship: Adult Emergency Dental Treatment and Dentures. NOTE this page is edited often -- its Date modified moved from 2026-04-23 to 2026-07-21 between the critic's read and this one."
```

**16. `homemaking_support` — the detector's fill is the wrong programme.**
```
hamilton,homemaking_support,row,prog_ableliving_homemaking,https://ableliving.ca/,2026-08-20,"SHIP-WITH-ROW (proposed id). ** THE DETECTOR FILLS THIS CELL WITH prog_hamilton_home_management, AND THAT IS THE WRONG PROGRAMME. ** Home Management is a SHORT-TERM LIFE-SKILLS TEACHING programme -- its own words: 'It is a short-term life skills program that works with people who have the capacity and ability to perform the tasks independently.' It teaches budgeting, routines, system navigation and time management; it does NOT do housework or personal care, and the capacity requirement excludes much of our population. It also uses a different, LOWER, after-tax income table from every other City programme (1 -> $24,600 ... 7+ -> $65,101, page mod 2026-03-18) which is labelled only 'Income (after taxes)' and never says LIM. Keep Home Management as its own row, correctly described. HAMILTON'S ACTUAL HOMEMAKING ANSWER is AbleLiving Services Hamilton's Homemaking Program, with VON's home-support lines beside it. NOTE the sweep's C4 claimed Home Management was mis-slotted; the critic refuted that -- our row ALREADY flags the capacity requirement in diagnosis_gate_notes, and modelled it more carefully than the correction stated. The cell was never an absence; the sweep looked at one programme instead of sideways at its own pool. Phone ledger H4 (hands-on vs teaching) stays open."
```

## Access and mobility

**17. `accessible_parking_municipal` — row exists; the municipal exemptions are worth real money.**
```
hamilton,accessible_parking_municipal,row,prog_hamilton_accessible_parking_permit;prog_hamilton_mto_parking_exemptions,https://www.hamilton.ca/home-neighbourhood/parking,2026-08-20,"SHIP-WITH-ROW for the second id (proposed). The PERMIT is provincial (ServiceOntario) and out of scope; the municipal payment and time-limit EXEMPTIONS have real cash value and are a separate thing from the carried reserved on-street permit. Ship both."
```

## Intake and routing bodies

**18. `dso_office` — row exists.**
```
hamilton,dso_office,row,loc_dsohnr,https://www.dsohnr.ca/,2026-08-20,"Developmental Services Ontario Hamilton Niagara Region. A DEPTH-EDIT ships with this line: dsohnr.ca's own contact page confirms 905-297-5604 as DSOHNR's HAMILTON DIRECT LINE, alongside the 1-877-376-4674 regional number. Adults' respite route since respiteservices.com died: DSO 1-877-376-4674."
```

**19. `passport_agency` — row exists; the comparison families cannot make is the finding.**
```
hamilton,passport_agency,row,loc_passport_hn,https://www.passporthn.ca/,2026-08-20,"Passport Hamilton Niagara administers Passport locally. THE UNCARRIED LAYER: Hamilton has at least THREE Passport/SSAH fund managers a family can choose between -- Community Living Hamilton (905-528-0281), S.A.I.L. Special Needs Services and Beth Tikvah Foundation of Hamilton (905-523-0411 ext. 308) -- and their FEES are not published by any of them. Two phone calls would make Layer 1 the only place a Hamilton family can compare the three. Phone-ledger items are open on all three."
```

**20. `childrens_treatment_centre` — row exists.**
```
hamilton,childrens_treatment_centre,row,loc_rjchc,https://www.hamiltonhealthsciences.ca/ron-joyce-childrens-health-centre/,2026-08-20,"Ron Joyce Children's Health Centre (Hamilton Health Sciences / McMaster Children's Hospital) is Hamilton's CTC. This pass ships SEVEN programme rows underneath it -- School Based Rehabilitation Services, the Technology Access Clinic (the ADP communication-aids authorizer), the Children's Developmental Rehabilitation Program, the Infant-Parent Program (Hamilton's Infant and Child Development Program), HHS Audiology (a regional diagnostic centre), the Adult Complex Wheelchair and Seating Clinic, and the SmartStart Hub -- plus two DEPTH-EDITs on this row: the Early Words/RJCHC routing rule and the four ADP device-category registrations."
```

**21. `oh_athome_branch` — row exists; the highest-severity single-field error in the sweep ships here.**
```
hamilton,oh_athome_branch,row,loc_oh_athome_hnhb,https://ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant/,2026-08-20,"** CORRECTION-EDIT SHIPS WITH THIS LINE, AND IT IS THE HIGHEST-SEVERITY SINGLE-FIELD ERROR IN THE WHOLE SWEEP. ** Our row carries 1-866-790-4642. On the live HNHB page that number appears exactly once, under 'Compliments and Concerns... Attention - Manager, Patient Relations'. IT IS THE COMPLAINTS DESK. Intake is 1-833-515-1234: 'To contact Ontario Health atHome, seven (7) days a week, 365 days a year call 1-833-515-1234. This service will automatically direct your call to the nearest office from your calling location.' Corroborated on three separate pages. The reason this matters more than a dead link: THE WRONG NUMBER IS LIVE, so no link check or freshness signal will ever flag it, and a caregiver dials it at the worst possible moment. This row is SHARED WITH HALTON (the HNHB boundary splits Halton -- Burlington is HNHB, Oakville/Milton/Halton Hills are Mississauga Halton), so the fix lands in both areas at once."
```

**22. `smartstart_or_child_access` — SHIP-WITH-ROW. The detector's ten matches are all noise.**
```
hamilton,smartstart_or_child_access,row,prog_hamilton_smartstart_hub,https://www.hamiltonhealthsciences.ca/,2026-08-20,"SHIP-WITH-ROW (proposed id). Hamilton's SmartStart Hub sits with the HHS Developmental Rehabilitation Program at Ron Joyce Children's Health Centre -- the designated front door for ANY developmental concern, self-designated on its own page against the provincial programme it points to on ontario.ca. ** THE SYMMETRY AUDIT REPORTS THIS CELL AS FILLED BY TEN ROWS AND EVERY ONE OF THEM IS A KEYWORD FALSE POSITIVE ** (Contact Hamilton, DSOHNR, Passport HN, OH atHome, CLH, YWCA, Karis, Bethesda, Lynwood Charlton, Special Olympics all match on generic access/start wording). A cell can be filled by noise; the audit only judges whether anybody looked. Contact Hamilton (905-570-8888) remains the children's/developmental single front door and the child/youth respite route -- the two are complementary, not duplicates."
```

**23. `community_info_211` — the one audit-flagged cell. SHIP-WITH-ROW, TWO heads.**
```
hamilton,community_info_211,row,loc_hpl_red_book;loc_211_central_south,https://redbook.hpl.ca/,2026-08-20,"SHIP-WITH-ROW, BOTH ids (proposed). This was Hamilton's ONE undispositioned cell and it has TWO heads that name each other. (1) THE DIRECTORY is the Red Book of Community Information, operated by HAMILTON PUBLIC LIBRARY (redbook.hpl.ca, redbook@hpl.ca), on Drupal 8/Pantheon -- NOT OpenCIOC and NOT the Findhelp stack, so both platform guesses in the shared brief were wrong for Hamilton. Successor to Information Hamilton, which served the city from 1970 and wound down in early 2019. No United Way dependency. Mirror last modified 2026-08-17; 1,005 records carry a 2026 stamp; 333 of 1,563 records (21%) are disability-relevant. (2) THE PHONE HALF is 211 Central South: 2-1-1, or 905-682-6611 / 1-800-263-3695, 24/7/365, 150+ languages, catchment 'Niagara, Hamilton, Haldimand-Norfolk, Brantford-Brant, Guelph-Wellington, Halton and Waterloo Regions'. ** SHIP THE PHONE ROUTE, NOT THE SITE: 211centralsouth.ca's newest page modified is 2023-05-15, so it fails first-party currency, and the INCommunities operator attribution must be STRIPPED -- incommunities.ca is a casino squat, 211centralsouth.ca never names INCommunities, and the CIOC record is a fake 200. ** ⚠ 211central.ca -- the instance Toronto's build shipped as loc_findhelp_211_central -- serves Toronto, Durham, Peel and York and NOT Hamilton; hamilton.211centralsouth.ca is NXDOMAIN. A single 'call 211' answer is fine; a single DIRECTORY answer is wrong. ** BOUNDED, NOT UNKNOWN: HPL's 2018 announcement said 'more than 4,000 records' and the open-data export holds 1,563, and Rygiel Supports is in the live index (node/36466) and absent from the export -- so THE EXPORT IS A SUBSET and an absence measured only against it is not a verified absence. Phone ledger H1. ** NEVER CITE informationhamilton.ca: as of 2026-08-20 it is no longer a dormant 403 but a LIVE GAMBLING-AFFILIATE SITE, domain re-registered 2025-06-18. A 200 from that host is a red flag, not a source."
```

**24. `cmsm_social_services_office` — the detector's two hits are both false positives.**
```
hamilton,cmsm_social_services_office,row,,https://www.hamilton.ca/people-programs/financial-stability-supports,2026-08-20,"Hamilton is SINGLE-TIER: the City of Hamilton is both the municipality and the CMSM, so there is no separate regional social-services body to carry. ** THE SYMMETRY AUDIT SHOWS THIS CELL FILLED BY loc_banyan AND loc_hamilton_legal_clinic, AND BOTH ARE KEYWORD FALSE POSITIVES ** -- neither is the City's social-services office. The office layer ships as VERIFIED CONTACT FIELDS ACROSS THE EXISTING HAMILTON ROWS rather than as a standalone resource row: Housing Services 350 King St E Suite 110 / 905-546-4800; Special Supports 905-546-2590; Access to Housing 905-546-2424 ext. 3708; child care subsidy 905-546-4870; Recreation Assistance ext. 4569; Home Management ext. 4804; Housing Loans Officer ext. 2758; property tax 905-546-2489. Every address and number was re-read from a page loaded 2026-08-20. If a later pass decides the office deserves its own row, this line is where that decision gets recorded."
```

## Advocacy, legal, and providers

**25. `community_legal_clinic` — row exists.**
```
hamilton,community_legal_clinic,row,loc_hamilton_legal_clinic,https://www.hamiltonjustice.ca/,2026-08-20,"Hamilton Community Legal Clinic. Also carried for Hamilton: Disability Justice Network of Ontario (loc_djno) as the advocacy body. NB loc_hamilton_legal_clinic is one of the two rows the symmetry detector wrongly counts as filling cmsm_social_services_office."
```

**26. `developmental_services_agency` — filled; three PREREQUISITE provider rows ship first.**
```
hamilton,developmental_services_agency,row,loc_community_living_hamilton,https://www.communitylivinghamilton.com/,2026-08-20,"Filled several times over -- CLH, YWCA Hamilton Developmental Services, Karis, Bethesda, Contact Hamilton, DSOHNR, St. Joseph's Dual Diagnosis. ** THE BUILD SEQUENCING RULING THAT MUST NOT BE MISSED: THREE PROVIDER ROWS ARE PREREQUISITES, NOT EXTRAS. ** Twelve of this pass's new programme rows point at organisations Layer 1 cannot currently describe -- loc_ableliving_services (blocks four AbleLiving programme rows), loc_von_hamilton (blocks four VON rows; VON Hamilton is ENTIRELY absent from Layer 1) and loc_capability_support_services (blocks one). Build those three first or the programme rows hang off names the answer cannot explain. ** CLH's own programme layer ships as six rows plus the Special Needs Resourcing depth: Children's Inclusion Services (the CMSM's Special Needs Resourcing contract -- and the mechanic corrects a near-universal parental assumption, it assigns AN INCLUSION FACILITATOR TO THE WHOLE CLASSROOM, NOT A 1:1 AIDE), Passport & SSAH fund management, adult and child/youth respite, In The Know & On The Go, Dragonfly Adventures, Employment Access + Transitional Employment. ** METHOD FACT WORTH KEEPING: the City does not publish who holds its Special Needs Resourcing contract -- the CONTRACT HOLDER advertises it. Six City pages read in a browser produced 'not published'; one snowball hop produced the answer. The City's publishing gap is real; the absence conclusion was not. ** SCOPE NOTE: MyCommunityHub carries ZERO purchasable Hamilton listings (full API enumeration -- 38 agencies, 1,135 programmes, cityIds=99 -> totalCount 0), but that is an absence of LISTINGS, not of Hamilton's fee-for-service DS layer, which this pool proves rich."
```

**27. `respite_provider` — filled, but the shared registry is DEAD and the note has to say so.**
```
hamilton,respite_provider,row,loc_rygiel_supports,https://respiteservices.com/index.html,2026-08-20,"** THE SHARED RESPITE REGISTRY IS DEAD FOR HAMILTON AND THE ROW MUST SAY SO. ** respiteservices.com: 'effective April 1, 2025, this site no longer operational.' supportyourway.ca fails TLS for five independent clients and renders an error page in a real browser, while plain http:// returns 302 -- so the host is up and only TLS is broken. THAT IS A GENUINE SERVER FAILURE, NOT THE USUAL BOT-BLOCK FALSE NEGATIVE, and it is the distinction the runbook exists to make. NEVER STORE A supportyourway.ca URL. A DEPTH-EDIT on loc_rygiel_supports ships with this line. ** HAMILTON'S FUNDED DOORS SURVIVE and are the answer: adults -> DSO 1-877-376-4674; children and youth -> Contact Hamilton 905-570-8888; purchasable -> Community Living Hamilton 905-528-0281. ** This pass adds the purchasable layer as rows: CLH adult and child/youth respite, Mishka Twilight Connections, VON in-home adult respite and overnight/weekend respite, Lynwood Charlton's Forest Avenue youth DUAL-DIAGNOSIS out-of-home respite, and Extend-A-Family's Buddy Program (free 1:1 with an explicit respite hook). S.A.I.L. ships as a provider row with its funded-vs-private status flagged. ** CONTRAST: Toronto's equivalent cell is a verified absence with NO surviving host -- Halton, Hamilton, Peel, Simcoe, York and Durham all still have doors, so 'use the respite registry' is wrong in Toronto specifically and 'the registry is gone' is wrong in Hamilton."
```

**28. `family_hub` — filled and unflagged; a correction ships with it.**
```
hamilton,family_hub,row,loc_extend_a_family,https://www.hamiltonextendafamily.ca/,2026-08-20,"Hamilton & District Extend-A-Family is the disability-specific family hub (the universal one is the EarlyON network, which carries no disability eligibility prose and sits on the backlog). Empty in the detector and never flagged, because the k=4 threshold hides cells filled in fewer than four covered areas. A CORRECTION-EDIT ships with this line: our row's 'NOT an adult service' is WRONG -- the Buddy Program includes adults, and it carries an explicit respite hook, so it also belongs in the respite_provider answer. ⚠ LIVE-FAILURE FACT to fix while in the row: Extend-A-Family still publishes a dead link to the Special Needs Resource Centre (Hamilton), which is GONE -- HTTP 410 from WordPress.com, which returns 410 specifically for a DELETED blog, a positive statement of removal, corroborated by Wayback captures ending 2024-04-09."
```

## Facts that are not cells, and where they went instead

Five of the sweep's verified absences do not map to a grid cell. They are not lost — each is carried
in the note of the cell it bears on, because an absence a family can act on is an answer:

| absence | method | where it ships |
|---|---|---|
| The City of Hamilton has **no services-for-people-with-disabilities index** | browser read of the whole accessibility subtree (mod 2023-06-14) — it holds the Multi-Year Accessibility Plan, policies, a feedback form, Barrier-Free Guidelines and a committee link, **not one service** | a routing fact, not a row. ⚠ **Cross-jurisdiction asymmetry to encode: Toronto's equivalent page is a curated programme index and was that sweep's most productive page. "Check your city's accessibility page" is good advice in Toronto and useless in Hamilton**, where programmes live in silos |
| **Hamilton Police runs no vulnerable person registry** | three legs — the service's own site and community-programme list; a targeted search returning Halton's and Peterborough's but not Hamilton's; and `vulnerablepersonsregistry.ca` publishing a coverage area that excludes Hamilton | what exists instead is **MedicAlert Connect Protect**, which ships as depth on Special Supports. ⚠ The Paramedic Service's Medical Emergency Information Program is **NOT** a vulnerable persons registry — both sources say so, and conflating them would be worse than omitting it |
| **No separate Hamilton ADP office** | whole-table read of the ontario.ca ADP parent and all 12 device child pages; the only published address is 5700 Yonge Street, Toronto | the local layer is authorizers and vendors — which ship as rows (Technology Access Clinic, St. Joseph's Hearing Aid Clinic, the HHS device categories) |
| **MyCommunityHub carries no purchasable Hamilton listings** | full API enumeration plus browser network capture | scoped into the `developmental_services_agency` note above, because the absence is of *listings*, not of the fee-for-service layer |
| **Special Needs Resource Centre (Hamilton) is gone** | HTTP **410 GONE** — WordPress.com returns 410 specifically for a *deleted* blog, a positive statement of removal — plus Wayback captures ending 2024-04-09 | the `family_hub` note, because Extend-A-Family still publishes the dead link |

And one that is **deliberately not claimed**: `earlywords.ca`. The sweep recorded two independent
transport-level failures with no HTTP status at all; today it is a **live 302 to `ascy.ca`**. Right
instruction, wrong reason — do not store the domain, but do not record it as dead either. The
programme is live and ASCY's own page publishes its address, two phones, a fax and an email.

---

# §S. Summary — what the build should take from this

## Verdict counts

Each batch's own table, as its verifier reported it. Item counts and *row* counts differ, because
several items carry a secondary verdict (a programme that also needs a provider row, a build that
also corrects a carried row).

| batch | items | BUILD-PROGRAM | BUILD-RESOURCE | DEPTH-EDIT | CORRECTION-EDIT | REJECT | PHONE | BACKLOG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| §A municipal / CMSM | 43 | 19 | 3 | 9 | 6 | 3 | 3 | 0 |
| §B provincial-local / health | 38 | 21 | 9 | 2 | 3 | 1 | 2 | 0 |
| §C providers / DS agencies | 39 | 25 | 8 | 4 | 1 | 1 | 0 | 1 |
| §D conditions / sensory / rec / directories | 42 | 18 | 8 | 1 | 2 | 3 | 5 | 1 |
| **total** | **162** | **83** | **28** | **16** | **12** | **8** | **10** | **2** |

162 distinct items = 141 `SHIP` + 16 selected `NEEDS-VERIFICATION` + the late file's 6 blocks
(E3 and H254 are the same service, counted once). The column totals sum to 159 rather than 162
because three items resolve to a secondary verdict counted under another column — §D's HART Hub is
`REJECT` as a programme and `BUILD-RESOURCE` as its host agency, §C's Buddy Program is
`BUILD-PROGRAM` with a `CORRECTION-EDIT` rider, and §C's Heritage Green rejection produced an
unrequested `DEPTH-EDIT` worth more than the item was.

**Add three prerequisite provider rows that no candidate asked for** — `loc_ableliving_services`,
`loc_von_hamilton` and `loc_capability_support_services`. Twelve new programme rows point at
organisations Layer 1 cannot currently describe, and **VON Hamilton is entirely absent from Layer 1**.
Build those three first.

## Movement rate — **43%, against the ~25% this wave expects**

| batch | moved | of | rate |
|---|---:|---:|---|
| §A | 21 | 43 | 49% (58% counting build-instruction changes) |
| §B | 8 | 38 | 21% |
| §C | 18 | 39 | 46% |
| §D | 22 | 42 | 52% |
| **total** | **69** | **162** | **43%** |

Nearly double the measured expectation, and the shape is consistent: **the sweep's dispositions were
right about *what exists* and wrong about *what it is*.** Very little was hallucinated; a great deal
was mis-modelled — a programme where a depth-edit was needed, an organisation where a programme was
claimed, a fact attributed to the City that belonged to a newspaper.

### The seven movements a builder most needs to know

1. **`H273` Text with 911 — the pool's version would have told a family to do the one thing that does
   not work.** Hamilton Police's own page, never loaded by the sweep: *"A text sent to the digits
   9-1-1 will **not** be delivered to emergency services."* You **call**, and the operator texts back.
2. **`H049` Snow Angels — the build instruction was backwards** (§0). "A Waterdown caregiver should
   get both" against an eligibility line reading *"Not be receiving the City of Hamilton Snow
   Clearing Subsidy"*.
3. **`H248` dental — right direction, wrong reason.** The East End clinic is **open**, at 247
   Centennial Parkway N Unit 8, serving the **65+ OSDCP stream only**. The under-65 row correctly
   names two clinics — but a builder acting on "remove the phantom" would have **deleted a live
   address**.
4. **`H247` Special Supports — our row was carrying Fare Assist's income table**, the reverse of what
   the critic guessed (§0).
5. **`H126`/`H251` Ontario Health atHome — the carried number is the complaints desk.** Intake is
   **1-833-515-1234**. The row is shared with Halton, so the fix lands in two areas at once.
6. **`H055` adapted recreation — the seasonal fact is inverted today.** The sweep said 1:1 swim
   support is suspended over the summer; the Fall waitlist **opened 2026-08-17**.
7. **`H242` Epilepsy South Central Ontario — the conflict is resolved in favour of the late file.**
   See below.

## The reconciled conflict: Epilepsy South Central Ontario

Finder 10 called it **PHONE** (no dated 2025/26 artifact). The late file `10_sub_a_conditions.md`
hardened it. **Ruling: `BUILD-RESOURCE`, flagged regional-not-sited.**

The evidence that decided it is not a tie-break between the two files — it is a **third leg neither
had**: ESCO's **WordPress REST API** supplies **first-party post timestamps to 2026-06-01**. That
retires the dated-currency objection at its root, because the objection rested on the site's
**"© 2022" footer**, which is a stale template literal, not a statement about the organisation.
**A copyright footer is not a dated artifact in either direction** — the same lesson `uwhh.ca` taught
from the opposite side, where a "© 2024" footer sat on an organisation that had merged away.

Ship it with two constraints, both load-bearing:

- **Store the catchment, never an address.** Quoted twice on its own site: *"Epilepsy South Central
  Ontario serves approximately 40,000 people living with epilepsy in Halton, Peel, **Hamilton**,
  Brantford, Haldimand/Norfolk, Kitchener/Waterloo, Guelph, Cambridge, and surrounding areas."*
  There is **no Hamilton street address** — the offices are Mississauga and a K-W/Guelph line — but
  there **is** a published dedicated Hamilton phone line, **289-639-8393**.
- **It is the only epilepsy body a Hamilton resident is routed to.** Hamilton's own community-
  information index carries **zero** epilepsy records — a complete regex enumeration of all 1,563
  grouped Red Book records, not a capped search. So no local directory backs this either way, and
  omitting it would leave the condition unanswered.

Succession is established from its own side: ESCO's search API surfaces the post *"Epilepsy Halton
Peel Hamilton has changed its name to Epilepsy South Central Ontario"* — it is the successor to the
Hamilton-named agency.

## The United Way repoint

Disk is clean: **`data/` and `notes/provincial_funder_register.md` both carry zero `uwhh.ca`
references as of 2026-08-20** — a timestamped negative, not an assumption. The merger now also has a
**first-party** leg on `uwgh.ca`, so it no longer depends on the Halton CIOC record (which timed out
twice today, recorded as not-loaded).

One live reference was found and **has already been repointed by the coordinator**:
`notes/dossiers/halton.md` pointed at `uwhh.ca` — the legacy brand, on separate infrastructure —
inside the 2026-08-19 correction that was itself about the merger. **Every spec in this file cites
`uwgh.ca` only.**

The trap is still the reusable part: `uwhh.ca` is **live**, carries **no merger notice**, is branded
"© 2024" and advertises a **future-dated event**. Every automated freshness signal reads healthy.
**A surviving website is not evidence that the organisation behind it still exists under that name** —
and a stored URL that never breaks is the worst failure shape, because nothing will ever flag it.

## Two structural findings that outlive Hamilton

**1. Community Health Centres are a category-wide hole.** `data/local_resources.csv` carries **zero
Community Health Centres, in any area, as of 2026-08-20**. This surfaced from Hamilton Urban Core,
but it is not a Hamilton gap — it wants a `layer1-census` pass, not one-off rows.

**2. The coverage audit's silence is not evidence.** Running the detector against Hamilton exposed
**three cells filled entirely by keyword false positives** and **two silent holes**, none of which
the audit reports, because its k=4 threshold hides any cell filled in fewer than four covered areas
(§G). The grid judges whether anybody looked; it does not judge whether what they found is the thing.

## What the build does, in order

1. **Three prerequisite provider rows** — AbleLiving, VON Hamilton, Capability Support Services.
2. **The corrections**, each with both sides quoted: the Ontario Health atHome intake number, the
   Special Supports income table, the property-tax fee and threshold, Fare Assist's 50%, the dental
   clinic streams, the two school-board re-anchors, and the Extend-A-Family adult-service line.
3. **The new rows** — 83 programmes and 28 resources, plus the four extra CMHA programme rows.
4. **The interaction rows**, starting with the Snow Angels / Snow Clearing Subsidy mutual exclusion,
   written once and carried in both directions.
5. **The grid lines** (§G) — row-backed ones in the same commit as their rows.
6. **The phone-ledger lines** — the three PHONE register items, the ten PHONE verdicts from this
   pass, and the new LIM-vintage question to the City.

---

# §P. PHONE — the three register items stay PHONE

None of these was talked into a row. Each is one call.

| id | item | the exact question | number |
|---|---|---|---|
| `H080` | Xperience Annex Youth Navigator | Which age band is right, **14–29** or **16–29** — the City's own two pages disagree — and does the navigator actually serve youth with disabilities? The eligibility prose names only stress, goal-setting and self-esteem. | **905-973-5636** (Erin Goetz, Youth Navigator) |
| `H216` | School Advocacy Hamilton | Is the organisation operating? The 503/403 pair would normally read as bot-blocking; **only the browser distinguished a real server failure.** Do not store the URL until the body is confirmed live. | see §D entry — number to be taken from the body's own listing |
| **new** | **City of Hamilton — which LIM vintage is authoritative?** (opened by §0 Dispute 1) | Four City pages publish LIM tables and **three agree on $31,317 while Fare Assist alone publishes $30,255**; the Housing Emergency Fund page cites the **2022** LIM in prose above a table headed **2023** LIM. Which vintage is current for each programme, and when does Fare Assist update? ⚠ **Also flag their typo**: the Fare Assist 6-person figure renders as `$74.109` — a period, not a comma. | Special Supports **905-546-2590** · HSR Customer Service **905-528-4200** |
| `H224` | Red Book of Community Information — export completeness | Does the live index hold ~4,000 records (HPL's 2018 figure) against the export's 1,563? Rygiel Supports is in the live index (`node/36466`) and absent from the export, and legacy `…/redbook/record/HAM####` URLs still serve. **This decides whether an absence measured against the export counts as a verified absence at all.** | **redbook@hpl.ca** · 211 |

**Ten further items took a `PHONE` verdict during verification** — §A's H259, H262 and H272; §B's
H111 and H235; §D's H173, H194, H196, E5 and E6 — each with its number and its exact question in
its own entry, plus §C's ranked rider list (the Access to Housing household-type question first,
because 145 units of Indwell supportive housing turn on the answer). Those are build-session ledger
lines, not register items, and they are counted in §S rather than here.

`H080` and `H224` are already open on the ledger as **H2** and **H1** (`notes/phone_ledger.md`,
Hamilton block, 2026-08-19). **`H216` needs a new ledger line** — the build session should add it.
Ledger items **H3** (the City's public name for special-needs resourcing) and **H4** (Home Management
hands-on vs teaching) are unchanged by this pass except as noted in §A and §C.

---

# §L. Declared backlog — 37 `NEEDS-VERIFICATION` candidates not verified in this pass

**This is a declaration, not a silence.** Each of these is a real lead recorded with evidence in
`hamilton_pool.csv`. None of them leaves a coverage cell or a dossier headline unbacked, which is the
rule that selected the 16 that *were* verified. They are cheap to settle later because the register
already holds the URL and the reason.

| id | candidate | why it is backlog, not a row |
|---|---|---|
| `H005` | Trans-Cab (shared-ride taxi extension into Glanbrook and Stoney Creek) | Meets five of six tests; fails only dated evidence of operation. One page re-read converts it. `specialized_transit` is already filled by `prog_hamilton_ats_darts` |
| `H007` | HSR myRide expansion + the voluntary co-mingled option | Future-dated. Today myRide runs only in the Waterdown zone |
| `H013` | Accessible Taxi Financial Incentive Program | Collapsing, not ended (~45 accessible taxis pre-pandemic → ~12 at Dec 2025). Belongs as a caveat on Taxi Scrip, not a row |
| `H017` | Compassionate Appeal (property tax reduction) | Eligibility names "extreme sickness", not disability — an undefined discretionary test decided by a third-party tribunal |
| `H033` | Gwen Lee Supportive Housing Community Program | Quoted disability eligibility and a current dated page, but **no verifiable contact and no published intake route** — two tests fail |
| `H050` | Snow Angels Canada | Named by the City alongside its subsidy but never loaded; no eligibility, ages or cost |
| `H051` | Stoney Creek Seniors Outreach | The org itself is verified in §A as `H272`; this narrower record is likely 65+-only and out of population |
| `H057` | Teen Connections (13–21) | No eligibility prose, no published cost. One email to `inclusion@hamilton.ca` settles it |
| `H059` | The Centre: Youth Recreation | A general youth brand with no eligibility prose; its value is per-site accessibility ratings, which is depth on recreation rows |
| `H062` | Red Hill Family Centre | The failure shape in miniature — a title and a philosophy statement implying our population, no eligibility prose |
| `H063` | EarlyON "Ask A Professional" specialist sessions | **Sources disagree and the conflict is recorded rather than resolved** — finder 03 said SHIP, finders 01 and 04 capped it. `family_hub` is filled by `loc_extend_a_family` |
| `H065` | Niwasa Kendaaswin Teg / Kanetskare EarlyON | Indigenous-led EarlyON hosts; Niwasa also runs SLP/Resource Consultant sessions. Real, unevidenced to the bar |
| `H066` | "ON y va" francophone EarlyON (CSCHN) | Cross-references the CSCHN org row verified in §B |
| `H067` | BGC Hamilton-Halton (EarlyON operator) | Multi-site operator, no eligibility prose, no first-party fetch |
| `H068` | Special Needs Resourcing not published by the City | **Deliberately not dispositioned as an absence** (runbook v1.9 — a not-found is not a verified absence). The substantive question is answered from the other side by `H208` in §C: Community Living Hamilton holds the contract. The City's publishing gap stands as a real failure |
| `H070` | Mental Health Street Outreach Program | Quoted in-population eligibility and a live phone, but the page is four years stale — currency genuinely fails |
| `H071` | ConnexOntario | A lead, not a record. The two bodies named beside it (COAST, Barrett Centre) are both verified in §B |
| `H072` | Healthy Babies Healthy Children — Hamilton delivery | No eligibility prose; the in-scope claim rests on developmental screening alone |
| `H074` | Medical Emergency Information Program (Paramedic Service) | No eligibility prose, no contact. ⚠ **This is NOT a vulnerable persons registry** — both sources say so, and conflating them would be worse than omitting it |
| `H081` | Hamilton youth-services index (YSAN, Child and Youth Network) | Names carried forward so a later sweep does not re-derive them |
| `H115` | Canada Disability Benefit outreach (Hamilton Roundtable for Poverty Reduction) | The highest-leverage remaining lead — the CDB is the newest thing our whole population is trying to claim — but outreach capacity is not a programme row. **Recommend it be the first item off this backlog** |
| `H140` | Goldie's Place Adult Day Program (Shalom Village) | OH atHome-gated; the age mix needs checking against the ≤65 bound |
| `H145` | Capability Support Services — Burlington/Hamilton/Dunnville Relay | Catchment-field vs name conflict unresolved |
| `H166` | Mental Health Rights Coalition | A consumer-run peer drop-in is a distinctive door; the dead website is the weak link |
| `H182` | Hamilton Aquatic Club "HAC Para Ready" | **Deliberately not upgraded** — the club's own description does not survive the title |
| `H183` | Flamborough Dundas Soccer Club "Sport & Active Lifestyles" | Flagged, not claimed |
| `H187` | Centre for Diverse Learners | Precise neurodiversity eligibility, but the "no fee" field looks wrong and a paid tutoring business is out of scope |
| `H201` | Hamilton FASD Collaborative | Hamilton carries no FASD entity, but `H197` (HRIC FASD and Nutrition) ships in §D and covers the cell-level need |
| `H203` | FASD Diagnostic and Assessment Service (De dwa da dehs nye>s × MCH) | A named diagnostic route at the Indigenous × disability intersection; currency is the only weakness. **Second off the backlog** |
| `H212` | Hamilton ACT Teams 1 and 2 (St. Joseph's) | The most intensive community mental-health service tier; not carried. Real, and a strong later add |
| `H213` | YWCA Hamilton — The Opportunities Program | A "self-disclosed disability" gate is unusually generous, but the page is gone |
| `H218` | Compass Community Health | A CHC earns a row only with a disability-specific stream; unexamined |
| `H226` | Connect Mental Health and Addiction Outpatient Programs | A live Red Book record absent from the export — and therefore also evidence for phone item `H224` |
| `H227` | Regional Rehabilitation Centre | Same shape as `H226`; squarely in population, so worth settling |
| `H228` | Ontario Aboriginal Housing Services | Indigenous-axis lead present in the live index, absent from the export |
| `H263` | Glanbrook Community Services — Foot Care Clinic | **The disability-keyword regex missed it and the manual read caught it** — "physical, mental, or financial limitations" contains no disability keyword. A standing argument for the full-service-list walk |
| `H277` | PAWS — Vet Care Subsidies | ODSP auto-qualification is an explicit in-scope pattern; the body's evidence is thin |

**Two backlog items are recommended first off the queue**: `H115` (Canada Disability Benefit
outreach) and `H203` (the FASD diagnostic route).
