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
| peel | (new) Windrow Removal Assistance Program — Town of Caledon | the entire program: does it exist as an open program, its eligibility, grant/service value, and whether an ODSP recipient under 65 qualifies | "Your Outdoor Maintenance Assistance Program application says it can't be combined with the Windrow Removal Assistance Program. What is the Windrow program, who is eligible, is it open, and what does it provide?" | 311 in Caledon / 905-584-2272 x. 7750 | 2026-08-19 | **closed — answered by source, never asked**: the Peel critic found it on centralwesthealthline.ca (id=220754, upd. 2025-12-02). ALL occupants must be 65+; resident pays $200/yr non-refundable; a 200-residence pilot. NO disability route → OUT-OF-SCOPE. |
| peel | prog_mississauga_property_tax_rebate *(not yet a row)* | the rebate AMOUNT — Mississauga publishes eligibility and deadline but no dollar figure, and Caledon (\$1,050) and Brampton (\$590) both publish theirs | "What is the dollar amount of the City of Mississauga low-income/disability property tax rebate for the 2026 tax year?" | 311 / 905-615-4311, tax@mississauga.ca | 2026-08-19 | **closed — answered by source**: **$571 (2025 max rate)**, confirmed first-hand at mississaugahaltonhealthline id=225833 (last fully updated 2026-04-21), which also states that qualifying **automatically qualifies you for the Stormwater Subsidy Program (100% of the stormwater charge, no separate application)**. Only the 2026 rate is still open, and it indexes annually. |
| peel | prog_mississauga_outdoor_maintenance_subsidy *(not yet a row)* | the maximum subsidy amount per year — the page states the rules, the deadline and the payment date but never the cap | "What is the maximum Outdoor Maintenance Subsidy a person can claim for one year?" | 311 / 905-615-4311, tax@mississauga.ca | 2026-08-19 | open |
| peel | prog_brampton_accessibility_support_discount *(not yet a row)* | whether the Accessibility Support Discount can be COMBINED with ActiveAssist — neither page says, and they share a mailbox | "Can a resident receive both ActiveAssist and the Accessibility Support Discount on the same membership?" | activeassist@brampton.ca | 2026-08-19 | open |
| peel | prog_peel_renovates | whether the program is still accepting applications at all — the URL 404s, it is absent from a complete 3,349-URL sitemap and absent from the A–Z index, and the only descriptive material is 2017-dated and hosted off-site | "Is the Region running ANY homeowner renovation or accessibility-modification programme in 2026 — under any name — and when does the next intake open? (Peel Renovates AND the second-unit programme both appear wound down; third-party sites still advertise \$15,000 and a mailing address.)" | 905-793-9200 / 905-791-7800 | 2026-08-19 | open |
| peel | (new) Region of Peel Adult Day Services | whether a working-age adult with a disability is actually accepted — the public page names disability with no age gate, the council report frames the whole programme around seniors, and neither answers the question | "Do you accept adults under 65 with a disability into Adult Day Services, or is it seniors-only in practice? What is the current wait time for a non-senior?" | Adult Day Services coordinators: 437-224-8759 (Peel Manor) / 437-236-5843 (Tall Pines, Davis) / 437-224-8932 (Sheridan Villa, Malton) | 2026-08-19 | open |
| peel | (new) Peel Respite Services (CDRCP) | whether the matching database currently has PROVIDERS in it and what the wait is — a live registry with an empty roster looks identical from outside | "How many respite providers are currently registered and available in Peel, and how long does a family typically wait for a match?" | 905-890-9432 / peelrespiteservices@cdrcp.com | 2026-08-19 | open |
| peel | (new) Oliver House — Peel supportive housing | the published application email `oliverhousecorbett@gmail` has NO top-level domain and cannot receive mail; it is the sole published route in | "What is the correct email address for Oliver House residential home referrals?" | 519-927-5285 (fax 519-927-5677) | 2026-08-19 | **closed — answered by source**: `oliverhousecorbett@gmail.com` (mississaugahaltonhealthline id=60280, upd. 2026-02-25). The Region's page simply drops the `.com`. NB the 519 numbers are CORRECT — Oliver House is at 18186 Heart Lake Rd, Caledon, which is in the 519 area code. |
| peel | (new) Oliver House — Peel supportive housing | the cost — no per-diem, rent or room-and-board fee is published anywhere, unlike every other service manager's equivalent programme | "What does a tenant pay at Oliver House, and is there a subsidy or an ODSP board-and-lodging rate?" | 519-927-5285 | 2026-08-19 | open |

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

## area: peel — from FINDER 05 (local news + council/staff reports), 2026-08-19

- **Community Agency Subsidy Program (CASP) — which agencies participate, and can a family ask for it?** Call **Peel Housing Services 905-453-1300**. Ask: "Which community agencies administer CASP subsidies, and if my adult child is already a client of a developmental-services agency, how do we ask for one?" WHY: CASP is a live **$2,050,000 / 128-subsidy** Peel program that issued **260** of the 553 net new portable subsidies in 2024 — more than eight times COHB's 31 — yet it appears to have **no public page at all** (finder 03's full 3,349-URL sitemap sweep of peelregion.ca found no CASP entry; it exists only inside staff reports, DocumentIds 42207/42208/42211). Peel's own annual report names **Kerry's Place and Mary Centre** as CASP-funded disability agencies. The eligibility rule is "Existing client to the community agency" — so the participating-agency list *is* the eligibility, and it is unpublished. Without it we can tell a family the program exists but not how to reach it.
- **TransHelp in Caledon — is Caledon Community Services still the eligibility-screening and booking agent?** Call **TransHelp 905-791-1015** (or Caledon Community Services). Ask: "For a Caledon resident, who assesses TransHelp eligibility and takes bookings — Peel or Caledon Community Services?" WHY: the contract awarded 2024-05-23 ran 12 months from 2024-06-01 with up to three optional 12-month extensions, so the current term depends on an extension that is not published anywhere. The 2025-09-25 Service Delivery Review still treats CCS as a current partner, and the coming **Specialized Transit Master Plan** explicitly reviews "all contracted services including those provided by CCS in Caledon" — so this arrangement is both live and explicitly under review. Determines whether a Caledon family is given the right phone number.
- **Applewood Centre for Adult Learning — what does it cost?** Call **905-826-6260**. Ask: the fee for full-day and half-day attendance, whether Passport funding can be applied, and the current waitlist. WHY: no fee is published anywhere on applewoodcentre.com and its admissions page path could not be found (a `/admissions` guess 404s). For a Peel family this is one of the few weekday day programs for a working-age adult with a developmental disability, and cost decides whether it is real for them.

## area: peel — from FINDER 06 (agency snowball), 2026-08-19

