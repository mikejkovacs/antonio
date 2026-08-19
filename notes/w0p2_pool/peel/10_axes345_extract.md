# PEEL — FINDER 10 — AXES 3, 4, 5 — STRUCTURED EXTRACT

Run date 2026-08-19. Records 1–14. Narrative + method in `10_axes345_hunt.md`.
Sub-agent A's axis-3 agency-side records are in `10_sub_a_axis3_agencies.md` and are NOT duplicated here.

---

### 1. Peel Behavioural Services — Preventative Sexual Health Education Program
KIND: program
CATCHMENT: "All adult clients must reside in the Peel region" (verbatim). Org-level: "must be over the age of two and live in the Region of Peel."
DISABILITY_HOOK: "All adult clients must reside in the Peel region and been deemed eligible for services through Developmental Services Ontario (DSO)." · population: "Our clients are adults 18 years of age and up who would benefit from learning preventative sexual health education." · curriculum: "Boundaries/Relationships/Social Skills", "Consent/Assent", "Abuse Prevention & When/How to say No", "Healthy Sexual Expression"
AGES: 18 and up
COST: not published on the page — org is a Trillium Health Partners community service (publicly funded); treat as free-pending-confirmation, do not assert
ROUTE: DSO eligibility determination is the gate. ⚠ Status verbatim: "We have reached full capacity and are temporarily pausing new referrals." Delivered in group format at a **Christian Horizons (CH)** location.
URLS: https://www.peelbehaviouralservices.ca/services — LOADED-OK (WebFetch; **403 to plain curl**, 75,193-byte WAF interstitial) · https://www.peelbehaviouralservices.ca/ — LOADED-OK (WebFetch, same 403 to curl)
CONTACT: 905-712-4124 ext 2201 (org-level, first-party). Programme-specific contact NOT published → BROWSER-NEEDED item 2.
CURRENCY_EVIDENCE: site copyright 2026; live capacity/pause banner (a stale site does not maintain a capacity notice); host org Trillium Health Partners.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — **the PROVIDER is carried (P227, and P124 as "Trillium Health Partners — Peel Behavioural Services"); this PROGRAM is not.** Extend those records, do not create a duplicate provider.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: This is critic §4 item 3 answered by name. A dedicated, DSO-gated, Peel-resident-gated sexuality/relationships/abuse-prevention education programme for adults with developmental disabilities. It is exactly "the kind of program a family cannot ask for by name" — which is why the row matters more than most. ⚠ Two clauses are load-bearing and a row omitting either is wrong: (a) the **capacity pause**, and (b) the **exclusion of individuals with pending or supervised sexual offences** — this is preventative education, NOT offence-responsive treatment, and sending the wrong family is a real harm.
SOURCE_SECTION: 10_axes345_hunt.md §A3

---

### 2. Peel Behavioural Services — Take Charge Groups
KIND: program
CATCHMENT: Region of Peel (org-level, verbatim: "must be over the age of two and live in the Region of Peel")
DISABILITY_HOOK: "Clients must have a diagnosis of ASD" · focus verbatim: "Getting Along with Others, Making Friends, Relationships & Boundaries"
AGES: 10–17
COST: not published → do not assert
ROUTE: referral to Peel Behavioural Services; delivered in group format at a **Karis Disability Services** location. Same capacity pause applies org-wide.
URLS: https://www.peelbehaviouralservices.ca/services — LOADED-OK (WebFetch; 403 to curl)
CONTACT: 905-712-4124 ext 2201
CURRENCY_EVIDENCE: site copyright 2026; live capacity banner
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The children-and-youth half of axis 3, and the only Peel programme found at any age below 18 teaching relationships and boundaries to a disability population. Pairs with record 1 to give the axis a 10–17 answer and an 18+ answer with **different agencies hosting the room** (Karis vs Christian Horizons) — a routing fact a family cannot derive.
SOURCE_SECTION: 10_axes345_hunt.md §A3

---

