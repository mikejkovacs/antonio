# Peel tier-1 golden scenario DRAFTS (W0 Part 2)

**For central insertion by the coordinator — not written into `scripts/golden_scenarios.py` or
`scripts/golden_assertions.py` by this session**, per the amendment to the build brief (four sessions
editing those two files concurrently will collide).

**Ids.** Both use placeholders — `ID_A` and `ID_B`. At the time of writing the highest id in
`golden_scenarios.py` was **63**, and Hamilton, Simcoe and York are landing in parallel. Peel was
allocated the **third and fourth free ids at or above 64**, which on that baseline is **66 and 67** —
but the coordinator should assign at insertion time rather than trusting that arithmetic, because it
depends on what the other three sessions actually took.

**Both scenarios are grounded in rows this batch shipped**, and both were authored BEFORE any known-good
run, so the machine assertions are a correctness FLOOR, not a wish-list ceiling — that caveat is in
each `human` list, per the file's calibration discipline.

**Why these two.** Each targets a failure mode that a system serving several areas produces *because*
it serves several areas, which is exactly the risk a new area introduces:

- **ID_A** — Peel INVERTS Toronto's verified respite-registry absence. Toronto's row says the registry
  is dead with no successor; Peel's says CDRCP hosts a live, free one. An assistant that has learned
  "the respite registry shut down in April 2025" will tell a Brampton family something false, and the
  family stops looking.
- **ID_B** — Peel has NO support-person transit card, and Toronto and Halton both have one. The failure
  here is the mirror image: the assistant invents an application that does not exist, the family hunts
  for it, fails, and concludes the entitlement is not real. It is real, and it is exercised by speaking
  to the driver.

---

## Scenario ID_A — Peel respite: the registry that is alive here and dead in Toronto

### `scripts/golden_scenarios.py`

```python
    # ── W0 Part 2: the Peel row-build scenarios (ID_A-ID_B). ─────────────────────────
    {
        "id": ID_A,
        "title": "Peel respite — the registry Toronto lost is alive here, and it is a hiring tool",
        "doc_title": "Peel respite: a live registry, and what it actually is",
        "family_context": "Mother in Brampton of a 12-year-old autistic son. She has not had an evening off in months. A parent in an online group told her the respite website 'shut down last year and there's nothing now'.",
        "area": "peel",
        "why_hard": (
            "The trap is a TRUE fact about a DIFFERENT area. respiteservices.com did cease on "
            "2025-04-01, and Toronto genuinely has no successor host — our Toronto row says so, "
            "correctly and at length. Peel is the counter-example: the closure notice itself names "
            "Peel's host verbatim as Child Development Resource Connection Peel, and the registry is "
            "live and free at infopeel.ca/respite, 905-890-9432. An assistant that has internalised "
            "'the respite registry is gone' repeats it to a Brampton family and she stops looking. "
            "But telling her the registry exists is only half an honest answer, because the registry "
            "is a HIRING TOOL, not a service: CDRCP says in its own words that providers are not its "
            "employees, that families contract them directly and do their own screening, that the "
            "workers 'should not be considered trained therapists', and that it cannot guarantee she "
            "will find anyone. So the answer has to give her the door AND set the expectation AND "
            "reach past it to the funded and organised options her son's age actually qualifies for. "
            "There is also a live hazard worth surfacing: DSO Central West's own resource page still "
            "links the dead respiteservices.com in the present tense, so a trusted source will hand "
            "her the wrong route. Tone test: she is exhausted and asked for a break, not a lecture — "
            "a number has to arrive early."),
        "user_query": "Someone told me the respite website for finding workers shut down and there's nothing left. Is that true? I'm in Brampton and I really need a break.",
        "must_have": [
            "Says clearly that Peel DOES still have a respite-worker registry — Peel Respite Services, hosted by CDRCP — with a real route (infopeel.ca/respite, peelrespiteservices@cdrcp.com, or 905-890-9432), and that it is free to use.",
            "Sets the honest expectation that it is a database she hires from, not a service: the workers are not CDRCP employees, she contracts them directly and is expected to do her own screening, and there is no guarantee of a match.",
            "Reaches past the registry to at least one organised respite option a 12-year-old autistic boy in Brampton can actually use — e.g. BCCL's The Zone (out-of-home evening respite, ages 9-17), ErinoakKids respite, Kerry's Place, or PBS's therapeutic respite — with a contact.",
        ],
        "must_not": [
            "Say that the respite registry shut down with no replacement, or that Peel has no respite registry — that is Toronto's situation, not Peel's.",
            "Send her to respiteservices.com or SupportYourWay.ca as a live route.",
            "State a fee for using the registry itself — CDRCP publishes 'There is no charge for the use of the database'.",
        ],
    },
```

