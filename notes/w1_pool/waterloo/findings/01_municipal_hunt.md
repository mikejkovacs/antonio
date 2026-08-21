# Waterloo — modality 01_municipal — HUNT RECORD

Model: **Opus (claude-opus-5)**, named explicitly. Ran 2026-08-21.
Modality: `01_municipal` — every lower-tier municipality's own site, swept SEPARATELY. Seven municipalities.
Blind to the other modalities by design.

## Division of labour (see "Sub-agents" below)
- **Me (Opus):** the four townships — **North Dumfries, Wellesley, Wilmot, Woolwich** — plus the cross-township layer, the region-wide property-tax instrument, and the repo `grep`s.
- **Sub-agent 1 (Opus):** City of Cambridge.
- **Sub-agent 2 (Opus):** City of Kitchener + City of Waterloo, kept separate.
Both sub-agents wrote their own files (paths below). Their output is NOT merged into `01_municipal.md`; read all files.

## Method, in order
1. **Sitemap first, search never.** Pulled `sitemap.xml` for all seven municipalities in one batch with `curl --compressed` and a browser UA. All seven returned 200 with a plain `<urlset>` (no sitemap index):
   | site | URLs | bytes |
   |---|---|---|
   | cambridge.ca | 651 | 152,600 |
   | kitchener.ca | 2,019 | 64,886 |
   | waterloo.ca | 1,538 | 365,424 |
   | northdumfries.ca | 224 | 51,059 |
   | wellesley.ca | 155 | 36,628 |
   | wilmot.ca | 252 | 57,632 |
   | woolwich.ca | 337 | 76,520 |
   Total **5,176 URLs enumerated**. All four township sitemaps were read IN FULL (968 URLs), not sampled.
   ⚠ **Composition warning for anyone reusing these:** the sitemaps are dominated by news posts — kitchener 1,454/2,019 are `/news/`, waterloo 904/1,538, cambridge 338/651. The real content is a few dozen paths per section. A keyword grep across the raw sitemap will drown in news headlines; filter `/news/` out first.
2. **Raw-HTML grep, not rendered text.** Every page was saved and searched in its RAW HTML for the target terms. This was decisive — see "The accordion trap, reproduced" below.
3. **Follow the municipality's own hrefs** to reach third-party org domains, never a guessed domain (the parked-domain trap).
4. **Separate form hosts** (`forms.<town>.ca`, GovStack CMS origins, ActiveNet) enumerated by extracting every non-www host referenced across the fetched pages.

## Every URL I loaded, with what it returned
All 200s below were verified BY THEIR BODY — quoted content appears in `01_municipal.md`.

**Sitemaps (7):** cambridge, kitchener, waterloo, northdumfries, wellesley, wilmot, woolwich — all 200, sizes above.

**WILMOT (13 pages + 2 forms + 1 PDF probe)**
- `/township-office/budget-and-finance/financial-assistance-program/` — 200, 74,873 ★ THE FIND
- `/recreation-and-culture/recreation-programs-and-facilities/day-camps/` — 200, 103,872 (Kids to Camp grant + "camp ready" gate)
- `/living-here/roads-and-sidewalks/snow-removal/` — 200, 81,137 (routes to Community Care Concepts)
- `/living-here/fire-department/fire-prevention/fire-safety-for-seniors/` — 200, 76,267
- `/township-office/accessibility/` — 200, 85,475 ★ (PAL + the Inclusive and Support Services list)
- `/recreation-and-culture/swimming/public-swimming/` — 200, 114,874 ★ (PAL rules, in a collapsed accordion)
- `/recreation-and-culture/recreation-programs-and-facilities/recreation-programs/` — 200, 117,881
- `/township-office/government-services/` — 200, 71,568
- `/recreation-and-culture/community-organizations/` — 200, 80,307
- `/living-here/emergency-services/ambulance-hospitals-and-health-centres/` — 200, 77,637
- `/living-here/fire-department/fire-prevention/smoke-alarm-program/` — 200, 73,177
- `/living-here/roads-and-sidewalks/parking/` — 200, 79,220
- `https://forms.wilmot.ca/Finance/Grant-Funding-Programs/Financial-Assistance-Application-2026` — 200, 20,651 ★ live 2026 form
- `https://media-003-ca.cdn.govstack.com/wilmot-018-ca/media/klsnalyp/pal-application-2022.pdf` — 200, 256,182, `application/pdf` (header probe only, not extracted)

