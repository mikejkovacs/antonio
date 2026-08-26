# Ottawa — coverage-grid cell `rgi_additional_bedroom`

**Model: Opus (claude-opus-5).** 2026-08-26. Single-cell assignment: does Ottawa operate the
request-only RGI additional-bedroom entitlement, and on what terms.

## Bottom line

**FOUND — and it is stronger evidence than any of the three areas that surfaced it by accident.**
Ottawa publishes it **twice, on two independent first-party surfaces**: the **City of Ottawa** as
Service Manager (Service Manager Directive 25-01, with its criteria table at Appendix "A"), and
**The Social Housing Registry of Ottawa** as CWL Administrator (a dedicated 5-page
*Request for an Additional Bedroom Form — Disability or Medical Condition*, EN and FR, published
2025-11). Ottawa's sweep missed it; it was reachable from the Registry's own `/the-forms/` page,
which the sweep loaded for the RGI application and did not read to the bottom.

**The single most useful operational fact, and the one no other area's version of this cell has:
WHERE you apply depends on whether you are already housed.** Directive 25-01, Appendix "A",
verbatim:

> "Households in receipt of RGI assistance must apply for an additional bedroom with their current
> Housing Provider. Households not in receipt of RGI assistance must apply for an additional
> bedroom with the CWL Administrator."

Two different destinations, two different forms, same entitlement. A family on the waitlist mails
The Registry; a family already in an RGI unit goes to their landlord. Sending either to the other
wastes months of a wait measured in years.

---

## Candidate block (finder-brief format)

### Additional Bedroom for a Disability or Medical Condition — RGI housing, City of Ottawa

- **What it is:** A **request-only** entitlement to one more bedroom than household size alone
  would give you, in rent-geared-to-income housing, where it is *reasonably necessary* because of
  a disability or medical condition. It is never granted automatically. It affects both which
  waitlist you sit on and which units you may be offered.
- **Who runs it:** **City of Ottawa** (Service Manager, sets the rule) · decided by **The Social
  Housing Registry of Ottawa** for applicants on the Centralized Wait List, and by **your Housing
  Provider** if you already hold RGI.
- **Catchment:** City of Ottawa, city-wide. Ottawa is **single-tier** — no sub-city grain, one
  occupancy standard, one CWL.
- **Legal basis:** Directive 25-01 states its own authority: *Housing Services Act, 2011* ss. 42,
  43, 46, 48, 52 & 53; O. Reg. 367/11 ss. 32.2, 38, 42, 46, 47, 61; O. Reg. 316/19; Council report
  ACS2025-CSS-GEN-010 (2025-07-23). This is the local instrument the W1 finding said had to be
  read per service manager.

**The three disability grounds, in the Directive's own words** (Appendix "A" + p.5):

1. **Spousal** — "Spouses may be permitted an additional bedroom when it is reasonably necessary
   due to a disability or medical condition." ⚠ Explicitly **excluded**: "snoring, sleep apnea,
   frequent nocturnal urination, restless leg syndrome, and insomnia."
2. **Medical Equipment** — "reasonably necessary to store large equipment required due to a
   disability or medical condition." ⚠ Explicitly **does not normally qualify**: "continuous
   positive airway pressure (CPAP) machines, air-filtration systems, vaporizers, humidifiers,
   **walkers, wheelchairs, scooters**, massage tables, and exercise equipment." **This is the
   sharpest local variation in the cell so far and it cuts against the family** — the W1 finding
   cited Kingston, where "medical equipment such as a scooter can qualify on storage grounds."
   **In Ottawa a scooter is named on the exclusion list.** Do not carry the Kingston framing here.
3. **Caregiver** — a bedroom "to accommodate a caregiver that is required due to a disability or
   medical condition," defined as "individuals employed to provide full-time, overnight support
   services." The caregiver **cannot be a member of the household**, and a **formal written
   agreement** is required. The Directive names the funding routes: "funded privately by the RGI
   household or their family, or in some cases is funded by a community agency or government
   source such as the **Ministry of Children, Community and Social Services (MCCSS)**."

Two further non-disability grounds exist and are worth a sentence for completeness: **pregnancy**,
and **joint custody / access** where the child resides with the household ≥50% of the time.

