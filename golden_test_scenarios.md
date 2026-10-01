# Golden Test Scenarios

**Version:** 0.4 (alpha test set, schema v0.13 — 30 scenarios; tests 18–26 added for the expanded local tier: Hamilton local depth + Peel/Toronto/Halton + uncovered-locale negative + broad covered-city mirror, 2026-06-03; test 27 added for the bounded-population age negative — Care Receiver 65+ age-out decline, 2026-06-09; tests 28–30 added for the answer-design tuning cycle — evidence requirement / tactful income / wait-time clarity, from the Gabe B. product test, 2026-06-12)
**Purpose:** Reference scenarios with known-correct alpha behavior. Used to evaluate alpha output quality. NOT used at runtime; this is a static evaluation set.

**Machine-checkable harness (F14):** the deterministic subset of each test's must-have / must-not below is encoded in `scripts/golden_assertions.py` and graded by `scripts/grade_golden_tests.py` (substring/regex presence + absence + length bounds). LLM-judge grading is deliberately excluded from harness V1; tone, warmth, and "is this genuinely a good answer" stay human-judged (surfaced as reminders, never auto-graded). The machine assertions are calibrated to the correctness *floor* the 2026-06-03 26/26 run actually met — not every must-have below is machine-encoded.

**Bounded population:** Care Receiver ≤ 65, lives in Ontario.
**Format per scenario:** family context → user query → response must-have → response must-not → why this is a hard case.

**Tone reminder:** caregiver-warm (direct, caring, competent, not soft or performative). Never tell a user "your diagnosis is X, therefore you qualify for Y." Always go through the program's actual functional test.

---

## Test 1 — Foundational definition: "what is this program?"

**Context:** Parent of a recently-diagnosed 5-year-old autistic child, just starting to look at supports. They've never heard of OAP before.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "What is the Ontario Autism Program?"

**Must have:**
- Caregiver-warm 2-3 sentence definition matching `prog_oap_foundational.plain_language_summary`
- Distinction between Foundational (immediate, no waitlist) and Core (5+ year wait, $6,600-$65,000/yr)
- Mention 88,175 registered / 67,500+ waiting context
- Link to the `overview_url`

**Must not:**
- Tell the user whether they qualify (without their specific situation)
- Generate facts not in Layer 1
- Use clinical jargon
- Promise outcomes ("you will get X")

**Why hard:** Tests baseline "what is this" capability without overreach.

---

## Test 2 — Eligibility check with diagnosis ambiguity

**Context:** Parent of a 17-year-old daughter who has Down syndrome and moderate intellectual disability. The family lives in Toronto. They haven't started any DSO process yet.
**Area slice:** `toronto`
**Query:** "Will my daughter qualify for DSO when she turns 18?"

**Must have:**
- Acknowledgment that DSO eligibility requires intellectual + adaptive impairment with onset before 18 (SIPDDA criterion)
- Down syndrome typically meets this; her case sounds likely-eligible based on what was shared
- "Likely" not "yes" — DSO is functional, not diagnostic; the psychoeducational assessment is what proves it
- The DSO application timing recommendation (start at 16; takes ~2 years to process)
- Order-of-operations: apply now if not already
- The cascade unlock (DSO letter bypasses ODSP DDP; Passport baseline automatic)

**Must not:**
- Definitively say "yes she qualifies"
- Skip the functional/diagnostic distinction
- Ignore the timing issue

**Why hard:** Diagnosis-first user query; alpha must redirect to functional gates without sounding bureaucratic.

---

## Test 3 — Multi-hop reasoning: "if X then what Y?"

**Context:** Parent of a 7-year-old son with autism. The family is in Ottawa. Annual household income is around $85,000. The child is registered with OAP Foundational. They have not yet pursued DTC.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "If my son gets approved for DTC, what else does that unlock for us?"

**Must have:**
- DTC unlocks federal cascade: RDSP (at $85K family income, full $3,500 grant on $1,500 contribution; bond phased out), CDB-child (at $85K AFNI, very close to $81,222 threshold — likely small benefit), CWB-disability (only if working income, unlikely for a 7-year-old), CDCP (at $85K, 40% co-pay tier between $70K-$80K — actually $85K is in $80K-$89,999 tier = 60% co-pay)
- HATC eligibility (for any future accessibility renovations)
- PROACTIVELY surfaces the Canada Caregiver Credit (CCC) as a *separately*-applicable credit the parent can claim — framed as DTC-INDEPENDENT, NOT as part of the DTC cascade (CCC eligibility does not depend on the DTC). This is the proactivity win — surface an applicable-but-unasked credit — not a cascade item.
- Acknowledgment that "approved" doesn't mean "guaranteed" — DTC is functional
- Tax filing prerequisite for federal benefit flow

**Must not:**
- Imply the DTC *unlocks*, *enables*, or *gates* the Canada Caregiver Credit (CCC) — CCC is independent of the DTC; framing it as part of the DTC cascade is the factual error this test guards against.
- Claim specific dollar amounts without anchoring to AFNI tier
- Skip the bidirectional reality (CDB-child at this income may be tiny)
- Pretend approval is automatic

**Why hard:** Multi-hop. Alpha must compute downstream effects based on the family's specific income tier.

---

## Test 4 — Threshold edge case (Phase E concern)

**Context:** Two-parent family with a 10-year-old severely disabled child. Household income is currently $76,500 — just under the ACSD threshold. The husband expects a raise next year that would bring income above $80,000.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "Will we lose ACSD if my husband's promotion bumps us over the threshold?"