- **Caledon Community Services Specialized Transportation — what are the FARES?** Call **(905) 584-2300 or 1-833-552-2748 ext. 218** (bookings@ccs4u.org). Ask: "What does a one-way trip cost for a rider registered under the disability stream, are there ride books or monthly passes, and is there a subsidy for someone on ODSP?" WHY: every other element of this row is high-confidence and quoted — catchment ("Caledon residents only"), the disability hook ("Persons with a disability 16+"), the route (online application → specialist call → bookyourride.ccs4u.org), and the contact. **Only the fare is unpublished**, and Caledon has no municipal conventional transit, so for a Caledon family with a disability this service IS the transit answer and price decides whether they use it.
- **Kinark Autism Services — does it serve Peel?** Call **1-800-283-3377**. Ask: "I live in Mississauga/Brampton — which of your sites would serve us, and do you deliver in-home ABA in Peel?" WHY: Kinark is a **Peel Crisis Capacity Network partner**, so it holds Peel crisis capacity, yet its own intake page lists only Etobicoke, Markham, Oak Ridges/Richmond Hill, Oshawa and Simcoe. Etobicoke borders Mississauga and is the likely practical site. A fetch-only "not found" is not a verified absence, and this is a large OAP provider — if it does serve Peel it is a real row, and if it does not that is a clean recorded absence.
- **Karis Disability Services — is there a Peel footprint?** Call **1-866-362-6810** (info@karis.org). Ask: "Do you provide supports in Mississauga, Brampton or Caledon, and which programs?" WHY: also a PCCN partner, but karis.org publishes only its Waterloo head office and its `/find-support/` location finder **404s**. Two conflicting signals; one call resolves whether a large province-wide developmental-services agency belongs in Peel's data.
- **Community Living Mississauga child/youth programs — what do they cost and can Passport or SSAH pay?** Call **905-542-2694 ext. 2246** (Manager of Respite and Leisure Services). Ask: "For the Summer Teen Activity Program, the Children's Summer Support Program, Weekend Respite and Futures — what are the fees, and can a family pay with Passport or SSAH?" WHY: all five programs publish full ages, session structures and eligibility but **no cost and no funding route anywhere**. For a Peel family this is the difference between a listing and a plan. Same question applies to **Applewood** (already logged above) and to **Options Mississauga, (905) 274-8663**.
- **SHIP (Services and Housing In the Province) — what is the catchment, and what does ACTT/Community Homes for Opportunity actually require?** Call SHIP via its Mississauga office, 60 Courtneypark Drive West Unit 2 (no phone published on the pages I could load — ask 211 for it, or try the site contact form). Ask: "Which regions do you serve, and for ACTT and Community Homes for Opportunity what is the diagnostic and functional eligibility?" WHY: this is the **largest uncarried body found in Peel** — a supportive-housing agency running ACTT (ages 16–65), Early Psychosis Intervention, crisis housing and rent subsidy. It ships or not depending on whether its eligibility prose reaches the "substantial functional impairment in work and self-care" level the project requires, and neither that nor a catchment statement is published.

## Peel — from modality 02 (211 / community index), added 2026-08-19 by the extract completer

Each item is verified-unpublished: the figure is absent from the provider's own site AND from the
community index record. Do not estimate any of these.

| # | area | body | question to ask | contact |
|---|---|---|---|---|
| 1 | peel | **SNAPSO** (Special Needs Adult Program Services Organization) | What is the day support program fee? | Carmen Baker, Programs Director — c.baker@snapso.ca · 905-458-6217 |
| 2 | peel | **LDAPR** (Learning Disabilities Association of Peel Region) | F.R.I.E.N.D.S. Summer Camp fee schedule and dates — **and did the camp actually run in 2026?** (the site still says "will return in 2026", which is stale as of 19 Aug 2026) | programcoordinator@ldapr.ca · 905-272-4100 |
| 3 | peel | **Caledon Community Services — Respite Companionship** | What is the rate? The site says only "This is a paid service program" | kshadlock@ccs4u.org · (905) 584-2300 ext. 225 |
| 4 | peel | **DEEN Support Services** | (a) Fees for the Day Program and other streams. (b) **Does a distinct respite service exist?** The 211 index says "one-to-one respite care, out of home"; DEEN's own site does NOT corroborate it, and respite is a checklist cell, so a false positive is costly | 905-593-3461 (Mississauga) |
| 5 | peel | **Recreational Respite** | (a) The discovery-assessment fee. (b) The hourly rate. (c) **Can Passport or SSAH funds be used to purchase it?** — the obvious interaction, unstated anywhere | 1-877-855-7070 · info@recrespite.com |
| 6 | peel | **Mind Forward Brain Injury Services** | **Is the age floor 16 or 18?** Two indexes disagree — 211 Central (Apr 2026) says 18+, peel.cioc.ca `MHL0082` (2020) says 16+. Also confirm the general intake line, since the only phone on the org's own site is the Ombudsperson's | 1-877-654-1137 · 905-949-4411 · info@mindforward.org |
| 7 | peel | **Options Mississauga** | Fees and intake route for the employment training / paid work experience programme — neither is published | 905-274-8663 · opportunity@optionsmississauga.org |

## area: toronto — from verifier V2 (2026-08-19)

The providers/organisations cluster. The first two BLOCK a row; the rest are gaps on rows that
shipped thin (`scripts/add_w0p2_toronto_rows_v2.py`).

