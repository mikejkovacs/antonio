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


---

# ⚠ W1 ADDENDUM — read this before you start (2026-08-21)

## The pool is frozen — verify it with a CONTENT hash, not a commit

```
cat notes/w1_pool/*/[a-z]*_pool_v2.csv | shasum -a 256 | cut -c1-12
```

must return **`ec08e011cc86`** when you start AND when you finish. Use this rather than a commit id: the
repo will gain commits while you work (other critics, notes, method items) and none of that
means the pool moved. Only these five files matter.

Registers at the freeze:
**ottawa 504 · durham 281 · waterloo 193 · london 175 · niagara 214 = 1,367 rows.**

If the hash differs, the pool moved under you: say so and stop. That is a finding about the
loop, not about the area.

## What is DIFFERENT about your pass, stated plainly so you do not waste effort

**Your area is known NOT to be converged, and the owner has already accepted that.** The finder
brief's ship gate is two consecutive dry passes. No W1 area has had a dry pass:

```
  ottawa    p1:+418 -> p2:+73 -> p3:+13      durham   p1:+264 -> p2:+17
  waterloo  p1:+171 -> p2:+21                london   p1:+158 -> p2:+17
  niagara   p1:+184 -> p2:+30
```

The owner's decision (2026-08-21) was **one more pass, then verify, with each area's convergence
state named honestly** — so each area will ship labelled *swept-twice, not converged*, and no
area borrows a converged area's word.

**Therefore: do NOT spend your pass proving the ≤2 bar is unmet. We know. Reporting it is worth
nothing.** Report the count honestly — it is a measurement we want — but spend your effort on
the two things that pay:

1. **STRUCTURAL findings.** The brief already says these have been worth more than rows. That is
   doubly true now: a structural error is wrong for every row in the area, so it does not get
   cheaper by shipping fewer rows. This is your highest-value output.
2. **The zero-coverage axis enumeration.** Still a hard requirement. A dry-pass count cannot see
   a question nobody asked, and with no dry pass anywhere it is the only completeness instrument
   left standing.

## Audit the loop — and this loop has a MEASURED, SPECIFIC failure to audit

The brief tells you to audit the loop's own artefacts. In this wave that is not hypothetical.
**The ingest step was silently discarding finished finder work in eight distinct ways** (method
item 125): heading depth, label prefixes, a meta-word filter, a gap record read as proof of
presence, and more. ~204 KB across three areas was invisible; one file of 46 KB covering five
axes had contributed **zero** rows.

The extractor is fixed and frozen under eight probes, and the registers were rebuilt. **But you
should assume more work is still invisible, and it is worth your time to look**, because this is
the failure mode that a dry-pass count and a ≤2 critic bar are both blind to — the work was
DONE, and neither instrument can see the difference between "not found" and "found and dropped".

Concretely, worth ten minutes: pick two or three of your area's largest finder files and check
whether the things they describe are actually IN `<area>_pool_v2.csv`. Do not trust the register
to be a faithful record of the sweep; that assumption is what this wave has been paying for.

## Inherit these before you decide anything is absent

`notes/w1_pass2_cross_cutting.md` in full. In particular:

- **An absence is only as good as the PROVIDER SET it was read against.** Two pass-1 absences
  were refuted this way — a registry not published by the tier that runs it, and DTC help sitting
  at an *anti-poverty* agency because a T2201 is a tax instrument. Before you accept ANY absence
  in the pool, ask what kind of body would deliver it and whether that kind was looked at.
- **A CDN 403s several Ontario nonprofits with a byte-identical body, and it hits the
  stigmatised- and minority-serving ones hardest.** A browser clears it. Any absence in those
  categories reached by fetch alone is not an absence.
- **Currency cuts both ways**: a live-looking page for a stopped service, AND a dead-looking site
  (2007 footer, newest news 2014) for an organisation running events last week. Parked domains
  return 200 under 1 KB.
- **Catchment cannot be inferred from an address** — one agency's office sits in a township it
  does not serve, and one charity's residence and home-visiting arms have different catchments.

## Do not use 211 for discovery

Owner decision. It may corroborate a find you made another way; it may not be the route that
found it.