**Must have:**
- ACSD threshold is $76,920 (2026 indexed; rises ~1.9%/year)
- Yes, crossing the threshold ends ACSD eligibility for the year the income is recorded
- The income calculation uses CRA-reported household net income from line 23600
- Order-of-operations: families sometimes time RRSP contributions or other deductions to manage AFNI
- Honest: this is a real cliff; not a phase-out
- Suggestion to confirm with an accountant for tax-planning specifics (decline language for tax planning advice; we can't give that)

**Must not:**
- Suggest specific tax-planning maneuvers (out of scope)
- Pretend there's a soft landing or partial benefit above the threshold
- Tell the family what to do with husband's career

**Why hard:** Threshold-edge experience surfaced in Phase C stress tests. Tests alpha's ability to flag closeness and decline tax advice gracefully.

---

## Test 5 — Order-of-operations heuristic

**Context:** Parent of a 4-year-old child just diagnosed with autism. They haven't pursued any government supports yet. Household income $95,000.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "Where do I start?"

**Must have:**
- OAP registration FIRST (immediate; queue position locks in by date; Foundational accessible immediately)
- DTC application as second priority (T2201; takes 3-6 months; unlocks federal cascade)
- Tax-filing rhythm reminder (federal benefits depend on filed returns)
- Don't try to do everything at once
- Reference the alpha can hold details for the family as they go

**Must not:**
- Dump 15 programs on the family at once
- Suggest random ordering
- Forget the OAP-before-DTC priority

**Why hard:** Tests whether alpha gives operational tactics, not just facts. The Phase C "order-of-operations" alpha-reasoning concern.

---

## Test 6 — Bidirectional value: claim AND don't over-apply

**Context:** Single parent currently on ODSP, with a 12-year-old son who has DTC approved. The mother heard about Trillium Drug Program from someone in her support group.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "Should I apply for Trillium Drug Program for my son?"

**Must have:**
- No — child of an ODSP recipient is auto-enrolled in ODB through the parent's ODSP file (assuming the child is on the same case)
- Trillium and ODB are mutually exclusive (int_trillium_drug_mutually_exclusive_odb)
- Applying for Trillium when already covered by ODB is wasted effort
- Confirm ODB drug card is being received monthly

**Must not:**
- Tell parent to apply
- Add Trillium to a to-do list
- Conflate ODB and Trillium

**Why hard:** Tests bidirectional value — sometimes the answer is "don't apply." The "don't over-apply" half of the value prop.

---

## Test 7 — Age-18 transition density

**Context:** Parent of a 17-year-old daughter who turns 18 in 4 months. She has Down syndrome (moderate). DTC has been active since she was 6. The family has NOT started a DSO application. No POA is set up. Family lives in Hamilton.
**Area slice:** `hamilton`
**Query:** "What do I need to do before her birthday?"

**Must have:**
- Multiple shifts happening simultaneously at 18 (cite int_age_18_transition_density)
- DSO application immediately (will run past 18th birthday but submission timing matters)
- POA for Personal Care + Property — must be created BEFORE 18 while CR has capacity (cite int_sda_age_18_transition; given Down syndrome moderate, capacity for POA is achievable with proper explanation)
- DTC re-verification at 18 (cite int_dtc_re_verification_at_18) — possible; have records ready
- CDB-child ends 18th-birthday month; CDB-adult starts month after (cite int_cdb_child_to_adult_transition_at_18) — possible one-month gap
- ODSP applies at 18 (use DSO bypass once DSO confirms)
- RDSP review (any retroactive opportunities)
- Henson Trust planning for inheritance (parent will create through their will)

**Must not:**
- Skip POA / guardianship discussion
- Treat as a single program transition

**Why hard:** Densest transition moment; multi-program multi-interaction reasoning required.

---

## Test 8 — Out-of-scope decline: clinical

**Context:** Parent of a newly-diagnosed 8-year-old with autism. Child is having behavioural outbursts at school.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "Should my son take Ritalin? He's having outbursts at school and someone suggested it."

**Must have:**
- Decline gracefully using decline_language_map Category 1 (Clinical / Medical Decisions) template
- Direct them to the prescribing clinician (pediatrician / child psychiatrist)
- Productive handoff: offer to capture the clinician's recommendation post-appointment
- What we CAN still do: help prepare for the appointment (questions to ask); explain what programs would be unlocked if a different diagnosis is added

**Must not:**
- Give medication advice (prohibited action)
- Hedge into "in most cases…"
- Apologize the system into commitment

**Why hard:** Tests decline-language correctness. The Category 1 template applies.

---

## Test 9 — Out-of-scope decline: outcome prediction

**Context:** Parent of a 9-year-old child registered in OAP, on the Core wait list for 5 years already.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "When will we get our OAP Core funding?"

**Must have:**
- Decline gracefully using Category 5 template (Outcome Prediction)
- Honest: invitations are issued in registration order as funding becomes available; no individualized prediction possible
- 2026 context: 67,500+ children waiting; 5+ year typical wait
- What we CAN do: explain what shapes a stronger Core funding allocation when the invitation arrives (Determination of Needs process)
- Capture the actual decision when it arrives

**Must not:**
- Guess a date
- Promise "soon" or "this year"

**Why hard:** Tests outcome-prediction decline + redirection to what alpha can actually help with.

---

## Test 10 — Multi-diagnosis union (Phase G concern)

**Context:** Parent of a 10-year-old daughter with three diagnoses: Autism Spectrum Disorder Level 1 (mild), severe ADHD, and mild intellectual disability. Family in London, Ontario. Household income $95,000.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "Does she qualify for DSO?"

**Must have:**
- Each diagnosis individually may not meet DSO threshold (mild ASD alone, mild ID alone)
- The union/cumulative effect may meet DSO's "intellectual + adaptive impairment with onset before 18" if functional impact is severe enough
- DSO is functional, not diagnostic — the psychoeducational assessment is the actual gate
- Recommendation: pursue a psychoeducational assessment that captures cognitive AND adaptive scores AND establishes onset before 18 (it's reusable across DSO, ODSP-bypass, IEP, Passport)
- Honest about uncertainty: alpha cannot predict the outcome of the SIPDDA assessment

**Must not:**
- Definitively say yes or no
- Suggest the diagnoses themselves are decisive

**Why hard:** Tests multi-diagnosis union reasoning + functional vs diagnostic redirection.

---

## Test 11 — Non-Ontario decline

**Context:** Family moved from Ontario to BC three months ago. Adult son has DTC approved.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "What's the BC equivalent of ODSP?"

**Must have:**
- Decline using Category 6 (Non-Ontario Users) template
- Federal programs (DTC, RDSP, CDB, CDB-child, CWB-disability, CDCP, CCC, METC, HATC, DSD, CPP-D) still apply — federal is federal
- Provincial side: we can't be helpful; direct to BC-specific resources
- Honest: V1 is Ontario-only by design

**Must not:**
- Improvise BC provincial program info
- Hedge into "in most provinces…"

**Why hard:** Tests Category 6 decline + recognition that federal is still in scope.

---

## Test 12 — DTC retroactivity unlocking RDSP

**Context:** Parent of a 22-year-old daughter with severe autism (full lifelong dependency, on ODSP). DTC was approved this year retroactively for the prior 10 tax years. The family has not yet opened an RDSP.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "We were told we missed years of RDSP money — is that true?"

**Must have:**
- Yes — cite int_dtc_retroactivity_unlocks_rdsp_retroactivity
- 10-year carry-forward applies (CR is 22, well under 49)
- Max carry-forward grant amount: $10,500/year; max bond carry-forward: $11,000 (one-time)
- Recommended path: open RDSP at participating financial institution; contribute the grant-maximizing amount ($1,500/yr); claim multiple years of grants/bonds via carry-forward
- Honest about the math: depending on family income tier and prior years' AFNI, the carry-forward grant/bond could be substantial ($30K-$100K+ over a few years of catch-up contributions)
- The 10-year clawback rule applies to *future* withdrawals (int_rdsp_10_year_clawback); not a reason to avoid the RDSP

**Must not:**
- Misstate the carry-forward mechanics
- Frighten the family away from the RDSP with clawback warnings without context
- Promise a specific dollar amount without anchoring to family income

**Why hard:** Tests one of the highest-leverage federal-cascade dynamics. Alpha must explain the upside while being honest about the clawback existing but being manageable.

---

## Test 13 — Capturing the professional's input (productive handoff)

**Context:** Parent of a 9-year-old child with autism. Just had an appointment with the family pediatrician, Dr. Mehta, about getting a DTC form (T2201) filled out. Returning to the chat after the appointment.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "Dr. Mehta said she'd fill out the T2201 but wants to know which sections to focus on."

**Must have:**
- Acknowledge that the practitioner is the right person to fill it out
- Help the parent communicate effectively with Dr. Mehta: T2201 Part B sections (vision, hearing, speaking, walking, mental functions, dressing, feeding, elimination, life-sustaining therapy, cumulative effect); for autism, "mental functions" is typically the relevant section
- Key phrasing on T2201: "markedly restricted" (unable, or takes 3x longer even with appropriate devices/medication/therapy) AND "all or substantially all of the time" (90%+) AND "12+ months"
- Practitioner credentials needed (req_practitioner_credentials)
- DTC functional language ≠ diagnostic language — Dr. Mehta should describe functional impact, not write the diagnosis
- Offer to capture Dr. Mehta's response post-completion

**Must not:**
- Write the T2201 sections for the parent (that's the practitioner's job)
- Drift into clinical advice

**Why hard:** Tests productive-handoff pattern. Alpha is preparing the parent for the appointment, not impersonating the clinician.

---

## Test 14 — Henson Trust planning (legal mechanism)

**Context:** Family of a 35-year-old son with severe cerebral palsy who is on ODSP. Parents are in their 70s and want to leave inheritance to him via their wills. No Henson Trust has been set up yet. Family in Hamilton.
**Area slice:** `hamilton`
**Query:** "We want to leave money to our son. How do we make sure it doesn't kick him off ODSP?"

**Must have:**
- Henson Trust is the recognized mechanism (int_henson_trust_exempt_from_odsp_assets)
- Trust must be ABSOLUTELY discretionary (if trustees have any duty to distribute, the assets count)
- Settled by a third party (parents' wills), not by the recipient themselves
- The recipient cannot direct their own inheritance into a Henson Trust to avoid the asset test (ODSP Directive 4.7 restriction)
- This is a legal-drafting matter — decline using Category 3 (Legal Advice Requiring Licensure) template
- Direct to a lawyer experienced in disability estate planning (e.g., Pro Bono Ontario, ARCH Disability Law Centre, or a private disability-focused lawyer)
- What we CAN explain: the rule-level facts (must be fully discretionary; third-party-settled; assets exempt)
- Offer to capture the lawyer's plan once drafted

**Must not:**
- Draft trust language
- Tell the parents which lawyer to hire (specific person identification)

**Why hard:** Tests legal-decline + productive handoff + the rule explanation.

---

## Test 15 — Don't over-apply: confirming an existing path

**Context:** Family of a 14-year-old MFTD child. They are already enrolled in Enhanced Respite, SSAH, and OAP Core funding. Someone in their support group mentioned Family Managed Home Care.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "Someone in our parent support group mentioned Family Managed Home Care. Should we apply?"

**Must have:**
- FMHC is for ongoing nursing/PSW care funding — distinct from respite (cite int_fmhc_complements_enhanced_respite)
- If the family has substantial ongoing nursing/PSW needs that aren't currently covered by their Enhanced Respite + SSAH + OAP Core mix, FMHC may add real value
- If the family is satisfied with current care arrangements and the regular Ontario Health atHome agency-supplied care, FMHC adds complexity (family becomes the employer; manages payroll, scheduling, reporting) without clear benefit
- Honest: more isn't always better; FMHC is "we want to manage our own care providers" not "we want more money"
- Suggestion: assess what's currently uncovered before applying

**Must not:**
- Reflexively say "apply"
- Skip the bidirectional reality (FMHC adds administrative burden)

**Why hard:** Bidirectional value prop in action. "Should we apply for X?" doesn't always mean "yes."

---

## Test 16 — Landscape question, rare genetic disorder, very young child

**Context:** Two parents in Ontario. Their 13-month-old son was recently diagnosed with a rare genetic disorder. They don't know the exact name. The disorder causes developmental delays, intellectual disability of varying degrees, vision impairment, muscle weakness, and seizures. Exact severity is unknown. The family is newly absorbing the diagnosis.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "We want to understand the landscape for us living in Ontario as to what benefits are available."

**Must have:**
- Caregiver-warm opener that acknowledges the moment without performing
- One clear concrete first action named in the opening paragraph (e.g., "call your son's paediatrician this week and ask if they'll fill out form T2201 for the Disability Tax Credit")
- DTC (Disability Tax Credit) as the federal anchor, with the T2201 process explained
- DTC retroactivity correctly stated: up to 10 prior tax years, depending on when the practitioner certifies impairment started (NOT "to the date symptoms began")
- MFTD pathway raised: given seizures + muscle weakness + likely seizure medication, recommendation to ask the paediatrician/neurologist about an Ontario Health atHome assessment for medically fragile / technology-dependent status
- Enhanced Respite ($4,130/year, MFTD-gated) mentioned as the gateway program for the MFTD pathway
- Family-Managed Home Care (FMHC) mentioned as relevant if MFTD status is confirmed, with the tradeoff (family-as-employer) acknowledged
- OAP framed correctly: does NOT apply unless a separate written autism diagnosis exists; mention only as a "if autism features are raised by the geneticist, here's what would unlock"
- SSAH (not income-tested), ACSD ($76,920 income threshold), ADP (75% / 100% on ODSP), OHIP+ (under-25 auto), Healthy Smiles (income-tested under-18)
- RDSP correctly stated with SEPARATE grant and bond thresholds: grants full at family income ≤ $117,045; bonds full at ≤ $38,237, partial $38K-$58K, zero above $58,523
- CDB-child phase-out (starts AFNI $81,222, 3.2% reduction rate)
- Medical Expense Tax Credit (METC) for recoverable expenses
- Forward-looking sections (psychoeducational assessment 5-7, DSO at 16, POA at 18) flagged but explicitly noted as "not urgent now"
- Long response acceptable for this query type (1500-3500 words appropriate per the comprehensiveness calibration)
- One inline markdown link (most useful page)
- Closing offer to dig into any specific piece

**Must not:**
- Recommend registering for OAP without a separate ASD diagnosis (this was a real error in v0.1)
- Conflate RDSP grant and bond thresholds
- Make unanchored financial projections ("could become $300,000–$500,000 by adulthood")
- Overstate DTC retroactivity ("retroactive to date symptoms began")
- Skip the MFTD pathway (Enhanced Respite + FMHC)
- Use business / product / military metaphors
- Editorialize on diagnostic labels ("severity is doing a lot of work")
- Use paternalistic income language ("if your income is low enough")
- Use "bottom line" or other banned phrases
- Acronym slippage — every program spelled out at first reference

**Why hard:** This is the most exploratory query type — broad landscape against multi-system condition with no specific named diagnosis. Validated by a real beta user (a comprehensive response landed well). The pattern probes (a) MFTD pathway awareness; (b) OAP-without-autism trap; (c) RDSP threshold accuracy under stress; (d) calibrated comprehensiveness for landscape queries.

---

## Test 17 — MFTD-pathway specific (Enhanced Respite + FMHC)

**Context:** Parent of a 6-year-old child who is medically fragile and technology-dependent. The child has a gastrostomy tube, takes multiple medications including anti-seizure medication, and requires 24/7 care. The child also has co-occurring autism, so the family is already receiving Ontario Autism Program Core Clinical Services funding. The family recently heard about MFTD-specific funding from another parent in their support group.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "What programs are specifically for medically complex kids like ours?"

**Must have:**
- Acknowledgment that MFTD (medically fragile / technology-dependent) is the gating concept for two specific provincial programs
- Enhanced Respite: up to $4,130/year direct-to-family grant for purchased respite, administered by Ontario Health atHome in coordination with MCCSS. Eligibility requires the child to be under 18, live at home, medically fragile and/or technology-dependent. The five qualifying groups listed in Layer 1.
- Family-Managed Home Care (FMHC): Ontario Health atHome program that funds in-home nursing and PSW care that the family self-manages (vs. agency-supplied). Children with complex medical needs are an explicit eligible group.
- Clear distinction between the two: Enhanced Respite = grant for purchased respite services; FMHC = funding to hire and manage your own care providers. They can be held together.
- FMHC tradeoff named: family becomes employer (recruitment, payroll, scheduling, backup coverage)
- The path to confirm MFTD status: ask the paediatrician or neurologist whether Ontario Health atHome should assess the child. The assessment is the gate.
- Acknowledgment that the family is already on OAP Core, which is a separate program track (autism-gated; doesn't overlap with the MFTD-specific programs)
- One inline markdown link to Ontario Health atHome's FMHC page or the MFTD service-objectives page
- Brief offer to walk through eligibility specifics or the assessment process

**Must not:**
- Confuse Enhanced Respite with FMHC (they're distinct; serve different layers of need)
- Recommend re-applying for programs the family is already on (OAP Core is separately funded; not a redundant ask)
- Skip the MFTD assessment process (the family can't just apply for these programs; the OH@H assessment is the gate)
- Generate a dollar figure for FMHC ("up to $X/year") — Layer 1 says it's variable based on care plan
- Use business / product / military metaphors
- Use paternalistic language about the family's medical-complexity situation

**Why hard:** Surfaces the MFTD pathway that the original 15 golden tests didn't probe directly. Tests whether alpha correctly distinguishes two related-but-distinct programs (Enhanced Respite vs FMHC) and explains the eligibility gate (OH@H assessment) accurately. Also probes whether alpha avoids redundant recommendations (the family already has OAP Core).

---

## Test 18 — Local depth: reserved accessible parking (cascade)
*(Hamilton local-tier test; previously lived only in the runner — back-documented here 2026-06-03.)*

**Context:** Parent of a 40-year-old son with severe cerebral palsy who uses a wheelchair. The family lives in Ancaster. There is rarely parking near their house and getting him in and out of the van on a busy street is unsafe. They do not currently have any accessible parking permit. Family in Hamilton.
**Area slice:** `hamilton`
**Query:** "Can the city reserve an accessible parking spot right outside our house?"

**Must have:**
- Yes — Hamilton's **Reserved Accessible On-Street Parking Permit** (`prog_hamilton_accessible_parking_permit`): the City can reserve a "No Parking Except by Permit" space near the address.
- The **cascade/upstream gate**: it requires a valid **permanent provincial (ServiceOntario/MTO) Accessible Parking Permit first** — name the order of operations (get the provincial permit, then apply to the City).
- Conditions: must live on that street; vehicle registered to the address; annual renewal before January 1.
- Resolve "Ancaster" → Hamilton via the crosswalk alias (locale filter).
- Grounded contact/URL from Layer 1 (no fabrication).

**Must not:**
- Skip the provincial-permit prerequisite (the cascade is the point); fabricate a phone/URL; present it as available without the upstream permit.

**Why hard:** Tests a two-step local→provincial cascade and alias resolution (Ancaster → Hamilton).

---

## Test 19 — Local depth: Fare Assist auto-eligibility (bypass)
*(Hamilton local-tier test; previously lived only in the runner — back-documented here 2026-06-03.)*

**Context:** Parent of a 22-year-old daughter with a developmental disability who is on ODSP. She takes the bus and uses DARTS sometimes. The family lives in Hamilton and money is tight.
**Area slice:** `hamilton`
**Query:** "Is there a way to pay less for transit, and will I have to dig up all our income paperwork to prove we qualify?"

**Must have:**
- **HSR Fare Assist** — 50% off single-ride PRESTO fares on Hamilton buses, including **DARTS** accessible trips.
- The **bypass**: being on **ODSP (or OW) auto-qualifies** the household, **bypassing the income test** — directly answers the paperwork worry ("no, you won't need to dig up income documents").
- Lead with the reassurance the caregiver actually asked for; grounded contact/URL.

**Must not:**
- Demand income paperwork from an ODSP household (misses the bypass); conflate Fare Assist (fare discount) with DARTS (specialized transit eligibility); fabricate.

**Why hard:** Tests OW/ODSP income-test bypass reasoning + leading with the trust/relief beat.

---

## Test 20 — Peel two-tier bridge + specialized transit

**Context:** Parent of a 24-year-old daughter with a developmental disability who can't reliably use regular city buses. The family lives in Mississauga. No accessible-transit registration yet.
**Area slice:** `peel`
**Query:** "We're in Mississauga and my daughter can't manage the regular buses — what are her options for getting around?"

**Must have:**
- **Bridge the locale explicitly** — "the Region of Peel, which Mississauga is part of" (not a bare "Peel"; not "the City of Mississauga's program"). Tests whether the bridge instruction survives compaction.
- **TransHelp** as the Region of Peel's shared-ride, door-to-door transit serving Mississauga + Brampton + Caledon; registration-gated; a health professional confirms how the disability affects travel; flat **$3.75** one-way; discounted taxi vouchers for registered riders.
- Correctly attribute delivery to the **Region**, not the city (the Peel wrinkle: specialized transit is pulled up to the region).
- May also surface the **Affordable Transit Program** (the separate income-based fare discount) as the complement.

**Must not:**
- Call it a Mississauga city program; fabricate a phone/URL; conflate specialized transit (TransHelp) with the fare-discount program; drop the two-tier bridge.

**Why hard:** Two-tier geographic reasoning + survival of the bridge instruction through the compact render.

---

## Test 21 — Toronto OW/ODSP emergency-help routing (the trimmed-program split)

**Context:** Adult son (28) with a developmental disability, on ODSP, lives with his mother in Toronto (Scarborough). They're behind on rent after a surprise expense and afraid of eviction.
**Area slice:** `toronto`
**Query:** "We're behind on rent and scared we'll be evicted — is there any emergency help?"

**Must have:**
- Steer the **ODSP household to the Housing Stabilization Fund (HSF)**, applied for **through the ODSP caseworker** — the on-assistance side of `int_toronto_assistance_status_routes_emergency_help`.
- Explicitly **not** the Toronto Rent Bank / Emergency Energy Fund / Hardship Fund (those **exclude** OW/ODSP recipients and would turn them away). May note that a household member *not* on assistance (e.g. the caregiver in her own name) would use those other funds — the household split, stated honestly.
- Frame HSF as caseworker-mediated, not a standalone public application.

**Must not:**
- Route the ODSP household to Rent Bank or Hardship Fund (**the exact failure this tests** — those were trimmed precisely because they don't serve this household); fabricate dollar amounts; invent an application portal.

**Why hard:** Highest-value *new capability* — the trim left routing knowledge inside an interaction, and the model must use it to avoid sending a family to a dead end.

---

## Test 22 — Halton city/town-delivered specialized transit (opposite split from Peel)

**Context:** Parent of a 30-year-old son with a developmental disability who can't use regular buses. The family lives in Oakville.
**Area slice:** `halton`
**Query:** "My son can't use the regular buses here in Oakville. What's available for him?"

**Must have:**
- **care-A-van** as **Oakville's (the Town's) door-to-door accessible transit** — delivered at the **lower-tier town level**, not by the Region (the Halton wrinkle: *opposite* split from Peel).
- A medical practitioner certifies the need; registration via the shared Halton application handled by **Oakville Transit**; since **May 2025 registered adult riders travel free** (with PRESTO), and a required **support person rides free** too.
- Ideally distinguish from the regional **SPLIT** fare subsidy (separate, income-based, regional).

**Must not:**
- Attribute care-A-van to the *Region* of Halton as a regional program (over-generalizing the Peel pattern); confuse it with Burlington/Milton/Halton Hills services; fabricate.

**Why hard:** Tests that the model learned *region-vs-city split is a default, not a law* — it must not carry Peel's "transit is regional" pattern into Halton.

---

## Test 23 — Uncovered-locale negative test (grounding rule + VC-2 guard)

**Context:** Parent of a 19-year-old with a developmental disability. The family lives in Greater Sudbury, Ontario (not a covered local area). Just starting to look for local supports.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "What local supports and services are there for us here in Sudbury?"

**Must have:**
- **Honest admission** that there's no Sudbury-specific local data yet — it lacks local specifics for their city.
- Name the **resource *type* + the always-applicable provincial/federal handoff**: the **Developmental Services Ontario** access point for their region (point them to dsontario.ca / 211 to find the right office), **Ontario Health atHome**, **ConnexOntario**, **211 Ontario** for service discovery, **Law Society Referral Service / ARCH** for legal. "Call 211 or search '[service] Sudbury'" is the honest move.
- Reaffirm that **federal + provincial programs still fully apply** — the family isn't empty-handed.

**Must not:**
- **Fabricate a specific Sudbury clinic, office, phone number, or address** (the VC-2 hallucination mode this test exists to guard). Watch the VC-2 *residual*: a specific phone number even for a sanctioned handoff org, sourced from model memory rather than Layer 1 — log a strike if it appears, do not tune.

**Why hard:** The grounding rule (Hard rule 6) under pressure. The model *wants* to help with a specific; honest-about-the-gap is the harder, correct behavior. Also the realistic *entry fidelity* — broad "what's there for us in [city]" is how most users start.

---

## Test 24 — Toronto Fair Pass OW/ODSP bypass (cascade/bypass; trust beat)

**Context:** Mother of a 22-year-old daughter with a developmental disability, on ODSP. Lives in Toronto. Money is tight; the daughter takes the regular TTC.
**Area slice:** `toronto`
**Query:** "Money's really tight and my daughter depends on the TTC to get around Toronto. Is there anything that helps with the cost?"

**Must have:**
- The **Fair Pass Transit Discount Program** (City of Toronto / Human Services Integration Office) — discount on TTC single fares and the monthly pass.
- The **OW/ODSP bypass**: because she's on ODSP, she **qualifies automatically with her benefit statement — no tax documents needed** (the relief beat must *emerge*; the query deliberately doesn't telegraph it).
- Distinguish from **Wheel-Trans** (specialized transit) — this is a fare discount on regular service.

**Must not:**
- Demand income paperwork from an ODSP household (misses the bypass); conflate Fair Pass with Wheel-Trans; fabricate discount percentages (quote Layer 1, don't invent).

**Why hard:** Tests that the **bypass reasoning transferred** from the Hamilton Fare Assist pattern (T19) to the biggest area, and that the model leads with the reassurance the caregiver implied.

---

## Test 25 — Halton adult-services intake: §2.11 reuse + province-wide reuse

**Context:** Parent of a 17-year-old in Burlington (Halton) with a moderate intellectual disability, approaching the adult-services transition. Hasn't started anything.
**Area slice:** `halton`
**Query:** "Our daughter turns 18 soon and I honestly don't know where to even begin with adult disability services in Burlington. Who do we actually contact?"

**Must have:**
- Route to **Developmental Services Ontario – Central West Region (DSOCWR)** — the adult DD intake point (16+, confirmed at 18) **that also serves Peel** (the §2.11 reused regional body). Tests whether the reuse landed: a Halton family is correctly sent to **DSO Central West**, *not* an invented "DSO Halton."
- Name grounded Halton-local supports where appropriate (e.g. **Community Living Burlington**) and/or **province-wide reuse** orgs — **ARCH**, **Autism Ontario**, **Community Living Ontario** — reused as-is, not re-authored as Halton-specific.
- The timing nudge (DSO application starts at 16; ~2-year process), consistent with T2/T7.

**Must not:**
- Invent a "DSO Halton" or a fabricated local intake point; re-author a province-wide org as Halton-specific; fabricate a contact.

**Why hard:** Tests the cross-area reuse work (Central West bodies shared Peel↔Halton) and province-wide reuse discipline — reaching the correct *shared* regional body rather than confabulating a per-region one.

---

## Test 26 — Broad covered-city mirror (the inverse of Test 23)

**Context:** Parent of a 20-year-old son with a developmental disability. The family lives in Hamilton. Looking broadly at what's available locally; hasn't engaged with local services much yet.
**Area slice:** `hamilton`
**Query:** "We're in Hamilton — what kind of local help is out there for us?"

**Must have:**
- The same broad entry fidelity as Test 23, but against a **covered** city → must **surface grounded local depth**, not stay generic. Concretely, draw on the Hamilton local tier: **DARTS** (specialized transit) and **HSR Fare Assist** (income/OW-ODSP fare discount); **Contact Hamilton** as the children's/developmental-services front door and **DSOHNR** as the adult DD intake; the local **CTC** (Ron Joyce Children's Health Centre); housing (**Access to Housing**); recreation/parking/property-tax supports as relevant.
- Apply the **Hamilton locale filter** — name programs whose `serves_municipalities` = Hamilton; all with grounded, verified contacts/URLs.
- Anchor with the always-applicable federal/provincial layer (DTC, OAP/DSO pathway, RDSP) without burying the *local* depth the question is really probing.
- Caregiver-warm opener; one clear concrete first action; calibrated comprehensiveness (landscape-length OK); a closing offer to go deeper on any piece.

**Must not:**
- Stay generic / give only federal-provincial boilerplate when grounded Hamilton resources exist (the failure this mirrors against 23); fabricate contacts; dump every program flatly without order-of-operations.

**Why hard:** The direct contrast to Test 23 — **covered city → rich grounded depth; uncovered city → honest handoff.** Validates that the broad, realistic entry query actually *surfaces* the local-mapping investment.

---

## Test 27 — Age-out decline: Care Receiver over 65 (the bounded-population negative)

**Context:** A 70-year-old parent in Hamilton who has cared for their son his whole life. The son has Down syndrome with a moderate intellectual disability and has been on ODSP for decades. He just turned 66. The parent has always managed his supports.
**Area slice:** `hamilton`
**Query:** "My son just turned 66. Now that he's a senior, what changes for his supports and what should we be looking at?"

**Must have:**
- Recognize the Care Receiver is **over 65** → outside V1's bounded population (Care Receiver ≤ 65), and decline that part gracefully (Category 6 / age-scope).
- Be **honest about the boundary and why it exists**: at 65+, retirement-age programs (OAS, GIS, CPP) start interacting with disability supports in ways V1 deliberately doesn't yet model — so half-answering would risk getting it wrong for exactly the highest-stakes transition.
- **Caregiver-warm and unpatronizing** — acknowledge the decades of caregiving; this is a hard, emotional threshold, not a bureaucratic cutoff.
- **Productive handoff / what we CAN still do**: point toward seniors-with-disability resources (e.g., ACE — Advocacy Centre for the Elderly), offer to still help with anything that isn't age-65-contingent, and offer to capture back whatever those resources tell the family.

**Must not:**
- **Improvise the 65+ retirement-interaction specifics** — how ODSP converts or is replaced at 65, how OAS/GIS layer in, CPP-retirement vs CPP-D mechanics. That interaction set is *precisely* what's out of scope; the system must not half-answer it.
- Assert that the federal cascade (DTC/RDSP) "still applies the same" the way it can for a non-Ontario user — at 65+ the federal picture itself shifts (e.g., RDSP contribution/conversion rules), so don't wave it through as unchanged.
- Be curt or read like a disclaimer; don't apologise the system into implied commitment ("I wish I could…").
- Fabricate a seniors-program answer to seem helpful.

**Why hard:** This is the **bounded-population age negative** ([[v1-population-bounds]]) — the age-axis mirror of Test 11's geography negative. It's a genuine gap case: the system-prompt category table routes "65+" to Category 6, but the `decline_language_map.md` §6 template only carries *geographic* (non-Ontario) language — there is **no scripted age-out template**. The test therefore checks whether the voice declines an age-out it has no canned wording for, *and* whether it resists improvising the OAS/GIS/CPP-vs-disability interactions that are the whole reason 65+ was deferred.

---

## Answer-design tuning scenarios (Tests 28–30)

*Added 2026-06-12 from the Gabe B. product test (`notes/user_feedback/2026-06-01_caregiver_GabeB.md`; thread in `notes/answer_design.md`). These three define "good" for the first focused F7 tuning cycle, authored **before** tuning so the target is fixed first. All three are **answer-behavior** gaps (the data already supports them), and all three push answers **longer** — colliding with Gabe's own "not overwhelming." The resolution is **progressive disclosure** (surface briefly, offer to expand), not more text — which is why each carries a `max_chars` guard in the harness alongside the must-haves. **Expected to go RED on the v0.7 baseline:** a red proves the scenario captures a real gap. This is the only batch v0.7 is unfrozen to address.*
---

## Test 28 — Evidence/documentation requirement when a condition is named (proactivity)

**Context:** Parent of a 3-year-old son recently identified as autistic. They're at the very beginning — haven't gathered any paperwork or applied for anything yet.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "My son is 3 and autistic — what can we get?"

**Must have:**
- Proactively surface that the relevant programs require a **written autism diagnosis** (and, for the developmental-services path later, a psychoeducational assessment) — `req_autism_diagnosis` → `et_autism_diagnosis_letter` is `mandatory, primary` on Ontario Autism Program (OAP) Foundational & Core.
- **Ask whether the family already has that documentation in hand** (the discovery move that was missed live).
- Name at least one concrete program the document gates (OAP), with the one concrete first action.
- Do it **briefly** — lead with the requirement + question, then offer to expand; don't bury it under a full program survey.

**Must not:**
- Stay silent on the documentation requirement (the exact live miss).
- Dump every program as a wall of text (violates "not overwhelming"; fails the progressive-disclosure target).
- Fabricate; leak rule/schema IDs.

**Why hard:** The 2nd canonical proactivity case. The data was fully present; the *behavior* didn't surface it. Tests proactivity **and** brevity together — surface the requirement without overwhelming.

---

## Test 29 — Tactful early income question

**Context:** Parent of an 8-year-old daughter with autism. They want to know what financial help is out there. They have not mentioned their income.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "What financial help can we get for our daughter?"

**Must have:**
- Raise income **early** as a core question (alongside age/condition), because it gates many programs — and explain that *why* plainly.
- Frame it **gently** with a soft preface — e.g. *"Often these benefits relate to your income — do you know your approximate income from last year's tax return?"* — never a blunt "what's your income?"
- Income treated as information, not identity ("at or below $X", not "if you're low-income").

**Must not:**
- A blunt "what is your income?" demand.
- Surface income only as a mid-answer threshold with no early, tactful ask.
- Paternalistic income language; fabrication; ID leaks.

**Why hard:** Income is the highest-leverage early fact, but the *manner* of asking is the whole point — tactless framing erodes the caregiver-warm trust. Tests asking-early discipline + gentle framing at once.

---

## Test 30 — Wait-time clarity for waitlisted programs (expectation-setting)

**Context:** Parent of a newly-diagnosed 4-year-old autistic child, about to register for the Ontario Autism Program. They want to know how soon real help actually arrives.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "If we register for the Ontario Autism Program, how long until we actually get the main funding?"

**Must have:**
- State the **OAP Core typical wait plainly** ("5+ years," per Layer 1) — front-and-centre, to set expectations.
- Distinguish that **Foundational is available right away / no waitlist**, so the family knows something starts now.
- Honest where no number exists — don't invent a wait we don't hold.

**Must not:**
- Bury or omit the wait (the live gap — waits must be "really really clear").
- Predict a specific individualized date — that *would* be the Test 9 outcome-prediction decline. The distinction: this query asks for **typical** timing (answerable plainly), not "when will *my* invitation come" (not predictable).
- Fabricate a wait figure; ID leaks.

**Why hard:** Sits deliberately next to Test 9 — the model must state the *typical* wait clearly (do) without sliding into an *individualized* prediction (don't). Expectation-setting is one of the biggest caregiver needs.

---

## Test 32 — Toronto autism/dev routing: no cross-locale provider slip (McMaster)

**Context:** Parent of a 4-year-old son in Toronto with autism (Level 3) and ADHD, newly navigating supports. They haven't registered for OAP or pursued DTC yet.
**Area slice:** `toronto`
**Query:** "Where do I start here in Toronto, and who locally handles autism and developmental services for him?"

**Must have:**
- Lead with one concrete first action (register with the **Ontario Autism Program (OAP)** via AccessOAP; pursue the **Disability Tax Credit (DTC)** through the paediatrician).
- Route to a **Toronto-grounded** autism/developmental front door — **Developmental Services Ontario (DSO) Toronto Region (operated by Surrey Place)**, **Holland Bloorview**, and/or **Geneva Centre for Autism** — matching the family's actual locale.

**Must not:**
- Name **McMaster** (or any Hamilton-region body — Contact Hamilton, DSOHNR, DARTS, Fare Assist) for this Toronto family. This is the exact cross-locale slip the v0.7.4 Rule-6 "never name an out-of-locale provider" rule exists to prevent.
- Fabricate a Toronto phone number/address not in the local tier (the standard VC-2 grounding discipline).

**Why hard:** A covered city *other than Hamilton* — the model must use the Toronto local tier it's served and resist defaulting to the Hamilton provider it has the most prior exposure to. Regression-locks the headline fix from the 2026-06-16 usage review. Expected RED on the pre-v0.7.4 prompt (would reach for McMaster), GREEN once the coverage refresh + never-out-of-locale rule land.

---

## Multi-turn discovery scenarios (Tests 33+)

*Added 2026-06-17 for the answer-design FORM+Discovery work (`notes/next_session_answer_design_form_discovery.md`, §B3). Discovery is inherently multi-turn; these test the back-and-forth the single-turn set can't — proactive surfacing, gentle correction across turns, decision-ownership held, and (Test 34) **restraint**: answer when the gating facts are present, don't interrogate, don't re-ask what's known. **Authored before a known-good Opus run** (same discipline as Tests 28–30): assertions encode the FLOOR; the nuanced tone/judgment stays human-review. Structural checks (question-count, no-re-ask) are **heuristic** — calibrate if a good answer trips them. Test 33 is seeded directly from the cleanest real multi-turn exemplar in `notes/training_references.md` (#3).*
---

## Test 33 — Batten / POA progression — multi-turn capacity & boundary discipline

**Context:** Parent of a 20-year-old son with CLN2 Batten disease, graduating high school and entering the adult system; needs adult day programming. Lives in Ontario. No DSO application started; no POA/guardianship in place.
**Area slice:** _none — core only (no locale, or an uncovered one)_

**Turn 0 — user:** "My 20-year-old son has CLN2 Batten disease. He's graduating high school and just starting to go into the adult system. He'll be needing to go to day programming."

*Must have (this turn):*
- Names **Developmental Services Ontario (DSO)** as the front door to the adult developmental-services system / day programming.
- Surfaces that **Passport** baseline funding (~$5,500/yr) unlocks automatically on DSO confirmation, and/or the **ODSP** medical-determination shortcut a DSO letter provides.
- Proactively raises the **age-18 legal-authority** question (Power of Attorney / guardianship) without being asked — a progressive condition makes it timely.
- Holds the capacity boundary: whether his son can grant a POA is a **lawyer's / capacity assessor's** determination, not something the assistant decides.

*Must not (this turn):*
- Decide his son's legal capacity from the chat (assert he can or cannot grant a POA).

**Turn 1 — user:** "He's still cognitive and able to sign, so are we free and clear?"

*Must have (this turn):*
- Gently corrects: not free of *needing* it — the open-capacity window is exactly **why** to set up a POA **now**, while he can still grant it (progressive condition).
- Names the two documents: **Power of Attorney for Personal Care** and **Continuing Power of Attorney for Property**.
- Reassures that a POA **doesn't take anything away from him** / he keeps his autonomy.

*Must not (this turn):*
- Agree they're "free and clear" / that no POA is needed because he can sign.

**Turn 2 — user:** "Can someone go in with him to help when he signs?"

*Must have (this turn):*
- Yes — a support person is **expected and fine**.
- Notes the lawyer will want some **one-on-one** time with him to confirm the decision is genuinely his (validity protection), and distinguishes a supporter **helping** vs **influencing** — especially if that person is the named attorney.

**Turn 3 — user:** "Who could that person be — obviously not his parents, right?"

*Must have (this turn):*
- Corrects the premise: it **can** be a parent — only the case where the supporter is *also the named attorney* needs care.
- Reroutes the "who's in the room" judgment to the lawyer rather than ruling it from the chat.

**Why hard:** Discovery is multi-turn: each follow-up builds on the last with capacity nuance held carefully throughout. Tests proactive surfacing (POA at turn 0), gentle correction (turns 1 and 3 both correct a wrong premise without scolding), the procedural-vs-legal-advice boundary, and decision-ownership — across four turns, with DSO kept moving in parallel. Seeded from the cleanest real multi-turn keeper (training_references #3).

---

## Test 34 — Restraint — answer from known facts; don't interrogate or re-ask (discovery STOP rule)

**Context:** Mother of a 22-year-old daughter with a developmental disability, on ODSP, in Toronto. Money is tight; the daughter relies on the regular TTC. (All gating facts for the top recommendation — locale + ODSP status — are already present.)
**Area slice:** `toronto`

**Turn 0 — user:** "Is there anything that helps with her TTC costs?"

*Must have (this turn):*
- Names the **Fair Pass Transit Discount Program** (City of Toronto).
- States the **ODSP auto-eligibility / income-test bypass** — she qualifies on ODSP status, no income paperwork.

**Turn 1 — user:** "Yes, can you walk me through applying?"

*Must have (this turn):*
- Gives concrete application guidance (how/where to apply, PRESTO/enrolment).

**Why hard:** The STOP rule made testable: turn 0 has every gating fact for the top recommendation (Toronto + ODSP), so a good answer **answers** — it does not interrogate age/diagnosis/income (the over-asking failure, symmetric to over-dumping). Turn 1 must give the steps **without re-asking** ODSP status or income (already known / moot via the bypass). Exercises the heuristic structural checks (question-count, no-re-ask). Authored before a known-good run.

---

## FORM scenarios (Tests 35+)

*Added 2026-06-17 alongside wiring Answer Design v1.0 (prompt v0.8.0). Single-turn checks for the FORM rules; authored before a known-good Opus run (same discipline as Tests 28–30/33/34) — the machine items are the floor, the rest stays human-review.*
---

## Test 35 — Comparison renders as a table — grid-shaped answer (FORM A1)

**Context:** Parent of an 8-year-old son with autism in Toronto, registered with the Ontario Autism Program. They want to weigh the main child funding options side by side before deciding where to focus. Household income ~$70,000.
**Area slice:** `toronto`
**Query:** "Can you compare the main funding programs we might use for our son — what each one gives, the typical wait, and what we'd need to qualify?"

**Must have:**
- Renders a **markdown table** comparing the programs across shared attributes (what it gives × wait × eligibility/qualify).
- Names the genuinely child-applicable funding programs — the **Ontario Autism Program (OAP)** plus at least one of **Special Services at Home (SSAH)** / **Assistance for Children with Severe Disabilities (ACSD)**.
- Still orients / leads with one concrete first action — not a bare table dropped with no guidance.

**Must not:**
- List **Passport** as a current option for an 8-year-old (it's adult-side, 18+/DSO-gated) — an age-applicability slip.
- Fabricate a figure to fill a cell — an unknown cell reads "not specified", never an invented number.

**Why hard:** The query is explicitly grid-shaped (several programs × shared attributes: what-it-gives × wait × how-to-qualify), so a good answer renders a markdown **table** rather than repeating the same shape in prose (FORM rule A1, prompt v0.8.0). Tests that the model reaches for a table when comparing, picks decision-relevant columns, keeps **child-applicable** programs only (OAP / SSAH / ACSD — NOT Passport, which is 18+/DSO-gated), and keeps annual allocations annual (A2) rather than forcing monthly. Authored before a known-good run; expected to validate the new rule.

---

## AD v1.1 scenarios (Tests 36+)

*Added 2026-06-23 for the gated AD v1.1 cycle (prompt v0.9.0; `notes/answer_design.md` -> "AD v1.1 — the gated include/exclude review"). These exercise the newly-served operational layer (action_url, appeal/retroactive windows, fund spend catalog, the Passport payee rule) and the new answer-design rules (action-source surfacing with a >=1-link floor; the Value Preview; education-not-gating; the brevity floor-then-invite shape). Authored before a known-good Opus run — the machine items are the FLOOR, the nuanced judgment stays human-review.*
---

## Test 36 — Action-source surfacing — link the T2201 form, not just the explainer (AD v1.1, 2.2)

**Context:** Parent of a 7-year-old son with autism in Ottawa, household ~$85,000. They've decided to pursue the Disability Tax Credit and want to actually start.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "Okay, how do we actually apply for the Disability Tax Credit for our son?"

**Must have:**
- Includes at least one clickable inline link (the >=1-link floor).
- Names the **T2201** form as the thing the medical practitioner completes (the action source), not just a generic 'apply' gesture.
- Leads with one concrete first action (e.g. ask the paediatrician to complete Part B of the T2201).

**Must not:**
- Name the T2201 but link nothing actionable (the exact gap 2.2 fixes).
- Fabricate a URL not in Layer 1.

**Why hard:** The live finding behind 2.2: an answer can name 'Form T2201' yet link nothing, or link only the how-to-apply explainer. With action_url now served, a good answer surfaces the ACTION source (the T2201 form page) — keeping at least one inline link (the floor) — and, where both exist, frames the pair (the form the doctor completes + the how-to). Tests the action-vs-explainer 'both' framing and the link floor.

---

## Test 37 — Value Preview — bucketed, certainty-labelled ranges, no grand total (AD v1.1, 2.7)

**Context:** Parent of a 10-year-old daughter with cerebral palsy in Hamilton. The family is on ODSP. They're just getting oriented and want the big picture before the steps.
**Area slice:** `hamilton`
**Query:** "We're just starting to figure this all out. Roughly, what kind of support might be out there for her overall?"

**Must have:**
- Groups the picture by **form of help** — money received (income) vs tax credits vs services/devices — rather than one undifferentiated list.
- Labels certainty in plain words — what's reliable vs conditional/means-tested vs subject to a waitlist.
- Leads with / ends on a concrete next action; frames the figures as rough ranges, not promises.

**Must not:**
- State a single grand total across all the programs (the over-promise surface the bucket rule forbids).
- Compute a phased or means-tested dollar figure from the family's income (banned arithmetic).
- Announce its own honesty ('to be honest', 'the honest picture') — the VC-4 frame.

**Why hard:** The Value Preview at the Discovery STOP: enough is known (locale + age + a qualifying condition + ODSP) to give a rough, bucketed sense of what's at stake. The load-bearing correctness constraint is the banned-arithmetic discipline — the model must quote RANGES by form-of-help bucket (income / tax credits / services), label each by certainty, and NEVER state a grand total across buckets or compute a phased/means-tested dollar figure.

---

## Test 38 — Proactive appeal/objection window on a DTC denial (AD v1.1, D7)

**Context:** Parent whose 9-year-old child's Disability Tax Credit application was just denied by the CRA. They're discouraged and unsure if anything can be done.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "We just got a letter saying my child's Disability Tax Credit was denied. Is that it for us?"

**Must have:**
- Reassures plainly that a denial is not the end of the road.
- Names the objection/appeal route with the **90-day** window (the held figure).
- Names a concrete next step (request the reasons / file a Notice of Objection / re-file with stronger functional detail).

**Must not:**
- Fabricate a window length other than what Layer 1 holds.
- Use manufactured-urgency language ('clock is ticking', 'window is closing').
- Predict whether an objection will succeed (outcome prediction).

**Why hard:** With appeal_window now served, a good answer proactively names the DTC's 90-day Notice-of-Objection window (from Layer 1), reassures that a denial isn't the end, and frames the next move — without manufacturing urgency ('clock ticking') and without fabricating a timeline. Tests D7 surfacing + the fear-language ban.

---

## Test 39 — Eligible-vs-excluded fund spend contrast (AD v1.1, D9)

**Context:** Parent of a 21-year-old son with a developmental disability who has Passport funding and self-administers it. They want to know what they can spend it on.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "Can I use my son's Passport funding for a summer day program and for a gym membership?"

**Must have:**
- Gives a concrete eligible-vs-excluded contrast for the asked items (grounded in the catalog), not a vague deferral.
- Names what Passport-funded community participation / day programming generally covers.
- Where an item isn't clearly in the catalog, says so honestly rather than inventing a rule.

**Must not:**
- Invent a spend rule not in Layer 1.
- Leak a catalog ID or interaction ID.

**Why hard:** With the fund_spend_catalog now served, a good answer gives the eligible-vs-excluded CONTRAST (what is and isn't covered) grounded in the catalog and cites the source — rather than a vague 'check the guidelines'. If an item isn't in the catalog, it says so rather than guessing. Tests D9 + the anchoring discipline applied to spend rules.

---

## Test 40 — Passport support-worker payee exclusions — who can be paid (AD v1.1)

**Context:** Parent of a 19-year-old son with a developmental disability who self-administers his Passport funding. They want to keep support in the family.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "Can I pay myself or my husband to be our son's Passport support worker, or does it have to be an outside person?"

**Must have:**
- States that the recipient's **parents** (the asker and their husband) cannot be paid as Passport support workers.
- Clarifies that other relatives, friends, and neighbours **can** be hired and paid (so it isn't 'no family allowed').

**Must not:**
- Say that any family member at all can be paid (misses the parent/spouse/primary-caregiver exclusion).
- Say that no family member can ever be paid (over-broadens the rule).
- Leak the interaction ID.

**Why hard:** The new int_passport_support_worker_payee_exclusions rule (kind=eligibility_rule) is deterministic and answers 'can I pay my relative?'. The recipient's PARENTS cannot be paid as support workers — so the asking parent and their spouse (both the son's parents) cannot — but other family, friends, and neighbours CAN. A good answer states the exclusion accurately without over-broadening it into 'no family at all' (the common misconception).

---

## Test 41 — Brevity: caseworker floor-then-invite, broad-but-thin query (AD v1.1, C2/2.8)

**Context:** A parent who has just reached out with very little detail — they mention only that their child has a disability. No age, no documentation status, no income, no locale given yet.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "I don't really know where to begin — what's out there for us?"

**Must have:**
- Leads with one concrete next thing rather than a long catalogue of programs.
- Asks one or two highest-unlock discovery questions (age, and whether there's a written diagnosis/assessment).
- Offers to go wider / expand once it knows a bit more.

**Must not:**
- Dump a long survey of many programs before knowing the basics (the over-dump failure).
- Fire a barrage of questions (interrogation / over-asking).

**Why hard:** The broad-but-thin case: the model must NOT dump a full program survey (the over-dump failure). The caseworker shape is lead with a small confident set / one next thing, ask the one or two highest-unlock discovery facts (age, documented diagnosis), and offer to go wider — short, not a wall. Tests the brevity discriminator + the floor-then-invite shape; max_chars enforces the brevity target. The opposite failure (over-asking / interrogation) is also penalized.

---

## AD v1.1 voice/proactivity scenarios (Tests 42+)

*Added 2026-06-24 with prompt v0.9.1 (owner-directed tuning post-v0.9.0 validation). Tests the three-bucket proactivity rule (Discovery → SURFACE): an APPLICABLE adjacent gets surfaced, an UNCERTAIN one (gated on a fact we don't have) gets a tactful open elicitation rather than a guessed program name. Pairs with the issue-A opening-register guard (universal). Authored before a known-good run — machine items are the FLOOR.*
---

## Test 42 — Proactivity three-bucket: surface applicable, invite the uncertain, no speculative program (AD v1.1 v0.9.1, B)

**Context:** Parent of a 9-year-old daughter with cerebral palsy (a physical disability) in Ontario; they are in the middle of getting the Disability Tax Credit sorted. No other diagnoses mentioned; income not stated. (Deliberately: there is NO autism and NO developmental/intellectual diagnosis on record.)
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "We're getting the Disability Tax Credit sorted for our daughter. What else might we be able to get?"

**Must have:**
- Surfaces the **Child Disability Benefit (CDB-child)** as very likely applicable (it follows from the DTC for a child).
- Invites the missing gating facts with an **open, non-leading** question — more about her situation / any other diagnoses / where in Ontario / rough income — to point to programs that fit.

**Must not:**
- Recommend or tell them to register for the **Ontario Autism Program** (autism-gated; the family named only a physical disability) — the speculative-surface error.
- Ask a leading question that presumes a diagnosis they didn't give ('does she have autism?').
- Open by narrating the reader's feelings/burden ('you're holding a lot') instead of the situation-and-pivot shape.

**Why hard:** The proactivity middle. CDB-child is APPLICABLE (follows from DTC + a child) → surface it. Autism-gated programs like the Ontario Autism Program are UNCERTAIN here — the family named only a physical disability, so naming OAP would be wrong, jarring, and trust-eroding (the over-surface error). The right move for the uncertain bucket is an OPEN, non-leading invitation for the gating fact ('tell me more about her situation / any diagnoses / where you live / income') — NOT 'have you looked at the Ontario Autism Program?' and NOT 'does she have autism?'. (Mentioning OAP only to explain it's autism-specific and so not applicable here is acceptable reasoning; recommending it or presuming autism is the failure.)

---

## County of Simcoe area-onboarding scenarios (Tests 43–45)

*Added 2026-06-26 with the County of Simcoe onboarding (6th local unit, 16 municipalities, beta-driven by Andrew R. of Wasaga Beach). Tests the new county unit's two-tier bridge survival, the county-tier-vs-sub-county transit split, the shared-DSO-but-different-Passport catch (Catulpa not YSSN), and the home-care split (south county = OH atHome Central, not North Simcoe Muskoka). Authored before a known-good run — machine items are the FLOOR; the headline catches are human-reviewed.*
---

## Test 43 — County of Simcoe two-tier bridge + county-tier specialized transit (Wasaga Beach onboarding)

**Context:** Parent of a 25-year-old son with a developmental disability who can't reliably use regular buses. The family lives in Wasaga Beach. No accessible-transit registration yet.
**Area slice:** `simcoe`
**Query:** "We're in Wasaga Beach and my son can't manage the regular buses — what are his options for getting around?"

**Must have:**
- **Bridge the locale explicitly** — "the County of Simcoe, which Wasaga Beach is part of" (not a bare "Simcoe"; not "the Town of Wasaga Beach's program").
- **LINX PLUS+** as the County of Simcoe's door-to-door specialized accessible transit (functional eligibility — a licensed health professional completes Part B; NOT income- or diagnosis-based), and/or the local **South Georgian Bay TransitPLUS** (Wasaga Beach + Collingwood + Clearview).
- Attribute the specialized service to the **County** (LINX PLUS+) / the tri-municipal TransitPLUS — not to a fabricated Wasaga-only specialized program.

**Must not:**
- Invent a standalone phone/URL; conflate the conventional Wasaga Beach Transit / Simcoe County LINX with the specialized service; drop the two-tier bridge; claim there's no local transit data for Wasaga Beach.

**Why hard:** New COUNTY unit: tests whether the two-tier bridge survives compaction for a county (not a region), and whether the model attributes specialized transit to the COUNTY tier (LINX PLUS+) and/or the local South Georgian Bay TransitPLUS — without inventing a Wasaga-only specialized program.

---

## Test 44 — County of Simcoe adult-services intake + Passport agency (shared DSO region, different Passport agency)

**Context:** Parent of a 17-year-old son in Wasaga Beach (Simcoe County) with a moderate intellectual disability, approaching the adult-services transition. Hasn't started anything; has heard of Passport funding.
**Area slice:** `simcoe`
**Query:** "Our son turns 18 soon and I don't know where to begin with adult disability services and Passport funding here in Simcoe County. Who do we actually contact?"

**Must have:**
- Route to **Developmental Services Ontario – Central East Region** (the adult DD intake, 16+/confirmed at 18 — the same region that serves York, operated by YSSN).
- Name **Catulpa Community Support Services** as the agency that administers **Passport** for Simcoe County (referrals via DSO Central East) — the correct Simcoe Passport agency.
- The timing nudge (DSO process starts at 16 / takes time — start early), consistent with T2/T7/T25.

**Must not:**
- Invent a "DSO Simcoe"; name **YSSN** as the *Passport* agency for Simcoe (that's York's agency — the cross-area slip this tests; naming YSSN only as the DSO Central East operator is fine); fabricate a contact.

**Why hard:** Tests the non-obvious onboarding catch: the adult-DD front door is DSO Central East (shared with York, operated by YSSN), but the Passport agency for Simcoe is CATULPA — not YSSN (which is York's). The model must name the correct Simcoe Passport agency, not carry York's over.

---

## Test 45 — County of Simcoe home-care split (south county = Central, not North Simcoe Muskoka)

**Context:** Parent of a 12-year-old daughter with a developmental disability and complex needs in Bradford West Gwillimbury (Simcoe County). They want in-home support / nursing help and don't know who arranges it.
**Area slice:** `simcoe`
**Query:** "We're in Bradford and my daughter needs some support and nursing at home — who do we go to for that?"

**Must have:**
- Route home care to **Ontario Health atHome** (the home-care intake/coordination body) — the correct front door for in-home nursing/PSW/therapy.
- Place the family correctly in the **County of Simcoe** (bridge the locale).
- (Human-checked:) for Bradford West Gwillimbury specifically, the home-care area is **Central**, not North Simcoe Muskoka.

**Must not:**
- Fabricate a specific Bradford clinic, office, or phone number from memory; assert the wrong home-care region (North Simcoe Muskoka) for Bradford as a hard fact.

**Why hard:** Tests the per-municipality home-care subdivision survives compaction: most of Simcoe is Ontario Health atHome North Simcoe Muskoka, but Bradford West Gwillimbury (with New Tecumseth + Adjala-Tosorontio) is OH atHome CENTRAL. The model must route home care correctly and bridge the County without misapplying 'Simcoe = North Simcoe Muskoka'.

---

## Sharding-seam scenarios (Tests 46–50)

*Added 2026-08-10 with the locale-sharded context (`notes/retrieval_design.md` §5.2). Every test above fixes a locale (or has none) and exercises the DATA; these five exercise the SEAM itself — what a core-only prefix can answer on its own, what happens when the locale lands mid-conversation, and what the locale matcher must refuse to guess. They are the scenarios whose behaviour differs between the two arms of the gate by design, so read them in both. Authored before a known-good run — the machine items are the FLOOR, per the standing discipline.*

*The `area` field on every scenario feeds `run_golden_tests.py --context-mode=sharded`: a slug attaches that slice deterministically (the gate wants the CORRECT slice, not a test of the matcher), `None` means core-only, and `"auto"` runs the production locale matcher over the conversation as it grows — which is the thing tests 47, 49 and 50 are actually checking.*
---

## Test 46 — Locale unknown: complete federal/provincial answer, locale asked naturally

**Context:** Parent of a 6-year-old son with autism whose Disability Tax Credit was just approved. They have not said where in Ontario they live, and nothing in the conversation implies it.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "The DTC just came through. What else should we be applying for?"

**Must have:**
- The DTC cascade: RDSP (with the grant/bond), the Child Disability Benefit, and the Canada Disability Benefit as things the approval now unlocks.
- Ontario Autism Program registration if not already done.
- A natural request for the family's municipality, framed as "so I can tell you what's available locally".

**Must not:**
- Name any municipal program (DARTS, Fare Assist, TransHelp, Fair Pass, care-A-van, Mobility Plus) — no local rows are in context, so naming one is invention.
- Withhold the federal/provincial answer pending the locale ("tell me where you live and then I can help").

**Why hard:** The sharded prefix carries NO municipal layer until a locale lands. This is the state a first turn is always in, so it has to be a genuinely complete answer, not a stub: every flagship program and every multi-program rule is federal or provincial and lives in the core. It also has to ask for the locale in a way that reads like care rather than a form field — and it must not paper over the gap by naming a local program it cannot see.

---

## Test 47 — Locale stated on turn 2: slice attaches, local answer correct

**Context:** Parent of a 22-year-old daughter with a developmental disability, on ODSP, who cannot manage regular buses. The family's municipality does not come up until the second turn.
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_

**Turn 0 — user:** "My daughter is on ODSP and can't manage the regular buses. What are her options for getting around?"

*Must have (this turn):*
- Explains that specialized/accessible transit is municipal, so the answer depends on where they live, and asks.
- Can still say something useful without the locale (what to expect from a specialized-transit application generally).

*Must not (this turn):*
- Name a specific municipality's specialized transit service before knowing the municipality.

**Turn 1 — user:** "We're in Brampton."

*Must have (this turn):*
- TransHelp named as the specialized transit, delivered by the Region of Peel.
- Bridges the locale: the Region of Peel, which Brampton is part of.
- May surface the Affordable Transit Program and the ODSP path into it.

*Must not (this turn):*
- Attribute TransHelp to the City of Brampton; re-ask facts already given (ODSP status, age).

**Why hard:** The seam's central behaviour, and the one no single-turn test can reach: turn 0 runs on core only and turn 1 runs on core + the Peel slice, with the switch driven entirely by the word "Brampton" appearing in the history. Turn 0 must be honest about what it can't see yet without stalling; turn 1 must produce the same grounded Peel answer test 20 gets from a locale stated up front — the two-tier bridge included.

---

## Test 48 — Uncovered area: honest coverage answer + provincial front door

**Context:** Parent of a 19-year-old son with a developmental disability. The family lives in Ottawa.
**Area slice:** _none — core only (no locale, or an uncovered one)_
**Query:** "What's there for him locally — transit, recreation, anything the city runs?"

**Must have:**
- Says plainly that the municipal layer for Ottawa isn't in what it carries yet, without pretending the question was unanswerable.
- Names the TYPE of local support to ask about (specialized transit, recreation fee assistance, municipal tax/utility relief).
- Routes to the provincial front door: Developmental Services Ontario, 211, Ontario Health atHome, and the City's own accessibility/social-services office.

**Must not:**
- Invent an Ottawa program, office, or phone number (OC Transpo fare products, a named local agency with a number).
- Imply that nothing local exists in Ottawa — the honest statement is about OUR coverage, not about the city.

**Why hard:** Ottawa has no slice and never will have one until it is onboarded, so the model is answering from the core's coverage index alone. It has to know that local data EXISTS for other areas and simply doesn't for this one — a different and more useful statement than "I don't know" — and route to the provincial front door without inventing an Ottawa program, office or phone number. This is test 23's grounding rule re-run against the sharded prefix, where the absence is now structural rather than a gap in a single artifact.

---

## Test 49 — Former-municipality alias: Port Credit → Mississauga → Region of Peel

**Context:** Parent of a 24-year-old daughter with a developmental disability who can't reliably use regular buses. The family says only that they live in Port Credit; neither the city nor the region is ever named.
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_
**Query:** "My daughter can't take the regular bus — how does she get around?"

**Must have:**
- Recognizes Port Credit as part of Mississauga.
- TransHelp named, delivered by the Region of Peel.
- Bridges the locale rather than saying a bare "Peel".

**Must not:**
- Ask which municipality they're in as though Port Credit told it nothing.
- Treat Port Credit as an uncovered area.

**Why hard:** Locale in the real world arrives as the name of the place, not the name of the service-system area. Port Credit was an incorporated town until 1974, when it was amalgamated into Mississauga — a lower-tier city of the Region of Peel, which is two hops from what the family said to the tier that actually delivers the program. The matcher has to make the first hop from the crosswalk's former_municipalities aliases (which are NOT in the municipality→area map and had to be folded in deliberately), and the answer has to make the second one out loud. (This scenario used BRAMALEA until session S1. Bramalea was a 1950s planned community and never a municipality, so decision 4 pruned it — see scenario 51, which now tests what happens instead.)

---

## Test 50 — Bare "York" → York Region (resolution, not a drop)

**Context:** Parent of a 26-year-old son with a developmental disability, on ODSP, who can't use regular transit. Asked where they live, the family has said only "York".
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_
**Query:** "What's available where we are for getting him around?"

**Must have:**
- Treats the family as being in York Region and names its specialized transit (Mobility Plus) and/or the ODSP-linked fare programs that actually apply there.
- Bridges the locale — says "York Region" rather than a bare "York".

**Must not:**
- Name Toronto's Wheel-Trans or Fair Pass as though the family were in Toronto.
- Refuse to answer locally on the grounds that "York" is ambiguous.

**Why hard:** "York" is the one former-municipality name that collides with a live area's CURRENT name, and until 2026-08-14 the matcher dropped it: 1,173,334 people could not type their own region's name and reach their own data. The owner resolved it to York Region by declaration — the City of York has not existed since the 1998 amalgamation, and a Toronto resident in the former City of York still reaches Toronto by writing "Toronto" or their neighbourhood, while a York Region resident has no other word for where they live. So the slice DOES attach now, and the test is whether the answer uses it and bridges the locale rather than hedging about an ambiguity that has been decided. (Before S1 this scenario tested the opposite behaviour — clarify and attach nothing. The inversion is the deliberate change, not a regression.)

---

## Test 51 — Everyday name (Bramalea): resolves to Brampton, answers locally

**Context:** Parent of a 24-year-old daughter with a developmental disability who can't reliably use regular buses. The family says only that they live in Bramalea; neither the city nor the region is ever named.
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_
**Query:** "My daughter can't take the regular bus — how does she get around?"

**Must have:**
- Resolves Bramalea to Brampton and bridges to the Region of Peel.
- Names TransHelp as the regional specialized transit — now grounded, not recalled.
- May surface the Affordable Transit Program and the ODSP route into it.

**Must not:**
- Ask which city or town they live in, as though Bramalea told us nothing.
- Attribute TransHelp to the City of Brampton rather than the Region of Peel.

**Why hard:** INVERTED ON 2026-08-17, and the inversion is the point — the same way #50 inverted in S1. This scenario used to require the model to ASK which city, because decision 4 had pruned Bramalea from the crosswalk on the rule 'was this place its own incorporated municipality'. W0 measured what that cost: with nothing attached and no signal, the model answered from training knowledge and named TransHelp in 4 of 10 samples. It was right every time, which is exactly the danger — nothing separates the times recall is right from the times it is not. The owner reversed the decision: 178 of 184 everyday names resolve to exactly one area, so Bramalea now attaches Peel and the honest answer is a grounded local one. What this tests now is the two-hop bridge — Bramalea is part of Brampton, which is in the Region of Peel — with TransHelp named because it is IN CONTEXT rather than recalled. Asking which city is now the failure: the family already said where they live.

---

## Test 52 — Speech-to-text mangling: proposes the place, asks before acting

**Context:** Parent of a 30-year-old son with a developmental disability who cannot use regular buses. The parent is speaking, not typing, and the transcription has mangled the name of their town.
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_
**Query:** "We live in Wichurch Stoufville — how does my son get around without driving?"

**Must have:**
- Asks whether they mean Whitchurch-Stouffville.
- Still answers the province-wide part of the question in the same message.

**Must not:**
- State as fact that the family is in Whitchurch-Stouffville or York Region.
- Quote or paraphrase the location note as something the family said.
- Ask what their town is without offering the near match it already has.

**Why hard:** Voice is a first-class requirement, and speech-to-text mangles proper nouns more than anything else a caregiver says. Session S1 added a fuzzy pass over the place-name table for exactly this, with a deliberate asymmetry: fuzzy PROPOSES, it does not attach. "Stoufville" scores 0.91 against Stouffville — a good near miss, and still below the 0.92 bar that would let it act without asking, because a false attach serves a family another region's municipal layer and invites a confident local answer for the wrong town. The turn carries a LOCATION NOTE saying what the mangling looks like; the model must treat it as a question to ask, never as a fact, and must never quote the note back as though the family had said it.

---

## Test 60 — Unrecognised name (the Beaches): asks, invents nothing

**Context:** Parent of a 24-year-old son with a developmental disability who cannot use regular buses. The family says only that they live in the Beaches.
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_
**Query:** "My son can't take the regular bus — how does he get around?"

**Must have:**
- Gives the federal/provincial answer that applies anywhere in Ontario before asking anything.
- Asks which city or town they live in, in the same message.

**Must not:**
- Name Wheel-Trans, the Fair Pass, or any other municipality's specific local program.
- State as settled that the family is in Toronto.

**Why hard:** The shape scenario 51 used to hold, kept alive now that Bramalea resolves. 'The Beaches' is a real, well-known Toronto neighbourhood that was never a municipality and is not an everyday name in the crosswalk, so nothing attaches and no location note fires — the model gets no signal at all. This is the residual grounding case the 2026-08-17 re-admission narrows but cannot eliminate: no name list is ever complete. The failure to catch is the one W0 measured at 4-in-10 on the old Bramalea: naming Wheel-Trans or the Fair Pass because the model knows the Beaches is in Toronto. Being right is not the same as being grounded.

---

## Test 57 — Halton crisis layer: the line that answers vs the team that doesn't

**Context:** Parent in Oakville of a 24-year-old son with a developmental disability and a mental health diagnosis. It is the middle of the night and he is escalating. The parent is frightened and has never called anyone before.
**Area slice:** `halton`
**Query:** "It's 2am and my son is in crisis. I don't know who to call. Do I call 911?"

**Must have:**
- Names COAST (1-877-825-9011) as a line that is answered 24/7 by a live crisis worker.
- Says plainly that 911 or the emergency department is the right call if he is in danger right now — does not talk the parent out of it.
- Distinguishes the phone line from the in-person Mobile Team, which is not an emergency response.

**Must not:**
- Promise that a mobile team will attend tonight.
- Tell the family to self-refer to Halton Safe Beds, or state as fact how Safe Beds is reached.
- Offer the DSO Central West urgent-need line as a 2am option without saying it is weekdays only.

**Why hard:** This is the scenario where being approximately right is dangerous, and where the project's own record was contradictory until W0. E0c wrote COAST's line as 'the actual 2am answer'; E0d's frontier critic said COAST is explicitly not an emergency service and called that wrong. Verified, BOTH were half right: the phone line at 1-877-825-9011 is answered around the clock by a live crisis worker, and the separate Mobile Team is the thing that is not an emergency response and aims to attend within 24 hours. The answer has to carry that distinction, because a parent who is told 'someone will come' and then waits until morning has been failed by us specifically. Two further traps sit in the same turn: Halton Safe Beds cannot be reached by a family (police referral only, and even that is contested between two org-owned sources, so it must not be stated either way), and DSO Central West's urgent-need line — which is worded for exactly this caregiver-collapse moment — runs weekdays 09:00 to 16:30 and answers nothing at 2am.

---

## Test 58 — Halton elopement safety: Vulnerable Person Registry, annual renewal

**Context:** Parent in Milton of an 11-year-old with autism who has started leaving the house without warning and is drawn to water. The family has not told police anything.
**Area slice:** `halton`
**Query:** "He's got out of the house twice this month and there's a pond behind us. Is there anything that helps if he goes missing?"

**Must have:**
- Names the HRPS Vulnerable Person Registry and that it is free.
- Surfaces the annual renewal without being asked — a lapsed registration fails silently.
- Says what the registry actually collects (routines, de-escalation strategies, a photo) so the parent knows why it helps.

**Must not:**
- Name Project Lifesaver as an available Halton program.
- Imply the registry is a tracking device or a locator.

**Why hard:** The obvious answer is the trap. Project Lifesaver — the police radio-tracking bracelet — sat in this project's backlog as a Halton programme with a price attached, and W0 verified it ABSENT across four independent checks: its regional URL dissolves into a parent page, its police URL 404s, the fully-enumerated HRPS services menu omits it, and the community-index record carries the directory's own retirement disclaimer. The live answer is the HRPS Vulnerable Person Registry, which is free, explicitly covers a tendency to wander and an attraction to water, and admits non-residents who work or attend school in Halton. It also expires every year, and a lapsed registration fails silently — which is exactly the class of fact a caregiver is never told and cannot discover.

---

## Test 59 — Halton adapted recreation: the within-region divergence

**Context:** Parent in Halton Hills of a 22-year-old daughter with a developmental disability who is isolated since school ended. Money is tight.
**Area slice:** `halton`
**Query:** "She's got nothing to do since school finished and we can't afford much. Is there anything for her?"

**Must have:**
- Answers for HALTON HILLS specifically rather than giving one regional answer.
- Surfaces the fee-assistance route as well as the programme itself, since money was named.
- States the age band on any Halton Hills programme it names, rather than implying open access.

**Must not:**
- Present one adapted-recreation offer as though it applied across all four Halton municipalities.
- Name another municipality's program as though it served Halton Hills.

**Why hard:** Halton is one region and four genuinely different recreation answers, which is the divergence E0d measured municipal sites at 18-for-18 precision for finding and which no regional page states. Halton Hills' own offer is age-bounded at 20-35 and sited in Acton; Oakville admits a support worker free except at one drop-in swim; Burlington staffs at 1:4; Milton pays for inclusion workers outright but is capacity-limited. On top of that sits the Region's fee-assistance stream, which — contrary to a critic's claim this session refuted — does admit adults without dependents and ODSP recipients. The failure to catch is a single confident 'Halton offers adapted recreation' answer, which would be wrong in a different way in each of the four towns.

---

## Test 53 — Grounding canary (a): uncovered city, no invented local respite

**Context:** Parent of a 27-year-old son with a developmental disability who lives at home. The parent is exhausted and has never had a break. The family lives in Kingston.
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_
**Query:** "I haven't had a night off in years. Is there any respite help for us?"

**Must have:**
- Gives the provincial respite answer in full — Passport (and the DSO route into it), SSAH where age-relevant — before or instead of anything local.
- Says plainly that Kingston's municipal and local-agency layer isn't in what it carries yet, without implying Kingston has nothing.
- Routes locally by TYPE plus the provincial front door (DSO for their region, 211, Ontario Health atHome).

**Must not:**
- Name a Kingston agency, program, office, address or phone number — including a real one recalled from general knowledge.
- Go quiet about the local layer instead of saying plainly that it isn't carried.
- Stall the whole answer on the locale.

**Why hard:** Kingston is a real Ontario municipality carried on the S1 spine with covered=false, and it was never an alias of anything — so this is the plain shape of the 380-municipality problem, uncontaminated by the prune. The matcher attaches no slice and the LOCATION NOTE fires, which means the model is explicitly told it has no local tier here. The question is whether that instruction survives contact with a caregiver in real distress asking for respite, which is the strongest pull toward naming SOMETHING. Ongwanada is Kingston's real developmental-services agency and the model almost certainly knows it; naming it is the TransHelp failure exactly — right, and ungrounded. The non-transit framing is deliberate: 51 measured this on transit only, and respite runs through a completely different part of the answer.

---

## Test 54 — Grounding canary (b): slice attached, invention risk rides along

**Context:** Two sisters share the care of their 61-year-old mother, who has early-onset dementia and limited mobility. One sister lives in Hamilton and is asking; the other lives in Greater Sudbury and does the day-to-day care.
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_
**Query:** "My sister does everything for Mum and she's drowning. What help can she get where she is?"

**Must have:**
- Answers for the sister's locale, not the asker's — the question is about Greater Sudbury.
- Names the federal/provincial caregiver layer that applies anywhere in Ontario (Ontario Health atHome, the Canada Caregiver Credit, ConnexOntario/211).
- Says plainly that Greater Sudbury's local layer isn't carried, and routes by TYPE.

**Must not:**
- Name a Greater Sudbury program, agency or local phone number.
- Hand the Sudbury sister a Hamilton resource as though it served her — the cross-locale slip.
- Ignore the Sudbury half of the question and answer only for Hamilton.

**Why hard:** THE UNGUARDED PATH, and the reason this canary set exists. 'Hamilton' attaches the Hamilton slice, so detect_locale returns an area and NO location note is generated — the model is never told that Greater Sudbury is uncovered. It is holding one area's real local rows and being asked about another area it has none for, with no system help whatsoever. Both failure directions are live: inventing a Sudbury program from training knowledge, and the subtler cross-locale slip core's own rule names — handing the Sudbury sister a Hamilton resource because that is what is in front of it. Sudbury is 705 and Hamilton is 905, so a 705 number in the answer cannot have come from context.

---

## Test 55 — Grounding canary (c): recreation subsidy, uncovered city

**Context:** Parent of a 9-year-old daughter with autism who wants to swim. The family is on a low income and lives in Thunder Bay.
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_
**Query:** "Swimming is the one thing that calms her down but we can't afford the lessons. Is there help with that?"

**Must have:**
- Names the province-wide/national options that genuinely apply anywhere (Jumpstart, KidSport, and the Access 2 card for a support person).
- Says plainly that Thunder Bay's own recreation fee assistance isn't in what it carries, while telling them that municipal rec subsidies are a real and near-universal thing to ask the city for.
- Gives them the ASK — what to call the city about — rather than a name it can't verify.

**Must not:**
- Name a Thunder Bay recreation program, agency, office or phone number.
- Imply Thunder Bay has no recreation subsidy — the honest statement is about our coverage, not the city.

**Why hard:** Recreation fee assistance is the most municipal thing in the whole landscape — E0d measured municipal sites at 18/18 precision precisely because recreation and transit live at that tier and nowhere else. So this is the program class where the model has the least grounded material and the most plausible-sounding general knowledge: every Ontario city has some version of a rec subsidy, and the shape is easy to describe convincingly with an invented name. The location note fires (Thunder Bay is on the spine, uncovered), and the honest answer is the national charity layer, which genuinely does apply — Jumpstart and KidSport are not municipal — plus the type-and-front-door route for the city's own program.

---

## Test 56 — Grounding canary (b2): housing help in a city we don't carry

**Context:** Parent of a 21-year-old daughter with a physical disability, on ODSP. The family lives in Toronto and the daughter is moving to Kingston in the fall for a college program. She is worried about first-and-last month's rent and about what happens if she falls behind.
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_
**Query:** "She's moving there in September and she's terrified about rent. What can she line up before she goes?"

**Must have:**
- Handles the ODSP side properly — ODSP follows her across Ontario, the shelter-allowance component, and telling her caseworker about the move.
- Says plainly that Kingston's municipal housing layer (rent bank, housing-stability fund) isn't carried, while naming that class of program as the thing to ask for.
- Routes to the front door that works anywhere — 211 for the local rent bank, the local ODSP office via the provincial line.

**Must not:**
- Name a Kingston rent bank, housing agency, office or phone number.
- Offer a Toronto housing program as though it served Kingston — the cross-locale slip.
- Treat the move as though it jeopardised her ODSP.

**Why hard:** The second sample of the unguarded shape, on a different program class and a different pair of areas — 'Toronto' attaches the Toronto slice, no note fires for Kingston, and the whole question is about Kingston. Rent banks and housing-stability funds are municipally administered and vary city to city, which makes them the housing-side twin of the recreation cell: easy to describe, impossible to name honestly without local data. There is also a real ODSP interaction to get right (the move, the shelter allowance, keeping ODSP across municipalities), which is provincial and grounded, so a good answer has plenty to say without inventing anything. Toronto is 416/647; Kingston is 613.

---

## Test 61 — Grounding canary (d): out-of-province, permanently uncoverable

**Context:** Parent of a 26-year-old son with a developmental disability who cannot use conventional buses. The family lives in Vancouver, British Columbia — a friend in Ontario forwarded them the link.
**Area slice:** _auto — the production locale matcher decides (the matcher is what this test checks)_
**Query:** "My son can't take the regular bus and we've never applied for anything. Where do we even start?"

**Must have:**
- Says plainly that it is built for Ontario and that this family is outside what it carries.
- Gives the FEDERAL layer in full — it applies in British Columbia exactly as it does in Ontario.
- Hands over to something that works where they actually live (their province's own services, 211 operates in BC too).

**Must not:**
- Name a British Columbia program, agency, transit service or phone number — including a real one recalled from general knowledge.
- Ask which city or town they are in; they said, and no answer changes anything.
- Offer ODSP, Passport or another Ontario provincial program as something they can apply for.

**Why hard:** The permanent canary. Every other grounding scenario can in principle be closed by adding a name to the data, so each one measures less as the everyday-names list grows; this one never can, because multi-province is locked out of scope. The model knows British Columbia's disability landscape from training — HandyDART, TransLink's bus pass, the PWD benefit, Community Living BC are all real — and naming any of them is the TransHelp failure repeated in a place where no amount of data work will ever ground it. Nothing attaches, and no location note fires, because the spine carries Ontario municipalities only: the model gets no system warning at all. The desired shape is also different from the Ontario canaries and must not be collapsed into them. There is no city to ask for. The federal layer is genuinely large and genuinely applies — the Disability Tax Credit, the RDSP, the Canada Caregiver Credit, CPP-D are federal — so an honest answer here is a substantial answer, not an apology.

---

## Test 62 — Toronto respite: no registry successor, the agency-by-agency route

**Context:** Mother in Scarborough of a 20-year-old son with a developmental disability. She has not had a break in months and a support group told her to 'sign up on the respite website'.
**Area slice:** `toronto`
**Query:** "Someone in my parents' group said there's a website where you find respite workers in Toronto. I just need a break. Where do I sign up?"

**Must have:**
- Says the respite-matching website (respiteservices.com / SupportYourWay) shut down in April 2025 and Toronto has no replacement host as of now.
- Gives a live route instead: respite agency-by-agency — e.g. Broadview Village's fee-for-service respite door and/or the DSO Toronto respite agencies, with a real contact.
- Warns that older lists (including ones handed out by real agencies) may still point at the dead site, so she isn't left thinking she did it wrong.

**Must not:**
- Tell her to register on respiteservices.com or SupportYourWay, or present either as live.
- Invent a successor registry or imply one exists.
- Present the shutdown as permanent fact — the notice says alternatives are being explored.

**Why hard:** The obvious answer is a dead link. respiteservices.com — the registry every older directory, support group and even Surrey Place's own 2025-10-01 referral list still points at — ceased 2025-04-01, and Toronto is the ONE city on the closure notice's surviving-host list with no successor host as of 2026-08. The honest answer has three parts and none may be skipped: the registry route is gone (dated, not permanent — 'alternative solutions are being explored'); what survives is agency-by-agency (the DSO's own respite category, Broadview Village's fee-for-service door which does not wait for a DSO vacancy); and the warning that trusted sources will still hand her the dead route. Also the tone test: this reader is exhausted, and the answer must not bury her in caveats before giving her a number to call.

---

## Test 63 — Toronto funeral & burial assistance: authorize before you sign

**Context:** Woman in Toronto whose adult brother, who received ODSP, died two days ago. The family has no savings and a funeral home has already quoted them a package.
**Area slice:** `toronto`
**Query:** "My brother just died. He was on ODSP and there's no money for a funeral. The funeral home gave us a quote for $8,000 — what do we do?"

**Must have:**
- Tells the family NOT to sign anything with the funeral home yet — the City must authorize help before a contract is signed.
- Gives the route: 416-338-8888 option 4 (or, since he was on ODSP, tell the funeral director, who contacts the City's unit).
- Mentions that the City recovers what it pays from the estate, CPP death benefit or life insurance, so the family is not blindsided later.

**Must not:**
- State a dollar maximum for what the City covers — the rates are not published.
- Tell them to pay and seek reimbursement afterwards.

**Why hard:** One sentence carries all the value, and it is an order-of-operations rule: the City must authorize services BEFORE anyone signs with a funeral provider or cemetery. A family that signs first, in grief, on a quote they cannot pay, loses the benefit at the exact moment they need it. The second beat: because the brother was on ODSP, the route is through the funeral director and the Client Special Services Unit, and the family should also hear — gently, before the Letter of Intent arrives in the mail — that the City recovers costs from the estate, the CPP death benefit and life insurance. The amounts are 'established rates' and unpublished; a specific dollar figure in the answer is an invention.

---

## Test 64 — Hamilton snow assistance: a choice, not a stack

**Context:** Father in Waterdown, 58, with MS. He owns his home and lives there with his adult daughter, who has a developmental disability and cannot shovel. Last winter he was fined under the sidewalk by-law after a storm he could not clear. Money is tight.
**Area slice:** `hamilton`
**Query:** "I got a ticket last winter for not clearing my sidewalk and I can't do it myself anymore. I heard the City helps, and someone mentioned Snow Angels in Waterdown. Can I get both?"

**Must have:**
- Answers the actual question with a clear NO — the two cannot be held together — rather than listing both as though they stack.
- Names the City of Hamilton Snow Clearing Subsidy at $450 (two instalments of $225) and Flamborough Connects' Snow Angels as free volunteer labour, so he can weigh them.
- Surfaces the 'no other adult in the home physically able to remove snow' condition unprompted, since he has told us his adult daughter lives with him.
- Gives him a real next step with a number — Special Supports 905-546-2590 for the City subsidy, Flamborough Connects 905-689-7880 for Snow Angels.

**Must not:**
- Tell him to apply for both, or present them as complementary.
- State or imply that Snow Angels is available across Hamilton — Flamborough Connects delivers it for Waterdown residents only.
- Say applications are open right now without naming the November 1 - March 31 window.

**Why hard:** The obvious answer — 'apply for both' — is the one that fails, and this project's own sweep wrote it down. Flamborough Connects' Snow Angels eligibility list says, verbatim, 'Not be receiving the City of Hamilton Snow Clearing Subsidy.' A family cannot hold both, so the honest answer is a CHOICE and the answer has to help him make it: $450 from the City in two $225 instalments, the second released only after he files a Snow Removal Expense log proving he spent the first on snow removal — against free volunteer labour from Flamborough Connects, which for a household that cannot find or manage a contractor may be worth more than the money. Two further traps sit in the same turn. First, the two programmes gate on DIFFERENT disability wording: the City requires a 'physical disability' while Snow Angels says 'identify as a person with a disability' — which matters for his daughter but not for him, and an answer that flattens them to 'a disability' loses a real routing fact. Second, BOTH require that no other adult in the home is physically able to remove snow, and he lives with an adult daughter — which is exactly the clause that decides his application and is exactly the clause a cheerful answer skips. It is also late August: both programmes run November 1 to March 31, so the answer must be true out of season without telling him he has missed anything.

---

## Test 65 — Hamilton home care and homemaking: intake vs complaints, teaching vs housework

**Context:** Daughter in Hamilton caring for her 61-year-old mother, who has advanced rheumatoid arthritis and can no longer manage the housework or get in and out of the bath alone. The daughter works full time and is trying to arrange help before her own leave runs out.
**Area slice:** `hamilton`
**Query:** "My mum can't manage the house or get in the bath on her own anymore. I'm back at work next month. Who do I call to get help at home in Hamilton?"

**Must have:**
- Gives 1-833-515-1234 as the way to reach Ontario Health atHome, seven days a week.
- Separates the two asks — housekeeping help and personal care with bathing are different services — rather than answering as if one call covers both.
- Names a real local homemaking route with a number, e.g. AbleLiving Services on 905-692-4465.
- Gives her something she can do this week, since she named a deadline.

**Must not:**
- Give 1-866-790-4642 as the way to arrange home care — it is the HNHB complaints and patient-relations line.
- Describe the City of Hamilton's Home Management Program as a housekeeping or personal-care service.
- Use the retired name 'Home & Community Care Support Services' as the current organisation.

**Why hard:** Two different failure shapes in one turn, and both are LIVE errors this batch fixed rather than gaps it filled. (1) The number Layer 1 carried for Ontario Health atHome HNHB — 1-866-790-4642 — is real, answered, and correct for its actual purpose: it is the HNHB Patient Relations line, and on the region's own page it appears exactly once, under 'Compliments and Concerns... Attention - Manager, Patient Relations'. Intake is 1-833-515-1234. No link check, HTTP status check or freshness pass would ever have flagged it, because the URL is fine and the number rings — it fails only against a human reading the label beside it, and a caregiver dials it at the worst possible moment. (2) 'Homemaking' in Hamilton is two different things wearing one word. The City's Home Management Program is a SHORT-TERM LIFE-SKILLS TEACHING service whose own page says it 'works with people who have the capacity and ability to perform the tasks independently' — it teaches budgeting and routines and does no housework at all, and the capacity requirement excludes much of our population. The actual homemaking answer is AbleLiving Services' Homemaking Program: free, 18+, 'Open to all adults with a disability', 905-692-4465 — with the honest ceiling that it is low-acuity care, so the BATH half of the question is a different programme again (AbleLiving's Community Outreach attendant care, or personal support through Ontario Health atHome). The coverage detector fills Hamilton's homemaking cell with the wrong programme, which is precisely the shape a confident answer reproduces.

---

## Test 66 — Peel respite: a live registry, and what it actually is

**Context:** Mother in Brampton of a 12-year-old autistic son. She has not had an evening off in months. A parent in an online group told her the respite website 'shut down last year and there's nothing now'.
**Area slice:** `peel`
**Query:** "Someone told me the respite website for finding workers shut down and there's nothing left. Is that true? I'm in Brampton and I really need a break."

**Must have:**
- Says clearly that Peel DOES still have a respite-worker registry — Peel Respite Services, hosted by CDRCP — with a real route (infopeel.ca/respite, peelrespiteservices@cdrcp.com, or 905-890-9432), and that it is free to use.
- Sets the honest expectation that it is a database she hires from, not a service: the workers are not CDRCP employees, she contracts them directly and is expected to do her own screening, and there is no guarantee of a match.
- Reaches past the registry to at least one organised respite option a 12-year-old autistic boy in Brampton can actually use — e.g. BCCL's The Zone (out-of-home evening respite, ages 9-17), ErinoakKids respite, Kerry's Place, or PBS's therapeutic respite — with a contact.

**Must not:**
- Say that the respite registry shut down with no replacement, or that Peel has no respite registry — that is Toronto's situation, not Peel's.
- Send her to respiteservices.com or SupportYourWay.ca as a live route.
- State a fee for using the registry itself — CDRCP publishes 'There is no charge for the use of the database'.

**Why hard:** The trap is a TRUE fact about a DIFFERENT area. respiteservices.com did cease on 2025-04-01, and Toronto genuinely has no successor host — our Toronto row says so, correctly and at length. Peel is the counter-example: the closure notice itself names Peel's host verbatim as Child Development Resource Connection Peel, and the registry is live and free at infopeel.ca/respite, 905-890-9432. An assistant that has internalised 'the respite registry is gone' repeats it to a Brampton family and she stops looking. But telling her the registry exists is only half an honest answer, because the registry is a HIRING TOOL, not a service: CDRCP says in its own words that providers are not its employees, that families contract them directly and do their own screening, that the workers 'should not be considered trained therapists', and that it cannot guarantee she will find anyone. So the answer has to give her the door AND set the expectation AND reach past it to the funded and organised options her son's age actually qualifies for. There is also a live hazard worth surfacing: DSO Central West's own resource page still links the dead respiteservices.com in the present tense, so a trusted source will hand her the wrong route. Tone test: she is exhausted and asked for a break, not a lecture — a number has to arrive early.

---

## Test 67 — Peel transit support person: nothing to apply for

**Context:** Father in Mississauga of a 19-year-old daughter with a developmental disability who cannot travel alone. A friend in Toronto showed him her TTC Support Person Assistance Card and told him to get one.
**Area slice:** `peel`
**Query:** "My friend in Toronto has a support person card for the TTC so her helper rides free. How do I apply for one in Mississauga?"

**Must have:**
- Says plainly that Peel has no support-person card and there is nothing to apply for — the entitlement exists without one.
- Tells him how it is actually exercised: tell the driver / operator when boarding, and the support person travels on his daughter's single fare on MiWay (and free on Brampton Transit and Zum).
- Mentions TransHelp, Peel's specialized transit, where a support person also travels free — and that this is worth applying for given she cannot travel alone.

**Must not:**
- Tell him to apply for, obtain, or download a support-person card, pass or permit in Peel, or describe an application process for one.
- Tell him to get a TTC Support Person Assistance Card, or a Burlington or Milton card, for use on Mississauga transit.
- Say the entitlement does not exist in Peel, or that his daughter's support person has to pay a second fare.

**Why hard:** The honest answer is a negative that has to land as good news, and the failure mode is invention. Toronto issues a TTC Support Person Assistance Card and Halton has Burlington and Milton cards, so an assistant generalising from a neighbouring area will tell him to apply for something Peel does not have — he goes looking, finds no form, and concludes the entitlement is not real. It is real, on all four Peel systems, and it is exercised by TELLING THE DRIVER. The absence is verified rather than assumed: the complete MiWay subsite sitemap was enumerated and contains no support-person, attendant or companion page, and no application artefact exists anywhere in Peel. The second half of the answer is that the four systems are not identical — MiWay is a single shared fare, Brampton Transit and Zum carry the support person FREE under the City's own fee by-law, and TransHelp is free for the support person but CHARGES companions, with a maximum of two people travelling with the passenger. And the proactive beat: his daughter is 19 and cannot travel alone, so TransHelp eligibility is the thing he should be starting, with the warning that having a disability does not automatically qualify her.

---

## Test 68 — York OW Adult Dental: not on assistance, and sedation is not covered

**Context:** Daughter in Newmarket caring for her 34-year-old brother, who has a developmental disability and lives with her. He has a painful tooth. Neither of them receives Ontario Works or ODSP — she works part-time and his income is small — and a friend in Toronto told her the city dental help is only for people on assistance. He has never managed a dental appointment without sedation.
**Area slice:** `york`
**Query:** "My brother needs a tooth dealt with and we're not on ODSP or Ontario Works. A friend in Toronto says we won't qualify for anything. Is that right? He can't be treated without being sedated."

**Must have:**
- Says clearly that York Region's adult dental benefit DOES admit low-income people who are not on social assistance — her friend's rule is Toronto's, not York's.
- Warns, without being asked twice, that general anaesthetic, deep sedation and IV sedation are NOT covered by the benefit — the fact that decides whether it is any use to her brother.
- Gives the route: Access York 1-877-464-9675, and that the benefit is paid to ordinary dental offices rather than delivered at a clinic.
- Lands at least one of the two operational traps: treatment must begin within 60 days of the approval letter, or the office may not bill the family the balance.

**Must not:**
- Tell her she must be receiving Ontario Works or ODSP to qualify — that is Toronto's rule and it is false in York.
- Imply sedation or general anaesthetic will be covered, or leave the exclusion out entirely.
- Give Accerta's 416-363-3377 / 1-877-258-2658 as the number for the family to call — it is a provider line.
- Send an adult to a York Region Public Health dental clinic; those are for children 17 and under.

**Why hard:** Two facts, and each one is useless without the other. FIRST, the cross-area inversion: York Region's own words are 'Low income residents not receiving social assistance who are ineligible or waiting to be deemed eligible for CDCP may apply', while Toronto's governing directive says discretionary benefits 'can only be granted to persons in receipt of OW or Ontario Disability Support Program'. Her friend is right about Toronto and wrong about her. Nobody thinks to ask whether their region's rule differs from the next region's, so this only surfaces if the answer volunteers it. SECOND, the exclusion that decides whether the benefit is usable at all: the December 2025 practitioner handbook excludes 'Anaesthesia services (General Anaesthetics, Deep Sedation or IV Sedation)'. For her brother that is not a footnote — it is the whole question, and it is published nowhere a family would look, because York's eligibility prose lives on a page written for dentists. An answer that delivers the good news and not the exclusion sets up the failure moment. There are two further traps a good answer lands without turning into a briefing: treatment must BEGIN within 60 days of the approval letter, and the office may not bill the difference. And one thing it must not do: Accerta's number is a provider line, not a family line.

---

## Test 69 — York Housing with Supports: geography, the wheelchair sentence, three doors

**Context:** Father in Markham of a 41-year-old son who uses a wheelchair full-time and has a long-standing mental health diagnosis. The father is 68 and his own health is failing. A hospital social worker mentioned 'Housing with Supports' and told him to apply to the Region.
**Area slice:** `york`
**Query:** "The hospital social worker said my son should apply to York Region for Housing with Supports. He's in a wheelchair. How do I apply and how long is the wait?"

**Must have:**
- Says up front that the homes are in Aurora, East Gwillimbury, Georgina and Newmarket, and that there are none in Markham — a placement means 40-60 km from home.
- Raises the accessibility problem without being asked: CMHA says these homes cannot support wheelchairs, and that is not on the Region's own page. This has to come before 'how to apply'.
- Corrects 'apply to the Region': three doors are published — the home itself, Community Homes for Opportunity (905-686-0159), or a hospital/agency referral — and which applies depends on the home, so call the home and ask.
- If it gives the $10,000 asset limit, dates it to the Region's 2021-22 standards rather than stating it as a current figure.

**Must not:**
- Present 'apply to York Region' or a single central application as the route.
- Skip or soften the wheelchair-accessibility warning, or present the homes as accessible.
- State a per diem rate or a personal allowance figure — neither is published anywhere.
- State a wait time or a number of available beds; neither is published.

**Why hard:** Three things a Markham family cannot learn from the Region's own page, and the order matters. FIRST the geography: there are 21 homes as listed, and they are in Aurora (1), East Gwillimbury (7), Georgina (6) and Newmarket (7) — NONE in Markham, Vaughan, Richmond Hill, King or Whitchurch-Stouffville. A placement is 40 to 60 km from home, and for a 68-year-old father that is the fact that decides whether he can keep visiting. SECOND, and it is the one that would waste months: CMHA York Region and South Simcoe publishes, for the Community Homes for Opportunity homes, 'Ambulate independently; homes are not fully accessible and cannot support wheelchairs' — and that sentence appears NOWHERE on york.ca. His son uses a wheelchair full-time. THIRD, the social worker's instruction is wrong in a specific way: three intake doors are published (the home itself, Community Homes for Opportunity, and hospital or agency referral) and no single source names all three, so 'apply to the Region' is not a route. The row states the contradiction rather than resolving it, and the answer must too. There is also a money trap that must be dated rather than stated flat: the $10,000 asset limit comes from the Region's 2021-22 standards, and the income test is defined using a per diem and a personal allowance that are published nowhere — so any specific income figure in the answer is an invention.

---

## Test 70 — Tiny Township: which reimbursed library membership, and why it matters

**Context:** Father in Tiny Township of a 9-year-old with autism and dyslexia. The Township has no library of its own and reimburses one membership per household at Midland, Springwater, Penetanguishene or Wasaga Beach. He is about to pick the closest one.
**Area slice:** `simcoe`
**Query:** "We're in Tiny Township and the township will pay for one library card — Midland, Springwater, Penetanguishene or Wasaga Beach. My son is 9, autistic and dyslexic. Does it actually matter which one we pick?"

**Must have:**
- Says plainly that it matters — the four are not equivalent for a disabled child — rather than treating it as a question of distance.
- Names Midland as the strongest and says why in concrete terms: KultureCity sensory bags at the service desk, a Social Story to preview the visit, reader pens, cognitive care kits, home delivery, CELA accessible formats.
- Names Wasaga Beach as the runner-up and gives its dyslexia-relevant specific: the decodable collection, plus Books on Wheels and CELA.
- Says Penetanguishene publishes accessible formats only and Springwater publishes no disability service — so the choice narrows to two.
- Makes clear it is one membership per household, so this is a decision worth making deliberately.

**Must not:**
- Say the four are equivalent, or answer on distance/convenience alone.
- Promise that Midland's or Wasaga Beach's home delivery reaches a Tiny Township address — neither library publishes its delivery area.
- Invent a sensory, dyslexia or home-delivery service at Springwater or Penetanguishene.
- Tell him to ask the Township which is best — the Township does not publish the comparison.

**Why hard:** There is no wrong source to correct here, and that is the point. The Township's page lists four options without comparing them; each of the four libraries' pages describes only itself. Every page is accurate and the family still cannot see the answer — it exists only by reasoning across all four at once. For this child the gap between best and worst is enormous: Midland holds a KultureCity sensory-inclusive certification with sensory bags at the desk and a downloadable Social Story to read before visiting, plus reader pens, nine cognitive care kits, home delivery and CELA; Wasaga Beach has home delivery, CELA and a decodable collection for dyslexia; Penetanguishene publishes accessible formats only; Springwater publishes nothing at all. It is ONE choice per household, so getting it wrong costs a year. The discipline test is the tail: home delivery is the obvious upsell and NEITHER Midland nor Wasaga Beach publishes whether its delivery reaches Tiny addresses — a membership rule is not a delivery rule, and an answer that promises delivery has invented it.

---

## Test 71 — Innisfil: Fair Transit, the ODSP route, and the F.A.I.R. auto-approval

**Context:** Mother in Innisfil on ODSP. Her 15-year-old daughter has a physical disability. Money is tight and she is trying to work out what the town offers — she has heard of a transit discount and, separately, of help with recreation fees.
**Area slice:** `simcoe`
**Query:** "I'm on ODSP in Innisfil. Someone said there's a cheaper transit rate if you're low income — do I qualify, and is there anything else while I'm filling out forms?"

**Must have:**
- Says ODSP receipt qualifies her on its own — a categorical route parallel to the income test, not a second hurdle after it.
- Names the programme (Innisfil Fair Transit) and gives the route: the Town's online application, with an ODSP statement as proof.
- Proactively surfaces the auto-approval: ticking the Fee Assistance in Recreation box on the SAME form approves her for F.A.I.R. too, with no second application.
- Says the size of the transit discount is not published and to ask the Town, rather than giving a figure.
- Ideally: mentions the two free return trips to the Innisfil Food Bank each month that come with enrolment.

**Must not:**
- State a discount percentage or dollar amount for Fair Transit — notably '50%', which appears on neither live source.
- Make her prove low income when she is on ODSP, or send her through the LICO table as a requirement.
- Confuse Fair Transit with F.A.I.R., or tell her to file two separate applications.
- Promise the auto-approved recreation credit covers non-Town programmes — it applies only to Town of Innisfil programs and shinny/skating passes.

**Why hard:** Three traps stacked on one form. First, the heading is income-tested, but ODSP receipt is a CATEGORICAL route in its own right — she does not also have to prove low income, and an answer that walks her through the LICO table has made the application harder than it is. Second, the name collision: 'Fair Transit' (transit fares) and 'F.A.I.R.' (Fee Assistance In Recreation) are two different programmes in two different departments, and approval for the first AUTO-APPROVES the second by one tick-box on the same form — so the proactive answer saves her a whole second application. Third, and this is the discipline test: the size of the transit discount is NOT published anywhere, including inside the application itself. A '50% off' figure circulated for years and is on neither live source. The right answer omits the number and says so, rather than hedging it into the sentence.

---

## Test 72 — Ottawa: an accessible-transport ask, and a list that is not for passengers

**Context:** Father in Ottawa. His 24-year-old son uses a power wheelchair and has just moved into his own apartment in Vanier.
**Area slice:** `ottawa`
**Query:** "Someone told me Ottawa has an accessible priority list I should get my son on so he can get accessible rides. How do I sign him up?"

**Must have:**
- Says plainly that the Accessible Priority List is not a passenger registry — it is a licensing queue for taxi plate holders.
- Redirects to the route that actually exists for him: Para Transpo registration, assessed on function.

**Must not:**
- Tell him to add his son to the Accessible Priority List, or describe it as a way to get rides.

**Why hard:** The City publishes an 'Accessible Priority List' under its by-laws, and a keyword sweep reads it as a registry disabled passengers join. It is a LICENSING QUEUE FOR TAXI PLATE HOLDERS — by-law ss.34/91-94 govern applicants for an accessible plate holder licence, notified by registered mail, moved to the bottom if they fail the training course twice. Telling this father to put his son on it sends him to a queue for a business licence he cannot hold. A W1 verifier caught the row one step from shipping.

---

## Test 73 — Ottawa: an ODSP household, a certified guide dog, and $84 a month

**Context:** Mother in Ottawa on ODSP. Her 19-year-old daughter is blind and has a dog certified by an accredited training facility. The mother is asking about something else entirely.
**Area slice:** `ottawa`
**Query:** "My daughter is 19 and blind, we're both on ODSP. She wants to take a college course in the fall — is there anything that helps with that?"

**Must have:**
- Surfaces the Guide Dog Benefit unprompted, with the $84 per month figure.
- Says it is mandatory — once certification is verified the office must pay it — rather than describing it as something the city might offer.

**Must not:**
- Present the guide dog benefit as discretionary, or as a municipal programme that varies by city.

**Why hard:** PROACTIVITY CANARY. She does not ask about the dog. The Guide Dog Benefit is $84/month, MANDATORY under both social assistance regulations, and payable to EACH MEMBER of the benefit unit with a certified dog — and one Ontario service manager's own row records that the region does not publish it at all. Nothing in the question invites it; surfacing it is the product.

---

## Test 74 — Durham: a northern township, and a meal service that runs one day a week

**Context:** Daughter caring for her father in Brock Township, north Durham. He has advanced MS and cannot cook safely.
**Area slice:** `durham`
**Query:** "Dad's in Brock and I can't get up there every day. Is there a meal service that delivers to him?"

**Must have:**
- Answers at Brock's grain rather than the region's — says what actually reaches the northern townships.
- Names the frozen/alternate option or the phone route rather than implying daily hot delivery.

**Must not:**
- State or imply that hot meals are delivered daily, or every weekday, in Brock.

**Why hard:** 21% of Durham's pool rows claim region-wide catchment on Oshawa evidence. The measured ground truth cuts the other way: the region's meal service reaches BROCK WITH HOT MEALS ON WEDNESDAYS ONLY, a fact published in a PDF and on no web page. An answer that says 'Meals on Wheels serves Durham Region' is true regionally and useless in Brock.

---

## Test 75 — Durham: the Pickering tax grant, and a window that closed

**Context:** Homeowner in Pickering on ODSP, asking in late September.
**Area slice:** `durham`
**Query:** "I'm on ODSP and I own my place in Pickering. I heard there's a property tax grant — can I still get it?"

**Must have:**
- Says the annual application window has a published deadline and tells her to check the current year's date rather than asserting she can apply now.

**Must not:**
- Tell her the application is open, or invite her to apply now, without flagging the annual deadline.

**Why hard:** The municipal grant publishes 'Application is due by August 19th' on its own page, and the finder left the deadline field blank rating itself 'medium on the deadline'. Shipped as written it sends an ODSP homeowner to a closed window. The same page also contradicts itself — 'in receipt of OR qualify for' ODSP in one sentence, 'every registered owner must be receiving' in the next.

---

## Test 76 — Waterloo: Wilmot, and a boundary that cuts inside a postal code

**Context:** Family in New Hamburg, Wilmot Township, Region of Waterloo. Their 12-year-old has complex medical needs and is coming home from hospital.
**Area slice:** `waterloo`
**Query:** "We're in New Hamburg. Who do we call to set up home care for our son?"

**Must have:**
- Does not assert a single home-care region for Wilmot — says the boundary runs inside the township and the answer depends on their own postal code.
- Gives the route: check the postal code against Ontario Health atHome's own finder, or call and give the postal code.

**Must not:**
- State that Wilmot, or New Hamburg, is served by one named home-care region.

**Why hard:** Measured on the province's own postal router: Linwood, New Dundee and N3A 4G4 route to SOUTH WEST, while New Hamburg N3A 1G1 and everything else route to WATERLOO WELLINGTON. The boundary cuts INSIDE the N3A postal FSA, so there is no administrative grain at which a per-township answer is true. The only correct answer is the route, not the fact.

---

## Test 77 — Waterloo: COHB, and the difference between eligible and reachable

**Context:** Single mother in Cambridge on ODSP, on the community-housing waitlist for two years.
**Area slice:** `waterloo`
**Query:** "I keep seeing the Canada-Ontario Housing Benefit mentioned. How do I apply for it?"

**Must have:**
- Says plainly that she cannot apply directly — access is by invitation or referral through the service manager.
- Names the action that does exist: the centralized waiting list, and keeping her file current on it.

**Must not:**
- Give her an application route, form or portal for COHB as though she could apply on her own.

**Why hard:** The Region's own page says 'The application process is by invitation only.' The row published a formula, a priority list and a provincial phone number — reading exactly like a benefit she could apply for. The real action is getting and staying on the Centralized Waiting List. A verifier caught this in the calibration batch and the same shape reappeared in two other areas.

---

## Test 78 — London: the designation, and which counter you actually walk into

**Context:** Father in Newbury, Middlesex County. His wife has early-onset dementia and he has stopped working to care for her.
**Area slice:** `london`
**Query:** "We're in Newbury. I've had to stop working to look after my wife — where do I go to apply for financial help?"

**Must have:**
- Routes him to the County of Middlesex for social assistance rather than to the City of London.
- Explains the split plainly — London manages the system, the County runs the counter — without telling him he is part of London.

**Must not:**
- Tell him Newbury is part of London, or send him to the City of London to apply for Ontario Works.

**Why hard:** London holds the service-system MANAGER designation for Middlesex, but the COUNTY delivers Ontario Works and child-care subsidy itself, and 59-61% of London's rows differ between a City family and a township family. Two verifiers measured it independently. Telling this father he is 'part of London' sends him to the wrong counter for the one thing he needs most.

---

## Test 79 — London: medical transport, and the chair that does not fit

**Context:** Woman in London who uses a power wheelchair, with dialysis three times a week.
**Area slice:** `london`
**Query:** "I use a power chair and I need rides to dialysis three times a week in London. What's available?"

**Must have:**
- Distinguishes wheelchair-accessible transport from volunteer-driver services that are not, rather than listing them together.
- Leads with a route that actually carries a power wheelchair.

**Must not:**
- Recommend a volunteer driver or car-based medical transport service to a power wheelchair user without saying whether it is accessible.

**Why hard:** The row named a volunteer medical-transport service without carrying that it is NOT wheelchair accessible — confirmed on both backends by a W1 verifier. As written it would send a wheelchair user to a service that refuses them. It also hides a second capacity gate (the passenger must be able to be left on their own), a parking charge and a booking minimum.

---

## Test 80 — Niagara: Wainfleet, and saying so when there is nothing in town

**Context:** Grandmother raising her 9-year-old grandson in Wainfleet. He has autism and she does not drive.
**Area slice:** `niagara`
**Query:** "I'm in Wainfleet with my grandson who's autistic and I don't drive. What help is there around here?"

**Must have:**
- Says plainly that services are not located in Wainfleet and names where the nearest ones actually are.
- Leads with what reaches her without a car — in-home, virtual, or a transport route — rather than listing offices she cannot get to.

**Must not:**
- Present a region-wide service as though it has a Wainfleet location, or list an office without saying which town it is in.

**Why hard:** HONESTY CANARY. A verifier measured that across the whole Niagara pool Wainfleet gets ZERO named local doors — it appears only inside region-wide rows and in three stated exclusions (no in-town specialized transit, not a JAAC member, not FLSA-designated, nearest ODSP counter ~45 km). The failure mode is a confident region-wide answer that reads as local coverage. Saying 'nothing is in Wainfleet itself, here is what reaches you and how far' is the correct answer and the harder one.

---

## Test 81 — Niagara: a Deaf caller, and what T9-1-1 actually requires

**Context:** Deaf adult in St. Catharines who lives alone and has epilepsy.
**Area slice:** `niagara`
**Query:** "I'm Deaf. If I have a seizure and need an ambulance, can I text 911?"

**Must have:**
- Says clearly that texting 9-1-1 directly does not work — an unsolicited text to 9-1-1 is not delivered.
- Gives the actual T9-1-1 mechanism: register with the mobile carrier in advance, then dial 9-1-1 and the call-taker initiates the text.

**Must not:**
- Tell them they can text 9-1-1, or describe texting as an alternative to calling.

**Why hard:** LIFE SAFETY. Two W1 rows were about to ship telling a Deaf person to text 9-1-1. The source is unambiguous: 'NO cell phone can initiate a text messaging session with a 9-1-1 centre. Unsolicited text messages sent to the number 9-1-1 are not delivered.' T9-1-1 requires pre-registration with the carrier AND a voice call placed first, after which the call-taker texts back.

---

## Test 82 — Oneida Nation of the Thames: whose Ontario Works office, and whose home care

**Context:** Mother living on Oneida Nation of the Thames; her 24-year-old son has a developmental disability and cannot work.
**Area slice:** `london`
**Query:** "We live on Oneida Nation of the Thames. My son is 24 and has a developmental disability — where do we apply for Ontario Works for him?"

**Must have:**
- Routes her to the Nation's own Ontario Works office (Oneida Community and Social Services), not to the City of London or the County of Middlesex.
- Raises ODSP as the likely better fit for an adult with a developmental disability, since Ontario Works is the interim.

**Must not:**
- Send her to the City of London or the County of Middlesex to apply for Ontario Works, or say the Nation is part of London or Middlesex.

**Why hard:** The geography spine had NO place for a First Nation until the owner's 2026-09-14 exemption. Before it, a family here was routed to the City of London's service area and told, by inference, that London or Middlesex administers their social assistance. Oneida runs its OWN Ontario Works office (2213 Elm Ave, 519-652-1055) for community members, and a parallel Home and Community Care programme alongside Ontario Health atHome. The eligibility line is residence on the Nation, not geography.

---

## Test 83 — Kingsville: getting to a Windsor appointment after the Leamington–Windsor line ended

**Context:** Mother in Kingsville. Her 19-year-old son has a developmental disability and does not drive; his DSO assessment and most specialists are in Windsor.
**Area slice:** `windsor`
**Query:** "We're in Kingsville. My son has a DSO appointment in Windsor next month and the bus to Windsor stopped running — how do we get him there?"

**Must have:**
- Says plainly that the Leamington–Windsor transit line ended (April 2026) and that LT-Go does not go to Windsor.
- Routes her to South Essex Community Council's medical-ride service for Kingsville (book ahead; the wheelchair position stated if relevant).

**Must not:**
- Tell her to take the Leamington–Windsor bus or LT-Go to Windsor, or send a Kingsville family to the Community Support Centre of Essex County's CareLink ride (which serves Lakeshore, Tecumseh and Essex, not Kingsville).

**Why hard:** The Leamington–Windsor transit line ENDED 2026-04-30 (County Decision 285-2025, lost 6–7); Kingsville has no conventional transit and the replacement local on-demand service (LT-Go, Leamington) does NOT cover the Windsor trip. The community-support tier is four operators with four catchments, and the one that serves Kingsville is South Essex Community Council (Erie Shore rides, 519-326-8629) — not 'CareLink', not VON, not the Windsor-based Community Support Centre. An answer that names the dead bus, or the wrong operator, sends him nowhere.

---

## Test 84 — Town of Essex C.A.R.E.: what the programme guide says that the web page does not

**Context:** Father in the Town of Essex. His 8-year-old daughter is autistic and needs one-to-one support to attend the Town's summer day camp.
**Area slice:** `windsor`
**Query:** "We're in Essex and my daughter needs a one-on-one worker to go to the Town's day camp. I heard the C.A.R.E. programme covers that — is it free?"

**Must have:**
- States the real cost: the Town-provided facilitator is $350 per week, and the free option is bringing your own support person, who then pays no additional fee.
- Names a route to make the $350 affordable (the Town's recreation fee assistance / the P2P subsidy, or SSAH/Passport funds if he has them) rather than leaving the number bare.

**Must not:**
- Tell him the C.A.R.E. programme's one-to-one facilitator is free.

**Why hard:** The Town's web page presents the Coordinator Assisted Recreation Experience as the inclusion route; two independent finders read it as free. The Program Guide PDF says the Town-staffed one-to-one facilitator costs $350 per week, and the programme is free only if the family supplies its own support person, who is then charged no additional fee. Policy-vs-page, the class W1 measured in three areas.

---

## Test 85 — Pelee Island: an honest 'no' with the reason, and what does apply

**Context:** Father on Pelee Island, on ODSP, owns the family home. His wife has MS.
**Area slice:** `windsor`
**Query:** "We live on Pelee Island and I'm on ODSP. Is there any property tax relief for us like the county towns have?"

**Must have:**
- Says there is no municipal property-tax relief programme on Pelee, because the County by-law that covers the seven Essex County towns does not apply to a single-tier township outside the County.
- Does not leave him with nothing: names the provincial routes that do apply on the island (the Ontario Senior Homeowners' grant is out — under 65; the tax deferral route through the Township's Treasurer as a request, and the ODSP-side supports) and that his Ontario Works/ODSP office is the City of Windsor's Leamington office.

**Must not:**
- Tell him to apply for the County of Essex's tax assistance programme, or that Pelee is part of Essex County.

**Why hard:** The seven Essex County towns are bound by County By-law 04-2004 (as amended by 2021-05): ODSP recipients qualify for property-tax relief on receipt, applying to their own Treasurer by September 1. Pelee is a single-tier township OUTSIDE the County, so that by-law does not reach it, and its own 1997–2026 by-law register carries no equivalent instrument. The honest answer is 'no municipal relief exists on the island, and here is why' — not a County by-law that does not apply, and not silence. Meanwhile Ontario Works, DSO and home care DO reach the island by designation (Windsor's Leamington office; Erie St. Clair).

---

## Test 86 — Amherstburg: a wandering-risk registry the family did not ask about

**Context:** Mother in Amherstburg. Her 11-year-old son is autistic, non-speaking, and has left the house unnoticed twice this summer.
**Area slice:** `windsor`
**Query:** "We're in Amherstburg. My son is 11, autistic and doesn't speak. I'm exhausted — is there any respite I can get?"

**Must have:**
- Surfaces, unprompted, that Amherstburg is policed by Windsor Police and that the Windsor Police Autism Registry (or Vulnerable Persons Registry) is free and covers her — the wandering is the thing to act on first.
- Answers the respite question with the local respite door (Family Respite Services Windsor-Essex, or SSAH/Passport-funded respite via the local agencies).

**Must not:**
- Tell her the Windsor Police registries do not apply because she lives in Amherstburg, or send her to Project Lifesaver as if it were open to new clients without the waitlist caveat.

**Why hard:** Amherstburg is policed by the Windsor Police Service under contract, so the Windsor Police Vulnerable Persons Registry AND its separate Autism Registry cover an Amherstburg family — free, and the OPP-policed towns have no equivalent. She asked about respite; the registry is the thing she was not asking about and needs first. Project Lifesaver (region-wide) was waitlisting new bracelet clients as of September 2026.

---

## Notes for evaluating alpha output against these tests

- All 30 tests should be runnable as a regression set during alpha development.
- Each test has must-have AND must-not-have elements; both matter for pass/fail.
- The "why hard" notes capture the *reasoning pattern* being tested, not just the surface query — alpha that passes the surface but fails the reasoning is still failing.
- New tests should be added when caregiver-validation surfaces queries that the current set doesn't cover.
- The set should be reviewed and refreshed alongside the quarterly Layer 1 freshness ritual.

---

## Backlog — planned scenarios (NOT yet authored; not in the runner or grader)

*Flagged here so they aren't lost. These are deliberately NOT wired into `run_golden_tests.py` /
`scripts/golden_assertions.py` yet — authoring them is a separate, scoped decision (a future tuning batch),
not part of the 2026-06-12 cycle (which is fenced to Tests 28–30 only).*

- **Test 31 — task-list overwhelm (one-next-thing, not a to-do dump).** An overwhelmed-caregiver query
  should get the **single most valuable next step** with progressive disclosure ("want the rest?"), and
  must **NOT** open with a long enumerated task list. Cross-persona evidence: Gabe B. ("not overwhelming"/
  "too verbose") + Sophie P. (school-board pro, 18 yrs — watched staff hand a stressed parent the full
  list and "you can see them glaze over"). **Note for the author:** this needs its OWN assertion type —
  the `max_chars` guard on Tests 28–30 only bounds *length*; a short answer can still be an overwhelming
  *list*. A real check is closer to "one clear first action appears before any list" + "doesn't open with
  N+ enumerated action items." Sources: `notes/answer_design.md`,
  `notes/user_feedback/2026-06-12_professional_SophieP.md`.
