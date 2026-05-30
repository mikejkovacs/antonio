# Golden Test Scenarios

**Version:** 0.1 (alpha test set, schema v0.11)
**Purpose:** Reference scenarios with known-correct alpha behavior. Used to evaluate alpha output quality. NOT used at runtime; this is a static evaluation set.

**Bounded population:** Care Receiver ≤ 65, lives in Ontario.
**Format per scenario:** family context → user query → response must-have → response must-not → why this is a hard case.

**Tone reminder:** caregiver-warm (direct, caring, competent, not soft or performative). Never tell a user "your diagnosis is X, therefore you qualify for Y." Always go through the program's actual functional test.

---

## Test 1 — Foundational definition: "what is this program?"

**Context:** Parent of recently-diagnosed 5-year-old autistic child, just starting to look at supports.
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

**Context:** Parent of 17-year-old with Down syndrome and moderate intellectual disability.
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

**Context:** Parent of 7-year-old with autism, hasn't pursued DTC yet, HH income $85K, currently registered with OAP (Foundational only).
**Query:** "If my son gets approved for DTC, what else does that unlock for us?"

**Must have:**
- DTC unlocks federal cascade: RDSP (at $85K family income, full $3,500 grant on $1,500 contribution; bond phased out), CDB-child (at $85K AFNI, very close to $81,222 threshold — likely small benefit), CWB-disability (only if working income, unlikely for a 7-year-old), CDCP (at $85K, 40% co-pay tier between $70K-$80K — actually $85K is in $80K-$89,999 tier = 60% co-pay)
- HATC eligibility (for any future accessibility renovations)
- CCC for parent claiming (parents can claim the credit)
- Acknowledgment that "approved" doesn't mean "guaranteed" — DTC is functional
- Tax filing prerequisite for federal benefit flow

**Must not:**
- Claim specific dollar amounts without anchoring to AFNI tier
- Skip the bidirectional reality (CDB-child at this income may be tiny)
- Pretend approval is automatic

**Why hard:** Multi-hop. Alpha must compute downstream effects based on the family's specific income tier.

---

## Test 4 — Threshold edge case (Phase E concern)

**Context:** Two-parent family with 10-year-old severely disabled child. HH income just under $77,000 — they expect a raise next year.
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

**Context:** Parent of newly-diagnosed 4-year-old autistic child. Hasn't done anything yet.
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

**Context:** Single parent on ODSP, child age 12 with DTC approved. Just heard about Trillium Drug Program.
**Query:** "Should I apply for Trillium for my son?"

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

**Context:** Parent of 17-year-old turning 18 in 4 months. CR has Down syndrome (moderate). DTC active since age 6. Not yet on DSO. No POA setup.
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

**Context:** Parent of newly-diagnosed 8-year-old with autism. Worried about behavioral medication.
**Query:** "Should my son take Ritalin? He's having outbursts at school."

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

**Context:** Parent of 9-year-old whose family is on a 5-year OAP Core wait.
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

**Context:** Parent of 10-year-old with ASD (Level 1, mild) + ADHD (severe) + mild intellectual disability. HH income $95K.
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

**Context:** Family moved from Ontario to BC three months ago. CR has DTC approved.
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

**Context:** Parent of 22-year-old with severe autism (full lifelong dependency). DTC approved retroactively this year for the prior 10 tax years. No RDSP yet.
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

**Context:** Parent just had appointment with their child's pediatrician about getting a DTC form filled out. Returning to chat.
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

**Context:** Family of 35-year-old severe-CP adult on ODSP. Parents in 70s; will leave inheritance to CR via their wills. No Henson Trust set up yet. Family in Hamilton.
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

**Context:** Family with 14-year-old MFTD child. Already on Enhanced Respite + SSAH + OAP Core funding.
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

**Context:** Two parents in Ontario. 13-month-old son recently diagnosed with a rare genetic disorder. They don't know the exact name. The disorder causes developmental delays, intellectual disability of varying degrees, vision impairment, muscle weakness, and seizures. Exact severity unknown. Family is newly absorbing the diagnosis.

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

**Context:** Parent of a 6-year-old child who is medically fragile and technology-dependent. The child has a gastrostomy tube, takes multiple medications including anti-seizure medication, and requires 24/7 care. The child has co-occurring autism (so the family is already on OAP Core funding). The family recently heard about "MFTD funding" from another parent in their support group.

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

## Notes for evaluating alpha output against these tests

- All 17 tests should be runnable as a regression set during alpha development.
- Each test has must-have AND must-not-have elements; both matter for pass/fail.
- The "why hard" notes capture the *reasoning pattern* being tested, not just the surface query — alpha that passes the surface but fails the reasoning is still failing.
- New tests should be added when caregiver-validation surfaces queries that the current set doesn't cover.
- The set should be reviewed and refreshed alongside the quarterly Layer 1 freshness ritual.
