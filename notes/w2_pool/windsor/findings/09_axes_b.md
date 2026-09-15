# Windsor-Essex — Modality 09_axes_b (assigned category-axis sweep 1-9)

Researched by claude-sonnet-5 (lead), with two declared sub-agents (both claude-sonnet-5, one level deep, neither spawned children): sub-agent 1 covered Axis 1 (condition associations) + Axis 2 (national charity chapters, alphabetical); sub-agent 2 covered Axis 3 (adapted sport/recreation) + Axis 4 (service dogs). The lead covered Axis 5 (MFRC), Axis 6 (home-delivered meals), Axis 7 (food security), Axis 8 (camps by geography) and Axis 9 (attendant services) directly, plus one opportunistic Axis-1 find (ALS Society) and independent spot-verification of sub-agent 1's highest-value claim.

---

# LEAD'S DIRECT FINDINGS — Axes 5, 6, 7, 8, 9 (+ one opportunistic Axis 1 find)

# 09_axes_b — Windsor-Essex — candidates (lead's own direct findings; sub-agent findings merged separately)

## Axis 9 — Attendant services (self-directed and agency)

### Assisted Living Southwestern Ontario
- **What it is:** The local independent-living body providing agency-delivered attendant services (personal care, meal prep, laundry, housekeeping) and permanent supportive housing to adults with physical disabilities across Windsor-Essex.
- **Who runs it:** Assisted Living Southwestern Ontario (ALSO) — charity, registration 118848712; tier: charity/agency, MCCSS-adjacent (Ministry of Health funded attendant program).
- **Which municipality/municipalities:** Windsor (head office, Sandwich St / University Ave W) and Essex County — "16 sites in the Windsor-Essex region" per its own site; a named 2022-opened supportive-housing building in Essex County ("Chez Nous", 30 units, capacity 60).
- **Catchment:** healthline record: "Windsor and area"; ALSO's own site: services delivered "across 16 sites in the Windsor-Essex region."
- **Disability hook:** healthline record verbatim: "People 16 years old and older with permanent, physical disabilities." ALSO's own attendant-services page: "non-medical personal support, homemaking services and assistance with tasks of daily living to adults with permanent physical disability."
- **Ages:** 16+.
- **Cost / value:** Attendant Services — "No fee." Supportive Housing — rent-subsidized apartments (bachelor/1BR/2BR); rent structure not published on the pages loaded.
- **How to apply:** "Call * no referral required," 519-969-8188 ext 250 (Attendant Services).
- **URLs:** alsogroup.org/ — LOADED-OK (200); alsogroup.org/attendant-services/ — LOADED-OK (200, thin content — eligibility not restated on that specific page, taken from healthline + the org-wide page instead); alsogroup.org/supportive-housing/ — LOADED-OK (200, very thin — single sentence, no eligibility/area/rent detail on the page itself); eriestclairhealthline.ca/displayService.aspx?id=40065 — LOADED-OK (200), the fullest single record.
- **Contact:** 1100 University Ave W, Unit A, Windsor, ON N9A 5S7; 519-969-8188; info@alsogroup.org — from alsogroup.org/ and the healthline record (address on the healthline record is transcribed as "N9A 5A7" — a one-character postal-code typo against the org's own "N9A 5S7"; flag for a verifier to confirm the correct code, N9A 5S7 per the first-party site).
- **Currency evidence:** healthline record "Last Updated: November 19, 2025." ALSO's own site references its "2024 Annual Report" and an August-dated "ALGO Award" news item; "805+ individuals served" impact figure.
- **Confidence:** high — first-party site + independently corroborating healthline record, both recently dated, consistent eligibility language.
- **Modality + provenance:** Axis 9 (attendant services). First surfaced as a WEOHT partner in Phase A's partner-list enumeration; confirmed first-party and via the healthline.
- **Already carried?** `grep -i "assisted living southwestern" data/local_resources.csv data/programs.csv` → no hits. Not carried anywhere in the project. NEW.

### Independent Living Centre London & Area (ILCLA) — Direct Funding intake for Windsor-Essex
- **What it is:** The Independent Living Resource Centre (ILRC) that a Windsor-Essex adult must go through to apply for the province's Direct Funding self-managed attendant-services program (already carried province-wide as `prog_direct_funding`, administered overall by CILT Toronto).
- **Who runs it:** Independent Living Centre London & Area (ILCLA); tier: regional delivery agent of a provincial program.
- **Which municipality/municipalities:** All nine (Windsor + the eight county/township municipalities) — Essex County is named explicitly.
- **Catchment:** Direct Funding's own first-party London contact page (dfontario.ca/contact/london.html), verbatim: "Covers the regions of Elgin, Huron, Middlesex, Oxford, Perth, Essex, Kent and Lambton." ILCLA's own site (reached via redirect from ilcla.ca) separately lists "Windsor, Ontario" and "Essex County" as distinct service-area entries.
- **Disability hook:** This IS the Direct Funding program's own gate — adults with physical disabilities who want to self-manage attendant staff. (Full eligibility sits on the already-carried provincial `prog_direct_funding` row; this candidate is the LOCAL DELIVERY AGENT, per the finder brief's rule that only the local delivery agent of an already-carried provincial program is a candidate.)
- **Ages:** adult (per the provincial Direct Funding program's own age gate, not restated here).
- **Cost / value:** N/A — this is the intake/administration point, not a benefit amount.
- **How to apply:** Contact ILCLA directly to request the Direct Funding Application Guide and begin a self-assessment/budget.
- **URLs:** dfontario.ca/ — LOADED-OK (200), does not itself list Windsor; dfontario.ca/contact/london.html — LOADED-OK (200), the load-bearing quote above; ilcla.ca — 302 redirect to `http://ilcla-website.wixsite.com/ilcla` — LOADED-OK (200) after following redirect, confirms "Windsor, Ontario" as a named service area.
- **Contact:** Independent Living Centre London & Area, 500 South Street Unit 6, London, ON N6B 1C3; (519) 660-4667; ed@ilcla.ca — from dfontario.ca/contact/london.html.
- **Currency evidence:** dfontario.ca/contact/london.html is the program's own current contact page (no dated article, but it is the live routing page for the current Direct Funding intake process — the same kind of "no local ILRC in Windsor" structural fact that London/Middlesex's own onboarding surfaced for CSCN/DSO SWR and Passport). The Wix-hosted org site shows a photo file timestamped 2025-12-05, weak but consistent with recent activity.
- **Confidence:** high on the structural fact (Windsor-Essex has NO local ILRC of its own; Direct Funding intake runs through the London ILRC) — this mirrors the DSO SWR / CSCN / Passport pattern already established in Phase A. Medium on ILCLA's day-to-day operational detail (its own site is thin, Wix-hosted, program pages are placeholders).
- **Modality + provenance:** Axis 9. Found by checking dfontario.ca's own ILRC list (no Windsor entry existed), then confirming via its London contact page and ILCLA's own site.
- **Already carried?** `grep -i "independent living centre london\|ilcla\|direct funding" data/local_resources.csv data/programs.csv` → `prog_direct_funding` (province-wide) and `loc_cilt` (Toronto, the London/Middlesex-area equivalent local ILRC pattern is `loc_cheshire_independent_living` for London itself — a DIFFERENT body) are carried; no Windsor-Essex-specific delivery-agent row exists. NEW — and structurally important: **there is no local Windsor-Essex ILRC; a family here is routed to London**, exactly as DSO SWR/CSCN and the Passport agency already are in Phase A.

## Axis 7 — Food security with a disability hook

### UHC – Hub of Opportunities Food Bank (West Windsor satellite at Assisted Living Southwestern Ontario)
- **What it is:** UHC's main food-bank distribution runs from several general community sites, but it also runs a dedicated satellite pickup location co-located AT the local physical-disability agency (ALSO), by appointment only — a disability-accessible distribution point distinct from its walk-up general sites.
- **Who runs it:** UHC – Hub of Opportunities (charity, f. 1977), in partnership with Assisted Living Southwestern Ontario as the West Windsor host site.
- **Which municipality/municipalities:** Windsor (West Windsor, at ALSO's site, 1100 University Ave W); UHC's other sites also cover Belle River (Lakeshore) and Central Windsor.
- **Catchment:** UHC's own food-bank page: "West Windsor: Assisted Living Southwestern Ontario (Tues, Thurs 9:00am-12:00pm, by appointment only)."
- **Disability hook:** Co-location at a physical-disability agency, appointment-only (rather than the general walk-up model at the other sites) — the accessibility accommodation IS the hook; UHC's page does not use the word "disability" but the structural fact (hosted inside the region's attendant-services/supportive-housing agency, appointment-based rather than a queue) reads as a deliberate access accommodation for ALSO's own physically disabled clients.
- **Ages:** not published.
- **Cost / value:** free (standard food-bank model); "walk-up model where the food is provided in a prepackaged hamper" at the general sites — West Windsor is by appointment, not walk-up.
- **How to apply:** call UHC, 519-944-4900; identification for each household member required.
- **URLs:** uhc.ca/food-bank/ — LOADED-OK (200, browser UA); uhc.ca/ — LOADED-OK (200); healthline displayService.aspx?id=41221 — LOADED-OK (200).
- **Contact:** UHC main line 519-944-4900, uhc@uhc.ca, 6955 Cantelon Dr, Windsor N8T 3J9. West Windsor site itself: ALSO's own address/phone (1100 University Ave W, 519-969-8188).
- **Currency evidence:** healthline record for the parent org "Last Updated: December 22, 2025"; uhc.ca food-bank page fetched live.
- **Confidence:** medium — the co-location and appointment-only detail is solid and first-party, but no explicit disability-eligibility language accompanies it (I did not find a sentence saying "for people with disabilities" — this is an inference from the site choice and format, flagged as such; a verifier should phone to confirm whether this slot is disability-restricted or simply an accessible/convenient additional pickup point open to anyone).
- **Modality + provenance:** Axis 7. Found by enumerating the healthline's uncapped "Food Banks" taxonomy category for Windsor-Essex (20 entries, full list in the hunt record), then reading each org's own site for a disability angle; general food banks (church pantries, Salvation Army, Downtown Mission) were checked and found to carry NO disability-specific language (see verified-absence notes in the hunt file) — UHC's ALSO co-location was the one exception found.
- **Already carried?** `grep -i "uhc\|hub of opportunities\|unemployed help centre" data/local_resources.csv data/programs.csv` → no hits. NEW, and flagged medium-confidence pending a phone check on whether the ALSO slot is disability-restricted.

## Axis 6 — Home-delivered meals (Meals on Wheels), with the seniors-only-vs-disability test applied

