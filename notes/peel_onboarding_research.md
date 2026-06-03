# Peel Region — onboarding research (Phase A + Phase B preview)

**Date:** 2026-06-03
**Status:** ✅ POPULATED 2026-06-03 (signed off; Phases A–H complete). See "Population complete" at the bottom for what shipped + the carry-forward re-verify list.
**Source method:** WebSearch orientation (below); every typed URL to be re-verified in-browser (Chrome MCP) at population time per runbook §5 test 2.

---

## Phase A — Geography (the non-coincident region stack for Peel)

Peel is a **two-tier region**. Upper tier = **Region of Peel** (CMSM / Service System
Manager). Lower-tier municipalities = **Mississauga** (city), **Brampton** (city),
**Caledon** (town).

### Service-delivery split (the Peel wrinkle vs Hamilton)
- **Region of Peel delivers:** Ontario Works, child-care subsidy, social housing / RGI
  (Centralized Waiting List + Peel Living), Canada-Ontario Housing Benefit, discretionary
  benefits — **PLUS two things that sat at the *city* in Hamilton:**
  - **TransHelp** — specialized/accessible door-to-door transit, **region-wide** (serves
    Mississauga + Brampton + Caledon). Registration-gated. (Hamilton's analog DARTS was city.)
  - **Affordable Transit Program** — income-based **50% conventional-fare discount**,
    region-wide partnership (Region + all 3 cities), LIM-tested, accepts OW/ODSP/T5007
    receipts. (Hamilton's analog HSR Fare Assist was city.)
  → **Net effect on labor:** the transit programs are authored ONCE at the region and serve
    all three cities. Lower-tier cities are left owning only **conventional fixed-route
    transit** + **recreation**. Lighter per-city sweep than the memory estimated.
- **Lower-tier cities deliver:** conventional fixed-route transit (MiWay = Mississauga;
  Brampton Transit = Brampton; Caledon transit / GO On-Demand = Caledon) and **recreation
  fee assistance** (Mississauga ActiveAssist; Brampton ActiveAssist; Caledon via partner orgs).

### Overlapping service regions (non-coincident; some SPLIT per-city)
| Geography | Peel resolution | Per-city? |
|---|---|---|
| Service System Manager (OW/childcare/housing) | **Region of Peel** | same all 3 |
| **DSO** (adult DD front door, 18+) | **Central West Region (DSOCWR)** — covers Peel + Dufferin + Wellington + Halton + Waterloo. Peel office 5975 Whittle Rd, Suite 250, Mississauga; 1-888-941-1121; operated by Sunbeam Community & Developmental Services | same all 3 |
| **Ontario Health atHome** (home care) | **SPLIT:** Mississauga → **Mississauga Halton**; Brampton + Caledon → **Central West** | **differs** |
| **Children's Treatment Centre** (OT/PT/SLP, autism, dev peds) | **ErinoakKids** — Ont's largest CTC; serves Peel + Halton + Dufferin; locations Brampton + Mississauga (+ Oakville, Orangeville); 905-855-2690 / 1-877-374-6625 | same all 3 |
| **School boards** | **Peel DSB** (Eng public) + **Dufferin-Peel Catholic DSB** (Eng Catholic; under provincial supervision since 2025-06-27 — governance note, not a service change) + **CS Viamonde** (Fr public, region-wide) + **CSC MonAvenir** (Fr Catholic, region-wide) | same all 3 |

### Aliases (neighbourhood / former-village names families self-describe by)
NB: Peel cities were **not** amalgamated into one (unlike Hamilton) — Mississauga/Brampton/
Caledon stay distinct. Aliases here are *intra-city* neighbourhood / former-village names
that must resolve to the right **city** (which then resolves to Region of Peel).
- **Mississauga:** Port Credit, Streetsville, Malton, Cooksville, Clarkson, Meadowvale,
  Erindale, Lakeview, Dixie, Lorne Park, Sheridan, Lisgar, Churchill Meadows (former Toronto Township).
- **Brampton:** Bramalea, Snelgrove, Heart Lake, Springdale, Mount Pleasant, Castlemore,
  Huttonville (former Chinguacousy Township + Toronto Gore).
- **Caledon:** Bolton, Caledon East, Caledon Village, Inglewood, Alton, Palgrave, Cheltenham,
  Mayfield West, Mono Mills (amalgamated 1974 from Albion + Caledon + Chinguacousy townships).

---

## Phase B preview — candidate entities (to classify/verify post-sign-off)

### Kind-1 REGIONAL programs (Region of Peel; serve all 3 cities)
1. **TransHelp** — specialized transit, registration-gated. peelregion.ca/transhelp
2. **Affordable Transit Program** — 50% fare, LIM-tested, OW/ODSP bypass likely.
   peelregion.my.site.com/resident/s/affordable-transit
3. **Peel housing access / subsidy (Centralized Waiting List)** — RGI + special-needs/
   modified-unit stream (Hamilton modeled its analog "Access to Housing" as a local program
   row). peelregion.ca/housing-social-support/housing-subsidy
4. *(verify)* **Peel Renovates** — accessibility reno loan (analog to Hamilton Ontario Renovates).
5. *(verify)* Region discretionary special supports / Special Needs Resourcing (child care).

### Kind-2 (provincial frameworks region-administers — attach as provider, never fork)
- Ontario Works (`prog_ow` exists) — Region of Peel as administrator.
- Child-care subsidy (provincial) — Region of Peel administers.
- Canada-Ontario Housing Benefit (COHB) — region-administered (Hamilton skipped as weak-local).

### Kind-1 CITY programs (per lower-tier city)
- **Mississauga ActiveAssist** — $275/person/yr recreation credit, LICO. mississauga.ca
- **Brampton ActiveAssist** — $275/person, 2-yr enrolment, LICO. brampton.ca
- **Caledon recreation fee assistance** — delivered via partners (Caledon Community Services);
  thinner/less formal → likely thin-where-real or a Kind-3 attachment. caledon.ca

### Kind-3 providers (against six-test bar; region-wide + per-city)
- **DSOCWR** (intake_routing, administers `prog_dso`) — regional.
- **ErinoakKids** (service_provider / CTC) — regional.
- **Passport administering agency for Central West** — VERIFY exact agency (DSO operated by
  Sunbeam; Passport pass-through may be a separate designated agency, e.g. Community Living
  Central West / Brampton-Caledon). The Hamilton analog was Contact Hamilton / passporthn.ca.
- **Community Living Mississauga** (service_provider) — Mississauga.
- **Brampton Caledon Community Living** (service_provider) — Brampton/Caledon.
- **Family Services of Peel** — developmental services / counselling (fspeel.org).
- **Peel Crisis Capacity Network (PCCN)** — adult DD crisis (pccn.ca).
- **Legal:** Mississauga Community Legal Services; Brampton/North Peel community legal clinic.
- Province-wide orgs (ARCH, Autism Ontario, Community Living Ontario) — **reuse as-is**, do
  not re-author.

---

## Open verify-at-population items
- Exact Passport administering agency for Central West / Peel (+ verified phone, own URL).
- Peel Renovates existence + current terms; Caledon recreation subsidy formal structure.
- TransHelp registration → any downstream gate (Peel taxi-scrip equivalent? — likely none).
- Every typed URL parent + child verified in-browser (Chrome MCP), HTTP 200, content match.
- Per-city contact verification (six-test #5) — the long pole, as in Hamilton.

## Sources (orientation; re-verify in-browser at population)
- DSOCWR: https://www.dsocwr.ca/ ; https://www.dsontario.ca/agencies/dso-central-west
- TransHelp: https://peelregion.ca/transhelp
- Affordable Transit: https://peelregion.my.site.com/resident/s/affordable-transit
- ErinoakKids: https://www.erinoakkids.ca/
- OH atHome Mississauga Halton: https://ontariohealthathome.ca/region/mississauga-halton/
- OH atHome Central West: https://ontariohealthathome.ca/region/central-west/
- Peel housing/subsidy: https://peelregion.ca/housing-social-support/housing-subsidy
- Peel child-care subsidy: https://peelregion.ca/services/child-care-subsidy
- Mississauga ActiveAssist: https://www.mississauga.ca/recreation-and-sports/sports-and-activities/assistance-programs/active-assist/
- Brampton ActiveAssist: https://www.brampton.ca/EN/residents/Recreation/Active-Assist
- DPCDSB: https://www.dpcdsb.org/ ; Peel DSB; CS Viamonde; CSC MonAvenir

---

## Population complete (2026-06-03)

**Schema:** no structural change (Peel reuses the v0.13 local schema). Data-only expansion.

### What shipped
- **geography_crosswalk:** +3 rows (Mississauga, Brampton, Caledon) → 4 total. Each is a
  `lower_tier` row whose `upper_tier`/`cmsm` = Region of Peel; per-city differences carried:
  `oh_athome_region` (Mississauga = Mississauga Halton; Brampton/Caledon = Central West),
  aliases, and the bridge sentence in `notes`. (1→4 rows.)
- **programs.csv:** +5 `local_on` rows → 59 total.
  - Regional (serves `Mississauga|Brampton|Caledon`): **TransHelp** (high), **Affordable
    Transit Program** (high), **Housing Subsidy / Centralized Waiting List** (medium).
  - City: **Mississauga ActiveAssist** (medium), **Brampton ActiveAssist** (medium).
- **local_resources.csv:** +10 rows → 40 total. DSOCWR, CWSDS (Passport agency), ErinoakKids,
  Community Living Mississauga, Brampton Caledon Community Living, Family Services of Peel,
  PCCN, Mississauga Community Legal Services, North Peel & Dufferin Community Legal Services,
  Region of Peel Human Services. (8 high / 2 medium.)
- **program_interactions.csv:** +1 (`int_peel_odsp_ow_affordable_transit`, bypass) → 58 total.
- **program_requirement_evidence.csv:** +12 joins → 425 total. All reuse existing
  requirements + evidence types (no new requirement/evidence rows minted — Hamilton's set
  covered Peel: municipal residency, financial eligibility, functional impact, accessibility
  modification + CRA NOA, residency doc, OW/ODSP letters, health-professional letter).
- **build_alpha_context.py:** renderer descriptive strings + compact schema summary updated
  (counts; two-tier bridging instruction added so the bridge survives compact, which drops
  crosswalk `notes`). Contexts rebuilt: compact ~118.5K tokens, full ~164.5K (was ~107K /
  ~147K Hamilton-only). Voice (alpha_system_prompt.md) untouched.

### The Peel wrinkle (vs Hamilton), captured in data
In Peel, **specialized transit (TransHelp) and the income-based fare discount (Affordable
Transit) are REGIONAL**, authored once and serving all three cities — unlike Hamilton where
DARTS/Fare Assist sat at the single-tier city. Lower-tier cities own only conventional
transit + recreation. The home-care boundary **splits Peel** (Mississauga vs Brampton/Caledon).

### Integrity (Phase E exit)
All FK checks pass (administers_programs, programs_involved, join program/req/evidence);
no duplicate IDs; column counts consistent; per-file line endings preserved (crosswalk LF,
others CRLF — no mixing). Every stored URL verified live 2026-06-03.

### Access-method caveats (for the refresh path)
- **peelregion.ca** — usable via Chrome MCP, but a long-poll connection prevents `find` /
  `read_page` from reaching `document_idle` (45s timeout). Use `navigate` + `get_page_text`
  + `javascript_tool` instead. Child URLs do NOT follow obvious patterns (e.g. apply page is
  `/services/transhelp-eligibility`, not `/transhelp/apply`) — extract real hrefs via JS.
- **mississauga.ca / brampton.ca** — BLOCKED by the Chrome MCP domain allowlist
  ("Navigation to this domain is not allowed"). **WebFetch works** for both (unlike
  hamilton.ca, which WAF-blocks WebFetch). Use WebFetch for Peel lower-tier city sites.
- **dsocwr.ca, cwsds.ca, clmiss.ca, bramptoncaledoncl.ca, fspeel.org, pccn.ca, the two legal
  clinics** — all serve WebFetch fine.

### Phase H — freshness + carry-forward re-verify list
All 18 new rows carry `last_verified_date = 2026-06-03`, enrolled in the quarterly +
event-triggered cadence. Outstanding items to re-verify next pass:
- **Mississauga Community Legal Services relocating 2026-07-02** → 1270 Central Parkway W,
  Suite 104. Re-verify address after that date (currently stored: 130 Dundas St E Ste 504).
- **Peel Renovates** (accessibility reno loan, analog to Hamilton's) — NOT added; existence
  not verified this pass. Verify and add if real (would be a regional Kind-1 program).
- **Caledon recreation fee assistance** — delivered via partner orgs (Caledon Community
  Services), not a formal city ActiveAssist. Captured as a note on the Caledon crosswalk row;
  no program row. Verify whether a formal, citable subsidy exists.
- **Family Services of Peel** (medium) — confirm a street/office address (phone verified;
  address not published on the developmental-services page).
- **Region of Peel Human Services** (medium) — confirm the 905-793-9200 attribution to Human
  Services and the public-counter address (10 Peel Centre Dr is the regional HQ).
- **LICO/LIM thresholds** on ActiveAssist (×2) and Affordable Transit — re-verify annually.
- **DPCDSB** under provincial supervision since 2025-06-27 (governance only; no service
  change) — watch for any service-delivery impact.
- **CWSDS Passport-agency role** — corroborated via passportfunding.ca + peel.cioc.ca, but
  the org's own homepage doesn't state it explicitly; re-confirm on a Programs sub-page.
</content>
</invoke>
