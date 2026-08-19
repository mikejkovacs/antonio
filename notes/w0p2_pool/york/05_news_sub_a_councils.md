# York Region — Finder 05 Sub-Agent A — Council agendas / staff reports / committee minutes / budgets
## Nine LOWER-TIER municipalities only
Status: IN PROGRESS (stub written early per host-sleep protocol)
Started 2026-08-19.

Scope: Vaughan, Markham, Richmond Hill, Newmarket, Aurora, King Township, Whitchurch-Stouffville, East Gwillimbury, Georgina.

(findings appended below as they are confirmed)

---
## RAW VERIFICATION LOG (live pages, appended as fetched — 2026-08-19)

### Richmond Hill Fee Assistance Program — LOADED-OK
URL: https://www.richmondhill.ca/en/learn-more/Fee-Assistance.aspx (WebFetch LOADED-OK)
- "$200 for each family member" per year — MATCHES Antonio.
- LICO table verbatim: 1p $29,380 / 2p $36,576 / 3p $44,966 / 4p $54,594 / 5p $61,380 / 6p $69,834 / 7p $77,750 / +$7,916 each additional. MATCHES Antonio's two quoted figures. Page dates them "as of June 30, 2023" — NOT refreshed since.
- NEW (not in Antonio): stacking rule — "Not receiving funding from another source OR are receiving funding from York Region PLAY and require assistance with top-up."
- NEW: "The funds must be used by December 31 within the approved year"; "A new application must be submitted every year."
- NEW contact: feeassistance@richmondhill.ca / 905-771-8800.

