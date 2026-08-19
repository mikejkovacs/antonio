# Phone ledger — facts that are published nowhere

**Six-test #5 is *verifiable contact*, and some facts simply are not on the web.** The locked
decision (owner, 2026-08-11) is **thin-where-real**: a row whose operational tail can only be
confirmed by phone ships thin, with the gap tracked here, rather than being held back or guessed at.
`low` confidence still does not ship — a thin row is one whose *known* facts are verified, not one
whose facts are uncertain.

Calls go out in **consolidated batches on the owner's cadence**, not one at a time. Agents cannot
make them; that is the point of the ledger.

## How to use it

- **Adding a line** (any wave, any session): one line per missing fact, not per row. Give the exact
  question to ask — the person making the call should not have to reconstruct why.
- **`status`:** `open` → `queued` (in the next batch) → `answered` (with the date) → `closed`
  (the row was updated and regenerated) or `unreachable` (record how many attempts, and what the row
  says instead).
- **Closing a line:** update the row in `data/`, bump its `last_verified_date`, run
  `sh scripts/regenerate_artifacts.sh`, then mark the line closed **with the commit**. An answered
  fact that never reached the data is worse than an open line, because the ledger now lies.
- A field-level correction to an already-covered area is **slice-only** post-E0 — narrow gate
  (`landscape_onboarding_runbook.md` §4A). Batch the closures, then gate once.

## Open

| Area | Row | Missing fact | Question to ask | Number | Added | Status |
|---|---|---|---|---|---|---|
| halton | prog_burlington_specialized_transit | support-person card issuance: who signs off, what proof | "Does the Handi-Van support-person card need a physician signature, and is there a form?" | *to fill* | 2026-08-12 | open |
| halton | prog_milton_access_plus | same, for Milton access+ | as above | *to fill* | 2026-08-12 | open |
| peel | (new) Windrow Removal Assistance Program — Town of Caledon | the entire program: does it exist as an open program, its eligibility, grant/service value, and whether an ODSP recipient under 65 qualifies | "Your Outdoor Maintenance Assistance Program application says it can't be combined with the Windrow Removal Assistance Program. What is the Windrow program, who is eligible, is it open, and what does it provide?" | 311 in Caledon / 905-584-2272 x. 7750 | 2026-08-19 | open |
| peel | prog_mississauga_property_tax_rebate *(not yet a row)* | the rebate AMOUNT — Mississauga publishes eligibility and deadline but no dollar figure, and Caledon (\$1,050) and Brampton (\$590) both publish theirs | "What is the dollar amount of the City of Mississauga low-income/disability property tax rebate for the 2026 tax year?" | 311 / 905-615-4311, tax@mississauga.ca | 2026-08-19 | open |
| peel | prog_mississauga_outdoor_maintenance_subsidy *(not yet a row)* | the maximum subsidy amount per year — the page states the rules, the deadline and the payment date but never the cap | "What is the maximum Outdoor Maintenance Subsidy a person can claim for one year?" | 311 / 905-615-4311, tax@mississauga.ca | 2026-08-19 | open |
| peel | prog_brampton_accessibility_support_discount *(not yet a row)* | whether the Accessibility Support Discount can be COMBINED with ActiveAssist — neither page says, and they share a mailbox | "Can a resident receive both ActiveAssist and the Accessibility Support Discount on the same membership?" | activeassist@brampton.ca | 2026-08-19 | open |
| peel | prog_peel_renovates | whether the program is still accepting applications at all — the URL 404s, it is absent from a complete 3,349-URL sitemap and absent from the A–Z index, and the only descriptive material is 2017-dated and hosted off-site | "Is Peel Renovates still accepting applications in 2026, and if so under what name and at what URL?" | 905-793-9200 / 905-791-7800 | 2026-08-19 | open |

| halton | prog_halton_harp *(not yet a row)* | Is the Halton Accessibility Repair Program accepting applications in 2026-27, and on what terms? | "Is HARP still open? Grant $5,000 + forgivable loan $10,000 — are those still the amounts, and what are the current income and property-value caps?" | 311 / 905-825-6000, ask Housing Services | 2026-08-12 | open |
| halton | *(geography — no row yet)* | Which agency delivers the Adult Protective Service Worker program in Halton? | "Do you have an APSW for Halton, or is it delivered under another title such as service coordinator?" | DSO Central West 1-888-941-1121 | 2026-08-12 | open |
| halton | prog_halton_hills_activan | The ActiVan cash fare | "What does a one-way ActiVan trip cost?" — $4.00 appears in a search snippet; no live Town page states it and the CIOC record deliberately declines to | 905-702-6435 | 2026-08-12 | open |

