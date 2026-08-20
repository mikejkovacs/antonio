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

## FINDER-07-BLINDSPOTS (lead + 2 sub-agents) — 2026-08-19

Per the diff rule at the top of this file, every entry below names the row id it was diffed against and
quotes what that row currently says. I read both school-board rows and the Catulpa row out of
`data/local_resources.csv` **before** the sub-agents went hunting, so the direction of the check is
row-first, world-second.

### 07-A — `loc_csviamonde_specialed` AND `loc_cscmonavenir_specialed` — **BOTH French-language school boards cover Simcoe; both rows say Hamilton only**
**Found by:** sub-agent B (francophone axis). **Confidence: HIGH.** **Disposition: CORRECTION (row edit, both rows).**

**What we carry.** Both rows have `serves_municipalities = Hamilton` and nothing else:
- `loc_csviamonde_specialed` — Conseil scolaire Viamonde · `service_system_region = Region-wide (Ontario peninsula / Greater Golden Horseshoe)` · notes: *"French-language PUBLIC board; REGION-WIDE (Hamilton is within territory, not Hamilton-specific)"*
- `loc_cscmonavenir_specialed` — CSC MonAvenir · `service_system_region = Region-wide (Niagara to Peterborough)` · notes: *"French-language CATHOLIC board; REGION-WIDE (Hamilton within territory)"*

**This is an UNDER-STATEMENT, not an error.** Both rows' own `notes` already concede the boards are
region-wide and that Hamilton is merely *within* territory. The rows were written during the Hamilton
onboarding and never re-scoped. This is exactly the failure mode method finding 6 predicts: **area-by-area
onboarding creates catchment errors on rows we already carry.** The rows are not wrong about Hamilton;
they are silent about everywhere else, and a Simcoe francophone family querying special education
currently matches nothing.

**What is true.** Both boards have Simcoe County in territory, with named schools at published addresses.

**Evidence — CSC MonAvenir**, enumerated from the board's own `ecole` custom post type via WordPress REST
(`https://cscmonavenir.ca/wp-json/wp/v2/ecole?per_page=100` — LOADED-OK, 62 schools returned). Seven are
in the County of Simcoe service area:

| School | Municipality |
|---|---|
| École secondaire catholique **Nouvelle-Alliance** (family hub) | **Barrie** |
| École élémentaire catholique **Frère-André** | **Barrie** |
| École élémentaire catholique **Samuel-de-Champlain** | **Orillia** |
| École élémentaire catholique **Notre-Dame-de-la-Huronie** | **Collingwood** |
| École élémentaire catholique **Saint-Louis** | **Penetanguishene** |
| École élémentaire catholique **Sainte-Croix** | **Tiny** (Lafontaine) |
| École élémentaire catholique **Marguerite-Bourgeois** | **Borden** (CFB Borden, Essa Twp) |

Corroborated **independently of the school list** in the board's own special-education annual report,
which names **Simcoe** as one of its coordinated-service-planning *"zones de prestation"*, served by the
**Réseau de traitement des enfants de Simcoe-York** (i.e. CTNSY, which we carry as `loc_ctn_simcoe_york`)
at **165 Ferris Lane, Barrie ON L4M 2Y1, 705-719-4795**. Two independent artefacts on the same domain.

**Evidence — Conseil scolaire Viamonde**, enumerated from `https://csviamonde.ca/sitemap/pages/sitemap.xml`
(LOADED-OK), each school fiche then loaded:

| School | Address | Grades |
|---|---|---|
| **École secondaire Le Caron** | 22, rue John, **Penetanguishene** ON L9M 1N8 · 705 549-3202 · lecaron@csviamonde.ca | 7–12 |
| **École secondaire Roméo-Dallaire** | 736, chemin Essa, **Barrie** ON L4N 9E9 · 705 792-2341 · romeodallaire@csviamonde.ca | 7–12 |

**Recommended edit.** Add at minimum **Barrie · Orillia · Penetanguishene · Tiny · Collingwood · Essa
(Borden)** to both rows. In practice the correct value is the whole county for both, because there is
exactly one French Catholic and one French public board covering Simcoe — there is no alternative
French-language board a family could be routed to instead.

**⚠ SCOPE WARNING FOR THE ORCHESTRATOR — this is bigger than Simcoe.** These two rows are region-wide
bodies whose territories span roughly Windsor→Peterborough (Viamonde) and Niagara→Peterborough incl.
Simcoe (MonAvenir). **The same under-statement will be live in Peel, York and every other area on this
sweep**, and fixing it only for Simcoe would leave the identical hole everywhere else. Treat as a
cross-area structural correction, not a Simcoe one.

**Caveat, stated honestly:** sub-agent B was killed by a host sleep partway through and its Viamonde
**elementary** enumeration was incomplete — the two secondary schools above are what it had confirmed.
That does not weaken the correction (two named Simcoe schools with addresses and phones settle it), but
the full Viamonde Simcoe school list is not yet in hand.

### 07-B — `loc_catulpa_passport` materially understates Catulpa's Simcoe roles
**Found by:** finder 07 (lead). **Confidence: HIGH on the roles; MEDIUM on their eligibility.** **Disposition: DEPTH (row enrichment), not a factual correction.**

**Row diffed:** `loc_catulpa_passport`. **What it currently says:** *"Catulpa is the agency that runs the
Passport program for Simcoe County — once DSO Central East confirms your adult…"* — the Passport role and
nothing else.

**NOT REFUTED — the row is accurate as far as it goes.** Catulpa really is the Simcoe Passport agency.
The issue is scope: the County of Simcoe's own current Early Intervention contacts table
(https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK, page live in
simcoe.ca's `page-sitemap.xml` with `lastmod 2026-08-19`) assigns Catulpa **two further Simcoe roles we
do not record**:
- **FASD Initiative** — 705-733-3227 ext. 2515
- **Respite Care (South)** — 705-733-3227 ext. 2282

**Plus, from Catulpa's own site** (https://www.catulpa.on.ca/programs/passport-program — LOADED-OK;
Webflow header "Last Published: Wed Aug 05 2026"), three operational facts the row lacks:
- Quoted eligibility: *"Passport Program support through Catulpa Community Support Services is available to Simcoe County adults (18 years of age and older) who have been successfully referred through Developmental Services Ontario (DSO), Central East Region."*
- **Brokers may charge "up to 10 per cent of the amount spent"** — a real cost to a family, unrecorded.
- Direct Funding Workers are allocated **by recipient surname**: A–F Christina Beaudin-Burdick (cburdick@catulpa.on.ca) · G–M Melina McKay (mmckay@catulpa.on.ca) · N–Z Breanna Lucas (blucas@catulpa.on.ca).
- Catulpa also holds the county's **Direct Support Provider registry** — coordinator-held, not published: *"Direct Support Providers register with Catulpa Community Support Services and a Coordinator will provide their profiles to people seeking support."* Route: **Angie Bridekirk, 705-733-3227 ext. 2235, abridekirk@catulpa.on.ca**. Respite: catulparespite@catulpa.on.ca.

**Eligibility caveat:** the FASD and respite-south roles are named on the County page **without** eligibility
prose. Those two need Catulpa's own pages before they become rows; the Passport enrichments above are ready.

### 07-C — `prog_icdp` has no Simcoe delivery agent; it is EMPOWER SIMCOE
**Found by:** finder 07 (lead). **Confidence: HIGH.** **Disposition: DEPTH (attach local delivery agent).**

**Row diffed:** `prog_icdp` (Infant and Child Development Program). **What it currently says:** *"A free
early-development program for children from birth to school entry who have, or are at risk of, a
developmental delay. It's mostly home-based — a consultant works with you and your…"* — a provincial
description with **no local delivery agent named for Simcoe**.

**What is true.** In Simcoe County the program is delivered by **Empower Simcoe**, at
**705-726-9082 ext. 2281**.

