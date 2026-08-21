# Hunt record — 01_municipal_sub_kw (City of Kitchener + City of Waterloo)
Finder model: **claude-opus-5 (Opus)**, declared by the parent. **Sub-agents spawned: NONE** (I was forbidden to spawn any, and did not).
Run date: 2026-08-21. Approximate wall time: ~35 minutes. **Approximate tool-call count: ~34.**
Output files (both written): `notes/w1_pool/waterloo/findings/01_municipal_sub_kw.md` and this file. Stubs were written in my first tool call and the findings file was appended in **five** separate saves as verification progressed.

## ⚠ WEB SEARCH: I RAN OUT OF SEARCH — **NO.**
**I used ZERO WebSearch calls.** The entire sweep was done by sitemap enumeration + direct `curl --compressed` + PDF extraction. The shared agent-tree WebSearch budget is untouched by me. (This was possible because both cities publish complete, uncompressed sitemaps and neither host bot-blocks a normal browser User-Agent.) Consequently the "Ontario suffix" rule never bit — but note that had I needed search, Kitchener/Waterloo/Cambridge all have UK namesakes.

## Primary enumeration (the backbone of this sweep)
| Source | Result |
|---|---|
| `https://www.kitchener.ca/sitemap.xml` | **200, 490,407 bytes, 2,020 `<loc>` entries** — LOADED-OK, real XML read |
| `https://www.waterloo.ca/sitemap.xml` | **200, 365,424 bytes, 1,538 `<loc>` entries** — LOADED-OK |
| `https://www.kitchenerutilities.ca/sitemap.xml` | **200, 1,515 bytes, 56 entries, `lastmod` 2026-07-20** — LOADED-OK. Found by following the City's utilities page off-domain. |

Method: extracted `<loc>` values to flat lists, filtered `/news/` and `/events/` noise, then grepped the URL sets for `accessib|disab|inclus|adapt|leisure|pal|fee|snow|windrow|tax|rebate|defer|registry|vulnerab|special-need|aoda|barrier|arrears|textnet|assistive|respite|therapeut|equity|subsid|grant|water-bill|utilit|financial|support|afford|housing|fire`, then targeted grep passes for `registr`, `sunflower`, `senior`, `parking|permit`.

## Every URL fetched, with what it returned
All fetched with `curl -s --compressed` + a Chrome desktop User-Agent, 45–60s timeout. **Every one returned 200 with a substantial real body, and every one below was READ (rendered to text with a local extractor that preserves `<a href>` targets and, critically, does NOT drop `<details>`/accordion bodies).** No 403, no 404, no zero-byte body, no Cloudflare interstitial, no parked domain anywhere in this sweep.

