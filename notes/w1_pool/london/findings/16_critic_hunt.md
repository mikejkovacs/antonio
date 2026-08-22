# London — adversarial critic pass 1 — HUNT RECORD (in progress)

Started 2026-08-21. Freeze hash verified at start: `ec08e011cc86` (175 rows London).

## Plan
1. Loop audit: pool rows vs finder blocks (extraction artifacts already visible: L052, L055,
   L062, L076, L077, L081, L082, L083, L085, L093–L097, L111, L114, L119, L121, L124, L143);
   duplicate pairs (L001/L108, L109/L169, L044/L167, L045/L168, L008/L106, L100/L132,
   L037/L116); check largest finder files' headings against pool.
2. Structural: measure the London-vs-Middlesex catchment split across the pool; Newbury /
   Erie St. Clair encoding; postal-router-derived home-care split.
3. Category-axis enumeration (all 18 + stigmatised rule).
4. Targeted web hunt on zero/thin axes + known hazards.

## Log
- Verified freeze hash `ec08e011cc86` before starting. Registers: london 175.
- Read: 00_critic_brief.md (incl. W1 addendum), 00_finder_brief.md, 00_category_axes.md,
  w1_pass2_cross_cutting.md, london/00_phase_a.md (full, both pages).
- Pool survey: 175 rows, all `proposed_disposition=VERIFY-FIRST`, all `kind=resource`.

## Loop audit — measured results (disk phase)

1. **03_cmsm_sub_city.md (131 KB, 35 headings) contributed ZERO pool rows.** Its own
   CANDIDATE ROLL-UP table marks these NEW, and the pool carries none of them:
   Housing Access Centre (London & Middlesex) · Canada-Ontario Housing Benefit (London
   delivery) · Housing Stability Bank (Salvation Army Centre of Hope) · London & Middlesex
   Community Housing (LMCH) · Participation House London · Indwell London · Salvation Army
   Centre of Hope · Dearness Home (LTC itself; only the ADP is in as L011) ·
   psycho-vocational-assessment→ODSP pathway · Life Stabilization. Grep of the pool for each
   name = 0 rows (only incidental mentions inside other rows' prose).
   MECHANISM, verified in scripts/w1_extract_pool_candidates.py: `REQUIRED_ANY =
   {"catchment","disability_hook","urls","contact"}` — a block is a candidate only if fielded.
   03_cmsm_sub_city.md is written as a narrative assignment report; `grep -c '\*\*Catchment'`
   over it = 0. A NINTH discard shape: a finder file in narrative style is wholly invisible
   to the field-keyed extractor, and the file's own roll-up table (the machine-readable
   summary!) is not parsed either.
2. **Two full `### ⭐ CANDIDATE —` blocks in 08_axes.md are not pool rows:** Autism Dog
   Services (ADS) and Community Living London Fee For Service. Both exist only as prose
   mentions inside other rows (L154, L156). MECHANISM (probable, from reading
   `already_present()`): tokens <4 chars are dropped, so "Autism Dog Services (ADS)" reduces
   to {autism, services} — contained in many rows → suppressed as already-present. "Community
   Living London Fee For Service" tokens are all contained in L156's text. A TENTH shape:
   the containment dedup deletes any candidate whose distinguishing token is short ("dog",
   "ADS") or whose name is a subset of a sibling programme's row text.
3. **~22% of rows (39/175) carry a catchment field truncated mid-sentence** (ends on a bare
   word/comma; e.g. L040 "Both eligibility lines say \"and live in"), and **54/175 (31%) have
   an EMPTY catchment** — in the one area where catchment is the headline question. The
   truncation is an extraction defect (first-physical-line-only or similar), not finder error:
   the finder blocks carry the full prose.
4. **Extraction-artifact rows (section headings ingested as candidates):** L052, L055, L062,
   L076 ("CANDIDATE 1"), L077 ("CANDIDATE 15 (completed)"), L081, L083, L085, L093–L097,
   L114, L119(?), L143 ("Services, intake, eligibility, contact"). L076/L077's names show the
   CANDIDATE-label bug live in 04_provlocal_sub_mccss.md rows despite the fix.
5. **Duplicate pairs in the frozen pool:** L001/L108 (Play Your Way ×2), L109/L169 (CPRI
   DDBAC ×2), L044/L167 (Crest ×2), L045/L168 (Quad County ×2), L008/L106 (Community
   Navigator ×2), L100/L132 (ESWO ×2), L037/L116 (VON ×2), L082/L121 (THE MOVE ×2).

## Loop audit — additions from the web phase

