# Hamilton — the orchestrator's own six-test verifications

These are the two bodies the City of Hamilton publishes as **named intake doors for the Housing
Emergency Fund** (see `00_corrections.md` §C3) and which are **not in the carried inventory**. The
finding that named them came from a City page, so verifying the bodies themselves was the
orchestrator's job rather than a finder's. Verified 2026-08-19.

Both clear the six-test bar. The disability hook for each is unusual and worth stating explicitly:
**it does not come from the organisation's own site — it comes from the City naming that organisation
as the route by which an ODSP recipient (or an Indigenous resident) accesses a municipal benefit.**
That is a legitimate in-population match under test 4 because it is stated by a source, not inferred
from a name; but the source is the City, not the agency, and any row must cite it that way.

---

### Hamilton Housing Help Centre — SHIP (kind: intake_routing)
- **Test 1, independently verifiable:** yes — named on hamilton.ca's Housing Emergency Fund page as
  the intake channel for "Low-income and ODSP recipients".
- **Test 2, URLs:** `https://housinghelpcentre.ca/` — LOADED-OK.
  `https://www.hamilton.ca/people-programs/housing-shelter/housing-supports/housing-emergency-fund`
  — LOADED-OK (the page that names it).
- **Test 3, catchment:** "Hamilton, Ontario" / "Hamilton & Area" on its own site.
  ⚠ **Cross-area fact:** its navigation carries an external link to **Halton Housing Help** — the same
  operator appears to run the Halton service. **Flag for the Halton area file**; not chased here.
- **Test 4, in-population match:** ⚠ **NO-DISABILITY-ELIGIBILITY-PROSE on the organisation's own
  site.** The hook is the City's: hamilton.ca routes **"Low-income and ODSP recipients"** here for the
  Housing Emergency Fund. Quote the City, not the agency.
- **Test 5, contact:** **119 Main Street East, Hamilton ON L8N 3Z3 · (905) 526-8100 ·
  info@housinghelpcentre.ca**.
- **Test 6, currency:** live site; Privacy Policy dated **2025**; the City's HEF page naming it is
  current. Soft but sufficient. (Logo carries a 2018 mark — brand age, not content age.)
- **Services published:** Tenant Support · Landlord Support · **Financial Assistance Programs** ·
  **Utility Arrears Support** · **Ontario Electricity Support** · Bed Bug Portal · Rental Listings ·
  Newcomer to Hamilton · Virtual Centre.
- **Why it matters:** our entire population is ODSP. Sending a Hamilton ODSP family to the City for
  the Housing Emergency Fund sends them to the wrong organisation. This is the single most
  consequential uncarried body found in the municipal layer.

---

### Hamilton Regional Indian Centre (HRIC) — SHIP (kind: service_provider + intake_routing)
- **Test 1, independently verifiable:** yes — named on hamilton.ca's Housing Emergency Fund page as
  the intake channel for "Indigenous community members"; independently present in the HPL Red Book
  (finder 02 recorded two of its programmes).
- **Test 2, URLs:** `https://hric.ca/` — LOADED-OK. The City's HEF page — LOADED-OK.
- **Test 3, catchment:** Hamilton region; the site's framing is *"Providing Urban Indigenous People
  with the tools to achieve a balanced holistic lifestyle"*. A precise geographic catchment is **not
  published** — record that limitation rather than inventing one.
- **Test 4, in-population match:** two routes, both sourced.
  (a) The City routes Indigenous residents here for the Housing Emergency Fund.
  (b) Finder 02 recovered two disability-relevant programmes from the Red Book: an **FASD and
  Nutrition Program** and an **Indigenous Community Mental Health Program** — FASD maps directly to
  our diagnosis set, and the mental-health programme needs its eligibility prose read before it
  ships.
  The org's own site describes serving "marginalized and at-risk youth (12-25) and families" —
  **that is not a disability hook**; do not use it as one.
- **Test 5, contact:** **34 Ottawa St N, Hamilton ON L8H 3Y7 · (905) 548-9593 · fax (905) 545-4077**.
- **Test 6, currency:** site copyright **"© All Rights Reserved @ Hamilton Regional Indian Centre
  2026"**; organisation founded 1972.
- **Named programmes on its own site:** Youth and Employment Program (Provincial Youth Outreach
  Worker, **ages 12–25**) · **Urban Indigenous Homeward Bound** · Children Youth and Families
  Department · Health and Wellness · cultural capacity training.
- **Why it matters:** this closes the assigned Indigenous axis at the municipal-delivery level. HRIC
  is not a parallel community service that happens to exist — the City has made it a **formal
  delivery channel for a municipal benefit**, which is a stronger fact than a directory listing.

---

## Method note
Both were reached by direct fetch after a City page named them; neither needed search. The general
shape is the modality-04 pattern (provincial/municipal programme → local delivery agent) applied to a
*municipal* programme, and it produced two bodies that six modalities' worth of directory and
snowball work had not surfaced by the time this was written. **When a government page names an
organisation as a route, verify the organisation — the naming is itself the evidence of catchment and
population that a directory record usually lacks.**