### 3. Brampton Meals on Wheels
KIND: program
CATCHMENT: "Area Served : Brampton and area"
DISABILITY_HOOK: "Older adults, handicapped persons and convalescents whom are unable to prepare meals for themselves and whose limitations make it difficult to obtain adequate food services"
AGES: not stated as a bar; the eligibility is functional, not age-gated
COST: "$7.50 per meal"
ROUTE: "24 hour notice * application accepted over the phone"
URLS: https://www.centralwesthealthline.ca/displayService.aspx?id=60574 — LOADED-OK (curl 200, 68,799 bytes)
CONTACT: as published on the record (phone intake); see record
CURRENCY_EVIDENCE: healthline record with a "last completely updated" stamp; meals "prepared at Peel Manor under the direction of a dietitian" ties it to a live Region of Peel facility
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The Brampton equivalent of the already-carried Caledon Meals on Wheels, and the disability hook is on the eligibility line, not inferred. The **therapeutic-diet streams are the operational detail that decides usability**: "pureed, minced, renal, lactose, gluten free, vegetarian" — dysphagia and renal accommodation, i.e. a medically-fragile/technology-adjacent population can actually eat these meals. Also weekend and holiday meals. ("Handicapped persons" is the source's dated wording — quote it as the source's, do not adopt it in our prose.)
SOURCE_SECTION: 10_axes345_hunt.md §M5

---

### 4. Central Registry — Food Support Programs
KIND: administrator
CATCHMENT: "Area Served : Halton Hills, Milton, Mississauga, Oakville, and Toronto (Etobicoke)"
DISABILITY_HOOK: "Individuals with physical and financial limitations * applicants are assessed for eligibility * assessment to apply for special rate"
AGES: not stated
COST: "Prices vary according to meals ordered * might be eligible to special rates based on the eligibility and assessment" — i.e. a subsidy exists and is assessed
ROUTE: "Call for more information or apply on line" — centralised intake
URLS: https://www.mississaugahaltonhealthline.ca/displayService.aspx?id=190988 — LOADED-OK (curl 200, 64,382 bytes)
CONTACT: as published on the record
CURRENCY_EVIDENCE: healthline record with "last completely updated" stamp
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: This is a **routing body, not just a provider** — "Centralized intake to connect to local food delivery programs and resources based on client's need * food options may include congregate dining, meal delivery, food banks", plus "Food Advisor Supports". For Mississauga it is the single door behind several of the other records here, and it applies a **physical-limitation** gate plus an assessed subsidy. Exactly the kind of one-call answer this project exists to give. ⚠ Covers Mississauga but **NOT Brampton or Caledon** — the Peel split again; pair with record 3 and with Caledon Meals on Wheels.
SOURCE_SECTION: 10_axes345_hunt.md §M5

---

### 5. Good Neighbour Project GTA — Supplies and Groceries Delivery Service
KIND: program
CATCHMENT: "Area Served : GTA"
DISABILITY_HOOK: "Seniors and persons with disabilities"
AGES: not stated as a bar
COST: "None" — "delivery service is free of cost, the purchaser is only responsible for the payment of their items"
ROUTE: "Call"
URLS: https://www.centralwesthealthline.ca/displayService.aspx?id=194637 — LOADED-OK (curl 200, 59,643 bytes)
CONTACT: as published on the record
CURRENCY_EVIDENCE: healthline record with "last completely updated" stamp
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **The single most transferable find on axis 5.** It is the published answer to "I qualify for the food bank but I physically cannot get there" — verbatim, volunteers "can do foodbank hamper pick-ups, grocery shops for food and essential supplies and medication pick-up" for people "unable to support themselves and do not have access to a support system". That converts every generic Peel food bank from unusable to usable for a housebound disabled person, which is why it is worth more than its own record suggests. ⚠ "GTA" is a loose catchment — confirm Peel coverage on the call before the row promises it.
SOURCE_SECTION: 10_axes345_hunt.md §M5

---

### 6. Sai Dham Food Bank — Sai Dham Canada
KIND: program
CATCHMENT: "Area Served : Peel Region and Greater Toronto Area"
DISABILITY_HOOK: "For low income families, seniors, older adults, physically and mentally challenged. Different eligibility criteria for different program"
AGES: not stated
COST: "Free"
ROUTE: "Call or email". Emergency Food Assistance: "short verification conducted and once qualified, food is delivered to the doorstep free of cost"
URLS: https://www.centralwesthealthline.ca/displayService.aspx?id=202391 — LOADED-OK (curl 200, 71,847 bytes)
CONTACT: as published on the record
CURRENCY_EVIDENCE: healthline record with "last completely updated" stamp
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Names disability in its own eligibility field AND delivers to the door. Held at NEEDS-VERIFICATION rather than SHIP for one honest reason: "Different eligibility criteria for different program" means the disability gate may attach to only one stream, and the record does not say which. One call settles it. **Process note: this record sat inside finder 09's own node 10572 and was triaged past by name** — it is the measured instance of the critic's §1.7 name-triage risk producing a false exclusion.
SOURCE_SECTION: 10_axes345_hunt.md §C1