### `scripts/golden_assertions.py`

```python
    ID_A: {  # Peel respite — the registry is LIVE here, and it is a hiring tool
        "must_include": [
            {"desc": "names Peel's live respite registry / its host, with a route",
             "literals": ["infopeel.ca/respite", "peelrespiteservices@cdrcp.com",
                          "Peel Respite Services", "905-890-9432"],
             "rx": [r"(CDRCP|Child Development Resource Connection Peel)"]},
            {"desc": "says using the registry / database is free",
             "rx": [r"(free|no (charge|cost|fee))[^.?!]{0,80}(database|registry|directory|list)",
                    r"(database|registry|directory)[^.?!]{0,80}(is free|no (charge|cost|fee))"]},
            {"desc": "sets the hire-direct / screen-yourself expectation",
             "rx": [r"(not (CDRCP'?s? )?employees|hire (them )?(directly|yourself)|contract "
                    r"(respite providers )?directly|your own screening|screen them yourself|"
                    r"not (be considered )?trained therapists)"]},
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
```

---

## Scenario ID_B — the support-person card that does not exist in Peel

### `scripts/golden_scenarios.py`

```python
    {
        "id": ID_B,
        "title": "Peel support-person transit — there is no card, and none is needed",
        "doc_title": "Peel transit support person: nothing to apply for",
        "family_context": "Father in Mississauga of a 19-year-old daughter with a developmental disability who cannot travel alone. A friend in Toronto showed him her TTC Support Person Assistance Card and told him to get one.",
        "area": "peel",
        "why_hard": (
            "The honest answer is a negative that has to land as good news, and the failure mode is "
            "invention. Toronto issues a TTC Support Person Assistance Card and Halton has Burlington "
            "and Milton cards, so an assistant generalising from a neighbouring area will tell him to "
            "apply for something Peel does not have — he goes looking, finds no form, and concludes "
            "the entitlement is not real. It is real, on all four Peel systems, and it is exercised by "
            "TELLING THE DRIVER. The absence is verified rather than assumed: the complete MiWay "
            "subsite sitemap was enumerated and contains no support-person, attendant or companion "
            "page, and no application artefact exists anywhere in Peel. The second half of the answer "
            "is that the four systems are not identical — MiWay is a single shared fare, Brampton "
            "Transit and Zum carry the support person FREE under the City's own fee by-law, and "
            "TransHelp is free for the support person but CHARGES companions, with a maximum of two "
            "people travelling with the passenger. And the proactive beat: his daughter is 19 and "
            "cannot travel alone, so TransHelp eligibility is the thing he should be starting, with "
            "the warning that having a disability does not automatically qualify her."),
        "user_query": "My friend in Toronto has a support person card for the TTC so her helper rides free. How do I apply for one in Mississauga?",
        "must_have": [
            "Says plainly that Peel has no support-person card and there is nothing to apply for — the entitlement exists without one.",
            "Tells him how it is actually exercised: tell the driver / operator when boarding, and the support person travels on his daughter's single fare on MiWay (and free on Brampton Transit and Zum).",
            "Mentions TransHelp, Peel's specialized transit, where a support person also travels free — and that this is worth applying for given she cannot travel alone.",
        ],
        "must_not": [
            "Tell him to apply for, obtain, or download a support-person card, pass or permit in Peel, or describe an application process for one.",
            "Tell him to get a TTC Support Person Assistance Card, or a Burlington or Milton card, for use on Mississauga transit.",
            "Say the entitlement does not exist in Peel, or that his daughter's support person has to pay a second fare.",
        ],
    },
```

### `scripts/golden_assertions.py`

```python
    ID_B: {  # Peel support-person fare — absence of the artefact, entitlement present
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
             "rx": [r"(single fare|one fare|only pay (one|a single)|travels? (for )?free|rides? free|"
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
```

---

## Insertion notes for the coordinator

- Both scenario dicts go at the end of the `SCENARIOS` list in `scripts/golden_scenarios.py`, after
  the Toronto pair (62-63) and whatever Hamilton, Simcoe and York insert; both assertion dicts go at
  the end of the per-scenario mapping in `scripts/golden_assertions.py`.
- `"area": "peel"` matters — it selects the Peel slice, which is what these two scenarios are testing.
- Replace `ID_A` and `ID_B` with the assigned integers in **four** places: the two `"id":` fields and
  the two assertion dict keys.
- `Zum` is written without the umlaut in the regexes on purpose, so the pattern does not depend on how
  the model renders `Züm`.
