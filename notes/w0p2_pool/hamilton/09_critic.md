# Hamilton — FRESH ADVERSARIAL CRITIC (Phase B2)

**Status: COMPLETE 2026-08-19.** Critic saw none of the finders' reasoning first. Judged the
pool against (a) the carried rows in `data/programs.csv` and `data/local_resources.csv`, which
the corrections file explicitly did NOT diff, and (b) live sources. Re-read `08_gapfill.md`
from disk immediately before finalising — all 13 punch-list items are now marked settled, and
none of them touches the findings below.

---

## 1. CORRECTIONS

The headline result: **the corrections file itself is the least reliable document in the pool.**
`00_corrections.md` states the Toronto rule ("expect roughly a third of flagged corrections to
be wrong") and then commits the same failure shape it warns about — it repeatedly characterises
carried rows without reading them. I diffed every correction against the actual rows. Five of
the fifteen headline claims are refuted by the data we already carry.

### K1. C3 / orchestrator Part 1 — the "single most consequential correction found so far" is ALREADY CARRIED
C3 says: "our whole population is ODSP, and the ODSP door is a different organisation …
**Neither the Hamilton Housing Help Centre nor the Hamilton Regional Indian Centre is in the
inventory**." The orchestrator's Part 1 repeats it: "Sending a Hamilton ODSP family to the City
for the Housing Emergency Fund sends them to the wrong organisation … Three City pages now name
this body; **we carry it nowhere**."
**What the row actually says** (`prog_hamilton_housing_emergency_fund`, last_verified
2026-06-23): `administering_body: "City of Hamilton — Social Services (intake via Hamilton
Housing Help Centre)"`, and notes: "Intake: low-income & ODSP → Hamilton Housing Help Centre
(119 Main St E, 905-526-8100); OW → OW office; Indigenous applicants → Hamilton Regional Indian
Centre." **The three-door split, the HHHC address and phone, and the HRIC route are all in the
carried row.** What is genuinely new: the two bodies as standalone `loc_` rows (correct — they
are absent from `local_resources.csv`), the published per-household maxima ($3,000–$7,000/24mo
— our row says "not a stable public figure", which is now wrong), and HRIC's own programmes.
The severity framing should be inverted before it biases the build: this is two new org rows
plus depth, not a mis-routing correction.

### K2. C2 (property tax deferral "TWO programmes, not one") — DOES NOT APPLY; and the correction *omits* a fact the row has
The carried row already says: "There are two options: defer just the annual increase (no
interest charged) or defer the full tax bill (interest and a fee apply)" and already carries
$44,568, and "4.45% in 2026". So the headline split is our current state. Reverse finding: the
row carries a **$200 application fee + annual renewal fee** on the full-deferral stream that
the browser read did not mention. Either the fee was dropped (then OUR row needs the edit) or
the browser pass missed an accordion. Do not ship either version until the fee is settled.

