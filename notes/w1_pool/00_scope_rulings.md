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

**✅ THE CONDITION IS MET (verified 2026-08-21).** PPRC appears **on WCG's own provider list** —
WCG being Ottawa's Employment Ontario Service System Manager — and is corroborated first-party as
an *"approved service provider for MLITSD, Integrated Employment Services Delivery"*. It is a
contracted EO provider, not a private firm with an EO-adjacent claim. **The employer-side
"Disability Awareness" training remains fee-based and OUT of scope**; only the free-to-jobseeker
stream ships.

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

**Two conditions were set on the row. ⚠ BOTH HAVE NOW BEEN CHECKED, AND THE FIRST ONE WAS
WRONG IN A WAY WORTH RECORDING.**

1. ~~The catchment is TWO WARDS~~ — **REFUTED, 2026-08-21, by the pass-2 gap-fill agent.**
   **The eastward expansion HAPPENED on 15 June 2026 — two months BEFORE the sweep that
   reported it as prospective.** And the boundary is now published **in STREETS, not wards**,
   running east to St-Laurent Boulevard. **Any ward-based answer is the wrong SHAPE**, not
   merely the wrong extent: a family does not know which ward they live in, and the service
   itself has stopped describing itself that way.
   *The lesson is not about ANCHOR.* A condition set on a row from a finder's snapshot is a
   claim with a date on it, and this one aged out **before it was written**. When a row's
   catchment is described as "expanding", the condition to impose is **"establish the boundary
   as of today, in the terms the service itself publishes"** — not "carry the current boundary
   and flag the expansion".
2. **The dated-fact rule still applies and still binds** — the row must read true in both
   windows. It simply resolves the other way now: the expansion is DONE, so it is written as
   the current boundary rather than as a prospect.

## O315 · ROSSS Transportation — **not a scope question; a phone call**

Not a finder disagreement. ROSSS's own site says *"our rural seniors and adults with
disabilities"* (no age floor); a 211 listing asserts a **65+ minimum**. Third-party registries
are STRONG for existence and WEAK for currency and detail, so the own-site framing is the better
evidence — but not good enough to ship a row on. **Phone ROSSS.** If the floor is genuinely 65+,
it leaves scope under the population bounds and becomes an absence with a method.