*(E0c added the three lines above. HARP and APSW are the two questions the blind Halton validation could
not settle from the web at all: HARP's public page 404s while the Region's own 2026 council report records
it delivering, and no Ontario source anywhere lists APSW agencies — 211 returns APSW records for five other
regions and none for Halton.)*

*(The two Halton lines are carried forward from the roadmap's standing "Burlington/Milton
support-person cards — verify by phone" item, which is the ledger's founding entry. Every wave
appends its own.)*


### Added by W0 (2026-08-17) — the Halton batch's verification tail

These are the questions W0's verification could NOT settle from the web, listed with the exact
wording to use. Several are more valuable than a missing row: the Safe Beds one is a fact a
family could be hurt by us guessing at, and it is deliberately unpublished in either direction.

| Area | Row | Missing fact | Question to ask | Number | Added | Status |
|---|---|---|---|---|---|---|
| halton | loc_cmha_halton / Halton Safe Beds | **Whether Joseph Brant PES can place someone into a Safe Bed directly, or only via police.** Two ORG-OWNED sources contradict each other: CMHA Halton says "sole referral source: Halton Regional Police Services only"; Joseph Brant's own page says PES works with COAST "including accessing their Safe Beds". Unpublishable either way. | "If a family brings someone to Joseph Brant's ED tonight in a mental health crisis, can PES place them directly into a Halton Safe Bed, or does PES have to call police to make that happen?" | COAST 1-877-825-9011 or JBH PES 905-632-3737 ext. 2023 | 2026-08-17 | open |
| halton | prog_milton_access_plus | The access+ fare. Milton's conventional cash fare is $4.25 from 2026-01-02, but the access+ page never restates a fare and one unofficial source calls it free. The E0c backlog's "resolved: $4.25, SPLIT covers 100%" is NOT confirmed for access+ specifically. | "Does Milton access+ charge the same $4.25 cash fare as conventional Milton Transit, or a different amount — and does SPLIT cover it in full?" | 905-864-4141 / transit@milton.ca | 2026-08-17 | open |
| halton | loc_camelot_centre, loc_jigsaw_centre | Day-programme fees — neither publishes a rate, and the fee decides whether Passport can cover a useful number of days. | "What does a day cost, and can Passport funding be billed directly?" | Camelot 905-633-7700 · Jigsaw 289-981-9048 | 2026-08-17 | open |
| halton | *(no row — candidate only)* | Whether Community Living Oakville runs an adapted/accessible yoga programme at all. An exhaustive W0 search found ZERO mention across oakcl.org, its sitemap, three annual reports, the community index and hipinfo — only an unreadable Facebook caption thanking a local yoga studio for supporting an event. The candidate may have come from a source no tool can reach. | "Do you currently run or host an adapted or accessible yoga programme? Who is eligible, is it free, and how does someone join?" | 905-844-0146 | 2026-08-17 | open |
| halton | loc_links2care / prog snow | Whether the Town of Halton Hills FORMALLY routes windrow/snow requests to Links2Care, or whether Links2Care simply happens to run a qualifying service. W0 confirmed the second, not the first. | "When a resident with a disability asks the Town about driveway windrow clearing, do you refer them to Links2Care by name?" | Halton Hills 905-873-2600 | 2026-08-17 | open |
| halton | prog_clnh_safebed_respite | The programme's funding/capacity figure. The backlog's "HRCIF-funded $264,117 in 2025" could not be confirmed anywhere; a different $212,400-over-three-years HRCIF respite figure surfaced with no confirmed attribution. Deliberately NOT carried into the row. | "How many emergency safe beds does the Developmental Emergency Safe Bed Respite programme run, and what is the referral route besides DSO?" | CLNH 905-878-2337 | 2026-08-17 | open |
| halton | loc_bob_rumball_milton | The Milton site's adult age band and its ODSP/DSO registration wording — the org site names the address but not the programme detail. | "For the Milton site: what ages do you serve, and do you require DSO registration?" | 416-993-7008 (TTY 416-449-2728) | 2026-08-17 | open |
| halton | loc_cwsds_passport | CWSDS's CURRENT supportive-living home count. The backlog says 11; the only reachable source (a 2021-22 annual report PDF) says 13, and the /our-services/ pages 404 while still indexed. Neither number is safe to publish. | "How many supportive-living homes do you operate today, and is the STATE dual-diagnosis unit still four beds?" | CWSDS via DSO Central West 1-888-941-1121 | 2026-08-17 | open |
| halton | prog_burlington_embracing_ability, prog_halton_camp_unity | Adult-stream pricing for Embracing Ability; current-year fee and dates for Camp Unity. Both ship thin. | "What does the adult stream cost?" / "What are this year's Camp Unity dates and fee?" | Burlington Soccer Club · ROCK 905-878-9785 | 2026-08-17 | open |
| halton | *(candidate — SMILE Canada Accessibility Fund)* | Whether the fund's catchment actually includes Halton. The backlog recorded "Halton catchment confirmed"; W0 could not confirm it anywhere. Not shipped as a row. | "Does the Accessibility Fund serve families in Halton Region?" | SMILE Canada | 2026-08-17 | open |
| halton | prog_hrps_vulnerable_person_registry | Low priority: whether Project Lifesaver was folded into the registry or simply ended. W0 established its ABSENCE across four independent checks but found no "programme ended" announcement. | "Is Project Lifesaver still offered in Halton, or has it been folded into the Vulnerable Person Registry?" | 905-825-4777 ext. 5239 | 2026-08-17 | low |
| peel | prog_miss_nstal (Next Step to Active Living, City of Mississauga) | The DAILY RATE. The City page says only "fees calculated on a per activity basis"; independent directory listings say "there is a daily rate to attend, and transportation costs are an additional fee" but never state it. Cost decides whether a family can use the programme at all. | "What is the daily rate to attend Next Step to Active Living, and what does the transportation fee add?" | Dawn Pech 905-615-4820 ext. 2294 | 2026-08-19 | open |
| peel | prog_miss_rec_support_person (support-person free admission) | Whether the free support-person admission applies to ALL City of Mississauga recreation programmes or only to therapeutic ones. The sentence "A support person can attend recreation programs for free if an individual requires assistance to safely participate" is unqualified but sits on the "Attending therapeutic programs" page. | "Does a support person get in free to any City recreation programme, or only therapeutic ones? Is any card or proof needed at the desk?" | 311 / 905-615-4311, or any community centre | 2026-08-19 | open |
| peel | prog_miss_outdoor_maintenance_subsidy | The subsidy AMOUNT/cap. The eligibility, exclusions and March 31 deadline are all published; the dollar value is not, on either of the two page paths. | "What is the maximum outdoor maintenance subsidy per year, and does it cover the full receipted amount?" | 311 / 905-615-4311 · tax@mississauga.ca | 2026-08-19 | open |
| peel | prog_peel_property_tax_rebate_disability (Mississauga delivery) | The rebate AMOUNT. Mississauga's page carries eligibility, the co-owner rule and the Dec 31 deadline but publishes no figure. Do not infer one. | "What is the property tax rebate amount for a person with a disability on ODSP, for the current year?" | 311 / 905-615-4311 · tax@mississauga.ca | 2026-08-19 | open |
| peel | prog_miss_city_accessible_parking_permit | Whether the City-issued on-street accessible parking permit costs anything, and how long the property inspection takes. Neither is published. | "Is there a fee for the City-issued accessible parking permit, and how long after applying does the property inspection happen?" | 311 / 905-615-4311 · enforcement.parking@mississauga.ca | 2026-08-19 | open |
| peel | prog_miss_sauga_stroke_breakers | The programme fee. Eligibility and the referral route are published; no cost is. | "What does Sauga Stroke Breakers cost per session or per term?" | terri.dale@mississauga.ca · 905-615-4670 ext. 8282 | 2026-08-19 | open |

