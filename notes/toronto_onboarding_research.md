# Toronto — onboarding research (Phase A + Phase B preview)

**Date:** 2026-06-03
**Status:** ✅ POPULATED 2026-06-03 (signed off; Phases A–H complete). Shipped: 1 crosswalk row,
**10 programs**, 20 providers, 4 interactions, 22 joins — 0 new requirements/evidence minted.
**TRIM 2026-06-03:** Rent Bank, Emergency Energy Fund, and Hardship Fund were removed as
standalone program rows (generic low-income, no disability hook — see the disability-relevance
scope rule). Their routing value is retained inside int_toronto_assistance_status_routes_emergency_help
(steer an ODSP household to the Housing Stabilization Fund, not these). TPH Free Dental kept
(DD dental-access relevance).
Discovery used a 5-agent multi-silo fan-out + independent completeness cross-check. Freshness
flags are in the VERIFIED CANDIDATE INVENTORY section below.
**Structure:** SINGLE-TIER (the City of Toronto is its own service manager and delivers
everything) → **ONE crosswalk row**. Bigger content footprint than Hamilton (~1.5–2×).

## Phase A — geography
- **Service-delivery structure:** single-tier. City of Toronto delivers OW, child care,
  social housing/RGI, transit (TTC + Wheel-Trans), and recreation — all at one level.
- **DSO:** **DSO Toronto Region**, operated by **Surrey Place** (16+, supports at 18). Toronto-wide.
- **CTC:** **Holland Bloorview Kids Rehabilitation Hospital** (Canada's largest kids' rehab;
  150 Kilgour Rd; EKO/OACRS member).
- **Ontario Health atHome (home care): SUBDIVIDES across Toronto** — Toronto Central (old City
  of Toronto + East York), Central (North York), Central East (Scarborough), with Etobicoke
  split between Mississauga Halton (south) and Central West (north). Single crosswalk row will
  carry a multi-value `oh_athome_region` + a note that it subdivides by former municipality.
- **School boards:** TDSB (Eng public), TCDSB (Eng Catholic), CS Viamonde (Fr public),
  CSC MonAvenir (Fr Catholic).
- **Aliases (former municipalities amalgamated 1998 + neighbourhoods):** North York,
  Scarborough, Etobicoke, York, East York, old City of Toronto; plus neighbourhoods
  (e.g. Don Mills, Leaside, Rexdale, Agincourt, Weston). All resolve to Toronto.

## Phase B preview — candidates
### Kind-1 programs (Toronto delivers everything)
- **Fair Pass Transit Discount Program** — 36% off TTC single fares / 21% off monthly pass;
  OW/ODSP, child-care-subsidy, RGI-waitlist, low-income 20–64. Income-based w/ OW/ODSP bypass.
  (Analog of Hamilton Fare Assist / Peel Affordable Transit.) Apply: Human Services Integration
  Office 416-338-8888. Fare-capping change Sept 2026.
- **Welcome Policy** — City recreation fee subsidy (per-person annual credit).
- **Wheel-Trans** — TTC specialized/accessible transit; functional eligibility (analog DARTS/TransHelp).
- **Access to Housing (MyAccesstoHousingTO)** — RGI centralized waitlist (analog Hamilton Access to Housing / Peel Housing Subsidy).
- **Hardship Fund** — discretionary health-related benefit for low-income non-OW/ODSP (analog Hamilton Special Supports).
- (verify) Toronto Rent Bank; child-care fee subsidy (Kind-2 attach).
### Kind-3 providers
- DSO Toronto Region / **Surrey Place** (intake_routing + major DD/autism clinical provider;
  also the Toronto **Passport agency** — verify).
- **Holland Bloorview** (CTC).
- **Community Living Toronto** (anchor DD provider — large).
- **Reena**, **Kerry's Place Autism Services**, **Geneva Centre for Autism** (DD/autism providers; verify catchment).
- Legal: a Toronto ODSP-focused community legal clinic or two (many exist — e.g. Don Valley CLS,
  Scarborough CLS, West Toronto CLS); plus province-wide ARCH (reuse).