### kitchener.ca — 25 pages
1. `/recreation-and-sports/program-registration/leisure-access-fee-assistance/` — 98,648 B ✅ full income table, FAQ accordions, refugee clause
2. `/recreation-and-sports/program-registration/using-your-leisure-access-funds/` — 81,434 B ✅ funding year, spend list, exclusions
3. `/recreation-and-sports/accessibility-and-inclusion/` — 79,159 B ✅ section index, 8 children
4. `/recreation-and-sports/accessibility-and-inclusion/personal-assistance-for-leisure-activities-pal/` — 91,557 B ✅ **6 partner accordions recovered**
5. `/recreation-and-sports/accessibility-and-inclusion/every-kid-counts/` — 84,008 B ✅ $700/wk value, 2025 outcomes
6. `/recreation-and-sports/accessibility-and-inclusion/inclusion-support/` — 94,289 B ✅ membership mechanics, 2-week camp cap
7. `/recreation-and-sports/accessibility-and-inclusion/assistive-devices/` — 78,341 B ✅ per-facility inventory
8. `/recreation-and-sports/accessibility-and-inclusion/textnet/` — 72,524 B ✅ 1-866-969-9994
9. `/recreation-and-sports/accessibility-and-inclusion/programs-for-those-with-disabilities/` — 80,881 B ✅ YOUth Sense, It's All About YOUth, Golf Fore Life
10. `/recreation-and-sports/accessibility-and-inclusion/life-made-accessible/` — 91,557 B ✅ **12-agency committee roster + 2026 NAAW schedule accordions**
11. `/recreation-and-sports/accessibility-and-inclusion/accessible-golf-carts/` — 73,325 B ✅
12. `/recreation-and-sports/guides/how-to-request-inclusion-support/` — 73,556 B ✅ ActiveNet double-registration mechanic
13. `/living-in-kitchener/leaves-snow-and-garbage/snow-removal/` — 81,307 B ✅ **CSC transition + full criteria + stale deadline**
14. `/living-in-kitchener/leaves-snow-and-garbage/snow-removal-questions/` — 70,887 B ✅ "why we don't plow sidewalks", driveway answer
15. `/taxes-utilities-and-finance/property-taxes/tax-adjustments-rebates-and-deferrals/` — 66,953 B ✅ **the ODSP deferral + both PDF links**
16. `/taxes-utilities-and-finance/grants-and-incentives/travel-assistance-grant/` — 65,609 B ✅ read in full, **no disability hook → rejected**
17. `/taxes-utilities-and-finance/grants-and-incentives/community-grants/` — 76,547 B ✅ organizations only, 2026 round closed
18. `/taxes-utilities-and-finance/donations-for-every-kid-counts/` — 41,983 B ✅
19. `/accessibility/` — 43,089 B ✅ Lolita Paroski, TTY, service dogs
20. `/council-and-city-administration/feedback-about-city-services/` — 79,760 B ✅ complaint SLAs + Ombudsman
21. `/living-in-kitchener/kitchener-fire-department/keep-your-home-safe/direct-detect/` — 66,310 B ✅ **paid service, no disability gate**
22. `/living-in-kitchener/kitchener-fire-department/public-education/` — 71,597 B ✅ nothing disability-specific
23. `/parking/parking-in-kitchener/` — 52,715 B ✅ accessible parking is **paid**
24. `/parking/guides/how-to-dispute-a-parking-or-non-parking-ticket/` — 50,879 B ✅ no disability-grounds appeal
25. `/taxes-utilities-and-finance/utilities/` — 62,816 B ✅ led me off-domain to kitchenerutilities.ca
Plus: `/recreation-and-sports/seniors/senior-day-program/` — 74,683 B ✅ · `/recreation-and-sports/free-or-nearly-free/` — 80,104 B ✅ · `/development-and-construction/building-permits/building-permit-fees/` — 80,345 B ✅