**Evidence required** (Registry form, 2025-11, pp. 1 and 3): the applicant's own section, **plus**
a "Verification and declaration completed and signed by a licensed Health Care Professional"
**or**, for the caregiver ground, "an employment contract or notarized agreement." The form names
the six accepted professions: "Family doctor or other physician · Psychiatrist · Physiotherapist ·
Psychologist or Psychological Associate · **Occupational Therapist** · **Registered Nurse / Nurse
Practitioner**." The equipment section additionally asks whether "the patient and their living
conditions [have] been assessed by a licensed occupational therapist," whether the equipment is
"needed to sustain the life of the patient," whether it is needed "for long-term (over 1 year)",
and "Why would the equipment require a full bedroom versus a storage area such as a closet or
uninhabitable basement?"

**How to apply:** complete the *Request for an Additional Bedroom Form*; **original form is
required** (the Registry form says so on p.5 — not a scan). Mail to **The Registry, 240 Catherine
Street, Suite 110, Ottawa ON K2P 2G8** if you are on the waitlist; give it to your **Housing
Provider** if you already receive RGI.

**Cost:** free.

**⚠ It is not permanent.** Registry form, p.1: "Occupancy Standards are reviewed on an annual
basis, therefore households may be asked to provide new information to verify that they still
qualify for the extra bedroom." And Directive 25-01, p.6, names the downside plainly: a household
"becomes overhoused when it is no longer eligible for as many bedrooms … as a result of a change
to the household composition **or additional bedroom eligibility**." Losing the extra bedroom at a
later review makes the household overhoused — which starts a clock ending in loss of RGI
eligibility if a valid transfer offer is refused after year one. **Carry the entitlement and this
consequence together; the second is invisible on every page that advertises the first.**

- **Confidence: HIGH** on existence, grounds, evidence, routing and currency — two independent
  first-party surfaces, both dated, read in full. **Medium** on nothing; I found no
  operational detail I had to infer.

---

## The six tests

1. **Real, independently verifiable entity — PASS.** Two genuinely separate publishers, not one
   backend twice: **`documents.ottawa.ca`** (City of Ottawa, Service Manager — the governmental
   witness) and **`housingregistry.ca`** (The Social Housing Registry of Ottawa, an independent
   non-profit acting as CWL Administrator — different org, different domain, different document,
   different wording). Neither was reached by guessing a name: the City page links the Registry,
   the Registry's sitemap was enumerated. A third artifact — the City-hosted forms on
   `app06.ottawa.ca` — is the City's, not a third witness.
