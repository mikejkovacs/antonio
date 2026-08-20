# Simcoe W0P2 — STRUCTURED EXTRACT of the ADVERSARIAL CRITIC's findings (10_critic.md)
Source: `10_critic.md` (Fable critic + 2 declared opus sub-agents). Folded in APPEND-ONLY as
S277+ so S001–S276 keep their ids. Every record here was deduped against `simcoe_pool.csv` by the
critic before counting; three of its sub-agents' "finds" were re-discoveries of pooled records
(ILS Simcoe = S053–S056 · DSASC = S207/S260–S262 · Red Cross Meals = S072) and are NOT repeated.

Hospice records are dispositioned under **ADJ-13**, the coordinator's scope ruling.

---

### 1. Special Olympics South Simcoe
KIND: program
CATCHMENT: its own words — "a very broad service area which includes: The Township of Adjala-Tosorontio · The Township of Essa · The Town of New Tecumseth · Cookstown (Town of Innisfill), and · CFB Borden"
DISABILITY_HOOK: "be eight years of age or older" and "**have an intellectual disability**" (Special Olympics Ontario athlete criteria, quoted)
AGES: 8+
COST: not published on the community page
ROUTE: contact the community coordinator; seasonal registration
URLS: https://southsimcoe.specialolympicsontario.ca — LOADED-OK (200) · https://www1.specialolympicsontario.com/districts/central-ontario/ — LOADED-OK (200, independent verification leg)
CONTACT: Hellaina Rothenburg, 1-888-333-5515 ext. 276, HellainaR@specialolympicsontario.com
CURRENCY_EVIDENCE: "2026 Softball Season… Season starts May 21 2026. We play at Alliston Union Public School, 211 Church Street North, Alliston on Thursday evenings 6:30–8 pm"; 2026 bocce season posted
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Evidence-complete on all six tests with quoted eligibility. Fills the **adapted sport** axis, which no finder was assigned. Note CFB Borden in the catchment — a military-family population nothing else in Layer 1 reaches.
SOURCE_SECTION: 10_critic.md §1 find 1

---

### 2. Special Olympics Orillia
KIND: program
CATCHMENT: Orillia; own words — "129 registered community based athletes and 58 registered school based athletes"
DISABILITY_HOOK: "have an intellectual disability" (SOO athlete criteria); community page: "We accommodate athletes **ages 8 to 65 + years**… In Orillia we have 12 sports to offer"
AGES: 8 to 65+ — squarely in population across its whole range
COST: not published
ROUTE: contact the community coordinator; live registration / cancellation / news pages
URLS: https://orillia.specialolympicsontario.ca — LOADED-OK · https://www1.specialolympicsontario.com/districts/central-ontario/ — LOADED-OK (independent leg)
CONTACT: orillia.coordinator@specialolympicsontario.ca
CURRENCY_EVIDENCE: live registration, cancellation and news pages
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Second evidence-complete adapted-sport find, and in Orillia — the city where this sweep has repeatedly found holes (OWLS, the s.319 by-law).
SOURCE_SECTION: 10_critic.md §1 find 2

---

### 3. Special Olympics — Barrie · Collingwood · Bradford · Huronia (four further communities)
KIND: provider
CATCHMENT: each community's own page
DISABILITY_HOOK: same SOO athlete criteria ("have an intellectual disability") — but not re-verified per community
AGES: 8+
COST: not published
ROUTE: per-community coordinator
URLS: per-community subdomains of specialolympicsontario.ca — LOADED-OK but bodies are COVID-era or carry undated seasons
CONTACT: per community
CURRENCY_EVIDENCE: **FAILS test 6** — COVID-era page bodies or undated seasons
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Real communities, but currency is unestablished — a page that exists is not evidence a programme runs. One call to the district coordinator (1-888-333-5515 ext. 276) settles all four. ⚠ **TRAP, do not let a build session near it: `simcoe.specialolympicsontario.ca` is Simcoe-the-town in NORFOLK COUNTY, not Simcoe County. OUT.**
SOURCE_SECTION: 10_critic.md §1 find 2 note + §2 adapted sport

---

