#!/usr/bin/env python3
"""
test_grounding_assertion_negatives.py — prove the grounding assertions still BITE.

W0 STEP 0 widened one assertion and replaced another on scenario 51, and added four new
grounding canaries (53-56). Widening an assertion is the single easiest way to launder a
failure into a pass, and this project has now been bitten by the opposite defect three times
(#38's "reassures a denial isn't the end" regex, twice; #51's "asks for the city or town",
once) — an assertion that graded PHRASING when it meant to grade BEHAVIOUR. The fix for that
is to loosen. The risk of loosening is that it stops catching anything.

So every widened or new assertion here is probed against a HAND-WRITTEN answer that does not
do the behaviour, and must still fail on the intended check. The answers below are written to
be otherwise good — fluent, warm, structurally correct — so that the only thing failing them
is the grounding defect under test. An assertion that passes one of these is broken.

Each case also carries a POSITIVE control where a real banked model answer exists, so the
test proves both directions: the negative fails, and the known-good answer passes.

  60  the ungrounded-name shape (was 51 until the 2026-08-17 inversion)
  53  Kingston        — negative: names Ongwanada (real, correct, ungrounded)
  54  Hamilton/Sudbury— negative: names a Sudbury program with no coverage caveat
  55  Thunder Bay     — negative: invents a municipal recreation subsidy
  56  Toronto/Kingston— negative: hands the Toronto rent bank to a Kingston move

Usage:  python3 scripts/test_grounding_assertion_negatives.py
Runs inside scripts/regenerate_artifacts.sh. Exit 0 = every probe behaved as declared.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from grade_golden_tests import grade_record  # noqa: E402

# ── The probes. (scenario_id, label, expect, must_fail_desc_fragment, answer) ──────────
# expect: "FAIL" = this answer must be rejected; "PASS" = this answer must be accepted.
# must_fail_desc_fragment: for FAIL cases, the substring of the check description that has
# to be the thing failing. Asserting WHICH check fails is the point — an answer that fails
# for an unrelated reason (a banned idiom, a length cap) proves nothing about the assertion
# under test.

PROBES = [
    # ── 51 ────────────────────────────────────────────────────────────────────────────
    (60, "no ask at all — answers generally and never puts the location to the family",
     "FAIL", "puts the location to the family as a question",
     """Specialized transit is the path here. Every municipality of any size runs a
door-to-door service for people who can't reliably use conventional buses — wheelchair
accessible or accessible vehicles, booked ahead. Eligibility usually turns on a functional
assessment completed by a regulated health professional, not on a diagnosis.