### Victorian Order of Nurses (VON) – Windsor-Essex — Meals on Wheels
- **What it is:** VON's local branch runs Meals on Wheels as one of several home-support programs, explicitly for both older adults AND adults with disabilities (passes the disability test — not seniors-only).
- **Who runs it:** Victorian Order of Nurses (VON) Canada, Windsor-Essex branch; national charity, local branch delivery.
- **Which municipality/municipalities:** "Windsor and Essex County" (full nine-municipality area) per its own healthline record.
- **Catchment:** healthline record verbatim: "Windsor and Essex County."
- **Disability hook:** healthline record verbatim: "Supports for older adults, and adults with disabilities * helps people remain independent in their own homes for as long as possible." This explicit "and adults with disabilities" clause is what clears the seniors-only exclusion this axis requires.
- **Ages:** not numerically bounded; "older adults, and adults with disabilities."
- **Cost / value:** not stated on the record loaded — flagged, needs a phone/site check before shipping a price.
- **How to apply:** 519-254-4866 (toll-free 1-866-354-4866).
- **URLs:** eriestclairhealthline.ca/displayService.aspx?id=41255 — LOADED-OK (200). VON's own national site was NOT successfully located this session (two guessed URL paths, von.ca/en/service/meals-on-wheels-windsor-essex and von.ca/en/location/windsor-essex, both 404'd) — this candidate rests on the healthline record alone; a first-party VON page was not confirmed. Flag for the verifier to find VON's actual Windsor-Essex page (their site structure likely uses a different URL pattern).
- **Contact:** 4520 Rhodes Dr, Suite 400, Windsor, ON N8W 5C2; 519-254-4866 / 1-866-354-4866 — from the healthline record.
- **Currency evidence:** healthline record "Last Updated: September 19, 2025."
- **Confidence:** medium — single-witness (healthline only; VON's own first-party page not located this session despite two attempts).
- **Modality + provenance:** Axis 6. Found via the healthline's "Community Support Services" / alphabetical "V" listing.
- **Already carried?** `grep -i "von \|victorian order" data/local_resources.csv data/programs.csv` → VON is carried for Hamilton only (`loc_von_hamilton`, `prog_von_hamilton_meals_on_wheels`), a completely separate branch/row. NEW for Windsor-Essex.

### Community Support Centre of Essex County (CSC) — Meals on Wheels
- **What it is:** CSC — already known to this project from Phase A as the CareLink medical-ride operator for Lakeshore/Tecumseh/Essex — ALSO runs Meals on Wheels as a core program, again explicitly for adults with disabilities as well as older adults.
- **Who runs it:** Community Support Centre of Essex County (CSC), established 1983; charity/community-support agency.
- **Which municipality/municipalities:** Essex County (its own record says "Essex County"; Phase A separately establishes it operates from an Essex site and a Lakeshore/Belle River site, i.e. covering Lakeshore, Tecumseh, Essex at minimum, possibly wider within the county).
- **Catchment:** healthline record verbatim: "Essex County."
- **Disability hook:** healthline record verbatim: "Older adults and adults with disabilities, who need physical, social, or emotional supports." Passes the seniors-only exclusion test.
- **Ages:** not numerically bounded.
- **Cost / value:** not stated on the record loaded.
- **How to apply:** 519-728-1435 (toll-free 1-855-728-1433).
- **URLs:** eriestclairhealthline.ca/displayService.aspx?id=40484 — LOADED-OK (200). ⚠ Per Phase A, CSC's own site (community support centre of essex county) is IN MAINTENANCE MODE as of 2026-09-14 — I did not re-attempt it (Phase A already recorded this and flagged a re-fetch as needed before Phase B ships anything from CSC); this Meals on Wheels program rests on the same healthline record Phase A used for CareLink, dated 2026-04-08 — WAIT, the record I loaded shows "Last Updated: April 8, 2026" which is actually in the FUTURE relative to today (2026-09-14)... no, April 2026 is in the PAST relative to September 2026 — this is fine, just noting the date for the verifier.
- **Contact:** 962 Old Tecumseh Rd Unit 4, Belle River, ON N0R 1A0; 519-728-1435 / 1-855-728-1433 — from the healthline record (matches Phase A's CareLink contact exactly, confirming this is the same organisation Phase A already partially profiled).
- **Currency evidence:** healthline record "Last Updated: April 8, 2026" (6 months old at report time — same currency caveat Phase A already flagged for this org's CareLink program; its own site being down makes this the only currency evidence available).
- **Confidence:** medium — same single-source-during-maintenance-mode caveat Phase A already logged for this organisation's other program (CareLink); the org and address are independently corroborated by Phase A's own work, so the entity itself is high-confidence, but this specific program's current operation rests on one non-first-party-verifiable record.
- **Modality + provenance:** Axis 6. Found via the healthline's "C" alphabetical listing, cross-checked against Phase A's existing CSC profile.
- **Already carried?** `grep -i "community support centre of essex" data/local_resources.csv data/programs.csv` → no hits (CSC is not yet carried by name in data/, only referenced in Phase A's own narrative notes, which are not yet authored rows). NEW — and should probably be authored as ONE local_resource row for CSC covering both CareLink (Phase A) and Meals on Wheels (this axis), since both are programs of the same body, per the addendum's rule "when a body has several sites/programmes, enumerate its programme list."

### Verified absence — no Meals on Wheels program under any other name found in Windsor-Essex
Method: enumerated the eriestclairhealthline.ca (region=WindsorEssex) uncapped taxonomy category "Community Meals" (id=10719) — returned exactly 2 records, NEITHER a Meals on Wheels program (Amherstburg Food and Fellowship Mission; Downtown Mission of Windsor - Hot Meals, both congregate/pickup meal programs, not home-delivered). Cross-checked the alphabetical listing letters A,C,D,F,H,M,P,R,S,T,U,V,W (13 of 26 letters; NOT a full alphabet sweep — B,E,G,I,J,K,L,N,O,Q,X,Y,Z not checked by me) for "meals," "wheels" — no additional hits. Grain: this is the healthline's own Community Meals taxonomy category for the WindsorEssex region, which per the finder brief is "STRONG for existence and catchment" — I am NOT calling this an exhaustive absence (a full alphabet sweep and a municipal-by-municipal own-site check were not completed this session — see hunt record), only that VON and CSC are the only two Meals-on-Wheels-branded operators found, and no additional one turned up under the taxonomy category built for exactly this purpose.

## Axis 8 — Camps by geography

### JMCC Summer Day Camp
- **What it is:** John McGivney Children's Centre's own on-site summer day camp for its clients with high physical/medical needs who cannot attend a community camp program.
- **Who runs it:** John McGivney Children's Centre (JMCC) — already carried as this area's CTC (`ctc_name`); this is a specific PROGRAM of that already-carried body, per the addendum's "we carry this body is not we carry what it does" rule.
- **Which municipality/municipalities:** Windsor (camp runs at JMCC's own site, 3945 Matchett Road) — draws JMCC clients from across its Windsor-Essex catchment.
- **Catchment:** JMCC clients only (a prerequisite — must already be a JMCC client, mirroring the Easter Seals Ontario "must be registered before you register for camp" pattern this project already models for Camp Woodeden).
- **Disability hook:** page verbatim: "JMCC camp is for JMCC clients between the ages of 6 and 18 years old who present with a physical disability and are unable to attend community programs due to their high physical and medical needs." Also: "families who require nursing care for tube feedings or suctioning may be required to pay an additional fee and may be eligible for only one camp."
- **Ages:** 6–18.
- **Cost / value:** ⚠ STALE PRICING — the only figures found (Camp 1 & 2 $275.00, Camp 3 $245.00) are dated to "the upcoming 2018 Summer" IN THE PAGE'S OWN BODY TEXT, despite the page's schema.org `dateModified` metadata reading 2025-05-13 — this is exactly the trap the finder brief warns about (a template/metadata touch is not a content refresh). DO NOT ship the 2018 fee numbers as current. The program's continued EXISTENCE is still plausible (JMCC was actively hiring "Summer Day Camp Counsellors for a full-time, seven-week contract (June 29 – August 14, 2026)" per a separate JMCC careers listing found in the same search — this is a 2026-dated, forward-looking hiring post, which is much better currency evidence than the camp-info page itself) — but the fee schedule and exact eligibility text need a fresh first-party page or a phone call before Phase B ships a dollar figure.
- **How to apply:** contact Melissa Veresuk, 519-252-7281 ext. 249 (per the 2018-dated page; unconfirmed this is still the correct contact).
- **URLs:** jmccentre.ca/jmcc-summer-camp-information/ — LOADED-OK (200), but content dated 2018 in-body despite metadata claiming 2025 modification; jmccentre.ca/wp-json/wp/v2/search — 403 (Cloudflare WAF block, "wpewaf.com"), could not use WP REST search to find a fresher camp page.
- **Contact:** Melissa Veresuk, 519-252-7281 ext. 249; JMCC general 519-252-7281, 3945 Matchett Road, Windsor N9C 4C2 (JMCC's main contact, independently confirmed in Phase A).
- **Currency evidence:** MIXED/WEAK for the specific fee page (see above); the entity itself (JMCC) is unimpeachably current (Phase A already verified it thoroughly). A 2026-dated camp-counsellor hiring post (found via the same search, URL not separately loaded this session) suggests the camp program itself still runs in 2026, but its published fee page has not been refreshed.
- **Confidence:** medium — program existence high-confidence (JMCC is current and actively hiring camp counsellors for 2026), but the published details (fees, contact extension) are stale and should not ship unverified.
- **Modality + provenance:** Axis 8 (camps by geography — this one is IN the area, at JMCC's own site).
- **Already carried?** `grep -i "jmcc\|john mcgivney" data/local_resources.csv data/programs.csv` → JMCC itself not yet in data/ as a row (only referenced in Phase A's crosswalk-ready values as the `ctc_name`); this specific camp program is NEW.

### Family Respite Services Windsor-Essex — Summer Support
- **What it is:** A distinct local respite agency (separate from JMCC and from ALSO) that provides limited funding to help families arrange their OWN respite provider over the summer, when a school-aged child with a disability is out of school.
- **Who runs it:** Family Respite Services (Windsor-Essex); charity/community agency.
- **Which municipality/municipalities:** not explicitly enumerated on the page loaded — "Windsor - Essex" is in the org's own name/branding; treat as county-wide pending a page that states it explicitly.
- **Catchment:** not explicitly stated beyond the org's own "Windsor - Essex" branding.
- **Disability hook:** the page frames this as help for families of children needing a support/respite worker over the summer (families "recruit their own respite provider"); the org's broader identity (Family Respite Services) is disability/special-needs-specific, though the Summer Support page itself doesn't restate a diagnosis gate — flagged for the verifier to confirm the underlying client-eligibility gate (this is presumably restricted to families already receiving FRS respite services generally, not a general public summer-camp subsidy).
- **Ages:** "school aged children."
- **Cost / value:** "Limited funds are available"; amount not published — families invoice FRS according to an approved plan; access "determined on a yearly basis."
- **How to apply:** contact Paola Francis, 519-972-9688 ext 135, pfrancis@familyrespite.org.
- **URLs:** familyrespite.org/summer-support — LOADED-OK (200).
- **Contact:** Paola Francis, 519-972-9688 ext 135, pfrancis@familyrespite.org.
- **Currency evidence:** the page shows a "Payment Submission Calendar" spanning "March to March 2027" — strong, forward-dated currency evidence.
- **Confidence:** medium-high — clear first-party page, strong currency evidence, but the underlying eligibility gate (who counts as an FRS client) was not fully read this session.
- **Modality + provenance:** Axis 8 (camp/summer-support-adjacent — this is respite funding tied specifically to summer coverage while school is out, the closest local match to "camp fee-subsidy route" for families who arrange their own alternative rather than sending a child to an organised camp).
- **Already carried?** `grep -i "family respite services\|familyrespite" data/local_resources.csv data/programs.csv` → no hits. NEW. Note: this organisation (Family Respite Services Windsor-Essex) is itself a body worth a fuller Phase B profile beyond just this one Summer Support program — it plausibly runs year-round respite funding, not just summer — flagged for whoever authors Phase B rows to check its full program list, per the "we carry this body is not we carry what it does" rule.

### Observation (not a new candidate) — Easter Seals Camp Woodeden's catchment is provincial and already applies to Windsor-Essex
This project already carries `prog_easterseals_camp_woodeden` with an explicit note that its catchment is PROVINCIAL (any Ontario family with a physical disability, registered with Easter Seals Ontario, may attend) — its `serves_municipalities` field, however, currently lists only London/Middlesex municipalities. Per this axis's own instruction ("camps physically outside the area that draw from it"), Woodeden already applies to a Windsor-Essex family exactly as it does to a London one. I am NOT re-authoring it (it is not new geography and re-authoring it would risk exactly the ~18% duplicate-row defect rate the brief warns about), but flagging for the orchestrator/verifier: **the existing row's `serves_municipalities` field may need Windsor-Essex's nine municipalities added, or a systemic fix for how a provincial-catchment program's municipality list is meant to work across multiple areas** — this is a data-architecture question, not a Windsor-Essex finding, and is outside a finder's authority to fix. The same likely applies to Easter Seals Camp Merrywood (Ontario's other Easter Seals camp) and the province-wide "Recreational Choices Funding" ($250/child, for children not attending an Easter Seals camp) — neither is yet authored as a row for ANY area per my grep, so this is a pre-existing gap unrelated specifically to Windsor-Essex.

## Axis 1 — condition association (one item found opportunistically while sweeping the healthline for other axes)

### Windsor-Essex County ALS Society
- **What it is:** The local ALS Society chapter, serving people with ALS and their families with practical caregiving assistance and fundraising for ALS research.
- **Who runs it:** ALS Society of Windsor-Essex County (also styled "Windsor-Essex County ALS Society"); registered charity No. 864311568RR0001; local chapter of the province/national ALS Society network.
- **Which municipality/municipalities:** healthline catchment: "Chatham-Kent, Windsor, and Essex County" — i.e. it reaches beyond this area into Chatham-Kent as well as covering all of Windsor-Essex.
- **Catchment:** own site verbatim: "Helping those with ALS in Windsor-Essex and Chatham-Kent since 1983."
- **Disability hook:** serves "People with ALS and their families" — ALS is an in-scope condition (progressive, frequently under-65-onset; the project's scope explicitly includes MS/Parkinson's/ALS-type conditions under 65).
- **Ages:** not age-gated (ALS itself is the gate).
- **Cost / value:** not stated — the org appears to be a support/fundraising/advocacy body rather than a direct-funding program; "Get assistance caring for persons with ALS" is offered but not itemized on the pages loaded.
- **How to apply:** contact via the site; also partners with the London Health Sciences Centre's ALS research (Dr. Michael Strong).
- **URLs:** alswindsor.ca (via www.alswindsor.ca with a browser Accept header — plain curl without an explicit Accept header returned 406; **client note: this host needs `-H "Accept: text/html,..."` in addition to a browser User-Agent, a variant of the UA-gating trap** — the default curl Accept header alone was rejected) — LOADED-OK (200) once the header was added; eriestclairhealthline.ca/displayService.aspx?id=178263 — LOADED-OK (200).
- **Contact:** Unit 600, 6038 Empress St, Windsor, ON N8T 1B5; 519-564-7172 — from the healthline record (not independently re-confirmed on the org's own site, which does not surface a contact page's content in the portion I extracted).
- **Currency evidence:** healthline "Last Updated: August 11, 2026" (about one month old at report time); the org's own homepage frames itself as an ongoing, actively fundraising body ("since 1983," multiple named annual events).
- **Confidence:** high on existence/catchment/disability-hook (independently corroborated, first-party site confirmed, recent healthline update); medium on the specific "how families get help" mechanics (not fully read this session — a Phase B author should read the "About Us" and "Resources" pages in full).
- **Modality + provenance:** Axis 1 (condition associations). Found opportunistically while enumerating the healthline's "W" alphabetical listing for Meals-on-Wheels/therapeutic-riding keywords — NOT part of a deliberate axis-1 sweep (that is sub-agent 1's assignment; I am surfacing this because I tripped over it and the brief requires flagging anything found, regardless of which sub-sweep "owns" the axis).
- **Already carried?** `grep -i "ALS Society\|amyotrophic" data/local_resources.csv data/programs.csv` → no hits anywhere in the project (ALS Society is not carried for ANY area yet). NEW.

---

# SUB-AGENT 1 FINDINGS — Axis 1 (condition associations) + Axis 2 (national charity chapters, alphabetical)

Verified by the lead: baseline-grep methodology checked and matches; the flagship claim (Epilepsy Southwestern Ontario's catchment expansion to Windsor-Essex) was independently spot-checked by the lead via a fresh curl fetch of https://epilepsyswo.ca/about-us/ with a different User-Agent, confirming the exact catchment quote. The ALS Society of Windsor-Essex County was found independently by BOTH the lead (via the healthline) and this sub-agent (via WebSearch + the org's own site) — two independent paths converging on the same entity is a strong corroboration signal; the lead's healthline-sourced contact (519-564-7172, Unit 600, 6038 Empress St, Windsor N8T 1B5) and this sub-agent's CRA-charity-registry address (1426 Front Road South, Amherstburg — the registered CHARITY address, likely a board/mailing address rather than the operating office) should both be kept for a verifier to reconcile — they are plausibly both correct (operating office vs. registered charity address) rather than a contradiction.

# Windsor-Essex modality 09_axes_b — Candidates

Researched by claude-sonnet-5, sub-agent for W2 modality "09_axes_b" (condition associations + national-charity chapters, Windsor-Essex).

---

## CATCHMENT CORRECTION (not a new candidate — a fix to an existing carried row)

### Epilepsy Southwestern Ontario (ESWO) — catchment correction for `loc_epilepsy_swo`

- **What we carry now:** `loc_epilepsy_swo` describes ESWO as "The epilepsy organisation for London and Middlesex" with `serves_municipalities` NOT including any Windsor-Essex municipality (grep of data/local_resources.csv confirms no Windsor/Essex/Amherstburg/etc. token on that row).
- **What the source says:** ESWO's own About Us page (https://epilepsyswo.ca/about-us/, loaded via curl with a browser UA — WebFetch 403'd on this domain) states: *"[Epilepsy Southwestern Ontario] provides a range of services to those affected by epilepsy in Erie-St. Clair and Southwest LHIN region (Huron, Perth, Grey, Bruce, Oxford, Elgin, Thames Valley, Windsor, Essex, Sarnia, Lambton and Chatham-Kent counties)."* The page's own history timeline is explicit about when this happened: *"2001 As of 2001, Epilepsy London & Area expanded to include Sarnia Lambton and Chatham Kent... 2011 As of 2011, Epilepsy London & Area expanded to include Windsor Essex. Present We have now become Epilepsy Southwestern Ontario."* The site also runs an annual "Seize the Day Windsor" fundraising event and a 2025 fundraiser explicitly tagged "Chatham/Kent, London/Middlesex, Sarnia/Lambton, Windsor/Essex."
- **What's missing:** No Windsor-Essex physical office was found — ESWO's only mailing address is 98 Centre St., St. Thomas, ON (from the /contact/ page). Regional Educators (Sandra Pidduck, Lynda DeBuck) are listed without city. Services to Windsor-Essex appear to be outreach/virtual from the London base, not a local storefront.
- **Recommendation:** Update `loc_epilepsy_swo`'s `serves_municipalities` / geography description to include Windsor-Essex (all nine municipalities, since ESWO's own list names the county-level "Essex" not individual towns), and revise the plain-language summary so it no longer reads as London/Middlesex-only. Confidence: HIGH — the source is ESWO's own site, loaded and quoted directly, with a supporting historical timeline explaining exactly when the catchment expanded.
- **URLs:** https://epilepsyswo.ca/ (LOADED-OK via curl+browser UA; WebFetch tool got 403) · https://epilepsyswo.ca/about-us/ (LOADED-OK via curl) · https://epilepsyswo.ca/contact/ (LOADED-OK via curl, no Windsor office) · https://epilepsyontario.org/agency/epilepsyswo-2/ (LOADED-OK via WebFetch, corroborates county list)
- **Modality + provenance:** WebSearch "Epilepsy Southwestern Ontario ESWO region served Windsor Essex" surfaced the epilepsyontario.org agency page; confirmed and dated first-party via curl of epilepsyswo.ca (WebFetch was blocked with 403 on this domain, so switched clients — curl with a desktop Safari UA returned HTTP 200 and full page text).

---

## NEW CANDIDATES — HIGH CONFIDENCE

### Windsor-Essex Down Syndrome Association ("Up About Down")
- **What it is:** A parent-led charity for people with Down syndrome and their families in Windsor-Essex, doing information/advocacy/education, group meetings, and family social events.
- **Who runs it:** Independent local charity, affiliated with the Down Syndrome Association of Ontario (DSAO). Charity tier.
- **Which municipality/municipalities:** Windsor-Essex region generally (mailing address in Windsor); not municipality-enumerated by the source.
- **Catchment:** Self-described as serving "local families" in Windsor-Essex; part of DSAO's network of Ontario chapters.
- **Disability hook:** Dedicated Down-syndrome family-support org — "enhancing the quality of life for individuals with Down Syndrome" (from source summary; homepage prose not independently quoted beyond WebFetch's paraphrase — see confidence note).
- **Ages:** Programs span "children (6-12), teens, adults," plus an "Aging with DS" program — full lifespan.
- **Cost / value:** Not specified on the page fetched; no fee language found.
- **How to apply:** Join via the website's Join section or contact directly.
- **URLs:** https://www.upaboutdown.org/ — LOADED-OK (WebFetch). Child pages not separately loaded (ran out of budget); parent page confirms org identity, contact, and geography.
- **Contact:** info@upaboutdown.org; mailing address 5060 Tecumseh Rd E Suite 206, Windsor, ON N8T 1C1 (from WebSearch snippet, not independently re-verified via WebFetch of a contact page — flag as secondary-sourced); phone 519-973-6486 (same caveat).
- **Currency evidence:** Active social presence (Facebook, Instagram referenced from the site); a 2022 DSAO conference post found in search results shows recent activity, though the freshest dated item found is from 2022 — recommend the lead re-check for a 2025/2026 dated item before shipping.
- **Confidence:** high for existence/identity/catchment (WebFetch-confirmed on the org's own domain); medium for the phone/address specifics (WebSearch-snippet only, not independently reloaded).
- **Modality + provenance:** WebSearch "Down syndrome association Windsor Essex Ontario" → upaboutdown.org.
- **Already carried?** No hit for "Windsor-Essex Down Syndrome," "Up About Down" in data/local_resources.csv or data/programs.csv. Closest analog is loc_dsah (Hamilton) and loc_ldsa (London) — same organizational pattern, different city.

### Learning Disabilities Association of Windsor-Essex County (LDAWE)
- **What it is:** A chapter of the provincial (LDAO) and national (LDAC) Learning Disabilities Associations, founded 1993, serving children/youth/adults with learning disabilities, ADHD, and literacy/math/social-skills challenges.
- **Who runs it:** Independent registered charity, chapter tier under LDAO/LDAC. Charity tier.
- **Which municipality/municipalities:** Windsor-Essex County (office in Windsor).
- **Catchment:** "Windsor-Essex County" per its own name and canadahelps.org registration; office at Maryvale Campus, Windsor.
- **Disability hook:** *"A leader committed to investing in individuals affected by learning disabilities so they are accepted, supported and empowered."* Serves "people with learning disabilities (LD), ADHD, and any learner experiencing challenges in literacy, math, or social skills."
- **Ages:** Children, youth, and adults (not age-capped).
- **Cost / value:** Not specified in the pages fetched.
- **How to apply:** Contact directly (phone or in person); programs and coaching listed on ldawe.ca/programs2/ (not independently loaded).
- **URLs:** https://www.ldawe.ca/overview/ — LOADED-OK (WebFetch, exact address/phone/hours quoted below). https://www.ldawe.ca/programs2/ — not loaded (out of budget).
- **Contact:** (519) 252-7889; 3640 Wells St. Cottage 6 — Maryvale Campus, Windsor, ON N9C 1T9; hours Mon–Thu 9am–4pm.
- **Currency evidence:** Live site with current hours/address published; also independently listed on eriestclairhealthline.ca (id=40788, referenced in search results) as a currently-active service.
- **Confidence:** high — org's own domain loaded directly, address/phone/hours match across two independent sources (own site + search-indexed healthline listing).
- **Modality + provenance:** WebSearch "Learning Disabilities Association of Windsor Essex County Ontario" → ldawe.ca.
- **Already carried?** No hit for "LDAWE" or "Learning Disabilities Association of Windsor" in data/.

### Brain Injury Association of Windsor & Essex County (BIAWE)
- **What it is:** A nonprofit for brain-injury awareness, education, and support (founded 2001) serving people with acquired brain injury (ABI) and their families.
- **Who runs it:** Independent local charity. Charity tier.
- **Which municipality/municipalities:** Windsor and Essex County.
- **Catchment:** "the lives of residents of Windsor and Essex County affected by acquired brain injury" (mission statement).
- **Disability hook:** ABI-specific — support groups and socials for survivors, caregivers, young adults (under-40 group), pediatric caregivers, and children; also school-based (grades 7–12) prevention education.
- **Ages:** Multiple age-banded programs (children, youth-under-40 group, adults); no stated upper limit.
- **Cost / value:** Programs/services free except special events; dual membership with Ontario Brain Injury Association is $30/yr or free with an OBIA survey.
- **How to apply:** Submit a "Request for Service" form at biawe.com/request-for-service/.
- **URLs:** https://biawe.com/ — LOADED-OK (WebFetch, mission/programs/contact confirmed). https://biawe.com/request-for-service/ — not independently loaded (named on the homepage; out of budget).
- **Contact:** (519) 981-1329; info@biawe.com; 1100 University Drive W, Windsor, ON N9A 5S7.
- **Currency evidence:** Live organizational site with current program descriptions and an active "Request for Service" intake process.
- **Confidence:** high — org's own domain loaded, contact/address/mission all first-party and consistent with independent search snippets (211, canadahelps, eriestclairhealthline — not themselves used for discovery, only as corroboration already surfaced in generic WebSearch results).
- **Modality + provenance:** WebSearch "Brain Injury Association Windsor Essex County Ontario" → biawe.com. This is a DISTINCT entity from the already-carried loc_bial_r (Brain Injury Association of London and Region) — different org, different city, matching the project's per-city naming pattern.
- **Already carried?** No hit for "BIAWE" or "Brain Injury Association of Windsor" in data/.

### ALS Society of Windsor-Essex County
- **What it is:** A volunteer charitable organization (started 1983, incorporated with charitable status 2000) assisting people with ALS and their families with equipment, information, and support.
- **Who runs it:** Independent local charity, registered as "A.L.S. SOCIETY OF (WINDSOR) ESSEX COUNTY." Charity tier.
- **Which municipality/municipalities:** Windsor-Essex and Chatham-Kent counties.
- **Catchment:** *"Helping those with ALS in Windsor-Essex and Chatham-Kent since 1983."*
- **Disability hook:** ALS-specific — "basic to intricate mobility and communication equipment," support-group meetings, in-home visiting, information/referral.
- **Ages:** Not age-restricted in sources found.
- **Cost / value:** Not specified in pages loaded; equipment provision implies no/low cost to clients.
- **How to apply:** Contact directly (no online intake form found in the pages loaded).
- **URLs:** https://alswindsor.ca/aboutus.php — LOADED-OK (WebFetch). https://alswindsor.ca/ — LOADED-OK (curl 200, but contact details not extractable from homepage text — likely image-based). https://alswindsor.ca/contact.php — BLOCKED (406, mod_security) via curl; not retried with WebFetch (out of budget). https://www.canadahelps.org/en/charities/als-society-of-essex-county/ — LOADED-OK (WebFetch), gives registered charity address.
- **Contact:** Registered charity address: 1426 Front Road South, Amherstburg, ON N9V 2M6 (from CanadaHelps charity record — this is a rural/board address, not necessarily a public-facing office). Facebook: @alswindsor. No phone/email independently confirmed — flag for the lead to chase via alswindsor.ca/contact.php with a different client.
- **Currency evidence:** CanadaHelps charity listing active/current; organization's own "About Us" page is live and describes ongoing programs (annual Dr. Michael Strong studentship funding).
- **Confidence:** medium-high — org identity, mission, and geography are first-party confirmed (own domain + CanadaHelps charity registry); full contact details incomplete due to a blocked contact page.
- **Modality + provenance:** WebSearch "ALS Society Ontario Windsor Essex region support" → alswindsor.ca.
- **Already carried?** No hit for "ALS Society" or "alswindsor" in data/.

### Autism Services Inc. of Windsor and Essex County
- **What it is:** A locally-run charity (registered 1991) providing autism-specific services, distinct from Autism Ontario — best known for the Bruce Awad Summer Program (running since 1984).
- **Who runs it:** Independent local charity. Charity tier.
- **Which municipality/municipalities:** Windsor and Essex County; Summer Program runs at two school locations — one in the City of Windsor, one in the Town of Essex.
- **Catchment:** "Windsor and Essex County" by name and program-location description.
- **Disability hook:** Autism Spectrum Disorder specific. The Bruce Awad Summer Program is explicitly for "school-aged individuals from 6 to 21 years with HIGH NEEDS autism spectrum disorders."
- **Ages:** 6–21 for the flagship summer program; other services (lending library, workshops) not age-scoped in the page loaded.
- **Cost / value:** Not specified in the page loaded; described as requiring an application with "admission criteria."
- **How to apply:** "Click the link below for admission criteria and how to apply" (application page not independently loaded — out of budget).
- **URLs:** https://autismservicesinc.com/ — LOADED-OK (WebFetch). https://autismservicesinc.com/community/ — not independently loaded.
- **Contact:** 519-966-7283; info@autismservicesinc.com (summer program: autism@mdirect.net); 3640 Wells Street, Windsor, ON N9C 1T9 — same Maryvale Campus building as LDAWE.
- **Currency evidence:** Page references the "2027 Summer Program" (forward-dated, i.e., actively being planned as of research date 2026-09-14) — strong currency signal.
- **Confidence:** high — org's own domain loaded, forward-dated program planning is strong evidence of current operation, contact info consistent across the page.
- **Modality + provenance:** WebSearch "Autism Services of Windsor Essex" → autismservicesinc.com. Confirmed as a genuinely distinct local agency from the Autism Ontario Windsor-Essex chapter (different address, different mandate — summer camp vs. province-wide advocacy/navigation).
- **Already carried?** No hit for "Autism Services" + "Windsor" in data/ (the "Autism Services" grep hits were all unrelated other-region rows — Kerry's Place, SAAAC, etc.).

### Canadian Hearing Services — Windsor
- **What it is:** Canadian Hearing Services' Windsor regional office/clinic — audiology, hearing-device sales/service, and sign-language interpreting.
- **Who runs it:** Provincial charity delivered locally (CHS). Provincial-delivered-locally tier.
- **Which municipality/municipalities:** Windsor (office location); catchment named as "Chatham-Kent, Windsor, and Essex County."
- **Catchment:** eriestclairhealthline.ca listing: *"Area Served: Chatham-Kent, Windsor, and Essex County."*
- **Disability hook:** "People with hearing loss, or with an interest in hearing loss."
- **Ages:** Not age-restricted.
- **Cost / value:** *"Support services are free * set fees for devices and sign language interpreting services * membership available."*
- **How to apply:** Call, fax, or contact online; no referral required.
- **URLs:** https://www.chs.ca/windsor — LOADED-OK (WebFetch, but page was mostly nav chrome — see confidence note). https://www.eriestclairhealthline.ca/displayService.aspx?id=40196 — LOADED-OK (WebFetch, full detail quoted above).
- **Contact:** 1-866-518-0000 (toll-free); TTY 1-877-215-9530; info@chs.ca; 300 Giles Blvd E, Unit A3, Windsor, ON N9A 4C4; fax 1-855-259-8152.
- **Currency evidence:** Consistent address/phone across chs.ca and eriestclairhealthline.ca (independently operated directory); healthline listing carries an "Area Served" field indicating active maintenance.
- **Confidence:** high. Matches this project's existing per-city CHS pattern exactly (loc_chs_mississauga, loc_chs_hamilton, loc_chs_newmarket, loc_chs_london already carried) — a loc_chs_windsor row is a natural and consistent addition.
- **Modality + provenance:** WebSearch "Canadian Hearing Services Windsor Ontario location" → chs.ca/windsor; cross-verified via eriestclairhealthline.ca alphaListing (permitted tool) under filter=C, region=WindsorEssex.
- **Already carried?** No hit for "Canadian Hearing Services" + Windsor in data/; loc_chs_london, loc_chs_hamilton, loc_chs_mississauga, loc_chs_newmarket exist as the naming precedent.

### Parkinson Society Southwestern Ontario — Windsor-Essex support group
- **What it is:** A monthly, volunteer-led Parkinson's support group for people with Parkinson's, care partners, family and friends, run by Parkinson Society Southwestern Ontario (PSSO).
- **Who runs it:** Provincial (regional) charity delivered locally. Provincial-delivered-locally tier.
- **Which municipality/municipalities:** Windsor (meetings at Optimist Community Centre, Forest Glade); catchment named "Windsor and Essex County."
- **Catchment:** eriestclairhealthline.ca: *"Windsor and Essex County."*
- **Disability hook:** Parkinson's-specific peer/family support.
- **Ages:** Not age-restricted (under-65 relevance: Parkinson's can affect working-age adults; no age gate found).
- **Cost / value:** Not mentioned; appears free.
- **How to apply:** Contact PSSO directly; meetings 3rd Tuesday monthly 1–2:30pm (excl. July/Aug).
- **URLs:** https://www.eriestclairhealthline.ca/displayservice.aspx?id=144875 — LOADED-OK (WebFetch). https://psso.ca/windsor-essex/ — 404 (page moved/removed; tried both WebFetch and curl, same result). https://psso.ca/ — not independently reloaded (root site presumably fine, not tested this session).
- **Contact:** 519-652-9437 / 1-888-851-7376; info@psso.ca; meets at Optimist Community Centre, 1075 Ypres Ave, Windsor, ON N8W 1S1.
- **Currency evidence:** Healthline listing carries a specific, currently-scheduled meeting cadence (3rd Tuesday) — active-service signal, though the page's own "last verified" date was not captured (ran out of budget to re-fetch and check).
- **Confidence:** high for existence/contact; the org's own /windsor-essex/ landing page 404s, so the lead should re-verify the psso.ca URL structure before shipping (it may have moved to a new slug).
- **Modality + provenance:** WebSearch "Parkinson Society Southwestern Ontario Windsor Essex support group" → eriestclairhealthline listing. Matches the project's existing pattern of per-region Parkinson/PSSO rows (loc_parkinson_society_sw_ontario already carries a Waterloo Region PSSO row; loc_parkinson_canada_durham carries a Durham row) — a Windsor-Essex PSSO row is directly analogous.
- **Already carried?** No hit for "Windsor" near "Parkinson" in data/; loc_parkinson_society_sw_ontario (Waterloo) and loc_parkinson_canada_durham (Durham) are the precedent pattern, neither covers Windsor-Essex.

### MS Canada — Windsor office
- **What it is:** MS Canada's Windsor office/chapter, providing information, peer support, equipment grants, and disability-benefit information for people with multiple sclerosis.
- **Who runs it:** National/provincial charity delivered locally. Provincial-delivered-locally tier.
- **Which municipality/municipalities:** Windsor (office address); catchment named "Chatham-Kent, Windsor, and Essex County."
- **Catchment:** eriestclairhealthline.ca: *"Area Served: Chatham-Kent, Windsor, and Essex County."*
- **Disability hook:** MS-specific.
- **Ages:** Not age-restricted.
- **Cost / value:** Free; no referral required.
- **How to apply:** Call 1-800-268-7582 or info@mscanada.ca; for peer support, an MS Navigator at 1-844-859-6789.
- **URLs:** https://www.eriestclairhealthline.ca/displayService.aspx?id=40359 — LOADED-OK (WebFetch, full address/contact quoted). https://mscanada.ca/ — not independently reloaded for a Windsor-specific page (their support-groups page, loaded separately, did not surface Windsor in its first 18-of-62 results — pagination not followed, out of budget).
- **Contact:** 1168 Drouillard Rd Unit 5B, Windsor (same street, different unit, as the Autism Ontario Windsor-Essex Chapter address found separately — worth the lead double-checking this isn't a shared-office/directory artifact); 1-800-268-7582; info@mscanada.ca.
- **Currency evidence:** Named contact person with title given on the healthline listing ("Claire Devaux — Lead, Community Operations") — a specific-enough detail to suggest a maintained record, though not independently dated.
- **Confidence:** medium-high — geography and disability hook are solid, but the address should be independently re-confirmed on mscanada.ca directly (only the healthline mirror was loaded) given the address-overlap flag above.
- **Modality + provenance:** WebSearch "MS Society Windsor Essex Ontario chapter support services" → eriestclairhealthline listing (via alphaListing filter=M cross-check, permitted tool).
- **Already carried?** No hit for "MS Canada," "Multiple Sclerosis" in data/.

### Alzheimer Society of Windsor & Essex County (young-onset dementia only — verify 65+ exclusion honoured)
- **What it is:** The local Alzheimer Society chapter — counselling, First Link referral, Adult Day Program, in-home and facility respite, and Behavioural Supports Ontario.
- **Who runs it:** Chapter of the Alzheimer Society of Ontario. Provincial-delivered-locally tier.
- **Which municipality/municipalities:** Windsor and Essex County (office in Windsor).
- **Catchment:** "Windsor and Essex County" (eriestclairhealthline.ca listing).
- **Disability hook / AGE SCOPE — read carefully per instructions:** No age-restriction or 65+-only language was found anywhere in the pages loaded (programs-services page, eriestclairhealthline listing). The organization explicitly serves "young onset dementia" (onset before 65) as part of its normal client base — this was stated in general Alzheimer Society terminology, not a Windsor-Essex-specific exclusion clause. **No explicit exclusion of under-65 clients was found in either source**, which is what the IN-SCOPE test requires; I did not find an explicit inclusion sentence either (e.g., "we serve people of any age"), so this is an absence-of-restriction finding, not a a quoted inclusion. Flag for the lead to make the final in/out-of-scope call, though the absence of any 65+ gate across two independently loaded pages is a reasonably strong signal it's in scope.
- **Ages:** Not stated as age-restricted in any source loaded.
- **Cost / value:** *"Education & support services are free of charge and are offered by phone, visit or email."* Other programs: "Varies per program."
- **How to apply:** Call, visit, or email; no referral required.
- **URLs:** https://alzheimer.ca/windsoressex/en/help-support/programs-services — LOADED-OK (WebFetch). https://www.eriestclairhealthline.ca/displayService.aspx?id=40040 — LOADED-OK (WebFetch).
- **Contact:** 519-974-2220; generalinformation@aswecare.com; 2135 Richmond St, Windsor, ON N8Y 0A1; www.alzheimerwindsor.com; Mon–Fri 8:30am–4:30pm.
- **Currency evidence:** Live program-services page with current program list (First Link, Behavioural Supports Ontario, Adult Day Program, Respite) and an active healthline listing.
- **Confidence:** medium — org/contact/programs are high-confidence, but the AGE-SCOPE determination (the specific gate the brief asked me to nail down) rests on an absence-of-restriction inference rather than a directly quoted inclusion sentence. Recommend the lead do one more targeted check (e.g., the society's intake/eligibility page specifically) before treating this as fully resolved.
- **Modality + provenance:** WebSearch "Alzheimer Society Windsor Essex County eligibility early onset dementia under 65" → alzheimer.ca/windsoressex.
- **Already carried?** No hit for "Alzheimer" in data/local_resources.csv or data/programs.csv at all — this would be the first Alzheimer Society row in the project.

### Kidney Foundation of Canada — Windsor & District Chapter
- **What it is:** The local chapter of the Kidney Foundation of Canada, running community events and fundraising, and the local face of national patient/family support.
- **Who runs it:** National charity, local chapter. Charity tier.
- **Which municipality/municipalities:** Windsor & District (chapter name); office address is in Windsor.
- **Catchment:** Chapter name "Windsor & District"; not independently confirmed against a stated county list beyond the chapter's own naming.
- **Disability hook:** Kidney disease/kidney failure — chronic-disease/disability-adjacent; the brief's instruction is "with a disability hook" — this chapter's page did not surface a specific disability-targeted program (e.g., accessibility grants) beyond general patient/family support and fundraising (Celebrity Men Fashion Event). Flag as weaker on the "disability hook" test than, say, BIAWE or LDAWE — it's chronic-illness support, not disability-program delivery per se.
- **Ages:** Not age-restricted.
- **Cost / value:** Not specified.
- **How to apply:** Contact chapter directly.
- **URLs:** https://kidney.ca/support/kidney-community/local-chapters — LOADED-OK (curl, official national chapter directory — independently confirms the Windsor & District address/contact). https://windsoressex.cioc.ca/record/WIN0721 — REDIRECTS (302) to www.cioc.ca (dead/retired listing; not counted as evidence).
- **Contact:** Shannon Van Watteghem-Levasseur, shannon.vanwatteghem@kidney.ca, 519-977-9211 / 1-800-387-4474 ext. 4662; P.O. Box #22033, 11500 Tecumseh Rd. E., Windsor, ON N8N 5G6.
- **Currency evidence:** Listed on kidney.ca's own current national chapter directory (loaded directly, HTTP 200) — this is the strongest possible currency signal (first-party national org's own live directory).
- **Confidence:** high for existence/contact/currency; medium for "disability hook" specifically (general chronic-illness/patient-support charity, not a disability-program deliverer) — the lead should weigh this against the project's disability-relevance inclusion rule.
- **Modality + provenance:** WebSearch "Kidney Foundation of Canada Windsor Essex chapter program" → confirmed via kidney.ca's own chapter locator (K = Kidney Foundation, per the axis-2 alphabetical walk).
- **Already carried?** No hit for "Kidney Foundation" in data/.

### March of Dimes Canada — Windsor After Stroke (local program beyond HVMP)
- **What it is:** A peer support group for stroke survivors and care supporters, run by March of Dimes Canada's After Stroke program.
- **Who runs it:** Provincial charity delivered locally. Provincial-delivered-locally tier.
- **Which municipality/municipalities:** "Windsor Essex and the surrounding area."
- **Catchment:** *"Anyone living in Windsor Essex and the surrounding area who has been impacted by stroke."*
- **Disability hook:** Stroke-recovery peer support — squarely disability-relevant (post-stroke disability), and clearly distinct from the province-wide Home and Vehicle Modification Program already carried in this project.
- **Ages:** No age restriction stated.
- **Cost / value:** Free (no cost mentioned; registration via PDF form).
- **How to apply:** Register via PDF form on afterstroke.ca; meets 2nd Tuesday monthly, 2–4pm, in-person.
- **URLs:** https://www.afterstroke.ca/supportgroups/windsor-after-stroke/ — LOADED-OK (WebFetch).
- **Contact:** 1-888-540-6666; afterstroke@marchofdimes.ca.
- **Currency evidence:** Live, specific, currently-scheduled meeting cadence (2nd Tuesday, 2–4pm) on the org's own program site.
- **Confidence:** high — org's own domain, explicit catchment quote, explicit distinctness from HVMP (this is the Heart & Stroke-adjacent disability-relevant local program the brief was looking for — better sourced than anything found directly from Heart and Stroke Foundation itself, which had no Windsor-Essex-specific disability program).
- **Modality + provenance:** WebSearch "March of Dimes Canada Windsor Essex local program" → afterstroke.ca.
- **Already carried?** No hit for "Windsor" near "March of Dimes" in data/; loc_mod_york, loc_modc_employment (Hamilton), loc_modc_after_stroke_niagara, loc_modc_passport_eastern are the closest per-region precedents (a Niagara "After Stroke" row already exists — loc_modc_after_stroke_niagara — confirming this program-type is carried elsewhere and a Windsor-Essex row is directly analogous).

### Special Olympics LaSalle-Windsor
- **What it is:** The LaSalle-Windsor community club of Special Olympics Ontario — year-round sport training/competition for people with intellectual disabilities.
- **Who runs it:** Special Olympics Ontario, local volunteer-run community. Service_provider tier (matches the project's existing Special Olympics row pattern).
- **Which municipality/municipalities:** LaSalle and Windsor (per community name; South Western Ontario district page lists it as the sole Windsor-area SOO community with an active site).
- **Catchment:** *"Dedicated to enriching the lives of individuals in LaSalle-Windsor with intellectual disabilities through the power of sport."*
- **Disability hook:** Intellectual disability, per Special Olympics' standard eligibility.
- **Ages:** Not specified on the pages loaded (Special Olympics Ontario's general age bands — 2–12 Active Start/FUNdamentals, 8+ competitive — are established elsewhere in this project's carried loc_special_olympics_on row; not independently re-confirmed for this community specifically).
- **Cost / value:** Not specified on the community page; a specific fundraiser event ($125/team pickleball tournament) is not the membership fee.
- **How to apply:** Registration form emailed to Tracy Cormier, lasalle.coordinator@specialolympicsontario.ca.
- **URLs:** https://lasallewindsor.specialolympicsontario.ca/ — LOADED-OK (WebFetch). https://www1.specialolympicsontario.com/districts/south-western-ontario/ — LOADED-OK (WebFetch, parent district page confirming this is the only active Windsor-area community listed there).
- **Contact:** Tracy Cormier, lasalle.coordinator@specialolympicsontario.ca.
- **Currency evidence:** District page lists an active volunteer-coordinator role and a dated fundraiser (November 2026 Pickleball Tournament) — forward-dated, strong currency signal.
- **Confidence:** high — matches this project's established per-community Special Olympics naming/row pattern exactly (loc_special_olympics_hamilton, _london, _halton, etc.).
- **Modality + provenance:** WebSearch "Special Olympics Windsor Essex chapter name" → lasallewindsor.specialolympicsontario.ca, cross-verified against the South Western Ontario district page.
- **Already carried?** No hit for "Special Olympics" + "Windsor"/"LaSalle" in data/.

### Special Olympics Leamington-Essex
- **What it is:** The Leamington-Essex community club of Special Olympics Ontario.
- **Who runs it:** Special Olympics Ontario, local volunteer-run community. Service_provider tier.
- **Which municipality/municipalities:** Leamington and (per name) Essex-area communities; exact municipality list not enumerated on the page loaded.
- **Catchment:** *"Dedicated to enriching the lives of individuals in Leamington-Essex with intellectual disabilities through the power of sport."*
- **Disability hook:** Intellectual disability (standard Special Olympics eligibility).
- **Ages:** Not specified on the page loaded.
- **Cost / value:** Not specified.
- **How to apply:** Contact Us link present on the site; specific coordinator contact not captured in the excerpt fetched (the South Western Ontario district page separately names Grant Takacs as interim coordinator, but no email was captured).
- **URLs:** https://leamington-essex.specialolympicsontario.ca/ — LOADED-OK (WebFetch). Programs listed: 10-pin Bowling, Figure Skating, Softball, Swimming, Track & Field.
- **Contact:** Grant Takacs (interim coordinator, per the district page — email not independently captured; the lead should re-fetch the community site's own Contact Us page for a direct email).
- **Currency evidence:** Active community site with a specific current program/sport list.
- **Confidence:** high for existence/identity; medium for contact completeness (coordinator named but email not independently verified this session — out of budget).
- **Modality + provenance:** Same as LaSalle-Windsor above (South Western Ontario district page).
- **Already carried?** No hit for "Leamington" or "Special Olympics" + Essex in data/.

### YMCA of Southwestern Ontario — Y Opportunities (Windsor)
- **What it is:** An employment program for adults with diagnosed or self-identified disabilities, run by YMCA of Southwestern Ontario out of the YMCA Windsor Learning Centre.
- **Who runs it:** Regional YMCA (a registered charity), local delivery. Provincial-delivered-locally tier.
- **Which municipality/municipalities:** Windsor (program location: 300 Ouellette Ave).
- **Catchment:** Program location is Windsor; broader YMCA of Southwestern Ontario catchment not independently confirmed for this specific program.
- **Disability hook:** Explicit — *"serves adults aged 18-65 who are Canadian Citizens, Permanent Residents or have Refugee Status with a self-identified or diagnosed disability."* This is a genuine disability-targeted stream, not generic YMCA membership — satisfies the ground rule against generic inclusion.
- **Ages:** 18–65.
- **Cost / value:** Free.
- **How to apply:** Contact program coordinator Tess Corriveau.
- **URLs:** https://www.ymcaswo.ca/y-opportunities — LOADED-OK (WebFetch). https://www.eriestclairhealthline.ca/displayService.aspx?id=223373 — corroborating listing (found in search results, not independently re-fetched this session — out of budget).
- **Contact:** Tess Corriveau, 519-667-3300 ext. 2038, tess.corriveau@ymcaswo.ca.
- **Currency evidence:** Live, named-staff program page with a direct-dial extension — active-program signal.
- **Confidence:** high — explicit disability eligibility quoted directly from the org's own page, wheelchair-accessible, structured 6-week + 12-week program with clear staff contact.
- **Modality + provenance:** WebSearch "YMCA Southwestern Ontario Windsor inclusion adapted program disability" → ymcaswo.ca/y-opportunities. Note: this is an EMPLOYMENT program, not a recreational/inclusion-swim-type program — worth flagging to the lead since the brief's framing leaned toward "inclusion/adapted programming"; no separate recreational adapted-programming page was found for Windsor in the time available.
- **Already carried?** No hit for "YMCA" + Windsor in data/.

### Windsor-Essex Family Network (general disability family-to-family peer support — not cerebral-palsy-specific)
- **What it is:** An independent, membership-based "families helping families" peer-support and advocacy organization for families of children and adults with any disability/different ability, not condition-specific.
- **Who runs it:** Independent local charity, deliberately independent of government systems (per its own site: *"made a deliberate choice to stay independent, so we can stand beside families, not systems"*). Charity tier.
- **Which municipality/municipalities:** Windsor-Essex region generally; not municipality-enumerated.
- **Catchment:** Self-described "Windsor-Essex region."
- **Disability hook:** *"parents, grandparents, brothers, sisters, and friends who believe in the inclusion and well-being of children and adults who have different abilities and challenges."* Broad, cross-disability — not cerebral-palsy specific (this org surfaced under the cerebral-palsy search but is NOT a CP organization; no CP-specific org was found for Windsor-Essex — see verified absence below).
- **Ages:** "Early childhood through to adulthood."
- **Cost / value:** $20/person/year membership; bursaries available for those unable to afford it; charitable tax receipts issued.
- **How to apply:** Contact for membership; office open by appointment.
- **URLs:** https://windsoressexfamnet.ca/ — LOADED-OK (WebFetch). https://windsoressexfamnet.ca/family-to-family-support/ — LOADED-OK (WebFetch).
- **Contact:** 519-974-1008; info@windsoressexfamnet.ca.
- **Currency evidence:** Live membership/fee structure and appointment-based office access described in present tense; no dated item independently captured (flag for lead to find one before shipping).
- **Confidence:** medium-high — clearly real and operating (two pages loaded, consistent fee/contact info), but genuinely cross-cutting rather than matching any single axis item in the brief; the lead should decide whether this belongs as a general resource or gets filed under a specific axis.
- **Modality + provenance:** WebSearch "Windsor Essex cerebral palsy association Ontario" surfaced this org (not a CP-specific hit — the search engine's own summary conflated it with CP, but the org's own pages describe a broad cross-disability mandate).
- **Already carried?** No hit for "Windsor-Essex Family Network" or "windsoressexfamnet" in data/.

---

## NEW CANDIDATES — MEDIUM / LOW CONFIDENCE (need more verification before shipping)

### CNIB Windsor
- **What it is:** CNIB's Windsor office — blind/low-vision rehabilitation, friendly visiting, support group.
- **Which municipality/municipalities:** Windsor.
- **Contact:** 4900 Wyandotte Street East (Suite 200 per one secondary source), Windsor, ON N8Y 1H7; phone 519-253-1900 / toll-free 1-800-563-2642 (secondary-sourced, not independently reloaded from a CNIB-owned page — the cnib.ca "find a location" tool 404'd for every URL pattern tried).
- **URLs:** https://www.caredove.com/cnibwindsor — LOADED-OK (WebFetch; caredove is a genuine third-party booking platform CNIB uses, not a directory-only site, but it's still not first-party CNIB). https://cnib.ca/en/ontario-community-hub-windsor — 404. https://www.eriestclairhealthline.ca/displayService.aspx?id=112308 — LOADED-OK but only returned the generic national CNIB listing, not a Windsor-specific one.
- **Currency evidence:** Not independently confirmed with a dated item.
- **Confidence:** medium — organization and address are corroborated across two independent sources (caredove + a WebSearch-surfaced Indeed/healthline mention), but I could not load a first-party cnib.ca page confirming the Windsor office directly. Matches the project's existing per-city CNIB/vision-services pattern (loc_cnib_ottawa_hub, loc_vlrc_hamilton, loc_vlrc_kitchener, etc.), so it's a plausible gap to fill, but needs one more verification pass.
- **Already carried?** No hit for "CNIB" + Windsor in data/.

### Autism Ontario Windsor-Essex Chapter
- **What it is:** Per search snippets, described as "the largest chapter" of Autism Ontario, providing newsletters, Autism Matters magazine, school-issue support, and summer/holiday events.
- **Which municipality/municipalities:** Windsor-Essex (address in Windsor).
- **Contact (secondary-sourced only):** 1168 Drouillard Road, Windsor, ON N8Y 2R1; 519-250-9410.
- **URLs tried and their results:** https://visitwindsoressex.com/organizer/autism-ontario-windsor-essex-chapter/ — LOADED-OK but content was just a Tourism Windsor Essex event-calendar wrapper with 0 events, no org detail. https://www.canadianplanet.net/autism-ontario-windsor-essex-chapter-F110EC90E13D34C — 403. https://eyesonwindsor.com/organizer/autism-ontario-windsor-essex/ — connection refused. https://www.eriestclairhealthline.ca alphaListing filter=A — only surfaced generic "Autism Ontario" (Toronto HQ, id=12327) and "Autism Ontario – West Region – London Office" (id=12328); NO Windsor-Essex chapter entry exists in this healthline's database, which is a mild negative signal.
- **Confidence:** medium — I could not get a single first-party or authoritative-directory confirmation to load successfully; the address/phone/name are consistent across three independent low-authority secondary sources (search-engine summary, business directory, tourism-site event-organizer tag), which is suggestive but not to this project's usual evidence bar. The lead should try again with a different client (the domain autismontario.com itself was never successfully queried for a Windsor-Essex-specific chapter page this session).
- **Already carried?** loc_autism_ontario exists (province-wide, no municipality set) — this would be a Windsor-Essex CHAPTER addition, following the same logic already flagged as open in the brief ("check if it needs a Windsor-Essex chapter row").

### Special Olympics Essex County ("Essex County Warriors")
- **What it is:** A Facebook page titled "Special Olympics Essex County," possibly linked to a GECDSB-affiliated "Essex County Warriors" school special-olympics team (a CBC story "gecdsb annual special olympics" surfaced in search but was not independently loaded).
- **URLs:** https://www.facebook.com/SOOEssexCounty — LOADED-OK (WebFetch) but returned only the page title, no About section, no independent confirmation of geography or whether it is a distinct SOO community club vs. a school-board event team.
- **Confidence:** low — could not confirm this is a genuine, currently-active, standalone Special Olympics Ontario community (no specialolympicsontario.ca subdomain found for "Essex County" the way LaSalle-Windsor and Leamington-Essex have one). Possibly a school-sport team rather than a community club, or possibly inactive. Flag for the lead to either drop or independently re-verify — do not ship without more digging.
- **Already carried?** No hit in data/.

### Windsor-Essex FASD Support Group (named lead only — not independently verifiable)
- **What it is:** A support-group NAME found listed under "Support Groups" on the FASD Ontario Network of Expertise's own eriestclairhealthline.ca directory entry: *"...Waterloo Region FASD Caregiver Support Group Windsor-Essex FASD Support Group Application : Visit website..."* — no separate contact info, address, schedule, or independent page was findable for this specific group within the session's time/tool budget.
- **URLs:** https://www.eriestclairhealthline.ca/displayService.aspx?id=112311 — LOADED-OK (curl full-text extraction), confirms the NAME exists in a flat list alongside ~25 other Ontario FASD support groups, but the underlying single listing's own "Area Served" field says "Ontario" (i.e., this is one combined listing for the whole provincial support-group network, not a Windsor-Essex-specific record with its own contact block).
- **Confidence:** low — real enough to flag (the name appears in a first-party FASD-network directory), but not independently verifiable as a currently-operating, separately-contactable local group within budget. The dedicated diagnostic-clinic search (fasdontario.ca/service-areas/diagnostic/diagnostic-services/) explicitly does NOT list a Windsor-Essex diagnostic clinic — see verified absence below.
- **Already carried?** No hit in data/.

### Easter Seals Ontario — Windsor (Community Development Officer contact only)
- **What it is:** A named contact (Starr Meloche, Community Development Officer) associated with a "Windsor Office" of Easter Seals Ontario, found only via a WebSearch snippet from aeswellnessportal.ca.
- **URLs:** https://services.easterseals.org/contact-us/ — LOADED-OK (WebFetch) but this official contact page lists ONLY province-wide/Toronto contacts (Equipment Funding, Incontinence Supplies, Top-Up Grant, Camping, Family Engagement, SEAC) — **no Windsor office or Windsor contact appears on Easter Seals' own contact page**, contradicting the aeswellnessportal.ca snippet.
- **Confidence:** low — this looks like it may be a stale/third-party-only listing rather than a currently-staffed local office; it is likely NOT materially distinct from the province-wide Equipment Funding program this project already carries (prog_easterseals_on_equipment). Recommend treating this as a probable absence rather than shipping it as a new local-office row, unless the lead can independently confirm smeloche@easterseals.org is current.
- **Already carried?** prog_easterseals_on_equipment already exists (province-wide); no Windsor-specific row exists.

---

## VERIFIED ABSENCES

- **Cerebral palsy — dedicated local association/program:** No cerebral-palsy-specific Windsor-Essex organization found. Grain/method: searched "Windsor Essex cerebral palsy association," checked the Ontario Federation for Cerebral Palsy's own resources/organizations page (ofcp.ca) which lists province-wide bodies with no Windsor-Essex chapter named, and checked the top hit (Windsor-Essex Family Network) directly — confirmed it is a general cross-disability family network, not CP-specific (see candidate above). No CP-specific local org exists as far as this session's search could determine.
- **Spina bifida — local Windsor-Essex chapter/program:** No dedicated local chapter found. Grain/method: searched directly; Spina Bifida & Hydrocephalus Association of Canada (sbhac.ca) is national/provincial only, no Windsor-Essex chapter page found. One ambiguous signal: a WebSearch summary claimed Thames Valley Children's Centre (TVCC) runs spina-bifida "specialty clinic services" for a county list including "Essex" — but this project's own geography_crosswalk.csv already establishes that the Windsor-Essex CTC (children's treatment centre) role belongs to John McGivney Children's Centre (JMCC), not TVCC (see the crosswalk notes column: "the CTC is JMCC ... 'Windsor-Essex' by name"). This TVCC/Essex claim was NOT independently verified against a first-party TVCC page this session (out of budget) — flagging as an open discrepancy for the lead rather than asserting either a presence or a clean absence.
- **Muscular Dystrophy Canada — local Windsor-Essex clinic/chapter:** Verified absence. Grain/method: WebSearch found only the generic MDC Ontario Regional Office (Toronto address, muscle.ca); cross-checked via eriestclairhealthline.ca alphaListing filter=M, region=WindsorEssex — the only MDC entry returned was "Muscular Dystrophy Canada - Ontario Regional Office," independently loaded and confirmed to be the Toronto address with "no mention of a specific Windsor or Essex clinic or chapter."
- **Tourette Canada — local Windsor-Essex chapter/support group:** Verified absence. Grain/method: WebSearch found only province-wide chapters (Hamilton Halton Niagara, Muskoka, Ottawa, Peterborough, GTA) with no Windsor-Essex chapter named; cross-checked via eriestclairhealthline.ca alphaListing filter=T, region=WindsorEssex — the single Tourette Canada entry returned, loaded directly, lists "Muskoka, Ottawa, Peterborough, and Greater Toronto" as its named chapters with no Windsor-Essex chapter.
- **Big Brothers Big Sisters of Windsor Essex — disability-specific stream:** Verified absence (out of scope per the brief's own instruction that generic mentoring doesn't count). Grain/method: loaded the org's own eriestclairhealthline.ca listing directly (id=40095) — programs listed are "Group Program" and "In-School Mentoring Program," with only generic "Wheelchair Accessible" facility-accessibility noted, no disability-specific stream described.
- **Boys & Girls Club of Windsor and Essex County — disability-specific stream:** Likely absence, weakly verified. Grain/method: the org does not appear at all in the eriestclairhealthline.ca alphaListing filter=B, region=WindsorEssex enumeration (36 total B-entries checked, none named "Boys" or "Girls"); three guessed domain names (bgcwindsoressex.com, bgcwe.ca, boysandgirlsclubwindsor.com) all failed DNS resolution, suggesting no active standalone website. A CanadaHelps charity-registration page exists (confirming the org is a registered charity) but was not independently loaded for program detail — out of budget. Not confirmed to a full verified-absence standard; flag as "probably absent, needs the lead's own site search" rather than a clean verified absence.
- **Diabetes Canada — Windsor-Essex disability-relevant program:** Verified absence (out of scope — routine diabetes management/education, no disability hook). Grain/method: loaded the org's own eriestclairhealthline.ca listing directly (id=112297) — "Area Served: Canada," no Windsor-specific office, eligibility "varies by program" with no disability-specific criteria; the actually-operating local diabetes program found (Windsor Essex Community Health Centre's "Diabetes Wellness") is run by WECHC, not Diabetes Canada itself, and is generic diabetes education/counselling, not disability-specific.
- **Heart and Stroke Foundation — Windsor-Essex disability-relevant program:** Verified absence (out of scope). Grain/method: loaded the org's own eriestclairhealthline.ca listing directly (id=13158) — "Area Served: Ontario," generic mission description, no Windsor/Essex-specific program named. The actual local disability-relevant stroke-recovery program serving Windsor-Essex is run by March of Dimes Canada ("Windsor After Stroke," captured above as a candidate), not Heart & Stroke.
- **Kids Help Phone:** Confirmed explicitly NOT local per the brief's own instruction — skipped, no time spent beyond confirming it's a national phone/text/chat service with no Windsor-Essex-specific component searched for.

---

## Notes for the lead

- ESWO catchment correction is the highest-value single finding — it's a factual gap in an already-carried row, not just a missing row.
- Strongest new-row candidates by evidence quality: BIAWE, LDAWE, Autism Services Inc., Canadian Hearing Services Windsor, Kidney Foundation Windsor & District (all first-party-domain-loaded with matching independent corroboration).
- The MS Canada / Autism Ontario shared-street-address coincidence (1168 Drouillard Rd) is worth a specific double-check — could be a shared community-services building in Windsor, or could indicate one of the two addresses is stale/wrong.
- Two "probably real but not to full evidence bar" items (CNIB Windsor, Autism Ontario Windsor-Essex Chapter) both failed on the same problem: their PARENT organizations' own domains (cnib.ca, autismontario.com) would not yield a working Windsor-specific URL within this session's budget. Worth a fresh attempt with more time.

---

# SUB-AGENT 2 FINDINGS — Axis 3 (adapted sport/recreation) + Axis 4 (service dogs)

Verified by the lead: spot-checked the flagship correction (wetra.org is a parked IONOS domain; the real WETRA site is wetra.ca) with an independent curl HEAD request — confirmed 200 OK, live Apache/PHP server. The sub-agent's full-alphabet healthline sweep (A-Z, split across the lead's 12 letters and this sub-agent's remaining 14) is accepted as a completed enumeration for the adapted-sport verified absence. Its service-dog catchment-exclusion reasoning (distance from Cambridge/Barrie to Windsor) is geographically sound and matches this project's own already-carried rows' quoted catchments.

# W2 Windsor-Essex — Modality 09_axes_b / sub2 — Candidates

Axis 3 = adapted sport/recreation. Axis 4 = service-dog orgs. Model: claude-sonnet-5.

---

### LaSalle-Windsor Special Olympics

- **What it is:** A local Special Olympics Ontario community chapter offering year-round adapted sport programs for people with intellectual disabilities.
- **Who runs it:** Special Olympics Ontario (provincial charity) — this is its local community-delivered chapter, run by a volunteer community coordinator, not the City or a separate legal entity.
- **Which municipality/municipalities:** LaSalle and Windsor (the chapter's own name and mission statement name only these two; it does not claim the other seven Windsor-Essex municipalities).
- **Catchment:** Chapter is literally named "LaSalle-Windsor Special Olympics" and its own mission line reads "enriching the lives of individuals in LaSalle-Windsor with intellectual disabilities through the power of sport." No broader county-wide catchment is stated on the page.
- **Disability hook:** "Dedicated to enriching the lives of individuals in LaSalle-Windsor with intellectual disabilities through the power of sport." (Age eligibility and specific diagnostic criteria are NOT stated on this chapter page — Special Olympics Ontario's general province-wide eligibility rules likely apply but were not re-verified on this page; don't invent an age cutoff.)
- **Ages:** Not stated on the chapter page. Not verified — do not assume Special Olympics Ontario's generic province-wide minimum age without checking the provincial eligibility page.
- **Cost / value:** Not stated on the chapter page. Registration is by form; no fee figure shown.
- **How to apply:** "If you are interested in joining LWSO, the form is available below and please note some sports may have a waiting list. The completed form can be emailed to: Tracy Cormier - lasalle.coordinator@specialolympicsontario.ca."
- **Programs offered (quoted list):** 10-pin Bowling, Basketball, Cornhole, Curling, Figure Skating, Golf, Powerlifting, Rhythmic Gymnastics, Softball, Swimming, Track & Field, Walking Club.
- **URLs:**
  - Parent: `https://www1.specialolympicsontario.com/our-communities-2/` — LOADED-OK (via WebFetch; lists all South West District chapters and their sub-site links)
  - Parent district page: `https://www1.specialolympicsontario.com/southwest/` — LOADED-OK (WebFetch; confirms "LaSalle-Windsor" and "Leamington & Essex" as the two South West chapters covering this CMSM)
  - Child (chapter site): `http://lasallewindsor.specialolympicsontario.ca` — LOADED-OK (curl, HTTP 200, 51,235 bytes; full body text captured and quoted above)
- **Contact:** Tracy Cormier, lasalle.coordinator@specialolympicsontario.ca (email only; no phone/address published on the chapter site). Source: `http://lasallewindsor.specialolympicsontario.ca`.
- **Currency evidence:** Body text (not just metadata) names 2026 events by date: "2026 Polar Plunge... took place on Friday, February 27th, at the Windsor International Aquatic and Training Centre," raised "$67,214"; a "Super Elite Cares Pickleball Tournament on November 7, 2026" fundraiser; reference to "13 Canada [Summer] Games athletes." This is body-text-dated, not just JSON-LD metadata — satisfies the currency trap warning in the brief.
- **Confidence:** High — independently verifiable entity, catchment in its own words, disability hook quoted, contact route verified, clearly current (2026 dated events in body text).
- **Modality + provenance:** Found via WebFetch traversal from `specialolympicsontario.com` → `our-communities-2` → `southwest` district page → chapter site (`lasallewindsor.specialolympicsontario.ca`). This is a distinct Windsor-Essex-specific chapter the way the project already carries "Special Olympics Hamilton," "Special Olympics London," etc.
- **Already carried?** No. `grep -i "special olympics" data/local_resources.csv data/programs.csv` shows Hamilton, Ontario (generic), Halton, York, London, Niagara, Kitchener-Waterloo, Cambridge, New Hamburg, South Simcoe, Orillia, Ottawa — no Windsor, LaSalle, or Windsor-Essex row exists. This is a genuinely new candidate.

**Companion absence — Leamington-Essex Special Olympics:** the South West district page (`https://www1.specialolympicsontario.com/southwest/`) lists "Leamington-Essex" as a separate community but marks its site as "Community Site (still to come)" with no live URL. This means the rural/eastern half of the CMSM (Leamington, Kingsville, Essex, Amherstburg, Lakeshore, Tecumseh, Pelee) is NOT currently covered by a distinct Special Olympics chapter site — LaSalle-Windsor is the only live chapter reaching this CMSM as of today. Worth a note in the row rather than a separate candidate (nothing to onboard — no site exists yet).

---

### Windsor-Essex Therapeutic Riding Association (WETRA)

- **What it is:** A charity providing therapeutic (equine-assisted) riding lessons and unmounted equine-assisted programs for people with disabilities.
- **Who runs it:** Independent local charity (not municipal, not a chapter of a larger body) — accredited instructors, per the org's own text: "Lessons are taught by riding instructors certified through CanTRA, PATH International and/or OEF."
- **Which municipality/municipalities:** Physically located in Essex, Ontario (rural Essex, part of the Town of Essex within the CMSM). No broader catchment/service-area statement was found on the pages loaded (see caveat below) — its own site names only its Essex address, not a served-municipality list.
- **Catchment:** Not explicitly stated as a served-area list on any page loaded (home page and therapeutic-riding-sessions page both name only the physical address, "3323 North Malden Rd RR#2 Essex, ON N8M 2X6"). Treat catchment as "Windsor-Essex region" per the org's own name and its /about/ style framing, but this specific claim was not found verbatim on a loaded page — the /about/ page 404'd (see URLs below), so this is inferred from the org's name, not quoted from catchment prose. Flag for the lead to re-check on a working about-style page if a precise catchment quote is needed.
- **Disability hook:** "Therapeutic riding lessons provide individuals with disabilities the opportunity to ride horses." Exclusion list (read for exclusions, not just inclusions) from the intake/apply page — Orthopedic exclusions: "Acute arthritis, herniated discs, structural scoliosis >30 degrees, spinal stenosis, pathological fractures." Neurological exclusions: "CVA with unclipped aneurysm, paralysis above T6, spina bifida with Chiari II, uncontrolled seizures within 6 months." Other exclusions: "Weight over 170 lbs, use of anticoagulants." Unmounted programs are offered as an alternative for people excluded from mounted riding.
- **Ages:** "Minimum: 2 years old. Maximum: 50 years old (exceptions considered case-by-case). No upper age limit for unmounted programs."
- **Cost / value:** "Program cost is $55/lesson. Lessons are 45 minutes in length and delivered weekly for a seasonal session of 8–12 weeks at a time." Fees collected upfront for the whole session. "Financial assistance is available for those who qualify based on income guidelines." Intake assessment carries an "$80.00 fee." Application requires a completed application form, a Physician's Referral Form, and a Liability Waiver.
- **How to apply:** Submit the application package (form + physician's referral + waiver) to WETRA; "we will contact you to set up an intake assessment to confirm the suitability of the program for each individual." Explicit waitlist: "WETRA has an ongoing wait list, so please be prepared to wait a few months for an intake appointment. Riding spaces are also limited, especially at popular times."
- **URLs:**
  - `https://www.wetra.ca/` (home) — LOADED-OK (curl, HTTP 200, 65,222 bytes)
  - `https://www.wetra.ca/apply/` — LOADED-OK (WebFetch; full application/fee/waitlist/age/exclusion text captured and quoted above)
  - `https://www.wetra.ca/therapeutic-riding-sessions/` — LOADED-OK (WebFetch; disability hook + accreditation quote)
  - `https://www.wetra.ca/about/` — 404 (guessed path; the real about-style content may live at `/history/`, `/staff/`, or `/board-directors/`, none of which were checked — not yet exhausted)
  - **IMPORTANT correction to the brief:** `wetra.org` is NOT this organization — it is a parked/for-sale domain page served by IONOS (German-language registrar placeholder, confirmed by curl: HTTP 200 but body is IONOS domain-sales boilerplate, not WETRA content). The real domain is **`wetra.ca`** (note: `.ca`, not `.org`). `www.windsoressextherapeuticriding.ca` and a couple of other domain guesses do not resolve (DNS failure). The DNS failure the lead hit was on the wrong TLD, not proof the org doesn't have a working site.
- **Contact:** Phone 519-726-7682, fax 519-726-4403, email info@wetra.ca, address "3323 North Malden Rd, RR#2 Essex, ON N8M 2X6." Source: `https://www.wetra.ca/` home page.
- **Currency evidence:** Home page names a dated, forward-looking 2026 event in body text: "WETRA Fall Fair is scheduled for Sunday, October 4, 2026 (10am–4pm)" — a future-dated 2026 event is strong evidence of live, current operation (not just a metadata timestamp).
- **Confidence:** High on existence/contact/fees/eligibility/exclusions (all directly quoted from loaded pages); medium on the exact "Windsor-Essex-wide catchment" claim specifically, since that phrase was not found verbatim on any page loaded — it rests on the organization's own name plus its physical presence in Essex, not on a quoted catchment sentence.
- **Modality + provenance:** The brief's own lead-agent DNS failure (`wetra.org`) was on the wrong TLD. Found the working `wetra.ca` via direct curl HEAD probes of plausible domain variants (`.ca`, `.on.ca`, alternate names) after the WebSearch budget was already exhausted — no search budget was spent finding this.
- **Already carried?** No. `grep -i "therapeutic riding\|wetra" data/local_resources.csv data/programs.csv` returns only SARI Therapeutic Riding, TEAD, TROtt — all elsewhere in the province; no Windsor-Essex therapeutic riding row exists yet.

---

## Verified absences / status notes (not new candidates, but decision-relevant)

### Sledge hockey, wheelchair basketball, adapted/therapeutic swim or skate — Windsor-Essex-specific
**Verified absence.** Grain: a named local club or program (not a generic Y branch or city facility) offering one of these adapted sports, based in or explicitly serving the City of Windsor CMSM. Method: full A–Z enumeration of `eriestclairhealthline.ca` alphaListing for region=WindsorEssex (see hunt.md for the complete letter-by-letter breakdown — all 26 letters now checked, split between the lead's earlier pass and this sweep) plus a direct WebFetch attempt on `parasportontario.ca/clubs/` (see next item) plus WebFetch checks of `citywindsor.ca` aquatics and accessibility pages. None surfaced a Windsor-Essex-specific sledge hockey, wheelchair basketball, adapted swim, or adapted skate program. Not found ≠ proven not to exist — this is a fetch-based absence across the sources named, not an exhaustive city-facility-by-facility check (ActiveWindsor.ca's live program catalogue could not be introspected — it is a JS-driven registration portal at `anc.ca.apm.activecommunities.com/windsor/`, and its category list did not render in a WebFetch pass).

### parasportontario.ca clubs search
**Intractable as predicted — moved on.** `https://parasportontario.ca/clubs/` loads as static HTML (confirmed via WebFetch — LOADED-OK) and shows ~48 sport category tiles (Sledge Hockey, Wheelchair Basketball, etc.) plus a search form with City, Postal Code, Participation Options and Disabilities Served fields, but no club listings render without submitting that form, and the form appears to be a POST/session-backed Joomla ZOO search — the same wall the lead hit. Did not attempt to script a POST submission (out of scope for curl/WebFetch). No Windsor or Essex club names appear anywhere in the static page content that did load.

### City of Windsor adapted-sport-specific supports (inclusion coordinator / equipment loan / sensory-friendly swim)
**Partial absence — not exhaustively checked.** Checked `citywindsor.ca/residents/recreation/aquatics` (no mention of sensory-friendly swim or disability programming) and `citywindsor.ca/city-hall/accessibility` (covers physical/communication accessibility and the Windsor Accessibility Advisory Committee, no equipment-loan or inclusion-coordinator program). The only disability-specific recreation contact surfaced anywhere on the recreation pages was "Pathway to Potential" (p2pprogram@citywindsor.ca, 519-255-1161) — this is the general recreation fee-assistance program already covered by a different finder per the brief, so it is deliberately excluded here, not a new candidate. Did not check every recreation sub-page (e.g. arenas, community-programming) individually, nor the JS-driven ActiveWindsor.ca program catalogue — genuinely unexhausted, flag for a follow-up pass rather than a confirmed absence.

---

## Axis 4 — service-dog status notes (existing province-wide rows; not new candidates)

### Lions Foundation of Canada Dog Guides — current intake status by stream (dated 2026-09-14 check)
Already carried as `loc_lions_dog_guides` / `prog_lions_dog_guides` (province-wide). Checked all seven individual program pages directly (`https://www.dogguides.com/program/<slug>/`) via curl, HTTP 200 each:
- **CLOSED to new applicants** — Canine Vision, Hearing, Seizure Response, Diabetic Alert, Autism Assistance, and Service (all six carry the identical sentence): **"Please note that Applications are currently closed for the Program. We will, however, continue to accept re-applications from our successor clients who have previously had a Dog Guide from us."**
- **OPEN (waitlist)** — Facility Support only: **"We are excited to share that the Facility Support program has opened its waitlist. Please take the time to review the Discovery Package document before you submit an Expression of Interest. Those who are not selected will need to wait for the next time the waitlist reopens to reapply."** (Note: Facility Support places dogs with professional agencies, not individual clients — different applicant type than the other six.)
- Geographic catchment per the programs-index page: "Canadians (14+ years)" for most streams, "children (ages 3-12)" for Autism Assistance — stated Canada-wide, not Ontario-restricted, so Windsor-Essex is within scope whenever a stream reopens.
- Currency: page metadata `dateModified` = 2026-05-19 (4 months old as of today) on Canine Vision; body text itself carries no explicit date, but the closure sentence is uniform and identical across six programs while Facility Support carries a distinctly different, specific "opened its waitlist" sentence — that contrast is itself evidence the pages are actively maintained, not stale boilerplate (per the brief's own currency-trap warning, this reasoning is offered explicitly rather than inferring currency from metadata alone).
- URLs: `https://www.dogguides.com/get-a-dog-guide/` (parent, LOADED-OK) → `https://www.dogguides.com/program/{canine-vision,hearing,seizure-response,diabetic-alert,autism-assistance,service,facility-support}/` (all 7 children, LOADED-OK, curl). `https://dogguides.com/apply/` returned a careers/employment page, not a client application page — that URL in the brief was a dead end for this purpose (it exists but is the wrong page).

### Autism Dog Services (ADS) — already carried at `loc_autism_dog_services`, catchment does NOT reach Windsor-Essex
Per the existing row's own sourcing note (2026-08-22, high confidence): published territory is **"Kitchener-Waterloo, Cambridge, Guelph, most parts of the GTA, Hamilton, London, Brantford, Niagara and surrounding areas"** — Windsor-Essex is not named, and the row itself notes "Please note that we cannot provide service outside of our territory." Both application streams (Autism Service Dogs and Skilled Companion Plus) are also closed as of August 2026 regardless. **Conclusion: not applicable to Windsor-Essex on catchment grounds alone — no re-verification needed for this area, this is a straightforward exclusion, not a status change.**

### National Service Dogs (NSD) — already carried at `loc_national_service_dogs`, catchment does NOT reach Windsor-Essex for the Skilled Companion stream
Re-checked live: `https://nsd.on.ca/programs/skilled-companions/` — geographic gate stated as **"Live within 2-hours of NSD"** (NSD is based in Cambridge, ON). Windsor is roughly 4 hours from Cambridge — well outside this radius, so the Skilled Companion stream (the one the existing row is keyed to) does not reach Windsor-Essex. The existing row's own note says the org "places dogs 'across Canada'" for its main Service/Facility Dog and Autism programs, which are not geographically gated the same way — so there MAY be a path for a Windsor-Essex family through those other NSD streams, but that was not separately verified here (out of scope for a 2-axis pass; flag for a deeper NSD-specific check if the lead wants one). Current intake status observed today: the Skilled Companion questionnaire is temporarily closed — **"The questionnaire will be temporarily closed when we reach our limit to give our team time to review each questionnaire."** No reopening date given.

### COPE Service Dogs — already carried at `loc_cope_service_dogs`, catchment does NOT reach Windsor-Essex
Per the existing row (already in data/local_resources.csv, verified 2026-08-20): catchment is **"within a three-hour drive of our Barrie, Ontario office"** with placements "prioritised in Simcoe County." Windsor is roughly 4.5–5 hours' drive from Barrie — outside the stated 3-hour radius. **Conclusion: not applicable to Windsor-Essex; no new check needed, this is a straightforward geographic exclusion already evident from the existing row's own catchment quote.**

### Overall axis-4 finding for a Windsor-Essex family today
Consistent with the W1 pattern flagged in the brief: every service-dog provider carried by this project that could geographically reach Windsor-Essex has some form of closed or restricted intake right now. Lions Foundation (the one genuinely province-/Canada-wide org) has six of seven client-facing streams closed, with only the organization-facing Facility Support waitlist open. Autism Dog Services, National Service Dogs (Skilled Companion stream) and COPE Service Dogs do not geographically reach Windsor-Essex at all, independent of their intake status. Net: this is a status-note update to the existing province-wide Lions row, not a new candidate — and a caregiver-facing answer for Windsor-Essex should currently say "no service-dog program with open individual intake reaches you right now," which is a hard but honest thing to say (see the project's tone rule on not overstating).