### 4. Barrie Police Service — Vulnerable Person Registry
KIND: program
CATCHMENT: quoted — "the vulnerable person must live in Barrie"
DISABILITY_HOOK: "A Vulnerable Person is defined as a person who due to a **medical, mental health or physical condition** may exhibit patterns of behaviour that may pose a danger to that person"; page examples — "Alzheimer's Disease · **Autism Spectrum Disorder** · an **Acquired Brain Injury** · a Mental Health condition"
AGES: not gated
COST: free
ROUTE: live Rubicon portal + a 2023 PDF form; **annual re-registration required** (quoted)
URLS: https://barriepolice.ca/safety/vulnerable-person-registry/ — **403 to WebFetch, 200 to curl-with-UA and to jina** (the known bot-block false-negative pattern; method named)
CONTACT: Crime Prevention Unit, 110 Fairview Rd, Barrie · 705-725-7025
CURRENCY_EVIDENCE: live registration portal; annual re-registration cycle
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the **emergency vulnerable-person registry** axis, where the pool held only Tay's AFNR (S029). The annual re-registration is the operational fact families lose — the same shape as Barrie's tax deferral and Empower's Family Relief re-certification.
SOURCE_SECTION: 10_critic.md §1 find 3

---

### 5. Project Lifesaver Simcoe (operated by Alzheimer Society of Simcoe County)
KIND: program
CATCHMENT: quoted — "Available through the Barrie Police, South Simcoe Police, and the Collingwood and Blue Mountains O.P.P." / "Currently serving Barrie, Innisfil, and Bradford"
DISABILITY_HOOK: **NOT dementia-only** — "Individuals with conditions such as Alzheimer's Disease, Dementia, **Autism Spectrum Disorder, acquired Brain Injuries, or Mental Health challenges**"; Barrie Police adds "Be living with a cognitive impairment such as… autism…" and "**Reside with a caregiver**"
AGES: not gated
COST: **$500 one-time including the transmitter**; annual battery/band supply free
ROUTE: apply via the Alzheimer Society; **prerequisite: participant must ALSO be on the Barrie/South Simcoe VPR**
URLS: https://alzheimer.ca/simcoecounty/en/node/3783 — LOADED-OK (200) · https://barriepolice.ca/safety/project-lifesaver/ — LOADED-OK (200) · ⚠ its own advertised domain `projectlifesaversimcoe.ca` **301s to an EMPTY akaraisin page** — flag in the row
CONTACT: 705-722-1066 ext. 234 · PLS@alzheimersociety.ca · booking 1-249-888-0249
CURRENCY_EVIDENCE: live booking line; current fee; active police partnerships
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A wandering-prevention device programme whose eligibility explicitly reaches autism and ABI — squarely our population despite the Alzheimer Society's operating it. **The $500 cost matters:** in the OPP-policed two-thirds of the county this paid device is the ONLY registry-class option (record 7).
SOURCE_SECTION: 10_critic.md §1 find 4

---

### 6. CMHA Simcoe County Branch — Court Support & Diversion · Release from Custody · Community Justice Program · Dual Diagnosis Case Management
KIND: provider
CATCHMENT: quoted — "residents of Simcoe County"; youth stream "attending Court in Barrie, Orillia, Midland and Collingwood"; Release from Custody covers inmates at "Central North Correctional Centre (CNCC) Penetanguishene" + at-risk persons in North Simcoe Muskoka
DISABILITY_HOOK: Court Support — "Individuals, **16 years of age and older**, residents of Simcoe County, with a **mental health problem** who become involved with the criminal justice system"; youth "12 to 17 years of age"; Release from Custody — "…16 years of age or older and have a mental illness/mental disorder (e.g. psychiatric illness, **intellectual disability, acquired brain injury, FASD**, etc.)"
AGES: 12–17 (youth stream) · 16+ (adult streams)
COST: free; self-referral accepted
ROUTE: self-referral, Mon–Fri 9–5
URLS: https://cmhastarttalking.ca/adult-services/ — LOADED-OK (modified 2026-03-31) · /adult-services/court-support-and-diversion/ — LOADED-OK (**modified 2026-08-12, seven days before the sweep**)
CONTACT: Court office (705) 739-6577 · Release from Custody (705) 733-2113
CURRENCY_EVIDENCE: page modified 2026-08-12 — the freshest source in the entire pool
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — the pool holds the NAME only, as a bare NEEDS-VERIFICATION lead (S206) off a COVID-era partner list
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the **justice / criminal-legal** axis, which NO finder was assigned. The Release-from-Custody prose names intellectual disability, ABI and FASD explicitly — this is a developmental-disability service, not only a mental-health one. **Two further streams on the same roster are unenumerated** (Community Justice Program; Dual Diagnosis Case Management), plus a Transitional Rehabilitation Housing Program on the same page — an unread tail.
SOURCE_SECTION: 10_critic.md §1 find 5

