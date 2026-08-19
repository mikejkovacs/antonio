# PEEL — ADVERSARIAL CRITIC (08_critic.md)

Fresh agent, no access to the finders' reasoning. Run date 2026-08-19. Scored on holes found.
Every web search carried "Ontario". Written early and re-saved (this is the second save; the first
was a skeleton at the start of the run).

**Headline: 3 evidence-complete new shippable finds — the ≤2 convergence bar is EXCEEDED. Peel is
NOT converged.** All three sit on one axis no finder looked at (emergency-services disability
registries), plus one Peel-headquartered condition agency the sweep only ever saw as a name on a
school-board committee roster. Two pool claims are refuted outright (§1.1, §1.2), one dispute is
ruled (§1.3), and two of the orchestrator's key reversals are RATIFIED with new independent legs
(§1.5, §1.6).

---

## §1 — FINDINGS AGAINST SPECIFIC CLAIMS IN THE POOL

### 1.1 ⚑ REFUTED: the Caledon Windrow program is NOT "unpublished" and NOT "unfindable" — and it is OUT OF SCOPE (65+ only, a paid service, not a grant)

- **The claim** (`00_orchestrator_browser.md` §3c; pool P008, disposition PHONE): the Windrow
  Removal Assistance Program is "NAMED BUT UNPUBLISHED", found only in an exclusion clause, "cannot
  be found by any amount of searching", "the highest-value single artefact of the browser pass",
  its terms and eligibility unknown → phone ledger.
- **What I found, with one exact-phrase WebSearch** (`"Windrow Removal Assistance" Caledon Ontario`):
  - **`https://www.centralwesthealthline.ca/displayService.aspx?id=220754`** — LOADED-OK (WebFetch) —
    "Caledon (Town Of) - Windrow Removal Assistance Pilot Program", **Last Updated December 2, 2025**.
    Eligibility, verbatim: **"All occupants of the residence must be 65+ years of age"** and
    "Program is eligible for driveways on Town local, urban roads only." A **pilot for 200
    residences**, first-come first-served, service "after an accumulation of 8cm… within 24 hours
    after the roads being cleared per snow event", season dates Dec 2 2024 – Mar 28 2025 in the
    record. **Cost: $200 annual, non-refundable — the RESIDENT pays $200 for the season's service.**
    Annual reapplication. Contact 311 / 1-888-225-3366 / info@caledon.ca.
  - The Town's own application surfaces exist on the forms host the orchestrator already knew:
    `https://forms.caledon.ca/do.aspx?interviewID=E000019_WindrowRemovalAssistanceProgram…` (a
    completion/thank-you page surfaced in search) and
    `https://forms.caledon.ca/resources/do.aspx?file=WindrowClearanceAssistanceForm.pdf` (my curl
    returned 0 bytes — BROWSER-NEEDED below).
  - A dated council paper: **Staff Report 2023-0630, meeting 2023-11-14**
    (`pub-caledon.escribemeetings.com/filestream.ashx?DocumentId=35889`) — a **$60,000** pilot; plus
    Town Facebook posts and FM101 Orangeville news (2024-11-14, "time running out to apply").
- **What should change:**
  1. **P008 flips PHONE → OUT-OF-SCOPE** (subject to the wizard check below): seniors-only on every
     published leg, **no disability route**, and it is a subsidized paid service, not a benefit. The
     phone call is unnecessary — the healthline record answers the ledger question.
  2. The §3b mutual-exclusion sentence should be read the other way round: an under-65 ODSP
     applicant CANNOT choose Windrow anyway; the exclusion only ever bound 65+ households choosing
     between the two.
  3. **The method claim is the bigger correction.** "Cannot be found by any amount of searching" is
     false — all four hunt legs were **same-host legs** (caledon.ca A–Z, sitemap, site search, wizard
     DOM). The program was fully indexed on **centralwesthealthline.ca** the whole time, with the
     eligibility prose the orchestrator said did not exist. See §3.1: neither healthline was swept
     by anyone.

### 1.2 ⚑ REFUTED IN PART: "Caledon's A–Z read in full" — the Town runs a Vulnerable Persons Registry that both the browser pass and the sitemap-spine sub-agent missed

- **The claims:** §3c: A–Z directory "LOADED-OK, read in full"; sitemap "read in full, all
  accessibility/assistance/winter entries enumerated". Finder 01's Caledon sub-agent used the
  365-URL sitemap as its spine ("that, not search, was the spine of this sweep").
- **What I found:** `https://www.caledon.ca/en/town-services/vulnerable-persons-registry.aspx` —
  LOADED-OK (WebFetch) — a Town-run registry, administered by **Caledon Fire and Emergency
  Services**, for residents who are "differently abled and need help in an emergency". Quoted:
  "You must be a resident of Caledon to participate" · "The list is only valid for one year" ·
  "**Renewals are your responsibility. We do not send out notifications for renewal**" · "It is not
  for police or ambulance emergencies." Register via a PDF form; 311 / 905-584-2272 /
  1-888-225-3366 / info@caledon.ca.
