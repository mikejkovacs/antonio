# Peel — TIER 2 BUILD REPORT (session R1)

**Built 2026-08-20.** Two scripts, neither run against `data/`:

- `scripts/add_w0p2_peel_tier2_rows.py` — 16 programme rows, 5 provider rows
- `scripts/apply_w0p2_peel_tier2_edits.py` — 5 edits (4 programme rows, 1 provider row)

Everything was measured in a scratch copy of the repo, not in `data/`. `scripts/validate_data.py`
**PASSES** against the applied result.

**Measured slice cost.**

| slice | before | after | delta |
|---|---|---|---|
| peel | 71,477 | **89,908** | +18,431 |
| halton | 54,923 | **55,495** | +572 (the shared Ontario Health atHome body) |
| hamilton · toronto · york · simcoe | — | unchanged | 0 |

Peel lands **under the 90,000 warn** with 92 tokens of headroom, at 75% of the 120,000 fail.
Served prefix core+slice = 326,977, well under the 360,000 warn. Measured cost per row is
**~878 real tokens**, which is above the ~650–800 estimate — Peel's rows carry more verbatim
eligibility than the average. The prose was trimmed in four passes to land inside the warn; every
trim came out of *served* fields (summaries, gate notes), never out of a verbatim quote's
load-bearing clause and never out of `notes`, which the slice renderer does not serve.

---

## 1. What shipped

### Programme rows (16)

| id | item name on the shelf | why it earns a served row |
|---|---|---|
| `prog_mississauga_nstal` | Next Step to Active Living (§1, P043) | The highest-value item on the shelf. Peel carried **no adult day programme at all**; with SNAPSO and A.D.A.P.T. it now has an answer in all three municipalities. |
| `prog_mississauga_sauga_stroke_breakers` | Sauga Stroke Breakers (§1, P048) | Diagnosis-gated, squarely in the 0–65 population, live intake process published. |
| `prog_mississauga_therapeutic_recreation` | Mississauga Therapeutic Recreation (§1, P047) | The chronic-condition rung between ODSP framing and a generic gym; parent of the two rows above. |
| `prog_brampton_multisensory_room` | Multi-Sensory Room, Paul Palleschi RC (§1, P063) | One of Peel's three municipal sensory facilities; was prose on a *Mississauga* row. |
| `prog_caledon_snoezelen_room` | Snoezelen Room at CCRW (§1, P069) | Priced ($5.75/30 min), no residency restriction published, and the unstaffed-room condition is a safety fact. |
| `prog_miway_sunflower` | Hidden Disabilities Sunflower, MiWay (§1, P004) | The only Peel transit row that reaches the invisible-disability population without mobility framing. |
| `prog_magnuscards_peel` | MagnusCards — Brampton Transit and TransHelp (§1, P005) | Two agencies, thirteen decks, and the MiWay non-participation is a correction. |
| `prog_erinoak_adrs` | ErinoakKids Assistive Devices Resource Service (§1, P240) | Partially answers the standing "no published ADP authorizer registry" absence. |
| `prog_erinoak_transitions` | ErinoakKids Transitions Services (§1, P241) | Shipped **because** a family cannot use it — the row's job is to say so and route to DSO Central West instead. |
| `prog_erinoak_preschool_speech_language` | ErinoakKids Preschool Speech and Language (§1, P194) | The password-protected-referral-form trap is a silent drop-off point no directory carries. |
| `prog_erinoak_oap_delivery` | ErinoakKids as an OAP delivery agency (§1, P198) | Where a registered Peel family *receives* OAP, as distinct from the provincial rows in core. |
| `prog_kerrys_online_safety_gaming` | Online Safety and Video Gaming, Kerry's Place (§1, P040) | The online rung of the priced safety ladder; $220, dated, Peel-tagged. |
| `prog_pirs` | Peel Inclusion Resource Services (§4 item 10, P119) | **Re-verified first-party in this pass.** The second hard gate is on the row. |
| `prog_mississauga_library_homebound` | Mississauga Library — Homebound (§2, P050) | |
| `prog_brampton_library_vls` | Brampton Library — VLS (§2, P065) | All three Peel library systems run a home-delivery service, Layer 1 carried none, and **the three write eligibility differently** — which is exactly why these are three rows and not one. |
| `prog_caledon_library_vls` | Caledon Public Library — VLS (§2, P071) | |

### Provider rows (5)

