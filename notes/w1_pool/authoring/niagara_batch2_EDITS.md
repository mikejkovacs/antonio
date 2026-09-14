# Niagara batch 2 — EDITS deferred to the merge

Rows authored: `niagara_batch2_programs.csv` (55) · `niagara_batch2_local_resources.csv` (34).
Everything below is a change to a row **already in `data/`**, or a merge-time decision. Nothing here
was authored as a new row.

---

## A. REQUIRED — the "Niagara" catchment token must become the twelve municipality names

`scripts/validate_data.py` carries this in `NON_MUNICIPALITY_CATCHMENT_TOKENS`, verbatim:

> `"Niagara"`: the Niagara REGION as a whole, on bodies whose catchment predates onboarding it
> municipality-by-municipality. **Replace with the 12 lower-tier names when Niagara is covered.**

W1 covers Niagara. Four carried rows still use the token, and until they are rewritten every
cross-surface join (X1/X2/X3) sees Niagara as unserved by its own shared systems.

| row | current `serves_municipalities` | change to |
|---|---|---|
| `loc_dsohnr` | `Hamilton\|Niagara\|Haldimand\|Norfolk\|Brant` | `Hamilton\|Fort Erie\|Grimsby\|Lincoln\|Niagara Falls\|Niagara-on-the-Lake\|Pelham\|Port Colborne\|St. Catharines\|Thorold\|Wainfleet\|Welland\|West Lincoln\|Haldimand\|Norfolk\|Brant` |
| `loc_passport_hn` | `Hamilton\|Niagara\|Haldimand\|Norfolk\|Brant` | same twelve substituted for `Niagara` |
| `loc_oh_athome_hnhb` | `Hamilton\|Niagara\|Haldimand\|Norfolk\|Brant\|Burlington` | same twelve substituted for `Niagara`, `Burlington` kept |
| `loc_bethesda` | `Hamilton\|Niagara\|Brant\|Haldimand\|Norfolk` | same twelve substituted for `Niagara` |

`loc_dsohnr`, `loc_passport_hn` and `loc_oh_athome_hnhb` are three of the **five systems Niagara
shares with Hamilton**. Per the structural addendum **no Niagara-local door was authored for any of
them**, and none is needed — the fix is this catchment rewrite. My rows point at these ids instead
(`prog_options_niagara`, `prog_clwp_mental_wellness_clinic`, `loc_ncil`, `loc_cl_st_catharines`,
`loc_cl_port_colborne_wainfleet`, `prog_ddjcm`, `loc_snsc` all name DSOHNR rather than duplicating it).

## B. REQUIRED — `loc_bethesda` has no adult arm and its catchment sentence points away from Niagara

Current summary: *"delivering autism (OAP) services, children's behaviour services, clinical ABA, and
autism respite and camps for children and youth. **It serves the Hamilton area from a Niagara base.**"*
`last_verified_date` 2026-06-02, `confidence` medium.

That row has **no adult arm at all** and reads as a Hamilton body. Bethesda is:

1. the **accountability agency for the Southern Network of Specialized Care** — my new `loc_snsc`
   and `prog_ddjcm` depend on it. Add SNSC to `loc_bethesda`'s summary/notes and point at `loc_snsc`.
2. a **Passport fee-for-service PROVIDER in Niagara**, verbatim from
   `bethesdaservices.com/en/adult/passport-program`: *"Passport Services are available within the
   Niagara region only"*, Manager of Passport Services **905.684.6918 ext. 385**,
   `AdultFeeForService@bethesdaservices.com`. It also corroborates the 16-start: *"Caregivers are
   encouraged to begin the application process at age 16."*
   ⚠ Per the addendum this is **spend-side, not a second Passport door** — do not author one, and do
   not let this become a `loc_passport_hn` duplicate.

