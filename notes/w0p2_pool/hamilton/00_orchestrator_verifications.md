# Hamilton — the orchestrator's own six-test verifications

These are the two bodies the City of Hamilton publishes as **named intake doors for the Housing
Emergency Fund** (see `00_corrections.md` §C3) and which are **not in the carried inventory**. The
finding that named them came from a City page, so verifying the bodies themselves was the
orchestrator's job rather than a finder's. Verified 2026-08-19.

Both clear the six-test bar. The disability hook for each is unusual and worth stating explicitly:
**it does not come from the organisation's own site — it comes from the City naming that organisation
as the route by which an ODSP recipient (or an Indigenous resident) accesses a municipal benefit.**
That is a legitimate in-population match under test 4 because it is stated by a source, not inferred
from a name; but the source is the City, not the agency, and any row must cite it that way.

---

### Hamilton Housing Help Centre — SHIP (kind: intake_routing)
- **Test 1, independently verifiable:** yes — named on hamilton.ca's Housing Emergency Fund page as
  the intake channel for "Low-income and ODSP recipients".
- **Test 2, URLs:** `https://housinghelpcentre.ca/` — LOADED-OK.
  `https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/housing-emergency-fund`
  — LOADED-OK (the page that names it).
- **Test 3, catchment:** "Hamilton, Ontario" / "Hamilton & Area" on its own site.
  ⚠ **Cross-area fact:** its navigation carries an external link to **Halton Housing Help** — the same
  operator appears to run the Halton service. **Flag for the Halton area file**; not chased here.
- **Test 4, in-population match:** ⚠ **NO-DISABILITY-ELIGIBILITY-PROSE on the organisation's own
  site.** The hook is the City's: hamilton.ca routes **"Low-income and ODSP recipients"** here for the
  Housing Emergency Fund. Quote the City, not the agency.
- **Test 5, contact:** **119 Main Street East, Hamilton ON L8N 3Z3 · (905) 526-8100 ·
  info@housinghelpcentre.ca**.
- **Test 6, currency:** live site; Privacy Policy dated **2025**; the City's HEF page naming it is
  current. Soft but sufficient. (Logo carries a 2018 mark — brand age, not content age.)
- **Services published:** Tenant Support · Landlord Support · **Financial Assistance Programs** ·
  **Utility Arrears Support** · **Ontario Electricity Support** · Bed Bug Portal · Rental Listings ·
  Newcomer to Hamilton · Virtual Centre.
- **Why it matters:** our entire population is ODSP. Sending a Hamilton ODSP family to the City for
  the Housing Emergency Fund sends them to the wrong organisation. This is the single most
  consequential uncarried body found in the municipal layer.

---

### Hamilton Regional Indian Centre (HRIC) — SHIP (kind: service_provider + intake_routing)
- **Test 1, independently verifiable:** yes — named on hamilton.ca's Housing Emergency Fund page as
  the intake channel for "Indigenous community members"; independently present in the HPL Red Book
  (finder 02 recorded two of its programmes).
- **Test 2, URLs:** `https://hric.ca/` — LOADED-OK. The City's HEF page — LOADED-OK.
- **Test 3, catchment:** Hamilton region; the site's framing is *"Providing Urban Indigenous People
  with the tools to achieve a balanced holistic lifestyle"*. A precise geographic catchment is **not
  published** — record that limitation rather than inventing one.
- **Test 4, in-population match:** two routes, both sourced.
  (a) The City routes Indigenous residents here for the Housing Emergency Fund.
  (b) Finder 02 recovered two disability-relevant programmes from the Red Book: an **FASD and
  Nutrition Program** and an **Indigenous Community Mental Health Program** — FASD maps directly to
  our diagnosis set, and the mental-health programme needs its eligibility prose read before it
  ships.
  The org's own site describes serving "marginalized and at-risk youth (12-25) and families" —
  **that is not a disability hook**; do not use it as one.
- **Test 5, contact:** **34 Ottawa St N, Hamilton ON L8H 3Y7 · (905) 548-9593 · fax (905) 545-4077**.
- **Test 6, currency:** site copyright **"© All Rights Reserved @ Hamilton Regional Indian Centre
  2026"**; organisation founded 1972.