## Closed

| Area | Row | Missing fact | Answer | Answered | Commit |
|---|---|---|---|---|---|

## Toronto — W0 Part 2 (2026-08-18)
| # | Fact needed | Why phone, not search | Number |
|---|---|---|---|
| T1 | Front or Side Door Garbage Collection — the published eligibility wording and the physician-signed form route | The City's own KB id that every finder carried renders a DIFFERENT article ("Report Missed Waste Collection", mod. 2026-07-13); the physician-signature wording exists only on a dead third-party site and a 2012-era PDF. The programme is real — the City's disability index lists it — but its eligibility block is below the six-test bar | 311 (416-392-CITY from outside Toronto) |
| T2 | Adult Day Programs (City-run, in three long-term care homes) — is there a minimum age? Can an under-65 adult with an acquired brain injury or early-onset dementia be admitted? | The page publishes no minimum age and is written in seniors framing, while the City lists it under services for people with disabilities. This decides whether it is a row for our population at all | Bendale Acres 416-397-7020 · Cummer Lodge 416-392-9502 · Kipling Acres 416-392-2299 |
| T3 | Salvation Army Broadview Village — is the OPSEU strike still on, and what is actually running? | The org's own service-status channel last published 2023-03-01, so its silence proves nothing in either direction. A family relying on residential or day supports cannot act on a web check | 416-425-1052 |
| T4 | Community Access Learning Centre — the real address, catchment, and whether the $120/day adult-day-programme fee is theirs at all | CALC's own site publishes no price, no street address and no catchment; the identical $120/day figure IS published by SAAAC for a comparable Scarborough programme. Not shippable on a directory record alone | 416-745-9633 / 905-265-9633 |
| T5 | Community Living Toronto — where did the Lawson (1710-1712 Ellesmere Rd) programmes relocate to? | The site says "Lawson was vacated in October 2025" and that a relocation plan was "communicated" to affected families — never published. Any stored Ellesmere address is dead | 416-968-0650 |