- **MukiBaum Accessibility Centre — is it still operating? BLOCKS ITS ROW.** Call **416-661-8222**. Ask: is MukiBaum Accessibility Centre still running its Toronto day and residential programs, and where should families apply now? WHY: the entity is real (charity **846039683RR0001**; Muki Baum Association 1979 → Muki Baum Treatment Centres → MukiBaum Accessibility Foundation 2011 → MukiBaum Accessibility Centre 2016 — a two-step rename, which is why every domain probe failed), and its no-formal-diagnosis-required policy would make it the rare Toronto door a family can walk through *before* diagnosis. But `mukibaumaccessibilitycentre.com`'s last Wayback capture is **2024-11-14**, `mukibaum.com` returns HTTP 200 with a **zero-byte body**, and the one directory record is stamped "Last modified Apr 8, 2017". No 2025/2026 dated artifact of any kind exists. Test 6 fails; LOW does not ship. Nothing on the open web will settle it.
- **Common Ground Co-operative — is Foundations running, and what does it cost? BLOCKS ITS ROW.** Call **(416) 421-7117 ext. 703** (Foundations Program Coordinator, Andrea Di Caro). Ask: is the Foundations Program running and accepting referrals in 2026, and what does it cost a family? WHY: eligibility is fully quoted and HIGH quality ("18+ with developmental disability", "DSO Eligible Entities", "Lives within the Toronto region", "TTC oriented and/or can take the TTC independently"), but the newest server-side artifact of any kind is **December 2023**, the last website post was **Feb 2022**, and the strategic plan on display expired in 2023. No fee or funder statement is published anywhere. Two answers, one call.
- **Karis — does Toronto actually get respite?** Call **416-633-0614** (Toronto CPS) or **416-630-3646** (Central District Office). Ask: do you place Toronto families for Adult Respite and Children's Respite host-family stays, or is respite only run out of other districts? WHY: Karis publishes respite at organisation level only; the Children's page says overnight respite runs "in some areas", the Central District Office record (the unit covering Toronto) names only supportive living and employment supports, and `karis.org/find-services/respite` 404s. `loc_karis` now carries the negative — it must **never** be presented to a Toronto family as a respite option until this is answered.
- **Meta Centre — respite fees, Passport acceptance, age range.** Call **416-736-0199 ext. 337** (Nicole Corasaniti, Respite Services Supervisor). Ask: what does a Saturday respite day cost, is Passport accepted, and what is the age range? WHY: `loc_meta_centre` ships as the one directly-reachable Toronto respite door with no DSO prerequisite — but fees are not disclosed on the page, the only published age figure is summer camp "10+", and no charity registration number surfaced.
- **SickKids Resource Navigation — which "charitable foundations" does it refer to?** Call **416-813-6787** (also 416-813-8548 / 416-813-5021 · resource.navigation@sickkids.ca · Mon–Fri 09:00–16:30, Social Work Dept, 1st floor Burton Wing). Ask: which charitable foundations do you refer families to for equipment, travel and treatment costs? WHY: SickKids' financial-assistance page says it assists with "charitable foundations" and never enumerates them. The published surface is otherwise fully swept (CAMH yielded zero); this is the one unexhausted thread.

Carried forward from `_v2_partA1.md` / `_v2_partB2.md`, none blocking a build:

- **Variety Village — Passport, and the age gate.** Call **416-699-7167** / dayprograms@varietyontario.ca. Ask: can Passport funds pay for the Adult Day Program and for membership? And is the day-programme age gate 18+ or 21+? WHY: Passport is named nowhere on varietyvillage.ca, the healthline or the 211 record, and three pages publish three different age gates (own adult-day page 18+, programs page 21+, healthline 21+). Day-programme fees are also unpublished.
- **Canadian Helen Keller Centre — has 150 Eighth Street opened, and what is the intervenor eligibility?** Call **416-730-9501**. Ask: is the 56-unit building at 150 Eighth Street occupied, and what are the published age and deafblind-definition criteria for intervenor services? WHY: chkc.org/housing says "Spring 2026", 150eighthstreet.ca says "SUMMER 2026", both have passed and neither page says "open"; and CHKC publishes **no** age requirement and **no** definition of deafblindness on any page.
- **Direct Funding — how long is the province-wide waiting list?** Call **416-599-2458 ext. 227** (dfinfo@cilt.ca). Ask: what is the current wait for a Direct Funding selection panel and allocation? WHY: "Complete applications will be added to the province-wide waiting list" is all that is published — by design. `prog_direct_funding` ships saying the wait is real and unpublished rather than inventing a number.
- **PACE — eligibility for the non-Edwards supportive-housing sites and the ABI day programs.** Call **416-789-7806**. Ask: what are the age and diagnosis criteria for the eight supportive-housing sites other than Edwards Manor, and for the ABI Day Programs / ABI Support Services? WHY: Edwards Manor's 59+ floor is published and load-bearing; the other sites and the ABI day streams publish **no** eligibility prose at all, so a younger adult with a brain injury has no documented door.
- **CARD — is Passport accepted?** Call **416-667-8600**. Ask: do you accept Passport funding as payment for session fees? WHY: Passport is named nowhere on card.ca, and the affordability of a $570–$870 session (plus a $100 assessment) turns entirely on the answer.

### Added by W0 Part 2 — York, finder 04 (provincial program → local delivery agent), 2026-08-19

⚠ **The APSW line repeats a MEASURED pattern, not a one-off.** Halton's E0c blind validation could
not settle its APSW agency from the web either, and noted "no Ontario source anywhere lists APSW
agencies". York reproduces it exactly: the ministry's own guidelines (loaded, **last updated
2026-04-13**) describe eligibility in full and **name no agencies by region**, routing everyone
through the DSO. **Two areas, two independent finders, same wall — this is a structural property of
the program, and future areas should go straight to the phone rather than spending search on it.**

