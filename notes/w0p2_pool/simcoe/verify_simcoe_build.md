# Simcoe build verification — the six-test pass (W0 Part 2)

**Verified live 2026-08-20.** Every URL status recorded below is today's status, not the sweep's.
Where a fact moved, the move is stated, not smoothed over. **No `data/` edits, no prompt edits, no
script edits were made by this session** — this file is the build spec a later gated session applies.

**Inputs.** `notes/w0p2_pool/simcoe/simcoe_pool.csv` (348 candidates, S001–S348) ·
`notes/dossiers/simcoe.md` (incl. §9h the coordinator's ruling and the enumerated residue, and §4b
the two structural findings) · `notes/w0p2_pool/simcoe/00_corrections.md` ·
the ADJ rulings in `00_orchestrator_adjudications.md` — **ADJ-13** (hospice scope: illness alone is
not a disability hook), **ADJ-15** (Chigamik ships, *with a condition that is actioned in §3 below*),
**ADJ-16** (Matthews House resolves IN; tally corrected at close-out to **1 SHIP · 3 OUT · 1 PHONE**
— Hospice Huronia was never OUT).

**Scope of this pass.**
1. Six-test verification of every proposed SHIP, in four clusters (§1).
2. **The 17-row catchment fix** — a per-row edit spec, both sides quoted, tiered by how settled it is (§2).
3. The Empower Simcoe `supportyourway.ca` stale-route correction (§3).
4. Simcoe's five grid disposition lines (§4).
5. The phone ledger — **PHONE stays PHONE** (§5).

**The bar.** Six tests, each one quoted from the source: **entity · URLs loaded today · catchment at
the right grain · in-population match with quoted eligibility prose · contact · current operation.**
A title is not eligibility. A directory listing is not currency. **Low confidence is not a ship.**

**The rules this wave measured and enforces here.** Quote both sides · timestamp every negative disk
claim · registries ≠ currency · a 200 counts only when verified by body (proxies serve fake-200
Cloudflare interstitials) · **name the grain of every absence** — the `nsmhealthline.ca` Central-side
exclusion is live, so any "county-wide" claim must name its source's grain · strikes never hedge rows
(omit the fact, do not write "may" into a row) · future-dated facts must be phrased true in **both**
windows · low ≠ ship.

---

# §0. Verdict summary

*(Filled as each cluster lands. Cluster files are assembled verbatim into §1.)*

| cluster | scope | n | status |
|---|---|---:|---|
| A | County / CMSM + council layer, SMDHU, meals axis, Indigenous block | 38 | ⏳ running |
| B | Municipal layer — 18 municipalities incl. Barrie and Orillia | 40 | ⏳ running |
| C | Providers and agencies | 50 | ⏳ running |
| D | Francophone + SEAC + institutions-as-providers + the library axis | 37 | ⏳ running |

---

# §1. Six-test verification, by cluster

⏳ *Cluster sections land here as each verifier reports.*

---

# §2. ⚑ THE 17-ROW CATCHMENT FIX — per-row edit spec

**The defect, restated in one line.** Seventeen served rows write their catchment from *the area being
onboarded* rather than from *the body's own published reach*, and so omit **Barrie and Orillia** — the
service area's two largest cities, and the two that reach the Simcoe slice today
(`areas_in_text("I live in Barrie")` → `['simcoe']`, measured). This is the Karis lesson in reverse
(runbook item 6): there, a body serving eleven areas was scoped to one; here, bodies serving eighteen
municipalities are scoped to sixteen.

**Why it is 17 individual edits and not one sweep: five more rows are genuinely sub-county and a
blanket pass would corrupt all five.** They are listed first, before anything else, so the build
cannot sweep them.

## 2.0 ⛔ THE FIVE DO-NOT-TOUCH ROWS — these are CORRECT as they stand

| row id | `serves_municipalities` as carried — **do not change** | why it is right |
|---|---|---|
| `loc_class_south_simcoe` | `New Tecumseth\|Bradford West Gwillimbury\|Adjala-Tosorontio\|Essa\|Innisfil` | Community Living Association for **South Simcoe** — a south-Simcoe association, not a county body |
| `loc_clh_dss` | `Midland\|Penetanguishene\|Tiny\|Tay\|Springwater\|Severn\|Oro-Medonte` | CLH Developmental Support Services is the **north Simcoe** association |
| `loc_e3_community` | `Collingwood\|Wasaga Beach\|Clearview` | E3 is the **South Georgian Bay** association |
| `loc_community_reach` | `Midland\|Penetanguishene\|Tiny\|Tay` | North Simcoe accessible transit — a four-municipality operator |
| `prog_sgb_transitplus` | `Wasaga Beach\|Collingwood\|Clearview` | South Georgian Bay TransitPLUS is a three-municipality specialized service |

**Rule for the build session: any edit that adds `Barrie` or `Orillia` to one of these five is a
regression, not a fix.**

## 2.1 TIER 1 — SETTLED. Ship the edit.

### `loc_oh_athome_nsm` — Ontario Health atHome, North Simcoe Muskoka

**What we carry (verbatim):**
> `serves_municipalities` = `Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn` — **13 members, Barrie and Orillia absent.**

The row's own `address` field is **15 Sperling Drive, Suite 100, Barrie**. The row is headquartered in
a city it does not claim to serve.