- **The truncation defect eats safety annotations, not just catchments.** L157's URLs field
  ends "⚠ The whole-site" — the cut-off sentence is the finder's warning that
  `hivaidsconnection.ca` serves injected casino/essay-mill spam inside live service pages.
  A verifier reading only the pool row never sees the warning the finder wrote.
- **Parked-domain handling CHECKED OUT:** L150 (Jessica's House) carries the parked-domain
  warning in its own urls field; L154 uses `goadogs.ca` (live, 2,834 b) not the parked
  `goldenopportunity.ca`; L159 uses `cfmws.ca` not the parked `swomfrc.ca`. All three hazards
  from the brief are correctly encoded in the pool.
- **vulnerablepersonsregistry.ca re-read (audit of axis-13 claim):** homepage participant list
  = Bradford WG/Innisfil · Brantford · Guelph · Stratford · Waterloo Region. No London, no
  Middlesex municipality. CLAIM VERIFIED.
- **OH atHome router re-probe (audit of Phase A):** N0L1Z0 → Erie St. Clair; N0L1M0 → South
  West; N6B1Z2 → South West. CLAIMS VERIFIED. Pool encodes none of it (zero "Erie" rows).
- **OPP leg (the finisher's declared open item), resolved directionally with 1 WebSearch:**
  the OPP runs no own web registry; it partners with **MedicAlert Connect Protect** (24/7
  police access; autism/dementia wandering population). MedicAlert/Connect Protect: 0 hits in
  the pool; `data/programs.csv` carries `prog_tps_vulnerable_person_registry` as the analogue
  pattern. The local-delivery answer for the seven OPP-policed municipalities is Connect
  Protect + Alzheimer Society SW Partners' "Finding Your Way / MedicAlert" (index-evidenced in
  `02_211index.md`, first-party leg not run — carried as a lead, not a find).

## Category-axis coverage table (exit condition)

| # | Axis | Coverage in this area | Status |
|---|---|---|---|
| 1 | Indigenous-specific | 08_axes.md (L101–L105); trap fired 3× (own OW administration) | COVERED (SOAHAC still blocked-not-absent) |
| 2 | Francophone | 08_axes.md + 15_pass2 (L144–L146, L158); settled from O. Reg. 272/25 | COVERED |
| 3 | EarlyON specialized streams | 03_cmsm (tykeTALK L053), 04_provlocal_sub_children (L065, L066, L071), 05_news (L080), 15_pass2 (L158) | COVERED |
| 4 | Fee-for-service agency layer | 08_axes.md (CLL FFS — DROPPED from pool, recovered this pass), 06_snowball_sub_seac (L140, L141), mccss (VON L161–L164) | COVERED, finder states under-enumeration (211 ban) |
| 5 | Epilepsy / condition associations | 08_axes (L100), seac (L132–L134, L139), 06_snowball (L128) | COVERED |
| 6 | Home-delivered meals | 01_municipal_sub_transport (L040 = transport arm only); meals arm ADDED THIS PASS | COVERED after critic add |
| 7 | SEAC rosters | 06_snowball_sub_seac — ALL FOUR boards incl. both French | COVERED |
| 8 | Volunteer transport | 01_municipal_sub_transport (L037–L041), mccss (L170–L172) | COVERED |
| 9 | Adapted sport & recreation | 06_snowball (L125–L127), sub_dd (L088, L092); parasportontario enumerated; SOO London ADDED THIS PASS | COVERED |
| 10 | Hospice-palliative under 65 | 15_pass2 (L147–L150) | COVERED |
| 11 | Sexuality & relationships ⚠ | 08_axes/15_pass2 (L156, L157); MLHU verified absence, own-site leg run | COVERED (211-ban weakening stated by finder) |
| 12 | Justice involvement ⚠ | mccss (L166 DDJCM), 08_axes (N'Amerind/Atlohsa/EOLC) | COVERED (Victim Services Middlesex + Family Court Clinic = leads) |
| 13 | Emergency-services registries | 01_municipal (L013 LPS ASD registry), 08_axes (platform-grain absence + Strathroy-Caradoc own-site leg); OPP leg resolved this pass | COVERED |
| 14 | DTC / RDSP help | 15_pass2 (L151–L152 LIFE*SPIN), 08_axes (verified absence of form-help elsewhere) | COVERED |
| 15 | Food security w/ hook | 15_pass2 (L153), 08_axes (London Food Bank no-delivery answered); county food banks UNSWEPT (named) | COVERED with named residual |
| 16 | Service dogs | 15_pass2 (L154), 08_axes (3 provincial providers CLOSED, dated; ADS row DROPPED, recovered) | COVERED (funding/handler support unswept, named) |
| 17 | Military-family / MFRC | 15_pass2 (L159, L160), 08_axes (network-grain absence) | COVERED |
| 18 | Institutions as provider surfaces | seac (L135–L136 Robarts/Amethyst), sub_dd (L090 Fanshawe), 04_provlocal (L061, L063), children (L075) | COVERED |
| — | **Attendant services** (in preamble, NOT in table) | incidental only: Cheshire (L051), PHSS (L048) — never deliberately swept | **GHOST AXIS — no deliberate sweep** |
| — | **Camps-geography** (in preamble, NOT in table) | municipal day camps (L021, L029, L030), Viamonde camp (L138); NO camps sweep — Camp Woodeden missed by all 20 files, found this pass | **GHOST AXIS — one concrete miss proven** |

**Zero-coverage axes among the 18 listed: NONE.** The two GHOST axes (attendant services,
camps-geography) are the exit-condition finding: the checklist's own preamble accumulates them,
its table lost them, and one of them concealed a real row.

## Hunt record — every source/angle/query

Disk phase (repo, no network):
- Pool CSV parsed: dispositions (175× VERIFY-FIRST), kinds (175× resource), per-file provenance
  counts → found 03_cmsm_sub_city.md = 0 rows, 07_browser_sub_tvcc.md = 0 rows (benign: its
  candidate section literally says "(pending)", superseded by tvcc2).
- Heading enumeration of all 20 finder files; roll-up section of 03_cmsm_sub_city.md read in
  full; extractor `scripts/w1_extract_pool_candidates.py` read (REQUIRED_ANY gate,
  already_present containment, clean_name).
- Catchment-split measurement over the pool (45 London-only / 31 both / 23 Middlesex-side / 22
  other / 54 empty; 39 truncated).
- Greps: Erie/Newbury (split encoding), victim/vulnerable/police, fee subsidy, Merrymount /
  Childreach / CMHA / Special Olympics / March of Dimes / Christian Horizons / L'Arche /
  Craigwood / WOTCH / Canadian Hearing / Easter Seals / Sunshine Foundation / Anago / Woodfield
  / Ability First (corpus + pool + data/); MedicAlert; woodeden; attendant.
- data/ checks: special_olympics convention rows; easter seals rows; tps_vulnerable_person
  registry row; git log on the pool file.

Web phase (all fetches curl/r.jina.ai unless noted; 2 WebSearch calls total):
- `mowl.ca` home (200, 51,951 b) + `/programs/meals-on-wheels/` — eligibility prose quoted.
- `merrymount.on.ca` home + `/programs-services` + `/how-to-access-our-services` +
  `/child-mental-wellness-program` — all 200, read.
- `vulnerablepersonsregistry.ca` (200, 3,613 b) — participant list read.
- `cmhatv.ca` — **403 (3,209 b challenge)** to curl AND r.jina.ai returns the interstitial
  ("Performing security verification") — the pass-2 CDN-block class; recorded as blocked, not
  absent; needs a real browser. NOT pursued further (lead).
- `soolondon.com` + `/sport-schedule` via r.jina.ai — renders fully (the snowball finder's
  "needs a browser" was solvable with the r.jina leg).
- `opp.ca` probes: all paths return the same 33,015-byte SPA shell; `index.php?id=115&entryid=…`
  15,963 b nav-only. Site not enumerable by fetch; WebSearch #1 ("OPP vulnerable persons
  registry…") → MedicAlert Connect Protect partnership; multiple municipal-police registries.
- WebSearch #2 ("Easter Seals Camp Woodeden London…") → easterseals.org/eastersealscamps.org;
  then `eastersealscamps.org/about/camp-woodeden/` curl 200 (14,172 b) read.
- OH atHome router: 3 probes (N0L1Z0, N0L1M0, N6B1Z2).

Empty/failed probes, recorded: `opp.ca/vulnerablepersonsregistry` (200 but SPA shell — a
well-formed nothing); `opp.ca` grep for "vulnerable" on shell → 0 (meaningless, shell);
cmhatv.ca via two clients (blocked).

**I did NOT run out of WebSearch. Total WebSearch calls this pass: 2** (both with "Ontario" or
an unambiguous proper noun in the query). Total tool calls this pass: ~45 (approx. 35 Bash,
5 Read, 2 WebSearch, file writes). No sub-agents spawned. Runtime ≈ one session.

## Freeze verification

Hash at start: `ec08e011cc86`. Hash at end: (verified in final command — see below).
Hash at end re-run: `ec08e011cc86` — IDENTICAL. The pool did not move under this pass.

## Verdict (mirror of 16_critic.md)
Shippable finds: 4 net-new + 10 recovered-from-dropped-finder-work. Leads: 6.
Acceptance threshold (≤2 shippable): NOT MET — stated plainly, as expected per the addendum.
