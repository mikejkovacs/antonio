# W1 Waterloo batch 1 — EDITs, deferrals and merge notes

Authored from `notes/w1_pool/authoring/waterloo_batch1_INPUT.csv` (81 rows: 72 SHIP-WITH-CORRECTION,
9 SHIP-THIN, **0 EDIT verdicts**). Output:

- `waterloo_batch1_programs.csv` — **49 rows**
- `waterloo_batch1_local_resources.csv` — **35 rows**

Nothing was written to `data/`. All ids checked against `data/programs.csv` and
`data/local_resources.csv` — **zero collisions**. All `serves_municipalities` tokens validate against
`data/geography_crosswalk.csv`. Every row classifies to exactly one covered service area
(`shard_classify.areas_of_serves`), so no program row spans two areas.

---

## 1. EDITs to rows already carried in `data/` — do not author duplicates

No input row carried an `EDIT` verdict, but three carried rows need changing as a consequence of this
batch. **These are edits, not new rows.**

### E1 — `loc_dsocwr` (Developmental Services Ontario Central West Region): EXTEND catchment

`data/geography_crosswalk.csv` gives all seven Waterloo municipalities `dso_region = Central West Region
(DSOCWR)`. The carried `loc_dsocwr` row serves only
`Mississauga|Brampton|Caledon|Oakville|Burlington|Milton|Halton Hills`.

**Change:** append `|Kitchener|Waterloo|Cambridge|North Dumfries|Wellesley|Wilmot|Woolwich` to
`loc_dsocwr.serves_municipalities`, and bump `last_verified_date`.

Rationale: `validate_data.py` cross-surface check X3 fires an asymmetry warning otherwise — Waterloo
municipalities will have shipped content but name a `dso_region` no `dso_region`-tagged body serves.
The runbook rule is explicit: *extend the existing body's catchment rather than authoring a duplicate
row.* This batch did NOT author a Waterloo DSO row for that reason.

### E2 — `prog_peel_cohb` and `prog_hamilton_cohb`: cross-check the application route

The Waterloo COHB verification found the Region's own page states **"The application process is by
invitation only"** and **"There are a limited number of benefits available"** — i.e. the benefit is not
applyable and the only action a family can take is to get onto the centralized RGI waiting list.
`prog_hamilton_cohb` already carries the equivalent Hamilton finding. **Check whether `prog_peel_cohb`
(and `prog_toronto_cohb`) assert an open application route**; if they do, they carry the same defect and
a caregiver is being handed a phone number that will tell them no.

### E3 — `prog_erinoak_respite`: informational only, no change

`grep -i "Recreational Respite"` returns exactly one hit in `data/programs.csv` and it is **inside
`prog_erinoak_respite`'s prose**, not a row of its own. Recorded so a future pass does not read it as an
existing Recreational Respite row. `loc_recreational_respite` (new, this batch) is the Waterloo-scoped
body row.

---

## 2. Rows in the input I could NOT author, and why

### D1 — W103, Woolwich Community Health Centre (New Hamburg site)

**Not authored.** The register row is, in the verifier's own words, *"a mechanical merge of two unrelated
finder blocks"* — its `route` and `contact` fields carry **Community Housing Access Centre** content
(`housingapplication@regionofwaterloo.ca`, a named Sunbeam housing worker's direct line, a DSO Housing
Navigator, a Supportive Housing Registry), none of which relates to a Wilmot health centre. The verifier
explicitly declined to verify the CHAC material.

After stripping the contamination the row has **no `urls`, no `contact` and no `catchment` field at all**.
`overview_url` is required and there is no verified URL to put in it. What survives and is worth
re-hunting:

- WCHC has a **fourth site: New Hamburg (Wilmot), published in the footer with a postal code and marked
  "(Temporary Location)"** — carry the parenthesis, it is the durable phrasing, and set a
  re-verification trigger because a temporary site moves.
