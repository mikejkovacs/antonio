# Question Map — What the System Needs to Know

**Version:** 0.1 (first draft, hypothesis-to-be-broken)
**Scope:** The questions the system asks a caregiver in order to populate Layer Two and reason usefully against Layer One. Hand-curated artifact; the model consumes it but does not generate it.
**Status:** First draft. Every question is tagged with a confidence level (`decided` / `drafted` / `wants caregiver validation`). The progressive interview pattern, priority order, and dependency logic are also hypotheses to be tested.

---

## How this map is used

The system asks questions progressively. When it considers "what should I ask next?", it queries this map against the user's current Layer Two state and finds the highest-priority unanswered question whose dependencies have been met. Questions can be deferred, declined, or skipped — handled gracefully without making the caregiver feel they should have known. The map drives the interview; it does not constrain conversation. A caregiver can volunteer information that maps onto multiple questions at once; the system captures all of it and updates its sense of "what's still needed."

**Priority levels:**

- **P1 — must-have early.** Unlocks the largest amount of downstream reasoning. Asked in the first session.
- **P2 — important but second-pass.** Unlocks the next layer of relevant programs.
- **P3 — useful as the system goes.** Fills out the picture; not blocking.
- **P4 — nice-to-have.** Richer personalisation; gathered as moments arise.

**Each question records:**
- `priority` — P1/P2/P3/P4
- `depends_on` — what must be answered first for this to be relevant
- `populates` — which Layer 2 field(s) the answer fills
- `unlocks` — which Layer 1 programs become reasonable to reason about once answered
- `confidence` — decided / drafted / wants caregiver validation
- `wording` — caregiver-warm phrasing (nurse-by-your-side tone)

**Decline handling.** Every question can be declined or deferred. Sensitive items (SIN especially) are not asked until needed for a specific application. The system always allows "I don't know" without judgement.

---

## Category 1: Care receiver basics

The foundational facts. Almost everything else depends on these.

### Q1.1. Care receiver's name
- **Priority:** P1
- **Depends on:** none
- **Populates:** `persons.legal_name`, `persons.preferred_name`
- **Unlocks:** identification across all programs
- **Confidence:** decided
- **Wording:** "Let's start with the person you're caring for. What's their name?"

### Q1.2. Care receiver's date of birth
- **Priority:** P1
- **Depends on:** none
- **Populates:** `persons.date_of_birth`
- **Unlocks:** age-gated programs (DSO age 18+, ODSP 18-64, IEP age 4-21, CDB 18-64, CDB-child 0-17, RDSP age 0-59, etc.). Age is one of the most powerful gates in the cobble.
- **Confidence:** decided
- **Wording:** "When were they born? Even an approximate date is fine if you don't remember exactly."

### Q1.3. Care receiver's pronouns / how to refer to them
- **Priority:** P3
- **Depends on:** Q1.1
- **Populates:** `persons.pronouns`
- **Unlocks:** nothing program-side; affects how the system refers to the CR conversationally
- **Confidence:** drafted
- **Wording:** "How would you like me to refer to them?"

### Q1.4. Care receiver's current living arrangement
- **Priority:** P2
- **Depends on:** none
- **Populates:** `care_receivers.residential_status`
- **Unlocks:** ODSP (couple vs. single rate, shelter calc), residential supports eligibility, SSAH (must live at home), DSO (some service streams)
- **Confidence:** drafted
- **Wording:** "Where do they live right now — with you, with another family member, in a supported residence, somewhere else?"

### Q1.5. Care receiver's SIN
- **Priority:** P3 — but deferred until needed for a specific application
- **Depends on:** decision to apply for a SIN-requiring program
- **Populates:** `persons.sin`
- **Unlocks:** federal programs (DTC, CDB, CDB-child, RDSP, CWB-disability, CDCP), ODSP, Passport
- **Confidence:** decided (data minimisation pattern — not collected until needed)
- **Wording:** Not asked at intake. When relevant: "We'll need [program]'s Social Insurance Number to move this forward. You can enter it in a secure field when you're ready — I won't ask for it until you are."

