# Toronto — onboarding research (Phase A + Phase B preview)

**Date:** 2026-06-03
**Status:** Research complete; awaiting owner sign-off on §6 parameter block before authoring rows.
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
</content>