- **Grep of the entire pool for "vulnerable person": ZERO hits.** Nobody saw it.
- **What should change:** ship it (§2.2), and stop citing "read in full" enumeration of caledon.ca
  surfaces as sufficient — this is the third Caledon program (after the two accordion finds) that
  caledon.ca's own indexes fail to surface, and the second found only off-host.

### 1.3 ⚖ RULED: the Adult Day Services dispute (§17 / P022 vs P207) — the orchestrator's disposition is right, finder 05's is wrong, AND the register carries the same programme twice with contradictory dispositions

- **The rule collision is only apparent.** "Eligibility prose, not the title, is the filter" answers
  *who may enter*. A staff report beats the public page **only when it states a rule** — an age
  gate, a referral restriction, a funding condition. `DocumentId=41361` states no such rule: it
  describes a seniors-framed service (LTC co-location, seniors referral pathways, 405 clients,
  600+ waitlist) without ever saying "65+" or "seniors only". **Demographic framing is not an
  eligibility rule.** Finder 05's OUT-OF-SCOPE converts framing into a rule — the same
  title-vs-eligibility trap this project measures, running in reverse.
- **New evidence, two pieces, both mine:**
  1. The programme's own intake listing on Caredove —
     `https://www.caredove.com/regionofpeellongtermcare/service/detail/sid/14` — LOADED-OK — states
     eligibility verbatim: **"Be over 18 years of age." "Have a valid Ontario Health Card."**
     ⚠ With a staleness caution I attach myself: the record says "$20.00 per day" (the live page
     says $27.35) and "Referrals through CCAC" — a body that has not existed under that name for
     years. So it proves the *designed* floor is 18+, not the current operational reality.
  2. peelregion.ca's own information architecture files ADS under seniors:
     `/services/seniors/adult-day-services/` and `/health/seniors/adult-day-services/programs` both
     exist in the live URL space (surfaced by search). The Region itself shelves this in the
     seniors tree.
- **Ruling:** a working-age disabled adult is *eligible* and would be *competing for a
  seniors-designed service behind a 600-person waitlist*. Disposition **NEEDS-VERIFICATION →
  PHONE** ("will you take a 40-year-old with ABI, and what is the realistic wait?"), with the
  seniors framing carried in the row and the working-age alternatives named alongside (Applewood,
  Luso, DEEN, Indus, SNAPSO, NSTAL). **The general rule to record: a staff report may NARROW a row
  only by a stated rule; otherwise it narrows the expectation, never the eligibility.**
- **Register defect, separate from the ruling:** the pool carries **P022 (NEEDS-VERIFICATION) and
  P207 (OUT-OF-SCOPE, "is a SENIORS programme") for the same programme.** A row-builder acting on
  whichever it reads first gets a coin-flip. Merge to one record before any build. The Davis Centre
  respite bed (reserved for ADS clients) and the bathing programme inherit whatever the merged
  record says — exactly as §17 noted.

### 1.4 ✓ RATIFIED WITH A NEW LEG: the `respite_provider` reversal (§15) HOLDS — I fetched the page nobody had fetched

- **The doubt:** the PRESENT claim rested on a directory record (`snipeel.ca/record/CDR0095`,
  "Last Full Update 07 Apr 2025"); `https://infopeel.ca/respite/` was never loaded; a maintained
  directory record can outlive a dead service.
- **What I found:** `https://infopeel.ca/respite/` — LOADED-OK (WebFetch) — a live, operating
  service page: family registration and provider registration flows, "Respite Facilitators activate
  provider and family profiles, generate matches through the database", **published office hours
  (Mon/Wed/Fri 8:30–5, Tue/Thu 8:30–7:30)**, 905-890-9432, peelrespiteservices@cdrcp.com, 2025
  copyright, images uploaded Mar–Apr 2025. A wound-down service does not publish two-shift office
  hours and a staffed matching workflow.
- **Verdict: the reversal is real.** Toronto's absence must not be carried into Peel. The claim now
  stands on three legs: the directory record, finder 04's independent route, and the operating site
  itself. (Minor: the WebFetch summarizer expanded CDRCP wrongly as "Community Development and
  Resource Centre for Peel" — it is Child Development Resource Connection Peel; do not let that
  paraphrase leak into a row.)
- *Mid-run note:* the orchestrator's §19 (committed while this run was in flight) read the same
  page in a browser and reached the same verdict independently. Two independent live reads, same
  answer — this cell is closed.

### 1.5 ✓ RATIFIED WITH A NEW LEG + THE GAP FILLED: the property-tax devolution reversal (§9) is RIGHT, and Mississauga's "unpublished" amount is recoverable