## Peel — W0 Part 2, finder 04 (provincial → local delivery agent), 2026-08-19
Candidates, not yet shipped rows — so these carry candidate names rather than `prog_`/`loc_` ids.

| # | Area | Candidate | Fact needed | Why phone, not search | Number | Added | Status |
|---|---|---|---|---|---|---|---|
| P04-1 | peel | Peel Inclusion Resource Services (PIRS) | **The names of the four Inclusion Support Agencies / special-needs resourcing programs that actually deliver PIRS.** | Four independent sources — the Region's own service page, ErinoakKids' PIRS page, InfoPeel's resource hub and the 211 Central record — all say "four special needs resourcing programs" or "in partnership with community agencies" and **none names them**. Only ErinoakKids self-identifies as one. A family is referred to "a Resource Consultant" without ever being told whose. | PIRS 905-791-7800 ext. 7627 · PIRS@peelregion.ca | 2026-08-19 | open |
| P04-2 | peel | Ontario Health atHome — which branch serves Brampton and Caledon | **Which Ontario Health atHome branch covers Brampton and Caledon.** Mississauga Halton covers Mississauga; Brampton and Caledon are not in Mississauga Halton, and no source publishes where they fall. | The branch page publishes no municipality-level boundary, the 211 agency profile publishes none, and the healthline listing carries office records only. This decides which number a Brampton parent calls for school-based therapy or home care — the single highest-consequence unknown in this finder's output. | Ontario Health atHome I&R 1-833-515-1234 | 2026-08-19 | open |
| P04-3 | peel | ODSP Brampton / Mississauga offices | **Whether there is a real catchment split between the two Peel ODSP offices, and where Caledon residents are actually served.** | Both offices publish the *identical* four-area catchment ("Brampton, Caledon, Dufferin County, Mississauga"), which cannot both be true as a routing rule. The authoritative provincial office locator is TLS-blocked to every tool I have. There is no Caledon office. | ODSP Brampton 905-460-5025 · ODSP Mississauga 905-897-3100 | 2026-08-19 | open |

## area: peel — from FINDER 03 (CMSM layer), 2026-08-19

- **Peel Renovates — is it still running?** Call **905-793-9200** (homeowner stream) or **905-791-7800 ext. 8032** (second-unit stream). Ask: "Is Peel Renovates still accepting applications in 2026, and under what name?" WHY: no live page on peelregion.ca — 404 on `peelregion.ca/peelrenovates`, absent from the complete 3,349-URL sitemap AND the A–Z index; only descriptive material is form-stamped 2017/12 and hosted off-site. We carry it as a live row. Toronto's equivalent was discontinued for want of provincial funding.
- **Residential care subsidy / domiciliary hostel in Peel.** Call **Peel Human Services 905-791-7800**. Ask: "Does Peel administer a residential care subsidy or domiciliary hostel per-diem under the Ontario Works Act? What is it called, what is the per-diem, and who is eligible?" WHY: nothing published — zero hits across the full sitemap, the A–Z index and a targeted web search, yet OW Policy Directive 6.11 establishes the framework province-wide and Ottawa publishes its equivalent. Leaves `residential_care_subsidy` undispositioned.
- **Adult Day Services / Respite Care — is an under-65 adult actually admitted?** Call **905-791-6905 ext. 7663** (Integrated Care Coordinator) or **437-224-8932**. Ask: "Adult Day Services and overnight respite say 'adults 18+' with a disability — are adults under 65 admitted in practice?" WHY: both pages state a disability hook and 18+ with no upper cap, but sit inside Seniors Services; the sibling Thrive page states 65+ explicitly while these two do not. Determines whether two otherwise-shippable rows are in-population.
- **ODSP discretionary benefit dollar caps.** Call **905-791-7800** (Supervisor, Community Access, Human Services). Ask: "What are the item-level maximums for medical equipment, dentures and vision care under ODSP discretionary benefits?" WHY: Peel publishes NO dollar figure on either the page or the 2025/10 request form. Unlike Toronto there is no published menu with caps to confirm.
- **Peel's EarlyON operator list.** Call the **EarlyON Resource Consultant line 905-795-3527 ext. 3550**, or **InfoPeel 905-890-9432**. Ask: "Which agencies operate Peel's EarlyON centres, and which locations have a specialized developmental or inclusion stream?" WHY: the operator list is only in the JS-only OneHSN registration system. CDRCP is confirmed as one operator; the rest is unknown. (Also a BROWSER-NEEDED item.)