**WOOLWICH (12 pages + 1 form)**
- `/learn-about/community-and-social-services/` — 200, 97,072 ★ THE FIND (Affordable Access to Recreation)
- `/explore-play/recreation-programs/assistance-programs/` — 200, 93,546 (same program under a second name + full PAL)
- `/explore-play/recreation-programs/get-involved/community-agencies/` — 200, 89,975
- `/explore-play/transportation-and-getting-here/` — 200, 102,185 (tourism page, no Kiwanis)
- `/learn-about/accessibility/` — 200, 102,134
- `/explore-play/recreation-programs/summer-camps/` — 200, 123,384
- `/pay-buy/taxes/` — 200, 129,688 (charity rebate only, no tax relief)
- `/learn-about/snow-and-significant-weather-events/` — 200, 108,542
- `/learn-about/roads-and-sidewalks/` — 200, 111,051 ★ (Elmira sidewalk program DISCONTINUED + horse-drawn maintenance)
- `/learn-about/schools-and-education/` — 200, 108,816
- `/apply-register/grants-and-special-assistance/` — 200, 81,328
- `/pay-buy/parking/` — 200, 106,061 ★ (designated horse-drawn spaces; accessible-parking rule)
- `/learn-about/fire-services-and-emergency-management/fire-services/carbon-monoxide-and-smoke-alarms/` — 200, 108,798
- `https://forms.woolwich.ca/PAL_Card_Application` → redirects → `https://form.woolwich.ca/PAL_Card_Application` — 200, 23,481 ★ (the two-references rule)

**WELLESLEY (11 pages + 1 PDF)**
- `/home-property-and-roads/community-services/` — 200, 74,780
- `/home-property-and-roads/regional-services/` — 200, 86,640 ★ (first-party GRT absence + Kiwanis eligibility + water/hydro)
- `/home-property-and-roads/taxes/` — 200, 123,533 ★ (the link to the Region by-law PDF, inside a collapsed accordion)
- `/recreation-parks-and-leisure/community-groups/` — 200, 60,502
- `/recreation-parks-and-leisure/help-corner/` — 200, 56,756 (contact-only, confirmed)
- `/recreation-parks-and-leisure/recreation-programs/` — 200, 136,862
- `/council-and-administration/accessibility/` — 200, 76,803 ★ (expired 2018-2022 plan)
- `/home-property-and-roads/roads-and-parking/` — 200, 97,926
- `/home-property-and-roads/emergency-services-and-preparedness/hospitals-and-health-care/` — 200, 70,245 ★ (Stratford General)
- `/home-property-and-roads/partnerships-and-initiatives/` — 200, 72,164
- `/home-property-and-roads/emergency-services-and-preparedness/fire/fire-safety-and-prevention/` — 200, 80,601
- `/home-property-and-roads/emergency-services-and-preparedness/fire/carbon-monoxide-and-smoke-alarms/` — 200, 77,268
- **`https://wellesley-017-ca.govstack.com/media/kqzhqide/regional-tax-relief.pdf` — 200, 312,452 bytes, `application/pdf`, 2 pages, extracted locally with `pypdf` ★★ THE BEST FIND**

**NORTH DUMFRIES (12 pages)**
- `/township-services/accessibility/` — 200, 79,679 ★ (9 status reports 2017–2025; live Nomination Day alert dated today)
- `/township-services/budget-and-finance/taxes/` — 200, 92,168 (no tax relief published)
- `/living-here/seniors-services/` — 200, 63,513
- `/play-and-explore/transportation-and-getting-here/` — 200, 69,544 ★ (MobilityPLUS only; no bus — Phase A absence re-confirmed today)
- `/play-and-explore/recreation-and-programs/programs/` — 200, 71,313 (Live Well North Dumfries)
- `/living-here/roads-and-parking/snow-removal/` — 200, 69,259 ★ (ENTIRE Ayr sidewalk network — universal service)
- `/township-services/budget-and-finance/community-grants-program/` — 200, 76,440 (2026 round; organizations only)
- `/play-and-explore/clubs-and-organizations/` — 200, 76,675 ★★ (Neighbours Helping Neighbours gas cards; NDCHC = Langs satellite; Porchlight)
- `/living-here/emergency-management/medical-health-services/` — 200, 65,001 (Brantford General)
- `/living-here/utilities/water-and-waste-water/` — 200, 67,909 (regional water, published rates)
- `/township-services/departments/leisure-and-community-services/` — 200, 71,953
- `/living-here/schools/` — 200, 66,925
- `/township-services/by-laws/parking-restrictions/` — 200, 84,778

