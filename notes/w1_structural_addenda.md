# W1 structural addenda — read before verifying any row in these areas

The critics' structural findings, restated as **rules a verifier applies**. These change how
every affected row must be written, which is why they land before verification rather than after.

---

## WATERLOO — home care is not determinable from the municipality

**Measured on the province's own postal router** (`hccss-prod-func.azurewebsites.net/api/FindMyRegion`,
reached from ontariohealthathome.ca; 18 informative probes, zero search cost):

- **Linwood** (Wellesley), **New Dundee** (Wilmot) and **N3A 4G4** (Wilmot) → **South West**
- Wellesley village, St. Clements, Hawkesville, St. Agatha, Petersburg, **New Hamburg N3A 1G1**
  and everything else → **Waterloo Wellington**

**The boundary cuts INSIDE the N3A postal FSA.** N3A 1G1 and N3A 4G4 are different home-care
regions. `data/geography_crosswalk.csv` already encodes this correctly — Wellesley and Wilmot
carry `Waterloo Wellington|South West`, every other municipality carries one region.

**Rules:**
1. **No row may assert a home-care region for Wellesley or Wilmot.** Not per township, not per
   village. There is no administrative grain at which the answer is stable, so any row that
   states one is wrong for some family in it.
2. For those two municipalities the correct answer is **the route, not the fact**: send the
   family to the postal router with their own postal code.
3. **0 of 198 Waterloo rows currently reflect the split.** Every home-care row for this area
   needs a catchment verdict against this, not a copy of the region name.

---

## LONDON — the City/Middlesex split is the NORM, not the edge case

**56% of catchment-stated rows are not area-uniform.** For **all four split social services** —
Ontario Works, child-care subsidy, discretionary benefits, housing — **the pool carries only ONE
side of a two-body answer**.

> **UPDATE 2026-08-22 — measured higher, and one gap now closed.** Two verifiers measured the
> split independently at **61%** and **59%** of their batches, so 56% understated it.
> And the County of Middlesex child-care fee subsidy, recorded here as missing from the pool,
> **has been found** with verbatim eligibility, a live application form and a working calculator.
> It differs from London's in a way that matters: **the County does not name OW or ODSP as a
> qualifying category, where London does.** One shared OneList waitlist, two separate subsidies.
> Do not re-hunt it.

London holds the service-system **designation**; the County of Middlesex **delivers** OW and
child-care subsidy itself. Those are different facts and the second is the one a family acts on.

**Rules:**
1. **Every London row needs its catchment answered twice**: true for a City of London family?
   true for a Middlesex township family? An answer true in the city and false in the county is
   the failure mode, and it is the common case here, not the exception.
2. **Catchment is per-ARM, not per-organisation** — measured four times inside single bodies.
   St. Joseph's Hospice's *residence* takes Middlesex while its home-visiting arm publishes
   *"if you're 18 or older and live in London."* Verify the arm the row describes.
3. **Never tell a Middlesex family they are "part of London."** The designation is a fact about
   who holds it, not about which counter they walk into.
4. ⚠ **`data/geography_crosswalk.csv` carries NO row for Munsee-Delaware Nation or Oneida Nation
   of the Thames** — verified 2026-08-22: the only First-Nation-shaped row in all 414 is "Thames
   Centre", which is a township, not a First Nation. **Both run their own Ontario Works offices**,
   and Oneida runs a parallel home-care system. This is the axis checklist's own named trap:
   *"a First Nation may administer its own social assistance, so 'social assistance here is
   delivered by the region' is simply wrong for its residents."* London cannot ship an honest
   OW answer for those residents until the spine carries them.
5. The **Newbury → Erie St. Clair** home-care split appears **nowhere** in the pool; London's
   crosswalk carries both `South West` and `Erie St. Clair`. Same rule as Waterloo applies.

---

## NIAGARA — five systems are shared with Hamilton, not three

DSO (**DSOHNR**), Passport, home care (**HNHB**), **ACSD** (Hamilton MCCSS office) and
**Employment Ontario** (Fedcap, "Hamilton-Niagara"). The last two exist only in blocks that were
dropped from the register.

**Rule: do not author a Niagara-local door for any of the five.** `grep -i '<name>'
data/local_resources.csv data/programs.csv` first — the body is very likely already carried under
Hamilton and needs its catchment EXTENDED, not a duplicate row. Duplicate authoring is a measured
defect (~18% of one provider sample).

Also settled and to be verified against: **O. Reg. 272/25 designates Port Colborne and Welland
only** for French-language services in Niagara. The FLSA's own Schedule was repealed 2026-01-01,
so any row citing the Schedule is stale, and a "designated" claim anywhere else in Niagara is
wrong. And **`nrh.ca` now redirects to niagararegion.ca** — Niagara Regional Housing has been
absorbed; any row pointing at nrh.ca needs repointing.

---

## DURHAM — region-wide claims are thin in the north

**21% of rows claim region-wide catchment with zero northern-township evidence.** Ground truth
runs the other way: CCD's Meals on Wheels reaches **Brock with hot meals on Wednesdays only** — a
fact published in a PDF and on no web page.

> ⚠ **CORRECTION, 2026-08-22.** This section previously said *"Precious Minds is the entire
> north-Durham adult-day footprint, unfunded and fee-based."* **That is wrong**, and it was my
> error: it came from the area critic and I put it into a brief that verifiers act on without
> checking it first-party. The Region itself publishes, verbatim: *"The Lakeview Manor Adult Day
> Programs, located in **Beaverton and Port Perry**, offer integrated programs for adults living
> with a wide range of physical and cognitive abilities"* at *"Daily Fee: **$23** (Fee includes a
> hot lunch and snacks during the day.)"* — two northern, Region-run, funded, and cheap.
> Caught by a Durham verifier reading the addendum against the source. **The rule below still
> stands; only this example was false.**

**Rules:**
1. A Durham row asserting region-wide service needs evidence **from the northern three** (Brock,
   Scugog, Uxbridge), not from Oshawa. "True in Oshawa, false in Brock" is the failure mode.
2. **North-west Durham runs on YORK-region health infrastructure** (Oak Valley / Markham
   Stouffville: child and adolescent mental health for North Durham, Infant Hearing lead agency).
   A Lakeridge-scoped sweep is structurally thin for Uxbridge, so absences there are weak.
3. MSIFN services flow **by member-community, not by municipality**, and the live domain is
   `scugogfirstnation.com`, not the indexes' `msifn.ca`.

---

## OTTAWA — designation is a per-row field, and the subset must be spine-first

1. **FLSA designation must become a per-row field**, not a six-row set. The completeness
   enumeration has now failed **twice**, in both directions — O. Reg. 398/93 designates rows the
   pool does not mark, and designation-lag cuts the other way. Two e-Laws REST calls settle it
   per row.
2. **Ottawa will ship a SUBSET** — it fits ~212 rows and has ~430 shippable candidates
   (`w1_slice_budget_projection.md`). The selection rule: **corrections, interactions, verified
   absences and routing/alias rows ship unconditionally; the token cut falls only on leaf
   providers.** A correction dropped to save tokens leaves a row shipping wrong, which is worse
   than the row being absent.
3. The francophone axis here is a genuine **parallel service system**, not a minority-service
   footnote — confirmed, with no confidence skew against it.
