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

⚠ **BEFORE YOU START: VERIFICATION HERE IS EDITING, NOT TRIAGE.** A corroboration pass in this
wave took **17 single-witness SHIP proposals and returned 17 corroborated-WITH-CORRECTION and
ZERO clean.** Not one was refuted; not one was right as written. W0's measured "32–64% of a
curated SHIP pile moves" reads as *rejection* — that pass says the movement is mostly
**COMPLETION**: a missing second site, an unstated eligibility clause, an administrative fee, a
wrong extension. **A verifier who sorts ship-from-reject will mark 17 of 17 "confirmed" and lose
every correction.** The `what moved` line is the load-bearing field on your verdict, not the
verdict itself.

⚠ **AND CHECK THE CORROBORATION BEFORE YOU TRUST IT.** `211ontario.ca`, `211north.ca`,
`211central.ca` and `cneo-nceo.ca` are **skins over ONE dataset** — identical 8-digit record ids —
so a candidate marked "found in two indexes" may have **one witness published twice** (the Ottawa
register makes that claim explicitly on at least two rows). And a **detail endpoint is not
portal-scoped**: a record id from another region's portal resolves in full on this one's URL.
**Corroboration is by BACKEND, not by hostname** — record-id shape is the cheap test (healthline
family 5–6 digits; 211 skins exactly 8). **Catchment comes from the record's own `Service Area(s)`
and eligibility prose, never from the URL it was reached by.**

For every candidate you are handed, one verdict:

```
### <cand_id> <Name>
- **VERDICT:** SHIP · SHIP-WITH-CORRECTION · SHIP-THIN · EDIT <row_id> · REJECT · ABSENCE · PHONE
- **Six tests:** one line each, with what you loaded and what it returned
- **What moved:** what the finder said vs what you found. If nothing moved, say so.
- **Catchment, per municipality** where the area is two-tier
- **Dated facts:** each one, with the phrasing that survives its date
- **If REJECT:** the evidence, not the impression
```

**`SHIP-WITH-CORRECTION` is the EXPECTED verdict, not an exception** — see the note above; it is
what 17 of 17 came back as. Use `SHIP` only when the candidate is right as written, and say so
explicitly, because a clean pass is now the surprising outcome.

`SHIP-THIN` is legitimate — thin-where-real is the locked decision. A row ships thin with the
gap tracked, and every phone-only fact goes to `notes/phone_ledger.md`. `low` confidence still
does not ship.

**Your final message is data for the orchestrator.** Return: counts by verdict, **the percentage
of the pile that MOVED and how much of that movement was CORRECTION versus REJECTION** (they are
different findings and only the split is actionable), the three most consequential changes, how
many candidates' claimed corroboration turned out to be one backend, and anything you could not
settle.

---

## ⚠ What the register's own fields are and are NOT (added 2026-08-21)

The candidate registers (`notes/w1_pool/<area>/<area>_pool_v2.csv`, 986 rows across five areas)
were built **mechanically** by `scripts/w1_extract_pool_candidates.py`. Read their fields for
what they are:

- **`proposed_disposition` is `VERIFY-FIRST` on every machine-extracted row.** That is not a
  recommendation. It is the script declining to have an opinion. **Nothing in these registers has
  been dispositioned by judgement.**
- **`confidence` is the FINDER'S SELF-REPORT**, normalised to the enum by a script. `high` means
  a finder wrote "high", nothing more. It is not corroboration, it is not a second witness, and
  it must not shorten your six tests. Where the finder qualified it in prose, that prose is
  preserved verbatim in `rationale` as `[finder's confidence note: …]` — **read it**, because the
  qualification is usually the interesting part ("high on existence, medium on operational
  detail" is two different verdicts wearing one word).
- **`provenance` is `source file :: heading`.** Every row can be read back to the sentence that
  produced it. If a claim looks thin, open the finder file before you reject — the block often
  says more than the register row does.
- **`kind=amendment`** rows are not candidates. They amend an existing row (`AMEND-<id>`) and
  must be folded into their target, not shipped.

**One caution about how these rows got here.** The extractor was calibrated against names
`grep`-confirmed present and absent, and it now recovers 5/5 of the confirmed misses with 0/5
false positives — but its first version reported 177 missing candidates of which the first six
checked were all already carried. It is an instrument, and instruments have error bars. If a row
looks like a duplicate of another row, it may be; say so and name the other id.

**Ottawa additionally has a lead pile that is NOT in the register:**
`notes/w1_pool/ottawa/ottawa_prose_only_leads.csv` — names that appear only inside finder prose.
Those are leads, not findings. They are being triaged separately; do not verify from that file.