**Evidence — two independent sources agreeing on agency AND phone:**
1. County of Simcoe Early Intervention contacts table (LOADED-OK) — "Infant and Child Development | Empower Simcoe | 705-726-9082 ext. 2281".
2. Empower Simcoe's own programme page (https://www.empowersimcoe.ca/family-services/ — LOADED-OK **via a real Chrome browser**; WebFetch and curl both hit a Cloudflare managed challenge on this host, which per method finding 1 is a blocked fetch, not a thin page). It publishes its own eligibility: *"Families with infants or young children who have a developmental delay or are at high risk of experiencing a development delay · Ages zero to school-entry · **Resident of Simcoe County**"* — and the same extension, 705-726-9082 ext. 2281.

**Also worth attaching:** the worker "assist[s] with accessing funding resources that your child may be
eligible for" and provides transition-to-school support — i.e. this is a benefits-navigation touchpoint,
not only a therapy referral.

### 07-D — a STALE BODY NAME on a live County page (not a correction to us — flagged so nobody "fixes" our row to match)
**Found by:** finder 07 (lead). **Confidence: HIGH.** **Disposition: NO ACTION on `data/`.**

The County of Simcoe's current Early Intervention contacts page still lists **"NSM LHIN"** as the nursing
contact (705-721-8010 ext. 6006). LHINs were dissolved; the body is **Ontario Health atHome — North
Simcoe Muskoka**, which we already carry correctly as `loc_oh_athome_nsm`. **Our row is right and their
page is stale.** Recording it so a later pass does not "correct" our row toward the County's wording.
The phone may still route — unverified.

---

# FROM FINDER 04 — PROVINCIAL PROGRAMME → LOCAL DELIVERY AGENT — 2026-08-19

**Diff-rule compliance:** every entry below names the row id it was diffed against and quotes what that
row currently says, read out of `data/local_resources.csv` **before** the world was consulted. Two of my
candidate corrections died on that diff and are recorded as REFUTED at the end rather than deleted.

### C04-1. `loc_empower_simcoe` — Empower Simcoe is the SPONSORING AGENCY of the Simcoe County Infant and Child Development Program, and our row does not say so. ★
**Row diffed:** `loc_empower_simcoe`. **What it currently says** — `plain_language_summary`: "supporting
people with intellectual/developmental disabilities through group living and supported independent living,
community participation, respite, regional housing support, and a preschool/EarlyON division";
`notes`: "County-wide DD service provider (residential / SIL / community participation / respite /
Regional Housing Support / preschool)". **The Infant and Child Development Program appears nowhere in
either field**, and `administers_programs` is empty.

**What is true.** The **Ontario Association of Infant and Child Development member directory** — the
directory ontario.ca's own ICDP page sends families to — carries a member record whose fields read:

```
Simcoe County Infant and Child Development Program        (city: Barrie)
Address:   39 Fraser Court, Barrie, ON, L4N 5J5
Phone 1:   705-726-9082 ext. 2281        Fax 1: 705-720-1083
Area:      Simcoe County
Includes:  Alliston, Barrie, Bradford, Collingwood, Innisfil, Midland, Orillia, Penetanguishene
Manager Supports and Services: Michele Kapteyn, ext. 2377, mkapteyn@empowersimcoe.ca
                    Supervisor: Corrie Patton, ext. 2292, cpatton@empowersimcoe.ca
Sponsoring Agency:  Empower Simcoe
```

**Why the evidence is strong.** 39 Fraser Court and 705-726-9082 are **already** `loc_empower_simcoe`'s
carried address and phone — reproduced here by an independent provincial association, along with two
`@empowersimcoe.ca` staff emails. This is not a name match; it is the same organisation.

**Proposed edit:** add the ICDP designation to `loc_empower_simcoe`'s summary/notes (and, if a
`prog_icdp`-linked local row is wanted, `administers_programs`). **Why it matters:** `prog_icdp` is a
carried provincial row with no Simcoe delivery agent attached, so today a Simcoe family asking "who do I
call about my baby's development" cannot be routed. **Confidence: HIGH.**
**URL:** https://www.oaicd.ca/memberdirectory/simcoecountyinfantandchilddevelopmentprogram — LOADED-OK.

### C04-2. `loc_erinoakkids` catchment omits Simcoe and York, but the MINISTRY lists it as an OAP provider for both.
**Row diffed:** `loc_erinoakkids`. **What it currently says** — `serves_municipalities` =
`Mississauga|Brampton|Caledon|Oakville|Burlington|Milton|Halton Hills`; `service_system_region` =
`Peel, Halton, Dufferin`; `notes` = "Serves Peel + Halton + Dufferin (some services Waterloo/Wellington)".
**Simcoe and York are absent from all three.**

**What is true.** ontario.ca's Caregiver-Mediated Early Years provider table (last updated **2026-05-08**)
lists ErinoakKids delivering **ESI/SCERTS** with areas "**York, Simcoe**, Peel, Halton, Dufferin/Wellington,
Waterloo" — intake 905-855-2690 ext. 1 / 1-877-374-6625 ext. 1.

**This is the ~18%-of-a-provider-sample pattern the runbook warns about**: a body onboarded during Peel
whose catchment genuinely reaches the area now being swept. **Confidence: HIGH** (ministry table).
**Proposed edit:** extend `serves_municipalities` to the Simcoe (and York) municipalities **for the OAP
CMEY stream**, and say in `notes` that the reach is stream-specific — ErinoakKids is not a general
children's treatment centre for Simcoe (CTNSY/RVH are). Do not over-extend it.
**URL:** https://www.ontario.ca/page/ontario-autism-program-caregiver-mediated-early-years-programs — LOADED-OK.

### C04-3. `loc_catulpa_passport` — Catulpa is ALSO the OAP Foundational Family Services provider for Simcoe, on a different extension.
**Row diffed:** `loc_catulpa_passport`. **What it currently says** — `phone` = `705-733-3227`;
`administers_programs` = `prog_passport_baseline|prog_passport_full`; `plain_language_summary` ends
"Catulpa also supports children, youth and families with respite, **autism case management** and early
intervention across the county." So the row gestures at autism work but **does not carry the OAP
Foundational Family Services designation, its extension, or its OAP URL**.

**What is true.** ontario.ca's Foundational Family Services provider table (last updated **2026-04-02**)
lists **Catulpa Community Support Services, 165 Ferris Lane Barrie, 705-733-3227 ext. 2099**, website
`https://www.catulpa.on.ca/programs/ontario-autism-program`, Region: Central. Eligibility, verbatim:
"Everyone registered in the Ontario Autism Program is eligible to receive foundational family services."

**Proposed edit:** add the FFS designation, **ext. 2099**, and the OAP URL. **Why it matters:** FFS is the
one OAP benefit available to *every* registered family with no waitlist and no funding allocation — it is
the highest-yield thing to tell a newly-registered Simcoe family, and we currently cannot name who
delivers it. **Confidence: HIGH.**

### C04-4. `loc_ysan` has an EMPTY phone and intake_url, and does not say which OAP streams it delivers.
**Row diffed:** `loc_ysan`. **What it currently says** — `phone` = *(empty)*, `intake_url` = *(empty)*,
`address` = *(empty)*; `notes` = "10-agency ASD coordinated-access network (…). CTN is OAP centralized-intake lead."

**What is true.** ontario.ca names YSAN as the **delivery agent for two OAP streams in Simcoe**:
- **Caregiver-Mediated Early Years** — programmes **PRT and PLAY Project**, areas York Region and Simcoe County, English and French, **1-866-377-0286**, **OAPintake@ctnsy.ca**, https://www.ysanetwork.ca/caregiver-mediated-early-years-services/
- **Entry to School** — "partnered with Kinark Child and Family Services, Children's Treatment Network, CLH Developmental Support Services, Empower Simcoe, Kerry's Place Autism Services, Mackenzie Health", OAPintake@ctnsy.ca, 1-866-377-0286, ysanetwork.ca/entry-to-school/

**Proposed edit:** fill `phone` = 1-866-377-0286, `intake_url` = the YSAN OAP page, and record the two
streams. **Bonus value of the ETS partner list:** it tells us, from the ministry's own table, which of our
carried Simcoe agencies actually deliver an OAP stream here — **Kinark ✓, CTN ✓, CLH DSS ✓, Empower
Simcoe ✓**. **Confidence: HIGH.**

