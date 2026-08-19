# PEEL — CORRECTIONS FROM FINDER 09 (zero-coverage axis sweep)

Run date 2026-08-19. Four corrections, all first-party or index-verified.

---

## C1 — The Peel Regional Police VPR eligibility in the pool is TOO NARROW, and the narrowing excludes real families
**The claim being corrected:** `08_critic.md` §2.1 states the in-population eligibility as
*"Autistic, on the Autism Spectrum, living with Dementia/Alzheimer's Disease or other related
disorders"* or *"Wander or get lost and cannot communicate or return to safety on their own"*,
sourced from `peelpolice.ca`.

**What the same registry's own record says, verbatim** (`centralwesthealthline.ca/displayService.aspx?id=216115`,
LOADED-OK, *"last completely updated on October 3, 2025"*):
> *"Those eligible to participate are people who because of a **medical (e.g. Alzheimer's diseases,
> Autism Spectrum Disorder, brain injury, etc.), mental health or physical condition** may pose a
> danger to themselves and/or others"*

**Three populations the pool's quote excludes are named here: brain injury, mental-health
conditions, and physical conditions.** ABI is unambiguously in scope for this project. A row built
only on the peelpolice.ca wording would tell an ABI family or a serious-mental-illness family they
are not eligible for the registry — a wrong answer, produced by quoting the narrower of two
first-party sources.

**What should change:** the §2.1 row text carries **both** framings, with the healthline's as the
eligibility line and the police page's as the illustrative list. Neither source is wrong; the
registry simply publishes two descriptions of itself.

**Bonus, same record:** the registry's own submission-requirements list is published in full and is a
**substantial preparation burden** a caregiver should be warned about — two .jpg photos, diagnosis,
life-sustaining medications, GPS device info, *"Tendencies/known routines or locations where the
vulnerable person may go"*, *"Specific behaviours that the officer(s) may encounter, including
triggers or subjects to avoid discussing"*, *"Redirection strategies and communication techniques to
aid the officer(s)"*. Plus the privacy assurance *"Information provided will only be used by police
personnel for the purposes of this program"*. None of that is in the pool.

**Also new:** the Mississauga Halton record for the same registry
(`mississaugahaltonhealthline.ca/displayService.aspx?id=188025`, LOADED-OK, updated **November 17,
2025**) names the internal owner unit — **Community Safety & Well-Being Services** — which
peelpolice.ca does not.

---

## C2 — "Caledon OPP publishes no registry" upgrades from SEARCH-NEGATIVE to VERIFIED ABSENCE
**The claim being corrected:** `08_critic.md` §5 records *"no OPP registry found — recorded as a
search-negative, not a verified absence"*, and lists it as BROWSER-NEEDED item 5.

**Method that closes it** (satisfies §3.6b: ≥2 vocabularies, ≥1 off-host index):
- Vocabulary 1 — **"Police Services"** (`listServices.aspx?id=10466`): **13 records** on
  centralwesthealthline (LOADED-OK), **21** on mississaugahaltonhealthline (LOADED-OK).
- Vocabulary 2 — **"Wandering"** (`listServices.aspx?id=11460`): **6** and **5** records
  respectively (LOADED-OK).
- Vocabulary 3 — **"Medical Information Alerts"** (`listServices.aspx?id=10361`): **1** and **2**
  (LOADED-OK).
- Off-host indexes: **both healthlines** — neither is an OPP nor a Town of Caledon property.
- **Controls proving the method would have found it:** those same nodes DO carry, as named registry
  records, **Peel Regional Police – Vulnerable Persons Registry**, **Peel Regional Police – Project
  Lantern**, **Halton Regional Police Service – Vulnerable Person Registry** and **Caledon Fire and
  Emergency Services – Vulnerable Persons Registry**.
- **Ontario Provincial Police – Caledon Detachment IS present** as a record
  (`centralwesthealthline.ca/displayService.aspx?id=60245`, LOADED-OK: administration 905-584-2241,
  non-emergency 1-888-310-1122, TTY 1-888-310-1133) **with no registry program attached.**

**Verdict: VERIFIED ABSENCE. Caledon is the only Peel municipality whose residents get no police
registry** — their registry is the Town fire service's, and their tracking option is Project
Lifesaver (paid). One call to 905-584-2241 would make it first-party, but the fetch-only rule is
already satisfied.