| id | item name | note |
|---|---|---|
| `loc_oh_athome_peel_halton` | A Peel-specific Ontario Health atHome provider row (§4 item 11) | See §4 below. Renders into **peel + halton**. |
| `loc_snapso` | SNAPSO (§2, P086) | The fee IS published ($90/day) against a recorded "not published anywhere". |
| `loc_wheretostart` | WhereToStart.ca (§2, P188) | The single number a Peel parent needs; also the intake for PIPP and PIRS. |
| `loc_everymind` | EveryMind Mental Health Services (§2, P130) | Carries the crisis-vs-intake correction and the Tangerine rename. |
| `loc_icds_peel` | Infant and Child Development Services Peel (§2, P120) | The door for the child PIRS excludes. |

### Edits (5)

| row | what changed |
|---|---|
| `prog_peel_earlyon_resource_consultant` | The PIPP scope ruling made explicit (tier 1's "PIPP has no row yet" read as a to-do; it is a decision), plus the URL that moved under it. |
| `prog_mississauga_adapted_programs` | Pointers to the two sensory facilities that graduated to rows. Prose **not** deleted — an answer that reaches only this row should still be right about all three. |
| `prog_miway_support_person_fare` | Pointer to `prog_miway_sunflower`. |
| `prog_brampton_transit_support_person_fare` | Pointer to `prog_magnuscards_peel`. |
| `loc_erinoakkids` | `administers_programs` extended to all ten ErinoakKids programme rows; two new soft-404 paths recorded; the singular "Assistive Device" spelling; the catchment-sentence warning. |

---

## 2. What did NOT ship, and why

### Structural — do not re-open as a Peel filing

- **Kerry's Place's four Ontario-Wide axis-3 workshops** (P038 Autism, Gender and Sexuality · L09
  Letting In · L11 Queerly Autistic · L12 Keeping Safe in a Digital World). Their own `location`
  taxonomy says Ontario-Wide. A `local_on` row spanning every area fails shard classification; a
  core row rewrites every user's cached prefix. **They are not Peel rows.** If they belong anywhere
  it is **core**, and that is a separate decision with a separate cost: four free virtual
  Foundational Family Service workshops, one of them (Queerly Autistic) the only free
  identity-focused peer group in this axis reachable from Peel, and one of them (Keeping Safe)
  developed with **Halton** Regional Police, not Peel's. Recorded here so nobody re-finds them.
- **`prog_oap_foundational_family_services`.** Province-wide by construction — "You can access
  foundational family services from any of the providers listed below – regardless of where you
  live." A core decision, not a Peel one. Its two corrections are carried on
  `prog_erinoak_oap_delivery` so they are not lost: the provincial eligibility sentence carries
  **no age qualifier at all** ("under 18" returns zero on the page), and "There are no limits to
  the number of times you can register for these services" is a genuine unlock.

### Scope — verified in this pass and rejected on the inclusion rule

- **Peel Infant-Parent Program (PIPP), §4 item 9.** The shelf said "needs its own row." I read
  wheretostart.ca's own PIPP page end to end on 2026-08-20 and **it does not clear the
  disability-relevance bar.** Its whole gate, verbatim: *"You may be eligible for PIPP if you have
  a child under 3 years of age and you're: Feeling sad, worried, or alone. Finding it hard to know
  what your child needs. Dealing with stressful life events."* That is caregiver distress plus an
  age. There is no disability, developmental-delay or special-needs eligibility anywhere on the
  page. The original sweep graded it **OUT-OF-SCOPE** for exactly this reason ("Eligibility is
  gated on caregiver distress, not on the child's disability… Keep as routing knowledge") and the
  verifier logged it as residue X02 without overturning that ruling; the shelf line asserted "needs
  its own row" without engaging it. **It fails the inclusion rule, not the six-test bar** — it is
  real, free, live and worth telling a family about. It is carried as routing knowledge on
  `loc_wheretostart` and on `prog_peel_earlyon_resource_consultant`, with its partners, its three
  EarlyON locations, its provider-referral route and its named clinical supervisor.

### §4 residue still open — NOT downgraded to clear the list

Items **1, 2, 3, 4, 5, 6, 7, 8, 12, 13** were not taken to the six-test bar in this pass and stay
on the shelf exactly as written. Naming them so the next pass does not have to re-derive the list:
axis 4 has zero Peel finds and needs a re-sweep · the vision-rehabilitation layer is unswept · VON's
catchment is contradicted → phone · the 213-record `www.snipeel.ca` tail · Karis's Peel-filtered My
Community Hub catalogue · `local_resources.csv` has still never been row-diffed for Peel (and this
batch added five more rows to absorb) · the Caledon Windrow Removal Assistance Program · Project
Lantern and First Link · the CWSDS Peel office address and age-5 respite gate · no third critic pass.

### §3 do-not-ship holds — all respected

P070 Caledon Disabled Road Sign (currency evidence is a 2018-2022 retrospective) · P136 Rosa's
Centre (site last modified 2022; price and age gate index-only) · P037/P273 VON · P135 Luso ·
P279 Brampton Meals on Wheels · P281 Good Neighbour · P089 LDA Peel · P095 Cruisers · P150 March of
Dimes · P155 H-PCAP · P145 Mississauga ACT · the eight duplicates · P175 Peel Public Health dental
(no disability hook) · P271 Barrier-Free Benefits (national, no Peel delivery agent) · Brampton
accessible-parking issuance (the City does not issue permits) · **the Brampton inclusion-camp fee
range $145–$425/week — its source page is a 404 and Camp-Information.aspx carries no dollar figures
at all; a price with no live citation does not ship** · Karis "Respect, Disrespect & Abuse" (staff
training) · **"GOALS" — an unresolved acronym with no host, contact or record; nothing to verify.**

### Budget deferrals from §2 — verified, still shelved

The shelf's provider list is longer than the raised budget. Not shipped in this pass, in the order
I would take them next: Mary Centre · Family Services of Peel (Adult Protective Services + Supported
Independent Living) · CMHA Peel Dufferin (+ Mental Health and Justice Services, FASD Diagnostic
Clinic) · SHIP Short Stay Crisis Support · Caledon Community Services and its four programme/edit
items · Peel Cheshire Homes ×2 · Mind Forward · Brain Injury Association of Peel & Halton · The
Indigenous Network + Lifelong Care · Easter Seals Ontario · DEEN Support Services · Applewood ·
Options Mississauga · Community Living Mississauga's five child/youth programmes · Central Registry
Food Support · Sai Dham · The Darling Home for Kids · PAHA · Recreational Respite · WCG Services ·
MCCSS Central West · Peel Regional HSJCC · the two ODSP offices (optional — already carried as depth
on `loc_peel_human_services`). Each still has its evidence attached in `tier2_shelf.md` §2.

---

## 3. Phone-only facts on the rows shipped here

Listed, **not** written into `notes/phone_ledger.md`. Each is on its row in
`typical_annual_value_notes` or `notes` with the question to ask.

| row | what is missing | who to ask |
|---|---|---|
| `prog_mississauga_nstal` | The rate. Published only as a rule: *"fees calculated on a per activity basis. Activity fees are calculated each session, which varies in length."* No dollar figure anywhere. | Dawn Pech, **905-615-4820 ext. 2294** — what a typical session costs, the per-activity rate, and whether ActiveAssist reduces it. ⚠ The page prints the number twice and one instance is a typo, "905-6915-4820". |
| `prog_mississauga_sauga_stroke_breakers` | Cost — not published at all. | **905-615-4670 ext. 8282** (terri.dale@mississauga.ca), on the intake call. |
| `prog_brampton_multisensory_room` | **Both** the drop-in fee and the rental rate — neither appears on any City page. | **inclusionprograms@brampton.ca**, or 311 / 905-874-2000. |
| `prog_erinoak_transitions` | Cost — not published. Not decision-blocking (clinician-referred inside an existing relationship). | Jon Greenaway, Transitions Consultant, **905-855-2690 ext. 2420**. |
| `loc_snapso` | **Catchment**, not price. The $90/day fee IS published; it is the Brampton/Caledon service area that is registry-asserted only — SNAPSO's own site publishes no catchment on any page. | **905-458-6217** on the intake/tour call. |

Two things deliberately **not** logged as phone items: `prog_caledon_snoezelen_room` publishes its
price ($5.75 incl. HST per 30-minute block) and `prog_kerrys_online_safety_gaming` publishes its
price ($220) — both re-checked live in this build.

---

## 4. `peel/oh_athome_branch` — the last deliberately-open cell

**Closeable. The row is `loc_oh_athome_peel_halton`.**

`notes/coverage_grid_dispositions.csv` line 88 is `peel,oh_athome_branch,row,` with an **empty
`row_ids`**, which is what `scripts/audit_coverage_symmetry.py` flags as `UNVERIFIED ROW`. Adding
`loc_oh_athome_peel_halton` to that field (and updating the note, which currently ends "a
Peel-specific OH atHome provider row is on the tier-2 shelf") closes the cell. **I did not make that
edit** — this task was scoped to two scripts plus this report. It is a one-line change and it is the
only thing standing between the audit and green on that cell.

### How it was verified — first-party, in this pass

§4 items are open research, so nothing here is carried from the shelf.

1. **Both region pages loaded 200 with real bodies**, 2026-08-20:
   `ontariohealthathome.ca/region/mississauga-halton/` and `…/region/central-west/`.
2. **The boundary comes from the body's own postal-code API**, not from a registry. The lookup
   behind `ontariohealthathome.ca/find-my-local-office/` is JS-only on the page; the endpoint it
   calls is `hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=`, extracted from the
   page source and queried directly. **59 Peel and Halton forward sortation areas were tested.**
3. **Documented catchment, two ways.** Central West's own *Application for School Health Support
   Services* names "the PDSB, DPCDSB, UGDSB, YRDSB, YRCDSB, TDSB, TCDSB, and other school boards" —
   first-party corroboration that its territory is Peel plus Dufferin with edges into York and
   Toronto. Mississauga Halton publishes a *"Newcomer Guide to Health and Social Services for the
   City of Mississauga"*.
4. **Addresses and phones**, both branches, from their own pages — offices, faxes, TTY, and the
   patient-relations desks kept distinct from intake (the HNHB lesson).
5. **Evidence of current operation:** live regional forms with their own effective dates, a live
   first-party routing API, current organisation name. `ontariohealthathome.ca` publishes no
   date-modified — that is stated on the row rather than papered over.
6. **Live parent and child URLs:** the two region pages (parent) and the find-my-local-office intake
   page (child), all 200 with real bodies.

### The catchment as measured

- **Central West** (Brampton office, 199 County Court Blvd): all Brampton FSAs (L6P, L6R, L6S, L6T,
  L6V, L6W, L6X, L6Y, L6Z, L7A), all Caledon FSAs (L7C, L7E, L7K, L0N) — **and L4T, L4V, L5S, L5T**.
- **Mississauga Halton** (offices Mississauga, Etobicoke, Milton): L4W, L4X, L4Y, L4Z, L5A, L5B,
  L5C, L5E, L5G, L5H, L5J, L5K, L5L, L5M, L5N, L5R, L5V, L5W; Oakville L6H/L6J/L6K/L6L/L6M; Milton
  L9T/L9E; Halton Hills L7G/L7J.

⭐ **The finding that is not in the crosswalk: Malton and the airport belt are Central West.** L4T
and L4V (Malton) and L5S and L5T return **Central West**, not Mississauga Halton — five Mississauga
FSAs served from the *Brampton* office. `data/geography_crosswalk.csv` hints at this in prose
("note NE-Mississauga/Malton historically sits in Central West") but no row or provider anywhere in
Layer 1 says it operationally. A Malton family told "Mississauga is Mississauga Halton" is being
sent to the wrong office. It is on the row.

⚠ **`serves_municipalities` is the true catchment, not Peel.** `Mississauga|Brampton|Caledon|Oakville|Milton|Halton Hills`.
The row renders into **peel and halton** — the validator's cross-area line now reads
`loc_oh_athome_peel_halton → halton+peel`. **Halton had no Ontario Health atHome row for its three
Mississauga Halton towns either**, so this closes a real hole in a second area. One body, two
slices; no near-duplicate was authored.

---

## 5. Contradiction resolved: is Burlington HNHB or Mississauga Halton?

**Answer: HNHB. `loc_oh_athome_hnhb` is right. `data/geography_crosswalk.csv` is wrong.**
Burlington is **not** on `loc_oh_athome_peel_halton`, deliberately.

**Side A — `data/geography_crosswalk.csv`, Burlington row (`last_verified_date` 2026-06-11):**

> `oh_athome_region` = **`Mississauga Halton`** … "Home care for all of Halton is Ontario Health
> atHome Mississauga Halton (no per-city split)."

**Side B — Ontario Health atHome's own material, read 2026-08-20:**

> `ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant/`, under "Hamilton Niagara
> Haldimand Brant Area Local Offices": "**Burlington** — 440 Elizabeth Street, 4th Floor,
> Burlington, ON, **L7R 2M1**"

and, from the same body's routing API (`api/FindMyRegion?postalCode=`), **all seven Burlington
forward sortation areas** — L7L, L7M, L7N, L7P, L7R, L7S, L7T — return
`{"name":"Hamilton Niagara Haldimand Brant"}`. The Mississauga Halton region page lists offices in
Mississauga, Etobicoke and Milton and **no Burlington office at all**.

**Third-party corroboration inside our own repo:** `notes/coverage_grid_dispositions.csv` line 22
(halton/oh_athome_branch, dated 2026-08-12) already records the right answer — *"THE BOUNDARY SPLITS
HALTON. Burlington -> HNHB (440 Elizabeth St, 905-639-5228); Oakville/Milton/Halton Hills ->
Mississauga Halton… Confirmed three independent ways."* — and so does `loc_oh_athome_hnhb`'s own
notes field. So the crosswalk is the **only** surface in the system carrying the wrong value.

**Nothing was edited.** `loc_oh_athome_hnhb` is untouched and correct. The Burlington crosswalk row
is untouched: correcting `oh_athome_region` there is a geography change with its own blast radius
(it is a served field in every Halton slice, and `check_geography_against_authority` runs over that
file), and it belongs to whoever owns the crosswalk, not to a Peel row build. **Recommended:
`data/geography_crosswalk.csv`, Burlington, `oh_athome_region`: `Mississauga Halton` →
`Hamilton Niagara Haldimand Brant`, with the two quotes above as the source, and the note's
"no per-city split" sentence rewritten — because there is one.**

---

## 6. Other corrections made in this build

Each was found by re-touching a URL or a page in this pass; each is on its row.

| what | both sides |
|---|---|
| **ErinoakKids Transitions URL** | Shelf/verifier: `/all-services/services/transitions-services` recorded as 200 LOADED-OK. Today: HTTP 200 with `<title>ErinoakKids - 404</title>` — a soft-404. Live path is **`/all-services/family-supports/transitions-services`**, confirmed by `<title>`. |
| **ErinoakKids OAP URL** | Verifier: `/all-services/services/autism/service-offerings` "200, title 'Ontario Autism Program'". Today: soft-404. Live path is **`/all-services/services/autism-services/service-offerings`**, `<title>ErinoakKids - Ontario Autism Program`. |
| **ErinoakKids device-service name** | Shelf: "Assistive **Devices** Resource Service". The page's own title: "ErinoakKids - Assistive **Device** Resource Service". Singular. |
| **WhereToStart infant-toddler URL** | Tier 1 carried `wheretostart.ca/infant-toddler-services`. Today it **301s to `wheretostart.ca/infant-toddler/`**. Both resolve; the destination is stored. |
| **Brampton multi-sensory drop-in bands** | The shelf's "(6 months to 4 years, age 14+)" is verbatim and correct, but it is **two bands, not a range** — there is no published drop-in for a child aged 5 to 13. That reading is now on the row. |

**One new validator warning, expected and legitimate:**
`programs.csv: action_url host 'regionofpeel.my.site.com' for 'prog_pirs' is not a recognized
gov/agency host`. It is the Region of Peel's own Salesforce Experience Cloud instance and it is
where the PIRS referral form actually lives (200, live consent flow, checked 2026-08-20). Same class
as the existing `services.easterseals.org` and `jenash.org` warnings. Keep it.

---

## 7. Two judgement calls worth flagging to a reviewer

1. **`prog_mississauga_nstal` is filed Peel-only although its published catchment is
   `"A resident of Mississauga or Halton region"`.** No *programme* row in Layer 1 spans two service
   areas today (18 provider rows do), and a tier-2 build is the wrong place to become the first. The
   Halton eligibility ships **verbatim in `diagnosis_gate_notes`**, so it reaches an answer given to
   a Peel family. A Halton filing of the same programme is a one-line follow-up and would be the
   right way to reach a Halton family.
2. **The three library rows are `program` rows, not `provider` rows**, although the verifier graded
   P050/P065/P071 as BUILD-PROVIDER. The actionable thing is the home-delivery *service*, its
   eligibility is the whole point, and a provider row has no eligibility field (its
   `plain_language_summary` is also truncated to 400 chars in the served slice, which would have cut
   the differences that make three rows necessary). Precedent followed:
   `prog_hpl_home_library_service` and `prog_halton_library_sensory_kits`.

---

## 8. Not done, on purpose

- `data/` is untouched. `scripts/regenerate_artifacts.sh` was **not** run. Nothing was committed.
- `notes/phone_ledger.md` is untouched — the five phone-only facts are in §3 above.
- `notes/coverage_grid_dispositions.csv` is untouched — see §4 for the one line that closes the cell.
- `data/geography_crosswalk.csv` is untouched — see §5 for the recommended Burlington correction.