### waterloo.ca — 24 pages
1. `/recreation-and-sports/apply-for-financial-and-inclusion-support/` — 53,361 B ✅
2. `…/apply-for-fee-assistance/` — 72,705 B ✅ **6+ income figures; broken policy-PDF link**
3. `…/apply-for-a-personal-assistant-for-leisure-pal-card/` — 78,743 B ✅ **6 partner accordions**
4. `…/get-inclusion-support/` — 73,994 B ✅ Adapted Discovery Camp, private support worker
5. `…/borrow-a-sensory-backpack/` — 71,055 B ✅
6. `/recreation-and-sports/camps-and-youth-leadership-programs/camp-information-and-support/` — 72,511 B ✅ camp-readiness gate, Regional subsidy
7. `/home-and-property/snow-removal-and-leaf-collection/apply-for-snow-clearing-help/` — 64,971 B ✅ **"closed… will reopen September 1"**
8. `…/sidewalk-snow-removal/` — 65,683 B ✅
9. `/water-and-tax-billing/tax-billing/check-if-you-qualify-for-a-tax-rebate-or-deferral/` — 64,247 B ✅ **two PDF links; two legacy `.aspx` links**
10. `/parking/accessible-parking/` — 53,885 B ✅ **free parking**
11. `/bylaws-and-enforcement/bylaw-directory/disabled-parking-bylaw/` — 79,698 B ✅ Bylaw 2009-106, Reg 581 definition
12. `/council-and-city-administration/reconciliation-equity-accessibility-diversity-and-inclusion/find-accessibility-services/` — 80,907 B ✅ **Sunflower, hearing loops, full assistive-device table**
13. `/community-support/share-feedback/` — 54,257 B ✅
14. `/senior-services/get-home-support-services/` — 58,386 B ✅ **stale 2024/25 self-link**
15. `/fire-and-emergency-services/safety-and-prevention/prevent-fires-at-home/` — 63,941 B ✅ no registry
16. `…/be-prepared-in-an-emergency/` — 61,048 B ✅ no registry
17. `/fire-and-emergency-services/fire-safety-boxes/` — 60,928 B ✅ building-owner obligation, not a person registry
18. `/water-and-tax-billing/water-billing/apply-for-a-high-water-bill-credit/` — 59,996 B ✅ leak-only
19. `/community-support/affordable-housing/` — 79,477 B ✅ developer-facing
20. `/community-support/grants/` — 57,681 B ✅
21. `/council-and-committees/municipal-elections/election-accessibility-support/` — 96,806 B ✅ **Vote at Home + full 2026 accessibility plan in accordions**
22. `/water-utilities/sewers-and-wastewater/apply-for-a-sewer-rebate/` — 62,658 B ✅ no personal eligibility
23. `/building-and-renovating/additional-residential-units-arus/apply-for-the-aru-grant/` — 74,261 B ✅ raw-grepped, no accessibility clause
24. `/community-support/get-rental-housing-support/` — 74,558 B ✅
Plus: `/senior-services/join-the-senior-day-program/` — 55,140 B ✅ · `/news/posts/city-of-waterloo-launches-hidden-disability-sunflower-program…/` — 52,195 B ✅ (**dated May 25, 2026**) · `/recreation-and-sports/get-help-with-recreation-registration/` — 95,021 B ✅ · `/building-and-renovating/get-a-building-permit/check-building-permit-timelines-and-fees/` — 102,621 B ✅

### kitchenerutilities.ca — 2 pages
- `/billing-rates/billing-and-payments/` — 63,742 B ✅
- `/about/customer-service-practices/` — 60,241 B ✅ **arrears program + POA/guardian account-access rule + disconnection ladder**

### PDFs fetched and TEXT-EXTRACTED (pypdf) — 6, all 200 `application/pdf`
| PDF | Bytes | Pages | Verdict |
|---|---|---|---|
| `kitchener.ca/media/1dxbqfqq/fin_rev_tax_deferral_policy.pdf` | 24,038 | 4 | ⭐ **Region of Waterloo By-law 98-048 — the document Phase A never opened.** Fully extracted. |
| `media-002-ca.cdn.govstack.com/waterloo-013-ca/media/wr3b1rf0/tax-deferral-policy.pdf` | 23,287 | 4 | ⭐ **The same By-law 98-048, from Waterloo's CDN.** Cross-checked against Kitchener's copy — identical text. |
| `kitchener.ca/media/nd4l52nn/fin_rev_tax_deferral_application.pdf` | 37,702 | 2 | Kitchener's application form + the staff (a)–(e) calculation |
| `media-002-ca.cdn.govstack.com/…/phqf5brl/tax-deferral-application.pdf` | 548,610 | 1 | Waterloo's application form + full mailing address |
| `kitchener.ca/media/34ipmxss/fin_rev_region_of_waterloo_policy_on_charities_rebate.pdf` | 38,519 | 6 | By-law **98-049** — charities/organisations only. Read to prove it is NOT the individual benefit. |
| `kitchener.ca/media/bb4pv5bd/dsd_2025_fee_schedule.pdf` | 120,470 | 1 | ⭐ Contains the **"Barrier free Ramp $64.00"** line, found only by regex over the extracted text |
| `media-002-ca.cdn.govstack.com/…/a0rkmi4i/adapted-discovery-camp-information-package-2026.pdf` | 196,267 | — | Fetched OK (200, PDF); not text-extracted — the web page carried the operative details |

