# Waterloo — adversarial critic pass 1 — FINDINGS

Critic: fresh agent, 2026-08-21. Pool hash `ec08e011cc86` verified at start and end.
Blocks below are in finder format so they can be ingested. The loop audit and axis table are in
`16_critic_hunt.md`; the structural findings are duplicated there in one-line form.

---

### ⭐⭐ STRUCTURAL — The Ontario Health atHome split is REAL, MEASURED, and NOT municipality-clean — and the pool reflects it NOWHERE
- **What it is:** The Region of Waterloo is served by TWO Ontario Health atHome regions. I ran
  the router the province itself uses — the postal endpoint behind ontariohealthathome.ca —
  against 26 postal codes across all seven municipalities.
- **The instrument (zero search cost, reusable for every future area):**
  `https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=<PC>` — the endpoint
  behind the "Find Your Local Office" box on `https://ontariohealthathome.ca/` (found in the
  page source; the page itself LOADED-OK, 200, 20,480 B). Returns
  `{"name":"<region>","site":"<region url>"}`. FSA-only queries return empty; full postal codes
  answer.
- **The measurement (18 informative probes, 2026-08-21):**
  - **South West**: Linwood N0B 2A0 (WELLESLEY twp) · New Dundee N0B 2E0 (WILMOT twp) ·
    N3A 4G4 (WILMOT twp, New Hamburg/Baden FSA).
  - **Waterloo Wellington**: Kitchener N2G 4G7 · Waterloo N2L 3G1 · Cambridge N1R 3C5 and
    N3C 1Z5 (Hespeler) · Elmira N3B 2Z6, St. Jacobs N0B 2N0, Breslau N0B 1M0 (all WOOLWICH) ·
    Wellesley village N0B 2T0, St. Clements N0B 2M0, Hawkesville N0B 1X0 (WELLESLEY) ·
    New Hamburg N3A 1G1 and four more N3A LDUs (N3A 2E1, N3A 3C4, N3A 4J2, N3A 2M2), St. Agatha
    N0B 2L0, Petersburg N0B 2H0 (all WILMOT) · Ayr N0B 1E0, Branchton N0B 1L0 (NORTH DUMFRIES).
- **What this establishes:**
  1. The split touches **exactly the two townships the crosswalk flags** (Wellesley and Wilmot
     carry `Waterloo Wellington|South West` in `data/geography_crosswalk.csv`; the other five
     carry `Waterloo Wellington` alone). The crosswalk's per-municipality flags are CORRECT.
  2. **The boundary is NOT clean at any administrative grain** — precedent: Simcoe's
     NSM/Central split. It cuts inside Wilmot township and inside the N3A FSA itself
     (N3A 1G1 → Waterloo Wellington; N3A 4G4 → South West). A row can therefore never say
     "Wilmot → South West" or "Wilmot → Waterloo Wellington"; the only correct family-facing
     instruction is **check your own postal code at ontariohealthathome.ca** (or the row states
     both and routes by postal code).
  3. Corroboration already in the corpus, independent of the router: the Township of Wellesley
     names **Stratford General Hospital** (Perth County — South West side) as one of the four
     hospitals its residents use (`01_municipal.md` line 253), and `02_211index.md` line 261
     independently recorded the New Dundee routing.
- **Which municipalities:** Wellesley (Linwood side-vs-village split measured) and Wilmot
  (New Dundee + one N3A LDU on the South West side; village cores on the WW side). All other
  five municipalities: every probe returned Waterloo Wellington.
- **⚠ Caveat stated, not absorbed:** postal probes are a sample, not an enumeration; rural
  `N0B x0` codes are postal-office areas that can straddle township lines, and I did not
  confirm N3A 4G4's street-level existence. The router's answer is still authoritative for
  what a family typing its postal code is told.
- **THE POOL DOES NOT REFLECT THIS AT ALL — measured:** zero of 193 rows mention Linwood, the
  South West atHome region, or the split (python scan over every field of every row). The rows
  it silently endangers are every home-care-adjacent row: W042 (Senior Day Program), W055
  (Sunnyside), W114 (WeeCare), W186/W187 (Meals on Wheels — both atHome-network providers),
  and any future PSW/nursing/home-care answer for a Wellesley or Wilmot address. **Every such
  row must carry the split note or point at the crosswalk's flag.**
- **Confidence:** high (first-party router, 18 probes, two independent corpus corroborations).
- **Modality + provenance:** critic pass; router endpoint read out of ontariohealthathome.ca
  page source; probes by curl.
- **Already carried?** The crosswalk flag exists (correct, both townships); nothing else in
  `data/` or the pool carries the split. `grep -i 'south west' waterloo_pool_v2.csv` in
  home-care context → 0.

---

### STRUCTURAL — Address-derived catchment: three pool rows carry an office address where the catchment should be
- **What it is:** the Community Support Connections class of error (office in Breslau, a
  township it does not serve — which the pool itself documents correctly in W186). A field
  audit of all 193 rows found three rows whose `catchment` field is an address plus a city
  name with no serves-statement from the source:
  - **W069 Options Therapy** — catchment reads "Waterloo. **Contact: 133 Weber St. N. …**"
  - **W112 Monarch House** — catchment reads "**Waterloo** — 630 Weber St N, Suite 204 …"
  - **W126 Vision Loss Rehabilitation Canada** — catchment reads "**Kitchener** — 31 Kingsbury Dr …"