- **Test applied:** can a Caledon or Mississauga resident claim both a Town/City rebate AND a
  Region rebate? **No source anywhere describes a stackable regional rebate**: Brampton says
  "replaces the previous programs offered by the City and the Region of Peel"; the Region's own
  page routes applicants to the three lower-tier municipalities (finder 03 C5); and — my leg —
  Mississauga's rebate has its own municipally-indexed dollar history, which a mere delivery agent
  of a regional program would not have: **$400 at 2018 inception, indexed annually, $571 for 2025**
  (`mississaugahaltonhealthline.ca/displayService.aspx?id=225833`, "Mississauga. Community
  Supports - Property Tax Rebate Program", surfaced with the amount by search; one page-load to
  confirm the figure first-party). Three municipalities, three by-laws, three amounts
  (**Caledon $1,050 · Brampton $590 for 2026 · Mississauga $571 for 2025**) is the shape of
  devolution, not delivery.
- **What should change:** `prog_peel_property_tax_rebate_pwd` becomes routing knowledge or three
  municipal rows; the Mississauga amount moves off the phone ledger (verify $571 and its 2026
  successor figure on the healthline record or by one call); and the Caledon-pays-nearly-double
  observation survives as a real cross-municipal fact.
- **Bonus settled lead:** the orchestrator's untested "Stormwater charge subsidy" lead (§6b) —
  the search record for Mississauga's tax-assistance pages states the stormwater subsidy is
  **automatic on qualifying for the tax rebate** (single-family: applied to the Region water bill;
  condo: cheque). One page-load (`mississauga.ca …/tax-assistance-for-residents/`) turns this into
  row text.

### 1.6 ✓ RATIFIED, WITH ONE ADDITION THAT CHANGES THE ROW TEXT: Peel Renovates (§11 / P020 / P166 / P205)

- The four legs hold and finder 05's fifth (the mandatory MMAH housing-plan update enumerating no
  such program) is the strongest. "Not findable as a live program" is the correct disposition, not
  a hedge; PHONE stands.
- **What I add: the misinformation is live, so silence in our row is not neutral.** A search for
  "Peel Renovates 2026" returns third-party aggregators presenting it as a live 2026 program
  ("up to $15,000… Peel Renovates Homeowner Renovations Program 2026", showmethegreen.ca), plus the
  second-unit stream's successor ("My Home Second Unit Renovation Program"), which is itself
  described as no longer accepting applications and whose page
  (`peelregion.ca/services/second-unit-renovations`) 403s. **A Peel caregiver who googles will be
  told the program exists.** The row must actively say "not currently published or administered;
  third-party sites advertising it are stale", not merely decline to assert a route.

### 1.7 The snipeel.ca "406 records" question (§13): the enumeration is REAL and honestly tailed — the residual risk is WHERE the tail was cut, not the headline

- **What was actually done, reconstructed from `02_211index_hunt.md`:** the completer harvested the
  full 927-node taxonomy of the BROAD index (`peel.cioc.ca`), queried **80 disability-relevant
  nodes** (union **536 distinct Peel-serving records**, counts machine-verified via
  `window.cioc_results_count`), read **~40 of the 273-record core tail to record level**, and
  triaged the remaining ~233 **by name and subject**. The orchestrator read 6 snipeel nodes
  (~86 records) itself. So roughly **170 of 536 got record-level reads**; nobody claims otherwise
  (P146 flags it as DEPTH). The pool does NOT trade on the 406 headline.
- **The hole:** the ~233 exclusions were made by **name-triage — the exact inference mode the
  six-test bar forbids for inclusions**, and this project has measured twice that names mislead
  ("Independent Living" requiring physical disability; "Employment Skills" requiring no support
  worker). Names can mislead toward exclusion too (a bland-named agency hiding an in-scope
  program). **Recommend: a 20-record random audit of the excluded tail before the area is declared
  converged.** If the audit holds, the exclusion stands measured rather than assumed.
- Supporting evidence the discipline mostly held: of **83** NO-ELIGIBILITY-PROSE flags, only **11**
  sit on SHIPs (25 NV · 17 ABSENCE · 17 OOS · 10 DEPTH · 2 PHONE · 1 ALREADY-SHIPPED), and my
  3-record sample of those 11 all verified (§1.8). The 119 SHIPs do **not** rest on inferred
  relevance in bulk.

### 1.8 NO-ELIGIBILITY-PROSE spot-audit of flagged SHIPs: 3 of 3 verified — the flag discipline held

- **P024 Peel Respite Services** — verified live first-party (§1.4).
- **P075 Mary Centre** — `marycentre.com` LOADED-OK: serves "people with developmental
  disabilities" in Toronto, Peel and York; DSO referral route stated; Peel office 1 Bartley Bull
  Pkwy Suite 18, Brampton, 905-866-6300; footer current to 2026. SHIP holds.
- **P132 March of Dimes Canada — Brampton Outreach** — corroborated across
  `centralwesthealthline.ca` (id=60638), `peel.cioc.ca/record/CWL0095`, ablecanada.ca, and MODC's
  live Attendant Care Services page ("over 40 years… private homes"). The archaic legal name
  ("Rehab Foundation for the Disabled") is a directory artifact, not a liveness problem. SHIP
  holds; quote MODC's attendant-services eligibility (physical disability) when building the row.
