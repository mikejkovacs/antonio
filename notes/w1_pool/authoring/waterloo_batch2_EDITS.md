# Waterloo batch 2 — EDITs and merge notes

Staging output alongside `waterloo_batch2_programs.csv` (42 rows) and
`waterloo_batch2_local_resources.csv` (39 rows). Nothing here is a new row.

---

## Part 1 — EDITs: facts that fold into a row someone else authors

### E1 · W062 — SNAP's published exclusion (fold into the SNAP row; batch 1 `W145`)

**Target:** whatever id batch 1 gives *SNAP — Special Needs Access Point*.
The exclusion exists **only in a PDF** — it is on none of the four SNRC web pages — which is the
single strongest reason to carry it.

Add, verbatim:

> "SNAP is a single point of access for referrals to services and supports for children **0-12
> years of age** who are attending or planning to attend licensed child care program or Before or
> After School Program within Waterloo Region (**except School Board operated programs**)."

And add **both** board routes for the families the exclusion pushes out — a row that offers only
the Catholic board's number leaves most excluded families with nowhere to go:

- **WRDSB** (the larger board): `care@wrdsb.ca` · Extended Day Information Line **519-570-0003
  ext. 4704**
- **WCDSB**: `extended.day@wcdsb.ca` · **519-578-3660**

Third route on the same page, also missing: complaints about **licensed** care go to the Ministry
of Education at **1-877-510-5333** / `childcare_ontario@ontario.ca` (unlicensed: **1-844-516-6263**
/ `UCCV@Ontario.ca`), or to **Region of Waterloo Children's Services, 519-575-4400**.

Source: `https://www.regionofwaterloo.ca/media/2t1jnvoe/138799-design-update-for-parent-guide-to-accessing-licensed-child-care_accessibility.pdf`
(200, 580,816 bytes, 12 pages, text extracted). Also published in Arabic, French, Hindi, Ojibwe,
Rohingya, Spanish, Ukrainian and Urdu at separate URLs.

The exclusion bites wherever a WRDSB or WCDSB extended-day programme operates — i.e. everywhere in
the Region. It is already carried in this batch's `prog_waterloo_snrc_resource_consultation` notes,
but it belongs on the SNAP row itself.

---

### E2 · W102 — WRFN's "A New Chapter" housing document (fold into the WRFN row; batch 1 `W086`)

**Target:** whatever id batch 1 gives *Waterloo Region Family Network*.

A **9-page, plain-language, curated list of every housing route in Waterloo Region** for an adult
with a lifelong disability, compiled by WRFN for its **"A New Chapter"** group — described as *"a
peer led group for parents/caregivers interested in preparing for the future of their youth/adult
with a lifelong disability. This group represents a diverse range of ages and exceptionalities."*
Free. Corrections to `info@wrfn.info`. The DSO section gates on *"clients eligible for DSO"*.

⚑ **Flag on whatever row carries it: the PDF loads IN-BROWSER ONLY and returns 403 to every shell
client.** A fetch-only re-check cannot verify this URL, and the Wayback fallback was checked and
found **absent** — worth recording so nobody spends on it again.

This is a document, not an entity, so it is not authored as a row.

---

### E3 · W152 — the defeated budget-cut list (fold into batch 1's `W077` discretionary-benefits row)

**Target:** whatever id batch 1 gives *Discretionary Benefits (OW and ODSP)*.

**Do not author the vote twice.** W077 is the discretionary-benefits fact; W152 is the source and
the method. The dental half of it is already carried in
`prog_waterloo_public_health_dental_clinics` (the $102,228, the 72-adults-a-year caseload and the
2-to-13 defeat).

Add to the discretionary-benefits row, verbatim from Appendix A of the 11 December 2024 budget
committee package:

> "Decrease Discretionary Benefit (OW/ODSP) by 30% … **Currently, there are approximately 17,500
> people on OW** … **$300,000** … 01/01/2025"

And, for the counselling agencies: *"Decrease funding by 30% to Counselling Collaborative
agencies … **$150,569**"*, naming Camino Wellbeing and Mental Health, Interfaith Counselling Centre,
Porchlight Counselling and Addictions Services, Shalom Counselling Services and **"Woowich"**
Counselling Centre — **the typo is genuinely in the source**; the real name is Woolwich.

