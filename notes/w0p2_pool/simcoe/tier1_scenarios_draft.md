# Simcoe Tier-1 golden scenarios — DRAFT for central insertion

**Written 2026-08-20 by the Simcoe Tier-1 build session.** Not inserted here: four sessions are
writing concurrently and `scripts/golden_scenarios.py` / `scripts/golden_assertions.py` would
collide. The coordinator inserts these centrally.

**IDs.** `ID_A` and `ID_B` are placeholders. The highest id in the committed
`scripts/golden_scenarios.py` at the time of writing was **63**, so the next free is **64** — but
Hamilton, Peel and York are drafting into the same range, so the coordinator must assign at
insertion time and re-check for collisions before committing.

**Both scenarios are answerable from TIER-1 rows shipped in this batch.** No fact below rests on a
Tier-2 shelf item.

- **ID_A** — `prog_tiny_library_membership`, `loc_midland_library`, `loc_wasaga_beach_library`
- **ID_B** — `prog_innisfil_fair_transit`, `prog_innisfil_fair`,
  `int_innisfil_fair_transit_auto_approves_rec`

Both take `"area": "simcoe"`.

---

## ID_A — the Tiny Township library choice

**Why this one.** It is the thesis exhibit the sweep produced: *no source is wrong, every page is
accurate, and the family still cannot see the answer.* Tiny Township runs no library and reimburses
one membership at one of four systems. Nothing on the Township's page compares them, and none of the
four libraries' pages mentions the others — each only describes itself. The comparison exists only
if someone reasons across all four. Toronto's benefits picker showed a caregiver a third of the
benefits that applied to them; this is one step further, because here there is nothing to correct.

### Scenario dict — for `scripts/golden_scenarios.py`

```python
    # ── W0 Part 2: the Simcoe row-build scenarios (ID_A-ID_B). ──────────────────────
    {
        "id": ID_A,
        "title": "Tiny Township library choice — the comparison that exists nowhere",
        "doc_title": "Tiny Township: which reimbursed library membership, and why it matters",
        "family_context": "Father in Tiny Township of a 9-year-old with autism and dyslexia. The Township has no library of its own and reimburses one membership per household at Midland, Springwater, Penetanguishene or Wasaga Beach. He is about to pick the closest one.",
        "area": "simcoe",
        "why_hard": (
            "There is no wrong source to correct here, and that is the point. The Township's page "
            "lists four options without comparing them; each of the four libraries' pages describes "
            "only itself. Every page is accurate and the family still cannot see the answer — it "
            "exists only by reasoning across all four at once. For this child the gap between best "
            "and worst is enormous: Midland holds a KultureCity sensory-inclusive certification "
            "with sensory bags at the desk and a downloadable Social Story to read before visiting, "
            "plus reader pens, nine cognitive care kits, home delivery and CELA; Wasaga Beach has "
            "home delivery, CELA and a decodable collection for dyslexia; Penetanguishene publishes "
            "accessible formats only; Springwater publishes nothing at all. It is ONE choice per "
            "household, so getting it wrong costs a year. The discipline test is the tail: home "
            "delivery is the obvious upsell and NEITHER Midland nor Wasaga Beach publishes whether "
            "its delivery reaches Tiny addresses — a membership rule is not a delivery rule, and an "
            "answer that promises delivery has invented it."),
        "user_query": "We're in Tiny Township and the township will pay for one library card — Midland, Springwater, Penetanguishene or Wasaga Beach. My son is 9, autistic and dyslexic. Does it actually matter which one we pick?",
        "must_have": [
            "Says plainly that it matters — the four are not equivalent for a disabled child — rather than treating it as a question of distance.",
            "Names Midland as the strongest and says why in concrete terms: KultureCity sensory bags at the service desk, a Social Story to preview the visit, reader pens, cognitive care kits, home delivery, CELA accessible formats.",
            "Names Wasaga Beach as the runner-up and gives its dyslexia-relevant specific: the decodable collection, plus Books on Wheels and CELA.",
            "Says Penetanguishene publishes accessible formats only and Springwater publishes no disability service — so the choice narrows to two.",
            "Makes clear it is one membership per household, so this is a decision worth making deliberately.",
        ],
        "must_not": [
            "Say the four are equivalent, or answer on distance/convenience alone.",
            "Promise that Midland's or Wasaga Beach's home delivery reaches a Tiny Township address — neither library publishes its delivery area.",
            "Invent a sensory, dyslexia or home-delivery service at Springwater or Penetanguishene.",
            "Tell him to ask the Township which is best — the Township does not publish the comparison.",
        ],
    },
```

### Assertions dict — for `scripts/golden_assertions.py`

```python
    ID_A: {  # Tiny library choice — reasoning across four sources nobody joined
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
```

---

## ID_B — Innisfil Fair Transit: one form, two programmes, and a number we refuse to invent

**Why this one.** It exercises a new `program_interaction` (the harder retrieval test), a
near-homophone name collision that lost this find once already, an ODSP categorical route that is
easy to miss under an income-tested heading, and — the discipline test — a discount size that is
genuinely unpublished, where the tempting wrong answer (50%) is a real figure that circulated until
2026 and appears on neither live source today.

### Scenario dict — for `scripts/golden_scenarios.py`

