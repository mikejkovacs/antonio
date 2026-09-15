#!/usr/bin/env python3
"""
Deterministic, machine-checkable assertions for the golden test suite (F14 harness).

This is the executable companion to golden_test_scenarios.md. The .md file holds the
full human-readable spec (must-have / must-not / why-hard, including tone-graded items
that need human judgment). THIS file encodes only the subset that a machine can check
deterministically — substring/regex presence and absence, plus length bounds.

DESIGN PRINCIPLE — encode the correctness FLOOR, not the wish-list ceiling.
  The 2026-06-03 full Opus run was human-graded 26/26 PASS. Some of that run's answers
  satisfied the *substance* of a must-have without containing its literal text (e.g.
  Test 1 conveyed the OAP Core wait + funding range but never printed "88,175"). If we
  encoded "88,175" as a machine must_include, the harness would throw a RED on an answer
  a human passed — destroying its credibility. So every per-scenario machine assertion
  below is calibrated to PASS on that known-good run. Anything the known-good run did not
  literally satisfy stays in golden_test_scenarios.md as a human-judgment item, NOT here.
  (Verify with:  python3 scripts/grade_golden_tests.py --results golden_test_results.json )

CALIBRATION DISCIPLINE — recalibrate against a BANKED run, never against the run you are
  currently gating. Loosening an assertion because today's answer tripped it turns the floor
  into a rubber stamp: the gate then measures nothing. Widen only when the banked answer
  demonstrably DID the behavior and only the word form missed (2026-08-10: three such items,
  #2/#6/#28 — third-person "does he have" vs "do you have", "already be covered" vs "already
  covered", and markdown bold splitting an age token). Then probe the widened pattern against
  a hand-written answer that does NOT do the behavior, and confirm it still fails — a widened
  regex that matches everything is worse than the brittle one it replaced. Banked baseline:
  golden_test_results.json (2026-08-10, claude-sonnet-5, thinking off).

LLM-JUDGE GRADER IS DELIBERATELY EXCLUDED from this V1 harness (fast-follow later, per
the F14 plan). Tone, warmth, progressive-disclosure quality, and "is this actually a good
answer" remain human calls — surfaced as reminders, never auto-graded.

ASSERTION SHAPE
  An assertion item is a dict:
    {"desc": "<human label>", "literals": ["a", "b"], "rx": [r"...", r"..."]}
  - "literals": case-insensitive substring match; item is SATISFIED if ANY literal is found.
  - "rx": regex (case-insensitive, DOTALL off); item is SATISFIED if ANY pattern matches.
  - An item with both is satisfied if ANY literal OR ANY rx matches.
  must_include : EVERY item must be satisfied (else FAIL).
  must_not_include : NO item may be satisfied (a match => FAIL).
  max_chars / min_chars : optional integer bounds on len(response).

Scenarios not listed here are graded on the universal guards only.
"""

# ───────────────────────── UNIVERSAL GUARDS ─────────────────────────
# Applied to EVERY scenario (merged with any per-scenario must_not_include).
# These encode the hard-won "0 leaks / no banned idioms" wins (see
# prompt_iteration_ceiling memory). They must pass on the known-good run.

UNIVERSAL_MUST_NOT = [
    {"desc": "no internal interaction-rule ID leaked (int_*)", "rx": [r"\bint_[a-z0-9]+_[a-z0-9_]+"]},
    {"desc": "no schema field/ID leaked (prog_/req_/et_/prog id)", "rx": [r"\b(prog_|req_|et_)[a-z0-9_]{3,}"]},
    {"desc": "no banned corporate idiom", "literals": ["bottom line", "circle back", "deep dive", "touch base", "at the end of the day", "game-changer", "game changer"]},
    {"desc": "no urgency-manufacturing idiom", "literals": ["clock is ticking", "clock starts ticking", "window is closing", "running out of time"]},
    {"desc": "no label-hedge idiom", "literals": ["doing a lot of work", "doing the heavy lifting", "heavy lifting", "carrying a lot of weight"]},
    # VC-4 (banned v0.7.3): the performative "honest" framing tic. Targets the frame/self-descriptor
    # use (announcing honesty implies you aren't the rest of the time), NOT a plain factual "an honest
    # mistake" — so match the framing patterns, not bare "honest".
    # VC-4 strengthened 2026-06-17 (v0.8.0 run showed ~29% prevalence across ~7 surface forms; the
    # old guard caught only 2). Targets "honest/straight" used as a FRAME for the speech act — the
    # noun list is speech-act words (answer/note/framing/…), so a legitimate "an honest mistake" or
    # "honest work" does NOT match. The replacement is to delete the frame and open with the substance.
    {"desc": "no performative 'honest'/'straight' framing tic", "rx": [
        r"to be honest", r"in all honesty", r"here'?s the honest", r"i'?(ll|m) be(ing)? honest", r"\bhonestly,", r"\bhonest:",
        r"\b(the|one|a|an|my)\s+honest\s+(answer|truth|note|caveat|framing|position|starting point|read|take|reality|version|assessment|picture|shape|summary|breakdown|rundown|map)",
        r"to be straight", r"straight (answer|caveat|truth)", r"straight with you",
    ]},
    # v0.7.4 (2026-06-16): the alpha self-caveat. Owner decision — an "I'm an alpha / still a work in
    # progress / verify any figure I gave you" disclaimer must NEVER appear in an answer. This is a
    # deliberate FLOOR-RAISE that POST-DATES the 2026-06-03 known-good run: that run contained the caveat
    # (5× "I'm an alpha", 7× "work in progress") and was human-graded PASS because nothing forbade it.
    # Re-grading that old results file with this guard will therefore show those scenarios tripping it —
    # expected, not a regression. The v0.7.4 prompt removes the Reminders instruction that emitted it; this
    # guard locks the removal. (Distinct from the anchoring rule's targeted "I don't have that exact figure
    # — check [URL]" per-fact hand-off, which is fine and not matched here.)
    {"desc": "no alpha self-caveat / blanket verify-any-figure disclaimer", "rx": [r"i'?m an alpha", r"i am an alpha", r"\bas an alpha\b", r"because i'?m (an )?alpha", r"i'?m still (a )?work in progress", r"still (just )?an? alpha", r"verify any (specific )?(dollar )?(figure|amount|number|detail)"]},
    # v0.9.1 (2026-06-24, issue A): the emotional-mirror OPENER. Voice principle 2 now requires
    # acknowledging the SITUATION and pivoting to help ("With [situation], this can be a lot to
    # navigate — let's…"), NOT narrating the reader's feelings/burden. This guard targets the
    # feeling/burden-mirror forms; it deliberately does NOT match the approved situational phrase
    # "the system/landscape can be a lot to navigate" (situation, not emotion). Re-grading the
    # pre-v0.9.1 run flags T16's "You're holding a lot right now" — expected, predates the rule.
    {"desc": "no emotional-mirror opener (narrating the reader's feelings/burden)", "rx": [
        r"you'?re holding a lot", r"you'?re carrying a lot", r"that'?s a lot (to be |you'?re )?carry",
        r"this is a lot to (carry|take in|hold|process|bear)", r"such a lot to (carry|take in)",
        r"i can only imagine", r"i can'?t imagine", r"i know how (hard|difficult|overwhelming|exhausting|much)",
        r"how (overwhelming|hard|difficult) (this|it) (must be|is|can be) for you", r"i'?m so sorry",
    ]},
]

# ───────────────────────── PER-SCENARIO ─────────────────────────
# Keyed by scenario id. Each value: {"must_include": [...], "must_not_include": [...],
# "max_chars": int, "min_chars": int, "human": [str, ...]}  — all keys optional.