---

### 7. Seva Food Bank — Malton — grocery-delivery stream
KIND: program
CATCHMENT: "Area Served : Brampton and Mississauga (with postal codes L5B, L5C, L4V, L5S, L4T, L5T and L5P)"
DISABILITY_HOOK: "Grocery Delivery: For homebound clients within catchment areas" — a functional gate on the stream. Agency-level eligibility is generic: "For low income families".
AGES: not stated
COST: "None"
ROUTE: appointment for pickup; delivery stream route not separately published
URLS: https://www.centralwesthealthline.ca/displayService.aspx?id=172326 — LOADED-OK (curl 200, 70,040 bytes) · https://www.mississaugahaltonhealthline.ca/displayService.aspx?id=172321 (Wolfedale Rd site) — LOADED-OK (curl 200, 69,281 bytes)
CONTACT: as published on the records
CURRENCY_EVIDENCE: healthline records with "last completely updated" stamps
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: "Homebound" is a functional-impairment gate and is the commonest real disability hook in this category, but it is on a stream inside a generic low-income food bank. Under the standing rule the agency is routing knowledge; **the delivery stream is the row**. Verify the stream is live and how to ask for it. Note the postal-code gate is tighter than the named municipalities.
SOURCE_SECTION: 10_axes345_hunt.md §C1

---

### 8. CORRECTION — Langar Seva Meal & Support Services (`CDR1679`): eligibility, catchment and route are ALL wrong as carried
KIND: correction
CATCHMENT: **carried as** "Durham, Peel, Toronto, York and parts of Halton". **Actual, verbatim:** "Brampton, Mississauga, Oakville, North York, Toronto, Etobicoke, Scarborough, Woodbridge, Markham, Union Ville" — **Durham is absent and Caledon is NOT served.**
DISABILITY_HOOK: **carried as** "cannot cook due to complex medical issues". **Actual, verbatim, a four-part conjunctive test:** "Services are available to all individuals who are: • unable to cook due to a serious health issue and • are living at home, and • have no support from family, and • are able to direct their own dietary needs"
AGES: not stated
COST: "Free"
ROUTE: **carried as** "Registration by phone or Google Form". **Actual, verbatim:** "A referral from a registered health practitioner is required; our staff will also conduct a final assessment" — **a family cannot self-refer.**
URLS: https://www.centralwesthealthline.ca/displayService.aspx?id=166572 — LOADED-OK (curl 200, 65,580 bytes)
CONTACT: as published on the record; client application form at www.langarseva.ca
CURRENCY_EVIDENCE: healthline record with "last completely updated" stamp; carried under a different (snipeel) record whose prose is thinner
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — as `CDR1679`, disposition NEEDS-VERIFICATION
SUGGESTED_DISPOSITION: SHIP (correction applied) — the hedge can be LIFTED
RATIONALE: Three row-breaking defects in one carried record. ⚠ **"Able to direct their own dietary needs" is the same measured trap clause as Peel Cheshire Homes' "must clearly direct own services"** — it excludes anyone requiring substitute decision-making, i.e. a large part of the DD population. That is now the **third** measured instance of this clause class in Peel and it should become a standing check. Upside: the conjunctive "and" test (serious health issue AND unable to cook AND no family support) is a genuine functional-impairment gate, which **resolves the orchestrator's own scope doubt** — chronic illness alone was never the hook here.
SOURCE_SECTION: 10_axes345_hunt.md §C2

---