- **Named programmes on its own site:** Youth and Employment Program (Provincial Youth Outreach
  Worker, **ages 12–25**) · **Urban Indigenous Homeward Bound** · Children Youth and Families
  Department · Health and Wellness · cultural capacity training.
- **Why it matters:** this closes the assigned Indigenous axis at the municipal-delivery level. HRIC
  is not a parallel community service that happens to exist — the City has made it a **formal
  delivery channel for a municipal benefit**, which is a stronger fact than a directory listing.

---

## Method note
Both were reached by direct fetch after a City page named them; neither needed search. The general
shape is the modality-04 pattern (provincial/municipal programme → local delivery agent) applied to a
*municipal* programme, and it produced two bodies that six modalities' worth of directory and
snowball work had not surfaced by the time this was written. **When a government page names an
organisation as a route, verify the organisation — the naming is itself the evidence of catchment and
population that a directory record usually lacks.**

---

# Part 2 — serving finder 04's NEEDS-BROWSER list

Finder 04 named a 10-item list of things it could not fetch. Items 3, 5 and 6 were already answered by
the browser pass (`00_browser_orchestrator.md` §B27, §B10, §B11). The orchestrator closed items 1, 2
and 4 here. Items 7–10 remain open and are listed at the end.

## NB#1 — ASCY's address and phone: RESOLVED, and it is **four** sites, not one
`https://www.ascy.ca/` LOADED-OK · `https://ascy.ca/contact/` LOADED-OK (finder 04's guessed slug
`/contact-us/` 404'd; the real slug is `/contact/`).

| ASCY site | address | phone | email |
|---|---|---|---|
| **Administrative Offices** | 526 Upper Paradise Road, Unit A, Hamilton ON L9C 5E3 | **905-574-6876** | info@ascy.ca |
| **Early Words Preschool Speech & Language** | 1425 Cormorant Road, Suite 101, Ancaster ON L9G 4V5 | **905-381-2828** · **waitlist ext. 245** · fax 905-385-2778 | earlywrd@earlywords.ca |
| **Blind-Low Vision Programs** | 26 Arrowsmith Road, Unit 1, Hamilton ON L8E 4H8 | **905-385-7927 ext. 221** · fax 905-385-3244 | — |
| **Professional Resource Library – Hamilton** | 526 Upper Paradise Rd, Unit A, Hamilton ON L9C 5E3 | 905-574-6017 | library@ascy.ca |

Administrative hours: "Monday to Friday – 8:30 a.m. to 4:30 p.m. Closed all Statutory Holidays".
There is also a **Professional Resource Centre – Haldimand Norfolk** (Tue and Wed 9:00–18:30).

⚠ **A catchment correction to finder 04's own summary.** Finder 04 recorded ASCY as "the sole lead
agency for all three early-intervention programmes in Hamilton", which is right — but the three
programmes **do not share a catchment**, and ASCY's own site says so:
- **Blind Low Vision Early Intervention Program** — "supports children born blind or with low vision
  from birth to school entry" · **Hamilton, Niagara, Brant, and Haldimand Norfolk**
- **Early Words Preschool Speech and Language Program** — "provides support to **Hamilton** families
  with children from birth to school entry" · **Hamilton only**
- **Infant Hearing Program** — "offers hearing screenings for all newborns, in the hospital or
  community settings" · **Hamilton, Brant, Haldimand-Norfolk, Niagara**
A row that gives all three the same service area would be wrong on one of them.

## NB#2 — earlywords.ca: the SITE is unreachable, the PROGRAMME is live. Do not confuse the two.
`https://www.earlywords.ca/` fails with **"Socket is closed"** to WebFetch (finder 04 got the same),
and **navigation to it was denied in the browser pane**. Two independent transport-level failures, no
HTTP status at all.
**This is NOT evidence the programme ended** — per the standing rule, a fetch failure on an agency host
is bot-blocking or a misconfiguration until proven otherwise. And here it is positively contradicted:
**ASCY's own live contact page publishes Early Words' address, two phone numbers, a fax and an email**,
and ASCY's programme page describes it in the present tense. The programme is live; only its standalone
domain is unreachable from this environment.
**Consequence for the build: do not store `earlywords.ca` as a source URL.** Store the ASCY pages,
which load, and the 905-381-2828 intake line. → refresh trigger on the domain.

## NB#4 — who holds the Special Needs Resourcing contract for Hamilton: **NOT PUBLISHED. Method named.**
Pages read in a browser, all LOADED-OK:
- `/build-invest-grow/operating-business/earlyon-child-and-family-centre-service-providers` (mod **2026-03-06**)
- `/build-invest-grow/operating-business/earlyon-child-and-family-centre-service-providers/earlyon` (Services & Responsibilities — Objectives · Guiding Principles · **Core Services** · Policies & Procedures · Programming Guidelines, all accordion panels read)
- `/build-invest-grow/operating-business/earlyon-child-and-family-centre-service-providers/funding` (mod **2025-10-14**)
- plus, earlier, `/…/child-care-services/financial-support-child-care`, `/…/child-care-licensees/child-care-fee-assistance`, `/…/child-care-licensees/early-years-system`

**Across all six pages the City names no special-needs-resourcing programme and no contracted resource-
consultation agency.** The City's EarlyON objectives do commit to the adjacent things in its own words:
> "Francophone children and families have access to French language programs and gain enhanced
> knowledge about language and identity acquisition."
> "Indigenous children and families have access to culturally responsive programming."
> "Parents and caregivers are provided with timely, relevant and up to date information about community
> and **specialized services**."
> "**Inclusive** - programs and services are accessible and responsive to children, parents and
> caregivers with **varying abilities**…"
…but "specialized services" is never enumerated and no delivery agency is named.

**Disposition: NOT an absence — a publishing gap.** Toronto's equivalent (Every Child Belongs) is a
named programme with five contracted agencies; Hamilton's equivalent is either unnamed on the web or
delivered under another banner. The only trace anywhere is the **Resource Consultant** who appears at
EarlyON "Ask a Professional" sessions (§B27). Asserting an absence here would fail the project's own
standard: I drove a browser over the responsible body's whole child-care tree and found nothing, which
is strong, but the service demonstrably exists in some form (the Resource Consultant), so "not
published" is the honest finding, not "not there".
**Named contact to close it:** **Antonella Giancarlo, Manager, Early Years, 905-546-2424 ext. 5293**
(published on the Funding Agreements page). → phone ledger H3.

One incidental fact from the same page, worth carrying because it shapes what can change:
> "At this time, the City of Hamilton is **not entering into new funding agreements**." (mod 2025-10-14)

## Still open from finder 04's NEEDS-BROWSER list (not reached)
7. `hamiltonhealthsciences.ca/.../specialized-developmental-and-behavioural-services/` — real slug + eligibility prose
8. `hamiltonhealthsciences.ca/mcmaster-childrens-hospital/areas-of-care/mental-health/` — its six sub-pages
9. `https://ay.on.ca/` — Alternatives for Youth
10. `https://goodshepherdcentres.ca/services/youth-services-mental-health-program/`
Items 8–10 overlap finder 06's snowball brief; item 7 is genuinely unswept. → gap-filler.

---

# Part 3 — the vulnerable-person-registry question, closed (and it produced a two-programme chain)

Flagged in `00_browser_orchestrator.md` §B6 as "not asserted as an absence" because the police service
had not been swept. Now swept.

## Hamilton Police Service runs **NO** vulnerable person registry of its own — it uses MedicAlert
**Method (three legs, so this is a verified absence and not a fetch-only null):**
1. `https://hamiltonpolice.on.ca/` LOADED-OK — full navigation and community-programs list read: Crime
   Stoppers, Mounted Patrol, Youth in Policing Initiative, Military Veteran Wellness Program, Victim
   Services. **No registry of any kind.**
2. A targeted search naming the alternatives ("vulnerable person registry" OR "special needs
   registry", autism, dementia, with "Ontario" appended) returned **Halton's** registry
   (`haltonpolice.ca/services/vulnerable-person-registry/`) and Peterborough's, **not Hamilton's**.
3. `https://www.vulnerablepersonsregistry.ca/` — the third-party registry used by several Ontario
   services — states its coverage as **Waterloo Region, City of Guelph, Stratford, Brantford and South
   Simcoe. Hamilton is not in it.**

## What Hamilton has instead: **MedicAlert Connect Protect** — NEW, and it meets the bar
`https://hamiltonpolice.on.ca/how-to/file-missing-person-report` — LOADED-OK.
> "This partnership provides Hamilton police officers with direct access to personal and caregiver
> information relating to some of Hamilton's most vulnerable citizens through their MedicAlert ID
> bracelets."
> **Disability hook, quoted:** "citizens who are **prone to wandering** away from their environment
> **regardless of age** – **children and adults living with autism, seniors affected by dementia, and
> others living with cognitive disorders**."
> "In an emergency, MedicAlert Connect Protect gives police officers **direct 24-hour access to a
> registered MedicAlert member's photo, identity and medical information** through their MedicAlert ID."
Ages: explicitly all ages ("regardless of age") — so it is in population, not a seniors programme.
Currency: the same page carries the **Missing Persons Act 2024 Annual Report** and the Missing Persons
Act, 2018 (in force July 2019). Also named on the page: **Senior Support Officers** at three stations.
Cost/registration: **not on the police page** — it runs through a MedicAlert membership, which is paid.
That gap is the one thing keeping this at NEEDS-VERIFICATION rather than SHIP.

## ⚠ THE CHAIN — two carried-adjacent programmes that connect, and no directory says so
The City's **Special Supports Program** item list (browser pass §B2) includes, verbatim under Medical
Devices for Ontario Works clients: **"Medicalert bracelet"**.
So in Hamilton: **Special Supports can fund the MedicAlert bracelet, and the MedicAlert bracelet is
what gives Hamilton Police 24-hour access to a wandering person's identity and caregiver contacts.**
A Hamilton family on OW with an autistic child who wanders can get the safety mechanism paid for by the
City and activated by the police — and neither programme's page mentions the other.
**This is exactly the cross-programme reasoning the product exists to do**, and it is the strongest
single argument in this sweep for carrying operational item-lists rather than programme summaries.

**Cross-area asymmetry to encode:** Halton runs a police Vulnerable Person Registry; **Hamilton does
not**, and its equivalent is a paid third-party membership the City may fund. "Register with your
police service" is right in Halton and wrong in Hamilton.

---

# Part 4 — RCF FAQ accordions (closing a named gap from §B37e)

`/people-programs/housing-shelter/housing-supports/residential-care-facilities-subsidy-program`, all
FAQ accordions read in a browser.

- **Rights:** "To live in a safe and respectful environment · To be treated with dignity · To
  participate in community life · To have a voice in your care and goals."
- **Responsibilities — these are real obligations a family must know:** "**File your income taxes
  annually** · **Pursue all income sources that you may be eligible for** · Notify the Operator and
  your Case Worker of any changes to your income, assets and living arrangements."
- **Tenure:** "There is **no defined timeline**, as long as your needs do not exceed the level of
  service provided by the RCF." (So the exit trigger is *increasing need*, not time.)
- **What living there includes:** communal living; freedom from harassment or threat of violence;
  common areas accessible to all residents; communal dining/recreation space; "**accessible staffing
  presence**"; "the provision of meal services, **support for medication management** and
  cleaning/laundry services."
- **Eviction and tenancy:** "As a tenant of an RCF, you have rights under the **Residential Tenancies
  Act**." Route: **Tenant Support Program, tenantsupport@hamilton.ca or 905-526-2424 ext 1340**
  ⚠ that number is almost certainly a typo for the City's 905-**546**-2424 switchboard — do not ship it
  unverified. Alternative given: **Hamilton Community Legal Clinic, 905-527-4572**.
- **Governing rules:** **Schedule 20 of By-Law 07-170**; operators need a municipal licence under it;
  Business Licensing 905-546-2782 Option 2, licences@hamilton.ca, City Hall 71 Main St E 1st floor or
  330 Wentworth St N 1st floor. Public Health Inspectors check every RCF for environmental and food
  safety.

## The page's own curated resource list — six categories, and one stale name
The RCF page ends with "Residential Care Facilities Additional Resources" under **Legal · Housing ·
Health & Well-Being · Getting Around · Financial Support · Other Services**. Notables:
- **Hamilton Community Legal Clinic, 905-527-4572, hamiltonjustice.ca** — and the City enumerates its
  scope, which is DEPTH on a carried row: "Ontario Works · Human Rights · Tenants' Rights ·
  **Disability Benefits** · Government Pensions · Employment Insurance and Employment Standards."
- **"Hamilton's Tenant Helpline … Call 905-526-8100, www.housinghelpcentre.ca"** — the **Hamilton
  Housing Help Centre under a third name**, independently confirming Part 1 above. Three City pages now
  name this body; we carry it nowhere.
- ⚠ **A stale organisation name on the City's page:** "Home & Community Care Support Services -
  Hamilton, Niagara, Haldimand, Brant". That body was renamed **Ontario Health atHome**. This is a
  correction to the *world*, not to us — we carry `loc_oh_athome_hnhb` under the current name — but it
  is worth recording that the City is publishing the old name, because a family searching the City's
  own page for "Home & Community Care Support Services" will land on a redirect at best.

---

# Part 5 — the four blind-spot axes, audited; and the ONE real gap, swept

Toronto measured **zero** coverage on all four axes. Hamilton assigned them explicitly. Audited here
by grepping every pool file for each axis's marker entities, then sweeping what was thin.

| axis | verdict | where it is covered |
|---|---|---|
| **(a) Indigenous-specific** | **COVERED, and at municipal-delivery level** | Hamilton Regional Indian Centre (named by the City as the Housing Emergency Fund's Indigenous door — verified in Part 1) · De dwa da dehs nye>s Aboriginal Health Centre + HRIC FASD and Indigenous Community Mental Health programmes (02) · Niwasa and Kanétskare EarlyON sites (browser §B27) · Native Women's Centre (02) · Ontario Aboriginal Housing Services (Red Book lead) |
| **(b) Francophone** | **PARTLY covered — the gap was real and is swept below** | CSCHN and the "ON y va" EarlyON network well covered (browser §B27, 02, 03, 04). ⚠ **Conseil scolaire MonAvenir and Conseil scolaire Viamonde special education returned ZERO mentions across the entire pool** — both are already carried, so this is a re-verification gap rather than a discovery gap, but no finder touched them. And the francophone *coordinating* layer had no coverage at all. |
| **(c) EarlyON specialized developmental** | **COVERED** | "Ask a Professional" — SLP, Resource Consultant, Mental Health Counsellor, Home Management Worker, Subsidy Eligibility Worker — free, walk-in, ages 0–6 (browser §B27); ASCY's three lead-agency programmes with per-programme catchments (04 + Part 2 here); Early Words named as Hamilton's Preschool Speech and Language programme |
| **(d) Fee-for-service DS agency layer** | **COVERED, and settled as a VERIFIED ABSENCE** | Finder 06 enumerated MyCommunityHub's full API (38 agencies, 1,135 programmes, uncapped): exactly one Hamilton agency (Rygiel) with **zero live programmes**; `cityIds=99` returns `totalCount: 0`. Sub-agent `06_sub_facilitation_oap.md` covered independent facilitation / person-directed planning and the OAP provider layer separately |

## The francophone sweep — what it found

**1. `Centre francophone Hamilton` — verified and ruled OUT-OF-SCOPE, which is itself the finding.**
`https://cfhamilton.ca/nos-services/` LOADED-OK. 2-140 King St East, Suite 309, Hamilton ON L8N 1B2 ·
**905.547.5702** · info@cfhamilton.ca. Describes itself as *"la référence socio-culturelle de la région
Centre Sud-Ouest de l'Ontario"*. Its five service areas are support for francophone organisations,
social and community activities (conversation circles, mentorship, tutoring, film and reading clubs,
an LGBTQIA+ club, art workshops), arts and culture (FrancoFEST), socio-economic training for youth
volunteers, and family/early-childhood day camps.
**No disability hook anywhere** — the only special populations named are seniors ("Activités pour les
ainé.e.s"), youth, and LGBTQIA+. Per the standing scope rule, a generic community organisation with no
disability hook is **routing knowledge, not a row**. Recorded so nobody sweeps it again.
**So Hamilton's francophone coordinating layer is socio-cultural, not disability-serving** — the
francophone disability route runs through CSCHN, the ON y va EarlyON sites, and the two school boards.

**2. ⚠ A live REPLACEMENT nobody in the pool had: the French Language Health Planning Entity is gone.**
> "**The Centre replaces the six regional French Language Health Planning Entities (FLHPE) which has
> served in their respective roles since 2010.**" — `https://www.entitesante2.ca/en/`, LOADED-OK

- **Entité² de planification des services de santé en français** covered *"Waterloo, Wellington,
  Hamilton, Niagara, Haldimand, Brant"* and was the body that identified and designated French-language
  health service providers for Hamilton. It also published a **directory / Locator Map of
  French-language health providers** for those regions.
- It has been replaced by the **French Language Health Services Planning Centre / Centre de
  planification des services de santé en français (CPSSF)**, operational **2025-09-01**, now
  province-wide. `https://cpssf.ca/en/` — LOADED-OK in a real browser: *"The Centre ensures that the
  needs of Ontario's Francophone communities are proactively taken into account in the planning and
  delivery of French-language health services."* Regional contact published: **Annie Boucher, Regional
  Director, annieboucher@cpssf.ca**.
- Access notes, recorded rather than worked around: `www.cpssf.ca` presents a **TLS certificate
  mismatch** (a default Pantheon wildcard cert), and the apex `cpssf.ca` returns a **Cloudflare
  "Just a moment…" JS challenge** to curl. **No bot check was defeated** — the page was read by loading
  it normally in a real browser, which passed without any interactive challenge.

**Why this one matters and the United Way one matters differently.** Both are 2025–26 replacements of a
body our sector points families and providers at. But `entitesante2.ca` **carries its own replacement
notice on the front page**, while `uwhh.ca` carries none and advertises a future-dated event. That
contrast is the useful part: *some* superseded organisations signpost themselves and some do not, so
"the site is live and says nothing unusual" is worthless as evidence either way. **Only a dated
third-party record settles it.**

**Disposition:** CPSSF is a provincial planning body, not a local service — **not a row** under the
standing rule that only a provincial programme's *local delivery agent* is a candidate. It is recorded
because (i) the Entité² → CPSSF replacement is a dated fact of the landscape, and (ii) the Entité²
**Locator Map of French-language health providers covering Hamilton is an unmined directory** — a named
lead for the build, not a find.

**3. Still not swept: Conseil scolaire MonAvenir and Conseil scolaire Viamonde special education.**
Both rows are already carried, and zero finders touched them. `csviamonde.ca/nos-services/education-speciale/`
301-redirects to an `http://` URL, which the fetch tool will not follow automatically. **Recorded as a
re-verification gap, not a discovery gap** — and handed to the critic to judge, since a carried row
nobody re-checked in a completeness sweep is exactly the kind of hole a critic is scored on.

---

# Part 6 — ⚠ CORRECTING MY OWN NB#4 FINDING: the Special Needs Resourcing provider IS known

In Part 2 (NB#4) I recorded, after reading six City pages in a browser, that Hamilton's special-needs-
resourcing contract holder is **"NOT PUBLISHED — a publishing gap, not an absence"**, and sent it to
the phone ledger.

**Finder 06 then found the answer by snowball, on the agency's own site, not the City's.**

> "**Community Living Hamilton is proud to have been selected as the provider of Special Needs
> Resourcing in the City of Hamilton.** Alongside our partners, including Ron Joyce Children's Health
> Centre, Early Words and Affiliated Services for Children & Youth…"
> — `https://communitylivinghamilton.com/services-supports/for-children-youth/child-care-supports/` LOADED-OK

Programme name: **Children's Inclusion Services**. Contact **905-528-0281**. Free to families
(CMSM-funded). It also supports transition into the school system.

⚠ **And the mechanic corrects a near-universal family assumption:**
> "a childcare provider or Resource Consultant can request enhanced classroom support… the
> **time-limited assignment of an Inclusion Facilitator to assist the entire classroom—not just one
> child**"
Special Needs Resourcing is **not a 1:1 aide**. That single sentence is worth more to a Hamilton parent
than the contract holder's name.

**What this changes, and what it does not.**
- The **answer** is settled, at high confidence, and it independently corroborates finder 04's
  lead-agency map (RJCHC, Early Words, ASCY are named as CLH's partners — exactly the bodies finder 04
  established separately from ministry tables). Two modalities converging on the same partner list is a
  strong signal.
- The **publishing gap stands**: six City pages, read in a browser, name neither the programme nor the
  provider. A Hamilton parent using the City's own child-care pages cannot find this. That remains a
  real finding about the City, and it is the reason the browser pass could not settle it.
- **Phone-ledger item H3 is downgraded**, not closed — the remaining question is narrower and no longer
  blocking: whether the City has a public-facing name for the programme at all.

**The method lesson, which is the reusable part.** I concluded "not published" from an exhaustive read
of *the responsible body's* site — which is the right standard for an absence and was still the wrong
place to look. **The CMSM does not always publish who holds its contracts; the contract holder
advertises it.** Agency snowball reached in one hop what a complete municipal crawl could not, which is
the clearest demonstration in this sweep of why the snowball modality exists.

---

# Part 7 — ⚠ THE CRITIC CORRECTING ME, TWICE. Both stand.

## 7a. Part 1's framing was wrong — the Housing Emergency Fund's three doors are ALREADY CARRIED
Part 1 above says of the Hamilton Housing Help Centre: *"Three City pages now name this body; we carry
it nowhere"*, and calls the ODSP-door finding *"the single most consequential uncarried body found in
the municipal layer"*. **Verified against `data/programs.csv` after the critic flagged it: the row
`prog_hamilton_housing_emergency_fund` already reads** —
> "Intake: low-income & ODSP → Hamilton Housing Help Centre (119 Main St E, 905-526-8100); OW → OW
> office; Indigenous applicants → Hamilton Regional Indian Centre."
— and its `administering_body` is *"City of Hamilton — Social Services (intake via Hamilton Housing
Help Centre)"*. **The mis-routing risk I described does not exist.** A caregiver asking Antonio today
gets the right door.

**What survives, and it is still worth having:** both bodies are absent from `local_resources.csv`, so
they are two genuine new **organisation** rows (verified to the six-test bar in Part 1, which stands);
the **$3,000–$7,000 per-24-month maxima** are new against a row that currently says the figure is "not
a stable public figure"; and HRIC's own programmes are new. **Two new org rows plus depth — not a
correction.** The evidence in Part 1 was sound; the claim I built on it was not, because I never read
the row.

## 7b. Part 5(d) over-claimed — a platform is not a layer
Part 5's axis table records the fee-for-service developmental-services layer as *"COVERED, and settled
as a VERIFIED ABSENCE"*. **The absence is real but narrower than that phrasing.** What finder 06
verified, by full API enumeration, is that **MyCommunityHub carries no purchasable Hamilton listings**
(`cityIds=99` → `totalCount: 0`; Rygiel registered with zero live programmes). That is a sound method
and a sound finding **about the platform**.
**Hamilton's fee-for-service DS layer itself is demonstrably rich**, and this sweep's own pool proves
it: Above and Beyond, Adults in Motion, Bloom, CHOICES, Dundas Learning Centre, Unique Optimism and
S.A.I.L. in the 211 extract; Mishka's Twilight Connections; Community Living Hamilton's purchasable
respite; and Graceful Abilities Day Program from the gap-filler.
**Corrected phrasing for the build: absent from MyCommunityHub; the layer itself is covered via the
211 extract.** Left uncorrected, "verified absence" would have been recorded against a category the
pool itself proves present — which is the worst kind of error, because an absence is exactly what
nobody re-checks.

## 7c. The pattern in both, and in the six refuted corrections
All three failures are the same shape: **I evidenced the source thoroughly and asserted the delta
without reading our side.** The evidence-gathering was fine. The comparison was unsupported. That is
why the runbook rule coming out of this area is not "verify harder" but specifically:
**a claim about a difference requires quoting both sides.**