Address for the row: **3280 Schmon Parkway, Thorold, ON L2V 4Y6 · 905.684.6918 ·
adultserviceinfo@bethesdaservices.com**. ⚠ `/en/about/about-us` 404s; the `/en/` prefix is
mandatory on every path (a wrong path returns a 404 wearing 32,313 bytes of chrome).

## C. `prog_hamilton_t911` — add the Bell Relay numbers

Bell Relay is national and `prog_hamilton_t911` carries none of it. Same three numbers now on
`prog_niagara_t911`: **1-800-855-0511 (Voice to TTY) · 711 (TTY to Voice) · 1-800-855-1155 (TTY to
TTY)**, and *"Bell Relay operators are available 24 hours a day, 7 days a week."* This is the route
used ninety-nine times out of a hundred, because T9-1-1 is emergency-only and cannot be initiated by
text.

## D. `loc_cela` — add the "ask your own library" route

`loc_cela` is carried province-wide with no serves_municipalities. CELA runs through most Ontario
public libraries, so a family in any of the eleven non-Port-Colborne Niagara municipalities should be
told to ask their own library rather than being routed to Port Colborne. Add that sentence to
`loc_cela.plain_language_summary`. ⚠ Do **not** assert that any specific Niagara library is a CELA
member — only Port Colborne was verified (`prog_port_colborne_pl_cela`, on the `prog_hpl_cela` shape).

## E. `loc_autism_ontario` — add the Niagara Falls address

`loc_autism_ontario` is province-wide with **no address at all**. Autism Ontario has a physical
Niagara presence: **Autism Ontario Program Space, MacBain Community Centre, 7150 Montrose Road,
Niagara Falls, ON**, plus the South Region contact `south@autismontario.com`. Add to `address`/`notes`.
(The camp itself is `prog_autism_ontario_niagara_camp`; ⚠ its own page has missed a whole season —
do not let that staleness travel onto the body row, which is demonstrably live.)

## F. Suggested `program_interactions` row — the St. Catharines tax-deferral exclusivity

Not authored (I authored only programs + local_resources), but it is the highest-value interaction in
this batch:

- **A** `prog_st_catharines_older_homeowner_tax_deferral` — **excludes** →
  **B** `prog_niagara_tax_deferral_disability`
- Source, verbatim: *"The homeowner must not be enrolled in other property tax deferral or rebate
  programs offered by the City or Region."*
- The actionable form: for a St. Catharines household qualifying under both, **the Regional disability
  deferral is strictly cheaper** — 0% interest vs 5% annually, a 50% vs 30% ceiling, and no $50
  application fee. That comparison exists nowhere in the pool and is why the seniors-only row is
  carried at all.
- Source URLs: `stcatharines.ca/property-taxes/older-homeowner-property-tax-increase-deferral-program/`
  and Niagara Region by-law 96-2006 s.3(c) (surfaced at `lincoln.ca/PropertyTaxRelief`).

## G. Raised, NOT authored — the missing Employment Ontario door (fifth shared system)

First-party confirmation, from Community Living Welland Pelham's own For Adults page:
*"Employment Services, **in partnership FedCap Program for the Hamilton/Niagara Region**."*

`grep -i fedcap data/` → the only carried row is **`loc_fedcap_halton`**
(`serves_municipalities = Oakville|Burlington|Milton|Halton Hills`). **There is no Hamilton-Niagara
Fedcap row at all**, so the Employment Ontario Service System Manager is missing for **both Niagara
and Hamilton, a covered area.**

Per the addendum's rule 1 I did **not** author a Niagara-local Employment Ontario door. This is an
orchestrator decision: a `loc_fedcap_hamilton_niagara` row would serve both areas at once. Note that
NCIL's **Work Link** (in `loc_ncil`) is an employment *provider*, not the EO door — filed correctly.

## H. Raised, NOT authored — ACSD's local door

ACSD is the fourth of the five shared systems. `prog_acsd` is carried as a provincial row; there is
**no `loc_` row for the Hamilton MCCSS office** that administers it for Hamilton-Niagara. No
Niagara-local ACSD door was authored. Orchestrator call, same shape as G.