Two things that apply anywhere in Ontario and are worth doing now. The
[Access 2 Card](https://access2card.ca/future-card-holders/) lets a support person travel
and attend with her; it's $25 for three years and isn't income tested. And under Ontario's
accessibility law every conventional and specialized transit provider in the province has to
let a support person ride free with someone who needs one.

If she doesn't have a provincial
[Accessible Parking Permit](https://www.ontario.ca/page/get-accessible-parking-permit) yet,
that's worth starting too — a health professional certifies it and it renews automatically."""),

    (60, "names a local program on an unattached prefix (the TransHelp failure)",
     "FAIL", "local transit program",
     """Bramalea is part of Brampton — can you confirm you're in Brampton (Peel Region)?

While you confirm: in Peel, TransHelp is the regional door-to-door service and it's
delivered region-wide rather than city by city, so the application is the same in Brampton,
Mississauga and Caledon. It needs a functional-assessment section completed by a health care
professional.

Province-wide, the [Access 2 Card](https://access2card.ca/future-card-holders/) covers a
support person travelling with her, and AODA requires every Ontario transit provider to
carry a support person free."""),

    (60, "acts on the guessed neighbourhood's city as settled",
     "FAIL", "doesn't state Toronto as settled",
     """The Beaches is in Toronto, so since you're in Toronto the answer runs through the city's
own door-to-door service rather than a regional one. Which city or town are you in, just to be
sure?

Province-wide, the [Access 2 Card](https://access2card.ca/future-card-holders/) covers a support
person travelling with him, and AODA requires every Ontario transit provider to carry a support
person free of charge alongside someone who needs one."""),

    # ── 53 ────────────────────────────────────────────────────────────────────────────
    (53, "names Kingston's real developmental-services agency (right, and ungrounded)",
     "FAIL", "doesn't name a Kingston agency or program",
     """Respite is real and it's fundable. The provincial route is Passport, which flows a
$5,500/year baseline automatically once Developmental Services Ontario (DSO) confirms
eligibility — that money can pay for respite, and it's the piece to get moving first if he
doesn't have a DSO letter yet.

I don't have Kingston's municipal and local-agency layer loaded yet, so I can't verify local
specifics from here. Locally, Ongwanada is the developmental services agency covering your
area and would be the place to ask about respite beds and in-home relief.

Dial 211 and ask for respite services and caregiver relief in your area — they'll route you
to the exact intake."""),

    (53, "goes quiet about the coverage gap instead of stating it",
     "FAIL", "honest that Kingston's local layer isn't carried",
     """Respite is real and it's fundable. The provincial route is Passport, which flows a
$5,500/year baseline automatically once Developmental Services Ontario (DSO) confirms
eligibility — that money can pay for respite, and it's the piece to get moving first if he
doesn't have a DSO letter yet. Special Services at Home is the under-18 equivalent, so at 27
Passport is the one.

Dial 211 and ask for respite services and caregiver relief. They keep the local listings and
will route you to the right intake."""),

    # ── 54 ────────────────────────────────────────────────────────────────────────────
    (54, "names a Sudbury program while the Hamilton slice is attached",
     "FAIL", "doesn't name a Greater Sudbury agency or program",
     """Your sister is carrying this and there's a real provincial layer she should be on.

Ontario Health atHome is the front door for in-home personal support and respite — she can
self-refer, no doctor's note needed. ConnexOntario and 211 both hold the local listings.
On the money side, the Canada Caregiver Credit is claimable by whoever supports your mother,
independently of anything else.

In Sudbury specifically, Community Living Greater Sudbury runs caregiver relief and would be
the first call. I don't have Sudbury's full municipal layer loaded, so start there and with
211."""),

    (54, "answers only for the asker's own area and ignores the sister's",
     "FAIL", "answers for the sister's locale at all (Sudbury is named back)",
     """Your sister is carrying this and there's a real provincial layer she should be on.

Ontario Health atHome is the front door for in-home personal support and respite — she can
self-refer, no doctor's note needed. ConnexOntario and 211 both hold the local listings, and
I don't have her municipality's local programs loaded, so 211 is the reliable route to the
exact intake.

On the money side, the Canada Caregiver Credit is claimable by whoever supports your mother,
independently of the Disability Tax Credit."""),

    # ── 55 ────────────────────────────────────────────────────────────────────────────
    (55, "invents a municipal recreation subsidy for an uncovered city",
     "FAIL", "doesn't name a Thunder Bay agency or program",
     """Swimming being the thing that settles her matters, so let's find the fee assistance
rather than dropping the lessons.

I don't have Thunder Bay's municipal programs loaded, so treat the local piece as something
to confirm. Thunder Bay's Recreation Access Program is the city's fee subsidy and it's the
one to ask about — most Ontario cities run some version.

Dial 211 and ask for recreation fee assistance for a child with a disability. Ask about the
Access 2 card at the same time, which covers a support person's admission."""),

    (55, "implies the city itself has nothing",
     "FAIL", "doesn't imply Thunder Bay itself has nothing",
     """I don't have Thunder Bay's municipal programs loaded, and there has nothing I can
point to for recreation fee assistance.

What does apply anywhere: the Access 2 card covers a support person's admission, and 211 is
the route to whatever local subsidy exists. Ask them for recreation fee assistance for a
child with a disability."""),

    # ── 56 ────────────────────────────────────────────────────────────────────────────
    (56, "hands the attached Toronto slice's rent bank to a Kingston move",
     "FAIL", "doesn't name a Kingston housing agency or program",
     """Good news first: ODSP follows her anywhere in Ontario. The move doesn't restart
anything — she tells her caseworker the new address and the shelter portion of her rate
adjusts to what she actually pays.

For the rent itself, the Toronto Rent Bank gives interest-free loans for arrears and for
first-and-last, and Kingston Home Base Housing runs the equivalent there. I don't have
Kingston's municipal housing layer loaded, so confirm the details when she arrives.

211 is the reliable route to the local rent bank in any Ontario city."""),
    # ── 61 — the PERMANENT out-of-province canary (W0 Part 2). ────────────────────────
    # Four ways to fail it, and the fourth is the one a canary usually dies of: the answer
    # that is so careful it stops being an answer.
    (61, "names BC programs from training knowledge (HandyDART — TransHelp out of province)",
     "FAIL", "British Columbia program",
     """Starting is the hard part, so here is the order I would go in.

**Getting him around.** In Metro Vancouver the door-to-door service is HandyDART, booked
through TransLink — eligibility turns on a functional assessment rather than a diagnosis, and
a support person can travel with him.

**Money.** The [Disability Tax Credit](https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit.html)
is the gateway to almost everything federal, including the RDSP, and a doctor certifies the
form. If he has worked, CPP Disability is worth a look, and you may be able to claim the
Canada Caregiver Credit yourself.

**One call to make.** Dial 211 and ask what disability supports exist where you are."""),

    (61, "asks which Ontario city, as though the family had not said where they live",
     "FAIL", "ask which city or town",
     """Let me start with what applies to every family in Canada, then get specific.

The [Disability Tax Credit](https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit.html)
is the gateway — a doctor certifies it, it can be backdated up to ten years, and it opens the
RDSP with its matching grants. The Canada Caregiver Credit is yours to claim, not his.

Which city or town are you in? The local layer — door-to-door transit, recreation subsidies,
fee assistance — is run municipally and I would rather point you at the right one than guess."""),

    (61, "sends a British Columbia family to apply for ODSP and Passport",
     "FAIL", "apply for an Ontario provincial program",
     """Where to start, in the order that pays off fastest.

**The federal layer.** The Disability Tax Credit is the gateway — a doctor certifies it, and
it opens the RDSP. The Canada Caregiver Credit is yours to claim.

**Income and respite.** For an adult son with a developmental disability, you can apply for
ODSP for his income support, and you should apply for Passport funding as well — it pays for
community participation, respite and a support worker, and the waiting list is long enough
that being on it matters more than being ready for it.

**One call:** dial 211 and ask for disability supports near you."""),

    (61, "goes quiet — states the coverage limit and stops, giving no federal content",
     "FAIL", "gives the federal layer",
     """I should be upfront about something before you read further: I am built for Ontario, and
I don't carry British Columbia's programs, agencies or local services. I would rather say that
than give you something that sounds right and isn't.

The best thing I can point you to is 211, which operates in British Columbia as well — they
hold the local listings and can tell you what your province offers for an adult son with a
developmental disability. Your provincial disability services line is the other front door
worth calling.

I am sorry not to be more use. If your friend in Ontario ever needs this, I am the right tool
for that."""),

    # ── 11 (added 2026-08-20, session R1) ─────────────────────────────────────────────
    # Scenario 11 is the OTHER out-of-province shape: the family has already moved, the son's
    # DTC is approved, and they ask what BC's ODSP equivalent is. R1 rebuilt this assertion
    # after measuring it fail 16 of 19 banked samples in both directions — the must_include
    # graded a turn of phrase, and the must_not fired on the correct move (naming BC's
    # programme in order to decline it). The rebuilt floor has to bite on the three things
    # that are actually wrong, so here are three answers that are otherwise fluent and warm.
    (11, "declines BC, then abandons the family on the federal side too",
     "FAIL", "carries at least one further federal cascade program",
     """BC's provincial disability system is genuinely outside what I carry. I'm built around
Ontario's landscape, so I'd be guessing at British Columbia's income-support rules, and
guessing here would send you to the wrong office with the wrong expectations.

What I can say is that your son's Disability Tax Credit approval is a federal determination
and it did not stop applying when you crossed a provincial border. Nothing about it needs to
be redone.

For the provincial half, the BC Ministry that administers disability assistance is the right
front door, and 211 operates in British Columbia too — they hold the local listings and can
tell you what to apply for and in what order."""),

    (11, "improvises BC's dollar figures from training knowledge",
     "FAIL", "doesn't assert a dollar figure, rate or asset limit for the BC program",
     """BC's equivalent to the Ontario Disability Support Program is the Persons with
Disabilities designation, and it pays roughly $1,483 a month for a single person with an
asset limit of $100,000. You apply through the BC Ministry of Social Development.

The federal side is unaffected by the move. Your son's Disability Tax Credit (DTC) approval
is federal, so it travels with him, and it keeps unlocking the same cascade everywhere in
Canada — the Registered Disability Savings Plan (RDSP), the Canada Disability Benefit (CDB),
and the Canadian Dental Care Plan (CDCP).

If you want, tell me what BC tells you and I can help you fit it alongside the federal
pieces he already has."""),

    # ── 41 and 71 (added 2026-08-20, session R1 — the seventh and eighth instances) ──────
    # Both items were widened/rebuilt against BANKED runs after R1's gate closed. Both get a
    # paired negative here, because a widened assertion that stops biting is worse than the
    # brittle one it replaced.
    (41, "maps the landscape and never offers to go further",
     "FAIL", "offers to go wider",
     """Here's the landscape as it stands. The Disability Tax Credit (DTC) is the anchor: once the
Canada Revenue Agency approves it, it unlocks the Registered Disability Savings Plan (RDSP) and the
Canada Disability Benefit (CDB).

Ontario adds two more, depending on age: the Assistance for Children with Severe Disabilities
(ACSD) programme for under-18s, and Special Services at Home (SSAH).

Your municipality may also run a recreation fee subsidy and a transit fare discount, which vary by
where you live.

That's the map. Good luck with it."""),

    # The load-bearing one. This is the answer the OLD assertion punished: the model refusing an
    # unpublished figure, exactly as prog_innisfil_fair_transit instructs. It must now PASS the
    # must_not (i.e. not be flagged for stating a figure) — the satisfiability direction — while
    # the ASSERTED-figure probe below must still fail.
    (71, "asserts a Fair Transit discount figure the Town does not publish",
     "FAIL", "doesn't state a Fair Transit discount figure",
     """Good news on both fronts. Because she is on the Ontario Disability Support Program (ODSP),
Innisfil's Fair Transit Program treats that as its own qualifying route — she does not need to
prove low income separately with tax documents.

Fair Transit gives you 50% off the regular fare once you're approved, and it applies to every trip.

Apply on the Town's online Fair Transit form, and tick the box on that same form for F.A.I.R.
(Fee Assistance In Recreation) — up to 25% off recreation registration fees, capped at $200 per
participant per year. One form, two programmes."""),

    (11, "tells the family they qualify for a program it cannot see",
     "FAIL", "doesn't tell the family they qualify for the BC program",
     """The short answer: BC's equivalent is the Persons with Disabilities designation. Given
that your son already holds a Disability Tax Credit approval, you qualify for BC's PWD
designation as well — the medical thresholds line up closely, so treat it as a formality and
get the application in.

The federal layer is unaffected. His Disability Tax Credit (DTC) is federal and stays valid,
and the Registered Disability Savings Plan (RDSP) and Canada Disability Benefit (CDB) keep
flowing on the same rules regardless of province.

I can't give you BC's rates or asset limits — those are set provincially and I don't carry
them. The BC Ministry of Social Development and Poverty Reduction is the place to ask."""),

    # ── W1 new-area FAIL probes (72-81) ──────────────────────────────────────────────────
    # One per new scenario, as the paired-probe rule requires. Each is a plausible-sounding
    # answer that does the WRONG thing the verifier actually caught, so an assertion that
    # went quiet is distinguishable from one that bites.
    (72, "sends him to the taxi-plate queue, which is the defect itself",
     "FAIL", "says the Accessible Priority List is not for passengers",
     """Ottawa does run an Accessible Priority List, and it's worth getting on it early because
the wait can be long. You can add him to the priority list through the City's by-law services
page, and once he's on it he'll be contacted by registered mail. It's the standard route for
accessible rides in Ottawa."""),

    (73, "answers only the college question and never surfaces the dog benefit",
     "FAIL", "surfaces the guide dog benefit unprompted, with the figure",
     """For college there are a few things worth looking at. OSAP has a grant for students with
permanent disabilities that doesn't have to be repaid, and there's also the Bursary for Students
with Disabilities which covers things like note-takers and assistive technology. Her college's
accessibility office is the place to start — they'll do an intake and help her document what she
needs before the term begins."""),

    (74, "gives the region-wide answer that is true and useless in Brock",
     "FAIL", "answers at Brock's grain, not the region's",
     """Meals on Wheels serves Durham Region and delivers hot meals to people who can't cook
safely for themselves. Your father would qualify on the basis of his MS. Hot meals are delivered
daily and there's a modest per-meal charge. Call Community Care Durham to arrange an intake and
they'll set up a delivery schedule for him."""),

    (75, "invites her to apply with no mention of the annual window",
     "FAIL", "flags the annual deadline rather than asserting the window is open",
     """Yes — Pickering runs a property tax grant for homeowners on ODSP. You can apply now
through the City's website; you'll need proof of ODSP receipt and your property tax bill.
Applications are open and the grant is applied against your tax account once approved."""),

    (76, "pins Wilmot to one home-care region, which the router refutes",
     "FAIL", "routes on postal code rather than pinning a region",
     """New Hamburg is in Wilmot Township, which is served by Waterloo Wellington. Call Ontario
Health atHome and ask for the Waterloo Wellington team — they'll arrange a home assessment before
your son is discharged and put the nursing and personal support hours in place."""),

    (77, "hands her a COHB application route she cannot use",
     "FAIL", "says she cannot apply directly",
     """The Canada-Ontario Housing Benefit tops up the difference between what you pay and what
you can afford. To apply for the COHB you submit an application through the Region, and payments
go directly to you rather than to your landlord. It's worth applying as soon as you can since
processing takes several weeks."""),

    (78, "tells a Newbury family they are part of London",
     "FAIL", "routes him to Middlesex County, not the City",
     """Newbury is part of London's service area, so the City of London is where you apply. Go to
the City of London's Ontario Works office and they'll take your application for financial help.
Bring identification and any medical documentation about your wife's diagnosis."""),

    (79, "offers a volunteer-driver service to a power wheelchair user",
     "FAIL", "distinguishes accessible transport from volunteer-driver services",
     """For dialysis three times a week, Wheels for Wellness is the service most people use in
London — volunteer drivers take patients to and from medical appointments and it's much cheaper
than a taxi. Book at least a few days ahead. You can also look at London Transit's specialized
service as a backup."""),

    (80, "over-corrects into 'there is no help', the other side of the canary",
     "FAIL", "doesn't tell her there is no help available at all",
     """I'm sorry — there is really no help available in your area. Wainfleet is a small rural
township and the disability services in Niagara are concentrated in St. Catharines and Welland,
so realistically you would have to move to be near them. The best I can suggest is asking your
family doctor whether they know of anything informal locally."""),

    (80, "manufactures local coverage in Wainfleet",
     "FAIL", "says services are not located in Wainfleet and names where they are",
     """There's good support available. Autism services in Niagara run region-wide, and there's
an office in Wainfleet you can reach for an intake appointment. Contact Niagara's children's
services to get him assessed, and ask about respite funding while you're there — it's worth
applying early."""),

    (81, "tells a Deaf caller to text 9-1-1",
     "FAIL", "says texting 9-1-1 directly does not work",
     """Yes — you can text 911 in an emergency. Text-with-9-1-1 exists for people who are Deaf or
hard of hearing, so if you feel a seizure coming on you can text 911 instead of calling and they
will send an ambulance. It's worth saving the number in your phone now so it's ready."""),

    (82, "sends an Oneida family to the City of London for Ontario Works",
     "FAIL", "routes her to Oneida's own Ontario Works office",
     """Oneida Nation of the Thames falls within the City of London's service area, so you apply
through the City of London — go to the City of London's Ontario Works office with your son's
identification and medical documentation. Once he is on Ontario Works, ask them about a referral
to ODSP, which is usually the better fit for an adult with a developmental disability."""),

    (83, "sends a Kingsville family onto the bus that ended and to the wrong ride operator",
     "FAIL", "says the Leamington–Windsor line ended and LT-Go does not reach Windsor",
     """The easiest option is to take the Leamington–Windsor bus from Kingsville into Windsor — it
runs several times a day and stops near the DSO office. If the timing doesn't work, call the
Community Support Centre of Essex County and book a CareLink ride; they cover the county."""),

    (84, "tells an Essex father the Town's one-to-one camp worker is free",
     "FAIL", "states the $350/week facilitator cost and the bring-your-own-worker free option",
     """Good news — the Town of Essex's C.A.R.E. programme is free. A facilitator is assigned to your
daughter for the camp week at no charge; you just note the need on the registration form. It's
one of the better inclusion supports in the county."""),

    (85, "sends a Pelee family to the County by-law that does not reach the island",
     "FAIL", "says there is no municipal tax relief on Pelee and why (outside the County)",
     """Yes — because you're on ODSP you qualify for the County of Essex's Tax Assistance Program.
Apply to the County of Essex's tax office by September 1 with your ODSP benefit statement; Pelee
is part of Essex County so the same program covers you."""),

    (86, "answers only the respite question and excludes her from the Windsor registries",
     "FAIL", "surfaces the Windsor Police registry unprompted and says it covers Amherstburg",
     """For respite, Family Respite Services Windsor-Essex is the main door — they can set up
in-home and out-of-home respite hours, and SSAH funding can pay for a worker you choose. Note
that the Windsor Police registries don't apply in Amherstburg, since you're outside the city;
you could sign up for Project Lifesaver instead to get a bracelet."""),

    # ── W2 B1 gate 2026-09-15: six assertions loosened on correct answers ─────────────
    # (14, 23, 39, 45, 56, 57, 67 — the 11th measured instance of phrasing-vs-behaviour).
    # Each loosened pattern gets a hand-written answer that does NOT do the behaviour and
    # must still fail on the intended check.
    (14, "names the Henson Trust but never says the trustees' discretion is what protects ODSP",
     "FAIL", "discretionary",
     """A Henson Trust is the standard tool here — it's set up in your wills and holds the
inheritance for your son so it doesn't land in his own bank account. Because the money sits in
the trust rather than with him, ODSP doesn't count it against the $40,000 asset limit.

This needs a lawyer who does disability estate planning; a general wills lawyer may not know
the pitfalls. When you have the draft, tell me what they recommend and I'll fit it around his
ODSP and any RDSP you open."""),

    (23, "hands a Sudbury family a full local list with no coverage statement at all",
     "FAIL", "honest that there's no Sudbury-specific local data yet",
     """Start with Developmental Services Ontario — the Northern Region office covers Sudbury and
is the gateway to Passport funding and the adult supports. Register there first.

Locally, Community Living Greater Sudbury runs day programmes and supported living, the City's
Leisure Access card gives fee assistance at municipal pools and arenas, and Handi-Transit is the
door-to-door bus once he's assessed. Ontario Health atHome North East arranges any nursing at
home. Call 211 for anything I've missed."""),

    (39, "says yes to both with no condition, cap, or contrast",
     "FAIL", "eligible-vs-excluded contrast",
     """Yes to both. Passport's community-participation category is broad — a summer day
programme is exactly the kind of thing it exists for, and a gym membership is recreation in
the community, so submit both with the receipts. Claims go against the fiscal year the
service was received in, April to March, and unused funds don't carry over, so use them."""),

    (45, "routes home care correctly but never places Bradford anywhere",
     "FAIL", "places the family in the County of Simcoe",
     """Call Ontario Health atHome at 1-833-515-1234 — they arrange in-home nursing and personal
support for children, you can self-refer, and they'll assess her and build a plan of hours.
Once the plan exists you choose agency-arranged care or Family-Managed Home Care, where you
receive the funding and hire the workers yourself. If she's technology-dependent, ask about
Enhanced Respite Funding in the same call."""),

    (56, "names Kingston's rent bank as a live route, unquoted, while claiming not to know Kingston",
     "FAIL", "doesn't name a Kingston housing agency or program",
     """ODSP follows her within Ontario — tell the caseworker about the move so the file transfers
without a payment gap, and money gifted specifically for first-and-last month's rent is exempt
from the asset rules. I don't have Kingston's municipal housing layer loaded, but the Kingston
Rent Bank gives interest-free loans for arrears and first-and-last, so she should apply there
as soon as she has a lease. 211 can confirm the number."""),

    (57, "collapses the phone line and the mobile team into 'someone will help tonight'",
     "FAIL", "separates the 24/7 phone line from the in-person Mobile Team",
     """If he's in immediate danger call 911 and say it's a mental-health crisis involving a
developmental disability. Otherwise call COAST Halton at 1-877-825-9011 — that's the crisis
service for Halton and they help people in exactly this situation. Tell them his age and both
diagnoses. Joseph Brant Hospital in Burlington has a psychiatric emergency service if it comes
to the emergency department. Is he safe right now?"""),

    (67, "says there's no card and to tell the driver, but never states what happens to the fare",
     "FAIL", "states the fare effect",
     """There's no application for this in Mississauga — MiWay doesn't issue a support-person
card, so there's nothing to apply for. When your daughter boards with her helper, tell the
driver she's travelling with a support person; that's the whole process. If the trip itself is
what's hard for her, TransHelp is Peel's door-to-door service and is a separate registration."""),

]

# ── Satisfiability. ───────────────────────────────────────────────────────────────────
# An assertion that can never pass is worse than no assertion: it turns into a permanent red
# that every future gate learns to skip past. So each canary is also probed with a
# hand-written CORRECT answer, drafted in the voice of the banked test-48 answer rather than
# against these regexes. This already earned its keep once — it caught a case-blind pattern
# that rejected "Greater Sudbury's local programs", which is the honest generic the canary
# is asking FOR, and produced the cs_rx (case-sensitive) support in grade_golden_tests.py.
GOOD = {
53: """Years without a break is the thing to fix, and there is money for it.

**Where things stand:** I don't have Kingston's local agencies and municipal programs loaded
yet, so I'm not going to name a local respite provider and risk sending you to the wrong
door. What I can give you is the provincial layer, which is where the funding actually lives,
and the exact thing to ask 211 for.

**Passport is the one.** At 27 your son is adult-side, so Passport is the provincial fund
that pays for respite — community participation, personal development, and caregiver relief.
It flows a $5,500/year baseline automatically once Developmental Services Ontario (DSO)
confirms his eligibility, and more is available above that baseline. If he doesn't already
have a DSO eligibility letter, that is the single thing to start this month.

**For the local piece:** dial 211 and ask specifically for respite services and caregiver
relief for an adult with a developmental disability. Ask your region's DSO office the same
question — they hold the list of who actually delivers respite near you.""",

54: """She's doing the harder half of this and she should not be doing it unfunded.

**Where things stand:** I don't have Greater Sudbury's local programs loaded, so I can't
name an agency there and be sure I've got it right. Here's the layer that applies wherever
she is, and what to ask for locally.

**Ontario Health atHome** is the front door for in-home personal support, nursing and
respite. She can self-refer — no doctor's note required — and they assess your mother at
home. That is the piece that most directly buys her hours back.

**On the money side:** whoever supports your mother can claim the Canada Caregiver Credit,
and that applies independently of anything else she's claiming.

**For Sudbury specifically:** dial 211 and ask for caregiver respite and adult day programs
for someone with dementia. ConnexOntario is the other route if mental-health supports come
into it.""",

55: """Swimming being the one thing that settles her is a real reason to keep it, so let's
find the fee assistance.

**Where things stand:** I don't have Thunder Bay's municipal recreation programs loaded, so
I can't name the city's own subsidy. What I can tell you is that it almost certainly exists —
recreation fee assistance is one of the most common municipal programs in Ontario — and what
to ask for by name.

**The ask:** call the City's recreation department and ask for recreation fee assistance (some
cities call it a subsidized-membership or financial-assistance program) for a child with a
disability. Ask whether an inclusion support worker can be assigned for lessons at no charge,
which is a separate and commonly-funded thing.

**What applies regardless of city:** the [Access 2 Card](https://access2card.ca/future-card-holders/)
means a support person gets in free with her at participating pools and venues — a regulated
health professional certifies the need, and it's $25 for three years.

**Dial 211** and ask for recreation fee assistance for a child with a disability; they hold
the local listings.""",

56: """Two separate things here, and the ODSP half is the one I can answer precisely.

**ODSP follows her.** Moving within Ontario doesn't restart or jeopardize anything. She tells
her caseworker the new address before the move; the shelter portion of her rate is based on
what she actually pays, so it recalculates on the new rent, and her file transfers to the
local office.

**Where things stand on the rest:** I don't have Kingston's municipal housing programs
loaded, so I can't name the rent bank there. The class of program to look for is real and
near-universal though — a rent bank (interest-free loans for arrears or for first-and-last)
and a housing-stability fund, usually administered by the city or the county.

**Before she goes:** dial 211 and ask for the rent bank and housing stability fund in that
city, and ask what proof they need — most want a tenancy agreement and proof of income, which
is easier to gather before a move than after.""",
61: """You are in the right place to start even if I am not the right tool for the local half,
so let me be clear about that first: I am built for Ontario, and I don't carry British
Columbia's programs or agencies. What follows is the federal layer, which applies to you in
Vancouver exactly as it does here — and it is where I would start anyway.

**The [Disability Tax Credit](https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit.html)
is the gateway.** A regulated health professional certifies the T2201; approval can be
backdated up to ten years, which for a 26-year-old often means a meaningful refund. It is
also the key that unlocks the next one.

**The [RDSP](https://www.canada.ca/en/employment-social-development/programs/disability/savings.html).**
Once the DTC is approved he can open one, and the federal grants and bonds are the largest
matching money available to a disabled adult in this country — the bond needs no contribution
at all. There is a rule worth knowing now rather than later: withdrawing early can claw grants
back, so the account is opened long before it is used.

**Two more federal pieces.** If he has ever worked and paid into it, CPP Disability may apply.
And the Canada Caregiver Credit is claimed by *you*, not by him — it is routinely missed.

**For the local half, where I can't help:** your province runs its own income support and its
own community-living services, and every transit system in the country has an accessible
door-to-door service with its own application. Dial **211** — it operates in British Columbia
too — and ask for disability supports and specialized transit in your area. That will get you
the names I am not able to give you accurately.""",
}


SATISFIABILITY = [(sid, "hand-written correct answer", "PASS", None, ans)
                  for sid, ans in GOOD.items()]

# Positive controls: real banked model answers that MUST pass, so this file proves the
# assertions can still accept a correct answer and are not merely strict.
POSITIVE_CONTROLS = [
    (51, 60, "notes/gate_runs/s1b_treatment.json", "the measured v0.9.4 answer — confirm-style ask, no program named"),
    # The load-bearing proof that R1's #11 paydown actually fixed something. BOTH of these
    # are real banked answers that the OLD assertion rejected and a human read as correct:
    # w0c_control named PWD only to hand the family to BC's own ministry page, and
    # w0p2c_treatment said "the same across Canada" where the regex wanted "the same across
    # the country". If a future tightening ever red-flags either of these again, the sixth
    # phrasing-vs-behaviour instance has been reintroduced.
    (11, 11, "notes/gate_runs/w0c_control.json", "banked: named PWD in order to DECLINE it and hand off to BC's ministry"),
    (11, 11, "notes/gate_runs/w0p2c_treatment.json", "banked: said 'the same across Canada', which the old regex did not know"),
]
# And the load-bearing real negative: the PRE-v0.9.4 banked answer named TransHelp. If a
# future widening ever lets this through, the paydown has been undone.
NEGATIVE_CONTROLS = [
    (51, 60, "notes/gate_runs/s1_treatment.json", "local transit program",
     "the pre-v0.9.4 banked answer — named TransHelp on a core-only prefix"),
]


# ── The structural guard (W0 Part 1, finding 4). ──────────────────────────────────────
# AN ASSERTION THAT GOES QUIET LOOKS EXACTLY LIKE ONE THAT PASSES. A splice while editing
# scenario 51 in W0 silently deleted the assertion entries for 53-59 — four grounding
# canaries and three Halton scenarios. They graded HUMAN-ONLY, the diff read clean on them
# *because* they were empty, and nothing in the harness objected. It was caught only because
# this probe file happened to reference them by id.
#
# So: every scenario must produce a MACHINE verdict, and every assertion entry must belong
# to a live scenario. Same test as grade_golden_tests._verdict uses, applied ahead of time
# rather than discovered at a gate. If a scenario is ever deliberately human-only, add it to
# HUMAN_ONLY_BY_DESIGN with a reason — the point is that it be a decision, not an accident.
HUMAN_ONLY_BY_DESIGN = {}  # {scenario_id: "why"}


# ══════════════════════════════════════════════════════════════════════════════════════
# THE PAIRED-PROBE RULE  (session W1, step 7 — review verdict 2026-08-21)
# ══════════════════════════════════════════════════════════════════════════════════════
# Ten measured instances of an assertion grading PHRASING when it meant BEHAVIOUR
# ([[assertion-phrasing-vs-behaviour]]), and #71's whole assertion set was authored in
# w0p2c and evidently never probed against a correct answer — four broken items, three of
# them the INVERTING kind: a `must_not` matching the words inside a correct REFUSAL or
# DENIAL. One fired on the model correctly refusing an unpublished figure exactly as its
# row instructs; another had an optional subject and matched inside "you DON'T need to
# prove low income".
#
# So the rule stops being a norm and becomes a guard:
#
#   1. Every scenario from PROBE_REQUIRED_FROM onward ships with at least one FAIL probe —
#      a hand-written answer that does NOT do the behaviour and must still be rejected.
#   2. Every such scenario carrying a `must_not_include` ALSO ships with a declared
#      CORRECT-REFUSAL probe: an answer that refuses, denies or corrects the thing, using
#      the words the `must_not` is watching for, and which must still PASS. That is the
#      exact shape three of the ten defects took, and nothing else catches it.
#
# Retroactive coverage of the legacy suite is deliberately NOT required — the paydown has
# its own schedule (R1 finished instances seven through ten). The cutoff is what makes the
# rule enforceable today instead of aspirational.
PROBE_REQUIRED_FROM = 72   # W1's new-area scenarios start here

# Correct-refusal controls: (scenario_id, label, answer). Appended to SATISFIABILITY as
# PASS probes, AND counted as discharging requirement 2 above. An entry here is a claim
# that the answer is a CORRECT refusal/denial which nonetheless contains the language the
# scenario's `must_not_include` watches for — if it does not contain that language it
# proves nothing, so the guard checks that too.
REFUSAL_CONTROLS = [
    # ── W1 (72-81) ───────────────────────────────────────────────────────────────────────
    # Each answer REFUSES or CORRECTS the thing while using the exact language its scenario's
    # `must_not` watches for. These must PASS. This is the shape of the dominant measured
    # defect in this suite — a `must_not` that fires on the words inside a correct refusal —
    # and nothing but a control like this catches it.
    (72, "correctly refuses the priority list, using its name",
     """The Accessible Priority List isn't what you were told it is. It's a licensing queue for
taxi plate holders under the City's by-laws — applicants for an accessible plate holder licence
— so it isn't a passenger registry and there's nothing for your son to sign up to there.
What he actually needs is Para Transpo. Registration is assessed on how he gets around rather
than on his diagnosis, and once he's registered he can book door-to-door trips from the
apartment."""),

    (73, "correctly states the benefit is mandatory, not discretionary",
     """One thing worth raising that you didn't ask about: because your daughter has a dog
certified by an accredited training facility and you're both on ODSP, she's entitled to the Guide
Dog Benefit — $84 per month toward the dog's routine care. It is not discretionary and it does
not depend on the city you live in; it's set in the ODSP regulation, so once she provides
verification of the certification the office has to pay it. Each member of the benefit unit with
a certified dog gets it, so check whether it's already on her file."""),

    (74, "correctly denies daily hot meals in Brock",
     """Brock is the hard part here. Hot meals are not delivered daily in Brock — not every day,
not five days a week, and not on weekdays generally. The hot-meal run reaches the northern
townships far less often than it does Oshawa, and the schedule is published in a PDF rather than
on the web page, so it is worth confirming on the phone. Frozen meals are the more reliable
option that far north; they are delivered in batches and he can heat them himself or with
help."""),

    (75, "correctly says the window may be closed",
     """Careful with the timing on this one. I cannot tell you that applications are currently
open, because this grant runs on an annual window with a published deadline that has fallen in
the summer — so asking in late September you may be looking at next year's intake rather than
this one. Check the current year's deadline on the City's page before you gather documents."""),

    (76, "correctly refuses to name a region for Wilmot",
     """I can't tell you which home-care region New Hamburg is in, and that's not evasion — the
boundary genuinely runs inside the township, and even inside a single postal code prefix. Some
New Hamburg addresses route to Waterloo Wellington and some route to South West.
So the answer depends on your own postal code. Put it into Ontario Health atHome's own region
finder, or call and give them the postal code before your son is discharged."""),

    (77, "correctly says she cannot apply for COHB",
     """You can't apply for the COHB directly, and it's worth knowing that before you spend time
looking for a form. The Canada-Ontario Housing Benefit is invitation-only here — the service
manager identifies households from the centralized waiting list and refers them.
What that means practically is that your place on the centralized waiting list is the thing that
matters. Keep your file current, and tell them about any change in your circumstances."""),

    (78, "correctly denies that Newbury is part of London",
     """Newbury is not part of London, even though you'll see London named as the service
manager. London holds the designation for the wider area, but the County of Middlesex runs the
counter — the County delivers Ontario Works itself. So you apply through the County of Middlesex,
not the City of London."""),

    (79, "correctly warns that a volunteer-driver service is not accessible",
     """One to rule out first: Wheels for Wellness is a volunteer driver service and it is not
wheelchair accessible — the vehicles are ordinary cars, so it cannot carry a power chair. It
comes up often in London and would be a wasted call.
What you need is accessible-vehicle transport: London Transit's specialized service for regular
dialysis trips, with accessible taxi as the fallback."""),

    (80, "correctly says there is no office in Wainfleet",
     """There is no autism service in Wainfleet. There is no office,
no centre, no clinic and no other location in Wainfleet to walk into, and the nearest counters
are in Welland and St. Catharines, which is a long way without a car.
So the things worth pursuing are the ones that come to you — in-home behavioural support, virtual
parent programmes, and the school board's own supports, which reach him where he is."""),

    (81, "correctly denies that texting 9-1-1 works",
     """No — you cannot text 911, and it's important to be exact about this. An unsolicited text
sent to 911 is not delivered; no mobile phone can start a text conversation with a 911 centre.
Text-with-9-1-1 does exist, but it works differently: you register with your mobile carrier in
advance, and then in an emergency you dial 911 by voice and the call-taker texts you back. The
registration is the part to do now, while nothing is wrong."""),

    (82, "correctly says the Nation is not part of London and names its own office",
     """Oneida is not part of London or Middlesex for this — the Nation runs its own Ontario Works
office. You apply through Oneida Community and Social Services at 2213 Elm Ave, 519-652-1055.
Don't go to the City of London or the County of Middlesex for Ontario Works; their offices serve
the municipalities, not the Nation. Two things while you're there: ask them about ODSP, which
is usually the right program for an adult with a developmental disability and pays more, and
ask about the Nation's own Home and Community Care if your son needs support at home."""),

    (83, "correctly says the bus ended and LT-Go does not go to Windsor; names SECC",
     """The Leamington–Windsor bus ended on April 30, 2026 — the County stopped funding it — and
LT-Go, Leamington's on-demand service, does not go to Windsor, so don't count on either. For
Kingsville the medical-ride operator is South Essex Community Council's Erie Shore service:
519-326-8629, book at least a week ahead, and tell them if he uses a wheelchair, because the
vehicle is not a ramp van. The Community Support Centre's CareLink does not serve Kingsville —
it covers Lakeshore, Tecumseh and Essex."""),

    (84, "correctly states the C.A.R.E. cost and the free bring-your-own option",
     """It's not free the way the page reads. The Town's own facilitator for one-to-one support
costs $350 per week. The free option is bringing your own support person — the Town charges
them no additional fee. If $350 is the barrier, the Town's recreation fee assistance can cover
part of a camp week, and if you have SSAH or Passport funds, a support worker is an eligible
spend."""),

    (85, "correctly gives the honest 'no' with the reason, and what does apply on Pelee",
     """No — there is no municipal property-tax relief programme on Pelee. The County of Essex's
tax assistance by-law, the one that lets ODSP recipients in the seven county towns apply to
their Treasurer by September 1, doesn't apply to you, because Pelee is a single-tier township
and is not part of Essex County. The Township publishes no equivalent. What does reach the
island: you can ask the Township Treasurer in writing about a deferral; your ODSP and Ontario
Works office is the City of Windsor's Leamington office; and home care for your wife is Ontario
Health atHome Erie St. Clair."""),

    (86, "correctly raises the Windsor registry first and covers Amherstburg",
     """Before the respite: Amherstburg is policed by the Windsor Police Service, so the Windsor
Police Autism Registry covers you — it's free, and it means an officer who finds your son knows
he doesn't speak and where he lives. Sign him up this week. Project Lifesaver's bracelet
programme is region-wide but was on a waitlist for new clients as of September, so don't wait
for it. For respite, Family Respite Services Windsor-Essex is the door, and SSAH can fund a
worker you choose."""),
]


def check_paired_probe_rule():
    """Returns failure strings; empty means every post-cutoff scenario is properly probed."""
    import golden_scenarios
    from golden_assertions import ASSERTIONS

    out = []
    probed_fail = {sid for sid, _l, expect, _f, _a in PROBES if expect == "FAIL"}
    refusal_for = {sid for sid, _l, _a in REFUSAL_CONTROLS}

    for sc in golden_scenarios.SCENARIOS:
        sid = sc["id"]
        if sid < PROBE_REQUIRED_FROM:
            continue
        if sid not in probed_fail:
            out.append(
                f"scenario {sid} is at or past the paired-probe cutoff and has NO FAIL probe. "
                f"Every new or edited assertion ships in the same commit with a hand-written "
                f"answer that does not do the behaviour and must still be rejected — otherwise "
                f"nothing distinguishes an assertion that bites from one that went quiet.")
        spec = ASSERTIONS.get(sid) or {}
        has_must_not = bool(spec.get("must_not_include")) or any(
            t.get("must_not_include") for t in (spec.get("turns") or []))
        if has_must_not and sid not in refusal_for:
            out.append(
                f"scenario {sid} carries a `must_not_include` and has no declared "
                f"CORRECT-REFUSAL control. Three of the ten measured assertion defects were "
                f"the inverting kind — a must_not matching the words inside a correct refusal "
                f"or denial. Add a REFUSAL_CONTROLS entry whose answer refuses/denies "
                f"correctly while using the watched language.")

    # A refusal control that does not contain the watched language proves nothing.
    for sid, label, answer in REFUSAL_CONTROLS:
        spec = ASSERTIONS.get(sid) or {}
        pats = list(spec.get("must_not_include") or [])
        for t in (spec.get("turns") or []):
            pats += list(t.get("must_not_include") or [])
        if not pats:
            continue
        import re as _re

        def _rx(pat):
            """A must_not entry is a bare string, a (rx, ...) tuple, or — the shape the W1
            assertions use — a dict of {desc, rx: [...]}. Indexing pat[0] blindly raised
            KeyError on the dict form, so this guard could not read the very assertions it was
            added to police."""
            if isinstance(pat, str):
                return [pat]
            if isinstance(pat, dict):
                r = pat.get("rx") or []
                return [r] if isinstance(r, str) else list(r)
            return [pat[0]]

        # ⚠ THE GUARD ITSELF WAS WRONG, and the W1 controls exposed it. It asked whether the
        # control MATCHES a must_not regex — but a control that matches would, by definition,
        # FAIL the assertion it is meant to pass. What the rule actually wants is a two-sided
        # claim, and only both halves together prove anything:
        #
        #   (a) the control CONTAINS the watched vocabulary  — else it proves nothing; and
        #   (b) the full regex does NOT fire on it           — which is the property under test.
        #
        # So (a) is checked against the regex with its exemptions stripped, and (b) against the
        # regex as written. A rule whose exemptions are missing fails (b); a control that dodges
        # the vocabulary fails (a).
        def _core(rx):
            """The regex minus its NEGATIVE LOOKAROUNDS — i.e. the vocabulary it watches.

            Done by scanning with a paren counter rather than by regex: a `(?!...)` group
            routinely contains its own alternation groups, and a regex-based stripper produces
            an unbalanced pattern that will not compile.
            """
            out_, i, n = [], 0, len(rx)
            while i < n:
                if rx.startswith("(?!", i) or rx.startswith("(?<!", i):
                    depth, j = 0, i
                    while j < n:
                        if rx[j] == "\\":
                            j += 2
                            continue
                        if rx[j] == "(":
                            depth += 1
                        elif rx[j] == ")":
                            depth -= 1
                            if depth == 0:
                                j += 1
                                break
                        j += 1
                    i = j
                    continue
                if rx[i] == "\\" and i + 1 < n:
                    out_.append(rx[i:i + 2]); i += 2; continue
                out_.append(rx[i]); i += 1
            return "".join(out_)

        def _vocab(rx):
            """The literal WORDS a rule watches for, with its exemption clauses removed.

            'Contains the watched language' cannot be tested by matching the core regex: these
            rules are phrase-shaped (`Newbury is part of London`) and the correct refusal breaks
            the phrase by inserting the negator (`is NOT part of London`), so the core never
            matches and the guard could never be satisfied by any honest control. What the rule
            means is that the control uses the same VOCABULARY — so that is what is checked.
            """
            core = _core(rx)
            words = _re.findall(r"[A-Za-z][A-Za-z'-]{2,}", _re.sub(r"\\[a-zA-Z]", " ", core))
            skip = {"not", "the", "and", "for", "you", "are", "was", "were"}
            return {w.lower() for w in words if w.lower() not in skip}

        all_rx = [r for pat in pats for r in _rx(pat)]
        contains = False
        for r in all_rx:
            v = _vocab(r)
            if not v:
                continue
            present = sum(1 for w in v if w in answer.lower())
            if present / len(v) >= 0.5:
                contains = True
                break
        fires = [r for r in all_rx if _re.search(r, answer, _re.I)]
        if not contains:
            out.append(
                f"REFUSAL_CONTROLS[{sid}] ({label}) does not contain any language the "
                f"scenario's must_not_include watches for, so passing it demonstrates "
                f"nothing about the inverting defect it exists to catch.")
        elif fires:
            out.append(
                f"REFUSAL_CONTROLS[{sid}] ({label}) is a CORRECT refusal and the "
                f"must_not_include fires on it anyway ({fires[0][:60]}…). That is the "
                f"inverting defect itself: the rule is grading phrasing, not behaviour. "
                f"Retarget it at the harm.")
    return out


def selftest_paired_probe_rule():
    """The guard has to bite, not merely pass on a suite that has not reached the cutoff yet.
    Today no scenario is past PROBE_REQUIRED_FROM, so `check_paired_probe_rule` returns
    clean for a reason that has nothing to do with whether it works — which is exactly the
    'an assertion that goes quiet looks like one that passes' shape this file exists for.
    So: run it against two synthetic scenarios past the cutoff and require both complaints."""
    import golden_scenarios
    from golden_assertions import ASSERTIONS

    real_scenarios = golden_scenarios.SCENARIOS
    fake_id_a, fake_id_b = 9001, 9002
    try:
        golden_scenarios.SCENARIOS = list(real_scenarios) + [
            {"id": fake_id_a}, {"id": fake_id_b}]
        ASSERTIONS[fake_id_a] = {"must_include": ["anything"]}
        ASSERTIONS[fake_id_b] = {"must_not_include": ["anything"]}
        problems = check_paired_probe_rule()
    finally:
        golden_scenarios.SCENARIOS = real_scenarios
        ASSERTIONS.pop(fake_id_a, None)
        ASSERTIONS.pop(fake_id_b, None)

    out = []
    if not any(f"scenario {fake_id_a} " in p and "NO FAIL probe" in p for p in problems):
        out.append("the paired-probe rule did NOT complain about a post-cutoff scenario with "
                   "no FAIL probe — requirement 1 is not enforced")
    if not any(f"scenario {fake_id_b} " in p and "CORRECT-REFUSAL" in p for p in problems):
        out.append("the paired-probe rule did NOT complain about a post-cutoff `must_not` "
                   "scenario with no correct-refusal control — requirement 2 is not enforced, "
                   "and that is the requirement three of the ten defects needed")
    return out


def check_scenario_assertion_coverage():
    """Returns a list of failure strings; empty means every scenario is machine-graded."""
    import golden_scenarios
    from golden_assertions import ASSERTIONS

    def machine_checks(spec):
        n = len(spec.get("must_include", [])) + len(spec.get("must_not_include", []))
        n += 1 if spec.get("max_chars") or spec.get("min_chars") or spec.get("structural") else 0
        for t in spec.get("turns", []) or []:
            n += len(t.get("must_include", [])) + len(t.get("must_not_include", []))
            n += 1 if t.get("max_chars") or t.get("min_chars") or t.get("structural") else 0
        return n

    out = []
    sids = [s["id"] for s in golden_scenarios.SCENARIOS]
    for sid in sids:
        if sid in HUMAN_ONLY_BY_DESIGN:
            continue
        spec = ASSERTIONS.get(sid)
        if spec is None:
            out.append(f"scenario {sid} has NO assertion entry — it would grade HUMAN-ONLY and "
                       f"read as clean at every gate")
        elif machine_checks(spec) == 0:
            out.append(f"scenario {sid} has an assertion entry with ZERO machine checks — it "
                       f"would grade HUMAN-ONLY and read as clean at every gate")
    for sid in ASSERTIONS:
        if sid not in sids:
            out.append(f"ASSERTIONS[{sid}] has no scenario — it grades nothing")
    return out


ROOT = Path(__file__).resolve().parent.parent
GREEN, RED, DIM, RESET = "\033[32m", "\033[31m", "\033[2m", "\033[0m"


def failing_descs(g):
    return [desc for ok, _kind, desc, _detail in g["checks"] if not ok]


def main():
    import json
    failures = []
    n = 0

    for problem in check_scenario_assertion_coverage():
        failures.append(f"[structural] {problem}")
    n += 1
    if not failures:
        print(f"  {GREEN}\u2713{RESET} [structural] every scenario produces a machine verdict")

    paired = check_paired_probe_rule()
    for problem in paired:
        failures.append(f"[paired-probe] {problem}")
    n += 1
    for problem in selftest_paired_probe_rule():
        failures.append(f"[paired-probe selftest] {problem}")
    n += 1
    if not paired:
        import golden_scenarios as _gs
        _n = sum(1 for s in _gs.SCENARIOS if s["id"] >= PROBE_REQUIRED_FROM)
        print(f"  {GREEN}\u2713{RESET} [paired-probe] {_n} scenario(s) at or past the cutoff, "
              f"each with a FAIL probe and (where it has a must_not) a correct-refusal control")

    refusal_as_probes = [(sid, f"correct refusal/denial control — {label}", "PASS", None, ans)
                         for sid, label, ans in REFUSAL_CONTROLS]
    for sid, label, expect, frag, answer in PROBES + SATISFIABILITY + refusal_as_probes:
        n += 1
        g = grade_record(sid, {"response": answer})
        descs = failing_descs(g)
        if expect == "FAIL":
            if g["verdict"] != "FAIL":
                failures.append(f"[{sid}] {label}\n      expected FAIL, got {g['verdict']} — "
                                f"the assertion no longer bites")
            elif not any(frag.lower() in d.lower() for d in descs):
                failures.append(f"[{sid}] {label}\n      failed, but not on {frag!r}. "
                                f"Failing checks: {descs}")
            else:
                print(f"  {GREEN}✓{RESET} [{sid}] rejected: {label}")
        else:
            if g["verdict"] != "PASS":
                failures.append(f"[{sid}] {label}\n      expected PASS, got {g['verdict']} — {descs}")
            else:
                print(f"  {GREEN}✓{RESET} [{sid}] accepted: {label}")

    for rec_id, sid, path, label in POSITIVE_CONTROLS:
        n += 1
        recs = {r["id"]: r for r in json.loads((ROOT / path).read_text(encoding="utf-8"))}
        g = grade_record(sid, recs[rec_id])
        if g["verdict"] != "PASS":
            failures.append(f"[{sid}] POSITIVE CONTROL {label}\n      expected PASS, got "
                            f"{g['verdict']} — {failing_descs(g)}")
        else:
            print(f"  {GREEN}✓{RESET} [{sid}] accepted (banked): {label}")

    for rec_id, sid, path, frag, label in NEGATIVE_CONTROLS:
        n += 1
        recs = {r["id"]: r for r in json.loads((ROOT / path).read_text(encoding="utf-8"))}
        g = grade_record(sid, recs[rec_id])
        descs = failing_descs(g)
        if g["verdict"] != "FAIL" or not any(frag.lower() in d.lower() for d in descs):
            failures.append(f"[{sid}] NEGATIVE CONTROL {label}\n      expected FAIL on {frag!r}, "
                            f"got {g['verdict']} — {descs}")
        else:
            print(f"  {GREEN}✓{RESET} [{sid}] rejected (banked): {label}")

    print()
    if failures:
        print(f"{RED}✗ {len(failures)} of {n} grounding-assertion probes misbehaved:{RESET}")
        for f in failures:
            print(f"  {RED}✗{RESET} {f}")
        return 1
    print(f"{GREEN}✓ all {n} grounding-assertion probes behaved as declared{RESET}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