| Area | Row | Missing fact | Question to ask | Number | Added | Status |
|---|---|---|---|---|---|---|
| york | *(geography — no row yet)* | Which agency delivers the Adult Protective Service Worker program in York Region? | "Do you have an APSW for York Region, or is it delivered under another title such as service coordinator? Which agency holds it, and can a person self-refer or must it come through you?" | DSO Central East (YSSN) 905-953-0796 / 1-855-277-2121 · dsocentraleast@yssn.ca | 2026-08-19 | open |
| york | `loc_ctn_simcoe_york` (SmartStart Hub depth) | Whether the SmartStart Hub has ANY in-person or drop-in presence in York. Verified absence from the web: the Hub page publishes a phone and an online form only, and CTN's full Programs & Services index has no drop-in schedule | "Does the SmartStart Hub have any in-person or drop-in locations in York Region, or is it phone and online only? If a family wants to be seen face to face, where do you send them?" | CTN ACCESS 1-866-377-0286 | 2026-08-19 | open |
| york | Oak Valley Health — Child Development Programs (new rows: Tri-Regional Infant Hearing, Tri-Regional Blind-Low Vision) | **Cost to the family.** The sibling YRPSLP page states "Services are free and a doctor's referral is not required", but the hearing and vision pages publish NO cost prose anywhere reachable. Both are MCCSS-funded so "free" is very likely — but it is inferred, and an unsourced "free" is exactly the kind of thing we must not guess | "Is there any cost to a family for the Tri-Regional Infant Hearing Program or the Blind-Low Vision Early Intervention Program — assessment, devices, or programming?" | 1-888-703-KIDS (5437), or CDP admin 905-472-7573 | 2026-08-19 | open |
| york | York Region EIS / ICDS (new row) | The EIS intake email. `EISintake@york.ca` is widely cited and plausible, but **york.ca masks every email address as "@email"**, so it was never read off a rendered page | "What is the correct email address for Early Intervention Services intake, and can a parent email a referral directly or must it come by phone or fax?" | KIDS Line 1-888-703-KIDS (5437) · fax 905-762-2115 | 2026-08-19 | open |
| york | `loc_ysan` (Entry to School depth) | **The exact list of Entry to School delivery partners for York.** ysanetwork.ca and a search synthesis returned partly different rosters, so the names must not be shipped from either | "Which agencies actually deliver Entry to School for children enrolling in York Region schools this intake cycle?" | CTN OAP intake 1-866-377-0286 ext. 200 · OAPintake@ctnsy.ca | 2026-08-19 | open |
| york | Ontario Health atHome (new row, cell `oh_athome_branch`) | **Which office serves Woodbridge.** Ontario Health atHome's own OHT page places Woodbridge (in Vaughan, York Region) under the **Central West** OHT while the rest of York is Central-family — but the OHT map and the home-care office map are not proven identical, and the site's postal-code lookup is a JS widget with no scrapeable endpoint | "A family living in Woodbridge needs home care — is that served by your Central office (Newmarket/Markham) or by Central West in Brampton? Is any other part of York Region served from outside Central?" | 1-833-515-1234 | 2026-08-19 | open |
| york | York Region Public Health Dental Clinics (new row, cell `public_health_dental`) | **Whether a FIFTH clinic exists.** The Region's own page says "call 1-877-464-9675 x74388 to book an appointment in one of our **five** dental clinics" but lists **four** locations (Newmarket, Richmond Hill, Markham, Vaughan), its own map widget is labelled "4", and the site facility directory holds exactly four records. Georgina/northern York has no listed clinic. Two Region sources contradict each other and neither can be resolved from the web | "Your dental page says five clinics but lists four — is there a fifth site, and if so where? Is there anywhere in Georgina or the north end, or do those families travel to Newmarket?" | York Region Public Health Dental Program 1-877-464-9675 ext. 74388 | 2026-08-19 | open |
| york | Housing with Supports (new row, cell `residential_care_subsidy`) | **The subsidy amount and the personal-needs allowance.** The page says assistance covers "the cost to stay at the home", "a monthly allowance to cover personal needs expenses" and "the cost of special services" — with **no figure for any of the three**. Verified unpublished, not missed: checked the live page, the 21-page Lodging Bylaw 2014-71, the 32-page 10-Year Housing Plan, the June 2024 Housing Solutions Progress Report, a March 2020 COHB report, a Dec 2025 H&H Committee memo and two eScribe searches — zero hits | "For Housing with Supports, what is the current per diem York Region pays the home, and what is the monthly personal needs allowance a resident keeps? Is there a co-payment the resident pays out of ODSP?" | Access York 1-877-464-9675 | 2026-08-19 | open |
| york | York Region Adult Day Programs (new row) | **The daily fee.** The page says "Each program has a daily fee for service. Subsidies are available for qualified participants upon intake" and publishes no amount and no subsidy test. Also unresolved: the program locations, which are not listed on the page | "What is the daily fee for the Adult Day Programs, and how is the subsidy assessed? Where are the programs actually located, and is a person under 65 with an acquired brain injury routinely accepted?" | Christina Burns, York Region, 1-877-464-9675 ext. 76079 | 2026-08-19 | open |
| york | Community Housing Family Support Worker (new row) | **The catchment — two Region sources contradict each other.** The web page says the program serves people "who live in **community housing** across York Region"; the Region's own intake form 23-2056 states eligibility as only "Live in York Region · **Not receive Ontario Works** · Have financial or program navigation concerns · Consent to service", with no housing condition. The difference decides whether a private-market York family with a disabled member can use it at all | "Does the Family Support Worker program require the household to live in community housing, or is it open to anyone in York Region who is not on Ontario Works? Your web page and your intake form say different things." | CISS Intake 1-877-464-9675 ext. 73433 · CISS.Intake@york.ca · fax 905-830-5023 | 2026-08-19 | open |

## simcoe — W0P2 sweep (2026-08-19)
- **area: simcoe · City of Barrie Inclusion Services · 705-739-4220 ext. 4773 · inclusion.services@barrie.ca**
  QUESTION: the "Summer camp one-to-one support subsidy" is named in a bulleted list of what
  Inclusion Services provides ("Financial help for one-to-one support at camp") and has no page,
  no amount, no eligibility and no application route published anywhere on barrie.ca. Ask: what is
  the subsidy worth, who qualifies, when do applications open, and is it separate from the
  one-to-one support fee. Matters because one-to-one support otherwise costs extra, so this
  subsidy is what makes camp reachable for a Barrie family.
  SOURCE: https://www.barrie.ca/community-recreation-environment/recreation-programs/inclusion-programs-services (browser, .node__content, 2026-08-19)
  STATUS: unresolved. **Never hedge a row on this — omit the subsidy or state only the quoted
  sentence, do not write "may be available".**

- **area: simcoe · City of Orillia · 705-325-1311 · service@orillia.ca**
  QUESTION: does the City of Orillia have a property-tax deferral or cancellation by-law under
  Municipal Act s.319 for low-income persons with disabilities, and if so what is the eligibility
  test and how does a resident apply? Orillia's Property Taxes page publishes payment methods,
  pre-authorised payment, interest, supplementary taxes, MPAC, tax sales and a CHARITY rebate only
  — no low-income or disability relief of any kind. But Barrie, the other single-tier city in this
  same service area, does have one and it qualifies on ODSP receipt alone, so an Orillia by-law
  that simply is not surfaced on the web is materially likely.
  METHOD ALREADY TRIED (do not repeat): loaded the taxes page in full; confirmed the two
  occurrences of "disabled" in the page source are HTML nav comments, not content, so this is not
  an accordion miss; orillia.ca site search is JS-rendered and returns nothing to a fetch;
  orillia.civicweb.net /filepro/documents/ and /Portal/ both return 200 but their document search
  is JS-driven; one WebSearch returned only other municipalities' by-laws.
  SOURCE: https://www.orillia.ca/living-here/my-property/property-taxes/ (2026-08-19)
  STATUS: unresolved. **Do not hedge this in a row** — either confirm the by-law and carry it, or
  record the cell as a verified absence. Never write "may be available".

- **area: simcoe · City of Orillia Parks & Recreation · 705-325-4386 (4FUN) · camps@orillia.ca**
  QUESTION: is there any fee for the Day Camp Buddy Program (one-to-one camp support), and is
  Buddy capacity limited? The camps page publishes the full eligibility test for a Buddy but no
  price, while the sponsorship block on the same page says "Every $400 given directly sponsors one
  child at camp" — which implies the family cost is zero but the number of Buddies is donation-
  capped. Contrast Barrie, which charges families extra for one-to-one support. The difference
  decides what a caregiver is told about cost.
  SOURCE: https://www.orilliarec.ca/recreation-and-culture/programs-leagues-and-camps/camps/ (2026-08-19)
  STATUS: unresolved. Do not infer "free" from the sponsorship line.

## york — W0P2 sweep, finder 05 (local news + council/staff reports), 2026-08-19