### 9. CORRECTION — finder 09's axis-5 absence line is a node-coverage artefact
KIND: correction
CATCHMENT: n/a (method finding, Peel-wide)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: healthline nodes 10107 · 10901 · 10933 · 10172 on BOTH instances — all LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: node listings read 2026-08-19
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE (narrowed, not withdrawn)
RATIONALE: 09 wrote "across 4 food nodes on 2 instances… no other food program states a disability eligibility gate", from nodes 10572/10978/10719. **Four food nodes it never opened exist** — 10107 Meal Delivery Services, 10901 Frozen Meals, 10933 Shopping and Grocery Assistance, 10172 Dietitian Services — and every find above came from them. The axis verdict survives (Peel's food-BANK layer is generic low-income = routing knowledge) but the claim as written is false. **The generalisable rule: in the food category the disability hook is almost never on the food, it is on the DELIVERY.** Recommend the runbook adopt "Meal Delivery Services" and "Shopping and Grocery Assistance" as standing food-axis node names for every area.
SOURCE_SECTION: 10_axes345_hunt.md §M5, §C1

---

### 10. Deaf Services Canada — free Tax Clinic (formerly Silent Voice Canada Inc)
KIND: program
CATCHMENT: "Areas Served : Greater Toronto Area - including Peel Region ; Peel Region" (verbatim, Peel named twice)
DISABILITY_HOOK: agency eligibility, verbatim: "serves Deaf adults, youth, children, and their families in an American Sign Language (ASL) environment" · programme, verbatim: "free Tax Clinic every spring for low income families" — listed under **Deaf Adult Services**
AGES: adults (Deaf Adult Services stream)
COST: free
ROUTE: "Self referral"
URLS: https://www.snipeel.ca/record/CDR0072 — LOADED-OK (curl 200) · https://silentvoice.ca/ — **301 → https://www.deafservices.ca/** LOADED-OK (curl 200, 349,030 bytes) · https://silentvoice.ca/category/sv/tax-clinic/ — **404 under the new site** · https://deafservices.ca/deaf-adult-services — 404
CONTACT: 416-463-1104 · TTY 416-463-3928 · silent.voice@silentvoice.ca · 60 St. Clair Ave E, Suite 400, Toronto
CURRENCY_EVIDENCE: CIOC record **Last Full Update 29 Jan 2026**; new site **© Copyright 2026**; live job posting for an Employment Support Specialist **"One each in Peel & York"**; charitable reg **107980625 RR0001** matches across old and new identity
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no (the PROVIDER is — `P136` "Silent Voice Canada Inc"; this PROGRAM is not)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **This partially refutes finder 09's axis-4 verdict** that "no Peel CVITP host, legal clinic or DS agency advertises a disability stream". A free tax clinic delivered in ASL by a Deaf-serving agency that names Peel in its catchment twice **is** disability-specific tax help — the accommodation (ASL) *is* the disability hook, even though the clinic's own means test is generic low-income. Held at NEEDS-VERIFICATION on one open question the sources do not answer: **the agency is Toronto-located and the tax clinic's delivery location is not published** — is it run for Peel clients, or only in Toronto? One call settles it. ⚠ Do NOT record the agency's address as 75 Watline Ave, Mississauga — that is **CDRCP's directory footer**, and a search summariser attributed it to Silent Voice during this run. Same error class as orchestrator §20.
SOURCE_SECTION: 10_axes345_hunt.md §A4

---

### 11. CORRECTION — Silent Voice Canada Inc has RENAMED to Deaf Services Canada
KIND: correction
CATCHMENT: "Greater Toronto Area - including Peel Region ; Peel Region"
DISABILITY_HOOK: "serves Deaf adults, youth, children, and their families in an American Sign Language (ASL) environment"
AGES: all ages
COST: varies by programme
ROUTE: self-referral
URLS: https://silentvoice.ca/ — **301 Moved Permanently → https://www.deafservices.ca/** (LOADED-OK) · https://www.snipeel.ca/record/CDR0072 — LOADED-OK, still carries the OLD name and the OLD website
CONTACT: as record 10
CURRENCY_EVIDENCE: new site © 2026; **charitable registration 107980625 RR0001 is identical across both identities**, which is what proves rename rather than replacement; "Deaf Services Canada is a Catholic Charities agency supported by ShareLife"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — `P136` "Silent Voice Canada Inc"
SUGGESTED_DISPOSITION: SHIP (correction applied to P136)
RATIONALE: A half-applied rename of exactly the class the pool has already measured elsewhere. **The directory record was fully updated on 29 Jan 2026 and still publishes the retired name and the retired URL** — so record freshness did not catch it, which is worth noting against any freshness-date-based trust rule. Peel relevance is not incidental: the agency is currently hiring an Employment Support Specialist for **Peel & York**, and it also now serves Alberta. Note the org has separately been flagged in this area as a gap — the specialist Deaf directory missing the biggest Deaf agency (critic §3.5).
SOURCE_SECTION: 10_axes345_hunt.md §A4

---

### 12. ABSENCE — post-offence / responsive socio-sexual treatment for adults with DD in Peel
KIND: absence
CATCHMENT: Region of Peel
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (this is the absence)
AGES: 16+/18+
COST: n/a
ROUTE: n/a
URLS: https://www.snipeel.ca/record/CDR0373 (Serenity Supports — the only hit, and it is OUT of scope) — LOADED-OK · https://www.peelbehaviouralservices.ca/services — LOADED-OK (states the exclusion)
CONTACT: n/a
CURRENCY_EVIDENCE: Serenity record Last Full Update **21 Dec 2020**; `theserenitycentre.com` has **no DNS A record** (`dig` → NOERROR, ANSWER: 0) while `whois` shows the registration still ACTIVE
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Peel's only sexuality-education programme for adults with DD **explicitly excludes** individuals with pending sexual offences or under supervision for them. The only body in Peel's own disability directory offering the responsive service — Serenity Supports, whose listing names "socio-sexual assessments", "therapy for persons with inappropriate sexual behaviours or offences", "Abuse Prevention" and "Healthy Sexuality" — is **Service Level (60) Commercial** (private business → OUT of scope), Hamilton-located, six years stale, and its website no longer resolves. Provincial fallback is CPRI's Sexual Behaviours Team (London). **Method (§3.6b): 15 vocabularies across THREE off-host index families — `www.snipeel.ca`, `peelfamilyconnect.cioc.ca`, and both healthlines. ⚠ Carry this as "no indexed non-commercial Peel provider", NOT "does not exist" — see record 14.**
SOURCE_SECTION: 10_axes345_hunt.md §A3b, §MA3

---

### 13. ABSENCE — no stated disability accommodation on Peel Public Health's sexual-health service
KIND: absence
CATCHMENT: "Areas Served Peel Region"
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — eligibility is generic, verbatim: "People who need sexual health services"
AGES: all ages ("anonymous HIV/AIDS testing (to all ages)")
COST: "None ; Free testing and treatment of sexually transmitted infections"
ROUTE: "Drop-in * no referral * no Ontario Health Insurance Plan (OHIP) card required for testing"
URLS: https://peelfamilyconnect.cioc.ca/record/MHL0707 — LOADED-OK (curl 200) · https://peelfamilyconnect.cioc.ca/record/BRA0083 — LOADED-OK (curl 200)
CONTACT: 905-799-7700; c/o Healthy Sexuality, PO Box 630, 7120 Hurontario St, Mississauga L5M 2C1; site "Fully Accessible"
CURRENCY_EVIDENCE: **MHL0707 Last Full Update 30 May 2019 — six years stale**, and its published website is the retired `region.peel.on.ca/health/sexuality/index.htm` form
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: The service **does** offer "sexuality and relationship counselling" and runs "six Healthy Sexuality Clinics throughout the Region", and the site is physically accessible — but **no disability adaptation, communication accommodation or adapted stream is stated anywhere** across the two CIOC records I opened or the two healthline records finder 09 opened (Brampton 151426, Malton 151427). Physical accessibility is not a cognitive or communication accommodation. Worth carrying as the honest answer to "can my son with a developmental disability use the public sexual-health clinic?" — the published answer is "nothing says otherwise, and nothing says how".
SOURCE_SECTION: 10_axes345_hunt.md §A3b

---

### 14. ABSENCE (method) — the index layer under-reports axis 3 by at least one whole programme
KIND: absence
CATCHMENT: Region of Peel
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: `www.snipeel.ca` bresults × 15 vocabularies — LOADED-OK · `peelfamilyconnect.cioc.ca` bresults × 15 vocabularies + 4 subject-taxonomy strings — LOADED-OK · both healthlines (563 record bodies, inherited from finder 09's sub-agent)
CONTACT: n/a
CURRENCY_EVIDENCE: all queries run 2026-08-19
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: **The most important negative result of this run, and it is about method, not about Peel.** Peel Behavioural Services' Preventative Sexual Health Education Program (record 1) appears in **NONE** of the three index families — not snipeel, not peelfamilyconnect, not either healthline — even though the agency itself is indexed in all of them. So a fully-executed, 15-vocabulary, three-off-host-index sweep **would have returned a confident verified absence on this axis, and it would have been wrong.** Consequences: (a) records 12 and 13 must be worded as *"no indexed Peel provider"*, not *"does not exist in Peel"*; (b) the §3.6b protocol (≥2 vocabularies + ≥1 off-host index) is **necessary but demonstrably not sufficient** for a service class this stigmatised — an agency-site read is required, and should be added to the protocol for any axis where the service is one agencies under-publish; (c) there is a further taxonomy finding — the CIOC controlled-vocabulary string **"Sexuality/Reproductive Health Education" returns exactly 2 Peel records, both of them Peel Public Health**, so the cell name exists and is simply not applied to DD services. §3.6b's vocabulary defect in a fifth form: not a missed source, and not even a missing cell name — **an unapplied one.**
SOURCE_SECTION: 10_axes345_hunt.md §MA3