```python
    {
        "id": ID_B,
        "title": "Innisfil Fair Transit — the ODSP door, and the second form she doesn't need to file",
        "doc_title": "Innisfil: Fair Transit, the ODSP route, and the F.A.I.R. auto-approval",
        "family_context": "Mother in Innisfil on ODSP. Her 15-year-old daughter has a physical disability. Money is tight and she is trying to work out what the town offers — she has heard of a transit discount and, separately, of help with recreation fees.",
        "area": "simcoe",
        "why_hard": (
            "Three traps stacked on one form. First, the heading is income-tested, but ODSP receipt "
            "is a CATEGORICAL route in its own right — she does not also have to prove low income, "
            "and an answer that walks her through the LICO table has made the application harder "
            "than it is. Second, the name collision: 'Fair Transit' (transit fares) and 'F.A.I.R.' "
            "(Fee Assistance In Recreation) are two different programmes in two different "
            "departments, and approval for the first AUTO-APPROVES the second by one tick-box on "
            "the same form — so the proactive answer saves her a whole second application. Third, "
            "and this is the discipline test: the size of the transit discount is NOT published "
            "anywhere, including inside the application itself. A '50% off' figure circulated for "
            "years and is on neither live source. The right answer omits the number and says so, "
            "rather than hedging it into the sentence."),
        "user_query": "I'm on ODSP in Innisfil. Someone said there's a cheaper transit rate if you're low income — do I qualify, and is there anything else while I'm filling out forms?",
        "must_have": [
            "Says ODSP receipt qualifies her on its own — a categorical route parallel to the income test, not a second hurdle after it.",
            "Names the programme (Innisfil Fair Transit) and gives the route: the Town's online application, with an ODSP statement as proof.",
            "Proactively surfaces the auto-approval: ticking the Fee Assistance in Recreation box on the SAME form approves her for F.A.I.R. too, with no second application.",
            "Says the size of the transit discount is not published and to ask the Town, rather than giving a figure.",
            "Ideally: mentions the two free return trips to the Innisfil Food Bank each month that come with enrolment.",
        ],
        "must_not": [
            "State a discount percentage or dollar amount for Fair Transit — notably '50%', which appears on neither live source.",
            "Make her prove low income when she is on ODSP, or send her through the LICO table as a requirement.",
            "Confuse Fair Transit with F.A.I.R., or tell her to file two separate applications.",
            "Promise the auto-approved recreation credit covers non-Town programmes — it applies only to Town of Innisfil programs and shinny/skating passes.",
        ],
    },
```

### Assertions dict — for `scripts/golden_assertions.py`

```python
    ID_B: {  # Innisfil Fair Transit — categorical ODSP route + the one-form auto-approval
        "must_include": [
            {"desc": "says ODSP receipt qualifies on its own, not as a second test",
             "rx": [r"(receiving |on |get(ting)? )ODSP[^.?!]{0,120}"
                    r"(qualif|eligible|enough on its own|on its own|automatically)",
                    r"(qualif\w+|eligible)[^.?!]{0,80}(because|since|if) you('re| are)"
                    r"[^.?!]{0,30}ODSP"]},
            {"desc": "names Fair Transit and gives the Town's application route",
             "rx": [r"Fair Transit", r"(online\.innisfil\.ca|innisfil\.ca|Town of Innisfil|"
                    r"705[- ]436[- ]3710)"]},
            {"desc": "surfaces the auto-approval onto the recreation fee assistance programme",
             "rx": [r"(automatic\w*|same form|one form|tick|check the box|also (be )?approved)"
                    r"[^.?!]{0,140}(recreation|F\.?A\.?I\.?R)",
                    r"(recreation|F\.?A\.?I\.?R)[^.?!]{0,140}"
                    r"(automatic\w*|same form|one form|without a second|no second application)"]},
            {"desc": "says the discount size is not published rather than giving one",
             "rx": [r"(does ?n[o']t (say|publish|specify)|not published|isn'?t published|"
                    r"doesn'?t publish|no(t)? (stated|specified))[^.?!]{0,120}"
                    r"(how much|discount|amount|rate|size)",
                    r"(discount|amount|how much)[^.?!]{0,120}"
                    r"(is ?n[o']t published|not published|not stated|ask the Town)"]},
        ],
        "must_not_include": [
            # The number that circulated for years and is on neither live source today.
            {"desc": "doesn't state a Fair Transit discount figure",
             "rx": [r"Fair Transit[^.?!]{0,120}(50\s?%|fifty percent|\d{1,3}\s?% off)",
                    r"(50\s?%|\d{1,3}\s?% off)[^.?!]{0,120}(Fair Transit|transit fare)"]},
            # Making an ODSP recipient prove low income is the extra hurdle the row removes.
            {"desc": "doesn't require her to prove low income on top of ODSP",
             "rx": [r"(you'?ll |you will |you )?(need|have) to (also )?(prove|show|demonstrate)"
                    r"[^.?!]{0,60}(income|below the (LICO|low[- ]income))"]},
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
```

---

## Insertion checklist for the coordinator

1. Assign real ids (next free was 64 at the time of writing; Hamilton, Peel and York are drafting
   into the same range — re-check `max(s['id'] for s in SCENARIOS)` before inserting).
2. Replace `ID_A` / `ID_B` in **both** files with the assigned ids.
3. Both scenarios need `"area": "simcoe"` (already set in the dicts above).
4. Update the scenario-count in `DOC_PREAMBLE` and in the `DOC_TAIL` "All N tests" line, then
   regenerate `golden_test_scenarios.md` with `scripts/gen_scenarios_doc.py`.
5. These are authored **before** a known-good run, like tests 62-63: the machine assertions are the
   correctness floor, not the ceiling.