2. **Every URL live, parent and child, each loaded on its own — PASS, with one WAF note.**
   Checked individually, 2026-08-26:
   - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/service-manager-directives` — **200 via r.jina.ai** (plain curl returns the Imperva challenge). This is the parent that names the entitlement's forms.
   - `https://documents.ottawa.ca/sites/default/files/ServiceManagerDirective%E2%80%9325-01_EN.pdf` — **200, application/pdf, 373,063 bytes, 10 pages, direct curl** (`documents.ottawa.ca` is NOT Imperva-fronted).
   - `https://housingregistry.ca/the-forms/` — **200, direct curl.** The "Additional Bedroom" link sits under a heading *"Other forms"*, below the four application forms.
   - `https://housingregistry.ca/wp-content/uploads/2025/11/Additional-Bedroom-form-Eng.pdf` — **200, 368,396 bytes, 5 pages, direct.**
   - `https://housingregistry.ca/wp-content/uploads/2025/11/Formulaire-pour-une-chambre-additionelle-Fr.pdf` — **200, 369,868 bytes, 5 pages, direct.** French is a genuine translation, not a stub.
   - `https://app06.ottawa.ca/online_services/forms/residents/social-services/housing/request_for_additional_bedroom_housing_en.pdf` (Housing Provider version) — **200, 856,861 bytes, 3 pages, direct.**
   - `https://app06.ottawa.ca/online_services/forms/residents/social-services/housing/request-for-additional-bedroom_en.pdf` (Registry version, City-hosted) — plain curl returns **HTTP 200 with a 6,183-byte Imperva "Pardon Our Interruption" body** (`X-Iinfo` header, `visid_incap_*` cookie). **Live and readable via r.jina.ai**, which returns the real 3-page document. Recording it as a link check would have been a false negative — the `url_freshness_bot_block_false_negatives` pattern, seen here on `app06` as well as `ottawa.ca`.
   - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/rent-geared-income-assistance` — **200 via r.jina.ai.** Read in full: **it does not mention additional bedrooms or occupancy standards at all.** The entitlement is not on the page a family lands on.
3. **Documented catchment — PASS.** City of Ottawa, single-tier, city-wide. Directive 25-01 p.1
   scopes it by *programme*, not geography: Public Housing, Rent Supplement (commercial), OCHAP,
   CSHP, Provincial Reformed (non-profit and co-operative), Part VII.1 projects, and the
   Centralized Wait List Administrator. **Programmes explicitly NOT covered** (unchecked on the
   directive's own list): Limited Dividend, Section 26/27, Section 95 Private, Section 95 Pre-86
   MNP, Pre-86 and Post-85 Urban Native Housing. A household in one of those buildings is outside
   this rule — that is the real catchment boundary here, and it is by building, not by ward.
4. **In-population service match — PASS, on eligibility prose not title.** All three grounds are
   worded on "a disability or medical condition" of a household member, with no age floor or
   ceiling and no diagnosis list. Directly serves the 0–65 severe-disability population: equipment
   storage and the funded-overnight-caregiver ground (MCCSS named) are that population's cases.
5. **Verifiable contact — PASS.** **The Registry: 613-526-2088**, Suite 110, 240 Catherine Street,
   Ottawa ON K2P 2G8 — consistent across the Registry's site, its 2025-11 form, and ottawa.ca's
   RGI page, which labels the number for "the **status of your application**." **City Housing and
   Homelessness Services**: 100 Constellation Drive, 8th Floor East, Ottawa ON K2G 6J8, tel.
   613-580-2424 — that is the **City's general line on the directive's letterhead**, addressed to
   housing providers, **not a public intake number for this request**. Reading the label: a family
   should not be sent there.
6. **Evidence of current operation — PASS, dated first-party.** Directive 25-01 is signed **"Jason
   Cooke, Program Manager, Community Housing, Dated: August 28, 2025"**, **effective September 1,
   2025**, and states on its face that it "replaces Service Manager Directive 23-01, issued June
   27, 2023." Revisions are marked in-document with `(*revised*)` / `(*new*)` — the largest-unit
   rule and every verification guideline carry `(*revised*)`. The Registry form's PDF metadata:
   created **2025-11-17**, `/Title` = *"Appendix A - Request for Additional Bedroom Form Registry -
   Medical Aug 2025"* — the Registry's form is literally the Directive's Appendix A rendered as a
   form, which is why the two agree. Registry sitemap `lastmod` for the pages tree: **2026-07-14**.

---

## What moved — three corrections, both sides quoted

**1. The City's own linked form sends families to an address The Registry left.**
- City-hosted *Request for an Additional Bedroom — The Registry* (`app06.ottawa.ca`, published
  header `Mon, 29 Jan 2024`), verbatim: *"Please return the form by mail to: The Social Housing
  Registry of Ottawa **2197 Riverside Drive, 5th Floor Ottawa, Ontario K1H 1A9**."*
- The Registry's own 2025-11 form and every current page: *"The Registry **240 Catherine Street,
  Suite 110 Ottawa, Ontario K2P 2G8**."*
- The City's Service Manager Directives page links the stale form. A family that follows the
  City's link mails an original signed medical form, which cannot be re-submitted as a copy, to a
  vacated office. **Layer 1 must publish the Registry's URL, not the City's, for the applicant
  form** — while still citing Directive 25-01 as the rule.

**2. The City's linked forms are behind the City's own directive on who may sign.**
- City-hosted forms (both, 2023–2024): *"Verification and declaration completed and signed by a
  **licensed medical physician**"*; the verifier page reads *"This form is to be completed by your
  **physician**."*
- Directive 25-01, Appendix "A" `(*revised*)`: *"A written medical opinion from a **qualified
  Health Care Professional**."* The Registry's 2025-11 form implements that and enumerates six
  professions including **Occupational Therapist** and **Registered Nurse / Nurse Practitioner**.
- This matters at the point of care: a family whose only regular clinician is an NP or OT is told
  by the City's form that they need a doctor, and by the current rule that they do not.

**3. ottawa.ca's published Household Income Limits are stale — and they are where O044's wrong
figures came from.** Outside this cell but it settles an open O044 correction, so it is recorded.
- `ottawa.ca` RGI page, live table as read 2026-08-26: **1-Bedroom $50,000 · 2-Bedroom $60,000 ·
  3-Bedroom $72,000 · 4-Bedroom or more $92,500.**
- `housingregistry.ca/the-process/`, live table: **1-Bedroom $62,000 · 2-Bedroom $74,000 ·
  3-Bedroom $80,000 · 4-Bedroom or greater $94,500.**
- The O044 register row's *"HIL by bedroom $50,000-$92,500"* is the **ottawa.ca** table's range,
  quoted accurately from a page that is out of date. The batch-1 verdict already corrected the
  numbers; this names the cause. **The City's page, not the finder, is the stale source** — the
  correction should be recorded as "prefer the Registry's table; ottawa.ca is behind," so it does
  not get re-broken by the next pass that reads ottawa.ca.

**4. A gap in the intake path, recorded because the entitlement's own form assumes otherwise.**
The 2025-11 Registry form opens: *"**You have indicated on your Rent-Geared-to-Income (RGI)
application form** that you wish to apply for an additional bedroom…"* I read the current
*RGI-Fillable-Application-Form-EN-01-2026.pdf* (27 pages, 633 form fields) end to end: **it
contains no additional-bedroom question.** The strings "additional bedroom", "extra bedroom" and
"occupancy standard" appear **zero times**; the only two occurrences of "bedroom" outside the
provider tables are on p.9 ("As a single person, you qualify for a 1 bedroom apartment" and "Are
you willing to have your children share a bedroom?"). The only place to raise it is the free-text
box *"Special Requirements or Limitations"*. **So the premise of the form is not met by the
application it refers to** — nothing in Ottawa's RGI intake path prompts a family to ask. That is
this cell's case for existing, stated in the source's own contradiction: it is worth a large
amount of money, it is granted only on request, and the request is not asked for.

---

## Dated facts, phrased to read true in both windows

- **Directive 25-01:** "took effect 1 September 2025, replacing Directive 23-01 (issued 27 June
  2023), and is in force as read on 2026-08-26." Not "new in 2025."
- **Asset limits / HILs:** unchanged framing from the O044 verdict — "introduced by the Province
  as of 1 July 2023 and in force as read on 2026-08-26."
- **Forms:** cite by published month — Registry additional-bedroom form **11-2025** (EN and FR),
  Modified/Accessible Questionnaire **07-2025**, Life-Threatening Medical **06-2025**, RGI and
  Affordable Housing applications **01-2026**, City-hosted additional-bedroom forms **2023 /
  01-2024** — never as "current", so a later reader can tell whether they have moved.
- **Annual review:** "occupancy standards are reviewed at least annually and the household may be
  asked to re-verify" — a standing condition, not a one-time event.

## Shape note for authoring

The W1 finding left the shape open. Ottawa argues for the **core + slice** split it proposed: the
HSA s.43 / O. Reg. 367/11 s.42 duty is province-wide and belongs in the core; **the qualifying
grounds, the exclusion lists, the signer list, the two-destination routing rule and the annual
re-verification are all Ottawa-specific** and belong in the Ottawa slice. The scooter exclusion is
the proof — the same sentence that qualifies a household in Kingston disqualifies one in Ottawa.

## Sources, in the order they carried the finding

1. `https://housingregistry.ca/sitemap_index.xml` → `page-sitemap.xml` (11 pages; `lastmod` 2026-07-14) — how `/the-forms/` was found without guessing.
2. `https://housingregistry.ca/the-forms/` — "Other forms → Additional Bedroom".
3. `https://housingregistry.ca/wp-content/uploads/2025/11/Additional-Bedroom-form-Eng.pdf` — the form, read in full (5 pp.).
4. `https://housingregistry.ca/wp-content/uploads/2025/11/Formulaire-pour-une-chambre-additionelle-Fr.pdf` — FR equivalent.
5. `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/service-manager-directives` (via r.jina.ai) — the directive index.
6. `https://documents.ottawa.ca/sites/default/files/ServiceManagerDirective%E2%80%9325-01_EN.pdf` — the rule, read in full (10 pp.).
7. `https://app06.ottawa.ca/online_services/forms/residents/social-services/housing/request_for_additional_bedroom_housing_en.pdf` — housing-provider version (3 pp.).
8. `https://app06.ottawa.ca/online_services/forms/residents/social-services/housing/request-for-additional-bedroom_en.pdf` (via r.jina.ai) — City-hosted Registry version, stale address.
9. `https://housingregistry.ca/wp-content/uploads/2026/01/RGI-Fillable-Application-Form-EN-01-2026.pdf` — 27 pp., 633 fields, searched for the absent question.
10. `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/subsidized-housing/rent-geared-income-assistance` (via r.jina.ai) — stale HIL table; no mention of the entitlement.
11. `https://housingregistry.ca/the-process/` — current HIL table, LPAS rules.