### C04-5. `loc_oh_athome_nsm` — our summary implies OH atHome arranges therapy in schools. In PUBLIC schools it explicitly does not. ★
**Row diffed:** `loc_oh_athome_nsm`. **What it currently says** — `plain_language_summary`: "It arranges
in-home nursing, personal support, **therapies, school-based services**, long-term-care placement and help
finding community services." Read by a parent, that sentence says OH atHome is who you call for school OT/PT/SLP.

**What is true — Ontario Health atHome's own School Health Support Services page, verbatim:**
> "**Therapy services are not offered through Ontario Health atHome. If you are looking for school-based
> therapy services in public schools, you can find the information through the provincial Children's
> Treatment Centres.**"

In a **public** school OH atHome provides only: nursing · diet and nutrition counselling · information and
referral · coordination of services. The full therapy list (OT, PT, speech-language, plus personal support)
applies **only to private schools and home schooling**. School-based therapy in a Simcoe public school
routes to the children's treatment centre — **CTNSY / RVH, both already carried.**

**Also new and not carried:** home-schooling families **self-refer on 1-833-515-1234**; public and private
school referrals must come from "the student's school principal or special education representative", and
"eligible services will not be initiated until a referral is received from the school and an assessment and
care plan have been completed by a care coordinator."

**Proposed edit:** split the school clause in the summary — public school = nursing/nutrition/coordination
and therapy via the CTC; private/home school = the full therapy list; add the 1-833 self-referral line.
**Confidence: HIGH.** **URL:** https://ontariohealthathome.ca/community-care/school-supports/school-support-services/ — LOADED-OK.

### C04-6. ⚑ The Barrie/Orillia catchment omission is SYSTEMIC across `serves_municipalities`, not confined to one row — and I now have two independent sources that name both cities.
**Rows diffed — all 15 Simcoe local_resources rows and all 7 Simcoe program rows.** Read directly out of
`data/`: **not one of the 22 contains the string "Barrie" or "Orillia" in `serves_municipalities`.** That
includes `loc_county_simcoe_social`, **whose own `notes` field already says** "Also serves separated cities
Barrie & Orillia for social services/housing", and `loc_empower_simcoe`, **whose own `address` field is**
"39 Fraser Court, Barrie … (Orillia: 35 West St N)". The rows contradict themselves field-to-field.

**Relationship to what is already logged — read this before treating it as new.** ORCHESTRATOR-01 corrects
exactly one row (`loc_oh_athome_nsm`) on exactly this field. ORCHESTRATOR-03 corrects the two **crosswalk
spine rows**. **Neither covers the other 21 `serves_municipalities` values**, which is the gap I am adding.

**Two NEW independent sources that name the cities explicitly**, so the fix is not an inference from the
census-division boundary:
1. **OAICD member directory**, Simcoe County ICDP: `Includes: Alliston, **Barrie**, Bradford, Collingwood, Innisfil, Midland, **Orillia**, Penetanguishene` — sponsoring agency Empower Simcoe.
2. **CTN SmartStart Hub eligibility**, verbatim: "You and your child or youth live in **Simcoe County** or York Region" — with Toronto residents explicitly redirected elsewhere, i.e. the county line is the real boundary and Barrie/Orillia sit inside it.

**Proposed disposition:** treat as ONE batched field sweep at build time, not 22 separate judgements —
and note the gate consequence is already spelled out in ORCHESTRATOR-03. **Confidence: HIGH that the
omission is systemic and wrong; the per-row extension still needs the orchestrator's eye**, because a few
rows may be genuinely county-members-only (e.g. a transit programme run by member municipalities).
**Do not blanket-apply to the `prog_simcoe_*` rows without checking each** — see the REFUTED note below.

### C04-7. CORROBORATION of C02-5, not a new correction — and one field added.
FINDER 02 established the MCCSS regional office for Simcoe SSAH/ACSD/Enhanced Respite as **Newmarket**
from a **211 record**. I reached the same office from the **ministry's own page**
(https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services — LOADED-OK,
last updated 2026-03-30): **MCCSS Central region, 17215 Leslie Street Unit #101, Newmarket ON L3Y 8E4 ·
905-868-8900 · toll-free 1-877-669-6658**, areas served verbatim "Dufferin, Halton, Peel, Simcoe, Waterloo,
Wellington, York". **Added: TTY 905-715-7759**, which C02-5 does not carry.
**This upgrades C02-5 from registry-sourced to ministry-sourced.** The routing trap worth carrying with it:
Simcoe's **DSO** is **Central East**, but its **MCCSS regional office** is **Central**. Two different
"Central-something" regions, one county.

### REFUTED BY THE DIFF — candidates I dropped rather than logged
- **"`loc_rvh_childrens` should be corrected to name the Preschool Speech and Language lead."** REFUTED. The
  row already carries "preschool speech-language" in its summary **and the exact two numbers ontario.ca
  publishes (705-739-5696 / 1-800-675-1979)**. ontario.ca confirms RVH; our row was already right. The only
  additions worth anything are the official programme name "Simcoe County Preschool Speech and Language
  Program" and a ministry second source — DEPTH, not a correction.
- **"`loc_kerrys_place` catchment should be extended to Simcoe."** NOT ASSERTED. Kerry's Place is named in
  the YSAN **Entry to School** partner list, but that list is YSAN-wide (York **and** Simcoe) and I found no
  source placing a Kerry's Place delivery site in Simcoe. **MEDIUM at best — left as a lead for the critic,
  not written as a correction.** This is the Hamilton lesson applied: five of fifteen finder "corrections"
  there were refuted by the rows as they already stood.

---

## FINDER-05-A — `prog_sgb_transitplus`: a would-be correction, **REFUTED by the row as it stands**
**Found by:** finder 05 (news + council/staff reports), 2026-08-19. **Confidence: HIGH.**
**Disposition: NO CHANGE — recorded so it is not re-discovered and re-litigated.**

**Row diffed against:** `prog_sgb_transitplus` (South Georgian Bay TransitPLUS — Specialized Transit).
**What that row currently says**, read from `data/programs.csv` BEFORE going to the world:
- `serves_municipalities` = `Wasaga Beach|Collingwood|Clearview`
- `plain_language_summary` = "…operated for the three municipalities by Landmark Bus Lines and
  **replaced the older Red Cross service and subsidized accessible-taxi**."
- `notes` = "Do NOT extend the catchment beyond the three SGB municipalities."
- `last_verified_date` = 2026-06-26

**What looked like a change.** CollingwoodToday, **2024-10-11**, *"'It makes me angry': Ace slashes
hours for accessible cabs"*: Ace Transportation Group cut its accessible-taxi service to 5 p.m.
weekdays with no weekend service from Oct. 1; Ace had wound up its regular cab business Sept. 30
after 80 years. The article links a further CollingwoodToday piece headlined *"Council extending
transit hours, ending Ace Cabs contract in 2025."* On its face: a specialized-transit provider in
our catchment cutting and then ending service.

**Why it is NOT a correction to us.** Our row already states that TransitPLUS **replaced** the
subsidised accessible-taxi arrangement. The Ace contract was the *predecessor/supplement* our row
already describes as superseded, not the service our row models. Nothing in the row asserts Ace
Cabs, its hours, or its contract.

**And the row's catchment is independently re-confirmed.** CollingwoodToday, **2026-06-24**, photo
caption on the town's new accessibility plan: *"An accessible van, part of the TransitPLUS fleet
serving Collingwood, Wasaga Beach, and Clearview Township."* That is exactly the three
municipalities we store, from a third party, two days before our `last_verified_date`.

**Net effect: fresh third-party currency evidence for a carried row, and one fewer false
correction.** This is the fifth-and-onward instance of the cross-area pattern the header warns
about — the finder had corrected the world, not us.

**Live watch item attached (NOT a correction today).** Coun. Chris Potts, 2026-06-15, on accessible
transit: *"contracts are up for renewal in 2027."* Collingwood gave initial approval to the new
accessibility plan 2026-06-15 with a final vote 2026-07-06, and the plan commits the town to review
fixed-route and specialized transit, wait times and trip denials. **`prog_sgb_transitplus` should be
re-verified ahead of the 2027 contract renewal.**

---