- The remaining 8 flagged SHIPs are infrastructure/correction records (Service Peel counters,
  EarlyON, dental screening clinics, COHB admin note, CIPP, waitlist figures, respiteservices.com
  death notice) where eligibility prose is not the load-bearing element.

### 1.9 Corrections of corrections — two checked, both CONFIRMED (no correction-of-correction needed)

- **06 C1 (Mississauga legal clinic domain):** my DNS check — `mississaugalegal.ca` → SERVFAIL;
  `mississaugalegalclinic.ca` → resolves (107.161.32.200, MX present). The correction is right.
- **06 C6 (bccl.ca parked):** `bccl.ca` serves HTTP 200 — a parked page also returns 200, so my
  check neither confirms nor refutes content-level; the sub-agent *observed* the parked page, and
  PCCN's roster naming `bramptoncaledoncl.ca` is independent. Stands; the live-domain read is
  still BROWSER-NEEDED as the file says.

### 1.10 The gap-filler (modality 07) LOST ITS OUTPUT — and the register silently contains zero of its work

- `07_gapfill_hunt.md` is a 58-line shell: "SOURCES AND QUERIES *(populated as the run proceeds)*",
  empty absences section, no tool count, no out-of-search line. The file it references,
  **`07_gapfill.md`, does not exist**. The register has **0 rows with a modality-07 provenance**.
- Its two declared sub-agents — **A: settle `residential_care_subsidy` either way with four legs**,
  and **B: mine ErinoakKids' funding layer** — have no returned results anywhere in the pool.
  B's ground is partially covered by finder 06 (P210, P220–P226, P232); **A's is not: P165
  (residential care subsidy / domiciliary hostel) remains "NOT PUBLISHED, unsettled" — an open
  grid cell whose dedicated hunt evaporated.**
- **What should change:** record the interruption in the area's log — this is the third lost
  write this run, and the first that silently deleted a grid-cell hunt.
- *Mid-run update:* the orchestrator's §21 (committed while this run was in flight) settled the
  cell via Oliver House. My scrutiny of that settlement is §1.13 — the cell is genuinely closed,
  and one of the two "defects" the orchestrator reported on the Region's page is not a defect.
  The process finding stands unchanged: the gap-filler's output vanished and nothing in the
  pipeline noticed.

### 1.13 ⚖ SCRUTINY OF §21 (Oliver House, requested by the orchestrator mid-run): the cell settlement HOLDS — and the "two defects on the Region's page" are ONE defect

- **The claim to test** (orchestrator §21): `residential_care_subsidy` settled via Oliver House;
  and two defects on the Region's transitional-housing page — the application email
  `oliverhousecorbett@gmail` lacks a top-level domain, and "both phones are 519 area codes"
  (implying wrong numbers for a Peel facility).
- **What I found** (`mississaugahaltonhealthline.ca/displayservice.aspx?id=60280` — LOADED-OK,
  record **Last Updated February 25, 2026**; corroborated by the same record on
  centralwesthealthline and `peel.cioc.ca/record/CAL1229`):
  - Oliver House is at **18186 Heart Lake Rd, Caledon L7K 1Z6** — rural Caledon, NOT Brampton
    (one search-result description says "downtown Brampton"; the address and the record's `CAL`
    prefix say Caledon). **Northwest Caledon sits in the 519 area code — 519-927 is the
    Caledon/Belfountain exchange.** The healthline states the numbers belong to Oliver House
    itself. **The 519 phones are correct, not a defect.** Reporting them as a defect and
    "fixing" them would break the row — this is exactly the corrections-of-corrections case the
    brief warned about.
  - The email defect is REAL but is only a truncation: the working address is
    **oliverhousecorbett@gmail.com** (healthline, verbatim). The Region's page dropped the `.com`.
  - Substance for the row, verbatim: eligibility "Men and women with mental health disorders who
    require a supportive housing environment"; **rent-geared-to-income**; operator **SHIP**
    (Community Homes for Opportunity) "in partnership with Region of Peel"; **two streams with
    two routes** — CHO **47 beds** (apply via SHIP's website) and Housing With Supports **7 beds**
    (application by email to the gmail address / fax 519-927-5677). HWS is the modern
    domiciliary-hostel instrument, so the cell is PRESENT, not absent.
  - Scope check: serious mental illness requiring "a supportive housing environment" with
    "24-hour supportive care" meets the SMI-with-substantial-functional-impairment hook. In scope.
  - Fragility worth carrying: a 54-bed facility whose only published HWS application route is a
    **gmail address** is a findability/fragility fact in its own right (§3.6 pattern).

### 1.11 The school-board sub-agent's SEAC rosters were collected and then dropped — six named Peel-serving disability organisations never entered the register

`04_sub_schoolboards.md` holds the DPCDSB and PDSB Special Education Advisory Committee rosters —
the list of organisations Peel parents actually sit beside. Grepped against the whole pool:
**Epilepsy South Central Ontario, FASworld Canada – Peel Chapter, Fragile X Research Foundation of
Canada, Abilities to Work, Sawubona Africentric Circle of Support, OPVIC** — zero register records
each (Fragile X: one incidental CSV mention). One of these is my §2.3 find; the others are
unconsumed leads (FASworld Peel is notable given the FASD node has only 3 records; Abilities to
Work is notable given "no dedicated Peel disability-employment agency surfaced"). **A modality that
collects an enumeration another modality never consumes is a pipeline defect, not a coverage
defect — but the effect is identical.**

### 1.12 Small but load-bearing: the OH-atHome split now has a FOURTH leg

The Region's ADS application instructions (§12b), finder 04's C7, the francophone directory's
distinct "Ontario Health atHome, Brampton" record (§18b) — and my Windrow find adds the systemic
one: **Peel's services are indexed across TWO healthlines** (`mississaugahaltonhealthline.ca` AND
`centralwesthealthline.ca`), which is the same two-region split expressed at the index layer.
Inventory line stays wrong as written; and see §3.1 for what the split means for method.