- WCHC's other sites: **St. Jacobs (Woolwich), Wellesley village and Linwood (Wellesley)**.
- ⚠ **New Hamburg sits inside the N3A postal FSA that the province's own router splits between Waterloo
  Wellington and South West home care.** A WCHC New Hamburg patient's home-care region is not
  determinable from the address — route them to the postal router (see §4).
- The CHAC / Housing Navigator / Supportive Housing Registry material is a **separate, unverified
  candidate**. It is not authored and must not be attached to WCHC.

**Action:** re-run a short hunt for a wchc.on.ca URL + phone, then author.

### D2 — W133, the abolition of the six French-language health planning entities

**Not authored as a row.** The knowledge is real and valuable but there is no first-party URL for the
successor body in the verified set, and the only loaded URL (`entitesante2.ca`) belongs to the
**abolished predecessor** — storing it as `overview_url` would actively mislead.

The verified facts, for whoever picks this up:

- The six regional French-language health planning entities were **abolished on 1 September 2025** and
  replaced by the **Centre de planification des services de santé en français**, English name **French
  Language Health Services Planning Centre**. The whole pool carries only the French string; the English
  name is the one our users need.
- Verbatim on `entitesante2.ca`: *"Le Centre remplace les six entités régionales de planification des
  services de santé en langue française qui remplissaient leurs fonctions respectives depuis 2010. Le
  personnel des six entités existantes a été transféré au Centre."*
- ⚠ **The trap is live today:** `entitesante2.ca` still serves a complete site with a 2026 copyright.
  Anyone landing there takes it for the operating body.
- All seven Waterloo municipalities were inside Entité²'s territory and are now inside the Centre's.
- Required phrasing: *"the six regional French-language health planning entities were replaced by the
  Centre de planification des services de santé en français (French Language Health Services Planning
  Centre), operational since 1 September 2025"* — a past event stated as a standing state, which reads
  true indefinitely. **Do not write "will be replaced".**

**Action:** find the Centre's own live URL, then decide whether a planning body that takes no
applications and gates no benefit clears the Kind-3 bar at all. It may belong in notes rather than in a
row.

---

## 3. Bodies deliberately NOT authored (duplicate risk or insufficient verification)

| Body | Why not authored | Where the knowledge went |
|---|---|---|
| **Ontario Health atHome — Waterloo Wellington** | No first-party URL loaded in this batch (only phone numbers: 519-748-2222, 519-310-2222). It is also a cross-area body another agent may hold. **And see §4 — no `oh_athome_region`-tagged body may claim Wellesley or Wilmot.** | Referral numbers carried inside `prog_waterloo_senior_day_program`, `prog_sunnyside_supported_living`, `prog_waterloo_adult_day_programs`, `prog_waterloo_yoda`, `loc_adults_in_motion_kw` |
| **ACSD Central West Office**, 6733 Mississauga Road, Suite 200, Mississauga L5N 6J5, 905-567-7177 | A Central West body serving far more than Waterloo — high duplicate risk with a Peel/Halton agent | `loc_odsp_kitchener_waterloo_office` and `loc_odsp_cambridge_office` notes |
| **Extend-A-Family Waterloo Region (EAFWR)**, 91 Moore Ave., Kitchener | Only the `/training/talking-sexuality/` page was loaded; no org-level URL, no phone | `prog_eafwr_talking_about_sexuality` (administering_body + notes). ⚠ Also: the City of Kitchener and the register both misspell it **"ExtenT-A-Family"** — our rows use the correct **Extend-A-Family**; do not "correct" it back to the source |
| **Plexus (plexusfasd.ca)** | `plexusfasd.ca` was not independently loaded; named only via Camino's page | `loc_camino_wellbeing` notes — ⚠ **PLEXUS is the door for the FASD diagnostic clinic; Camino is one partner behind it.** The register sent families to the wrong front counter |
| **KW Habilitation** | Named as the SNRC host and ICDP deliverer but no KW Habilitation page was loaded | `loc_snrc_snap_waterloo` notes (`snap@kwhab.ca`, `icdp@kwhab.ca`) |
| **Waterloo Wellington Hospice Palliative Care Consultation Services** (W163) | ⚠ **Deliberately not a row.** Its stated target population is *"Service providers offering end-of-life care"* — it is **provider-facing, not a family door** — and its only citation was a directory record with no own-site leg | `loc_hospice_waterloo_region` notes, recorded precisely so nobody builds a family-facing row from it |
| **WWDSS's fourth bursary** | The pool names four bursaries; only three programme pages were verified and loaded | `loc_wwdss` notes + the three bursary rows |
| **Kitchener's own snow-clearing programme** | The finder recorded that Kitchener handed intake to Community Support Connections in fall 2025; **the verifier did not re-verify it** | Flagged in `loc_community_support_connections` and `prog_waterloo_assisted_snow_clearing` notes as unverified |
| **Starling / Front Door (519-749-2932)** | Named as Waterloo's children-and-youth mental-health front door but not itself verified in this batch | `loc_here247` notes |