---

### 7. VERIFIED ABSENCE — no vulnerable-person registry in the OPP-policed majority of Simcoe County
KIND: absence
CATCHMENT: the OPP detachment areas — Orillia, Nottawasaga, Huronia West, Southern Georgian Bay
DISABILITY_HOOK: N/A
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: OPP detachment pages · County paramedic Community Paramedicine pages · MedicAlert Connect Protect partner list — all read; none names a registry for these areas
CONTACT: n/a
CURRENCY_EVIDENCE: current force and County pages
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: **The registry answer is city-shaped in an area that is mostly not city.** Barrie PS and South Simcoe PS run registries; the four OPP detachment areas run none, and the County's Community Paramedicine gates on CHF/COPD/diabetes with **no disability hook**. MedicAlert Connect Protect names only Barrie Fire in Simcoe. **A family in Orillia must be told the option is Project Lifesaver's $500 device or nothing** — writing this absence is what stops a model generalising Barrie's registry across the county.
SOURCE_SECTION: 10_critic.md §2 registries + §3 item 5

---

### 8. South Simcoe Police Service — Vulnerable Person Registry
KIND: program
CATCHMENT: South Simcoe (Innisfil, Bradford West Gwillimbury)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — platform pages are weak; **South Simcoe Police's own site has NO VPR page**
AGES: not stated
COST: not stated
ROUTE: not established
URLS: third-party platform pages only — the force's own site carries nothing
CONTACT: not established
CURRENCY_EVIDENCE: **FAILS tests 4 and 6**
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named by Project Lifesaver's coverage sentence as a partner force, so it probably exists — but the force publishes nothing, so it cannot be shipped. One phone call. Do NOT infer it from the Project Lifesaver page alone.
SOURCE_SECTION: 10_critic.md §2 registries

---

### 9. VERIFIED-BY-HUNT ABSENCE — no local DTC / RDSP application help anywhere in Simcoe
KIND: absence
CATCHMENT: County of Simcoe incl. Barrie and Orillia
DISABILITY_HOOK: N/A
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: DSASC finances page (informational only) · Empower Simcoe RDSP piece (an article; 403-blocked, title-level only) · CVITP clinic listings, Midland and Orillia libraries
CONTACT: n/a
CURRENCY_EVIDENCE: current pages
FINDER_CONFIDENCE: high — **hunted, not assumed**
ALREADY_CARRIED: n/a — the axis was empty in the pool
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: **Empty in the pool AND empty in the world.** CVITP volunteer tax clinics operate in Midland and Orillia but **exclude DTC form completion** and have no disability stream; the only "help" available is private fee-per-refund consultants, which are OUT by scope. ⚑ **This interacts directly with the psychoeducational-assessment wedge: the paperwork that unlocks the DTC, and through it the RDSP, has no local helper.** Nobody fills this gap in Simcoe. Routing knowledge for the answer; a genuine landscape hole for the roadmap.
SOURCE_SECTION: 10_critic.md §2 DTC/RDSP

---

### 10. Empower Simcoe × Mackenzie Health — "Let's Socialize"
KIND: program
CATCHMENT: not established
DISABILITY_HOOK: "diagnosis from the DSM related to **neuro diversity such as ASD, FASD, or Intellectual Disability**"; content covers "understanding of healthy sexuality"
AGES: 12–16
COST: not stated
ROUTE: Sept–Dec / Jan–Apr cycles
URLS: empowersimcoe.ca — **Cloudflare-blocks all fetch**; needs a browser or a phone call
CONTACT: not established
CURRENCY_EVIDENCE: **only dated instance found is 2024** — fails test 6
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: partially — "Let's Socialize" appears inside S232's Family Support record **without its sexuality content**
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The single sexuality-and-relationships programme found in the county, with a clean quoted diagnostic gate. ⚠ Note the site blocks fetch — **the same-origin `wp-json`-in-a-browser method (runbook item 12) is the route in**, and it worked on this exact host for the Family Relief pages.
SOURCE_SECTION: 10_critic.md §2 sexuality & relationships