---

## §2 — NEW SHIPPABLE CANDIDATES (the ≤2 convergence bar)

**Three evidence-complete finds. The bar is exceeded → NOT converged.** Honest labels on each.

### 2.1 Vulnerable Persons Registry — Peel Regional Police ★ evidence-complete

1. **Entity/verification:** Peel Regional Police service page + Global News + insauga coverage +
   cafficonnect resource hub — exists independently of itself.
2. **URLs:** `https://www.peelpolice.ca/en/services/vulnerable-persons-registry.aspx` — LOADED-OK
   (WebFetch). Child registration portal
   `https://www.services.tryrubicon.com/peel-regional-police/registries/registry/vulnerable-persons`
   — NOT loaded (JS portal) → BROWSER-NEEDED, non-blocking.
3. **Catchment, verbatim:** "Live in, attend school/daycare/work or often visit **Brampton or
   Mississauga**". ⚠ NOT Caledon (OPP territory — see §2.2 and §3.2).
4. **In-population, verbatim:** "Autistic, on the Autism Spectrum, living with Dementia/Alzheimer's
   Disease or other related disorders" or "Wander or get lost and cannot communicate or return to
   safety on their own." Registered "by a parent, guardian, caregiver or someone with Power of
   Attorney (or similar authority)."
5. **Contact:** VPR@peelpolice.ca · 905-453-2121 ext 3677 · the Rubicon portal.
6. **Currency:** renewal cycles published ("under 17: renew every year; 18+: every two years",
   email reminders ~2 months ahead); companion initiative "Project Lantern" launched with the
   Alzheimer Society of Peel **July 2024**.
- Free (no fee mentioned; police registries are not charged — phrase as "no fee published").
- **Why it matters:** this is the concrete answer to the wandering/elopement fear — one of the
  highest-distress moments an autism family has — and no grid cell, no finder, and no carried row
  touches it.

### 2.2 Vulnerable Persons Registry — Town of Caledon (Fire and Emergency Services) ★ evidence-complete

1. **Entity:** Town of Caledon service page + cafficonnect — exists.
2. **URL:** `https://www.caledon.ca/en/town-services/vulnerable-persons-registry.aspx` — LOADED-OK
   (WebFetch). Registration is a PDF form on the page (form itself not extracted → note).
3. **Catchment, verbatim:** "You must be a resident of Caledon to participate."
4. **In-population:** the Town offers "special assistance to people who are differently abled and
   need help in an emergency" (page framing; the disability hook is functional-assistance-based,
   which covers our population; quote the page's own wording in the row).
5. **Contact:** 311 in Caledon · 905-584-2272 · 1-888-225-3366 · info@caledon.ca.
6. **Currency/operational:** "The list is only valid for one year"; "**Renewals are your
   responsibility. We do not send out notifications for renewal**" (contrast PRP, which emails —
   that asymmetry is exactly the kind of fact our answers should state); "It is not for police or
   ambulance emergencies" — fire-service access only.
- **Pair 2.1 + 2.2 in the build:** a Mississauga/Brampton family registers with the police; a
  Caledon family registers with the fire service and has NO police registry (Caledon OPP publishes
  none — searched, none found). Three municipalities, two registries, two different first
  responders. Classic Peel.

### 2.3 Epilepsy South Central Ontario (ESCO) — Mississauga-headquartered, Peel-serving ★ evidence-complete minus one page-load

1. **Entity:** own site + Epilepsy Ontario agency page + 211central records 69807315/16 +
   mississaugahaltonhealthline id=60584 + hipinfo PEL0481 + a DPCDSB SEAC seat — richly corroborated.
2. **URLs:** `https://epilepsysco.org/` and `/programs-services/` — both LOADED-OK (WebFetch).
   Contact page not separately loaded (address/phone taken from the site's own contact listing as
   surfaced: **250-A Lakeshore Road East, Mississauga L5G 1G9 · 905-450-1900**) → one page-load to
   finish.
3. **Catchment, in its own words:** "Halton, Peel, Hamilton, Brantford, Haldimand/Norfolk,
   Kitchener/Waterloo, Guelph, Cambridge, and surrounding areas" — and its partner page names
   "Mississauga, Brampton" explicitly.