Framing number: Appendix A's own totals are **$5,203,068 gross / $5,203,068 levy / $7,804,406
annualised** across all savings options.

⏰ **Phrasing rule for every item on this list:** each is a *completed 2024-12-11 decision about a
2025 budget*. Write *"on 11 December 2024 the Region's budget committee rejected a proposal to
[X], by [vote]"* — **never** *"[X] is funded"*, which is a claim about today the document does not
support.

**Runbook note, not a row:** on this eSCRIBE instance a `FileStream.ashx?DocumentId=N` **can
return a genuine 404 body while the search index still lists that DocumentId** (16596 and 263 both
did), and `regionofwaterloo.ca/.../Budget/Options-to-achieve-….pdf` now 404s while its content is
live on eSCRIBE as DocumentId 10660. **A 404 here means "that copy was purged", not "the document
does not exist" — try the Merged Agenda Package.** This belongs in
`landscape_onboarding_runbook.md`, not only in a candidate row.

---

### E4 · W181 — Kiwanis Transit eligibility as published by Wellesley (fold into batch 1's Kiwanis row)

**Target:** whatever id batch 1 gives *Kiwanis Transit* (`W182`) — and note batch 1 also holds
`W006`, which is the same finding under the same title as this one.

⭐ **The sentence that makes this matter is on the same page and is easy to miss**, verbatim:

> "**Grand River Transit does not currently have any bus routes in the Township of Wellesley.**"

Keep the word *currently* — it is the source's own hedge. That statement is what turns Kiwanis
Transit from *an option* into *the only option*, and it is what stops the Affordable Transit
Program row (batch 1 `W073`) promising a Wellesley family a bus discount they cannot use.

Two more things:

- **Contact gap, itself worth recording:** the Township names the service and gives **no way to
  reach it**. A family reading the Township's accessibility page hits a dead end.
- **Wrong-door warning:** Wellesley publishes word-for-word the same five-criterion eligibility
  test that Phase A recorded for **MobilityPLUS in North Dumfries**. The two services look
  interchangeable to a family and are not. Ship the geography rule beside the eligibility test.

Township of Wellesley office: 4639 Lobsinger Line, St. Clements, ON N0B 2M0.
Sources: `https://www.wellesley.ca/home-property-and-roads/regional-services/` and
`https://www.wellesley.ca/council-and-administration/accessibility/` (both 200).

**Still unsettled and not closed here:** nothing on either Township page says whether the Region's
Affordable Transit Program discount applies to **Kiwanis** fares. GRT's own fare table prices only
*GRT* and *MobilityPLUS* products.

---

### E5 · W055 — three Sunnyside services flagged for their own pass

Not an edit to another agent's row; a **coverage flag**. `loc_sunnyside_home` carries the LTC home
only. The Region's same page names four more Sunnyside things: **Sunnyside Supportive Living**,
Sunnyside Wellness Centre, Sunnyside Foundation, and **Community Programs for Older Adults**
(dementia programmes, homemaking support). At least Supportive Living and the dementia/homemaking
community programmes deserve their own pass — they sit under a `/seniors-and-long-term-care/` URL
and **may not be seniors-only**. Flagged, not verified.

---

## Part 2 — ⚠ CROSS-BATCH COLLISIONS (read before merging)

`data/programs.csv` and `data/local_resources.csv` currently carry **zero** Waterloo rows, so no
row here duplicates anything already in `data/`. Every duplication risk is against **Waterloo
batch 1**, which is being authored concurrently. Batch 1 holds no overlapping `cand_id`, but it
does hold overlapping **entities**. Merge on the id given here; do not create a second row.