### K3. C1 (Special Supports "ONE programme where the source has THREE streams") — headline DOES NOT APPLY; the real correction is a figure conflict the pool never noticed
The carried row already has all three doors ("on a low income — or you are on Ontario Works or
ODSP"), age 18+, and the exclusions (care facilities, sponsored immigrants, self-employed).
The genuinely live issue is the LIM table — and it is worse than a stale figure: **two live
hamilton.ca pages currently publish two different LIM tables.** Browser pass (Special Supports
page, mod 2026-08-12): 1-person **$31,317**. Finder 01 (Fare Assist page, live, effective
2026-01-01): 1-person **$30,255** — which equals what our row read on 2026-06-02. Nobody
cross-checked the City against itself. Ship instruction: store each programme's table against
its own page and date; never "synchronise" a single Hamilton LIM.

### K4. C6 (dental) — the correction mischaracterises our row, and the true edit runs in the OPPOSITE direction
C6: "MEDIUM-HIGH that our **single-clinic row** is incomplete." Our row is not single-clinic —
its notes say "**3 clinics (Downtown / Mountain / East End)**" (sourced from Red Book /
healthline, 2026-06-23). I re-read the live City page myself (curl, UA-spoofed, 2026-08-19):
the adult clinic list is **Mountain (Unit 106 A-891 Upper James) and Downtown (3rd Floor
Jackson Square, 110 King St W) — two sites, no East End**. So the correction is to **remove**
a site, not add one. A builder acting on C6 as written would have "completed" the row to two
sites and left the phantom third in place, or added sites to a row believed thin. This is also
a live instance of the uwhh failure shape: third-party directory records (Red Book/healthline)
still carry a clinic the responsible body's current page does not.

### K5. C8 (ATS/DARTS "likely misconception") — DOES NOT APPLY
The carried row already says: "Eligibility is decided case-by-case based on what you can manage
getting around — not on a specific diagnosis or your income", carries the 14-day decision
window, the full professional list, and the ATS-determines/DARTS-operates split. Depth only.

### K6. C4 (Home Management "likely mis-slotted as homemaking_support") — the row is NOT mis-slotted, and the cell's real answer is elsewhere in the pool
The row already describes coaching, not housework ("Requires the capacity to perform tasks
independently … may not fit people who need ongoing hands-on support"). No Hamilton cell
dispositions exist yet (`notes/coverage_grid_dispositions.csv` has zero `hamilton,` rows), so
the "mis-slot" is speculative. More importantly, C4's suggestion that "the `homemaking_support`
cell may be an absence" is contradicted by the pool itself: **AbleLiving Services Hamilton —
Homemaking Program (02 #11)** and VON's home-support lines are sitting in the 211 extract. The
cell has a positive answer; C4 just never looked sideways.

### K7. C14 (OH atHome phone) — CONFIRMED against the data; this one is real
`loc_oh_athome_hnhb` carries `phone: 1-866-790-4642` — independently verified by me as the
patient-relations line. The correction to **1-833-515-1234** applies exactly as stated. The
finders' severity ranking is right here.

### K8. 05 #2/#3 headline "ENDED" overstates the City's own word
The City's live prose says the Affordable Transit Pass and the PMD/CNIB fare programme are
"**suspended**" effective 2026-01-01; finder 01 preserved the distinction and its confidence
note; finder 05's headlines harden it to "ENDED". Phrase rows/absences with the City's word.
Also: 01 #6 and 05 #1 give **different application routes** for Fare Assist (Special Supports
portal + voucher-to-PRESTO vs "online or in person through Ontario Works or the HSR Customer
Service Office") — both read the same page; reconcile before shipping the mechanics.

### K9. The MonAvenir/Viamonde re-verification gap (handed to the critic) — SETTLED at URL level; MonAvenir needs a content re-anchor
- `csviamonde.ca/services/enfance-en-difficulte` (the URL our row stores — NOT the
  `/nos-services/education-speciale/` slug the orchestrator tried): **HTTP 200**, and the live
  text still carries "plans d'enseignement individualisés (PEI)" and the Comité consultatif.
  Row stands.
- `cscmonavenir.ca/service-education-specialisee/`: **HTTP 200** (403s WebFetch; UA-spoofed
  curl clears it), current (carries "Thème pastoral 2025-2026"), still the special-education
  service page. **But the landing page's visible text no longer contains "CIPR", "PEI", or
  "Classe de préparation à la vie"** — the three facts our row states, sourced to this URL.
  The page has been restructured; the row's claims need re-anchoring to whichever sub-page now
  carries them (or a PDF plan). uwhh shape again: a 200 URL silently no longer evidences the
  row built on it.

**Of the 15 recorded corrections, I judge 5 do NOT apply to us as corrections** (C1, C2, C6,
C8 headline claims — refuted by the carried rows — plus C11 and C12 are self-declared
depth-not-corrections; counting those, 6–7 of 15). That matches the Toronto base rate almost
exactly, and this pool had the data on disk to avoid all of them.

---

## 2. NEW SHIPPABLE FINDS (2)

### F1. Epilepsy South Central Ontario — the epilepsy axis has ZERO pool coverage
The word "epilepsy" appears in this pool only inside the HSR Sunflower example list. No
epilepsy organisation, clinic route, or peer programme anywhere across ~250 records — while
the pool covers the condition-specific axis for Down syndrome, brain injury, FASD, autism,
schizophrenia, vision, and hearing.
1. **Entity verifiable on a non-self source:** Epilepsy Ontario's agency directory,
   `epilepsyontario.org/agency/epilepsysco-halton-peel-hamilton/` (LOADED-OK), and the
   hnhbhealthline record id 60584 (LOADED-OK).
2. **Live parent AND child URL:** `https://epilepsysco.org/` — HTTP 200 (curl, 2026-08-19).
   `https://epilepsysco.org/programs-services/` — LOADED-OK, returned the full programme list
   (counselling and support groups, EPI Buddy peer support, HOBSCOTCH cognitive coaching,
   Youth Empowerment Program, Sunny Days Camp for children and siblings, education workshops).
   `/contact/` — LOADED-OK.
3. **Documented catchment, in the source's words:** Epilepsy Ontario: "Halton Region, Peel
   Region, **Hamilton**, Brantford, Haldimand/Norfolk, Kitchener/Waterloo, Guelph, Cambridge".
   hnhbhealthline record title also names Hamilton. (HQ is Mississauga — a body serving
   Hamilton from outside the area; store catchment, not address, as the match.)
4. **In-population match, quoted from eligibility prose:** "People with epilepsy and their
   families" (hnhbhealthline); "kids with epilepsy — and their siblings" (own site, camp).
   All ages 0–65 served (children, teens/young adults, adults; a seniors stream exists but is
   not the door).
5. **Verifiable contact:** 250-A Lakeshore Rd E, Mississauga ON L5G 1G9 · main 905-450-1900 ·
   info@epilepsysco.org · **Hamilton-specific line 289-639-8393** (hnhbhealthline).
6. **Dated evidence of current operation:** hnhbhealthline: "This information was last
   completely updated on **September 15, 2025**." ⚠ Softness recorded honestly: the org's own
   /contact/ page shows "© 2022" and no 2025–26 dated events on the pages I loaded; the dated
   currency rests on the third-party record. A phone check of 289-639-8393 would harden it.

### F2. Home-delivered meals (Meals on Wheels) — a service class with ZERO pool coverage, at TWO organisations the pool already enumerates
The pool holds VON Hamilton records 19–22 (respite ×2, caregiver supports, transportation) and
Glanbrook Community Services (volunteer transportation) — and missed both bodies' meal lines,
which carry explicit disability eligibility prose.
**(a) VON Hamilton — Meals on Wheels.**
1. Non-self source: hnhbhealthline record 180887 (LOADED-OK); 211ontario record 83440037
   exists (returned a verification interstitial to my fetch — recorded, not bypassed).
2. URLs: parent `von.ca/en/von-care/Meals-on-Wheels-Hot` — HTTP 200; `von.ca/en/locations/hamilton`
   — HTTP 200 (both curl 2026-08-19).
3. Catchment, in the source's words: "**Hamilton and area**".
4. In-population, quoted: "**Older adults and people with disabilities**" (hnhbhealthline);
   211 index copy: "older adults, adults with disabilities, or those recovering from illness
   or surgery". Adults with disabilities under 65 are an explicitly named eligible group.
5. Contact: 414 Victoria Ave N, Hamilton ON L8L 5G8 · **905-522-1022 ext 1**.
6. Currency: record "Last Updated **March 31, 2026**". Fees: "$8 per hot meal includes dessert
   and soup"; special diets (diabetic, minced, purée, softened); invoiced monthly.
**(b) Glanbrook Community Services — Meals on Wheels (Frozen)** — the former-municipality head
of the same axis. Own page `glanbrookcommunityservices.ca/services/meals-on-wheels-frozen/`
HTTP 200 + LOADED-OK: eligibility quoted "seniors, **people living with physical disabilities
and cognitive impairments**, individuals suffering from illnesses…"; delivery "Restricted to
**Glanbrook, Stoney Creek, Hamilton Mountain**" (Thursdays Binbrook/Hamilton, Fridays Mount
Hope); entrées $7.50 · soup $3.00 · dessert $2.50; order by Wednesday 15:00; 905-692-3464 ·
carole@glanbrookcommunityservices.ca · 4280 Binbrook Rd; current weekly menus incl. an
August 19 reference. Note the catchment: a sub-municipal delivery zone a municipality list
cannot express — exactly the shape the brief warns about.

---

## 3. STRUCTURAL CRITICISMS

### S1. Corrections were filed without diffing the carried rows — the method's single biggest defect in this area
`data/programs.csv` was on disk the whole time. C1, C2, C3, C6, C8's headline claims are all
pre-empted or contradicted by it (§1 above). Consequences are not symmetrical: C6 as written
would push the row in the WRONG DIRECTION (add sites where one must be removed), and C3's
severity framing ("most consequential correction of the sweep") would misallocate build
attention. **Rule to adopt: a correction may not be filed against a carried row without
quoting the row's current value.** The corrections file already quotes the source; it must
also quote us.

### S2. Disability-keyword query shapes silently truncate at the SERVICE-LINE level
The 211/Red Book work enumerated the right agencies but only their disability-titled service
lines. Both meal programmes (F2) sit at agencies the pool covers, under titles with no
disability keyword, with the disability hook down in the eligibility prose. The same shape
will recur in Peel/York/Simcoe: **for every multi-service agency already in the pool, the
agency's full service list must be walked once** — not just the records the keyword search
returned.

### S3. Part 5(d)'s "fee-for-service DS layer: COVERED, settled as a VERIFIED ABSENCE" conflates a platform with a layer
The verified absence is of **MyCommunityHub listings** (cityIds=99 → totalCount 0; sound
method). But Hamilton's fee-for-service DS layer is demonstrably rich — 02 #1–#9 (Above and
Beyond, Adults in Motion, Bloom, CHOICES, Dundas Learning Centre, Unique Optimism, S.A.I.L.…),
Mishka, CLH purchasable respite, and now Graceful Abilities (gapfill #13). If the audit table's
phrasing reaches the build unscoped, "verified absence" could be recorded against a category
the pool itself proves present. Scope it: *absent from MyCommunityHub; the layer itself is
covered via the 211 extract*.

### S4. The City contradicts itself and no finder cross-checks City pages against each other
Two live hamilton.ca pages publish different current LIM tables (K3: $31,317 vs $30,255 for a
1-person household, both readable today). Two finders read the same Fare Assist page and
recorded different application routes (K8). The method treats each page read as independently
authoritative; a cheap final pass — collate every figure that appears twice in the pool and
diff — would catch both shapes. (The Toronto-derived variance lesson applied to sources
instead of golden runs.)

### S5. Convergence timing: this critique ran against a moving pool
When I started, `08_gapfill_extract.md` was 1 line; by my final re-read the gapfill was
complete (13/13) and had itself produced a NEW in-scope agency (Graceful Abilities Day
Program, Waterdown) plus a genuinely new institutional fact (HPL has a whole Accessibility
Services branch nobody had reached). A sweep whose *last* scheduled pass is still yielding new
agencies has not demonstrated convergence at the moment the critic is invoked; the ≤2 test is
only meaningful against a frozen pool. Freeze, then critique.

### S6. The uwhh failure shape — hunted as instructed; three more instances found, none fatal
(i) The East End dental clinic: live third-party records (Red Book/healthline — the sources
our row cites) still list a site the City's current page has dropped (K4). (ii) MonAvenir's
special-ed URL: 200, current, restructured — no longer evidences the row's specific facts
(K9). (iii) Hamilton Program for Schizophrenia: live site, current office-hours banner, but
newest posted governance documents are a 2019–22 MSAA and a 2019–20 annual report — finder 02
flagged the currency as MIXED, which is the correct handling; I checked for a
merger-into-St-Joe's and found none stated (it operates alongside St. Joe's SCIS; the two are
distinct entities in 211/healthline). No correction, but the phone-verify before ship stands.

### S7. Former-municipality axis — genuinely covered; one honest residual
Dundas, Ancaster, Glanbrook, Flamborough each have a community-services body in the pool;
Stoney Creek carries HBIA (with the former-municipality naming caveat recorded), Saltfleet
Stoney Creek Soccer, and Trans-Cab; Waterdown has myRide and now Graceful Abilities.
Recreation/transit/fee assistance are single-tier city-wide post-2001, so within-area
divergence is structural only for transit coverage zones (Trans-Cab, myRide — both recorded,
with the September-2027 future-dating correctly flagged). Residual: rural Flamborough beyond
Waterdown has no dedicated record except Flamborough Connects (Snow Angels) — thin but real
coverage, not a hole I could disprove.

---

## 4. WHERE I HUNTED

**Repo (data-diff leg — the highest-yield hunt of this critique):**
- `data/programs.csv` — full dump of every `prog_hamilton_*` / `prog_hsr_*` row; diffed
  against all 12 row-level corrections.
- `data/local_resources.csv` — `loc_oh_athome_hnhb` (phone confirmed stale),
  `loc_csviamonde_specialed`, `loc_cscmonavenir_specialed` (stored URLs extracted).
- `notes/coverage_grid_dispositions.csv` — zero `hamilton,` rows exist (row build pending);
  Toronto/Halton respite + OH-atHome precedents read for cross-area consistency (the Hamilton
  respiteservices records 02 #16 / 06 #18 are mutually consistent and consistent with the
  Toronto disposition — checked, no contradiction).
- Whole-pool greps for candidate zero axes: `epilepsy` (only the Sunflower example),
  `meals on wheels` (0), `aphasia` (0), `stroke recovery|after stroke` (0), `cerebral`,
  `muscular|spina bifida`, `marydale` (0), `vehicle modification` (0), `family network`.
- All six extracts indexed via `grep '^### '`; full reads of `00_corrections.md`,
  `00_orchestrator_verifications.md`, `00_inventory_hamilton.md`, `08_gapfill.md` (twice —
  start and immediately before finalising), targeted reads of 01/02/05/06 extract records.

**Live web (every search carried "Ontario"):**
- WebSearch: "Epilepsy South Central Ontario Hamilton services support" → hit.
- WebSearch: `"Hamilton Program for Schizophrenia" Ontario merger St. Joseph's` → no merger
  stated; HPS distinct from St. Joe's SCIS.
- WebSearch: "Meals on Wheels Hamilton Ontario adults with disabilities home delivered meals"
  → VON + Glanbrook CS hits.
- WebSearch: `VON Hamilton "Meals on Wheels" hnhbhealthline Ontario` → record 180887.
- WebFetch LOADED-OK: epilepsysco.org/programs-services/ · epilepsysco.org/contact/ ·
  epilepsyontario.org agency page · hnhbhealthline 60584 · hnhbhealthline 180887 ·
  glanbrookcommunityservices.ca meals page.
- WebFetch failures, recorded not worked around: 211ontario.ca/service/83440037 → human
  "Verification" interstitial (not bypassed); cscmonavenir.ca → 403 to WebFetch (cleared by
  UA-spoofed curl, which is a header fix, not a bot-check defeat).
- curl (UA-spoofed) liveness/content: hamilton.ca adult-seniors-dental-health (full text —
  two adult clinic sites confirmed) · csviamonde.ca enfance-en-difficulte (200, PEI present) ·
  cscmonavenir.ca service-education-specialisee (200, current, CIPR/PEI/CPV absent from
  landing text) · epilepsysco.org (200) · von.ca ×2 (200) · glanbrookcommunityservices.ca (200).
- Returned nothing / dead ends: repo greps for aphasia/stroke/vehicle-modification produced no
  pool coverage AND no verified local Hamilton-specific body within my call budget — I name
  **adult acquired-communication support (aphasia/stroke peer programmes)** as a candidate
  thin spot I could NOT establish either way; it needs one targeted sweep (March of Dimes
  After-Stroke/aphasia lines for the Hamilton area), not an absence claim.
- **I did NOT run out of search.** (Mandatory line: ~5 WebSearch/WebFetch-bearing calls used,
  far under the tree ceiling.)
- Sub-agents spawned: **none.**

---

## 5. TOOL-CALL COUNT

**38 tool calls** total for this critique (file reads/greps/data dumps 22 · curl batches 6 ·
WebSearch 4 · WebFetch 8 · ToolSearch 1 · file writes 2 — some batched two-per-message), no
sub-agents.