4. **In-population:** services for "individuals and families affected by epilepsy", "early
   childhood through older adulthood" — counselling and support groups, EPI Buddy 1:1 peer support,
   seizure-first-aid education, Youth Empowerment Program, **Sunny Days Camp (children and
   siblings)**, HOBSCOTCH cognitive coaching. Free ("free, life-changing programs and support",
   partner page). Waiting period "up to one month for certain services".
5. **Contact:** as above; charitable reg. 80288 6218 RR0001.
6. **Currency:** 2026 events calendar (Aug/Sep/Oct 2026), a June 2026 DTC webinar, a blog post
   dated 2026-05-30 (Ontario Trillium Foundation grant). ⚠ Its own fundraising banner says it runs
   "even without government funding" — an allocated/fragile funding posture worth a coverage-lens
   note, not a hedge.
- **Why the sweep missed it:** it sat in the pool exactly once — as a SEAC contact name (§1.11) —
  and the `peel.cioc.ca` "Epilepsy" node returned 1 record that nobody opened. Epilepsy is a
  substantial-functional-impairment population (seizure disorders + the DD overlap), Toronto-side
  precedent exists (Epilepsy Toronto appears as a Passport-listed provider in `06_sub_b`), and the
  provincial body's Peel-serving agency is headquartered IN Mississauga.

### Leads that are NOT evidence-complete (not counted against the bar)
- **Mississauga rebate amount $571/2025 + automatic Stormwater Charge Subsidy** — row-changing
  facts one page-load from done (§1.5).
- **FASworld Canada – Peel Chapter · Abilities to Work · Sawubona Africentric Circle of Support ·
  OPVIC** — named, seated on SEACs, unworked (§1.11). FASworld Peel is the highest-value: the FASD
  axis currently has 3 records and no local family organisation.
- **Caledon OPP Situation Table / detachment programs** — not checked beyond the registry absence.

---

## §3 — STRUCTURAL CRITICISMS

### 3.1 The sweep identified SIX indexes and swept four — and both unswept ones held findings within my one-hour reach
`mississaugahaltonhealthline.ca` was "confirmed alive… **not swept**" (02 hunt, closing note);
**`centralwesthealthline.ca` was never even named as a target** despite the pool's own discovery
that Peel spans two OH regions. My Windrow refutation (§1.1) came from centralwesthealthline; the
Mississauga rebate amount (§1.5) from mississaugahaltonhealthline. **Two unswept indexes, two
material finds, found by the first agent to look.** The Halton run already proved a healthline can
hold what the community index misses; Peel reproduced it. The healthline pass is not optional
polish — for a two-OH-region area it is TWO passes, and neither has happened.

### 3.2 Peel's emergency-services layer was structurally invisible to the sweep's frame
The "municipal layer" was framed as parks/recreation/library/tax/transit. **Police and fire never
appeared as a service layer**, so nobody found that Peel has two police services (Peel Regional
Police for Mississauga+Brampton; **OPP for Caledon**) and that the disability-registry answer
differs by municipality AND by responder (police registry in the cities, fire registry in Caledon,
no police registry in Caledon). Toronto (TPS VPR) and York (YRP VPR) publish analogues — so this is
a **cross-area blind spot, not a Peel quirk**: recommend an `emergency_services_registry` cell (or
an explicit standing check) in the coverage grid for every area, including retroactively for
Toronto/Halton/Hamilton.

### 3.3 The register cannot represent disagreement — so it represents it twice
P022 vs P207 (§1.3) is one programme under two contradictory dispositions from two modalities.
`build_peel_register.py` consolidates by candidate, not by entity, and nothing in the schema forces
a collision to resolve. Toronto's build survived this because the critic caught collisions by hand.
**Add a dedupe/collision step (same entity, conflicting dispositions → forced merge with the
dispute preserved) before any row build.**

### 3.4 Caledon's municipal web presence is structurally unenumerable — stop treating caledon.ca as self-describing
Measured across the sweep + this run: JS-only A–Z; a site search returning an empty shell; program
prose in `display:none` panels on a second host; a program named only in another program's
exclusion clause; a registry absent from the 365-URL sitemap spine (§1.2); and the snow-removal
page not mentioning the Town's own snow-assistance programs. **Concrete method fix: enumerate
`forms.caledon.ca` itself** — the `interviewID=` namespace (`E000019_TownofCaledonFinancialAssistance…`,
`E000019_WindrowRemovalAssistanceProgram`, …) is the Town's de-facto program register and it is a
single, small, enumerable surface. Whatever has an application form is a program.

### 3.5 The pool's risk profile has inverted, and the build should treat it that way
The brief's framing ("thinnest area, 10 rows for 1.5M") was true at sweep start. The pool now
proposes ~119 SHIPs, most sourced through directories whose defects this same pool measured
(future-dated updates, six-year-stale records under retired names, half-applied renames, a
specialist directory missing the biggest Deaf agency). **The residual Peel risk is no longer
missing programs; it is shipping directory-shaped rows without own-site verification.** The
correction files (02 C2/C3, 04 C3, 06 C1) show every unverified class producing at least one error.
Own-site pass before build, not after.

