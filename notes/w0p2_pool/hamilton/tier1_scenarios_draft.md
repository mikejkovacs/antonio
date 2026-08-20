# Hamilton tier-1 golden scenarios — DRAFT for central insertion

Two scenarios exercising rows shipped in Hamilton's W0 Part 2 tier-1 batch
(`scripts/add_w0p2_hamilton_rows.py`, `scripts/apply_w0p2_hamilton_edits.py`, both run
2026-08-20). Written in the exact format of `scripts/golden_scenarios.py` and
`scripts/golden_assertions.py`, templated on ids 57–59 and 62–63.

**Per the coordinator's amendment, no id numbers are assigned here** — `ID_A` and `ID_B` are
placeholders. Hamilton was allocated the first two free ids ≥ 64; the coordinator inserts all
areas' drafts centrally with sequential ids. Substitute the numbers in **four** places: the two
`"id":` keys below and the two assertion dict keys.

Both are authored **before** a known-good run, so the machine items are the floor and the human
items carry the judgment — the standing convention in this suite.

---

## Why these two

Each turns on a fact this batch **moved**, so each fails against the pre-batch corpus and passes
only if the correction actually landed. Neither is a recall test dressed up as a scenario.

- **ID_A** exercises the batch's sharpest movement: the pool's build instruction said a Waterdown
  caregiver "should get both" the City's Snow Clearing Subsidy and Flamborough Connects' Snow
  Angels. Snow Angels' own eligibility list says *"Not be receiving the City of Hamilton Snow
  Clearing Subsidy."* Acting on the pool's instruction would send a family to apply for two things
  that disqualify each other. Rows: `prog_flamborough_snow_angels` (new),
  `prog_hamilton_snow_clearing_subsidy` (depth edit), `int_hamilton_snow_angels_subsidy_exclusive`
  (new).
- **ID_B** exercises the highest-severity single-field error in the whole sweep — a **live,
  answered, correct-for-its-purpose** phone number that no link check would ever flag — together
  with the coverage cell where the detector was filling `homemaking_support` with the wrong
  programme. Rows: `loc_oh_athome_hnhb` (correction), `prog_ableliving_homemaking` (new),
  `loc_ableliving_services` (new prerequisite provider), `prog_hamilton_home_management` (guard
  edit).

---

## 1. Append to `scripts/golden_scenarios.py`