## area: toronto — from the W0 Part 2 ROW BUILD (verifier V1/V3, 2026-08-19)

- **Funeral and Burial Assistance — the amounts.** Call **416-338-8888 option 4** (Application Support Centre). Ask: current maximums for a basic funeral, burial (open/close), and cremation, and whether there is an estate-value threshold below which help is automatic. WHY: the City publishes only "in accordance with the established rates"; `prog_toronto_funeral_burial` ships with no dollar figure. Halton's equivalent row has the same gap — one call closes both areas.
- **Medical Transportation after 2026-08-31.** Call **TESS 1-888-999-1142**. Ask: what replaces the "cost of a TTC Monthly Pass" cap from September 2026 — a fare-capping equivalent (47 trips), a fixed dollar amount, or nothing? Same call: does the ceiling bind the TAXI stream, which the page frames as an alternative "instead" of transit? WHY: the cap's denominator retires 2026-08-31 and the City has not re-denominated it; `prog_toronto_medical_transportation` ships with the both-windows phrasing and a Sept 2026 refresh trigger.
- **Habitat Services — Personal Needs Allowance.** Call **Habitat Services 416-537-2721**. Ask: do tenants receive a personal needs allowance alongside the $543.30 (ODSP) / $356.72 (OW) room-and-board rate, and if so from whom and how much? WHY: no page confirms or denies one — absence of evidence; `prog_toronto_habitat_subsidy` ships without the claim in either direction.
- **Broadview Village — are residential and day supports running normally?** Call **416-425-1052**. WHY: a 211 record flags OPSEU strike action as of 2026-05-23; the org's own service-status channel has not been updated since 2023-03. Per the standing ruling (dossier halton.md §7c-bis) a strike never hedges a row — this call is for the CONTACT-liveness test and to prompt them about the expired TLS certificate families hit on their site.

## Hamilton — W0 Part 2 (2026-08-19)
| # | Fact needed | Why phone, not search | Number |
|---|---|---|---|
| H1 | Red Book of Community Information — how many records does the live index hold, and is the ArcGIS open-data export (1,564 records) the whole index or a subset? | HPL's own 2018 announcement says "more than 4,000 records"; the export holds 1,564. Rygiel Supports is present in the live index (`redbook.hpl.ca/node/36466`, seen via search-engine indexing) and ABSENT from the export, and the live site still serves legacy `…/redbook/record/HAM####` URLs that the export does not contain. Every direct route to the live site 403s from a Sucuri WAF, and the browser route ends at a human-verification button we will not click. This decides whether an absence measured against the export counts as a verified absence at all | redbook@hpl.ca · 211 |
| H2 | Xperience Annex Youth Navigator — is the age band 14–29 or 16–29, and does the navigator actually serve youth with disabilities (the eligibility prose names only stress, goal-setting and self-esteem)? | The City's own two pages disagree: `/people-programs/youth-services` says 14–29 and names "mental health, addictions"; the Xperience Annex page says 16–29 and names neither. No disability eligibility prose exists on either | Erin Goetz, Youth Navigator, 905-973-5636 |
| H3 | Special-needs resourcing / resource consultation in licensed child care — what is Hamilton's programme called, and which agencies deliver it? | Not published on ANY of the City's three child-care pages (Financial Support for Child Care, Child Care Fee Assistance, CWELCC), all read in a browser. Toronto's equivalent is a named programme with five contracted agencies. The only trace in Hamilton is the "Resource Consultant" who appears at EarlyON Ask-a-Professional sessions | **Antonella Giancarlo, Manager, Early Years, 905-546-2424 ext. 5293** (named on the City's EarlyON Funding Agreements page) · child care subsidy 905-546-4870 |
| H4 | Home Management Program — is it ever delivered as hands-on homemaking, or is it strictly life-skills teaching? | The page says it "works with people who have the capacity and ability to perform the tasks independently", which would exclude much of our population and would mean Hamilton's `homemaking_support` cell is an absence rather than a fill. Too consequential to infer from one sentence | 905-546-2424 ext. 4804 |