---

## 4. ⚠ The home-care rule, as applied

**No row in this batch asserts a home-care region for Wellesley or Wilmot.** The province's own postal
router splits the N3A FSA — Linwood, New Dundee and N3A 4G4 route to **South West**; New Hamburg N3A 1G1
and everything else route to **Waterloo Wellington** — so there is no grain at which a per-township answer
is true.

Consequences carried through the authoring:

1. **No `oh_athome_region`-tagged `local_resources` row was authored.** Tagging one that served all seven
   would be exactly the assertion the addendum forbids. (`data/geography_crosswalk.csv` already encodes
   Wellesley and Wilmot correctly as `Waterloo Wellington|South West`.) X2/X3 will emit a warning for the
   `oh_athome_region` axis; **that warning is the correct, honest state**, not a defect to sweep away.
2. `prog_waterloo_homemaking_support` carries an explicit note that HSSP **is a Region-funded homemaking
   programme and NOT home care**, so the split does not apply to it and no home-care region should be
   attached.
3. `D1` (WCHC New Hamburg) carries the routing instruction rather than a region name.
4. Where a row needs a home-care referral, it carries **the phone number** (519-748-2222 /
   519-310-2222) — the route, not the fact.

---

## 5. Input rows merged rather than authored one-to-one

84 output rows from 81 input rows, with these deliberate merges:

