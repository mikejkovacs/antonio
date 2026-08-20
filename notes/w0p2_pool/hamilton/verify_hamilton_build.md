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
| `NEEDS-VERIFICATION` | 53 | **16 verified** — those whose absence would leave a coverage cell or a dossier headline unbacked. **37 declared as backlog** (§B) |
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

<!-- BATCHES APPENDED BELOW -->

---

# §P. PHONE — the three register items stay PHONE

None of these was talked into a row. Each is one call.

| id | item | the exact question | number |
|---|---|---|---|
| `H080` | Xperience Annex Youth Navigator | Which age band is right, **14–29** or **16–29** — the City's own two pages disagree — and does the navigator actually serve youth with disabilities? The eligibility prose names only stress, goal-setting and self-esteem. | **905-973-5636** (Erin Goetz, Youth Navigator) |
| `H216` | School Advocacy Hamilton | Is the organisation operating? The 503/403 pair would normally read as bot-blocking; **only the browser distinguished a real server failure.** Do not store the URL until the body is confirmed live. | see §D entry — number to be taken from the body's own listing |
| **new** | **City of Hamilton — which LIM vintage is authoritative?** (opened by §0 Dispute 1) | Four City pages publish LIM tables and **three agree on $31,317 while Fare Assist alone publishes $30,255**; the Housing Emergency Fund page cites the **2022** LIM in prose above a table headed **2023** LIM. Which vintage is current for each programme, and when does Fare Assist update? ⚠ **Also flag their typo**: the Fare Assist 6-person figure renders as `$74.109` — a period, not a comma. | Special Supports **905-546-2590** · HSR Customer Service **905-528-4200** |
| `H224` | Red Book of Community Information — export completeness | Does the live index hold ~4,000 records (HPL's 2018 figure) against the export's 1,563? Rygiel Supports is in the live index (`node/36466`) and absent from the export, and legacy `…/redbook/record/HAM####` URLs still serve. **This decides whether an absence measured against the export counts as a verified absence at all.** | **redbook@hpl.ca** · 211 |

`H080` and `H224` are already open on the ledger as **H2** and **H1** (`notes/phone_ledger.md`,
Hamilton block, 2026-08-19). **`H216` needs a new ledger line** — the build session should add it.
Ledger items **H3** (the City's public name for special-needs resourcing) and **H4** (Home Management
hands-on vs teaching) are unchanged by this pass except as noted in §A and §C.

---

# §B. Declared backlog — 37 `NEEDS-VERIFICATION` candidates not verified in this pass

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