- **area: york · York Region Housing Services / Access York · 1-877-464-9675 (TTY 711)**
  QUESTION: **Does the York Region Home Repair Program still exist and still take applications?**
  If yes: what are the CURRENT indexed figures — the maximum grant, the home-value cap (Regional
  Official Plan affordable-ownership threshold + 5%) and the household income limit (40th
  percentile) — and where does a homeowner apply?
  WHY IT MATTERS: we carry `prog_york_home_repair_program` as a live $5,000 accessibility/critical-
  repair GRANT, and **all four of its stored URLs point at `york.ca/support/housing/`, a page that
  does not mention the program at all.** A family following our link gets nothing.
  METHOD ALREADY TRIED (do not repeat): loaded `york.ca/support/housing/` and enumerated all 16
  programs it names — no home-repair content; `curl -L` + browser UA on four candidate paths
  (`/support/housing/home-repair`, `/support/housing/home-repair-and-accessibility`,
  `/support/financial-assistance/home-repair`, `/homerepair`) — all **404**; Wayback CDX on
  `york.ca/homerepair` — only two captures exist, both 2024-05-18, both already 404; the
  `york.ca/support/financial-assistance` hub names Ontario Works, Homemakers Services, Recreation
  Subsidies, Child Care Fee Subsidy and Rent and Utility Assistance, and **no** repair program.
  NOTE FOR THE CALLER: Council **delegated authority to the Commissioner to adjust delivery and
  eligibility "from time to time"** (Clause 1, Report 2, adopted 2014-11-13), so later changes
  leave **no council-report trail**. Documents cannot settle this; only the phone can.
  SOURCE: https://www.york.ca/support/housing/ (2026-08-19) · https://www.york.ca/media/67956/download
  STATUS: unresolved. **Do not hedge the row** — either confirm the program and repoint the URLs,
  or record it as ended. Never write "may be available".

- **area: york · York Region Transit / Access York · 1-877-464-9675 ext. 75581 (Mon–Fri 8:30–4:30)**
  QUESTION: **The Transit Assistance Program (TAP) page says "The program will run until December 31,
  2026." Is it being extended into 2027, and has Regional Council decided?** Second question: the
  page says applicants "must not currently receive transit assistance through Ontario Works or the
  Ontario Disability Support Program" — **does an ODSP recipient whose ODSP does NOT include a
  transit benefit qualify for TAP?**
  WHY IT MATTERS: both halves change the answer we give an ODSP family in York. The sunset is four
  months out; the exclusion clause is the difference between routing a family to TAP and routing
  them to their ODSP caseworker.
  SOURCE: https://www.yrt.ca/en/fares-and-passes/tap-transit-assistance-program.aspx (2026-08-19)
  STATUS: unresolved. Carry the published end date verbatim; do not assert an extension.

- **area: york · Town of Newmarket · 905-895-5193 · info@newmarket.ca**
  QUESTION: **Will the Residential Windrow Opening Pilot Program run in winter 2026/27, and does the
  September application window still apply?** Staff published an information report on 2026-05-15
  saying they hope to run it another year before a fuller report to council in 2027, but the news
  coverage states **no definitive council approval**.
  WHY IT MATTERS: the application window is **September 1–30** — it opens within days of this ledger
  entry, and the program is capped at 100 households first-come-first-served. A family told "apply
  in September" when the pilot was not renewed is harmed; a family not told is harmed more.
  SOURCE: https://www.heynewmarket.ca/windrows (page updated 2026-01-05) ·
  https://www.newmarkettoday.ca/local-news/newmarket-may-pilot-windrow-clearing-for-another-winter-12305104
  STATUS: unresolved — time-critical.

- **area: york · York Region Access York (denture authorizations) · 1-877-464-9675**
  QUESTION: beyond the **Ontario Works Adult Dental Program** (confirmed, and it expressly extends
  denture assistance to ODSP clients), **what else is on York Region's discretionary health benefits
  menu — vision/eyeglasses, prosthetics, hearing aids, medical transportation, funeral and burial —
  and what are the current dollar limits?**
  WHY IT MATTERS: `discretionary_health_benefits` is a coverage-checklist cell. The dental half is now
  settled from the Region's own page; **the rest of the menu is not published on any York Region page
  I could find**, only in generic province-wide legal-clinic summaries, which are not a York source.
  METHOD ALREADY TRIED: `york.ca/support/financial-assistance` and `york.ca/support/ontario-works`
  both load and name no health-benefit menu; the eligibility prose that DOES exist sits on the
  dental-PROFESSIONALS page, not a family-facing one.
  SOURCE: https://www.york.ca/health/dental/information-dental-and-other-health-professionals-and-educators (2026-08-19)
  STATUS: unresolved for the non-dental items. Do not generalise from other regions' menus.

- **area: york · New Leaf: Living and Learning Together · (905) 478-1418 · contactus@newleaf.ca**
  QUESTION: **what does New Leaf's fee-for-service community participation support actually cost,
  what is sold, who is eligible, and can Passport or SSAH funding pay for it?**
  WHY IT MATTERS: this is the one named open piece the orchestrator handed to finder 06 (§B8), and
  it sits on the fee-for-service axis the Toronto sweep measured at ZERO coverage — the live failure
  moment where we tell a family they have Passport money and cannot name anyone to spend it on.
  METHOD ALREADY TRIED — **SETTLED AS NOT-PUBLISHED, not as absent**: `newleaf.ca/sitemap.xml` →
  `wp-sitemap-posts-page-1.xml` enumerated **all 14 pages on the site** (privacy, home, about,
  contact, news-events, get-involved, support-new-leaf, accountability ×3, staff-profiles, 404,
  AODA, submit-post) — **there is no fee-for-service page in the sitemap at all**, and the
  fee-for-service content that does render says, verbatim: **"Under Construction — Please contact us
  if you are interested in fee-for-service community participation support opportunities."**
  The org itself is asking to be phoned. No rate, no eligibility, no funding statement anywhere.
  SOURCE: https://newleaf.ca/about/ (LOADED-OK 2026-08-19) · https://newleaf.ca/wp-sitemap-posts-page-1.xml
  STATUS: open — finder 06.

- **area: york · Reena · 905.889.6484 · info@reena.org**
  QUESTION: **(a) what are the rates for Reena's fee-for-service day programs (Pathways and
  Channels), (b) can Passport funding be used to buy them, and (c) what is Reena's street address
  for each York-Region program location?**
  WHY IT MATTERS: Reena's own Family Handbook is the first York source found that names a
  fee-for-service DS route in quotable terms — *"Reena's Residential and Family Supports Department
  is the first point of entry into our range of fee-for-service day programs, including the Pathways
  and Channels programs"* — but publishes **no rate and no funding statement**, and **no page on the
  site publishes a street address**. Six-test #5 (verifiable contact) is therefore incomplete for
  one of the largest DS agencies operating in York.
  SOURCE: https://reena.org/wp-content/uploads/2023/10/Family-Handbook_Accessible.pdf (via r.jina.ai,
  LOADED-OK 2026-08-19) · https://www.reena.org/programs-housing/support-services/
  STATUS: open — finder 06.