| Input rows | Merged into |
|---|---|
| **W082 + W153** (both Golf Fore Life) | `prog_kitchener_golf_fore_life` |
| **W094 + W156** (both Here 24/7) | `loc_here247` |
| **W061 + W184** (EarlyON, + the KEyON API site list) | `loc_earlyon_waterloo` — one row plus the 14-site list, which is what the verifier asked for rather than three candidates |
| **W006 + W182** (Kiwanis eligibility as published by Wellesley + Kiwanis Transit) | `loc_kiwanis_transit` + `prog_kiwanis_specialized_transit` |
| **W010 + W190** (Community Care Concepts + medically-tailored meals) | `loc_community_care_concepts`, `prog_ccc_meals_on_wheels` (carries the minced/dysphagia diet detail), `prog_ccc_adult_day_program` |
| **W038 + W196** (Region by-law 98-048 deferral + the Cambridge disambiguation) | `prog_waterloo_tax_deferral_disabled` — including the ended tariff deferral, so nobody confuses the two |
| **W034 + W044** (Textnet + Kitchener accessibility office/GRAAC) | `loc_graac` — Textnet is a communication access channel, not a benefit, so it is carried in the body's notes with the correct TTY framing |
| **W151** (GRT Township Transit Strategy) | `prog_grt_mobilityplus` + `loc_kiwanis_transit` notes — a dated service *change*, not a body or a benefit |
| **W163** (WW Hospice Palliative Care Consultation) | `loc_hospice_waterloo_region` notes — see §3 |
| **W058** (KidsAbility SPOT) | `loc_snrc_snap_waterloo` + `loc_kidsability` notes — SPOT is a service to the child-care programme, not to the family, and a parent cannot self-refer |
| **W024** (Region subsidy applied to Cambridge camps) | `prog_cambridge_activities_for_less` (the City's own fee assistance) + the camp payment-plan procedure in its notes |
| **W117** | split into `prog_waterloo_yoda` **and** `prog_waterloo_adult_day_programs` (the sibling the verifier confirmed on the same page — the answer for someone who does not meet YODA's screen) |

---

## 6. Phone-ledger items generated by this batch

Each is a fact a family would act on that no source settles. Append to `notes/phone_ledger.md`.

| Ask | Number | Why it matters |
|---|---|---|
| Does WRFN's **Coffee Club** still run, in person and/or on Zoom, and where? | **519-886-9150** | ⭐ **Highest-value call in the batch.** Content verified only against an April 2025 Wayback snapshot; no 2026 snapshot exists. Adult social programmes are what families ask for most and find least |
| Do Ontario Renovates' repairs and accessibility maxima **stack to $50,000 or share one $25,000 ceiling**? And which deadline governs — 15 Nov or 1 Dec? | **519-575-4821** | Two first-party sources disagree. The first question decides whether the row is honest about the money |
| Are property-tax deferrals **currently being granted** given no reassessment since 2016? Are the 3% / $50 thresholds still operative? | **519-741-2450** | On the policy's own arithmetic the deferrable amount in a non-reassessment year is zero |
| **Sunblast / Imagination Station** weekly fee | inclusion@cambridge.ca | The City prices nothing; it is a paid registered camp |
| Current time and venue for **Adapted Leisure Swim / Sensory Swim** | inclusion@cambridge.ca / **519-623-1340** | The City's own schedule page does not list it — the string "Adapted" returns zero hits |
| **Kiwanis Transit** Saturday office hours | **519-669-4533** | The operator's page contradicts itself: body says Sat 8 a.m.–2 p.m., widget says 9 a.m.–3 p.m. |
| **Adults in Motion** fee/rate, and whether Passport funding is accepted | **519-577-3723** | "Passport" appears on none of the operator's pages; no fee is published anywhere |
| Is the **free volunteer tax clinic** running this year, and what are the dates? | **519-883-2100**, in February | No current-year sheet exists; the live URL 404s |
| **Day Away Program** — days, hours, ages, eligibility, waitlist | **519-743-4114** | The page is a blog post dated Nov 2022; every operational field is genuinely unpublished |
| Is **CMHA WW Mental Health & Justice** still operating? | **1-844-437-3247** | Its page displays "Jun 6, 2018" and does not exist in the site's page collection, yet the current adult index still links it |
| Confirm **Talking About Sexuality** is still delivered | Extend-A-Family Waterloo Region (91 Moore Ave., Kitchener) | Page metadata is 2024-04-05 and the route runs through one named person |
| Confirm **Community Care Concepts' therapeutic diet list** (diabetic, **minced**, low fat, low cholesterol) | **519-664-1900** | The agency's own site is undated; "minced" (dysphagia) is the most disability-specific word on the meals axis in this region |
| Current **Special Olympics Cambridge** coordinator | Special Olympics Ontario provincial office | The community's contact page is an unfilled template reading "Jane Smith". The verifier surfaced **Amiera Black** provincially |

---

## 7. ⚠ URL flags a merge must clear before these rows are surfaced

### 7.1 Reconstructed paths (flagged inline in each row's `notes`)

The verification record elided several Region of Waterloo paths with an ellipsis (`…/<leaf>/ —
LOADED-OK`). The stored URLs restore the Region's live `/programs-and-services/…` prefix, which is
confirmed verbatim on four other Region pages in this same batch. **Confirm the exact paths at merge:**

- `prog_waterloo_cohb` — `…/housing/apply-for-community-housing/`
- `prog_waterloo_homemaking_support` — `…/seniors-and-long-term-care/community-programs-for-older-adults/homemaking-support/`
- `prog_sunnyside_supported_living` — `…/community-programs-for-older-adults/sunnyside-supportive-living/`
- `prog_waterloo_yoda` and `prog_waterloo_adult_day_programs` — the Region's **Dementia Programs** page,
  whose URL string was never recorded (only *"Region page LOADED-OK 200, 36,836 b"*). Reconstructed from
  the Region's live path pattern.

### 7.2 One archive URL, stored deliberately

`prog_waterloo_free_tax_clinic`'s `overview_url` is a **web.archive.org capture** of the Region's own
income-tax-clinic PDF. The Region's live URL for the same document **returns HTTP 404 served as a
61,774-byte normal-looking page**, and the live sitemap (1,249 URLs) contains no income-tax-clinic page at
all. The archive URL is what the verifier actually loaded. **The answer layer should route a family to the
phone, not to the link.**

### 7.3 Traps logged so a freshness pass does not record a false absence

- `kiwanistransit.ca` **refuses HTTPS** (`SSL_ERROR_SYSCALL`); `www.kiwanistransit.ca` and
  `kiwanistransit.com` return nothing. Over plain HTTP `kiwanistransit.ca` redirects to
  `https://www.k-transit.com/` (200). **A probe of the obvious domain records this agency as dead. It is
  not.**
- `grt.ca/en/rider-information/township-services.aspx` is a **404 returning a 53KB page** with the full
  site nav.
- `sciontario.org/regional-services/` is a **404 with a 609,565-byte body**.
- `kidsability.ca/spot` is a **404 with a 299,268-byte body**, linked from SNRC's own live `/about/` page.
- `hospicewaterloo.ca/faq/` (Lisaard & Innisfree: `/faq/`) returns a **zero-byte body**; the live slug is
  `faqs-2`.
- `caminowellbeing.ca/sitemap.xml` returns 200 but an **empty `<sitemapindex/>`**.
- `wwdss.ca` runs **Concrete CMS, not WordPress** — `wp-json` returns a 22,793-byte 404 HTML page, which
  is not evidence of anything.
- `keyon.ca` **without `www` fails TLS** (`tlsv1 unrecognized name`); use `www.keyon.ca`.
- `wrfn.info` returns **HTTP 403 / a bot-verification interstitial** to `curl` and `r.jina.ai`; it loads
  in a real browser.
- `dogguides.com` served a Cloudflare block page at 41,650 bytes on one pass and **41,651 bytes of the
  real page** on retry with a Chrome UA. **When a host is UA-gated the fix is a header, not a browser** —
  retry before recording an absence. The same failure class hit four separate hosts in this batch.
- `adultsinmotion.**ca**`, `www.newhavenlearning.com` and `carizon.ca` **do not resolve**. Carizon is a
  **rename** (→ Camino Wellbeing + Mental Health), not a dissolution.
- `biaww.com` 301s to `biaww.org` — but **`biaww.com` has an MX record and `biaww.org` has none**, so the
  website is `.org` and the email is `info@biaww.com`. A "consistency" fix would break the mailbox.

---

## 8. Contested facts carried both ways rather than resolved

Recorded because a later pass may otherwise "fix" one of them into an error.

| Fact | Side A | Side B | What shipped |
|---|---|---|---|
| Ontario Renovates ceiling | Region page: "up to **$25,000**… repair **OR** accessibility" | Fact sheet: "$25,000… **and/or** up to $25,000" | Both quotes + the phone number. **Not** the finder's derived ~$50,000 |
| Ontario Renovates deadline | Web page: "before December 1" | Fact sheet p1: "before November 15, 2026"; p2: "December 1, 2026" | "mid-November to early December — sources conflict; call" |
| Welcome Space postal codes | Region: Waterloo **N2J 4V3**, Cambridge **N1R 6P9** | Ministry locator: **N2J 2V6**, **N1R 8H6** (and Ontario Renovates gives Cambridge as **N1R 6R1**) | Both recorded, Region's preferred |
| BIAWW postal code | Directory: N2B **3**G3 | Own site, twice: N2B **2**G3 | Own site wins |
| YODA daily fee | Directory: $20 | Region page: **$21.00** | Region's |
| YODA staff email | Directory: `bgalbraith@…` | Region booking system: `jwalker@…` | Region's system preferred; **the extension (519-893-8494 ext. 6289) is the durable route** |
| YODA days | Region page: **Tue/Wed/Thu** | Caredove body text: Tue/Thu | Region page's, with the conflict named |
| Lisaard & Innisfree referral | Directory: "Call · no referral required" | Own FAQ: "**All referrals**… through a physician, nurse practitioner, or Ontario Health atHome" | Own FAQ |
| Adults in Motion route | Operator: "Drop in any weekday" | Directory: "Contact Ontario Health atHome" | **Both** — private-pay door and subsidised door. Do not average |
| Kiwanis Saturday office hours | Page body: 8 a.m.–2 p.m. | Same page's widget: 9 a.m.–3 p.m. | The caveat, not a number |
| Here 24/7 partner count | Homepage + services page: **11** | Our Partners page: **10** | "roughly a dozen partner agencies" |
| Sunnyside name | URL/title: "Suppor**tive** Living" | Body, every sentence: "Suppor**ted** Living" | Both, or half the searches fail |
| Cambridge vs Kitchener camp registration | Cambridge: register **only** in the inclusion barcode | Kitchener: register for **both** inclusion support **and** camp | Both, loudly. Confusing them costs a camp place |

---

## 9. Corrections where `what_moved` pointed the *opposite* way to the truth

Flagged because the brief's rule is "`what_moved` wins" — and in two places the finder's *warning* was
what was wrong, not the finder's fact.

1. **YODA (W117).** The finder's row warned a verifier **not** to merge the self-referral route with the
   Ontario Health atHome route. That warning is wrong: the Region's own Caredove record says applicants
   should contact Ontario Health atHome (519-748-2222) **or** call the programme directly. **Both routes
   are live**, and following the warning would have deleted a working door.
2. **Recreational Respite (W115).** The finder's Waterloo corroboration (a WRFN page about the company)
   **renders "404 — Page Not Found" on WRFN's own live site**, and the company has since dropped its
   region list. The verification made the row *weaker*, not stronger — hence SHIP-THIN with "call to
   confirm they cover your town".

---

## 10. Every input row's disposition

| cand_id | Authored as |
|---|---|
| W001 | `prog_wilmot_rec_financial_assistance` |
| W003 | `prog_woolwich_sidewalk_snow_clearing` |
| W006 | merged → `loc_kiwanis_transit` + `prog_kiwanis_specialized_transit` |
| W010 | `loc_community_care_concepts` + `prog_ccc_meals_on_wheels` + `prog_ccc_adult_day_program` |
| W014 | `prog_cambridge_inclusion_support` |
| W016 | `prog_cambridge_sunblast_camp` |
| W018 | `prog_cambridge_adapted_leisure_swim` |
| W022 | `prog_cambridge_snow_removal_assistance` |
| W024 | `prog_cambridge_activities_for_less` |
| W027 | `prog_cambridge_aquability` |
| W030 | `prog_kitchener_leisure_access` |
| W032 | `prog_kitchener_every_kid_counts` |
| W034 | merged → `loc_graac` (notes) |
| W036 | `prog_life_made_accessible_tradeshow` |
| W038 | `prog_waterloo_tax_deferral_disabled` |
| W040 | `prog_waterloo_sunflower` |
| W042 | `prog_waterloo_senior_day_program` |
| W044 | `loc_graac` |
| W046 | `prog_waterloo_ontario_renovates` |
| W048 | `prog_waterloo_curbside_waste_support` |
| W050 | `prog_waterloo_cohb` |
| W052 | `prog_waterloo_wreap` |
| W054 | `prog_waterloo_homemaking_support` |
| W056 | `prog_sunnyside_supported_living` |
| W058 | merged → `loc_snrc_snap_waterloo` + `loc_kidsability` (notes) |
| W061 | `loc_earlyon_waterloo` |
| W064 | `prog_waterloo_hbhc` |
| W066 | `prog_waterloo_neighbourhood_nurses` |
| W068 | `prog_kidsability_seating_mobility` + `loc_kidsability` |
| W071 | `prog_grt_mobilityplus` |
| W073 | `prog_grt_atp` |
| W077 | `prog_waterloo_discretionary_benefits` |
| W080 | `prog_ccwr_free_counselling` |
| W082 | `prog_kitchener_golf_fore_life` |
| W084 | `loc_cmha_ww` |
| W086 | `prog_wrfn_coffee_club` + `loc_wrfn` |
| W088 | `prog_kidsability_resource_centre` |
| W090 | `loc_woolwich_counselling` |
| W092 | `loc_camino_wellbeing` |
| W094 | `loc_here247` |
| W099 | `loc_shalom_counselling` |
| W101 | `loc_wcdsb_section23` |
| **W103** | **NOT AUTHORED — see §2 D1** |
| W105 | `prog_soahac_jordans_principle` |
| W107 | `prog_eafwr_talking_about_sexuality` |
| W109 | `prog_waterloo_free_tax_clinic` |
| W111 | `loc_adults_in_motion_kw` + `loc_adults_in_motion_cambridge` |
| W113 | `loc_new_haven_learning` |
| W115 | `loc_recreational_respite` |
| W117 | `prog_waterloo_yoda` + `prog_waterloo_adult_day_programs` |
| W119 | `loc_sciontario_waterloo_wellington` |
| W121 | `loc_biaww` |
| W125 | `loc_ccb_waterloo` |
| W127 | `loc_special_olympics_cambridge` |
| W129 | `prog_hospice_wr_day_away` + `loc_hospice_waterloo_region` |
| W131 | `loc_lisaard_innisfree` |
| **W133** | **NOT AUTHORED — see §2 D2** |
| W137 | `loc_langs_north_dumfries_chc` |
| W139 | `prog_kitchener_inclusion_support` |
| W141 | `prog_waterloo_assisted_snow_clearing` |
| W143 | `prog_waterloo_vote_at_home` |
| W145 | `loc_snrc_snap_waterloo` |
| W147 | `loc_eycc_navigators` |
| W149 | `loc_odsp_kitchener_waterloo_office` + `loc_odsp_cambridge_office` (+ `loc_region_of_waterloo_community_services`) |
| W151 | merged → `prog_grt_mobilityplus` + `loc_kiwanis_transit` (notes) |
| W153 | duplicate of W082 |
| W156 | duplicate of W094 |
| W158 | `loc_wwdss` + `prog_wwdss_passport_prep_bursary` + `prog_wwdss_camp_bursary` + `prog_wwdss_adult_programming_bursary` |
| W161 | `loc_special_olympics_kw` |
| W163 | merged → `loc_hospice_waterloo_region` (notes) |
| W165 | `loc_food_bank_waterloo` + `prog_food_bank_wr_hamper_delivery` |
| W170 | `prog_waterloo_vulnerable_persons_registry` |
| W174 | `loc_swomfrc` |
| W176 | `loc_healing_seven_generations` |
| W179 | `loc_lions_dog_guides` |
| W182 | `loc_kiwanis_transit` + `prog_kiwanis_specialized_transit` |
| W184 | merged → `loc_earlyon_waterloo` |
| W186 | `loc_community_support_connections` + `prog_csc_meals_on_wheels` |
| W188 | `prog_cmha_ww_mh_justice` |
| W190 | merged → `prog_ccc_meals_on_wheels` |
| W196 | merged → `prog_waterloo_tax_deferral_disabled` (notes) |

**79 of 81 input rows authored. 2 could not be (W103, W133), both for a missing verified URL, both
recorded above with everything needed to finish them.**