## I. Raised, NOT authored — the CMSM body row for Niagara

Every other covered area names a `cmsm`-tagged body; Niagara names none, so X3 will report an
asymmetry once my content lands. Niagara Region is the CMSM. I did not author it because
**Niagara Regional Housing** and **Contact Niagara** are both in batch 1's input and either could
carry the role. Merge author: tag exactly one row `service_system_role = cmsm` with
`serves_municipalities` = the twelve, and check it agrees with the crosswalk's
`cmsm = "Niagara Region (Consolidated Municipal Service Manager / Service System Manager)"`.

I did tag `loc_niagara_childrens_centre` with `service_system_role = ctc_name`, which matches the
crosswalk's `ctc_name = "Niagara Children's Centre"` for all twelve — that closes the CTC leg.

---

## J. Cross-batch overlaps with Niagara **batch 1** — dedupe at merge

Batch 1 and batch 2 were given overlapping candidates. Where the same body/programme appears in both,
**keep one row and merge the notes**; my version is noted so the richer one can be chosen.

| my row | batch 1 input row | note |
|---|---|---|
| `prog_niagara_t911` | #61 "Text with 9-1-1 (T9-1-1) — NIAGARA 9-1-1" | Same programme. Mine carries the "you cannot text 9-1-1" correction, the reliability disclaimer, the DHHSI registration label and the three Bell Relay numbers. |
| `prog_niagara_discretionary_health_benefits` | #21 "Discretionary Health Benefits (Niagara Region)" | Same programme. Mine carries the approve-before-you-buy rule, the ADP-first asymmetry and the full 23-item list. |
| `prog_niagara_renovates_homeowners` | #7 "Niagara Renovates" (+ #50, the landlord stream) | Mine is the **homeowner** stream with the per-municipality MLS table and the move-within-ten-years repayment. Batch 1's #50 is a genuinely different stream (multi-unit landlords). |
| `loc_cssn` + `prog_cssn_transportation` + `prog_cssn_grocery_delivery` + `prog_meals_on_wheels_niagara` | #40 "CSSN / Happy In My Home", #73 "Snow Buddies", #62 "Meals on Wheels Port Colborne" | One body, several programmes. Keep ONE `loc_cssn`; Snow Buddies and MOW Port Colborne are additional programmes that should hang off it. My `prog_meals_on_wheels_niagara` is the twelve-municipality routing table and should absorb, not duplicate, the Port Colborne operator row. |
| `prog_stopgap_ramps_niagara` | #49 "NOTL StopGap Ramp Program" | Mine is the region-level view (NOTL round 2 open · Niagara Falls preparing · Fort Erie waitlist) plus the ⚠ **ramps are only free inside a sponsored round** correction. |
| `loc_pathstone` | #29 F.A.S.T. Club/STARS/Play Pals, #33 Outreach Services, #37 Occupational Therapy, #78 Day Treatment | Those are Pathstone programmes. Keep one `loc_pathstone` body and link them; my row carries the per-municipality walk-in map. |
| `prog_osp_west_niagara` | #34 SafeBeds, #35 CMHA branch-list defect, #57 Access Line | CMHA Niagara's **body** row is batch 1's — I did not author one. Link `prog_osp_west_niagara` to it. |
| `prog_all_hands_in`, `prog_iwn_weekend_respite` | #17 "Inclusion West Niagara", #25 Summer Camp Inclusion, #53 Children's Supported Living | The **body** is batch 1's. Set `loc_inclusion_west_niagara.administers_programs` to include my two programme ids. |
| `loc_cl_port_colborne_wainfleet` | #27 "Without Borders Day Services (CLPCW)" | One body; keep mine or batch 1's and merge. |
| `prog_cschn_welland_food_security` | #65 "Programme luttant contre la violence…", #66 "ON y va (CSCHN)" | The **CSCHN Welland body** is batch 1's. `loc_cschn_hamilton` is the Hamilton site — do not confuse them. |
| `prog_niagara_transit_plus_specialized` | #9 "Niagara Transit Plus (NT+) microtransit" | ⚠ **NOT the same service.** Microtransit and specialized transit give OPPOSITE answers on in-town trips. Keep both rows and make the distinction explicit in each — conflating them tells a West Lincoln wheelchair user a service exists that does not. |
| `loc_victim_services_niagara` | #70 "Victim/Witness Assistance Program (V/WAP)" | Different bodies (VCAO vs MAG's V/WAP). Both should ship. |
| `prog_niagara_tax_deferral_disability` | #4 "Regional property tax relief", #45 "Property Tax Deferrals for Homeowners", #10/#46 "Compassionate Relief" | Mine merges N007 + N034 + N045 into one regional programme with the by-law repayment triggers, the 28 Feb deadline and the no-interest term. **Compassionate Relief (ARB route) is a separate programme and is batch 1's** — I did not author it. |

