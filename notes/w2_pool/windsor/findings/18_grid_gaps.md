# Windsor — grid gaps closed by the orchestrator (2026-09-14)

The worklist (`scripts/w1_grid_worklist.py --w2`) matched 27 of 30 cells to verified rows and
named three real gaps. One was a heuristic miss; two were checked first-party here.

### RGI additional bedroom on disability grounds — Central Housing Registry Windsor Essex County (CHR-WEC)
- **What it is:** An extra bedroom in rent-geared-to-income housing, granted on request where a
  household member's disability or medical condition needs it — not automatic, verification
  required.
- **Who runs it:** CHR-WEC (the City of Windsor's delegated centralized waitlist), and the housing
  provider for tenants already housed. Tier: municipal service manager (Kind 2).
- **Which municipality/municipalities:** all nine — the Registry's catchment is "Windsor Essex
  County" and it is the City's designated system (Pelee by designation).
- **Catchment:** CHR-WEC: "Providing co-ordinated access to social housing in our communities" —
  Windsor and Essex County; a designated service-manager system.
- **Disability hook (verbatim, Windsor Essex RGI Verification Guidelines 2020 V2.0 §3):**
  "Eligibility for an additional bedroom is not automatically assigned and must meet the criteria
  set out below. The household must make a request for an additional bedroom and provide
  verification to support the request. Eligibility for an additional bedroom may be approved if
  any one of the following criteria applies: (a) one of the spouses requires a separate bedroom
  because of a verified disability or medical condition or; (b) the room is required to store
  equipment required by a member of the household because of verified disability or medical
  condition or; (c) the bedroom is required to accommodate an individual who is not a member of
  the household and who provides a member of the household with support services that are
  required because of the member's disability or medical condition". And §3(h): approval "by the
  Central Housing Registry-Windsor Essex County for a household that has applied to be on the
  centralized wait list or has been placed on the centralized wait list or by the housing
  provider for households in receipt of" RGI.
- **The modified-unit question on the application (RGI and PII Market-to-RGI Application,
  2026-07-28):** "Do you or any household members have any physical challenges to the extent a
  partial or fully modified unit is required? □ Yes □ No If 'Yes' please specify. (Documentation
  may be required) Do you require support services to live independently?"
- **Ages:** not age-gated.
- **Cost / value:** no fee; the value is the unit size the household is placed for.
- **How to apply:** make the request to CHR-WEC when applying or while on the waitlist (2470
  Dougall Avenue, Unit 6, Windsor N8X 1T2; 519-254-6994; chrwec@wechc.com; county office 35
  Victoria Ave, Essex), or to the housing provider once housed; verification (a medical letter)
  required.
- **URLs:** `chrwec.com/forms/FINAL_2020_RGI_Verification_Guidelines.pdf` LOADED-OK (16 pages,
  §3 at page 10) · `chrwec.com/forms/RGI-and-PII-Market-to-RGI-Application_2026-07-28.pdf`
  LOADED-OK · `chrwec.com/how-do-i-apply.php` LOADED-OK.
- **Contact:** as above (guidelines cover page).
- **Currency evidence:** the application form is dated 2026-07-28; the guidelines are "2020
  V2.0" — a local standard under the Housing Services Act, 2011 (the Act devolved the old
  prescriptive SHRA list to each service manager, so a 2020 local standard is the in-force rule
  until CHR-WEC replaces it; legal currency checked, not only link currency).
- **Confidence:** high.
- **Modality + provenance:** grid gap check, orchestrator, 2026-09-14; read from the PDFs.
- **Already carried?** No (`grep -i "additional bedroom" data/programs.csv` → Ottawa, London,
  Durham rows only; none for Windsor).

### Homemaking support — VERIFIED ABSENCE at the municipal-programme grain, with the route
- **Grain:** the City of Windsor's own site, full sitemap enumerated (2,496 URLs, Phase A):
  zero pages for "homemaker", "nurses services", "home support" or "personal support" — the
  City publishes no Homemakers and Nurses Services programme (the class Toronto, York, Ottawa
  and Waterloo carry as municipal rows). The County of Essex has no human-services department.
- **This is "no municipal programme keyed to disability", NOT "no help":** homemaking for a
  person with a disability in Windsor-Essex is delivered through **Ontario Health atHome — Erie
  St. Clair** (personal support and homemaking as part of home care, 519-748-2222 provincial
  intake 1-833-515-1234) — register W178/W204, authored this wave with `oh_athome_region` — and,
  for infrequent personal care, **ALSO's Low Acuity Services** (`alsogroup.org/low-acuity-services/`
  LOADED-OK: "low acuity service for seniors and people with disabilities in Windsor Essex.
  This support is infrequent (less than daily) and typically encompasses safe shower
  assistance") — register W051/W088.
- **Method:** sitemap enumeration + `wp-json` search on the three community-support operators
  (CSC: no page; VON: no REST; ALSO: the low-acuity page) + the atHome services list.
- **Disposition:** verified-absence (municipal programme) → routes to atHome ESC and ALSO.