## FINDER-05-B — `prog_innisfil_fair`: dated warning that the row may go stale
**Found by:** finder 05, 2026-08-19. **Confidence: HIGH that the review happened; LOW that our row
is wrong today.** **Disposition: WATCH / re-verify — no edit proposed now.**

**Row diffed against:** `prog_innisfil_fair` (Fee Assistance In Recreation (F.A.I.R.) — Innisfil).
**What that row currently says:** `overview_url`, `apply_url` and `action_url` all =
`https://innisfil.ca/en/recreation-parks-and-culture/fee-assistance-program.aspx`;
`last_verified_date` = **2026-06-26**; `confidence` = high.

**What is true / what changed.** InnisfilToday, **2026-07-06**, *"New survey focuses on price of
Innisfil's recreational user fees"*: the Town launched a recreation user-fee survey, open online
until **2026-07-31** at `https://www.getinvolvedinnisfil.ca/fees`. Quoting the piece:
> "The town will use the survey to help determine future fees **and assistance programs** 'to ensure
> residents are provided with affordable spaces at a fair price.'"

and one of the published survey questions is:
> "If the town increases recreation user fees, **which types of users, if any, should receive
> discounts or subsidies?**"

**Why it matters.** F.A.I.R. *is* Innisfil's recreation fee-assistance programme — it is precisely
the "assistance program" the survey is scoping. Our row was verified **2026-06-26, ten days before
the survey opened**, so it reflects the pre-review state by construction. The survey closed
2026-07-31 and a fee/assistance decision is plausibly in front of council now.

**Method.** InnisfilToday reached via `https://r.jina.ai/https://www.innisfiltoday.ca/search?q=…`
(the site 403s curl directly behind Cloudflare). Article body read via the same proxy.

**No edit proposed.** Nothing yet contradicts the stored row. This is logged as the dated trigger
for a `layer1-refresh` on `prog_innisfil_fair` against Innisfil's next recreation fee by-law.

---

## SNOWBALL-06-A — the Barrie/Orillia omission is SYSTEMIC, not one row
**Found by:** finder 06 (agency snowball), 2026-08-19. **Confidence: HIGH.**
**Disposition: CORRECTION (row edits, 10 rows) — generalises ORCHESTRATOR-01.**

**DIFF RULE COMPLIANCE — which rows I diffed against, and what they currently say.** I read
`data/local_resources.csv` directly and tested `'Barrie' in serves_municipalities` and
`'Orillia' in serves_municipalities` for every row whose `serves_municipalities` contains a Simcoe
municipality. **All fifteen returned False for both.** Direction of the check was row-first: I
enumerated the rows from the CSV, then went to the sources.

| resource_id | what the row currently says (`serves_municipalities`) | Barrie? | Orillia? | verdict |
|---|---|---|---|---|
| `loc_catulpa_passport` | the 16 lower-tier members, Wasaga Beach…Severn | no | no | **DEFECT** |
| `loc_empower_simcoe` | the 16 lower-tier members | no | no | **DEFECT** |
| `loc_county_simcoe_social` | the 16 lower-tier members | no | no | **DEFECT** |
| `loc_simcoe_legal_clinic` | the 16 lower-tier members | no | no | **DEFECT** |
| `loc_cnsc_central_east` | the 16 lower-tier members | no | no | **DEFECT** |
| `loc_kinark_central_east` | the 16 lower-tier members | no | no | **DEFECT** |
| `loc_rvh_childrens` | the 16 lower-tier members | no | no | **DEFECT** |
| `loc_ctn_simcoe_york` | York 9 + Simcoe lower-tier | no | no | **DEFECT** |
| `loc_ysan` | York 9 + Simcoe lower-tier | no | no | **DEFECT** |
| `loc_dso_central_east` | York 9 + Simcoe lower-tier | no | no | **DEFECT** |
| `loc_oh_athome_nsm` | 13 lower-tier members | no | no | already ORCHESTRATOR-01 |
| `loc_class_south_simcoe` | New Tecumseth\|Bradford WG\|Adjala-Tosorontio\|Essa\|Innisfil | no | no | **CORRECT AS IS** — south Simcoe only |
| `loc_clh_dss` | Midland\|Penetanguishene\|Tiny\|Tay\|Springwater\|Severn\|Oro-Medonte | no | no | **CORRECT AS IS** — north Simcoe (but see SNOWBALL-06-B) |
| `loc_e3_community` | Collingwood\|Wasaga Beach\|Clearview | no | no | **CORRECT AS IS** — South Georgian Bay only |
| `loc_community_reach` | Midland\|Penetanguishene\|Tiny\|Tay | no | no | **CORRECT AS IS** — north Simcoe only |

**I am NOT claiming all fifteen are wrong.** Four are legitimately narrow and I am recording them
as REFUTED-BY-THE-ROW so the critic can see the check ran in both directions. **Ten rows are
defective** (the eleventh, `loc_oh_athome_nsm`, is already filed).

**Why it happened (structural, worth recording):** the inventory's municipality list is *"16 member
municipalities **PLUS** the separated cities of Barrie and Orillia"*. Whoever built the rows
appears to have pasted the 16-member list. **Barrie and Orillia are separated cities — they are in
the County of Simcoe service-system area but not County members** — so a member-list paste silently
drops them. This is the same class of defect as the Karis catchment error (area-by-area onboarding
producing catchment errors), but caused by a two-tier boundary rather than by area scoping.

**What is true, with source evidence per body (all quoted from the bodies' own pages, loaded today):**

- **Catulpa** — *"With more than 100 staff, we have offices in Alliston, **Barrie**, Bradford,
  Campbellford, Collingwood, Lindsay (City of Kawartha Lakes), Midland, Newmarket, **Orillia**, and
  Whitby."* — *Navigating Children's Services* guide, PDF footer-stamped **Updated May 2026**,
  `https://cdn.prod.website-files.com/68652d6595eb27fa05eed385/6a15ba057aabd8f866ed0d73__Final%20Digital%20MAY%2026_Children%27s%20Services%20Guide%20for%20Web%20(PDF)%20.pdf`
  (LOADED-OK, 16pp, extracted with `pypdf`). Corroborated twice more: its APSW page —
  *"Offices are located in Midland, Collingwood, **Orillia**, **Barrie**, and Alliston/Bradford"*
  (`/programs/adult-protective-service-worker-program`, LOADED-OK); and YSAN's provider roster,
  which repeats the same office list (`ysanetwork.ca/providers/`, LOADED-OK, `modified` 2026-06-30).
  Catulpa's head office **is** 165 Ferris Lane, **Barrie** — already the `address` in our own row,
  which makes the omission self-contradicting exactly as it was for `loc_oh_athome_nsm`.
- **County of Simcoe / Ontario Works** — the Community Legal Clinic's referral page lists six OW
  offices, of which two are **Barrie** (136 Bayfield St, 4th Floor) and **Orillia** (50 Andrew St S,
  2nd Floor), all on (705) 722-3132.
  `https://www.communitylegalclinic.ca/community/community-resources/` — LOADED-OK.
  ⚠ that page's wp-json `modified` is **2018-08-13**, so treat the ADDRESSES as
  NEEDS-VERIFICATION; the *existence* of County OW service in Barrie and Orillia is not in doubt
  (the County is the CMSM for the whole service area including both separated cities — a standing
  fact in the inventory, not something I am deriving).
- **Community Legal Clinic — Simcoe, Haliburton, Kawartha Lakes** — our own row's `notes` already
  say *"LAO-funded clinic covering all of Simcoe"* and its `address` is **71 Colborne Street East,
  Orillia**. The row's own address is in a municipality its own catchment field excludes.
- **DSO Central East** — publishes its service area as *"Port Severn · York · Kawartha Lakes ·
  **Simcoe** · Peterborough · Northumberland · Haliburton · Durham"* — Simcoe entire, undivided.
  `https://www.dsontario.ca/agencies/dso-central-east` — LOADED-OK.
- **Empower Simcoe** — YSAN's roster describes it as *"the lead agency for Regional Housing Support
  Services… in **Simcoe County**"* and our own row's `address` field already carries
  *"39 Fraser Court, **Barrie**… (**Orillia**: 35 West St N)"*. Same self-contradiction.
- **RVH Children's Development Services** — YSAN roster catchment: **"Simcoe County"**; RVH is
  physically **in Barrie**, and our row's `address` says *"Barrie (satellites in Alliston, Bradford,
  Collingwood, Innisfil, Midland, **Orillia**)"*. Third self-contradiction.