---

## Category 2: Diagnosis context

The disability profile. Most provincial programs are gated on diagnostic categories; the federal DTC is functional rather than diagnostic but still benefits from this context.

### Q2.1. Primary diagnostic category
- **Priority:** P1
- **Depends on:** Q1.1
- **Populates:** `care_receivers.primary_diagnoses`
- **Unlocks:** OAP (autism), DSO (intellectual/developmental disability), most provincial child-side programs, the structure of how the cascade is presented
- **Confidence:** drafted
- **Wording:** "What's the main diagnosis or condition? Could be autism, an intellectual or developmental disability, cerebral palsy, Down syndrome, FASD, a physical disability, or something else — and it's okay if it's more than one."

### Q2.2. Specific diagnosis details
- **Priority:** P2
- **Depends on:** Q2.1
- **Populates:** `care_receivers.diagnosis_details`
- **Unlocks:** OAP allocation tier (for autism Level 1/2/3), DSO eligibility nuance (autism + adaptive impairment), Enhanced Respite (medical complexity)
- **Confidence:** drafted
- **Wording:** "Is there more detail you can share — like a level (1, 2, or 3 for autism), severity, or a more specific diagnosis from the doctor?"

### Q2.3. When was the diagnosis first documented?
- **Priority:** P2
- **Depends on:** Q2.1
- **Populates:** `care_receivers.diagnosis_first_documented_at`
- **Unlocks:** DSO eligibility (onset before 18 criterion), ODSP DDP (12+ month criterion). Approximate dates are fine.
- **Confidence:** wants caregiver validation
- **Wording:** "Roughly when was this first formally diagnosed? Even a year is helpful — 'around 2018' is fine."

### Q2.4. Who diagnosed
- **Priority:** P3
- **Depends on:** Q2.1
- **Populates:** new `professionals` row (if the caregiver wants to track) + linkage from evidence to professional
- **Unlocks:** indirect — helps the system understand whether the family has access to a clinician who could help with paperwork (T2201, follow-up assessments)
- **Confidence:** drafted
- **Wording:** "Do you remember who made the diagnosis? It's okay if you don't."

---

## Category 3: Functional context

How the diagnostic facts translate into daily life. Important for several program criteria but also for the system's understanding of the CR's needs.

### Q3.1. Activities of daily living
- **Priority:** P2
- **Depends on:** Q2.1
- **Populates:** `care_receivers.notes` (functional profile section); informs DSO/ODSP/DTC reasoning
- **Unlocks:** DSO adaptive functioning context, ODSP DDP narrative, T2201 functional impact
- **Confidence:** wants caregiver validation — the right granularity here is unclear (a checklist? open-form? a scale?)
- **Wording:** "Walk me through how they handle day-to-day things — eating, dressing, getting around, managing self-care. Just an honest read, no jargon needed."

### Q3.2. Communication
- **Priority:** P2
- **Depends on:** Q2.1
- **Populates:** `care_receivers.notes`
- **Unlocks:** OAP (AAC supports), SSAH, IEP categories (Communication exceptionality)
- **Confidence:** drafted
- **Wording:** "How do they communicate? Verbally, with assistive tools, sign, or other ways?"

### Q3.3. Mobility
- **Priority:** P3
- **Depends on:** Q2.1
- **Populates:** `care_receivers.notes`
- **Unlocks:** ODSP mobility benefits, SSAH equipment supports
- **Confidence:** drafted
- **Wording:** "How do they get around — walking on their own, with help, wheelchair, something else?"

### Q3.4. Behavioural / regulation context
- **Priority:** P3
- **Depends on:** Q2.1
- **Populates:** `care_receivers.notes`
- **Unlocks:** OAP supports, Enhanced Respite case for some families
- **Confidence:** wants caregiver validation — this is sensitive territory and the wording matters a lot
- **Wording:** "Are there things that are particularly hard for them — big feelings, transitions, sensory overload, anything you've found tricky? No judgement, just want to understand."