**What the body itself says.** Ontario Health atHome's own postal-code region lookup — the API behind
`https://ontariohealthathome.ca/find-my-local-office/`, read off the page body in a real browser
because the page is JS-only, then queried directly — returns **North Simcoe Muskoka** for the Barrie
(L4M, L4N) and Orillia (L3V) forward sortation areas. **21 postal codes were tested.**

**Corroborated from a second, independent direction:** a Canadian Red Cross record states its
catchment as *"north of Hwy 89"* — which describes exactly the same set, and is also how a family in
Alliston will recognise which side of the line they are on.

**One noisy data point deliberately NOT written as a correction:** `L9R 1V1` (Alliston) returned
*Central West* while four other L9R codes returned *Central*. One disagreeing LDU against four is a
boundary artefact. **New Tecumseth stays Central.**

**THE EDIT:**
```
loc_oh_athome_nsm.serves_municipalities
  FROM: Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn
  TO:   Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn
  (13 → 15)
```
**Do not add** Bradford West Gwillimbury, New Tecumseth or Adjala-Tosorontio — they are **Central**,
not North Simcoe Muskoka, and that is the Hwy-89 line the row exists to encode.
`last_verified_date` → 2026-08-20.

## 2.2 TIER 2 — the four County-delivered rows

⏳ *Verifier A's catchment probe fills this tier.*

**The tiering rule, stated before the evidence lands so it cannot be bent afterwards:** the County of
Simcoe is the **Service Manager / CMSM** for the whole service area including the two separated
cities — `loc_county_simcoe_social` already carries this in its own `service_system_region` field,
which reads *"County of Simcoe (incl. Barrie & Orillia for social services)"* while its
`serves_municipalities` omits both. **That internal contradiction is on our side of the ledger, not
the County's.** If simcoe.ca publishes no catchment statement at all — the expected outcome — the
edit is specified **on the CMSM-jurisdiction basis**, and the confirming phone call is marked.

## 2.3 TIER 3 — OPEN unless a source settled it today

**The two LINX rows.** `prog_simcoe_linx_plus` and `prog_simcoe_linx_support_person` both carry the
16-member list. **This is not assumed to be an error.** Barrie and Orillia each run their own
specialized transit (Barrie Specialized Transit; OWLS — Orillia Wheelchair Limousine Service), so
LINX PLUS+ may deliberately not serve door-to-door inside them even though LINX conventional routes
plainly stop in both. Finder 05 reached the same caution independently. ⏳ *Verifier B's probe.*

**The regional bodies.** Ten rows — `loc_karis` · `loc_dso_central_east` · `loc_ctn_simcoe_york` ·
`loc_ysan` · `loc_catulpa_passport` · `loc_empower_simcoe` · `loc_simcoe_legal_clinic` ·
`loc_cnsc_central_east` · `loc_kinark_central_east` · `loc_rvh_childrens`. ⏳ *Verifier C's probe:
each body's own published words, or OPEN.*

---

# §3. The Empower Simcoe `supportyourway.ca` stale-route correction

⏳ *Verifier C.*

---

# §4. Simcoe's grid disposition lines — drafted, for `notes/coverage_grid_dispositions.csv`

⏳ *Drafted below once the four cells with live dependencies are verified.*

---

# §5. PHONE ledger — PHONE stays PHONE

**Ranked as the close-out ranked them (dossier §9h / §9i), by what it costs a family. None of these is
a row-hedge: where a fact is unresolved the row omits it.**

1. **[TOP] Barrie Public Library — Visiting Library Service: does delivery reach ORO-MEDONTE
   addresses?** `vls@barrielibrary.ca` / Barrie PL main line. **The site self-contradicts.** Bundle
   two standing questions into the same call round: the Wasaga Beach / Tiny "Books on Wheels"
   delivery area, and Midland's BoW delivery area (its page is silent).
   *Cost if wrong: a homebound family in a no-library township is promised a delivery that never
   comes — and it sits directly on the Tiny Township reimbursed-membership choice (dossier §4c),
   where we are otherwise telling a family which library to pick.*
   **Blocks the home-delivery claim on S342 (Oro-Medonte), which stays STRIPPED pending this call.**
2. **Hospice Huronia — admission criteria. 705-549-1034.** The question ADJ-16's "4 OUT" tally
   silently absorbed: its criteria were never read (the only source was an unread referral PDF).
   **Corrected: it is a PHONE item, not an OUT.** Ask whether admission names disability, medical
   fragility or a disability-shaped population (ADJ-13's test), or prognosis alone.
   *Cost if wrong: an under-65 palliative family in Penetanguishene gets an answer built on a
   document nobody read.*
3. **SCDSB — ASD After-School Social Skills: the coordinator email + the live registration URL.**
   Crystal Gronc, ASD After School Social Skills Program Coordinator. The email is printed on the
   page but Cloudflare-masks to every fetcher; the board's own registration landing URL 404s.
   *Cost if wrong: we name a free board-run programme and cannot tell a family how to apply.*
   **Unblocks S345's route.**
4. **Borden Family Resource Centre — Special Needs & Inclusion Support depth. 705-424-1200 x3994.**
   What do "information, support and referrals" actually reach, and **do they hold waitlist-portability
   knowledge for posted families?** A posted military family's provincial waitlist positions do not
   travel — that is the whole reason this body matters to us.

**RETIRED (mis-premised, do not call):** the two library-contact items superseded by contacts found on
the pages themselves — Innisfil Home Library **705-431-7410**, Wasaga Beach **705-429-5481 x2260**.

⏳ *Cluster additions append here.*

---

*Written by the build-verification orchestrator, 2026-08-20. No data files edited.*