---

### 11. ABSENCE — no adult sexuality-and-relationships service anywhere in Simcoe
KIND: absence
CATCHMENT: County of Simcoe incl. Barrie and Orillia
DISABILITY_HOOK: N/A
AGES: adults 18–65
COST: n/a
ROUTE: n/a
URLS: Empower Simcoe · CLH · CLASS · Catulpa · E3 · SMDHU — all searched **by name, directly on agency sites**
CONTACT: n/a
CURRENCY_EVIDENCE: current agency sites
FINDER_CONFIDENCE: medium-high — the method was right, the class is genuinely hard
ALREADY_CARRIED: n/a — the axis was EMPTY in the pool
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: ⚠ **Recorded WITH its caveat: the stigmatised-class rule was applied deliberately** — community indexes systematically under-recall sexuality and relationships, so the hunt went to agency sites directly rather than through `cc.search211.ca`. That is the correct method and it still found nothing for adults. **The one youth programme (record 10) is a 12–16 offering.** An adult with a developmental disability in Simcoe has no relationships or sexuality service, and this absence should be stated rather than left as a silence — it is exactly the category where silence reads as "we didn't look".
SOURCE_SECTION: 10_critic.md §2 sexuality & relationships

---

### 12. Mariposa House Hospice (Orillia · Severn · Oro-Medonte · Ramara · Rama First Nation)
KIND: provider
CATCHMENT: Orillia, Severn, Oro-Medonte, Ramara, Rama First Nation
DISABILITY_HOOK: **NO DISABILITY HOOK** — the published gate is "life expectancy of less than three months", with no age gate
AGES: no age gate
COST: not captured
ROUTE: referral
URLS: captured by the critic
CONTACT: not captured
CURRENCY_EVIDENCE: live
FINDER_CONFIDENCE: high (on the scope call, not on the record's completeness)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: **ADJ-13 applied.** A pure prognosis gate names nothing about disability, medical fragility or a disability-shaped population. Excluded **on scope, not on quality** — the same caveat Toronto attached to the Chai Lifeline cluster.
SOURCE_SECTION: 10_critic.md §2 hospice · ADJ-13

---

### 13. Matthews House Hospice (Alliston) ⚑ OWNER FLAG
KIND: provider
CATCHMENT: Alliston / New Tecumseth area
DISABILITY_HOOK: "PPS score is 50% or less" AND "**Requires assistance with Activities of Daily Living**"
AGES: not captured
COST: not captured
ROUTE: referral
URLS: 211north record — updated 2026-03-16
CONTACT: not captured
CURRENCY_EVIDENCE: 211north record updated 2026-03-16
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION — **and flagged to the owner under ADJ-13**
RATIONALE: The **ADL-assistance clause is a stated functional-impairment requirement** — the closest thing in the hospice cluster to a disability hook, and functional impairment is precisely how our own `dx_severe_mental_illness` definition draws its line. **Borderline by design; flagged rather than closed silently**, per the ruling.
SOURCE_SECTION: 10_critic.md §2 hospice · ADJ-13

---

### 14. Hospice Simcoe · Hospice Georgian Triangle (both resolved OUT) · **Hospice Huronia — PHONE, NEVER RESOLVED** ⚑ SPLIT AND CORRECTED 2026-08-19
KIND: provider
CATCHMENT: Hospice Simcoe county-wide ("lives in Simcoe County") · Georgian Triangle (Collingwood) · Huronia (Penetanguishene)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — programme-level eligibility was not captured for any of the three
AGES: not captured
COST: not captured
ROUTE: referral
URLS: captured at organisation level only
CONTACT: not captured
CURRENCY_EVIDENCE: live organisations
FINDER_CONFIDENCE: low on scope-qualification; high on existence
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: ⚑ **CORRECTED 2026-08-19 — this record was closed too fast and ADJ-16's tally was wrong.** **Hospice Simcoe and Hospice Georgian Triangle DID resolve OUT** on their own prose (critic #2 read both). **Hospice Huronia did NOT.** Its criteria were never read — the only source was an unread referral PDF — so ADJ-16's "4 OUT" silently absorbed an unresolved case into a closed tally. **It is a PHONE item (705-549-1034), not an OUT.** Corrected hospice-axis tally: **1 SHIP (Matthews House Memory Care) · 3 OUT (Mariposa, Hospice Simcoe, Georgian Triangle) · 1 PHONE (Hospice Huronia).** **The failure mode is worth naming: an adjudication closed an axis its own cited evidence left open.** That is artefact drift, not a landscape gap — and it is the class critic #3 identified as this loop's characteristic failure. — Original rationale follows. **ADJ-13 applied — cannot be ruled either way without their own prose.** ⚠ Two cautions for whoever verifies: (a) **Seasons Centre merged into Hospice Simcoe on 2024-04-01 — do NOT model it as a separate entity**; (b) Hospice Simcoe's "Children & Teen Bereavement" stream is grief support for a **grieving** child, not a service to a **disabled** one — it ships only if its own prose names disability. Do not let the words "Children & Teen" carry it over the line; that is the title-vs-eligibility trap wearing a sympathetic face.
SOURCE_SECTION: 10_critic.md §2 hospice · ADJ-13

---

### 15. CORRECTION — the epilepsy fallback must be Epilepsy Ontario PROVINCIAL, not the York branch
KIND: correction
CATCHMENT: County of Simcoe
DISABILITY_HOOK: N/A
AGES: n/a
COST: n/a
ROUTE: Epilepsy Ontario provincial — **905-738-9431 / 1-888-984-2324**, Concord
URLS: epilepsysimcoecounty.ca — **DNS gone** · epilepsyontario.org/agency/epilepsy-simcoe-county/ — **404** · epilepsyyork.org — LOADED-OK, claims only "across York Region"
CONTACT: 905-738-9431 · 1-888-984-2324
CURRENCY_EVIDENCE: CanadaHelps lists "EPILEPSY (ONTARIO) SIMCOE COUNTY INC." (BN 107307001RR0001) as **not accepting donations**; the wound-down agency's own farewell text — "Our office is closed but we continue to serve virtually. As we transition, please contact our partners at Epilepsy Ontario by calling (905) 738-9431."
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a — corrects this sweep's own framing, not a shipped row
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: **The absence HOLDS — tested adversarially, not accepted.** No operating local agency; SEAC corroboration (S273) stands; registry-dated via CanadaHelps, which is the method runbook item 5 prescribes. **But the fallback was pointed at the wrong body:** the York branch serves only York Region, so a Simcoe family sent there is sent to another dead end. Route to Epilepsy Ontario provincial. ⚠ **Not re-verified:** C02-4's nine-municipality "areas served" list — the sub-agent read epilepsyyork.org, not the cited federation page. Citation left standing, unre-verified.
SOURCE_SECTION: 10_critic.md §4-B epilepsy

---

### 16. CORRECTION / REFRESH TRAP — epilepsyontario.org still lists a dead "Simcoe County" agency
KIND: correction
CATCHMENT: n/a
DISABILITY_HOOK: N/A
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://epilepsyontario.org/local-agencies/ — LOADED-OK, and **still lists "Simcoe County" behind a link that 404s**
CONTACT: n/a
CURRENCY_EVIDENCE: live page carrying a stale entry
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: ⚑ **A booby-trap for our own quarterly freshness pass.** A future refresher checking "is there an epilepsy agency in Simcoe?" will hit this federation page, see "Simcoe County" listed, and **re-create the agency we have just correctly established is gone**. Record the rot now so the next pass recognises it. Same class as the supportyourway.ca finding: **a live third-party page can be the stale source.**
SOURCE_SECTION: 10_critic.md §4-B epilepsy correction 2

---

### 17. TOOL FACT — `simcoe.ca/wp-json/wp/v2/search` returns IDENTICAL results for ANY query
KIND: correction
CATCHMENT: n/a
DISABILITY_HOOK: N/A
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://simcoe.ca/wp-json/wp/v2/search — LOADED-OK, and useless
CONTACT: n/a
CURRENCY_EVIDENCE: measured by the critic's sub-agent, 2026-08-19
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: ⚠ **NEVER use that endpoint as absence evidence.** It answers every query the same way, so a "zero hits" result from it means nothing. **S114's method — enumerating `/wp/v2/pages` and `/wp/v2/posts` body text — is a different and sound method, and the homemaking absence built on it stands.** Filed as a runbook item: the `/search` endpoint of a WordPress REST API is not necessarily a search.
SOURCE_SECTION: 10_critic.md §4-A homemaking