## Blocks encountered and how I got round them
1. **Kitchener's site search is a JS-only shell — a textbook blocked-200.** `https://www.kitchener.ca/search/?s=<anything>` returned **HTTP 200 with exactly 10,787 bytes for four completely different queries** (`vulnerable+persons+registry`, `special+needs+registry`, `ramp`, `accessibility+grant`). The identical byte count across unrelated queries is the tell: it is the SPA chrome, not results. **Not used for any conclusion.** Worked around by driving the sitemap instead — which is a stronger enumeration anyway.
2. **Collapsed accordions.** Rather than trust rendered text, my extractor operates on the **raw HTML** and rewrites `<a href>` into visible `[url]` markers before stripping tags, so `<details>`/collapse bodies survive. Verified it works: Kitchener's Leisure Access FAQ answers, the six PAL partner accordions on each city, the Life Made Accessible session schedules, and Waterloo's entire 2026 Election Accessibility Plan all came through with their `#collapse_<guid>` anchors intact. **The measured "no fee-assistance program, it was in an accordion" defect could not have occurred here.**
3. **Media/CMS origin hosts.** Waterloo's rebuilt site serves every PDF from `media-002-ca.cdn.govstack.com/waterloo-013-ca/media/<hash>/<name>.pdf`, not from waterloo.ca. All fetched directly and successfully. Kitchener serves from `kitchener.ca/media/<hash>/<name>.pdf` and its document repository from `lf.kitchener.ca` (Laserfiche).
4. **No host blocked me.** `--compressed` + a Chrome UA was sufficient everywhere; `r.jina.ai` was never needed.

