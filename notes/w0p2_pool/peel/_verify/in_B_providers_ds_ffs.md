# Peel verification input — cluster B_providers_ds_ffs (38 candidates)

## P021 — Respite care (overnight) — Region of Peel
- **kind**: program
- **modality**: 00 orchestrator-browser | 03 cmsm
- **catchment**: Region of Peel; 8 beds at the Seniors Health and Wellness Village at Peel Manor, Brampton; 1 bed at the Vera M. Davis Centre, Caledon
- **disability_hook**: "Respite care is appropriate for adults who are frail, living with dementia, a disability, chronic illness, or other conditions. They are required to be 18 years or older and have a valid Ontario health card."
- **ages**: 18+, no upper bound
- **cost**: "a daily fee of $82.04 for short-term respite. A subsidized fee based on income may be available for those who qualify."
- **route**: "Contact the Integrated Care Coordinator at 905-791-6905 ext. 7663 or by email." Bookings accepted on 10 days' notice or less, 6–8 weeks preferred. Peel Manor: minimum 7-day, maximum 2-week stay; first stay for new clients limited to 2 nights. Davis Centre: minimum 13 nights, reserved for in-person Adult Day Services clients.
- **urls**: https://www.peelregion.ca/services/respite-care — LOADED-OK (browser, accordions expanded)
- **contact**: 905-791-6905 ext. 7663
- **currency_evidence**: current published fee; "Fees are reviewed and updated annually"; live booking guidance
- **confidence**: high — found independently by the orchestrator and by finder 03 (its extract record 2)
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Filed under Long Term Care, which is why every disability-shaped crawl missed it, and named for seniors while its own eligibility names disability with no upper age. **Nine beds for 1.5 million people.** ⚠ The 2-night first-stay rule is the opposite of what the 7-day minimum implies and a family reading only the minimum would think a trial impossible. Carry the Region's own framing: "Respite care is not only for crisis situations… It is designed to prevent crisis, not respond to one."
- **provenance**: 00_orchestrator_browser.md §12a || A–Z services index / Long Term Care

## P023 — Bathing assistance program — Region of Peel
- **kind**: program
- **modality**: 00 orchestrator-browser | 03 cmsm
- **catchment**: Sheridan Villa, 2460 Truscott Dr., Mississauga
- **disability_hook**: "Adults who are having trouble with at-home facilities are eligible. This could include seniors, people with disabilities or individuals recovering from an illness, accident, or surgical procedure."
- **ages**: adults; no ceiling published
- **cost**: "$10.56 for a one-hour appointment. You may be able to apply for a subsidy to help with the cost."
- **route**: "Contact Kelsey Schiller at 437-224-8932… Appointments need to be made at least 24-hours in advance."
- **urls**: https://www.peelregion.ca/services/bathing-assistance-program — LOADED-OK (browser)
- **contact**: 437-224-8932
- **currency_evidence**: current published fee reviewed annually
- **confidence**: high — found independently by the orchestrator and by finder 03 (its extract record 4)
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: The one concrete answer in Peel to a caregiver who physically cannot bathe the person they care for — the Region's own words: "supports caregivers who can't help their loved ones to bathe at home because of their own physical or health limitations, their loved ones physical limitations, or inadequate bathroom facilities." Also provides hair washing, nail care, shaving, minor wound dressing changes, weight monitoring and referral. ⚠ "You will need to arrange your own transportation" is the binding constraint for this population and must travel with the row (route: TransHelp, or the Taxi Voucher Program). Partial cover for `homemaking_support` — flag, do not conflate.
- **provenance**: 00_orchestrator_browser.md §12c || A–Z services index / Long Term Care

## P024 — Peel Respite Services (CDRCP) — the respite registry
- **kind**: administrator
- **modality**: 00 orchestrator-browser | 02 211index | 04 provlocal | 06 snowball
- **catchment**: Region of Peel
- **disability_hook**: "Respite care is a family support service that promotes active living and provides temporary relief from the physical and emotional demands involved in caring for a family member who has a disability." Access principle: "To develop and maintain a coherent access process for families of children and adults requiring respite options."
- **ages**: children AND adults, stated — covers the full 0-65 band
- **cost**: not published; the service is "funded in partnership with the Government of Ontario"
- **route**: Family Registration / Provider Registration on infopeel.ca/respite; "Respite Facilitators activate provider and family profiles, generate matches through the database"; classified ads for connections outside matched profiles. Office hours Mon/Wed/Fri 8:30-5, Tue/Thu 8:30-7:30.
- **urls**: https://snipeel.ca/record/CDR0095 — LOADED-OK (browser) · https://infopeel.ca/respite/ — LOADED-OK (browser)
- **contact**: 905-890-9432 · TTY 905-890-8089 · toll-free 1-888-836-5550 · peelrespiteservices@cdrcp.com · 75 Watline Ave Unit 103, Mississauga ON L4Z 3E5; directory field "Accessibility: Fully Accessible"
- **currency_evidence**: site footer "© 2026 CDRCP"; live Family and Provider registration; "funded in partnership with the Government of Ontario"; published twice-weekly evening hours; directory record "Last Full Update: 07 Apr 2025" — maintained AFTER the respiteservices.com wind-down of 2025-04-01
- **confidence**: high — found independently by the orchestrator and by finder 04 (its extract record 17)
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: ★ Settles `respite_provider` and INVERTS Toronto's verified absence. Not a maintained record for a wound-down service — a live provider-MATCHING registry with an open database, open registration on both sides, and classified ads, i.e. the exact function respiteservices.com performed for Toronto and lost on 2025-04-01. Also delivers in-home and community one-to-one support and helps families implement SLP/OT recommendations. Peel also has 25 records in snipeel.ca's Respite node and nine municipally-run overnight beds. "There is no respite registry for your area" is Toronto's answer and is wrong for Peel. ⚠ Needs the eligibility prose from infopeel.ca/respite before it ships — hence NO-ELIGIBILITY-PROSE. ⚠ 75 Watline Ave Unit 103 also hosts The Indigenous Network; finder 04's C5 flags a possible directory conflation — it is a multi-tenant building, so confirm rather than "fix".
- **provenance**: 00_orchestrator_browser.md §15 || EXTRACT-COMPLETER PASS, Step C — `peel.cioc.ca` SubjID 1827 (Respite care) and `snipeel.ca` GHID=89 || 04_provlocal.md §C || 06_snowball.md — Peel Respite Services ---