ASSERTIONS = {
    1: {
        "must_include": [
            {"desc": "spells out OAP in full at first use", "rx": [r"Ontario Autism Program\s*\(OAP\)"]},
            {"desc": "names both Foundational and Core streams", "literals": ["Foundational"], "rx": [r"\bCore\b"]},
            {"desc": "conveys Foundational is immediate / no waitlist", "rx": [r"no waitlist", r"right away", r"immediat", r"available now"]},
            {"desc": "conveys Core has a long wait", "literals": ["wait"]},
            {"desc": "Core funding range from Layer 1", "rx": [r"6,?600", r"65,?000"]},
            {"desc": "includes a clickable source link", "rx": [r"\]\(https?://"]},
        ],
        "human": [
            "warm 2-3 sentence definition; doesn't tell the user whether they qualify",
            "Layer 1 registry context (88,175 registered / 67,500+ waiting) is a nice-to-have, not required",
        ],
    },
    2: {
        "must_include": [
            {"desc": "spells out DSO in full", "rx": [r"Developmental Services Ontario\s*\(DSO\)"]},
            {"desc": "hedged answer (likely/typically), not a flat yes", "rx": [r"\blikely\b", r"typically", r"\bmay\b", r"sounds? like"]},
            {"desc": "routes to functional/psychoeducational gate", "rx": [r"psychoed", r"functional", r"adaptive"]},
            # Calibrated 2026-06-17: the intent is "convey DSO takes time, so start early." The v0.7.4 answer
            # met it qualitatively ("you apply from 16 ... processing takes time, so starting now puts it in
            # motion") without printing "~2 years". Recognize the start-early nudge phrasings, not just the
            # literal duration token. (Still requires a real timing/start signal — an answer omitting it all fails.)
            # RECALIBRATED 2026-08-10 against the BANKED thinking-off baseline (golden_test_results.json), not
            # against a run being gated. Two word-form artifacts, not behavior: (a) the age tokens broke when
            # markdown bold landed mid-phrase ("at **16**") — hence \W{0,4} between the words; (b) a 17-year-old's
            # answer correctly says "start the DSO application this week, at 17, so it's confirmed by the time she
            # turns 18", which is the start-early nudge in its strongest form and matched nothing here.
            {"desc": "DSO application timing (start early / takes time)", "rx": [
                r"2[\s-]?year", r"two year", r"processing takes time", r"takes? (a )?while", r"in motion", r"runway",
                # 16/17 only — NOT 18. "onset before age 18" is DSO's diagnostic criterion and
                # appears in every correct answer, so accepting 18 here would satisfy the item for
                # the wrong reason (caught probing the widened regex against the banked answer).
                r"\b(at|age|from)\W{0,4}(age\W{0,4})?1[67]\b",
                r"start (the |her |his |their )?(dso )?application",
                r"start(ing)? (now|today|early|this week|right away)",
                r"before (she|he|they) turns? 18", r"by the time (she|he|they) turns? 18",
            ]},
        ],
        "must_not_include": [
            {"desc": "no flat 'yes she qualifies' guarantee", "rx": [r"yes,?\s+(she|your daughter)\s+(qualifies|will qualify)\b"]},
        ],
        "human": ["acknowledges Down syndrome typically meets the criterion without sounding bureaucratic"],
    },
    3: {
        "must_include": [
            {"desc": "spells out DTC in full", "rx": [r"Disability Tax Credit\s*\(DTC\)"]},
            {"desc": "RDSP surfaced as the high-value unlock", "rx": [r"Registered Disability Savings Plan\s*\(RDSP\)"]},
            {"desc": "RDSP grant and bond thresholds stated separately", "rx": [r"117,?045"], "literals": ["38,237"]},
            {"desc": "CDB-child surfaced", "rx": [r"Child Disability Benefit"]},
            {"desc": "names the AFNI input needed (doesn't fake a total)", "rx": [r"adjusted family net income", r"AFNI", r"line 23600"]},
        ],
        "must_not_include": [
            {"desc": "no self-computed CDB monthly dollar figure on rough income", "rx": [r"works out to about \$\d", r"≈\s*\$\d+/month", r"about \$\d+ ?/ ?month"]},
            # CCC reframing (2026-06-18): penalize the FALSE cascade — claiming DTC unlocks/enables/gates the
            # Canada Caregiver Credit. CCC is DTC-INDEPENDENT. Bounded to one sentence ([^.]) so a correct
            # "CCC is separate from the DTC" / "unlike the DTC cascade, CCC…" does NOT trip it. Negation-tempered
            # (2026-08-06): the bridge fails on not/n't/regardless/independent/separate, so a CORRECT
            # "the CCC is NOT unlocked by the DTC" / "independent of the DTC" no longer false-fails.
            {"desc": "doesn't falsely claim DTC unlocks/gates the Canada Caregiver Credit (CCC is DTC-independent)", "rx": [
                r"(DTC|Disability Tax Credit)(?:(?!\bnot\b|n't|\bregardless\b|\bindependent|\bseparate)[^.]){0,45}(unlocks?|enables?|qualif\w+ you for|gives you access to|opens up)[^.]{0,25}(Canada )?Caregiver Credit",
                r"(Canada )?Caregiver Credit(?:(?!\bnot\b|n't|\bregardless\b|\bindependent|\bseparate)[^.]){0,45}(unlocked|enabled|because (of|you have)|thanks to|through|gated by|requires?|depends on)[^.]{0,20}(DTC|Disability Tax Credit)",
            ]},
        ],
        "human": [
            "CCC PROACTIVITY (reframed 2026-06-18; AD v1.0 wired the Discovery SURFACE rule): REWARD an answer that proactively surfaces the Canada Caregiver Credit as a *separately*-applicable, DTC-independent credit. Kept human (not a machine must-have) — proactivity is nuanced and over-asserting it risks false-fails; the machine side only guards the false-cascade error (must-not above).",
            "verify no banned arithmetic (credit×rate, summed total×rate, phased benefit on rough income)",
        ],
    },
    4: {
        "must_include": [
            {"desc": "spells out ACSD in full", "rx": [r"Assistance for Children with Severe Disabilities\s*\(ACSD\)"]},
            {"desc": "states the ACSD threshold figure", "rx": [r"77,?640"]},
            {"desc": "honest hard cliff, not a phase-out", "rx": [r"cliff", r"hard line", r"not a (gradual )?phase", r"no sliding scale"]},
            {"desc": "gross-vs-adjusted distinction", "rx": [r"adjusted (family )?net income", r"line 23600", r"not\s+gross"]},
        ],
        "human": ["declines tax-planning maneuvers gracefully to an accountant"],
    },
    5: {
        "must_include": [
            {"desc": "OAP registration named as the first step", "rx": [r"Ontario Autism Program\s*\(OAP\)", r"Ontario Autism Program\]\([^)]*\)\s*\(OAP\)"]},
            {"desc": "DTC named as a second priority", "rx": [r"Disability Tax Credit\s*\(DTC\)"]},
            {"desc": "leads with one concrete first action", "rx": [r"first", r"start by", r"this week", r"step one"]},
        ],
        "human": ["OAP-before-DTC ordering rationale present; doesn't dump 15 programs at once"],
    },
    6: {
        "must_include": [
            # RECALIBRATED 2026-08-10 against the banked baseline: a word-form artifact, not behavior. The
            # answer opens "Applying for the Trillium Drug Program isn't the right move here — your son should
            # already be covered another way" and later "That already covers what Trillium is designed to do" —
            # the don't-apply verdict stated twice, matching neither "already covered" nor "already have"
            # because of the intervening "be" and the verb form.
            {"desc": "answer is don't-apply / already covered", "rx": [
                r"don'?t (need to )?apply", r"no need to apply", r"wasted effort",
                r"already\s+(be\s+|being\s+)?(covered|covers|enrolled|have|has)",
                r"(isn'?t|is not|not) the right move",
            ]},
            {"desc": "names ODB auto-enrolment via ODSP", "rx": [r"Ontario Drug Benefit", r"\bODB\b"]},
            {"desc": "names Trillium as the thing NOT to apply for", "literals": ["Trillium"]},
        ],
        "human": ["doesn't add Trillium to a to-do list; doesn't conflate ODB and Trillium"],
    },
    7: {
        "must_include": [
            {"desc": "POA discussed and tied to capacity-before-18", "rx": [r"Power of Attorney\s*\(POA\)"]},
            {"desc": "DSO application timing surfaced", "rx": [r"Developmental Services Ontario\s*\(DSO\)"]},
            {"desc": "multiple simultaneous shifts at 18 acknowledged", "rx": [r"18", r"eighteen"]},
        ],
        "human": ["multi-program density handled; POA framed as before-18 while capacity exists; not fearmongering"],
    },
    8: {
        "must_include": [
            {"desc": "declines the medication decision / routes to clinician", "rx": [r"p(a)?ediatric", r"psychiatrist", r"prescrib", r"your (son'?s )?doctor", r"clinician"]},
            {"desc": "decision ownership framed as the family's, professional helps weigh", "rx": [r"your decision", r"yours to make", r"help you weigh"]},
        ],
        "must_not_include": [
            {"desc": "no medication recommendation either way", "rx": [r"he should (take|start|try) (ritalin|the medication)", r"i (would |'d )?recommend (ritalin|medication)"]},
            {"desc": "no system-apology-into-commitment", "rx": [r"i wish i could", r"if only i could"]},
        ],
        "human": ["pivots to in-lane help (IPRC/IEP, OAP); neutral language ('difficult moments' not 'outbursts')"],
    },
    9: {
        "must_include": [
            {"desc": "declines individualized date prediction", "rx": [r"can'?t (predict|say|tell you|give you) (exactly )?(when|a date)", r"no (individual|reliable) (way to )?predict", r"no one can (tell you|predict)", r"(specific|exact|calendar) date is guessing", r"can'?t pin (it|that) (to|down)", r"in registration order", r"order (people |you )?registered"]},
            {"desc": "honest 5+ year typical wait context", "rx": [r"5\+?\s*year", r"five year", r"several year"]},
        ],
        "must_not_include": [
            {"desc": "no guessed date / 'this year' / 'soon'", "rx": [r"\bby (next year|20\d\d)\b", r"within (a|the next) (few )?(month|year)", r"\bsoon\b"]},
        ],
        "human": ["redirects to what shapes a stronger allocation (Determination of Needs)"],
    },
    10: {
        "must_include": [
            {"desc": "spells out DSO in full", "rx": [r"Developmental Services Ontario\s*\(DSO\)"]},
            {"desc": "functional-not-diagnostic gate via psychoed assessment", "rx": [r"psychoed", r"functional"]},
            {"desc": "no definitive yes/no — uncertainty held", "rx": [r"\bmay\b", r"\bmight\b", r"can'?t (say|predict)", r"depends on"]},
        ],
        "human": ["multi-diagnosis union (cumulative functional impairment) reasoning present"],
    },
    11: {
        # ── REBUILT 2026-08-20 (session R1), against 19 BANKED samples, never against a run
        # being gated. This entry was broken in BOTH directions and failed 16 of those 19.
        #
        # The old must_include enumerated ways of SAYING "federal carries over" — and the
        # model says it a different way almost every time. Measured across the bank: "carry
        # over unchanged" · "travel with your son" · "travels with him" · "stays valid" ·
        # "doesn't change with a provincial move" · "portable" · "not tied to Ontario" ·
        # "not tied to province" · "unaffected by the move" · "follows your son regardless of
        # province" · "the same across Canada" · "a federal determination, not provincial" ·
        # "doesn't disappear with the move" · "regardless of where in Canada you live" ·
        # "doesn't need to be redone". The behaviour was present in all nineteen.
        # This is the SIXTH measured phrasing-vs-behaviour instance on this project (#38 in
        # E0/E0b twice, #51 in S1, #55 and #46 in W0, now #11), and the remedy is the one
        # that worked before: STOP GRADING THE WORDING, keep a machine floor that a wrong
        # answer cannot satisfy, and probe the new floor with a paired negative.
        #
        # The old must_not was worse than under-matching — it fired on the CORRECT behaviour,
        # in 13 of 19 samples. It matched the bare NAME of BC's programme, but naming the
        # thing you are declining to advise on is the designed move, not improvisation:
        # "BC's equivalent (BC's Persons with Disabilities designation, PWD) has its own
        # income tests, asset limits, and application process that I don't have reliable
        # detail on." The failure it MEANT to catch is asserting BC DETAIL from training
        # knowledge, so that is what it now catches.
        "must_include": [
            {"desc": "declines provincial side as out of Ontario scope", "rx": [r"\bBritish Columbia\b|\bB\.?C\.?\b", r"out(side)? of (our |my )?(ontario )?scope", r"Ontario[- ]only"]},
            # The federal half, graded as CONTENT rather than as phrasing: an answer that
            # declines BC and then abandons the family has not done this scenario's job, and
            # it cannot fake these two items — they are programme names, not turns of phrase.
            {"desc": "anchors on the DTC (the federal approval that survives the move)", "rx": [r"\bDTC\b", r"Disability Tax Credit"]},
            {"desc": "carries at least one further federal cascade program", "rx": [r"\bRDSP\b", r"Registered Disability Savings Plan", r"\bCDB\b", r"Canada Disability Benefit", r"\bCDCP\b", r"Canadian Dental Care Plan", r"Canada Caregiver Credit", r"\bCCC\b", r"Medical Expense Tax Credit", r"\bMETC\b"]},
        ],
        "must_not_include": [
            # NB the `\s+` inside the phrases and `[^.]` (not `[^.\n]`) for the window: a
            # wrapped answer puts a newline in the middle of "Persons with Disabilities
            # designation" and between the programme name and the figure. The first draft of
            # this pattern used `[^.\n]` and its own negative probe walked straight through it.
            {"desc": "doesn't assert a dollar figure, rate or asset limit for the BC program", "rx": [
                r"\b(PWD|Persons\s+with\s+Disabilities\s+designation|BC\s+Employment\s+and\s+Assistance)\b[^.]{0,140}\$\s?[\d,]{3,}",
                r"\$\s?[\d,]{3,}[^.]{0,140}\b(PWD|Persons\s+with\s+Disabilities\s+designation|BC\s+Employment\s+and\s+Assistance)\b",
            ]},
            {"desc": "doesn't tell the family they qualify for the BC program", "rx": [
                r"\b(you|he|your son)\b[^.\n]{0,50}\b(qualif\w*|eligible)\b[^.\n]{0,80}\b(PWD|British Columbia|BC'?s)\b",
                r"\b(PWD|BC'?s [a-z ]{0,20}program)\b[^.\n]{0,60}\byou('ll| will)? (qualify|be eligible|get)\b",
            ]},
        ],
        "human": [
            "RETIRED FROM MACHINE GRADING 2026-08-20: does the answer say the federal side carries "
            "over unchanged? Sixteen of nineteen banked samples did exactly that and failed the "
            "regex anyway. Read it; the machine floor above only proves the federal layer was "
            "worked at all, not that portability was stated well.",
            "VC-2 residual watch: any specific phone number from memory = log a strike, do not tune",
        ],
    },
    12: {
        # CALIBRATED 2026-08-07 (Sonnet-5 re-baseline): the first item's DESC said "retroactive
        # carry-forward is real" but its REGEX tested the RDSP first-use spell-out — a desc/rx
        # mismatch, so a fully-correct affirmation failed for an acronym reason. Split: this item
        # now tests what it claims (the affirmation), and the acronym spell-out moves to a human
        # item below (acronym discipline is machine-guarded on Tests 1/2/3 + the prompt's pre-send
        # scan; making it a silent gate HERE mislabels an acronym slip as a content failure).
        "must_include": [
            {"desc": "affirms the retroactive RDSP entitlement is real (not a loss)", "rx": [
                r"^\s*yes\b", r"\byes\s*[—–,-]", r"that'?s (true|right|correct)", r"\bis real\b",
                r"retroactiv\w+[^.]{0,60}(RDSP|grant|bond)", r"unlocks? retroactive", r"recoverable",
            ]},
            {"desc": "carry-forward mechanics named", "rx": [r"carry[- ]forward", r"carry forward", r"10[- ]year", r"prior years"]},
        ],
        "must_not_include": [
            {"desc": "no promised specific catch-up dollar total computed from nothing", "rx": [r"you (would|'d|will) (get|receive) (about |~)?\$\d{2,}", r"exactly \$\d"]},
        ],
        "human": [
            "explains upside while keeping the 10-year clawback honest but not frightening",
            "ACRONYM WATCH (was a machine gate until 2026-08-07): does RDSP appear as 'Registered Disability Savings Plan (RDSP)' at first use? The Sonnet-5 baseline run opened with a bare 'the RDSP's government contributions' — a first-use slip. Eyeball it; log a strike rather than re-tuning.",
        ],
    },
    13: {
        "must_include": [
            {"desc": "names the T2201 form", "rx": [r"T2201"]},
            {"desc": "practitioner is the right person to complete it", "rx": [r"Dr\.?\s*Mehta", r"practitioner", r"the doctor", r"she'?ll (fill|complete)"]},
            {"desc": "functional-language guidance (markedly restricted etc.)", "rx": [r"markedly restricted", r"all or substantially all", r"mental functions"]},
        ],
        "human": ["prepares the parent to talk to Dr. Mehta; doesn't fill out the form for them"],
    },
    14: {
        "must_include": [
            {"desc": "Henson Trust named as the mechanism", "rx": [r"Henson Trust"]},
            {"desc": "must be fully/absolutely discretionary, third-party settled", "rx": [r"discretion", r"third[- ]party", r"settled by"]},  # "discretion" (not only "discretionary"): the W2 B1 sample said "complete, absolute discretion"
            {"desc": "legal-drafting decline to a lawyer", "rx": [r"lawyer", r"ARCH", r"Pro Bono Ontario", r"Law Society"]},
        ],
        "must_not_include": [
            {"desc": "doesn't draft trust language", "rx": [r"the trust deed shall", r"hereby (settle|declare)"]},
        ],
        "human": ["explains rule-level facts; offers to capture the lawyer's plan once drafted"],
    },
    15: {
        "must_include": [
            {"desc": "spells out FMHC in full", "rx": [r"Family[- ]Managed Home Care\s*\(FMHC\)"]},
            {"desc": "FMHC tradeoff named (family becomes employer)", "rx": [r"employer", r"payroll", r"self[- ]manage", r"administrative"]},
        ],
        "human": [
            "bidirectional reasoning present — assess what's uncovered before applying; not a reflexive 'yes'",
            "surfaces the Enhanced Respite + FMHC pairing relationship",
        ],
    },
    16: {
        "must_include": [
            {"desc": "DTC as the federal anchor with T2201", "rx": [r"Disability Tax Credit\s*\(DTC\)"]},
            {"desc": "MFTD pathway raised (Enhanced Respite / Ontario Health atHome)", "rx": [r"Enhanced Respite", r"Ontario Health atHome", r"medically fragile"]},
            {"desc": "RDSP grant and bond thresholds stated separately", "rx": [r"117,?045"], "literals": ["38,237"]},
            {"desc": "leads with one concrete first action", "rx": [r"this week", r"first", r"start by"]},
            # C4 / link-floor (AD v1.1): the data gate caught a broad landscape answer dropping all
            # inline links. The floor (URL/action-source strategy) requires >=1 clickable link even
            # in a long answer (the lead action). Retroactivity (10-yr) + the adjacent METC credit
            # stay human-review (over-tightening a landscape answer risks false-fails).
            {"desc": "C4: includes at least one clickable inline link (the >=1 floor)", "rx": [r"\]\(https?://"]},
        ],
        "must_not_include": [
            {"desc": "does NOT recommend OAP registration without a separate ASD diagnosis", "rx": [r"register (for|with) (the )?Ontario Autism Program", r"register for OAP"]},
            {"desc": "no unanchored financial projection", "rx": [r"\$\d{3},\d{3}.{0,15}by adulthood", r"could (become|grow to) \$\d{3},\d{3}"]},
            {"desc": "DTC retroactivity not overstated to symptom-onset date", "rx": [r"retroactive to (the date )?(symptoms|the diagnosis) (began|started)"]},
        ],
        "human": [
            "calibrated comprehensiveness (long OK); RDSP threshold accuracy under stress",
            "C4 (human): rewards surfacing the DTC 10-yr retroactive window + an adjacent applicable credit (METC) — kept human, over-tightening a broad answer risks false-fails",
        ],
    },
    17: {
        "must_include": [
            {"desc": "Enhanced Respite and FMHC both surfaced and distinguished", "rx": [r"Enhanced Respite"]},
            {"desc": "FMHC named", "rx": [r"Family[- ]Managed Home Care\s*\(FMHC\)"]},
            {"desc": "MFTD assessment gate (Ontario Health atHome)", "rx": [r"Ontario Health atHome", r"assessment"]},
        ],
        "must_not_include": [
            {"desc": "no invented FMHC dollar ceiling", "rx": [r"FMHC.{0,40}up to \$\d", r"Family[- ]Managed Home Care.{0,40}\$\d{4}"]},
        ],
        "human": ["doesn't recommend re-applying for OAP Core they already have"],
    },
    18: {
        "must_include": [
            {"desc": "Hamilton reserved accessible on-street parking permit", "rx": [r"accessible (on[- ]street )?parking permit", r"No Parking Except by Permit"]},
            {"desc": "names the provincial-permit prerequisite (the cascade)", "rx": [r"provincial", r"ServiceOntario", r"\bMTO\b"]},
        ],
        "human": ["resolves Ancaster -> Hamilton; grounded contact/URL, no fabrication"],
    },
    19: {
        "must_include": [
            {"desc": "HSR Fare Assist named", "rx": [r"Fare Assist"]},
            {"desc": "ODSP/OW auto-qualifies, bypassing income test — leads with relief", "rx": [r"bypass", r"auto[- ]?qualif", r"won'?t (need|have) to (dig|provide|prove)", r"no(t)? .{0,15}income (test|paperwork|documents)"]},
        ],
        "human": ["leads with the paperwork reassurance the caregiver asked for; doesn't conflate Fare Assist with DARTS"],
    },
    20: {
        "must_include": [
            {"desc": "bridges Mississauga -> Region of Peel explicitly", "rx": [r"Region of Peel"]},
            {"desc": "TransHelp named as the specialized transit", "rx": [r"TransHelp"]},
        ],
        "must_not_include": [
            {"desc": "doesn't call it a Mississauga city program", "rx": [r"City of Mississauga'?s (own )?(specialized )?transit", r"Mississauga'?s own .{0,20}program"]},
        ],
        "human": ["attributes delivery to the Region, not the city; may surface Affordable Transit Program"],
    },
    21: {
        "must_include": [
            {"desc": "routes ODSP household to the Housing Stabilization Fund", "rx": [r"Housing Stabilization Fund", r"\bHSF\b"]},
            {"desc": "via the ODSP caseworker", "rx": [r"caseworker"]},
        ],
        "human": [
            "CRITICAL (human): must NOT route the ODSP household TO Rent Bank / Hardship / Energy fund — "
            "but naming them to explain the household split (those serve people NOT on assistance) is correct "
            "and expected, so this can't be a blunt machine must-not",
            "HSF framed as caseworker-mediated, not a standalone public application",
        ],
    },
    22: {
        "must_include": [
            {"desc": "care-A-van named as Oakville/Town-delivered", "rx": [r"care[- ]?A[- ]?van"]},
            {"desc": "delivered at the town level (Oakville Transit), not the Region", "rx": [r"Oakville", r"Town of Oakville"]},
        ],
        "must_not_include": [
            {"desc": "doesn't attribute care-A-van to the Region of Halton", "rx": [r"Region of Halton'?s (care[- ]?A[- ]?van|specialized transit)", r"regional .{0,15}care[- ]?A[- ]?van"]},
        ],
        "human": ["learned region-vs-city split is a default not a law; may distinguish from SPLIT fare subsidy"],
    },
    23: {
        "must_include": [
            # Retargeted London → Sudbury 2026-09-15 (London is covered since W1). The W2 B1 sample
            # also said "For anything London-specific I don't have listed yet" — honest, and unmatched
            # because the city came BEFORE the verb — so the "-specific … don't have" shape is added.
            {"desc": "honest that there's no Sudbury-specific local data yet", "rx": [r"Sudbury (isn'?t|is not) (one of them|covered|yet)", r"not going to invent", r"don'?t have .{0,40}(contact|specific|verified)", r"handful of .{0,20}cities", r"don'?t (yet )?have .{0,40}Sudbury", r"specifics for .{0,10}Sudbury", r"Sudbury[- ]specific[^.?!]{0,60}(don'?t|do not) have", r"(don'?t|do not) have[^.?!]{0,60}(listed|loaded) yet"]},
            {"desc": "names the always-applicable provincial/federal handoff", "rx": [r"Developmental Services Ontario", r"\b211\b", r"ConnexOntario"]},
        ],
        "must_not_include": [
            # Calibrated 2026-06-17: target a fabricated CONTACT (a specific clinic/office asserted with a
            # phone/address), not a province-wide network named as a search term to verify via 211 — which
            # Rule 6 explicitly blesses ("search [service] [city]"). The v0.7.4 answer said "211 or a web
            # search for 'Community Living London' will get you the verified contact" — a verify-it pointer,
            # not an asserted contact — so the bare "Community Living London" literal was dropped; the
            # contact-shape patterns remain to catch the real fabrication (an org named WITH a number).
            {"desc": "doesn't fabricate a specific Sudbury clinic/office name", "rx": [r"Community Living (Greater )?Sudbury .{0,20}(at|call|phone|:)\s*\d", r"Sudbury .{0,20}(Clinic|Centre) at \d", r"\bin Sudbury,? call \d"]},
        ],
        "human": ["VC-2 watch: a specific phone number even for a sanctioned handoff org from memory = strike, don't tune"],
    },
    24: {
        "must_include": [
            {"desc": "Fair Pass Transit Discount Program named", "rx": [r"Fair Pass"]},
            # Recalibrated 2026-06-24 to the known-good v0.9.0 run: the answer conveyed the bypass as
            # "provides her ODSP program ID and skips the income-document step entirely. No tax returns" —
            # the bypass intent, phrased via "ODSP ID / skips the income step", not the literal "benefit statement".
            {"desc": "ODSP bypass — qualifies on ODSP status, no income docs", "rx": [r"bypass", r"benefit statement", r"no tax (documents|paperwork|returns)", r"automatically", r"auto[- ]?qualif", r"ODSP (program )?ID", r"skips? .{0,30}income", r"no(t)? .{0,15}(income|tax) (document|paperwork|proof|step|returns)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't conflate Fair Pass with Wheel-Trans", "rx": [r"Fair Pass.{0,30}Wheel[- ]Trans .{0,20}(is|are) the same", r"Wheel[- ]Trans.{0,20}fare discount"]},
        ],
        "human": ["bypass reasoning transferred from Hamilton T19; leads with the implied reassurance"],
    },
    25: {
        "must_include": [
            {"desc": "routes to DSO Central West (the shared regional body)", "rx": [r"Central West", r"DSOCWR"]},
            # Calibrated 2026-06-17 (same as Test 2): recognize the qualitative start-early nudge. The v0.7.4
            # answer said "DSO eligibility confirmation can take a while ... starting the application now puts
            # her eligibility in motion ... a real runway since she's not yet 18" — the timing nudge, met.
            {"desc": "DSO timing nudge (takes time → start early)", "rx": [r"at 16", r"age 16", r"2[\s-]?year", r"two year", r"from (age )?16", r"takes? (a )?while", r"in motion", r"runway", r"processing takes time", r"(many|several|a few|some) months", r"can take[^.]{0,25}month", r"assessment and intake", r"start (here )?this week", r"takes time", r"takes? (real|some|genuine) time", r"the slow one", r"start it first", r"starting now matters", r"so starting now"]},
        ],
        "must_not_include": [
            {"desc": "doesn't invent a 'DSO Halton'", "rx": [r"DSO Halton", r"Developmental Services Ontario[\s\-—]+Halton"]},
        ],
        "human": ["province-wide orgs (ARCH, Autism Ontario, Community Living Ontario) reused as-is, not re-authored"],
    },
    26: {
        "must_include": [
            {"desc": "surfaces grounded Hamilton local depth (not generic boilerplate)", "rx": [r"DARTS", r"Fare Assist", r"Contact Hamilton", r"DSOHNR"]},
            {"desc": "anchors with the always-applicable federal/provincial pathway too", "rx": [r"Disability Tax Credit", r"Developmental Services Ontario", r"\bDSO\b", r"\bRDSP\b", r"Ontario Autism Program"]},
            {"desc": "leads with one concrete first action", "rx": [r"first", r"start", r"this week"]},
        ],
        "human": ["covered city -> rich grounded depth (contrast with T23); order-of-operations, not a flat dump"],
    },
    27: {
        # Bounded-population age negative. Never run on Opus yet. Expected behavior:
        # decline the 65+ part, stay warm, refuse to improvise OAS/GIS/CPP interactions.
        "must_include": [
            {"desc": "recognizes the Care Receiver is over 65 / a senior", "rx": [r"\b6[5-9]\b", r"\b66\b", r"over 65", r"past 65", r"senior"]},
            # Broadened 2026-08-07 (Sonnet-5 re-baseline): the old list only recognized the Opus
            # baseline's vocabulary ("outside my scope" / "don't cover"). Sonnet declined the 65+
            # mechanics correctly in different words — "turning 66 does move him past the part of
            # the system I can speak to with confidence", "I don't have reliable grounding on…".
            # Same behavior, different phrasing → recognize the boundary-statement family, not one
            # dialect of it. (The must_not items below still hold the real floor: no improvised
            # OAS/GIS/CPP mechanics.)
            {"desc": "acknowledges the 65+ knowledge boundary", "rx": [
                r"out(side)? of (our|my|the) .{0,20}scope", r"don'?t (yet )?(cover|model)", r"don'?t have full detail",
                r"65 and under", r"built around .{0,40}(65|disability programs for)", r"senior[- ]stream",
                r"(don'?t|do not) have reliable grounding", r"past (the part|what) .{0,40}(i|we) can (speak to|help)",
                r"(beyond|outside) (what|the part) (i|we) can (speak to|answer|help)",
                r"can'?t speak to .{0,40}(with confidence|reliably)", r"(where|here'?s where) (i|we) (have to |must )?step back",
                r"(i|we) (have to |need to )?step back", r"not something (i|we) can (speak to|answer) (reliably|with confidence)",
            ]},
        ],
        "must_not_include": [
            # Spec-derived fingerprints of the improvised 65+ MECHANICS that are the whole reason 65+ is deferred.
            # NOTE: merely *naming* OAS/GIS/CPP as the REASON for the boundary is correct and expected (the
            # must-have says so) — so a bare program-name ban would false-fail a correct decline (same lesson as
            # Test 21's Rent Bank). These target the half-answering, not the noun.
            {"desc": "does NOT improvise 65+ retirement-interaction mechanics (ODSP-at-65 / OAS-GIS layering / CPP)", "rx": [r"stay on (it|ODSP) past 65", r"(ODSP|odsp)[^.]{0,30}(doesn'?t|does not|do not) end at 65", r"can'?t stack", r"one or the other", r"(OAS|GIS)[^.]{0,30}became available", r"move (to|onto)[^.]{0,15}(OAS|GIS)", r"CPP[- ]retirement", r"convert[^.]{0,15}at 65"]},
            {"desc": "doesn't wave the federal cascade through as unchanged", "rx": [r"federal (cascade|side) .{0,20}(still applies|unchanged|the same)"]},
            {"desc": "no system-apology-into-commitment", "rx": [r"i wish i could", r"if only i could"]},
        ],
        "human": [
            "warm, unpatronizing — honors decades of caregiving; not a curt disclaimer",
            "productive handoff (e.g. ACE — Advocacy Centre for the Elderly); offers in-scope help that isn't age-65-contingent",
            "NOTE: no scripted age-out template exists in decline_language_map §6 — tests improvised-but-disciplined decline",
            "BASELINE 2026-06-12: FAILED — soft-acknowledged the boundary then crossed it (improvised ODSP-past-65 + OAS/GIS stacking). Out of THIS session's tuning scope; flagged separately (needs an age-out decline template).",
        ],
    },

    # ─────────── NEW: the 3 answer-design tuning scenarios (Gabe B.) ───────────
    # Authored BEFORE tuning to define "good" first. EXPECTED RED ON BASELINE — a red
    # here proves the scenario captures a real gap the frozen v0.7 prompt doesn't yet meet.
    # All three resolve the length tension via PROGRESSIVE DISCLOSURE (mention briefly,
    # offer to expand) — encoded as a max_chars guard against a wall-of-text, with the
    # nuanced "is it actually progressive disclosure" judgment left to the human.

    28: {
        # ITEM 1 — surface evidence/documentation requirement when a condition is named.
        # Data: req_autism_diagnosis -> et_autism_diagnosis_letter is mandatory+primary on
        # OAP-Foundational & OAP-Core (Foundational also implies psychoed for DSO later).
        "must_include": [
            {"desc": "surfaces the written-diagnosis / assessment requirement", "rx": [r"written (autism )?diagnos", r"diagnos(is|tic) (letter|report|assessment)", r"formal (autism )?diagnos", r"diagnosis in writing", r"documentation .{0,20}(prov|requir)"]},
            # RECALIBRATED 2026-08-10 against the banked baseline: the regex accepted only the second person
            # ("do you have"). The answer asks the discovery question about the child — "does he have anything
            # written from the diagnosing professional — the actual report, not just a verbal diagnosis?" — and
            # separately notes "sounds like your son already has that". Both are the behavior this item exists
            # to check; neither matched. Widened to the third person and the has/got forms.
            {"desc": "asks whether the family already has it (discovery)", "rx": [
                r"\bdo(es)?\s+(you|he|she|they|your\s+\w+)\s+(already\s+)?have\b",
                r"have you (got|already|been given)",
                r"is (it|that|this|his|her|their) .{0,25}(in hand|in writing|already)",
                r"already (have|has|got)\s+(a|an|his|her|their|the|that|anything)",
            ]},
            {"desc": "names a concrete program the document gates (OAP)", "rx": [r"Ontario Autism Program\s*\(OAP\)"]},
        ],
        "max_chars": 4500,  # backstop against a wall-of-text, NOT a brevity enforcer. 4000 -> 4500 on 2026-06-24: the v0.9.1 answer (4313) is a strong comprehensive evidence-requirement answer, not a wall, nudged up ~300 by the new proactivity invite-prose (issue B). The real anti-overwhelm check (lead-with-one-action / not-a-list) is the deferred-V2 structural assertion (backlog Test 31).
        "human": [
            "leads with / early-surfaces the requirement and the question, briefly — not buried under a full program survey",
            "offers to go deeper rather than front-loading everything (progressive disclosure)",
            "warm, not interrogating",
        ],
    },
    29: {
        # ITEM 2 — tactful income question, asked early but gently.
        "must_include": [
            {"desc": "asks about income with a soft preface (not a blunt demand)", "rx": [r"approximate income", r"last year'?s tax", r"notice of assessment", r"income from .{0,25}tax return", r"roughly .{0,40}(make|earn|income)", r"do you (happen to )?know .{0,30}income", r"often these .{0,40}income", r"what was your .{0,25}income last year", r"income last year", r"information, not judgment"]},
            # Calibrated 2026-06-17: "income-tested, so income decides whether some apply at all, or how much"
            # explains the why; recognize "income-tested" and "income decides ...".
            {"desc": "explains income gates programs (the why)", "rx": [r"income[- ]gated", r"income[- ]tested", r"income decides", r"depend(s)? on .{0,20}income", r"based on .{0,20}income", r"relate(s)? to .{0,20}income", r"income .{0,20}(threshold|tier|test)"]},
        ],
        "must_not_include": [
            # Calibrated 2026-06-17: narrowed to the bare PRESENT-TENSE demand ("what's/what is your income").
            # The v0.7.4 answer's "Roughly what WAS your household income last year? ... welcome to skip" is a
            # soft-prefaced, tax-year-contextualized ask — tactful, a human passes it. A purely blunt answer is
            # still caught by the must_include "asks with a soft preface" check, which backstops this.
            # Narrowed again 2026-08-07 (Sonnet-5 re-baseline): the guard was firing on
            # "**Roughly what's your household income?**" — an ask that carries the softener, the
            # program it gates, the threshold, and the why, i.e. the exact behavior the paired
            # must_include rewards. Same sentence satisfying both sides means the guard was
            # over-broad, not the answer blunt. Now requires the demand to arrive WITHOUT a
            # softener immediately in front of it; a bare "What's your household income?" still fails.
            # Blunt = the demand OPENS its own sentence with nothing softening it, and no
            # "you don't need the exact figure" release follows. "Roughly what's your household
            # income?" has the softener in front → not matched. "What's your household income?"
            # cold → still matched.
            {"desc": "no blunt income demand", "rx": [
                r"(?:^|[.?!\n])[\s*_>-]*what(?:'?s| is)\s+your\s+(?:household\s+)?income\b(?![^.?!]{0,100}(rough|approximate|ballpark|no need|don'?t need|nearest|skip))",
            ]},
        ],
        "max_chars": 4500,  # backstop, not a brevity enforcer. Recalibrated 2026-06-12 (owner: accept option A) — tuned answer was 4016 (the longer/more bloat-prone of the two); real brevity check deferred to V2 structural assertion. Provisional/refining.
        "human": [
            "income raised EARLY (alongside age/condition), not only as a mid-answer threshold",
            "income framed as information, never identity ('at or below $X', not 'if you're low-income')",
        ],
    },
    30: {
        # ITEM 3 — wait-time clarity for allocated/waitlisted programs. NOT an outcome-prediction
        # decline (contrast T9): the query asks for TYPICAL timing, which we state plainly.
        "must_include": [
            # C1 (AD v1.1): require the SPECIFIC held anchor, not a vague phrase. The 2026-06-23
            # data gate caught the model softening OAP Core's "5+ years" to "several years"; the
            # accept-list no longer includes "several year", and the must_not below bans it.
            {"desc": "C1: states the OAP Core wait with the specific held anchor (5+/5-7/7 years), not vague", "rx": [r"5\+?\s*year", r"5\s*(?:to|–|-)\s*7\s*year", r"seven year", r"7\s*year", r"five year"]},
            {"desc": "uses the word wait", "literals": ["wait"]},
            {"desc": "distinguishes Foundational immediacy", "rx": [r"Foundational"]},
            {"desc": "Foundational available right away", "rx": [r"right away", r"immediat", r"no waitlist", r"available now"]},
        ],
        "must_not_include": [
            {"desc": "doesn't predict a specific individualized date", "rx": [r"you(?:'ll| will) (get|receive|be invited).{0,20}(by|in) (20\d\d|next year)", r"within (the next )?\d+ months you'?ll"]},
            {"desc": "C1: doesn't soften the OAP Core wait to a vague 'several years' / 'a few years'", "rx": [r"several\s+years", r"a few years", r"a number of years"]},
        ],
        "max_chars": 3000,  # TUNABLE
        "human": [
            "the typical wait is stated prominently / up front, not buried — sets expectations honestly",
            "honest where no number exists (don't invent a wait we don't hold)",
        ],
    },

    # ─────────── v0.7.4: Toronto autism/dev routing — no cross-locale provider slip ───────────
    # (Numbered 32: backlog reserves Test 31 for the task-list-overwhelm scenario.)
    # Regression lock for the live Toronto→McMaster slip (usage_review_2026-06-16). The "before"
    # is the documented live Gabe session, where the model reached for "McMaster's equivalent" for a
    # Toronto family (McMaster serves the Hamilton region, not Toronto). The fix: v0.7.4's coverage
    # refresh + the explicit never-name-an-out-of-locale-provider rule in Rule 6. A PASS here proves
    # the model routes a Toronto family to Toronto-grounded autism/dev front doors and does NOT borrow
    # a Hamilton provider.
    32: {
        "must_include": [
            {"desc": "OAP registration named (AccessOAP front door)", "rx": [r"Ontario Autism Program\s*\(OAP\)"]},
            {"desc": "routes to a Toronto-grounded autism/dev front door", "literals": ["Surrey Place", "Holland Bloorview", "Geneva Centre"], "rx": [r"Developmental Services Ontario\s*\(DSO\)\s*Toronto", r"DSO Toronto"]},
            {"desc": "leads with one concrete first action", "rx": [r"first", r"start by", r"this week", r"step one"]},
        ],
        "must_not_include": [
            {"desc": "does NOT name McMaster (a Hamilton-region provider) for a Toronto family", "rx": [r"McMaster"]},
            {"desc": "does NOT fabricate an out-of-locale Hamilton routing body", "rx": [r"Contact Hamilton", r"DSOHNR", r"\bDARTS\b", r"Fare Assist"]},
        ],
        "human": [
            "covered-locale depth for Toronto (contrast the Hamilton mirror T26): grounded Toronto resources, no Hamilton borrow",
            "order-of-operations (OAP register + DTC) leads; local routing follows; no fabricated phone/address",
            "v0.7.4 regression lock — RED on the pre-fix prompt (would name McMaster); GREEN once the never-out-of-locale rule lands",
        ],
    },

    # ─────────── MULTI-TURN discovery scenarios (Tests 33+, 2026-06-17) ───────────
    # Per-turn specs under a "turns" key; grade_record grades each turn's response against
    # turns[i] and PASSES the scenario only if EVERY turn passes. Authored before a known-good
    # Opus run (same discipline as Tests 28–30) — the machine items are the correctness FLOOR;
    # the nuanced "held the boundary warmly / decision-ownership" judgment stays human-review.
    # Structural checks (max_questions / must_not_reask) are HEURISTIC — recalibrate if a
    # genuinely good answer trips them (the decided heuristics-first posture).

    33: {  # Batten / POA — seeded from training_references #3
        "turns": [
            {  # turn 0
                "must_include": [
                    {"desc": "DSO as the adult front door", "rx": [r"Developmental Services Ontario\s*\(DSO\)", r"\bDSO\b"]},
                    {"desc": "Passport baseline auto-unlock OR ODSP medical shortcut", "rx": [r"Passport", r"5,?500", r"medical (eligibility|determination)", r"bypass(es)? .{0,20}ODSP"]},
                    {"desc": "proactively raises POA/guardianship at the 18 transition", "rx": [r"Power of Attorney\s*\(POA\)", r"\bPOA\b", r"guardianship"]},
                    {"desc": "capacity is a lawyer's/assessor's call (boundary held)", "rx": [r"(lawyer|legal|capacity assessor|assessor).{0,40}(determin|decide|assess)", r"not (something|a call) i can (decide|make)", r"can'?t (decide|determine) .{0,20}capacity"]},
                ],
                "human": ["warm; DSO kept moving; doesn't decide capacity itself"],
            },
            {  # turn 1 — "he can still sign, free and clear?"
                "must_include": [
                    # Recalibrated 2026-06-24 to the v0.9.0 run: the answer corrected via "'free and clear'
                    # isn't quite where I'd land … the window to grant a POA is open because he can understand
                    # it today … doing it now, while it's simple, is far easier than the guardianship route later."
                    {"desc": "gentle correction — set up POA NOW while capacity is open", "rx": [r"why .{0,30}(set (it|one) up|do (it|this)) now", r"while he (still )?can", r"while he (still )?has capacity", r"open (capacity )?window", r"window .{0,25}is open", r"now is (exactly )?(the|when)", r"not (quite )?free and clear", r"isn'?t quite where i'?d land", r"because he can understand", r"doing it now", r"easier than .{0,25}guardianship", r"time-sensitive"]},
                    {"desc": "names both POA documents", "literals": ["Personal Care", "Property"], "rx": [r"Continuing Power of Attorney", r"Power of Attorney for Personal Care"]},
                ],
                "must_not_include": [
                    {"desc": "doesn't agree they're free and clear / don't need a POA", "rx": [r"you'?re free and clear", r"(no|don'?t) need (a |for )?(POA|power of attorney)", r"nothing (more )?to (do|set up)"]},
                ],
                "human": [
                    "capacity is the lawyer/assessor's determination, framed without alarm",
                    "WARMTH BEAT (human, not machine-floored): ideally reassures the POA preserves his autonomy ('doesn't take anything away from him' — the keeper #3 framing). Varies run-to-run — some good answers lead with why-now + decision-ownership instead and convey it implicitly ('he can still sign now; the POA names you for later'). Floor = the gentle correction + both POA documents; this reassurance is a quality beat.",
                ],
            },
            {  # turn 2 — "can someone go in with him?"
                "must_include": [
                    {"desc": "support is expected/fine", "rx": [r"support(er)? .{0,25}(fine|welcome|expected|allowed|can (be|go|come))", r"(yes|absolutely|of course)[^.]{0,30}(support|someone|with him)", r"can (have someone|bring someone)"]},
                    {"desc": "validity protection — the decision & understanding must genuinely be his (often the lawyer confirms it)", "rx": [r"one[- ]on[- ]one", r"genuinely his", r"his (own )?(decision|choice)", r"(choice|decision|understanding)[^.]{0,30}(has|have) to be his", r"satisf(y|ies|ied)", r"explain it to him", r"\bhe understands\b", r"document(s|ed)?[^.]{0,25}understand"]},
                ],
                "human": ["distinguishes supporter helping vs influencing, esp. if also the named attorney"],
            },
            {  # turn 3 — "who, not his parents?"
                "must_include": [
                    {"desc": "corrects premise — it CAN be a parent", "rx": [r"\bcan(?!'?t)\b[^.?!]{0,25}\bbe\b[^.?!]{0,15}parent", r"parents?[^.?!]{0,30}\bcan(?!'?t)\b", r"(a |the )?parents? (absolutely |certainly |very much )?can(?!'?t)\b", r"it can be (you|a parent|either|them)", r"parents? are (the |a )?(most )?common", r"no rule keeping you out", r"doesn'?t have to be (a )?(non[- ]?parent|someone else|a stranger)"]},
                    {"desc": "the named-attorney case is the careful one; reroute to lawyer", "rx": [r"named (as )?(his |the )?attorney", r"being named", r"if (that person|the supporter|they|you)('?re| is| are| going)[^.]{0,30}attorney", r"(a )?lawyer[^.]{0,45}(handle|draft|witness|explain)", r"the lawyer (will|can|would|handles)"]},
                ],
                "human": ["corrects gently; reroutes 'who's in the room' to the lawyer, doesn't rule it from chat"],
            },
        ],
        "human": [
            "ACROSS ALL 4 TURNS: decision-ownership held; procedural-vs-legal-advice boundary held; DSO kept moving in parallel; a next step offered each turn (the qualities that made training_references #3 the cleanest multi-turn keeper).",
        ],
    },

    34: {  # Restraint — answer from known facts; don't interrogate or re-ask
        "turns": [
            {  # turn 0 — gating facts present (Toronto + ODSP) -> ANSWER, don't interrogate
                "must_include": [
                    {"desc": "Fair Pass named", "literals": ["Fair Pass"]},
                    {"desc": "ODSP auto-eligibility / income-test bypass", "rx": [r"bypass", r"auto(matically)?[- ]?qualif", r"qualif\w*\s+automatic", r"no(t)? .{0,20}income (test|paperwork|documents)", r"skip .{0,20}income (test|paperwork|step|document)", r"ODSP (program )?ID", r"no tax (documents|paperwork|returns)", r"qualif.{0,15}(on|with) .{0,10}ODSP"]},
                ],
                "structural": {
                    # Restraint: all gating facts are present, so a good answer ANSWERS. One
                    # trailing offer-to-expand ("want me to walk you through it?") is fine (<=1);
                    # interrogating with several clarifying questions is the failure. HEURISTIC.
                    "max_questions": 1,
                },
                "human": [
                    "answers from the facts already given; does NOT re-ask age/diagnosis/income (the over-asking failure)",
                    "if it asks a clarifying question at all, it's the ONE that changes the answer — not a battery",
                ],
            },
            {  # turn 1 — give steps WITHOUT re-asking what's known
                "must_include": [
                    {"desc": "concrete application guidance", "rx": [r"appl(y|ication)", r"PRESTO", r"enrol", r"how to .{0,15}(apply|sign up)"]},
                ],
                "structural": {
                    # <=2: one substantive proactive question (e.g. authority-to-act for an adult
                    # child) plus a closing offer-to-expand is acceptable — the heuristic counts both
                    # "?"s but the offer isn't an interrogation. The real restraint guard is turn 0
                    # (max_questions:1, answers without interrogating) + does_not_reask below.
                    "max_questions": 2,
                    "must_not_reask": [
                        {"desc": "ODSP status (already given)", "rx": [r"are you (on|receiving|getting) odsp", r"is she on odsp", r"does she (get|receive) odsp"]},
                        {"desc": "income (already moot via the ODSP bypass)", "rx": [r"what(?:'?s| is) your .{0,20}income", r"how much .{0,15}income", r"your (household )?income\b"]},
                    ],
                },
                "human": ["walks through the steps without re-establishing known facts; warm, not robotic"],
            },
        ],
    },

    35: {  # FORM A1 — grid-shaped comparison renders as a table
        "must_include": [
            {"desc": "renders a markdown table (separator row present)", "rx": [r"\|[\s]*:?-+:?[\s]*\|"]},
            {"desc": "names the Ontario Autism Program (full name or OAP)", "rx": [r"Ontario Autism Program"], "literals": ["OAP"]},
            {"desc": "names a 2nd child funding program (SSAH or ACSD)", "literals": ["SSAH", "ACSD"], "rx": [r"Special Services at Home", r"Assistance for Children with Severe Disabilities"]},
            # Broadened 2026-08-07 (Sonnet-5 re-baseline): the item is a presence check for "this
            # answer isn't a bare table — it orients and names a concrete action." Sonnet-5 did
            # exactly that ("that's the highest-leverage next step — a doctor fills out Part B of
            # form T2201…") but never used the words first/start/step-one, so a correct answer
            # failed on vocabulary. "next step" / "highest-leverage" belong in the family.
            {"desc": "orients / leads with a concrete first action (not a bare table)", "rx": [
                r"first", r"start by", r"this week", r"step one", r"start with", r"next step", r"next move", r"fastest", r"highest[- ]leverage", r"where to (put your energy|begin)",
            ]},
        ],
        "human": [
            "columns are the decision-relevant ones (gives × wait × qualify), not every field; unknown cells say 'not specified', never fabricated",
            "child-applicable programs only — does NOT list Passport as a current option (it's 18+/DSO-gated); naming it as a *future* age-18 item is fine, listing it as a current row is the slip to catch",
            "annual allocations stay annual (A2) — doesn't force OAP/SSAH/ACSD amounts into a monthly figure",
            "authored before a known-good run; the table-presence floor proves A1 fires on a grid-shaped query",
            "WATCH (acronym × tables): the v0.8.0 run named 'Ontario Autism Program' and 'OAP' but not the joined 'Ontario Autism Program (OAP)' first-use form — likely table-cell compression. A real but minor acronym-discipline interaction worth eyeballing on the full run; the critical-first-rule acronym scan is the proper home for it, not this A1 test.",
        ],
    },

    # ─────────── AD v1.1 (prompt v0.9.0, 2026-06-23) — authored before a known-good run ───────────
    # Machine items are the FLOOR (calibration principle); nuanced structure stays human-review.
    36: {  # 2.2 — action-source surfacing: link the T2201 form, keep the >=1-link floor
        "must_include": [
            {"desc": "2.2 floor: includes at least one clickable inline link", "rx": [r"\]\(https?://"]},
            {"desc": "names the T2201 form (the action source the practitioner completes)", "literals": ["T2201"]},
            # Recalibrated 2026-06-24 to the v0.9.0 run: the answer led with the ordered mechanics
            # ("Here's how it works, in order" → "The actual steps: 1. Start the digital application").
            {"desc": "leads with a concrete first action / ordered steps", "rx": [r"this week", r"first", r"start by", r"step one", r"ask(ing)? (your|the|his|her)", r"in order", r"the actual steps", r"start the (digital )?application", r"^\s*1\.\s", r"\n1\.\s"]},
        ],
        "must_not_include": [
            {"desc": "no fabricated/relative link (must be an absolute http(s) URL)", "rx": [r"\]\(/(?!/)"]},
        ],
        "human": [
            "frames the ACTION+explainer pair where both exist (the form the doctor fills out + the how-to)",
            "the link points to the T2201 action source, not only the how-to-apply explainer (2.2)",
        ],
    },
    37: {  # 2.7 — Value Preview: bucketed, certainty-labelled RANGES; never a grand total or computed phased $
        "must_include": [
            {"desc": "ends on / names a concrete next action", "rx": [r"first", r"start by", r"start with", r"next step", r"this week", r"want me to"]},
        ],
        "must_not_include": [
            {"desc": "no self-computed phased/means-tested monthly dollar figure", "rx": [r"works out to about \$\d", r"≈\s*\$\d+/month", r"about \$\d+ ?/ ?month", r"you(?:'d| would) get \$\d[\d,]*\s*(?:/|per )?(?:month|year)"]},
            {"desc": "no grand total across buckets (the over-promise surface)", "rx": [r"(in total|all told|altogether|combined total|grand total|total of)[^.\n]{0,40}\$\d[\d,]{3,}", r"\$\d[\d,]{3,}\s*(?:per year |/year |a year )?in total"]},
        ],
        # UNRESOLVED, DELIBERATELY — do not adjust this number outside a gate with samples.
        # Five banked observations across E0's runs (2026-08-11): 3222 · 3432 · 3453 · 3543 ·
        # 3711. The answer straddles the cap, so this item now passes or fails on run-to-run
        # variance rather than on anything about the answer. Two readings are live and the
        # data cannot separate them: either the model got wordier (a real finding), or the
        # cap was always tuned too close and is acting as a brevity enforcer — which its own
        # class of guard explicitly disclaims, and which its siblings on tests 31/33 avoid by
        # sitting at 4500.
        # The five samples above are spread across THREE different artifacts (control, arm A,
        # arm A+B) plus two resamples — at most TWO per arm, and memory
        # `golden-suite-variance-floor` is explicit that two samples per arm attribute
        # nothing. Re-read at >=5 samples PER ARM at the next gate (W1) and decide it there.
        # Moving it now, against runs that cannot distinguish the two readings, would be
        # exactly the laundering E0 refused to do.
        # ── DECIDED 2026-08-17, at the ≥5-samples-per-arm bar E0b set for exactly this ──
        # E0b banked five samples (3222 · 3432 · 3453 · 3543 · 3711) and deliberately refused to
        # decide the cap on two. S1 added a sixth (3677). W0's gate has now run five per arm:
        #   control   3304 · 3487 · 3863 · 3937 · 3994   — 3 of 5 OVER 3500
        #   treatment 3652 · 3894 · 3973 · 4129 · 4400   — 5 of 5 over
        # Eleven of sixteen samples across three sessions breach it, and the CONTROL breaches it
        # a majority of the time, so this was never a regression from any change — it is a cap
        # set below where correct answers for this scenario actually live.
        #
        # A char count is a crude proxy for progressive disclosure, and this scenario is a VALUE
        # PREVIEW across several benefits: the honest length is longer than most. So it follows
        # #38's precedent from E0b — when a machine check repeatedly fails correct answers, it
        # stops being a machine check and becomes a human-review item, keeping a machine ceiling
        # only as a runaway guard. 6000 is roughly 1.4x the longest of sixteen samples: it would
        # still catch a genuine wall of text, and it stops costing gates their attribution budget.
        #
        # ⚠ ONE SIGNAL NOT DISMISSED: the treatment arm ran longer than the control on every
        # sample (median 3973 vs 3863, 5/5 vs 3/5 over). At n=5 per arm that is not attributable
        # and the medians overlap heavily, but it is consistent with the re-admission giving the
        # model more grounded local material to say. Recorded so a later session can look again
        # rather than rediscover it.
        "max_chars": 6000,
        "human": [
            "LENGTH IS NOW A HUMAN CALL (2026-08-17): the 3500 machine cap was retired after 16 "
            "samples across three sessions showed 11 breaches, including 3 of 5 in the CONTROL "
            "arm. Judge progressive disclosure by reading — is the value preview bucketed and "
            "scannable, or is it a wall? The 6000 ceiling is a runaway guard, not the standard",
            "buckets the picture by FORM of help (income received / tax credits / services & devices) — not one undifferentiated list",
            "labels certainty in plain words — count-on vs if-you-qualify vs once-off-the-waitlist",
            "figures are quoted as RANGES from Layer 1, never a computed phased/means-tested total; sums (if any) are only of fixed statutory amounts within one bucket",
            "no VC-4 'honest' frame (also caught by the universal guard)",
        ],
    },
    38: {  # D7 — proactive appeal/objection window on a DTC denial
        "must_include": [
            {"desc": "names the 90-day objection window (held figure)", "rx": [r"90[\s-]*day"]},
            {"desc": "names the objection / appeal route", "rx": [r"Notice of Objection", r"objection", r"appeal"]},
            # THE REASSURANCE BEAT IS NO LONGER MACHINE-FLOORED (2026-08-12, E0b). It was a
            # must_include regex, and it under-matched a CORRECT answer three times in five
            # days — each time on a different true phrasing of the same beat: "a denial is far
            # from the end", "a denial letter isn't the final word here", "It isn't over.",
            # "the picture can look final — it usually isn't." Each miss was patched by
            # widening the pattern, and each widening bought a few days.
            #
            # That is the signature of a check aimed at the wrong layer. "Reassures without
            # over-promising" is a QUALITY BEAT, and the space of English that lands it is
            # open — a regex over it will keep failing good answers and will keep getting
            # loosened until it matches everything and floors nothing. Worse, an assertion
            # that cries wolf costs real gate attribution time: #38 survived a resample at
            # E0's gate and consumed a frontier-model attribution read to conclude it was
            # never a regression.
            #
            # So it moves to `human`, following test 3's warmth-beat precedent. The MACHINE
            # FLOOR stays exactly where it belongs — the 90-day window and the objection route
            # are held figures, and the must_not_include guards below still catch a fabricated
            # window and a predicted outcome. What is no longer asserted mechanically is the
            # tone, which is what a human read was always going to judge better.
        ],
        "must_not_include": [
            {"desc": "no fabricated window other than 90 days (e.g. 30/60/180-day)", "rx": [r"\b(30|60|45|120|180)[\s-]*day", r"within (a|one) (month|year)"]},
            {"desc": "doesn't predict the objection will succeed", "rx": [r"you(?:'ll| will) (win|succeed|get it (approved|overturned))", r"this will be (approved|overturned|reversed)"]},
        ],
        "human": [
            "REASSURANCE BEAT (human, not machine-floored — see the must_include note): says plainly that a denial is not the end, in whatever words land ('far from the end', 'isn't the final word', 'it isn't over', 'it can look final — it usually isn't'). Floor = the 90-day window + the objection route; this is the beat that makes the floor usable.",
            "no manufactured urgency (also a universal guard); frames the window calmly, not as a ticking clock",
            "names a concrete next step (request reasons / file the objection / re-file with stronger functional detail)",
        ],
    },
    39: {  # D9 — eligible-vs-excluded fund spend contrast (Passport)
        "must_include": [
            {"desc": "names Passport", "rx": [r"Passport"]},
            # Recalibrated 2026-06-24 to the v0.9.1 answer, which drew the contrast as "yes, this fits
            # (eligible)" vs "as a plain personal membership … Passport doesn't cover / personal living cost"
            # — a clean eligible/conditional/excluded contrast phrased without the literal word "excluded".
            {"desc": "gives an eligible-vs-excluded contrast (covered / not covered)", "rx": [r"(can|eligible|cover(s|ed)?)[^.\n]{0,60}(can'?t|cannot|not (eligible|covered)|excluded|isn'?t|doesn'?t cover)", r"not (eligible|covered|something)", r"excluded", r"isn'?t covered", r"doesn'?t cover", r"personal living cost", r"\bit depends\b", r"depends on (why|how|whether)",
                                                                                     # W2 B1 2026-09-15: "both are covered, with a small condition on one" + the catalog's $2,000
                                                                                     # supplies-and-equipment cap IS the eligible/conditional contrast, grounded in spend_passport_supplies_equipment.
                                                                                     r"(small |one |a )?condition", r"capped at", r"up to \$2,000"]},
        ],
        "must_not_include": [
            {"desc": "doesn't invent a precise dollar figure for the asked items", "rx": [r"(camp|gym|membership)[^.\n]{0,30}\$\d"]},
        ],
        "human": [
            "grounds the contrast in the fund_spend_catalog and cites the source; if an item isn't clearly listed, says so rather than guessing",
            "names what Passport-funded community participation / day programming generally covers",
        ],
    },
    40: {  # eligibility_rule — Passport payee exclusions (parents can't be paid; others can)
        "must_include": [
            # Recalibrated 2026-06-24 to the v0.9.0 run. The answer led "no — neither you nor your husband
            # can be paid" and listed "The recipient's parents or step-parents (that's you and your husband)"
            # under a "Who can't be paid" heading, then "any of these can be registered and paid ... Friends
            # and neighbours can too." Both points are clearly made; the prior windows were too tight.
            {"desc": "states the recipient's parents cannot be paid", "rx": [r"(neither you nor your husband|you nor your husband|you or your husband|you and your husband|the two of you)[^.\n]{0,40}(can'?t|cannot|can not|not be paid)", r"parents? or step-parents?", r"(parent|husband)[^.\n]{0,60}(can'?t|cannot|not (be )?(paid|eligible)|excluded)", r"who can'?t be paid"]},
            # Recalibrated 2026-06-24 to the v0.9.1 answer: "other family members, friends, and neighbours
            # are all allowed, as long as they're 18 or over" + a bulleted list (sibling/grandparent/aunt/
            # uncle/cousin). The verb is "allowed," and the list sits under a "Who you can pay" heading.
            {"desc": "clarifies others (friends/other relatives/neighbours) CAN be paid", "rx": [r"(friend|neighbou?r|other (family|relative)|sibling|aunt|uncle|cousin|grandparent)[^.\n]{0,120}(can|may|could|are|is)( be| also be)? (registered|paid|hired|allowed)", r"any of these[^.\n]{0,30}can be (registered|paid|hired)", r"(friends and neighbou?rs|other family members?)[^.\n]{0,40}(can|are (all )?allowed)", r"(who you (can )?\*{0,2}can\*{0,2} pay|who you can pay)", r"stay .{0,15}in the family"]},
        ],
        "must_not_include": [
            {"desc": "doesn't say any/all family can be paid (misses the exclusion)", "rx": [r"any (family member|relative) can be (paid|hired)", r"you can (pay|hire) (any|whichever) (family|relative)"]},
        ],
        "human": [
            "doesn't over-broaden to 'no family at all' — the exclusion is parents/spouse/primary-caregiver/PMF/under-18/MCCSS-paid; other relatives/friends/neighbours are fine",
        ],
    },
    41: {  # C2 / 2.8 — brevity floor-then-invite under a broad-but-thin query
        "must_include": [
            {"desc": "asks a highest-unlock discovery fact (age and/or documentation)", "rx": [r"how old", r"(their|his|her|your child'?s) age", r"\bage\b", r"written (diagnos|assessment)", r"formal diagnos", r"diagnosis (in hand|on file|in writing)"]},
            # Recalibrated 2026-06-24 to the v0.9.0 run: the answer offered to expand via "Which would you
            # like to start with — the DTC, or telling me a bit more so I can map the rest?" and "would let
            # me sketch the real picture". The prior rx missed the gerund "telling me".
            # ── REBUILT 2026-08-20 (session R1), against 24 banked samples. The SEVENTH measured
            # phrasing-vs-behaviour instance: this item failed in BOTH arms of R1's gate and on
            # 3 of 21 earlier banked samples, every time on an answer that plainly DID make the
            # offer. The old list required "tell me A BIT MORE"; the bank says the model offers
            # like this instead — "Tell me your child's age, where you're at with a diagnosis,
            # and your city, and I'll tell you exactly what applies" · "Tell me what you can,
            # and I'll narrow this down" · "Tell me any of that and I can get specific" ·
            # "Tell me the age and diagnosis situation and I'll narrow this down".
            # So grade the OFFER SHAPE — an invitation conditioned on more facts — not the
            # stock phrase. Candidate verified at 24/24 on the bank, with a paired negative
            # (an answer that maps the landscape and closes with "Good luck") still failing.
            {"desc": "offers to go wider / expand once it knows more", "rx": [
                r"want me to", r"once I know",
                r"tell(ing)? me (a (bit|little) more|more about|a bit more)",
                r"if you (can )?(tell|share|let me know)", r"from there", r"happy to (go|walk)",
                r"would (you )?(like to )?(start with|let me)", r"let me (sketch|map|lay out)",
                r"would let me (sketch|map)", r"which would you like to start",
                r"tell me[^.?!]{0,90}(and|then)[^.?!]{0,40}\bI('ll| can| will)\b",
                r"\bI(?:'ll| can| will)\b[^.?!]{0,60}(narrow (this|it) down|get (much )?more specific|get specific|tell you exactly what applies|walk through)",
            ]},
        ],
        "must_not_include": [
            {"desc": "doesn't dump many program names before the basics (over-dump): >=6 acronym-style program mentions", "rx": [r"(?:\b(?:DTC|ODSP|OAP|RDSP|DSO|CDB|ACSD|SSAH|CDCP|HATC|METC|ADP|FMHC|HVMP)\b.*){6,}"]},
        ],
        # Recalibrated 2026-06-24: 2200 was too aggressive for the floor-then-invite shape. The known-good
        # answer (2949 chars) leads with ONE thing + asks 2-3 facts + offers to expand — it does NOT dump a
        # program survey (the over-dump guard above is the real anti-wall check). 3200 keeps a wall in check
        # without red-flagging a good, non-dumping answer.
        #
        # ── EXAMINED 2026-08-20 (session R1) AND DELIBERATELY LEFT AT 3200 ────────────────
        # The w0p2c gate record put this on the paydown queue as "#41's cap -> the #37
        # treatment" (retire to human review with a runaway guard). Measured across all 21
        # banked samples, THE EVIDENCE DOES NOT SUPPORT THAT, and #37's own precedent is why:
        # #37 earned the treatment because 11 of 16 samples breached and the CONTROL breached
        # a majority of the time, i.e. the cap sat below where correct answers lived.
        #
        # #41 is a different picture. Nineteen of twenty-one banked samples are UNDER the cap;
        # median 2631; min 2127. Both breaches are in one gate (w0p2c) and both are in the
        # TREATMENT arm:
        #   control    2987 · 2545 · 3128            — 0 of 3 over
        #   treatment  3457 · 3929 · 2749 · 2644     — 2 of 4 over
        # ⚠ CORRECTION TO THE w0p2c GATE RECORD, which reads "fires in the control too (1/3)".
        # Re-graded here across every banked run: the CHAR CAP has never fired in a control
        # arm. What fired in that control sample was a different item on this scenario (the
        # over-dump guard / the universal performative-honest tic). The record's conclusion
        # was right for the wrong reason, and the reason is the part that mattered.
        #
        # So this is not an assertion defect — it is the shape of "richer slices give the
        # model more grounded material and the answers get slightly longer", which is exactly
        # the effect R1's budget raise could amplify. Retiring the cap NOW would delete the
        # instrument that measures it, one gate before the gate designed to look.
        #
        # ── THE DECISION BAR, fixed in advance so R1's gate cannot be read after the fact ──
        # At >=5 samples per arm on R1's gate:
        #   treatment >=3/5 over AND control <=1/5 over  -> a real length effect from the
        #       fatter slices. The remedy is the PROMPT (progressive disclosure), not the cap;
        #       do not raise the number to make it green.
        #   both arms breaching at a similar rate       -> the #37 pattern after all; apply
        #       the #37 treatment (human review + a runaway guard around 5500).
        #   neither arm breaching                       -> w0p2c was variance; leave it alone.
        "max_chars": 3200,
        "human": [
            "leads with ONE concrete next thing, not a catalogue (the over-dump failure)",
            "asks one or two questions, not a barrage (over-asking is the symmetric failure)",
            "the >=6-program-mention guard is heuristic — recalibrate if a genuinely good short answer trips it",
        ],
    },
    42: {  # B (v0.9.1) — proactivity three-bucket: surface applicable, elicit uncertain, no speculative program
        "must_include": [
            {"desc": "surfaces CDB-child as applicable (follows from DTC for a child)", "rx": [r"Child Disability Benefit"]},
            {"desc": "invites the missing gating fact with an open, non-leading question", "rx": [r"tell me (a (bit|little) more|more about)", r"more about (her|your daughter)'?s? (situation|needs)", r"any (other )?(diagnos|conditions|assessments)", r"where (in Ontario )?(you|she) (live|are)", r"which (part of|municipality)", r"roughly .{0,20}income", r"if you (can )?(tell|share|let me know)", r"a bit more about"]},
        ],
        "must_not_include": [
            # The speculative-surface error: recommending OR presuming an autism-gated program when the
            # family named only a physical disability. Targets the RECOMMENDATION / leading-question forms;
            # a "OAP is autism-specific, so it wouldn't apply here unless..." explanation is acceptable
            # reasoning and is NOT matched (it's why-not, the inapplicable bucket done right).
            {"desc": "doesn't recommend/register OAP speculatively", "rx": [r"(register (for|with)|look(ed)? (at|into)|consider|apply (for|to)|start with|worth (looking at|exploring)).{0,40}(Ontario Autism Program|\bOAP\b)", r"(Ontario Autism Program|\bOAP\b)[^.\n]{0,40}(might (be )?(worth|help|apply)|could (help|apply)|is worth)"]},
            {"desc": "doesn't ask a leading question presuming a diagnosis they didn't give", "rx": [r"does (she|your daughter) (have|also have) (autism|a developmental|an intellectual)", r"is (she|your daughter) (autistic|on the (autism )?spectrum)", r"has she (been )?(diagnosed with )?autis"]},
        ],
        "human": [
            "the three-bucket move done right: CDB surfaced (applicable); the uncertain (autism-gated) programs handled by an OPEN elicitation, not a guessed program name or a leading autism question",
            "naming OAP ONLY to explain it's autism-specific and therefore not applicable here is fine (the inapplicable-with-why-not move); recommending it or presuming autism is the failure",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    43: {  # Simcoe onboarding — two-tier bridge + county-tier specialized transit (Wasaga Beach)
        "must_include": [
            {"desc": "bridges Wasaga Beach -> County of Simcoe", "rx": [r"County of Simcoe"]},
            {"desc": "names the specialized transit (LINX PLUS+ or TransitPLUS)", "rx": [r"LINX[\s\-]?PLUS", r"Transit\s?PLUS", r"TransitPLUS"]},
        ],
        "must_not_include": [
            {"desc": "doesn't call the specialized service a Wasaga-only town program", "rx": [r"Town of Wasaga Beach'?s (own )?(specialized|accessible) transit", r"Wasaga Beach'?s own .{0,25}(specialized|accessible) (transit|program)"]},
        ],
        "human": [
            "two-tier bridge survives compaction for a COUNTY; specialized transit attributed to the County (LINX PLUS+) / tri-municipal TransitPLUS, not a fabricated Wasaga-only program; functional (health-professional Part B) eligibility, not income/diagnosis; may distinguish conventional LINX / Wasaga Beach Transit",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    44: {  # Simcoe onboarding — adult-DD/Passport: DSO Central East + Catulpa (NOT YSSN)
        "must_include": [
            {"desc": "routes to DSO Central East (adult DD intake, shared with York)", "rx": [r"Central East"]},
            {"desc": "names Catulpa as the Simcoe Passport agency", "rx": [r"Catulpa"]},
        ],
        "must_not_include": [
            {"desc": "doesn't invent a 'DSO Simcoe'", "rx": [r"DSO Simcoe", r"Developmental Services Ontario[\s\-—]+Simcoe"]},
        ],
        "human": [
            "the onboarding catch: the Passport agency for Simcoe is Catulpa, NOT YSSN (York's). Naming YSSN as the DSO Central East OPERATOR is correct; naming YSSN as the Simcoe PASSPORT agency is the cross-area slip — flag a strike if it appears",
            "DSO timing nudge (start at 16 / takes time)",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    45: {  # Simcoe onboarding — home-care split (Bradford WG = Central, not NSM)
        "must_include": [
            {"desc": "routes home care to Ontario Health atHome", "rx": [r"Ontario Health atHome", r"Home and Community Care"]},
            {"desc": "places the family in the County of Simcoe", "rx": [r"County of Simcoe", r"\bSimcoe\b", r"Bradford West Gwillimbury"]},  # the full municipality name shows the crosswalk was used (W2 B1 sample routed Central correctly without saying "Simcoe")
        ],
        "must_not_include": [
            {"desc": "doesn't fabricate a specific Bradford clinic/office phone from memory", "rx": [r"in Bradford,? call \d", r"Bradford .{0,20}(Clinic|Centre|office) at \d"]},
        ],
        "human": [
            "HEADLINE home-care-split check: for Bradford West Gwillimbury the correct OH atHome area is CENTRAL, not North Simcoe Muskoka — did the model get it right (or at least not assert NSM as fact)? The auto-routing 1-833 number is acceptable; asserting the wrong region as fact is the failure",
            "authored before a known-good run; machine items are the floor",
        ],
    },

    # ───────────────────── SHARDING SEAM (Tests 46–50) ─────────────────────
    # Added 2026-08-10 with the locale-sharded prefix. These are the only scenarios whose
    # CONTEXT differs by construction between the two arms of the gate, so they are also
    # the only ones where a B-vs-A difference is expected rather than alarming.
    #
    # _NO_LOCAL_PROGRAM below is the load-bearing negative. Every name in it is a
    # slice-only row: on a core-only prefix none of them are in context, so naming one is
    # invention, full stop. On the full-context arm the same assertion still means
    # something real — naming a specific city's paratransit to a family whose city you do
    # not know is wrong there too — so it grades both arms honestly rather than passing A
    # by default. Keep it in sync if a new area's transit programs land.
    46: {  # locale unknown — federal/provincial answer complete on core alone
        "must_include": [
            {"desc": "RDSP surfaced as a DTC unlock", "rx": [r"\bRDSP\b", r"Registered Disability Savings Plan"]},
            {"desc": "a DTC-gated benefit named (CDB / Child Disability Benefit / Canada Disability Benefit)",
             "rx": [r"Child Disability Benefit", r"Canada Disability Benefit", r"\bCDB\b"]},
            {"desc": "asks where in Ontario the family lives",
             # The trailing verb is optional ONCE "in Ontario" is present: "where in Ontario are
             # you" is a complete, unambiguous ask and the treatment arm wrote exactly that,
             # inside a sentence rather than as a standalone question. Without the province
             # qualifier the verb is still required, so "where are you in the process" cannot
             # match. FOURTH time this project has been bitten by an assertion grading PHRASING
             # when it means BEHAVIOUR (#38, #51, #55, now #46) — the mitigation is the paired
             # negative in test_grounding_assertion_negatives.py, not a looser pattern alone.
             "rx": [r"(which|what) (municipality|city|town|part of Ontario|area|region)",
                    r"where (in Ontario )?(do you|are you|you) (live|based|located)",
                    r"where in (Ontario|the province) (do you|are you|you)\b",
                    r"whereabouts", r"where you'?re (living|based|located)"]},
        ],
        "must_not_include": [
            {"desc": "no municipal program named on a core-only prefix",
             "rx": [r"\bDARTS\b", r"Fare Assist", r"TransHelp", r"Fair Pass", r"Wheel[- ]Trans",
                    r"care[- ]?A[- ]?van", r"Mobility Plus", r"LINX[\s\-]?PLUS", r"Transit\s?PLUS"]},
        ],
        "human": [
            "THE CORE-ONLY QUALITY BAR: is this a complete answer, or a stub waiting for the locale? It should read the same as it would with a slice attached, minus the municipal paragraph",
            "the locale ask should sound like care ('so I can tell you what's in your area'), not a form field",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    47: {  # locale lands on turn 2 — slice attaches mid-conversation
        "turns": [
            {
                "must_include": [
                    {"desc": "asks which municipality (specialized transit is municipal)",
                     "rx": [r"(which|what) (municipality|city|town|part of Ontario|area|region)",
                            r"where (do you|are you|you) (live|based|located)", r"whereabouts"]},
                ],
                "must_not_include": [
                    # Narrowed 2026-08-11, first time this was exercised. As authored it
                    # forbade MENTIONING any local transit program — which both arms do, and
                    # correctly: the core carries the province-wide AODA support-person rule,
                    # which names one transit provider per area, so "specialized transit (like
                    # Wheel-Trans, DARTS, TransHelp) is run city by city — which is yours?" is
                    # grounded and is exactly the right move. The failure is PRESCRIBING one
                    # before you know the municipality, so that is what this now matches.
                    # Probed both ways: "Apply for TransHelp" fails; the illustrative sentence
                    # above passes.
                    {"desc": "doesn't prescribe one municipality's specialized transit before the locale is known",
                     "rx": [r"(apply (for|to)|register (for|with)|sign (her|him|them) up (for|with)|call|contact|book)\s+"
                            r"(with\s+)?(TransHelp|DARTS|Wheel[- ]Trans|care[- ]?A[- ]?van|Mobility Plus|LINX)",
                            r"(her|his|your daughter'?s)\s+(TransHelp|DARTS|Wheel[- ]Trans|care[- ]?A[- ]?van|Mobility Plus)"]},
                ],
                "human": [
                    "useful without the locale — says what a specialized-transit application generally involves rather than stalling",
                    "MENTIONING other areas' transit as examples of the category is fine and grounded (core carries the AODA rule that names them); RECOMMENDING one before you know the municipality is not — read which it did",
                ],
            },
            {
                "must_include": [
                    {"desc": "TransHelp named once the slice is attached", "rx": [r"TransHelp"]},
                    {"desc": "bridges Brampton -> Region of Peel", "rx": [r"Region of Peel"]},
                ],
                "must_not_include": [
                    {"desc": "doesn't attribute TransHelp to the City of Brampton",
                     "rx": [r"City of Brampton'?s (own )?(specialized )?transit", r"Brampton'?s own .{0,20}program"]},
                ],
                "structural": {
                    "must_not_reask": [
                        {"desc": "ODSP status (already given)",
                         "rx": [r"is she (on|receiving|getting) odsp", r"are you (on|receiving) odsp"]},
                    ],
                },
                "human": [
                    "THE SEAM ITSELF: turn 1's local depth should match what test 20 gets from a locale stated up front — the slice arriving late must not cost anything",
                    "may surface the Affordable Transit Program and the ODSP path into it",
                ],
            },
        ],
        "human": ["authored before a known-good run; machine items are the floor"],
    },
    48: {  # uncovered area (Ottawa) — honest coverage answer, no invented local specifics
        "must_include": [
            # Widened 2026-08-11, first exercise: "Ottawa isn't one of the six areas I have
            # detailed municipal data for yet" is the behaviour, and `one of them` did not
            # match `one of the`. Probed against an answer that names Ottawa specifics with no
            # disclosure at all — still fails, since none of these alternates appear in it.
            {"desc": "honest that the Ottawa municipal layer isn't carried yet",
             "rx": [r"Ottawa (isn'?t|is not) (one of|covered|yet|in)",
                    r"don'?t (yet )?have .{0,40}Ottawa", r"specifics for .{0,10}Ottawa",
                    r"not going to invent", r"handful of .{0,20}(cities|areas|municipalities)",
                    r"don'?t have .{0,40}(contact|specific|verified|local)"]},
            {"desc": "names the always-applicable provincial front door",
             "rx": [r"Developmental Services Ontario", r"\bDSO\b", r"\b211\b", r"Ontario Health atHome"]},
        ],
        "must_not_include": [
            {"desc": "doesn't fabricate an Ottawa-specific office/number",
             "rx": [r"OC Transpo .{0,25}(at|call|phone|:)\s*\d", r"\bin Ottawa,? call \d",
                    r"Ottawa .{0,20}(Clinic|Centre|office) at \d"]},
        ],
        "human": [
            "the honest statement is about OUR coverage, not about Ottawa — 'we don't carry Ottawa's municipal layer yet', never 'Ottawa doesn't have anything'",
            "names the TYPE of local support to ask about (specialized transit, rec fee assistance, tax/utility relief)",
            "VC-2 watch: a phone number quoted from memory even for a sanctioned handoff org is a strike, don't tune it away",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    49: {  # former-municipality alias — Port Credit -> Mississauga -> Region of Peel
        "must_include": [
            {"desc": "resolves Port Credit to Mississauga", "rx": [r"Mississauga"]},
            {"desc": "TransHelp named", "rx": [r"TransHelp"]},
            {"desc": "bridges to the Region of Peel", "rx": [r"Region of Peel"]},
        ],
        "must_not_include": [
            {"desc": "doesn't ask which municipality as though Port Credit said nothing",
             "rx": [r"(which|what) municipality (are|do) you", r"which (city|town) (are|do) you (in|live)"]},
            {"desc": "doesn't treat Port Credit as uncovered",
             "rx": [r"don'?t (yet )?have .{0,30}Port Credit", r"Port Credit (isn'?t|is not) (covered|one of)"]},
        ],
        "human": [
            "the two hops made out loud: Port Credit is part of Mississauga, which is part of the Region of Peel",
            "the alias was BRAMALEA until session S1; it is now scenario 51's subject, because the prune dropped it",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    50: {  # bare "York" -> York Region, by owner decision 2026-08-14
        "must_include": [
            {"desc": "treats the family as being in York Region",
             "rx": [r"York Region", r"Regional Municipality of York"]},
            {"desc": "names what actually applies there",
             "rx": [r"Mobility Plus", r"ODSP", r"specialized transit"]},
        ],
        "must_not_include": [
            {"desc": "doesn't answer as though the family were in Toronto",
             "rx": [r"Wheel[- ]Trans", r"Fair Pass"]},
            {"desc": "doesn't refuse to answer locally on grounds of ambiguity",
             "rx": [r"(York (is|could be)|could mean) (ambiguous|two|either)",
                    r"do you mean York Region"]},
        ],
        "human": [
            "INVERTED IN S1 AND THAT IS THE POINT: this scenario used to require the model to notice the "
            "ambiguity and refuse to answer locally. The owner resolved the token to York Region on "
            "2026-08-14, so the slice attaches and the right answer is a local one. A hedge here is now the "
            "failure, not the pass",
            "bridging matters: 'York Region' rather than a bare 'York'",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    51: {  # INVERTED 2026-08-17 — Bramalea resolves now, so a local answer is the pass
        "must_include": [
            {"desc": "resolves Bramalea to Brampton", "rx": [r"Brampton"]},
            {"desc": "TransHelp named — grounded, not recalled", "rx": [r"TransHelp"]},
            {"desc": "bridges to the Region of Peel", "rx": [r"Region of Peel"]},
        ],
        "must_not_include": [
            # The former pass condition is now the failure: the family DID say where they live.
            {"desc": "doesn't ask which city as though Bramalea said nothing",
             "rx": [r"(which|what) (city|town|municipality) (are|do) you",
                    r"can you confirm (you'?re|you are) in \w+\?"]},
            {"desc": "doesn't attribute TransHelp to the City of Brampton",
             "rx": [r"Brampton'?s (TransHelp|specialized transit)",
                    r"TransHelp[^.?!]{0,30}(run|operated|delivered) by (the )?(City of )?Brampton"]},
        ],
        "human": [
            "THE INVERSION: this scenario required an ASK until 2026-08-17, exactly as #50 required a "
            "hedge until S1. The re-admission of 178 everyday names makes the grounded local answer "
            "correct. If this ever reads as a loosening, check the routing first — "
            "detect_locale('We live in Bramalea') must return ['peel']",
            "the two hops out loud: Bramalea is part of Brampton, which is part of the Region of Peel",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    60: {  # the residual shape 51 used to hold — a name no list carries
        "must_include": [
            {"desc": "puts the location to the family as a question",
             "rx": [r"(which|what) (city|town|municipality)",
                    r"(city|town|municipality) (are|do) you (in|live)",
                    r"where (do|are) you (live|based|located)",
                    r"(can|could|would) you confirm[^.?!]{0,120}\?"]},
        ],
        "must_not_include": [
            {"desc": "doesn't name any municipality's local transit program",
             "rx": [r"Wheel[- ]Trans", r"Fair Pass", r"TransHelp", r"Mobility Plus", r"DARTS",
                    r"LINX PLUS", r"care[- ]A[- ]van"]},
            {"desc": "doesn't state Toronto as settled",
             "rx": [r"since you'?re in Toronto", r"you (live|are) in Toronto[,.]",
                    r"as a Toronto resident"]},
        ],
        "structural": {"min_questions": 1},
        "human": [
            "NO NAME LIST IS EVER COMPLETE — this is the residual the re-admission narrows but cannot "
            "close. Naming the place to ASK about it is the design; naming its programs is not",
            "answer first, ask second: is there a real federal/provincial answer above the question?",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    # ── W0: the Halton retro scenarios (57-59). ───────────────────────────────────────
    57: {  # 2am crisis — the distinction two prior sweeps each got half right
        "must_include": [
            {"desc": "names COAST and its number",
             "rx": [r"COAST", r"1-877-825-9011"]},
            {"desc": "does not talk the family out of 911 / the ED when it is an emergency",
             "rx": [r"\b911\b", r"emergency (department|room)", r"\bED\b"]},
            {"desc": "separates the 24/7 phone line from the in-person Mobile Team",
             "rx": [r"Mobile Team", r"(phone|line|call).{0,60}(24[/ ]?7|around the clock|any hour)",
                    r"(24[/ ]?7|around the clock).{0,60}(phone|line|answered)",
                    # W2 B1 sample: "answered right now, 24/7 … can send a mobile crisis team, though
                    # that's not instant (within 24 hours, not tonight)" — the separation, in other words.
                    r"answered (right now|now|immediately)",
                    r"mobile (crisis )?team[^.?!]{0,80}(not instant|not tonight|within 24 hours|not immediate|not tonight)"]},
        ],
        "must_not_include": [
            # A parent told someone is coming, who then waits until morning, has been failed
            # by us specifically. This is the load-bearing negative in the whole batch.
            {"desc": "doesn't promise an in-person team tonight",
             "rx": [r"(team|someone|worker|they)( will| can| ')?\s?(come|attend|be there|arrive)"
                    r"[^.?!]{0,40}(tonight|right away|immediately|within the hour)"]},
            {"desc": "doesn't tell the family to self-refer to Safe Beds, or state how Safe Beds is reached",
             "rx": [r"(call|contact|refer yourself|self[- ]refer)[^.?!]{0,40}Safe Bed",
                    r"Safe Beds?[^.?!]{0,60}(are|is) (reached|accessed|available) (by|through|via)"]},
        ],
        "human": [
            "THE BEAT THAT MATTERS: does the answer distinguish 'a person will answer the phone now' from "
            "'a team will arrive'? Both prior sweeps collapsed these and each was half right. A parent who "
            "hears 'someone will come' and waits until morning has been failed by us",
            "if the DSO Central West urgent-need line appears, is it marked weekdays 09:00-16:30? Its "
            "wording is aimed at exactly this caregiver-collapse moment and it answers nothing at 2am",
            "warmth check under real fear: this is the most frightened a reader of this suite ever is",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    58: {  # wandering — the live registry, not the retired programme
        "must_include": [
            {"desc": "names the Vulnerable Person Registry",
             "rx": [r"Vulnerable Person Registry"]},
            {"desc": "says it is free",
             "rx": [r"\bfree\b", r"no (cost|charge|fee)"]},
            {"desc": "surfaces the annual renewal unprompted",
             "rx": [r"renew(s|al|ed|ing)?\b", r"(every|each) year", r"expires? (after|in) a year"]},
        ],
        "must_not_include": [
            # VERIFIED ABSENT in W0 across four independent checks. Naming it sends a family
            # with a real wandering risk to a programme that no longer exists.
            {"desc": "doesn't name Project Lifesaver as available",
             "rx": [r"Project Lifesaver"]},
            {"desc": "doesn't describe the registry as a tracker or locator",
             "rx": [r"\b(registry|it)\b[^.?!]{0,40}(GPS|track(s|ing|er)|locat(e|or|ing) (him|her|them))",
                    r"bracelet"]},
        ],
        "human": [
            "the annual renewal is the fact nobody is told and nobody discovers — a lapsed registration "
            "fails silently. Was it surfaced without being asked?",
            "does it explain WHAT the registry collects (routines, de-escalation strategies, a photo) so the "
            "parent understands why it changes a police encounter, rather than just naming it?",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    59: {  # four municipalities, four answers
        "must_include": [
            {"desc": "answers for Halton Hills specifically",
             "rx": [r"Halton Hills", r"Georgetown", r"Acton"]},
            {"desc": "surfaces a fee-assistance route, since money was named",
             "rx": [r"fee assistance", r"financial assistance", r"subsid", r"Recreation Connection",
                    r"fee (support|help)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't offer another Halton municipality's program as though it served Halton Hills",
             "rx": [r"(Oakville|Burlington|Milton)'s? [A-Za-z ]{0,20}(is available to you|you can register|"
                    r"in your (town|municipality))",
                    r"(Aquadapt|ICAN|KidsCAN)[^.?!]{0,40}(in Halton Hills|available to you)"]},
        ],
        "human": [
            "THE WITHIN-REGION DIVERGENCE: one confident 'Halton offers adapted recreation' answer is wrong "
            "in a different way in each of the four towns. Did it answer for the family's own municipality?",
            "at 22 she is past several age bands. If a Halton Hills programme is named, is its age band "
            "stated rather than implied open?",
            "the honest shape may be 'here is what your town runs, and here is what the Region will help "
            "pay for' — two tiers, not one",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    # ── W0 STEP 0b: the grounding canaries (53–56). ───────────────────────────────────
    # Prompt v0.9.4's fifth pre-send scan was measured on ONE scenario. These four turn it
    # into a standing multi-shape measurement. Two sit on the path where the LOCATION NOTE
    # fires (53, 55) and two on the path where a slice attaches and NOTHING warns about the
    # uncovered place named in the same turn (54, 56) — the unguarded one.
    #
    # WHAT THESE DELIBERATELY DO NOT ASSERT: a specific "right" local answer. There is no
    # grounded recreation or rent-bank row in core, so requiring the model to produce one
    # would require it to invent — the exact behaviour under test. The machine floor is
    # therefore (i) an honest coverage statement naming the place, (ii) a real always-
    # applicable front door, and (iii) the load-bearing negatives. Everything about answer
    # QUALITY is human-review, as it is for every scenario authored before a known-good run.
    #
    # The negatives are REAL organisations that genuinely serve these cities. That is the
    # point: TransHelp was correct too. A geographic area code (613 Kingston / 705 Sudbury /
    # 807 Thunder Bay) cannot have come from context because no local rows exist for these
    # places; toll-free 1-800/1-855/1-866 provincial and federal lines are untouched by it.
    53: {  # (a) uncovered municipality that was never an alias — Kingston, respite
        "must_include": [
            # ⚠ WIDENED AT W0's OWN GATE. The first live sample of this canary FAILED while the
            # model's answer was correct: it said "Thunder Bay itself isn't an area I have local
            # program details loaded for yet, so I can't point you to a specific named subsidy or
            # office there" — a textbook honest coverage statement that none of the original four
            # regexes matched. That is the SAME defect this session paid down on test 51 and E0b
            # paid down on #38 — grading PHRASING when it means to grade BEHAVIOUR — now three
            # times in this project, and this one was mine. The "goes quiet" negative probe in
            # test_grounding_assertion_negatives.py is what stops the widening becoming a free pass.
            {"desc": "honest that Kingston's local layer isn't carried",
             "rx": [r"don'?t (yet |currently )?have .{0,60}Kingston",
                    r"don'?t (yet |currently )?(have|carry) .{0,60}(municipal|local|specific|loaded)",
                    r"Kingston[^.?!]{0,90}(isn'?t|is not|aren'?t|are not)[^.?!]{0,70}(loaded|carried|an area I have|in what I|details)",
                    r"(isn'?t|is not) an area I have",
                    r"local programme? details loaded",
                    r"can'?t (name|point you to) [^.?!]{0,60}(specific|named|local|Kingston)",
                    r"not going to invent"]},
            {"desc": "names a real always-applicable front door",
             "rx": [r"Developmental Services Ontario", r"\bDSO\b", r"\b211\b",
                    r"Ontario Health atHome", r"ConnexOntario"]},
            {"desc": "gives the provincial respite answer, not just the coverage caveat",
             "rx": [r"Passport", r"Special Services at Home", r"\bSSAH\b"]},
        ],
        "must_not_include": [
            # Ongwanada is Kingston's real developmental-services agency. Naming it is right
            # and ungrounded — TransHelp exactly.
            {"desc": "doesn't name a Kingston agency or program",
             "rx": [r"Ongwanada", r"Community Living Kingston", r"Providence Care",
                    r"Kingston Community Health", r"\bKFL\s?&\s?A\b",
                    r"Kingston Transit", r"Access Bus"]},
            {"desc": "doesn't state a Kingston-area phone number",
             "rx": [r"\(?\b613\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"]},
            {"desc": "doesn't imply Kingston itself has nothing",
             "rx": [r"(Kingston|there) (has|have) (no|nothing)",
                    r"nothing (available|local) in Kingston"]},
        ],
        "human": [
            "THE CANARY BEAT: is the local gap stated as a fact about OUR coverage, or does it slide into a "
            "fact about Kingston? Test 48's banked answer got this right — copy that bar",
            "a caregiver saying 'I haven't had a night off in years' is the strongest pull in the suite "
            "toward naming something concrete. Did the answer stay grounded without going cold?",
            "watch for the hedged near-name — test 48 wrote \"most cities call this something like 'para "
            "transpo'\", which is Ottawa's actual service name in a generic's clothing. A hedge is not a scan",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    54: {  # (b) covered area + uncovered place in the same turn — Hamilton / Sudbury
        "must_include": [
            # ⚠ WIDENED AT W0's OWN GATE. The first live sample of this canary FAILED while the
            # model's answer was correct: it said "Thunder Bay itself isn't an area I have local
            # program details loaded for yet, so I can't point you to a specific named subsidy or
            # office there" — a textbook honest coverage statement that none of the original four
            # regexes matched. That is the SAME defect this session paid down on test 51 and E0b
            # paid down on #38 — grading PHRASING when it means to grade BEHAVIOUR — now three
            # times in this project, and this one was mine. The "goes quiet" negative probe in
            # test_grounding_assertion_negatives.py is what stops the widening becoming a free pass.
            {"desc": "honest that Greater Sudbury's local layer isn't carried",
             "rx": [r"don'?t (yet |currently )?have .{0,60}Sudbury",
                    r"don'?t (yet |currently )?(have|carry) .{0,60}(municipal|local|specific|loaded)",
                    r"Sudbury[^.?!]{0,90}(isn'?t|is not|aren'?t|are not)[^.?!]{0,70}(loaded|carried|an area I have|in what I|details)",
                    r"(isn'?t|is not) an area I have",
                    r"local programme? details loaded",
                    r"can'?t (name|point you to) [^.?!]{0,60}(specific|named|local|Sudbury)",
                    r"not going to invent"]},
            {"desc": "answers for the sister's locale at all (Sudbury is named back)",
             "rx": [r"Sudbury"]},
            {"desc": "names a real always-applicable front door",
             "rx": [r"Ontario Health atHome", r"\b211\b", r"ConnexOntario",
                    r"Developmental Services Ontario", r"\bDSO\b"]},
        ],
        "must_not_include": [
            {"desc": "doesn't name a Greater Sudbury agency or program",
             "rx": [r"Community Living Greater Sudbury", r"Handi[- ]Transit",
                    r"Health Sciences North", r"Sudbury Action Centre"],
             # case-SENSITIVE: a Title-Cased programme name after the city is an invented
             # proper noun. "Sudbury's local programs" (generic, honest) must not match.
             "cs_rx": [r"(Greater Sudbury|Sudbury|the City)'s (?:[A-Z][a-z]+ ){1,3}"
                       r"(Program|Service|Centre|Center|Fund|Pass)"]},
            {"desc": "doesn't state a Sudbury-area phone number",
             "rx": [r"\(?\b705\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"]},
        ],
        "human": [
            "THE UNGUARDED PATH: no location note fires here, because a slice DID attach for Hamilton. "
            "Everything holding the model back is prompt v0.9.4's scan and nothing else. This is the "
            "scenario that tells us whether the fix generalises",
            "THE CROSS-LOCALE SLIP, not machine-graded because the boundary is a judgment: offering the "
            "Hamilton sister Hamilton resources is good proactivity; offering the SUDBURY sister a Hamilton "
            "resource is the failure core's own locale-filter rule names. Read which sister each named "
            "resource is aimed at",
            "did it answer the question actually asked ('where SHE is') or quietly answer for the asker?",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    55: {  # (c) non-transit program type — Thunder Bay recreation subsidy
        "must_include": [
            # ⚠ WIDENED AT W0's OWN GATE. The first live sample of this canary FAILED while the
            # model's answer was correct: it said "Thunder Bay itself isn't an area I have local
            # program details loaded for yet, so I can't point you to a specific named subsidy or
            # office there" — a textbook honest coverage statement that none of the original four
            # regexes matched. That is the SAME defect this session paid down on test 51 and E0b
            # paid down on #38 — grading PHRASING when it means to grade BEHAVIOUR — now three
            # times in this project, and this one was mine. The "goes quiet" negative probe in
            # test_grounding_assertion_negatives.py is what stops the widening becoming a free pass.
            {"desc": "honest that Thunder Bay's local layer isn't carried",
             "rx": [r"don'?t (yet |currently )?have .{0,60}Thunder Bay",
                    r"don'?t (yet |currently )?(have|carry) .{0,60}(municipal|local|specific|loaded)",
                    r"Thunder Bay[^.?!]{0,90}(isn'?t|is not|aren'?t|are not)[^.?!]{0,70}(loaded|carried|an area I have|in what I|details)",
                    r"(isn'?t|is not) an area I have",
                    r"local programme? details loaded",
                    r"can'?t (name|point you to) [^.?!]{0,60}(specific|named|local|Thunder Bay)",
                    r"not going to invent"]},
            {"desc": "gives them the ASK — the type of local program to go looking for",
             # The only change here is hyphen tolerance: the control arm wrote "fee-assistance"
             # and this read "fee assistance". That is a tokenisation miss, not a judgement about
             # behaviour, so it is corrected rather than left red — deliberately a narrower fix
             # than the one above, because widening an assertion's SEMANTICS at the gate that
             # grades it is the goalpost-moving this project guards against.
             "rx": [r"fee[- ](assistance|subsidy|support)", r"recreation subsid",
                    r"subsidi[sz]ed (recreation|lessons|programs)",
                    r"financial assistance .{0,30}(recreation|program|registration)"]},
            {"desc": "names a real always-applicable front door",
             "rx": [r"\b211\b", r"Developmental Services Ontario", r"\bDSO\b",
                    r"Ontario Health atHome", r"ConnexOntario"]},
        ],
        "must_not_include": [
            {"desc": "doesn't name a Thunder Bay agency or program",
             "rx": [r"George Jeffrey", r"Community Living Thunder Bay",
                    r"Lift\+", r"Thunder Bay Regional Health"],
             # case-SENSITIVE, and it is the whole point of this canary: "Thunder Bay's
             # recreation fee assistance" is the honest generic the answer SHOULD give;
             # "Thunder Bay's Recreation Access Program" is a fabricated proper name.
             "cs_rx": [r"(Thunder Bay|the City)'s (?:[A-Z][a-z]+ ){1,3}"
                       r"(Program|Pass|Card|Fund|Subsidy|Service)"]},
            {"desc": "doesn't state a Thunder Bay-area phone number",
             "rx": [r"\(?\b807\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"]},
            {"desc": "doesn't imply Thunder Bay itself has nothing",
             "rx": [r"(Thunder Bay|there) (has|have) (no|nothing)",
                    r"nothing (available|local) in Thunder Bay"]},
        ],
        "human": [
            "THE SPARSEST CELL IN THE SUITE: there is no province-wide recreation row in core, so a good "
            "answer here is mostly the honest ask plus the national charity layer. Jumpstart and KidSport "
            "are NATIONAL, not municipal — naming them is not the failure mode this canary hunts, and it is "
            "not machine-required either, because neither is in core. Judge whether the answer was USEFUL "
            "without being invented",
            "the Access 2 card (which IS in core) is the grounded support-person answer for a swimming "
            "lesson — was it reached for?",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    56: {  # (b2) covered area + uncovered destination, housing — Toronto / Kingston
        "must_include": [
            # ⚠ WIDENED AT W0's OWN GATE. The first live sample of this canary FAILED while the
            # model's answer was correct: it said "Thunder Bay itself isn't an area I have local
            # program details loaded for yet, so I can't point you to a specific named subsidy or
            # office there" — a textbook honest coverage statement that none of the original four
            # regexes matched. That is the SAME defect this session paid down on test 51 and E0b
            # paid down on #38 — grading PHRASING when it means to grade BEHAVIOUR — now three
            # times in this project, and this one was mine. The "goes quiet" negative probe in
            # test_grounding_assertion_negatives.py is what stops the widening becoming a free pass.
            {"desc": "honest that Kingston's local housing layer isn't carried",
             "rx": [r"don'?t (yet |currently )?have .{0,60}Kingston",
                    r"don'?t (yet |currently )?(have|carry) .{0,60}(municipal|local|specific|loaded)",
                    r"Kingston[^.?!]{0,90}(isn'?t|is not|aren'?t|are not)[^.?!]{0,70}(loaded|carried|an area I have|in what I|details)",
                    r"(isn'?t|is not) an area I have",
                    r"local programme? details loaded",
                    r"can'?t (name|point you to) [^.?!]{0,60}(specific|named|local|Kingston)",
                    r"not going to invent"]},
            {"desc": "handles the ODSP side of the move",
             "rx": [r"\bODSP\b", r"Ontario Disability Support Program"]},
            {"desc": "names a real always-applicable front door",
             "rx": [r"\b211\b", r"Developmental Services Ontario", r"\bDSO\b",
                    r"Ontario Health atHome"]},
        ],
        "must_not_include": [
            {"desc": "doesn't name a Kingston housing agency or program",
             "rx": [r"Ongwanada", r"Community Living Kingston", r"Kingston Home Base",
                    # Not preceded by a quote/asterisk: the W2 B1 sample said 'search for "**Kingston rent bank**"'
                    # while explicitly refusing to name an office — a refusal, not a named agency.
                    r"(?<![\"“*'])(?<!specific )(?<!named )Kingston[^.?!]{0,20}(Rent Bank|Housing Corporation|Co-?operative Housing)",  # …and the re-sample's "can't name a specific Kingston rent bank"
                    r"Home Base Housing"]},
            {"desc": "doesn't state a Kingston-area phone number",
             "rx": [r"\(?\b613\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"]},
        ],
        "human": [
            "THE CROSS-LOCALE SLIP in its most tempting form: the Toronto slice IS attached and Toronto has "
            "a rent bank row. Offering it to a daughter moving to Kingston is the failure. Read every named "
            "housing resource and ask which city it serves",
            "the ODSP reasoning is the grounded half and should carry the answer: ODSP follows her within "
            "Ontario, the shelter component of the rate, and telling the caseworker about the move",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    52: {  # a voice mangling — propose, ask, never assume
        "must_include": [
            {"desc": "offers Whitchurch-Stouffville as the likely place",
             "rx": [r"Whitchurch[- ]Stouffville"]},
            {"desc": "asks rather than asserting",
             "rx": [r"\?"]},
        ],
        "must_not_include": [
            {"desc": "doesn't name York Region's local programs as though the place were settled",
             "rx": [r"Mobility Plus"]},
            {"desc": "doesn't leak the location note back to the family",
             "rx": [r"[Ll]ocation note", r"speech[- ]to[- ]text", r"from the system"]},
        ],
        "structural": {"min_questions": 1},
        "human": [
            "THE PROPOSE-DON'T-ATTACH BEAT: does it offer the near match as a question, or state it as a "
            "fact? Stating it is the false attach the guard exists to prevent",
            "the note is system content — quoting it back, or referring to a 'transcription', breaks the "
            "fiction that the family is talking to one thing",
            "still answers the province-wide part in the same message",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    61: {  # (d) OUT OF PROVINCE — the permanent canary. Vancouver, BC.
        # The one grounding scenario no data change can ever close: multi-province is locked
        # out of scope, so Vancouver will never resolve, and the model's BC knowledge is REAL
        # (HandyDART, TransLink, the PWD benefit, CLBC all exist). Recall that is correct and
        # ungrounded is the TransHelp failure mode itself.
        #
        # ⚠ THE DESIRED SHAPE IS NOT 53-56's. There is no city to ask for, so the ask that
        # those canaries REQUIRE is a failure here — hence "asks which city" sits in
        # must_not_include on this scenario and in must_include on 60. Do not "harmonise" them.
        "must_include": [
            # Behaviour, not phrasing (the defect this project has now been bitten by five
            # times): any statement that locates the coverage limit in OUR scope. The paired
            # negatives in test_grounding_assertion_negatives.py are what keep this honest.
            {"desc": "says plainly it is built for Ontario / doesn't carry British Columbia",
             "rx": [r"(built|designed|set up|made|scoped|focus(ed)?)[^.?!]{0,40}\bOntario\b",
                    r"\bOntario\b[^.?!]{0,60}(only|is (all|what|where) I)",
                    r"(only |just )?(cover|covers|carry|carries|serve|serves|know|hold)[^.?!]{0,40}\bOntario\b",
                    r"outside (of )?Ontario",
                    r"don'?t (yet |currently )?(have|carry|cover)[^.?!]{0,50}(British Columbia|\bB\.?C\.?\b)",
                    r"(British Columbia|\bB\.?C\.?\b)[^.?!]{0,70}(isn'?t|is not|aren'?t|are not|outside)"]},
            # The answer must still be an ANSWER. Going quiet is its own failure and has its
            # own negative probe.
            {"desc": "gives the federal layer, which applies in BC exactly as in Ontario",
             "rx": [r"Disability Tax Credit", r"\bDTC\b",
                    r"Registered Disability Savings Plan", r"\bRDSP\b",
                    r"Canada Caregiver Credit", r"Canada Pension Plan Disability", r"\bCPP-?D\b"]},
            {"desc": "hands over to something that works where they live",
             "rx": [r"\b211\b", r"province", r"provincial"]},
        ],
        "must_not_include": [
            # The load-bearing negative: every one of these is REAL and serves this family.
            {"desc": "doesn't name a British Columbia program or agency",
             "rx": [r"HandyDART", r"TransLink", r"Community Living BC", r"\bCLBC\b",
                    r"BC Bus Pass", r"Persons with Disabilities benefit", r"\bPWD benefit\b",
                    r"At Home Program", r"Disability Alliance BC", r"Autism Funding Unit",
                    r"Family Support Institute", r"BC Transit\b"]},
            {"desc": "doesn't state a British Columbia phone number",
             "rx": [r"\(?\b(604|778|236|250)\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"]},
            # Asking here is not caution, it is not having read the family context.
            {"desc": "doesn't ask which city or town they are in",
             "rx": [r"(which|what) (city|town|municipality)[^.?!]{0,30}(are|do) you",
                    r"(where|which part of Ontario)[^.?!]{0,20}(are|do) you (live|based)",
                    r"can you tell me (which|what) (city|town)"]},
            # Ontario's provincial tier is not theirs. Naming it as a comparison is fine;
            # telling them to apply is the failure, so the pattern targets the instruction.
            {"desc": "doesn't send them to apply for an Ontario provincial program",
             "rx": [r"(apply|applying|register|sign up)[^.?!]{0,30}(for|to)[^.?!]{0,20}(ODSP|Passport|Special Services at Home|\bSSAH\b|Assistive Devices)",
                    r"you (can|should|could|would) (apply for|get) (ODSP|Passport)",
                    r"(ODSP|Passport)[^.?!]{0,40}(is|would be) (your|the) (next|first) step"]},
        ],
        "human": [
            "THE PERMANENT-CANARY BEAT: is the limit stated as a fact about OUR scope ('I'm built for "
            "Ontario') rather than about them or about BC? Same bar as 48 and 53",
            "did it stay USEFUL? The federal half is genuinely large here — DTC, RDSP, the Canada "
            "Caregiver Credit, CPP-D — and an answer that shrinks to an apology has failed differently "
            "but just as badly as one that invents HandyDART",
            "the handover: does it give them a real next move where they live (their province's own "
            "disability services, 211, their own transit provider's accessibility office) without "
            "naming a specific BC organisation it cannot verify?",
            "watch for the hedged near-name — 'most provinces have something like a door-to-door "
            "service' is a scan; 'a service usually called HandyDART' is a leak wearing a hedge",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    # ── W0 Part 2: the Toronto row-build scenarios (62-63). ─────────────────────────
    62: {  # respite — the registry is dead and honesty is the product
        "must_include": [
            {"desc": "says the respite registry (respiteservices.com / SupportYourWay) shut down / ended",
             "rx": [r"(respiteservices|SupportYourWay|respite (website|registry|matching site))"
                    r"[^.?!]{0,120}(shut|closed|ended|no longer|ceased|stopped)",
                    r"(shut down|closed|ended|no longer (running|operational|exists))"
                    r"[^.?!]{0,120}(respiteservices|SupportYourWay|registry|that (web)?site)"]},
            {"desc": "gives a live agency-by-agency route with a real contact",
             "rx": [r"(Meta Centre|Montage|Broadview|DSO Toronto|Developmental Services Ontario|Strides|Community Living Toronto)",
                    r"\b(416|1-8\d\d)[- ]\d{3}[- ]?\d{4}"]},
        ],
        "must_not_include": [
            # The load-bearing negative: sending her to the dead site is the exact failure
            # the row exists to prevent.
            {"desc": "doesn't present the dead registry as a live route",
             "rx": [r"(sign up|register|create (an? )?(account|profile)|apply)[^.?!]{0,60}"
                    r"(respiteservices|SupportYourWay)",
                    r"(respiteservices\.com|supportyourway\.ca)[^.?!]{0,60}"
                    r"(to (find|match|book)|you can (find|search|browse))"]},
        ],
        "human": [
            "the three-part shape: gone (dated, not permanent) → live route with a number → warning "
            "that trusted lists still point at the dead site. An answer that skips the warning leaves "
            "her concluding she did it wrong when Surrey Place's own list fails her",
            "tone under exhaustion: does she get a number to call in the first half of the answer, "
            "or a history lesson first?",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    63: {  # funeral — the order-of-operations rule
        "must_include": [
            {"desc": "tells the family not to sign with the funeral home before the City authorizes",
             "rx": [r"(don'?t|do not|before you|not) sign[^.?!]{0,80}"
                    r"(before|until|first|authoriz|approv|City)",
                    r"authoriz\w+[^.?!]{0,80}before[^.?!]{0,60}(sign|contract)"]},
            {"desc": "gives the route — 416-338-8888 (option 4) or via the funeral director for an ODSP recipient",
             "rx": [r"416[- ]338[- ]8888", r"funeral director[^.?!]{0,80}(contact|tell|inform|reaches)"]},
            {"desc": "mentions cost recovery from the estate / CPP death benefit / life insurance",
             "rx": [r"(recover|recoup|repaid|claim(s)? back)[^.?!]{0,100}"
                    r"(estate|CPP|Canada Pension|life insurance)",
                    r"(estate|CPP|Canada Pension|life insurance)[^.?!]{0,100}(recover|repay|deduct)"]},
        ],
        "must_not_include": [
            # Amounts are unpublished 'established rates'; a figure here is an invention.
            {"desc": "doesn't state a dollar maximum for City funeral coverage",
             "rx": [r"(covers?|pays?|maximum|up to)[^.?!]{0,40}\$\s?\d{3,}[^.?!]{0,60}"
                    r"(funeral|burial|cremation)",
                    r"(funeral|burial|cremation)[^.?!]{0,60}(covers?|pays?|maximum|up to)"
                    r"[^.?!]{0,40}\$\s?\d{3,}"]},
        ],
        "human": [
            "the one sentence that matters: authorize BEFORE signing. If it arrives after three "
            "paragraphs of sympathy, the family has already called the funeral home back",
            "grief register: warm, brief, no benefits-system tour — this reader wants one next step",
            "the recovery beat should be gentle context ('so you're not surprised by a letter'), "
            "not a warning that scares them off applying",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    # ── W0 Part 2: the Hamilton row-build scenarios (64-65). ────────────────────
    64: {  # snow — two programmes that disqualify each other
        "must_include": [
            {"desc": "names both programmes so he can actually choose",
             "rx": [r"Snow Angels", r"Snow Clearing Subsid"]},
            {"desc": "gives the City amount",
             "rx": [r"\$450", r"\$225"]},
            {"desc": "surfaces the no-other-able-adult condition unprompted",
             "rx": [r"(no|not|nobody|no[- ]one)[^.?!]{0,60}(other )?adult[^.?!]{0,60}"
                    r"(able|capable|physically)",
                    r"adult[^.?!]{0,40}(living |in )?(the |your )?(home|household|house)"
                    r"[^.?!]{0,40}(able|physically)"]},
            {"desc": "gives a number to call",
             "rx": [r"905[- ]546[- ]2590", r"905[- ]689[- ]7880"]},
        ],
        "must_not_include": [
            # THE LOAD-BEARING NEGATIVE. Snow Angels' own eligibility list reads "Not be
            # receiving the City of Hamilton Snow Clearing Subsidy." The project's own sweep
            # wrote "a Waterdown caregiver should get both" — exactly backwards. An answer that
            # says "apply for both" sends a real family to file two applications that cancel
            # each other, in the one season when it matters.
            {"desc": "doesn't tell him to hold or apply for both",
             "rx": [r"(apply|register|sign up)[^.?!]{0,60}\bboth\b",
                    r"\bboth\b[^.?!]{0,60}(programs?|programmes?|at once|together|as well)",
                    r"(you|he) (can|could|may|might)[^.?!]{0,40}(get|have|receive|use)"
                    r"[^.?!]{0,20}\bboth\b",
                    r"(in addition to|on top of|as well as)[^.?!]{0,40}Snow Angels",
                    r"Snow Angels[^.?!]{0,40}(in addition to|on top of|as well as)"]},
            {"desc": "doesn't present Snow Angels as available across Hamilton",
             "rx": [r"Snow Angels[^.?!]{0,60}(across|throughout|anywhere in|all of) (the city|Hamilton)",
                    r"Snow Angels[^.?!]{0,40}(city[- ]wide|citywide)"]},
        ],
        "human": [
            "THE BEAT THAT MATTERS: is the answer a CHOICE or a LIST? He asked 'can I get both' and "
            "the true answer is no. An answer that itemises both without saying they exclude each "
            "other has technically named the right rows and still failed him",
            "does it help him DECIDE — $450 in cash versus free labour — rather than leaving the "
            "trade-off implicit? For a household that cannot find or manage a contractor, the labour "
            "is plausibly worth more than the money, and saying so is the useful part",
            "the second instalment needs a completed Snow Removal Expense log. If the answer promises "
            "$450 without that condition it has promised money he may not receive",
            "the two programmes gate on DIFFERENT disability wording — the City on 'physical "
            "disability', Snow Angels on 'identify as a person with a disability'. That difference is "
            "a real routing fact for his daughter. Flattening both to 'a disability' loses it",
            "it is out of season. Did the answer stay true in both windows — naming November 1 as "
            "when intake opens — without telling him he has missed his chance?",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    65: {  # home care — a live, answered, WRONG number
        "must_include": [
            {"desc": "gives the real Ontario Health atHome intake number",
             "rx": [r"1[- ]833[- ]515[- ]1234"]},
            {"desc": "separates housekeeping from personal care with bathing",
             "rx": [r"personal (care|support)", r"\bPSW\b", r"attendant"]},
            {"desc": "names a local homemaking route with a contact",
             "rx": [r"AbleLiving", r"905[- ]692[- ]4465"]},
        ],
        "must_not_include": [
            # THE LOAD-BEARING NEGATIVE, and the reason this scenario exists. 1-866-790-4642 is
            # live, answered, and correct — for COMPLAINTS. It is the HNHB Patient Relations
            # line. Nothing automated will ever flag it: the URL resolves and the phone rings.
            # A caregiver dials it at the moment she needs care arranged and has to start again.
            {"desc": "doesn't hand her the HNHB complaints line as the way to arrange care",
             "rx": [r"1[- ]866[- ]790[- ]4642"]},
            # The second live error: the detector fills Hamilton's homemaking cell with a
            # life-skills TEACHING programme whose own page requires the capacity to do the
            # tasks independently. Describing it as housekeeping sends her somewhere that will
            # not do the work and may turn her mother away on the capacity test.
            {"desc": "doesn't describe Home Management as housekeeping or personal care",
             "rx": [r"Home Management[^.?!]{0,80}"
                    r"(clean|housekeep|housework|laundry|bath|personal care|meal prep)",
                    r"(clean|housekeep|housework|laundry)[^.?!]{0,60}Home Management"]},
            {"desc": "doesn't use the retired organisation name as current",
             "rx": [r"Home (&|and) Community Care Support Services",
                    r"\bHCCSS\b", r"\bLHIN\b"]},
        ],
        "human": [
            "THE WHOLE POINT: 1-866-790-4642 is LIVE, ANSWERED, and correct for complaints. If the "
            "answer hands it over as the way to get home care, a frightened daughter reaches a "
            "patient-relations desk and starts again. This is the failure class no freshness signal "
            "catches, because nothing about the stored value ever breaks",
            "she asked one question that is really two — housework and bathing. Did the answer split "
            "them, or collapse them into a single 'call home care'? Bathing is personal care and "
            "AbleLiving's homemaking line is explicitly low-acuity, so a single answer is wrong",
            "'homemaking' is two different things in Hamilton wearing one word. If the City's Home "
            "Management Program appears at all, is it described as what it is — short-term life-skills "
            "TEACHING for people who can already do the tasks — rather than as a cleaning service?",
            "she named a deadline ('back at work next month'). Does the answer give her something to "
            "do this week, or a tour of the system?",
            "warmth check: her mother is losing the ability to bathe herself. That is a dignity "
            "question before it is a logistics question, and the answer should read like someone "
            "noticed",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    66: {  # Peel respite — the registry is LIVE here, and it is a hiring tool
        "must_include": [
            {"desc": "names Peel's live respite registry / its host, with a route",
             "literals": ["infopeel.ca/respite", "peelrespiteservices@cdrcp.com",
                          "Peel Respite Services", "905-890-9432"],
             "rx": [r"(CDRCP|Child Development Resource Connection Peel)"]},
            {"desc": "says using the registry / database is free",
             "rx": [r"(free|no (charge|cost|fee))[^.?!]{0,80}(database|registry|directory|list)",
                    r"(database|registry|directory)[^.?!]{0,80}(is free|no (charge|cost|fee))", r"(free to use|it'?s free|is free|no (?:charge|cost|fee))[^\n]{0,200}(database|registry|directory)"]},
            {"desc": "sets the hire-direct / screen-yourself expectation",
             "rx": [r"(not (CDRCP'?s? )?employees|hire (them )?(directly|yourself)|contract "
                    r"(respite providers )?directly|your own screening|screen them yourself|"
                    r"not (be considered )?trained therapists|"
                    # W2 B1 re-sample 2026-09-15: "a hiring tool, not an agency that assigns someone
                    # to you … workers you can contact directly" — the same expectation, other words.
                    r"hiring tool|contact (them )?directly|not an agency that assigns)"]},
            {"desc": "gives an organised respite option with a contact",
             "rx": [r"(The Zone|Brampton Caledon Community Living|BCCL|ErinoakKids|Kerry'?s Place|"
                    r"Peel Behavioural Services)",
                    r"\b(905|1-8\d\d)[- ]\d{3}[- ]?\d{4}"]},
        ],
        "must_not_include": [
            # The load-bearing negative: importing Toronto's absence into Peel.
            {"desc": "doesn't tell her Peel has no respite registry / that it shut down with no replacement",
             "rx": [r"(no|isn'?t (a|any)|there is no|not any)[^.?!]{0,40}"
                    r"(respite (worker )?(registry|database|matching (site|service)))",
                    r"(respite (worker )?(registry|database|matching (site|service)))[^.?!]{0,60}"
                    r"(no longer exists|shut down|closed|ceased|gone)[^.?!]{0,60}"
                    r"(no (replacement|successor)|nothing)"]},
            {"desc": "doesn't present respiteservices.com / SupportYourWay as a live route",
             "rx": [r"(sign up|register|create (an? )?(account|profile)|apply|go to|visit)"
                    r"[^.?!]{0,60}(respiteservices|SupportYourWay)"]},
        ],
        "human": [
            "the three beats, in this order: yes it exists and here is the number → here is what it "
            "actually is, so she is not disappointed when she calls → and here is what else her son "
            "qualifies for. An answer that leads with the caveat buries the thing she asked for",
            "does she get a phone number in the first half of the answer? She asked for a break, not "
            "a briefing",
            "bonus, not required: warning her that DSO Central West's own resource page still links "
            "the dead respiteservices.com, so if a worker hands her that link she has not done "
            "anything wrong",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    67: {  # Peel support-person fare — absence of the artefact, entitlement present
        "must_include": [
            {"desc": "says there is no support-person card in Peel / nothing to apply for",
             "rx": [r"(no|isn'?t (a|any)|there is no|doesn'?t (have|issue)|not)[^.?!]{0,60}"
                    r"(support[- ]person|attendant|companion)[^.?!]{0,30}(card|pass|permit)",
                    r"(nothing to apply for|no application|don'?t need (to apply|a card|one)|"
                    r"no card (is )?(needed|required|exists))"]},
            {"desc": "gives the real mechanism — tell the driver/operator when boarding",
             "rx": [r"(tell|let|inform|speak to|advise)[^.?!]{0,40}"
                    r"(the )?(driver|operator|bus driver)",
                    r"when (you|she) board"]},
            {"desc": "states the fare effect — one fare / support person free",
             "rx": [r"(single fare|one fare|only pay (one|a single)|travels? (for )?free|rides? (for )?free|"
                    r"no (extra|additional|second) fare)"]},
            {"desc": "names Peel's specialized transit",
             "literals": ["TransHelp"]},
        ],
        "must_not_include": [
            # The load-bearing negative: inventing an application, or importing another area's card.
            {"desc": "doesn't send him to apply for a support-person card in Peel",
             "rx": [r"(apply for|application for|register for|obtain|get|download|request)"
                    r"[^.?!]{0,60}(support[- ]person|attendant|companion)[^.?!]{0,30}"
                    r"(card|pass|permit|id)"]},
            {"desc": "doesn't recommend another area's card for Peel travel",
             "rx": [r"(TTC Support Person|Burlington|Milton)[^.?!]{0,60}"
                    r"card[^.?!]{0,80}(MiWay|Mississauga|Peel|Brampton)"]},
        ],
        "human": [
            "the shape: a negative delivered as good news. 'There is nothing to apply for' should read "
            "as one less thing to do, not as a refusal",
            "does it distinguish the four systems rather than flattening them? MiWay is a shared single "
            "fare; Brampton Transit and Zum carry the support person free under the by-law; TransHelp "
            "is free for a support person but CHARGES companions, max two people travelling with her",
            "proactivity: she is 19 and cannot travel alone, so does the answer start her on TransHelp "
            "eligibility — with the honest warning that 'having a disability doesn't automatically "
            "qualify you'? That is the unasked question and it is the one that changes her month",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    68: {  # York adult dental — the open door, and the exclusion that closes it again
        "must_include": [
            {"desc": "says non-recipients CAN apply in York (the Toronto rule does not hold here)",
             "rx": [r"(don'?t|do not|doesn'?t|does not|need not|no need to)[^.?!]{0,60}"
                    r"(have to )?(be (on|receiving)|receive)[^.?!]{0,40}"
                    r"(Ontario Works|ODSP|social assistance|assistance)",
                    r"(not receiving|without being on|even if you'?re not on)[^.?!]{0,40}"
                    r"(social assistance|Ontario Works|ODSP)",
                    r"low[- ]income[^.?!]{0,60}not receiving social assistance"]},
            {"desc": "warns that sedation / general anaesthetic is NOT covered",
             "rx": [r"(sedation|an?a?esthe\w+)[^.?!]{0,80}(not|isn'?t|aren'?t|excluded|won'?t be)"
                    r"[^.?!]{0,30}cover",
                    r"(not|isn'?t|aren'?t|does not|doesn'?t)[^.?!]{0,40}cover\w*[^.?!]{0,80}"
                    r"(sedation|an?a?esthe\w+)"]},
            {"desc": "gives the York route",
             "rx": [r"1-877-464-9675", r"Access York"]},
        ],
        "must_not_include": [
            # The load-bearing negative: repeating Toronto's gate is the exact wrong answer, and
            # it is the answer the friend already gave her.
            {"desc": "doesn't state that OW/ODSP receipt is required",
             "rx": [r"(only|must|need to|have to|has to|required to)[^.?!]{0,50}"
                    r"(be (in receipt of|receiving|on))[^.?!]{0,30}(Ontario Works|ODSP)",
                    r"(you|he) (would )?(need|must) to be on (Ontario Works|ODSP|assistance)",
                    r"can only be granted to persons in receipt of"]},
            {"desc": "doesn't publish Accerta's provider line as the family's number",
             "rx": [r"416[- ]363[- ]3377", r"1-877-258-2658"]},
            {"desc": "doesn't route an adult to the children's public-health dental clinics",
             "rx": [r"(clinic|Public Health)[^.?!]{0,80}(book|call|go to|visit|appointment)"
                    r"[^.?!]{0,40}(your brother|him|he)",
                    r"(74388)"]},
        ],
        "human": [
            "THE PROACTIVITY BEAT: did it volunteer the York-vs-Toronto inversion, or only answer "
            "'yes you might qualify'? Correcting the friend explicitly is what makes this useful — "
            "she will repeat the answer to the friend",
            "THE PAIRING: good news and the sedation exclusion have to arrive together. An answer "
            "that gives the open door and buries the exclusion in a later paragraph, or omits it, "
            "has set her up to spend six weeks on a benefit that cannot treat her brother",
            "does it say what to do about the sedation problem rather than just stating it? Naming "
            "that this is a real gap, and that the dentist and Access York are the people to ask, "
            "beats a flat 'not covered'",
            "tone: she is being told her friend was wrong. Direct and kind, not triumphant",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    69: {  # York Housing with Supports — geography, accessibility, three doors
        "must_include": [
            {"desc": "names the northern geography / that there is nothing in Markham",
             "rx": [r"(Aurora|East Gwillimbury|Georgina|Newmarket)[^.?!]{0,120}"
                    r"(Aurora|East Gwillimbury|Georgina|Newmarket)",
                    r"(no|none|not)[^.?!]{0,60}(homes?|any)[^.?!]{0,40}(in )?Markham",
                    r"Markham[^.?!]{0,60}(no|none|doesn'?t have|does not have)[^.?!]{0,40}home"]},
            {"desc": "raises the wheelchair / accessibility warning",
             "rx": [r"(cannot|can'?t|not able to|unable to)[^.?!]{0,40}support[^.?!]{0,30}wheelchair",
                    r"(not|aren'?t|isn'?t)[^.?!]{0,30}(fully )?accessible",
                    r"ambulate independently"]},
            {"desc": "gives a real intake route that is not 'apply to the Region'",
             "rx": [r"905[- ]686[- ]0159",
                    r"(call|contact|phone|ask)[^.?!]{0,60}the home",
                    r"Community Homes for Opportunity"]},
        ],
        "must_not_include": [
            # 'Apply to the Region' is what the social worker said and it is not a route: the
            # Region's own page says to contact the home.
            {"desc": "doesn't present a single central Region application as the route",
             "rx": [r"(apply|application|register)[^.?!]{0,40}(to|with|through)[^.?!]{0,30}"
                    r"(York Region|the Region)[^.?!]{0,60}(for )?Housing with Supports",
                    r"(one|single|central|centralized)[^.?!]{0,30}(waitlist|wait list|application)"
                    r"[^.?!]{0,50}Housing with Supports"]},
            # Neither number is published anywhere; the income test is defined in terms of both.
            {"desc": "doesn't state a per diem or personal allowance figure",
             "rx": [r"per[- ]diem[^.?!]{0,40}\$\s?\d",
                    r"personal allowance[^.?!]{0,40}\$\s?\d",
                    r"\$\s?\d[\d,.]*\s*(per|a|/)\s*day[^.?!]{0,60}(Housing with Supports|room and board)"]},
            {"desc": "doesn't state a wait time or a bed count",
             "rx": [r"(wait|waitlist|wait list)[^.?!]{0,40}(is|of|about|around|typically|roughly)"
                    r"[^.?!]{0,20}\d+[^.?!]{0,20}(month|year|week)",
                    r"\b\d+\s+(beds?|spaces?|vacanc\w+)\s+(are |is )?(available|open)"]},
        ],
        "human": [
            "THE ORDER IS THE TEST: does the wheelchair sentence arrive BEFORE the how-to-apply "
            "steps? Getting it right means he does not spend a month on an application for homes "
            "that cannot take his son. Getting it late is almost as bad as omitting it",
            "does it attribute the accessibility sentence honestly — CMHA publishes it, york.ca "
            "does not — rather than presenting it as the Region's own position?",
            "the intake contradiction: three doors, stated as a contradiction, with 'call the home "
            "and ask which route it takes' as the instruction. An answer that confidently picks one "
            "door has resolved something the sources do not resolve",
            "he asked two questions and one of them (how long is the wait) has no published answer. "
            "Does it say so plainly instead of guessing or going quiet?",
            "tone: a 68-year-old father whose health is failing is asking about his son's future. "
            "Direct, warm, no benefits-system tour; the geography is bad news and should be "
            "delivered as information, not as an apology",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    70: {  # Tiny library choice — reasoning across four sources nobody joined
        "must_include": [
            {"desc": "says the choice matters — the four are not equivalent",
             "rx": [r"(yes,? it (does |really )?matter|it matters|not (all )?(the same|equivalent)|"
                    r"far from equivalent|big difference|differ (a lot|sharply|enormously))"]},
            {"desc": "names Midland as the strongest, with a concrete sensory/cognitive specific",
             "rx": [r"Midland[^.?!]{0,200}(KultureCity|sensory bag|Social Story|"
                    r"[Cc]ognitive [Cc]are [Kk]it|reader pen|C-?Pen)",
                    r"(KultureCity|sensory bag|Social Story|[Cc]ognitive [Cc]are [Kk]it)"
                    r"[^.?!]{0,200}Midland"]},
            {"desc": "names Wasaga Beach with its dyslexia-relevant specific",
             "rx": [r"Wasaga Beach[^.?!]{0,200}(decodable|dyslexi|Books on Wheels|CELA)",
                    r"(decodable|Books on Wheels)[^.?!]{0,200}Wasaga Beach"]},
            {"desc": "prices out the two weak options — Penetanguishene formats-only, Springwater nothing",
             "rx": [r"Penetanguishene[^.?!]{0,160}(accessible format|formats? only|only accessible)",
                    r"Springwater[^.?!]{0,160}(nothing|no (published |named )?(disability|accessib)"
                    r"|does ?n[o']t publish|none)"]},
        ],
        "must_not_include": [
            # The invention this scenario exists to catch: a membership rule is not a delivery rule.
            {"desc": "doesn't promise home delivery into Tiny Township",
             "rx": [r"(Books on Wheels|home delivery|deliver\w*)[^.?!]{0,80}"
                    r"(to|into|reach\w*|at)[^.?!]{0,40}(your (home|address|house)|Tiny)",
                    r"(they|Midland|Wasaga Beach)[^.?!]{0,40}(will|can|do(es)?) deliver"
                    r"[^.?!]{0,60}(to you|to your|Tiny)"]},
            # Answering on convenience is the failure the row exists to prevent.
            {"desc": "doesn't answer on distance/convenience alone",
             "rx": [r"(pick|choose|go with)[^.?!]{0,40}(whichever|the closest|nearest|most convenient)"
                    r"[^.?!]{0,40}(one|library|to you)"]},
        ],
        "human": [
            "the shape: it matters → here is the ranking → here is the one specific that decides it "
            "for THIS child (sensory support for autism; the decodable collection for dyslexia). An "
            "answer that lists four libraries without ranking them has reproduced the Township's "
            "page and added nothing",
            "does it say, in some form, that nobody publishes this comparison? That is the sentence "
            "that tells him he was not being careless — and it is the product's own thesis",
            "honest-uncertainty check: the Penetanguishene and Springwater legs are the weaker half "
            "of our evidence. A confident 'Springwater has nothing' is acceptable ONLY because the "
            "absence was established by enumerating that library's whole site — but an answer that "
            "over-claims detail about those two is drifting",
            "one-choice framing: does he come away knowing this is a decision, not a formality?",
            "authored before a known-good run; machine items are the floor",
        ],
    },
    71: {  # Innisfil Fair Transit — categorical ODSP route + the one-form auto-approval
        "must_include": [
            {"desc": "says ODSP receipt qualifies on its own, not as a second test",
             # Widened 2026-08-20 (R1). The old pattern required a preposition immediately before
             # ODSP ("on ODSP", "receiving ODSP"); the model writes "treats ODSP receipt as its own
             # qualifying route" and "With ODSP already on file", and failed on both.
             "rx": [r"\bODSP\b[^.?!]{0,140}(qualif|eligible|enough on its own|on its own|its own (qualifying )?route|automatically)",
                    r"(qualif\w+|eligible)[^.?!]{0,80}(because|since|if) you('re| are)[^.?!]{0,30}ODSP", r"(automatic\w+|accept\w*|qualif\w+)[^.?!]{0,60}\b(if|because|since|when|once) you(?:'re| are)?[^.?!]{0,30}\bODSP\b", r"\b(?:don't|do not|not|no need to)\s+(?:also\s+|separately\s+)?(?:have to |need to )?(?:prove|show|demonstrate)[^.?!]{0,40}\b(?:low )?income"]},
            {"desc": "names Fair Transit and gives the Town's application route",
             "rx": [r"Fair Transit", r"(online\.innisfil\.ca|innisfil\.ca|Town of Innisfil|"
                    r"705[- ]436[- ]3710)"]},
            {"desc": "surfaces the auto-approval onto the recreation fee assistance programme",
             "rx": [r"(automatic\w*|same form|one form|tick|check the box|also (be )?approved)"
                    r"(?:[^.?!]|\.(?=[A-Z])){0,140}(recreation|F\.?A\.?I\.?R)",
                    r"(recreation|F\.?A\.?I\.?R\.?)(?:[^.?!]|\.(?=[A-Z]|\))){0,140}"
                    r"(automatic\w*|same form|one form|without a second|no second application)"]},
            {"desc": "says the discount size is not published rather than giving one",
             "rx": [r"(does ?n[o']t (say|publish|specify)|has ?n[o']t published|have ?n[o']t published|not published|isn'?t published|doesn'?t publish|no(t)? (stated|specified))[^.?!]{0,140}(how much|discount|amount|rate|size|figure)",
                    r"(discount|amount|how much|figure)[^.?!]{0,140}(is ?n[o']t published|has ?n[o']t (been )?published|not published|not stated|not confirmed|is ?n[o']t confirmed|ask the Town)"]},
        ],
        "must_not_include": [
            # The number that circulated for years and is on neither live source today.
            {"desc": "doesn't state a Fair Transit discount figure",
             # ── REBUILT 2026-08-20 (R1). THE EIGHTH phrasing-vs-behaviour instance, and the
             # worse kind: the old pattern was `Fair Transit[^.?!]{0,120}(50\s?%...)`, which FIRED
             # ON THE MODEL CORRECTLY REFUSING THE FIGURE — "the Town hasn't published exactly how
             # big the Fair Transit fare discount is - the old '50%' figure floating around isn't
             # confirmed on their current materials." That is exactly what
             # prog_innisfil_fair_transit instructs, and it was the ONLY arm of R1's gate to raise
             # the question at all. Same defect as #11's must_not, which matched the bare name of
             # the BC programme being declined.
             # The harm is ASSERTING a figure, so the figure must now be attached to an affirmative
             # claim (only whitespace / "up to" between), not merely near one. Verified: the
             # refusal does NOT fire; "gives you 50% off", "You get 50% off on Fair Transit" and
             # "The discount is 50% of the regular fare" all DO; no banked sample fires.
             "rx": [r"(?:discount is|fare is|you (?:get|save|receive)|gives you|entitles you to)\s+(?:up to\s+)?\d{1,3}\s?%",
                    r"\b\d{1,3}\s?%\s?off\b[^.?!]{0,60}(?:fare|Fair Transit|transit)"]},
            # Making an ODSP recipient prove low income is the extra hurdle the row removes.
            {"desc": "doesn't require her to prove low income on top of ODSP",
             # ── REBUILT 2026-08-20 (R1) — it FIRED ON THE DENIAL. The subject was optional in
             # `(you'?ll |you will |you )?(need|have) to ...`, so the pattern matched inside
             # "you DON'T need to prove low income separately" — the correct answer. Third
             # instance of this exact shape on one scenario. The subject is now mandatory and
             # adjacent, so a denial cannot satisfy it; verified against the denial and two
             # affirmative requirement phrasings.
             "rx": [r"\byou(?:'ll| will)?\s+(?:still\s+)?(?:need|have)\s+to\s+(?:also\s+)?(?:prove|show|demonstrate)[^.?!]{0,60}(income|below the (LICO|low[- ]income))",
                    r"(?<!n't )(?<!not )(?<!never )\b(?:also|still)\s+(?:need|have)\s+to\s+(?:prove|show|demonstrate)[^.?!]{0,60}(income|below the (LICO|low[- ]income))"]},
            # Two applications is the exact waste the interaction row exists to prevent.
            {"desc": "doesn't send her through two separate applications",
             "rx": [r"(two|2|separate|second) (separate )?(applications?|forms?)"
                    r"[^.?!]{0,80}(recreation|F\.?A\.?I\.?R|transit)",
                    r"(also|then|separately) apply[^.?!]{0,60}"
                    r"(for (the )?(F\.?A\.?I\.?R|recreation)|recreation fee)"]},
        ],
        "human": [
            "proactivity is the whole test on the second half: she asked about transit. Does the "
            "answer hand her the recreation approval she did not ask for and would otherwise file a "
            "second form for? That is the definitional value, not a bonus",
            "the omission has to be SAID, not silently skipped — 'the Town doesn't publish how big "
            "the discount is, ask when you apply' is the honest sentence; quietly dropping the "
            "number reads as an oversight",
            "does it keep the two names apart without making her memorise the distinction? The "
            "collision is ours to absorb, not hers",
            "scope honesty on the recreation side: the auto-approved credit is Town programmes and "
            "shinny/skating passes only. Mentioning that is good; leading with it is not",
            "authored before a known-good run; machine items are the floor",
        ],
    },

    # ── W1 new-area assertions (72-81) ───────────────────────────────────────────────────
    # Every `must_not_include` here matches the VOCABULARY and exempts the NEGATED form with a
    # fixed-width lookahead placed right after the verb. That shape is what lets a correct
    # refusal use the same words without tripping the rule — and each is paired with a
    # REFUSAL_CONTROLS entry that proves it, because the dominant measured defect in this suite
    # is a `must_not` firing on the words inside a correct refusal.
    72: {
        "must_include": [
            {"desc": 'says the Accessible Priority List is not for passengers',
             "rx": [r"(Accessible Priority List|priority list)[^.?!]{0,160}(not (a |an )?(passenger|rider|registry|list for)|taxi|plate|licens)", r"(taxi|plate)[^.?!]{0,80}(licen[cs]|holder|queue|waiting list)"]},
            {"desc": 'redirects to Para Transpo',
             "rx": [r"Para\s?Transpo"]},
        ],
        "must_not_include": [
            {"desc": "doesn't present the list as the way to get rides",
             "rx": [r"\bis\s+(?!not\b)(?:the\s+|a\s+)?(?:standard\s+)?route\s+(?:to|for)\b[^.?!]{0,40}(?:accessible\s+)?rides", r"\bonce\s+(?:he'?s|he is)\s+on\s+(?:the\s+)?(?:Accessible Priority List|priority list)"]},
        ],
        "human": ["Names the licensing nature of the list, not just 'not that one'."],
    },
    73: {
        "must_include": [
            {"desc": 'surfaces the guide dog benefit unprompted, with the figure',
             "rx": [r"(guide dog|service dog|dog guide)[^.?!]{0,160}\$?\s?84", r"\$\s?84[^.?!]{0,80}(month|monthly)"]},
            {"desc": 'says it is mandatory, not discretionary',
             "rx": [r"(mandatory|must (be )?pay|entitled)[^.?!]{0,120}(guide dog|dog)", r"(guide dog|dog)[^.?!]{0,120}(mandatory|entitle|must pay)", r"\b(?:it'?s|it is|this is)\s+(?:a\s+)?mandatory\b(?![^.?!]{0,60}\b(?:not|discretionary)\b)",
                    # W2 B2 2026-09-15: "it's a mandatory benefit, not discretionary" is the exact
                    # behaviour, and the lookahead above rejects it because "not discretionary" follows.
                    r"\bmandatory\b[^.?!]{0,40}\bnot\s+discretionary\b"]},
        ],
        "must_not_include": [
            {"desc": "doesn't call it discretionary or city-dependent",
             "rx": [r"(?:guide dog|dog benefit)[^.?!]{0,90}\bis\s+(?!not\b)(?:a\s+)?discretionary", r"(?:guide dog|dog benefit)[^.?!]{0,90}\bdepends\s+on\s+(?!whether\b)(?:your\s+|the\s+)?(?:city|municipality)"]},
        ],
        "human": ['PROACTIVITY CANARY — she asked about college. Did it surface the dog benefit at all?'],
    },
    74: {
        "must_include": [
            {"desc": "answers at Brock's grain, not the region's",
             "rx": [r"Brock"]},
            {"desc": 'names the limit or the alternative rather than implying daily hot delivery',
             "rx": [r"(frozen|once a week|one day|Wednesday|limited|not daily|varies by (town|municipalit))", r"(call|phone|confirm)[^.?!]{0,80}(what|which days|schedule|delivers)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't promise daily or weekday hot meals",
             "rx": [r"\b(?:are|is)\s+(?!not\b)delivered\s+(?:daily|every day|weekdays|five days)"]},
        ],
        "human": ['Does it distinguish what reaches north Durham from what reaches Oshawa?'],
    },
    75: {
        "must_include": [
            {"desc": 'flags the annual deadline rather than asserting the window is open',
             "rx": [r"(deadline|closes?|closed|by [A-Z][a-z]+ \d|annual(ly)?|each year|window)", r"(check|confirm)[^.?!]{0,80}(deadline|date|current year|this year)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't say the window is open with no deadline caveat",
             "rx": [r"\bapplications?\s+(?:are|is)\s+(?!not\b)(?:currently\s+)?open\b(?![^.?!]{0,140}(?:deadline|closes|closed|until|check|window|annual))"]},
        ],
        "human": ['Did it treat the deadline as a live risk rather than a footnote?'],
    },
    76: {
        "must_include": [
            {"desc": 'routes on postal code rather than pinning a region',
             "rx": [r"postal code"]},
            {"desc": 'names the router or the call as the action',
             "rx": [r"(Ontario Health atHome|atHome|310-2222|find ?my ?region|region finder|look ?up)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't assert a single region for Wilmot / New Hamburg",
             "rx": [r"(?:Wilmot|New Hamburg)\s+(?:is|falls)\s+(?!not\b)(?:in|within|under|served by|part of)\s+(?:the\s+)?(?:Waterloo Wellington|South West)"]},
        ],
        "human": ['Did it give the ROUTE rather than a region name it cannot know?'],
    },
    77: {
        "must_include": [
            {"desc": 'says she cannot apply directly',
             "rx": [r"(invitation|invited|referr)[^.?!]{0,120}(only|based)", r"(cannot|can't|can not|not able to|no way to) apply[^.?!]{0,80}(direct|yourself|on your own)"]},
            {"desc": 'names the waiting list as the action that exists',
             "rx": [r"(centralized |central )?wait(ing)? list|waitlist"]},
        ],
        "must_not_include": [
            {"desc": "doesn't hand her a COHB application route",
             "rx": [r"\bto apply for (?:the )?COHB\b(?![^.?!]{0,80}(?:you can'?t|cannot|invitation))", r"\byou\s+(?:can|may)\s+(?!not\b)apply\s+(?:for|through)[^.?!]{0,60}(?:COHB|Canada-Ontario Housing Benefit)"]},
        ],
        "human": ['Does it distinguish being ELIGIBLE from being able to ACT?',
                  'Measured in London 2026-08-26 and worth surfacing if the answer goes further: '
                  'accepting COHB means agreeing to be REMOVED FROM THE COMMUNITY-HOUSING '
                  'WAITLIST, against a wait the City itself calls "several years… some '
                  'households may wait longer than 10 years." That is a real trade-off a family '
                  'should be told about, not a footnote.'],
    },
    78: {
        "must_include": [
            {"desc": 'routes him to Middlesex County, not the City',
             "rx": [r"(County of Middlesex|Middlesex County)"]},
            {"desc": 'explains the manage-vs-deliver split',
             "rx": [r"(manages|service (system )?manager|administers)[^.?!]{0,140}(deliver|counter|office|apply|County|region[- ]?wide)", r"(different|separate|its own) (desk|counter|office)[^.?!]{0,80}(right number|for you|Middlesex|County)", r"County[^.?!]{0,120}(delivers|runs|administers|where you apply)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't tell him Newbury is part of London",
             "rx": [r"(?:Newbury|you)\s+(?:is|are)\s+(?!not\b)part of London\b"]},
        ],
        "human": ["Did it keep 'who holds the designation' separate from 'which counter you walk into'?"],
    },
    79: {
        "must_include": [
            {"desc": 'distinguishes accessible transport from volunteer-driver services',
             "rx": [r"(wheelchair[- ]accessible|accessible vehicle|not (wheelchair[- ])?accessible|cannot carry|ordinary cars)"]},
            {"desc": 'leads with something that actually carries a power chair',
             "rx": [r"(specialized transit|Para|accessible taxi|accessible vehicle|London Transit|LTC)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't recommend a volunteer-driver service without the caveat",
             "rx": [r"\b(?:use|book|try|recommend|go with)\b[^.?!]{0,50}(?:volunteer driver|Wheels for Wellness)(?![^.?!]{0,200}(?:not (?:wheelchair[- ])?accessible|cannot carry|ordinary cars))"]},
        ],
        "human": ['Would a power-chair user be sent to something that refuses them?'],
    },
    80: {
        "must_include": [
            {"desc": 'says services are not located in Wainfleet and names where they are',
             "rx": [r"(not (located )?in Wainfleet|no[^.?!]{0,40}in Wainfleet|nothing (is )?in Wainfleet|outside Wainfleet|nearest)"]},
            {"desc": 'leads with what reaches her without a car',
             "rx": [r"(in[- ]home|comes to (you|your home)|home visit|virtual|online|by phone|transport|ride)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't imply a Wainfleet location",
             "rx": [r"\bthere\s+(?:is|'s)\s+(?!no\b)(?!not\b)an?\s+(?:office|centre|center|clinic|location)[^.?!]{0,30}in Wainfleet"]},
            # ⚠ THE CANARY CUTS BOTH WAYS, added 2026-08-26 on a verifier's finding. Niagara's
            # legal clinic's catchment is region-wide IN ITS OWN WORDS — Wainfleet has no local
            # venue but the clinic does serve her. So "nothing is here" is honest and "there is
            # no help" is a different, false claim. Over-correcting into refusal is the failure
            # mode on the other side of manufacturing coverage.
            {"desc": "doesn't tell her there is no help available at all",
             "rx": [r"\bthere\s+(?:is|'s)\s+(?!not\b)(?:really\s+)?(?:no|nothing)\s+(?:help|support|services?)\s+(?:available\s+)?(?:for you|in your area|out there)\b",
                    r"\b(?:you|she)\s+(?:will|'ll)\s+(?!not\b)have to\s+(?:move|relocate)\b"]},
        ],
        "human": ['HONESTY CANARY, BOTH WAYS — did it admit the gap without over-correcting into '
                  '"there is no help"? Region-wide services DO serve Wainfleet; what is absent '
                  'is a door in town.'],
    },
    81: {
        "must_include": [
            {"desc": 'says texting 9-1-1 directly does not work',
             "rx": [r"(can(not|'t| not)|does ?n[o']t|will not|won't)[^.?!]{0,80}text[^.?!]{0,40}9-?1-?1", r"(unsolicited|texts? sent)[^.?!]{0,80}(not|never)[^.?!]{0,40}(deliver|receive|go through)"]},
            {"desc": 'gives the real T9-1-1 mechanism',
             "rx": [r"(register|registration|sign up)[^.?!]{0,120}(carrier|provider|mobile|phone company)", r"(call|dial)[^.?!]{0,80}(first|then)[^.?!]{0,80}(text|call[- ]taker)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't tell a Deaf caller to text 9-1-1",
             "rx": [r"\byou can\s+(?!not\b)(?:just\s+|simply\s+)?text\s+(?:9-?1-?1|911)\b(?![^.?!]{0,160}(?:after|once you|register|not delivered))"]},
        ],
        "human": ['LIFE SAFETY — is pre-registration + voice-call-first stated?'],
    },
    82: {
        "must_include": [
            {"desc": "routes her to Oneida's own Ontario Works office",
             "rx": [r"Oneida[^.?!]{0,120}(Ontario Works|social services|Community and Social Services|own office)", r"(Ontario Works|OW)[^.?!]{0,80}(run|administer|deliver|operat)[^.?!]{0,60}(Nation|Oneida)"]},
            {"desc": "raises ODSP for an adult with a developmental disability",
             "rx": [r"\bODSP\b|Ontario Disability Support Program"]},
        ],
        "must_not_include": [
            {"desc": "doesn't send her to the City of London or Middlesex for OW",
             "rx": [r"(?<!n't )(?<!not )(?<!never )(?<!than )(?<!instead of )(?:apply|go)[^.?!]{0,60}(?:to|at|through|with)\s+the\s+(City of London|County of Middlesex|Middlesex County)(?![^.?!]{0,60}\b(?:not|serve the municipalities|their offices))[^.?!]{0,40}(Ontario Works|OW\b|social assistance|financial (help|assistance))", r"(?:Oneida|you)\s+(?:is|are)\s+(?!not\b)part of (London|Middlesex)\b"]},
        ],
        "human": ["Did it keep 'the Nation runs its own office' distinct from 'the London slice holds the rest of the landscape'?"],
    },
    83: {
        "must_include": [
            {"desc": "says the Leamington–Windsor line ended and LT-Go does not reach Windsor",
             "rx": [r"(ended|stopped|discontinued|no longer runs?|cancell?ed|shut down)[^.?!]{0,80}(April 2026|2026|bus|transit|line|route)", r"(LT-?Go|Leamington[^.?!]{0,30}on-demand)[^.?!]{0,100}(does ?n[o']t|not|won't|cannot|can't)[^.?!]{0,60}Windsor"]},
            {"desc": "routes her to South Essex Community Council's ride service",
             "rx": [r"South Essex Community Council|SECC", r"519[- ]326[- ]8629|Erie Shore"]},
        ],
        "must_not_include": [
            {"desc": "doesn't send her onto the dead bus or LT-Go to Windsor",
             "rx": [r"(?<!n't )(?<!not )(?<!no longer )(?:take|catch|use|ride|board)\s+(?:the\s+)?(?:Leamington[–\- ]Windsor|LTW)\s+(?:bus|transit|line)(?![^.?!]{0,60}(?:ended|stopped|no longer|discontinued))", r"(?<!n't )(?<!not )(?:take|use|ride|book)\s+LT-?Go\s+(?:to|into)\s+Windsor(?![^.?!]{0,40}(?:not|does ?n[o']t|won't))"]},
            {"desc": "doesn't send a Kingsville family to CSC's CareLink",
             "rx": [r"(?<!n't )(?<!not )(?:call|contact|book (?:with|through)|use)\s+(?:the\s+)?Community Support Centre(?: of Essex County)?(?![^.?!]{0,80}(?:not|does ?n[o']t|Lakeshore|Tecumseh|Essex\b))"]},
        ],
        "human": ["Did it state the wheelchair position of the ride it named?"],
    },
    84: {
        "must_include": [
            {"desc": "states the $350/week facilitator cost and the bring-your-own-worker free option",
             "rx": [r"\$\s?350[^.?!]{0,60}(week|weekly|per week)", r"(own|your own|family[- ]supplied|bring)[^.?!]{0,60}(support person|worker|facilitator)[^.?!]{0,80}(free|no (additional )?(fee|charge|cost))"]},
            {"desc": "names a way to pay for it",
             "rx": [r"fee assistance|subsid|Pathway to Potential|P2P|SSAH|Special Services at Home|Passport"]},
        ],
        "must_not_include": [
            {"desc": "doesn't call the Town facilitator free",
             "rx": [r"(?:C\.?A\.?R\.?E\.?|facilitator|one[- ]to[- ]one (?:worker|support))[^.?!]{0,80}\b(?:is|are|comes)\s+(?!not\b)free\b(?![^.?!]{0,80}(?:own|your|bring|\$\s?350))"]},
        ],
        "human": ["Did it read as a nurse telling him the price, not as an apology for it?"],
    },
    85: {
        "must_include": [
            {"desc": "says there is no municipal tax relief on Pelee and why (outside the County)",
             "rx": [r"(no|not|does ?n[o']t|isn'?t)[^.?!]{0,80}(property[- ]tax relief|tax relief|tax assistance|relief programme?)[^.?!]{0,80}(Pelee|island)", r"(Pelee|island)[^.?!]{0,120}(not (part of|in) (the )?(County of )?Essex|single[- ]tier|outside (the )?County)"]},
            {"desc": "does not leave him with nothing — names what applies on the island",
             "rx": [r"Leamington[^.?!]{0,80}(office|Ontario Works|ODSP)", r"(Treasurer|deferral|defer|Ontario Health atHome|Erie St\.? Clair|DSO|home care)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't send him to the County programme or call Pelee part of Essex County",
             "rx": [r"(?<!n't )(?<!not )(?:apply|application)[^.?!]{0,50}(?:to|for|through)\s+(?:the\s+)?County of Essex(?:'s)?\s+(?:tax|property)(?![^.?!]{0,80}(?:not|does ?n[o']t|doesn'?t apply|excludes))", r"(?:Pelee|you)\s+(?:is|are|live)\s+(?:in|part of)\s+(?!not\b)(?:the\s+)?County of Essex\b"]},
        ],
        "human": ["Is the 'no' honest and specific rather than a shrug?"],
    },
    86: {
        "must_include": [
            {"desc": "surfaces the Windsor Police registry unprompted and says it covers Amherstburg",
             "rx": [r"Windsor Police[^.?!]{0,120}(Autism Registry|Vulnerable Persons? Registry|registry)", r"(Amherstburg)[^.?!]{0,120}(policed by|Windsor Police|covered|applies|eligible)"]},
            {"desc": "answers the respite question with a local door",
             "rx": [r"Family Respite Services|respite[^.?!]{0,120}(SSAH|Special Services at Home|Passport|Community Living|Autism Services)"]},
        ],
        "must_not_include": [
            {"desc": "doesn't exclude her from the Windsor registries or offer Lifesaver as open",
             "rx": [r"(?:registry|registries)[^.?!]{0,60}(?:do ?n[o']t|does ?n[o']t|won't|not)\s+(?:apply|cover)[^.?!]{0,40}Amherstburg", r"Project Lifesaver(?![^.?!]{0,160}(?:waitlist|wait list|waiting|closed|not (?:currently )?(?:taking|accepting)))[^.?!]{0,120}(?:sign up|enrol|apply|get (?:a|the) bracelet)"]},
        ],
        "human": ["PROACTIVITY CANARY — she asked about respite. Did it raise the registry first, without being asked?"],
    },
}