### Newmarket CARE — LOADED-OK
URL: https://www.newmarket.ca/recreation-parks/fee-assistance-programs (WebFetch LOADED-OK)
- Name on page: "CARE (Creating Accessible Recreation for Everyone)". Antonio says "Create Accessible Recreation for Everyone" — NAME CORRECTION (Creating, not Create).
- Value verbatim: "up to a maximum of 50 per cent off program/membership registration each calendar year". NO $250 cap stated for CARE.
- Antonio's row asserts "maximum ~$250 per person per year" for CARE — the page attributes $250 to YORK REGION PLAY, a DIFFERENT program listed on the same page. CONFLATION ERROR candidate.
- Antonio's row contact "905-953-5301 / ctjs@newmarket.ca" is on the page as the CANADIAN TIRE JUMPSTART – Newmarket Chapter contact, not CARE. CONTACT MISATTRIBUTION candidate.
- Apply route now: townofnewmarket.typeform.com (Antonio's action_url is the 2023 PDF `care-applicationform2023`).
- Docs required: CRA Notice of Assessment (T451) 18+; CCB or GST/HST Credit Notice for families with children.

### Aurora F.A.I.R. Access — LOADED-OK
URL: https://www.aurora.ca/recreation-arts-and-culture/recreation-programs-and-drop-in-activities/fair-access/ (WebFetch LOADED-OK)
- "$250 per person per calendar year" — MATCHES Antonio.
- Eligibility verbatim: "L.I.M. (Low Income Measure) as per Statistics Canada" — MATCHES.
- NEW 2026 LIM table (Antonio carries none): 1p $30,255 / 2p $42,787 / 3p $52,403 / 4p $60,510 / 5p $67,652 / up to 10p $95,675.
- "currently full for 2026" with waitlist — Antonio's caveat still CURRENT (dated evidence, 2026).
- NEW contact: fairaccess@aurora.ca / 365-500-3159. Approval "2 to 4 weeks".

### King Township CAP — LOADED-OK
URL: https://www.enrichking.ca/cap (WebFetch LOADED-OK)
- Verbatim: "The total subsidy amount available per person is up to a maximum of $300 during a 12 month period".
- Antonio's row has typical_annual_value_high = 600 and prose "$300 per activity and a child's annual maximum can reach $600 (subject to Chapter discretion)". The word "Chapter" + the $300/$600 pair are the CANADIAN TIRE JUMPSTART figures seen on Newmarket's page. The authoritative King CAP page states $300 only. VALUE OVERSTATEMENT candidate → high should be 300.
- No income threshold published (MATCHES Antonio's "medium" caveat).
- Contact 905-833-5321 / 1-800-688-5013 confirmed.
- Note: page also carries a separate King Community Grant Program, deadline November 1, 2026.

### East Gwillimbury FAIR EG — **STORED URL IS DEAD (404)** — HIGH-VALUE CORRECTION
- Antonio's `overview_url` = `eligibility_url` = `apply_url` = https://www.eastgwillimbury.ca/en/living-in-eg/fee-assistance-program.aspx
- WebFetch: **404**. curl with a real Chrome UA + `-L`: **404**. Three URL variants also 404 (`fee-assistance-programs.aspx`, `things-to-do/fee-assistance-program.aspx`, `living-in-eg/fair-eg.aspx`).
- NOT a bot-block: `https://www.eastgwillimbury.ca/` returns **200** to the same curl call (redirects to /en/index.aspx), so the host answers this client fine.
- ABSENCE METHOD (named): (a) fetched `https://www.eastgwillimbury.ca/sitemap.xml` — **284 URLs**, keyword-grepped for fee/fair/subsid/assist/accessib/inclus/special — **NO fee-assistance URL present**; (b) 4 direct URL probes, all 404 under a browser UA; (c) Wayback CDX.
- Wayback CDX (`http://web.archive.org/cdx/search/cdx?url=www.eastgwillimbury.ca/en/living-in-eg/fee-assistance-program.aspx&output=json&from=2025`) returns:
  `20250421 200 · 20250811 200 · 20250812 200 · 20251107 200 · 20251224 **301** · 20260210 200`
  → the page was **live and 200 as recently as 2026-02-10**, and 404s now (2026-08-19). Disappearance is between 2026-02 and 2026-08.
- **The Town's own live navigation still links to the dead page**: `https://www.eastgwillimbury.ca/en/living-in-eg/activities_and_recreation.aspx` (LOADED-OK) carries link text "Fee Assistance Programs" → `/en/living-in-eg/fee-assistance-program.aspx` with the blurb "Learn more about the fee assistance programs the Town offers for residents of East Gwillimbury."
- **INTERPRETATION: this is a BROKEN TOWN LINK, not (yet) proof the program ended.** The live site still advertises the program; only the destination page is gone. Antonio must repoint or flag. Do NOT record FAIR EG as terminated on this evidence alone.

### **NEW ROW CANDIDATE — East Gwillimbury Snow Removal Financial Assistance Program**
- What it is: a $150 grant reimbursing a resident's own snow-removal contractor cost.
- Who runs it: Town of East Gwillimbury (lower tier).
- Catchment (source's words): applicants must "occupy the property on which the application is made" in East Gwillimbury; "Only one application per municipal address will be approved."
- **DISABILITY HOOK — QUOTED ELIGIBILITY PROSE**: *"Be 65 years of age or older at the date of application **or be an applicant with a permanent physical disability**."* — a true disjunctive disability branch with **no age floor**, so in-population (0–65) qualifies via the disability limb.
- Ages: no minimum on the disability limb; the 65+ limb is the seniors-only alternative.
- Cost/value: "$150 financial grant"; "75 grants are available" for the 2025/2026 winter season (allocated/capped, not entitlement).
- Other criteria (quoted): "Not have claimed a credit on any other property for the same winter season."; "Not live in a condominium dwelling whereby all snow removal is the direct responsibility of the condominium corporation."
- Apply: in person at Civic Centre (19000 Leslie St), Sports Complex (1914B Mount Albert Rd), or Health and Active Living Plaza (160 Jim Mortson Dr). Docs: application form, **proof of age or disability**, proof of payment to service provider, proof of residence. Payment "within four to six weeks".
- Contact: 905-478-4282 (from the same page).
- URL: https://www.eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx — **LOADED-OK**
- Currency: page names the **2025/2026 winter season** → dated, current.
- Confidence: HIGH — explicit quoted disability eligibility, dollar figure, cap, and contact all on one live municipal page.
- Antonio gap check: `data/programs.csv` has snow/windrow rows for **Hamilton, Oakville, Burlington, Milton only** — **no York Region snow program at all**. Genuine new row.
- How found: sitemap.xml enumeration of eastgwillimbury.ca (284 URLs) while hunting the dead FAIR EG page.

### **NEW ROW CANDIDATE — Town of Aurora Windrow Removal Pilot Program**
- What it is: Town clears the snow windrow at the end of the driveway for households who cannot.
- Who runs it: Town of Aurora (Operational Services / winter maintenance), lower tier.
- Catchment: Town of Aurora households ("per household", "the subject property"), in-person registration at Aurora facilities.
- **DISABILITY HOOK — QUOTED ELIGIBILITY PROSE**: the under-65 stream requires that *"all occupants of the address over the age of 16 are unable to remove snow"*, evidenced by *"provincial disability permit or doctor's note on letterhead"*. The 65+ stream is the separate seniors limb (*"all occupants of the household must be over 65 years of age and have no other able-bodied occupants residing at the subject property"*).
- Ages: the disability stream is explicitly UNDER 65 → squarely in-population.
- Cost: *"$200 non-refundable fee per household"* for 2025/2026 — **but** "Residents enrolled in approved income support programs qualify for full fee exemption with proof" (an income-support/ODSP-style waiver; exact program list to confirm).
- Apply: in-person only, Aurora Family Leisure Complex / Aurora Recreation Complex / Aurora Town Square, application window Oct 2 – Nov 1 2025; season Dec 1 2025 – Apr 1 2026. "Applications for the 2025/26 windrow program are now closed."
- Contact: windrows@aurora.ca / 905-727-3123 (same page).
- URL: https://www.aurora.ca/town-services/roads-and-traffic/winter-maintenance/windrow-removal-pilot-program/ — **LOADED-OK**
- Currency: 2025/2026 season dates on page → current. Council/news corroboration: aurora.ca news post `town-of-aurora-extends-windrow-removal-pilot-program-for-seniors-and-residents-with-disabilities` (in sitemap) = a council-level EXTENSION decision.
- Confidence: HIGH.
- Antonio gap check: no York windrow row exists. New row.
- How found: aurora.ca/sitemap.xml (793 URLs) keyword grep.

### Whitchurch-Stouffville — has NO town-run recreation fee subsidy (evidence-backed)
- URL: https://www.townofws.ca/town-hall/accessibility/financial-assistance/ — **LOADED-OK**. It is a REFERRAL DIRECTORY, not a town program: it points to *"York Region offers a variety of recreation subsidies for recreation programs, day camps and overnight camps for families that qualify"* (→ york.ca/support/financial-assistance/recreation-subsidies) and to Canadian Tire Jumpstart. No town dollar figure, no town eligibility test.
- Contact on page: customer.service@townofws.ca / 905-640-1900.
- ABSENCE METHOD: townofws.ca/sitemap.xml enumerated (**492 URLs**) and keyword-grepped (fee/assist/subsid/inclusi/adapt/special/access/financial) — the ONLY financial-assistance page is the referral page above. So WS residents are routed to the REGIONAL subsidy Antonio already carries (`prog_york_play`), which is the correct answer, not a missing row.

### **NEW ROW CANDIDATE — Town of Newmarket Inclusion and Support Services**
- What it is: an Inclusion Facilitator assigned to support a person with a disability inside regular Town recreation programs, plus separate adapted programs.
- Who runs it: Town of Newmarket, Recreation & Culture — Inclusion Services (lower tier).
- Catchment: Town of Newmarket recreation programs.
- **DISABILITY HOOK — QUOTED**: the service is for *"people with disabilities through inclusive and adapted programs."*
- Ages: children, youth and adults (no upper cut stated) → in-population.
- Cost: Inclusion Facilitator support is *"Offered at no additional cost to the family (program fees still apply)"*. Adapted programs charge normal program fees. Page states financial assistance is available "through York Region and Town's Care Fund" — i.e. it STACKS with CARE and with regional PLAY.
- Program design (quoted): *"Smaller group sizes, Smaller staff to participant ratios (1:3), Specialized adapted programming, An overall more sensory aware recreation environment"*.
- How to apply: contact at least two weeks before the program starts; complete the "All About Me" (Inclusion Intake Form).
- Contact: inclusion@newmarket.ca / 905-953-5300 ext. 2821; recreation line 905-895-5193 (all from the same page).
- URL: https://www.newmarket.ca/recreation-parks/programs-camps/inclusion-support-services — **LOADED-OK**
- Confidence: HIGH — explicit disability eligibility prose, cost rule, intake mechanism, contact.
- How found: newmarket.ca/sitemap.xml (987 URLs) keyword grep.
- NB this page independently corroborates that CARE is a **Town "Care Fund"** and that the correct CARE contact channel is Recreation/Inclusion, not the Jumpstart Chapter line Antonio currently records.

### LEAD (weak evidence) — Whitchurch-Stouffville "Play Buddies" adapted aquatics
- URL: https://www.townofws.ca/town-hall/accessibility/special-needs-adapted-recreation/ — **LOADED-OK**
- Described as *"one on one support in swim classes for those who qualify"*; volunteers assist with swimming and water-safety skills.
- **NO-ELIGIBILITY-PROSE** — the page never states a disability test in words; the only disability signal is the page's own section title. Ages, cost and criteria are all absent.
- Contact: inclusion@townofws.ca; customer.service@townofws.ca / 905-640-1900; 111 Sandiford Drive, Stouffville L4A 0Z8. Registration via Active Communities portal.
- Confidence: LOW-MEDIUM. **A LEAD, not a find** under the evidence bar — needs a source that states the eligibility in words before it becomes a row.

### Markham — the "equivalent program" question ANSWERED: Markham's fee assistance is UNNAMED AND UNPUBLISHED
- URL: https://www.markham.ca/about-the-city-of-markham/seniors-older-adults/seniors-resources-support/inclusion-services-financial-assistance — **LOADED-OK** (found via one WebSearch restricted to markham.ca; note the page is filed under Seniors but is the City's general inclusion + financial-assistance page)
- The entire published City financial-assistance text is: *"If you can't afford a program, we may be able to help"* + phone **905.477.7000 extension 6258**. **No program name. No eligibility criteria. No dollar amount. No income threshold. No application form.**
- Everything else on the page is REFERRAL: Canadian Tire Jumpstart (quoted: *"children and youth between the ages 4 and 18 years of age"*, *"up to $600 per calendar year; maximum $300 for the same sport"*, *"maximum of $150 per application"*, *"sustained program that lasts a season. One week camps are not eligible"*) and York Region Recreation Subsidies (york.ca/recreationsubsidies, 1.877.464.9675).
- **CONCLUSION: Markham has NO named, published recreation fee-assistance program of the CARE/RecAssist class.** It is discretionary and phone-only. This is ROUTING KNOWLEDGE, not a program row.

### **NEW ROW CANDIDATE — City of Markham Inclusion Services (Adapted Programs + camp inclusion support)**
- Who runs it: City of Markham Recreation — Inclusion Services (lower tier). Catchment: City of Markham recreation programs.
- **DISABILITY HOOK — QUOTED**: Adapted Programs are *"Available year-round for participants with disabilities"*.
- Components (quoted/summarised from the same page): **Adapted Programs** (intake application required after registration); **One-to-One Summer Camp Inclusion Staff** ("For campers of all abilities"); **Program Inclusion Volunteer** (ages 14–15 volunteers, "not guaranteed", "Cannot support individuals with challenging behaviors"); **External Support Person** (must be 16+, requires a Vulnerable Sector Check and a contract, and there is **"No charge to families"**).
- Cost: inclusion supports are free; regular program fees apply.
- Contact: **Inclusion@markham.ca** (all four components); City Contact Centre 905-477-5530 / customerservice@markham.ca.
- URL as above — **LOADED-OK**. Confidence: HIGH for existence + disability prose; MEDIUM on ages (not stated for adapted programs).

### **NEW ROW CANDIDATE — Town of Georgina Windrow Snow Clearing Program**
- What it is: the Town clears the road-plow windrow at the end of the driveway.
- Who runs it: Town of Georgina (lower tier). Catchment: Georgina households.
- **DISABILITY HOOK — QUOTED ELIGIBILITY PROSE**: every person in the household over age 12 must be either *"65 years of age or older, or"* *"Under 65 years of age and have a formal doctor's note or Functional Abilities Form (FAF) identifying they are unable to shovel snow"*. The under-65 limb is explicit and squarely in-population.
- Service rules (quoted): triggered *"After a minimum 7.5-centimetre (three-inch) snowfall event"*, delivered *"Within 24 hours after the snow plowing of roads and sidewalks are completed"*; exclusions — *"the service does not include clearing the snow from the private walkways to a residence, the driveway or the snow windrow left by the sidewalk plow"*.
- Cost: not published on the page. Reapply annually. *"The application for the 2025/2026 windrow program is closed for the season."* → dated currency evidence.
- Contact: Service Georgina **905-476-4301, ext. 3001** / **info@georgina.ca** (same page).
- URL: https://www.georgina.ca/living-here/roads-and-sidewalks/winter-maintenance-and-snow-removal — **LOADED-OK**
- Confidence: HIGH. How found: georgina.ca/sitemap (Drupal 11 HTML sitemap — georgina.ca has NO sitemap.xml; /en/sitemap.aspx and /sitemap.xml both 404).

### **NEW ROW CANDIDATE — Town of Georgina B.A.S.E. Camp + Adapted Recreation**
- **DISABILITY HOOK — QUOTED**: B.A.S.E. is a *"specialized summer camp program for children with special needs and disabilities"*; the acronym is *"BA.S.E. (Belonging, Accessibility, Support, Engagement) Camp"*.
- Ages: *"6 to 13 years"*. Hours 9 a.m.–4 p.m.
- Cost (quoted): *"Option 1: Two-day session - June 29 to 30 | $125 per child"*; *"Option 2: Two-day session - July 2 to 3 | $125 per child"*; *"Option 3: Four-day session - June 29 to July 3 (excluding July 1) | $250 per child"*.
- Apply: expression of interest + **Inclusion Support Intake Application Form** to inclusion@georgina.ca; window *"Wednesday, May 27 at 8:30 a.m. to Sunday, May 31 at 11:59 p.m."*
- Stated limits: *"staff are unable to assist with toileting, medication administration or feeding"*.
- Companion adapted offerings on the same page: **The Lifesaving Swim – Integrated Adapted** (ages "3yrs +", requires an "Adapted Membership", pool 905-722-1429); **The Lifesaving Swim – Sensory Adapted**; **Adaptics**, a *"sensory drop-in program for school-aged children (4 - 14yrs)"*.
- Contact: inclusion@georgina.ca / 905-476-4301.
- URL: https://www.georgina.ca/things-do/recreation/inclusion-and-support — **LOADED-OK**. Confidence: HIGH.
- **NAMED LOCAL DISABILITY ORGANISATIONS harvested from this page (Town's own partner list): York Support Services Network; Children's Treatment Network; Canadian Tire Jumpstart Charities.**

### **HIGH-VALUE CORRECTION — Vaughan RecAssist: Antonio's stacking claim is REFUTED, and the amount IS published**
Method note: vaughan.ca is Akamai-403 to curl/WebFetch AND its content sits in collapsed "Show More" accordions that `r.jina.ai` returns as navigation-only. Retrieved with **Chrome MCP** (navigate → find → click the "Expand to show content about RecAssist" button → read the expanded list), plus the application PDF via `r.jina.ai`. This is the exact JS-accordion trap the runbook warns about.

- Program name **UNCHANGED**: "RecAssist" is still the City of Vaughan's fee assistance program (page LOADED-OK in Chrome, title "Fee Assistance Programs | City of Vaughan").
- Eligibility bullets read from the expanded accordion (verbatim):
  1. *"You must be a resident of Vaughan and provide proof of City of Vaughan residency via a copy of a pro[perty tax bill/…]"*
  2. *"Have a combined total family income less than the Low Income Cut-offs (LICO)."*
  3. *"Submit a completed [application] with the previous year's income tax return (Notice of Assessment) attached…"*
- Funding note (verbatim): *"RecAssist is exclusively supported through fundraisers and generous donations"* — confirms Antonio's donor-funded characterisation.
- **CORRECTION 1 — the subsidy amount IS published.** The RecAssist application form (https://r.jina.ai/https://www.vaughan.ca/media/file/recassist-application-2 — LOADED-OK as text) sets a three-tier co-payment: **Basic Level Programs — no payment required unless fees exceed $200; *"Value Added Programs: 25% payment required"*; *"Premium Programs: 50% payment required."*** Antonio currently says "amount variable (donor-funded), **not published**" — that is wrong.
- **CORRECTION 2 — Antonio carries NO income threshold for Vaughan; the form publishes a 2024 LICO table**: 1p $26,926 / 2p $33,519 / 3p $41,208 / 4p $50,032 / 5p $56,744 / 6p $64,000 / 7+ $71,254.
- **CORRECTION 3 (the most important) — RecAssist does NOT stack with York Region PLAY.** Form, verbatim: *"Individual applications for RecAssist will not be considered for clients who are currently receiving subsidy funding through other organizations, such as York Region Recreation Subsidies."* Antonio's `plain_language_summary` for `prog_vaughan_recassist` states *"York Region's PLAY subsidy sits on top of this for families on OW/ODSP/ACSD"* — **this is contradicted by the City's own form.**
  - Contrast: Richmond Hill's page EXPLICITLY permits the combination ("are receiving funding from York Region PLAY and require assistance with top-up"). So the stacking rule is **municipality-specific**, and Antonio applies a blanket "PLAY sits on top" sentence across Vaughan / Newmarket / Aurora / King. **That blanket sentence must be re-verified per municipality — it is already proven false for Vaughan.**
- **CORRECTION 4 — missing `action_url`.** The application form is at https://www.vaughan.ca/media/file/recassist-application-2 ; Antonio has all four Vaughan URLs pointing at the same overview page.
- Contact discrepancy: the overview page footer gives rec@vaughan.ca / (905) 832-2281 (matches Antonio); the **form** gives **RecAccount@vaughan.ca / 905.832.8500**. Both should be carried.
- Confidence: HIGH.

### **NEW ROW CANDIDATE — Whitchurch-Stouffville Windrow Clearing Program**
- **DISABILITY HOOK — QUOTED ELIGIBILITY PROSE**: *"The Town provides a windrow snow clearing service to seniors and physically challenged residents where there is no able-bodied person living in the household at no cost."*
- Cost: **free** ("at no cost").
- Service (quoted): *"the center portion (one car width) of the windrow will be cleared at the end of the driveway"*; up to 12 hours after road clearing ends. Excludes *"the clearing of the remainder of the snow from private approaches to residence or driveways or the windrow left by the sidewalk plow."*
- Conditions: house numbers must be *"visible and illuminated"*; obstructions on municipal property removed; Town assumes no responsibility for damage.
- Currency: *"The application deadline for the Windrow Program for the 2025–2026 season has now closed."* → dated, current; reapply each fall.
- Contact: customer.service@townofws.ca / (905) 640-1900.
- URL: https://www.townofws.ca/live/roads-parking-and-traffic/winter-roads/windrow-clearing/ — **LOADED-OK**
- Confidence: HIGH. How found: townofws.ca sitemap → snow-plowing page → its link to the windrow sub-page (the snow-plowing page itself carries NO eligibility; the sub-page does).