| This batch | Row authored here | Batch 1 candidate covering the same entity |
|---|---|---|
| W041 | `prog_waterloo_vote_at_home` | **W143** — same programme, same city, same title. **Highest-risk collision in the set.** This row carries the corrected content (requests open end of September 2026; hard 13 October request deadline; appointment days 8, 9, 13, 14, 15 October; the request channel does not exist yet). |
| W005 + W193 | `prog_waterloo_tax_deferral_disabled` | **W038** — *"Property tax deferral for low-income disabled persons"*. **W005, W038 and W193 are ONE programme with seven doors.** W005 is the governing instrument (Region By-law 98-048); W193 is the Cambridge door; W038 is presumably the Kitchener door. This row is authored region-wide from the by-law and carries the Cambridge timing rule in `program_mechanics`. Fold W038's municipal detail in; do not author a second row. |
| W144 + W187 | `loc_community_care_concepts`, `prog_ccc_meals_on_wheels` | **W010** — *Community Care Concepts of Woolwich, Wellesley and Wilmot*. Same organisation. |
| W037 | `loc_community_support_connections` | **W186** — *Community Support Connections Meals on Wheels*. **Different org from Community Care Concepts, and easily confused with it.** CSC is authored here as the intake body for Kitchener's snow clearing; batch 1's Meals on Wheels programme attaches to the same body row. |
| W157 | `loc_counselling_collaborative_wr` | **W080** — *The Counselling Collaborative*. This row carries the six member agencies, five municipalities and six phone numbers that ingest truncated. |
| W087 | `loc_woolwich_chc` | **W103** — *A side finding on WCHC*. |
| W142 | `loc_waterloo_accessibility_services` | **W044** — *Accessibility office and AODA feedback route* (municipality not stated in the batch-1 title; check before merging — Kitchener and Waterloo run separate desks and share only the Grand River Accessibility Advisory Committee). |
| W057 / W059 | `loc_snr_collaborative_waterloo`, `loc_kw_habilitation` | **W145** (SNAP) and **W058 / W068 / W088** (KidsAbility). SNRC is the collaborative; SNAP is its access point; KidsAbility and KW Habilitation are the two arms. Four related bodies — check none is authored twice under a different name. |
| W089 | `prog_kidsability_carol_shantz_bursary` | KidsAbility Foundation is named as `administering_body` and is **deliberately not authored as a body row here**, to leave the KidsAbility entity to batch 1. |
| W146 / W183 / W185 | `prog_waterloo_earlyon_onsite_services`, `loc_cambridge_family_early_years_centre`, `prog_waterloo_kaleidoscope_kids` | **W061** (EarlyON Child and Family Centres) and **W184** (two missing EarlyON sites). Same system, different grains. |
| W091 + W051 | `loc_starling_community_services`, `prog_waterloo_emergency_rent_assistance` | Starling's **Housing** arm (519-749-2450) and its **Mental Health** arm (Front Door, 519-749-2932) are **the same organisation reached by two different doors**. One body row, authored here. |
| W074 | `prog_waterloo_taxiscrip` | **W071** (GRT MobilityPLUS) and **W073** (Affordable Transit Program) — related, not duplicate. |

Sibling rows already in `data/` that these were authored **against**, not duplicating:
`loc_monarch_house_oakville` (same `parent_org`), `loc_vlro_halton_peel` and `prog_vlrc_hamilton`,
`prog_arep_hamilton`, `loc_special_olympics_on`, `loc_dsocwr`.

---

## Part 3 — ⚠ TWO ROWS EXPAND THE SHARED CORE (merge step must confirm)

Both are genuinely non-local and were authored honestly rather than forced into a Waterloo slice.
Per the store-only-vs-served gate, a new **jurisdiction** — not just new rows — is the larger gate,
because `provincial_on` and `federal` rows render into the core for **every** user, not only
Waterloo families.

1. **`prog_ccs_transportation_ontario`** (W130) — `jurisdiction = provincial_on`,
   `serves_municipalities` empty. The Canadian Cancer Society publishes **no Waterloo-specific
   catchment or arm**; the Ontario block is province-wide and names only Northern Ontario
   separately. Recording it as a Waterloo body would be false.
2. **`prog_sot_child_youth_disability_reimbursement`** (W175) — `jurisdiction = federal`,
   `serves_municipalities` empty. A national CAF programme with no Waterloo gate; it is in scope
   here because **Reserve families in Cambridge and Kitchener qualify on the same terms as anyone
   else**, reached locally through SWOMFRC (batch 1 `W174`).

If the merge step would rather not widen the core in this wave, both can be held to a later batch
without loss — but neither should be re-authored as `local_on`.

---

## Part 4 — rows in the input that were NOT authored as rows, and why