---

## C3 — `centralwesthealthline.ca` publishes a DEAD URL for CMHA Peel Dufferin's justice program
- The record `centralwesthealthline.ca/displayService.aspx?id=152666` — **updated April 16, 2026** —
  publishes the program website as `cmhapeeldufferin.ca/programs-services/mental-healt…`.
- **`https://cmhapeeldufferin.ca/programs-services/mental-health-and-justice-services/` returns
  404**, confirmed twice (direct `curl`, and via `r.jina.ai`).
- **The live URL is `https://cmhapeeldufferin.ca/programs/mental-health-and-justice/`** — LOADED-OK,
  and it is the URL the agency's own `/programs-services/` index links.
- **Instruction for the row-builder:** on this axis, do not copy a directory's URL through without a
  load test. A record updated four months ago still points at a 404 — §3.6's findability property
  with a fresh instance, and a one-line repoint rather than a hunt.

---

## C4 — CMHA Peel Dufferin MHJS: two first-party sources disagree on the AGE FLOOR
- **Agency's own page:** *"**Anyone 18 years of age or over** who is experiencing mental health
  concerns, charged with a criminal offense and reside in the Peel or Dufferin Region."*
- **Healthline record (id 152666, updated April 16 2026):** *"**Ages 16 years and up** * individual
  experiencing mental health concerns who are in conflict with the law"*.
- **Do not state one without the other.** A 16- or 17-year-old's route is exactly the kind of edge a
  caregiver asks about, and the two sources give opposite answers. → **PHONE**, court office
  **416-735-2965**. (Note EveryMind's Court Clinic covers 12–18 by court order, so the gap may be
  covered either way — but by a different body, which is itself the answer.)

---

## Method findings the runbook should absorb (not corrections to Peel, corrections to the METHOD)

1. **The healthline instances have NO GET query-string search.** The search box is
   `javascript:SearchSubmit()` → an ASP.NET `__doPostBack`. The runbook records only the CIOC
   `bresults.asp` form; a finder applying that to a healthline gets nothing and could record a false
   absence. **The enumerable surfaces are `listCategories.aspx?id=N` (27 top-level topics, identical
   ids across instances), `listServices.aspx?id=N` (+ optional `&region=`), and
   `alphaListing.aspx?filter=A–Z`.** Record fields live in
   `<div id="ctl00_ContentPlaceHolder1_pnl<Field>">` and the per-record currency stamp is
   `lblLastUpdated`.
2. **The A–Z listing is NOT area-scoped.** `alphaListing.aspx?filter=D` on centralwesthealthline
   returns province-wide records (Toronto, Vaughan, Huntsville interleaved). Use the taxonomy nodes
   as the spine, not the A–Z.
3. **Two coverage-grid cells have no name in our vocabulary and exist in theirs:** `Service Animals`
   (node 10977) and `Vehicle Modification` (node 10942). Both return Peel-serving records; neither
   concept appears anywhere in the 246-candidate pool. **A third instance: there is no node anywhere
   in either tree for sexuality education / healthy relationships for people with disabilities.**
   §3.6b's vocabulary defect is not only "the area speaks its own dialect" — sometimes **the grid is
   missing a cell that every index has**, and sometimes **every index is missing a cell the grid
   should have**. Both are findable only by reading a foreign taxonomy end to end.
4. **A two-Ontario-Health-region area needs TWO healthline passes, and the region vocabularies are
   published on each home page's tab nav.** Central West: `BoltonCaledon`, `Bramalea`, `Brampton`,
   `NorthEtobicokeMaltonWestWoodbridge`, `Dufferin`, `CentralWest`. Mississauga Halton:
   `NorthWestMississauga`, `SouthWestMississauga`, `East`, `SouthEtobicoke`, `HaltonHills`, `Milton`,
   `Oakville`, `MississaugaHalton`. **Neither instance alone covers Peel.**
5. **`emergency_services_registry` should be a standing coverage-grid cell** (the critic's §3.2
   recommendation, now with the evidence to justify it): Peel alone has **five** registries across
   **four** responder organisations, plus two tracking programs, and the answer differs by
   municipality AND by responder. The `Wandering` node (id 11460) is the cheap probe for it in any
   area a healthline covers.
