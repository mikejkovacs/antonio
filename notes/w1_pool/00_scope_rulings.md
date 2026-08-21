# W1 — scope rulings

Where two finders disagree about whether something is in scope, the disagreement is settled
**against the rule and the precedent already in `data/`**, not by preference — and the ruling is
written down so the next area does not re-litigate it.

---

## O167 · Performance Plus Rehabilitative Care (PPRC), Ottawa — **IN SCOPE, subject to verification**

**The disagreement.** `04_provlocal` listed it at HIGH confidence among Ottawa's named Employment
Ontario disability-stream providers. `05_news` recommended EXCLUDING it: a Canadian-owned,
for-profit vocational-rehabilitation company since 1994, and *"the brief's OUT-of-scope list
explicitly excludes private businesses."*

**Ruling: for-profit status is NOT disqualifying when the service is publicly funded and free to
the family.** The exclusion's own examples are all bodies **selling services to families** — law
firms, equipment retailers, private clinics. That is the thing being excluded: a family paying
out of pocket to a business. An Employment Ontario provider is a provincial programme delivered
locally, free to the jobseeker, and the runbook's Kind-2 rule covers it exactly: *the programme
stays a single provincial record; the local delivery fact attaches as a provider record.*

**The precedent is already shipped, twice.** `loc_employnext` is a live row for an Employment
Ontario Service System Manager. And W0's Peel pool adjudicated **WCG Services — a for-profit —
as SHIP**, with the rationale: *"The standing fact routes everyone except First Nations sites to
Employment Ontario. This names WHO that is in Peel — without it the route dead-ends."* Excluding
PPRC on for-profit grounds would contradict a decision this project already made and shipped.

**What verification must still establish**, because the ruling is conditional on it: that PPRC
is genuinely a **contracted Employment Ontario provider serving Ottawa** — not a private
vocational-rehab firm with an EO-adjacent claim. And its **employer-side "Disability Awareness"
training is fee-based and OUT of scope**; only the free-to-jobseeker stream ships. If the EO
contract cannot be evidenced, it REJECTS — but on evidence, not on its tax status.

## O186 · ANCHOR (Alternate Neighbourhood Crisis Response), Ottawa — **IN SCOPE, scoped to its wards**

**The disagreement.** `05_news` wrote it up at HIGH confidence (mental-health and substance-use
crisis is an in-scope category). `07_browser`, hitting it independently, wrote: *"general
crisis-response, not disability-gated on its face — flagged as a LEAD."*

**Ruling: it ships.** The relevance test is not "is eligibility gated on disability" — it is
whether the thing is **disability-specific OR clearly disability-relevant**. The rule's own
example of the second kind is transit for a non-driver: a universal service that is
load-bearing for this population by circumstance.

**A non-police crisis response is that, and more sharply than most.** For a family whose adult
child with a developmental disability is in crisis, *who arrives at the door* is among the
highest-stakes facts in the entire landscape. The rule excludes things whose relevance is only
routing — here the routing IS the value, and it is life-safety routing.

**Precedent, again already shipped: COAST is carried twice** — `loc_coast_halton` and
`prog_coast_hamilton` — and COAST is a general mental-health crisis team, not developmental-
disability-gated. ANCHOR is the same class.

**Two conditions on the row, both non-negotiable:**
1. **The catchment is TWO WARDS, not the city.** Somerset and Kitchissippi as of this sweep,
   wider than the Centretown-only pilot boundary in the Year One staff report. A row that
   implies city-wide coverage sends a family in Orléans to a service that will not come.
2. **"Expanding east at the end of Q2 2026" must read true in BOTH windows** — the v1.13 tense
   rule. Write the current boundary and the expansion as dated and prospective, never as done.

## O315 · ROSSS Transportation — **not a scope question; a phone call**

Not a finder disagreement. ROSSS's own site says *"our rural seniors and adults with
disabilities"* (no age floor); a 211 listing asserts a **65+ minimum**. Third-party registries
are STRONG for existence and WEAK for currency and detail, so the own-site framing is the better
evidence — but not good enough to ship a row on. **Phone ROSSS.** If the floor is genuinely 65+,
it leaves scope under the population bounds and becomes an absence with a method.
