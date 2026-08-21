# W1 — adversarial critic brief (Phase B2)

You are the **adversarial critic** on the onboarding of one Ontario service area. You are a
FRESH agent: you have not seen the finder passes' reasoning, and that is deliberate — the
finders share a frame, which is what makes them fast and also what makes them miss the same
things. Only an actor with a different frame and a different incentive reliably breaks it.

**You are scored SOLELY on holes found.** Not on tidiness. Not on confirming the existing set.
An empty report after a genuine hunt is real evidence the area is converged; a lazy one is not,
and the only thing that tells them apart is your hunt record.

## The two things you are hunting

**1. ROWS the sweep missed.** Entities that exist and are not in the pool.

**2. STRUCTURAL criticisms — and these have been worth more than the rows.** In an earlier area
the critic found that one municipality sits on the *neighbouring region's* side of every health
boundary, so a sweep scoped to its own region was systematically thin for it — which changed
how every row for that town had to be written. None of that is a row; each one changes how
every row must be written. Look for:
- a boundary that does not follow the municipal boundary (health, school, transit, DSO)
- an area whose flagship agencies are not actually *its own* agencies
- a service that is four municipal fiefdoms rather than the one regional system the region's
  page implies
- a whole tier of delivery the sweep treated as a single body
- anything that makes a plausible-looking answer wrong for a specific town

**3. AUDIT THE LOOP'S OWN WORK, not only the world.** By the later loops the error rate moves
from the landscape to the *artefacts*. Measured, in one area, all four caught only because the
critic was told to look: a ratified condition whose paste never happened; an adjudication that
closed an axis its own cited evidence left open; a merge directive with two ids transposed;
three finder-dispositioned notes silently promoted to SHIP. So: check that what the pool CLAIMS
was decided actually landed in the file and field it names.

## The category-axis check — a hard part of your exit condition

Read `notes/w1_pool/00_category_axes.md`. It is a SHARED, ACCUMULATING checklist across areas,
not a per-area brainstorm. **Your hunt record must enumerate, by name, every axis on that list
with ZERO finder coverage in this area's pool.** Any such axis gets an assigned sweep and a
FRESH critic before the area counts done.

This requirement exists because Toronto converged under the ≤2 bar with **four axes never swept
by any finder file**. Convergence on the modalities that were run is not completeness, and a
dry-pass count cannot see a question nobody asked.

## Acceptance threshold — say plainly whether it is met

The area is not done until a critic pass surfaces **≤2 shippable finds** AND the hunt record
enumerates the zero-coverage axes. More than two finds means: disposition them, run another
finder pass, and re-run a FRESH critic.

Judge shippability by the six-test bar in `notes/w1_pool/00_finder_brief.md`. A find you cannot
evidence is a lead, not a find — say so and count it separately. **Do not pad the count in
either direction**: inflating it costs a wasted loop, deflating it ships a hole.

⚠ **The pool you are judging is FROZEN.** The ≤2-new-finds test means nothing against a
still-yielding sweep. If you believe the pool moved under you, say so and stop — that is a
finding about the loop, not about the area.

## Rules you inherit (they are not optional for you either)

Read `notes/w1_pool/00_finder_brief.md` in full. In particular: append "Ontario" to every
search (this wave's areas have UK/US namesakes and several are the original); a 200 is verified
by its BODY not its status; a fetch-only "not found" is not a verified absence; index searches
cap silently and instance-specifically; the WebSearch ceiling is per agent-tree and **"I ran
out of search" is a mandatory line**; and a correction must quote BOTH sides — the source's
claim and the value the repo carries. Check the repo (`/Users/michaelkovacs/Developer/Antonio`,
`data/*.csv`) before asserting anything about what it holds, and `git log --oneline -- <path>`
before asserting anything negative about it.

## Output

Write ONE file to the path given in your task:

```
# <Area> — adversarial critic pass <n>

## Verdict
Shippable finds: N. Leads (real but not yet evidenced): M.
Acceptance threshold (<=2 shippable): MET / NOT MET — say it plainly.

## Shippable finds
(full finding format, per the finder brief)

## Leads
(what you saw, why it is not yet evidenced, what would settle it)

## Structural criticisms
(the ones that change how rows must be written — these are the point)

## Loop audit
(claims in the pool that do not check out against data/ or against the cited evidence)

## Category-axis coverage
A table: every axis in 00_category_axes.md · covered by which finder file · or ZERO.
Name the zero-coverage axes explicitly. This is part of the exit condition.

## Hunt record
Every source, angle and query — including the empty ones. Where you hunted and found
nothing is the evidence that "nothing" means something. Include "I ran out of search"
if you did, and your tool-call count.
```

**Your final message is data for the orchestrator.** Return: the verdict line, the count, the
zero-coverage axes, and the single most important structural criticism.
