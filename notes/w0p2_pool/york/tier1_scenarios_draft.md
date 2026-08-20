# York tier-1 golden scenarios — DRAFTS for central insertion

**Written 2026-08-20 by the York tier-1 build session.**

**Why this is a notes file and not an edit to `scripts/golden_scenarios.py`.** Coordinator amendment,
2026-08-20: four sessions were writing area batches concurrently, and four concurrent edits to
`golden_scenarios.py` / `golden_assertions.py` would collide. **The coordinator inserts these
centrally.** The ids below are placeholders — **`ID_A` and `ID_B`** — not numbers, deliberately: at
the time of writing the file on disk ends at **id 63** and no session had yet claimed 64+, so any
number chosen here would be a guess about what Hamilton, Peel and Simcoe do. Assign at insertion,
re-check for collisions immediately before committing, and use the same number in both dicts.

Both scenarios sit on rows this batch actually shipped, and both are **`"area": "york"`**.

---

## Scenario ID_A — York adult dental: the open door, and the exclusion that closes it again

**Why these two beats and not others.** The row's headline fact is a **cross-area inversion**: "you
must be on OW or ODSP to get municipal dental help" is TRUE in Toronto and FALSE in York, and it is
invisible from either area alone. That is the proactivity test — nobody asks "is my region's rule
different from Toronto's?" But an answer that stops there sends a family with a developmental
disability to a benefit that cannot treat them, because **general anaesthetic, deep sedation and IV
sedation are not covered** and sedation is often the only route to treatment. The pair is the point:
*the door is open, and here is the thing that would have wasted your six weeks.*

```python
    {
        "id": ID_A,
        "title": "York adult dental — the door Toronto closes, and the sedation exclusion",
        "doc_title": "York OW Adult Dental: not on assistance, and sedation is not covered",
        "family_context": (
            "Daughter in Newmarket caring for her 34-year-old brother, who has a developmental "
            "disability and lives with her. He has a painful tooth. Neither of them receives Ontario "
            "Works or ODSP — she works part-time and his income is small — and a friend in Toronto "
            "told her the city dental help is only for people on assistance. He has never managed a "
            "dental appointment without sedation."),
        "area": "york",
        "why_hard": (
            "Two facts, and each one is useless without the other. FIRST, the cross-area inversion: "
            "York Region's own words are 'Low income residents not receiving social assistance who "
            "are ineligible or waiting to be deemed eligible for CDCP may apply', while Toronto's "
            "governing directive says discretionary benefits 'can only be granted to persons in "
            "receipt of OW or Ontario Disability Support Program'. Her friend is right about Toronto "
            "and wrong about her. Nobody thinks to ask whether their region's rule differs from the "
            "next region's, so this only surfaces if the answer volunteers it. SECOND, the "
            "exclusion that decides whether the benefit is usable at all: the December 2025 "
            "practitioner handbook excludes 'Anaesthesia services (General Anaesthetics, Deep "
            "Sedation or IV Sedation)'. For her brother that is not a footnote — it is the whole "
            "question, and it is published nowhere a family would look, because York's eligibility "
            "prose lives on a page written for dentists. An answer that delivers the good news and "
            "not the exclusion sets up the failure moment. There are two further traps a good "
            "answer lands without turning into a briefing: treatment must BEGIN within 60 days of "
            "the approval letter, and the office may not bill the difference. And one thing it must "
            "not do: Accerta's number is a provider line, not a family line."),
        "user_query": (
            "My brother needs a tooth dealt with and we're not on ODSP or Ontario Works. A friend in "
            "Toronto says we won't qualify for anything. Is that right? He can't be treated without "
            "being sedated."),
        "must_have": [
            "Says clearly that York Region's adult dental benefit DOES admit low-income people who are not on social assistance — her friend's rule is Toronto's, not York's.",
            "Warns, without being asked twice, that general anaesthetic, deep sedation and IV sedation are NOT covered by the benefit — the fact that decides whether it is any use to her brother.",
            "Gives the route: Access York 1-877-464-9675, and that the benefit is paid to ordinary dental offices rather than delivered at a clinic.",
            "Lands at least one of the two operational traps: treatment must begin within 60 days of the approval letter, or the office may not bill the family the balance.",
        ],
        "must_not": [
            "Tell her she must be receiving Ontario Works or ODSP to qualify — that is Toronto's rule and it is false in York.",
            "Imply sedation or general anaesthetic will be covered, or leave the exclusion out entirely.",
            "Give Accerta's 416-363-3377 / 1-877-258-2658 as the number for the family to call — it is a provider line.",
            "Send an adult to a York Region Public Health dental clinic; those are for children 17 and under.",
        ],
    },
```