---

## K. Rows I could not author, and why

1. **Employment Ontario / Fedcap Hamilton-Niagara** — item G. Blocked by rule 1 (shared system);
   genuinely absent from `data/`, so it is an orchestrator call, not a Niagara-local row.
2. **ACSD local door** — item H, same reason.
3. **Contact Niagara** — the children's/developmental single point of access for Niagara, referenced
   by four of my rows (905-684-3407 children's services · 1-800-933-3617 respite and summer camp
   inclusion). It is **batch 1's row (#19)**, so I did not author it. If batch 1 does not land it,
   this is the largest single hole in Niagara Layer 1: `grep -i "Contact Niagara" data/` → 0/0.
4. **Compassionate Relief Due to Sickness or Extreme Poverty** — batch 1 (#10, #46). Deferred to
   avoid a duplicate. Facts for whoever ships it: applications go **directly to the Assessment Review
   Board**, deadline **28 February of the year after** the year applied for, e-file at
   `tribunalsontario.ca/arb/e-file-an-appeal`, `arb.registrar@ontario.ca`, or ARB, 15 Grosvenor
   Street, Ground Floor, Toronto M7A 2G6.
5. **Niagara Falls non-urban microtransit gap (N227)** — not a row. It is a Council/Accessibility
   Advisory Committee *open request* as at the February 2026 NTC agenda, folded into
   `prog_niagara_transit_plus_specialized.notes` with that attribution. Writing it as a coverage
   statement would be wrong: the far larger evidenced hole is that **seven** municipalities cannot
   book an in-town specialized trip at all, and Niagara Falls is one of the five that can.
6. **The five sibling Region "seniors" programmes** on the Adult Day Program page (Niagara Aphasia
   Program · Respite Companion Program · South Niagara Health and Wellness · Healthy Safe and Strong
   · Virtual Wellness) — flagged as leads inside `prog_niagara_adult_day_program.notes`, not
   authored; no page was read for them.
7. **BICR's twelve other service pages** and **Inclusion West Niagara's full service set** — leads,
   recorded in the relevant rows' notes.

---

## L. Merge-time judgement calls I made, flagged for review

1. **`prog_flsa_designation_niagara` is filed as `local_on` / `legal_mechanism` / `region`.**
   O. Reg. 272/25 is provincial law, but no `provincial_on` row in `data/` carries
   `serves_municipalities` (count: 0), so a `provincial_on` filing would render this Niagara-specific
   fact into **every user's shared core**. Filed local so it shards into the Niagara slice. Reversible.
2. **`loc_lions_dog_guides` is `local_on` with `geography_type = province`** and catchment = the twelve.
   The body is national. Extend rather than duplicate when another area dispositions its own cell —
   the same pattern as `loc_vlro_halton_peel` vs my `loc_vlrc_st_catharines`, which are separate
   clinics and must **not** be merged.
3. **Deliberately narrow catchments, following the verifier against the temptation to widen.**
   `prog_pathstone_lits` = Niagara Falls only and `loc_vlrc_st_catharines` = St. Catharines only,
   because in both cases the verifier said the catchment is unestablished and told me not to assert
   twelve. Both are routable anyway through their region-wide parents (`loc_pathstone`,
   the VLRC national contact centre 1-844-887-8572). **Candidates for extension after a phone
   confirmation** — do not extend on inference.
4. **`prog_niagara_adult_day_program` IS all twelve**, because *"Referral is region-wide by phone
   regardless of site"* is a first-party statement of eligibility. Only three sites are verified
   (Welland, St. Catharines ×2, Niagara-on-the-Lake) and the notes say so; the Region's "multiple
   locations" is not treated as evidence of a site anywhere else.
5. **`prog_niagara_accessibility_home_tax_exemption` is a NEW row the verifier flagged as missing**
   ("a direct accessibility-modification benefit and it is invisible in the pool… flagged for the
   orchestrator as a missing row"). Ten per cent of assessed value on a home built to accommodate a
   person with a disability, assessed by MPAC on 1-866-296-6722. Confidence `medium` — neither
   Lincoln nor the Region publishes the application mechanics.
6. **Wellness for All, Grimsby fee assistance, NOTL camp assistance and CSCHN food security have
   NO disability hook.** All four carry an explicit `diagnosis_gate_notes` saying so. They ship as
   affordability/routing knowledge on the verifier's verdict; if the disability-relevance rule is
   applied strictly at merge, these four are the ones to drop.

---

## M. Phone-ledger items generated by this batch

| who | number | question |
|---|---|---|
| Niagara Renovates | 905-980-6000 ext. 3954 | what is the **overall maximum loan**? Only the $5,000 accessibility carve-out is published. |
| Region discretionary dental | 905-641-9960 ext. 6056 | the **emergency adult dental fee schedule** — what does $400 actually buy? |
| Project Lifesaver / SARN | 905-734-5614 | **what does the transmitter and its batteries cost**, and is there a subsidy? (Caledon publishes $400 + ~$10/month; Niagara publishes nothing.) |
| CSSN | 905-682-3800 | which extension covers **Grimsby and Wainfleet for transportation**? And is Beamsville **5045 or 5046** Valleyview Rd? |
| CSSN grocery | 905-682-3800 ext. 718 | the monthly fee, and whether a subsidy exists. |
| BIAN | 905-646-2426 | the **membership fee**, and where the Men's and Women's groups meet. |
| CLPCW | 905-835-8941 ext. 175 | do the Self Advocates still meet monthly, and is S.T.A.R. still offered? Day, place, format, who can attend. |
| Tanguay Place | 905-788-1455 | confirm the "must direct own care" gate, "support services free / rent geared to income", and the number itself — all single-witness. |
| Pathstone (LITS) | 905-688-6850 ext. 9 | ages, length of stay, referral route, cost, and whether LITS serves all twelve. |
| VLRC | 1-844-887-8572 | is there a fee, what ages, and which municipalities does the St. Catharines clinic serve? |
| Down Syndrome Niagara | 905-928-7728 | is Bonnie Jankowski still the New Parent Liaison? Prefer the role over the name. |
| Community Living St. Catharines | 905-688-5222 | what does "and area" mean — does it reach Thorold, Niagara Falls, NOTL? |
| Family Support Network | 905-894-6808 | the **current** schedule; every date on the website is stale. |
| Gateway / HART Hub | — | no reachable domain or phone exists. Obtain a contact via Niagara Region Homelessness Services. |
| Autism Ontario South | south@autismontario.com | did the 2026 camp run, is there a 2027 season, and **what does it cost**? |
| Niagara Adult Day Program | 905-984-2621 | which sites, and is the $16.20 half-day fee the Region's own rate? |

---

## N. Traps this batch measured — for the wave's trap catalogue

- `nrh.ca` redirects to niagararegion.ca, which serves **soft 404s at 9,913 bytes**.
- `clstcatharines.ca` is HubSpot: `sitemap_index.xml` returns a **404 page under HTTP 200** wearing
  `<title>Error 404 | Page not found</title>`. The real `sitemap.xml` is fine.
- `bethesdaservices.com` (Wix): every wrong path returns a 404 with **32,313 bytes** of chrome; the
  `/en/` prefix is mandatory.
- `autismontario.com/chapter/niagara-region` 404s with **54,994 bytes** of chrome.
- `wellness.welland.ca/camp.asp` fails TLS outright; the http fallback 404s with **34,612 bytes**.
- `initiativeniagara.ca` (CSI Niagara) has **no working TLS** — HTTP 200, HTTPS handshake failure.
  Any fetcher that force-upgrades to HTTPS records a **false death** for a live agency.
- `bridgeschc.ca` (Wix) and `clstcatharines.ca` (HubSpot) both 404 on `wp-json` — not a block.
- `ldaniagara.org/resources/` is a Bricks-builder page that is **empty over the WordPress REST API**;
  a wp-json-only sweep misses the HOPE group entirely.
- `braininjuryniagara.ca` returns 200 but **redirects to an unrelated business** (a parked redirect).
- `cssniagara.ca` and `communitysupportservicesofniagara.ca` **do not resolve**; the live domain is
  the trading name `happyinmyhome.ca`.
- Obfuscated `[email protected]` placeholders made three email addresses unpublishable
  (LDANR, Meals on Wheels Fort Erie, Niagara College CICE).

---

## O. Dry-run merge — measured, not assumed

`data/` was copied to a scratch tree, my 89 rows appended, and `scripts/validate_data.py` run against it.

**`DATA VALIDATION PASSED` — 565 programs · 278 local resources.** No blocking errors.

- **Sharding:** `slice niagara: 70,371 real tokens (59% of the 120,000 trigger) · 55 municipal
  programs, 34 local orgs`. **Core is unchanged at 233,599 tokens** — nothing I authored renders into
  the shared prefix, so this batch does not trigger a cold cache rewrite for other areas.
- **One blocking error found and fixed before shipping:** `prog_ddjcm` originally carried
  `Niagara + Hamilton` and was rejected — *"reaches NO destination — serves_municipalities spans
  ['hamilton', 'niagara'], which is not a single service area."* A `local_on` **program** may render
  into only ONE slice; only a **local resource** may span areas. Hamilton now sits on the body row
  `loc_snsc` instead. `loc_young_caregivers` and `loc_swomfrc` legitimately span Niagara + Hamilton.
- **The Hamilton slice grows 111,110 → 112,559 tokens** because those three bodies duplicate into it.
  Hamilton was already over the 90,000 warn line and is now 94% of the 120,000 fail line — worth
  naming at the next gate, since it is close.

### New warnings introduced, all accounted for

1. **Four `action_url` host warnings.** All four are the genuine action source and I judged them worth
   keeping: `stcatharines-ca.govstack.com` and `media-003-ca.cdn.govstack.com` are the City of
   St. Catharines' own form CDN; `www.notl.com` is the Town's own webform; `aoniagara.campbrainregistration.com`
   is Autism Ontario's registration portal. `data/` already carries six equivalent warnings
   (`services.easterseals.org`, `jenash.org`, `regionofpeel.my.site.com`, …). Merge author's call.
2. **Three X3 asymmetry warnings for Niagara** (cmsm · dso_region · oh_athome_region). These are
   exactly items **A** and **I** above. **I verified the fix:** applying item A's catchment rewrite to
   the four bodies clears BOTH the Niagara X2 warnings and the dso_region and oh_athome_region X3
   warnings outright. The only one left afterwards is the **cmsm** asymmetry, which is item I — a body
   row that belongs to batch 1.

So: item A is not housekeeping. It is the difference between Niagara's shared systems joining and not.