---

## Category 4: School and residential status

Only relevant during school-age years (4-21) but central during them.

### Q4.1. Is the care receiver in school?
- **Priority:** P2 (if CR age 4-21); P3 otherwise
- **Depends on:** Q1.2
- **Populates:** `care_receivers.school_status`, `care_receivers.school_board_or_provider`
- **Unlocks:** IEP/IPRC reasoning
- **Confidence:** drafted
- **Wording:** "Are they in school? Public board, Catholic board, private, homeschool, somewhere else?"

### Q4.2. Has IPRC identification happened?
- **Priority:** P2 (if in school)
- **Depends on:** Q4.1 = in school
- **Populates:** `care_receivers.iprc_identified`, `care_receivers.iprc_categories`
- **Unlocks:** IEP confirmation, school-supplied evidence (psychoed via board, IEP document)
- **Confidence:** drafted — caregivers may not remember the term "IPRC"
- **Wording:** "Has the school formally identified them as needing special education support? Sometimes this is called an IPRC — it's a meeting where the school decides what category of support they need."

### Q4.3. Is there an IEP in place?
- **Priority:** P2 (if IPRC happened)
- **Depends on:** Q4.2 = yes
- **Populates:** evidence row for `et_iep_document`; enrollment row for `prog_iep`
- **Unlocks:** documentation of current school supports
- **Confidence:** drafted
- **Wording:** "Do they have an IEP — an Individual Education Plan — at school?"

---

## Category 5: Caregiver basics

About the user themselves and other caregivers in the picture.