### 3.6b Vocabulary-driven false absences are a WAVE-WIDE defect — the orchestrator asked for a view on §22, and the view is yes, and here is the protocol fix
Three Peel cells read as absences purely because Peel does not use the grid's vocabulary
(`residential_care_subsidy` → Peel says "transitional housing"/"Housing with Supports";
`family_hub` → Peel says EarlyON; `camp_subsidy` → folded into ActiveAssist/recreation subsidy),
and my Windrow find (§1.1) is the same defect inverted — the ORCHESTRATOR's vocabulary
("windrow", correct) was absent from caledon.ca but present on an off-host index. **The grid cell
names are one service manager's dialect, and every area speaks its own.** Protocol fix, concrete:
a cell may be recorded as a verified absence only after (a) the CONCEPT has been queried in at
least two vocabularies — the grid's term plus the area's own (harvest the area's dialect from its
A–Z index and budget documents first), and (b) at least one OFF-HOST index (healthline or CIOC
family) has been queried for the concept. Peel produced four measured instances in one area;
Toronto/Halton/Hamilton absences recorded on single-vocabulary, same-host evidence should be
re-screened against exactly this pattern before W0 closes.

### 3.6 Findability itself is Peel's landscape property — carry it
Recurring shape across this area: the benefit exists and the road to it is broken (rebate row
naming a body that takes no applications; ODSP discretionary page pointing at a retired screening
tool; DSO CW linking dead respiteservices.com; Peel Renovates alive only on stale third-party
aggregators; Caledon programs invisible on caledon.ca). For Peel specifically, "how you actually
reach it" prose is not depth polish — it is the difference between a right and wrong answer, and
several answers are wrong on the government's own pages. The row-builder should expect to
contradict official links routinely in this area.

---

## §4 — CATEGORY AXES WITH ZERO COVERAGE (each needs a sweep or an explicit decision before convergence)

1. **Emergency-services disability registration** (police/fire VPRs, wandering/elopement response).
   Zero coverage by any finder — pool grep for "vulnerable person": 0 hits. Two of my three §2
   finds sit here; the axis also needs the OPP-side answer for Caledon confirmed in writing and the
   Rubicon portal loaded. *Why it matters:* elopement is a top-3 safety fear for autism/dementia
   families and registration is free and preventive.
2. **Justice-system involvement** (court support/diversion for DD and dual diagnosis, HSJCC
   presence in Peel, police record checks for vulnerable persons). Only incidental brushes (CMHA
   "Mental Health and Justice" stream inside the francophone enumeration; AYSP as a youth-justice
   body). No finder swept it. *Why it matters:* a DD/dual-diagnosis adult in a courthouse is a
   navigation emergency, and Peel's answer (CMHA Peel Dufferin justice stream? DSO protocol?) is
   currently unstatable.
3. **Sexuality, relationships and abuse-prevention education for people with DD.** Zero hits
   pool-wide. *Why it matters:* it is a standard DS service line elsewhere, a known abuse-risk
   mitigation, and exactly the kind of program a family cannot ask for by name.
4. **Tax-filing / RDSP-uptake help with a disability hook** (DTC/RDSP clinics; note ESCO is
   running a DTC webinar in 2026 — evidence of demand). Expected yield LOW (most CVITP is generic
   low-income = routing knowledge under the standing rule), so this can be a bounded named-lookup
   sweep, not a full modality.
5. **Food security with a disability hook.** Zero hits beyond generic food banks in news copy.
   Expected yield LOW; a single exact-phrase pass over the two CIOC families settles it either way.
   Name it, close it cheap, and record the absence if that is the answer.