- **area: york · Kinark Child and Family Services · CYMH central intake 1-888-454-6275 · autism 1-800-283-3377**
  QUESTION: **what is Kinark's York Region office address (or addresses), and is there a fee for any
  of its York services?**
  WHY IT MATTERS: Kinark names York Region as its primary catchment — *"Greater Toronto Area,
  primarily in York Region, Durham Region, and Simcoe County"* — and finder 04 established it as the
  named York delivery agency for OAP CMEY/ETS, PECE and Child Care Consultation. It is inside two
  York service structures we already model. **Neither its home page nor its autism page publishes a
  single street address or any fee information.**
  SOURCE: https://www.kinark.on.ca/autism/ (LOADED-OK 2026-08-19)
  STATUS: open — finder 06.

- **area: york · AFRY — Association des francophones de la région de York · (no phone published) ·
  11685 Rue Yonge, Units A305 & A306, 3rd floor, Richmond Hill ON L4E 0K7**
  QUESTION: **what is AFRY's phone number and general email**, and does its free French-language
  mental-health service have an age gate or serve families of a person with a disability?
  WHY IT MATTERS: AFRY is the only French-language mental-health and navigation door in York Region,
  and **neither its home page nor its `sante-mentale` page publishes a phone number or an email
  address** — only a booking button and social handles (@afryyork). A francophone caregiver cannot
  phone the one francophone service in the region from anything we could publish.
  METHOD ALREADY TRIED: `afry.ca/` and `afry.ca/sante-mentale/` both LOADED-OK and carry no number;
  `afry.ca/annuaire/` 404; `afry.ca/sitemap.xml` returned **429 Retry-After 3600**.
  SOURCE: https://afry.ca/sante-mentale/ (LOADED-OK 2026-08-19, © AFRY 1994–2026)
  STATUS: open — finder 06.

- **area: york · Youthdale Treatment Centres — York Region (Aurora) · (number not established)**
  QUESTION: **is Youthdale's York Region (Aurora) site still open, what does it treat, and what ages?**
  WHY IT MATTERS: recovered from the **archived URL slugs of a dead York service directory**
  (`findhelp.uphub.ca/Home/View/youthdale-treatment-centre---york-region-auro`, last captured
  2021-10-27). Children's mental-health treatment, **not in the York inventory and not surfaced by
  any other York finder** — but the only evidence it ever existed in Aurora is an archive, so it must
  not be shipped on that alone.
  SOURCE: Wayback CDX `web.archive.org/cdx/search/cdx?url=uphub.ca&matchType=domain`
  STATUS: open — finder 06.

**Added later the same day, after the spend limit was raised and finder 04 completed its sub-agent's unfinished items:**

| Area | Row | Missing fact | Question to ask | Number | Added | Status |
|---|---|---|---|---|---|---|
| york | `prog_york_home_repair_program` ⚠ **CARRIED ROW, LIVE TODAY** | **Is the program still open, and what is the current maximum grant?** The row says $5,000. Descriptions in circulation say $7,500/yr with a $15,000 lifetime max, but nothing first-party could be found: the program is absent from all 15 of york.ca's housing child pages, `york.ca/homerepair` has 404'd since at least 2024-05-18 (Wayback CDX), and york.ca's site search is a Solr/AJAX widget a fetch-only agent cannot drive. **Council legislated indexing in 2014, so a never-updated figure is stale by construction.** ⚠ The Toronto sweep MEASURED the same shape once already — Toronto Renovates had a live-looking page for a discontinued program | "Is the Home Repair Program still accepting applications in 2026? What is the maximum grant per year and the lifetime maximum, and what are the current income and home-value thresholds?" | Access York 1-877-464-9675, TTY 905-895-4293 | 2026-08-19 | open |
| york | ADP rows (interaction) | Whether York has any **hospital-based ADP clinic** for seating/mobility or audiology. Southlake, Mackenzie Health and Oak Valley were probed and none advertises one publicly, but the hospital sites were **not exhausted** and `southlake.ca/programs-and-services/` simply 404'd — a fetch-only miss, **explicitly NOT recorded as an absence** | "Do you run an ADP-registered clinic for seating and mobility, or for hearing aids? If not, where do you send York patients who need an ADP authorizer?" | Southlake 905-895-4521 · Mackenzie Health 905-883-1212 · Oak Valley Health rehab 905-472-7525 | 2026-08-19 | open |

**Added 2026-08-19 by FINDER 04 (provincial → local delivery agent) on the Simcoe sweep:**

| Area | Row | Missing fact | Question to ask | Number | Added | Status |
|---|---|---|---|---|---|---|
| simcoe | `loc_ctn_simcoe_york` / SmartStart Hub | **The SmartStart Hub publishes NO Simcoe street address.** ctnsy.ca gives a single intake line (1-866-377-0286) and the only address anywhere on the site is the **Privacy Officer's, at 13175 Yonge Street, Richmond Hill** — a York address for a hub whose catchment is "Simcoe County or York Region". A Simcoe family that wants to walk in, or a professional sending a paper referral, has nowhere to send it. `loc_ctn_simcoe_york.address` currently reads "Sites across York: Georgina (Keswick), Markham, Newmarket, Richmond Hill, Vaughan (Maple)" — **five York sites and not one in Simcoe.** | "Where does a Simcoe family go in person for the SmartStart Hub, and what is the mailing address for a Simcoe referral? Does CTN have a Barrie or Orillia site, or is Simcoe served entirely from York plus partner sites?" | 1-866-377-0286 · OAPintake@ctnsy.ca | 2026-08-19 | open |
| simcoe | `loc_oh_athome_nsm` (school health) | **Whether the three SOUTH municipalities get a different school-health provider.** The NSM/Central branch split is settled and I did not re-derive it. What is NOT settled is the consequence for schools: OH atHome's school-health service description states coverage for "all areas **north of Highway 89**" in Simcoe, but I could find **no Central-branch page naming Bradford West Gwillimbury, New Tecumseth or Adjala-Tosorontio for school health**. Left OPEN rather than closed as an absence, because a fetch-only miss is not a verified absence. | "For a student in Bradford West Gwillimbury, New Tecumseth or Adjala-Tosorontio, which Ontario Health atHome branch coordinates School Health Support Services, and is the contracted service provider agency different from the one used north of Highway 89?" | OH atHome NSM 705-721-8010 · OH atHome general 310-2222 | 2026-08-19 | open |
| simcoe | EmployNext (KWB) — Employment Ontario SSM *(not yet a row)* | **The Service System Manager publishes no public phone.** employnext.ca and kwb.employnext.ca offer a contact form and a jobseeker registration form only. Also unresolved: **the published KWB catchment municipality list omits Barrie by name** while four of its own contracted provider sites sit in Barrie — almost certainly a publishing artefact, but it is the SSM's own list and worth one question. | "What is the public phone number for EmployNext as Service System Manager, and is the City of Barrie inside the Kitchener-Waterloo-Barrie catchment? Your published municipality list names Orillia but not Barrie." | via https://kwb.employnext.ca/ contact form | 2026-08-19 | open |