- **Kinark** — YSAN roster catchment: **"York Region and Simcoe County"**.
- **CTNSY** — YSAN roster: *"primarily in York Region and **Simcoe County**"*.
- **YSAN itself** — the network's name is *York **Simcoe** Autism Network* and its roster page
  scopes member services to "Simcoe County" without carve-outs.
- **CNSC Central East** — hosted by CLH; mandate page scopes to adults with DD across the Central
  East region with no municipal carve-out (`community-networks.ca/about-us/`, LOADED-OK).

**Proposed edit:** append `|Barrie|Orillia` to `serves_municipalities` on the **ten** rows marked
DEFECT above (plus `loc_oh_athome_nsm` per ORCHESTRATOR-01 = eleven total).
**Store-only or gated?** `serves_municipalities` is a **served** field → **goes through the golden
gate** with the rest of the batch. Row count unchanged; jurisdiction coverage widens.

**Why it matters.** Barrie (~150k) and Orillia (~33k) are the largest and second-largest population
centres in this service area. As the rows stand, **a caregiver in Barrie matches none of the fifteen
Simcoe rows on municipality** — in the one city where most of the county's services are physically
located. This is the single highest-impact defect I found.

---

## SNOWBALL-06-B — `loc_clh_dss` is scoped to north Simcoe but runs a COUNTY-WIDE programme
**Found by:** finder 06, 2026-08-19. **Confidence: HIGH.** **Disposition: CORRECTION or NEW ROW —
orchestrator's call.**

**DIFF RULE — the row I diffed against.** `loc_clh_dss.serves_municipalities` currently reads
`Midland|Penetanguishene|Tiny|Tay|Springwater|Severn|Oro-Medonte` (7 north-Simcoe municipalities).
Its `notes` say *"North-Simcoe DD provider (Midland-based; serves ~2,500/yr)… Also delivers OAP +
resource consultation (Special Needs Resourcing)."* **So we already know it does resource
consultation — but the row's catchment confines that to north Simcoe.**

**What is true.** CLH's resource-consultation arm operates as **Simcoe County Resource Consultation
Services (SCRCS)** and is **county-wide**, with offices in **Midland, Alliston, Barrie and
Bradford** — i.e. across north, central and south Simcoe.

**Evidence, quoted:** *"Simcoe County Resource Consultation Services (SCRCS) also provides general
and child-specific consultation in licensed Before and After school programs in **Simcoe County**."*
· *"SCRCS is a program of CLH Developmental Support Services."* · offices listed as *"Midland ·
Alliston · **Barrie** · Bradf[ord]"* · contact *230 Aberdeen Blvd, Unit 9, Midland, Ontario L4R 5N4
· 705-302-0078 · 1-888-399-8394 · info@scrcs.ca*.
**Source:** `https://www.clhmidland.on.ca/scrcs` — LOADED-OK (200). **Currency: the page's own
wp-json `modified` is 2026-04-30**, read from
`https://www.clhmidland.on.ca/wp-json/wp/v2/pages?per_page=100&_fields=title,link,modified` (200).

**Two ways to fix, orchestrator's call:**
(a) widen `loc_clh_dss.serves_municipalities` to the full county — but that would wrongly imply its
    *residential* and *day* programmes are county-wide, which they are not (its Community
    Participation Supports page says *"offered Monday to Friday to individuals living in the
    Midland, Penetanguishene, Tiny, and Tay area"*); **or**
(b) **preferred** — keep `loc_clh_dss` narrow and add SCRCS as its own county-wide row, since it
    has its own name, its own phone numbers, its own email domain and its own office network.
    That also fixes the finding without over-claiming CLH's residential reach.

⚠ **One unresolved fact, stated as unresolved:** `https://scrcs.ca/` **fails to connect**
(`Failed to connect to scrcs.ca port 443`) even though `info@scrcs.ca` is the published contact.
Per the measured rule that a failed domain probe is not a death certificate — and because the
programme page itself is live with an April-2026 modified date — **I am not recording scrcs.ca as
dead.** Needs a phone check before any URL is stored.

---

## FINDER-05-C — three County social-services rows omit Barrie and Orillia (FLAG, not yet a correction)
**Found by:** finder 05, 2026-08-19. **Confidence: MEDIUM — the diff is certain, the fix is not
yet sourced.** **Disposition: FLAG for the CMSM finder / orchestrator. I did NOT verify this to the
standard the header demands, and I am not proposing an edit on my own evidence.**

**Rows diffed against, read from `data/programs.csv`.** All five County of Simcoe rows carry an
**identical** 16-value `serves_municipalities`:

`Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|Ramara|Severn`

— the 16 lower-tier members. **Barrie and Orillia are absent from all five:**
`prog_simcoe_subsidized_housing` · `prog_simcoe_ontario_renovates` · `prog_simcoe_discretionary_benefits` · `prog_simcoe_linx_plus` · `prog_simcoe_linx_support_person`.

**Why this looks wrong for three of the five.** The sweep's own standing fact is that *"the County
of Simcoe is CMSM for 16 member municipalities **PLUS the separated cities of Barrie and
Orillia**."* Social housing, Ontario Renovates and Ontario Works discretionary benefits are
CMSM-delivered — the separated cities do not run their own. If that standing fact holds, then
**`prog_simcoe_subsidized_housing`, `prog_simcoe_ontario_renovates` and
`prog_simcoe_discretionary_benefits` are under-scoped by the two largest population centres in the
service area.**

**This is the same shape as ORCHESTRATOR-01 in this file** (`loc_oh_athome_nsm` omitting Barrie and
Orillia while sitting at a Barrie address) — which suggests a systematic construction artefact:
the area was modelled from the 16-member list and the separated cities fell out.

**The other two are probably CORRECT as they stand and should NOT be swept up.** LINX PLUS+ and the
LINX Support Person Card are *County transit* products; Barrie and Orillia run their own transit
systems (Barrie Transit; Orillia Transit + OWLS — see `05_news_extract.md` records 6–9). Excluding
the separated cities from a county specialized-transit row may be exactly right. **Do not apply a
blanket 16→18 edit across all five.**

**What I could NOT establish, stated plainly.**
- `https://www.simcoe.ca/residents/housing/access-to-housing/` — 200, 42,074 B, but **contains no
  occurrence of "Barrie" or "Orillia"** (grepped raw HTML, browser UA).
- `https://www.simcoe.ca/residents/ontario-works/` — 200, 148,557 B, **likewise no occurrence of
  either city name** (grepped raw HTML).
- `https://r.jina.ai/https://www.simcoe.ca/residents/housing/access-to-housing/` — **200 but only
  885 B = a BLOCKED fetch, not a thin page.**
So simcoe.ca does not state its own catchment on those pages, which is very likely *why* the rows
were built from the 16-member list in the first place.

**What would settle it:** O. Reg. 367/11 under the *Housing Services Act* (the Service Manager
designation and its service area), or the County's Ontario Works / Social & Community Services
staff reports. **Sub-agent A is in the County's staff-report layer and finder 03 owns the CMSM
axis — this belongs to one of them, not to me.** Recorded here so it is not lost.

---

## FINDER-05-D — two carried rows hold LEGACY `.aspx` URLs after municipal site relaunches
**Found by:** finder 05 / sub-agent B (Wayback CDX), 2026-08-19. **Confidence: HIGH.**
**Disposition: CORRECTION (URL repoint × 2). Served fields — goes through the gate.**

**Row 1 diffed against: `prog_newtecumseth_community_transport`.** What that row currently says —
**all five** URL fields are the same legacy path:
`overview_url` = `apply_url` = `action_url` = `contact_url` = `eligibility_url` =
`https://newtecumseth.ca/en/living-in-our-community/Community_Transportation_Program.aspx`
(`last_verified_date` 2026-06-26).

**What is true.** That URL still returns 200, but only because it **redirects** to
`https://www.newtecumseth.ca/live-here/services/community-transportation-program/`.
New Tecumseth has relaunched off the legacy eSolutionsGroup CMS onto a new information
architecture. **Proposed edit: repoint all five fields to the `/live-here/services/…` URL.**

**Row 2 diffed against: `prog_innisfil_fair`.** What that row currently says — again **all five**
URL fields identical:
`https://innisfil.ca/en/recreation-parks-and-culture/fee-assistance-program.aspx`
(`last_verified_date` 2026-06-26, `confidence` high).

**What is true.** Also 200-by-redirect, to
`https://www.innisfil.ca/resident-services/permits-applications-licences/recreation-fee-assistance-program`.
Note the page has **moved section** — it now sits under *Permits, Applications & Licences*, not
under Recreation, and the slug is "recreation-fee-assistance-program". **Check whether the
"F.A.I.R." branding survived the relaunch**; if the town has dropped the acronym, the row's `name`
needs the same treatment as the URL.

**Method — and why this is a repoint and not a death.** Wayback CDX
(`https://web.archive.org/cdx/search/cdx?url=…&output=json&collapse=digest`, via curl; WebFetch is
blocked for web.archive.org, curl is not):
- New Tecumseth: first capture 2021-06-20, **last capture at the OLD path 2026-01-20**, 200
  throughout, no death transition.
- Innisfil: first capture 2022-01-31, **last capture at the OLD path 2026-01-20**, 19 clean 200s,
  no death transition.
Both relaunches therefore bracket to **after 2026-01-20**. Per the brief's standing rule, a 404 (or
here, a redirect) after a relaunch means *"URL moved"* until proven otherwise — and in both cases
the programme was found alive at the new path. **Neither programme ended.**

