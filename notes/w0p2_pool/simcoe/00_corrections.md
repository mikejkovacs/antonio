# Simcoe W0P2 — corrections to rows we already carry

**APPEND ONLY.** Every finder on this sweep writes here. Never edit `data/` — the orchestrator
adjudicates and a later build session applies.

Record shape: what we carry · what is actually true · the evidence · the method · who found it.

**⚠ THE DIFF RULE (cross-area, from the Hamilton sweep, 2026-08-19): every correction claim in this
file is diffed against the carried row in `data/` BEFORE it is written down. Hamilton had 5 of 15
finder "corrections" REFUTED by the rows as they already stand** — the finder had corrected the
world, not us. Toronto measured the same thing (its §2b lists five "corrections" where our row was
already right, including one whose "correct" URL 301'd to the one we already store).

**Status of the three orchestrator entries below: all three were derived FROM `data/` rather than
checked against it afterwards** — ORCHESTRATOR-01 from `loc_oh_athome_nsm.serves_municipalities`
read directly, ORCHESTRATOR-02 from that row's own `notes` field, ORCHESTRATOR-03 from
`data/geography_crosswalk.csv` plus the built `alpha_context_slice_simcoe.txt`. The direction of
the check is the point: read the row first, then the world.

**Every finder appending here must state, per entry, which row id it diffed against and what that
row currently says.** An entry without that line is a lead, not a correction.

---

## ORCHESTRATOR-01 — `loc_oh_athome_nsm` omits Barrie and Orillia from its catchment
**Found by:** orchestrator, 2026-08-19. **Confidence: HIGH.** **Disposition: CORRECTION (row edit).**

**What we carry.** `loc_oh_athome_nsm.serves_municipalities` =
`Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn`
— the 13 lower-tier members. **Barrie and Orillia are absent**, even though the row's own
`address` is *15 Sperling Drive, Suite 100, Barrie* and the two separated cities are in the
service area this row is served into.

**What is true.** Barrie and Orillia are both in the **North Simcoe Muskoka** home-care region.

**Evidence — Ontario Health atHome's own postal-code region lookup**, the API behind
`https://ontariohealthathome.ca/find-my-local-office/`. The page is JS-only; the endpoint was read
off the page body in a real browser (`document.body.textContent`, per method finding 2) and then
queried directly:

```
GET https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=<pc>
  (Referer: https://ontariohealthathome.ca/ — a bare FSA returns an empty body; send the full 6-character code)
```

| postal code | place | API `name` |
|---|---|---|
| L4M 6K9 | **Barrie** (the OH atHome office's own address) | **North Simcoe Muskoka** |
| L4N 1A1 | **Barrie** | **North Simcoe Muskoka** |
| L3V 5B9 | **Orillia** | **North Simcoe Muskoka** |
| L3V 1T5 | **Orillia** (the community legal clinic's address) | **North Simcoe Muskoka** |

**Proposed edit:** add `Barrie|Orillia` to `loc_oh_athome_nsm.serves_municipalities` (13 → 15).
Store-only by the store-vs-served rule? **No — `serves_municipalities` is a served field**, so this
goes through the gate with the rest of the batch.

**Why it matters.** A Barrie or Orillia family asking about home care does not match the one row
that routes them, in the largest and second-largest population centres of the service area.

---

## ORCHESTRATOR-02 — the 13/3 OH atHome split is CONFIRMED, not corrected
**Found by:** orchestrator, 2026-08-19. **Confidence: HIGH.** **Disposition: NO EDIT — confirmation.**

`loc_oh_athome_nsm.notes` says the three south municipalities — Bradford West Gwillimbury, New
Tecumseth, Adjala-Tosorontio — fall under Ontario Health atHome **Central**, and the other 13 under
North Simcoe Muskoka. Independently re-verified against the same lookup API:

| postal code | place | API `name` |
|---|---|---|
| L3Z 2A6 / L3Z 0B4 | Bradford West Gwillimbury | Central |
| L0G 1A0 (Beeton) / L0G 1W0 (Tottenham) | New Tecumseth | Central |
| L9R 1E7 / L9R 1W1 / L9R 1S1 / L9R 0A1 (Alliston) | New Tecumseth | Central |
| L0M 1J0 (Everett) | Adjala-Tosorontio | Central |
| L9Z 1A1 Wasaga Beach · L9Y 1A1 Collingwood · L0M 1S0 Stayner · L4R 1A1 Midland · L9M 1A5/2G8/1G1 Penetanguishene · L0L 2T0 Wyevale · L0K 2A0 Victoria Harbour · L0L 1P0 Elmvale · L9S 1A1 Innisfil · L0M 1B0 Angus · L0L 2L0 Shanty Bay · L0K 1B0 Brechin · L0K 1E0 Coldwater | the 13 | **North Simcoe Muskoka** |

**Recorded because a confirmation is a result.** This is the pattern the Toronto critic named: a
finder called the County's 2018-dated directives "almost certainly superseded" and the figures were
current. Expect confirmation, not correction.

**One noisy data point, deliberately NOT written as a correction.** `L9R 1V1` (Alliston) returned
**Central West** while four other L9R codes returned Central. One disagreeing LDU against four is a
boundary artefact in the lookup, not a finding. New Tecumseth stays **Central**. Noted so the next
sweep does not re-derive it and mistake the outlier for a discovery.

---

## ORCHESTRATOR-03 — ⚑ STRUCTURAL: Barrie and Orillia are bare spine rows in the crosswalk
**Found by:** orchestrator, 2026-08-19. **Confidence: HIGH (read from our own repo).**
**Disposition: STRUCTURAL GAP — the largest single thing this sweep has found so far.**

**The matcher routes them correctly.** `scripts/locale_match.py` → `areas_in_text("I live in
Barrie")` returns `['simcoe']`; so does Orillia. The slice header lists **18** municipalities and
the slice prose says in three separate places that the County still delivers their social services.
**So a Barrie family does reach the Simcoe slice.** That part works.

**But `data/geography_crosswalk.csv` carries Barrie and Orillia as SPINE ROWS from session S1:**

```
Barrie,single_tier,City,,,,,,,,,,2026-08-12,high,"Spine row (session S1) …",false
Orillia,single_tier,City,,,,,,,,,,2026-08-12,high,"Spine row (session S1) …",false
```

`upper_tier` · `service_area` · `cmsm` · `dso_region` · `oh_athome_region` · `ctc_name` ·
`school_boards` · `everyday_names` are **all empty**, and `covered` is **false**.

**Measured consequence in the served artefact.** `alpha_context_slice_simcoe.txt` renders
`# geography_crosswalk (16 rows)` — the 16 lower-tier members. **Barrie and Orillia have no
per-municipality routing record at all**, in the service area's two largest cities.

So for a Barrie or Orillia family the model has the Simcoe programme list and the narrative prose,
but **no crosswalk row telling it their DSO is Central East, their Passport agency is Catulpa, their
children's treatment network is CTNSY, their home-care region is North Simcoe Muskoka (per
ORCHESTRATOR-01), or which school boards serve them.** Every other municipality in the area has all
of that. It is a silent asymmetry: nothing errors, the answer is just thinner for the two places
most families live.

**Proposed fix (for the build session, NOT applied here):** fill both spine rows the way the 16
members are filled — `service_area` = County of Simcoe, `cmsm` = County of Simcoe (SSM),
`dso_region` = Central East Region (DSO CER, operated by YSSN), `oh_athome_region` = North Simcoe
Muskoka, `ctc_name` = CTNSY, `school_boards` = Simcoe County DSB|Simcoe Muskoka Catholic DSB|CS
Viamonde|CSC MonAvenir, `covered` = true — while keeping `municipality_type` = single_tier and
`upper_tier` empty, because **they are genuinely not county members**. The bridge sentence differs
from the members': not "the County of Simcoe, which Barrie is part of", but the separated-city
form the slice prose already uses.

**⚠ Gate consequence.** `covered` flips drive the derived area enumerations in
`build_alpha_context.py` (`_local_area_breakdown`), and those render into **CORE**. Flipping Barrie
and Orillia to `covered=true` therefore rewrites every user's prefix → **FULL gate**, not a narrow
one. Batch it with any other core-touching work rather than paying for it twice. Flag to the owner
before the build: it is also a **coverage-count change** (the covered-municipality count moves),
which `check_coverage_sync.py` will enforce against the prompt's hand-written coverage prose.

**Open question for the build, not settled here:** whether `covered=true` is the right encoding at
all, or whether the two cities should stay `covered=false` with their regional-body columns filled.
The columns being empty is unambiguously wrong; the `covered` flag is a judgement call about what
the flag means, and it belongs to the owner.

---

## ORCHESTRATOR-04 — ⚑ CROSS-AREA STRUCTURAL: we carry ZERO epilepsy and ZERO home-delivered-meals rows, province-wide
**Found by:** orchestrator, 2026-08-19, acting on the Hamilton Fable critic's cross-area alert.
**Confidence: HIGH (measured against `data/`).** **Disposition: STRUCTURAL — escalate beyond Simcoe.**

Hamilton's critic reported both axes as zero-coverage in that sweep. Checked here against the whole
of Layer 1, not just Simcoe:

```
grep -inE "epilep|meals on wheels|meal delivery|home-delivered" data/local_resources.csv data/programs.csv
→ ONE hit, and it is a false positive: loc_woodgreen, matched on the substring "meal" inside
  ordinary prose. No epilepsy agency. No meal-delivery row. In any area.
```

So this is **not a Simcoe gap and not a Hamilton gap — it is a Layer 1 gap in all six covered
areas.** Two consequences:

1. **Simcoe's sweep must not "fix" it for Simcoe alone.** Assigned explicitly to finder 02 (the
   community index owns both surfaces). But whatever Simcoe finds, the same two axes need running
   against Toronto, Hamilton, Peel, Halton and York before any of them is called converged.
2. **The meals axis is a scope trap, and that is probably why it is empty.** "Meals on Wheels" reads
   as a seniors programme, so a disability-shaped sweep skips it — the same failure that hid three
   in-scope 18+ Toronto programmes under `/seniors-services/` URLs. Many Ontario community-support
   agencies gate meals on *"adults with a physical disability or a chronic condition"* with **no age
   floor**, which is squarely our 0–65 population. The filter is the eligibility sentence, never the
   programme's name — the single most-repeated finding in this project.
3. **The epilepsy axis is a catchment trap.** Ontario's epilepsy agencies are independent regional
   chapters with hard catchment lines and real gaps between them; "Epilepsy Ontario" is a
   federation, not a service. Naming the wrong chapter is worse than naming none, so the catchment
   must be quoted from the agency's own page.

**Not fixable in this sweep** — recorded so W1/W2 inherit it rather than rediscovering it a third
time. This is the same class of finding as the Toronto critic's four zero-coverage categories,
which is why this sweep has a finder assigned to those four by name.

---
## FROM FINDER 02 (community index / 211) — 2026-08-19

### C02-1. The Simcoe community directory has MOVED. Any stored `*.cioc.ca` URL for Simcoe is stale.
`simcoecounty.cioc.ca` (and `simcoe.cioc.ca`, which 301s to it) is now a **relaunch stub**, not an
index. Its own notice states: "211 Central East Ontario has transitioned its community directories
to a new location. Search for Community Services in Central East Ontario at **cc.search211.ca**".
The live index is `https://cc.search211.ca/`.
**Action:** repoint any Simcoe directory URL to cc.search211.ca. Per the standing rule, treat the
old host's 404s on `/pages/search-widgets`, `/topics.asp`, `/sitemap.xml` as MOVED, not ended.

### C02-2. `community_info_211` for Simcoe = Community Connection, and it is NOT a 211central.ca body.
Community Connection, 199 Campbell Street, Collingwood ON L9Y 4J9, 705-444-0040.
Call/text **2-1-1** 24/7; alternate **1-877-330-3213** (their own note: "Some prepaid phones or VoIP
phone services cannot dial our three-digit phone number"). Founded 1969, internationally accredited.
Do not attribute Simcoe's 211 coverage to 211central.ca — that platform serves the Toronto/York side.

### C02-3. OH atHome NSM / Central split — a SOURCE-STATED boundary line, medium confidence.
The carried row `loc_oh_athome_nsm` has an unsettled southern boundary. The Canadian Red Cross
Simcoe Muskoka Meals on Wheels record states its residency rule as:
> "must live **north of Hwy 89** for all programs, **consistent with the Ontario Health atHome boundary**."
Independently consistent with CHATS (an Aurora/York body) describing its Simcoe catchment as
"York Region and **South Simcoe**".
**Confidence: medium, and deliberately not upgraded** — this is the Red Cross describing its OWN
program boundary and *citing* the OH atHome line, not OH atHome stating it. It is a strong lead for
which municipalities route Central vs NSM (Hwy 89 runs east–west across south Simcoe, putting
Adjala-Tosorontio / New Tecumseth / Bradford West Gwillimbury and part of Innisfil on the south
side), but it should be confirmed against an OH atHome source before it is written into data/.

### C02-4. Epilepsy: the Barrie office has CLOSED, and no chapter claims Simcoe.
The 211 record for Epilepsy Ontario [Central East] — York Region Branch carries
`Service Area(s): Simcoe County | York Region` and comments "**Barrie office has closed.**"
But Epilepsy York Region's own catchment page lists AREAS SERVED as Aurora, East Gwillimbury,
Georgina, King Township, Markham, Newmarket, Richmond Hill, Vaughan, Whitchurch-Stouffville —
**no Simcoe municipality**. If Antonio ever adds an epilepsy row for Simcoe, it must be recorded as
a fallback to a York-based agency, not as local coverage. Full absence method in record 26 of
`02_211index_extract.md`.

### C02-5. MCCSS regional office for Simcoe ACSD / SSAH / Enhanced Respite = NEWMARKET.
The 211 record for "Assistance for Children with Disabilities, Enhanced Respite and Special Services
programs" gives `Service Area(s): Simcoe County | York Region` with the regional office at
**17215 Leslie St Unit 101, Newmarket ON L3Y 8E4 · 905-868-8900 · toll-free 1-877-669-6658**.
Relevant if any carried ACSD/SSAH row routes Simcoe families elsewhere.

### C02-6. Watch item, not a correction: `northsimcoemuskokahealthline.ca` is unreachable.
DNS resolves (216.254.158.73) but https/http/www/deep-path all time out. **I am NOT asserting it is
dead** — fetch-only is not a verified absence, and Wayback CDX was offline all session so I could
not date it. If any carried row cites a northsimcoemuskokahealthline.ca URL, it needs a browser check.

---

# FROM FINDER 03 — CMSM MODALITY (simcoe.ca)

### C03-1. `prog_simcoe_discretionary_benefits` — the governing sentence is a CLOSED door, and we should carry it as such.
The County's own wording gates the discretionary menu to recipients only:
"**People in receipt of Ontario Works or Ontario Disability Support assistance** may be eligible for
other discretionary benefits such as: Dental care for adults · Vision care for adults · Dentures ·
**Prosthetic devices** · Other items required for health related reasons."
This **matches Toronto's finding** — non-recipients are outside the discretionary door. ODSP
recipients ARE inside it, which is the fact that matters most for our population.
**BUT** Simcoe publishes a separate named route Toronto did not have, and we do not carry it:
"Assistance is available to help **low income and non social assistance recipients** with expenses for
the following health related items: Eyeglasses · Dentures · Emergency Dental."
Both from https://simcoe.ca/residents/ontario-works/benefits/ and
https://simcoe.ca/residents/ontario-works/programs/ (LOADED-OK).
**Action: DEPTH on the carried row — add the item list, the governing sentence, and the
non-recipient route, so we stop answering "no" to a low-income non-ODSP caregiver.**
Item-level dollar caps are NOT published publicly; they will be in a council report (unworked).

### C03-2. Ontario Renovates — CONFIRMED STILL OPEN. Cap $15,000, year-round, may be waitlisted.
Toronto's equivalent was discontinued c. March 2024 with a live-looking page, so this was verified
positively rather than assumed. County wording:
"Funding of up to **$15,000 per unit** is available. Accessibility modifications are particularly
beneficial for seniors to allow them to 'age in place' and **persons with disabilities who require unit
modifications**." · "Application intake for urgent home repairs and accessibility modifications is
**year round**; however, as funding is limited, **applicants may be placed on a waitlist**."
https://simcoe.ca/residents/housing/affordable-housing-programs/ — LOADED-OK
**Action: check our row carries the $15,000 cap and the year-round-with-waitlist status.**

### C03-3. `prog` RGI / Subsidized Housing — three additions to the carried row.
From https://simcoe.ca/residents/housing/access-to-housing/ (LOADED-OK):
- **Barrier-Free stream (NEW):** "The County of Simcoe offers **modified or Barrier-Free (BF) units,
  which are identified on housing applications**… **If you or someone you are assisting requires a
  modified or barrier-free unit, please contact Simcoe County Housing Corporation at
  705-725-7215, then press 3.**" Note the page addresses the caregiver directly.
- **Eligibility detail:** household member **16+**; **assets may not exceed $50,000**; homeowners must
  agree to sell within six months of being housed.
- **Stock:** SCHC "owns and operates **1,292 RGI units, and 360 affordable units**, countywide, and
  maintains a **Centralized Waitlist**." An **Indigenous secondary programme** has its own application.

### C03-4. COHB in Simcoe is CLOSED — a caregiver must not be sent to apply.
"The County of Simcoe's current COHB allocation for **Year 5 has been fully allocated and the program
is currently closed to new applications**." Existing recipients → Ontario Ministry of Finance
**1-888-544-5101** / **1-800-263-7776 (TTY)**.
https://simcoe.ca/residents/housing/access-to-housing/ (COHB tab) — LOADED-OK
The brief warned not to assume the programme is healthy just because it exists. It is not.

### C03-5. `loc_county_of_simcoe_social_community_services` — SEVEN OW offices, one shared phone.
All offices: **705-722-3132**. Hours Mon–Fri 8:30–4:30.
Alliston 39 Victoria St E · Barrie 136 Bayfield St 4th Fl · Bradford 151 Simcoe Rd Unit 1 L3Z 4P7
(closed 12–1pm) · Collingwood 485 Second St · Orillia 250 West St N Unit 6 · Midland 9226 Hwy 93
Unit 109 · **Angus sub-office 199 Mill St — by appointment only, document drop-off requires an
appointment**. Per-office emails follow `<town>owoffice@simcoe.ca`.
Mailing: 1110 Highway 26, Midhurst L9X 1N6. Repayments: owpayments@simcoe.ca
https://simcoe.ca/residents/ontario-works/contact/ — LOADED-OK

### C03-6. Empower Simcoe — we are missing its Housing Resource Centre function, and its SOUTH SIMCOE counterpart entirely.
The County designates Housing Resource Centres providing "Resources to assist with securing and
maintaining housing · Weekly housing list of available rentals · Landlord/tenant mediation ·
Referrals to community services · Referrals to the Redwood Furniture Bank":
- **Empower Simcoe** — Barrie, Orillia, Collingwood, Midland — **(705) 739-0485** (carried org, new function + phone)
- **CONTACT Community Services** — Alliston, Bradford, South Simcoe — **(705) 435-4900** — **NOT IN OUR INVENTORY**
https://simcoe.ca/residents/housing/access-to-housing/ — LOADED-OK

### C03-7. Respite routing split (child side) — Catulpa vs Empower Simcoe, by municipality.
County's own table, verbatim:
- "**Orillia, Midland, Collingwood, Alliston areas: Catulpa Community Services — 705-733-3227 ext. 2282**"
- "**Barrie, Innisfil, Bradford, Angus areas: Empower Simcoe — 705-726-9082 ext. 2259**"
Respite Care defined as "funding for temporary relief from the physical and emotional demands
involved in caring for a family member who has a disability… in your family's home, in your care
provider's home, or in a community setting."
This is the child-side counterpart of the known respiteservices.com Simcoe host split.
https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK

### C03-8. Carried Early Intervention orgs — add what each is the designated provider OF.
Same page. Empower Simcoe = Infant and Child Development Program (705-726-9082 ext. 2281) ·
**CLH = Simcoe County Resource Consultation Services** (1-888-399-8394) — this answers "who the
County contracts for resource consultation" · Catulpa = FASD Initiative (705-733-3227 ext. 2515) ·
RVH Children's Development Services = Blind Low Vision, Feeding, Infant Hearing, OT, Preschool
Speech & Language, AAC (705-739-5696 / 1-800-675-1979) · CTN = Recreation and Leisure, Spasticity
Management and Orthotics, Seating and Mobility (1-866-377-0286).
"Services are **free** and funded through the County of Simcoe, Ministry of Education…"

### C03-9. SOURCE STALENESS on the County's Early Intervention table — it names a dissolved body.
The Nursing row reads "The **North Simcoe Muskoka Local Health Integration Network (NSM LHIN)** |
705-721-8010 ext. 6006 | healthcareathome.ca". LHINs were wound up; home care is Ontario Health
atHome — as the County's OWN Adult Day Program page correctly states. Not a correction to our data,
but (a) that phone may still be a usable OH atHome NSM children's-nursing contact, and (b) it means
the rest of that table deserves spot-checking before shipping.

### C03-10. Broken link in the County's live A-Z index.
`/a-z-services/` links **`/residents/housing/rent-supplement-housing-allowance/`** under BOTH
"Housing Allowance" and "Rent Supplements". That URL **404s**, and it is **absent from
`page-sitemap.xml` entirely**. Live rent-supplement content sits on `/residents/housing/access-to-housing/`.
Consequence for us: **"Housing Allowance" appears as a distinct named County programme with no
surviving page**, so I could not establish whether it is separate from Rent Supplement. Not claimed
as an absence. Worth one browser check or a call to 705-725-7215.

### C03-11. Rent Supplement excludes group homes — and is currently closed.
"not eligible: rooms for rent, hostels, **group home/congregate living arrangements**, long term care
and retirement homes" · "**Applications are currently closed.**" Subsidy paid directly to the landlord,
"currently 5-years in duration". The congregate-living exclusion directly affects our population.
https://simcoe.ca/residents/housing/access-to-housing/ (Rent Supplement tab) — LOADED-OK

### C03-12. CROSS-MODALITY ALERT for FINDER 02 — 211 Central East has MIGRATED off CIOC.
`simcoecounty.cioc.ca/record/MID0210` returns 200 but: "the record… exists in the database, but
**access to it has been restricted from this area**", plus "**211 Central East Ontario has transitioned
its community directories to a new location.** Search for Community Services in Central East Ontario
at **cc.search211.ca**".
**Anyone enumerating Simcoe through `simcoecounty.cioc.ca`, `simcoebeststart.cioc.ca` or
`centraleastontario.cioc.ca` is sweeping a RETIRED directory and will read restricted records as
absences.** Also: `211ontario.ca` service pages are **JS-only** (curl yields 12 chars of text).
Record owner: Community Connection, 199 Campbell St, Collingwood L9Y 4J9, 705-444-0040 ext 161,
bbyrne@communityconnection.ca

### C03-13. For the MUNICIPAL finder — two items found outside my lane.
- **City of Barrie Property Tax Deferral** — "available to any property owner aged 65 or older
  **and/or any individual who is currently receiving benefits under the Ontario Disability Support
  Program**." Taxes frozen at base-year amount, **interest free**, repaid in full on sale,
  **re-apply every year by August 31**. Service Barrie 705-726-4242, ServiceBarrie@barrie.ca.
  Page updated 2026-02-12. **This fills `property_tax_relief_disability`.**
- **Orillia Wheelchair Limousine Service (OWLS)** — "for those who are **unable to board public
  transit or ride in a taxi and need the assistance of a wheelchair-accessible vehicle**."
  We carry no Orillia specialized transit at all. https://www.orillia.ca/living-here/community/older-adults/

## ORCHESTRATOR-05 — the "north of Hwy 89" line INDEPENDENTLY CORROBORATES the OH atHome split
**Found by:** finder 02 (community index), corroborated by the orchestrator, 2026-08-19.
**Confidence: HIGH.** **Disposition: NO EDIT — a second leg under ORCHESTRATOR-02.**

Finder 02 surfaced a Canadian Red Cross record on `cc.search211.ca` whose catchment prose says a
client *"must live north of Hwy 89 … consistent with the Ontario Health atHome boundary."* The
finder logged it at MEDIUM and deliberately did not upgrade it, on the correct ground that it is
the Red Cross citing the boundary rather than Ontario Health atHome stating it.

**That caution was right, and the fact is nonetheless confirmed — from the other direction.**
Highway 89 runs east–west across southern Simcoe, along the northern edge of Adjala-Tosorontio and
New Tecumseth. "North of Hwy 89" therefore describes **exactly** the set the orchestrator measured
independently against Ontario Health atHome's own postal-code lookup API in ORCHESTRATOR-02: the 13
northern municipalities plus Barrie and Orillia are North Simcoe Muskoka, and Bradford West
Gwillimbury, New Tecumseth and Adjala-Tosorontio are Central.

**Two independent methods, two independent sources, same line.** The split is settled as firmly as
anything in this sweep, and it also gives the answer a *human* form — "north of Highway 89" is how a
family in Alliston will recognise which side of the line they are on, which a list of 16
municipality names does not do.

**Worth carrying in the row's prose, not just its `serves_municipalities` field.**

---

## FINDER-01-MUNICIPAL (lead + 2 sub-agents) — 6 entries, EVERY ONE DIFFED AGAINST `data/programs.csv` FIRST

**Applying the diff rule literally cost me two claims and downgraded a third.** Recorded below with what survived and what did not, because the refutations are as useful as the corrections.

### 01-M-A — `prog_simcoe_linx_plus` — **MOSTLY REFUTED BY OUR OWN ROW. Only 3 facts are actually new.**
- **Row diffed:** `prog_simcoe_linx_plus`. **What it currently says:** "coverage is within ~1 km of LINX routes, so rural townships off the LINX network — Ramara, Adjala-Tosorontio, parts of Tiny — have limited reach… Booking 1-800-263-3199 (Mon-Fri 8-4:30), trips Mon-Fri 5:30a-7p."
- **What I was about to write as "depth not previously captured":** the 1 km corridor limit, the Mon–Fri-only span, the 5:30a–7p window, the booking line and its hours.
- **REFUTED — we already carry all of it,** and our row additionally names *which* townships fall outside the corridor, which the County's own page does not. **Our row is better than the source on this point.**
- **What genuinely IS new (3 facts, from https://simcoe.ca/residents/linx-transit/accessible-transit/ — LOADED-OK):**
  1. Wheelchair/scooter limit **42″ × 30″, combined passenger + device max 600 lbs**.
  2. Shared-ride exposure — "you can expect to be on our vehicles **up to 80 minutes** before you arrive to your destination".
  3. Fee structure for missed trips — late cancellation **$3.00**, no-show **$5.00**, "**A LINX Smartcard cannot be used to pay the no show/late cancellation fee**", and 4 in a calendar month = 5-day suspension.
- **Why fact 1 matters beyond LINX:** Barrie's own specialized service (a NEW row, see the extract) allows **800 lbs** combined. A wheelchair user between 600 and 800 lbs combined qualifies for one service and not the other, in the same service area. That is a real, checkable difference and neither page mentions the other.

### 01-M-B — `prog_simcoe_linx_support_person` — CONFIRMED LIVE + 2 genuinely new barrier facts
- **Row diffed:** `prog_simcoe_linx_support_person`. **What it currently says:** "Legal basis: AODA Integrated Accessibility Standards (O. Reg. 191/11, Transportation Standards)… Applies to both LINX conventional and specialized service. Submit to the County Transit Department (1110 Highway 26, Midhurst) or call 705-735-6901."
- **Confirmed:** catchment, submission address and phone all still correct. Eligibility prose now captured verbatim: "The program is open to anyone who, **due to a disability, cannot travel independently** on conventional or specialized transit service."
- **NEW fact 1 — a gate our row does not mention:** the application "**should be completed by a health care professional**" from a fixed list of 11 designations (physician · NP · RN · psychologist/psychiatrist · physiotherapist · OT · optometrist/ophthalmologist · Registered Social Worker (OCSWSSW) · Developmental Services Resource Centre Service Coordinator · CCAC Care Coordinator · Certified Orientation and Mobility Specialist).
- **NEW fact 2 — the cost behind the "free" card:** "There is no fee for your first card" BUT "**Simcoe County LINX Transit will not reimburse any fees charged by a health care professional.**" A family may pay out of pocket for the assessment that unlocks a free card. That belongs in the row.
- **PHRASING TRAP ON THE COUNTY'S PAGE (not an error in our data):** the signatory list still names "**CCAC Care Coordinator**". CCACs were dissolved in 2017 (→ LHINs → Ontario Health atHome). **Do not copy "CCAC" into our row** — a caregiver will go looking for a body that has not existed for nine years. Method: full page load, https://simcoe.ca/residents/linx-transit/accessible-transit/support-persons-linx/ — LOADED-OK.

### 01-M-C — `prog_sgb_transitplus` — **CLOSES AN OPEN ITEM IN OUR OWN ROW, and opens a source conflict**
- **Row diffed:** `prog_sgb_transitplus`. **What it currently says:** "operated by Landmark Bus Lines… Disability hook = functional eligibility with health-professional sign-off. Do NOT extend the catchment beyond the three SGB municipalities. **Confirm the standalone application URL/phone at refresh** (overview points at the Wasaga Beach transit hub…)."
- **THE OPEN ITEM IS NOW CLOSED.** Application submission: **reserve.st@landmarkbus.com**, by mail, or in person at Landmark's Office. Out-of-area trips **705-721-3313**. TransitPLUS fax **705-443-4077**. Our row's own instruction to confirm these at refresh can be discharged.
- **Confirmed unchanged:** the three-municipality catchment and the health-professional sign-off both hold ("you must complete section A and have a **health care professional complete section B**").
- **New operational facts:** runs **7 days a week, 7:00 a.m.–9:00 p.m.**; fares Adults $2.25 / Seniors 60+ and Students $1.75; "**fares are currently cash only** and exact change is required"; and a grandfathering clause that matters to existing clients — "**Active Red Cross clients who are currently using accessible services within Collingwood will not be required to reapply for TransitPLUS.**" The service is actively **replacing** the Red Cross specialized service and Collingwood's subsidised accessible taxi.
- **⚠ SOURCE CONFLICT — DO NOT SHIP EITHER FIGURE.** Two partner municipalities publish contradictory companion-fare rules for the *same service*: **Collingwood** — "**Companions and Service Animals ride free with registered clients.**" **Wasaga Beach** — "A support person can travel for free with confirmed eligibility… **All companions must each pay the same one way fare as the customer.**" Both LOADED-OK. These cannot both be true and the difference is money on every trip. **Resolve with Landmark (reserve.st@landmarkbus.com), not by preferring a page.**

### 01-M-D — `prog_oro_medonte_rec_assist` — **THE INTAKE ROUTE MAY BE WRONG IN OUR ROW**
- **Row diffed:** `prog_oro_medonte_rec_assist`. **What it currently says:** "administered via We Are The Villagers (Policy POL-PR-014). Amounts/covered-programs not published on the township page (medium). Township admin 705-487-2171."
- **PARTLY REFUTED:** we already know about We Are The Villagers, so that is not new. **What needs checking is the ROUTE field, not the notes.** The Township now states twice, verbatim: "**We Are The Villagers will manage and distribute the recreation fee assistance funds on behalf of the Township**" and "**How to Apply — Residents can apply directly through the We Are The Villagers website.**" If our row's how-to-apply sends a family to the Township or to 705-487-2171 as the application route, that is a live wrong turn.
- **CONFIRMED as still accurate:** "Amounts/covered-programs not published on the township page" — still true, no dollar figure is published. Our medium confidence is correctly calibrated.
- Method: full page load, https://www.oro-medonte.ca/playing-here/recreational-programs/recreation-fee-assistance-program/ — LOADED-OK. Found by SUB-NORTH.

### 01-M-E — `prog_tiny_affordable_rec` — one genuinely new limb; the rest we already carry
- **Row diffed:** `prog_tiny_affordable_rec`. **What it currently says:** "$500/family/yr tiered, first-come-first-served; financial info submitted to the partner We Are The Villagers (also Jumpstart + Youth Reach). Allocation-limited (annual pool)."
- **REFUTED as new:** the $500/family/year cap, the tiering, first-come-first-served, We Are The Villagers, Jumpstart and Youth Reach — **all already in our row.** Our row is accurate.
- **GENUINELY NEW — a second, separate limb we do not carry:** "**Through the Affordable Recreation Program, you can delay payment of registration fees until three weeks before your program starts.**" This is a **fee deferral**, operationally distinct from a discount: it lets a family hold a camp or program spot before the money exists. For a family on ODSP waiting on a payment date, that is often the binding constraint rather than the subsidy itself.
- **Also new:** apply "**at least 2 weeks before your program's start date**"; approval arrives as "a credit on your Play Portal account" and "**the credit must be used before December 31 of the current year**"; the tier schedule is 100% / 75% / 50% / 25% for the 1st through 4th registrant, one activity each, "allocated first to the program with the highest value".
- Method: full page load (Drupal, captured from source HTML), https://www.tiny.ca/recreation-community/programs-and-registration/affordable-recreation-program — LOADED-OK. Found by SUB-NORTH.

### 01-M-F — `prog_collingwood_affordable_rec` — **URL REPOINT, discharging our row's own refresh instruction**
- **Row diffed:** `prog_collingwood_affordable_rec`. **What it currently says:** "$150/person/12mo, 100% subsidy, financial-need verified via a partner health/social agency. **Medium pending an exact program-page URL** (overview points at the town site root; a recreation-assistance overview PDF exists at collingwood.ca/sites/default/files/…/recreation_assistance_overview.pdf — **capture the stable page at refresh**)."
- **THE STABLE PAGE IS `https://www.collingwood.ca/recreation` — LOADED-OK.** That discharges the refresh instruction and should let the row move off medium.
- **CONFIRMED still live.** Newly captured scope of eligible uses: "**swim or public skate passes, swimming lessons, and Museum day-camps as well as community recreation or minor sports delivered in Collingwood recreation facilities**".
- **NOT confirmed:** the "$150/person/12mo, 100% subsidy" figures do not appear in the web text — the page says only "eligible households can access financial credit". The two figures may come from the older PDF. **Two linked PDFs were NOT loaded** ("Affordable Recreation Policy Overview [PDF/131KB]", "Affordable Recreation Application Form [PDF/136KB]") and are the remaining place both the dollar figures and any disability hook could live. **One follow-up fetch would settle both.** Found by SUB-SOUTHWEST.

### 01-M-G — `prog_innisfil_fair` — **NO CORRECTION NEEDED; our row is accurate**
- **Row diffed:** `prog_innisfil_fair`. **What it currently says:** "25% / $200-per-participant cap; need-based, no-refusal-for-inability-to-pay."
- **Every element confirmed verbatim** against https://www.innisfil.ca/community-recreation/recreation-wellness-programs/registered-programs/fee-assistance-program — LOADED-OK: "up to 25% toward Town program registration fees, with a total of **$200 per year, per participant**" and "**we do not turn down any applicants due to an inability to pay**".
- **Minor additions only:** apply "at least **two weeks** before the beginning of your activity or program"; response "within approximately **10 business days**". Recorded for completeness, not as a correction.

### 01-M-H — `prog_barrie_attendant_card` — **OUR ROW'S OPEN QUESTION IS STILL OPEN. I did NOT resolve it.**
- **Row diffed:** `prog_barrie_attendant_card`. **What it currently says:** "The city page does not state a card fee, validity period, or whether a health-professional certification is required — **verify on the application form on the next refresh pass.** Attendant must be 12+."
- **Still unresolved.** I loaded the attendant-card page and the specialized-transit page (both LOADED-OK) and neither states a card fee, a validity period, or a certification requirement. **I did not load the application form itself**, which is where our row correctly says the answer lives. Recording this so the open item is not mistaken for closed by the volume of Barrie material in this sweep.
- **Confirmed:** "Attendant must be 12+" is right — the specialized-transit page states "An Attendant must be 12 years of age or older and capable to meeting all your needs."
- **New context worth attaching to the row:** on Barrie's specialized service an attendant can be **compelled**, not merely permitted — "If it is determined in your application that you require an Attendant, an Attendant must accompany you on all trips. **You must provide your own Attendant.**" A family that cannot supply one may be unable to use the service at all. That is a materially different picture from "an attendant may ride free".