**Added 2026-08-19 by FINDER 09 (Peel zero-coverage axis sweep):**

| Area | Row | Missing fact | Question to ask | Number | Added | Status |
|---|---|---|---|---|---|---|
| peel | CMHA Peel Dufferin — Mental Health and Justice Services *(new candidate)* | **Two first-party sources disagree on the AGE FLOOR.** The agency's own page says "Anyone **18** years of age or over"; the healthline record (id 152666, updated **April 16 2026**) says "Ages **16** years and up". A 16–17-year-old's route is exactly the edge a caregiver asks about, and the two sources give opposite answers. EveryMind's Court Clinic covers 12–18 **by court order only**, so the gap may be covered — but by a different body, which is itself the answer. | "Is your Mental Health and Justice Services age floor 16 or 18? If a 16- or 17-year-old is charged in Peel, do you take them, or does it go to EveryMind's Court Clinic?" | CMHA court office **416-735-2965** (A Grenville and William Davis Courthouse, Room 321) · main 905-451-2123 | 2026-08-19 | open |
| peel | Dual Diagnosis Justice Case Manager (DDJCM) — Peel host agency *(new candidate)* | **Nobody publishes who holds the Peel DDJCM post.** The Community Networks of Specialized Care page states positions are "housed in Mental Health Agencies and some are with Developmental Services Agencies" and that "All our services are provided based on a referral from Developmental Services Ontario (DSO)" — but names no Peel/Central West host and gives no Peel contact. **CMHA Peel Dufferin is the obvious candidate given it holds the courthouse office, but finder 09 deliberately did NOT record that — it is inference, not evidence.** This is the operational door for a DD adult charged in Peel. | "Who is the Dual Diagnosis Justice Case Manager for Peel Region, and what agency are they housed in? Does a family contact DSO Central West first, or the court support team?" | CMHA court office 416-735-2965 · DSO Central West (via dsontario.ca) | 2026-08-19 | open |
| peel | CMHA Peel Dufferin — **FASD Diagnostic Clinic** *(new candidate)* | **Whether the clinic takes referrals from families who are NOT justice-involved.** It is published ONLY under Mental Health and Justice Services, and it is the only FASD diagnostic route found anywhere in Peel — against a pool whose FASD node holds 3 records and no local family organisation. **A diagnosis-seeking route discoverable only through a criminal-justice page is a first-order findability defect**, and the answer changes whether this ships as an FASD row or a justice row. | "Does the FASD Diagnostic Clinic accept referrals for someone who has no involvement with the justice system? What ages, what is the wait, and who can refer?" | 905-451-2123 · 416-735-2965 · courtsupport@cmhapeel.ca | 2026-08-19 | open |
| peel | Project Lifesaver Caledon — Caledon Meals on Wheels *(new candidate)* | **The low-income subsidy is un-quantified, and the fees are directory-sourced.** The healthline record (updated **September 3 2025**) states "an initial charge of **$400** to lease the transmitter; however, a subsidy may be available for low income participants" and "a **$10 monthly** fee for transmitter batteries". ⚠ **This is the only PAID entry on Peel's whole emergency-registry axis — every registry is free** — so a caregiver told to "register with Project Lifesaver" without the $400 would be misled. Row-critical figures should not ship on a directory alone. | "Is the transmitter lease still $400 and the battery fee $10/month for 2026? What is the low-income subsidy — how much, and what is the income test? Is there a waitlist?" | **905-857-7651 ext 122** · info@cmow.org · roxanne.dinova@cmow.org (Roxanne Dinova, Project Lifesaver Coordinator) | 2026-08-19 | open |
| peel | Peel Alternative Resolution Court (ARC) *(new candidate)* | **Whether ARC still operates under that name in 2026, and what the referral route is.** The only source is an HSJCC resource-library item dated **2019-11-05**, whose text names our exact population — "individuals who are living with mental illness, **developmental and intellectual delay, dual diagnosis**, concurrent disorders, acquired [brain injury]". Current operation is corroborated only indirectly (CMHA's staffed courthouse office; diversion described as current; the Peel HSJCC co-chair being CMHA's MHJS manager). **This is the weak leg on the strongest axis-2 find.** | "Is the Alternative Resolution Court still running at the A Grenville and William Davis Courthouse? How does a person with a developmental disability get their matter into it — who makes the referral, Crown or duty counsel or your team?" | CMHA court office **416-735-2965** (Room 321, 7765 Hurontario St, Brampton) | 2026-08-19 | open |
| peel | Alzheimer Society Peel — Tracking Devices *(new candidate)* | **The record names the Peel agent but publishes HEAD-OFFICE contact.** Eligibility is "People that may be affected by dementia and wander or a risk of being lost", and the record itself adds that the service "might also be appropriate for **people with autism and developmental disabilities**" — which is what puts it in scope. But the only numbers published are 416-488-8772 / 1-800-616-8816 / info@alzheimer.ca, i.e. provincial/national, for a program whose stated route is "referral to **First Link at Alzheimer Society Peel**". Cost is "besides the initial purchase cost, there might be monthly fees" — unquantified. | "What is Alzheimer Society Peel's own First Link line? Does First Link accept a referral for an adult with autism or a developmental disability who wanders, or dementia only? What does the device cost up front and monthly?" | 1-855-705-4636 (INFO) → ask for Alzheimer Society Peel First Link | 2026-08-19 | open |
| peel | OPP Caledon Detachment — registry absence *(closing a claim, not a row)* | **Optional first-party confirmation of a VERIFIED ABSENCE.** Finder 09 upgraded the critic's search-negative to a verified absence using three taxonomy vocabularies ("Police Services", "Wandering", "Medical Information Alerts") across both healthlines, with working controls (the same nodes carry PRP's VPR, PRP's Project Lantern, Halton Regional Police's VPR and Caledon Fire's VPR). OPP Caledon appears only as a detachment record with no program attached. **Caledon is the only Peel municipality whose residents get no police registry.** The absence meets the standard; this call would only make it first-party. | "Does the Caledon detachment participate in any vulnerable-persons registry, provincial or local? If a Caledon family wants their autistic son on a police registry, what do you tell them?" | 905-584-2241 (administration) · 1-888-310-1122 (non-emergency) | 2026-08-19 | open (low priority) |