## Repo de-duplication greps (run before flagging anything as new)
`grep -ic` against `data/programs.csv` and `data/local_resources.csv`:
`Leisure Access` **0/0** · `PAL card` **0/0** · `Every Kid Counts` **0/0** · `Textnet` **0/0** · `Community Support Connections` **0/0** · `Life Made Accessible` **0/0** · `KW Habilitation` **0/0** · `Extent-A-Family` **0/0** · `Independent Living Waterloo` **0/0** · `KidsAbility` **0/0** · `Waterloo Region Family Network` **0/0**.
`Kitchener` → 5 local_resources / 1 programs; `Waterloo` → 11 local_resources / 3 programs. **I read those rows.** Every one is an other-area entity (Karis, DSO Central West, ErinoakKids, Kerry's Place, CTN Simcoe York, United for Literacy Toronto, 211 Central South, Epilepsy SCO, Adults in Motion Hamilton, SCI Ontario Barrie, EmployNext KW-Barrie). **No City of Kitchener or City of Waterloo municipal entity is carried. Everything in my findings is new.**

## Corrections and confirmations against Phase A (both sides quoted in the findings file)
- ✅ **CONFIRMED** Kitchener Leisure Access $400, LICO+30%, $34,177 → $90,442, 519-741-2892, and the 365-day refugee/newcomer clause verbatim. **ADDED** the full 7-band table, the Nov 1 – Oct 31 credit year, the spend/exclusion lists, the ODSP-statement proof rule, and the paper route.
- ✅ **CONFIRMED, word for word**, the Kitchener snow → Community Support Connections transition, including "Both current and new clients must apply using this process by the identified deadline." **ADDED** the $46,000 income cap, the 2.5 cm / 24-hour trigger, the ownership-or-written-landlord-contract rule, and CSC's **extension 213** and email **info@cscmow.org**.
- ⚠ **DEFECT FOUND:** Kitchener's live snow page still shows "**Applications are considered for the 2025/2026 winter season until September 8, 2025**" — eleven months stale on 2026-08-21, with no 2026/2027 window posted.
- ✅ **CONFIRMED** Waterloo fee assistance $400, Dec 1 – Nov 30, annual reapplication, non-refundable/non-transferable, and all five of Phase A's income figures exactly. **ADDED 6 = $64,000 and 7+ = $71,254.**
- ⚠ **RE-CHECK ANSWERED:** Waterloo's snow page **still says "Applications for the 2025–2026 program are now closed"** — Phase A was right and the caution was justified — **but it now also says "Applications will reopen for next winter on September 1," which Phase A did not record.** Intake is seasonal, not year-round.
- ✅ **CONFIRMED** Waterloo snow: free, 65+ **or** disability, own-and-occupy, no rental income, $32,894 / $46,000, apron + windrow but not the driveway/paths/porches/decks, "Space is limited", snowclearingassistance@waterloo.ca, 519-886-1177 **ext. 27248**.
- ⭐ **THE HIGH-VALUE QUESTION IS ANSWERED FROM THE SOURCE.** I opened the Region of Waterloo policy PDF from **both** cities. **ODSP recipients under 65 DO qualify** — the policy's disabled-person limb carries no age clause, only the seniors limb does. It is a **deferral only** (not cancellation, not rebate), interest-free, on **assessment-related tax increases** with the first **3.0%** at the owner's cost and a **$50** floor, repayable on sale/transfer, **owner-occupiers only (renters excluded)**, **November 1** annual deadline, administered by **every Area Municipality Treasurer** — so it is ONE program with seven-plus front doors, not seven programs.
- ⚠ **PARTIAL CORRECTION on the Woolwich/Thunder Bay PAL claim.** Woolwich reportedly names "Kitchener, Waterloo, Cambridge, Guelph and Thunder Bay." **Neither Kitchener's nor Waterloo's own partner accordion lists Thunder Bay**; both list Kitchener/Waterloo, Cambridge, Guelph, Wilmot and Woolwich. Unresolved from this side — needs woolwich.ca.
- ✅ **SETTLED, both Phase A open questions on kitchener.ca:** "assistive devices" is a **facility equipment inventory**, not a funding program; "Textnet" is a **TTY relay line (1-866-969-9994)**, not a benefit — and it is the same number as the City's published TTY.

## Unsettled / handed on
- **Kitchener's assisted-snow application window for 2026/2027.** Not published. Re-check in September or phone CSC 519-772-8787 ext. 213.
- **The 1998/2001 tax-deferral dollar mechanics (3% / $50 / Nov 1).** The by-law has no revision later than June 27 2001. Phone Kitchener 519-741-2450 or Waterloo 519-747-8718 before shipping numbers.
- **Kitchener Senior Day Program's age floor.** Not published; Waterloo's equivalent says 55+. Phone Andrea Klein 519-741-2916.
- **Whether a City of Waterloo ODSP statement alone satisfies fee-assistance proof of income.** The page says "a tax return or benefit statement" and the authoritative policy PDF link is **broken (empty href)**. Phone lynn.dicksegley@waterloo.ca.
- **Whether Waterloo Regional Police or the Region runs a vulnerable-persons registry.** Out of my modality; neither city does.
- **Region of Waterloo home-modification / Ontario Renovates funding.** Out of my modality; neither city runs its own.
- **Woolwich's reciprocity claim** (see above) — for whoever holds the townships.
- **Community Support Connections, Independent Living Waterloo Region, KW Habilitation, Extent-A-Family Waterloo Region, KW Access-Ability, Waterloo Region Family Network, Canadian Hearing Services, Vision Loss Rehabilitation** — a **verified 12-member provider roster** lifted off Kitchener's Life Made Accessible committee page. **None is in `data/local_resources.csv`.** Handing this to the charity/provider finder as a ready-made provider set.

## Live-page defects found (all worth a verifier's attention)
1. Kitchener snow page — **September 8, 2025** deadline still shown, 2026-08-21.
2. Waterloo fee assistance — "Fee Assistance Leisure Access Program Policy (PDF)" link has an **empty href**.
3. Waterloo tax page — the "Region of Waterloo policy document (PDF)" sentence carries **two stacked hrefs** (deferral policy AND charities policy).
4. Waterloo tax page ×2 and affordable-housing page ×1 — **legacy `.aspx` links** from the pre-rebuild CMS (`/en/things-to-do/city-hall-and-service-centre.aspx`, `/en/government/resources/…`).
5. Waterloo Home Support Services — self-link to `/en/living/snow-removal.aspx#Apply-for-the-winter-**202425**-program`.
6. Waterloo accessibility page — GRAAC link points at the legacy `/en/government/committees.aspx#…`.
7. Kitchener building permit fees — page says "our **current** fees", file is **`dsd_2025_fee_schedule.pdf`**.
8. Kitchener senior day program — still names "**Home and Community Care Support Services**", the pre-2024 name for Ontario Health atHome, and links `healthcareathome.ca`.