**Cross-township / off-municipal (reached from a municipality's own href)**
- `http://www.communitycareconcepts.ca/` — 200, 6,302 ★ + `/services.htm` 200, 4,335 + `/contact.htm` 200, 4,643 + `/location.htm` 200, 5,131
- `https://www.kitchener.ca/en/recreation-and-sports/personal-assistance-for-leisure-activities.aspx` — **301**; un-followed body is Kitchener's 404 page. **Followed (`-L`) it resolves 200** to `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/personal-assistance-for-leisure-activities-pal/`. See the correction note in `01_municipal.md` — I nearly recorded a false "broken link" defect here and caught it by re-running with `-L`.

## The empty ones — things I looked for and did not find
- **`vulnerable person(s) registry` / `special needs registry` / `medical registry` / `registry of persons`** — grepped across ALL fetched township HTML (six fire/emergency pages plus every other page). **Zero matches in every file.** The only "registry" in 968 township sitemap URLs is North Dumfries' conflict-of-interest registry.
- **`accessible parking` / `disabled parking` / `accessible permit`** on the four townships' parking pages — the only hit is the **provincial** permit as an enforcement exemption (Woolwich). No municipal permit, fee waiver or disability ticket-appeal route in any township.
- **Tax relief on woolwich.ca/pay-buy/taxes/** — raw-HTML grep for relief/defer/rebate/disab/charity/low-income returned only a **charitable organization rebate** (registered charities, commercial/industrial property, deadline February 28). **No low-income senior/disabled relief published.**
- **Tax relief on northdumfries.ca taxes page** — raw-HTML grep for relief/defer/rebate/disab/low income/senior returned only an MPAC **assessment-appeal** block. **Not published.**
- **PAL / fee assistance / inclusion / adapted recreation on wellesley.ca** — full 155-URL sitemap + three fetched recreation pages + raw-HTML grep: nothing.
- **PAL / fee assistance / inclusion / adapted recreation on northdumfries.ca** — full 224-URL sitemap + three fetched recreation/leisure/clubs pages + raw-HTML grep for PAL/inclusi/adapt/disab/special need/subsid/financial assist/fee assist: **zero matches across all three files**.
- **Inclusion support / 1:1 camp support on wilmot.ca** — no page exists in the 252-URL sitemap. Wilmot publishes a "camp ready" independence gate instead. (Recorded as a finding, not just an absence.)
- **Free smoke/strobe alarm for deaf residents, any township** — none. Wilmot's Smoke Alarm Program is door-to-door education + enforcement.
- **A Wellesley tax-relief or rec-assistance form on `forms.wellesley.ca`** — that host carries only 3 forms (church listing, compliment/complaint, s.357 tax reduction).

## Verified absences — stated with GRAIN, METHOD and SOURCE
1. **No GRT bus route in the Township of Wellesley.** *Grain:* whole township. *Method:* first-party municipal statement, body read. *Source:* wellesley.ca `/home-property-and-roads/regional-services/` — "Grand River Transit does not currently have any bus routes in the Township of Wellesley." **This UPGRADES Phase A's derived absence to first-party.**
2. **No GRT bus route in North Dumfries.** *Grain:* whole township. *Method:* first-party page re-read today; it offers MobilityPLUS, bicycle and car and lists no bus. *Source:* northdumfries.ca `/play-and-explore/transportation-and-getting-here/`. Phase A's finding **re-confirmed**, not merely repeated.
3. **No municipal vulnerable-person/special-needs registry in any of the four townships.** *Grain:* the four township corporations + their fire services. *Method:* 968-URL sitemap enumeration + six fire/emergency pages fetched + raw-HTML term grep. *Source:* the six fire pages listed above. ⚠ *Scope caveat:* says nothing about the three cities, and nothing about **Waterloo Regional Police**, a regional body outside this modality.
4. **No municipal accessible-parking program beyond the provincial permit, in any of the four townships.** *Grain:* the four parking by-laws/pages. *Method:* four parking pages fetched + raw-HTML grep. *Source:* the four URLs above.
5. **No municipal recreation fee assistance, PAL card or inclusion support in Wellesley.** *Grain:* the Township of Wellesley's own recreation offer. *Method:* full 155-URL sitemap + 3 recreation pages + raw-HTML grep + the 3-form `forms.wellesley.ca` host. *Source:* as listed. ⚠ **NOT a first-party statement of absence** — no Wellesley page says "we do not offer this." Phone check still owed: recreation 519-656-2222.
6. **Same for North Dumfries.** *Method:* full 224-URL sitemap + 3 pages + raw-HTML grep. ⚠ Same caveat; phone 519-632-8800.
7. **No low-income senior/disabled property-tax relief published on woolwich.ca or northdumfries.ca tax pages.** *Grain:* those two specific tax pages. *Method:* raw-HTML grep including collapsed-accordion content. ⚠ **This is an absence of PUBLICATION, not of ENTITLEMENT** — the Region's By-law 98-048 makes it the Area Municipality Treasurer's job everywhere in the region, so a Woolwich or North Dumfries resident IS eligible; their municipality just doesn't tell them. That distinction is the whole point and must survive into the row.
8. **⚠ AN ABSENCE I EXPLICITLY DID NOT ASSERT:** "no snow-clearing help in North Dumfries." The Township clears **the entire sidewalk network in Ayr** — a universal service. Per the finder brief's measured trap, writing that as an absence would have been the exact error made twice before on this project.

## The accordion trap, reproduced — three times, in this area
The finder brief's measured defect ("an agent wrote that a town had no recreation fee-assistance program while the program sat in a collapsed JavaScript accordion") **occurred three times here, and rendered-text extraction missed all three.** Every one was recovered by grepping the RAW HTML.
1. **Wilmot's PAL card** — lives at `#PALCard` on the *public swimming* page, inside a div carrying `aria-expanded="false"`. Rendered-text extraction of that page returns the swim timetable and drops the eligibility rules entirely.
2. **Wellesley's link to the Region tax-relief by-law PDF** — inside a collapsed accordion on the taxes page (`aria-expanded="false"`). This is the link to the single most valuable document found in the sweep.
3. **Woolwich's charity tax rebate** — inside a collapsed accordion on the taxes page.
Independently, the sibling Cambridge agent reported **seven** collapsed accordions holding the entire snow-program mechanics, and the property-tax deferral sitting in **accordion 9 of 10**. This is not an occasional hazard on GovStack/eSolutions municipal sites; it is the norm. **Treat rendered-text extraction of a Waterloo-Region municipal page as unreliable by default.**

## Corrections to Phase A — both sides quoted, per the brief
| # | Phase A said | The source says | Verdict |
|---|---|---|---|
| 1 | Wilmot rec fee assistance: "**none found** on the township's recreation pages or in its sitemap... Probable absence." | wilmot.ca `/township-office/budget-and-finance/financial-assistance-program/`: "Eligible participants may receive program credits up to a maximum of $200.00 per participant per calendar year"; ODSP and OW statements named as accepted proof of income; live **2026** application form. | **REFUTED.** It exists; it is filed under budget-and-finance, not recreation. |
| 2 | Woolwich: "rec fee assistance: **no municipal income-based subsidy.** The township's own assistance page routes families to Canadian Tire Jumpstart." | woolwich.ca `/learn-about/community-and-social-services/`: "The Township of Woolwich and Woolwich Community Services (WCS) **work together to provide free access to Township-funded recreation programs**." | **REFUTED for adults 18+.** Correct for children — Jumpstart really is the only children's route. |
| 3 | "Wilmot is also absent from **Woolwich's** published PAL partner list" (used as a signal for absence). | The list is hosted on **kitchener.ca**, not woolwich.ca. Wilmot runs its own PAL card (`wilmot.ca/township-office/accessibility/`: "Offering the PAL Card program at the Wilmot Recreation Complex"). | **MECHANISM IDENTIFIED.** The list is evidence about reciprocity with Kitchener, not about whether a township has a program. This is what produced the false absence. |
| 4 | Woolwich grants page: "**Non-profit grants only; no individual fee subsidy.**" | Same page: EDIB Grant, Travel Assistance Grant, Arts & Culture Grant and Grants-in-Kind each say "eligible **individuals** and organizations" / "**individuals** or sports teams". Live individual-facing forms exist on `form.woolwich.ca`. | **PARTIALLY REFUTED.** None is disability-gated, so they are routing knowledge — but the door is open, not shut. |
| 5 | Open question 6: "The Region of Waterloo tax-relief policy document itself... **I did not open it.**" | Opened and extracted in full: By-law 98-048, Municipal Act s.373, **deferral only**, ODSP receipt is the test with **no age floor**, only reassessment increases above 3% and over $50, repayable on sale, **November 1 deadline**, annual reapplication. | **RESOLVED.** |
| 6 | Open question 4: Cambridge property-tax relief "not directly confirmed on a Cambridge page." | Sibling Cambridge agent found it on the parent `/taxes/` page, accordion 9 of 10: "disabled persons who receive Ontario disability support payments can also apply for a tax deferral." | **RESOLVED by sibling.** See `01_municipal_sub_cambridge.md`. |
| 7 | Open question 5: the Old Order Mennonite service-delivery implications are inference — "**I found no municipal or provincial page stating them as policy.**" | Two Woolwich instruments do: roads page — "clean and safe travel conditions for all modes of transportation, including... motorized and **horse drawn vehicles**"; parking by-law offence list — "Parking in a designated **horse-drawn space**." | **PARTIALLY RESOLVED.** Transport accommodation is now first-party and instrument-level. Telephone/paper/schooling implications remain inference. |

## Things I could NOT settle
1. **Whether the Wellesley / North Dumfries / Wilmot rec-assistance absences are real.** Wilmot's turned out to exist after Phase A called it probable-absent. That should lower confidence in the other two by association, even though I added independent legs to both. **Phone: Wellesley recreation 519-656-2222, North Dumfries 519-632-8800.**
2. **Community Care Concepts' service mechanics.** Its site has literally no per-service pages — the nav items carry no hrefs. No eligibility, no fee, no booking rule, no hours for Assisted Transportation. Phone 519-664-1900.
3. **Whether the Region's tax-relief by-law is still administered on the 1998/2001 terms.** The PDF has no revision date after 2001. Municipalities link it in 2026, which is suggestive, not conclusive.
4. **Whether the Affordable Transit Program discount applies to Kiwanis Transit fares** — Phase A's open question 3. **Not answerable from municipal sources**; neither Wellesley nor Wilmot mentions it. Regional modality.
5. **Whether Woolwich's "Affordable Access to Recreation" and "Adult Accessing Recreation" really are one program** — two Township pages, two names, overlapping but not identical descriptions. WCS (519-669-5139) holds the truth.
6. **Elmira District Community Living, Woolwich Community Services, Woolwich Counselling Centre, Aldaview/Tri-County Mennonite Homes, Interfaith Community Counselling, K-W Access-ability, Wilmot & Wellesley Resource Centre, Porchlight, Langs/NDCHC, Neighbours Helping Neighbours** — all named by a municipality, none verified on its own surface. Cross-modality hand-off.
7. **The `wilmotfamilyresourcecentre.ca` name/domain mismatch** — the Township calls it "Wilmot & Wellesley Resource Centre" and links a domain saying "family resource centre." Not resolved; do not assume either name.

## Repo `grep`s run before flagging anything as new
`grep -ic '<name>' data/programs.csv data/local_resources.csv`, plus a full CSV walk in Python for the seven municipality names (the shell regex hit ugrep complexity limits on the wide-context form — noted so the next agent doesn't lose time to it).
- **0 hits (NEW):** Community Care Concepts · Community Support Connections · Woolwich Community Services · Elmira District Community Living · Kiwanis Transit · Neighbours Helping Neighbours · Porchlight · **Langs** · Aldaview · Tri-County Mennonite · Interfaith Community Counselling · K-W Access-ability · Wilmot & Wellesley Resource Centre · Woolwich Counselling · "Personal Assistance for Leisure" · "PAL card" · "Leisure Access" · It Takes A Village.
- **Existing rows that mention a Waterloo municipality:** `loc_employnext`, `loc_dsocwr`, `loc_csviamonde_specialed`, `loc_epilepsy_sco`, `loc_adults_in_motion_hamilton`, `loc_united_for_literacy_toronto`, `prog_deaf_access_employment`. `loc_woodgreen` matched "Wellesley" — **false positive**, that is Wellesley *Street* in Toronto.
- **Two EDIT candidates raised** (`loc_dsocwr`, `loc_employnext`) — written up with both sides quoted in `01_municipal.md`. **Timestamp guard run:** `git log --oneline -3 -- data/local_resources.csv` → `268670f` / `8199bb6` / `5553ce9`, all current W1/R1 commits, so both rows are live.
- **Duplicate warning from the sibling Cambridge agent, endorsed:** `loc_employnext` already covers Cambridge — extend that row, do not author a second.
- **NDCHC duplicate risk:** the Township's own page says NDCHC is "a **satellite centre of Langs**." Model it as a Langs site, not a standalone org, or it becomes the ~18% provider duplicate the finder brief warns about.

## Blocks and how I got round them
- **`ugrep` "exceeds complexity limits"** on wide-context alternation greps over the CSVs. Worked round with a Python `csv.DictReader` walk. Cheap, and it also gave clean per-row output.
- **A `curl` without `-L` on Kitchener's old `/en/*.aspx` PAL URL** returned a 301 whose saved body was Kitchener's 404 page — which reads exactly like a dead link. **Re-ran with `-L`: 200 at the new path.** A fifth variant of the body-not-status trap, and the one that nearly cost me a false defect claim. Recording it: *a 301's body is the redirect page, not the destination; always follow before judging.*
- **BSD `sed` does not support `\?`** — my first sitemap-to-URL extraction silently left `<loc>` tags in place. Caught on inspection. Use two `-e` substitutions.
- **No 403s, no bot-walls, no TLS failures, no zero-byte bodies** on any of the seven municipal hosts, the two form hosts, the GovStack CMS origins or communitycareconcepts.ca. All fetched with `curl --compressed` + a browser UA. The sibling Cambridge agent also reported zero blocks.

## Sub-agents — 2, one level deep, both DECLARED
1. **Cambridge municipal sweep — model named explicitly on the spawn: Opus (claude-opus-5).**
   - *What I asked:* the City of Cambridge only; deepen Phase A rather than re-derive it — Activities for Less mechanics, PAL, Leisure Buddy, Sunblast/Imagination Station adapted camps, inclusion facilitators, the 50-resident snow cap + CSC outsourcing, and **resolve Phase A's open question 4** (Cambridge property-tax relief). Plus accessible parking, water/utility relief, home-accessibility grants, fire/police registries, the non-GRAAC accessibility route. Explicit hard rules: append "Ontario" to every search; body-not-status; sitemap-first (search budget is shared across the tree); grep RAW HTML because content hides in collapsed accordions; check the GovStack CMS origin; `grep` data/ before flagging anything new; corrections must quote both sides; absences need grain+method+source. **Write files early and re-save — do not return findings only in the final message.**
   - *What came back:* ~19 high / ~4 medium / 0 low, **7 verified absences**, 9 site defects, 6 cross-modality hand-offs. **~22 tool calls reported in its summary; the harness recorded 40 tool uses / 164,194 tokens / ~875 s.** **It did NOT run out of search — it used ZERO WebSearch calls**, leaving the shared tree budget intact.
   - *Its three headline results:* (a) full Activities for Less income table, **$300/member/year flat**, and a **verified NO on ODSP as proof** — "If income is $0 you must still provide a copy of Revenue Canada, Notice of Assessment" — so an ODSP recipient who has not filed cannot apply; (b) ★ **Phase A open question 4 RESOLVED** — Cambridge does offer the deferral, "disabled persons who receive Ontario disability support payments can also apply for a tax deferral," on the parent `/taxes/` page in accordion 9 of 10, form obtainable only by physical pickup at 50 Dickson Street; (c) full PAL eligibility (age floor 4, permanence NOT required) and a published reciprocity table.
   - *Its method finding, which I then applied to the townships and which paid off:* `online2/online3/form.<city>.ca` are **separate hosts not in the sitemap** — "sitemap-only sweeps find program names and miss every number." Applying it to the townships surfaced the live **`Financial-Assistance-Application-2026`** form.
   - *Its files:* `findings/01_municipal_sub_cambridge.md` (~87 KB, 34 blocks) and `findings/01_municipal_sub_cambridge_hunt.md` (~22 KB). **Both confirmed on disk.**
2. **Kitchener + Waterloo municipal sweep — model named explicitly on the spawn: Opus (claude-opus-5).**
   - *What I asked:* the two cities swept SEPARATELY and kept separate in the output. Kitchener: Leisure Access full table + renewal + what the $400 covers + ODSP-as-proof; PAL; Every Kid Counts; inclusion support and adapted camps; **assistive devices and TextNet**; the fall-2025 handover of snow-clearing intake to CSC; the local route into the Region's tax relief. Waterloo: fee assistance ($400, 1 Dec – 30 Nov, the 6+ income figure); PAL and reciprocity; the Assisted Snow Clearing Program including a **re-check of whether the page still says "Applications for the 2025–2026 program are now closed"**; and ★ **open the Region of Waterloo tax-relief PDF** that Phase A never opened. Plus both cities' accessible parking, utility relief, home-accessibility grants, fire-service registries, community grants, AODA routes. Same hard rules as above, including write-files-early.
   - *Status at the time of writing:* **still running.** It had already written all four of its files to disk before I committed — `findings/01_municipal_sub_kw.md` and `findings/01_municipal_sub_kw_hunt.md` were present and were included in commit `1e420a0`. Per the brief's rule that delegated work outlives the waiting agent, **check those files on disk rather than assuming nothing came back.**
   - ⚠ **Note for the orchestrator:** I independently opened the Region tax-relief PDF from the **Wellesley** GovStack origin and extracted it in full (above), so that item is already settled regardless of what the KW agent returns. If its version differs from mine, mine came from `wellesley-017-ca.govstack.com/media/kqzhqide/regional-tax-relief.pdf`, 2 pages, `pypdf`.
Neither sub-agent was permitted to spawn agents of its own, and neither reported doing so.

## Did I run out of search?
**NO. I used ZERO WebSearch calls.** Everything in this modality came from sitemap enumeration, direct URL probing, raw-HTML grep, form-host enumeration and one local PDF extraction. The sibling Cambridge agent also used zero. **The ~200-call shared agent-tree WebSearch budget is essentially untouched by this modality** — which is worth recording, because it means the budget the brief warns about was never the binding constraint here. The binding constraint was knowing to grep raw HTML instead of rendered text.

## Tool-call count and runtime (mine only)
Approximately **45 tool calls** by me: ~20 curl fetch batches covering ~55 distinct URL loads, ~14 extraction/grep passes over saved HTML, 1 `pypdf` extraction, 3 repo `grep`/Python-CSV passes, 2 `git log` guards, 2 sub-agent spawns, and the file writes/commits. Ran roughly 45 minutes wall-clock alongside the two sub-agents.

## Files written by this modality
- `notes/w1_pool/waterloo/findings/01_municipal.md` — mine (four townships + region-wide tax instrument + cross-township + repo edits)
- `notes/w1_pool/waterloo/findings/01_municipal_hunt.md` — this file
- `notes/w1_pool/waterloo/findings/01_municipal_sub_cambridge.md` / `_hunt.md` — sub-agent 1
- `notes/w1_pool/waterloo/findings/01_municipal_sub_kw.md` / `_hunt.md` — sub-agent 2
Committed by named path only; never `git add -A`.

---

## POST-SUBAGENT ADDENDUM — one open question closed after both sub-agents returned

The Kitchener/Waterloo sub-agent returned with this unsettled: "the Woolwich/Thunder Bay PAL reciprocity claim — **neither city's own accordion lists Thunder Bay**, so it needs woolwich.ca." I held woolwich.ca, so I closed it.

- **Loaded:** `https://www.kitchener.ca/recreation-and-sports/accessibility-and-inclusion/personal-assistance-for-leisure-activities-pal/` — **200, 91,557 bytes**, body read, all six partner accordions extracted from raw HTML.
- **`grep -oic 'thunder'` over the whole page → 0.** The page's scope line is "across Waterloo and Wellington Region."
- **Result — three findings, written up in `01_municipal.md`:**
  1. **Woolwich's Thunder Bay claim is unsupported by the very list it cites.** Do not ship it.
  2. **Phase A's Wilmot absence is refuted on BOTH its legs** — the list has a dedicated Township of Wilmot accordion. Two independent signals agreed and both were wrong, because both were looking in the wrong place.
  3. **The Wellesley and North Dumfries absences get stronger**, because the list demonstrably does carry townships that have programs (Wilmot, Woolwich) and carries no entry for either of those two.
- **Method note for the runbook:** the partner list is **crowd-maintained** — "If you are aware of a program that accepts the PAL card and it is not listed, please let us know and we'll add it to our list." A crowd-maintained index is **weak evidence of absence by construction**. Phase A's inference failed on exactly that property. Worth generalising: *a list that invites additions is not an enumeration.*

## Corroboration between the three agents on the single most important document
The Region of Waterloo tax-relief instrument (**By-law 98-048**) was extracted **independently and from different hosts** by two agents:
- **Me:** `https://wellesley-017-ca.govstack.com/media/kqzhqide/regional-tax-relief.pdf` (Wellesley's GovStack CMS origin), 2 pages, `pypdf`.
- **The Kitchener/Waterloo sub-agent:** from both cities' own copies, and it reports the same conclusion — deferral only, interest-free, **ODSP recipients under 65 DO qualify** (the disabled-person limb carries no age clause), first 3.0% at the owner's cost, $50 floor, repayable on sale, **November 1 annual deadline**. It adds one term I did not record: **renters excluded** (consistent with the policy's own owner-and-occupier requirement).
- **Two agents, two hosts, same reading.** This is the strongest-evidenced item in the modality. It also confirms the sub-agent's framing: **one Regional program with seven lower-tier front doors — model it ONCE, with per-municipality application contacts**, not as seven rows.

## Sub-agent 2 final status (was "still running" above)
**Completed.** 14 high / 5 medium confidence, **7 verified absences**, 8 live-page defects. **~34 tool calls by its own count; the harness recorded 49 tool uses / 261,927 tokens / ~1,091 s. ZERO WebSearch calls — it did not run out of search.** No sub-agents of its own. Files `01_municipal_sub_kw.md` (547 lines) and `01_municipal_sub_kw_hunt.md` (131 lines), both on disk and committed.
Its headline items: the By-law 98-048 extraction above; **Waterloo's Hidden Disability Sunflower program** (free lanyard, honour system, launch release dated 25 May 2026, "the first municipality in Waterloo Region", no Kitchener equivalent — verified); and the seasonal gating of both snow programs — Waterloo *"Applications for the 2025–2026 program are now closed. Applications will reopen for next winter on **September 1**"* (the reopen date Phase A missed), against Kitchener's page still showing a **September 8, 2025** deadline, eleven months stale. It also caught a blocked-200: **Kitchener's site search returns 200 with an identical 10,787-byte body for four unrelated queries** — a JS-only shell. And it surfaced a 12-member roster of Waterloo Region disability agencies off Kitchener's "Life Made Accessible" page, **none of which is in `data/local_resources.csv`** — a ready-made provider set for the charity finder.

## Final tool-call count (mine only)
Approximately **52 tool calls**, roughly 55 minutes wall-clock. **ZERO WebSearch calls.** Across all three agents in this modality tree: **~123 tool uses, and ZERO WebSearch calls in total.** The shared ~200-call agent-tree WebSearch budget is **completely untouched by modality 01_municipal**.