**Added 2026-08-19 by finder 07 (named blind spots — epilepsy · meals · MyCommunityHub/DSO · residential-care operators), area: york:**

| Area | Row / candidate | Missing fact | Question to ask | Number | Added | Status |
|---|---|---|---|---|---|---|
| york | **CHATS Meals on Wheels** (new candidate) | ⭐ **The under-65 door.** Ontario Health atHome's registry says eligibility is *"Older adults 55 years and older **and adults with disabilities**"* — **a disjunction with no age floor on the disability limb**. But **CHATS's own website never mentions disability at all**: `/getting-started/` says "older adults and their caregivers" and the Meals on Wheels page publishes no eligibility section. One source each way. **This is the exact sentence the Hamilton critic proved every finder walks past** — it must not ship as "any adult with a disability" on a single registry record | "Your Meals on Wheels listing says you serve adults with disabilities as well as older adults. **Is there a minimum age on the disability stream — can a 40-year-old with a disability register?** And what are the criteria for the meal subsidy, and how do I apply for it?" | **905-713-6596** / toll-free **1-877-452-4287** · seniorshelp@chats.on.ca | 2026-08-19 | open |
| york | **Epilepsy York Region — Glimmer of Hope (GOH) Summer Camp** (new candidate) | **Ages, fee and intake are all unpublished.** The page says only that the camp runs "every summer" since 2021 and "Email us for more information" — three of the four fields a caregiver needs are absent | "What ages does the Glimmer of Hope camp take, what does it cost, when do applications open, and is there a subsidy?" | **905-640-8000** · info@epilepsyyork.org (⚠ **office open Mon–Thu 10am–4pm only**) | 2026-08-19 | open |
| york | **Penmore Financial Child and Youth with Epilepsy Awards** (new candidate) | **Does it still exist?** Named in Epilepsy Ontario's service list for EYR, and **absent from all 31 URLs of epilepsyyork.org's own sitemap**. No eligibility, no value, no deadline, no currency evidence anywhere. Classic "may have quietly ended" shape | "Do you still run the Penmore Financial Child and Youth with Epilepsy Awards? Who is eligible, what is it worth, and when do applications open?" | **905-640-8000** · joppen@epilepsyyork.org (Director of Social Services) | 2026-08-19 | open |
| york | **`residential_care_subsidy` / Housing with Supports** ⚠ **cell already filled by finders 03 and 05 — this is the one open field** | ⭐ **The per-diem rate and the Personal Allowance amount. NOW A TWO-SOURCE VERIFIED ABSENCE — stop searching.** I extracted the full text of the Region's own **51-page Standards of Care** (`york.ca/media/107186`, Dec 2021), the document that *defines the rate's role* in the eligibility formula `Per Diem Rate x Number of Days in Month + Personal Allowance = Resident Monthly Income Limit`, and **it never states either value**: a regex for every dollar figure across all 51 pages returns exactly three hits — the $10,000 asset limit and two $200 equipment thresholds. Finder 03 reached the same negative independently via budgets and annual reports | "For the Housing with Supports program: **what is the current per-diem rate, and what is the monthly Personal Allowance?** I need them to work out the income limit in your Standards of Care formula. Also — the Standards of Care says applicants must not have assets over $10,000; **is that figure still current?**" | York Region **Access York 1-877-464-9675**, TTY 1-866-512-6228 | 2026-08-19 | open |
| york | **Community Homes for Opportunity (CHO) — CMHA York Region & South Simcoe** (new candidate, HIGH confidence) | **Two things the page does not settle.** (1) **Cost** — eligibility says only "Have a qualifying source of income and be able to provide proof"; no rate, no subsidy detail. (2) **Whether CHO and York Region's Housing with Supports are the same money or two instruments.** York.ca says the route is "contact the home you are interested in"; **four separate operator records say apply to CHO first**, and CHO's age gate is **16+** against the Region's **18+** | "Is Community Homes for Opportunity the same funding as York Region's Housing with Supports, or a separate program? **What does a tenant pay, and how is that worked out?** And for a 16- or 17-year-old — CHO says 16+, but the Region's subsidy says 18+; **who funds a 16-year-old's placement?**" | **905-686-0159** · choadministrator@cmha-yr.on.ca · CMHA YR-SS **905-841-3977**, Central Intake **1-866-345-0183 ext. 3321** | 2026-08-19 | open |
| york | **Brown's Residential Home · Gordon's Residential Home · Jay-Kare Lodge · Palmer Home** (new candidates) | **Why are these four in Ontario Health atHome's directory as York mental-health/residential-care homes but NOT on York Region's published list of Housing with Supports homes?** Either they are unsubsidised, or the Region's home list is incomplete. I could not settle which from either side. ⚠ Also unsettled: the **24-vs-22 home-count discrepancy** between finders 03 and 05 | "Is your home funded under York Region's Housing with Supports program? If not, how do residents pay — is there any subsidy?" — and to the Region: "**How many homes are currently licensed under Housing with Supports, and is the list on york.ca complete?**" | Gordon's / Brown's via **CHO 905-686-0159**; Region via **Access York 1-877-464-9675** | 2026-08-19 | open |
| york | **Circle of Care — Meals on Wheels / Kosher Meals on Wheels** (new candidate) | **Price.** Its registry record's entire fee field is *"Call Circle of Care for list of pricing"*. Everything else is published and strong (eligibility **requires** a disability, and a 55+ floor) | "What do your Meals on Wheels meals cost per item, and is there a subsidy for someone on ODSP?" | **416-635-2860** · info@circleofcare.com | 2026-08-19 | open |
| york | **Langar Seva Meal and Support Services** (new candidate — ⭐ the only York-serving meal delivery with **no age gate**, and it is free) | **Contact details not captured.** I read its eligibility, catchment, cost and referral route off the registry record but never extracted its phone block, and never loaded `langarseva.ca`. The verifier can pull both without phoning — **listed here so the gap is not lost** | (desk task, not a call): pull the phone/email from `centralhealthline.ca/displayService.aspx?id=166572` and load `langarseva.ca` | — | 2026-08-19 | open |
| york | **Lions Foundation of Canada — Seizure Response Dog Guides** ⛔ **intake CLOSED** | **Cost is not established** (widely described as free; I loaded no page saying so), and **no reopening date is published** — the page says "we do not have a date when applications will reopen". ⚠ **Epilepsy York Region's own site still refers York families here**, so an answer naming seizure-response dogs without naming the closure is wrong today | "Are Seizure Response Dog Guide applications still closed, and is there any expected reopening date? And is there any cost to the client?" | **(905) 842-2891** · client-services@dogguides.com | 2026-08-19 | open |