| cand_id | Why |
|---|---|
| W062 | An exclusion, not an entity → **E1**. |
| W102 | A document, not an entity → **E2**. |
| W152 | A budget vote and a fetch-method finding, not an entity → **E3**; its dental half is inside `prog_waterloo_public_health_dental_clinics`. |
| W181 | Eligibility detail belonging to batch 1's Kiwanis Transit body → **E4**. |
| W078 | **Merged** into `prog_waterloo_public_health_dental_clinics` with W155 — it is the adult stream of the same clinics, not a separate service. |
| W193 | **Merged** into `prog_waterloo_tax_deferral_disabled` with W005 — one programme, two doors, as the verifier established. |
| W072 | **Merged** into `prog_waterloo_icdp` with W059's ICDP half — the same programme read from two sources. |
| W025 | Authored, but deliberately **thin and advisory-only**: `loc_cambridge_accessibility_advisory_committee` must not be presented as a support. |

---

## Part 5 — phone ledger carried forward on authored rows

Each of these is written into the row's `notes` as an open item, not resolved:

- **519-664-1900** (Community Care Concepts) — are the Wilmot and Woolwich Adult Day Programs,
  Congregate Dining and Home at Last still running? The only page describing them is eleven years
  old (`Last-Modified: 23 Apr 2015` on every page of the site).
- **519-662-5174** (Aldaview) — is the intake route the agency or DSO Central West, and does
  purchasable respite exist?
- **519-741-0190** (EAFWR) — is *Looking Out For Me* still offered, and is a non-client request
  accepted?
- **Special Olympics Ontario provincial office** — does Special Olympics New Hamburg currently
  run, which sports this season, and who is the real community coordinator? The local page has no
  number to call and its contact block is unfilled template text.
- **519-772-8787 ext. 213** (Community Support Connections) — when do 2026/27 applications open
  for Kitchener's assisted snow clearing? The published deadline is 8 September **2025**.
- **(519) 623-1340** (Cambridge Tax Office) — can the deferral form be mailed or emailed rather
  than collected in person, and are deferrals currently being granted given no reassessment since
  2016?
- **226-476-3672** (SOAHAC Cambridge) — is FASD service live at the Cambridge site yet? The
  location page and the FASD page contradict each other.
- **(226) 971-1833 / 519-743-6071** (John Howard Society) — is the courthouse bail line answered,
  and is `WRJHS@jhsww.ca` live? It is not published on the contact page.
- **519-741-2949** (Doon Valley) — is there a fee for the accessible golf cart? None is published.

---

## Part 6 — the Wellesley/Wilmot home-care rule, as applied

**No row in this batch asserts a home-care region for Wellesley or Wilmot.** Two rows came close
enough to need an explicit guard, and both carry it in `notes`:

- `prog_ccc_meals_on_wheels` and `loc_community_care_concepts` — the agency's catchment is
  Woolwich, Wellesley and Wilmot. Meals on Wheels is a **community-support** service, not home
  care, but the guard is written into both rows anyway: *if a home-care answer is ever needed for
  this cluster, the answer is the **route** — send the family to the province's postal router with
  their own postal code — never a region name.*
- `loc_sunnyside_home` routes admission through **Ontario Health atHome** as an organisation
  (519-748-2222) and names **no branch or region**, which is correct for every municipality
  including the two split ones.

Related and separately verified: **address does not imply catchment.** `loc_community_support_connections`
is based in Breslau, in **Woolwich**, a township it does **not** serve — its own catchment is
"Cambridge, Kitchener, North Dumfries, or Waterloo". That sentence is in the row.

---

## Part 7 — dated facts, and the phrasing each row was given

Every one of these was written to read true before, during and after its window.