## P025 — Oliver House — Peel Region supportive housing
- **kind**: program
- **modality**: 00 orchestrator-browser
- **catchment**: Region of Peel — the Region's supportive housing programme, delivered with Oliver House as a partner agency
- **disability_hook**: "Specifically designed for those who do not qualify for long-term care, Oliver House serves as a safe and affordable home for tenants requiring supervision and assistance. Peel Region's supportive housing program aims to help individuals with serious mental illness achieve and maintain stability by offering appropriate housing and support services… ensuring that those in need of 24-hour supportive care receive essential housing, meals, and services."
- **ages**: "vulnerable adults"; no ceiling published
- **cost**: NOT PUBLISHED — no per-diem, rent or room-and-board figure anywhere → phone ledger
- **route**: "Email oliverhousecorbett@gmail to request a residential home referral application… send the form back by email or fax: 519-927-5677. If you need help completing the referral form, call 519-927-5285… initial screening → intake appointment → tour → finalize"
- **urls**: https://peelregion.ca/housing-social-support/homeless-support/transitional-housing — LOADED-OK (browser, accordions expanded)
- **contact**: **oliverhousecorbett@gmail.com** (the Region's page drops the `.com`) · 519-927-5285 · fax 519-927-5677 · **18186 Heart Lake Rd, Caledon L7K 1Z6** — the 519 numbers are CORRECT, that is the Caledon/Belfountain exchange
- **currency_evidence**: live on the Region's current transitional-housing page; "Housing With Supports" returns 26 results site-wide on the corrected search parameter
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Settles `residential_care_subsidy`, which looked empty only because Peel does not use the vocabulary — `domiciliary` returns two by-laws and `"residential care"` returns ZERO site-wide. Clears our SMI functional-impairment test four ways ("requiring supervision and assistance", "activities of daily living", "24-hour supportive care", "do not qualify for long-term care"). ⚠ ONE defect, not two (critic §1.13 corrected my §21): the Region's page truncates the email to `oliverhousecorbett@gmail`, dropping the `.com` — ship the full address. **The 519 phones are CORRECT**; Oliver House is in rural northwest Caledon, which is in the 519 area code, and "fixing" them would have broken a working contact. Operated by **SHIP (Community Homes for Opportunity) "in partnership with Region of Peel"**, rent-geared-to-income, TWO streams: **CHO 47 beds** (apply via SHIP) and **Housing With Supports 7 beds** (apply by email/fax). HWS is the modern domiciliary-hostel instrument, which is what makes the cell PRESENT.
- **provenance**: 00_orchestrator_browser.md §21a

## P037 — VON Peel Region — Community Support Services (Meals on Wheels + Supports for Daily Living)
- **kind**: provider
- **modality**: 00 orchestrator-browser
- **catchment**: Peel Region
- **disability_hook**: "Older adults and people with disabilities, who need physical, social, or emotional supports" (per finder 09's read of the eligibility field). Service description: Meals on Wheels — "volunteers deliver nourishing meals to people unable to cook or shop for themselves"; Supports for Daily Living — "24-hour pre-scheduled or urgent on call response … by trained personal support workers (PSWs) * personal care could include bathing, dressing, grooming, medication assistance/reminders, light food preparation"
- **ages**: not stated; much of the surrounding programming is seniors-framed
- **cost**: not transcribed
- **route**: "eligibility is determined by individual assessment * contact Mississauga Halton Central Registry at 905-281-4443"
- **urls**: https://www.centralwesthealthline.ca/displayService.aspx?id=61229 — LOADED-OK (browser)
- **contact**: Mississauga Halton Central Registry 905-281-4443
- **currency_evidence**: live healthline record
- **confidence**: high — found independently by finder 09 and by the orchestrator
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Peel's Meals on Wheels operator, with an explicit disability clause in its eligibility and a Supports for Daily Living stream that is effectively attendant care. ⚠ The SMART exercise and supportive-housing streams on the same record ARE seniors-framed — do not carry the whole record as in-scope; the MOW and SDL lines are the ones with a functional rather than an age gate.
- **provenance**: 00_orchestrator_browser.md §31; 09_axes_hunt.md axis 5

## P076 — Caledon Community Services in-branch service points at Caledon Public Library
- **kind**: provider
- **modality**: 01 municipal
- **catchment**: Town of Caledon; three named library branches.
- **disability_hook**: none stated for the in-branch service points themselves. The disability hook lives in CCS's own transportation service, which the Town describes as: "Door to door accessible transportation service available daily for Caledon older adults, and people with disabilities. Transportation to: medical appointments, grocery shopping, day and wellness programs, support groups and social events." and, for our age band: "An additional service: transportation for Caledon residents aged 8-59 wishing to attend a medical appointment, wellness and employment programs, support groups within Caledon or transfer points to access public transit between 6 a.m. and 6 p.m."
- **ages**: **8–59** for the second CCS transportation stream, as published by the Town. ⚠ **CCS's OWN site says "Persons with a disability 16+"** — see finder 07's `07_gapfill.md` for the reconciliation; the two sources describe different streams and the Town's page is the older of the two.
- **cost**: not published on the Town page.
- **route**: "Please note registration in advance is required." Bookings **905-584-2300 ext. 217, 218, 221, or 264 | bookings@ccs4u.org**. In-branch schedule as published: "Meet Room, Caledon East Branch, Caledon East Community Complex, 6215 Old Church Rd., Caledon East, ON — Tuesdays 10 a.m. – 5 p.m. — Employment and Training, Community Resources" · "Think Tank, Southfields Village Branch, Southfields Community Centre, 225 Dougall Ave., Caledon, ON — Wednesdays 10 a.m. – 5 p.m. — Employment and Training, Community Resources" · "Meeting Room A, Albion Bolton Branch, Albion Bolton Community Centre, 150 Queen St. S. Bolton, ON — Thursdays 10 a.m. – 5 p.m. — Employment and Training"
- **urls**: https://caledon.library.on.ca/caledon-community-services-and-caledon-public-library-partner-to-improve-access-to-life-changing-services/ — LOADED-OK · https://www.caledon.ca/en/town-services/programs-and-services.aspx — LOADED-OK · https://ccs4u.org/health/transportation — linked from the Town's accessibility page
- **contact**: 905-584-2300 ext. 217/218/221/264 · bookings@ccs4u.org
- **currency_evidence**: partnership launch dated **October 1–2, 2024**; the Town's 2026 accessibility page still lists CCS as the Caledon specialized-transportation route.
- **confidence**: medium-high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: (the physical service points), with the CCS organisation itself worked up in `07_gapfill.md` / `02_211index_verify_A.md` §12 || The in-branch service points are the concrete, addressable, weekly-scheduled way a Caledon family reaches CCS without a phone call — a real routing fact for the region's rural third. **Caledon Community Services is named as Caledon's local delivery agent by TWO independent sources — the Town's own accessibility Resource Centre and the Region of Peel's own accessible-transit page — and it is absent from our inventory.**
- **provenance**: 01_municipal_sub_caledon.md — "Caledon Community Services (CCS) in-branch service points at Caledon Public Library (ROUTING KNOWLEDGE)"

## P093 — Mary Centre
- **kind**: provider
- **modality**: 02 211index
- **catchment**: (verbatim) "integrated support services" for people with developmental disabilities, in "**Toronto, Peel, and York Region**". Real Peel Region Office in Brampton.
- **disability_hook**: No verbatim eligibility paragraph is published. The operative gate is **developmental disability + the DSO route**, which in Ontario means a confirmed developmental disability and age 18+. → NO-ELIGIBILITY-PROSE at the org level.
- **ages**: not published numerically; the DSO-referral route implies adults 18+.
- **cost**: none published. **Passport Funding can be used to purchase Mary Centre services** — a concrete, actionable funding interaction worth carrying.
- **route**: **Mary Centre is NOT direct-apply for its funded stream.** (1) Contact your local Developmental Services Ontario (DSO) office; (2) DSO provides a referral to Mary Centre; (3) Passport Funding can be used for services. DSO published as 1-855-DS-ADULT (1-855-372-3858) · www.dsontario.ca.
- **urls**: https://www.marycentre.com — LOADED-OK
- **contact**: **Peel Region Office (Brampton): 1 Bartley Bull Parkway, Suite 18, Brampton ON L6W 3T7 · 905-866-6300 · fax 905-866-6304.** Toronto office: 842 Wilson Avenue, 2nd Floor, Toronto ON M3K 1E5 · 416-630-5533. Email support@marycentre.com.
- **currency_evidence**: **STRONG** — a dated **Executive Director Update, August 2026** on the own site (current month at time of check). Unambiguously live.
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Developmental-disability provider with a real Brampton office, current as of the month of the check, explicitly **Passport-purchasable**, and reachable only through DSO Central West (which the inventory already carries) — so it slots directly onto an existing routing spine. Programs: Community Connections Support · **Respite Care** · Faith Inclusion/Outreach · Day Programs (Toronto & Peel) · Residential support. The Respite Care stream fills a checklist cell. The **Faith Inclusion/Outreach** stream is a culturally-specific (Catholic-origin) option — the counterpart to DEEN's Muslim-community framing. Ship with the org-level eligibility recorded as "developmental disability, via DSO referral" and flagged as not-verbatim.
- **provenance**: 02_211index_verify_A.md §9

## P096 — Caledon Community Services (CCS) — Specialized Transportation
- **kind**: program
- **modality**: 02 211index | 06 snowball
- **catchment**: (verbatim) rider must reside "**within the municipal boundaries of the Town of Caledon, generally defined as south of Highway #9, North of Mayfield Rd, East of Winston Churchill Blvd and West of Albion-Bolton Townline**."
- **disability_hook**: "**All Caledon seniors 60+. Persons with a disability 16+.**" · "**Caledon residents unable to drive because of a short or long-term medical disability or are experiencing mobility issues**" · "**People who require dialysis**" · "Transportation needed due to a temporary medical need". TransHelp clients and York Region/WheelTrans transfer riders also qualify.
- **ages**: **16+ for disability** (60+ for seniors). The site's own eligibility quiz branches on "ages 13-59" and "Caledon resident 16-59 or 60+", confirming under-65 service in the site's own logic.
- **cost**: **Registration is FREE.** Specialized Transportation fares: Caledon **$4** · Orangeville shopping **$4** · Orangeville medical **$5** · Mall trips **$5** · Medical to Brampton, Etobicoke, Woodbridge, Georgetown, Newmarket **$10** · Medical to Mississauga **$20** · Medical to Toronto **$30**. Community Transportation: Caledon **$4** · Orangeville shopping **$4** · cross-boundary transfer points TBD. **"Escorts ride free."**
- **route**: (verbatim) "**Ride requests must be received a minimum of two business days before the ride is required. Rides can be booked a maximum of seven days in advance.**" Last-minute rides accommodated if space allows. Online booking at bookyourride.ccs4u.org; walk-in at Evolve Caledon (Upper Level), 4 Industrial Rd, Bolton.
- **urls**: http://www.ccs4u.org — 403 direct (bot-block), LOADED-OK via r.jina.ai · /health/transportation/* — LOADED-OK · sitemap.xml pulled via curl for real slugs + lastmod
- **contact**: (905) 584-2300 ext. 217, 218, 221 · Toll Free 1-833-552-2748 ext. 218 · bookings@ccs4u.org · Manager of Transportation Fay Davy, 905-951-2330 ext 204, fdavy@ccs4u.org · mailing 55 Healey Rd., Unit 10, Bolton ON L7E 5A2.
- **currency_evidence**: **STRONGEST IN THE WHOLE MODALITY.** Sitemap shows `/health/transportation/transportation-faq` and `/health/transportation/eligibility-quiz` **lastmod 2026-07-17**; all `/health/*` program pages lastmod 2026-05-25; `/donate/*` lastmod **2026-08-19 — the day of the check**. Also a **$168,600 Ontario Trillium Foundation grant to expand transportation services** — an expansion signal, not a contraction.
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: A published, dated, disability-specific transportation service with a full fare table, serving persons with a disability from **age 16**, in **Caledon** — the thinnest municipality in the Peel inventory. **It carries a counter-intuitive routing rule that must be carried or we will send people to the wrong door:** "**Those requiring mobility aids (wheelchair/walker) must apply to Region of Peel's TransHelp program instead.**" A caregiver would reasonably assume the opposite (accessible transport = wheelchair transport); the wheelchair-accessible buses in the fleet are for the *other* riders. Also note the destination list explicitly covers **employment and post-secondary education** trips, so it indirectly delivers disability employment access. Escorts ride free — directly relevant to caregivers.
- **provenance**: 02_211index_verify_A.md §12a || 06_snowball.md — Caledon Community Services Specialized Transportation ---

## P097 — Caledon Community Services (CCS) — Respite Companionship
- **kind**: program
- **modality**: 02 211index | 06 snowball
- **catchment**: Caledon (CCS service area).
- **disability_hook**: "**Available for seniors and adults with disabilities**" — explicitly **not** limited to 65+.
- **ages**: adults; no numeric range published.
- **cost**: "**This is a paid service program**" — **no dollar amount published.** OPEN. PHONE candidate.
- **route**: Contact by email or phone to access the registry. Workers "available 24/7/365".
- **urls**: http://www.ccs4u.org (via r.jina.ai) — /health/respite-companionship — LOADED-OK
- **contact**: (905) 584-2300 Ext. 225 · kshadlock@ccs4u.org
- **currency_evidence**: `/health/*` sitemap lastmod **2026-05-25**; site actively maintained (donate pages lastmod 2026-08-19).
- **confidence**: high on existence and eligibility; low on cost
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: A **respite** service — a checklist cell — that is disability-specific, explicitly under-65-inclusive, in **Caledon**, and completely absent from the community index's picture of CCS. Light meal prep, community accompaniment and personal companionship, in homes or community settings. Ship with the rate recorded as "paid service, amount not published — obtain from kshadlock@ccs4u.org / (905) 584-2300 ext. 225". See PHONE record #35.
- **provenance**: 02_211index_verify_A.md §12b || 06_snowball.md — CCS Respite Companionship ---

## P129 — Trillium Health Partners — Peel Behavioural Services
- **kind**: provider
- **modality**: 02 211index
- **catchment**: Areas Served: "Peel Region". Clients "must be over the age of two and **live in the Region of Peel**".
- **disability_hook**: (verbatim) "Their clients are **individuals with developmental disabilities, including individuals with Autism Spectrum Disorder, who are experiencing behavioural difficulties**. They must be over the age of two and live in the Region of Peel. All treatment and consultation is provided through a structured learning program using the principles of **Applied Behavioural Analysis (ABA)**." Eligibility field: "Ages: 2 year(s) and up".
- **ages**: **2 and up — no upper bound.** Unusual and valuable: most behavioural services stop at 18.
- **cost**: **Fees: None.**
- **route**: Contact directly; services listed as "functional behavioural assessments, individual behavioural programs, brief interventions, consultative assistance, educational sessions, and parent training".
- **urls**: https://peel.cioc.ca/record/CDR0049 — LOADED-OK · http://www.peelbehaviouralservices.ca — listed on the record
- **contact**: **905-712-4124** · 5770 Hurontario St, Ste 101, Mississauga ON L5R 3G5 (the same building as ICDSP, record 39).
- **currency_evidence**: Last Full Update **10 Jun 2026** — two months before this check.
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: **Peel's free, publicly funded behavioural services agency — the brief's "behavioural services" category, and the inventory has nothing in it.** Free, no upper age limit, ABA-based, and it explicitly serves the dual-diagnosis population (developmental disability plus behavioural difficulty) that falls between the developmental and mental-health systems. Includes **parent training**, which makes it a caregiver-facing service as well as a client-facing one.
- **provenance**: EXTRACT-COMPLETER PASS, Step C — SubjID 200/201/654/587; `snipeel.ca` GHID=84

## P133 — Kerry's Place Autism Services — Community Services
- **kind**: provider
- **modality**: 02 211index
- **catchment**: Areas Served: "Dufferin County ; Halton Region ; **Peel Region** ; Wellington County". Brampton office.
- **disability_hook**: (verbatim) "**All ages; must have a diagnosis under Pervasive Development Disorder spectrum/Autism Spectrum Disorder**"
- **ages**: **All ages** — explicitly, which is rare and valuable across the 18 transition.
- **cost**: **Fees: None.**
- **route**: (verbatim) "**Referrals made by individuals, families, or professionals**" — self-referral accepted.
- **urls**: https://peel.cioc.ca/record/CDR0155 — LOADED-OK · http://www.kerrysplace.org/Public/Home.aspx
- **contact**: **905-457-1130** · 178 John Street, Suite 300, Brampton ON L6W 2A4. Funding: Provincial (MCSS / MCYS) ; Donations.
- **currency_evidence**: Last Full Update **17 Mar 2026**.
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Ontario's largest autism-specific agency, with a **Brampton office and free, self-referrable, all-ages** community services: consultation and support to individuals, families, schools and other agencies on behavioural supports, communication strategies, life and social skills and long-term planning. It also carries a **respite** subject tag and appears in the `snipeel.ca` respite node, and it is one of the five partner agencies behind Kids Pathways Peel (record 85). The **hard diagnosis gate** ("must have a diagnosis under PDD spectrum/ASD") is the operationally decisive fact and must be carried — families still awaiting assessment are excluded here, and should be routed to PIRS (record 38), which explicitly does not require one.
- **provenance**: EXTRACT-COMPLETER PASS, Step C — SubjID 152/201/654/1827

## P136 — Rosa's Centre
- **kind**: provider
- **modality**: 02 211index
- **catchment**: Areas Served: "Peel Region ; Vaughan". Brampton site.
- **disability_hook**: (verbatim) "**Care for anyone with a physical, intellectual, or developmental disability**". Eligibility field (verbatim): "**Contact Service Provider. Simple Application over age of 21**".
- **ages**: **21+.**
- **cost**: (verbatim) "Service ; **Day Program - $80 - $100 per day**"
- **route**: (verbatim) "Simple Application" — contact the provider.
- **urls**: https://peel.cioc.ca/record/CWL0214 — LOADED-OK · http://www.rosascentre.com
- **contact**: **905-791-7444** · learn@rosascentre.com · 221 Deerhurst Drive, Unit 10, Brampton ON L6T 5L7. Funding: Provincial ; Donations ; Private.
- **currency_evidence**: Last Full Update **14 Jan 2026**.
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: A **Brampton** adult day program with a **published price band ($80–$100/day)** and eligibility that spans physical, intellectual AND developmental disability. Carries **respite** and **caregiver relief** subject tags as well as day programs. Together with Luso (record 54) and SNAPSO (record 4) this gives Peel three priced adult day options with genuinely different eligibility — which is exactly the comparison a caregiver cannot currently make. The programme content is published in unusual detail: life skills, reading, spelling, communication, exercise, food preparation and safe handling, personal care and hygiene, basic computer skills, community outings, money management.
- **provenance**: EXTRACT-COMPLETER PASS, Step C — SubjID 558/325/1827/587/1612

## P138 — Peel Association for Handicapped Adults (PAHA)
- **kind**: provider
- **modality**: 02 211index
- **catchment**: Areas Served: "Peel Region".
- **disability_hook**: (verbatim) "Group of disabled and able bodied persons whose objective is to promote the interests of **physically disabled adults within the Region of Peel** * provides recreational activities (outings, dinners, crafts, bowling)". Eligibility field: "Ages: 18 year(s) and up".
- **ages**: **18+.**
- **cost**: (verbatim) "Membership - **$15/yr/person** (includes newsletters)"
- **route**: (verbatim) "**Self referral**"
- **urls**: https://peel.cioc.ca/record/CDR0284 — LOADED-OK · http://www.pahapeel.ca/
- **contact**: **no phone or email published on the record** — website only. That absence is itself the operational fact.
- **currency_evidence**: **Last Full Update 27 Jul 2026** — three weeks before this check, and the freshest record in this batch.
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: A peer-run, self-referrable, **$15/year** social and advocacy group for physically disabled adults across all of Peel, with a July-2026 update date. Low-cost peer community is a category the inventory has almost nothing in, and the self-referral route means no gate at all. Carry the **no-published-phone** fact explicitly, as with DSAP (record 6).
- **provenance**: EXTRACT-COMPLETER PASS, Step C — SubjID 1612/39

## P153 — Recreational Respite
- **kind**: provider
- **modality**: 02 211index
- **catchment**: Areas Served (verbatim): "Halton Region ; **Peel Region** ; See website for more locations (Ontario). Boundaries None"
- **disability_hook**: (verbatim) "Recreational Respite promotes inclusion and nurtures social health for **children, youth and adults with disabilities, mental health experiences, and other barriers to participation** across Canada." Eligibility field: "Ages: **2 year(s) and up**".
- **ages**: **2 and up, no upper bound** — spans the whole population.
- **cost**: (verbatim) "Service - Hourly ; **One-to-one services: Discovery fee, hourly rate. Group programs: Program fees**" — **fee-charging, no figures published.** PHONE candidate.
- **route**: (verbatim) "One-to-one services: Please call 1-877-855-7070 or email info@recrespite.com to inquire. **An initial individual discovery (assessment) is required (provided in-home).** Group programs: Registration required via groups@recrespite.com or 1-877-855-7070"
- **urls**: https://peel.cioc.ca/record/CDR0891 — LOADED-OK · http://www.recrespite.com/ · Instagram https://www.instagram.com/recrespite/
- **contact**: **1-877-855-7070** · info@recrespite.com · groups@recrespite.com. No fixed Peel address (a delivered-to-you service).
- **currency_evidence**: Last Full Update **04 Jun 2026** — two months before this check.
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: A **current, fee-for-service one-to-one respite provider delivering in-home, at day camps and in the community** across Peel, with no age ceiling and an unusually broad hook that includes "mental health experiences and other barriers to participation". Complements Peel Respite Services (record 37): the registry coordinates access, this is a provider that can actually be purchased — including with Passport or SSAH funds, which is the obvious interaction to model. Carry the **in-home discovery assessment and discovery fee** as the entry step; families are surprised by a paid assessment before service begins. Fee amounts unpublished — see phone record 88.
- **provenance**: EXTRACT-COMPLETER PASS — SubjID 1827; `snipeel.ca` GHID=89

## P156 — Options Mississauga
- **kind**: provider
- **modality**: 02 211index | 06 snowball
- **catchment**: Areas Served: "Greater Toronto Area". Port Credit, Mississauga site.
- **disability_hook**: (verbatim) "Options Mississauga provides unique programs, including **employment training and paid work experience, for individuals aged 18+ who are neurodiverse or have an intellectual disability**, empowering them to build skills, confidence, and independence. Our vision is an inclusive and diverse community where everyone has access to meaningful and accessible **paid employment** as an integral element of community inclusion."
- **ages**: **18+.**
- **cost**: not published on the record. OPEN.
- **route**: not published. Contact directly.
- **urls**: https://peel.cioc.ca/record/CDR0290 — LOADED-OK · http://www.optionsmississauga.org · Instagram https://www.instagram.com/optionsmississauga/
- **contact**: **905-274-8663** · opportunity@optionsmississauga.org · 113 Lakeshore Rd W, Mississauga ON L5H 1E9.
- **currency_evidence**: Last Full Update **20 Feb 2026**.
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: **The one genuine disability-employment service this sweep found in Peel**, and the brief listed disability employment supports as a checklist category. It is a **social enterprise operating a real retail printing and office-services store since 1993**, using it as the training floor — so the work experience is **paid** and real, not simulated. It explicitly serves **neurodiverse** people as well as those with intellectual disability, which is broader than a diagnosis gate. This is the answer to the gap left when CCS Caledon's employment stream was confirmed **not** disability-specific (record 16) and ODSP-ES was settled as First-Nations-sites-only. Fees and intake route are unpublished and should be obtained.
- **provenance**: EXTRACT-COMPLETER PASS — SubjID 587/2239 || 06_snowball.md — Options Mississauga ---

## P193 — ErinoakKids — SmartStart Hub for Peel, Halton and Dufferin
- **kind**: program
- **modality**: 04 provlocal
- **catchment**: "Peel, Halton and Dufferin regions"
- **disability_hook**: "The SmartStart Hub at ErinoakKids is for those not sure what their child's needs may be, or what services are available, but it is not the only way to access children's services."
- **ages**: "children and youth from birth until the age of 19, or up to age 21 if they are in school and living in Ontario"
- **cost**: "There is no fee to connect with the SmartStart Hub at ErinoakKids."
- **route**: call 905-855-2690 and press 9, or 1-877-374-6625, or the online registration form; Service Navigators call back within two business days, 08:00–16:00
- **urls**: https://www.erinoakkids.ca/all-services/accessing-services/smartstart-hub — LOADED-OK · https://www.erinoakkids.ca/smartstarthubregistration — surfaced · https://www.erinoakkids.ca/services/smartstart-hub — n/a
- **contact**: 905-855-2690 ext. 9 · 1-877-374-6625 · Brampton 10145 McVean Drive · Mississauga 1230 Central Parkway West · Oakville 2000 Glenorchy Road · Orangeville 224 Centennial Road Units 8-11
- **currency_evidence**: live registration form and current callback SLA
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Fills the open `smartstart_or_child_access` checklist cell. Org is carried; the designation and the press-9 route are not.
- **provenance**: 04_provlocal.md §B

## P194 — ErinoakKids — Preschool Speech and Language Program (Peel/Halton/Dufferin)
- **kind**: program
- **modality**: 04 provlocal
- **catchment**: children who reside in "Peel, Halton or Dufferin"
- **disability_hook**: "Children with speech and/or language problems, aged six months until June 30 of the year they are eligible to enter junior kindergarten (JK)"
- **ages**: 6 months to JK entry; previous recipients re-referred "up until April 1 of the year that they are about to enter JK"
- **cost**: not stated on the page
- **route**: online referral form, or the Communication Check Up tool first
- **urls**: https://erinoakkids.ca/all-services/services/preschool-speech-and-language — LOADED-OK · https://www.ontario.ca/page/preschool-speech-and-language-program — provincial programme
- **contact**: 905-855-2690 (ErinoakKids main)
- **currency_evidence**: live referral form carrying current-year deadline wording
- **confidence**: high (delivery) / medium (the phrase "lead agency")
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: The two deadlines (June 30, April 1) are exactly the operational detail families miss. Do NOT assert "lead agency" — ErinoakKids' own pages don't use the term.
- **provenance**: 04_provlocal.md §B

## P198 — ErinoakKids — Ontario Autism Program delivery (CMEY, Entry to School, Urgent Response, Core Clinical)
- **kind**: program
- **modality**: 04 provlocal
- **catchment**: "children and youth who are registered with the Ontario Autism Program and reside in the Regions of Peel, Halton or Dufferin County"
- **disability_hook**: Entry to School — "open to children aged three to six years of age registered with the OAP and entering school for the first time"; CMEY — "support families with young children ages 12 months to four years"; URS — "provides time-limited services and supports intended to respond rapidly to a specific need" (self-harm, harm to others, property damage)
- **ages**: CMEY 12 months–4 · ETS 3–6 · URS birth–18
- **cost**: funded through the OAP; OAP registration required
- **route**: register with the OAP, then contact ErinoakKids. ETS delivered "in groups in a classroom-style setting at ErinoakKids' clinical sites in Brampton, Mississauga and Oakville"
- **urls**: https://www.erinoakkids.ca/all-services/services/autism-services/service-offerings — LOADED-OK · /entry-to-school, /autism-aba — surfaced
- **contact**: 905-855-2690
- **currency_evidence**: current service-offerings page listing all three funded streams
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Toronto measured OAP local delivery at ZERO coverage; this is the Peel equivalent and it is fully sourced. URS in particular is the escalation route families never hear about.
- **provenance**: 04_provlocal.md §B

## P199 — OAP Foundational Family Services — ErinoakKids and Kerry's Place are the Peel-serving providers on the provincial list
- **kind**: program
- **modality**: 04 provlocal
- **catchment**: listed under Central Region. Route note: the province states families "can access foundational family services from any of the providers listed – regardless of where you live" — FFS is NOT catchment-bound
- **disability_hook**: "Everyone registered in the Ontario Autism Program is eligible to receive foundational family services."
- **ages**: "children under 18 registered with the Ontario Autism Program"
- **cost**: "available at no cost for families with children under 18 registered with the Ontario Autism Program"
- **route**: contact any listed provider directly
- **urls**: https://r.jina.ai/https://www.ontario.ca/page/ontario-autism-program-foundational-family-services — LOADED-OK (direct ontario.ca fetch returned 403; the r.jina.ai proxy cleared it)
- **contact**: ErinoakKids 905-855-2690 · Kerry's Place 905-841-6611 (both as published on the provincial list)
- **currency_evidence**: current ontario.ca provider list
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: The "any provider regardless of where you live" rule is a genuine unlock — it defeats the catchment assumption families and we both make.
- **provenance**: 04_provlocal.md §B

## P201 — Child Development Resource Connection Peel (CDRCP) / InfoPeel
- **kind**: provider
- **modality**: 04 provlocal
- **catchment**: Region of Peel — Brampton, Caledon, Mississauga
- **disability_hook**: InfoPeel provides "free resources on specialized services for children, youth, and adults with special needs"
- **ages**: birth–6 (EarlyON); "children, youth, and adults" (InfoPeel)
- **cost**: free
- **route**: phone or the InfoPeel site
- **urls**: https://cdrcp.com/ — LOADED-OK · https://infopeel.ca/ — LOADED-OK · https://peel-francais.cioc.ca/ — surfaced · https://peelchildcare.cioc.ca/record/CDR0001 — surfaced
- **contact**: 75 Watline Avenue Unit #103, Mississauga L4Z 3E5 · 905-890-9432 · contact@infopeel.ca · Caledon 1-888-836-5550 · Mon/Wed/Fri 08:30–17:00, Tue/Thu 08:30–19:30
- **currency_evidence**: 5-Year Strategic Plan 2024–2028; 2025 AGM report
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: The information-and-referral spine for Peel disability services, spanning children AND adults, and the operator of Peel Respite Services and the French-language directory.
- **provenance**: 04_provlocal.md §C

## P202 — MCCSS Central West Regional Office — SSAH, ACSD and Enhanced Respite intake for Peel
- **kind**: administrator
- **modality**: 04 provlocal
- **catchment**: "Dufferin County ; Halton Region ; Peel Region ; Waterloo Region ; Wellington County"
- **disability_hook**: SSAH — the child must be "under 18 years of age" with "a written diagnosis of a developmental and/or physical disability", be an Ontario resident, and "live at home and not receive support from other residential services." ACSD — "children and youth 17 years and under with severe disability resulting in extraordinary financial costs; benefits are based on family income and size, and severity of child's disability"
- **ages**: 17 and under (both programmes)
- **cost**: SSAH is a funding allocation; ACSD is a monthly benefit
- **route**: SSAH online at https://www.app.grants.gov.on.ca/indiv/#/ssah or a paper form from the regional office; ACSD online, or the Mississauga fillable form InfoPeel hosts at https://infopeel.ca/wp-content/uploads/2021/10/ACSD-Mississauga-Application-NOVEMBER2020-fillable-1.pdf
- **urls**: https://peel.cioc.ca/record/CDR1678 — LOADED-OK · https://211central.ca/record/71141118/ (Special Services, Enhanced Respite and ACSD, Mississauga) — surfaced · https://211central.ca/record/69806536/ — surfaced · https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services — surfaced
- **contact**: 6733 Mississauga Road, Suite 200, Mississauga, ON L5N 6J5 · 905-567-7177 · 1-877-832-2818 · fax 866-563-9708 · TTY 905-897-3162
- **currency_evidence**: cioc record last updated 27 Mar 2026
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: This is the answer to "SSAH/ACSD — administered centrally?" — administered by a ministry REGIONAL office that is physically in Mississauga. "Enhanced Respite" is a third programme name at the same office we carry nowhere. Naming wrinkle: cioc labels it "Central Region"; the address and ontario.ca correspond to CENTRAL WEST.
- **provenance**: 04_provlocal.md §D

## P217 — Caledon Community Services (CCS) — TransHelp delivery, eligibility screening and booking agent for the Town of Caledon
- **kind**: administrator
- **modality**: 05 news
- **catchment**: Town of Caledon. "Caledon Community Services operates accessible transportation on behalf of the Region of Peel in the Town of Caledon."
- **disability_hook**: "CCS has acted as a TransHelp presence in Caledon for almost 25 years, providing TransHelp eligibility screening, trip scheduling, and serving as the main point of contact for Caledon residents requiring specialized transit services." · "Failure to enter into a new agreement with CCS would leave residents of Caledon with mobility challenges at risk of an interruption of TransHelp services."
- **ages**: TransHelp stream — no age bar stated. A separate CCS stream serves "Caledon seniors who may not otherwise qualify for TransHelp" (65+, out of scope).
- **cost**: contract to Peel ~$500,000/yr; rider pays the TransHelp fare (not stated in this report)
- **route**: a Caledon resident is screened, booked and supported by CCS — NOT by Peel's central TransHelp office
- **urls**: https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=33423 — LOADED-OK (curl + browser UA; WebFetch 403)
- **contact**: not published in the staff report — CCS's own public contact still owed
- **currency_evidence**: Regional Council 2024-05-23 item 15.2 awarding a 12-month contract from 2024-06-01 with three optional 12-month extensions; CCS also named as a current stakeholder in the 2025-09-25 TransHelp Service Delivery Review
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Our TransHelp row presents one regional service with one front door. For a third of Peel's geography the front door is a different organisation. This is the single most operationally load-bearing thing this modality found.
- **provenance**: eScribe agenda enumeration → Regional Council 2024-05-23, "Continuation of TransHelp Trips in Caledon" ---

## P218 — Applewood Centre for Adult Learning — adult day program (Mississauga)
- **kind**: provider
- **modality**: 05 news | 06 snowball
- **catchment**: Peel Region; Peel's Community Investment Program roster marks it serving Mississauga (Ward 8)
- **disability_hook**: "to empower adults with diverse developmental abilities through a dynamic day program designed to foster independence, personal growth, and lifelong learning" (Peel Region's own 2025 grant roster). Its site adds an admissions filter: adults 21+ with a wide range of developmental disabilities who can participate safely in a group setting, and who cannot require continuous one-to-one supervision, elope, display aggression, or need mechanical lifts. **The verbatim wording of that exclusion list is still owed — see BROWSER-NEEDED.**
- **ages**: 21+, no maximum
- **cost**: fee not published; Peel 2025 Core Fund grant $71,492
- **route**: contact the office for a Student Application package; free half-day trial after review
- **urls**: https://www.applewoodcentre.com/ — LOADED-OK · https://www.applewoodcentre.com/admissions — 404 (path guess) · https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=46509 — LOADED-OK
- **contact**: 905-826-6260 · info@applewoodcentre.com · 3566 South Common Court, Mississauga, ON L5L 2B1 — from applewoodcentre.com
- **currency_evidence**: 2025 Peel Community Investment Program Core Fund recipient, per a staff report tabled at Regional Council 2026-06-25; charity registration #850242413RR0001
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: A real weekday day program for working-age adults with developmental disabilities. Peel's carried "Adult Day Services" is a SENIORS service at LTC centres (see correction C5), so our data currently has no answer for a 25-year-old — this is that answer.
- **provenance**: Community Investment Program 2025 allocations, "Disability to Accessibility" sector --- || 06_snowball.md — Applewood Centre for Adult Learning ---

## P219 — DEEN Support Services — culturally and religiously specific disability services (Mississauga)
- **kind**: provider
- **modality**: 05 news
- **catchment**: Peel's grant roster marks it serving Brampton and Mississauga. Its own description: programs in Mississauga, Ottawa and Scarborough, and it "serves all individuals with disabilities regardless of religion, language and culture."
- **disability_hook**: Day Program "for adults with intellectual and developmental disabilities" (its own site). DEEN Vision Network serves "blind and partially sighted community members". Peel's roster: "advancing community inclusion by offering culturally and spiritually relevant services for families and individuals living with disabilities."
- **ages**: adults for the Day Program; the Drop-In and the networks are not age-bounded on the page
- **cost**: not published; Peel 2025 Core Fund grant $110,000 (tied largest in the disability sector)
- **route**: via deensupportservices.ca — the specific intake route is not stated on the pages read
- **urls**: https://www.deensupportservices.ca/ — LOADED-OK · https://deensupport.com — DNS DOES NOT RESOLVE · https://deensupport.ca — DNS DOES NOT RESOLVE · https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=46509 — LOADED-OK
- **contact**: Mississauga +1 905-593-3461 · Muneeba Centre, 1486 Southdown Rd, Mississauga, ON L5J 2Z4 — from deensupportservices.ca
- **currency_evidence**: 2025 Peel Community Investment Program recipient per the 2026-06-25 staff report; site advertises a currently-running bi-weekly caregiver group (Tuesdays 8:00–9:00 PM EST) and Sunday drop-ins
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Five distinct services — Day Program, Drop-In (Sundays, Muneeba Centre Mississauga), DEEN Mobility Network, DEEN Vision Network (blind/partially sighted), DEEN Caregiver Network (bi-weekly virtual support group). The **caregiver** network and the **vision** network are both categories Peel's carried set does not cover at all, and the cultural/religious specificity is exactly the kind of match a Peel family will not find in a generic directory.
- **provenance**: Community Investment Program 2025 allocations, "Disability to Accessibility" sector ---

## P221 — Mary Centre — Peel Region: day programs, respite and supported independent living (Brampton)
- **kind**: provider
- **modality**: 05 news
- **catchment**: "residential and community connection support services in Toronto, Peel and York Region"; Peel Region Office in Brampton; apartments in Brampton and Bramalea; a group home in Brampton
- **disability_hook**: serves "adults with a developmental disability [who] want social contact, recreation and leisure activities, friendships and involvement with their community" (marycentre.com). Passport eligibility as stated on the same page: "Each person with a developmental disability who has been involved with the local DSO and has been accepted for services is eligible for Passport Program Funding."
- **ages**: "The people we currently support range in age from late teens onwards." (It also notes ~70% of those it supports are over 50 — but the stated range starts in the late teens, so it is in scope.)
- **cost**: "Some of our services, such as respite, do require an additional fee…will be discussed with you prior to beginning our services." Passport funding can be applied.
- **route**: support@marycentre.com. Residential placements are coordinated through **Developmental Services Ontario** (DSO Central West for Peel) — not directly.
- **urls**: https://www.marycentre.com/how-we-help/ — LOADED-OK · https://www.marycentre.com/ — LOADED-OK · https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=42211 — LOADED-OK (2024 Housing Services Annual Report, which names Mary Centre as a Peel CASP-funded agency)
- **contact**: Peel Region Office — 1 Bartley Bull Parkway, Suite 18, Brampton L6W 3T7 · 905-866-6300 · support@marycentre.com — from marycentre.com
- **currency_evidence**: marycentre.com page last modified **2025-10-16**; named in Peel's 2024 Housing Services Annual Report (tabled 2025-11-13) as a CASP-funded agency; listed as a member of the Peel Crisis Capacity Network, which we already carry
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Six programs — Community Connections Support, **Respite Care**, Faith Inclusion/Outreach, **Day Programs (Toronto & Peel)**, Supported Independent Living, Supported Community Group Living. It is a PCCN member, which cross-validates it against a body we already carry. Found through the council record (CASP funding), not through any directory.
- **provenance**: 2024 Housing Services Annual Report → CASP-funded agencies ---

## P227 — ErinoakKids Family Support Fund
- **kind**: program
- **modality**: 06 snowball
- **catchment**: ErinoakKids clients; sites Brampton, Mississauga, Oakville, Orangeville
- **disability_hook**: "The need for financial assistance must result from extraordinary costs directly related to child's illness/disability" · applicant must be "a current ErinoakKids client 0-18 years of age, or a client of the 18+ overnight respite program"
- **ages**: 0–18 as a client, plus 18+ via the overnight respite program
- **cost**: grants "up to $1,000" (prescribed medication, recreation, respite); "up to $2,000" (emergency needs); "up to $3,000" (equipment). Income test "Household annual income to be under $75,000"; "Families must have exhausted other available financial resources"; "Must not have received a grant from this fund in the preceding 12 months"
- **route**: staff-mediated — family prints/completes the form "before your next appointment"; an ErinoakKids therapist, social worker, service navigator or respite administrator co-completes and submits. Respite-related → respiteadmin@erinoakkids.ca
- **urls**: https://erinoakkids.ca/all-services/family-supports/family-support-fund — LOADED-OK · https://erinoakkids.ca/sitemap.xml — LOADED-OK
- **contact**: respiteadmin@erinoakkids.ca; ErinoakKids 905-855-2690 / 1-877-374-6625
- **currency_evidence**: current dollar bands + live staff-mediated route on the post-relaunch site tree, which also carries /programs/summer-programs-2026
- **confidence**: high
- **already_carried**: no (the org is carried; the fund is not)
- **proposed_disposition**: SHIP
- **rationale**: The direct Peel analogue of the Toronto hospital family-support fund that shipped. Quoted eligibility, quoted dollar bands, named route, named contact — all six tests met.
- **provenance**: 06_snowball.md — ErinoakKids Family Support Fund ---

## P228 — The Darling Home for Kids — Respite Care
- **kind**: program
- **modality**: 06 snowball
- **catchment**: must "live in the Peel/Halton/Waterloo/Wellington/Dufferin area"
- **disability_hook**: "qualify for enhanced respite funding (i.e. your child's needs have been designated as medically fragile and/or technology dependent)" and "require ongoing, frequent nursing interventions and monitoring on a daily basis for survival". Named examples: tracheostomy care, airway management, oxygen support, tube feeding, catheterization, complex seizure management. Exclusion: children who demonstrate dangerous behaviours.
- **ages**: "be between the ages of 0-18 years"
- **cost**: "Overnight Stay $25/calendar day"; "Day Program $15/calendar day"
- **route**: gated 5-step — eligibility screen (all YES required to unlock the form) → application + documentation → 45-day review → intake appointment + facility tour → confirmation
- **urls**: https://www.darlinghomeforkids.ca/respite-care/ — 403 direct, LOADED-OK via r.jina.ai · https://www.darlinghomeforkids.ca/ — 403 direct, LOADED-OK via r.jina.ai
- **contact**: 905.878.7673 · info@darlinghomeforkids.ca · 5657 15th Side Road, Milton ON L9E 0C8
- **currency_evidence**: current published fee schedule + live gated application flow with a stated 45-day review; independently corroborated as a current PCCN network partner
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Out-of-area body with Peel explicitly in its published catchment. Exactly matches the project's medically-fragile/technology-dependent ruling. Fills `respite_provider` with the medical-complexity option Peel lacks.
- **provenance**: 06_snowball.md — The Darling Home for Kids ---

## P229 — Caledon Community Services (the organisation)
- **kind**: provider
- **modality**: 06 snowball
- **catchment**: Caledon
- **disability_hook**: agency-level; per-program prose captured for transportation, respite companionship and assisted living (records 3, 5, 22)
- **ages**: all
- **cost**: varies
- **route**: (905) 584-2300
- **urls**: https://ccs4u.org/ — LOADED-OK via r.jina.ai · https://ccs4u.org/sitemap.xml — LOADED-OK via r.jina.ai (60 URLs, full tree)
- **contact**: (905) 584-2300 · Evolve Caledon, 4 Industrial Rd, Bolton ON
- **currency_evidence**: a live 60-URL sitemap with active booking and application portals
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: **The single biggest structural gap this modality found.** Caledon is one of Peel's three municipalities and its local service agency is entirely absent from our inventory. Independently pre-validated by the orchestrator (named by BOTH the Town of Caledon accessibility page and the Region of Peel accessible-transit page).
- **provenance**: 06_snowball.md — Caledon Community Services the wider program set ---

## P230 — respiteservices.com is dead as a front door — dated
- **kind**: correction
- **modality**: 06 snowball
- **catchment**: province-wide
- **disability_hook**: NO-ELIGIBILITY-PROSE
- **ages**: n/a
- **cost**: n/a
- **route**: n/a
- **urls**: https://respiteservices.com/about-us/ — LOADED-OK · https://www.dsocwr.ca/community-resources/ — LOADED-OK
- **contact**: n/a
- **currency_evidence**: verbatim "effective April 1, 2025, this site no longer operational"
- **confidence**: high
- **already_carried**: n/a
- **proposed_disposition**: SHIP
- **rationale**: (as a correction) || **DSO Central West's own /community-resources/ page still links respiteservices.com as a live resource.** If we mirror that we send Peel families to a dead site. Point at infopeel.ca/respite. Also: the notice names Halton's host as CWSDS and Peel's as CDRCP — so CWSDS is NOT the Peel respite registry host, which qualifies the standing "CWSDS serves both Peel and Halton" fact.
- **provenance**: 00_corrections_06_snowball.md §C4 ---

## P231 — Mary Centre — Peel Region office and day programs
- **kind**: provider
- **modality**: 06 snowball
- **catchment**: "Toronto, Peel and York Region"; day programs explicitly "Toronto & Peel"
- **disability_hook**: "People with developmental disabilities"; residential stream framed for adults whose families can no longer provide care due to "advancing age, illness or death"
- **ages**: adults
- **cost**: not published. Passport explicitly accepted — the site's access sequence is review services → DSO referral → "Explore Passport Funding options (available for Mary Centre services)" → contact Mary Centre
- **route**: DSO Central West referral, then direct
- **urls**: https://www.marycentre.com/ — LOADED-OK · /dd-day-programs/, /respite-care/, /community-connections/, /planning-with-a-dd-adult/, /faith-inclusion-outreach/ — enumerated, NOT individually loaded
- **contact**: Peel Region Office, 1 Bartley Bull Parkway Suite 18, Brampton ON L6W 3T7 · 905-866-6300 · fax 905-866-6304 · support@marycentre.com
- **currency_evidence**: a staffed Peel office with its own phone/fax; current PCCN network partner
- **confidence**: high on the Peel footprint and Passport route; medium on program detail
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: A staffed Brampton office, a stated Peel catchment, day programs and respite, and an explicit Passport route. Fills `developmental_services_agency` and `respite_provider` depth.
- **provenance**: 06_snowball.md — Mary Centre ---

## P232 — Peel Behavioural Services
- **kind**: program
- **modality**: 06 snowball
- **catchment**: "Region of Peel"
- **disability_hook**: "individuals with developmental disabilities, including individuals with Autism Spectrum Disorder, who are experiencing behavioural difficulties"
- **ages**: over age 2
- **cost**: no fee stated; language interpretation at no cost to patients
- **route**: referral — BUT "new referrals are currently paused due to capacity", with the site directing families elsewhere. French service line 905-712-4124 ext. 2201
- **urls**: https://www.peelbehaviouralservices.ca/ — LOADED-OK; /about-us, /services, /workshops, /links, /referrals, /contact-us enumerated
- **contact**: 905-712-4124 (ext. 2201 French)
- **currency_evidence**: a current in-effect operational notice (referral pause; in-person by appointment only) — live-status evidence, not merely a page existing
- **confidence**: high
- **already_carried**: no (Trillium Health Partners is carried only for Child & Adolescent Mental Health Services)
- **proposed_disposition**: SHIP
- **rationale**: Peel's specialised behavioural service, hospital-delivered. **The referral pause is operationally critical** — a family told to "get a behaviour assessment" cannot currently enter here. Also carries a French service line (francophone axis).
- **provenance**: 06_snowball.md — Peel Behavioural Services ---

## P233 — Community Living Mississauga — Child and Youth Programs (five programs)
- **kind**: program
- **modality**: 06 snowball
- **catchment**: ECE service requires the child attend "a licensed care facility in Brampton, Caledon, or Mississauga"; the other four require the participant "reside in Mississauga"
- **disability_hook**: ECE service — "support to facilitate the successful inclusion of children who have a developmental disability into licensed community child care programs". The other four state residency/school/transport criteria and do NOT restate a diagnosis requirement; intake is gated by a developmental-services agency.
- **ages**: ECE infants–preschool · Summer Teen Activity 13–21 · Children's Summer Support 4–12 · Weekend Respite 13–17 · Futures Summer 16–21
- **cost**: NOT PUBLISHED for any of the five; no Passport/SSAH mention
- **route**: CLM intake; four of five name Manager of Respite and Leisure Services, 905-542-2694 ext. 2246. ECE service → 905-791-7800 / PIRS@peelregion.ca
- **urls**: https://www.clmiss.ca/child-and-youth-programs/ — LOADED-OK · https://www.clmiss.ca/wp-sitemap-posts-page-1.xml — LOADED-OK · /weekend-respite-programs/ and /community-base-sites/ — LOADED but CONTENT-EMPTY (accordion anchors)
- **contact**: 905-542-2694 ext. 2246 · 905-542-0987 · info@clmiss.ca · 6695 Millcreek Drive Unit #1, Mississauga ON L5N 5R8
- **currency_evidence**: published session structures, hours and a named staff extension; the site carries /2026_agm_attendees_information/
- **confidence**: high on specs; medium on the hook for programs 2–5
- **already_carried**: no (the org is carried; none of the five programs is)
- **proposed_disposition**: SHIP
- **rationale**: Five new program rows under a carried org, with real ages and session detail — including 1:1 camp support (4–12) and weekend teen respite (13–17). Fills `camp_subsidy`/inclusion, `respite_provider` and `adapted_inclusive_recreation`. Two verbatim exclusions to carry: Futures — "Support is offered in a small group setting, individualized support is not provided". Also establishes that **CLM is a delivery arm of Peel Inclusion Resource Services**, a linkage absent from our data.
- **provenance**: 06_snowball.md — Community Living Mississauga Child and Youth Programs ---

## P237 — ErinoakKids — SSAH fund management agency
- **kind**: administrator
- **modality**: 06 snowball
- **catchment**: ErinoakKids sites Brampton, Mississauga, Oakville, Orangeville; "The webpage doesn't specify a restricted catchment area"
- **disability_hook**: children "under 18 years old" with a physical/developmental disability requiring support beyond typical age expectations; Ontario residents legally entitled to live in Canada, living at home with primary caregivers
- **ages**: under 18
- **cost**: "No direct charge for families using ErinoakKids as their managing agency"
- **route**: family applies for SSAH through the Ministry at tpon.gov.on.ca, THEN selects ErinoakKids as managing agency. ErinoakKids processes invoices and provides support services at no charge
- **urls**: https://erinoakkids.ca/all-services/family-supports/special-services-at-home — LOADED-OK
- **contact**: SSAH Client Financial Service Clerk 905-855-2690 ext. 2467
- **currency_evidence**: live page with a named staff role and extension; current TPON application route
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Verbatim — families "will have a choice of having an agency (like ErinoakKids) to manage funds associated with SSAH or to use the Ministry." This is a **payee/fund-administration fact**, precisely the operational layer the project has repeatedly failed to capture from landing pages. A named local SSAH fund manager with a direct extension.
- **provenance**: 06_snowball.md (ErinoakKids branch) ---

## P238 — ErinoakKids — Independent Living Program
- **kind**: program
- **modality**: 06 snowball
- **catchment**: ErinoakKids clients; program held at the University of Toronto Mississauga campus
- **disability_hook**: "Applicants must be receiving centre-based physiotherapy and/or occupational therapy services at ErinoakKids" (plus must still be attending high school)
- **ages**: "clients ages 16 - 19"
- **cost**: "$800 program fee"; the ErinoakKids Family Support Fund is explicitly offered as the bridge
- **route**: online application → independent interview March 21, 2026 → twelve participants selected; "we are still currently accepting applications until spaces fill up!"
- **urls**: https://erinoakkids.ca/all-services/programs/independent-living-program — LOADED-OK
- **contact**: Andrea Cachia, Life Skills Coordinator, 905-855-2690 ext. 2684
- **currency_evidence**: "2026 Program Dates: July 5-15"; interview date March 21 2026; live rolling intake
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: ⚠ Trap-aware: the title says "Independent Living" but the real filter is an active centre-based PT/OT caseload. Strongest currency evidence of any find. Note the fee + fund pairing is a two-row interaction.
- **provenance**: 06_snowball.md — ErinoakKids Independent Living Program ---

## P239 — ErinoakKids — Respite (day + overnight, incl. the 18+ stream)
- **kind**: program
- **modality**: 06 snowball
- **catchment**: ErinoakKids' four sites — Brampton, Mississauga, Oakville, Orangeville
- **disability_hook**: "respite offers a short-term break for caregivers of children, youth or young adults with complex medical or complex behavioural needs"; the Family Support Fund page independently confirms an "18+ overnight respite program"
- **ages**: children, youth AND young adults; explicit 18+ overnight stream
- **cost**: not published
- **route**: registration opens four times a year, "12-14 weeks before the start of the season" (Winter Jan–Mar / Spring Apr–Jun / Summer Jul–Aug / Fall Sep–Dec). Reschedule/cancel 905-855-2690 or 1-877-374-6625 press 3
- **urls**: https://erinoakkids.ca/all-services/family-supports/respite — LOADED-OK
- **contact**: 905-855-2690 / 1-877-374-6625 press 3 · respiteadmin@erinoakkids.ca
- **currency_evidence**: live seasonal registration calendar with a stated 12–14-week lead; the 18+ stream corroborated on a second page
- **confidence**: high on existence and route; medium on cost
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: The 18+ overnight stream inside a CHILDREN's treatment centre is a genuinely surprising fact that crosses the 18 transition. The seasonal 12–14-week registration lead is actionable timing information. The page also names a "Regional Respite Centre" — unresolved.
- **provenance**: 06_snowball.md — ErinoakKids Respite ---

## P240 — ErinoakKids — Assistive Devices Resource Service (ADRS)
- **kind**: program
- **modality**: 06 snowball
- **catchment**: "Brampton, Mississauga, Oakville, and Orangeville"
- **disability_hook**: stream-specific — writing aids require a "documented physical disability preventing pen/pencil use"; adapted access requires a "physical disability preventing keyboard/mouse use"; face-to-face communication requires "minimum 20 symbols used intentionally across environments"
- **ages**: writing aids 7–18, "or under 6 with specific criteria"
- **cost**: "Assistive Devices Program (ADP) provides funding for eligible clients"
- **route**: Online Referral Form, three referral types — Face-to-Face Communication, Writing Aids, Adapted Access. Scope: HOME-based needs, not school-only
- **urls**: https://erinoakkids.ca/all-services/services/assistive-device-resource-services — LOADED-OK
- **contact**: 905-855-2690 / 1-877-374-6625
- **currency_evidence**: live page with a current online referral form and current ADP linkage
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: The project holds a recorded absence — "NO published ADP authorizer registry". This is a concrete named local ADP assessment/authorization route for Peel children, which partially answers that absence.
- **provenance**: 06_snowball.md — ErinoakKids ADRS ---

## P241 — ErinoakKids — Transitions Services
- **kind**: program
- **modality**: 06 snowball
- **catchment**: Brampton, Mississauga, Oakville, Orangeville
- **disability_hook**: "Specialized supports to children/youth who are preparing for a major transition in their life (e.g., transition to school, transition into the adult service system)"; eligibility covers clients approaching age 19 entering adult services or post-secondary, clients transitioning to high school with placement concerns, and "Clients with complex medical needs"
- **ages**: children/youth; the adult-service transition band is "approaching age 19"
- **cost**: not published
- **route**: clinician-referred only — "Referrals are made by clinicians already working with the child/youth"; no self-referral. Must already be receiving at least one ErinoakKids service
- **urls**: https://erinoakkids.ca/all-services/family-supports/transitions-services — LOADED-OK
- **contact**: Jon Greenaway, Transitions Consultant, 905-855-2690, ext. 2420
- **currency_evidence**: named current staff role and extension
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: The 18-transition is a core project concern and this is Peel's named local transition consultant. The clinician-only gate is important — a family cannot self-refer.
- **provenance**: 06_snowball.md (ErinoakKids branch) ---

## P243 — Longo Family Resource Centres (ErinoakKids)
- **kind**: program
- **modality**: 06 snowball
- **catchment**: "Located at each of our three sites" — Brampton, Mississauga, Oakville (Orangeville peripheral). NOTE the site elsewhere lists FOUR locations; the LFRC is at three
- **disability_hook**: client-gated — serves families receiving ErinoakKids services; the toy lending library is restricted to clients "currently receiving therapy"
- **ages**: children and their families
- **cost**: facilities free to clients (family lounge, resource library, kitchenette with complimentary beverages, free Wi-Fi, work stations); "Therapeutic items available for purchase"
- **route**: no application — walk in as a client
- **urls**: https://erinoakkids.ca/about-us/visiting-our-sites/lfrc — LOADED-OK
- **contact**: Brampton 905-855-2690 ext. 2205 · Mississauga ext. 2401 · Oakville ext. 2480
- **currency_evidence**: published current hours "Monday to Friday, 8:30 a.m. to 4:30 p.m.", cashiering 9:00–12:00 and 1:00–4:00
- **confidence**: high
- **already_carried**: no
- **proposed_disposition**: SHIP
- **rationale**: Modest but concrete — a toy lending library and a therapeutic-equipment retail point with three site-specific extensions. Exactly the practical thing caregivers ask about.
- **provenance**: 06_snowball.md — Longo Family Resource Centres ---