**Why it matters even though the redirects work.** A redirect that works today is a redirect the
municipality can retire at any point in the relaunch cleanup, and these are the *apply* URLs — the
click a family actually makes. Two of our 18 units are one server-config change away from a dead
apply link.

**Cross-check worth running at adjudication:** a THIRD unit relaunched in the same window —
**Orillia**, whose `orillia.ca/en/living-here/*.aspx` paths now hard-**404** (39,952 B error page,
not a redirect). We carry no Orillia row today, so nothing breaks, but it confirms a cluster of
Simcoe municipal relaunches around early 2026. **Any other Simcoe row holding an `/en/…aspx` URL
should be swept.**

---

## FINDER-05-E — `prog_oro_medonte_rec_assist`: the `watvnew.com` URL is CORRECT (claim REFUTED)
**Found by:** finder 05 / sub-agent B, 2026-08-19. **Confidence: HIGH.**
**Disposition: NO CHANGE. Recorded so the anomaly is not re-raised.**

**Row diffed against: `prog_oro_medonte_rec_assist`.** What it currently says: `overview_url` =
`https://www.oro-medonte.ca/playing-here/recreational-programs/recreation-fee-assistance-program/`
but `apply_url` **and** `action_url` = `https://watvnew.com/contact-us/support-application/` — an
off-domain URL that looks like a data error.

**It is not an error.** `watvnew.com` is **We Are The Villagers (WATV)**, a children's-activity
funding charity, live (200; 109 KB homepage; 2026 events on its calendar). The township's own page
says so:
> "The Township of Oro-Medonte, in partnership with **We Are The Villagers**… **We Are The Villagers
> will manage and distribute the recreation fee assistance funds on behalf of the Township.**"
> "How to Apply: **Residents can apply directly through the We Are The Villagers website.**"

And WATV corroborates from its side: *"The Township of Oro-Medonte and We Are The Villagers are
committed to making recreation accessible to all residents… We Are The Villagers will manage and
distribute the recreation fee assistance funds on the township's behalf."*

**The township deliberately routes applicants off-domain to its administering charity. Our row is
right.** *Optional improvement only:* the row could also carry the township page as a source URL so
a reader can see the township's own statement of the arrangement.