- **Why it matters:** all three are clinic/site rows where "who can come" is the fact a family
  needs; a city name inferred from the office address is exactly what the CSC precedent proved
  unreliable in both directions. VLRC especially: the carried sibling rows
  (`loc_vlro_halton_peel`) carry region-grain catchments, and VLRC service areas follow their
  own regional map, not the office city.
- **What settles it:** at verify time, quote the provider's own service-area sentence for each;
  do not ship the address-derived city as catchment.
- **Confidence:** high that the fields are address-derived as written; open what the true
  catchments are.

---

### LEAD (not evidenced to the bar) — White Owl Native Ancestry Association, Kitchener
- **What it is:** an urban Indigenous community agency in Kitchener-Waterloo, founded 1975 —
  "one of the oldest Indigenous community organizations in Kitchener-Waterloo" — named by
  Starling Community Services as one of the **eight core child-and-youth partner agencies**
  (`06_snowball_subA_funders.md` line 518) and sitting on that finder's leads shelf ever since.
  Never became a pool row.
- **What I established first-party (2026-08-21):** `https://wonaa.ca/` LOADED-OK (200; body
  read, not just status): live nav (About Us · Programming & Services · Land-Based Teachings ·
  **Referral Form** · Employment), and the catchment sentence — *"families and communities in
  the Waterloo Region of Southern Ontario."* `/about-us` LOADED-OK with the 1975 founding and
  child/youth mission. `www.whiteowlnativeancestry.ca` and `white-owl.ca` do not resolve (000).
- **Why it is a lead, not a find:** the site is JS-heavy and I could not reach the
  Programming & Services body text non-browser; **no disability-hook prose reached**, so test 4
  is unmet. The category-axes file names "Indigenous … child-and-family agencies" as the axis's
  target class, so the verifier question is narrow: read Programming & Services in a browser
  for a disability/special-needs/Jordan's Principle stream, then row or rule out.
- **Already carried?** `grep -i 'white owl' data/*.csv` → 0. Not in the pool (0/193).

### LEAD — Which Autism Ontario mega-region serves Waterloo is STILL unresolved (carried-row consequence)
- Pass 2 (`15_pass2_thin_axes.md` line 458) could not establish it; I re-probed:
  `autismontario.com/region/west` returns 200 (14,040 B) with **zero** occurrences of
  Waterloo/Kitchener/Cambridge/Guelph/Wellington in the body (JS shell), and the site search
  surfaces only `/region/east` links. Not settled by fetch; needs the site's postal/proximity
  control in a browser. Consequence is to the carried `loc_autism_ontario` row's Waterloo
  routing, not to a new row.

---

### LOOP FINDING (summary here; full audit in 16_critic_hunt.md) — the register is not a faithful record of the sweep
The pool is frozen and the hash held; this is not "the pool moved" — it is that **v2 ingestion
dropped whole finder files while double-ingesting others**:
- `02_211index.md`: 25 candidate blocks → **1 pool row** (dropped: Elmira District Community
  Living, Community Living Cambridge + Franklin Centre, Parents for Community Living,
  Extend-A-Family WR org + SSAH + SIL + Teen Hangout, KW Habilitation parent+5, KW AccessAbility,
  Traverse Independence (the area's ABI system), Independent Living Waterloo Region (attendant
  services — a standing axis), Waterloo Region Community Legal Services (the ODSP-appeals
  answer), Sunbeam Lodge respite, Wilmot Adult Day Program, Wilmot and Wellesley Resource
  Centre, Bridges to Belonging, Light House ADP, Pride Stables).
- `04_provlocal.md`: 26 blocks → **0 rows**, including its own "NEW-ROW CANDIDATES" list
  (SDRC, Sunbeam Community, March of Dimes Kitchener, EAFWR, KW Hab, CL Cambridge, EDCL, PCL)
  **and EDITS 1–6 to carried rows** (CWSDS + Waterloo; DSOCWR + the seven municipalities;
  EmployNext; Karis) — if verification works off the pool, the DSO front door for the whole
  region never gets its Waterloo extension.
- `03_cmsm_subA_tax.md`: 30 blocks → **0 rows** (the per-municipality property-tax-relief
  policies with the ODSP-no-age-floor finding; MPAC exemption).
- `04_provlocal_subB_children.md`: 30 blocks → **1 row** (dropped: the ErinoakKids
  Waterloo-lead catchment edit; **KidsAbility's dated ABA-therapy PAUSE**; the ASD diagnostic
  hub; SBRS).
Plus: ~9 duplicate rows (W006=W136=W181 · W082=W153 · W094=W156 · W041=W143 · W031=W140 ·
W173=W190 · W180=W191 · W010=W144), ~9 non-entity note headings ingested as candidate rows
(W003, W054, W062, W072, W076, W102, W103, W133, W152), three finder-marked does-not-ship
items sitting as VERIFY-FIRST (W180, W191, W192), and a 36–41% empty-field rate on
catchment/hook/currency across the register. **The `+171 → +21` register arithmetic for
Waterloo is therefore wrong in both directions and should not be used as a convergence
measurement.**