- Province-wide reuse: ARCH, Autism Ontario, Community Living Ontario (do not re-author).

## Open verify-at-population
- Access method probe: toronto.ca (Chrome MCP vs WebFetch?), surreyplace.ca, hollandbloorview.ca, etc.
- Exact Passport agency for Toronto Region (Surrey Place?) + verified phone/URL.
- atHome subdivision specifics; Welcome Policy current credit value; Fair Pass post-Sept-2026 terms.
- Every typed URL parent + child verified; per-provider contact (six-test #5, the long pole).

---

## VERIFIED CANDIDATE INVENTORY (post 5-agent fan-out + independent cross-check, 2026-06-03)

**Access method (probe result):** WebFetch works cleanly for `toronto.ca` and `ttc.ca` and all
provider/clinic sites — **no Chrome MCP needed**. 211 pages are bot-walled (use search index).
Watch legacy `toronto.ca` paths that 404 (housing moved to `/housing-shelter/`).

**Corrections the fan-out caught (would have been errors):**
- **Passport admin for Toronto Region = Family Service Toronto** (NOT Surrey Place). Surrey Place
  runs DSO intake + clinical services; FST runs Passport + Options.
- **Griffin Centre → merged into Lumenus** (Griffin Community Support Network, the DD crisis
  network). NOT LOFT. Legacy griffin-centre.org has a TLS error — use lumenus.ca.
- **Toronto Renovates (home repair/accessibility reno) = DISCONTINUED** (provincial funding
  lapsed). Do NOT model as live. This is the one home-modification gap; note it.
- **Home care subdivides 4 ways** by former municipality: Toronto Central (old Toronto/York/
  East York), Central (North York), Central East (Scarborough), Mississauga Halton (S. Etobicoke).
  Etobicoke north/south split is the messiest fact — one more verification at populate.
- **OW/ODSP gating split (structural):** on-assistance → Housing Stabilization Fund + caseworker
  discretionary benefits; NOT on assistance → Rent Bank, Emergency Energy Fund, Hardship Fund.
  Our care receiver is typically on ODSP (→ HSF side); the caregiver often not (→ Rent Bank/
  Hardship side). Both sides matter for a household; capture the gate as eligibility + interaction.

### PROGRAMS proposed for authoring (Kind-1 / gateway = local rows)
1. **Fair Pass Transit Discount** — Kind 1, City (HSIO). <75% LIM-AT; **OW/ODSP bypass**. HIGH.
   toronto.ca/transitdiscount; 416-338-8888.
2. **TTC Support Person Assistance Card** — Kind 1 (TTC). Free companion fare; health-prof
   certification; no income test. HIGH. (Very population-relevant: caregiver rides free.)
3. **Wheel-Trans** — model as Kind-1 direct_service (functional transit eligibility, like
   DARTS/TransHelp). HIGH. ttc.ca/wheel-trans; 416-393-4111.
4. **Welcome Policy (Recreation Fee Subsidy)** — Kind 1, City Rec. LIM-AT; **OW/ODSP bypass**;
   $683 youth ≤24 / $314 adult 25+. HIGH.
5. **Adapted & Inclusive Recreation Services (AIS)** — Kind 1 thin (disability gate, no $;
   pairs with Welcome Policy). MEDIUM. 416-395-6128.
6. **Access to Housing / RGI (MyAccesstoHousingTO)** — Kind 2 framework modeled as a local
   program row (service_eligibility_gateway), like Hamilton/Peel. MEDIUM.
7. **Housing Stabilization Fund (HSF)** — Kind 1 discretionary; **REQUIRES OW/ODSP** (the
   ODSP-household arrears/setup fund). HIGH-relevance.
8. **Toronto Rent Bank** — Kind 1 (via Neighbourhood Information Post); **EXCLUDES OW/ODSP**
   (caregiver-not-on-assistance path). MEDIUM.
9. **Emergency Energy Fund** — Kind 1 thin (via NIP); excludes OW/ODSP. 647-727-8988.
10. **Property Tax / Water / Solid Waste Relief** — Kind 1, low-income seniors AND persons with
    disabilities; **ODSP/CPP-D satisfies disability gate**; income ≤$62k. HIGH (disabled
    homeowner). Analog of Hamilton Property Tax Deferral.
11. **Hardship Fund** — Kind 1; **EXCLUDES OW/ODSP** (caregiver path); covers dental/devices/
    meds/eyeglasses. MEDIUM. 416-338-8888 #3.
12. **Toronto Public Health Free Dental** — Kind 1 municipal public-health; low-income. MEDIUM. 416-338-7600.
- **COHB** (Canada-Ontario Housing Benefit) — Kind 2 portable rent benefit, City intake.
  JUDGMENT CALL: Hamilton skipped its equivalent → lean SKIP (note), or include thin.
- **EXCLUDE:** Toronto Renovates (discontinued), Supportive Housing (homelessness-gated),
  Rent Reduction (not need/disability-based), and the provincial OW/ODSP discretionary benefits
  bundle (special diet, medical supplies, guide dog, etc. — provincial, captured via the OW
  administrator row + notes, NOT forked as municipal rows).

### PROVIDERS — anchors (full depth) vs tail (named path)
**DD anchors (ship full):** DSO Toronto Region/Surrey Place (intake, prog_dso); Family Service
Toronto (program_administrator, prog_passport_baseline|full + Options); Surrey Place (clinical,
HIGH, ⚠OPSEU strike since 2026-05-25); Community Living Toronto (CL Ontario member); Holland
Bloorview (CTC); Geneva Centre for Autism; Kerry's Place Autism Services (Toronto office); Reena
(complex/dual dx); Lumenus/Griffin Community Support Network (DD crisis intake, MEDIUM-HIGH);
Vita Community Living (dual dx residential).
**Legal anchors (advocacy_legal, catchment-locked):** Neighbourhood Legal Services (downtown E),
West Toronto CLS (west), Scarborough CLS (Scarborough), Willowdale CLS (North York). GAPS:
Etobicoke + West Scarborough not covered — flag, add Etobicoke clinic in follow-up.
**Admin:** City of Toronto — Toronto Employment & Social Services / Human Services
(program_administrator, prog_ow + child-care subsidy + COHB intake).
**High-value tail to include (six-test HIGH, scarce):** Mary Centre (aging-caregiver
residential), New Visions Toronto (complex physical+DD), Extend-A-Family Toronto (family support).
**Defer with named discovery path:** Corbrook, L'Arche Toronto, Karis (Waterloo HQ), WoodGreen.
Path: torontoservicedirectory.ca, dsontario.ca/funded-services, Surrey Place residential page.
**Reuse (do NOT re-author):** ARCH, Autism Ontario, Community Living Ontario (provincial_on).
NOTE: Toronto's DSO/Passport/CTC are SEPARATE from Peel's (Surrey Place / FST / Holland
Bloorview), so the §2.11 reuse rule does NOT apply between Peel and Toronto.

### Depth (interactions) to model
- Fair Pass: OW/ODSP income-test **bypass**.
- Welcome Policy: OW/ODSP income-test **bypass**.
- Property Tax Relief: ODSP/CPP-D **evidence_reuse** for the disability gate (income test remains).
- HSF requires OW/ODSP (eligibility gate) — and the HSF↔Rent-Bank / caseworker↔Hardship-Fund
  OW/ODSP **routing split** captured as an interaction/notes so the model routes the household right.
- Wheel-Trans + Support Person Card: functional / health-professional certification (req + evidence).

### Freshness flags (Phase H)
Surrey Place OPSEU strike (active 2026-05-25); Fair Pass 2026 re-application cycle + Sept-2026
fare-capping; Welcome Policy annual $ values + LIM-AT thresholds; Toronto Renovates discontinued
(re-confirm); Etobicoke home-care north/south split needs one more verification.

### Scale (vs prior areas)
~12 programs + ~18 providers + 1 crosswalk + ~4 interactions + ~20-25 joins. The biggest area
(consistent with the ~1.5–2× Hamilton estimate). Mostly reuses existing requirements/evidence.
</content>