**This is the third "correction" in this file that the rows refuted** (with FINDER-05-A and the
header's Hamilton/Toronto tallies). The diff-first discipline is earning its keep.

---

## FINDER-05-F — a NEW sibling programme the `watvnew.com` page exposed (not a correction — a gap)
**Found by:** finder 05 / sub-agent B, 2026-08-19. **Confidence: MEDIUM-HIGH.**
**Disposition: NEW CANDIDATE — see `05_news_extract.md`.**

The same WATV application page carries a **third** municipal block:
> "ATTENTION: RESIDENTS OF PENETANGUISHENE — We Are The Villagers has worked with the **Town of
> Penetanguishene** to create this subsidy available to the residents of Penetanguishene for low
> income families for use towards the fees for the Town's recreation programs."

**Checked against `data/programs.csv`:** the string "Penetanguishene" appears on **5 rows and all
five are county-wide programmes that merely list it as a served municipality**
(`prog_simcoe_linx_plus`, `prog_simcoe_subsidized_housing`, `prog_simcoe_ontario_renovates`,
`prog_simcoe_discretionary_benefits`, `prog_simcoe_linx_support_person`). **There is no
Penetanguishene recreation-subsidy row.**

We carry the **Tiny** and **Oro-Medonte** WATV-administered recreation subsidies but missed the
**Penetanguishene** sibling — the same administering charity, the same product, the third
municipality. Same shape as the Orillia support-person gap in `05_news_extract.md` record 7.
**Caveat:** the quoted prose is a *low-income* hook, not a disability hook, so it needs the
disability-relevance test applied before it ships.

### C04-8. RESOLVES FINDER 02's watch item C02-6 — `northsimcoemuskokahealthline.ca` IS dead, and the live host is `nsmhealthline.ca`.
**Row diffed:** none — this is a source-host fact, and FINDER 02 correctly declined to assert it.
C02-6 recorded that `northsimcoemuskokahealthline.ca` "DNS resolves … but https/http/www/deep-path all time
out", explicitly declined to call it dead because fetch-only is not a verified absence, and could not use
Wayback because CDX was offline for that session.

**Now settled from two directions.** (a) My sub-agent A independently found
`northsimcoemuskokahealthline.ca` **and** `simcoemuskokahealthline.ca` both **connection-refused on http and
https**, while **`www.nsmhealthline.ca` served 200 HTML to curl** on six separate deep paths
(`displayService.aspx?id=203498`, `displayService.aspx?id=206138`,
`listServicesDetailed.aspx?id=10829&region={BarrieArea,CollingwoodArea,OrilliaArea,MidlandArea}`).
(b) I loaded `https://www.nsmhealthline.ca/displayService.aspx?id=203498` (200) in my own run.

**So this is not "the directory is gone" — it is a HOST RENAME.** The content is alive at the short host.
**Operational rule for anyone repointing URLs:** the live Simcoe healthline host is **`nsmhealthline.ca`**,
and the Central-region equivalent for South Simcoe is **`centralhealthline.ca`**.
**Second, tool-level finding worth keeping:** **WebFetch returned ECONNREFUSED on healthline hosts where
plain `curl` succeeded.** On this network of sites, curl is the right tool and a WebFetch failure means
nothing. That is a false-negative generator across the whole sweep, not just this row.
**Confidence: HIGH.** Two agents, three hosts, eight paths.

---

## FINDER-05-G — `prog_collingwood_affordable_rec` has NO deep link: all four URL fields are the bare homepage
**Found by:** finder 05 / sub-agent B, 2026-08-19. **Confidence: HIGH.**
**Disposition: CORRECTION (URL fill × 4 + action_url). Served fields — goes through the gate.**
**This is the most useful correction in this finder's batch: it is a live failure moment, not a tidy-up.**

**Row diffed against: `prog_collingwood_affordable_rec` ("Affordable Recreation Program (Collingwood)").**
What that row currently says, read from `data/programs.csv`:
- `overview_url` = `eligibility_url` = `apply_url` = `contact_url` = **`https://www.collingwood.ca/`** — the bare homepage
- `action_url` = **empty**
- `last_verified_date` 2026-06-26, `confidence` **medium**

**What is true.** Collingwood has no dedicated page for this programme (which is presumably why the
homepage was stored), but the content and **both PDFs do exist** as a titled section of the
Recreation page. Found by fetching `https://www.collingwood.ca/sitemap.xml` (1,207 URLs) and probing
the `/recreation` tree — **a sitemap, not a domain probe**, per the standing method rule:
- **Overview:** `https://www.collingwood.ca/recreation` — section heading *"Affordable Recreation - Fee Subsidy Policy"*
- **Policy PDF:** `https://www.collingwood.ca/media/file/recreation-assistance-overview-0` ("Affordable Recreation Policy Overview [PDF/131KB]")
- **Application form PDF:** `https://www.collingwood.ca/media/file/access-recreation-application-formaug2025-1fillablepdf` ("Affordable Recreation Application Form [PDF/136KB]")

**The eligibility prose, verbatim from the live page:**
> "The affordable recreation program is directed at individuals and households who face financial
> barriers to participating in sport and recreation programming providing fee assistance to
> Collingwood residents. Eligible households can access financial credit which may be directed at
> subsidizing programs delivered by the Parks, Recreation & Culture Department including swim or
> public skate passes, swimming lessons, and Museum day-camps as well as community recreation or
> minor sports delivered in Collingwood recreation facilities."

**Proposed edit:** `overview_url`/`eligibility_url` → `https://www.collingwood.ca/recreation`;
`apply_url`/`action_url` → the fillable application PDF above. Consider raising `confidence` from
medium once the policy PDF is read.

**Why it matters.** Sending a Collingwood family to `collingwood.ca` and leaving them to find a
fee-subsidy policy buried in a Recreation page is close to sending them nowhere. We hold the
programme but not the door.

**Change-detection datum (this is my modality's contribution to it):** the application form's own
filename is `access-recreation-application-form**aug2025**-1fillablepdf` — **the fillable form was
revised in August 2025**, i.e. after most of our Simcoe modelling. The eligibility terms should be
re-read against our row rather than assumed unchanged.

---

## FINDER-05-H — `prog_tiny_affordable_rec` holds a stale slug (minor)
**Found by:** finder 05 / sub-agent B, 2026-08-19. **Confidence: HIGH.**
**Disposition: CORRECTION (URL repoint × 4).**

**Row diffed against: `prog_tiny_affordable_rec`.** What it currently says: four URL fields all =
`https://www.tiny.ca/recreation-community/programs-registration/affordable-recreation-program`;
`action_url` = `https://watvnew.com/contact-us/support-application/`; `confidence` high.

**What is true.** The carried URL returns 200 (23,672 B) **only after a 301** to
`…/programs-**and**-registration/affordable-recreation-program` — the slug gained an "and".
**Proposed edit: repoint the four fields to the `programs-and-registration` form.**

**The row's `action_url` is CORRECT** — WATV's own page names Tiny explicitly (*"The Township of Tiny
works in partnership with We Are The Villagers to determine funding eligibility"*) and points back
at `www.tiny.ca/playportal`, which itself 301s to `https://www.tiny.ca/recreation-community/programs-and-registration`.
Same WATV arrangement as Oro-Medonte (FINDER-05-E) and Penetanguishene (FINDER-05-F).

---

## FINDER-05-I — `prog_innisfil_fair`: is the "F.A.I.R." branding still current? (OPEN FLAG, not a claim)
**Found by:** finder 05 / sub-agent B, 2026-08-19. **Confidence: LOW — deliberately.**
**Disposition: OPEN FLAG. Needs a browser. No edit proposed on the name.**

**Row diffed against: `prog_innisfil_fair`.** Its `name` is
**"Fee Assistance In Recreation (F.A.I.R.) — Innisfil"**.

**What was observed on the relaunched page** (the URL repoint itself is certain — see FINDER-05-D):
- the new page `<title>` is plainly **"Recreation Fee Assistance Program | Town of Innisfil"**
- the new slug is `recreation-fee-assistance-program`
- the site's own left-nav item reads **"Fee Assistance Program"**
- the string **"F.A.I.R." does not appear anywhere in the fetched HTML**

**Why this is NOT recorded as a correction.** The body content is JS-rendered; the fetch returned
only ~5,269 characters of extracted text, **all navigation chrome, with none of the
eligibility/subsidy body**. Per method finding 1, *a proxy 200 with navigation-only content is a
BLOCKED fetch, not a thin page* — so the absence of "F.A.I.R." in that HTML is **not a verified
absence**. A fetch-only "not found" does not clear the bar.

**What would settle it:** load the page in a real browser and read `textContent` (collapsed
accordions are absent from innerText but present in textContent). If Innisfil has dropped the
acronym in the relaunch, the row's `name` needs the same treatment as its URLs.

**Note this row now carries two independent reasons to be re-verified** — this naming flag, and
FINDER-05-B (the 2026-07-06 recreation user-fee review that closed 2026-07-31). Worth doing once,
together.

## ORCHESTRATOR-06 — supportyourway.ca is DEAD, and Empower Simcoe is pointing families at it
**Source:** Toronto V3 verifier, measured live 2026-08-19; passed cross-area and adopted here.
**Confidence: HIGH.** **Disposition: CORRECTION TARGET FOR THE BUILD — not a phone question.**

**Settles finder 06's escalation.** The contradiction was: Catulpa's material treats the respite
registry as gone, Empower Simcoe's Family Relief page still points at it.

**Measured, and it resolves cleanly in Catulpa's favour:**
- `https://supportyourway.ca` — **FAILS the TLS handshake.**
- `http://supportyourway.ca` — **200, and redirects to respiteservices.com's CLOSURE NOTICE.**
- That notice is the one already read directly by the orchestrator (`00_orchestrator_browser.md` §9):
  *"effective April 1, 2025, this site no longer operational… alternative solutions are being
  explored."*

**So Catulpa is right and Empower Simcoe's page is stale.** A Simcoe caregiver following Empower
Simcoe's own link lands on a notice telling them the service ended sixteen months ago — **the same
live failure moment Surrey Place has in Toronto**, where its current referral list (dated
2025-10-01) still sends families to CHAP via a number dead since April 2025.

**What this changes for the build.** Not our row's facts — Empower Simcoe's Family Relief Program
is live and shippable (`00_orchestrator_browser.md` §10, with its psych-assessment gate quoted). It
changes what our answer must NOT do: **never route a Simcoe family to supportyourway.ca or
respiteservices.com, even though a carried agency's own live page still does.** The working route is
the Family Relief Program directly — `familyreliefadmin@empowersimcoe.ca`, **705-726-9082 x 2261**,
39 Fraser Court, Barrie — and Catulpa's `catulparespite@catulpa.on.ca`.

**⚑ The pattern, now measured in two areas, and it deserves a name in the runbook: a carried
agency's own website can be the stale source.** We check *our* URLs for rot; we do not check whether
a live agency page is sending families somewhere dead. Both instances were caught only because a
verifier followed the link rather than confirming the page loaded. **A 200 on a partner's page is
not evidence the route behind it works.**

**Not a phone question. Do not add it to the ledger.** It is a verified, dated, two-source fact.

---

## 09-A — `loc_autism_ontario` carries no French-language fact, though its OAP navigation programme is FLSA-designated by regulation
**Found by:** finder 09 (francophone gap-fill), 2026-08-19. **Confidence: HIGH.** **Disposition: ENRICHMENT (notes field).**

**DIFF RULE — the row I diffed against, and what it currently says.**
`loc_autism_ontario` · `name = Autism Ontario` · `serves_municipalities = ` (empty) ·
`service_system_region = Ontario (Hamilton = Central West Region)` · `last_verified_date = 2026-06-16`.
Its `notes` run to a full paragraph on what it DOES ("OAP/AccessOAP navigation, funding-program info,
school-advocacy toolkits, transition resources, regional programs") and DOES NOT do, plus the March Break
fund and BBFF. **The words French, français, francophone, designated and FLSA appear nowhere in the row.**
Checked by reading the row, not by assuming.

**What is true.** Autism Ontario's legal name **Autism Society Ontario** appears in **O. Reg. 398/93,
DESIGNATION OF PUBLIC SERVICE AGENCIES**, made under the French Language Services Act, at **¶16**:

> *"Autism Society Ontario in respect of the **Ontario Autism Service Navigation Program** carried out on
> behalf of the Ministry of Children, Community and Social Services."*

**Why it matters.** OAP service navigation must be available in French **as a matter of law**, province-wide.
A francophone family in Penetanguishene, Tiny or Midland working through the Ontario Autism Program has a
statutory French-service right at the navigation step, and nothing we serve says so. This is exactly the
kind of unasked-for fact the product exists to surface.

**Note the scope limit** — the designation names *the Ontario Autism Service Navigation Program*, not the
whole charity. Autism Ontario's own March Break fund and BBFF are **not** covered by it. Do not overstate.

**Method.** `ontario.ca/page/government-services-french` → its "Read the list" link → `ontario.ca/laws/regulation/930398`,
which is a JS-only e-Laws SPA to curl (415 chars of "e-Laws needs JavaScript"); recovered in full via
`https://r.jina.ai/https://www.ontario.ca/laws/regulation/930398` (64,914 bytes). Consolidation amended
through **O. Reg. 332/25** and **O. Reg. 181/25** — a live, maintained register.

**Proposed edit:** add to `loc_autism_ontario.notes` — designated under the FLSA (O. Reg. 398/93 ¶16) in
respect of the Ontario Autism Service Navigation Program only; French-language navigation is a legal
entitlement. Served field? `notes` is served — goes through the gate.

---

## 09-B — the two French school-board rows carry a stale plan year and a superseded committee name
**Found by:** finder 09, 2026-08-19. **Confidence: HIGH (MonAvenir) / MEDIUM (Viamonde).** **Disposition: ENRICHMENT (notes field).**
*(Separate from 07-A, which is about `serves_municipalities`. This is about the notes text on the same two rows.)*

**DIFF RULE — the rows I diffed against, and what they currently say.**
- `loc_csviamonde_specialed` · `notes` = *"French-language PUBLIC board; REGION-WIDE (Hamilton is within
  territory, not Hamilton-specific); administered from Toronto/Welland, no Hamilton office. CIPR=IPRC,
  PEI=IEP, **CCED=SEAC**; **current 2025-26 plan**. Six-test: HIGH. Verified live (HTTP 200) 2026-06-02."*
- `loc_cscmonavenir_specialed` · `notes` = *"French-language CATHOLIC board; REGION-WIDE (Hamilton within
  territory); Hamilton satellite at 52 Pearl St S. CIPR=IPRC; offers Classe de preparation a la vie (CPV)
  for ASD/intellectual/developmental disability. Six-test: HIGH. Verified live (HTTP 200) 2026-06-02."*

**What is true.**
1. **The committee has been renamed, and MonAvenir says so in its own words.** From
   `cscmonavenir.ca/comite-consultatif-de-leducation-en-specialisee/` (WP `modified` **2026-08-12**):
   > *"Le **Comité consultatif de l'éducation spécialisée (CCÉS)**, **autrefois appelé** Comité consultatif
   > pour l'enfance en difficulté (CCED), étudie et fait des recommandations au Conseil…"*
   So the Viamonde row's glossary line `CCED=SEAC` is now half-stale: on the Catholic board the French
   term is **CCÉS**. Viamonde's own page uses the fuller *"Comité consultatif pour les élèves ayant des
   besoins particuliers en éducation spécialisée"*. **A francophone parent told to look for "CCED" will
   not find it under that name on either board.** Statutory basis unchanged: **Règlement 464/97**, twelve
   members — three trustees and nine association/community representatives.
2. **Viamonde now advertises a "Plan annuel 2026-2027", not a 2025-26 plan.** Its
   `services/enfance-en-difficulte` page links *"**Plan annuel 2026-2027** du Conseil pour les élèves ayant
   des besoins particuliers en éducation spécialisée"*. The row's *"current 2025-26 plan"* is one cycle behind.
   **Honest limit: I could not open the plan** — the link's `href` attribute is empty in the served HTML
   (JS-populated), so this is the plan's advertised title, not its verified contents. **MEDIUM, not HIGH.**

**Method.** MonAvenir via WordPress REST (`?slug=comite-consultatif-de-leducation-en-specialisee`) after a
direct WebFetch of `/comite-consultatif-pour-lenfance-en-difficulte` returned **403**. Viamonde via curl of
the rendered page; **Viamonde is NOT WordPress** (`/wp-json/…` → 404, nginx 301), so the REST modality does
not apply there — its sitemap is the working route.

**Proposed edit:** in both rows' `notes`, record CCED → **CCÉS** as the current French name (MonAvenir's own
wording, "autrefois appelé"), and update Viamonde's plan year to **2026-2027** with the JS-only caveat.

---

## 09-C — `loc_oh_athome_nsm` carries no French-language fact, though Ontario Health atHome is FLSA-designated without restriction
**Found by:** finder 09, 2026-08-19. **Confidence: HIGH.** **Disposition: ENRICHMENT (notes field).**
*(Independent of ORCHESTRATOR-01, which adds Barrie and Orillia to `serves_municipalities`. This is the notes field.)*

**DIFF RULE — the row I diffed against, and what it currently says.**
`loc_oh_athome_nsm` · `name = Ontario Health atHome — North Simcoe Muskoka` · `phone = 705-721-8010` ·
`notes` = *"Home-care region for the 13 NORTH/CENTRAL Simcoe municipalities (oh_athome_region = North
Simcoe Muskoka in their crosswalk rows). The 3 SOUTH municipalities — Bradford West Gwillimbury, New
Tecumseth, Adjala-Tosorontio — fall under Ontario Health atHome CENTRAL instead… Patient Relations
705-721-8010 ext 3999. Six-test: HIGH. Verified 2026-06-26."* **No French-language or FLSA fact anywhere.**

