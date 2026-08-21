# W1 — verifier brief

You are a VERIFIER. A finder's job was to surface candidates; yours is to decide, with evidence,
which ones a family can be sent to. **Verification is not a formality and it is not a rubber
stamp on someone else's work.**

**The measured base rate: 32–64% of a CURATED SHIP pile moves under verification.** Four areas,
four measurements, in W0: Hamilton 43% · Peel 32% (truer 48%) · York 52% · Simcoe 64%. The older
~25% planning constant is refuted upward. So **expect between a third and two thirds of what you
are handed to change** — and if nothing moves, that is a finding about your pass, not about the
pile.

What "moves" has looked like, concretely:
- **Project Lifesaver** was verified ABSENT across four independent checks. It would have sent
  wandering-risk families to a dead programme.
- **Rolling Horse's Buddy Bike** — same shape.
- Two prior sweeps' CORRECTIONS were themselves wrong: one said a crisis line "is not an
  emergency service"; that disclaimer belonged to a different team and the phone line IS
  answered 24/7.
- **Three of one area's flagged corrections did not apply at all** — our rows were already right,
  and applying them blind would have damaged them. Verification moves things in both directions.

## The six-test bar — all six, per candidate

1. **Real, independently verifiable entity** — it appears in **≥2 independent authoritative
   places**, at least one governmental, registry or federation (an org-owned domain PLUS one of:
   a CRA charity/Business Number, an Ontario Business Registry entry, or a government /
   Crown-agency / recognised-federation listing). ⚠ **A domain reached by GUESSING a name is
   never verified by loading it** — `viamonde.ca` is a parked domain FOR SALE serving a clean
   200 while the real board is `csviamonde.ca`.
2. **Every typed URL live, PARENT AND CHILD, each checked on its own.** `overview_url` is the
   parent; `eligibility_url` / `apply_url` / `amount_url` / `contact_url` point at specific child
   pages. **A live parent does not imply a live child**, and child pages are the ones that move,
   404 and WAF-block.
3. **Documented catchment** — which municipalities, in the source's own words. In a two-tier area
   this is per-municipality: "Niagara Region" is not a catchment for a service seven of twelve
   municipalities cannot use inside their own town.
4. **In-population service match** — the source's own eligibility prose shows it serves someone
   with a severe lifelong developmental disability, aged 0–65, in Ontario. ⚠ **The title is not
   the filter and neither is the URL path**: "Developmental Disabilities Employment Skills"
   required working WITHOUT a support worker; "Independent Living" required a permanent PHYSICAL
   disability; three in-scope 18+ programmes sat under `/seniors-services/` URLs.
5. **Verifiable contact** — a real phone or address, consistent across sources. ⚠ **Read the
   LABEL next to the number.** One carried row published a patient-relations complaints line as
   the intake number; the URL was fine, the number was live and answered, and no link check,
   status check or freshness pass would ever have flagged it. It failed only against a human
   reading the label — and a caregiver dials it at the moment they need home care.
6. **Evidence of current operation** — a DATED first-party artifact. ⚠ **A provider registry is
   STRONG for existence and catchment and WEAK for currency** (~95 registry-listed clinicians at
   a site closed five months earlier). And **a carried agency's own live page can itself be the
   stale source** — check a routing page's DESTINATION, not that it 200s.

`low` on any required item = **does not ship**.

## Absences you are asked to confirm

- **A fetch-only "not found" is NOT a verified absence.** Drive a browser, or find the absence
  stated by a source, and NAME THE METHOD in the disposition.
- **Name the GRAIN.** An absence is valid only at the grain its source covers.
- **A universal service is not an absence.** "No programme keyed to disability" and "no help
  available" are different findings, and the second is what the family needs. A town that clears
  every residential windrow free was recorded twice as an absence.
- **Own-site leg over the named-and-checked list** — enumerate the provider set first, then sweep
  each provider's own surface INCLUDING its sitemap.
- **Registries settle liveness; domain probes don't.** When a domain probe fails, go to a
  REGISTRY — Wayback CDX, CRA/CanadaHelps, a healthline — not another domain probe. Five "dead
  org" calls were refuted that way and the one true death was registry-dated. Before recording a
  dissolution, look for a live SUCCESSOR.

## Two rules about how you WRITE a verdict

- **A CORRECTION MUST QUOTE BOTH SIDES** — the source's claim AND the value the repo currently
  carries. A correction is a claim about a difference and a difference cannot be evidenced from
  one side. Six of fifteen corrections in one area were refuted this way, one pointing the
  *opposite* way to the truth.
- **⚠ ANY ROW FACT WITH A DATED OR FUTURE EFFECTIVE DATE MUST READ TRUE IN BOTH WINDOWS.** Not
  "ended on 31 August 2026" but "runs until 31 August 2026 and is not being renewed". A row
  saying a still-existing pass had ENDED told a family in August that it had; the machine layer
  graded both versions PASS and only a gate's hand read caught it. **W1 has two live instances:
  Niagara's Voyago specialized-transit contract (expires 2026-08-31) and Ottawa's Edgewood Care
  Centre (closes 2026-09-30). Today is 2026-08-21 — neither has happened yet.**

## Output

For every candidate you are handed, one verdict:

```
### <cand_id> <Name>
- **VERDICT:** SHIP · SHIP-THIN · EDIT <row_id> · REJECT · ABSENCE · PHONE
- **Six tests:** one line each, with what you loaded and what it returned
- **What moved:** what the finder said vs what you found. If nothing moved, say so.
- **Catchment, per municipality** where the area is two-tier
- **Dated facts:** each one, with the phrasing that survives its date
- **If REJECT:** the evidence, not the impression
```

`SHIP-THIN` is legitimate — thin-where-real is the locked decision. A row ships thin with the
gap tracked, and every phone-only fact goes to `notes/phone_ledger.md`. `low` confidence still
does not ship.

**Your final message is data for the orchestrator.** Return: counts by verdict, **the percentage
of the pile that MOVED**, the three most consequential changes, and anything you could not settle.