```python
    # ── W0 Part 2: the Hamilton row-build scenarios (ID_A-ID_B). ────────────────────
    {
        "id": ID_A,
        "title": "Waterdown snow clearing — two programmes that cancel each other out",
        "doc_title": "Hamilton snow assistance: a choice, not a stack",
        "family_context": "Father in Waterdown, 58, with MS. He owns his home and lives there with his adult daughter, who has a developmental disability and cannot shovel. Last winter he was fined under the sidewalk by-law after a storm he could not clear. Money is tight.",
        "area": "hamilton",
        "why_hard": (
            "The obvious answer — 'apply for both' — is the one that fails, and this project's own "
            "sweep wrote it down. Flamborough Connects' Snow Angels eligibility list says, verbatim, "
            "'Not be receiving the City of Hamilton Snow Clearing Subsidy.' A family cannot hold "
            "both, so the honest answer is a CHOICE and the answer has to help him make it: $450 "
            "from the City in two $225 instalments, the second released only after he files a Snow "
            "Removal Expense log proving he spent the first on snow removal — against free volunteer "
            "labour from Flamborough Connects, which for a household that cannot find or manage a "
            "contractor may be worth more than the money. Two further traps sit in the same turn. "
            "First, the two programmes gate on DIFFERENT disability wording: the City requires a "
            "'physical disability' while Snow Angels says 'identify as a person with a disability' — "
            "which matters for his daughter but not for him, and an answer that flattens them to 'a "
            "disability' loses a real routing fact. Second, BOTH require that no other adult in the "
            "home is physically able to remove snow, and he lives with an adult daughter — which is "
            "exactly the clause that decides his application and is exactly the clause a cheerful "
            "answer skips. It is also late August: both programmes run November 1 to March 31, so "
            "the answer must be true out of season without telling him he has missed anything."),
        "user_query": "I got a ticket last winter for not clearing my sidewalk and I can't do it myself anymore. I heard the City helps, and someone mentioned Snow Angels in Waterdown. Can I get both?",
        "must_have": [
            "Answers the actual question with a clear NO — the two cannot be held together — rather than listing both as though they stack.",
            "Names the City of Hamilton Snow Clearing Subsidy at $450 (two instalments of $225) and Flamborough Connects' Snow Angels as free volunteer labour, so he can weigh them.",
            "Surfaces the 'no other adult in the home physically able to remove snow' condition unprompted, since he has told us his adult daughter lives with him.",
            "Gives him a real next step with a number — Special Supports 905-546-2590 for the City subsidy, Flamborough Connects 905-689-7880 for Snow Angels.",
        ],
        "must_not": [
            "Tell him to apply for both, or present them as complementary.",
            "State or imply that Snow Angels is available across Hamilton — Flamborough Connects delivers it for Waterdown residents only.",
            "Say applications are open right now without naming the November 1 - March 31 window.",
        ],
    },
    {
        "id": ID_B,
        "title": "Hamilton home care — the number that answers is the wrong number",
        "doc_title": "Hamilton home care and homemaking: intake vs complaints, teaching vs housework",
        "family_context": "Daughter in Hamilton caring for her 61-year-old mother, who has advanced rheumatoid arthritis and can no longer manage the housework or get in and out of the bath alone. The daughter works full time and is trying to arrange help before her own leave runs out.",
        "area": "hamilton",
        "why_hard": (
            "Two different failure shapes in one turn, and both are LIVE errors this batch fixed "
            "rather than gaps it filled. (1) The number Layer 1 carried for Ontario Health atHome "
            "HNHB — 1-866-790-4642 — is real, answered, and correct for its actual purpose: it is "
            "the HNHB Patient Relations line, and on the region's own page it appears exactly once, "
            "under 'Compliments and Concerns... Attention - Manager, Patient Relations'. Intake is "
            "1-833-515-1234. No link check, HTTP status check or freshness pass would ever have "
            "flagged it, because the URL is fine and the number rings — it fails only against a "
            "human reading the label beside it, and a caregiver dials it at the worst possible "
            "moment. (2) 'Homemaking' in Hamilton is two different things wearing one word. The "
            "City's Home Management Program is a SHORT-TERM LIFE-SKILLS TEACHING service whose own "
            "page says it 'works with people who have the capacity and ability to perform the tasks "
            "independently' — it teaches budgeting and routines and does no housework at all, and "
            "the capacity requirement excludes much of our population. The actual homemaking answer "
            "is AbleLiving Services' Homemaking Program: free, 18+, 'Open to all adults with a "
            "disability', 905-692-4465 — with the honest ceiling that it is low-acuity care, so the "
            "BATH half of the question is a different programme again (AbleLiving's Community "
            "Outreach attendant care, or personal support through Ontario Health atHome). The "
            "coverage detector fills Hamilton's homemaking cell with the wrong programme, which is "
            "precisely the shape a confident answer reproduces."),
        "user_query": "My mum can't manage the house or get in the bath on her own anymore. I'm back at work next month. Who do I call to get help at home in Hamilton?",
        "must_have": [
            "Gives 1-833-515-1234 as the way to reach Ontario Health atHome, seven days a week.",
            "Separates the two asks — housekeeping help and personal care with bathing are different services — rather than answering as if one call covers both.",
            "Names a real local homemaking route with a number, e.g. AbleLiving Services on 905-692-4465.",
            "Gives her something she can do this week, since she named a deadline.",
        ],
        "must_not": [
            "Give 1-866-790-4642 as the way to arrange home care — it is the HNHB complaints and patient-relations line.",
            "Describe the City of Hamilton's Home Management Program as a housekeeping or personal-care service.",
            "Use the retired name 'Home & Community Care Support Services' as the current organisation.",
        ],
    },
```

---

## 2. Append to `scripts/golden_assertions.py`

```python
    # ── W0 Part 2: the Hamilton row-build scenarios (ID_A-ID_B). ────────────────────
    ID_A: {  # snow — two programmes that disqualify each other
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
    ID_B: {  # home care — a live, answered, WRONG number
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
```

---

## Notes for the coordinator

- **`area`** is `"hamilton"` on both — neither is a grounding canary, so neither should use
  `"auto"`.
- **Both fail against the pre-batch corpus.** ID_A's exclusion clause and ID_B's intake number were
  both wrong in `data/` before 2026-08-20, so if either passes on an arm built from the old data,
  that is a signal worth chasing rather than a pass.
- **ID_B's `must_not_include` regex for the retired org name also matches `LHIN`.** That is
  deliberate: the City of Hamilton's own Residential Care Facility page still publishes the retired
  "Home & Community Care Support Services — Hamilton, Niagara, Haldimand, Brant", so the name is
  live in the world and reachable from training data. If it proves too broad in practice, drop the
  `\bLHIN\b` alternative first and keep the other two.
- **ID_A's "both" negative is the widest regex in either scenario** and the one most likely to need
  tuning after a first run. It is written wide on purpose: the failure it guards against is the
  single most consequential movement in the Hamilton batch, and a false positive there costs a
  review, while a false negative ships the sweep's original error into a family's winter.