**What is true.** **O. Reg. 398/93 ¶158** reads, in its entirety:

> *"**Ontario Health atHome.**"*

**A bare entry with no qualifier.** This is the load-bearing detail: most health entries in the register are
narrowed — compare **¶118.0.1 Georgian Bay General Hospital** (*"**but only in respect of** the ambulatory
care program and the finance, human resources and telecommunications services"*) or ¶35.0.2 Chigamik, which
enumerates its designated programmes one by one. ¶158 narrows nothing. **The whole organisation is
designated, so French-language home and community care is a designated service in North Simcoe Muskoka.**

**Independent corroboration.** The **vice-president of CSC MonAvenir's special-education committee**,
Arlette Kasongo-Chima, is listed as representing **"Santé à domicile Ontario"** — the French operating name
of Ontario Health atHome — on a page modified 2026-08-12. The body operates in French in practice, not only
on paper.

**Why it matters.** Penetanguishene, Tiny, Tay and Midland are the francophone core of north Simcoe and all
four are inside this row's catchment. A francophone family arranging home care for a child or adult with a
disability has a statutory right to that service in French, and the row that routes them is silent on it.

**Proposed edit:** add to `loc_oh_athome_nsm.notes` — Ontario Health atHome is designated under the French
Language Services Act (O. Reg. 398/93 ¶158, unqualified); home and community care is available in French as
of right. Served field — goes through the gate.

---

## 09-D — NOT a correction to us: an age-band conflict inside the sweep pool
**Found by:** finder 09, 2026-08-19. **Confidence: MEDIUM.** **Disposition: FOR THE ORCHESTRATOR, not a row edit.**

**Recorded here only because the diff rule cuts both ways.** Nothing in `data/` is wrong; two *pool notes*
disagree, and whoever builds the row needs to know before picking a number.

- **Finder 07** recorded the **North Simcoe Youth Wellness Hub** as *"youth 12–15"*, read off Waypoint's
  programme index.
- **Chigamik's French page** (`/fr/services/allied-health/soutien-des-jeunes`) states:
  > *"C'est un **guichet-unique pour les jeunes de 12 à 25 ans**."*

12–25 is the standard Youth Wellness Hubs Ontario band, which is weak corroborating evidence for the French
page. **But my source page is dated 2023-03-06 and finder 07's is current**, so I am not asserting the
correction — I am flagging the conflict. **Settle from the Hub's own site before shipping either number.**
Route published on the French page: Ligne carrefour **705 427-5639** (call or text).