Explicitly NOT zero (checked before naming): deafblind (CHS Deafblind Services + DBOS/AIS in
`06_sub_b`), guardianship/OPGT (02 completer Step E, incl. the "Trustees node is school-board
trustees" trap), newcomer/culturally-specific disability service (Indus, DEEN, SMILE, PCHS
mention), medically-fragile children (Darling Home, ErinoakKids respite/complex streams), autism
adult services (Kerry's Place, GOALS, YIG), assistive tech (ADRS, ADP vendor sweep), post-secondary
transition (ErinoakKids Transitions, SEAC layer), Indigenous + francophone + EarlyON + FFS (§18c
verified as claimed — I checked the four files exist and carry the work).

---

## §5 — HUNT RECORD

**Files read (11 full, 6 partial):** `peel_pool.csv` (all 240 rows, programmatic),
`00_inventory_peel.md`, `00_orchestrator_browser.md` (all 1,351 lines), all six
`00_corrections_*.md`, `07_gapfill_hunt.md`, `02_211index_hunt.md` (§Step A–F),
`01_municipal_sub_caledon.md` (targeted greps + method sections), `04_sub_schoolboards.md`
(SEAC sections), plus targeted greps across every pool file (terms: epilep, vulnerable person,
police, guardian, PCHS, Punjabi, deafblind, sexual, spina bifida, cerebral palsy, wander,
MedicAlert, food bank, tax clinic, CVITP, FASworld, Fragile X, Abilities to Work, Sawubona, OPVIC,
Windrow, 273/unaccounted, cioc_results_count).

*Register note: my §1 counts were computed against the 240-candidate register (11:00–15:37 build).
The orchestrator rebuilt to 246 candidates (120 SHIP · 80 NO-ELIG) mid-run; the six additions are
the orchestrator's own §19–§22 records, all of which §1.4, §1.10, §1.13 and §3.6b address
directly, so no §1 finding is invalidated by the rebuild.*

**Web searches run (8, all with "Ontario"):**
1. `Peel Regional Police vulnerable persons registry autism Ontario` → HIT (peelpolice.ca + coverage)
2. `Epilepsy South Central Ontario Peel Brampton Mississauga services catchment Ontario` → HIT
3. `Caledon OPP vulnerable persons registry Ontario` → HIT (Town fire registry; **no OPP registry
   found — recorded as a search-negative, not a verified absence**)
4. `"Adult Day Services" "Region of Peel" healthline ages eligibility Ontario` → HIT (caredove +
   seniors URL paths)
5. `"Peel Renovates" 2026 Ontario` → HIT (stale aggregators + second-unit successor)
6. `Mississauga "tax rebate" low income disability amount dollars property Ontario` → HIT ($571,
   stormwater auto-qualification)
7. `"Windrow Removal Assistance" Caledon Ontario` → HIT (centralwesthealthline record + staff
   report + forms host)
8. `"Oliver House" Peel Brampton Mississauga transitional housing residential care Ontario` → HIT
   (SHIP/CHO records on both healthlines + CAL1229)
No search came back empty; every one materially advanced a finding.

**Pages loaded (WebFetch, 9):** infopeel.ca/respite (live registry — leg for §1.4) ·
peelpolice.ca VPR (verbatim eligibility) · caledon.ca VPR (verbatim) · epilepsysco.org + 
/programs-services/ (catchment, programs, 2026 currency) · centralwesthealthline id=220754
(Windrow verbatim eligibility) · caredove sid/14 (ADS 18+ floor, stale-record caution) ·
marycentre.com (P075 verification) · mississaugahaltonhealthline id=60280 (Oliver House, §1.13).

**Other probes (Bash):** DNS `mississaugalegal.ca` (SERVFAIL) vs `mississaugalegalclinic.ca`
(resolves) — corroborates 06 C1 · `bccl.ca` HTTP 200 (content untested) · curl of the Windrow PDF
(`forms.caledon.ca…WindrowClearanceAssistanceForm.pdf`) → **0 bytes** — failed, listed under
BROWSER-NEEDED · r.jina.ai against the Windrow form wizard → no eligibility text returned (JS
wizard) — failed, BROWSER-NEEDED.

**Verified absences claimed by me:** none new. (The Caledon-OPP-registry negative is a
search-negative only and is listed as a BROWSER/phone item, per the fetch-only rule.)

**Sub-agents:** NONE spawned (allowance was 2; direct checks were cheaper than context transfer
on every item).

**Tool-call count:** 49 total for this run (14 Bash · 6 Read · 1 ToolSearch · 9 WebFetch ·
8 WebSearch · 2 Write · 9 Edit/Write updates after the orchestrator's mid-run message).

**I ran out of search: NO.** 8 of the per-agent-tree WebSearch budget used; ceiling not approached.

---

## BROWSER-NEEDED (exact URL + exact question)

1. `https://forms.caledon.ca/do.aspx?interviewID=E000019_WindrowRemovalAssistanceProgram&AppName=E000019_WindrowRemovalAssistanceProgram&lang=en`
   — In the wizard's DOM (including `display:none` panels): does the Windrow eligibility text match
   the healthline's "All occupants of the residence must be 65+ years of age", and is there ANY
   disability route? This is the only thing between P008 and a clean OUT-OF-SCOPE.
2. `https://www.services.tryrubicon.com/peel-regional-police/registries/registry/vulnerable-persons`
   — Does the PRP VPR registration portal load and accept registrations (JS app)? Non-blocking for
   the row; blocks only the "register online" wording.
3. `https://www.mississaugahaltonhealthline.ca/displayService.aspx?id=225833` — confirm the
   Mississauga Property Tax Rebate Program record states $571 (2025) / any 2026 figure, and quote
   its update date. (WebFetch should work — it worked on centralwesthealthline — listed here only
   because I did not spend the call.)
4. `https://epilepsysco.org/about/contact-us/` — confirm 250-A Lakeshore Rd E, Mississauga L5G 1G9
   and 905-450-1900 first-party (finishes §2.3's test 5).
5. Caledon OPP detachment (`caledon.ca/en/town-services/caledon-opp.aspx` + OPP.ca) — does Caledon
   OPP participate in ANY vulnerable-persons registry (provincial or local)? Search-negative so
   far; needs a stated answer or a phone line (905-584-2241).