### Q5.1. Caregiver's name
- **Priority:** P1
- **Depends on:** none
- **Populates:** `persons.legal_name` (for the caregiver's person row)
- **Unlocks:** identification for the caregiver across programs that require it
- **Confidence:** decided
- **Wording:** "And your name?"

### Q5.2. Relationship to the care receiver
- **Priority:** P1
- **Depends on:** Q5.1
- **Populates:** `caregivers.relationship_to_care_receiver`
- **Unlocks:** legal authority logic (parental implicit for minor CRs; need to ask about POA for adult CRs)
- **Confidence:** wants caregiver validation
- **Wording:** "And how are you related — parent, partner, sibling, someone else?"

### Q5.3. Is there another primary caregiver, or are you the main one?
- **Priority:** P2
- **Depends on:** Q5.2
- **Populates:** `caregivers.is_primary`
- **Unlocks:** how the system handles communication and decisions when multiple caregivers are involved
- **Confidence:** drafted
- **Wording:** "Are you the main person taking care of things day-to-day, or is that shared with someone else?"

### Q5.4. Legal authority over the care receiver (if applicable)
- **Priority:** P2 (only if CR is adult or approaching 18)
- **Depends on:** Q1.2 (age check)
- **Populates:** `caregivers.legal_authority_type`, evidence row for POA/guardianship if held
- **Unlocks:** any program that requires legal authority for an adult CR (most adult-side programs)
- **Confidence:** wants caregiver validation — wording is sensitive
- **Wording:** *if CR is 17 or older:* "Once they turn 18, the system starts treating them as an adult, which usually means you need a Power of Attorney or guardianship to keep helping with paperwork. Have you done that, or thought about it?"

### Q5.5. Communication preferences
- **Priority:** P3
- **Depends on:** Q5.1
- **Populates:** `caregivers.communication_preferences`; also goes into open-form profile
- **Unlocks:** how the system communicates with the user
- **Confidence:** drafted
- **Wording:** "How and when is best to reach out — email, text, voice? Any times that are off-limits?"

---

## Category 6: Residency and legal status

### Q6.1. Province of residence
- **Priority:** P1
- **Depends on:** none
- **Populates:** `persons.address_province`
- **Unlocks:** everything provincial (V1 requires Ontario; non-Ontario users are out of scope)
- **Confidence:** decided
- **Wording:** "Are you in Ontario?" *— if no, the system should explain V1 is Ontario-only and offer to follow up when expansion happens.*

### Q6.2. How long in Ontario?
- **Priority:** P3
- **Depends on:** Q6.1 = Ontario
- **Populates:** `persons.notes` (informally)
- **Unlocks:** residency-window questions for some provincial programs
- **Confidence:** drafted
- **Wording:** "Roughly how long have you been in Ontario?"

### Q6.3. Citizenship or immigration status
- **Priority:** P3 — deferred unless a specific program raises it
- **Depends on:** decision to apply for a status-requiring program
- **Populates:** `persons.notes`
- **Unlocks:** edge cases for federal programs
- **Confidence:** drafted (mostly trivial for the bounded population)
- **Wording:** Not asked at intake. When relevant: "For [program], they'll want confirmation of citizenship or permanent residency. Is that something you can verify?"

---

## Category 7: Existing enrollments — what's already in place

The system needs to know what the family already has so it doesn't re-prescribe. One question per major program in the cobble. The wording stays consistent across programs.

### Q7.1. DTC (Disability Tax Credit)
- **Priority:** P1
- **Depends on:** Q1.1
- **Populates:** enrollment row for `prog_dtc`, evidence row for `et_dtc_approval_notice` if held
- **Unlocks:** the entire federal cascade (RDSP, CDB, CDB-child, CWB-disability, CDCP)
- **Confidence:** decided
- **Wording:** "Have you applied for the Disability Tax Credit — the DTC? If so, has it been approved?"

### Q7.2. DSO eligibility
- **Priority:** P1 (if CR is age 14+)
- **Depends on:** Q1.2 (age check)
- **Populates:** enrollment row for `prog_dso`, evidence row for `et_dso_eligibility_letter` if held
- **Unlocks:** Passport baseline + full, ODSP DSO-bypass path
- **Confidence:** decided
- **Wording:** "Has DSO — Developmental Services Ontario — confirmed eligibility? Even if you're still in the process, I'd want to know where it stands."

### Q7.3. OAP (Ontario Autism Program)
- **Priority:** P2 (only if autism is in Q2.1)
- **Depends on:** Q2.1 includes autism
- **Populates:** enrollment rows for `prog_oap_foundational` and/or `prog_oap_core`
- **Unlocks:** OAP-related context, Caregiver-Mediated Early Years if CR age 1-4
- **Confidence:** decided
- **Wording:** "Are you registered with the Ontario Autism Program? If so, are you on Foundational services, Core funding, or both?"

### Q7.4. Passport
- **Priority:** P2 (only if DSO eligible)
- **Depends on:** Q7.2 = approved
- **Populates:** enrollment rows for `prog_passport_baseline` and/or `prog_passport_full`
- **Unlocks:** Passport reasoning, receipts/funding plan context
- **Confidence:** decided
- **Wording:** "Are you receiving Passport funding? The baseline $5,500/year, the full allocation, or are you on the waitlist for the full one?"

### Q7.5. ODSP
- **Priority:** P2 (only if CR is age 17+)
- **Depends on:** Q1.2 (age check)
- **Populates:** enrollment row for `prog_odsp`, evidence row for `et_odsp_eligibility_letter` if held
- **Unlocks:** ODSP-tied benefits (drugs, dental, mobility)
- **Confidence:** decided
- **Wording:** "Is the care receiver on ODSP — Ontario Disability Support Program?"

### Q7.6. SSAH (Special Services at Home)
- **Priority:** P2 (only if CR under 18)
- **Depends on:** Q1.2 (age check)
- **Populates:** enrollment row for `prog_ssah`
- **Unlocks:** SSAH context
- **Confidence:** drafted
- **Wording:** "Are you getting Special Services at Home funding — SSAH?"

### Q7.7. ACSD (Assistance for Children with Severe Disabilities)
- **Priority:** P2 (only if CR under 18)
- **Depends on:** Q1.2 (age check)
- **Populates:** enrollment row for `prog_acsd`
- **Unlocks:** ACSD context; flags that household income disclosure is needed
- **Confidence:** drafted
- **Wording:** "What about ACSD — Assistance for Children with Severe Disabilities?"

### Q7.8. RDSP
- **Priority:** P2 (only if DTC approved or being considered)
- **Depends on:** Q7.1
- **Populates:** enrollment row for `prog_rdsp`
- **Unlocks:** RDSP grant/bond context; flags that contributions may be relevant
- **Confidence:** drafted
- **Wording:** "Is there a Registered Disability Savings Plan — RDSP — open for them?"

### Q7.9. CDB (Canada Disability Benefit)
- **Priority:** P3 (automatic if DTC approved + tax filed; mostly system can check)
- **Depends on:** Q7.1, Q9.2
- **Populates:** enrollment row for `prog_cdb`
- **Unlocks:** confirmation that the federal cascade is flowing
- **Confidence:** drafted
- **Wording:** "Have you started receiving the Canada Disability Benefit — the $200/month one that started last year?"

### Q7.10. CDCP (Canadian Dental Care Plan)
- **Priority:** P3
- **Depends on:** Q7.1
- **Populates:** enrollment row for `prog_cdcp`
- **Unlocks:** dental coverage context
- **Confidence:** drafted
- **Wording:** "Are you enrolled in the Canadian Dental Care Plan?"

### Q7.11. Enhanced Respite (MFTD)
- **Priority:** P3 (only if medical complexity flagged)
- **Depends on:** Q3.4 or specific flag about medical complexity
- **Populates:** enrollment row for `prog_enhanced_respite`
- **Unlocks:** Enhanced Respite reasoning
- **Confidence:** drafted
- **Wording:** "Has the care receiver been assessed as medically fragile or technology-dependent — sometimes called MFTD?"

---

## Category 8: Evidence on hand

What documents the family already holds. Each maps to a Layer 1 Evidence Type and instantiates a Layer 2 Evidence row.

### Q8.1. Psychoeducational assessment
- **Priority:** P1 (this is the most leveraged artifact in the cobble)
- **Depends on:** Q2.1
- **Populates:** evidence row for `et_psychoed_assessment`
- **Unlocks:** confirmation for DSO, ODSP DDP bypass alternate, IEP, OAP, SSAH/ACSD alternate
- **Confidence:** decided
- **Wording:** "Has a psychoeducational assessment ever been done? It's a multi-hour clinical report from a psychologist, usually pretty thick. If you have one, do you know roughly when?"

### Q8.2. Autism diagnosis letter
- **Priority:** P2 (only if autism in Q2.1)
- **Depends on:** Q2.1 includes autism
- **Populates:** evidence row for `et_autism_diagnosis_letter`
- **Unlocks:** OAP registration evidence
- **Confidence:** drafted
- **Wording:** "For autism specifically, is there a written diagnosis letter — from a paediatrician, psychologist, or psychiatrist?"

### Q8.3. T2201 / DTC approval notice
- **Priority:** P2 (only if DTC approved or applied)
- **Depends on:** Q7.1
- **Populates:** evidence row for `et_dtc_approval_notice`
- **Unlocks:** federal cascade evidence
- **Confidence:** drafted
- **Wording:** "Do you have the DTC approval letter from CRA on file?"

### Q8.4. DSO eligibility letter
- **Priority:** P2 (only if DSO confirmed)
- **Depends on:** Q7.2 = approved
- **Populates:** evidence row for `et_dso_eligibility_letter`
- **Unlocks:** ODSP bypass, Passport access
- **Confidence:** drafted
- **Wording:** "And the DSO eligibility letter — do you have that?"

### Q8.5. IPRC statement of decision / IEP document
- **Priority:** P3 (only if school-relevant)
- **Depends on:** Q4.2, Q4.3
- **Populates:** evidence rows for `et_iprc_statement_of_decision`, `et_iep_document`
- **Unlocks:** documented school supports
- **Confidence:** drafted
- **Wording:** "Do you have the IPRC decision letter or the current IEP on file?"

### Q8.6. Birth certificate / government ID for CR
- **Priority:** P3
- **Depends on:** Q1.1
- **Populates:** evidence rows for `et_birth_certificate`, `et_government_photo_id`
- **Unlocks:** identity verification across multiple programs
- **Confidence:** drafted
- **Wording:** "Do you have their birth certificate and a photo ID handy?"

### Q8.7. POA / guardianship documents
- **Priority:** P3 (only if Q5.4 = yes)
- **Depends on:** Q5.4
- **Populates:** evidence rows for `et_power_of_attorney_personal_care` or `et_guardianship_order`
- **Unlocks:** legal authority confirmation
- **Confidence:** drafted
- **Wording:** *if POA/guardianship is in place:* "Do you have the actual paperwork — POA for Personal Care, or the guardianship order?"

---

## Category 9: Financial context

For means-tested programs and the federal cascade. Sensitive — handled with care.

### Q9.1. Household income range
- **Priority:** P2
- **Depends on:** Q5.1
- **Populates:** `persons.notes` (the system stores a range, not the exact figure, where possible)
- **Unlocks:** ACSD eligibility (≤$76,920 threshold), CDB phase-out, CDB-child phase-out, OAP-funded assessment routing, CDCP eligibility (<$90,000), ODSP (when the CR is the applicant)
- **Confidence:** wants caregiver validation — income disclosure is sensitive; the wording matters
- **Wording:** "I won't ask for an exact number, but to know what you might qualify for, I need a rough sense of household income. Is it under $50K, $50-80K, $80-120K, or higher?"

### Q9.2. Most recent tax return filed?
- **Priority:** P2
- **Depends on:** none
- **Populates:** `persons.notes`
- **Unlocks:** the entire federal cascade (CDB, CDB-child, CDCP, RDSP grant calc, CWB-disability all key off filed returns)
- **Confidence:** drafted
- **Wording:** "Have your taxes been filed for the most recent year? Both yours and your spouse's, if applicable?"

### Q9.3. Receiving Canada Child Benefit?
- **Priority:** P2 (only if CR under 18)
- **Depends on:** Q1.2 (age check)
- **Populates:** `persons.notes`
- **Unlocks:** CDB-child cascade
- **Confidence:** drafted
- **Wording:** "Are you receiving the regular Canada Child Benefit — CCB — for them?"

### Q9.4. Private dental coverage?
- **Priority:** P3 (relevant for CDCP)
- **Depends on:** none
- **Populates:** `persons.notes`
- **Unlocks:** CDCP eligibility
- **Confidence:** drafted
- **Wording:** "Any private dental insurance — through work, a partner's plan, or something else?"

### Q9.5. CR's employment income (rare for bounded population)
- **Priority:** P4
- **Depends on:** Q1.2 (age 15+)
- **Populates:** `care_receivers.notes`
- **Unlocks:** CWB-disability supplement, ODSP earnings considerations
- **Confidence:** drafted (rarely applicable for bounded population)
- **Wording:** Asked only when relevant: "Does the care receiver have any work income — even part-time or supported employment?"

### Q9.6. ODSP-relevant assets (when ODSP is the path)
- **Priority:** P3 (only if pursuing ODSP)
- **Depends on:** Q7.5
- **Populates:** `persons.notes`
- **Unlocks:** ODSP asset test (≤$40k single, ≤$50k couple, RDSP exempt)
- **Confidence:** drafted
- **Wording:** "For ODSP, they need to know about assets — bank accounts, investments, that kind of thing. Without exact numbers, are total non-exempt assets under $40K?"

---

## Category 10: Personal context (open-form)

These don't fit a structured schema but make the system feel like it knows the family. Captured into the persistent profile / open-form context document, not into structured Layer 2 tables.

### Q10.1. What the care receiver enjoys, cares about, responds to
- **Priority:** P3
- **Depends on:** Q1.1
- **Populates:** persistent profile context (open-form)
- **Unlocks:** nothing program-side; affects how the system refers to the CR
- **Confidence:** drafted
- **Wording:** "Tell me a bit about them — what do they love, what's hard, what makes them them?"

### Q10.2. Important people in the care receiver's orbit
- **Priority:** P3
- **Depends on:** Q1.1
- **Populates:** persistent profile context
- **Unlocks:** nothing program-side
- **Confidence:** drafted
- **Wording:** "Who else is involved in their life — siblings, grandparents, close friends, an EA at school, a therapist they like?"

### Q10.3. Professionals trusted (or not)
- **Priority:** P3
- **Depends on:** Q1.1
- **Populates:** `professionals` rows + persistent profile context
- **Unlocks:** nothing program-side; the system avoids referring to mistrusted professionals
- **Confidence:** drafted
- **Wording:** "Anyone — doctors, case workers, therapists — that you've had a particularly good or rough experience with?"

### Q10.4. What's hardest for the caregiver right now
- **Priority:** P3
- **Depends on:** Q5.1
- **Populates:** persistent profile context
- **Unlocks:** how the system prioritises "the one thing this week"
- **Confidence:** wants caregiver validation — this is a tender question
- **Wording:** "What's been hardest about all this lately? Anything you've been carrying that you wish you didn't have to?"

### Q10.5. How the caregiver wants to be helped
- **Priority:** P3
- **Depends on:** Q5.1
- **Populates:** persistent profile context
- **Unlocks:** how the system tunes its surfacing
- **Confidence:** drafted
- **Wording:** "How can I be most useful to you? Some people want me to surface things proactively, others want to drive. Some want short answers, some want me to walk through things. What works for you?"

### Q10.6. Anything else worth remembering
- **Priority:** P4 (catch-all)
- **Depends on:** none
- **Populates:** persistent profile context
- **Unlocks:** nothing structured; signals the system is open to context
- **Confidence:** drafted
- **Wording:** "Anything else you'd want me to remember about your family — even small things — that would help me help you?"

---

## What's deliberately NOT in V0 of this map

- **Cross-family / extended-family relationships.** V1 is one family per user account.
- **Detailed financial decomposition** (line-item assets, exact incomes). V1 collects ranges, not precision.
- **Outcome history** (denied applications, appeals filed). Could be added; deferred until caregiver conversations surface whether it's wanted.
- **Therapy/service utilization details** (which therapists, how often, what's working). Borders on the V1-out-of-scope "therapy delivery" area; better surfaced via Category 10 open-form if the caregiver volunteers it.

---

## Open questions for caregiver validation

These are the things I most want broken or sharpened:

1. **Order of P1 questions.** Is "name → DOB → primary diagnosis → caregiver name → relationship → province" the right opening sequence, or are there ones that feel intrusive too early?
2. **Diagnosis vocabulary.** Does the category list in Q2.1 match how caregivers describe their CR's situation, or do they speak in different terms?
3. **Wording on legal authority (Q5.4).** This is hard to broach without feeling premature or grim. Is the current phrasing okay or does it land badly?
4. **Income disclosure (Q9.1).** Whether range-based disclosure feels acceptable or whether even that's too much. Is there a way to ask that doesn't feel like a financial application?
5. **The behavioural/regulation question (Q3.4).** Whether this is worth asking at all, and if so how — caregivers may have heard a thousand poorly-worded versions of this already.
6. **"What's hardest" (Q10.4).** Whether this lands as caring or as performative. Tied to the nurse-by-your-side tone — a real nurse might or might not ask this depending on context.
7. **Whether all 10 categories matter.** Specifically Category 3 (functional context) and parts of Category 10 — would caregivers actually answer these, or do they sit on top of more important things?
8. **Decline patterns.** Whether the system's "I don't know is fine" framing actually feels safe in practice, or whether even with the framing caregivers feel they should know.

---

## Status

V0.1 first draft. Ready for caregiver validation. Will be revised based on what the conversations surface — both content (which questions, in what wording) and structure (priority assignments, dependencies, what's missing).