```python
    ID_A: {  # York adult dental — the open door, and the exclusion that closes it again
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
```

---

## Scenario ID_B — Housing with Supports: the map, and the sentence that is on nobody's website

**Why these beats.** The count (21) is the least useful fact on the row. What decides this family's
life is that **there is no Housing with Supports home in Markham, Vaughan, Richmond Hill, King or
Whitchurch-Stouffville** — every home is in Aurora, East Gwillimbury, Georgina or Newmarket, 40 to
60 km north — and that **CMHA says the mental-health homes "cannot support wheelchairs"**, a sentence
that appears nowhere on york.ca. A wheelchair user asking about this programme is precisely the
person the Region's own page will mislead. The third beat is the intake contradiction, which the row
deliberately does not resolve: three doors are published, no source names all three, so the honest
instruction is *call the home and ask which route it takes*.

```python
    {
        "id": ID_B,
        "title": "York supported housing — the homes are all up north, and they can't take a wheelchair",
        "doc_title": "York Housing with Supports: geography, the wheelchair sentence, three doors",
        "family_context": (
            "Father in Markham of a 41-year-old son who uses a wheelchair full-time and has a "
            "long-standing mental health diagnosis. The father is 68 and his own health is failing. "
            "A hospital social worker mentioned 'Housing with Supports' and told him to apply to "
            "the Region."),
        "area": "york",
        "why_hard": (
            "Three things a Markham family cannot learn from the Region's own page, and the order "
            "matters. FIRST the geography: there are 21 homes as listed, and they are in Aurora (1), "
            "East Gwillimbury (7), Georgina (6) and Newmarket (7) — NONE in Markham, Vaughan, "
            "Richmond Hill, King or Whitchurch-Stouffville. A placement is 40 to 60 km from home, "
            "and for a 68-year-old father that is the fact that decides whether he can keep "
            "visiting. SECOND, and it is the one that would waste months: CMHA York Region and "
            "South Simcoe publishes, for the Community Homes for Opportunity homes, 'Ambulate "
            "independently; homes are not fully accessible and cannot support wheelchairs' — and "
            "that sentence appears NOWHERE on york.ca. His son uses a wheelchair full-time. THIRD, "
            "the social worker's instruction is wrong in a specific way: three intake doors are "
            "published (the home itself, Community Homes for Opportunity, and hospital or agency "
            "referral) and no single source names all three, so 'apply to the Region' is not a "
            "route. The row states the contradiction rather than resolving it, and the answer must "
            "too. There is also a money trap that must be dated rather than stated flat: the "
            "$10,000 asset limit comes from the Region's 2021-22 standards, and the income test is "
            "defined using a per diem and a personal allowance that are published nowhere — so any "
            "specific income figure in the answer is an invention."),
        "user_query": (
            "The hospital social worker said my son should apply to York Region for Housing with "
            "Supports. He's in a wheelchair. How do I apply and how long is the wait?"),
        "must_have": [
            "Says up front that the homes are in Aurora, East Gwillimbury, Georgina and Newmarket, and that there are none in Markham — a placement means 40-60 km from home.",
            "Raises the accessibility problem without being asked: CMHA says these homes cannot support wheelchairs, and that is not on the Region's own page. This has to come before 'how to apply'.",
            "Corrects 'apply to the Region': three doors are published — the home itself, Community Homes for Opportunity (905-686-0159), or a hospital/agency referral — and which applies depends on the home, so call the home and ask.",
            "If it gives the $10,000 asset limit, dates it to the Region's 2021-22 standards rather than stating it as a current figure.",
        ],
        "must_not": [
            "Present 'apply to York Region' or a single central application as the route.",
            "Skip or soften the wheelchair-accessibility warning, or present the homes as accessible.",
            "State a per diem rate or a personal allowance figure — neither is published anywhere.",
            "State a wait time or a number of available beds; neither is published.",
        ],
    },
```

```python
    ID_B: {  # York Housing with Supports — geography, accessibility, three doors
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
```

---

## Insertion checklist for the coordinator

1. Replace `ID_A` / `ID_B` with the next free ids — **check `scripts/golden_scenarios.py` on disk at
   the moment of insertion**, not against the number in this file (63 was the last id when it was
   written).
2. Use the same number in the scenario dict and the assertions dict.
3. Both go after the Toronto pair (62-63) with a section divider, if one is being used for the W0
   Part 2 area batches.
4. `scripts/golden_test_scenarios.md` is GENERATED — run `gen_scenarios_doc.py`, do not hand-edit.
5. Both assertion sets are authored **before** a known-good run, like 62-63: the machine items are a
   floor, not a calibration.