| Row | Dated fact | Phrasing shipped |
|---|---|---|
| `prog_waterloo_tax_deferral_disabled` | Trigger has not fired since the 2016 valuation | "Ontario has not run a general reassessment since the 2016 valuation, so there may be no eligible increase to defer — ask your municipality's tax office before you file." |
| same | Deferral becomes a debt | "…becomes a debt payable when the home is sold or transferred, and if you stop being an eligible person — coming off ODSP counts — the whole deferred balance becomes payable at once." |
| same | 1 November deadline | "applications are due by 1 November each year and must be re-filed annually" — never "the deadline was November 1". |
| `prog_waterloo_public_health_dental_clinics` | Adult emergency dental | "once per lifetime", and only "extractions or fillings to eliminate pain". |
| same | 2024 budget vote | "a proposal to end the service was defeated 2-13" — never "the service was cut" or "saved in 2025". |
| `prog_kitchener_assisted_snow_clearing` | Stale 8 Sept 2025 deadline | "…published an application deadline of 8 September 2025 for the 2025/26 season and has not yet posted the 2026/27 date — call CSC to ask when applications open." |
| `prog_waterloo_vote_at_home` | Requests not yet open | "opens at the end of September 2026"; "must be requested by 13 October 2026"; "available for the 2026 municipal election", not a standing service. |
| `prog_waterloo_autism_direct_funding` | 31-day annual window | "opens each 1-31 January for the programme year running the following 1 April to 31 March"; never "apply now". |
| `prog_kidsability_carol_shantz_bursary` | Page still says "now open until April 24, 2026" and is false | "The 2026 round closed on 24 April 2026 and the page was not updated afterwards; watch the page from January…". |
| `prog_sot_child_youth_disability_reimbursement` | Three windows a year | All three FY2026-27 windows shipped with times and the ET note, plus "or until that window's funding is exhausted". |
| `prog_conestoga_cice` | Sep 2026 intake CLOSED | "The September 2026 intake is closed; the next intake to watch for is September 2027…" — never "starts September 2026". |
| `loc_autism_dog_services` | **Both** streams closed | "As of August 2026 it is not accepting new applications for either Autism Service Dogs or Skilled Companion Plus Dogs, and says a reopening date will be posted." |
| `prog_woolwich_elmira_sidewalk_snow_clearing` | Discontinued | "discontinued with effect from 23 June 2026" — never "will be discontinued for winter 2026-27"; levy "appeared for the last time on the 2026 final tax bill". |
| `prog_eafwr_sex_talks` | Named Oct–Nov 2026 cohort | Cohort dates given *with* "the series is offered repeatedly, so check the page for the next intake". |
| `prog_sdrc_workshops_training` | Five named future sessions | **No individual date shipped.** Standing programme plus the three registration routes only. |
| `loc_crohns_colitis_waterloo` | Six dated events, all perishable | **No event dates shipped.** Recurring shape plus the local email. |
| `loc_parkinson_society_sw_ontario` | 12-13 Sept 2026 Walk | "an annual September walk". |
| `prog_waterloo_community_housing_chac` | Income limits "effective January 1, 2026"; assets "effective July 1, 2023" | "in force since", never "as of 2026" alone. Building Selection Forms cited by **version** (12 / 10), not date. |
| `prog_waterloo_home_child_care` | Three dated rate columns | Only the **1 April 2025** column shipped, labelled. |
| `loc_sunnyside_home` | Live outbreak banner | **Never quoted** — it is a live-state field, true only at the moment of reading. |

---

## Part 8 — three things this batch could not settle

1. **Whether the Region's Affordable Transit Program discount applies to Kiwanis Transit fares**
   (E4). GRT's fare table prices only GRT and MobilityPLUS products.
2. **Whether Supportive Housing pays an OW/ODSP personal-needs allowance, and which buildings or
   providers exist.** The Region publishes neither. Written into
   `prog_waterloo_supportive_housing_paths` as an open item requiring a call to Housing Services.
3. **Waterloo Region Community Legal Services is now authored (`loc_wrcls`)**, but the verifier's
   larger point stands and is repeated here for the orchestrator: an **ODSP and CPP-Disability
   appeals clinic** was entirely absent from Layer 1 and from the pool, surviving only as a
   sub-heading a parser did not match. That class of miss — a free appeals clinic invisible to the
   register — is worth a targeted sweep in every other area, not just this one.

Related coverage gap, recorded on `loc_extend_a_family_waterloo` rather than hidden here:
**EAFWR is a Passport / SSAH / Ontario Health atHome transfer-payment agency**, and the pool holds
its six-week workshop and not its transfer-payment role. That is the bigger fact about the
organisation and it is not modelled anywhere in this batch.
